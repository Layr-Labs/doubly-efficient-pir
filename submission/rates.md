# Public plan and uniform direct bounds

For a component of $s\ge2$ bits, b=1 always
offers the ordinary binary candidate. For b=2
its usual virtual length is the least power of
two $2M$ at least $s$, and its raw data state
always contains only the $s$ true bits. Try the
appropriate small-width and fixed wide layouts
in layouts.md, and the eligible labels in record-widths.md,
including their balanced-order padded trials and the
larger fixed packs from wide-4096.md.
At the scalable widths, use the layout and
trial priority in scalable-packed.md.
Also offer the two-probe parity-table mode
of layouts.md on eligible small components.
The smallest direct probe upper among
applicable trials gives the component option.
For a power-size component this is the whole
plan.
If the entire database length is a power of
two, after forming its public plan also try
the compact-prefix replacement in
compact-power-prefix.md. Use that replacement
only under its exact phase and probe guard.
Build only the data of the chosen plan.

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
and otherwise try the available layouts and
permitted record-width labels. The first nonzero digit
gives the single weighted full-size option.
For $m\ge5$, also consider each of the two
nonempty fixed prefixes in direct-certificate.md
when their combined length is at most $n$.
Their parts occupy consecutive bits of the
database. Use the same large balanced layouts
for the fixed padded part. For the residual
length, try its usual pure partition and every
mixed cut with complete earlier powers.
Use the residual binary digits on the original
$N$ scale. A zero residual has no components.
Omit a fixed padded part when its large-width
trial is unavailable. For each candidate partition, merge its
parity-table choices as in layouts.md before
forming its total direct price.
Keep the preceding partition trial
with its earlier component comparison
rule and applicable joint half-width price. Also
try its selected component labels
with the extra sparse completion on
each eligible padded component.
Include both choices of completion
independently, at most four trials.
For two deep profiles use the two-level
joint padded cost in shared-queries.md.
For one deep and one preceding profile
use the separate maxima. At one-padded
sizes simply compare the two individual
prices. Select across this enlarged
portfolio, preferring the preceding
plan in a tie.
After plan selection, apply the guarded compact
address trial from compact-order.md and the exact
translation refinement from exact-raw-trie.md. Then apply
the Walsh layout trials in independent-orientations.md
and the guarded code trial in storage-tied-columns.md.
Then compare the compact layout of shared-chains.md
and use the top packing of ten-quotient.md where eligible.
Refine eligible lower arrays as in weighted-chains.md.
Use the final shared-query encoding of shared-queries.md.
Skip all code and Walsh refinements for a
selected parity-table component. Only the
finally selected state is produced.
The other trials are pure public computations.

This plan selection compares direct upper
bounds. Actual costs at an individual size
can differ from the earlier guarded plan.
The uniform direct bounds below hold for
the same complete protocol.
Both resources at any selected component are
bounded by its direct upper plus known upload
where applicable. The final total upload is
$O(\log_2 n)=o(n^\theta)$ by shared-queries.md.
Power-part public bounds are computed once,
and prefix sums evaluate all cut comparisons.
For each of the three fixed prefix choices, the
attempted residual tail sizes decrease geometrically.
The sum of their $N_a^\theta$ weights is
$O(n^\theta)$; the same is true of the pure
power components. At growing widths, one exact profile costs
$O(M^\theta)$ and all repeated evaluations
at a fixed prefix cost $O(n^\theta)$ by
shared-queries.md. The smaller fallback
widths are subleading as in scalable-packed.md.
The total addressed public planning fits
$O(n^\theta)$.
All selected states and setup are accounted
for in proof.md and layouts.md.

## Direct power and padded rates

Wide-4096.md revises the normalized price
for a component of virtual length $N=2^m$, in
the common reference phase
$z=2^{\xi(m-1)-\lfloor\xi(m-1)\rfloor}\in[1,2)$.
Its least paired and ternary price at full
occupancy is less than 2.55286 for the
growing layout, as certified in scalable-packed.md.
The same four labels are eligible for all
whole-size trials at smaller occupancy.
Their direct cost upper is nondecreasing in
occupancy up to a uniform vanishing term,
so the construction satisfies
$T(n)<2.55286N^\theta$ at all sufficiently
large lengths.

## Direct rate in terms of the real bit length

Retain the dependence on $z$ in the eligible
record-width trials. The power component of
size $2^{m-j}$ has reference phase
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
A pure component uses the price list at $U=1$
from scalable-packed.md, multiplied by $3^{-t/2}$,
up to a uniform vanishing term at large widths. Any remaining finitely
small powers contribute $O(1)$ total.
All normalized lower-order terms
are absorbed by a fixed strict margin.

The [explicit joint certificate](direct-certificate.md)
gives $T(n)<2.85127n^\theta$ by considering
the 166 length and phase rectangles.
Each rectangle fixes a leading option,
then a pure or mixed cut of its residual.
For a mixed cut the certificate controls both
length endpoints at each phase, using the
concavity of the length denominator and the
affine numerator of an eligible tail branch.
For a pure residual it bounds the smaller
powers by the geometric tail at coefficient
2.55286. Every fixed prefix and mixed cut in the
certificate has only fixed powers of two as
virtual-length ratios. All its specified wide
trial labels are eligible for sufficiently large
$n$. The exact rational comparison margins
are uniform over the entire domain.

At a power size the separate padded upper already
implies the real-length bound. Combining the cases
proves both displayed direct bounds for the same
protocol. All six structured declarations follow
from the exact exponent certificate in bounds-proof.md.

## Two finite power examples before the orientation trial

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
