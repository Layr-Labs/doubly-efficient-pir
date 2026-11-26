# Two-server PIR with wide Mersenne batches and charged local decoding

Set $\theta=(\log_2 3)/2$, $\xi=1-\theta$,
$\ell=\lceil\log_2(n+1)\rceil$ and $u=\lfloor\log_2\ell\rfloor$.
Let $r_0=3\lceil\log_2\ell\rceil$. Define $M_0$ as the
largest power of two satisfying $(r_0+1)M_0\le n$.
If none exists put $b_0=r_0+1$ and use the raw-only
branch. Otherwise put $b_0=\lfloor n/M_0\rfloor$.
Let $R=b_0$, $r=b_0-1$ and
$v=\max(1,\lfloor u^{1/8}\rfloor)$, evaluated by exact
integer powers. Define the public rational allowance
\[
 \sigma(n)=\frac{n}{r2^r}
   \min\left(\frac1{100v},\frac{9\lceil\log_2(u+1)\rceil}{u}\right).
\]
Let $\Lambda=\lceil\log_2(R+1)\rceil$. Choose
$B_{\rm batch}=2^h$ as the largest power with
$R\Lambda B_{\rm batch}\le\ell$, or one if there
is none. Set $W=R B_{\rm batch}$. This is one uniform stateless two-server
PIR with one round, exact correctness on every randomness
branch and perfect complete-view privacy. At every $n\ge2$,
simultaneously,
\[
 S(n)\le n+\sigma(n),\qquad
 S_{\rm total}(n)\le 2n+\sigma(n).
\]
For all sufficiently large $n$, both $T(n)$ and $C(n)$
are strictly below
\[
 \frac{213}{100} n^\theta W^\xi,\qquad
 \frac{49}{20} n^\theta(r_0 B_{\rm batch})^\xi.
\]
Deterministic charged setup is
$O(n\log_2 n/\log_2\log_2 n)$. Both online actors take
$O((n/W)^\theta\ell)$ charged bit operations. Since
$W=\Theta(\ell/\Lambda)$ and
$\Lambda=\Theta(\log\log\ell)$, this is
$O(n^\theta\ell^\xi(\log\log\ell)^\theta)$.
The probe and communication scales are
$O(n^\theta\ell^\xi/(\log\log\ell)^\xi)$.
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
guards pass, $3\le h\le2b\le p$, $p-h\ge5$ and
$b B_{\rm batch}+4b\le \ell$.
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

For a Mersenne component let $s=p-h$, and for a
canonical component let $s=p$. Call $s$ the queried
width. The Mersenne code is defined only on the high
$s$ coordinates. Set the least nonnegative integer
$d$ satisfying $2\cdot4^d3^s\ge4^s$ and choose a
deterministic $d$ by $s$ binary generator by
conditional expectation. For each nonzero message
$v$ write $c(v)$ for its codeword. Define
\[
 E=\bigcup_{v\ne0}\{a:a\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{s-\operatorname{wt}(c(v))}.
\]
Independent uniform columns give expectation
$(2^d-1)(3/2)^s$ for $A$. Choose the least
conditional minimizer at each step, computing
remaining expectations using $3/2$ per uniform
column. This takes $2^{2d}\operatorname{poly}(\ell)$
bit operations. Thus $|E|\le A\le(2^d-1)(3/2)^s<2^s$
by $s\ge5$ and $2^{d-\xi s}<\sqrt2$.
The inequality excludes a kernel message, which
would contribute $2^s$ by itself.

Let $w$ be the largest queried width or zero.
For an ordinary target let $i$ be its local ordinal.
Use the high $s$ bits of $i$ as the client shift if
the target is Mersenne, and the full $s=p$ bits
otherwise. Zero-extend the shift to $w$ bits.
For a suffix target use shift zero. Sample one uniform
$w$-bit word and give it to role zero, and give the
word XOR the shift to role one. Each component uses
the low $s$ bits of the appropriate role's word.
The received high shares $x,y$ at the target
component sum to the target high ordinal. The
target's low $h$ bits in a packed component are
known to the client and never used to choose either
query word.

Role zero enumerates the offsets in sorted order
$E$, reading the group at $x+a$ for each $a\in E$.
In a Mersenne component a group consists of all
$B_{\rm batch}$ consecutive low slots for that high
ordinal. Read the full batch by radix.md and send
its $b$-bit digits in increasing low order. A
canonical component returns its single raw digit for
each offset, and role zero also sends the raw suffix.

Role one computes the high direction space
$L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$. On a rank
drop send nothing for that component. Otherwise
enumerate $L_y^\perp$ in a fixed Gray basis order.
In the Mersenne case the full direction space on
the physical cube is $L_y\times\{0\}$; for each
enumerated high frequency read all low-frequency
coefficients by radix.md and send $b$ bits per
coefficient in natural low order. In the canonical
case send all $b+1$ bits of each returned frequency.

In the target component a rank drop implies
$y\in E$ because some nonzero codeword vanishes on
the mask, and role zero returns the target group.
Otherwise let $\widetilde L=L_y\times\{0\}$ for a
Mersenne target and $\widetilde L=L_y$ in canonical
mode. With $i$ the full record index and $f$ the
ring digit array, the unnormalized physical Walsh
transform satisfies
\[
 \sum_{a\in\widetilde L} f(i+a)
  =2^{d-p}\sum_{z\in\widetilde L^\perp}
                  (-1)^{\langle i,z\rangle}\widehat f(z).
\]
This is character orthogonality on the flat, with
division possible over the odd ring. For every
nonzero $v$, the other point in direction
$y\odot c(v)$ at the target low slot is in the raw
reply, since its high offset from $x$ is
$y\odot(1+c(v))\in E$. These points are distinct
at full rank. Subtract their digits from the sum.
The result is the original ring digit at the target
slot on every branch.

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
  M\delta_b+(8+o(1))M2^{-b}\frac{\log_2 u}{u},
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
than $n\log_2 u/(r2^r u)$, as $b\ge R\ge3u$.
The Mersenne terms satisfy
$\sum M2^{-b}\le n/(R2^R)< n/(2r2^r)$.
Thus the excess in the sum of the two public state
bounds is at most $(8+o(1))n\log_2 u/(r2^r u)$,
and the per-role excess has coefficient at most
$4+o(1)$ on the same scale. Both eventually fit under
$9n\lceil\log_2(u+1)\rceil/(r2^r u)$, and also under
$n/(100r2^r v)$ because $v\le u^{1/8}$.
This proves passage of both public size tests.
The all-raw fallback therefore occurs at only
finitely many $n$. It enforces the caps directly
at any length where used.

## Joint probes, communication and bit work

For a component put $x_*=2^{d-\xi s}$.
The number of queried groups is bounded by
$A+2^{s-d}\le2^{\theta s}(x_*+1/x_*)$.
With $1/\sqrt2\le x_*<\sqrt2$, convexity bounds
the coefficient by $3/\sqrt2$. A Mersenne batch
uses at most $b B_{\rm batch}+4b$ persistent probes
and sends $b B_{\rm batch}$ bits. The first component
therefore contributes at most $(3/\sqrt2+o(1))
n^\theta W^\xi$ probes and reply bits. Indeed
$B_{\rm batch}$ tends to infinity, and
$b_0 B_{\rm batch}(M_0/B_{\rm batch})^\theta
=(b_0 M_0)^\theta W^\xi$.
At each later Mersenne component the effective width
is below $2W$ and the remaining true length is below
$n/b_0$, decreasing thereafter by at least a factor
$b_0$. Its total tail contribution is
$o(n^\theta W^\xi)$. Eventually all canonical
$p<\lceil\ell/2\rceil$ and their distinct powers give
only $O(b_0 n^{\theta/2})$ probes and bits. Query
words add at most $2\ell$ primary bits and the
suffix costs $O(b_0)$.

The auxiliary input has $m=O(n/(b_0 2^{b_0}))$
bits and the public $q_{\rm aux}$ is at most
$\ell^{1/2}\operatorname{poly}(\log\ell)$ by
input-palette.md. All auxiliary probes and
communication are $O(q_{\rm aux}m^\theta\ell^\xi)$,
including uploads, by auxiliary.md. This is
$o(n^\theta b_0^\xi)$ since $1/2+\xi<3\theta$
and $2^{b_0}\ge\ell^3$, hence also
$o(n^\theta W^\xi)$. The first-width limiting
coefficient is $3/\sqrt2<213/100$.
Since $b_0<2(r_0+1)$, the uniform leading
coefficient on $n^\theta(r_0 B_{\rm batch})^\xi$
is $\sqrt6<49/20$. Exact comparisons are
$45000<45369$ and $2400<2401$.

Regenerate primary code and list geometry by
exact integer operations on the queried widths.
Generate the repeated high erasures by Gray
walk and deduplicate with a constant number of
radix passes on $\lfloor s/4\rfloor$ bits. The
list construction costs $O((A+2^{s/4})\ell)$
including all temporaries and addresses. A
client lookup of each needed puncture in sorted
order is charged by binary search, of total
$2^d\operatorname{poly}(\ell)$ bit work. Form
annihilator lists by elimination and Gray walk.
Both actors charge $O(\ell)$ per full primary
batch, including its global address, transfers,
decoded fields and local indexing by radix.md.
To compute one target low slot, the client
computes its high character sign once for
each received high group and combines it
with the low signs computed on at most $h$
bits each. It uses canonical ring additions of
$O(b)$ work per digit and short local indices.
For the raw puncture select only the intended
low digit after locating its high group.
These local actions cost $O(B_{\rm batch}(b+h+
\log\ell))=O(\ell)$ per batch by the size guard.
All normalization, query masks and metadata
target planning cost polynomial work in $\ell$
per component plus the stated auxiliary work.

The total high group count across Mersenne
components is $O((n/W)^\theta)$ by strict
geometric decreases in physical powers.
The remaining canonical components use
$O(n^{\theta/2}\ell)$ work for their records.
Public code generation, buckets, and correction
lookups are subleading because $2\xi<\theta$.
Auxiliary online work is
$O(q_{\rm aux}m^\theta\ell)=o((n/W)^\theta\ell)$
since $W\le\ell$ and $1/2+\theta<3\theta$.
This proves $O((n/W)^\theta\ell)$ on both actors.
Setup.md charges every intermediate primary
and auxiliary preprocessing action.

## Relation to earlier work

The explicit packed radix data structure is based
on the DPT information-carrier construction and
the earlier short-spill Mersenne proof. Whereas that
proof aligns exactly eight digits, this protocol
makes large batches into the records of its
punctured-flat geometry, so each charged global
access supplies many consecutive digits. The
smaller high geometry keeps all raw and spectral
requests at these batch boundaries. The low digits
are decoded by paid temporary short-field tables.
This changes the joint probe and online work scales
while preserving the tighter label-state allowance.
