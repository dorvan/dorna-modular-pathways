#!/usr/bin/env python3
"""Regenerate the two figures of paper 24287629 for the deposit.

Figure 1 (run A, q=3): |T_b1(w)|, |T_b1+T_b2|/2, |T_b1-T_b2|/2 in units of
one line, w in [10,300], vertical lines at Table-1 zeros of zeta (blue)
and L(s,chi_3) (red dashed). Normalization H = sum(w)*DU/phi(q) makes
every isolated line height 1.00 (coefficients -conj(chi(a))/phi).

Figure 2: pooled elasticities eps_hat_s(B) over residue classes (from
estimator_{A,B}.json) in the 8 bands, per (q,s); black = frozen S29,
red = Cramer-in-class (both frequency-independent).

Usage: figures.py   (writes fig1_q3_runA.png, fig2_elasticities.png)
"""
import numpy as np, json, os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spectral import merge, class_series, taper, spectrum, BANDS, QS, NCLS, \
    NUNIT, ABASE, DU, PRIMARY
from datapath import inp

PHI = {3: 2, 5: 4, 7: 6}
ZEROS = json.load(open(inp('zeros_T300.json')))['functions']
S29 = json.load(open(inp('s29_params.json')))

WLO, WHI = 10.0, 300.0

def zeros_pos(key):
    g = np.array([z['gamma'] for z in ZEROS[key]['zeros']])
    return np.sort(g[(g > WLO) & (g <= WHI)])

def fig1():
    d = merge(['runA'])
    qi, q = 0, 3
    nb, u1 = d['nb'], d['u1']
    u = u1 + (np.arange(nb) + 0.5) * DU
    w = taper(nb, 'hann')
    _, Tm = spectrum(np.exp(0.5 * u), w)
    TmA = Tm * DU / (q - 1)
    Ta = []
    for a in range(NUNIT[q]):
        _, Wt = class_series(d, qi, a)
        _, Tr = spectrum(Wt, w)
        Ta.append(Tr - TmA)
    om = spectrum(np.ones(nb), w)[0]
    m = (om >= WLO) & (om <= WHI)
    H = w.sum() * DU / PHI[q]
    zeta = zeros_pos('zeta')
    chi3 = zeros_pos('chi_q3_j3')

    fig, ax = plt.subplots(3, 1, figsize=(11, 8), sharex=True)
    panels = [
        (np.abs(Ta[0]) / H, 'a', '|T$_{b1}$(ω)|'),
        (np.abs(Ta[0] + Ta[1]) / 2 / H, 'b', '|T$_{b1}$+T$_{b2}$|/2'),
        (np.abs(Ta[0] - Ta[1]) / 2 / H, 'c', '|T$_{b1}$−T$_{b2}$|/2'),
    ]
    for axx, (y, _, ttl) in zip(ax, panels):
        axx.plot(om[m], y[m], lw=0.5, color='0.15')
        for z in zeta:
            axx.axvline(z, color='tab:blue', lw=0.6, alpha=0.7)
        for z in chi3:
            axx.axvline(z, color='tab:red', lw=0.6, ls='--', alpha=0.7)
        axx.set_ylabel(ttl, fontsize=9)
        axx.set_ylim(0, max(1.6, np.percentile(y[m], 99.9)))
    ax[0].set_title('Run A, q = 3: primes in gap classes mod 3, '
                    'units of one line', fontsize=10)
    ax[2].set_xlabel('ω')
    ax[2].set_xlim(WLO, WHI)
    fig.tight_layout()
    fig.savefig('fig1_q3_runA.png', dpi=170)
    plt.close(fig)
    print('wrote fig1_q3_runA.png')

def fig2():
    estA = json.load(open(inp('estimator_A.json')))
    estB = json.load(open(inp('estimator_B.json')))
    cmap = plt.get_cmap('viridis', len(BANDS))
    keys = []
    for q in QS:
        for s in range(NCLS[q]):
            keys.append((q, s))
    fig, axs = plt.subplots(2, 1, figsize=(13, 8), sharex=True)
    for ax, est, runkey, ttl in [(axs[0], estA, 'A', 'run A'),
                                 (axs[1], estB, 'B', 'run B')]:
        for xi, (q, s) in enumerate(keys):
            for bi, (lo, hi) in enumerate(BANDS):
                p = est['pooled'].get(f'q{q}_s{s}_B{bi}')
                if not p:
                    continue
                ax.errorbar(xi + (bi - 3.5) * 0.09, p['eps'], yerr=p['se'],
                            fmt='o', ms=3.5, color=cmap(bi),
                            ecolor=cmap(bi), elinewidth=0.7,
                            capsize=1.5, zorder=3)
            # S29 / Cramer reference (frequency independent) at group center
            s29 = S29['q'][str(q)]['runs'][runkey]['eps_s29'][s]
            cramer = S29['q'][str(q)]['runs'][runkey]['eps_cramer'][s]
            ax.plot(xi - 0.22, s29, 'x', color='black', ms=7, mew=1.6,
                    zorder=4)
            ax.plot(xi + 0.22, cramer, '+', color='red', ms=8, mew=1.8,
                    zorder=4)
        ax.set_ylabel('ε̂$_s$(B)', fontsize=10)
        ax.set_title(f'run {ttl}: pooled over residue classes a',
                     fontsize=10, loc='left')
        ax.axhline(0, color='0.6', lw=0.6)
        ax.grid(alpha=0.25)
    # band ticks: x positions are band index per (q,s) group; draw vertical
    # separators per q and label groups
    bounds = []
    pos = 0
    for q in QS:
        bounds.append((pos, pos + NCLS[q] - 1, f'q={q}'))
        pos += NCLS[q]
    for lo, hi, lab in bounds:
        axs[0].axvspan(lo - 0.5, hi + 0.5, color='0.5', alpha=0.06)
        axs[1].axvspan(lo - 0.5, hi + 0.5, color='0.5', alpha=0.06)
    axs[1].set_xticks(range(len(keys)))
    axs[1].set_xticklabels([f'q{q}s{s}' for q, s in keys], rotation=90,
                           fontsize=7)
    axs[1].set_xlabel('(q,s) gap classes; colours = frequency bands; '
                      'black × = S29, red + = Cramér-in-class', fontsize=9)
    # legend for bands
    handles = [plt.Line2D([0], [0], marker='o', ls='', color=cmap(i),
                          label=f'{BANDS[i][0]}–{BANDS[i][1]}')
               for i in range(len(BANDS))]
    fig.legend(handles=handles, loc='upper right', ncol=4, fontsize=8,
               title='band γ', title_fontsize=8)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig('fig2_elasticities.png', dpi=170)
    plt.close(fig)
    print('wrote fig2_elasticities.png')

if __name__ == '__main__':
    fig1()
    fig2()
