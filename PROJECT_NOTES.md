# Project notes (for contributors and for AI assistants starting a new chat)

## RELEASE CHECKLIST - an AI assistant does ALL of this, every time, before handing over files
(The assistant has no memory between chats; this list is the memory. Two releases once shipped with the old version
number because the numbers and the tag were not checked - the program kept saying 0.6.0.)
1. Bump `VERSION` in `brand.py` (bottom right of the window and Settings > General). New feature = minor (0.8.0), fix = patch.
2. New top section `## x.y.z - date` in `CHANGELOG.md`, ending with the item `Version x.y.z.` A version that never really
   shipped (tag on the wrong commit) is merged into the next one.
3. Write `RELEASE_vx.y.z.txt` (the same text, wrapped at 78 characters, in the commit-message format below).
4. A new `.py` module: add it to the file map below and to `hidden` in `stream_clip_detector.spec`.
5. Run `python tools/check_release.py` - it must say OK. Run the headless tests too (see "Testing").
6. Look at GitHub BEFORE packaging (`git ls-remote`, a fresh clone): what the user uploaded may differ from what was handed over.
   Give a zip of ALL files that differ from the GitHub state, not only from the last hand-over.
7. Tell the user the order: upload and commit the files, `git push`, THEN create the tag `vx.y.z` on that commit. A tag made
   before the push points at the old commit and builds the old program (the build now stops with an error in that case).

## What it is
Desktop app (Python 3, CustomTkinter) that finds clip-worthy moments in stream recordings and writes posts for them.
The window never does heavy work itself: it starts helper programs as separate processes and reads their output.

## File map (rule: every file stays under ~400 lines)
| File | Role |
|---|---|
| `clip_gui.py` | Main window: settings, language, clips list loading/saving |
| `gui_layout.py` | Window layout (Stats / Analysis / Clips tab switch, the Analysis tab with its four parts Source / Selection / Detection / AI of which ONE is shown at a time, header with the gear button, bar, footer) |
| `gui_settings.py` | The Settings: a VIEW of the main window (the gear button in the header switches to it and back; `set_view("Settings")`), pages General / Files & clips / Performance, and the program picker (inline list). Built on the first visit, then `apply_language` runs on it (a late-built widget has no translation) |
| `tools/check_release.py` | Release check: VERSION = top of CHANGELOG.md = the tag; the build runs it on every tag |
| `llm_catalog.py` | The AI model presets of the 'AI models' window (tag, download size, quality/speed ratings = the author's estimates, note, `experimental`) + `recommend(vram)`. Data only: change it when better models come out |
| `ollama_pull.py` | Downloads a model through Ollama's `/api/pull` (progress summed over all files, never goes backwards), starts `ollama serve`, free disk space, `has(tag, installed)` |
| `gui_models.py` | The 'AI models' window: compact cards, NO scrolling area, ratings on one canvas, download with progress, delete (also models that are not in the catalog), state read by three threads at once |
| `gui_prepare.py` | The two hooks of the runner: `ask_download` (main thread, asks once) and `prepare` (worker thread: Ollama running? model downloaded?) |
| `processes.py` | Running programs for the picker (PowerShell `Get-Process` with a window title; `tasklist` for all names). Windows only, slow: call from a thread |
| `gui_pager.py` | Page switch of the Clips tab: only one page of cards is built (10 in the list, 4 rows in the gallery). Measured: 400 cards at once = 75-105 s, nearly all of it widget building (reading the files = 0.02 s) |
| `gui_gallery.py` | Gallery view of the Clips tab (compact cards, "Edit" opens the full card in a window) |
| `gui_player.py` | In-app clip player: ffmpeg pictures + ffplay sound, no extra Python packages |
| `app_main.py`, `stream_clip_detector.spec` | Entry point and PyInstaller recipe of the Windows app (`--worker <module>` = helper mode) |
| `install.bat`, `start.bat`, `create_shortcut.ps1` | Install packages + desktop shortcut with the icon, start the program |
| `.github/workflows/build-windows.yml` | Builds the Windows zip files when a `v*` tag is pushed |
| `gui_clips.py` | Clips tab: cards, platform tabs, favorites, delete, copy buttons |
| `gui_runner.py` | Starts/stops the helper processes, shows progress and status |
| `gui_widgets.py` | Tooltip, `FitButton` (never clips its text) and form helpers (cards, sliders, translated dropdowns) |
| `gui_icons.py` | Icons drawn with Pillow at run time (trash, edit, copy, list, gallery), `icon_button`, the list/gallery `ViewToggle` |
| `gui_source.py` | One-source rule (file OR Twitch link) and "save clips next to the recording" |
| `gui_dialogs.py` | Small dialogs (game question) |
| `updater.py` | Self-update: latest GitHub release, download, SHA-256 check, PowerShell swap script (replaces only what is in the zip; `clips` in the program folder survives). Result in `DATA/update_log.txt`. Needs the asset names and the `StreamClipDetector/` folder of `build-windows.yml` |
| `gui_update.py` | The update window and the check at start |
| `gui_config.py` | Defaults, option lists, reasons for defaults |
| `gui_strings.py` | Czech texts (English text is the key) |
| `brand.py` | ALL colors/styles (FubarXS brand: magma orange on black, no purple/blue) |
| `clip_detector.py` | The detection engine (loudness, speech, secret word, picking, cutting) |
| `keywords.py` | Default trigger words (kept tiny so the window does not import numpy) |
| `calibrate.py` | Loudness check ("Measure my loudness") |
| `llm_judge.py` | Optional AI step via Ollama (rating, texts, hashtags, platform adaptation) |
| `llm_scan.py` | Optional: the AI reads the transcript in ~5 min pieces and names clip candidates that loudness and trigger words missed (`--ai-scan`) |
| `llm_parse.py` | Tolerant reading of the AI reply (JSON in a fence, "8/10", hashtags as one string, cut-off answers) |
| `hashtag_stats.py` | Reads the YouTube Studio CSV export (made by the Tampermonkey script in `tools/`), keeps the videos, their games and the date of the last import in `youtube_stats.json` in `DATA`, ranks hashtags by median views with vs. without (overall or per game), marks game hashtags, `best()` = hashtags to use for a game, `overview()` = view sources / weekday / length (no window code) |
| `gui_stats.py` | The Stats tab: YouTube data, hashtag settings (own, proven, pool size, automatic), strongest hashtags per game, ranking, channel overview, video list with a game per video |
| `gui_insights.py` | "Import YouTube export" (file window + merge) and the hint line under "Game being played" in the Analysis tab |
| `platforms.py` | Per-platform rules (hashtag counts, title length) and text building; the AI prompt for the platform texts is built from the same table |
| `tools/analyze_hashtags.py` | Separate command-line script (not used by the window): reads CSV exports from YouTube Studio and reports which hashtags go with more views |
| `analyze_finished.py` | Analysis of already finished clips |
| `transcript_cache.py` | Saves/reuses the Whisper transcript per recording in `<out>/cache/` |
| `quiet.py` | Quiet mode: duty cycle (waits as long as it works) and pause while chosen programs run (DaVinci Resolve...); `quiet.tick()` is called between two pieces of work |
| `exports.py` | Thumbnails, `.srt`, `posts.txt`, `*_info.txt` per clip |
| `ollama_models.py` | Lists installed Ollama models and GPU memory |
| `make_icon.py`, `make_assets.py` | Generate `icons/` |

## Data flow
GUI -> subprocess `clip_detector.py` (or `analyze_finished.py`) -> prints progress lines (`@@...` = status line,
`@@MEASURE {json}` = loudness check result) -> writes `results.json` / `finished.json`, clips, `thumbs/`, `posts.txt`.
The Clips tab reads the JSON files; favorites and typed edits are written back into them.

## Conventions

- AI models: the default stays `gemma3:12b`, the only model the prompts were tested with. Gemma 4 is in the catalog as `experimental` because its behaviour with the JSON prompts (and its optional thinking mode, which would make every request slower) is untested - `llm_judge` sends no `think` option. Test against a fake Ollama (`/api/version`, `/api/tags`, streamed NDJSON `/api/pull`); point `ollama_pull.BASE` and `ollama_models.installed(url)` at it.
- Clips tab: `ClipsPanel.refresh` builds only `shown[first:first + size]`; `first` is reset to 0 by `load_clips` and the favorites switch, kept by mode changes and window resizes. Everything that must see ALL clips (copy all, saving, favorites) works on `ClipsPanel.items`/`it["edits"]`, never on the cards (`states`), which exist for one page only. Thumbnails are cached (`_imgs`). There is no clip index file: reading the folder was measured at 0.02 s for 400 clips (Linux); `load_clips` logs a line when it takes > 2 s on a user's PC, which decides whether an index is worth adding.
- Quiet mode (`--quiet`, `--pause-apps`, see `quiet.py`): the heavy work runs on the GPU, which has no priority levels, so the only lever is waiting. `quiet.tick()` is called per transcribed segment (`clip_detector.transcribe`) and per AI request (`llm_judge`, `llm_scan`). The helper processes already have a lower CPU priority (`LOWPRI`); Ollama is a separate server and is not covered by it. Program detection uses `tasklist` (Windows only).
- Output folder: with 'A folder for each stream' (default) `gui_source.stream_dir` points `out` at `<Save clips to>/<recording name>` or `<...>/vod_<id>`; the user's own folder is kept in `out_custom`. 'Next to the recording' wins over it. The Clips tab reads only the folder of the current `out`.
- Helper processes are started with `gui_config.worker_cmd(module, ...)` (works from source and inside the packaged .exe).
- Clips tab: the list can come from `results.json`, `finished.json` and from scanning the folder for `clip_*` / `marker_*` files
  (`exports.scan_folder`, texts from `*_info.txt`; favorites are stored in the info file as `Favorite: yes`).
- Clip container is chosen with `--format mp4|mov|mkv`; `exports.cut` falls back to AAC audio when the container refuses the codec.
- Deleting a clip in the Clips window also deletes its `_info.txt` (and the `.srt` of a finished clip).
- A second analysis of the same recording reuses the saved transcript (`--no-transcript-cache` forces a new one).
- Clips are cut with `-map 0:v:0 -map 0:a?` so every audio track of the recording (OBS multitrack) stays in the clip.
- Each clip gets `<clip name>_info.txt` (time, why, AI notes, title, description, hashtags, transcript). Finished clips: `<out>/finished/`.
  Edits in the Clips window are written back to it on close. Switches: `--no-info-files`, `--no-transcript-files` (speech is still analyzed).
- UI text is English in the code; Czech lives in `gui_strings.py` (lookup by the English text).
- Static widget texts are translated by walking the widget tree; texts built at runtime use `self.tr(...)`.
- Pillow is optional (nicer visuals); the app must work without it (icon buttons then show a short translated word).
- Use `FitButton` instead of `ctk.CTkButton` for buttons with text: its `width` is only a minimum, so longer Czech words never get cut off.
  Small fixed-size buttons (the corner cross, the star) stay `ctk.CTkButton`.
- Dropdowns (`Blocks.option`) keep the ENGLISH key in their variable (the program looks it up) and show it translated; new option
  texts need a Czech entry in `gui_strings.py`.
- Source rules: only one of "Recording" / "Twitch link" can be filled (the other field is locked). "Save clips next to the recording"
  writes into `<video folder>/<video name>_clips`; `settings.json` keeps the user's own folder (`out`) plus `out_beside`.
- Never write a file before the new content is computed (a failed read once emptied a file).
- Settings (`gui_settings.json`), `run_config.json` and `crash_log.txt` live in `DATA` (`gui_config.py`): `%APPDATA%\StreamClipDetector`
  in the packaged app, next to the code when run from source. Every release unpacks into a NEW folder, so settings next to the
  .exe started from the defaults each time (the AI switch is off by default -> clips without titles and hashtags). Versions up to
  0.5.1 kept them next to the .exe; the first start copies that file over once.
- AI scan (`--ai-scan`, off by default): finds candidates only. They join the normal ones and get the same detailed rating, so
  the AI never decides alone what is kept. It adds at most `--top` candidates, none closer than one clip length to another,
  and drops times that are not in the piece it was shown (invented). The reason is added to a clip's `why` only AFTER judging,
  so the judge is not told "the AI picked this". Costs about one model call per 5 minutes of speech (3 h stream = ~40 calls).
  Not cached yet: running the analysis again repeats the scan.
- Proven hashtags (`proven_tags`, `--proven-tags`): used for every platform right after the must-tags and the game hashtag, at most `PROVEN_SHARE` (2/3) of a post,
  so a third stays fresh from the AI. Empty = nothing changes. The insights window never changes the hashtags by itself; it only copies hashtags into this field.
- Stats tab (0.6.0): the hashtag settings moved out of the AI card; "Game being played" moved to the Source card (it changes per recording).
  Videos of the YouTube import get a game (guessed from title/hashtags with `guess_game`, or typed by hand; a re-import keeps it).
  A hashtag is a *game hashtag* when >= 80 % of the videos that use it belong to one game and >= 3 other videos exist (`tag_games`);
  `best(store, game)` = strong hashtags of that game + strong general ones, never the game hashtags of other games.
  "Add the best hashtags for the game automatically" (`auto_tags`, off by default, needs the AI switch) appends `best()` to the proven hashtags
  for THAT RUN only (`RunnerMixin.with_auto_tags`); the proven-hashtags field itself is never changed by it. The import survives restarts.
- The last folder of the video, finished-clip and YouTube-export file windows is remembered separately (`video_dir`, `clips_dir`, `stats_dir` in the settings).
- The AI texts are optional: with the switch off the log says so and gallery cards say "AI was off or failed" instead of an empty title.
- Icons: `make_icon.py` makes two glyphs - the detailed clapperboard (>= 64 px) and a fat one with 4 stripes for 16-48 px - and writes
  `app.ico` with one hand-made picture per size (16, 20, 24, 32, 40, 48, 64, 128, 256; Windows asks for 20/24/40 at 125/150/250 %).
  Small sizes are shrunk with HAMMING, not LANCZOS (LANCZOS puts a bright ring next to hard edges). `brand.window_icon` passes
  all PNG sizes to Tk. The list/gallery icons in `gui_icons.py` are laid out in 4/3 units = 1 px at 18 px, so they are crisp at 100 %.

## Changelog / commit messages

Every release is ONE commit whose message is the changelog; the same text is used as the GitHub release notes. `CHANGELOG.md` collects the same texts, newest first: add the new release at the TOP in the same commit (a `- ` item per `* ` item, heading `## <version> - <date>`). Format of the commit message:

- First line: `v<version>` (for example `v0.5.4`). Then a list.
- Each item starts with `* ` and a label: `New:`, `Fix:`. A small change without a label is allowed (for example a changed
  default). Wrap lines at about 78 characters; continuation lines are not indented.
- Write for the streamer who uses the program, not for developers: say what the person sees or can now do, in plain
  English, with the exact names of switches and buttons in quotes (for example "Also let the AI read the whole transcript
  to find clips (slower)"). For a fix, say what went wrong and how it behaves now. No file or function names.
- When a new feature is optional, say where to switch it on, what it does, and that it is off by default and changes
  nothing when off.
- The last item is always `* Version <version>.` and the same number is set in `VERSION` in `brand.py`.
- Order the items by importance; the "Version" item is last.

Example (v0.5.3):

```
v0.5.3
* New: the AI can read the whole transcript to find clips. Switch on "Also let
the AI read the whole transcript to find clips (slower)" in the AI section. It
reads the speech in pieces of about 5 minutes and suggests moments that were
not loud and had no trigger words; they are rated like all other candidates.
It is off by default and changes nothing when off.
* Version 0.5.3.
```

## Rules learned the hard way
- Never put a tall stack of CTk widgets into a scrolling area: scrolling it fast lags and leaves stripes on some PCs (every CTk widget is several Windows windows; a label is three). Show one part at a time (Analysis tab sections), paginate lists (Clips), or draw many small things on ONE canvas (the ratings in the AI models window).
- Build rarely used screens on first use, and run `apply_language` right after (a late-built widget is not translated otherwise; the Settings once stayed English in a Czech program). Check with a test that switches to Czech FIRST and then opens everything.
- Slow things (Ollama, nvidia-smi, PowerShell) go to threads, each answer is shown when it arrives; remember the last answer on disk and show it at once.
- Use 127.0.0.1, not localhost, for Ollama.

## Known quirk
In headless tests (xvfb) a Tk callback of a clip thumbnail sometimes fails with `lambda() missing 1 required positional argument: 'e'`
(seen with customtkinter 5.2.2 and 6.0.0, not reproducible on demand, only after cards were rebuilt many times). Nothing happens
(the exception is swallowed, no clip is played); presumably a Tcl command name was reused after a widget was destroyed. Do not "fix" it
with `lambda e=None:` - a stale call would then really play a clip. Report it if it ever shows up on a real PC.

## Testing without a screen
Test servers that live in the same process as the window (a fake Ollama) can deadlock the test: a server thread that finalizes a Tk object waits for the Tk thread, which waits for the server. Call anything that blocks on the network from a thread while the test keeps running `app.update()`.
Use `xvfb-run` on Linux for the window; a small fake Ollama HTTP server for the AI step; replace `clip_detector.transcribe`
with a function returning fake segments (Whisper models are not needed to test the flow).

## Known limits
- The packaged Windows app is built by GitHub Actions and was only tested on Linux (build, helper mode, window start); the sound
  of the in-app player needs ffplay (bundled in the Windows zip; for a source install it comes with the ffmpeg download).
- Each stream analysis rewrites `results.json` in its output folder (use a folder per stream).
- Hashtag recommendations are an AI estimate; no live trend data. The Stats tab ranking needs about 15 videos (and 3 with and 3 without a hashtag) before it says anything; per game even more. Limits: YouTube ignores ALL hashtags above 60 (YouTube Help), Instagram allows 5 since Dec 2025;
  the TikTok number is from third-party guides and not verified. Shorts get 30 of the General list (`rec` in `platforms.py`); that number is a choice, not proven to add reach.
  `tools/analyze_hashtags.py` needs roughly 15+ videos with different hashtag sets before it says anything useful.
- Not tested on macOS/Linux; the window is developed for Windows.
