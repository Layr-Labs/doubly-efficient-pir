# Even-ball PIR with asymmetric offset radii

We give a single-round even-ball PIR under the exact same
maximum and aggregate persistent state lengths as the preceding
shifted-chunk and residual-bit scheme. In each main block it
reduces the probe radius on one role while keeping the other
role's radius. The total probe and communication counts are
pointwise at most their preceding values. For all sufficiently
large lengths they are at most $2/3+o(1)$ times those preceding
costs. The leading polynomial growth index is unchanged.

For $L=\log_2 n$ and $H=H_2(1/4)$ the direct bound remains
$O(2^{F_0}(\log_2 L)^{1-H})$, with the cap-specific baseline
$F_0$ in Section 5. Sections 1 through 8 give the preceding
public plan and bounds. Section 9 defines the asymmetric
retrieval on that layout. The same quadratic-phase geometry
of Henzinger and Ragavan supports both selectors.
[Quadratic-phase method, Section 6](https://arxiv.org/html/2611.11859v1)

## 1. Public layout and exact budget

For $n\ge2$ let $m_0=\lceil\log_2 n\rceil$. Define
$$
A(d,D)=\sum_{\substack{0\le j\le D\\ j\ {\rm even}}}\binom d j
$$
for dimensions $d\ge1$, summing only weights at most $d$, and take
$A(d,D)=0$ if $D<0$. Let $d_o$ be the least positive integer $d$
with $A(d,\lfloor d/2\rfloor-\lfloor\sqrt d\rfloor)\ge n$. It is
finite and $d_o=\log_2 n+O(1)$ by the elementary tail estimate in
Section 5. The public budget and parameters are
$$
m=\max\{d_o,m_0+2\lfloor\log_2 m_0\rfloor\},\quad
B=2^m,\quad h=\lceil\log_2(m+1)\rceil,\quad
b=40h+8,\quad M=2^{h-1}.
$$
The symbols $b$ and $M$ denote record width and chunk length. Put
$$
R_0=\max\{1,\lfloor\sqrt{\lfloor m/h\rfloor}\rfloor\},\qquad
p_0=n/B,\qquad p_j=(1+j/R_0)p_0 \quad(0\le j\le h).
$$
These rational densities are computed by integer comparisons. Put
$N=\lfloor n/b\rfloor$. If $N=0$ the raw protocol is used.
For each $j$ with $p_j<1/2$ form a tentative plan as follows, writing
$p=p_j$. For $d$ from $d_{\min}=\max(1,\lfloor m/2\rfloor)$
through $m+1$, set $A_d=A(d,D_d)$ for the largest even
$D_d\in[0,d]$ such that $A(d,D_d)\le p2^{d-1}$. Set $A_d=0$ if
there is no such even cutoff. If none of these capacities exceeds $N$,
discard this tentative plan. Otherwise start just below the first dimension
whose capacity exceeds $N$. Beginning with remainder $N$, process the
dimensions in descending order and take as many full blocks of capacity
$A_d>0$ as fit in the current remainder. Subtract the used capacity
before advancing to the next dimension. At $d_{\min}$ stop and leave
the unused input bits as a raw suffix. If there are no blocks, discard the
tentative plan. Each block gets the next $A_d$ consecutive $b$-bit records
and uses all the even masks of weight at most $D_d$ as data labels, with
coordinate $d$ the least significant bit in their numeric order.

Use $t$ for the raw suffix bit count, and $t_0=\lceil t/2\rceil$ and
$t_1=\lfloor t/2\rfloor$ for its public split. A block of dimension $d$
contributes $2^{d-1}$ residues to each role's transform array. Let $V$ be
their total over selected blocks and $\nu=\lceil V/M\rceil$.
Section 3 gives exact persistent lengths $bV+\nu+t_j$ for roles
$j=0,1$, and aggregate $2(bV+\nu)+t$. For each block let
$k=D_d/2$ and $\kappa(d,k)=\sum_{i=0}^k\binom di$.
Let $Z$ be the sum of these $\kappa(d,k)$ over selected blocks.
The public probe upper count for this plan is
$$
\widehat T=2(b+1+34h)Z+t.
$$
Keep a tentative plan only if $bV+\nu+t_0\le B$ and $\widehat T\le n$.
Among the kept plans and the raw protocol choose the smallest public
probe upper count, breaking ties by smaller maximum state and then
by increasing $j$, with the raw protocol last. The raw protocol's
public probe count is $n$. All choices use exact integers.

In the raw protocol there are no coded records and both queries are
empty. Role $j$ stores and returns its public half of the entire database,
using $t=n$. The total probes and communication are both $n$ and the
maximum state is at most $B$ since $B\ge n$. The client selects the bit
in the proper reply. The complete role views are constant for fixed
database and $n$, independent of the index. All planning and both tests
are deterministic and depend only on $n$. Our analysis proves eventual
selection of a coded plan.

## 2. Transform blocks and queries

Work separately for each block, using its width $w$, dimension $d$
and cutoff $D$. In the indexed plan $w=b$. A record is its
little-endian integer in $[0,2^w)$. Use the ring $R_w=\mathbb Z/(2^w+1)\mathbb Z$ with canonical
representatives $0,\ldots,2^w$. The canonical reply and temporary buffer width is $w+1$ bits.
The ring modulus is odd and two has explicitly computable inverse
$(2^w+2)/2$. Addition, multiplication and reduction are ordinary integer
operations.

Write $E=\{x\in\mathbb F_2^d: |x|\text{ is even}\}$ and
$R=\{y\in\mathbb F_2^d:y_d=0\}$. For a binary vector $u$ let
$\overline u=u+u_d\mathbf 1$, where $\mathbf 1$ has all coordinates one.
Then $\overline u\in R$ and $\overline u\cdot x=u\cdot x$ for $x\in E$.
In numerical order on the first $d-1$ bits, an element of $E$ sets
its last bit to their parity and an element of $R$ sets it to zero.
This makes the dot product between the two sets the ordinary binary
dot product on the first $d-1$ bits. Write
$$
Q(x)=\sum_{1\le j\le \ell\le d}x_j x_\ell\pmod 2.
$$
On even vectors, expanding gives
$Q(x+i)+Q(x)+Q(i)=i\cdot x$. Also $Q(x)=|x|(|x|+1)/2\bmod2$.
Denote the ring value of the record at label $x$ by $f(x)$, and set
$f(x)=0$ at unused labels. Role $j\in\{0,1\}$ stores
$$
F_j(y)=\sum_{x\in E}f(x)(-1)^{jQ(x)+y\cdot x},\qquad y\in R,
$$
in numerical address order. Each role concatenates these arrays in the
public block order, encodes the resulting vector as in Section 3, and
appends its raw suffix interval. Public size and role determine the
layout. Setup retains no original database or temporary arrays.

The client computes the active block and label $i$ of its desired record
when the target lies in the coded database. It uses a fixed first label
as a dummy in every other block. If the target is in the raw tail, all
labels are dummy. In each block it draws $d-1$ fresh unbiased bits for
an independent uniform $r\in R$. Role 0 receives $r$ and role 1 receives
$r+\overline i$. Queries concatenate these words, one per block.
Each role enumerates all binary offsets $u$ with $|u|\le k$ in increasing
weight and then increasing numeric order. On local query $q$ it uses
Section 3 to decode and return the canonical word at $F_j(q+\overline u)$
for each offset. It also appends its entire raw interval in order. Each
bit read is charged, including any repeat. Queries and replies have public lengths.
There is exactly one message in each direction for each role, with no
server-to-server messages.

### Selector, perfect correctness and privacy

For each block choose $a_j\in R_w$ for $0\le j\le k$ so that
$$
h(v)=\sum_{j=0}^k a_j\binom vj,\qquad h(4\ell)=\mathbf1_{\ell=0}
\quad (0\le\ell\le k).
$$
The binomial inputs are integer coefficients reduced in the ring.
Taking row $r$ to the $r$-th forward difference at zero is a unit lower
triangular row operation. The $j$-th column is the evaluation of
the rational polynomial $x\mapsto\binom{4x}{j}$ of degree $j$
with leading coefficient $4^j/j!$. Its $r$-th difference is zero
for $r>j$ and $4^j$ for $r=j$. These are integer identities.
All diagonal values are units in the odd ring, so back substitution
solves the system for every $k$, including zero. The needed inverses
are powers of the explicit inverse of two. Define
$$
c_s=(-1)^s\sum_{j=s}^k a_j 2^{-j}\binom{d-s}{j-s}\quad(0\le s\le k).
$$
For binary $z$ one has
$h(|z|)=\sum_{|u|\le k} c_{|u|}(-1)^{u\cdot z}$.
Indeed $\binom{|z|}{j}$ is the elementary symmetric polynomial of degree
$j$ in the coordinate bits. Write each bit as
$(1-(-1)^{z_\ell})/2$ and expand. A given size-$s$ product of
characters occurs in exactly $\binom{d-s}{j-s}$ choices of the degree-$j$
support, with factor $(-1)^s 2^{-j}$.

In the active block the client computes
$$
\frac12\sum_{|u|\le k} c_{|u|}(-1)^{(r+\overline u)\cdot i}
\left(F_0(r+\overline u)+(-1)^{Q(i)}
                         F_1(r+\overline i+\overline u)\right).
$$
After expanding the two transforms, the coefficient of $f(x)$ is
$$
(-1)^{r\cdot(x+i)}
h(|x+i|)\frac{1+(-1)^{Q(x+i)}}2 .
$$
Here $\overline u$ and $u$ have the same dot product on even vectors,
and the phase identity applies since both labels are even. All populated
labels in the block have weight at most $D$. Thus $x+i$ has even weight
at most $2D=4k$. At an even weight $v$, the gate
$(1+(-1)^{Q(x+i)})/2$ is one exactly when $v$ is a multiple of four.
The interpolation then vanishes unless $v=0$. At zero the coefficient
is one, so the expression is the active record as a canonical residue.
The client outputs its requested bit. A raw target is read from the
prescribed position in the raw tail replies. The protocol is correct
on every input and every mask.

For a fixed database, either role's query is product uniform across
the public sequence of blocks. In each block its local query is either
the uniform mask or its translation by a fixed vector. The
preprocessing is deterministic and independent of the target.
The complete view including addresses, values, local operations and
replies is a deterministic function of that role's original state,
public size and role, and its own query. Its law is identical across
indices. All client randomness is fresh and there is no persistent
client state or private hint.

## 3. Chunk storage and charged reads

For $V>0$, split each role's ordered vector into consecutive chunks of
$M$ residues and a last shorter chunk if required. Let $\nu=\lceil V/M\rceil$.
A chunk of length $k_0\in[1,M]$ is described below. All role state
offsets and chunk boundaries are public. The chunk representation consists
of $bk_0+1$ bits. For the description of its exception index put
$\lambda=\lceil\log_2(k_0+1)\rceil\le h$. An exceptional index is one whose canonical ring value is $2^b$. Let $r$ count the exceptional indices. The $bk_0+1$ bits consist of a mode bit and  $k_0$ words of $b$ bits. When $r=0$ the mode is zero and the ring elements are stored as ordinary words in place. When $r>0$ the mode is one. The first $rb$ bits after the mode encode the set of exceptional indices and zero padding. The remaining $b(k_0-r)$ bits store the ordinary words in their original relative order. In this mode a lookup needs the membership of index $i$ and the number $s$ of exceptional indices strictly less than $i$. If $i$ is exceptional its value is $2^b$. Otherwise its ordinary word is at zero-based word index $r+i-s$ after the mode bit. This layout leaves the requested data accessible once membership and rank are known.

### Exception-set layout

All fields are little-endian fixed-width integers. Put
$$
\gamma=\lceil\log_2(h+1)\rceil,\qquad p=\left\lfloor\frac h\gamma\right\rfloor .
$$
Here $1\le\gamma\le h$ and $p\ge1$. Write $r$ in a $\lambda$-bit prefix and immediately after it write an encoding of the sorted $\lambda$-bit exceptional indices. This encoding is recursive. At its root the input is a sorted list of $a=r$ distinct keys of width $w=\lambda$. Each child uses the suffixes of the keys in a fixed prefix interval, with its key count $a$ and remaining bit width $w$ known to the decoder. A subtree is encoded only for a nonempty list.

For $a>p$, set $\ell=\lceil\log_2 a\rceil$, so $1\le\ell\le w$. Partition the keys by their $\ell$ most significant bits into $2^\ell$ buckets. A table at the start of the node has one entry per bucket in increasing numeric order. Its three fields are the number of keys in strictly earlier buckets, the number of keys in this bucket, and a bit offset relative to the start of the node. Use $\ell+1$ bits for each count and $h_{\rm ptr}=\ell+\gamma+7$ bits for the bit offset. The offset points to that bucket's child encoding after the table. For an empty bucket use offset zero and no child. For a nonempty bucket encode its subtree of $w-\ell$-bit suffixes after the table, concatenating the child encodings in bucket order. The size estimate below ensures that all offsets fit. A singleton child with width zero has an empty encoding and its relative offset may be the end of the node.

For $a\le p$ the node is a leaf of this outer recursion. A singleton stores just its one $w$-bit suffix. When $a\ge2$, store a binary tree of the $a$ suffixes followed by the $a$ suffixes in sorted order. To define the tree, a nonsingleton interval splits at the most significant bit at which its first and last suffixes differ. Its children are the nonempty consecutive intervals with bit zero and bit one at that position. A singleton is one terminal. There are $2a-1$ nodes, numbered in preorder starting with zero. Each node record contains, in order, one terminal bit, an $\omega$-bit split position, two $\iota$-bit child node indices, and an $\iota$-bit suffix rank relative to this leaf. Use
$$
\omega=\lceil\log_2(w+1)\rceil,\qquad \iota=\lceil\log_2(2a+1)\rceil.
$$
The suffix rank is used at terminals. Split positions count from the most significant bit, starting at zero. Every unused field is zero. This binary tree records just the first differing positions and rank order of the keys, so a decoder does not need to access a suffix word at every split.

### Space bound and point lookup

At an internal node of the outer recursion, $a>h/\gamma$ implies $\gamma\le2\ell+2$. For $\gamma\ge4$ this follows from $h\ge2^{\gamma-1}$ and $\log_2\gamma\le\gamma/2$, and the smaller $\gamma$ satisfy it because $\ell\ge1$. So each bucket entry has at most $16\ell$ bits. The node's own table has at most $32a\ell$ bits, since $2^\ell\le2a$. A bottom leaf of width $w$ and count $a\ge2$ has $\omega\le w$ and $\iota\le w+2$, using $a\le2^w$ and $w\ge1$. Each tree node has at most $11w$ bits. Including the suffix list gives at most $23aw$ bits. A singleton fits this estimate even at $w=0$ by its separate rule.

Charge table bits to the keys in that table's node at rate $32\ell$ per key, and bottom leaf bits at rate at most $32w$ per key. On any path the total consumed prefix width plus its remaining suffix width equals the starting width. Thus every subtree of width $w$ and count $a$ occupies at most $32aw$ bits. At an internal node
$$
2^{h_{\rm ptr}}\ge 128a(h+1)>32aw,
$$
so even an offset equal to the end of the node fits. The count prefix and whole exception-set encoding occupy at most $\lambda+32r\lambda\le33rh\le rb$ bits. Remaining metadata-region bits are zero padding. Thus there is room for every ordinary payload in exactly $bk_0+1$ bits, including the mode.

A mode-one reader first obtains $r$ and starts at the root. At an internal node, the current query suffix's first $\ell$ bits select one bucket entry. Add its count of earlier keys to the accumulated rank. If the bucket is empty, return a membership miss with this rank. Otherwise follow the relative pointer and continue with that bucket's count and the remaining suffix bits. With a singleton at the bottom, compare the query suffix with the one stored value. The known shared prefix gives the unique value when the suffix width is zero.

For a bottom leaf of count $a\ge2$, read its entire binary tree into transient memory. Follow the split bits of the query suffix $x$ to a terminal and read the single stored suffix $y$ at that terminal's rank. If $x=y$, membership and local rank are known. Otherwise, let $q$ be the first differing bit between $x$ and $y$. Consider the subtree on the followed path after all splits at positions less than $q$. Its keys share their prefix through position $q$ with $y$. In fact every split is the earliest varying bit in its interval, and the next split cannot be at $q$ because following $x$ there could not reach a key with the other bit at $q$. Sibling subtrees rejected at earlier splits differ from $x$ at a position less than $q$, which places all of their keys on a fixed side of $x$. Therefore the keys of the selected subtree are exactly the keys having the common prefix before bit $q$. If $x$ has zero at $q$, its insertion rank is the minimum rank of this subtree. If it has one at $q$, the rank is one past the maximum. Both extrema are obtained by following left or right children in the already-read binary tree. This proves exact local rank on misses as well as hits. Adding the accumulated counts gives the chunk rank $s$ used to retrieve an ordinary record.

At an outer internal node the reader accesses one entry of at most $16\ell$ bits. The sum of these widths on a path is at most $16\lambda$. At a bottom leaf of count $a\le p$, its tree record size is at most $1+\gamma+3(\gamma+1)=4\gamma+4$, and the whole tree uses at most $16a\gamma\le16h$ bits. Reading one $w$-bit suffix costs at most $h$ additional probes. Counting the mode, $r$, these steps, and at most one $b$-bit ordinary read, every lookup uses at most $1+b+34h$ bit probes. It uses no cached paths across queries, and this bound charges each mode and metadata read.

Each lookup can be implemented in $O(h^2)$ bit operations. Addresses are $O(h)$ bits. Reading all persistent bits in a lookup with $O(h)$ address and indexing work per bit costs $O(h^2)$. Each internal bucket's entry address multiplies an $O(\ell)$-bit index by a field layout width of $O(\ell)$, so its multiplication costs $O(\ell\log_2(h+1))=O(h\ell)$ by binary arithmetic. All relative addresses, chunk bit offsets, ranks and counts require at most $O(h)$ work per step, and there are at most $h$ steps. In the bottom tree each traversed node record has $O(\gamma)$ bits, each indexed operation is charged at most $O(h)$ per bit, and there are at most $O(a)$ traversal steps including the two extremal paths. Local arithmetic for each of these steps costs $O(\gamma^2)$, since the temporary node indices, their field boundaries and bit positions use $O(\gamma)$ bits. The result is $O(a\gamma h)\le O(h^2)$. Reading and returning the canonical representation also fits this bound.

An indexed read first determines the chunk index and local index by splitting
the binary position at bit $h-1$. If its chunk index is $c$, its starting
bit position is $c(bM+1)$, because every preceding chunk is full. The
multiplier $bM+1$ has $O(h)$ bits, so schoolbook arithmetic computes
the starting position with $O(mh)$ bit work. With that base retained
in transient memory, adding a local offset and charging all indexed accesses
costs $O(m)$ bit work per probed bit. The $O(b)$ bits from the chunk
and its $O(h^2)$ local work therefore take $O(mb)$ bit work in total.
This also handles the shorter last chunk, whose length follows from $V$.

## 4. Uniform setup and online work

The planner is computed by Pascal tables and integer arithmetic on
$O(m)$-bit counts, including the dimension search, comparisons to
$p2^{d-1}$, block quotients, state and probe totals. This takes a fixed
polynomial in $m$ bit operations. The number of dimensions and block
copies is $O(m)$ on the eventual coded plan by Section 5. Implement the
block plan without enumerating copies during the cap test, storing
multiplicities and multiplying their candidate costs by exact integer
arithmetic. Testing the $h+1$ densities adds at most a polynomial
in $m$. Any selected coded plan in the finite remaining range can
be absorbed into the absolute constants of the work bounds. All selected
states meet the exact budget.

Initialize a block by scanning the even inputs in numeric order and
using the next record when its weight qualifies, otherwise zero. Compute
the weight and quadratic sign using a scan of the label. Charge at most
$O(m)$ bit work per bit accessed, including initialization addresses.
The client can unrank a label in polynomial bit work from its record
number: choose each digit in numeric order by comparing the remaining
rank with the Pascal count of allowed even-weight completions for its
zero choice. This also identifies the public first label for a dummy
query. Each party can calculate block boundaries and reply offsets from
the same counts.

Use $d-1$ binary Walsh passes on each block as determined by the first
$d-1$ coordinates. Ring sums and differences on canonical words cost
$O(b)$ bit operations. In each pass, for every group of two halves,
copy and rewind the first half to a work tape. Read it together with
the second half and append sums to the output stream and differences to
another tape. Rewind and append the differences. Heads move by one bit
at a time and traversals add a constant factor. Binary loop counters for
sequential halves cost amortized constant per increment because a carry
into position $a$ occurs at most once per $2^a$ steps. These passes cost
$O(bd2^{d-1})$ per block across both roles.

Build the chunks in order, reusing one chunk-sized temporary workspace
with local $O(h)$-bit addresses. A sequential scan gives each chunk's
exceptional indices in increasing order and the remaining payloads in
order. A chunk with $r$ exceptions takes $O(rh^2)$ local bit work to
build its rank metadata as follows. For each internal trie node, reserve
its bucket table, then scan the node's interval of the sorted keys.
Only the next $\ell$ bits of its keys are needed. Consecutive key addresses
in the scan use stride $\lambda$. One bucket entry has $O(\ell)$ bits,
and there are at most twice as many buckets as keys. Using local addresses,
each internal node with $a$ keys charges $O(ah\ell)$ bit operations,
including computing prefix counts, allocating the child offsets, filling
the table, and passing child intervals to the routine. The recursion
stores the cursors on a sequential stack. The charged $\ell$ values on
each key's path sum to at most $\lambda$.

At a bottom leaf copy its suffixes in sorted order. Construct the binary
tree by reading the first and last suffix of each subinterval, finding
their first differing bit, and locating its split boundary via binary
search on the sorted suffixes. Each such interval requires $O(h^2)$
bit operations including local addresses. In particular the at most
$O(\log_2(h+1))$ search steps can multiply an $O(h)$-bit index by
the stride $\lambda$, which has $O(\log_2(h+1))$ bits, and add the
result to an offset. Their work is $O(h(\log_2(h+1))^2)=O(h^2)$.
The preorder positions of both children follow from the child counts.
There are at most $2r$ tree records across the bottom leaves.
This gives the claimed $O(rh^2)$ local build bound.

Reading the chunk inputs, appending their completed layouts in order,
and writing the suffix segments cost $O(bVm+nm)$ bit operations even
charging $O(m)$ per indexed bit. Over both roles the sum of the local
build costs is $O(Vh^2)$. If local workspace accesses are charged at
the global address width, their total is still $O(Vmh)$: the internal
table and key scans cost $O(am\ell)$ per node, and the bottom leaf
operations cost $O(mh)$ per key or record. For the latter computation,
global addresses can add an $O(m)$-bit base to the same local offsets
during each binary search step. A chunk adds one mode bit. Processing all
of these bits costs $O(\nu m)$ and $\nu\le V$ for $V>0$.
The coded layout has $bV\le B=O(n(\log_2 n)^2)$ and
$b=\Theta(h)$. Initialization, streamed butterflies, charged chunk
index creation and raw copying thus cost
$O(\operatorname{poly}(m)+m(bV+n))=O(n(\log_2 n)^3)$.
The raw alternative fits the same bound.

In the coded plan, total communication is exactly
$$
C=2\sum_{\rm blocks}(d-1)+2(b+1)Z+t .
$$
Every offset of a fixed weight may be generated in increasing numeric
order by moving the lowest one with a zero above it, then moving its
lower ones to the lowest available positions. Testing the terminal
combination and generating the successor takes $O(m)$ bit work per
offset. Public block offsets and word addresses and lookup and reply
formatting cost $O(mb)$ per returned word. The raw suffix takes
$O(mt)$ bit work including indexing. Thus total server work is
$O(\operatorname{poly}(m)+mbZ+mt)$. The client computes coefficients
in polynomial bit work by Pascal binomial arithmetic, forward
differences and substitution, using ordinary schoolbook ring
arithmetic on $O(b)$-bit residues. It computes signs from the masks
and offsets, reads the appropriate canonical words, multiplies and
accumulates modulo the explicit odd integer, and parses the reply
bits with charged buffer accesses. At a word this costs at most
$O(mb+b^2)=O(mb)$ for large $m$. The client work is
$O(\operatorname{poly}(m)+mbZ+mt)$. In the raw plan it suffices to
parse the two fixed-order raw intervals and select the requested bit,
which fits the online bounds for its finite eventual exception range.

## 5. Quantitative tail, storage and probes

Write $L=\log_2 n$, let $H=H_2(1/4)$, and denote the Gaussian
density and survival function by $\phi$ and $\overline\Phi$. For the
asymptotic analysis, set
$$
A_L=\sqrt{L/\ln L},\qquad
\overline\Phi(u_0)=p_0,\qquad
F(x)=xH_2\!\left(\frac14-\frac{u_0}{4\sqrt x}\right)
       -\frac12\log_2 x,\qquad F_0=F(m).
$$
These analytic quantities are for the estimates. The planner uses
only its integer operations.

We first record the even-weight tail estimate used for both plans.
For even $D$ write $u=2(d/2-D)/\sqrt d$. If $d=\Theta(L)$ and
$\sqrt{\ln L}\le u\le3\sqrt{\ln L}$, then uniformly
$$
\frac{A(d,D)}{2^{d-1}}
 =\overline\Phi(u)
   \left(1+O\left(\frac{(\ln L)^2}{L}+
                       \sqrt{\frac{\ln L}{L}}\right)\right).
\tag{1}
$$
For a weight $j$ write $v=2(d/2-j)/\sqrt d$. Stirling's bounds
and entropy expansion at one half in the window
$|v|\le5\sqrt{\ln L}$ give
$$
\frac{\binom dj}{2^{d-1}}=
 \frac{4}{\sqrt d}\phi(v)
 \left(1+O\left(\frac{(\ln L)^2}{L}\right)\right).
$$
The logarithmic exponent error there is $O(v^4/d)$, and
the prefactor error is $O((1+v^2)/d)$. Downward even weights have
mesh $4/\sqrt d$ in $v$. Since $\phi$ decreases for $v>0$,
the Gaussian sum starting at $u$ differs from its integral by
at most $(4/\sqrt d)\phi(u)$ before removing the far tail. The
standard normal tail bounds
$$
u\le \frac{\phi(u)}{\overline\Phi(u)}\le u+1/u\quad(u>0)
$$
follow from integration by parts with one remainder term, and
give the asserted relative mesh error. The excluded tail above
$5\sqrt{\ln L}$ is $O(L^{-25/2})$ for the even law by comparison
with twice the binomial tail and its exponential moment bound,
and the Gaussian tail obeys the same bound. This is negligible
relative to $\overline\Phi(u)$ on the stated range. The same
Stirling sum at bounded $u$ gives relative error $o(1)$, by
using a fixed window followed by a tail bound and then letting
that window grow. At the trial reference cutoff the normalized
even capacity therefore tends to $\overline\Phi(2)>0$. In
particular the reference search stops at $d_o=L+O(1)$. The
budget parameter then satisfies $m=L+2\log_2 L+O(1)$ and
$p_0=\Theta(L^{-2})$. The tail bounds also show
$u_0=(2+o(1))\sqrt{\ln L}$.

For all sufficiently large $n$, $R_0=\Theta(A_L)$ and
$h/R_0=o(1)$, so every trial has $p_0\le p_j\le2p_0$.
Fix any such trial and $d\in[d_{\min},m+1]$. Equation (1) at the near and
far endpoints of its range puts the cutoff $u_d=2(d/2-D_d)/\sqrt d$
and its next even neighbor in that range for large $L$.
The ratio of their Gaussian tails is $1+O(A_L^{-1})$, by the
mesh and the bound on the Gaussian logarithmic derivative above.
The exact maximal cutoff and (1) therefore show uniformly
$$
A_d=p_j\,2^{d-1}\bigl(1+O(A_L^{-1})\bigr),
\qquad
\ln\frac{\overline\Phi(u_d)}{p_0}
   =\ln(1+j/R_0)+O(A_L^{-1}).
\tag{2}
$$
In particular the capacities are positive in the search interval,
and their adjacent ratios are $2+O(A_L^{-1})$. There is a first
capacity greater than $N\sim n/b$ by dimension $m+1$, and at
$d_{\min}$ the capacity is smaller than $N$. The largest
chosen dimension is the one immediately below this first greater
capacity. It is occupied and satisfies
$$
d_{\max}=m-\log_2 b+O(1)
\tag{3}
$$
by (2). Greedy division leaves less than $A_d$ records after each
dimension, hence there are only a bounded number of blocks per
dimension. At the end the suffix has
$$
t<b(A_{d_{\min}}+1)=O(bL^{-2}2^{m/2}+b).
\tag{4}
$$
In particular $t=n^{1/2+o(1)}$ as an upper bound.

Each block has payload $bA_d$ and $b2^{d-1}$ bits of state before
counting flags. By (2), there is a uniform absolute $c>0$ such that the
sum of those latter bits is at most $n/[p_j(1-c/A_L)]$ for all large $n$.
The constant may be chosen uniformly for trial densities between $p_0$
and $2p_0$: the error and Mills bounds in (1) are uniform on their
whole range. The flags satisfy $\nu\le V/M+1$. Since $M=\Theta(m)$, one has
$1/(bM)=o(1/A_L)$, and (4) gives $t+1=o(B/A_L)$.
Choose a fixed positive integer $J$ large
enough that $J/R_0\ge (2c+1)/A_L$ for all large $n$.
The grid contains $J$ eventually since $h$ tends to infinity.
The storage test for that trial passes: inserting
$p_J=(1+J/R_0)n/B$ gives the bound
$$
bV+\nu+t_0
 \le \frac{B(1+1/(bM))}
          {(1+J/R_0)(1-c/A_L)}+1+t_0 < B
$$
for all sufficiently large $n$. The planner has no need to know $J$.

For coded probes the Gaussian logarithmic derivative is at least
a constant times $\sqrt{\ln L}$ on the segment between $u_d$
and $u_0$. For the fixed trial $J$, (2) gives
$$
|u_d-u_0|\sqrt d
 =O(J A_L/R_0+1)=O(1).
\tag{5}
$$
At $k=D_d/2=d/4-u_d\sqrt d/4$, binary entropy has bounded derivative
in a fixed neighborhood of one quarter. Stirling and the ratio
bound on lower layers give
$$
\log_2\kappa(d,k)
 =F(d)+O(1).
\tag{6}
$$
The layer ratio going down from $k$ is at most a fixed constant
below one, so replacing the final layer by the entire ball changes
this logarithm by at most an absolute constant. Differentiating
$F(x)$ at fixed $n$ shows uniformly for $m/2-O(1)\le x\le m+1$
that $F'(x)=H+O(u_0/\sqrt m+1/m)$. In particular $F'(x)\ge H/2$
eventually. Bounded multiplicities and a geometric sum now give
$Z\le 2^{F(d_{\max})+O(1)}$. Using (3) and the
derivative estimate gives
$$
F(d_{\max})=F_0-H\log_2 b+O(1).
$$
The raw suffix (4) is negligible relative to $2^{F_0}$:
Taylor at one quarter gives $F_0=HL-O(\sqrt{L\ln L}+\log_2 L)$
and $H>1/2$. It follows that the public probe bound satisfies
$$
\widehat T_J
 \le 2^{F_0+(1-H)\log_2 b+O(1)}
 =O(2^{F_0}(\log_2 L)^{1-H}).
\tag{7}
$$
The trial passes the probe test eventually, since its upper bound is
$o(n)$. The planner selects some coded trial with public probe count
at most that of trial $J$. Equation (7) bounds its actual worst-case
probes as well.
It also bounds communication after absorbing the polynomial-size
queries, and multiplying by $O(m)$ plus $\operatorname{poly}(m)$
gives the server and client bit work. The setup and state bounds
from Sections 1 and 4 hold jointly. All quantitative estimates
above are for this same protocol and public parameters.

## 6. Actual worst-case probe comparison

The preceding fixed-increment indexed even-ball plan uses the same
cap and greedy dimension range, with $b_{\rm old}=4h^2+8$ and
$p_{\rm old}=(1+\Delta)p_0$ for
$\Delta=\min(1/4,h/\lfloor\sqrt m\rfloor)$.
For large $n$ it selects its coded plan. Equations (1) and (2)
apply to its density and largest occupied dimension
$d_{\rm old}=m-\log_2 b_{\rm old}+O(1)$, with $j/R_0$ replaced by
$\Delta$. Here
$$
\Delta A_L=\Theta(\sqrt{\ln L})\longrightarrow\infty .
$$
The logarithmic Gaussian tail difference is
$\ln(1+\Delta)+O(A_L^{-1})=\Theta(\Delta)$ and is positive.
Since the magnitude of its derivative is at most a constant times
$\sqrt{\ln L}$ on this interval, the old cutoff fulfills
$(u_0-u_{\rm old})\sqrt{d_{\rm old}}=\Omega(\sqrt{\ln L})$.
The binary entropy derivative at the corresponding relative offsets
near one quarter is bounded below by a positive constant. Thus Stirling
gives
$$
\log_2\kappa(d_{\rm old},D_{\rm old}/2)
 \ge F(d_{\rm old})+\Omega(\sqrt{\ln L})-O(1).
$$
The all-zero database has no exceptions in either role's transforms.
Each indexed retrieval in the old plan then reads its mode bit and
its $b_{\rm old}$ payload bits. In particular, its actual worst-case
total probe count $T_{\rm old}$ is at least
$2(b_{\rm old}+1)\kappa(d_{\rm old},D_{\rm old}/2)$.
Using the derivative bound on $F$, this proves
$$
\log_2 T_{\rm old}
 \ge F_0+(1-H)\log_2 b_{\rm old}+\Omega(\sqrt{\ln L})-O(1).
$$
Together with (7) this gives the stated ratio for all sufficiently
large $n$. This comparison is against actual worst-case probes of the
specific preceding fixed-increment plan. The same new upper bound
continues to improve the unindexed single-block fallback comparison
of that preceding proof. Section 5 alone establishes the direct
growth-index upper bound in this submission.

## 7. Smaller records with shifted chunks

The protocol first computes the public density-search plan in
Section 1, called the indexed plan here. It uses that plan as one
option and may replace all its transform blocks by the shifted-chunk
layout below. If the indexed plan is raw, the final protocol is raw.
Otherwise the raw suffix and its split are retained in every option.
Every option is determined by $n$ alone.

### Block replacement and public comparison

For a coded indexed plan, always test $a_*=3$. Also test $a_*=4$
if $16$ divides $b$, which is exactly the case of odd $h$. Set
$w=b/2^{a_*}$ and in each block replace $(d,D)$ by
$(d',D')=(d+a_*,D+2)$. The new even ball must contain at least
$2^{a_*}A(d,D)$ labels. Test this by exact binomial counts, and
discard the option if any block fails. Use only the first
$2^{a_*}A(d,D)$ even masks of weight at most $D'$ in numeric order,
setting all other coefficients to zero. In that block, take the
exact same consecutive segment of original database bits and
partition it into words of width $w$ instead of $b$. Thus every
coded input bit and each raw suffix bit keeps its public block
assignment. The resulting labels are unranked as in Section 4.

Set
$$
\lambda_*=\min\{w-1,d_{\min}+a_*-1\},\qquad M_*=2^{\lambda_*}.
$$
Each new transform has length $2^{d'-1}$ and this length is a
multiple of $M_*$. For each role concatenate the new transforms
in block order and split into full chunks of $M_*$ entries.
All chunks align with block boundaries. Write $V_*=2^{a_*}V$
for the total entries for each role, where $V$ is its indexed
plan's count. The ring for width $w$ is $R_w$ from Section 2.
Each chunk takes $wM_*+w+1$ bits as described below, so role $j$
has exact length
$$
wV_*+(w+1)V_*/M_*+t_j.
$$
The aggregate length is twice the common transform portion plus $t$.
The equality $wV_*=bV$ accounts for all ordinary stored bits.

Set $k'=D'/2$. Define
$$
Z_*=\sum_{\rm blocks}\kappa(d',k'),\qquad
J_*=\sum_{\rm blocks}\left(
    \kappa(d'-1-\lambda_*,k')+
    \kappa(d'-1-\lambda_*,k'-1)\right),
$$
with $\kappa(s,k)=0$ for $k<0$ and the sum in $\kappa(s,k)$
stopping at $\min(k,s)$ for $k\ge0$. The exact total probes and
communication in this option are
$$
T_* = 2w Z_*+2(w+1)J_*+t,\qquad
C_* = 2\sum_{\rm blocks}(d'-1)+2(w+1)Z_*+t.
\tag{8}
$$
Test that the new maximum state is at most the indexed plan's
maximum state, $T_*<2(b+1)Z+t$, and $C_*$ is at most the indexed
plan's exact communication from Section 4. The all-zero database
makes the indexed mode bits zero, so $2(b+1)Z+t$ is a lower bound
on the indexed plan's actual worst-case probes. Consequently each
passing option strictly improves that worst case and respects the
indexed storage and communication bounds. Use the passing option
with smallest $T_*$, breaking ties by smaller state, then smaller
$a_*$. If none passes, use the indexed plan. The comparison also
preserves the exact cap $B$ and the universal bound $T\le n$.

### Shifted chunks and probes

Compute the Walsh values as in Section 2 at width $w$. For a chunk
of $M_*$ canonical residues, at least one $a$ among $0,\ldots,M_*$
is absent, since there are only $M_*$ entries and all $M_*+1$ of
these are distinct in $R_w$. Deterministically choose the smallest
such $a$. Record the canonical residue $\sigma=2^w-a\bmod(2^w+1)$
in a $w+1$-bit header. For each original entry $y$, store
$y+\sigma\bmod(2^w+1)$ at its original position in the payload
array, using exactly $w$ bits. The value $2^w$ cannot occur after
translation: its unique preimage would be the missing $a$. Each
stored payload word therefore fits. A lookup reverses the shift
to send the original entry in its $w+1$-bit canonical format.

Use the same independent uniform masks and dummy-label convention
as in Section 2 for the new blocks and their new dimensions.
The following offset schedule assigns offsets to runs having the same
shift header. Write an offset as upper prefix, lower suffix, and
last bit $e$, of lengths $d'-1-\lambda_*,\lambda_*,1$ respectively.
For $e=0,1$ in that order, enumerate prefixes of weight at most
$k'-e$ by weight and then numeric order. For each prefix $v$,
enumerate suffixes of weight at most $k'-e-|v|$ in the same order.
Since $\overline u=u+e\mathbf1$, every offset in one such run
has the same upper prefix of the transform address $q+\overline u$.
The block starts at a chunk boundary and the lower $\lambda_*$
bits identify positions within that chunk. Read the entire
header once per run, then the $w$ payload bits for each offset.
Each run is nonempty, so the number of runs is exactly $J_*$.
Two different runs can hit the same chunk; both header reads
are counted. The schedule enumerates all and only the offsets
of weight at most $k'$. Each role appends its raw suffix interval.
This proves both counts in (8). No shift information other than
the restored coefficient is communicated.

Reconstruction applies the selector from Section 2 in the same
run order, using the new ring, dimensions and cutoffs. The
selector only needs that occupied labels have even weight at
most $D'$, which holds for the chosen initial segment. The
coefficient is exactly one at the target and zero at all other
occupied labels, so the reconstructed residue is the requested
$w$-bit record. For a raw target the retained suffix replies
supply the answer. Perfect correctness holds for every database
and mask. Setup is deterministic. Each role's query is product
uniform for every index and every later operation in its complete
view is a deterministic function of its state and query. This
proves exact privacy including header addresses, header values,
and the arithmetic reversing the shift.

Computing the additional options uses polynomial work in $m$
through the same integer counts as before and the public block
multiplicities. Their parameter bit lengths are $O(m)$. Preprocessing
initializes and transforms the new blocks as in Section 4, costing
$O(\operatorname{poly}(m)+mwV_*+mn)$ including the original input
addresses. To find a missing residue in a chunk, clear a transient
array of $M_*+1$ bits. Scan the chunk and mark each canonical
value at most $M_*$ in the array. Its first unmarked bit
determines $a$. Then scan the chunk again to write the translated
words. The array and buffered chunk can be reused. Charging
$O(m)$ per transient address and per accessed bit and $O(w)$
per ring operation gives $O(mwV_*)$ total extra bit work, including
writing all headers. Since $wV_*=bV\le B$, total $P$ remains
$O(n(\log_2 n)^3)$.

In a run, the persistent chunk start is obtained by multiplying
the chunk index by $wM_*+w+1$. This multiplier has $O(w)$ bits.
Its address calculation, header reads and local operations take
$O(mw)$ work. Each payload address and decoded reply word also
takes $O(mw)$ bit work including all charged addresses. Offset
and prefix generation fit $O(m)$ per emitted word or run. The
same coefficient calculations and the reconstruction work from
Section 4 apply to the client, which can reproduce the run
order and its offsets before reading any coefficients. Including
the raw intervals and polynomial planning work, both online work
bounds are $O(\operatorname{poly}(m)+mT_*)$.

### Eventual comparison with the indexed density-search plan

Let $T_{\rm idx}(n)$ be the actual worst-case total probes of the
indexed density-search plan of Section 1, before block replacement.
That plan is coded for all sufficiently large $n$. Uniformly in
its chosen trial $0\le j\le h$ and occupied dimensions,
(2) gives $D=d/2-O(\sqrt{m\ln m})$ with
$d/2-D=\Theta(\sqrt{m\ln m})$. Thus $k/d\to1/4$ and eventually
$D+2$ is below the center of the binomial distribution on
$d-1$ bits.

For an even $D$, Pascal's identity gives
$A(d,D)=\sum_{i=0}^D\binom{d-1}{i}$. Write $G(v)$ for this last
kind of cumulative sum at argument $v$ and dimension $d-1$.
Then
$$
A(d+a_*,D+2)=\sum_{j=0}^{a_*}\binom{a_*}{j}G(D+2-j).
$$
The increments of $G$ are nondecreasing on the range from $D-2$
through $D+2$ under the preceding center bound. For $a_*=4$ the
sum pairs $G(D+s)$ with $G(D-s)$ using equal weights, so the sum
is at least $16G(D)$. For $a_*=3$ the formula is
$G(D+2)+3G(D+1)+3G(D)+G(D-1)$. The pair
$G(D+1)+G(D-1)$ is at least $2G(D)$, and each remaining summand
is at least its weight times $G(D)$. Thus the capacity test passes
for $a_*=3$ as well.

In both options $w\ge(5h+1)/2$ and
$\lambda_*=w-1$ eventually. Relative to the indexed mode overhead
$\nu\ge V/M$, the header cost obeys
$$
\frac{(w+1)V_*/M_*}{V/M}
=\frac{(w+1)2^{a_*}M}{M_*}=o(1).
$$
Here $M=2^{h-1}$ and $M_*=2^{w-1}$. So the state comparison
passes for every eligible option eventually.

If $N=d'$, $K=k'$, then each of the two prefix counts for one
block in $J_*$ is at most $\kappa(N-1-\lambda_*,K)$. To bound
this relative to $\kappa(N,K)$, compare layers at weight $i$.
For $i\ge K/2$ one has
$$
\frac{\binom{N-1-\lambda_*}{i}}{\binom N i}
\le (1-i/N)^{1+\lambda_*},
$$
including the zero numerator cases. This follows by deleting
the last $1+\lambda_*$ coordinates one at a time in the ratio.
For $i<K/2$, the total portion of the original ball is exponentially
small in $K$, since consecutive layer ratios down from $K$ are
uniformly bounded above by some constant below one. Since $K/N$
tends uniformly to $1/4$ and $\lambda_*\longrightarrow\infty$,
the ratio of the prefix count to the ball tends uniformly to
zero. Summing over blocks gives $J_*=o(Z_*)$.

The ratio of the ball count to its largest binomial layer tends
uniformly to $3/2$ when $k/d\to1/4$. Indeed each fixed downward
step has limiting layer ratio $1/3$, and all ratios are dominated
by a geometric sequence with fixed ratio below one, uniformly
on the dimensions and cutoffs here. This applies to both
$(d,k)$ and $(d+a_*,k+1)$. The exact layer ratio is
$$
\frac{\binom{d+a_*}{k+1}}{\binom d k}
=\frac{\prod_{j=1}^{a_*}(d+j)}
       {(k+1)\prod_{j=1}^{a_*-1}(d-k+j)}
=\frac{1+o(1)}{(1/4)(3/4)^{a_*-1}} .
$$
It follows that the ratios $Z_*/(2^{a_*}Z)$ tend to $8/9$ for
$a_*=3$ and $16/27$ for $a_*=4$, uniformly when the option is
eligible. By (3) there is a block of dimension $m-\log_2 b+O(1)$.
Stirling at its cutoff gives $Z\ge n^{H-o(1)}$, whereas (4)
gives $t=O(n^{1/2+o(1)})$. The raw tail, query bits and header
reads are therefore negligible in the online comparisons.
In particular the probe and communication tests both pass
eventually: the common limiting ratio for (8) compared with
$2(b+1)Z+t$ and the indexed communication is $8/9$ or $16/27$
respectively. Pointwise for all $n$ final worst-case probes
are at most $T_{\rm idx}(n)$. For all large $n$ they satisfy
$$
T(n) \le (8/9+o(1))\,T_{\rm idx}(n),
$$
and along the lengths with odd $h$ they satisfy
$T(n)\le (16/27+o(1))\,T_{\rm idx}(n)$. These lengths occur
arbitrarily far out because eventually $m=m_0+2\lfloor\log_2
m_0\rfloor$, which has increments at most three as $m_0$ runs
through the integers, while the intervals for a fixed $h$ have
length tending to infinity. The comparisons use actual worst-case
probes of the indexed plan, with its all-zero reads as the lower
bound. They also preserve the direct estimate in (7), the exact
cap $B$, and the six joint asymptotic bounds. The dimensional
replacement and missing-residue shifts are the changes to the
indexed plan's construction. The underlying selector is the
same quadratic-phase method.

## 8. Residual-bit plan at every record width

First compute the protocol specified by Sections 1 and 7, with
all parameters public, and keep it as a fallback. This section
adds one further option for a coded indexed plan with even $h$.
When the indexed plan is raw, or when $h$ is odd, simply use
the result of Section 7. The extra option yields the dimension
increase of four without requiring $16$ to divide $b$, by
processing the small remainder of each original record in a
second, independently masked PIR.

### Main blocks and residual layout

For even $h$, set $w=\lfloor b/16\rfloor$ and $\rho=b-16w=8$.
Write each original coded record as the concatenation of its
first $16w$ bits and its last $\rho$ bits. In each old block
concatenate the main parts in record order and obtain $16A(d,D)$
new $w$-bit words. The new blocks have dimensions $d+4$, cutoffs
$D+2$ and this many occupied labels. Test capacities exactly
as in Section 7. Use the shifted chunks of that section with
$a_*=4$, this $w$, and the same $\lambda_*,M_*$. The old raw
suffix and its split $t_j$ remain in place.

The residual database concatenates all $\rho$-bit residual
parts in old block and record order. Its public length and
the space vacated by moving those bits out of the main layout are
$$
n_{\rm r}=\rho\sum_{\rm old\ blocks}A(d,D),\qquad B_{\rm r}=\rho V .
$$
Define the residual component's exact per-server allowance
$$
\widetilde B_{\rm r}=B_{\rm r}-(w+1)16V/M_*-\lceil V/R_0\rceil .
\tag{9}
$$
The deductions pay for the main headers and leave a fixed
public reserve. Discard the combined option if this allowance
is below $\lceil n_{\rm r}/2\rceil$. Compute the indexed
density-search plan of Section 1 for $n_{\rm r}$ bits and cap
$\widetilde B_{\rm r}$ with the following parameters. Retain the same parent $m,h,b,M,R_0$
and $d_{\min}$; there is no separate $d_o$ search or restriction
that $\widetilde B_{\rm r}$ be a power of two. In the density grid use
$p_{{\rm r},j}=(1+j/R_0)n_{\rm r}/\widetilde B_{\rm r}$. Use this density
to compute the same capacities in dimensions $d_{\min}$ through
$m+1$, then the same greedy block multiplicities and split residual
raw tail. Keep the same plan ordering and tie rules with storage
test $S_{\rm r}\le\widetilde B_{\rm r}$ and public probe upper count
$\widehat T_{\rm r}\le n_{\rm r}$. The residual raw-only split
always passes its cap. This is an application of Sections 1
through 4 for the specified lengths and parameters. The
residual raw suffix is separate from the original raw suffix.

Put the shifted main transform arrays first in a role's state,
then the entire indexed residual state, then its original raw
suffix interval. In the queries and replies use the corresponding
order, with an empty query and any raw answer in the proper
component. The total length for role $j$ is
$$
16wV+(w+1)16V/M_*+S_{{\rm r},j}+t_j .
$$
The aggregate state is the sum of these two expressions. Let
$T_{\rm main}$ and $C_{\rm main}$ be (8) for the shifted main
blocks, retaining $t$ for the original raw suffix. The full
public probe upper count and exact communication are
$\widehat T_{\rm comb}=T_{\rm main}+\widehat T_{\rm r}$ and
$C_{\rm comb}=C_{\rm main}+C_{\rm r}$.

To compare to the result of Section 7, use its exact probe
count when that result is shifted and its explicit
$2(b+1)Z+t$ lower bound when it is indexed. Use the combined
plan only if its capacity tests pass, its state length is
at most the fallback's in each role, its exact communication
is at most the fallback's, and $\widehat T_{\rm comb}$ is
strictly below that probe comparison count. These are exact
integer tests, including the ties in the residual plan.
For any finite $n$, this guarantees that the final protocol
respects the storage and communication of Section 7 and
does not increase its actual worst-case probes.

### Decoding, privacy, and work

The client computes the public mapping from the target to
either a shifted main record, a residual position, or the
original raw suffix. Within an old record, a main bit has
the offset in the first $16w$ bits; a residual bit has
the offset among the final $\rho$ bits. The prefix number
of old records and these offsets determine the new index.
Enough independent fresh mask bits are drawn for all main
and all residual blocks. The active component uses the
true index and other components use their fixed dummy labels
throughout, with an arbitrary fixed valid residual position
as a dummy when the residual query protocol needs one.
Each role's complete received query is product uniform on
its public collection of mask words. Raw parts are constant
messages. The query law is the same for every original
target, and the whole role view follows by determinism
conditional on its fixed state and query. The corresponding
correct decoder from Section 2 or 7 or the raw replies
then retrieves the target bit. All messages remain in one
round with a stateless client.

Parameter computation, address mapping and record partitioning
use polynomial bit work in $m$ for planning and at most
$O(nm)$ for separating the input. Each role's main and residual
parts have the preprocessing from Sections 4 and 7 with
the same global address width $O(m)$ and total allocated
state at most $B$ when chosen. The work is
$O(n(\log_2 n)^3)$ including all stages. Online work is
$O(\operatorname{poly}(m)+m\widehat T_{\rm comb})$ per pair
of servers and for the client, by the same charged bounds.
### Uniform cost of the residual lane

For all large $n$ on the even-$h$ branch, the indexed plan
is coded. Let $p$ be its chosen trial density and $d_{\max}$
its largest occupied dimension. Since $w=(5/2)h+O(1)$
and $M_*=2^{w-1}$ eventually, the header term in (9) is
$o(B_{\rm r}/A_L)$. Also $R_0=\Theta(A_L)$, so
$\widetilde B_{\rm r}=B_{\rm r}(1-O(A_L^{-1}))>0$.
Write $q_{\rm r}=n_{\rm r}/\widetilde B_{\rm r}$, and
let $u_{\rm r}$ be the Gaussian survival quantile at
probability $q_{\rm r}$. By (2), uniformly over the
indexed plan's selected grid point and occupied dimensions,
$$
q_{\rm r}=\frac{B_{\rm r}}{\widetilde B_{\rm r}}\,
           \frac{\sum A(d,D)}{\sum 2^{d-1}}
         =p(1+O(A_L^{-1})),\qquad q_{\rm r}=\Theta(L^{-2}).
\tag{10}
$$
This proves that the exact allowance in (9) exceeds
$\lceil n_{\rm r}/2\rceil$ eventually.
The bounded multiplicities in Section 5 imply
$2^{d_{\max}-1}\le V=O(2^{d_{\max}})$, so
$\log_2 \widetilde B_{\rm r}=d_{\max}+O(1)$. In particular
$B_{\rm r}=\Theta(B/b)$ by (3). These estimates are for
the actual indexed plan, whose density index can vary with $n$.

Use the same relative tail argument of (1)–(2) at
$p_{{\rm r},j}$ in the range of dimensions already used
for the parent. It gives positive capacities with
uniform relative error $O(A_L^{-1})$ in that range.
For large $n$, the capacity at $m+1$ exceeds
$\lfloor n_{\rm r}/b\rfloor$ and that at $d_{\min}$
is smaller. In fact $n_{\rm r}/b$ is of order
$q_{\rm r}\widetilde B_{\rm r}/b$, and $\widetilde B_{\rm r}/b=\Theta(B/b^2)$.
As before, every fixed trial $j$ has only bounded
multiplicities per dimension and leaves a raw suffix
$O(bL^{-2}2^{m/2}+b)$. The volume of payload bits
in that trial is at most
$n_{\rm r}/[p_{{\rm r},j}(1-c/A_L)]$ for an absolute $c$.
The mode-bit cost relative to its coded payload is at
most $1/(bM)$ plus one bit. Its raw tail and the rounding
bit are $o(\widetilde B_{\rm r}/A_L)$. Hence the same grid argument
proves that a fixed sufficiently large $J$ passes the
residual state test eventually. The planner does
not use this unknown $J$ directly.

Define
$$
F_{\rm r}(x)=xH_2\!\left(\frac14-\frac{u_{\rm r}}{4\sqrt x}\right)
            -\tfrac12\log_2 x.
$$
For the fixed trial $J$, the same use of the Gaussian
logarithmic derivative as in (5) gives a uniform
$O(1)$ difference between $\log_2\kappa(d,D/2)$
and $F_{\rm r}(d)$ at each residual block in that trial.
Its maximal dimension is
$d_{{\rm r},\max}=\log_2\widetilde B_{\rm r}-\log_2 b+O(1)
=d_{\max}-\log_2 b+O(1)$.
The derivative of $F_{\rm r}$ in this range is
$H+O(\sqrt{\ln L/L})$. The geometric sum over smaller
dimensions and the residual suffix estimate show that
the trial's coded probe upper count including the suffix is
$$
O\bigl(b\,2^{F_{\rm r}(d_{\max})} b^{-H}\bigr).
\tag{11}
$$
Here the raw suffix is smaller asymptotically, since
$2^{F_{\rm r}(d_{\max})}=n^{H-o(1)}$. The count in
(11) is $o(n_{\rm r})$ because $n_{\rm r}$ is
$\Theta(n/b)$ by (4). Thus this trial passes both
tests and proves (11) for the selected public residual
probe upper count as well.

Let $D_{\max}$ denote the cutoff at an indexed block
of dimension $d_{\max}$. By (2) and (10), the normalized
Gaussian tail there and $q_{\rm r}$ differ relatively
by $O(A_L^{-1})$. The same derivative bound used in
(5) bounds their standardized cutoff difference by
$O(1/\sqrt L)$. Thus
$\log_2\kappa(d_{\max},D_{\max}/2)=F_{\rm r}(d_{\max})+O(1)$.
It follows from (11) and $Z\ge\kappa(d_{\max},D_{\max}/2)$
that
$$
\widehat T_{\rm r}=O(b^{-H})\,bZ=o(bZ).
$$
Communication of the residual component is at most its
probe upper count plus a polynomial in $m$ and is also
$o(bZ)$. This calculation is uniform in the chosen
parent trial; it does not require a constant parent grid index.

### Eventual acceptance and ratio

The shifted main part's payload length is
$16wV=bV-\rho V$. The combined state in role $j$ is at most
$bV+t_j-\lceil V/R_0\rceil$ by (9). The fallback under
Section 7 has at least $bV+t_j$ bits in that role, regardless
of whether it uses its shifted option. Thus the combined
choice saves at least $\lceil V/R_0\rceil$ persistent bits
in each role whenever selected.

The main blocks pass the capacity test by Section 7. Their
width satisfies $w/b=(1+o(1))/16$. The ball ratio and
header-run estimates from that section therefore give
$$
\widehat T_{\rm comb}
  =(16/27+o(1))\bigl(2(b+1)Z+t\bigr),
\qquad
C_{\rm comb}
  =(16/27+o(1))\,C_{\rm idx}.
$$
In the latter relation $C_{\rm idx}$ is the indexed
communication, and the $o(bZ)$ residual contributions and
raw tail estimates have been included. For all sufficiently
large even $h$, Section 7 uses the $a_*=3$ replacement.
Its exact probes and communication have ratio
$8/9+o(1)$ to $2(b+1)Z+t$ and $C_{\rm idx}$, respectively,
so both tests favor the combined option for large even $h$.
In that range the final actual worst-case probes are at
most $(2/3+o(1))$ times those of the Section 7 fallback.
For odd $h$ the Section 7 option already gives ratio
at most $16/27+o(1)$ to the indexed plan. Thus across
all sufficiently large sizes we have
$$
T(n)\le (16/27+o(1))\,T_{\rm idx}(n).
$$
These estimates respect the same exact per-role and
aggregate cap, and preserve all direct and declared
joint resource bounds. All component queries and replies use the same single round.


## 9. Asymmetric offsets on each main even ball

First compute the public plan of Sections 1, 7, and 8 with the
probe and communication counts specified there. Keep its selection,
preprocessing, and queries. Only the main
block replies and their decoding are changed. The raw suffix and
any residual component from Section 8 retain their prescribed
algorithms and sizes.

### Two interpolation polynomials in the same ring

In a main even block let $w$ be its width, $D=2k$ its even cutoff
and $d$ its dimension. Here $(d,D,w)$ denote the final chosen
main parameters, after any expansion. Work in $R_w$.
Instead of using the same kernel on both roles, define
$$
E(v)=\sum_{j=0}^k e_j\binom vj,\qquad
O(v)=\sum_{j=0}^k o_j\binom vj .
$$
For $0\le \ell\le k$, interpolate the conditions
$$
E(4\ell)=\mathbf1_{\ell=0},\qquad
O(4\ell+2)=(-1)^k\mathbf1_{\ell=k}.
\tag{12}
$$
The last condition for $O$ is a normalization at a weight
outside the range of actual differences used on its parity class.
The first $k$ $O$ evaluations are zero. Both systems are
solved by applying the forward differences in the interpolation
index $\ell$ and back substituting, as in Section 2. Shifting the
argument by two preserves the diagonal entry $4^j$ in column $j$.
The $k$-th forward difference of each prescribed right side
is $(-1)^k$. Hence
$$
e_k=o_k=(-1)^k\,4^{-k}
\quad\text{in }R_w .
$$
This equality is exact also in a composite odd ring.
Put
$$
p_0(v)=\frac{E(v)+O(v)}2,\qquad
p_1(v)=\frac{E(v)-O(v)}2 .
$$
These have binomial degrees at most $k$ and $k-1$ respectively.
When $k=0$, $E=O=1$ and $p_1=0$. The same character expansion
from Section 2 converts each $p_j(|z|)$ into a linear combination
of $\chi_u(z)=(-1)^{u\cdot z}$ for $|u|\le k_j$, where
$k_0=k$ and $k_1=k-1$. The convention for a negative cutoff is
an empty list.

Role $j$ now replies with its canonical coefficients at only
the offsets of weight at most $k_j$. An indexed block uses its
same lookup and offset order on the shorter list. A shifted
block uses the same prefix and suffix runs as in Section 7,
but enumerates only the offsets meeting the new role cutoff.
Empty runs are omitted. At an active block the client sums the
two role-specific offset expansions, weighting each coefficient
by the matching expansion coefficient of $p_j$, by
$\chi_{r+\overline u}(i)$, and in role 1 by $(-1)^{Q(i)}$.
Here $i$ is that block's target data label and $r$ its role 0 mask.
The role 1 transform is addressed at $r+\overline i+\overline u$
as in Section 2. There is no extra factor of $1/2$ in this sum
because $p_0,p_1$ already include it.

Expanding the transforms shows that the coefficient of a
populated input label $x$ at difference $z=x+i$ is
$$
(-1)^{r\cdot z}\bigl(p_0(|z|)
                  +(-1)^{Q(z)}p_1(|z|)\bigr).
$$
If $|z|\equiv0\pmod4$, the expression in parentheses equals
$E(|z|)$, and these weights are in $0,4,\ldots,4k$.
If $|z|\equiv2\pmod4$, it equals $O(|z|)$, and these weights
are in $2,6,\ldots,4k-2$, since both labels have even weight
at most $D=2k$. Thus the coefficient is one when $z=0$ and
zero otherwise. This proves perfect reconstruction of the
chosen record. Routing of residual and raw targets uses the
unchanged corresponding replies.

### Complete privacy and charged costs

The query masks and preprocessed states are exactly those of
the earlier public plan. Each role therefore has the same
product-uniform received query law for all indices. Its new
answer order, access pattern and all other view entries remain
deterministic given that state and query. The changes in
reply lengths are fixed from the public block parameters.
This gives perfect complete one-server privacy and the
same stateless single-round protocol interface.

For an indexed block, deleting the highest requested weight
in role 1 deletes independent charged lookups. The addresses
and returned values at all retained lookups are unchanged.
For a shifted block, it deletes payload reads and possibly
entire header runs, with the same addresses and data in
every retained read. Every other component has exactly its
previous probes and communication. Thus for each actual
database and mask, both total counts are at most their counts
in the preceding plan at the same index and mask. Storage
and its exact per-role and aggregate lengths are identical.
Preprocessing is identical as well. The new coefficient
calculation is a pair of the same polynomial-size triangular
solves, and the online estimates from Sections 4, 7, and 8
continue to hold by the respective shorter lists and unchanged
address widths.

For the eventual comparison, the preceding protocol uses
dimension increase four in its main layout for all large
$n$, by Sections 7 and 8. Its main shifted coded payload
count is exactly $2w\sum_{\rm main}\kappa(d,k)$. The main
header reads, any residual cost, the original raw tail,
and the query bits are smaller order than this count.
For residual probes this uses the uniform bound in
Section 8 and the asymptotic proportionality of the main
shifted coded scale to the indexed scale. All costs are
uniform over the chosen parent trial. In the new main
response the total payload probes are
$$
w\sum_{\rm main}\bigl(\kappa(d,k)+\kappa(d,k-1)\bigr).
$$
The ratio $\kappa(d,k-1)/\kappa(d,k)$ tends to $1/3$
uniformly in main blocks. Indeed the cutoff ratios tend
uniformly to $1/4$, both balls have limiting top-layer
factor $3/2$, and the exact adjacent layer ratio is
$k/(d-k+1)$. The new main header reads cannot exceed the
preceding header reads, and the canonical reply word width
is the same for all main offsets within the earlier and
new plans. The preceding actual worst-case probes are
at least its exact main payload probe count on every
database and mask. Consequently the new protocol uses
at most $2/3+o(1)$ times the preceding actual worst-case
probe count, and at most the same ratio of communication,
at the identical state lengths. This is an eventual result
for all sufficiently large sizes. Pointwise nonincrease
holds from the exact subset-of-reads argument. The direct
bound (7) and the six joint structured envelopes continue
to hold. The new step is normalizing on the unused final
point of the phase-one progression to cancel the top
binomial term in the selector for one role.


## 10. Exact declared envelopes

Let
$$
a=\frac{7520430552529828574906441356056916836440843379523818538573180567}
        {9269854968101831272075969142328821118659846194446517878133936074}.
$$
Put $a=A/B$ for the numerator and denominator displayed above.
The entropy identity is $H=2-3\ln 3/(4\ln 2)$.
We use denominator $Q=10^{140}$ for two exact logarithm bounds.
For $d\in\{2,3\}$ let
$$
J_d=\sum_{j=0}^{255}
    \left\lfloor\frac{2Q}{(2j+1)d^{\,2j+1}}\right\rfloor .
$$
The series comes from integrating $2\sum_{j\ge0}t^{2j}$ from zero
to $1/d$. It sums to $\ln((d+1)/(d-1))$ before integer rounding
and truncation. This gives $J_2/Q<\ln 3$. For $d=3$, the discarded
tail is at most $2/(513(1-3^{-2})3^{513})<1/Q$. The last inequality
follows even from $3^{513}>10^{153}$, using $3^{10}>10^3$.
The 256 floor operations cost less than another $256/Q$.
Consequently $\ln 2<(J_3+257)/Q$.

The integer sums and the cross-product difference evaluate to
the following exact values.

~~~~text
J_3 = 69314718055994530941723212145817656807550013436025525412068000949339362196969471560586332699641868754200148102057068573368552023575813055628
J_2 = 109861228866810969139524523692252570464749055782274945173469433363749429321860896687361575481373208878797002906595786574236800422593051981994
3 B J_2 − 4 (2 B − A) (J_3 + 257) =
66652945558790442014129320744308192088587368260239559147270904043841817137928
~~~~

Here is a reproducible integer recurrence for the sums and cross
product. At the start of term $j$, the variable `power` equals
$d^{2j+1}$, so each update adds precisely the stated floor.

~~~~python
A = 7520430552529828574906441356056916836440843379523818538573180567
B = 9269854968101831272075969142328821118659846194446517878133936074
Q = 10**140

def rounded_log(d):
    total, power = 0, d
    for j in range(256):
        total += (2*Q) // ((2*j+1)*power)
        power *= d*d
    return total

J_2, J_3 = rounded_log(2), rounded_log(3)
print(J_3)
print(J_2)
print(3*B*J_2 - 4*(2*B-A)*(J_3+257))
~~~~

The displayed difference is positive and $2B-A>0$. Therefore
$3B\ln3>4(2B-A)\ln2$, proving $H<a$ by the entropy identity.
This calculation uses integer constants and bounds on the
discarded series terms.

For this fixed $a>H$, $n^{a-H}/(\log_2 n)^j$ tends to infinity for every fixed real $j$. Indeed its base-two logarithm is $(a-H)\log_2 n-j\log_2\log_2 n$, which tends to infinity. Consequently Sections 4, 5, and 7 through 9 imply the following structured envelopes with the same exact rational growth index as the earlier cone submissions.

| Resource | Declared Big-O envelope | Growth index |
| --- | --- | --- |
| $T$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $S$ | $n(\log_2 n)^2$ | $1$ |
| $C$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $P$ | $n(\log_2 n)^3$ | $1$ |
| $U$ | $n^a(\log_2 n)^{-127}$ | $a$ |
| $L$ | $n^a(\log_2 n)^{-127}$ | $a$ |

The negative logarithmic powers in the rational envelopes follow solely from the strict exponent margin. Sections 4, 5, and 7 through 9 give the direct estimates at $H$. The displayed envelopes satisfy all joint budgets because $a<9/10$ by the given ratio, and the stated storage and setup powers satisfy the remaining caps. The probe bound grows with $n$ and we claim no constant-probe milestone.
