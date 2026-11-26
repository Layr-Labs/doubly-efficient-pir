# A balanced padded component with one logical Walsh array

For a nonpower subproblem of current true length $s$,
let $N=2^m$ be its enclosing power and $u=s/N$.
The selector in partition.md offers these components:
\[
\begin{array}{c|c|c}
u & b & M\ \hline
[9/16,3/4] &3&N/4\\
(49/64,1) &2&N/2 .
\end{array}
\]
All have $s\le bM$, $M=2^p$ and true occupancy at
least one half of physical capacity.
Set $\mathcal A=(s/M)\kappa$ and $\mathcal B=e/4$
using fields.md, and choose the least nonnegative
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
Require $p\ge8$, $p-d\ge2$, $d\ge1$, $k\ge1$,
$A^-<M$ and $2^{k-1+8}A^+<M$ before choosing
this component.
These hold eventually because
$A^-=O(M^\theta)$ and
$2^{k-1+8}A^+=O(M^{\theta+3\xi/4})=o(M)$.

For each nonzero $v$ put $E_v=\{z:z\odot c(v)=0\}$.
Choose $k$ suffix hash rows that restrict independently
on the free suffix coordinates of every $E_v$. Suppose $j<k$ rows are already fixed
with this property. Let $F_v$ be the number of free suffix coordinates of $E_v$.
A uniform new suffix row falls into their restricted span
with probability $2^{j-F_v}$. As $F_v\ge p-\mathrm{wt}(c(v))-8$,
the sum of these probabilities is at most $2^{j+8}A^+/M<1$.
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
invertible suffix map, leaving the first eight positions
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
two-level fields in fields.md. The stored logical
array is transformed into those fields during setup. The target's
logical address is mapped to physical by $J^{-1}$.
The same odd-ring identity therefore recovers the
exact requested true bit. The two local masks are
separately uniform, with no retained geometry.

Let
\[
 V=b\rho A^-+(e/4)2^{p-d}.
\]
There are two exact eligibility tests: the code/hash
tests above, and
$V^{10}<(3049/1000)^{10}u^8 3^{5m}$.
The latter implies $V<(3049/1000)u^{4/5}N^\theta
\le(3049/1000)n^\theta$ since $\theta<4/5$.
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
For the three-bit label, this gives
$\sqrt{(13/2)\kappa}\sqrt u$ on the enclosing power scale.
For the two-bit label it gives $\sqrt{(15/2)\kappa}\sqrt u$.
The strict factor $\kappa>1+D$ absorbs the vanishing
raw errors from $1/J_0$ and the finite bucket widths.
Relative to $u^{4/5}$ the two resulting bounds are
strictly below $3049/1000$: after taking tenth powers
compare
\[
 ((13/2)\kappa)^5(16/9)^3
 \quad\hbox{and}\quad
 ((15/2)\kappa)^5(64/49)^3
\]
with $(3049/1000)^{10}$. Both comparisons follow
by integer multiplication. Thus all padded guards
pass eventually throughout their occupancy bands.

The persistent state is only the $s$ true bits and the
fields counted in fields.md. It is at most $66(N/4)$
spectral bits in the three-bit case and $33(N/2)$ in
the two-bit case. The packed setup uses natural
logical zero fill and the charged field scans in fields.md.
The padding introduces no stored raw duplicate.
