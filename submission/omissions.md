# Read strategies for predictable top-field omission

Retain the two low child fields of each top coset as in
fields.md. If their ordered high radix digits are $q_a,q_b$,
the top symbol is $z=q_a+q_1q_b$ in the alphabet of size
$m_0=q_1^2$. Write $k=k_2$. Use a fixed increasing bijection
from $\{0,\dots,m_0-1\}$ to a designated set of $m_0$ valid
words of $k$ bits. Store this word in its fixed $k$-bit slot.
A hole means an invalid word. Every allowed read strategy
tests $k-1$ distinct bits and leaves one coordinate untested.
Those coordinates are selected from public rules and the
bits already sent, so the client follows the same path.

| Record variant | Alphabet size \(m_0\) | Word width \(k\) | Strategies \(r\) | Header \(h_b\) | Directory bits per physical record \(\sigma_b\) |
|---|---:|---:|---:|---:|
| 1 | 25 | 5 | 3 | 51 | 51/32 |
| 2, padded | 4 | 2 | 0 | 0 | 0 |
| 2, full | 49 | 6 | 3 | 2 | 2 |
| 3 | 441 | 9 | 7 | 3 | 3 |
| 5 | 81 | 7 | 2 | 1 | 1 |

## Quotient-dependent child fields

At label one the ordered quotient pair has alphabet $5^2$
and the pair of child residues has radix range $0,\ldots,8$.
If a child's high quotient is four, the original radix value
is eight and its sole low bit is zero.
At full label two, the quotient alphabet size is $7^2$
and the child radix range is $0,\ldots,24$.
Quotient six forces the radix value 24, so both low bits
of that child are zero. A quotient pair is called hard
if neither child has its respective last quotient.
The hard symbol counts are therefore $4^2=16$ and $6^2=36$.

For both variants use the three fixed last-bit axes zero,
one and two. At label one use holes
$\{3,11,12,16,23,24,30\}$. The valid words with a hole
neighbor on one of those axes are exactly
\[
\{1,2,7,8,9,10,13,14,15,17,18,19,20,21,22,25,26,28,31\}.
\]
At full label two use holes
$\{3,7,14,19,20,30,31,33,38,41,45,48,55,59,60\}$.
The corresponding valid words are exactly
\[
\{1,2,5,6,10,12,15,16,17,18,21,22,23,26,27,28,29,32,34,35,36,
37,39,40,43,44,47,49,50,51,52,53,54,56,57,58,61,62,63\}.
\]
Each displayed coverage list is the union of the three
images of its hole list under XOR with $1,2,4$, with the
holes removed. Assign the hard symbols in increasing
radix order to the least 16 or 36 members of the respective
coverage list, in increasing order. Assign all other symbols
in increasing order to the remaining valid words in
increasing order. This replaces the increasing bijection
for exactly these two variants, and specifies both bijections
fully. For any hard symbol a top strategy saves one bit.
For any other symbol, a child quotient guarantees at
least one saved low bit under every top strategy.

At label three, let the seven low bits have syndrome equal to the
XOR of $i+1$ for each one bit in position $i=0,\ldots,6$.
Declare a hole if this syndrome is zero, irrespective of the
two higher bits. The syndrome map has rank three, hence there are
$2^6=64$ holes. Add the seven lowest remaining words to reach
71 and leave 441 valid words. A nonzero syndrome is one of 1
through 7. Flipping the corresponding low axis gives syndrome
zero, hence a hole. The seven strategies leave those seven axes for last.

At padded label two all four two-bit words are valid, so
read its full top field. Label five uses Gray matchings.

## Last-bit matchings from cyclic Gray order

For $k$ bits let $g(i)=i\oplus\lfloor i/2\rfloor$ for
$i=0,\ldots,2^k-1$, with indices taken cyclically.
The even matching pairs $g(2t)$ and $g(2t+1)$,
so its one untested bit is the low bit.
The odd matching pairs $g(2t+1)$ and $g(2t+2)$.
Its strategy first reads the low bit if $k>1$.
If that bit is one, apply the even strategy on the
higher $k-1$ bits. If it is zero, apply the odd
strategy on those bits. At $k=1$ leave that bit
untested. To verify the recursion, the upper bits of
$g(2t)$ and $g(2t+1)$ are $g(t)$ on $k-1$ bits.
The common low bit of $g(2t+1),g(2t+2)$ is one for
even $t$ and zero for odd $t$, also at the wrap.
The higher pair is the corresponding even or odd
Gray pair. Therefore each path reads exactly $k-1$
bits and identifies the Gray partner as its only other
possible word. Coordinate permutation and a fixed XOR
shift conjugate this strategy. Read real bits and apply
the inverse relabeling to choose the next position.

At label five, take the even and odd strategies in
natural order on seven bits. Use $g(0),g(3),\ldots,g(126)$
as holes, and add the four least other words.
There are 47 holes in total. The selected Gray
indices have gaps at most three on the cycle.
Every valid word therefore has its partner in
at least one of the two matchings among the holes.

## Probes, headers and exact parsing

Fix one read strategy $j$ for a whole nonempty local spectral
reply. For each top codeword, first probe and send the
$k-1$ bits in the specified strategy order. Both server and client
test which completions of the missing bit are valid. The actual
word is valid, so at least one completion exists. If just one
exists they recover the missing bit directly. If both are valid,
probe and send the remaining bit. This parses the field using
only the received other bits and the public strategy. The inverse
bijection yields the original quotient pair.
Process the two children now, in public order. A child covered
by the last-quotient rule at label one or full label two sends
no low bits, since the decoder knows those bits are zero.
Every other child sends its entire fixed low field.

For every top symbol the sum of savings over all $r$
strategies is at least one. For hard symbols this follows
from the explicit coverage lists. For the other symbols at
labels one and full two the child savings occur under every
strategy. At labels three and five the top coverage alone
suffices. Summing over the $R/4$ top cosets of a nonempty
local spectral reply, some strategy therefore saves at least
$R/(4r)$ reads. For each query the directory stores a
strategy maximizing the number of omitted top bits, with
smallest-index tie breaking. This also maximizes total savings
because the child savings are the same for every strategy.
On a nonempty coded reply with $r>0$, read and send the entire
$h_b$-bit directory header first. Both algorithms extract the
strategy as described below, then use it for every top coset.
The padded label-two and ungrouped replies use fixed fields.
An empty reply reads no directory entry. The public plan and
the uploaded mask determine the number, order and presence of
all components and top cosets. Each variable field is
self-delimiting relative to the received strategy and the visited
bit positions. Thus no length header or uncharged value probe is
needed.

It follows that the total spectral charge is at most $W_bR+h_b$,
with effective widths
\[
 (W_1,W_{2,\mathrm{padded}},W_{2,\mathrm{full}},W_3,W_5)
=(5/3,\ 5/2,\ 29/12,\ 45/14,\ 41/8).
\]
Indeed for an omitting label this is $W_b=(e-1/r)/4$.
All bits inspected are sent exactly once, including the index.
Therefore total communication remains worst-case total probes
plus the fixed pair of public-width masks. The directory is
query-independent preprocessing of each fixed database. The
query distribution is unchanged, so its contents and all
variable-length reads satisfy the same complete-view privacy.

## Batch the exact strategy directory

Let $I$ index any top orientation $V_2$ in a component.
For each available strategy $j$, define a Boolean array
$F_{I,j}$ on the physical frequency cube. Its value at $u$
records whether strategy $j$ leaves a predictable bit in the
stored top word for the coset $u+V_2$. The top array is addressed in logical frequencies,
by first applying $J^{-T}$ and then dropping the fixed pivots.
The result is constant on the physical $V_2$ cosets since the
map fixes prefix directions. With a queried orientation $I$,
$V_2\subseteq L_y^\perp$, so the number of omitted bits under
strategy $j$ is a quarter of the sum of $F_{I,j}$ over $L_y^\perp$.

Write the unnormalized integer Walsh coefficient as
$\widehat F(x)=\sum_u(-1)^{x\cdot u}F_{I,j}(u)$.
When $L_y=y\odot C$ has rank $d$, character orthogonality gives
\[
 \sum_{u\in L_y^\perp}F_{I,j}(u)
   = 2^{-d}\sum_{v\in\mathbb F_2^d}
       \widehat F(y\odot c(v)).
\]
The left index $I$ is the public prefix orientation of $y$.
In a low-rank branch the reply is empty, so the directory value
there may be arbitrary. The denominator $2^d$ in the nonempty
branch is common to all $j$. Choose the strategy using the integer
numerator, without division.

Here is how to compute every numerator in that display in
$O(M)$ times a quadratic polynomial in the address length.
Identify binary vectors with their supports. Put
$G(S)=\sum_{u:\,S\subseteq\operatorname{supp}(u)}F_{I,j}(u)$.
The Walsh coefficient has the exact polynomial expansion
\[
 \widehat F(x)=\sum_u F_{I,j}(u)
                 \prod_{i\in\operatorname{supp}(u)}(1-2x_i)
             =\sum_{S\subseteq\operatorname{supp}(x)}
                         (-2)^{|S|}G(S).
\]
Use a superset zeta transform of $F_{I,j}$ for $G$.
Form $w(S)=|\{v:S\subseteq\operatorname{supp}(c(v))\}|$
by the same transform of the codeword indicator. Full rank
means the indicator counts each codeword once, including zero.
For every $y$, interchange the finite
sums to obtain
\[
 \sum_v\widehat F(y\odot c(v))
   = \sum_{S\subseteq\operatorname{supp}(y)} (-2)^{|S|}G(S)w(S).
\]
Compute the array on the right with a subset zeta transform of
the pointwise products. The same public $w$ works for all $I,j$.
Process the constant number of pairs, and compare the numerators
at each $y$ using just the values associated to its orientation.
At full label two, label three and label five, store each
maximizing index in its $h_b$-bit slot at physical address $y$.
Here $\sigma_b=h_b$. For label one there are three possible
indices. The prefix guard $p\ge K=6$ makes $32$ divide $M$.
Group the consecutive physical queries in blocks of $32$.
Encode their indices as the ordered base-three digits of one
integer below $3^{32}$ and store its 51-bit binary form,
using $2^{50}<3^{32}<2^{51}$. There are exactly
$(51/32)M$ directory bits. On query $y$, use its high
bits to address the block and its low five bits to select a
digit. Read and send all 51 bits of that block. Both the
server and client recover the indicated digit by fixed
finite radix arithmetic with the public low-five-bit index.
The full 51 bits enter $h_1$ in the finite probe guard.
The constant-length header both preserves the charged
communication equality and leaves the eventual rate
margin intact.

Setup forms the base-three blocks from the temporary
maximizing-index array and charges every transfer.
The width and block size are fixed constants, so the
additional pack costs $O(M\ell)$ including addressing.
There are exactly $\sigma_b M$ persistent directory bits.
Setup.md handles the packed database transform. The
auxiliary subset transforms here use exact integers.

An addressed slot in these temporary arrays has $O(\ell)$ bits,
where $\ell=\lceil\log_2(n+1)\rceil$. Each transform uses
$O(Mp)$ additions or subtractions on numbers with $O(p)$ bits.
For example $G$ and $w$ are at most $M$, $2^{|S|}\le M$,
and the intermediate subset sums have absolute value at most $M^4$. Each addressed access
and operation costs $O(\ell)$, with indices formed by shifts
using power-of-two temporary strides. The $M$ pointwise
products cost $O(M\ell^2)$ by schoolbook arithmetic. Creating
each initial $F$ using its actual logical matrix and pivots
costs $O(M\ell^2)$, and selecting and packing directory values is
within that bound. Creating the code indicator uses at most
$O(M\ell^2)$ work including initialization and codeword
enumeration given the public code. All tables other than the
specified directory and packed field arrays are transient.

The component sizes satisfy $\sum M=O(n)$ because their physical
capacities are at most a constant multiple of their true sizes.
Thus recoding and directory computations for all components
cost $O(n\ell^2)$, including addresses. This also covers the
original packed transform bound and the public trial generation.
Online, the fixed header transfer and its digit decoding, the fixed number of strategy bit tests per top coset, and the fixed-size inverse bijection
preserve $O(n^\theta\ell)$ total server and client work.
