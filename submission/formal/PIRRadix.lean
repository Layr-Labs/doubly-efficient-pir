module
public import PIRPacked
public import Mathlib.Data.Nat.Log
@[expose] public section
namespace PIRRadix
def encode : List (Fin 3) → ℕ
 | [] => 0
 | x::xs => x.val+3*encode xs
def decode : ℕ → ℕ → List ℕ
 | 0, _ => []
 | n+1, z => z%3 :: decode n (z/3)
theorem encode_bound (xs : List (Fin 3)) : encode xs < 3^xs.length := by
 induction xs with
 | nil => simp [encode]
 | cons x xs ih =>
  have hx := x.isLt
  simp only [encode, List.length_cons, pow_succ]
  omega
theorem decode_encode (xs : List (Fin 3)) :
  decode xs.length (encode xs) = xs.map Fin.val := by
 induction xs with
 | nil => rfl
 | cons x xs ih =>
  have hx := x.isLt
  have hm : (x.val+3*encode xs)%3=x.val := by omega
  have hd : (x.val+3*encode xs)/3=encode xs := by omega
  simp only [List.length_cons, encode, decode, hm, hd, List.map_cons, ih]
theorem five_bits (xs : List (Fin 3)) (h : xs.length=5) : encode xs < 256 := by
 have hb := encode_bound xs
 rw [h] at hb
 omega
theorem eight_bits (xs : List (Fin 3)) (h : xs.length=8) : encode xs < 8192 := by
 have hb := encode_bound xs
 rw [h] at hb
 omega
theorem sixteen_bits (xs : List (Fin 3)) (h : xs.length≤16) : encode xs < 67108864 := by
 have hb := encode_bound xs
 have hp : 3^xs.length ≤ 3^16 := Nat.pow_le_pow_right (by omega) h
 omega
def width : ℕ → ℕ
 | 0 => 0 | 1 => 2 | 2 => 4 | 3 => 5 | 4 => 7 | 5 => 8
 | 6 => 10 | 7 => 12 | 8 => 13 | 9 => 15 | 10 => 16 | 11 => 18
 | 12 => 20 | 13 => 21 | 14 => 23 | 15 => 24 | 16 => 26 | n => 2*n
theorem width_spec : ∀ n : Fin 17, 3^n.val ≤ 2^(width n.val) := by decide +kernel
theorem encode_width (xs : List (Fin 3)) (h : xs.length≤16) :
  encode xs < 2^(width xs.length) :=
 (encode_bound xs).trans_le (width_spec ⟨xs.length,by omega⟩)
end PIRRadix
namespace PIRNibble
open scoped BigOperators
open Finset
def bit (m j : ℕ) : ℕ := m / 2^j % 2
def lowWeight (x : ℕ) : ℕ := bit x 0+bit x 1+bit x 2+bit x 3
def tupleLen (m : ℕ) : ℕ := ∑ j ∈ range 5, ((4:ℕ).choose j)*bit m j
def oldCost (m : ℕ) : ℕ := ∑ j ∈ range 3,
 ((2:ℕ).choose j)*PIRPacked.readCost (bit m j+2*bit m (j+1)+bit m (j+2))
def physicalMask (m q : ℕ) : ℕ := ∑ x ∈ range 16,
 if bit m (lowWeight x)=1 then 2^(Nat.xor x q) else 0
def maskCard (m : ℕ) : ℕ := ∑ x ∈ range 16, bit m x
def catalog : Finset ℕ :=
 (((range 32) ×ˢ (range 16)).filter (fun mq =>
  PIRRadix.width (tupleLen mq.1)<oldCost mq.1)).image
   (fun mq => physicalMask mq.1 mq.2)
def catalogBits : ℕ := ∑ m ∈ catalog, PIRRadix.width (maskCard m)
def readCost (m : ℕ) : ℕ := min (oldCost m) (PIRRadix.width (tupleLen m))
theorem readCost_le (m : ℕ) : readCost m ≤ oldCost m := Nat.min_le_left _ _
theorem catalog_needed (m q : ℕ) (hm : m<32) (hq : q<16)
  (h : PIRRadix.width (tupleLen m)<oldCost m) : physicalMask m q ∈ catalog := by
 apply mem_image.mpr
 refine ⟨(m,q),?_,rfl⟩
 exact mem_filter.mpr ⟨mem_product.mpr ⟨mem_range.mpr hm,mem_range.mpr hq⟩,h⟩
set_option maxRecDepth 100000 in
set_option maxHeartbeats 16000000 in
theorem catalog_certificate : catalog.card=203 ∧ catalogBits=2940 := by decide +kernel
set_option maxRecDepth 100000 in
set_option maxHeartbeats 16000000 in
theorem mask_certificate : ∀ m : Fin 32, ∀ q : Fin 16,
  physicalMask m q < 65536 ∧ maskCard (physicalMask m q)=tupleLen m := by decide +kernel
end PIRNibble
namespace PIRNibble
open scoped BigOperators
open Finset
noncomputable def activePattern (l t : ℕ) : ℕ :=
 ∑ j ∈ range 5, if PIRPruned.activeWeight l (t+j) then 2^j else 0
noncomputable def nibblePrice (l : ℕ) : ℕ := if l=0 then 2 else
 ∑ t ∈ range (4*l-1), (4*l-2).choose t * readCost (activePattern l t)
set_option maxRecDepth 100000 in
set_option maxHeartbeats 16000000 in
theorem price_examples : nibblePrice 0=2 ∧ nibblePrice 1=14 ∧
  nibblePrice 2=116 ∧ nibblePrice 3=962 := by decide +kernel
end PIRNibble
namespace PIRMixed
structure Digit where
 radix : ℕ
 val : ℕ
 base : radix=2 ∨ radix=3
 bound : val<radix
def encode : List Digit → ℕ
 | [] => 0
 | x::xs => x.val+x.radix*encode xs
def product : List Digit → ℕ
 | [] => 1
 | x::xs => x.radix*product xs
def decode : List ℕ → ℕ → List ℕ
 | [],_ => []
 | r::rs,z => z%r :: decode rs (z/r)
theorem encode_bound (xs : List Digit) : encode xs<product xs := by
 induction xs with
 | nil => decide
 | cons x xs ih =>
  have hb := x.bound
  obtain h|h := x.base
  ·
   simp only [encode,product,h] at *; omega
  ·
   simp only [encode,product,h] at *; omega
theorem inverse (xs : List Digit) :
  decode (xs.map Digit.radix) (encode xs)=xs.map Digit.val := by
 induction xs with
 | nil => rfl
 | cons x xs ih =>
  have hb := x.bound
  have hm : (x.val+x.radix*encode xs)%x.radix=x.val  := by
   obtain h|h := x.base <;> simp only [h] at * <;> omega
  have hd : (x.val+x.radix*encode xs)/x.radix=encode xs := by
   obtain h|h := x.base <;> simp only [h] at * <;> omega
  simp only [List.map_cons,encode,decode,hm,hd,ih]
theorem width_bound (M : ℕ) : M≤2^(Nat.clog 2 M) := Nat.le_pow_clog (by decide) M
theorem width_subadd (M N : ℕ) :
  Nat.clog 2 (M*N)≤Nat.clog 2 M+Nat.clog 2 N := by
 apply Nat.clog_le_of_le_pow
 rw [pow_add]
 exact Nat.mul_le_mul (width_bound M) (width_bound N)
theorem product_bound (xs : List Digit) : product xs≤2^(2*xs.length) := by
 induction xs with
 | nil => simp [product]
 | cons x xs ih =>
  have hb : x.radix≤4 := by have := x.base; omega
  calc
   product (x::xs)=x.radix*product xs := rfl
   _≤4*2^(2*xs.length) := Nat.mul_le_mul hb ih
   _=2^(2*(x::xs).length) := by simp only [List.length_cons]; rw [Nat.mul_add,pow_add]; simp; omega
end PIRMixed
namespace PIRMixed
theorem width_linear (xs : List Digit) : Nat.clog 2 (product xs)≤2*xs.length :=
 Nat.clog_le_of_le_pow (product_bound xs)
theorem encode_binary (xs : List Digit) : encode xs<2^(Nat.clog 2 (product xs)) :=
 (encode_bound xs).trans_le (width_bound (product xs))
end PIRMixed
namespace PIRBatch
theorem width_shift (M z : ℕ) (hM : 1≤M) :
 Nat.clog 2 (2^z*M)=z+Nat.clog 2 M := by
 have hp : 0<2^z := by positivity
 have hz : z≤Nat.clog 2 (2^z*M) := by
  calc
   z = Nat.clog 2 (2^z) := (Nat.clog_pow 2 z (by decide)).symm
   _ ≤ Nat.clog 2 (2^z*M) := Nat.clog_mono_right 2 (by nlinarith)
 apply le_antisymm
 · apply Nat.clog_le_of_le_pow
   rw [pow_add]
   exact Nat.mul_le_mul_left _ (Nat.le_pow_clog (by decide) M)
 · have hb := Nat.le_pow_clog (by decide : 1<2) (2^z*M)
   have he : 2^Nat.clog 2 (2^z*M)=2^z*2^(Nat.clog 2 (2^z*M)-z) := by
    rw [←pow_add, Nat.add_sub_of_le hz]
   rw [he] at hb
   have hm : M≤2^(Nat.clog 2 (2^z*M)-z) := by nlinarith
   have hc := Nat.clog_le_of_le_pow hm
   omega
theorem state_bound (k : ℕ) (hk : k≤16) : 2^(k-1)≤32768 := by
 calc
  2^(k-1)≤2^15 := Nat.pow_le_pow_right (by decide) (by omega)
  _=32768 := by decide
end PIRBatch
