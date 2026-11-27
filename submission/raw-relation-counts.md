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

The guaranteed rank bound only decreases. Thus $L$
and the duplicate subtraction only increase, and the
local upper count only decreases. When the selected
relations form the whole kernel the interval is exact.
Skip every singleton in the same public enumeration
prefix; all previous exact counts remain exact.

For the tightened intervals first try the earlier
packet boundaries. Assign radix one to newly exact
classes in their previous slots and the tightened
radices to all others. No new slots are needed.
Also try consecutive groups of $p$ unresolved
counts anew; select the shorter header, favoring
old boundaries on ties. The old global duplicate
cap and guard still apply, and the upper payload
and header cannot increase. Retain the old option.
All extra passes cost $2^a\operatorname{poly}(\ell)$
besides the charged normal counts and bounded exact
work. The transient packets, exact ranks, local views
and state accesses follow the preceding format.

At $p=56,d=12$, the same 5431 counts are enumerated
and 9150 remain unresolved. The relation packet costs
233629 bits versus 233832, and the local upper bounds
sum to 3173994850 less before the global cap.
Raw-relation-witness.py replays these comparisons.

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

## Factor exact counts of independent type groups

In a full-rank low quotient, choose a basis of its
nonzero types. For each nonbasis type, join its group
with those of every basis type in its unique expansion.
The resulting groups span a direct sum, since they use
disjoint subsets of one basis. This polynomial test also
refines any direct-sum partition of the original types.
The selection spans the quotient exactly when it spans
every group. Compute the full-span weighted count in
each group as its total weight minus its deficient count,
using either exact method. Multiply these full-span
counts and subtract from the total. The resulting reduced
count is exact, with the same zero-column factor as before.

Try the sum of the individual group costs in the exact
prefix calculation, taking the minimum with the previous
cost, which wins ties. Counts and arithmetic use $O(\ell)$ bits apart
from polynomial-length public cost comparisons. Each
added operation is polynomial per class or per allocated
unit of the unchanged budget. Thus prior exact coverage
is preserved. Keep the prior selected trial in the
comparison. The factored trial must have header no
longer than the prior selected header, then minimize
the common bill in the prior tie order.
Retain the repeated format if previously selected.
Exact within-bin ranks and state accesses are unchanged.

For two independent copies of the above $p=56,d=12$
component, use the high width $25+25$. At high span zero
there are 62 low types, 31 in each dimension-12 group.
Factoring reduces the cost of this class from
$2^{62}$ to at most $2\cdot2^{31}$. Its full quotient has rank
24 and passes the hard nonfull test.

### Zero header on a family of fixed-component comparisons

The following family has nonempty earlier headers at every
allowed width, but factors all its exact class costs below
the same cap. It illustrates conditional component costs.

Partition $d=\xi p+O(1)$ into nearly equal integers $d_j$
between $12\lceil\log_2 p\rceil$ and $O(\log p)$. Allocate
$p_j=p d_j/d+O(1)$ with sum $p$. Use separate coordinate
blocks of dimension $d_j$ for the columns. Put all unit
basis columns first, then interleave the remaining columns
one per block in round-robin order. Every tested width $a'$
induces local widths $a_j=(a'/p)p_j+O(1)$, since the sizes
differ by bounded amounts and no block is exhausted at
these widths. Write $r_j=\lfloor3d_j/4\rfloor$.

Each block can be chosen to obey the following properties
at every local high width in $[.4p_j,.7p_j]$. Its low
columns span. At least half the $r_j$-subsets of high
positions are independent, have no extra high column in
their span, and leave all low columns nonzero and distinct
modulo that span. Also its nonzero-message weight sum
$\sum_{v\ne0}2^{-\mathrm{wt}(v)}$ is at most $2^{-d_j/3}$.

To prove existence, choose all nonbasis columns independently
uniformly. For any fixed $r_j$ positions the chance of rank
failure is at most $2^{r_j-d_j}$. Conditional on independence,
their span is uniform among extensions of its fixed basis
subset. An unchosen unit column lies in that random span
with probability at most $2^{r_j-d_j}$ too. The same bound
applies to an unchosen uniform column, to any low vector,
and to each pair XOR of low vectors. Thus the expected bad
fraction is $O(p_j^2)2^{r_j-d_j}$. Markov and the union over
local widths give probability $o(1)$ of losing half anywhere.
For low rank failure, a union over nonzero normals gives
$2^{d_j-(p_j-a_j)}=2^{-\Omega(d_j)}$ at each width.
The expected nonzero-message weight sum is at most
$2^{d_j}(3/4)^{p_j-d_j}\le 2^{-d_j/2}$ eventually, so
Markov supplies the last condition. All conditions can be
tested by finite local subset scans. A first satisfying
block can be found uniformly in $2^{O((\log p)^2)}$ work.

The combined repeated volume divided by $2^p$ is the product
of one plus each block's weight sum, minus one. It is less
than one because the number of blocks is at most $p$ and
$2^{-d_j/3}\le p^{-4}$. The duplicate lower bound has exponent
at least $H_2(\xi)>.72$, above the largest possible header
exponent $43/64$, so the preceding distinct guard holds.

Products of good local spans give at least
$\prod_j(\binom{a_j}{r_j}/2)$ classes. Every one is hard since
its quotient dimension is $d/4+o(p)$, and has $q$ distinct
types. It is nonfull by the low rank conditions. Its
three-relation interval is nontrivial. After omitting the
relation pivots, the remaining types number more than
$k+1$ in quotient dimension $k$. They contain a dependent
$k$-set, by taking a basis and a nonbasis vector missing a
basis component, or directly in deficient rank. Thus the
lower estimate misses positive weight. Here $J(k)>2^q$
eventually since $J(k)\ge2^{\lfloor k^2/4\rfloor}$ by
graphs of linear maps. Each of these old resolutions
costs $2^q$.

Write $\alpha=a'/p$ and $\rho=3\xi/4>3/20$. The good
class count exponent is at least
$\alpha H_2(\rho/\alpha)-o(1)$. Adding $q/p$ gives at
least $53/64-o(1)>25/32$. Indeed the function with
$\rho$ lowered to $3/20$ decreases in $\alpha$ on this
interval, and at $\alpha=11/16$ use $H_2(12/55)>3/4$.
Thus the preceding cap resolves only a vanishing fraction
of these classes. The header has exponent at least
$3/8-o(1)$, using $H_2(12/35)>6/7$ at $\alpha=7/16$
and monotonic increase of $\alpha H_2(\rho/\alpha)$.
Both entropy comparisons are integer power inequalities.

In every quotient the groups fit within the original
blocks, so the factored cost per class is at most
$\sum_j2^{p_j}=\operatorname{poly}(p)$. All $2^{a'}$
possible classes now fit under the same budget at every
width, giving an empty header on the same exact payload.

## Skip split trials with an exact-width certificate

For each tested width first compute its binomial
work bound in the displayed universal cost sum,
using its own easy cutoff. This only needs
$\operatorname{poly}(\ell)$ work across widths.
At the smallest width $a_0=\lceil7p/16\rceil$, the
header costs at most $(p-a_0+1)2^{a_0}$. If $bD_*$
strictly exceeds this bound, the preceding choice
at $a_0$ passes the distinct guard strictly.
In that case, whenever some width passes the
universal cost test, use the least such width and
skip the other split trials.

Compute the chosen width's counts by its usual
planning algorithm, including zero and relation
processing. All hard counts are exact: even the
unfactored costs of all those classes fit the cap.
The exact raw header is empty and the guard passes
since the payload is $b|E|\le bA$. Any prior raw
certificate is at least $b|E|$ on this fixed
component, and a tie may now use the stated width.
The client and server both regenerate that public
decision. This path performs the full prior work
only on one of the widths the prior menu tested,
plus the polynomial precheck. When the precheck
fails, run the prior comparison. This preserves
the previous bit and work envelopes.

For $p=56,d=12$ the universal test passes at the
smallest width 25, with bound 149090761848 below
$2^{43}$. The duplicate lower bound exceeds
$32\cdot2^{25}$. Thus only one of the 14 prior
widths is needed. For $p=140,d=29$ the first
successful width is 83, with bound
525681852562432389875232628182092 below $2^{109}$.
Its smallest-width worst header is below the
duplicate lower bound too. One split suffices in
place of the 34-width menu. These bounds are
integer prechecks and do not assume an executed
full enumeration of either example.

## Update the repeated-count table across widths

When the full menu is needed, build the table $f$
and its Walsh transform just once at the first
width. The high sets are nested because the pivot
basis is fixed and the remaining positions are added
in order. Adding one high column $c$ deletes it from
the low list. The new table is the old one multiplied
pointwise by $(3-\chi_c)/4$: a normal orthogonal to
$c$ loses a factor of two, and the others stay
unchanged. The zero entry stays zero. Thus update
both tables, using the old entries on the right, by
\[
 \widehat f_{\rm new}(u)
       =(3\widehat f_{\rm old}(u)-\widehat f_{\rm old}(u+c))/4.
\]
This is exact integer arithmetic. Pay a second
transient buffer, short dot products, and all
addresses and arithmetic. Each additional width
uses $2^d\operatorname{poly}(\ell)$ work, without
a further $d$-stage transform or a scan of all
remaining columns for each normal. This gives
exactly the same class intervals and certificates.
