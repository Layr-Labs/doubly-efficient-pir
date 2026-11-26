# Omit a predictable top-field bit and batch the axis directory

Retain the two low child fields of each top coset as in
fields.md. If their ordered high radix digits are $q_a,q_b$,
the top symbol is $z=q_a+q_1q_b$ in the alphabet of size
$m_0=q_1^2$. Write $k=k_2$. Use a fixed increasing bijection
from $\{0,\dots,m_0-1\}$ to a designated set of $m_0$ valid
words of $k$ bits. Store this word in its fixed $k$-bit slot.
A hole means an invalid word. The following layouts specify
all holes and a fixed list of axes available for omission.

| Record label | Alphabet size \(m_0\) | Word width \(k\) | Available axes \(r\) | Header \(h_b\) |
|---:|---:|---:|---:|---:|
| 1 | 25 | 5 | 5 | 3 |
| 2 | 4 | 2 | 0 | 0 |
| 3 | 441 | 9 | 7 | 3 |
| 5 | 81 | 7 | 3 | 2 |

At label one use the five binary axes and the seven holes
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
zero, hence a hole. The available positions are those seven axes.

At label five, declare 000 and 111 in the three low bits to be
holes, irrespective of the four high bits. This gives 32 holes.
Add the fifteen lowest other words to reach 47 and leave 81
valid words. A valid low pattern of weight one is adjacent to
000 and one of weight two is adjacent to 111. The available
positions are the three low axes.
At label two every two-bit word is valid and its full top field
is read. All maps, finite ranks and validity tests have bounded
size independent of the database length.

## Probes, headers and exact parsing

Fix one available axis $j$ for a whole nonempty local spectral
reply. For each top codeword, first probe and send the other
$k-1$ bits in increasing position order. Both server and client
test which completions of the missing bit are valid. The actual
word is valid, so at least one completion exists. If just one
exists they recover the missing bit directly. If both are valid,
probe and send the remaining bit. This parses the field using
only the received other bits and the public axis. The two child
fields retain fixed widths. Decoding the reconstructed word
through its inverse bijection yields the original quotient pair.

For any valid word at each of labels one, three and five there
is at least one available axis that points to an invalid
neighbor. Along that axis the bit is therefore predictable.
Suppose a local reply contains $R/4$ top cosets, where
$R=2^{p-d}$. Summing their numbers of predictable bits over all
$r$ axes gives at least $R/4$. Some axis therefore omits at
least $R/(4r)$ reads. The directory below stores a maximizing
axis for each query, with smallest-axis tie breaking. On a
nonempty coded reply with $r>0$, read and send its fixed
$h_b$-bit index first, then use that axis for every top coset.
There is no axis header for label two or ungrouped fallback.
An empty reply reads no directory entry. The public plan and
the uploaded mask determine the number, order and presence of
all components and top cosets. Each variable field is
self-delimiting relative to the received axis and fixed bit
positions. Thus no length header or uncharged value probe is
needed.

It follows that the total spectral charge is at most $W_bR+h_b$,
with effective widths
\[
 (W_1,W_2,W_3,W_5)=(17/10,\ 5/2,\ 45/14,\ 31/6).
\]
Indeed for an omitting label this is $W_b=(e-1/r)/4$.
All bits inspected are sent exactly once, including the index.
Therefore total communication remains worst-case total probes
plus the fixed pair of public-width masks. The directory is
query-independent preprocessing of each fixed database. The
query distribution is unchanged, so its contents and all
variable-length reads satisfy the same complete-view privacy.

## Exact directory by three transforms

Let $I$ index any top orientation $V_2$ in a component.
For each available axis $j$, define a Boolean array
$F_{I,j}$ on the physical frequency cube. Its value at $u$
checks whether $j$ is predictable in the stored top word in the
coset $u+V_2$. The top array is addressed in logical frequencies,
by first applying $J^{-T}$ and then dropping the fixed pivots.
The result is constant on the physical $V_2$ cosets since the
map fixes prefix directions. With a queried orientation $I$,
$V_2\subseteq L_y^\perp$, so the number of omitted bits at
axis $j$ is a quarter of the sum of $F_{I,j}$ over $L_y^\perp$.

Use the unnormalized integer Walsh transform
$\widehat F(x)=\sum_u(-1)^{x\cdot u}F_{I,j}(u)$ during setup.
When $L_y=y\odot C$ has rank $d$, character orthogonality gives
\[
 \sum_{u\in L_y^\perp}F_{I,j}(u)
   = 2^{-d}\sum_{v\in\mathbb F_2^d}
       \widehat F(y\odot c(v)).
\]
The left index $I$ is the public prefix orientation of $y$.
In a low-rank branch the reply is empty, so the directory value
there may be arbitrary. The denominator $2^d$ in the nonempty
branch is common to all $j$. Choose the axis using the integer
numerator, without division.

Here is how to compute every numerator in that display in
$O(M)$ times a quadratic polynomial in the address length.
Identify binary vectors with their supports. Let $a(S)$ be the
subset Möbius transform of $\widehat F$, so
$\widehat F(x)=\sum_{S\subseteq\operatorname{supp}(x)}a(S)$.
Form $w(S)=|\{v:S\subseteq\operatorname{supp}(c(v))\}|$ by the
superset zeta transform of the indicator of the codewords.
Full rank of $C$ means the indicator counts each codeword
once, including zero. For every $y$, interchange the finite
sums to obtain
\[
 \sum_v\widehat F(y\odot c(v))
   = \sum_{S\subseteq\operatorname{supp}(y)} a(S)w(S).
\]
Compute the array on the right with a subset zeta transform of
the pointwise products. The same public $w$ works for all $I,j$.
Process the constant number of pairs, and compare the numerators
at each $y$ using just the values associated to its orientation.
Store its maximizing index in the $h_b$-bit slot at address $y$.
There are exactly $h_bM$ persistent directory bits. The optional
fast packed transform in setup.md is used for the database
residues; the auxiliary Boolean transforms here are ordinary
exact integer transforms.

An addressed slot in these temporary arrays has $O(\ell)$ bits,
where $\ell=\lceil\log_2(n+1)\rceil$. Each transform uses
$O(Mp)$ additions or subtractions on numbers with $O(p)$ bits.
For example the absolute integer Walsh values are at most $M$,
Möbius values at most $M^2$, $w$ at most $M$, and the
intermediate subset sums at most $M^4$. Each addressed access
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
Online, the single extra address, the fixed number of tested
code bits per top coset, and the fixed-size inverse bijection
preserve $O(n^\theta\ell)$ total server and client work.
