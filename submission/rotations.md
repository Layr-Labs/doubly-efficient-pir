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

Put $q=p-2$, $A=2^h$ and
$m_h=\lceil\log_2(16pb^2)\rceil$. Use the region hash of region-hash.md
to assign each quartet its rotation group. A group
need not be physically contiguous. The successor of
a nonterminal endpoint belongs to its own region,
so the group rotation controls that bad prefix.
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
By region-hash.md each $m_{g,y}\le G_0=4H/2^{m_h}$.
Every position has at most one bad rotation by
the preceding spacing argument, hence
$\sum_g\mathbb E B_{g,y}\le |S_y|/A$.

## A positive factor bound for all masks

Write $C_h=2^{m_h}$ for the number of group labels
and put $\lambda=2bp/H$. For a trial rotation let
$x_{g,y}=\lambda X_{g,y}$. The endpoint bound gives
\[
 |x_{g,y}|\le \lambda m_{g,y}\le\lambda G_0\le1/(2b)
\]
since $H/G_0=C_h/4\ge4pb^2$. Use the positive
factor
\[
 F_{g,y}(e)=1+x_{g,y}+x_{g,y}^2 \ \ge\ \exp(x_{g,y}).
\]
For $|x|\le1/2$, the sum of absolute values of
the terms of the exponential series of degree at
least two is at most $x^2/(2(1-|x|))\le x^2$,
which proves the inequality. Positivity also
follows from $1+x+x^2\ge3/4$.

For a group still to be fixed, use the average
factor $\overline F_{g,y}$ over all $A$ rotations.
By centering and $1+u\le\exp u$,
$\overline F_{g,y}\le\exp(\lambda^2 m_{g,y}^2)$.
For each mask the product of the initial factors
is at most
\[
 \exp(\lambda^2 G_0H)\le\exp(p),
\]
using $\sum_g m_{g,y}^2\le G_0H$ and the scale
comparison above. The initial sum of products is
therefore at most $2^q\exp(p)$.
If a completely fixed mask has $\sum_g X_{g,y}\ge H/b$,
its factor product is at least $\exp(2p)$.
Directed rounding below bounds the final potential
using records of logarithmic mantissa length.

For the scales of both roles, $H\ge 2^{q-d-1}$.
The spectral scale is $2^{q-d}$. For the raw scale, with
$z'=2^{d-\xi p}$ as in proof.md,
\[
 \frac{\mu}{2^{q-d}}
 =\frac{16}{9}(z')^2(1-2^{-d})\ge 1/4,
\]
because $(z')^2\ge9/32$ and $d\ge1$. This is the
comparison used in region-hash.md.

## Exact all-mask counts for a group and a trial rotation

Keep the unrotated packed fields in temporary
memory during setup. For a trial rotation $e$ on
one group, compute the bad prefix flag at each nonterminal
quartet ordinal of that group from the corresponding
successor field. Use flag zero on all other positions
and the public radix offsets to address the fields.

On the spectral role use the binary order of
quartet ordinals $a$. Write $c_j$ for the generator
column corresponding to bit $j$ of $a$, and define
the indicator $V(v)=1[\sum_j v_j c_j=0]$ on the $q$-cube.
The selected quartets are characterized by
$V(a\wedge y)=1$. Let $P$ be the subset Möbius
transform of $V$, i.e. $V(v)=\sum_{w\subseteq v}P(w)$.
If $B(a)$ is the trial flag vector, then
\[
 B_{g,y}(e)=\sum_a B(a)V(a\wedge y)
           =\sum_{w\subseteq y}P(w)\sum_{a\supseteq w}B(a).
\]
Compute the inner sums by a superset zeta transform
and the outer sums by a subset zeta after the
pointwise product. Both transforms consist of
successive additions along each bit axis.
To identify the full-rank masks once in setup, run
this formula with $B(a)=1$ for every $a$ in the cube.
The resulting cardinality of the masked annihilator
is $2^{q-d}$ exactly at full rank. Counts for masks
of larger cardinality are unused.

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

Both procedures use $O(\ell)$-bit counters, transform
entries and addresses. Each transform requires
$O(q2^q)$ addressed additions or subtractions.
Even charging $O(\ell)$-bit addresses for individual
bit operations costs $O(\ell^2)$ per addition.
Each pointwise product, including the full addresses,
costs $O(\ell^3)$ by schoolbook multiplication.
The raw calculation uses $k=O(b)$ families of
these sweeps and products. The construction of
the flag vector, including clearing the arrays,
can read the ordinary packed field for each ordinal,
take its short division to test the prefix, and
look up the hash of its public region. Its per-ordinal
cost is at most $O(\ell^3)$ under the same accounting.
The entire trial cost for either role is
$O(b2^q\ell^3)$, including precomputing and
reading the appropriate public count transforms.

## Deterministic factor replacement with bounded precision

Let $\epsilon=2^{-w}$ with $w$ the least nonnegative
integer satisfying $2^w\ge64C_h(q+2)$. Keep positive
dyadic numbers with $w+1$ significant mantissa bits
and an integer binary exponent. Rounding a positive
exact result up at this precision produces a number
in $[a,(1+\epsilon)a]$ for a result $a$. To implement
this, first determine the binary magnitude of a
positive rational by bit lengths and a shifted
comparison. Scale to the mantissa interval and use
the ceiling of the integer quotient as the mantissa.
An overflow into the next interval is normalized
exactly. Represent zero separately. Rounded values
are compared exactly by exponent and mantissa.

For a fixed group and mask let
\[
 U(e)=A B_{g,y}(e)-\sum_{e'}B_{g,y}(e'),\qquad
 D=AH,\qquad s(e)=2bpU(e).
\]
The factor for rotation $e$ is exactly
$(D^2+D s(e)+s(e)^2)/D^2$. The random factor is the
uniform average of these exact rationals. Both fixed
and random factors can use a common divisor $AD^2$
and $O(\ell)$-bit numerators, all positive.
Use the exact factors for the updates before rounding,
including the exact mean in each quotient.

For each mask initialize $R_y$ to one and multiply
by each random factor, rounding up after each
multiplication. Store $R_y$ as an upper bound on
that mask's current exact product. The initial sum of
stored values is at most $(1+\epsilon)^{C_h}2^q\exp(p)$.
When replacing one random group factor, form for
each candidate $e$ and relevant mask the value
\[
 R_{y,e}=\operatorname{roundup}
   \bigl(R_y F_{g,y}(e)/\overline F_{g,y}\bigr).
\]
The division and multiplication use one final rounding
of the full rational expression. For each $e$, sum
these values by a balanced binary addition tree
over the $q$-bit mask cube, using zero leaves on
excluded masks and rounding up at each addition.
Depth $q$ inflates the sum of the stored candidates
by at most $(1+\epsilon)^q$. Choose the least rotation
with minimum rounded sum, and retain the corresponding
$R_{y,e}$ as the new $R_y$. The updated values still
upper bound the true products.

For each mask the uniform mean of the unrounded
ratios $R_y F_{g,y}(e)/\overline F_{g,y}$ is exactly
$R_y$, independent of previous rounding. Thus the
minimum rounded sum is at most $(1+\epsilon)^{q+1}$
times the previous sum of stored values. After all
groups, including the initialization error, the sum is
at most
\[
 (1+\epsilon)^{C_h(q+2)}2^q\exp(p)
 \le 2^{p-2}\exp(p+1/64)<\exp(2p),
\]
where $2<\exp(1)$. The exact products are bounded
by this same sum, so no mask has centered total
at least $H/b$. This proves the simultaneous bound
$\sum_g B_{g,y}\le |S_y|/A+H/b$ on both roles.

All arithmetic here is uniform and uses exact
integer comparisons. The real exponentials are
only in the proof of the slack. To bound the sizes,
the exact positive factors satisfy
$\exp(-\lambda m_{g,y})\le F_{g,y}(e)
\le\exp(2\lambda m_{g,y})$, and the averages obey
the same bounds. Even a partly initialized product
therefore lies between $\exp(-2bp)$ and $\exp(4bp)$.
Every individual stored value is inflated by at most
$(1+\epsilon)^{2C_h}$ from its current exact product,
by induction on its own multiplications and replacements.
Partial tree sums can be at most another $2^q$
times this upper bound and a factor $(1+\epsilon)^q$.
Hence represented exponent values are $O(bp+q)$
in absolute magnitude and have $O(\log\ell)$-bit
encodings. The mantissas also have $O(\log\ell)$ bits.

An update uses a ratio of two $O(\ell)$-bit
integers times one dyadic. The mantissa quotient
calculation needs only an $O(\ell)$-bit numerator
and denominator, since its scaling uses their bit
length difference and the mantissa length, independent
of the dyadic exponent. One such rounded operation
takes at most $O(\ell^3)$ bit operations by schoolbook
multiplication or division even when charging a
full $O(\ell)$-bit address per elementary bit access.
For adding two stored dyadics one may align them
exactly before rounding. An alignment has width
$O(bp+q)=O(\ell^2)$, so addition and bit-length
scanning with full addresses also cost $O(\ell^3)$.
There are $O(2^q)$ such operations per group and
trial, apart from the evaluation of the exact counts.
The work of forming the exact factors and their
means is $O(\ell^3)$ per mask per trial, counting
the sum over the alphabet in the corresponding
$A$ trials. The trial count arrays may be kept in
temporary memory for the current group. The
initialization and replacement passes can recompute
them with the same overall bound.

There are $C_h=O(pb^2)$ groups and $A=O(b)$
candidate rotations per group. The all-mask
transforms cost
$O(b2^q\ell^3)$ per trial, including the larger of the
two roles' charges. The total factor certification
work is therefore $O(pb^4 2^q\ell^3)$ per component.
The hash lookup during setup uses the transient
tables of region-hash.md, with the same charged
addresses. Write the chosen rotations and rotate
the final fields in a streaming pass. The sum of
$4b2^q=b2^p$ over kept components is at most $n$.
Since $p\le\ell$ and $b^3=O(\ell)$, the sum is
$O(n\ell^5)$. Hash generation and the public code
construction are lower order as in region-hash.md
and setup.md. Including the other setup work yields
the combined bound $O(n(\log_2 n)^5)$.

## Online probes and arithmetic on both roles

Load each role's packed rotation bank and hash once
into transient work memory. Use the transient tables
of region-hash.md and the public fixed stride of the
bank for all subsequent addressed lookups. The combined
banks and matrices occupy $O(\ell^3)$ persistent bits,
charged both to state and once to online probes.
All ordinary field arithmetic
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
in the factor certification, so the added
cost on each mask is at most
$(b+s_b)(|S_y|/A+H/b)$. As $b$ grows,
$s_b\gg\log_2(b+s_b)$ by the iteration bound
$I_4(b+1)=O(\log_2\log_2 b)$. Therefore
$h=\lceil\log_2(b+s_b)\rceil$ eventually and
$(b+s_b)/A\le1$. In particular the good
prefix uses $b+s_b+O(\log b)$ bits and the
average per selected position charge from the
first term in the bad-count bound is at most
one further bit. The $H/b$ term is also lower
order, uniformly over masks. Both reply contents and
their deterministic order are exactly those
of the unrotated Gray-order protocol.
