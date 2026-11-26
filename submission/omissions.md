# Read strategies for predictable field omission

Retain the two low child fields of each top coset as in
fields.md. If their ordered high radix digits are $q_a,q_b$,
the top symbol is $z=q_a+q_1q_b$ in the alphabet of size
$m_0=q_1^2$. Write $k=k_2$. Use the specified fixed bijection
from $\{0,\dots,m_0-1\}$ to the $m_0$ valid words of $k$ bits.
Store this word in its fixed $k$-bit slot.
A hole means an invalid word. Every top read strategy
initially tests $k-1$ distinct bits and leaves one coordinate untested.
Those coordinates are selected from public rules and the
bits already sent, so the client follows the same path.

| Record variant | Alphabet size \(m_0\) | Word width \(k\) | Strategies \(r\) | Header \(h_b\) | Directory bits per physical record \(\sigma_b\) |
|---|---:|---:|---:|---:|
| 1 | 25 | 5 | 3 | 51 | 51/32 |
| 2, padded | 49 | 6 | 3 | 2 | 2 |
| 2, full | 625 | 10 | 5 | 3 | 3 |
| 3 | 441 | 9 | 6 | 3 | 3 |
| 5 | 81 | 7 | 6 | 3 | 3 |

## Quotient-dependent child fields

At label one the ordered quotient pair has alphabet $5^2$
and the pair of child residues has radix range $0,\ldots,8$.
If a child's high quotient is four, the original radix value
is eight and its sole low bit is zero.
At padded label two, the quotient alphabet size is $7^2$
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
At padded label two use holes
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
increasing order. This specifies the top bijection for label one and for
padded label two. For any hard symbol a top strategy saves one bit.
For any other symbol, a child quotient guarantees at
least one saved low bit under every top strategy.

## Five trees for full two-bit records

For a full two-bit component, the two child radix
integers lie in $0,\ldots,24$ and are passed in full
to the top. There are no low fields. Use the 625 least
words in increasing ten-bit order which satisfy the
following five-bit condition. On their five low bits
the holes are
\[
 \{0,1,4,5,6,8,15,18,19,28,29,31\}.
\]
There are 20 allowed words per five-bit high part,
so the rule defines $32\cdot20=640$ candidates and has
the required 625 after truncation. Map the 625 ordered
pairs to these words in increasing radix order.

A mode first reads and sends the five high bits.
It then reads four low bits, leaving a fifth unread,
following one of these complete depth-four binary trees.
The labels are listed in root-left-right preorder,
with the zero branch on the left and the one branch on
the right. An internal label is the coordinate to
read. A leaf label is the bit left unread. All coordinates
are numbered from the low end.

| Mode | Preorder labels | Five-bit words saving a bit |
|---|---|---|
| 0 | `0423111331322233124333443422422` | `0da07e04` |
| 1 | `4230110110133311013222331322322` | `0f80748c` |
| 2 | `3012442442411144024114111422422` | `4a730c0c` |
| 3 | `2130444000433344301444111044400` | `44537288` |
| 4 | `1320440444200022342000224022200` | `43f30a80` |

Every path visits each of the five coordinates once
including its leaf. This can be checked directly in
the five displayed label strings. The right column
gives the exact mask obtained before truncation,
where bit $x$ is set if valid five-bit word $x$ has
an invalid partner at the leaf axis. The union of
the intersections of every three of the five masks
is `4ff37e8c`, the full valid five-bit set.
Thus every untruncated valid ten-bit word can infer
the omitted bit in at least three of the five modes.
Truncation makes additional partners invalid and
does not remove any omission for a retained word.
Consequently each top symbol saves one bit in at
least three modes.

## Six modes for the three-bit record

At label three, the child range is $0,\ldots,80$,
so last quotient twenty forces both low bits to zero.
There are $20^2=400$ hard top symbols, for which
neither quotient is twenty. The top word has nine bits.

Give the seven low axes distinct labels $1,\ldots,7$.
The syndrome of a word is the XOR of the labels of
its one bits on those axes, ignoring the two high bits.
The initial holes are the 64 words of syndrome zero.
Call labels $1,2,3$ passive and labels $4,5,6,7$ active.
The first three modes leave the respective passive
axis untested. For each of the other three modes,
first read the three passive bits and form their
syndrome $s_P$. In increasing axis order use the
three active labels other than $\mu=4\oplus s_P$,
one for each of those modes. The mode reads all other
bits and leaves that selected axis untested. These
rules are well defined because $s_P\in\{0,1,2,3\}$,
and each strategy leaves exactly one axis unread.

There is a unique syndrome-zero neighbor on a low
axis for every word of nonzero syndrome $s$. Its
axis label is $s$. If $s$ is passive it is covered.
If $s$ is active, flipping its axis preserves the
passive bits and thus the selected omissions. The
word is covered exactly when $s\ne\mu$. Therefore
the initial holes cover $6\cdot64=384$ valid words.
The uncovered words of nonzero syndrome are precisely
those for which the active bits alone have syndrome
four. This follows from $s=s_P\oplus s_A$ and
$s=4\oplus s_P$. There are exactly two active
assignments of syndrome four: the one-bit choice
of label four, and its complement on the active
axes. The four active columns have rank three,
and both assignments have the required syndrome.
Each active assignment and high two-bit value
specifies a disjoint three-cube of initially uncovered
words on the three passive axes.

In seven of these eight three-cubes
add the word with all passive bits zero as an extra
hole. Use the first seven pairs of high value and
active assignment in increasing numerical order.
Each added hole was initially uncovered. It supplies
its three distinct passive-axis neighbors, which are
valid, initially uncovered, and lie in its own
three-cube. The 71 holes thus cover at least 405
valid words. Assign the 400 hard symbols in
increasing radix order to the least 400 covered
valid words in increasing order. Assign all other
symbols to the remaining valid words in increasing
order. Coverage is evaluated by six constant-size
bit rules on nine bits, so both bijections are public
finite operations. Every hard top symbol saves one
bit in some mode, and every other symbol saves at
least two low bits in every mode.

Label five uses the top and child rules below.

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

## Six coupled strategies for label five

The label-five top quotient pair has $9^2$ symbols.
The child range is $0,\ldots,1088$, since $33^2=1089$.
After splitting off seven low bits, child quotient eight
allows only the 65 values $0,\ldots,64$ in its low part.
Call the $8^2=64$ top symbols with neither quotient eight
hard. Use six top strategies, leaving bit $j$ for last
in strategy $j=0,\ldots,5$.

Split the seven-bit top word by its highest bit into two
six-cubes. In each cube declare its even-parity words on
the six low bits to be holes except for an explicit set.
In the first cube the exception set is
\[
 B=\{0,9,18,23,29,36,39,43,58\}.
\]
In the second cube it is $B\setminus\{58\}$. This gives
$23+24=47$ holes. The 64 odd-parity words on the six
low bits are all valid. Assign the hard top symbols in
increasing radix order to these words in increasing
seven-bit order. Assign the other 17 symbols to the
remaining valid words in increasing order.

Each odd six-bit word has at most two neighbors in $B$.
For direct verification, the six neighbors of each element
of $B$ are the following rows, in order:
\[
\begin{array}{rrrrrr}
1&2&4&8&16&32\\
8&11&13&1&25&41\\
19&16&22&26&2&50\\
22&21&19&31&7&55\\
28&31&25&21&13&61\\
37&38&32&44&52&4\\
38&37&35&47&55&7\\
42&41&47&35&59&11\\
59&56&62&50&42&26
\end{array}
\]
No entry occurs more than twice. The six strategies
therefore save a top bit under at least four modes
for every hard symbol.

For child quotient eight encode the 65 possible low
values in increasing order as the 65 valid seven-bit
words from the following rules. Use the high two bits
to split the codebook into four five-cubes. In the
first five-cube use the 17-word complement of the
hole set
\[
 \{1,2,3,4,8,12,15,16,17,22,23,26,27,29,30\}.
\]
In each of the other three five-cubes use the 16
even-parity words. For child quotient below eight,
the low seven bits keep their ordinary binary form
and every mode sends them in full.

When child quotient is eight, first probe and send
the high two bits of its low field. In an even-parity
cube, leave bit zero untested, read and send the
other four low bits, and infer bit zero. In the
first cube, the six modes act on its five low bits
using the following choices. An odd Gray entry
gives its coordinate order from low to high and
its fixed XOR shift, as in the preceding section.
\[
\begin{array}{c|c|c|l}
j&\text{strategy}&\text{shift}&\text{valid words saving one bit}\\ \hline
0&\mathrm{odd}(0,3,2,1,4)&8&\texttt{933c4ec1}\\
1&\mathrm{odd}(3,1,2,0,4)&6&\texttt{933064e1}\\
2&\text{leave bit 1}&0&\texttt{933c6441}\\
3&\mathrm{odd}(2,3,4,0,1)&20&\texttt{933c6e21}\\
4&\mathrm{odd}(1,0,3,2,4)&3&\texttt{900c2ea1}\\
5&\mathrm{odd}(1,0,2,3,4)&6&\texttt{900c6ee1}
\end{array}
\]
Each mask includes exactly the valid words paired
with a hole, with word $x$ indexed by bit $x$. The
complement of the hole set is \texttt{933c6ee1}. The
bitwise union of the intersections of every four of
the six masks equals that complement. Equivalently
each valid word in the first cube saves its last
bit in at least four modes. Outside that cube it
saves a bit in all modes.

A hard top symbol thus saves a top bit in at least
four modes, and a nonhard top symbol guarantees at
least one child with quotient eight, saving one of
that child's low bits in at least four modes. The
mode $j$ is the same for the top and both children.
Each coset has at least four saved bits summed over
the six modes.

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
by the last-quotient rule at labels one, padded two, or three sends
no low bits, since the decoder knows those bits are zero.
A label-five child with quotient eight uses its six-mode
low-field procedure above, with any remaining completion
bit sent exactly when both completions are valid. Any remaining nonempty
child field is sent in full.

The sum of saved bits per coset over all modes is
at least one at labels one, padded two and three,
three at full label two, and four at label five. Let $a_b$ be this guaranteed
sum and $r_b$ the mode count. Summing over the $R/4$
top cosets of a nonempty local spectral reply, some
mode therefore saves at least $a_bR/(4r_b)$ reads.
For each query the directory stores a mode maximizing
the total savings, with smallest-index tie breaking.
At labels one, padded two and three the child savings are the same
for every mode, so maximizing top savings suffices.
On a nonempty coded reply, read and send the entire
$h_b$-bit directory header first. Both algorithms extract the
strategy as described below, then use it for every top coset.
Ungrouped replies use fixed fields.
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
=(5/3,\ 29/12,\ 47/20,\ 77/24,\ 61/12).
\]
Indeed for an omitting label this is $W_b=(e-a_b/r_b)/4$.
All bits inspected are sent exactly once, including the index.
Therefore total communication remains worst-case total probes
plus the fixed pair of public-width masks. The directory is
query-independent preprocessing of each fixed database. The
query distribution is unchanged, so its contents and all
variable-length reads satisfy the same complete-view privacy.

## Batch the exact strategy directory

Let $I$ index any top orientation $V_2$ in a component.
For each available mode $j$, define an integer array
$F_{I,j}$ on the physical frequency cube. Its value at $u$
records the bits saved by the mode on the coset $u+V_2$
at label five, counting the top and both children.
At the other labels it records only the top bit saved,
since child savings there are independent of the mode.
These integer weights are all between zero and three.
To compute them in setup, read the encoded top word and,
at label five, the appropriate child words identified by
the top quotient pair. Use the public orientation and logical
frequency map $J^{-T}$, then drop the appropriate top and
child pivots to form the addresses. The child ordering for
each top orientation is fixed, so the result is constant on
the physical $V_2$ cosets. For a queried orientation $I$,
$V_2\subseteq L_y^\perp$, and one quarter of the sum of
$F_{I,j}$ over $L_y^\perp$ is the mode-dependent savings.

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
At either form of label two, label three and label five, store each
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
For example $G$ is at most $3M$, $w$ is at most $M$, and
$2^{|S|}\le M$. The intermediate subset sums have absolute
value at most $3M^4$. Each addressed access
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
