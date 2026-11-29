# Exact-state Walsh retrieval with streamed setup

The outer protocol is specified in composition.md. It uses this
local component directly below the public switch and for the
separate suffix above it. Its single full head uses the same
word codec and cube decoder at the head width and public rank
defined there.
The local resource bounds and width comparison below concern
one invocation of this component.

The protocol is deterministic apart from one uniform client mask.
It uses one message and one reply per role. Put
\(\ell=\lceil\log_2(n+1)\rceil\). Use \(b=2\ell\) for
\(n<65536\) and \(b=11\ell\) otherwise. Set
\(B=2^b\), \(Q=B+1\), and \(m=\lfloor(n-1)/b\rfloor\).
The first \(bm\) input bits form \(m\) words in \([0,B)\).
The remaining \(s=n-bm\) bits have \(1\le s\le b\).
Split the \(m\) words into blocks of distinct power-of-two
sizes using the descending set bits of \(m\).
Identify a block of \(2^q\) words with \(F_2^q\).
All block boundaries and offsets are public.

## Packed right state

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

## Generator and messages

Set \(\theta=(\log_2 3)/2\), \(\xi=1-\theta\). In a block of
dimension \(q\), choose the largest nonnegative \(d\) with
\(4^d3^q\le4^q\). Thus \(d=\lfloor \xi q\rfloor\).
Choose the columns of a binary map \(c:F_2^d\to F_2^q\)
in order by minimizing the conditional mean of
\[
 M=\sum_{a\ne0}2^{q-\mathrm{wt}(c(a))},
\]
given previously fixed columns and uniform independent
remaining columns. Break ties by smallest column integer.
Each unassigned coordinate contributes mean \(3/2\) for
each nonzero \(a\), so \(M\le(2^d-1)(3/2)^q\le2^{\theta q}\).
For \(q>0\) a zero nonzero-message codeword would contribute
\(2^q>2^{\theta q}\); hence the map is injective.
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
in public traversal order, in \(b+1\) bits each.
The client knows all block lengths and query rules.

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

The chosen subspace has at most \(2\cdot2^{\theta q}\) fields.
The raw list has at most \(2^{\theta q}\) words. Since the block
dimensions are distinct, \(\sum 2^{\theta q}\le
m^\theta/(1-2^{-\theta})< (5/2)m^\theta\) for \(m>0\).
The two roles use at most
\(b+2e+2+(3b+4(e+1)+10\lfloor(e+2)/2\rfloor)(5/2)m^\theta\) probes. The trailing
bits cost at most \(b\), and header probes contribute the one
additive \(2e+2\) term. Communication is at most
\(2\ell+b+(3b+2)(5/2)m^\theta\) bits, including uploads.
For \(m=0\) the reply is the trailing database. Both asymptotic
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

The deterministic setup uses a constant number of sequential
bit tapes for the Walsh passes. A tape operation reads or
writes one bit and advances or rewinds its head by one cell.
Use a fixed finite alphabet with delimiters. Source records,
scratch records and destination records are streamed in their
displayed layouts. Reading the input into tapes and writing
the two final bit-addressed states is charged at up to
\(O(\ell)\) bit work per address and bit, totaling
\(O(n\ell)\) for those transfers.

In a block of \(N=2^q\) words, stage \(j\) pairs corresponding
positions of the two halves of each successive \(2^{j+1}\)-word
interval, for \(0\le j<q\). Stream the first half into
a scratch tape. Rewind that tape through the just written
half. Stream the second half and reread the first half
side by side. For each corresponding pair \((u,v)\), emit
\((u+v)\bmod Q\) to the destination and \((u-v)\bmod Q\)
to a second scratch tape. Rewind the differences and append
them to the destination before moving to the next interval.
Reuse the two scratch tapes, and swap the roles of the
source and destination tapes between stages. Charge complete
rewinds and all reads and writes. This yields the usual
in-order Walsh butterfly array. Two ripple arithmetic passes
and a conditional addition or subtraction of the fixed
\(Q\) take \(O(b+1)\) bit operations per pair, using tape
buffers of that width, including any needed rewinds.

Word and interval lengths are maintained by increasing
binary counters and overflow flags. Each counter starts at
its least significant end. Its head visits and resets only the
carry prefix, then moves back across that prefix. Over \(H\)
increments the number of changed bits and traversed cells is
\(O(H)\), since bit \(i\) changes at most
\(\lceil H/2^i\rceil\) times. In the interval counter the
length is \(j\) and \(H=2^j\); for \(j=0\) one word is an
entire half. Resetting the counter costs \(O(j+1)\), which is
also \(O(2^j)\). Record fields have fixed width \(b+1\),
so their delimiters and tape moves are charged within their
linear bit cost. These counters and the public stage counter
generate every interval boundary. No random address is used
inside the butterfly passes. A stage costs \(O(N(b+1))\),
including all scratch and destination head movement.
Thus all transforms cost
\(O(\sum_q q2^q(b+1))=O(n\ell)\).

One post-transform scan collects the sorted sentinel keys
and copies the ordinary payload. Charge up to \(O(\ell)\)
bit work per addressed bit of any transient array in this
encoder. The dense bitmap, directory and final layouts
use \(O(n)\) written bits. Computing the count and the
sequential prefix ranks takes \(O(m\ell)\) work even with
full-width count arithmetic. Any materialized list of
\(k\) sentinel positions has \(O(k\ell)\) bits.
The bucket grouping and threshold construction process
each sentinel a constant number of times, including a
depth-first walk of each midpoint tree. Each visit uses
\(O(\ell)\) addressed bit operations on the pivot and its
real boundary positions, plus \(O(\ell)\) address-bit work
per accessed bit, for \(O(\ell^2)\) total per sentinel.
The bucket and bitmap directory prefixes take at most
\(O(m\ell^2)\) work under the same conservative accounting.
Since \(m\le n/b\) and \(b\ge2\ell\), these costs are
\(O(n\ell)\). Public loops, parameter computation and the
left raw copy are charged as well. The setup uses no
database-dependent retained advice. Discard all scratch
tapes, temporary buffers and keys after producing the states.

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
in their smaller-state construction. The direct parent selects a full head cube by exact bit
volume, includes a mode-dependent funded label, and
shares its public query masks with the genuine suffix.
This revision computes both head modes and the suffix by
the serial transform schedule from the earlier wide-record
branch. It charges label discovery, relabeling, and the
physical transfer of both final states.
[Finite-difference construction](https://eprint.iacr.org/2025/2008)
[Modular-forms construction](https://arxiv.org/abs/2611.11859)
