/- Symmetric integer Walsh sums and the finite coefficient generator. -/
module
public import PIRVolume
public import PIRStreaming
public import Mathlib.Algebra.Polynomial.Coeff

@[expose] public section
open scoped BigOperators
open Finset Polynomial
open PIRQuadratic PIRSupport PIRReduction
namespace PIRKrawtchouk

def splitVector (n : ℕ) : (Fin (n + 1) → Bit) ≃ Bit × (Fin n → Bit) where
  toFun v := (v 0, fun i => v i.succ)
  invFun p := Fin.cons p.1 p.2
  left_inv v := by funext i; exact Fin.cases (by simp) (fun j => by simp) i
  right_inv p := by simp

theorem zsign_add (a b : Bit) : zsign (a + b) = zsign a * zsign b := by
  fin_cases a <;> fin_cases b <;> decide

noncomputable def characterPolynomial {n : ℕ} (u : Fin n → Bit) : Polynomial ℤ :=
  ∑ v : Fin n → Bit, C (zsign (dot u v)) * X ^ weight v

theorem sum_bit_poly (g : Bit → Polynomial ℤ) : ∑ x, g x = g 0 + g 1 := by
  have hu : (Finset.univ : Finset Bit) = {0, 1} := by decide
  rw [hu]
  simp

theorem characterPolynomial_succ {n : ℕ} (u : Fin (n + 1) → Bit) :
    characterPolynomial u =
      (1 + C (zsign (u 0)) * X) * characterPolynomial (fun i => u i.succ) := by
  unfold characterPolynomial
  have hs := Fintype.sum_equiv (splitVector n)
    (fun v => C (zsign (dot u v)) * X ^ weight v)
    (fun p => C (zsign (dot u (Fin.cons p.1 p.2))) * X ^ weight (Fin.cons p.1 p.2))
    (fun v => by
      have hv : Fin.cons (v 0) (fun i => v i.succ) = v := by
        funext j
        exact Fin.cases (by simp) (fun k => by simp) j
      change C (zsign (dot u v)) * X ^ weight v =
        C (zsign (dot u (Fin.cons (v 0) (fun i => v i.succ)))) *
          X ^ weight (Fin.cons (v 0) (fun i => v i.succ))
      rw [hv])
  rw [hs, Fintype.sum_prod_type, sum_bit_poly]
  simp only [Fin.cons_zero, Fin.cons_succ, dot, weight, mul_zero, mul_one,
    zero_add, zsign_add, ZMod.val_zero, ZMod.val_one_eq_one_mod,
    show 1 % 2 = 1 by decide, map_mul, pow_add, pow_one]
  rw [add_mul, one_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro v hv
  ring

theorem characterPolynomial_factor {n : ℕ} (u : Fin n → Bit) :
    characterPolynomial u = (1 + X) ^ (n - weight u) * (1 - X) ^ weight u := by
  induction n with
  | zero => simp [characterPolynomial, dot, weight, zsign]
  | succ n ih =>
    rw [characterPolynomial_succ, ih]
    have hw := weight_le (fun j : Fin n => u j.succ)
    have hu : u 0 = 0 ∨ u 0 = 1 := (by decide : ∀ b : Bit, b = 0 ∨ b = 1) (u 0)
    rcases hu with h | h
    · have hs : n + 1 - weight (fun j : Fin n => u j.succ) =
          (n - weight (fun j : Fin n => u j.succ)) + 1 := by omega
      simp only [weight, h, ZMod.val_zero, zero_add, zsign, ite_true,
        C_1, one_mul]
      rw [hs, pow_succ]
      ring
    · have ho : (1 : Bit).val = 1 := by decide
      have hz : (1 : Bit) ≠ 0 := by decide
      simp only [weight, h, ho, zsign, ite_eq_right hz, C_neg, C_1,
        pow_add, pow_one]
      rw [show n + 1 - (1 + weight (fun j : Fin n => u j.succ)) =
        n - weight (fun j : Fin n => u j.succ) by omega]
      ring

theorem coeff_linear_power (a : ℤ) (n k : ℕ) :
    ((1 + C a * X) ^ n : Polynomial ℤ).coeff k = a^k * (n.choose k : ℤ) := by
  have he : (1 + C a * X)^n =
      ∑ j ∈ Finset.range (n + 1), C (a^j * (n.choose j : ℤ)) * X^j := by
    rw [add_comm 1 (C a * X), add_pow]
    apply Finset.sum_congr rfl
    intro j hj
    simp only [mul_pow, one_pow, mul_one, ← C_pow, ← C_eq_natCast]
    rw [C_mul]
    ring
  rw [he, finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  by_cases hk : k ≤ n
  · simp [show k < n + 1 by omega]
  · have hz : n.choose k = 0 := Nat.choose_eq_zero_of_lt (by omega)
    simp [show ¬ k < n + 1 by omega, hz]

def kernel (n t j : ℕ) : ℤ :=
  ∑ ab ∈ Finset.antidiagonal j,
    (-1 : ℤ)^ab.1 * (t.choose ab.1 : ℤ) * ((n-t).choose ab.2 : ℤ)

theorem coeff_one_sub_X_power (n k : ℕ) :
    ((1-X)^n : Polynomial ℤ).coeff k = (-1 : ℤ)^k * (n.choose k : ℤ) := by
  have he : (1 + C (-1 : ℤ) * X : Polynomial ℤ) = 1-X := by simp; ring
  rw [← he]
  exact coeff_linear_power (-1) n k

theorem characterPolynomial_coeff {n : ℕ} (u : Fin n → Bit) (j : ℕ) :
    (characterPolynomial u).coeff j = kernel n (weight u) j := by
  rw [characterPolynomial_factor, mul_comm, coeff_mul]
  unfold kernel
  apply Finset.sum_congr rfl
  intro ab hab
  rw [coeff_one_add_X_pow, coeff_one_sub_X_power]

theorem shell_sum {n : ℕ} (u : Fin n → Bit) (j : ℕ) :
    ∑ v ∈ Finset.univ.filter (fun v : Fin n → Bit => weight v = j),
      zsign (dot u v) = kernel n (weight u) j := by
  have h := characterPolynomial_coeff u j
  simpa [characterPolynomial, finsetSum_coeff, coeff_C_mul_X_pow,
    Finset.sum_filter, eq_comm] using h

theorem kernel_range (n t j : ℕ) :
    kernel n t j = ∑ h ∈ Finset.range (j + 1),
      (-1 : ℤ)^h * (t.choose h : ℤ) * ((n-t).choose (j-h) : ℤ) := by
  unfold kernel
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]

theorem weighted_sum {n : ℕ} (H : ℕ → ℤ) (u : Fin n → Bit) :
    ∑ v : Fin n → Bit, H (weight v) * zsign (dot u v) =
      ∑ j ∈ Finset.range (n + 1), H j * kernel n (weight u) j := by
  have hf : ∀ v ∈ (Finset.univ : Finset (Fin n → Bit)),
      weight v ∈ Finset.range (n + 1) := by
    intro v hv
    rw [Finset.mem_range]
    have hw := weight_le v
    omega
  rw [← Finset.sum_fiberwise_of_maps_to hf (fun v => H (weight v) * zsign (dot u v))]
  apply Finset.sum_congr rfl
  intro j hj
  calc
    (∑ v ∈ Finset.univ.filter (fun v : Fin n → Bit => weight v = j),
        H (weight v) * zsign (dot u v)) =
        H j * ∑ v ∈ Finset.univ.filter (fun v : Fin n → Bit => weight v = j),
          zsign (dot u v) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro v hv
      rw [(Finset.mem_filter.mp hv).2]
    _ = H j * kernel n (weight u) j := by rw [shell_sum]

theorem numerator_by_weight (l : ℕ) (u : Fin (4*l+2) → Bit) :
    numerator l u = ∑ j ∈ Finset.range (4*l+3),
      PIRConcrete.integer_lift l j * kernel (4*l+2) (weight u) j := by
  simpa [numerator] using weighted_sum (PIRConcrete.integer_lift l) u

theorem concrete_coefficient_formula (l : ℕ) (u : Fin (4*l+2) → Bit) :
    ordinary_fourier (PIRConcrete.field_decoder l) u =
      (Fintype.card (Fin (4*l+2) → Bit) : ZMod 3)⁻¹ * ((4 : ZMod 3)^l)⁻¹ *
        ∑ j ∈ Finset.range (4*l+3),
          (PIRConcrete.integer_lift l j : ZMod 3) *
          (kernel (4*l+2) (weight u) j : ZMod 3) := by
  rw [coefficient_formula, numerator_by_weight]
  push_cast
  rfl

noncomputable def kernelPolynomial (n t : ℕ) : Polynomial ℤ :=
  (1-X)^t * (1+X)^(n-t)

theorem kernelPolynomial_coeff (n t j : ℕ) :
    (kernelPolynomial n t).coeff j = kernel n t j := by
  unfold kernelPolynomial kernel
  rw [coeff_mul]
  apply Finset.sum_congr rfl
  intro ab hab
  rw [coeff_one_sub_X_power, coeff_one_add_X_pow]

theorem kernel_zero (n t : ℕ) : kernel n t 0 = 1 := by
  simp [kernel]

theorem kernel_at_zero (n j : ℕ) : kernel n 0 j = (n.choose j : ℤ) := by
  rw [← kernelPolynomial_coeff]
  simp only [kernelPolynomial, pow_zero, one_mul, Nat.sub_zero]
  exact coeff_one_add_X_pow ℤ n j

theorem kernel_step (n t j : ℕ) (ht : t < n) :
    kernel n (t+1) (j+1) + kernel n (t+1) j =
      kernel n t (j+1) - kernel n t j := by
  have hp : (1+X) * kernelPolynomial n (t+1) =
      (1-X) * kernelPolynomial n t := by
    unfold kernelPolynomial
    rw [show n-t = (n-(t+1))+1 by omega]
    rw [pow_succ, pow_succ]
    ring
  have hc := congrArg (fun p : Polynomial ℤ => p.coeff (j+1)) hp
  simpa only [add_mul, sub_mul, one_mul, coeff_add, coeff_sub, coeff_X_mul,
    kernelPolynomial_coeff] using hc

def nextRow {R : Type*} [Ring R] (old : ℕ → R) : ℕ → R
  | 0 => 1
  | j + 1 => old (j+1) - old j - nextRow old j

theorem nextRow_integer_spec (n t j : ℕ) (ht : t < n) :
    nextRow (kernel n t) j = kernel n (t+1) j := by
  induction j with
  | zero => simp [nextRow, kernel_zero]
  | succ j ih =>
    rw [nextRow, ih]
    exact (eq_sub_of_add_eq (kernel_step n t j ht)).symm

theorem nextRow_field_spec (n t j : ℕ) (ht : t < n) :
    nextRow (fun k => (kernel n t k : ZMod 3)) j =
      (kernel n (t+1) j : ZMod 3) := by
  induction j with
  | zero => simp [nextRow, kernel_zero]
  | succ j ih =>
    rw [nextRow, ih]
    have h : (kernel n (t+1) (j+1) : ZMod 3) + (kernel n (t+1) j : ZMod 3) =
        (kernel n t (j+1) : ZMod 3) - (kernel n t j : ZMod 3) := by
      have hh := congrArg (fun z : ℤ => (z : ZMod 3)) (kernel_step n t j ht)
      push_cast at hh
      exact hh
    exact (eq_sub_of_add_eq h).symm

end PIRKrawtchouk
