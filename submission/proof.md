# Two-server PIR with duplicate low columns and recursive label recovery

Set $\theta=(\log_2 3)/2$, $\xi=1-\theta$,
$\ell=\lceil\log_2(n+1)\rceil$.
For $x\ge2$ let $I(x)$ count the applications of
$x\mapsto\lceil\log_2 x\rceil$ needed to reach at most
two. Let $j_0=I(\ell)$ and $r_0=\max(3,I(j_0+2))$.
Define $M_0$ as the
largest power of two satisfying $(r_0+1)M_0\le n$.
If none exists put $b_0=r_0+1$ and use the raw-only
branch. Otherwise put $b_0=\lfloor n/M_0\rfloor$.
Let $R=b_0$ and $r=b_0-1$. Define the public
rational allowance
\[
 \sigma(n)=n\min\left(\frac18,\frac{43}{20r2^r},
                   \frac{9\lceil\log_2(r+1)\rceil}{r^2 2^r}\right).
\] This is one uniform stateless two-server
PIR with one round, exact correctness on every randomness
branch and perfect complete-view privacy. At every $n\ge2$,
simultaneously,
\[
 S(n)\le n+\sigma(n),\qquad
 S_{\rm total}(n)\le 2n+\sigma(n).
\]
For all sufficiently large $n$,
\[
 \begin{aligned}
 T(n)&<(627/100)n^\theta b_0^\xi,\quad
       T(n)<(181/25)n^\theta r_0^\xi,\\
 C(n)&<(56/25)n^\theta b_0^\xi,\quad
       C(n)<(259/100)n^\theta r_0^\xi.
 \end{aligned}
\]
Deterministic charged setup is
$O(n\log_2 n/\log_2\log_2 n)$. Both online actors
take $O(n^\theta\ell/b_0^\theta)$ charged bit operations.
The supported envelopes for this combined protocol
are stated in bounds-proof.md.

## Public partition and state choice

Use the raw-only branch if $4R>\ell$ or $M_0$
does not exist. Otherwise with $N$ true bits remaining,
choose the largest power of two $M=2^p$ such that
$RM\le N$. If none exists or $M<32$, leave the remaining
suffix raw at role zero, of length below $32R$.
Otherwise take the next $bM$ bits as a full component,
where $b=\lfloor N/M\rfloor$; the remaining length is
less than $M$. Every $b$ is in $[R,2R)$ and the powers
strictly decrease. The first component uses exactly
the original $M_0$ with width $b_0$: both $b_0M_0\le n$
and $2b_0 M_0\ge 2(r_0+1)M_0>n$ hold. We have
$r_0\le r\le2r_0$, $r\to\infty$ and
$2^r=O((\log\ell)^2)$ by the iterated count.
Indeed $I(I(\ell)+2)\le I(\ell)$, and after two
iterations from $\ell$ the value is
$t=\lceil\log_2\lceil\log_2\ell\rceil\rceil$.
At most $t-2$ further reductions are needed,
so $2^{I(\ell)}=O(\log\ell)$. All ordinary
widths are $O(r)$.

For an ordinary component with $p\ge\lceil\ell/2\rceil$,
try the Mersenne branch if the public input-palette.md
guards and the block-code guard below pass and $p\ge 2b$.
An explicit public guarantee
from the input palette recodes every original $b$-bit
digit to a value in the odd ring of size $Q=2^b-1$.
The deleted input label is encoded in a separate metadata
stream. Store the recoded digits on role zero and their
canonical Walsh coefficients on role one. Pack each of
those arrays by radix.md, at the exact same public length
on both roles. In an ordinary component not selecting
this branch, use the ring of size $2^b+1$, store raw
$b$-bit fields on role zero and canonical $(b+1)$-bit
Walsh fields on role one. Metadata exist only for
Mersenne components.

Concatenate the input-label index and padded row
arrays into one bit string, with deterministic public
component bases. Write $m$ for its exact length.
If $m\ge n/2$, use the public raw-only branch.
If $2\le m<n/2$, run this same protocol as a child
on those $m$ bits. Store only its preprocessed states
alongside the two primary arrays. There is no child
call when $m=0$; if $m=1$, store its single bit on
role zero and return it with empty query words.
The child bound on either role is the public rational
upper bound $m+\sigma(m)$, with its own length and
width parameters. For $m\le1$ use upper bound $m$.
This comparison needs only the public parameters
at the next length, even when that child's eventual
operating mode is raw-only.
Let $A_0,A_1$ be the exact primary array lengths on
the two roles, also counting the suffix at role zero.
Test both per-role upper bounds and their sum against
the two displayed caps above, using exact integers
after clearing denominators. If either test fails,
use the raw-only branch. That branch stores and
returns the raw database at role zero with no role
one state, and both queries are empty. All these tests
are performed before reading any database values.
Their eventual passage is proved below.

## Punctured geometric query on the primary arrays

For a Mersenne component put $\kappa=10/9$
and choose the least nonnegative integer $d$
with $2\kappa4^d3^p\ge4^p$.
Use this mode only if $d\ge1$ and
$\kappa(2^d-1)(3/2)^p<M$ by exact arithmetic.
In a canonical component, set $\kappa=1$ and use
the same public dimension rule.
For each nonzero $v\in\mathbb F_2^d$, denote its
codeword by $c(v)$ and put
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\operatorname{wt}(c(v))}.
\]
Here $\odot$ denotes coordinatewise multiplication.
Choose generator columns by conditional expectation,
breaking ties by the least binary column. For the
Mersenne branch, first select the high $p-2$ columns
to minimize the remaining expectation of the sum
\[
 A_H=\sum_{v\ne0}2^{p-2-\operatorname{wt}(c_H(v))},
\]
where $c_H$ denotes their projection.
Each unrestricted column contributes a factor $3/2$
in expectation, so $A_H\le(2^d-1)(3/2)^{p-2}$.
Complete the low pair by choosing one common column
and putting it in both positions. For each nonzero
message $v$ a uniform common column yields
$(0,0)$ or $(1,1)$ equally often, giving factor
$(4+1)/2=5/2$ in the full repetition sum.
Choose the least column attaining the minimum of
that full sum given the high columns. Thus
\[
 |E|\le A\le(5/2)A_H
     \le\kappa(2^d-1)(3/2)^p<M.
\]
Also the high projection of $E$ is exactly the union
of projected witnesses and has size at most $A_H$:
every high witness extends with both low bits zero,
and any full witness projects to a high witness.
In the canonical branch choose all columns in order
using the full sum $A$, obtaining
$A\le(2^d-1)(3/2)^p$. Every expectation involves
at most $2^d$ candidate columns and $2^d-1$ terms
with $O(p+d)$-bit integers after denominator
clearing. The total work is
$2^{2d}\operatorname{poly}(p)$ bit operations.
The Mersenne branch enforces $A<M$ by its guard.
In the canonical branch $2^{d-\xi p}<\sqrt2$ and
$p\ge5$ imply $A<M$ since $M^\xi\ge(2/\sqrt3)^5>
\sqrt2$. A kernel message would contribute $M$,
so both codes have full rank. For large $p$ these
Mersenne guards hold as $d=\xi p+O(1)$ and
the volume bound is $O(M^\theta)$.

Let $w$ be the largest ordinary mask width or zero.
For an ordinary target choose its local record index
$a$ in its low $p$ bits, zero-extended to $w$ bits;
for a raw suffix target set $a=0$. Sample one uniform
$w$-bit primary mask $z$ and give $z$ to role zero and
$z+a$ to role one. Each ordinary component uses the
low $p$ bits of its role's mask. Write $x,y$ for those
local primary query shares in the target component,
so the record ordinal is $i=x+y$.

Role zero returns the digits at $x+E$ for its local
mask in each component, in the public sorted order
of $E$. Role zero also returns the raw-only suffix.
For a Mersenne component group the sorted offsets
by their high $p-2$ bits. A mask XOR preserves the
partition into aligned quartets. For each nonempty
group read the corresponding quartet by radix.md
and send only requested digits in sorted-offset
order, translating the low position by the mask.
There are at most $A_H$ such groups.

Role one uses its local mask $y$ to
form $L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$.
If the dimension drops below $d$, return nothing for
that component. Otherwise read and return all
Walsh coefficients on $L_y^\perp$. In the Mersenne
branch the low projection of $L_y$ has rank at most
one. Indeed, for fixed $y$ it consists of pairs
$(y_0t,y_1t)$ with $t$ the one common code coordinate.
The kernel of the high projection on $L_y^\perp$
therefore has dimension at least one. Each nonempty
fiber of the high projection has at least two low
positions, so there are at most $2^{p-d}/2$ quartets.
Use deterministic elimination to obtain a basis for
the high image and one representative lift of each
basis element. Traverse that image in Gray order,
updating the representative lift along the walk.
For each quartet use the lift and the low kernel to
identify the exact requested subset, read the quartet
once by radix.md and send just its requested digits
in increasing low order. The client regenerates the
same order. A canonical component uses ordinary
Gray order and sends $b+1$ bits per coefficient.

If the rank drops in the target component, some
nonzero $v$ satisfies $y\odot c(v)=0$ and hence
$y\in E$, so the target digit is already returned
by role zero. In the full-rank case, write $f$ for
the ring digit array and $\widehat f$ for its
unnormalized Walsh transform. The center-inclusive
flat sum is
\[
  \sum_{h\in L_y}f(i+h)
    =2^{d-p}\sum_{s\in L_y^\perp}
                   (-1)^{\langle i,s\rangle}\widehat f(s).
\]
Indeed the character signs sum to the size $2^d$
on the annihilator and cancel elsewhere; the odd
modulus makes division by a power of two possible.
For a nonzero $v$, the other digit at
$i+y\odot c(v)=x+y\odot(1+c(v))$ was returned by
role zero because the offset is in $E$. Full rank
makes these $2^d-1$ offsets distinct. Subtract all
these digits from the flat sum in the odd ring.
This recovers the target ring digit exactly.

## Recursive label recovery in the same round

For a Mersenne target, determine its public original
block, chunk, region and block position within its
chunk. The input label is in that position of one
of the $K$ possible region rows. The desired row
index consists of $H$ bits. Request all $H$ index
bits and the $b$ bits of that position in every one
of the $K$ rows by separate auxiliary PIR queries.
These positions are public functions of the target and
layout; none depend on the index value returned later.
Use exactly $q_{\rm aux}=H+2RK$ child requests
whenever $m\ge2$. Pad unused positions with the
first metadata bit, making only dummy requests if
the target uses no input label. Generate each child
query by the same procedure with independent fresh
randomness. Every child target is fixed before
receiving any reply. Recurse until a raw-only
invocation or a metadata length at most one.
Depth is finite because every child length is
below half of its parent length. Every sizes-and-mode
choice and every local invocation count is public
from lengths alone. Concatenate query vectors
in fixed depth-first order within one message to each
role. Replies are returned in the same order, with
lengths determined by public layout and the local
mask words, which the client knows. Thus queries
are parsed without any database-dependent lengths.

Decode children before using their recovered bits
to select the target label and invert the original
digit's rank map. The parent raw/Walsh proof gives
that digit in the odd ring on every mask, and the
child label retrieval is exact by induction on
length. No query depends on any response. This is one
round, with only the two role states and no prior
client data-dependent hint.

For each role separately the primary mask share is
uniform. Apply induction to the child query vectors:
each role's entire vector has the same distribution
for every child target. Fresh independently sampled
tapes for every child invocation, and the public
invocation count, make the joint local distribution
independent of the original target. This remains true
for all dummy and real auxiliary combinations. The
fixed setup depends only on the database. Every
address, transient intermediate, value and reply in a
role's complete view is a deterministic function of
its setup and its query vector. This proves perfect
complete-view privacy. Setup and masks are uniform
procedures independent of any advice.

## State cancellation and the public gate

For a Mersenne component put
$\delta_b=b-\log_2(2^b-1)=-\log_2(1-2^{-b})$.
The two packed arrays have length
$M(b-\delta_b)+O(M2^{-b}/(b+1)^2+M2^{-2b})$
each by radix.md.
The exact palette length on the same component is at most
\[
  M\delta_b+(8+o(1))M2^{-b}\frac{\log_2 r}{r},
\]
as proved in input-palette.md. At sufficiently large
$n$ the first component selects the Mersenne branch,
and the guards pass uniformly for every component
with $p\ge\lceil\ell/2\rceil$: widths are $O(\log\ell)$
and every extra size requirement is polynomial in
$\ell$ or logarithmic in a physical power.
The total canonical physical record count is then
$O(\sqrt n)$ by strict decreases in its powers.

Consequently $m=O(n/(b_0 2^{b_0}))$, and
$m\ge n/2^{O(r)}$ from the first component alone:
it has $M_0\ge n/(2(r_0+1))$ records,
$GD=2^{O(r)}$ records per chunk and at least one
index bit per chunk. The child logarithmic length
parameter satisfies
$\ell_m=\ell-O(r)$ and lies between $\ell/2$ and
$\ell$ eventually. The first iteration count at
$\ell_m$ differs from $j_0$ by at most one, since
$\lceil\log_2\ell\rceil\le\ell_m\le\ell$.
Applying $I$ to the count plus two loses at most
one additional iteration: for every $t\ge3$,
$t-1\ge\lceil\log_2 t\rceil$ and $I$ is monotone.
Thus the child base width is between $r_0-1$ and
$r_0$, and its actual $r(m)$ between $r/2-1$ and
$2r$. The child state excess $\sigma(m)$ is
$o(m\log_2 r/r)$ by its exact declared formula.
The size gate uses this upper bound without
assuming the child itself operates in packed mode.
It is a valid bound on the actual child state by
induction on the input length, since the public
rule recurses only to smaller lengths. Adding the packed
arrays and the auxiliary upper bounds cancels the
sum of $M\delta_b$ terms. Canonical extras, packing
rounding, and auxiliary overhead are lower order
than $n\log_2 r/(r^2 2^r)$ since $b\ge R=r+1$.
The Mersenne terms satisfy
$\sum M2^{-b}\le n/(R2^R)< n/(2r2^r)$.
Thus the excess in the sum of the two public state
bounds is at most $(8+o(1))n\log_2 r/(r^2 2^r)$,
and the per-role excess has coefficient at most
$4+o(1)$ on the same scale. Both eventually fit under
$9n\lceil\log_2(r+1)\rceil/(r^2 2^r)$, and
under the other arms of $\sigma(n)$ as well.
This proves passage of both public size tests.
The all-raw fallback therefore occurs at only
finitely many $n$. It enforces the caps directly
at any length where used.

## Joint probes, communication and bit work

Put $z'=2^{d-\xi p}$ for a component.
The raw projected count is at most
$(4/9)z' M^\theta$, and the full raw digit count
is at most $\kappa z' M^\theta$ in a Mersenne
component. The spectral output has at most
$M^\theta/z'$ digits, using at most half as many
quartets. Reading one quartet costs
$6b+O(\log b)$ probes by radix.md. Both roles send
only the requested digits in $b$ bits each.
Consequently the leading coefficients on $bM^\theta$
are bounded by $(8/3)z'+3/z'$ for probes and
$\kappa z'+1/z'$ for communication, with
\[
 3/\sqrt{20}\le z'<6/\sqrt{20}.
\]
The bracket follows from the integer dimension
rule and $d\ge1$. Each expression is convex in
$z'>0$. For probes its endpoint values are
$28/\sqrt{20}$ and $26/\sqrt{20}$.
For communication both endpoints give $\sqrt5$.
The lower-order read terms are $O(\log b)$ per
quartet, uniformly in the masks.
A canonical component uses at most $b+1$ probes
and bits sent per digit.

At sufficiently large $n$, the first component is
Mersenne and the remaining true length is below
$n/b_0$. The sum of the $\theta$ powers of true
remaining component lengths is at most
$(n/b_0)^\theta/(1-b_0^{-\theta})$. Their widths
are below $2b_0$ and all probes per digit are
$O(b_0)$, so their contribution is lower order
relative to $n^\theta b_0^\xi$. The suffix is
$O(b_0)$ bits. The primary upload is $2w\le2\ell$.

The recursive charges are bounded below. In
particular the child contribution is
$o(n^\theta b_0^\xi)$ in both probes and communication.
Thus the first-width leading limits are
$28/\sqrt{20}$ for $T$ and $\sqrt5$ for $C$.
The uniform limits on $n^\theta r_0^\xi$ are
$28/\sqrt{15}$ and $\sqrt{20/3}$ by
$b_0<2(r_0+1)$ and $2^\xi=2/\sqrt3$.
The four strict constants follow, respectively, from
$627^2\cdot20>28^2\cdot10000$,
$181^2\cdot15>28^2\cdot625$,
$56^2>5\cdot625$ and $259^2\cdot3>20\cdot10000$.

## Charged induction for all recursive calls

For addresses across the recursive layout, let the
ambient width be $A_{\rm addr}\ge\ell$ within a
call of size $n$. Form its local address as in
addresses.md and add the accumulated public base
as a charged $O(A_{\rm addr})$-bit operation.
Every full transfer and local online geometry
step uses paid $O(A_{\rm addr})$ work per digit,
group, list element or address. Short operand
arithmetic and local registers are charged at
their own widths. The top-level choice of width
is $A_{\rm addr}=O(\ell)$, since all whole
state arrays and setup temporary memory have
polynomial size in the top input length.

Within one invocation, regenerate the primary
code and lists by exact conditional expectation
and Gray order. Deduplicate via a constant
number of radix passes on $\lfloor p/4\rfloor$
bits, with $O((A+2^{p/4})A_{\rm addr})$ work
including addressed transfers. Client binary
search for all required punctures costs
$2^d\operatorname{poly}(\ell)A_{\rm addr}$,
lower order. Rank, Walsh signs, modular
normalization, queries and exact metadata
target positions are charged. Compute each sign
by the $\ell$-bit inner product or update it
along the Gray walk, at $O(A_{\rm addr})$ cost
per spectral digit. Maintain a moving query and
reply cursor at the known field boundaries.
Advance it by the exact field width, charging
$O(A_{\rm addr})$ for each addressed transfer
and cursor update. This includes each recursive
node's local record framing. All branching
and public shape work costs at most polynomial
in $\ell$ times $A_{\rm addr}$ per invocation,
apart from the code and reply scans, or the
explicit child invocations. Array strides, group
decoding and their local public tables are
charged in radix.md. The local online work,
ignoring child invocations, is
$O((n/b_0)^\theta A_{\rm addr})$ for either
actor by the geometric sum of ordinary sizes.
The local setup work in setup.md and transform.md
is $O(n A_{\rm addr}/\log\ell)$.

Define the two comparison functions
\[
 F(n)=n^\theta b_0(n)^\xi,\qquad
 U_*(n,A_{\rm addr})=(n/b_0(n))^\theta A_{\rm addr}.
\]
The local worst probes and communication are
$O(F(n))$, and local work is $O(U_*)$.
Each child, if present, is invoked at most
$q_{\rm aux}\le 2^{r/2}\operatorname{poly}(r)$
times online, by the row capacity bound.
Its input size is $m=O(n/(b_0 2^{b_0}))$.
For kept layouts and sufficiently large $n$,
the synchronization estimate gives
$b_0(m)=\Theta(b_0(n))$.
It follows that both ratios
$q_{\rm aux}F(m)/F(n)$ and
$q_{\rm aux}U_*(m,A_{\rm addr})/U_*(n,A_{\rm addr})$
tend to zero, uniformly in the ambient width,
by $2^{-(\theta-1/2)r}\operatorname{poly}(r)=o(1)$.
The actual charges satisfy local upper bounds
plus $q_{\rm aux}$ times the corresponding child
charges. An induction gives the same big-O
envelopes on the combined charges: choose a
threshold after which each ratio is below
one half and a constant covering twice the
local charge constant and all finitely many
smaller sizes. This is uniform in
$A_{\rm addr}\ge\ell$, since a fixed finite
layout uses at most a finite number of
full address operations, each costing
$O(A_{\rm addr})$. Now the same vanishing
ratios show that all child probes and
communication are lower order in $F(n)$.
This establishes the previously stated
strict direct coefficients.

For setup there is only one child to prepare.
With comparison function $P_*(n,A_{\rm addr})
=n A_{\rm addr}/\log\ell$, its ratio
$P_*(m,A_{\rm addr})/P_*(n,A_{\rm addr})$
is $o(1)$ since $m/n\to0$ and
$\ell_m=\ell-O(r)$, and the same induction
gives $O(P_*)$ total setup. Taking the
top-level ambient width $O(\ell)$ proves the
four asymptotic charged costs jointly, including
all nested probes and payloads.

## Relation to earlier work

This construction retains the recursive input-label
PIR, width choice and finite state gate of the
recursive Mersenne construction. It prepares one
metadata state per depth and independently masks
the prescheduled child requests in the same round.
It replaces the earlier three forced-zero low
columns by one repeated pair. The earlier
asymmetric construction reads raw quartets and
recovers individual spectral coefficients from
three-digit carriers. Here the low rank bound lets
both roles use four-digit carriers, and each spectral
read produces at least two requested coefficients.
Only requested coefficients are sent on either role.
The joint bounds account for the higher raw moment
from the repeated pair. Radix.md explains the
selective reads from the DPT carrier chain.

Henzinger and Ragavan's finite-difference method
uses grouped nearby evaluations, and their modular
forms method uses cone-delta expansions. Here the
primary replies use a binary punctured affine
direction and its annihilator over an odd modulus.
The recursive label recovery only reads the
metadata needed to decode the rank into the
original digit. [Finite-difference PIR](https://eprint.iacr.org/2025/2008)
and [PIR from Modular Forms](https://arxiv.org/abs/2611.11859).
