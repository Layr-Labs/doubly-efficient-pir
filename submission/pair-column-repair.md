# Simultaneous two-column repairs for finite codes

Extend the finite repair menu of column-repair.md
with a second trial starting from each eligible
conditional-expectation generator. Use the same
block width $h$, rank restrictions and candidate
dimensions as there. Apply at most three sweeps
of strict exact-union improvement, now allowing
a replacement pair at two distinct positions.
Among improvements in one sweep take the least
exact union size, then the least ordered pair
of positions, then the least pair of replacement
ordinals in that position order. Replacement
choices and the repeated-volume guard are as in
the one-column trial. Leave the one-column trial
among the choices. Compare the new trials by the
same joint raw and spectral certificate, keeping
the earlier choice on a tie.

## Count pairs using a table on two columns

For two removed positions, compute the guarded
table of counts over proper spans of subsets of
the remaining $p-2$ columns. Use the same $2^{3d}$
entry cap, skipping this pair of positions if it
would be exceeded. Let $K$ be the sum of the
proper-span counts. For any such span $R$, let $N_R$
be its count and let $r$ be its codimension.
The initial four choices of the two removed
bits contribute $4K$. Subtract the choices
that complete a full span after insertion
of the two proposed columns $w_1,w_2$.
Spans already full before insertion remain full.
For $r>2$ no choice of two columns can complete
the span. For $r=1$ or $2$ choose a deterministic
ordered basis $n_1,\ldots,n_r$ of $R^\perp$
by elimination, and let
$m_j=(n_i\cdot w_j)_{i=1}^r$.

For codimension one, if $t$ of $m_1,m_2$ are
zero, exactly $2^t$ choices of the added bits
stay in the old hyperplane. The loss is
$L_1(m_1,m_2)=4-2^t$.
For codimension two, only the choice of both
columns can complete the span, and does so
precisely when $m_1,m_2$ are independent.
Thus $L_2$ is the corresponding zero-one
indicator. The exact distinct raw size is
\[
 |E_{w_1,w_2}|=4K-
     \sum_{R:\operatorname{codim}R\le2}N_R L_r(m_1,m_2).
\]
Every quantity here depends on the generator
and the proposed replacements alone.

In the constant-size space $\mathbb F_2^r\times
\mathbb F_2^r$ take the ordinary unnormalized
Walsh transform of $L_r$. Inversion expresses
each local loss as a sum of sign characters
with coefficients $2^{-2r}\widehat L_r(\alpha,\beta)$.
On the ambient pair $w_1,w_2$ these are
the characters of the pair of frequency
vectors $\sum_i\alpha_i n_i,\sum_i\beta_i n_i$.
Accumulate the weighted coefficients
$N_R 2^{4-2r}\widehat L_r(\alpha,\beta)$
into an integer table indexed by that pair
of frequency vectors. The scaling by sixteen
clears all denominators. One unnormalized
Walsh transform on the $2d$-bit table gives
sixteen times every total loss. Divide exactly
and subtract from $4K$. Filter the answers
by the column restrictions at the corresponding
two positions.

For the repeated-volume guard define $R_v$ as
in column-repair.md but on the remaining $p-2$
columns, with $R_0=0$. The two appended bits
multiply the witness volume by the product
of their respective factors.
Expanding those two factors gives
\[
 A_{w_1,w_2}
 =\frac{9\sum_v R_v+3\widehat R(w_1)
       +3\widehat R(w_2)+\widehat R(w_1+w_2)}4.
\]
One Walsh transform on $d$ bits and the table
lookups evaluate the guard for all pairs.
The numerator is divisible by four by its
derivation from integer cube volumes.

## Joint bills and a finite witness

Only the public generator changes in this
trial. The rank cutoffs and $A<M$ remain
enforced, so the reconstruction, uniform
mask marginals, full-rank and rank-drop
branches, exact state, and charged reply
format are the same as in column-repair.md.
The two-column table uses $2^{2d}$ entries
of $O(\ell)$ bits. Each span contributes at
most sixteen small Walsh terms. The
$2^{3d}$ cap on the proper-span table,
two Walsh transforms, addressed operations,
polynomially many position and shape trials,
and the fixed sweep count make the total
planning $2^{3d}\operatorname{poly}(\ell)$
per tested component. It is below the
main exponent. The spectral lower bill of
the finite family and eventual main selection
continue to hold.

In the same $n=10^8$ witness layout, keep
$p=23,b=h=11,d=5$ and $c=4$.
The original union size is 81268.
The sweep can choose column ordinals 0 and
21, initially 1 and 7, and replace them by
7 and 19 respectively. The first replacement
is in the allowed low span. The exact
resulting union size is 76918, with repeated
volume 86656. Thus its joint component
certificate is
\[
       11\cdot76918+11\cdot2^{18}
                   +12\cdot2^{11}=3754258 .
\]
Keeping the other components gives
a common certificate at most 4336144 bits
and the same state sizes. The certificate
compares with 4360720 from the one-column
layout at this length. Later strict union
improvements or other permitted component
choices can only lower this public upper bill.
