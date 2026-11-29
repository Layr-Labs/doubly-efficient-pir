# Exact all-size head selector

Let \(\theta=(\log_2 3)/2\), \(\xi=1-\theta\),
\(\beta=1000/11\) and \(G_k(x)=\lfloor10^k x^{527/665}\rfloor\)
for every nonnegative rational \(x\). Determine these floors by
integer powers. For a remaining length \(l<768\), use the
terminal selector in terminal-codes.md and its public root
storage test when part of a larger input. The terminal charges, even
including its standalone mask bits, are at most
\((37621499/10000000)l^\theta\).
We use \(527/665<\theta\), or equivalently \(2^{1054}<3^{665}\).

Otherwise choose the largest \(M=2^p\) with \(6M\le l\).
Put \(v=\lfloor l/M\rfloor\) and \(y=l/M-v\). Thus \(6\le v\le11\),
\(0\le y<1\), \(p\ge6\). For \(p\ge38\), let \(d_0\) be the largest
integer with \(4^{d_0}3^p\le4^p\), and put \(t=4^{d_0}3^p/4^p\).
Then \(d_0\le \xi p<d_0+1\) and \(1/4<t\le1\).
Use phase-certificates.md. It gives the unique half-open remainder
interval \([a,b)\) at width \(v\), and the unique half-open subinterval
in \(t\) inside it after division of both phase boundaries by \(2^{20}\).
Include the final endpoint 1 in the last phase subinterval.
The exact endpoints cover all phases and remainder sizes.
The suffix \(s_m\), \(s_{m,k}\) or \(x_{m,k}\) marks a padded
final ranked head of width three or six using the shear
and optional gate in
sheared-vacancies.md. The tags \(sc,sc2\) mark the width-three
canonical shear with one vacancy in half or one quarter of the eight-slot blocks at offset ten.
The width-fourteen stripe may use a
gated or ungated prefix with its separate reserve count.

A head entry \(j/w\) means width \(w\) at scale \(M/2^j=2^q\).
Suffixes \(r,c,m,p,k\) select ranked, canonical, individual-label
Mersenne, shared-label Mersenne, and ranked-dictionary Mersenne
heads. The suffix \(v_a\) gives a shared dictionary with the
indicated normal count \(a\). A suffix consisting of \(z\), the decimal reserve bank
count, optionally an underscore and the decimal gate parameter, and a terminal \(k\) selects the striped
ranked-dictionary head of stripe.md. Feed the heads successive input intervals.
Each real head consumes exactly \(w2^q\) bits. In a padded layout only
the last head is padded, its real length is the complete unconsumed
interval, and its virtual capacity is \(w2^q\). If that interval is
empty, omit the last head and charge its table allowance only as
an upper bound. Record digits are
consecutive \(w\)-bit words, little-endian, with any part outside the
real interval set to zero. The ordinary rank, canonical and Mersenne
encodings are defined in proof.md. For a real layout let
\(f=\sum w/2^j-v\). The next suffix has length \((y-f)M\).
Every chart has the displayed geometry with \(0\le f\le a\) for
real layouts and enough capacity \(f\ge b\) for ordinary
padded layouts. The \(z_s\) head instead has eligible capacity
\(7(1-(1+a_g/64)/128)M\), which covers \(6+b\) in its layout. An absent gate parameter means \(a_g=0\).
A padded layout terminates, with all earlier heads real.

A tuple \(r/e\) uses \(d=d_0+e\) and the rank-\(r\) check of
its head width in phase-certificates.md. For a canonical head \(r=0\)
indicates unrestricted initial columns, or the three distinct
coordinate columns specified for these tags. A tuple \(m/e/f'\) uses \(d_0+e\) for the main digit cube and
\(d_0+f'\) for the group label cube. A tuple \(p/e/f'/g/\sigma\) uses
\(d_0+e\) for the main cube,
\(d_0+f'\) for the index cube,
and \(d_0+g\) for the joint dictionary rank cube,
with the corresponding bundle shift \(\sigma\).
The tuple \(k/e/f'/g/\sigma\) sets those same parameters for
the main cube, four-bit index and dictionary in modes
\(k,z_s\). For a head marked \(v_a\), the tuple
\(v/e/f'/g/\sigma\) uses those same dimensions and shift with
the \(b_I\)-bit index for the head's public palette cardinality \(a\).
All of these Mersenne cubes
have unrestricted initial columns. Each phase tuple describes
one joint plan.

An individual growing cube at offset \(J\) and dimension
\(d=d_0+e\) uses raw probe price \(A\), right probe price \(B\),
raw reply price \(A'\), and right reply price \(B'\). Define
\[
 \pi_g(Q)=\frac{\lceil\log_2(Q^g)\rceil}{g},\qquad
 g_R(J,e)=2^{\min(17,31-J-e)},\qquad
 \eta_{J,e}=\frac{2}{3^{19}2^e(2/3)^J}.
\]
Here \(A'\) includes the upper bound for a final short packet,
as derived in packed-replies.md. The factor
\(2^e(2/3)^J\) converts the price to the coefficient of
\(\sqrt t\) in the joint charge. For every mode with a packed
raw option use the smaller of its ordinary price and
the weighted packet price including \(\eta_{J,e}\).
This choice is deterministic from the public tuple. It leaves
the raw probes and the correction counts unchanged.

For ordinary ranked width \(w\) use \(A'=A=wZ/3^w\),
\(B=w+w/2^r+2^{-w}\), and \(B'=\pi_{g_R(J,e)}(2^w+1)\).
For a sheared ranked tail multiply the two ordinary raw prices
by \(\omega_{r,m,k}\), or by \(\omega^{(7)}_{r,m,k}\) in
mode \(x_{m,k}\). For width three use the factor in the
width-three section of sheared-vacancies.md. The real capacity
is \(1-\rho\) of the
virtual head capacity. Use \(\rho=(m+k/64)/2^w\) in
\(s_{m,k}\), with \(k=0\) for \(s_m\). Use
\(\rho=(m+k/128)/64\) in \(x_{m,k}\).
Test that smaller capacity
at the upper eligibility endpoint. Its right prices and
padding overhang use the full virtual cube.
For \(sc,sc2\) use \(A=A\prime=3\omega\) with the canonical
factor in sheared-vacancies.md and respectively \(\rho=1/16,1/32\). Use \(B=4\)
and the canonical right reply packing for modulus nine.

For the individual label cube use \(Q=2^{w-1}+1\), \(A=B=w\),
and raw packet size 16384. The shared index cube uses its
declared odd modulus and raw packet size 32768.
Its probe prices are \(A=B=3\) in \(p\), \(A=B=4\) in
\(k,z_s\), and \(A=B=b_I\) in \(v_a\). In each of these cubes
use \(A'=\min(A,\pi_g(Q)+\eta_{J,e})\) for its indicated
raw size \(g\), and use \(B'=\pi_{g_R(J,e)}(Q)\).
The rank cube at \(J=j+w-1+a+\sigma\) uses \(A=B=b\),
\(A'=\min(b,\pi_{8192}(Q)+\eta_{J,e})\) and
\(B'=\pi_{2^h}(Q)\) at its joint rank modulus \(Q\).
Here \(h=\min(10,31-J-g)\) for the tuple's rank offset \(g\),
a positive integer in every selected tuple.

For \(p\ge38\), the bound \(\theta>527/665\) gives
\(\theta p>30\). The right coset dimension is the integer
\(q-d=p-d_0-J-e=\lceil\theta p\rceil-J-e\), so it is at
least \(31-J-e\). The same reasoning with the rank offset
\(g\) applies to its cube. Every displayed packet exponent
is positive and at most the corresponding coset dimension,
so the packet divides the coset cardinality. Rank deficiency gives no right
payload. Raw lists may be shorter than their maximum
packet lengths. The final-short-packet bound also covers
that case.

The tuple check also ensures \(d_0+e\ge\max(1,w-r)\) for
ordinary cubes and positive dimensions for every auxiliary.
For rank or canonical initial weights \(z=Z/3^w\)
(one for unrestricted cubes), and for
\(z=(Z/3^w)\omega_{r,m,k}/(1-\rho)\) on a sheared ranked tail, using the seventh-bit factor in mode \(x_{m,k}\), and
\(z=\omega/(1-\rho)\) for \(sc,sc2\),
the displayed tuples satisfy
\[
 z^2 4^e(4/3)^{2J}(3/4)^{38}<1.
\]
Indeed this is a fixed rational test per cube. It bounds the raw
volume relative to \(2^q\) using \(d_0\le \xi p\); it also
implies \(d<q\).

For each cube using \(d=d_0+e\), let
\(a_J=A\,2^e(2/3)^J\), \(b_J=B\,2^{-J-e}\),
\(a'_J=A'(2/3)^J\,2^e\) and \(b'_J=B'\,2^{-J-e}\). Its two charge bounds divided by
\(M^\theta\) are \((a_Jt+b_J)/\sqrt t\)
and \((a'_Jt+b'_J)/\sqrt t\). The identities follow from
\(2^{d_0-\xi p}=\sqrt t\).
Sum each numerator coefficient over the cubes in the chosen layout.

For a real layout, the potential drop in units \(M^\theta\) is
\((v+y)^\theta-(y-f)^\theta\). It decreases with \(y\), hence
is at least its value at \(b\). As \(v+b\ge1\), \(0\le b-f\le1\),
and \(527/665<\theta\), a lower bound is
\(D=[G_7(v+b)-G_7(b-f)-1]/10^7\).
For a padded layout the drop is at least \(G_7(v+a)/10^7\).
The table includes \(10^7D\).
The displayed price ceilings in units \(10^{-7}\) are the least
integers \(k\) with \(k^2D^2t\ge10^{14}(At+B)^2\) at the two
listed endpoints, where \(A,B\) now denote the respective
sum coefficients. The same test uses \(A',B'\) for replies.
The bounds throughout the interval follow from convexity of
\(Az+B/z\) for \(z=\sqrt t>0\).
The ceilings are at most \(38245000\) and \(37621499\).
These are costs of the same selected tuple.

Every normalized state slack in the growing chart is the allowance
less the excess, summed over both servers. For a real head
measure the excess over its real bits in each state. These head
excesses, summed and divided by \(M\), are
\[
 r:\ (w+1)/2^{j+w},\qquad c:\ 2^{-j},\qquad
 m:\ 2w/2^{j+w-1},\qquad
 p:\ 6/2^{j+w-1}+2b/2^{j+w+6+\sigma},\qquad
 k:\ 8/2^{j+w-1}+2b/2^{j+2w-2+\sigma}.
\]
For \(v_a\) the two auxiliaries together charge
\(2b_I/2^{j+w-1}+2b/2^{j+w-1+a+\sigma}\) over both roles.
For \(m\) the state expression includes \(w\) label bits per
group on each server. The index and dictionary rank fields
in \(p,k,v_a\) are canonical at both roles.
For a padded layout, add \(f-a\) for the right virtual suffix,
and use \((v+a)/\beta\) as the allowance.
For \(z_s\) use the combinadic debit at \(j=1,w=14\) and subtract the
right deletion rebate \(7s/2^{23}\) from the padded debit.
Its primary right size is still at least the real bit capacity,
since only a fraction at most \(1/128\) of the virtual fields
is deleted. The left omits all public zero bits.
For a real layout the allowance is \((v+f)/\beta\). At the displayed
size endpoint this verifies the local sum; it implies the same
bound at every actual length since the real charge is fixed and the
padded overhang decreases as the real allowance increases.
A terminal suffix meets the three exact rate floors at its
own real length. Sum the certified bounds over disjoint intervals.
For separate role charges, the ordinary head debit is entirely on
the right. For \(m\), place \(w\) bits per label group on each server.
In \(p,k,v_a\), split the metadata equally. Add the whole
virtual overhang to the right and credit the whole stripe rebate to
the right. The per-role table gives an exact upper excess per real
bit in each phase row. The maximum left rate is
\(3215/1048576\), maximum right rate among growing rows is \(158563/14505984\),
and maximum sum of rates in one growing row is \(79715/7252992\).
The finite rank tier also meets these three rates as checked
state row by state row. Sum over the real lengths and take
integer floors. For the aggregate envelope, charge the growing maximum
\(79715/7252992\) on every nonterminal interval. The finite
tier's aggregate meets the same rate by its right rate and
literal left layout. For a standalone terminal length, add the fixed allowances.
For a larger root, test the funded plan against the three
root budgets and apply the fallback rules in terminal-codes.md
when needed. This gives the three state floors without
additive allowances on larger roots.
The printed slack with each phase additionally checks
the enclosing chart allowance \(1/\beta\).

## Exact raw-set counts at levels 7 through 37

Write $w_j$ for a width-$w$ head at scale $M/2^j$.
All these heads are ordinary and real. Each group
consumes $vM$ bits and leaves $yM$. Apply the exact layout overrides
in finite-certificates.md where they are listed.
Use the punctured-flat raw lists for entries \(b/d/L_0\), with
the same state, masks, and correction framework as the ranked heads.

| Level range | $v=6$ | $v=7$ | $v=8$ | $v=9$ | $v=10$ | $v=11$ |
|:---|:---|:---|:---|:---|:---|:---|
|7–9|12_1|14_1|16_1|18_1|20_1|22_1|
|10–13|8_1,8_2|7_0|8_0|9_0|10_0|7_0,8_1|
|14–19|8_1,8_2|7_0|8_0|9_0|10_0|9_0,8_2|
|20–21|8_1,8_2|7_0|8_0|9_0|10_0|10_0,8_3|
|22–24|12_1|7_0|8_0|9_0|10_0|10_0,8_3|
|25–37|12_1|7_0|8_0|9_0|10_0|11_0|

An entry \(@s\) uses the explicit generator in row
\(s\) of finite-generators.md. That row gives its low height
\(h\le\min(w,p-j)\) and low rank \(h-r\). A numerical entry uses \(h=\min(w,p-j)\) and the listed check rank from
the catalog below, including when \(h<w\).

| Low height $h$ | Check-column choices |
|---:|:---|
|4|$(1,2,2,3)$ or $(1,2,4,7)$|
|5|$(1,2,3,4,5)$ or $(1,2,4,8,15)$|
|6|$(1,1,2,2,3,3)$ or $(1,2,3,4,5,6)$|
|7|$(1,2,3,4,5,6,7)$ or $(1,2,4,7,9,12,15)$|
|8|$(1,1,2,3,4,5,6,7)$ or $(4,5,6,7,12,13,14,15)$|
|9|$(1,1,2,2,3,4,5,6,7)$, $(1,2,5,6,7,9,10,13,14)$ or $(2,3,6,8,9,13,16,27,28)$|
|10|$(1,2,3,4,5,6,7,9,10,11)$ or $(3,4,8,10,13,15,16,17,22,23)$|
|11|$(5,6,7,8,9,10,11,12,13,14,15)$ or $(1,2,9,11,13,14,16,18,20,23,24)$|
|12|$(4,5,6,7,8,9,10,11,12,13,14,15)$, $(1,3,10,12,14,17,19,21,24,26,28,30)$ or $(15,18,24,25,26,27,30,37,40,43,52,56)$|

For the remaining ranked heads take $q=p-j$, the prescribed $h$, and
$\max(1,h-r)\le d\le\min(8,q-1)$. The low check uses
length $h$ and the generator starts with $h$ low columns.
Alter the ordinary moved-slot codec when $h<w$. In each
$2^h$ block move the zero slot to a $w+1$-bit field.
Choose the least label in $[0,2^h-1]$ missing among the
$2^h-1$ other values. It occupies $h$ bits. Remove that
residue from the other slots' alphabet to store $w$-bit
ranks as usual. Each touched low block has at least $2^r$
terms since its selected low rank is at most $h-r$.
Taking the coset of minimum moved-slot occupancy adds
at most $2^{-h}$ bits per term for those slots on average,
so $B=w+h/2^r+2^{-h}$. Total state overhead per block
is $h+1$ bits. This needs no new correction formula.
For a numerical entry, make the first $h$ columns a
generator of the orthogonal kernel of the rank-$r$ check row
space $D$, with zero rows
appended to give $d$ rows. For selection $S$ of low columns
their rank is $a=|S|-\dim(D\cap\mathbb F_2^S)$, since
this intersection is the relation space among the selected
columns. For each selection of $j$ further columns, initially
uniform and independent, their images in the quotient by
the selected low span are independent uniform vectors in
dimension $m=d-a$. They fail to span with probability
$g_m(j)=1-\prod_{i=0}^{m-1}(1-2^{i-j})$ for $j\ge m$,
and probability one for $j<m$. In particular $g_0(j)=0$.
The product counts full row rank by adding the rows in order.

The raw index set consists precisely of selections that fail
to span the full dimension, since these admit a nonzero
functional vanishing on all selected columns. Its initial
expected cardinality is therefore
$$L=\sum_{S\subseteq[h]}\sum_{j=0}^{q-h}
       \binom{q-h}{j}g_{d-a}(j).$$
For an entry with no fixed generator, choose each high column by minimizing the conditional
expected cardinality, breaking ties lexicographically.
To compute that mean, tally the subsets of assigned columns
by their span. Starting with the empty subset, each counted
subset with span $V$ contributes once to $V$ and once to
$\operatorname{span}(V,b)$ on adding column $b$. With $h$
columns still random, the contribution per subset of rank $a$
is $\sum_{j=0}^h\binom hj g_{d-a}(j)$. The previous mean is
the average over choices of the next column, so the resulting
raw set has at most $\lfloor L\rfloor$ members. Require
$\lfloor L\rfloor<2^q$, which also ensures full generator
rank. Public choice and enumeration depend on bounded
$p,d$ and fixed check columns and can be recomputed in
setup, online work and decoding as needed. Their bit work
has a uniform finite bound across this tier.

For a fixed generator, let \(K=2^{q-d}\) and use its exact \(L_0\).
Recursively apply the moved-slot codec to the subarray of zero slots,
using only its still-unprocessed high coordinates. From a prefix of
length \(i\), an added stage of height \(k\in[2,\min(w,q-i)]\)
stores \(k\)-bit labels and \(w\)-bit ranks at nonzero positions in
each \(2^k\)-slot block. The remaining zero slots form the next
subarray. Stop by storing the remaining slots canonically.
The original first stage has height \(h\).

Let \(R(i,j)\) be the rank of the generator columns in \([i,j)\).
Choose a chain by backward minimization per selected frequency:
\[
 m_i=\begin{cases}
 0,&R(i,q)<d,\\
 \min\bigl(2^{-i},\ \min_k[k\,2^{R(i,i+k)-i-k}+m_{i+k}]\bigr),
 &R(i,q)=d.
 \end{cases}
\]
Include the first term as the empty chain and break ties by
lexicographic order of the height tuples.

For a full-rank query, the syndromes of slots with their first
\(i\) bits zero form the image of the masked columns in \([i,q)\).
These images are nested along the chain. Choose the least syndrome
outside the first proper image, using the admissible syndromes
specified below. When all images are full, take the least admissible
syndrome. At each reached added stage, the syndrome image of one block is a
coset of the same rank-\(\rho\) space, where \(\rho\le R(i,i+k)\).
The map from the block index onto the quotient syndrome space of
dimension \(d-\rho\) is surjective. Every chosen syndrome therefore
touches exactly \(2^{q-i-k-d+\rho}\) such blocks. Its label cost is at
most \(kK2^{R(i,i+k)-i-k}\). After the first proper image all added
label and widened charges vanish. If the final image is full, its
widened slots contribute \(K2^{-i}\). The fixed-head bill is
\(w(L_0+K)+K(h2^{-r}+m_h)\), including the primary labels.

The persistent excess starts at \((h+1)2^{q-h}\) bits. Each
added stage replaces \(2^{q-i}\) widened bits with
\((k+1)2^{q-i-k}\) label and widened bits, which fits the former
allowance. Scan the original Walsh array in frequency order,
buffering each stage's next block of zero slots. Write separate
stage arrays of labels and ranks, followed by the remaining
canonical subarray. Visit stages until the selected frequency
has a nonzero local slot. Read and send each visited block
label once and each selected rank in public address order.
A frequency surviving all stages is canonical.

For a nonzero \(a\), put \(W=\operatorname{supp}(aG)\) and
restrict syndromes by \(a\cdot\zeta=1\). This affine hyperplane
spans the syndrome space, so it meets the complement of every
proper image. Each selected \(f\) satisfies \(f\cdot(y\odot aG)=1\),
so frequency fields zero on \(W\) can be omitted. Choose labels
using the original spectrum. Omit a label when its entire block
is omitted.

For stage endpoints \(i,j\), its block varies bits \([i,j)\).
When \(W\cap[i,j)=\varnothing\), exactly
\(2^{q-j-|W\cap[j,q)|}\) of its labels are omitted. Otherwise all
labels are stored. If the final height is \(H\), the coefficient
savings are \(w2^{q-|W|}+2^{q-H-|W\cap[H,q)|}\), including
the widened bits. Choose the least nonzero \(a\) maximizing
total saved bits for the public chain.

Store the fields left after deletion in original order. To address
a field, subtract the number of deleted predecessors. For ranks at
stage \([i,j)\) this is the difference between the frequency counts
zero on \(W\cup[0,i)\) and \(W\cup[0,j)\). For the canonical array
use the count for \(W\cup[0,H)\). For omitted labels, count earlier
block indices zero on their high coordinates in \(W\). To count
integers below a key with fixed zeros, scan its bits from high to
low. At a one bit count the completions with zero there and lower
unconstrained bits arbitrary. End the equal-prefix path if that
one conflicts with the required zeros. All these public computations
and addressed reads have bounded cost since \(q\le37\).
Recover the selected residues and apply Walsh correction.

The conditional-generator entries use \(L_0=\lfloor L\rfloor\)
and the single-stage bill \(wL_0+BK\). Floor the sum of each
group's charges. The finite-generator storage check uses the
actual excess after all stages and omitted fields. The left role stores only its
\(vM\) raw bits.

Concavity gives a drop at least
$(G(v+1)-100001)M^\theta/10^5$. Here are the integer
drop numerators and upward price ceilings in units $10^{-5}$,
bounded uniformly over $10\le p\le37$. For an unsuffixed row, count
$D$ words supported in each $S$, subtract the base-two
logarithm of that count from $|S|$, and evaluate the rational
sum for $L$. For integer group bill $J$ and drop numerator
$D_v$ the ceiling is the least integer $c$ such that
$c^2 D_v^2 3^p\ge 10^{20}J^2$.

| $v$ | $D_v$ | Ceiling |
|---:|---:|---:|
|6|367437|217919|
|7|419614|204278|
|8|470451|204938|
|9|520126|206805|
|10|568780|209631|
|11|616523|207463|

At levels 7 through 9 the ceilings across widths are at most
respectively 200473, 204052 and 209490.

## Direct probe and reply potentials

Use \(c_T=7649/2000\) and \(c_D=37621499/10000000\).
For a chosen phase let \(A,B,A',B'\) be the four sum
coefficients from its cube prices. The direct certificate lists
their exact rational values and the drop numerator \(10^7D\).
For each endpoint \(t\) the two required tests are
\[
 (At+B)^2\le c_T^2D^2t,\qquad
 (A't+B')^2\le c_D^2D^2t .
\]
All symbols here are rational at each comparison. These tests check
the probe and reply costs against the drop for the same chosen tuple.
The proof uses positivity and squares, and convexity of
\(Az+B/z\) and \(A'z+B'/z\) in \(z=\sqrt t\) carries the
bounds between endpoints. The finite arithmetic in
direct-phase-certificate.txt gives the operands and resulting
ceilings for all phases.

For a real group with child length \(l\), the charge is at most
\(c_T(n^\theta-l^\theta)\) for probes and
\(c_D(n^\theta-l^\theta)\) for replies. A padded group has
\(l=0\). Summing down the decreasing suffix lengths telescopes.
The finite tier and terminal selector, including the funded fallback,
pay at most \(c_Tl^\theta\) and \(c_Dl^\theta\) for the final
suffix. These bases are bounded by their explicit finite coefficients
in finite-certificates.md and terminal-codes.md. The total reply
bound counts no uploads. Add the two root masks from proof.md.

## Improved potentials from clipped child intervals

Use the direct coefficients above as preliminary bounds. Set the
final coefficients to \(c_T=382429/100000\) and \(c_D=37619/10000\).
For each resource separately, an exceptional phase has a printed
local ceiling above the final coefficient. All these phases are real.
An ordinary phase meets the final potential drop and can apply the
final bound inductively to its shorter child.

In an exceptional phase, write \(G\) for the upper head charge in
units \(M^\theta\) and \(x=y-f\) for the normalized child length.
For a child coefficient \(C\), bound the root by
\[
 F(x)=\frac{G+C x^\kappa}{(v+f+x)^\kappa}.
\]
Here \(x\le1\), so \(x^\theta\le x^\kappa\); the denominator
length exceeds one. The derivative has the sign of
\(C(v+f)-G x^{1-\kappa}\), nonnegative whenever \(C(v+f)\ge G\).
The replay verifies this last, stronger inequality for the priced
ranges. Use the preliminary coefficient for the prefix through
the displayed cut in \(x\) and for any remaining \(x<6/2^{11}\).

For the probe proof above the cut, intersect the interval above
the cut with \(x\in 2^{-\delta}[w+a',w+b')\) for each child
remainder row \([a',b')\) and \(3\le\delta\le11\). This covers
the child length because every real suffix is shorter than \(M\).
In such an intersection the child has remainder \(y'=2^\delta x-w\).
For each of its phases use the maximum head-charge bound \(H\) over
that phase. If the child layout is real, its coefficient is bounded
by
\[
 \frac{H+C_0(y'-f')^\kappa}{(w+y')^\kappa},
\]
where \(C_0\) is the preliminary bound for its own suffix.
This ratio is increasing by the same derivative test, and the
replay uses the clipped upper endpoint of \(y'\). If the child
layout is padded, take \(H/(w+y')^\kappa\) at the clipped lower
endpoint. Take the largest of these phase bounds and the finite
fallback coefficient. This also covers terminal or finite children
with that hypothetical leading width. In the probe calculation,
the two width-six row-four exceptions first prove the auxiliary
bound \(3.823\) using just the preliminary bounds on descendants.
Another root whose child falls in this row may use the auxiliary
bound as well.

The probe transcript gives 12 exceptions and 24 endpoint tests.
It uses downward square roots and outward rational power brackets
on denominator \(10^{12}\), rounding each upper coefficient upward.
These rounding rules also apply to replies.

For replies, additionally clip a phase interval in \(t\) at the
displayed cuts. Use its own head maximum on each excluded phase
strip and the preliminary global suffix bound at the largest
child length. The prefix in child length uses that same suffix
bound for the full phase. A finite child can use \(13/4\), which
dominates the finite and terminal coefficients. The stated
monotonicity tests price these cases.

In a remaining rectangle, a growing child at offset \(\delta\)
has phase \(t'=t(4/3)^\delta/4^u\), where
\(u=d_0(p)-d_0(p-\delta)\in[0,\delta]\). Intersect each child
phase with the active root phase through this relation. If its
head coefficients are \(A_c,B_c\), then the sum of the two
normalized head prices is bounded by
\[
 \frac{(A+A_c(2/3)^\delta 2^{-u})t
       +(B+B_c2^{u-\delta})}{\sqrt t}.
\]
The factors result from multiplying the child's own head price
by \(3^{-\delta/2}\). Apply convexity at the two endpoints of the
intersected phase, giving a joint upper charge \(J\).

For a padded child, use \(J\) at the smallest possible real length
in the intersection. For a real child let \(z=y'-f'\),
\(d=2^{-\delta}\), \(B_1=v+f+d(w+f')\), and
\(H=C_0 3^{-\delta/2}\) using the preliminary reply coefficient.
The root bound is \((J+Hz^\kappa)/(B_1+dz)^\kappa\).
Its derivative has the sign of \(HB_1-Jdz^{1-\kappa}\).
The replay checks \(HB_1\ge Jd\) using the upward-rounded \(H\)
in the bound and takes the clipped upper endpoint of \(z\).
It verifies full coverage in the child lengths and intersected
phase intervals. Its literal transcript gives 23 exceptional
phases, 23 prefix, 23 phase-strip, 23 finite-child, and 27
growing-child comparisons. Every exceptional root has a full
bound using preliminary coefficients on its remaining suffix.
The ordinary-phase induction proves the final coefficients.
