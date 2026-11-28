# Bounded terminal selector

For a terminal interval of length \(0\le l<768\), use the
candidate selector at the end of the sixty-four-word construction below.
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

Let \(E_L,E_R,E_\Sigma\) be the three integer floors of
the per-real-bit rates in analytic-six-width.md multiplied by
\(l\). For each height \(h\), set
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
Set \(c=37645000/10^7\); the integer comparisons
\[
 384^{138}10^{7\cdot665}<37645000^{665},\qquad
 767^{138}(21\cdot10^7)^{665}<(40\cdot37645000)^{665}
\]
and \(\theta>527/665\) prove \(T_0,D_0+2k\le c l^\theta\)
for every positive terminal length. Within a larger query
only \(D_0\) counts against the terminal potential because
the root upload is counted once. The terminal state excesses
meet the same rate floors as all the other real intervals.
