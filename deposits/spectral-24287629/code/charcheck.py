#!/usr/bin/env python3
"""Explicit-formula check (paper 24287629 sec 5.1, Table 3) and character
separation (sec 5.1/P3, Table 4) for the spectral companion deposit.

Part A: for each residue class (q,a) synthesize T_ba^syn(w) = sum over all
Dirichlet chars chi mod q of (-chi(a)/phi(q)) * sum_{gamma in Z(L chi),
gamma>0} wtilde(w-gamma), pushed through the same taper+FFT as the data;
compare on 14<w<280 -> relative rms residual vs line height.

Part B: character transform T_chi(w) = sum_a chi(a) T_ba(w) per (q,chi);
peaks of |T_chi| above 0.35 of a line, matched within 0.5 of a zero of
L(s,chi) in 14<gamma<280 -> matched/spurious counts (Table 4).

Zero sources: zeros_T300.json (Table-1 set, |gamma|<=300). Complex chars
are stored two-sided: member chi uses gamma>0, conjugate member chibar
uses -gamma for gamma<0 (zeros of L(s,chibar) = conjugates of zeros of
L(s,chi)).

Usage: charcheck.py runA            (single group)
       charcheck.py runB0,runB1,runB2,runB3
"""
import numpy as np, json, sys, cmath, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spectral as sp
from datapath import inp

ZEROS = json.load(open(inp('zeros_T300.json')))['functions']
PHI = {3: 2, 5: 4, 7: 6}
# file key -> (q, j) ; complex files yield TWO members (chi, chibar)
CHAR_FILES = {'q3': [('chi_q3_j3', False)],
              'q5': [('chi_q5_j1', True), ('chi_q5_j2', False)],
              'q7': [('chi_q7_j1', True), ('chi_q7_j2', True), ('chi_q7_j3', False)]}

def parse_c(s):
    s = s.strip()
    if s.startswith('('):
        s = s[1:-1]
    return complex(s.replace(' ', '')) if 'j' in s else complex(s)

def chi_vals(key):
    """returns dict a->chi(a) for a=1..q-1 from stored chi_values."""
    f = ZEROS[key]
    q = f['q']
    out = {}
    for a in range(1, q):
        out[a] = parse_c(f['chi_values'][str(a)])
    return out

def zero_sets(key):
    """returns (pos_gammas, neg_gammas) numpy arrays."""
    f = ZEROS[key]
    g = np.array([z['gamma'] for z in f['zeros']])
    return g[g > 0], g[g < 0]

def members_for(q):
    """all Dirichlet chars mod q as (name, chi(a) dict, pos_zero_list).
    Includes principal (zeta zeros)."""
    mem = [('principal', {a: 1.0 + 0j for a in range(1, q)},
            np.array([z['gamma'] for z in ZEROS['zeta']['zeros']]))]
    for key, is_cplx in CHAR_FILES[f'q{q}']:
        cv = chi_vals(key)
        pos, neg = zero_sets(key)
        mem.append((key, cv, pos))
        if is_cplx:
            # conjugate member: chi_bar(a) = conj(chi(a)); pos zeros = -neg
            mem.append((key + '_bar', {a: cv[a].conjugate() for a in cv},
                        -neg))
    return mem

def Gsums(u, pos, neg):
    """G_pos[n]=sum_{g>0} e^{i g u_n}; G_negc[n]=sum_{g<0} e^{-i g u_n}
    (= conj of sum e^{i g u}). Returns complex arrays."""
    n = len(u)
    Gp = np.zeros(n, complex); Gn = np.zeros(n, complex)
    if len(pos):
        # chunk to bound memory: pos x nb complex
        for i in range(0, len(pos), 64):
            g = pos[i:i+64]
            Gp += np.exp(1j * np.outer(u, g)).sum(1)
    if len(neg):
        for i in range(0, len(neg), 64):
            g = neg[i:i+64]
            Gn += np.exp(-1j * np.outer(u, g)).sum(1)
    return Gp, Gn

def main():
    tags = sys.argv[1].split(',')
    d = sp.merge(tags)
    tag = '+'.join(tags)
    nb, u1, u2 = d['nb'], d['u1'], d['u2']
    u = u1 + (np.arange(nb) + 0.5) * sp.DU
    taper_kind = 'hann' if 'runA' in tags[0] else 'bh'
    w = sp.taper(nb, taper_kind)
    PAD = 4
    N = nb * PAD
    om = 2 * np.pi * np.fft.rfftfreq(N, d=sp.DU)
    band = (om >= 14) & (om < 280)
    ehalf_spec = None  # lazy
    resA, resB = {}, {}
    for qi, q in enumerate(sp.QS):
        phi = PHI[q]
        mem = members_for(q)
        # exponential sums per member (pos zeros; real chars have neg=0)
        Gmem = []
        for name, cv, pos in mem:
            # for conjugate member pos already = -neg of file (all >0)
            Gp, _ = Gsums(u, pos, np.array([]))
            Gmem.append((name, cv, Gp))
        # data spectra per a + char-transform spectra
        Tdat, Tchi = {}, {}
        Wtot_a = [d['Wtot'][sp.ABASE[q] + a] for a in range(sp.NUNIT[q])]
        if ehalf_spec is None:
            ehalf_spec = np.fft.rfft(w * np.exp(0.5 * u), N)
        for a in range(sp.NUNIT[q]):
            aa = a + 1  # residue class label 1..q-1
            Ta = np.fft.rfft(w * Wtot_a[a], N) - ehalf_spec * sp.DU / (q - 1)
            Tdat[aa] = Ta
        # ---- Part A: synthesis per class ----
        for a in range(1, q):
            xs = np.zeros(nb, complex)
            for name, cv, Gp in Gmem:
                # synthesis amplitude per bin = coeff * DU * e^{i gamma u}
                # (DU converts the per-bin sum to the integral units of T_ba;
                #  verified: rel rms vs data drops to ~1e-3..1e-2)
                # coefficient is chibar(a) (conjugate), verified empirically:
                # classes with complex chi values fail at 241% with chi(a)
                # and drop to ~0.4% with conj(chi(a)).
                xs += (-cv[a].conjugate() / phi) * Gp * sp.DU
            # complex series -> full fft, keep positive-frequency half
            # (same omega grid as rfft: k/(N*du)*2pi, k=0..N/2)
            Tsyn = np.fft.fft(w * xs, N)[:N // 2 + 1]
            resid = Tdat[a][band] - Tsyn[band]
            # line height = |coeff|*wtilde(0); wtilde(0)=sum(w)*DU (integral
            # units); all coeffs have magnitude 1/phi
            H = w.sum() * sp.DU / phi
            rel = np.sqrt(np.mean(np.abs(resid) ** 2)) / H * 100
            resA.setdefault(q, []).append(rel)
        # ---- Part B: char transforms ----
        memmap = {m[0]: m for m in mem}
        for name, cv, Gp in Gmem:
            Wc = np.zeros(nb, complex)
            for a in range(sp.NUNIT[q]):
                Wc += cv[a + 1] * Wtot_a[a]
            Tc = np.fft.fft(w * Wc, N)[:N // 2 + 1]
            ssum = sum(cv.values())
            if abs(ssum) > 1e-9:
                Tc = Tc - ehalf_spec * (sp.DU / (q - 1)) * ssum
            Tchi[name] = Tc
        resB[q] = Tchi
    # report Part A
    print('=== Part A: explicit-formula rms residual (% of line height), 14<w<280 ===')
    for q in sp.QS:
        print(f'q={q}: ' + ' '.join(f'{v:.2f}' for v in resA[q]))
    # report Part B: peaks vs zeros
    print('=== Part B: character separation ===')
    out = {}
    for q in sp.QS:
        memmap = {m[0]: m for m in members_for(q)}
        for name, Tc in resB[q].items():
            zpos = memmap[name][2]
            zband = zpos[(zpos > 14) & (zpos < 280)]
            H = w.sum() * sp.DU  # unit-coeff line height = wtilde(0)
            mag = np.abs(Tc) / H
            mb = band & (mag > 0.35)
            idx = np.where(mb)[0]
            # local maxima only (guard array bounds)
            peaks = [i for i in idx
                     if 0 < i < len(mag) - 1
                     and mag[i] >= mag[i - 1] and mag[i] >= mag[i + 1]]
            ppos = om[peaks]
            matched = sum(1 for p in ppos if np.min(np.abs(zband - p)) <= 0.5)
            spur = sum(1 for p in ppos if np.min(np.abs(zband - p)) > 1.0)
            # paper Table 4 counts ZEROS covered by a peak within 0.5
            # ("119/126 cases for zeta"): merged peaks covering two close
            # zeros still count both zeros.
            zcov = sum(1 for z in zband if np.min(np.abs(ppos - z)) <= 0.5)
            out[f'q{q}_{name}'] = {'zeros': int(len(zband)), 'peaks': int(len(ppos)),
                                   'matched': int(matched), 'spurious': int(spur),
                                   'zeros_covered': int(zcov)}
            print(f'q={q} {name}: zeros={len(zband)} peaks={len(ppos)} '
                  f'zeros_covered={zcov} matched={matched} spurious={spur}')
    json.dump({'run': tag, 'partA_rms_pct': {str(k): v for k, v in resA.items()},
               'partB': out}, open(f'charcheck_{tag}.json', 'w'), indent=1)
    print(f'wrote charcheck_{tag}.json')

if __name__ == '__main__':
    main()
