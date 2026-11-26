# Certified short-prefix spill reads on both roles

This file applies to both packed states of a primary
Mersenne component. The raw state uses Gray order
and the spectral state uses binary order as in radix.md.
The underlying ordinary radix chain is the same on
both roles. As there, write $k_b=2(b-s_b)$ and $B=2^{k_b}$.
The full field after quartet $j-1$, with public length
$l_j$, is
\[
 m_j=B(c_j y_{j-1}+a_j)+r_j,\qquad
 0\le a_j<c_j,\quad 0\le r_j<B.
\]
The value $y_{j-1}$ is the incoming spill and $B a_j+r_j$
is the quartet's own remainder. A rotation
$e_j\in\{0,\ldots,2^h-1\}$, where
$h=\min(s_b,\lceil\log_2(b+s_b)\rceil)$, replaces
$a_j$ by
\[
 a'_j=(a_j+\lfloor e_j c_j/2^h\rfloor)\bmod c_j
\]
and stores $m'_j=B(c_j y_{j-1}+a'_j)+r_j$.
The field still fits in exactly $l_j$ bits and has the
same spill quotient. If the full field is read, the
role recovers the old remainder by division and
undoing the known rotation. The packed field lengths,
chain recurrence, and terminal spill are unchanged.

## Detecting a short read

Assume $b\ge4$, which holds for the guarded original
packing. Put $K=2^{b+s_b-h-3}$. In the high $l_j-k_b$ bits of a
successor field, leave the lowest $\log_2 K$ bits unread
initially. This gives the interval of $K$ possible
values for $\lfloor m'_j/B\rfloor$. If its endpoints
have equal integer quotient on division by $c_j$,
that quotient is the incoming spill. Otherwise read
the remaining $\log_2 K$ bits. Declare the latter
occasion a bad carry prefix for the preceding quartet.
The last quartet of each region uses its terminal spill
and is always good.

For any fixed unrotated field, at most one of the
$2^h$ rotations makes its prefix bad. A bad interval
crosses a bucket boundary, so $a'_j$ lies in a cyclic
arc of at most $2K$ integers straddling zero modulo
$c_j$. The rotation residues are cyclically spaced by
at least $\lfloor c_j/2^h\rfloor\ge 2^{b+s_b-h}=8K$,
since $c_j\ge P=2^{b+s_b}$. Thus at most one
rotation falls in that arc. This reasoning can count
an interval crossing past the valid carrier values as
bad even if additional information would determine the
quotient. Every branch decodes exactly.

A selected quartet itself still needs at most $4b$
full bits. For the spill, the prefix has at most
\[
 (4b-k_b)-(b+s_b-h-3)=b+s_b+h+3
\]
bits. The terminal spill is no longer than $b+s_b$.
A bad prefix needs at most $b+s_b$ further bits. These costs
count each probe separately, including repeats with
other requested quartets.

## Group rotations and all-query bounds

Put $q=p-2$, $L=\lceil\log_2 p\rceil$,
$u=q-d-6L-2$, $G=2^u$, and $A=2^h$.
A rotation group is a block of $G$ consecutive
physical quartet ordinals, specified by their
high $q-u$ bits. Require $k=2b-2\le u\le q$,
so each radix region lies wholly inside a group.
Every field of a group uses the same rotation
index from $\{0,\ldots,A-1\}$. There are exactly
$2^{q-u}$ entries in the rotation bank on
each role, each of width $h$ bits. The rotations
do not alter the state length of any radix field.
The terminal spill does not rotate.

For each role denote a fixed relevant local mask
in the quartet cube by $y$. There are at most
$2^q$ possibilities, since the two low digit bits
do not affect occupancy of any quartet. On the
spectral role use the masks where $L_y$ has rank
$d$ and let $S_y$ be its selected quartet ordinals.
On the raw role use all masks, and let $S_y$ be
the nonterminal endpoints of maximal occupied
runs in the physical Gray order of the raw reply.
The other endpoints use a terminal spill. These
sets depend on the public code and masks alone.
Set the public integer upper bound $H$ on $|S_y|$
to $2^{q-d}$ on the spectral role. On the raw
role take the least power of two at least $2\mu$,
where $\mu=(2^d-1)(3/2)^q$. The Gray-run bound
of groups.md implies $|S_y|\le2\mu$. Write
$H_{\rm raw}$ for the raw scale. In both cases
$H=\Theta(M^\theta)$ for a primary component of
$M=2^p$ digits.

For a group $g$, write $m_{g,y}=|S_y\cap g|$.
Let $B_{g,y}(e)$ count those positions whose bad
prefix occurs when the group's rotation is $e$.
A nonterminal endpoint's successor remains inside
its radix region, so the same group index applies.
Temporarily choose the rotations independently and
uniformly over the $A$ options. Put $X_{g,y}=
B_{g,y}-\mathbb E B_{g,y}$ for the centered group
count. Its absolute value is at most $m_{g,y}$.
Every position has at most one bad rotation by
the preceding spacing argument, hence
$\sum_g\mathbb E B_{g,y}\le |S_y|/A$.

## Deterministic choice by a centered even moment

Use $r=\lceil p/L\rceil$ in this file and put
$C_r=(2r)^{2r}$. Require $G\le H$ and the
public guard
\[
 2^q C_r p^{2r}G^r < H^r
\]
for both roles. To see the initial moment bound,
expand $\mathbb E(\sum_g X_{g,y})^{2r}$ as a sum
over group choices in the $2r$ ordered positions.
A term vanishes if some group occurs once, by
independence and centering. Partition the positions
by equality of group. There are at most $C_r$
such partitions. For a fixed remaining partition
with $j\le r$ blocks, each of size at least two,
bound all absolute terms using
$m_{g,y}^{l}\le m_{g,y}^2G^{l-2}$ when the group's
multiplicity is $l$. Summing over distinct group
choices is at most the sum over all choices.
Since $\sum_g m_{g,y}^2\le G\sum_g m_{g,y}\le GH$,
this contribution is at most
\[
 G^{2r-2j}(GH)^j=G^{2r-j}H^j\le(GH)^r .
\]
Thus the total expected even moment over all
relevant masks is at most $2^q C_r(GH)^r$.

The guard makes this strictly less than
$(H/p)^{2r}$. For each role independently, fix
the group's rotations one at a time in public
group order by minimizing the conditional expected
sum of these even moments, with least-rotation
tie break. Initial means stay fixed as constants
throughout. When all groups are fixed, each
nonnegative moment term is below the threshold.
Every relevant mask therefore obeys
\[
 \sum_g B_{g,y}\le |S_y|/A+H/p .
\]
For both roles $H\ge2^{q-d-1}$. The
spectral scale is $2^{q-d}$. For the raw scale,
with $z'=2^{d-\xi p}$ as in proof.md,
\[
 \frac{\mu}{2^{q-d}}
 =\frac{16}{9}(z')^2(1-2^{-d})\ge 1/4,
\]
because $(z')^2\ge9/32$ and $d\ge1$.
Thus $H/G\ge2^{6L+1}$ on both roles.
For $p\ge5$, $r\le p$ and $q/r\le L$, so
\[
 \frac{q}{r}+2\log_2(2r)+2\log_2 p
 \le 5L+2 < 6L+1 .
\]
This proves the moment guard whenever the
alignment guard and dimension rule hold.
Alignment $k\le u\le q$ holds eventually
and uniformly, since $u=\theta p-O(\log p)$
and $k=O(\log\ell)$ with $p\ge\lceil\ell/2\rceil$.

## Exact all-mask counts for a group and a trial rotation

Keep the unrotated packed fields in temporary
memory during setup. For a trial rotation $e$ on
one group, compute the resulting bad prefix flag
at each nonterminal quartet ordinal of that group
from the corresponding successor field. Use flag
zero on all other positions. This costs
$O(2^q\operatorname{poly}(\ell))$ bit work by
the short arithmetic of the carrier, and all
input field offsets are public.

On the spectral role use the binary order of
quartet ordinals $a$. Write $c_j$ for the generator
column corresponding to bit $j$ of $a$, and define
$J(v)=1[\sum_j v_j c_j=0]$ on the $q$-cube.
The selected quartets are characterized by
$J(a\wedge y)=1$. Let $P$ be the subset Möbius
transform of $J$, i.e. $J(v)=\sum_{w\subseteq v}P(w)$.
If $B(a)$ is the trial flag vector, then
\[
 B_{g,y}(e)=\sum_a B(a)J(a\wedge y)
           =\sum_{w\subseteq y}P(w)\sum_{a\supseteq w}B(a).
\]
Compute the inner sums by a superset zeta transform
and the outer sums by a subset zeta after the
pointwise product. Both transforms consist of
successive additions along each bit axis.
The public rank condition for every $y$ is
precomputed by elimination on the masked columns.
Counts of the excluded masks are unused.

On the raw role let $\Gamma(j)$ be the logical
quartet ordinal of physical $j$, applying the
Gray permutation on the low $k$ bits and identity
on the other bits. Let $E_H$ be the logical raw
quartet downset from the public code. The
translated reply selects $j$ exactly when
$\Gamma(j)+y\in E_H$. If $j$ is nonterminal and
has $t<k$ trailing low ones, its successor flips
only logical bit $t$. For this $t$ define
\[
 J_t(v)=1[v\in E_H,\ v+e_t\notin E_H],
\]
where $e_t$ is the coordinate unit. Form the flag
array $B_t$ in logical order, setting
$B_t(\Gamma(j))$ to the trial bad prefix flag if
$j$ has that trailing pattern, and zero otherwise.
The contribution for this $t$ to all mask counts
is the XOR convolution of $B_t$ with $J_t$:
\[
 B_{g,y}(e)=\sum_{t=0}^{k-1}\sum_a B_t(a)J_t(a+y).
\]
Use exact Walsh transforms over the integers,
pointwise multiplication, and the inverse
normalization by $2^q$. It gives integer outputs
because this is ordinary convolution. This counts
actual union endpoints directly. The public
vectors $J_t$ and their transforms can be built
by enumerating the raw code erasures, forming
the membership vector on the quartet cube and
then doing the stated tests and sweeps.

Both procedures use $O(\ell)$-bit counters,
transform entries and addresses. Each array
sweep has at most $O(q2^q)$ operations for a
fixed $t$ or syndrome table. The number of raw
sweeps is $O(k)$, with $k=O(\log\ell)$.
Addressed bit operations, including field offset
generation, all transforms and integer arithmetic,
are $O(2^q\ell^8)$ for a group and trial rotation,
a bound that also covers clearing and copying
all temporary arrays. It uses no random
arithmetic or simultaneous probes during a query.

## Efficient exact conditional moment maintenance

For a fixed group and mask form the integer centered
values
\[
 U_{g,y}(e)= A B_{g,y}(e)-\sum_{e'}B_{g,y}(e').
\]
They equal $A X_{g,y}$ when that rotation is
chosen. For each mask maintain a formal polynomial
product modulo $z^{2r+1}$. The factor of a still
random group is
\[
 P_{g,y}(z)=\sum_{j=0}^{2r}
           \mathbb E[U_{g,y}^j]\,z^j/j! .
\]
The factor of a fixed group uses its fixed $U$
without expectation. Independence shows the
degree-$2r$ coefficient of the product is
$\mathbb E[(\sum_g U_{g,y})^{2r}]/(2r)!$.
The common scaling by $A^{2r}$ and $(2r)!$
does not affect minimization.

Initialize the products by computing the all-mask
count arrays for each group and each of its $A$
candidate rotations. For the next group to fix,
recompute these count arrays and divide each
mask's current product by its random factor in
the truncated polynomial ring. Its constant
coefficient is one, so coefficient-by-coefficient
division is exact. For each candidate $e$,
multiply by the fixed polynomial factor for
$U_{g,y}(e)$ and sum the degree-$2r$ coefficient
over masks. Choose the least minimizing $e$,
replace the product accordingly, and continue.
The count arrays may be kept only for the
current group, or evaluated again; both versions
have the same upper bound.

Integer scaled arithmetic suffices. Store the
degree-$j$ coefficient multiplied by $A^j j!$.
Denominators divide that value: a nonconstant
term from a random factor has denominator
dividing $A j!$, and the product of factorials
of component degrees divides the total degree
factorial. Multiplying these scaled vectors uses
ordinary binomial factors. The division uses
the same binomial factors in its recurrence
because the constant coefficient is one.
All scaled numerators have $O(\ell^2)$ bits,
since $j\le2r=O(p)$ and the component sums have
absolute value at most $A2^q$. A division removes
the random group factor and represents exactly
the remaining sum's moments. Thus the sizes
are bounded independently of the number of
groups. Each product or division has
$O(r^2)$ arithmetic operations on these
integers. With schoolbook bit arithmetic,
full addresses and all mask contributions,
the cost per group and trial rotation is
$O(2^q\ell^{10})$, including the all-mask counts.

There are $2^{q-u}$ groups and $2^h$ rotations.
Both initialization and selection, including all
counts and moment-factor operations, cost
$O(2^{2q-u+h}\ell^{10})$ per component. After
certification write the chosen rotations and
rotate the final fields in a streaming pass.
By definition $2^h\le2(b+s_b)=O(\ell)$ and
$2^{6L+2}=O(p^6)$. Now
$2q-u=q+d+6L+2$ and $d=\xi p+O(1)$.
Summing over $O(\ell)$ components, the
combined setup of both roles including the
original palette and transform work is
$O(n^{2-\theta}(\log_2 n)^{20})$.

## Online probes and arithmetic on both roles

Load each role's packed rotation bank once into
transient work memory. Use its public fixed stride
for all subsequent addressed lookups.
The combined banks occupy $O(n^\xi\ell^8)$
persistent bits, charged both to state and once
to online probes. All ordinary field arithmetic
to apply and undo the rotations, or compare the
prefix quotients, is $O(b^2)$ per field and its
full addressing and transfer take $O(\ell)$
bit operations. No quadratic lookup table or
persistent field definition is required.

On the spectral role read the full selected
quartet field, undo its rotation, and determine
the outgoing spill using the prefix rule.
The base cost per quartet is at most
$5b+s_b+h+3$, plus at most $b+s_b$ on a bad prefix.
On the raw role read every full field of each
consecutive run. A full successor within the
run reveals the previous spill quotient even
after rotation. Invert each field's rotation
for its ordinary remainder. The last quartet
requires the short successor prefix or terminal
spill, with at most $b+s_b$ extra bits if the
prefix is bad. The base cost of a run of
$l$ quartets is $4bl+b+s_b+h+3$. Each bad event
is among the actual endpoint positions used
in the conditional moment proof, so the added
cost on each mask is at most
$(b+s_b)(|S_y|/A+H/p)$. As $b$ grows,
$s_b\gg\log_2(b+s_b)$ by the iteration bound
$I_4(b+1)=O(\log_2\log_2 b)$. Therefore
$h=\lceil\log_2(b+s_b)\rceil$ eventually and
$(b+s_b)/A\le1$. In particular the good
prefix uses $b+s_b+O(\log b)$ bits and the
average per selected position charge from the
first term in the bad-count bound is at most
one further bit. The $H/p$ term is also lower
order, uniformly over masks. Both reply contents and
their deterministic order are exactly those
of the unrotated Gray-order protocol.
