# Batched Walsh setup with an explicitly charged lookup table

For a large component let $\tau=\lceil\log_2 Q\rceil$
be its constant residue bit width and $M=2^p$ its
record count. All the alphabets in the selected
portfolio are fixed. This setup uses
\[
 B_0=2^{\lfloor\log_2(p/(64\tau))\rfloor},
 \qquad W=\tau B_0,\qquad
 g=\left\lfloor\frac12\log_2 B_0\right\rfloor .
\]
Use the previous setup where $B_0$ or $g$
is too small, or where $p<(\log_2 n)/2$. At large widths $W$
is of order $p$ and at most $p/64$.
Store consecutive words of $B_0$ residues in
logical address order, with $\tau$ bits per slot.
Input formation and zero fill use sequential bit
streams or contiguous packed transfers. Every
transfer is charged its data width plus the
address length. The buffers use a constant
number of tagged banks with independent binary
indices. Sequential copying advances through
the bits of the received word, splitting at
public field boundaries without repeatedly
shifting a full word. Input formation costs
$O(M)$ bits of work with these charges.

First transform the $\log_2 B_0$ lowest logical
address coordinates in each word. Partition all
remaining coordinates into consecutive groups
of $g$ bits, possibly with a shorter last group.
For a group of size $g'\le g$, put $B=2^{g'}$.
At each assignment to the complementary upper
coordinates, collect the $B$ global words varying
these selected $g'$ bits. Conceptually they are
$B$ rows, each of $B_0$ residues. Read each
$W$-bit row in one charged packed access. Its
address has $O(p)$ bits, so the charge per row
is $O(p+W)=O(p)$.

Split a collected row into $B$ consecutive
fields of $W/B$ bits in a temporary word bank.
This bank has $B^2$ cells of that width and its
own binary indices of length $O(\log_2 p)$.
There is one constant-size bank identifier in
addition to the index. Splitting is linear bit
copying from the returned word, with one
small-bank address per field. Its total charge
per row is $O(W+B\log_2 p)=O(p)$.
For each of the $B$ field numbers, read that
field from all $B$ local rows, concatenate the
$W$ bits, and look up its transformed value.
The lookup applies the length-$B$ Walsh map
independently to each of the $B_0/B$ residue
lanes in the field. Scatter the result into
the corresponding fields of a temporary output
bank, then assemble each output row in order.
Each batch reads and writes its $W$ data bits
with $O(B\log_2 p)$ local address cost and an
$O(p)$ charged table address. Since $B\le
\sqrt{B_0}$, the entire $B$-row transform takes
$O(Bp)$ work, including the global output writes.
Both scratch banks are transient and have
$O(p^{3/2})$ data bits.

For every used group size, including the
first low-coordinate transform, explicitly
construct a table over all $2^W$ input bit
patterns. Each entry is computed by ordinary
Walsh butterflies on the appropriate fixed
lanes, substituting zero for an invalid residue
encoding. These are setup tables, each using
$2^W\operatorname{poly}(p)$ generated bits and
charged work, rather than an assumed lookup
oracle. Their total work and temporary size
are negligible compared with $M$ asymptotically.
The modulus is always a fixed constant.
Only legal encodings occur in the actual
transform. Each sweep applies exactly the
tensor Walsh factors on its coordinate group,
so the result is the full transform.
There are $O(p/\log_2 p)$ group sweeps of
$O(M)$ charged work each. This proves
$O(Mp/\log_2 p)$ total transform work.
No global address permutation is needed
between sweeps because the same low
word coordinates stay packed throughout.

## Temporary frequency coordinates and layout scans

Keep the original balanced logical address map $J$.
Let $U_0$ be the coordinate subspace of the fixed
Walsh prefix, of dimension $K_0$ (at most 64).
Use $J=I$ in the ordinary layouts.
Row reduce a basis of $J^{-T}U_0$ to vectors
$q_i=e_{j_i}+u_i$ with distinct pivots $j_i$.
Each $u_i$ vanishes on every pivot coordinate.
Let $L=I+\sum_i e_{j_i}u_i^T$ and let $P_0$
permute the pivot coordinates to the prefix via
at most $K_0$ swaps. Put $A=P_0L$.
The added matrix in $L$ squares to zero,
and $L^Te_{j_i}=q_i$. Thus
$V=A^{-T}J^{-T}$ maps $U_0$ onto $U_0$.

After forming the original logical vector, permute
the temporary transform input to
$D'(z)=D_{\rm log}(A^{-1}z)$.
Each of the $K_0$ shears in $L$ changes one bit
$j_i$ by the parity of the coordinates in $u_i$.
When that changed bit is above the packed word
coordinates, take the two words differing in
$j_i$ together. Their controlling upper parity
is identical, since $u_i$ excludes $j_i$.
For each upper parity, a fixed mask identifies the
lanes to exchange, and processing the pair costs
$O(p)$ with its addresses. For a changed bit
inside the word, choose one of two fixed lane
permutations using its upper parity. Compute
that parity in $O(p)$ and move the lanes in a
local bank with $O(\log_2 p)$-bit addresses,
for $O(p\log_2 p)$ work per word.
A coordinate swap above the word permutes word
addresses, and a swap inside the word permutes
lanes. A swap crossing the boundary takes pairs
of words at the two values of its upper bit and
routes each lane according to its original lower
bit, charging the same local-address bound.
Write each pass to a separate temporary packed
bank. These are a fixed number of full passes
costing $O(M\log_2 p)$ in total.

Apply the batched transform to $D'$.
For each physical frequency $x$,
$\widehat D(x)=\widehat D'(Vx)$.
Map every prescribed packing subspace $H$ to
$VH$ and every affine coset to its image.
This preserves sizes, inclusions, and all
coset partitions, and each mapped subspace
still lies inside the prefix. Map the original coset representatives and
ordered basis vectors under $V$. Apply the
original fields and labels to the resulting
ordered lanes. The transformed suffix indexes the prefix cubes.
Write $V$ in prefix/suffix blocks as
$\left(\begin{smallmatrix}B&C\\0&D\end{smallmatrix}\right)$.
For transformed suffix $s$, the image of the
original prefix-zero representative has prefix
$CD^{-1}s$. Precompute the $K_0$-bit columns of
$CD^{-1}$ in polynomial work in $p$. During
sequential suffix enumeration, update this
prefix by XOR on binary counter toggles. There
are amortized $O(1)$ toggles per suffix, each
with $O(\log_2 p)$-bit local addressing. This
provides the translated original lane ordering
for every cube within the scan bound. The client keeps
the physical frequencies for all phases.
The server updates transformed frequencies
using public $V$ columns on the original Gray
toggles, at $O(p)$ bit work per emitted address.
Every query has the same field selection and
lengths. Original raw addresses, masks, and
component choices are preserved. Finite compact
layouts retain their existing setup.

For every fixed orientation, all its
packing in a full prefix cube uses a
fixed rule, independent of the suffix.
For each such array collection, scan the
logical transform in groups containing
one whole prefix cube or one whole
packed word, whichever is larger. Both
lengths are powers of two in residues and
align in the array. The packed reads
cost $O(M)$ including global addresses.
Each group fits in a temporary bank of
size $O(p+2^{K_0})$ bits with index length
$O(\log_2 p)$ for fixed $K_0$. Compute
its constant-width radix fields with
$O(\log_2 p)$ charged local work per
input symbol up to a fixed factor.
Append output fields in logical suffix
order and write consecutive $O(p)$-bit
blocks, with the global address costs
again amortized across those data bits.
The number of orientation arrays and
levels is constant, including the shared
low levels. Their full layout construction
therefore costs $O(M\log_2 p)$, absorbed
by $O(Mp/\log_2 p)$.
All temporary transform tables, quotient
arrays, and scratch banks are released.

The batched components have $p\ge(\log_2 n)/2$,
so global addresses still cost $O(p)$ bits for
their packed passes. Smaller components have
$M<\sqrt n$. Their total length is $O(\sqrt n)$
because the residual power sizes decrease
geometrically and there are at most three other
parts in the selected partition. The older
setup costs at most $O(M\operatorname{poly}(\log_2 n))$
on each, including global addresses and the
bounded-width compact layouts. This contributes
$o(n\log_2 n/\log_2\log_2 n)$ overall.
For large widths $M=\Theta(s)$ and
$p=\Theta(\log_2 s)$ for component length
$s$. Summing the displayed setup costs and
the charged public plan generation gives
\[
                     P(n)=O\!\left(
                  \frac{n\log_2 n}{\log_2\log_2 n}
                                  \right)
\]
eventually. The original raw and spectral lengths and
probe counts apply on every query branch.
The structured resource envelope remains
$n\log_2 n$, with growth index one.
