#!/usr/bin/env python3
"""Regenerate prediction_spectrum_S29.json (run A) and
prediction_spectrum_S29_rep.json (run B) for deposit_spectral_companion.

Contents per paper 24287629 sec 3.3 / blind protocol (sec 4):
  * S29 model values eps_s, p_s (and Cramer-in-class eps for P4) averaged
    over each run's u-range with matched-filter weight du/u -- identical
    for every residue class a (translation argument).
  * Predictions P1-PP4 verbatim as data.
  * Reference to the Table-1 zero set (zeros_T300.json) for P3.

The November digests quoted in the paper (43b74813...7104,
5c4def9f...2da7) were truncated and the original byte streams are
unrecoverable -> provenance note in PREDICTION_DIGESTS.txt.

Usage: gen_predictions.py   (writes both files + prints sha256)
"""
import json, hashlib, os

# s29_params.json: cwd first, then data/ (deposit layout), then
# ../deposit_spectral_companion/data (working-tree layout)
_HERE = os.path.dirname(os.path.abspath(__file__))
for _p in ("s29_params.json",
           os.path.join(_HERE, "..", "data", "s29_params.json"),
           os.path.join(_HERE, "..", "deposit_spectral_companion", "data",
                        "s29_params.json"),
           os.path.join(_HERE, "s29_params.json")):
    if os.path.exists(_p):
        S29 = json.load(open(_p))
        break
else:
    raise FileNotFoundError("s29_params.json not found")
BANDS = [[10, 50], [50, 100], [100, 200], [200, 300],
         [300, 600], [600, 1000], [1000, 2000], [2000, 3000]]
PRIMARY = [10, 300]

PREDICTIONS = {
    "P1": "eps_hat_s(B) = eps_s29 for every q, a, s and every band B "
          "(frequency-independent transmission)",
    "P2": "the same value on the lines of zeta and on those of each "
          "non-principal L(s,chi), i.e. after the character transform "
          "(4) applied to the R~_s and the T~_ba alike",
    "P3": "the lines of T_ba at the zeros of Table 1 with equal heights "
          "and the phases chi(a) (for q=3: opposite signs of the L-lines "
          "in a=1 and a=2, equal signs of the zeta-lines)",
    "P4": "the Cramer-in-class alternative eps_s^Cr excluded wherever "
          "it differs from S29 by more than the error",
}

CHAR_DESC = {
    "3": {"n_classes": 3, "classes": "s = ((p'-p) mod 18)/6, gap to next "
                       "prime == p mod 3",
          "characters": {"principal": "zeta zeros",
                         "chi_3.2": "Legendre mod 3 (odd, real)"}},
    "5": {"n_classes": 5, "classes": "s = ((p'-p) mod 50)/10, gap to next "
                       "prime == p mod 5",
          "characters": {"principal": "zeta zeros",
                         "chi_5.2/5.3": "complex pair, order 4",
                         "chi_5.4": "Legendre mod 5 (even, real)"}},
    "7": {"n_classes": 7, "classes": "s = ((p'-p) mod 98)/14, gap to next "
                       "prime == p mod 7",
          "characters": {"principal": "zeta zeros",
                         "chi_7.3/7.5": "complex pair, order 6",
                         "chi_7.2/7.4": "complex pair, order 3",
                         "chi_7.6": "Legendre mod 7 (odd, real)"}},
}

def build(runkey, u_range, fname):
    vals = {}
    for q in ("3", "5", "7"):
        r = S29["q"][q]["runs"][runkey]
        vals[q] = {
            "n_classes": S29["q"][q]["n_classes"],
            "classes": CHAR_DESC[q]["classes"],
            "characters": CHAR_DESC[q]["characters"],
            "eps_s29": r["eps_s29"],
            "p_s29": r["p_s29"],
            "eps_cramer": r["eps_cramer"],
        }
    doc = {
        "model": "S29",
        "paper": "The zeros of zeta and of the Dirichlet L-functions seen "
                 "through the gap classes of consecutive primes "
                 "(Zenodo 10.5281/zenodo.24287629)",
        "deposit": "deposit_spectral_companion",
        "run": runkey,
        "u_range": list(u_range),
        "observable": "T_ba(w) = sum_{p==a(q)} log p p^{-1/2} w(log p) "
                      "e^{-i w log p} - (1/phi(q)) int e^{u/2} w(u) "
                      "e^{-i w u} du,  w = log p",
        "gap_class": "s = ((p'-p) mod 2q^2)/(2q), p' = next prime == p "
                      "(mod q); class credited to start prime p",
        "matched_filter_weight": "du/u",
        "bands": BANDS,
        "primary_band_gamma_le": PRIMARY[1],
        "zero_reference": "zeros_T300.json (Table 1 of the paper, "
                          "2117 zeros, |gamma| <= 300)",
        "predictions": PREDICTIONS,
        "values": vals,
        "provenance": "Regenerated 2026-12-26 from the S29 model "
                      "(prediction_q7_eps_S29.json of deposit "
                      "10.5281/zenodo.24287438 and N(k) tables of "
                      "10.5281/zenodo.23839724) via gen_s29_params.py + "
                      "gen_predictions.py. The November digests quoted in "
                      "the paper were truncated; original byte streams "
                      "unrecoverable (see PREDICTION_DIGESTS.txt).",
    }
    blob = json.dumps(doc, indent=1, sort_keys=True).encode()
    open(fname, "wb").write(blob)
    return hashlib.sha256(blob).hexdigest()

def main():
    # deposit layout: code/ and predictions/ are siblings -> write there;
    # working-tree layout: write to cwd
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "..", "predictions")
    outdir = outdir if os.path.isdir(outdir) else "."
    hA = build("A", S29["runs"]["A"]["u"],
               os.path.join(outdir, "prediction_spectrum_S29.json"))
    hB = build("B", S29["runs"]["B"]["u"],
               os.path.join(outdir, "prediction_spectrum_S29_rep.json"))
    print("prediction_spectrum_S29.json     ", hA)
    print("prediction_spectrum_S29_rep.json", hB)

if __name__ == "__main__":
    main()
