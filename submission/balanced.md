# A balanced padded component with one logical Walsh array

For a nonpower subproblem of current true length $s$,
let $N=2^m$ be its enclosing power and $u=s/N$.
The selector in partition.md offers these components:
\[
\begin{array}{c|c|c}
u & b & M\\ \hline
[1143/2000,5/8] &5&N/8\\
[1143/2000,3/4] &3&N/4\\
(25/32,1) &2&N/2 .
\end{array}
\]
All have $s\le bM$, $M=2^p$ and true occupancy at
least one half of physical capacity.
Set $\mathcal A=(s/M)\kappa_b$ and $\mathcal B=W_b$
using fields.md and omissions.md, and choose the least nonnegative
$d$ with $4^d3^p\ge(\mathcal B/(2\mathcal A))4^p$.
It is $\xi p+O(1)$ uniformly. Use the restricted
code prefixes and suffix-only hash from fields.md.

## Uniform code and hash

Set $J_0=2^{\lfloor\xi p/2\rfloor}$ and
$k=\lfloor\xi p/4\rfloor$, using exact power-of-three
and power-of-four comparisons as in proof.md.
Let
\[
 A^- = \sum_{v\ne0}2^{p-\mathrm{wt}(c(v))},\qquad
 A^+ = \sum_{v\ne0}2^{\mathrm{wt}(c(v))}.
\]
Minimize the conditional expectation of $J_0A^-+A^+$
one free column at a time as in fields.md.
Both initial expectations are at most
$F=(1+D)(2^d-1)(3/2)^p$ by that calculation.
The cost is $2^{2d}\operatorname{poly}(p)$ bit operations; all sums have
$O(p)$ bits. The final code satisfies
$A^-\le(1+1/J_0)F$ and $A^+\le(J_0+1)F$.
Require $p\ge K$, $p-d\ge g$, $d\ge1$, $k\ge1$,
$A^-<M$ and $2^{k-1+K}A^+<M$ before choosing
this component.
These hold eventually because
$A^-=O(M^\theta)$ and
$2^{k-1+K}A^+=O(M^{\theta+3\xi/4})=o(M)$.

For each nonzero $v$ put $E_v=\{z:z\odot c(v)=0\}$.
Choose $k$ suffix hash rows that restrict independently
on the free suffix coordinates of every $E_v$. Suppose $j<k$ rows are already fixed
with this property. Let $F_v$ be the number of free suffix coordinates of $E_v$.
A uniform new suffix row falls into their restricted span
with probability $2^{j-F_v}$. As $F_v\ge p-\mathrm{wt}(c(v))-K$,
the sum of these probabilities is at most $2^{j+K}A^+/M<1$.
Choose the new row one bit at a time by conditional
expectation of the number of failures. To compute each
conditional probability, restrict the previous rows to
the already fixed free coordinates of $E_v$. If the
new fixed pattern is inconsistent with their span, the
probability is zero. Otherwise, with rank $r_0$ on
these coordinates and $F_0$ further free coordinates,
the consistent words in that span have distinct
remaining patterns and there are $2^{j-r_0}$ of them.
The probability is $2^{j-r_0-F_0}$.
Exact elimination and arithmetic compute these values.
The final failure count is an integer below one.
Use this induction for each row and complete to an
invertible suffix map, leaving the first $K$ positions
unchanged in $J$ and placing the hash rows in its highest
$k$ logical positions. The work is
$2^d\operatorname{poly}(p)$.

## Exact raw, spectral and work charges

Store true bits consecutively in logical record order,
and regard the absent portion of a last record and later
records as public zeros. The logical ordinal of physical
record $x$ is $Jx$. Every affine translate of $E_v$ has
the same number of elements in each of the $2^k$ logical
high-bit buckets, because the hash is surjective on $E_v$.
The present records occupy at most the first
$\lceil\lceil s/b\rceil/2^{p-k}\rceil$ buckets. Thus the
raw role reads at most $b\rho A^-$ true bits, where
\[
 \rho=2^{-k}
       \left\lceil\lceil s/b\rceil/2^{p-k}\right\rceil
       \le s/(bM)+2^{-k}+1/M.
\]
This overcounts repetitions and the unused part of the
last bucket, hence is a valid public upper.
Generate the distinct sorted offsets as before. For
each emitted physical offset in the Gray enumeration
maintain its logical image by XOR on a public column
of $J$. Sort offsets with their resulting payloads.
Then the logical address of $r+z$ is $Jr+Jz$.
Send only the true bits of each requested record in
canonical order. The client knows $r$, the same geometry
and the public cutoff, and reinstates the zeros.

The Walsh role uses the ordinary logical transform
of the padded input, and stores its fields as in fields.md. No rearrangement of stored input is needed.
The physical coefficient indexed by $u'$ is precisely
the logical coefficient at $J^{-T}u'$. Generate these
addresses by XOR on columns of $J^{-T}$ during the
physical annihilator Gray scan. The resulting physical coefficients are read via the
shared fields in fields.md. The stored logical
array is transformed into those fields during setup. The target's
logical address is mapped to physical by $J^{-1}$.
The same odd-ring identity therefore recovers the
exact requested true bit. The two local masks are
separately uniform, with no retained geometry.

Let
\[
 V=b\rho A^-+W_b2^{p-d}+h_b.
\]
There are two exact eligibility tests: the code/hash
tests above, and
$V^{800}<(14733/5000)^{800}u^{634}3^{400m}$.
The latter implies $V<(14733/5000)u^{317/400}N^\theta
\le(14733/5000)s^\theta$ since $\theta<317/400$, from $3^{200}<2^{317}$.
These tests use polynomial-size exact integers.
Use the exact passing candidates and selection order
in partition.md.

On the $N^\theta$ scale, its price, up to a uniformly
vanishing term, is at most
$(\mathcal A x+\mathcal B/x)(M/N)^\theta$
with $x=2^{d-\xi p}$. The ceiling choice gives
$x$ between $\sqrt{\mathcal B/(2\mathcal A)}$
and twice this value. By convexity the endpoint
maximum in that interval is
$(3/\sqrt2)\sqrt{\mathcal A\mathcal B}(M/N)^\theta$.
For $5/8<u\le3/4$ the three-bit label's coefficient
is $\sqrt{2W_3\kappa_3}\sqrt u$ on the enclosing scale.
The two-bit label's coefficient at $u>25/32$ is
$\sqrt{3W_{2,\mathrm{padded}}\kappa_3}\sqrt u$.

On the lower padded band both the three- and five-bit
labels are offered. Their phase centers
$\chi_b=\xi p+(1/2)\log_2(\mathcal B/\mathcal A)$
have difference $\chi_5-\chi_3=-\delta$ with
$2^{2\delta}=8W_3\kappa_5/(3W_5\kappa_3)$.
The 2000th power of this ratio exceeds $2^{1470}$,
and the ratio is below two. Thus $147/400<\delta<1/2$
and the alternating gaps are below $253/400$.
Use radii $39/100$ and $97/400$ about the three-
and five-bit centers, respectively. Their sum is
$253/400$, so one label always has an integer
dimension inside its radius. The squared continuous
coefficients on $\sqrt uN^\theta$ are
$(16/9)W_3\kappa_3$ and $(32/27)W_5\kappa_5$.
At those radii use $r_3=1310394/1000000$ and
$r_5=1183041/1000000$. Their 10000th powers exceed
$2^{3900}$ and $2^{2425}$ respectively. Each squared coefficient
times its squared rounding factor $((r_b+1/r_b)/2)^2$
is strictly below $(250141/100000)^2$, by rational arithmetic.
Thus the better padded price is at most
$(250141/100000)\sqrt uN^\theta$ up to a normalized term
vanishing uniformly, including the fixed header.

Relative to $u^{317/400}$, all three padded estimates
are strictly below $14733/5000$. Compare the exact
800th-power upper expressions
\[
 (250141/100000)^{800}(2000/1143)^{234},
 \qquad (2W_3\kappa_3)^{400}(8/5)^{234},
 \qquad (3W_{2,\mathrm{padded}}\kappa_3)^{400}(32/25)^{234}
\]
with $(14733/5000)^{800}$, which exceeds all three.
The chosen factor $\kappa_b>1+D$ absorbs the vanishing bucket
and moment errors uniformly. Thus an offered padded
candidate eventually passes and the selected bound
holds exactly at every finite selection.

The packed state factors are in fields.md.
The largest two-bit ratio is at the lower endpoint
$u=25/32$ and gives $(43/2)/(25/32)=688/25<891/32$
per true bit. The corresponding three- and five-bit
bounds at $u=1143/2000$ are $31000/1143$ and $6375/381$,
both below $891/32$. The raw copy has exactly $s$ bits.
The setup uses natural logical zero fill and the
charged field scans in fields.md.
