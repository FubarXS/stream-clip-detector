"""Before an analysis: the AI model must be there. ask_download runs in the main thread when the analysis starts (one question,
because an 8 GB download must not start by surprise), prepare runs in the worker thread before the engine starts."""
from tkinter import messagebox

import llm_catalog
import ollama_models
import ollama_pull


def ask_download(app, cfg, finished):
    """Main thread, when the analysis starts: the AI is wanted but its model is missing - ask ONCE whether to download it
    first (an 8 GB download must not start by surprise). True = download it before the analysis."""
    tag, T = cfg["llm_model"], app.tr
    if not tag or not (cfg["llm_on"] or finished):
        return False
    installed = ollama_models.installed()
    if installed is None or ollama_pull.has(tag, installed):  # not running: prepare() tries to start it
        return False
    p = llm_catalog.by_tag(tag)
    size = f"{p['gb']:g} GB" if p else T("several GB")
    return messagebox.askyesno(T("AI model missing"), T("The AI model '{m}' is not installed yet.\n\nDownload it now ({s})? The analysis "
                               "starts when the download is finished. Choose 'No' to analyze without the AI.").format(m=tag, s=size))


def prepare(app, cfg, finished, download):
    """Worker thread, before the analysis: Ollama must run and, if the user agreed, the model gets downloaded.
    The progress goes to the status line (its '%' drives the progress bar). Problems only skip the AI step."""
    tag, T = cfg["llm_model"], app.tr
    if not tag or not (cfg["llm_on"] or finished):
        return
    say, log = (lambda t: app.q.put(("status", t))), (lambda t: app.q.put(("log", t + "\n")))
    if not ollama_pull.version():
        say(T("Starting Ollama..."))
        if not ollama_pull.start_server():
            log(T("Ollama is not running and could not be started - the AI step will be skipped. "
                  "Install it from ollama.com/download."))
            return
    if not download or ollama_pull.has(tag, ollama_models.installed()):
        return
    p = llm_catalog.by_tag(tag)
    free = ollama_pull.free_gb()
    if p and free is not None and free < p["gb"] * 1.1:
        log(T("Not enough disk space for the AI model {m} ({n} GB needed, {f} GB free) - the AI step will be skipped.")
            .format(m=tag, n=f"{p['gb']:g}", f=f"{free:.1f}"))
        return

    def progress(text, frac, done, total):
        head = f"{T('Downloading AI model')} {tag}"
        say(f"{head} {frac * 100:.0f}%   {done / 1e9:.1f} / {total / 1e9:.1f} GB" if frac is not None else head + "...")

    ok, err = ollama_pull.pull(tag, progress, lambda: app.cancel)
    if ok:
        log(T("AI model {m} downloaded.").format(m=tag))
    elif not app.cancel:
        log(T("The AI model could not be downloaded:") + f" {err}\n" + T("The AI step will be skipped."))
