# Quotient counts with a bounded space of short relations

Use the exact raw offset order, high classes, low quotient types,
multiplicities and packet format of raw-quotient-types.md.
The next public count bounds additionally use up to three
short relations among the distinct nonzero quotient types.
These bounds depend on the generator and class, and the
same encoded spectra and original payload remain available.

## Select a small relation space

Let $w_1,\ldots,w_m$ be the distinct nonzero quotient columns
in their public increasing order. During the first-basis
elimination, for every column outside the basis record its
relation vector on the $m$ types. It has a one at that
nonbasis column and at the type positions of the unique
basis expansion. These fundamental relations are linearly
independent and span the space of all relations. Include
them and their pairwise XORs as candidate relations,
ordered by increasing Hamming weight and then their
binary ordinal. Take the first three independent ones,
or as many as exist, by insertion into a basis. Call
their resulting span $\mathcal R$, of dimension $r\le3$.

For the selected type set $S$, define
\[
       R(S)=\{v\in\mathcal R:\operatorname{supp}(v)\subseteq S\}.
\]
This is a subspace. If $S$ has size $j$, the true rank of
its quotient vectors is at most $j-\dim R(S)$, since the
linear dependencies from $R(S)$ are independent relations
on that selected type set. In particular the true defect is
at least $k-j+\dim R(S)$, where $k$ is the quotient dimension.

## Exact weighted counts of the specified relations

Let $t_i=2^{e_i}-1$ be the weight for presence of type $i$.
For each subspace $I\le\mathcal R$, let $J(I)$ be the union of
the supports of a basis of $I$. The union is independent of
the chosen basis, because the supports of all linear
combinations lie in that union. The condition $I\le R(S)$
is then exactly $J(I)\subseteq S$.

The weighted number of size-$j$ type sets with this condition
is the coefficient $F_I(j)$ of $X^j$ in
\[
          X^{|J(I)|}\prod_{i\in J(I)}t_i
                        \prod_{i\notin J(I)}(1+t_iX).
\]
There are at most sixteen subspaces of a space of dimension
at most three. List them in decreasing dimension, then in
canonical basis order, all from the chosen basis of
$\mathcal R$. Compute the weighted counts $G_I(j)$ for the
exact equality $R(S)=I$ by
\[
           G_I(j)=F_I(j)-\sum_{H>I}G_H(j).
\]
This is integer subtraction of counts over disjoint classes.
The recurrence follows by classifying every counted type set
by its actual $R(S)$. It applies to each spectrum of public type
weights without any data-dependent computation.

For a term of $G_I(j)$ let $\delta=k-j+\dim I$. If $\delta\ge1$
it belongs to the sum of guaranteed deficient type subsets.
If $\delta\ge2$ its number of repeated witnesses is at least
$2^\delta-1$, so the guaranteed repeated overcount is at least
$2^\delta-2$. Consequently the new lower count and new
duplicate bound in the nonzero positions are
\[
 L_{\mathcal R}=\sum_{I,j:\delta\ge1}G_I(j),\qquad
 D_{\mathcal R}=\sum_{I,j:\delta\ge2}(2^\delta-2)G_I(j).
\]
As before use $U_{\mathcal R}=\min(2^{q-z},A'_R-D_{\mathcal R})$.
Only degrees $j\le k+r-1$ are needed. Weighted products,
polynomial coefficient operations, exact divisions where
needed in the earlier format, and addressed storage use
polynomially many bits and bit operations in $\ell$ per
class, since $r\le3$.

## Preserve the guard and tighten unresolved intervals

Every type subset is counted with its exact weight. Its
rank bound can only decrease relative to the size-based
rank bound of raw-quotient-types.md. Hence the new lower
count is at least $L_R$, the new duplicate subtraction is
at least the old one, and the new upper count is at most
$U_R$. If the selected relation space is the entire relation
kernel, all rank bounds are equalities and the resulting
count interval is a singleton. Any singleton count is
public and costs no representative enumeration. Run the
same prefix of actual further enumerations under the old
budget, skipping those known counts. Earlier exact counts
remain exact since each cost on this prefix is unchanged or
already paid by the polynomial count.

For each unresolved count use its new interval in the
fixed-width mixed-radix packets. After restoring zero
multiplicities, the local upper payload estimates are
no larger and the same global cap applies. Preserve the earlier packet
boundaries for one trial by using slots of radix one for
now-resolved positions. In detail, first compute the
unrefined unresolved-class list and partition it into
groups of $p$ as earlier. Whenever a class from that list
becomes known exactly set its slot radix to one; all
other slots use their smaller radices. No new unresolved
class can appear. Use this inherited packet partition for
the new representation as a trial. Also try packing the
new unresolved list in fresh consecutive groups of $p$,
taking the shorter header with ties to the inherited
partition. The public field widths, rank and reply orders
are computed from the same generator and both clients and
servers regenerate the format. Thus the new header never
increases from the partition choices. The same payload
upper bound plus these widths gives a certificate no
larger than the preceding one. Include the preceding
option in the joint selector.

The extra polynomials, representative comparisons and
addressed operations are bounded by
$2^a\operatorname{poly}(\ell)$ in public planning besides
the already charged witness bounds and bounded
enumerations. Decoding uses the same serial packet
interface, with radix one standing for the known count.
All additional tables are transient. Rank decisions and
view privacy arguments of the preceding format continue
to hold, as the deterministic local execution uses only
the existing uniformly distributed role mask and state.

As an exact illustration, use the same $p=56,d=12$
conditional-expectation code in raw-quotient-types.md.
The three-relation selection gives the same 5431
budgeted exact classes and 9150 unresolved classes.
The packed header falls from 233832 to 233629 bits.
Across the unresolved bins the sum of the local count
upper bounds decreases by 3173994850 before applying
the global cap. The program raw-relation-witness.py
replays these public arithmetic comparisons for the
explicit component. It checks the same class-order and
weighted packet rules.

## Adaptive exact work per class

The small-dimension exact subspace inversion in
prefix-rank-counts.md also applies to any remaining
class. Let $G(k,j)$ be the number of $j$-dimensional
subspaces of a $k$-dimensional binary space, and
$J(k)=\sum_{j=1}^kG(k,j)$. Use the recurrence
\[
 G(k,j)=G(k-1,j-1)+2^jG(k-1,j)
\]
with $G(0,0)=1$ and zero outside the range. To see it,
fix a one-dimensional subspace and quotient by it.
Subspaces containing that line correspond to the first
term. Each other subspace is the graph of a linear map
from a $j$-subspace of a fixed complement to the line,
giving the second term.

For each representative with nonsingleton range, set
the exact work cost to $\min(2^m,J(k))$. In a tie use
the existing type-subset enumeration. Otherwise choose
the method with the smaller cost. In the subspace
method enumerate the proper subspaces $U$ of the
quotient once each, using reduced echelon forms. There
are $J(k)$ of these by duality. For the reduced count
ignore the $z$ zero columns and apply the proper terms
of the inversion from prefix-rank-counts.md,
\[
 C_R=-\sum_{U<V}\mu(U,V)\,
       2^{\sum_{i:w_i\in U} e_i}.
\]
The full-space term cancels when subtracting the count
of full selections from the total. For each possible
set of pivot positions, vary precisely the free entries
of the reduced echelon form. The pivot choices and
free-entry counter can be advanced with polynomial
addressed work per output. The output count cannot
overrun the public cost, which is computed by the
integer recurrence before enumeration. Membership,
weight arithmetic, accumulation and storage require
polynomial bit work per subspace. This argument
includes the cost of generating every subspace used,
rather than charging only the inversion terms after
they have been generated.

Take the longest prefix of nonsingleton classes in
representative order within the existing
$2^{\lfloor25p/32\rfloor}$ cost budget. On that prefix
the work bound is unchanged because both methods
cost polynomial addressed work per charged unit.
Each cost is no higher than before, so every class
previously counted exactly is still public. Run the
same packet comparison against the preceding
three-relation format, using radix one for newly
resolved positions in the inherited partition.
The raw payload certificate and header cannot
increase, and the previous option remains available.
As before, the subspace choice applies to total
counts only. For within-bin ranks retain the
original procedures and charges.

For the same $p=56,d=12$ component, the public
hard-class counts and subspace costs are:

| Quotient dimension $k$ | 8 | 9 | 10 | 11 | 12 |
|---:|---:|---:|---:|---:|---:|
| Classes | 11985 | 2270 | 300 | 25 | 1 |
| $J(k)$ | 417198 | 8283457 | 229755604 | 8933488743 | 488176700922 |

Using the subspace method for every class would cost
804244166117 units, below the common budget $2^{43}$.
The adaptive rule costs at most this amount, so all
14581 classes are counted exactly and the raw header
has zero bits, compared with 233629 in the preceding
format. The resulting exact count cannot exceed the
previous upper bound. This is a proof from the
enumeration cost and the class histogram. The witness checks the histogram and cost, and
replays the inversion on small quotients.

## Additional high-prefix widths

For the distinct raw format try each integer high width
$a'$ from $\lceil7p/16\rceil$ through $\lceil33p/64\rceil$.
Use the same pivot completion rule with $a'$ high and
$p-a'$ low positions. Run the same class, header and
payload certificate calculations independently for each
width. If the original-width distinct format passes its
guard, compare it with those wider distinct trials whose
header is no longer than its header. Minimize the
guarded bill, breaking ties by increasing width. Keep
the preceding format if it chooses repeated witnesses.
On a fixed distinct component the exact payload length
does not depend on the split, so this comparison also
preserves the actual reply bill. Only reply order
changes. Keep original addressed offsets attached
to their reordered keys as before.

All added public passes have the same charge estimates
with $a'$ replacing $a$. Scanning prefixes costs
$2^{a'}\operatorname{poly}(\ell)$, and easy exact counts
cost $2^{a'+p/4+O(\sqrt p)}\operatorname{poly}(\ell)$.
Here $33/64+1/4=49/64<25/32$, so this is
$O(2^{25p/32}\operatorname{poly}(\ell))$.
Public repeated upper counts use at most $2^{a'+d}$
normal-class pairs, with $33/64+\xi<25/32$.
The within-bin rank charges do not increase: the
easy threshold is unchanged and hard low words are
shorter. Enumeration keeps the prior exact work cap
per width. There are $O(p)$ widths, so the established
client, setup and server upper envelopes still hold.
The raw payload, state and target recovery formula
are unchanged. Both roles compute the selector from
public dimensions and the generator.

A width $a'$ resolves all hard classes whenever
\[
  \sum_{0\le r<d-\lfloor\sqrt p\rfloor}
   \binom{a'}r\min(2^{p-a'},J(d-r))
     \le 2^{\lfloor25p/32\rfloor}.
\]
Indeed a rank-$r$ high span uses some independent
$r$ positions. The sum bounds its largest applicable
enumeration cost for every possible representative.

For an explicit $p=98,d=21$ example, use the column
$(x,x^3,x^5)$ in the seven-bit field defined by
$X^7+X+1$, with the three fields packed low to high.
First take 43 odd binary ordinals in $[1,127]$ and
then 55 nonzero even ordinals. In each group start
with the greedy independent basis in increasing
ordinal order, then fill with remaining ordinals
in increasing order. Elimination gives ranks 21
and 20, respectively. The second group spans the
hyperplane with low ordinal bit zero. The rank of
the high prefix determines exactly which bins are
hard as above. For the volume guard, form the 21
binary matrix rows of length 98 and XOR the row at
the least set bit of each consecutive ordinal
$j=1,\ldots,2^{21}-1$. Add $2^{98-w}$ for the
current weight $w$. This Gray replay gives
$A=368771710689650570952704<2^{98}$.
The duplicate lower bound is
406494772610964206840, above the old header upper
bound $56\cdot2^{43}$, so the distinct guard passes.

No six distinct columns are dependent, nor is any
smaller nonempty set: the odd power sums at 1, 3, 5
would vanish, hence so would those at 2, 4, 6 by
squaring, contradicting the Vandermonde matrix on
these distinct nonzero field points. Length-seven
dependencies among all-odd ordinals are also excluded
by the low bit. Thus at the old width 43 the six
high positions give 6096454 distinct rank-six spans.
Each is hard and nonfull. A zero low type or a
colliding low pair must equal the sum of all six
chosen highs, by the no-short-dependency fact and
parity. There is at most one such lost type in
each class: two pairs or a pair and singleton of
the same sum contradict the same fact. Hence at
least 54 nonzero types remain and the quotient
dimension is 15.

The three-relation lower estimate in each such class
is strict. Delete pivot coordinates for the selected
relation space, at most three types. No selected
relation is supported on the remaining types. If
these span rank less than 15 then some 15-subset
is dependent. Otherwise choose a basis of 15.
Among two extra types at least one is not the sum
of the entire basis, providing a dependence in at
most 15 positions. Extend that set to 15 positions.
Its positive weight is not counted by the lower
estimate, which sees zero selected relations and
zero guaranteed deficit there. Therefore the class
has a nonsingleton count range. Since $J(15)>2^{54}$,
a resolved class of this kind costs at least $2^{54}$.
The cap can cover at most $2^{22}$ such classes, so
the old header has at least 1902150 bits.

At width 51 the displayed universal cost sum is
44723846475740241687656, below $2^{76}$. Hence
all counts are public and the header vanishes.
This is a component certificate under explicit
columns, regardless of whole-database selection.
