# Joint selection of raw quartet volume and contiguous runs

For a kept primary Mersenne component with $M=2^p$,
the radix carrier regions each contain $2^k$ quartets
where $k=2b-2$ and $p\ge2b$. The first two low
generator columns are zero. Identify the remaining
$p-2$ positions with the quartet ordinal. For each
nonzero message $v$, let $c_H(v)$ be the projected
codeword on these positions and put
\[
 D_v=2^{p-2-\operatorname{wt}(c_H(v))}.
\]
This is the number of its witness quartets. The
translation by a fixed query mask sets the positions
where $c_H(v)$ is one to prescribed bits and leaves
all other positions free.

In each region whose fixed high bits permit the witness,
let $t_v$ count consecutive zeros from the lowest quartet
ordinal bit, stopping at $k$. This number is the same in
all of its regions, and independent of the query mask.
For $t_v<k$, the least constrained ordinal bit is the
one at position $t_v$. Hence the witness forms runs
of length exactly $2^{t_v}$ within each occupied
region, regardless of the prescribed bit values.
The differing blocks of length $2^{t_v}$ are separated
by at least one such block because their bits at
position $t_v$ are all the same. If $t_v=k$, each
occupied region is one full run. The total across
regions is therefore
\[
 F_v=D_v/2^{t_v}.
\]
Let $D=\sum_{v\ne0}D_v$ and $F=\sum_{v\ne0}F_v$.
For each translated union of witness sets, its number
of quartets is at most $D$. Its number of runs within
regions is at most $F$: in each region every maximal
run of the union contains at least one witness run,
and a witness run sits in only one of the union's
maximal runs.

## Deterministic construction

Temporarily sample all $p-2$ remaining generator
columns independently and uniformly from
$\mathbb F_2^d$. For fixed $v\ne0$ the projected
codeword has independent uniform bits. Thus
\[
 {\mathbb E}D_v=(3/2)^{p-2},\qquad
 {\mathbb E}D_v^2=(5/2)^{p-2}.
\]
When the least one among the low $k$ bits is at
position $j$, with probability $2^{-j-1}$, the
other $k-j-1$ bits contribute $(3/2)^{k-j-1}$ in
expectation to $F_v$ in addition to the independent
high factor $(3/2)^{p-2-k}$. When all these low
bits are zero their contribution to $F_v$ is one.
It follows that
\[
 {\mathbb E}F_v=(3/2)^{p-2}
       \left(\sum_{j=0}^{k-1}3^{-j-1}+3^{-k}\right)
       =(3/2)^{p-2}(1+3^{-k})/2.
\]
Also $F_v^2\le D_v^2$ pointwise.

For distinct nonzero $v,w$, the two linear
functionals on a uniform column are independent
over $\mathbb F_2$. This persists over all unfixed
columns after any fixed prefix of entire columns,
so the two projected words are conditionally
independent. Put
\[
 \mu={\mathbb E}D=(2^d-1)(3/2)^{p-2},\qquad
 \eta={\mathbb E}F=\mu(1+3^{-k})/2.
\]
The unconditional objective satisfies
\[
 {\mathbb E}\big[(D-\mu)^2+(F-\eta)^2\big]
 \le 2(2^d-1)(5/2)^{p-2}.
\]
The public variance guard of proof.md makes this
at most $\mu^2/p^2$. In order of ordinal position,
choose each remaining column that minimizes the
conditional expectation of the objective, breaking
ties by the least binary column. Its conditional
average over candidate columns is the previous
value. The final deterministic deviations are each
at most $\mu/p$. This proves the two upper bounds
used by proof.md and the exact full-rank guard.

For a candidate column and the fixed prefix, the
conditional expectation of the objective equals
the two squared distances of the conditional means
from $\mu,\eta$, plus the sum of the individual
conditional variances of $D_v$ and of $F_v$.
For $D_v,D_v^2$, an unfixed parity bit contributes
$3/2,5/2$, respectively. For $F_v,F_v^2$ sum over
the at most $k+1$ disjoint cases for the first low
one or absence of such a one. Discard cases
inconsistent with fixed bits. Their exact rational
probabilities are powers of two. For the remaining
unconditioned bits use the same factors $3/2,5/2$.
Fixed bits only contribute factors $1,2,4$.
All sums, products and differences have $O(p+d)$
bits after clearing the common power-of-two
denominators. Thus at most $2^d$ candidates per
column, $2^d-1$ individual terms per candidate, and
$\operatorname{poly}(p)$ work per term give
$2^{2d}\operatorname{poly}(p)$ total short-bit
work. Charging full addresses can add a fixed
polynomial in $\ell$. The generated columns depend
only on the public dimensions.
