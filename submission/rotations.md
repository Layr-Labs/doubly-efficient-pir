# Certified short-prefix spectral spill reads

This file specifies the spectral procedure of a kept
primary Mersenne component. Raw-rotations.md also uses
its field rotation, affine rank construction and online
color evaluation. The underlying ordinary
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

## Seed layouts and a quadratic family

Write $q=p-2$, $u=\lfloor(26/125)p\rfloor$, and
$D=u-d$. Partition the quartet ordinals by the high
$q-u$ bits, leaving the local $u$ low bits $t$.
The public condition $k=2b-2\le u\le q$ places
each radix region inside one group. Use a field $F$
of size $2^h$ and its extension $J$ of degree
$\lceil u/h\rceil$. The binary width of $J$ is
$\lambda=h\lceil u/h\rceil$ with $u\le\lambda<u+h$.
Choose both monic irreducible defining polynomials
by lexicographic enumeration. For degree $w$ over
a field of size $Q'$, test gcd with $X^{(Q')^j}-X$
for $1\le j\le\lfloor w/2\rfloor$ by modular
Frobenius powers. Every reducible polynomial has an
irreducible factor of degree at most $\lfloor w/2\rfloor$
and the test detects any such factor. Degree one is
immediate. Finite field existence ensures termination,
and the two searches take at most $2^h+2^\lambda$
candidates with polynomial work per candidate.

Choose a public binary linear map $A:\mathbb F_2^u\to J$
by the procedure below. With $\pi:J\to F$ the
projection onto the constant basis coefficient, a
seed $(\alpha,\beta)\in J^2$ gives the $h$-bit color
\[
 e_{\alpha,\beta}(t)=
       \pi\bigl(\alpha A(t)^3+\beta A(t)^5\bigr).
\]
For a noninitial field in a radix region, use the
preceding quartet's local ordinal $t$ as the color
input for that field's rotation. For an initial
field use rotation zero. Thus the color determining
a bad carry prefix is indexed by its preceding
quartet, even when the successor has a different
binary pattern. All such preceding quartets lie in
the same group as their successor. There is one
$2\lambda$-bit seed per group. The component
header has $h+\lambda$ defining polynomial bits,
omitting the two known leading coefficients, plus
$u\lambda$ bits for the images under $A$ of the
$u$ binary coordinate vectors. The packed bit
length of the digit fields is unchanged.

## Uniform rank on the relevant affine directions

For a nonzero pair $(a,b)\in J^2$ the function
$Q_{a,b}(x)={\rm Tr}_{J/\mathbb F_2}(a x^3+b x^5)$
is a binary quadratic form. Put $B_{a,b}$ for its
polar bilinear form. For fixed $x$, the coefficient of
$z$ inside the trace of $B_{a,b}(x,z)$ is
\[
 L(x)=a x^2+b x^4+
      (a x)^{2^{\lambda-1}}+(b x)^{2^{\lambda-2}}.
\]
This follows from trace invariance under squaring.
The trace is a nonzero binary linear functional,
since its polynomial is nonzero of degree below
$2^\lambda$. Multiplication by a nonzero element
is onto, so the trace pairing is nondegenerate.
Thus the radical of $B_{a,b}$ is the kernel
of $L$. Raising $L(x)$ to the fourth power gives
\[
 a^4x^8+b^4x^{16}+a^2x^2+b x .
\]
This is a nonzero polynomial of degree at most
16 because its exponents are distinct. The radical
has at most 16 elements. We require $\lambda\ge5$,
so the rank on $J$ is at least $\lambda-4$.

For a local mask $z\in\mathbb F_2^u$, let
$W_z$ be the kernel of
$t\mapsto\sum_j t_j z_j c_j$, where $c_j$ are
the $u$ lowest quartet generator columns.
Its dimension is at least $D=u-d$. Select a
public $D$-dimensional subspace $W'_z$ of $W_z$
by taking the first $D$ vectors in a deterministic
elimination basis. Define
\[
 R=2\lceil\log_2(2p^2)\rceil,\qquad a_*= \lfloor D/4\rfloor .
\]
We will require every pullback $B_{a,b}(A(t),A(t'))$
to have rank at least $R$ on $W'_z$, for every $z$
and nonzero pair $(a,b)$.

To construct $A$, temporarily sample its images of
the coordinate vectors independently and uniformly
in $J$. On any independent basis of $W'_z$, the
images are then independent uniform vectors.
For a fixed polar form pass to the quotient by its
radical. This is a nondegenerate alternating
space of dimension $T\ge\lambda-4$. The $D$
images of a basis of $W'_z$ remain independent
uniform draws in this quotient, with replacement.

For the span of several current draws, let $s$ be
its dimension, $l$ its restricted polar rank, and
$t_0=s-l$ its radical dimension. A new uniform draw
falls inside the span with probability $2^{s-T}$.
This leaves $(s,l)$ unchanged. Among draws
outside the span, there are $2^{T-t_0}-2^s$ that
annihilate its radical; these extend to dimension
$s+1$ with the same rank. All other draws increase
dimension by one and rank by two. To see the rank
change, first remove pairings with a nondegenerate
complement of the span's radical by subtracting
a vector in that complement. The new vector then
pairs only with the radical. A nonzero pairing
there adds a two-dimensional nondegenerate block;
a zero pairing adds one radical dimension.

Assume $d\ge5$, $a_*\ge1$, and
$R\le\lfloor a_*/2\rfloor$. If the span after $2a_*$
draws is smaller than $a_*$, there were at least
$a_*$ dependent draws. At any step the dependence
probability is at most $2^{D-T}\le2^{4-d}$.
A union bound over step choices makes this event
at most $2^D 2^{-a_*(d-4)}$.
Otherwise, on trajectories that finish with rank
less than $R$, every later span has radical
dimension at least $a_*-R\ge\lfloor a_*/2\rfloor$.
There are at least $2a_*$ later steps, and at most
$R/2$ rank increases. At least $a_*$ of these steps
do not increase rank. On a trajectory still below
$R$ in this range, each specified nonincrease
has conditional probability at most
$2^{-\lfloor a_*/2\rfloor}$. Another union bound
gives at most $2^D2^{-a_*\lfloor a_*/2\rfloor}$.
Require the exact public guard
\[
 2^{u+2\lambda+D}
       \left(2^{-a_*(d-4)}+
             2^{-a_*\lfloor a_*/2\rfloor}\right)<1.
\]
The expected number of failed $(z,a,b)$ conditions
is then below one. Here and below the rank of a
pullback to the domain equals the rank on its
image span, even if $A$ has a kernel.

Choose each image of a coordinate basis vector by
conditional minimization of this expected number,
breaking ties by the least field word. Given fixed
images on a coordinate prefix domain, compute the
intersection of $W'_z$ with that prefix domain by
elimination. Choose a basis of this intersection
and extend it to a basis of $W'_z$. The first
images are fixed. The other images are jointly
independent uniforms, since their rows on the
unfixed coordinates are linearly independent.
Reduce the fixed image span modulo the radical of
the given form, find its dimension and polar rank
by elimination, then compute the exact rank
distribution of the remaining draws by the
three-transition recursion above. This computes
each conditional failure probability in polynomial
bit work. Its denominator is a power of two with
$O(p^2)$ bits. Summing over $2^u$ masks and at most
$2^{2\lambda}$ coefficient pairs and trying
$2^\lambda$ images per step gives
$2^{u+3\lambda}\operatorname{poly}(\ell)$ work
per component. The final number of failures is
an integer below one, hence zero.

The guards hold uniformly for large packed $p$.
Indeed $D$ grows linearly because
$\xi<26/125$ by $2^{198}<3^{125}$, so both negative
exponents in the last guard are quadratic in $p$
while its positive exponent is linear. Since
$b=O(\log\ell)$ and $p\ge\lceil\ell/2\rceil$, $k\le u$
also holds eventually.

## Bounding the bad seeds for one reply

Use any nonempty affine local query set
\[
 S(z,\sigma)=\{t:\sum_j t_j z_j c_j=\sigma\}.
\]
Its direction is $W_z$, and the actual prefix
contributes one syndrome $\sigma\in\mathbb F_2^d$.
All $2^{u+d}$ pairs $(z,\sigma)$ can be checked
independently of the high group bits. For two
different seeds, their difference color is an
$F$-valued quadratic function. Any nontrivial
binary additive character of $F$ composed with $\pi$
is a nonzero binary functional on $J$, hence equals
the trace pairing with some nonzero element of $J$.
The corresponding binary quadratic polar form on
$W_z$ thus has rank at least $R$: it is one of the
conditions above on $W'_z$, and rank cannot decrease
when enlarging a restriction. This works for any
affine translate of $W_z$.

For a binary quadratic on such an affine space of
polar rank $l$, the magnitude of the mean of its
sign character is at most $2^{-l/2}$. To verify
this, square the mean and change variables from
a pair of points to the first point and their
difference. Averaging over the first point cancels
the inner sign unless the difference lies in the
radical. The fraction of radical differences is
$2^{-l}$. Fourier orthogonality of the $h$-bit
color therefore gives a pairwise agreement
fraction of at most $2^{-h}+2^{-R/2}$ on $S$.

Every preceding quartet has at most one color
that makes the prefix bad. Define $w(t)$ as the
one-hot vector on that color minus the uniform
vector, or zero when there is no bad color.
For a seed define $v_{\alpha,\beta}(t)$ as the
one-hot vector on its color minus the same uniform
vector. Regard these vectors as concatenated over
the $L=|S|$ positions in $S$. Their squared norms
are at most $L$. For a seed with more than
$(2^{-h}+1/p)L$ bad prefixes, the inner product
with $w$ exceeds $L/p$. Distinct seed vectors have
inner product at most $\delta L$, where
$\delta=2^{-R/2}\le1/(2p^2)$, by their agreement
bound. If there are $B$ such failing seeds,
Cauchy–Schwarz applied to their sum yields
\[
 B^2 L^2/p^2 < L^2(B+B(B-1)\delta).
\]
Thus there are at most $2p^2$ failing seeds for
each nonempty local set. Among the first
$2p^2 2^{u+d}+1$ lexicographic seeds there is one
passing every local set, by the union bound on
the number of failing seeds. Require as a public
guard at least that many distinct seeds in $J^2$.
This holds eventually since $u-d$ grows linearly.

## Exact certification and charged setup

For each group and candidate seed, compute the bad
flag $B(t)$ for every preceding quartet. For each
syndrome $\sigma$ define
$H_\sigma(v)=1[\sum_j v_j c_j=\sigma]$ and its
subset Möbius transform $M_\sigma$. Then
\[
 \sum_t B(t)H_\sigma(t\wedge z)
  =\sum_{w\subseteq z} M_\sigma(w)
                          \sum_{t\supseteq w}B(t).
\]
This is a superset zeta transform, a product, and
a subset zeta transform for each syndrome. The
unflagged count uses the same calculation with
the all-ones array. Each transform updates the
$u$-cube along its bit axes. All integers have
$O(p)$ bits, and the threshold comparison is
$p\,2^h Z\le(p+2^h)L$ for $Z$ flagged positions.
Computing all flags, constructing and transforming
the indicator arrays, and all addresses, loop
control and comparisons take at most
$O(2^{u+d}\ell^8)$ bit operations per seed, as in
the ordinary addressed implementation of these
transforms. The shift and rotation computations
are polynomial arithmetic on $O(\ell)$-bit words,
with a direct $O(\ell^6)$ addressed bound per
field. Select the least certified seed and
write the rotated fields.

There are $2^{q-u}$ groups. Including the candidate
limit, their certification costs
$O(2^{q+u+2d}\ell^{10})$ per component.
The field and conditional map construction are
lower order: $u+3\lambda\le4u+3h$ and
$4u\le (104/125)p$. Their fixed polynomial work
is absorbed by this exponential gap.
Also $d=\xi p+O(1)$ with $2\xi<52/125$.
Thus $q+u+2d\le(203/125)p+O(1)$.
Summing over at most $O(\ell)$ components gives
$O(n^{203/125}(\log_2 n)^{12})$ setup work.

## Charged online seed evaluation

The spectral server loads the component header
and each group seed once. Their total persistent
length and online probe cost are
$O(n^{99/125}\ell^2)$ across components, since
$q-u\le(99/125)p$. Their full addressed loads
are charged. The client needs neither the seed
nor the map.

Use $p\ge8192$ as another packed-mode guard.
Split the $u$ local ordinal bits into fields of
length at most $\lfloor p/8192\rfloor$, with one
possibly shorter field. Their number is bounded
by an absolute constant. For each group the
server constructs transient tables of its
$F$-valued quadratic color function on inputs
supported in one field, and of the polar
bilinear function on inputs supported in two
distinct fields. Each table entry is computed
directly by the field formula above with
$O(\ell^6)$ charged work. The group has a fixed
number of tables, each at most $2^{p/4096}$
entries. Give each entry and local group stride
a public padded power-of-two layout, so their
full addresses use shifts and adds. The total
table generation work is
$O(n^{99/125+1/4096}\operatorname{poly}(\ell))$,
which is lower order than $O((n/b_0)^\theta\ell)$
since $99/125+1/4096<3169/4000<\theta$.
The latter strict comparison is $2^{3169}<3^{2000}$.

For any queried ordinal the color is the sum
of its single-field evaluations and the
pairwise polar evaluations, by the quadratic
identity. This uses a bounded number of
charged $O(\ell)$-bit addresses and XORs.
Use such evaluations at the preceding ordinal
and at the current ordinal to undo its own
rotation and find the prefix of its successor,
with the declared fixed rule at a region start
and a terminal spill at a region end.
Addressing and the remaining $O(b^2)$ integer
arithmetic cost $O(\ell)$ per selected quartet.
No table is persistent and generating every
table is charged.

The certified seeds bound the aggregate bad
fraction in every reply by $2^{-h}+1/p$.
Each spectral quartet outside the seed loads
therefore costs at most
$5b+2s_b+3+b(2^{-h}+1/p)$ probes averaged within
that fixed reply. The reply digits and order
are unchanged by the state rotations.
