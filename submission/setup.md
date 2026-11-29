# Charged grouped setup with exact persistent states

Use the selected head, suffix and standalone widths and
partitions in proof.md and composition.md. This procedure
produces the same selected canonical spectra and addressed
encoding. Let \(\ell=\lceil\log_2(n+1)\rceil\) for the whole input.
For a nontrivial transformed block put \(M=2^p\), \(s=bM\),
and \(\tau=b+1\) for the temporary field width. Work modulo
\(Q=2^b+1\) for ordinary blocks or \(Q=2^b-1\) for the
selected funded head. A direct singleton field is copied raw.
Every contiguous transfer pays for its entire bit length,
plus the address bits and arithmetic that find its base.

## Global and local layout during a sweep

For \(s<\sqrt n\), use the ordinary addressed butterflies
and charge \(O(s\operatorname{poly}(\ell))\) work. Their total
volume is \(O(\sqrt n)\), since all block sizes at the same
record width are distinct powers of two, with only a
constant number of independently partitioned components.
For a larger block, its component length is also at least
\(\sqrt n\), so its local logarithm is of order \(\ell\).
Thus \(p=\Theta(\ell)\) and \(\tau=\Theta(\ell)\) by the
width bounds. This includes the head, whose width is
also of order \(\ell\).
Set \(t=\lceil\log_2p\rceil\) and
\[
 g=\lfloor\log_2(p/(64t))\rfloor,\qquad D=2^g .
\]
Use the ordinary branch if these parameters are undefined,
\(g<1\), \(b<t\), or \(D>2^b\). All guards pass uniformly in
the large blocks past a fixed length. The direct branches at
smaller lengths fit a fixed enlarged constant in the envelope.

Use one contiguous \(\tau\)-bit temporary field per frequency
slot, including for record widths above \(p\). Store its
base in a scratch directory of \(O(\ell)\)-bit entries with
power-of-two padded strides. Build it by adding the field
length once per entry and emit the raw left copy in contiguous
pages. For large blocks the setup cost of the directories is
\(O(s)\) since \(b=\Theta(\ell)\). On smaller blocks use
the direct charge already included above. The raw copy
of the whole input costs \(O(n+\ell)\).
Read each ordinary input field, or its relabelled funded
value, and extend it with a zero high bit. Global word addresses, shifts and entire field transfers
then each cost \(O(\ell)\); no individual field is a free
unit-cost access. All scratch arrays have addresses with
\(O(\ell)\) bits.

Partition the \(p\) coordinate stages into full groups of
\(g\) stages and a final group of fewer stages. For a group,
fix the coordinates outside it and collect the \(D\) varying
fields into a local bank. In a field split the canonical
residue into \(J=\lceil\tau/t\rceil\) little-endian
\(t\)-bit limbs, padding the last limb with zeros. For one
limb position gather the \(D\) unsigned limbs in coordinate
order. Read the signed integer length-\(D\) Walsh transform
of this vector from the table below. Scatter its outputs
to the local bank at the same limb position. The local bank
and its stride-padded field-base directory have size
polynomial in \(p\), so their addresses have \(O(\log p)\)
bits. Compute the fixed address geometry once per group
in polynomial work. Gather and scatter cost \(O(Dt)\) bits
of work each, including per-limb address formation and copies.

## Signed limb table and canonical recombination

Construct the lookup by enumerating its \(2^{Dt}\) input
patterns and applying the ordinary signed integer butterflies.
Each output limb fits in \(t+g+1\) signed bits. Pad the result
stride to a power of two so the table index shift and the
entire table entry read cost \(O(Dt)\). Building the table uses
at most \(2^{p/64}\operatorname{poly}(p)\) work, negligible
over every full group and every block.

For a particular output let \(u_j\) be its signed limb
values. Its full signed value before reduction is
\(Z=\sum_j2^{jt}u_j\), with \(|Z|\le D2^b\).
Propagate signed carries from the lowest limb upward,
emitting the low \(t\) bits each time and passing the
floor quotient as the next carry. The carry absolute
value is at most \(D\), since
\(|u_j|\le D(2^t-1)\). Each iteration takes \(O(t+g)=O(t)\)
bit work, including local addresses. The resulting signed
integer has \(O(b)\) bits. Write \(Z=L+2^b H\) with
\(0\le L<2^b\) and \(|H|\le D\). In the ordinary ring reduce \(L-H\), and in the funded
ring reduce \(L+H\), into the respective canonical range.
A constant number of modulus additions or subtractions
suffices because \(D\le2^b\), so reduction costs \(O(b)\).
The signed Walsh linearity and the two relations
\(2^b\equiv-1\) and \(2^b\equiv1\) in their respective
rings give the canonical residue of each output.

There are \(M/D\) batches, each costing \(O(D\tau)\)
for transfers, \(J\) gathers and signed lookups, and
recombination. One sweep costs \(O(s)\), and there are
\(O(p/\log p)\) full groups. The final shorter group can
use direct butterflies on locally stored whole residues
at \(O(s\log p)\) work, subleading to these full groups.
The fixed groups act on disjoint coordinates, and their
composition gives the canonical Walsh array in the selected ring.
Thus transform work over all large blocks is
\(O(n\ell/\log\ell)\). The small blocks and all tables,
directories and deterministic public planning are subleading.

## Encoding the exact-size right states

The ordinary codec below operates on its actual packed prefix;
its optional direct singleton is written at the next public
bit position with no codec metadata.

Compute the fixed integer codec guards and layout strides
in polynomial bit work in the public logarithm. Charge
initializing padded scratch slots and zero fill to the
same linear scans below.

Let \(l\) be the ordinary component length and \(m\) the
number of fields in its packed prefix. Scan the canonical
residues by contiguous fields, append the ordinary payload
in order, and collect sentinel positions as sorted keys in
padded temporary words. The field reads and writes, padded
base entries and charged addresses cost \(O(\ell)\) per
field. When \(l\ge\sqrt n\), its width is
\(b=\Theta(\ell)\), and \(m\le l/b\), so this work is \(O(l)\).
For shorter components the charged direct procedure costs
\(O(\sqrt n\operatorname{poly}(\ell))\) in total.

Process the bitmap and rank directory in order with a
full-width carry counter and emit their bits in contiguous
pages or fixed-width records. Charge their base addresses,
padding and every transferred bit. The work over the
large ordinary components is \(O(m\ell+l)=O(l)\) per
component. The short components use the same direct
bound above.

For the threshold variant, group the sorted keys by their
public bucket prefixes in order. Prefix directory entries
fit \(O(\ell)\) bits; there are \(O(m)\) buckets, including
empty ones. In each bucket walk the specified binary
midpoint search tree once. Each pivot uses its real boundary
keys as well as its own. Read each of these contiguous
\(O(\ell)\)-bit keys using its charged padded temporary
address, compare the keys bit by bit for the required
prefix length, and write the threshold record into a
padded temporary slot by the pivot's rank. The tree visits
each pivot once, and its interval counters, stack pushes
and pops cost \(O(\ell)\) per pivot. A final scan emits
these records in the required rank order. Both scans and
all addressed key and threshold work for each component are
linear in its length with component-local addresses. With
whole-input addresses the same conclusion holds on components
of length at least \(\sqrt n\); smaller ones use the subleading
direct charge above.
Write the exact final state using contiguous payload fields
and metadata pages with their charged base addresses.
Discard every scratch key, table, tape and directory.
There is no additional persistent bit on either server.

In a funded head, initialize one bit flag for every eligible
absent label, scan the head words and mark the eligible
values present. Each update pays one \(O(\ell)\)-bit address,
and reading and comparing the head records cost \(O(b)\)
work apiece including their contiguous transfers. Scan
for the first absent label, and relabel the words by
a serial comparison and subtraction on each word.
All flag, scan, relabeling and copy costs are \(O(bM)\)
for the head since \(b\ge2\ell\). Compute its shortened
radix spectrum by the signed-limb sweep modulo \(2^b-1\).
Write the actual label and canonical fields in their chosen
positions. This writes the same funded head state as before.

The width, rank and mode selection uses its earlier
\(O(n^\theta\operatorname{poly}(\ell))\) deterministic
public computation. Since \(\theta<1\), this is subleading.
The combined setup of the actual components therefore
costs \(O(n\ell/\log\ell)\). Both final states have exactly
the same bit layout as in the direct singleton parent.
