#!/usr/bin/env python3
"""Per-L-function elasticities (paper 24287629 sec 5.3, Table 6).

For each (q, character chi): character-transform the class residuals and
the class totals over residue classes a,
    R~_s(w) = sum_a chi(a) R_s^{(a)}(w),   T~(w) = sum_a chi(a) T_ba(w),
regress over all lines 10<=om<3000 -> eps_hat_s^chi, with multinomial SE
propagated per residue class (independent across a; |chi(a)|=1).

Omega-space numerator: num = sum_{k in B} Re[ X_Rc[k] conj(X_Tc[k]) ].
U-space equivalent (Parseval, complex case): with
    J_n = sum_{k in B} conj(X_Tc[k]) e^{-2pi i k n/N}
        = fft( S )_n ,  S[:nfreq]=conj(Tc)*bandmask,
num = sum_n w_n Re[ Rc_n * J_n ]
    = sum_a sum_n w_n r^a_s[n] * Re[ chi(a) J_n ]
so each residue class contributes a REAL matched filter with kernel
K^a_n = Re[ chi(a) J_n ].  den = sum_{k in B} |X_Tc[k]|^2.

Usage: charest.py runA | runB0,runB1,runB2,runB3
Writes charest_<run>.json
"""
import numpy as np, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spectral import (merge, taper, spectrum, QS, NCLS, NUNIT, DU)
from estimator import class_data
from charcheck import members_for
from datapath import inp

PAD = 4
ALLB = (10.0, 3000.0)

def run_group(tags):
    d = merge(tags)
    taper_kind = 'hann' if tags[0] == 'runA' else 'bh'
    runkey = 'A' if tags[0] == 'runA' else 'B'
    nb = d['nb']; N = nb * PAD; nfreq = N // 2 + 1
    u = d['u1'] + (np.arange(nb) + 0.5) * DU
    w = taper(nb, taper_kind)
    om, _ = spectrum(np.ones(nb), w, PAD)
    mB = (om >= ALLB[0]) & (om < ALLB[1])
    _, Tm = spectrum(np.exp(0.5 * u), w, PAD)
    out = {}
    checks = []
    for qi, q in enumerate(QS):
        phi = q - 1
        nc = NCLS[q]
        cds = [class_data(d, qi, a, taper_kind) for a in range(NUNIT[q])]
        Tabs = []
        for cd in cds:
            _, Ta_raw = spectrum(cd['Wu'], cd['w'], PAD)
            Tabs.append(Ta_raw - Tm * DU / phi)
        # measured mean class share per s (average over a)
        pbar_s = np.zeros(nc)
        for s in range(nc):
            vals = []
            for cd in cds:
                tot = cd['S'].sum()
                vals.append(cd['S'][s].sum() / tot if tot > 0 else 0.0)
            pbar_s[s] = float(np.mean(vals))
        mem = members_for(q)
        for name, cv, _pos in mem:
            Tc = np.zeros(nfreq, complex)
            for a in range(NUNIT[q]):
                Tc += cv[a + 1] * Tabs[a]
            ssum = sum(cv.values())
            if abs(ssum) > 1e-9:
                Tc = Tc - Tm * (DU / phi) * ssum
            den = float((np.abs(Tc[mB]) ** 2).sum())
            if den <= 0:
                continue
            # J_n = sum_{k in B} conj(Tc_k) e^{-2pi i k n/N}
            S = np.zeros(N, complex)
            S[:nfreq] = np.conj(Tc) * mB
            J = np.fft.fft(S)[:nb]
            rows = []
            for s in range(nc):
                num = 0.0; var = 0.0
                num_chk = 0.0
                for a, cd in enumerate(cds):
                    K = np.real(cv[a + 1] * J)
                    num += float(np.sum(cd['w'] * cd['R'][s] * K))
                    ps = cd['PH'][s]
                    var += float(np.sum(cd['w'] ** 2 * ps * (1 - ps)
                                        * cd['noise'] * K ** 2))
                # omega-space cross-check for this (chi,s): build Rc spectrum
                Rc = np.zeros(nb, complex)
                for a, cd in enumerate(cds):
                    Rc += cv[a + 1] * cd['R'][s]
                Xr = np.fft.fft(cd['w'] * Rc, N)[:nfreq]
                num_chk = float(np.real(Xr[mB] * np.conj(Tc[mB])).sum())
                b = num / den
                eps = b / pbar_s[s] if pbar_s[s] > 0 else 0.0
                se = np.sqrt(max(var, 0.0)) / den / (pbar_s[s] if pbar_s[s] > 0 else 1.0)
                rows.append(dict(s=s, eps=float(eps), se=float(se),
                                 num=float(num), num_chk=float(num_chk),
                                 den=den, pbar=float(pbar_s[s])))
                if s == 0:
                    checks.append((f'q{q}_{name}', num, num_chk,
                                   abs(num - num_chk) / max(1e-30, abs(num_chk))))
            out[f'q{q}_{name}'] = rows
    return dict(run=runkey, tags='+'.join(tags), taper=taper_kind,
                out=out, num_checks=checks)

def main():
    for spec in sys.argv[1:]:
        res = run_group(spec.split(','))
        fn = f"charest_{res['run']}.json"
        json.dump(res, open(fn, 'w'), indent=1)
        print(f"wrote {fn}")
        worst = max(res['num_checks'], key=lambda t: t[3]) if res['num_checks'] else None
        print('  worst num check (u vs omega):', worst)
        S29 = json.load(open(inp('s29_params.json')))
        for key, rows in res['out'].items():
            q = int(key.split('_')[0][1:])
            s29 = S29['q'][str(q)]['runs'][res['run']]['eps_s29']
            line = ' '.join(f"{r['eps']:+.3f}({r['se']:.3f})" for r in rows)
            print(f"  {key}: {line}")
            print(f"    S29: {' '.join(f'{v:+.3f}' for v in s29)}")

if __name__ == '__main__':
    main()
