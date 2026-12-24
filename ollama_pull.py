"""Downloading AI models through Ollama (its /api/pull), so nobody has to type 'ollama pull' in a terminal.
Only the standard library. Everything here may block (network, waiting for Ollama): call it from a thread."""
import json
import os
import shutil
import subprocess
import time
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:11434"  # not "localhost": Windows tries the IPv6 address ::1 first, which can cost seconds
NOWIN = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def version(base=None):
    """Version text of the running Ollama, or None when it is not running."""
    try:
        with urllib.request.urlopen((base or BASE) + "/api/version", timeout=2) as r:
            return json.load(r).get("version", "?")
    except Exception:
        return None


def start_server(wait=20, base=None):
    """Start 'ollama serve' in the background if Ollama is installed but not running. True when it answers."""
    if version(base):
        return True
    exe = shutil.which("ollama")
    if not exe and os.name == "nt":
        guess = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "Ollama", "ollama.exe")
        exe = guess if os.path.exists(guess) else None
    if not exe:
        return False
    try:
        subprocess.Popen([exe, "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=NOWIN)
    except OSError:
        return False
    end = time.time() + wait
    while time.time() < end:
        if version(base):
            return True
        time.sleep(0.5)
    return False


def has(tag, installed):
    """Is 'tag' among the installed model names ([(name, gb)] from ollama_models.installed)? 'gemma3' means 'gemma3:latest'."""
    norm = lambda t: t if ":" in t else t + ":latest"
    return any(norm(n) == norm(tag) for n, _ in installed or [])


def free_gb(path=None):
    """Free disk space (GB) where Ollama keeps its models (OLLAMA_MODELS or ~/.ollama/models)."""
    p = path or os.environ.get("OLLAMA_MODELS") or os.path.join(os.path.expanduser("~"), ".ollama", "models")
    while p and not os.path.exists(p):
        parent = os.path.dirname(p)
        if parent == p:
            break
        p = parent
    try:
        return shutil.disk_usage(p).free / 1e9
    except OSError:
        return None


def delete(tag, base=None):
    """Delete an installed model (frees its disk space). Returns (ok, message). Ollama keeps the files other models share."""
    req = urllib.request.Request((base or BASE) + "/api/delete", json.dumps({"model": tag}).encode(),
                                 {"Content-Type": "application/json"}, method="DELETE")
    try:
        urllib.request.urlopen(req, timeout=30).close()
        return True, ""
    except urllib.error.HTTPError as e:
        try:
            msg = json.load(e).get("error", "")
        except Exception:
            msg = ""
        return False, msg or f"Ollama answered with an error ({e.code})."
    except Exception as e:
        return False, str(e)


def pull(tag, on_progress, cancelled=lambda: False, base=None):
    """Download 'tag'. on_progress(text, fraction 0-1 or None, done_bytes, total_bytes). Returns (ok, message).
    The download is resumable: after a cancel or a lost connection the next pull continues where it stopped."""
    req = urllib.request.Request((base or BASE) + "/api/pull", json.dumps({"model": tag, "stream": True}).encode(),
                                 {"Content-Type": "application/json"})
    layers = {}  # a model is several files; the sum of all of them is the real progress
    best = 0.0   # files show up while it downloads, so the total grows: the bar must never go backwards
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            for raw in r:
                if cancelled():
                    return False, "cancelled"
                try:
                    line = json.loads(raw)
                except ValueError:
                    continue
                if line.get("error"):
                    return False, str(line["error"])
                if line.get("total"):
                    layers[line.get("digest", "")] = (line["total"], line.get("completed", 0))
                total = sum(t for t, _ in layers.values())
                done = sum(d for _, d in layers.values())
                best = max(best, min(0.99, done / total)) if total else best
                on_progress(line.get("status", ""), best or None, done, total)
                if line.get("status") == "success":
                    on_progress("success", 1.0, total, total)
                    return True, ""
        return False, "The download ended before it finished."
    except urllib.error.HTTPError as e:
        try:
            msg = json.load(e).get("error", "")
        except Exception:
            msg = ""
        return False, msg or f"Ollama answered with an error ({e.code})."
    except Exception as e:  # Ollama stopped, the connection broke ...
        return False, str(e)
