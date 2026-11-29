# Bounded terminal selector

For a terminal interval of length \(0\le l<768\), use the
plan listed for this length in terminal-plans.txt when
allowed by the root test below. The finite
table is a public part of the protocol. Its entries specify
code parameters and resource bounds, with no database data
or state. Each entry is checked by the formulas below and by
the integer replay in arithmetic-certificates.md.

A candidate has probe bill \(T_0\), reply bill \(D_0\), and
logical mask width \(k\) per server. Its standalone communication
is \(D_0+u_0\), where \(u_0=2k\) except for mode v with \(u_0=3\).
The comparison order is
\((\max(T_0,D_0+u_0),T_0,D_0,k)\), then the order of the
constructions below, then the height if applicable.
Further ties resolve by the smaller sum of both stored lengths,
then the smaller role-zero length, then enumeration order.
Every plan answers all its parts for every query. The plan and
packet sizes depend on length, while local addresses use the
received mask and any preceding local reads.

## Candidates with at most two mask bits

**Literal.** Store and send all \(l\) bits on role zero,
with \(T_0=D_0=l\) and \(k=0\).

**Asymmetric graph codes (mode v).** Use this mode only at lengths
10 and 11. Regard a linear form as an integer mask on \(n\) abstract
bits \(W\), partitioned into consecutive blocks \(A,B,Q\) of widths
\(3,3,n-6\). Role zero stores the six coordinate forms of \(A,B\).
For right label \(y\) and \(q\in\mathbb F_2^{n-6}\), write
\(G_y(q)=(P_y q,Q_y q,q)\), with the six arrays of 3-bit columns
in replay-terminal-hulls.py. Both maps at label zero are zero.
For a pair \(I\) of right labels, retain \(q\ne0\) when the
\(B\)-parts agree on \(I\) and the \(A\)-parts agree on its
complement. Take the common \(A,B\) parts together with \(q\) as
a target form. Scan increasing integer \(q\), then lexicographic
pairs, taking every form independent of those already taken.
The displayed replay obtains respectively ten and eleven forms.
The preprocessor solves the resulting invertible linear system
to make these target forms equal the database bits.

Sample a uniform right label \(y\). Role zero gets one bit
selecting its \(A\) forms if \(y\in I\) or its \(B\) forms otherwise.
Both marginals are uniform for every requested bit, since each
\(I\) has size two. Role one stores the linear forms in the
following arrays and reads the indexed forms (indices start at zero).

| Length | Stored forms | Read indices for labels 0, 1, 2, 3 |
|---|---|---|
|10|119,192,512,569,640,832,868,901,907,1011|2,5,1,4 / 3,5,8,1,9 / 3,6,0,7 / 2,6,9,0,4|
|11|117,192,256,261,266,318,768,772,832,941,1082,1088|1,6,8,11,2 / 0,6,9,10,3 / 1,7,8,11,5 / 0,7,9,10,4|

The read forms span all \(G_y(q)\) for that label. Role one
returns the \(n-6\) canonical forms using the ordinary coordinate
basis of \(q\); role zero returns three bits. Adding the selected
\(G_y(q)\) to the target form leaves only the block supplied by
role zero. Thus both lengths use at most eight probes, \(n-3\)
reply bits, and three standalone upload bits. The two states are
\(6,10\) and \(6,12\), respectively. The span and full database
replay checks 40960 and 90112 combinations of database, target
and right label.

When embedded use logical terminal width two. The low bit
of the left mask selects its block, and the high bit selects
the position in increasing order of the two compatible right
labels. Mapping these four logical left masks to right labels
is a target-dependent permutation. Role zero ignores the high
bit. Extending this permutation by unchanged higher root mask
bits preserves both uniform marginals. Only the final canonical pass may nest these entries.

**Binary row and column.** Write \(l=4b+s\) with \(b\ge1\)
and \(s\ge0\). Role zero stores the original two-by-two table
of \(b\)-bit words and the \(s\) literals. Role one stores its two
column XORs, with state \(2b\). Use uniform one-bit \(x\)
and, for a table target in row \(r\), column \(c\), send
\(y=x+1+r+c\) over \(\mathbb F_2\). For literals send \(y=x\).
Zero reads and returns row \(x\) and the literals. One reads
and returns column XOR \(y\). Use the raw word when \(x=r\);
otherwise \(y=c\) and adding that parity to the raw word in
column \(c\) gives the requested word. Here \(T_0=D_0=3b+s\)
and \(k=1\).

**Six binary words.** Write \(l=6b+s\), \(b\ge1\) and
\(s\ge0\). Role zero stores the six raw words and the
literals. Role one stores six XOR words from low-first masks
\((6,9,48,18,54,20)\) and no literals. Draw uniform two-bit
\(x\). Zero reads the two words in mask \((3,5,24,40)_x\)
and the literals. One reads the two XOR words with indices
given by \(((0,1),(1,2),(3,4),(5,4))_y\). For target word
\(i=0,\ldots,5\), set \(y\) to entry \(x\) in row \(i\) of
\[
(2,3,0,1),\ (1,0,2,3),\ (0,1,3,2),\ (0,1,2,3),\
(2,3,0,1),\ (3,2,1,0).
\]
For literal targets use \(y=x\). For the 24 table target and
mask pairs, the singleton target mask with returned raw indices
erased is either zero or the result of erasing those bits
from one of the two parity masks or their XOR. This is the
finite equality obtained by masking the four XOR combinations
of the indicated pair with the complement of the raw mask.
Use the matching parity combination and the indicated raw
words to recover the target. Both states are at most \(l\),
\(T_0=D_0=4b+s\), and \(k=2\).

**Four chirped words.** Write \(l=a_0+a_1+4b+s\) with
\(b\ge2\), \(s\ge0\) and \(0\le a_0,a_1\le2\).
Assign the first \(a_0\) literals and the final \(s\) literals
to zero, and the next \(a_1\) literals to one.
Treat the middle four \(b\)-bit digits as a vector \(D_i\)
indexed by \(\mathbb F_2^2\) in ordinal order. Use ring
\(\mathbb Z/(2^b+1)\), \(\chi_a(i)=(-1)^{a\cdot i}\),
\(\phi(a)=(-1)^{a_0a_1}\), and
\[
 F_a=\sum_i\chi_a(i)D_i,\qquad
 R_x=\tfrac14\sum_a\chi_a(x)\phi(a)F_a.
\]
One encodes \(F\) in widths \(b\) by removing the first absent
value in \((-2,0,-3,1)\) modulo the ring. If all four appeared,
their sum would be \(-4\), whereas \(\sum_a F_a=4D_0\)
with \(D_0\ne-1\). Zero similarly deletes the first absent
value in \((0,1,-1,-2)\) from \(R\). The chirp map \(D\mapsto R\)
is an involution since it is Walsh conjugation of sign
multiplication. Its inverse rows are the four translates of
\((1,1,1,-1)/2\). If all four candidates appeared in \(R\),
their sum would be \(-2\). The row negative at the zero entry
would give the forbidden digit \(-1\). Both candidate lists
are distinct for \(b\ge2\), and the omitted value's ordinal
takes two bits on each server. Store every remaining value
by its rank in the ascending alphabet with that value removed.
States are \(4b+2+a_0+s\) and \(4b+2+a_1\).

For target digit \(i\), send uniform \(x\) and \(y=x+i\)
over the binary square. For literal targets use \(y=x\).
The four signs \(\chi_y(a)\phi(a)\) have product \(-1\);
let \(\sigma_y\) be their majority and \(a_y\) their exception.
Zero reads \(R_x\)'s rank and its ordinal label. One reads
\(F_{a_y}\)'s rank and its label. Each reconstructs the
canonical \(b+1\)-bit residue before sending it along with all
literals assigned to that role. Fourier inversion gives
\[
 D_i=\sigma_y R_x+\tfrac12\chi_{a_y}(i)F_{a_y},
\]
because the signed weighted Walsh representation agrees
off the one exception and adds the missing coefficient there.
The bills are \(T_0=2b+4+a_0+a_1+s\), \(D_0=2b+2+a_0+a_1+s\), \(k=2\).

## Sixty-four chirped words

At height \(h=4,5,6\) use label length \(J_h=17,11,6\),
respectively. Take \(l=a_0+a_1+64b+s\) with \(b\ge h\).
Use the listed shallow plan for the suffix of length \(s\).
Its mask is embedded in the low bits of the six-bit mask.
Assign the first \(a_0\) literal bits to zero and the next
\(a_1\) to one. These literals precede the \(64b\) main bits.
The main bits form digits \(D_i\) indexed by \(i=(u,z)\) in
\(\mathbb F_2^3\times\mathbb F_2^3\), ordinal \(u+8z\).
Write \(J(u,z)=(z,u)\), \(\phi(u,z)=(-1)^{u\cdot z}\),
and \(\chi_j(i)=(-1)^{j\cdot i}\). Use the odd ring
\(\mathbb Z/(2^b+1)\) and unnormalized Walsh transforms.
The public table \(A=(0,1,3,6,7,4,5,2)\) satisfies
\((z+w)\cdot(A(z)+A(w))=1\) for the 28 unordered unequal
pairs. Set \(S=\{(A(z),z)\}\) and \(q=4\mathbf1_S\).
Walsh conjugation \(K\) of sign multiplication by \(\phi\)
has convolution kernel \(\phi/8\) since \(\widehat\phi=8\phi\).
After a partial Walsh transform in \(u\), this operator maps
\(\widetilde q(c,z)\) to \(\widetilde q(c,z+c)\).
Now \(\widetilde q(c,z)=4(-1)^{c\cdot A(z)}\);
the two terms sum to eight for \(c=0\) and zero otherwise.
This is the partial Walsh transform of the constant-one
vector, so \(q+Kq=1\). Its inverse Walsh transform \(f\)
therefore satisfies \(f(v)+\phi(v)f(v)=\mathbf1_{v=0}\).

Zero stores the spectrum \(F=\widehat D\) and one stores
\(G=\widehat{\phi D}\), encoded below. For a target \(i\)
use uniform six-bit \(r\) and right mask \(r+Ji\).
The two roles select the respective translates of \(S\).
Translating the identity for \(f\), using
\(\phi(v+i)=\phi(v)\phi(i)\chi_{Ji}(v)\), gives
\[
 D_i=\frac{\chi_r(i)}{16}\left(
 \sum_{s'\in S}\chi_{s'}(i)F_{r+s'}
 +\phi(i)\sum_{s'\in S}\chi_{s'}(i)G_{r+Ji+s'}\right).
\]
Literal targets use identical masks. Suffix targets use the
suffix candidate's right-mask permutation on the low bits
of the six-bit mask, retaining the other bits.

### Frequency groups and labels

At height four send a frequency \(f\) to group
\((\langle9,f\rangle,\langle2,f\rangle)\), using low-first
binary dot products and numeric order on the resulting labels.
The map has rank two, so each group has 16 fields.
At height five use the highest bit as group number, giving
two groups of 32. In each group choose the first value absent
from its spectrum among the \(2^h+1\) values \(0,\ldots,2^h\).
They are distinct in the odd modulus because \(b\ge h\).
Store the 64 canonical deletion ranks in frequency order
at \(b\) bits per frequency. Encode the labels in the fields below.

At height six, all fields belong to the same group.
Its spectrum omits the first absent value from the ordered
list \((-1-t,-1+t)_{t=1}^{32}\) modulo \(2^b+1\).
The residues are distinct and sum to \(-64\). Each spectrum
sums to \(64D_0\), since \(\phi(0)=1\), and \(D_0\ne-1\).
Thus the group has an absent value. Store the 64 deletion
ranks and the six-bit ordinal of the absent value.

### Height-four addressed label code

Represent the four labels in a fixed 17-bit field.
If no label equals 16, store leading bit zero and all four
labels as four-bit words in group order. If exactly one
equals 16, store leading bits one and zero, its two-bit group
number, and the three other four-bit labels in order.
If at least two equal 16, store leading bits one and one,
a four-bit membership mask, and all remaining labels as
four-bit words in order. In every case pad unused suffix
bits of the fixed field with zeros. The occupied lengths
are respectively 17, 16 and at most 14.

Only three of the four groups are selected for any mask
in this format. Read the first bit. In the no-16 case read
just the three selected four-bit labels, for 13 probes.
In the exactly-one case read the second bit and the group
number, then at most three four-bit words, for at most 16
probes. In the last case read the second bit and membership
mask, then at most two four-bit words, for at most 14
probes. All these addresses follow from the decoded header
and the selected group indices. At height five the two
labels are base-33 digits in one 11-bit field. Read that
field and recover both labels. At height six the unique
ordinal is read in six bits.

### Selected replies and finite bills

Enumerating the eight graph points gives group occupancy
multisets \((0,2,2,4)\), \((4,4)\), and \((8)\) for the three
heights. Translation by the query mask only permutes these
groups. Each role reads the eight selected ranks. For each
nonempty group with \(g\) selected ranks, count the ranks
at least the absent value in canonical order. Send the eight
ranks in public frequency order, then the counts in group
order as mixed-radix digits of radices \(g+1\).
The products are \(45,25,9\), so their fixed widths
\(R_h\) are \(6,5,4\) bits. In each group the decoder
increments that many largest ranks, with ties by frequency.
Equal ranks require equal increments, so this recovers
exactly the selected canonical spectra.

The costs of reading the label fields are at most
\(A_h=16,11,6\), respectively. The main and literal state on
role \(r\) has \(64b+J_h+a_r\) bits before adding the suffix.
Let \(T_s,D_s\) denote the suffix bills. The complete bills are
\[
 T_0=16b+2A_h+a_0+a_1+T_s,\qquad
 D_0=16b+2R_h+a_0+a_1+D_s,\qquad k=6.
\]
Addressing uses a bounded number of operations per terminal
interval, each costing \(O(\ell)\) for global bit addresses.

## Uniform charges and masks

All specified right mask maps are permutations of the left
mask on the applicable bits. Extend a terminal target's
permutation to a surrounding root mask by keeping all other
bits fixed. Nonterminal targets use the usual root XOR shift;
terminal candidates then answer based only on their local
low mask bits. Queries have the requisite uniform marginals.

## Additional finite choices with four or sixteen words

The sixteen-word choice uses \(\mathbb F_2^2\times\mathbb
F_2^2\), written \(v=(u,z)\), ordinal \(u+4z\).
Write \(\psi(u,z)=(-1)^{u\cdot z}\), \(J(u,z)=(z,u)\),
and \(\chi_r(v)=(-1)^{r\cdot v}\).
For \(b\ge4\), work in the odd ring modulo \(2^b+1\).
Place the sixteen \(b\)-bit ordinary digits after the
two publicly sized literal prefixes. Store the spectra
\(F=\widehat D\) and \(G=\widehat{\psi D}\) on zero and one.
For a digit target \(i\), use a uniform four-bit word \(r\)
and right word \(r+Ji\). One selects the single frequency
equal to its received mask, and zero selects the frequencies
\(r+s\) for \(s\in A=\{5,7,10,11,13,14\}\).
The exact recovery identity is
\[
 D_i=\chi_r(i)\left[
  \frac18\sum_{s\in A}\chi_s(i)F_{r+s}
  +\frac14\psi(i)G_{r+Ji}\right].
\]
Indeed \(\widehat\psi=4\psi\) by summing the two-bit characters.
Let \(K\) be Walsh conjugation of multiplication by \(\psi\).
Its convolution kernel is \(\psi/4\), so \(K(4\mathbf1_0)=\psi\).
The coefficient functions \(1-\psi\) and \(4\mathbf1_0\) sum
to the constant-one function after applying \(K\) to the second.
The first has value two on \(A\) and zero elsewhere.
After inverse Walsh transformation the two terms reconstruct
the point mass at zero. Translate by \(i\), using
\(\psi(v+i)=\psi(v)\psi(i)\chi_{Ji}(v)\), and modulate by the
query character. The two surviving factors are \(2/16\)
and \(4/16\), giving the displayed formula. Literal targets
use identical masks. A suffix target uses the suffix's
permutation on the low bits of the four-bit mask. In every
case the marginal masks are uniform. Both roles always
include their fixed prefix literal replies and suffix parts.

The omitted tag in each entire spectrum is the first missing
residue in \((-1-t,-1+t)_{t=1}^{8}\), reduced modulo \(2^b+1\).
The sixteen distinct candidates sum to \(-16\), while either
spectrum sums to \(16D_0\ne-16\). Store canonical deletion
ranks in frequency order, \(b\) bits each, and the four-bit
ordinal. In response, each role reads its tag and just its
six or one selected ranks. It replies with the ranks in
numeric frequency order and the number of selected ranks at
least the omitted residue. The two counts cost three and one
bits. Increasing that many largest ranks decodes exactly
the canonical residues, by monotonicity of deletion ranking
and equality of increments for tied ranks.

Take the shallow suffix of length s from the listed plan, with
charges T_s,D_s and states S_0,S_1. The resulting bills are
\[
\begin{aligned}
 T_0&=7b+8+a_0+a_1+T_s,\quad
 D_0=7b+4+a_0+a_1+D_s,\quad k=4,\\
 S'_0&=16b+4+a_0+S_0,\quad
 S'_1=16b+4+a_1+S_1 .
\end{aligned}
\]

## Composed six-word suffixes and role exchange

In a six-word trial at any fitting digit width, its two-bit mask can cover
the following alternative small suffixes. For a four- or five-bit suffix, use one binary row-and-column block
with one-bit words and, at length five, one literal. Embed the row
mask in the low bit of the six-word mask. The suffix's own bill is
\(s-1\) probes and replies, with states \(s,2\). The full trial has
\(T_0=D_0=4b+s-1\) and states \(6b+s,6b+2\).

For a three-bit suffix \(U\), define two tables of XORs indexed by
the even masks \((0,3,5,6)\) and odd masks \((1,2,4,7)\).
The entry for a mask is its binary dot product with \(U\).
The first table omits index zero since its answer is a public zero.
The two suffix states therefore have lengths three and four.
Each role replies with one bit. For suffix target \(i\), if the
left mask indexes \(e\), the right mask indexes \(e+2^i\),
where addition is bitwise XOR. This permutes the four indices and
the two returned bits XOR to \(U_i\). In addition to storing all
six main parity words, try omitting bit zero of parity word four.
The stored parity words zero and two XOR to word four because
their masks are 6 and 48 and the latter word's mask is 54.
Whenever word four is queried, recover its missing bit by reading
bit zero of words zero and two. This exchanges one read for two,
leaving the reply bill unchanged. For omission flag \(d=0,1\),
the six-word trial has \(4b+2+d\) probes, \(4b+2\) reply bits,
and states \(6b+3,6b+4-d\).

Here the full mask is drawn uniformly with two bits. For a main
target use the six-word permutation on the complete mask and
ignore the suffix answers. For a row or three-bit suffix target
use its indicated permutation on the relevant low bits, leaving
the other bits fixed. For a literal use the identity. The other
part's answers are sent with its ordinary length and layout for
each local mask. Thus a mask always selects the same local
answers independently of which part is targeted.

For every shallow choice also allow the two roles to exchange
their states and reply algorithms. If the original target-specific
permutation is \(\pi\), the exchanged choice samples a uniform
new role-zero mask \(y\) and sends \(\pi^{-1}(y)\) to role one.
For reconstruction reorder the two labeled replies as in the
original plan. The bills and mask width are unchanged and the
two actual state lengths are transposed. In an outer root this
inverse is applied to the embedded low bits when the suffix is
targeted, leaving all other bits fixed. If the suffix is idle, its
same local address and reply rules are used on the received masks.

## Fixed funding for the single terminal interval

For the plan listed at actual length \(l\), the probe, reply
and state charges follow from the formulas above. The exact
terminal replay checks the three budgets
\[
 \begin{aligned}
 S_0&\le l+1+\lfloor 3215l/1048576\rfloor,\\
 S_1&\le l+1+\lfloor 158563l/14505984\rfloor,\\
 S_0+S_1&\le2l+2+\lfloor79715l/7252992\rfloor.
 \end{aligned}
\]
The replay evaluates all selected bills against \(l^{527/665}\).
The two attained arithmetic witnesses are
\(T_{328}=154\) and \(D_{19}+2k_{19}=17\). Here \(u_l=2k_l\) except at 10 and 11, where \(u_l=3\).
For every positive terminal length,
\[
 T_l^{665}328^{527}\le 154^{665}l^{527},\qquad
 (D_l+u_l)^{665}19^{527}\le 17^{665}l^{527}.
\]
Finally the exact power comparisons
\[
 (154\cdot10^5)^{665}<156221^{665}328^{527},\qquad
 (17\cdot10^5)^{665}<164840^{665}19^{527}
\]
give the two stated terminal coefficients. For an empty terminal
interval use the zero-bill empty plan. Only one terminal interval can occur. The root-level
test below specifies when to use a different admissible plan.

## Asymmetric sentinel layout for 64 five-bit words

The mode u keeps the 64-word chirp, the same input ordering,
the identical two six-bit masks and height-five rank compression
on role one. Role zero stores its 64 residues modulo 33 in
four independent groups numbered by
`dot(2,f)+2 dot(9,f)`, using the binary frequency label f.
For h from zero through four, h counts the 81-bit groups
starting at zero. The other groups each use 82 bits.
In sentinel-layouts.txt the row for h records this h, the
full table size, the maximum number of metadata bits read
on one mask, and the local position of each frequency from
0 through 63 in order, as hexadecimal digits. Each group
has exactly 16 positions. The component parameters b,s,h,a0,a1
have b=5, s=0, and a0,a1 assign the consecutive literal prefixes.

Within each group call the residue 32 a sentinel and write k
for the number of sentinel positions. Encode the positions
in one of the mode prefixes below. The table gives the prefix
followed by the support code before the ordinary payload.
In every mode, store only the ordinary values as consecutive
five-bit words in local position order. Pad each fixed group
length with zeros. A subset rank is its zero-based lexicographic
position among the subsets of the indicated cardinality.

| Width | k | Prefix | Support code |
|---:|:---|:---|:---|
| 82 | 0 | 00 | none |
| 82 | 1 | 010 | one four-bit position |
| 82 | 2 | 011 | seven-bit subset rank |
| 82 | 3 through 16 | 1 | 16-bit positional bitmap |
| 81 | 0 | 0 | none |
| 81 | 1 | 10 | one four-bit position |
| 81 | 2 | 1100 | seven-bit subset rank |
| 81 | 3 | 1101 | ten-bit subset rank |
| 81 | 4 through 16 | 111 | 16-bit positional bitmap |

All fixed widths follow by adding the header, support width and
five times 16 minus k. To answer a query, use the ordinary
graph translate and finish identifying its selected positions
before reading. For an active group read the prefix and, in a
sparse mode, the complete support code. In a bitmap mode read
only the bits through the last selected local position. A
sentinel can be replied from the metadata alone. For any other
selected position subtract its number of earlier sentinels and
read the corresponding five-bit payload word. The payload base
uses the full header and support widths, even when part of the
bitmap was skipped. Thus the addresses and reconstructible
literal residues are exact for all contents of the table.

For selected positions with highest zero-based position j,
group metadata cost is at most max(10,2+j) in an 82-bit
group or max(14,4+j) in an 81-bit group. Sum over
the nonempty groups for each of the 64 masks. The replay
checks the exact maxima 42, 46, 47, 49 and 50 for h=0
through 4. In addition role zero reads at most 40 payload bits
and sends the eight canonical six-bit residues. Role one
reads 51 bits and sends 45 bits by the height-five rule.
The two state sizes are 328-h+a0 and 331+a1. Both bills
add a0+a1 for the ordinary literal prefix. The probe maximum
is bounded by 91 plus the metadata maximum plus the prefix
length. Replies have 93 plus the prefix length. Correctness
uses the same spectral identity. Both appended literal replies
are sent regardless of the target, with identical masks for
a literal target as before. Every local read is determined by
the mask and the stored words, so the original complete-view
privacy proof applies. All local handling has bounded size,
including prefix decoding and subset enumeration.



### A joint prefix with 323 spectral bits

In mode u with h=5, keep the same graph, grouping and right
state. Role zero instead encodes the four support types in one
public prefix code. A group's type records k=0,1,2,4 exactly,
one of three ranges of the lexicographic support rank for k=3,
or the dense case of at least five sentinels. The k=3 ranges
are 0 to 511, 512 to 543, and 544 to 559. Their local rank
widths are 9,5,4. For k=0,1,2,4 the widths are 0,4,7,11.
For the dense group use a 16-bit bitmap. After the support
field, retain the five-bit payloads of ordinary positions.
Sparse positions are in the h=0 order. A dense group uses
one of the two position strings in global-sentinel-orders.txt,
chosen by the entire type vector. Sparse orders remain fixed
when choosing a dense order.

For a type t let k_t be its minimum sentinel count and
b_t its support width. Write d_t=5k_t-b_t. Assign the
group a fixed field of 80-d_t bits, including the support,
and pad after its actual payload. Given the four types the
field bases follow from those lengths and the prefix length.
For each dense order and mask compute support probes as before,
reading a dense bitmap only through the highest requested
position, and skipping every empty group. Let m be the lesser
of the two worst-case support totals over masks. Choose the
first attaining order and let the prefix length be
min(3+sum_t d_t,50-m), with one term per group.
All 4096 type vectors have positive lengths. The exact
Kraft sum is 273056398129/274877906944, below one. Use
the canonical binary prefix code ordered by length and then
type tuple. This is fully public and of bounded size.
The replay derives both mask orders' maxima, all the lengths
and the Kraft sum directly from the two position tables.

The left table thus occupies at most 323 bits, padded to
exactly 323. It reads at most 50 prefix and support bits,
then at most 40 selected payload bits. It sends the same
canonical six-bit fields as the other sentinel layouts.
The mode uses identical reconstruction and mask arguments.
The setup and online work of constructing the public code
and handling its bounded fields are charged. This mode is
used only at lengths 329 and 330.

## Root storage test for the terminal allowance

Line \(n+1\) of terminal-plans.txt gives the plan for length \(n\).
Separate components by periods. A mode letter precedes \(b,s,h,a_0,a_1\)
in base 62, one digit each. If the letter is followed by a tilde
the widths are \(2,2,1,1,1\). Right-pad the fields with zeros.
The replay derives its separate state sizes and all bills from
these plan fields. For a standalone terminal interval
continue to use the selected funded plan and its stated
additive allowances. For every root input of length
\(n\ge768\), impose instead the three exact budgets
\[
 n+\lfloor Ln\rfloor,\qquad n+\lfloor Rn\rfloor,\qquad
 2n+\lfloor An\rfloor
\]
for role zero, role one and the sum. Here \(L,R,A\) are
the three growing rate fractions in analytic-six-width.md.
Compute all head states from the public chart and field widths. For a root with only
growing groups, use the listed plan if its states fit.
If that plan exceeds any root budget, use
the lowest probe bill among the literal, ordinary row and
column, and ordinary four-chirped-word candidates, breaking
ties in that order. For the row candidate use the greatest
fitting digit width with any trailing literals on role zero.
For the four-word candidate use two prefix literals per
role, the greatest fitting digit width, and the usual
trailing literals on role zero. Omit infeasible candidates.
Every one of these candidates has both states at most
the real terminal length. The aggregate at most twice
that length therefore fits as well: sum the previously
certified nonterminal state rates over the head lengths
and use monotonicity of the three floors.

Each fallback has reply bits at most its probe bill.
For length \(l\) up to 767 the selected probe bill is
bounded by the minimum of \(l\), \(3\lfloor l/4\rfloor+(l\bmod4)\)
when a row fits, and \(2b+8+s\) with \(l=4+4b+s\)
when the four-word choice fits. The complete integer
comparison of these quantities against \(l^{527/665}\)
attains its maximum at \(391\) probes
when \(l=767\). More precisely, every selected probe
bill \(P_l\) satisfies
\[
 P_l^{665}767^{527}\le391^{665}l^{527},
 \qquad (10^5\cdot391)^{665}<213379^{665}767^{527}.
\]
Thus a growing fallback meets both the global potentials
with a separate 2.13379 upper coefficient.
Its mask width is at most two. The root upload envelopes
continue to hold, and no constant allowance is needed
in the growing state theorem.

The first finite group funds four extra bits per role and eight
in aggregate for the terminal suffix, even after growing groups.
Use its usual order if those three margins hold before rounding.
Otherwise exchange its physical roles. The replay checks all 186
choices. Exchanged heads interpret the same two XOR masks in
reverse. The other groups contribute their certified rates.

For a finite suffix \(l=4b+s\), try the four-word chirp with \(b\ge2\)
and \(s\) trailing literals on role zero. Store all \(R,F\) values
canonically at width \(b+1\). Read one value per role and use the
same decoder. Both bills are \(2b+2+s\), the mask width is two,
and the state lengths are \(l+4,l+4-s\). Use it if its bills
are at most the ordinary plan's and one is smaller. This preserves
the root upload bound. For roots without a finite group,
use the preceding storage-tested rule as the initial plan.


For all roots of length at least 768, also try canonical versions of
the 16- and 64-word chirps. At \(l=mb+s\) use \(m=16,64\),
\(b\ge4\), and \(0\le s<m\). Store their two spectra in
\(b+1\)-bit fields. Use their existing query maps and decoder.
The tail of length \(s\) may use literals, row-and-column,
six words, or the canonical four-word chirp. Keep the usual
embedding of its mask in the low bits of the chirp mask.

The two servers read 6 and 1 residues for \(m=16\), or
8 each for \(m=64\), plus the tail. Each packs its \(g\)
residues as one radix-\((2^b+1)\) integer in \(gb+1\) bits:
\(17^8<2\cdot16^8\) gives the capacity. With \(j=7,16\)
the bills are \(j(b+1)\) probes and
\(jb+2\) replies, plus the tail. Each state includes
\(m(b+1)\) bits plus its own tail state. The mask width is four or six. Every growing group supplies
at least six primary mask coordinates.

Compute the actual root state sizes using the public head
list. Among alternatives fitting the three floors and weakly
improving both funded bills with at least one strict gain,
select by \((\max(T,D),T,D,k,S_0+S_1,S_0,m)\) then tail order.
If none qualify, use the funded plan. The original finite hull and growing bounds apply by dominance.

After this choice, try the same 64-word layout for \(1\le b\le3\).
Charge \(16(b+1)\) probes and twice the bit length of
\((2^b+1)^8-1\) replies before adding the tail. Keep the
same floor tests, dominance over the selected plan and tie order.
Next try both chirps zero-padded to the next full word grid,
without a tail. Use the exact radix packet bit lengths and the
same floors, dominance and order. Ignore targets in padding.

In a final pass try a full chirp of 16 or 64 words at any
positive word width followed by a tail. Its tail may use the
listed funded plan or any candidate from the three preceding
canonical passes on that smaller length. Require the tail mask
to fit inside the main chirp mask, using its low coordinates.
Add the two probe bills, the two reply bills and each role's
state sizes. Use the exact radix packet widths for the main
chirp, the same root floors, dominance and tie order, then
listed tail order. This uses bounded planning and packing work.
