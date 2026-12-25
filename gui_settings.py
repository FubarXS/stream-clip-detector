"""Settings: how the PROGRAM works - language, where and how clips are saved, speed. It is a view of the main window
(the gear button in the header switches to it and back), not another window. The Analysis tab keeps only what one
analysis needs (source, clip selection, detection, AI).

Built on the first visit, so the start of the program is not slower. Its widgets are bound to the shared variables of the
main window, and the helpers register them for 'Reset all'. A late-built widget has no translation yet:
set_view calls apply_language right after the build."""
import threading
import tkinter as tk
import customtkinter as ctk

import processes
from brand import MUTED, OPTION, SEG, SWITCH, BTN2, VERSION, INPUT, TEXT, SEL, BORDER, BORDER_H
from gui_config import DEVICES, FORMATS, WORK
from gui_widgets import FitButton, Tip
from gui_update import check_updates

PAGES = ("General", "Files & clips", "Performance")  # the page buttons, left to right (English keys)
WIDTH = 620  # the pages are a column of this width on the left; the window is much wider than a form needs


def switch(parent, text, var, top=8):
    sw = ctk.CTkSwitch(parent, text=text, variable=var, **SWITCH)
    sw.pack(anchor="w", padx=16, pady=(top, 0))
    return sw


class SettingsMixin:
    """Mixin: builds the Settings view and the program picker."""

    def build_settings_panel(self):
        panel = ctk.CTkFrame(self, fg_color="transparent")
        self.page_seg = ctk.CTkSegmentedButton(panel, values=[self.tr(p) for p in PAGES], command=self.show_page, height=38,
                                               width=WIDTH, font=ctk.CTkFont(size=14, weight="bold"), **SEG)
        self.page_seg.pack(anchor="nw", pady=(4, 12))
        self.pages = {}
        for name in PAGES:
            page = ctk.CTkFrame(panel, fg_color="transparent", width=WIDTH)
            ctk.CTkFrame(page, width=WIDTH, height=1, fg_color="transparent").pack()  # the column keeps its width
            self.pages[name] = page
        self.build_general(self.pages["General"])
        self.build_files(self.pages["Files & clips"])
        self.build_performance(self.pages["Performance"])
        self.page_name = "General"
        self.show_page("General")
        return panel

    def show_page(self, choice):
        name = choice if choice in PAGES else PAGES[list(self.page_seg.cget("values")).index(choice)]
        for p in self.pages.values():
            p.pack_forget()
        self.pages[name].pack(anchor="nw")
        self.page_name = name
        self.page_seg.set(self.tr(name))

    # ---------- pages ----------
    def build_general(self, page):
        card = self.card(page, "Language")
        self.lab(card, "Interface language", "The language of this program. The recognized speech language is set in the Analysis tab.")
        ctk.CTkOptionMenu(card, values=["English", "Čeština"], variable=self.ui_lang_var, width=140, command=self.set_lang,
                          **OPTION).pack(anchor="w", padx=16, pady=(2, 14))
        card = self.card(page, "Updates")
        switch(card, "Check for a new version at start", self.vars["check_updates"], top=2)
        FitButton(card, text="Check now", width=110, height=30, command=lambda: check_updates(self, manual=True),
                  **BTN2).pack(anchor="w", padx=16, pady=(8, 14))
        card = self.card(page, "Reset")
        ctk.CTkLabel(card, text="Puts every setting back to its default. Your keyword lists, file paths, secret word and AI model "
                                "name stay as they are.", text_color=MUTED, font=ctk.CTkFont(size=11), justify="left",
                     wraplength=WIDTH - 60, anchor="w").pack(anchor="w", padx=16, pady=(2, 8))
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
        self.sync_source()  # the switch 'next to the recording' follows the current source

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
                   "Quiet mode only. The analysis stops while one of these programs is open, frees the AI model from the "
                   "graphics memory and goes on when you close it. Use the button below to pick them from the programs that "
                   "are running now - no need to know their names.")
        FitButton(spd, text="Choose from running programs...", width=240, height=30, command=self.toggle_picker,
                  **BTN2).pack(anchor="w", padx=16, pady=(4, 10))
        self.build_picker(spd)

    # ---------- the program picker (an inline list, not a window) ----------
    def build_picker(self, card):
        self.picker, self.picker_items, self.picker_job = ctk.CTkFrame(card, fg_color="transparent"), [], None
        ctk.CTkLabel(self.picker, text="Open the program first (for example DaVinci Resolve), then pick it from the list.",
                     text_color=MUTED, font=ctk.CTkFont(size=11), justify="left", wraplength=WIDTH - 60,
                     anchor="w").pack(anchor="w", padx=16)
        box = ctk.CTkFrame(self.picker, fg_color="transparent")
        box.pack(fill="x", padx=16, pady=(6, 6))
        self.picker_list = tk.Listbox(box, selectmode="extended", height=9, bg=INPUT, fg=TEXT, selectbackground=SEL,
                                      selectforeground=TEXT, highlightthickness=1, highlightbackground=BORDER,
                                      highlightcolor=BORDER_H, bd=0, activestyle="none", exportselection=False,
                                      font=("Segoe UI", 10))
        bar = ctk.CTkScrollbar(box, command=self.picker_list.yview, button_color=BORDER, button_hover_color=BORDER_H)
        self.picker_list.configure(yscrollcommand=bar.set)
        self.picker_list.pack(side="left", fill="x", expand=True)
        bar.pack(side="left", fill="y")
        row = ctk.CTkFrame(self.picker, fg_color="transparent")
        row.pack(fill="x", padx=16, pady=(0, 14))
        self.picker_all = tk.BooleanVar(value=False)
        sw = switch(row, "Show all processes", self.picker_all, 0)
        sw.configure(command=self.refresh_picker)
        sw.pack_configure(side="left")
        FitButton(row, text="Add selected", width=110, height=30, command=self.picker_add, **BTN2).pack(side="right")
        FitButton(row, text="Refresh", width=80, height=30, command=self.refresh_picker, **BTN2).pack(side="right", padx=(0, 8))

    def toggle_picker(self):
        if self.picker.winfo_ismapped():
            self.picker.pack_forget()
            return
        self.picker.pack(fill="x")
        self.refresh_picker()

    def refresh_picker(self):
        """Read the running programs in a thread (a second or more) and show them when they arrive."""
        self.picker_list.delete(0, "end")
        self.picker_list.insert("end", "  " + self.tr("Loading..."))
        allp, result = self.picker_all.get(), {}

        def work():
            result["rows"] = [(n, n) for n in processes.all_names()] if allp else [(n, f"{t}   -   {n}") for n, t in processes.apps()]

        def check():
            if "rows" not in result:
                self.picker_job = self.after(150, check)
                return
            self.picker_items = [n for n, _ in result["rows"]]
            self.picker_list.delete(0, "end")
            for _, shown in result["rows"]:
                self.picker_list.insert("end", "  " + shown)
            if not result["rows"]:
                self.picker_list.insert("end", "  " + self.tr("Nothing found (this list works on Windows)."))

        if self.picker_job:
            self.after_cancel(self.picker_job)
        threading.Thread(target=work, daemon=True).start()
        self.picker_job = self.after(150, check)

    def picker_add(self):
        var = self.vars["pause_apps"]
        names = [x.strip() for x in var.get().split(",") if x.strip()]
        for i in self.picker_list.curselection():
            if i < len(self.picker_items) and self.picker_items[i].lower() not in (n.lower() for n in names):
                names.append(self.picker_items[i])
        var.set(", ".join(names))
