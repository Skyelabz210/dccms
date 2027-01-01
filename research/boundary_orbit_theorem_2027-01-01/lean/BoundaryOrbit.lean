/-
  Boundary orbit projection theorem: Lean 4 statement.
  NOT COMPILED: no Lean toolchain is installed in this workspace (the audit of 1 Jan 2027 records the same;
  Lean 4.27.0-rc1 with Mathlib is the toolchain named in PR 40's RESUME.md). The two algebraic lemmas are closed by
  `ring`; the projection theorem is stated with its hypotheses and left as `sorry` until it is checked against Mathlib.
  Written by Claude, 1 Jan 2027, from THEOREM.md in this folder.
-/
import Mathlib

namespace BoundaryOrbit

/-- The star of the Theory of the One record: x ⋆ y = x + y + x y. -/
def star (x y : ℤ) : ℤ := x + y + x * y

/-- The boundary sequence B_k = M^k - 1. -/
def B (M : ℤ) (k : ℕ) : ℤ := M ^ k - 1

/-- Lemma 1: 1 + (x ⋆ y) = (1 + x)(1 + y). -/
theorem one_add_star (x y : ℤ) : 1 + star x y = (1 + x) * (1 + y) := by
  unfold star; ring

/-- Lemma 1, the homomorphism: B_(a+b) = B_a ⋆ B_b. -/
theorem B_add (M : ℤ) (a b : ℕ) : B M (a + b) = star (B M a) (B M b) := by
  unfold B star; ring

/-- Lemma 2: the winding of B_(k+1) over M is B_k, at the seat M - 1. -/
theorem B_succ (M : ℤ) (k : ℕ) : B M (k + 1) = (M - 1) + M * B M k := by
  unfold B; ring

/-- The projection theorem. R = Rm * Rc with Rm on the primes of M (Rm ∣ M^s for some s) and Rc prime to M.
    τ = least k with Rm ∣ M^k, T = order of M in (ZMod Rc)ˣ (1 when Rc = 1).
    (i) for i < j: M^i = M^j in ZMod R iff τ ≤ i and T ∣ j - i;  (ii) the image of k ↦ M^k - 1 in ZMod R has τ + T points. -/
theorem projection (M : ℕ) (Rm Rc : ℕ) (hRm : 0 < Rm) (hRc : 0 < Rc)
    (hcop : Nat.Coprime Rm Rc) (hM : ∃ s, Rm ∣ M ^ s) (hc : Nat.Coprime Rc M) :
    let τ := Nat.find hM
    let T := orderOf (M : ZMod Rc)
    (∀ i j : ℕ, i < j → (((M : ZMod (Rm * Rc)) ^ i = (M : ZMod (Rm * Rc)) ^ j) ↔ (τ ≤ i ∧ T ∣ j - i))) ∧
    (Set.range (fun k : ℕ => ((M : ZMod (Rm * Rc)) ^ k - 1))).ncard = τ + T := by
  sorry

end BoundaryOrbit
