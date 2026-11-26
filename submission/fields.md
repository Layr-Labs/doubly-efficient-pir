# Shared fields on fixed parity prefixes

Each label uses a three-dimensional parity space on the
first $K$ coordinate axes. Its columns are the indicated
multiplicities of nonzero types $1$ through $7$, in order.
For each label the nonzero message weights, the resulting
$D=\sum_{f\ne0,\ f\in P}3^{-\operatorname{wt}(f)}$, and a
strict rational factor $\kappa_b>1+D$ are:
\[
\begin{array}{c|c|c|c|c|c}
 b & K & \text{multiplicities} & \text{weights} & D & \kappa_b\\ \hline
1&7 &(1,1,1,1,1,1,1)&(4,4,4,4,4,4,4)&7/81&108643/100000\\
2&8 &(1,1,1,1,1,1,2)&(5,5,4,5,4,4,5)&13/243&105350/100000\\
3&10&(1,1,1,1,2,2,2)&(6,6,6,7,5,5,5)&37/2187&101692/100000\\
5&9 &(1,1,1,1,1,2,2)&(5,6,5,6,5,4,5)&23/729&103156/100000 .
\end{array}
\]
The entry for message $v$ is the sum of multiplicities of
types with odd dot product against $v$, in order $1$
through $7$. Write $g=3$ and $W_b=e/8$ for the packed
reply width per residue, and $\kappa=\kappa_2$.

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
candidate and every nonzero $v$, enumerate at most $2^7$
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

Let $V_g$ be the span of the $g$ directions in this
proof. Its sorted list of vector labels specifies the
top orientation. The same list can be found from
its independent zero-coordinate set $I$ and parity
kernel, so orientations.md enumerates every possible
$V_g$ using only the constant prefix data.

For each top space the public portfolio chooses a
single level-two space $V_2\subset V_3$ by the deterministic
cover in orientations.md. The choice is attached to the
top subspace, independent of the query. The complete
catalog includes every possible top orientation.

For each level-two space, choose the lexicographically
first independent pair of coordinate evaluations.
For every parent add the least coordinate evaluation
that is independent on it of the already chosen pivots.
Every coset has a pivot-zero representative.
A parent coset consists of two children ordered by the
extra pivot on their representatives. The initial pair
of pivot evaluations orders the four residues of a level-two
coset. The nested choices depend only on the parent
space, so every parent reuses the same record format
and ordering for any shared child space.

Encode four residues in one level-two radix-$Q$ integer.
Keep its low $k_2$ bits and pass the high quotient in an
alphabet of size $q_2=\lceil Q^4/2^{k_2}\rceil$.
The top field combines the two ordered child quotients
as two radix-$q_2$ digits, in $k_3$ bits. The fixed widths are
\[
\begin{array}{c|c|c|c|c}
 b & k_2 & q_2 & k_3 & e \\ \hline
1&3 &11&7&13\\
2&7 & 5&5&19\\
3&12& 2&2&26\\
5&18& 5&5&41 .
\end{array}
\]
Here $e=2k_2+k_3$ and $2^{e-1}<Q^8<2^e$ by
integer powers. Each queried top coset emits both
child fields and the top field. The client decodes both
quotients, then the two radix integers to recover
all eight residues exactly. Use the guard $p-d\ge3$.
Enumerate top cosets by a complement to $V_3$ in
$L_y^\perp$, with Gray updates of their representatives.
The map $J^{-T}$ fixes the prefix directions.
Dropping the public pivots and multiplying by the
fixed field strides gives $O(p)$ work per field.
The reply length is $W_b2^{p-d}$ bits.

The exact spectral upper per physical record is
$A_2 k_2/4+A_3 k_3/8$. The cover counts in
orientations.md give $507/8$, $337/4$, $233/2$ and
$341/2$ bits in increasing label order.
The same packed setup as setup.md computes a
temporary logical Walsh array. To pack each key,
scan it in addressed words of $\Theta(p)$ bits.
Eventually the power-of-two residue count per
word is at least $2^{10}\ge2^K$, so it is a union of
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
