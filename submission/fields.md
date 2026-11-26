# Shared fields on fixed parity prefixes

For each offered packed component of physical width $p$,
use its first $K$ axes as a fixed prefix. The labels
$b=1,2$ have three-dimensional parity spaces, with
their column multiplicities in nonzero type order.

At $b=2$ take $K=12$ and multiplicities $(1,1,2,2,2,2,2)$.
Removing one copy of each of the independent types $1,2$
from the twice-repeated simplex reduces weight eight by
zero for one nonzero message, one for four and two for two.
Thus $D=31/6561$ and $\kappa=\kappa_2=100473/100000>1+D$.

At $b=1$ take $K=10$ and multiplicities $(1,1,1,1,2,2,2)$.
Removing one copy of each of types $1,2,3,4$ removes a
binary line and an extra independent evaluation. On the
seven nonzero messages the resulting weights in order
are $(6,6,6,7,5,5,5)$, by taking the odd dot products
with the prescribed multiplicities. Thus $D=37/2187$
and $\kappa_1=101692/100000>1+D$.

For labels $b=3,5$ the parity dimension is four.
At $b=5$ use $K=12$ and keep the nonzero types outside
$\{7,11,12\}$, in increasing order. The removed line
has nonzero evaluation in twelve nonzero messages,
with exactly two odd axes in each. Three nonzero
messages vanish on it. Thus the retained parity words
have weights six and eight with multiplicities twelve
and three. Use $\kappa_5=101692/100000>1+37/2187$.

At $b=3$ remove those same three types and also type
15, leaving $K=11$. The extra type is independent
of the line. On all sixteen messages, each evaluation
of these three independent types occurs twice. The
removed weights are 0, 1, 2 and 3 with multiplicities
2, 2, 6 and 6. Excluding the zero message and subtracting
from eight gives retained weights 8, 7, 6 and 5
with multiplicities 1, 2, 6 and 6, respectively.
Here $D=223/6561$ and $\kappa_3=517/500>1+D$.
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

Let $V_g$ be the span of the $g$ directions in this
proof. Its sorted list of vector labels specifies the
top orientation. The same list can be found from
its independent zero-coordinate set $I$ and parity
kernel, so orientations.md enumerates every possible
$V_g$ using only the constant prefix data.

For $g=3$, the public portfolio chooses a single
level-two space $V_2\subset V_3$ for each top space.
For $g=4$, it chooses one level-three space
$V_3\subset V_4$ per top, and a single level-two
space $V_2\subset V_3$ per level-three space.
Each intermediate choice is attached to its parent
subspace, independent of the query or larger ancestors.
The deterministic cover in orientations.md reduces
the number of lower-level arrays at the same reply cost.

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
$\sum_{j=2}^g A_j k_j/2^j$. The counts in orientations.md
give $539/4$, $203$, $308$ and $8669/16$ bits
in increasing label order.
The same packed setup as setup.md computes a
temporary logical Walsh array. To pack each key,
scan it in addressed words of $\Theta(p)$ bits.
Eventually the power-of-two residue count per
word is at least $2^{12}\ge 2^K$, so it is a union of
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
