# Public plan and uniform direct bounds

For a component of $s\ge2$ bits, b=1 always
offers the ordinary binary candidate. For b=2
its usual virtual length is the least power of
two $2M$ at least $s$, and its raw data state
always contains only the $s$ true bits. Try the
appropriate small-width and fixed wide layouts
in layouts.md, including the balanced order of
balanced-order.md for eligible padded trials.
The smallest direct upper among these is the
single-component option.
For a power-size component this is the whole
plan.

At other sizes also try the pure power
partition, using one earlier power component
per nonzero binary digit of $n$. Further,
for every nonzero digit consider leaving that
digit and all smaller ones in a single padded
tail. The larger nonzero digits use the same
power-size components. If the first remaining
digit is at position $j$ in the binary
fraction $u=n/N$, the padded tail length is
$N_a=2^{m-j+1}$, including when its real tail
length is a power of two. Omit a weighted
tail trial if its record width is below 128,
and otherwise try the two adjacent dimensions
for the available orders as in layouts.md and
balanced-order.md. The first nonzero digit
gives the single weighted full-size option.
Only the finally selected state is produced.
The other trials are pure public computations.

This plan selection compares direct upper
bounds. Actual costs at an individual size
can differ from the earlier guarded plan.
The uniform direct bounds below hold for
the same complete protocol.
Both resources at any selected component are
bounded by its direct upper plus known upload
where applicable. The total summed upload is
$O((\log_2 n)^2)=o(n^\theta)$.
Power-part public bounds are computed once,
and prefix sums evaluate all cut comparisons.
The attempted tail sizes decrease geometrically.
The sum of their $N_a^\theta$ weights is
$O(n^\theta)$; the same is true of the pure
power components. With charged addresses, all
planning takes $O(n^\theta\log_2 n)$.
All selected states and setup are accounted
for in proof.md and layouts.md.

## Direct power and padded rates

Use $\kappa$ from layouts.md, $w=1189/512$,
and $z=2^{\xi p-\lfloor\xi p\rfloor}\in[1,2)$
for a virtual bit length $N=2^{p+1}$.
On the scale $N^\theta$ the two adjacent
dimension trials for the fixed wide layout
have minimum upper
\[
 f(a,z)=\frac{1}{\sqrt3}
       \min\{2\kappa a/z+wz,\ 4\kappa a/z+(w/2)z\}.
\]
For a power-size component $a=1$. For a
weighted padded trial $a=\lambda(u)+10^{-6}+o(1)$,
with the error uniform in $u\in[1/2,1]$.
The balanced padded trial uses
$a=\rho\kappa'/\kappa\le u+2^{-15}$ eventually.
These statements follow by substituting
$2^{d_0}=M^\xi/z$ in $B+wR$, using the two
raw moment upper bounds. Both dimensions are
available at all sufficiently large widths.
For the ordinary power and weighted padded trials,
the continuous branches cross at
$z=\sqrt{4\kappa a/w}$, between one and two
since $1/4<\kappa a/w<1$. The endpoint
inequality $(2\kappa a+w)^2<9\kappa a w$
and convexity bound the displayed minimum
by $\sqrt{3\kappa a w}$. In particular,
$3\kappa(1+10^{-6})w<(2.640)^2$ by rational
arithmetic. The final direct count is less
than $2.640 N^\theta$ for all sufficiently
large $n$, since the whole-size trial is
always available then.

## Direct rate in terms of the real bit length

Retain the dependence on $z$ in those
same trials. The power component of
size $2^{m-j}$ has phase
$z_j=z(\sqrt3/2)^j2^{e_j}\in[1,2)$
for the unique integer $e_j$ making
this true. A mixed cut beginning at a set digit $j$ instead
pads the tail to $2^{m-j+1}$. Its
phase is $z_{j-1}$, with $z_0=z$,
and its size factor on the scale
$N^\theta$ is $3^{-(j-1)/2}$.
Thus, for a cut at any set digit $j$,
the pure component costs of digits $t<j$
add, followed by the balanced padded
tail cost with phase $z_{j-1}$.
A pure component's cost is at most
$3^{-t/2}f(1,z_t)$ for all sufficiently
large widths. Any remaining finitely
small powers contribute $O(1)$ total.
All normalized lower-order terms
are absorbed by a fixed strict margin.

The explicit joint certificate bounds
$T(n)<2.97n^\theta$. Fix a joint rectangle
with $u\in[q/2^d,(q+1)/2^d)$ and initial
phase in its own interval in $[1,2)$.
For a mixed cut at a set digit $j\le d$,
the tail fraction is at most
$D=((q\bmod 2^K)+1)/2^K$ for $K=d-j+1$.
Use the balanced trial with $a\le D+2^{-15}$.
The preceding set digits give exactly the larger prefix
powers. The pure option uses all set digits
through $d$ and bounds smaller powers by the
geometric tail at coefficient 2.642, with
at most $O(1)$ added for finitely small sizes.
For fixed $d$, all these tail trial widths
eventually admit both adjacent balanced trials.

For $a=1-(q+1)/2^d$, the integer inequality
$3^{200}<2^{317}$ and the positive logarithm
series give
\[
 u^\theta\ge(q/2^d)^{4/5}
     \left(1+\frac3{400}(a+a^2/2+a^3/3)\right).
\]
Indeed $4/5-\theta>3/400$,
$-\ln u\ge a+a^2/2+a^3/3$ and
$e^x\ge1+x$. The [explicit joint certificate](direct-certificate.md)
retains the linked phases across scales.
Its 114 adjoining grid rectangles each
supply a single feasible partition choice and
strict rational comparison margins.

At a power size the separate padded upper already
implies the real-length bound. Combining the cases
proves both displayed direct bounds for the same
protocol. All six structured declarations follow
from the exact exponent certificate in bounds-proof.md.

## Two finite power examples

At $n=2^{20}$, the selected compact trial has
$p=19,d=5$, raw set size $18820$, and $g=512$.
The ordinary generator is
\[
(1,2,4,8,16,31,7,11,21,25,13,14,19,22,26,28,3,5,9).
\]
The rank-shortened support has coordinates
$(0,2,3,4,8,9,10,15,17)$.
The fixed and compact upper counts at dimensions
2 through 6 follow from the column recurrence
and distinct offset counts. The compact minimum
is $37640+2+75(512)-308=75734$ at dimension five.
For smaller dimensions the Walsh term alone is
larger. The greater dimension has exact raw
cost $91564$ before any Walsh bits. The binary
alternatives cost at least $93046$, and no
single-column replacement of this dimension
strictly improves the raw count in the stated
search. The compact sparse Walsh length is
$168469845$ bits, obtained from the three nonzero
nested level counts $5701471,5341455,3875693$
and $2(M-18820)$ selector bits.

At $n=2^{23}$ the selected ordinary $p=22,d=5$
trial changes the old column of value 3 at
coordinate 16 to value 10. The original generator
extends the preceding 19-column list by $17,30,6$.
The shortened support is
$(1,2,3,4,11,13,14,15,20)$.
The raw set size decreases from $57192$ to $55782$
and the repeated volume from $65600$ to $64064$.
No second admitted replacement improves the raw
count. The new total upper is
$2(55782)+2+75(4096)-2458=416308$.
The other ordinary dimensions 3 through 7 have
old compact upper minima above this value:
the raw contribution in dimension six exceeds
$299000$ and its Walsh contribution exceeds
$152000$, dimension seven has larger raw cost,
and dimensions three and four have Walsh
cost alone above $416308$. The binary mode
costs at least $478966$. The new sparse Walsh
state has level counts $59467696,57642661,42619429$
and $2(M-55782)$ selector bits, totaling
$1805473852$ bits. Every quoted count uses the
exact recurrence and state conventions of
layouts.md.

At these two powers the upper is attained.
Use a valid $y$ outside $E$ as target with
raw mask zero. Each coset of $L_y$ contains
at least two real two-bit records. Their
independent digits can produce any prescribed
mod-five coset sum, and the invertible quotient
Walsh transform then gives arbitrary values
on the needed annihilator. Every final nested
quotient can occur in a chunk because each
pair of child quotients ranges over its full
radix interval, and division onto the high
quotient is surjective. For $g=5t+u$ set $t$
chunks to each quotient, and assign $u$ distinct
leftovers. If $u=3$ choose $0,1,2$ and if
$u=4$ choose $0,1,2,3$. These choices make
the least long-pair hit count equal
$\lfloor2g/5\rfloor$, by the four mode pairs
listed above and their weighted averaging.
Thus the selected best mode has exactly
$\lceil3g/5\rceil$ shorts, proving the
stated probe and reply maxima. Upload is
$2p$ in each case.
