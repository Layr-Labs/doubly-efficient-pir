## 37. Five-dimensional Walsh chunks

Use the padded mod-five records and raw maximum of
Sections 31 and 34. This option gives the designated
prefix of the record code a five-dimensional
annihilator. There are two public choices for a
candidate of dimension $d$ on $p=m-1$ coordinates.
Try the same neighboring dimensions
$\max(0,\lfloor\xi p\rfloor-1)$ through
$\min(p-5,\lfloor\xi p\rfloor+3)$ as permitted below.

* If $p\ge16$ and $d\ge11$, use a prefix of length
  16 whose annihilator is the first-order binary
  Reed–Muller code on four bits. This is the
  five-dimensional span of the truth tables of
  the constant one and the four coordinate
  functions on $\mathbb F_2^4$. Initialize the first
  16 generator columns with its orthogonal complement,
  using a canonical basis in the first 11 message
  coordinates. Choose the remaining columns by the
  original conditional expectation.
* If $d+5\le16$ and $d+5\le p$, also try the ordinary
  greedy code from Section 27. In its first $K=d+5$
  columns choose five canonical basis vectors of the
  annihilator of that prefix. Such a choice exists
  because its rank is at most $d$. Write $P$ for
  their span, even if the prefix annihilator is
  larger.

Discard any candidate whose repeated raw volume is
at least $M$. For either prefix let $K$ be its length,
$P$ its five-dimensional local annihilator, and $Z$
the zero set of $y$ among those coordinates. As in
Section 34, use the first five coordinate units if
there are at least five zeros. Otherwise use all
the zero-coordinate units and $5-|Z|$ independent
canonical vectors of $P$ vanishing on $Z$. They
form a five-dimensional subspace of $L_y^\perp$.
There are at most
$\sum_{j=0}^5\binom{16}{j}=6885$ possible orientations.
For each distinct orientation store its coset layout,
with 32 coefficients per chunk, in ordinary radix-five
order using 75 bits because
$2^{74}<5^{32}<2^{75}$.
The canonical basis, pivot-zero representative,
Gray schedule and exact decoding follow Section 34,
using 32 members rather than eight. All needed
coefficients are recovered exactly once.

The direct probe and reply upper on a trial is
$V=B^{(2)}+75R/32$, and its upload is $2p$.
Its raw state is exactly $n$ bits. With $b$ distinct
orientations the Walsh state is $75bM/32$ bits
and the aggregate is $n+75bM/32$.
The linear state constant can increase for a strict
probe improvement. Setup uses the same $O(nm)$
word-plane transform and layout scans; all local
directions lie on at most 16 fixed low coordinates,
so the addressed cost per written or read chunk
is $O(m)$. Previously charged public generation,
probes, communication and local computational
costs apply directly. The procedure is deterministic
from each uniform query and its role-local state,
preserving perfect correctness and complete views.

## 38. Strict probe guard and all-size bound

Use the lower witness $Q$ and upload $J$ for the exact
preceding option as in Section 35. If the preceding
option is itself an eight-coefficient bulk choice, use
its exact direct count $B^{(2)}+19R/8$ whenever
there is an in-range record outside its raw union.
Such a record as target with raw mask zero realizes
the raw maximum along with the nonempty Walsh reply.
If none exists, use the lower $B^{(2)}$ at mask zero.
As in Section 35 this last comparison can be needed
only at finitely many sizes. With $Q$ so defined,
the gap from the preceding direct upper is at most
$N^\theta/[1000(\sqrt3-1)]+O(1)$ at all sufficiently
large sizes.

Choose a trial only when $V<Q$ and $2p+V\le Q+J$.
Minimize $V$, then storage, then dimension, then the
prefix choice in the listed order. If none qualifies
keep the preceding implementation. The comparison
preserves worst-case probes and communication, and
the proofs of the six structured envelopes remain
valid for both branches.

The length-16 annihilator contains 30 words of
weight eight and one of weight 16 in addition to
zero: every nonconstant affine binary function is
balanced, and constant one is all ones. By the
moment identity in Section 36, the raw volume is
at most $\kappa 2^d (3/2)^p$ for
$\kappa=1+30\cdot3^{-8}+3^{-16}$.
The ordinary greedy alternative has the original
bound with $\kappa=1$. In either case both the
candidate raw costs and the rank-comparison work
fit $O(N^\theta m)$ online, and a nonempty Walsh
response has $R=\Theta(N^\theta)$ residues,
giving the same $O(Tm)$ online work. For the length-16 prefix, the dimensions
$d_0'=\lfloor\xi p\rfloor$ and $d_0'+1$ eventually
pass all tests.

With $w=75/32$, these two dimensions give a
target-independent direct upper
$\sqrt{3\kappa w}\,N^\theta$ by the same crossing
of two convex functions as in Section 36.
Their crossing is at $z=\sqrt{4\kappa/w}\in[1,2]$,
and the shared endpoint expression $2\kappa+w$
is below the crossing value $3\sqrt{\kappa w}$.
If this candidate fails, the preceding
direct upper is at most that bound plus the
lower-witness gap and at most four extra upload
bits. Those four bits cover the only branch that
can have a shorter upload, the plain record
option with a larger record width at a power size.
Consequently for all sufficiently large $n$ the
new probe bound is below $2.660 N^\theta$, since
$\sqrt{3\kappa w}<2.658$ and
$1/[1000(\sqrt3-1)]<0.0014$.

At $n=2^{20}$ the ordinary greedy option with
$p=19,d=5,K=10$ has 18820 distinct raw offsets
and 16384 Walsh residues. It needs exactly
$2\cdot18820+75\cdot16384/32=76040$ probes.
In the preceding eight-coefficient option, $K=14$
is unavailable at this width and the $K=7$ trial
dimensions 4, 5 and 6 have exact counts 92736,
76552 and 111020 by the same enumeration. Its
minimum is therefore 76552, and Section 36 shows
that the minimizing trial passes its guard. The new trial meets both guards with
the same upload, giving a strict improvement at
this finite size as well.
