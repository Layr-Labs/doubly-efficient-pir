# Punctured-flat two-server PIR: a self-contained proof at server-work index α* > ½·log₂3

## 0. Result, scope and credit

Let θ = ½·log₂3 ≈ 0.7924812503605781 and let α* = P/Q with

```text
P = 1692802933680684038723686761240097303856134035664445156711831788
Q = 2136079475584388374837405183669259626032564806512169789943947407
```

(gcd(P,Q) = 1; α* − θ ≈ 1.64·10⁻¹²⁸ > 0, proved in §9).

**Theorem.** For every integer n ≥ 2 the protocol Π_n of §3–§5 is a uniform, single-round, stateless-client,
two-server PIR with preprocessing that has perfect correctness and perfect one-server view privacy, uses no
computational assumption, no private hint and no setup randomness, and satisfies, for every database, every
index and every value of the client's randomness (c denotes an absolute constant, which may differ between
occurrences here and below):

| Resource | Proved worst-case bound | Declared envelope | Index |
|---|---|---|---|
| T (persistent bit probes, both servers) | T(n) < 12·n^θ | O(n^α*) | α* |
| S (max persistent bits per server) | S(n) = 2N < 4n (total 3N < 6n) | O(n) | 1 |
| C (bits of q₁, q₂, a₁, a₂) | C(n) < 12·n^θ + 2·log₂n + 3 | O(n^α*) | α* |
| P (preprocessing bit operations) | P(n) ≤ c·n·(log₂n)² | O(n·(log₂n)²) | 1 |
| U (online bit operations, both servers) | U(n) ≤ c·n^θ·(log₂n)³ | O(n^α*) | α* |
| L (client bit operations) | L(n) ≤ c·n^θ·(log₂n)³ | O(n^α*) | α* |

Since θ < α*, n^θ·(log₂n)³ = O(n^α*) (for every fixed ε > 0 and k, (log₂n)^k = O(n^ε); take ε = α* − θ). The
constant hidden in that last step is very large because α* − θ is tiny; the explicit bounds in the second
column, with exponent θ and small constants, are what the proof establishes directly. The
exponent θ is irrational, so a rational α* just above it is declared; it was obtained from the continued
fraction of θ under the grammar's 64-digit limit, and only the inequality α* > θ of §9 is used.

**Credit and novelty.** The construction idea is not mine. Storing the database at one server and its
Walsh–Hadamard transform modulo 3 at the other, answering a coset sum from the transform and removing the
other points of the coset ("punctures") with subcubes read by the first server, with the code chosen by
conditional expectations and the balance point d ≈ (1 − θ)m, is the scheme of the earlier Yukon submissions
`0ccb1267-e12b-45e8-bb75-9dca8e468467` (a resubmission of repository PR #1287) and
`425607b1-7717-4cdb-9dfb-7ea623e9c704`, whose public notes I read; I did not read their proof files. Those
entries, and others at the same index, precede this one. **This submission claims no smaller exponent and no
new scheme.** What it contributes is an independently written, shorter proof of a simplified variant: every
party recomputes the public code from n (nothing public is stored or sent), enumeration is by plain counters,
and all polylogarithmic factors are absorbed by α* > θ. It differs from Henzinger–Ragavan (EUROCRYPT 2026;
finite differences of a multilinear extension, both servers holding the same table, index H(1/4) ≈ 0.8113)
and from Henzinger–Ragavan (arXiv:2611.11859; modular forms, index 0.82) in the encoding (distinct server
states), the reconstruction identity (§2.3) and the exponent. I do not know whether a different
linear code could lower the exponent of this scheme; no optimality is claimed.

## 1. Model and conventions

Bits, vectors and integers. For m ≥ 1, an integer x ∈ {0,…,2^m − 1} is identified with its bit vector
(x_0,…,x_{m−1}) ∈ F₂^m, x = Σ_j x_j 2^j. ⊕ is bitwise XOR, ∧ bitwise AND, u·x = Σ_j u_j x_j mod 2, wt(x) the
number of ones. Indices i ∈ [n] = {1,…,n}; ι = i − 1.

Cost model (rules.md, "Computational model"). Algorithms are bit-RAM programs. A Boolean operation on bits
costs 1. Reading or writing one bit of any memory, persistent or transient, at an explicit binary address of
ℓ bits costs ℓ + 1, in addition to the cost of computing the address. Arithmetic is charged at bit cost:
adding, comparing, copying or incrementing integers of w bits costs at most 4w. No multiplication of long
integers is used online. Sending or receiving a message bit costs 1 plus the cost of maintaining a position
counter. A **probe** is a read of one bit of D′₁ or D′₂; the 2-bit entries of D′₂ cost two probes each.
All bounds below are maxima over DB, i and the client's random string; no party other than the client uses
randomness.

Throughout, n ≥ 2, m = ⌈log₂n⌉ ≥ 1, N = 2^m, so n ≤ N < 2n and m ≤ log₂n + 1 ≤ 2·log₂n. Every integer
handled online has at most 2m + 2 bits and every address at most 2m + 2 bits, as checked where they occur.
An **elementary step** is a constant number of arithmetic operations on integers of at most 2m + 2 bits
together with a constant number of reads or writes of words of at most 2m + 2 bits at addresses of at most
2m + 2 bits; it costs at most c₀·m² bit operations for an absolute constant c₀ (a word access is at most
2m + 2 bit accesses of cost at most 2m + 3 each).

## 2. Public parameters and three lemmas

### 2.1 The dimension d

Let d = max{ t ∈ ℤ, t ≥ 0 : 3^m ≤ 4^{m−t} }. The set contains t = 0 and no t > m, so 0 ≤ d ≤ m. Every
algorithm computes d from n by forming 3^m (m triplings, each one shift and one addition of integers of at
most 2m bits) and comparing it with the powers of two 4^{m−t}, t = 0,…,m, all integers of at most 2m + 1
bits: at most c·m² bit operations, below every bound claimed. Put K = 2^{m−d}.

**(F1)** 3^m ≤ 4^{m−d}, i.e. 4^d·3^m ≤ 4^m, i.e. 2^d·(3/2)^m ≤ 2^{m−d} = K. Consequently 4^d ≤ (4/3)^m ≤
(3/2)^m ≤ 2^d·(3/2)^m ≤ K, and in particular 2^d ≤ K.

**(F2)** K < 4·n^θ. Proof: by maximality 3^m > 4^{m−d−1}, so 2^{2(m−d−1)} < 3^m and K = 2^{m−d} < 2·3^{m/2} =
2·2^{θm} = 2·N^θ < 2·(2n)^θ < 4·n^θ, using 3^{m/2} = 2^{(m/2)·log₂3} and 2^θ < 2. ∎

**(F3)** m² ≤ 4·(3/2)^m ≤ 4K for every m ≥ 1. Proof: for m = 1,…,6 the pairs (m², 4·(3/2)^m) are (1, 6),
(4, 9), (9, 13.5), (16, 20.25), (25, 30.375), (36, 45.5625); for m ≥ 6, (m+1)²/m² ≤ 49/36 < 3/2, so the
inequality persists by induction. The second inequality is (F1). ∎

### 2.2 The code (algorithm GEN)

Vectors v ∈ F₂^d are the integers 0,…,2^d − 1. GEN outputs rows g_0,…,g_{m−1} ∈ F₂^d. For v ∈ F₂^d the
codeword c_v ∈ F₂^m has (c_v)_j = g_j·v. The map v ↦ c_v is F₂-linear. If d = 0 the only v is 0 and GEN does
nothing.

GEN keeps integers z[v] (v = 1,…,2^d − 1), initially 0. For j = 0,…,m − 1: for each g = 0,…,2^d − 1 compute
the integer σ(g) = Σ_{v≠0} 2^{z[v] + 1 − (g·v)}; let g_j be the least g minimising σ(g); then for every v ≠ 0
add 1 − (g_j·v) to z[v].

After row j is fixed, z[v] is the number of j′ ≤ j with (c_v)_{j′} = 0. Let Ψ_j = Σ_{v≠0} 2^{z[v]} before row j
is chosen (Ψ_0 = 2^d − 1) and Ψ_m its final value.

**Lemma 1.** A := Σ_{v≠0} 2^{m − wt(c_v)} = Ψ_m ≤ (2^d − 1)·(3/2)^m, hence A < K (and A = 0 if d = 0).

Proof. For fixed v ≠ 0 exactly 2^{d−1} of the 2^d vectors g have g·v = 1. So Σ_g σ(g) = Σ_{v≠0} 2^{z[v]}·
(2^{d−1}·1 + 2^{d−1}·2) = 2^d·(3/2)·Ψ_j, and the minimum of σ is at most its average (3/2)·Ψ_j. With g = g_j,
σ(g_j) is exactly the new value Ψ_{j+1}. Induction gives Ψ_m ≤ (3/2)^m·(2^d − 1) < 2^d·(3/2)^m ≤ K by (F1).
Finally m − wt(c_v) is the final z[v]. ∎

Cost of GEN. σ(g) < 2^d·2^{m+1}, an integer of at most m + d + 2 ≤ 2m + 2 bits; z[v] ≤ m; the array z has
2^d entries of ⌈log₂(m+1)⌉ bits, addresses of at most 2m bits. One term of σ(g) costs one inner product
(at most 2d ≤ 2m bit operations) and one elementary step. There are m·2^d·(2^d − 1) terms, plus m·2^d
comparisons and m·2^d updates. Hence GEN costs at most c·m³·4^d ≤ c·m³·K bit operations by (F1). GEN is
deterministic and depends only on n, so all parties obtain the same rows.

### 2.3 Fourier lemma

For f : F₂^m → {0,1} let W(u) ∈ {0,1,2} be the residue modulo 3 of the integer Σ_x f(x)·(−1)^{u·x}.

**Lemma 2.** Let L ⊆ F₂^m be a linear subspace of dimension e, and U = {u : u·ℓ = 0 for all ℓ ∈ L}. Then
|U| = 2^{m−e} and, for every ι ∈ F₂^m,

  Σ_{u∈U} (−1)^{u·ι}·W(u) ≡ 2^{m−e}·Σ_{x ∈ ι⊕L} f(x)  (mod 3).

Proof. U is the solution space of e independent linear equations, so |U| = 2^{m−e}. Modulo 3 the left side
is Σ_x f(x)·Σ_{u∈U} (−1)^{u·(x⊕ι)}. If z := x⊕ι ∈ L every term of the inner sum is 1 and it equals |U|.
If z ∉ L there is u₀ ∈ U with u₀·z = 1: otherwise z is orthogonal to U, but the set of vectors orthogonal
to U is a subspace of dimension m − (m − e) = e containing L, hence equal to L. Then u ↦ u⊕u₀ pairs the
elements of U with opposite signs and the inner sum is 0. ∎

Since 2 ≡ −1 (mod 3), 2^{m−e} ≡ (−1)^{m−e} is its own inverse modulo 3.

## 3. Preprocessing

Let f(x) = DB[x+1] for 0 ≤ x < n and f(x) = 0 for n ≤ x < N.

* D′₁ is the N-bit array with D′₁[x] = f(x) (addresses of m bits).
* D′₂ is the 2N-bit array holding W(u) ∈ {0,1,2} in binary, the low bit at address 2u and the high bit at
  address 2u+1 (addresses of m + 1 bits; the pattern 11 never occurs), with W as in §2.3 for this f. Whenever
  an entry is sent, its low bit is sent first.

No other persistent state exists; DB is discarded. D′₂ is computed in place by the Walsh–Hadamard recursion
modulo 3: initialise entry x to f(x); for t = 0,…,m − 1 and every x with x_t = 0, replace the entries
(a, b) at x and x + 2^t by (a + b mod 3, a − b mod 3).

**Lemma 3.** The final array is W. Proof. By induction on t, after stages 0,…,t − 1 entry x holds
Σ_z f(z)·(−1)^{Σ_{j<t} x_j z_j} mod 3, the sum over z agreeing with x in coordinates j ≥ t: stage t replaces
the pair for x_t = 0, 1 by sum and difference, which is the same expression with t + 1. At t = m it is W(x). ∎

Cost. Reading the n bits of DB and writing D′₁ and the initial D′₂: at most 3N bit accesses, each at most
c·m including the counter. The transform has m stages; a stage scans the N values of x, tests the bit x_t
(at most c·m per x including the counter) and performs N/2 butterflies; each butterfly reads and writes four
bits at (m+1)-bit addresses and does constant-size arithmetic: at most c·m bit operations. So P(n) ≤ c·N·m² ≤ c′·n·(log₂n)². Storage: |D′₁| = N, |D′₂| = 2N,
S(n) = 2N < 4n, total 3N < 6n. Preprocessing is deterministic and independent of any query.

## 4. The online protocol

**Query(n, i).** Sample r uniformly from F₂^m (m random bits). Send q₁ = r to server 1 and q₂ = y := ι ⊕ r
to server 2. State st = (i, r).

For v ≠ 0 let Z_v = {j : (c_v)_j = 0} = {j_0 < … < j_{s_v − 1}}, s_v = m − wt(c_v), and for x ∈ F₂^m let
τ_v(x) = Σ_k x_{j_k}·2^k. For r ∈ F₂^m the **block** B_v(r) is the list of the 2^{s_v} vectors x with x_j = r_j
for all j ∉ Z_v, ordered by increasing τ_v(x). Thus x is in B_v(r) iff x agrees with r on the support of
c_v, and then x is its element number τ_v(x) (counting from 0).

**Answer₁(n, D′₁, r).** Run GEN. For v = 1,…,2^d − 1 in increasing order, compute c_v and Z_v and, for
t = 0,…,2^{s_v} − 1, form the element x of B_v(r) with τ_v(x) = t and append the bit D′₁[x] to a₁.
So a₁ has exactly A = Σ_{v≠0} 2^{s_v} bits and block v starts at offset o_v = Σ_{0<v′<v} 2^{s_{v′}}.

**Answer₂(n, D′₂, y).** Run GEN.
1. For v = 1,…,2^d − 1 compute c_v. If y ∧ c_v = 0 for some v, output the one-bit answer a₂ = 0 and stop.
2. Otherwise let M_y be the d × m matrix whose row t (0 ≤ t < d) is y ∧ c_{2^t}. Run procedure NB (below) to
   get vectors h_0,…,h_{m−d−1}. Output the bit 1 followed, for k = 0,…,K − 1 in increasing order, by the two
   bits of W(u_k), where u_k = ⊕_{t : bit t of k is 1} h_t.

**Procedure NB(M)** (deterministic Gauss–Jordan elimination over F₂). Process columns 0,…,m − 1 in order,
keeping a count ρ of pivots found. In column col, if some row of index ≥ ρ has a 1 there, swap the least such
row into position ρ, XOR it into every other row having a 1 in column col, record col as the ρ-th pivot
column and increase ρ. At the end the matrix is in reduced row echelon form with ρ pivots. For each non-pivot
column φ, in increasing order, output the vector h with h_φ = 1, h_{p} = (entry of the row whose pivot column
is p, in column φ) for each pivot column p, and 0 elsewhere. These m − ρ vectors are a basis of {u : M·u = 0}:
row operations do not change the solution set; in reduced echelon form the row with pivot column p reads
u_p = Σ_{non-pivot φ} (entry of that row in column φ)·u_φ, so the solutions correspond one-to-one to the
assignments of the m − ρ non-pivot coordinates, and the vector output for φ is the solution with non-pivot
coordinate φ equal to 1 and the other non-pivot coordinates 0.

**Lemma 4.** In step 2, the rows of M_y are linearly independent, NB returns exactly m − d vectors, and
{u_k : 0 ≤ k < K} = U_y := {u : u·(y ∧ c_v) = 0 for all v ∈ F₂^d}, each element once. Moreover the map
v ↦ y ∧ c_v is injective and its image L_y is a subspace of dimension d with U_y = {u : u·ℓ = 0 ∀ℓ ∈ L_y}.

Proof. v ↦ y ∧ c_v is linear because v ↦ c_v is linear and ∧ with a fixed vector distributes over ⊕. Step 1
did not stop, so its kernel is {0}: it is injective and L_y has dimension d. Its image is spanned by the
images y ∧ c_{2^t} of the unit vectors, i.e. by the rows of M_y; these d vectors span a space of dimension d,
so they are independent and ρ = d. A vector u is orthogonal to L_y iff M_y·u = 0. The u_k run over all
F₂-combinations of a basis of that null space, each once. ∎

**Reconstruct(n, i, r, a₁, a₂).** Let ι = i − 1, y = ι ⊕ r. Run GEN and compute s_v, Z_v, o_v for all v ≠ 0.
* If the first bit of a₂ is 0: let v be the least v ≥ 1 with y ∧ c_v = 0. Output the bit a₁[o_v + τ_v(ι)].
* If it is 1: run NB(M_y) and form the u_k as server 2 does; let w_k ∈ {0,1,2} be the k-th 2-bit entry of
  a₂. Compute Σ := Σ_k (−1)^{u_k·ι}·w_k mod 3 and R := (−1)^{m−d}·Σ mod 3. For each v ≠ 0 let x_v = ι ⊕
  (y ∧ c_v) and b_v = a₁[o_v + τ_v(x_v)]. Output the residue (R − Σ_{v≠0} b_v) mod 3.

There is one message to each server and one reply from each; servers do not interact; the client keeps no
state between queries.

## 5. Perfect correctness

Fix n, DB, i and r; everything is deterministic given r. Servers and client run the same GEN, so they use
the same c_v, blocks and offsets, and the same NB output.

*Fact (blocks).* If x agrees with r on the support of c_v, then a₁[o_v + τ_v(x)] = D′₁[x] = f(x) (§4).

*Case flag 0.* The client's v satisfies y ∧ c_v = 0, i.e. ι_j = r_j whenever (c_v)_j = 1. By the fact, the
output is f(ι) = DB[i]. (Server 2 stopped in step 1, so such a v exists and the client finds the least.)

*Case flag 1.* By Lemma 4 the w_k are W(u_k) with u_k ranging once over U_y, and L_y has dimension d.
Lemma 2 with L = L_y, e = d gives Σ ≡ 2^{m−d}·Σ_{x∈ι⊕L_y} f(x), so R ≡ Σ_{x∈ι⊕L_y} f(x) (mod 3). By
injectivity, ι ⊕ L_y consists of the 2^d distinct points x_v = ι ⊕ (y ∧ c_v), v ∈ F₂^d, with x_0 = ι. For
v ≠ 0 and (c_v)_j = 1 we have (x_v)_j = ι_j ⊕ y_j = r_j, so by the fact b_v = f(x_v). Therefore
R − Σ_{v≠0} b_v ≡ f(ι) (mod 3), and since f(ι) ∈ {0,1} the output residue equals f(ι) = DB[i].

Both cases hold for every DB, i and r, and for d = 0 (then only case flag 1 occurs, with no punctures). Hence
Pr[Reconstruct = DB[i]] = 1.

## 6. Perfect one-server privacy

Fix n and DB. D′₁ and D′₂ are deterministic functions of DB; there is no setup randomness and no server
randomness. Server 1's query is r, uniform on F₂^m for every i. Server 2's query is y = ι ⊕ r, uniform on
F₂^m for every i because r ↦ ι ⊕ r is a bijection. Everything else in server j's view (the addresses it
reads, the values read, all intermediate values and its answer) is a deterministic function of (n, D′_j, q_j)
by §4. Hence View_j(DB, i) is the image of a uniform m-bit string under a fixed function, the same for all
i: View_j(DB, i) ≡ View_j(DB, i′) exactly, for j = 1, 2.

## 7. Online resource bounds

Recall A < K (Lemma 1), K < 4n^θ (F2), 2^d ≤ 4^d ≤ K (F1), m² ≤ 4K (F3).

**T.** Server 1 probes D′₁ once per bit of a₁: A < K probes. Server 2 makes no probe in step 1 and 2K probes
in step 2. No other persistent memory exists (GEN, NB and all counters use transient memory, charged in U).
So T(n) ≤ A + 2K < 3K < 12·n^θ on every branch.

**C.** |q₁| + |q₂| = 2m ≤ 2·log₂n + 2; |a₁| = A < K; |a₂| ≤ 1 + 2K. So C(n) < 2m + 3K + 1 < 12·n^θ +
2·log₂n + 3.

**U.** Server 1: GEN costs at most c·m³·K. For each of the fewer than 2^d ≤ K vectors v: computing c_v is
m inner products of d bits, each after reading a row g_j from transient memory (one elementary step): at
most c·m³ operations; listing Z_v is m elementary steps. For each of the A < K
output bits: incrementing the counter t, assembling x from r, c_v, Z_v and t (m bit selections, each an
elementary step), one probe at an m-bit address and one append: at most c·m³. Total at most c·m³·K.
Server 2: GEN (≤ c·m³·K); step 1, fewer than 2^d ≤ K tests of cost c·m³ each (computing c_v as above and one AND-and-compare); NB on a d × m matrix, at most
m columns, each with at most d row operations on m-bit rows, each row operation at most m elementary steps:
at most c·m⁵ ≤ 4c·m³·K by (F3); then K iterations, each forming u_k from at most m − d basis vectors
(m elementary steps), two probes at (m+1)-bit addresses and two appends: at most c·m³ each. Total at most
c·m³·K. Hence U(n) ≤ c·m³·K ≤ c′·n^θ·(log₂n)³ on every branch.

**L.** Query: m random bits and one XOR, at most c·m. Reconstruct: GEN (≤ c·m³·K); s_v, Z_v, o_v for fewer
than K vectors v, with o_v < K an integer of at most m bits (≤ c·m³ each); case flag 0: fewer than K tests
and one read of a₁ at an address of at most m + 1 bits; case flag 1: NB (≤ 4c·m³·K), K iterations forming
u_k, the parity u_k·ι, a read of two bits of a₂ and an update of a residue mod 3 (≤ c·m³ each), and fewer
than 2^d ≤ K punctures, each computing x_v, τ_v(x_v) and one read of a₁ (≤ c·m³ each). Storing the received
a₁, a₂ costs at most c·m per bit. Hence L(n) ≤ c·m³·K ≤ c′·n^θ·(log₂n)³.

These bounds, §3's bounds for S and P, and the table of §0 hold jointly for the one protocol Π_n with the
single parameter choice (m, d, GEN) of §2.

## 8. Uniformity

Preprocess, Query, Answer₁, Answer₂ and Reconstruct are the explicit algorithms above, with n as their only
non-data input besides the declared inputs. The parameters m, N, d and the rows g_j are computed from n by
the stated deterministic procedures inside each algorithm and are charged to P, U or L where they run.
No advice string, stored public table, hint, or interaction beyond one query and one reply per server is used.

## 9. Certificate that α* > θ

Let a = artanh(1/7) = Σ_{j≥0} 1/((2j+1)·7^{2j+1}) and b = artanh(1/17) = Σ_{j≥0} 1/((2j+1)·17^{2j+1}).
Since 2·artanh(x) = ln((1+x)/(1−x)), 2a = ln(4/3) and 2b = ln(9/8). From 2 = (4/3)²·(9/8) and
3 = (4/3)³·(9/8)² we get ln2 = 4a + 2b and ln3 = 6a + 4b, so θ = ln3/(2·ln2) = (3a + 2b)/(4a + 2b). As
4a + 2b > 0 and Q > 0,

  P/Q > θ ⟺ P·(4a + 2b) > Q·(3a + 2b) ⟺ X·a > Y·b, where X = 4P − 3Q, Y = 2Q − 2P.

```text
X = 362973307969571030382531493952610337326841723121271257015484931      (> 0)
Y = 886553083807408672227436844858324644352861541695449266464231238      (> 0)
```

Let S = 10^140. Define the integers
A_low = Σ_{j=0}^{81} ⌊S/((2j+1)·7^{2j+1})⌋ and B_up = 1 + Σ_{j=0}^{57} ⌈S/((2j+1)·17^{2j+1})⌉.
Then A_low ≤ S·a (all terms of the series are positive). And B_up ≥ S·b: the omitted tail is
Σ_{j≥58} 1/((2j+1)·17^{2j+1}) < 17^{−117}·(1/117)·(1/(1 − 17^{−2})) < 17^{−117} < 10^{−140}, because
17^117 > 10^143. The values are

```text
A_low = 14384103622589046371960950299691371575175485544888052825333284267464647536039023216905544958955264314801646648759175286250151812279287064611
B_up  = 5889151782819172726939705473526085253424035628236657055367431939740386026406689346482076431910405747496780753510183714183972387229332398581
X*A_low = 5221045674068236234089783810639702160029070060118341417499004859711733302473320536749063196322075550476696553750160258338984236290831429493427192329927974711111964588068016956497591694885898951693876841
Y*B_up  = 5221045674068236234089783810639702160029070060118341417499004859711733302473320536749063196322075550476696553750160258338984233865714681591903199471953471381049767563896697634488524665464260852767073278
X*A_low - Y*B_up = 2425116747901523992857974503330062197024171319322009067029421638098926803563 > 0
```

Hence S·X·a ≥ X·A_low > Y·B_up ≥ S·Y·b, so X·a > Y·b and α* = P/Q > θ. (Sanity: a ≈ 0.14384103622589046,
b ≈ 0.05889151782819173, X/Y ≈ 0.40942, b/a ≈ 0.40942; the two products have 202 digits, agree in their first 126
and differ in the next, consistent with α* − θ ≈ 1.6·10⁻¹²⁸.) The file `certificate.py` recomputes every integer
above with Python integers only; it is a replay aid, not a declared check, and no claim depends on running it.
