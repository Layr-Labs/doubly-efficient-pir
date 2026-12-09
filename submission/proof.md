# Padded punctured-flat Walsh two-server PIR: server-work index 443/559

## 1. Provenance, prior work, and what is claimed here

The architecture used below — asymmetric servers, one storing raw
database bits and the other storing an $\mathbb F_3$ Walsh–Hadamard
transform, a derandomised binary linear code whose zero-coordinate
blocks ("raw list") cover an affine flat punctured at the target point,
and reconstruction by a character sum over the annihilator of the
flat — is the punctured-affine-flats construction first submitted by
`yukonautominer` (DEV submission `1c58ad0e`), documented and restated
in the challenge repository report
`depir-cheaper-yukon-summary.pdf`. Its first $\mathbb F_3$ Walsh table
on this board was submitted by `mpjunior92`. The production-board
candidate `0ccb1267-e12b-45e8-bb75-9dca8e468467` (Holindauer,
resubmitting PR #1287 of `mpjunior`/`yukonautominer`) carries a
word-block descendant of the same identity and greedy code; a
concurrent validating submission `fa14dc60-66b7-462e-95c3-146b5657530d`
also presents the single padded-block form. **No novelty is claimed
for the core architecture, the flat identity, or the greedy code.**
The finite-difference reference scheme is Henzinger–Ragavan,
*Two-Server Private Information Retrieval in Sublinear Time and
Quasilinear Space* (EUROCRYPT 2026; ePrint 2025/2008), and their
modular-forms follow-up (arXiv:2611.11859) is related Fourier-sparse
prior work. Neither is used as a black box here: every step needed
is proved below.

The contribution of this submission is a clean, self-contained
instance of the padded punctured-flat scheme under the current
`pir-server-work-v1` contract, with:

* one padded block ($1$-bit words, modulus $3$) instead of word
  blocks, sentinel codecs, or conditional finite-size layouts;
* a repeated raw list (repetitions kept and charged), so no sorting
  or deduplication is needed on the raw side;
* complete worst-case bit-operation accounting for preprocessing,
  both servers, and the client, with public objects (parameters and
  code) recomputed from $n$ by every algorithm that needs them;
* the rational growth index $\alpha = 443/559 = 0.7924866\ldots$ for
  total online server work, certified by the elementary integer
  inequality $3^{559}<2^{886}$ (Section 7, by a decimal squaring chain). The scheme's own balance
  exponent is $\theta = \tfrac12\log_2 3 = 0.792481\ldots$; $443/559$
  is a slightly weaker, elementary-to-verify rational envelope above
  $\theta$, with explicit positive logarithmic factors retained.

### Joint bounds claimed

| Resource | Claimed upper envelope | Growth index |
|---|---|---:|
| $T$, both servers' online data-bit probes | $O(n^{443/559})$ | $443/559$ |
| $S$, maximum persistent bits on one server | $O(n)$ | $1$ |
| $C$, total query and reply bits | $O(n^{443/559})$ | $443/559$ |
| $P$, both servers' preprocessing bit operations | $O(n(\log_2 n)^2)$ | $1$ |
| $U$, both servers' online bit operations | $O(n^{443/559}(\log_2 n)^4)$ | $443/559$ |
| $L$, all client bit operations per request | $O(n^{443/559}(\log_2 n)^4)$ | $443/559$ |

All six rows are for the single scheme and parameter choice below,
for every $n\ge2$ (correctness and privacy), with the envelopes
holding for all sufficiently large $n$ on every randomness branch.

## 2. Parameters and representations

Fix an integer $n\ge2$. All logarithms are base $2$.

* $m=\lceil\log_2 n\rceil\ge1$, $N=2^m$. Then $n\le N<2n$
  (proved in Section 7).
* $d=\max\{e\ge0: 4^e3^m\le4^m\}$. Since $e=m$ fails for $m\ge1$,
  $0\le d<m$ unless $m=0$ (excluded here).
* Identify $[N]=\{0,\dots,N-1\}$ with $\mathbb F_2^m$ by binary
  expansion: coordinate $j$ ($0\le j<m$) is bit $j$ of the integer.
  Addition in $\mathbb F_2^m$ is XOR, written $\oplus$ or $+$;
  the dot product is $u\cdot v=\sum_j u_jv_j\bmod2$;
  $y\odot c$ is the coordinatewise product
  $(y\odot c)_j=y_jc_j$; $\mathrm{wt}(c)$ is Hamming weight.
* $DB\in\{0,1\}^n$ is padded with zeros to $DB_{\mathrm{pad}}\in
  \{0,1\}^N$: $DB_{\mathrm{pad}}[x]=DB[x]$ for $x<n$ (as an integer
  index) and $0$ for $n\le x<N$. The requested index $i\in[n]$ is
  viewed as a vector $\mathbf i\in\mathbb F_2^m$; note
  $DB_{\mathrm{pad}}[\mathbf i]=DB[i]$.

The code $c:\mathbb F_2^d\to\mathbb F_2^m$ is the public linear map
chosen in Section 3. For $a\ne0$ put
$B_a=\{z\in\mathbb F_2^m:z\odot c(a)=0\}$, the subcube of vectors
vanishing on $\mathrm{supp}(c(a))$; $|B_a|=2^{m-\mathrm{wt}(c(a))}$.

Server $1$ (Walsh server) stores, for each $u\in\mathbb F_2^m$,
$$W(u)=\sum_{x\in\mathbb F_2^m}(-1)^{u\cdot x}DB_{\mathrm{pad}}[x]
\pmod 3,$$
computed in $\mathbb F_3$ with $-1=2$. Each residue is one of
$0,1,2$, stored in $2$ bits. Server $0$ (raw server) stores
$DB_{\mathrm{pad}}$ itself, $N$ bits.

## 3. The public code by conditional expectations

The code is specified by columns $v_0,\dots,v_{m-1}\in\mathbb F_2^d$,
chosen greedily as follows; then $c(a)_j=a\cdot v_j$.
Elements of $\mathbb F_2^d$ are represented as integers
$0,\dots,2^d-1$ (bit $k$ is coordinate $k$), and dot products are
parities. For $d=0$ every column is forced to the unique element
of $\mathbb F_2^0$ and $c(0)=0$. The public integers $n$ and $i$
are given in binary ($O(m)$ bits), as in the stated RAM model.

Choose the columns one at a time. After columns
$v_0,\dots,v_{t-1}$ are fixed ($0\le t<m$), let
$w_t(a)=\#\{s<t:a\cdot v_s=1\}$ for $a\in\mathbb F_2^d$.
For a candidate next column $v\in\mathbb F_2^d$ define the integer
score
$$\mathrm{Score}_t(v)=\sum_{a\ne0}2^{\,m-w_t(a)-[a\cdot v]},$$
where $[a\cdot v]\in\{0,1\}$ is the dot-product bit. Choose the
minimising $v$, breaking ties by smallest integer value.

**Lemma 3.1 (moment bound and injectivity).** Let
$M=\sum_{a\ne0}2^{m-\mathrm{wt}(c(a))}$ (the repeated raw-list
length). Then
$$M\le (2^d-1)(3/2)^m<2^m,$$
and $c(a)\ne0$ for every $a\ne0$; i.e. $c$ is injective.

*Proof.* Define the potential after $t$ columns by
$\Phi_t=\sum_{a\ne0}2^{m-w_t(a)}(3/4)^{m-t}$, the expected value of
$M$ over uniformly random completions of the remaining columns:
for fixed $a\ne0$, each remaining coordinate contributes an
independent uniform bit to $\mathrm{wt}(c(a))$, and
$\mathbb E\,2^{-\text{bit}}=(1+\tfrac12)/2=3/4$.
If column $v$ is chosen next, the new potential is
$\Phi_{t+1}(v)=(3/4)^{m-t-1}\mathrm{Score}_t(v)$, a common positive
multiple of the score, so the greedy choice minimises
$\Phi_{t+1}$. Averaging over uniform $v$: for each $a\ne0$ the
linear functional $v\mapsto a\cdot v$ is balanced (exactly half of
the $2^d$ candidates give $0$), so
$\mathbb E_v2^{-[a\cdot v]}=3/4$ and
$\mathbb E_v\Phi_{t+1}(v)=\Phi_t$. Hence the minimum is at most
$\Phi_t$, and $\Phi_{t+1}\le\Phi_t$ for the chosen column.
Induction gives $M=\Phi_m\le\Phi_0=(2^d-1)(3/2)^m$ (at $t=0$,
$w_0\equiv0$). The strict inequality $(2^d-1)(3/2)^m<2^m$ is
Section 7, (B3). If $c(a)=0$ for some $a\ne0$ its term in $M$ alone
is $2^m$, contradicting $M<2^m$. ∎

The construction is deterministic and depends only on the public
$(m,d)$; every party recomputes it from $n$ when needed. Its cost
is charged in Section 8.

## 4. The five algorithms

**Preprocess** (deterministic; the two servers may run in parallel).

* Server 0 stores $DB_{\mathrm{pad}}$ ($N$ bits, increasing index
  order).
* Server 1 computes $W$ by the Walsh butterfly over $\mathbb F_3$:
  start with array $A[x]=DB_{\mathrm{pad}}[x]\in\mathbb F_3$; for
  $j=0,\dots,m-1$, for every $x$ with $x_j=0$ simultaneously replace
  the pair $(A[x],A[x\oplus e_j])$ by
  $(A[x]+A[x\oplus e_j],\,A[x]-A[x\oplus e_j])\bmod3$
  (pairs are disjoint, so in-place updates within a stage are
  unambiguous). Store the $2$-bit canonical residue of $A[u]$ for
  each $u$, in increasing $u$ order.

Correctness of the butterfly: stage $j$ applies the $2\times2$
Hadamard matrix $H=\bigl(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\bigr)$
in coordinate $j$ and the identity elsewhere; the composition over
all coordinates is the Kronecker product
$H^{\otimes m}$ (over $\mathbb F_3$), whose $(u,x)$ entry is
$\prod_j H_{u_j,x_j}=\prod_j(-1)^{u_jx_j}=(-1)^{u\cdot x}$.
Hence the final array is exactly $W(u)$ above. No other persistent
state is kept by either server; all butterfly working array space
becomes the stored table of server 1.

**Query.** On $(n,i)$: compute $m$ and the bit vector
$\mathbf i\in\mathbb F_2^m$ of $i$. Draw $r\leftarrow\mathbb F_2^m$
uniformly (exactly $m$ independent uniform bits). Send $q_0=r$ to
server 0 and $q_1=y:=r\oplus\mathbf i$ to server 1. Retain
$(r,\mathbf i)$ as client state for this request only; nothing is
retained between requests and the query generation does not use
$DB$ or any $c$.

**Answer$_0$ (raw server).** Recompute $(m,d,c)$ and the weights
$\mathrm{wt}(c(a))$ transiently from $n$. For each $a\ne0$ in
increasing integer order, let $F_a=\{j:c(a)_j=0\}$ listed in
increasing $j$. For $s=0,\dots,2^{|F_a|}-1$, construct
$z\in\mathbb F_2^m$ by $z_j=\text{bit}_t(s)$ if $j$ is the $t$-th
element of $F_a$, else $z_j=0$; probe the one bit
$DB_{\mathrm{pad}}[r\oplus z]$ and append it to the reply.
Repetitions across blocks $a$ are kept and charged. The reply
length is exactly $M$ above. No other persistent reads occur.

**Answer$_1$ (Walsh server).** Recompute $(m,d,c)$ transiently.
Let $\Psi_y$ be the $d\times m$ matrix over $\mathbb F_2$ with
$\Psi_y[k,j]=y_j\cdot(v_j)_k$ (column $j$ of the code generator
scaled by $y_j$), and let
$\varphi_y:\mathbb F_2^d\to\mathbb F_2^m$,
$\varphi_y(a)=y\odot c(a)$. The matrix of $\varphi_y$ is the
transpose of $\Psi_y$, so they have the same rank. Moreover
$u\cdot\varphi_y(a)=a\cdot\Psi_y(u)$ for all $a,u$ (both sides are
$\sum_j u_jy_j(a\cdot v_j)$), so $\ker\Psi_y$ is exactly the
annihilator $S_y$ defined below.
Compute $\mathrm{rank}\,\Psi_y$ by Gaussian elimination.
If the rank is $<d$, send the empty reply.
Otherwise, compute by Gaussian elimination a basis of
$\ker\Psi_y=\{u:u\cdot\varphi_y(a)=0\ \forall a\}=:S_y$,
enumerate all $2^{m-d}$ combinations of the basis vectors, sort
the resulting vectors by increasing integer value, and for each
$u$ in that order probe the $2$ bits $W(u)$ and append them.
No other persistent reads occur.

**Reconstruct.** The client recomputes $(m,d,c)$, all weights, the
block prefix offsets $P_a=\sum_{0<a'<a}2^{m-\mathrm{wt}(c(a'))}$
in the raw reply, and $\mathrm{rank}\,\Psi_y$, where
$y=r\oplus\mathbf i$ from its state. For $z\in B_a$ write $s_a(z)$
for the integer whose $t$-th bit is $z_j$ at the $t$-th free
coordinate of $F_a$ (the position of $z$ inside block $a$ in
Answer$_0$'s order).

* *Deficient case* ($\mathrm{rank}\,\Psi_y<d$): let $a$ be the
  smallest nonzero $a$ with $y\odot c(a)=0$ (one exists by
  Section 5). Output the raw-reply bit at position
  $P_a+s_a(y)$.
* *Full-rank case* (rank $=d$): regenerate the sorted list $S_y$
  exactly as server 1 does, and parse the Walsh reply as
  $K=2^{m-d}$ residues in $\mathbb F_3$. Compute in $\mathbb F_3$
  $$T=\sum_{u\in S_y}(-1)^{u\cdot\mathbf i}W(u).$$
  For each $a\ne0$ compute $x_a\in\mathbb F_2^m$ by
  $(x_a)_j=y_j$ if $c(a)_j=0$ and $0$ if $c(a)_j=1$
  (i.e. $x_a=y\odot(1\oplus c(a))$ coordinatewise), and read the
  raw-reply bit at position $P_a+s_a(x_a)$; let $C$ be the sum of
  these $2^d-1$ bits in $\mathbb F_3$. Output
  $K^{-1}T-C\bmod3$, where $K^{-1}$ is the inverse of
  $K=2^{m-d}$ modulo $3$ (it exists since $K$ is odd).

No further messages or table accesses occur.

## 5. Correctness

Fix $n$, $DB$, $i$, and every coin outcome $r$. Write
$L_y=\mathrm{im}\,\varphi_y\subseteq\mathbb F_2^m$.

**Lemma 5.1 (rank dichotomy).** $\varphi_y$ is $\mathbb F_2$-linear.
The following are equivalent: (i) $\mathrm{rank}\,\Psi_y<d$;
(ii) $\varphi_y$ is not injective; (iii) $y\in B_a$ for some $a\ne0$.
If the rank is $d$, then $\dim L_y=d$ and
$S_y=L_y^\perp$ has size $K=2^{m-d}$.

*Proof.* $\varphi_y$ is the composition of the linear map $c$ with
coordinatewise multiplication by the fixed vector $y$, both linear.
(i)$\Leftrightarrow$(ii) is rank–nullity plus transpose rank
equality. (ii)$\Leftrightarrow$(iii): a nonzero kernel element $a$
satisfies $y\odot c(a)=0$, i.e. $y\in B_a$, and conversely.
If the rank is $d$, $\dim L_y=d$; $S_y$ is by definition the
annihilator of $L_y$ under the standard dot product, which is
nondegenerate on $\mathbb F_2^m$, so $|S_y|=2^{m-d}$. ∎

**Lemma 5.2 (flat identity).** In the full-rank case, with $T$ as
in Reconstruct,
$$T=K\sum_{x\in\mathbf i\oplus L_y}DB_{\mathrm{pad}}[x]\quad\text{in }
\mathbb F_3,$$
and therefore $K^{-1}T=\sum_{a}DB_{\mathrm{pad}}[\mathbf i\oplus
\varphi_y(a)]$ in $\mathbb F_3$.

*Proof.* Expand $W(u)$ and interchange finite sums in
$\mathbb F_3$:
$T=\sum_x DB_{\mathrm{pad}}[x]\sum_{u\in S_y}(-1)^{u\cdot(\mathbf i
\oplus x)}$ (using $u\cdot\mathbf i+u\cdot x=u\cdot(\mathbf i\oplus
x)\bmod2$). For a subspace $S$ and any $w$, the inner character sum
over integers is $|S|$ if $w\in S^\perp$ and $0$ otherwise: if
$w\in S^\perp$ every term is $1$; else some $u_0\in S$ has
$u_0\cdot w=1$ and pairing $u\leftrightarrow u\oplus u_0$ negates
every term. Apply with $S=S_y=L_y^\perp$, so $S_y^\perp=L_y$
(nondegeneracy). The inner sum is thus $K$ if
$\mathbf i\oplus x\in L_y$ and $0$ otherwise, giving the first
identity in $\mathbb F_3$. Injectivity of $\varphi_y$ reindexes
$L_y$ by $a\in\mathbb F_2^d$; $K$ is coprime to $3$, hence
invertible. ∎

**Lemma 5.3 (puncture coverage).** For every $a\ne0$,
$x_a\in B_a$ and
$r\oplus x_a=\mathbf i\oplus\varphi_y(a)$.

*Proof.* If $c(a)_j=1$ then $(x_a)_j=0$, so
$(x_a\odot c(a))_j=0$; if $c(a)_j=0$ the product is $0$ as well.
Hence $x_a\in B_a$. Coordinatewise, using $y=r\oplus\mathbf i$:
if $c(a)_j=0$, $(r\oplus x_a)_j=r_j\oplus y_j=\mathbf i_j=
(\mathbf i\oplus\varphi_y(a))_j$; if $c(a)_j=1$,
$(r\oplus x_a)_j=r_j$ and
$(\mathbf i\oplus\varphi_y(a))_j=\mathbf i_j\oplus y_j
=\mathbf i_j\oplus r_j\oplus\mathbf i_j=r_j$. ∎

Now finish. In the deficient case, Answer$_0$ probed
$DB_{\mathrm{pad}}[r\oplus y]$ in block $a$ at position $s_a(y)$,
and $r\oplus y=\mathbf i$, so the output is
$DB_{\mathrm{pad}}[\mathbf i]=DB[i]$.
In the full-rank case, Lemmas 5.2–5.3 give
$K^{-1}T=DB_{\mathrm{pad}}[\mathbf i]+\sum_{a\ne0}
DB_{\mathrm{pad}}[r\oplus x_a]$ in $\mathbb F_3$, and the subtracted
sum $C$ is exactly the sum of the puncture bits read by the
client. Hence $K^{-1}T-C=DB_{\mathrm{pad}}[\mathbf i]=DB[i]$ as an
element of $\mathbb F_3$; since $DB[i]\in\{0,1\}$ this determines
the output bit. Correctness is perfect: it holds for every $DB$,
$i$, $r$, and every $n\ge2$ (including $d=0$, where the puncture
sum is empty and $S_y=\mathbb F_2^m$).

## 6. Perfect one-server privacy

Fix $n$ and $DB$. Both setup states are deterministic functions of
$DB$ only (padding and the Walsh butterfly), independent of all
future indices and coins. Server 0 receives $q_0=r$, uniform on
$\mathbb F_2^m$ independently of $i$. Server 1 receives
$q_1=y=r\oplus\mathbf i$; for each fixed $i$, $r\mapsto
r\oplus\mathbf i$ is a bijection, so $y$ is also uniform on
$\mathbb F_2^m$, with the same distribution for every $i$.

Each server's complete view — its stored state, received query,
all addresses probed, values read, intermediate deterministic
computation (including recomputation of the public code) and its
timing, reply length (including the empty/nonempty distinction
on server 1, which is a function of $y$ alone), and outgoing
reply — is a deterministic function of (its state, its query),
timing being determined by that same computation. Therefore each
view has law $\mathcal F_0(DB_{\mathrm{pad}},U)$ resp.
$\mathcal F_1(W,U)$ for $U$ uniform on $\mathbb F_2^m$, identical
for all indices $i,i'$. This is the required exact equality of
view distributions. The two queries jointly reveal
$\mathbf i=r\oplus y$, which is why the non-collusion assumption
is essential; no computational assumption, hint, correlated setup
randomness, server-to-server communication, or inter-request
client state is used.

## 7. Parameter inequalities and the rational certificate

Let $\theta=\tfrac12\log_2 3$ and $\xi=1-\theta$.

**Certificate.** We show $3^{559}<2^{886}$ by a decimal chain in
which every rounding is downward. Since
$3^{559}=243^{109}\cdot3^{14}$ and $2^{886}=256^{109}\cdot2^{14}$,
this inequality is equivalent to
$(256/243)^{109}>(3/2)^{14}=4782969/16384$.
We use two elementary lower bounds. First,
$(256/243)^3>1.1692$: cross-multiplying (both sides positive),
this is $256^3\cdot10000>11692\cdot243^3$, i.e.
$167772160000>167767420644$ (using $256^3=16777216$,
$243^3=14348907$). Second, $256/243>1.0534$, since
$2560000>10534\cdot243=2559762$.
Now $(256/243)^{109}=((256/243)^3)^{36}\cdot(256/243)$, so with
$s=1.1692$ it suffices to bound $s^{36}\cdot1.0534$ from below.
Squaring $s$ repeatedly, rounding every lower bound down to four
decimals (all quantities are positive, so each squaring preserves
the inequality):
$s^2=1.36702864\ge1.3670$ (since $11692^2=136702864$);
$s^4\ge1.3670^2=1.868689\ge1.8686$ (since $13670^2=186868900$);
$s^8\ge1.8686^2=3.49166596\ge3.4916$ (since $18686^2=349166596$);
$s^{16}\ge3.4916^2=12.19127056\ge12.1912$
(since $34916^2=1219127056$);
$s^{32}\ge12.1912^2=148.62535744\ge148.6253$
(since $121912^2=14862535744$).
Hence $s^{36}=s^{32}s^4\ge148.6253\cdot1.8686
=277.72123558\ge277.7212$ (since
$1486253\cdot18686=27772123558$), and
$s^{36}\cdot1.0534\ge277.7212\cdot1.0534
=292.55151208\ge292.5515$ (since
$2777212\cdot10534=29255151208$).
Finally $(3/2)^{14}=4782969/16384<291.93$, since
$4782969\cdot100=478296900<478298112=29193\cdot16384$;
and $292.5515>291.93$. Therefore
$(256/243)^{109}>(3/2)^{14}$, so $3^{559}<2^{886}$, i.e.
$559\log_2 3<886$, $\log_2 3<886/559$ and
$$\theta<\frac{443}{559}=:\alpha.$$
Also $3^2=9>8=2^3$ gives $\log_2 3>3/2$, so
$\theta>3/4$ and $\xi<1/4$, $2\xi<1/2<\alpha$.

**Size of $m,N$.** $m=\lceil\log_2 n\rceil$ gives
$\log_2 n\le m\le\log_2 n+1$ and $m-1<\log_2 n$; hence
$n\le N=2^m<2n$, $m\le2\log_2 n$ for $n\ge2$ (where
$\log_2 n\ge1$), and $N\ge1$.

**Choice of $d$.** For integer $e$,
$4^e3^m\le4^m\iff2e+m\log_2 3\le2m\iff e\le\xi m$
(apply $\log_2$, which is strictly increasing). So $d$ is the
largest integer $\le\xi m$, and $d+1>\xi m$ by maximality.
Consequently:

* (B1) $d+m\log_2(3/2)\le\xi m+m(\log_2 3-1)=\theta m$,
  i.e. $2^d(3/2)^m\le2^{\theta m}=N^\theta$.
* (B2) $m-d=(m-(d+1))+1<m-\xi m+1=\theta m+1$, i.e.
  $K=2^{m-d}<2N^\theta$.
* (B3) $2^d3^m\le4^m=2^{2m}$ gives $2^d(3/2)^m\le2^m$, hence
  $(2^d-1)(3/2)^m<2^m$ (with value $0$ if $d=0$).

Combined with Lemma 3.1:
$$M\le(2^d-1)(3/2)^m\le N^\theta,\qquad K<2N^\theta,\qquad
4^d=2^{2d}\le2^{2\xi m}=N^{2\xi}\le N^\alpha,$$
where the last steps use $N\ge1$, $\theta<\alpha$ and
$2\xi<1/2<\alpha$. Also $N^\alpha<(2n)^\alpha=2^\alpha n^\alpha
\le2n^\alpha$ since $\alpha<1$.

**Logarithm lemma.** For fixed $\alpha>0$ and fixed integer
$s\ge0$, $(\log_2 n)^s=O(n^\alpha)$. Indeed, with
$x=\log_2 n>0$, $n^\alpha=e^{(\alpha\ln2)x}\ge
((\alpha\ln2)x)^{s+1}/(s+1)!$ (the exponential series has
nonnegative terms, so it dominates any single term), hence
$x^s/n^\alpha$ is bounded for $x\ge1$.

## 8. Uniformity and worst-case bit-operation accounting

All algorithms are uniform: a fixed public program computes $m,d$,
the greedy code, Gaussian eliminations, answers, and reconstruction
from public $(n,i)$ and the query/state bits. No table is assumed
precomputed for free; codewords and the Walsh table are rebuilt or
preprocessed with charged work. We use the challenge bit model:
Boolean operations on single bits cost $1$; operations on
$\ell$-bit integers are charged at $\ell$-bit cost; binary
addresses and counters are explicit, so addressing an array costs
$O(\text{address length})$ bit operations per access. Persistent
data-memory bit probes ($T$) count only reads/writes of the two
stored tables ($DB_{\mathrm{pad}}$ and $W$); all other memory is
transient and charged to $P$, $U$, or $L$. Bounds below are
deliberately crude (generous per-operation charges) and are worst
case over $DB$, $i$, and $r$; no amortisation is used. Write
$m\le2\log_2 n$ throughout ($n\ge2$).

**(a) Public parameters and code.** Computing $m$ and testing
$e=0,\dots,m$ for $4^e3^m\le4^m$ with $O(m)$-bit integers costs
$O(m^4)$ bit operations by schoolbook multiplication/binary
exponentiation (a generous bound). The greedy code of Section 3
runs $m$ stages; per stage it tries $2^d$ candidates and sums over
$<2^d$ values of $a$. It maintains the array $w_t(a)$ ($2^d$
entries of $O(\log m)$ bits, initialised to $0$ in $O(m2^d)$ and
updated after each chosen column by adding $[a\cdot v_t]$ to every
entry, $O(m^22^d)$ per column and $O(m^32^d)$ over all stages with
addressing; candidate-minimum comparisons cost $O(m)$ per
candidate). Per (stage, candidate, $a$) triple it
computes one dot product ($O(m)$ coordinates, each with $O(m)$
addressing), one array lookup of $w_t(a)$, one power of two
($O(m)$ bits) and one $O(m)$-bit addition: crudely $O(m^2)$ bit
operations per triple. Total $O(m^34^d)$, the maintenance terms
being absorbed. Computing all codewords and weights costs at most
$O(2^dm^3)$ with the same addressing convention, likewise absorbed.
No persistent storage for the code: each party recomputes it
transiently and discards it within the invocation.

**(b) Preprocessing $P$.** Server 0 pads and copies $N$ bits with
an $O(m)$-bit counter per bit: $O(Nm)$. Server 1 runs $m$ stages
of $N/2$ disjoint butterflies, traversing each stage's pairs
sequentially with an explicit $m$-bit counter (the partner index
is $x\oplus2^j$, formed by flipping one $m$-bit address). Per
butterfly: address two cells ($O(m)$ address bits), read $2+2$
bits, add/subtract modulo $3$ on $2$-bit values ($O(1)$ bit
operations via a fixed $3\times3$ table), write back, and advance
counters ($O(m)$ bits): $O(m)$ bit operations per butterfly,
$O(m^2N)$ total, including the initial copy of
$DB_{\mathrm{pad}}$ into the working array (which becomes the
stored table). Hence
$P=O(m^2N)=O(n(\log_2 n)^2)$ using $N<2n$ and $m\le2\log_2 n$.

**(c) Server 0 online.** Per emitted raw bit: scan/construct $z$
over $m$ coordinates with $O(m)$ addressing each ($O(m^2)$),
compute $r\oplus z$ and its table address ($O(m)$-bit addition),
probe $1$ bit, append to the reply with an $O(m)$-bit pointer
increment: $O(m^2)$ per bit. There are $M\le N^\theta$ bits.
Total $O(m^2N^\theta)$ plus the one-time code recomputation (a).

**(d) Server 1 online.** Computing $\Psi_y$ costs $O(m^3)$ with
addressing. Gaussian elimination for rank and (if full) a kernel
basis costs $O(m^3)$ elementary operations on addressed matrix
entries; charging $O(m)$ addressing per elementary operation
gives a crude $O(m^4)$ one-time cost. Enumerating kernel
combinations naively (xor of up to $m$ basis vectors of $m$ bits,
with addressing, including writing each enumerated vector) costs
$O(m^3)$ per vector; sorting $K$ vectors by merge sort costs
$O(K\log K)$ comparisons and the same order of copying/moving,
$\log K\le m$, each comparison $O(m^2)$ with addressing, i.e.
$O(m^3)$ amortised per vector; reading each $2$-bit residue and
appending it is $O(m)$.
Total $O(m^4+m^3K)$ plus code recomputation, with $K<2N^\theta$.

**(e) Client $L$.** Query generation: convert $i$ to bits and XOR
with $r$: $O(m^2)$ including $m$ random-bit generations charged
$O(1)$ each (the $O(m^4)$ allowance in (a) dominates).
Reconstruction recomputes the code (a), the rank and (in the
full case) the sorted kernel list with the same $O(m^4+m^3K)$
bound as (d) — the client needs the list only in the full case,
and only the rank in the deficient case. Block prefix offsets
cost $O(2^dm^2)$; searching for a deficient witness $a$ costs
$O(2^dm^2)$; computing each puncture offset $x_a$ and its free-
coordinate rank $s_a(x_a)$ costs $O(m^2)$ per $a\ne0$ ($O(2^dm^2)$
in total); computing $K^{-1}\bmod3$ costs at most $O(m)$ with
addressing (it depends only on the parity of $m-d$, and
$K\bmod3\in\{1,2\}$), absorbed by the additive $O(m^4)$ term;
locating each selected raw bit
(at most $2^d$ bits) and reading it from the received reply costs
$O(m)$ addressing per bit; parsing the $K$ received residues and
the $K$ dot products $u\cdot\mathbf i$ and modular additions cost
$O(m^2)$ per residue with addressing, absorbed by the $O(m^3)$
per-vector kernel generation. Copying or scanning received reply
bits at $O(m)$ addressing per bit would cost $O(mC)$ with
$C=O(n^{443/559})$ (Section 9), likewise absorbed; the specified
algorithm in fact reads only the selected positions, whose
addresses it computes from the public weights. Total:
$O(m^34^d+m^3K+m^4)$.

**Totals for $U$ and $L$.** Using $4^d\le N^\alpha$,
$N^\theta\le N^\alpha$, $K<2N^\alpha$, $N^\alpha\le2n^\alpha$,
$m\le2\log_2 n$, and $n^\alpha\ge1$ to absorb the additive $O(m^4)$
terms:
$$U,\;L=O\bigl((\log_2 n)^3n^\alpha+(\log_2 n)^4\bigr)
=O\bigl(n^{443/559}(\log_2 n)^4\bigr).$$

## 9. Joint bounds, admission, and score

Exact counts for the one scheme above (worst case over $i,r,DB$):

* $T=M+2K'$ where $K'=K$ in the full case and $0$ otherwise, all
  bits read from the two persistent tables ($1$ bit per raw output,
  $2$ bits per Walsh residue; no other persistent reads or writes
  occur online). Hence $T\le N^\theta+4N^\theta=5N^\theta
  =O(n^{443/559})$.
* $S=\max(N,2N)=2N<4n$ bits on one server ($3N$ bits in total), so
  $S=O(n)$. The code and parameters are public functions of $n$
  recomputed transiently, not persistent state.
* $C=2m+M+2K'\le2m+5N^\theta=O(n^{443/559})$, using
  $m=O(n^{443/559})$ by the logarithm lemma ($n$ is protocol input
  known to all parties; even charging its $m$-bit binary encoding
  per query would add only $O(m)$ bits). No headers are needed:
  the raw length $M$ is public from $n$, and the Walsh length is
  $0$ or $2K$ according as $\mathrm{rank}\,\Psi_y<d$ or $=d$, which
  the client recomputes from its own $y$.
* $P=O(n(\log_2 n)^2)$ by Section 8(b).
* $U,L=O(n^{443/559}(\log_2 n)^4)$ by Section 8(c)–(e).

Admission budgets: $S$ has pair $(1,0)\le(1,2)$;
$C,U,L$ have polynomial exponent $443/559\le9/10$
($4430\le5031$); $P$ has exponent $1\le3$. All six bounds hold
jointly for the same parameters on every randomness branch.

For an envelope $n^a(\log_2 n)^b$ with $a>0$ the growth index in
the rules is $a$, since
$\log_2\log_2 n/\log_2 n\to0$. Claim 4 ($U$) therefore gives the
numeric score
$$\frac{443}{559}\approx0.7924866,$$
strictly below the reference $41/50=0.82$. No constant-probe
milestone is claimed (`constant_probe_bound` is `null`): $T$ grows
like $N^\theta$ up to the stated envelope. ∎
