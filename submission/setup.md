# Uniform packed transform with growing ring words

Write $\ell=\lceil\log_2(n+1)\rceil$, and for a component keep
the notation $s=bM$, $M=2^p$, $Q=2^b+1$ from proof.md.
A residue has width $\tau=b+1=\Theta(\sqrt{\log_2 s})$.
Addition or subtraction modulo $Q$ is a ripple-carry
calculation and a comparison and correction on $O(\tau)$ bits.
An ordinary Walsh butterfly uses one of each.
Preprocessing executes both role setups deterministically and
leaves only the raw input array and the stored residue arrays.

Use the straightforward per-record transform on $s<\sqrt n$
or when the parameters below are too small. Form input digits
and run $p$ sweeps, each with $M/2$ pairs. Addresses have
$O(\ell)$ bits, and each pair costs $O(\ell+\tau)$, including
reads, writes, arithmetic and addressing. The total work for
all $s<\sqrt n$ is $O(\sqrt n\,\ell^2)$ using the geometric
size sum. The comparison $s<\sqrt n$ is done by squaring.

On larger components put
\[
 B_0=2^{\lfloor\log_2(p/(64\tau))\rfloor},
 \quad W=\tau B_0,
 \qquad g=\left\lfloor(\log_2 B_0)/2\right\rfloor .
\]
Use this mode if $B_0\ge4$ and $g\ge1$, computed by integer
comparisons. Otherwise use the ordinary transform. For
$s\ge\sqrt n$ and all sufficiently large $n$, $p=\Theta(\ell)$,
$\tau=\Theta(\sqrt p)$, $B_0=\Theta(\sqrt p)$, $g=\Theta(\log p)$
and $W=\Theta(p)$ with $W\le p/64$. The power $B_0$ divides
$M$ throughout this mode. Regard the transform array as words
of $B_0$ consecutive residues in integer order. Read and write
a whole $W$-bit word in $O(\ell+W)=O(p)$ charged operations
including its address. Since $b$, $B_0$, and $B_0/B$ are
powers of two, every physical stride $bB_0$, $W=(b+1)B_0$
or $W/B=(b+1)(B_0/B)$ is a power of two or a sum of two
powers of two. Multiply an integer cell index by its stride
using shifts and at most one binary addition, plus the bank
base if needed. This costs $O(p)$ for global or lookup
indices and $O(\log p)$ for local field indices. Form the
initial words and the raw
copy by contiguous chunks and bit streams. At most $O(p)$
operations per word are needed to read its $bB_0$ input bits,
insert a leading zero into each residue, and write both forms.
This costs $O(Mp/B_0)=O(s)$.

First apply the Walsh transform to the lowest $\log_2 B_0$
coordinates within each word. Use one lookup table covering
all $W$-bit input patterns. Then partition the remaining
coordinates into groups with $g$ coordinates each, allowing
the final group to be shorter. During the sweep for a group
of size $g'$, let $B=2^{g'}$. For each assignment to the other
upper coordinates, collect the $B$ global words varying these
$g'$ coordinates, as $B$ rows. Each row has $B_0$ residues.
Split it into $B$ fields of width $W/B$, sequentially from the
copied word. Write them to a temporary $B$ by $B$ bank. A field
fits an integral $B_0/B$ residues. The two temporary local
banks have tagged binary indices of $O(\log p)$ bits.

For each of the $B$ field positions concatenate the $B$
matching fields from the local rows, giving $W$ bits. A second
lookup type applies the length-$B$ Walsh transform independently
in each of its $B_0/B$ residue lanes. Split the result into
the corresponding fields of the output bank, assemble the
$B$ rows, and write those global words back. For each row
or field-position batch the charged work is
$O(p+W+B\log p)=O(p)$, since $B\le\sqrt{B_0}$.
This includes all addressed field copies, assembly and the
$O(p)$-bit global and table addresses. A tagged bank address
consists of a constant-size bank identifier and the index in
that bank. No large uncharged bit-arithmetic instruction is
used. Enumerating the groups and row addresses costs $O(p)$
per global word, by filling the fixed and varying coordinate
positions. Hence each sweep costs $O(Mp/B_0)=O(s)$.

Build each lookup before use by enumerating every $W$-bit
pattern and computing the specified transform by ordinary
butterflies, constructed for this component's $Q$ and group
size. Substitute canonical zero for any invalid input residue.
These cases do not occur on actual transforms. Each entry
costs $\operatorname{poly}(p)$ bit operations including its
input and output transfers, explicit addresses, within-entry
copying and modular arithmetic. There are at most $p+1$ lookup
builds, including any repeated group-size lookup, with total
generation at most $2^{p/64}\operatorname{poly}(p)$. Recycle
one current lookup bank after each sweep. The
lowest-coordinate and group sweeps implement exactly the tensor
Walsh factors for disjoint coordinate sets, so the output
array is precisely the required transform. Its $W$-bit words
are just contiguous chunks of the final $(b+1)$-bit fields.
Any copy to final storage costs $O(s)$.

There are $O(p/\log p)$ sweeps on large components. Summing
their costs gives $O(n\ell/\log\ell)$, since $p=\Theta(\ell)$
there and true sizes sum to at most $n$. The lookup terms
sum to $O(n^{1/64}\operatorname{poly}(\ell))$ by the geometric
size sum and are lower order, as is the direct work on small
components. The finitely many small thresholds in the large
case do not affect the asymptotic bound. The raw copy, offsets
and representation lengths are public or sequential to compute;
the code and offset lists are regenerated online and need no
persistent table. Including all data copies and setup arithmetic
gives $P=O(n\log_2 n/\log_2\log_2 n)$.
