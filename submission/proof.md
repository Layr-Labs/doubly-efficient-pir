# Finite-difference PIR: pure rational-power online bounds

**Source:** Alexandra Henzinger and Seyoon Ragavan,
[*Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*](https://eprint.iacr.org/2025/2008), EUROCRYPT 2026.

This submission uses the challenge starter's Henzinger–Ragavan homogeneous
multilinear encoding and finite-difference retrieval protocol. Its persistent truth tables and online
algorithms are unchanged; setup now computes those tables by a subset transform. It claims
no new construction and no improvement over that paper's asymptotic entropy
exponent. Its contribution is a tighter supported rational upper envelope than
the starter's conservative 41/50: the exact entropy certificate and positive
exponent gap yield
$T=O(n^{81127812445913287/100000000000000000})$, whose growth index is **81127812445913287/100000000000000000 = 0.81127812445913287**.
The full argument is supplied below, including correctness, privacy and the
joint bit-operation bounds. This is an upper bound index, not a tight exponent
or a claim of accepted verifier status. The protocol source is the repository starter. The subset transform is a
standard elementary Boolean-lattice algorithm, proved explicitly here; no
novelty is claimed for it. Relative to the starter, setup is reduced from
quadratic to quasilinear work, the storage logarithm is reduced from one to
one half by an elementary central-binomial estimate, and the scored rational
total online server-work envelope is sharpened using the explicit finite-sum certificate below.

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

**Preprocess.** Allocate a bit array $A$ indexed by subsets of $[m]$.
Initialize every entry to zero and set $A[E(s)]=DB[s]$ for $1\le s\le n$.
For $j=1,\ldots,m$, visit every subset $X$ containing $j$ and replace
$A[X]$ by $A[X]+A[X\setminus\{j\}]$ over $\mathbb F_2$.
After all $m$ passes, give each server a copy of $A$ as its immutable truth
table. Discard the input database and all other database-dependent setup state.
This deterministic subset-zeta transform computes the same table as direct
polynomial evaluation: after pass $j$, entry $X$ is the sum of original
coefficients indexed by subsets obtained from $X$ by deleting any subset of
$X\cap[j]$. This invariant follows by induction; the two entries combined
in pass $j$ partition these deletions according to whether $j$ is deleted.
The entry $X\setminus\{j\}$ is not updated during that pass, so the
in-place implementation has the stated invariant. At the end,
$A[X]=\sum_{S\subseteq X}A_{\mathrm{initial}}[S]=f(1_X)$.
Thus this is exactly the truth table used in the correctness proof below.
The cost of initialization, the transform and both server copies is charged.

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
 \qquad 2^m<2mn=O(n\log n).$$

For the sharper storage estimate, put $c_r=4^{-r}\binom{2r}{r}$ for
$r\ge1$. We have $c_1=1/2$ and

$$\frac{c_{r+1}}{c_r}=\frac{2r+1}{2r+2}
 \ge\sqrt{\frac r{r+1}},$$

because squaring and clearing denominators reduces this inequality to $1\ge0$.
Induction gives $c_r\ge1/(2\sqrt r)$. For odd $h=2r+1\ge3$,

$$2^{-h}\binom h{\lfloor h/2\rfloor}
 =\frac{2r+1}{2r+2}c_r\ge\frac{1}{4\sqrt r}
 \ge\frac{1}{4\sqrt h}.$$

The even case follows from the bound for $c_r$, and $h=1$ is immediate.
Thus $\binom h{\lfloor h/2\rfloor}\ge2^h/(4\sqrt h)$ for every $h\ge1$.
Apply this at $h=m-1$ (where $m\ge2$ for $n\ge2$) and use minimality:

$$n>\binom{m-1}{\lfloor(m-1)/2\rfloor}
 \ge\frac{2^{m-1}}{4\sqrt{m-1}},\qquad
 2^m<8n\sqrt m=O(n\sqrt{\log n}).\tag{3}$$

Since $k\le m/4$, for $0\le t\le k$ we have $3^{-t}\ge3^{-m/4}$.
The binomial theorem yields

$$V\le3^{m/4}\sum_{t=0}^m\binom mt3^{-t}
 =3^{m/4}(4/3)^m=(4/3^{3/4})^m.$$

We now give a self-contained exact rational certificate for a sharper exponent.
Here $\ln$ denotes the natural logarithm. For $0<z<1$ and integer $K\ge1$,
expanding the finite geometric sum and integrating $2/(1-t^2)$ on $[0,z]$
gives

$$\ln\frac{1+z}{1-z}=2\sum_{j=0}^{K-1}\frac{z^{2j+1}}{2j+1}+R_K(z),
\qquad 0<R_K(z)\le\frac{2z^{2K+1}}{(2K+1)(1-z^2)}.$$

Indeed the remainder is $2\int_0^z t^{2K}/(1-t^2)\,dt$;
replacing $1/(1-t^2)$ by $1/(1-z^2)$ proves the stated bound.
Define the following fixed rational numbers, with $K=30$:

$$\ell=2\sum_{j=0}^{29}\frac{1}{(2j+1)2^{2j+1}},\qquad
u=2\sum_{j=0}^{29}\frac{1}{(2j+1)3^{2j+1}}
   +\frac{2}{61\cdot3^{61}}\frac98.$$

The integral inequalities show $\ln3>\ell>0$ and $0<\ln2\le u$.
Writing $a=81127812445913287/100000000000000000$, ordinary rational arithmetic gives

$$\ell-\frac43(2-a)u
 =\frac{3252649940257512791935754416598813865415426444548326874882289339}{579808004986900703431077351159803968955071515045438984070103040000000000000000000}>0.$$

The displayed identity uses only the two explicitly defined 30-term finite
sums and integer arithmetic; it can be checked by clearing denominators.
It follows that
$\log_2 3=\ln3/\ln2>\ell/u>\frac43(2-a)$, and therefore

$$\log_2(4/3^{3/4})=2-\tfrac34\log_2 3<a.$$

Put $\gamma=\log_2(4/3^{3/4})=2-\frac34\log_2 3$.
The certificate proves the strict inequality $\gamma<a$. Also
$0<\gamma<1$, since $1<4/3^{3/4}<2$ (raise to the fourth power to check).
The volume estimate and (3), retaining the actual exponential base, give

$$V\le2^{\gamma m}<(8n\sqrt m)^\gamma
 =O(n^\gamma(\log n)^{\gamma/2}).\tag{4}$$

Let $\delta=a-\gamma>0$, an absolute constant independent of $n$, the
database, the index and the random coins. For every fixed $b\ge0$,

$$(\log_2 n)^b=O(n^\delta).\tag{5}$$

For completeness, put $x=\log_2 n$ and choose an integer $B>b$.
The exponential series gives
$2^{\delta x}=\exp(\delta(\ln2)x)\ge
(\delta(\ln2)x)^B/B!$, which eventually dominates $x^b$.
Thus even the stronger intermediate envelope $Vm^4$ is $O(n^a)$,
using $b=\gamma/2+4$ in (5). In particular $V=O(n^a)$.
We use this fixed, rigorously positive exponent gap to absorb the online
logarithms. The gap is small, and the resulting Big-O constants and asymptotic
threshold may be extremely large. No finite-size constants or tightness are
claimed, and the declared rational index remains strictly above the published
entropy exponent. The square-root logarithmic storage and setup bounds do not
use this absorption and retain their explicit factors.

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

**Setup.** Initialize the $2^m$-bit coefficient array. Enumerate the first
$n$ lexicographic $D$-subsets with a combination iterator to place the input
bits. All array addresses and counters have $O(m)$ bits. There are
$2^m$ initializations, $n$ coefficient placements, and $m2^{m-1}$ transform
updates. Each update reads two bits and writes one bit; copying the final array
to both server states costs $O(2^m m)$ additional bit operations. Parameter
computation costs $O(m^4)$. Each transform update constructs two $m$-bit
addresses, reads two bits, XORs them, writes one bit and increments an
$m$-bit counter. Ordinary bit algorithms cost $O(m^2)$ per update even
allowing scratch-address overhead. Initialization and combination-iterator
coefficient placement also cost at most $O(m^2)$ per item. Since $n\le2^m$,
total setup is $O(2^m m^3+m^4)=O(n(\log n)^{7/2})$ by (3), as declared.
The standalone $m^4$ term fits since $m=O(\log n)$ and
$(\log n)^{1/2}=O(n)$, for example by the elementary exponential-series bound.
No arbitrary-precision operation, preprocessing oracle or free lookup is used.
Temporary setup storage is $O(2^m+n+\mathrm{poly}(m))$ bits and is discarded;
each final table contains exactly $2^m$ bits, with at most $O(m)$ public metadata.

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
| $T$, both servers' online data-bit probes | $n^{81127812445913287/100000000000000000}$ | $81127812445913287/100000000000000000$ |
| $S$, maximum persistent bits on one server | $n(\log_2 n)^{1/2}$ | $1$ |
| $C$, total query and reply bits | $n^{81127812445913287/100000000000000000}$ | $81127812445913287/100000000000000000$ |
| $P$, both servers' setup bit operations | $n(\log_2 n)^{7/2}$ | $1$ |
| $U$, both servers' online bit operations | $n^{81127812445913287/100000000000000000}$ | $81127812445913287/100000000000000000$ |
| $L$, all client bit operations per request | $n^{81127812445913287/100000000000000000}$ | $81127812445913287/100000000000000000$ |

Each table row denotes a Big-O bound for all sufficiently large $n$; correctness
and privacy hold for every $n\ge2$. In particular, exact probes are $T=2V$,
exact communication is $C=2m+2V$, and total server storage is
$2^{m+1}+O(m)$. Small instances need no different protocol. With public lengths,
no header is needed; even $O(m)$ framing bits would fit the communication bound.
Preprocessing reads are charged to $P$, not to the per-query probe count.

The storage envelope is within $O(n\log^2 n)$, and $81127812445913287/100000000000000000<9/10$ for C, U and L;
$P=O(n(\log n)^{7/2})$ is within $O(n^3\mathrm{polylog}n)$. All six bounds
therefore meet the fixed admission limits jointly. For an envelope
$n^a(\log_2 n)^b$ with $a>0$, the defined limsup index is $a$, since
$\log_2\log_2 n/\log_2 n\to0$. Thus claim 4 ($U$) supplies the numeric score
$81127812445913287/100000000000000000$ if all claims are accepted. No constant-probe milestone is claimed.
