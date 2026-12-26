#!/usr/bin/env python3
"""Estimator refinement per paper 24287629 section 3.3/4.

Per (q,a,s,B): eq.(7) band regression eps_hat_s(a,B) = b_s/p_bar_s with
EXACT multinomial standard errors propagated per bin through taper and
band-limited matched filter (h_B = irfft(bandmask * T_ba)).

Pooling over residue classes a with inverse-variance weights ->
15 (q,s) elasticities per band -> chi2 vs S29 / Cramer-in-class.

Usage: estimator.py TAGSPEC [TAGSPEC...]
  TAGSPEC = 'runA' or 'runB0,runB1,runB2,runB3'  (run key A or B inferred)
Writes estimator_<tag>.json
"""
import numpy as np, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spectral import (load, merge, class_series, taper, spectrum, BANDS,
                      PRIMARY, QS, NCLS, NUNIT, WBASE, ABASE, DU)
from datapath import inp

S29 = json.load(open(inp('s29_params.json')))
PAD = 4

def band_mask(om, lo, hi, nfreq):
    m = np.zeros(nfreq, dtype=bool)
    m[(om >= lo) & (om < hi)] = True
    return m

def class_data(d, qi, a, taper_kind):
    """Build per-(q,a) series: S(nc,nb), residuals R, fitted shares PH,
    taper w, u grid, noise row."""
    q = QS[qi]; nc = NCLS[q]
    S, Wu = class_series(d, qi, a)
    nb = len(Wu)
    u = d['u1'] + (np.arange(nb) + 0.5) * DU
    blk = ((u - u.min()) // 0.1).astype(int)
    xinv = 1.0 / u
    R = np.empty_like(S); PH = np.empty_like(S)
    for b in np.unique(blk):
        m = blk == b
        for s in range(nc):
            ps = S[s, m] / np.maximum(Wu[m], 1e-300)
            coef = np.polyfit(xinv[m], ps, 3)
            ph = np.clip(np.polyval(coef, xinv[m]), 0.0, 1.0)
            PH[s, m] = ph
            R[s, m] = S[s, m] - ph * Wu[m]
    w = taper(nb, taper_kind)
    noise = d['NOISE'][ABASE[q] + a].astype(np.float64)
    return dict(u=u, w=w, S=S, R=R, PH=PH, Wu=Wu, nb=nb, noise=noise)

def run_group(tags):
    """Full estimator pass for one merged run group."""
    d = merge(tags)
    taper_kind = 'hann' if tags[0] == 'runA' else 'bh'
    runkey = 'A' if tags[0] == 'runA' else 'B'
    nb = d['nb']
    N = nb * PAD
    nfreq = N // 2 + 1
    cells = {}   # (q,a,s,Bidx) -> dict
    for qi, q in enumerate(QS):
        nc = NCLS[q]
        for a in range(NUNIT[q]):
            cd = class_data(d, qi, a, taper_kind)
            om, Ta_raw = spectrum(cd['Wu'], cd['w'], PAD)
            _, Tm = spectrum(np.exp(0.5 * cd['u']), cd['w'], PAD)
            Ta = Ta_raw - Tm * DU / (q - 1)
            Ts = [spectrum(cd['R'][s], cd['w'], PAD)[1] for s in range(nc)]
            pbar = cd['S'].sum(1) / max(cd['S'].sum(), 1e-300)
            # band tables (8 bands + index 8 = all lines 10<=om<3000)
            Ta2 = np.abs(Ta) ** 2
            for bi, (lo, hi) in enumerate(BANDS + [(10.0, 3000.0)]):
                mB = band_mask(om, lo, hi, nfreq)
                if mB.sum() < 10:
                    continue
                den = Ta2[mB].sum()
                if den <= 0:
                    continue
                # band-limited matched filter h_B (u-space, real)
                G = np.zeros(nfreq, dtype=complex)
                G[mB] = Ta[mB]
                hB = np.fft.irfft(G, N)[:nb].real
                for s in range(nc):
                    num_w = np.real(Ts[s][mB] * np.conj(Ta[mB])).sum()
                    # u-space equivalent: num_w = (N/2) * sum_m w r_s h_B
                    # (one-sided rfft band -> factor 1/2 vs full-DFT Parseval)
                    num_u = 0.5 * N * np.sum(cd['w'] * cd['R'][s] * hB)
                    var_u = 0.25 * (N ** 2) * np.sum(
                        cd['w'] ** 2 * cd['PH'][s] * (1 - cd['PH'][s])
                        * cd['noise'] * hB ** 2)
                    b = num_w / den
                    eps = b / pbar[s]
                    var_eps = var_u / (den ** 2) / (pbar[s] ** 2)
                    cells[(q, a, s, bi)] = dict(
                        eps=float(eps), se=float(np.sqrt(max(var_eps, 0))),
                        b=float(b), num_w=float(num_w), num_u=float(num_u),
                        var_num=float(var_u), den=float(den),
                        pbar=float(pbar[s]))
    return dict(run=runkey, tags='+'.join(tags), taper=taper_kind,
                nb=nb, u_range=[float(d['u1']), float(d['u2'])],
                cells=cells)

def pool_and_chi2(res):
    """Inverse-variance pooling over a; chi2 vs S29/Cramer."""
    runkey = res['run']
    cells = res['cells']
    qs = sorted(set(k[0] for k in cells))
    out = {'pooled': {}, 'chi2': {}, 'per_a_chi2': {}, 'all_lines': {}}
    # pooled (q,s,B)  -- bi in 0..8 (8 = all-lines 10..3000)
    for q in qs:
        ncls = NCLS[q]
        for s in range(ncls):
            for bi in range(len(BANDS) + 1):
                vals = []
                for a in range(NUNIT[q]):
                    c = cells.get((q, a, s, bi))
                    if c and c['se'] > 0:
                        vals.append((c['eps'], c['se']))
                if not vals:
                    continue
                w = np.array([1.0 / v[1] ** 2 for v in vals])
                e = np.array([v[0] for v in vals])
                eps_p = float((w * e).sum() / w.sum())
                se_p = float(1.0 / np.sqrt(w.sum()))
                out['pooled'][f'q{q}_s{s}_B{bi}'] = dict(
                    eps=eps_p, se=se_p, n_a=len(vals))
    # chi2 vs S29 and Cramer over all 8 bands (120 cells) and primary (60)
    for model in ('eps_s29', 'eps_cramer'):
        tot = {'all': [0.0, 0], 'primary': [0.0, 0]}
        for q in qs:
            s29v = S29['q'][str(q)]['runs'][runkey][model]
            ncls = NCLS[q]
            for s in range(ncls):
                for bi, (lo, hi) in enumerate(BANDS):
                    p = out['pooled'].get(f'q{q}_s{s}_B{bi}')
                    if not p:
                        continue
                    chi = (p['eps'] - s29v[s]) ** 2 / p['se'] ** 2
                    tot['all'][0] += chi; tot['all'][1] += 1
                    if hi <= PRIMARY[1]:
                        tot['primary'][0] += chi; tot['primary'][1] += 1
        out['chi2'][model] = {k: {'chi2': v[0], 'dof': v[1]}
                              for k, v in tot.items()}
    # per-(q,a) chi2 vs S29 (paper: 41/48, 161/160, 285/336 on run A)
    for q in qs:
        s29v = S29['q'][str(q)]['runs'][runkey]['eps_s29']
        ncls = NCLS[q]
        chi = 0.0; dof = 0
        for a in range(NUNIT[q]):
            for s in range(ncls):
                for bi in range(len(BANDS)):
                    c = cells.get((q, a, s, bi))
                    if c and c['se'] > 0:
                        chi += (c['eps'] - s29v[s]) ** 2 / c['se'] ** 2
                        dof += 1
        out['per_a_chi2'][f'q{q}'] = {'chi2': chi, 'dof': dof}
    # all-lines (10<=om<3000, band index 8) pooled elasticities vs S29:
    # paper reports chi2 = 7.6 (A) / 10.6 (B) on 15 dof
    chi = 0.0; dof = 0; vals = {}
    for q in qs:
        s29v = S29['q'][str(q)]['runs'][runkey]['eps_s29']
        for s in range(NCLS[q]):
            p = out['pooled'].get(f'q{q}_s{s}_B8')
            if not p:
                continue
            vals[f'q{q}_s{s}'] = p
            chi += (p['eps'] - s29v[s]) ** 2 / p['se'] ** 2
            dof += 1
    out['all_lines'] = {'pooled': vals,
                        'chi2_s29': {'chi2': chi, 'dof': dof}}
    return out

def main():
    for spec in sys.argv[1:]:
        tags = spec.split(',')
        res = run_group(tags)
        # verify u-space == omega-space numerator on worst cell
        chk = None
        worst = 0.0
        for k, c in res['cells'].items():
            rel = abs(c['num_w'] - c['num_u']) / max(1e-30, abs(c['num_w']))
            if rel > worst:
                worst = rel; chk = (k, c['num_w'], c['num_u'], rel)
        res['num_check_max_rel'] = chk
        pooled = pool_and_chi2(res)
        res['pooled'] = pooled['pooled']
        res['chi2'] = pooled['chi2']
        res['per_a_chi2'] = pooled['per_a_chi2']
        res['all_lines'] = pooled['all_lines']
        out = f"estimator_{res['run']}.json"
        ser = dict(res)
        ser['cells'] = {f'q{k[0]}_a{k[1]+1}_s{k[2]}_B{k[3]}': v
                        for k, v in res['cells'].items()}
        json.dump(ser, open(out, 'w'))
        print(f"wrote {out}: cells={len(res['cells'])} "
              f"chi2_S29_all={res['chi2']['eps_s29']['all']} "
              f"primary={res['chi2']['eps_s29']['primary']} "
              f"cramer={res['chi2']['eps_cramer']['all']} "
              f"per_a={res['per_a_chi2']} numchk={chk}", flush=True)

if __name__ == '__main__':
    main()
