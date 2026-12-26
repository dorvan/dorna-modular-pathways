"""Extended q=7 statistics -> q7_stats.json (Tables 2,6,7 analogues + gap freqs).

Reads data/q7_w*.bin produced by sieve_q7 + analyze_q7.load_window.
"""
import numpy as np, json, os
import analyze_q7 as az

os.chdir(os.path.dirname(os.path.abspath(__file__)))
WIN = {"1e11": 100000000000, "1e12": 1000000000000, "1e13": 10000000000000,
       "1e14": 100000000000000, "1e15": 1000000000000000}
H_MAIN, H_ROB = 100000, 10000


def eps_for(arr):
    """arr [nsub,9]; returns eps[7], se[7], p[7] using steps denominator."""
    Ni = arr[:, 1].astype(float)
    Nsi = arr[:, 2:9].astype(float)
    return az.ols_elasticity(Ni, Nsi)


def main():
    # load all windows once
    W = {}
    for lab, lo in WIN.items():
        hi = {"1e15": 1000002000000000}.get(lab, lo + 1000000000)
        path = f"data/q7_w{lo}.bin"
        W[lab] = az.load_window(path)

    stats = {"q": 7, "windows": {}}
    # ---- per window: gap frequencies + elasticities per class a ----
    for lab in WIN:
        lo, hi, H, na, blocks = W[lab]
        w = {"label": lab}
        # gap-class frequencies pooled over a (h=1e5 steps)
        num = np.zeros(7); den = 0.0
        eps_a = {}
        for a in range(1, 7):
            arr = blocks[(a, H_MAIN)]
            e = eps_for(arr)
            eps_a[a] = e
            num += arr[:, 2:9].sum(0)
            den += arr[:, 1].sum()
        w["gapfreq_all_a"] = [round(float(x), 6) for x in num / den]
        # per-class elasticities a=1 (Table 5 measured) + pooled inverse-variance
        e1 = eps_a[1]
        w["eps_a1"] = [{"eps": round(float(e[0]), 4), "se": round(float(e[1]), 4)} for e in e1]
        # pooled over a: inverse-variance weights per (s)
        pooled = []
        for s in range(7):
            num_ = den_ = 0.0
            for a in range(1, 7):
                e, se = eps_a[a][s][0], eps_a[a][s][1]
                wt = 1.0 / se ** 2
                num_ += wt * e; den_ += wt
            pooled.append(round(float(num_ / den_), 4))
        w["eps_pooled_all_a"] = pooled
        # primes per class + total
        w["nprimes"] = {str(a): int(blocks[(a, H_MAIN)][:, 0].sum()) for a in range(1, 7)}
        stats["windows"][lab] = w
        print(lab, "pooled eps:", pooled)

    # ---- global elasticities: slope of log p_s vs log rho across heights ----
    # rho ~ prime density ~ 1/(phi(q) log X); use log rho = -log(log X) up to const
    lxs = np.array([np.log(np.log(float(W[lab][0]))) for lab in WIN])  # log log X
    glob = np.zeros((5, 7))
    for i, lab in enumerate(WIN):
        glob[i] = stats["windows"][lab]["gapfreq_all_a"]
    # slope of log p_s against -loglogX  (d log p / d log rho, rho ~ 1/logX)
    x = -lxs
    g = np.zeros(7)
    for s in range(7):
        y = np.log(glob[:, s])
        b = np.polyfit(x - x.mean(), y - y.mean(), 1)[0]
        g[s] = b
    stats["global_elasticities_gapfreq"] = [round(float(v), 4) for v in g]
    stats["note_global"] = "slope of log p_s vs log rho, rho ~ 1/log X (sign convention: rho increases as X decreases)"

    # ---- variance ratios of class-a prime counts (Table 2 analogue) ----
    var = {}
    for lab in WIN:
        _, _, H, _, blocks = W[lab]
        vr = {}
        for h in H:
            Ni = blocks[(1, h)][:, 0].astype(float)
            r, se, n = az.variance_ratio(Ni)
            vr[int(h)] = {"h": int(h), "ratio": round(r, 4), "se": round(se, 4), "n": int(n),
                          "mean": round(float(Ni.mean()), 2)}
        # all primes pooled over a at h=1e5
        tot = sum(blocks[(a, H_MAIN)][:, 0] for a in range(1, 7)).astype(float)
        r, se, n = az.variance_ratio(tot)
        vr["allprimes_h1e5"] = {"ratio": round(r, 4), "se": round(se, 4), "n": int(n)}
        var[lab] = vr
    stats["var_class_a1_primes"] = var

    # ---- S29/S23 predicted vs measured pooled (blind windows) ----
    pred = json.load(open("q7_eps_all_heights.json"))
    stats["predictions"] = {"S29": pred["windows"], "note": "see prediction_q7_eps_S2x.json + PREDICTION_DIGESTS.txt"}

    json.dump(stats, open("q7_stats.json", "w"), indent=1)
    print("written q7_stats.json")


if __name__ == "__main__":
    main()
