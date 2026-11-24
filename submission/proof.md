# Separate shell decoders for fixed-ternary quadratic-phase PIR

The construction adapts the two-server Fourier protocol of Alexandra
Henzinger and Seyoon Ragavan, [*Doubly-Efficient Private Information Retrieval
from Modular Forms*, Section 6](https://arxiv.org/abs/2611.11859). We replace
interpolation by ordinary powers over a field larger than the dimension
with integer binomial-basis interpolation followed by reduction modulo 3.
The decoder works over a fixed field and generates its coefficients using
only polynomially many operations in the dimension. Two-bit cells give
linear storage without invoking a succinct array representation. The planner below also optimizes the Fourier shell
support separately for each server. The entropy upper bound for the
probe exponent is the familiar value at one quarter. The advance over the checked-in reference is a sharper proved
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

## Separate shell decoders and the public planner

Define
$$
K_s(w)=\sum_{j=0}^s (-1)^j\binom{w}{j}\binom{d-w}{s-j}
       = \sum_{|u|=s}(-1)^{u\cdot x}\quad\text{if }|x|=w,
$$
with out-of-range binomial coefficients equal to zero. The identity
counts the size of the intersection of the two supports. All
$K_s(w)$ evaluations used in planning are computed modulo 3 from
Pascal recurrence. A shell of size $s$ costs $\binom ds$ addressed
ternary cells at whichever server is asked for that shell.

We seek two lists of field coefficients $c_{0,s},c_{1,s}$ with
$$
\sum_s c_{0,s}K_s(w)+(-1)^{w(w+1)/2}\sum_s c_{1,s}K_s(w)
    =\mathbf 1_{w=0}\qquad(0\le w\le d).
\tag{1}
$$
The public planner constructs up to three proposals. Every proposal
is converted to lists of nonzero coefficients, in increasing shell
order, before its exact cell count is evaluated.

1. For the fallback, take both lists to have the Fourier coefficients
   of $G/2$ from the preceding section. The ordinary shell $s$ has
   coefficient $A_s/2$ for $0\le s\le k$. The complementary shell
   $d-s$ has coefficient $A_{s+1}/2$ for $0\le s<k$. Add coefficients
   if a shell appears twice. This is exactly the character expansion
   over the ordinary and parity positions. The cone property proves
   (1) even if some $A_s$ vanish.
2. Form the column vector $(K_s(w))_w$ for each shell $s$, keeping only
   rows $w$ congruent to 0 or 3 modulo 4. The columns span the vector
   $\mathbf 1_{w=0}$ on these rows, by the same identity for $G$.
   Compute one representation $b_s$ of that vector by the greedy
   elimination below. Set $c_{0,s}=c_{1,s}=b_s/2$.
3. Form both sets of columns in (1), for all rows $w=0,\dots,d$.
   They span the desired vector by proposal 1. Use greedy elimination
   directly to obtain a possibly different list for each server.

For either greedy elimination, sort the columns by increasing exact
cell count $\binom ds$, then by role if applicable, then by shell
index. Traverse this order, keeping a column if and only if adding
it increases the rank of the kept columns. Keep the echelon vectors
and their coefficients in the original columns. For each new column,
subtract multiples of the earlier echelon vectors to zero their
pivot coordinates in insertion order. If a nonzero vector remains,
choose its first nonzero coordinate for the next pivot and divide
by the element there. All earlier pivot entries of this normalized
vector are zero. Reduction in the same order therefore gives a
representation of the target with these columns whenever it is in
their span. The kept columns span all columns by the rule for
discarding one. This algorithm has a specified order even when
different shells have the same cost. A linear combination whose
coefficient is zero needs no reads from that shell.

Among the proposals, select the one with the fewest cells summed
over both servers, breaking ties by the numbered order. This is a
public deterministic calculation using $n$ and the roles, with no
database or target dependence. It need not find the least number of
cells over all representations of the target, as the theorem only
uses feasibility and comparison to proposal 1. Let $M$ denote the
selected total cell count. By proposal 1, $M\le 2V$, where
$V=\sum_{j=0}^k\binom{d+1}{j}$.

## Retrieval and privacy

Draw $d$ independent unbiased bits to obtain uniform $r$. Send
$q_0=r$ and $q_1=r+Bi$, each as $d$ bits. Retain $i,r$ until
reconstruction. Server $t$ enumerates all $u$ of weights $s$ with $c_{t,s}\ne0$,
in increasing weight and then lexicographic order. Its reply is the
concatenation of the two-bit encodings of $F_t(q_t+u)$.
Each read costs two data-bit probes and the fixed public plan
determines each message length and framing. One reply message
can be empty if its corresponding list is empty.

The client returns
$$
\sum_{u} c_{0,|u|}(-1)^{(r+u)\cdot i}F_0(r+u)
+
(-1)^{Q(i)}\sum_u c_{1,|u|}(-1)^{(r+u)\cdot i}F_1(r+Bi+u),
$$
where each sum uses only its server's reply positions. Expanding the
two transforms gives the coefficient of $b(x)$ as
$$
(-1)^{r\cdot(x+i)}
\left(\sum_s c_{0,s}K_s(|x+i|)
   +(-1)^{Q(x+i)}\sum_s c_{1,s}K_s(|x+i|)\right).
$$
The exponent in the second term follows from
$Q(i)+Q(x)+(Bi)\cdot x=Q(x+i)$. By (1), the parentheses vanish
except when $x=i$, in which case both factors are one. The result
is the database bit, for every database, target and mask.

For fixed $n$ and database, each server's persistent state is
deterministic. Each marginal query is uniform, by translation of
uniform $r$ for server 1 and directly for server 0. All addresses,
read values, transient computation and reply contents are deterministic
functions of the local state and query. Hence the complete view of
either server has the same distribution for every requested index.
There is no online inter-server communication, no private client
setup or retained state, and exactly one query and reply per server.

## Uniform bit costs and growth indices

Exact total probes are $2M$ and exact communication is $2d+2M$.
For preprocessing, each address, counter or loop index uses $O(d)$
bits. A fixed-size field operation has a fixed Boolean
implementation. Initialization scans $N$ addresses per server and
computes weights modulo 4 and initial phase signs in $O(d^2)$ bit
operations per address, including scratch addressing. At each
butterfly, form the two explicit $d$-bit addresses and the two-bit
cell offsets from the sequential loop counters. These operations,
plus the counter updates and a constant number of fixed-size field
operations and bit accesses, cost $O(d)$ for each pair. Thus both
complete transforms, initializing the arrays, and the final copies
cost $O(Nd^2)=O(n(\log n)^2)$.

For the public planner, the Krawtchouk columns take $O(d^3)$
constant-size field operations, and the shell counts are ordinary
Pascal triangle integers of $O(d)$ bits. Sort $O(d)$ columns with
an explicit quadratic comparison sort, charging $O(d)$ for each
cost comparison and move only short column indices, leaving the
stored vectors in place. Each of the two systems has $O(d)$ columns
and rows. Ordinary elimination, including coefficient tracking,
takes $O(d^3)$ field operations. With a conservative factor $O(d)$
for scratch addressing and counters throughout the planner, and
including the similarly bounded cost of building the original
fallback, this is $O(d^4)$ bit operations. The plan can be recomputed
where needed. It is independent of the database and is not
persistent advice.

Use a combination iterator for each selected weight, never a scan
of all masks. Each emitted mask, XOR address, client sign and field
accumulator, and message position can be handled in $O(d^2)$ bit
operations, including explicit binary scratch addresses. The
target encoding, polar shift and client mask generation fit in
$O(d^4)$ bit operations. Counting both responders and the planner,
the online server work is $O(d^4+Md^2)$, and the same bound holds
for the client. Transient memory is $O(M+\mathrm{poly}(d))$ bits
when buffering replies. These are worst-case bit bounds, including
all addressing and parameter generation.

Since $k\le (d+1)/4$, the binomial theorem with argument $1/3$ gives
$$
V\le 3^{(d+1)/4}(4/3)^{d+1}
 = 2^{H(d+1)},\qquad H=2-\tfrac34\log_2 3.
$$
Because $2^{d+1}<4n$, we have
$2^{H(d+1)}=O(n^H)$. To retain the factor from the binomial
coefficient, consecutive terms of the lower binomial tail have
previous-to-next ratio at most $1/3$ for weights at most $(d+1)/4$.
Thus $V\le (3/2)inom{d+1}{k}$. Stirling's factorial bounds give
$inom{d+1}{k}=O(2^{(d+1)H_2(k/(d+1))}/\sqrt{d+1})$ as
$k/(d+1)	o1/4$, with uniform constants since the ratio stays
bounded away from zero and one for all sufficiently large $d$.
The entropy function $H_2$ is increasing on $[0,1/2]$, by
differentiation. Hence $M\le2V=O(n^H/\sqrt{\log n})$.
For a canonical rational enclosure use
$$
a=0.811278124459132863909695792039137618430139194230639204658185510.
$$
Here is a finite rational certificate for the strict inequality
$H<a$. Let $s_b=2\sum_{j=0}^{111} b^{2j+1}/(2j+1)$ and
$e_b=2 b^{225}/(225(1-b^2))$. Integrating the geometric series
from zero to $b$, for $b=1/3,1/2$, gives
$s_b<\log((1+b)/(1-b))<s_b+e_b$, where this log is natural.
In particular $\log_2 3>s_{1/2}/(s_{1/3}+e_{1/3})$. The rational
comparison used is $3s_{1/2}>4(2-a)(s_{1/3}+e_{1/3})$.
It can be checked by multiplying through positive denominators or
by this exact arithmetic prescription:

```python
from fractions import Fraction as F
a = F("0.811278124459132863909695792039137618430139194230639204658185510")
def s(b):
    return sum(2*b**(2*j+1)/(2*j+1) for j in range(112))
b = F(1, 3)
e = 2*b**225/(225*(1-b*b))
assert 3*s(F(1, 2)) > 4*(2-a)*(s(b)+e)
```

For this single uniform construction, the six full Big-O envelopes
and their growth indices are:

| Resource | Envelope | Index |
|---|---|---|
| T | $n^a(\log_2 n)^{-1/2}$ | $a$ |
| S | $n$ | 1 |
| C | $n^a(\log_2 n)^{-1/2}$ | $a$ |
| P | $n(\log_2 n)^2$ | 1 |
| U | $n^a(\log_2 n)^{3/2}$ | $a$ |
| L | $n^a(\log_2 n)^{3/2}$ | $a$ |

For the online envelopes, polynomial work in $d=O(\log n)$ is
absorbed by $n^a(\log_2 n)^{-1/2}$ because $a>0$.
Logarithmic factors contribute zero to the growth index since
$\log\log n/\log n\to0$. Storage fits the quasilinear cap,
preprocessing is within the cubic cap and $a<9/10$.
No constant-probe claim is made.

## Finite comparison and limitations

At $d=24$, proposal 1 already skips its zero coefficients. The
planner nevertheless reduces the total number of addressed
ternary cells from 359,402 to 311,312, or from 718,804 to
622,624 bit probes. This follows by evaluating the displayed
systems modulo 3 with the specified pivot and column orders.
The universal worst-case reduction relative to the previous
unpruned $4V$ bound follows from the fallback, independently
of this example.

The setup, mask and transforms are inherited from the earlier
fixed-ternary proof. The contribution here is the public
optimization of discrete shell supports, including an
asymmetric decoder, and sharper bit operation accounting.
The exact rational envelope is closer to the limiting entropy
value. This is a refinement of the proved envelope and of
finite probe counts, with the same entropy upper bound.
