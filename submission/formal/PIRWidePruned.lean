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

open scoped BigOperators
open Finset
namespace PIRWider
set_option maxRecDepth 100000
set_option maxHeartbeats 16000000

def width (k : ℕ) : ℕ := if k=0 then 0 else Nat.log2 (3^k-1)+1

theorem width_spec : ∀ k : Fin 129, 3^k.val≤2^(width k.val) := by decide +kernel

theorem width_cap : ∀ k : Fin 129, width k.val≤203 := by decide +kernel

theorem encode_width (xs : List (Fin 3)) (h : xs.length≤128) :
    PIRRadix.encode xs<2^(width xs.length) :=
  (PIRRadix.encode_bound xs).trans_le (width_spec ⟨xs.length,by omega⟩)

def weight7 (x : ℕ) : ℕ := ∑ j ∈ range 7, PIRNibble.bit x j

def logical (m : ℕ) : Finset ℕ :=
  (range 128).filter (fun x => PIRNibble.bit m (weight7 x)=1)

def mask (m q : ℕ) : Finset ℕ := (logical m).image (fun x => Nat.xor x q)

theorem xor_injective (q : ℕ) : Function.Injective (fun x => Nat.xor x q) := by
  intro x y h
  have hh := congrArg (fun z => Nat.xor z q) h
  simpa only [Nat.xor_eq, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero] using hh

theorem mask_card (m q : ℕ) : (mask m q).card=(logical m).card :=
  card_image_of_injective _ (xor_injective q)

theorem logical_card (m : ℕ) : (logical m).card≤128 :=
  (card_filter_le _ _).trans (by simp)

theorem mask_positions (m q : ℕ) (hq : q<128) : mask m q⊆range 128 := by
  intro x hx
  obtain ⟨y,hy,rfl⟩ := mem_image.mp hx
  have hy64 := mem_range.mp (mem_filter.mp hy).1
  exact mem_range.mpr (Nat.xor_lt_two_pow (n:=7) hy64 hq)

def oldCost (m : ℕ) : ℕ := PIRWide.price (m%128)+PIRWide.price (m/2%128)

def price (m : ℕ) : ℕ := min (oldCost m) (width (logical m).card)

theorem price_le (m : ℕ) : price m≤oldCost m := Nat.min_le_left _ _

def catalog : Finset (Finset ℕ) :=
  (((range 256) ×ˢ (range 128)).filter (fun mq =>
    width (logical mq.1).card<oldCost mq.1)).image (fun mq => mask mq.1 mq.2)

theorem catalog_card : catalog.card≤32768 := by
  calc
    catalog.card≤((((range 256) ×ˢ (range 128)).filter (fun mq =>
      width (logical mq.1).card<oldCost mq.1))).card := card_image_le
    _ ≤ ((range 256) ×ˢ (range 128)).card := card_filter_le _ _
    _ =32768 := by norm_num

theorem catalog_width {M : Finset ℕ} (h : M∈catalog) : width M.card≤203 := by
  obtain ⟨⟨m,q⟩,_,rfl⟩ := mem_image.mp h
  rw [mask_card]
  exact width_cap ⟨(logical m).card,by have := logical_card m; omega⟩

noncomputable def pattern (l t : ℕ) : ℕ :=
  ∑ j ∈ range 8, if PIRPruned.activeWeight l (t+j) then 2^j else 0

theorem pattern_bound (l t : ℕ) : pattern l t<256 := by
  have hs : pattern l t≤∑ j ∈ range 8, 2^j := by
    unfold pattern
    apply sum_le_sum
    intro j hj
    split_ifs
    · exact le_rfl
    · exact Nat.zero_le _
  have he : (∑ j ∈ range 8, 2^j : ℕ)=255 := by norm_num [sum_range_succ]
  omega

noncomputable def catalogAt (l : ℕ) : Finset (Finset ℕ) :=
  (((range (4*l-4)) ×ˢ (range 128)).filter (fun tq =>
    width (logical (pattern l tq.1)).card<oldCost (pattern l tq.1))).image
      (fun tq => mask (pattern l tq.1) tq.2)

theorem catalogAt_subset (l : ℕ) : catalogAt l⊆catalog := by
  intro M hM
  obtain ⟨⟨t,q⟩,htq,rfl⟩ := mem_image.mp hM
  obtain ⟨hp,hb⟩ := mem_filter.mp htq
  apply mem_image.mpr
  exact ⟨(pattern l t,q),mem_filter.mpr
    ⟨mem_product.mpr ⟨mem_range.mpr (pattern_bound l t),
      (mem_product.mp hp).2⟩,hb⟩,rfl⟩

theorem catalogAt_needed (l t q : ℕ) (ht : t<4*l-4) (hq : q<128)
    (h : width (logical (pattern l t)).card<oldCost (pattern l t)) :
    mask (pattern l t) q∈catalogAt l := by
  exact mem_image.mpr ⟨(t,q),mem_filter.mpr
    ⟨mem_product.mpr ⟨mem_range.mpr ht,mem_range.mpr hq⟩,h⟩,rfl⟩

noncomputable def catalogBits (l : ℕ) : ℕ := ∑ M ∈ catalogAt l, width M.card

theorem catalogBits_bound (l : ℕ) : catalogBits l≤6651904 := by
  have hc : (catalogAt l).card≤32768 := (card_le_card (catalogAt_subset l)).trans catalog_card
  calc
    catalogBits l≤∑ M ∈ catalogAt l, 203 :=
      sum_le_sum (fun M h => catalog_width (catalogAt_subset l h))
    _ = (catalogAt l).card*203 := by simp [mul_comm]
    _ ≤32768*203 := Nat.mul_le_mul_right _ hc
    _ =6651904 := by norm_num

noncomputable def groupBits (l : ℕ) : ℕ :=
  2*PIRWidePruned.groupBits l+catalogBits l

theorem groupBits_bound (l : ℕ) : groupBits l≤8346848 := by
  have hs := (PIRWidePruned.groupBits_le l).trans (PIRWide.groupBits_bounds l).2
  have hc := catalogBits_bound l
  unfold groupBits
  omega

noncomputable def blockBits (l : ℕ) : ℕ :=
  if l<2 then PIRWidePruned.blockBits l else groupBits l*8*16^(l-2)

theorem blockBits_bound (l : ℕ) :
    4*blockBits l≤260839*PIRPricedBlocks.capacity l := by
  by_cases hl : l<2
  · simp only [blockBits,ite_eq_left hl]
    exact (PIRWidePruned.blockBits_bound l).trans
      (Nat.mul_le_mul_right _ (by decide))
  · obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le (show 2≤l by omega)
    calc
      4*blockBits (2+k)≤4*(8346848*8*16^k) := by
        have hnot : ¬2+k<2 := by omega
        have hsub : 2+k-2=k := by omega
        simp only [blockBits,ite_eq_right hnot,hsub]
        exact Nat.mul_le_mul_left 4 (Nat.mul_le_mul_right (16^k)
          (Nat.mul_le_mul_right 8 (groupBits_bound (2+k))))
      _ =260839*PIRPricedBlocks.capacity (2+k) := by
        simp only [PIRPricedBlocks.capacity,pow_add]
        norm_num
        ring

noncomputable def levelPrice (l : ℕ) : ℕ := if l<2 then PIRWide.levelPrice l else
  ∑ t ∈ range (4*l-4), (4*l-5).choose t * price (pattern l t)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 32000000 in
theorem price_examples : levelPrice 2=110 ∧ levelPrice 3=925 := by decide +kernel

end PIRWider
