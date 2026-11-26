# Public recursive partition and one pair of masks

Apply the following selector to the nonempty suffix after
the reserved prefix in proof.md, and recursively to a
remaining length $s$ and its consecutive range of true bits. A power uses the full or raw-only layout in proof.md,
with the optional balanced-block rate guard below. For a nonpower, let $N=2^m$ enclose $s$
and put $u=s/N$.

- If $u<1151/2000$, take a full power component of size
  $N/2$ (or raw-only if small) and apply this selector to
  the remaining length.
- If $3/4<u\le25/32$, take a full three-bit component of
  length $3N/4$ and apply this selector to the remaining
  length. Its physical size is $M=N/4=2^p$. Here $N\ge32$
  since the fringe has width $N/32$ and contains an integer
  strictly above $3N/4$, so $p\ge3$.
- Otherwise try the applicable single components in
  balanced.md. Choose the passing one of least public
  probe bound, with a fixed public tie order. If none
  passes, use the ordinary pure binary partition for $s$.

The full three-bit component has odd modulus $9$.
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

For any full ordinary component try the balanced-block layout in block-slots.md,
using both $b=1$ and $b=2$ for a power $s>32$.
The one-bit option has $M=s$ and $Q=3$.
Let $\kappa=100001/100000$ and use $W_b$ from
block-slots.md. Take $d$ the least nonnegative integer
with $4^d3^p\ge(W_b/(2b\kappa))4^p$.
Construct the unrestricted code with the combined
moment objective in balanced.md. Use the same $k$,
$B=2^k$ and hash-row construction. On full components
only the tags use the hash rows; take $J=I$ for both
raw and Walsh logical order. The exact public guards
are $d\ge1$, $A^-<M$, $k\le p-d$, $2^{k-1}A^+<M$,
and $H_b=(b+1)B\le s$, with $R=2^{p-d}$.
Also require the exact guard
$V^2<(26077/10000)^2 3^t$ for a power $2^t$,
or $V^2<(11/5)^2 3^m$ for a full three-bit
prefix of $3N/4$ with $N=2^m$, using
$V=bA^-+W_bR+H_b$. Choose a passing option of least
bound, using a public tie order, or the unseeded layout
if none passes. Only the selected component is materialized.

For a power the continuous balancing center is
$\chi_b=\xi p+\tfrac12\log_2(W_b/(b\kappa))$.
Eventually $d=\lceil\chi_b-1/2\rceil$ and its normalized
cost before the header is at most
$M^\theta(b\kappa x+W_b/x)$ for $x=2^{d-\xi p}$,
with rounding factor $(2^{d-\chi_b}+2^{\chi_b-d})/2$
over the continuous minimum.
For the two options $p=t,t-1$ respectively.
Their center separation $\Delta=\chi_1-\chi_2$ satisfies
$2^{2\Delta}=8W_1/(3W_2)$, between $2^{8889/10000}$
and two by 10000th powers. Thus the consecutive gaps
between their integer translates are at most $11111/20000$.
The closed intervals of radii $1999/10000$ and $7113/20000$
about the one- and two-bit translates cover the line,
since the endpoints alternate and the radii sum to
$11111/20000$. At least one center is therefore within its
radius of an integer. Their squared continuous
coefficients on $s^\theta$ are $4W_1\kappa$ and
$(8/3)W_2\kappa$. At the two radii, respectively,
use upper bounds $r=11486188/10000000$ and $12795620/10000000$
on the powers of two, as checked by 20000th powers.
Each squared continuous coefficient multiplied by
$((r+1/r)/2)^2$ is strictly below $(26077/10000)^2$.
This is an exact rational square comparison.
Because $H_b=O(p)=o(M^\theta)$ this proves eventual full
power eligibility. The other guards hold eventually
by the moment and hash estimates in balanced.md and the
linear-in-$p$ header size.

For a full three-bit prefix the bracket for $x$
from the ceiling choice is between
$\sqrt{W_3/(6\kappa)}$ and twice that value.
The normalized coefficient on $N^\theta$ is therefore
at most $\sqrt{(3/2)W_3\kappa}$ by evaluating the
two endpoints of the convex cost. Its square is below
$(11/5)^2$, leaving strict room for $H_b$, and all
other guards hold eventually here as well.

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

Let $C_*=58319/20000$. In the low recursive branch
the leading fraction $v=1/(2u)$ is at least $1000/1151$.
The normalized bound
$(26077/10000)v^\theta+C_*(1-v)^\theta$
decreases for $v\ge1/2$. At $1000/1151$ it is strictly below
\[
 (26077/10000)(894549/1000000)
       +C_*(199998/1000000)<C_*.
\]
The rational powers follow from $\theta>1981/2500$,
since $3^{1250}>2^{1981}$, by comparing 1981st and
2500th powers at the endpoint.

In the high fringe the leading prefix uses at most
$(11/5)N^\theta$ once the full balanced-block guard is eligible.
For $u\in(3/4,25/32]$ the residual length fraction on
the enclosing scale is $u-3/4$. The function
$C_*[(u-3/4)^\theta-u^\theta]$ increases in $u$ by
monotonicity of $\theta u^{\theta-1}$.
At $u=25/32$ the residual power is $1/\sqrt{3^5}<13/200$,
and $u^\theta\ge u^{317/400}>41/50$ by rational
power comparison. The exact inequality
$(11/5)+C_*(13/200)<C_*(41/50)$ closes the fringe recurrence.

For padded cases balanced.md proves that a candidate
eventually passes and the selected price is at most
$C_*s^\theta$ exactly. Choose a constant allowance for
the finitely many smaller lengths where asymptotic
eligibility has not begun. Each recursive step adds
this allowance at most once, in its residual call.
Together with the full power base case, induction
bounds the main suffix by $C_*s^\theta+O(1)$.
Adding the reserved prefix of length $O(\ell^2)$
from proof.md yields $T<2.916 n^\theta$ eventually.

Every ordinary component stores exactly $(b+1)M$ Walsh
bits, even in the unseeded fallback. Relative to the
true length this is at most two for powers, $4/3$ for
a full three-bit prefix, and at most two for a padded
layout as shown in balanced.md. Raw-only parts have no
Walsh bits. Hence the Walsh role has at most $2(n-a)$
persistent bits. The raw role has $n+H$, where
$H=\sum H_b$ over selected shifted components.
Each component is guarded by $H_b\le s$, so $H\le n-a$
and the raw role uses at most $2n$.
For $a<n$ there are at most $\ell$ components with
headers. An ordinary recursion step consumes the leading
scale and the residual lies below the leading length,
the pure suffix uses distinct smaller powers, and the
padded choice ends recursion. Every header has
$H_b=(b+1)B<6\cdot2^{25}p<2^{28}\ell$.
Thus $H\le2^{28}\ell^2=a$. When $a=n$ no component
has a header. The aggregate is at most
$n+H+2(n-a)\le3n$ at every length.

Across recursive steps the remaining length decays
geometrically. Their public trial and transform costs,
and the subsequent pure size sum, preserve the
stated joint setup and online envelopes. The extra
reserved bit does not change their communication order.
