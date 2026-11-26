## 27. A probe-guarded odd-radix record option

Retain Sections 1–26 at every size that is not a power
of two. For $n=2^m$, the plan in Section 24 is unsplit.
The following optional replacement uses records of
$B\in\{2,4,8\}$ consecutive database bits, testing each
$B$ for which $M=n/B\ge2$. Set $p=\log_2 M$ and
$q=2^B+1$. Encode the $B$ bits of a record as their
ordinary unsigned binary value $D_x\in[0,2^B-1]$,
considered in the ring $\mathbb{Z}/q\mathbb{Z}$.
Use all $M$ records, without padding.

At each $B$, generate the same public linear codes
from Section 1 on $p$ coordinates in dimensions
$\max(0,\lfloor\xi p\rfloor-1)$ through
$\min(p,\lfloor\xi p\rfloor+3)$. Discard any code whose
repeated raw list has length at least $M$. For an
admitted code of dimension $d$, let $E$ be its union
of zero-coordinate subspaces, $A=|E|$ its cardinality,
and $R=2^{p-d}$. Each client first computes the record
index and its private within-record bit offset. The
queries are exactly the two $p$-bit masks of the
record index from Sections 1–3, with fresh uniform
randomness. The within-record offset is retained only
by the client.

Store the original $n$ bits at the raw server.
For each translated distinct raw offset read and
return the raw record as $B$ actual bit probes and
$B$ reply bits. The Walsh server stores the transform
of these records over $\mathbb Z/q\mathbb Z$,
\[
  F(u)=\sum_x (-1)^{u\cdot x}D_x\pmod q ,
\]
using exactly $B+1$ bits per ordinary residue in
$[0,q-1]$. For a masked record index inside the raw
union, its Walsh reply is empty. Otherwise read and
return the $R$ coefficients on the annihilator of
its coordinatewise-multiplied code, in canonical
Gray order. Every residue is read in its entirety,
charging $B+1$ separate probes and reply bits.

Since $q$ is odd, 2 and all powers of 2 are units.
Signed character orthogonality holds in this ring:
the sum of the signs of a nontrivial binary linear
character on a subspace is zero as an integer, while
the trivial sum is a power of two. The affine-flat
reconstruction of Sections 2–3 therefore holds over
this ring. Subtracting the known raw puncture
records from the affine sum recovers $D_x$ exactly
modulo $q$. The canonical residue is its original
integer in $[0,2^B-1]$. The client outputs the bit at
its private offset. When the masked record index
lies in $E$, the client uses the raw record directly.
Each server receives one uniform mask in
$\mathbb F_2^p$, independently of the target bit
index. Its entire local view is determined by this
query and its deterministic setup. The ring works
for $B=8$ or the other two choices without any
primality premise.

The exact worst-case probes of this candidate are
$BA+(B+1)R$, because the raw list has fixed size and
a nonempty Walsh branch exists by properness of
$E$. Its exact worst-case communication is
$2p+BA+(B+1)R$. The Walsh storage is $(B+1)M$
bits, strictly below $2n$ for each tested $B$.
The raw storage remains $n$ bits, so the aggregate
is $n+(B+1)M$.

For comparison compute the binary choice of Section 21
at size $n$ and use its selected dimension. Apply
the same lower-witness rule from that section at
this dimension, including the exact fallback lower
bound, the all-ones-exception lower bound, and the
balanced-zero witnesses when available. These are
lower bounds on the preceding worst-case probes at
this power size, because no raw bits are padded.
Each lower witness is also a lower bound on its
reply length, attained with a point-mass database
where needed. Let $Q$ be the maximum of those
lower bounds. Compare each odd-radix candidate
against $Q$. Use one only if its exact count
$BA+(B+1)R$ is at most $Q$. Among qualifying
candidates choose the smallest such count, then
the largest $B$, then the smallest $d$. If none
qualifies, use the preceding binary construction.
The query length $2p$ is at most $2m$, so this
never increases worst-case communication along
with probes. It strictly decreases Walsh state
whenever used, including compared with binary
fallback, which uses $2n$ Walsh bits. The option
is deterministic from $n$ and does not affect
the private plans at non-power sizes.

## 28. Bit accounting and a finite comparison

The alphabet $q$ is one of three fixed integers.
Implement ring butterflies on temporary tiled bit
planes as in Section 11, with $B+1$ planes in place
of two. Each residue bit of the sum or difference
is a fixed Boolean function of the $2(B+1)$ input
bits. For example a finite disjunction of clauses
for the pairs of valid inputs evaluates each
output bit. Apply this finite circuit wordwise
to the corresponding bit planes. Its size and
number of bit planes are absolute constants. The
same tile addressing and low-lane shift networks,
with all moves charged, yield $O(M\log_2 n)$
bit work for computing and reading out the
transform, after initializing the planes by
grouping the original consecutive bits. The raw
and Walsh arrays are the only persistent states
and initialization needs $O(n\log_2 n)$ bit work.
The ordinary raw address is computed by shifting
the record index by the fixed $\log_2 B$, and
Walsh record stride $B+1$ is computed by a shifted
add. Each addressed record operation costs
$O(\log_2 n)$ since $B$ is constant. Canonical
Gray scans, client character signs and record
subtraction therefore use the same charged
$O(n^\theta\log_2 n)$ online work.

There are a constant number of trial codes, each
with multiset length $O(M^\theta)$ and with
$R=\Theta(M^\theta)$. Their raw enumeration and
radix deduplication, plus the public binary lower
witness checks, cost $O(n^\theta\log_2 n)$ in
setup and for every online actor. Only states for
the chosen option are built. Because the chosen
$B$ is constant and $R=\Theta(M^\theta)$, the
record option also keeps the worst-case total
probes of order $n^\theta$, so all online work is
$O(T(n)\log_2 n)$. The same six structured bounds
continue to hold.

For example at $m=20$ the preceding binary rule has
exactly 93046 worst-case probes in fallback.
The $B=2$ option with $p=19$ and $d=5$ has
$A=18820$ offsets and $R=16384$ residues. Its
exact cost is $2\cdot18820+3\cdot16384=86792$,
and the full comparison attains this minimum
over the stated candidates. Its Walsh storage
drops from $2n$ to $3n/2$. These integers follow
by enumerating the code's zero-coordinate
subspaces and counting distinct positions as
in Section 22. This strict instance and the
option's general guard do not rely on any
distribution of database values or query masks.

Grouping bits into arithmetic records is also used by
Henzinger and Ragavan's
[Doubly-Efficient Private Information Retrieval from Modular Forms, Section 9.2](https://arxiv.org/abs/2611.11859).
Here the ring works directly with a fixed radix just
above the input-record range. The punctured-flat
reconstruction needs only signed character sums and
inverses of powers of two, so no prime search or
general change-of-base representation is used.
The additional claim here is the explicit public
comparison against the binary punctured-flat protocol,
with all actual record reads charged as bit probes.
