# One spectral array with a seed certified for every mask

Fix a selected component of physical size $M=2^p$ and record
width $b\in\{1,2,3,5\}$. Let $Q=2^b+1$ and let $D_u$ be
the canonical Walsh residue at logical frequency $u$.

## Fixed-width state and variable-length reply

Given a shift $s(u)\in\{0,\ldots,Q-1\}$, replace $D_u$
by the canonical digit $z=(D_u+s(u))\bmod Q$. Store a
slot of exactly $b+1$ bits indexed by $u$. For
$0\le z<2^b-1$ its first $b$ bits encode $z$ in
least-significant-bit order and its last bit is zero.
For $z\in\{2^b-1,2^b\}$ the prefix of $b$ bits is all ones
and the last bit distinguishes the two values in increasing
order. The Walsh role reads and sends the prefix and
reads and sends the last bit exactly when the prefix is all
ones. This parsing needs no seed at that role, and the
client knows from the same prefix whether to consume the
last bit. The client reverses the shift to recover $D_u$.

Represent $u$ by its $p$-bit polynomial in a field
$\mathbb F_{2^p}$ defined by a monic irreducible polynomial
of degree $p$ over $\mathbb F_2$. The shift uses the first
13 low coefficient bits of
\[
 H(u)=h_0+h_1u+h_2u^2+h_3u^3
\]
as a binary integer and reduces it modulo $Q$.
The public guard requires $p\ge13$. The raw role stores
the $4p$ seed bits of $h_0,h_1,h_2,h_3$ and the $p$ lower
bits of the monic polynomial. Its reply contains all these
$5p$ bits for the component on every mask, including masks
for which the Walsh role's answer is empty. These headers
are in the same fixed order as the components. The Walsh
role stores just the one array of fixed-size slots. The
setup can find the first irreducible polynomial by
enumerating monic candidates and testing coprimality with
$X^{2^j}-X$ for $j=1,\ldots,\lfloor p/2\rfloor$.
A reducible monic polynomial has a factor of degree in
that range. Each irreducible factor of degree $j$ divides
$X^{2^j}-X$. Exact squaring and Euclidean gcd perform
these tests in polynomial bit work in $p$ per candidate.
The usual existence of fields of each finite prime-power
size supplies an irreducible polynomial. The client gets
its representation in the charged header.

## Deterministic existence and seed search

First give the coefficient seed of length $m=4p$ the
uniform distribution. At any at most four distinct field
points, the values $H(u)$ are independent uniform field
elements: evaluation is a surjective linear map by
the invertible square Vandermonde matrix on those points.
The selected 13-bit projections stay independent and
uniform. Let $B_u$ indicate that the shifted digit takes
a long code. The probability $\mu_u$ under this uniform
seed model is at most $2/Q+2^{-12}$, since each of the
two shifts making the digit long has at most
$\lceil 2^{13}/Q\rceil$ representatives.

Instead enumerate the following smaller, explicitly given
family of seeds. Let $\eta=2^{-10}$,
$\delta=2^{-68}/M$, and choose the least integer $t$
with $2^t\ge m/\delta$. In $\mathbb F_{2^t}$ use every
ordered pair $(a,c)$ to define its seed bits by
\[
 s_j=\operatorname{Tr}(a c^j),\qquad 0\le j<m .
\]
The trace is the sum of the $t$ successive powers by
squaring, lies in $\mathbb F_2$, and is a nonzero
linear map. It is nonzero because its polynomial has
degree $2^{t-1}<2^t$ and is not the zero polynomial.
A nonempty parity of these seed bits has mean sign of
absolute value at most $(m-1)/2^t\le\delta$ over the
ordered pairs. Indeed the parity is
$\operatorname{Tr}(a P(c))$ for a nonzero polynomial
$P$ of degree at most $m-1$. At a nonroot it is fair
over uniform $a$, and there are at most $m-1$ roots.
Here this auxiliary field is generated once in setup
by the same finite polynomial search, with degree $t$.
Neither the auxiliary representation nor its pair
indices are persistent.

For any mask $y$ with $\dim L_y=d$, let $A_y$ denote
its needed logical frequencies, the images under
$J^{-T}$ of $L_y^\perp$ (take $J=I$ on full components).
Each such set has exactly $R=2^{p-d}$ distinct elements.
Put $X_u=B_u-\mu_u$. Under the fully uniform seed,
four-wise independence gives
\[
 {\mathbb E}\left(\frac1R\sum_{u\in A_y}X_u\right)^4
 \le \frac{R+6\binom R2}{R^4}\le\frac3{R^2}.
\]
A product of at most four of these centered variables
uses at most 52 projected binary bits and has absolute
value at most one. Its Fourier expansion as a function
of those bits has coefficient absolute sum at most
$2^{26}$ by Parseval and Cauchy--Schwarz. The projected
bits on distinct points are independent linear forms
of the uniform seed (including repeated points only
once). Their nonempty parities are therefore nonzero
linear forms of the seed, each with bias at most
$\delta$ in the smaller family. Each product expectation
changes by at most $2^{26}\delta$. Applying that bound
to all ordered fourth-moment terms, the moment of the
normalized sum on the smaller family is at most
$3/R^2+2^{26}\delta$.

The exact public guard for a selected layout is
\[
                  R^2\ge12\cdot 2^{40}M.
\]
Markov's inequality at threshold $\eta$ and the union
bound over at most $M$ full-rank masks give failure
probability at most
\[
 M(3/R^2+2^{26}\delta)/\eta^4\le 1/2 .
\]
Hence at least one enumerated pair works simultaneously
for all those masks, for every fixed database.
For such a seed, the fraction of long residues in
each reply is at most $2/Q+2^{-12}+\eta$.
For the four labels use the strict rational upper widths
\[
 (W_1,W_2,W_3,W_5)
 = (167/100,\ 1201/500,\ 403/125,\ 2531/500).
\]
Each exceeds $b+2/(2^b+1)+5/4096$ by rational comparison.
Thus some seed gives spectral probes at most $W_bR$
on every nonempty coded reply. The setup selects the
first seed passing that particular rational bound directly
by the exact computation below. This is deterministic
and never falls back on a database-dependent exception.

## Verify the whole family of query constraints per seed

For one candidate, build $F(u)$ on physical frequencies:
it is the indicator that the logical residue at $J^{-T}u$
has a long code under the candidate seed. The map is
public and invertible. Direct evaluation, field operations
and addressing take $O(M\ell^3)$ bit work for
$\ell=\lceil\log_2(n+1)\rceil$. Rank flags for all $y$
can be computed once by binary elimination on the masked
code and kept in a transient table.

Identify vectors with their supports and, for a subset $S$,
form
\[
 G(S)=\sum_{u:S\subseteq\operatorname{supp}(u)}F(u),
 \qquad
 w(S)=|\{v:S\subseteq\operatorname{supp}(c(v))\}|.
\]
The two arrays are superset zeta transforms of the
long flags and the public codeword indicator, respectively.
The code has full rank by its public guard, so the
indicator counts each codeword once including zero.
Expanding $(-1)^{x\cdot u}=\prod_{i\in\operatorname{supp}(u)}(1-2x_i)$,
then interchanging the sums, gives the exact integer identity
\[
 \sum_v \widehat F(y\odot c(v))
 =\sum_{S\subseteq\operatorname{supp}(y)}(-2)^{|S|}G(S)w(S),
\]
with the unnormalized integer Walsh coefficient on the left.
The right array is obtained for every $y$ by a subset zeta
transform of the pointwise weighted products. At a full-rank
$y$, Walsh orthogonality says that the left side divided by
$2^d$ is the sum of $F$ on $L_y^\perp$. Check, using only
integer comparisons, whether $bR$ plus that count is at
most $W_bR$. Ignore masks for which the reply is empty.
The common $w$ and rank flags are reused for every seed.
Each transform has $O(Mp)$ elementary additions on
$O(p)$-bit integers, including addressable temporary arrays.
The largest intermediate absolute value is at most $M^4$,
from $G,w,2^{|S|}\le M$ and summing at most $M$ terms.
Address calculations and integer products take
$O(M\ell^3)$ bit work per candidate including creation
of the flags.

The two polynomial searches take $O((M+2^t)\operatorname{poly}(\ell))$
work, and $2^t=O(Mp)$ with the fixed bias constant.
Brute force seed enumeration has $2^{2t}=O(M^2p^2)$ pairs.
Generating one seed by repeated field multiplications,
trace and squaring costs at most $O(\ell^6)$, including
bit addressing. Its verification costs
$O(M\ell^3)$. Multiplying by the number of pairs gives
$O(M^3\ell^8)$, with ample room for addressed arithmetic.
Finally materialize the one certified array, write its raw
header, and discard all temporary tables and the old logical
Walsh array. Since the public component capacities satisfy
$\sum M=O(n)$, the joint preprocessing cost of the search,
transforms and geometry is $O(n^3(\log_2 n)^8)$.

The explicit search is an asymptotic construction with a
large fixed factor, including the fixed inverse-bias constant.
A layout below the public guard uses the stated unseeded
fallback instead. No step of the search is an online
oracle or a persistent table.
