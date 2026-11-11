/- Dense physical lengths and the explicitly charged stride decomposition. -/
module
public import PIRRadix

@[expose] public section
namespace PIRDense

def blockBits (h : ℕ) : ℕ := if h=0 then 8 else 770*16^h

theorem blockBits_bound (h : ℕ) :
    2*blockBits h≤385*PIRPricedBlocks.capacity h := by
  by_cases hh : h=0
  · norm_num [blockBits, PIRPricedBlocks.capacity, hh]
  · simp only [blockBits, ite_eq_right hh, PIRPricedBlocks.capacity]
    omega

theorem positive_group_capacity (h : ℕ) :
    3080*(4*16^h)=blockBits (h+1) := by
  simp only [blockBits, Nat.add_eq_zero_iff, Nat.one_ne_zero, and_false,
    ite_false, pow_succ]
  ring

theorem catalog_group_end : 32+4*27+PIRNibble.catalogBits=3080 := by
  rw [PIRNibble.catalog_certificate.2]

theorem stride_decomposition (j : ℕ) :
    3080*2^j=2^(j+11)+2^(j+10)+2^(j+3) := by
  simp only [pow_add]
  ring

def cells (hs : List ℕ) : ℕ := (hs.map blockBits).sum

theorem cells_bound (hs : List ℕ) :
    2*cells hs≤385*PIRPricedBlocks.cells hs := by
  induction hs with
  | nil => simp [cells, PIRPricedBlocks.cells]
  | cons h hs ih =>
    simp only [cells, List.map_cons, List.sum_cons, PIRPricedBlocks.cells,
      Nat.mul_add] at *
    have hb := blockBits_bound h
    omega

theorem blockBits_lt_previous (h : ℕ) :
    blockBits h<512*PIRPricedBlocks.capacity h := by
  have hb := blockBits_bound h
  have hp : 0<PIRPricedBlocks.capacity h := by
    unfold PIRPricedBlocks.capacity
    positivity
  omega

theorem group_range (B g groups : ℕ) (hg : g<groups) :
    B≤B+3080*g ∧ B+3080*g+3080≤B+3080*groups := by omega

theorem examples : cells [0]=8 ∧ cells [1,0]=12328 ∧ cells [3]=3153920 := by
  norm_num [cells, blockBits]

theorem dense_work_bound :
    (fun n : ℕ => (PIRGrowth.volume (PIRGrowth.block_count n) : ℝ)*
      (PIRGrowth.dimension n : ℝ)^4+(PIRGrowth.dimension n : ℝ)^5)
      =O[Filter.atTop] (fun n => (n : ℝ)^PIRGrowth.exponent) :=
  (PIRGrowth.dimension_polynomial_absorbed 4).add
    (PIRGrowth.pure_dimension_polynomial 5)

end PIRDense
