# Simultaneous coding bounds for Gray-order raw runs

In a Mersenne component put $q=p-2$, $k=2b-2$,
and split the logical quartet ordinal into $q-k$
high bits and $k$ low bits. The high bits specify
a radix region. The low bits are traversed in the
Gray order $G(0),\ldots,G(2^k-1)$ of radix.md.
A witness for $v\ne0$ translated by a local mask
contains the ordinals that agree with the mask on
positions where $c_H(v)$ is one, and is unrestricted
on all other positions. Let $D_v$ be its total
number of quartet ordinals. Let $F_{v,x}$ be its
total number of contiguous runs of quartet ordinals
in the physical Gray order, with separate runs
inside each region. Here $x$ denotes the low $k$
bits of the logical quartet mask. The number of
occupied regions is the same for all high mask
translations. Inside each occupied region the set
of low offsets depends only on $x$ and the $k$
low bits of the codeword. Thus $F_{v,x}$ depends
on the low mask $x$ alone, not on the high mask.
Write $D=\sum_{v\ne0}D_v$ and
$F_x=\sum_{v\ne0}F_{v,x}$. Each translated union
contains at most $D$ quartets and at most $F_x$
runs, since each maximal run contains a witness
run and a witness run lies in just one maximal run.

## Expected counts over random columns

Temporarily sample all $q$ free generator columns
independently and uniformly from $\mathbb F_2^d$.
For fixed nonzero $v$, its projected codeword bits
are independent and uniform. Therefore
$\mathbb E D_v=(3/2)^q$ and
$\mathbb E D_v^2=(5/2)^q$. The expected number of
eligible regions is $(3/2)^{q-k}$, independent
of the low selections.

For a fixed low mask $x$ and Gray vertex $a$,
the probability of inclusion in an eligible
region is $P(a)=2^{-\operatorname{wt}(a+x)}$.
Indeed each differing coordinate of $a$ and $x$
requires a zero code bit. Each Gray edge
$a,a'$ flips exactly one bit, so its endpoint
probabilities are in ratio $2:1$. Both endpoints
are present exactly when the more restrictive
endpoint is present, with probability
$(P(a)+P(a'))/3$. On any finite linearly ordered
set of vertices the number of selected runs equals
the number of selected vertices minus the number
of adjacent pairs both selected. In the Gray path,
summing the edge formula counts each internal
vertex twice and each endpoint once. Also
$\sum_a P(a)=(3/2)^k$, independent of $x$.
Hence the expected run count in one eligible region is
\[
 \tfrac13(3/2)^k+
       \tfrac13\bigl(P(G(0))+P(G(2^k-1))\bigr).
\]
Multiply by $(3/2)^{q-k}$ and sum over the $2^d-1$
messages. With $\mu=(2^d-1)(3/2)^q$ and
$\eta_x=\mathbb EF_x$, this proves
\[
 \eta_x\le \mu\bigl(1/3+(2/3)^{k+1}\bigr).
\]
The formula before the inequality gives the exact
rational means and the inequality uses $P(a)\le1$.

## Deterministic selection for every mask

Distinct nonzero messages give independent binary
functionals on a random generator column, so their
projected codewords are pairwise independent. This
holds after fixing any prefix of entire columns,
as all remaining columns are still independent and
uniform. Since $F_{v,x}^2\le D_v^2$, the initial
expected value of the nonnegative objective
\[
 (D-\mu)^2+\sum_{x\in\mathbb F_2^k}(F_x-\eta_x)^2
\]
is at most $(1+2^k)(2^d-1)(5/2)^q$. The variance
guard in proof.md makes this at most $\mu^2/p^2$.
Choose columns in increasing ordinal position,
always minimizing the conditional expectation of
this objective over the next column and breaking
ties by the least binary column. This gives
$|D-\mu|\le\mu/p$ and
$|F_x-\eta_x|\le\mu/p$ for every $x$
simultaneously.

For each candidate the conditional value is
the sum of the squared deviations of the conditional
means from their unconditional means and the
individual conditional variances over messages
and masks. Pairwise independence eliminates the
cross covariances. For one message, the moments
of the high eligible-region count are products of
the usual factors $3/2,5/2$ for unfixed bits
and factors $1,2,4$ for fixed bits.
Enumerate all completions of the low $k$ bits
consistent with the chosen columns. Their
projections for this message are equally likely.
For each completion and each $x$, scan the low
Gray order to count selected vertices and runs and
obtain their squares. The high count is conditionally
independent of the low selection, so multiplying the
corresponding conditional moments gives the exact
terms for $D_v$ and $F_{v,x}$. This uses
$2^{O(k)}\operatorname{poly}(p)$ short-bit work per
message and candidate. All numerators and denominators
have $O(p+d+k)$ bits. Because the packed branch
requires $p\ge\lceil\ell/2\rceil$ and $b=O(\log\ell)$,
these factors are polynomial in $p$. The total
is $2^{2d}\operatorname{poly}(p)$ short-bit work,
or $2^{2d}\operatorname{poly}(\ell)$ with charged
full addresses. All computations concern public
geometry alone.
