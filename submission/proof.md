# Linear-space quadratic-phase PIR on even Hamming balls

This protocol combines fixed-ternary quadratic-phase retrieval with a
different universe of database labels. The labels range over even weights
in a truncated Hamming ball. Such labels need no common weight. Their
pairwise differences are even and have bounded diameter, which is enough
for the quadratic-phase selector. This permits a square-root reduction in
the selector radius while storage stays linear. The resulting probe bound is
$$
O\!\left(n^{H_2(1/4)}2^{-c\sqrt{\log_2 n}}\right)
$$
for an absolute $c>0$. The formal declarations use the protected
grammar for products of powers of $n$ and $\log_2 n$.

The quadratic-phase method is from Henzinger and Ragavan's
[*Doubly-Efficient Private Information Retrieval from Modular Forms*,
Section 6](https://arxiv.org/abs/2611.11859). The previous fixed-ternary
submission used binomial-basis interpolation over $\mathbb F_3$ on the
full Boolean cube. Here the address domain, selector, and transform states
change. Even-weight differences eliminate the parity variable from the
selector, and the smaller diameter lowers its degree. For comparison, the
checked-out finite-difference reference encodes labels in a single
homogeneous layer to isolate their monomials. The argument here uses only
an even ball and distinguishes its labels by translated differences.

## 1. Uniform choice of labels

For $d=1,2,\ldots$, let $b_d=\lfloor d/2\rfloor-\lfloor\sqrt d\rfloor$.
Choose the least $d$ for which at least $n$ even subsets of $[d]$
have size at most $b_d$. A negative cutoff gives capacity zero.
Choose $D$ as the smallest nonnegative even integer at most $b_d$
such that $\sum_{0\le j\le D,\ j\ {\rm even}}\binom dj\ge n$,
and put $k=D/2$. Let $\Lambda=\{x(1),\ldots,x(n)\}$ be the first
$n$ such even subsets in increasing weight, then lexicographic order,
as indicator vectors in $\mathbb F_2^d$.

We prove that the parameter search terminates and uses
$d=\log_2 n+O(1)$. In dimensions tending to infinity, take all even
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
$d=\lceil\log_2 n\rceil+C_0$ suffices for every $n\ge2$, by taking
$C_0$ to cover the constant in the capacity bound and to put the
test dimension in its valid range. The algorithm does not need
$C_0$. It simply searches for the least feasible dimension. Also,
there are only $2^{d-1}$ even vectors, so $n\le 2^{d-1}$
at the chosen dimension. This proves both the claimed estimate and
the linear bound $2^d=O(n)$.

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
size at most $k$, as indicator vectors, in increasing weight and
then lexicographic order. For an offset it reads the two bits of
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

**Reconstruct.** Compute $A_0,\ldots,A_k$ using Pascal recurrence,
elimination in the displayed system, and the formula for $A_s$.
Return the field element
$$
\frac12\sum_{|u|\le k}A_{|u|}(-1)^{(r+\overline u)\cdot i}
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
binary scratch addressing. Lexicographic unranking first subtracts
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
and final writes for both roles cost $O(2^d d^2)=O(n\log^2 n)$.
The polynomial parameter calculation is absorbed in this bound.
Any temporary setup memory is discarded before answering.

Write $V=\sum_{s=0}^k\binom ds$. Exact total probes are $4V$,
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
both $O(d^4+Vd^2)$. Recomputing parameters at either party
is included. Replies can be buffered in $O(V+\mathrm{poly}(d))$
transient bits. Server reads outside the stated two-bit cells
are solely to fresh transient scratch, not persistent data.

Set $H=H_2(1/4)=2-\tfrac34\log_2 3$. Weighting the binomial
sum by $3^{-s}$ gives
$$
V\le3^k(4/3)^d =2^{Hd}\,3^{-(d/4-k)}.
$$
Since $D\le b_d$, $d/4-k\ge \lfloor\sqrt d\rfloor/2$.
Together with $d=\log_2 n+O(1)$ this proves
$V=O(n^H 2^{-c\sqrt{\log_2 n}})$ for some $c>0$.
For each fixed $A>0$, $2^{c\sqrt L}/L^A\to\infty$ as
$L\to\infty$, by taking logarithms and using
$(\log L)/\sqrt L\to0$. In particular $V=O(n^H(\log_2 n)^{-32})$.
The polynomial work in $d$ is absorbed by any of the positive
$n$-exponent envelopes used below.

## 5. Exact declared envelopes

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
| Total probes $T$ | $n^a(\log_2 n)^{-32}$ | $a$ |
| Maximum server storage $S$ | $n$ | 1 |
| Total communication $C$ | $n^a(\log_2 n)^{-32}$ | $a$ |
| Total preprocessing $P$ | $n(\log_2 n)^2$ | 1 |
| Total online server work $U$ | $n^a(\log_2 n)^{-30}$ | $a$ |
| Client work $L$ | $n^a(\log_2 n)^{-30}$ | $a$ |

The logarithmic powers do not affect the growth indices since
$\log_2\log_2 n/\log_2 n\to0$. All envelopes meet the protected
admission caps, in particular $a<9/10$. The exact rational upper
bound is closer to the same leading entropy constant. The change
in the proved operating regime is the stretched-logarithmic saving
with linear space, together with a larger storage constant at some
sizes than the full-cube scheme. There is no constant-probe claim.
