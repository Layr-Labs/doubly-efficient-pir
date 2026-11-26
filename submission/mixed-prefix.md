## 60. Stop the power partition at a selected tail

At a non-power size also test a plan with the full
earlier power-size protocol for a prefix of the
nonzero binary digits of $n$, followed by one
weighted-prefix record component for its tail.
If the first set digit left in the tail is at
position $j$ in $u=n/N$, the padded tail length
is $N_a=2^{m-j+1}$. Its real length $a$ satisfies
$a/N_a\in[1/2,1)$. This convention allows a
power-size tail to use the doubled virtual domain.
The construction of Section 56 and its uniform
weighted-volume estimate use just that interval
and remain valid. Omit the tail trial if its
record width is below 128. Otherwise try its two
adjacent dimensions and the fixed nested layouts.
The first set digit gives the original weighted
whole-size trial. Keep the pure power partition
as another trial.

Compute the prefix power plans once and keep
sums of their bounds and fixed uploads.
The candidate tail sizes decrease geometrically.
The summed trial generation work remains
$O(n^\theta\log_2 n)$ including all raw scans
and explicit addresses. Only the chosen states
are materialized. Their setup is $O(n\log_2 n)$
and their persistent lengths are $O(n)$.
Use the full-support dummies, independent
masks and parsing of Section 51. Its exact
correctness, privacy and additive maximum
arguments also hold for these parts.

Compare to the actual publicly selected plan of
Sections 1–59. The same valid witness sum $Q$
for probes and reply length, and exact upload
$J$, are as in Section 57. A prior weighted trial
has an exact witness at sufficiently large widths
because its full repeated volume is $O(N^\theta)$
and a legal target outside the raw union exists.
If the prior pure power partition was selected,
its witness gap is bounded by the sum over the
geometric sizes. The small code replacements of
Section 58 have bounded component width, so their
effect on the witness gap is at most polylogarithmic
even with the number of parts counted.
Thus the bound on the previous actual worst
probes is still $Q+0.0010N^\theta+o(N^\theta)$.

A trial with direct upper $V$ and upload $J'$
passes only if $V<Q$ and $V+J'\le Q+J$.
Choose the least direct upper among those passing,
breaking ties as in Section 57. If none passes,
keep the earlier plan. This strictly reduces
actual worst probes when selecting a new plan
and preserves worst-case communication.
It may use a larger fixed linear Walsh state
constant for the strict improvement.
For any failed trial, the difference between
its upper and the old lower witness in the
unfavorable direction is at most
$O((\log_2 n)^2)$ from uploads.
The selected actual probe count is consequently
at most the minimum direct trial upper plus
$0.0010N^\theta+o(N^\theta)$.
This holds as well when the least-upper trial
passes.

## 61. A uniform real-length bound for the mixed cuts

Fix an interval $[q/2^\ell,(q+1)/2^\ell)$
for the fraction $u=n/N$, with the $\ell$
binary digits of $q$ ordered from most
significant. If a set digit $j$ of that
word is the first one in the tail, the earlier
set digits give powers with normalized scale
$3^{-t/2}$ at each digit $t<j$. Their total
direct upper is at most
\[
       2.642\,N^\theta\sum_{t<j} q_t3^{-t/2}
\]
for sufficiently large $n$, from the direct
power-size proof of Section 57. The tail
has $N_a^\theta/N^\theta=3^{-(j-1)/2}$.
Put $r=q\bmod 2^{\ell-j+1}$. Its size fraction
is below $(r+1)/2^{\ell-j+1}$, so its biased
upper mass is the exact CDF
\[
       D=\sum_{x=0}^{r}\frac{2^{\ell-j+1-\mathrm{wt}(x)}}
                                     {3^{\ell-j+1}} .
\]
On the scale $N^\theta$ the weighted tail adds
at most $2.640\,3^{-(j-1)/2}\sqrt{D+10^{-6}}+o(1)$
by Section 56. Since the certificate below has
bounded $\ell$, its selected tail trials are all
available at sufficiently large widths.
The pure-power option also uses the geometric
tail bound of Section 57.

The [explicit mixed-cut witnesses](mixed-certificate.md)
cover $1/2\le u<1$ in 27 adjacent dyadic intervals.
They bound the direct trial upper plus $0.0012$
on the scale $N^\theta$ by $3.185u^\theta$.
The margin absorbs the proved witness gap
and vanishing terms. It follows that
$T(n)<3.185n^\theta$ for every sufficiently
large $n$. Power sizes retain the earlier
stronger rate. The separate $2.641N^\theta$
bound is preserved by the actual no-increase
guard of Section 60.
If a mixed plan is selected, its head has
size at least $n/2$ or the single weighted
component has virtual size of order $n$.
The actual worst case remains $\Theta(n^\theta)$.
The same six structured envelopes and exact
growth indices hold.
