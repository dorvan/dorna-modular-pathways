"""October data diagnostic. The effective size index is descriptive. Hotelling calibration is not established for these data. Ivan Dorna, with AI assistance."""

import json, os, sys
import numpy as np
from scipy import stats

SCR = "mod3"
M5 = "mod5"
K = 5  # partitions per window


def model_from_N(N, A, boost, q0, lo, hi, m=3):
    """Same sieve-model evaluation as errors_v2.py (S29)."""
    u = np.linspace(np.log(lo), np.log(hi), m + 1)
    um = (u[:-1] + u[1:]) / 2
    wt = np.exp(um) / um
    k = np.arange(1, N.shape[0])
    out = 0
    for uu, w in zip(um, wt):
        rp = min(1.0, 2 * q0 / ((q0 - 1) * uu) * boost)
        ww = rp * (1 - rp) ** (k - 1)
        out = out + w * (ww[:, None] * N[1:]).sum(0) / A / ww.sum()
    return out / wt.sum()


def load_mod3():
    """Returns {window: (cnt[m,q], los, his)}."""
    ranges = {"1e6-1e7": ["seg_1e6.json"], "1e7-1e8": ["seg_1e7.json"],
              "1e8-1e9": ["seg_1e8b.json"], "1e9-1e10": ["seg_1e9.json"],
              "1e11 (+1e10)": ["seg_1e11.json", "seg_1e11b.json"],
              "1e12 (+1e10)": ["seg_1e12.json", "seg_1e12b.json"],
              "1e13 (+1e10)": ["seg_1e13.json"], "1e14 (+5e9)": ["seg_1e14.json"],
              "1e15 (+1e9)": ["seg_1e15.json"]}
    out = {}
    for name, files in ranges.items():
        rows = [r for fn in files for r in json.load(open(os.path.join(SCR, fn)))]
        cnt = np.array([np.array(r["steps1"]) + np.array(r["steps2"]) for r in rows], float)
        los = [r["lo"] for r in rows]; his = [r["hi"] for r in rows]
        out[name] = (cnt, los, his)
    return out


def load_mod5():
    FILES = {"1e8-1e9": "w1e8", "1e9-1e10": "w1e9", "1e11 (+1e10)": "w1e11",
             "1e12 (+1e10)": "w1e12", "1e13 (+1e10)": "w1e13",
             "1e14 (+5e9)": "w1e14", "1e15 (+1e9)": "w1e15", "1e16 (+1e10)": "w1e16"}
    out = {}
    for name, tag in FILES.items():
        rows = [l.split() for l in open(os.path.join(M5, f"data/{tag}.txt")) if l.strip()]
        cnt = []; los = []; his = []
        for r in rows:
            v = [int(x) for x in r if x != "|"]
            cnt.append(np.array(v[3:23]).reshape(4, 5).sum(0)); los.append(v[0]); his.append(v[1])
        out[name] = (np.array(cnt, float), los, his)
    return out


def partitioned_cov(D, n, K=K):
    """D: [m,q] per-chunk deviation vectors (already centred per mode).
    n: [m] chunk totals (weights). Returns per-partition covs, full cov,
    m_eff, m."""
    m, q = D.shape
    bounds = np.linspace(0, m, K + 1).astype(int)
    covs = []
    for p in range(K):
        sl = slice(bounds[p], bounds[p + 1])
        w = n[sl] / n[sl].sum()
        dbar = (w[:, None] * D[sl]).sum(0)
        d = D[sl] - dbar
        covs.append((w[:, None, None] * d[:, :, None] * d[:, None, :]).sum(0))
    w = n / n.sum()
    dbar = (w[:, None] * D).sum(0)
    d = D - dbar
    cov_full = (w[:, None, None] * d[:, :, None] * d[:, None, :]).sum(0)
    m_eff = 1.0 / (w ** 2).sum()
    return np.array(covs), cov_full, m_eff, m


def corr_bound(covs):
    K, q, _ = covs.shape
    out = {}
    for i in range(q):
        for j in range(i + 1, q):
            rs = []
            for p in range(K):
                c = covs[p]
                if c[i, i] > 0 and c[j, j] > 0:
                    rs.append(c[i, j] / np.sqrt(c[i, i] * c[j, j]))
            if rs:
                out[(i, j)] = dict(mean=float(np.mean(rs)), std=float(np.std(rs, ddof=1)),
                                   maxabs=float(np.abs(rs).max()), minv=float(np.min(rs)),
                                   maxv=float(np.max(rs)))
    return out


def participation_ratio(cov):
    """(sum lambda)^2 / sum lambda^2, eigenvalue concentration index.
    DIFFERENT quantity from nu_eff; reported for completeness only."""
    ev = np.linalg.eigvalsh(np.asarray(cov, float))
    ev = ev[ev > 0]
    if ev.size == 0:
        return 0.0
    return float(ev.sum() ** 2 / (ev ** 2).sum())


def report_window(name, cnt, los, his, q, models):
    n = cnt.sum(1)
    f = cnt / n[:, None]
    w = n / n.sum()
    m = cnt.shape[0]
    d = q - 1
    m_eff = 1.0 / (w ** 2).sum()
    nu_nom = d
    # HEURISTIC index (declared, not exact Hotelling):
    nu_eff = nu_nom * max(m_eff - d - 1.0, 1.0) / max(m_eff - 1.0, 1.0)
    print(f"\n--- {name}  (q={q}, m={m}, m_eff={m_eff:.1f}, dof nom={nu_nom}, "
          f"nu_eff~{nu_eff:.2f} [heuristic]) ---")
    out = {"name": name, "q": q, "m": m, "m_eff": float(m_eff),
           "nu_nom": nu_nom, "nu_eff_heuristic": float(nu_eff), "modes": {}}
    for mode in ("freq", "resid"):
        if mode == "freq":
            D = f.copy()
        else:
            # residuals vs Sinf (model incl. tail shift), primary model
            M = models["Sinf"]
            D = f - M
        covs, cov_full, _, _ = partitioned_cov(D, n, K)
        rb = corr_bound(covs)
        # full-window correlations on the full q x q matrix
        # (weighted centering makes rows sum ~0; per-pair corr still valid
        # , matches cov.py convention of the independent reanalysis)
        C = cov_full
        se_d = np.sqrt(np.maximum(np.diag(C), 0))
        rel = []
        for i in range(q):
            for j in range(q):
                if i != j and se_d[i] > 0 and se_d[j] > 0:
                    rel.append(abs(C[i, j]) / (se_d[i] * se_d[j]))
        rel_max = max(rel) if rel else 0.0
        # covariance bound vs mean diagonal (raw covariance units)
        diag_mean = float(np.mean(np.diag(cov_full)))
        cov_vals = []
        for i in range(q):
            for j in range(q):
                if i != j:
                    cov_vals += list(covs[:, i, j])
        cov_maxabs = float(np.abs(cov_vals).max()) if cov_vals else 0.0
        pr = participation_ratio(cov_full)
        print(f"    [{mode}] |corr_ij| max (submatrix): {rel_max:.3f} | "
              f"cross-cov max|.|={cov_maxabs:.3e} vs mean diag={diag_mean:.3e} "
              f"ratio={cov_maxabs/diag_mean if diag_mean else 0:.3f} | PR={pr:.2f}")
        worst = max((v["maxabs"] for v in rb.values()), default=0.0)
        print(f"    [{mode}] partition corr bounds: worst max|.|={worst:.3f}")
        out["modes"][mode] = {
            "rel_corr_max": rel_max,
            "cov_bound_maxabs": cov_maxabs,
            "cov_bound_ratio": cov_maxabs / diag_mean if diag_mean else 0.0,
            "participation_ratio": pr,
            "worst_partition_corr_maxabs": worst,
            "corr_bounds": {f"{i},{j}": v for (i, j), v in rb.items()},
        }
    return out


def main():
    print("=" * 78)
    print("errors_v3_covbound v2, dual-mode bounds (freq raw / resid drift-removed)")
    print("=" * 78)
    results = []
    # modulus 3
    print("\n########## modulus 3 ##########")
    NZ = json.load(open(os.path.join(SCR, "N_z29.json")))
    N3, A3, b3 = np.array(NZ["N"]), NZ["A"], NZ["boost"]
    S3 = json.load(open(os.path.join(SCR, "sinf.json")))["ranges"]
    for name, (cnt, los, his) in load_mod3().items():
        M29 = np.array([model_from_N(N3, A3, b3, 3, lo, hi) for lo, hi in zip(los, his)])
        models = {"S29": M29, "Sinf": M29 + np.array(S3[name]["shift"])}
        results.append(report_window(name, cnt, los, his, 3, models))
    # modulus 5
    print("\n########## modulus 5 ##########")
    d29 = json.load(open(os.path.join(M5, "N/N_q5_z29_a1.json")))
    N5, A5, b5 = np.array(d29["N"]), d29["A"], d29["boost"]
    S5 = json.load(open(os.path.join(M5, "sinf_mod5.json")))
    p16 = json.load(open(os.path.join(M5, "prediction_1e16.json")))
    for name, (cnt, los, his) in load_mod5().items():
        M29 = np.array([model_from_N(N5, A5, b5, 5, lo, hi) for lo, hi in zip(los, his)])
        tail = np.array(S5[name]["tail"]) if name in S5 else np.array(p16["Sinf"]) - np.array(p16["S29"])
        models = {"S29": M29, "Sinf": M29 + tail}
        results.append(report_window(name, cnt, los, his, 5, models))
    out = "results/errors_v3_covbound.json"
    json.dump({"version": 2, "modes": ["freq", "resid"],
               "note": "freq=raw frequencies per partition; resid=f-M_i drift-removed (errors_v2 convention). Descriptive partition statistics, not inferential bounds.",
               "results": results}, open(out, "w"), indent=1)
    print(f"\nsaved {out}")


if __name__ == "__main__":
    main()
