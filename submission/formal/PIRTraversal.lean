/- Subset-tree traversal and the quadratic updates for maintained query registers. -/
module
public import PIRVolume
public import PIRCounter
public import Mathlib.Data.Finset.Max

@[expose] public section
open scoped BigOperators
open Finset PIRQuadratic PIRSupport PIRVolume
namespace PIRTraversal

noncomputable def parent {n : ℕ} (S : Finset (Fin n)) : Finset (Fin n) :=
  if h : S.Nonempty then S.erase (S.max' h) else ∅

theorem parent_reconstruct {n : ℕ} (S : Finset (Fin n)) (h : S.Nonempty) :
    insert (S.max' h) (parent S) = S := by
  simp [parent, h, Finset.insert_erase (Finset.max'_mem S h)]

theorem parent_card {n : ℕ} (S : Finset (Fin n)) (h : S.Nonempty) :
    (parent S).card + 1 = S.card := by
  simp only [parent, dite_eq_left h]
  exact Finset.card_erase_add_one (Finset.max'_mem S h)

theorem parent_members_lt {n : ℕ} (S : Finset (Fin n)) (h : S.Nonempty)
    (i : Fin n) (hi : i ∈ parent S) : i < S.max' h := by
  simp only [parent, dite_eq_left h] at hi
  exact Finset.lt_max'_of_mem_erase_max' S h hi

theorem parent_insert {n : ℕ} (S : Finset (Fin n)) (j : Fin n)
    (hj : ∀ i ∈ S, i < j) : parent (insert j S) = S := by
  have hn : j ∉ S := by intro h; exact (lt_irrefl j) (hj j h)
  have he : (insert j S).Nonempty := ⟨j, mem_insert_self _ _⟩
  have hm : (insert j S).max' he = j := by
    apply le_antisymm
    · apply Finset.max'_le
      intro i hi
      rcases mem_insert.mp hi with rfl | hi
      · exact le_rfl
      · exact (hj i hi).le
    · exact Finset.le_max' _ _ (mem_insert_self _ _)
  simp [parent, he, hm, hn]

def nodes (n k : ℕ) : Finset (Finset (Fin n)) := univ.filter (fun S => S.card ≤ k)

theorem root_mem_nodes (n k : ℕ) : (∅ : Finset (Fin n)) ∈ nodes n k := by
  simp [nodes]

theorem parent_mem_nodes {n k : ℕ} (S : Finset (Fin n)) (hs : S ∈ nodes n k) :
    parent S ∈ nodes n k := by
  by_cases h : S.Nonempty
  · have hc := parent_card S h
    have hh : S.card ≤ k := (mem_filter.mp hs).2
    simp only [nodes, mem_filter, mem_univ, true_and]
    omega
  · simp [parent, h, root_mem_nodes]

theorem tree_edges_count (n k : ℕ) :
    ((nodes n k).erase ∅).card + 1 = (nodes n k).card :=
  Finset.card_erase_add_one (root_mem_nodes n k)

theorem from_set_weight {n : ℕ} (S : Finset (Fin n)) :
    weight (from_set S) = S.card := by
  rw [weight_card_ones, ones_from_set]

theorem insert_mask {n : ℕ} (S : Finset (Fin n)) (j : Fin n) (hj : j ∉ S) :
    from_set (insert j S) = from_set S + Pi.single j (1 : Bit) := by
  funext i
  by_cases h : i = j
  · subst i
    simp [from_set, hj]
  · simp [from_set, h]

theorem quadratic_basis {n : ℕ} (j : Fin n) :
    quadratic (Pi.single j (1 : Bit)) = 1 := by
  induction n with
  | zero => exact Fin.elim0 j
  | succ n ih =>
    refine Fin.cases ?_ (fun k => ?_) j
    · have he : Pi.single (0 : Fin (n+1)) (1 : Bit) =
          (Fin.cons (1 : Bit) (0 : Fin n → Bit) : Fin (n+1) → Bit) := by
        funext i
        refine Fin.cases (by simp) (fun k => by simp) i
      rw [he]
      change (1 : Bit) + 1 * parity (0 : Fin n → Bit) +
        quadratic (0 : Fin n → Bit) = 1
      rw [parity_zero, quadratic_zero]
      simp
    · have he : (Pi.single k.succ (1 : Bit) : Fin (n+1) → Bit) =
          (Fin.cons (0 : Bit) (Pi.single k (1 : Bit)) : Fin (n+1) → Bit) := by
        funext i
        refine Fin.cases (by simp) (fun q => by simp [Pi.single_apply]) i
      rw [he]
      simpa [quadratic] using ih k

theorem parity_flip {n : ℕ} (x : Fin n → Bit) (j : Fin n) :
    parity (x + Pi.single j (1 : Bit)) = parity x + 1 := by
  rw [parity_add, parity_basis]

theorem quadratic_flip {n : ℕ} (x : Fin n → Bit) (j : Fin n) :
    quadratic (x + Pi.single j (1 : Bit)) =
      quadratic x + parity x + x j + 1 := by
  rw [quadratic_add, quadratic_basis]
  simp only [polar, dot_comm x, dot_basis, parity_basis, mul_one]
  ring

def cachedStep (p q oldBit : Bit) : Bit × Bit :=
  (p+1, q+p+oldBit+1)

theorem cachedStep_spec {n : ℕ} (x : Fin n → Bit) (j : Fin n) :
    cachedStep (parity x) (quadratic x) (x j) =
      (parity (x + Pi.single j 1), quadratic (x + Pi.single j 1)) := by
  simp only [cachedStep, parity_flip, quadratic_flip]

theorem cachedStep_twice (p q oldBit : Bit) :
    let next := cachedStep p q oldBit
    cachedStep next.1 next.2 (oldBit+1) = (p,q) := by
  revert p q oldBit
  decide

theorem address_insert {n : ℕ} (q : Fin n → Bit) (S : Finset (Fin n))
    (j : Fin n) (hj : j ∉ S) :
    q + from_set (insert j S) = (q + from_set S) + Pi.single j 1 := by
  rw [insert_mask S j hj, add_assoc]

theorem from_set_injective {n : ℕ} : Function.Injective (from_set (n := n)) := by
  intro S T h
  have hh := congrArg ones h
  simpa only [ones_from_set] using hh

theorem from_set_ones {n : ℕ} (v : Fin n → Bit) : from_set (ones v) = v := by
  apply ones_injective
  rw [ones_from_set]

theorem nodes_image (n k : ℕ) : (nodes n k).image from_set = ball n k := by
  ext v
  constructor
  · intro hv
    obtain ⟨S, hS, rfl⟩ := mem_image.mp hv
    simpa [nodes, ball, from_set_weight] using hS
  · intro hv
    refine mem_image.mpr ⟨ones v, ?_, from_set_ones v⟩
    simpa [nodes, ball, ← weight_card_ones] using hv

theorem nodes_card (n k : ℕ) :
    (nodes n k).card = ∑ j ∈ range (k+1), n.choose j := by
  calc
    (nodes n k).card = ((nodes n k).image from_set).card :=
      (card_image_of_injective _ from_set_injective).symm
    _ = (ball n k).card := by rw [nodes_image]
    _ = _ := ball_card n k

theorem edge_toggle_bound (n k : ℕ) :
    2 * ((nodes n k).erase ∅).card ≤ 2 * (nodes n k).card := by
  have h := tree_edges_count n k
  omega

end PIRTraversal
