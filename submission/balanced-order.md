# A public address order that balances every raw subspace

For sufficiently wide padded two-bit components, also
try a balanced address order. Retain the 32 Walsh
prefix coordinates and their nine-dimensional space
$P$ from layouts.md. On disjoint suffix coordinates
fix 16 ordered groups of 17 coordinates each. Impose
one even-parity equation on the codeword in each group.
Use a canonical generator onto the direct product
of $P^\perp$ and these 16 even subspaces, padded with
zero rows up to the chosen message dimension. This
prescribed block has 304 coordinates and rank 279.
Try each of the two adjacent dimensions eligible
for the fixed Walsh layout if $d\ge279$ and $p\ge304$.
Use the ordinary conditional expectation of $A^-$
on the remaining columns, and discard a candidate
if its selected volume $A^-\ge M$.

The dual of the prescribed codeword space is the
direct sum of $P$ and the 16 disjoint all-one
checks. Expanding the negative moment just as for
the ordinary prefix gives
\[
 A^-\le\kappa'2^d(3/2)^p,qquad
 \kappa'=\kappa(1+3^{-17})^{16}
             <\kappa(1+10^{-6}).
\]
The last comparison is rational. For example, write
$t=3^{-17}<10^{-8}$, use
$\binom{16}{j}t^j\le(16t)^j$, and bound the
positive sum past 1 by $16t/(1-16t)<10^{-6}$.
Both dimensions eventually meet all eligibility
conditions, including $A^-<M$. The added suffix
equations do not affect the Walsh layout space,
since $P$ remains supported on the initial 32
coordinates.

Let $H(x)$ list the parities of the 16 groups of a
physical record address $x$. Define its logical
rank $J(x)$ by putting these 16 bits first in
decreasing significance, followed by the remaining
physical bits in their ordinary order after dropping
one fixed coordinate of each group. One recovers each
dropped bit by subtracting the other bits of its group
from its parity. Thus $J$ is an invertible binary
linear map, applied in $O(p)$ bit operations in
either direction. Define the padded vector $D(x)$
as the logical record at $J(x)$, with public zero
fill and the same one-bit final record convention.

Every nonzero codeword has even weight on each
17-coordinate group, so some coordinate in the
group has codeword bit zero. Consequently each
of the 16 output parities has a distinct free
coordinate on the coordinate subspace
$E_v=\{x:x\odot c(v)=0\}$. The restriction of
$H$ to $E_v$ is onto. All its fibers have equal
size $|E_v|/2^{16}$, also on every translate
$r+E_v$. The first $\lceil s/2\rceil$ logical
records occupy at most
$\lceil\lceil s/2\rceil/2^{p-16}\rceil$
whole high-parity buckets. With
$u=s/(2M)$ and
\[
 \rho=\frac{\lceil\lceil s/2\rceil/2^{p-16}\rceil}{2^{16}}
 \le u+2^{-16}+\frac1{2M},
\]
summing over the translated subspaces proves
a uniform raw-probe upper $B_{\rm bal}=2\rho A^-$.
There are at most two real bits per included record.
The repeated volume only upper bounds the count.
The actual raw role enumerates the same distinct
offset list as in proof.md, translates each entry,
applies $J$, and reads the existing real bits.
The client's reconstruction applies the same map.
The advertised integer raw upper is public and
can be used in trial comparisons without computing
an exact maximum over translations.

The raw state still stores only the real bits in
logical order. The Walsh setup obtains $D$ by
$M$ addressed applications of $J$ and zero fill,
paying $O(Mp)$ work. It computes the same fixed
wide Walsh representation on the physical cube.
The client maps its logical target record by
$J^{-1}$ before masking. This public bijection
preserves the uniform marginal queries and
the punctured-flat identity. The raw probe work,
client parsing, and target conversion add at most
$O(p)$ work per examined offset or symbol.
All remaining algorithms, including selection
of the final public plan, keep their prior
bounds.

In the direct phase formula of rates.md, this
balanced trial has effective weighted factor
$a=\rho\kappa'/\kappa$. For all sufficiently large
$M$, uniformly in $u\in[1/2,1]$,
\[
 a\le u+2^{-15}.
\]
Indeed $(1+10^{-6})(u+2^{-16}+1/(2M))$
is at most $u+2^{-15}$ eventually. The chosen
layout uses the ordinary direct bound if it
is better. The comparison to the balanced
bound therefore holds for the final public
selection as well.
