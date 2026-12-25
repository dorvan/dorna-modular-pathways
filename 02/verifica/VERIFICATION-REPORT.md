# Verifica indipendente: PROGETTO CONFLUENCE Z/9, Cristoni–Cristoni, "Prime Number Correlation Conjecture"
# (Zenodo 23421625, v4 del 2026-10-16) + codice depositato (Zenodo 23839724)

Data verifica: 2026-12-22. Verificatore: Devin.
Metodo: formalizzazione Lean 4 + Mathlib indipendente + riesecuzione del codice depositato.

## 1. Formalizzazione Lean 4, `correlation_nodes_mathlib.lean` (335 righe)

Toolchain: Lean 4.34.1 + Mathlib rev `d13f23b` (stessa build di
`numpath_v005_mathlib.lean`). Compilazione: **0 errori, 0 `sorry`**.
`#print axioms`: tutti i teoremi su `[propext, Classical.choice, Quot.sound]`
standard Mathlib, **nessun `sorryAx`**.

### Coperto (dimostrato nel kernel Lean)

| Enunciato paper | Teorema Lean | Note |
|---|---|---|
| Def. 1 `T_i(n) = 1+(n−1) mod 9` | `Ti` | `0 ↦ 9`; dominio `n ≥ 1` è quello usato dalla costruzione (`S_n ≥ C = 17`) |
| Lemma 3(a) `T_i(n) ≡ n (mod 9)` | `Ti_modEq` | assi `[propext, Quot.sound]` |
| Lemma 3(b) `T_i(n) ≡ n (mod 3)` | `Ti_modEq_three` | via `3 ∣ 9` |
| Lemma 3(c) `T_i(n) ∈ {3,6,9} ↔ 3∣n` | `Ti_mem_369_iff` | range `{1,…,9}` + finito |
| Thm 2 + Remark 4 (nodi) | `corrV_node_r1`, `corrV_node_r2`, `corrV_mem_369_iff` | enunciato nella generalità del Remark 4: qualunque successione `a i ≡ r [MOD 3]`, `C ≡ 2 [MOD 3]`, i casi primo sono istanze (`T_i(p) ≡ p [MOD 3]`) |
| Remark 5 (somma 3 valori consecutivi) | `corrV_three_sum_mem_369` | |
| Corollary 6 (struttura a blocchi) | `corrV_block_central` | endpoint `V_{m+3}` nodo + `T_i(V_{m+1}+V_{m+2}) ∈ {3,6,9}` |
| Prop. 7(a) `V_n − V_{n−1} ≡ T_i(a_n)` | `corrV_sub_modEq` | forma additiva equivalente mod 9 |
| Prop. 7(b) periodo 9 (classe completa) | `corrV_period9` (`Function.Periodic`) | dimostrato per **ogni** `n ≥ 0` (il dominio `n ≥ 1` del paper è contenuto). Proof: incremento `S_{n+9}−S_n = Σ a_i = 9a₁+3(9n+36) ≡ 0 [MOD 9]`, stessa aritmetica dietro l'argomento "tre radici `{b,b+3,b+6}`" del paper |

### NON formalizzato (dichiarato onestamente)

- **Theorem 8** e **Remark 9**: dipendono dal **teorema di Shiu** (stringhe di
  primi consecutivi in progressione aritmetica), risultato di analisi
  complessa non presente in Mathlib. Restano **PROBABLE-by-citation**: la
  dipendenza logica è esplicita nel paper e la catena è corretta.
- **La costruzione sui primi veri** (`xᵢ` primi > 10 con `T_i ∈ {1,4,7}`/`{2,5,8}`):
  il teorema è enunciato per successioni arbitorie in classe fissa mod 3
  (Remark 4), che è esattamente la portata della dimostrazione del paper.
  L'istanza "primi" richiede solo `T_i(p) ≡ p [MOD 3]` (Lemma 3b), nessun
  deep input mancante.

### Verifica indipendente

Questa è una **seconda** formalizzazione indipendente: il deposito Zenodo del
paper dichiara che "the elementary statements were formalised in Lean 4, by an
independent reviewer", la nostra non dipende da quella.

## 2. Verifica del codice depositato (Zenodo 23839724)

| Controllo | Esito |
|---|---|
| `PREDICTION_DIGESTS.txt` vs `prediction_mod5.json`, `prediction_1e16.json` | **SHA-256 identici**, le predizioni blind-test sono effettivamente quelle congelate |
| `errors_v2.py` rieseguito | riproduce `results/errors_v2.json` con **max scarto relativo 5.6×10⁻¹²** su 1066 valori (rumore float numpy/scipy), chi² = 34.6 su 32 gdl, p = 0.346, come da abstract |
| Struttura deposit | coerente col README: mod3 (9 finestre 10⁶–10¹⁵), mod5 (8 finestre 10⁸–10¹⁶), protocollo blind-test in 6 passi |

## 3. Lineage documentale recuperata (riga Cristoni–Cristoni, senza Dorna)

| Data | Versione | Contenuto | File |
|---|---|---|---|
| dic 2022 | Congetture base (IT 7453951 / EN 7457617) | operatore `T_i`, `Cu = 9`, seme cicli {1,4,7}/{2,5,8} | già in archivio |
| 2024-05-28 | **V2** (11372249) | congettura + Tabella 1 | `V2_2024-05-28.pdf/.txt` |
| 2024-06-01 | **V3 IT** (11408729) / **V3 EN** (11410597) | congettura + Tabelle 1-2, osservazione su somme fra nodi, **stessa Tabella 1 di V4** | `V3_it_2024-06-01.pdf/.txt`, `V3_en_2024-06-01.pdf/.txt` |
| 2026-10-16 | **V4** (23421625) | dimostrazioni elementari complete + gap mod 18 | `23421625.pdf/.txt` (già in archivio) |

Nota: V3 (2024) è **congettura senza prove**; V4 (2026) fornisce le dimostrazioni.
I nodi delle tabelle 2024 (`i ≡ 1` e `i ≡ 2 mod 3`) sono esattamente il pattern
che il Teorema 2 dimostra, coerenza empirica preesistente alla prova.

Osservazione onesta: le tabelle usano un **sottoinsieme** dei primi del gruppo
(es. saltano 101, 107, 113, 127, 167 nel gruppo 2), probabilmente per la
condizione aggiuntiva `j` dell'enunciato della congettura o per illustrazione.
Non incide sui teoremi (enunciati per successioni arbitrarie in classe mod 3).

## 4. Classificazione finale

- **CERTAIN** (kernel-verified): Lemma 3, Theorem 2, Remark 5, Corollary 6,
  Prop 7(a)+(b), tutti gli enunciati elementari del paper.
- **PROBABLE-by-citation**: Theorem 8, Remark 9 (dipendenza da Shiu).
- **CERTAIN** (riproducibilità): digest predizioni + errors_v2.
- **Osservazione**: tabelle campione = sottoinsieme dei primi del gruppo.
