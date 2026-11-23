# Finite-difference PIR with subset-transform setup

**Source:** Alexandra Henzinger and Seyoon Ragavan,
[*Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*](https://eprint.iacr.org/2025/2008), EUROCRYPT 2026.

This uses the same protocol and query probes as the repository's reference.
The improvements are a sharper worst-case envelope and a uniform subset-transform
setup in place of evaluating all monomials separately at all points.
No novel retrieval identity is claimed. In this proof write
$\alpha=811279/1000000$, and take all logarithms to base two.

## 1. Public parameters and representations

For each integer $n\ge2$, let $m$ be the smallest positive integer with
$\binom m{\lfloor m/2\rfloor}\ge n$. Put $D=\lfloor m/2\rfloor$ and
$k=\lfloor D/2\rfloor$. Let $E(1),\ldots,E(n)$ be the first $n$ increasing
lexicographic $D$-subsets of $[m]$, represented as $m$-bit indicator vectors.
Unused $D$-subsets have coefficient zero. All polynomial arithmetic is over
$\mathbb F_2$. Public $n$ determines all message lengths and parameters; indices
are in $[n]$. There are no secret parameters or setup keys.

For an $n$-bit database define the **formal** homogeneous multilinear polynomial

$$f(x)=\sum_{s=1}^n DB[s]\prod_{j\in E(s)}x_j.$$

All summation is in $\mathbb F_2$. If $v=E(i)$, a degree-$D$ monomial is one at
$v$ exactly when its $D$-element support is $E(i)$; hence $f(v)=DB[i]$.
The formal polynomial, not just its Boolean-function representation, is used
in the reconstruction proof.

Define $\mathcal B=\{e\in\{0,1\}^m:|e|\le k\}$ and
$V=|\mathcal B|=\sum_{t=0}^k\binom mt$. Both servers and the client enumerate
$\mathcal B$ in increasing weight, then lexicographic order within each weight.
A bit string of length $V$ is the entire reply, with these implicit positions;
addresses or subset labels need not be transmitted.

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

**Answer_j.** For each $e\in\mathcal B$ in the public order, probe the one bit
at address $q_j+e$ in the table and append it to the reply. Perform no other
persistent data reads or writes. Parameters and subset enumeration are computed
from public $n$, the query and transient scratch space. Each server sends $V$
bits. It uses no randomness and sends no further messages.

**Reconstruct.** Write $A_j(e)=f(q_j+e)$ for the corresponding reply bit and
$W=E(i)$ for the support of $v$. For $d=0,\ldots,k$ compute

$$y_{j,d}=\sum_{\substack{J\subseteq W\\|J|\le d}}
 \left(\binom{D-|J|}{d-|J|}\bmod2\right)A_j(1_J).$$

Every needed reply entry is available since $|J|\le d\le k$.
Use the following explicit linear system to recover coefficients
$c_0,\ldots,c_D$ of a polynomial $h(t)$ of degree at most $D$:

$$c_d=y_{1,d}\quad(0\le d\le k),\qquad
  \sum_{\ell=d}^D\left(\binom\ell d\bmod2\right)c_\ell=y_{2,d}
  \quad(0\le d\le k).$$

Solve by ordinary Gaussian elimination over $\mathbb F_2$, retaining the unique
solution proved below; output $c_D$. The system may have one redundant row.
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
$k+1$ Taylor coefficients zero at both 0 and 1. It is therefore divisible by
$t^{k+1}$ and $(t+1)^{k+1}$. These polynomials are coprime, so their product,
of degree $2k+2>D$, divides the difference. That difference must be zero.
Thus Gaussian elimination returns the unique correct $h$.

Every monomial of $f$ has degree $D$. The coefficient of $t^D$ after substituting
$r+tv$ is consequently $f(v)=DB[i]$, independently of $r$. The output is correct
for every database and index on every randomness branch. All $n\ge2$ are
covered by these algorithms, including the small cases $k=0$.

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

## 6. Elementary parameter bounds

All logarithms here have base 2. The middle binomial coefficient is largest
(the ratio of adjacent coefficients is $(m-j)/(j+1)$), and the sum of all
coefficients is $2^m$. Therefore

$$\binom m{\lfloor m/2\rfloor}\ge\frac{2^m}{m+1}.$$

By Stirling's formula with bounded constant factors,
$\binom{b}{\lfloor b/2\rfloor}=\Theta(2^b/\sqrt b)$ for all $b\ge1$.
In particular $m=\Theta(\log n)$: the upper bound follows by testing
$b=2\lceil\log n\rceil$ for all sufficiently large $n$, and the lower
bound follows from $n\le2^m$. Minimality at $m-1$ gives
$2^m=O(n\sqrt m)=O(n\sqrt{\log n})$.

For $k=\lfloor m/4\rfloor$, consecutive coefficients in the lower tail
satisfy $\binom m{t-1}/\binom m t=t/(m-t+1)\le1/3$ for $1\le t\le k$.
Consequently $V\le(3/2)\binom m k$. Define
$H(x)=-x\log x-(1-x)\log(1-x)$ and $h=H(1/4)=2-(3/4)\log 3$.
Stirling gives $\binom m k=O(2^{mH(k/m)}/\sqrt m)$ as $k/m\to1/4$.
Since $H$ is increasing for $0<x<1/2$, this is $O(2^{mh}/\sqrt m)$.
Therefore
$$V=O(n^h m^{(h-1)/2})=O(n^\alpha (\log n)^{-1/16}).$$
For the last step, $h<\alpha<7/8$. The first strict inequality is equivalent
to the finite integer inequality $3^{750000}>2^{1188721}$.
For a short certificate, $\ln 3/\ln 2>1188721/750000$ follows by taking
the first 16 terms of
$\ln a=2\sum_{j\ge0}z^{2j+1}/(2j+1)$, $z=(a-1)/(a+1)$,
for $a=3$ as a lower bound and the first 16 terms plus
$2z^{33}/(33(1-z^2))$ for $a=2$ as an upper bound. The lower bound
exceeds $1584962/10^6$ times the upper bound by direct rational
multiplication, and $1584962/10^6>1188721/750000$.
The series is obtained by integrating the geometric series for
$1/(1-z^2)$, and bounding all tail denominators below by 33.
All constants are independent of the database, index and coins.

## 7. Uniform algorithms and full bit-operation accounting

Use a uniform bit-addressed RAM with addresses represented explicitly in binary.
Boolean operations on individual bits cost one; arithmetic and comparison on
$b$-bit integers are implemented by ordinary bit algorithms. Reading a stored
$w$-bit value costs $w$ bit reads; no arbitrary precision operation is unit cost.
For transient working memory, bit addressing/counter manipulation is included
in the estimates below. A public program generates every table and parameter.

**Parameter computation and index encoding.** Build Pascal's triangle through
row $m$ to compute binomial coefficients; all have $O(m)$ bits. Additions and
comparisons take $O(m)$ bit operations. Computing the minimal $m$, $D$, $k$ and
this triangle costs $O(m^3)$ bit operations with straightforward loops (or
$O(m^4)$ allowing all scratch-address overhead explicitly). Lexicographic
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
$O(n(\log n)^{5/2})$. Each final table has $2^m$ bits, plus at most
$O(m)$ bits of any public-parameter metadata.

**Online answering.** Enumerate each weight-$t$ subset, $0\le t\le k$, by a
combination iterator, never by scanning all $2^m$ vectors and filtering. At most
$O(m^2)$ bit operations per emitted subset suffice, including the indicator
vector, counters, and producing $q_j+e$. One table probe returns one bit, which
is appended to the reply. Accounting conservatively for parameter computation,
reply buffering, indexing, and loop operations gives total server bit work
$O(Vm^4)$ for both servers. Transient server memory can be
$O(V+\mathrm{poly}(m))$ bits with buffered messages; it contains no
precomputed database-dependent information and is created and discarded within
the query. The persistent data remains only the table. The query length is $m$,
and reply length $V$ has $O(m)$-bit counters since $V\le2^m$.

**Client.** Query generation, unranking, and random-bit generation use
$O(m^4)$ bit operations. For reconstruction, enumerate the same $V$ offsets
and consume the replies in order. Test whether $J=\mathrm{supp}(e)$ is a
subset of $W$; when it is, add that reply bit to each accumulator $y_{j,d}$ for
which $|J|\le d\le k$ and the precomputed binomial parity is one. There are at
most $O(m)$ such updates per reply bit, and counters and scratch addressing
have $O(m)$ bits. Thus this grouped computation is at most $O(Vm^4)$ bit
operations. Constructing the $O(m)$ by $O(m)$ linear system and solving it by
Gaussian elimination also costs at most $O(m^4)$ bit operations, included since
$V\ge1$. Client memory is $O(V+\mathrm{poly}(m))$ bits if buffered,
and is discarded afterward. Both server and client bounds are worst case,
including every randomness branch; none is an amortized bound.

## 8. Joint bounds, admission, and score

For this one scheme and parameter choice, the preceding sections establish:

| Resource | Full claimed upper envelope | Growth index |
|---|---|---:|
| $T$, both servers' online data-bit probes | $n^\alpha(\log_2 n)^{-1/16}$ | $\alpha$ |
| $S$, maximum persistent bits on one server | $n(\log_2 n)^{1/2}$ | $1$ |
| $C$, total query and reply bits | $n^\alpha(\log_2 n)^{-1/16}$ | $\alpha$ |
| $P$, both servers' setup bit operations | $n(\log_2 n)^{5/2}$ | $1$ |
| $U$, both servers' online bit operations | $n^\alpha(\log_2 n)^4$ | $\alpha$ |
| $L$, all client bit operations per request | $n^\alpha(\log_2 n)^4$ | $\alpha$ |

Each table row denotes a Big-O bound for all sufficiently large $n$; correctness
and privacy hold for every $n\ge2$. In particular, exact probes are $T=2V$,
exact communication is $C=2m+2V$, and total server storage is
$2^{m+1}+O(m)$. Small instances need no different protocol. With public lengths,
no header is needed; even $O(m)$ framing bits would fit the communication bound.
Preprocessing reads are charged to $P$, not to the per-query probe count.

The bounds meet the storage, preprocessing and online budgets jointly.
For an envelope $n^a(\log_2 n)^b$ with $a>0$, the defined limsup index is
$a$, since $\log_2\log_2 n/\log_2 n\to0$. Thus claim 0 supplies the
numeric score $\alpha$ if all claims are accepted. No constant-probe
milestone is claimed.
