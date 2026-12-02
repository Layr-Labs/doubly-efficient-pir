# Distinct raw floors for the conditional head menu

The preceding large-size route uses an initial head with
2^(q-6) records at n=b*2^q for the new offered q,b.
Indeed ell=q+6 and 11ell lies strictly between b*32
and b*64 throughout these rows. Its volume is
V=(64b-1)*2^(q-6). For 0<t<2^(q-7) the actual length has the same bit length
and initial record count, since 32(b+1/2)<11ell<64b.
The initial volume then equals 64b*2^(q-6). Exact-divisor
cuts and variable cuts both obey q-7<=p<=q-4. For p<=q-8
the exact-divisor width is at least 4(64b-1)>44ell;
the variable width is at least b*256-5>44ell. For p>=q-3
both widths are at most floor((n-1)/2^(q-3))<=8b<2ell.
For each p in the window the exact-divisor width is at
least b*2^(q-p)-4 and the variable width at least
b*2^(q-p)-5. These inequalities hold at both t=0 and
positive t throughout the offered interval. Repricing the suffix
leaves that head size and does not decrease its raw
or spectral field bill. Bounded compact menus have
literal dimension caps far below these sizes. Their
dimension caps exclude these input lengths.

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

The visible coefficient table gives every cut, rank, floor
mantissa and dyadic shift in decimal. It gives inherited P/U
integers in base 36, then the new P/U integers in decimal after
the marker. The checker reads both blocks directly as text.
The lower witness has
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
