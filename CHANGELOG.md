# Changelog

All notable changes to Stream Clip Detector, newest first. Every release is one commit whose message is the text
below; the same text is used as the GitHub release notes (see `PROJECT_NOTES.md`, "Changelog / commit messages").

## 0.10.0 - 2026-12-25

- New: the program can update itself. When a newer version is out, it shows what is new and offers "Update", "Later" or "Skip this version". "Update" downloads it, checks that the file is complete, restarts the program and keeps your clips and settings. It only checks and asks; nothing is installed without your click.
- New: "Check now" and "Check for a new version at start" in Settings > General. The check is on by default and asks GitHub for the newest version number. Switch it off if you do not want that.
- If you run the program from the source files, "Open download page" takes you to the new release instead.
- Version 0.10.0.

## 0.9.0 - 2026-12-23

- New: you can delete AI models you no longer use. Every installed model in the "AI models" window has a trash button (it asks first and says how much disk space it frees), and the new list "Other installed models" shows the models you installed yourself, so those can be removed too.
- Changed: the Settings are no longer a separate window. The gear button in the top right corner (now a real gear icon) opens them inside the program, and pressing it again takes you back to where you were.
- New: next to "Pause while these programs run" there is a button "Choose from running programs..." with a list of the programs that are open now (for example DaVinci Resolve), so you do not need to know their names in the Task Manager. "Show all processes" also lists programs that have no window.
- Changed: the "AI models" window has no scrolling area any more. The cards are smaller and the quality and speed bars are drawn lighter. That window was the one where scrolling left stripes on the screen.
- Faster: the state of Ollama and the list of AI models appear sooner. Ollama is asked at once, the graphics card is read separately and no longer holds the list back, the last known state is shown immediately when the program starts, and the log names a step that took more than 2 seconds. The program also talks to Ollama as 127.0.0.1 instead of "localhost", which can cost seconds on Windows.
- Fix: with the program in Czech, the Settings opened in English. Also translated now: "No source", "Stopping...", the elapsed-time line, the download messages in the log, the first lines of the log and of the results, the keyword counter and the "Saved" confirmation.
- Version 0.9.0.

## 0.8.0 - 2026-12-21

- New: the "AI suggestions" section of the Analysis tab has an "AI models..." button. It opens a window with ready-made AI models: Fast (Gemma 3 4B, 3.3 GB), Balanced (12B, 8.1 GB, the default), Accurate (27B, 17 GB) and the newer Gemma 4 12B (7.2 GB), which is marked "Experimental" because it has not been tested with this program yet. Every card shows quality and speed, the download size and the graphics memory the model needs, and the model that fits your graphics card is marked "Recommended". "Download and use" downloads the model through Ollama with a progress bar (speed and time left), so you no longer have to type "ollama pull" in a terminal. The quality and speed ratings are the author's estimates, not measurements, and the AI still judges only from the transcript, not from the picture or the sound.
- New: when you start an analysis and the AI model you chose is missing, the program asks once whether to download it, and does it before the analysis starts (the progress is in the bar at the bottom). If Ollama is installed but not running, the program starts it. Without Ollama, or when you answer "No", the analysis runs without the AI, as before.
- The program checks that there is enough free disk space before it downloads a model.
- Fix: the Clips tab was very slow with many clips in one folder: with a few hundred clips it took minutes to open. It now shows one page at a time (10 clips in the list, 4 rows in the gallery), with "Previous" and "Next" under the clips and the page number between them. All your clips are still loaded: "Copy all posts" copies every clip, the favorites come first, "Favorites only" still works, and the texts you edited stay when you change the page. With 400 clips the tab now opens in about a second.
- New: if the Clips tab needs more than 2 seconds to open, the log says how long reading the files and drawing the page took. If it is still slow for you, send us that line.
- New: a "⚙  Settings" button in the top right corner opens the Settings window. "General" has the interface language and "Reset all", "Files & clips" has the clip file format, cutting, the info and transcript files, "Save clips next to the recording" and "A folder for each stream", and "Performance" has the processor and the Work speed (Quiet mode). The Analysis tab now keeps only what one analysis needs.
- Changed: the Analysis tab shows one part at a time - Source, Selection, Detection or AI - chosen with the buttons above it. Before, all the controls (about 370) sat in one long list, and scrolling it fast lagged and left stripes on the screen. Now only 60 to 80 controls are on the screen at a time, which should end the lag and the stripes. If you still see them, tell us.
- Fix: the program still said version 0.6.0 in release 0.6.1. It now shows the right version at the bottom right and in Settings > General, and the Windows build stops if the tag of a release does not match the version in the program.
- Releases v0.6.2 and v0.7.0 were tagged before their files were uploaded, so they contain the same program as 0.6.1. Everything listed here since 0.6.1 is in this version.
- Version 0.8.0.

## 0.6.1 - 2026-12-19

- New: "Work speed" in the Analysis tab. Set "Mode" to "Quiet (leave room for other programs)" and the analysis works at about half speed, so your graphics card has room for DaVinci Resolve, a game or OBS. It also pauses while a program from "Pause while these programs run" is open (DaVinci Resolve by default), frees the AI model from the graphics memory, and goes on when you close that program. A graphics card cannot give priority to other programs, so this works by waiting and the analysis takes about twice as long. Programs are detected on Windows only. It is off by default ("Full speed") and changes nothing when off.
- New: "A folder for each stream" in "Source & output", on by default. Every recording gets its own folder inside "Save clips to", named after the video; a Twitch link gets "vod_" and its number. The Clips tab then opens only that stream, so it no longer has to read hundreds of clips from one folder, and a new analysis no longer overwrites the results of another stream. "Save clips next to the recording" still takes priority. Clips you made before stay where they are; open them with "Load folder..." in the Clips tab. Switch it off to save into one folder as before.
- A Twitch VOD that an older version downloaded into your main clips folder is found there and is not downloaded again.
- Version 0.6.1.

## 0.6.0 - 2026-11-16

- New: a "Stats" tab before "Analysis". It holds everything about hashtags: "Always add these hashtags", "Proven hashtags", "Hashtag pool size", the YouTube import and the ranking of your hashtags, which is now shown right in the tab instead of a small window.
- New: the program remembers your YouTube import. The next time you start it, the Stats tab shows when you imported, how many videos, and which hashtags did best. The "Analysis" tab shows the strong hashtags under "Game being played".
- New: statistics per game. Every imported video gets a game, guessed from its title and hashtags (or typed by you in "Videos and games"). Hashtags that mostly belong to one game are marked, and are not recommended for other games.
- New: "Add the best hashtags for the game automatically" adds the strongest hashtags of the game you are analysing, plus the strong general ones, to your proven hashtags for that run. It needs the AI switch. It is off by default and changes nothing when off.
- New: "Overview of the channel" shows where your views come from (Shorts feed, search, browsing, hashtags), which weekday and which video length did better.
- "Game being played" moved to "Source & output", next to the recording, because it changes with every stream. "Minimum funny rating" stays in the AI section.
- Version 0.6.0.

## 0.5.6 - 2026-10-31

- New: "Proven hashtags" in the AI section. Type the hashtags that worked well for you (for example #funny #fail). TikTok, YouTube Shorts and Reels posts then start with them, right after the game hashtag, and they fill at most two thirds of a post; the rest still comes fresh from the AI, so you keep learning what works. It needs the AI switch, is empty by default and changes nothing when empty.
- New: "Import YouTube export" and "Hashtag insights" in the AI section. Import the CSV export of your YouTube Shorts; the videos are remembered between starts and every new import adds to them. "Hashtag insights" lists the hashtags whose videos got more views than the videos without them, and "Use the best as proven hashtags" copies the top ones into "Proven hashtags". With fewer than 15 videos the list is only a hint and says so. Nothing is changed automatically.
- Fix: the file windows of "Recording (video file)" and "+  Add finished clip" opened in the same folder, so picking a recording changed where your finished clips were looked for, and the other way round. Each one now remembers its own folder, also after restarting the program. The "Save clips to" window now opens in the folder that is set there.
- Version 0.5.6.

## 0.5.5 - 2026-10-31

- Fix: Instagram Reels posts got up to 8 hashtags, but Instagram has allowed only 5 per post since December 2025. Reels posts now get 5, including your own hashtags from "Always add these hashtags".
- YouTube Shorts posts now get up to 30 hashtags instead of 5. YouTube only ignores the hashtags of a video that has more than 60, so the old limit was lower than it had to be. A Shorts post never gets more than 50.
- Fix: when the AI suggested fewer hashtags for a platform than that platform should get, the post simply had fewer hashtags. The rest is now filled up from the General list.
- The hint next to "Hashtag pool size" now says how many hashtags TikTok, Reels and YouTube Shorts really use.

## 0.5.4 - 2026-10-29

- Fix: a finished clip got no title, description or hashtags when the speech recognition found no speech in it (the AI step was skipped for that clip). The AI now also writes texts for such clips, from the game, the file name and the loudness, and does not make up dialogue.
- New: the log says how much speech was found in a finished clip (number of segments and characters), so an empty transcript is easy to spot.
- Fix: the taskbar icon was still blurry at 125 % and 150 % scaling, because Windows got only one 32 px picture from the window. The picture with the exact size for your screen scaling is now set. If it was pinned to the taskbar, unpin it and pin it again.
- New: the README explains the Windows SmartScreen warning for the unsigned .exe and how to unblock the download.
- Version 0.5.4.

## 0.5.3 - 2026-10-29

- New: the AI can read the whole transcript to find clips. Switch on "Also let the AI read the whole transcript to find clips (slower)" in the AI section. It reads the speech in pieces of about 5 minutes and suggests moments that were not loud and had no trigger words; they are rated like all other candidates. It is off by default and changes nothing when off.
- Version 0.5.3.

## 0.5.2 - 2026-10-27

- Fix: your settings were lost with every new version, because each release unpacks into a new folder (the AI switch is off by default, so clips came out without titles and hashtags). Settings are now kept in %APPDATA%\StreamClipDetector; the first start takes over the file from next to the .exe.
- New: the log and the gallery cards say when AI suggestions are off or failed, instead of showing an empty title.
- Fix: the app icon was blurry at small sizes (title bar, taskbar, file list). Small sizes now use a simpler, bolder clapperboard, and the icon file has a picture for every size Windows asks for (also at 125 % and 150 % scaling).
- Fix: the list and gallery icons are exactly centred and sharp at 100 %.
- Version 0.5.2.

## 0.5.1 - 2026-10-26

- Fix: the AI texts (title, description, hashtags) could disappear from a clip. Edits saved from an earlier run of the same clip, often just empty texts from a run without AI, were put over the new AI texts. They now only apply while the AI texts are unchanged; your own edits still survive a reload.
- Fix: one unexpected value from the AI model (a rating like "8/10", null, JSON inside a code block, hashtags as one string, a cut-off answer) made the clip lose all of its texts. The reply is now read tolerantly, and an unusable answer gets one more try asking for fewer hashtags.
- Fix: an empty speech transcript was saved to the cache and reused, which switched the AI step off for that recording. Empty transcripts are no longer saved or reused.
- Fix: when the AI gave no usable answer for any clip, all clips were dropped from the results. They are now kept without AI texts.
- New: the log says why an AI answer could not be used and for how many clips no texts were written.
- The AI request now sets a context size and a maximum answer length, so a long hashtag list can no longer cut the prompt or the answer off.
- Version 0.5.1.

## 0.5.0 - 2026-10-26

- New: clips window uses icon buttons (trash, edit, copy) and a list/gallery icon switch. Buttons now grow with their text, so longer Czech words are no longer cut off (Delete used to become ".maz..").
- Fix: the gallery view had no cross to remove a clip from the list.
- Fix: the clip file format dropdown (and the speech language, processor and transcription quality choices) stayed in English after switching to Czech.
- Only one source can be filled in: once a video file or a Twitch link is entered, the other field is locked (a clear button switches between them).
- New: "Save clips next to the recording" puts the clips into a folder named after the video, beside it.
- New logo: a clapperboard.
- Version 0.5.0.

## 0.4.1 - 2026-10-22

- Fix: packaged app crashed with UnicodeEncodeError (cp1250) when the output contained characters like an emoji. The helper process now switches its output to UTF-8 itself (PyInstaller ignores PYTHONIOENCODING).
- Fix: console windows flashed open and closed while the packaged app ran ffmpeg/ffprobe. All started programs are now hidden (CREATE_NO_WINDOW).
- Fix: a clip already listed in results.json could be added a second time from the folder scan (without AI texts, shown as "no title") when its stored path differed from the one the window sees. Clips are now matched by file name.
- Errors in the helper process go to the log instead of an "Unhandled exception" dialog.
- Version 0.4.1.

## 0.4.0 - 2026-10-22

- New: Clips tab gallery view (List / Gallery switch) with an Edit window.
- New: in-app clip player (ffmpeg pictures + ffplay sound), seek, pause, 3 sizes.
- New: load clips of any folder with their *_info.txt texts (Load folder...).
- New: clip format option MP4 / MOV / MKV (--format); audio falls back to AAC if the container refuses the codec. All audio tracks are kept.
- New: bigger full-width Analysis / Clips tabs.
- New: app icon in the window and taskbar, desktop shortcut from install.bat, start.bat (replaces spustit.bat).
- New: Windows app build (PyInstaller spec + GitHub Actions workflow, app_main.py).
- Version 0.4.0.

## 0.3.0 - 2026-10-22

- Fix: deleting a clip in the Clips window also deletes its *_info.txt (and the .srt of a finished clip).
- New: the Whisper transcript is saved in <out>/cache/ and reused when the same recording is analyzed again (same video, track, model, language and secret word). Changed keywords do not need a new transcript.
- New: switch "Reuse the saved transcript of this video" in the GUI and --no-transcript-cache in clip_detector.py / analyze_finished.py.
- New file transcript_cache.py; PROJECT_NOTES.md updated.

## 0.2.0 - 2026-10-22

- Fix: clips are now cut with -map 0:v:0 -map 0:a?, so every audio track of the recording (e.g. OBS multitrack 1-6) stays in the clip instead of only one.
- New: each clip gets <clip name>_info.txt next to it (time, why picked, AI rating, title, description, hashtags, transcript). Finished clips get theirs in <out>/finished/. Texts edited in the Clips window are written back to the info file when the window closes.
- New: option to not save transcript files (transcript.txt, .srt and the transcript inside *_info.txt). Speech is still transcribed because trigger words and the AI step need it.
- CLI: --no-transcript-files and --no-info-files (clip_detector.py and analyze_finished.py).
- GUI: two new switches in "Clip selection" (info file, transcript files), saved in settings, included in Reset all, Czech translations added.
- Info file code lives in exports.py so every file stays under ~400 lines.
- Docs: PROJECT_NOTES.md and README.md updated.
