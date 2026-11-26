# Two-server PIR with iterated width and packed Mersenne replies

Set $\theta=(\log_2 3)/2$, $\xi=1-\theta$,
$\ell=\lceil\log_2(n+1)\rceil$.
Let $j_0$ count the applications of
$x\mapsto\lceil\log_2 x\rceil$ starting at $\ell$
until the value is at most two, and set
$r_0=\max(3,j_0)$. Define $M_0$ as the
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
 T(n)&<(409/100)n^\theta b_0^\xi,\quad
       T(n)<(118/25)n^\theta r_0^\xi,\\
 C(n)&<(327/100)n^\theta b_0^\xi,\quad
       C(n)<(189/50)n^\theta r_0^\xi.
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
Indeed after two iterations the value is
$O(\log\log\ell)$ and each further iteration
decreases it by at least one. All ordinary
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
Run the fully specified two-server auxiliary protocol
in auxiliary.md on these $m$ bits. Its associated
auxiliary-palette.md and auxiliary-setup.md mean their
own local database length and widths throughout.
There is no auxiliary call when $m=0$; if $m=1$
store its single bit on role zero and return it
with empty query words. Otherwise store only the
auxiliary preprocessed output at each role, without
an additional copy of the input-label stream. The
auxiliary state bound on either role is the public
rational upper bound
\[
  m+\frac{43m}{20r_{\rm aux}2^{r_{\rm aux}}},
\]
where $r_{\rm aux}$ is derived publicly from $m$
as in auxiliary.md. For $m\le1$ use upper bound $m$.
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

For a Mersenne component put $\kappa=64/27$
and choose the least nonnegative integer $d$
with $2\kappa4^d3^p\ge4^p$.
Use this mode only if $d\ge1$ and
$\kappa(2^d-1)(3/2)^p<M$ by exact arithmetic.
Force the first three generator columns (low
physical coordinates) to zero. In a canonical
component, set $\kappa=1$, use the same public
dimension rule and leave all columns unrestricted.
Choose a deterministic $d$ by $p$ binary generator
matrix by conditional expectation on the unrestricted
columns in either mode. For each nonzero
$v$ in $\mathbb F_2^d$, denote its codeword by $c(v)$.
Put
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\operatorname{wt}(c(v))},
\]
where $\odot$ denotes coordinatewise multiplication.
Under independent uniform unrestricted columns the
expectation of $A$ is $\kappa(2^d-1)(3/2)^p$.
Indeed the three zero columns each contribute a
factor $2$ in place of $3/2$, yielding the stated
$\kappa$ in the Mersenne branch.
At each column choose the least minimizer of the
remaining expectation, computing it over all $2^d-1$
messages using the current partial weights and a
factor $3/2$ per remaining column. The work is
$2^{2d}\operatorname{poly}(p)$ bit operations.
Thus $|E|\le A\le\kappa(2^d-1)(3/2)^p<M$.
In the Mersenne mode this is exactly the public
block-code guard. In the canonical mode it follows
from $2^{d-\xi p}<\sqrt2$, $p\ge5$, and
$M^\xi\ge(2/\sqrt3)^5>\sqrt2$.
A kernel message would contribute $M$, so the
code has full rank. For large $p$ the Mersenne
bounds hold uniformly since $d=\xi p+O(1)$ and
the volume upper is $O(M^\theta)$.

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
In a packed component the set $E$ consists of full
aligned eight-digit blocks because the first three
columns are zero. The mask XOR preserves blocks.
Read those blocks by radix.md and send their digits
in the same sorted-offset order, permuting the
low three slot bits by the raw mask as needed.
Role one uses its local mask $y$ to
form the subspace $L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$.
If the dimension drops below $d$, return nothing for
that component. Otherwise read and return all
Walsh coefficients on $L_y^\perp$. In a Mersenne
component the direction space is zero in its
first three coordinates, so the annihilator also
consists of full aligned blocks. Use a canonical
Gray basis for the high projection, then send the
eight digits of each block in increasing low order.
Read each block by radix.md and send each digit
in $b$ bits. A canonical component uses ordinary
Gray order and sends all $b+1$ bits per coefficient.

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

## Recovering the input label in the same round

For a Mersenne target, determine its public original
block, chunk, region and block position within its
chunk. The input label is in that position of one
of the $K$ possible region rows. The desired row
index consists of $H$ bits. Request all $H$ index
bits and the $b$ bits of that position in every one
of the $K$ rows by separate auxiliary PIR queries.
These positions are public functions of the target and
layout; none depend on the index value returned later.
Use exactly $q_{\rm aux}=H+2RK$ auxiliary requests
whenever $m\ge2$. Pad the unused positions with the
first metadata bit. If the target uses no input
label, make all these requests for that same dummy
bit. Each auxiliary invocation has independent fresh
client masks. If $m\le1$, no auxiliary querying
is needed beyond the direct convention above.
The client selects the recovered label via the
recovered row index and inverts the deleted-label
rank, then selects the requested bit. This proves
correctness on every primary and auxiliary mask.
The only requests are vectors concatenated in the
initial messages, with no feedback or further access.

For each role separately the primary mask share is
uniform. That role's auxiliary query shares have the
same distribution for every auxiliary target.
Fresh independent randomness and the public invocation
count make the entire local query distribution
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

Consequently $m=O(n/(b_0 2^{b_0}))$, and also
$m\ge n/2^{O(r)}$ because the first component
alone has that many input-label chunks
and each costs at least one bit. The auxiliary
length parameter $\ell_m$ is therefore
$\ell-O(r)$, in particular between $\ell/2$
and $\ell$ for large $n$. Its iteration count
starting from $\ell_m$ is between $j_0-1$ and
$j_0$, since
$\lceil\log_2\ell\rceil\le\ell/2\le\ell_m$.
Thus $r_{\rm aux}\ge r_0-1\ge r/2-1$, so the
auxiliary excess above $m$ is
$O(m/(r_{\rm aux}2^{r_{\rm aux}}))$ and is
$o(m\log_2r/r)$. Adding the packed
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
The total number of retrieved primary digits is at
most $A+2^{p-d}\le M^\theta(\kappa z'+1/z')$, and
$\sqrt{1/(2\kappa)}\le z'<2\sqrt{1/(2\kappa)}$
by the integer dimension bracket. Endpoint convexity
gives coefficient $(3/\sqrt2)\sqrt{\kappa}$.
On a Mersenne component the requested blocks
cost at most $(5/4)b+O(\log b)$ persistent bit
probes per retrieved digit and send $b$ bits each. A canonical component uses at
most $b+1$ probes and bits sent per digit. At
sufficiently large $n$, the first component is
Mersenne and the remaining true length is below
$n/b_0$. The sum of the $\theta$ powers of true
remaining component lengths is at most
$(n/b_0)^\theta/(1-b_0^{-\theta})$. Their widths
are below $2b_0$ and all probes per digit are
$O(b_0)$, so their contribution is lower order
relative to $n^\theta b_0^\xi$. The suffix is
$O(b_0)$ bits. The primary upload is $2w\le2\ell$.

By input-palette.md, $K\le4(\lambda+1)2^{r/2}$
and $q_{\rm aux}\le2^{r/2}\operatorname{poly}(r)$.
The auxiliary per-invocation probes and communication
are $O(m^\theta r_{\rm aux}^\xi)$, including all
its mask bits, by auxiliary.md and the equivalence
of auxiliary actual and base widths. Here
$r_{\rm aux}=O(r)$ and
$m=O(n/(b_0 2^{b_0}))$. Thus the sum over all
auxiliary requests is $o(n^\theta b_0^\xi)$, since
$2^{-(\theta-1/2)r}$ absorbs every polynomial in $r$.
Thus the first-width leading limits are $10/\sqrt6$
for $T$ and $8/\sqrt6$ for $C$. The uniform leading
limits on $n^\theta r_0^\xi$ are $20/\sqrt{18}$
and $16/\sqrt{18}$ by $b_0<2(r_0+1)$.
Squaring verifies the four strict constants, using
$409^2\cdot6>100\cdot10000$,
$118^2\cdot18>400\cdot625$,
$327^2\cdot6>64\cdot10000$ and
$189^2\cdot18>256\cdot2500$.

Generate primary code and list geometry using
charged exact integer arithmetic. Generate the repeated
raw volume in Gray order and deduplicate it by a constant
number of radix passes on $\lfloor p/4\rfloor$ bits,
using paid $O(\ell)$ work per offset, address and
transfer and initializing at most $O(2^{p/4})$ buckets.
The puncture and reconstruction can locate needed
raw positions by binary search at total
$2^d\operatorname{poly}(\ell)$ cost. The spectral basis
uses elimination and Gray enumeration. Each requested
record, offset, packed decode, character contribution
and transfer costs $O(\ell)$, via radix.md and
addresses.md. Client ring normalization and forming
all public queries and target coordinates are included.
The geometric sums give the primary online work
$O((n/b_0)^\theta\ell)$, since the extra
$2^{2d}\operatorname{poly}(\ell)$ code generation and
bucket counts have smaller exponents. Auxiliary work
is at most $q_{\rm aux}O(m^\theta\ell)$, plus the
public bit-index plans and selecting the actual label.
It is lower order by the same exponential factor
$2^{-(\theta-1/2)r}$, since $\ell_m=\Theta(\ell)$. Setup.md charges input
markup, both transforms and repackings, plus the
single shared metadata preprocessing. This proves
all six envelopes jointly on the same layout.

## Relation to earlier work

The input rank map, one-round auxiliary label recovery
and cancellation between radix space and label metadata
follow the earlier three-digit Mersenne construction.
That construction reads a whole successor field for each
requested digit. This layout uses a carrier remainder
divisible into a public low-bit part and a high part,
so recovering the next spill skips the low part entirely.
Three zero coordinates in the punctured-flat geometry
then make each role's requests unions of aligned
eight-digit blocks. One paid batch of up to three field accesses supplies all eight
digits and shares the globally addressed spill access.
The price is the explicit raw-moment factor $64/27$
and the accompanying communication coefficient.
The charged bit-probe and state analyses are separate
from the word-RAM statement of the DPT representation.


Using the same iterated logarithm in the main
and auxiliary width choices allows the auxiliary
state to preserve the input-label cancellation at
a much smaller record width. The input deck is
sized in that width, with $\Theta(r^2)$ inverse
block density and an auxiliary multiplicity
subleading on the resulting narrower probe scale.
Compared with earlier iterated-width output
palettes, the storage excess on the same width
scale is $O(n\log_2 r/(r^2 2^r))$, keeping explicit
joint probe, communication and work bounds.
