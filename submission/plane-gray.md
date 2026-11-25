## 11. Bit-plane preprocessing

The protocol of Sections 1–10 fixes the public code,
the input encodings, and the coefficient sets requested
from each role. This section implements the same
representations with faster setup. Section 12 gives a
scan order with faster online work.

Use words of $\Theta(m)$ bits, with a constant large
enough for all addressed arrays. Charge an addressed
word transfer or a word logic or addition operation
$O(m)$ bit operations, including address construction
and all bits moved. A fixed one-bit shift costs
$O(m)$. An arbitrary shift within a word can be
implemented by $\lceil\log_2(m+1)\rceil$ stages of
binary selectors, costing $O(m\log(2m))$ bit
operations. A bit-array access or output step also
charges the explicit address.

Set $W$ to the largest power of two at most $m$.
Group the $N$ transform indices in consecutive tiles
of $W$ indices. Use two temporary word planes in
each tile. In the first plane set a bit at each
lane with residue 1, and in the second set a bit at
each lane with residue 2. A lane with neither bit
set has residue 0. The lower $W$ bits of a word
are its lanes. All unused bits are zeroed.
The array length, including addressed words, is $O(N)$
bits.

For two aligned tiles with plane pairs $(A_1,A_2)$
and $(B_1,B_2)$, let $A_0,B_0$ be the lane complements
of the respective unions. The planes of their sum
modulo three are, with intersections and unions
computed bitwise,
\[
\begin{aligned}
 C_1&=(A_0\cap B_1)\cup(A_1\cap B_0)\cup(A_2\cap B_2),\\
 C_2&=(A_0\cap B_2)\cup(A_2\cap B_0)\cup(A_1\cap B_1).
\end{aligned}
\]
To compute their difference, use the same formulas with
the input $B_1,B_2$ interchanged. Thus a Walsh butterfly
for matching indices of two tiles costs a constant number
of addressed word operations, including storing the
outputs. The butterfly induction in Section 5 still
applies to each lane.

For a coordinate $j\ge\log_2 W$ of the transform, the
pairs for that coordinate are in pairs of whole tiles.
For each range of tiles whose coordinate $j$ is zero,
its partner range has the same length and the
corresponding bit one. Process the pairs by advancing
the two base pointers at the plane stride, then move to
the next pair of ranges using precomputed strides.
This charges a constant number of explicit $O(m)$
address operations per pair. The high-coordinate
stages therefore cost $O((N/W)m^2)=O(Nm)$ in full.

For a coordinate $j<\log_2 W$, the pairs occur within
a tile. Keep the lanes with this bit zero from one copy of
the input, and keep the lanes with this bit one
from another copy, shifting the latter down by
$2^j$ positions to align them. Apply the same two-plane butterfly.
Mask and move the second result back to the lanes
with bit one, then combine the two results
into the tile. Use the selector shift networks
and precomputed public masks. There are $\log_2 W$
stages of this kind. Their work is
$O((N/W)m(\log(2m))^2)=O(Nm)$, since
$(\log(2m))^2=O(m)$. These are exactly the original
butterflies in a grouped representation.

Initialize the input by one addressed pass through
the padded bits and place each bit in the first
plane of its tile. Use one-hot lane masks, or
advance a one-hot word by a single-bit shift as the
lane index increases. The second planes start at
zero. The raw server copy and this initialization
cost $O(Nm)$.

For output, extract a lane by addressing the two
plane words and testing a one-hot mask against them.
When the tile index and lane number are available
as separate integers, this costs $O(m)$, using
a public indexed table of the $W$ one-hot masks.
The sequential copy of the ordinary two-bit Walsh
encoding maintains both counters explicitly. To
write a packed header table of Section 8, generate
its orientation once per header. Keep the two
parts of its corresponding full address, high tile
and low lane, separately. For each free body
coordinate precompute the two parts of its
one-coordinate mask. Use the counter enumeration
in Section 12 to visit the block representatives,
updating each part by XOR with the corresponding
part of a mask. The four addresses in its block
are obtained by the two packing-coordinate masks.
Each extraction has the same $O(m)$ bound.
Write the packed block at its ordinary binary
body rank, even when the scan visits the ranks in
a different order. The current counter's Gray word
is exactly that binary rank of the visited
representative in the body block coordinates.
Its address is the header-region base plus seven
times that rank. Multiplication by seven uses
three successive one-bit shifts and subtraction,
with $O(m)$ charged bit work. All writes and
packing arithmetic for the two layouts together
therefore cost $O(Nm)$, in addition to the
$2^s\operatorname{poly}(m)=o(N)$ orientation work.

For the small-zero-set region, use the Gray order
of Section 12 instead of the binary nullspace
coefficient order when packing its $R$ residues.
The separate tile and lane components can also
be precomputed for every one of its basis vectors.
Even any fixed polynomial in $m$ work per entry
of the exception regions totals $o(N)$ by the
strict entropy gap in Section 10. Their single
public code and field generation also takes
$o(N)$ work. The base fallback uses this
same two-plane setup without extra layouts.
Discard all temporary arrays and keep exactly
the persistent bit lengths in Section 10.
Total preprocessing for the two roles is now
$O(Nm)=O(n\log_2 n)$ bit operations, including
all precomputations and all explicit work.

## 12. Gray-order response and reconstruction

For a list parameterized by a binary word of length
$k$, use the binary reflected Gray order
$g(j)=j+(j\mathbin{\mathrm{\,shr\,}}1)$ for
$j=0,\ldots,2^k-1$, with $+$ here denoting XOR.
Successive words differ in exactly the position of the
least significant one of $j$ when moving from $j-1$
to $j$. To see this, XOR $j$ and $j-1$: the result
is a run of ones from the least significant position
through that position. XORing its one-bit shift
leaves just the indicated bit.

Maintain $j$ by a binary increment through its low
bits, stopping when the first zero bit is replaced
by one. Its stopping coordinate is precisely the
basis coordinate to toggle in the output.
Over $2^k$ increments the number of inspected
counter positions is at most $2^{k+1}+O(k)$,
since position $i$ is inspected at most $2^{k-i}$
times, with positions starting at zero. Each such
inspection has a charged $O(m)$ indexed update
or read. After an increment, fetch the one
designated length-$m$ basis vector, XOR it into
the current output address, and emit the next
entry using its addressed persistent cell.
These operations cost $O(m)$. In this manner
all addresses for an affine $k$-flat can be
generated with $O(m)$ amortized bit work per
point, plus polynomial initialization in $m$.
Each scan in retrieval enumerates its designated
list completely. The counter sum therefore bounds
the work of each such scan uniformly over all
inputs and masks.

The raw block for $v$ uses this order on the zero
coordinates of $c(v)$, with its one-coordinate
basis masks. The block lengths and their starting
offsets are identical to Section 1. To find a
needed raw occurrence, generate its original short
binary coordinate vector and solve $g(j)=x$ on
those coordinates by the prefix XOR from most
significant bit down to least significant. Add
that Gray-order index to the block base. The
client uses at most one raw occurrence from each
block in Section 3, and only a single occurrence
when $y\in E$. Their rank and arithmetic work
therefore cost $O(2^d\operatorname{poly}(m))$,
and storing all raw reply bits in an addressed
buffer is charged $O(m)$ per bit. Every original
raw read is still made and charged.

Use the Gray order of the canonical free-variable
coefficients for each Walsh response list, both
for the original subspace and for the feasible
headers' affine solutions. For a good header
use the representative list with the two packing
bits zero. Its current short block index is the
projection of the current representative onto
the other body bits. For each nullspace basis
vector precompute this projection and update it
along with the full address by XOR. The packed
block's starting bit address has the same
constant factor seven as above. Each packed
reply is therefore addressed with $O(m)$ amortized
bit work per block. For a bad header a two-bit
Walsh entry is addressed directly by the
generated binary index. The exception reply
is a sequential read of the region prepared
in Section 11, charging each bit and address.

The client reproduces the same scans of the
public systems. For a list with a starting vector
and basis vectors, compute the parity against
the actual target of the starting vector and
of every basis vector once per list. When a
basis vector is toggled, XOR its parity into the
running character sign. Entries of a packed
block use the two additional one-coordinate
sign changes, so the sign times each decoded
trit costs only a constant number of operations
besides the $O(m)$ addressing. The reconstruction
is the same field sum and raw subtraction.
Outputs from all the lists arrive in the canonical
order. The client can parse them from the public
lengths for $y$, with addressed input buffers
and every bit move charged. Each role's
persistent accesses and outgoing order are
functions of its own query, public input, and
local state, so the earlier correctness and the
complete one-server view distribution proof apply.

The code itself can be generated by evaluating all
integer scores of Section 1 with a Walsh transform
at each column choice. At step $j$, set $a_0=0$ and
$a_v=2^{j-w_j(v)}$ for nonzero $v$. Then
\[
 2 I_j(g)=3\sum_v a_v+\sum_v(-1)^{\langle v,g\rangle}a_v.
\]
The first term is constant, and the second is the
integer Walsh transform. Select the least minimizing
index, preserving the same code exactly. There are
$m$ steps and $d$ passes per transform of length
$2^d$. All its integer entries have $O(m)$ bits,
and the work per butterfly, including explicit
scratch bit addresses, is at most $O(m^2)$.
The whole code generation costs $O(2^d m^4)$
bit operations, also covering the weight updates.

All online list preparation, including solving
the equations at up to $2^s$ headers and
the possible choice of the finite field, takes
$O((2^d+2^s+2^u)\operatorname{poly}(m))$
work on each role and the client. The bit-widths
are the same as before. By $\xi<\theta$ and
$s\le m/2<\theta m$, this is $o(n^\theta)$
after the fixed powers of $m$. The remaining
online work, including all forward list scans,
reply bit buffering and client arithmetic, is
$O(T(n)m)$. The previous probe comparison
and exact storage accounting are unaffected
by the change of scan order. Thus $O(T(n)\log_2 n)$
is a joint bound on each online resource and
$O(n\log_2 n)$ on preprocessing. In the
structured table of Section 6 replace the
preprocessing envelope by $n\log_2 n$.
All other envelopes continue to hold for
this single protocol.
