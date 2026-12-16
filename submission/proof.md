# Two-server PIR with less than one database per server

## Result and provenance

Write $m=\lceil\log_2 n\rceil$, $\theta=(\log_2 3)/2$ and
$K=\lceil\sqrt{m3^m}/8\rceil$. For all sufficiently large $n$, the scheme below
has worst-case bounds

$$
 S=n-K,\qquad T=(2+o(1))K,\qquad C=(2+o(1))K,
 \qquad P=O(nm^2),\qquad U,L=O(n^\theta m^5).
$$

Here $S$ counts the larger of the two persistent states. All six bounds
hold together. The declared rational upper bound on the server-work index is
$\alpha=792481250360578091/10^{18}$. Section 8 proves $\theta<\alpha$.
Correctness and one-server privacy are perfect for every integer $n\ge2$.

The reference in this repository uses the Henzinger–Ragavan
[finite-difference protocol](https://eprint.iacr.org/2025/2008) with a
declared index of $41/50$. We instead build on the punctured affine flats of
yukonautominer, historical submission 1c58ad0e, as described in sections 4–5
of the repository report *Two-Server PIR from Punctured Affine Flats*
(`depir-cheaper-yukon-summary.pdf`). We credit that construction for the
code, punctures, Walsh identity and exponent $\theta$. We derive everything
needed here, including the online bit work.

Our contribution relative to that account is the storage and communication
tradeoff at this exponent. The report's basic version stores three bits per
padded position across the two servers. We fit the two encodings into fewer
than $2n$ bits even for arbitrary lengths. A single database-dependent mask
lets every full word fit in an odd residue ring of the same bit width. We
decompose the words into power-of-two tables, reuse one private query pair
across them, and assign disjoint end segments to just one server each. Sending
these segments unconditionally saves $K$ bits on each server with asymptotically
minimum communication for the saving in the fixed-length deterministic-setup
model of Section 7. We claim no priority for individual ingredients or
improvement over the historical probe exponent itself.

## 1. Layout and setup

All logarithms are binary unless written $\ln$. The database is a bit string
of public length $n$, with requested position $i\in\{1,\ldots,n\}$. Put
$b=m+1$. Compute $K$ as the least positive integer with $64K^2\ge m3^m$.
The factor $1/8$ keeps the end segments short at moderate sizes. Define $h,g$
by Euclidean division

$$ n-2K-b=bh+g,\qquad 0\le g<b. $$

**Small sizes.** If $h<1$, split the database after $\lfloor n/2\rfloor$
bits, storing one part on each server. Send the queries
$(r,r)$ for a uniform $m$-bit $r$. Each server returns its entire part, and
the client indexes the concatenation. This is correct and private, with
$n$ probes, $2m+n$ communication bits and at most $O(nm^4+m^6)$ bit operations
per party including parameter computation. Only finitely many $n$ use this
case, since $K=\Theta(n^\theta\sqrt m)=o(n)$ and $b=O(\log n)$.

**Main case.** For $h\ge1$, split the database in order into a prefix $P_1$
of $K+b$ bits, a middle of $h$ consecutive $b$-bit words, and a suffix $P_2$
of $K+g$ bits. Word integers use unsigned big-endian encoding. In increasing
order of position, partition the middle into one block of $N=2^a$ words for
each set bit $a$ of $h$, in decreasing order of $a$. There is no padding.
Within such a block, addresses are $0,\ldots,N-1$, identified with
$\mathbb F_2^a$ with coordinate 0 the least significant bit. We use $\oplus$
for bitwise XOR, $\land$ for bitwise AND and $\langle u,x\rangle$ for
the dot product modulo 2. At $a=0$ the single address is the empty vector.

Set $p=2^b-1$ and use the ring $R=\mathbb Z/p\mathbb Z$. All residues have
canonical representatives in $[0,p-1]$, encoded in $b$ bits. Find the least
$b$-bit integer $s$ for which **no** middle word $w$ has $w\oplus s=p$.
Each word forbids just $w\oplus p$, so $s\le h$ exists since $h<2^b$.
For every block let $F(x)=w_x\oplus s$, viewed as a canonical residue.
This map loses no information, even for an input word of all ones.
Define the unnormalized Walsh transform in $R$ by

$$ W(u)=\sum_{x\in\mathbb F_2^a}(-1)^{\langle u,x\rangle} F(x). $$

The two immutable states in order are

| Server | Persistent string |
|---|---|
| 1 | $P_1$, then all $F$ tables in block order |
| 2 | $P_2$, then $s$, then all $W$ tables in block order |

Each table is in increasing address order. Setup computes both states
deterministically, then discards the original input and all scratch space.
Public $n$ is an input to every party. Lengths, offsets and parameters are
recomputed from it, with no persistent directory or auxiliary state.
In particular $s$ is charged and transmitted. It is not a private client hint.

## 2. A public code per block size

For a block of $N=2^a$ words let $d$ be the greatest integer $0\le d\le a$
satisfying $4^d3^a\le4^a$. Thus $d=\lfloor(1-\theta)a\rfloor$. We construct
a binary linear map $c:\mathbb F_2^d\to\mathbb F_2^a$ by its rows.
A candidate row $t$ gives output bit $\langle t,v\rangle$ at message $v$.
Given the first $j$ rows (coordinates $0$ through $j-1$), let $w_j(v)$
count their ones at $v$. Choose the next row minimizing the integer

$$
 \sum_{v\ne0} 2^{j+1-w_j(v)-\langle t,v\rangle}
$$

over all $2^d$ rows, breaking ties by least unsigned value. Continue until
there are $a$ rows. An empty sum is zero.

Write $|x|$ for Hamming weight. For each nonzero $v$, a uniform possible row
would give a fair bit by pairing rows differing on a set bit of $v$.
Hence the average over candidate rows of the next potential
$\sum_{v\ne0}2^{-w_{j+1}(v)}$ is $3/4$ times its current value. The
integer rule minimizes this same potential after multiplication by $2^{j+1}$.
Starting at $2^d-1$ gives

$$
 \sum_{v\ne0}2^{-|c(v)|}\le (2^d-1)(3/4)^a .
$$

For each $v\ne0$, list the offsets
$B_v=\{e\in\mathbb F_2^a:e\land c(v)=0\}$.
Concatenate these lists in increasing unsigned order of $v$, keeping
repetitions. Within a list, scatter consecutive integers from 0 through
$2^{a-|c(v)|}-1$ into the zero coordinates of $c(v)$, least significant
bit first in increasing coordinate order. Denote the length by $A_a$,
and put $H_a=2^{a-d}$. The potential estimate gives

$$
 A_a=\sum_{v\ne0}2^{a-|c(v)|}\le(2^d-1)(3/2)^a\le N^\theta,
 \qquad N^\theta\le H_a<2N^\theta . \tag{1}
$$

Indeed $2^d\le2^{(1-\theta)a}$ and $\log_2 3=2\theta$. For $d=0$ there
are no offsets and $H_a=N$. No probabilistic search or stored code is used.

## 3. Query and replies

The client determines the requested segment using $n,i$. For a middle bit
it finds the block, its zero-based local word address $x$, and the bit within
that word. Let $X$ be this address zero-extended to $m$ bits, or $0^m$ for
an end segment. Draw exactly $m$ fresh independent fair bits $r$. Send $r$
to server 1 and $y=r\oplus X$ to server 2. Retain the requested location
and $y$ for this request. All messages have lengths fixed by $n$.

Each server answers for **every** block. Write $r_a,y_a$ for the low $a$
bits of $r,y$, respectively. Server 1 starts its reply with $P_1$.
Server 2 starts with $P_2$ followed by $s$. They append the following strings
in block order, without headers.

* Server 1 returns the $A_a$ words $F(r_a\oplus e)$ in the list order of
  Section 2, making a fresh read at every occurrence.
* Server 2 forms the binary linear map
  $D_y(v)=y_a\land c(v)$ and its image $L_y$. If its rank is less than $d$,
  it sends $H_a$ zero words for the block, without table probes. Otherwise
  it returns $W(u)$ for the $H_a$ elements of
  $L_y^\perp=\{u:\langle u,z\rangle=0\text{ for all }z\in L_y\}$.

For the latter enumeration, use the $d$ vectors $D_y(2^j)$ on the standard
basis ($0\le j<d$, identifying $2^j$ with its bit vector) as rows of a system with unknown $u$. Reduce over $\mathbb F_2$ by
scanning columns from coordinate 0 upward, taking the first remaining row
with a one as pivot, swapping it into place and clearing the pivot column
in every other row. Assign consecutive binary integers to the free variables
in increasing coordinate order, least significant bit first, solving for
the pivot variables. Each assignment gives exactly one solution, so there
are $2^{a-d}$ in the full-rank case. Both sides use this same order.

There is one query and one reply per server. There are no server coins,
online state changes or inter-server messages.

## 4. Reconstruction and correctness

Read any requested end bit directly from its transmitted segment. For a
middle bit, parse the two replies for the active block and recompute its
code and the rank test. Here $r_a\oplus y_a=x$. For each $v\ne0$, put

$$ e_v=y_a\oplus D_y(v). $$

At positions where $c(v)$ is one, $e_v$ is zero. Consequently $e_v\in B_v$
and the raw reply in that list contains

$$ F(r_a\oplus e_v)=F(x\oplus D_y(v)). \tag{2} $$

The client can locate the occurrence by gathering the bits of $e_v$ on
the zero coordinates of $c(v)$ and adding the lengths of preceding lists.

If the rank is below $d$, find the first nonzero $v$ with $D_y(v)=0$ by
enumeration. Such a kernel element exists, and (2) gives $F(x)$ directly.

Otherwise compute in $R$

$$ Z=H_a^{-1}\sum_{u\in L_y^\perp}(-1)^{\langle u,x\rangle}W(u). $$

The inverse exists since $p$ is odd. Concretely $2^{-1}=2^{b-1}$ in
$R$, so $H_a^{-1}=(2^{b-1})^{a-d}$. Substituting the transform, the
coefficient before normalization of $F(t)$ is

$$ \sum_{u\in L_y^\perp}(-1)^{\langle u,x\oplus t\rangle}. $$

It is $H_a$ if $x\oplus t\in L_y$. Otherwise a linear functional vanishing
on $L_y$ and taking value one on $x\oplus t$ exists by extending a basis
of $L_y$ first by $x\oplus t$ and then to a full basis. Its values on the
standard basis give a dot-product vector in $L_y^\perp$. Translating the
summation by that vector pairs opposite signs. Thus the coefficient is zero.
Full rank makes $v\mapsto D_y(v)$ bijective onto $L_y$, so

$$ Z=\sum_{v\in\mathbb F_2^d}F(x\oplus D_y(v)). $$

Subtract the entries (2) for every nonzero $v$ to recover $F(x)$, also
when $d=0$ with an empty subtraction. Take its canonical $b$-bit representative,
XOR with $s$, and output the desired bit. This proves correctness for every
database, position and random tape, including composite $p$. Discard all client
state after reconstruction.

## 5. Privacy of the complete view

Fix $n$, the database and either server. Its entire setup history and state
are deterministic and independent of the requested position. Its one received
string is uniform on $\mathbb F_2^m$, since XOR by any fixed $X$ is a
bijection. In particular all the possibly correlated low-bit projections
used across blocks have the same **joint** law for every position.
All local computations, rank decisions, addresses, read values, transient
writes and reply bits are deterministic functions of the setup, public $n$
and that single string. Their full joint distribution with the string
is therefore identical for any two positions. The small-size rule has the
same property. This is information-theoretic privacy against one honest
non-colluding server. The protocol is static and single-round, with a
stateless client and no trusted setup or computational assumption.

## 6. Uniformity and joint bit costs

Use a uniform bit-addressed RAM. Only one-bit Boolean operations and
individual bit transfers have unit cost. Arrays have explicit binary base
addresses, and indexing includes computing the offset and forming the
address. All arrays below have polynomial length in $n$. Counters, indices,
integer scores, residues and addresses use $O(m)$ bits. In particular a row
score is at most $2^{d+a}$, and $m3^m$ has $O(m)$ bits.

For clarity, a loop over the bits of a word may spend $O(m)$ per bit
advancing or forming binary addresses, for $O(m^2)$ including all reads,
writes and carry operations on that word. This uses ordinary bitwise address
registers, with a binary increment or addition implemented by a scan with
carry. For contiguous ranges form the start address once and increment.
With scratch indexing included, schoolbook multiplication, binary long
division and reduction of $O(m)$-bit integers can use $O(m^3)$ operations
each, by $O(m)$ rounds of shifts, comparisons and additions. A dot product,
bitwise operations on two words or a modular addition/subtraction (one
conditional correction) cost $O(m^2)$. No multiplication or table lookup
on long words is a unit operation. We use conservative bounds below.

**Public parameters.** From $n$ find $m$ by binary length and a power-of-two
test. Repeated multiplication gives powers of 3, shifts give powers of 2,
and binary search with squaring gives $K$. Division gives $h,g$. The set
bits of $h$ yield at most $m+1$ blocks. A scan of these sizes with running
offsets locates the requested bit without scanning the middle. Testing the
$O(m)$ possible dimensions for each block uses only integers of $O(m)$ bits.
These steps, including all segment and table boundaries, fit in $O(m^6)$
per party. Reply offsets can be accumulated as the lists are generated.
Loop controls, scratch addressing and input processing are included.

**Storage and preprocessing.** The state lengths are exactly

$$ |D'_1|=K+b+bh=n-K-g,\qquad |D'_2|=K+g+b+bh=n-K. $$

The total is $2(n-K)-g$. To find $s$, mark the forbidden integers at most
$h$ in a transient zeroed bit array of length $h+1$, then scan for its first
zero. Read the middle again to form both copies of the masked words.
Transform the second copy in place within each block. For coordinates
$j=0,\ldots,a-1$, pair addresses differing just at bit $j$, the bit-zero
member first. Replace each pair $(u,v)$ by $(u+v,u-v)$ in $R$.
Each pass sums out the corresponding input bit with factor $1$ or $(-1)$
according to the output and input bits. Multiplying these factors across
passes gives exactly the defining Walsh sign.

There are at most $hm/2$ butterflies. The base bit address of a word is
obtained by adding $b$ times its index to the block base. During a pass
one can run two pointers a distance $b2^j$ apart, advancing both by $b$
inside each group of $2^j$ pairs and skipping $b2^j$ more at the group
boundary. All these strides are shifts of $b$. Thus no general multiplication
is needed per butterfly. Each costs $O(m^2)$ including all addresses,
modular operations and data transfers. Sequential scans, mask selection,
copying or discarding bits, and both output writes fit within
$O(nm+hm^2)$ besides parameter computation. Setup therefore uses
$O(m^6+nm+hm^3)=O(nm^2)$ bit operations in total since $hb\le n$.
Scratch including the input and outputs can be $O(n+\mathrm{poly}(m))$
bits. Codes and query-specific data are generated online.

**Probes and communication.** Let $J$ be the set of block exponents and put
$Q=\sum_{a\in J}(A_a+H_a)$. By (1), since there is at most one block per
exponent, summing a geometric series yields

$$
 Q\le 3\sum_{a=0}^{\lfloor\log_2 h\rfloor} 2^{\theta a}
 \le \frac{3h^\theta}{1-2^{-\theta}} .
$$

Read each transmitted end bit and mask bit once and keep any working copy
in transient memory. All table reads were enumerated in Section 3, with
$b$ probes per word and repetitions charged. A deficient block uses no
Walsh probes. Hence on every branch

$$
 2K+2b+g\le T_{\rm branch}\le 2K+2b+g+bQ,
 \qquad C=2m+2K+2b+g+bQ . \tag{2a}
$$

There are no persistent writes during retrieval. In particular
$bQ=O(n^\theta m^{1-\theta})=o(K)$ because $\theta>1/2$, and
$m=o(K)$. Both the worst-case probe count and communication are
$(2+o(1))K$.

**Online servers.** Each code can be rebuilt even by testing every candidate
row against every message at each step. Maintain the partial weights in a
transient array. Per candidate-message pair, a dot product, weight lookup,
power-of-two formation, accumulation and counters fit in $O(m^3)$ bit
operations including indexing. Updating all weights after a row fits the
same loop bound. This costs $O(2^{2d}m^4)$ per block. The entries $c(v)$
can also be computed as needed by at most $a$ dot products per message,
within this bound. Rank and pivot computations use $O(m^3)$ elementary
matrix operations, with at most $O(m^2)$ bit work each for indexing and
data movement, by using row pointers and stored row bases.

Enumerating the raw reply visits only the indicated offsets. Loop over
messages and then the consecutive free-coordinate counters of Section 2.
Scattering a counter, XOR, forming a table address (including multiplication
by $b$), reading and appending a word take at most $O(m^4)$ operations per
occurrence. For the other reply, each free assignment requires at most $a$
dot products for the pivots, a word address computation, and a copied word.
This also fits $O(m^4)$ per emitted word, including writing zero words
when required. Neither enumeration scans the whole address space to
filter it. End segments, the mask, query handling, buffering, sending and
discarding scratch are charged as well. Total online server work is at most

$$
 O\left(m^6+(K+b)m+Qm^4+
    \sum_{a\in J}2^{2d(a)}m^4\right), \tag{3}
$$

where $d(a)$ is the dimension for that block. Here $2^{2d(a)}\le
2^{2(1-\theta)a}\le 2^{\theta a}$ since $\theta>2/3$ (as $3^3>2^4$).
As for $Q$, the sum of these powers is $O(h^\theta)$.
Equation (3) is $O(n^\theta m^5)$, including the cost of all probes.

**Client.** Query generation beyond the public computations needs $m$
random bits and word operations. The client can buffer the complete replies,
rebuild the codes and count preceding lists by iterating over their
messages. Its rank test, kernel search and generation of perpendicular
vectors obey the same costs as on the servers. Per nonzero message it
computes $c(v)$, gathers the free bits, maintains list lengths, and uses
one addressed word and a modular subtraction if needed. Per Walsh word
it computes a sign and a modular addition or subtraction. All fit
$O(m^4)$ per message or returned word. The normalizer can be applied by
at most $a$ modular multiplications with $2^{b-1}$. These steps, reading
both end segments, final unmasking, extraction of one bit and disposal of
the buffers are covered by (3). Thus $L=O(n^\theta m^5)$ too.

Each online party may use $O(C+\sum_{a\in J}2^{d(a)}m^2+\mathrm{poly}(m))$
transient bits, including the messages, partial weights, bases and loop
variables. This is polynomial in $n$ as assumed for addressing. All work
bounds are worst-case per request, including every random tape. No cost
is amortized over requests.

## 7. A communication comparison

Here is a separate counting argument to interpret the end segments. Consider
any scheme with deterministic setup and answers, fixed state lengths
$s_1,s_2$, fixed reply lengths $t_1,t_2$, finite client coins, perfect
correctness and privacy, and database-independent query generation as here.
Fix a possible first query. By privacy it is possible at every position.
For each position fix a witnessing client tape in advance, independently
of the database. Given the second state and the first reply to that one
fixed query, a decoder can simulate the second server on each witnessing
tape's second query and reconstruct the bit at every position. Each tape
is in the support, so perfect correctness applies. These $s_2+t_1$ bits
must therefore distinguish all $2^n$ databases. Interchanging roles gives

$$
 s_2+t_1\ge n,\qquad s_1+t_2\ge n,\qquad C\ge 2(n-S).
$$

For our $S=n-K$ this forces $C\ge2K$, and (2a) gives $C/(2K)\to1$.
This comparison concerns the stated fixed-length class and storage saving.
It gives no lower bound on the optimal server-work exponent in the challenge.

## 8. Rational certificate and declared envelopes

To see the strict upper rounding without floating point, define
$D(z)=\sum_{j=0}^{39}z^{2j+1}/(2j+1)$. Integrating the geometric series
for $1/(1-t^2)$ from 0 to $z$ gives, for $0<z<1$,

$$ D(z) < \tfrac12\ln\frac{1+z}{1-z}
 \le D(z)+\frac{z^{81}}{81(1-z^2)}. $$

For $u=1/2$ and $w=1/3$ we use the rational bound

$$ 2\alpha D(w)-D(u)-\frac{u^{81}}{81(1-u^2)}>10^{-19}. $$

For a reproducible integer check, let $M=81!\,6^{81}$ and evaluate
$B(q)=\sum_{j=0}^{39}M/((2j+1)q^{2j+1})$ for $q=2,3$.
All divisions in the following check are exact. It also gives a short
way to verify the displayed inequality by clearing denominators.

```text
M = 6^81
for j = 1,...,81: M = M*j
for q in {2,3}:
    B[q] = 0
    for j = 0,...,39:
        B[q] = B[q] + M / ((2*j+1)*q^(2*j+1))
R = 20*792481250360578091*B[3] - 10^19*(B[2] + 4*M/(243*2^81))
M < R < 2*M
```

Here $B[q]=M D(1/q)$ and $R$ is $10^{19}M$ times the difference.
Since $(1+u)/(1-u)=3$ and $(1+w)/(1-w)=2$, the inequalities imply
$\ln 3<2\alpha\ln 2$, as claimed.

The positive fixed gap $\alpha-\theta$ absorbs every fixed polynomial in
$m$. Indeed with $z=\log_2 n$, the exponential series for
$2^{(\alpha-\theta)z}$ dominates any fixed power of $z$ by taking a term of
higher degree. Thus the following are simultaneous Big-O envelopes for
all sufficiently large $n$, written in the order of the machine declarations.

| Resource | Declared envelope | Index |
|---|---|---|
| $T$ total persistent bit probes | $n^\alpha$ | $\alpha$ |
| $S$ maximum persistent bits per server | $n$ | $1$ |
| $C$ total communication bits | $n^\alpha$ | $\alpha$ |
| $P$ setup bit operations for both states | $n(\log_2 n)^2$ | $1$ |
| $U$ total online server bit operations | $n^\alpha$ | $\alpha$ |
| $L$ total client bit operations | $n^\alpha$ | $\alpha$ |

The grammar records the linear upper envelope for storage. The exact
subtraction in Section 6 is an additional guarantee. For any displayed
$n^a(\log_2 n)^c$ with $a>0$, the prescribed index equals $a$ since
$\log_2\log_2 n/\log_2 n\to0$. Storage is within $O(n\log^2 n)$,
setup within $O(n^3\mathrm{polylog}\,n)$, and $\alpha<9/10$ for
communication and both online work bounds. Claim 4 supplies the proposed
server-work index conditional on joint acceptance. No constant-probe
milestone is claimed.
