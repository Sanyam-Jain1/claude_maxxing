"""Length test: does each published reading have as many akṣaras as the inscription has signs?

An abugida sign is one akṣara: a consonant cluster plus its vowel. A word-final anusvāra or visarga (ṃ, ḥ, final m)
is written as a mark on the previous sign, so we count it two ways: as no sign ("marks") and as its own sign ("full").
A numeral is counted as one sign.

Usage: python3 length_test.py --data ../data --out ../results/length_test.json
"""
import argparse
import json
import re
from pathlib import Path

from audit_readings import norm_word, units_of


def read_tsv(p: Path):
    lines = [l for l in p.read_text().splitlines() if l and not l.startswith("#")]
    head = lines[0].split("\t")
    return [dict(zip(head, l.split("\t"))) for l in lines[1:]]


def count(reading: str):
    txt = re.sub(r"\(or [^)]*\)", " ", reading)
    numerals = len(re.findall(r"\d+", txt))
    txt = re.sub(r"\d+", " ", txt).replace("(", "").replace(")", "")
    marks = full = 0
    for w in re.split(r"[\s\-,]+", txt):
        n = norm_word(w)
        if not n:
            continue
        ak = units_of(n)[1]
        if ak is None:
            return None
        full += len(ak)
        marks += len(ak) - (1 if ak and ak[-1][1] == "" and ak[-1][0] in ("m", "h") else 0)
    return marks + numerals, full + numerals


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="../data")
    ap.add_argument("--out", default="../results/length_test.json")
    a = ap.parse_args()
    d = Path(a.data)
    readings = {r["id"]: r for r in read_tsv(d / "readings.tsv")}
    out = []
    for ins in read_tsv(d / "sign_counts.tsv"):
        lo, hi = int(ins["count_lo"]), int(ins["count_hi"])
        for rid in ins["readings"].split(","):
            r = readings[rid]
            c = count(r["reading"])
            if c is None:
                verdict = "not scored"
            elif ins["confidence"] == "low":
                verdict = "not scored"
            elif lo <= c[0] <= hi or lo <= c[1] <= hi:
                verdict = "pass"
            else:
                verdict = "fail"
            out.append(dict(inscription=ins["inscription"], signs=f"{lo}" if lo == hi else f"{lo}-{hi}",
                            confidence=ins["confidence"], id=rid, reader=r["reader"], reading=r["reading"],
                            aksharas=None if c is None else (c[0] if c[0] == c[1] else f"{c[0]}-{c[1]}"),
                            verdict=verdict))
    for o in out:
        print(f"{o['inscription']:18s} signs {o['signs']:4s} ({o['confidence']:8s}) {o['id']:5s} {o['reader']:15s} "
              f"{str(o['aksharas']):6s} {o['verdict']:10s} {o['reading']}")
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
