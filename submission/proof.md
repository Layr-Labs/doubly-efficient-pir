# Two-server quadratic-phase PIR over a fixed ternary field

The construction adapts the two-server Fourier protocol of Alexandra
Henzinger and Seyoon Ragavan, [*Doubly-Efficient Private Information Retrieval
from Modular Forms*, Section 6](https://arxiv.org/abs/2611.11859). We replace
interpolation by ordinary powers over a field larger than the dimension
with integer binomial-basis interpolation followed by reduction modulo 3.
The decoder works over a fixed field and generates its coefficients using
only polynomially many operations in the dimension. Two-bit cells give
linear storage without invoking a succinct array representation. The
limiting probe exponent is the familiar binary entropy value at one
quarter. The advance over the checked-in reference is a sharper proved
bound and linear storage, with a different encoding and decoding algorithm.

## Parameters and persistent encoding

Let $d$ be the smallest positive integer such that $2^d\ge n$. Write
$N=2^d$ and $k=\lfloor(d+1)/4\rfloor$. Then $n\le N<2n$
and $d=O(\log n)$ for all $n\ge2$. Identify addresses with
$d$-bit vectors. Address $i$ in the proof is the binary encoding of
the requested one-based index minus one. Interpret the input as
$b:\mathbb F_2^d\to\mathbb F_3$ by padding with zeros through $N$.
The dot product, addition of address vectors, and the quadratic
form $Q(x)=\sum_{a\le b}x_a x_b$ are binary. Define
$B i=i+\pi(i)\mathbf 1$, where $\pi(i)$ is the parity of its weight.
Then $Q(x+i)+Q(x)+Q(i)=(Bi)\cdot x$, by expanding each product. The polar map $B$ is allowed to be
singular because privacy uses translation by a fixed vector.

In the signs below the exponent is binary and the sign is a ternary
field element. Preprocess the two arrays
$$
F_t(y)=\sum_x b(x)(-1)^{tQ(x)+y\cdot x},\qquad t\in\{0,1\}.
$$
The server with role $t$ keeps just its array, in address order, with
each residue stored as its two-bit representation of 0, 1, or 2.
The input and temporary work are discarded. There is no setup randomness,
shared secret, or separately stored decoding table. Public $n$ and the
server role are algorithm inputs. Including even $O(d)$ bits of framing
metadata, per-server space is $2N+O(d)$, and aggregate space is
$4N+O(d)$. The online algorithms compute parameters from public
inputs without reading any such optional metadata.

For setup, first initialize the array for role $t$ with
$b(x)(-1)^{tQ(x)}$. For each of the $d$ coordinates, replace each
pair $(u,v)$ at addresses differing only in that bit, with $(u+v,u-v)$
in address-bit order. The operation implements the two-point Fourier
matrix for that coordinate. Expanding across the coordinates shows that
the coefficient of the initial entry at $x$ in the output at $y$
is the product of the $d$ signs $(-1)^{x_j y_j}$, proving the
displayed transform. Each pass visits $N/2$ pairs. Setup includes both
arrays, each visit, and the persistent writes.

## Building a sparse selector

Let $w=|x|$ as an integer, and put $z=w+\pi(x)$. The integer
$w(w+1)/2$ is even exactly when $w$ is 0 or 3 modulo 4. Consequently
$Q(x)=0$ implies $z=4u$ for $0\le u\le k$, and $u=0$ holds
only for $x=0$.

We require coefficients $a_0,\ldots,a_k\in\mathbb F_3$ for
$$
h(z)=\sum_{j=0}^k a_j\binom{z}{j}\pmod 3,\qquad
h(4u)=\begin{cases}1 & u=0,\\0 & 1\le u\le k.\end{cases}
$$
Every binomial in this formula is the integer coefficient reduced modulo
3, including in rows whose factorials vanish in the field. To solve it,
use the invertible row transformation taking row $i$ to the $i$-th
forward difference at $u=0$, for $0\le i\le k$. It is lower
triangular with diagonal one, since the row is a combination of rows
$0,\dots,i$ with coefficient one on row $i$.
Before reduction, the column $u\mapsto \binom{4u}{j}$ is a rational
polynomial of degree $j$ with leading coefficient $4^j/j!$.
The forward difference lowers degree by one and multiplies the leading
coefficient by the former degree. Thus the transformed matrix entries
vanish for $i>j$, and its diagonal is the integer $4^j$, which
remains invertible modulo 3. This proves existence and uniqueness
including $k=0$. Compute the original matrix by Pascal recurrence
modulo 3 through row $d+1$ and solve the original system by ordinary
finite-field elimination.

Write $D=d+1$. Introduce $D$ Boolean functions of $x$, namely
the first $d$ coordinates and the parity in the last position. Their
integer sum is $z$, and their elementary symmetric polynomial of
degree $j$ is exactly $\binom{z}{j}$, since only products of selected
ones contribute. Each Boolean function is $(1-\chi)/2$ in the field,
where $\chi$ is its sign character. In the formal expansion in the
$D$ characters, the coefficient of a character product of size $s$
in $h$ is therefore
$$
A_s=(-1)^s\sum_{j=s}^k a_j 2^{-j}\binom{D-s}{j-s}.
$$
Indeed, a fixed set of $s$ character positions occurs by including
them in a $j$-subset and choosing the constant from its other
positions, and there are the displayed number of such supersets.
Compute $A_0,\dots,A_k$ with the same Pascal table and powers of
$2^{-1}$ in the ternary field.

For a subset $J\subseteq[D]$ of size at most $k$, let $w_J$ be
the XOR of the coordinate unit vectors corresponding to its ordinary
positions and, if $D\in J$, of $\mathbf 1$. The product of sign
characters at positions in $J$ is $(-1)^{w_J\cdot x}$. We have
proved the identity
$$
G(x):=\sum_{|J|\le k} A_{|J|}(-1)^{w_J\cdot x}
      =h(|x|+\pi(x)).
$$
In particular, on the cone $Q(x)=0$, it takes value one at the
origin and zero elsewhere. This identity follows by expanding finite
products and holds over the fixed field with no large-characteristic
assumption.

## Retrieval and privacy

Draw $d$ independent unbiased bits to obtain uniform $r$. Send
$q_0=r$ and $q_1=r+Bi$, each as $d$ bits. Retain $i,r$ until
reconstruction. Both servers enumerate all subsets $J\subseteq[D]$
of size at most $k$, in increasing size and then lexicographic order.
The reply of server $t$ is the concatenation of two-bit values
$F_t(q_t+w_J)$ in that order. Each read costs two data-bit probes.
Even if addresses repeat, charge every occurrence. The fixed public
lengths determine framing without transmitting the subset labels.

The client generates $A_0,\ldots,A_k$ as above and returns the
following field element, interpreted as a database bit:
$$
2^{-1}\sum_{|J|\le k} A_{|J|}(-1)^{(r+w_J)\cdot i}
\big(F_0(r+w_J)+(-1)^{Q(i)}F_1(r+Bi+w_J)\big).
$$
To verify this output, expand both transforms. For each $x$, the
factor introduced by the second term inside the parentheses relative
to the first is $(-1)^{Q(i)+Q(x)+(Bi)\cdot x}=(-1)^{Q(x+i)}$.
The coefficient of $b(x)$ is therefore
$$
(-1)^{r\cdot(x+i)} G(x+i)\,\frac{1+(-1)^{Q(x+i)}}{2}.
$$
If $Q(x+i)\ne0$, the last factor vanishes. If $Q(x+i)=0$,
the selector vanishes except when $x=i$, in which case all factors
are one. This proves perfect correctness for every database,
every target and every possible random mask, including small $n$.

For fixed $n$ and database, each server's persistent state is
deterministic. Each marginal query is uniform, by translation of
uniform $r$ for server 1 and directly for server 0. All addresses,
read values, transient computation and reply contents are deterministic
functions of the local state and query. Hence the complete view of
either server has the same distribution for every requested index.
There is no online inter-server communication, no private client
setup or retained state, and exactly one query and reply per server.

## Uniform bit costs and growth indices

Let $V=\sum_{j=0}^k\binom{d+1}{j}$. Exact total probes are $4V$
and exact communication is $2d+4V$. For preprocessing, compute
weights and phase signs from explicit addresses. Each address,
counter or loop index uses $O(d)$ bits. A fixed-size field addition,
subtraction or multiplication has a fixed Boolean implementation.
Allowing $O(d^2)$ bit operations for address generation, input
initialization, sign calculation and lookup or update per entry or
butterfly yields total $O(Nd^3)=O(n(\log n)^3)$ for both servers.
No startup computation outside this cost depends on the database.

For online answering, use a combination iterator at each weight
and never scan all masks. Each emitted subset and its indicator
vector, query XOR, read address, and output position can be handled
in $O(d^2)$ bit operations, including explicit binary scratch
addresses. The client generates its mask, binary target address and
polar shift in polynomial work in $d$, uses Pascal recurrence
and elimination in $O(d^4)$ bit operations with scratch addressing,
and generates the $A_s$ with $O(d^2)$ field operations and
$O(d)$ addressing cost per operation. For each emitted subset
it spends $O(d^2)$ bit operations on enumerating, indexing the
message, sign computation and the field accumulator. Transient space
is $O(V+\mathrm{poly}(d))$ bits when buffering responses.
Both online work costs are bounded by $O(Vd^4)$, since $V\ge1$.
This accounts for algorithm and parameter generation, even when there
is only the empty subset. All bounds are worst case.

Since $k\le (d+1)/4$, the binomial theorem with argument $1/3$ gives
$$
V\le 3^{(d+1)/4}(4/3)^{d+1}
 = 2^{H(d+1)},\qquad H=2-\tfrac34\log_2 3.
$$
Because $2^{d+1}<4n$, this is $O(n^H)$.
For a canonical rational enclosure use
$$
a=0.811278124459132863909695792039137618430139194308.
$$
Here is a finite rational certificate for the strict inequality
$H<a$. Let $s_b=2\sum_{j=0}^{79} b^{2j+1}/(2j+1)$ and
$e_b=2 b^{161}/(161(1-b^2))$. Integrating the geometric series
from zero to $b$, for $b=1/3,1/2$, gives
$s_b<\log((1+b)/(1-b))<s_b+e_b$, where this log is natural.
In particular $\log_2 3>s_{1/2}/(s_{1/3}+e_{1/3})$. The rational
comparison used is $3s_{1/2}>4(2-a)(s_{1/3}+e_{1/3})$.
It can be checked by multiplying through positive denominators or
by this exact arithmetic prescription:

```python
from fractions import Fraction as F
a = F("0.811278124459132863909695792039137618430139194308")
def s(b):
    return sum(2*b**(2*j+1)/(2*j+1) for j in range(80))
b = F(1, 3)
e = 2*b**161/(161*(1-b*b))
assert 3*s(F(1, 2)) > 4*(2-a)*(s(b)+e)
```

For this single uniform construction, the six full Big-O envelopes
and their growth indices are:

| Resource | Envelope | Index |
|---|---|---|
| T | $n^a$ | $a$ |
| S | $n$ | 1 |
| C | $n^a$ | $a$ |
| P | $n(\log_2 n)^3$ | 1 |
| U | $n^a(\log_2 n)^4$ | $a$ |
| L | $n^a(\log_2 n)^4$ | $a$ |

For the message envelope, $2d=O(n^a)$ because $a>0$.
Logarithmic factors contribute zero to the growth index since
$\log\log n/\log n\to0$. Storage fits the quasilinear cap,
preprocessing is within the cubic cap and $a<9/10$.
No constant-probe claim is made.
