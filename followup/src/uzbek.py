"""Uzbek text helpers shared by the scripts: apostrophe cleanup, an Uzbek-only filter, and the converter."""
import re
import sys

from paths import RESEARCH

sys.path.insert(0, str(RESEARCH / "src"))
from conditions import APOSTROPHES, OKINA, TUTUQ, to_new2026  # noqa: E402,F401  (re-exported)

_AP = re.compile(f"[{re.escape(APOSTROPHES)}]")
_OTHER_SCRIPT = re.compile(r"[Ͱ-῿Ⰰ-￿]")       # Greek, Cyrillic, Arabic, CJK, ...
_FOREIGN_LATIN = re.compile(r"[şçğöüıəäñßâêîôûàèéáíóúãõţășťžčěřŞÇĞÖÜİƏ]")  # not in 1995 Uzbek Latin


def canon(text: str) -> str:
    """Every apostrophe-like mark -> okina ʻ after o/g, tutuq ʼ elsewhere (same rule as conditions.canonicalize).

    Must stay ONE pass: the okina is itself in APOSTROPHES, so a second pass turns every okina into a tutuq.
    """
    return _AP.sub(lambda m: OKINA if m.start() and text[m.start() - 1] in "oOgG" else TUTUQ, text)


def uzbek_only(paragraph: str) -> bool:
    """Heuristic: drop short paragraphs, other scripts, and Turkish/Azerbaijani/European letters."""
    if len(paragraph) < 20:
        return False
    if len(_OTHER_SCRIPT.findall(paragraph)) > 0.02 * len(paragraph):
        return False
    return len(_FOREIGN_LATIN.findall(paragraph)) < 3
