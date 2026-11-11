/- Reference four-record cost, retained for the finite pattern comparison. -/
module
public import PIRPricedBlocks
public import Mathlib.Data.Finset.Sigma
@[expose] public section
namespace PIRPacked
def readCost (k : ℕ) : ℕ := if k=3 then 5 else if k=4 then 7 else 2*k

theorem readCost_le (k : ℕ) : readCost k ≤ 2*k := by
  unfold readCost; split_ifs <;> omega

end PIRPacked
