# Virtual padded heads

Add a cap-37 alternative to compact-spill.md with $C=767/200$.
Use the ordinary shorter-label menu at this price. For
$l\ge5\cdot2^{65}$ also allow a last head extending past the
remainder, filled with public zeros. The left stores only
actual bits and supplies absent bits without probes, including
partial records. The right transforms and charges the whole
virtual array, with all rank labels. Public address maps and
the usual uniform mask projections preserve the views and
recovery for actual targets.

Use the same $p,d_0,t$ and normalized bin $[L,U)$. A single
padded head tries $j=-1,0,1,2$, $v=\lceil2^jU\rceil$ in
$[4,31]$, the pure ranked punctures with $h-r\le11$, and
$e=-2,-1,0,1$. Its $(A,B)$ are $(v\kappa,v+h/2^r+2^{-h})$.
Require $37(f-L+J)\le L$, with $f=v/2^j$, $J=(h+1)/2^{h+j}$.
This covers overhang and rank state at the actual length.
For padded paths use $D=\lfloor10^6L^{527/665}\rfloor/10^6$ in the price test,
since the padded path consumes all of $l$. The full phase
polynomial and convex endpoint argument apply.

Seven compound bins at width five use lead $(j,v,h,r)=(1,11,11,4)$
with shorter labels, $e=1$ through the listed switch and
zero above. Two plain tails follow, only the last padded.
Rows list $(j,v,e)$ for each tail:

| Bin | Second head | Last head | Switch over 8192 |
|---|---|---|---:|
| 95 | (4,3,0) | (5,2,0) | 3012 |
| 100 | (3,2,0) | (7,5,-1) | 3072 |
| 101 | (3,2,0) | (6,3,0) | 3077 |
| 102 | (3,2,0) | (7,7,-1) | 3137 |
| 103 | (4,4,0) | (5,2,0) | 3125 |
| 106 | (4,5,0) | (7,3,-1) | 3144 |
| 107 lower half | (4,5,0) | (6,2,0) | 3144 |
| 107 upper half | (4,5,0) | (5,1,0) | 3147 |

Keep the previous two-tail candidates as well, tested at
$96/25$ for bins 100--103 and 107 with the unsplit bounds:
use the same tails for 100--102, $(4,4,0),(5,2,0)$ at 103
and $(4,5,0),(5,1,0)$ at 107, and both lead shifts 1 and 0.

In the lower half of bin 107 reserve bit zero in every
last-head record whose index has even parity on each of
the disjoint first and second five coordinates. Fill real
bits in order skipping the reserve, then pad the rest.
This reserves one quarter of the records, within the overhang at $U$. The public bitmap is periodic with
period $2^{10}$, so compact address ranks and their inverses
use a fixed lookup and $O(\ell)$ work per address. Include
the zero insertions in the packed setup lookup.

For that last head, constrain its first ten code columns
to two independent groups of four basis vectors and their
sum. Each five-coordinate evaluation has even parity, so
every erasure subcube has a free coordinate in each group.
On every translate the two parities are uniform. Thus every
single erasure can omit one quarter of one bit plane.
Sum the charged singleton sizes as an upper bound on
distinct probes and transmitted raw bits. The client knows
the omitted positions from the public map and erasure order.
Use the ordinary conditional-mean completion, with the
two disjoint weight-five dual words giving
$\kappa=(244/243)^2$. Its raw coefficient is
$A=(7/4)\kappa$, spectral $B=3$, and $J=1$ per record. Rank labels occur only on the lead.

For $b=5,\ldots,9$, $k=0,\ldots,127$, use
$[L,U)=[b+k/128,b+(k+1)/128)$, splitting $(5,107)$.
For each $i=2048,\ldots,8191$, test both $t=i/8192$
and $(i+1)/8192$ in $(at+c)^2\le C^2D^2t$ for the
ordinary, single padded and listed compound paths.
Use $a,c$ from finite-layout.md. On compound paths the
first two lengths fit $L$ and $37(f-L+\sum J)\le L$
with normalized debits.
There is a passing path in each of the $5\cdot128\cdot6144+6144$
cells. Convexity gives the full intervals. All guards
hold at $p\ge65$. Pick the first passing plan;
padded paths end the remainder.

Below $5\cdot2^{65}$ use the inherited plain option.
Here $33/8-C<1/3$, $5^\theta<4$, and
$2^{65\theta}=3^{65/2}<3\cdot2^{50}$ since $3^{63}<2^{100}$.
Thus the remainder's price surcharge is below $2^{52}$,
including a shorter whole input. The same extra-state
surcharge fits $2^{64}$. Apply the complete prior comparison
and cap-37 filter. This retains the older envelopes and
gives $W'\le Cn^\theta+2^{52}+256+2\ell$.
