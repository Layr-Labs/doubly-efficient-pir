# Exact all-size head selector

Let \(\theta=(\log_2 3)/2\), \(\xi=1-\theta\),
\(\beta=1000/11\) and \(G_k(x)=\lfloor10^k x^{527/665}\rfloor\)
for every nonnegative rational \(x\). Determine these floors by
integer powers. For a remaining length \(l<768\), use the
terminal selector in terminal-codes.md and its public root
storage test when part of a larger input. The terminal charges, even
including its standalone mask bits, are at most
\((376193/100000)l^\theta\).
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
Use the punctured-plane raw lists for entries \(b/2/L_0\), with
the same state, masks, and correction framework as the ranked heads.

| Level range | $v=6$ | $v=7$ | $v=8$ | $v=9$ | $v=10$ | $v=11$ |
|:---|:---|:---|:---|:---|:---|:---|
|7–9|12_1|14_1|16_1|18_1|20_1|22_1|
|10–13|8_1,8_2|7_0|8_0|9_0|10_0|7_0,8_1|
|14–19|8_1,8_2|7_0|8_0|9_0|10_0|9_0,8_2|
|20–21|8_1,8_2|7_0|8_0|9_0|10_0|10_0,8_3|
|22–24|12_1|7_0|8_0|9_0|10_0|10_0,8_3|
|25–37|12_1|7_0|8_0|9_0|10_0|11_0|

An entry with a suffix \(@s\) uses the explicit generator in row
\(s\) of finite-generators.md. That row gives its low height
\(h\le\min(w,p-j)\) and low rank \(h-r\). An entry without a
suffix uses \(h=\min(w,p-j)\) and the listed check rank from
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
For an entry without a suffix, make the first $h$ columns a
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

For the explicit generators, use their exact distinct cardinality
\(L_0\) from finite-generators.md. For other entries put
\(L_0=\lfloor L\rfloor\). For a listed fixed generator let \(b\) be the rank of its
columns above the low block and \(K=2^{q-d}\). The number
of touched blocks in any full query is at most \(K/2^r\).
For \(b<d\), the widened zero slots reach at most \(2^b\)
syndromes even before masking. A least-occupancy syndrome
therefore contains zero widened slots. When \(b=d\) use the
ordinary average bound \(K/2^h\). Thus the fixed-code charge
adds \(wK+hK/2^r\) and either zero or \(K/2^h\) to \(wL_0\).
For unsuffixed rows use the original \(wL_0+B K\). The integer
floor of the sum bounds the group's integer probes and replies. The moved-slot price
uses the low generator rank $h-r$. The shared masks,
addresses and reconstruction apply with these generators.
The normalized state excess is
\(\sum_{(j,w)}(h+1)/2^{h+j}\). It is at most \(v/\beta\)
in every reachable row by the finite state table in state-certificates.md.
For a reached nonterminal finite group \(p\ge7\) because
the terminal threshold is tested first. The ratio of moved-slot
extras to \(v\) satisfies the tighter right and aggregate rates
above, and the left has no extra bits in these finite groups.

Concavity gives a drop at least
$(G(v+1)-100001)M^\theta/10^5$. Here are the integer
drop numerators and upward price ceilings in units $10^{-5}$,
maximized over $10\le p\le37$. For an unsuffixed row, count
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

At levels 7 through 9 the maximum ceilings across widths
are respectively 200473, 204052 and 209490.

## Probe and reply bounds by growing width

Set \(\kappa=527/665\) as above. First use the local
endpoint ceilings and telescope the potential drops, with the
proved terminal and finite bounds. This gives the preliminary
uniform probe and reply coefficients \(c_T=7649/2000\) and
\(c_D=37621499/10000000\). These preliminary bounds pay any
later suffix in the two-level comparison.
The argument below applies to either price, with the corresponding
endpoint columns from phase-certificates.md. It uses the same
parameter selector as the joint bounds.

A phase has remainder interval \([a,b)\), phase interval
\([t_0,t_1)\), and geometry \(v+f\). Multiply each printed
endpoint price numerator by its phase's denominator numerator
and divide by \(10^{14}\). Denote the two resulting rational
numbers by \(g_0,g_1\). The local head bill divided by \(M^\theta\)
is bounded by the chord \(g(t)\) with values \(g_0,g_1\)
at the two endpoints in the coordinate \(\sqrt t\).
Indeed the underlying head charge is convex in that coordinate.
On a padded phase there is no child. Bound the coefficient by
\(\max(g_0,g_1)/(v+a)^\kappa\).

On a real phase the child length is \(xM\) with
\(x=y-f\in[a-f,b-f)\). A terminal or finite-tier child
costs at most \((213379/100000)x^\kappa M^\theta\).
For \(x<6/2^{d_*}\), with depth ceiling \(d_*\) as below, use the uniform
\(c_Tx^\kappa M^\theta\) or \(c_Dx^\kappa M^\theta\) for
the chosen resource. These cases use the upper chord
endpoint and the whole pertinent interval of \(x\).
In the remaining growing-child cases choose its actual
leading scale \(M/2^\delta\) and width \(v'\), so
\(3\le\delta\le d_*\).
The child remainder is \(y'=2^\delta x-v'\).
Its phase equals \(t'=t(4/3)^\delta/4^u\), where
\(u=\lfloor\xi p\rfloor-\lfloor\xi(p-\delta)\rfloor\) lies
between zero and \(\delta\). This follows by dividing
the two exact expressions defining \(t\).

For each child phase, intersect its remainder interval with
the root's using \(y'=2^\delta x-v'\). Intersect its phase
interval with the root's using the corresponding formula for
\(t'\) for each \(u\), keeping intervals of positive length.
Use their closed endpoints for the upper bounds. The
construction's half-open interval convention assigns each
boundary to the interval beginning there. The actual growing
phases are strictly below one because a positive power of
three cannot equal a power of four. The sum of the
root chord and \(3^{-\delta/2}\) times the child chord is affine
in \(\sqrt t\) on that intersection. Its two endpoint
values give an upper head charge \(G\) in units of
\(M^\theta\), using the larger value.

If the child phase is padded, divide \(G\) by the least
possible \((v+f+x)^\kappa\) on its intersected length interval.
For a real child phase of geometry \(v'+f'\), its own
suffix length in child units is \(z=y'-f'\in[0,1]\).
Use the original uniform bound \(c z^\kappa\) in those
units for the suffix. The normalized coefficient is thus
bounded by
\[
 \frac{G+H z^\kappa}{(B+d z)^\kappa},\qquad
 d=2^{-\delta},\quad B=v+f+d(v'+f'),\quad H=3^{-\delta/2}c.
\]
All denominators can use \(\kappa\) since their underlying
length in root units exceeds one. All suffix powers can use
\(\kappa\) since \(z\le1\).

For an exact integer replay, round square roots down on
denominator \(10^{11}\) using integer square roots, and use
the next grid point for an upper value. For a rising chord
bound the interpolation fraction \((\sqrt t-\sqrt{t_0})/
(\sqrt{t_1}-\sqrt{t_0})\) upward using the upper numerator
and lower denominator. For a falling chord use the fraction
\((\sqrt{t_1}-\sqrt t)/(\sqrt{t_1}-\sqrt{t_0})\).
At original endpoints take the exact printed value, and
cap each interpolation by the larger printed endpoint.
Round \(3^{-\delta/2}\) upward by the same rule.
For nonzero \(H\), the derivative has the sign of
\(HB-Gd z^{1-\kappa}\). Compare \((HB/(Gd))^{665}\)
with \(z^{138}\). If a crossing lies inside the intersected
range, bisect 24 times and use the upper maximizer bracket
for the numerator and lower bracket for the denominator.
The monotone cases take their maximizing endpoint.
Round powers \(x^\kappa\) down or up on denominator
\(10^9\) using 665th and 527th integer powers, with exact
zero. For zero suffix coefficient use the smallest
denominator in the range. These rules also price the
finite-child and small-child uniform cases, with \(d=1\).

Use depth ceiling \(d_*=11\) unless a reply calculation below specifies otherwise.

For the sharpened universal probe bound use
\(c_* =382429/100000\). At width six there are six phases
whose derived local probe endpoint exceeds this value. They
are the two phases in each of rows 4, 16 and 17.
All six layouts are real. The two-level price with preliminary
child bound \(c_T\) is at most \(382394/100000<c_*\) in
every one of their 1030 evaluated cases. In every other
width-six phase both local probe ceilings are at most
\(38242900/10^7=c_*\), so the head consumes at most
\(c_*\) times its potential drop. Use the sharpened bound
by induction on the smaller suffix. The finite and terminal
bounds start that induction and every width above six is
covered by the stronger two-level bounds below using the
preliminary suffix coefficient. This proves the common
\(c_*n^\theta\) probe bound for all lengths.

The resulting upper coefficients for \(p\ge38\) are below.
Numerators have denominator \(10^5\). The table uses the
already proved global coefficient when it is sharper than
rounding up on this denominator. Counts apply to numeric cells.

| Leading width | Probes | Reply bits | Cases per resource |
|---:|---:|---:|---:|
|6|global|global|1030 special probe cases|
|7|382342|global|2549|
|8|376529|373090|1492|
|9|376393|372919|1492|
|10|376000|372854|1492|
|11|380054|global|1584|

At width six and \(0\le y<163733/524288\), the first
remainder row has two phases. Run their two-level comparison
at depth 11 using the already proved sharpened uniform factor
\(c_*\) to pay smaller suffixes. The 1164 evaluated cases in
width-six-early-cells.txt have maximum numerator 375330 on
denominator 100000. This proves the indicated stronger probe
bound in the entire first remainder interval.

For the sharpened reply bound set \(c'_D=376193/100000\).
The width-eight, width-nine and width-ten rows of the table
already cover their full reply bills below this value.
For other widths, each local endpoint at most \(c'_D\) pays
its potential drop and permits induction on the smaller suffix.
The first width-six remainder row has reply bound \(375330/100000\):
replace its probe endpoint numerators by the termwise smaller
reply numerators, and use the preliminary reply factor \(c_D\),
which is below the suffix probe factor used there. The exact
replay checks this endpoint comparison for all phases. A
child chord preserves the comparison, including the finite
and small-child branches.

All remaining phases with a reply endpoint above \(c'_D\)
are real and are evaluated in reply-cells.txt using \(c_D\) on
smaller suffixes. At widths six, seven and eleven the maxima
of those exceptional cases are \(376193,376096,375442\),
respectively, in units of \(10^{-5}\). Their case counts are
2392, 655 and 1494. Use depth 11 for every reply comparison. These bounds and
the finite and terminal base cases give \(c'_D n^\theta\)
for all reply traffic.

The per-width reply bounds charge no uploads. Add the same
two root masks as in the general communication bound.
