# Two-server punctured-flat PIR with short Walsh prefixes

Sections 1–7 give the base punctured-flat protocol.
[Sections 8–10](header-packing.md) give the packed Walsh
replies, and [Sections 11–12](plane-gray.md) give bit-plane
setup and Gray-order scans.
The refinement in [Sections 13–14](unique-rank.md)
reads each raw offset once and compares two neighboring
public code dimensions. It reduces the exact worst-case
probe count further while retaining all six structured
envelopes, including $O(n\log_2 n)$ preprocessing
and $O(T(n)\log_2 n)$ online work.
[Sections 15–16](trit-block.md) give adaptive
Walsh storage. The two layouts share bulk and individual
access, saving exactly $3N/2$ persistent bits in packing
mode while preserving each query’s probe and reply counts.
[Sections 17–18](shared-activation.md) share the individual
coefficient array across both layouts. They save a further
$7N/4$ persistent bits in packed mode and never increase
the probe count on any database and query.
[Sections 19–20](disjoint-walsh.md) schedule disjoint blocks
from both layouts. They save a fixed fraction of the
worst-case probes for all sufficiently large sizes compared
with choosing just one layout, with the same stored state.
[Sections 21–23](volume-guard.md) compare larger code
dimensions against a certified lower bound on the preceding
worst-case count, sharpen the direct probe constant and
remove raw storage and wire bits for known padded zeros.
[Sections 24–26](dyadic-split.md) apply a guarded split
to non-power sizes. It lowers worst-case probes and
Walsh storage by fixed fractions on the stated interval
just above each sufficiently large power of two.
[Sections 27–28](odd-radix.md) also allow guarded fixed-radix
records at power sizes, reducing persistent Walsh bits
when selected and retaining the worst-case probe bound.
[Sections 29–30](parity-paired.md) use a public parity
relation to return every needed mod-five Walsh residue
in a pair. At sufficiently large power sizes they give
a direct worst-case bound below $2.757n^\theta$.
[Sections 31–33](all-sizes-pairing.md) allow the same pair
replies at padded sizes using exact raw maxima and a
lower witness for the dyadic plan. The final worst-case
probe bound is below $2.757N^\theta$ for every sufficiently
large size, with $N$ the next power of two.
[Sections 34–36](bulk-walsh.md) guarantee eight-coefficient
Walsh chunks in a guarded option with larger linear storage.
The eight-coefficient bound is below $2.673N^\theta$.
[Sections 37–38](wide-walsh.md) extend the guarded option
to 32-coefficient chunks for a worst-case bound below
$2.660N^\theta$ at every sufficiently large size.
[Sections 39–41](rotated-prefix.md) use a charged selector
for short prefixes. They lower the bound to $2.649N^\theta$
with $O(n(\log_2 n)^2)$ worst-case preprocessing.
[Sections 42–43](compact-prefix.md) store one 76-bit
record per chunk and a two-bit mode per query on eligible
sizes, saving persistent bits without increasing worst-case
probes or communication.
[Sections 44–45](rank-selected-prefix.md) choose shorter
orientation supports when their layout count decreases,
and use a length-24 support option to give a direct bound
below $2.643N^\theta$ at all sufficiently large sizes.
[Sections 46–47](fixed-512.md) use fixed-length
512-coefficient Walsh chunks and remove selector setup
at large widths. Total preprocessing is $O(n\log_2 n)$,
and the direct bound is below $2.642N^\theta$.
[Sections 48–49](hierarchical-radix.md) share radix
records across nested Walsh layouts, reducing persistent
state with no increase in worst-case probes or
communication.
[Sections 50–51](repacked-dyadic.md) bound the binary
fallback more tightly and allow the packed protocols
on dyadic segments. The direct eventual bound is
below $2.641N^\theta$.
[Sections 52–53](selective-layout.md) omit unused Walsh
orientations, coset records, and selector slots. Public
address ranks preserve every query and reply.
[Sections 54–55](padded-order.md) select generator
column orders at padded sizes. They lower the raw
maximum at selected sizes while preserving storage
and the Walsh reply bounds.
[Sections 56–57](tapered-padded.md) optimize expected
raw volume in the real prefix and compare a guarded
power partition. They give an eventual direct bound
below $3.29n^\theta$ in terms of the real length.
The [interval certificate](normalized-certificate.md)
supplies explicit rational witnesses for that coefficient.
The declared theorem uses the uniform construction and
resource bounds. The finite comparisons illustrate particular
public plan choices.
[Sections 58–59](local-columns.md) guard exact
single-column replacements at small dimensions.
[Sections 60–61](mixed-prefix.md) combine a power
prefix with a weighted padded tail. The [mixed-cut
certificate](mixed-certificate.md) gives a direct
bound below $3.185n^\theta$.

The first server stores the original database and reads the
in-range entries of a fixed list translated by a uniform
mask. In a binary component the second stores a Walsh
transform over $\mathbb F_3$. The
public list contains the puncture of a large affine flat at
every point outside the list. The client adds the entries
of its target's translated flat using the second server,
then subtracts the puncture using the first server. A
deterministically chosen binary linear code controls the
size of the list and the dimension of the flat.

Set
\[
 \theta=\tfrac12\log_2 3=0.792481250360578\ldots,\qquad
 \xi=1-\theta.
\]
The construction has actual worst-case bit probes
$\Theta(n^\theta)$, $O(n)$ bits per server, and total
preprocessing $O(n\log_2 n)$. The bounds, correctness
and privacy hold for all integers $n\ge2$, every database
and target, and every choice of the client masks.

## 1. Uniform code and offset list

The database size $n$ is a public input to each algorithm.
Let $m=\lceil\log_2 n\rceil$ and $N=2^m$. Use zero-based
database indices, interpreted as vectors in $\mathbb F_2^m$.
Pad the database with zeros up to size $N$. Write $D_x$
for the padded bit at $x$. Let $d$ be the greatest
nonnegative integer satisfying
\[
  2^{2d}3^m\le 2^{2m}.
\]
Thus $d=\lfloor \xi m\rfloor$. Both $m$ and $d$ are
computed by integer arithmetic. Dot products between
binary vectors are over $\mathbb F_2$, and $\odot$
denotes coordinatewise multiplication in $\mathbb F_2^m$.

The public code maps $v\in\mathbb F_2^d$ to
\[
 c(v)=(\langle v,g_1\rangle,\ldots,\langle v,g_m\rangle)
\]
using public columns $g_\ell\in\mathbb F_2^d$.
For $d=0$ use the zero-dimensional code with the one
zero codeword. The construction for any $d$ selects the
columns as follows. Write $w_j(v)$ for the weight of
the first $j$ coordinates of $c(v)$ after selecting
$j$ columns. At position $j+1$ choose the column $g$
minimizing the integer
\[
 I_j(g)=\sum_{v\in\mathbb F_2^d\setminus\{0\}}
            2^{j+1-w_j(v)-\langle v,g\rangle}.
\]
In the exponent the bit $\langle v,g\rangle$ is
interpreted as the integer zero or one. Break ties by
the smallest binary integer $g$. Enumerate every
candidate column and every nonzero $v$ for the sum.
Update the public weights $w_j(v)$ after the choice.
Empty sums in the $d=0$ case are zero.

For a nonzero $v$, a uniformly drawn column has dot
product zero and one with probability $1/2$ each,
so the expected multiplier of $2^{-w_j(v)}$ from a
new random column is $3/4$. Minimizing $I_j$ gives a
value no larger than this average after rescaling.
Iterating the resulting inequality gives
\[
 W:=\sum_{v\ne0}2^{-|c(v)|}
    \le (2^d-1)(3/4)^m.
 \tag{1}
\]
The right side is less than one because
$2^d(3/4)^m\le2^{-\xi m}<1$. If $c(v)=0$ for any
nonzero $v$, the sum would contain a term one.
Thus $c$ is injective.

For each nonzero message $v$ define the binary coordinate
subspace
\[
 E_v=\{x\in\mathbb F_2^m:x\odot c(v)=0\}.
\]
Let $E=\bigcup_{v\ne0}E_v$. The public list is a
concatenation of the $E_v$ block lists, in increasing
binary integer order of $v$. In each block, identify a
point $x\in E_v$ by the binary word made of its coordinates
at zero positions of $c(v)$, in increasing coordinate order.
Use increasing integer order of these short words.
The length of the full list, counting repeated points, is
\[
 A=\sum_{v\ne0} |E_v|
   =\sum_{v\ne0}2^{m-|c(v)|}
   =NW\le(2^d-1)(3/2)^m.
 \tag{2}
\]
All occurrences are kept and charged. Membership in $E$
can be tested by scanning the nonzero messages for a
witness $v$ with $x\odot c(v)=0$.

**Punctured flat property.** For $y\notin E$, the linear
map $v\mapsto y\odot c(v)$ is injective, since its having
a nonzero kernel vector would be exactly the membership
test for $E$. Define its image to be $L_y$, a
$d$-dimensional binary subspace of $\mathbb F_2^m$.
For each nonzero $v$, the point $y+y\odot c(v)$ lies
in $E_v$: its coordinate is zero wherever $c(v)$ is
one. These points are distinct and differ from $y$.
Thus all other points in the affine flat $y+L_y$ occur
in the public list, with one specified occurrence for
each.

## 2. Preprocessing, queries, and replies

Server 0 stores the $N$ raw bits $D_x$ in binary address
order. Server 1 stores the field elements
\[
 \mathcal F(u)=\sum_{x\in\mathbb F_2^m}
           D_x(-1)^{\langle u,x\rangle}\quad\text{in }\mathbb F_3,
\]
with two binary bits per canonical residue in binary
address order. Setup deterministically writes these tables
and discards all original or temporary state other than
the designated server encodings. The code
is recomputed from $n$ when required. It is independent
of the database and of all query coins.

For a desired position $i<n$, the client draws $m$ fair
bits to obtain $r\in\mathbb F_2^m$ and sets $y=i+r$.
Send $r$ to server 0 and $y$ to server 1, one message to
each.

Server 0 reads and sends the bits $D_{r+x}$, one for each
occurrence $x$ in the public list. Each occurrence costs a
new one-bit probe, including repetitions of addresses.

Server 1 tests $y\in E$. If so, it sends a length-zero reply in the same round and
makes zero probes. Otherwise it computes a basis of
$L_y^\perp=\{u:\langle u,z\rangle=0\ \forall z\in L_y\}$.
Use the rows $y\odot c(e_j)$ for the standard basis vectors
$e_j\in\mathbb F_2^d$ as the linear equations. Compute a
canonical nullspace basis by row reduction with the first
available pivot and increasing free-variable order. For
each binary coefficient vector of this basis, in increasing
integer order, read and return both stored bits of
$\mathcal F(u)$ for its corresponding $u$. This visits
exactly $2^{m-d}$ distinct records. Each server returns
one reply, with its size determined by the public parameters
and its own query. The client can compute both reply
lengths and orders from its state.

## 3. Exact recovery

The following descriptions use the same code and list
order as the servers. To find the bit corresponding to an
occurrence $x\in E_v$ in the raw reply, compute the starting
offset $\sum_{0<v'<v}2^{m-|c(v')|}$ of that block and add
the short binary index of $x$ in its zero coordinates.
Starting offsets can be maintained with one scan of the
nonzero messages.

If $y\in E$, find the first witness $v$ and return the
raw bit at its designated occurrence of $y$. Its address
was $r+y=i$.

Otherwise, over $\mathbb F_3$ compute
\[
 Z=2^{d-m}\sum_{u\in L_y^\perp}
       (-1)^{\langle u,i\rangle}\mathcal F(u).
\]
Powers of two, including negative powers, are units in
$\mathbb F_3$. Character orthogonality gives
\[
 \sum_{u\in L_y^\perp}(-1)^{\langle u,x+i\rangle}
  =\begin{cases}2^{m-d}&x+i\in L_y,\\0&x+i\notin L_y.\end{cases}
\]
In the second case there is a character in the subspace
pairing with $x+i$ to one, so addition by that vector pairs
opposite signs. Consequently $Z=\sum_{z\in L_y}D_{i+z}$.
For each nonzero $v$ use the occurrence
$x_v=y+y\odot c(v)$ in block $E_v$ of the raw reply.
Its bit is $D_{i+y\odot c(v)}$. By the punctured flat property
these are precisely the other points' bits in the sum $Z$,
with no repetitions within this use of the response.
Subtracting these bits in $\mathbb F_3$ gives $D_i$.
Its residue is zero or one, so it specifies the exact output
bit. Every reconstruction identity holds for every mask and
for all padded database values of the prescribed form.
The $d=0$ case is included: the list is empty, the flat
has only its target, and the second server sends the full
Walsh table.

## 4. Complete view privacy

Fix a database and two possible target positions. The
preprocessing is deterministic, and each server's local
state is independent of the target. For server 0, the
received $r$ is uniform on $\mathbb F_2^m$. For server 1,
the received $y=i+r$ is uniform on the same group for
each fixed $i$. Each local execution, including the choice
to send an empty reply, all computations and all addresses
and values accessed, is a deterministic function of that
server's query, public size and local preprocessed state.
The complete views thus have identical distributions for
the two targets, separately on each server. The mask and
client scratch are generated fresh and discarded on every
query. No client hint or server communication is used.

## 5. Exact probe count and resource bounds

The raw reply costs $A$ bits read. When the other server
returns a nonempty reply, its cost is $2^{m-d+1}$. The
inequality $A<N$ shows that $E$ is a proper subset, so
for every $i$ at least one mask gives the nonempty reply.
The exact worst-case probe count is therefore
\[
 T(n)=A+2^{m-d+1}.
\]
Both parts of the sum are charged even if underlying bits
are zero. Using $d=\lfloor\xi m\rfloor$ and $N\le 2n$ gives
\[
 A\le2^{\xi m}(3/2)^m=N^\theta,\qquad
 2N^\theta\le 2^{m-d+1}\le4N^\theta .
\]
This proves $\Theta(n^\theta)$ including the worst-mask lower
side. Communication has exact worst-case size $2m+T(n)$,
with no need for index-dependent headers or extra replies.
The persistent states consist of the $N$-bit and $2N$-bit
tables, respectively, with $3N$ aggregate bits. The public
size is supplied as an algorithm input, so neither role
accesses a persistent size record.

For preprocessing, initialize two arrays holding the raw
and residue representations of the padded bits. The
Walsh butterfly $(a,b)\mapsto(a+b,a-b)$ modulo three,
applied to the pairs along each coordinate in turn,
computes the stated transform by distributing the
character sum one coordinate at a time. This uses $m$
passes with $N/2$ butterflies each. Charge $O(m)$ bit
operations per butterfly, including generating addresses,
reading and writing the two-bit words, and advancing
counters. Initialization, padded bits, output construction,
and discarding scratch have cost $O(Nm)$ by an explicit
sequential scan. Thus total setup for the two roles is
$O(Nm^2)=O(n(\log_2 n)^2)$ bit operations.

For online computation, public code generation takes
$O(2^{2d}m^5)$ bit operations at each actor. Indeed
there are $m$ stages, $2^d$ candidates per stage, and
at most $2^d$ terms per candidate. Each count, dot
product, power of two or addition can be handled on
$O(m)$ bits. In the integer score the highest term
has at most $m+1$ bits and the sum adds at most $d$
bits to this width. Even scanning all bits with an
$O(m)$ address cost and schoolbook arithmetic fits
$O(m^4)$ bit operations per term. Maintain weights
in an addressed scratch array; the candidate and
message counters, updates, and tie breaking fit the bound.

For the raw reply, compute $c(v)$ by the $m$ binary dot
products for each nonzero $v$. Generate the short words
by binary counting, place their bits in the appropriate
zero coordinates, and address the translated point by an
XOR with $r$. The per-block preparatory work is polynomial
in $m$, with at most $2^d-1\le A$ blocks. For server 1,
membership testing scans at most $2^d-1$ messages.
For nonempty replies the nullspace equations use at most
$m$ rows each of length $m$, and elimination uses a
polynomial in $m$ bit operations, including explicit
indexing. Generate each nullspace vector from its short
binary coefficient word, so enumeration and addressing
cost at most a fixed polynomial in $m$ per returned
record. Both online algorithms charge every stored bit read
and every response-buffer write in the bit-operation account.

The client uses the same code, membership test, public
list ranks and nullspace enumeration. The raw reply can
be stored in an addressed bit buffer and scanned or
addressed at the specified occurrences. In a nonempty
Fourier reply it performs one character and modular
accumulation per residue, followed by the raw puncture
sum. Compute all per-block base offsets using a single
pass and $O(m)$-bit arithmetic, and compute each short
binary index by scanning at most $m$ coordinates. This
charges both reading all received bits into transient
buffers and any subsequent explicit buffer access. All
address sizes are $O(m)$, since every table, representation
or scratch array involved has length bounded by a fixed
polynomial in $N$. An explicit elementary implementation
of these loops with binary counters and schoolbook bit
arithmetic uses at most
\[
 O\big((T(n)+2^{2d})m^8\big)
\]
bit operations for the two servers combined, and the same
bound for the client. The fixed-degree row reduction,
formation of $m$ query bits at each role, all transient
addresses, and output arithmetic fit that bound. There
is no retained workspace. Since $2\xi<\theta$, these
computational bounds are $O(n^\theta(\log_2 n)^8)$.
In particular all online charges are within the track's
admissible exponent caps.

## 6. Exact structured declarations

The mathematical exponent $\theta$ is irrational:
$\log_2 3$ cannot be rational since positive integer
powers of two and three are never equal. Use the exact
rational
\[
 \alpha=
 \frac{1692802933680684038723686761240097303856134035664445156711831788}
      {2136079475584388374837405183669259626032564806512169789943947407}
 >\theta .
\]
Here is an exact comparison certificate. For $x=2,3$,
put $z_x=(x-1)/(x+1)$ and
\[
 l_x=2\sum_{j=0}^{259}\frac{z_x^{\,2j+1}}{2j+1},
 \qquad u_x=l_x+\frac{2z_x^{521}}{521(1-z_x^2)}.
\]
The integrated geometric series gives
$l_x<\ln x<u_x$ by termwise comparison of the positive
tail with its first denominator. The following comparisons
are of integers after clearing denominators:
\[
 \frac{7633673516312465891798123406120530793166580938040326904271028005}
      {9632623500983970158439143346154712425924639678645437237313009297}
 <\frac{l_3}{2u_2}<\frac{u_3}{2l_2}<\alpha<\frac9{10}.
\]
One reproducible verification is to compute each sum in
rational arithmetic, updating $z_x^{\,2j+1}$ by
multiplication by $z_x^2$, then cross multiply the
listed fractions. The product determinant of the outer
lower and upper fractions, upper numerator times lower
denominator minus lower numerator times upper denominator,
is one. Their denominators add to
$11768702976568358533276548529823972051957204485157607027256956704$,
which exceeds $10^{64}-1$. Any rational strictly between
two determinant-one neighbors has denominator at least
their denominator sum, since its positive integer
cross-differences with the neighbors multiply the two
denominators and add to its denominator. This also makes
$\alpha$ the least rational upper exponent with the
allowed denominator length.

The strictly positive gap $\alpha-\theta$ absorbs any
fixed power of $\log_2 n$ in an upper envelope. Thus
the following are the six full upper bounds for the
same protocol; the table entries are inside big-O:

| Resource | Upper envelope | Exact growth index |
|---|---:|---:|
| $T$ total server bit probes | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $S$ maximum persistent server bits | $n$ | $1$ |
| $C$ total message bits | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $P$ total preprocessing bit operations, using Sections 11 and 46–61 | $n\log_2 n$ | $1$ |
| $U$ total server online bit operations | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $L$ client bit operations | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |

Sections 5 and 8–61 give the direct probe,
representation and operation bounds for the submitted
implementation. The structured forms use the exact
rational growth-index grammar. For each
rational envelope, the logarithm of its fixed log factor
is $o(\log_2 n)$, giving the exact stated index. The
protocol is uniform, uses one query and reply per role
in one round, and proves no constant-probe milestone.


## 7. Relation to previous constructions

The finite-difference construction in the challenge reference
and in Henzinger and Ragavan's earlier paper extracts a
homogeneous monomial coefficient by distributing a mixed
difference across two locally masked evaluations. Their
modular-forms construction uses multiple quadratic phases
and Fourier-sparse functions on the cone of label differences.
Here the public binary code supplies a different identity:
a target-dependent affine flat has a puncture in a fixed raw
list, and its full sum is computed with a single unsigned Walsh
table. The exponent comes from balancing the code's weighted
enumeration bound $(2^d-1)(3/2)^m$ with the orthogonal
complement size $2^{m-d}$. The earlier methods motivate
charged precomputed transforms and additive query masking.
[Henzinger–Ragavan, *Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*](https://eprint.iacr.org/2025/2008).
[Henzinger–Ragavan, *Doubly-Efficient Private Information Retrieval from Modular Forms*](https://arxiv.org/abs/2611.11859).
