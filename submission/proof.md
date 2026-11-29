# Local exact-state Walsh component

The outer protocol is specified in composition.md. It uses this
local component directly below the public switch and for the
separate suffix above it. Its single full head uses the same
word codec and cube decoder at the head width and public rank
defined there.
The local resource bounds and width comparison below concern
one invocation of this component.

The protocol is deterministic apart from one uniform client mask.
It uses one message and one reply per role. Put
\(\ell=\lceil\log_2(n+1)\rceil\). The incumbent
width is \(2\ell\) for \(n<65536\) and \(11\ell\) otherwise.
The applicable width rule below or in composition.md
selects \(b\). Set
\(B=2^b\), \(Q=B+1\), and \(m=\lfloor(n-1)/b\rfloor\).
The first \(bm\) input bits form \(m\) words in \([0,B)\).
The remaining \(s=n-bm\) bits have \(1\le s\le b\).
Split the \(m\) words into blocks of distinct power-of-two
sizes using the descending set bits of \(m\).
Identify a block of \(2^q\) words with \(F_2^q\).
All block boundaries and offsets are public.

## Packed right state

This section describes the ordinary sentinel codec. The
final singleton rule below applies it to the nontrivial
prefix, with a separate fixed field where needed.

Role zero stores the \(n\) original bits. For each word block
\(f:F_2^q\to\mathbb Z/Q\), role one computes the unnormalized
Walsh transform
\(\widehat f(u)=\sum_v(-1)^{u\cdot v}f(v)\pmod Q\).
Concatenate the canonical residues in block and index order.
The distinguished residue \(B\) is called a sentinel.

If \(m=0\), the right state is empty. For \(m>0\) put
\(e=\max(1,\lceil\log_2 m\rceil)\). The right state has
\(bm+1\) bits. With no sentinel write flag zero and the \(m\)
residues in \(b\) bits each. With \(k>0\) sentinels write flag
one, then the Elias gamma encoding of \(k\). Write
\(\rho=\lfloor\log_2 k\rfloor+1\) and \(g=2\rho-1\).
The code is \(\rho-1\) zeros followed by \(k\) in \(\rho\)
bits, most significant bit first.

If \(k=m\), encode only the flag and count, then pad. Otherwise for \(k>0\) define
\[
  J=m+\rho\lfloor(m-1)/e\rfloor .
\]
If \(g+J\le kb\), use a bitmap and directory in those \(J\)
bits immediately after the header. The bitmap stores one bit
per residue in order, set at sentinel positions. Group the
bitmap into successive groups of \(e\) positions with a
possibly shorter last group. For each group after the first,
store the count of sentinels before the group, at width
\(\rho\). The first group's count is zero. Both encoder
and decoder determine the layout from the same public
\((m,b)\) and the encoded count \(k\).

If the bitmap test fails, write
\[
 h=\max(1,\lceil\log_2(m/k)\rceil),\qquad
 B_0=\lceil m/2^h\rceil .
\]
Partition the \(m\) positions into consecutive buckets of size
\(2^h\), with a possibly shorter final bucket. Write \(B_0-1\)
prefix counts of sentinels before buckets after the first, at
width \(\rho\). The first count is zero, and the end count is \(k\).
For each bucket, append one record per sentinel in increasing
order. Each record has an \(h\)-bit bucket-local key and an
\((h-1)\)-bit midpoint-search threshold array. Each bucket
uses a separate public midpoint search tree. A node starts
with local index interval \((a,z)\), initially \((-1,k_i)\)
with \(k_i\) keys in that bucket. The pivot index is
\(\lfloor(a+z)/2\rfloor\) and its children replace one boundary
by the pivot. Let \(c\) be the greatest longest common prefix
length of the pivot key and any real boundary key, most
significant bit first. At the root take \(c=0\). Store
\([c\ge t]\) for \(t=1,\ldots,h-1\); distinct keys give \(c<h\).

Append all ordinary residues in order at width \(b\), then
pad to \(bm+1\). The dense gate pays for the gamma header and
every bitmap and directory bit out of the removed fields,
with the separate flag bit available. For \(0<k<m\) we have
\(\rho\le e\) and \(h+\rho\le e+1\), since
\(m/k\le2^{e-\rho+1}\). Also \(B_0\le k\). Thus the
gamma header, bucket directory and records together use
\[
 g+(B_0-1)\rho+(2h-1)k
 \le (\rho-1)+(2e+1-\rho)k\le 2ek\le bk .
\]
For the all-sentinel case \(g\le 2k\le bk\). The reply word
width and public response format stay the same across layouts.

Open the common right header once when at least one spectral
field is selected. Its flag and gamma count take at most
\(2e+2\) probes because \(k\le m\le2^e\).
Keep the layout and payload offsets in transient query memory.
Flag zero reads the requested payload directly, and an all-sentinel
count returns the sentinel without body probes. In the
bitmap layout a set queried position returns the sentinel
after one bitmap probe. For a clear position \(j\), read the
stored count of its preceding groups and count the set bits
before \(j\) in its own group. If this total is \(u\), read
payload record \(j-u\), using zero-based indexing. The probe
count is at most \(b+e+\rho\). In the bucket layout, use the
public quotient and remainder of \(j\) on division by \(2^h\).
Read the two bounding prefix counts for that bucket, using
the public endpoints at the edges. This costs at most
\(2\rho\) probes. Their difference is \(k_i\); the starting
count gives the address of the first bucket key, because each
stored sentinel key takes exactly \(2h-1\) bits. Resolve the
bucket-local key in its midpoint tree. If it is present,
return the sentinel. Otherwise add its number of smaller
bucket-local keys to the starting count to obtain the global
prefix \(u\) and read payload \(j-u\). An empty bucket has no
key search.

In the threshold case, maintain the two bracketing indices, the exact
common prefix length \(r\) of their positions when both are
real, and one tracked real boundary whose position has known
common prefix length \(s\) with \(j\). The root is compared
directly from its most significant bit and becomes the first
tracked boundary. The search returns immediately on equality.

When both boundaries are real, the pivot shares their first
\(r\) bits. Their next bits are zero on the lower boundary and
one on the upper. One probe to the next pivot bit identifies
the boundary it shares more than \(r\) bits with. The pivot's
common prefix with the opposite boundary is exactly \(r\), so
all comparisons involving that boundary use the known \(r\).
Comparisons involving the closer boundary use the array.
In a bracket with one real boundary, the array refers to that
boundary. Threshold zero is interpreted as one, and threshold
\(h\) as zero.

At a later pivot let \(c'\) be its common prefix length with
the tracked boundary. Classify \(c'<s\), \(c'=s\) or \(c'>s\)
using the known \(r\) or at most two threshold probes.

- If \(c'<s\), the query is on the tracked boundary's side of
  the pivot. Retain the tracked boundary and its prefix length.
- If \(c'>s\), the pivot is on the tracked boundary's side of
  the query. It replaces the tracked boundary with prefix
  length exactly \(s\).
- If \(c'=s\), compare query and pivot starting just after
  those \(s\) equal bits. On a mismatch track the pivot with
  its exact prefix length, which is at least \(s\).

The first two rules follow from the earlier first mismatch.
The signs of the relations with the tracked boundary are known
from the key order and the bracket. After updating the bracket,
if it now has two real boundaries, one is the pivot and one
was retained. If the retained boundary was the farther one,
the new common prefix is the known \(r\). Otherwise scan the
pivot threshold array from \(r+1\) until the first zero to
find the new common prefix. When the bracket first acquires
two real boundaries, its previous lower bound on their prefix
length is zero. The common prefix length of two real boundaries
never decreases because every later bracket lies in their
common prefix interval.

Across a bucket lookup at most \(h\) read pivot bits agree
with its key and at most \(h\) scanned threshold ones advance
the common bracket length. There are at most
\(\rho_i=\lfloor\log_2 k_i\rfloor+1\) pivots for \(k_i>0\)
because the number of remaining keys at least halves at each
step. Each pivot uses at most five other probes for a
mismatch, choosing the closer boundary, two threshold
classifications and a terminating threshold flag. With
\(\rho_i=0\) for an empty bucket, the field cost is at most
\(b+2\rho+2h+5\rho_i\), including the directory.
Since \(\rho_i\le\min(\rho,h+1)\) and \(h+\rho\le e+1\),
this is at most
\[
 b+2(e+1)+5\left\lfloor\frac{e+2}{2}\right\rfloor .
\]
The bitmap and other layouts also satisfy this upper bound.
Each field takes \(\operatorname{poly}(\ell)\) bit work.
Both separate states are at most \(n\) and the sum at most \(2n\).

## Count-aware right batch bound

The final certified probe price can use the following
calculation on any ordinary sentinel prefix with \(m>0\)
stored positions and width \(b\). Let \(K\) be a public
upper bound on the total number of selected fields.
If no fields are selected, the query reads no header.
For \(K>0\), take a maximum over feasible count classes.

With no sentinels, the total is at most \(1+bK\).
With all sentinels, it is at most \(2\,\mathrm{bitlength}(m)\)
because the header gives every answer. For \(0<k<m\), write
\(e=\max(1,\lceil\log_2m\rceil)\), \(\rho=\mathrm{bitlength}(k)\),
and let
\[
 k_0=\left\lceil
 \big(2\rho-1+m+\rho\lfloor(m-1)/e\rfloor\big)/b
 \right\rceil .
\]
The possible counts with this width fill the integer interval
\([2^{\rho-1},\,\min(m-1,2^\rho-1)]\).
The dense subinterval has \(k\ge k_0\); if it is nonempty,
charge \(2\rho+K(b+e+\rho)\). This includes the one flag
and actual gamma width, all bitmap and local directory
reads, and every payload field.

For the bucket mode intersect the count interval with
\(k<k_0\). For each \(h=1,\ldots,e\) further intersect
with \(k\ge\lceil m/2^h\rceil\) and, if \(h>1\),
\(k\le\lfloor(m-1)/2^{h-1}\rfloor\).
These are precisely the counts for this bucket width,
including the lower-width floor of one. For a nonempty
intersection let \(u\) be its greatest count and
\(B_0=\lceil m/2^h\rceil\). Each field uses at most
\(\min(2,B_0-1)\) stored boundary counts. A bucket holds at
most \(\min(u,2^h)\) sentinels, so its midpoint tree uses at
most \(j=\mathrm{bitlength}(\min(u,2^h))\) pivots. Charge
\[
 2\rho+K\big(b+\rho\min(2,B_0-1)+2h+5j\big).
\]
The header adds only once, and the address and search
increments are those proved for the existing decoder.

The maximum of these charges bounds every actual batch.
Each bucket price is bounded by the earlier universal
price because \(h+\rho\le e+1\) and
\(j\le\min(\rho,h+1)\). The dense and degenerate prices
also obey that earlier bound. The refined maximum is
nondecreasing in \(K\), so it applies even when some
blocks are deficient or every block is deficient.
Use \(K=\sum_q 2^{q-d_q}\) over the nontrivial blocks
whose fields share the same codec, and use that codec's
actual survivor count for \(m\). On the standalone route
the ordinary prefix has \(m_2=m_{\mathrm{original}}-(m_{\mathrm{original}}\bmod4)\) fields. The separate two-word sum,
singleton and genuine raw tail keep their charged sizes. An
ordinary unfunded head has its own batch and header, and
a funded head keeps its existing bound. Replace the previous header and field allowance for each
ordinary prefix by this maximum. This tightens the bound on
the same actual layout and uses
\(O(e^2)\) short integer intervals, so the selector,
privacy proof, state cap, message cost and work analyses
all apply.

## Sharing right metadata probes within a query

Use the same encoded ordinary sentinel arrays and open
each nonempty right batch once. Keep the value of any
read metadata bit in transient query memory, keyed by
its exact right address. This table covers the dense
bitmap and its prefix counts, or the bucket directory
prefix counts in the sparse layout. Before another read
of such a bit, use its transient copy. The selected
residues and their packet order remain exactly the same.

There are at most \(\lceil m/e\rceil\) bitmap groups in
a dense array. A dense query can read at most \(e+\rho\)
distinct metadata bits for each touched group, including
its rank prefix and every necessary local bitmap bit.
Only a group containing a selected field can be touched.
For the same feasible count class as before, charge the
whole batch at most
\[
 2\rho+bK+(e+\rho)\min(K,\lceil m/e\rceil).
\]
This includes all payload fields, charging \(b\) for
every selected slot even when a sentinel saves its data.

For a sparse class, each selected field asks for at
most two directory counts. There are \(B_0-1\) stored
counts globally. The same \(2h+5j\) bound charges the
ordinary key search for one selected field. With the
same upper endpoint and local pivot bound \(j\) as above,
charge
\[
 2\rho+K(b+2h+5j)+\rho\min(2K,B_0-1).
\]
The outer bucket prefix and suffix counts are already
available from the header and public geometry. No field
needs a persistent reread of the saved metadata. The
no-sentinel and all-sentinel cases retain their previous
header and payload bounds.

The shared-class maximum is no larger than the old
count-aware price: use \(\min(K,\lceil m/e\rceil)\le K\)
in the dense case and
\(\min(2K,B_0-1)\le K\min(2,B_0-1)\) in the sparse case.
Use it on each ordinary prefix at its actual survivor
count and public maximum selected count. The aggregate
physical storage, canonical fields, packet sizes and
complete masks stay as before. Both new expressions are
nondecreasing in \(K\), and the zero-selection case uses
zero probes.

A temporary deterministic binary trie on the
\(O(\ell)\)-bit metadata addresses suffices for recording
and locating their bits. It allocates only reached paths
with charged \(O(\ell)\)-bit physical pointer addresses.
A table operation and all bit copies take
\(\operatorname{poly}(\ell)\) bit work. Each field has
only \(\operatorname{poly}(\ell)\) such operations, so
the total server work preserves the earlier envelope.
The table is reset at every new batch and discarded at
the end of the query. It adds no persistent storage.
All addresses and intermediates depend on that role's
own query and state, preserving the full view.

## Generator and messages

Set \(\theta=(\log_2 3)/2\), \(\xi=1-\theta\).
In a block of dimension \(q\), the baseline rank \(d_0\)
is the largest nonnegative integer with \(4^{d_0}3^q\le4^q\).
Thus \(d_0=\lfloor\xi q\rfloor\). Use the chosen local rank
\(d\) from the rule below.
Choose the columns of a binary map \(c:F_2^d\to F_2^q\)
in order by minimizing the conditional mean of
\[
 M=\sum_{a\ne0}2^{q-\mathrm{wt}(c(a))},
\]
given previously fixed columns and uniform independent
remaining columns. Break ties by smallest column integer.
Each unassigned coordinate contributes mean \(3/2\) for
each nonzero \(a\), so \(M\le(2^d-1)(3/2)^q\).
At the baseline rank this is at most \(2^{\theta q}\).
All offered ranks satisfy the injectivity guard below.
For \(d=0\) use the unique zero-dimensional map.

The public raw offsets are the set
\[
 E=\bigcup_{a\ne0}\{z\in F_2^q:z\odot c(a)=0\},
\]
where \(\odot\) multiplies coordinates. Generate, sort and
deduplicate the displayed subcubes. The repeated list length is
\(M\). No database-dependent plan or raw offset table is retained.

Draw a uniform mask \(x\) at the maximum block dimension,
zero for an empty partition. In a word target block of local
index \(i\), send \(y=x+i\) with zero extension of \(i\).
For a trailing-bit target send \(y=x\). Send \(x\) to role zero
and \(y\) to role one. Every block takes the low \(q\) query
bits, denoted \(x_q,y_q\), respectively. Zero sends the words
at all \(x_q+z\), \(z\in E\), in public offset order, and all
\(s\) trailing bits. One computes the rank of
\(a\mapsto y_q\odot c(a)\) on each block.
If its rank is below \(d\), send no block residue.
Otherwise send the selected Walsh residues of
\[
 S_y=\{u:u\cdot(y_q\odot c(a))=0\text{ for all }a\}
\]
in public traversal order. The earlier ordinary price uses
\(b+1\) bits per field. The final wire rule packs that ordered
list as described below. The singleton has its direct field.
The client knows all block lengths and query rules.

## Public rank selection for local blocks

For a standalone local component, and for every block in
an outer suffix, retain its public length, record width,
stored spectrum and codec. Only the choice of generator
rank for addressing changes. For a block with \(M=2^q\)
records, let \(d_0=\lfloor(1-\theta)q\rfloor\).
Start at \(d_0\), and offer integer ranks from
\(\max(0,d_0-1)\) through \(\min(q,d_0+3)\) satisfying
\[
 (2^d-1)3^q<2^{2q}.
\]
The greedy conditional-moment generator for each rank is
globally injective, since a zero codeword at a nonzero
parameter would alone contribute all \(M\) masks to that
moment. The inputs to the generator are public. Form the
exact distinct union \(E_d\) of the submasks of the
complements of its nonzero words. The ordinary right
list has \(K_d=2^{q-d}\) fields on full masked rank and
is empty in a deficient branch. These local blocks use
the standing sentinel codec, irrespective of rank.

For a local record width \(b\) and the component's
shared key width \(e\), compare
\[
 b|E_d|+(b+G(e)/2)K_d,\qquad b|E_d|+(b+1)K_d,
\]
where \(G(e)=4(e+1)+10\lfloor(e+2)/2\rfloor\).
These are the block probe and reply bounds. Choose the
least probe bound under the baseline block's reply
ceiling, replacing it only on a strict probe decrease.
The shared count header and genuine trailing bits
are charged once and do not depend on the chosen ranks.
Both component bounds are therefore no greater than
the corresponding baseline bounds. For \(q=0\), the
only offered rank is zero. The incoming price menu
charges one ordinary right field here; the direct
singleton rule below governs the final layout.

The repeated submask bound for every offer is at most
\(8M^\theta\), by the same moment calculation as for
the head. Each exact count needs
\(O(M^\theta\operatorname{poly}(\ell))\) public bit work,
including the temporary index sorting and address cost.
The dimensions in the component's partition are
distinct, so adding those costs preserves
\(O(n^\theta\operatorname{poly}(\ell))\) over a whole
component. On the standalone route its chosen block
ranks use the same mask projections as before and are
chosen independently of database content and the request.
No rank information occupies the preprocessed state.

## Public width selection on the standalone route

For an original local length \(s\), keep its previous
width as incumbent. Offer every integer width from
\(2\ell_s\) through \(\min(s,44\ell_s)\), where
\(\ell_s=\lceil\log_2(s+1)\rceil\). At a width \(b\)
compute \(m=\lfloor(s-1)/b\rfloor\), the exact block
rank prices above, one key header if \(m>0\), and the
trailing cost \(s-bm\). Charge two uploads of
\(\lfloor\log_2 m\rfloor\) bits each if \(m>0\).
For an empty word layout, both uploads and the right
reply are empty, and the left sends its whole raw
state. This is one round and independent of the target.

Choose a strictly smaller probe bound only within
the incumbent's communication ceiling. Every offered
width meets the lower guard \(b\ge2\ell_s\) used in the
right codec proof. All widths have order \(\ell_s\).
The division, candidate raw and right layouts, and
selected mask length depend on the public length alone.
The resulting physical storage, marginal privacy and
correctness arguments therefore apply at the selected
width. Planning at most \(44\ell_s\) widths keeps
\(O(s^\theta\operatorname{poly}(\ell_s))\) bit work.

## Direct state and reply for a singleton spectrum

After selecting the local width and all local ranks from
the preceding rule, write \(m'=m-(m\bmod2)\). If the
dyadic partition contains a dimension-zero block, it is
the last record. Its sole Walsh coefficient equals the
original word, in \([0,2^b-1]\). Keep that word in its
own fixed \(b\)-bit field after the encoded spectrum
of the first \(m'\) words. Apply the usual sentinel codec
to those \(m'\) words alone. There is no codec prefix
when \(m'=0\), and the right state is empty when \(m=0\).

The public right offset of the singleton is \(bm'+1\)
if \(m'>0\), or zero otherwise. The right role always
reads and sends all \(b\) bits of that field when it
exists. Its local spectrum and correctness use the
same unique character and no raw correction, since
the block's rank is zero. Both query masks and the
complete view arguments stay valid for the chosen
public partition. This direct field needs no auxiliary metadata.

The count header for the nontrivial part uses
\(e'=\max(1,\lceil\log_2m'\rceil)\) when \(m'>0\).
It is absent when \(m'=0\). Keep all selected block
ranks from the original \(m\)-word plan. For \(q>0\)
the old exact raw offset and right field counts remain
in force, with the codec bound at \(e'\le e\).
The singleton's right reply costs \(b\) bits and
its probe charge is \(b\). Its earlier right charges
were \(b+1\) bits and \(b+G(e)/2\) probes. These facts
give a strict local probe and reply saving whenever
\(m\) is odd. The standalone uploads and trailing
fields are unchanged.

The incoming singleton layout has right-state length \(bm+1\) for \(m\ge2\),
\(b\) for \(m=1\), and zero otherwise. Its layout is
computed directly from the selected public word count.
The singleton is copied once in setup and read with a
public address, within all prior bit-work envelopes.

## The two-word block stores only the requested sum

If a selected local word count \(m\) has its second-lowest
binary bit set, there is one dimension-one block. The local
rank menu always chooses rank one there. The baseline rank
zero has no raw words and two right fields. Rank one is
eligible since \(3<4\); its greedy generator is the single
nonzero coordinate, with one raw word and one right field.
At the common key width the rank-one probe upper bound is
\(2b+G(e)/2\), below the rank-zero \(2b+G(e)\).
Its reply bound \(2b+1\) is also below \(2b+2\).

In this block the right local mask of zero has deficient
rank. It sends no item, and its target is already in the
one translated raw word. The right mask of one has full
rank and selects only frequency zero. This is the sum of
the two original words modulo \(2^b+1\). The client retains
the same raw correction and odd-ring reconstruction.
The difference coefficient is therefore never
needed by a legal query. Store the sum in a single fixed
\(b+1\)-bit right field and read that field only when the
block has full masked rank.

Let \(m_2=m-(m\bmod4)\). Encode the first \(m_2\)
frequencies with the ordinary sentinel codec, then the
two-word sum if present, and then the usual singleton
if present. A nonempty packed prefix has length \(bm_2+1\).
Each direct field begins at the end of the previous
public field. Thus the right length is
\[
 bm_2+\mathbf1_{m_2>0}
 +(b+1)\mathbf1_{m\bmod 4\ge2}+b\mathbf1_{m\bmod2=1}.
\]
The key width of the packed prefix is at most its previous
value. Keep the selected ranks of all blocks. The two-word
block costs \(b\) raw probes and at most \(b+1\) direct
right probes, an improvement over its former sentinel
read charge. Its reply bill is the same \(2b+1\).
The shared count header is charged only for the packed
prefix, and its width weakly decreases. The old singleton
and trailing charges, query lengths and projection rule
retain their earlier values.

All decisions are from the public word count and the
receiving role's local query. The states store the charged
strings above. Deterministic setup can form the sum directly,
and both right length and the complete probe charge decrease
whenever the two-word block is present. No query reads the
omitted frequency. The left state and all other setup and
online bounds remain as proved.

## Packing the ordinary right reply

At the selected layout, concatenate the selected residues
of one ordinary sentinel codec prefix in the established
block and frequency order. Let \(K\) be their count for
the actual right mask. For \(K=0\), send an empty string.
For \(K>0\), let \(e'=\lceil\log_2K\rceil\). The client
knows the right mask and computes the full- or deficient-rank
outcome of every public block, and therefore knows \(K\).

Write a flag indicating whether any of the \(K\) selected
residues equals \(B=2^b\). In the positive case with \(k\)
such residues, write the Elias gamma encoding of \(k\) and
their \(k\) increasing packet ordinals at width \(e'\).
Then append the remaining residues in order at \(b\) bits
each. Pad the packet to exactly \(bK+1\) bits. Since
\(b\ge e'+2\), the count and ordinal bits take at most
\((2k-1)+ke'\le bk\) bits, which the removed sentinel
payloads pay. For \(K=1\) the ordinal width is zero, and
a sole sentinel occurs at ordinal zero.

Apply this rule to the single ordinary prefix of the
standalone route, the packed prefix of the composed suffix,
and the ordinary unfunded head separately. Their public
record widths are at least twice the bit length of their
genuine component length and that bit length is at least two
for any nonempty ordinary prefix. Each prefix has \(K\)
at most its original word count. These facts give the
width guard \(b\ge e'+2\). Use \(b+1\) fixed bits only
where a separate field has that existing rule. Direct
singleton and raw tail bits retain their full widths.
A funded head uses its existing \(b\)-bit Mersenne fields
and label, so its cost is already charged independently.

Decode the flag, count and positions, and read \(b\) bits
for every unmarked position. Reinsert \(B\) at the marked
positions before applying the Walsh recovery identity.
The head and suffix boundary in the reply is known from
their separate rank counts and any fixed-width label. The
codec reads the same addressed residues as before, and
transiently stages them using \(O(Kb\operatorname{poly}(\ell))\)
bit work for counts, indexing, copies and parsing. No
database-dependent state is added between queries.
The flag and ordinal sequence are functions of the
receiving role's own mask and state, as required for the
complete-view argument.

For a positive worst-case count \(K_{\max}\) that ordinary
prefix now costs at most \(bK_{\max}+1\) bits, instead of
\((b+1)K_{\max}\). The former is increasing in \(K_{\max}\).
This decreases the earlier whole certified communication
price by \(K_{\max}-1\) per nonempty ordinary prefix, with
the same probe, state, setup and work envelopes and the
same selected geometry.

## Correctness and complete views

For a trailing bit use the direct copy. In a deficient target
block some nonzero parameter obeys \(y_q\odot c(a)=0\);
thus \(y_q\in E\) and the raw reply contains \(f(x_q+y_q)=f(i)\).
For full rank let \(K=2^{q-d}=|S_y|\). Character orthogonality
on the binary subspace gives, in \(\mathbb Z/Q\),
\[
 K^{-1}\sum_{u\in S_y}(-1)^{i\cdot u}\widehat f(u)
 =\sum_{a\in F_2^d} f(i+y_q\odot c(a)).
\]
The identity holds since the sum of a nontrivial sign character
is zero by pairing with one element where it has sign minus
one, and the orthogonal complement of \(S_y\) is the image of
the rank-\(d\) map. The odd modulus makes \(K\) invertible.
For \(a\ne0\), the corresponding raw relative offset is
\(y_q\odot(1+c(a))\in E\).
Subtract these terms to recover the original word, then its
requested bit. For a fixed target the right mask is a
permutation of the uniform left mask. Each role's full view is
a deterministic function of public \(n\), its stored state and
its one mask. Thus the whole view distribution is target
independent, even for a fixed database.

## Worst-case work

At baseline ranks the right subspace has at most \(2\cdot2^{\theta q}\) fields.
The raw list has at most \(2^{\theta q}\) words. Since the block
dimensions are distinct, \(\sum 2^{\theta q}\le
m^\theta/(1-2^{-\theta})< (5/2)m^\theta\) for \(m>0\).
The two roles use at most
\(b+2e+2+(3b+4(e+1)+10\lfloor(e+2)/2\rfloor)(5/2)m^\theta\) probes. The trailing
bits cost at most \(b\), and header probes contribute the one
additive \(2e+2\) term. Communication is at most
\(2\ell+b+(3b+2)(5/2)m^\theta\) bits, including uploads.
The selected local ranks preserve both price bounds by
their exact per-block comparisons. For \(m=0\) the reply
is the trailing database. Both asymptotic
bounds are \(O(n^\theta\ell^{1-\theta})\).

## Probe comparison with width \(2\ell\)

For \(n\ge65536\) put \(N=n-1\) and let \(m_0,m_1\) denote
the word counts at width \(2\ell,11\ell\), with corresponding
key widths \(e_0,e_1\). Then \(m_1\le m_0\), \(e_1\le e_0\),
\(m_0\ge256\), \(e_0\ge\ell/2\), and
\[
 \frac{m_1}{m_0}\le\frac{2N}{11(N-2\ell)}\le\frac{11}{60}.
\]
Indeed \(N\ge2^{\ell-1}-1\). For \(\ell\ge17\), the
last lower bound for \(N\) is at least both
\(2\ell(2^{\lfloor \ell/2\rfloor}+1)\) and \(121(2\ell)\).
Check \(\ell=17,18\). An increment of two multiplies
the lower bound by at least four and each right side
by less than three. The first comparison implies
\(m_0\ge2^{\lfloor\ell/2\rfloor}+1\). The second
gives the ratio bound after flooring.

Write \(G(j)=4(j+1)+10\lfloor(j+2)/2\rfloor\). It is
nondecreasing and \(G(e_0)\ge9e_0+9\ge(9/2)\ell\).
Therefore
\[
 33\ell+G(e_1)\le\frac{25}{7}(6\ell+G(e_0)).
\]
Both \(2^{19}<3^{12}\) and
\(11^{19}15^{24}<60^{19}4^{24}\) are exact integer inequalities,
so \(19/24<\theta\) and \((m_1/m_0)^\theta<4/15\).
The variable probe term at width \(11\ell\) is therefore
less than \(20/21\) times its width-\(2\ell\) counterpart.
The saving is at least
\((5/4)\ell m_0^\theta>9\ell\), which covers the at most
\(9\ell\) increase in additive trailing and header costs.
The explicit whole probe bound thus strictly improves on
every length where the public width changes. Communication
uses its displayed bound at the new width with \(b=O(\ell)\).

## Charged bit work

The transform costs \(O(q2^q)\) additions/subtractions of
\(O(\ell)\)-bit integers per block. Even charging \(O(\ell)\)
work per addressed bit gives \(O(n\ell^2)\) total preprocessing.
The right encoder scans its temporary residues to collect the
sorted sentinel positions. In the bitmap case a linear scan writes
its bits and computes every prefix count in order. In the threshold
case a linear pass assigns keys to buckets and writes the rank directory,
then a depth-first walk of each nonempty bucket tree
computes the longer boundary prefix at each node directly from
the temporary positions and writes the local threshold array. There are
\(k\) nodes and each uses \(O(\ell)\) temporary-key bit accesses
and \(O(\ell)\) output bits. Address arithmetic and the temporary
list cost stay within the stated preprocessing bound. Public planning and writing
ordinary state fit this preprocessing bound. Discard all
residues, auxiliary buffers and planning data after setup.

For the online public generator, after \(j\) columns let
\(u_a=2^{j-\mathrm{wt}(c_{<j}(a))}\) for \(a\ne0\) and \(u_0=0\).
Put \(M_j=\sum_a u_a\). For column \(v\), the next partial
moment is \((3M_j+\widehat u(v))/2\), because one more column
multiplies \(u_a\) by two for \(a\cdot v=0\) and by one otherwise.
The suffix expectations are common to all choices. Compute
the entire binary Walsh transform of \(u\) and choose the
least column minimizing its entry. Each transform uses
\(O((d+1)2^d)\) integer additions and subtractions. The
addressed arrays and integers have \(O(\ell)\)-bit addresses
and entries. All \(q\) stages cost
\(q(d+1)2^d\operatorname{poly}(\ell)\) bit operations, within
\(2^{\theta q}\operatorname{poly}(\ell)\).
Generate and sort the raw offsets with charged comparison
sorting. Binary elimination and traversal of an affine basis
enumerate the selected right frequencies in
\(2^{\theta q}\operatorname{poly}(\ell)\) bit work.
The left addresses each word at its public index.
The right uses addressed bitmap directories or sentinel list searches
with the shared header.
The client regenerates the same orders, binary searches its
received raw blocks, and computes a charged dot product and
modular sum per returned residue or correction term. All
counters, stored-entry addresses and arithmetic use
\(O(\ell)\) bits. Hence both server and client work are
\(O(n^\theta\operatorname{poly}(\ell))\) on every branch.
The six supported expressions are bound in bounds-proof.md.

## Relation to earlier constructions

Henzinger and Ragavan retrieve via finite differences of
stored evaluations, or by Fourier-sparse cone-delta functions
in their smaller-state construction. The direct parent
packs the canonical ordinary right replies. This revision
shares metadata address reads within precisely those batches
and derives the charged price under the actual sharing rule.
[Finite-difference construction](https://eprint.iacr.org/2025/2008)
[Modular-forms construction](https://arxiv.org/abs/2611.11859)
