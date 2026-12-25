"""Czech texts for the GUI. The English text is the key; missing keys simply stay English.
To add a language: add another dict and extend tr()."""
CS = {
    "Finds the best moments in your stream recordings. Free and runs on your PC.": "Najde nejlepší momenty ve tvých záznamech streamu. Zdarma a běží na tvém PC.",
    "Source & output": "Zdroj a výstup", "Clip selection": "Výběr klipů", "Detection signals": "Signály detekce",
    "AI suggestions (optional)": "AI návrhy (nepovinné)", "Secret word": "Tajné slovo", "Trigger words": "Trigger slova",
    "Recording (video file)": "Záznam (video soubor)", "...or Twitch VOD link": "...nebo odkaz na Twitch VOD", "Save clips to": "Kam uložit klipy",
    "Browse": "Vybrat", "Max clips": "Max. počet klipů", "Strictness": "Přísnost výběru", "Seconds before peak": "Sekund před vrcholem",
    "Seconds after peak": "Sekund po vrcholu", "Min. gap between clips": "Min. odstup klipů", "Cut video clips (off = timestamps only)": "Vystřihnout klipy (vypnuto = jen časy)",
    "Loudness detection (shouting, laughing)": "Detekce hlasitosti (křik, smích)", "Minimum loudness jump": "Minimální skok hlasitosti",
    "Speech detection (trigger words)": "Detekce řeči (trigger slova)", "Transcription quality": "Kvalita přepisu", "Speech language": "Jazyk řeči",
    "Processor": "Procesor", "Rate clips, suggest hashtags and memes": "Ohodnotit klipy, navrhnout hashtagy a memy", "Ollama model name": "Název modelu Ollama",
    "Minimum funny rating": "Minimální hodnocení vtipnosti", "Seconds to look back": "Kolik sekund zpět vzít",
    "Save": "Uložit", "Open folder": "Otevřít složku", "▶  Start analysis": "▶  Spustit analýzu", "■  Stop": "■  Stop", "Ready": "Připraveno",
    "↺ Reset all": "↺ Obnovit vše", "Reset to default": "Obnovit výchozí hodnotu", "Cancelled.": "Zrušeno.", "Finished. See the Results tab.": "Hotovo. Podívej se do záložky Results.",
    "Reset": "Obnovit", "Reset all settings to their defaults? Your keyword lists, file paths, secret word and AI model name stay as they are.": "Obnovit všechna nastavení na výchozí? Seznamy slov, cesty, tajné slovo a název AI modelu zůstanou.",
    "No results found.": "Žádné výsledky.", "No clips found. Try a lower Strictness or Minimum loudness jump.": "Žádné klipy. Zkus nižší přísnost nebo nižší skok hlasitosti.",
    "Why picked:": "Proč vybráno:", "AI rating:": "Hodnocení AI:", "Funniest moment:": "Nejvtipnější moment:", "Evidence:": "Citát:",
    "⚠ not found in the transcript - the AI may be wrong": "⚠ v přepisu nenalezeno - AI se může mýlit", "Title:": "Název:", "Hashtags:": "Hashtagy:",
    "Measurement finished. See the Log.": "Měření dokončeno. Podívej se do záložky Log.",
    "Game being played": "Hraná hra", "Always add these hashtags": "Vždy přidat tyto hashtagy",
    "The game in this recording, e.g. Project Zomboid. The AI adds hashtags for the game, its genre and its community.": "Hra v tomto záznamu, např. Project Zomboid. AI přidá hashtagy pro hru, její žánr a komunitu.",
    "Your own hashtags for every clip, e.g. #yourchannel. Separate with spaces. They are added at the end of the list.": "Tvoje vlastní hashtagy ke každému klipu, např. #tvujkanal. Odděl je mezerou. Přidají se na konec seznamu.",
    "Clips": "Klipy", "Clips window": "Okno s klipy", "▶  Play clip": "▶  Přehrát klip", "Copy all posts": "Kopírovat všechny příspěvky",
    "Hashtags are ordered broad → niche (an AI estimate). You can edit any text, then copy. All texts are also saved in posts.txt.": "Hashtagy jsou řazené od širokých k nišovým (odhad AI). Texty můžeš upravit a pak zkopírovat. Všechny texty jsou i v posts.txt.",
    "Description": "Popisek", "Hashtags": "Hashtagy", "hashtags": "hashtagů", "Copy top 5": "Kopírovat top 5", "Copy top 10": "Kopírovat top 10",
    "Copy all tags": "Kopírovat všechny tagy", "Copy full post": "Kopírovat celý příspěvek", "Copied ✓": "Zkopírováno ✓",
    "Show transcript": "Zobrazit přepis", "Hide transcript": "Skrýt přepis", "(no preview)": "(bez náhledu)", "MARKER": "ZNAČKA",
    "No clip file": "Soubor klipu chybí", "This clip was not cut (the option 'Cut video clips' was off).": "Tento klip nebyl vystřižen (volba 'Cut video clips' byla vypnutá).",
    "No results yet. Run an analysis first.": "Zatím žádné výsledky. Nejdřív spusť analýzu.",
    "+  Add finished clip": "+  Přidat hotový klip", "FINISHED": "HOTOVÝ KLIP", "General": "Obecné", "Title": "Název", "recommended": "doporučeno",
    "Busy": "Probíhá analýza", "An analysis is already running. Wait for it to finish or press Stop.": "Analýza už běží. Počkej na dokončení nebo dej Stop.",
    "Finished clips analyzed. See the Clips window.": "Hotové klipy analyzovány. Podívej se do okna s klipy.",
    "No clips yet. Click '+ Add finished clip' to analyze a clip you already have (for example exported from DaVinci Resolve), or run a stream analysis in the main window.": "Zatím tu nejsou žádné klipy. Klikni na '+ Přidat hotový klip' a analyzuj klip, který už máš (třeba exportovaný z DaVinci Resolve), nebo spusť analýzu streamu v hlavním okně.",
    "Analysis": "Analýza", "Reload": "Znovu načíst", "Refresh": "Obnovit",
    "Ollama is not running or not installed. Start it, then press Refresh.": "Ollama neběží nebo není nainstalovaná. Spusť ji a stiskni Obnovit.",
    "No models installed yet. In a terminal run: ollama pull <model name>": "Zatím není nainstalovaný žádný model. V terminálu spusť: ollama pull <název modelu>",
    "Installed:": "Nainstalováno:", "GPU memory": "Paměť grafiky",
    "* = probably too large for your GPU memory (much slower).": "* = pravděpodobně větší než paměť tvé grafiky (mnohem pomalejší).",
    "Any model you installed with 'ollama pull' (see 'ollama list'). All Ollama models are free to download; the limit is your GPU memory - bigger models understand humor better but are slower, and models larger than your GPU memory are much slower.": "Libovolný model nainstalovaný přes 'ollama pull' (viz 'ollama list'). Všechny modely Ollama se stahují zdarma; limitem je paměť grafiky - větší modely chápou humor líp, ale jsou pomalejší, a modely větší než paměť grafiky jsou mnohem pomalejší.",
    "(no preview - install Pillow: py -m pip install pillow)": "(bez náhledu - nainstaluj Pillow: py -m pip install pillow)",
    "☆ Favorite": "☆ Oblíbené", "★ Favorite": "★ Oblíbené", "Delete": "Smazat", "Favorites only": "Jen oblíbené", "Delete clip": "Smazat klip",
    "Remove this clip?": "Odebrat tento klip?",
    "Yes = delete the file from disk and remove it from the list\nNo = only remove it from the list\nCancel = do nothing": "Ano = smazat soubor z disku a odebrat ze seznamu\nNe = jen odebrat ze seznamu\nZrušit = nedělat nic",
    "No favorites yet. Click ☆ Favorite on a clip.": "Zatím žádné oblíbené. Klikni u klipu na ☆ Oblíbené.",
    "Audio track for analysis": "Zvuková stopa pro analýzu",
    "Recordings from OBS can contain several audio tracks. Track 1 is usually everything mixed (game, music and voice). If your microphone is on its own track (for example track 2), choose it: loudness and speech are then measured from your voice only, which usually gives much better clips. A Twitch VOD normally has only one track.": "Záznamy z OBS mohou mít víc zvukových stop. Stopa 1 bývá všechno smíchané (hra, hudba a hlas). Pokud máš mikrofon na vlastní stopě (třeba 2), vyber ji: hlasitost i řeč se pak měří jen z tvého hlasu, což obvykle dá mnohem lepší klipy. Twitch VOD má obvykle jen jednu stopu.",
    "Remove from the list (the files stay on disk)": "Odebrat ze seznamu (soubory zůstanou na disku)",
    "Which game?": "Jaká hra?", "OK": "OK", "Cancel": "Zrušit",
    "Which game are these clips from? It is used for the game hashtags. Leave it empty if you do not want game hashtags.": "Z jaké hry jsou tyto klipy? Použije se pro hashtagy ke hře. Nech prázdné, když hashtagy ke hře nechceš.",
    "Hashtag pool size": "Velikost seznamu hashtagů",
    "How many hashtags the AI collects in the General tab - a big list to pick from. TikTok and Reels use 5 of them, YouTube Shorts up to 30 (YouTube ignores hashtags above 60).": "Kolik hashtagů AI nasbírá v záložce General - velký seznam k výběru. TikTok a Reels jich použijí 5, YouTube Shorts až 30 (YouTube ignoruje hashtagy nad 60).",
    "50 gives you a big list to choose from in the General tab. TikTok and Reels use 5 of them, YouTube Shorts up to 30.": "50 ti dá velký seznam k výběru v záložce General. TikTok a Reels jich použijí 5, YouTube Shorts až 30.",
    "Measure my loudness": "Změřit mou hlasitost", "Measure": "Změřit", "Use suggestion": "Použít návrh",
    "Enjoying the app? Support it on Ko-fi": "Líbí se ti program? Podpoř ho na Ko-fi",
    "Analyzes the loudness of the selected recording and shows how loud your normal voice is compared with your loudest moments, so you can match the setting to your microphone. Tip: pick a recording that contains some of your yelps. Takes a minute or two for a long video.":
        "Rozebere hlasitost vybraného záznamu a ukáže, jak hlasitý je tvůj běžný hlas oproti nejhlasitějším momentům, abys nastavení přizpůsobil svému mikrofonu. Tip: vyber záznam, kde jsou nějaké tvoje výkřiky. U dlouhého videa to trvá minutu nebo dvě.",
    "Typical level {typical} dB. About 90% of the time you stay within +{p90} dB of that; your loudest 1% goes above +{p99} dB (loudest +{max} dB). Suggested minimum jump: {suggest} dB. The log lists your loudest moments - listen to them to check it was you and not the game.":
        "Typická hlasitost {typical} dB. Zhruba 90 % času se držíš do +{p90} dB od ní; nejhlasitější 1 % jde nad +{p99} dB (špička +{max} dB). Navržený minimální skok: {suggest} dB. V logu jsou tvoje nejhlasitější momenty - poslechni si je a ověř, že jsi to byl ty a ne hra.",
    "Meme/GIF ideas:": "Nápady na meme/GIF:", "Transcript:": "Přepis:", "▶ open clip": "▶ otevřít klip",
    # tooltips
    "A recording of your stream (.mp4, .mkv, ...).": "Záznam tvého streamu (.mp4, .mkv, ...).",
    "Paste a VOD link and it will be downloaded first. Only use content you have the rights to.": "Vlož odkaz na VOD a nejdřív se stáhne. Používej jen obsah, na který máš práva.",
    "Folder where the clips and clips.txt are saved.": "Složka, kam se uloží klipy, clips.txt a přepis.",
    "The N best moments are kept.": "Ponechá se N nejlepších momentů.",
    "Lower = more clips (also weaker ones). Higher = only the most striking moments.": "Nižší = víc klipů (i slabších). Vyšší = jen ty nejvýraznější.",
    "How much lead-up is included in each clip.": "Kolik děje před momentem se vezme do klipu.", "How much is included after the moment.": "Kolik děje po momentu.",
    "Prevents several clips of the same moment.": "Zabrání více klipům stejného momentu.",
    "A moment counts as a loud spike only if it is at least this many dB louder than your normal level over the last 3 minutes. Roughly: +6 dB = clearly louder, +10 dB = sounds about twice as loud, +15 dB or more = shouting. Lower = more sensitive. After a run the log shows the loudest spike found, which helps you tune this.":
        "Moment se počítá jako hlasitý, jen když je aspoň o tolik dB hlasitější než tvoje běžná hlasitost za poslední 3 minuty. Zhruba: +6 dB = znatelně hlasitější, +10 dB = zní dvakrát hlasitěji, +15 dB a víc = křik. Nižší = citlivější. Log po běhu ukáže nejhlasitější špičku, což pomůže s laděním.",
    "The model is the 'brain' that turns speech into text. Bigger = more accurate but slower and needs more memory (Accurate needs about 5 GB of GPU memory).":
        "Model je 'mozek', který mění řeč na text. Větší = přesnější, ale pomalejší a potřebuje víc paměti (Accurate asi 5 GB paměti grafiky).",
    "The language you mostly speak. 'Mixed' tries to detect the language of every sentence - experimental, switch back if the text looks odd.":
        "Jazyk, kterým hlavně mluvíš. 'Smíšený' hádá jazyk u každé věty - experimentální, když text vychází divně, vrať se zpět.",
    "GPU (NVIDIA) is much faster. If the GPU fails or you have none, choose CPU - slower but works everywhere.": "GPU (NVIDIA) je mnohem rychlejší. Když GPU selže nebo ji nemáš, zvol CPU - pomalejší, ale funguje všude.",
    "Say this phrase right after something great happens. A clip is ALWAYS created, covering the seconds before you said it. Leave empty to disable.":
        "Řekni tuto frázi hned po skvělém momentu. Klip vznikne VŽDY a pokryje vteřiny před vyslovením. Prázdné = vypnuto.",
    "How much footage before the phrase is saved.": "Kolik záznamu před frází se uloží.",
    "When you say one of these, that moment gets a bonus. One word or phrase per line. 'Strong' words give a much bigger bonus. Click Save to keep changes.":
        "Když řekneš některé z nich, moment dostane bonus. Jedno slovo nebo fráze na řádek. Silná slova dají mnohem větší bonus. Změny ulož tlačítkem Uložit.",
    "Uses a free AI that runs on your PC (Ollama, ollama.com) to rate how funny each candidate is, explain why, and suggest a title, hashtags and meme/GIF ideas. Install Ollama, then run once in a terminal: ollama pull <model name>. Nothing is sent online.":
        "Využívá zdarma AI na tvém PC (Ollama, ollama.com): ohodnotí vtipnost kandidátů, zdůvodní ji a navrhne název, hashtagy a nápady na meme/GIF. Nainstaluj Ollama a jednou v terminálu spusť: ollama pull <název modelu>. Nic se neposílá online.",
    "Any model you installed with 'ollama pull' (see 'ollama list'). Bigger models understand humor better but are slower.": "Libovolný model nainstalovaný přes 'ollama pull' (viz 'ollama list'). Větší modely chápou humor líp, ale jsou pomalejší.",
    "Only clips the AI rates at least this high (out of 10) are kept. With AI on, a wider pool of candidates is checked than normal.": "Ponechají se jen klipy s hodnocením AI aspoň tolik (z 10). Se zapnutou AI se kontroluje širší výběr kandidátů.",
    # reasons for defaults
    "15 gives you enough clips to choose from without drowning in them.": "15 dá dost klipů na výběr a nezahltí tě.",
    "3.0 means a moment needs a clear signal (about +15 dB louder than usual, or trigger words). Lower values mostly add noise.": "3.0 znamená, že moment potřebuje jasný signál (asi +15 dB nad normál nebo trigger slova). Nižší hodnoty většinou jen přidají šum.",
    "20 s usually covers the build-up to a reaction.": "20 s obvykle pokryje rozjezd k reakci.", "10 s covers the reaction itself; longer clips tend to drag.": "10 s pokryje samotnou reakci; delší klipy se táhnou.",
    "60 s avoids picking the same moment twice.": "60 s zabrání výběru stejného momentu dvakrát.",
    "45 s is long enough to include whatever just happened before you said the phrase.": "45 s stačí na to, co se stalo těsně před vyslovením fráze.",
    "6 dB is where a sound is clearly louder than normal speech level; lower picks up ordinary variation.": "6 dB je hranice, kdy je zvuk jasně hlasitější než běžná řeč; nižší hodnota chytá obyčejné kolísání.",
    "5/10 keeps clips the AI finds at least moderately funny.": "5/10 ponechá klipy, které AI považuje aspoň za středně vtipné.",
}
CS.update({
    "Save an info file next to each clip": "Uložit ke každému klipu info soubor",
    "Save transcript files (.txt, .srt)": "Ukládat soubory s přepisem (.txt, .srt)",
    "Reuse the saved transcript of this video": "Použít uložený přepis tohoto videa",
    "Clip file format": "Formát souboru klipů",
    "MP4 plays everywhere. If DaVinci Resolve does not show all audio tracks of an MP4 clip (OBS multitrack), choose MOV. "
    "MKV is the format OBS records in (not supported by the free DaVinci Resolve). All audio tracks of the recording are kept in every format.":
        "MP4 se přehraje všude. Pokud DaVinci Resolve u MP4 klipu neukáže všechny audio stopy (multistopáž z OBS), vyber MOV. "
        "MKV je formát, ve kterém nahrává OBS (free verze DaVinci Resolve ho nepodporuje). Všechny audio stopy záznamu zůstanou zachované v každém formátu.",
    "List": "Seznam", "Gallery": "Galerie", "Load folder...": "Načíst složku...",
    "Edit": "Upravit", "Copy post": "Kopírovat příspěvek", "▶ Play": "▶ Přehrát", "(no title)": "(bez názvu)",
    "Also let the AI read the whole transcript to find clips (slower)": "Nechat AI přečíst celý přepis a hledat v něm klipy (pomalejší)",
    "The AI reads the speech in pieces of about 5 minutes and also suggests moments that were not loud and had no trigger words. Needs speech detection; roughly one extra AI request per 5 minutes of recording.":
        "AI čte řeč po kouscích zhruba po 5 minutách a navrhne i momenty, které nebyly hlasité a neměly spouštěcí slova. Potřebuje rozpoznávání řeči; zhruba jeden dotaz AI navíc na 5 minut záznamu.", "(no title - AI was off or failed)": "(bez názvu - AI byla vypnutá nebo selhala)",
    "AI suggestions are OFF - clips get no titles or hashtags. Turn on 'Rate clips, suggest hashtags and memes' in the Analysis tab.":
        "AI návrhy jsou VYPNUTÉ - klipy nedostanou názvy ani hashtagy. Zapni 'Ohodnotit klipy, navrhnout hashtagy a memy' v záložce Analýza.",
    "Open in system player": "Otevřít v systémovém přehrávači",
    "No sound: ffplay (part of the ffmpeg download) was not found.": "Bez zvuku: nenalezen ffplay (je součástí stažení ffmpeg).",
})
CS.update({  # 0.5.0: dropdown lists, one-source rule, save next to the recording
    "MKV (like OBS)": "MKV (jako OBS)", "Auto (GPU if available)": "Auto (GPU, pokud je)",
    "Fast": "Rychlá", "Balanced": "Vyvážená", "Accurate": "Přesná",
    "English": "Angličtina", "Czech": "Čeština", "Slovak": "Slovenština", "German": "Němčina", "Spanish": "Španělština",
    "Polish": "Polština", "Auto-detect": "Automaticky", "Mixed (experimental)": "Smíšený (experimentální)",
    "Clear": "Vymazat",
    "Only one source is used. Clear the Twitch link to pick a file.": "Použije se jen jeden zdroj. Pro výběr souboru nejdřív vymaž odkaz na Twitch.",
    "Only one source is used. Clear the recording file to use a Twitch link.": "Použije se jen jeden zdroj. Pro použití odkazu na Twitch nejdřív vymaž soubor se záznamem.",
    "Both a file and a link are filled in. Clear one of them.": "Je vyplněný soubor i odkaz. Jeden z nich vymaž.",
    "Two sources": "Dva zdroje",
    "Save clips next to the recording": "Uložit klipy vedle záznamu",
    "The clips go into a new folder named after the video (for example 'stream_clips'), right next to it - one folder per recording, so several streams never mix. Not used with a Twitch link.":
        "Klipy se uloží do nové složky pojmenované podle videa (například 'stream_clips'), hned vedle něj - jedna složka na záznam, takže se víc streamů nepomíchá. S odkazem na Twitch se nepoužije.",
})
CS.update({  # 0.5.6: proven hashtags, YouTube export import, hashtag insights
    "Proven hashtags": "Osvědčené hashtagy",
    "Hashtags that worked well for you, e.g. #funny #fail. Separate with spaces. TikTok, YouTube Shorts and Reels use them right after the game hashtag, up to two thirds of each post; the rest comes fresh from the AI so you keep learning what works. Needs the AI switch above.": "Hashtagy, které se ti osvědčily, např. #funny #fail. Odděl je mezerami. TikTok, YouTube Shorts i Reels je použijí hned za herním hashtagem, nejvýš ve dvou třetinách příspěvku; zbytek přijde čerstvý od AI, takže se dál učíš, co funguje. Vyžaduje zapnuté AI výše.",
    "Import YouTube export": "Importovat export z YouTube", "Hashtag insights": "Rozbor hashtagů",
    "{n} videos imported from YouTube.": "Z YouTube nahráno videí: {n}.",
    "No YouTube data imported yet.": "Zatím není nahraný žádný export z YouTube.",
    "Choose the YouTube export (CSV)": "Vyber export z YouTube (CSV)", "Import": "Import",
    "This file does not look like the YouTube export (the columns video_id and zhlednuti are missing).": "Tento soubor nevypadá jako export z YouTube (chybí sloupce video_id a zhlednuti).",
    "Imported {n} videos ({new} new, {upd} updated). Total: {tot} videos.": "Nahráno videí: {n} (nových {new}, aktualizovaných {upd}). Celkem: {tot}.",
    "No YouTube data yet. Press \"Import YouTube export\" in the AI section first.": "Zatím žádná data z YouTube. Nejdřív v sekci AI klikni na \"Importovat export z YouTube\".",
    "{used} of {total} videos used (older than {d} days).": "Použito {used} z {total} videí (starších než {d} dny).",
    "Preliminary: with fewer than {m} videos these numbers are mostly luck. Use them as a hint, not as proof.": "Předběžné: s méně než {m} videi jsou tato čísla většinou náhoda. Ber je jako nápovědu, ne jako důkaz.",
    "No hashtag is used in at least {k} videos and missing in at least {k} others yet, so nothing can be compared. Post videos with different hashtag sets.": "Zatím žádný hashtag není aspoň v {k} videích a zároveň chybí aspoň v {k} dalších, takže se nedá nic porovnat. Zveřejňuj videa s různými sadami hashtagů.",
    "Hashtag": "Hashtag", "Videos": "Videí", "Median views": "Medián zhlédnutí", "vs. without": "oproti bez",
    "Videos with a hashtag are compared with videos without it. A higher number does not prove that the hashtag caused it. Hashtags that were always used together get the same number.": "Videa s hashtagem se srovnávají s videi bez něj. Vyšší číslo nedokazuje, že za to může hashtag. Hashtagy, které se vždy používaly spolu, mají stejné číslo.",
    "No hashtag is above the others yet.": "Zatím žádný hashtag nevyniká nad ostatními.",
    "Replace your proven hashtags with the {n} best ones?": "Nahradit tvoje osvědčené hashtagy {n} nejlepšími?",
    "Use the best as proven hashtags": "Použít nejlepší jako osvědčené", "Close": "Zavřít",
})
CS.update({  # 0.6.0: Stats tab, games, automatic hashtags
    "Stats": "Statistiky", "All games": "Všechny hry", "YouTube data": "Data z YouTube", "Get the export script": "Získat skript pro export",
    "Your videos from YouTube Studio. Made by the Tampermonkey script in the tools folder of the project. The import is saved, so the program remembers it the next time you start it.":
        "Tvoje videa z YouTube Studia. Vytváří je skript pro Tampermonkey ve složce tools projektu. Import se ukládá, takže si ho program při dalším spuštění pamatuje.",
    "Hashtags": "Hashtagy",
    "Hashtags that worked well for you, e.g. #funny #fail. Separate with spaces. TikTok, YouTube Shorts and Reels use them right after the game hashtag, up to two thirds of each post; the rest comes fresh from the AI so you keep learning what works. Needs the AI switch in the Analysis tab.":
        "Hashtagy, které se ti osvědčily, např. #funny #fail. Odděl je mezerami. TikTok, YouTube Shorts i Reels je použijí hned za herním hashtagem, nejvýš ve dvou třetinách příspěvku; zbytek přijde čerstvý od AI, takže se dál učíš, co funguje. Vyžaduje zapnuté AI v záložce Analýza.",
    "Add the best hashtags for the game automatically": "Automaticky přidat nejlepší hashtagy pro hru",
    "When you start an analysis, the hashtags that did best for the game in the Analysis tab (and the strong general ones) are added to your proven hashtags. Hashtags of other games are left out. Needs the AI switch in the Analysis tab. Off by default.":
        "Při spuštění analýzy se k tvým osvědčeným hashtagům přidají ty, které se nejlépe osvědčily u hry z karty Analýza (a silné obecné). Hashtagy jiných her se vynechají. Vyžaduje zapnuté AI v záložce Analýza. Ve výchozím stavu vypnuto.",
    "Strongest hashtags": "Nejsilnější hashtagy",
    "Videos with a hashtag are compared with videos without it. Pick a game to see only its videos.":
        "Videa s hashtagem se srovnávají s videi bez něj. Vyber hru a uvidíš jen její videa.",
    "Game": "Hra", "Use as proven hashtags": "Použít jako osvědčené", "Ranking": "Pořadí",
    "Overview of the channel": "Přehled kanálu",
    "Uses the other columns of the export: where the views come from, which weekday and which length did better.":
        "Využívá další sloupce exportu: odkud pochází zhlédnutí, který den v týdnu a jaká délka dopadly lépe.",
    "Videos and games": "Videa a hry",
    "Give every video its game, so the statistics and the automatic hashtags can tell the games apart. The game is guessed from the title and hashtags; you can type it yourself. Hashtags that almost only appear on one game are marked as game hashtags and are not used for other games.":
        "Dej každému videu jeho hru, aby statistiky a automatické hashtagy rozlišily hry. Hra se hádá z názvu a hashtagů; můžeš ji napsat sama. Hashtagy, které se objevují skoro jen u jedné hry, se označí jako herní a u jiných her se nepoužijí.",
    "Guess the games": "Odhadnout hry", "Set for videos without a game": "Nastavit videím bez hry",
    "no game": "bez hry", "game": "hra", "Last import: {d}.": "Poslední import: {d}.",
    "No YouTube data yet. Press \"Import YouTube export\" first.": "Zatím žádná data z YouTube. Nejdřív klikni na \"Importovat export z YouTube\".",
    "A reliable ranking needs about {m} videos.": "Spolehlivé pořadí potřebuje asi {m} videí.",
    "Nothing to recommend yet.": "Zatím není co doporučit.",
    "Views come from": "Zhlédnutí pocházejí z", "Shorts feed": "Shorts feed", "search": "vyhledávání", "browsing": "procházení",
    "hashtags": "hashtagy", "{n} videos": "{n} videí",
    "Only a small part of your views comes from hashtag pages.": "Jen malá část zhlédnutí pochází ze stránek hashtagů.",
    "Best weekdays (median views)": "Nejlepší dny v týdnu (medián zhlédnutí)", "By length (median views)": "Podle délky (medián zhlédnutí)",
    "Monday": "pondělí", "Tuesday": "úterý", "Wednesday": "středa", "Thursday": "čtvrtek", "Friday": "pátek", "Saturday": "sobota", "Sunday": "neděle",
    "Up to 15 s": "do 15 s", "16-30 s": "16-30 s", "31-60 s": "31-60 s", "Over 60 s": "přes 60 s",
    "Not enough videos yet for an overview. Import the export again after the next videos.":
        "Na přehled zatím není dost videí. Po dalších videích znovu importuj export.",
    "A game was found for {n} videos.": "Hra se našla u {n} videí.",
    "No game found. Type the game name in the Analysis tab first, or in the list below.":
        "Žádná hra se nenašla. Nejdřív napiš název hry v záložce Analýza, nebo ho zadej v seznamu níže.",
    "Type a game name first. Only videos without a game are changed.": "Nejdřív napiš název hry. Změní se jen videa bez hry.",
    "Every video already has a game.": "Každé video už má hru.",
    "Set \"{g}\" for {n} videos without a game?": "Nastavit \"{g}\" u {n} videí bez hry?",
    "Tip: import your YouTube data in the Stats tab to get hashtags that worked for you.":
        "Tip: v záložce Statistiky naimportuj data z YouTube a dostaneš hashtagy, které ti fungovaly.",
    "Statistics: not enough data yet for hashtag tips.": "Statistiky: na tipy k hashtagům zatím není dost dat.",
    "used automatically": "použijí se automaticky", "not used automatically - see the Stats tab": "automaticky se nepoužijí - viz záložka Statistiky",
    "Strong hashtags from your statistics:": "Silné hashtagy z tvých statistik:",
    "Hashtags from your statistics:": "Hashtagy z tvých statistik:",
    "Hashtag settings (your own, proven, pool size) are in the Stats tab.": "Nastavení hashtagů (vlastní, osvědčené, velikost seznamu) je v záložce Statistiky.",
})
CS.update({
    "A folder for each stream": "Složka pro každý stream",
    "Every recording (or Twitch VOD) gets its own subfolder inside 'Save clips to'. The Clips tab then opens only that stream, so it stays fast, and a new analysis never overwrites the results of another stream. To change the main folder, clear the recording first.":
        "Každý záznam (nebo Twitch VOD) dostane vlastní podsložku ve složce „Kam uložit klipy“. Záložka Klipy pak otevře jen tento stream, takže zůstane rychlá, a nová analýza nepřepíše výsledky jiného streamu. Hlavní složku změníš tak, že nejdřív vymažeš záznam.",
    "Work speed": "Rychlost práce",
    "The speech recognition and the AI work on your graphics card, and a graphics card cannot give priority to other programs. Quiet mode makes the analysis wait as long as it works and pause while the programs below are open, so you can edit video or play meanwhile. It takes about twice as long.":
        "Rozpoznávání řeči a AI pracují na grafické kartě a ta neumí dát přednost jiným programům. Tichý režim nechá analýzu čekat stejně dlouho, jak pracuje, a pozastaví ji, dokud jsou otevřené programy níže. Mezitím můžeš střihat video nebo hrát. Trvá to zhruba dvakrát déle.",
    "Mode": "Režim",
    "Full speed uses the whole graphics card (fastest). Quiet works at about half speed.":
        "Plná rychlost využije celou grafickou kartu (nejrychlejší). Tichý režim pracuje zhruba na půl síly.",
    "Full speed": "Plná rychlost",
    "Quiet (leave room for other programs)": "Tichý (nech místo ostatním programům)",
    "Pause while these programs run": "Pozastavit, dokud běží tyto programy",
    "Quiet mode only. Program names as in the Windows Task Manager (Details tab), separated by commas, e.g. Resolve.exe, Premiere Pro.exe. The analysis stops while one of them is open, frees the AI model from the graphics memory and goes on when you close it.":
        "Jen v tichém režimu. Názvy programů jako ve Správci úloh Windows (karta Podrobnosti), oddělené čárkou, např. Resolve.exe, Premiere Pro.exe. Analýza se zastaví, dokud je některý otevřený, uvolní AI model z paměti grafiky a po zavření pokračuje.",
})
CS.update({"Previous": "Předchozí", "Next": "Další", "Page": "Strana", "of": "z"})
CS.update({
    "The quality and speed ratings are the author's estimates, not measurements. Any other model of ollama.com/library can be typed in the main window.":
        "Hodnocení kvality a rychlosti jsou odhady autora, ne měření. Jakýkoli jiný model z ollama.com/library můžeš napsat v hlavním okně.",
    "AI models": "AI modely",
    "AI models...": "AI modely...",
    "The AI reads the transcript of a moment and rates how funny it is, then writes a title and hashtags. It runs on your PC (nothing is sent online). It judges from the words only - it does not see the picture or hear the sound. Pick one and it downloads itself.":
        "AI přečte přepis momentu, ohodnotí, jak je vtipný, a napíše název a hashtagy. Běží na tvém PC (nic se neposílá online). Soudí jen podle slov, nevidí obraz ani neslyší zvuk. Vyber model a stáhne se sám.",
    "Checking Ollama...": "Kontroluji Ollamu...",
    "Get Ollama": "Stáhnout Ollamu",
    "Start Ollama": "Spustit Ollamu",
    "Starting Ollama...": "Spouštím Ollamu...",
    "Starting...": "Spouštím...",
    "Ollama is running": "Ollama běží",
    "Ollama is not running": "Ollama neběží",
    "Quality": "Kvalita",
    "Speed": "Rychlost",
    "New: Gemma 4": "Nové: Gemma 4",
    "Recommended": "Doporučeno",
    "Experimental": "Experimentální",
    "Installed": "Nainstalováno",
    "Not installed": "Nenainstalováno",
    "Download": "Stažení",
    "graphics memory": "paměť grafiky",
    "Larger than your graphics memory ({v} GB): the analysis would be much slower.":
        "Větší než paměť tvé grafiky ({v} GB): analýza by byla mnohem pomalejší.",
    "✓ In use": "✓ Používá se",
    "Use this model": "Použít tento model",
    "Download and use": "Stáhnout a použít",
    "left": "zbývá",
    "Small and quick, fits almost any graphics card (about 4 GB of memory). Good for a first try or a weak PC; it misses subtle jokes and its titles are simpler.":
        "Malý a rychlý, vejde se skoro na každou grafiku (zhruba 4 GB paměti). Hodí se na první zkoušku nebo slabší PC; přehlédne jemnější vtipy a názvy má jednodušší.",
    "The default: a good understanding of context and of Czech for a reasonable time. Needs about 10 GB of graphics memory.":
        "Výchozí: dobré chápání souvislostí i češtiny za rozumný čas. Potřebuje zhruba 10 GB paměti grafiky.",
    "The best understanding of humor in this list, but slow, and it needs a graphics card with about 24 GB of memory (without it the analysis becomes many times slower).":
        "Nejlepší chápání humoru v tomto seznamu, ale pomalý a potřebuje grafiku s asi 24 GB paměti (bez ní je analýza mnohokrát pomalejší).",
    "A newer generation of the same family (2026). NOT tested with this program yet - try it on a short recording first. Needs Ollama 0.20 or newer.":
        "Novější generace stejné rodiny (2026). S tímto programem zatím NEOTESTOVÁNO, zkus ho nejdřív na krátkém záznamu. Vyžaduje Ollamu 0.20 nebo novější.",
    "Not enough disk space": "Nedostatek místa na disku",
    "This model needs about {need} GB, but only {free} GB are free where Ollama keeps its models.":
        "Tento model potřebuje asi {need} GB, ale tam, kde Ollama ukládá modely, je volných jen {free} GB.",
    "Ollama is not installed or does not start. Press 'Get Ollama', install it, then try again.":
        "Ollama není nainstalovaná nebo se nespustí. Stiskni „Stáhnout Ollamu“, nainstaluj ji a zkus to znovu.",
    "The download failed:": "Stahování selhalo:",
    "Update Ollama (ollama.com/download) and try again.": "Aktualizuj Ollamu (ollama.com/download) a zkus to znovu.",
    "AI model missing": "Chybí AI model",
    "The AI model '{m}' is not installed yet.": "AI model „{m}“ ještě není nainstalovaný.",
    "Download it now ({s})? The analysis starts when the download is finished. Choose 'No' to analyze without the AI.":
        "Stáhnout ho teď ({s})? Analýza začne po dokončení stahování. Vyber „Ne“, chceš-li analyzovat bez AI.",
    "several GB": "několik GB",
    "Ollama is not running and could not be started - the AI step will be skipped. Install it from ollama.com/download.":
        "Ollama neběží a nepodařilo se ji spustit, krok s AI se přeskočí. Nainstaluj ji z ollama.com/download.",
    "Not enough disk space for the AI model {m} ({n} GB needed, {f} GB free) - the AI step will be skipped.":
        "Nedostatek místa na disku pro AI model {m} (potřeba {n} GB, volných {f} GB), krok s AI se přeskočí.",
    "Downloading AI model": "Stahuji AI model",
    "AI model {m} downloaded.": "AI model {m} je stažený.",
    "The AI model could not be downloaded:": "AI model se nepodařilo stáhnout:",
    "The AI step will be skipped.": "Krok s AI se přeskočí.",
    "No models installed yet. Press 'AI models...' to download one.":
        "Zatím není nainstalovaný žádný model. Stiskni „AI modely...“ a nějaký stáhni.",
    "Uses a free AI that runs on your PC (Ollama, ollama.com) to rate how funny each candidate is, explain why, and suggest a title, hashtags and meme/GIF ideas. Install Ollama, then press 'AI models...' to download a model. Nothing is sent online.":
        "Používá zdarma AI, která běží na tvém PC (Ollama, ollama.com), aby ohodnotila, jak je každý kandidát vtipný, vysvětlila proč a navrhla název, hashtagy a nápady na memy/GIFy. Nainstaluj Ollamu a pak tlačítkem „AI modely...“ stáhni model. Nic se neposílá online.",
    "Pick a ready-made model with 'AI models...', or type any model of ollama.com/library. All Ollama models are free to download; the limit is your GPU memory - bigger models understand humor better but are slower, and models larger than your GPU memory are much slower.":
        "Vyber hotový model tlačítkem „AI modely...“, nebo napiš libovolný model z ollama.com/library. Všechny modely Ollamy se stahují zdarma; limitem je paměť grafiky: větší modely lépe chápou humor, ale jsou pomalejší, a modely větší než paměť grafiky jsou mnohem pomalejší.",
})
CS.update({
    "Settings": "Nastavení", "⚙  Settings": "⚙  Nastavení",
    "Source": "Zdroj", "Selection": "Výběr", "Detection": "Detekce",
    "Files & clips": "Soubory a klipy", "Performance": "Výkon",
    "Language": "Jazyk", "Interface language": "Jazyk programu",
    "The language of this program. The recognized speech language is set in the Analysis tab.":
        "Jazyk tohoto programu. Jazyk rozpoznávané řeči se nastavuje v záložce Analýza.",
    "Puts every setting back to its default. Your keyword lists, file paths, secret word and AI model name stay as they are.":
        "Vrátí všechna nastavení na výchozí hodnoty. Seznamy slov, cesty k souborům, tajné slovo a název AI modelu zůstanou.",
    "Clip files": "Soubory klipů", "Where the clips go": "Kam se klipy ukládají", "Speech recognition": "Rozpoznávání řeči",
    "Folders per stream and 'next to the recording': Settings (⚙) > Files & clips.":
        "Složky pro každý stream a ukládání vedle záznamu: Nastavení (⚙) > Soubory a klipy.",
})
CS.update({
    'Delete this model': 'Smazat tento model',
    'Delete AI model': 'Smazat AI model',
    "Delete the AI model '{m}'? This frees about {s} GB of disk space. You can download it again later.": 'Smazat AI model „{m}“? Uvolní se asi {s} GB místa na disku. Později si ho můžeš stáhnout znovu.',
    'Deleting...': 'Mažu...',
    'Deleted:': 'Smazáno:',
    'It was the selected model - choose another one.': 'Byl to vybraný model, vyber jiný.',
    'Could not delete the model:': 'Model se nepodařilo smazat:',
    'Other installed models': 'Ostatní nainstalované modely',
    "and {n} more - see 'ollama list' in a terminal.": 'a dalších {n}: viz „ollama list“ v terminálu.',
    'Choose from running programs...': 'Vybrat ze spuštěných programů...',
    'Open the program first (for example DaVinci Resolve), then pick it from the list.': 'Nejdřív spusť program (třeba DaVinci Resolve) a pak ho vyber v seznamu.',
    'Show all processes': 'Zobrazit všechny procesy',
    'Add selected': 'Přidat vybrané',
    'Loading...': 'Načítám...',
    'Nothing found (this list works on Windows).': 'Nic nenalezeno (seznam funguje na Windows).',
    'Quiet mode only. The analysis stops while one of these programs is open, frees the AI model from the graphics memory and goes on when you close it. Use the button below to pick them from the programs that are running now - no need to know their names.': 'Jen v tichém režimu. Analýza se zastaví, dokud je otevřený některý z těchto programů, uvolní AI model z paměti grafiky a po zavření pokračuje. Tlačítkem níže je vybereš ze spuštěných programů, názvy znát nemusíš.',
    'No source': 'Chybí zdroj',
    'Pick a video file or paste a Twitch VOD link.': 'Vyber videosoubor nebo vlož odkaz na Twitch VOD.',
    'Stopping...': 'Zastavuji...',
    'elapsed': 'uplynulo',
    'no new output for {n} min (long files can be quiet; press Stop if it stays that way)': '{n} min žádný nový výstup (dlouhé soubory mohou mlčet; pokud to tak zůstane, stiskni Stop)',
    'The analysis stopped with an error (see above).': 'Analýza skončila chybou (viz výše).',
    'Downloading VOD...': 'Stahuji VOD...',
    'VOD already downloaded - using': 'VOD je už stažený, používám',
    'Download failed or cancelled.': 'Stahování selhalo nebo bylo zrušeno.',
    'Ready. Pick a recording and press Start.': 'Připraveno. Vyber záznam a stiskni Start.',
    'Clip suggestions (why picked, AI rating, hashtags, meme ideas) appear here.': 'Návrhy klipů (proč byly vybrány, hodnocení AI, hashtagy, nápady na memy) se ukážou tady.',
    'Other language': 'Jiný jazyk',
    'Strong': 'Silná',
    'Other': 'Jiný',
    'one per line': 'jedno na řádek',
    'Results': 'Výsledky',
})
CS.update({"✓  Saved": "✓  Uloženo"})
CS.update({  # 0.10.0: self-update
    "Updates": "Aktualizace",
    "Check for a new version at start": "Při spuštění zkontrolovat novou verzi",
    "Check now": "Zkontrolovat teď",
    "Could not check for updates.": "Nepodařilo se zkontrolovat aktualizace.",
    "You have the newest version.": "Máš nejnovější verzi.",
    "A new version is available:": "Je dostupná nová verze:",
    "Update": "Aktualizovat",
    "Open download page": "Otevřít stránku ke stažení",
    "Later": "Později",
    "Skip this version": "Přeskočit tuto verzi",
    "Downloading the update...": "Stahuji aktualizaci...",
    "Wait for the analysis to finish, then press Update again.": "Počkej na dokončení analýzy a stiskni Aktualizovat znovu.",
    "The update failed:": "Aktualizace se nepovedla:",
})
_CS = {" ".join(k.split()): v for k, v in CS.items()}


def tr(text, lang):
    """Translate a text (paragraph by paragraph). English is returned unchanged."""
    if lang != "cs" or not isinstance(text, str):
        return text
    out = []
    for p in text.split("\n\n"):
        out.append("Výchozí: " + p[9:] if p.startswith("Default: ") else _CS.get(" ".join(p.split()), p))
    return "\n\n".join(out)
