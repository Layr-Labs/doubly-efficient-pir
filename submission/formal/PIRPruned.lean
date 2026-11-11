/- Remove exactly zero public Fourier coefficients from the two-tail replies. -/
module
public import PIRKrawtchouk
public import PIRBlocks

@[expose] public section
open scoped BigOperators
open Finset PIRQuadratic PIRConcrete PIRSupport PIRReduction PIRVolume PIRKrawtchouk
namespace PIRPruned

def coefficientAt (l t : ℕ) : ZMod 3 :=
  ((2 : ZMod 3)^(4*l+2))⁻¹ * ((4 : ZMod 3)^l)⁻¹ *
    ∑ j ∈ range (4*l+3), (integer_lift l j : ZMod 3) *
      (kernel (4*l+2) t j : ZMod 3)

theorem coefficient_by_weight (l : ℕ) (u : Fin (4*l+2) → Bit) :
    ordinary_fourier (field_decoder l) u = coefficientAt l (weight u) := by
  have h := concrete_coefficient_formula l u
  simpa [coefficientAt, Fintype.card_fun, Fintype.card_fin, ZMod.card] using h

def activeWeight (l t : ℕ) : Prop :=
  (t ≤ l ∨ 4*l+2-l+1 ≤ t) ∧ coefficientAt l t ≠ 0

instance (l t : ℕ) : Decidable (activeWeight l t) := inferInstanceAs
  (Decidable ((t ≤ l ∨ 4*l+2-l+1 ≤ t) ∧ coefficientAt l t ≠ 0))

def activeOffsets (l : ℕ) : Finset (Fin (4*l+2) → Bit) :=
  (offsets l).filter (fun u => ordinary_fourier (field_decoder l) u ≠ 0)

theorem active_subset (l : ℕ) : activeOffsets l ⊆ offsets l := filter_subset _ _

theorem recover_filter {n : ℕ} (s : Finset (Fin n → Bit))
    (db c : (Fin n → Bit) → ZMod 3) (r i : Fin n → Bit) :
    recover_on (s.filter (fun u => c u ≠ 0)) db c r i = recover_on s db c r i := by
  unfold recover_on
  congr 1
  apply Finset.sum_subset (filter_subset _ _)
  intro u hu hnot
  have hz : c u = 0 := by
    by_contra h
    exact hnot (mem_filter.mpr ⟨hu,h⟩)
  rw [hz, zero_mul]

theorem concrete_pruned_correct (l : ℕ)
    (db : (Fin (4*l+2) → Bit) → ZMod 3) (r i : Fin (4*l+2) → Bit) :
    recover_on (activeOffsets l) db (ordinary_fourier (field_decoder l)) r i = db i := by
  rw [activeOffsets, recover_filter]
  exact concrete_tail_protocol_correct l db r i

theorem active_mem (l : ℕ) (u : Fin (4*l+2) → Bit) :
    u ∈ activeOffsets l ↔ activeWeight l (weight u) := by
  simp [activeOffsets, offsets, tails, activeWeight, coefficient_by_weight]

def activePrice (l : ℕ) : ℕ :=
  ∑ t ∈ range (4*l+3), if activeWeight l t then (4*l+2).choose t else 0

theorem active_card (l : ℕ) : (activeOffsets l).card = activePrice l := by
  have h := card_eq_sum_card_fiberwise (s := activeOffsets l) (t := range (4*l+3))
    (f := fun v => weight v) (by
      intro v hv
      apply mem_range.mpr
      change weight v < 4*l+3
      have hw := weight_le v
      omega)
  rw [h]
  unfold activePrice
  apply sum_congr rfl
  intro t ht
  by_cases ha : activeWeight l t
  · rw [ite_eq_left ha]
    have he : ((activeOffsets l).filter (fun v => weight v = t)) =
        univ.filter (fun v : Fin (4*l+2) → Bit => weight v = t) := by
      ext v
      simp only [mem_filter, active_mem, mem_univ, true_and]
      constructor
      · exact fun hv => hv.2
      · intro hv
        exact ⟨by simpa [hv] using ha, hv⟩
    rw [he, shell_card]
  · rw [ite_eq_right ha]
    have he : ((activeOffsets l).filter (fun v => weight v = t)) = ∅ := by
      ext v
      by_cases hv : weight v = t
      · simp [active_mem, hv, ha]
      · simp [active_mem, hv]
    rw [he]
    rfl

theorem activePrice_le_volume (l : ℕ) : activePrice l ≤ PIRGrowth.volume l := by
  rw [← active_card]
  exact (card_le_card (active_subset l)).trans (offsets_card_bound l)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 4000000 in
theorem level_three_price : activePrice 3 = 560 := by decide +kernel

def activeCost (levels : List ℕ) : ℕ := (levels.map activePrice).sum

theorem activeCost_le_cost (levels : List ℕ) :
    activeCost levels ≤ PIRBlocks.cost levels := by
  induction levels with
  | nil => simp [activeCost, PIRBlocks.cost]
  | cons l levels ih =>
    have h := activePrice_le_volume l
    simp only [activeCost, PIRBlocks.cost, List.map_cons, List.sum_cons]
    change activePrice l+activeCost levels ≤ PIRGrowth.volume l+PIRBlocks.cost levels
    omega

theorem selected_active_bound (l n : ℕ) :
    activeCost (PIRBlocks.plan l n) ≤ PIRGrowth.volume l :=
  (activeCost_le_cost _).trans (PIRBlocks.cost_bound l n)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 4000000 in
theorem full_cube_example :
    activeCost (PIRBlocks.plan 3 16384)=560 ∧
      PIRBlocks.cost (PIRBlocks.plan 3 16384)=576 := by
  have h : PIRBlocks.plan 3 16384 = [3] := by decide
  rw [h]
  constructor
  · simp [activeCost, level_three_price]
  · decide

end PIRPruned
