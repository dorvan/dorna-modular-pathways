# Zenodo deposits, kit mapping

Each paper of the Confluence Z/9 series is deposited on Zenodo as an
independent record with its own DOI; the manuscripts are not part of
this repository. Each numbered directory here ships the verification
kit that accompanies its deposit. Companion data deposits live under
`deposits/`.

DOIs below are **concept DOIs**: they always resolve to the latest
published version of the record. Latest version DOIs are listed for
reference; every record's default preview is pinned to its PDF and all
manuscript sources are em-dash free (recompiled 2026-12-26).

## Papers

| Dir | Paper (short title) | Zenodo DOI (concept) | Latest version | Record |
|---|---|---|---|---|
| 05 | Numerical Pathways in Residue Classes: What survives a change of order? | [10.5281/zenodo.25644172](https://doi.org/10.5281/zenodo.25644172) | [10.5281/zenodo.25645478](https://doi.org/10.5281/zenodo.25645478) | Dorna |
| 03 | Computational Reproducibility Report: Digest-Verified Blind-Test Protocol | [10.5281/zenodo.25644219](https://doi.org/10.5281/zenodo.25644219) | [10.5281/zenodo.25645488](https://doi.org/10.5281/zenodo.25645488) | Dorna, Cristoni |
| 01 | Observed Partition Statistics and Effective-Dof Diagnostics for Gap-Class Fluctuations | [10.5281/zenodo.25644221](https://doi.org/10.5281/zenodo.25644221) | [10.5281/zenodo.25645489](https://doi.org/10.5281/zenodo.25645489) | Dorna, Cristoni |
| 02 | Lean 4 Formalization and Statement-Level Audit of Cristoni–Cristoni v4 | [10.5281/zenodo.25644217](https://doi.org/10.5281/zenodo.25644217) | [10.5281/zenodo.25645485](https://doi.org/10.5281/zenodo.25645485) | Dorna |
| 06 | Certified Deterministic Core: Lean 4 Formalization of Modular Digital Paths | [10.5281/zenodo.25644223](https://doi.org/10.5281/zenodo.25644223) | [10.5281/zenodo.25645492](https://doi.org/10.5281/zenodo.25645492) | Dorna |
| 07 | NumPath V005: Golden-Vector Specification and Three-Language Parity | [10.5281/zenodo.25644225](https://doi.org/10.5281/zenodo.25644225) | [10.5281/zenodo.25645493](https://doi.org/10.5281/zenodo.25645493) | Dorna |
| 11 | Parallel and Temporally Offset Research Paths on the Z/9 Substrate: A Documented Convergence Timeline (2022–2026) | [10.5281/zenodo.25644227](https://doi.org/10.5281/zenodo.25644227) | [10.5281/zenodo.25645444](https://doi.org/10.5281/zenodo.25645444) | Dorna |
| 12 | Confluence Z/9: Documented Convergence of Prime-Correlation Research on the Modular Substrate, with Kernel-Checked Verification | [10.5281/zenodo.25644229](https://doi.org/10.5281/zenodo.25644229) | [10.5281/zenodo.25645497](https://doi.org/10.5281/zenodo.25645497) | Dorna, Cristoni |
| 04 | Corrigendum to 'How the zeros of the L-functions enter the gap classes of consecutive primes in a residue class' | [10.5281/zenodo.25644231](https://doi.org/10.5281/zenodo.25644231) | [10.5281/zenodo.25645498](https://doi.org/10.5281/zenodo.25645498) | Dorna, Cristoni |

Upload order used: `05 → 02 → 03 → 01 → 06 → 07 → 11 → 12 → 04`.

## Companion deposits and notes

| Dir / record | Companion of | Zenodo DOI (concept) | Latest version | Record |
|---|---|---|---|---|
| `deposits/q7-24287438/` | q = 7 data for [10.5281/zenodo.24287438](https://doi.org/10.5281/zenodo.24287438) (gap-class elasticities) | [10.5281/zenodo.25644233](https://doi.org/10.5281/zenodo.25644233) | [10.5281/zenodo.25645609](https://doi.org/10.5281/zenodo.25645609) | Cristoni, Dorna |
| `deposits/spectral-24287629/` | spectral zeros data for [10.5281/zenodo.24287629](https://doi.org/10.5281/zenodo.24287629) (zeros through gap classes) | [10.5281/zenodo.25646398](https://doi.org/10.5281/zenodo.25646398) | [10.5281/zenodo.25646457](https://doi.org/10.5281/zenodo.25646457) (v2; v1 [10.5281/zenodo.25646399](https://doi.org/10.5281/zenodo.25646399)) | Cristoni, Dorna |
| R2 technical note | expanded proofs of Thm 3.1 + Prop 3.3 of [10.5281/zenodo.24287629](https://doi.org/10.5281/zenodo.24287629) | [10.5281/zenodo.25644374](https://doi.org/10.5281/zenodo.25644374) | [10.5281/zenodo.25645500](https://doi.org/10.5281/zenodo.25645500) | Dorna, Cristoni |

Verification status at packaging time (all commands re-run
2026-12-26): every `run.sh` exits 0; Lean files compile under 4.24.0
and 4.34.1; `Nodes.lean` verified against Mathlib `d13f23b`;
parity checkers report `OK 574 vectors`; `deposits/q7-24287438`
SHA256SUMS verifies 19/19; `deposits/spectral-24287629` SHA256SUMS
verifies 41/41 (zeros, sieve outputs spec, spectral/estimator/character
results, frozen S29 predictions with digests, figures; the deposit
README reproduces every number of paper 24287629). Paper 07 ships
`withheld_sections_manifest.sha256` at the verification-zip root,
closing the `../` reference in `golden_vectors.README.md`; the file
is mirrored here at `07/withheld_sections_manifest.sha256`.
q7 companion ships the standalone paper PDF
`local-global-zeros-gaps-preprint.pdf` (sha256
`3de08761f4f0d6e99f7c6f1beeafcbc54b9607182dab8d8f22f39ed6bdaa2733`),
mirrored at `deposits/q7-24287438/local-global-zeros-gaps-preprint.pdf`;
the zip contents and their SHA256SUMS are unchanged across all
versions. The record also ships `README.md` at top level (same bytes
as the mirrored copy). Note: that PDF is byte-identical to
`local_global_preprint.pdf` on Zenodo 24287438, the paper this deposit
accompanies, and still contains two em-dashes inside bibliography
titles (references [2]–[3]); the LaTeX source is not part of this
repository, so the fix belongs to the authors' next revision.

Prior related deposits cited by this series:

- [`10.5281/zenodo.23421625`](https://doi.org/10.5281/zenodo.23421625), Cristoni–Cristoni v4 (statement source, paper 02)
- [`10.5281/zenodo.23839724`](https://doi.org/10.5281/zenodo.23839724), prime-gap dataset audited by papers 01/03
- [`10.5281/zenodo.23839918`](https://doi.org/10.5281/zenodo.23839918), earlier preprint of the series
- [`10.5281/zenodo.11372248`](https://doi.org/10.5281/zenodo.11372248), related concept record (redirects to 23421625)
- [`10.5281/zenodo.24287438`](https://doi.org/10.5281/zenodo.24287438), [`10.5281/zenodo.24287629`](https://doi.org/10.5281/zenodo.24287629), November papers (corrigendum 04 and companion-deposit targets)
