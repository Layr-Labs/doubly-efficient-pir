# A balanced padded component with one logical Walsh array

For a nonpower subproblem of current true length $s$,
let $N=2^m$ be its enclosing power and $u=s/N$.
The selector in partition.md offers these components:
\[
\begin{array}{c|c|c}
u & b & M\\ \hline
[663/1000,2/3) &6&N/8\\
[2/3,3/4] &3&N/4\\
[5/6,1) &4&N/4 .
\end{array}
\]
All have $s\le bM$, $M=2^p$ and true occupancy at
least one half of physical capacity.
Set $\mathcal A=(s/M)\kappa$ and $\mathcal B=W_b$
with $\kappa=100001/100000$ and widths in block-slots.md, and choose the least nonnegative
$d$ with $4^d3^p\ge(\mathcal B/(2\mathcal A))4^p$.
It is $\xi p+O(1)$ uniformly. Use the unrestricted binary code and hash
map below.

## Uniform code and hash

Set $J_0=2^{\lfloor\xi p/2\rfloor}$ by exact power-of-three
and power-of-four comparisons. Let $k$ be the least
nonnegative integer with $B=2^k\ge2^{24}p$,
and let $H_b=(b+1)B$.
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
Require $d\ge1$, $A^-<M$, $k\le p-d$, $2H_b\le s$,
and $2^{k-1}A^+<M$. These hold eventually:
$A^-=O(M^\theta)$, $A^+=O(M^{\theta+\xi/2})$
and $2^k=O(p)$. The same estimates hold for the full
components using this code objective.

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
of the padded input and stores one array of slots
as in block-slots.md. No rearrangement of stored input is needed.
The physical coefficient indexed by $u'$ is precisely
the logical coefficient at $J^{-T}u'$. Generate these
addresses by XOR on columns of $J^{-T}$ during the
physical annihilator Gray scan. Apply the slot rule to the translated coordinates,
using each physical frequency tag for its shift. Setup
counts the needed frequencies with that same map. The target's
logical address is mapped to physical by $J^{-1}$.
The same odd-ring identity therefore recovers the
exact requested true bit. The two local masks are
separately uniform, with no retained geometry.

Let
\[
 V=b\rho A^-+W_b2^{p-d}+H_b.
\]
There are two exact eligibility tests: the code/hash
tests above, and
$V^{800}<(7997/2500)^{800}u^{634}3^{400m}$.
The latter implies $V<(7997/2500)u^{317/400}N^\theta
\le(7997/2500)s^\theta$ since $\theta<317/400$, from $3^{200}<2^{317}$.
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
The three coefficients on $\sqrt uN^\theta$
are $\sqrt{(4/3)W_6\kappa}$, $\sqrt{2W_3\kappa}$
and $\sqrt{2W_4\kappa}$ respectively.
Divide by $u^{317/400}$ relative to the enclosing
scale and use the lower endpoint of each band
because $u^{1/2-317/400}$ decreases. In each case
the 800th-power comparison below is strict:
\[
 \max\big\{
 ((4/3)W_6\kappa)^{400}(1000/663)^{234},
 (2W_3\kappa)^{400}(3/2)^{234},
 (2W_4\kappa)^{400}(6/5)^{234}
 \big\} <(7997/2500)^{800}.
\]
This follows by exact rational powering and
clearing denominators. The conservative factor
$\kappa>1$ absorbs the vanishing bucket and
moment error. The header is $O(p)$, which is
uniformly negligible relative to the strict rate
margin. The code/hash and header guards then all
pass eventually, and the exact rate guard certifies
every finite selected component.

The padded Walsh factors $(b+1)M/s$ are at most
$(7/8)/(663/1000)=875/663<3/2$,
$1/(2/3)=3/2$ and $(5/4)/(5/6)=3/2$
respectively. Shift headers are stored in raw state.
