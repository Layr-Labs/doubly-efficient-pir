# Two-server PIR with online server work $O(n^\alpha)$, $\alpha = 0.790549682826103850628786039504935442955387344405299637641188469$

## 0. Attribution and what is claimed

The protocol family used here — punctured affine flats, a greedy covering
code used to fold residual vectors, weight-filtered Walsh tables over
$\mathbb F_3$, and an exact three-term exponential potential to select a
linear code — follows the public frontier scheme for this challenge
(yukonautominer, commit `be27e9ce98702356411af21366d3bc89bf18fe29`,
https://github.com/Layr-Labs/doubly-efficient-pir/blob/be27e9ce98702356411af21366d3bc89bf18fe29/submission/proof.md).
This document is an independent, self-contained re-derivation of that
family in different words and organisation; it does not rely on the
frontier text for any step. The improvement claimed is tighter exponent accounting together with
parameters re-optimised to the full 64-digit rational limit of the
bounds grammar: $\lambda,\eta,\rho_1$ are continued-fraction
convergents to the continuum saddle of this family with errors below
$1.2\cdot10^{-36}$, and $\rho_0,t,Y$ are re-solved conditional on them
at 69--72 digit precision, bringing the proved index to within about
$9.4\cdot10^{-64}$ of the family optimum
$\alpha^*=0.790549682826103850628786039504935442955387344405299637641188468\dots$
and $5.65\cdot10^{-32}$ under the previous frontier value
$7905496828261038506287860395051/10^{31}$. No new construction
ingredient is asserted.

Servers are numbered $0$ and $1$ here (servers $1$ and $2$ in
`rules.md`). The database is $DB\in\{0,1\}^n$, $n\ge2$, the index is
$i\in[n]=\{0,\dots,n-1\}$, and the client is stateless, makes one
round of queries, and the servers do not communicate. All resource
bounds are worst case over $DB$, $i$, and the client's randomness,
and all six bounds hold simultaneously for the one protocol and the
one parameter set below.

**Theorem (main).** With
$$\alpha=\frac{790549682826103850628786039504935442955387344405299637641188469}{1000000000000000000000000000000000000000000000000000000000000000}
=0.790549682826103850628786039504935442955387344405299637641188469,$$
the protocol $\Pi_n=(\mathsf{Preprocess},\mathsf{Query},
\mathsf{Answer}_0,\mathsf{Answer}_1,\mathsf{Reconstruct})$ specified in
Sections 2–3 satisfies, for every $n\ge2$:

- perfect correctness: reconstruction returns $DB[i]$ on every
  randomness branch;
- perfect one-server privacy:
  $\mathsf{View}_j(DB,i)\equiv\mathsf{View}_j(DB,i')$ for $j\in\{0,1\}$
  and all $i,i'$;
- $T(n)=O(n^\alpha)$ bit probes, with `constant_probe_bound = null`;
- $S(n)=O(n\log_2 n)$ bits of storage per server, hence within the
  admission pair $(1,1)\le(1,2)$;
- $C(n)=O(n^\alpha)$ communication bits;
- $P(n)=O(n(\log_2 n)^3)$ preprocessing bit operations;
- $U(n)=O(n^\alpha)$ total online server bit operations, so the
  scored growth index is exactly the rational $\alpha$ above,
  which is $\le 9/10$;
- $L(n)=O(n^\alpha)$ client bit operations.

## 1. Parameters

Write $m=\lceil\log_2 n\rceil$, so $2^{m-1}<n\le2^m<2n$ and
$m<\log_2 n+1$. Two modes are used. If $1\le m\le31$, Server 0 stores
and returns nothing and Server 1 stores and returns the full Walsh
table of Section 2; every resource is then bounded by a constant
depending only on the cutoff $31$ (the table has $2^{32}$ bits), so
$O(1)$ as $n\to\infty$. The rest of the
document concerns $m\ge32$.

The core rate and its companion exponent are
$$\alpha_0=\frac{7905496828261038506287860395049354429553873444052996376411884689}{10^{64}},\qquad
\gamma_0=2\alpha_0-1
=\frac{2905496828261038506287860395049354429553873444052996376411884689}{5\cdot10^{63}},$$
so $\alpha-\alpha_0=10^{-64}$; this tiny gap is what absorbs
polynomial factors in $m$ (Section 8). All remaining constants are
exact rationals:

| symbol | value | role |
|---|---|---|
| $\lambda$ | $437208730297057759/910963413353471573$ | covering radius ratio; $910963413353471573-437208730297057759=473754683056413814$ |
| $\eta=a_0/Q$ | $163383180304984879/827106496941503743$, $b_0=Q-a_0=663723316636518864$ | slope of the tail window |
| $\rho_1$ | $20224127015974062/577742747182026547$ | slope of the degree schedule $D(w)$ |
| $\rho_0$ | $283666859430540947668541527255710686331046803652236183056204978953092323/10^{72}$ | intercept of $D(w)$ |
| $\tau$ | $7362243/20000000=0.36811215$ | heavy/light weight threshold ratio |
| $u_1$ | $5825593/5000000$ | tilt for the heavy term, $u_1>1$ |
| $t$ | $8431689181215639962845840606357646480547463536331131321838789695092254/10^{70}$ | tilt for the ball term, $0<t<1$ |
| $Y$ | $10219063003152120614666033855875726676878139770994413188262032153821336/10^{69}$ | tilt for the tail term, $Y>1$ |
| $U_C$ | $10008052636007077818806985173393102971548860532009352032377263346347739/10^{70}$ | certified bound $C_{\mathrm{cov}}<U_C$ |
| $U_{t1}$ | $10059893681353506326243082601307040678487426363166840199180248513889483/10^{70}$ | certified bound $t^{-\rho_1}<U_{t1}$ |
| $r_a^-$ | $15826863960651745187057045070394021589361203145245135235478559033542363/10^{70}$ | lower bracket for $Y^{a_0/Q}$ |
| $r_a^+$ | $15826863960651745187057045070394021589361203145245135235478559033542364/10^{70}$ | upper bracket for $Y^{a_0/Q}$ |
| $r_b^-$ | $64567832443359820692673591148692655883996505305292712691728544009154389/10^{70}$ | lower bracket for $Y^{b_0/Q}$ |
| $r_b^+$ | $64567832443359820692673591148692655883996505305292712691728544009154390/10^{70}$ | upper bracket for $Y^{b_0/Q}$ |
| $U_{M_1}$ | $6611659126359313078995489592335132493358663605113876785995454627844660817/10^{72}$ | certified bound $M_1<U_{M_1}$ |
| $U_{M_2}$ | $2214523506996416970855178498689917019861464452410936170026830251461719961/10^{72}$ | certified bound $M_2<U_{M_2}$ |
| $U_P$ | $37434045590390114575579618625724298174192310656536206334448023321565169/10^{70}$ | certified bound $U_{M_1}^{\lambda}U_{M_2}^{1-\lambda}<U_P$ |
| $U_{Y1}$ | $9218603631210669913953932060222955126612164390621920731343965844813032/10^{70}$ | certified bound $Y^{-\rho_1}<U_{Y1}$ |
| $S_1$ | $15825593/10^7$ | exactly $(2+u_1)/2$ |
| $S_2$ | $1425321261548316933166741981817027609893329771546023660932563083390816741/10^{72}$ | certified bound $(U_C(1+t)+U_{t1})/2<S_2$ |
| $S_3$ | $2892443001669433572188154166745166788450461112722371905196041571096292548/10^{72}$ | certified bound $(U_P+U_{Y1}U_{M_2})/2<S_3$ |

Here $C_{\mathrm{cov}}=(2\lambda)^\lambda(2(1-\lambda))^{1-\lambda}$,
$M_1=Y^{b_0/Q}+Y^{-b_0/Q}$ and $M_2=Y^{a_0/Q}+Y^{-a_0/Q}$; the
certified bounds are proved in Section 7. For $m\ge32$ set
$$d=\lfloor(1-\alpha_0)m\rfloor,\quad
W_{\mathrm{th}}=\lfloor\tau m\rfloor,\quad
D_0=\lceil\rho_0 m\rceil,\quad D_0'=\lfloor\rho_0 m\rfloor,$$
and, for a weight $w$ with $1\le w<W_{\mathrm{th}}$,
$D(w)=\lfloor\rho_0 m+\rho_1 w\rfloor$, computed by exact integer
division from the fractions above. Since $1-\alpha_0\in(0.209,0.210)$
we have $6\le d<m$, and $11\le W_{\mathrm{th}}<m$. Exact subtraction
gives
$$\frac{1-\tau}{2}-(\rho_0+\rho_1\tau)
=\frac{11203093655350378683841492513498021909382266008546886344109738834382357922329648472101319}{577742747182026547000000000000000000000000000000000000000000000000000000000000000000000000}>0,$$
so whenever $1\le w<W_{\mathrm{th}}\le\tau m$,
$$0\le D(w)\le\rho_0m+\rho_1w<(\rho_0+\rho_1\tau)m
<\frac{1-\tau}{2}m<\frac{m-w}{2}<m-w. \tag{1}$$
Thus the degree schedule always stays below half the ambient
dimension $L=m-w$ that will appear below.

## 2. Notation and deterministic subroutines

Identify $\{0,\dots,2^m-1\}$ with $\mathbb F_2^m$ by binary
expansion, coordinate $j$ being the coefficient of $2^j$. Write
$\oplus$ for XOR, $\odot$ for bitwise AND, $\bar x$ for bitwise
complement, $|x|$ for Hamming weight, and
$\langle u,x\rangle=|u\odot x|\bmod 2$. Pad $DB$ with zeroes to a
function $DB_{\mathrm{pad}}$ on $\mathbb F_2^m$, viewed in
$\mathbb F_3=\{0,1,2\}$ with each element stored in two bits;
$\mathbb F_3$ arithmetic is then $O(1)$ bit operations, and
$2^{-k}\equiv(-1)^k\pmod3$. The Walsh transform of
$f:\mathbb F_2^m\to\mathbb F_3$ is
$\widehat f[u]=\sum_x(-1)^{\langle u,x\rangle}f[x]\pmod3$, with exact
inverse $f[x]=2^{-m}\sum_u(-1)^{\langle u,x\rangle}\widehat f[u]
\pmod3$. It is computed in place by the usual $m$ butterfly stages:
for each coordinate $k$ and each $u$ with $u_k=0$, replace the pair
$(a[u],a[u\oplus2^k])$ by $(a[u]+a[u\oplus2^k],\,a[u]-a[u\oplus2^k])
\bmod3$. Call this $\mathsf{FWHT}_{\mathbb F_3}$ and write
$W=\mathsf{FWHT}_{\mathbb F_3}(DB_{\mathrm{pad}})$.

Everything in this section depends only on $m$; both servers and the
client recompute it identically online, so no advice is stored.

### 2.1 Selecting the code by conditional expectation

We need an $m\times d$ binary matrix $G$ whose nonzero codewords
$c(v)=Gv$, $v\in\mathbb F_2^d\setminus\{0\}$, have a controlled
weight distribution. The control is through a three-term potential
(Section 7); here is the exact-integer procedure that achieves it.

Let $D_{\mathrm{base}}=10^{144}$. Define positive integers
$a_k,b_k$ ($k=1,2,3$) by scaling the three potential bases:
$a_1=2D_{\mathrm{base}}$, $b_1=u_1D_{\mathrm{base}}
=1165118600000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000$;
$a_2=U_C(1+t)D_{\mathrm{base}}=1844653154961283233709175703503351151937916906775363301947101315392685180904694585451416749298624560345174945686914569500458504125035693137060000$,
$b_2=U_{t1}D_{\mathrm{base}}=1005989368135350632624308260130704067848742636316684019918024851388948300000000000000000000000000000000000000000000000000000000000000000000000000$;
$a_3=U_PD_{\mathrm{base}}=3743404559039011457557961862572429817419231065653620633444802332156516900000000000000000000000000000000000000000000000000000000000000000000000000$,
$b_3=U_{Y1}U_{M_2}D_{\mathrm{base}}=2041481444299855686818346470917903759481691159791123176947280810036068194640625553568698523663591807580003871510434991294042808408343718733175200$.
Each is an integer because the denominators involved
($10^{70}\cdot10^{70}$ for $a_2$, $10^{70}$ for $b_2$,
$10^{70}$ for $a_3$, $10^{70}\cdot10^{72}$ for $b_3$, and
$5000000$ for $b_1$) divide $D_{\mathrm{base}}$, and each is
even, so $c_k=(a_k+b_k)/2$ is an integer:
$c_1=1582559300000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000$, $c_2=1425321261548316933166741981817027609893329771546023660932563083390816740452347292725708374649312280172587472843457284750229252062517846568530000$, $c_3=2892443001669433572188154166745166788450461112722371905196041571096292547320312776784349261831795903790001935755217495647021404204171859366587600$.
Note $c_1/D_{\mathrm{base}}=S_1$, $c_2/D_{\mathrm{base}}
=(U_C(1+t)+U_{t1})/2<S_2$ and $c_3/D_{\mathrm{base}}
=(U_P+U_{Y1}U_{M_2})/2<S_3$ (the last two by the exact checks at the
end of Section 7).
Write the tilts as fractions $u_1=U_n/U_d$, $t=T_n/T_d$,
$Y=Y_n/Y_d$ with the numerators and denominators from Section 1, and
define integer prefactors
$$\hat P_1=U_d^{W_{\mathrm{th}}}T_n^{D_0}Y_n^{D_0'},\qquad
\hat P_2=U_n^{W_{\mathrm{th}}}T_d^{D_0}Y_n^{D_0'},\qquad
\hat P_3=U_n^{W_{\mathrm{th}}}T_n^{D_0}Y_d^{D_0'},$$
and the common scale
$M_{\mathrm{int}}=U_n^{W_{\mathrm{th}}}T_n^{D_0}Y_n^{D_0'}
D_{\mathrm{base}}^m$.
$\mathsf{BuildCode}(m)$ builds the rows $g_1,\dots,g_m\in\mathbb F_2^d$
of $G$ one at a time. Maintain partial weights
$w_v^{(j)}=\sum_{r\le j}\langle g_r,v\rangle$ for $v\ne0$, starting at
$w_v^{(0)}=0$. At step $j$ (from $1$ to $m$), form the table
$$T_j[w]=\sum_{k=1}^3\hat P_k\,c_k^{\,m-j}a_k^{\,j-w}b_k^{\,w},
\qquad 0\le w\le j,$$
score every candidate row $g\in\mathbb F_2^d$ by
$\mathsf{Score}_j(g)=\sum_{v\ne0}T_j[w_v^{(j-1)}+\langle g,v\rangle]$,
choose the smallest minimiser $g_j$, and update the partial weights.
At the end $w(v)=|c(v)|=w_v^{(m)}$. Let
$S_v=\{r:c(v)_r=0\}$, of size $L_v=m-w(v)$, listed increasingly;
$\pi_v$ restricts a vector to the coordinates in $S_v$ and $\iota_v$
embeds back by inserting zeroes outside $S_v$. Split the nonzero
$v$ into heavy ones, $\mathcal H=\{v:w(v)\ge W_{\mathrm{th}}\}$, and
light ones, $\mathcal L=\{v:1\le w(v)<W_{\mathrm{th}}\}$; Section 7
shows no $w(v)$ is $0$, so this is a partition.

### 2.2 Covering codes and five-block folding

For $\ell\ge0$ let $R(\ell)=\lfloor\lambda\ell\rfloor
=\lfloor437208730297057759\ell/910963413353471573\rfloor$.
$\mathsf{BuildCov}(\ell)$ greedily builds a covering code
$\mathcal C(\ell)\subseteq\mathbb F_2^\ell$ of radius $R(\ell)$:
$\mathcal C(0)=(0)$; for $\ell\ge1$, repeatedly append the smallest
centre covering the most still-uncovered points within distance
$R(\ell)$, until every point is covered. Only
$\ell\le\lceil m/5\rceil$ is needed.

$\mathsf{Fold}_5(x_{\mathrm{loc}},L)$, for $x_{\mathrm{loc}}\in
\mathbb F_2^L$, splits the $L$ coordinates into five consecutive
blocks of sizes $L_j=\lfloor(L+j)/5\rfloor$, $j=0,\dots,4$, replaces
each block by the first centre of $\mathcal C(L_j)$ within distance
$R(L_j)$ of it, and returns the concatenation $a_{\mathrm{loc}}$ of
the five centres together with the mixed-radix index
$\mathrm{idx}$ of the chosen centres. Write
$K(L)=\prod_j|\mathcal C(L_j)|$; for light $v$ write $K_v=K(L_v)$ and
$B_v=\sum_{r=0}^{D(w(v))}\binom{L_v}{r}$. Given
$x_{\mathrm{loc}}=\pi_v(x)$ for some $x$ supported on $S_v$, set
$a_v=\iota_v(a_{\mathrm{loc}})$ and
$x_v^*=\iota_v(x_{\mathrm{loc}}\oplus a_{\mathrm{loc}})$; then
$|x_v^*|\le\sum_jR(L_{v,j})\le\lambda L_v$.

### 2.3 Subset enumeration, nullspace basis, tail window

$\mathsf{NextSubset}$ enumerates $r$-subsets of an $N$-set in
lexicographic order, starting from $\{0,\dots,r-1\}$ and advancing
by the standard pivot rule; each step costs $O(r\log N)=O(m^2)$ bit
operations.

$\mathsf{NullBasis}(y,G)$ is used when $y\odot c(v)\ne0$ for all
$v\ne0$. The vectors $y\odot c(2^j)$, $0\le j<d$, then form a basis
of $L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$ (Lemma 5.2); putting them
as rows of a $d\times m$ matrix and reducing to row-echelon form
gives pivot and free columns, and the usual free-variable
construction gives a canonical basis
$\psi_0,\dots,\psi_{m-d-1}$ of the orthogonal complement
$L_y^\perp$, in a fixed order both sides can reproduce.

Finally, the tail window. Fix light $v$, put $s=|x_v^*|$ and
$D=D(w(v))$. If $D\ge s$, set $k_0=0$, $k_1=s$, $d'=s$. Otherwise set
$$k_0^{\mathrm{raw}}=\Big\lfloor\frac{Q(s-D)+2a_0b-a_0m}{2Q}\Big\rfloor,
\qquad k_0=\min(\max(0,k_0^{\mathrm{raw}}),\,s-D),\qquad
k_1=k_0+D,\qquad d'=D,$$
where $b\in\{0,\dots,m\}$ is a weight parameter. The tail set is
$$\mathcal T_{v,b}(x_v^*)=\{u\in\mathbb F_2^m:|u|=b\text{ and }
(|u\odot x_v^*|<k_0\text{ or }|u\odot x_v^*|>k_1)\}.$$
It is enumerated without scanning $\mathbb F_2^m$: split coordinates
into $\mathrm{supp}(x_v^*)$ (size $s$) and its complement, iterate
$k=|u\odot x_v^*|$ over the allowed values outside $[k_0,k_1]$, and
for each $k$ iterate $k$-subsets of the support and
$(b-k)$-subsets of the complement via $\mathsf{NextSubset}$. The
enumeration order — increasing $b$, then $k$, then the two subsets
lexicographically — is fixed once and for all; both Server 1 and the
client use it, so tail values can be matched in lockstep.

## 3. The five algorithms and wire formats

**Preprocess($DB$).** Compute $m$, pad to $DB_{\mathrm{pad}}$, and
compute $W=\mathsf{FWHT}_{\mathbb F_3}(DB_{\mathrm{pad}})$ in a
two-bits-per-entry array. If $m\le31$, output $D'_0=\varepsilon$
(empty) and $D'_1=W$. If $m\ge32$, additionally build, for each
$b=0,\dots,m$, the weight-filtered table $DB_b$ obtained by zeroing
$W[u]$ for $|u|\ne b$ and applying $\mathsf{FWHT}_{\mathbb F_3}$; thus
$DB_b[x]=\sum_{|u|=b}(-1)^{\langle u,x\rangle}W[u]\pmod3$. Output
$D'_0=(DB_{\mathrm{pad}},DB_0,\dots,DB_m)$ and $D'_1=W$. Hence
$|D'_0|=(2m+3)2^m$ bits and $|D'_1|=2\cdot2^m$ bits.

**Query($n,i$).** Sample $r$ uniformly from $\mathbb F_2^m$, set
$y=r\oplus i$ (identifying $i$ with its binary expansion), keep
state $st=r$, and send $q_0=r$ to Server 0 and $q_1=y$ to Server 1.

Both servers first recompute $G=\mathsf{BuildCode}(m)$,
$\mathcal H$, $\mathcal L$, and $\mathcal C(\ell)$ for
$\ell\le\lceil m/5\rceil$ (in active mode).

**Answer$_0$($n,D'_0,q_0=r$).** If $m\le31$ return $\varepsilon$.
Otherwise emit one concatenated bit string with two sections, in
increasing order of $v$ within each section.

- *Heavy section.* For each $v\in\mathcal H$ and each
  $z_{\mathrm{loc}}\in\mathbb F_2^{L_v}$ in numeric order, emit the
  single bit $DB_{\mathrm{pad}}[r\oplus\iota_v(z_{\mathrm{loc}})]$:
  $2^{L_v}$ bits per heavy $v$. Intuitively this is the whole flat
  slice that the client might need, since Server 0 does not know
  which point of the slice will be selected.
- *Light section.* For each $v\in\mathcal L$, for each centre index
  $\mathrm{idx}\in[K_v]$ (decoded to $a_{\mathrm{loc}}$), for each
  $b=0,\dots,m$, and for each subset $E$ of $[L_v]$ with
  $|E|\le D(w(v))$ in $(|E|,E)$ lexicographic order, emit the two-bit
  value $DB_b[r\oplus\iota_v(a_{\mathrm{loc}}\oplus\mathbf1_E)]$,
  where $\mathbf1_E$ is the indicator vector of $E$:
  $2K_v(m+1)B_v$ bits per light $v$.

**Answer$_1$($n,D'_1,q_1=y$).** If $m\le31$, emit all of $W$
($2\cdot2^m$ bits). Otherwise distinguish three cases according to
whether $y\odot c(v)=0$ for some $v\ne0$, and start with a two-bit
tag.

- *Case A:* some heavy $v$ has $y\odot c(v)=0$. Emit tag `00` and
  nothing else; Server 0's heavy section already contains the
  answer.
- *Case B:* no heavy $v$ qualifies, but some light $v$ does; let
  $v^*$ be the smallest such. Emit tag `01`, then, with
  $x_{v^*}=y\odot\overline{c(v^*)}$ folded to $x_{v^*}^*$ as in
  Section 2.2, emit $W[u]$ (two bits each) for
  $u\in\mathcal T_{v^*,b}(x_{v^*}^*)$, $b=0,\dots,m$, in the fixed
  tail order.
- *Case C:* $y\odot c(v)\ne0$ for every $v\ne0$. Emit tag `10`, then
  the $2^{m-d}$ values $W[\bigoplus_t\mathrm{mask}_t\psi_t]$ for
  $\mathrm{mask}=0,\dots,2^{m-d}-1$, where
  $(\psi_t)=\mathsf{NullBasis}(y,G)$; then, for every light $v$ in
  increasing order and every $b$, the tail values
  $W[u]$, $u\in\mathcal T_{v,b}(x_v^*)$ with
  $x_v=y\odot\overline{c(v)}$ folded as before, in the fixed order.

**Reconstruct($n,i,st=r,a_0,a_1$).** If $m\le31$, return
$2^{-m}\sum_u(-1)^{\langle u,i\rangle}W[u]\bmod3$ from $a_1$, which
is $DB_{\mathrm{pad}}[i]=DB[i]$ by Walsh inversion. Assume $m\ge32$.
Recompute the public objects, Pascal's triangle
$\binom{a}{b}$ over the integers and mod $3$ for $0\le b\le a\le m$,
and the bit offset $\mathrm{off}(v)$ of each section of $a_0$ (the
section lengths are known functions of $m$ and $v$). The workhorse
is a subroutine $\mathsf{EvalLight}(v,\mathrm{tail}_v)$ that returns
$DB_{\mathrm{pad}}[r\oplus x_v]$, where $x_v=y\odot\overline{c(v)}$,
$y=r\oplus i$, and $\mathrm{tail}_v$ is $v$'s tail stream inside
$a_1$:

1. Fold $\pi_v(x_v)$ to $(a_{\mathrm{loc}},\mathrm{idx})$; write
   $x_{v,\mathrm{loc}}^*=\pi_v(x_v)\oplus a_{\mathrm{loc}}$,
   $a_v=\iota_v(a_{\mathrm{loc}})$, $x_v^*=\iota_v(x_{v,\mathrm{loc}}^*)$,
   $s=|x_v^*|$. Seek in $a_0$ to the sub-block for
   $(v,\mathrm{idx})$, at offset
   $\mathrm{off}(v)+2\cdot\mathrm{idx}\cdot(m+1)B_v$.
2. Initialise $\mathrm{tot}=0\in\mathbb F_3$. For each $b=0,\dots,m$:
   compute $(k_0,k_1,d')$ from the tail-window rule; compute the
   coefficients $c_t,\beta_r$ of Lemma 5.3 and
   $P[k]=\sum_{t=0}^{d'}c_t\binom{k}{t}\bmod3$ for $0\le k\le s$;
   scan the $B_v$ entries of the $(v,\mathrm{idx},b)$ sub-block in
   order, adding $\beta_{|E|}\cdot\mathrm{entry}$ to $\mathrm{tot}$
   whenever $|E|\le d'$ and
   $E\subseteq\mathrm{supp}(x_{v,\mathrm{loc}}^*)$; and scan
   $\mathcal T_{v,b}(x_v^*)$ in the fixed order, reading $W[u]$ from
   $\mathrm{tail}_v$ and adding
   $((-1)^k-P[k])(-1)^{\langle u,r\oplus a_v\rangle}W[u]$ to
   $\mathrm{tot}$, where $k=|u\odot x_v^*|$.
3. Return $2^{-m}\mathrm{tot}\bmod3$.

The client then branches exactly as Server 1 did. In Case A, with
$v^*$ the smallest heavy $v$ with $y\odot c(v)=0$, return the bit
$a_0[\mathrm{off}(v^*)+\pi_{v^*}(y)]$. In Case B, return
$\mathsf{EvalLight}(v^*,\mathrm{tail}_{v^*})$. In Case C, read the
nullspace slice from $a_1$ and form
$\Sigma=2^{-(m-d)}\sum_{\mathrm{mask}}
(-1)^{\langle u_{\mathrm{mask}},i\rangle}W[u_{\mathrm{mask}}]\bmod3$;
form $H_{\mathrm{sum}}=\sum_{v\in\mathcal H}
a_0[\mathrm{off}(v)+\pi_v(y\odot\overline{c(v)})]\bmod3$ and
$L_{\mathrm{sum}}=\sum_{v\in\mathcal L}
\mathsf{EvalLight}(v,\mathrm{tail}_v)\bmod3$; return
$\Sigma-H_{\mathrm{sum}}-L_{\mathrm{sum}}\bmod3$.

## 4. Size of the greedy covering codes

Write $C_{\mathrm{cov}}=(2\lambda)^\lambda
(2(1-\lambda))^{1-\lambda}$; Section 7 certifies
$1<C_{\mathrm{cov}}<U_C$.

**Proposition 4.1.** For every $\ell\ge0$,
$|\mathcal C(\ell)|\le2(\ell+1)^2C_{\mathrm{cov}}^\ell$, and hence
$K(L)\le32(m+1)^{10}C_{\mathrm{cov}}^L$ for $0\le L\le m$.

*Proof.* For $\ell\le4$ the bound is immediate from
$|\mathcal C(\ell)|\le2^\ell\le2(\ell+1)^2$ and $C_{\mathrm{cov}}>1$.
Let $\ell\ge5$, $R=R(\ell)=\lfloor\lambda\ell\rfloor$, and
$V=\sum_{j=0}^R\binom{\ell}{j}\ge\binom{\ell}{R}$, the volume of a
radius-$R$ ball. Compare $\binom{\ell}{R}$ with the binomial
probabilities $p_j=\binom{\ell}{j}\lambda^j(1-\lambda)^{\ell-j}$,
which sum to $1$. The ratio $p_{j+1}/p_j$ crosses $1$ at
$j+1=\lambda(\ell+1)$, so the largest term is at
$j^*=\lfloor\lambda(\ell+1)\rfloor\in\{R,R+1\}$ and is at least
$1/(\ell+1)$. If $j^*=R$ then $p_R\ge1/(\ell+1)>(1-\lambda)/(\ell+1)$.
If $j^*=R+1$ then $p_{R+1}\ge1/(\ell+1)$ and
$p_R=p_{R+1}\cdot\frac{R+1}{\ell-R}\cdot\frac{1-\lambda}{\lambda}$,
where $\frac{R+1}{\ell-R}\ge\lambda$ because
$R+1>\lambda\ell\ge\lambda(\ell-R)$; hence
$p_R>(1-\lambda)/(\ell+1)$ in both cases. Also
$\lambda^R(1-\lambda)^{\ell-R}
=(C_{\mathrm{cov}}/2)^\ell((1-\lambda)/\lambda)^{\lambda\ell-R}
<(C_{\mathrm{cov}}/2)^\ell(1-\lambda)/\lambda$, using
$0\le\lambda\ell-R<1$ and $(1-\lambda)/\lambda>1$. Dividing,
$V>\frac{\lambda}{\ell+1}(2/C_{\mathrm{cov}})^\ell$, i.e.
$2^\ell/V<\frac{\ell+1}{\lambda}C_{\mathrm{cov}}^\ell$. This is the
usual sphere-bound comparison, obtained without Stirling's formula.

Now run the greedy algorithm and let $U_t$ be the number of uncovered
points after $t$ centres. Each uncovered point lies in exactly $V$
balls of radius $R$, so some centre covers at least a fraction
$V/2^\ell$ of the uncovered points; the greedy choice does at least
as well, giving $U_t\le2^\ell(1-V/2^\ell)^t\le
2^\ell e^{-tV/2^\ell}$. After
$t^*=\lceil(2^\ell/V)\ln V\rceil$ steps at most
$\lfloor2^\ell/V\rfloor$ points remain, and each further centre
covers at least one. Using $\ln V<\ell\ln2<0.7\ell$ (Section 7
certifies $\ln2<0.7$),
$$|\mathcal C(\ell)|<\frac{2^\ell}{V}(2+\ln V)
<\frac{\ell+1}{\lambda}C_{\mathrm{cov}}^\ell
\Bigl(2+\frac{7}{10}\ell\Bigr)
\le2(\ell+1)^2C_{\mathrm{cov}}^\ell,$$
where the last step is the elementary inequality
$\frac1\lambda(2+\frac{7}{10}\ell)<2(\ell+1)$ for $\ell\ge5$ at our
value of $\lambda$, checked by clearing denominators. Multiplying
the five block bounds, with block sizes summing to $L$ and each at
most $m$, gives $K(L)\le32(m+1)^{10}C_{\mathrm{cov}}^L$. $\square$

## 5. Correctness

Three identities do all the work.

**Lemma 5.1 (flat sums from Walsh slices).** For any subspace
$\Lambda\subseteq\mathbb F_2^m$ of dimension $d'$ and any $i$,
$$\sum_{z\in\Lambda}DB_{\mathrm{pad}}[i\oplus z]
=2^{-(m-d')}\sum_{u\in\Lambda^\perp}
(-1)^{\langle u,i\rangle}W[u]\pmod3.$$

*Proof.* Expand each term by Walsh inversion and swap sums. The
inner sum $\sum_{z\in\Lambda}(-1)^{\langle u,z\rangle}$ equals
$2^{d'}$ if $u\in\Lambda^\perp$ and $0$ otherwise (over the
integers), and $2^{-m}\cdot2^{d'}=2^{-(m-d')}$ in $\mathbb F_3$.
$\square$

**Lemma 5.2 (punctured-flat decomposition).** Let $m\ge32$,
$y=r\oplus i$, $\varphi_y(v)=y\odot c(v)$ and
$x_v=y\odot\overline{c(v)}$. Then:

1. $i\oplus\varphi_y(v)=r\oplus x_v$ and
   $\mathrm{supp}(x_v)\subseteq S_v$;
2. if $y\odot c(v^*)=0$ for some $v^*\ne0$, then $x_{v^*}=y$ and
   $r\oplus x_{v^*}=i$;
3. if $y\odot c(v)\ne0$ for all $v\ne0$, then $\varphi_y$ is
   injective, $L_y=\varphi_y(\mathbb F_2^d)$ has dimension $d$, and
   $$DB_{\mathrm{pad}}[i]=\sum_{z\in L_y}DB_{\mathrm{pad}}[i\oplus z]
   -\sum_{v\in\mathcal H}DB_{\mathrm{pad}}[r\oplus x_v]
   -\sum_{v\in\mathcal L}DB_{\mathrm{pad}}[r\oplus x_v]\pmod3.$$

*Proof.* (1) $i\oplus(y\odot c(v))
=r\oplus(y\oplus(y\odot c(v)))=r\oplus(y\odot\overline{c(v)})$,
and $x_v$ vanishes where $c(v)$ is $1$, i.e. outside $S_v$.
(2) is immediate from $\varphi_y(v^*)=0$. For (3), $\varphi_y$ is
linear with trivial kernel, so $\dim L_y=d$ and
$L_y=\{0\}\sqcup\{\varphi_y(v):v\in\mathcal H\cup\mathcal L\}$,
using $w(v)\ge1$ for $v\ne0$ (Section 7). Summing
$DB_{\mathrm{pad}}[i\oplus z]$ over $z\in L_y$, isolating the
$z=0$ term, and rewriting the rest by (1) gives the identity.
$\square$

**Lemma 5.3 (a polynomial matching $(-1)^k$ on a window).** Fix
integers $0\le k_0\le k_1\le s$, put $d'=k_1-k_0$, and define in
$\mathbb F_3$
$$c_t=(-1)^{k_0}\sum_{j=t}^{d'}(-1)^{j-t}\binom{k_0+j-t-1}{j-t},
\qquad
\beta_r=\sum_{t=r}^{d'}(-1)^{t-r}\binom{s-r}{t-r}c_t,
\qquad
P(k)=\sum_{t=0}^{d'}c_t\binom{k}{t},$$
with $\binom{k_0-1}{0}=1$ and $\binom{r-1}{r}=0$ for $r\ge1$. Then
$P(k)\equiv(-1)^k\pmod3$ for $k_0\le k\le k_1$, and for any
$x^*\in\mathbb F_2^m$ of weight $s$ and any $u$,
$$P(|u\odot x^*|)\equiv\sum_{\substack{E\subseteq\mathrm{supp}(x^*)\\
|E|\le d'}}\beta_{|E|}(-1)^{\langle u,\mathbf1_E\rangle}\pmod3.$$

*Proof.* By the Chu–Vandermonde identity
$\binom{k-k_0}{j}=\sum_t\binom{k}{t}\binom{-k_0}{j-t}$ and upper
negation $\binom{-k_0}{r}=(-1)^r\binom{k_0+r-1}{r}$, exchanging the
order of summation turns $P(k)$ into
$(-1)^{k_0}\sum_{j=0}^{d'}\binom{k-k_0}{j}$. For
$q=k-k_0\in[0,d']$ the sum is $2^q\equiv(-1)^q\pmod3$, giving
$P(k)\equiv(-1)^k$. For the expansion, write
$\binom{|u\odot x^*|}{t}$ as the sum over $t$-subsets
$S\subseteq\mathrm{supp}(x^*)$ of $\prod_{j\in S}u_j$. For a bit
$u_j$, $u_j=(1-(-1)^{u_j})/2\equiv(-1)^{u_j}-1\pmod3$, so
$\prod_{j\in S}u_j\equiv\sum_{E\subseteq S}
(-1)^{|S|-|E|}(-1)^{\langle u,\mathbf1_E\rangle}$. Each
$E$ of size $r\le t$ arises from $\binom{s-r}{t-r}$ choices of $S$;
multiplying by $c_t$ and summing over $t$ gives the stated
coefficients $\beta_r$. $\square$

**Theorem 5.4 (perfect correctness).** For every $n\ge2$, $DB$ and
$i$, reconstruction returns $DB[i]$ for every choice of $r$.

*Proof.* The fallback mode is Walsh inversion. Let $m\ge32$. The
heart is $\mathsf{EvalLight}$. Fix light $v$; write $x_v=a_v\oplus
x_v^*$ as in Section 2.2, so $r\oplus x_v=(r\oplus a_v)\oplus x_v^*$
and $d'=\min(D(w(v)),s)\le D(w(v))<L_v$ by (1). Every
$E\subseteq\mathrm{supp}(x_{v,\mathrm{loc}}^*)$ with $|E|\le d'$
therefore occurs in Server 0's $(v,\mathrm{idx},b)$ sub-block.
Walsh inversion at the point $r\oplus x_v$, grouped by $b=|u|$,
gives
$$2^mDB_{\mathrm{pad}}[r\oplus x_v]
=\sum_{b=0}^m\sum_{|u|=b}(-1)^{\langle u,r\oplus a_v\rangle}
(-1)^{|u\odot x_v^*|}W[u]\pmod3,$$
using $\langle u,x_v^*\rangle\equiv|u\odot x_v^*|\pmod2$. Split
$(-1)^k=P(k)+((-1)^k-P[k])$ with $P$ from Lemma 5.3 for this $b$.
The $P$ part, by the lemma's expansion and the definition
$DB_b[z]=\sum_{|u|=b}(-1)^{\langle u,z\rangle}W[u]$, equals
$\sum_{E}\beta_{|E|}DB_b[r\oplus a_v\oplus\iota_v(\mathbf1_E)]$,
which is exactly what the scan of the sub-block accumulates. The
remainder vanishes for $k\in[k_0,k_1]$ by the lemma, so it is
supported on $\mathcal T_{v,b}(x_v^*)$, which is exactly what the
lockstep tail scan accumulates. Hence
$\mathsf{EvalLight}(v,\mathrm{tail}_v)=DB_{\mathrm{pad}}[r\oplus x_v]$.

Case A: by Lemma 5.2(2), $x_{v^*}=y$ and
$\mathrm{supp}(y)\subseteq S_{v^*}$, so the heavy section entry at
position $\pi_{v^*}(y)$ is
$DB_{\mathrm{pad}}[r\oplus\iota_{v^*}(\pi_{v^*}(y))]
=DB_{\mathrm{pad}}[r\oplus y]=DB[i]$.
Case B: $\mathsf{EvalLight}$ returns
$DB_{\mathrm{pad}}[r\oplus x_{v^*}]=DB[i]$ by Lemma 5.2(2).
Case C: Lemma 5.1 with $\Lambda=L_y$ shows $\Sigma$ equals the flat
sum in Lemma 5.2(3), since $\mathsf{NullBasis}$ enumerates
$L_y^\perp$; the heavy entries read by the client are
$DB_{\mathrm{pad}}[r\oplus x_v]$ for $v\in\mathcal H$ (as
$\iota_v(\pi_v(y\odot\overline{c(v)}))=x_v$), and
$\mathsf{EvalLight}$ supplies the light terms. Subtracting gives
$DB_{\mathrm{pad}}[i]=DB[i]$. $\square$

## 6. Privacy

**Theorem 6.1 (perfect one-server privacy).** For each server $j$,
all $DB$, and all $i,i'$,
$\mathsf{View}_j(DB,i)\equiv\mathsf{View}_j(DB,i')$.

*Proof.* Preprocessing is deterministic and independent of $i$, so
$D'_j$ is a fixed function of $(n,DB)$. Each answer algorithm is
deterministic, hence the server's entire view — stored state,
received query, every address probed, every intermediate value, the
reply length (including Server 1's case tag, which depends only on
$(n,q_1)$), and the reply bits — is a deterministic function
$\Phi_j(n,D'_j,q_j)$ of the query. But $q_0=r$ and $q_1=r\oplus i$
are both uniform on $\mathbb F_2^m$ when $r$ is, with distribution
independent of $i$. Applying the same deterministic map to
identically distributed inputs gives identical view distributions.
$\square$

## 7. Tail bound, log certificates, and the potential

**Lemma 7.1 (tail size).** For light $v$, $s=|x_v^*|$,
$D=D(w(v))$, and the tail sets of Section 2.3,
$$\sum_{b=0}^m|\mathcal T_{v,b}(x_v^*)|
\le2Y^{-D}M_1^{\,s}M_2^{\,m-s}.$$

*Proof.* If $D\ge s$ every tail set is empty (the window is
$[0,s]$). Assume $D<s$. A vector $u$ with $|u|=b$ and
$k=|u\odot x_v^*|$ has $\ell=b-k$ ones outside the support, and
there are $\binom{s}{k}\binom{m-s}{\ell}$ such vectors. Recall
$\eta=a_0/Q$ and $b_0=Q-a_0$. Consider the linear form
$E_-(k,\ell)=b_0(s-2k)+a_0(2\ell-(m-s))
=Q(s-2k)+2a_0b-a_0m$.
On the left tail $k<k_0$ we have $k_0>0$ and
$k_0\le k_0^{\mathrm{raw}}\le(Q(s-D)+2a_0b-a_0m)/(2Q)$, so
$2Qk\le Q(s-D)+2a_0b-a_0m-2Q$ and $E_-(k,\ell)>QD$; hence
$1<Y^{-D}Y^{(b_0/Q)(s-2k)}Y^{(a_0/Q)(2\ell-(m-s))}$.
On the right tail $k>k_1$ we have
$k_0=\max(0,k_0^{\mathrm{raw}})\ge k_0^{\mathrm{raw}}$, so
$k>k_0^{\mathrm{raw}}+D$ gives $-E_-(k,\ell)>QD$ and the symmetric
inequality with all signs flipped. Summing the left-tail bound over
all $(k,\ell)$ factorises:
$Y^{-D}\bigl(\sum_k\binom{s}{k}Y^{(b_0/Q)(s-2k)}\bigr)
\bigl(\sum_\ell\binom{m-s}{\ell}Y^{(a_0/Q)(2\ell-(m-s))}\bigr)
=Y^{-D}M_1^sM_2^{m-s}$,
since $\sum_k\binom{s}{k}z^{s-2k}=(z+z^{-1})^s$. The right tail is
identical under $(k,\ell)\mapsto(s-k,m-s-\ell)$. Adding both gives
the claim. $\square$

### 7.1 Exact logarithm certificates

All transcendental inequalities below are reduced to integer
comparisons. For rational $r>1$ write $z=(r-1)/(r+1)\in(0,1)$ and
$$s_K(r)=2\sum_{j=0}^{K-1}\frac{z^{2j+1}}{2j+1},\qquad
\mathrm{rem}_K(r)=\frac{2z^{2K+1}}{(2K+1)(1-z^2)},$$
so $s_K(r)<\ln r<s_K(r)+\mathrm{rem}_K(r)$ by the tail of the
$\mathrm{artanh}$ series (for $0<r<1$, apply to $1/r$ and negate).
Two base values are certified directly: $\ln(5/4)$ with $K=39$ and
$\ln(128/125)$ with $K=19$; then
$\ln2=3\ln(5/4)+\ln(128/125)$. Every other quantity $x$ in the
table is decomposed as
$\ln x=p\ln2+q\ln(5/4)+s\ln(128/125)+\ln r$ with
$r=x/(2^p(5/4)^q(128/125)^s)$ close to $1$, and $\ln r$ is bracketed
by $s_K(r)$ with the listed $K\le17$. Propagating the brackets with
worst-case signs and clearing denominators yields integers
$L_x<U_x$ with $L_x<10^{75}\ln x<U_x$. The table lists
$(p,q,s,r,K,L_x,U_x)$ for each $x$; every entry is checkable by
exact rational arithmetic from the definitions above.

| $x$ | $p$ | $q$ | $s$ | $r$ | $K$ | $L_x$ | $U_x$ |
|---|---|---|---|---|---|---|---|
| $5/4$ | 0 | 0 | 0 | $5/4$ | 39 | 223143551314209755766295090309834503374601085548007213671287872487391743768 | 223143551314209755766295090309834503374601085548007213671287872487391743769 |
| $128/125$ | 0 | 0 | 0 | $128/125$ | 19 | 23716526617316042118346850528673057951696877716233613106816392031218390664 | 23716526617316042118346850528673057951696877716233613106816392031218390665 |
| $2$ | — | — | — | $3\ln(5/4)+\ln(128/125)$ | — | 693147180559945309417232121458176568075500134360255254120680009493393621969 | 693147180559945309417232121458176568075500134360255254120680009493393621970 |
| $u_1$ | 0 | 1 | -3 | $763572125696/762939453125$ | 11 | 152822884411240693862760733898599436669221403021989378228915938304487924239 | 152822884411240693862760733898599436669221403021989378228915938304487924241 |
| $S_1$ | 0 | 2 | 1 | $15825593/16000000$ | 17 | 459043346687993544889567069121085319041388358459228163874348673250782452323 | 459043346687993544889567069121085319041388358459228163874348673250782452324 |
| $2\lambda$ | -1 | 3 | -1 | $14326455674373988646912/14233803333647993328125$ | 15 | -40944830159892186739117893052901339297383449130848208494999402674396309813 | -40944830159892186739117893052901339297383449130848208494999402674396309812 |
| $2(1-\lambda)$ | -1 | 3 | 3 | $3701208461378232921875/3731306141095819563008$ | 16 | 39334086506878624838570751805922899730167411850546589411676260424368811535 | 39334086506878624838570751805922899730167411850546589411676260424368811537 |
| $U_C$ | -1 | 3 | 1 | $10008052636007077818806985173393102971548860532009352032377263346347739/10000000000000000000000000000000000000000000000000000000000000000000000$ | 11 | 804939549926999570929644533739434011768995789886524156818403842354135839 | 804939549926999570929644533739434011768995789886524156818403842354135840 |
| $t$ | -1 | 2 | 3 | $4215844590607819981422920303178823240273731768165565660919394847546127/4194304000000000000000000000000000000000000000000000000000000000000000$ | 14 | -170587963684741775668663119276568521612958654008288498312692096027210036628 | -170587963684741775668663119276568521612958654008288498312692096027210036627 |
| $U_{t1}$ | -1 | 3 | 1 | $10059893681353506326243082601307040678487426363166840199180248513889483/10000000000000000000000000000000000000000000000000000000000000000000000$ | 15 | 5971503167775148615847001620657864951835157093424406461932647220397297291 | 5971503167775148615847001620657864951835157093424406461932647220397297292 |
| $S_2$ | 0 | 2 | -4 | $1425321261548316933166741981817027609893329771546023660932563083390816741/1421085471520200371742248535156250000000000000000000000000000000000000000$ | 13 | 354397235011898623727563526039938062696329770227047507280849168471779841086 | 354397235011898623727563526039938062696329770227047507280849168471779841087 |
| $Y$ | 3 | 1 | 1 | $1277382875394015076833254231984465834609767471374301648532754019227667/1280000000000000000000000000000000000000000000000000000000000000000000$ | 13 | 2324254897906312825014488618327450508657923404013111528349541499756858502880 | 2324254897906312825014488618327450508657923404013111528349541499756858502881 |
| $r_a^-$ | 0 | 2 | 1 | $15826863960651745187057045070394021589361203145245135235478559033542363/16000000000000000000000000000000000000000000000000000000000000000000000$ | 17 | 459123653923163833500189899568482591448663086097145169869662995142013972339 | 459123653923163833500189899568482591448663086097145169869662995142013972340 |
| $r_a^+$ | 0 | 2 | 1 | $3956715990162936296764261267598505397340300786311283808869639758385591/4000000000000000000000000000000000000000000000000000000000000000000000$ | 17 | 459123653923163833500189899568482591448663086097145169869662995142014035523 | 459123653923163833500189899568482591448663086097145169869662995142014035524 |
| $r_b^-$ | 2 | 2 | 1 | $64567832443359820692673591148692655883996505305292712691728544009154389/64000000000000000000000000000000000000000000000000000000000000000000000$ | 16 | 1865131243983148991514298718758967917209260317915966358479878504614844490735 | 1865131243983148991514298718758967917209260317915966358479878504614844490736 |
| $r_b^+$ | 2 | 2 | 1 | $6456783244335982069267359114869265588399650530529271269172854400915439/6400000000000000000000000000000000000000000000000000000000000000000000$ | 16 | 1865131243983148991514298718758967917209260317915966358479878504614844506223 | 1865131243983148991514298718758967917209260317915966358479878504614844506224 |
| $U_{M_1}$ | 2 | 2 | 2 | $6611659126359313078995489592335132493358663605113876785995454627844660817/6553600000000000000000000000000000000000000000000000000000000000000000000$ | 16 | 1888834624842677853802571038767175629556988049957412420135224678763617529676 | 1888834624842677853802571038767175629556988049957412420135224678763617529678 |
| $U_{M_2}$ | 1 | 1 | -5 | $2214523506996416970855178498689917019861464452410936170026830251461719961/2220446049250313080847263336181640625000000000000000000000000000000000000$ | 13 | 795037259360413214313093585527195006221752714015910533283069184463470041059 | 795037259360413214313093585527195006221752714015910533283069184463470041060 |
| $U_P$ | 1 | 3 | -2 | $37434045590390114575579618625724298174192310656536206334448023321565169/37252902984619140625000000000000000000000000000000000000000000000000000$ | 14 | 1319995507249134884746214916536336645285414611170351675419569865837330161585 | 1319995507249134884746214916536336645285414611170351675419569865837330161586 |
| $U_{Y1}$ | -1 | 3 | -2 | $1152325453901333739244241507527869390826520548827740091417995730601629/1164153218269348144531250000000000000000000000000000000000000000000000$ | 16 | -81361516872399854710449044822090608283060090859732862260853766788791277733 | -81361516872399854710449044822090608283060090859732862260853766788791277731 |
| $S_3$ | 2 | -2 | 5 | $723110750417358393047038541686291697112615278180592976299010392774073137/720575940379279360000000000000000000000000000000000000000000000000000000$ | 14 | 1062101474332136834714361065124384595548877551263236943035422506470128217886 | 1062101474332136834714361065124384595548877551263236943035422506470128217888 |

**Lemma 7.2 (certified inequalities).** With
$B_1=u_1^{-\tau}S_1$, $B_2=t^{-\rho_0}S_2$, $B_3=Y^{-\rho_0}S_3$:
(1) $C_{\mathrm{cov}}>1$; (2) $C_{\mathrm{cov}}<U_C$;
(3) $t^{-\rho_1}<U_{t1}$;
(4) $r_a^-<Y^{a_0/Q}<r_a^+$ and $r_b^-<Y^{b_0/Q}<r_b^+$, hence
$M_1<U_{M_1}$ and $M_2<U_{M_2}$;
(5) $U_{M_1}^{\lambda}U_{M_2}^{1-\lambda}<U_P$;
(6) $Y^{-\rho_1}<U_{Y1}$;
(7) $B_1<2^{\gamma_0}$; (8) $B_2<2^{\gamma_0}$;
(9) $B_3<2^{\gamma_0}$;
(10) $2^{1-\alpha_0}u_1^{-\tau}>2^{1/8}$.
Also $\ln2<7/10$.

*Proof.* Each item is a linear inequality in logarithms of table
entries; substituting the brackets $L_x<10^{75}\ln x<U_x$ with
worst-case signs and clearing denominators gives a positive integer
margin. We list the margins; $L_x,U_x$ refer to the table.

(1) $\ln C_{\mathrm{cov}}=\lambda\ln(2\lambda)
+(1-\lambda)\ln(2(1-\lambda))$; clearing the denominator
$910963413353471573$:
$437208730297057759L_{2\lambda}+473754683056413814L_{2(1-\lambda)}
=733270479944706678866213140838894985721095884607346383083807570656266372823529645417055423>0$.

(2) $910963413353471573L_{U_C}-(437208730297057759U_{2\lambda}
+473754683056413814U_{2(1-\lambda)})=71045858971183240063937>0$.

(3) $-\rho_1\ln t<\ln U_{t1}$ with
$\rho_1=20224127015974062/577742747182026547$:
$577742747182026547L_{U_{t1}}+20224127015974062L_t=5523088135802895241241>0$.

(4) The four bracket inequalities are
$163383180304984879L_Y-827106496941503743U_{r_a^-}=21899422286164569482900>0$,
$827106496941503743L_{r_a^+}-163383180304984879U_Y=30359484126910156526190>0$,
$663723316636518864L_Y-827106496941503743U_{r_b^-}=11022724718095045503472>0$,
$827106496941503743L_{r_b^+}-663723316636518864U_Y=1786009876721386445505>0$.
Since $M_2=Y^{a_0/Q}+Y^{-a_0/Q}<r_a^++1/r_a^-$ and exact rational
arithmetic gives
$(U_{M_2}-r_a^+)r_a^--1
=4549009633564479095726843782496489096836071797658770512378175619594643/10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>0$,
we get $M_2<U_{M_2}$; similarly
$(U_{M_1}-r_b^+)r_b^--1
=4102438280053479119495906981819763475685399141858028995242819980104813/10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>0$
gives $M_1<U_{M_1}$.

(5) $910963413353471573L_{U_P}-(437208730297057759U_{U_{M_1}}
+473754683056413814U_{U_{M_2}})=23171131168230600248763>0$.

(6) $577742747182026547L_{U_{Y1}}+20224127015974062L_Y=43024353721269776320609>0$.

(7) $\ln B_1=-\tau\ln u_1+\ln S_1<\gamma_0\ln2$. Clearing
denominators with the factor $5\cdot10^{63}$ (note
$\gamma_0\cdot5\cdot10^{63}=2905496828261038506287860395049354429553873444052996376411884689$ and
$\tau\cdot5\cdot10^{63}=1840560750000000000000000000000000000000000000000000000000000000$):
$$2905496828261038506287860395049354429553873444052996376411884689\,L_2
-\bigl(5\cdot10^{63}U_{S_1}-1840560750000000000000000000000000000000000000000000000000000000\,L_{u_1}\bigr)$$
$$=3944151220494984393521286826387135988317511060356818080450108009059115253797772033261125575983367527811511803320574463883285132641>0.$$

(8) $\ln B_2=-\rho_0\ln t+\ln S_2<\gamma_0\ln2$. Clearing
denominators with $10^{72}$:
$$581099365652207701257572079009870885910774688810599275282376937800000000\,L_2
-\bigl(10^{72}U_{S_2}
-283666859430540947668541527255710686331046803652236183056204978953092323\,L_t\bigr)$$
$$=1165512478075560325380562511093569320496777444635002279461569464156288407325504393156>0.$$

(9) $\ln B_3=-\rho_0\ln Y+\ln S_3<\gamma_0\ln2$:
$$581099365652207701257572079009870885910774688810599275282376937800000000\,L_2
-\bigl(10^{72}U_{S_3}
-283666859430540947668541527255710686331046803652236183056204978953092323\,L_Y\bigr)$$
$$=1165512465934934232948568424755265233559939678194957816610326701308308568860401390240>0.$$

(10) $(1-\alpha_0-\tfrac18)\ln2>\tau\ln u_1$, where
$1-\alpha_0-\tfrac18
=6756025373911691949697116839605164563569012447576028988704922488/(8\cdot10^{64})$:
$$6756025373911691949697116839605164563569012447576028988704922488\,L_2
-29448972000000000000000000000000000000000000000000000000000000000\,U_{u_1}$$
$$=182443095732475883561899383091936844668544606200802293911531182428350315951963871617823733910995392133059777507905573435404288933718938872>0.$$

Finally $U_2<0.7\cdot10^{75}$ from the table, so $\ln2<7/10$.
Two further exact rational checks used earlier:
$2S_2-(U_C(1+t)+U_{t1})
=54765270727429162535068771982741252715654271524977074793748215343147/50000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>0$ and
$2S_3-(U_P+U_{Y1}U_{M_2})
=1699218058039126845420510240524995160611956260882446489489570351583531/1250000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>0$. $\square$

Items (7)–(9) are where the improvement over the frontier lives:
the re-optimised parameters and regenerated table still give
strictly positive exact integer margins, as displayed in (7)–(9).

### 7.2 The three-term potential

Define, for a weight $w$,
$$\psi(w)=u_1^{-W_{\mathrm{th}}}2^{m-w}u_1^{w}
+t^{-D_0}\bigl(U_C(1+t)\bigr)^{m-w}U_{t1}^{w}
+Y^{-D_0'}U_P^{\,m-w}\bigl(U_{Y1}U_{M_2}\bigr)^{w},$$
and $\Psi(G)=\sum_{v\ne0}\psi(w(v))$ for $G=\mathsf{BuildCode}(m)$.

**Lemma 7.3.** For $m\ge32$: (i) $\Psi(G)<13\cdot2^{\alpha_0m}$;
(ii) $w(v)\ge1$ for all $v\ne0$; (iii) the three cost sums are
dominated by $\Psi(G)$:
$\sum_{v\in\mathcal H}2^{L_v}\le\Psi(G)$,
$\sum_{v\in\mathcal L}K_vB_v\le32(m+1)^{10}\Psi(G)$, and
$\sum_{v\in\mathcal L}\sum_b|\mathcal T_{v,b}(x_v^*)|
\le2Y\Psi(G)$ for every $y$ (with $x_v^*$ as in Answer$_1$).

*Proof.* (i) The tables of Section 2.1 satisfy the recurrence
$T_j[w]+T_j[w+1]=2T_{j-1}[w]$, because $a_k+b_k=2c_k$ term by term.
Fix step $j$ and average $\mathsf{Score}_j(g)$ over uniform
$g\in\mathbb F_2^d$: for each $v\ne0$, $\langle g,v\rangle$ is $0$
and $1$ equally often, so the average is
$\sum_{v\ne0}(T_j[w_v^{(j-1)}]+T_j[w_v^{(j-1)}+1])/2
=\sum_{v\ne0}T_{j-1}[w_v^{(j-1)}]
=\mathsf{Score}_{j-1}(g_{j-1})$.
The chosen minimiser therefore does no worse than the previous
step's score, and induction from
$\mathsf{Score}_0=(2^d-1)T_0[0]$ gives
$\mathsf{Score}_m(g_m)\le(2^d-1)T_0[0]$.
By construction of the prefactors,
$M_{\mathrm{int}}\psi(w)=T_m[w]$ for every $w$: for instance the
first term of $M_{\mathrm{int}}\psi(w)$ is
$U_d^{W_{\mathrm{th}}}T_n^{D_0}Y_n^{D_0'}D_{\mathrm{base}}^m
2^{m-w}u_1^w$, which equals
$\hat P_1a_1^{m-w}b_1^w$ since $a_1=2D_{\mathrm{base}}$ and
$b_1=u_1D_{\mathrm{base}}$; the other two terms match similarly.
Hence $M_{\mathrm{int}}\Psi(G)=\mathsf{Score}_m(g_m)
\le(2^d-1)T_0[0]$, and dividing by $M_{\mathrm{int}}$,
$$\Psi(G)\le(2^d-1)\Bigl[u_1^{-W_{\mathrm{th}}}S_1^m
+t^{-D_0}\Bigl(\frac{U_C(1+t)+U_{t1}}{2}\Bigr)^m
+Y^{-D_0'}\Bigl(\frac{U_P+U_{Y1}U_{M_2}}{2}\Bigr)^m\Bigr].$$
Now $W_{\mathrm{th}}>\tau m-1$ gives
$u_1^{-W_{\mathrm{th}}}<u_1\cdot u_1^{-\tau m}$;
$D_0<\rho_0m+1$ and $t<1$ give $t^{-D_0}<t^{-1}t^{-\rho_0m}$;
$D_0'>\rho_0m-1$ gives $Y^{-D_0'}<Y\cdot Y^{-\rho_0m}$. Using
Lemma 7.2(7)–(9) and the two exact checks after it,
$$\Psi(G)<2^d\bigl(u_1+t^{-1}+Y\bigr)2^{\gamma_0m}.$$
From the decimal values, $u_1<1.17$, $t>0.843$ so $t^{-1}<1.19$, and
$Y<10.22$, hence $u_1+t^{-1}+Y<12.58<13$, and $d\le(1-\alpha_0)m$ with
$(1-\alpha_0)+\gamma_0=\alpha_0$, so
$\Psi(G)<13\cdot2^{\alpha_0m}$.

(ii) If $w(v)=0$ for some $v\ne0$, the first term of $\psi(0)$
alone gives
$\Psi(G)\ge u_1^{-W_{\mathrm{th}}}2^m\ge(2u_1^{-\tau})^m$, using
$W_{\mathrm{th}}\le\tau m$. Combined with (i),
$(2^{1-\alpha_0}u_1^{-\tau})^m<13$. But Lemma 7.2(10) says the base
exceeds $2^{1/8}$, so the left side exceeds $2^{m/8}\ge2^4=16$ for
$m\ge32$: contradiction.

(iii) Term by term. Heavy $v$: $w\ge W_{\mathrm{th}}$, so the first
term of $\psi(w)$ is $2^{m-w}u_1^{w-W_{\mathrm{th}}}\ge2^{L_v}$.
Light $v$, Server 0: $B_v=\sum_{r\le D(w)}\binom{L_v}{r}
\le t^{-D(w)}(1+t)^{L_v}$, because
$\sum_r\binom{L_v}{r}t^r=(1+t)^{L_v}$ and $t^r\ge t^{D(w)}$ for
$r\le D(w)$ as $t<1$. Also $D(w)\le D_0+\rho_1w$, so
$t^{-D(w)}\le t^{-D_0}(t^{-\rho_1})^w<t^{-D_0}U_{t1}^w$ by
Lemma 7.2(3), and Proposition 4.1 with Lemma 7.2(2) gives
$K_v\le32(m+1)^{10}U_C^{L_v}$. Multiplying,
$K_vB_v<32(m+1)^{10}$ times the second term of $\psi(w)$.
Light $v$, Server 1: by Lemma 7.1 the tail total is at most
$2Y^{-D(w)}M_1^sM_2^{m-s}$ with $s\le\lambda L_v$. Since
$D(w)>\rho_0m+\rho_1w-1\ge D_0'+\rho_1w-1$,
$Y^{-D(w)}<Y\cdot Y^{-D_0'}(Y^{-\rho_1})^w
<Y\cdot Y^{-D_0'}U_{Y1}^w$ by Lemma 7.2(6). Since $M_1>M_2>0$
(because $1-\eta>\eta$ and $Y>1$) and $s\le\lambda L_v$,
$M_1^sM_2^{m-s}=M_2^{L_v+w}(M_1/M_2)^s
\le(M_1^\lambda M_2^{1-\lambda})^{L_v}M_2^w
<U_P^{L_v}U_{M_2}^w$ by Lemma 7.2(4)–(5). Multiplying, the tail
total is $<2Y$ times the third term of $\psi(w)$. Summing over
$v$ in each class gives the three dominations. $\square$

## 8. Absorbing polynomial factors

**Lemma 8.1.** Let $\delta=\alpha-\alpha_0=10^{-64}$. For
every fixed integer $p\ge0$ there is a constant $C_p$ with
$m^p2^{\alpha_0m}\le C_pn^\alpha$ for all $n\ge2$.

*Proof.* For $x=(\delta\ln2)m>0$,
$2^{\delta m}=e^x>x^{p+1}/(p+1)!$, so
$m^p\le(p+1)!(\delta\ln2)^{-(p+1)}2^{\delta m}$. Since
$2^m<2n$, $m^p2^{\alpha_0m}<C_pn^\alpha$ with
$C_p=2^\alpha(p+1)!/(\delta\ln2)^{p+1}$. $\square$

The constant is enormous but fixed; only the growth index matters.

## 9. Bit-RAM accounting

All counts charge every bit read or written, $O(m)$-bit address
arithmetic, counters, and transient memory, per `rules.md`. For
$m\le31$ everything is $O(1)$; assume $m\ge32$.

**Storage $S$.** $|D'_0|=(2m+3)2^m$ and $|D'_1|=2\cdot2^m$ bits, no
other persistent data (public objects are recomputed from $m$).
Thus $S(n)=(2m+3)2^m=O(n\log_2n)$, total $(2m+5)2^m$, admission
pair $(1,1)\le(1,2)$.

**Preprocessing $P$.** Padding costs $O(m2^m)$. One
$\mathsf{FWHT}_{\mathbb F_3}$ has $m$ stages of $2^{m-1}$ butterfly
pairs, each with $O(m)$ addressing: $O(m^22^m)$. Building the
$m+1$ filtered tables costs $O(m^2\log m\cdot2^m)$ to compute
weights and copy, plus $(m+1)$ transforms at $O(m^22^m)$ each:
$O(m^32^m)$ in total. Hence $P(n)=O(n(\log_2n)^3)$, index
$1\le3$.

**Probes $T$.** Server 0 reads one bit per heavy entry and two bits
per light entry:
$T_0=\sum_{\mathcal H}2^{L_v}
+\sum_{\mathcal L}2K_v(m+1)B_v
\le(1+64(m+1)^{11})\Psi(G)=O(m^{11}2^{\alpha_0m})$
by Lemma 7.3. Server 1 reads at most the Case C amount:
$T_1\le2\cdot2^{m-d}
+2\sum_{\mathcal L}\sum_b|\mathcal T_{v,b}|
<(4+52Y)2^{\alpha_0m}$, using $m-d=\lceil\alpha_0m\rceil$ up to the
floor in $d$ (in any case $2^{m-d}\le2\cdot2^{\alpha_0m}$) and
Lemma 7.3. So $T(n)=O(m^{11}2^{\alpha_0m})=O(n^\alpha)$ by
Lemma 8.1.

**Communication $C$.** Queries are $2m$ bits; $|a_0|=T_0$ bits
exactly; $|a_1|=2+T_1'$ bits where $T_1'$ is the case-dependent
probe count, at most $T_1$. Hence $C(n)=O(n^\alpha)$.

**Online server work $U$ (scored).** Four parts.

1. *Public objects.* Computing $m,d,W_{\mathrm{th}},D_0,D_0'$ is
   $O(m^2)$. In $\mathsf{BuildCode}$, each $a_k,b_k,c_k$ has
   $O(1)$ bits (under $230$), each $\hat P_k$ has $O(m)$ bits, so
   each $T_j[w]$ and $\mathsf{Score}_j(g)$ has $O(m)$ bits.
   Building all tables costs a polynomial $O(m^6)$; scoring all $2^d$
   candidates against all $2^d-1$ vectors $v$, per row, costs
   $O(m\log m\cdot2^{2d})$, hence
   $O(m^2\log m\cdot2^{2d})$ overall. Since
   $2d\le2(1-\alpha_0)m<0.42m<\alpha_0m$, this is
   $o(2^{\alpha_0m})$. Partitioning into $\mathcal H,\mathcal L$
   costs $O(m^22^d)$. Building $\mathcal C(\ell)$ for
   $\ell\le\lceil m/5\rceil$ by the greedy rule costs
   $\sum_\ell O(\ell2^{3\ell})=O(m2^{0.6m})=o(2^{\alpha_0m})$
   (each of at most $2^\ell$ rounds scans $2^\ell$ centres against
   $2^\ell$ points, with $O(\ell)$-bit addresses). Both servers pay
   this; it is absorbed.
2. *Server 0 output.* Heavy entries cost $O(m\log m)$ each
   (coordinate scatter through $S_v$ plus reply cursor), totalling
   $O(m\log m\cdot2^{\alpha_0m})$. Light entries cost $O(m^2)$ each
   ($\mathsf{NextSubset}$ step, embedding $\iota_v$, XOR, $O(m)$-bit
   table address and reply cursor) over
   $\sum_{\mathcal L}K_v(m+1)B_v$ entries, totalling
   $O(m^{13}2^{\alpha_0m})$ by Lemma 7.3.
3. *Server 1 output.* Case tests cost $O(m2^d)$. Folding costs
   $O(m2^{m/5})$ per light $v$ (scanning centres block by block),
   totalling $O(m2^{d+m/5})=O(m2^{0.41m})=o(2^{\alpha_0m})$.
   Output-sensitive tail enumeration costs $O(m^4)$ setup per $v$
   and $O(m^2)$ per emitted tail element, totalling
   $O(m^42^d+m^22^{\alpha_0m})$. $\mathsf{NullBasis}$ is Gaussian
   elimination on a $d\times m$ binary matrix:
   $O(d^2m\log m)$. Reading the $2^{m-d}$ nullspace-slice entries
   costs $O(m^2\log m\cdot2^{\alpha_0m})$.
4. Summing, $U(n)=O(m^{13}2^{\alpha_0m})=O(n^\alpha)$ by Lemma 8.1,
   deterministically, in the worst case.

**Client work $L$.** Query generation is $O(m)$. Reconstruction
rebuilds the public objects ($o(2^{\alpha_0m})$ as above), Pascal's
triangles ($O(m^3\log m)$), and section offsets ($O(m^22^d)$).
Case A is one indexed read after $O(m^22^d)$ case testing. Case C
additionally reads the nullspace slice
($O(m^2\log m\cdot2^{\alpha_0m})$) and the heavy entries
($O(m^22^d)$). Each $\mathsf{EvalLight}$ call folds
($O(m2^{m/5})$), seeks in $a_0$ ($O(m^2)$), computes coefficients
for all $b$ ($O(m^4\log m)$), scans $B_v$ entries per $b$ at
$O(m^2)$ each ($O(m^3B_v)\le O(m^3K_vB_v)$), and scans the tail in
lockstep ($O(m^4+m^2\sum_b|\mathcal T_{v,b}|)$). Summing over the
light $v$ in Case C (one $v$ in Case B) via Lemma 7.3 gives
$L(n)=O(m^{13}2^{\alpha_0m})=O(n^\alpha)$.

This completes the proof of the main theorem: correctness
(Theorem 5.4), privacy (Theorem 6.1), and the six joint bounds
$T,C,U,L=O(n^\alpha)$, $S=O(n\log_2n)$, $P=O(n(\log_2n)^3)$, in the
order $T,S,C,P,U,L$ of `bounds.json`, with
`constant_probe_bound = null` and scored index
$\alpha=790549682826103850628786039504935442955387344405299637641188469/
1000000000000000000000000000000000000000000000000000000000000000\le9/10$. $\square$
