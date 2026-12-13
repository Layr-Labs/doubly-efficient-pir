# Finite-difference PIR with a sharper envelope and subset-transform setup

**Source:** Alexandra Henzinger and Seyoon Ragavan,
[*Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*](https://eprint.iacr.org/2025/2008), EUROCRYPT 2026.

This submission retains their homogeneous multilinear encoding, finite-difference
retrieval, and the reference submission's grouped Hermite reconstruction. It
replaces the reference's direct monomial evaluation during setup with the standard
Boolean subset zeta transform. It also proves a sharper rational envelope using
an exact logarithm certificate. Put

$$\alpha=\frac{811279}{1000000}=0.811279.$$

The jointly claimed bounds are $T,C=O(n^\alpha)$, $S=O(n\log_2 n)$ per
server, $P=O(n(\log_2 n)^4)$, and $U,L=O(n^\alpha(\log_2 n)^4)$.
The reference claims $U=O(n^{41/50}(\log_2 n)^4)$ and
$P=O(n^2(\log_2 n)^4)$. The improvement is in its proved upper envelopes
and setup algorithm, not a new information-theoretic PIR construction or an
improvement on Henzinger--Ragavan's published entropy exponent. All arguments
needed here are supplied below; no paper theorem or earlier submission is an
unproved premise. No finite-size constants or computational-security reductions
are imported. An envelope's index is not an assertion of tight complexity or
of accepted verifier status.

**Provenance.** The starting proof is `submission/proof.md` of the challenge
repository at commit `f21931ad5a240929bf973f0102e9ad9b93a38e26`:
[reference snapshot](https://github.com/Layr-Labs/doubly-efficient-pir/blob/f21931ad5a240929bf973f0102e9ad9b93a38e26/submission/proof.md).
The unchanged encoding, query distribution, finite-difference identities,
Hermite uniqueness proof, and conservative online accounting are inherited from
that reference. Subset zeta transformation is a standard algorithm, not claimed
as original here. The rational certificate and its application to these six
joint resource envelopes are supplied explicitly for this submission.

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

**Preprocess.** Identify each subset $M\subseteq[m]$ with its $m$-bit mask.
Initialize $A[M]=0$ at all $2^m$ addresses, then set $A[E(s)]=DB[s]$ for
$s=1,\ldots,n$. Denote this initial coefficient array by $c$ (a notation
for the proof; no second copy is needed). For $b=1,\ldots,m$, visit masks
$M$ containing $b$ in increasing binary order and perform the in-place update

$$A[M]\leftarrow A[M]+A[M\setminus\{b\}]\quad\text{over }\mathbb F_2.$$

After all stages, install one immutable copy of $A$ on each server. Each
copy has $2^m$ bits and is indexed by the binary vector $x=1_M$.
Discard the original database and all setup scratch. This deterministic
algorithm generates both server states before any query and uses no randomness.
Both copies, all input reads, and all setup scratch work are charged to $P$.

Here is the transform invariant, which proves that the stored table is exactly
$f$. After stages $1,\ldots,j$, its entry at $M$ equals

$$A_j[M]=\sum_{Z\subseteq M\cap[j]}c[M\setminus Z].\tag{Z}$$

It holds at $j=0$. If $j\notin M$, the entry is unchanged. If $j\in M$,
adding the entry at $M\setminus\{j\}$ partitions the new sum according to
whether $j\in Z$. The source entry is not written at stage $j$, so in-place
execution gives exactly that induction. At $j=m$, (Z) becomes
$A_m[M]=\sum_{I\subseteq M}c[I]=f(1_M)$. Thus setup changes neither the
table nor any online behavior relative to direct polynomial evaluation.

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

For $a=\lceil\log_2 n\rceil\ge1$, taking $m_0=2a+2$ gives
$2^{m_0}/(m_0+1)\ge2^a\ge n$, since $2^{a+2}\ge2a+3$.
Thus the minimal $m\le2\lceil\log_2 n\rceil+2=O(\log n)$.
Minimality at $m-1$ also gives

$$\frac{2^{m-1}}m\le\binom{m-1}{\lfloor(m-1)/2\rfloor}<n,
 \qquad 2^m<2mn=O(n\log n).\tag{3}$$

Since $k\le m/4$, for $0\le t\le k$ we have $3^{-t}\ge3^{-m/4}$.
The binomial theorem yields

$$V\le3^{m/4}\sum_{t=0}^m\binom mt3^{-t}
 =3^{m/4}(4/3)^m=(4/3^{3/4})^m.$$

Set $h=\log_2(4/3^{3/4})=2-\tfrac34\log_2 3$. Since
$1<4/3^{3/4}<2$, we have $0<h<1$. We now prove $h<\alpha$ by exact
rational arithmetic, rather than a rounded numerical logarithm.

For $0<z<1$, integration of the geometric series gives

$$\ln\frac{1+z}{1-z}=2\sum_{j=0}^{\infty}\frac{z^{2j+1}}{2j+1}.$$

For completeness, $2/(1-z^2)=2\sum_{j\ge0}z^{2j}$; on every closed
subinterval of $[0,1)$ the series converges uniformly, so it may be integrated
term by term from 0 to $z$. Define the two fixed rational numbers

$$A_* = \sum_{j=0}^{9}\frac1{(2j+1)2^{2j+1}},\qquad
B_* = \sum_{j=0}^{9}\frac1{(2j+1)3^{2j+1}}
       +\frac9{8\cdot21\cdot3^{21}}.$$

Substituting $z=1/2$ gives $\ln3>2A_*$. For $z=1/3$, the omitted
tail, before multiplication by 2, is strictly less than

$$\frac1{21}\sum_{j=10}^{\infty}3^{-(2j+1)}
 =\frac9{8\cdot21\cdot3^{21}}.$$

Thus $\ln2<2B_*$. Clearing the denominators of these explicitly given
finite sums gives the exact identity

$$750000A_*-1188721B_*
 =\frac{51968620878056046883}{184706268018200248320}>0.$$

All denominators are positive, so
$\log_2 3>A_*/B_*>1188721/750000$, and therefore

$$h<2-\frac34\frac{1188721}{750000}
 =\frac{811279}{1000000}=\alpha.$$

The constants here are proof constants, not advice supplied to an algorithm.
Write $\delta=\alpha-h>0$. The volume bound and (3) yield

$$V\le2^{hm}<(2mn)^h
 =O(n^h(\log_2 n)^h)=O(n^\alpha).\tag{4}$$

For the last step put $x=\log_2 n\ge1$. The elementary inequality
$2^{\delta x}=\exp(\delta\ln2\,x)\ge\delta\ln2\,x$
and $x^h\le x$ show $x^h\le(\delta\ln2)^{-1}2^{\delta x}$.
This explicitly consumes the strict gap between $h$ and $\alpha$; no
logarithmic factor is dropped at equal exponents. Constants can be large but
are fixed independently of $n$, database, index and random coins. The full
non-rational intermediate bound $V\le2^{hm}$ is also retained; only the
proved rational envelope is scored.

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

**Setup.** Initializing and copying the arrays uses $O(2^m m)$ bit work,
charging $O(m)$ per explicitly addressed bit. Enumerating the first $n$
lexicographic $D$-subsets and inserting their input coefficients takes
$O(nm^2)$ bit work, using a deterministic combination iterator and $O(m)$-bit
input/output counters. At a transform stage, a binary counter can scan all
$2^m$ masks and test coordinate $b$; scanning is allowed in preprocessing.
There are exactly $2^{m-1}$ updates per stage. Constructing each address,
reading the two individual bits, XOR, and writing one bit, including counter
and scratch-memory operations, costs at most $O(m^2)$ per scanned mask.
Thus all $m$ stages cost $O(2^m m^3)$ bit operations. This conservative
bound also covers the tighter usual $O(2^m m^2)$ bit implementation.
Parameter generation costs $O(m^4)$ as above. Consequently both server
states are constructed within

$$P=O(2^m m^3+nm^2+m^4)=O(n(\log_2 n)^4),$$

by (3) and $m=O(\log n)$. This includes reading the database, zeroing
memory, constructing and installing both tables, and discarding scratch;
there is no preprocessing oracle or amortization over requests. Transient
setup space is $O(2^m+n+\mathrm{poly}(m))$ bits and is discarded. The two
final states consist solely of the two tables, with exactly $2^m$ bits per
server and $2^{m+1}$ bits total. No persistent parameter table is retained:
$n$ is public input and every online algorithm recomputes its parameters.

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
| $T$, both servers' online data-bit probes | $n^{811279/1000000}$ | $811279/1000000$ |
| $S$, maximum persistent bits on one server | $n\log_2 n$ | $1$ |
| $C$, total query and reply bits | $n^{811279/1000000}$ | $811279/1000000$ |
| $P$, both servers' setup bit operations | $n(\log_2 n)^4$ | $1$ |
| $U$, both servers' online bit operations | $n^{811279/1000000}(\log_2 n)^4$ | $811279/1000000$ |
| $L$, all client bit operations per request | $n^{811279/1000000}(\log_2 n)^4$ | $811279/1000000$ |

Each table row denotes a Big-O bound for all sufficiently large $n$; correctness
and privacy hold for every $n\ge2$. In particular, exact probes are $T=2V$,
exact communication is $C=2m+2V$, and total server storage is
$2^{m+1}$. Since $m=O(\log n)=O(n^\alpha)$, the query bits fit the
claimed communication envelope as well. Small instances need no different protocol. With public lengths,
no header is needed; even $O(m)$ framing bits would fit the communication bound.
Preprocessing reads are charged to $P$, not to the per-query probe count.

The storage envelope is within $O(n\log^2 n)$, and $\alpha<9/10$ for C, U and L;
$P=O(n\log^4 n)$ is within $O(n^3\mathrm{polylog}n)$. All six bounds
therefore meet the fixed admission limits jointly. For an envelope
$n^a(\log_2 n)^b$ with $a>0$, the defined limsup index is $a$, since
$\log_2\log_2 n/\log_2 n\to0$. Thus claim 4 ($U$) supplies the numeric score
$811279/1000000$ if all claims are accepted. No constant-probe milestone is claimed.
