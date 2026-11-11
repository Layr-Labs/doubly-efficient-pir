/- Guard packed-read minimization by exact total communication. -/
module
public import PIRTailored

@[expose] public section
namespace PIRWirePlan
open PIRPricedBlocks

def comm (s : ℕ → ℕ) (A : List ℕ) : ℕ := 2*queryBits A+2*cost s A

def select (s e : ℕ → ℕ) (l n : ℕ) : List ℕ :=
  if comm s (plan s l n) ≤ comm s (plan e l n)
    then plan s l n else plan e l n

theorem probes_le (s e : ℕ → ℕ) (l n : ℕ) :
    cost s (select s e l n) ≤ cost s (plan e l n) := by
  unfold select
  split_ifs
  · exact plan_comparison s e l n
  · exact le_rfl

theorem comm_le (s e : ℕ → ℕ) (l n : ℕ) :
    comm s (select s e l n) ≤ comm s (plan e l n) := by
  unfold select
  split_ifs with h
  · exact h
  · exact le_rfl

theorem cells_bounds (s e : ℕ → ℕ) (l n : ℕ) (h : n≤capacity l) :
    n≤cells (select s e l n) ∧ cells (select s e l n)≤capacity l := by
  unfold select
  split_ifs <;> exact PIRPricedBlocks.cells_bounds l n h

theorem levels_bound (s e : ℕ → ℕ) (l n : ℕ) :
    ∀ j ∈ select s e l n, j≤l := by
  unfold select
  split_ifs <;> exact PIRPricedBlocks.levels_bound l n

theorem length_bound (s e : ℕ → ℕ) (l n : ℕ) (h : n≤capacity l) :
    (select s e l n).length≤16*l+1 := by
  unfold select
  split_ifs <;> exact PIRPricedBlocks.plan_length l n h

theorem sorted (s e : ℕ → ℕ) (l n : ℕ) :
    (select s e l n).Pairwise (fun a b => b≤a) := by
  unfold select
  split_ifs <;> exact PIRPricedBlocks.plan_sorted l n

theorem raw_bound (s e : ℕ → ℕ) (l n : ℕ) (h : n≤capacity l) :
    cost PIRGrowth.volume (select s e l n)≤(16*l+1)*PIRGrowth.volume l := by
  unfold select
  split_ifs <;> exact raw_plan_bound _ l n h

theorem query_bound (s e : ℕ → ℕ) (l n : ℕ) (h : n≤capacity l) :
    queryBits (select s e l n)≤(16*l+1)*(4*l+2) := by
  unfold select
  split_ifs <;> exact queryBits_bound l n h

noncomputable def selected := select PIRNibble.nibblePrice PIRPruned.activePrice

set_option maxRecDepth 100000 in
set_option maxHeartbeats 4000000 in
theorem strict_example :
    select PIRNibble.nibblePrice PIRPruned.activePrice 3 8333=[3] ∧
    2*cost PIRNibble.nibblePrice (plan PIRPruned.activePrice 3 8333)=1928 ∧
    2*cost PIRNibble.nibblePrice [3]=1924 ∧
    comm PIRNibble.nibblePrice (plan PIRPruned.activePrice 3 8333)=2128 ∧
    comm PIRNibble.nibblePrice [3]=1952 := by
  have e0 : PIRPruned.activePrice 0=1 := by decide +kernel
  have e1 : PIRPruned.activePrice 1=8 := by decide +kernel
  have e2 : PIRPruned.activePrice 2=67 := by decide +kernel
  have e3 := PIRPruned.level_three_price
  obtain ⟨s0,s1,s2,s3⟩ := PIRNibble.price_examples
  norm_num [select, comm, plan, cost, queryBits, capacity,e0,e1,e2,e3,s0,s1,s2,s3]

end PIRWirePlan
