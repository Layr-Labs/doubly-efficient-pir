# Simultaneous two-column repairs for finite codes

Also try each eligible conditional-expectation generator of
column-repair.md with its $h$, rank restrictions and dimensions.
Up to three strict exact-union improvements by replacing two distinct
columns. Minimize union size, then ordered positions, replacement
ordinals. Same legal columns and repeated-volume guard.
Retain one-column trial. Minimize joint certificate, earlier first.

## Count pairs using a table on two columns

Guarded census on $p-2$ columns (total/top two layers from
column-repair.md when available). Skip on overflow. Proper spans $R$
have counts $N_R$, codimension $r$, total $K=\sum_RN_R$.
Four choices give $4K$, subtract full completions by
$w_1,w_2$. Already full stays full, $r>2$ cannot complete.
For $r=1,2$ take ordered elimination basis $n_i$ of $R^\perp$,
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
The guard transform can use the deletion updates
in column-repair.md, with the same lookups.
The division is exact by the cube counts.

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
main exponent.

For the same $n=10^8$ layout, take $p=23,b=h=11,d=5$
and $c=4$. The sweep can replace positions $(0,21)$
from $(1,7)$ to $(7,19)$, changing $|E|$ from 81268
to 76918 with $A=86656$. The resulting component
bill is $11(76918+2^{18})+12\cdot2^{11}=3754258$,
giving 4336144 for the layout with unchanged states.
