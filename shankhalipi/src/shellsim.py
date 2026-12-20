"""Decipherability power analysis for the shell script (śaṅkhalipi).

Question: if shell inscriptions really are short Sanskrit/Prakrit personal names written
in a Brāhmī-derived abugida (Salomon's working hypothesis), could the sign values be
recovered from a corpus of the size and quality we can realistically assemble?

Method: encipher real attested Indic names with a hidden sign mapping, degrade the
result the way the real corpus is degraded, run a standard unsupervised decipherment
decoder (EM on an HMM with a fixed language model, after Knight et al. 2006), and
measure how much of the hidden mapping comes back.

Hypothesised encoding of one akṣara (consonant cluster + vowel):
  * main graph  = the conch-shaped central character: the first consonant of the
                  cluster, or an initial vowel
  * flourish    = super/subscript ornament: the vowel sign, plus a mark for any
                  subscript consonant
The flourishes are the hardest part of the real inscriptions to transcribe, so two
observation models are simulated: 'main' (central characters only) and 'main+fl'
(central characters plus a flourish class for every akṣara).
"""
from __future__ import annotations

import dataclasses
import math
from collections import Counter
from pathlib import Path

import numpy as np

import names as nm

SRI = ("Sr", "i")  # śrī; ś is merged with s by the OCR normalisation
DATA = Path(__file__).resolve().parent.parent / "data"


# ---------------------------------------------------------------------------
# plaintext

def to_units(name: str) -> list[tuple[str, str]]:
    ak = nm.aksharas(nm.phonemes(name))
    out = []
    for cl, v in ak:
        main = cl[0] if cl else "V" + v
        fl = (v if cl else "") + ("+" if len(cl) > 1 else "")
        out.append((main, fl or "_"))
    return out


def sri_units() -> list[tuple[str, str]]:
    return [("s", "i+")]


def load_names(which: str) -> list[str]:
    return [l.strip() for l in (DATA / f"names_{which}.txt").read_text().split("\n") if l.strip()]


class TrigramGen:
    """Akṣara-unit trigram (interpolated) used to generate novel names that follow the
    statistics of an attested pool without repeating its members verbatim."""

    def __init__(self, seqs, lam=(0.6, 0.3, 0.1)):
        self.lam = lam
        self.c3, self.c2, self.c1 = Counter(), Counter(), Counter()
        self.h2, self.h1 = Counter(), Counter()
        for s in seqs:
            s = ["<s>", "<s>"] + list(s) + ["</s>"]
            for i in range(2, len(s)):
                self.c3[(s[i - 2], s[i - 1], s[i])] += 1
                self.h2[(s[i - 2], s[i - 1])] += 1
                self.c2[(s[i - 1], s[i])] += 1
                self.h1[s[i - 1]] += 1
                self.c1[s[i]] += 1
        self.vocab = sorted(self.c1, key=str)
        self.n1 = sum(self.c1.values())
        self._cache = {}

    def dist(self, a, b):
        if (a, b) in self._cache:
            return self._cache[(a, b)]
        l3, l2, l1 = self.lam
        p = np.array([
            l3 * (self.c3[(a, b, w)] / self.h2[(a, b)] if self.h2[(a, b)] else 0)
            + l2 * (self.c2[(b, w)] / self.h1[b] if self.h1[b] else 0)
            + l1 * self.c1[w] / self.n1 for w in self.vocab])
        self._cache[(a, b)] = p / p.sum()
        return self._cache[(a, b)]

    def sample(self, rng, lo, hi, avoid=frozenset(), tries=1000):
        for _ in range(tries):
            a, b, out = "<s>", "<s>", []
            while len(out) <= hi:
                w = self.vocab[rng.choice(len(self.vocab), p=self.dist(a, b))]
                if w == "</s>":
                    break
                out.append(w)
                a, b = b, w
            if lo <= len(out) <= hi and tuple(out) not in avoid:
                return out
        raise RuntimeError("generator failed")


def make_plaintext(pool, n, rng, regime, p_sri, lo=3, hi=8):
    """pool: list of unit sequences.  regime 'attested' resamples real names,
    'novel' draws from a trigram fitted to the pool."""
    seqs = []
    if regime == "attested":
        ok = [s for s in pool if lo <= len(s) <= hi - 1]
        for i in rng.choice(len(ok), size=n, replace=True):
            seqs.append(list(ok[i]))
    else:
        gen = TrigramGen(pool)
        for _ in range(n):
            seqs.append(gen.sample(rng, lo, hi - 1))
    return [(sri_units() + s) if rng.random() < p_sri else s for s in seqs]


# ---------------------------------------------------------------------------
# cipher + degradation

@dataclasses.dataclass
class Noise:
    merge: float = 0.0     # fraction of main units assimilated into another unit's graph
    split: float = 0.0     # fraction of main units written with two allographs
    misread: float = 0.0   # per-token probability the transcriber records a wrong graph
    fl_misread: float = 0.0  # same for the flourish class


NOISE = {
    "clean": Noise(),
    "moderate": Noise(merge=0.10, split=0.25, misread=0.05, fl_misread=0.10),
    "realistic": Noise(merge=0.20, split=0.40, misread=0.10, fl_misread=0.25),
    "harsh": Noise(merge=0.30, split=0.60, misread=0.20, fl_misread=0.40),
}


def encipher(seqs, noise: Noise, rng):
    mains = sorted({u[0] for s in seqs for u in s})
    fls = sorted({u[1] for s in seqs for u in s})
    # main-unit -> list of graph ids (allographs); merges reuse another unit's graph
    gid, next_id = {}, 0
    order = list(rng.permutation(mains))
    n_merge = int(round(noise.merge * len(mains)))
    merged, keep = order[:n_merge], order[n_merge:]
    for u in keep:
        gid[u] = [next_id]
        next_id += 1
    for u in merged:
        gid[u] = list(gid[keep[rng.integers(len(keep))]])
    for u in rng.permutation(mains)[: int(round(noise.split * len(mains)))]:
        gid[u] = gid[u] + [next_id]
        next_id += 1
    G = next_id
    fid = {f: i for i, f in enumerate(rng.permutation(fls))}
    F = len(fls)
    obs_g, obs_f, true_m, true_f = [], [], [], []
    for s in seqs:
        g_s, f_s = [], []
        for m, f in s:
            g = gid[m][rng.integers(len(gid[m]))]
            if rng.random() < noise.misread:
                g = int(rng.integers(G))
            ff = fid[f]
            if rng.random() < noise.fl_misread:
                ff = int(rng.integers(F))
            g_s.append(g)
            f_s.append(ff)
        obs_g.append(g_s)
        obs_f.append(f_s)
        true_m.append([m for m, _ in s])
        true_f.append([f for _, f in s])
    return dict(g=obs_g, f=obs_f, true_m=true_m, true_f=true_f, G=G, F=F)


# ---------------------------------------------------------------------------
# language model over hidden states

class LM:
    """Bigram LM over hidden states with BOS/EOS, interpolated with a unigram and a
    uniform floor.  States are main units ('main') or (main, flourish) pairs."""

    def __init__(self, seqs, p_sri, pair: bool, extra_states=(), lam=0.7, floor=1e-3):
        key = (lambda u: u) if pair else (lambda u: u[0])
        weighted = [(s, 1 - p_sri) for s in seqs] + [(sri_units() + list(s), p_sri) for s in seqs]
        states = sorted({key(u) for s, _ in weighted for u in s} | set(extra_states))
        self.states, K = states, len(states)
        ix = {s: i for i, s in enumerate(states)}
        self.ix = ix
        uni = np.full(K, 1e-9)
        big = np.zeros((K + 1, K + 1))  # row/col K = boundary
        for s, w in weighted:
            ids = [K] + [ix[key(u)] for u in s] + [K]
            for a, b in zip(ids, ids[1:]):
                big[a, b] += w
            for i in ids[1:-1]:
                uni[i] += w
        uni /= uni.sum()
        rows = big.sum(1, keepdims=True)
        cond = np.divide(big, rows, out=np.zeros_like(big), where=rows > 0)
        p_end = big[:K, K].sum() / big[:K].sum()
        uni_ext = np.append(uni * (1 - p_end), p_end)
        T = lam * cond + (1 - lam) * uni_ext[None, :]
        T = (1 - floor) * T + floor / (K + 1)
        T[K, K] = 0
        T /= T.sum(1, keepdims=True)
        self.pi, self.A, self.eos = T[K, :K], T[:K, :K], T[:K, K]
        self.unigram = uni


# ---------------------------------------------------------------------------
# EM decoder

def _pad(seqs, L):
    out = np.full((len(seqs), L), 0, dtype=np.int64)
    for i, s in enumerate(seqs):
        out[i, : len(s)] = s
    return out


def forward_backward(lm: LM, E, lens):
    """E: (N, L, K) emission likelihoods. Returns posteriors (N,L,K) and total loglik."""
    N, L, K = E.shape
    alpha = np.zeros((N, L, K))
    logc = np.zeros(N)
    a = lm.pi[None, :] * E[:, 0]
    c = a.sum(1)
    alpha[:, 0] = a / c[:, None]
    logc += np.log(c)
    for t in range(1, L):
        live = lens > t
        a = (alpha[:, t - 1] @ lm.A) * E[:, t]
        c = np.where(live, a.sum(1), 1.0)
        alpha[:, t] = np.where(live[:, None], a / c[:, None], alpha[:, t - 1])
        logc += np.log(c)
    last = alpha[np.arange(N), lens - 1]
    fin = last @ lm.eos
    loglik = float((logc + np.log(fin)).sum())
    beta = np.zeros((N, L, K))
    for t in range(L - 1, -1, -1):
        is_last = lens - 1 == t
        inner = lens - 1 > t
        b = np.zeros((N, K))
        b[is_last] = lm.eos[None, :] / fin[is_last, None]
        if t + 1 < L and inner.any():
            nxt = E[inner, t + 1] * beta[inner, t + 1]
            b_in = nxt @ lm.A.T
            # rescale with the forward constants implicitly: normalise per row
            b[inner] = b_in
        beta[:, t] = b
    gamma = alpha * beta
    s = gamma.sum(2, keepdims=True)
    gamma = np.divide(gamma, s, out=np.zeros_like(gamma), where=s > 0)
    mask = (np.arange(L)[None, :] < lens[:, None])[:, :, None]
    return gamma * mask, loglik


@dataclasses.dataclass
class Result:
    loglik: float
    Bm: np.ndarray
    Bf: np.ndarray | None
    counts_m: np.ndarray


def decode(lm: LM, cip, pair: bool, rng, restarts=8, iters=150, tol=1e-5, alpha=0.01,
           init=None, clamp=None):
    """clamp: optional {main-unit index: emission row} held fixed (signs whose values are
    known independently, e.g. from a bilingual pair or duplicated names)."""
    lens = np.array([len(s) for s in cip["g"]])
    L = lens.max()
    g = _pad(cip["g"], L)
    f = _pad(cip["f"], L)
    G, F = cip["G"], cip["F"]
    if pair:
        mains = sorted({s[0] for s in lm.states})
        fls = sorted({s[1] for s in lm.states})
        sm = np.array([mains.index(s[0]) for s in lm.states])
        sf = np.array([fls.index(s[1]) for s in lm.states])
    else:
        mains = lm.states
        sm = np.arange(len(mains))
    M = len(mains)
    mask = np.arange(L)[None, :] < lens[:, None]
    onehot_g = np.zeros((g.size, G))
    onehot_g[np.arange(g.size), g.ravel()] = mask.ravel()
    if pair:
        Fs = len(fls)
        onehot_f = np.zeros((f.size, F))
        onehot_f[np.arange(f.size), f.ravel()] = mask.ravel()
    best = None
    for r in range(restarts):
        Bm = rng.dirichlet(np.ones(G), size=M) if init is None else init.copy()
        Bf = rng.dirichlet(np.ones(F), size=Fs) if pair else None
        for i, row in (clamp or {}).items():
            Bm[i] = row
        prev = -np.inf
        for it in range(iters):
            E = Bm[sm][:, g].transpose(1, 2, 0)  # (N,L,K)
            if pair:
                E = E * Bf[sf][:, f].transpose(1, 2, 0)
            gamma, ll = forward_backward(lm, E, lens)
            gflat = gamma.reshape(-1, gamma.shape[2])
            if pair:
                gm = np.zeros((gflat.shape[0], M))
                np.add.at(gm.T, sm, gflat.T)
                gf = np.zeros((gflat.shape[0], Fs))
                np.add.at(gf.T, sf, gflat.T)
                cf = gf.T @ onehot_f + alpha
                Bf = cf / cf.sum(1, keepdims=True)
            else:
                gm = gflat
            cm = gm.T @ onehot_g
            Bm = (cm + alpha) / (cm + alpha).sum(1, keepdims=True)
            for i, row in (clamp or {}).items():
                Bm[i] = row
            if ll - prev < tol * abs(ll):
                break
            prev = ll
        if best is None or ll > best.loglik:
            best = Result(ll, Bm, Bf, cm)
    best.mains = mains
    return best


def loglik_given(lm: LM, cip, pair, Bm, Bf=None, mains=None):
    lens = np.array([len(s) for s in cip["g"]])
    L = lens.max()
    g, f = _pad(cip["g"], L), _pad(cip["f"], L)
    if pair:
        fls = sorted({s[1] for s in lm.states})
        sm = np.array([mains.index(s[0]) for s in lm.states])
        sf = np.array([fls.index(s[1]) for s in lm.states])
        E = Bm[sm][:, g].transpose(1, 2, 0) * Bf[sf][:, f].transpose(1, 2, 0)
    else:
        E = Bm[:, g].transpose(1, 2, 0)
    return forward_backward(lm, E, lens)[1]


# ---------------------------------------------------------------------------
# evaluation

def true_emissions(lm, cip, pair, alpha=0.01):
    mains = sorted({s[0] for s in lm.states}) if pair else lm.states
    cm = np.zeros((len(mains), cip["G"]))
    for ms, gs in zip(cip["true_m"], cip["g"]):
        for m, gg in zip(ms, gs):
            if m in mains:
                cm[mains.index(m), gg] += 1
    Bm = (cm + alpha) / (cm + alpha).sum(1, keepdims=True)
    Bf = None
    if pair:
        fls = sorted({s[1] for s in lm.states})
        cf = np.zeros((len(fls), cip["F"]))
        for fs_, ff in zip(cip["true_f"], cip["f"]):
            for a, b in zip(fs_, ff):
                if a in fls:
                    cf[fls.index(a), b] += 1
        Bf = (cf + alpha) / (cf + alpha).sum(1, keepdims=True)
    return Bm, Bf, mains


def evaluate(cip, key):
    """key: graph id -> proposed main unit.  Returns accuracies a decipherer would care about."""
    tok = Counter()
    per_graph = {}
    for ms, gs in zip(cip["true_m"], cip["g"]):
        for m, gg in zip(ms, gs):
            per_graph.setdefault(gg, Counter())[m] += 1
    total = sum(sum(c.values()) for c in per_graph.values())
    correct = sum(c[key.get(gg)] for gg, c in per_graph.items())
    ceiling = sum(max(c.values()) for c in per_graph.values())
    freq = sorted(per_graph, key=lambda gg: -sum(per_graph[gg].values()))
    top10 = freq[:10]
    top10_ok = np.mean([key.get(gg) == per_graph[gg].most_common(1)[0][0] for gg in top10])
    types_ok = np.mean([key.get(gg) == per_graph[gg].most_common(1)[0][0]
                        for gg in freq if sum(per_graph[gg].values()) >= 5])
    full = np.mean([all(key.get(gg) == m for m, gg in zip(ms, gs))
                    for ms, gs in zip(cip["true_m"], cip["g"])])
    return dict(tok_acc=correct / total, ceiling=ceiling / total, top10=float(top10_ok),
                type_acc=float(types_ok), full_names=float(full))


def freq_key(lm, cip, pair):
    mains = sorted({s[0] for s in lm.states}) if pair else lm.states
    uni = np.zeros(len(mains))
    for st, p in zip(lm.states, lm.unigram):
        uni[mains.index(st[0] if pair else st)] += p
    gfreq = Counter(gg for gs in cip["g"] for gg in gs)
    order_m = [mains[i] for i in np.argsort(-uni)]
    return {gg: order_m[min(i, len(order_m) - 1)] for i, (gg, _) in enumerate(gfreq.most_common())}


def chance_acc(lm, cip, pair):
    mains = sorted({s[0] for s in lm.states}) if pair else lm.states
    uni = Counter()
    for st, p in zip(lm.states, lm.unigram):
        uni[st[0] if pair else st] += p
    toks = [m for ms in cip["true_m"] for m in ms]
    return float(np.mean([uni[m] for m in toks]))


def shuffle_null(cip, rng):
    """Same tokens and lengths, sequential structure destroyed."""
    flat = [(a, b, c, d) for gs, fs, ms, ts in zip(cip["g"], cip["f"], cip["true_m"], cip["true_f"])
            for a, b, c, d in zip(gs, fs, ms, ts)]
    idx = rng.permutation(len(flat))
    out = dict(cip)
    out["g"], out["f"], out["true_m"], out["true_f"] = [], [], [], []
    k = 0
    for gs in cip["g"]:
        chunk = [flat[i] for i in idx[k:k + len(gs)]]
        k += len(gs)
        out["g"].append([c[0] for c in chunk])
        out["f"].append([c[1] for c in chunk])
        out["true_m"].append([c[2] for c in chunk])
        out["true_f"].append([c[3] for c in chunk])
    return out
