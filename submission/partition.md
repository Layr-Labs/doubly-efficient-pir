# Public recursive partition and one pair of masks

Apply the following selector to the nonempty suffix after
the reserved prefix in proof.md, and recursively to a
remaining length $s$ and its consecutive range of true bits. A power uses the full or raw-only layout in proof.md,
with the optional balanced-block rate guard below. For a nonpower, let $N=2^m$ enclose $s$
and put $u=s/N$.

- If $u<663/1000$, take a full power component of
  length $N/2$ and apply this selector to the remaining
  length.
- If $3/4<u<5/6$, take a full three-bit component
  of length $3N/4$ on $M=N/4$ records and continue with
  the residual. This fringe contains an integer true
  length only when $N\ge16$, so $p\ge2$. For $p<3$
  the whole leading component is served raw.
- Otherwise try the padded component prescribed in
  balanced.md. If it fails its exact guards, use a
  pure binary power partition for the remaining length.
  A power always uses the full two-bit or raw-only
  layout with its optional rate guard below.

A non-raw full three-bit component has odd modulus $9$.
For its ungrouped fallback store one four-bit residue
per coefficient. Use the pure code
construction with $d$ the least nonnegative integer
satisfying $3\cdot4^d3^p\ge2\cdot4^p$.
Then $x=2^{d-\xi p}$ lies between $\sqrt{2/3}$ and
$2\sqrt{2/3}$. The raw moment bound is less than $M$
since $(2/\sqrt3)^4>2\sqrt{2/3}$ for $p\ge4$.
At $p=3$ the chosen $d=1$ and the moment bound is
$(3/2)^3<8$. Thus every such fallback has full rank.
The full reply price is at most
$M^\theta(3x+4/x)\le\sqrt6\,N^\theta$
by convexity and evaluating both endpoints.
All full components use the identity logical order.

For any full ordinary component try the
balanced-block layout in block-slots.md with that
component's fixed label. For powers above 32 this
is $b=2$ and $M=s/2$. Let $\kappa=100001/100000$.
Use $W_b$ from block-slots.md and take the least
nonnegative $d$ with
$4^d3^p\ge(W_b/(2b\kappa))4^p$.
Use the unrestricted code with the combined moment
objective in balanced.md. On full components the
public hash rows serve only as frequency tags and
$J=I$. With $R=2^{p-d}$ and $H_b=(b+1)B$, require
$d\ge1$, $A^-<M$, $k\le p-d$, $2^{k-1}A^+<M$ and
$2H_b\le s$. Require the exact rate guard
$V^2<(671/250)^2 3^t$ for a power $2^t$,
or $V^2<(11/5)^2 3^m$ for the full three-bit
prefix of $3N/4$, using $V=bA^-+W_bR+H_b$.
Only the chosen layout is built. If the optional
layout fails, use the ordinary unshifted fallback.

The ceiling choice gives $x=2^{d-\xi p}$ between
$\sqrt{W_b/(2b\kappa)}$ and twice that value.
Eventually $A^-\le \kappa xM^\theta$ by
the moment bound in balanced.md. The convex
normalized cost $b\kappa x+W_b/x$ has equal
endpoint values $(3/\sqrt2)\sqrt{b\kappa W_b}$.
On powers the factor on $s^\theta$ is
$\sqrt{3\kappa W_2}$, whose square is below
$(671/250)^2$. On the full three-bit prefix the
factor on $N^\theta$ is $\sqrt{(3/2)\kappa W_3}$,
whose square is below $(11/5)^2$. The $O(p)$
headers are eventually absorbed by the strict margins.
The other guards hold eventually as in balanced.md.

The subproblem strictly shrinks, and in a recursive
step the full leading component covers more than
half the current length. There is at most one selected
padded component, since a padded selection ends the
recursion. The final pure suffix, if any, has distinct
power sizes. All selection and layout work depend
only on $n$, and only the chosen states are built.

## Query projections and legal dummy positions

Use logical record addresses in the shared query
projections. Let $h$ be the largest width of any
full component, or zero if there is none. If there
is no selected padded component let the common width
be $w=h$. Otherwise let its width be $p$, put
$h_0=\max(h,p-1)$ and $w=h_0+1$.
For full components use the low bits of the common
word of their respective widths. The padded component
takes the low $p-1$ bits followed by the extra bit
at position $h_0$, as its highest logical bit.
Each projection is surjective. A raw-only component
needs no projection. Without padding $w=h$ and $2^h\le n$.
With padding $p\le\lceil\log_2 n\rceil$, since the
component's enclosing power is at most the least
power covering the original length. If $n$ is not a
power, $h\le\lfloor\log_2 n\rfloor$ because every
full component has at most $n$ records. If $n$ is a
power, the nonempty reserved prefix leaves length
strictly below $n$, so $h\le\log_2 n-1$ (also when
$h=0$ since $n\ge2$). Either way
$w=\max(h+1,p)\le\lceil\log_2 n\rceil$.

For the requested true bit, choose the common shift
$a$ whose appropriate projection is its logical record
address, setting unspecified bits to zero. For a
raw-only target use $a=0$. In an inactive padded
component the extra bit is zero in this shift, so
its dummy position lies in the fully present lower
logical half. Indeed each allowed padded layout has
true occupancy at least half its physical capacity.
Full components have every record, so all other
dummy positions are valid. Sample a uniform common
word $R$ and send $R$ and $Y=R+a$ to the respective
roles. Translate the two projected words to physical
coordinates by the padded $J^{-1}$ there, or by the
identity in a full component. Their sum is the physical
target or dummy address by linearity. Both common
words are separately uniform, and the complete view
and every-mask correctness proofs follow component
by component. Concatenate all replies in public
component order, with lengths recoverable by the client.

## Direct rate and state sums

Let $C_*=7997/2500$. In the low recursive branch
the leading fraction $v=1/(2u)$ is at least $500/663$.
The normalized bound
$(671/250)v^\theta+C_*(1-v)^\theta$
decreases for $v\ge1/2$. At $500/663$ it is below
\[
 (671/250)(7996437/10000000)+
    C_*(3289805/10000000)<C_* .
\]
The rational powers follow from $\theta>1981/2500$,
equivalently $3^{1250}>2^{1981}$, by comparing 1981st
and 2500th powers at that endpoint.

In the high fringe the leading prefix uses at most
$(11/5)N^\theta$ once eligible. For $3/4<u<5/6$ the
function $C_*[(u-3/4)^\theta-u^\theta]$ increases
in $u$. At the right endpoint
$(1/12)^\theta<7/50$ and $(5/6)^\theta>173/200$.
These follow from the rational bounds on $\theta$
by exact power comparisons. Therefore the strict
inequality $(11/5)+C_*(7/50)<C_*(173/200)$ closes
the fringe estimate.

Balanced.md proves eventual selection with price
at most $C_*s^\theta$ in all padded ranges.
A constant accounts for the finitely many smaller
lengths on which the guards or full rates are not
yet applicable. In the low and high recursive cases
this allowance is added once in the residual call.
The full power and padded cases are terminal.
Induction gives $C_*s^\theta+O(1)$ on the suffix;
the reserved prefix costs $O(\ell^2)$.
As $C_*<3.199$, eventually $T<3.199n^\theta$.

The Walsh state is exactly $(b+1)M$ for each
ordinary component, including the unshifted ones.
This is at most $3s/2$ on powers, $4s/3$ on
a full three-bit prefix, and at most $3s/2$ on
the padded cases as shown in balanced.md.
Raw-only parts have no Walsh bits.
Thus the Walsh role stores at most $(3/2)(n-a)$.
For the raw role, its $n$ original bits and total
shift headers $H$ are charged. The guard
$2H_b\le s$ implies $H\le(n-a)/2$, so its state
is at most $3n/2$. There are at most $\ell$ ordinary
components with headers by the decreasing binary
scales and the unique final padded choice.
Every header has $H_b\le7B<7\cdot2^{25}p<2^{28}\ell$.
If $a<n$ this gives $H\le2^{28}\ell^2=a$.
If $a=n$ there are no headers. Therefore
$n+H+(3/2)(n-a)\le5n/2$ for every $n$.

Across recursive steps the remaining length decays
geometrically. Their public trial and transform costs,
and the subsequent pure size sum, preserve the
stated joint setup and online envelopes. The extra
reserved bit does not change their communication order.
