/- Remove local fallback fields never used by the actual wider branches. -/
module
public import PIRWide

@[expose] public section
open scoped BigOperators
open Finset
namespace PIRWidePruned
set_option maxRecDepth 100000
set_option maxHeartbeats 16000000

noncomputable def childPattern (l t z : ℕ) : ℕ :=
  PIRNibble.activePattern l (t+PIRNibble.bit z 0+PIRNibble.bit z 1)

noncomputable def direct (l t : ℕ) : Prop :=
  PIRWide.width (PIRWide.logical (PIRWide.pattern l t)).card<
    PIRWide.oldCost (PIRWide.pattern l t)

noncomputable instance (l t : ℕ) : Decidable (direct l t) :=
  inferInstanceAs (Decidable (PIRWide.width (PIRWide.logical (PIRWide.pattern l t)).card<
    PIRWide.oldCost (PIRWide.pattern l t)))

noncomputable def rawNeeded (l : ℕ) : Finset (ℕ × ℕ) := by
  exact (((range (4*l-3)) ×ˢ (range 4)).filter (fun tz =>
    ¬direct l tz.1 ∧ 1≤PIRNibble.tupleLen (childPattern l tz.1 tz.2) ∧
      PIRNibble.tupleLen (childPattern l tz.1 tz.2)≤2))

noncomputable def rawBits (l : ℕ) : ℕ := if (rawNeeded l).Nonempty then 32 else 0

theorem rawBits_bounds (l : ℕ) : rawBits l≤32 := by unfold rawBits; split_ifs <;> omega

theorem raw_needed (l t z : ℕ) (ht : t<4*l-3) (hz : z<4)
    (h : ¬direct l t) (h1 : 1≤PIRNibble.tupleLen (childPattern l t z))
    (h2 : PIRNibble.tupleLen (childPattern l t z)≤2) : rawBits l=32 := by
  classical
  apply ite_eq_left
  exact ⟨(t,z),mem_filter.mpr
    ⟨mem_product.mpr ⟨mem_range.mpr ht,mem_range.mpr hz⟩,h,h1,h2⟩⟩

noncomputable def catalogAt (l : ℕ) : Finset ℕ := by
  exact (((((range (4*l-3)) ×ˢ (range 4)) ×ˢ (range 16)).filter (fun tzq =>
    ¬direct l tzq.1.1 ∧ 2<PIRNibble.tupleLen (childPattern l tzq.1.1 tzq.1.2))).image
      (fun tzq => PIRNibble.physicalMask (childPattern l tzq.1.1 tzq.1.2) tzq.2))

theorem middle_weight_bound (z : ℕ) : PIRNibble.bit z 0+PIRNibble.bit z 1≤2 := by
  have h0 : PIRNibble.bit z 0<2 := Nat.mod_lt _ (by decide)
  have h1 : PIRNibble.bit z 1<2 := Nat.mod_lt _ (by decide)
  omega

theorem catalogAt_subset (l : ℕ) : catalogAt l⊆PIRTailored.catalogAt l := by
  classical
  intro M hM
  obtain ⟨⟨⟨t,z⟩,q⟩,htzq,rfl⟩ := mem_image.mp hM
  obtain ⟨hp,_,hk⟩ := mem_filter.mp htzq
  have ht := mem_range.mp (mem_product.mp (mem_product.mp hp).1).1
  have hq := mem_range.mp (mem_product.mp hp).2
  change t<4*l-3 at ht
  change 2<PIRNibble.tupleLen (childPattern l t z) at hk
  have hm := middle_weight_bound z
  have hb : PIRRadix.width (PIRNibble.tupleLen (childPattern l t z))<
      PIRNibble.oldCost (childPattern l t z) := by
    by_contra hn
    have hc := PIRTailored.fallback_small
      ⟨childPattern l t z,PIRTailored.activePattern_bound l _⟩ hn
    change PIRNibble.tupleLen (childPattern l t z)≤2 at hc
    omega
  exact PIRTailored.catalogAt_needed l
    (t+PIRNibble.bit z 0+PIRNibble.bit z 1) q (by omega) hq hb

theorem catalog_needed (l t z q : ℕ) (ht : t<4*l-3) (hz : z<4) (hq : q<16)
    (h : ¬direct l t) (hk : 2<PIRNibble.tupleLen (childPattern l t z)) :
    PIRNibble.physicalMask (childPattern l t z) q∈catalogAt l := by
  classical
  exact mem_image.mpr ⟨((t,z),q),mem_filter.mpr
    ⟨mem_product.mpr ⟨mem_product.mpr ⟨mem_range.mpr ht,mem_range.mpr hz⟩,
      mem_range.mpr hq⟩,h,hk⟩,rfl⟩

noncomputable def childBits (l : ℕ) : ℕ := rawBits l+
  ∑ M ∈ catalogAt l, PIRRadix.width (PIRNibble.maskCard M)

theorem childBits_bound (l : ℕ) : childBits l≤PIRTailored.groupBits l := by
  have hr := rawBits_bounds l
  have hc : (∑ M ∈ catalogAt l, PIRRadix.width (PIRNibble.maskCard M))≤
      PIRTailored.catalogBits l := sum_le_sum_of_subset (catalogAt_subset l)
  unfold childBits PIRTailored.groupBits
  omega

noncomputable def groupBits (l : ℕ) : ℕ := 4*childBits l+PIRWide.catalogBits l

theorem groupBits_le (l : ℕ) : groupBits l≤PIRWide.groupBits l := by
  unfold groupBits PIRWide.groupBits
  exact Nat.add_le_add_right (Nat.mul_le_mul_left 4 (childBits_bound l)) _

noncomputable def blockBits (l : ℕ) : ℕ := if l=0 then 8 else groupBits l*16^(l-1)

theorem blockBits_le (l : ℕ) : blockBits l≤PIRWide.blockBits l := by
  by_cases h : l=0
  · simp [blockBits,PIRWide.blockBits,h]
  · simpa [blockBits,PIRWide.blockBits,h] using Nat.mul_le_mul_right (16^(l-1)) (groupBits_le l)

theorem blockBits_bound (l : ℕ) :
    4*blockBits l≤52967*PIRPricedBlocks.capacity l :=
  (Nat.mul_le_mul_left 4 (blockBits_le l)).trans (PIRWide.blockBits_bound l)

noncomputable def cells (A : List ℕ) : ℕ := (A.map blockBits).sum

theorem cells_le (A : List ℕ) : cells A≤(A.map PIRWide.blockBits).sum := by
  induction A with
  | nil => simp [cells]
  | cons a A ih =>
    simp only [cells,List.map_cons,List.sum_cons] at *
    exact Nat.add_le_add (blockBits_le a) ih

theorem level_one : rawBits 1=0 ∧ childBits 1=0 ∧ blockBits 1=832 := by
  decide +kernel

end PIRWidePruned
