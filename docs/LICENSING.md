# Licensing map

This repository mixes asset types under different licenses. The table
below is authoritative; each Zenodo deposit carries a single record
license (CC-BY-4.0) that covers its full payload.

| Asset | Location | License | Holder |
|---|---|---|---|
| Verification code (`*.rs`, `*.py`, `*.zig`, `*.sh`, `*.lean`) | `*/verification/` | CC-BY-4.0 | Ivan Dorna (Ivan Primo Dorna) |
| Papers (descriptive `NN-slug.md` / `NN-slug.pdf` pairs) | Zenodo records (not in this repo) | CC-BY-4.0 | Ivan Dorna (Ivan Primo Dorna); paper 04 joint with Simone Cristoni (pending) |
| Experimental data (`*.tsv`, `*.csv`, `*.json` results) | `*/verification/` | CC-BY-4.0 | see per-deposit `ATTRIBUTION.md` |
| Fixtures derived from upstream deposit 23839724 | `*/verification/` | MIT (upstream reproduction) | Simone Cristoni, Ivan Dorna, see `ATTRIBUTION.md` |
| Repo-level license | `LICENSE` | CC-BY-4.0 (applies to the whole repository) | Ivan Dorna (Ivan Primo Dorna) |
| Repo documentation (`README.md`, `GLOSSARY.md`, `CITATION.cff`, `docs/`) | repo root | CC-BY-4.0 | Ivan Dorna (Ivan Primo Dorna) |

## Notes

- The MIT texts inside `*/verification/LICENSE-data.txt` intentionally
  reproduce the upstream code license of deposit Zenodo 23839724 for
  fixtures derived from it; they do not relicense other content (see
  each `ATTRIBUTION.md`).
- New contributions (recomputed tables, diagnostics, series fixtures)
  are CC-BY-4.0, consistent with the deposit record license.
- On Zenodo each record is published under CC-BY-4.0 as a whole; the
  inner files above document provenance-level detail.
- The 13 application-layer sections of the frozen V005 specification
  (paper 07) are withheld from every deposit as the project's private
  symbol registry: proprietary, not licensed, not deposited. Their
  existence and integrity are bound by
  `07/withheld_sections_manifest.sha256` (per-section SHA-256 digests,
  neutral indices, manifest root cited in paper 07 §5).
- The NumPath engine implementations (V001–V005 sources, interpreter,
  production ports in Python/Go/Zig) are **not part of this repository
  or of any deposit**: proprietary, unpublished, unlicensed. What is
  published is the specification layer only: frozen golden vectors,
  arithmetic checkers, and Lean certificates of the arithmetic core.
  Papers state this boundary explicitly (papers 06, 07).
- ORCID: https://orcid.org/0009-0000-4228-5081
