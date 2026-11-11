/- A uniform recursive Stockham schedule and its partial Walsh invariant. -/
module
public import PIRQuadratic
public import Mathlib.Tactic.FinCases

@[expose] public section
open scoped BigOperators
namespace PIRStreaming
open PIRQuadratic

@[reducible] def Bits : ℕ → Type
  | 0 => Unit
  | n + 1 => Bit × Bits n

instance bitsFintype : (n : ℕ) → Fintype (Bits n)
  | 0 => inferInstanceAs (Fintype Unit)
  | n + 1 => letI := bitsFintype n; inferInstanceAs (Fintype (Bit × Bits n))

def digits : {n : ℕ} → Bits n → List Bit
  | 0, _ => []
  | _ + 1, v => v.1 :: digits v.2

def inner : {n : ℕ} → Bits n → Bits n → Bit
  | 0, _, _ => 0
  | _ + 1, v, w => v.1 * w.1 + inner v.2 w.2

/-- The new frequency bit is prepended in this nested representation;
its physical layout is the reverse list, so this appends a frequency bit. -/
def stages : (h k : ℕ) → (List Bit → ZMod 3) → Bits k → Bits h → ZMod 3
  | 0, _, f, z, _ => f (digits z)
  | h + 1, k, f, z, b =>
      stages h (k + 1) f (0, z) b.2 + sign b.1 * stages h (k + 1) f (1, z) b.2

theorem sum_bit (g : Bit → ZMod 3) : ∑ x, g x = g 0 + g 1 := by
  have hu : (Finset.univ : Finset Bit) = {0, 1} := by decide
  rw [hu]
  simp

theorem stages_invariant (h k : ℕ) (f : List Bit → ZMod 3)
    (z : Bits k) (b : Bits h) :
    stages h k f z b =
      ∑ a : Bits h, sign (inner a b) * f ((digits a).reverse ++ digits z) := by
  induction h generalizing k with
  | zero => simp [stages, inner, digits, Bits, sign]
  | succ h ih =>
    simp only [stages]
    rw [ih, ih]
    rw [Fintype.sum_prod_type]
    rw [sum_bit]
    simp only [inner, digits, List.reverse_cons, List.append_assoc,
      List.singleton_append, zero_mul, zero_add, one_mul, sign_add,
      Finset.mul_sum]
    congr 1
    apply Finset.sum_congr rfl
    intro a ha
    ring

theorem final_transform (d : ℕ) (f : List Bit → ZMod 3) (b : Bits d) :
    stages d 0 f () b =
      ∑ a : Bits d, sign (inner a b) * f (digits a).reverse := by
  simpa [digits] using stages_invariant d 0 f () b

/-- Big-endian bit address of a list; leading zeroes are retained in its length. -/
def address : List Bit → ℕ
  | [] => 0
  | x :: xs => x.val * 2 ^ xs.length + address xs

theorem address_append_bit (xs : List Bit) (e : Bit) :
    address (xs ++ [e]) = 2 * address xs + e.val := by
  induction xs with
  | nil => simp [address]
  | cons x xs ih =>
    simp only [List.cons_append, address, List.length_append, List.length_singleton,
      pow_succ, ih]
    ring

theorem source_zero (xs : List Bit) : address (0 :: xs) = address xs := by
  simp [address]

theorem source_one (xs : List Bit) : address (1 :: xs) = 2 ^ xs.length + address xs := by
  have he : (1 : Bit).val = 1 := by decide
  simp [address, he]

theorem destination_zero (xs : List Bit) : address (xs ++ [0]) = 2 * address xs := by
  simp [address_append_bit]

theorem destination_one (xs : List Bit) : address (xs ++ [1]) = 2 * address xs + 1 := by
  have he : (1 : Bit).val = 1 := by decide
  simp [address_append_bit, he]

/-- Physical layout: the untransformed suffix precedes the processed frequencies. -/
def layout {h k : ℕ} (z : Bits k) (b : Bits h) : List Bit :=
  digits z ++ (digits b).reverse

theorem layout_source {h k : ℕ} (x : Bit) (z : Bits k) (b : Bits h) :
    layout (h := h) (k := k + 1) (x, z) b = x :: layout z b := by
  rfl

theorem digits_length {n : ℕ} (v : Bits n) : (digits v).length = n := by
  induction n with
  | zero => rfl
  | succ n ih => simpa [digits] using ih v.2

theorem layout_length {h k : ℕ} (z : Bits k) (b : Bits h) :
    (layout z b).length = k + h := by
  simp [layout, digits_length]

theorem layout_destination {h k : ℕ} (e : Bit) (z : Bits k) (b : Bits h) :
    layout (h := h + 1) z (e, b) = layout z b ++ [e] := by
  simp [layout, digits, List.reverse_cons, List.append_assoc]

theorem flat_source_addresses {h k : ℕ} (z : Bits k) (b : Bits h) :
    address (layout (k := k + 1) (0, z) b) = address (layout z b) ∧
    address (layout (k := k + 1) (1, z) b) =
      2 ^ (k + h) + address (layout z b) := by
  simp only [layout_source, source_zero, source_one, layout_length, and_self]

theorem flat_destination_addresses {h k : ℕ} (z : Bits k) (b : Bits h) :
    address (layout (h := h + 1) z (0, b)) = 2 * address (layout z b) ∧
    address (layout (h := h + 1) z (1, b)) = 2 * address (layout z b) + 1 := by
  simp only [layout_destination, destination_zero, destination_one, and_self]

theorem butterfly_zero (h k : ℕ) (f : List Bit → ZMod 3)
    (z : Bits k) (b : Bits h) :
    stages (h + 1) k f z (0, b) =
      stages h (k + 1) f (0, z) b + stages h (k + 1) f (1, z) b := by
  simp [stages, sign]

theorem butterfly_one (h k : ℕ) (f : List Bit → ZMod 3)
    (z : Bits k) (b : Bits h) :
    stages (h + 1) k f z (1, b) =
      stages h (k + 1) f (0, z) b - stages h (k + 1) f (1, z) b := by
  have he : (1 : Bit) ≠ 0 := by decide
  simp [stages, sign, he, sub_eq_add_neg]

def wordInner (xs ys : List Bit) : Bit := (List.zipWith (· * ·) xs ys).sum

theorem wordInner_digits {n : ℕ} (a b : Bits n) :
    wordInner (digits a) (digits b) = inner a b := by
  induction n with
  | zero => rfl
  | succ n ih => simpa [wordInner, digits, inner] using (congrArg (fun t => a.1 * b.1 + t) (ih a.2 b.2))

theorem wordInner_reverse (xs ys : List Bit) (hlen : xs.length = ys.length) :
    wordInner xs.reverse ys.reverse = wordInner xs ys := by
  unfold wordInner
  rw [← List.reverse_zipWith hlen, List.sum_reverse]

theorem final_transform_physical_order (d : ℕ) (f : List Bit → ZMod 3) (b : Bits d) :
    stages d 0 f () b = ∑ a : Bits d,
      sign (wordInner (digits a).reverse (digits b).reverse) * f (digits a).reverse := by
  rw [final_transform]
  apply Finset.sum_congr rfl
  intro a ha
  rw [wordInner_reverse _ _ (by simp [digits_length]), wordInner_digits]

theorem digits_injective (n : ℕ) : Function.Injective (@digits n) := by
  induction n with
  | zero => intro a b hab; exact Subsingleton.elim _ _
  | succ n ih =>
    intro a b hab
    have hh := List.cons.inj hab
    exact Prod.ext hh.1 (ih hh.2)

theorem digits_surjective (xs : List Bit) : ∃ a : Bits xs.length, digits a = xs := by
  induction xs with
  | nil => exact ⟨(), rfl⟩
  | cons x xs ih =>
    obtain ⟨a, ha⟩ := ih
    exact ⟨(x, a), congrArg (List.cons x) ha⟩

end PIRStreaming
