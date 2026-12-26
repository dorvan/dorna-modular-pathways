/-!
# Effective degrees of freedom, kernel-checked arithmetic for the
# corrigendum to Zenodo 24287438 ("How the zeros enter the gap classes")

Author: Ivan Dorna (Ivan Primo Dorna)
All mathematical statements and proofs are the authors' own. Used as
auxiliary services for verification and correction: the Anthilla
Cognitive Environment (ACE/ACECore stack, Anthilla S.r.l.) and AI
assistants Devin (Cognition, SWE-2 Flash Max), OpenAI ChatGPT and
OpenAI Codex.
Data: errors_v3_covbound.json, output of errors_v3_covbound.py run on
the Zenodo 23839724 deposit (Cristoni & Dorna). CC-BY-4.0.

METHOD (core Lean 4, NO Mathlib, same standard as numpath_v005.lean):
All inputs are decimals rounded to 6 places and every claim is emitted
as a pure Int inequality (denominators cleared by cross-multiplication,
all denominators positive). `native_decide` checks each one in the
kernel-compiled evaluator; `#print axioms` shows only
`Lean.ofReduceBool` inside native_decide, as in the NumPath companion.

Claims verified per window (m_eff, d = q-1, reported nu_eff):
  C1 (formula reproduces report): |nuEff - nu_eff_reported| <= 1e-6,
     where nuEff = d * max(m - d - 1, 1) / max(m - 1, 1) , verbatim
     errors_v3_covbound.py.  Emitted as:
       |d*(MN-(D+1)*MD)*ND - NN*(MN-MD)| * 10^6 <= (MN-MD)*ND
     (with MN/MD = m_eff, NN/ND = reported nu_eff; clamps inactive:
     m-d-1 >= 1 and m-1 >= 1 checked separately as C0).
  C0 (clamps inactive): MN - (D+1)*MD >= MD  and  MN - MD >= MD.
  C2 (ratio bound, m >= 50 windows): nuEff/d >= 19/20, i.e.
       20*(MN-(D+1)*MD) >= 19*(MN-MD)   [d cancels]
  C3 (m = 10 window): ratio < 4/5, i.e. 5*(MN-(D+1)*MD) < 4*(MN-MD).

DECLARED BOUNDARY: m_eff is an empirical input computed from the
deposited chunk data; each reported correlation maximum is an empirical statement
about that data. This file certifies the *arithmetic of the reported
values*, the evidence level stated in the corrigendum.

Toolchain: Lean 4.34.1 core. `lean gapclass_dof.lean` → 0 errors.
-/

namespace Corrigendum24287438

/-! Window table, (label, MN, MD, D, NN, ND) where
    m_eff = MN/MD, d = D, reported nu_eff = NN/ND,
    all values scaled by 10^6. -/
-- window 1e6-1e7: q=3 m=90 m_eff=89.85586062491853 nu_eff=1.9549832732262316
-- C0 clamps inactive
example : 89855861 - (2+1)*1000000 ≥ 1000000 := by native_decide
example : 89855861 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (2*(89855861-(2+1)*1000000)*1000000 - (1954983*(89855861-1000000))) * 1000000 ≤ (89855861-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(89855861-(2+1)*1000000) ≥ 19*(89855861-1000000) := by native_decide

-- window 1e7-1e8: q=3 m=90 m_eff=89.89436635513361 nu_eff=1.9550027727964225
-- C0 clamps inactive
example : 89894366 - (2+1)*1000000 ≥ 1000000 := by native_decide
example : 89894366 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (2*(89894366-(2+1)*1000000)*1000000 - (1955003*(89894366-1000000))) * 1000000 ≤ (89894366-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(89894366-(2+1)*1000000) ≥ 19*(89894366-1000000) := by native_decide

-- window 1e8-1e9: q=3 m=90 m_eff=89.91828403425536 nu_eff=1.955014876372794
-- C0 clamps inactive
example : 89918284 - (2+1)*1000000 ≥ 1000000 := by native_decide
example : 89918284 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (2*(89918284-(2+1)*1000000)*1000000 - (1955015*(89918284-1000000))) * 1000000 ≤ (89918284-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(89918284-(2+1)*1000000) ≥ 19*(89918284-1000000) := by native_decide

-- window 1e9-1e10: q=3 m=90 m_eff=89.93468169834014 nu_eff=1.9550231706729697
-- C0 clamps inactive
example : 89934682 - (2+1)*1000000 ≥ 1000000 := by native_decide
example : 89934682 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (2*(89934682-(2+1)*1000000)*1000000 - (1955023*(89934682-1000000))) * 1000000 ≤ (89934682-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(89934682-(2+1)*1000000) ≥ 19*(89934682-1000000) := by native_decide

-- window 1e11_p1e10: q=3 m=100 m_eff=99.99987330759245 nu_eff=1.9595959078899827
-- C0 clamps inactive
example : 99999873 - (2+1)*1000000 ≥ 1000000 := by native_decide
example : 99999873 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (2*(99999873-(2+1)*1000000)*1000000 - (1959596*(99999873-1000000))) * 1000000 ≤ (99999873-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(99999873-(2+1)*1000000) ≥ 19*(99999873-1000000) := by native_decide

-- window 1e12_p1e10: q=3 m=100 m_eff=99.99999142372819 nu_eff=1.9595959560957974
-- C0 clamps inactive
example : 99999991 - (2+1)*1000000 ≥ 1000000 := by native_decide
example : 99999991 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (2*(99999991-(2+1)*1000000)*1000000 - (1959596*(99999991-1000000))) * 1000000 ≤ (99999991-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(99999991-(2+1)*1000000) ≥ 19*(99999991-1000000) := by native_decide

-- window 1e13_p1e10: q=3 m=100 m_eff=99.99998884751456 nu_eff=1.9595959550443887
-- C0 clamps inactive
example : 99999989 - (2+1)*1000000 ≥ 1000000 := by native_decide
example : 99999989 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (2*(99999989-(2+1)*1000000)*1000000 - (1959596*(99999989-1000000))) * 1000000 ≤ (99999989-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(99999989-(2+1)*1000000) ≥ 19*(99999989-1000000) := by native_decide

-- window 1e14_p5e9: q=3 m=50 m_eff=49.999992419634914 nu_eff=1.9183673343100938
-- C0 clamps inactive
example : 49999992 - (2+1)*1000000 ≥ 1000000 := by native_decide
example : 49999992 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (2*(49999992-(2+1)*1000000)*1000000 - (1918367*(49999992-1000000))) * 1000000 ≤ (49999992-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(49999992-(2+1)*1000000) ≥ 19*(49999992-1000000) := by native_decide

-- window 1e15_p1e9: q=3 m=10 m_eff=9.999999205571573 nu_eff=1.5555555163245187
-- C0 clamps inactive
example : 9999999 - (2+1)*1000000 ≥ 1000000 := by native_decide
example : 9999999 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (2*(9999999-(2+1)*1000000)*1000000 - (1555556*(9999999-1000000))) * 1000000 ≤ (9999999-1000000)*1000000 := by native_decide
-- C3 m=10 degenerate window: ratio < 4/5
example : 5*(9999999-(2+1)*1000000) < 4*(9999999-1000000) := by native_decide

-- window 1e8-1e9: q=5 m=90 m_eff=89.91828403425536 nu_eff=3.8200595054911757
-- C0 clamps inactive
example : 89918284 - (4+1)*1000000 ≥ 1000000 := by native_decide
example : 89918284 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (4*(89918284-(4+1)*1000000)*1000000 - (3820060*(89918284-1000000))) * 1000000 ≤ (89918284-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(89918284-(4+1)*1000000) ≥ 19*(89918284-1000000) := by native_decide

-- window 1e9-1e10: q=5 m=90 m_eff=89.93468169834014 nu_eff=3.8200926826918793
-- C0 clamps inactive
example : 89934682 - (4+1)*1000000 ≥ 1000000 := by native_decide
example : 89934682 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (4*(89934682-(4+1)*1000000)*1000000 - (3820093*(89934682-1000000))) * 1000000 ≤ (89934682-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(89934682-(4+1)*1000000) ≥ 19*(89934682-1000000) := by native_decide

-- window 1e11_p1e10: q=5 m=100 m_eff=99.99987330759245 nu_eff=3.8383836315599313
-- C0 clamps inactive
example : 99999873 - (4+1)*1000000 ≥ 1000000 := by native_decide
example : 99999873 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (4*(99999873-(4+1)*1000000)*1000000 - (3838384*(99999873-1000000))) * 1000000 ≤ (99999873-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(99999873-(4+1)*1000000) ≥ 19*(99999873-1000000) := by native_decide

-- window 1e12_p1e10: q=5 m=100 m_eff=99.99999142372819 nu_eff=3.8383838243831896
-- C0 clamps inactive
example : 99999991 - (4+1)*1000000 ≥ 1000000 := by native_decide
example : 99999991 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (4*(99999991-(4+1)*1000000)*1000000 - (3838384*(99999991-1000000))) * 1000000 ≤ (99999991-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(99999991-(4+1)*1000000) ≥ 19*(99999991-1000000) := by native_decide

-- window 1e13_p1e10: q=5 m=100 m_eff=99.99998884751456 nu_eff=3.8383838201775546
-- C0 clamps inactive
example : 99999989 - (4+1)*1000000 ≥ 1000000 := by native_decide
example : 99999989 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (4*(99999989-(4+1)*1000000)*1000000 - (3838384*(99999989-1000000))) * 1000000 ≤ (99999989-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(99999989-(4+1)*1000000) ≥ 19*(99999989-1000000) := by native_decide

-- window 1e14_p5e9: q=5 m=100 m_eff=99.99997025475855 nu_eff=3.8383837898251194
-- C0 clamps inactive
example : 99999970 - (4+1)*1000000 ≥ 1000000 := by native_decide
example : 99999970 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (4*(99999970-(4+1)*1000000)*1000000 - (3838384*(99999970-1000000))) * 1000000 ≤ (99999970-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(99999970-(4+1)*1000000) ≥ 19*(99999970-1000000) := by native_decide

-- window 1e15_p1e9: q=5 m=100 m_eff=99.99982099355441 nu_eff=3.8383835461577074
-- C0 clamps inactive
example : 99999821 - (4+1)*1000000 ≥ 1000000 := by native_decide
example : 99999821 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (4*(99999821-(4+1)*1000000)*1000000 - (3838384*(99999821-1000000))) * 1000000 ≤ (99999821-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(99999821-(4+1)*1000000) ≥ 19*(99999821-1000000) := by native_decide

-- window 1e16_p1e10: q=5 m=100 m_eff=99.99998174241422 nu_eff=3.838383808578571
-- C0 clamps inactive
example : 99999982 - (4+1)*1000000 ≥ 1000000 := by native_decide
example : 99999982 - 1000000 ≥ 1000000 := by native_decide
-- C1 formula reproduces report within 1e-6
example : Int.natAbs (4*(99999982-(4+1)*1000000)*1000000 - (3838384*(99999982-1000000))) * 1000000 ≤ (99999982-1000000)*1000000 := by native_decide
-- C2 ratio >= 19/20
example : 20*(99999982-(4+1)*1000000) ≥ 19*(99999982-1000000) := by native_decide

end Corrigendum24287438

-- Axiom note: every proof is `native_decide`; the only added axiom is
-- `Lean.ofReduceBool` (same standard as numpath_v005.lean golden checks).
-- No `sorry`, no custom axioms.