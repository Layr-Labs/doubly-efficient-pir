# Certified short-prefix spectral spill reads

This procedure applies only to the spectral array of a
kept primary Mersenne component. Its underlying ordinary
radix chain is exactly that of radix.md, in logical binary
order. As there, write $k_b=2(b-s_b)$ and $B=2^{k_b}$.
The full field after quartet $j-1$, with public length
$l_j$, is
\[
 m_j=B(c_j y_{j-1}+a_j)+r_j,\qquad
 0\le a_j<c_j,\quad 0\le r_j<B.
\]
The value $y_{j-1}$ is the incoming spill and $B a_j+r_j$
is the quartet's own remainder. A rotation
$e_j\in\{0,\ldots,2^h-1\}$, where $h=s_b$, replaces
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
packing. Put $K=2^{b-3}$. In the high $l_j-k_b$ bits of a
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
at least $\lfloor c_j/2^h\rfloor\ge 2^b=8K$, since
$c_j\ge P=2^{b+s_b}$ and $h=s_b$. Thus at most one
rotation falls in that arc. This reasoning can count
an interval crossing past the valid carrier values as
bad even if additional information would determine the
quotient. Every branch decodes exactly.

A selected quartet itself still needs at most $4b$
full bits. For the spill, the prefix has at most
\[
 (4b-k_b)-(b-3)=b+2s_b+3
\]
bits. The terminal spill is no longer than $b+s_b$.
A bad prefix needs $b-3$ further bits. These costs
count each probe separately, including repeats with
other requested quartets.

## A small persistent seed per group

Write $q=p-2$, $u=\lfloor59p/100\rfloor$ and
$r_{\rm code}=\lfloor43p/250\rfloor$ as in groups.md.
Partition the quartet ordinals into groups by the
high $q-u$ bits, leaving the local $u$ low bits
$t$. The guard $k=2b-2\le u\le q$ keeps each radix
region within a group. Use the field $F$ of size
$2^h$ and its extension $J$ of degree $\lceil u/h\rceil$.
The extension has binary width $\lambda=h\lceil u/h\rceil$.
Interpret each $u$-bit ordinal $t$ as a distinct element
of $J$ by zero extension in a fixed polynomial basis.
Choose the monic irreducible polynomials for $F$ and $J$
by lexicographic enumeration and the following exact
test. A monic polynomial of degree $w$ over a field of
size $Q'$ is reducible exactly when it has an irreducible
factor of degree at most $\lfloor w/2\rfloor$. Test for
these by computing the gcd with $X^{(Q')^j}-X$ for
$j=1,\ldots,\lfloor w/2\rfloor$ using modular Frobenius
powers. Degree one is immediate. Finite field existence
ensures termination. The two searches take at most
$2^{O(h)}+2^{\lambda}$ candidates with polynomial
bit work per candidate.

A seed consists of $a\in F$ and $b_1,b_2,b_3\in J$.
With the coefficient projection $\pi:J\to F$ onto the
constant coefficient of its polynomial basis, use
\[
 e(t)=a+\pi(b_1t+b_2t^2+b_3t^3)
\]
as the $h$ rotation bits for the field whose local
ordinal is $t$. A uniform seed gives four-wise
independent uniform $F$ values on distinct ordinals.
Indeed a linear dependence of at most four output
evaluations over $F$ would have weights $c_i$ with
$\sum_i c_i=0$ and $\sum_i c_i t_i^j=0$ for
$j=1,2,3$. The latter implications use the nonzero
$F$-linear map $\pi$ and that multiplication by
any nonzero element of $J$ is surjective. The
Vandermonde determinant on distinct $t_i$
rules out a nonzero dependence. Surjectivity
of the seed-to-output map proves the independence.

The group seed occupies exactly $3\lambda+h$ bits.
The role reads the seed of every group once and holds
the seed array in transient work memory. Both the
seed array and the radix fields have exact public
locations. Full addresses can use the fixed stride
method of addresses.md.

Store the chosen defining polynomials in a single
component header, in padded coefficient representation,
suppressing each known leading one. This costs exactly
$h+\lambda$ bits. The role reads the header once, and
the client never needs the header or the seed. Its
contents are independent of the database. Including
this header is part of the persistent size tests.
At a nonterminal query position both its field and
its successor use the same group seed. The role
uses exact polynomial-basis arithmetic and determines
whether to extend the prefix read from its two
quotients. Straight schoolbook field arithmetic and
all addressed work take $O(\ell^6)$ bit operations per
selected quartet. This loose bound also covers
recovering the ordinary remainder and residue digits.

## Guarantee a good seed for every possible reply

Fix the unrotated spectral array of a component
and one group, and write a frequency quartet as
$(g,t)$ split into its high group bits and low
local ordinal. The selected frequency quartets on a
given masked full-rank reply are characterized by
\[
 \sum_{j\text{ low}} t_j z_j c_j=\sigma,
 \quad\text{where}\quad
 \sigma=\sum_{j\text{ high}} g_j y_j c_j.
\]
Here $c_j$ means a generator column, $z$ consists
of the $u$ low quartet-mask bits, and the other
mask bits enter only through $\sigma$. The columns
in the high group bits span a fixed public subspace
of dimension at most $r_{\rm code}$. Thus in each
group it is enough to check $2^{u+r_{\rm code}}$
pairs $(z,\sigma)$, over all low masks and all
syndromes of that declared prefix subspace. Let
$S(z,\sigma)$ be the corresponding local quartet set.
Every nonempty such set has size $L\ge 2^{u-d}$,
by the rank bound on its $u$ binary unknowns.

Under a uniform seed, the bad indicators on the
quartets in $S(z,\sigma)$ are four-wise independent.
The nonconstant indicators depend on distinct
successor indices, and the terminal indicators
are fixed zero. Each has mean at most $2^{-h}$.
For their sum $Z$, expansion of the fourth power
after subtracting the individual means yields
\[
 {\mathbb E}(Z-\mathbb EZ)^4
 \le L+6\binom L2\le 3L^2.
\]
Only one-index and two-pair terms can survive, by
independence and centering, and their absolute
moments are at most one. Markov's inequality
bounds the probability that the bad fraction
exceeds $2^{-h}+1/p$ by $3p^4/L^2$.
The public guard
\[
 3p^4\,2^{u+r_{\rm code}}<2^{2(u-d)}
\]
makes the union bound over all $(z,\sigma)$ less
than one. There is a good seed for this fixed
group and underlying spectral array. Search seeds
in lexicographic order and choose the first certified
one, separately for each group. All candidates
are checked by exact integers before any output
rotation is applied to the unrotated fields.

## Deterministic simultaneous certification

For a given seed compute the bad flag $B(t)$ for
every preceding quartet in a group. For syndrome
$\sigma$ define on the $u$-cube
$H_\sigma(v)=1[\sum_j v_j c_j=\sigma]$.
Let $A_\sigma$ denote its subset Möbius transform, so
$H_\sigma(v)=\sum_{w\subseteq v}A_\sigma(w)$.
Then all counts for this syndrome satisfy
\[
 \sum_t B(t)H_\sigma(t\wedge z)
   =\sum_{w\subseteq z} A_\sigma(w)
                          \sum_{t\supseteq w}B(t).
\]
The right side uses one superset zeta transform of
$B$, pointwise multiplication, and one subset zeta
transform for the syndrome. For the total
$|S(z,\sigma)|$ use the all-ones array in place of
$B$, precomputing its counts or recomputing them.
Each zeta or Möbius transform updates the $u$-cube
along each bit axis in turn. The integer arrays have
at most $O(p)$ bits per entry, since all terms are
sums and products of quantities with at most
$2^{O(u)}$ absolute value. The check for a nonempty
set of size $L$ is $p\,2^h Z\le(p+2^h)L$. The total
certification of one seed takes
$O(2^{u+r_{\rm code}}\ell^8)$ bit operations:
computing the rotations and prefix flags takes
$O(\ell^6)$ per field, and each syndrome uses
$O(u2^u)$ integer operations on $O(\ell)$-bit
integers, plus $O(\ell)$-bit addresses. The
$\ell^8$ also covers loop control, index generation,
constructing $H_\sigma$, and the exact comparisons.
For the selected seed write the rotated fields in
a final streaming pass.

There are at most $2^{3\lambda+h}$ tested seeds per
group and $2^{q-u}$ groups. Consequently, excluding
lower-order original setup and finite-field construction,
this search costs
\[
 O\bigl(2^{q+3\lambda+h+r_{\rm code}}\ell^8\bigr)
\]
per component. The direct field construction is also
within this complexity. Because $\lambda<u+h$ or
equals $u$, the base of the power of two is at most
$2^{(1471/500)p+4h}$. The packing widths give
$h=o(\log\ell)$, so $2^{4h}=O(\ell)$ eventually.
Even summing over $O(\ell)$ components, the bound
is $O(n^{1471/500}(\log_2 n)^{12})$.

The seed guarantee makes the aggregate bad fraction
at most $2^{-h}+1/p$ in every full-rank reply, by
summing its nonempty group counts. Thus the spectral
probe cost apart from the seed headers is at most
$(5b+2s_b+3+b(2^{-h}+1/p))$ per occupied quartet.
The probes for all headers and seeds total
$O(n^{41/100}\ell^2)$ across components by the
public widths. The replies still consist of the
original canonical Walsh digits. The sizes, order,
and arithmetic of client decoding need no seed
information.
