"""Every number the farmer hears must come from the facts.

A language model can write "50 kg" where the crop guide says 25, and a farmer
would act on it. So before an answer is shown or spoken, each number in it is
looked up in the facts it was written from (and in the farmer's own question).
Numbers are compared by value, so "6,000", "6000" and "६०००" are the same.
"""
from __future__ import annotations

import re

_NUMBER = re.compile(r"\d+(?:,\d+)*(?:\.\d+)?")
_LIST_MARK = re.compile(r"^\s*\d{1,2}[.)]\s+", re.M)      # "1. Check the soil"
# Sentence ends: after . ! ? । followed by a space (never inside "1.5"), or a new line.
_SENTENCE = re.compile(r"(?<=[.!?।])\s+|\n+")


def _values(text: str) -> list[float]:
    # float() reads digits of every Indian script.
    return [float(m.replace(",", "")) for m in _NUMBER.findall(text or "")]


def unsupported(reply: str, *sources: str) -> list[str]:
    """The numbers in `reply` that none of the sources contain. A forecast of
    28.4 may be said as 28, and "1" is also just a word ("in 1 go")."""
    known = {1.0}
    for value in _values(" ".join(sources)):
        known |= {value, float(int(value)), float(round(value))}
    body = _LIST_MARK.sub("", reply or "")
    return [m for m in dict.fromkeys(_NUMBER.findall(body)) if float(m.replace(",", "")) not in known]


def without_unsupported(reply: str, *sources: str) -> str:
    """The reply minus every sentence that carries an unsupported number."""
    kept = []
    for line in (reply or "").split("\n"):
        mark = _LIST_MARK.match(line)
        start = mark.end() if mark else 0
        good = [s for s in _SENTENCE.split(line[start:]) if s and not unsupported(s, *sources)]
        if good:
            kept.append(line[:start] + " ".join(good))
        elif not line.strip():
            kept.append("")
    return re.sub(r"\n{3,}", "\n\n", "\n".join(kept)).strip()
