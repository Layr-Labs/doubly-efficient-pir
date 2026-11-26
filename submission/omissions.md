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
| 1 | 25 | 5 | 5 | 149 | 149/64 |
| 2, padded | 4 | 2 | 0 | 0 | 0 |
| 2, full | 49 | 6 | 4 | 2 | 2 |
| 3 | 441 | 9 | 7 | 3 | 3 |
| 5 | 81 | 7 | 2 | 1 | 1 |

At label one use the five last-bit axis choices and the seven holes
$\{0,7,10,18,25,28,29\}$, where axis zero is the low bit.
Their closed distance-one neighborhoods cover the five-cube.
For direct verification, the five neighbor images of this set
under XOR of $1,2,4,8,16$ are, in the same order,
\[
\begin{array}{c|rrrrrrr}
1&1&6&11&19&24&29&28\\
2&2&5&8&16&27&30&31\\
4&4&3&14&22&29&24&25\\
8&8&15&2&26&17&20&21\\
16&16&23&26&2&9&12&13 .
\end{array}
\]
Together with the holes their union is all integers 0 through 31.

At label three, let the seven low bits have syndrome equal to the
XOR of $i+1$ for each one bit in position $i=0,\ldots,6$.
Declare a hole if this syndrome is zero, irrespective of the
two higher bits. The syndrome map has rank three, hence there are
$2^6=64$ holes. Add the seven lowest remaining words to reach
71 and leave 441 valid words. A nonzero syndrome is one of 1
through 7. Flipping the corresponding low axis gives syndrome
zero, hence a hole. The seven strategies leave those seven axes for last.

At padded label two all four two-bit words are valid, so
read its full top field. The other two variants use Gray
matchings as follows.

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

For full label two use six bits and the holes
\[
 \{0,4,11,14,18,23,24,29,38,43,45,49,52,56,62\}.
\]
The four strategies are, in order:
leave bit zero, use the odd Gray matching in natural
bit order, leave bit four, and use the odd Gray matching
in order $(4,3,5,1,0,2)$ from low to high with XOR shift 56.
For a direct finite certificate, list the valid words
having a hole partner as bits of a 64-bit mask, with
word $x$ corresponding to bit $x$. The four masks,
computed by the pairings above, are
\[
\begin{array}{c|l}
0&\texttt{8221148012488422}\\
1&\texttt{1408830580601700}\\
2&\texttt{2840411248112184}\\
3&\texttt{9084402884121148}.
\end{array}
\]
The bitwise OR is \texttt{beedd7bfde7bb7ee}, exactly the
complement of the fifteen displayed holes in 64 bits.
Thus all 49 valid words can omit their last bit under
at least one of these strategies. All maps, finite ranks
and tests have bounded size independent of the database length.

## Probes, headers and exact parsing

Fix one read strategy $j$ for a whole nonempty local spectral
reply. For each top codeword, first probe and send the
$k-1$ bits in the specified strategy order. Both server and client
test which completions of the missing bit are valid. The actual
word is valid, so at least one completion exists. If just one
exists they recover the missing bit directly. If both are valid,
probe and send the remaining bit. This parses the field using
only the received other bits and the public strategy. The two child
fields retain fixed widths. Decoding the reconstructed word
through its inverse bijection yields the original quotient pair.

For any valid word in every omitting variant there
is at least one strategy whose untested bit leads to a hole.
Under that strategy the last bit is predictable.
Suppose a local reply contains $R/4$ top cosets, where
$R=2^{p-d}$. Summing their numbers of predictable bits over all
$r$ strategies gives at least $R/4$. Some strategy therefore omits at
least $R/(4r)$ reads. The directory below stores a maximizing
strategy for each query, with smallest-index tie breaking. On a
nonempty coded reply with $r>0$, read and send the entire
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
=(17/10,\ 5/2,\ 39/16,\ 45/14,\ 41/8).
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
Here $\sigma_b=h_b$. For label one there are five possible
indices. The prefix guard $p\ge K=6$ makes $64$ divide $M$.
Group the consecutive physical queries in blocks of $64$.
Encode their indices as the ordered base-five digits of one
integer below $5^{64}$ and store its 149-bit binary form,
using $2^{148}<5^{64}<2^{149}$. There are exactly
$(149/64)M$ directory bits. On query $y$, use its high
bits to address the block and its low six bits to select a
digit. Read and send all 149 bits of that block. Both the
server and client recover the indicated digit by fixed
finite radix arithmetic with the public low-six-bit index.
The full 149 bits enter $h_1$ in the finite probe guard.
The constant-length header both preserves the charged
communication equality and leaves the eventual rate
margin intact.

Setup forms the base-five blocks from the temporary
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
