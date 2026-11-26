# Projected labels with an iterated carrier gap

Set $\theta=(\log_2 3)/2$, $\xi=1-\theta$,
$\ell=\lceil\log_2(n+1)\rceil$.
For $x\ge2$ let $I(x)$ count the applications of
$x\mapsto\lceil\log_2 x\rceil$ needed to reach at most
two. Let $j_0=I(\ell)$ and $r_0=\max(3,I(j_0+2))$.
Define $M_0$ as the
largest power of two satisfying $(r_0+1)M_0\le n$.
If none exists put $b_0=r_0+1$ and use the raw-only
branch. Otherwise put $b_0=\lfloor n/M_0\rfloor$.
Let $R=b_0$ and $r=b_0-1$. Set
$I_4(x)=\max(4,I(x))$, $s=\lfloor r/I_4(4r)\rfloor$
and $B_*=2^s$. Also put $s_0=\lfloor\sqrt r\rfloor$,
evaluated by exact integer comparisons.
Define the public
rational allowance
\[
 \sigma(n)=n\min\left(\frac18,\frac{43}{20r2^r},
                   \frac{9\lceil\log_2(r+1)\rceil}{r^2 2^r},
                   \frac{2s_0}{r2^r2^{s_0}},
                   \frac{2s}{r2^rB_*}\right).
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
 T(n)&<(143/25)n^\theta b_0^\xi,\quad
       T(n)<(661/100)n^\theta r_0^\xi,\\
 C(n)&<(49/20)n^\theta b_0^\xi,\quad
       C(n)<(283/100)n^\theta r_0^\xi.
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
$r_0\le r\le2r_0$, $r\to\infty$, and all primary
widths are $O(r)$. For a useful upper bound put
$t=\log_2\log_2\ell$ at sufficiently large $\ell$.
The iteration count $I(I(\ell)+2)$ is at most
$I(\ell)$. After four ceiling-log iterations from
$\ell$ the value is $O(1+\log_2\log_2 t)$, and no
more than that value's many steps remain.
Thus $r=O(\log_2\log_2 t)$. As $r\to\infty$,
$I_4(4r)\to\infty$, so $s=o(r)$. It follows that
$B_*=2^{o(\log_2\log_2 t)}=o(\log_2 t)$,
and $r=o(\log_2 t)$. Consequently every
$2^{O(B_*+r)}$ with a fixed implicit constant
is $t^{o(1)}$, hence is bounded by a fixed
power of $\log\log\ell$. These estimates
also give $2^r=O((\log\ell)^2)$.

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

In each Mersenne component place its input-label
metadata in two auxiliary arrays. The first has
one $H$-bit index record per chunk. The second has
one $Kb$-bit record per region and block position,
holding all $K$ row entries at that block position.
The exact dimensions, order and auxiliary size
guard are specified in projected-labels.md. If that
guard fails use the canonical branch for the primary
component, with no metadata. Let $m$ count all
metadata bits and let $J$ be the sum of record counts
over the auxiliary arrays. Use the raw and uncompressed
Walsh states from projected-labels.md, of sizes $m$
and $m+J$ on roles zero and one. No metadata
recursion is required.

Let $A_0,A_1$ be the exact primary array lengths on
the two roles, counting the suffix on role zero.
Test $A_0+m$ and $A_1+m+J$ against the per-role
cap above and their sum against the aggregate cap.
Use exact integers after clearing denominators.
If a test fails, use the raw-only branch. It stores and
returns the raw database at role zero with no role
one state, and both queries are empty. All tests
are public and precede any data reads. Their eventual
passage is proved below.

## Punctured geometric query on the primary arrays

For a Mersenne component put $\kappa=4/3$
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
Mersenne branch, first select the high $p-3$ columns
to minimize the remaining expectation of the sum
\[
 A_{H,3}=\sum_{v\ne0}2^{p-3-\operatorname{wt}(c_{H,3}(v))},
\]
where $c_{H,3}$ denotes their projection.
The unrestricted columns each contribute a factor
$3/2$ in expectation, so
$A_{H,3}\le(2^d-1)(3/2)^{p-3}$.
Complete all three low positions with the same column.
For a given common column, let $W_1$ sum the weights
$2^{p-3-\operatorname{wt}(c_{H,3}(v))}$ over
messages whose common coordinate is one.
A uniform column yields $\mathbb E W_1=A_{H,3}/2$.
Choose the least maximizer of $W_1$. The full
witness volume is $A=8 A_{H,3}-7W_1$. For the
projection onto the high $p-2$ bits let $A_{H,2}$
be the corresponding witness sum. Exactly one of
the three completed positions remains in this
projection, so $A_{H,2}=2A_{H,3}-W_1$. Thus both
\[
 A\le(9/2)A_{H,3}\le\kappa(2^d-1)(3/2)^p<M,\qquad
 A_{H,2}\le(3/2)A_{H,3}\le(2^d-1)(3/2)^{p-2}.
\]
The high $p-2$ projection of $E$ is exactly the
union of the projected witnesses, and its size is
at most $A_{H,2}$: every high witness extends with
both low bits zero, and any full witness projects
to a high witness. In all branches $|E|\le A$.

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
There are at most $A_{H,2}$ such groups.

Role one uses its local mask $y$ to
form $L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$.
If the dimension drops below $d$, return nothing for
that component. Otherwise read and return all
Walsh coefficients on $L_y^\perp$. In the Mersenne
branch the low three-coordinate projection of $L_y$
has rank at most one: for fixed $y$ it consists of
vectors $t(y_0,y_1,y_2)$, with $t$ the one common
code coordinate. The kernel of projection onto the
high $p-3$ bits on $L_y^\perp$ thus has dimension
at least two. Each nonempty fiber has at least four
low positions, so at most $2^{p-d}/4$ aligned
eight-digit blocks are needed. Use deterministic
elimination to obtain a basis of the high image and
one representative lift of each basis element.
Traverse the image in Gray order, updating the lift.
For each block use the lift and the low kernel to
identify its requested subset, read the whole block
once by radix.md and send just those digits in
increasing low order. The client regenerates the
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

## Label recovery from the same two mask shares

In every Mersenne component derive both auxiliary
query words by projecting the local primary query
share as specified in projected-labels.md. The two
projections of the target record ordinal are precisely
its chunk index and the index of its region-position
dictionary column. Both projections are binary linear
maps. Thus the obtained query words sum to the
correct two auxiliary record ordinals in the target
component. The client decodes both records from the
answers in the same round, selects the row named by
the recovered index, and applies the inverse missing
label map to the recovered primary ring digit. All
other components are answered under the same rule.
The client needs only the target component's results,
and needs no auxiliary results for a canonical or
raw suffix target. Every reply field order and length
is prescribed by the public layout and the local
share, which the client already knows.

Each role receives a single uniform $w$-bit word
or the fixed empty query in the raw-only branch.
The two projections and their correlations with the
primary queries are deterministic functions of that
one local word and the public layout. Hence its
whole query vector, including the derived words,
has the same distribution for every target. Fixed
deterministic setup and answer procedures make all
probes, values, transient work and replies functions
of fixed setup and that local word. This proves
perfect complete-view privacy. Correctness in both
auxiliary arrays uses the same puncture and Walsh
identities as in the primary canonical mode, on
every branch. No randomness or advice depends on
database values, and no query depends on a reply.

## State cancellation and the public gate

For a Mersenne component put
$\delta_b=b-\log_2(2^b-1)=-\log_2(1-2^{-b})$.
The two packed arrays have length
$M(b-\delta_b)+O(M2^{-b-s_b}+M2^{-2b})$
each by radix.md, where $s_b=\lceil b/I_4(b+1)\rceil$.
The exact palette length on the same component is at most
\[
  M\delta_b+(1+o(1))M2^{-b}\frac{s}{B_*},
\]
as proved in input-palette.md. At sufficiently large
$n$ the first component selects the Mersenne branch,
and the guards pass uniformly for every component
with $p\ge\lceil\ell/2\rceil$: widths are $O(\log\ell)$
and every extra size requirement is polynomial in
$\ell$ or logarithmic in a physical power.
The total canonical physical record count is then
$O(\sqrt n)$ by strict decreases in its powers.

Consequently $m=O(n/(b_0 2^{b_0}))$. Every
auxiliary record width is at least $B_*$: the
index has $H\ge B_*$ and the dictionary width
$Kb$ is at least as large, by projected-labels.md.
Thus $J=O(m/B_*)$,
which is $o(ns/(r2^r B_*))$. Adding both
auxiliary states cancels the main entropy savings
$\sum M\delta_b$ on both roles. The extra $J$ bits
are charged on role one. Since $r+1\le b\le2r+1$ and $I_4$ is nondecreasing,
$I_4(b+1)\le I_4(4r)$ and $s_b\ge s$.
The packing overheads and canonical extras are also
$o(ns/(r2^rB_*))$. More explicitly, the leading
radix error is $O(\sum M2^{-b}/B_*)$ and the
region rounding is $O(\sum M2^{-2b})$.
Use $\sum M2^{-b}\le n/(R2^R)<n/(2r2^r)$
and $B_*=2^{o(r)}$, and note that $s\to\infty$.
The excess in the sum of the two public state bounds
is at most $(1+o(1))ns/(r2^rB_*)$, and the per-role
excess is at most $(1/2+o(1))ns/(r2^rB_*)$.
Both fit under $2ns/(r2^rB_*)$, which is eventually
the smallest arm of $\sigma(n)$.
Indeed $I_4(4r)=O(\log_2\log_2 r)$ by taking the
first two ceiling logs then bounding the remaining
number of steps by the resulting integer. Hence
$s/\sqrt r\to\infty$, and $B_*$ grows faster than
every fixed power of $r$. In particular the new arm
divided by the earlier square-root arm is
$(s/s_0)2^{s_0-s}=o(1)$.

This proves passage of both public size tests.
The all-raw fallback therefore occurs at only
finitely many $n$. It enforces the caps directly
at any length where used.

## Joint probes, communication and bit work

Put $z'=2^{d-\xi p}$ for a component.
The raw projected count is at most
$(4/9)z' M^\theta$, and the full raw digit count
is at most $\kappa z' M^\theta$ in a Mersenne
component. The spectral output has at most $M^\theta/z'$ digits,
using at most one block for every four such digits.
A raw quartet costs $6b+O(s_b)$ probes, and a
spectral eight-digit block costs $10b+O(s_b)$
by radix.md. The replies contain exactly the
requested digits, $b$ bits each. Thus the leading
coefficients on $bM^\theta$ are bounded by
$(8/3)z'+(5/2)/z'$ for probes and
$\kappa z'+1/z'$ for communication, with
\[
 3/\sqrt{24}\le z'<6/\sqrt{24}.
\]
The bracket follows from the integer dimension rule
and $d\ge1$. Each expression is convex in $z'>0$.
For probes its endpoint values are $28/\sqrt{24}$
and $26/\sqrt{24}$. For communication both endpoints
give $\sqrt6$. The lower-order read terms are
$O(s_b)$ per group, uniformly in the masks.
These are lower order since $s_b/b\to0$.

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
$O(b_0)$ bits. The entire upload is $2w\le2\ell$.

Projected-labels.md proves that the auxiliary
contribution is $O(2^{-\theta r+\xi s}n^\theta b_0^\xi)$
in both probes and communication. This is lower order.
Thus the first-width leading limits are
$28/\sqrt{24}$ for $T$ and $\sqrt6$ for $C$.
The uniform limits on $n^\theta r_0^\xi$ are
$28/\sqrt{18}$ and $\sqrt8$ by
$b_0<2(r_0+1)$ and $2^\xi=2/\sqrt3$.
The four strict constants follow, respectively, from
$143^2\cdot24>28^2\cdot625$,
$661^2\cdot18>28^2\cdot10000$,
$49^2>6\cdot400$ and $283^2>8\cdot10000$.

## Charged online and setup computation

The full global address width $A_{\rm addr}$ is
$O(\ell)$, since all state and working arrays have
polynomial size in $n$. Use addresses.md for full
variable-stride addresses, radix.md for the primary
packed groups, and projected-labels.md for auxiliary
widths and coordinates. Each full transfer, cursor
step and local online geometry step costs at most
$O(\ell)$ per digit, group, list element or address,
using short arithmetic for the digit values. A
full-rank reply uses the fixed enumeration in proof
order. Each role knows its own field lengths. The
client has both shares and regenerates these lengths
and orders, tracking a charged bit cursor for each
message. To skip a component's payload, add its
public field length to the cursor using exact
integer arithmetic. Every full length fits $O(\ell)$
bits, and the total cost of public planning is
$\operatorname{poly}(\ell)$ apart from geometry
enumeration and code construction.

Regenerate a code by exact conditional expectation
on the relevant primary or auxiliary address cube.
The repeated raw volume is enumerated in Gray
order and deduplicated by a constant number of
radix passes on $\lfloor p/4\rfloor$ bits for
an address cube of dimension $p\ge5$. This costs
$O((A+2^{p/4})\ell)$ including addressed transfers.
To recover the puncture symbols needed for the
target, locate their sorted offsets by binary
search at $2^d\operatorname{poly}(\ell)$ charged
cost. For spectral terms use elimination and a
Gray walk. Each sign uses the inner product of
at most $\ell$ bits or its Gray update. Modular
normalization by a power of two is charged, as
are the exact ordinal projections, position of the
selected row and operations of the missing-label
inverse. For an auxiliary modulus $2^v+1$,
addition and subtraction cost $O(v)$ per term.
The final factor $2^{d-p}$ can be computed by
reducing the exponent modulo $2v$, since
$2^v\equiv-1$ modulo the ring, and a short modular
shift and correction. One can instead use
$\operatorname{poly}(v,\log\ell)$ ordinary bit
arithmetic once per decoded array.

The geometric sum of primary component volumes
gives $O((n/b_0)^\theta\ell)$ online work for
either actor. The auxiliary aggregate work is
$o((n/b_0)^\theta\ell)$ by projected-labels.md.
Explicit code generation, sorting bucket initialization
and client puncture searches have exponents smaller
than $\theta$ because $2\xi<\theta$ and $1/4<\theta$.
The number of all cubes is $O(\ell)$, so the sum
of these terms times any fixed polynomial in $\ell$
is lower order. Setup.md and transform.md give
$O(n\ell/\log\ell)$ bit operations for the entire
preprocessing, including the two auxiliary streams.
All bounds apply to the same fixed public layout.

## Relation to earlier work

The previous tripled-column projected-label protocol
uses square-root-scale short-spill carriers and regional
decks. This version chooses the gap $s_b$ using a
slowly growing iteration count instead. Its relative
read overhead vanishes, while the entropy-rounding
slack and the larger deck capacity give a smaller
persistent-state excess. The raw quartet and spectral
octet grouping, query projections and leading
coefficients are those of the tripled-column protocol.

Henzinger and Ragavan's finite-difference method
uses grouped nearby evaluations, and their modular
forms method uses cone-delta expansions. Here the
primary replies use a binary punctured affine
direction and its annihilator over an odd modulus.
The projected label queries recover the index and
column needed to decode the original digit. [Finite-difference PIR](https://eprint.iacr.org/2025/2008)
and [PIR from Modular Forms](https://arxiv.org/abs/2611.11859).
