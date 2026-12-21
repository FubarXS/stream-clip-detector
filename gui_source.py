"""Source & output rules of the main window:
- only ONE source at a time (a video file or a Twitch link): once one is filled in, the other field is locked,
- 'Save clips next to the recording': the clips go into a folder named after the video, beside it,
- 'A folder for each stream' (on by default): the clips go into a subfolder of 'Save clips to' named after the recording
  (a Twitch link: vod_<number>). Without it every stream lands in ONE folder - the Clips tab then has to read all of
  them (slow with hundreds of clips) and each analysis overwrites results.json of the previous one."""
import os
import re

from brand import TEXT, DIM


def beside_dir(video):
    """<video folder>/<video name>_clips - one folder per recording, so results.json of different streams never mix."""
    stem = os.path.splitext(os.path.basename(video))[0]
    return os.path.join(os.path.dirname(video), stem + "_clips")


def stream_dir(video, url, base, beside, per_stream):
    """Folder for the results of this source, or None when the folder typed by the user is used as it is."""
    if video and not url:
        if beside:
            return beside_dir(video)
        if per_stream:
            return os.path.join(base, os.path.splitext(os.path.basename(video))[0])
    elif url and not video and per_stream:
        m = re.search(r"videos/(\d+)", url)
        if m:
            return os.path.join(base, "vod_" + m.group(1))
    return None


class SourceMixin:
    """Mixin for the App: call init_source(cfg) before building the window and setup_source() after it."""

    def init_source(self, cfg):
        self.out_custom, self.beside_on = cfg["out"], False  # the folder typed by the user / is 'next to video' active

    def setup_source(self):
        for k in ("video", "url", "out_beside", "out_per_stream"):
            self.vars[k].trace_add("write", self.sync_source)
        self.sync_source()

    def lock_field(self, key, locked):
        entry, buttons = self.fields[key]
        entry.configure(state="disabled" if locked else "normal", text_color=DIM if locked else TEXT)
        for b in buttons:
            b.configure(state="disabled" if locked else "normal")

    def sync_source(self, *_):
        """Called when the video, the link or the 'next to the recording' switch changes (and when the language changes)."""
        V = self.vars
        video, url = V["video"].get().strip(), V["url"].get().strip()
        # exactly one filled in -> lock the other. (Both filled, e.g. from old settings: leave both open so one can be cleared.)
        self.lock_field("video", bool(url) and not video)
        self.lock_field("url", bool(video) and not url)
        hint = ("Only one source is used. Clear the Twitch link to pick a file." if url and not video else
                "Only one source is used. Clear the recording file to use a Twitch link." if video and not url else
                "Both a file and a link are filled in. Clear one of them." if video and url else "")
        self.source_hint.configure(text=self.tr(hint))
        # output folder
        base = self.out_custom if self.beside_on else V["out"].get()  # the folder the user typed
        dest = stream_dir(video, url, base, V["out_beside"].get(), V["out_per_stream"].get())
        active = dest is not None
        if active and not self.beside_on:
            self.out_custom = base  # remember the user's own folder
        if active:
            V["out"].set(dest)
        elif self.beside_on:
            V["out"].set(self.out_custom)
        self.beside_on = active
        self.lock_field("out", active)
        sw = getattr(self, "beside_sw", None)  # lives in the Settings window, which is built on its first opening
        if sw is not None:
            sw.configure(state="disabled" if url and not video else "normal")
