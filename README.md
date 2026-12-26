# Dorna Modular Pathways

**Dorna Modular Pathways** names the targeted research line this
repository accompanies and verifies: modular-arithmetic pathways
(digital roots, residue classes, prime-gap statistics) studied through
the NumPath engine.

**Confluence Z/9 (Dorna–Cristoni)** is the publication programme built
on that line: the documented convergence of independent mathematical
research paths on the mod-9 residue substrate (the digital root),
originated by Ivan Dorna and developed with the Cristoni research
lines, deposited as a series of papers on Zenodo.

Reproducible verification of modular-arithmetic results: digital roots,
residue classes, prime-gap statistics, with machine-checkable evidence
at every level.

This repository accompanies a series of nine papers deposited on
Zenodo (see [docs/DEPOSITS.md](docs/DEPOSITS.md) for the deposit
mapping). The manuscripts themselves are not part of this repository;
each numbered directory ships the self-contained verification kit
under `verification/` that accompanies its deposit.

## What is verified, and how

| Paper | Claim type | Evidence |
|---|---|---|
| 01 | covariance / effective-dof diagnostics on prime-gap classes | Rust + Python checks on deposited fixtures |
| 02 | Lean 4 + Mathlib formalization of Cristoni–Cristoni v4 elementary results | kernel-checked `.lean` (needs Mathlib checkout) |
| 03 | replay audit of archived predictions (Zenodo 23839724) | Rust check + deposited reference JSON |
| 04 | corrigendum: conditional spacing law vs geometric limit | Rust + Python checks on deposited fixtures |
| 05 | order-invariance experiments on modular paths | Python + Rust + `Substrate.lean` |
| 06 | deterministic core of the path engine | Lean 4 certificates (0 `sorry`, standard axioms) |
| 07 | golden-vector parity across implementations | Rust ×3, Python ×3, Zig, negative controls, `Core.lean` |
| 11–12 | research history and synthesis | narrative only, no code claims |

The production engine sources (NumPath V001–V005 implementations and
interpreter) are not part of this repository or any deposit; what is
published is the specification layer: frozen golden vectors,
arithmetic checkers and Lean certificates of the core. See
[docs/LICENSING.md](docs/LICENSING.md).

The engine also carries a superior mapping layer, correlated with the
certified computations and enabling a symbolic mapping. Its current
endpoint is natural-language speaking (NLS), which is
*not* deterministic, currently in testing and research, unverified,
and explicitly out of scope for every certificate in this repository;
a deterministic algorithmic endpoint is a stated research direction,
not a claimed result. Each paper states its verification boundary.

## Reproduce

Every kit ships a `verification/run.sh`. Requirements: `rustc`, `python3`;
`lean` (4.24.0 via elan) for the certificate files; a Mathlib checkout for
paper 02 only; `zig` for the parity kit of paper 07.

```sh
cd 05/verification && sh run.sh     # one example, see each README.md
```

CI runs the full suite on every push, see the badge above.

Companion data deposits (q = 7 windows, spectral zeros) live under
[`deposits/`](deposits/) and mirror the Zenodo companion records;
each carries its own `SHA256SUMS`. Every record of the series (papers, corrigendum, companion
deposits and the R2 technical note) is listed with its DOI in [docs/DEPOSITS.md](docs/DEPOSITS.md).

## Provenance and identifiers

- **Author**: Ivan Dorna (Ivan Primo Dorna), [ORCID 0009-0000-4228-5081](https://orcid.org/0009-0000-4228-5081)
- **Data deposits**: Zenodo records linked in [docs/DEPOSITS.md](docs/DEPOSITS.md)
- **License**: CC-BY-4.0 for the whole repository (`LICENSE`); fixtures reproduced from upstream deposit 23839724 remain MIT per their `LICENSE-data.txt`, full
  map in [docs/LICENSING.md](docs/LICENSING.md); per-deposit details in
  `*/verification/ATTRIBUTION.md` and `LICENSE-data.txt`
- **Terminology**: cross-paper glossary in [GLOSSARY.md](GLOSSARY.md)

## Status

Preprints deposited on Zenodo with reserved DOIs (see
[docs/DEPOSITS.md](docs/DEPOSITS.md)); publication follows the order
listed there. Cite via [`CITATION.cff`](CITATION.cff).
