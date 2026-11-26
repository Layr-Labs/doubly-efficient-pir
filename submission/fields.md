# Four-residue fields on compact parity prefixes

Each label uses a two-dimensional parity space on the
first $K$ coordinate axes. Its columns are the indicated
multiplicities of nonzero types $1,2,3$, in order.
For each label the nonzero message weights, the resulting
$D=\sum_{f\in P\setminus\{0\}}3^{-\operatorname{wt}(f)}$,
and a strict rational factor $\kappa_b>1+D$ are
\[
\begin{array}{c|c|c|c|c|c}
 b & K & \text{multiplicities} & \text{weights} & D & \kappa_b\\ \hline
1,2\text{ full}&6 &(2,2,2)&(4,4,4)&1/27&103704/100000\\
2\text{ padded},3&7 &(2,2,3)&(5,5,4)&5/243&102058/100000\\
5&8 &(2,3,3)&(5,6,5)&7/729&100961/100000 .
\end{array}
\]
The weight for message $v$ is the sum of multiplicities
of types with odd dot product against $v$.
Write $g=2$ and $\kappa=\kappa_{2,\mathrm{full}}=\kappa_1$. The padded
two-bit label uses $\kappa_{2,\mathrm{padded}}=\kappa_3$. The effective packed reply width $W_b$, header $h_b$,\nand directory state width $\sigma_b$ are in omissions.md.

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
candidate and every nonzero $v$, enumerate at most $2^6$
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

Let $V_2$ be the span of the two directions. A key
for its top array is the list of selected zero-coordinate
units. Only independent lists of length zero, one or
two are needed. Positions of distinct types are independent.
For multiplicities $(m_1,m_2,m_3)$, the number of top keys is
$A_2=1+K+m_1m_2+m_1m_3+m_2m_3$.

Store just the following available child lines:
all coordinate unit lines at positions of type one
or two, and the line spanned by the fixed parity word
$f_3$ evaluated at message type three. It vanishes
on every type-three position and is one on all
positions of types one and two. Thus the number of
child keys is $A_1=m_1+m_2+1$. Every top has a child
in this list. With two selected units, their types
are distinct, so at least one is of type one or two.
With one selected unit outside type three, use that
unit. With one selected unit of type three, use $f_3$
from its vanishing parity kernel. With no selected
units, $V_2=P$ contains $f_3$. Choose the first available
line contained in the top in a fixed public order.

For a child line use its least nonzero pivot coordinate.
For a parent add the least coordinate evaluation
independent on $V_2$ of that pivot. Every coset has
a pivot-zero representative. A parent coset consists of
two child cosets ordered by the extra pivot on their
representatives. The child pivot value orders its two
residues. Thus a child line has one ordering and one
packed array shared across every top choosing it.

Encode two residues as a radix-$Q$ integer. Store
the low $k_1$ bits of each child and pass the high
quotient in an alphabet of size $q_1=\lceil Q^2/2^{k_1}\rceil$.
The top stores a codeword for the two ordered quotients in
$k_2$ bits, using omissions.md. A label-five child with its
last quotient recodes its low field as specified there. This
keeps the same fixed slot width and the same high quotient. Use the following exact widths:
\[
\begin{array}{c|c|c|c|c}
 \text{label} & k_1 & q_1 & k_2 & e\\ \hline
1&1&5&5&7\\
2\text{ padded}&2&7&6&10\\
2\text{ full}&0&25&10&10\\
3&2&21&9&13\\
5&7&9&7&21 .
\end{array}
\]
Here $k_2=\lceil\log_2 q_1^2\rceil$, $e=2k_1+k_2$
and $2^{e-1}<Q^4<2^e$ by integer powers.
Each queried top coset reads the top field and then any
nonempty child fields with the rules in omissions.md.
The full two-bit variant has no persistent low fields.
The client decodes the two quotient
digits and then both child pairs, recovering all four
exact residues. Use the guard $p-d\ge2$.
Enumerate top cosets by a complement to $V_2$ in
$L_y^\perp$ and Gray-update their representatives.
The map $J^{-T}$ fixes the prefix directions.
Dropping the public pivots and multiplying by the fixed
field stride gives $O(p)$ bit work per field address.
The reply length is at most $W_b2^{p-d}+h_b$ bits,
including the charged header for the common read strategy.

The state per physical record is $A_1k_1/2+A_2k_2/4+\sigma_b$.
The $(A_1,A_2)$ pairs are $(5,19),(5,24),(5,19),(5,24),(6,30)$
for label one, padded label two, full label two, label three
and label five, respectively. The corresponding widths are
$891/32,43,101/2,62,153/2$. The $\sigma_b M$ directory bits are generated
in omissions.md.
The same packed setup as setup.md computes a
temporary logical Walsh array. To pack each key,
scan it in addressed words of $\Theta(p)$ bits.
Eventually the power-of-two residue count per
word is at least $2^8\ge2^K$, so it is a union of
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
