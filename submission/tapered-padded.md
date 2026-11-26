## 56. Choosing the code for the real padded prefix

Use the 512-coefficient parity space of Section 46
on the low 32 coordinates at padded sizes with
record width $p\ge128$. The padded bit length is
$N=2^{p+1}$, the record universe size is $M=N/2$,
and the real bit length is $n$. For a candidate
generator of dimension $d$, let $A^-$ be the
full repeated raw volume. Define the repeated
weighted in-range count
\[
 W=\sum_{v\ne0}\sum_{\substack{x:\ x\odot c(v)=0}}
       \min\{2,\max(0,n-2x)\}.
\]
The actual raw maximum $B^{(2)}$ is no larger
than $W$. With $D=10^6$, choose the remaining
generator columns by conditional expectation
on $D W+2A^-$. Thus the truncated count is the
main objective, and the full moment is still
controlled for uniform generation.

Here is an exact charged column rule. At a
partially specified generator, fix a nonzero
message $v$. Each coordinate contributes a
factor $t_i$ to whether $x_i=1$ is compatible.
This is one if its known code bit is zero,
zero if its known bit is one, and $1/2$ if
the column is still uniformly random. The
value of $A^-$ for this message is the full
product of $1+t_i$. The two in-range parts
of $W$ are sums of $\prod_{i:x_i=1}t_i$ over
$x<\lfloor n/2\rfloor$ and $x<\lceil n/2\rceil$.
For either sum, use a highest-to-lowest
prefix scan along the cutoff, adding at
each one the product for the smaller branch
with its unrestricted lower factors. This
works with zero factors as well, using
direct products and sums without division.
For the column now being chosen, compute
the two candidate scalars for every $v$,
once with its new code bit zero and once
with that bit one. Their half sum is the
column-independent part, and half their
difference is the coefficient of
$(-1)^{v\cdot g}$ for a column $g$.
An integer Walsh transform over the message
space therefore chooses the least minimizing
column exactly, after clearing the common
power-of-two denominators. Integers have
$O(p)$ bits since their denominators are
bounded by a fixed power of $2^p$ and $D$
is fixed. Uniform bit work is
$2^d\operatorname{poly}(p)$, inside the
existing online envelope. As in Section 1,
taking a minimum never increases the
conditional expectation.

Let $\lambda(u)$ be the cumulative probability
below $u$ of a binary fraction whose digits
are independent and each equals one with
probability $1/3$. The distribution has no
atoms, because any fixed prefix of length
$b$ has probability at most $(2/3)^b$.
Put $u=n/N$. Under the initial random suffix
of the generator, the contribution of a
fixed high word of $x$ is weighted by
$2^{-\mathrm{wt}(x_{\mathrm{high}})}$
for each nonzero message. Its normalized
weight is exactly that high prefix's
Bernoulli probability. For the low 32
coordinates, the repeated volume is bounded
by $\kappa_{32,9}2^d(3/2)^{32}$ as in
Section 46. The high prefixes strictly
below the cutoff prefix permit every low
word, and the possible boundary prefix
can be upper bounded by permitting all
its low words too. The normalized boundary
mass is at most $(2/3)^{p-32}$.
The two bit-plane cutoffs differ from
$n/(2M)=u$ after division by $M$ by at
most $1/(2M)$. This adds at most two
boundary-prefix masses, uniformly in $n$.
Consequently the initial expectations satisfy
\[
\begin{split}
 A^-_{\rm init}&\le\kappa_{32,9}2^d(3/2)^p,\\
 W_{\rm init}&\le
     2\kappa_{32,9}2^d(3/2)^p(\lambda(u)+o(1)).
\end{split}
\]
These expectations exclude the zero message.
Since $W_{\rm init}\le2A^-_{\rm init}$,
the selected full raw volume is at most
$(D+1)A^-_{\rm init}$, and the selected
weighted count satisfies
\[
 W\le
  2\kappa_{32,9}2^d(3/2)^p
            (\lambda(u)+D^{-1}+o(1)).
\]
The errors are uniform in $u\in[1/2,1]$.

Try the dimensions $d_0'=\lfloor\xi p\rfloor$
and $d_0'+1$ when they satisfy the prefix,
residue dimension and rank tests of Section 46.
Both trials are available for every sufficiently
large width. Selective fixed nested layouts
from Sections 46, 48 and 52 apply without
adaptive selectors. For a candidate use
the exact public raw scan and the direct
probe and reply upper
$B^{(2)}+(1189/512)2^{p-d}$.
Its upload is the fixed $2p$ bits.
Generation and enumeration take
$O(n^\theta\log_2 n)$ bit operations.
Its state and setup have the same
$O(n)$ and $O(n\log_2 n)$ bounds.

With $w=1189/512$, the neighboring-dimension
crossing of Section 47 now applies to the raw
factor $\kappa_{32,9}(\lambda(u)+D^{-1}+o(1))$.
Its ratio to $w$ stays strictly between $1/4$
and one, using $\lambda(u)\in[2/3,1]$,
$(2/3)\kappa_{32,9}>w/4$, and
$(1+10^{-6})\kappa_{32,9}<w$.
Thus the crossing lies in $[1,2]$ and the
convex endpoint comparison holds, uniformly
at all sufficiently large widths. The
better trial has direct upper at most
\[
  2.640\,\sqrt{\lambda(u)+10^{-6}}\,N^\theta
      +o(N^\theta),
\]
using the strict rational square-root
coefficient certificate of Section 47.

## 57. A direct upper in terms of the real bit length

Compare the trials of Section 56 and a pure
power-partition trial to the selected plan
of Sections 1–55. At a non-power input, the
power partition uses one component of length
$2^j$ for each one bit of $n$, in decreasing
order of $j$. In each part use the complete
earlier power-size plan or the singleton
convention. The privacy, parsing and finite
client randomness are those of Section 51.
Use the sum of the previous direct bounds
on both probes and replies, with the exact
sum of uploads. There are $O(\log_2 n)$
parts. Plans for them are charged and their
nonoverlapping states are materialized only
if that trial is selected. At a power size
retain the earlier plan unchanged.

Compute a common lower witness $Q$ for
the old plan's worst probes and worst replies,
with exact upload $J$. For each component
use the public witness of Section 51 on its
actual code and representation, including
the coordinate order selected by Section 54.
The witnesses of disjoint components can be
summed by Section 51's full-support dummy
indices and independent masks. A noncompact
variable mode or a compact mode for which
no other witness applies can use its raw
lower. Those modes have bounded widths.
Fixed modes have exact witnesses for large
widths, since their raw unions are $o(M)$.
Binary components use the lower in Section 32.
The actual upper-minus-lower gap for a
binary component of padded length $N_j$
is at most $0.00072N_j^\theta+O(1)$
by Section 50. Those bounds also apply to
any earlier binary subplan inside a component.
The sum of $N_j^\theta$ over the final
components is at most $N^\theta/(\sqrt3-1)$
by the same geometric bound as Section 32.
The order and storage refinements do not
increase the gap for any large nonbinary
component, whose count is exact. Therefore
the actual earlier worst probes are at most
\[
                   Q+0.0010N^\theta+o(N^\theta).
\]
The strict numeric inequality is
$0.00072/(\sqrt3-1)<0.0010$.

A trial with direct upper $V$ and upload
$J'$ is accepted only if $V<Q$ and
$V+J'\le Q+J$. Choose the qualifying trial
of least $V$, then least state, then a fixed
public trial order. This strictly reduces
actual probes when a new trial is chosen
and does not increase worst-case communication.
It can use a larger fixed linear storage
constant. When any available trial fails
a guard, $Q$ is at most that trial's upper
plus $O((\log_2 n)^2)$, since that expression
bounds the difference of uploads. Thus if
the best direct trial fails, the final
actual count is still at most its upper
plus $0.0010N^\theta+o(N^\theta)$.
This conclusion also holds if that trial
passes, since the chosen direct upper is
then no larger.

Let $\sigma(n)=\sum_{j:\ \mathrm{bit}_j(n)=1}2^{j\theta}$.
The power trial has direct upper at most
$2.642\sigma(n)+O(1)$.
For a sufficiently large power-size part,
the direct upper used in Section 47 is
below $2.642$ times that part's length to
the power $\theta$. On a fixed branch the
lower witness is exact, and on a binary
part the direct upper $B+2R$ is within
$R/2000$ of its witness. Thus the same
guard analysis proves the direct upper
even when a fixed trial is declined.
The layout changes do not alter it.
All smaller power sizes occur at most
once each and contribute $O(1)$ to the
error in the sum. Combining both trials
gives
\[
 \frac{T(n)}{N^\theta}\le
 \min\left(2.642\,\frac{\sigma(n)}{N^\theta},
            2.640\,\sqrt{\lambda(u)+10^{-6}}\right)
         +0.0010+o(1).
\]

Here is a finite rational certificate
which converts this bound to the real
length. If $u\in[q/4096,(q+1)/4096)$
for $2048\le q<4096$, put $b=577351/10^6$.
It strictly exceeds $1/\sqrt3$ by squaring.
Thus $\sigma(n)/N^\theta$ is at most
the sum of $b^{12-i}$ over the set bits
$i=0,\ldots,11$ of $q$, plus
$b^{13}/(1-b)$ for the possible later bits.
The cumulative upper for $\lambda(u)$
is $\sum_{x=0}^q2^{12-\mathrm{wt}(x)}/3^{12}$.
Also $\theta<4/5$ by $3^5<2^8$,
so $u^\theta\ge(q/4096)^{4/5}$.
For every such prefix the rational
upper computed below, including a
margin $0.0012$ for the gap and
uniform vanishing errors, is less than
$3.29(q/4096)^{4/5}$. All comparisons
in this certificate use integer arithmetic.

~~~python
from fractions import Fraction as F
from math import isqrt

b = F(577351, 10**6)
assert 3*b*b > 1
extra = b**13/(1-b)
prefix = 0
for q in range(4096):
    prefix += 2**(12-q.bit_count())
    if q < 2048:
        continue
    s = extra + sum(b**(12-i) for i in range(12) if q >> i & 1)
    x = F(prefix, 3**12) + F(1, 10**6)
    r = F(isqrt(x.numerator*10**12 // x.denominator)+1, 10**6)
    assert r*r > x
    upper = min(F(2642,1000)*s, F(2640,1000)*r) + F(12,10000)
    assert upper**5 < F(329,100)**5 * F(q,4096)**4
~~~

Hence for every sufficiently large integer $n$
the final direct worst-case probe bound is
$T(n)<3.29n^\theta$, jointly with the earlier
$2.641N^\theta$ upper which follows from the
no-increase guard. At a power size the
earlier upper is already stronger.
All candidate planning is charged, with
geometric sums for the power parts.
Their setup costs sum to $O(n\log_2 n)$.
If the power split is selected, its largest
part has length at least $n/2$, so the
actual worst case still has order $n^\theta$.
A chosen padded trial has the same lower
order from its nonempty fixed Walsh branch.
The online bounds remain $O(T(n)\log_2 n)$,
and all six structured expressions and their
exact indices are unchanged. Perfect
correctness and complete one-server view
privacy hold on each branch.
