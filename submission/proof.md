# Finite-difference PIR with subset-transform setup

**Source:** Alexandra Henzinger and Seyoon Ragavan,
[*Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*](https://eprint.iacr.org/2025/2008), EUROCRYPT 2026.

The retrieval identity and subset-transform setup come from the previous
reference refinement. Here unequal endpoint multiplicities omit an unnecessary
outer reply shell in even degrees. A public planner can also spend more
storage to use a lower-degree encoding, reducing probes by a factor that
eventually dominates every fixed power of the logarithm. We claim
$\alpha=811278124459133/10^{15}$ as a rational upper growth index.
All logarithms are base two unless explicitly denoted by $\ln$.

## 1. Public parameters and representations

For every integer $n\ge2$, let $t$ be the least dimension with
$\binom t{\lfloor t/2\rfloor}\ge n$. Consider $(t,\lfloor t/2\rfloor)$ and
the padded pair $(b,d)$ where
$$b=t+\lfloor\log_2t\rfloor,\qquad d=\max(1,\lfloor b/2\rfloor-\lfloor\sqrt b\rfloor).$$
Discard the padded pair if $\binom b d<n$. For any eligible $(m,D)$ put
$k_1=\lfloor D/2\rfloor$, $k_2=\lfloor(D-1)/2\rfloor$ and
$V_j=\sum_{w=0}^{k_j}\binom m w$. Select the pair minimizing $V_1+V_2$,
breaking ties in favor of the reference pair. The resulting $m,D,k_j,V_j$
are public functions of $n$.

Let $E(1),\ldots,E(n)$ be the first $n$ lexicographic $D$-subsets of $[m]$,
represented by indicator vectors. Unused $D$-subsets have coefficient zero.
All arithmetic in the encoding and retrieval polynomials is over $\mathbb F_2$.
There are no secret parameters or setup keys.

For an $n$-bit database define the **formal** homogeneous multilinear polynomial

$$f(x)=\sum_{s=1}^n DB[s]\prod_{j\in E(s)}x_j.$$

All summation is in $\mathbb F_2$. If $v=E(i)$, a degree-$D$ monomial is one at
$v$ exactly when its $D$-element support is $E(i)$; hence $f(v)=DB[i]$.
The formal polynomial, not just its Boolean-function representation, is used
in the reconstruction proof.

For endpoint $j$, use the offset set $\mathcal B_j=\{e:|e|\le k_j\}$
of size $V_j$. The server and the client enumerate this set in increasing
weight, then lexicographic order. A bit string of length $V_j$ is the entire
reply, with implicit positions.

## 2. The five algorithms

**Preprocess.** Make a length-$2^m$ bit array indexed by subsets. Initialize
its entries to the coefficients of $f$, with zero at every unused support.
For each coordinate $a=1,\ldots,m$, visit every subset $X$ containing $a$
and replace the entry at $X$ by its XOR with the entry at $X\setminus\{a\}$.
After pass $a$, the entry at $X$ is the sum of coefficients on subsets
obtained by dropping any selection of processed coordinates of $X$.
This holds by induction because the update splits the possibilities
according to whether they retain $a$, and source entries are unchanged in
that pass. After all passes the entry is therefore $f(1_X)$.
Each server receives an identical immutable copy. No original database or
database-dependent temporary state persists except through these two tables.

**Query.** On $n,i$, compute $v=E(i)$. Draw exactly $m$ independent uniform bits
$r$. Send $q_1=r$, $q_2=r+v$, and retain $(v,r)$ until this reply is reconstructed.
Each message is exactly $m$ bits. Retain nothing between requests.

**Answer_j.** For each $e\in\mathcal B_j$ in the public order, probe the one bit
at address $q_j+e$ in the table and append it to the reply. Perform no other
persistent data reads or writes. Parameters and subset enumeration are computed
from public $n$, the query and transient scratch space. Each server sends $V_j$
bits. It uses no randomness and sends no further messages.

**Reconstruct.** Write $A_j(e)=f(q_j+e)$ for the corresponding reply bit and
$W=E(i)$ for the support of $v$. For $d=0,\ldots,k_j$ compute

$$y_{j,d}=\sum_{\substack{J\subseteq W\\|J|\le d}}
 \left(\binom{D-|J|}{d-|J|}\bmod2\right)A_j(1_J).$$

Every needed reply entry is available since $|J|\le d\le k_j$.
Use the following explicit linear system to recover coefficients
$c_0,\ldots,c_D$ of a polynomial $h(t)$ of degree at most $D$:

$$c_d=y_{1,d}\quad(0\le d\le k_1),\qquad
  \sum_{\ell=d}^D\left(\binom\ell d\bmod2\right)c_\ell=y_{2,d}
  \quad(0\le d\le k_2).$$

Solve by ordinary Gaussian elimination over $\mathbb F_2$, retaining the unique
solution proved below; output $c_D$. There are exactly $D+1$ rows.
There is no additional query or table access by the client.

## 3. Finite differences give the required coefficients

For $I\subseteq[m]$, let $\partial_I f$ denote the coefficient of
$\prod_{a\in I}z_a$ in $f(x+z)$, which equals the formal multilinear derivative
on $I$. For every Boolean vector $q$,

$$\partial_I f(q)=\sum_{J\subseteq I}f(q+1_J).\tag{1}$$

To verify (1), apply the successive difference operators
$g(x)\mapsto g(x)+g(x+1_{\{a\}})$ for $a\in I$ to a multilinear monomial.
An operator annihilates a monomial not containing $x_a$, and otherwise removes
that factor. Thus the product of the operators is exactly $\partial_I$;
expanding it gives the right-hand side. Linearity extends this to $f$.

Substitute $x=q+tv$. Multilinearity gives

$$[t^d]f(q+tv)=\sum_{\substack{I\subseteq W\\|I|=d}}\partial_I f(q).
 \tag{2}$$

Substituting (1) into (2) and grouping each fixed $J\subseteq W$ counts exactly
$\binom{D-|J|}{d-|J|}$ supersets $I$ of size $d$. This is the formula for
$y_{j,d}$ used by the algorithm. Crucially, the algorithm evaluates this grouped
formula; it does **not** separately enumerate every pair $(I,J)$.

Set $h(t)=f(r+tv)$. For server 1, $y_{1,d}=[t^d]h(t)$. For server 2, since
$q_2=r+v$, $y_{2,d}=[u^d]h(1+u)$. Expanding $(1+u)^\ell$ gives exactly the
second family of linear equations above. These are Hasse/Taylor coefficients,
so there is no division by factorials in characteristic two.

## 4. Perfect correctness

The actual $h(t)=f(r+tv)$ has degree at most $D$, and its coefficients solve the
linear system, so the system is consistent for every database, index and $r$.
If two polynomials of degree at most $D$ solve it, their difference has its first
$k_1+1$ Taylor coefficients zero at 0 and its first $k_2+1$ Taylor
coefficients zero at 1. It is divisible by $t^{k_1+1}(t+1)^{k_2+1}$,
using coprimality of the factors. The degree of that product is $D+1$,
so the difference must be zero.
Thus Gaussian elimination returns the unique correct $h$.

Every monomial of $f$ has degree $D$. The coefficient of $t^D$ after substituting
$r+tv$ is consequently $f(v)=DB[i]$, independently of $r$. The output is correct
for every database and index on every randomness branch. All $n\ge2$ are
covered by these algorithms, including $D=1$, in which both replies consist of one bit.

## 5. Perfect one-server view privacy

Fix any $n$, database and server. Its entire setup state is a deterministic
function of the database, independent of all future indices and query coins.
The received query is uniform on $\{0,1\}^m$: this is immediate for $q_1=r$,
and for $q_2=r+E(i)$ it follows because translation by a fixed vector is a
bijection. In particular, each marginal query distribution is the same for
any pair of indices.

The server's addresses, accessed values, transient computations and outgoing
reply are deterministic functions of this fixed setup state and its uniform
query. Their complete joint distribution is therefore independent of the index.
This proves the stipulated view-level equality, not merely equality of some
query statistic. The two queries together reveal $v$, which is why the servers
must not collude. There are no computational assumptions, hints, correlated
setup coins, online server communication, or inter-request client state.

## 6. Storage and probe envelopes

Stirling's formula gives $\binom v{\lfloor v/2\rfloor}=\Theta(2^v/\sqrt v)$.
The minimal dimension $t=\Theta(\log n)$ by testing dimensions $\log n$
and $2\lceil\log n\rceil$ and using this central estimate. Feasibility
at $t$ and minimality at $t-1$ together give $2^t=\Theta(n\sqrt t)$.
Since $t/2<2^{\lfloor\log_2t\rfloor}\le t$ and $b=\Theta(t)$, we have
$2^b=\Theta(nt^{3/2})$, and the central layer at $b$ has size $\Theta(nt)$.

Put $a=\lfloor b/2\rfloor$ and $s=\lfloor\sqrt b\rfloor$. For sufficiently
large $b$, the padded degree is $d=a-s$. The ratio
$$\binom b{a-s}/\binom b a=\prod_{i=0}^{s-1}\frac{a-i}{b-a+i+1}$$
is bounded below by an absolute positive constant: each ratio is
$1-O(1/\sqrt b)$ and there are at most $\sqrt b$ factors. This follows
also by summing $\ln(1-x)\ge -2x$ for $0\le x\le1/2$.
Thus $\binom b d=\Omega(nt)$ and the padded candidate is eventually feasible.

For the padded candidate $k_1=b/4-\Theta(\sqrt b)$ so that
$V_1+V_2\le2\sum_{w=0}^{k_1}\binom b w\le3\binom b{k_1}$,
using the adjacent ratio $w/(b-w+1)\le1/3$.
Let $h=H_2(1/4)=2-(3/4)\log 3$. Stirling and concavity of the
binary entropy with derivative $H'_2(1/4)=\log 3>0$ give, for an absolute
$c>0$, $\binom b{k_1}=O(2^{bh-c\sqrt b}/\sqrt b)$.
The planner picks no more probes than this feasible candidate. Hence
$$T=V_1+V_2=O\big(n^h t^{(3h-1)/2}2^{-c'\sqrt t}\big)$$
for an absolute $c'>0$. Since $\sqrt t/\log t$ tends to infinity, this
is $O(n^h(\log n)^{-16})$. The selected $m\le b$ ensures
$2^m=O(n(\log n)^{3/2})$. In the finite range before the padded
candidate is guaranteed to exist, the valid reference pair covers all inputs.

The exact rational inequality $h<\alpha$ follows from
$$\frac{\ln 3}{\ln 2}>\frac{4(2-\alpha)}3.$$
For a finite certificate define $L(z)=2\sum_{j=0}^{35}z^{2j+1}/(2j+1)$
and $U(z)=L(z)+2z^{73}/(73(1-z^2))$. Integration of the geometric series
gives $L(z)<\ln((1+z)/(1-z))<U(z)$ for $0<z<1$. Exact rational
arithmetic gives $3L(1/2)-4(2-\alpha)U(1/3)>0$.
For reproducibility the comparison can be evaluated as follows, with
all operations on exact fractions and no floats:
```python
from fractions import Fraction as Q
def L(z):
    return 2 * sum(z**(2*j+1) / (2*j+1) for j in range(36))
z = Q(1, 3)
upper = L(z) + 2*z**73 / (73*(1-z*z))
assert 3*L(Q(1,2)) > 4*(2-Q(811278124459133,10**15))*upper
```
It follows that the declared probe envelope $n^\alpha(\log n)^{-16}$
is an upper bound. The stronger exponential-logarithm saving above is
proved directly at $h$, independently of rational rounding.

## 7. Uniform algorithms and full bit-operation accounting

Use a uniform bit-addressed RAM with addresses represented explicitly in binary.
Boolean operations on individual bits cost one; arithmetic and comparison on
$b$-bit integers are implemented by ordinary bit algorithms. Reading a stored
$w$-bit value costs $w$ bit reads; no arbitrary precision operation is unit cost.
For transient working memory, bit addressing/counter manipulation is included
in the estimates below. A public program generates every table and parameter.

**Parameter computation and index encoding.** Extend Pascal's triangle one row at a time until the first middle-layer
capacity at least $n$ identifies $t$. Compute $b$ and extend the triangle
through row $b$, even if the reference pair will win. Every entry has $O(m)$
bits because $b=O(m)$ for either selection. Ordinary bit additions and
comparisons take $O(m)$ operations each. Integer square-root and base-two
logarithm floors can be computed by testing integers up to $b$ with ordinary
bit multiplication and bit-length checks. Reply counts use sums in this same
triangle. All of this takes $O(m^4)$ bit operations, including scratch
addressing and comparisons of the two probe counts. Lexicographic
unranking finds $E(i)$ without scanning $n$ indices: choose the smallest element
using the binomial counts of completions, subtracting whole blocks, then repeat
for the remaining elements. At most $O(m^2)$ binomial comparisons/subtractions
of $O(m)$-bit numbers suffice, hence $O(m^4)$ bit operations with addressing.
The table and unranking state are computed anew in transient memory and are
independent of the database. No persistent public lookup table is assumed free.

**Setup.** Initialize the coefficient array in $O(2^m m+nm^2)$ bit
operations, including binary addresses and a deterministic lexicographic
combination iterator to place the first $n$ input bits. For each of $m$
passes, enumerate all $2^m$ addresses by an $m$-bit counter, test the
selected bit, and perform at most two addressed bit reads and one write
for each counter value. Explicit binary addressing and counter operations
take $O(m)$ per address. Copying both final arrays also costs $O(2^m m)$.
The complete work, including $O(m^4)$ parameter generation and final
release of setup scratch state, is $O(2^m m^2+nm^2+m^4)$, hence
$O(n(\log n)^{7/2})$. Each final table has $2^m$ bits, plus at most
$O(m)$ bits of any public-parameter metadata.

**Online answering.** Enumerate each weight-$t$ subset, $0\le t\le k_j$, by a
combination iterator, never by scanning all $2^m$ vectors and filtering. At most
$O(m^2)$ bit operations per emitted subset suffice, including the indicator
vector, counters, and producing $q_j+e$. One table probe returns one bit, which
is appended to the reply. Accounting conservatively for parameter computation,
reply buffering, indexing, and loop operations gives total server bit work
$O(Tm^4)$ for both servers. Transient server memory can be
$O(T+\mathrm{poly}(m))$ bits with buffered messages; it contains no
precomputed database-dependent information and is created and discarded within
the query. The persistent data remains only the table. The query length is $m$,
and reply length $V_j$ has $O(m)$-bit counters since $V_j\le2^m$.

**Client.** Query generation, unranking, and random-bit generation use
$O(m^4)$ bit operations. For reconstruction, enumerate the corresponding $V_j$ offsets for each server
and consume the replies in order. Test whether $J=\mathrm{supp}(e)$ is a
subset of $W$; when it is, add that reply bit to each accumulator $y_{j,d}$ for
which $|J|\le d\le k_j$ and the precomputed binomial parity is one. There are at
most $O(m)$ such updates per reply bit, and counters and scratch addressing
have $O(m)$ bits. Thus this grouped computation is at most $O(Tm^4)$ bit
operations. Constructing the $O(m)$ by $O(m)$ linear system and solving it by
Gaussian elimination also costs at most $O(m^4)$ bit operations, included since
$T\ge1$. Client memory is $O(T+\mathrm{poly}(m))$ bits if buffered,
and is discarded afterward. Both server and client bounds are worst case,
including every randomness branch; none is an amortized bound.

## 8. Joint bounds, admission, and score

For this one scheme and parameter choice, the preceding sections establish:

| Resource | Full claimed upper envelope | Growth index |
|---|---|---:|
| $T$, both servers' online data-bit probes | $n^\alpha(\log_2 n)^{-16}$ | $\alpha$ |
| $S$, maximum persistent bits on one server | $n(\log_2 n)^{3/2}$ | $1$ |
| $C$, total query and reply bits | $n^\alpha(\log_2 n)^{-16}$ | $\alpha$ |
| $P$, both servers' setup bit operations | $n(\log_2 n)^{7/2}$ | $1$ |
| $U$, both servers' online bit operations | $n^\alpha(\log_2 n)^{-12}$ | $\alpha$ |
| $L$, all client bit operations per request | $n^\alpha(\log_2 n)^{-12}$ | $\alpha$ |

Each table row denotes a Big-O bound for all sufficiently large $n$; correctness
and privacy hold for every $n\ge2$. In particular, exact probes are $T=V_1+V_2$,
exact communication is $C=2m+T$, and total server storage is
$2^{m+1}+O(m)$. Small instances need no different protocol. With public lengths,
no header is needed; even $O(m)$ framing bits would fit the communication bound.
The additive $O(m)$ communication and polynomial-in-$m$ online
work fit their envelopes since any fixed power of $\log n$ is
$O(n^\alpha(\log n)^{-16})$. Preprocessing reads are charged to $P$, not to the per-query probe count.

The bounds meet the storage, preprocessing and online budgets jointly.
For an envelope $n^a(\log_2 n)^b$ with $a>0$, the defined limsup index is
$a$, since $\log_2\log_2 n/\log_2 n\to0$. Thus claim 0 supplies the
numeric score $\alpha$ if all claims are accepted. No constant-probe
milestone is claimed.
