# A balanced padded component with one logical Walsh array

For a nonpower subproblem of current true length $s$,
let $N=2^m$ be its enclosing power and $u=s/N$.
The selector in partition.md offers these components:
\[
\begin{array}{c|c|c}
u & b & M\\ \hline
[1439/2500,5/8] &5&N/8\\
[1439/2500,3/4] &3&N/4\\
(25/32,1) &2&N/2 .
\end{array}
\]
All have $s\le bM$, $M=2^p$ and true occupancy at
least one half of physical capacity.
Set $\mathcal A=(s/M)\kappa$ and $\mathcal B=W_b$
with $\kappa=100001/100000$ and widths in planes.md, and choose the least nonnegative
$d$ with $4^d3^p\ge(\mathcal B/(2\mathcal A))4^p$.
It is $\xi p+O(1)$ uniformly. Use an unrestricted binary code and an invertible hash
map as specified below.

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
one column at a time as in proof.md, but computing both
moments. Both initial expectations equal
$F=(2^d-1)(3/2)^p$, by independent fair code bits.
The cost is $2^{2d}\operatorname{poly}(p)$ bit operations; all sums have
$O(p)$ bits. The final code satisfies
$A^-\le(1+1/J_0)F$ and $A^+\le(J_0+1)F$.
Require $p\ge5$, $d\ge1$, $k\ge1$, $A^-<M$
and $2^{k-1}A^+<M$.
These hold eventually because
$A^-=O(M^\theta)$ and
$2^{k-1}A^+=O(M^{\theta+3\xi/4})=o(M)$.

For each nonzero $v$ put $E_v=\{z:z\odot c(v)=0\}$.
Choose $k$ hash rows that restrict independently
on the free coordinates of every $E_v$. Suppose $j<k$ rows are already fixed
with this property. Let $F_v$ be the number of free coordinates of $E_v$.
A uniform new row falls into their restricted span
with probability $2^{j-F_v}$. Here $F_v=p-\mathrm{wt}(c(v))$,
so the sum of the probabilities is at most $2^j A^+/M<1$.
Choose the new row one bit at a time by minimizing
the conditional expectation of the number of failures,
choosing zero on a tie. To compute each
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
Use this induction for each row. Complete the hash rows
by greedily taking the least independent coordinate unit
until there are $p$ rows. Define the invertible map $J$
with the hash rows in its highest $k$ logical positions. The work is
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
of the padded input, and stores the bit planes and directory in planes.md. No rearrangement of stored input is needed.
The physical coefficient indexed by $u'$ is precisely
the logical coefficient at $J^{-T}u'$. Generate these
addresses by XOR on columns of $J^{-T}$ during the
physical annihilator Gray scan. Apply the selected bit-plane mode at those logical indices.
The layout chooses it using the physical-mask directory. The target's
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
$V^{800}<(58309/20000)^{800}u^{634}3^{400m}$.
The latter implies $V<(58309/20000)u^{317/400}N^\theta
\le(58309/20000)s^\theta$ since $\theta<317/400$, from $3^{200}<2^{317}$.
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
is $\sqrt{2W_3\kappa}\sqrt u$ on the enclosing scale.
The two-bit label's coefficient at $u>25/32$ is
$\sqrt{3W_2\kappa}\sqrt u$.

On the lower padded band both the three- and five-bit
labels are offered. Their phase centers
$\chi_b=\xi p+(1/2)\log_2(\mathcal B/\mathcal A)$
have difference $\chi_5-\chi_3=-\delta$ with
$2^{2\delta}=8W_3/(3W_5)$.
The 12500th power of this ratio exceeds $2^{9547}$,
and the ratio is below two. Thus $38188/100000<\delta<1/2$
and the alternating gaps are below $61812/100000$.
Use radii $38768/100000$ and $23044/100000$ about the three-
and five-bit centers. Their sum is $61812/100000$, so one
label has an integer dimension inside its radius.
The squared continuous coefficients on $\sqrt uN^\theta$
are $(16/9)W_3\kappa$ and $(32/27)W_5\kappa$.
At those radii use $r_3=13082879/10000000$ and
$r_5=11731928/10000000$. Their 100000th powers exceed
$2^{38768}$ and $2^{23044}$ respectively. Each squared
coefficient times $((r_b+1/r_b)/2)^2$ is strictly
below $(6201/2500)^2$ by exact rational multiplication.
Hence the better price is at most
$(6201/2500)\sqrt uN^\theta$ plus a uniformly
vanishing normalized term including the header $h_b$.

Relative to $u^{317/400}$, the three padded estimates
are all strictly below $58309/20000$. The exact
800th-power comparisons are
\[
 \max\big\{
 (6201/2500)^{800}(2500/1439)^{234},
 (2W_3\kappa)^{400}(8/5)^{234},
 (3W_2\kappa)^{400}(32/25)^{234}
 \big\} < (58309/20000)^{800}.
\]
The factor $\kappa>1$ absorbs the vanishing moment
and bucket errors. Therefore an offered candidate
eventually passes and a selected candidate satisfies
the exact guard at every length.

The padded Walsh state factors are at most
$(7/2)/(25/32)=112/25$ for label two,
$(10/4)/(1439/2500)=6250/1439$ for label three,
and $(16/8)/(1439/2500)=5000/1439$ for label five.
All are below $147/32$. There are no raw-role headers.
