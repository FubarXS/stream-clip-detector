"""Page switch under the clips. Only one page of cards is built at a time: every card is about a dozen widgets, and
building hundreds of them took minutes (and made scrolling leave artifacts). The clips themselves are all still loaded."""
import customtkinter as ctk

from brand import BTN2, MUTED
from gui_widgets import FitButton

LIST_PAGE = 10     # cards on one page of the list view
GALLERY_ROWS = 4   # rows on one page of the gallery (the page holds rows x columns cards)


def page_size(mode, cols):
    return LIST_PAGE if mode == "list" else GALLERY_ROWS * max(1, cols)


class Pager(ctk.CTkFrame):
    """'< Previous   Page 2 / 9 (clips 11-20 of 85)   Next >'. Empty (1 px) while everything fits on one page.
    Pack it BEFORE the scrolling body (side="bottom"): the body takes the rest of the space."""

    def __init__(self, master, step):
        super().__init__(master, fg_color="transparent", height=1)
        self.prev = FitButton(self, text="", width=110, height=30, command=lambda: step(-1), **BTN2)
        self.label = ctk.CTkLabel(self, text="", text_color=MUTED, font=ctk.CTkFont(size=12))
        self.next = FitButton(self, text="", width=110, height=30, command=lambda: step(1), **BTN2)
        self.shown = False

    def show(self, first, size, total, T):
        if total <= size:
            if self.shown:
                for w in (self.prev, self.label, self.next):
                    w.pack_forget()
                self.shown = False
            return
        pages = (total + size - 1) // size
        last = min(total, first + size)
        self.prev.configure(text="◀  " + T("Previous"), state="normal" if first > 0 else "disabled")
        self.next.configure(text=T("Next") + "  ▶", state="normal" if last < total else "disabled")
        self.label.configure(text=f"{T('Page')} {first // size + 1} / {pages}   ·   {T('Clips')} {first + 1}-{last} {T('of')} {total}")
        if not self.shown:
            self.prev.pack(side="left", pady=(8, 0))
            self.label.pack(side="left", expand=True, pady=(8, 0))
            self.next.pack(side="right", pady=(8, 0))
            self.shown = True
