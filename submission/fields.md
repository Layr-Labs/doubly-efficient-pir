# Four-residue fields on a fixed two-dimensional prefix

This option uses only record widths $b=2,3$. For a sufficiently
large component of physical width $p$, use the first eight
coordinate axes as a fixed prefix. Let $P\subseteq\mathbb F_2^8$
be the two-dimensional row space whose evaluation columns
are two copies of type $1$, three of type $2$, and three
of type $3$, in integer order. Every nonzero word of $P$
has weight 5 or 6, with weights $5,5,6$. Thus
$D=\sum_{f\in P\setminus\{0\}}3^{-\operatorname{wt}f}
=7/729$. Use the strict factor $\kappa=100961/100000>1+D$.

Require every prefix of a codeword $c(v)$ to lie in
$P^\perp$. Before conditional expectation, draw the $d$
generator rows independently uniform in $P^\perp$ on
the prefix and uniformly on the suffix. For nonzero
$v$ its prefix is uniform in $P^\perp$.
Expanding $\prod_i(3/2\pm(-1)^{c(v)_i}/2)$,
only words of $P$ survive on the prefix and only
the empty word on the suffix. Consequently each
moment expectation is at most
$(1+D)(2^d-1)(3/2)^p$, for either sign.

Choose a fixed systematic linear parameterization of
$P^\perp$ by six free positions, found by elimination.
In the public conditional construction choose their
six $d$-bit generator columns and then the suffix
columns. For each candidate column and nonzero $v$
compute the conditional prefix expectation by
enumerating the at most $2^6$ choices of its remaining
free evaluations, then multiply by the common suffix
expectation and the fixed suffix weight already
assigned. The free evaluations are independent fair
bits for a fixed nonzero $v$. Each choice minimizes
$J_0 A^-+A^+$ as in balanced.md for padding, or only
$A^-$ on full components. This costs
$2^{2d}\operatorname{poly}(p)$ operations. The earlier
finite rank test applies. For a padded component put
all the high hash rows in the suffix and use an
identity block on the first eight coordinates.
The sum of initial bad probabilities at step $j$
is at most $2^{j+8}A^+/M$, since restricting to suffix
free coordinates can lose at most eight dimensions.
Require $2^{k-1+8}A^+<M$. This holds eventually
uniformly by the same exponent gap in balanced.md.
The row construction proves surjectivity on the
suffix free subspaces and hence on all of $E_v$.
The resulting $J$ is block diagonal and $J^{-T}$
fixes the prefix axes.

## Choose and store the two levels

On each nonempty Walsh reply, scan the zero positions
of $y$ in the first eight coordinates in order, keeping
their coordinate evaluations on $P$ precisely when
a new evaluation increases rank. Call the resulting
list $I$ of length $r\le2$. Use its coordinate units,
then a canonical basis of the subspace of $P$ vanishing
at all positions in $I$. Its members vanish on every
zero position of the prefix, since those evaluations
are spanned by $I$. Thus each such direction $f$ obeys
$f\odot y=f$. Orthogonality of code prefixes to $P$
then puts $f$ in $L_y^\perp$. The selected units lie
there as well and are independent of these parity
directions. Together they span a two-dimensional
space $V_2$. Let $V_1$ be its first ordered direction.
Its key is the first unit when $r\ge1$, and the
fixed first parity direction otherwise. The level-two
key is $I$. All choices are public and constant-size.

Use up to $A_1=9$ level-one keys and $A_2=30$
level-two keys: there are eight unit positions,
and the number of independent pairs is
$2\cdot3+2\cdot3+3\cdot3=21$.
Fix pivots for each key, adding a second independent
evaluation at level two. Every coset of a level
space has a unique pivot-zero representative. A
level-two coset has two level-one children, ordered
by the second pivot on their representatives. The
first direction orders the two leaves in each child.
These choices make every stored level-one child
array reusable by all larger keys with that first
direction. Use one field per coset and key.

For a child with two residues, store the low $k_1$
bits of their radix-$Q$ integer and pass the higher
quotient in an alphabet of size $q_1=\lceil Q^2/2^{k_1}\rceil$.
Use the top field of $k_2=\lceil\log_2 q_1^2\rceil$ bits
for the ordered pair of child quotients. The exact values are
\[
\begin{array}{c|c|c|c|c}
 b&k_1&q_1&k_2&e=2k_1+k_2\\ \hline
2&4&2&2&10\\
3&3&11&7&13 .
\end{array}
\]
Both $e$ are the exact entropy ceiling for four
residues, by integer powers of $Q$ and two.
The client decodes the two quotients and both
child pairs. The Walsh role reads and sends exactly
these three fields per queried coset of $V_2$.
The logical Walsh basis is the image of the physical
one under $J^{-T}$; it is unchanged on the two
prefix directions. Enumerate the top cosets by a
complement basis of $L_y^\perp$ modulo $V_2$,
update representatives by Gray XOR, and drop the
pivot bits to address the fields. Account for all
$O(p)$-bit addresses, fixed-width arithmetic and
signs. The reply bound is $(e/4)2^{p-d}$ bits,
using the guard $p-d\ge2$.

Persistent spectral state is
$M(A_1 k_1/2+A_2 k_2/4)$ bits: at most $33M$
when $b=2$ and $66M$ when $b=3$.
The natural logical Walsh array is temporary.
For each constant number of needed keys, sweep
the logical transform in addressed words of
$\Theta(p)$ bits. For large $p$ a word as in setup.md
contains whole low-prefix cubes, since that word's
residue count is a power of two growing with $p$.
Read each global word and form all fields on its
prefix cubes using its value in a local bank.
Fixed-size fields and cubes use $O(\log p)$-bit
local addresses. Concatenate the field bits by
suffix order and pivot-free low order into packed
global writes with charge $O(p)$ per word.
This takes $O(M\log p)$ bit work per key, including
the final partial transfer. All keys together have
this same order, and $M\log p=o(Mp/\log p)$.
For a component of size below $\sqrt n$, or a bounded
physical width where words do not yet contain full prefix
cubes, materialize the same fields directly with full
global addresses. A fixed number of operations per
constituent frequency costs $O(s\ell)$ there, with
$\ell=\lceil\log_2(n+1)\rceil$. The total true size
of small recursive and pure components is $O(\sqrt n)$
by their geometric size bounds. Thus every field packing
and its one logical transform fit the joint setup bound.
