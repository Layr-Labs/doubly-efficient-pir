## 17. A single flag that shortens a four-trit read

The two layouts of Section 16 can share the coefficient
records themselves. Each Walsh coefficient has its two bits
from Section 15: a root bit and an activation bit. To read a
group of four arbitrary such records in at most seven probes,
one additional bit for the entire group suffices. This
procedure makes no assumptions on the four root bits
corresponding to inactive entries.

In the fixed increasing order of the four positions, write
the activation mask as the integer
$a=a_0+2a_1+4a_2+8a_3$. Store one flag equal to one for
$a\in\{3,5,6,7,11\}$, zero otherwise. The group decoder
first reads the flag, then uses one of the following decision
trees on the four activation coordinates. A nonleaf
$(j,L,R)$ reads $a_j$ and continues to $L$ for zero and
$R$ for one. A leaf is the inferred activation mask.

```
flag 1: (0,6,(2,(3,3,11),(1,5,7)))
flag 0: (0,(1,(2,(3,0,8),(3,4,12)),(2,(3,2,10),14)),
           (1,(2,(3,1,9),13),15))
```

For each mask the tree in its flag branch has that mask as
its leaf. This follows by substituting its four bits into
the displayed tree. For each leaf the required probes after
the flag equal its depth plus its number of nonzero bits:
read one root bit at each active position and return zero
at each inactive position. In mask order from 0 to 15,
these sums are
`4,5,5,5,5,5,3,6,5,6,6,6,6,6,6,6`.
In particular, including the flag, at most seven bits are
probed. The selected root bits and the recovered activations
give the four exact residues. It sends the same seven-bit base-three encoding. All finite
maps and bounds here are independent of the ambient size.

## 18. One array of records and one array of flags

Keep the two public header sets, pair choices and branch
schedule of Sections 8–10. Use the first header layout to
choose the root and activation bits of each coefficient:
for every first-layout block of four coefficients, apply
Section 15. Store the resulting bits for coefficient $u$
at addresses $2u$ and $2u+1$ of a single array of $2N$ bits,
where $u$ is its ordinary binary index. A block no longer
occupies consecutive positions, but its four pairs of
addresses come from its representative with the two
packing coordinates set to zero. Set those coordinates to
each of the four suffixes to obtain the four indices.

For each block in the second header layout store only the
one flag of Section 17, indexed by the same header and body
block rank as before. It depends only on the four Walsh
coefficients' activations. There are $N/4$ such flags. Keep
all small-zero-set exceptions unchanged, and use the
unpacked fallback unchanged. The resulting stored length on
the Walsh server is $9N/4$ plus the exception regions in
packed mode. The aggregate length on the two servers is
$13N/4$ plus those regions. This saves exactly $7N/4$
persistent bits relative to Section 16 in every packed
size.

For a good header of the first layout, read the four
root bits and the three selected activation bits from the
coefficient array, using the batch decoder of Section 15.
For a good header of the second layout, read the flag and
apply Section 17, using the same array for the individual
bits. The root assignments made when encoding blocks for
the first layout are unrestricted as needed for this second
batch decoder, because it requests their values only on
active coordinates, where they are fixed by the trit.
For a bad header of either layout, enumerate its individual
coefficients and read each coefficient's two bits directly
by the ordinary index. No flag is needed on an individual
read. Each good second-layout block uses at most seven
charged probes. All replies have the
same content and length as in Sections 15–16, including
the unchanged exception, fallback and length-zero branches.
These replacements never increase the probe count for
any database and masked query. On a nonempty Walsh
branch, every group of up to four residues requires at
least one stored-bit probe. Thus the worst-case count
still has order $n^\theta$. The communication length is
identical to that in Section 16, with the same direct
$O(n^\theta)$ bound, even when a block sends seven bits
after fewer than seven probes. The local read addresses
and their lengths are deterministic from the local query
and stored data, preserving complete view privacy.

The four indices and their bit addresses take a constant
number of $O(m)$-bit Boolean operations, one-bit shifts
and additions, using precomputed coordinate masks for a
header. For the second layout the flag rank is the
concatenation of the header and the projected body rank
already maintained in Gray order in Section 12. The region
base needs one $O(m)$-bit addition. No nonlinear computation
on an index occurs inside either batch scan. A bad header
needs only its ordinary Gray index, shifted one bit for
each record's initial address. All addressed probes, the
flag accesses and reply processing cost $O(m)$
per scheduled block or individual residue. Public header
processing and all other work retain the previous bounds.

During setup generate the temporary Walsh planes as in
Section 11. For each first-layout block read the four
residues from temporary storage, calculate its root and
activation assignments, and write their scattered records
as just described. For each second-layout block compute its
flag from the same four temporary residues by inspecting
their activations. Both scans use the same fixed header
regions, projected ranks and Gray binary-address updates as
in Sections 11–12. Each scheduled block entails a constant
number of $O(m)$-bit operations and addressed reads and
writes, so setup is $O(n\log_2 n)$ including the unchanged
exception work. The coefficient array, flag array and the
exception regions are the Walsh server's entire persistent
state at packed sizes. All six structured envelopes
continue to follow for this single protocol.
