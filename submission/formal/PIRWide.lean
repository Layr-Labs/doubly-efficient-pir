/- A bounded sixty-four-value extension, retaining the public selected list. -/
module
public import PIRWirePlan

@[expose] public section
open scoped BigOperators
open Finset
namespace PIRWide
set_option maxRecDepth 100000
set_option maxHeartbeats 16000000

def width (k : ℕ) : ℕ := if k=0 then 0 else Nat.log2 (3^k-1)+1

theorem width_spec : ∀ k : Fin 65, 3^k.val≤2^(width k.val) := by decide +kernel

theorem width_cap : ∀ k : Fin 65, width k.val≤102 := by decide +kernel

theorem encode_width (xs : List (Fin 3)) (h : xs.length≤64) :
    PIRRadix.encode xs<2^(width xs.length) :=
  (PIRRadix.encode_bound xs).trans_le (width_spec ⟨xs.length,by omega⟩)

def weight6 (x : ℕ) : ℕ := ∑ j ∈ range 6, PIRNibble.bit x j

def logical (m : ℕ) : Finset ℕ :=
  (range 64).filter (fun x => PIRNibble.bit m (weight6 x)=1)

def mask (m q : ℕ) : Finset ℕ := (logical m).image (fun x => Nat.xor x q)

theorem xor_injective (q : ℕ) : Function.Injective (fun x => Nat.xor x q) := by
  intro x y h
  have hh := congrArg (fun z => Nat.xor z q) h
  simpa only [Nat.xor_eq, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero] using hh

theorem mask_card (m q : ℕ) : (mask m q).card=(logical m).card :=
  card_image_of_injective _ (xor_injective q)

theorem logical_card (m : ℕ) : (logical m).card≤64 :=
  (card_filter_le _ _).trans (by simp)

theorem mask_positions (m q : ℕ) (hq : q<64) : mask m q⊆range 64 := by
  intro x hx
  obtain ⟨y,hy,rfl⟩ := mem_image.mp hx
  have hy64 := mem_range.mp (mem_filter.mp hy).1
  exact mem_range.mpr (Nat.xor_lt_two_pow (n:=6) hy64 hq)

def oldCost (m : ℕ) : ℕ := ∑ r ∈ range 3,
  (2:ℕ).choose r * PIRRadix.width (PIRNibble.tupleLen (m/2^r%32))

def price (m : ℕ) : ℕ := min (oldCost m) (width (logical m).card)

theorem price_le (m : ℕ) : price m≤oldCost m := Nat.min_le_left _ _

def catalog : Finset (Finset ℕ) :=
  (((range 128) ×ˢ (range 64)).filter (fun mq =>
    width (logical mq.1).card<oldCost mq.1)).image (fun mq => mask mq.1 mq.2)

theorem catalog_card : catalog.card≤8192 := by
  calc
    catalog.card≤((((range 128) ×ˢ (range 64)).filter (fun mq =>
      width (logical mq.1).card<oldCost mq.1))).card := card_image_le
    _ ≤ ((range 128) ×ˢ (range 64)).card := card_filter_le _ _
    _ =8192 := by norm_num

theorem catalog_width {M : Finset ℕ} (h : M∈catalog) : width M.card≤102 := by
  obtain ⟨⟨m,q⟩,_,rfl⟩ := mem_image.mp h
  rw [mask_card]
  exact width_cap ⟨(logical m).card,by have := logical_card m; omega⟩

noncomputable def pattern (l t : ℕ) : ℕ :=
  ∑ j ∈ range 7, if PIRPruned.activeWeight l (t+j) then 2^j else 0

theorem pattern_bound (l t : ℕ) : pattern l t<128 := by
  have hs : pattern l t≤∑ j ∈ range 7, 2^j := by
    unfold pattern
    apply sum_le_sum
    intro j hj
    split_ifs
    · exact le_rfl
    · exact Nat.zero_le _
  have he : (∑ j ∈ range 7, 2^j : ℕ)=127 := by norm_num [sum_range_succ]
  omega

noncomputable def catalogAt (l : ℕ) : Finset (Finset ℕ) :=
  (((range (4*l-3)) ×ˢ (range 64)).filter (fun tq =>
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

theorem catalogAt_needed (l t q : ℕ) (ht : t<4*l-3) (hq : q<64)
    (h : width (logical (pattern l t)).card<oldCost (pattern l t)) :
    mask (pattern l t) q∈catalogAt l := by
  exact mem_image.mpr ⟨(t,q),mem_filter.mpr
    ⟨mem_product.mpr ⟨mem_range.mpr ht,mem_range.mpr hq⟩,h⟩,rfl⟩

noncomputable def catalogBits (l : ℕ) : ℕ := ∑ M ∈ catalogAt l, width M.card

theorem catalogBits_bound (l : ℕ) : catalogBits l≤835584 := by
  have hc : (catalogAt l).card≤8192 := (card_le_card (catalogAt_subset l)).trans catalog_card
  calc
    catalogBits l≤∑ M ∈ catalogAt l, 102 :=
      sum_le_sum (fun M h => catalog_width (catalogAt_subset l h))
    _ = (catalogAt l).card*102 := by simp [mul_comm]
    _ ≤8192*102 := Nat.mul_le_mul_right _ hc
    _ =835584 := by norm_num

noncomputable def groupBits (l : ℕ) : ℕ := 4*PIRTailored.groupBits l+catalogBits l

theorem groupBits_bounds (l : ℕ) : 128≤groupBits l ∧ groupBits l≤847472 := by
  have hs := PIRTailored.groupBits_bounds l
  have hc := catalogBits_bound l
  unfold groupBits
  omega

noncomputable def blockBits (l : ℕ) : ℕ := if l=0 then 8 else groupBits l*16^(l-1)

theorem blockBits_bound (l : ℕ) :
    4*blockBits l≤52967*PIRPricedBlocks.capacity l := by
  cases l with
  | zero => norm_num [blockBits,PIRPricedBlocks.capacity]
  | succ l =>
    calc
      4*blockBits (l+1)≤4*(847472*16^l) := by
        simpa [blockBits] using Nat.mul_le_mul_left 4
          (Nat.mul_le_mul_right (16^l) (groupBits_bounds (l+1)).2)
      _ =52967*PIRPricedBlocks.capacity (l+1) := by
        simp only [PIRPricedBlocks.capacity,pow_succ]
        ring

noncomputable def levelPrice (l : ℕ) : ℕ := if l=0 then 2 else
  ∑ t ∈ range (4*l-3), (4*l-4).choose t * price (pattern l t)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 16000000 in
theorem price_examples : levelPrice 0=2 ∧ levelPrice 1=13 ∧ levelPrice 2=115 := by
  decide +kernel

end PIRWide
