# Bounded terminal selector

For a terminal interval of length \(0\le l<768\), use the
plan listed for this length in terminal-plans.txt when
allowed by the root test below. The finite
table is a public part of the protocol. Its entries specify
code parameters and resource bounds, with no database data
or state. Each entry is checked by the formulas below and by
the integer replay in arithmetic-certificates.md. The menu
and comparison describe how the listed plans were obtained.

A candidate has probe bill \(T_0\), reply bill \(D_0\), and
mask width \(k\) per server. Its standalone communication is \(D_0+2k\).
The comparison order is
\((\max(T_0,D_0+2k),T_0,D_0,k)\), then the order of the
five constructions below, then the height if applicable.
Further ties resolve by the smaller sum of both stored lengths,
then the smaller role-zero length, then enumeration order.
Every candidate answers all its parts for every query. All
addresses, packet sizes, and boundaries are public functions
of the length and the local mask.

## Candidates with at most two mask bits

**Literal.** Store and send all \(l\) bits on role zero,
with \(T_0=D_0=l\) and \(k=0\).

**Binary row and column.** Write \(l=4b+s\) with \(b\ge1\)
and \(0\le s<4\). Role zero stores the original two-by-two table
of \(b\)-bit words and the \(s\) literals. Role one stores its two
column XORs, with state at most \(4b\). Use uniform one-bit \(x\)
and, for a table target in row \(r\), column \(c\), send
\(y=x+1+r+c\) over \(\mathbb F_2\). For literals send \(y=x\).
Zero reads and returns row \(x\) and the literals. One reads
and returns column XOR \(y\). Use the raw word when \(x=r\);
otherwise \(y=c\) and adding that parity to the raw word in
column \(c\) gives the requested word. Here \(T_0=D_0=3b+s\)
and \(k=1\).

**Six binary words.** Write \(l=6b+s\), \(b\ge1\) and
\(0\le s<6\). Role zero stores the six raw words and the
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

**Four chirped words.** Write \(l=4+4b+s\) with \(b\ge2\)
and \(0\le s<4\). Assign the first two literals and the final
\(s\) literals to zero and the next two literals to one.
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
States are \(l,l-s\).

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
The bills are \(T_0=2b+8+s\), \(D_0=2b+6+s\), \(k=2\).

## Sixty-four chirped words

At height \(h=4,5,6\) use label length \(J_h=17,11,6\),
respectively. Take \(l=a_0+a_1+64b+s\) with \(b\ge h\).
Use the best candidate among the preceding four kinds for the
suffix of length \(s\), with the stated comparison order.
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

### Candidate selection and state budget

First find the minimum among all preceding four kinds. For
\(l\ge396\) include the height-six candidate at
\(b=\lfloor(l-12)/64\rfloor\) and \(a_0=a_1=6\) in that
minimum. For \(290\le l<342\) use the height-four candidate
with \(b=4\), \(a_0=a_1=17\) instead. For \(342\le l<396\)
use the height-five candidate with \(b=5\), \(a_0=a_1=11\)
instead. Call the resulting plan the baseline. The two fixed
baseline intervals improve on every preceding shallow plan:
its minimum is the four-chirped candidate there. That
candidate costs at most \((l+19)/2\) in the maximum of
probes and standalone communication, less than the other
shallow candidates at those sizes. Its probes, reply, and
standalone communication are at least \(l/2+6,l/2+4,l/2+8\).
The fixed height-four bills are \(130+T_s,110+D_s,122+D_s\)
and the height-five bills \(124+T_s,112+D_s,124+D_s\).
Substitute \(l=290+s\) or \(342+s\) and bound both
\(T_s,D_s\) by \(s\) for \(s<12\) or \((s+19)/2\)
otherwise. This verifies fixed-baseline dominance.

Let \(E_L,E_R,E_\Sigma\) be the integer floors of
\(l\) times \(3215/1048576,76519043/7433432064\) and
\(296929/28713044\), respectively. These tighter rates
determine the terminal choices. For each height \(h\), set
\[
 a_0=\max(0,J_h-E_R),\qquad a_1=\max(0,J_h-E_L),
\]
and add \(\max(0,2J_h-a_0-a_1-E_\Sigma)\) to \(a_0\).
Enumerate integers \(b=h,\ldots,\lfloor(l-a_0-a_1)/64\rfloor\).
Each trial has a nonnegative suffix and uses the lowest
suffix mask bits of its six-bit word. Keep a trial only if
its probe bill, reply bill and standalone communication
are each at most the corresponding baseline bill. Choose
the minimum among the baseline and all kept trials. In the
case of a suffix or literal target, the usual terminal
permutation is applied on the suffix's low bits or taken
to be the identity, respectively. For prefix recovery use
the public boundary \(a_0\) to locate the role and its local
literal position.

Each suffix occupies at most \(s\) bits per role because it
uses a shallow candidate. Thus the trial's left excess over
\(l\) is at most \(J_h-a_1\), right at most \(J_h-a_0\),
and aggregate at most \(2J_h-a_0-a_1\).
The literal counts make these at most \(E_L,E_R,E_\Sigma\)
respectively. The baseline already has no positive excess.
These are fixed-length bit allocations depending only on
the physical interval length.

## Uniform charges and masks

All specified right mask maps are permutations of the left
mask on the applicable bits. Extend a terminal target's
permutation to a surrounding root mask by keeping all other
bits fixed. Nonterminal targets use the usual root XOR shift;
terminal candidates then answer based only on their local
low mask bits. Queries have the requisite uniform marginals.

The baseline bounds, and hence the selected bounds, are
\(T_0,D_0+2k\le l\), by the literal candidate and the
fixed-interval dominance. For \(l\ge12\), the
four-chirped baseline and that dominance also give
\(\max(T_0,D_0+2k)\le(l+19)/2\).
Thus for \(385\le l<768\) the bound is at most \(21l/40\).
Set \(c=37621499/10^7\); the integer comparisons
\[
 384^{138}10^{7\cdot665}<37621499^{665},\qquad
 767^{138}(21\cdot10^7)^{665}<(40\cdot37621499)^{665}
\]
and \(\theta>527/665\) prove \(T_0,D_0+2k\le c l^\theta\)
for every positive terminal length. Within a larger query
only \(D_0\) counts against the terminal potential because
the root upload is counted once. The terminal state excesses
meet the three tighter floors used by the terminal selector.

## Additional finite choices with four or sixteen words

Use the final choice in this section for the actual terminal reply.
Call the result of the preceding construction the baseline. Keep its
resources and bit layout when it is selected.

For a length \(m\), define the extended shallow selector as follows.
Start with the best original shallow plan at that length. Also
try the original four-chirped plan with its two-bit labels and
literal counts obtained from the same rate-floor rule above,
now using \(J_h=2\) and \(m\) as the length. Set
\(b=\lfloor(m-a_0-a_1)/4\rfloor\) and
\(s=m-a_0-a_1-4b\), requiring \(b\ge2\).
The literal prefixes are consecutive, first role zero's \(a_0\)
and then role one's \(a_1\). All \(s\) trailing literals
stay on zero. The main digits and algebra are exactly those
of the four-chirped plan. The separate states are
\(4b+2+a_0+s\) and \(4b+2+a_1\). The probe and reply
bills are \(2b+4+a_0+a_1+s\) and
\(2b+2+a_0+a_1+s\); each query mask still has two bits.
If each of the probe, reply and standalone communication
bills is at most that of the original shallow choice, include
this trial in the minimum. This defines the extended shallow
plan for any length below 768.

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

For the sixteen-word plan at length \(l\), compute the
literal counts by the rate-floor rule with \(J_h=4\).
Try \(b=4,\ldots,\lfloor(l-a_0-a_1)/16\rfloor\) and put
\(s=l-a_0-a_1-16b\). Use the extended shallow selector for
the suffix of length \(s\), with state lengths \(S_0,S_1\)
and bills \(T_s,D_s\). Compute
\[
\begin{aligned}
 T_0&=7b+8+a_0+a_1+T_s,\quad
 D_0=7b+4+a_0+a_1+D_s,\quad k=4,\\
 S'_0&=16b+4+a_0+S_0,\quad
 S'_1=16b+4+a_1+S_1 .
\end{aligned}
\]
Accept only if \(S'_0,S'_1,S'_0+S'_1\) satisfy the exact
three rate floors for length \(l\). This check also accounts
for any positive suffix excess. Consider the extended shallow
plan at length \(l\) and every accepted sixteen-word trial.
Keep only candidates whose probe, reply and standalone
communication bills are each no greater than the baseline's.
Choose the minimum among these and the baseline with the
preceding comparison order, placing the sixteen-word choice
after the sixty-four-word choice for ties. All sizes are
bounded, all choices depend on the physical length alone,
and all local and aggregate work bounds for terminals follow.

At length 194 also try the sixteen-word choice with
\(a_0=2,a_1=4,b=11\) and its twelve-bit row-and-column suffix.
That suffix stores three bits in each of two right column
XORs, for six bits on the right, and its left state is twelve
bits. It has probe and reply bills nine and a one-bit mask
embedded in the four-bit root mask. The complete trial has
left and right state lengths 194 and 190, probe bill 100,
reply bill 96, and four-bit masks. It meets all three tighter
floors. Compare it with the same baseline and tie order
as the other sixteen-word candidates.

## Exact prefix funding using the suffix's actual state

Use the terminal choice above as the baseline, with its probe, reply,
standalone communication and state bills. Also consider the following
finite menu. Every new choice uses exactly the same local masks,
addresses, stored field rules and reconstruction as the corresponding
choice above. Its trial parameters depend only on the interval length.

For a shallow interval of length s, try the literal plan and the
row and six-word plans for every positive whole-word width that
fits. All trailing literals stay on role zero. Use two right words
for a row plan, so its right state is exactly 2b and left state is
s. The six-word plan has right state 6b and left state s.
For the four-word plan try each literal prefix size a0,a1 in
{0,1,2}, each fitting digit width b≥2, and assign remaining
literals to role zero. The original four-word coding and its
two-bit ordinal on each role work at these prefix sizes; the
total bills and states given above account for every actual bit.
When listing shallow trials discard dominated five-tuples
of probes, reply bits, mask width and separate state lengths.
For equal five-tuples retain the first trial in the selector's
comparison order.

Try each shallow plan on the full interval. For the sixteen-word
and sixty-four-word constructions use the respective minimum
digit width b and tag length J in the preceding sections.
Try all fitting b, and let the total literal prefix length m range
from zero to min(2J,l−wb), where w is sixteen or sixty-four.
Use any shallow trial at suffix length s=l−wb−m. Its mask is
embedded in the low bits of the outer mask. The prefix split
a0+a1=m has 0≤a0,a1≤J. Charge its actual states

    S0=wb+J+a0+S0_suffix,   S1=wb+J+a1+S1_suffix.

Keep each choice only when these separate states and their sum
fit the three rate floors of the whole length. Its probe and
reply bills add the same outer rank bills, the m prefix bits
and the suffix's own bills. The standalone communication adds
the two outer masks. Thus the witness may use less prefix
funding by counting the credit from a suffix's actual state.

Among these candidates only add layouts which are componentwise
no larger than the baseline in probes, reply bits and standalone
communication. Choose by the established deterministic comparison.
All intervals preserve the joint growing bounds, including the
existing exact finite/terminal potential comparison. Enumeration
is bounded by an absolute number because l<768, so it contributes
bounded uniform work. The selected protocols still depend only on
public interval length and retain the original exact mask privacy.

## Composed six-word suffixes and role exchange

Use the entire preceding selector as a baseline. Add two ways to
replace the literals of a six-word shallow trial, while retaining the
six raw main words and their two-bit query convention.

For a four- or five-bit suffix, use one binary row-and-column block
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

For the extended selector form the union of the (undominated)
preceding shallow menu and the two composed forms. Add the
exchanged variants for choices with different state lengths and
discard dominated five-tuples again. Before each such discard,
compare by the sum of the five entries and then by the
candidate comparison order, sorting stably. In the comparison
order the exchanged marker takes the position of height for
shallow plans, with the unexchanged choice first. Use this
shallow menu for the full interval and for the suffix trials
inside the same funded outer enumeration. Check each actual
state and the aggregate against the same rate floors, and retain
the preceding selector's outcome as an available trial. Compare
to that outcome componentwise in probes, replies, and standalone
communication before taking the least choice. The exact finite
check also verifies the aggregate floor with one extra bit and the
growing aggregate coefficient. The extra maps, setup additions,
and probes for repair all have bounded work because the search
and every field length are bounded absolutely.

Baseline terminal envelope check. Index the selected bills by
\(T_l,D_l,k_l\). For every integer \(1\le l<768\), the
enumeration gives the integer comparisons
\[
 T_l^{665}338^{527}\le160^{665}l^{527},
 \qquad (D_l+2k_l)^{665}23^{527}\le20^{665}l^{527}.
\]
One way to replay the finite arithmetic is to loop over \(l\)
in increasing order, initialize the choice to the exact prefix-funded
selector above, and evaluate the displayed integer bills
and floor filters for each shallow and funded outer trial.
For an outer trial with a fixed total prefix \(m\), its allowed
\(a_0\) form the intersection of \([0,J]\), \([m-J,m]\),
and the two role state inequalities. Test the aggregate
inequality and use the least allowed \(a_0\), which is the
state tie break. Compare each retained candidate's resource
tuple to the current choice. Compare the selected probe and
standalone communication by the two displayed integer
products. Equality is attained in the first comparison at
\(l=338\) and in the second at \(l=23\).
Finally,
\[
 (160\cdot10^5)^{665}<158490^{665}338^{527},
 \qquad(20\cdot10^5)^{665}<166682^{665}23^{527}.
\]
Together with \(527/665<\theta\), these give the two
stated terminal bounds. The same enumeration checks
\(S_0+S_1\le2l+1+\lfloor38390723l/3716716032\rfloor\)
on every terminal length, including zero.

## Fixed funding for the single terminal interval

The selector above supplies the baseline. Keep its chosen plan
as a trial. Use the same final shallow menu, including role
exchange and the composed suffixes, and rerun the funded outer
enumeration. The enlarged local budgets for length \(l\) are
\[
 \begin{aligned}
 S_0&\le l+1+\lfloor 3215l/1048576\rfloor,\\
 S_1&\le l+1+\lfloor 158563l/14505984\rfloor,\\
 S_0+S_1&\le2l+2+\lfloor79715l/7252992\rfloor.
 \end{aligned}
\]
Check each actual state, including labels, literals and the
actual suffix state. For each outer trial use the least feasible
role-zero prefix split, as in the preceding enumeration.
Retain only trials which improve or equal all three baseline
bills for probes, replies and standalone communication, and
choose by the same comparison order.

At length 23 also try the four-word chirp at digit width five
with one preceding literal bit on role zero and two on role
one. There is no trailing suffix. The unchanged chirp code
stores 23 and 24 bits on the two roles, sends 15 reply bits and
uses two mask bits per role. The total probe bill is 17 bits.
This exception improves reply bits and standalone communication
from 16 and 20 to 15 and 19. Its one higher probe is covered
by the new uniform terminal probe coefficient. The choice
between this layout and the other retained trials uses the same
ordered bills. The literal and main-target mask permutations,
rank decoding and charged probe formulas are those of the
existing four-word chirp.

For the selected bills compute the maxima against
\(l^{527/665}\) by the same integer power comparison as above.
The two attained arithmetic witnesses are
\(T_{336}=158\) and \(D_{19}+2k_{19}=17\).
For every positive terminal length,
\[
 T_l^{665}336^{527}\le 158^{665}l^{527},\qquad
 (D_l+2k_l)^{665}19^{527}\le 17^{665}l^{527}.
\]
Finally the exact power comparisons
\[
 (158\cdot10^5)^{665}<157247^{665}336^{527},\qquad
 (17\cdot10^5)^{665}<164840^{665}19^{527}
\]
give the two stated terminal coefficients. For an empty terminal
interval use the zero-bill empty plan. Only one terminal interval can occur. The root-level
test below specifies when to use a different admissible plan.

## Root storage test for the terminal allowance

Line $n+1$ of terminal-plans.txt gives the plan for length $n$,
with a period between successive components. Each component has
its mode letter and then the five integers $b,s,h,a_0,a_1$ in
base 62 (digits, uppercase, lowercase), of widths 2,2,1,1,1.
Right-pad the component's fields with zero digits to width seven.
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
Compute the head list and each integer state length first,
using the public chart and its fixed encoded field widths.
Compute the terminal size as usual. If all three budgets
admit the listed funded plan, use that plan.

For a growing root that cannot fund the listed plan, use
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
and the 2.13379 leaf bound used in the two-level proof.
Its mask width is at most two. The root upload envelopes
continue to hold, and no constant allowance is needed
in the growing state theorem.

For each finite root group other than level seven and
width six, the existing real group alone leaves at least
one bit of rate slack on each role and two bits in the
aggregate, before rounding. The minimum such slacks
are \(22505/8192\), \(164045525/58082496\), and
\(82941173/29041248\) bits respectively, all at the real
896-bit group with seven bits of right excess. The finite
layout replay checks all 185 group inequalities. Later
heads and the funded terminal simply add their real rates,
and the first head's slack already pays the fixed allowance.
Thus these finite roots never need a fallback. Their
existing finite hull proof applies to the funded plans.

At level seven and width six the head state is 768 and
775 bits. The suffix length ranges from zero through 127.
The 16 rows in terminal-first-band-overrides.txt are
exactly the suffix lengths for which the funded terminal
fails at least one of the three root budgets. For
these lengths use the indicated plan instead. Each row contains decimal length, probes, replies, mask width and
the two state sizes, followed by a plan. Its decimal component
fields are comma-separated and its components are semicolon-separated.
Direct state comparisons
verify the root budgets and the finite probe and reply tests.
Adding the exact head bill 318 leaves a normalized coefficient
at most 177508 on denominator 100000 across these exceptions,
using \(527/665\). The maximizing witness is total length
893 and bill 387. This is below the global finite bound
2.13379. The generic funded hull inequalities remain valid
for all points that use the funded plan. All selectors
depend only on public length and state sizes fixed by
the layout, so the same mask and complete-view proofs apply.
