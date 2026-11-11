/- Binary ripple counters: exact updates and aggregate digit visits. -/
module
public import PIRQuadratic

@[expose] public section
namespace PIRCounter

structure Result where
  bits : List Bool
  visits : ℕ
  carry : Bool

/-- Least-significant bit first. Each visited list cell is one counter digit. -/
def increment : List Bool → Result
  | [] => ⟨[], 0, true⟩
  | false :: xs => ⟨true :: xs, 1, false⟩
  | true :: xs =>
      let r := increment xs
      ⟨false :: r.bits, r.visits + 1, r.carry⟩

def ones : List Bool → ℕ
  | [] => 0
  | false :: xs => ones xs
  | true :: xs => ones xs + 1

def value : List Bool → ℕ
  | [] => 0
  | false :: xs => 2 * value xs
  | true :: xs => 2 * value xs + 1

theorem ones_le_length (xs : List Bool) : ones xs ≤ xs.length := by
  induction xs with
  | nil => simp [ones]
  | cons x xs ih => cases x <;> simp [ones] <;> omega

theorem increment_length (xs : List Bool) : (increment xs).bits.length = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih => cases x <;> simp [increment, ih]

theorem increment_potential (xs : List Bool) :
    (increment xs).visits + ones (increment xs).bits ≤ ones xs + 2 := by
  induction xs with
  | nil => simp [increment, ones]
  | cons x xs ih => cases x <;> simp [increment, ones] <;> omega

theorem increment_value (xs : List Bool) :
    value (increment xs).bits +
      (if (increment xs).carry then 2 ^ xs.length else 0) = value xs + 1 := by
  induction xs with
  | nil => simp [increment, value]
  | cons x xs ih =>
    cases x
    · simp [increment, value]
    · simp only [increment, value, List.length_cons, pow_succ]
      cases hc : (increment xs).carry <;> simp [hc] at ih ⊢ <;> omega

structure Run where
  bits : List Bool
  visits : ℕ

def run : ℕ → List Bool → Run
  | 0, xs => ⟨xs, 0⟩
  | n + 1, xs =>
      let i := increment xs
      let r := run n i.bits
      ⟨r.bits, i.visits + r.visits⟩

theorem run_potential (n : ℕ) (xs : List Bool) :
    (run n xs).visits + ones (run n xs).bits ≤ ones xs + 2 * n := by
  induction n generalizing xs with
  | zero => simp [run]
  | succ n ih =>
    have hi := increment_potential xs
    have hr := ih (increment xs).bits
    simp only [run]
    omega

theorem run_visits (n : ℕ) (xs : List Bool) :
    (run n xs).visits ≤ 2 * n + xs.length := by
  have hp := run_potential n xs
  have hl := ones_le_length xs
  omega

theorem value_lt (xs : List Bool) : value xs < 2 ^ xs.length := by
  induction xs with
  | nil => simp [value]
  | cons x xs ih => cases x <;> simp [value, pow_succ] <;> omega

theorem increment_mod (xs : List Bool) :
    value (increment xs).bits = (value xs + 1) % (2 ^ xs.length) := by
  have hi := increment_value xs
  have hb := value_lt (increment xs).bits
  rw [increment_length] at hb
  cases hc : (increment xs).carry
  · simp [hc] at hi
    rw [← hi, Nat.mod_eq_of_lt hb]
  · simp [hc] at hi
    have hm := congrArg (fun x => x % (2 ^ xs.length)) hi
    simpa only [Nat.add_mod_right, Nat.mod_eq_of_lt hb] using hm

theorem run_length (n : ℕ) (xs : List Bool) : (run n xs).bits.length = xs.length := by
  induction n generalizing xs with
  | zero => rfl
  | succ n ih => simp only [run, ih, increment_length]

theorem run_value (n : ℕ) (xs : List Bool) :
    value (run n xs).bits = (value xs + n) % (2 ^ xs.length) := by
  induction n generalizing xs with
  | zero => simpa [run] using (Nat.mod_eq_of_lt (value_lt xs)).symm
  | succ n ih =>
    simp only [run]
    rw [ih, increment_length, increment_mod, Nat.mod_add_mod]
    congr 1
    omega

theorem zero_initial_visits (n w : ℕ) :
    (run n (List.replicate w false)).visits ≤ 2 * n := by
  have ho : ones (List.replicate w false) = 0 := by
    induction w with
    | zero => rfl
    | succ w ih => simpa [List.replicate_succ, ones] using ih
  have hp := run_potential n (List.replicate w false)
  rw [ho] at hp
  omega

theorem overflow_iff (xs : List Bool) :
    (increment xs).carry = true ↔ value xs + 1 = 2 ^ xs.length := by
  have hi := increment_value xs
  have hb := value_lt xs
  have hn := value_lt (increment xs).bits
  rw [increment_length] at hn
  cases hc : (increment xs).carry <;> simp [hc] at hi ⊢ <;> omega

/-- Explicit cost accumulation for the same sequence of ripple increments. -/
def runCost (cost : List Bool → ℕ) : ℕ → List Bool → ℕ
  | 0, _ => 0
  | n + 1, xs => cost xs + runCost cost n (increment xs).bits

theorem charged_potential (cost : List Bool → ℕ) (price : ℕ)
    (hc : ∀ xs, cost xs ≤ price * ((increment xs).visits + 1))
    (n : ℕ) (xs : List Bool) :
    runCost cost n xs + price * ones (run n xs).bits ≤
      price * (ones xs + 3 * n) := by
  induction n generalizing xs with
  | zero => simp [runCost, run]
  | succ n ih =>
    have hi := increment_potential xs
    have hr := ih (increment xs).bits
    simp only [runCost, run]
    calc
      cost xs + runCost cost n (increment xs).bits +
          price * ones (run n (increment xs).bits).bits ≤
          price * ((increment xs).visits + 1) +
            price * (ones (increment xs).bits + 3 * n) := by
              have hh := Nat.add_le_add (hc xs) hr
              simpa only [Nat.add_assoc] using hh
      _ = price * ((increment xs).visits + ones (increment xs).bits + 1 + 3 * n) := by ring
      _ ≤ price * (ones xs + 3 * (n + 1)) :=
        Nat.mul_le_mul_left price (by omega)

theorem charged_run_bound (cost : List Bool → ℕ) (price : ℕ)
    (hc : ∀ xs, cost xs ≤ price * ((increment xs).visits + 1))
    (n : ℕ) (xs : List Bool) :
    runCost cost n xs ≤ price * (3 * n + xs.length) := by
  have hp := charged_potential cost price hc n xs
  have hl := ones_le_length xs
  calc
    runCost cost n xs ≤ runCost cost n xs + price * ones (run n xs).bits := Nat.le_add_right _ _
    _ ≤ price * (ones xs + 3 * n) := hp
    _ ≤ price * (3 * n + xs.length) := Nat.mul_le_mul_left price (by omega)

end PIRCounter
