/- Binomial-volume and asymptotic estimates; no algorithmic cost model. -/
module
public import PIRFormal
public import Mathlib.Data.Nat.Choose.Sum
public import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

@[expose] public section
open scoped BigOperators
open Finset Filter Asymptotics
namespace PIRGrowth

def volume (l : ℕ) : ℕ := ∑ j ∈ range (l+1), (4*l+3).choose j

theorem weighted_volume (l : ℕ) : volume l * 3^(3*l+3) ≤ 4^(4*l+3) := by
  have hsum : (4:ℕ)^(4*l+3) =
      ∑ j ∈ range (4*l+3+1), (4*l+3).choose j * 3^(4*l+3-j) := by
    simpa [mul_comm] using (add_pow (1:ℕ) 3 (4*l+3))
  rw [hsum, volume, sum_mul]
  apply le_trans (Finset.sum_le_sum ?_) (Finset.sum_le_sum_of_subset_of_nonneg ?_ ?_)
  · intro j hj
    have hj' : j ≤ l := by simpa using (Nat.le_of_lt_succ (mem_range.mp hj))
    apply Nat.mul_le_mul_left
    exact Nat.pow_le_pow_right (by omega) (by omega)
  · intro j hj
    exact mem_range.mpr (by have := mem_range.mp hj; omega)
  · intro j _ _
    exact Nat.zero_le _

noncomputable def gamma : ℝ := 2 - (3/4) * (Real.log 3 / Real.log 2)
noncomputable def exponent : ℝ := 81127812445913287 / 100000000000000000

theorem gamma_lt_exponent : gamma < exponent := PIRFormal.entropy_below_rational

theorem gamma_pos : 0 < gamma := by
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h3 : Real.log 3 < 2 * Real.log 2 := by
    have h := Real.log_lt_log (by norm_num : (0:ℝ)<3) (by norm_num : (3:ℝ)<4)
    have h4 : Real.log (4:ℝ) = 2 * Real.log 2 := by
      have h := Real.log_pow (2:ℝ) 2
      norm_num at h
      exact h
    linarith
  unfold gamma
  apply (mul_pos_iff_of_pos_right h2).mp
  field_simp
  nlinarith

theorem volume_real_bound (l : ℕ) :
    (volume l : ℝ) ≤ (64/27:ℝ) * (256/27:ℝ)^l := by
  have h : (volume l : ℝ) * (3:ℝ)^(3*l+3) ≤ (4:ℝ)^(4*l+3) := by
    exact_mod_cast weighted_volume l
  have h3 : (3:ℝ)^(3*l+3) = 27 * 27^l := by
    rw [pow_add, pow_mul]; norm_num; ring
  have h4 : (4:ℝ)^(4*l+3) = 64 * 256^l := by
    rw [pow_add, pow_mul]; norm_num; ring
  rw [h3,h4] at h
  rw [div_pow]
  have hp : (0:ℝ) < 27^l := by positivity
  apply (mul_le_mul_iff_left₀ hp).mp
  field_simp
  nlinarith

theorem base_rpow_gamma : (16:ℝ)^gamma = 256/27 := by
  have h2 : Real.log (2:ℝ) ≠ 0 := ne_of_gt (Real.log_pos (by norm_num))
  have h16 : Real.log (16:ℝ) = 4 * Real.log 2 := by
    have h := Real.log_pow (2:ℝ) 4
    norm_num at h
    exact h
  have h256 : Real.log (256:ℝ) = 8 * Real.log 2 := by
    have h := Real.log_pow (2:ℝ) 8
    norm_num at h
    exact h
  have h27 : Real.log (27:ℝ) = 3 * Real.log 3 := by
    have h := Real.log_pow (3:ℝ) 3
    norm_num at h
    exact h
  rw [Real.rpow_def_of_pos (by norm_num)]
  have he : Real.log 16 * gamma = Real.log (256/27:ℝ) := by
    rw [Real.log_div (by norm_num) (by norm_num), h256, h27, h16]
    unfold gamma
    field_simp
    ring
  rw [he, Real.exp_log (by norm_num)]

end PIRGrowth

namespace PIRGrowth

theorem volume_padding_bound (n l : ℕ) (hn : 0 < n)
    (hpad : 16^l ≤ 4*n) :
    (volume l : ℝ) ≤ ((64/27:ℝ) * (4:ℝ)^gamma) * (n:ℝ)^gamma := by
  have hbase : (256/27:ℝ)^l = ((16:ℝ)^l)^gamma := by
    rw [← base_rpow_gamma, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num),
      mul_comm gamma, Real.rpow_mul (by norm_num), Real.rpow_natCast]
  calc
    (volume l : ℝ) ≤ (64/27:ℝ)*(256/27:ℝ)^l := volume_real_bound l
    _ = (64/27:ℝ)*((16:ℝ)^l)^gamma := by rw [hbase]
    _ ≤ (64/27:ℝ)*((4:ℝ)*(n:ℝ))^gamma := by
      gcongr
      · exact le_of_lt gamma_pos
      · exact_mod_cast hpad
    _ = ((64/27:ℝ) * (4:ℝ)^gamma) * (n:ℝ)^gamma := by
      rw [Real.mul_rpow (by norm_num) (by positivity)]
      ring

theorem logarithms_absorbed (b : ℝ) :
    (fun x : ℝ => Real.log x ^ b) =o[atTop] fun x => x^(exponent-gamma) :=
  isLittleO_log_rpow_rpow_atTop b (sub_pos.mpr gamma_lt_exponent)

end PIRGrowth

namespace PIRGrowth

lemma padding_exists (n : ℕ) : ∃ l : ℕ, n ≤ 4*16^l := by
  refine ⟨n, ?_⟩
  have h : n < 2^n := Nat.lt_two_pow_self
  have h' : (2:ℕ)^n ≤ 16^n := Nat.pow_le_pow_left (by omega) n
  omega

def block_count (n : ℕ) : ℕ := Nat.find (padding_exists n)

theorem padding_covers (n : ℕ) : n ≤ 4*16^(block_count n) := Nat.find_spec (padding_exists n)

theorem padding_upper (n : ℕ) (hn : 0<n) : 16^(block_count n) ≤ 4*n := by
  generalize he : block_count n = l
  cases l with
  | zero => simp; omega
  | succ l =>
    have hm : ¬ n ≤ 4*16^l := Nat.find_min (padding_exists n) (by change l < block_count n; omega)
    rw [pow_succ]
    omega

theorem actual_volume_bound (n : ℕ) (hn : 0<n) :
    (volume (block_count n) : ℝ) ≤
      ((64/27:ℝ) * (4:ℝ)^gamma) * (n:ℝ)^gamma :=
  volume_padding_bound n (block_count n) hn (padding_upper n hn)

end PIRGrowth

namespace PIRGrowth

theorem actual_volume_isBigO :
    (fun n : ℕ => (volume (block_count n) : ℝ)) =O[atTop]
      (fun n => (n:ℝ)^gamma) := by
  apply Asymptotics.IsBigO.of_bound ((64/27:ℝ) * (4:ℝ)^gamma)
  filter_upwards [eventually_gt_atTop 0] with n hn
  rw [Real.norm_of_nonneg (by positivity), Real.norm_of_nonneg (by positivity)]
  exact actual_volume_bound n hn

theorem polynomial_logs_absorbed (b : ℝ) :
    (fun n : ℕ => (volume (block_count n) : ℝ) * (Real.log n)^b)
      =O[atTop] (fun n => (n:ℝ)^exponent) := by
  have hlog : (fun n : ℕ => (Real.log n)^b) =O[atTop]
      (fun n => (n:ℝ)^(exponent-gamma)) :=
    (logarithms_absorbed b).isBigO.comp_tendsto tendsto_natCast_atTop_atTop
  have h := actual_volume_isBigO.mul hlog
  apply h.congr_right
  intro n
  rw [← Real.rpow_add' (Nat.cast_nonneg n) (by
    have he : gamma + (exponent-gamma) = exponent := by ring
    rw [he]; unfold exponent; norm_num)]
  congr 1
  ring

end PIRGrowth

namespace PIRGrowth

def dimension (n : ℕ) : ℕ := 4*block_count n+2

theorem dimension_le_log (n : ℕ) (hn : 2 ≤ n) :
    (dimension n : ℝ) ≤ (5/Real.log 2) * Real.log n := by
  have hp : (0:ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  have hn' : (0:ℝ) < n := by exact_mod_cast (show 0<n by omega)
  have hpad : (4:ℝ) * (16:ℝ)^(block_count n) ≤ 16*(n:ℝ) := by
    exact_mod_cast (show 4*16^(block_count n) ≤ 16*n by
      have h := padding_upper n (by omega); omega)
  have h := Real.log_le_log (by positivity) hpad
  have h4 : Real.log (4:ℝ) = 2*Real.log 2 := by
    have hh := Real.log_pow (2:ℝ) 2; norm_num at hh; exact hh
  have h16 : Real.log (16:ℝ) = 4*Real.log 2 := by
    have hh := Real.log_pow (2:ℝ) 4; norm_num at hh; exact hh
  rw [Real.log_mul (by norm_num) (by positivity),
    Real.log_mul (by norm_num) (ne_of_gt hn'), Real.log_pow, h4, h16] at h
  have hlog : Real.log 2 ≤ Real.log (n:ℝ) :=
    Real.log_le_log (by norm_num) (by exact_mod_cast hn)
  apply (mul_le_mul_iff_left₀ hp).mp
  unfold dimension
  push_cast
  field_simp
  nlinarith

end PIRGrowth

namespace PIRGrowth

theorem dimension_isBigO : (fun n : ℕ => (dimension n : ℝ)) =O[atTop]
    (fun n => Real.log (n:ℝ)) := by
  apply Asymptotics.IsBigO.of_bound (5/Real.log 2)
  filter_upwards [eventually_ge_atTop 2] with n hn
  rw [Real.norm_of_nonneg (by positivity), Real.norm_of_nonneg
    (Real.log_nonneg (by exact_mod_cast (show 1≤n by omega)))]
  exact dimension_le_log n hn

theorem dimension_polynomial_absorbed (b : ℕ) :
    (fun n : ℕ => (volume (block_count n) : ℝ) * (dimension n : ℝ)^b)
      =O[atTop] (fun n => (n:ℝ)^exponent) := by
  have h := (Asymptotics.isBigO_refl (fun n : ℕ =>
    (volume (block_count n) : ℝ)) atTop).mul (dimension_isBigO.pow b)
  have hp : (fun n : ℕ => (volume (block_count n) : ℝ) * (Real.log n)^b)
      =O[atTop] (fun n => (n:ℝ)^exponent) := by
    simpa only [Real.rpow_natCast] using polynomial_logs_absorbed (b:ℝ)
  exact h.trans hp

end PIRGrowth

namespace PIRGrowth

theorem volume_pos (l : ℕ) : 1 ≤ volume l := by
  have h := Finset.single_le_sum (f := fun j => (4*l+3).choose j)
    (fun j _ => Nat.zero_le _) (show 0 ∈ range (l+1) by simp)
  simpa [volume] using h

theorem pure_dimension_polynomial (b : ℕ) :
    (fun n : ℕ => (dimension n : ℝ)^b) =O[atTop]
      (fun n => (n:ℝ)^exponent) := by
  have h : (fun n : ℕ => (dimension n : ℝ)^b) =O[atTop]
      (fun n => (volume (block_count n) : ℝ) * (dimension n : ℝ)^b) := by
    apply Asymptotics.IsBigO.of_bound 1
    filter_upwards [] with n
    rw [Real.norm_of_nonneg (by positivity), Real.norm_of_nonneg (by positivity), one_mul]
    have hv : (1:ℝ) ≤ volume (block_count n) := by exact_mod_cast volume_pos (block_count n)
    nlinarith [pow_nonneg (Nat.cast_nonneg (dimension n) : (0:ℝ) ≤ dimension n) b]
  exact h.trans (dimension_polynomial_absorbed b)

end PIRGrowth
