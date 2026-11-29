# Charged grouped setup with exact persistent states

Use the chosen local widths, blocks and raw left layout from
proof.md. The preprocessing below produces the same canonical
Walsh residues and the same addressed right encoding. Let
\(\ell=\lceil\log_2(n+1)\rceil\), and for a block put
\(M=2^p\), \(s=bM\), \(Q=2^b+1\), and \(\tau=b+1\).
Every contiguous transfer pays for its entire bit length,
plus the address bits and arithmetic that find its base.

## Global and local layout during a sweep

For \(s<\sqrt n\), use the ordinary addressed butterflies
and charge \(O(s\operatorname{poly}(\ell))\) work. Their total
volume is \(O(\sqrt n)\), since all block sizes at the same
record width are distinct powers of two. For a larger block,
\(p=\Theta(\ell)\) and \(\tau=\Theta(\ell)\) by the width bounds.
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
pages. Both have \(O(n)\) setup cost because \(b\ge2\ell\).
Read and extend each input field with a canonical zero high
bit. Global word addresses, shifts and entire field transfers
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
\(0\le L<2^b\) and \(|H|\le D\). Reduce \(L-H\) into
\([0,Q-1]\) with a constant number of modulus additions or
subtractions because \(D\le 2^b\). This takes \(O(b)\)
bit work. Linearity and \(2^b\equiv-1\pmod Q\) establish
the canonical residue for every output. The same computation
for modulus \(2^b-1\) would instead fold \(L+H\).

There are \(M/D\) batches, each costing \(O(D\tau)\)
for transfers, \(J\) gathers and signed lookups, and
recombination. One sweep costs \(O(s)\), and there are
\(O(p/\log p)\) full groups. The final shorter group can
use direct butterflies on locally stored whole residues
at \(O(s\log p)\) work, subleading to these full groups.
The fixed groups act on disjoint coordinates, and their
composition gives exactly the ordinary canonical Walsh array.
Thus transform work over all large blocks is
\(O(n\ell/\log\ell)\). The small blocks and all tables,
directories and deterministic public planning are subleading.

## Encoding the exact-size right state

Compute the fixed integer codec guards and layout strides
in polynomial bit work in the public logarithm. Charge
initializing padded scratch slots and zero fill to the
same linear scans below.

Scan the canonical residues by contiguous fields, append
ordinary payload records in order, and collect sentinel
positions as sorted keys in temporary padded words. The
fixed-length base tables, the input field reads and every
written field use \(O(\ell)\) work each, including that
field's full bits and address. There are \(m\le n/b\)
fields, so the scan costs \(O(n)\).
Process the bitmap and rank directory sequentially,
using a carry counter and emitting their bits in
contiguous pages or fixed-width records with charged
base addresses. With at most \(m\) positions, their
total work is \(O(m\ell+n)=O(n)\).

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
all addressed key and threshold work are \(O(m\ell)=O(n)\).
Write the exact final state using contiguous payload fields
and metadata pages with their charged base addresses.
Discard every scratch key, table, tape and directory.
There is no additional persistent bit on either server.
