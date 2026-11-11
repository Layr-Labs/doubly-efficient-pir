/- Public block selection: smaller actual reply volume without increasing root capacity. -/
module
public import PIRGrowth
public import Mathlib.Algebra.BigOperators.Group.List.Basic

@[expose] public section
open PIRGrowth
namespace PIRBlocks

def capacity (l : ℕ) : ℕ := 4*16^l

def cells (L : List ℕ) : ℕ := (L.map capacity).sum

def cost (L : List ℕ) : ℕ := (L.map volume).sum

def plan : ℕ → ℕ → List ℕ
  | 0, n => if n=0 then [] else [0]
  | l+1, n =>
      if n=0 then [] else
        let split := List.replicate (n / capacity l) l ++ plan l (n % capacity l)
        if volume (l+1) ≤ cost split then [l+1] else split

theorem capacity_pos (l : ℕ) : 0 < capacity l := by unfold capacity; positivity

theorem capacity_succ (l : ℕ) : capacity (l+1) = 16*capacity l := by
  simp only [capacity, pow_succ]
  ring

theorem plan_zero (l : ℕ) : plan l 0 = [] := by cases l <;> simp [plan]

theorem cells_append (A B : List ℕ) : cells (A++B)=cells A+cells B := by
  simp [cells]

theorem cost_append (A B : List ℕ) : cost (A++B)=cost A+cost B := by
  simp [cost]

theorem cells_replicate (a l : ℕ) : cells (List.replicate a l)=a*capacity l := by
  simp [cells, List.sum_replicate]

theorem cost_replicate (a l : ℕ) : cost (List.replicate a l)=a*volume l := by
  simp [cost, List.sum_replicate]

theorem cost_bound (l n : ℕ) : cost (plan l n) ≤ volume l := by
  cases l with
  | zero => by_cases hn : n=0 <;> simp [plan, hn, cost]
  | succ l =>
    by_cases hn : n=0
    · simp [plan, hn, cost]
    · simp only [plan, ite_eq_right hn]
      split_ifs with h
      · simp [cost]
      · exact (Nat.lt_of_not_ge h).le

theorem cells_bounds (l n : ℕ) (hn : n ≤ capacity l) :
    n ≤ cells (plan l n) ∧ cells (plan l n) ≤ capacity l := by
  induction l generalizing n with
  | zero =>
    by_cases hz : n=0
    · subst n; simp [plan, cells, capacity]
    · simpa [plan, hz, cells] using hn
  | succ l ih =>
    by_cases hz : n=0
    · subst n; simp [plan, cells]
    · have hp := capacity_pos l
      have hr : n % capacity l < capacity l := Nat.mod_lt n hp
      have hc := ih (n % capacity l) hr.le
      have he : n / capacity l * capacity l + n % capacity l = n := by
        simpa [Nat.mul_comm] using Nat.div_add_mod n (capacity l)
      simp only [plan, ite_eq_right hz]
      split_ifs with h
      · simpa [cells] using hn
      · rw [cells_append, cells_replicate]
        constructor
        · omega
        · rw [capacity_succ] at hn ⊢
          by_cases hzero : n % capacity l=0
          · simp only [hzero, plan_zero, cells, List.map_nil, List.sum_nil, add_zero]
            omega
          · have ha : n / capacity l ≤ 15 := by
              by_contra hbad
              have h16 : 16 ≤ n / capacity l := by omega
              have hm := Nat.mul_le_mul_right (capacity l) h16
              omega
            have hm := Nat.mul_le_mul_right (capacity l) ha
            omega

theorem levels_bound (l n : ℕ) : ∀ j ∈ plan l n, j ≤ l := by
  induction l generalizing n with
  | zero => by_cases hn : n=0 <;> simp [plan, hn]
  | succ l ih =>
    by_cases hn : n=0
    · simp [plan, hn]
    · simp only [plan, ite_eq_right hn]
      split_ifs with h
      · simp
      · intro j hj
        rcases List.mem_append.mp hj with hj | hj
        · have he := (List.mem_replicate.mp hj).2
          omega
        · have hh := ih (n % capacity l) j hj
          omega

theorem plan_length (l n : ℕ) (hn : n ≤ capacity l) :
    (plan l n).length ≤ 16*l+1 := by
  induction l generalizing n with
  | zero => by_cases hz : n=0 <;> simp [plan, hz]
  | succ l ih =>
    by_cases hz : n=0
    · simp [plan, hz]
    · have hp := capacity_pos l
      have hr := Nat.mod_lt n hp
      have hc := ih (n % capacity l) hr.le
      have he : n / capacity l * capacity l + n % capacity l = n := by
        simpa [Nat.mul_comm] using Nat.div_add_mod n (capacity l)
      have ha : n / capacity l ≤ 16 := by
        by_contra hbad
        have h17 : 17 ≤ n / capacity l := by omega
        have hm := Nat.mul_le_mul_right (capacity l) h17
        rw [capacity_succ] at hn
        omega
      simp only [plan, ite_eq_right hz]
      split_ifs with h
      · simp
      · simp only [List.length_append, List.length_replicate]
        omega

theorem capacity_dvd {a b : ℕ} (h : b ≤ a) : capacity b ∣ capacity a := by
  refine ⟨16^(a-b), ?_⟩
  have he : a = b+(a-b) := by omega
  change 4*16^a = (4*16^b)*16^(a-b)
  conv_lhs => rw [he, pow_add]
  ring

theorem plan_sorted (l n : ℕ) : (plan l n).Pairwise (fun a b => b ≤ a) := by
  induction l generalizing n with
  | zero => by_cases hn : n=0 <;> simp [plan, hn]
  | succ l ih =>
    by_cases hn : n=0
    · simp [plan, hn]
    · simp only [plan, ite_eq_right hn]
      split_ifs with h
      · simp
      · rw [List.pairwise_append]
        refine ⟨?_, ih _, ?_⟩
        · simp
        · intro a ha b hb
          have he := (List.mem_replicate.mp ha).2
          subst a
          exact levels_bound l _ b hb

theorem cost_recurrence (l n : ℕ) (hn : n ≠ 0) :
    cost (plan (l+1) n) =
      min (volume (l+1))
        ((n/capacity l)*volume l + cost (plan l (n%capacity l))) := by
  simp only [plan, ite_eq_right hn]
  rw [← cost_replicate, ← cost_append]
  split_ifs with h
  · simp only [cost, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil,
      Nat.add_zero]
    exact (Nat.min_eq_left h).symm
  · exact (Nat.min_eq_right (Nat.le_of_lt (Nat.lt_of_not_ge h))).symm

theorem five_bit_example : cost (plan 1 5)=2 ∧ cells (plan 1 5)=8 := by decide

theorem sixty_five_bit_example : cost (plan 2 65)=9 ∧ cells (plan 2 65)=68 := by decide

def queryBits (L : List ℕ) : ℕ := (L.map (fun j => 4*j+2)).sum

theorem queryBits_le (L : List ℕ) (l : ℕ) (h : ∀ j ∈ L, j ≤ l) :
    queryBits L ≤ L.length*(4*l+2) := by
  induction L with
  | nil => simp [queryBits]
  | cons a L ih =>
    have ha := h a (by simp)
    have hh : ∀ j ∈ L, j ≤ l := by intro j hj; exact h j (by simp [hj])
    have hc := ih hh
    simp only [queryBits, List.map_cons, List.sum_cons, List.length_cons,
      Nat.add_mul, Nat.one_mul]
    change 4*a+2+queryBits L ≤ L.length*(4*l+2)+(4*l+2)
    omega

theorem queryBits_bound (l n : ℕ) (hn : n ≤ capacity l) :
    queryBits (plan l n) ≤ (16*l+1)*(4*l+2) :=
  (queryBits_le _ l (levels_bound l n)).trans
    (Nat.mul_le_mul_right _ (plan_length l n hn))

theorem capacity_dvd_cells (L : List ℕ) (b : ℕ) (h : ∀ a ∈ L, b ≤ a) :
    capacity b ∣ cells L := by
  induction L with
  | nil => simp [cells]
  | cons a L ih =>
    have ha := capacity_dvd (h a (by simp))
    have hh : ∀ j ∈ L, b ≤ j := by intro j hj; exact h j (by simp [hj])
    simpa [cells] using dvd_add ha (ih hh)

theorem prefix_aligned (l n : ℕ) (A B : List ℕ) (b : ℕ)
    (h : plan l n = A++b::B) : capacity b ∣ cells A := by
  apply capacity_dvd_cells
  intro a ha
  have hs := plan_sorted l n
  rw [h, List.pairwise_append] at hs
  exact hs.2.2 a ha b (by simp)

theorem prefix_bits_aligned (l n : ℕ) (A B : List ℕ) (b : ℕ)
    (h : plan l n = A++b::B) : 2*capacity b ∣ 2*cells A := by
  obtain ⟨k,hk⟩ := prefix_aligned l n A B b h
  refine ⟨k, ?_⟩
  rw [hk]
  ring

theorem bit_capacity (l : ℕ) : 2*capacity l = 2^(4*l+3) := by
  calc
    2*capacity l = 8*16^l := by unfold capacity; ring
    _ = 2^3*(2^4)^l := by norm_num
    _ = 2^(3+4*l) := by rw [pow_add, pow_mul]
    _ = _ := by congr 1; omega

end PIRBlocks
