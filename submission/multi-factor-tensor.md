# Two finite tensor options using four and five factors

Use the ordinary component transforms and per-factor functionals
$A_j+B_j=E_j$ of tensor-majority.md. As in that construction,
each role's coefficients are its tensor product of those local
transforms, evaluated over $\mathbb Z/(2^b+1)\mathbb Z$ for
digit width $b$. Use the same two kinds of local factors
with four or sixty-four inputs. A local selection is respectively
a uniform-mask translate of the singleton or the eight-point
graph. The choice of the following two finite component types is
public.

## Five singleton factors

Use five four-input factors, for a total of 1024 coordinates.
For $I\subseteq\{1,\ldots,5\}$ let $X_I(A,E)$ denote the tensor
with $A_j$ at factors in $I$ and $E_j$ at the others. Define
\[
 F(A,E)=\sum_{|I|=3}X_I(A,E)
       -3\sum_{|I|=4}X_I(A,E)+6X_{\{1,\ldots,5\}}(A,E).
\]
After expanding $E_j=A_j+B_j$, the coefficient of a tensor having
exactly $t$ factors of type $A$ equals zero for $t<3$ and
$\binom t3-3\binom t4+6\binom t5=1$ for $t=3,4,5$.
With $A$ exchanged for $B$ the disjoint remaining terms occur.
Thus the two contributions add to the desired tensor of all the
$E_j$.

In each role's transformed coordinates the tensor above is
supported wherever at least three of the five local coordinates
belong to that role's local selection. The public reference support
size is $\binom53 3^2+\binom54 3+1=106$.
The respective role can determine its full selector from its own
mask. Returning this entire support gives the client every
coefficient it needs to evaluate its contribution, including any
whose coefficient cancels in the displayed formula.

## Three singleton factors and one graph factor

Use three four-input factors $j=1,2,3$ and one sixty-four-input
factor $j=4$, for a total of 4096 coordinates. Write $E_{123}$,
$A_{123}$ and $(E-A)_{123}$ for the threefold tensors of the
indicated functions on the three small factors. In factor order
$(1,2,3,4)$ set
\[
 F(A,E)=\big(E_{123}-(E-A)_{123}\big)\otimes A_4
            +A_{123}\otimes(E_4-A_4).
\]
Move the fourth factor to its own ordinal position when comparing
factor orders. In terms of elementary $A$ and $B$ tensors, this
allocates to the first role exactly the terms with the fourth factor
of type $A$ and at least one small factor of type $A$, or the terms
with all three small factors of type $A$ and the fourth of type $B$.
Replacing $A$ by $B$ allocates the remaining terms. Consequently the
sum is again the desired target functional.

To determine the required spectrum in the first term, expand
$E_{123}-(E-A)_{123}$ as the sum over nonempty $I\subseteq\{1,2,3\}$
of tensors using $A$ on $I$ and $E$ elsewhere, with coefficient
$(-1)^{|I|+1}$. Hence all its slots have a selected graph position
and at least one selected singleton position. The second term
has all three selected singleton positions and arbitrary graph
position. The union is a translate of a public support of
size $8(4^3-3^3)+56=352$. Apply the same reasoning to role one
with $B$ instead of $A$.

## State allocation and charged interface

For each type try all distinct orders of its factors from low to
high bits, then the same ranked and canonical formats and suffix
choices as in tensor-majority.md, with the following parameter
changes. Let $N=2^p$ be the number of coordinates, and let $L$
be its support size (106 or 352). In a canonical trial charge
$J=N$ overhead bits per role and use $P=R=L(b+1)$. In a ranked
trial take $1\le h\le p$, $J=(h+1)2^{p-h}$ and require $b\ge h$.
Enumerate positive occupancies $g_1,\ldots,g_B$ of the reference
support. XOR preserves them. Use tensor-majority.md ranked reads
and reply inversion, with per-role
\[
 P=Lb+(h+1)B,\qquad R=Lb+\sum_j\lceil\log_2(g_j+1)\rceil.
\]

Take $b=\lfloor(n-2J)/N\rfloor$ and require $b\ge\max(1,h)$,
with $h=0$ for the canonical trial. Split a total literal
prefix of $2J$ bits evenly between roles, and put the remaining
$s=n-2J-bN$ suffix bits in the literal, four-record or
sixty-four-record option. The suffix uses the precise appended
states and answer order of tensor-majority.md. Each ordinary
state has $bN+J$ bits, so the full role-zero state is exactly $n$
and role one's is at most $n$.

Send uniform $p$-bit $r$ to zero. For ordinary targets XOR the
concatenated factor shifts to form one's mask, with the width-six
halves exchanged. Use identity for literals. For a suffix target
apply its low-bit mask permutation, keeping higher bits. Only
the standalone five-singleton branch enables six-word suffixes
directly or inside its 64-record child. Else use the old XOR
shifts. Both marginals are uniform; every role answers all parts
from its local mask and state, proving view privacy.

For suffix probe and reply counts $T_s,D_s$ (omitting its queries),
the common certificate is
\[
 W=\max(2P+2J+T_s,\ 2R+2J+D_s+2p).
\]
Use the same increasing tie order on factor orders, block dimensions
and suffix choices as in tensor-majority.md, testing the five-factor
option first on ties between these two types. All transform and
selection sizes are absolute constants. The tensor coefficients
use a bounded number of fixed dyadic rational operations, and
the same sorting, serial replies and charged address calculations
as in tensor-majority.md. Their per-trial work is $O(n\ell)$ including
setup and all online operations when used. Public planning is
polynomial in $\ell$. Each of the two fixed-size families has
$b=\Theta(n)$ and linear certificate at large $n$, so the
strictly sublinear main choice eventually precedes both.

## Finite witnesses

For five singletons, the lower four factors give 67 entries
with at least two selected and 13 with at least three.
At $n=10000,h=9$ the two blocks therefore have 80 and 26
entries, giving seven- and five-bit fields, $b=9,J=20,s=744$,
and $(T,C)=(2208,2206)$ with the $h=6$ suffix.
At $n=16384,h=10$ one block has 106 entries;
$b=15,J=11,s=1002$ give $(3510,3516)$.
Put three singletons below the graph for $n=40000,h=9$.
Its high-bit projection is bijective, with $(4^3-3^3)+7=44$
entries in each of eight blocks. Width $b=9,J=80,s=2976$
give $(7432,7386)$. At $n=65536,h=12$, one block has 352
entries, $b=15,J=13,s=4070$, giving $(11664,11674)$.
All suffixes use the same sixty-four-record $h=6$ menu.
