# Full-cube refinements and additional comparisons

Sections and equation numbers referenced here are in proof.md.
This file completes the protocol and bounds stated in that
document.

## 1. A second degree cancellation

First determine the full public plan from Sections 9 and 10
of proof.md, with their original exact counts. If it uses the
fallback of Section 8, keep that fallback. Within a chosen
direct plan, consider a block of dimension $d=4k$. Use the
interpolation systems and the four kernels of Section 10.
The kernel $p_{1,1}$ actually has binomial degree at most
$k-2$, so reduce its complemented offset list in role 1 to
that radius. For a negative radius the list is empty.

Here is the exact coefficient calculation, including the
rings in which some odd integers are not units. The
forward-difference systems defined in Section 10 can be
solved first over $\mathbb Z[1/2]$, since the matrices
are triangular after forward differences with powers of
four on the diagonal. The results reduce to the prescribed
solutions in every $R_w$. Compute their top two coefficients
over $\mathbb Q$ and then use the identities over
$\mathbb Z[1/2]$ before reduction.

If $k\ge1$, the polynomial $h_l$ for $l=1,2,3$ has roots
$l,l+4,\ldots,l+4(k-1)$, and $h_0$ has roots
$4,8,\ldots,4k$. In this calculation write $l'=l$ for
$l=1,2,3$ and $l'=4$ for $l=0$. The common coefficient
of $\binom vk$ is $A=(-1)^k4^{-k}$. The coefficient
of $v^{k-1}$ in the ordinary product representation is
$-A(kl'+2k(k-1))/k!$. The term $A\binom vk$ contributes
$-Ak(k-1)/(2k!)$, and the binomial term of index $k-1$
contributes its coefficient divided by $(k-1)!$.
Subtracting gives the coefficient of $\binom v{k-1}$
in $h_l$ as
$$
A\left(-l'-\tfrac32(k-1)\right).
$$
All the quantities in this last equality lie in
$\mathbb Z[1/2]$. In the signed combination for $p_{1,1}$
the signs at $l=0,1,2,3$ are $(+,+,-,-)$. Their sum is
zero and the signed sum of the $l'$ values is
$4+1-2-3=0$. Thus both indices $k$ and $k-1$ vanish.
For $k=0$ the four constants are all one, so $p_{1,1}=0$
also in this case.

The same coefficient identity (13) continues to hold
with the pruned offset list, since only coefficients with
zero contribution were removed. All retained header
and payload reads use the same addresses as before. The
state lengths, charged work, and complete one-server privacy follow
just as in Section 10. On large $d=4k$ blocks, the
payload count relative to the Section 10 block is
$$
\frac{K(d,k)+2K(d,k-1)+K(d,k-2)}
     {K(d,k)+3K(d,k-1)}
=\frac89+o(1).
$$
This uses the consecutive top-layer ratio near one quarter
and the same limiting top-layer multiplier for each ball.
The ratio relative to the symmetric Section 9 block on
these dimensions is $2/3+o(1)$.

## 2. Recoding part of the direct plan's raw suffix

The following extra choice is made only when Section 9
selects the direct plan. Keep its main preprocessing
exactly as before, with the shortened offsets of Section
10 and Section 1 of this file. Its original raw suffix
length is $t'$. Set
$$
a=\min\{\lfloor 7t'/8\rfloor,\,t'-2G'-4\},\qquad u=t'-a.
$$
The second term leaves enough raw bits to fund the existing
main headers. If $a<2$, keep this suffix in its original layout. Otherwise
test a second layout using the first $a$ raw bits as a
separate binary database for the indexed protocol of
Sections 1 through 6 of proof.md at size $a$. Compute
that protocol's own parameters at size $a$,
including its own internal raw suffix. Split the last
$u$ bits of the original suffix into $u_0=\lceil u/2\rceil$
and $u_1=\lfloor u/2\rfloor$, and keep each interval directly.

Let $S_{a,j}$ be role $j$'s exact state length for the
indexed protocol at size $a$. Let $\widehat T_a$ be its
public probe upper count from Section 6 and $C_a$ its exact
communication. Test that in each role
$$
wN'+G'+S_{a,j}+u_j\le n-1.
$$
Also require $\widehat T_a<a$ and $C_a\le a$. All
comparisons are exact and public. If any fails, keep the
original raw split and the offset pruning from this file.
If they pass, the complete new state has its original
main transforms first, then its full indexed state
for $a$ bits, then its $u_j$-bit raw interval. Its
exact per-role lengths are the displayed left-hand
expressions and its aggregate is their sum. Its
main probes and communication are unchanged from the
pruned direct scheme. The total suffix probe upper
count is now $\widehat T_a+u$ and its communication
is exactly $C_a+u$. Thus both totals are pointwise
at most the preceding protocol's actual counts, and
the exact universal $n-1$ cap holds. The new actual state
lengths in the recoded branch can exceed the preceding
direct lengths at that same size.

A target in the main prefix or the raw $u$-bit tail is
routed as before. A target in the first $a$ bits of the
original raw suffix is routed to its corresponding index
in the new indexed database. For inactive main blocks
use their standard dummy labels. If the indexed database
is inactive use its first valid index as its dummy target.
Take fresh independent masks everywhere, including for
the added indexed component. Each role receives the
same product-uniform marginal query law for every original
target, and all accessed values, addresses, calculations
and replies are deterministic functions of the role's
state and its own query. This establishes complete
one-server view privacy. Reconstruct via the correct
component decoder or final raw reply. There are exactly
two simultaneous query messages and two replies, using
the explicit public offsets, and no persistent client
information.

The parameter tests are polynomial in $m$. Splitting
and addressing the input takes $O(nm)$ bit work.
The new smaller indexed encoding has
$O(a\log_2 a)$ setup cost and uses addresses of size
$O(m)$ after its base within the complete state is
included. The main setup, raw encoding and all transient
charges continue to fit $O(nm)$. The two extra indexed
subprotocol replies use $O(\operatorname{poly}(m)+m\widehat T_a)$
online bit work including global addresses, as do the
client operations for that component. Together with
the main pruning and fixed raw segment, all server and
client work bounds in proof.md remain valid.

## 3. Uniform eventual improvement

For all large sizes the direct plan of Section 9 is
selected. In its parameters,
$$
t'=(1/64+o(1))wQ'_0,\quad G'=o(t'),\quad
wQ'_0=\Theta\!\left(n^H(\log_2 n)^{1/2-H}\right).
$$
These equalities use the exact formula for the reserve,
$G_0=o(wQ'_0)$, and the incomplete-record remainder
smaller than $w$ from Section 9. The predecessor before
the changes in this file has actual probes and
communication at most $(2+1/64+o(1))wQ'_0$ by that
section and Section 10. Its fixed raw suffix is read and
returned in full. At size $a$ the indexed protocol
uses at most $a-1$ state bits per role,
and $\widehat T_a,C_a=O(a^H(\log_2 a)^{1/2-H})=o(t')$.
The upper bound on $\widehat T_a$ follows from the
explicit counts of Section 6. The first term in the minimum defines $a$ for all
large $n$ because $G'=o(t')$. Thus $u=t'/8+O(1)$
and the new lengths are at most
$$
wN'+G'+a+\lceil u/2\rceil
=n-\lfloor u/2\rfloor+G'
\le n-1
$$
eventually. Hence all exact tests pass for large $n$.

Relative to the preceding actual costs, the old raw
suffix has at least a $1/129+o(1)$ share, and recoding
saves $(7/8+o(1))t'$ reads and communicated bits.
The main lists may already have been shortened. Thus
the final actual worst-case probes and communication are
both at most $1-1/160$ times their preceding counts for
all sufficiently large $n$, since $7/(8\cdot129)>1/160$.
This is a comparison under the common universal cap.
The main and raw counts retain the same direct probe
order as previously, since the largest main block keeps
a fixed fraction of its payload. Each recoded state uses
$a-\Theta(\widehat T_a)$ bits in the indexed component,
by the state saving order and actual count equivalence
of Section 6. Its overall saving below $n$ is therefore
$\Theta(t')$: the fixed $u$-interval split leaves
$\Theta(t')$ bits of state spare after paying $G'=o(t')$,
and the subprotocol's own saving is $o(t')$.
The earlier order of per-role saving, the exact $n-1$
cap and all six declared envelopes hold jointly.
