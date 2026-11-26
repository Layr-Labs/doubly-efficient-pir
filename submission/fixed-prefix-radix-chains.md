# Exact-entropy nested radix arrays on the fixed prefixes

Use this syntax at every eligible fixed-prefix
growing component. Write $m=2^b+1$, and use its
$L,K,P,q,e_b$ from the fixed prefix certificate.
The selected ordered annihilator directions come
from the independent-zero rule in independent-orientations.md.
If its selected zero-coordinate list has length $r$,
use its first $\min(r,h)$ positions as the level $h$
key. That key determines the dimension-$h$ span $V_h$:
take those unit directions, followed if needed by the
same canonical parity basis prefix. Use the levels
$h=6,7,\ldots,L$.

Fix six pivot coordinates by deterministic elimination
at $V_6$. At each successive level add the first independent
coordinate evaluation on $V_h$ to the earlier pivots.
Here independence is tested on $V_h$, whose restriction
to the earlier $h-1$ pivots is already onto. Each
level key determines all its earlier keys and pivots.
Represent every affine coset by its unique representative
zero on those pivots. Use the basis in $V_6$ dual to
its six pivot evaluations in their order. For each
higher level $h$, the unique nonzero direction $v_h$
in $V_h$ vanishing on the earlier pivots has value
one on the added pivot. A coset of $V_h$ at its
pivot-zero representative $x$ has exactly two child
cosets with representatives $x$ and $x+v_h$, in
that order. This uses the same child field order in
any top orientation sharing this level key.

## Field splitting and exact bit count

Let $Q_5=m$. At level 6 let $F_6=m^{64}$.
At level $h>6$ set $F_h=Q_{h-1}^2$.
For $h<L$ use the low width with a
remaining-scale allowance $R_h=L-h+c_b$,
where $(c_1,c_2,c_3,c_5)=(4,5,4,6)$
\[
 k_h=\lfloor\log_2 F_h\rfloor-R_h,\qquad
 Q_h=\left\lceil F_h/2^{k_h}\right\rceil .
\]
At level $L$, use $k_L=\lceil\log_2 F_L\rceil$
and $Q_L=1$. Both binary logarithm floors and
ceilings are bit lengths of the appropriate positive
integers. At level 6 encode its ordered 64 true
residues into one radix-$m$ integer in $[0,F_6)$.
At each later level encode the two child high
quotients into one radix-$Q_{h-1}$ integer in
$[0,F_h)$, first child least significant. For
this level integer $X$, store $X\bmod 2^{k_h}$
in the level array, and pass $\lfloor X/2^{k_h}\rfloor$
up as its high quotient, which is in $[0,Q_h)$.
At the last level store the whole integer and no
further quotient. There are no separate persistent
high-quotient arrays.

The following tapered widths in order from level 6 are
computed by the displayed exact integer recurrence.

| $b$ | $k_6,k_7,\ldots,k_L$ | Weighted sum $\sum_h 2^{L-h}k_h$ |
|---:|---|---:|
| 1 | 79,23,23,22,21,19,18,17,16,15,14,13,12,11,11,10,8,8,11 | 26591259 |
| 2 | 126,24,22,21,21,20,18,18,16,15,15,14,13,12,10,9,8,13 | 19477745 |
| 3 | 181,23,22,21,19,18,17,16,15,14,13,12,11,11,10,8,8,11 | 26591259 |
| 5 | 299,25,24,22,22,20,20,19,18,16,16,14,14,13,11,11,9,15 | 42315445 |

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
64 sign offsets are fixed for the chosen key and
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
             M\sum_{h=6}^L A_h k_h/2^h
\]
bits, since each level key has one fixed-width
field per affine coset. All keys and bases are
public and regenerated. The stated comparison is
over persistent spectral data arrays.

For an independent $j$-subset, $j<L$, the words
of $P$ vanishing on that subset form a rank
$r=L-j$ space. Let $u$ count evaluations outside
the subset's span. Each of those evaluations takes
value one on $2^{r-1}$ words of this space, and the
other evaluations vanish throughout. Thus the mean
weight of its $2^r-1$ nonzero words is
$u2^{r-1}/(2^r-1)$. The arithmetic-geometric mean
inequality applied to $3^{-\mathrm{wt}}$ on these
words and the certified moment bound give
\[
 (2^r-1)3^{-u2^{r-1}/(2^r-1)}\le D(P)<10^{-7}.
\]
Using $3^{14}<10^7$, $3^5<2^8$, and
$2^r-1\ge2^{r-1}$ yields the integer lower bound
\[
 u\ge u_j:=1+\left\lfloor(2-2^{1-r})
                     \left(14+\tfrac58(r-1)\right)\right\rfloor.
\]
Each independent $(j+1)$-set is counted $j+1$
times by extending independent $j$-sets. Therefore
$I_{j+1}\ge u_j I_j/(j+1)$. Define
\[
 R_j=\prod_{v=j}^{L-1}(v+1)/u_v,\qquad
 S_h=\min\left(1,\sum_{j=0}^{h}R_j\right).
\]
The empty product is one. Since $I_L>0$, iteration
gives $A_h/A_L\le S_h$. Thus a rational upper bound
on the ratio of new and earlier spectral data bits
is
\[
       \frac{\sum_{h=6}^L k_h S_h/2^h}{e_b/2^L}.
\]
For the four rows, the integer floors of the
reciprocal of this rational bound are respectively
8203, 7795, 11889, and 15837. They can be checked
with the displayed recurrence by integer cross
multiplication. All exceed 7500. This comparison
uses the same actual key set.

## Strict comparison to the earlier nested schedule

The earlier schedule used the same recurrence
with $R_h=32$ at every intermediate level.
Write its widths as $k_h^0$. Define
\[
 V_h=\sum_{j=6}^h 2^{L-j}(k_j-k_j^0).
\]
The exact recurrences give $V_L=0$. Among
the earlier levels, the minimum $V_h$, for
$6\le h<L$, is 54, 52, 54, and 50
respectively for the four record widths.
The minimum is attained at $L-1$ in each.
These comparisons follow by direct integer
summation over the two width schedules.
Thus the tapered schedule moves a positive
number of counted bits to lower levels.

For the same component and orientation keys
the reduction in stored spectral data bits
from the earlier nested schedule is exactly
\[
 \frac{M}{2^L}
     \sum_{h=6}^{L-1}(A_{h+1}-A_h)V_h .
\]
This follows by summing the width
differences by parts and using $V_L=0$.
The counts $A_h$ are nondecreasing,
and $A_L>A_{L-1}$ since rank is $L$.
The expression is strictly positive.
In particular it is at least
$M I_L V_{L-1}/2^L$. This proof
compares the actual data arrays of
both nested schedules for the chosen code.
The probe and reply counts are the same.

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
