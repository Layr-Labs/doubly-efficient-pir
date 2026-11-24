# Sharp even-ball probe savings within a quasilinear table budget

The previous fixed-ternary construction indexes the database by even
weights in a truncated Hamming ball. It obtains a stretched-logarithmic
probe saving with linear storage. We keep its Walsh-transform protocol
and use the full admissible quasilinear storage budget to reach a
larger saving, while preserving or reducing the exact probe count of
the linear-space construction at every size. The public planner chooses
the best funded dimension and omits all zero selector coefficients.

Write $L=\log_2 n$ and $H=H_2(1/4)$. This proof establishes the exact
leading correction to the log of the planner's probe count:
$$
\log_2 T(n)
=HL-\left(\frac{\log_2 3}{2}+o(1)\right)\sqrt{L\ln L}.
$$
The submitted structured envelopes retain a finite inverse logarithmic
power and the same rational upper enclosure of $H$. The improvement
is the stronger probe guarantee, with an enlarged space envelope.

The quadratic-phase method is from Henzinger and Ragavan's
[*Doubly-Efficient Private Information Retrieval from Modular Forms*,
Section 6](https://arxiv.org/abs/2611.11859). The preceding fixed-ternary
and even-ball submissions supply the binomial-basis interpolation and
sign-modulated Walsh protocol. The new argument concerns uniform
parameter choice, zero coefficients, and the tail asymptotics for the
entire even ball.

## 1. Uniform choice of labels

For $d=1,2,\ldots$, let $b_d=\lfloor d/2\rfloor-\lfloor\sqrt d\rfloor$.
Let $d_0$ be the least $d$ for which at least $n$ even subsets of $[d]$
have size at most $b_d$. A negative cutoff gives capacity zero.
For $L_0=\lceil\log_2 n\rceil$, let
$m=\max(d_0,L_0+2\lfloor\log_2 L_0\rfloor)$. For each candidate dimension
$d$ in $[d_0,m]$, choose $D$ as the smallest nonnegative even integer
with $\sum_{0\le j\le D,\ j\ {\rm even}}\binom dj\ge n$, and put $k=D/2$.
Such a cutoff exists because $2^{d-1}\ge 2^{d_0-1}\ge n$; the latter
inequality follows from feasibility at $d_0$. Zero-extension sends
the predecessor's qualifying labels in dimension $d_0$ to labels
of the same weights in every searched dimension. Thus each cutoff
$D$ is at most the cutoff at $d_0$, which is at most $b_{d_0}<d_0/2$.
In particular $4k=2D\le d$, so the Pascal table through row $d$
covers the entire selector grid.

For each candidate build the selector coefficients $A_s$ as in
Section 3. Its exact probe count is $4\sum_{s:A_s\ne0}\binom ds$.
The planner uses the dimension with lowest such count, breaking ties
toward smaller dimension. The finally chosen $d,D,k$ determine
$\Lambda=\{x(1),\ldots,x(n)\}$ as the first $n$ qualifying even subsets
in increasing weight, then lexicographic order.
All of these choices are independent of the database and the target.

We prove that the parameter search terminates and that
$d_0=\log_2 n+O(1)$. In dimensions tending to infinity, take all even
integers $w$ with $d/2-2\sqrt d\le w\le d/2-3\sqrt d/2$.
For sufficiently large $d$, every such $w$ satisfies
$0\le w\le b_d$. There are $\Omega(\sqrt d)$ of them. For all such
$w$, Stirling bounds give uniformly
$\binom dw=\Omega(2^{dH_2(w/d)}/\sqrt d)$, since $w/d$ is
bounded away from 0 and 1 for large $d$. The binary entropy
$H_2$ has $H_2(1/2)=1$, derivative zero there and bounded second
derivative near $1/2$. Taylor's theorem therefore gives
$dH_2(w/d)\ge d-O(1)$ uniformly in that interval. The qualifying
even weights thus have total capacity $\Omega(2^d)$.
There is an absolute integer $C_0$ such that
$d=\lceil\log_2 n\rceil+C_0$ suffices when finding $d_0$ for every
$n\ge2$, by taking $C_0$ to cover the capacity constant and put the
test dimension in its valid range. The algorithm only searches for
the least feasible dimension and does not need $C_0$. The lower
bound $n\le 2^{d_0-1}$ gives the other direction. Thus
$d_0=L+O(1)$, and $m=L+2\log_2 L+O(1)$ for large $n$.
In particular $2^m=O(n(\log_2 n)^2)$. At $d=d_0$, the least feasible
even cutoff equals the predecessor's cutoff. The candidate set
therefore includes the predecessor's shape, with zero coefficients
pruned. This proves the exact-count comparison at every size.

## 2. Roles, state and messages

Define $E=\{x\in\mathbb F_2^d:\sum_j x_j=0\}$,
$R=\{y\in\mathbb F_2^d:y_d=0\}$, and $\overline u=u+u_d\mathbf1$,
where $\mathbf1$ is the all-ones vector. Then $\overline u\in R$ and
$\overline u\cdot x=u\cdot x$ for $x\in E$.
On even vectors, the first $d-1$ coordinates identify $x$ uniquely
because the last is determined by its parity. They also represent a
vector $y\in R$ uniquely because the last bit of $y$ is zero.
With these two representations, the dot product of $y$ and $x$
is the ordinary dot product on their first $d-1$ coordinates.
Write $Q(x)=\sum_{1\le j\le \ell\le d}x_j x_\ell$, as a binary
quadratic form. For $x,i\in E$ its polarization satisfies
$$
Q(x+i)+Q(x)+Q(i)=i\cdot x,
$$
because the polarization for arbitrary vectors is their dot product
plus the product of their parities.

**Preprocess.** Define $b(x(s))=DB[s]$, read as a ternary field
element, and define $b(x)=0$ on the other $x\in E$. Server role
$t\in\{0,1\}$ stores
$$
F_t(y)=\sum_{x\in E} b(x)(-1)^{tQ(x)+y\cdot x}\qquad(y\in R).
$$
Here the exponent is binary and the value is in $\mathbb F_3$.
Each array has $2^{d-1}$ elements, represented by two bits each.
There are $2^d$ persistent bits per server and $2^{d+1}$ in
aggregate. Public $n$ and server role are algorithm inputs. No
secret parameters, original database, or temporary setup arrays
remain in persistent state. Including $O(d)$ bits of optional
metadata would preserve the storage bound, and the protocol never
reads any such metadata during a query. Setup is deterministic.

**Query.** Given the one-based index $s$, compute $i=x(s)$.
Draw $d-1$ independent unbiased bits to obtain $r$ uniform in $R$.
Send $q_0=r$ and $q_1=r+\overline i$, using $d-1$-bit
messages. Keep $i,r$ privately until reconstruction.

**Answer.** Each server lists all offsets $u\subseteq[d]$ of
sizes $s\le k$ with $A_s\ne0$, as indicator vectors, in increasing
weight and then lexicographic order. For an offset it reads the two bits of
$F_t(q_t+\overline u)$ and appends them to its reply. A repeated
read would be counted each time. Lengths are implicit from $n$,
with no transmitted offset labels. This is one message from each
server and has no inter-server communication.

## 3. Sparse selector and reconstruction

For $0\le j\le k$ let $a_j\in\mathbb F_3$ be the solution to
$$
h(w)=\sum_{j=0}^k a_j\binom{w}{j}\pmod 3,\qquad
h(4v)=\mathbf1_{v=0}\quad(0\le v\le k).
$$
The binomial coefficient is computed as an integer coefficient
reduced modulo 3. In particular there is no division by a
factorial in the field. To prove the linear system is invertible,
apply the lower-triangular row transformation taking row $m$ to
the $m$-th forward difference at zero, with diagonal one. Over
the rationals the $j$-th column, $v\mapsto\binom{4v}{j}$, is a
polynomial of degree $j$ with leading coefficient $4^j/j!$.
Taking $m$ differences yields zero for $m>j$, and gives the
constant $4^j$ for $m=j$. The transformed entries are integers,
so reducing modulo 3 preserves the triangular shape and its
nonzero diagonal. This also covers $k=0$.

For an integer $s$ with $0\le s\le k$ define
$$
A_s=(-1)^s\sum_{j=s}^k a_j\,2^{-j}\binom{d-s}{j-s}
  \quad\text{in }\mathbb F_3.
$$
Then for each $z\in\mathbb F_2^d$,
$$
h(|z|)=\sum_{|u|\le k} A_{|u|}(-1)^{u\cdot z}.
$$
Indeed, the degree-$j$ elementary symmetric polynomial of the
Boolean coordinates of $z$ is $\binom{|z|}{j}$.
In the field each coordinate is $(1-(-1)^{z_\ell})/2$.
A product of signs indexed by a fixed size-$s$ set occurs
when that set lies in the chosen degree-$j$ support and the
constant is used in the other positions. This gives the displayed
number of supersets and the coefficient $A_s$.
The highest coefficient is nonzero: applying the $k$-th forward
difference to the target column gives $(-1)^k$, while the matching
matrix row has only its $4^k$ diagonal entry. Hence
$a_k=(-1)^k4^{-k}$ and $A_k=(-1)^k2^{-k}a_k\ne0$.

**Reconstruct.** Compute $A_0,\ldots,A_k$ using Pascal recurrence,
elimination in the displayed system, and the formula for $A_s$.
Return the field element
$$
\frac12\sum_{u:\,|u|\le k,\ A_{|u|}\ne0}A_{|u|}(-1)^{(r+\overline u)\cdot i}
  \left(F_0(r+\overline u)+(-1)^{Q(i)}
                      F_1(r+\overline i+\overline u)\right)
$$
as a database bit. To verify the formula, expand both transforms.
For $x\in\Lambda$, the relative phase of its coefficient in the
second term is
$(-1)^{Q(i)+Q(x)+\overline i\cdot x}=(-1)^{Q(x+i)}$.
Since $x+i\in E$, replacing $\overline u$ by $u$ in its dot
product with $x+i$ leaves the sign unchanged. Its resulting
coefficient is
$$
(-1)^{r\cdot(x+i)}\,h(|x+i|)\,\frac{1+(-1)^{Q(x+i)}}2 .
$$
For even $w=|x+i|$, the phase $Q(x+i)$ is the parity of
$w(w+1)/2$, which is zero precisely for $w$ a multiple of 4.
These differences also satisfy $w\le 2D=4k$.
The last factor cancels every $w$ outside those multiples.
On the multiples, the interpolating function is zero unless
$w=0$. At $w=0$, all factors equal one, and $x=i$.
The padded $x\notin\Lambda$ all have coefficient $b(x)=0$.
Correctness follows for every input and every mask, with no
inter-query state or database-dependent advice at the client.

For privacy, fix $n$, the database and a server role. Its
preprocessed state is deterministic and independent of the target.
Both query marginals are uniform in the same $R$, since adding
$\overline i$ permutes $R$. The full sequence of addresses,
returned data, intermediate work and reply bits is a deterministic
function of the fixed local state and the local query. Thus the
complete local view has exactly the same distribution for all
target indices. The proof applies to either server independently.

## 4. Uniform bit accounting and asymptotic bounds

All address, index and loop counters have $O(d)$ bits except
that some polynomial-size arrays use shorter scratch addresses.
Compute binomial counts by Pascal additions. Find
$\lfloor\sqrt d\rfloor$ by testing integer squares with ordinary
bit arithmetic; counts never exceed $2^d$ in the dimension
search. The search over dimensions can extend a single Pascal
triangle. For all dimensions through $d$, even a bound of
$O(d^4)$ bit operations suffices for the triangle, the checks of
the cutoffs, sums of counts and metadata computation, including
binary scratch addressing. Performing the selector calculation
for each candidate dimension, counting its nonzero shell sizes,
and comparing the exact counts takes $O(m^5)$ bit operations
including the parameter search. This uses at most $O(m)$ candidate
dimensions, a Pascal table and at most one $O(m^4)$ bit elimination
and coefficient calculation per dimension.
Lexicographic unranking first subtracts
the counts of earlier weights, then determines the target subset
by subtracting the binomial counts of completions for each next
candidate coordinate. It uses at most $O(d^2)$ $O(d)$-bit
comparisons and subtractions, within the same $O(d^4)$.

To initialize the transform for role $t$, fill a scratch or
output array of $2^{d-1}$ cells with zeros, and enumerate the first
$n$ supports, using combination iterators. For each chosen support
form its first-$(d-1)$-coordinate address and apply its phase sign
to the corresponding input bit. The integer weight determines
$Q(x)$ by its value modulo 4. With explicit scratch and array
addressing these steps use $O(2^d d^2)$ bit operations.
For each coordinate of the first-$(d-1)$-coordinate space,
perform all $2^{d-2}$ butterflies, replacing $(a,b)$ by
$(a+b,a-b)$ in address-bit order. Expansion over all processed
coordinates gives the stated Walsh transform with dot product
$y\cdot x$. The loop and array addresses of each butterfly take
$O(d)$ bit operations, including counters and the constant
number of reads and writes of two-bit cells. Thus the transforms
and final writes for both roles cost $O(2^d d^2)=O(n\log^4 n)$.
The polynomial parameter calculation is absorbed in this bound.
Any temporary setup memory is discarded before answering.

Write $V=\sum_{s:A_s\ne0}\binom ds$ for the chosen dimension. Exact total probes are $4V$,
and exact total communication is $2(d-1)+4V$. The client and
servers enumerate low-weight offsets with combination iterators
without scanning all masks. Projecting an offset and computing
its explicit query, read and output addresses cost at most
$O(d^2)$ bit operations per offset including scratch addressing.
The signs and accumulator operations in reconstruction have the
same bound. Building the selector requires Pascal recurrence
modulo 3 through row $d$, ordinary elimination on at most
$(d+1)$-square matrices, and $O(d^2)$ field operations for
the list $A_s$. With $O(d)$ bit address and counter work
per field operation, its total work is $O(d^4)$.
Thus the full client work and total online server work are
both $O(m^5+Vm^2)$. Recomputing parameters at either party
is included. Replies can be buffered in $O(V+\mathrm{poly}(d))$
transient bits. Server reads outside the stated two-bit cells
are solely to fresh transient scratch, not persistent data.

## 5. Sharp leading saving

We first estimate the number of even labels available at a given
distance below the middle layer. For any fixed $b>0$ let $D_b$ be
the greatest even integer at most $d/2-b\sqrt{d\ln d}$, and consider
large enough $d$ that this integer is nonnegative. Then
$$
2^{-d}\sum_{w\le D_b,\ w\ {\rm even}} \binom dw
    = d^{-2b^2+o(1)}.
\tag{1}
$$
For the upper bound, if $X$ is the sum of $d$ fair bits and $h\ge0$,
the exponential moment with $\lambda\ge0$ gives
$$
\Pr[X\le d/2-h]\le e^{-\lambda h}\cosh(\lambda/2)^d
   \le e^{-\lambda h+d\lambda^2/8}.
$$
Here $\ln\cosh(t)\le t^2/2$ follows by integration of $\tanh(t)\le t$
for $t\ge0$. Choosing $\lambda=4h/d$ gives the bound
$e^{-2h^2/d}$, which also bounds the tail restricted to even weights.
Taking $h=d/2-D_b$ gives the upper half of (1).
For the lower bound, use the even weights within $\sqrt d/\ln d$
below $D_b$. There are $\Theta(\sqrt d/\ln d)$ such weights.
Uniformly over this range the deviation is
$b\sqrt{d\ln d}+o(\sqrt{d\ln d})$. Stirling bounds and the expansion of
natural-log entropy at one half,
$h_{\rm ent}(1/2-x)=\ln 2-2x^2+O(|x|^3)$, give each such binomial
coefficient as $2^d d^{-2b^2-1/2+o(1)}$, with uniform $o(1)$.
This follows by multiplying the entropy by $d$ and retaining the
Stirling prefactor of order $d^{-1/2}$. Summing gives (1).

At $d=m$, the required density is $\Theta(m^{-2})$ by Section 1.
For fixed $0<b<1$, (1) gives enough labels for large $m$ at $D_b$,
whereas for fixed $b>1$ the count is too small. By minimality of the
feasible even cutoff, the deviation at $m$ is therefore
$$
m/2-D=(1+o(1))\sqrt{m\ln m}.
\tag{2}
$$
For every candidate $d$, we also have $n/2^d=\Omega(L^{-2})$.
If its cutoff satisfies $D<d/2$, applying the exponential moment
bound to $h=d/2-D$ gives $h\le\sqrt{d(\ln L+O(1))}$. In more detail,
$n/2^d\le e^{-2h^2/d}$ and $n/2^d\ge cL^{-2}$ with fixed $c>0$.
Rounding is already included in the actual integer $D$. If $D\ge d/2$
the positive part of the deviation is zero. This gives a uniform
bound for all the searched dimensions.

At $m$ put $k=D/2$. For each $s\le k$, the ratio of the preceding
binomial coefficient to the coefficient at weight $s$ is
$s/(m-s+1)$, which is at most $1/3$ for large $n$ by (2).
The probe count at $m$ is at most $4\sum_{s\le k}\binom ms
\le6\binom mk$. For $H=H_2(1/4)$, Taylor expansion in (2), using
$H_2'(1/4)=\log_2 3$ and bounded second derivative near one quarter,
together with Stirling bounds yields
$$
\log_2\binom mk
=HL-\left(\frac{\log_2 3}{2}+o(1)\right)\sqrt{L\ln L}.
$$
Indeed $m-L=O(\ln L)$, and the quadratic entropy remainder multiplied
by $m$ is $O(\ln L)$. The prefactor in the binomial coefficient
contributes only $O(\ln L)$ to the log. Both terms are
$o(\sqrt{L\ln L})$. The selected dimension costs no more than $m$.

For a matching lower bound on this planner's count, its final
dimension also satisfies $d=L+O(\ln L)$. Every candidate has
$k\ge\lfloor d/4-\sqrt{d(\ln L+C_1)}/2\rfloor$ for a fixed
constant $C_1$ by the uniform tail bound. The top coefficient
$A_k$ is nonzero, so there are at least $\binom dk$ probes even
after pruning. As $k\le d/2$, binomial coefficients increase up
to $k$, allowing the lower cutoff in this inequality to replace it.
The same Stirling and Taylor estimates at that lower cutoff give
the asserted matching leading correction. Thus the displayed
probe asymptotic holds for this dimension planner. This lower
bound concerns its exact read count and does not claim a lower
bound for arbitrary PIR protocols.

In particular $V=O(n^H(\log_2 n)^{-128})$ since
$\ln L=o(\sqrt{L\ln L})$. The same estimate would hold with any
fixed finite inverse logarithmic power. All polynomial work in
$m=O(\log n)$ is absorbed by the positive-exponent envelopes
declared next.

## 6. Exact declared envelopes

Let
$$
a=\frac{7520430552529828574906441356056916836440843379523818538573180567}
        {9269854968101831272075969142328821118659846194446517878133936074}.
$$
A rational certificate for $H<a$ follows by integrating
$\sum_{j\ge0} t^{2j}$ from 0 to $b$, for $b=1/3,1/2$.
With $s_b=2\sum_{j=0}^{255} b^{2j+1}/(2j+1)$ and
$e_b=2b^{513}/(513(1-b^2))$, we have
$s_b<\ln((1+b)/(1-b))<s_b+e_b$. It suffices to check
$3s_{1/2}>4(2-a)(s_{1/3}+e_{1/3})$, which is an exact
comparison of positive rational expressions. For example:

~~~python
from fractions import Fraction as F

a = F(
    7520430552529828574906441356056916836440843379523818538573180567,
    9269854968101831272075969142328821118659846194446517878133936074,
)
def s(b):
    return sum(2 * b**(2*j+1) / (2*j+1) for j in range(256))
b = F(1, 3)
e = 2 * b**513 / (513 * (1-b*b))
assert 3*s(F(1, 2)) > 4*(2-a)*(s(b)+e)
~~~

All six guarantees hold jointly in the same worst-case protocol.

| Resource | Big-O envelope | Growth index |
|---|---|---:|
| Total probes $T$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| Maximum server storage $S$ | $n(\log_2 n)^2$ | 1 |
| Total communication $C$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| Total preprocessing $P$ | $n(\log_2 n)^4$ | 1 |
| Total online server work $U$ | $n^a(\log_2 n)^{-126}$ | $a$ |
| Client work $L$ | $n^a(\log_2 n)^{-126}$ | $a$ |

The logarithmic powers do not affect the growth indices since
$\log_2\log_2 n/\log_2 n\to0$. All envelopes meet the protected
admission caps, in particular $a<9/10$. The exact rational upper bound equals the even-ball predecessor's
declared index. The change is a stronger asymptotic probe bound
and a pointwise probe-count guarantee, obtained with the allowed
larger storage. There is no constant-probe claim.

For example, at $n=2^{48}$ the earlier even-ball parameters give
121,982,191,984 bit probes. The selected dimension here is 57,
with $D=18$, and 42,613,824,496 bit probes. At this size the
dimension increases from 54 to 57. The counts follow from the
stated integer search and modulo-3 computation; the proof of
the universal envelopes does not rely on this example.
