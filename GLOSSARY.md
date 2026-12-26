# Glossary: CONFLUENCE Z/9 series

Cross-paper terminology. Each paper also defines its terms at first
use; this file is the single lookup point for readers of the series.

## Series and deposits

| Term | Meaning |
|---|---|
| **CONFLUENCE Z/9 (Dorna–Cristoni)** | Name of the Zenodo preprint series and joint Dorna–Cristoni research program: documented convergence of independent research paths on the mod-9 residue substrate. The name denotes the two research lines; paper authorship is stated per record (single-author unless marked joint). Cristoni–Cristoni deposits (e.g. 23421625) are referenced and audited, not co-authored; Cristoni–Dorna deposits (e.g. 23839724) are genuine co-authorship. Capstone: paper 12. |
| **Dorna Modular Pathways** | Name of the targeted research line and of this repository: modular-arithmetic pathway research (digital roots, residue classes, prime-gap statistics) with machine-checkable verification. Confluence Z/9 is its publication programme. |
| **paper NN** | Series numbering used in cross-references: 01, 02, 03, 04, 05, 06, 07, 11, 12. Numbers 08–09 are reserved; paper 04 (corrigendum) is deposited separately after review. |
| **deposit v1–v4** | Zenodo version numbers of the Cristoni–Cristoni concept DOI `10.5281/zenodo.11372248` (records 11372249, 11408729, 11410597, 23421625). Lowercase `v` = Zenodo version; uppercase `V001`–`V005` = NumPath engine versions. The two namespaces are distinct. |
| **Zenodo IDs** | Bare numbers (e.g. 23839724) are Zenodo record IDs, resolvable at `doi.org/10.5281/zenodo.<id>`. |

## Research programs and lineages

| Term | Meaning |
|---|---|
| **Filone A** | Simone Cristoni × Greta Cristoni: prime-correlation conjectures (2022) → deposit v4 proofs (2026). Defined in paper 11 §1. |
| **Filone B** | Cristoni × Dorna: the gap-classes collaboration, Dorna's first mathematical co-authorship (Oct–Nov 2026). Defined in paper 11 §1. |
| **Filone C** | NumPath / Anthilla (Dorna): the numerical-path engine program (origin Aug 2024). Defined in paper 11 §1. |
| **bounded-independence** | The qualifier on the convergence claim: no *documented* contact between programs before the Oct–Dec 2026 collaborations; a documented-absence claim, not a proven negative (paper 11 §4–5). |
| **convergence** | The thesis that independent programs compute the same modular object (`T_i ≡ dr9n`) without documented prior contact. |

## Mathematical objects

| Term | Meaning |
|---|---|
| **digital root / DR9** | `DR9(n) = 1 + (|n|−1) mod 9`, codomain {1,…,9}; zero residue labelled 9. Defined in papers 05–07. |
| **`dr9n` / `dr9z`** | Engine display conventions: `dr9n` on `ℕ`, `dr9z` on `ℤ` via `dr9z n = dr9n |n|`; codomain {1..9} (paper 06). |
| **`dr9Canon`** | Canonical `ZMod 9` representative, codomain {0..8}; `DR9(n) = σ(dr9Canon(n))` with `σ(0)=9` (papers 06, 11). |
| **`T_i`** | Cristoni-line operator `T_i(n) = 1+(n−1) mod 9` on {1,…,9}; shown identical to `dr9n` (papers 11–12). |
| **`V_m`** | Sequence-term notation of the Cristoni deposits (e.g. `T_i(V_m+V_{m+1}+V_{m+2}) ∈ {3,6,9}`, Remark 5 corrected reading, paper 02 §2.1). |
| **`Cu = 9`, cycle seeds {1,4,7}/{2,5,8}** | Parameters of the Dec-2022 base conjectures (deposits 7453951/7457617). |
| **Z/9 substrate** | The shared modular object: residues modulo 9, the common ground of both programs. |
| **residue classes / gap classes** | Primes partitioned by residue; gaps between consecutive primes of a class modulo `q`/`2q²` (Cristoni–Dorna deposits 23241365–24287629). |
| **correlation nodes** | Node indices of the Cristoni–Cristoni v4 construction (Theorem 2 + Remark 4, paper 02). |
| **Pisano period** | Period of Fibonacci mod m; mod 9 the period divides 24 (Wall 1960; proven ∀n in paper 06). |
| **`zDist`** | Cyclic distance on Z/9: `min((a−b) mod 9, (b−a) mod 9)` (paper 06). |
| **`chainConf` / `chainConfn` / `chainConfz`** | Chain congruence: list sum mod 9, on engine sequences (`ℕ`) and integers (`ℤ`) (paper 06). |
| **`vnrLevel`, `direction`, `flow`, `isTense`** | Application-layer specifications of the engine; covered by the authors' archive certificate, not by the public deposit (papers 06–07). |
| **knot postulate / knot/string** | Internal engine invariant verified inside NumPath V005 (paper 11, interconnection I-8). |

## NumPath program

| Term | Meaning |
|---|---|
| **NumPath** | Name of the research phrase for the numerical-path program; "abbreviates the research phrase and implies no affiliation with similarly named products" (paper 05 terminology note). |
| **V001–V005** | Engine versions; V005 (Sep 2026) is the deterministic spec frozen in `golden_vectors.json` (paper 07); V003/V004 remain functional but unspecified here. |
| **golden vectors** | Frozen expected outputs committed *before* cross-language runs, the falsifiability discipline of paper 07 (`verification/golden_vectors.json`, 574 comparisons). |
| **`D_N`, `D_B`, `D_S`** | The three views of a path: numerical, binary (node indicator), symbolic (injective relabelling), paper 05 terminology section. |
| **private symbol registry** | The project's internal symbolic-mapping layer; explicitly not deposited, referenced only as an IP boundary (papers 07, 11). The 13 withheld V005 application-layer sections are bound by `withheld_sections_manifest.sha256` (paper 07 deposit): per-section SHA-256 digests over canonical JSON under neutral indices, manifest root cited in paper 07 §5; identifiers never appear in public artifacts. |
| **superior mapping layer** | The post-processing stage above the deterministic application layer, in testing and research, correlated with the certified computations. It produces the proprietary symbolic mappings; its current narrative endpoint is NLS. Named for its position over the core (papers 06–07, README). |
| **application layer** | The deterministic spec sections above the arithmetic core: `vnrLevel`, `direction`, `flow`, `isTense`, cycle-structure, chain-dynamics, expansion, frequency-control, symbolic orientation. Partially private (internal project records); hosts the symbolic labels (papers 06–07, `verification/` READMEs). |
| **symbolic orientation** | The deterministic, sha256-derived orientation mechanism inside the V005 specification (paper 07 §3.3); deterministic by design, distinct from the proprietary symbolic mappings. |
| **symbolic mappings** | The proprietary label/mapping contents produced by the superior mapping layer; identifiers and contents belong to the private symbol registry, not deposited (paper 07). |
| **TTS layer** | Text-to-speech output stage; non-deterministic by design, excluded from every deposit's scope (paper 07 §5). |
| **NLS endpoint** | Natural-language speaking, the current endpoint of the superior mapping layer (the LLM-generated narrative). "Natural language" is the standard linguistic term for human language, as opposed to artificial or programming language; NLS abbreviates the endpoint's spoken-style narrative output. Unrelated to National Language Support (the i18n API family); the recognized neighboring terms are NLP (the field), NLG (language generation), ASR/TTS (speech input/output). Always expanded at first use. Non-deterministic by design, in testing and research, unverified, out of scope. A deterministic endpoint producing algorithmic functions and logics would be translation, not interpretation; stated research direction, not a claimed result. |

## Verification vocabulary

| Term | Meaning |
|---|---|
| **kernel-checked / CERTAIN** | Lean 4 kernel verification: 0 errors, 0 `sorry`, standard axioms only (`propext`, `Classical.choice`, `Quot.sound`). Evidence level used across the series. |
| **blind-test protocol** | The deposit-23839724 protocol: predictions hashed (SHA-256) before evaluation; replay verified in paper 03. |
| **`errors_v2.py` / `errors_v2.json`** | Deposited analysis script and its output in 23839724; digest-verified in paper 03, reused in paper 01. |
| **parity harness** | Independent Rust/Zig checkers re-deriving the arithmetic fixture (`OK 574 vectors`, paper 07 `verification/parity/`). |
| **`[DOC]` / `[INT]` / `[TEST]` / `[RIC]` / `?`** | Evidence markers of paper 11: public document / internal verified (git,file) / testimony / reconstructed / unverifiable. |
| **author-side verification** | Checks run by the authors, not third-party peer review; stated explicitly in every paper's scope section. |

## Statistics

| Term | Meaning |
|---|---|
| **`nu_eff`** | Heuristic effective-degrees-of-freedom index for windowed correlations; explicitly *not* a corrected chi-square (paper 01 §2.3). |
| **effective-dof diagnostics** | The descriptive-statistics layer of paper 01 (and corrigendum paper 04): partition statistics and dof indices on deposited data, not bounds. |
| **descriptive vs bounds** | Recurring distinction: reported statistics describe the observed partition; they are not confidence bounds or calibrated significance. |

## People and organizations

| Term | Meaning |
|---|---|
| **Ivan Dorna (Ivan Primo Dorna)** | Author; ORCID `0009-0000-4228-5081`; Anthilla S.r.l., Italy. |
| **Anthilla S.r.l.** | Company; ACE/ACECore stack used as auxiliary verification tooling (disclosed in every paper's footer). |
| **Simone Cristoni, Greta Cristoni** | Co-authors of the Cristoni lines; subjects of the documented lineage (paper 11). |
| **Dr. Remo Cristoni** | Late mathematician; documented origin of the Cristoni research line; acknowledged in papers 11–12. |
| **Cristoni–Cristoni vs Cristoni–Dorna** | Authorship distinction that structures the whole series: v4 deposit 23421625 is Cristoni–Cristoni; gap-classes deposits are Cristoni–Dorna. |
