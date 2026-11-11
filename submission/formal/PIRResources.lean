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
