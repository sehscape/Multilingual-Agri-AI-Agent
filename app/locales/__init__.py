"""Languages beyond the first four, one JSON file each.

English, Hindi, Punjabi and Marathi live next to the code they describe
(app/ui/i18n.py, the crop guides, the glossary). Every other language is one
file here — app/locales/<code>.json — holding all of it: on-screen messages,
crop and scheme names with the words farmers use, growth stages, the words
that route a question, how times are said, and the speech-recognition hint.
Adding a language is adding a file; scripts/test_languages.py checks it.

These languages need the Groq LLM to write the answer, so they are offered
only when GROQ_API_KEY is set.
"""
from __future__ import annotations

import json
import re
from difflib import SequenceMatcher
from functools import lru_cache
from pathlib import Path

from app.config import USE_GROQ

ORDER = ("bn", "te", "ta", "gu", "kn")          # by number of speakers


@lru_cache(maxsize=1)
def all_locales() -> dict[str, dict]:
    """Every language file, whether or not it is switched on."""
    here = Path(__file__).resolve().parent
    return {code: json.loads((here / f"{code}.json").read_text(encoding="utf-8")) for code in ORDER}


def extra() -> dict[str, dict]:
    """The languages offered in this build."""
    return all_locales() if USE_GROQ else {}


def keywords(kind: str) -> tuple[str, ...]:
    """Words of one kind ("weather", "spray", …) in all the extra languages."""
    return tuple(word for loc in extra().values() for word in loc["keywords"][kind])


def spoken_days(text: str, code: str) -> int | None:
    """"நாற்பது நாட்கள்" → 40. Speech recognition writes numbers as words and
    often misspells them, so the word before "days" may differ by a letter or
    two. None when there is no such word, or it could be another number."""
    loc = extra().get(code)
    if not loc:
        return None
    words = re.findall(r"[ऀ-ൿ]+", text or "")
    for i, word in enumerate(words[1:], 1):
        if not word.startswith(tuple(loc["day_stems"])):
            continue
        close = sorted(((SequenceMatcher(None, words[i - 1], name).ratio(), n)
                        for name, n in loc["numbers"].items()), reverse=True)
        if close[0][0] == 1 or (close[0][0] >= 0.72 and close[0][0] - close[1][0] >= 0.08):
            return close[0][1]
    return None


def language_of(text: str) -> str | None:
    """The extra language whose script appears in the text, if any."""
    for code, loc in extra().items():
        lo, hi = loc["range"]
        if any(lo <= ord(ch) <= hi for ch in text):
            return code
    return None
