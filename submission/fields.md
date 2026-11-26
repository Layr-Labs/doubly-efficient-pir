# Shared fields on fixed parity prefixes

For each offered packed component of physical width $p$,
use its first $K$ axes as a fixed prefix. For $b=2$ take $K=14$.
Let $P\subseteq\mathbb F_2^{14}$ be the three-dimensional
row space whose evaluation columns contain two of each
of the seven nonzero three-bit column types.
Every nonzero word of $P$ has weight eight, so
$D=\sum_{f\in P\setminus\{0\}}3^{-\operatorname{wt}f}=7/6561$.
Use $\kappa=10011/10000>1+D$ for this label.

For the full one-bit option take $K=12$ and column
multiplicities $(0,1,1,2,2,3,3)$ in type order.
The seven nonzero word weights in message order are
$(6,8,6,10,6,6,6)$, by summing the multiplicities
of types having odd dot product with each message.
Here $D=415/59049$ and use $\kappa_1=100703/100000>1+D$.

For labels $b=3,5$ take $K=13$ and the four-dimensional
parity space with columns of types 1 through 13, once each.
Among all fifteen types every nonzero word has weight eight.
Removing the two independent types 14 and 15 leaves weight
six for four messages, seven for eight and eight for three.
Thus $D=4/3^6+8/3^7+3/3^8=7/729$ and use
$\kappa_3=\kappa_5=100961/100000>1+D$.
Write $g$ for the dimension of the chosen parity space
and $W_b=e/2^g$ for the packed reply width per residue.

Require every prefix of a codeword to lie in $P^\perp$.
Before conditional expectation, draw the $d$ generator rows
independently uniform in $P^\perp$ on the prefix and uniformly
on the suffix. For nonzero $v$ its prefix is uniform in
$P^\perp$. Expanding
$\prod_i(3/2\pm(-1)^{c(v)_i}/2)$ leaves only words of $P$
on the prefix and the empty word on the suffix. Both
initial moment expectations are at most
$(1+D)(2^d-1)(3/2)^p$.

Use a fixed systematic parameterization of $P^\perp$ by
$K-g$ free positions, found by elimination.
Choose their $d$-bit generator columns and then the suffix
columns by exact conditional expectation. For each
candidate and every nonzero $v$, enumerate at most $2^{11}$
patterns of its remaining free prefix evaluations, then
multiply by the suffix expectation and already fixed
suffix weight. The free evaluations are independent fair
bits for a nonzero $v$. This costs
$2^{2d}\operatorname{poly}(p)$ bit work.
Minimize $A^-$ on a full component or $J_0A^-+A^+$
on a padded component. With padding put the hash rows
only on the suffix and leave the first $K$ positions
fixed in $J$. The sum of bad probabilities for the next
row at rank $j$ is at most $2^{j+K}A^+/M$ by the loss
of at most $K$ free dimensions. The guard
$2^{k-1+K}A^+<M$ suffices, and eventually holds by
the same exponent gap. The argument in balanced.md
constructs the required suffix hash. The block diagonal
map $J$ and the inverse-transpose frequency map fix all
prefix axes.

## Public orientation and shared fields

For a nonempty spectral reply scan the zero coordinates
of $y$ in the prefix in increasing order. Keep their
coordinate evaluations on $P$ exactly when they increase
rank. Let the resulting list $I$ have length $r\le g$.
Take those coordinate unit directions followed by the
canonical basis of the subspace of $P$ vanishing on
$I$. Every word of that latter subspace also vanishes
at all the prefix's zero coordinates of $y$, since their
evaluations are spanned by $I$. Hence each such word
$f$ satisfies $f\odot y=f$. Orthogonality to the code
prefixes gives $f\in L_y^\perp$. The unit directions
also lie there and are independent of the parity
directions vanishing on their positions.

Let $V_j$ span the first $j$ directions, for $2\le j\le g$.
The level-$j$ key is the selected unit list truncated
after at most $j$ places. A shorter list determines the
full parity kernel and its canonical basis. Thus any
top key with the same level-$j$ key shares the same
ordered $j$ directions and its complete field array.

For the two-bit layout the cumulative key counts are $A_2=99$ and $A_3=323$.
There are 14 singleton coordinate choices and
$4\binom72=84$ independent pairs. Among the
$\binom73=35$ triples of distinct types, exactly seven
sum to zero: an unordered pair determines the third,
and each such triple counts three pairs. Thus there
are $(35-7)\cdot8=224$ independent triples of coordinates.
Include the empty key and all lower ranks in the counts.
For the one-bit prefix there are 12 singletons,
58 pairs and 120 triples, giving $A_2=71$ and $A_3=191$.
For multiplicities $m_i$, the pair count is
$\sum_{i<j}m_i m_j$, and the triple count is
$\sum_{i<j<k,\ i+j+k\ne0}m_i m_j m_k$,
where the types are added in $\mathbb F_2^3$.
These sums evaluate to the stated counts.

For the thirteen-axis prefix the counts are
$A_2=92$, $A_3=356$, $A_4=796$. There are 13 singleton
positions and 78 pairs. Among all fifteen nonzero
four-bit types there are $15\cdot14\cdot12/6=420$
independent triples and $15\cdot14\cdot12\cdot8/24=840$
independent quadruples. Each fixed position occurs in
84 and 224 such subsets, respectively, by symmetry.
The two deleted independent types occur together in
12 triples and $12\cdot8/2=48$ quadruples. Hence the
retained counts are 264 triples and 440 quadruples.
Adding lower ranks including the empty key proves the totals.

Use a fixed pair of pivots for each level-two basis and add
the least independent coordinate evaluation for each
extension. Every coset has a pivot-zero representative.
A parent coset consists of two children ordered by the
extra pivot on their representatives. The initial pair
of pivot evaluations orders the four residues of a level-two
coset. Because pivots are chosen successively from each
fixed key basis, every parent reuses
its ordered child fields.

Encode four residues in one level-two radix-$Q$ integer.
Keep its low $k_2$ bits and pass the high quotient in an
alphabet of size $q_2=\lceil Q^4/2^{k_2}\rceil$.
At each further level $j$, combine the two ordered child
quotients as two radix-$q_{j-1}$ digits. At an intermediate
level keep the low $k_j$ bits and pass a quotient in the
alphabet $q_j=\lceil q_{j-1}^2/2^{k_j}\rceil$.
At the top store the full pair in $k_g$ bits.
The exact parameters are
\[
\begin{array}{c|c|c|c|c|c|c|c}
 b & g & k_2 & q_2 & k_3 & q_3 & k_4 & e \\ \hline
1 & 3 & 3 &11 &7 & - & - & 13\\
2 & 3 & 7 & 5 &5 & - & - & 19\\
3 & 4 & 9 &13 &4 &11 & 7 & 51\\
5 & 4 &15 &37 &7 &11 & 7 & 81 .
\end{array}
\]
Here $e=\sum_{j=2}^g 2^{g-j}k_j$ and
$2^{e-1}<Q^{2^g}<2^e$ by integer powers.
Each queried top coset emits its fixed ordered tree of fields.
The client decodes downward, recovering every quotient and
then each level-two radix integer and its four exact residues.
Use the guard $p-d\ge g$. Enumerate top cosets by a
complement to $V_g$ in $L_y^\perp$, with Gray updates of
the representatives. The map $J^{-T}$ fixes all these
prefix directions. Drop each field's pivot positions
and multiply by its public fixed stride. Address work
is $O(p)$ per field, and the reply is $W_b2^{p-d}$ bits.

The exact spectral upper per physical record is
$\sum_{j=2}^g A_j k_j/2^j$. This is $1763/8$, $3001/8$,
$2933/4$ and $4019/4$ bits in increasing label order.
The same packed setup as setup.md computes a
temporary logical Walsh array. To pack each key,
scan it in addressed words of $\Theta(p)$ bits.
Eventually the power-of-two residue count per
word is at least $2^{14}\ge 2^K$, so it is a union of
whole low-prefix cubes. Read each word and use
a local bank with $O(\log p)$-bit addresses to
form the fields on its constant-size prefix cubes.
Write their successive suffix groups in packed
global transfers of $O(p)$ bits, with an exact final
partial write. This costs $O(M\log p)$ per key
and there are a fixed number of keys.
For a component below $\sqrt n$, or bounded physical
width where full prefix cubes do not fit in a word,
materialize the fields directly at $O(s\ell)$ cost
with explicit addresses. Small components sum to
$O(\sqrt n)$ bits. These charges preserve the
joint setup bound, and the temporary logical array
is released after all selected fields are built.
