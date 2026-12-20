"""The AI models offered in the 'AI models' window. Data only: when better models come out, change this file.

The ratings (1-5) are the author's ESTIMATES for this program's job (judging how funny a moment is from the
TRANSCRIPT and giving a title, hashtags and meme ideas) - they are not benchmark results. The AI never sees the picture
or hears the sound, so a joke that works only on screen is invisible to every model in this list.

Sizes are the download sizes of the Ollama builds (ollama.com/library). 'experimental' = not tested with this program."""

PRESETS = [
    {"key": "fast", "name": "Fast", "tag": "gemma3:4b", "gb": 3.3, "quality": 2, "speed": 5,
     "note": "Small and quick, fits almost any graphics card (about 4 GB of memory). Good for a first try or a weak PC; "
             "it misses subtle jokes and its titles are simpler."},
    {"key": "balanced", "name": "Balanced", "tag": "gemma3:12b", "gb": 8.1, "quality": 4, "speed": 3,
     "note": "The default: a good understanding of context and of Czech for a reasonable time. "
             "Needs about 10 GB of graphics memory."},
    {"key": "accurate", "name": "Accurate", "tag": "gemma3:27b", "gb": 17, "quality": 5, "speed": 1,
     "note": "The best understanding of humor in this list, but slow, and it needs a graphics card with about 24 GB "
             "of memory (without it the analysis becomes many times slower)."},
    {"key": "gemma4", "name": "New: Gemma 4", "tag": "gemma4:12b-it-qat", "gb": 7.2, "quality": 4, "speed": 3,
     "experimental": True,
     "note": "A newer generation of the same family (2026). NOT tested with this program yet - try it on a short "
             "recording first. Needs Ollama 0.20 or newer."},
]


def fits(preset, vram_gb):
    """Does the model fit into the graphics memory (with room for the context)? Unknown memory: assume yes.
    Same rule as the '*' mark in the main window: larger than 85 % of the memory = much slower."""
    return vram_gb is None or preset["gb"] <= vram_gb * 0.85


def recommend(vram_gb):
    """Key of the best tested preset that fits; 'balanced' when the graphics memory is unknown."""
    if vram_gb is None:
        return "balanced"
    ok = [p for p in PRESETS if not p.get("experimental") and fits(p, vram_gb)]
    return ok[-1]["key"] if ok else "fast"


def by_tag(tag):
    return next((p for p in PRESETS if p["tag"] == tag), None)
