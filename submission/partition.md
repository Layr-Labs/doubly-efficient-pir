# Public recursive partition and one pair of masks

Apply the following selector to a length $s$ and its consecutive
range of true bits. A power uses the pure ordinary or raw-only
layout in proof.md. For a nonpower, let $N=2^m$ enclose $s$
and put $u=s/N$.

- If $u<35/64$, take a full two-bit power component of size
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

The full three-bit component has odd modulus $9$ and
one four-bit residue per coefficient. Use the pure code
construction with $d$ the least nonnegative integer
satisfying $3\cdot4^d3^p\ge2\cdot4^p$.
Then $x=2^{d-\xi p}$ lies between $\sqrt{2/3}$ and
$2\sqrt{2/3}$. The raw moment bound is less than $M$
since $(2/\sqrt3)^4>2\sqrt{2/3}$, so it has full rank.
The full reply price is at most
$M^\theta(3x+4/x)\le\sqrt6\,N^\theta$
by convexity and evaluating both endpoints.
All full components use the identity logical order.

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

Let $C_*=3267/1000$. In the low recursive branch, the
leading fraction $v=1/(2u)$ is at least $32/35$.
The normalized recurrence with a $C_*$ tail is
$3v^\theta+C_*(1-v)^\theta$, decreasing for $v\ge1/2$.
At $32/35$ it is less than
$3(9317/10000)+C_*(18/125)<C_*$.
The two rational upper powers follow from
$\theta>79/100$ and integer powers 79 and 100.

In the high fringe branch the remainder is at most
$N/64$, whose $\theta$ power is at most $N^\theta/27$.
The price on the $N^\theta$ scale is at most
$\sqrt6+C_*/27$ before any constant tail error.
This is smaller than $C_*(3/4)^{4/5}$:
use $\sqrt6<49/20$ and $(3/4)^{4/5}>79/100$.
Since $s\ge3N/4$ and $\theta<4/5$, it is below
$C_*s^\theta/N^\theta$.

For the padded cases, balanced.md proves eventual
eligibility on the whole range and exact selected
price below $C_*s^\theta$. Fix a finite constant
covering the excess of the finitely many smaller
lengths where padded selection can fail. By induction,
a recursive trailing call adds this constant at most
once. The two leading-part inequalities and the power
case give total $T(n)\le C_*n^\theta+O(1)$.
Hence $T<3.27n^\theta$ eventually.

Full and raw-only components have at most $3s/2$ Walsh
bits. In the first two padded width classes, at most
$N$ Walsh bits occur at $u\ge35/64$; in the last,
at most $3N/2$ Walsh bits occur at $u>49/64$.
Both are at most $(96/49)s$. Thus total Walsh state
is at most $96n/49$, and the sole raw copy uses $n$.
Across recursive steps the remaining length decays
geometrically. Their public trial and transform costs,
and the subsequent pure size sum, preserve the
stated joint setup and online envelopes. The extra
reserved bit does not change their communication order.
