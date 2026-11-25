# Radix-packed quadratic-phase PIR with wider fallback records

A record is represented by several digits in a small odd-prime field.
The Walsh transforms and shell decoder act on the digits coordinatewise.
Table cells store the digits as a single fixed-width radix integer, so
the number of persistent bits and bit probes depends on the radix
capacity of the whole cell. A public planner compares these choices
and the four legacy scalar packings under the same bit budget.

The planner also tests weighted label prefixes. Giving the two
coordinate blocks different label weights changes which difference
profiles must be annihilated. The planner measures the probe counts
under the same exact persistent-state cap and retains all previous
proposals.

The planner can also run a funded proposal on a public prefix and
read a short public suffix on every request. The prefix receives
the usual randomized query for a real or dummy prefix index. Each
server returns its publicly assigned suffix bits in a fixed order.
At $n=111$ this composition uses 23 probes with maximum server
state 11265 bits. The minimum over the weighted predecessor's
proposals is 24 probes, with 12288 bits in a minimizing proposal.

For large inputs, the planner also explores ternary formats with
cell widths of order $\sqrt{\log n/\log\log n}$. At the same
funded state cap, the wider even-ball proposal has fewer probes
than the best full-size even-ball fallback using the preceding
formats by a factor at most
$$
2^{-\left(\frac{\ln 3}{8}+o(1)\right)
          \frac{\sqrt L}{(\ln L)^{3/2}}},\qquad L=\log_2 n.
$$
Within the same even-ball template and budget, these wider
formats also attain the best probe count up to a constant
factor over record widths at most $\lceil\log_2 n\rceil$.

On a full-cube proposal, the planner can also pack the cells
of a small frequency subcube together and read the packed group
once. For $n=192$, two adjacent cells from each role now cost
42 total probes, and the maximum server state is 10752 bits.
The preceding weighted selector with suffix reads uses at least
44 probes at that size. The grouped proposal also costs fewer bits
to store than a preceding proposal attaining 44 probes.

Preprocessing uses a sequential digit layout for the Walsh
passes. Each pass reads and writes a constant number of streams
and uses one field butterfly per pair of cells. The packed
online table is written after the transform. This gives total
preprocessing $O(n\log^3 n)$ bit operations under the funded
state cap.

For example, at $n=192$ a weighted prefix has probe count 44,
compared with the predecessor's minimum of 52. The weighted
proposal uses 11264 persistent bits per server, and the minimizing
unweighted proposal uses 4096. Both fit in the budget of 16384
bits per server. At $n=168$ and $n=216$, weighted proposals use 40
and 48 probes, compared with earlier minima of 44 and 52.

The predecessor's radix-packed proposals also include these
earlier comparisons with the fixed scalar formats.

At $n=512$, a two-digit ternary table uses 88 probes and 4096
persistent bits per server. The legacy scalar planner uses 96
probes and the same state in a minimizing proposal. At $n=4096$, a four-digit
ternary table uses 238 probes with 458752 bits per server, compared
with 288 probes and 524288 bits for the legacy scalar planner's
minimizing proposal. The larger search also finds proposals with 78 and 228
probes, respectively, within the common funded state cap.

Put $L=\log_2 n$ and $H=H_2(1/4)$. Let $T_{\rm old,ev}(n)$
be the minimum exact even-ball fallback count over the four
legacy scalar formats. For the same funded state cap, the growing
ternary radix format gives
$$
\log_2\!\left(\frac{T(n)}{T_{\rm old,ev}(n)}\right)
\le -\left(\frac{\log_2 3\,\ln(16/15)}8+o(1)\right)
       \sqrt{\frac{L}{\ln L}}.
$$
The estimate $\log_2 T(n)\le HL-(\tfrac12\log_2 3+o(1))
\sqrt{L\ln L}$ and its declared growth index still apply.

The quadratic-phase mask identity and the idea of viewing blocks
of bits as prime-field records follow Henzinger and Ragavan,
[*Doubly-Efficient Private Information Retrieval from Modular Forms*,
Sections 6 and 9](https://arxiv.org/abs/2611.11859).
The radix-packed predecessor supplies the formats, exact
difference profiles and projected shell decoders. The weighted
prefix expands the label-domain search and keeps the radix
payload density and scalar characteristic available independently.

## 1. Public table budget and label sets

For $d=1,2,\ldots$, put
$b_d=\lfloor d/2\rfloor-\lfloor\sqrt d\rfloor$. Let $d_0$ be the
least $d$ with at least $n$ even subsets of $[d]$ of size at most
$b_d$. A negative cutoff contributes zero. With
$L_0=\lceil\log_2 n\rceil$, put
$m=\max(d_0,L_0+2\lfloor\log_2 L_0\rfloor)$. The public budget is
$2^m$ persistent bits per server.

For large $d$, the even weights in
$[d/2-2\sqrt d,d/2-3\sqrt d/2]$ are eligible for $b_d$. There are
$\Omega(\sqrt d)$ such weights. Stirling bounds and the Taylor
expansion of binary entropy at one half give
$\binom dw=\Omega(2^d/\sqrt d)$ uniformly there. Thus the
eligible capacity is $\Omega(2^d)$. This proves
$d_0=L+O(1)$, since its capacity is also at most $2^{d_0-1}$.
The definition by least feasible $d$ terminates for every $n\ge2$.
Consequently $m=L+2\log_2 L+O(1)$ for sufficiently large $n$,
and $2^m=O(n(\log_2 n)^2)$.

A format $(p_{\rm f},k,w,b)$ has $k$ entries in
$\mathbb F_{p_{\rm f}}$, $w$ stored bits per table cell, and
$b$ bits of input payload per record. The legacy formats, in
their original order, are
$$
(3,1,2,1),\ (11,1,4,3),\ (131,1,8,7),\ (32771,1,16,15).
$$
All four characteristics are prime. Trial division through 181
also certifies primality of the largest. Next, for each
$p_{\rm f}\in\{3,5,7,11,13,17,19,23,29,31\}$ in increasing order,
try $k=1,2,\ldots$ in increasing order while
$p_{\rm f}^k<2^{W_*}$, where $W_*=\max(16,\lfloor\log_2 L_0\rfloor)$.
Set $w$ equal to the bit length of $p_{\rm f}^k$ and $b=w-1$.
After these formats, put
$$
t=\lfloor\log_2 L_0\rfloor,\qquad
V_* = 2^{\lfloor(t-\lfloor\log_2\max(1,t)\rfloor)/2\rfloor}.
$$
For every power of two $V$ with $W_*<V\le V_*$ in
increasing order, add the ternary format with the largest $k$
such that $3^k<2^V$, $w=\operatorname{bitlength}(3^k)$, and
$b=w-1$. If this range is empty, there is no extra format.
All comparisons, cutoffs and widths can be computed with
integer powers and bit lengths. In each format $2^b<p_{\rm f}^k<2^w$.

For a selected format put $N=\lceil n/b\rceil$ and group the
database into $N$ consecutive records of $b$ bits, padding the
last with high zero bits. Interpret each record as a little-endian
integer $z\in[0,2^b)$ and write it in base $p_{\rm f}$ with
exactly $k$ digits. The resulting vector is an element of
$\mathbb F_{p_{\rm f}}^k$. A vector with canonical digits
$z_0,\ldots,z_{k-1}$ is stored as the $w$-bit representation
of $\sum_{j=0}^{k-1}p_{\rm f}^j z_j$. Arithmetic on vectors is
coordinatewise in the field. All shell and phase coefficients
are scalars in that field.

For every $1\le d\le m$, consider the even-weight subspace
$E\subseteq\mathbb F_2^d$ and the full cube. Write $G$ for
the proposed label space and $\ell$ for its dimension.
The two conditions for considering that space are
$2^\ell\ge N$ and $w2^\ell\le2^m$, with $\ell=d-1$ for $E$
and $\ell=d$ for the full cube.

For an unweighted proposal order the supported masks by
increasing Hamming weight and then increasing integer mask
$\sum_{j=1}^d x_j2^{j-1}$. For a weighted proposal use a split
$A\sqcup B=[d]$ with $A$ the $a$ highest positions and
$1\le a<d$. Choose
$$
(u,v)\in\{(1,2),(2,1),(1,3),(3,1),(2,3),(3,2)\}
$$
in the listed order and order first by the integer score
$C(x)=u|x_A|+v|x_B|$, then by increasing integer mask.
Use the first $N$ masks. Write $\Lambda$ for this prefix and
$x(s)$ for its $s$-th mask, with $s$ one-based. In either
order let $D$ be the least score layer with sufficient
cumulative capacity and let $M$ be its last included mask.
Membership in $\Lambda$ is equivalent to membership in $G$
and either a score below $D$ or score $D$ with mask at most $M$.

To count and unrank, tabulate completions for every suffix
of positions, remaining score and parity. Initialize the
empty suffix with one completion of score zero and parity
zero. For each additional position, add the counts for
choosing zero and choosing one, reducing the remaining
score for the one choice by the position's weight and
flipping its required parity. Keep both parities in full
space and the required even parity in the even space.
This gives each score-layer size. Once the score has been
selected by cumulative counts, unrank from the highest
position down. Choose zero if the requested rank is below
the number of compatible zero-bit completions. Otherwise
subtract that number and choose one. Track the remaining
score and parity as the prefix is assigned. This gives
both $M$ and the target label with the same tie order for
all score layers.

## 2. Exact differences and phase choices

For each label space and split $0\le a\le d$, let $A$ consist of
the $a$ highest positions and let $B$ consist of the others.
Empty blocks are allowed. Define
$$
W=\{(|(x+y)_A|,|(x+y)_B|):x,y\in\Lambda\}.
$$
Compute $W$ without enumerating the labels. Process the bit
positions from highest to lowest. A Boolean reachability
state stores four counters, two parity bits and two
comparison signs. The counters are the scores of the
two prefixes and their difference weights within $A$
and $B$. The parity bits remember the unweighted prefix
weights modulo two. The signs compare the two prefixes
against the corresponding prefix of $M$. The initial
counters, parity bits and signs are zero. For each state
try each pair of next bits. Add the position weight to
each score whose bit is one, and update that parity bit.
Increment the appropriate difference counter by the
exclusive-or. Update a comparison sign from the new bits
only if it was zero. At the end keep states with both
scores at most $D$, with permissible unweighted parity
for each mask, and with nonpositive comparison for each
mask whose score equals $D$. The output is the set of
difference-counter pairs of all retained states.
The transitions describe exactly the possible pairs of
prefixes. The terminal conditions are precisely membership
of both masks in $\Lambda$, so the output equals $W$.

Write
$$
Q_C(x)=\sum_{j\le k,\ j,k\in C}x_jx_k\quad(C=A,B).
$$
For each triple $(\lambda,\mu,\nu)\in\{0,1\}^3$ consider
the binary quadratic form
$$
Q(x)=\lambda Q_A(x)+\mu Q_B(x)
       +\nu\left(\sum_{j\in A}x_j\right)
             \left(\sum_{k\in B}x_k\right).
$$
Its value on a difference of profile $(p,q)$ is
$$
\theta(p,q)=\lambda p(p+1)/2+\mu q(q+1)/2+\nu pq\pmod2 .
$$
Its polarization satisfies
$Q(x+i)+Q(x)+Q(i)=\beta(i)\cdot x$ for a vector
$\beta(i)\in\mathbb F_2^d$. In particular, the $j$-th
coordinate of $\beta(i)$ is the sum of the coefficients of the
mixed monomials $x_jx_k$ multiplied by $i_k$. This formula
computes the vector uniformly including when a block is empty.

## 3. Projected shell lists and decoder selection

In full space put $R=\mathbb F_2^d$ and $\pi(u)=u$.
For even labels put $R=\{y:y_d=0\}$ and
$\pi(u)=u+u_d\mathbf1$, where $\mathbf1$ is the all-ones
vector. In the latter case $\pi(u)\cdot x=u\cdot x$ for
$x\in E$. Both $G$ and $R$ can be represented by their first
$\ell$ bits, and in these representations the pairing of $R$
with $G$ is the ordinary binary dot product.

An ambient shell $(j,k)$ specifies offsets that choose $j$
positions from $A$ and $k$ from $B$. In full space keep all
shells, with $M_{jk}=\binom aj\binom{d-a}k$ offsets each.
For even labels, the two ambient offsets $u$ and
$u+\mathbf1$ give the same projected offset. Retain the
lexicographically smaller shell from each pair
$(j,k),(a-j,d-a-k)$ when the pair differs. Every offset in
that retained shell is enumerated. For a shell that equals
its complement, enumerate just its offsets with last bit zero.
That shell has $M_{jk}=\binom aj\binom{d-a}k/2$ retained offsets.
In every other retained shell the count is the full binomial
product. These lists contain one representative of each
projected offset. In particular, different retained shells
have disjoint projected offsets.

Let $K_j^{(a)}(p)=\sum_b(-1)^b\binom pb\binom{a-p}{j-b}$,
with binomial coefficients outside their range equal to zero.
For $(p,q)\in W$, the sum of characters over the offsets of
shell $(j,k)$ is
$K_j^{(a)}(p)K_k^{(d-a)}(q)$, multiplied by $1/2$ in the
self-complementary even-label case. Write $C_{jk}(p,q)$ for
this field value. The binomial identity follows by counting
intersections in each block. In the halved shell the two
offsets of every complementary pair give equal signs on $E$,
which proves the factor. All field arithmetic for the proposal is in
$\mathbb F_{p_{\rm f}}$.

For a separate decoder form the two columns
$C_{jk}(p,q)$ and $(-1)^{\theta(p,q)}C_{jk}(p,q)$ for
each retained shell, indexed by roles 0 and 1. Solve for
coefficients $c_{t,jk}$ that express the target column
$\mathbf1_{(p,q)=(0,0)}$. For a shared decoder keep only
rows where $\theta=0$ and use one unphased column per shell.
If $b_{jk}$ are its solution coefficients, assign
$c_{0,jk}=c_{1,jk}=b_{jk}/2$. The shared decoder solves the
full separate equation because the two roles cancel
on rows where $\theta=1$. In either case the columns span
the required target. Indeed the unphased role has a shell
expansion of $\delta_0$ from summing all characters of $R$,
with coefficient $1/2^\ell$, and restricting that expansion
to the rows under consideration.

Compute either decoder by traversing columns in increasing
order of $M_{jk}$, breaking ties by role and then by $(j,k)$.
Keep a column if its reduction against earlier kept columns
is nonzero. Normalize its first remaining nonzero entry to
one and keep its expansion in original columns. Use the
same insertion order to reduce the target and obtain its
representation. Discard each coefficient that vanishes.
The exact probe count of the proposal is
$$
w\sum_{t=0}^1\sum_{(j,k):c_{t,jk}\ne0}M_{jk}.
\tag{1}
$$

The planner first visits all unweighted proposals in the
predecessor's order. It visits the formats of Section 1,
and for each format first considers its even-ball fallbacks
in increasing dimension, then its exact-profile proposals.
The exact proposals are ordered by dimension, label space
(even before full), split, phase triple in lexicographic
order, and decoder (separate before shared).

It next visits weighted exact-profile proposals in the
same format, dimension and label-space order. Within
each funded label space it uses increasing nonempty split
$a$, the displayed order of weight pairs $(u,v)$, and
the same phase and decoder order. Each weighted proposal
uses its own label prefix and resulting exact $W$. Each such enumeration supplies an
ungrouped proposal with an exact probe count and table size. The solution search only uses
the specified ordered elimination for each proposal.

## 4. Protocol and complete view privacy

Put $B(x(j))$ equal to record $j$ for $1\le j\le N$ and
put $B(x)=0$ on unused elements of $G$. Role $t$ stores the array
$$
F_t(y)=\sum_{x\in G} B(x)(-1)^{tQ(x)+y\cdot x}\qquad(y\in R).
$$
The array uses the $w$-bit radix representation of Section 1
for every vector cell, with one array on each server.
Preprocessing uses the selected proposal only. All planner inputs, including $n$, are public.
The servers discard scratch arrays and the unencoded database
after preprocessing.

For target bit $s$, let $j=1+\lfloor(s-1)/b\rfloor$ and
$i=x(j)$. The client draws exactly $\ell$ independent fair bits
to obtain uniform $r\in R$. It sends
$q_0=r$ and $q_1=r+\pi(\beta(i))$, using $\ell$ bits
per query. The client keeps $r$ and $i$ for reconstruction.

For role $t$, enumerate the representatives of all nonzero
coefficient shells, in increasing shell-pair order and then
in increasing support-mask order within the blocks. For each
representative $u$ read all $w$ bits of $F_t(q_t+\pi(u))$ and
append them to that role's single reply. The reply length
and the list order can be computed from the public planner.
No offsets or shell identifiers are transmitted.

Unpack each cell into its field vector. Multiply the vector for
$u$ in shell $(j,k)$ by
$c_{t,jk}(-1)^{tQ(i)+(r+\pi(u))\cdot i}$ in the
reconstruction sum. On expanding the transforms, the
multiplier of a supported $B(x)$ is
$$
(-1)^{r\cdot (x+i)}
  \sum_{t=0}^1(-1)^{tQ(x+i)}
      \sum_{j,k}c_{t,jk}C_{jk}(|(x+i)_A|,|(x+i)_B|).
$$
The polarization and the equality of $\pi$-projected
and ambient pairings give the phase in this expression.
The exact difference computation covers $x+i$, so the
separate equation makes its inner sum equal to one only
at $x=i$. At $x=i$ the remaining mask factor is one.
The result is the field vector representing record $j$. Convert
its digits back to the radix integer and return its bit at position
$(s-1)\bmod b$, counting from the least significant bit at zero. This proves perfect correctness
for every mask and database.

All persistent data is deterministic in the database. Each
local query is uniform on the same $R$ for every target
since addition of a fixed element permutes $R$. The reply,
the local address sequence, the bits read, and the local
work are deterministic in that query and the fixed local
state. The induced distribution of the whole local view is
therefore identical across targets. The parties use one
round and the client keeps no inter-query state.

## 5. Fallback and uniform bit accounting

For each funded even label space of a format, use the
unweighted order and let $D$ be its least feasible even cutoff.
Include the fallback proposal if $D<d/2$. For the single-bit format consider the
fallback only at $d_0\le d\le m$. Every such dimension
satisfies the cutoff condition, since the qualifying labels
at $d_0$ fit by zero extension and $D\le b_{d_0}<d/2$.
For an included fallback put $k=D/2$ and use the one-block
form $Q(x)=\sum_{j\le l}x_jx_l$. Every difference is
even with weight at most $2D=4k$. Its phase is positive
exactly when its weight is a multiple of four.

Choose $a_0,\ldots,a_k$ in $\mathbb F_{p_{\rm f}}$ such that
$h(4v)=\mathbf1_{v=0}$ for $0\le v\le k$, where
$h(w)=\sum_{j=0}^k a_j\binom wj$. The matrix becomes
upper triangular with nonzero diagonal $4^j$ by
replacing its $j$-th row by the $j$-th forward difference
at zero. The integer identity holds because column $l$
is a polynomial in $v$ of degree $l$ and leading
coefficient $4^l/l!$. Taking $j$ differences gives zero
for $j>l$ or the integer $4^l$ for $j=l$. All differences
are integer combinations, so they can be reduced in the
selected prime field without dividing by a factorial.

For $s\le k$ the coefficient of a size-$s$ offset in
$h(w)$ is
$$
A_s=(-1)^s\sum_{j=s}^k a_j2^{-j}\binom{d-s}{j-s}.
\tag{2}
$$
Indeed $\binom wj$ is the sum of products of $j$ distinct
coordinate bits on a weight-$w$ vector. Substitute
$x_l=(1-(-1)^{x_l})/2$ in those products and count the
supersets of a given set of $s$ signs. Use $A_s/2$ on both
roles. The two phases cancel outside the cone and recover
$h(w)$ on it. Projecting the offsets of size at most $k$
identifies none of them with one another, because their
complements have size greater than $k$. The exact
fallback count at this $d$ is thus
$2w\sum_{s:A_s\ne0}\binom ds$. The ordinary single-bit
fallbacks from $d_0$ through $m$ are the earlier even-ball
planner's proposals, since their counts depend only on $D$,
independently of the order inside a weight layer.

All binomial counts and ranks in the planner have $O(m)$
bits. The weighted scores are $O(m)$ because the weights
are at most three. The field operations have constant bit complexity
because the set of characteristics is fixed. For each dimension
and split the reachability calculation has $O(m^4)$ states per position and a
constant number of transitions per state. The shell
matrix has $O(m^2)$ rows and columns. Gaussian
elimination with coefficient tracking uses $O(m^6)$
field operations per matrix, each with $O(m)$ bit
address and counter work. The label-space, weight-pair, phase, and decoder choices add
only constant factors per dimension and split. The integer products, Pascal calculations,
unranking, and sorting can use ordinary integer bit
arithmetic. For any fixed format these bounds give $O(m^{10})$ bit
operations, including binary scratch addressing. The number
of formats, including the appended powers of two, is
$O(1+\log L_0)=O(m)$, so the full planner
uses $O(m^{11})$ bit operations. It can be recomputed in setup
and on every query by each party. Planner scratch is
transient and depends only on public inputs.

For each role initialize the array on the first $\ell$
coordinates, with zero padding, and apply the phase sign
to each input record. In the workspace represent the $k$
digits of a vector in fixed-width field-digit slots. The
format primes are fixed, and the slot width times $k$ is
$O(w)$ bits. The initial packed record is unpacked once.
Deterministic unranking, computing the phase and writing
the two initialized arrays, including address generation,
cost at most $O(nm^3+w2^\ell m)$ bit operations. For example,
the public score cutoff, bit-by-bit label unranking and
parity handling use a polynomial table of $O(m)$-bit
counts. Each unranking step uses at most $O(m)$ bit work
on such counts and addresses. There are $O(m)$ positions,
and computing the phase by its quadratic formula and
writing the vector take at most $O(m^3)$ bit work per
record. Initializing all workspace slots and transferring
them in address order to a sequential stream costs
$O(w2^\ell m)$, charging $O(m)$ per indexed workspace bit.

Perform the $\ell$ Walsh passes on sequential workspace
streams. In pass $j$ for $0\le j<\ell$, each consecutive
block of $2^{j+1}$ vectors consists of two halves of length
$2^j$. Copy the first half to a temporary stream, then
rewind this temporary stream to its first vector. Scan it
and the second half of the input block in parallel. On a
pair $(A,B)$, append $A+B$ to the output stream and $A-B$
to a second temporary stream, in vector order. At the end
of the block rewind the second temporary stream and append
its contents to the output stream. Reset both temporary
streams for the next block. This writes the usual
butterfly output in its original address order. Expansion
across the passes gives the stated Walsh pairing.

These operations use sequential bit reads and writes on a
fixed number of work tapes. A tape operation reads or
writes one symbol and moves its head by one position.
Symbols can be encoded with a fixed number of bits and
can include vector and stream delimiters. A block counter
counts modulo $2^j$ by binary carries, with its head
returned to the least significant position after each
increment. Its amortized cost is $O(1)$ bit operations
per vector because a carry reaches bit $i$ at most
$2^{j-i}$ times per half. Rewinding or resetting a
temporary stream traverses only the vectors written for
that block. Exchanging the input and output streams
between passes adds at most one rewind of the complete
stream per pass. Thus a pass costs $O(w2^\ell)$ bit
operations, including stream copies, counters and
butterfly operations. All block lengths and the pass
order are computed from the public $\ell$ by a uniform
algorithm. The same schedule applies to both roles.

Convert each finished workspace vector into its stored
radix word using $O(w^2)$ bit operations. Write it to
the persistent memory, charging $O(m)$ bit operations
per bit for address generation and indexing. The final
write and conversion cost $O(w2^\ell m)$ in total since
$w=O(m)$. The only persistent result of each transform
is its $w2^\ell$-bit array. Total base setup is
$O(m^{11}+nm^3+w2^\ell m)=O(n\log^3 n)$, using
$w2^\ell\le2^m=O(nm^2)$. Aggregate storage is
$2w2^\ell\le2^{m+1}$.

For a base proposal the exact total probes are the count
$T$ of (1), or the stated fallback count when a fallback
is selected. Exact total communication is $2\ell+T$.
To enumerate a shell, use one binary combination iterator
per block. Starting at the least significant end, find the first one
whose next higher position is zero. Move that one up one
position and put the remaining ones of the changed suffix
in its lowest positions. This gives the next numeric
mask of the required weight. The scans and bit writes
take $O(m)$ bit operations per successor. Pin any required last coordinate
before applying the iterator. The product of the two
iterators has $O(m)$ bit work per visited offset, also
charging resets of the inner iterator to the first member
of each inner traversal. Each retained projected offset
is visited once.

For a selected offset form the query shift and projected
offset using $O(m)$ bit operations. With table index $y$,
form address $wy$ in $O(m\log_2(w+1))$ bit operations and
read or write the $w$ consecutive bits with $O(m)$ address
and indexing work per bit. Order the answer by the public
shell and offset order. The client uses the same
iterators to parse the answer. A sign or dot product
costs $O(m)$ per cell, and the client unpacks and
processes it in $O(w^2)$ bit operations. Each such group
of operations costs $O(wm)$ per cell, since $w=O(m)$ and
$\log_2(w+1)\le w$. Public planner costs are
$O(m^{11})$. Combined server work and client work are each
$O(m^{11}+Tm)$, including public planning and buffer
addressing.

### Grouped frequency cells

For a funded full-cube proposal and
$h\in\{1,2,3\}$ with $h\le d$, put $g=2^h$.
Group the $g$ frequency cells that agree on the
lowest $d-h$ coordinates. Store each group's $gk$ field
digits in one radix word, with cells ordered by their
high coordinates and digits ordered within each cell.
The exact word width is
$$
w_g=\operatorname{bitlength}(p_{\rm f}^{\,gk}).
$$
The field size is odd, so $p_{\rm f}^{\,gk}<2^{w_g}$.
Since $p_{\rm f}^k<2^w$, one has $w_g\le gw$.
Every grouped server uses exactly $w_g2^{d-h}$
persistent bits before any suffix is appended. The
grouped proposal uses this same word format on both
roles.

For each role, project every selected offset to its
lowest $d-h$ coordinates. Read each distinct projected
offset once after shifting it by the projection of the
role's usual query. Write $h_A=\min(h,a)$ and $h_B=h-h_A$
for the numbers of deleted positions in the two blocks.
A selected shell $(j,k)$ projects onto precisely the
reduced shells $(u,v)$ with
$$
\begin{split}
\max(0,j-h_A)&\le u\le\min(j,a-h_A),\\
\max(0,k-h_B)&\le v\le\min(k,d-a-h_B).
\end{split}
$$
Indeed any remaining mask with these weights can be
extended by choosing the required numbers of deleted
positions in both blocks, and these are the only
possible projected weights. Take the union $J_t$ of
these reduced shells over all nonzero-coefficient
shells for role $t$. Their addresses are disjoint.
The total probe count is exactly
$$
T_{\rm grp}=w_g\sum_{t=0}^1\sum_{(u,v)\in J_t}
       \binom{a-h_A}{u}\binom{d-a-h_B}{v}.
$$
The same two queries are used, with total communication
$2d+T_{\rm grp}$. The servers return the packed words in
the public projected shell and offset order.

For every original offset, the client knows the packed
group and the high coordinates of its translated cell.
It decodes each group to the original field vectors and
applies the coefficients and signs of Section 4 to just
the prescribed offsets. Equivalently, for a downloaded
group it tries each of its at most eight original
offsets, identifies its original shell and uses its
coefficient if selected. The unused cells carry no
terms in the decoder. The grouping therefore preserves
the exact original identity for every mask. Each
complete local view is still a deterministic function
of the deterministic setup state and the role's usual
uniform query.

For grouped setup, the streaming Walsh algorithm first
produces the same digit vectors. Before final packing,
copy their $g$ consecutive high-coordinate blocks to
$g$ fixed workspace streams. Scan these streams in
parallel in low-coordinate order to form the groups.
This uses linear sequential work in the vector array
size. Packing a group costs $O(w_g^2)$ and its indexed
write costs $O(w_gm)$ bit operations. Here $g\le8$ and
$w_g\le gw=O(m)$, and the bound
$w_g2^{d-h}\le w2^d$ charges the same setup envelope.
Generation of the projected shell list adds only
polynomial work in $m$ within the base planner bound.
The servers use the linear-in-$m$ iterators on reduced
shells, so group address and parsing costs are
$O(w_gm)$ per group, including the constant number of
vectors and coefficient lookups. Thus the grouped online
bounds retain $O(m^{11}+T_{\rm grp}m)$.

### Fixed suffix selector

Write $T_{\rm old}(n)$ for the preceding grouped and suffix
selector using only the narrower radix formats. First enumerate every ungrouped
proposal at size $n$ in its specified order, followed by the
ungrouped suffix proposals. A suffix size runs through
$j=1,\ldots,\min(L_0,n-2)$ in increasing order. Put $n'=n-j$
and run the same base enumeration at $n'$ with its own public
budget. For each resulting proposal with table size $S'$ per
server, keep it as a candidate at size $n$ if
$S'+\lceil j/2\rceil\le 2^m$, with $m$ computed at size $n$.
Count its prefix probes $T'$ and exactly $j$ suffix probes.
After the ungrouped part, enumerate the grouped variants at
size $n$ and then on the same suffix sizes, with $h$ in
increasing order within each proposal and the same funding test.
Full-size versions have $j=0$. Choose the proposal with least
total probes, using its first occurrence to break ties. Each
execution uses the single chosen proposal.

Preprocess the first $n'$ bits exactly as for the selected base
proposal. Store the next $\lceil j/2\rceil$ bits on role zero
after its table, and the remaining $\lfloor j/2\rfloor$ bits
on role one after its table. For a target at most $n'$, run
the chosen base client for that target. For any later target,
use prefix index one to generate the base queries. Each server
appends all of its suffix bits in order to its usual table
response, reading each once on every query. The client runs the
base decoder for a prefix target and returns the indexed reply
bit directly for a suffix target. This gives correctness for
every mask. Each local query has the same uniform distribution
for both real and dummy prefix indices. The response and full
local access trace, including the fixed suffix reads, are
deterministic given that query and state. This proves complete
one-server view privacy. Setup, the choice of suffix size and
the reply lengths depend only on public parameters, and the
query remains one round with no inter-query client state.

The exact total probes and communication of a suffix proposal
are $T=T'+j$ and $C=2\ell+T$, respectively. Maximum and aggregate
persistent storage are $S'+\lceil j/2\rceil$ and $2S'+j$.
The funding test gives maximum storage at most $2^m$ and
aggregate storage at most $2^{m+1}$. Base proposals have the
same resource formulas with $j=0$. The selector ensures $T(n)\le T_{\rm old}(n)$ for every
$n\ge2$ because it includes every proposal of that selector.

There are at most $1+L_0=O(m)$ base enumerations in this
selector. The public planning cost, including the additional
bit-address and integer tests, is $O(m^{12})$ in setup and per
party online. Every selected prefix size lies in $[2,n]$.
The preparation of the selected tables costs $O(nm^3)$ by the
base preparation bound. Copying the suffix requires $O(jm)$
bit operations. Total preprocessing is $O(nm^3+m^{12})$,
which is $O(n\log^3 n)$. Appending and using the suffix response
costs at most $O(jm)$ bit operations. Online server and client
work are each $O(m^{12}+Tm)$, including the selector.
The communication and growth estimates below use these
formulas for the selected proposal.

## 6. Growth estimate

We first estimate the number of even labels available at a given
distance below the middle layer. For any fixed $b>0$ let $D_b$ be
the greatest even integer at most $d/2-b\sqrt{d\ln d}$, and consider
large enough $d$ that this integer is nonnegative. Then
$$
2^{-d}\sum_{w\le D_b,\ w\ {\rm even}} \binom dw
    = d^{-2b^2+o(1)}.
\tag{3}
$$
For the upper bound, if $X$ is the sum of $d$ fair bits and $h\ge0$,
the exponential moment with $\lambda\ge0$ gives
$$
\Pr[X\le d/2-h]\le e^{-\lambda h}\cosh(\lambda/2)^d
   \le e^{-\lambda h+d\lambda^2/8}.
$$
Here $\ln\cosh(t)\le t^2/2$ follows by integration of $\tanh(t)\le t$
for $t\ge0$. Choosing $\lambda=4h/d$ gives the bound
$e^{-2h^2/d}$, which also bounds the tail restricted to even weights.
Taking $h=d/2-D_b$ gives the upper half of (3).
For the lower bound, use the even weights within $\sqrt d/\ln d$
below $D_b$. There are $\Theta(\sqrt d/\ln d)$ such weights.
Uniformly over this range the deviation is
$b\sqrt{d\ln d}+o(\sqrt{d\ln d})$. Stirling bounds and the expansion of
natural-log entropy at one half,
$h_{\rm ent}(1/2-x)=\ln 2-2x^2+O(|x|^3)$, give each such binomial
coefficient as $2^d d^{-2b^2-1/2+o(1)}$, with uniform $o(1)$.
This follows by multiplying the entropy by $d$ and retaining the
Stirling prefactor of order $d^{-1/2}$. Summing gives (3).

For the single-bit fallback at $d=m$, the required density is $\Theta(m^{-2})$ by Section 1.
For fixed $0<b<1$, (3) gives enough labels for large $m$ at $D_b$,
whereas for fixed $b>1$ the count is too small. By minimality of the
feasible even cutoff, the deviation at $m$ is therefore
$$
m/2-D=(1+o(1))\sqrt{m\ln m}.
\tag{4}
$$
For the fallback at $m$ put $k=D/2$. For each $s\le k$, the ratio of the preceding
binomial coefficient to the coefficient at weight $s$ is
$s/(m-s+1)$, which is at most $1/3$ for large $n$ by (4).
The probe count at $m$ is at most $4\sum_{s\le k}\binom ms
\le6\binom mk$. For $H=H_2(1/4)$, Taylor expansion in (4), using
$H_2'(1/4)=\log_2 3$ and bounded second derivative near one quarter,
together with Stirling bounds yields
$$
\log_2\binom mk
=HL-\left(\frac{\log_2 3}{2}+o(1)\right)\sqrt{L\ln L}.
$$
Indeed $m-L=O(\ln L)$, and the quadratic entropy remainder multiplied
by $m$ is $O(\ln L)$. The prefactor in the binomial coefficient
contributes only $O(\ln L)$ to the log. Both terms are
$o(\sqrt{L\ln L})$. The planner costs no more than this fallback proposal.

In particular $T=O(n^H(\log_2 n)^{-128})$, since
$\ln L=o(\sqrt{L\ln L})$. The same statement holds with
any fixed finite inverse logarithmic power. The polylogarithmic
planner cost is absorbed in the online and setup envelopes.

## 7. Probe savings from packed records

Let $E_d(D)$ be the number of even labels of weight at most the
even integer $D$. For
$h=d/2-D=\Theta(\sqrt{d\ln d})$, set $u=2h/\sqrt d$. Then
$$
\frac{E_d(D)}{2^{d-1}}
  =\frac{e^{-u^2/2}}{u\sqrt{2\pi}}(1+o(1)).
\tag{5}
$$
To see this, for
$0\le j\le\lfloor(d/h)(\ln d)^{1/4}\rfloor$ write
$\binom d{D-2j}/\binom dD$ as the product of $2j$ consecutive
ratios. Its natural logarithm is
$-8hj/d+O(jh^2/d^2+j^2/d+j/d)$, with error $o(1)$ uniformly
over this range. Every further binomial ratio in a downward
step of two is at most $(D/(d-D+1))^2\le e^{-8h/d}$.
The sum of their contribution divided by $\binom dD$ is
$o(d/h)$. Summing the initial geometric series therefore gives
$E_d(D)=\binom dD\,(d/(8h))(1+o(1))$. Stirling's formula gives
$\binom dD/2^d=\sqrt{2/(\pi d)}\,e^{-2h^2/d}(1+o(1))$.
These formulas give (5).

For an even-ball fallback the top coefficient $A_k$ in (2)
is nonzero. The $k$-th difference of the target values in
the triangular system is $(-1)^k$, giving
$a_k=(-1)^k4^{-k}$. Thus the exact probe count at dimension
$d$ lies between $2w\binom dk$ and $3w\binom dk$ whenever
$D<d/2$, since $k=D/2$ and the ratios of preceding shell
sizes are at most $1/3$.

For each of the four legacy scalar formats the minimizing even-ball
dimension is eventually its largest funded even dimension
$d_{\max}=m+1-\lceil\log_2 w\rceil$. Every funded dimension has
$d=L+O(\ln L)$ because the format uses $N=\lceil n/b\rceil$
records. At every included dimension, write $D_d$ for its least
feasible even cutoff. Equation (3) gives
$d/2-O(\sqrt{d\ln d})\le D_d<d/2$ uniformly. For the
lower bound, the capacity-to-records ratio is $O(L^2)$,
so a cutoff at $d/2-c\sqrt{d\ln d}$ for any fixed $c>1$
fits fewer than $N$ labels for all sufficiently large $n$. Uniformly on this
range, $E_d(D_d-2)=(1-o(1))E_d(D_d)$, since the first
$\lfloor d^{1/4}\rfloor$ even layers counted down from $D_d$
all have size $(1-o(1))\binom d{D_d}$. Shifting each even
weight in $E_d(D_d-2)$ down by one gives distinct odd
weights at most $D_d-3$. For weights at least $d/2-d^{3/4}$,
the shifted binomial coefficient differs by a factor $1-o(1)$.
Weights below this range contribute at most
$2^d e^{-2\sqrt d}=o(n)$ by the same exponential moment bound.
The odd tail at $D_d-3$ is therefore at least $(1-o(1))N$.
Pascal's identity yields $E_{d+1}(D_d-2)\ge(2-o(1))N$.
For all sufficiently large $n$, $D_{d+1}\le D_d-2$ at each
step up to $d_{\max}$. For $k=D_d/2$, the ratio
$$
\frac{\binom{d+1}{k-1}}{\binom dk}
=\frac{d+1}{d+1-k}\frac{k}{d+2-k}\le\frac49
$$
then implies that the exact fallback count decreases at the
step, using the lower and upper binomial bounds above.
The greatest funded dimension has capacity ratio $\Theta(L^2)$
and is included for large $n$ by (3). This proves the claim
for each fixed legacy scalar format.

Here is the comparison at the greatest funded dimensions.
For any two formats with cell sizes $w_1,w_2$ and record
payloads $b_1,b_2$, take $d_i=m+1-\lceil\log_2 w_i\rceil$.
Define their effective densities $\rho_i=b_i/2^{\lceil\log_2 w_i\rceil}$.
Their respective ratios of even space capacity to record count are
$(\rho_i+o(1))2^m/n$, provided $b_i=O(1+\log L)$.
For the formats compared below, $\rho_i$ is bounded away
from zero, $d_i=L+O(\ln L)$, and the ratios are $\Theta(L^2)$.
By (3), their least cutoffs satisfy
$h_i=d_i/2-D_i=(1+o(1))\sqrt{L\ln L}$. Each top layer is
an $o(1)$ fraction of its even tail by (5) or the even-layer
ratio estimate. The least cutoff therefore makes its tail
equal to its required record count up to a factor $1+o(1)$.
Taking logarithms in (5) and subtracting gives
$$
\frac{2h_2^2}{d_2}-\frac{2h_1^2}{d_1}
  =\ln(\rho_2/\rho_1)+o(1),
$$
since the standardized offsets have ratio $1+o(1)$.
When $\rho_2/\rho_1\to\rho>1$ and
$|d_2-d_1|=O(1+\log\log L)$, it follows that
$$
h_2-h_1=\left(\frac{\ln\rho}{4}+o(1)\right)
           \sqrt{\frac L{\ln L}} .
$$
The difference in half-cutoffs is consequently
$D_1/2-D_2/2=(\ln\rho/8+o(1))\sqrt{L/\ln L}$.
Changing the ambient dimension at a common half-cutoff
changes the base-two logarithm of the binomial coefficient
by $O(|d_2-d_1|)$. Each unit change of half-cutoff changes
that logarithm by $\log_2 3+o(1)$ uniformly between the two
cutoffs, because the half-cutoff to dimension ratios tend
to $1/4$. The logarithmic probe overhead $\log_2(2w_i)+O(1)$
is $O(1+\log\log L)$ here. Therefore the log ratio of the
two exact fallback counts is
$$
-\left(\frac{\log_2 3\,\ln\rho}{8}+o(1)\right)
       \sqrt{\frac L{\ln L}}.
$$

The four legacy scalar densities are $1/2,3/4,7/8,15/16$.
Their widths are powers of two, so the fifteen-bit format
eventually minimizes the legacy scalar even-ball count by
the comparison just proved. For the new format let $V$ be
the greatest power of two at most $W_*$ and take the largest
$k$ with $3^k<2^V$. This ternary format is in the planner.
Its bit payload $b=\lfloor\log_2(3^k)\rfloor$ satisfies
$V-2\le b<V$, and $w=b+1$ has
$2^{\lceil\log_2 w\rceil}=V$ for large $n$. In particular,
its effective density $b/V$ tends to one. Its greatest
funded even dimension differs from the fifteen-bit dimension
by $O(1+\log\log L)$. Apply the ratio estimate with
$\rho=16/15$. The full planner also visits the new fallback,
so this gives the bound in the introduction.

### Quantitative comparison for the wider formats

The preceding formats in Section 1 have integer widths
$w\le W_*=\max(16,\lfloor\log_2 L_0\rfloor)$ and all use
$b=w-1$. Let $T_{\rm narrow,ev}(n)$ be the minimum over their
included full-size even-ball fallbacks, with the original
per-server funding $2^m$. The comparison here uses just
that fallback class. The full selector includes those and
the projected shell, grouped and suffix proposals.

For a format of width $w$ and payload $b=w-1$, write
$Z=2^{\lceil\log_2 w\rceil}$ and let $d=m+1-\log_2 Z$ be its
greatest funded even dimension. For widths $2\le w\le L_0$
and large $n$, this dimension is $L+O(\ln L)$ and its
required density in the even subspace is
$$
q_w=\frac{\lceil n/b\rceil}{2^{d-1}}
  = \frac{n}{2^m}\frac Zb(1+O(L/n))=\Theta(L^{-2}).
\tag{6}
$$
Here $1\le Z/b\le4$ uniformly. The chosen even cutoff
$D$ has deficit $h=d/2-D=(1+o(1))\sqrt{d\ln d}$ by (3).
All asymptotic errors below are uniform on this width range.

For a quantitative estimate put $u=2h/\sqrt d$,
$\phi(x)=e^{-x^2/2}/\sqrt{2\pi}$ and
$\overline\Phi(u)=\int_u^\infty\phi(x)\,dx$.
For $d$ large and an integer $j$ with
$0\le u_j=(d-2j)/\sqrt d\le4\sqrt{\ln d}$, Stirling's
formula and the quadratic Taylor expansion of entropy
at $1/2$ with fourth-order remainder give
$$
2^{-d}\binom dj =
  \frac{2}{\sqrt d}\phi(u_j)
  \bigl(1+O((1+u_j^4)/d)\bigr).
\tag{7}
$$
In detail, the entropy term in the logarithm differs from
$-u_j^2/2$ by $O(u_j^4/d)$, and the factor from
$j(d-j)$ in the Stirling prefactor differs from its central
value by relative $O(u_j^2/d)$. The Stirling remainders
are $O(1/d)$ because $j/d$ stays near $1/2$.

In the normalized even ball, the decreasing even layers
have $u_j$ spaced by $\Delta=4/\sqrt d$. The factor of two
from normalization by $2^{d-1}$ makes their leading terms
$\Delta\phi(u_j)$. As $\phi$ decreases on the positive axis,
the infinite left Riemann sum from $u$ exceeds
$\overline\Phi(u)$ by at most $\Delta\phi(u)$. The terms past
$4\sqrt{\ln d}$ in both the sum and the even binomial tail
contribute $O(d^{-8+o(1)})$, using the exponential moment
bound of Section 6 and the Gaussian bound. Integration by
parts gives
$$
u\le\frac{\phi(u)}{\overline\Phi(u)}\le u+1/u\quad (u>0).
$$
For the lower estimate on $\overline\Phi(u)$, subtract
$\int_u^\infty \phi(x)/x^2\,dx$ from $\phi(u)/u$ and
bound that subtracted term by $\overline\Phi(u)/u^2$.
The upper estimate follows by dropping the same term.
Since $u=(2+o(1))\sqrt{\ln d}$, the normalized tail at
$D$ differs from $\overline\Phi(u)$ by relative error
$O((\ln d)^2/d+\sqrt{\ln d/d})$. The same estimate applies
to $D-2$. Minimality of $D$ puts $q_w$ between the two
normalized tails. The Gaussian values at $u$ and $u+\Delta$
also differ relatively by $O(u\Delta)$ from the displayed
bounds on their logarithmic derivative. It follows that
$$
 \ln\overline\Phi(u)=\ln q_w+
 O((\ln L)^2/L+\sqrt{\ln L/L}).
\tag{8}
$$

For the widest appended ternary format take $V=V_*$.
The maximal $k$ has $3^{k+1}>2^V$, so $V-2\le b\le V-1$,
$w=b+1$, and $Z=V$ for large $n$. By construction
$V=\Theta(\sqrt{L/\ln L})$. For any preceding width $w_{\rm o}$
one has $Z_{\rm o}/b_{\rm o}\ge w_{\rm o}/(w_{\rm o}-1)
\ge W_* /(W_*-1)$. From (6) and (8),
$$
 \ln\frac{\overline\Phi(u_{\rm o})}
          {\overline\Phi(u_{\rm wider})}
 \ \ge\ \frac{1+o(1)}{W_*}.
$$
Indeed $1/V=o(1/W_*)$ and the error term in (8) is
$o(1/W_*)$. The Gaussian logarithmic derivative on the
interval between these two arguments is
$-(2+o(1))\sqrt{\ln L}$. Hence their deficits satisfy
$$
 h_{\rm wider}-h_{\rm o}
 \ \ge\ \frac{1+o(1)}{4W_*}\sqrt{\frac L{\ln L}}.
\tag{9}
$$
Changing the factor $\sqrt d$ in $h=u\sqrt d/2$ between
these funded dimensions costs only
$O((\ln L)^{3/2}/\sqrt L)$.

The exact even-ball counts lie between
$2w\binom d{D/2}$ and $3w\binom d{D/2}$ as above. Stirling
and Taylor at $1/4$ give
$$
 \log_2 T^{\rm ev}=HL-\frac{\log_2 3}{2}h+O(\ln L)
$$
uniformly in (6). Any smaller funded dimension for the
same format has cutoff at least as large by zero extension.
Its dimension is only $O(\ln L)$ smaller. At the common
half-cutoff of the greatest dimension, the binomial
coefficient changes by a bounded factor per dimension
step, since this half-cutoff is at most $d/4$ in every
included smaller dimension.
Thus its count can save at most $O(\ln L)$ in this log
comparison. Combining with (9), since
$W_*\sim\log_2 L$, gives
$$
 \log_2\frac{T(n)}{T_{\rm narrow,ev}(n)}
 \ \le\ -\left(\frac{\ln3}{8}+o(1)\right)
      \frac{\sqrt L}{(\ln L)^{3/2}}.
\tag{10}
$$

For a constant-factor comparison over unrestricted widths
$2\le w\le L_0$ within this same template, first note that
the argument for eventual decrease in exact fallback count
with increasing funded even dimension also holds uniformly
here. Its estimates use $d=L+O(\ln L)$, the capacity-to-record
ratio $O(L^2)$, and $N\ge n/L_0$. In particular the discarded
binomial tail $2^d e^{-2\sqrt d}$ there is $o(N)$ uniformly.
It suffices to compare the greatest funded dimensions.

Put $A_L=\sqrt{L/\ln L}$, and choose $u_0$ with
$\overline\Phi(u_0)=n2^{-m}$. The Gaussian tail bounds give
$u_0=(2+o(1))\sqrt{\ln L}$. Define the common baseline
$$
B_L=m H_2(1/4-u_0/(4\sqrt m))-\tfrac12\log_2 m.
$$
Using (8) and the Gaussian logarithmic derivative, the
deficit difference satisfies
$$
 \frac{\sqrt d}{2}(u_0-u)
 = \left(\tfrac14+o(1)\right) A_L\ln(Z/b)+O(1).
$$
The additive $O(1)$ follows by multiplying the error in
(8) and the rounding error in (6) by $O(A_L)$.
At fixed $d$, changing the deficit by this amount
changes $dH_2(1/4-h/(2d))$ by
$(\log_2 3/2+o(1))$ times the decrease in the deficit.
At $u=u_0$, changing $d$ from $m$ to its funded value
changes $dH_2(1/4-u_0/(4\sqrt d))$ by $H(d-m)+o(1)$.
This follows by differentiation at fixed $u_0$ on that
$O(\ln L)$ interval. Stirling's prefactor contributes
$-\tfrac12\log_2 d+O(1)$ at these cutoffs. As
$d=m+1-\log_2 Z$, with $w\le Z<2w$, the log count is
$$
 B_L+(1-H)\log_2 w+
   \left(\tfrac{\log_2 3}{8}+o(1)\right)A_L\ln(Z/b)+O(1).
$$
The first and last error terms are uniform on the width
range. In particular this is at least
$B_L+(1-H)\log_2 w+c A_L/w-O(1)$ for some fixed $c>0$,
since $\ln(Z/b)\ge\ln(w/(w-1))\ge1/w$.
The expression $(1-H)\log_2 x+c/x$ is bounded below for
$x>0$. Substituting $x=w/A_L$ proves a lower bound
$B_L+(1-H)\log_2 A_L-O(1)$. For the appended width
$w=\Theta(A_L)$ with $Z/b=1+O(1/A_L)$ the upper bound is
$B_L+(1-H)\log_2 A_L+O(1)$. This establishes the
constant-factor comparison of exact fallback counts.
The selected protocol can choose that wider proposal.

## 8. Finite comparisons

### Grouped frequency examples

All cases below fit in 16384 persistent bits on each server.
The listed prefix construction uses the full cube of dimension
10, a singleton high block, weight pair $(1,2)$, phase
$(\lambda,\mu,\nu)=(0,1,0)$ and the separate decoder. For the
20-record prefixes its two offsets per role are the zero mask
and the high singleton, with coefficient $1/4$ each as in the
weighted examples below. These two cells occupy one packed
group with $h=1$, so the exact grouped cost across both roles is
$2w_2$. One row uses a one-bit fixed suffix.

| $n$ | Prefix size | Format $(p_{\rm f},k,w,b)$ | Old probes | Group word $w_2$ | Total grouped proposal probes | Maximum grouped state |
|---:|---:|---:|---:|---:|---:|---:|
| 192 | 192 | $(11,3,11,10)$ | 44 | 21 | 42 | 10752 |
| 216 | 216 | $(3,7,12,11)$ | 48 | 23 | 46 | 11776 |
| 220 | 220 | $(3,7,12,11)$ | 48 | 23 | 46 | 11776 |
| 221 | 220 | $(3,7,12,11)$ | 49 | 23 | 47 | 11777 |
| 240 | 240 | $(17,3,13,12)$ | 52 | 25 | 50 | 12800 |

The formats and prefix lengths are tested by the public
enumeration. In each row the displayed prefix uses exactly
20 records, including any last padded record. For example
$11^6=1771561$ has 21 bits, $3^{14}=4782969$ has 23 bits,
and $17^6=24137569$ has 25 bits. Each server stores 512 such
words, plus the indicated suffix bit on role zero at $n=221$.

The old probe column minimizes over ungrouped full-size and
suffix proposals. To reproduce it, the raw pair-XOR exact
enumeration described below gives 44 on every input size
184 through 192, 48 on every size 208 through 220, 52 at
221, and 52 on every size 232 through 240, as minima of
ungrouped base proposals. Adding any positive suffix cost
cannot improve 44, 48 or 52 on the corresponding full-size
rows 192, 216, 220 and 240. At 221 the prefix of length
220 with one suffix bit costs 49, and all other suffix
sizes yield at least 50 from the same base minima. These
arguments are lower bounds even before the suffix funding
test, and the indicated old proposals meet the test.

### Fixed suffix proposals

The following rows use the indicated prefix proposal followed by
one raw bit stored at role zero. Each row has public funding
$2^m=16384$ bits per server. The preceding minimum is over all
ungrouped base proposals at the full size $n$, including the weighted
prefixes and the even-ball fallbacks.

| $n$ | Prefix size | Preceding minimum | State in a proposal attaining that minimum | Prefix probes | Total probes with suffix | Maximum state with suffix |
|---:|---:|---:|---:|---:|---:|---:|
| 111 | 110 | 24 | 12288 | 22 | 23 | 11265 |
| 122 | 121 | 26 | 13312 | 24 | 25 | 12289 |
| 221 | 220 | 52 | 4096 | 48 | 49 | 12289 |
| 245 | 244 | 56 | 8192 | 52 | 53 | 8193 |

For prefix sizes 110 and 121, use full dimension 10 with all
coordinates in $B$, the unweighted order and formats
$(11,3,11,10)$ and $(3,7,12,11)$, respectively. Both prefixes
use the eleven labels of weights zero or one. With $\mu=1$,
the positive phase among difference weights $0,1,2$ occurs
only at zero. The decoder uses shell $(0,0)$ with coefficient
$1/2$ on each role. The table sizes are $11\cdot2^{10}$ and
$12\cdot2^{10}$, respectively.

For prefix size 220 use the format $(3,7,12,11)$ and the
weighted dimension-10 proposal described next. All twenty
labels fit, and the four indicated terms cost $4\cdot12=48$
probes. For prefix size 244 use the format $(3,1,2,1)$,
the full cube of dimension 12, a singleton high block $A$,
and unweighted order. The exact profiles are
$\{0\}\times\{0,\ldots,6\}$ and
$\{1\}\times\{0,\ldots,4\}$. With $(\lambda,\mu,\nu)=(0,1,0)$,
the separate decoder's nonzero $(j,k)$ terms with coefficient
2 at role zero are $(0,0)$, and those with coefficient 1 there
are $(1,11),(1,1)$. At role one the coefficient 2 occurs at
$(1,0)$ and the coefficient 1 at $(0,11),(0,1)$. Equation (1)
gives $2(1+1+11+1+1+11)=52$ probes.

The finite preceding minima can be reproduced by enumerating
the funded formats, dimensions, spaces, orders, splits, phases
and decoder choices from Sections 1–3 and 5. For each funded
space and order at these sizes, generate all masks in the
space, sort them by score and integer value, and keep the first
$N$. Taking the exclusive-or of every pair and recording its
two block weights gives the exact rows. For each phase and
decoder, form the retained shell columns in order and apply
the column elimination of Section 3. Compare their exact
counts to the feasible fallback counts from (2). This direct
finite enumeration gives the stated minima. It also returns
the prefix decoder coefficients above. The uniform planner
itself computes the same profiles with the reachability
procedure of Section 2. These suffix proposals give upper
bounds on the new selector's minima.

### Weighted proposals

Use full label space in dimension 10, singleton high block $A$,
and weights $(1,2)$. The first twenty masks are precisely
$\{0,1\}\times\{x_B: |x_B|\le1\}$. In this prefix all scores are
at most three, and every mask with $|x_B|\ge2$ has score at least
four. A prefix of length 19 merely drops the final such mask.
In either prefix the first block attains both differences 0 and 1,
independently of every second-block difference weight in
$\{0,1,2\}$. For instance two distinct second-block singletons
among the eight lowest coordinates can be paired with either
choice in the first block. Thus
$W=\{0,1\}\times\{0,1,2\}$.

Choose $(\lambda,\mu,\nu)=(0,1,0)$. The second-block weights
1 and 2 both have negative phase, so they cancel between the
roles. The separate decoder has coefficient $1/4$ on each of
the two offset shells $(0,0),(1,0)$ for each role, taking the
fraction in the selected field. Every other coefficient is zero.
For second-block difference weight zero its combined column at
first-block weight $p$ is
$2\cdot(1/4)(1+(-1)^p)$, which is the required delta.
Each of the four shells contains one cell. The ordered
elimination also returns these terms for the displayed proposals.

The following three instances all have $m=14$. The last two
columns give the weighted proposal's bit probes and state
per server. The predecessor's exact-profile minimum and
fallback minimum come from enumerating its funded formats,
dimensions and label spaces in Sections 1–5 with the unweighted
order only. Its minimizing full-space proposals use the
single-bit format in dimension 10 for 168 bits and in
dimension 11 for 192 and 216 bits.

| $n$ | Previous exact | Previous fallback | Previous state in a minimizing proposal | $(p_{\rm f},k,w,b)$ | $N$ | Weighted probes | Weighted state |
|---:|---:|---:|---:|:---|---:|---:|---:|
| 168 | 44 | 88 | 2048 | $(3,6,10,9)$ | 19 | 40 | 10240 |
| 192 | 52 | 104 | 4096 | $(11,3,11,10)$ | 20 | 44 | 11264 |
| 216 | 52 | 110 | 4096 | $(3,7,12,11)$ | 20 | 48 | 12288 |

These examples trade actual stored bits for fewer probes within
the common funded cap of 16384 bits per role. The public
selector uses at most the weighted counts shown and always
can use any predecessor proposal.

### Prior radix and scalar comparisons

For the four radix proposals below, use full label space,
$a=0$ and $\mu=1$. The labels include all triples on the lowest
six positions and no label above weight three. Their difference
weights are exactly $0,1,\ldots,6$. With equal coefficients on
the two roles, only the positive phase weights $0,3,4$ need
to be interpolated. The shell values at weights $1$ and $d$
are $d-2q$ and $(-1)^q$. The ordered elimination gives the
following coefficients on each role. A zero entry omits the shell.

| $n$ | $(p_{\rm f},k,w,b)$ | $d$ | Coefficients at weights $0,1,d$ | Probes | State bits per role |
|---:|:---|---:|:---|---:|---:|
| 512 | $(3,2,4,3)$ | 10 | $(0,1,1)$ | 88 | 4096 |
| 512 | $(5,1,3,2)$ | 12 | $(0,1,1)$ | 78 | 12288 |
| 4096 | $(3,4,7,6)$ | 16 | $(0,1,1)$ | 238 | 458752 |
| 4096 | $(7,2,6,5)$ | 17 | $(2,4,4)$ | 228 | 786432 |

For example, the first row gives twice $10-2q+(-1)^q$
over $\mathbb F_3$, yielding one at $q=0$ and zero at $q=3,4$.
For the third row, the 683 labels comprise the 137 labels with
weight at most two and 546 triples. The needed twenty triples on
the lowest six positions come first. The probe count is
$2\cdot 7(16+1)$. Direct substitution verifies the other rows
on all positive phase weights, and the negative weights cancel.

The earlier scalar planner's minimum over its four formats is 96 for
$n=512$ and 288 for $n=4096$. For these sizes, enumerating the
funded dimensions, label spaces and split, phase and decoder
choices gives the following minimum probe counts by mode.
The deterministic enumeration forms $W$ and the matrices by
Sections 2 and 3, then compares the results with the exact
fallbacks of Section 5. The comparisons use the same integer
cap $2^m$.

| $n$ | $m$ | Scalar exact profile | Scalar even-ball fallback |
|---:|---:|---:|---:|
| 512 | 15 | 96 | 224 |
| 4096 | 20 | 288 | 844 |


The packed full-space example at $n=512$ uses
$(p_{\rm f},w,b)=(11,4,3)$ and $d=10$. There are 171
records. The 56 labels of weight at most two are followed
by 115 labels of weight three. In the one-block split
$a=0$ the difference weights are precisely 0 through 6,
since the prefix contains all triples on the lowest
six positions and all smaller subsets. Use $\mu=1$.
The separate decoder assigns coefficients 6, 9, and 9
to shell weights 0, 1, and 10 on each role, and zero to
other shells. For example, the resulting polynomial on
the positive phase weights is twice
$6+9(10-2q)+9(-1)^q$ in $\mathbb F_{11}$.
It takes value one at $q=0$ and zero at $q=3,4$.
The negative phase weights cancel between the two roles.
The count is $2\cdot4(1+10+1)=96$ bit probes and the
state per role is $4\cdot2^{10}=2^{12}$ bits.

At $n=4096$, use $(p_{\rm f},w,b)=(131,8,7)$ and
$d=16$. There are 586 records, with 137 labels below
weight three and 449 at weight three. The same
one-block profile set and phase apply. The nonzero
coefficients on each role are 24, 41, and 41 at
weights 0, 1, and 16. The count is
$2\cdot8(1+16+1)=288$ and the state is $8\cdot 2^{16}=2^{19}$
bits per role.

The following minima for the single-bit planner follow by
enumerating its fallbacks and the exact-profile proposals
using Sections 1–5 with the format $(3,1,2,1)$. In the table,
“exact” is the deterministic elimination count on both roles
and “fallback” is the minimum of the even-ball counts.
The listed dimensions are for the minimizing exact proposals.

| $n$ | Budget exponent $m$ | Single-bit fallback | Single-bit exact | Exact dimension and space | State bits per role |
|---:|---:|---:|---:|:---|---:|
| 512 | 15 | 424 | 184 | 11, full | $2^{12}$ |
| 4096 | 20 | 844 | 462 | 19, full | $2^{20}$ |

For enumeration, start the exact minimum at infinity.
For each funded dimension and label space compute $(D,M)$.
For each split form $W$ once. For each of the eight phases,
form the separate and shared matrices, eliminate in the
specified order, and update the minimum using (1).
The minima in the table are both attained with $a=0$,
$\mu=1$, and separate decoders. The packed examples decrease
the minimum even when every single-bit proposal is available.


For the full-space proposal at $n=23,d=7$, the top weight is two
and the last label has integer mask 48. In the split $a=1$,
the first block is position 7. The weight-two labels are exactly
the pairs among the other six positions. The only label
containing position 7 is its singleton. Thus $W$ consists of
$(0,q)$ for $0\le q\le4$ and $(1,q)$ for $0\le q\le2$.
Take $(\lambda,\mu,\nu)=(0,1,0)$.
The separate decoder on these rows has the following coefficients.
All other coefficients vanish.

| Role | Shell $(j,k)$ | Coefficient |
|---|---:|---:|
| 0 | $(0,6)$ | 2 |
| 0 | $(1,0)$ | 1 |
| 0 | $(0,1)$ | 2 |
| 1 | $(1,0)$ | 1 |

Its two-bit cells give $2(1+1+6+1)=18$ probes.
The same separate rule with all profiles satisfying the radius
bound $p+q\le4$ in the two blocks additionally includes $(1,3)$
and gives 26 probes on that proposal. The difference calculation
allows a smaller list. The preceding even-ball planner gives
32 probes at this database size.

For $n=2^{56}$, $m=66$. The full-space dimension $64$
has cutoff $D=21$. The layers of weights 0 through 20
have total size
34,033,913,325,232,549, and the remaining number of
top-weight labels included is 38,023,680,712,695,387.
This includes all size-21 subsets of the lowest 42
positions, since $\binom{42}{21}=538,257,874,440$. Differences
of two disjoint subsets on those positions realize every
weight from 0 to 42. The one-block exact difference
rows are therefore those weights. With $a=0$ and
$\mu=1$, the separate decoder has the same coefficients
on both roles. They are one at shell weights
$$
0,1,2,4,6,7,8,57,58,59,61,63,64
$$
and two at shell weights
$$
3,5,10,55,60,62.
$$
The total is 739,395,812,328 probes, including both bits
of every cell and both roles. The proposal uses $2^{65}$
bits of persistent state per role, within the common
budget $2^{66}$. The exact count of the earlier single-bit even-ball planner is
3,710,958,254,692. The finite counts can be reproduced
by the stated binomial recurrence, reachability, and
ordered elimination. The universal bound uses the
fallback even when a new proposal gives no improvement.

At $n=2^{48}$ the full-space dimension $54$ and cutoff
$19$ also give an improvement with less state than
the earlier single-bit even-ball planner's selected proposal. The full-space
proposal uses $2^{55}$ bits per server and
25,563,488,108 probes. The preceding even-ball planner
uses $2^{57}$ bits per server and 42,613,824,496 probes.
For this full-space proposal, the 102,823,243,787,310
included labels of weight 19 contain all 19-subsets of
the lowest 38 positions. Thus one-block rows are all
weights 0 through 38. With $a=0$ and $\mu=1$, the separate
decoder has coefficient one on both roles at weights
$$
0,1,2,5,6,9,46,49,50,53,54.
$$
All other coefficients are zero.

## 9. Exact declared envelopes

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
The series comes from integrating $\sum_{j\ge0}t^{2j}$ from zero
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

All six guarantees hold jointly in the same worst-case protocol.

| Resource | Big-O envelope | Growth index |
|---|---|---:|
| Total probes $T$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| Maximum server storage $S$ | $n(\log_2 n)^2$ | 1 |
| Total communication $C$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| Total preprocessing $P$ | $n(\log_2 n)^3$ | 1 |
| Total online server work $U$ | $n^a(\log_2 n)^{-127}$ | $a$ |
| Client work $L$ | $n^a(\log_2 n)^{-127}$ | $a$ |

The logarithmic powers do not affect the growth indices since
$\log_2\log_2 n/\log_2 n\to0$. All envelopes meet the protected
admission caps, in particular $a<9/10$. The declared growth index is the same rational upper enclosure as in
the even-ball fallback. The exact probe formulas for shell lists, frequency groups and
fixed suffixes give the comparisons in Sections 7 and 8.
