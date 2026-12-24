"""The 'AI models' window: a few ready-made choices (quality / speed, size, graphics memory) that download themselves
through Ollama, can be deleted again, and the models you installed yourself. The list of choices is in llm_catalog.py.

It has NO scrolling area: scrolling a stack of widgets is what leaves stripes on the screen on some PCs (the same reason
the Analysis tab shows one part at a time). So a card is compact, the ratings are drawn on one canvas, and the text of
a model sits in a tooltip. What Ollama says is read by three small threads at the same time, and the window shows each
answer as soon as it arrives (nvidia-smi alone can take seconds)."""
import threading
import time
import tkinter as tk
import webbrowser
import customtkinter as ctk
from tkinter import messagebox

from brand import BG, CARD, PANEL, TEXT, MUTED, ACCENT, BORDER, GREEN, ORANGE, BTN2, window_icon
from gui_icons import icon_button
from gui_widgets import FitButton
import llm_catalog
import ollama_models
import ollama_pull

OLLAMA_URL = "https://ollama.com/download"
MAX_OTHERS = 5  # rows of 'other installed models'; more would need scrolling


def scale(widget):
    try:
        return float(ctk.ScalingTracker.get_widget_scaling(widget))
    except Exception:
        return 1.0


class Rating(tk.Canvas):
    """'Quality ▮▮▮▮▯    Speed ▮▮▮▯▯' on ONE canvas (as ten small frames it was twenty windows per card)."""

    def __init__(self, master, quality, speed, T):
        s = scale(master)
        super().__init__(master, width=int(340 * s), height=int(18 * s), bg=PANEL, highlightthickness=0, bd=0)
        for x0, label, value, color in ((0, T("Quality"), quality, ACCENT), (180, T("Speed"), speed, TEXT)):
            self.create_text(x0 * s, 9 * s, text=label, anchor="w", fill=MUTED, font=("Segoe UI", 9))
            for i in range(5):
                x = (x0 + 64 + i * 19) * s
                self.create_rectangle(x, 6 * s, x + 16 * s, 12 * s, fill=color if i < value else BORDER, outline="")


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
        self.geometry("720x780")
        self.minsize(680, 640)
        cached = getattr(app, "models_data", None)  # what the main window already knows: shown at once, checked again below
        self.d = {"installed": cached[0] if cached else None, "vram": getattr(app, "_vram", None), "ver": None, "ver_known": False}
        self.dirty, self.busy, self.pull, self.cancel, self.cards, self.last = True, None, {}, threading.Event(), {}, (0, 0)
        self.deleted = None  # (tag, ok, error) from the deleting thread
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.build()
        self.reload()
        self.after(200, self.tick)
        self.after(100, self.lift)

    # ---------- layout ----------
    def build(self):
        T = self.T
        head = ctk.CTkFrame(self, fg_color="transparent")
        head.pack(fill="x", padx=16, pady=(12, 4))
        ctk.CTkLabel(head, text=T("AI models"), text_color=TEXT, font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(head, text=T("The AI reads the transcript of a moment and rates how funny it is, then writes a title and "
                                  "hashtags. It runs on your PC (nothing is sent online). It judges from the words only - it "
                                  "does not see the picture or hear the sound. Pick one and it downloads itself."),
                     text_color=MUTED, font=ctk.CTkFont(size=11), wraplength=670, justify="left", anchor="w").pack(anchor="w", pady=(2, 6))
        row = ctk.CTkFrame(head, fg_color="transparent")
        row.pack(fill="x")
        self.ollama_lbl = ctk.CTkLabel(row, text=T("Checking Ollama..."), text_color=MUTED, font=ctk.CTkFont(size=12, weight="bold"))
        self.ollama_lbl.pack(side="left")
        FitButton(row, text=T("Get Ollama"), width=90, height=28, command=lambda: webbrowser.open(OLLAMA_URL), **BTN2).pack(side="right")
        self.start_btn = FitButton(row, text=T("Start Ollama"), width=100, height=28, command=self.start_ollama, **BTN2)
        self.start_btn.pack(side="right", padx=(0, 8))
        self.msg = ctk.CTkLabel(head, text="", text_color=ORANGE, font=ctk.CTkFont(size=11), wraplength=670, justify="left", anchor="w")
        self.msg.pack(anchor="w", pady=(4, 0))
        for p in llm_catalog.PRESETS:
            self.cards[p["key"]] = self.card(p)
        self.others = ctk.CTkFrame(self, fg_color="transparent")
        self.others.pack(fill="x", padx=16, pady=(4, 0))
        ctk.CTkLabel(self, text=T("The quality and speed ratings are the author's estimates, not measurements. Any other model of "
                                  "ollama.com/library can be typed in the main window."), text_color=MUTED, font=ctk.CTkFont(size=11),
                     wraplength=670, justify="left", anchor="w").pack(anchor="w", padx=16, pady=(8, 8))

    def card(self, p):
        T, c = self.T, {}
        f = ctk.CTkFrame(self, **CARD)
        f.pack(fill="x", padx=16, pady=(0, 8))
        f.grid_columnconfigure(0, weight=1)
        left = ctk.CTkFrame(f, fg_color="transparent")
        left.grid(row=0, column=0, sticky="w", padx=(14, 6), pady=10)
        right = ctk.CTkFrame(f, fg_color="transparent")
        right.grid(row=0, column=1, sticky="e", padx=(6, 14), pady=10)
        top = ctk.CTkFrame(left, fg_color="transparent")
        top.pack(anchor="w")
        ctk.CTkLabel(top, text=T(p["name"]), text_color=TEXT, font=ctk.CTkFont(size=15, weight="bold")).pack(side="left")
        self.app.info(top, p["note"]).pack(side="left", padx=6)  # the long description is in this tooltip
        c["badge"] = ctk.CTkLabel(top, text="", font=ctk.CTkFont(size=11, weight="bold"))
        c["badge"].pack(side="left", padx=4)
        c["info"] = ctk.CTkLabel(left, text="", text_color=MUTED, font=ctk.CTkFont(size=11), anchor="w", justify="left")
        c["info"].pack(anchor="w")
        c["warn"] = ctk.CTkLabel(left, text="", text_color=ORANGE, font=ctk.CTkFont(size=11), anchor="w", justify="left")
        Rating(left, p["quality"], p["speed"], T).pack(anchor="w", pady=(6, 0))
        c["warn_parent"] = left
        c["state"] = ctk.CTkLabel(right, text="", font=ctk.CTkFont(size=11, weight="bold"))
        c["state"].pack(anchor="e")
        acts = ctk.CTkFrame(right, fg_color="transparent")
        acts.pack(anchor="e", pady=(6, 0))
        c["btn"] = FitButton(acts, text="", width=160, height=32, command=lambda: self.choose(p), **BTN2)
        c["btn"].pack(side="left")
        c["del"] = icon_button(acts, "trash", "Delete this model", lambda: self.delete(p["tag"]), T, width=36, height=32)
        c["acts"] = acts
        c["prog"] = ctk.CTkFrame(right, fg_color="transparent", width=250)
        c["bar"] = ctk.CTkProgressBar(c["prog"], mode="determinate", progress_color=ACCENT, fg_color=BORDER, height=8, width=250)
        c["bar"].pack(pady=(6, 2))
        c["bar_lbl"] = ctk.CTkLabel(c["prog"], text="", text_color=MUTED, font=ctk.CTkFont(size=11), anchor="w")
        c["bar_lbl"].pack(side="left")
        FitButton(c["prog"], text=T("Cancel"), width=60, height=22, command=self.cancel.set, **BTN2).pack(side="right")
        return c

    # ---------- what Ollama says: three questions at the same time ----------
    def reload(self):
        d, app = self.d, self.app

        def put(key, value):
            d[key] = value
            if key == "ver":
                d["ver_known"] = True
            self.dirty = True

        def gpu():
            if not hasattr(app, "_vram"):
                app._vram = ollama_models.gpu_gb()
            put("vram", app._vram)

        for target in (lambda: put("ver", ollama_pull.version()), lambda: put("installed", ollama_models.installed()), gpu):
            threading.Thread(target=target, daemon=True).start()

    def start_ollama(self):
        self.msg.configure(text=self.T("Starting Ollama..."), text_color=MUTED)
        threading.Thread(target=lambda: (ollama_pull.start_server(), self.reload()), daemon=True).start()

    # ---------- actions ----------
    def choose(self, p):
        if ollama_pull.has(p["tag"], self.d["installed"]):
            self.use(p["tag"])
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
        self.refresh()

    def use(self, tag):
        self.app.vars["llm_model"].set(tag)
        self.msg.configure(text="")
        self.refresh()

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

    def delete(self, tag):
        T = self.T
        size = next((s for n, s in self.d["installed"] or [] if n == tag), 0)
        if self.busy or not messagebox.askyesno(T("Delete AI model"), T("Delete the AI model '{m}'? This frees about {s} GB of disk "
                                                                         "space. You can download it again later.").format(m=tag, s=f"{size:.1f}")):
            return
        self.msg.configure(text=T("Deleting..."), text_color=MUTED)
        self.busy = "deleting"  # nothing else meanwhile
        self.refresh()

        def work():
            self.deleted = (tag,) + ollama_pull.delete(tag)
        threading.Thread(target=work, daemon=True).start()

    # ---------- screen updates (main thread only) ----------
    def tick(self):
        if not self.winfo_exists():
            return
        if self.dirty:
            self.dirty = False
            self.refresh()
        if self.deleted:
            tag, ok, err = self.deleted
            self.deleted, self.busy = None, None
            T = self.T
            note = " " + T("It was the selected model - choose another one.") if ok and self.app.vars["llm_model"].get().strip() == tag else ""
            self.msg.configure(text=(T("Deleted:") + f" {tag}.{note}") if ok else f"{T('Could not delete the model:')} {T(err)}",
                               text_color=ORANGE if note or not ok else MUTED)
            self.reload()
            self.app.refresh_models()
        elif self.busy and self.busy != "deleting":
            self.show_progress()
            if self.pull.get("end"):
                self.finish()
        self.after(250, self.tick)

    def show_progress(self):
        T, st = self.T, self.pull
        c = self.cards[next(p["key"] for p in llm_catalog.PRESETS if p["tag"] == self.busy)]
        frac, done, total = st.get("frac"), st.get("done_b", 0), st.get("total_b", 0)
        now, (t0, b0) = time.time(), self.last
        if now - t0 >= 3 and done > b0:  # speed over the last few seconds
            speed = (done - b0) / (now - t0)
            self.last = (now, done)
            eta = (total - done) / speed if speed > 0 and total else 0
            st["extra"] = f"   {speed / 1e6:.0f} MB/s" + (f"   {T('left')} {int(eta // 60)}:{int(eta % 60):02d}" if eta else "")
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
        self.refresh()

    def refresh(self):
        T, d = self.T, self.d
        installed, vram, ver = d["installed"], d["vram"], d["ver"]
        if d["ver_known"]:
            self.ollama_lbl.configure(text=(T("Ollama is running") + f" (v{ver})") if ver else T("Ollama is not running"),
                                      text_color=GREEN if ver else ORANGE)
            self.start_btn.configure(state="disabled" if ver else "normal")
        rec, cur = llm_catalog.recommend(vram), self.app.vars["llm_model"].get().strip()
        free_to_act = self.busy is None
        for p in llm_catalog.PRESETS:
            c, have = self.cards[p["key"]], ollama_pull.has(p["tag"], installed)
            c["badge"].configure(text=(T("Recommended") if p["key"] == rec else T("Experimental") if p.get("experimental") else ""),
                                 text_color=ACCENT if p["key"] == rec else ORANGE)
            c["state"].configure(text=T("Installed") if have else T("Not installed"), text_color=GREEN if have else MUTED)
            c["info"].configure(text=f"{p['tag']}   ·   {T('Download')}: {p['gb']:g} GB   ·   {T('graphics memory')}: ~{p['gb'] * 1.2:.0f} GB")
            if llm_catalog.fits(p, vram):
                c["warn"].pack_forget()
            else:
                c["warn"].configure(text=T("Larger than your graphics memory ({v} GB): the analysis would be much slower.").format(v=f"{vram:.0f}"))
                c["warn"].pack(anchor="w", before=c["warn_parent"].winfo_children()[-1])
            if self.busy == p["tag"]:
                c["acts"].pack_forget()
                c["prog"].pack(anchor="e", pady=(6, 0))
                continue
            c["prog"].pack_forget()
            c["acts"].pack(anchor="e", pady=(6, 0))
            label = T("✓ In use") if have and cur == p["tag"] else T("Use this model") if have else T("Download and use")
            c["btn"].configure(text=label, state="normal" if free_to_act and not (have and cur == p["tag"]) else "disabled")
            if have:
                c["del"].pack(side="left", padx=(6, 0))
                c["del"].configure(state="normal" if free_to_act else "disabled")
            else:
                c["del"].pack_forget()
        self.refresh_others(installed, cur, free_to_act)

    def refresh_others(self, installed, cur, free_to_act):
        """Models that are installed but are not one of the choices above (so they can be removed too)."""
        T = self.T
        for w in self.others.winfo_children():
            w.destroy()
        mine = {p["tag"] for p in llm_catalog.PRESETS}
        rest = [(n, s) for n, s in installed or [] if not any(ollama_pull.has(t, [(n, 0)]) for t in mine)]
        if not rest:
            return
        ctk.CTkLabel(self.others, text=T("Other installed models"), text_color=MUTED,
                     font=ctk.CTkFont(size=13, weight="bold")).pack(anchor="w", pady=(0, 4))
        for n, s in rest[:MAX_OTHERS]:
            row = ctk.CTkFrame(self.others, fg_color="transparent")
            row.pack(fill="x", pady=1)
            ctk.CTkLabel(row, text=n, text_color=TEXT, font=ctk.CTkFont(family="Consolas", size=12)).pack(side="left")
            ctk.CTkLabel(row, text=f"{s:.1f} GB", text_color=MUTED, font=ctk.CTkFont(size=11)).pack(side="left", padx=10)
            icon_button(row, "trash", "Delete this model", lambda n=n: self.delete(n), T, width=36, height=28).pack(side="right")
            FitButton(row, text=T("✓ In use") if cur == n else T("Use this model"), width=130, height=28, command=lambda n=n: self.use(n),
                      state="normal" if free_to_act and cur != n else "disabled", **BTN2).pack(side="right", padx=(0, 6))
        if len(rest) > MAX_OTHERS:
            ctk.CTkLabel(self.others, text=T("and {n} more - see 'ollama list' in a terminal.").format(n=len(rest) - MAX_OTHERS),
                         text_color=MUTED, font=ctk.CTkFont(size=11)).pack(anchor="w")

    def close(self):
        self.cancel.set()
        self.app.models_win = None
        self.destroy()
