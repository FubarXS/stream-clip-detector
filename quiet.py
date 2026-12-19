"""Quiet mode: the analysis leaves room for other programs (DaVinci Resolve, a game, OBS).

Two things, both only when --quiet is given:
1. Duty cycle - after every piece of work (one transcribed sentence, one AI request) the analysis waits about as long
   as that piece took, so the graphics card is busy roughly half of the time instead of all of it.
2. Pause - while one of the chosen programs runs (--pause-apps, default in the window: Resolve.exe) the analysis stops
   between two pieces of work, frees the AI model from the graphics card memory and goes on after the program is closed.

Why not simply a lower priority? The helper processes already run with a lower CPU priority, but the heavy work
(Whisper, Ollama) happens on the graphics card, and a graphics card has no priority levels like a processor.
Limit: the speech model stays in graphics memory during a pause (only the AI model is released)."""
import os
import subprocess
import time

DUTY = 0.5         # share of the time spent working; the rest is waiting
MAX_WAIT = 90.0    # longest single wait of the duty cycle (s)
CHECK_EVERY = 5.0  # how often the list of running programs is read (s)

PAUSED = False     # True while the analysis waits for a program to close (the status line then shows the pause)
_s = {"on": False, "apps": [], "last": None, "seen": -CHECK_EVERY, "found": []}


def add_args(ap):
    """The two command line switches (kept here so the engine files stay short)."""
    ap.add_argument("--quiet", action="store_true", help="quiet mode: work at about half speed and leave room for other programs")
    ap.add_argument("--pause-apps", default="", help="quiet mode: comma-separated programs (e.g. Resolve.exe); "
                                                    "the analysis pauses while one of them is running")


def setup(on, apps=""):
    _s.update(on=bool(on), apps=[a.strip().lower() for a in str(apps).split(",") if a.strip()], last=None,
              seen=-CHECK_EVERY, found=[])


def setup_from(args):
    setup(args.quiet, args.pause_apps)


def running(apps):
    """Which of the programs run right now. Windows only (tasklist); on other systems nothing is detected.
    'Resolve' and 'Resolve.exe' mean the same."""
    if not apps or os.name != "nt":
        return []
    try:
        out = subprocess.run(["tasklist", "/NH", "/FO", "CSV"], capture_output=True, text=True, errors="replace",
                             timeout=15, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).stdout
    except Exception:
        return []
    names = {line.split('","')[0].strip('"').lower() for line in out.splitlines() if line.strip()}
    return [a for a in apps if a in names or a + ".exe" in names]


def _found():
    if time.time() - _s["seen"] >= CHECK_EVERY:  # not on every sentence: starting tasklist each time would cost more than it saves
        _s["found"], _s["seen"] = running(_s["apps"]), time.time()
    return _s["found"]


def tick(unload=None):
    """Call between two pieces of work. Does nothing unless quiet mode is on.
    'unload' (optional) is called once when a pause starts, to free graphics memory."""
    global PAUSED
    if not _s["on"]:
        return
    if _s["last"] is not None and DUTY < 1:
        time.sleep(min(MAX_WAIT, (time.time() - _s["last"]) * (1 / DUTY - 1)))
    freed = False
    while _found():
        names = ", ".join(_found())
        if not freed:
            freed, PAUSED = True, True
            print(f"Paused: {names} is running. The analysis goes on when you close it.", flush=True)
            if unload:
                unload()
        print(f"@@Paused - waiting for {names} to close", flush=True)
        time.sleep(CHECK_EVERY)
        _s["seen"] = -CHECK_EVERY  # read the list again
    if freed:
        PAUSED = False
        print("Resumed.", flush=True)
    _s["last"] = time.time()
