# Choosing the record size at a fixed virtual bit length

Use $N=2^m$ for the virtual bit length of the component,
either the next power for its true size $s$ or the
forced tail length from rates.md. Put $u=s/N$ and
$p_0=m-1$. For large components, let
$d_0=\lfloor\xi p_0\rfloor$ and
$z=2^{\xi p_0-d_0}$.
A trial labeled $(c,h,b)$ has record width $b$, physical
address width $p=m-c$, and code dimension $d=d_0+h$.
Its record alphabet is $\mathbb Z/(2^b+1)\mathbb Z$.
Try the following finite labels if $u\le b/2^c$ and
$p\ge128$, $d\ge23$, $p-d\ge9$:
\[
 (2,0,3),\ (3,0,5),\ (2,1,3),\ (1,0,2),\
 (0,1,1),\ (1,1,2),\ (0,2,1).
\]
All labels satisfy $d=\xi p+O(1)$. If the component
fills its physical record cube, try the ordinary
prefix score. If it does not, try the balanced
order and applicable ordinary alternatives. Retain
the other trials previously specified in layouts.md.
The exact public raw bounds and upload determine
the trial's direct price after adding the fixed
Walsh bits. Omit a code failing $A^-<M$ or any
required hash rank precondition. All the newly
listed trials at legal occupancy are eligible for
sufficiently large $s$.

Use the same ordered orientations and fixed
512-coefficient chunks as the large mod-five
layout of layouts.md, since its coordinate basis
depends only on the binary code and the common
32-coordinate parity space. Within each chunk
pack the residues as an integer in base $2^b+1$.
The fixed bit lengths for $b=1,2,3,5$ are
respectively $812,1189,1624,2583$. They follow
exactly from:
\[
 2^{e_b-1}<(2^b+1)^{512}<2^{e_b},
 \quad (e_1,e_2,e_3,e_5)=(812,1189,1624,2583).
\]
The widths and the ring operations are constant.
For $b=2$ use the earlier shared layout. For $b=1$
one may also share the nested planes, with low widths
$(0,0,0,0,18,0,0,59,0,0)$ and high alphabets
$(3,9,81,6561,165,27225,741200625,1,1,1)$.
These satisfy the same radix recurrence.
The number of bits read per full chunk is
$32\cdot18+4\cdot59=812$.
For $b=3,5$ the flat 512-residue orientation
storage suffices. No record crosses components.
The raw state is still the true component bits,
and all layouts have $O(s)$ persistent Walsh
bits and $O(s\log_2 n)$ preprocessing, including
arithmetic and explicit addresses. A valid
mode can use more persistent bits than the
earlier packed two-bit mode at the same size.

Write $W_b=e_b/512$. The normalized direct
price, up to uniform $o(1)$ on the scale $N^\theta$,
is bounded by
\[
 \frac{A\kappa u/z+Bz}{\sqrt3},\qquad
 A=2^{h+1}(4/3)^{c-1},\quad B=W_b\,2^{1-c-h}.
\]
Indeed the raw count from balanced-order.md is
at most $(s/M+o(1))\kappa 2^d(3/2)^p$, and
the fixed Walsh cost is $W_b2^{p-d}$. Insert
$p=m-c$, $2^d=2^h2^{\xi(m-1)}/z$ and
$2^\theta=\sqrt3$. A filled physical cube
uses the same raw bound with $s/M=b$ and no
hash error. The pure and padded estimates thus
share their reference phase and their formula.

To bound the minimum direct price throughout a
phase interval with occupancy at most $U$, use
one list of $(A,B)$ from the following table.
All labels in its selected list are feasible for
every $u\le U$ in the component range $[1/2,1]$.
Entries are ordered by increasing $A$.
The consecutive switches listed use $t=z^2/(\kappa U)$.

| Occupancy upper | Coefficient list $(A,B)$ | Switches in $t$ |
|---|---|---|
| $U\le5/8$ | $(8/3,203/128),(32/9,2583/2048),(16/3,203/256)$ | $16384/5985,\ 32768/8631$ |
| $5/8<U\le3/4$ | $(8/3,203/128),(4,1189/1024),(16/3,203/256)$ | $4096/1305,\ 4096/1131$ |
| $3/4<U\le1$ | $(2,1189/512),(3,203/128),(4,1189/1024),(6,203/256)$ | $512/377,\ 1024/435,\ 2048/377$ |

The switches follow from $A_1+B_1t=A_2+B_2t$
on adjacent entries. They are in increasing order,
so on each intervening segment that entry is the
minimum, by chaining adjacent comparisons.
At a fixed $U$, a term $A\kappa U/z+Bz$ is convex,
so the maximum of this lower envelope on a phase
interval occurs at an endpoint or a switch inside.
At occupancy $U=1$ and full phase $[1,2]$, using
$s_0=173205/10^5<\sqrt3$ for the endpoint
denominator and the exact crossing squares gives
a maximum below $25536052/10^7<2.554$.
The endpoint test is direct substitution.
For a switch $t$ the squared value is
$\kappa U(A+B t)^2/(3t)$.
Only $512/377$ and $1024/435$ lie between
$1/\kappa$ and $4/\kappa$ for $U=1$.
The largest rounded upper is attained at
the former crossing. Because each term is
increasing in $u$, the same eventual bound
$T(n)<2.554N^\theta$ holds for the whole-size
option at every $u\in[1/2,1]$ using this last
list, and for the selected plan.
