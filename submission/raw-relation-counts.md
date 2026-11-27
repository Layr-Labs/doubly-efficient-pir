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

## High-prefix widths and exact budget check

As before, keep the pivot rule and try all widths from
$\lceil7p/16\rceil$ to $\lceil33p/64\rceil$.
Retain repeated replies if the original width chooses
them. Otherwise compare distinct trials using their
actual headers, restricted to no longer than the
original header, then minimize the guarded bill.
The earlier width wins ties. Reply order may change
but each tagged original raw address stays attached.
A width $a'$ with easy cutoff $h_*$ resolves every
hard class whenever
\[
 \sum_{0\le r<d-h_*} \binom{a'}r
       \min(2^{p-a'},J(d-r)) \le 2^{\lfloor25p/32\rfloor}.
\]
Each rank-$r$ class is generated by an independent
$r$-subset of high positions, proving this bound.

## Evaluate repeated counts from the smaller span

For each high width, let $f(v)=2^{q-\mathrm{wt}(v)}$
for $v\ne0$, where the weight counts nonorthogonal
low columns, and set $f(0)=0$. Make its integer Walsh
table $\widehat f$. For a high span $R$ of rank $r$,
its repeated count is
\[
 \sum_{v\in R^\perp}f(v)=2^{-r}\sum_{u\in R}\widehat f(u).
\]
This follows by summing the characters on $R$. The
division is exact. Precompute both tables with
$2^d\operatorname{poly}(\ell)$ bit work. Enumerate
the smaller of $R^\perp$ and $R$, so at most
$2^{\lfloor d/2\rfloor}$ terms are needed per class.
All values have $O(\ell)$ bits and bit work includes
their transient addresses. Dividing by the factor for
zero quotient columns and applying the existing
bounds gives identical intervals. At $p=56,d=12$
the displayed class histogram has 4578315 nonzero
orthogonal terms in total. The primal sums need
211171 terms after one 4096-entry Walsh table.

Also try high widths above $\lceil33p/64\rceil$ and
through $\lceil43p/64\rceil$. For those additional
widths make the easy cutoff $\lfloor\sqrt{3p/8}\rfloor$.
Keep the old cutoff for earlier widths. In the hard
case the low ordinal scans still have no more bits
than in the original format. For the new widths the
easy-count exponent is $43/64+3/32+o(1)=49/64+o(1)$.
All repeated-count work has exponent at most
$43/64+\xi/2<25/32$. The old bounds on prefix
enumeration, packet operations and inside-bin
position scans are thus preserved. Use each width’s actual cutoff in the universal cost sum.

Start with the preceding selected raw choice over
all its widths. If it uses repeated witnesses,
keep it. If it is distinct, retain it in the
comparison and try the new widths with header
no longer than its selected header and with the
usual raw guard. Minimize the same common bill. Ties go to the
preceding choice, then by increasing new width.
The exact payload remains independent of the
width, and the masks and state are unchanged.

### A separation from every preceding prefix width

As a fixed-component illustration, take $p=140,d=29$.
Start with the 29 unit columns. Generate the remaining
columns by the following 64-bit integer recurrence
starting with $s=982451653$. At each column update
$s$ by adding the hexadecimal integer
\texttt{9e3779b97f4a7c15}. Set $z=s$, replace it
by $(z\mathbin{\mathrm{xor}}(z\mathbin{\gg}30))$
times \texttt{bf58476d1ce4e5b9}, then by
$(z\mathbin{\mathrm{xor}}(z\mathbin{\gg}27))$
times \texttt{94d049bb133111eb}. Take the low 29
bits of $z\mathbin{\mathrm{xor}}(z\mathbin{\gg}31)$.
All operations are unsigned modulo $2^{64}$.

For each earlier width $a'=62,\ldots,73$, use
$q=140-a'$ and count binary codewords by the
two weights $w_h,w_l$ on these positions.
The histogram $H(w_h,w_l)$ is obtained by the
same least-set-bit Gray update on the generator
rows. Its only word with $w_l=0$ is zero.
It gives repeated volume
2398197190181712807814012652748800, below $2^{140}$.
The duplicate lower bound
263460605311232164226312925072 exceeds the
maximum header $141\cdot2^{73}$.

Let $D_{j,t}$ count zero-sum column subsets with
$j$ high positions and $t$ low positions. If
$K_{n,j}(w)=[X^j](1-X)^w(1+X)^{n-w}$, then
\[
 2^{29}D_{j,t}=\sum_{w_h,w_l}H(w_h,w_l)
                            K_{a',j}(w_h)K_{q,t}(w_l).
\]
This counts subsets by character orthogonality.
Among the $\binom{a'}{12}$ selections of twelve
high positions, the number that are dependent,
have an extra high column in their span, or
identify a pair of lows or a low with zero is
at most
\[
 F(a')=\sum_{j=1}^{12}D_{j,0}\binom{a'-j}{12-j}
 +\sum_{j=1}^{13} jD_{j,0}\binom{a'-j}{13-j}
 +\sum_{j=0}^{12}(D_{j,1}+D_{j,2})\binom{a'-j}{12-j}.
\]
The three terms choose the selected positions
containing the relevant zero-sum witness, marking
the excluded high position in the middle sum.
All other selections give different rank-twelve
hard nonfull classes, with $q$ distinct types and
quotient dimension 17. Delete at most three pivot
types of the selected relation space. The remaining
types contain a dependent 17-subset: if they span,
one of at least two nonbasis vectors misses some
basis component, and if they do not span the claim
is immediate. Its guaranteed deficit is zero in
the relation estimate, so the class has a strictly
nontrivial interval. Every such class needs at
least $\min(2^q,J(17))$ exact work units.

The displayed integer histogram, coefficient
and union-bound calculations give
\[
 \min_{62\le a'\le73}\left[
 \binom{a'}{12}-F(a')
 -\left\lfloor\frac{2^{109}}{\min(2^q,J(17))}\right\rfloor
 \right]=2085041421930 .
\]
Thus every earlier width has at least that many
header bits. At the new width $95$ the universal
cost sum with cutoff $\lfloor\sqrt{3p/8}\rfloor$
is 25528532920940024959719318548252, below $2^{109}$.
All counts are exact and the selected header is
empty. The example is conditional on the stated
component, with no claim about a whole-database
optimizer.
