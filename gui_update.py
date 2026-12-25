"""The update window: what is new, download with progress, restart. Network work runs in threads; the window
reads their results with after(), because Tk must only be touched from the main thread."""
import threading
import webbrowser
from tkinter import messagebox
import customtkinter as ctk

import updater
from brand import BG, TEXT, MUTED, BOX, BTN2, ACCENT, BORDER, BrandButton
from gui_widgets import FitButton


def check_updates(app, manual=False):
    """At start (manual=False) errors and skipped versions stay silent; the button in Settings says what it found."""
    result = {}

    def work():
        try:
            result["info"] = updater.check()
        except Exception as e:
            result["error"] = str(e)

    def wait():
        if not result:
            app.after(200, wait)
            return
        info = result.get("info")
        if info and (manual or info["version"] != app.vars["skip_version"].get()):
            UpdateWindow(app, info)
        elif manual:
            text = app.tr("Could not check for updates.") if "error" in result else app.tr("You have the newest version.")
            messagebox.showinfo(app.tr("Updates"), text)

    threading.Thread(target=work, daemon=True).start()
    app.after(200, wait)


class UpdateWindow(ctk.CTkToplevel):
    def __init__(self, app, info):
        super().__init__(app, fg_color=BG)
        self.app, self.info, self.cancel, self.state_ = app, info, False, {}
        self.auto = updater.can_install(info)
        T = app.tr
        self.title(T("Updates"))
        self.geometry(f"640x420+{app.winfo_rootx() + 160}+{app.winfo_rooty() + 120}")
        ctk.CTkLabel(self, text=f"{T('A new version is available:')} {info['version']}", text_color=TEXT,
                     font=ctk.CTkFont(size=15, weight="bold")).pack(anchor="w", padx=20, pady=(18, 8))
        notes = ctk.CTkTextbox(self, wrap="word", height=230, **BOX)
        notes.insert("end", info["notes"])
        notes.configure(state="disabled")
        notes.pack(fill="both", expand=True, padx=20)
        self.status = ctk.CTkLabel(self, text="", text_color=MUTED)
        self.status.pack(anchor="w", padx=20)
        self.bar = ctk.CTkProgressBar(self, progress_color=ACCENT, fg_color=BORDER)
        self.bar.set(0)
        self.bar.pack(fill="x", padx=20)
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(fill="x", padx=20, pady=16)
        self.go = BrandButton(row, T("Update") if self.auto else T("Open download page"), self.start, width=190 if self.auto else 270, height=34)
        self.go.pack(side="right")
        FitButton(row, text=T("Later"), width=90, height=34, command=self.close, **BTN2).pack(side="right", padx=10)
        FitButton(row, text=T("Skip this version"), width=130, height=34, command=self.skip, **BTN2).pack(side="left")
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.after(200, self.lift)

    def close(self):
        self.cancel = True
        self.destroy()

    def skip(self):
        self.app.vars["skip_version"].set(self.info["version"])
        self.app.save_cfg()
        self.close()

    def start(self):
        if not self.auto:
            webbrowser.open(updater.PAGE)
            self.close()
        elif self.app.running:
            self.status.configure(text=self.app.tr("Wait for the analysis to finish, then press Update again."))
        elif not self.state_:
            self.state_ = {"pct": 0.0}
            self.status.configure(text=self.app.tr("Downloading the update..."))
            threading.Thread(target=self.work, daemon=True).start()
            self.after(200, self.wait)

    def work(self):
        try:
            self.state_["new"] = updater.download(self.info, lambda p: self.state_.update(pct=p), lambda: self.cancel)
        except Exception as e:
            self.state_["error"] = str(e)

    def wait(self):
        s = self.state_
        self.bar.set(min(1.0, s["pct"]))
        if "error" in s:
            self.status.configure(text=f"{self.app.tr('The update failed:')} {s['error'][:60]}")
            self.state_ = {}  # Update can be pressed again
        elif "new" not in s:
            self.after(200, self.wait)
        elif self.app.running:  # an analysis was started during the download
            self.status.configure(text=self.app.tr("Wait for the analysis to finish, then press Update again."))
            self.state_ = {}
        elif s["new"]:
            try:
                updater.install(s["new"])
            except OSError as e:
                self.status.configure(text=f"{self.app.tr('The update failed:')} {e}")
                return
            self.app.on_close()
