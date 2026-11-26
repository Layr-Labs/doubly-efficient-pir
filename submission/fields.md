# Eight-residue fields on a fixed three-dimensional prefix

For each offered packed component of physical width $p$,
use its first $K$ axes as a fixed prefix. For $b=2,3,5$ take $K=14$.
Let $P\subseteq\mathbb F_2^{14}$ be the three-dimensional
row space whose evaluation columns contain two of each
of the seven nonzero three-bit column types.
Every nonzero word of $P$ has weight eight, so
$D=\sum_{f\in P\setminus\{0\}}3^{-\operatorname{wt}f}=7/6561$.
Use $\kappa=10011/10000>1+D$ for these three labels.

For the full one-bit option take $K=12$ and column
multiplicities $(0,1,1,2,2,3,3)$ in type order.
The seven nonzero word weights in message order are
$(6,8,6,10,6,6,6)$, by summing the multiplicities
of types having odd dot product with each message.
Here $D=415/59049$ and use $\kappa_1=100703/100000>1+D$.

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
$K-3$ free positions, found by elimination.
Choose their $d$-bit generator columns and then the suffix
columns by exact conditional expectation. For each
candidate and every nonzero $v$, enumerate at most $2^{11}$
patterns of its remaining free prefix evaluations, then
multiply by the suffix expectation and already fixed
suffix weight. The free evaluations are independent fair
bits for a nonzero $v$. This costs
$2^{2d}\operatorname{poly}(p)$ bit work.
Minimize $A^-$ on a full component or $J_0A^-+A^+$
on a padded component. Padding only uses fourteen-coordinate prefixes.
With padding put the hash rows
only on the suffix and leave the first fourteen positions
fixed in $J$. The sum of bad probabilities for the next
row at rank $j$ is at most $2^{j+14}A^+/M$ by the loss
of at most fourteen free dimensions. The guard
$2^{k-1+14}A^+<M$ suffices, and eventually holds by
the same exponent gap. The argument in balanced.md
constructs the required suffix hash. The block diagonal
map $J$ and the inverse-transpose frequency map fix all
prefix axes.

## Public orientation and shared fields

For a nonempty spectral reply scan the zero coordinates
of $y$ in the prefix in increasing order. Keep their
coordinate evaluations on $P$ exactly when they increase
rank. Let the resulting list $I$ have length $r\le3$.
Take those coordinate unit directions followed by the
canonical basis of the subspace of $P$ vanishing on
$I$. Every word of that latter subspace also vanishes
at all the prefix's zero coordinates of $y$, since their
evaluations are spanned by $I$. Hence each such word
$f$ satisfies $f\odot y=f$. Orthogonality to the code
prefixes gives $f\in L_y^\perp$. The unit directions
also lie there and are independent of the parity
directions vanishing on their positions.

Let $V_3$ span all three directions and $V_2$ the first
two. The level-three key is $I$. The level-two key
is its first two units, or its whole unit list if
shorter. The shorter list then determines exactly
which parity directions are used. Thus any top
key with the same level-two key shares the same
ordered pair and its complete child array.

The cumulative key counts are $A_2=99$ and $A_3=323$.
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

Use two fixed pivot positions for each level-two
basis, and add the least independent coordinate
evaluation when extending to level three. Represent
every coset by its pivot-zero representative.
Each level-three coset consists of two level-two
children, ordered by the value of their representatives
at the extra pivot. Within each child the dual basis
to the two fixed pivots orders its four residues.
This gives one field per coset and key at each level.

Encode each child radix-$Q$ integer in its low $k_2$
bits and a high quotient in alphabet
$q_2=\lceil Q^4/2^{k_2}\rceil$. The top $k_3$-bit
field encodes the two ordered quotient digits.
Use these exact integer parameters:
\[
\begin{array}{c|c|c|c|c}
 b&k_2&q_2&k_3&e=2k_2+k_3\\ \hline
1&3&11&7&13\\
2&7&5&5&19\\
3&12&2&2&26\\
5&18&5&5&41 .
\end{array}
\]
Here $k_3=\lceil\log_2 q_2^2\rceil$.
The exact entropy relation $2^{e-1}<Q^8<2^e$
holds by integer powers.
Read and send exactly the two child fields and
the top field per queried top coset, in a fixed
three-field order. The client splits the top
quotients and recovers the two radix integers and
all eight true residue values. Use the guard
$p-d\ge3$. The top cosets range over a complement
to $V_3$ in $L_y^\perp$, with Gray updates of the
pivot-zero representatives. The logical mapping
$J^{-T}$ acts identically on their prefix directions.
Dropping the public pivots and multiplying by the
fixed field stride gives all addresses in $O(p)$
work per field. The reply price is $(e/8)2^{p-d}$.

The exact spectral upper per physical record is
$A_2 k_2/4+A_3 k_3/8$. It is $1763/8$, $3001/8$, $1511/4$
and $5179/8$ bits in increasing label order.
The same packed setup as setup.md computes a
temporary logical Walsh array. To pack each key,
scan it in addressed words of $\Theta(p)$ bits.
Eventually the power-of-two residue count per
word is at least $2^{14}$, so it is a union of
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
