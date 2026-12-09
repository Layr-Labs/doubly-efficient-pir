# Streaming Walsh preprocessing for punctured-flat two-server PIR

## Scope, provenance, and change

This submission builds on the asymmetric raw/Walsh punctured-flat construction
in production submission `0ccb1267-e12b-45e8-bb75-9dca8e468467`, evaluated at
commit `746c01accb48d597254b68b344ef9d8237e8295a`. We reuse its construction
idea and exact rational exponent certificate. We also reuse the simpler padded
F3 representation, integer conditional-expectation generator, repeated raw-list
format, and reconstruction from `fa14dc60-66b7-462e-95c3-146b5657530d`, commit
`47b4ed1047c3309e50cba3f5387b59ecf235b7e3`. All needed arguments are reproduced;
neither an accepted result nor an external file is a premise of this proof.

The change is a rotate-and-butterfly streaming setup with explicitly maintained
binary addresses. Its direct preprocessing bound is
O(n log2(n) log2(log2(n)+2)), hence the supported bound
O(n (log2 n)^(3/2)). The first predecessor declares O(n (log2 n)^2);
the second declares O(n (log2 n)^3). This is a preprocessing improvement,
**not** a new online exponent or a claimed breakthrough below
$\theta=\log_2(3)/2$. The streaming Walsh schedule and counter technique are
standard algorithmic tools; we claim their application and explicit accounting
here, not their invention. We keep the first predecessor's exact exponent
$\alpha>\theta$ and its four supported logarithmic envelopes.

We trade the first predecessor's at-most-n-bit-per-server representation for
simple states of N and 2N bits, where n<=N<2n. Thus the structured storage bound
is still O(n), but its stronger finite storage guarantee is **not** retained.
No finite-layout improvements from that predecessor are claimed. The wider
literature includes Henzinger and Ragavan, *Two-Server Private Information
Retrieval in Sublinear Time and Quasilinear Space*, EUROCRYPT 2026,
https://eprint.iacr.org/2025/2008, and *Doubly-Efficient Private Information
Retrieval from Modular Forms*, https://arxiv.org/abs/2611.11859. We do not claim
that the known punctured-flat architecture is a new contribution here.

## 1. Parameters and representation

For n>=2 set m=ceil(log2 n), N=2^m, and

$$d=\max\{t\in\mathbb Z_{\ge0}:4^t3^m\le4^m\}.
\tag{1}$$

This integer exists and is less than m. Identify integers 0,...,N-1 with
m-bit vectors over F2, least significant bit first. Write + for XOR of such
vectors, x*y for their coordinatewise product, and u dot x for their binary
inner product. Let f(x) be DB[x+1] at integer x<n and zero otherwise.
A target i has vector index I=bin_m(i-1). Residue arithmetic is over F3;
a residue is represented by its canonical integer 0,1,2 in two bits.
Define

$$W(u)=\sum_{x\in\mathbb F_2^m}(-1)^{u\cdot x}f(x)\pmod3.\tag{2}$$

Public n is an input to every algorithm. There are no keys, hints, setup
coins, advice strings, or persistent public parameter tables. All algorithmic
parameters are uniformly computed. The only randomness is m fresh unbiased
client bits per retrieval.

## 2. A deterministic public binary code

Construct an m by d binary matrix G as follows. For d=0 use the unique empty
matrix. Otherwise maintain integers w_v=1 for 1<=v<2^d. In each of m stages,
for every row g in F2^d compute

$$S(g)=\sum_{v=1}^{2^d-1}w_v(2-(g\cdot v)).$$

Choose the least integer g minimizing this score; append it as the next row
of G and replace each w_v by w_v(2-(g dot v)). All comparisons and updates
are exact integer operations. Define c(v)=Gv and

$$A=\sum_{v\ne0}2^{m-|c(v)|}.$$

After j rows, w_v=2^{j-|c_{<j}(v)|}. For each nonzero v, exactly half the
candidate g have g dot v=0 and half have value 1. The average score is
therefore (3/2) sum_v w_v. Choosing its minimum gives, inductively,

$$A\le (2^d-1)(3/2)^m<2^{m-d}=:K.\tag{3}$$

The last strict inequality follows from (1), with d=0 handled by A=0.
If c(v)=0 for some nonzero v, its single contribution would be 2^m>=K,
contradicting (3). Thus G has rank d. This also proves that the exceptional
raw-offset union defined next is a proper subset of F2^m.

For v=1,...,2^d-1 define B_v={x:x*c(v)=0}. List the zero positions of c(v)
as j_0<...<j_{s_v-1}; then |B_v|=2^{s_v}. Enumerate B_v by placing the bits
of integers t=0,...,2^{s_v}-1 into these positions, zero elsewhere. For x in
B_v its rank is rank_v(x)=sum_h x_{j_h}2^h. This includes s_v=0, when B_v={0}.
Concatenate these blocks in increasing v order, **retaining duplicates**.
The list has A entries. Its block offset is off(v)=sum_{w<v}2^{s_w}.
Every repeated data read is charged again. The list is generated online,
not retained in a persistent cache.

## 3. Preprocess: streaming Walsh transform

The first server's final state is the N bits of f. Initialize a temporary
array F of N two-bit residues to f. Use a second equally sized array H.
For each of m passes, scan F in consecutive pairs (a,b). Write (a+b) mod 3
to the next entry of the lower half of H, and (a-b) mod 3 to the next entry
of the upper half. These are three monotonically advancing streams: one
input, two outputs. Swap the roles of F and H and repeat. Each pass fully
writes its destination. Return the final F as the second server's state.
All temporary arrays and the original input are discarded. This is a public,
deterministic algorithm; no database-dependent state other than f and W
survives. At most two length-2N residue buffers and O(m) cursor bits are
needed during the transform, in addition to the raw table.

Here is the exact permutation and correctness of the schedule. Denote a
binary index by its most-significant-first tuple (x_{m-1},...,x_0). A pass
transforms the low coordinate x_0 into a frequency u_0 and moves u_0 to the
front: its new physical order is (u_0,x_{m-1},...,x_1). In the next pass the
low coordinate is x_1; the order becomes (u_1,u_0,x_{m-1},...,x_2). By induction,
after s passes its entries are the partial character sums over x_0,...,x_{s-1}
in physical order

$$(u_{s-1},...,u_0,x_{m-1},...,x_s).$$

The sum output is u_s=0 and the difference output u_s=1. After m passes
all coordinates have been transformed, and the physical order is
(u_{m-1},...,u_0), precisely the ordinary integer order in (2).
Thus the stored array is W, with no final permutation or hidden lookup.

### 3.1 Explicit stream-address accounting

We use the permitted bit-addressed RAM: each data-memory operation reads or
writes one bit at an explicit binary address. It does not read a word in one
probe. Boolean work, constructing and changing addresses, cursor arithmetic,
transient memory accesses, and every data access are charged. A memory
operation may use an **already formed address register**. Reusing such a
register is not a unit-cost multi-bit arithmetic operation: no operation on
all its bits is performed merely to preserve them. This is the usual RAM
memory-access interface, not a free external lookup oracle. In particular,
we do not assume that an increment, addition, or arbitrary address can be
formed at unit cost. The saving below is in generating the explicit addresses,
not in reclassifying data reads or setup work as free.

Reserve a fixed number of contiguous work arrays and address registers of
w=O(m) bits. A stream cursor initially contains its full binary start address,
charged O(m^2) conservatively. Its subsequent positions are generated by
ripple increment: test low bits, turn trailing ones to zero, and turn the
first zero to one. A carry-position cursor uses O(log(w+2)) bits. Addressing
a selected bit of an address register and updating this small cursor costs
O(log(w+2)) Boolean operations, including its local scratch addressing. No
arbitrary O(m)-bit integer operation is unit cost. Return the carry-position
cursor to zero between increments; even charging each such reset the full
O(log(w+2)) fits the bound below. The end of a stream is detected by a separate
binary countdown, not a fresh O(m)-bit comparison of cursor and end on every
bit. For B>0 initialize this countdown to B-1; after each emitted bit,
decrement it by a borrow scan and terminate on underflow. Thus exactly B
bits are emitted, including when B=1. Zero-length streams are treated
separately. This has the same carry bound. Branching on an individual bit
has unit Boolean cost.

For any interval of B consecutive increments of a w-bit binary cursor,
bit h is tested or changed O(B/2^h+1) times. Summing over 0<=h<w gives
O(B+w) tests and writes, including all carry propagation. The same estimate
holds for the countdown. Reading/writing each data bit adds B operations.
Thus a sequential stream of B bits costs

$$O((B+w)\log_2(w+2)+m^2),\tag{4}$$

including its initial address, all changed address bits, loop control, and
transient cursor accesses. The whole cursor is not recopied for each memory
operation. If it were, that different implementation would have an avoidable
O(m) address-copy cost per bit and would not prove our improved bound.
This estimate is for the **entire deterministic execution**, not an expected
cost and not amortization over several queries or databases.

Every pass in Section 3 performs O(N) two-bit arithmetic operations and O(N)
streamed data-bit accesses. Residue addition/subtraction is a fixed Boolean
circuit on four input bits; its finite truth table needs no stored lookup.
Stream intervals have length at most 2N and start at fixed buffer bases or
half-buffer boundaries. Creating these bases and reset cursors is polynomial
in m. Hence m passes use O(N m log2(m+2)+poly(m)) bit operations. Copying the
input, zero padding, and constructing the final persistent states can even
be charged the conservative O(Nm) bound; it is included. Computation of m
and all buffer lengths is polynomial in m. Preprocessing need not construct
G or any online raw list. Since N<2n and m=O(log n),

$$P(n)=O(n\log_2 n\log_2(\log_2 n+2))
      =O(n(\log_2 n)^{3/2}).\tag{5}$$

The final implication uses log2(x+2)=O(sqrt(x)) as x tends to infinity.
For example the exponential series shows (ln t)/t^{1/2}->0. Polynomial
terms in m are dominated by the displayed n-dependent bound. This setup
account includes both server states and every transient read and write.

## 4. Query, replies, and reconstruction

**Query.** Form I, sample r uniformly from F2^m, and send r to server 1 and
y=I+r to server 2. Retain (I,r,y) until reconstruction, then discard it.
The queries have m bits each. There is one query and one reply per server.

**Answer 1.** Compute m,d,G. Enumerate the repeated raw list in Section 2.
For each occurrence x in block B_v read f(r+x) and append that one bit.
The result is a_1 of exactly A bits (empty for d=0).

**Answer 2.** Compute m,d,G and scan all nonzero v for y*c(v)=0. If such a
v exists, make no persistent data probe and send the one-bit flag 0.
Otherwise form the d by m matrix whose rows are y*c(e_j). It has rank d,
since its kernel test has just found no nonzero vector in the kernel of
the map v->y*c(v). Let L_y be its row span. Compute its binary RREF, with
left-to-right pivots and increasing free columns f_0,...,f_{m-d-1}.
For free column f_t define h_t to be 1 there, 0 in the other free columns,
and R_{j,f_t} in pivot column p_j. These h_t form a canonical basis of
L_y^perp: multiplication by R gives zero and their free coordinates form
an identity matrix. For d=0 use the standard basis of F2^m.
Send flag 1, followed by W(u) in two bits for each
u=sum_t beta_t h_t, with beta=0,...,2^{m-d}-1 in integer order. There are
K such residues and exactly 2K persistent bit probes in this branch.
Both state and response addresses explicitly use two bit positions per
residue; no field element is counted as a single bit probe.

**Reconstruct.** Recompute m,d,G and the same kernel test. If there is a
nonzero v with y*c(v)=0, take the first such v and return

$$a_1[\operatorname{off}(v)+\operatorname{rank}_v(y)].\tag{6}$$

Otherwise regenerate the RREF basis and traversal. From the second reply
compute, in F3,

$$Z=K^{-1}\sum_{u\in L_y^\perp}(-1)^{I\cdot u}W(u).$$

Here K is a power of 2, so its inverse modulo 3 is 1 or 2 according to the
parity of m-d. For each nonzero v put x_v=y*(1+c(v)), which lies in B_v.
Return the canonical residue

$$Z-\sum_{v\ne0}a_1[\operatorname{off}(v)+\operatorname{rank}_v(x_v)]
\pmod3.\tag{7}$$

The proof below shows it is always a bit. Duplicated raw-list addresses do
not confuse reconstruction: each term uses its own explicitly indexed block.
No more server accesses are made. Flags and all message lengths are specified;
no further headers or side channels are used.

## 5. Perfect correctness and complete-view privacy

In the exceptional branch y lies in B_v and r+y=I. Thus (6) is f(I)=DB[i].
In the full-rank branch L_y={y*c(v):v in F2^d} has exactly 2^d elements.
For any binary subspace L, character orthogonality gives

$$\sum_{u\in L^\perp}(-1)^{u\cdot I}W(u)
=|L^\perp|\sum_{z\in L} f(I+z)\pmod3.\tag{8}$$

Indeed expand (2) and interchange finite sums. For I+x in L, every inner
character is 1. Otherwise a vector u_0 in L^perp with u_0 dot (I+x)=1
exists, and pairing u with u+u_0 cancels the sum. The existence follows
from (L^perp)^perp=L, obtained by binary elimination/dimension counting.
Since |L_y^perp|=K is invertible in F3, Z is the sum over I+L_y.
For every nonzero v,

$$r+x_v=r+y+y*c(v)=I+y*c(v).$$

Injectivity ensures these are exactly the non-target points of the flat,
with no repetitions in this correction sum. Subtracting them in (7) leaves
f(I). Its canonical F3 residue is 0 or 1 and equals the requested bit.
This proves correctness for every DB, i, and every random mask, including
d=0 (empty correction and the full Walsh spectrum). All n>=2 are covered.

Setup is deterministic and query-independent. For each fixed DB and n,
server 1's query r is uniform; server 2's query I+r is also uniform because
translation is a permutation. Each server's complete view, including its
stored state, all addresses, values, intermediate computation, branch choice,
and outgoing reply, is a deterministic function of this marginally uniform
query and its fixed state. Those distributions are exactly identical for
all target indices. No computational assumption, setup correlation, hidden
client advice, server-to-server message, or inter-request client state is used.
Two colluding servers can recover I from the queries; they are not protected.

## 6. All online resources and uniformity

Put theta=log2(3)/2. Maximality in (1) gives

$$K=2^{m-d}<2\,3^{m/2}=2N^\theta,\qquad A<K.\tag{9}$$

Also 2^{2d}<=4^m/3^m=N^{2-2theta}. Since 3^3>2^4,
theta>2/3, so 2-2theta<theta. In particular 2^{2d}=O(N^theta).
All counters and addresses in the online algorithms have O(m) bits, since
all arrays have at most N times a polynomial in m entries. Integers in the
generator have O(m) bits: w_v<=2^m and each score has at most 2^d summands
of size at most 2^{m+1}.

For the online algorithms we can use the **conservative upper charge** of
O(m) work for each addressed bit, freshly forming its address when needed.
Together with ordinary bit arithmetic this charges O(m^2) for reading,
adding, comparing, or shifting an O(m)-bit value. This is an upper bound
for the same RAM operations used in Section 3, not a second computational
model. Section 3 exploits its sequential addresses rather than rebuilding
them. Nothing in the online proof needs that optimization.

- Compute 3^m by m shift-and-add multiplications and find d with at most
  m+1 comparisons: O(m^3). The generator's m stages, 2^d candidates and
  2^d-1 messages per candidate cost O(2^{2d}m^3), including every transient
  access, dot product, score update and comparison.
- Computing all codewords, zero positions, and block lengths costs
  O(2^d m^3). Enumerate each subcube directly, not by scanning the full
  N-point cube. Expanding its counter, forming r+x, reading the raw bit,
  and appending it costs O(m^3) per occurrence, including s_v=0.
- Server 2's kernel tests cost O(2^d m^3), binary RREF O(m^4), and forming
  each enumerated orthogonal vector and reading/sending its two bits costs
  O(m^3). The branch with flag 0 still pays its entire public computation.
- Client query formation and coin generation cost O(m^2). Reconstruction
  repeats the generator, kernel tests and RREF, reads and processes the
  incoming messages, then performs at most 2^d-1 indexed corrections.
  Computing block offsets and subcube ranks costs O(m^3) per correction.
  Computing the dot product and signed sum costs O(m^3) per residue.
  Buffering every incoming bit is charged as well; A<K and (9) cover it.

Consequently both servers' total online work and the client's total work
are each O((2^{2d}+K+A)m^3+m^4)=O(n^theta (log2 n)^4).
This includes all persistent and transient memory operations, parameters,
addressing, arithmetic, response construction, and query randomness.
Scratch is at most O((K+A+2^d)poly(m)+poly(m)) bits and is discarded after
each query. It is not a precomputed database or uncharged persistent cache.

The exact worst-case total probe count is T=A+2K, because A<N ensures
there is a full-rank query y; each y is reachable for every target by a
choice of r. The exact worst-case communication is C=2m+A+1+2K.
Both are O(n^theta). The persistent states are exactly N and 2N bits;
S=2N<4n and combined storage 3N<6n. Public n is provided as input, so no
persistent metadata is required. Preprocessing reads are in P, not T.
All bounds are deterministic maxima over complete executions; none depends
on average database content or amortization over a sequence of requests.

## 7. Exact rational envelope and six joint claims

Use the same rational as predecessor 0ccb1267:

$$\alpha=
\frac{1692802933680684038723686761240097303856134035664445156711831788}
{2136079475584388374837405183669259626032564806512169789943947407}.
\tag{10}$$

For x=2,3, put z_x=(x-1)/(x+1) and define the explicit rational numbers

$$l_x=2\sum_{j=0}^{259}\frac{z_x^{2j+1}}{2j+1},\qquad
u_x=l_x+\frac{2z_x^{521}}{521(1-z_x^2)}.$$

Integrating the geometric series for 1/(1-z^2) gives l_x<ln x<u_x:
the omitted positive tail is bounded by replacing all its denominators
by 521. Exact rational arithmetic yields

$$\frac{l_3}{2u_2}<\theta<\frac{u_3}{2l_2}<\alpha<9/10.\tag{11}$$

This is a finite integer certificate, not a floating-point estimate.
For reproducibility its entire verification is given by the following
mathematical recurrence: initialize p=z_x, L=0; for j=0,...,259 set
L=L+2p/(2j+1), p=p z_x^2; now L=l_x and p=z_x^{521}. Set
U=L+2p/(521(1-z_x^2)). Compare U_3*den(alpha) with
2*L_2*num(alpha) by clearing their positive rational denominators; the
first is strictly smaller. Likewise compare 10*num(alpha) and
9*den(alpha). The calculation involves only the displayed integers and
260 positive rational terms, with no external numerical premise. The
same source certificate is cited for attribution, not as a substitute
for these definitions and verifiable inequalities.

For the fixed positive delta=alpha-theta, any fixed power of log2 n is
O(n^delta). This follows, for example, from the exponential series after
setting t=log2 n. Therefore the direct bounds of Section 6 imply

$$T,C,U,L=O(n^\alpha(\log_2 n)^{-10000}).\tag{12}$$

The large negative logarithmic power is inherited solely to compare the
same supported envelopes. It supplies **no practical finite-size speedup**;
the constants and asymptotic onset can be enormous. Our preprocessing
improvement (5) does not use this tiny-gap absorption argument.

For exactly this protocol and parameters, the six bounds are jointly:

| Resource | Full Big-O envelope | Growth index |
|---|---|---|
| T, both servers' online persistent bit probes | n^alpha (log2 n)^(-10000) | alpha |
| S, maximum persistent bits per server | n | 1 |
| C, all four messages including the flag | n^alpha (log2 n)^(-10000) | alpha |
| P, complete setup for both servers | n (log2 n)^(3/2) | 1 |
| U, total online server bit operations | n^alpha (log2 n)^(-10000) | alpha |
| L, query generation and reconstruction | n^alpha (log2 n)^(-10000) | alpha |

Each bound holds for all sufficiently large n, uniformly in DB, i and all
coins; correctness/privacy hold for all n>=2. For an envelope n^a(log n)^b
with a>0 the defined growth index is a, since log log n/log n tends to zero.
These envelopes meet S<=O(n log^2 n), P<=O(n^3 polylog n), and the 9/10
exponent caps for C,U,L. No constant-probe guarantee is claimed.
The scored U index equals the best cited candidate's alpha; the improved
resource is the supported preprocessing envelope, not the primary exponent.
