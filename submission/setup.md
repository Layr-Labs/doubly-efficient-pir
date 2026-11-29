# Charged grouped setup with exact persistent states

Use the selected head and suffix in composition.md and the
standalone layouts in proof.md. The preprocessing below produces the same canonical
Walsh residues and the same addressed right encoding. Let
\(\ell=\lceil\log_2(n+1)\rceil\), and for a block put
\(M=2^p\), \(s=bM\), \(Q=2^b+1\), and \(\tau=b+1\).
Every contiguous transfer pays for its entire bit length,
plus the address bits and arithmetic that find its base.

## Global and local layout during a sweep

For \(s<\sqrt n\), use the ordinary addressed butterflies
and charge \(O(s\operatorname{poly}(\ell))\) work. Their total
volume is \(O(\sqrt n)\), since block sizes are distinct
powers of two within each of a constant number of component
widths. A larger block belongs to a component of length
\(l\ge\sqrt n\); its record width is proportional to the
bit length of \(l\). Thus \(p=\Theta(\ell)\) and
\(\tau=\Theta(\ell)\) by the width and volume bounds.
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
pages. Large blocks have \(b=\Theta(\ell)\), so their
directories cost \(O(bM)\), including every global address.
Small blocks use the direct charged procedure above. The
raw left copy over the full length costs \(O(n+\ell)\).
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
stride to a power of two. On a full group
\(p/128<Dt\le p/64\), so the table index shift, global
address bits and entire entry read each cost \(O(Dt)\). Building the table uses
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
field's full bits and address. A component of length \(l\)
has \(m\le l/b\) packed fields. If \(l\ge\sqrt n\), then
\(b=\Theta(\ell)\) and every \(O(m\ell)\) pass costs \(O(l)\).
For \(l<\sqrt n\) take the direct \(O(l\operatorname{poly}(\ell))\)
charge, which is subleading over the bounded number of
components. Process the bitmap and rank directory
sequentially with a carry counter and emit their bits in
contiguous addressed pages or fixed-width records. This
takes \(O(m\ell+l)=O(l)\) per large component and the same
direct bound per smaller component.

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
all addressed key and threshold work cost \(O(m\ell)\).
This is \(O(l)\) in a large component with \(b=\Theta(\ell)\),
and subleading by the same direct bound in the smaller ones.
Write the exact final state using contiguous payload fields
and metadata pages with their charged base addresses.
Discard every scratch key, table, tape and directory.
There is no additional persistent bit on either server.


## Writing the compacted head

At the final composed head, use the same ordinary modulus
\(Q=2^b+1\) and the full grouped Walsh transform before
compaction. The exact public list \(F\) is sorted in the
charged planning stage. Scan the transform and that list
in ordinal order. Every retained residue below \(M\)
marks its addressed position in an \(M\)-bit scratch
bitmap. This takes at most one \(O(\ell)\)-bit addressed
update per word, with the entire field transfer included.
An \(O(M\ell)\) scan finds the first absent label.
Write its \(q\)-bit position, then scan the retained
residues in the same order and write their \(b\)-bit ranks
after comparing with the label. Each pass takes
\(O(M(\ell+b))=O(bM)\), since \(b=\Theta(\ell)\) on that
head. The sorted omission list is traversed by advancing
a public pointer, and all transform input, transfers,
bitmap writes, comparisons, rank conversions and
addresses are charged.

The ordinary suffix keeps its existing packed encoded
fields at the new exact prefix boundary. Skip its public
omitted frequency during the scan when it applies.
The standalone direct singleton and two-word sum have
addresses based on their precomputed public layout.
Their fixed fields take \(O(b+\ell)\) work to form;
the two-word sum takes one ordinary odd-ring addition.
All ordinary codec passes fit the bounds above at their
actual survivor counts. The head preprocessing adds only
linear work beyond grouped transformation, so the total
remains \(O(n\ell/\log_2\ell)\). Release all temporary
state at the end of setup.


## Writing the narrower ranked bins

Only when a smaller-width dyadic partition is chosen,
use its ranked group layout from composition.md. All
these widths lie between \(\max(3,\lceil\ell/3\rceil)\)
and \(\ell\), so they are also proportional to the
whole address length. The grouped transforms apply
unchanged to every transformed cube. A direct block
requires only the existing left copy.

In a bin of \(2^h\) logical slots, initialize a scratch
bitmap of \(2^h\) possible missing labels. Scan the
surviving ordinary residues, marking those in the label
range, and choose the first unset position by a local
scan. Emit the \(h\)-bit label and the surviving
canonical and ranked fields with their charged widths.
A sorted omission pointer skips the removed positions.
All label scans over one cube visit at most \(M\)
scratch slots, and all reads, writes, comparisons and
addresses cost \(O(M\ell)=O(bM)\) by the alternative
width guard. Keep at most one scratch bitmap at a time
and discard it after encoding. Thus the exact ranked
state adds linear work to the grouped Walsh setup and
the final preprocessing envelope is unchanged.
