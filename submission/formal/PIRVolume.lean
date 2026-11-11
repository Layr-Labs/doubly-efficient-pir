/- Exact cardinalities for the two-tail query offsets. -/
module
public import PIRReduction
public import Mathlib.Data.Finset.Powerset

@[expose] public section
open scoped BigOperators
open Finset
open PIRQuadratic PIRSupport PIRReduction
namespace PIRVolume

def ones {n : ℕ} (v : Fin n → Bit) : Finset (Fin n) := univ.filter (fun j => v j = 1)

theorem weight_sum {n : ℕ} (v : Fin n → Bit) : weight v = ∑ j, (v j).val := by
  induction n with
  | zero => simp [weight]
  | succ n ih => rw [Fin.sum_univ_succ]; exact congrArg ((v 0).val + ·) (ih _)

theorem weight_card_ones {n : ℕ} (v : Fin n → Bit) : weight v = (ones v).card := by
  rw [weight_sum, ones, card_filter]
  apply sum_congr rfl
  intro j _
  have h : v j = 0 ∨ v j = 1 := by
    have hh := ZMod.val_lt (v j)
    have hi := ZMod.val_injective (n := 2)
    rcases (show (v j).val = 0 ∨ (v j).val = 1 by omega) with h | h
    · left; apply hi; simpa [ZMod.val_one_eq_one_mod] using h
    · right; apply hi; simpa [ZMod.val_one_eq_one_mod] using h
  rcases h with h | h <;> simp [h, ZMod.val_one_eq_one_mod]

theorem ones_injective {n : ℕ} : Function.Injective (ones (n := n)) := by
  intro v w h
  funext j
  have hh : v j = 1 ↔ w j = 1 := by
    simpa [ones] using (Finset.ext_iff.mp h j)
  have hv := ZMod.val_lt (v j)
  have hw := ZMod.val_lt (w j)
  apply ZMod.val_injective
  have hv1 : (v j).val = 1 ↔ v j = 1 := by
    constructor
    · intro h; apply ZMod.val_injective; simpa [ZMod.val_one_eq_one_mod] using h
    · intro h; simp [h, ZMod.val_one_eq_one_mod]
  have hw1 : (w j).val = 1 ↔ w j = 1 := by
    constructor
    · intro h; apply ZMod.val_injective; simpa [ZMod.val_one_eq_one_mod] using h
    · intro h; simp [h, ZMod.val_one_eq_one_mod]
  have he := hv1.trans (hh.trans hw1.symm)
  omega

end PIRVolume

namespace PIRVolume

def from_set {n : ℕ} (s : Finset (Fin n)) : Fin n → Bit :=
  fun j => if j ∈ s then 1 else 0

theorem ones_from_set {n : ℕ} (s : Finset (Fin n)) : ones (from_set s) = s := by
  ext j
  simp [ones, from_set]

theorem shell_card (n k : ℕ) :
    (univ.filter (fun v : Fin n → Bit => weight v = k)).card = n.choose k := by
  let s := univ.filter (fun v : Fin n → Bit => weight v = k)
  have him : s.image ones = (univ : Finset (Fin n)).powersetCard k := by
    ext t
    constructor
    · intro ht
      obtain ⟨v, hv, rfl⟩ := mem_image.mp ht
      apply mem_powersetCard.mpr
      refine ⟨subset_univ _, ?_⟩
      rw [← weight_card_ones]
      exact (mem_filter.mp hv).2
    · intro ht
      have hcard := (mem_powersetCard.mp ht).2
      apply mem_image.mpr
      refine ⟨from_set t, ?_, ones_from_set t⟩
      apply mem_filter.mpr
      refine ⟨mem_univ _, ?_⟩
      rw [weight_card_ones, ones_from_set, hcard]
  calc
    s.card = (s.image ones).card := (card_image_of_injective s ones_injective).symm
    _ = n.choose k := by rw [him, card_powersetCard]; simp

def ball (n k : ℕ) : Finset (Fin n → Bit) := univ.filter (fun v => weight v ≤ k)

theorem ball_card (n k : ℕ) : (ball n k).card = ∑ j ∈ range (k+1), n.choose j := by
  have h := card_eq_sum_card_fiberwise (s := ball n k) (t := range (k+1))
    (f := fun v => weight v) (by
      intro v hv
      apply mem_range.mpr
      change weight v < k+1
      exact Nat.lt_succ_of_le (mem_filter.mp hv).2)
  rw [h]
  apply sum_congr rfl
  intro j hj
  have he : ((ball n k).filter (fun v => weight v = j)) =
      univ.filter (fun v : Fin n → Bit => weight v = j) := by
    ext v
    simp only [ball, mem_filter, mem_univ, true_and]
    have hj' := mem_range.mp hj
    omega
  rw [he, shell_card]

end PIRVolume

namespace PIRVolume

def offset_code (l : ℕ) (u : Fin (4*l+2) → Bit) : Fin (4*l+3) → Bit :=
  if weight u ≤ l then Fin.cons 0 u else Fin.cons 1 (u+1)

theorem offset_code_injective (l : ℕ) : Function.Injective (offset_code l) := by
  intro u v h
  unfold offset_code at h
  by_cases hu : weight u ≤ l <;> by_cases hv : weight v ≤ l
  · simp only [ite_eq_left hu, ite_eq_left hv] at h
    have ht := congrArg (fun f => fun j : Fin (4*l+2) => f j.succ) h
    simpa using ht
  · simp only [ite_eq_left hu, ite_eq_right hv] at h
    have hh := congrArg (fun f => f 0) h
    norm_num at hh
  · simp only [ite_eq_right hu, ite_eq_left hv] at h
    have hh := congrArg (fun f => f 0) h
    norm_num at hh
  · simp only [ite_eq_right hu, ite_eq_right hv] at h
    have ht := congrArg (fun f => fun j : Fin (4*l+2) => f j.succ) h
    have he : u+1 = v+1 := by simpa only [Fin.cons_succ] using ht
    exact add_right_cancel he

theorem offset_code_weight (l : ℕ) (u : Fin (4*l+2) → Bit)
    (hu : tails l u) : weight (offset_code l u) ≤ l := by
  unfold offset_code
  by_cases h : weight u ≤ l
  · rw [ite_eq_left h]
    change (0:Bit).val + weight u ≤ l
    simpa using h
  · rw [ite_eq_right h]
    have hw := weight_complement u
    have ht : 4*l+2-l+1 ≤ weight u := (hu.resolve_left h)
    change (1:Bit).val + weight (u+1) ≤ l
    rw [ZMod.val_one_eq_one_mod]
    norm_num only [Nat.reduceMod]
    omega

theorem offsets_card_bound (l : ℕ) :
    (offsets l).card ≤ ∑ j ∈ range (l+1), (4*l+3).choose j := by
  have hsubset : (offsets l).image (offset_code l) ⊆ ball (4*l+3) l := by
    intro w hw
    obtain ⟨u, hu, rfl⟩ := mem_image.mp hw
    exact mem_filter.mpr ⟨mem_univ _, offset_code_weight l u (mem_filter.mp hu).2⟩
  calc
    (offsets l).card = ((offsets l).image (offset_code l)).card :=
      (card_image_of_injective _ (offset_code_injective l)).symm
    _ ≤ (ball (4*l+3) l).card := card_le_card hsubset
    _ = _ := ball_card _ _

end PIRVolume
