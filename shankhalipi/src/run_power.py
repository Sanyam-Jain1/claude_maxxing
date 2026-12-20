"""Run the decipherability power-analysis grid.

Usage: python run_power.py OUT.jsonl [--quick] [--workers N]
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np

import shellsim as S

P_SRI = 0.3


def pools(lm_cond, rng):
    """Returns (text_pool, lm_pool).  The text pool generates the hidden names; the LM pool
    is all the decipherer knows about the language of the names."""
    fleet = [S.to_units(n) for n in S.load_names("fleet")]    # Gupta-era, Sanskrit
    luders = [S.to_units(n) for n in S.load_names("luders")]  # pre-Gupta, Prakrit
    ei = [S.to_units(n) for n in S.load_names("ei")]          # 5th-14th c., all India
    return {
        "oracle": (fleet, fleet),          # LM fitted to the very names it must read
        "broad": (fleet, ei),              # independent, broad Indic onomastics
        "broad+": (fleet, ei + luders),    # everything we have that is not the text
        "cross": (fleet, luders),          # Sanskrit text, Prakrit LM
        "cross_rev": (luders, fleet + ei), # Prakrit text, Sanskrit LM
    }[lm_cond]


def run_one(cfg):
    t0 = time.time()
    rng = np.random.default_rng(cfg["seed"])
    text_pool, lm_pool = pools(cfg["lm"], rng)
    pair = cfg["obs"] == "main+fl"
    plain = S.make_plaintext(text_pool, cfg["n"], rng, cfg["regime"], P_SRI)
    cip = S.encipher(plain, S.NOISE[cfg["noise"]], rng)
    lm = S.LM(lm_pool, P_SRI, pair)
    res = S.decode(lm, cip, pair, rng, restarts=cfg["restarts"])
    key = {g: res.mains[int(np.argmax(res.counts_m[:, g]))] for g in range(cip["G"])
           if res.counts_m[:, g].sum() > 0}
    out = dict(cfg)
    out.update({f"em_{k}": v for k, v in S.evaluate(cip, key).items()})
    out.update({f"freq_{k}": v for k, v in S.evaluate(cip, S.freq_key(lm, cip, pair)).items()})
    out["chance_tok_acc"] = S.chance_acc(lm, cip, pair)
    ntok = sum(len(s) for s in cip["g"])
    out["ntok"], out["G"], out["M_lm"] = ntok, cip["G"], len(res.mains)
    out["ll_em"] = res.loglik / ntok
    Bm, Bf, mains = S.true_emissions(lm, cip, pair)
    out["ll_truth"] = S.loglik_given(lm, cip, pair, Bm, Bf, mains) / ntok
    # refine from the true key: does EM stay near the truth or drift to a better-scoring wrong key?
    if cfg.get("truth_start", True) and not pair:
        r2 = S.decode(lm, cip, pair, rng, restarts=1, init=Bm)
        key2 = {g: r2.mains[int(np.argmax(r2.counts_m[:, g]))] for g in range(cip["G"])
                if r2.counts_m[:, g].sum() > 0}
        out["ll_truthstart"] = r2.loglik / ntok
        out["truthstart_tok_acc"] = S.evaluate(cip, key2)["tok_acc"]
    null = S.shuffle_null(cip, rng)
    rn = S.decode(lm, null, pair, rng, restarts=cfg["restarts"])
    out["ll_null"] = rn.loglik / ntok
    out["secs"] = time.time() - t0
    return out


def grid(quick):
    if quick:
        return [dict(lm=lm, regime="novel", n=n, noise=nz, obs="main", seed=s, restarts=4)
                for lm in ["oracle", "cross"] for n in [200, 800] for nz in ["clean", "realistic"]
                for s in [0]]
    cfgs = []
    lms = ["oracle", "broad", "broad+", "cross", "cross_rev"]
    for lm, n, nz, s in itertools.product(lms, [100, 200, 400, 800, 1600],
                                          ["clean", "moderate", "realistic", "harsh"], range(3)):
        cfgs.append(dict(lm=lm, regime="novel", n=n, noise=nz, obs="main", seed=s, restarts=6))
    for lm, n, nz, s in itertools.product(lms, [200, 800], ["clean", "realistic"], range(2)):
        cfgs.append(dict(lm=lm, regime="novel", n=n, noise=nz, obs="main+fl", seed=s, restarts=2))
    # attested-name regime (real names resampled, so names repeat: optimistic)
    for lm, n, nz, s in itertools.product(["oracle", "broad", "cross"], [200, 800],
                                          ["clean", "realistic"], range(3)):
        cfgs.append(dict(lm=lm, regime="attested", n=n, noise=nz, obs="main", seed=s, restarts=6))
    return cfgs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    cfgs = grid(a.quick)
    done = set()
    if os.path.exists(a.out):
        for line in open(a.out):
            r = json.loads(line)
            done.add(json.dumps({k: r[k] for k in cfgs[0]}, sort_keys=True))
    todo = [c for c in cfgs if json.dumps(c, sort_keys=True) not in done]
    print(f"{len(todo)} of {len(cfgs)} configs to run", flush=True)
    from multiprocessing import Pool
    with Pool(a.workers) as pool, open(a.out, "a") as fh:
        for i, r in enumerate(pool.imap_unordered(run_one, todo)):
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            print(f"[{i + 1}/{len(todo)}] {r['lm']:7s} {r['regime']:8s} n={r['n']:4d} "
                  f"{r['noise']:9s} {r['obs']:7s} s={r['seed']} em={r['em_tok_acc']:.2f} "
                  f"freq={r['freq_tok_acc']:.2f} ceil={r['em_ceiling']:.2f} "
                  f"({r['secs']:.0f}s)", flush=True)


if __name__ == "__main__":
    sys.exit(main())
