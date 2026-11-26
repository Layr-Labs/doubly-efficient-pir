# A balanced padded component with one logical Walsh array

For a nonpower subproblem, write $n$ for its current true
length, $N=2^m$ for its enclosing power of two, and $u=n/N$. The selector in partition.md offers components
with the following public parameters:
[
\begin{array}{c|c|c}
u & b & M\ \hline
[35/64,5/8] &5&N/8\\
[35/64,3/4] &3&N/4\\
(49/64,1) &2&N/2 .
\end{array}
]
All have $s=n\le bM$, $M=2^p$ and $s/(bM)\ge1/2$.
Put $\mathcal A=s/M$, $\mathcal B=b+1$, and choose the
least nonnegative $d$ with
$4^d3^p\ge(\mathcal B/(2\mathcal A))4^p$,
by clearing denominators. It satisfies $d=\xi p+O(1)$
as $m$ tends to infinity, uniformly in these intervals.
Use $Q=2^b+1$ and the same punctured-flat code form.

## Uniform code and hash

Set $J_0=2^{\lfloor\xi p/2\rfloor}$ and
$k=\lfloor\xi p/4\rfloor$, using exact power-of-three
and power-of-four comparisons as in proof.md.
Let
[
 A^- = \sum_{v\ne0}2^{p-\mathrm{wt}(c(v))},\qquad
 A^+ = \sum_{v\ne0}2^{\mathrm{wt}(c(v))}.
]
Minimize the conditional expectation of $J_0A^-+A^+$
one column at a time. Both expectations for independent
uniform columns are $F=(2^d-1)(3/2)^p$. As before,
enumerate the next column and all nonzero messages,
now weighting the zero-count and one-count terms.
The cost is $2^{2d}\operatorname{poly}(p)$ bit operations; all sums have
$O(p)$ bits. The final code satisfies
$A^-\le(1+1/J_0)F$ and $A^+\le(J_0+1)F$.
Require $d\ge1$, $k\ge1$, $A^-<M$ and
$2^{k-1}A^+<M$ before using the component.
These hold eventually because
$A^-=O(M^\theta)$ and
$2^{k-1}A^+=O(M^{\theta+3\xi/4})=o(M)$.

For each nonzero $v$ put $E_v=\{z:z\odot c(v)=0\}$.
Choose $k$ binary hash rows that restrict independently
on every $E_v$. Suppose $j<k$ rows are already fixed
with this property. A uniform random new row falls in
their span on $E_v$ with probability
$2^{j-(p-\mathrm{wt}(c(v)))}$.
The sum over $v\ne0$ is $2^j A^+/M<1$.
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
invertible linear matrix $J$, with these rows at the
highest $k$ logical positions. The work is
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
[
 \rho=2^{-k}
       \left\lceil\lceil s/b\rceil/2^{p-k}\right\rceil
       \le s/(bM)+2^{-k}+1/M.
]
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

The Walsh role stores the ordinary transform of the
logical padded vector, in natural logical frequency
order. No rearrangement of stored input is needed.
The physical coefficient indexed by $u'$ is precisely
the logical coefficient at $J^{-T}u'$. Generate these
addresses by XOR on columns of $J^{-T}$ during the
physical annihilator Gray scan. Read the canonical
$(b+1)$-bit residues at those addresses.
The resulting reply consists of exactly the physical
Walsh coefficients used in proof.md. The target's
logical address is mapped to physical by $J^{-1}$.
The same odd-ring identity therefore recovers the
exact requested true bit. The two local masks are
separately uniform, with no retained geometry.

Let
[
 V=b\rho A^-+(b+1)2^{p-d}.
]
There are two exact eligibility tests: the code/hash
tests above, and
$V^{10}<(3267/1000)^{10}u^8 3^{5m}$.
The latter implies $V<(3267/1000)u^{4/5}N^\theta
\le(3267/1000)n^\theta$ since $\theta<4/5$.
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
For $5/8<u\le3/4$ the three-bit label therefore
has upper coefficient $2\sqrt{2u}$ on the enclosing
power scale, while the two-bit label at $u>49/64$
has upper coefficient $3\sqrt u$.

For $35/64\le u\le5/8$ both wider labels are legal.
Write $\chi_b=\xi p+(1/2)\log_2(\mathcal B/\mathcal A)$.
The dimension choice is the nearest integer to $\chi_b$
with a fixed lower tie. The two centers differ by
$\chi_5-\chi_3=-2\xi$, since $p_5=p_3-1$ and their
$\mathcal B/\mathcal A$ ratio is $3/4$.
Their integer grids, compared modulo one, have gaps
$2\xi$ and $1-2\xi$. Since $\xi<1/4$, for some label
$|d-\chi_b|\le (1-2\xi)/2=\theta-1/2$.
For each label the leading price is
$(4/3)\sqrt u(2^{d-\chi_b}+2^{\chi_b-d})$,
so the smaller upper is at most $(10\sqrt6/9)\sqrt u$.
This is a uniform estimate across both phase grids.

Relative to $u^{4/5}$ the three resulting upper
coefficients are strictly below $3267/1000$.
The precise comparisons after taking tenth powers
have left sides
\[
 (200/27)^5(64/35)^3,\qquad
 8^5(8/5)^3,\qquad
 3^{10}(64/49)^3.
\]
Each is strictly below $(3267/1000)^{10}$ by integer
multiplication. Uniform vanishing terms are absorbed
by these strict margins. Thus a padded trial passes
eventually on all permitted occupancies, and the exact
guard bounds every finite selected price.

The persistent state is only the $n$ true raw bits
and the $(b+1)M$ spectral bits. The latter equal
$3N/4$, $N$, or $3N/2$ in the three rows.
In all cases they are at most $2n$. Query geometry
costs $2^{2d}\operatorname{poly}(p)$ lower-order
work, and the offset, frequency and true-hit scans
cost $O(n^\theta\log n)$. Use the same charged packed
setup as setup.md with fixed residue widths up to six
bits and direct logical zero fill. There is one
logical transform and no hash-dependent reordering.
