"""Self-update from GitHub releases (no window code). The packaged .exe downloads the new zip, checks its SHA-256
and leaves the file swap to a PowerShell script, because a running .exe cannot replace itself.
Only the entries that ARE in the new zip are replaced: clips and other files in the program folder are never touched."""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
import zipfile

from brand import VERSION
from gui_config import DATA, FROZEN, HERE, NOWIN

REPO = "FubarXS/stream-clip-detector"
API = f"https://api.github.com/repos/{REPO}/releases/latest"
PAGE = f"https://github.com/{REPO}/releases/latest"
EXE = "StreamClipDetector.exe"

SCRIPT = r'''param([int]$AppPid, [string]$App, [string]$New, [string]$Log)
$ErrorActionPreference = "Stop"
function Retry($action) {
    for ($i = 1; ; $i++) {
        try { & $action; return } catch { if ($i -ge 20) { throw }; Start-Sleep -Milliseconds 500 }
    }
}
Wait-Process -Id $AppPid -Timeout 60 -ErrorAction SilentlyContinue
$done = @()
try {
    foreach ($item in Get-ChildItem -LiteralPath $New -Force) {
        $target = Join-Path $App $item.Name
        $old = "$target.old"
        if (Test-Path -LiteralPath $old) { Remove-Item -LiteralPath $old -Recurse -Force }
        if (Test-Path -LiteralPath $target) { Retry { Rename-Item -LiteralPath $target -NewName "$($item.Name).old" } }
        $done += $target
        Copy-Item -LiteralPath $item.FullName -Destination $target -Recurse -Force
    }
    foreach ($target in $done) { Remove-Item -LiteralPath "$target.old" -Recurse -Force -ErrorAction SilentlyContinue }
    Set-Content -LiteralPath $Log -Value "Update OK"
} catch {
    Set-Content -LiteralPath $Log -Value "Update failed, old version restored: $_"
    foreach ($target in $done) {
        if (Test-Path -LiteralPath "$target.old") {
            Remove-Item -LiteralPath $target -Recurse -Force -ErrorAction SilentlyContinue
            Rename-Item -LiteralPath "$target.old" -NewName (Split-Path $target -Leaf)
        }
    }
}
$env:PYINSTALLER_RESET_ENVIRONMENT = "1"
# .NET instead of Start-Process: that one reads [ ] in a folder name as wildcards
$info = New-Object System.Diagnostics.ProcessStartInfo (Join-Path $App "StreamClipDetector.exe")
$info.WorkingDirectory = $App
$info.UseShellExecute = $false
[void][System.Diagnostics.Process]::Start($info)
'''


def parse(tag):
    m = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", str(tag).strip())
    return tuple(map(int, m.groups())) if m else (0, 0, 0)


def variant():
    base = getattr(sys, "_MEIPASS", HERE)
    return "gpu" if os.path.isdir(os.path.join(base, "nvidia")) else "cpu"


def check():
    """The newer release as {version, notes, url, sha256, size}, or None when this is the newest one.
    Raises on network errors."""
    req = urllib.request.Request(API, headers={"User-Agent": "StreamClipDetector", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=10) as r:
        data = json.load(r)
    tag = data.get("tag_name", "")
    if parse(tag) <= parse(VERSION):
        return None
    name = f"StreamClipDetector-windows-{variant()}.zip"
    asset = next((a for a in data.get("assets", []) if a.get("name") == name), {})
    return {"version": tag.lstrip("v"), "notes": data.get("body") or "", "url": asset.get("browser_download_url", ""),
            "sha256": str(asset.get("digest") or "").partition("sha256:")[2], "size": asset.get("size", 0)}


def can_install(info):
    """Automatic install: only the packaged Windows app, a release with a checksum and a writable folder."""
    if not (FROZEN and os.name == "nt" and info["url"] and info["sha256"]):
        return False
    try:
        with tempfile.TemporaryFile(dir=HERE):
            return True
    except OSError:
        return False


def download(info, progress, cancelled):
    """Downloads, verifies and unpacks the release. Returns the folder with the new program, None when cancelled."""
    tmp = tempfile.mkdtemp(prefix="scd_update_")
    path, sha, done = os.path.join(tmp, "update.zip"), hashlib.sha256(), 0
    with urllib.request.urlopen(info["url"], timeout=30) as r, open(path, "wb") as f:
        while chunk := r.read(1 << 18):
            if cancelled():
                return None
            f.write(chunk)
            sha.update(chunk)
            done += len(chunk)
            progress(done / max(1, info["size"]))
    if sha.hexdigest() != info["sha256"].lower():
        raise ValueError("The downloaded file is damaged (checksum mismatch).")
    with zipfile.ZipFile(path) as z:
        z.extractall(tmp)
    os.remove(path)
    new = os.path.join(tmp, "StreamClipDetector")
    if not os.path.isfile(os.path.join(new, EXE)):
        raise ValueError(f"The downloaded package has no {EXE}.")
    return new


def install(new):
    """Starts the swap script. The caller must close the program right after this."""
    script = os.path.join(os.path.dirname(new), "update.ps1")
    with open(script, "w", encoding="utf-8-sig") as f:
        f.write(SCRIPT)
    subprocess.Popen(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", script, "-AppPid", str(os.getpid()),
                      "-App", HERE, "-New", new, "-Log", os.path.join(DATA, "update_log.txt")],
                     creationflags=NOWIN, cwd=tempfile.gettempdir())
