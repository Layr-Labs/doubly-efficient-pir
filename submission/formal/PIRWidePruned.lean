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
 ·
  simp [blockBits,PIRWide.blockBits,h]
 ·
  simpa [blockBits,PIRWide.blockBits,h] using Nat.mul_le_mul_right (16^(l-1)) (groupBits_le l)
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
  ·
   exact le_rfl
  ·
   exact Nat.zero_le _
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
 ·
  simp only [blockBits,ite_eq_left hl]
  exact (PIRWidePruned.blockBits_bound l).trans
   (Nat.mul_le_mul_right _ (by decide))
 ·
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le (show 2≤l by omega)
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
open scoped BigOperators
open Finset
namespace PIRWiderPruned
noncomputable abbrev inner := PIRWidePruned.direct
noncomputable abbrev child := PIRWidePruned.childPattern
set_option maxRecDepth 100000
set_option maxHeartbeats 32000000
noncomputable def direct (l t : ℕ) : Prop :=
 PIRWider.width (PIRWider.logical (PIRWider.pattern l t)).card<
  PIRWider.oldCost (PIRWider.pattern l t)
noncomputable instance (l t : ℕ) : Decidable (direct l t) :=
 inferInstanceAs (Decidable (PIRWider.width (PIRWider.logical (PIRWider.pattern l t)).card<
  PIRWider.oldCost (PIRWider.pattern l t)))
noncomputable def rawNeeded (l : ℕ) : Finset ((ℕ × ℕ) × ℕ) :=
 let dom := (range (4*l-4) ×ˢ range 2) ×ˢ range 4
 dom.filter (fun tzw =>
  ¬direct l tzw.1.1 ∧ ¬inner l (tzw.1.1+tzw.1.2) ∧
  1≤PIRNibble.tupleLen (child l (tzw.1.1+tzw.1.2) tzw.2) ∧
  PIRNibble.tupleLen (child l (tzw.1.1+tzw.1.2) tzw.2)≤2)
noncomputable def rawBits (l : ℕ) : ℕ := if (rawNeeded l).Nonempty then 32 else 0
theorem raw_needed (l t z w : ℕ) (ht : t<4*l-4) (hz : z<2) (hw : w<4)
  (ho : ¬direct l t) (hi : ¬inner l (t+z))
  (h1 : 1≤PIRNibble.tupleLen (child l (t+z) w))
  (h2 : PIRNibble.tupleLen (child l (t+z) w)≤2) : rawBits l=32 := by
 apply ite_eq_left
 exact ⟨((t,z),w),mem_filter.mpr ⟨mem_product.mpr
  ⟨mem_product.mpr ⟨mem_range.mpr ht,mem_range.mpr hz⟩,mem_range.mpr hw⟩,ho,hi,h1,h2⟩⟩
theorem rawBits_le (l : ℕ) : rawBits l≤PIRWidePruned.rawBits l := by
 by_cases h : (rawNeeded l).Nonempty
 ·
  obtain ⟨⟨⟨t,z⟩,w⟩,hmem⟩ := h
  obtain ⟨hp,ho,hi,h1,h2⟩ := mem_filter.mp hmem
  have ht := mem_range.mp (mem_product.mp (mem_product.mp hp).1).1
  have hz := mem_range.mp (mem_product.mp (mem_product.mp hp).1).2
  have hw := mem_range.mp (mem_product.mp hp).2
  change t<4*l-4 at ht
  change z<2 at hz
  have hr := PIRWidePruned.raw_needed l (t+z) w (by omega) hw hi h1 h2
  have hn := raw_needed l t z w ht hz hw ho hi h1 h2
  simp [hn,hr]
 ·
  simp [rawBits,h]
noncomputable def catalog16 (l : ℕ) : Finset ℕ :=
 let dom := ((range (4*l-4) ×ˢ range 2) ×ˢ range 4) ×ˢ range 16
 (dom.filter (fun tzwq =>
  ¬direct l tzwq.1.1.1 ∧ ¬inner l (tzwq.1.1.1+tzwq.1.1.2) ∧
  2<PIRNibble.tupleLen
   (child l (tzwq.1.1.1+tzwq.1.1.2) tzwq.1.2))).image
  (fun tzwq => PIRNibble.physicalMask
   (child l (tzwq.1.1.1+tzwq.1.1.2) tzwq.1.2) tzwq.2)
theorem catalog16_subset (l : ℕ) : catalog16 l⊆PIRWidePruned.catalogAt l := by
 intro M hM
 obtain ⟨⟨⟨⟨t,z⟩,w⟩,q⟩,hmem,rfl⟩ := mem_image.mp hM
 obtain ⟨hp,ho,hi,hk⟩ := mem_filter.mp hmem
 have ht := mem_range.mp (mem_product.mp (mem_product.mp (mem_product.mp hp).1).1).1
 have hz := mem_range.mp (mem_product.mp (mem_product.mp (mem_product.mp hp).1).1).2
 have hw := mem_range.mp (mem_product.mp (mem_product.mp hp).1).2
 have hq := mem_range.mp (mem_product.mp hp).2
 change t<4*l-4 at ht
 change z<2 at hz
 exact PIRWidePruned.catalog_needed l (t+z) w q (by omega) hw hq hi hk
theorem catalog16_needed (l t z w q : ℕ) (ht : t<4*l-4) (hz : z<2)
  (hw : w<4) (hq : q<16) (ho : ¬direct l t) (hi : ¬inner l (t+z))
  (hk : 2<PIRNibble.tupleLen (child l (t+z) w)) :
  PIRNibble.physicalMask (child l (t+z) w) q∈catalog16 l := by
 exact mem_image.mpr ⟨(((t,z),w),q),mem_filter.mpr ⟨mem_product.mpr
  ⟨mem_product.mpr ⟨mem_product.mpr ⟨mem_range.mpr ht,mem_range.mpr hz⟩,
   mem_range.mpr hw⟩,mem_range.mpr hq⟩,ho,hi,hk⟩,rfl⟩
noncomputable def catalog64 (l : ℕ) : Finset (Finset ℕ) :=
 let dom := (range (4*l-4) ×ˢ range 2) ×ˢ range 64
 (dom.filter (fun tzq =>
  ¬direct l tzq.1.1 ∧ inner l (tzq.1.1+tzq.1.2))).image
  (fun tzq => PIRWide.mask (PIRWide.pattern l (tzq.1.1+tzq.1.2)) tzq.2)
theorem catalog64_subset (l : ℕ) : catalog64 l⊆PIRWide.catalogAt l := by
 intro M hM
 obtain ⟨⟨⟨t,z⟩,q⟩,hmem,rfl⟩ := mem_image.mp hM
 obtain ⟨hp,ho,hi⟩ := mem_filter.mp hmem
 have ht := mem_range.mp (mem_product.mp (mem_product.mp hp).1).1
 have hz := mem_range.mp (mem_product.mp (mem_product.mp hp).1).2
 have hq := mem_range.mp (mem_product.mp hp).2
 change t<4*l-4 at ht
 change z<2 at hz
 exact PIRWide.catalogAt_needed l (t+z) q (by omega) hq hi
theorem catalog64_needed (l t z q : ℕ) (ht : t<4*l-4) (hz : z<2) (hq : q<64)
  (ho : ¬direct l t) (hi : inner l (t+z)) :
  PIRWide.mask (PIRWide.pattern l (t+z)) q∈catalog64 l := by
 exact mem_image.mpr ⟨((t,z),q),mem_filter.mpr ⟨mem_product.mpr
  ⟨mem_product.mpr ⟨mem_range.mpr ht,mem_range.mpr hz⟩,mem_range.mpr hq⟩,ho,hi⟩,rfl⟩
noncomputable def childBits (l : ℕ) : ℕ := rawBits l+
 ∑ M ∈ catalog16 l, PIRRadix.width (PIRNibble.maskCard M)
noncomputable def halfBits (l : ℕ) : ℕ := 4*childBits l+
 ∑ M ∈ catalog64 l, PIRWide.width M.card
theorem childBits_le (l : ℕ) : childBits l≤PIRWidePruned.childBits l := by
 unfold childBits PIRWidePruned.childBits
 exact Nat.add_le_add (rawBits_le l) (sum_le_sum_of_subset (catalog16_subset l))
theorem halfBits_le (l : ℕ) : halfBits l≤PIRWidePruned.groupBits l := by
 unfold halfBits PIRWidePruned.groupBits PIRWide.catalogBits
 exact Nat.add_le_add (Nat.mul_le_mul_left 4 (childBits_le l))
  (sum_le_sum_of_subset (catalog64_subset l))
noncomputable def groupBits (l : ℕ) : ℕ := 2*halfBits l+PIRWider.catalogBits l
theorem groupBits_le (l : ℕ) : groupBits l≤PIRWider.groupBits l := by
 unfold groupBits PIRWider.groupBits
 exact Nat.add_le_add_right (Nat.mul_le_mul_left 2 (halfBits_le l)) _
noncomputable def blockBits (l : ℕ) : ℕ :=
 if l<2 then PIRWider.blockBits l else groupBits l*8*16^(l-2)
theorem blockBits_le (l : ℕ) : blockBits l≤PIRWider.blockBits l := by
 by_cases h : l<2
 ·
  simp [blockBits,h]
 ·
  simp only [blockBits,PIRWider.blockBits,ite_eq_right h]
  exact Nat.mul_le_mul_right (16^(l-2)) (Nat.mul_le_mul_right 8 (groupBits_le l))
theorem blockBits_bound (l : ℕ) :
  4*blockBits l≤260839*PIRPricedBlocks.capacity l :=
 (Nat.mul_le_mul_left 4 (blockBits_le l)).trans (PIRWider.blockBits_bound l)
noncomputable def cells (A : List ℕ) : ℕ := (A.map blockBits).sum
theorem cells_le (A : List ℕ) : cells A≤(A.map PIRWider.blockBits).sum := by
 induction A with
 | nil => simp [cells]
 | cons a A ih =>
  simp only [cells,List.map_cons,List.sum_cons] at *
  exact Nat.add_le_add (blockBits_le a) ih
end PIRWiderPruned
namespace PIRThousand
set_option maxRecDepth 100000
set_option maxHeartbeats 16000000
def width (k : ℕ) : ℕ := Nat.clog 2 (3^k)
theorem width_spec (k : ℕ) : 3^k≤2^(width k) := Nat.le_pow_clog (by decide) _
theorem width_linear (k : ℕ) : width k≤2*k := by
 apply Nat.clog_le_of_le_pow
 calc
  3^k≤4^k := Nat.pow_le_pow_left (by decide) k
  _=2^(2*k) := by rw [pow_mul]; rfl
theorem width_cap (k : ℕ) (hk : k≤1024) : width k≤2048 :=
 (width_linear k).trans (by omega)
theorem encode_width (xs : List (Fin 3)) :
  PIRRadix.encode xs<2^(width xs.length) :=
 (PIRRadix.encode_bound xs).trans_le (width_spec xs.length)
def weight10 (x : ℕ) : ℕ := ∑ j ∈ range 10, PIRNibble.bit x j
def logical (m : ℕ) : Finset ℕ :=
 (range 1024).filter (fun x => PIRNibble.bit m (weight10 x)=1)
def mask (m q : ℕ) : Finset ℕ := (logical m).image (fun x => Nat.xor x q)
theorem xor_injective (q : ℕ) : Function.Injective (fun x => Nat.xor x q) := by
 intro x y h
 have hh := congrArg (fun z => Nat.xor z q) h
 simpa only [Nat.xor_eq, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero] using hh
theorem mask_card (m q : ℕ) : (mask m q).card=(logical m).card :=
 card_image_of_injective _ (xor_injective q)
theorem logical_card (m : ℕ) : (logical m).card≤1024 :=
 (card_filter_le _ _).trans (by simp)
theorem mask_positions (m q : ℕ) (hq : q<1024) : mask m q⊆range 1024 := by
 intro x hx
 obtain ⟨y,hy,rfl⟩ := mem_image.mp hx
 have hy64 := mem_range.mp (mem_filter.mp hy).1
 exact mem_range.mpr (Nat.xor_lt_two_pow (n:=10) hy64 hq)
def oldCost (m : ℕ) : ℕ := ∑ z ∈ range 8,
 PIRWider.price (m/2^(∑ j ∈ range 3, PIRNibble.bit z j)%256)
def price (m : ℕ) : ℕ := min (oldCost m) (width (logical m).card)
theorem price_le (m : ℕ) : price m≤oldCost m := Nat.min_le_left _ _
def catalog : Finset (Finset ℕ) :=
 (((range 2048) ×ˢ (range 1024)).filter (fun mq =>
  width (logical mq.1).card<oldCost mq.1)).image (fun mq => mask mq.1 mq.2)
theorem catalog_card : catalog.card≤2097152 := by
 calc
  catalog.card≤((((range 2048) ×ˢ (range 1024)).filter (fun mq =>
   width (logical mq.1).card<oldCost mq.1))).card := card_image_le
  _ ≤ ((range 2048) ×ˢ (range 1024)).card := card_filter_le _ _
  _ =2097152 := by norm_num
theorem catalog_width {M : Finset ℕ} (h : M∈catalog) : width M.card≤2048 := by
 obtain ⟨⟨m,q⟩,_,rfl⟩ := mem_image.mp h
 rw [mask_card]
 exact width_cap _ (logical_card m)
noncomputable def pattern (l t : ℕ) : ℕ :=
 ∑ j ∈ range 11, if PIRPruned.activeWeight l (t+j) then 2^j else 0
theorem pattern_bound (l t : ℕ) : pattern l t<2048 := by
 have hs : pattern l t≤∑ j ∈ range 11, 2^j := by
  unfold pattern
  apply sum_le_sum
  intro j hj
  split_ifs
  ·
   exact le_rfl
  ·
   exact Nat.zero_le _
 have he : (∑ j ∈ range 11, 2^j : ℕ)=2047 := by norm_num [sum_range_succ]
 omega
noncomputable def catalogAt (l : ℕ) : Finset (Finset ℕ) :=
 (((range (4*l-7)) ×ˢ (range 1024)).filter (fun tq =>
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
theorem catalogAt_needed (l t q : ℕ) (ht : t<4*l-7) (hq : q<1024)
  (h : width (logical (pattern l t)).card<oldCost (pattern l t)) :
  mask (pattern l t) q∈catalogAt l := by
 exact mem_image.mpr ⟨(t,q),mem_filter.mpr
  ⟨mem_product.mpr ⟨mem_range.mpr ht,mem_range.mpr hq⟩,h⟩,rfl⟩
noncomputable def catalogBits (l : ℕ) : ℕ := ∑ M ∈ catalogAt l, width M.card
theorem catalogBits_bound (l : ℕ) : catalogBits l≤4294967296 := by
 have hc : (catalogAt l).card≤2097152 := (card_le_card (catalogAt_subset l)).trans catalog_card
 calc
  catalogBits l≤∑ M ∈ catalogAt l, 2048 :=
   sum_le_sum (fun M h => catalog_width (catalogAt_subset l h))
  _ = (catalogAt l).card*2048 := by simp [mul_comm]
  _ ≤2097152*2048 := Nat.mul_le_mul_right _ hc
  _ =4294967296 := by norm_num
noncomputable def fallbackAt (l : ℕ) : Finset ℕ :=
 (range (4*l-7)).filter (fun t =>
  ¬width (logical (pattern l t)).card<oldCost (pattern l t))
noncomputable def innerBits (l : ℕ) : ℕ :=
 if (fallbackAt l).Nonempty then PIRWiderPruned.groupBits l else 0
theorem innerBits_le (l : ℕ) : innerBits l≤PIRWiderPruned.groupBits l := by
 unfold innerBits; split_ifs <;> omega
theorem inner_needed (l t : ℕ) (ht : t<4*l-7)
  (h : ¬width (logical (pattern l t)).card<oldCost (pattern l t)) :
  innerBits l=PIRWiderPruned.groupBits l := by
 unfold innerBits
 apply ite_eq_left
 exact ⟨t,mem_filter.mpr ⟨mem_range.mpr ht,h⟩⟩
noncomputable def groupBits (l : ℕ) : ℕ := 8*innerBits l+catalogBits l
theorem groupBits_bound (l : ℕ) : groupBits l≤4361742080 := by
 have hs := (innerBits_le l).trans
  ((PIRWiderPruned.groupBits_le l).trans (PIRWider.groupBits_bound l))
 have hc := catalogBits_bound l
 unfold groupBits
 omega
noncomputable def blockBits (l : ℕ) : ℕ :=
 if l<2 then PIRWidePruned.blockBits l else groupBits l*16^(l-2)
theorem blockBits_bound (l : ℕ) :
  4*blockBits l≤17038055*PIRPricedBlocks.capacity l := by
 by_cases hl : l<2
 ·
  simp only [blockBits,ite_eq_left hl]
  exact (PIRWidePruned.blockBits_bound l).trans
   (Nat.mul_le_mul_right _ (by decide))
 ·
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le (show 2≤l by omega)
  calc
   4*blockBits (2+k)≤4*(4361742080*16^k) := by
    have hnot : ¬2+k<2 := by omega
    have hsub : 2+k-2=k := by omega
    simp only [blockBits,ite_eq_right hnot,hsub]
    exact Nat.mul_le_mul_left 4 (Nat.mul_le_mul_right (16^k)
     (groupBits_bound (2+k)))
   _ =17038055*PIRPricedBlocks.capacity (2+k) := by
    simp only [PIRPricedBlocks.capacity,pow_add]
    norm_num
    ring
theorem grouped_price_le {α β : Type*} [Fintype α] [Fintype β]
  (direct : α→ℕ) (old : α→β→ℕ) :
  ∑ a, min (direct a) (∑ z,old a z)≤∑ a,∑ z,old a z := by
 exact sum_le_sum (fun a _ => Nat.min_le_right _ _)
end PIRThousand
namespace PIRThousandPruned
noncomputable def select {α : Type*} [DecidableEq α]
  (D : Finset α) (needed : α→Prop) : Finset α := by
 classical
 exact D.filter needed
theorem selected_subset {α : Type*} [DecidableEq α]
  (D : Finset α) (needed : α→Prop) : select D needed⊆D := by
 classical
 exact filter_subset _ _
theorem selected_needed {α : Type*} [DecidableEq α]
  (D : Finset α) (needed : α→Prop) (x : α) (hx : x∈D) (hn : needed x) :
  x∈select D needed := by
 classical
 exact mem_filter.mpr ⟨hx,hn⟩
theorem selected_bits {α : Type*} [DecidableEq α]
  (D : Finset α) (needed : α→Prop) (width : α→ℕ) :
  ∑ x ∈ select D needed, width x≤∑ x ∈ D, width x := by
 classical
 exact sum_le_sum_of_subset (selected_subset D needed)
noncomputable def raw {α : Type*} (D : Finset α) : ℕ :=
 if D.Nonempty then 32 else 0
theorem selected_raw {α : Type*} [DecidableEq α]
  (D : Finset α) (needed : α→Prop) : raw (select D needed)≤raw D := by
 classical
 by_cases h : (select D needed).Nonempty
 ·
  have hd := h.mono (selected_subset D needed)
  simp [raw,h,hd]
 ·
  simp only [raw,ite_eq_right h]
  split_ifs <;> omega
def weight3 (z : ℕ) : ℕ := ∑ j ∈ range 3, PIRNibble.bit z j
theorem weight3_le (z : ℕ) : weight3 z≤3 := by
 have h : weight3 z≤∑ j ∈ range 3, 1 := by
  apply sum_le_sum
  intro j hj
  have hm := Nat.mod_lt (z/2^j) (by decide : 0<2)
  change PIRNibble.bit z j≤1
  unfold PIRNibble.bit
  omega
 simpa using h
noncomputable def reach (l : ℕ) : Finset ℕ :=
 ((PIRThousand.fallbackAt l) ×ˢ range 8).image
  (fun tz => tz.1+weight3 tz.2)
theorem reach_valid (l w : ℕ) (hw : w∈reach l) : w<4*l-4 := by
 obtain ⟨⟨t,z⟩,h,rfl⟩ := mem_image.mp hw
 have ht := mem_range.mp (mem_filter.mp (mem_product.mp h).1).1
 change t<4*l-7 at ht
 have hz := weight3_le z
 change t+weight3 z<4*l-4
 omega
theorem reach_needed (l t z : ℕ) (ht : t∈PIRThousand.fallbackAt l)
  (hz : z<8) : t+weight3 z∈reach l := by
 exact mem_image.mpr ⟨(t,z),mem_product.mpr ⟨ht,mem_range.mpr hz⟩,rfl⟩
theorem reach_empty (l : ℕ) (h : ¬(PIRThousand.fallbackAt l).Nonempty) :
  reach l=∅ := by
 have he := not_nonempty_iff_eq_empty.mp h
 simp [reach,he]
theorem nested_bits_mono (R E D C R' E' D' C' : ℕ)
  (hR : R≤R') (hE : E≤E') (hD : D≤D') (hC : C≤C') :
  2*(4*(R+E)+D)+C≤2*(4*(R'+E')+D')+C' := by omega
end PIRThousandPruned
namespace PIR4096Pruned
def weight2 (z : ℕ) := PIRNibble.bit z 0+PIRNibble.bit z 1
theorem weight2_le (z : ℕ) : weight2 z≤2 := by
 simp only [weight2,PIRNibble.bit,pow_zero,pow_one,Nat.div_one]
 omega
noncomputable def lift2 (F : Finset ℕ) : Finset ℕ :=
 (F ×ˢ range 4).image (fun tz => tz.1+weight2 tz.2)
theorem lift2_valid (l w : ℕ) (F : Finset ℕ)
 (hF : F⊆range (4*l-9)) (hw : w∈lift2 F) : w<4*l-7 := by
 obtain ⟨⟨t,z⟩,h,rfl⟩ := mem_image.mp hw
 have ht := mem_range.mp (hF (mem_product.mp h).1)
 have hz := weight2_le z
 change t+weight2 z<4*l-7
 omega
noncomputable def lift3 (F : Finset ℕ) : Finset ℕ :=
 (F ×ˢ range 8).image (fun tz => tz.1+PIRThousandPruned.weight3 tz.2)
theorem lift3_subset (l : ℕ) (F : Finset ℕ)
 (hF : F⊆PIRThousand.fallbackAt l) : lift3 F⊆PIRThousandPruned.reach l := by
 intro w hw
 obtain ⟨⟨t,z⟩,h,rfl⟩ := mem_image.mp hw
 exact PIRThousandPruned.reach_needed l t z (hF (mem_product.mp h).1)
  (mem_range.mp (mem_product.mp h).2)
end PIR4096Pruned
