# Public recursive partition and one pair of masks

Apply the following selector to a length $s$ and its consecutive
range of true bits. A power uses the full or raw-only layout in proof.md,
with the optional fields.md rate guard below. For a nonpower, let $N=2^m$ enclose $s$
and put $u=s/N$.

- If $u<9/16$, take a full two-bit power component of size
  $N/2$ (or raw-only if small) and apply this selector to
  the remaining length.
- If $3/4<u\le49/64$, take a full three-bit component of
  length $3N/4$ and apply this selector to the remaining
  length. Its physical size is $M=N/4=2^p$. Here $N\ge64$
  since the fringe has width $N/64$ and contains an integer
  strictly above $3N/4$, so $p\ge4$.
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
since $(2/\sqrt3)^4>2\sqrt{2/3}$, so it has full rank.
The full reply price is at most
$M^\theta(3x+4/x)\le\sqrt6\,N^\theta$
by convexity and evaluating both endpoints.
All full components use the identity logical order.

For any full ordinary component, also try the prefix
code and fields from fields.md. Put $W_b=e/4$
and take $d$ the least nonnegative integer with
$4^d3^p\ge(W_b/(2b\kappa))4^p$.
Require $p\ge8$, $p-d\ge2$, and $A^-<M$.
The exact public cost $V=bA^-+W_b2^{p-d}$ must
satisfy the applicable squared rate guard:
$V^2<(551/200)^2 3^t$ for the two-bit power $2^t$,
and $V^2<(9/4)^2 3^m$ for the full three-bit prefix
of $3N/4$ with $N=2^m$. On any failure use the
earlier full layout. For large sizes both guards
hold uniformly. The negative expectation bound
and the bracket on $2^{d-\xi p}$ give asymptotic
coefficients at most $\sqrt{(15/2)\kappa}$ on
the two-bit true size, and $\sqrt{(39/8)\kappa}$
on enclosing $N$ for the three-bit prefix.
Their squares are strictly smaller than the squares
of the guards by rational multiplication.
Only the selected fields are stored.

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
needs no projection.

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

Let $C_*=3049/1000$. In the low recursive branch,
the leading fraction is $v=1/(2u)\ge8/9$.
For sufficiently large sizes its normalized recurrence
is at most $(551/200)v^\theta+C_*(1-v)^\theta$ before a
constant tail error. It decreases for $v\ge1/2$ and at
$8/9$ is less than
$(551/200)(9112/10000)+C_*(1763/10000)<C_*$.
These rational powers follow from $\theta>79/100$ by
comparing 79th and 100th powers.

In the high fringe, at sufficiently large sizes the
full three-bit prefix uses less than $(9/4)N^\theta$
probes. The remaining length is at most $N/64$, whose
$\theta$ power is at most $N^\theta/27$.
Hence $(9/4)+C_*/27<C_*(79/100)<C_*(3/4)^{4/5}$,
which suffices for the recurrence there as
$s\ge3N/4$ and $\theta<4/5$.

For the padded cases, balanced.md proves eventual
eligibility on the whole range and exact selected
price below $C_*s^\theta$. Fix a finite constant
covering the excess of the finitely many smaller
lengths below the uniform padded and full guard ranges. By induction,
a recursive trailing call adds this constant at most
once. The two leading-part inequalities and the power
case give total $T(n)\le C_*n^\theta+O(1)$.
Hence $T<3.05n^\theta$ eventually.

The two-bit fields use at most $33M$ spectral bits,
at most $(33/2)s$ when full and at most $(1056/49)s$
in a padded length $s>49N/64$. The three-bit fields
use at most $66M$, at most $22s$ when full and at most
$(88/3)s$ in a padded length $s\ge9N/16$.
The ungrouped and raw-only cases are smaller. Thus
the exact total spectral state is at most $(88/3)n$
and the sole raw copy uses $n$. The maximum state
is at most $88n/3$ and total at most $91n/3$.
Across recursive steps the remaining length decays
geometrically. Their public trial and transform costs,
and the subsequent pure size sum, preserve the
stated joint setup and online envelopes. The extra
reserved bit does not change their communication order.
