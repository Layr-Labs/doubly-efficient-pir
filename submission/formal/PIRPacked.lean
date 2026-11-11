/- Fixed-width ternary group codes and per-group probe accounting. -/
module
public import PIRPricedBlocks
public import Mathlib.Data.Finset.Sigma

@[expose] public section
open scoped BigOperators
open Finset
namespace PIRPacked

def code3 (x y z : Fin 3) : ℕ := x.val+3*y.val+9*z.val
def code4 (x y z w : Fin 3) : ℕ := x.val+3*y.val+9*z.val+27*w.val

theorem code3_bound (x y z : Fin 3) : code3 x y z < 32 := by
  have hx := x.isLt; have hy := y.isLt; have hz := z.isLt
  unfold code3; omega

theorem code3_decode (x y z : Fin 3) :
    code3 x y z % 3=x.val ∧ code3 x y z / 3 % 3=y.val ∧
      code3 x y z / 9 % 3=z.val := by
  have hx := x.isLt; have hy := y.isLt; have hz := z.isLt
  unfold code3; omega

theorem code4_bound (x y z w : Fin 3) : code4 x y z w < 128 := by
  have hx := x.isLt; have hy := y.isLt; have hz := z.isLt; have hw := w.isLt
  unfold code4; omega

theorem code4_decode (x y z w : Fin 3) :
    code4 x y z w % 3=x.val ∧ code4 x y z w / 3 % 3=y.val ∧
      code4 x y z w / 9 % 3=z.val ∧ code4 x y z w / 27 % 3=w.val := by
  have hx := x.isLt; have hy := y.isLt; have hz := z.isLt; have hw := w.isLt
  unfold code4; omega

def readCost (k : ℕ) : ℕ := if k=3 then 5 else if k=4 then 7 else 2*k

theorem readCost_le (k : ℕ) : readCost k ≤ 2*k := by
  unfold readCost; split_ifs <;> omega

theorem readCost_three : readCost 3=5 := by decide
theorem readCost_four : readCost 4=7 := by decide

def groupedActive {α : Type*} [Fintype α] (s : α → Finset (Fin 4)) : ℕ :=
  ∑ a, (s a).card

def groupedProbes {α : Type*} [Fintype α] (s : α → Finset (Fin 4)) : ℕ :=
  ∑ a, readCost (s a).card

theorem grouped_bound {α : Type*} [Fintype α] (s : α → Finset (Fin 4)) :
    groupedProbes s ≤ 2*groupedActive s := by
  unfold groupedProbes groupedActive
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun a _ => readCost_le _)

theorem grouped_card {α : Type*} [Fintype α] (s : α → Finset (Fin 4)) :
    (Finset.univ.sigma s).card=groupedActive s := by simp [groupedActive]

theorem grouped_sum {α : Type*} [Fintype α]
    (s : α → Finset (Fin 4)) (f : α → Fin 4 → ZMod 3) :
    ∑ a, ∑ x ∈ s a, f a x = ∑ z ∈ Finset.univ.sigma s, f z.1 z.2 := by
  rw [Finset.sum_sigma]

noncomputable def groupSize (l t : ℕ) : ℕ :=
  (if PIRPruned.activeWeight l t then 1 else 0)+
  2*(if PIRPruned.activeWeight l (t+1) then 1 else 0)+
  (if PIRPruned.activeWeight l (t+2) then 1 else 0)

noncomputable def packedPrice (l : ℕ) : ℕ :=
  ∑ t ∈ range (4*l+1), (4*l).choose t * readCost (groupSize l t)

theorem groupSize_bound (l t : ℕ) : groupSize l t ≤ 4 := by
  unfold groupSize; split_ifs <;> omega

set_option maxRecDepth 100000 in
set_option maxHeartbeats 8000000 in
theorem packed_examples : packedPrice 0=2 ∧ packedPrice 1=15 ∧
    packedPrice 2=124 ∧ packedPrice 3=1029 := by decide +kernel

end PIRPacked
