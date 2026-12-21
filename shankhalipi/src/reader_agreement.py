"""Do two readers of the same shell inscription agree?

If a reading method recovers the letters on the stone, two people who apply it to the
same inscription should mostly agree. If readers mostly supply letters from their own
expectations, their readings will agree no more than one reading agrees with an
unrelated name of the same length.

For every inscription that has two or more published readings we compute:
  aksharas      length of each reading in akṣaras (as in length_test.py, final m/h as a mark)
  lcs           longest common subsequence of the two readings' consonant classes
                (first consonant of each akṣara, aspirates merged with plain stops,
                vowel-initial akṣara = 'V'); this is the most generous alignment
  p_chance      how often reading A shares at least that many classes with a random
                attested name that has reading B's length (names from Fleet, Lueders, EI),
                averaged over both directions

Each pair is also labelled with whether the second reader could have relied on the
first reading or on a readable inscription nearby ('context'), which makes agreement
uninformative about the method itself.

Usage: python3 reader_agreement.py --data ../data --out ../results/reader_agreement.json
"""
from __future__ import annotations

import argparse
import json
import random
import re
from itertools import combinations
from pathlib import Path

from audit_readings import load_names, norm_word, units_of
from length_test import read_tsv

PAIRS = [
    # (inscription, ids, dependence note)
    ("Lala Bhagat", ["M04", "K02"],
     "independent as far as the text shows: Kumar does not mention Mukherjee's reading"),
    ("Mundesvari, Kumar pl. III.23", ["SG1", "K04"],
     "dependent: Kumar revises Singh's reading"),
    ("Ci-Aruteun", ["J01", "J03", "J04"],
     "context: J01 and J03 take the king's name from the Brahmi verse on the same boulder"),
    ("Rajghat seal", ["S02", "D01"],
     "D01 is partly guided by the Brahmi legend on the reverse"),
    ("Deogarh pillar", ["M03", "V01"],
     "context: both take the name from the adjacent Brahmi line"),
    ("Bharhut 3", ["M06a", "M06b"],
     "same reader, two publications"),
]


def classes(reading: str):
    """Consonant class of each akṣara; None if the reading cannot be parsed."""
    txt = re.sub(r"\(or [^)]*\)", " ", reading)
    txt = re.sub(r"\d+", " # ", txt).replace("(", "").replace(")", "")
    out = []
    for w in re.split(r"[\s\-,]+", txt):
        if w == "#":
            out.append("#")          # a numeral is one sign
            continue
        n = norm_word(w)
        if not n:
            continue
        ak = units_of(n)[1]
        if ak is None:
            return None
        if ak and ak[-1][1] == "" and ak[-1][0] in ("m", "h"):
            ak = ak[:-1]             # final anusvara/visarga written as a mark
        for onset, _v in ak:
            out.append(onset[0].lower() if onset else "V")
    return out


def lcs(a, b):
    m = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a)):
        for j in range(len(b)):
            m[i + 1][j + 1] = m[i][j] + 1 if a[i] == b[j] else max(m[i][j + 1], m[i + 1][j])
    return m[-1][-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="../data")
    ap.add_argument("--out", default="../results/reader_agreement.json")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    d = Path(a.data)
    rng = random.Random(a.seed)
    readings = {r["id"]: r for r in read_tsv(d / "readings.tsv")}

    by_len: dict[int, list[list[str]]] = {}
    for ws in load_names(d).values():
        for w in ws:
            c = classes(w)
            if c:
                by_len.setdefault(len(c), []).append(c)

    def p_chance(x, ylen, obs, n=4000):
        pool = by_len.get(ylen) or by_len[min(by_len, key=lambda k: abs(k - ylen))]
        hits = sum(lcs(x, rng.choice(pool)) >= obs for _ in range(n))
        return hits / n

    out = []
    for ins, ids, dep in PAIRS:
        for i, j in combinations(ids, 2):
            ri, rj = readings[i], readings[j]
            ci, cj = classes(ri["reading"]), classes(rj["reading"])
            k = lcs(ci, cj)
            p = (p_chance(ci, len(cj), k) + p_chance(cj, len(ci), k)) / 2
            row = dict(inscription=ins, a=i, b=j, reader_a=ri["reader"], reader_b=rj["reader"],
                       reading_a=ri["reading"], reading_b=rj["reading"],
                       len_a=len(ci), len_b=len(cj), classes_a="".join(ci), classes_b="".join(cj),
                       lcs=k, share=round(k / max(len(ci), len(cj)), 2), p_chance=round(p, 3),
                       dependence=dep)
            out.append(row)
            print(f"{ins:30s} {i:4s} vs {j:4s}  len {len(ci)}/{len(cj)}  shared classes {k} "
                  f"({row['share']:.2f})  p_chance {p:.3f}  [{dep.split(':')[0]}]")
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
