# Public recursive partition and one pair of masks

Apply the following selector to a length $s$ and its consecutive
range of true bits. A power uses the full or raw-only layout in proof.md,
with the optional fields.md rate guard below. For a nonpower, let $N=2^m$ enclose $s$
and put $u=s/N$.

- If $u<569/1000$, take a full power component of size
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

For any full ordinary component, also try the prefix
code and fields from fields.md, using both $b=1$ and $b=2$
for a power $s>32$. The one-bit option has $M=s$ and $Q=3$. Use $W_b$ from omissions.md,
and take $d$ the least nonnegative integer with
$4^d3^p\ge(W_b/(2b\kappa_b))4^p$.
Use the label-specific $\kappa_b$ from fields.md, with
$\kappa_{2,\mathrm{full}}=\kappa$. Require $p\ge K$, $p-d\ge g$,
and $A^-<M$. The exact public cost $V=bA^-+W_b2^{p-d}+h_b$
must satisfy the applicable squared rate guard:
$V^2<(5307/2000)^2 3^t$ for a power $2^t$,
and $V^2<(111/50)^2 3^m$ for the full three-bit prefix
of $3N/4$ with $N=2^m$. Choose the passing option
of least bound with a public tie rule, or use the
ungrouped full layout when none passes.
Only the selected fields are stored.

For a power the continuous balancing dimension is
$\chi_b=\xi p+\tfrac12\log_2(W_b/(b\kappa_b))$.
For sufficiently large $p$ the exact comparator above
takes $d=\lceil\chi_b-1/2\rceil$, a nearest integer.
The negative moment bound gives
$V\le M^\theta(b\kappa_b x+W_b/x)+h_b$,
where $x=2^{d-\xi p}$. The rounding factor over the
continuous minimum is
$(2^{d-\chi_b}+2^{\chi_b-d})/2$.
For $b=1,2$ the respective physical widths are $t,t-1$.
The center separation $\delta=\chi_1-\chi_2$ satisfies
$2^{2\delta}=8W_1\kappa/(3W_{2,\mathrm{full}}\kappa_1)$,
between $2^{419/500}$ and $2$ by taking 500th powers.
The gaps between consecutive points in the union of integer
translates of the two centers are thus at most $581/1000$.
Their endpoints alternate labels. The closed intervals of
radius $407/1000$ about the two-bit centers and $174/1000$
about the one-bit centers cover the real line, because the radii
sum to $581/1000$. Applying this to zero gives a label whose
nearest integer is within its radius.
The squared continuous coefficients on $s^\theta$ are
$(8/3)W_{2,\mathrm{full}}\kappa$ and $4W_1\kappa_1$ respectively.
For a positive radius $a$ and $r>2^a$, the rounding
factor is at most $(r+1/r)/2$. At radii $407/1000$ and $174/1000$
use $r=132593/100000$ and $r=112819/100000$ respectively,
as verified by 1000th powers.
Multiplying each squared continuous coefficient by
its squared rounding factor bounds it strictly below
$(5307/2000)^2$ by rational multiplication. The fixed
$h_b$ term is eventually absorbed by the strict margin.
The moment and dimension guards hold eventually for
both labels since $d=\xi p+O(1)$ and $A^-=O(M^\theta)$.
Thus a packed power option eventually always passes.

For the full three-bit prefix the bracket on
$2^{d-\xi p}$ gives an upper coefficient
$\sqrt{(3/2)W_3\kappa_3}$ on $N^\theta$ by endpoint
convexity. Its square is below $(111/50)^2$.
The fixed header is eventually absorbed by the strict margin.
All its guards therefore hold eventually as well.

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
needs no projection. Without padding $w=h$ and
$2^h\le n$. With padding the root size is nonpower,
so $h\le\lfloor\log_2 n\rfloor$ because every full
component has at most $n$ records, and
$p\le\lceil\log_2 n\rceil$ because its enclosing
power is at most the root enclosing power.
Then $w=\max(h+1,p)\le\lceil\log_2 n\rceil$.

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

Let $C_*=11807/4000$. In the low recursive branch,
the leading fraction is $v=1/(2u)\ge500/569$.
For sufficiently large sizes its normalized recurrence
is at most $(5307/2000)v^\theta+C_*(1-v)^\theta$ before a
constant tail error. It decreases for $v\ge1/2$ and at
$500/569$ is less than
$(5307/2000)(90264/100000)+C_*(18792/100000)<C_*$.

These rational powers follow from $\theta>1981/2500$, since $3^{1250}>2^{1981}$, by
comparing 1981st and 2500th powers.

In the high fringe, at sufficiently large sizes the
full three-bit prefix uses less than $(111/50)N^\theta$
probes. For $u\in(3/4,25/32]$ the residual fraction
is $u-3/4$. The function
$C_*[(u-3/4)^\theta-u^\theta]$ increases in $u$,
as the derivative of $u^\theta$ decreases.
It suffices to test the right endpoint. There the
residual fraction has $\theta$ power $1/\sqrt{3^5}$
below $13/200$ by squares. Also
$(25/32)^\theta\ge(25/32)^{317/400}>41/50$
by the rational upper on $\theta$ and 400th powers.
The comparison
$(111/50)+C_*(13/200)<C_*(41/50)$
closes the recurrence over the entire fringe.

For the padded cases, balanced.md proves eventual
eligibility on the whole range and exact selected
price below $C_*s^\theta$. Fix a finite constant
covering the excess of the finitely many smaller
lengths below the uniform padded and full guard ranges. By induction,
a recursive trailing call adds this constant at most
once. The two leading-part inequalities and the power
case give total $T(n)\le C_*n^\theta+O(1)$.
Hence $T<2.952n^\theta$ eventually.

Full components' packed spectral bits are at most
$(891/32)s$ for one-bit powers, $(53/2)s$ for two-bit
powers, and $(62/3)s$
for a full three-bit prefix. The exact padded factor
is strictly below $891/32$ by balanced.md, and the raw-only
and ungrouped cases are smaller. The total spectral
state is at most $(891/32)n$, and the sole raw copy uses $n$.
Thus maximum state is at most $(891/32)n$ and aggregate
state at most $(923/32)n$.
Across recursive steps the remaining length decays
geometrically. Their public trial and transform costs,
and the subsequent pure size sum, preserve the
stated joint setup and online envelopes. The extra
reserved bit does not change their communication order.
