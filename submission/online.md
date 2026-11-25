## 10. Online combination generation and addressing

The setup, public plan, stored bits and queries are those of
Sections 1–6. This section implements the reply and reconstruction
algorithms with a sharper addressed-work bound. It uses public
temporary tables built by each actor at the start of each retrieval.
There is no persistent copy of these tables. Every bit operation
to generate and access them is charged, even for parts containing
dummy requests.

As before, put $b=\lceil\log_2 n\rceil$. Use a RAM word width
$\Theta(b)$, with a constant large enough for addresses, binomial
counts, masks and intermediate integers below. Charge $O(b)$ bit
operations per word access, including its address and all bits
moved. Word logic, comparison and addition have $O(b)$ bit cost.
A bounded shift, or a slice followed by padding, costs
$O(b\log(2b))$ using the explicit selector network from Section 6.
The width accommodates the complete storage and transient address
space. Every rank, packed reply block, modular intermediate and
product of an index and a block length has $O(b)$ bits.

Choose a public chunk length limit $s=\max\{1,\lfloor b/8\rfloor\}$.
For each coordinate interval that will be scanned, partition it
into successive chunks of length at most $s$. Use separate chunk
boundaries at the two type groups when these groups specify a
profile. Do the same for the high frequency coordinates, the full
frequency coordinates, and any binary words used for numerical
address arithmetic. A group of $O(b)$ coordinates has $O(1)$
chunks with a uniform constant. This also holds for small $b$.
Store chunk patterns by their binary codes, with the profile's
coordinate order used to interpret their bits.

There are three basic public tables for the chunk operations.
For each permitted chunk length and pattern, store the Hamming
weight. For each permitted length and interval of chunk weights,
store the list of patterns with weight in that interval, in the
order that tries inclusion before exclusion at the first differing
coordinate. Finally store the following rank contribution for the
dimensions and chunk boundaries needed in compact bands. If a
length-$v$ chunk begins after $r$ coordinates of an $m$-coordinate
support, the remaining weight at its start is $d$, and its pattern
is $y=(y_0,\ldots,y_{v-1})$, store
\[
 A_{m,r,d,v}(y)=
 \sum_{j=0}^{v-1}(1-y_j)
 \binom{m-r-j-1}{d-1-\sum_{a<j}y_a}.
\]
As usual take a binomial entry outside its support to be zero.

These tables and the numerical tables below can be made by
direct enumeration. Each family has at most a fixed polynomial
in $b$ public indexing classes, times $2^s$ patterns and
a fixed polynomial in $b$ bits per pattern. Enumerate patterns
in the required order and append the eligible ones to each
interval list. Compute a rank contribution by scanning its
pattern and reading the public Pascal table. For all numerical
tables use schoolbook arithmetic on $O(b)$-bit integers during
construction. Including all addresses and storage operations,
the total work and scratch length of all such tables are bounded
by $O(2^s b^c)$ for an absolute constant $c$. In particular
$2^s\le 2n^{1/8}$. This cost is included anew for each actor;
no uniformity or preprocessing assumption supplies the tables
for free.

For random access, lay out a table's rectangular index dimensions in
padded ranges of power-of-two size. For a varying-length list,
store its base address and count in an indexed directory,
then address the list by base plus position. Thus for each
lookup at most a constant number of shifts, masks, address
additions and addressed word operations are needed. They
cost $O(b\log(2b))$ in total. In particular concatenating a
constant number of index fields does not require a general
integer multiplication online. Computing the weight of a
word or an interval uses one weight lookup per chunk and adds
a constant number of results. Bitwise inclusions, coordinate
restrictions, and the corresponding code and weight lookups
have the same bound.

To generate offsets of fixed total weight within a group,
scan chunks recursively. If $d$ is the remaining weight and
$R$ the number of coordinates after the current length-$v$
chunk, its permitted weight interval is
\[
 [\max(0,d-R),\ \min(v,d)].
\]
Enumerate that chunk's interval list in its given order.
For each element recurse with $d$ reduced by its weight.
Every emitted prefix has a completion, and the chunk depth
is bounded by a constant. At each depth, the prefixes are
disjoint sets of completions, so their number is at most the
number of completed offsets. Thus enumeration, maintaining
the full offset, and weighting the chunks cost
$O(b\log(2b))$ per offset, even in small or extreme weight
classes. Preferring inclusion at the first different coordinate
gives the required lexicographic order of the final fixed-weight
supports. For a type with two group weights, use this process
over each group with its prescribed weight, in the specified
type and combination order. The selected type lists and the
projected Fourier weight lists come from the public plan.
The total overhead of starting lists and checking empty
ones is polynomial in $b$, since there are only polynomially
many groups, types and weights.

For a Boolean part, the server XORs its query center with
an emitted offset. A full table uses the resulting binary
address with its part base. A compact band first tests the
weight; when the entry is below the retained range it supplies
the specified zero. Otherwise the rank among all subsets of
that weight is the sum of the rank contributions of successive
chunks. In fact, at a position where the support excludes the
current coordinate, the preceding inclusion branch consists
of exactly the number of completions in the displayed binomial
term. All preceding combinations are counted just once, at
their first difference from the support. Subtract each actual
chunk weight from $d$ when advancing. Add the counts of earlier
retained weight layers using a public table of cumulative
binomial counts. The weight and compact address therefore
take $O(b\log(2b))$ bit operations per reply position, without
changing the persistent combination order.

The client scans the same offset lists alongside the replies.
In the Boolean modes, the containment and ownership tests use
the bitwise mask and type operations above. In an affine
staircase use the already computed optional offset for a
high target. For a low target find the common empty and
singleton offsets in the scans and perform the final affine
arithmetic in polynomial-in-$b$ work. In a degree band first
form $U$ and the inside portion by masking coordinates. The
rule in Section 3 requires their weights, an inclusion test
against $B$, a role test, and one access to the public Pascal
prefix parity for $\lambda(U)$. These are a constant number of
chunk operations and comparisons. Thus each arithmetic scan
step and XOR, including reply indexing, costs
$O(b\log(2b))$ per Boolean reply position.

## 11. Online Fourier block processing and total work

For a Fourier part the server emits the projected offsets
using the chunk enumeration. It XORs a projected offset with
the high query address to find the block index $v$. To compute
the block's start address, add the part base to
$d_{\rho,e}v$. For each selected block length $d_{\rho,e}$ and
each position of a chunk within the block index, the public
numerical tables store the products $d_{\rho,e} 2^r y$ over
the possible binary chunk values $y$, where $r$ is the index
place of that chunk. Thus a constant number of scratch lookups
and additions give the required product. Read and return all
block bits with explicitly addressed sequential increments.
When there are two logical queries, perform these steps for
both, with repeated reads counted. The work costs
$O(b\log(2b))$ per returned bit, besides the shared table
generation and planning costs.

The client can load each returned block into a bounded word
by reading its bits and moving a one-hot output mask one
position at a time, at $O(b)$ work per returned bit. When
$e=0$, this yields one residue directly. To accumulate its
term, multiply by the public recovery coefficient modulo
$\rho$ using at most $O(t+1)$ addressed word operations.
In more detail, scan the bits of one factor with a one-hot
mask moved by a one-bit shift, conditionally add the current
other factor to the accumulator, and double that factor
modulo $\rho$ each step. A modular add uses addition,
comparison and subtraction on $O(b)$-bit integers since the
inputs are canonical residues. The factors, all temporary
values and the accumulated residue fit the given word width.
This costs $O((t+1)b)$ bit operations per residue. The number
of returned bits for that residue is at least $t$, even in
minus. Query offsets, their weights, coefficient lookups
and sign tests can be processed with the above chunk tables
and polynomial-size public lists.

When $e>0$, the modulus is three. Decode a packed block by
repeated division by three. Include in the temporary numerical
tables the quotient and remainder of $2^v a+y$ divided by
three for each chunk length $v\le s$, each carry $a\in\{0,1,2\}$,
and every $v$-bit value $y$. One division of a whole word is
ordinary binary long division in these chunks, reading from
most to least significant. Each step appends the quotient
chunk and carries the remainder to the next step. It costs
$O(b\log(2b))$ for all chunks. Use at most $B_e$ divisions
to fill the digit buffer, writing digits in increasing order
from least significant. For each projected block consider
at most $B_e$ suffix patterns to compute the full offset weight
and the reply digit. Take the digit at the suffix XOR the
low query address. Skip frequencies having zero coefficients;
perform the residue operations for all others. Each pattern
uses a constant number of chunk operations and an addressed
digit lookup, with arithmetic on a fixed ring. Since
$B_e\le d_{\rho,e}$, the work, including the divisions and
the pattern loop, is $O(b\log(2b))$ per returned bit. The
final correction, normalization and record-bit selection
cost only polynomial-in-$b$ additional work.

For every branch the total number of processed Boolean reply
positions and Fourier reply bits is at most the exact
worst-case probe count $T(n)$ of the selected plan. In a
compact band this includes the positions at which a zero is
returned without a read for a particular branch. Section 3
shows that all designated band positions incur a read on a
worst-case mask, and these masks can be chosen simultaneously
across parts. The cost of constructing and emitting queries,
handling part lengths and singleton positions, and making all
public plan computations is at most a fixed polynomial in
$b$ in addition to the scans and temporary table construction.
Store the messages in bit arrays and charge address increments
and explicit buffer accesses. Scratch used for these arrays is
$O(T(n))$ bits, and the auxiliary table scratch is charged
as above.

Thus both the server work summed across roles and the client
work have the worst-case bound
\[
 O\bigl(T(n)b\log(2b)+2^s b^c+b^{20}\bigr).
\]
Here $c$ is a fixed constant independent of $n$. Section 8
gives $\log_2 T(n)=h\log_2 n-o(\log n)$ with $h>1/8$, so the
public temporary-table work and fixed polynomial terms are
$O(T(n))$. Uniformly over database, target and all masks this
proves $U(n),L(n)=O(T(n)b\log(2b))$. The sharp probe estimate
also gives $T(n)=O(n^h(\log n)^{-K})$ for every fixed real
$K$. Absorbing the work multiplier gives the structured
envelopes $O(n^\alpha(\log_2 n)^{-10000})$ for both online
resources, where $\alpha$ is the exact rational in Section 5.
The new independent scratch is discarded after retrieval.
Its generation and use are deterministic from the original
public sizes and, during the online scan, the local query and
replies. The stored tables, query distributions, reconstruction
and complete one-server view privacy therefore satisfy the
same claims as in Sections 1–5.
