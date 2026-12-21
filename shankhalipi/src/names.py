"""Extract and normalise attested personal names from public-domain OCR texts.

Two OCRs of each book are parsed independently; a name is kept only if both OCRs
yield the same normalised form.  This throws away many real names but removes
most OCR garbage, which matters more here than coverage.

Normalised form: lowercase ASCII in the old Fleet/Lüders romanisation
(ch = c, chh = ch, sh = ṣ).  Diacritics are not recoverable from the OCR, so
vowel length, the dental/retroflex contrast, and ś/s are merged.  This makes the
phoneme inventory SMALLER than real Sanskrit, which makes simulated decipherment
EASIER, so results built on it are optimistic (upper bounds).
"""
from __future__ import annotations

import re
import sys
from collections import Counter
import unicodedata
from pathlib import Path

# ---------------------------------------------------------------------------
# normalisation and phonological parsing

CONS = ["chh", "kh", "gh", "ch", "jh", "th", "dh", "ph", "bh", "sh",
        "k", "g", "j", "t", "d", "n", "p", "b", "m", "y", "r", "l", "v", "s", "h"]
# canonical one-letter codes for the phoneme strings used downstream
CODE = {"chh": "C", "ch": "c", "kh": "K", "gh": "G", "jh": "J", "th": "T", "dh": "D",
        "ph": "P", "bh": "B", "sh": "S"}
VOWELS = ["ai", "au", "a", "i", "u", "e", "o"]
VCODE = {"ai": "E", "au": "O"}


def ascii_fold(s: str) -> str:
    s = s.replace("&", "a")  # common OCR rendering of á
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return s.lower().replace("-", "").replace("'", "").replace("’", "")


def phonemes(word: str) -> list[str] | None:
    """Greedy parse into phoneme codes; None if the string is not a plausible name."""
    w = ascii_fold(word)
    if not re.fullmatch(r"[a-z]+", w):
        return None
    out, i = [], 0
    while i < len(w):
        for v in VOWELS:
            if w.startswith(v, i):
                out.append("V" + VCODE.get(v, v))
                i += len(v)
                break
        else:
            for c in CONS:
                if w.startswith(c, i):
                    out.append(CODE.get(c, c))
                    i += len(c)
                    break
            else:
                return None  # c without h, f, q, w, x, z ...
    return out


def aksharas(ph: list[str]) -> list[tuple[str, str]] | None:
    """Split phonemes into abugida units (consonant cluster, vowel).
    A trailing consonant cluster becomes a unit with empty vowel (virāma)."""
    units, cl = [], ""
    for p in ph:
        if p.startswith("V"):
            units.append((cl, p[1:]))
            cl = ""
        else:
            cl += p
            if len(cl) > 3:
                return None
    if cl:
        if len(cl) > 1:
            return None
        units.append((cl, ""))
    return units


def plausible(word: str) -> bool:
    ph = phonemes(word)
    if ph is None:
        return False
    ak = aksharas(ph)
    if ak is None or not (2 <= len(ak) <= 9):
        return False
    w = ascii_fold(word)
    # OCR garbage tends to produce vowel runs and triple letters
    if re.search(r"(aa|ii|uu|ee|oo|ea|eo|oe|ia|io|iu|ua|ue|ui|uo|(.)\2\2)", w):
        return False
    # word-initial vowel units after the first are rare in names; reject vowel hiatus
    if any(c == "" for c, _ in ak[1:]):
        return False
    return True


# ---------------------------------------------------------------------------
# Fleet 1888, index

PERSON = re.compile(
    r"proper name|grantee|a king\b|king of|Mah[aá&][a-z]*r[aá&]?j|minister|wife of|son of|"
    r"daughter of|father of|mother of|brother of|queen|ancestor|engraver|writer of|"
    r"composer|D[uúü]taka|feudatory|a chief|chieftain|Br[aá&]hman|donor|merchant|"
    r"Buddhist|Jain|S[eé]n[aá&]pati|Maukhari|Parivr[aá&]jaka|astronomer|son-in-law|"
    r"a Vaishnava|an ascetic|a monk|built",
    re.I)
NOT_PERSON = re.compile(
    r"village|town|river|tribe|country|district|mountain|hill|the god|goddess|fiscal|"
    r"technical|\bterm\b|title|era\b|month|sacrifice|sect\b|family|dynasty|people|"
    r"division|territory|province|city|capital|temple|tank|lake|work\b|commentary|"
    r"treatise|abbreviation|name of the god|epithet",
    re.I)
HEAD = re.compile(r"(?:^|[;.\s])([A-Z][A-Za-z\u00C0-\u024F\u1E00-\u1EFF&]{2,28})\s*,\s*"
                  r"(?:or\s+[A-Z][^,]{1,30},\s*)?")


def fleet_names(text: str) -> set[str]:
    i = text.rfind("figures in thick type")
    idx = text[i:] if i > 0 else text
    flat = " ".join(idx.split())
    names = set()
    for m in HEAD.finditer(flat):
        desc = flat[m.end(): m.end() + 70]
        if PERSON.search(desc) and not NOT_PERSON.search(desc[:45]):
            w = m.group(1)
            if plausible(w):
                names.add(ascii_fold(w))
    return names


# ---------------------------------------------------------------------------
# Lüders 1912, "Index of personal names"

LUD = re.compile(r"^([A-Z][A-Za-z\u00C0-\u024F\u1E00-\u1EFF&]{2,28})(?: \(\?\))?\s*[,.]\s*"
                 r"(m|f|B|J|monk|nun|son|daughter|wife|mother|father|king|queen|merchant|"
                 r"trader|householder|banker|goldsmith|gardener|perfumer|carpenter|"
                 r"engraver|mason|teacher|preacher|scribe|sculptor)\b")


def luders_names(text: str) -> set[str]:
    i = text.find("INDEX OF PERSONAL NAMES")
    names = set()
    for line in text[i:].split("\n"):
        m = LUD.match(line.strip())
        if m and plausible(m.group(1)):
            names.add(ascii_fold(m.group(1)))
    return names


def main(src: Path, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    read = lambda f: (src / f).read_text(encoding="utf-8", errors="replace")
    for label, fn, a, b in [("fleet", fleet_names, "fleet_a.txt", "fleet_b.txt"),
                            ("luders", luders_names, "luders_a.txt", "luders_b.txt")]:
        na, nb = fn(read(a)), fn(read(b))
        agree = sorted(na & nb)
        excl = out / f"names_{label}_excluded.txt"  # hand-checked non-person entries
        if excl.exists():
            drop = {l.strip() for l in excl.read_text().split("\n")
                    if l.strip() and not l.startswith("#")}
            agree = [n for n in agree if n not in drop]
        print(f"{label}: OCR-a {len(na)}, OCR-b {len(nb)}, agreed+kept {len(agree)}")
        (out / f"names_{label}.txt").write_text("\n".join(agree) + "\n")




# ---------------------------------------------------------------------------
# Epigraphia Indica I-XVIII (1892-1926) indexes: "Name, m.," (m. man, f. woman,
# k. king, q. queen).  Single OCR per volume, so a head is accepted only if the same
# folded form also occurs somewhere else in that volume's text (body confirmation).

EI = re.compile(r"(?:^|\n)\s*([A-Z][A-Za-z\u00C0-\u024F\u1E00-\u1EFF&]{2,28})\s*,\s*"
                r"(?:[A-Z][a-z]+\s+)?(m|f|k|q)\s*\.\s*[,;.]")


def ei_names(text: str) -> set[str]:
    folded_tokens = Counter(re.findall(r"[a-z]+", ascii_fold(text)))
    names = set()
    for m in EI.finditer(text):
        w = m.group(1)
        if plausible(w):
            fw = ascii_fold(w)
            if folded_tokens[fw] >= 2:
                names.add(fw)
    return names


def main_ei(src: Path, out: Path) -> None:
    allnames = set()
    for f in sorted(src.glob("ei*.txt")):
        n = ei_names(f.read_text(encoding="utf-8", errors="replace"))
        print(f"{f.name}: {len(n)}")
        allnames |= n
    print(f"EI total distinct: {len(allnames)}")
    (out / "names_ei.txt").write_text("\n".join(sorted(allnames)) + "\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
    if len(sys.argv) > 3:
        main_ei(Path(sys.argv[3]), Path(sys.argv[2]))
