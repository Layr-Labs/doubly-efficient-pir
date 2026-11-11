/- Keep exactly the catalog masks needed at each dimension; no quartet fields. -/
module
public import PIRDense

@[expose] public section
open scoped BigOperators
open Finset
namespace PIRTailored

theorem activePattern_bound (l t : ℕ) : PIRNibble.activePattern l t<32 := by
  have hs : PIRNibble.activePattern l t≤∑ j ∈ range 5, 2^j := by
    unfold PIRNibble.activePattern
    apply sum_le_sum
    intro j hj
    split_ifs
    · exact le_rfl
    · exact Nat.zero_le _
  have he : (∑ j ∈ range 5, 2^j : ℕ)=31 := by norm_num [sum_range_succ]
  omega

noncomputable def catalogAt (l : ℕ) : Finset ℕ :=
  (((range (4*l-1)) ×ˢ (range 16)).filter (fun tq =>
    PIRRadix.width (PIRNibble.tupleLen (PIRNibble.activePattern l tq.1))<
      PIRNibble.oldCost (PIRNibble.activePattern l tq.1))).image
      (fun tq => PIRNibble.physicalMask (PIRNibble.activePattern l tq.1) tq.2)

theorem catalogAt_subset (l : ℕ) : catalogAt l⊆PIRNibble.catalog := by
  intro M hM
  obtain ⟨⟨t,q⟩,htq,rfl⟩ := mem_image.mp hM
  obtain ⟨hp,hb⟩ := mem_filter.mp htq
  exact PIRNibble.catalog_needed _ _ (activePattern_bound l t)
    (mem_range.mp (mem_product.mp hp).2) hb

theorem catalogAt_needed (l t q : ℕ) (ht : t<4*l-1) (hq : q<16)
    (h : PIRRadix.width (PIRNibble.tupleLen (PIRNibble.activePattern l t))<
      PIRNibble.oldCost (PIRNibble.activePattern l t)) :
    PIRNibble.physicalMask (PIRNibble.activePattern l t) q ∈ catalogAt l := by
  exact mem_image.mpr ⟨(t,q),mem_filter.mpr
    ⟨mem_product.mpr ⟨mem_range.mpr ht,mem_range.mpr hq⟩,h⟩,rfl⟩

noncomputable def catalogBits (l : ℕ) : ℕ :=
  ∑ M ∈ catalogAt l, PIRRadix.width (PIRNibble.maskCard M)

theorem catalogBits_bound (l : ℕ) : catalogBits l≤2940 := by
  calc
    catalogBits l≤PIRNibble.catalogBits :=
      sum_le_sum_of_subset (catalogAt_subset l)
    _ =2940 := PIRNibble.catalog_certificate.2

noncomputable def groupBits (l : ℕ) : ℕ := 32+catalogBits l

theorem groupBits_bounds (l : ℕ) : 32≤groupBits l ∧ groupBits l≤2972 := by
  have hb := catalogBits_bound l
  unfold groupBits
  omega

set_option maxRecDepth 100000 in
set_option maxHeartbeats 8000000 in
theorem fallback_small : ∀ m : Fin 32,
    ¬PIRRadix.width (PIRNibble.tupleLen m)<PIRNibble.oldCost m →
      PIRNibble.tupleLen m≤2 := by decide +kernel

set_option maxRecDepth 100000 in
set_option maxHeartbeats 8000000 in
theorem readCost_eq_width : ∀ m : Fin 32,
    PIRNibble.readCost m=PIRRadix.width (PIRNibble.tupleLen m) := by decide +kernel

noncomputable def blockBits (h : ℕ) : ℕ :=
  if h=0 then 8 else groupBits h*(4*16^(h-1))

theorem blockBits_bound (h : ℕ) :
    4*blockBits h≤743*PIRPricedBlocks.capacity h := by
  cases h with
  | zero => norm_num [blockBits, PIRPricedBlocks.capacity]
  | succ h =>
    calc
      4*blockBits (h+1)≤4*(2972*(4*16^h)) := by
        simpa [blockBits] using Nat.mul_le_mul_left 4
          (Nat.mul_le_mul_right (4*16^h) (groupBits_bounds (h+1)).2)
      _ =743*PIRPricedBlocks.capacity (h+1) := by
        simp only [PIRPricedBlocks.capacity, pow_succ]
        ring

theorem blockBits_le_previous (h : ℕ) : blockBits h≤PIRDense.blockBits h := by
  cases h with
  | zero => simp [blockBits, PIRDense.blockBits]
  | succ h =>
    calc
      blockBits (h+1)≤2972*(4*16^h) := by
        simpa [blockBits] using Nat.mul_le_mul_right (4*16^h) (groupBits_bounds (h+1)).2
      _ ≤3080*(4*16^h) := Nat.mul_le_mul_right _ (by decide)
      _ =PIRDense.blockBits (h+1) := PIRDense.positive_group_capacity h

set_option maxRecDepth 100000 in
set_option maxHeartbeats 16000000 in
theorem group_examples : groupBits 1=160 ∧ groupBits 2=448 ∧ groupBits 3=416 := by
  decide +kernel

noncomputable def cells (hs : List ℕ) : ℕ := (hs.map blockBits).sum

theorem cells_bound (hs : List ℕ) :
    4*cells hs≤743*PIRPricedBlocks.cells hs := by
  induction hs with
  | nil => simp [cells, PIRPricedBlocks.cells]
  | cons h hs ih =>
    simp only [cells, List.map_cons, List.sum_cons, PIRPricedBlocks.cells,
      Nat.mul_add] at *
    have hb := blockBits_bound h
    omega

theorem cells_le_previous (hs : List ℕ) : cells hs≤PIRDense.cells hs := by
  induction hs with
  | nil => simp [cells, PIRDense.cells]
  | cons h hs ih =>
    simp only [cells, PIRDense.cells, List.map_cons, List.sum_cons] at *
    have hb := blockBits_le_previous h
    omega

theorem group_range (B G g groups : ℕ) (hg : g<groups) :
    B≤B+G*g ∧ B+G*g+G≤B+G*groups := by
  have hp := Nat.mul_le_mul_left G (Nat.succ_le_of_lt hg)
  rw [Nat.mul_succ] at hp
  omega

theorem storage_examples : cells [0]=8 ∧ cells [1,0]=648 ∧ cells [3]=425984 := by
  have h1 := group_examples.1
  have h3 := group_examples.2.2
  norm_num [cells, blockBits, h1,h3]

end PIRTailored
