# Zenodo deposits, kit mapping

Each paper of the Confluence Z/9 series is deposited on Zenodo as an
independent record with its own DOI; the manuscripts are not part of
this repository. Each numbered directory here ships the verification
kit that accompanies its deposit. Fill in the DOIs after upload.

| Dir | Paper (short title) | Zenodo DOI | arXiv |
|---|---|---|---|
| 05 | Numerical Pathways in Residue Classes: What survives a change of order? | _pending_ | planned (math.NT) |
| 03 | Computational Reproducibility Report: Digest-Verified Blind-Test Protocol | _pending_ |  |
| 01 | Observed Partition Statistics and Effective-Dof Diagnostics for Gap-Class Fluctuations | _pending_ |  |
| 02 | Lean 4 Formalization and Statement-Level Audit of Cristoni–Cristoni v4 | _pending_ |  |
| 06 | Certified Deterministic Core: Lean 4 Formalization of Modular Digital Paths | _pending_ | planned (cs.LO) |
| 07 | NumPath V005: Golden-Vector Specification and Three-Language Parity | _pending_ |  |
| 11 | Parallel and Temporally Offset Research Paths on the Z/9 Substrate: A Documented Convergence Timeline (2022–2026) | _pending_ |  |
| 12 | Confluence Z/9: Documented Convergence of Prime-Correlation Research on the Modular Substrate, with Kernel-Checked Verification | _pending_ |  |
| 04 | _joint draft, pending review, not yet deposited_ | _pending_ |  |

Upload order: `05 → 03 → 01 → 02 → 06 → 07 → 11 → 12`, then `04` separately.

Verification status at packaging time (all commands re-run
2026-12-26): every `run.sh` exits 0; Lean files compile under 4.24.0
and 4.34.1; `Nodes.lean` verified against Mathlib `d13f23b`;
parity checkers report `OK 574 vectors`.

Prior related deposits cited by this series:

- `10.5281/zenodo.23421625`, Cristoni–Cristoni v4 (statement source, paper 02)
- `10.5281/zenodo.23839724`, prime-gap dataset audited by papers 01/03
- `10.5281/zenodo.23839918`, earlier preprint of the series
- `10.5281/zenodo.11372248`, related concept record
- `10.5281/zenodo.24287438`, `10.5281/zenodo.24287629`, dataset deposits (paper 04 corrigendum target)
