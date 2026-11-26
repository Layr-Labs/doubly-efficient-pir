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

Temporarily sample the highest $w=q-u$ columns
independently and uniformly from the fixed coordinate
subspace $V$ spanned by the first $r_{\rm code}$ binary
unit vectors of the message dual. Sample the lowest
$u$ columns independently and uniformly from
$\mathbb F_2^d$, independently of the high columns.
Call a message regular if its pairing with $V$ is
nonzero. For a fixed regular message, every projected
bit is independent and uniform. Therefore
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
Multiply by $(3/2)^{q-k}$ and sum over the
regular messages. Write $a_1=2^{d-r_{\rm code}}(2^{r_{\rm code}}-1)$
for their number, $a_0=2^{d-r_{\rm code}}-1$ for the
other nonzero messages, and $\mu=(2^d-1)(3/2)^q$.
The exact regular means are $\mu_1=a_1(3/2)^q$ and
$\eta_{x,1}=\mathbb EF_{x,1}$, writing $F_{x,1}$ for
the regular sum. Thus $\mu_1\le\mu$ and \[
 \eta_{x,1}\le \mu\bigl(1/3+(2/3)^{k+1}\bigr).
\]
The formula before the inequality gives the exact
rational means and the inequality uses $P(a)\le1$.

## Joint conditional variance with a restricted prefix

For each regular message write its count as $W_v G_v$,
where $W_v$ is the number of permitted high $w$-bit
prefix assignments, and $G_v$ is the count of low
suffix quartets or of low suffix runs for a fixed
mask $x$. This factorization holds because $k\le u$,
so the radix regions never cross a prefix group.
Condition on all high columns. For distinct
regular messages, the low projected words are
pairwise independent, since the low generator
columns are unrestricted. Each $G_v$ has the same
first moment $m_G$ and variance at most $(5/2)^u$,
as the run count is at most the quartet count.
Also $m_G\le(3/2)^u$. The expected conditional
variance of the summed regular counts is at most
$a_1(5/2)^q$, since
$\mathbb E W_v^2=(5/2)^w$ on regular messages.

The conditional mean of the sum is
$m_G\sum_{\rm reg} W_v$. All regular messages
sharing a restriction to $V$ have the same $W_v$,
and every class has size $2^{d-r_{\rm code}}$.
For distinct nonzero restrictions the high words
are pairwise independent. Thus the variance of
the summed regular count, by total variance,
is at most
\[
 V_* = a_1(5/2)^q
    +2^{2(d-r_{\rm code})}(2^{r_{\rm code}}-1)
                       (5/2)^w(3/2)^{2u}.
\]
This applies to both the quartet count and each
fixed-mask run count.

On the remaining nonzero messages every high
projected bit is zero. Let $D_0$ be their total
quartet count, with mean $a_0 2^w(3/2)^u$.
Their run count is at most $D_0$ for every mask.
Let $D_1$ be the regular quartet sum. Minimize
by conditional expectations the nonnegative
objective
\[
 {\cal H} =
 \frac{(D_1-\mu_1)^2+
       \sum_{x\in\mathbb F_2^k}(F_{x,1}-\eta_{x,1})^2}{\mu^2}
            +\frac{D_0}{\mu}.
\]
The public moment test is
\[
 (1+2^k)V_*/\mu^2 + a_0 2^w(3/2)^u/\mu\le 1/p^2.
\]
The initial expectation is at most this left
side. Choose first the high columns in increasing
ordinal position from $V$, then the low columns
in increasing ordinal position from the full
dual, always taking the least minimizer.
Consequently $|D_1-\mu_1|\le\mu/p$,
$|F_{x,1}-\eta_{x,1}|\le\mu/p$ simultaneously,
and $D_0\le\mu/p^2$. This gives the bounds in
proof.md.

For each candidate high column, all low columns
are still unfixed. The conditional variances use
the same decomposition just given, with exact
mean and variance of $G_v$ and the conditional
first and second moments of $W_v$ for the
partially fixed high columns. The covariance
among different restriction classes is still
zero. Conditional first and second moments of a
high weight factor are products over its assigned
or random bits, with factors $1,2,4$ or $3/2,5/2$.
For each candidate low column, all high factors
are fixed. Pairwise independence of the remaining
low projected bits across distinct messages then
allows the individual variances to be summed.
For any partial low assignment, enumerate the
unfixed low $k$ bits of a witness and scan their
Gray path for every $x$ to compute the local
first and second moments of the number of
vertices and runs. The other low positions
are independent high-region factors within the
suffix, computed by the same products as before.
The conditional term in $D_0$ uses the individual
first moments. All conditional expectations
are exact rationals with $O(p+d+k)$-bit numerators
and denominators after denominator clearing.
There are at most $2^d$ candidates per column,
each using at most $2^d-1$ terms with
$2^{O(k)}\operatorname{poly}(p)$ bit work per term.
Since $p\ge\lceil\ell/2\rceil$ and $k=O(\log\ell)$,
the full work is $2^{2d}\operatorname{poly}(p)$,
or $2^{2d}\operatorname{poly}(\ell)$ with full
addresses. All columns are public.

## Eventual passage of the moment test

The normalized terms of $V_*/\mu^2$ are
$O(2^{-d}(10/9)^q)$ and
$O(2^{-r_{\rm code}}(10/9)^w)$. The remaining
term in the moment test is
$O(2^{-r_{\rm code}}(4/3)^w)$.
These estimates follow by expanding $\mu$
and $a_0,a_1$. The comparisons
\[
 \xi>1/5,\quad \log_2(10/9)<1/5,\quad
 2\xi=\log_2(4/3)<52/125
\]
follow from $3^5<2^8$, $10^5<2\cdot9^5$,
and $2^{198}<3^{125}$, respectively.
From $w\le(41/100)p$ and
$r_{\rm code}=(43/250)p+O(1)$,
the second and third normalized terms decay
exponentially because
$(41/100)(52/125)<43/250$.
The first decays by $d=\xi p+O(1)$.
The factor $1+2^k$ is $2^{o(p)}$ in the
guarded large components. This proves the
moment test eventually and uniformly.
Also the seed condition in rotations.md holds
eventually since $u-2d-r_{\rm code}$
grows linearly, by $59/100>52/125+43/250$.
