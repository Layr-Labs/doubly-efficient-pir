# Two-server PIR with Mersenne packing and input missing labels

Set $\theta=(\log_2 3)/2$, $\xi=1-\theta$,
$\ell=\lceil\log_2(n+1)\rceil$ and $u=\lfloor\log_2\ell\rfloor$.
Let $r_0=3\lceil\log_2\ell\rceil$. Define $M_0$ as the
largest power of two satisfying $(r_0+1)M_0\le n$.
If none exists put $b_0=r_0+1$ and use the raw-only
branch. Otherwise put $b_0=\lfloor n/M_0\rfloor$.
Let $R=b_0$, $r=b_0-1$ and
$v=\max(1,\lfloor u^{1/8}\rfloor)$, evaluated by exact
integer powers. This is one uniform stateless two-server
PIR with one round, exact correctness on every randomness
branch and perfect complete-view privacy. At every $n\ge2$,
simultaneously,
\[
 S(n)\le n+\frac{n}{100r2^r v},\qquad
 S_{\rm total}(n)\le 2n+\frac{n}{100r2^r v}.
\]
For all sufficiently large $n$,
\[
 \begin{aligned}
 T(n)&<13n^\theta b_0^\xi,\quad
       T(n)<(147/10)n^\theta r_0^\xi,\\
 C(n)&<(213/100)n^\theta b_0^\xi,\quad
       C(n)<(49/20)n^\theta r_0^\xi.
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
$r_0\le r\le2r_0$ and all widths are $O(\log\ell)$.

For an ordinary component with $p\ge\lceil\ell/2\rceil$,
try the Mersenne branch if the public input-palette.md
guards pass and $p\ge 2b$. An explicit public guarantee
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
  m+\frac{361m}{500r_{\rm aux}2^{r_{\rm aux}}},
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

For each ordinary component choose the least
nonnegative integer $d$ with $2\cdot4^d3^p\ge4^p$.
Choose a deterministic $d$ by $p$ binary generator
matrix by conditional expectation. For each nonzero
$v$ in $\mathbb F_2^d$, denote its codeword by $c(v)$.
Put
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\operatorname{wt}(c(v))},
\]
where $\odot$ denotes coordinatewise multiplication.
Under independent uniform generator columns the
expectation of $A$ is $(2^d-1)(3/2)^p$.
At each column choose the least minimizer of the
remaining expectation, computing it over all $2^d-1$
messages using the current partial weights and a
factor $3/2$ per remaining column. The work is
$2^{2d}\operatorname{poly}(p)$ bit operations.
Thus $|E|\le A\le(2^d-1)(3/2)^p<M$, since
$2^{d-\xi p}<\sqrt2$ and $M^\xi\ge(2/\sqrt3)^5>\sqrt2$.
A kernel message would contribute $M$, so the code
has full rank. All ordinary $p$ are at least five.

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
The packed component decodes each requested ring digit
by the two-field reading of radix.md and returns it in
exactly $b$ bits. Role one uses its local mask $y$ to
form the subspace $L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$.
If the dimension drops below $d$, return nothing for
that component. Otherwise read and return all
Walsh coefficients on $L_y^\perp$ in canonical Gray
basis order, decoding each packed one by radix.md
and sending $b$ bits. In a canonical component send
the whole $b+1$ bits per returned coefficient.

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
$M(b-\delta_b)+O(M2^{-3b/2})$ each by radix.md.
The exact palette length on the same component is
\[
  M\delta_b+O(M2^{-b} u^{-1/4}),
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
$m\ge n/\operatorname{poly}(\ell)$ because the first
component alone has that many input-label chunks
and each costs at least one bit. The auxiliary $\ell$
parameter is therefore $\Theta(\ell)$. The excess
above $m$ in its stated state cap is
$O(m/\ell^3)$ by auxiliary.md. Adding the packed
arrays and the auxiliary upper bounds cancels the
sum of $M\delta_b$ terms. Canonical extras, packing
rounding, and auxiliary overhead are lower order
than $n u^{-1/4}/(r2^r)$. Each per-role public bound
is at most $n+O(n u^{-1/4}/(r2^r))$, and the sum
is at most $2n+O(n u^{-1/4}/(r2^r))$. Because
$u\to\infty$ and $v\le u^{1/8}$, the error fits
inside the stricter stated cap for both tests.
The all-raw fallback therefore occurs at only
finitely many $n$. It enforces the caps directly
at any length where used.

## Joint probes, communication and bit work

Put $z'=2^{d-\xi p}$ for a component.
The total number of retrieved primary digits is at
most $A+2^{p-d}\le M^\theta(z'+1/z')$, and
$1/\sqrt2\le z'<\sqrt2$ by the integer dimension
bracket. Endpoint convexity gives a coefficient at
most $3/\sqrt2$. On a Mersenne component every digit
uses at most $6b+2$ persistent bit probes but sends
exactly $b$ bits. A canonical component uses at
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

By input-palette.md, $K\le4(\lambda+1)\ell^{1/8}$
and $q_{\rm aux}\le\ell^{1/8}\operatorname{poly}(\log\ell)$.
The auxiliary per-invocation probes and communication
are $O(m^\theta(\log_2 m)^\xi)$, including all its masks,
by its first-width estimate. The same argument applies
including any fixed finite lengths by enlarging the
constant. Substituting
$m=O(n/(b_0 2^{b_0}))$ and $2^{b_0}\ge\ell^3$,
the sum over all auxiliary requests is
$o(n^\theta b_0^\xi)$, since $1/8+\xi<3\theta$.
Thus the first-width leading limits are $6(3/\sqrt2)$
for $T$ and $3/\sqrt2$ for $C$. The uniform leading
limits on $n^\theta r_0^\xi$ are $6\sqrt6$ and $\sqrt6$
by $b_0<2(r_0+1)$. Squaring verifies the strict stated
numeric bounds, including $162<169$ and
$216\cdot100<147^2$.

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
It is lower order as above. Setup.md charges input
markup, both transforms and repackings, plus the
single shared metadata preprocessing. This proves
all six envelopes jointly on the same layout.
