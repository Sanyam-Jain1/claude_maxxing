"""Do published shell-script readings look like Indic names, or like random syllable strings?

A correct decipherment of name graffiti should yield strings with the sound
pattern of attested names of the period: their phoneme sequences, their
consonant frequencies, and often the names themselves.  A reading procedure
that matches ornate shapes to letters with free rotation and free deletion of
strokes has no reason to produce that pattern.  This script measures which of
the two the published readings resemble.

Comparison sets (all normalised identically):
  names       attested personal names: Fleet CII III (Gupta), Lueders' list
              (Brahmi donor inscriptions, mostly Prakrit), Epigraphia Indica 1-18
              indexes.  Held-out scoring uses 10-fold cross-validation.
  prakrit     Lueders names scored by a model trained only on Fleet + EI, to
              show that genuine Prakrit names are NOT penalised by a model
              trained mostly on Sanskrit (the "hybrid dialect" defence).
  uniform     random strings: each aksara = uniform consonant (or none) +
              uniform vowel, lengths matched to the readings.
  shuffled    random strings with each aksara drawn from the names' aksara
              frequencies (right letter frequencies, no phonotactics).

Statistic: per-phoneme cross-entropy (bits) under an interpolated trigram
phoneme model with Witten-Bell-style backoff, trained on names.

Normalisation merges vowel length, dental/retroflex, s/sh(ś)/ṣ is kept as
s vs sh only where the source romanisation distinguishes it, and c/ch(C).
Readings printed with a corrupted diacritic font (status 'garbled' in
readings.tsv) are excluded.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from names import phonemes, aksharas  # noqa: E402

DIAC = {"ā": "a", "ī": "i", "ū": "u", "ṛ": "ri", "ṝ": "ri", "ṣ": "sh", "ś": "s", "ṇ": "n", "ṭ": "t",
        "ḍ": "d", "ṁ": "m", "ṃ": "m", "ḷ": "l", "ñ": "n", "ṅ": "n", "ḥ": "h"}


def norm_word(w: str) -> str | None:
    w = unicodedata.normalize("NFC", w).lower()
    w = "".join(DIAC.get(c, c) for c in w)
    w = unicodedata.normalize("NFKD", w)
    w = "".join(c for c in w if not unicodedata.combining(c))
    w = w.replace("w", "v")
    w = re.sub(r"[^a-z]", "", w)
    # merge c / ch / chh  (old romanisation: ch = c, chh = C; modern: c = c, ch = C)
    w = w.replace("chh", "ch")
    w = re.sub(r"c(?!h)", "ch", w)
    # collapse doubled vowels (printed vowel length)
    w = re.sub(r"([aiueo])\1", r"\1", w)
    return w or None


def units_of(w: str):
    ph = phonemes(w)
    if ph is None:
        return None, None
    ak = aksharas(ph)
    return ph, ak


def load_names(data: Path) -> dict[str, list[str]]:
    out = {}
    for lab in ("fleet", "luders", "ei"):
        ws = []
        for l in (data / f"names_{lab}.txt").read_text().split():
            n = norm_word(l)
            if n and units_of(n)[0] is not None:
                ws.append(n)
        out[lab] = ws
    return out


def load_readings(path: Path):
    rows = []
    lines = [l for l in path.read_text().splitlines() if l and not l.startswith("#")]
    head = lines[0].split("\t")
    for l in lines[1:]:
        f = dict(zip(head, l.split("\t")))
        if f["status"] in ("garbled", "secondhand", "variant"):   # variant/secondhand: a later form of a reading already counted
            continue
        txt = re.sub(r"\(or [^)]*\)", " ", f["reading"])       # alternative numerals
        txt = re.sub(r"\d+", " ", txt)
        txt = txt.replace("(", "").replace(")", "").replace("/", "")
        words = []
        for w in re.split(r"[\s\-,]+", txt):
            n = norm_word(w)
            if n and units_of(n)[0] is not None:
                words.append(n)
        # a reading printed syllable by syllable ("vi bhu tā ...") is one word, not several
        if len(words) >= 3 and all(len(units_of(w)[1]) == 1 for w in words):
            words = ["".join(words)]
        f["words"] = words
        rows.append(f)
    return rows


class PhonLM:
    """Interpolated trigram over phoneme codes with BOS/EOS; Witten-Bell weights."""

    def __init__(self, words: list[str]):
        self.c3, self.c2, self.c1 = defaultdict(Counter), defaultdict(Counter), Counter()
        for w in words:
            s = ["<s>", "<s>"] + phonemes(w) + ["</s>"]
            for i in range(2, len(s)):
                self.c3[(s[i - 2], s[i - 1])][s[i]] += 1
                self.c2[s[i - 1]][s[i]] += 1
                self.c1[s[i]] += 1
        self.V = len(self.c1) + 1
        self.N = sum(self.c1.values())

    @staticmethod
    def _wb(c: Counter, x, lower: float) -> float:
        n, t = sum(c.values()), len(c)
        if n == 0:
            return lower
        lam = n / (n + t)
        return lam * c[x] / n + (1 - lam) * lower

    def logp(self, w: str) -> tuple[float, int]:
        s = ["<s>", "<s>"] + phonemes(w) + ["</s>"]
        tot = 0.0
        for i in range(2, len(s)):
            p1 = (self.c1[s[i]] + 1) / (self.N + self.V)
            p2 = self._wb(self.c2[s[i - 1]], s[i], p1)
            p3 = self._wb(self.c3[(s[i - 2], s[i - 1])], s[i], p2)
            tot += math.log2(p3)
        return tot, len(s) - 2


def xent(lm: PhonLM, words: list[str]) -> list[float]:
    out = []
    for w in words:
        lp, n = lm.logp(w)
        out.append(-lp / n)
    return out


CONS_SET = ["k", "K", "g", "G", "c", "j", "J", "t", "T", "d", "D", "n", "p", "P", "b", "B", "m",
            "y", "r", "l", "v", "s", "S", "h"]
VOW_SET = ["a", "i", "u", "e", "o", "E", "O"]
DECODE = {"K": "kh", "G": "gh", "c": "ch", "J": "jh", "T": "th", "D": "dh", "P": "ph", "B": "bh",
          "S": "sh", "E": "ai", "O": "au"}


def unit_str(u) -> str:
    cl, v = u
    return "".join(DECODE.get(c, c) for c in cl) + DECODE.get(v, v)


def random_words(lengths: list[int], rng: random.Random, mode: str, unit_freq: Counter | None = None) -> list[str]:
    out = []
    units = list(unit_freq) if unit_freq else None
    weights = [unit_freq[u] for u in units] if unit_freq else None
    for L in lengths:
        while True:
            us = []
            for i in range(L):
                if mode == "uniform":
                    c = rng.choice(CONS_SET + [""] if i == 0 else CONS_SET)
                    us.append((c, rng.choice(VOW_SET)))
                else:
                    us.append(rng.choices(units, weights)[0])
            w = "".join(unit_str(u) for u in us)
            if phonemes(w) is not None:
                out.append(w)
                break
    return out


ASPIRATES = {"K", "G", "J", "T", "D", "P", "B"}


def cons_profile(words: list[str]) -> Counter:
    c = Counter()
    for w in words:
        for p in phonemes(w):
            if not p.startswith("V"):
                c[p] += 1
    return c


def jsd(a: Counter, b: Counter) -> float:
    keys = set(a) | set(b)
    na, nb = sum(a.values()), sum(b.values())
    out = 0.0
    for k in keys:
        p, q = a[k] / na, b[k] / nb
        m = (p + q) / 2
        if p:
            out += 0.5 * p * math.log2(p / m)
        if q:
            out += 0.5 * q * math.log2(q / m)
    return out


def pct(xs, q):
    xs = sorted(xs)
    i = min(len(xs) - 1, max(0, int(round(q * (len(xs) - 1)))))
    return xs[i]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    data = Path(a.data)
    names = load_names(data)
    allnames = sorted(set(names["fleet"] + names["luders"] + names["ei"]))
    rows = load_readings(data / "readings.tsv")
    groups = {
        "mukherjee": [w for r in rows if r["reader"].startswith("B.N.") for w in r["words"]],
        "singh_ahmadpur": [w for r in rows if r["reader"].startswith("A.K.") for w in r["words"]],
        "salomon_tentative": [w for r in rows if r["reader"] == "R. Salomon" for w in r["words"]],
        # D. Kumar's readings (BHU thesis 2022); kept apart so the earlier groups are unchanged
        "kumar_2022": [w for r in rows if r["reader"] == "D. Kumar" for w in r["words"]],
    }
    groups["all_mukherjee_method"] = groups["mukherjee"] + groups["singh_ahmadpur"]

    # held-out names: 10-fold CV
    idx = list(range(len(allnames)))
    rng.shuffle(idx)
    held, held_w = [], []
    for k in range(10):
        test = [allnames[i] for i in idx[k::10]]
        train = [allnames[i] for j, i in enumerate(idx) if j % 10 != k]
        held += xent(PhonLM(train), test)
        held_w += test
    lm = PhonLM(allnames)
    lm_sk = PhonLM(sorted(set(names["fleet"] + names["ei"])))
    prakrit_only = sorted(set(names["luders"]) - set(names["fleet"]) - set(names["ei"]))
    res = {"n_names": len(allnames), "names_heldout": held,
           "prakrit_vs_sanskrit_lm": xent(lm_sk, prakrit_only)}

    # length distribution in aksaras of the method's readings, for matched random strings
    meth = groups["all_mukherjee_method"]
    lens = [len(units_of(w)[1]) for w in meth if units_of(w)[1]]
    unit_freq = Counter()
    for w in allnames:
        ak = units_of(w)[1]
        if ak:
            unit_freq.update(ak)
    rand_u = random_words(lens * 20, rng, "uniform")
    rand_s = random_words(lens * 20, rng, "shuffled", unit_freq)
    res["random_uniform"] = xent(lm, rand_u)
    res["random_shuffled"] = xent(lm, rand_s)
    for g, ws in groups.items():
        res[g] = xent(lm, ws)
        res[g + "_words"] = ws

    # consonant profile
    prof = {"names": cons_profile(allnames), "method": cons_profile(meth),
            "random_uniform": cons_profile(rand_u), "random_shuffled": cons_profile(rand_s)}
    res["cons_profile"] = {k: dict(v) for k, v in prof.items()}

    def asp(c: Counter) -> float:
        return sum(v for k, v in c.items() if k in ASPIRATES) / sum(c.values())
    # bootstrap the method readings at the WORD level (they are not independent phonemes)
    boots = []
    for _ in range(2000):
        smp = [rng.choice(meth) for _ in meth]
        boots.append(asp(cons_profile(smp)))
    # sampling distribution of the same statistic for random draws of real names of equal count
    name_draws = []
    for _ in range(2000):
        smp = rng.sample(allnames, len(meth))
        name_draws.append(asp(cons_profile(smp)))
    res["aspirate_share"] = {k: asp(v) for k, v in prof.items()}
    res["aspirate_share_method_ci"] = [pct(boots, 0.025), pct(boots, 0.975)]
    res["aspirate_share_names_draws_q"] = [pct(name_draws, 0.025), pct(name_draws, 0.5), pct(name_draws, 0.975), pct(name_draws, 0.999)]
    # JSD to the names profile: method vs equal-size samples of held-out names
    js_names = []
    for _ in range(500):
        smp = rng.sample(allnames, len(meth))
        js_names.append(jsd(cons_profile(smp), prof["names"]))
    res["jsd_to_names"] = {"method": jsd(prof["method"], prof["names"]),
                           "random_uniform": jsd(prof["random_uniform"], prof["names"]),
                           "random_shuffled": jsd(prof["random_shuffled"], prof["names"]),
                           "names_samples_q": [pct(js_names, 0.5), pct(js_names, 0.95), pct(js_names, 0.999)]}

    # lexical hits: reading words that are attested names
    nameset = set(allnames)
    res["lexical"] = {}
    for g in ("mukherjee", "singh_ahmadpur", "salomon_tentative"):
        ws = [w for w in groups[g] if len(units_of(w)[1] or []) >= 3]
        res["lexical"][g] = {"n": len(ws), "hits": sorted(w for w in ws if w in nameset)}
    # benchmark: how often a real name of one corpus is attested in the others
    lud = [w for w in names["luders"] if len(units_of(w)[1] or []) >= 3]
    other = set(names["fleet"]) | set(names["ei"])
    res["lexical"]["benchmark_luders_in_fleet_ei"] = {"n": len(lud), "hits": sum(w in other for w in lud)}
    # length-matched percentiles: each reading word against held-out names with the
    # same number of PHONEMES (+-1).  If readings were drawn like names, these
    # percentiles would be uniform on [0, 1] (mean 0.5, 5% above 0.95).
    from scipy import stats
    hl = [(len(phonemes(w)), x) for w, x in zip(held_w, held)]
    res["length_matched"] = {}
    for g in ("mukherjee", "singh_ahmadpur", "all_mukherjee_method", "kumar_2022"):
        pcts = []
        for w, x in zip(groups[g], res[g]):
            n = len(phonemes(w))
            ref = [y for m, y in hl if abs(m - n) <= 1]
            if len(ref) < 30:   # very long readings: use the 30 names closest in length
                ref = [y for m, y in sorted(hl, key=lambda t: abs(t[0] - n))[:30]]
            pcts.append(sum(y < x for y in ref) / len(ref))
        above = sum(p > 0.95 for p in pcts)
        res["length_matched"][g] = {
            "n": len(pcts), "mean_percentile": sum(pcts) / len(pcts), "above_95": above,
            "binom_p_above_95": stats.binomtest(above, len(pcts), 0.05, alternative="greater").pvalue,
            "ks_uniform_p": stats.kstest(pcts, "uniform").pvalue, "percentiles": pcts}
    res["mannwhitney_p"] = {
        g: {"vs_names": stats.mannwhitneyu(res[g], held, alternative="greater").pvalue,
            "vs_prakrit": stats.mannwhitneyu(res[g], res["prakrit_vs_sanskrit_lm"], alternative="greater").pvalue,
            "vs_shuffled": stats.mannwhitneyu(res[g], res["random_shuffled"], alternative="two-sided").pvalue}
        for g in ("mukherjee", "singh_ahmadpur", "all_mukherjee_method", "kumar_2022")}
    # name-length check: per-phoneme entropy vs length among held-out names
    res["names_len_xent_spearman"] = stats.spearmanr([m for m, _ in hl], [y for _, y in hl]).statistic
    json.dump(res, open(a.out, "w"), indent=1, default=list)

    def summ(xs):
        return f"median {pct(xs, .5):.2f}  IQR {pct(xs, .25):.2f}-{pct(xs, .75):.2f}  n={len(xs)}"
    print("cross-entropy, bits/phoneme")
    for k in ("names_heldout", "prakrit_vs_sanskrit_lm", "mukherjee", "singh_ahmadpur", "salomon_tentative",
              "kumar_2022", "all_mukherjee_method", "random_shuffled", "random_uniform"):
        print(f"  {k:24s} {summ(res[k])}")
    q95 = pct(held, 0.95)
    for g in ("mukherjee", "singh_ahmadpur", "kumar_2022"):
        xs = res[g]
        print(f"  {g}: share above the 95th pct of held-out names ({q95:.2f}): {sum(x > q95 for x in xs)}/{len(xs)}")
    print("aspirate share", {k: round(v, 3) for k, v in res["aspirate_share"].items()},
          "method CI", [round(x, 3) for x in res["aspirate_share_method_ci"]],
          "names draws q", [round(x, 3) for x in res["aspirate_share_names_draws_q"]])
    print("JSD to names", {k: (round(v, 4) if isinstance(v, float) else [round(x, 4) for x in v]) for k, v in res["jsd_to_names"].items()})
    print("lexical", res["lexical"])
    for g, d in res["length_matched"].items():
        print(f"length-matched {g}: mean pct {d['mean_percentile']:.2f}, above 95th {d['above_95']}/{d['n']} "
              f"(binom p={d['binom_p_above_95']:.2g}), KS-uniform p={d['ks_uniform_p']:.2g}")
    print("Mann-Whitney", {g: {k: f"{v:.2g}" for k, v in d.items()} for g, d in res["mannwhitney_p"].items()})
    print("spearman(len, xent) among names", round(res["names_len_xent_spearman"], 3))


if __name__ == "__main__":
    main()
