# Finite-difference two-server PIR with a tightened probe exponent (43/53)

**Source:** Alexandra Henzinger and Seyoon Ragavan,
[*Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*](https://eprint.iacr.org/2025/2008), EUROCRYPT 2026.

This submission uses their homogeneous multilinear encoding and finite-difference
retrieval protocol **unchanged**. It claims no new construction. Its only
contribution is a tighter, fully rigorous probe analysis in this challenge's bit
model: the reference write-up rounded the Hamming-ball exponent up to
$41/50=0.82$. Section 6 instead proves $T(n)=O\big(n^{43/53}(\log_2 n)^{43/53}\big)$
via the exact integer inequality $3^{53}>2^{84}$, so the numeric growth index is
**43/53 ≈ 0.811321**. This lies just above the scheme's true exponent
$H(1/4)=2-\tfrac34\log_2 3\approx0.811278$, which is irrational and therefore
not representable in the rational grammar; see Section 9 for the novelty
statement. The argument does not import the paper's finite-size constants or its
optional computational-security communication reduction. This is an upper-bound
index, not a claim of a tight exponent or of accepted verifier status.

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

## 6. Elementary parameter bounds

All logarithms here have base 2. The middle binomial coefficient is largest
(the ratio of adjacent coefficients is $(m-j)/(j+1)$), and the sum of all
coefficients is $2^m$. Therefore

$$\binom m{\lfloor m/2\rfloor}\ge\frac{2^m}{m+1}.$$

For $a=\lceil\log_2 n\rceil\ge1$, taking $m_0=2a+2$ gives
$2^{m_0}/(m_0+1)\ge2^a\ge n$, since $2^{a+2}\ge2a+3$.
Thus the minimal $m\le2\lceil\log_2 n\rceil+2=O(\log n)$.
Since $\binom10=1<n$, the minimal $m$ satisfies $m\ge2$, and minimality at $m-1\ge1$ also gives

$$\frac{2^{m-1}}m\le\binom{m-1}{\lfloor(m-1)/2\rfloor}<n,
 \qquad 2^m<2mn=O(n\log n).\tag{3}$$

Since $k=\lfloor\lfloor m/2\rfloor/2\rfloor\le\lfloor m/2\rfloor/2\le m/4$, for $0\le t\le k$ we have $3^{-t}\ge3^{-m/4}$.
The binomial theorem yields

$$V\le3^{m/4}\sum_{t=0}^m\binom mt3^{-t}
 =3^{m/4}(4/3)^m=(4/3^{3/4})^m.$$

**Exact certificate.** The integers

$$3^{53}=19383245667680019896796723,\qquad 2^{84}=19342813113834066795298816$$

satisfy $3^{53}>2^{84}$ (both have 26 digits and the leading digits are
$19383\ldots>19342\ldots$). Cubing gives $3^{159}>2^{252}$. Now
$(4/3^{3/4})^{53}<2^{43}$ is equivalent, after raising both positive sides to
the fourth power, to $2^{424}<2^{172}\,3^{159}$, i.e. to $2^{252}<3^{159}$,
which holds. Hence $4/3^{3/4}<2^{43/53}$ and

$$V\le(4/3^{3/4})^m<2^{43m/53}<(2mn)^{43/53}.\tag{4}$$

Since $m\le2\lceil\log_2 n\rceil+2\le2\log_2 n+4\le6\log_2 n$ for $n\ge4$,
we get $2mn\le12\,n\log_2 n$ and therefore, for all $n\ge4$,

$$T=2V<2\cdot12^{43/53}\,n^{43/53}(\log_2 n)^{43/53}
 <24\,n^{43/53}(\log_2 n)^{43/53}.\tag{4'}$$

This is an explicit worst-case bound with an absolute constant; no limiting
argument is needed. For context (not used in any proof), the exact
Hamming-ball exponent is $\log_2(4/3^{3/4})=H(1/4)\approx0.8112781$, and
$43/53\approx0.8113208$ exceeds it by about $4.3\times10^{-5}$.
All constants are independent of the database, index and random coins.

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

**Setup.** A deliberately simple uniform implementation enumerates all $x$ and
all $D$-subsets in lexicographic order, using the first $n$ subsets as monomial
supports and their corresponding database bits as coefficients. It maintains
each next subset by a deterministic combination iterator, requiring at most
$O(m^2)$ bit operations including updating its binary counter. Evaluating one
monomial needs $O(m)$ Boolean operations and explicit scratch addressing. The
input coefficient is one database bit. Accumulating a table entry and its output
address fits in $O(m^2)$ cost per visited monomial. Enumerating all subsets is
not required: stop after the first $n$ on each $x$. Initializing the iterator
to $\{1,\ldots,D\}$ costs $O(m^2)$ per $x$, which is within the $O(nm^3)$
per-$x$ budget; the binomial table is computed once. Thus both servers' complete
setup costs $O(n2^m m^3)=O(n^2(\log n)^4)$ by (3). This includes input reads,
constructing and copying both output tables, and releasing the original database.
No preprocessing oracle is used. Temporary setup storage may be
$O(2^m+n+\mathrm{poly}(m))$ bits and is discarded; each final table is
$2^m$ bits and any public-parameter metadata is at most $O(m)$ bits.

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
| $T$, both servers' online data-bit probes | $n^{43/53}(\log_2 n)^{43/53}$ | $43/53$ |
| $S$, maximum persistent bits on one server | $n\log_2 n$ | $1$ |
| $C$, total query and reply bits | $n^{43/53}(\log_2 n)^{43/53}$ | $43/53$ |
| $P$, both servers' setup bit operations | $n^2(\log_2 n)^4$ | $2$ |
| $U$, both servers' online bit operations | $n^{43/53}(\log_2 n)^{255/53}$ | $43/53$ |
| $L$, all client bit operations per request | $n^{43/53}(\log_2 n)^{255/53}$ | $43/53$ |

Each table row denotes a Big-O bound for all sufficiently large $n$; correctness
and privacy hold for every $n\ge2$. In particular, exact probes are $T=2V$,
exact communication is $C=2m+2V$, and total server storage is
$2^{m+1}+O(m)$. Small instances need no different protocol. With public lengths,
no header is needed; even $O(m)$ framing bits would fit the communication bound.
Preprocessing reads are charged to $P$, not to the per-query probe count.

Derivations: $C=2m+2V=O(\log n)+O(n^{43/53}(\log_2n)^{43/53})$ by (4'), and
$m=O(\log n)$ is dominated. $U$ and $L$ are $O(Vm^4)$ by Section 7, and
$Vm^4=O\big(n^{43/53}(\log_2n)^{43/53}\cdot(\log_2 n)^4\big)
=O\big(n^{43/53}(\log_2n)^{255/53}\big)$ since $43/53+4=255/53$.
Total storage over both servers is $2^{m+1}+O(m)<4mn+O(m)=O(n\log n)$ by (3).

The storage envelope is within $O(n\log^2 n)$, and $43/53<9/10$ for C, U and L;
$P=O(n^2\log^4 n)$ is within $O(n^3\mathrm{polylog}n)$. All six bounds
therefore meet the fixed admission limits jointly. For an envelope
$n^a(\log_2 n)^b$ with $a>0$, the defined limsup index is $a$, since
$\log_2\log_2 n/\log_2 n\to0$. Thus claim 0 supplies the numeric score
$43/53$ if all claims are accepted. No constant-probe milestone is claimed.

## 9. Relation to prior work and novelty

The protocol (encoding, queries, finite-difference replies, Hermite
reconstruction) is exactly that of Henzinger and Ragavan, *Two-Server Private
Information Retrieval in Sublinear Time and Quasilinear Space* (EUROCRYPT 2026,
ePrint 2025/2008), building on Beimel–Ishai–Malkin (CRYPTO 2000) and
Woodruff–Yekhanin (CCC 2005). Their paper already identifies the asymptotic
quasilinear-storage exponent $H(1/4)+o(1)$ and states the finite-size bound
$12n^{0.82}$. **No new construction or new asymptotic exponent is claimed.**
The contribution here is only a self-contained, rigorous bound in this
challenge's rational grammar that is closer to $H(1/4)$ than the reference
submission's $41/50$: an explicit inequality
$T<24\,n^{43/53}(\log_2 n)^{43/53}$ for all $n\ge4$, certified by the single
integer comparison $3^{53}>2^{84}$, together with the jointly re-derived
$C,U,L$ envelopes. We stress that under rules.md the primary score is the growth index of the
**proved** envelope for claim 0; the reference submission proves only $41/50$
in this grammar, and this submission proves the strictly smaller index $43/53$
for the identical protocol. The modular-forms construction of Henzinger and Ragavan
(arXiv:2611.11859) reports the same two-server exponent $0.82$ with $n+1$ bits
of storage; it is not used here.
