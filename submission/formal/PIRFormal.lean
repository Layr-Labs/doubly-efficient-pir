module
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.RingTheory.Binomial
public import Mathlib.Data.Nat.Choose.Central
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
@[expose] public section
open scoped BigOperators
open Finset
namespace PIRFormal
set_option exponentiation.threshold 1024
lemma choose_step (r : ℚ) (n : ℕ) :
  ((n + 1 : ℕ) : ℚ) * Ring.choose r (n + 1) =
   (r - n) * Ring.choose r n := by
 have h := Ring.choose_smul_choose r (n := n + 1) (k := n) (Nat.le_succ n)
 simpa only [Nat.choose_succ_self_right, nsmul_eq_mul, Nat.add_sub_cancel_left,
  Ring.choose_one_right, mul_comm] using h
theorem choose_neg_half (n : ℕ) :
  Ring.choose (-1 / 2 : ℚ) n =
   (-1 : ℚ) ^ n * (Nat.centralBinom n : ℚ) / (4 : ℚ) ^ n := by
 induction n with
 | zero => norm_num [Ring.choose_zero_right]
 | succ n ih =>
  have hc : ((n + 1 : ℕ) : ℚ) * (Nat.centralBinom (n + 1) : ℚ) =
    2 * (2 * (n : ℚ) + 1) * (Nat.centralBinom n : ℚ) := by
   exact_mod_cast Nat.succ_mul_centralBinom_succ n
  have hn : ((n + 1 : ℕ) : ℚ) ≠ 0 := by
   exact_mod_cast Nat.succ_ne_zero n
  apply (mul_left_cancel₀ hn)
  rw [choose_step, ih]
  simp only [pow_succ, Nat.cast_add, Nat.cast_one]
  field_simp
  norm_num only [Nat.cast_add, Nat.cast_one] at hc
  nlinarith [hc]
theorem half_shift_choose (k l : ℕ) :
  Ring.choose ((k : ℚ) - 1 / 2) l =
   ∑ ij ∈ Finset.antidiagonal l,
    (k.choose ij.1 : ℚ) *
     ((-1 : ℚ) ^ ij.2 * (Nat.centralBinom ij.2 : ℚ) / 4 ^ ij.2) := by
 have h := Ring.add_choose_eq (R := ℚ) (r := (k : ℚ)) (s := (-1 / 2 : ℚ))
  l (Commute.all _ _)
 have hhalf (n : ℕ) : Ring.choose (-(1 / 2 : ℚ)) n =
   (-1 : ℚ) ^ n * (Nat.centralBinom n : ℚ) / 4 ^ n := by
  simpa only [neg_div] using choose_neg_half n
 simpa only [sub_eq_add_neg, neg_div, Ring.choose_natCast, hhalf] using h
theorem half_shift_is_dyadic (k l : ℕ) :
  ∃ z : ℤ, (4 : ℚ) ^ l * Ring.choose ((k : ℚ) - 1 / 2) l = z := by
 refine ⟨∑ ij ∈ Finset.antidiagonal l,
  (-1 : ℤ) ^ ij.2 * 4 ^ ij.1 * (k.choose ij.1 : ℤ) * Nat.centralBinom ij.2, ?_⟩
 rw [half_shift_choose, Finset.mul_sum]
 push_cast
 apply Finset.sum_congr rfl
 intro ij hij
 have hs : ij.1 + ij.2 = l := Finset.mem_antidiagonal.mp hij
 rw [← hs, pow_add]
 field_simp
theorem product_choose (r : ℚ) (l : ℕ) :
  (∏ j ∈ Finset.range l, (1 - (r + 1) / ((j : ℚ) + 1))) =
   (-1 : ℚ) ^ l * Ring.choose r l := by
 induction l with
 | zero => simp
 | succ l ih =>
  rw [Finset.prod_range_succ, ih, pow_succ]
  have h := choose_step r l
  norm_num only [Nat.cast_add, Nat.cast_one] at h
  have hn : (l : ℚ) + 1 ≠ 0 := by positivity
  apply (mul_right_cancel₀ hn)
  field_simp
  nlinarith [h]
theorem decoder_product_is_dyadic (k l : ℕ) :
  ∃ z : ℤ, (4 : ℚ) ^ l *
   (∏ j ∈ Finset.range l, (1 - ((k : ℚ) + 1 / 2) / ((j : ℚ) + 1))) = z := by
 obtain ⟨z, hz⟩ := half_shift_is_dyadic k l
 refine ⟨(-1 : ℤ) ^ l * z, ?_⟩
 have hp := product_choose ((k : ℚ) - 1 / 2) l
 have he : (k : ℚ) - 1 / 2 + 1 = (k : ℚ) + 1 / 2 := by ring
 rw [he] at hp
 rw [hp]
 push_cast
 rw [← hz]
 ring
set_option maxRecDepth 10000 in
set_option maxHeartbeats 40000000 in
theorem entropy_certificate_positive :
  let a : ℚ := 7520430552529828574906441356056916836440843379523818538573180567 / 9269854968101831272075969142328821118659846194446517878133936074
  let ell : ℚ := 2 * ∑ j ∈ Finset.range 250,
   1 / (((2 * j + 1 : ℕ) : ℚ) * 2 ^ (2 * j + 1))
  let u : ℚ := 2 * ∑ j ∈ Finset.range 250,
   1 / (((2 * j + 1 : ℕ) : ℚ) * 3 ^ (2 * j + 1))
   + 18 / (501 * 3 ^ 501 * 8)
  ell - (4 / 3) * (2 - a) * u > 0 := by
 norm_num [Finset.sum_range_succ]
set_option maxRecDepth 10000 in
set_option maxHeartbeats 60000000 in
theorem entropy_log_ratio :
  (4 / 3 : ℝ) * (2 - 7520430552529828574906441356056916836440843379523818538573180567 / 9269854968101831272075969142328821118659846194446517878133936074) *
   Real.log 2 < Real.log 3 := by
 have h3 := Real.sum_range_le_log_div (x := (1 / 2 : ℝ)) (by norm_num) (by norm_num) 250
 have h2 := Real.log_div_le_sum_range_add (x := (1 / 3 : ℝ)) (by norm_num) (by norm_num) 250
 norm_num [Finset.sum_range_succ] at h3 h2 ⊢
 linarith
theorem entropy_below_rational :
  (2 : ℝ) - (3 / 4) * (Real.log 3 / Real.log 2) <
   7520430552529828574906441356056916836440843379523818538573180567 / 9269854968101831272075969142328821118659846194446517878133936074 := by
 have hp : 0 < Real.log 2 := Real.log_pos (by norm_num)
 apply (mul_lt_mul_iff_left₀ hp).mp
 have he : (2 - (3 / 4) * (Real.log 3 / Real.log 2)) * Real.log 2 =
   2 * Real.log 2 - (3 / 4) * Real.log 3 := by
  field_simp
 rw [he]
 nlinarith [entropy_log_ratio]
theorem decoder_product_zero (m l : ℕ) (hm : 0 < m) (hl : m ≤ l) :
  (∏ j ∈ Finset.range l, (1 - (m : ℚ) / ((j : ℚ) + 1))) = 0 := by
 apply Finset.prod_eq_zero (Finset.mem_range.mpr (show m - 1 < l by omega))
 have he : ((m - 1 : ℕ) : ℚ) + 1 = (m : ℚ) := by
  exact_mod_cast Nat.sub_add_cancel hm
 rw [he]
 have hn : (m : ℚ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hm
 simp [hn]
theorem decoder_product_origin (l : ℕ) :
  (∏ j ∈ Finset.range l, (1 - (0 : ℚ) / ((j : ℚ) + 1))) = 1 := by simp
end PIRFormal
