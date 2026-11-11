/- Explicit integer lift of the rational product and its F3 cone-delta values. No opaque choice is used to define the decoder. -/
module
public import PIRFormal
public import PIRQuadratic

@[expose] public section

open scoped BigOperators
open Finset

namespace PIRConcrete
open PIRQuadratic

def rational_product (l w : ℕ) : ℚ :=
  ∏ j ∈ Finset.range l, (1 - ((w + w % 2 : ℕ) : ℚ) / (4 * ((j : ℚ) + 1)))

theorem rational_product_zero (l w : ℕ) (hw : 0 < w) (hbound : w ≤ 4 * l + 2)
    (hcone : w % 4 = 0 ∨ w % 4 = 3) : rational_product l w = 0 := by
  let m := (w + w % 2) / 4
  have hs : w + w % 2 = 4 * m := by dsimp [m]; omega
  have hm : 0 < m := by dsimp [m]; omega
  have hml : m ≤ l := by dsimp [m]; omega
  have he : rational_product l w =
      ∏ j ∈ Finset.range l, (1 - (m : ℚ) / ((j : ℚ) + 1)) := by
    unfold rational_product
    apply Finset.prod_congr rfl
    intro j hj
    rw [hs, Nat.cast_mul, Nat.cast_ofNat]
    have hn : (j : ℚ) + 1 ≠ 0 := by positivity
    field_simp
  rw [he]
  exact PIRFormal.decoder_product_zero m l hm hml

theorem rational_product_origin (l : ℕ) : rational_product l 0 = 1 := by
  simp [rational_product]

theorem rational_cone_delta (l : ℕ) (v : Fin (4 * l + 2) → Bit)
    (hq : quadratic v = 0) :
    rational_product l (weight v) = if v = 0 then 1 else 0 := by
  by_cases hv : v = 0
  · subst v
    simp [weight_zero, rational_product_origin]
  · rw [ite_eq_right hv]
    apply rational_product_zero
    · have hh : weight v ≠ 0 := fun h => hv ((weight_eq_zero_iff v).mp h)
      omega
    · exact weight_le v
    · exact (cone_weight_iff v).mp hq

theorem rational_product_dyadic (l w : ℕ) (hbound : w ≤ 4 * l + 2) :
    ∃ z : ℤ, (4 : ℚ) ^ l * rational_product l w = z := by
  by_cases hc : w % 4 = 0 ∨ w % 4 = 3
  · by_cases hw : w = 0
    · subst w
      refine ⟨(4 : ℤ) ^ l, ?_⟩
      rw [rational_product_origin, mul_one]
      norm_cast
    · have hp := rational_product_zero l w (by omega) hbound hc
      refine ⟨0, ?_⟩
      rw [hp]
      simp
  · let k := (w + w % 2 - 2) / 4
    have hs : w + w % 2 = 4 * k + 2 := by dsimp [k]; omega
    have he : rational_product l w =
        ∏ j ∈ Finset.range l, (1 - ((k : ℚ) + 1 / 2) / ((j : ℚ) + 1)) := by
      unfold rational_product
      apply Finset.prod_congr rfl
      intro j hj
      rw [hs, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_ofNat]
      have hn : (j : ℚ) + 1 ≠ 0 := by positivity
      field_simp
      ring
    rw [he]
    exact PIRFormal.decoder_product_is_dyadic k l

def shifted_integer (l k : ℕ) : ℤ :=
  (-1 : ℤ) ^ l * ∑ ij ∈ Finset.antidiagonal l,
    (-1 : ℤ) ^ ij.2 * 4 ^ ij.1 * (k.choose ij.1 : ℤ) * Nat.centralBinom ij.2

theorem half_shift_scaled (k l : ℕ) :
    (4 : ℚ) ^ l * Ring.choose ((k : ℚ) - 1 / 2) l =
      ((∑ ij ∈ Finset.antidiagonal l,
        (-1 : ℤ) ^ ij.2 * 4 ^ ij.1 * (k.choose ij.1 : ℤ) * Nat.centralBinom ij.2 : ℤ) : ℚ) := by
  rw [PIRFormal.half_shift_choose, Finset.mul_sum]
  push_cast
  apply Finset.sum_congr rfl
  intro ij hij
  have hs : ij.1 + ij.2 = l := Finset.mem_antidiagonal.mp hij
  rw [← hs, pow_add]
  field_simp

theorem shifted_product_scaled (k l : ℕ) :
    (4 : ℚ) ^ l *
      (∏ j ∈ Finset.range l, (1 - ((k : ℚ) + 1 / 2) / ((j : ℚ) + 1))) =
      (shifted_integer l k : ℚ) := by
  have hp := PIRFormal.product_choose ((k : ℚ) - 1 / 2) l
  have he : (k : ℚ) - 1 / 2 + 1 = (k : ℚ) + 1 / 2 := by ring
  rw [he] at hp
  rw [hp]
  unfold shifted_integer
  push_cast
  have hh := half_shift_scaled k l
  push_cast at hh
  rw [← hh]
  ring

def integer_lift (l w : ℕ) : ℤ :=
  if w = 0 then 4 ^ l
  else if w % 4 = 0 ∨ w % 4 = 3 then 0
  else shifted_integer l ((w + w % 2 - 2) / 4)

theorem integer_lift_spec (l w : ℕ) (hbound : w ≤ 4 * l + 2) :
    (4 : ℚ) ^ l * rational_product l w = (integer_lift l w : ℚ) := by
  by_cases hw : w = 0
  · subst w
    simp [integer_lift, rational_product_origin]
  · by_cases hc : w % 4 = 0 ∨ w % 4 = 3
    · rw [rational_product_zero l w (by omega) hbound hc]
      simp [integer_lift, hw, hc]
    · let k := (w + w % 2 - 2) / 4
      have hs : w + w % 2 = 4 * k + 2 := by dsimp [k]; omega
      have he : rational_product l w =
          ∏ j ∈ Finset.range l, (1 - ((k : ℚ) + 1 / 2) / ((j : ℚ) + 1)) := by
        unfold rational_product
        apply Finset.prod_congr rfl
        intro j hj
        rw [hs, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_ofNat]
        have hn : (j : ℚ) + 1 ≠ 0 := by positivity
        field_simp
        ring
      rw [he, shifted_product_scaled]
      simp only [integer_lift, hw, hc, ite_false]
      rfl

theorem integer_lift_cone (l : ℕ) (v : Fin (4 * l + 2) → Bit)
    (hq : quadratic v = 0) :
    integer_lift l (weight v) = if v = 0 then (4 : ℤ) ^ l else 0 := by
  by_cases hv : v = 0
  · subst v
    simp [integer_lift, weight_zero]
  · have hw : weight v ≠ 0 := fun h => hv ((weight_eq_zero_iff v).mp h)
    simp [integer_lift, hw, (cone_weight_iff v).mp hq, hv]

def field_decoder (l : ℕ) (v : Fin (4 * l + 2) → Bit) : ZMod 3 :=
  ((4 : ZMod 3) ^ l)⁻¹ * (integer_lift l (weight v) : ZMod 3)

theorem field_decoder_cone (l : ℕ) (v : Fin (4 * l + 2) → Bit)
    (hq : quadratic v = 0) : field_decoder l v = if v = 0 then 1 else 0 := by
  unfold field_decoder
  rw [integer_lift_cone l v hq]
  have hn : (4 : ZMod 3) ^ l ≠ 0 := pow_ne_zero _ (by decide)
  by_cases hv : v = 0 <;> simp [hv, hn]

theorem concrete_full_sum_correct (l : ℕ)
    (db : (Fin (4 * l + 2) → Bit) → ZMod 3) (r i : Fin (4 * l + 2) → Bit) :
    recover db (ordinary_fourier (field_decoder l)) r i = db i := by
  have he : Even (4 * l + 2) := ⟨2 * l + 1, by omega⟩
  exact ordinary_protocol_correct he (quadratic_ones_parameter l) db (field_decoder l) r i
    (field_decoder_cone l)

theorem shifted_integer_eq_sum (l k : ℕ) :
    shifted_integer l k = ∑ a ∈ Finset.range (l + 1),
      (-1 : ℤ) ^ a * 4 ^ a * (k.choose a : ℤ) * Nat.centralBinom (l - a) := by
  unfold shifted_integer
  rw [Finset.mul_sum, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  apply Finset.sum_congr rfl
  intro a ha
  have hal : a ≤ l := by have hh := Finset.mem_range.mp ha; omega
  have he : l = a + (l - a) := by omega
  have hh : (-1 : ℤ) ^ (l - a) * (-1 : ℤ) ^ (l - a) = 1 := by
    rw [← mul_pow]
    norm_num
  have hs : (-1 : ℤ) ^ l * (-1 : ℤ) ^ (l - a) = (-1 : ℤ) ^ a := by
    conv_lhs => lhs; rw [he, pow_add]
    rw [mul_assoc, hh, mul_one]
  linear_combination (4 ^ a * (k.choose a : ℤ) * Nat.centralBinom (l - a)) * hs

theorem shifted_integer_eq_min_sum (l k : ℕ) :
    shifted_integer l k = ∑ a ∈ Finset.range (min k l + 1),
      (-1 : ℤ) ^ a * 4 ^ a * (k.choose a : ℤ) * Nat.centralBinom (l - a) := by
  rw [shifted_integer_eq_sum]
  symm
  apply Finset.sum_subset (Finset.range_mono (show min k l + 1 ≤ l + 1 by omega))
  intro a ha hnot
  have hal := Finset.mem_range.mp ha
  have hamin : ¬ a < min k l + 1 := fun h => hnot (Finset.mem_range.mpr h)
  have hak : k < a := by omega
  rw [Nat.choose_eq_zero_of_lt hak]
  simp

end PIRConcrete



