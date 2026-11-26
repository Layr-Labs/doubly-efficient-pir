# Exact-entropy nested radix arrays on the fixed prefixes

Use this syntax at every ordinary fixed-prefix
growing component. The separately guarded compact
power trial specifies its own two-level schedule. Write $m=2^b+1$, and use its
$L,K,P,q,e_b$ from the fixed prefix certificate.
The selected ordered annihilator directions come
from the independent-zero rule in independent-orientations.md.
If its selected zero-coordinate list has length $r$,
use its first $\min(r,h)$ positions as the level $h$
key. That key determines the dimension-$h$ span $V_h$:
take those unit directions, followed if needed by the
same canonical parity basis prefix. Use the levels
$h=h_*,h_*+1,\ldots,L$, with $h_*=3$ for
$b=5$ and $h_*=4$ otherwise.

Fix $h_*$ pivot coordinates by deterministic
elimination at $V_{h_*}$. At each successive level add the first independent
coordinate evaluation on $V_h$ to the earlier pivots.
Here independence is tested on $V_h$, whose restriction
to the earlier $h-1$ pivots is already onto. Each
level key determines all its earlier keys and pivots.
Represent every affine coset by its unique representative
zero on those pivots. Use the basis in $V_{h_*}$ dual to
its $h_*$ pivot evaluations in their order. For each
higher level $h$, the unique nonzero direction $v_h$
in $V_h$ vanishing on the earlier pivots has value
one on the added pivot. A coset of $V_h$ at its
pivot-zero representative $x$ has exactly two child
cosets with representatives $x$ and $x+v_h$, in
that order. This uses the same child field order in
any top orientation sharing this level key.

## Field splitting and exact bit count

Let $F_{h_*}=m^{2^{h_*}}$ at the first
level and $F_h=Q_{h-1}^2$ subsequently.
Use the public widths $k_h$ listed below
and put $Q_h=\lceil F_h/2^{k_h}\rceil$.
At level $L$, $k_L=\lceil\log_2 F_L\rceil$
and $Q_L=1$. At the first level encode the
ordered $2^{h_*}$ true residues into one
radix-$m$ integer in $[0,F_{h_*})$.
At each later level encode the two child high
quotients into one radix-$Q_{h-1}$ integer in
$[0,F_h)$, first child least significant. For
this level integer $X$, store $X\bmod 2^{k_h}$
in the level array, and pass $\lfloor X/2^{k_h}\rfloor$
up as its high quotient, which is in $[0,Q_h)$.
At the last level store the whole integer and no
further quotient. There are no separate persistent
high-quotient arrays.

The following are the complete static schedules.
Every $k_h$ is positive at its listed level.
The exact ceiling recurrence above checks
their alphabets and top widths. The last
column verifies the unchanged weighted sum.

| $b$ | $k_{h_*},\ldots,k_L$ | Weighted sum $\sum_h 2^{L-h}k_h$ |
|---:|---|---:|
| 1 | 1,25,26,21,23,22,21,20,16,20,11,14,14,15,1,9,11,10,8,8,11 | 26591259 |
| 2 | 12,25,32,16,22,21,21,24,11,19,11,15,12,14,11,9,8,10,7,11 | 19477745 |
| 3 | 24,30,28,18,22,19,15,19,18,11,14,14,15,1,9,11,10,8,8,11 | 26591259 |
| 5 | 11,34,26,25,24,22,15,22,16,22,16,19,10,16,15,13,11,11,11,9,15 | 42315445 |

Each equals the exact entropy-width $e_b$ certified
in fixed-prefix-certificate.md. For each queried
top coset, the Walsh role reads the top field and
every descendant field in a fixed parent-first
traversal, earlier child first, and sends all read
bits. The client first splits the top value into the
two child high quotients. At every lower node add
its low field to $2^{k_h}$ times its high quotient,
then recover its children by the same two-digit
radix inverse, or its leaf residues by radix $m$.
This recovers all true residues for the same Walsh
sum. Distinct queried top cosets have disjoint
descendants. The per-top-coset number of fields
is a fixed constant. The top Gray scan maintains
physical and logical representatives. Child updates
XOR the fixed prefix direction in both coordinate
systems. Drop the pivot bits to obtain a quotient
index and multiply it by the fixed stride with a
fixed number of shifts and adds on $O(p)$-bit indices.
The leaf phase is a physical dot product, and its
$2^{h_*}$ sign offsets are fixed for the chosen key and
target. This charges $O(p)$ bit work per field,
including its address and transfer. All codec integers
and operations have constant maximum width, so the
actual total Walsh and client work is still
$O(p2^{p-d})$. The probe and communication counts
per nonempty branch are unchanged for this component
and code.

## Exact storage comparison for the same orientations

Let $I_j$ count independent coordinate evaluation
subsets of size $j$ on $P$, and write
$A_h=\sum_{j=0}^h I_j$. Those are the exact level
key counts in the fixed-prefix layout. Each independent
subset is realized by choosing exactly its coordinates
as prefix zeros. The unit directions in its span are
exactly the selected units, since the parity summand
vanishes there and $D(P)<1/3$ excludes a unit from
$P$. Different keys therefore give different spans.
The previous single-field arrays took $M A_L e_b/2^L$
spectral data bits. The new arrays have exactly
\[
             M\sum_{h=h_*}^L A_h k_h/2^h
\]
bits, since each level key has one fixed-width
field per affine coset. All keys and bases are
public and regenerated. The stated comparison is
over persistent spectral data arrays.

For an independent $j$-subset, $j<L$,
the words of $P$ vanishing on that subset
form a rank $r=L-j$ space. Let $u$ count
evaluations outside the subset's span.
This is exactly the support size of that
rank-$r$ space. In its weight sum each of
these coordinates occurs $2^{r-1}$ times.
Thus if $B_r$ is the sum of the smallest
$2^r-1$ nonzero weights in all of $P$,
\[
                   u\ge\left\lceil B_r/2^{r-1}\right\rceil .
\]
Evaluate $B_r$ by consuming counts in increasing
weight order from the histogram algorithm in
fixed-prefix-certificate.md.

The support minima $d_a$ of rank-$a$ subspaces
for $a=1,2,3$ are in the following table.
The second and third values can be verified
by the finite algorithm described below.

| $(L,K)$ | $d_1,d_2,d_3$ |
|---|---|
| $(24,80)$ | 18,30,38 |
| $(23,78)$ | 18,30,37 |

Within the given rank-$r$ space, each active
coordinate is a nonzero linear functional.
The proportion of its rank-$a$ subspaces on
which this functional vanishes is
$(2^{r-a}-1)/(2^r-1)$. To see this, count pairs
of a rank-$a$ subspace and a nonzero functional
vanishing there. There are $2^{r-a}-1$ choices
per subspace, and each nonzero functional occurs
equally often by invertible coordinate changes.
Averaging subspace support therefore gives
another bound on $u$. Use the integer
\[
 u_j=\max\left(
   \left\lceil B_r/2^{r-1}\right\rceil,\
   \max_{1\le a\le \min(3,r)}
      \left\lceil d_a(2^r-1)/(2^r-2^{r-a})\right\rceil
          \right).
\]
The values in order $j=0,\ldots,L-1$ are below.

| $(L,K)$ | $u_0,\ldots,u_{L-1}$ |
|---|---|
| $(24,80)$ | 80,73,69,66,63,60,58,56,54,52,51,49,48,46,45,44,44,44,43,43,41,38,30,18 |
| $(23,78)$ | 78,71,67,64,61,59,56,54,52,51,49,47,46,45,43,43,42,42,41,40,37,30,18 |

As before, double count extensions to get
$I_{j+1}\ge u_j I_j/(j+1)$ and put
$R_j=\prod_{v=j}^{L-1}(v+1)/u_v$, with
$R_L=1$. Also a size-$L$ subset of
evaluations is dependent only if some
nonzero word vanishes there. A word of
weight $w$ has $\binom{K-w}L$ such subsets.
If $H_w$ is its weight count, the union bound
gives
\[
 I_L\ge N_*=\binom KL-\sum_{w=1}^K H_w\binom{K-w}L .
\]
Take a binomial coefficient as zero if its
upper argument is below its lower one.
The two exact histogram values for $N_*$
are 1920377166082105745 and 283388748131518773
in displayed code order, both positive.
Combine these bounds as
\[
 S_h=\min\left(1,\sum_{j=0}^h R_j,\
                         \frac{\sum_{j=0}^h\binom Kj}{N_*}\right).
\]
In particular $A_h/A_L\le S_h$. Substituting
the listed widths, the reciprocal of the
rational upper bound on the new to single-field
storage ratio has integer floor
\[
 \left\lfloor
  \frac{e_b/2^L}{\sum_{h=h_*}^L k_h S_h/2^h}
 \right\rfloor=53240,\ 39360,\ 59801,\ 72567
\]
in record-width order. Each exceeds 39000.

## Finite check of the support minima

Generate the nonzero words from the fixed
rows by the Gray rule in fixed-prefix-certificate.md.
Sort them first by weight and then by their
unsigned binary integer value. The first word
gives $d_1$. For $d_2$, in each rank-two
space the first and second sorted words $a,b$
are independent, and $a+b$ is ordered after
$b$. Its support is half their three weights'
sum. Loop over $a<b$ in this order. Start
a best weight sum at $2K$. Skip a remaining
$a$ range when $3\,\mathrm{wt}(a)$ reaches
the best sum, and a remaining $b$ range when
$\mathrm{wt}(a)+2\,\mathrm{wt}(b)$ reaches it.
For each pair with $a+b$ after $b$, lower
the best sum by the calculated value if smaller.

For $d_3$, choose $a,b$ in the same way
and let $c$ be the first word outside their
rank-two span in a rank-three candidate.
It comes after $b$, differs from $a+b$,
and precedes all of $a+c,b+c,a+b+c$ in
the sorted order. The rank-three support is
one fourth of the seven weights' sum.
Start the best sum at $4K$. In the nested
loops prune remaining $a$ or $b$ values if
$7\,\mathrm{wt}(a)$ or $\mathrm{wt}(a)+6\,\mathrm{wt}(b)$,
respectively, reaches the current best sum.
For fixed $a,b$ prune remaining $c$ values
when the sum of the three plane weights plus
$4\,\mathrm{wt}(c)$ reaches it. These tests
bound the weights of all unvisited candidates
using the sorted representative choices.
For each surviving triple meeting the order
conditions, lower the best sum by the seven
weights' sum if smaller. This enumerates
a basis of each candidate that could improve
the current minimum. Divide the resulting
minimum sums by two or four as appropriate.
All calculations use constant inputs and
integer operations, independent of database size.

## Strict comparison to the earlier nested schedule

For the same component and keys, let $k_h^0$
denote the earlier tapered widths. The earlier
codec uses the same pivots and nested radix
syntax starting at level 6. Its first range is
$F_6^0=m^{64}$. At every earlier intermediate
level $6\le h<L$, its exact split and next
range are
\[
 \begin{split}
 k_h^0&=\lfloor\log_2 F_h^0\rfloor-(L-h+c_b),\\
 Q_h^0&=\left\lceil F_h^0/2^{k_h^0}\right\rceil,\qquad
 F_{h+1}^0=(Q_h^0)^2 .
 \end{split}
\]
At $L$ its width is $k_L^0=\lceil\log_2 F_L^0\rceil$.
The floor is the bit length of $F_h^0$ minus one.
The ceiling is the bit length of $F_L^0-1$.
Use $(c_1,c_2,c_3,c_5)=(4,5,4,6)$.
The complete earlier width vectors from level
6, with zero widths below level 6, are

| $b$ | Earlier $k_6^0,\ldots,k_L^0$ |
|---:|---|
| 1 | 79,23,23,22,21,19,18,17,16,15,14,13,12,11,11,10,8,8,11 |
| 2 | 126,24,22,21,21,20,18,18,16,15,15,14,13,12,10,9,8,13 |
| 3 | 181,23,22,21,19,18,17,16,15,14,13,12,11,11,10,8,8,11 |
| 5 | 299,25,24,22,22,20,20,19,18,16,16,14,14,13,11,11,9,15 |

Define
\[
 V_h=\sum_{j=h_*}^h 2^{L-j}(k_j-k_j^0).
\]
Exact summation gives $V_L=0$ and $V_h\ge0$
at every lower level. In particular $V_4$
is 1048576, 6291456, 12582912, and 29360128
for the four record widths. The state reduction
from the earlier nested schedule is exactly
\[
 \frac{M}{2^L}
     \sum_{h=h_*}^{L-1}(A_{h+1}-A_h)V_h.
\]
This follows by summation by parts with $V_L=0$.
All terms are nonnegative, and the term at
$h=4$ is positive since $V_4>0$ and rank $L$
ensures $I_5=A_5-A_4>0$. This is a strict
comparison of the actual persistent arrays
for the same code, with the same exact probe
and communication counts.

## Charged construction

The logical Walsh transform is computed once as
in scalable-packed.md. For each level and key,
scan aligned groups of full prefix cubes and
generate its stored low fields. Within one cube,
generate each level integer from its underlying
true residues by the bottom-up recurrence. Since
$K$ is fixed, this uses a fixed number of bit
operations per constituent residue and at most
$O(\log p)$ work per charged local transfer,
as in the former fixed-field scans. Output data
are streamed into packed global writes, including
the final partial write. All orientation and level
counts are constants, so $O(M\log p)$ covers
all such scans and codec arithmetic. The packed
Walsh transform's $O(Mp/\log p)$ bound and
the $O(n)$ grouped parity setup are unchanged.
Raw state, raw reply ranks, target reconstruction,
and shared-mask query laws follow the fixed prefix
construction.
