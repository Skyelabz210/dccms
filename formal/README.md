# `formal/`: machine-checked proofs

Updated 16 December 2026.

## `k-elimination-lean4/`: the K-Elimination identity

Lean 4 (toolchain pin `v4.27.0-rc1`) with a Coq cross-check, imported on
17 June 2026 (`2422c4b`). The identity, for gcd(M, A) = 1 and X in [0, M·A):

```
k = (v_A − v_M) · M⁻¹ (mod A)
```

where `v_M = X mod M`, `v_A = X mod A`, and `k = ⌊X/M⌋` is the lap count. In the
form the current reading uses: a value is r + M·K with K = (s − r)·u mod A and
u = M⁻¹ mod A. The lap count is read from two residues by one subtraction and
one multiplication, without forming the value.

| System | Declarations in the sources (counted 16 Dec 2026) | `sorry` / admits | axioms |
|---|---|---|---|
| Lean 4 | 39 theorems: 36 in `KElimination.lean`, 3 in `KElimination/Basic.lean` | 0 | 0 declared |
| Coq | 11: 7 lemmas, 3 theorems, 1 corollary in `coq/K_Elimination.v` (its own footer: "11/11 lemmas, no admits/axioms") | 0 | 0 |

The 17 June import stated 27 Lean theorems and 10 Coq lemmas; the counts above
are of the sources as they stand. Neither was compiled on 16 December 2026 (no
Lean or Coq toolchain in that environment); rebuild with `lake build` and
`coqc coq/K_Elimination.v`. The core lemma `key_congruence`
(`v_A ≡ v_M + k·M (mod A)`) and `fundamental` (`X = v_M + k·M`) are present.
The later Lean declarations (`residue_winding_unique`,
`transduction_preserves_value`, `phase_differential_recovers_winding`, …) carry
the winding and transduction forms.

### Scope

- **The proof covers the identity.** It is a number-theoretic result and stands
  on its own.
- **Where it comes from, and where the codex performs it.** His statement of
  16 December 2026: "K elimination came from the Codex? That's where I found it
  or that's where the Agent that I was working with where I had them mining data
  mining techniques and it fell out." The current reading records the six kinds
  of place where the codex itself performs the step (reading §12, sites K1–K6),
  with the codex's own moduli 13 and 20 and u = 2 as the base case:
  [`../research/dresden_theory_of_one_reading/READING.md`](../research/dresden_theory_of_one_reading/READING.md).
- **Words.** The package's own files (`README.md`, `FAQ.md`, `docs/`) are kept
  as imported and speak of "RNS" and "reconstruction". In this repository the
  system is CRAM, and under A2 the number is derived through K-Elimination and a
  modular subtraction, with no Garner or mixed-radix step.

### Excluded from import

- **Compiled outputs** (`*.vo/.vok/.vos/.glob`, caches): stripped.
- **`docs/dist/` (MANA FHE benchmark):** removed on 17 June 2026 (`d8fbb43`). Its
  own `README.txt` states it is a separate, proprietary artifact ("All Rights
  Reserved", redistribution prohibited), distinct from the MIT-licensed
  K-Elimination theorem.
