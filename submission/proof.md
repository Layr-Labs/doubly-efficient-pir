# Two-server finite-difference PIR with a bounded dimension search

**Source of the retrieval identity:** Alexandra Henzinger and Seyoon Ragavan,
[*Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*](https://eprint.iacr.org/2025/2008).

The protocol searches homogeneous encodings under one public table budget,
then uses finite differences to recover the desired coefficient. Its chosen
probe count never exceeds the supplied reference protocol's, and the bound
is strictly stronger asymptotically. The allowed search uses at most
$8n\lceil\log_2 n\rceil^2$ table bits per server, and an in-place subset
transform bounds preprocessing by $O(n\log^4 n)$ bit operations.
Put $a=811278124459132863909695792040/10^{30}$, also written $20281953111478321597742394801/25000000000000000000000000000$ in reduced form.
The claimed worst-case probe envelope is $n^a(\log_2 n)^{-128}$.

## 1. Public parameters and representations

For each integer $n\ge2$, set $b=\lceil\log_2 n\rceil$ and $M=8nb^2$.
Among integers $m\ge2$ with $2^m\le M$, keep those with
$\binom{m}{\lfloor m/2\rfloor}\ge n$. For each retained $m$ take
the least $D\in[1,\lfloor m/2\rfloor]$ with $\binom mD\ge n$, and put
$k=\lfloor D/2\rfloor$. Choose the triple $(m,D,k)$ minimizing
$\sum_{j=0}^k\binom mj$, breaking ties by the smallest $m$.
Section 6 proves the feasible set is nonempty. Let $E(1),\ldots,E(n)$ be the first $n$ increasing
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

**Preprocess.** Compute $f(x)$ for every $x\in\{0,1\}^m$. Each server stores
one immutable table of $2^m$ bits, indexed by the binary vector $x$.
The tables can be identical in this construction, although the rules allow
other constructions to use distinct tables. Discard the input database and
all database-dependent intermediate state after constructing the tables.
The algorithm is deterministic. The cost of building both tables is charged.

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

## 6. Dimension and probe envelopes

Use base-two logs except where $\ln$ is written. The maximum of row $m$
of the binomial coefficients is the middle coefficient and is at least
$2^m/(m+1)$. Let $m_0$ be the least dimension with middle coefficient at
least $n$. Taking dimension $2b+2$ shows $m_0\le 2b+2$, because
$2^{2b+2}/(2b+3)\ge 2^b\ge n$ for $b\ge1$. Minimality at $m_0-1$ gives
$2^{m_0}<2nm_0\le 8nb^2$. Thus $m_0$ is feasible. Replacing the middle
degree there by the least fitting degree can only lower the offset
radius. The minimizing triple therefore has no more probes than the
reference for every $n$. For example, at $n=4$ the reference uses $m_0=4$,
degree $2$ and $2(1+4)=10$ total probes. Degree $1$ fits in the same
dimension and has radius zero, so the search uses $2$ probes.

We exhibit a lower-degree feasible family for the asymptotic bound. For
integer $s\ge2$ set
\[
  \Delta_s=\left\lfloor \frac{\sqrt{s\lfloor\log_2 s\rfloor}}{16}\right\rfloor,
  \qquad D_s=\max\{1,\lfloor s/2\rfloor-\Delta_s\}.
\]
For all sufficiently large $s$ we have $1\le\Delta_s<s/8$ and
$D_s=\lfloor s/2\rfloor-\Delta_s$. Writing $h_s=\lfloor s/2\rfloor$, the
ratio between the coefficients at degrees $h_s-j$ and $h_s-j+1$ is
$(h_s-j+1)/(s-h_s+j)\ge 1-4j/s$. For $0\le x\le1/2$ the integral
$-\ln(1-x)=\int_0^x dt/(1-t)$ is at most $2x$. Multiplying the
ratios, using $\Delta_s+1\le2\Delta_s$, gives
\[
  \frac{\binom s{D_s}}{\binom s{h_s}}
   \ge \exp(-4\Delta_s(\Delta_s+1)/s)
   \ge \exp(-\lfloor\log_2 s\rfloor/32)
   \ge s^{-1/16},
\]
where $\ln 2>1/2$. In particular $\binom s{D_s}\ge 2^s/((s+1)s^{1/16})$.
Let $s$ be the least dimension for which $\binom s{D_s}\ge n$. It exists
by this bound and has $s=\Theta(\log n)$. Indeed $2^s\ge n$, and the
capacity lower bound at $2b$ exceeds $n$ for all sufficiently large $n$.
Using minimality at $s-1$ then yields
$2^s<2ns(s-1)^{1/16}=O(n(\log n)^{17/16})$. This is within $M$ for
sufficiently large $n$. The construction searches all feasible
dimensions, and the degree used at dimension $s$ is at most $D_s$.

For $k_s=\lfloor D_s/2\rfloor\le s/4-\Delta_s/2$, the weighted binomial
theorem gives
\[
 \sum_{t=0}^{k_s}\binom st
 \le 3^{k_s}\sum_{t=0}^s\binom st3^{-t}
 \le (4/3^{3/4})^s 3^{-\Delta_s/2}.
\]
The selected $V$ is no larger. We now certify
$\log_2(4/3^{3/4})<a$ by integer arithmetic. For $z=2,3$, let
\[
  I_z(j)=\left\lfloor\frac{2\cdot 10^{36}}{(2j+1)z^{2j+1}}\right\rfloor.
\]
Integrating $2/(1-t^2)$ gives the log series
$\ln((z+1)/(z-1))=2\sum_{j\ge0}1/((2j+1)z^{2j+1})$.
At $z=3$ the omitted tail after the first 80 terms, scaled by $10^{36}$,
is at most $2\cdot10^{36}/(161\cdot3^{161}(1-1/9))<1$.
The following grouped sums use the fixed floor formula above.

| Range of $j$ | $\sum I_3(j)$ | $\sum I_2(j)$ |
|---|---:|---:|
| 0–9 | `693147180549811719739178275051828284` | `1098612229785205969023451608590927474` |
| 10–19 | `10133589676557877184542638` | `58882874590829123945585959834` |
| 20–29 | `1495969221516735` | `29131523907580674011802` |
| 30–39 | `288892` | `18762088563174148` |
| 40–49 | `0` | `13508442075` |
| 50–59 | `0` | `10343` |
| 60–69 | `0` | `0` |
| 70–79 | `0` | `0` |

The floor errors scale to less than 80. Thus $\ln 2<U/10^{36}$ and
$\ln 3>L/10^{36}$ for $U=\texttt{693147180559945309417232121458176630}$ and $L=\texttt{1098612288668109691395245236922525676}$.
If $a=p/q$ is reduced, the denominator-cleared comparison is
\[
 3Lq-4(2q-p)U=\texttt{59766225709033644601715916206802520}>0.
\]
This proves $2-(3/4)\log_2 3<a$.

Since $\Delta_s=\Omega(\sqrt{\log n\log\log n})$, the factor
$3^{-\Delta_s/2}$ is $O((\log n)^{-J})$ for every fixed positive $J$:
the ratio $\sqrt{\log n\log\log n}/\log\log n$ tends to infinity.
Together with $2^{as}=O(n^a(\log n)^{17a/16})$, this proves
$V=O(n^a(\log n)^{-128})$, and in fact the same estimate with any fixed
inverse logarithmic power. The finite dimension search uses no limiting
approximations or real arithmetic.

## 7. Uniform algorithms and full bit-operation accounting

Use a uniform bit-addressed RAM with addresses represented explicitly in binary.
Boolean operations on individual bits cost one; arithmetic and comparison on
$b$-bit integers are implemented by ordinary bit algorithms. Reading a stored
$w$-bit value costs $w$ bit reads; no arbitrary precision operation is unit cost.
For transient working memory, bit addressing/counter manipulation is included
in the estimates below. A public program generates every table and parameter.

**Parameter computation and index encoding.** All searched dimensions
are $O(\log n)$ by the table cap. Build Pascal's triangle through the
largest such dimension and for each eligible row scan its degrees and
accumulate its offset-count prefixes. This uses $O((\log n)^2)$
additions or comparisons on $O(\log n)$ bits. Lexicographic unranking
uses binomial counts of completions, subtracting whole blocks, and
requires at most $O((\log n)^2)$ such comparisons or subtractions.
The estimates include the public parameter selection in $O((\log n)^4)$
bit operations allowing scratch addressing. No persistent public lookup
table is assumed free.

**Setup.** Initialize an array indexed by subsets of $[m]$ with all zeros.
Place each of the first $n$ supports' database bits at that support's
address, using the deterministic combination iterator and charging input
reads. For each coordinate in increasing order, for every subset $X$
containing that coordinate, XOR the cell at $X$ without it into the cell
at $X$. After completing the first $j$ coordinates the cell at $X$ is
the sum of the original cells at all $Y$ obtained from $X$ by deleting
only coordinates among the first $j$. This holds initially with $j=0$.
At the next coordinate, the donor is unchanged during its pass, and
the two summands correspond to deletions excluding or including the
coordinate. Thus the final cell is $\sum_{Y\subseteq X} c_Y=f(1_X)$.
Copy this table for the second server and discard the input database
and all temporary database-dependent state.

The initialization and combination enumeration take
$O(2^m m+n m^2)$ bit operations. The transform has $m$ passes
over $2^m$ addresses, each performing at most two reads and a write,
with binary counters, explicit address generation and coordinate tests
costing $O(m)$ per visited address. Copying the table costs $O(2^m m)$.
Parameter generation and all these loops together take
$O((\log n)^4+n m^2+2^m m^2)=O(n(\log n)^4)$ bit operations across both
servers. Scratch memory is discarded. Each persistent table is
$2^m\le8nb^2$ bits with at most $O(\log n)$ public metadata.
The aggregate persistent length across both servers is $2^{m+1}$
database-dependent bits, or $2^{m+1}+O(\log n)$ counting that metadata.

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

## 8. Joint bounds, admission and score

For the single public choice above let $a=20281953111478321597742394801/25000000000000000000000000000$. All envelopes denote
worst-case Big-O upper bounds in the same bit model.

| Resource | Full envelope | Growth index |
|---|---:|---:|
| $T$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $S$ | $n(\log_2 n)^2$ | $1$ |
| $C$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $P$ | $n(\log_2 n)^4$ | $1$ |
| $U$ | $n^a(\log_2 n)^{-124}$ | $a$ |
| $L$ | $n^a(\log_2 n)^{-124}$ | $a$ |

The exact probe count is $2V$ and communication is $2m+2V$. The
additional $O(\log n)$ query bits fit the communication envelope
because $a>0$. The work estimates in Section 7 include parameter
search and unranking, each of which is at most $O((\log n)^4)$ and
fits the corresponding work envelope. Correctness and privacy hold
for every $n\ge2$ and on every randomness branch. Since $a<9/10$,
the storage, setup, communication and both online work bounds satisfy
their admission budgets. The limsup index of $n^a(\log_2 n)^b$ is $a$
because $\log_2\log_2 n/\log_2 n\to0$. Claim 0 supplies the only
scored objective. No constant-probe milestone is claimed.
