/- Big-O estimates for explicit cardinality/cost expressions; algorithm execution costs remain written. -/
module
public import PIRGrowth
public import PIRVolume

@[expose] public section
open scoped BigOperators
open Finset Filter Asymptotics
open PIRGrowth PIRReduction PIRVolume
namespace PIRResources

def queries (n : ℕ) : ℕ := (offsets (block_count n)).card

theorem query_volume_bound (n : ℕ) : queries n ≤ volume (block_count n) :=
  offsets_card_bound (block_count n)

theorem query_polynomial_work (b : ℕ) :
    (fun n : ℕ => (queries n : ℝ) * (dimension n : ℝ)^b)
      =O[atTop] (fun n => (n:ℝ)^exponent) := by
  have h : (fun n : ℕ => (queries n : ℝ) * (dimension n : ℝ)^b)
      =O[atTop] (fun n => (volume (block_count n) : ℝ) * (dimension n : ℝ)^b) := by
    apply Asymptotics.IsBigO.of_bound 1
    filter_upwards [] with n
    rw [Real.norm_of_nonneg (by positivity), Real.norm_of_nonneg (by positivity), one_mul]
    gcongr
    exact_mod_cast query_volume_bound n
  exact h.trans (dimension_polynomial_absorbed b)

theorem probes_bound : (fun n : ℕ => (4 * queries n : ℝ)) =O[atTop]
    (fun n => (n:ℝ)^exponent) := by
  have h : (fun n : ℕ => (queries n : ℝ)) =O[atTop]
      (fun n => (n:ℝ)^exponent) := by simpa using query_polynomial_work 0
  exact h.const_mul_left 4

end PIRResources

namespace PIRResources

def table_cells (n : ℕ) : ℕ := 4*16^(block_count n)

theorem table_cells_bound (n : ℕ) (hn : 0<n) : table_cells n ≤ 16*n := by
  have h := padding_upper n hn
  unfold table_cells
  omega

theorem table_cells_isBigO : (fun n : ℕ => (table_cells n : ℝ)) =O[atTop]
    (fun n => (n:ℝ)) := by
  apply Asymptotics.IsBigO.of_bound 16
  filter_upwards [eventually_gt_atTop 0] with n hn
  rw [Real.norm_of_nonneg (by positivity), Real.norm_of_nonneg (by positivity)]
  exact_mod_cast table_cells_bound n hn

theorem setup_expression_bound :
    (fun n : ℕ => (table_cells n : ℝ) * (dimension n : ℝ)^2) =O[atTop]
      (fun n => (n:ℝ) * (Real.log n)^2) :=
  table_cells_isBigO.mul (dimension_isBigO.pow 2)

theorem storage_expression_bound :
    (fun n : ℕ => 2*(table_cells n : ℝ) + (dimension n : ℝ)) =O[atTop]
      (fun n => (n:ℝ)) := by
  have hlog : (fun n : ℕ => Real.log (n:ℝ)) =O[atTop] (fun n => (n:ℝ)) :=
    Real.isLittleO_log_id_atTop.isBigO.comp_tendsto tendsto_natCast_atTop_atTop
  exact (table_cells_isBigO.const_mul_left 2).add (dimension_isBigO.trans hlog)

theorem communication_expression_bound :
    (fun n : ℕ => 4*(queries n : ℝ) + 2*(dimension n : ℝ)) =O[atTop]
      (fun n => (n:ℝ)^exponent) := by
  have hd : (fun n : ℕ => (dimension n : ℝ)) =O[atTop]
      (fun n => (n:ℝ)^exponent) := by simpa using pure_dimension_polynomial 1
  exact probes_bound.add (hd.const_mul_left 2)

theorem work_expression_bound (b k : ℕ) :
    (fun n : ℕ => (queries n : ℝ)*(dimension n : ℝ)^b + (dimension n : ℝ)^k)
      =O[atTop] (fun n => (n:ℝ)^exponent) :=
  (query_polynomial_work b).add (pure_dimension_polynomial k)

end PIRResources

namespace PIRResources

theorem streaming_setup_surrogate_bound :
    (fun n : ℕ => (table_cells n : ℝ) * (dimension n : ℝ)^(3/2:ℝ)) =O[atTop]
      (fun n => (n:ℝ) * (Real.log n)^(3/2:ℝ)) := by
  have hlog : 0 ≤ᶠ[atTop] (fun n : ℕ => Real.log (n:ℝ)) := by
    filter_upwards [eventually_ge_atTop 1] with n hn
    exact Real.log_nonneg (by exact_mod_cast hn)
  exact table_cells_isBigO.mul
    (Asymptotics.IsBigO.rpow (by norm_num : (0:ℝ) ≤ 3/2) hlog dimension_isBigO)

theorem dimension_log_bound (n : ℕ) :
    Real.log ((dimension n : ℝ)+2) ≤ 4*(dimension n : ℝ)^(1/2:ℝ) := by
  have hd : (2:ℝ) ≤ dimension n := by
    unfold dimension
    push_cast
    have h := Nat.cast_nonneg (block_count n) (α := ℝ); linarith
  have hlog := Real.log_le_rpow_div
    (by positivity : (0:ℝ) ≤ (dimension n : ℝ)+2)
    (by norm_num : (0:ℝ)<1/2)
  have hsqrt : (2:ℝ)^(1/2:ℝ) ≤ 2 := by
    have h := Real.rpow_le_rpow_of_exponent_le
      (by norm_num : (1:ℝ)≤2) (by norm_num : (1/2:ℝ)≤1)
    simpa using h
  calc
    Real.log ((dimension n : ℝ)+2) ≤ 2*((dimension n : ℝ)+2)^(1/2:ℝ) := by
      linarith
    _ ≤ 2*((2:ℝ)*(dimension n : ℝ))^(1/2:ℝ) := by gcongr; linarith
    _ = 2*((2:ℝ)^(1/2:ℝ)*(dimension n : ℝ)^(1/2:ℝ)) := by
      rw [Real.mul_rpow (by norm_num) (by positivity)]
    _ ≤ 4*(dimension n : ℝ)^(1/2:ℝ) := by
      nlinarith [Real.rpow_nonneg (by positivity : (0:ℝ)≤dimension n) (1/2:ℝ)]

theorem streaming_setup_expression_bound :
    (fun n : ℕ => (table_cells n : ℝ)*(dimension n : ℝ)*
      Real.log ((dimension n : ℝ)+2)) =O[atTop]
      (fun n => (n:ℝ)*(Real.log n)^(3/2:ℝ)) := by
  have h : (fun n : ℕ => (table_cells n : ℝ)*(dimension n : ℝ)*
      Real.log ((dimension n : ℝ)+2)) =O[atTop]
      (fun n => (table_cells n : ℝ)*(dimension n : ℝ)^(3/2:ℝ)) := by
    apply Asymptotics.IsBigO.of_bound 4
    filter_upwards [] with n
    have hd : (0:ℝ)<dimension n := by unfold dimension; push_cast; positivity
    rw [Real.norm_of_nonneg (by
      have := Real.log_nonneg (by linarith : (1:ℝ)≤(dimension n : ℝ)+2)
      positivity), Real.norm_of_nonneg (by positivity)]
    have hp : (dimension n : ℝ)^(3/2:ℝ) =
        (dimension n : ℝ)*(dimension n : ℝ)^(1/2:ℝ) := by
      rw [show (3/2:ℝ)=1+1/2 by norm_num, Real.rpow_add hd, Real.rpow_one]
    rw [hp]
    nlinarith [mul_le_mul_of_nonneg_left (dimension_log_bound n)
      (show (0:ℝ)≤(table_cells n : ℝ)*(dimension n : ℝ) by positivity)]
  exact h.trans streaming_setup_surrogate_bound

end PIRResources

namespace PIRResources

/-- Every fixed positive logarithmic slack suffices for the same setup algorithm. -/
theorem dimension_log_slack (e : ℝ) (he : 0 < e) (he1 : e ≤ 1) (n : ℕ) :
    Real.log ((dimension n : ℝ)+2) ≤ (2/e)*(dimension n : ℝ)^e := by
  have hd : (2:ℝ) ≤ dimension n := by
    unfold dimension
    push_cast
    have h := Nat.cast_nonneg (block_count n) (α := ℝ); linarith
  have htwo : (2:ℝ)^e ≤ 2 := by
    simpa using Real.rpow_le_rpow_of_exponent_le (by norm_num : (1:ℝ)≤2) he1
  calc
    Real.log ((dimension n : ℝ)+2) ≤ ((dimension n : ℝ)+2)^e / e :=
      Real.log_le_rpow_div (by positivity) he
    _ ≤ ((2:ℝ)*(dimension n : ℝ))^e / e := by gcongr; linarith
    _ = ((2:ℝ)^e * (dimension n : ℝ)^e) / e := by
      rw [Real.mul_rpow (by norm_num) (by positivity)]
    _ ≤ (2 * (dimension n : ℝ)^e) / e := by gcongr
    _ = (2/e)*(dimension n : ℝ)^e := by ring

theorem streaming_setup_fixed_slack (e : ℝ) (he : 0 < e) (he1 : e ≤ 1) :
    (fun n : ℕ => (table_cells n : ℝ)*(dimension n : ℝ)*
      Real.log ((dimension n : ℝ)+2)) =O[atTop]
      (fun n => (n:ℝ)*(Real.log n)^(1+e)) := by
  have hlog : 0 ≤ᶠ[atTop] (fun n : ℕ => Real.log (n:ℝ)) := by
    filter_upwards [eventually_ge_atTop 1] with n hn
    exact Real.log_nonneg (by exact_mod_cast hn)
  have hs : (fun n : ℕ => (table_cells n : ℝ)*(dimension n : ℝ)^(1+e)) =O[atTop]
      (fun n => (n:ℝ)*(Real.log n)^(1+e)) :=
    table_cells_isBigO.mul (Asymptotics.IsBigO.rpow (by linarith) hlog dimension_isBigO)
  have h : (fun n : ℕ => (table_cells n : ℝ)*(dimension n : ℝ)*
      Real.log ((dimension n : ℝ)+2)) =O[atTop]
      (fun n => (table_cells n : ℝ)*(dimension n : ℝ)^(1+e)) := by
    apply Asymptotics.IsBigO.of_bound (2/e)
    filter_upwards [] with n
    have hd : (0:ℝ)<dimension n := by unfold dimension; push_cast; positivity
    rw [Real.norm_of_nonneg (by
      have := Real.log_nonneg (by linarith : (1:ℝ)≤(dimension n : ℝ)+2)
      positivity), Real.norm_of_nonneg (by positivity)]
    rw [Real.rpow_add hd, Real.rpow_one]
    nlinarith [mul_le_mul_of_nonneg_left (dimension_log_slack e he he1 n)
      (show (0:ℝ)≤(table_cells n : ℝ)*(dimension n : ℝ) by positivity)]
  exact h.trans hs

end PIRResources
