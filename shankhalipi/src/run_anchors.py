"""How much do a few independently known sign values help?  (main-only observation)

Usage: python run_anchors.py OUT.jsonl
"""
import itertools, json, os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
from collections import Counter
from multiprocessing import Pool
import numpy as np
import shellsim as S
from run_power import pools, P_SRI


def run(cfg):
    t0 = time.time()
    rng = np.random.default_rng(cfg["seed"])
    text_pool, lm_pool = pools(cfg["lm"], rng)
    plain = S.make_plaintext(text_pool, cfg["n"], rng, "novel", P_SRI)
    cip = S.encipher(plain, S.NOISE[cfg["noise"]], rng)
    lm = S.LM(lm_pool, P_SRI, False)
    Bm, _, mains = S.true_emissions(lm, cip, False)
    freq = Counter(m for ms in cip["true_m"] for m in ms if m in mains)
    anchors = [mains.index(m) for m, _ in freq.most_common(cfg["k"])]
    res = S.decode(lm, cip, False, rng, restarts=6, clamp={i: Bm[i] for i in anchors})
    key = {g: res.mains[int(np.argmax(res.counts_m[:, g]))] for g in range(cip["G"])
           if res.counts_m[:, g].sum() > 0}
    out = dict(cfg)
    out.update({f"em_{k}": v for k, v in S.evaluate(cip, key).items()})
    # accuracy on tokens whose true unit was NOT anchored: what the anchors bought elsewhere
    anchored = {mains[i] for i in anchors}
    tot = ok = 0
    for ms, gs in zip(cip["true_m"], cip["g"]):
        for m, g in zip(ms, gs):
            if m not in anchored:
                tot += 1
                ok += key.get(g) == m
    out["acc_unanchored"] = ok / tot
    # same cipher decoded WITHOUT anchors, scored on the same (unanchored) tokens
    r0 = S.decode(lm, cip, False, rng, restarts=6)
    key0 = {g: r0.mains[int(np.argmax(r0.counts_m[:, g]))] for g in range(cip["G"])
            if r0.counts_m[:, g].sum() > 0}
    ok0 = sum(key0.get(g) == m for ms, gs in zip(cip["true_m"], cip["g"])
              for m, g in zip(ms, gs) if m not in anchored)
    out["acc_unanchored_noanchor"] = ok0 / tot
    out["em_tok_acc_noanchor"] = S.evaluate(cip, key0)["tok_acc"]
    out["anchored_token_share"] = 1 - tot / sum(len(s) for s in cip["g"])
    out["secs"] = time.time() - t0
    return out


if __name__ == "__main__":
    cfgs = [dict(lm=lm, n=n, noise="realistic", k=k, seed=s)
            for lm, n, k, s in itertools.product(["broad", "cross"], [400, 800], [3, 6, 10], range(3))]
    with Pool(4) as p, open(sys.argv[1], "w") as fh:
        for r in p.imap_unordered(run, cfgs):
            fh.write(json.dumps(r) + "\n"); fh.flush()
            print(r["lm"], r["n"], "k=", r["k"], "seed", r["seed"], "tok", round(r["em_tok_acc"], 2),
                  "unanchored", round(r["acc_unanchored"], 2), "same-subset w/o anchors", round(r["acc_unanchored_noanchor"], 2), "share", round(r["anchored_token_share"], 2), flush=True)
