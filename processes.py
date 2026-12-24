"""Running programs, for the picker next to 'Pause while these programs run' (Windows only; elsewhere the lists are empty).
Nobody knows that DaVinci Resolve is 'Resolve.exe' in the Task Manager, so the user picks it from a list instead.
Both functions take a second or more (PowerShell starts slowly): call them from a thread."""
import csv
import io
import os
import subprocess

NOWIN = getattr(subprocess, "CREATE_NO_WINDOW", 0)
# Programs that have a window with a title = what the Task Manager shows as 'Apps'. ProcessName has no '.exe'.
APPS_CMD = ("[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-Process | Where-Object { $_.MainWindowTitle } | "
            "Select-Object ProcessName,MainWindowTitle | ConvertTo-Csv -NoTypeInformation")
# Windows' own helper windows: they have a title but are not what a person means by 'a program'
NOT_APPS = {"program manager", "microsoft text input application", "windows input experience", "settings",
            "nvidia geforce overlay", "msctfime ui", "default ime"}


def parse_apps(text):
    """[(program.exe, window title)] from the CSV of APPS_CMD: one row per program, sorted by title."""
    found = {}
    for row in list(csv.reader(io.StringIO(text)))[1:]:  # the first row is the header
        if len(row) >= 2 and row[0] and row[1] and row[1].strip().lower() not in NOT_APPS:
            found.setdefault(row[0] + ".exe", row[1].strip())
    return sorted(found.items(), key=lambda kv: kv[1].lower())


def parse_names(text):
    """Unique program names from the CSV of 'tasklist /FO CSV /NH', sorted."""
    names = {row[0] for row in csv.reader(io.StringIO(text)) if row and row[0]}
    return sorted(names, key=str.lower)


def run(cmd, timeout):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          timeout=timeout, creationflags=NOWIN).stdout


def apps():
    """[(program.exe, window title)] of the programs that have a window right now."""
    if os.name != "nt":
        return []
    try:
        return parse_apps(run(["powershell", "-NoProfile", "-NonInteractive", "-Command", APPS_CMD], 25))
    except Exception:
        return []


def all_names():
    """Every running program, by name (for programs without a window, e.g. a recorder in the tray)."""
    if os.name != "nt":
        return []
    try:
        return parse_names(run(["tasklist", "/NH", "/FO", "CSV"], 15))
    except Exception:
        return []
