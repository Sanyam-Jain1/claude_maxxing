"""Look-elsewhere test: under Mukherjee's reading rules, how often does a random
shell inscription admit SOME reading that is an attested personal name?

Inputs
  results/glyph_freedom.json  per-sign candidate scores (see glyph_freedom.py)
  data/names_*.txt            attested names (Fleet, Lueders, EI)

Model of the reader
  * A sign's consonant may be any letter that fits it under the reader's rules
    (literal reader: rotation +-90 deg and free deletion of strokes; strict
    reader: rotation only, every stroke explained).  "Fits" = score <= tau,
    where tau is the 95th percentile of the TRUE letter's score on honest
    variants, i.e. the tolerance needed to read real letters 95% of the time.
  * Vowel signs: Mukherjee treats flourishes as extended vowel marks and allows
    other flourishes to be ignored, so the vowel of each aksara is free
    ("free vowels").  We also run "fixed vowels", where each sign's vowel is
    determined (drawn at random) and must match.
  * Each sign's candidate set comes from a real simulated observation of a
    random letter with k random flourishes (k = 0..3).
  * Lexicon: attested names made only of simple aksaras (no conjuncts), with
    the same aksara count as the inscription, optionally preceded by sri.
    Mukherjee also reads conjuncts, compounds and ordinary words
    (vicurnita, tamtramayi, phuva), and draws on many periods of Brahmi; all
    of that is excluded here, so the chance rates are LOWER BOUNDS.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from audit_readings import norm_word, units_of  # noqa: E402

# glyph labels -> normalised consonant codes used by names.py
MERGE = {"tt": "t", "TT": "T", "dd": "d", "DD": "D", "nn": "n", "N": "n", "Y": "n", "SS": "S", "S": "s"}
VOWELS = ["a", "i", "u", "e", "o", "E", "O"]


def label_to_cons(lab: str) -> str:
    if lab.startswith("#"):
        return ""            # independent vowel: vowel-initial aksara
    return MERGE.get(lab, lab)


def lexicon(data: Path, n: int) -> list[list[tuple[str, str]]]:
    out = set()
    for lab in ("fleet", "luders", "ei"):
        for l in (data / f"names_{lab}.txt").read_text().split():
            w = norm_word(l)
            if not w:
                continue
            _, ak = units_of(w)
            if not ak or any(len(c) > 1 or v == "" for c, v in ak):
                continue
            ak = tuple(ak)
            if len(ak) == n:
                out.add(ak)
            if len(ak) == n - 1:          # sri + name  (sri itself is a conjunct; we allow it as one sign)
                out.add((("sr", "i"),) + ak)
    return [list(a) for a in sorted(out)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--glyph", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--trials", type=int, default=4000)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    G = json.load(open(a.glyph))
    labels = G["labels"]
    cons = [label_to_cons(l) for l in labels]
    cal = G["cal"]
    tau = {}
    for r, j in (("literal", 1), ("strict", 2)):
        true = np.array([c[j][c[0]] for c in cal])
        tau[r] = float(np.quantile(true, 0.95))
    res = {"tau": tau, "ambiguity": {}, "chance": {}}
    # candidate sets per observation
    obs = {}
    for k, i, lit, st in G["orn"]:
        for r, sc in (("literal", lit), ("strict", st)):
            sc = np.array(sc)
            fit = [j for j in range(len(sc)) if sc[j] <= tau[r]]
            obs.setdefault((r, k), []).append((i, fit))
    for (r, k), lst in sorted(obs.items()):
        sizes = [len(f) for _, f in lst]
        consz = [len({cons[j] for j in f}) for _, f in lst]
        res["ambiguity"][f"{r}_k{k}"] = {
            "letters_mean": float(np.mean(sizes)), "letters_median": float(np.median(sizes)),
            "distinct_cons_mean": float(np.mean(consz)),
            "true_letter_fits": float(np.mean([i in f for i, f in lst])),
            "true_letter_unique": float(np.mean([f == [i] for i, f in lst]))}
    for n in range(3, 9):
        lex = lexicon(Path(a.data), n)
        res.setdefault("lexicon_size", {})[n] = len(lex)
        for (r, k), lst in sorted(obs.items()):
            for vmode in ("free", "fixed"):
                hits = 0
                for _ in range(a.trials):
                    signs = [rng.choice(lst)[1] for _ in range(n)]
                    cs = [{cons[j] for j in f} for f in signs]
                    vs = None if vmode == "free" else [rng.choice(VOWELS) for _ in range(n)]
                    ok = False
                    for name in lex:
                        good = True
                        for idx, (c, v) in enumerate(name):
                            c0 = "s" if c == "sr" else c       # sri read off an s-like sign
                            if c0 not in cs[idx] or (vs is not None and v != vs[idx]):
                                good = False
                                break
                        if good:
                            ok = True
                            break
                    hits += ok
                res["chance"][f"{r}_k{k}_{vmode}_n{n}"] = hits / a.trials
    # Lexicon-free measure: probability that ONE given name of n simple aksaras is an
    # admissible reading of a random n-sign inscription (consonant must be in each
    # sign's fit set; vowels free).  Multiply by the size of the reader's vocabulary
    # of n-syllable names/phrases to get the expected number of admissible readings.
    allnames = []
    for n in range(3, 9):
        allnames += [x for x in lexicon(Path(a.data), n) if x[0][0] != "sr"]
    res["per_name_match"] = {}
    res["readings_space_log10"] = {}
    for (r, k), lst in sorted(obs.items()):
        pc = {}
        for nm in allnames:
            for c, _ in nm:
                pc.setdefault(c, np.mean([c in {cons[j] for j in f} for _, f in lst]))
        for n in range(3, 9):
            nms = [x for x in allnames if len(x) == n]
            if nms:
                res["per_name_match"][f"{r}_k{k}_n{n}"] = float(np.mean([np.prod([pc[c] for c, _ in x]) for x in nms]))
            sz = np.mean([len({cons[j] for j in f}) for _, f in lst])
            res["readings_space_log10"][f"{r}_k{k}_n{n}"] = float(n * np.log10(max(sz, 1e-9) * len(VOWELS)))
    json.dump(res, open(a.out, "w"), indent=1)
    print("tau", tau)
    for k, v in res["ambiguity"].items():
        print(k, {kk: round(vv, 2) for kk, vv in v.items()})
    print("lexicon sizes", res["lexicon_size"])
    for r in ("literal", "strict"):
        for vmode in ("free", "fixed"):
            for k in range(4):
                row = [res["chance"].get(f"{r}_k{k}_{vmode}_n{n}") for n in range(3, 9)]
                print(f"{r:7s} {vmode:5s} k={k}", " ".join(f"{x:.3f}" for x in row))
    print("per-name match probability (free vowels), n=3..8; and log10 size of the reading space")
    for r in ("literal", "strict"):
        for k in range(4):
            row = [res["per_name_match"].get(f"{r}_k{k}_n{n}", float("nan")) for n in range(3, 9)]
            sp = [res["readings_space_log10"][f"{r}_k{k}_n{n}"] for n in range(3, 9)]
            print(f"{r:7s} k={k}", " ".join(f"{x:.2e}" for x in row), "| space", " ".join(f"{x:.1f}" for x in sp))


if __name__ == "__main__":
    main()
