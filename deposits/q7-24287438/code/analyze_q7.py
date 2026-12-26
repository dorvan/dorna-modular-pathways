"""Analysis of q=7 gap-class dataset -> reproduces Results I/III/V of 24287438.

Binary format (sieve_q7.c): per window file q7_w<lo>.bin
  header: u64 lo, u64 hi, u32 nh, u64 h[nh], u32 na
  payload per (a_idx, h_idx): int32[nsub][9] = {nprimes, nsteps, cls0..cls6}

Estimators (paper section 6):
  elasticity: OLS of y_i = Ns_i/N_i on x_i = log N_i (centered),
              eps_s = beta_s / p_s,  p_s = sum Ns_i / sum N_i
              N_i = steps starting in sub-window (gap classes)
              or class-a prime count (class counts)
  variance ratio: sample var(N_i)/mean(N_i), SE = ratio*sqrt(2/(n-1))
"""
import numpy as np, json, struct, os, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
DATA = "data"
H_LABEL = {1000: "1e3", 10000: "1e4", 100000: "1e5", 1000000: "1e6", 10000000: "1e7"}

# Table 5 measured elasticities (a=1), classes s=0..6 == gap mod 98 {0,14,...,84}
T5_MEAS = {
    "1e11": [-0.449, 0.048, 0.145, 0.225, -0.129, -0.101, -0.031],
    "1e12": [-0.394, 0.040, 0.135, 0.246, -0.194, -0.040, -0.056],
    "1e13": [-0.413, 0.113, 0.070, 0.235, -0.113, -0.054, -0.078],
    "1e14": [-0.302, 0.064, 0.101, 0.208, -0.200, -0.061, 0.002],
    "1e15": [-0.320, 0.080, 0.088, 0.164, -0.131, 0.008, -0.056]}
T5_SE = {
    "1e11": [0.042, 0.030, 0.029, 0.027, 0.036, 0.032, 0.033],
    "1e12": [0.039, 0.029, 0.028, 0.027, 0.035, 0.031, 0.032],
    "1e13": [0.038, 0.029, 0.028, 0.026, 0.033, 0.031, 0.031],
    "1e14": [0.038, 0.029, 0.028, 0.027, 0.033, 0.031, 0.031],
    "1e15": [0.025, 0.020, 0.019, 0.018, 0.023, 0.021, 0.021]}


def load_window(path):
    d = open(path, "rb").read()
    lo, hi = struct.unpack_from("<QQ", d, 0)
    nh = struct.unpack_from("<I", d, 16)[0]
    H = list(struct.unpack_from(f"<{nh}Q", d, 20))
    na = struct.unpack_from("<I", d, 20 + 8 * nh)[0]
    off = 24 + 8 * nh
    nsub = [(hi - lo + h - 1) // h for h in H]
    blocks = {}
    pos = off
    for a in range(na):
        for hi_ in range(nh):
            n = nsub[hi_] * 9
            arr = np.frombuffer(d, dtype="<i4", count=n, offset=pos).reshape(nsub[hi_], 9).copy()
            blocks[(a + 1, H[hi_])] = arr
            pos += n * 4
    assert pos == len(d), (pos, len(d))
    return lo, hi, H, na, blocks


def ols_elasticity(Ni, Nsi):
    """eps_s for s=0..6. Ni = denominator counts, Nsi = [nsub,7]."""
    m = Ni > 0
    Ni_, Nsi_ = Ni[m], Nsi[m]
    y = Nsi_ / Ni_[:, None]
    x = np.log(Ni_)
    x = x - x.mean()
    p = Nsi_.sum(0) / Ni_.sum()
    out = []
    for s in range(7):
        beta, res, *_ = np.polyfit(x, y[:, s], 1, full=True)[:2] if False else (None,) * 4
        # manual OLS with SE
        xm = x.mean(); ym = y[:, s].mean()
        Sxx = ((x - xm) ** 2).sum()
        b = ((x - xm) * (y[:, s] - ym)).sum() / Sxx
        a0 = ym - b * xm
        r = y[:, s] - (a0 + b * x)
        dof = len(x) - 2
        s2 = (r ** 2).sum() / dof
        se_b = np.sqrt(s2 / Sxx)
        out.append((b / p[s], se_b / p[s], p[s], len(x)))
    return out


def variance_ratio(Ni):
    Ni = Ni[Ni > 0].astype(float)
    n = len(Ni)
    r = Ni.var(ddof=1) / Ni.mean()
    return r, r * np.sqrt(2.0 / (n - 1)), n


def main():
    files = sorted(f for f in os.listdir(DATA) if f.startswith("q7_w"))
    summary = {}
    for fn in files:
        lo, hi, H, na, blocks = load_window(os.path.join(DATA, fn))
        lab = f"{lo:.0e}".replace("e+0", "e+").replace("e+", "e")
        lab = {100000000000: "1e11", 1000000000000: "1e12", 10000000000000: "1e13",
               100000000000000: "1e14", 1000000000000000: "1e15"}[lo]
        wsum = {"lo": lo, "hi": hi, "label": lab}
        # prime totals per class (sanity vs li)
        for h in H:
            pass
        # elasticity at h=1e5 (main) and 1e4 (robustness), class a=1
        for htag, h in (("h1e5", 100000), ("h1e4", 10000)):
            arr = blocks[(1, h)]
            Ni_steps = arr[:, 1].astype(float)
            Nsi = arr[:, 2:9].astype(float)
            eps = ols_elasticity(Ni_steps, Nsi)
            wsum[f"eps_a1_{htag}"] = [round(e[0], 4) for e in eps]
            wsum[f"eps_se_{htag}"] = [round(e[1], 4) for e in eps]
            if htag == "h1e5":
                wsum["nsub"] = int(len(arr))
                wsum["steps_total"] = int(Ni_steps.sum())
                wsum["primes_a1"] = int(arr[:, 0].sum())
                wsum["gapfreq"] = [round(float(x), 6) for x in Nsi.sum(0) / Ni_steps.sum()]
        # variance of class-a prime counts, all h
        varres = {}
        for h in H:
            arr = blocks[(1, h)]
            r, se, n = variance_ratio(arr[:, 0].astype(float))
            varres[H_LABEL[h]] = {"ratio": round(r, 4), "se": round(se, 4), "n": n,
                                  "mean": round(float(arr[:, 0].mean()), 2)}
        wsum["var_a1_primes"] = varres
        # all classes pooled prime count at h=1e5 (for "all primes" variance)
        arr = blocks[(1, 100000)]
        tot = sum(blocks[(a, 100000)][:, 0] for a in range(1, 7))
        r, se, n = variance_ratio(tot.astype(float))
        wsum["var_allprimes_h1e5"] = {"ratio": round(r, 4), "se": round(se, 4)}
        summary[lab] = wsum
        # validation print vs Table 5
        if lab in T5_MEAS:
            e = wsum["eps_a1_h1e5"]
            diffs = [round(e[s] - T5_MEAS[lab][s], 3) for s in range(7)]
            print(f"{lab}: eps={e}")
            print(f"   T5 ={T5_MEAS[lab]}")
            print(f"   diff={diffs}  max={max(abs(x) for x in diffs):.3f}")
    json.dump(summary, open("q7_analysis.json", "w"), indent=1)
    print("written q7_analysis.json")


if __name__ == "__main__":
    main()
