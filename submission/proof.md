# Projected labels with certified spill prefixes on both roles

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
 T(n)&<(169/50)n^\theta b_0^\xi,\quad
       T(n)<(391/100)n^\theta r_0^\xi,\\
 C(n)&<(283/100)n^\theta b_0^\xi,\quad
       C(n)<(327/100)n^\theta r_0^\xi.
 \end{aligned}
\]
Deterministic charged setup is
$O(n^{203/125}(\log_2 n)^{12})$.
The servers and client take
$O(n^\theta\ell/b_0^\theta)$ charged online bit operations.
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
on both roles. Each role rotates parts of its packed
fields using one charged seed per group and its own
component header, as in rotations.md and raw-rotations.md.
In an ordinary component not selecting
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

Let $A_0,A_1$ be the exact primary digit array
lengths on the two roles, counting the suffix on
role zero. Put
\[
 Z_{\rm seed}=\sum_{\rm kept}
       \bigl(2^{q-u}2\lambda+h+\lambda+u\lambda\bigr)
\]
for all seeds, field definitions and map bits on
each role. Store each header and its fixed-width
seed array after that role's packed digit array.
Assign later array bases including these exact
lengths by the same public prefix sums. Test
$A_0+m+Z_{\rm seed}$ and $A_1+m+J+Z_{\rm seed}$
against the per-role
cap above and their sum against the aggregate cap.
Use exact integers after clearing denominators.
If a test fails, use the raw-only branch. It stores and
returns the raw database at role zero with no role
one state, and both queries are empty. All tests
are public and precede any data reads. Their eventual
passage is proved below.

## Punctured geometric query on the primary arrays

For a Mersenne component put $\kappa=16/9$
and choose the least nonnegative integer $d$
with $2\kappa4^d3^p\ge4^p$.
Put $q=p-2$, $k=2b-2$, and
$u=\lfloor(26/125)p\rfloor$.
Require $b\ge4$, $p\ge8192$, $5\le d\le u\le q$
and $k\le u$. Require the public guards in
rotations.md and raw-rotations.md for field width,
rank and seed count, as well as the raw volume and
Gray moment tests
\[
 (1+1/p)\kappa(2^d-1)(3/2)^p<M,\qquad
 \frac{(1+2^k)(10/9)^{p-2}}{2^d-1}
   +2^{\lceil u/4\rceil}(2/3)^u\le 1/p^2 .
\]
These are all exact public comparisons. Otherwise
select the canonical branch before computing any
state lengths. In a canonical component, set $\kappa=1$ and use
the same public dimension rule.
For each nonzero $v\in\mathbb F_2^d$, denote its
codeword by $c(v)$ and put
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\operatorname{wt}(c(v))}.
\]
Here $\odot$ denotes coordinatewise multiplication.
Put zero columns in the two low positions in a
Mersenne component. Select the remaining $p-2$
columns by the joint second-moment rule in groups.md.
Put $\mu=(2^d-1)(3/2)^{p-2}$.
The repeated number $D$ of witness quartets and the
repeated number $F_x$ of witness runs within the public
radix regions, under any local mask $x$, satisfy
\[
 D\le(1+1/p)\mu,\qquad
 F_x\le\bigl(1/3+(2/3)^{k+1}+1/p\bigr)\mu.
\]
Also the sum $D_{\rm bad}$ of repeated quartet
counts over the exceptional low words of raw-rotations.md
is at most $\mu/p^2$ by groups.md.
Every projected witness extends over all four
low positions, so $|E|\le A=4D<M$.
For a canonical component choose all columns in
order to minimize the remaining expectation of $A$,
giving $A\le(2^d-1)(3/2)^p$. The exact conditional
expectation procedure takes $2^{2d}\operatorname{poly}(p)$
bit work in either branch, using least-column tie
breaking.
The Mersenne branch enforces $A<M$ by its guard.
In the canonical branch $2^{d-\xi p}<\sqrt2$ and
$p\ge5$ imply $A<M$ since $M^\xi\ge(2/\sqrt3)^5>
\sqrt2$. A kernel message would contribute $M$,
so both codes have full rank. For large packed-mode
$p$, $d=\xi p+O(1)$
and the volume bound is $O(M^\theta)$. The Gray
moment test holds as $10/9<2^\xi=2/\sqrt3$
and $1+2^k=2^{o(p)}$ in the packed-mode sizes.
Its extra tail term is exponentially small by
groups.md. The remaining guards hold uniformly
as shown in rotations.md and raw-rotations.md.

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
mask in each component. Canonical components use
the public sorted order of $E$ as before. In a
Mersenne component, enumerate the translated
logical quartet ordinals, convert them to physical
Gray-ranked ordinals by radix.md, and sort and
deduplicate them. Partition the result into maximal
consecutive runs
within each radix region. Load the raw header
and seeds and build the transient tables as in
raw-rotations.md. Read each run by that file and
send its digits in increasing physical offset order. The client regenerates
the same order from its local mask. Role zero
also returns the raw-only suffix.

Role one uses its local mask $y$ to
form $L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$.
If the dimension drops below $d$, return nothing for
that component. Otherwise read and return all
Walsh coefficients on $L_y^\perp$. In the Mersenne
branch the low two coordinates of $L_y$ are both
zero, so each nonempty fiber of $L_y^\perp$ over
the high $p-2$ bits contains all four positions.
There are exactly $2^{p-d}/4$ such quartets at
full rank. Use deterministic elimination to find
a basis of the high projection of $L_y^\perp$ and
traverse it in Gray order. For each high offset,
read its aligned quartet by rotations.md and send
its four digits in increasing low order. Before these
reads, load the component's persistent spectral header
and all group seeds into transient work memory. The client
regenerates the same order. A canonical component
uses ordinary Gray order and sends $b+1$ bits per coefficient.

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
with $p\ge\lceil\ell/2\rceil$: widths are $O(\log\ell)$, the code guards above
hold uniformly for large $p$, and each extra space
requirement is polynomial in $\ell$ or logarithmic
in a physical power.
The total canonical physical record count is then
$O(\sqrt n)$ by strict decreases in its powers.
The seed and header bits on both roles total
$O(n^{99/125}\ell^2)$, since $q-u\le(99/125)p$,
$\lambda,h=O(\ell)$ and there are $O(\ell)$ arrays.
The additional map headers alone total $O(\ell^3)$,
within the stated bound.
They are $o(ns/(r2^rB_*))$. Indeed the scale
$ns/(r2^rB_*)$ is $n^{1-o(1)}$ by the bounds
on $r$ and $s$.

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
Include $Z_{\rm seed}$ on each role. The seed
banks together are lower order as above. The excess in the sum of the
two public state bounds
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
In a Mersenne component,
$\mu\le(4/9)z'M^\theta$. A union of witness lists
uses at most $D$ quartets and $F_x$ runs, counting
region boundaries. The raw spill reads of
raw-rotations.md use at most
\[
 4bD+(b+2s_b+3)F_x+
           b\bigl((2^{-h}+1/p)F_x+D_{\rm bad}\bigr)
\]
raw probes apart from seed and header loads.
The raw reply sends at most $4bD$ bits.
The spectral output has at most $M^\theta/z'$
digits. Apart from the header and seed probes, each
spectral quartet costs $5b+o(b)$ probes averaged
over the requested quartets of that fixed reply, by
the deterministic prefix guarantee in rotations.md.
The header and seed probes on both roles total $O(n^{99/125}\ell^2)$
and are lower order.
As $b,p\to\infty$, $s_b/b\to0$ and $(2/3)^k\to0$.
The leading coefficients on $bM^\theta$ are
therefore bounded by
\[
 (52/27)z'+(5/4)/z' \quad\text{and}\quad
 \kappa z'+1/z'
\]
for probes and communication, respectively, with
$3/\sqrt{32}\le z'<6/\sqrt{32}$ by the dimension
rule. Each expression is convex. The endpoint
probe values are $172/(9\sqrt{32})$ and
$164/(9\sqrt{32})$. Both endpoint communication
values are $\sqrt8$.

A canonical component uses at most $b+1$ probes
and bits sent per digit.

At sufficiently large $n$, the first component is
Mersenne and the remaining true length is below
$n/b_0$. The sum of the $\theta$ powers of true
remaining component lengths is at most
$(n/b_0)^\theta/(1-b_0^{-\theta})$. Their widths
are below $2b_0$ and all probes per digit are
$O(b_0)$, so their probe and communication contribution is lower order
relative to $n^\theta b_0^\xi$. The suffix is
$O(b_0)$ bits. The entire upload is $2w\le2\ell$.

Projected-labels.md proves that the auxiliary
contribution is $O(2^{-\theta r+\xi s}n^\theta b_0^\xi)$
in both probes and communication. This is lower order.
Thus the first-width leading limits are
$172/(9\sqrt{32})$ for $T$ and $\sqrt8$ for $C$.
The uniform limits on $n^\theta r_0^\xi$ are
$344/(9\sqrt{96})$ and $\sqrt{32/3}$ by
$b_0<2(r_0+1)$ and $2^\xi=2/\sqrt3$.
The four strict constants follow, respectively, from
$169^2\cdot81\cdot32>172^2\cdot2500$,
$391^2\cdot81\cdot96>344^2\cdot10000$,
$283^2>8\cdot10000$ and $3\cdot327^2>32\cdot10000$.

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
order, translated and Gray-ranked in a Mersenne
array, and deduplicated by a constant number of
radix passes on $\lfloor p/4\rfloor$ bits for
an address cube of dimension $p\ge5$. This costs
$O((A+2^{p/4})\ell)$ including addressed transfers.
To recover the puncture symbols needed for the
target, use binary search for their offsets in the
raw reply order. For a Mersenne reply, translate by
$x$ and apply the same public Gray inverse. This takes
$2^d\operatorname{poly}(\ell)$ charged work. For spectral
terms use elimination and a Gray walk. Each sign uses the inner product of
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

The client keeps $O((n/b_0)^\theta\ell)$ work.
On both servers, the addressed loads of the
headers and seeds and generation of the transient
tables are lower order by rotations.md and
raw-rotations.md, since $99/125+1/4096<\theta$.
Per selected quartet the evaluations and charged
transfers take $O(\ell)$ work on either role.
The primary list bounds and geometric sum give
$O((n/b_0)^\theta\ell)$ work on both servers.
The auxiliary aggregate work is
$o((n/b_0)^\theta\ell)$ by projected-labels.md.
Explicit code generation, sorting bucket initialization
and client puncture searches have exponents smaller
than $\theta$ because $2\xi<\theta$ and $1/4<\theta$.
The number of all cubes is $O(\ell)$, so the sum
of these terms times any fixed polynomial in $\ell$
is lower order. Setup.md and transform.md give
$O(n\ell/\log\ell)$ bit operations apart from
finding and applying the rotations on both roles.
Raw-rotations.md bounds the combined setup by
$O(n^{203/125}(\log_2 n)^{12})$, including the
two auxiliary streams.
All bounds apply to the same fixed public layout.

## Relation to earlier work

The quadratic spectral rotation scheme certifies
short prefixes for spectral quartets. This version
also certifies the tails of raw runs. It partitions
regular witness tails into affine sets on the
Gray physical ordinals and limits the total raw
volume of the exceptional witnesses. The two
rotation banks and charged online tables give
a smaller leading probe bound at the same stated
communication, state and bit-work bounds.

Henzinger and Ragavan's finite-difference method
uses grouped nearby evaluations, and their modular
forms method uses cone-delta expansions. Here the
primary replies use a binary punctured affine
direction and its annihilator over an odd modulus.
The projected label queries recover the index and
column needed to decode the original digit. [Finite-difference PIR](https://eprint.iacr.org/2025/2008)
and [PIR from Modular Forms](https://arxiv.org/abs/2611.11859).
