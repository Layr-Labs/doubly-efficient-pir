/- Shared analytic work surrogate; concrete execution is a written proof. -/
module
public import PIRRadix
@[expose] public section
namespace PIRDense
theorem dense_work_bound :
    (fun n : ℕ => (PIRGrowth.volume (PIRGrowth.block_count n) : ℝ)*
      (PIRGrowth.dimension n : ℝ)^4+(PIRGrowth.dimension n : ℝ)^5)
      =O[Filter.atTop] (fun n => (n : ℝ)^PIRGrowth.exponent) :=
  (PIRGrowth.dimension_polynomial_absorbed 4).add
    (PIRGrowth.pure_dimension_polynomial 5)

end PIRDense
