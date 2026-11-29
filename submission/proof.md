# Walsh coset PIR with linear-width sentinel lookup

The protocol is deterministic apart from one uniform client mask.
It uses one message and one reply per role. Put
\(\ell=\lceil\log_2(n+1)\rceil\), \(b=2\ell\), \(B=2^b\),
\(Q=B+1\), and \(m=\lfloor(n-1)/b\rfloor\).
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

If \(m=0\), the right state is empty. Otherwise it has \(bm+1\)
bits. With no sentinel write flag zero and the \(m\) residues
in \(b\) bits each. With \(k>0\) sentinels write flag one, then
the Elias gamma encoding of \(k\): a run of
\(u=\lfloor\log_2 k\rfloor\) zero bits and the \((u+1)\)-bit
representation of \(k\), most significant bit first. Its length
is \(g=2u+1\). Next write one record per sentinel, in increasing
position order, beginning with its \(\ell\)-bit position.

When \(k<5\), the position is the whole record. Otherwise each
record also has an \((\ell-1)\)-bit threshold array formed in the
public midpoint search tree. Each node starts with an index
interval \((a,z)\), initially \((-1,k)\). Its pivot index is
\(\lfloor(a+z)/2\rfloor\), and its children replace either boundary
with that index. Let \(c\) be the greatest longest common prefix
length of the pivot position and any real boundary position,
reading positions from the most significant bit. At the root
take \(c=0\). The threshold array stores \([c\ge h]\) for
\(h=1,\ldots,\ell-1\). Distinct keys give \(c<\ell\).

Append all non-sentinel residues in order at width \(b\), then
pad zeros to \(bm+1\). For \(1\le k<5\) the header and records
fit in the removed fields because \(g\le k\ell\). For \(k\ge5\),
\(g\le k\): this holds for \(5\le k\le7\), and for \(u\ge3\)
we have \(2u+1\le2^u\le k\). Thus
\(g+k(2\ell-1)\le kb\). The word width, layout boundaries and
length of both replies use the same public parameters as in the
parent construction.

To read index \(j\), read the flag, then decode the count when
present. Use ordinary binary search for \(k<5\). In the
threshold case, maintain the two bracketing indices, the exact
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
\(\ell\) as zero.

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

Across the lookup at most \(\ell\) read pivot bits agree with
the query, since each advances \(s\). At most \(\ell\) scanned
threshold ones advance the common bracket length. There are at
most \(\ell+1\) pivots, each with at most one mismatching key
bit, one closer-boundary bit, two classification bits and one
terminating threshold zero. Including these accesses, the
flag, at most \(2\ell-1\) count bits and the \(b\)-bit payload,
the total is at most \(11\ell+5\le16\ell\) probes. The small
plain records require at most three \(\ell\)-bit comparisons
and fit the same bound.

On unsuccessful search, the upper index is the number \(t\)
of positions below \(j\). Read \(b\) bits at offset
\(1+g+k w+b(j-t)\), where \(w=\ell\) for small records and
\(w=2\ell-1\) otherwise. In the zero-flag case use offset
\(1+bj\). All address and integer operations use
\(\operatorname{poly}(\ell)\) bit work per lookup. Both separate
states are at most \(n\) and their sum at most \(2n\) on every
database.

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
The two roles therefore use at most
\(b+ (b+32\ell)(5/2)m^\theta\) probes, and exchange at most
\(2\ell+b+ (3b+2)(5/2)m^\theta\) bits, including uploads.
In particular the probe bound is \(O(n^	heta\ell^{1-	heta})\),
with the same order for communication. The empty partition simply
sends the trailing bits.

The transform costs \(O(q2^q)\) additions/subtractions of
\(O(\ell)\)-bit integers per block. Even charging \(O(\ell)\)
work per addressed bit gives \(O(n\ell^2)\) total preprocessing.
The right encoder scans its temporary residues to collect the
sorted sentinel positions. A depth-first walk of the midpoint tree
computes the longer boundary prefix at each node directly from
the temporary positions and writes its threshold array. There are
\(k\) nodes and each uses \(O(\ell)\) temporary-key bit accesses
and \(O(\ell)\) output bits. Address arithmetic and the temporary
list cost stay within the stated preprocessing bound. Public planning and writing
ordinary state fit this preprocessing bound. Discard all
residues, auxiliary buffers and planning data after setup.

For the online public generator, compare every candidate
column by summing its conditional terms over all nonzero
parameters. Common powers of \(2\) clear the dyadic
denominators. Integers here have \(O(\ell)\) bits and the
cost per block is \(4^d\operatorname{poly}(\ell)\).
Since \(2\xi<\theta\), this fits
\(2^{\theta q}\operatorname{poly}(\ell)\).
Generate and sort the raw offsets with charged comparison
sorting. Binary elimination and traversal of an affine basis
enumerate the selected right frequencies in
\(2^{\theta q}\operatorname{poly}(\ell)\) bit work.
The left addresses each word at its public index.
The right uses addressed sentinel list searches.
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
in their smaller-state construction. The linked parent uses
ranked Walsh cosets and finite layout refinements. Here the
Walsh projection is paired with global midpoint records financed by the omitted sentinel fields.
The parent used plain binary search and a quadratic-in-width probe
bound per field. The threshold search gives a linear-in-width bound.
The communication bound uses the same word width and partition.
[Finite-difference construction](https://eprint.iacr.org/2025/2008)
[Modular-forms construction](https://arxiv.org/abs/2611.11859)
