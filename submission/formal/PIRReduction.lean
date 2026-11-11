module
public import PIRSupport
@[expose] public section
open scoped BigOperators
open Finset
namespace PIRReduction
open PIRQuadratic PIRConcrete PIRSupport
instance tails_decidable {n : ℕ} (k : ℕ) : DecidablePred (tails (n := n) k) :=
 fun u => inferInstanceAs (Decidable (weight u ≤ k ∨ n - k + 1 ≤ weight u))
def zsign (a : Bit) : ℤ := if a = 0 then 1 else -1
theorem zsign_rat (a : Bit) : (zsign a : ℚ) = qsign a := by
 unfold zsign qsign
 split_ifs <;> norm_num
theorem zsign_field (a : Bit) : (zsign a : ZMod 3) = sign a := by
 unfold zsign sign
 split_ifs <;> simp
def numerator (l : ℕ) (u : Fin (4 * l + 2) → Bit) : ℤ :=
 ∑ v, integer_lift l (weight v) * zsign (dot u v)
theorem numerator_rat (l : ℕ) (u : Fin (4 * l + 2) → Bit) :
  (numerator l u : ℚ) = (4 : ℚ) ^ l *
   raw_fourier (fun v => rational_product l (weight v)) u := by
 unfold numerator raw_fourier
 push_cast
 rw [Finset.mul_sum]
 apply Finset.sum_congr rfl
 intro v hv
 rw [zsign_rat, ← integer_lift_spec l (weight v) (weight_le v)]
 ring
theorem numerator_zero (l : ℕ) (u : Fin (4 * l + 2) → Bit) (hu : ¬ tails l u) :
  numerator l u = 0 := by
 have hs := rational_product_supported (n := 4 * l + 2) l u hu
 have hh := numerator_rat l u
 rw [hs, mul_zero] at hh
 exact_mod_cast hh
theorem coefficient_formula (l : ℕ) (u : Fin (4 * l + 2) → Bit) :
  ordinary_fourier (field_decoder l) u =
   (Fintype.card (Fin (4 * l + 2) → Bit) : ZMod 3)⁻¹ *
    ((4 : ZMod 3) ^ l)⁻¹ * (numerator l u : ZMod 3) := by
 unfold ordinary_fourier field_decoder numerator
 push_cast
 simp only [Finset.mul_sum]
 apply Finset.sum_congr rfl
 intro v hv
 rw [zsign_field]
 ring
theorem coefficient_zero (l : ℕ) (u : Fin (4 * l + 2) → Bit) (hu : ¬ tails l u) :
  ordinary_fourier (field_decoder l) u = 0 := by
 rw [coefficient_formula, numerator_zero l u hu]
 simp
def offsets (l : ℕ) : Finset (Fin (4 * l + 2) → Bit) :=
 Finset.univ.filter (tails l)
def recover_on {n : ℕ} (s : Finset (Fin n → Bit))
  (db c : (Fin n → Bit) → ZMod 3) (r i : Fin n → Bit) : ZMod 3 :=
 2 * ∑ u ∈ s, c u * (sign (quadratic (r + i + u)) * server0 db (r + u) +
  sign (quadratic (r + u) + quadratic i) * server1 db (r + i + u))
theorem recover_offsets_eq (l : ℕ)
  (db c : (Fin (4 * l + 2) → Bit) → ZMod 3) (r i : Fin (4 * l + 2) → Bit)
  (hc : ∀ u, ¬ tails l u → c u = 0) :
  recover_on (offsets l) db c r i = recover db c r i := by
 unfold recover_on recover offsets
 congr 1
 apply Finset.sum_subset (Finset.filter_subset _ _)
 intro u hu hnot
 have hout : ¬ tails l u := by
  intro h
  exact hnot (Finset.mem_filter.mpr ⟨Finset.mem_univ u, h⟩)
 rw [hc u hout, zero_mul]
theorem concrete_tail_protocol_correct (l : ℕ)
  (db : (Fin (4 * l + 2) → Bit) → ZMod 3) (r i : Fin (4 * l + 2) → Bit) :
  recover_on (offsets l) db (ordinary_fourier (field_decoder l)) r i = db i := by
 rw [recover_offsets_eq l db _ r i (coefficient_zero l)]
 exact concrete_full_sum_correct l db r i
theorem complete_view_independent {n : ℕ} {α : Type*} [DecidableEq α]
  (view : (Fin n → Bit) → α) (i j : Fin n → Bit) (a : α) :
  Fintype.card {r // view (r + i) = a} = Fintype.card {r // view (r + j) = a} := by
 exact (complete_view_counts view i a).trans (complete_view_counts view j a).symm
end PIRReduction
namespace PIRAffine
open PIRQuadratic
def answer0 {m : ℕ} (delta r : Fin m → Bit) : Bit := dot delta r
def answer1 {m : ℕ} (base : Bit) (delta s : Fin m → Bit) : Bit := base+dot delta s
theorem recover {m : ℕ} (base : Bit) (delta r z : Fin m → Bit) :
  answer0 delta r+answer1 base delta (r+z)=base+dot delta z := by
 unfold answer0 answer1
 rw [dot_add_right]
 calc
  dot delta r+(base+(dot delta r+dot delta z)) =
   base+dot delta z+(dot delta r+dot delta r) := by ring
  _ = base+dot delta z := by rw [bit_add_self,add_zero]
theorem recover_first {m : ℕ} (base : Bit) (delta r : Fin m → Bit) :
  answer0 delta r+answer1 base delta r=base := by
 have h := recover base delta r 0
 simpa only [add_zero,dot_zero_right] using h
theorem recover_other {m : ℕ} (base : Bit) (v r : Fin m → Bit) (j : Fin m) :
  answer0 (fun i => v i+base) r+
   answer1 base (fun i => v i+base) (r+Pi.single j 1)=v j := by
 rw [recover,dot_comm,dot_basis]
 calc
  base+(v j+base)=v j+(base+base) := by ring
  _=v j := by rw [bit_add_self,add_zero]
theorem state_bound (k : ℕ) (hk : k≤4) : 2^(k-1)≤8 := by
 have h : k=0 ∨ k=1 ∨ k=2 ∨ k=3 ∨ k=4 := by omega
 rcases h with h|h|h|h|h <;> subst k <;> decide
theorem comm_bound (k : ℕ) (h1 : 1≤k) (h4 : k≤4) :
  2*(k-1)+2=2*k ∧ 2*k≤8 := by omega
end PIRAffine
namespace PIRAffine
theorem answer0_zero {m : ℕ} (delta : Fin m→PIRQuadratic.Bit) :
  answer0 delta 0=0 := PIRQuadratic.dot_zero_right delta
theorem nonzero_slot (q n : ℕ) (hq : 0<q) (hn : q<n) :
  q-1<n-1 ∧ q-1+1=q := by omega
theorem omitted_size (m : ℕ) : 2^m-1≤2^m := Nat.sub_le _ _
end PIRAffine
