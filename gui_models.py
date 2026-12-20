"""The 'AI models' window: a few ready-made choices (quality / speed bars, size, graphics memory) that download
themselves through Ollama, so nobody has to type 'ollama pull' in a terminal. The list is in llm_catalog.py."""
import threading
import time
import webbrowser
import customtkinter as ctk
from tkinter import messagebox

from brand import BG, CARD, TEXT, MUTED, ACCENT, BORDER, GREEN, ORANGE, window_icon
from brand import BTN2
from gui_widgets import FitButton
import llm_catalog
import ollama_models
import ollama_pull

OLLAMA_URL = "https://ollama.com/download"


def bars(parent, value, color):
    """Five small segments, 'value' of them filled (a rating 1-5)."""
    f = ctk.CTkFrame(parent, fg_color="transparent")
    for i in range(5):
        ctk.CTkFrame(f, width=18, height=6, corner_radius=2, fg_color=color if i < value else BORDER).pack(side="left", padx=(0, 3))
    return f


def open_models(app):
    win = getattr(app, "models_win", None)
    if win is not None and win.winfo_exists():
        win.lift()
        return
    app.models_win = ModelsWindow(app)


class ModelsWindow(ctk.CTkToplevel):
    def __init__(self, app):
        super().__init__(app, fg_color=BG)
        self.app, self.T = app, app.tr
        self.title(self.T("AI models"))
        window_icon(self)
        self.geometry("640x780")
        self.minsize(560, 420)
        self.data, self.data_new = (None, None, None), False  # (installed models, graphics memory GB, Ollama version)
        self.busy, self.pull, self.cancel, self.cards, self.last = None, {}, threading.Event(), {}, (0, 0)
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.build()
        self.reload()
        self.after(200, self.tick)
        self.after(100, self.lift)

    # ---------- layout ----------
    def build(self):
        T = self.T
        head = ctk.CTkFrame(self, fg_color="transparent")
        head.pack(fill="x", padx=16, pady=(14, 4))
        ctk.CTkLabel(head, text=T("AI models"), text_color=TEXT, font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(head, text=T("The AI reads the transcript of a moment and rates how funny it is, then writes a title and "
                                  "hashtags. It runs on your PC (nothing is sent online). It judges from the words only - it "
                                  "does not see the picture or hear the sound. Pick one and it downloads itself."),
                     text_color=MUTED, font=ctk.CTkFont(size=11), wraplength=590, justify="left", anchor="w").pack(anchor="w", pady=(2, 6))
        row = ctk.CTkFrame(head, fg_color="transparent")
        row.pack(fill="x")
        self.ollama_lbl = ctk.CTkLabel(row, text=T("Checking Ollama..."), text_color=MUTED, font=ctk.CTkFont(size=12, weight="bold"))
        self.ollama_lbl.pack(side="left")
        FitButton(row, text=T("Get Ollama"), width=90, height=28, command=lambda: webbrowser.open(OLLAMA_URL), **BTN2).pack(side="right")
        self.start_btn = FitButton(row, text=T("Start Ollama"), width=100, height=28, command=self.start_ollama, **BTN2)
        self.start_btn.pack(side="right", padx=(0, 8))
        self.msg = ctk.CTkLabel(head, text="", text_color=ORANGE, font=ctk.CTkFont(size=11), wraplength=590, justify="left", anchor="w")
        self.msg.pack(anchor="w", pady=(4, 0))
        body = ctk.CTkScrollableFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=8, pady=(4, 8))
        for p in llm_catalog.PRESETS:
            self.cards[p["key"]] = self.card(body, p)
        ctk.CTkLabel(body, text=T("The quality and speed ratings are the author's estimates, not measurements. Any other model of "
                                  "ollama.com/library can be typed in the main window."), text_color=MUTED, font=ctk.CTkFont(size=11),
                     wraplength=590, justify="left", anchor="w").pack(anchor="w", padx=12, pady=(0, 8))

    def card(self, parent, p):
        T, c = self.T, {}
        f = ctk.CTkFrame(parent, **CARD)
        f.pack(fill="x", padx=8, pady=(0, 10))
        top = ctk.CTkFrame(f, fg_color="transparent")
        top.pack(fill="x", padx=14, pady=(12, 0))
        ctk.CTkLabel(top, text=T(p["name"]), text_color=TEXT, font=ctk.CTkFont(size=15, weight="bold")).pack(side="left")
        c["badge"] = ctk.CTkLabel(top, text="", font=ctk.CTkFont(size=11, weight="bold"))
        c["badge"].pack(side="left", padx=10)
        c["state"] = ctk.CTkLabel(top, text="", font=ctk.CTkFont(size=11, weight="bold"))
        c["state"].pack(side="right")
        ctk.CTkLabel(f, text=p["tag"], text_color=MUTED, font=ctk.CTkFont(family="Consolas", size=11)).pack(anchor="w", padx=14)
        r = ctk.CTkFrame(f, fg_color="transparent")
        r.pack(fill="x", padx=14, pady=(6, 0))
        ctk.CTkLabel(r, text=T("Quality"), text_color=MUTED, font=ctk.CTkFont(size=11), width=60, anchor="w").pack(side="left")
        bars(r, p["quality"], ACCENT).pack(side="left")
        ctk.CTkLabel(r, text=T("Speed"), text_color=MUTED, font=ctk.CTkFont(size=11), width=60, anchor="w").pack(side="left", padx=(24, 0))
        bars(r, p["speed"], TEXT).pack(side="left")
        c["info"] = ctk.CTkLabel(f, text="", text_color=MUTED, font=ctk.CTkFont(size=11), justify="left", anchor="w", wraplength=560)
        c["info"].pack(anchor="w", padx=14, pady=(6, 0))
        ctk.CTkLabel(f, text=T(p["note"]), text_color=MUTED, font=ctk.CTkFont(size=11), justify="left", anchor="w",
                     wraplength=560).pack(anchor="w", padx=14, pady=(2, 0))
        act = ctk.CTkFrame(f, fg_color="transparent")
        act.pack(fill="x", padx=14, pady=(8, 12))
        c["btn"] = FitButton(act, text="", width=170, height=32, command=lambda: self.choose(p), **BTN2)
        c["btn"].pack(side="left")
        c["prog_box"] = ctk.CTkFrame(act, fg_color="transparent")
        c["bar"] = ctk.CTkProgressBar(c["prog_box"], mode="determinate", progress_color=ACCENT, fg_color=BORDER, height=8)
        c["bar"].pack(fill="x", pady=(4, 2))
        c["bar_lbl"] = ctk.CTkLabel(c["prog_box"], text="", text_color=MUTED, font=ctk.CTkFont(size=11), anchor="w")
        c["bar_lbl"].pack(side="left")
        FitButton(c["prog_box"], text=T("Cancel"), width=70, height=24, command=self.cancel.set, **BTN2).pack(side="right")
        return c

    # ---------- data ----------
    def reload(self):
        """Ask Ollama and the graphics card in a thread (it can take seconds); tick() shows the answer."""
        def work():
            vram = getattr(self.app, "_vram", None)
            if vram is None:
                vram = ollama_models.gpu_gb()
            self.data = (ollama_models.installed(), vram, ollama_pull.version())
            self.data_new = True
        threading.Thread(target=work, daemon=True).start()

    def start_ollama(self):
        self.msg.configure(text=self.T("Starting Ollama..."), text_color=MUTED)
        threading.Thread(target=lambda: (ollama_pull.start_server(), self.reload()), daemon=True).start()

    # ---------- actions ----------
    def choose(self, p):
        installed = self.data[0]
        if ollama_pull.has(p["tag"], installed):
            self.app.vars["llm_model"].set(p["tag"])
            self.msg.configure(text="")
            self.refresh_cards()
            return
        free, T = ollama_pull.free_gb(), self.T
        if free is not None and free < p["gb"] * 1.1:
            messagebox.showwarning(T("Not enough disk space"), T("This model needs about {need} GB, but only {free} GB are free where "
                                                                "Ollama keeps its models.").format(need=f"{p['gb']:g}", free=f"{free:.1f}"))
            return
        self.busy, self.pull, self.last = p["tag"], {"text": T("Starting..."), "frac": None, "done_b": 0, "total_b": 0, "end": False}, (time.time(), 0)
        self.cancel.clear()
        self.msg.configure(text="")
        threading.Thread(target=self.run_pull, args=(p,), daemon=True).start()
        self.refresh_cards()

    def run_pull(self, p):
        st = self.pull
        try:
            if not ollama_pull.version() and not ollama_pull.start_server():
                st.update(ok=False, err="Ollama is not installed or does not start. Press 'Get Ollama', install it, then try again.")
                return
            st["text"] = ""
            ok, err = ollama_pull.pull(p["tag"], lambda t, f, d, tot: st.update(text=t, frac=f, done_b=d, total_b=tot), self.cancel.is_set)
            st.update(ok=ok, err=err)
        finally:
            st["end"] = True

    # ---------- screen updates (main thread only) ----------
    def tick(self):
        if not self.winfo_exists():
            return
        if self.data_new:
            self.data_new = False
            self.refresh_cards()
        if self.busy:
            self.show_progress()
            if self.pull.get("end"):
                self.finish()
        self.after(250, self.tick)

    def show_progress(self):
        T, st = self.T, self.pull
        c = self.cards[next(p["key"] for p in llm_catalog.PRESETS if p["tag"] == self.busy)]
        frac, done, total = st.get("frac"), st.get("done_b", 0), st.get("total_b", 0)
        now, (t0, b0) = time.time(), self.last
        extra = ""
        if now - t0 >= 3 and done > b0:  # speed over the last few seconds
            speed = (done - b0) / (now - t0)
            self.last = (now, done)
            eta = (total - done) / speed if speed > 0 and total else 0
            extra = f"   {speed / 1e6:.0f} MB/s" + (f"   {T('left')} {int(eta // 60)}:{int(eta % 60):02d}" if eta else "")
            st["extra"] = extra
        if frac is None:
            c["bar"].configure(mode="indeterminate")
            c["bar"].start()
            c["bar_lbl"].configure(text=T(st.get("text") or "Starting..."))
        else:
            c["bar"].stop()
            c["bar"].configure(mode="determinate")
            c["bar"].set(frac)
            c["bar_lbl"].configure(text=f"{frac * 100:.0f} %   {done / 1e9:.1f} / {total / 1e9:.1f} GB{st.get('extra', '')}")

    def finish(self):
        T, st, tag = self.T, self.pull, self.busy
        self.busy = None
        if st.get("ok"):
            self.app.vars["llm_model"].set(tag)  # downloaded for a reason: use it
            self.msg.configure(text="")
        elif st.get("err") != "cancelled":
            err = st.get("err") or ""
            hint = " " + T("Update Ollama (ollama.com/download) and try again.") if "newer version" in err.lower() else ""
            self.msg.configure(text=f"{T('The download failed:')} {T(err.rstrip('.'))}.{hint}", text_color=ORANGE)
        self.reload()
        self.app.refresh_models()
        self.refresh_cards()

    def refresh_cards(self):
        T = self.T
        installed, vram, ver = self.data
        running = ver is not None
        self.ollama_lbl.configure(text=(T("Ollama is running") + f" (v{ver})") if running else T("Ollama is not running"),
                                  text_color=GREEN if running else ORANGE)
        self.start_btn.configure(state="disabled" if running else "normal")
        rec, cur = llm_catalog.recommend(vram), self.app.vars["llm_model"].get().strip()
        for p in llm_catalog.PRESETS:
            c, have = self.cards[p["key"]], ollama_pull.has(p["tag"], installed)
            c["badge"].configure(text=(T("Recommended") if p["key"] == rec else T("Experimental") if p.get("experimental") else ""),
                                 text_color=ACCENT if p["key"] == rec else ORANGE)
            c["state"].configure(text=T("Installed") if have else T("Not installed"), text_color=GREEN if have else MUTED)
            need = f"{p['gb'] * 1.2:.0f}"
            info = f"{T('Download')}: {p['gb']:g} GB   ·   {T('graphics memory')}: ~{need} GB"
            if not llm_catalog.fits(p, vram):
                info += "\n" + T("Larger than your graphics memory ({v} GB): the analysis would be much slower.").format(v=f"{vram:.0f}")
            c["info"].configure(text=info, text_color=ORANGE if not llm_catalog.fits(p, vram) else MUTED)
            mine = self.busy == p["tag"]
            if mine:
                c["btn"].pack_forget()
                c["prog_box"].pack(side="left", fill="x", expand=True)
            else:
                c["prog_box"].pack_forget()
                c["btn"].pack(side="left")
                label = T("✓ In use") if have and cur == p["tag"] else T("Use this model") if have else T("Download and use")
                c["btn"].configure(text=label, state="disabled" if (self.busy or cur == p["tag"] and have) else "normal")

    def close(self):
        self.cancel.set()
        self.app.models_win = None
        self.destroy()


# ---------- before an analysis ----------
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
