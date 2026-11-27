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
