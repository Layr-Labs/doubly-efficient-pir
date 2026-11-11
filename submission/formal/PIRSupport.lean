/- Rational Fourier support of the product in the two Hamming tails. This is a support theorem, not an implementation runtime theorem. -/
module
public import PIRConcrete

@[expose] public section

open scoped BigOperators
open Finset

namespace PIRSupport
open PIRQuadratic PIRConcrete

def qsign (a : Bit) : ℚ := if a = 0 then 1 else -1

theorem qsign_add (a b : Bit) : qsign (a + b) = qsign a * qsign b := by
  have hbit : ∀ a : Bit, a = 0 ∨ a = 1 := by decide
  have htwo : (2 : Bit) = 0 := by decide
  rcases hbit a with rfl | rfl <;> rcases hbit b with rfl | rfl <;>
    norm_num [qsign, bit_add_self, htwo]; exact htwo

theorem qsign_val (a : Bit) : qsign a = 1 - 2 * (a.val : ℚ) := by
  have hbit : a = 0 ∨ a = 1 := by
    have hh : ∀ a : Bit, a = 0 ∨ a = 1 := by decide
    exact hh a
  have hv : (1 : Bit).val = 1 := by decide
  rcases hbit with rfl | rfl <;> norm_num [qsign, hv]

theorem dot_add_left {n : ℕ} (u a v : Fin n → Bit) :
    dot (u + a) v = dot u v + dot a v := by
  rw [dot_comm (u + a) v, dot_add_right, dot_comm v u, dot_comm v a]

def qcharacter {n : ℕ} (u : Fin n → Bit) : AddChar (Fin n → Bit) ℚ where
  toFun v := qsign (dot u v)
  map_zero_eq_one' := by rw [dot_zero_right]; decide
  map_add_eq_mul' a b := by rw [dot_add_right, qsign_add]

theorem qcharacter_zero_iff {n : ℕ} (u : Fin n → Bit) : qcharacter u = 0 ↔ u = 0 := by
  constructor
  · intro h
    by_contra hu
    have hh : ¬ ∀ j, u j = 0 := by
      intro hz
      apply hu
      funext j
      exact hz j
    obtain ⟨j, hj⟩ := not_forall.mp hh
    have hc := congrArg (fun f : AddChar (Fin n → Bit) ℚ => f (Pi.single j (1 : Bit))) h
    have hb : qsign (1 : Bit) = (1 : ℚ) := by
      simpa [qcharacter, dot_comm u, dot_basis, bit_nonzero_one _ hj] using hc
    have hn : qsign (1 : Bit) ≠ (1 : ℚ) := by decide
    exact hn hb
  · intro h
    subst u
    ext v
    simp [qcharacter, dot_comm (0 : Fin n → Bit), dot_zero_right, qsign]

def raw_fourier {n : ℕ} (f : (Fin n → Bit) → ℚ) (u : Fin n → Bit) : ℚ :=
  ∑ v, f v * qsign (dot u v)

theorem raw_constant {n : ℕ} (u : Fin n → Bit) :
    raw_fourier (fun _ => 1) u = if u = 0 then (Fintype.card (Fin n → Bit) : ℚ) else 0 := by
  classical
  have h := AddChar.sum_eq_ite (qcharacter u)
  simp only [qcharacter_zero_iff] at h
  simpa [raw_fourier, qcharacter] using h

theorem raw_add {n : ℕ} (f g : (Fin n → Bit) → ℚ) (u : Fin n → Bit) :
    raw_fourier (fun v => f v + g v) u = raw_fourier f u + raw_fourier g u := by
  simp only [raw_fourier, add_mul, Finset.sum_add_distrib]

theorem raw_scale {n : ℕ} (f : (Fin n → Bit) → ℚ) (a : ℚ) (u : Fin n → Bit) :
    raw_fourier (fun v => a * f v) u = a * raw_fourier f u := by
  simp only [raw_fourier, Finset.mul_sum, mul_assoc]

theorem raw_char_shift {n : ℕ} (f : (Fin n → Bit) → ℚ) (a u : Fin n → Bit) :
    raw_fourier (fun v => f v * qsign (dot a v)) u = raw_fourier f (u + a) := by
  unfold raw_fourier
  apply Finset.sum_congr rfl
  intro v hv
  rw [dot_add_left, qsign_add]
  ring

def sign_sum {n : ℕ} (v : Fin n → Bit) : ℚ := ∑ j, qsign (v j)

theorem raw_sign_sum {n : ℕ} (f : (Fin n → Bit) → ℚ) (u : Fin n → Bit) :
    raw_fourier (fun v => f v * sign_sum v) u =
      ∑ j, raw_fourier f (u + Pi.single j (1 : Bit)) := by
  unfold raw_fourier sign_sum
  simp only [Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j hj
  apply Finset.sum_congr rfl
  intro v hv
  rw [dot_add_left, dot_basis, qsign_add]
  ring

theorem dot_ones {n : ℕ} (v : Fin n → Bit) : dot (1 : Fin n → Bit) v = parity v := by
  rw [dot_comm]
  change dot v (constant (n := n) 1) = _
  rw [dot_constant, mul_one]

theorem raw_parity_shift {n : ℕ} (f : (Fin n → Bit) → ℚ) (u : Fin n → Bit) :
    raw_fourier (fun v => f v * qsign (parity v)) u = raw_fourier f (u + 1) := by
  have h : (fun v => f v * qsign (parity v)) =
      (fun v => f v * qsign (dot (1 : Fin n → Bit) v)) := by
    funext v
    rw [dot_ones]
  rw [h, raw_char_shift]

theorem weight_sum {n : ℕ} (v : Fin n → Bit) : weight v = ∑ j, (v j).val := by
  induction n with
  | zero => simp [weight]
  | succ n ih =>
    rw [Fin.sum_univ_succ]
    change (v 0).val + weight (fun j : Fin n => v j.succ) = _
    rw [ih]

theorem weight_basis {n : ℕ} (j : Fin n) : weight (Pi.single j (1 : Bit)) = 1 := by
  simp [weight_sum, Pi.single_apply, apply_ite]
  decide

theorem bit_val_add_le (a b : Bit) : (a + b).val ≤ a.val + b.val := by
  revert a b
  decide

theorem weight_add_le {n : ℕ} (u v : Fin n → Bit) : weight (u + v) ≤ weight u + weight v := by
  induction n with
  | zero => exact le_rfl
  | succ n ih =>
    change (u 0 + v 0).val + weight (fun j : Fin n => u j.succ + v j.succ) ≤
      ((u 0).val + weight (fun j : Fin n => u j.succ)) +
        ((v 0).val + weight (fun j : Fin n => v j.succ))
    have hh := bit_val_add_le (u 0) (v 0)
    have ht : weight (fun j : Fin n => u j.succ + v j.succ) ≤
        weight (fun j : Fin n => u j.succ) + weight (fun j : Fin n => v j.succ) := ih _ _
    omega

theorem weight_complement {n : ℕ} (u : Fin n → Bit) : weight (u + 1) + weight u = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change ((u 0 + 1 : Bit).val + weight (fun j : Fin n => u j.succ + 1)) +
      ((u 0).val + weight (fun j : Fin n => u j.succ)) = n + 1
    have hb : ∀ a : Bit, (a + 1).val + a.val = 1 := by decide
    have hh := hb (u 0)
    have ht : weight (fun j : Fin n => u j.succ + 1) +
        weight (fun j : Fin n => u j.succ) = n := ih _
    omega

def tails {n : ℕ} (k : ℕ) (u : Fin n → Bit) : Prop :=
  weight u ≤ k ∨ n - k + 1 ≤ weight u

def supported {n : ℕ} (k : ℕ) (f : (Fin n → Bit) → ℚ) : Prop :=
  ∀ u, ¬ tails k u → raw_fourier f u = 0

theorem outside_mono {n : ℕ} (k : ℕ) (u : Fin n → Bit)
    (hu : ¬ tails (k + 1) u) : ¬ tails k u := by
  unfold tails at *
  have hw := weight_le u
  omega

theorem outside_basis {n : ℕ} (k : ℕ) (u : Fin n → Bit) (j : Fin n)
    (hu : ¬ tails (k + 1) u) : ¬ tails k (u + Pi.single j (1 : Bit)) := by
  have ha := weight_add_le u (Pi.single j (1 : Bit))
  rw [weight_basis] at ha
  have hb := weight_add_le (u + Pi.single j (1 : Bit)) (Pi.single j (1 : Bit))
  rw [add_assoc, vector_add_self, add_zero, weight_basis] at hb
  unfold tails at *
  have hw := weight_le u
  omega

theorem outside_complement {n : ℕ} (k : ℕ) (u : Fin n → Bit)
    (hu : ¬ tails (k + 1) u) : ¬ tails k (u + 1) := by
  have hc := weight_complement u
  have hw := weight_le u
  unfold tails at *
  omega

theorem raw_product_linear {n : ℕ} (f : (Fin n → Bit) → ℚ) (a b c : ℚ)
    (u : Fin n → Bit) :
    raw_fourier (fun v => f v * (a + b * sign_sum v + c * qsign (parity v))) u =
      a * raw_fourier f u + b * (∑ j, raw_fourier f (u + Pi.single j (1 : Bit))) +
        c * raw_fourier f (u + 1) := by
  have h : (fun v => f v * (a + b * sign_sum v + c * qsign (parity v))) =
      (fun v => (a * f v + b * (f v * sign_sum v)) + c * (f v * qsign (parity v))) := by
    funext v
    ring
  rw [h, raw_add, raw_add, raw_scale, raw_scale, raw_scale, raw_sign_sum, raw_parity_shift]

theorem supported_step {n : ℕ} {k : ℕ} {f : (Fin n → Bit) → ℚ}
    (hf : supported k f) (a b c : ℚ) :
    supported (k + 1) (fun v => f v * (a + b * sign_sum v + c * qsign (parity v))) := by
  intro u hu
  rw [raw_product_linear]
  have h0 := hf u (outside_mono k u hu)
  have h1 (j : Fin n) := hf (u + Pi.single j (1 : Bit)) (outside_basis k u j hu)
  have h2 := hf (u + 1) (outside_complement k u hu)
  simp [h0, h1, h2]

theorem sign_sum_weight {n : ℕ} (v : Fin n → Bit) :
    sign_sum v = (n : ℚ) - 2 * (weight v : ℚ) := by
  induction n with
  | zero => simp [sign_sum, weight]
  | succ n ih =>
    calc
      sign_sum v = qsign (v 0) + sign_sum (fun j : Fin n => v j.succ) :=
        Fin.sum_univ_succ _
      _ = _ := by
        rw [qsign_val, ih]
        simp only [weight, Nat.cast_add, Nat.cast_one]
        ring

theorem qsign_parity {n : ℕ} (v : Fin n → Bit) :
    qsign (parity v) = 1 - 2 * ((weight v % 2 : ℕ) : ℚ) := by
  rw [qsign_val, parity_weight, ZMod.val_natCast]

def rational_factor {n : ℕ} (k : ℕ) (v : Fin n → Bit) : ℚ :=
  1 - ((weight v + weight v % 2 : ℕ) : ℚ) / (4 * ((k : ℚ) + 1))

theorem rational_factor_linear {n : ℕ} (k : ℕ) (v : Fin n → Bit) :
    rational_factor k v =
      (1 - ((n : ℚ) + 1) / (8 * ((k : ℚ) + 1))) +
        (1 / (8 * ((k : ℚ) + 1))) * sign_sum v +
        (1 / (8 * ((k : ℚ) + 1))) * qsign (parity v) := by
  unfold rational_factor
  rw [sign_sum_weight, qsign_parity]
  push_cast
  have hn : (k : ℚ) + 1 ≠ 0 := by positivity
  field_simp
  ring

theorem rational_product_supported {n : ℕ} (l : ℕ) :
    supported l (fun v : Fin n → Bit => rational_product l (weight v)) := by
  induction l with
  | zero =>
    intro u hu
    have hf : (fun v : Fin n → Bit => rational_product 0 (weight v)) = (fun _ => 1) := by
      funext v
      simp [rational_product]
    rw [hf, raw_constant]
    have hz : u ≠ 0 := by
      intro h
      subst u
      simp [tails, weight_zero] at hu
    simp [hz]
  | succ l ih =>
    have hp : (fun v : Fin n → Bit => rational_product (l + 1) (weight v)) =
        (fun v => rational_product l (weight v) * rational_factor l v) := by
      funext v
      unfold rational_product
      rw [Finset.prod_range_succ]
      rfl
    rw [hp]
    have h := supported_step ih
      (1 - ((n : ℚ) + 1) / (8 * ((l : ℚ) + 1)))
      (1 / (8 * ((l : ℚ) + 1))) (1 / (8 * ((l : ℚ) + 1)))
    simpa only [← rational_factor_linear] using h

end PIRSupport

