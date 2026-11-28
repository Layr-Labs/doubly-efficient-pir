# Bounded terminal selector

For a terminal interval of length \(0\le l<768\) compute
the candidates below. A candidate has probe bill \(T_0\), reply
bill \(D_0\), and mask width \(k\) per server. Its standalone
bill is \(D_0+2k\). Minimize
\((\max(T_0,D_0+2k),T_0,D_0,k)\) lexicographically,
with final ties in the displayed order. In a surrounding protocol
use the lowest \(k\) bits of each root mask. Every candidate
stores at most \(l\) bits on each server and replies to all its
parts for every query. All addresses, packet sizes, and boundaries
are public functions of the length and the local mask.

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

Take \(l=12+64b+s\) with \(b\ge6\) and \(0\le s<64\).
Try this option when \(l\ge396\). Use the best preceding
candidate for the suffix of length \(s\), computed with its
own standalone tie order. Assign the first six literal bits
to zero and the next six to one. The remaining \(64b\) main
bits form digits \(D_i\) indexed by \(i=(u,z)\) in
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

Each spectrum omits the first absent value from the ordered
list \((-1-t,-1+t)_{t=1}^{32}\) reduced modulo \(2^b+1\).
The 64 residues are distinct since \(2^b+1\ge65\), and their
sum is \(-64\). Both spectra sum to \(64D_0\) since \(\phi(0)=1\),
so they cannot contain the whole list. Store the 64 ordered
alphabet ranks at \(b\) bits each and a six-bit ordinal for
the omitted value. Each role reads its eight ranks and the
ordinal. Send the eight ranks in public frequency order and
a four-bit count of those ranks at least the omitted residue
in canonical order. Their decoder increments precisely that
many largest ranks, with ties by frequency. Equal ranks have
equal increments, so the tie rule does not change residues.
This returns the selected canonical spectra to the decoder.

With suffix bills \(T_s,D_s\), the two funded main states
have \(64b+12\) bits each, including six literal inputs per
role. Add at most \(s\) bits per role for the suffix.
The total bill is \(T_0=16b+24+T_s\), \(D_0=16b+20+D_s\),
with \(k=6\). These charges include both rank ordinals,
all literal prefix reads and all suffix replies. Setup, encoding, decoding and replies use a bounded number
of local operations and addressed accesses because \(l<768\).
Each global access in a surrounding query still costs \(O(\ell)\)
addressed bit operations, including the address.

## Uniform charges and masks

All specified right mask maps are permutations of the left
mask on the applicable bits. Extend a terminal target's
permutation to a surrounding root mask by keeping all other
bits fixed. Nonterminal targets use the usual root XOR shift;
terminal candidates then answer based only on their local
low mask bits. Queries have the requisite uniform marginals.

By the literal candidate, \(T_0,D_0+2k\le l\).
For \(l\ge12\), the four-chirped candidate gives
\(\max(T_0,D_0+2k)\le(l+19)/2\) under the selector.
Thus for \(385\le l<768\) the bound is at most \(21l/40\).
Set \(c=37668557/10^7\); the integer comparisons
\[
 384^{138}10^{7\cdot665}<37668557^{665},\qquad
 767^{138}(21\cdot10^7)^{665}<(40\cdot37668557)^{665}
\]
and \(\theta>527/665\) prove \(T_0,D_0+2k\le c l^\theta\)
for every positive terminal length. Within a larger query
only \(D_0\) counts against the terminal potential because
the root upload is counted once. No terminal state incurs
positive excess over its real length.
