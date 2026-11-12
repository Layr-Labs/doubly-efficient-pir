# Sharper joint bounds for finite-difference two-server PIR

**Source:** Alexandra Henzinger and Seyoon Ragavan,
[*Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*](https://eprint.iacr.org/2025/2008), EUROCRYPT 2026.

This candidate retains the published homogeneous multilinear encoding and
finite-difference retrieval protocol. It claims no new PIR construction.
Its contribution relative to the included reference is a sharper, fully proved
rational probe envelope, a square-root-log storage envelope, and uniform
Boolean-zeta preprocessing instead of monomial-by-monomial evaluation.
Put $a=811279/1000000$. The scored upper envelope is
$n^a(\log_2 n)^{a/2}$, with growth index exactly $a=0.811279$.
This is neither a tight lower bound nor a claim of accepted verifier status.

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

**Preprocess.** Allocate a transient array $F$ of $2^m$ bits, initially zero.
Enumerate the first $n$ degree-$D$ supports in the public order, placing $DB[s]$
at coordinate $E(s)$. For each coordinate $j=1,\ldots,m$, visit each vector $x$
with $x_j=1$ and replace $F[x]$ by $F[x]+F[x+1_{\{j\}}]$ over $\mathbb F_2$.
The two entries differ only in coordinate $j$, so the source entry is unchanged
in this pass. After the passes, copy the array to each server as an immutable
truth table indexed by $x$. The invariant after a set $J$ of processed
coordinates is that the entry at $x$ is the sum of initial entries whose
unprocessed coordinates equal $x$ and whose processed coordinates form a
subset of $x$. Induction on passes proves the invariant, hence finally
$F[x]=\sum_{A\subseteq\mathrm{supp}(x)}F_{initial}[1_A]=f(x)$.
Discard the input and transient setup state with charged erasure. The servers
store no derivative tables, hints or keys. Both output copies are charged.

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

For $b=\lceil\log_2 n\rceil\ge1$, taking $m_0=2b+2$ gives
$2^{m_0}/(m_0+1)\ge2^b\ge n$, since $2^{b+2}\ge2b+3$.
Thus the minimal $m\le2\lceil\log_2 n\rceil+2=O(\log n)$.
For sharper storage, consider $X$ equal to the sum of $t$ independent fair
bits. Direct expansion gives $\mathbb EX=t/2$ and
$\mathbb E(X-t/2)^2=t/4$. Since the squared deviation is at least $t$ on
$|X-t/2|\ge\sqrt t$, that event has probability at most $1/4$.
At most $2\sqrt t+1$ integers lie in the complementary interval. Each
has probability at most $2^{-t}\binom t{\lfloor t/2\rfloor}$.
Consequently, for every integer $t\ge1$,

$$\binom t{\lfloor t/2\rfloor}
 \ge {3\,2^t\over4(2\sqrt t+1)}
 \ge {2^t\over4\sqrt t}.$$

For $n\ge2$, the minimal $m$ is at least 2. Apply this inequality at $m-1$
and minimality to obtain

$$2^m<8n\sqrt{m-1}=O(n\sqrt{\log_2 n}).\tag{3}$$

Since $k\le m/4$, the binomial theorem gives

$$V\le3^{m/4}\sum_{t=0}^m\binom mt3^{-t}
 =(4/3^{3/4})^m.$$

Here is an exact rational certificate for the strict exponent estimate used
below; it avoids reliance on a floating point entropy value. Define

$$A=2\sum_{j=0}^{31}{(1/2)^{2j+1}\over2j+1},\qquad
 B=2\sum_{j=0}^{31}{(1/3)^{2j+1}\over2j+1}
   +{2(1/3)^{65}\over65(1-1/9)}.$$

The geometric series integrated between zero and $z$ gives
$\log((1+z)/(1-z))=2\sum_{j\ge0}z^{2j+1}/(2j+1)$ for $0<z<1$,
with a tail after $j=31$ bounded above by
$2z^{65}/(65(1-z^2))$. These are natural logarithms, so
$A<\ln3$ and $\ln2<B$. Direct rational arithmetic gives the certificate

$$3A-4(2-a)B> {1\over1000000}>0.\tag{4a}$$

This finite inequality can also be verified by multiplying by the positive
product of its displayed denominators; it contains only the 32 explicitly
specified rational summands, not a numerical approximation premise.
It follows that $3\ln3>4(2-a)\ln2$, and hence
$\log_2(4/3^{3/4})<a$. Thus, using (3),

$$V\le2^{am}=O(n^a(\log_2 n)^{a/2}).\tag{4}$$

No irrational exponent is inserted into the structured bound grammar.
All implied constants are independent of database, index and coins.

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

**Setup.** Initialize the $2^m$ array entries with explicit $m$-bit
addresses, costing $O(m2^m)$ bit operations. The degree-$D$ combination iterator
visits only the first $n$ supports, using $O(m^2)$ bit operations per support
including addressing, input reads and writes. Each of the $m$ zeta passes
visits $2^{m-1}$ pairs, constructs two $m$-bit addresses, performs two bit
reads and one bit write and updates its counters. With ordinary binary
arithmetic all this costs $O(m)$ per pair, or $O(m^2 2^m)$ in total.
One explicit implementation enumerates all $(m-1)$-bit vectors, inserting
coordinate 0 and 1 at position $j$ for the source and destination; address
formation takes $O(m)$, without any nonuniform table. Copying the final
array to both servers and erasing all transient database-dependent state
costs $O((2^m+n)m)$. The public Pascal triangle is computed once in
$O(m^4)$ work; it is transient. This gives total
$O(m^2 2^m+nm^2+m^4)=O(n(\log_2 n)^{5/2})$ bit operations by (3).
This counts setup reads and writes, even though only online probes are scored.
Temporary setup memory is $O(2^m+n+\mathrm{poly}(m))$ bits and is discarded.
Each final server state consists of $2^m$ data bits and at most $O(m)$ metadata.
Thus per-server and combined storage are $O(n(\log_2 n)^{1/2})$.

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
| $T$, both servers' online data-bit probes | $n^a(\log_2 n)^{a/2}$ | $a$ |
| $S$, maximum persistent bits on one server | $n(\log_2 n)^{1/2}$ | $1$ |
| $C$, total query and reply bits | $n^a(\log_2 n)^{a/2}$ | $a$ |
| $P$, both servers' setup bit operations | $n(\log_2 n)^{5/2}$ | $1$ |
| $U$, both servers' online bit operations | $n^a(\log_2 n)^{4+a/2}$ | $a$ |
| $L$, all client bit operations per request | $n^a(\log_2 n)^{4+a/2}$ | $a$ |

Here $a=811279/1000000$ and every row is a Big-O bound for sufficiently
large $n$. Correctness and privacy hold for every $n\ge2$. Exact online
probes are $2V$, communication is $2m+2V$, and combined persistent storage
is $2^{m+1}+O(m)$. Fixed public message lengths require no header; adding
$O(m)$ framing bits would preserve the stated bound. Preprocessing reads
and writes are charged to $P$, not to online $T$. No amortization is used.

All six claims refer to the same parameters and algorithms. Storage fits
$O(n\log^2n)$, preprocessing fits $O(n^3\mathrm{polylog}n)$, and
$a<9/10$ ensures admission for $C,U,L$. For each displayed envelope
$n^b(\log_2n)^c$, its polynomial growth index is $b$, by taking logarithms
and using $\log_2\log_2n/\log_2n\to0$. This proves the exact declared
indices; it does not assert tightness of actual costs. No constant-probe
milestone is claimed. The optional computational-security communication
reduction from the source paper is not used.
