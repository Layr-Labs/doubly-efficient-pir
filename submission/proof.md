# Two-server PIR from punctured affine flats

This submission proves a two-server, single-round, stateless-client, information-theoretic PIR-with-preprocessing scheme with **linear server storage**, **near-linear preprocessing** $O(n(\log_2 n)^2)$, and total online server work

$$U(n)=O\!\left(n^{\alpha}(\log_2 n)^{-10000}\right),\qquad \alpha=\frac{792481250360578091}{1000000000000000000}\approx 0.792481250360578.$$

The construction is the asymmetric **punctured-affine-flats** PIR scheme. Server 0 stores the padded database and returns raw database bits at a fixed, code-defined list of addresses. Server 1 stores a ternary Walsh--Hadamard transform and returns its coefficients on the annihilator of a query-dependent linear subspace. Character orthogonality turns those coefficients into the sum of the database over an affine flat through the target, while a binary linear code selected by conditional expectations makes the raw list cover every other point of that flat. Subtracting the covered points leaves exactly the requested bit.

The scheme has perfect correctness and perfect one-server view privacy for every $n\ge 2$, every database, every index and every query-randomness branch, without computational assumptions, private hints, correlated setup or persistent auxiliary state. The exponent $\alpha$ is smaller than the reference exponent $41/50=0.82$ and than the finite-difference construction's exact binary-entropy exponent $H(1/4)=2-\frac34\log_2 3\approx0.811278$. The rational exponent is certified explicitly in Section 6; the full resource accounting is in Section 7.

## 1. Notation and public parameters

Let $n\ge2$ be the database length in bits. Set

$$m=\left\lceil\log_2 n\right\rceil,\qquad N=2^m,\qquad \theta=\frac12\log_2 3,\qquad \xi=1-\theta=\frac12\left(2-\log_2 3\right).$$

Identify database addresses and server tables with $m$-bit vectors in $\mathbb F_2^m$: address $t\in\{0,\ldots,N-1\}$ is the binary expansion of $t$, padded with leading zeros to $m$ bits. Given $DB\in\{0,1\}^n$, define its zero-padded length-$N$ version $DB_0\in\{0,1\}^{\mathbb F_2^m}$ by $DB_0(x)=DB[t]$ when $x$ is the binary vector of $t<n$, and $DB_0(x)=0$ for $t\ge n$. The public index $i\in[n]$ is represented by the same vector of $i-1<n$. For $x,y\in\mathbb F_2^m$, write $x\oplus y$ for coordinatewise addition in $\mathbb F_2$, $x\odot y$ for coordinatewise multiplication, $u\cdot x=\sum_{j=0}^{m-1}u_jx_j\pmod2$, and $wt(x)$ for Hamming weight.

Set

$$d=\max\left\{j\in\{0,\ldots,m\}:\ 2^{2j}3^m\le 2^{2m}\right\}.$$

The inequality in this definition is equivalent, on taking logarithms, to $j\le m-(m/2)\log_2 3=\xi m$. Hence

$$d=\lfloor\xi m\rfloor,\qquad \theta m\le m-d\le \theta m+1. \tag{1}$$

In particular, $2^{m-d}=\Theta(2^{\theta m})=\Theta(N^\theta)=\Theta(n^\theta)$ because $N<2n$. The inequality $3^2>2^3$ gives $\log_2 3>3/2$, so $\xi<1/4$, $\theta>3/4$, and

$$2\xi<\frac12<\theta. \tag{2}$$

The integer condition defining $d$ is used in the algorithms and proofs; no floating-point computation is required.

All polynomial, Walsh and field arithmetic needed by the protocol is in $\mathbb F_2$ for addresses and in the three-element field $\mathbb F_3=\{0,1,2\}$ for Fourier values. Each residue in $\mathbb F_3$ is persistently encoded by two bits. The symbol $(-1)^{u\cdot x}$ means the residue $1$ for parity $0$ and $-1\equiv2\pmod3$ for parity $1$.

The rational number used in the declared asymptotic envelopes is

$$\alpha=\frac{p}{q},\qquad p=792481250360578091,\quad q=10^{18}. \tag{3}$$

Section 6 proves that it is in lowest terms and that $\alpha>\theta$; both components have at most 64 decimal digits, and the strict inequality is

$$\theta=\frac12\log_2 3<\alpha. \tag{4}$$

## 2. The public code and its raw list

### 2.1 Deterministic code construction

If $d=0$, let $G$ be the empty $m\times0$ matrix and define $c(0)=0$; all statements below hold with empty sums. Assume $d\ge1$. Let $g_0,\ldots,g_{m-1}\in\mathbb F_2^d$ be the rows of a generator matrix selected in order as follows. For a prefix of $j$ rows ($0\le j\le m$), let

$$c_j(v)=(g_0\cdot v,\ldots,g_{j-1}\cdot v)\in\mathbb F_2^j,\qquad w_j(v)=wt(c_j(v))$$

for $v\in\mathbb F_2^d\setminus\{0\}$, and let

$$P_j=\sum_{v\in\mathbb F_2^d\setminus\{0\}}2^{-w_j(v)}\left(\frac34\right)^{m-j}. \tag{5}$$

Initially $P_0=(2^d-1)(3/4)^m$. For $j=1,\ldots,m$, choose $g_{j-1}\in\mathbb F_2^d$ minimizing $P_j$ among the $2^d$ possible candidates; break ties in favor of the candidate with the smallest binary integer, interpreting coordinate $0$ as the least significant bit. This is a deterministic, uniform procedure. Since for every fixed $v\ne0$ and uniformly random $g\in\mathbb F_2^d$, the bit $g\cdot v$ is uniform,

$$\mathbb E_g\left[2^{-w_j(v)}\right]
 =\frac12\,2^{-w_{j-1}(v)}+\frac12\,2^{-w_{j-1}(v)-1}
 =\frac34\,2^{-w_{j-1}(v)}. \tag{6}$$

Consequently the average of $P_j$ over $g$ equals $P_{j-1}$; the minimizing choice therefore satisfies $P_j\le P_{j-1}$, and induction gives

$$P_m\le P_0=(2^d-1)\left(\frac34\right)^m<2^d\left(\frac34\right)^m\le2^{-d}\le1, \tag{7}$$

where the penultimate inequality follows from $2^{2d}3^m\le2^{2m}$. At $j=m$ define the final codeword $c(v)=c_m(v)$ and

$$\Phi=\sum_{v\in\mathbb F_2^d\setminus\{0\}}2^{-wt(c(v))}=P_m<1. \tag{8}$$

Every term of $\Phi$ is positive. If a nonzero $v$ had $c(v)=0$, the corresponding term would be $1$, contradicting $\Phi<1$. Thus $c:\mathbb F_2^d\to\mathbb F_2^m$ is injective and the code has dimension $d$.

For $j$ rows selected, minimizing $P_j$ is equivalent to minimizing the integer

$$S_j=\sum_{v\ne0}2^{\,j-w_j(v)},$$

because $P_j=3^{m-j}2^{-(2m-j)}S_j$. Thus the selection can be performed exactly with $O(m)$-bit integer scores. At the end,

$$A:=S_m=\sum_{v\ne0}2^{m-wt(c(v))}=2^m\Phi. \tag{9}$$

Using (7) and the defining inequality of $d$,

$$A\le 2^m(2^d-1)\left(\frac34\right)^m
  <2^m\cdot 2^d\cdot \frac{3^m}{2^{2m}}
  =2^{d-m}3^m
  \le 2^{m-d}. \tag{10}$$

In particular $A<2^m$ and $A$ is the length of the raw list below. Recomputing $G$ from $n$ is a deterministic computation with no database access; Section 7 bounds its bit cost by $O(2^{2d}m^4)$.

### 2.2 Raw-list order and ranks

For each $v\in\mathbb F_2^d\setminus\{0\}$, in increasing order of its integer representation in $1,\ldots,2^d-1$, let

$$B_v=\{x\in\mathbb F_2^m:\ supp(x)\cap supp(c(v))=\varnothing\}.$$

If $c(v)$ has weight $w$, then $|B_v|=2^{m-w}$. Let $Z_v=(z_0<\cdots<z_{k-1})$ be the coordinates where $c(v)$ is zero, $k=m-w$. For $r\in\{0,\ldots,2^k-1\}$, define $x_{v,r}$ to be the vector whose coordinates outside $Z_v$ are zero and whose coordinate $z_\ell$ is the $\ell$-th least significant bit of $r$, with bits numbered from $\ell=0$. Thus $x_{v,r}$ runs through $B_v$ once as $r$ ranges over its range. Define the block offsets

$$offset_v=\sum_{\substack{u\ne0\\u<v}}2^{m-wt(c(u))},$$

with an empty sum equal to zero for the smallest $v$, and concatenate the blocks in increasing $v$ order. The resulting public raw list $\mathcal R=(x_1,\ldots,x_A)$ has length $A$ from (9). For $x\in B_v$, its zero-based position in block $v$ is

$$rank_v(x)=\sum_{\ell=0}^{k-1}x_{z_\ell}2^\ell,$$

and its zero-based position in $\mathcal R$ is $offset_v+rank_v(x)$. The order of $\mathcal R$ depends only on $n$ and the public construction of $G$, not on the database or query.

## 3. The protocol

The two servers store different, database-dependent, query-independent states. Both servers and the client deterministically recompute $m,d,G,c$ and the raw-list ordering from the public integer $n$ whenever needed; these public objects are charged in online/client work and are not counted as persistent storage. No setup randomness is used.

### 3.1 Preprocess

Server 0 reads $DB\in\{0,1\}^n$, pads it with zeros to length $N$, and stores the $N$-bit table

$$D'_0=DB_0.$$

Server 1 reads $DB$, pads it to $DB_0$, and computes for every $u\in\mathbb F_2^m$

$$W(u)=\sum_{x\in\mathbb F_2^m}(-1)^{u\cdot x}DB_0(x)\pmod3. \tag{11}$$

This is computed by an in-place FFT butterfly: initialize a table of $N$ residues to $DB_0(x)\bmod3$; for each coordinate $j=0,\ldots,m-1$, pair addresses differing only in bit $j$ and replace $(a,b)$ by $(a+b,a-b)\pmod3$. After $m$ passes the table is exactly $W$. Server 1 stores each residue as one of the two-bit canonical encodings of $0,1,2$; its persistent state $D'_1$ has $2N$ bits. It discards $DB$ and all intermediate state. Server 0's state has $N$ bits. No persistent state depends on later queries or on query randomness.

### 3.2 Query

On $(n,i)$ and fresh randomness, the client:

1. Computes $m,N,d,G$, all codewords $c(v)$, and the raw-list ordering from the public construction.
2. Samples $\rho\in\{0,1\}^m$ uniformly at random using $m$ independent unbiased bits.
3. Sets $y=i_{\mathrm{pad}}\oplus\rho$, where $i_{\mathrm{pad}}$ is the $m$-bit address of $i$.
4. Sends $q_0=\rho$ to server 0 and $q_1=y$ to server 1, and retains $st=(\rho,y,i,n)$ only for this request. It discards the state after reconstruction and keeps nothing between requests.

Each query message is exactly $m$ bits.

### 3.3 Server 0 answer

Given $n,D'_0=DB_0$ and $q_0=\rho$, server 0 rebuilds $G$ and the raw list $\mathcal R=(x_1,\ldots,x_A)$ in the public order. It appends, for $t=1,\ldots,A$, the bit obtained by probing the one-bit location $\rho\oplus x_t$ in $D'_0$. It sends the resulting $A$-bit string $a_0$ and makes no other persistent reads, uses no randomness, and performs no other persistent writes. In particular, repeated occurrences in $\mathcal R$ are probed and charged repeatedly.

### 3.4 Server 1 answer

Given $n,D'_1=W$ and $q_1=y$, server 1 rebuilds $G$ and all codewords $c(v)$.

- If there exists $v\in\mathbb F_2^d\setminus\{0\}$ with $y\odot c(v)=0$ (equivalently $y\in B_v$), it sends the one-bit header $h=0$ and no residues.
- Otherwise it sets $h=1$ and performs the following deterministic linear algebra. Form the $d\times m$ binary matrix $M_y$ whose $j$-th row, for $j=0,\ldots,d-1$, is $y\odot c(e_j)$, where $e_j$ is the $j$-th standard basis vector of $\mathbb F_2^d$. Its row space is
  $$L_y=\{\,y\odot c(v):v\in\mathbb F_2^d\,\}.$$
  Compute the reduced row-echelon form $R$ of $M_y$ by Gaussian elimination, using pivot columns from left to right and ordering the nonzero RREF rows by increasing pivot coordinate. Let the pivot coordinates be $p_0<\cdots<p_{d-1}$ and the nonpivot coordinates be $f_0<\cdots<f_{m-d-1}$ (the rank is $d$ whenever $h=1$, as proved in Section 4). For each $\ell=0,\ldots,m-d-1$, define $z_\ell\in\mathbb F_2^m$ by
  $$z_{\ell,f_\ell}=1,\qquad z_{\ell,f_r}=0\ (r\ne\ell),\qquad z_{\ell,p_i}=R_{i,f_\ell}\ (0\le i<d). \tag{12}$$
  Each $z_\ell$ has its own free coordinate $f_\ell$ equal to $1$ and all other free coordinates zero, so the $z_\ell$ are linearly independent. For every RREF row $i$, its inner product with $z_\ell$ is $R_{i,f_\ell}+R_{i,f_\ell}=0$ in $\mathbb F_2$, so $\operatorname{span}\{z_\ell\}\subseteq L_y^\perp$. When $h=1$, the rank is $d$, so $\dim L_y^\perp=m-d$; the $m-d$ independent $z_\ell$ therefore form a basis of $L_y^\perp$. For $\alpha\in\{0,\ldots,2^{m-d}-1\}$, define
  $$u_\alpha=\bigoplus_{\ell:\ \text{the }\ell\text{-th bit of }\alpha\text{ (numbered from }0\text{) is }1} z_\ell. \tag{13}$$
  It reads $W(u_\alpha)$ from $D'_1$ for $\alpha=0,1,\ldots,2^{m-d}-1$ in increasing order, each read costing two bit probes, and sends the concatenation of their two-bit residues after the header $h=1$.

If $d=0$, the matrix $M_y$ is empty, $L_y=\{0\}$, $L_y^\perp=\mathbb F_2^m$, the free coordinates are all $m$ coordinates, the $z_\ell$ are the standard basis vectors, and $u_\alpha$ runs through all of $\mathbb F_2^m$. The server sends all $N$ Walsh residues. This case also occurs as a finite-size base case for small $m$.

### 3.5 Reconstruction

The client has $(n,i,st,a_0,a_1)$ with $st$ containing $\rho,y,i$. It rebuilds $G$ and all codewords.

**Empty-Walsh branch ($h=0$).** There is at least one nonzero $v$ with $y\in B_v$. Let $v^*$ be the smallest such integer $v$. The client computes $rank_{v^*}(y)$ and $offset_{v^*}$ and outputs the bit at zero-based position

$$offset_{v^*}+rank_{v^*}(y)$$

of $a_0$.

**Nonempty-Walsh branch ($h=1$).** The client recomputes $L_y$, its RREF, the nullspace basis $z_\ell$ from (12), and the ordered vectors $u_\alpha$ from (13), exactly as server 1 did. It parses $a_1$ after the header as residues $W_\alpha=W(u_\alpha)$ for $\alpha=0,\ldots,2^{m-d}-1$. It computes in $\mathbb F_3$

$$S=(2^{m-d})^{-1}\sum_{\alpha=0}^{2^{m-d}-1}(-1)^{u_\alpha\cdot i_{\mathrm{pad}}}\,W_\alpha \pmod3, \tag{14}$$

where $(2^{m-d})^{-1}$ is the multiplicative inverse of $2^{m-d}$ in $\mathbb F_3$ (since $3$ is odd, it exists; as $2\equiv-1\pmod3$, this inverse is $2^{m-d}\bmod3$). It then, for each $v=1,\ldots,2^d-1$, computes

$$x_v=y\odot(1\oplus c(v)) \tag{15}$$

and reads the bit $b_v$ at position $offset_v+rank_v(x_v)$ of $a_0$. Finally it outputs the unique element of $\{0,1\}$ congruent modulo $3$ to

$$S-\sum_{v=1}^{2^d-1}b_v \pmod3. \tag{16}$$

The correctness proof below shows that the residue is always $0$ or $1$, so this output is well-defined and equals $DB[i]$.

## 4. Perfect correctness

### Lemma 1 (character orthogonality over $\mathbb F_3$)

For every linear subspace $L\subseteq\mathbb F_2^m$ and every $z\in\mathbb F_2^m$,

$$\sum_{u\in L^\perp}(-1)^{u\cdot z}
 =\begin{cases}|L^\perp|,&z\in L,\\0,&z\notin L,\end{cases}\pmod3, \tag{17}$$

where $|L^\perp|=2^{m-\dim L}$ is interpreted in $\mathbb F_3$ and is nonzero there.

**Proof.** If $z\in L=(L^\perp)^\perp$, every character equals $1$, so the sum is $|L^\perp|$. If $z\notin L$, choose $u_0\in L^\perp$ with $u_0\cdot z=1$; such $u_0$ exists because $L=(L^\perp)^\perp$. The translation $u\mapsto u\oplus u_0$ is a bijection of $L^\perp$ and flips the sign of each summand. Hence the sum equals its negative in $\mathbb F_3$; since $2\ne0$ in $\mathbb F_3$, it is zero. Finally $2^{m-\dim L}\not\equiv0\pmod3$. $\square$

### Lemma 2 (flat identity)

For every linear subspace $L\subseteq\mathbb F_2^m$ and every $i\in\mathbb F_2^m$,

$$\sum_{u\in L^\perp}(-1)^{u\cdot i}W(u)
 =|L^\perp|\cdot\sum_{x\in i\oplus L}DB_0(x)\pmod3. \tag{18}$$

**Proof.** Expand (11) and exchange the finite sums:
$$\sum_{u\in L^\perp}(-1)^{u\cdot i}W(u)
 =\sum_{x\in\mathbb F_2^m}DB_0(x)\sum_{u\in L^\perp}(-1)^{u\cdot(i\oplus x)}.$$
By Lemma 1 the inner sum is $|L^\perp|$ when $i\oplus x\in L$, i.e. $x\in i\oplus L$, and is $0$ otherwise. $\square$

### Lemma 3 (empty-Walsh branch)

If $h=0$, then the client outputs $DB[i]$.

**Proof.** $h=0$ means that for some nonzero $v$, $y\in B_v$, so $y$ has zeros on every coordinate where $c(v)=1$. Thus the vector $y$ itself is an element of $B_v$, and its position in block $v$ is $rank_v(y)$. Server 0's reply contains at that position
$$DB_0(\rho\oplus y)=DB_0(\rho\oplus(i_{\mathrm{pad}}\oplus\rho))=DB_0(i_{\mathrm{pad}})=DB[i].$$
The client's deterministic choice of the smallest such $v^*$ finds a valid occurrence, so (3.5) returns $DB[i]$. $\square$

### Lemma 4 (nonempty-Walsh branch and puncture coverage)

If $h=1$, then the map $\phi_y(v)=y\odot c(v)$ is injective on $\mathbb F_2^d$, $L_y$ has dimension $d$, and for every nonzero $v$ the vector $x_v$ in (15) lies in $B_v$ and satisfies $i_{\mathrm{pad}}\oplus\phi_y(v)=\rho\oplus x_v$. The vectors $\phi_y(v)$ for $v\ne0$ are distinct and nonzero, and the positions $offset_v+rank_v(x_v)$ in $a_0$ contain $DB_0(\rho\oplus x_v)$.

**Proof.** $h=1$ means $y\notin B_v$ for every $v\ne0$, equivalently $y\odot c(v)\ne0$ for every nonzero $v$. The map $\phi_y$ is $\mathbb F_2$-linear. Its kernel is $\{v:y\odot c(v)=0\}=\{0\}$, so it is injective and its image $L_y$ has dimension $d$. For nonzero $v$, $x_v=y\odot(1\oplus c(v))$ is zero at every coordinate where $c(v)=1$ and hence lies in $B_v$. Moreover
$$\rho\oplus x_v=\rho\oplus y\oplus(y\odot c(v))=i_{\mathrm{pad}}\oplus\phi_y(v).$$
Since $\phi_y$ is injective and $\phi_y(0)=0$, the values $\phi_y(v)$ for $v\ne0$ are distinct and nonzero. Their corresponding positions in the raw list are given by the blocks $B_v$ and are in $a_0$; server 0 returns exactly those database bits. $\square$

### Lemma 5 (reconstruction when $h=1$)

If $h=1$, the output of (16) is $DB[i]$.

**Proof.** Use Lemma 2 with $L=L_y$. By Lemma 4, $\dim L_y=d$, so $|L_y^\perp|=2^{m-d}$ and (14) computes
$$S=\sum_{x\in i_{\mathrm{pad}}\oplus L_y}DB_0(x)\pmod3.$$
The flat $i_{\mathrm{pad}}\oplus L_y$ consists of $i_{\mathrm{pad}}$ (corresponding to $v=0$) and the $2^d-1$ distinct points $i_{\mathrm{pad}}\oplus\phi_y(v)$ for $v\ne0$. By Lemma 4 each of the latter equals $\rho\oplus x_v$ and its bit is returned by server 0 at the position $offset_v+rank_v(x_v)$; the client reads precisely these bits $b_v$ in (16). Therefore
$$S-\sum_{v\ne0}b_v
 =DB_0(i_{\mathrm{pad}})+\sum_{v\ne0}DB_0(\rho\oplus x_v)-\sum_{v\ne0}DB_0(\rho\oplus x_v)
 =DB[i]\pmod3.$$
Because $DB[i]\in\{0,1\}$ and the two residues $0,1$ are distinct in $\mathbb F_3$, the unique residue in $\{0,1\}$ is exactly $DB[i]$. $\square$

**Theorem 1 (perfect correctness).** For every $n\ge2$, every $DB\in\{0,1\}^n$, every $i\in[n]$, and every choice of the client query randomness $\rho$, the protocol outputs $DB[i]$ with probability $1$.

**Proof.** The two exhaustive cases $h=0$ and $h=1$ are covered by Lemmas 3 and 5. All server steps are deterministic. The case $d=0$ is included as empty sums and the full-space nullspace; no separate protocol is used. $\square$

## 5. Perfect one-server view privacy and uniformity

**Setup state.** Both persistent states $D'_0$ (the padded database) and $D'_1$ (the Walsh table) are deterministic functions of $(n,DB)$ only. They are independent of the queried index, the query randomness, and future queries. There is no setup randomness, no correlated setup, no secret key, and no private client hint.

**Query distributions.** For fixed $n,DB,i$, the client samples $\rho$ uniformly from $\mathbb F_2^m$. Server 0 receives $q_0=\rho$, which is uniform independent of $i$. Server 1 receives $q_1=y=i_{\mathrm{pad}}\oplus\rho$; because translation by the fixed vector $i_{\mathrm{pad}}$ is a bijection of $\mathbb F_2^m$, $q_1$ is also uniform on $\mathbb F_2^m$ for every $i$. Thus the marginal distribution of each received query is the same for all $i,i'\in[n]$.

**Server 0's full view.** Given $n,DB$ and $q_0=\rho$, server 0's persistent state, every computed address $\rho\oplus x_t$, every probed database value, all transient computation, and the outgoing reply $a_0$ are deterministic functions of $DB$ and $\rho$. They do not depend on $i$. Since $\rho$ has the same distribution for all $i$, the complete joint view $\mathsf{View}_0(DB,i)$ is identical for all $i$.

**Server 1's full view.** Given $n,DB$ and $q_1=y$, server 1's persistent state $W$, its membership decision $h$, its RREF and nullspace computation, every address $u_\alpha$ and Walsh residue it accesses, all transient computation, and its outgoing reply (including its length) are deterministic functions of $DB$ and $y$, and do not depend on $i$. Since $y$ is uniform for every $i$, $\mathsf{View}_1(DB,i)$ is identical for all $i$. Variable reply length does not leak the index because the empty/nonempty decision is a deterministic function of the uniform query $y$ alone.

**Non-collusion.** Together $q_0=\rho$ and $q_1=y$ determine $i_{\mathrm{pad}}=\rho\oplus y$. The model assumes the two servers are non-colluding, so this is permitted.

**Uniformity and statelessness.** The parameters $m,N,d$, the generator matrix $G$, the raw list, the RREF/nullspace algorithms and the reconstruction rule are fixed deterministic public procedures depending only on $n$ and the received query. No database-dependent advice string, preprocessing oracle, or nonuniform lookup table is assumed. The only online randomness is the fresh uniform $m$-bit vector $\rho$ sampled by the client; the client retains no state between requests and the servers use no online randomness. All six default bounds are deterministic worst-case bounds over every $\rho$ branch.

## 6. Exact rational exponent certificate

We use the elementary series

$$\ln2=\sum_{k=0}^{\infty}\frac{2}{(2k+1)3^{2k+1}},\qquad
  \ln\frac32=\sum_{k=0}^{\infty}\frac{2}{(2k+1)5^{2k+1}}. \tag{19}$$

These follow from $\ln\frac{1+x}{1-x}=2\sum_{k\ge0}x^{2k+1}/(2k+1)$ with $x=1/3$ and $x=1/5$. All series terms are positive. Truncate at $K=20$ terms:

$$\lambda=\sum_{k=0}^{19}\frac{2}{(2k+1)3^{2k+1}}
 =\frac{52112452242329513449286024495168}{75182376418571730210283091385675}, \tag{20}$$

so $\lambda<\ln2$. For $\ln(3/2)$ use the upper bound

$$\ln\frac32<\sum_{k=0}^{19}\frac{2}{(2k+1)5^{2k+1}}
 +\frac{25}{12\cdot41\cdot5^{41}}=:\mu, \tag{21}$$

where the tail estimate follows from $1/(2k+1)\le1/41$ for $k\ge20$ and $\sum_{j\ge0}5^{-2j}=25/24$. Explicitly,

$$\mu=\frac{807824685716317142787545635496614622072251}{1992340819375305727589875459671020507812500}. \tag{22}$$

Thus $\mu>\ln(3/2)$. Let

$$a=2p-q=584962500721156182,\qquad b=q=1000000000000000000.$$

Exact integer/rational arithmetic gives

$$a\lambda-b\mu=
\frac{91399651867302613931259961293382806292932224}
     {241948934889541511270468656658649444580078125}>0. \tag{23}$$

Hence

$$a\ln2>a\lambda>b\mu>b\ln\frac32.$$

Substituting $a=2p-q$ and $b=q$ yields

$$(2p-q)\ln2-q\ln\frac32>0
 \iff 2p\ln2-q\ln3>0
 \iff \frac{p}{q}>\frac12\log_2 3=\theta. \tag{24}$$

Also $\gcd(p,q)=1$: $p$ is odd and $p\bmod5=1$, while $q=2^{18}5^{18}$. Therefore $\alpha=p/q$ is a reduced rational strictly larger than $\theta$, as claimed. (Numerically $\theta=0.7924812503605780907\ldots$ and $\alpha=0.792481250360578091$.)

## 7. Bit-operation accounting for all six resources

### 7.1 Model conventions

We use a uniform bit-addressed RAM with explicit binary addresses. Operations on individual bits cost one; operations on $m$-bit words cost $O(m)$ bit operations and are charged explicitly. A persistent read/write of a $w$-bit word costs $w$ bit probes and $w$ bit operations. Every loop counter, bitmask, address computation, comparison, scratch write, branch, and response-buffer operation is included in the bounds below; polynomial factors are conservatively overestimated. No arbitrary-precision arithmetic, free lookup oracle, or uncharged offline computation is used. All integers used by the algorithms have $O(m)$ bits ($m=O(\log n)$), except that the mathematical proof's rational certificate (Section 6) is not part of the protocol. The only random bits are the $m$ fresh uniform bits sampled by the client.

Let $C_G$ denote the bit cost of rebuilding $G$ (and all codewords). At each of $m$ stages there are at most $2^d$ candidate rows, each tested against at most $2^d-1$ messages, so there are $O(m2^{2d})$ candidate-message steps. A dot product uses $O(m)$ Boolean operations, forming and updating an $O(m)$-bit integer score costs $O(m)$ operations, and explicit address, scratch and tie-breaking bookkeeping uses at most $O(m^2)$ operations. Charging the deliberately generous $O(m^3)$ bit operations per candidate-message step (which safely covers all primitive address, arithmetic and scratch costs) gives the bound

$$C_G=O(2^{2d}m^4). \tag{25}$$

This is a uniform deterministic computation from $n$ alone; it includes enumerating all $2^d$ codewords from $G$ (which costs at most $O(2^d m^2)$, dominated by the displayed bound). It performs no database-dependent probes. By (1), (2), and the defining inequality of $d$, $2^{2d}\le2^{2\xi m}\le2^{\theta m}\le2^{m-d}$, so

$$C_G=O(2^{m-d}m^4). \tag{26}$$

Also $A<2^{m-d}$, $2^d\le2^{m-d}$ (as $d\le\xi m\le m/2$), $m=O(\log n)$, and $2^{m-d}=\Theta(n^\theta)$ by (1).

### 7.2 Probes $T$

Server 0 makes exactly $A$ one-bit probes into $D'_0$ and no other data probes. Server 1 makes no probes when $h=0$ and exactly $2\cdot2^{m-d}=2^{m-d+1}$ one-bit probes into $D'_1$ when $h=1$ (two bits per Walsh residue). Hence

$$T=A+2^{m-d+1}\quad\text{in the worst case},$$

and the worst case is attained: $A<2^m$ by (10), so the union $\bigcup_{v\ne0}B_v$ has size at most $A<2^m$; there exists $y$ outside it, and for every $i$ choosing $\rho=i_{\mathrm{pad}}\oplus y$ produces the nonempty-Walsh branch. Therefore

$$T\le A+2^{m-d+1}
 <2^{m-d}+2^{m-d+1}=3\cdot2^{m-d}
 \le6\cdot2^{\theta m}
 =O(N^\theta)=O(n^\theta). \tag{27}$$

The code rebuild performs no persistent probes. Thus $T=O(n^\theta)$, and by the absorption lemma of Section 7.7 it is $O(n^\alpha(\log_2 n)^{-10000})$.

### 7.3 Storage $S$

Server 0 stores exactly $N$ bits ($DB_0$). Server 1 stores exactly $2N$ bits (the $N$ residues of $W$, two bits each). There are no persistent keys, metadata, or auxiliary tables: $n$ and the public parameters/code are recomputed, and all intermediate buffers are transient. Hence

$$S(n)=2N<4n=O(n),\qquad S_0(n)+S_1(n)=3N<6n=O(n). \tag{28}$$

The original database is retained only by server 0 as its $N$-bit padded table and is charged there; server 1 discards it after computing $W$ and never reads it online.

### 7.4 Communication $C$

The client sends two $m$-bit queries. Server 0 sends $A$ reply bits. Server 1 sends one header bit and, in the nonempty branch, $2^{m-d}$ two-bit residues; in the empty branch it sends only the header. Therefore

$$C\le 2m+1+A+2^{m-d+1}
 =O(m+T)
 =O(n^\theta) \tag{29}$$

because $m=O(\log n)=O(n^\theta)$ for $\theta>0$. Thus $C=O(n^\theta)$, and the absorption lemma gives $C=O(n^\alpha(\log_2 n)^{-10000})$. There are no per-query setup messages or hidden headers beyond the one counted bit.

### 7.5 Preprocessing $P$

Server 0 reads the $n$-bit database, pads it, and writes $N$ bits: $O(N)$ bit operations. Server 1 similarly reads/pads $DB$ in $O(N)$ operations and runs the $m$-layer F3 Walsh butterfly. Each of the $m$ layers processes $N/2$ pairs; each butterfly performs a constant number of 2-bit F3 additions/subtractions and uses $O(m)$-bit addresses and counters. Thus the butterfly costs

$$m\cdot\frac N2\cdot O(m)=O(Nm^2)$$

bit operations. Computing $m$ and $d$ from $n$ takes $O(m^2)$ bit operations. Hence, with $N<2n$ and $m=O(\log n)$,

$$P(n)=O(Nm^2)=O(n(\log_2 n)^2). \tag{30}$$

The setup has no preprocessing oracle, no code-generation requirement for stored tables (the public code is recomputed online and charged there), and all temporary setup memory is transient and discarded. The persistent outputs are included in $S$.

### 7.6 Online server work $U$ and client work $L$

**Server 0.** It rebuilds $G$ at cost $C_G$; enumerates the raw list of length $A$; for each entry computes the $m$-bit address $\rho\oplus x_t$ (masking/compression and XOR cost $O(m)$ bit operations), probes one bit, updates $O(m)$-bit counters, and writes the reply bit. Its total is

$$U_0=O(C_G+Am).$$

**Server 1.** It rebuilds $G$ at cost $C_G$ and tests membership in the union of blocks by scanning at most $2^d-1$ codewords and their nonzero coordinates, costing $O(2^d m)$ bit operations. If $h=1$, it forms $M_y$ in $O(dm)$ operations, performs Gaussian elimination and nullspace construction in $O(m^3)$ bit operations (all matrices are $d\times m$ over $\mathbb F_2$ and have $O(m^2)$ bits), enumerates $2^{m-d}$ vectors $u_\alpha$ in increasing $\alpha$ order using at most $O(m^2)$ bit operations per vector (forming each vector as the XOR of the selected basis vectors), probes two bits per Walsh residue, and writes the reply. If $h=0$, it only writes the header. Thus

$$U_1=O(C_G+m^3+2^d m+m^2 2^{m-d}).$$

Because $A<2^{m-d}$, $2^d\le2^{m-d}$, and $m=O(\log n)$, the total online server work is

$$U=U_0+U_1
 =O(C_G+m^3+m^2 2^{m-d})
 =O(2^{m-d}m^4)
 =O(n^\theta(\log_2 n)^4). \tag{31}$$

Here we used (26) and dominated $m^3$ by $m^2 2^{m-d}$ for all sufficiently large $n$. Every transient counter, address, stack operation and response bit is covered by the conservative $m^4$ factor. The absorption lemma with $B=10004$ gives $U=O(n^\alpha(\log_2 n)^{-10000})$.

**Client.** Query generation rebuilds $G$ ($C_G$), samples $m$ bits, forms $y=i_{\mathrm{pad}}\oplus\rho$, and sends the two queries: $O(C_G+m)$ bit operations. Reconstruction reads/consumes the $A$-bit and at most $O(2^{m-d})$-bit replies, performs the membership test and offset/rank computations in $O(2^d m^2)$, and in the nonempty branch computes the RREF and nullspace basis in $O(m^3)$ operations, enumerates all $u_\alpha$ and computes the characters $(-1)^{u_\alpha\cdot i}$ and modular sum in $O(m^2 2^{m-d})$ bit operations, and computes all $2^d-1$ puncture positions and reads their raw bits in $O(2^d m^2)$ bit operations. Combining the branches,

$$L=O(C_G+m^3+A+m^2 2^{m-d}+2^d m^2)
 =O(2^{m-d}m^4)
 =O(n^\theta(\log_2 n)^4). \tag{32}$$

Its transient memory $O(A+2^{m-d}+m^2)$ bits is initialized, addressed and discarded within the request, and its writes/reads are included in these bit-operation counts. The absorption lemma with $B=10004$ gives $L=O(n^\alpha(\log_2 n)^{-10000})$.

### 7.7 Absorption lemma and declared envelopes

**Lemma 6.** For every $\varepsilon>0$ and every integer $B\ge0$,

$$(\log_2 n)^B=O(n^\varepsilon)\qquad(n\to\infty).$$

**Proof.** Put $t=\log_2 n$ and choose an integer $k>B/\varepsilon$ with $k>B$. For $t\ge1$, the exponential series gives $2^{\varepsilon t}=\exp((\varepsilon\ln2)t)\ge((\varepsilon\ln2)t)^k/k!$. Therefore $t^B/2^{\varepsilon t}\le k!/(\varepsilon\ln2)^k t^{B-k}\to0$. $\square$

Since $\alpha-\theta>0$ by (24), set $B_0=0$ for $T,C$ and $B_0=4$ for $U,L$. Lemma 6 with $\varepsilon=\alpha-\theta$ and $B=B_0+10000$ gives $(\log_2 n)^{B_0+10000}=O(n^{\alpha-\theta})$; multiplying by $n^\theta$ yields

$$n^\theta(\log_2 n)^{B_0}=O\!\left(n^\alpha(\log_2 n)^{-10000}\right).$$

Substituting the direct bounds (27) and (29) with $B_0=0$, and (31) and (32) with $B_0=4$, gives $T,C,U,L=O(n^\alpha(\log_2 n)^{-10000})$. Together with (28) and (30), all six bounds are proved jointly for the same scheme and parameters, with absolute constants independent of $DB,i$ and query randomness.

| Resource | Direct bound proved above | Declared envelope | Index |
|---|---|---|---:|
| $T$ | $O(n^\theta)$; $T=A+2^{m-d+1}$ | $O(n^\alpha(\log_2 n)^{-10000})$ | $\alpha$ |
| $S$ | $2N$ per server; $3N$ total | $O(n)$ | $1$ |
| $C$ | $O(2m+A+2^{m-d})$ | $O(n^\alpha(\log_2 n)^{-10000})$ | $\alpha$ |
| $P$ | $O(Nm^2)$ | $O(n(\log_2 n)^2)$ | $1$ |
| $U$ | $O(n^\theta(\log_2 n)^4)$ | $O(n^\alpha(\log_2 n)^{-10000})$ | $\alpha$ |
| $L$ | $O(n^\theta(\log_2 n)^4)$ | $O(n^\alpha(\log_2 n)^{-10000})$ | $\alpha$ |

All envelopes are eventually positive. The storage pair $(1,0)$ is within $(1,2)$; the communication, online-work and client-work exponents $\alpha<9/10$; the preprocessing exponent $1\le3$. The declared growth index of $U$, and hence the scored objective, is $\alpha=792481250360578091/1000000000000000000$. No constant-probe bound is claimed.

## 8. Prior work and claimed novelty

The finite-difference two-server PIR construction of Alexandra Henzinger and Seyoon Ragavan, *Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space* (EUROCRYPT 2026; ePrint 2025/2008), introduced the quasilinear-storage two-server preprocessed PIR setting used as this challenge's reference. Its exact probe-volume analysis yields the binary-entropy probe exponent $H(1/4)=2-\frac34\log_2 3\approx0.811278$; its online server-work envelope has the same index after retaining the polylog factors (conservatively rounded to $41/50=0.82$ in the reference submission). Their subsequent *Doubly-Efficient Private Information Retrieval from Modular Forms* (arXiv:2611.11859; ePrint 2026/2836) obtains linear $(n+1)$-bit server storage while retaining the two-server $n^{0.82}$ server-time exponent and improves $s\ge3$ servers. Those constructions are role-symmetric polynomial-evaluation or Fourier-sparse cone-delta schemes; they do not give the asymmetric raw/Walsh-flat split used here.

The construction in this submission is the **punctured-affine-flats** scheme. Its elementary ingredients are classical: Walsh--Hadamard characters and character orthogonality [Walsh 1923; O'Donnell, *Analysis of Boolean Functions*], the probabilistic method/method of conditional expectations [Raghavan 1988; Alon--Spencer, *The Probabilistic Method*], and binary linear codes [MacWilliams--Sloane]. The challenge repository's included internal testing report *Two-Server PIR from Punctured Affine Flats: How the DEPIR.cheaper Record Fell from n^{0.82} to n^{\log_2(3)/2}* already describes the public record submission 1c58ad0e (Yukon account yukonautominer) with the same asymmetric raw/Walsh-flat architecture, exponent $\frac12\log_2 3\approx0.792481$, linear storage and the same code-defined raw list. We do not claim invention of that architecture, its record score, or its priority. The contribution of this write-up is a self-contained, fully accounted proof of all six challenge resources for that construction under the pir-server-work-v1 bit-operation model, including explicit deterministic code selection, address/rank/order conventions, RREF/nullspace enumeration, worst-case online/client bounds, and an exact rational certificate for $\alpha>\frac12\log_2 3$. The mathematical novelty over the published polynomial-evaluation constructions is the role-specialized architecture: server 0 supplies raw bits covering every non-target point of a code-defined affine flat, while server 1 supplies the flat sum through ternary Walsh coefficients on an orthogonal complement, yielding the probe exponent $\theta=\frac12\log_2 3$ with only $3N$ total persistent bits.
