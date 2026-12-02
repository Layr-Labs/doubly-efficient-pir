# Distinct raw floors for the conditional head menu

At n=b*2^q+t, 0<=t<2^(q-1), ell=q+6 and
32b+1/4<11ell<=64b-1 for all offered q,b. Hence the basic
record count is M0=2^(q-6). Its volume is
V=M0*floor((n-1)/M0), between (64b-1) M0 and n-1.
For a cut p the exact-divisor
width is V/2^p when integral; the variable widths
run from floor((n-1)/2^p)-4 to floor((n-1)/2^p).
All must meet the inherited width window [2ell,44ell].
For p<=q-8 the variable width is at least b*256-5
and any exact divisor width at least 4(64b-1), above
44ell. For p>=q-3 both sizes have width at most 8b+3,
below 2ell. For q-7<=p<=q-4 the integer widths are
at least b*2^(q-p)-5 in both routes. Suffix selection
does not decrease the inherited main raw and
spectral field bills. The bounded compact menus end
below these input lengths.

The original rank menu at a cut p lies in
floor((1-theta)p)-1 through floor((1-theta)p)+3,
where theta=(log2 3)/2. Each head with rank d
includes its translated raw union fields and its
2^(p-d) spectral fields in the charged full-mask
probe and communication cases. The minimum over these four cuts and five ranks
of their integer width lower bound times the sum
of their two field-count lower bounds thus floors
both complete charges. Additional costs are nonnegative.

## Coefficient witnesses

Join the table file lines, apply base64.b85decode and
lzma.decompress, and read the UTF-8 rows. They give p, d,
a candidate floor m divided
by 10^32, and two dyadic shifts, in decimal. Each P/U
coefficient is encoded in base 36. The lower witness has
nonnegative coefficients c_j for j>0 of the binary
Krawtchouk polynomials K_j(w)=[X^j](1-X)^w(1+X)^(p-w).
These polynomials have nonnegative sums over a linear
binary code by character orthogonality. Set c0 to the
largest integer for which P(w)2^w<=2^s for all positive
weights, with P=sum c_j K_j. Therefore repeated union
incidence X is at least 2^(p-s)(2^d c0-P(0)).

If the deficient set E has size at most m, any
nonzero selector weight obeys 2^(p-w)<=m. For t>=1
the distance-t neighborhood of masks with rank deficit
greater than t lies in E, since a single column change
can increase rank by at most one. Harper's cube
isoperimetric theorem bounds their number by the
largest simplicial segment v_t whose distance-t
neighborhood has at most m points. The segment and
its bound are evaluated by a complete low-weight
prefix followed by the last layer's exact lex
prefix and upper shadow. The repeated count is
X=sum_(sets) (2^deficit-1), at most
m+sum_(t=1..d-1) 2^t v_t.
[Harper's vertex isoperimetric theorem](https://doi.org/10.1016/S0021-9800(66)80059-5)

Put u=623488/2^20, so 8u^4>=1. For two different
nonzero selectors with weights w(a),w(b),w(a+b),
their common-zero volume is
2^(p-(w(a)+w(b)+w(a+b))/2). Holder on the three
pair coordinate projections gives total unordered
pair volume at most 2^(p-1) U^2, where U=sum u^w
over the nonzero selectors. For each admissible
positive w the upper P/U row verifies
2^t u^w<=k+beta*2^(58-w)-sum h_j K_j(w).
Choose the least integer k that satisfies this.
Summing and using nonnegative Krawtchouk averages gives
U<=g(X)=(k(2^d-1)+beta*2^(58-p)X+sum h_j binom(p,j))/2^t.
For multiplicity m'=2^deficit-1, the indicator of
positive incidence is at least m'-2 binom(m',2)/3.
Thus the union size is at least X-2^p g(X)^2/3,
rounded down, when g(X)>0. Positivity and concavity
on the certified X interval follow by their two endpoints.
The exact endpoint floors both exceed m. The p188/r42
lower-only record gives X's lower bound above its
upper ceiling directly. These contradictions prove
the uniform raw floors.

Retain the rank-39 floor at p187 by a rank-preserving
puncture for later p. Ranks below 39 use zero. The
direct p188 and p189 higher-rank rows start
the recurrence. For p>=190, split subsets by one
column. Exclusion preserves rank or all excluded
subsets are deficient. If the selected column is
nonzero, inclusion uses the rank-(d-1) quotient,
and if zero it gives a second rank-d copy. A
subcode quotient inherits every lower-rank floor.
This gives the sum of the previous p-1 floors
at d,d-1, with ranks above that table inherited
from its last rank. Max with the direct witnessed
floor whenever one exists. The twenty
predecessor bills and exact guards are computed
in conditional_floor_replay.py and
conditional_chart_replay.py.
