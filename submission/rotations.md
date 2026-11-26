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

## Deterministic choice by a centered even moment

Use $r=p$. For each $g,y$ let $X'_{g,y}$ be an
independent copy of $X_{g,y}$. For real $\lambda$,
centering and convexity of the exponential give
\[
 \mathbb E e^{\lambda X_{g,y}}
 \le\mathbb E e^{\lambda(X_{g,y}-X'_{g,y})}
 =\mathbb E\cosh(\lambda(X_{g,y}-X'_{g,y}))
 \le \exp(\lambda^2 m_{g,y}^2/2).
\]
The middle equality uses symmetry. The difference is at
most $m_{g,y}$ in absolute value because the original
counts lie in $[0,m_{g,y}]$. The last inequality follows
by expanding the series and using $(2j)!\ge2^j j!$.
Independence and $\sum_g m_{g,y}^2\le G_0H$ imply
\[
 \Pr\bigl(|\textstyle\sum_g X_{g,y}|\ge t\bigr)
 \le 2\exp(-t^2/(2G_0H))\qquad(t>0).
\]
Indeed applying the exponential Markov inequality for
both signs at $\lambda=t/(G_0H)$ gives this bound.
Integrate it against $2r t^{2r-1}$ for $t>0$ to get
$\mathbb E(\sum_g X_{g,y})^{2r}\le 2\,r!(2G_0H)^r$;
substitution $w=t^2/(2G_0H)$ and $r-1$ integrations
by parts evaluate the upper integral. These analytic
inequalities only certify the initial bound. All
algorithmic comparisons use the exact integers below.

The initial sum of the moments over all relevant masks
is at most $2^{q+1}p!(2G_0H)^p$. As $q=p-2$,
$p!\le p^p$, and $H/G_0=2^{m_h-2}\ge4pb^2$, it is
at most $\tfrac12(H/b)^{2p}$. For each role independently,
fix the group's rotation indices one at a time in
increasing label order by minimizing the conditional
expected sum of these even moments, with least-rotation
tie break. Initial means stay fixed throughout. At
the end every nonnegative moment is below $(H/b)^{2p}$,
and hence
\[
 \sum_g B_{g,y}\le |S_y|/A+H/b .
\]
For both roles $H\ge2^{q-d-1}$. The spectral scale
is $2^{q-d}$. For the raw scale, with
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

There are $2^{m_h}=O(pb^2)$ groups and
$A=2^h\le2(b+s_b)=O(b)$ rotations.
Both initialization and selection, including the
counts and moment-factor operations, cost
$O(pb^3 2^q\ell^{10})$ per component. During setup,
use the four transient tables of region-hash.md
to evaluate the region hash in four addressed lookups.
This is included in the per-trial charge.
After certification write the chosen rotations
and rotate the final fields in a streaming pass.
The sum of $4b2^q=b2^p$ over kept components is at
most $n$. Since $p\le\ell$ and $b^2=O(\ell)$,
the sum is $O(n\ell^{12})$. Including hash
generation, the original palette and transform work,
the combined setup of both roles is $O(n(\log_2 n)^{12})$.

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
in the conditional moment proof, so the added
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
