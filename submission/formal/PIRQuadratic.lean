/- Boolean quadratic algebra, Fourier inversion over F3, reconstruction, and deterministic complete-view counting. The cone-delta construction is supplied by PIRConcrete. -/
module
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.Group.AddChar
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Algebra.Field.ZMod
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.Abel
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.NormNum

@[expose] public section

namespace PIRQuadratic
instance : Fact (Nat.Prime 3) := ⟨by decide⟩
abbrev Bit := ZMod 2

def parity : {n : ℕ} → (Fin n → Bit) → Bit
  | 0, _ => 0
  | n + 1, v => v 0 + parity (fun j : Fin n => v j.succ)

def quadratic : {n : ℕ} → (Fin n → Bit) → Bit
  | 0, _ => 0
  | n + 1, v => v 0 + v 0 * parity (fun j : Fin n => v j.succ) +
      quadratic (fun j : Fin n => v j.succ)

def dot : {n : ℕ} → (Fin n → Bit) → (Fin n → Bit) → Bit
  | 0, _, _ => 0
  | n + 1, v, w => v 0 * w 0 + dot (fun j : Fin n => v j.succ) (fun j => w j.succ)

theorem parity_add {n : ℕ} (v w : Fin n → Bit) :
    parity (v + w) = parity v + parity w := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [parity, Pi.add_apply]
    have h : parity (fun j : Fin n => v j.succ + w j.succ) =
        parity (fun j : Fin n => v j.succ) + parity (fun j : Fin n => w j.succ) :=
      ih _ _
    rw [h]
    ring

theorem quadratic_polar {n : ℕ} (v w : Fin n → Bit) :
    quadratic (v + w) = quadratic v + quadratic w + dot v w + parity v * parity w := by
  induction n with
  | zero => simp [quadratic, dot, parity]
  | succ n ih =>
    simp only [quadratic, dot, parity, Pi.add_apply]
    have hp : parity (fun j : Fin n => v j.succ + w j.succ) =
        parity (fun j : Fin n => v j.succ) + parity (fun j : Fin n => w j.succ) :=
      parity_add _ _
    have hq : quadratic (fun j : Fin n => v j.succ + w j.succ) =
        quadratic (fun j : Fin n => v j.succ) + quadratic (fun j : Fin n => w j.succ) +
          dot (fun j : Fin n => v j.succ) (fun j => w j.succ) +
          parity (fun j : Fin n => v j.succ) * parity (fun j : Fin n => w j.succ) := ih _ _
    rw [hp, hq]
    ring_nf
    have ht : (2 : Bit) = 0 := ZMod.natCast_self 2
    simp only [ht, mul_zero, add_zero]

def polar {n : ℕ} (v w : Fin n → Bit) : Bit := dot v w + parity v * parity w

theorem quadratic_add {n : ℕ} (v w : Fin n → Bit) :
    quadratic (v + w) = quadratic v + quadratic w + polar v w := by
  rw [quadratic_polar]
  simp [polar, add_assoc]

theorem dot_add_right {n : ℕ} (v w z : Fin n → Bit) :
    dot v (w + z) = dot v w + dot v z := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [dot, Pi.add_apply]
    have h : dot (fun j : Fin n => v j.succ) (fun j => w j.succ + z j.succ) =
        dot (fun j : Fin n => v j.succ) (fun j => w j.succ) +
          dot (fun j : Fin n => v j.succ) (fun j => z j.succ) := ih _ _ _
    rw [h]
    ring

theorem dot_comm {n : ℕ} (v w : Fin n → Bit) : dot v w = dot w v := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [dot]
    rw [ih (fun j : Fin n => v j.succ) (fun j => w j.succ)]
    ring

theorem polar_comm {n : ℕ} (v w : Fin n → Bit) : polar v w = polar w v := by
  simp only [polar, dot_comm v w]
  ring

theorem polar_add_right {n : ℕ} (v w z : Fin n → Bit) :
    polar v (w + z) = polar v w + polar v z := by
  simp only [polar, dot_add_right, parity_add]
  ring

theorem polar_add_left {n : ℕ} (v w z : Fin n → Bit) :
    polar (v + w) z = polar v z + polar w z := by
  rw [polar_comm (v + w) z, polar_add_right, polar_comm z v, polar_comm z w]

theorem first_phase {n : ℕ} (r i u v : Fin n → Bit) :
    quadratic (r + i + u) + quadratic (r + u + v) =
      quadratic i + quadratic v + polar r (i + v) + polar u (i + v) := by
  have h : r + i + u = r + u + i := by abel
  rw [h, quadratic_add (r + u) i, quadratic_add (r + u) v]
  simp only [polar_add_left, polar_add_right]
  ring_nf
  have ht : (2 : Bit) = 0 := ZMod.natCast_self 2
  simp only [ht, mul_zero, zero_add]

theorem second_phase {n : ℕ} (r i u v : Fin n → Bit) :
    quadratic (r + u) + quadratic i + quadratic (r + i + u + v) + quadratic v =
      quadratic i + quadratic v + polar r (i + v) + polar u (i + v) +
        quadratic (i + v) := by
  have h : r + i + u + v = (r + u) + (i + v) := by abel
  rw [h, quadratic_add (r + u) (i + v)]
  rw [polar_add_left]
  ring_nf
  have ht : (2 : Bit) = 0 := ZMod.natCast_self 2
  simp only [ht, mul_zero, zero_add]

def sign (b : Bit) : ZMod 3 := if b = 0 then 1 else -1

theorem sign_add (a b : Bit) : sign (a + b) = sign a * sign b := by
  revert a b
  decide

theorem sign_square (a : Bit) : sign a * sign a = 1 := by
  revert a
  decide

theorem cone_filter (a : Bit) :
    (2 : ZMod 3) * (1 + sign a) = if a = 0 then 1 else 0 := by
  revert a
  decide

theorem phase_pair {n : ℕ} (r i u v : Fin n → Bit) :
    sign (quadratic (r + i + u)) * sign (quadratic (r + u + v)) +
      sign (quadratic (r + u) + quadratic i) *
        sign (quadratic (r + i + u + v) + quadratic v) =
    sign (quadratic i + quadratic v + polar r (i + v)) *
      sign (polar u (i + v)) * (1 + sign (quadratic (i + v))) := by
  have ha := congrArg sign (first_phase r i u v)
  have hb := congrArg sign (second_phase r i u v)
  simp only [sign_add] at ha hb ⊢
  linear_combination ha + hb

theorem parity_zero (n : ℕ) : parity (0 : Fin n → Bit) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change (0 : Bit) + parity (0 : Fin n → Bit) = 0
    rw [zero_add]
    exact ih

theorem quadratic_zero (n : ℕ) : quadratic (0 : Fin n → Bit) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change (0 : Bit) + 0 * parity (0 : Fin n → Bit) + quadratic (0 : Fin n → Bit) = 0
    rw [zero_mul, zero_add, zero_add]
    exact ih

theorem dot_zero_right {n : ℕ} (v : Fin n → Bit) : dot v 0 = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change v 0 * 0 + dot (fun j : Fin n => v j.succ) (0 : Fin n → Bit) = 0
    rw [mul_zero, zero_add]
    exact ih _

theorem polar_zero_right {n : ℕ} (v : Fin n → Bit) : polar v 0 = 0 := by
  simp only [polar, dot_zero_right, parity_zero, mul_zero, add_zero]

theorem bit_add_self (a : Bit) : a + a = 0 := by revert a; decide

theorem vector_add_self {n : ℕ} (v : Fin n → Bit) : v + v = 0 := by
  funext j
  exact bit_add_self (v j)

theorem vector_add_eq_zero_iff {n : ℕ} (v w : Fin n → Bit) : v + w = 0 ↔ w = v := by
  constructor
  · intro h
    have hh : v + w = v + v := by rw [h, vector_add_self]
    exact add_left_cancel hh
  · intro h
    subst w
    exact vector_add_self v

theorem filtered_coefficient {ι : Type*} [DecidableEq ι]
    (q phase : ι → Bit) (kernel : ι → ZMod 3) (i v : ι)
    (hk : ∀ x, q x = 0 → kernel x = if x = i then 1 else 0)
    (hqi : q i = 0) (hpi : phase i = 0) :
    (2 : ZMod 3) * sign (phase v) * (1 + sign (q v)) * kernel v =
      if v = i then 1 else 0 := by
  have hf : (2 : ZMod 3) * sign (phase v) * (1 + sign (q v)) * kernel v =
      sign (phase v) * (2 * (1 + sign (q v))) * kernel v := by ring
  rw [hf, cone_filter]
  by_cases hq : q v = 0
  · rw [ite_eq_left hq, mul_one, hk v hq]
    by_cases hv : v = i
    · subst v
      simp [sign, hpi]
    · simp [hv]
  · rw [ite_eq_right hq, mul_zero, zero_mul]
    have hv : v ≠ i := by intro h; subst v; exact hq hqi
    simp [hv]

open scoped BigOperators

theorem filtered_reconstruction {ι : Type*} [Fintype ι] [DecidableEq ι]
    (db : ι → ZMod 3) (q phase : ι → Bit) (kernel : ι → ZMod 3) (i : ι)
    (hk : ∀ x, q x = 0 → kernel x = if x = i then 1 else 0)
    (hqi : q i = 0) (hpi : phase i = 0) :
    (∑ v, db v * ((2 : ZMod 3) * sign (phase v) *
        (1 + sign (q v)) * kernel v)) = db i := by
  simp_rw [filtered_coefficient q phase kernel i _ hk hqi hpi]
  simp

open scoped BigOperators

theorem kernel_phase {n : ℕ} (c : (Fin n → Bit) → ZMod 3)
    (r i v : Fin n → Bit) :
    (∑ u, c u *
      (sign (quadratic (r + i + u)) * sign (quadratic (r + u + v)) +
        sign (quadratic (r + u) + quadratic i) *
          sign (quadratic (r + i + u + v) + quadratic v))) =
    sign (quadratic i + quadratic v + polar r (i + v)) *
      (1 + sign (quadratic (i + v))) * (∑ u, c u * sign (polar u (i + v))) := by
  simp_rw [phase_pair]
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro u hu
  ring

theorem conditional_reconstruction {n : ℕ}
    (db c : (Fin n → Bit) → ZMod 3) (r i : Fin n → Bit)
    (hk : ∀ x, quadratic x = 0 →
      (∑ u, c u * sign (polar u x)) = if x = 0 then 1 else 0) :
    (∑ v, db v * ((2 : ZMod 3) *
      ∑ u, c u *
        (sign (quadratic (r + i + u)) * sign (quadratic (r + u + v)) +
          sign (quadratic (r + u) + quadratic i) *
            sign (quadratic (r + i + u + v) + quadratic v)))) = db i := by
  have hkernel : ∀ v, quadratic (i + v) = 0 →
      (∑ u, c u * sign (polar u (i + v))) = if v = i then 1 else 0 := by
    intro v hv
    rw [hk (i + v) hv]
    simp only [vector_add_eq_zero_iff]
  have hqi : quadratic (i + i) = 0 := by rw [vector_add_self, quadratic_zero]
  have hpi : quadratic i + quadratic i + polar r (i + i) = 0 := by
    rw [vector_add_self, polar_zero_right, add_zero, bit_add_self]
  have hh := filtered_reconstruction db (fun v => quadratic (i + v))
    (fun v => quadratic i + quadratic v + polar r (i + v))
    (fun v => ∑ u, c u * sign (polar u (i + v))) i hkernel hqi hpi
  rw [← hh]
  apply Finset.sum_congr rfl
  intro v hv
  rw [kernel_phase]
  ring

theorem linear_pair_sum {ι : Type*} [Fintype ι]
    (db g h : ι → ZMod 3) (a b c : ZMod 3) :
    a * (b * (∑ v, db v * g v) + c * (∑ v, db v * h v)) =
      ∑ v, db v * a * (b * g v + c * h v) := by
  calc
    _ = (∑ v, a * (b * (db v * g v))) + (∑ v, a * (c * (db v * h v))) := by
      simp only [Finset.mul_sum, mul_add]
    _ = ∑ v, (a * (b * (db v * g v)) + a * (c * (db v * h v))) := by
      rw [Finset.sum_add_distrib]
    _ = _ := by
      apply Finset.sum_congr rfl
      intro v hv
      ring

def server0 {n : ℕ} (db : (Fin n → Bit) → ZMod 3) (q : Fin n → Bit) : ZMod 3 :=
  ∑ v, db v * sign (quadratic (q + v))

def server1 {n : ℕ} (db : (Fin n → Bit) → ZMod 3) (q : Fin n → Bit) : ZMod 3 :=
  ∑ v, db v * sign (quadratic (q + v) + quadratic v)

def recover {n : ℕ} (db c : (Fin n → Bit) → ZMod 3) (r i : Fin n → Bit) : ZMod 3 :=
  2 * ∑ u, c u * (sign (quadratic (r + i + u)) * server0 db (r + u) +
    sign (quadratic (r + u) + quadratic i) * server1 db (r + i + u))

theorem protocol_correct_if_cone_kernel {n : ℕ}
    (db c : (Fin n → Bit) → ZMod 3) (r i : Fin n → Bit)
    (hk : ∀ x, quadratic x = 0 →
      (∑ u, c u * sign (polar u x)) = if x = 0 then 1 else 0) :
    recover db c r i = db i := by
  unfold recover server0 server1
  simp_rw [linear_pair_sum]
  rw [Finset.sum_comm, Finset.mul_sum]
  rw [← conditional_reconstruction db c r i hk]
  apply Finset.sum_congr rfl
  intro v hv
  have hh :
      (∑ u, db v * c u *
        (sign (quadratic (r + i + u)) * sign (quadratic (r + u + v)) +
          sign (quadratic (r + u) + quadratic i) *
            sign (quadratic (r + i + u + v) + quadratic v))) =
      db v * ∑ u, c u *
        (sign (quadratic (r + i + u)) * sign (quadratic (r + u + v)) +
          sign (quadratic (r + u) + quadratic i) *
            sign (quadratic (r + i + u + v) + quadratic v)) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro u hu
    ring
  rw [hh]
  ring

def character {n : ℕ} (x : Fin n → Bit) : AddChar (Fin n → Bit) (ZMod 3) where
  toFun u := sign (polar u x)
  map_zero_eq_one' := by rw [polar_comm, polar_zero_right]; decide
  map_add_eq_mul' u v := by rw [polar_add_left, sign_add]

theorem character_zero_iff {n : ℕ}
    (hn : ∀ x : Fin n → Bit, x ≠ 0 → ∃ u, polar u x = 1) (x : Fin n → Bit) :
    character x = 0 ↔ x = 0 := by
  constructor
  · intro h
    by_contra hx
    obtain ⟨u, hu⟩ := hn x hx
    have hh := congrArg (fun f : AddChar (Fin n → Bit) (ZMod 3) => f u) h
    have hz : sign (1 : Bit) = (1 : ZMod 3) := by simpa [character, hu] using hh
    have hb : sign (1 : Bit) ≠ (1 : ZMod 3) := by decide
    exact hb hz
  · intro hx
    subst x
    ext u
    simp [character, polar_zero_right, sign]

theorem character_sum {n : ℕ}
    (hn : ∀ x : Fin n → Bit, x ≠ 0 → ∃ u, polar u x = 1) (x : Fin n → Bit) :
    (∑ u, sign (polar u x)) =
      if x = 0 then (Fintype.card (Fin n → Bit) : ZMod 3) else 0 := by
  classical
  have h := AddChar.sum_eq_ite (character x)
  simp only [character_zero_iff hn] at h
  exact h

theorem card_vectors (n : ℕ) : Fintype.card (Fin n → Bit) = 2 ^ n := by
  simp [Bit, ZMod.card]

theorem card_vectors_ne_zero (n : ℕ) :
    (Fintype.card (Fin n → Bit) : ZMod 3) ≠ 0 := by
  rw [card_vectors, Nat.cast_pow]
  exact pow_ne_zero _ (by decide)

def fourier {n : ℕ} (g : (Fin n → Bit) → ZMod 3) (u : Fin n → Bit) : ZMod 3 :=
  (Fintype.card (Fin n → Bit) : ZMod 3)⁻¹ * ∑ y, g y * sign (polar u y)

theorem fourier_inversion {n : ℕ}
    (hn : ∀ x : Fin n → Bit, x ≠ 0 → ∃ u, polar u x = 1)
    (g : (Fin n → Bit) → ZMod 3) (x : Fin n → Bit) :
    (∑ u, fourier g u * sign (polar u x)) = g x := by
  have hu (u : Fin n → Bit) :
      fourier g u * sign (polar u x) =
      (Fintype.card (Fin n → Bit) : ZMod 3)⁻¹ *
        ∑ y, g y * sign (polar u (y + x)) := by
    unfold fourier
    calc
      _ = (Fintype.card (Fin n → Bit) : ZMod 3)⁻¹ *
          ((∑ y, g y * sign (polar u y)) * sign (polar u x)) := by ring
      _ = (Fintype.card (Fin n → Bit) : ZMod 3)⁻¹ *
          (∑ y, (g y * sign (polar u y)) * sign (polar u x)) := by rw [Finset.sum_mul]
      _ = _ := by
        congr 1
        apply Finset.sum_congr rfl
        intro y hy
        rw [polar_add_right, sign_add]
        ring
  simp_rw [hu]
  rw [← Finset.mul_sum, Finset.sum_comm]
  have hs (y : Fin n → Bit) :
      (∑ u, g y * sign (polar u (y + x))) =
      g y * (if y + x = 0 then (Fintype.card (Fin n → Bit) : ZMod 3) else 0) := by
    rw [← Finset.mul_sum, character_sum hn]
  simp_rw [hs]
  simp only [vector_add_eq_zero_iff]
  simp only [mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
  rw [mul_comm (g x), ← mul_assoc, inv_mul_cancel₀ (card_vectors_ne_zero n), one_mul]

theorem parity_sum {n : ℕ} (v : Fin n → Bit) : parity v = ∑ j, v j := by
  induction n with
  | zero => simp [parity]
  | succ n ih =>
    rw [Fin.sum_univ_succ]
    change v 0 + parity (fun j : Fin n => v j.succ) = _
    rw [ih]

theorem dot_sum {n : ℕ} (v w : Fin n → Bit) : dot v w = ∑ j, v j * w j := by
  induction n with
  | zero => simp [dot]
  | succ n ih =>
    rw [Fin.sum_univ_succ]
    change v 0 * w 0 + dot (fun j : Fin n => v j.succ) (fun j => w j.succ) = _
    rw [ih]

theorem parity_basis {n : ℕ} (j : Fin n) : parity (Pi.single j (1 : Bit)) = 1 := by
  simp [parity_sum, Pi.single_apply]

theorem dot_basis {n : ℕ} (j : Fin n) (v : Fin n → Bit) :
    dot (Pi.single j (1 : Bit)) v = v j := by
  simp [dot_sum, Pi.single_apply, ite_mul]

theorem bit_nonzero_one (a : Bit) : a ≠ 0 → a = 1 := by revert a; decide

theorem polar_nondegenerate_of_parity_ones {n : ℕ}
    (he : parity (1 : Fin n → Bit) = 0) :
    ∀ x : Fin n → Bit, x ≠ 0 → ∃ u, polar u x = 1 := by
  intro x hx
  by_cases hp : parity x = 0
  · have hh : ¬ ∀ j, x j = 0 := by
      intro h
      apply hx
      funext j
      exact h j
    obtain ⟨j, hj⟩ := not_forall.mp hh
    refine ⟨Pi.single j (1 : Bit), ?_⟩
    simp [polar, dot_basis, parity_basis, hp, bit_nonzero_one _ hj]
  · have hh : ¬ ∀ j, x j ≠ 0 := by
      intro h
      have ho : x = 1 := by
        funext j
        exact bit_nonzero_one _ (h j)
      apply hp
      rw [ho]
      exact he
    obtain ⟨j, hj⟩ := not_forall.mp hh
    have hz : x j = 0 := not_not.mp hj
    refine ⟨Pi.single j (1 : Bit), ?_⟩
    simp [polar, dot_basis, parity_basis, hz, bit_nonzero_one _ hp]

theorem parity_ones (n : ℕ) : parity (1 : Fin n → Bit) = (n : Bit) := by
  simp [parity_sum]

theorem polar_nondegenerate_even {n : ℕ} (he : Even n) :
    ∀ x : Fin n → Bit, x ≠ 0 → ∃ u, polar u x = 1 := by
  apply polar_nondegenerate_of_parity_ones
  rw [parity_ones]
  obtain ⟨k, hk⟩ := he
  rw [hk, Nat.cast_add, bit_add_self]

theorem protocol_correct_from_cone_delta {n : ℕ} (he : Even n)
    (db g : (Fin n → Bit) → ZMod 3) (r i : Fin n → Bit)
    (hg : ∀ x, quadratic x = 0 → g x = if x = 0 then 1 else 0) :
    recover db (fourier g) r i = db i := by
  apply protocol_correct_if_cone_kernel
  intro x hx
  rw [fourier_inversion (polar_nondegenerate_even he) g x]
  exact hg x hx

def shifted_view_equiv {n : ℕ} {α : Type*}
    (view : (Fin n → Bit) → α) (i : Fin n → Bit) (a : α) :
    {r // view (r + i) = a} ≃ {q // view q = a} where
  toFun r := ⟨r.val + i, r.property⟩
  invFun q := ⟨q.val + i, by simpa only [add_assoc, vector_add_self, add_zero] using q.property⟩
  left_inv r := by
    apply Subtype.ext
    change (r.val + i) + i = r.val
    rw [add_assoc, vector_add_self, add_zero]
  right_inv q := by
    apply Subtype.ext
    change (q.val + i) + i = q.val
    rw [add_assoc, vector_add_self, add_zero]

theorem complete_view_counts {n : ℕ} {α : Type*} [DecidableEq α]
    (view : (Fin n → Bit) → α) (i : Fin n → Bit) (a : α) :
    Fintype.card {r // view (r + i) = a} = Fintype.card {q // view q = a} :=
  Fintype.card_congr (shifted_view_equiv view i a)

def constant {n : ℕ} (a : Bit) : Fin n → Bit := fun _ => a

theorem parity_constant (n : ℕ) (a : Bit) : parity (constant (n := n) a) = (n : Bit) * a := by
  simp [parity_sum, constant, nsmul_eq_mul]

theorem dot_constant {n : ℕ} (v : Fin n → Bit) (a : Bit) :
    dot v (constant a) = parity v * a := by
  rw [dot_sum, parity_sum, Finset.sum_mul]
  rfl

theorem quadratic_constant (n : ℕ) (a : Bit) :
    quadratic (constant (n := n) a) = a * quadratic (1 : Fin n → Bit) := by
  have h : a = 0 ∨ a = 1 := by revert a; decide
  rcases h with rfl | rfl
  · change quadratic (0 : Fin n → Bit) = _
    rw [quadratic_zero, zero_mul]
  · change quadratic (1 : Fin n → Bit) = _
    rw [one_mul]

theorem bit_square (a : Bit) : a * a = a := by revert a; decide

theorem cast_even_zero {n : ℕ} (he : Even n) : (n : Bit) = 0 := by
  obtain ⟨k, hk⟩ := he
  rw [hk, Nat.cast_add, bit_add_self]

def linear_shift {n : ℕ} (v : Fin n → Bit) : Fin n → Bit := v + constant (parity v)

theorem parity_linear_shift {n : ℕ} (he : Even n) (v : Fin n → Bit) :
    parity (linear_shift v) = parity v := by
  simp only [linear_shift, parity_add, parity_constant, cast_even_zero he, zero_mul, add_zero]

theorem linear_shift_involutive {n : ℕ} (he : Even n) (v : Fin n → Bit) :
    linear_shift (linear_shift v) = v := by
  change linear_shift v + constant (parity (linear_shift v)) = v
  rw [parity_linear_shift he]
  funext j
  change v j + parity v + parity v = v j
  rw [add_assoc, bit_add_self, add_zero]

theorem quadratic_linear_shift {n : ℕ} (he : Even n)
    (hones : quadratic (1 : Fin n → Bit) = 1) (v : Fin n → Bit) :
    quadratic (linear_shift v) = quadratic v := by
  unfold linear_shift
  rw [quadratic_add, quadratic_constant, polar, dot_constant, parity_constant,
    cast_even_zero he, zero_mul, mul_zero, add_zero, hones, mul_one, bit_square]
  rw [add_assoc, bit_add_self, add_zero]

theorem polar_dot_shift {n : ℕ} (u v : Fin n → Bit) : polar u v = dot u (linear_shift v) := by
  rw [linear_shift, dot_add_right, dot_constant]
  rfl

def linear_shift_equiv {n : ℕ} (he : Even n) : (Fin n → Bit) ≃ (Fin n → Bit) where
  toFun := linear_shift
  invFun := linear_shift
  left_inv := linear_shift_involutive he
  right_inv := linear_shift_involutive he

def ordinary_fourier {n : ℕ} (g : (Fin n → Bit) → ZMod 3) (u : Fin n → Bit) : ZMod 3 :=
  (Fintype.card (Fin n → Bit) : ZMod 3)⁻¹ * ∑ y, g y * sign (dot u y)

theorem fourier_shift_eq_ordinary {n : ℕ} (he : Even n)
    (g : (Fin n → Bit) → ZMod 3) (u : Fin n → Bit) :
    fourier (fun x => g (linear_shift x)) u = ordinary_fourier g u := by
  unfold fourier ordinary_fourier
  congr 1
  exact Fintype.sum_equiv (linear_shift_equiv he) _ _ (fun y => by rw [polar_dot_shift]; rfl)

theorem linear_shift_zero {n : ℕ} : linear_shift (0 : Fin n → Bit) = 0 := by
  funext j
  simp [linear_shift, parity_zero, constant]

theorem linear_shift_eq_zero_iff {n : ℕ} (he : Even n) (x : Fin n → Bit) :
    linear_shift x = 0 ↔ x = 0 := by
  constructor
  · intro h
    have hh := congrArg linear_shift h
    simpa only [linear_shift_involutive he, linear_shift_zero] using hh
  · intro h
    subst x
    exact linear_shift_zero

theorem ordinary_protocol_correct {n : ℕ} (he : Even n)
    (hones : quadratic (1 : Fin n → Bit) = 1)
    (db g : (Fin n → Bit) → ZMod 3) (r i : Fin n → Bit)
    (hg : ∀ x, quadratic x = 0 → g x = if x = 0 then 1 else 0) :
    recover db (ordinary_fourier g) r i = db i := by
  have hshift : ∀ x, quadratic x = 0 →
      g (linear_shift x) = if x = 0 then 1 else 0 := by
    intro x hx
    have hq : quadratic (linear_shift x) = 0 := by rw [quadratic_linear_shift he hones, hx]
    rw [hg (linear_shift x) hq]
    simp only [linear_shift_eq_zero_iff he]
  have hh := protocol_correct_from_cone_delta he db (fun x => g (linear_shift x)) r i hshift
  have hc : fourier (fun x => g (linear_shift x)) = ordinary_fourier g := by
    funext u
    exact fourier_shift_eq_ordinary he g u
  rw [hc] at hh
  exact hh

theorem quadratic_ones_step (n : ℕ) :
    quadratic (1 : Fin (n + 1) → Bit) = 1 + (n : Bit) + quadratic (1 : Fin n → Bit) := by
  change (1 : Bit) + 1 * parity (1 : Fin n → Bit) + quadratic (1 : Fin n → Bit) = _
  rw [parity_ones, one_mul]

theorem quadratic_ones_add_two (n : ℕ) :
    quadratic (1 : Fin (n + 2) → Bit) = quadratic (1 : Fin n → Bit) + 1 := by
  rw [quadratic_ones_step, quadratic_ones_step]
  simp only [Nat.cast_add, Nat.cast_one]
  linear_combination (bit_add_self (n : Bit)) + (bit_add_self (1 : Bit))

theorem quadratic_ones_add_four (n : ℕ) :
    quadratic (1 : Fin (n + 4) → Bit) = quadratic (1 : Fin n → Bit) := by
  change quadratic (1 : Fin ((n + 2) + 2) → Bit) = _
  rw [quadratic_ones_add_two, quadratic_ones_add_two, add_assoc, bit_add_self, add_zero]

theorem quadratic_ones_parameter (l : ℕ) :
    quadratic (1 : Fin (4 * l + 2) → Bit) = 1 := by
  induction l with
  | zero => decide
  | succ l ih =>
    rw [show 4 * (l + 1) + 2 = (4 * l + 2) + 4 by omega, quadratic_ones_add_four, ih]

def weight : {n : ℕ} → (Fin n → Bit) → ℕ
  | 0, _ => 0
  | n + 1, v => (v 0).val + weight (fun j : Fin n => v j.succ)

theorem parity_weight {n : ℕ} (v : Fin n → Bit) : parity v = (weight v : Bit) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change v 0 + parity (fun j : Fin n => v j.succ) =
      (((v 0).val + weight (fun j : Fin n => v j.succ) : ℕ) : Bit)
    rw [Nat.cast_add, ZMod.natCast_zmod_val, ih]

theorem weight_le {n : ℕ} (v : Fin n → Bit) : weight v ≤ n := by
  induction n with
  | zero => exact le_rfl
  | succ n ih =>
    change (v 0).val + weight (fun j : Fin n => v j.succ) ≤ n + 1
    have hh := ZMod.val_lt (v 0)
    have ht := ih (fun j : Fin n => v j.succ)
    omega

def quadratic_weight (w : ℕ) : Bit := quadratic (1 : Fin w → Bit)

theorem quadratic_weight_step (w : ℕ) :
    quadratic_weight (w + 1) = 1 + (w : Bit) + quadratic_weight w := quadratic_ones_step w

theorem quadratic_eq_weight {n : ℕ} (v : Fin n → Bit) :
    quadratic v = quadratic_weight (weight v) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have hb : v 0 = 0 ∨ v 0 = 1 := by
      have hh : ∀ a : Bit, a = 0 ∨ a = 1 := by decide
      exact hh _
    change v 0 + v 0 * parity (fun j : Fin n => v j.succ) +
      quadratic (fun j : Fin n => v j.succ) =
        quadratic_weight ((v 0).val + weight (fun j : Fin n => v j.succ))
    rcases hb with h0 | h1
    · rw [h0]
      simp only [ZMod.val_zero, zero_add, zero_mul]
      exact ih _
    · rw [h1]
      simp only [ZMod.val_one, one_mul]
      rw [Nat.add_comm 1, quadratic_weight_step, parity_weight, ih]

theorem quadratic_weight_mod (w : ℕ) : quadratic_weight w = quadratic_weight (w % 4) := by
  induction w using Nat.strong_induction_on with
  | ind w ih =>
    by_cases hw : w < 4
    · rw [Nat.mod_eq_of_lt hw]
    · have hm : w - 4 < w := by omega
      have h := ih (w - 4) hm
      have he : w = (w - 4) + 4 := by omega
      rw [he]
      change quadratic (1 : Fin ((w - 4) + 4) → Bit) = _
      rw [quadratic_ones_add_four]
      change quadratic_weight (w - 4) = _
      rw [h]
      congr 1
      omega

theorem cone_weight_iff {n : ℕ} (v : Fin n → Bit) :
    quadratic v = 0 ↔ weight v % 4 = 0 ∨ weight v % 4 = 3 := by
  rw [quadratic_eq_weight, quadratic_weight_mod]
  have hm : weight v % 4 < 4 := Nat.mod_lt _ (by decide)
  have hc : weight v % 4 = 0 ∨ weight v % 4 = 1 ∨ weight v % 4 = 2 ∨ weight v % 4 = 3 := by omega
  rcases hc with h | h | h | h <;> rw [h] <;> decide

theorem weight_zero (n : ℕ) : weight (0 : Fin n → Bit) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change (0 : Bit).val + weight (0 : Fin n → Bit) = 0
    rw [ZMod.val_zero, zero_add]
    exact ih

theorem weight_eq_zero_iff {n : ℕ} (v : Fin n → Bit) : weight v = 0 ↔ v = 0 := by
  induction n with
  | zero =>
    constructor
    · intro h
      funext j
      exact Fin.elim0 j
    · intro h
      rfl
  | succ n ih =>
    constructor
    · intro h
      change (v 0).val + weight (fun j : Fin n => v j.succ) = 0 at h
      have hv0 : (v 0).val = 0 := by omega
      have ht : weight (fun j : Fin n => v j.succ) = 0 := by omega
      have hx : v 0 = 0 := (ZMod.val_eq_zero _).mp hv0
      have htail := (ih (fun j : Fin n => v j.succ)).mp ht
      funext j
      exact Fin.cases hx (fun j => congrFun htail j) j
    · intro h
      subst v
      exact weight_zero (n + 1)

end PIRQuadratic












