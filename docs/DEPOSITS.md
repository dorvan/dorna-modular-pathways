# Zenodo deposits, kit mapping

Each paper of the Confluence Z/9 series is deposited on Zenodo as an
independent record with its own DOI; the manuscripts are not part of
this repository. Each numbered directory here ships the verification
kit that accompanies its deposit. Companion data deposits live under
`deposits/`.

## Papers

| Dir | Paper (short title) | Zenodo DOI | Record |
|---|---|---|---|
| 05 | Numerical Pathways in Residue Classes: What survives a change of order? | [10.5281/zenodo.25644173](https://doi.org/10.5281/zenodo.25644173) | Dorna |
| 03 | Computational Reproducibility Report: Digest-Verified Blind-Test Protocol | [10.5281/zenodo.25644220](https://doi.org/10.5281/zenodo.25644220) | Dorna, Cristoni |
| 01 | Observed Partition Statistics and Effective-Dof Diagnostics for Gap-Class Fluctuations | [10.5281/zenodo.25644222](https://doi.org/10.5281/zenodo.25644222) | Dorna, Cristoni |
| 02 | Lean 4 Formalization and Statement-Level Audit of Cristoni–Cristoni v4 | [10.5281/zenodo.25644218](https://doi.org/10.5281/zenodo.25644218) | Dorna |
| 06 | Certified Deterministic Core: Lean 4 Formalization of Modular Digital Paths | [10.5281/zenodo.25644224](https://doi.org/10.5281/zenodo.25644224) | Dorna |
| 07 | NumPath V005: Golden-Vector Specification and Three-Language Parity | [10.5281/zenodo.25644225](https://doi.org/10.5281/zenodo.25644225) (concept; v2 = [10.5281/zenodo.25644810](https://doi.org/10.5281/zenodo.25644810)) | Dorna |
| 11 | Parallel and Temporally Offset Research Paths on the Z/9 Substrate: A Documented Convergence Timeline (2022–2026) | [10.5281/zenodo.25644228](https://doi.org/10.5281/zenodo.25644228) | Dorna |
| 12 | Confluence Z/9: Documented Convergence of Prime-Correlation Research on the Modular Substrate, with Kernel-Checked Verification | [10.5281/zenodo.25644230](https://doi.org/10.5281/zenodo.25644230) | Dorna, Cristoni |
| 04 | Corrigendum to 'How the zeros of the L-functions enter the gap classes of consecutive primes in a residue class' | [10.5281/zenodo.25644232](https://doi.org/10.5281/zenodo.25644232) | Dorna, Cristoni |

Upload order used: `05 → 02 → 03 → 01 → 06 → 07 → 11 → 12 → 04`.

## Companion deposits and notes

| Dir / record | Companion of | Zenodo DOI | Record |
|---|---|---|---|
| `deposits/q7-24287438/` | q = 7 data for [10.5281/zenodo.24287438](https://doi.org/10.5281/zenodo.24287438) (gap-class elasticities) | [10.5281/zenodo.25644233](https://doi.org/10.5281/zenodo.25644233) (concept; v1 = [10.5281/zenodo.25644234](https://doi.org/10.5281/zenodo.25644234), v2 = [10.5281/zenodo.25645209](https://doi.org/10.5281/zenodo.25645209), v3 = [10.5281/zenodo.25645243](https://doi.org/10.5281/zenodo.25645243)) | Cristoni, Dorna |
| spectral deposit | spectral zeros data for [10.5281/zenodo.24287629](https://doi.org/10.5281/zenodo.24287629) | _pending, zeros computation in progress_ | Cristoni, Dorna |
| R2 technical note | expanded proofs of Thm 3.1 + Prop 3.3 of [10.5281/zenodo.24287629](https://doi.org/10.5281/zenodo.24287629) | [10.5281/zenodo.25644375](https://doi.org/10.5281/zenodo.25644375) | Dorna, Cristoni |

Verification status at packaging time (all commands re-run
2026-12-26): every `run.sh` exits 0; Lean files compile under 4.24.0
and 4.34.1; `Nodes.lean` verified against Mathlib `d13f23b`;
parity checkers report `OK 574 vectors`; `deposits/q7-24287438`
SHA256SUMS verifies 19/19. Paper 07 v2 (Zenodo 25644810) ships
`withheld_sections_manifest.sha256` at the verification-zip root,
closing the `../` reference in `golden_vectors.README.md`; the file
is mirrored here at `07/withheld_sections_manifest.sha256`.
q7 companion v2 (Zenodo 25645209) added the standalone paper PDF
`local-global-zeros-gaps-preprint.pdf` (sha256
`3de08761f4f0d6e99f7c6f1beeafcbc54b9607182dab8d8f22f39ed6bdaa2733`),
mirrored at `deposits/q7-24287438/local-global-zeros-gaps-preprint.pdf`;
v3 (Zenodo 25645243) is identical in files and adds the PDF to the
description's contents list. The zip contents and their SHA256SUMS
are unchanged across all versions.

Prior related deposits cited by this series:

- [`10.5281/zenodo.23421625`](https://doi.org/10.5281/zenodo.23421625), Cristoni–Cristoni v4 (statement source, paper 02)
- [`10.5281/zenodo.23839724`](https://doi.org/10.5281/zenodo.23839724), prime-gap dataset audited by papers 01/03
- [`10.5281/zenodo.23839918`](https://doi.org/10.5281/zenodo.23839918), earlier preprint of the series
- [`10.5281/zenodo.11372248`](https://doi.org/10.5281/zenodo.11372248), related concept record (redirects to 23421625)
- [`10.5281/zenodo.24287438`](https://doi.org/10.5281/zenodo.24287438), [`10.5281/zenodo.24287629`](https://doi.org/10.5281/zenodo.24287629), November papers (corrigendum 04 and companion-deposit targets)
