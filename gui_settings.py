"""The Settings window (the gear button in the header): how the PROGRAM works - language, where and how clips are
saved, speed. The Analysis tab keeps only what one analysis needs (source, clip selection, detection, AI).

Built once, on the first click, and afterwards only hidden: its widgets are bound to the shared variables of the main
window, and the helpers register them for 'Reset all' and for the language switch (the window is a child of the main
window, so apply_language reaches it)."""
import customtkinter as ctk

from brand import BG, MUTED, OPTION, SEG, SWITCH, BTN2, VERSION, window_icon
from gui_config import DEVICES, FORMATS, WORK
from gui_widgets import FitButton, Tip

PAGES = ("General", "Files & clips", "Performance")  # the page buttons, left to right (English keys)


def switch(parent, text, var, top=8):
    sw = ctk.CTkSwitch(parent, text=text, variable=var, **SWITCH)
    sw.pack(anchor="w", padx=16, pady=(top, 0))
    return sw


class SettingsMixin:
    """Mixin: opens and builds the Settings window."""

    def open_settings(self):
        win = getattr(self, "settings_win", None)
        if win is None or not win.winfo_exists():
            win = self.settings_win = self.build_settings()
        win.deiconify()
        win.lift()
        win.focus_force()

    def build_settings(self):
        win = ctk.CTkToplevel(self, fg_color=BG)
        win.title(self.tr("Settings"))
        window_icon(win)
        win.geometry("520x560")
        win.minsize(480, 420)
        win.protocol("WM_DELETE_WINDOW", win.withdraw)  # hidden, not destroyed: see the module text
        self.page_seg = ctk.CTkSegmentedButton(win, values=[self.tr(p) for p in PAGES], command=self.show_page, height=38,
                                               font=ctk.CTkFont(size=14, weight="bold"), **SEG)
        self.page_seg.pack(fill="x", padx=16, pady=(14, 10))
        self.pages = {name: ctk.CTkFrame(win, fg_color="transparent") for name in PAGES}
        self.build_general(self.pages["General"])
        self.build_files(self.pages["Files & clips"])
        self.build_performance(self.pages["Performance"])
        self.show_page("General")
        self.sync_source()  # the switch 'next to the recording' follows the current source
        return win

    def show_page(self, choice):
        name = choice if choice in PAGES else PAGES[list(self.page_seg.cget("values")).index(choice)]
        for p in self.pages.values():
            p.pack_forget()
        self.pages[name].pack(fill="both", expand=True, padx=16)
        self.page_name = name
        self.page_seg.set(self.tr(name))

    # ---------- pages ----------
    def build_general(self, page):
        card = self.card(page, "Language")
        self.lab(card, "Interface language", "The language of this program. The recognized speech language is set in the Analysis tab.")
        ctk.CTkOptionMenu(card, values=["English", "Čeština"], variable=self.ui_lang_var, width=140, command=self.set_lang,
                          **OPTION).pack(anchor="w", padx=16, pady=(2, 14))
        card = self.card(page, "Reset")
        ctk.CTkLabel(card, text="Puts every setting back to its default. Your keyword lists, file paths, secret word and AI model "
                                "name stay as they are.", text_color=MUTED, font=ctk.CTkFont(size=11), justify="left",
                     wraplength=420, anchor="w").pack(anchor="w", padx=16, pady=(2, 8))
        FitButton(card, text="↺ Reset all", width=110, height=30, command=self.reset_all, **BTN2).pack(anchor="w", padx=16, pady=(0, 14))
        ctk.CTkLabel(page, text=f"Stream Clip Detector  v{VERSION}", text_color=MUTED,
                     font=ctk.CTkFont(family="Consolas", size=11)).pack(anchor="w", padx=4, pady=(4, 0))

    def build_files(self, page):
        card = self.card(page, "Clip files")
        self.option(card, "Clip file format",
                    "MP4 plays everywhere. If DaVinci Resolve does not show all audio tracks of an MP4 clip (OBS multitrack), "
                    "choose MOV. MKV is the format OBS records in (not supported by the free DaVinci Resolve). All audio tracks "
                    "of the recording are kept in every format.", self.fmt_name, FORMATS)
        switch(card, "Cut video clips (off = timestamps only)", self.vars["cut"], 10)
        switch(card, "Save an info file next to each clip", self.vars["save_info"])
        switch(card, "Save transcript files (.txt, .srt)", self.vars["save_transcript"])
        switch(card, "Reuse the saved transcript of this video", self.vars["reuse_transcript"]).pack_configure(pady=(8, 14))
        card = self.card(page, "Where the clips go")
        self.beside_sw = switch(card, "Save clips next to the recording", self.vars["out_beside"], 10)
        Tip(self.beside_sw, "The clips go into a new folder named after the video (for example 'stream_clips'), right next to "
                            "it - one folder per recording, so several streams never mix. Not used with a Twitch link.")
        stream_sw = switch(card, "A folder for each stream", self.vars["out_per_stream"])
        stream_sw.pack_configure(pady=(8, 14))
        Tip(stream_sw, "Every recording (or Twitch VOD) gets its own subfolder inside 'Save clips to'. The Clips tab then opens "
                       "only that stream, so it stays fast, and a new analysis never overwrites the results of another stream. "
                       "To change the main folder, clear the recording first.")

    def build_performance(self, page):
        card = self.card(page, "Speech recognition")
        self.option(card, "Processor", "GPU (NVIDIA) is much faster. If the GPU fails or you have none, choose CPU "
                    "- slower but works everywhere.", self.dev_name, DEVICES)
        ctk.CTkFrame(card, height=10, fg_color="transparent").pack()
        spd = self.card(page, "Work speed",
                        "The speech recognition and the AI work on your graphics card, and a graphics card cannot give "
                        "priority to other programs. Quiet mode makes the analysis wait as long as it works and pause "
                        "while the programs below are open, so you can edit video or play meanwhile. It takes about twice as long.")
        self.option(spd, "Mode", "Full speed uses the whole graphics card (fastest). Quiet works at about half speed.",
                    self.work_name, WORK)
        self.entry(spd, "Pause while these programs run", "pause_apps", None,
                   "Quiet mode only. Program names as in the Windows Task Manager (Details tab), separated by commas, "
                   "e.g. Resolve.exe, Premiere Pro.exe. The analysis stops while one of them is open, frees the AI model "
                   "from the graphics memory and goes on when you close it.")
        ctk.CTkFrame(spd, height=8, fg_color="transparent").pack()
