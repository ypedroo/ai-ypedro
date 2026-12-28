"""Default narrator: Kokoro-82M (Apache 2.0), local, no account.

usage: python kokoro.py <lesson-dir> [voice]
       python kokoro.py --phonemes <lang> "<text>"   → how the narrator will say it (lexicon applied), without writing files
reads <lesson-dir>/script.json, writes <lesson-dir>/voice.wav (the raw narration, one take).
Voice defaults by language: pt → pm_alex, en → am_michael. List: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md

Kokoro reads every word by the rules of `lang`, so a foreign term comes out wrong ("WAL" spelled letter by letter in pt).
tts/lexicon.json fixes that: {"<lang>": {"<term>": "<how to spell it so this language reads it right>"}}. Whole words, any case.
The script keeps the real term; only what is spoken changes.
"""
import json, re, sys
from pathlib import Path
import numpy as np, soundfile as sf
from kokoro import KPipeline

LANG = {"pt": "p", "en": "a", "es": "e", "fr": "f", "it": "i", "ja": "j", "zh": "z", "hi": "h"}
VOICE = {"pt": "pm_alex", "en": "am_michael"}

check = sys.argv[1] == "--phonemes"
if check:
    lang, spec = sys.argv[2], {"lines": [{"text": sys.argv[3]}]}
else:
    d = Path(sys.argv[1]).resolve()
    spec = json.loads((d / "script.json").read_text())
    lang = spec.get("lang", "en")
voice = sys.argv[2] if not check and len(sys.argv) > 2 and sys.argv[2] else VOICE.get(lang, "am_michael")
lex = json.loads((Path(__file__).resolve().parent / "lexicon.json").read_text()).get(lang, {})
used = set()
def spoken(s):
    for term in sorted(lex, key=len, reverse=True):
        s, n = re.subn(rf"(?<!\w){re.escape(term)}(?!\w)", lex[term], s, flags=re.I)
        if n: used.add(term)
    return s
pipe = KPipeline(lang_code=LANG[lang], repo_id="hexgrad/Kokoro-82M")
# the whole script in one pass keeps intonation continuous; one line per paragraph
text = "\n".join(spoken(l["text"]) for l in spec["lines"])
if check:
    sys.exit(print(text, "→", " ".join(r.phonemes for r in pipe(text, voice=voice, split_pattern=r"\n+"))))
audio = np.concatenate([r.audio.numpy() for r in pipe(text, voice=voice, split_pattern=r"\n+")])
sf.write(d / "voice.wav", audio, 24000)
print(f"ok: voice.wav {len(audio) / 24000:.1f}s ({voice})" + (f", respelled: {', '.join(sorted(used))}" if used else ""))
