# Two-server PIR with hidden-label interpolation: total online server work $O(n^{24357/31250})$ with $O(n\log^2 n)$ storage

This file is the complete, self-contained construction and proof for the claims in
`submission.json` and `bounds.json`. All six claims concern the single scheme
$\Pi_n$ defined in Sections 3–9, with the single parameter choice of Section 2.

## 0. Main theorem

Put $\alpha=24357/31250=0.779424$, $\eta=10^{-7}$ and
$\delta_c=1-\alpha+\eta=2205761/10^{7}$ (exact rationals).

**Theorem.** For every integer $n\ge1$ (in particular every $n\ge2$) the protocol
$\Pi_n$ below is a uniform, single-round, stateless-client, two-server PIR with
preprocessing for $n$-bit databases. Its preprocessing is deterministic, servers use no
randomness, and the client uses only independent fair coins. It has

* **perfect correctness**: for every database $DB\in\{0,1\}^n$, every index and every
  outcome of the client's coins, the output equals the requested bit;
* **perfect one-server view privacy**: for each server, its complete view has the same
  distribution for every requested index;

and, for this same scheme and parameter choice, the following worst-case bounds
(over all databases, indices and coin outcomes) hold jointly:

| Resource | Bound |
|---|---|
| $T$: bit probes of both servers into persistent memory per query | $O(n^{\alpha})$ |
| $S$: persistent bits on one server | $O(n\log^2 n)$; server one $<16m^2n$, server two $<32mn$, with $m\le 2\log_2 n+8$; total $<16m^2n+32mn$ |
| $C$: bits in both queries and both replies | $O(n^{\alpha})$; the two queries have $O(\log^2 n)$ bits |
| $P$: bit operations of both servers' preprocessing | $O(n\log^4 n)$ |
| $U$: bit operations of both servers online, per query | $O(n^{\alpha})$ |
| $L$: client bit operations per query | $O(n^{\alpha})$ |

The bound on $U$ is a pure power: no logarithmic or $n^{o(1)}$ factor is hidden.
The hidden constants are fixed but astronomically large (Section 13).

## 1. Conventions

* Vectors are over $\mathbb F_2$ and $+$ on them is coordinatewise XOR. $|v|$ is the
  Hamming weight, $\operatorname{supp}(v)$ the support, and for a coordinate set $J$,
  $|v|_J=|\operatorname{supp}(v)\cap J|$. $\mathbf 1_T$ is the indicator vector of a
  coordinate set $T$, $\mathbb 1$ the all-ones vector, $\odot$ the coordinatewise product.
  $G_j$ denotes row $j$ of a matrix $G$.
* For $a\in\mathbb F_2^{2h}$ write $\operatorname{ones}(a)=\operatorname{supp}(a)$. For a
  matrix $X$ with $2h$ rows, $X_{\operatorname{ones}(a)}$ is the submatrix of the rows
  indexed by $\operatorname{ones}(a)$ in increasing order, and $v_{\operatorname{ones}(a)}$
  the corresponding restriction of a vector.
* $\mathbb F_3=\{0,1,2\}$ is encoded in two bits ($0\mapsto00$, $1\mapsto01$, $2\mapsto10$); each
  field operation costs $O(1)$ bit operations. In $\mathbb F_3$, $2=-1$, so $2^{-k}=(-1)^k$ is invertible for every $k$.
* For $w,p$ of equal length, $\chi_w(p)=(-1)^{w\cdot p}\in\mathbb F_3$. Pairing the two
  values of a coordinate on which $p\ne0$ gives
  $\sum_{w\in\mathbb F_2^k}\chi_w(p)=2^k[p=0]$. Hence for $g:\mathbb F_2^k\to\mathbb F_3$
  with $\hat g(w)=\sum_p g(p)\chi_w(p)$ we have the exact inversion
  $g(p)=2^{-k}\sum_w\hat g(w)\chi_w(p)$.
* $\binom ab$ is the integer binomial coefficient, $0$ if $b<0$ or $b>a$.
  $H_2(p)=-p\log_2p-(1-p)\log_2(1-p)$.
* **Cost model.** Uniform bit-addressed RAM with explicit binary addresses, as in the
  rules: Boolean operations on bits cost 1; arithmetic on $b$-bit integers is charged at
  its bit cost; reading a stored $w$-bit value costs $w$ bit probes and is charged in the
  work. Every address computation, counter, iterator step, exact comparison and memory
  access below is charged. $\mathrm{poly}(m)$ means $O(m^{c_0})$ for one absolute constant
  $c_0$.

## 2. Fixed constants and their inequalities

All finite decimals are exact rationals:
$$
t=.78056,\quad Y=7.648,\quad M=1.52467,\qquad
\lambda=.47348,\ R_c=.002032,\qquad \lambda_H=.45874,\ R_H=.004919,
$$
$$
(\rho_0,\theta_0)=(.34159194,\ 1.08831133),\quad
(\rho_1,\theta_1)=(.26910347,\ 1.90599672),\quad
(\rho_H,\theta_H)=(.32245056,\ 1.9352231).
$$
Put $\sigma_0=M+1/M$, $\sigma_1=Y/M+M/Y$, $\bar\theta=(\theta_0+\theta_1)/2=1.497154025$.
The three digit groups (erased suffix digits, active suffix digits, hidden label
digits) have per-digit factors

| group $j$ | $F_j$ | $E_j$ |
|---|---|---|
| $0$ (erased suffix) | $1$ | $\sigma_0$ |
| $1$ (active suffix) | $2^{R_c}(1+t)$ | $\sigma_0^{1-\lambda}\sigma_1^{\lambda}$ |
| $H$ (hidden label) | $2^{R_H}(1+t)$ | $2^{1-\lambda_H}(Y+1/Y)^{\lambda_H}$ |

**Required inequalities.**

* (I1) $0<t<1$; $Y>M^2>1$ ($M^2=2.3246186089$); $\sigma_1>\sigma_0$; $0<\lambda,\lambda_H<1/2$;
  $0<R_c,R_H<1$; $0<\rho_j<1$ and $\theta_j>1$ for $j\in\{0,1,H\}$; $\bar\theta<2$.
* (I2) $H_2(\lambda)+R_c>1$ and $H_2(\lambda_H)+R_H>1$.
* (I3) $F_j\,t^{-\rho_j}<\theta_j$ and $E_j\,Y^{-\rho_j}<\theta_j$ for $j=0,1,H$.
* (I4) $\delta_c\big(1+\tfrac12\log_2\theta_H\big)+(1-\delta_c)\log_2\bar\theta<\alpha$.

(I1) consists of direct rational comparisons; $\sigma_1>\sigma_0$ follows from the identity
$\sigma_1-\sigma_0=(Y-M^2)(Y-1)/(MY)$. Two consequences used later:
(I5) $c_1:=1+\tfrac12\log_2\theta_H-\log_2\bar\theta>0$, since $\theta_H>1$ and $\bar\theta<2$;
(I6) $\tfrac32\delta_c=0.33086415<\alpha-\eta=0.7794239$.

**Certificate for (I2)–(I4).** All arguments below are positive rationals. Their natural
logarithms were computed in two independent ways that agree: (a) enclosures with exact
rational endpoints (write $x=2^ky$ with $y\in[2/3,4/3]$, $\ln y=2\operatorname{atanh}z$ with
$z=(y-1)/(y+1)$, $|z|\le1/7$, sixty terms of $\sum_jz^{2j+1}/(2j+1)$ plus the explicit tail
bound $2|z|^{121}/(121(1-z^2))$, and $\ln2=4\operatorname{atanh}(1/7)+2\operatorname{atanh}(1/17)$),
each of width below $10^{-40}$; (b) 120-digit correctly rounded decimal arithmetic. Rounded
to 20 decimals (each entry within $5\cdot10^{-21}$ of the true value):

| $x$ | $\ln x$ | $x$ | $\ln x$ |
|---|---|---|---|
| $2$ | $0.69314718055994530942$ | $\theta_0$ | $0.08462725639802245935$ |
| $t$ | $-0.24774366818244245737$ | $\theta_1$ | $0.64500508434910257910$ |
| $1+t$ | $0.57692792156724309592$ | $\theta_H$ | $0.66022261699316144412$ |
| $Y$ | $2.03444417574910016200$ | $\bar\theta=\frac{59886161}{40000000}$ | $0.40356598925632615158$ |
| $M$ | $0.42177799320031281979$ | $\lambda$ | $-0.74764560589644419782$ |
| $\sigma_0=\frac{33246186089}{15246700000}$ | $0.77957697023826182306$ | $1-\lambda$ | $-0.64146596142493008277$ |
| $\sigma_1=\frac{608165226089}{116606761600}$ | $1.65163933654028694912$ | $\lambda_H$ | $-0.77927167821606745417$ |
| $Y+\frac1Y=\frac{929561}{119500}$ | $2.05139606031760822569$ | $1-\lambda_H$ | $-0.61385552408553465984$ |

*(I3).* The six margins $\ln(\theta_j/(F_jt^{-\rho_j}))$ and $\ln(\theta_j/(E_jY^{-\rho_j}))$ are the
following linear combinations (rational coefficients of absolute sum at most $4$, so the
table changes each value by less than $10^{-19}$); each is positive:

| Line | Linear combination of the table | Value |
|---|---|---|
| $j=0$, $F$ | $\ln\theta_0+\rho_0\ln t$ | $1.61608656664\times10^{-8}$ |
| $j=0$, $E$ | $\ln\theta_0-\ln\sigma_0+\rho_0\ln Y$ | $1.89755967139\times10^{-8}$ |
| $j=1$, $F$ | $\ln\theta_1-R_c\ln2-\ln(1+t)+\rho_1\ln t$ | $6.93253781596\times10^{-9}$ |
| $j=1$, $E$ | $\ln\theta_1-(1-\lambda)\ln\sigma_0-\lambda\ln\sigma_1+\rho_1\ln Y$ | $1.21295306023\times10^{-8}$ |
| $j=H$, $F$ | $\ln\theta_H-R_H\ln2-\ln(1+t)+\rho_H\ln t$ | $1.99028612247\times10^{-8}$ |
| $j=H$, $E$ | $\ln\theta_H-(1-\lambda_H)\ln2-\lambda_H\ln(Y+1/Y)+\rho_H\ln Y$ | $9.09222161522\times10^{-9}$ |

*(I4).* $\log_2\theta_H=\ln\theta_H/\ln2=0.95249989541876747657$ and
$\log_2\bar\theta=\ln\bar\theta/\ln2=0.58222265137155042441$, so the left side is
$\delta_c(1+\frac12\log_2\theta_H)+(1-\delta_c)\log_2\bar\theta=0.77942370569129397923$ and
$\alpha-\text{LHS}=2.94308706021\times10^{-7}$ (table error below $10^{-18}$). Also
$c_1=0.894027296338$.

*(I2).* For $0<x<1/2$ and $y=2x$, expanding $(1+y)\ln(1+y)+(1-y)\ln(1-y)$ gives
$$1-H_2(\tfrac12-x)=\frac1{2\ln2}\sum_{k\ge1}\frac{(2x)^{2k}}{k(2k-1)},$$
with positive terms; the terms with $k\ge4$ sum to at most $y^8/(28(1-y^2))$. For $\lambda$:
$y=663/12500$, the first three terms sum to $2.814562139044502\times10^{-3}$ and the tail is
below $2.3\times10^{-12}$, so $1-H_2(\lambda)<0.0020302774218<R_c=0.002032$ (three terms
alone give $0.0020302774201$). For $\lambda_H$: $y=2063/25000$, three terms
$6.817299780021226\times10^{-3}$, tail below $7.8\times10^{-11}$, so
$1-H_2(\lambda_H)<0.0049176423482<R_H=0.004919$ (three terms alone $0.0049176422924$). The
table gives the same values through $1+(\lambda\ln\lambda+(1-\lambda)\ln(1-\lambda))/\ln2$. The
(I2) margins are $\varepsilon=H_2(\lambda)+R_c-1>1.7225\times10^{-6}$ and
$\varepsilon_H=H_2(\lambda_H)+R_H-1>1.3576\times10^{-6}$ (bits).

The same margins were also certified with exact rational interval arithmetic without any
rounding (70-term atanh series with exact tail bounds). As $\lfloor10^{15}\times\text{margin}\rfloor$
(for (I2), of the bit margin times $\ln2$) the certified lower bounds are $1194000255$ and
$941052604$ for (I2), $16160865$, $18975596$, $6932537$, $12129530$, $19902861$, $9092221$
for the six (I3) lines in the order of the table, and $294308706$ for (I4).

**Remark (not used in any proof).** Up to $2^{o(m)}$ factors the costs below are $2^{N}$
(projection) and $2^{2h}\theta_H^h\bar\theta^N$ (corrections) with $2h\approx\delta m$,
$N\approx(1-\delta)m$, where $\delta$ is the proportion of pivot digits. Balancing the two
over $\delta$ for these prices gives the family value
$(2+\log_2\theta_H)/(4-2\log_2\bar\theta+\log_2\theta_H)=0.7794237974\ldots$; the margin $\eta$ in
$\delta_c$ makes every cost a constant fraction of $m$ below $\alpha m$. The same computation
shows that $\alpha=0.779424$ is the least multiple of $10^{-6}$ satisfying (I4) with this
$\eta$ ($0.779423$ fails). Neither fact is used below; only (I1)–(I6) are.

## 3. Sizes depending on $n$

Let $m$ be the least nonnegative integer with $2^m\ge4(m+1)n$. Put
$$h=\lfloor\delta_cm/2\rfloor,\qquad N=m-2h .$$

* (P1) $m\ge1$ and $2^m\ge n$, so $m\ge\log_2 n$.
* (P2) $2^m<8mn$: by minimality $2^{m-1}<4mn$.
* (P3) $m\le2\lceil\log_2n\rceil+6\le2\log_2n+8$: with $a=\lceil\log_2n\rceil$,
  $2^{2a+6}\ge64\cdot2^a n\ge4(2a+7)n$ because $16\cdot2^a\ge2a+7$ for $a\ge0$.
* (P4) $\delta_cm-2<2h\le\delta_cm$, hence $N<(1-\delta_c)m+2=(\alpha-\eta)m+2$.
* (P5) $2^m/(4(m+1))$ increases with $m\ge1$, so $m$ is nondecreasing in $n$, and
  $h\ge1\iff m\ge10\iff n\ge13$. If $h\ge1$ then $N\ge(1-\delta_c)m>0$.

**Fallback ($n\le12$, i.e. $h=0$).** Server one stores $DB$, server two stores nothing.
Both queries are empty strings. Server one replies with all $n$ bits; server two replies
with the empty string. The client outputs the requested bit. Correctness and privacy are
immediate (fixed queries, deterministic servers); all costs are $O(1)$. From now on
$h\ge1$.

## 4. Public objects (functions of $n$ only)

### 4.1 The matrix $R$ and the label set $\mathcal Q$

**Lemma 1.** There is a deterministic procedure, using $2^{3h}\mathrm{poly}(m)$ bit
operations, that outputs $R\in\mathbb F_2^{2h\times h}$ such that
$$\mathcal Q=\{a\in\mathbb F_2^{2h}:\ |a|=h,\ R_{\operatorname{ones}(a)}\text{ invertible}\}$$
has $|\mathcal Q|\ge\binom{2h}{h}/4$.

*Procedure.* Choose the rows $r_1,\dots,r_{2h}\in\mathbb F_2^h$ of $R$ one at a time, in
order. After $r_1,\dots,r_\tau$ are fixed, for every $a$ with $|a|=h$ let
$k_\tau(a)=|\operatorname{ones}(a)\cap\{1,\dots,\tau\}|$ and set $\pi_\tau(a)=0$ if the fixed
rows $\{r_j:j\in\operatorname{ones}(a),j\le\tau\}$ are linearly dependent, and
$\pi_\tau(a)=\prod_{l=1}^{h-k_\tau(a)}(1-2^{-l})$ otherwise. Put
$\Phi_\tau=\sum_{|a|=h}\pi_\tau(a)$. Choose $r_{\tau+1}$ as the **smallest** vector (read
as a binary integer) among the $2^h$ candidates that **maximises** $\Phi_{\tau+1}$. This
tie rule makes $R$ a deterministic function of $h$, hence of $n$.

*Proof.* If the remaining rows were independent and uniform, $\pi_\tau(a)$ would be the
conditional probability that $R_{\operatorname{ones}(a)}$ is invertible: $k$ independent
fixed rows extend to a basis of $\mathbb F_2^h$ by $h-k$ uniform rows with probability
$\prod_{i=k}^{h-1}(1-2^{i-h})=\prod_{l=1}^{h-k}(1-2^{-l})$, and dependent fixed rows give
probability $0$. So $\Phi_\tau$ is the conditional expectation of $|\mathcal Q|$, and
$\Phi_\tau$ is the average of $\Phi_{\tau+1}$ over the $2^h$ choices of $r_{\tau+1}$; the
maximising choice gives $\Phi_{\tau+1}\ge\Phi_\tau$. At the end $|\mathcal Q|=\Phi_{2h}\ge
\Phi_0=\binom{2h}h p_h$ with $p_h=\prod_{l=1}^h(1-2^{-l})$. Now $p_1=1/2$ and for $h\ge2$,
$p_h\ge\frac12\cdot\frac34\big(1-\sum_{l\ge3}2^{-l}\big)=\frac9{32}$, so $p_h\ge1/4$. The
values $\pi_\tau(a)$ are dyadic rationals with $O(h^2)$-bit numerators and denominators,
so all comparisons are exact. Work: $2h$ steps, $2^h$ candidates, at most $4^h$ labels,
$\mathrm{poly}(h)$ per label (rank test by elimination, dyadic addition):
$2^{3h}\mathrm{poly}(m)$. $\square$

Since $|\mathcal Q|\ge1$, $R$ has rank $h$. Let $Z\in\mathbb F_2^{2h\times h}$ consist of the
standard basis vectors $e_1,\dots,e_{2h}$, scanned in increasing order, each appended when
it is not in the span of the columns of $R$ and of those already appended. Then $[Z\mid R]$
is invertible, and every $q\in\mathbb F_2^{2h}$ is uniquely $q=Zq_0+Rq_1$
($q_0,q_1\in\mathbb F_2^h$). Cost $\mathrm{poly}(m)$.

For $a\in\mathcal Q$ define the $h\times2h$ matrix
$T_a(v)=(R_{\operatorname{ones}(a)})^{-1}v_{\operatorname{ones}(a)}$.

**Lemma 2.** For $a\in\mathcal Q$: (i) $T_aR=I_h$; (ii) $T_av=0\iff v_{\operatorname{ones}(a)}=0$;
(iii) for $b$ with $|b|=h$, $T_a(b+a)=0\iff b=a$.

*Proof.* (i) $T_aR=(R_{\operatorname{ones}(a)})^{-1}R_{\operatorname{ones}(a)}$. (ii) The
inverse is injective. (iii) $(b+a)_{\operatorname{ones}(a)}=0$ means
$\operatorname{ones}(a)\subseteq\operatorname{supp}(b)$; both have size $h$. $\square$

### 4.2 The public erasure matrix $G$

For a binary $N\times h$ matrix $G$ and $u\in\mathbb F_2^h\setminus\{0\}$, call suffix
position $j\in[N]$ *erased* if $G_ju=1$ and *active* if $G_ju=0$. Let $\mathcal A_u$ be the
active set, $a_u=|\mathcal A_u|$, $e_u=N-a_u$, and $\Theta(u)=\theta_0^{e_u}\theta_1^{a_u}$.

**Lemma 3.** A deterministic procedure using $2^h\mathrm{poly}(m)$ bit operations outputs
$G$ with $\sum_{u\ne0}\Theta(u)\le(2^h-1)\bar\theta^N$.

*Proof.* For a uniform $G$ and fixed $u\ne0$ the bits $G_ju$ are independent and fair,
so $\mathbb E\,\Theta(u)=\bar\theta^N$. Fix the entries one at a time in row order,
choosing the value ($0$ or $1$) with the smaller conditional expectation of
$\sum_{u\ne0}\Theta(u)$, and $0$ on ties. Rows are independent, so for each $u$ the
conditional expectation of $\Theta(u)$ is the product of row factors: a row whose
unset entries all lie outside $\operatorname{supp}(u)$ has a determined bit $G_ju$ and
factor $\theta_0$ or $\theta_1$; any other row has factor $\bar\theta$. The two choices
average to the current value, so it never increases, and at the end it equals the actual
sum. Scaling by $(2\cdot10^8)^N$ makes all quantities integers of $O(m)$ bits; there are
$Nh$ steps, each evaluating two sums of $2^h-1$ products of $N$ factors. $\square$

For $u\ne0$ put
$$D_u=\big\lfloor h\rho_H+e_u\rho_0+a_u\rho_1\big\rfloor ,$$
computed exactly with integer arithmetic. Then
$h\rho_H+e_u\rho_0+a_u\rho_1-1<D_u\le h\rho_H+e_u\rho_0+a_u\rho_1$.

### 4.3 Uniform covers

Let $b_*=\max(1,\lfloor\sqrt m\rfloor)$. For a radius rate $\lambda'\in\{\lambda,\lambda_H\}$
let $j_*=\lfloor\lambda'b_*\rfloor$ and build the **block list** $\Lambda^{(\lambda')}\subseteq
\mathbb F_2^{b_*}$ greedily: repeatedly append the centre (smallest as a binary integer on
ties) whose Hamming ball of radius $j_*$ contains the most words not yet covered, until all
words are covered. For $\ell\ge0$ split coordinates $1..\ell$ in increasing order into
$\lfloor\ell/b_*\rfloor$ full blocks of $b_*$ consecutive coordinates and one final block
of the remaining $<b_*$ coordinates, and let
$\mathcal C^{(\lambda')}_\ell=(\Lambda^{(\lambda')})^{\lfloor\ell/b_*\rfloor}\times
\mathbb F_2^{\ell-b_*\lfloor\ell/b_*\rfloor}$ (product order: mixed-radix counter). For
$\zeta\in\mathbb F_2^\ell$ let $\nu^{(\lambda')}(\zeta)\in\mathcal C^{(\lambda')}_\ell$ take in
each full block the first list centre within distance $j_*$ of $\zeta$'s block, and
$\zeta$'s own final block. We write $\mathcal C_\ell=\mathcal C^{(\lambda)}_\ell$ for
suffix digits and $\mathcal C^H=\mathcal C^{(\lambda_H)}_h$ for hidden digits.

**Lemma 4.** (i) $|\zeta+\nu^{(\lambda')}(\zeta)|\le\lambda'\ell$ for every
$\zeta\in\mathbb F_2^\ell$. (ii) There is $m_1$ such that for all $m\ge m_1$ and
$0\le\ell\le m$: $|\mathcal C_\ell|\le2^{R_c\ell+\sqrt m}$ and
$|\mathcal C^H|\le2^{R_Hh+\sqrt m}$. (iii) Building both block lists costs
$2^{3\sqrt m}\mathrm{poly}(m)$; computing $\nu(\zeta)$ costs $2^{\sqrt m}\mathrm{poly}(m)$;
enumerating a product list costs $\mathrm{poly}(m)$ per element.

*Proof.* (i) Each full block contributes at most $j_*\le\lambda'b_*$, the final block $0$.
(ii) Let $V_*$ be the size of a radius-$j_*$ ball in $\mathbb F_2^{b_*}$. Each uncovered word
lies in $V_*$ balls, so some centre covers at least a $V_*/2^{b_*}$ fraction of the
uncovered words; after $r$ steps at most $2^{b_*}e^{-rV_*/2^{b_*}}$ remain, which is $<1$
for $r=\lceil(b_*+1)2^{b_*}/V_*\rceil$. The binomial distribution with success
probability $j_*/b_*$ has its largest term at $j_*$, so
$V_*\ge\binom{b_*}{j_*}\ge2^{b_*H_2(j_*/b_*)}/(b_*+1)$. Hence
$|\Lambda^{(\lambda')}|\le(b_*+1)^22^{b_*(1-H_2(j_*/b_*))}+1$. Let $R'=R_c$, $\varepsilon'=\varepsilon$
for $\lambda'=\lambda$ and $R'=R_H$, $\varepsilon'=\varepsilon_H$ for $\lambda'=\lambda_H$, so
$1-H_2(\lambda')=R'-\varepsilon'$ with $\varepsilon'>0$ by (I2). If $b_*\ge2/\lambda'$ then
$j_*\ge\lambda'b_*-1\ge\lambda'b_*/2$, so $j_*/b_*\in[\lambda'/2,\lambda']$. On $[\lambda'/2,1/2]$ the
derivative $H_2'(p)=\log_2((1-p)/p)$ lies in $[0,\log_2(2/\lambda')]$, and
$\lambda'-j_*/b_*<1/b_*$; hence $b_*(1-H_2(j_*/b_*))\le b_*(R'-\varepsilon')+\log_2(2/\lambda')$ and
$$|\Lambda^{(\lambda')}|\le2^{R'b_*}\Big[\tfrac2{\lambda'}(b_*+1)^22^{-\varepsilon'b_*}+2^{-R'b_*}\Big].$$
If moreover $2^{\varepsilon'b_*}\ge(4/\lambda')(b_*+1)^2$, the first summand is at most $1/2$, and
$2^{R'b_*}\ge2^{\varepsilon'b_*}\ge2$ (as $\varepsilon'\le R'$) makes the second at most $1/2$; so
$|\Lambda^{(\lambda')}|\le2^{R'b_*}$. Both conditions hold for all sufficiently large $b_*$
(exponential against polynomial growth), and $b_*=\lfloor\sqrt m\rfloor$ is nondecreasing, which
defines $m_1$. Then $|\mathcal C^{(\lambda')}_\ell|\le2^{R'b_*\lfloor\ell/b_*\rfloor}2^{b_*}\le2^{R'\ell+\sqrt m}$,
since the final block contributes at most $2^{b_*}\le2^{\sqrt m}$. (iii) At most $2^{b_*}$ greedy
steps, each scanning $2^{b_*}\times2^{b_*}$ pairs. $\square$

### 4.4 Uniformity

Every public object — $m,h,N$ (Section 3), $R$, $Z$, $\mathcal Q$ and the maps $T_a$ (4.1), $G$
and the degrees $D_u$ (4.2), the block lists and product covers (4.3), the label order
(Section 5), the key order and all enumeration orders (Section 8) — is a deterministic
function of $n$ alone, produced by the explicit procedures above with the stated tie rules.
No advice string, lookup table or other precomputed data is assumed: each party recomputes
the objects it needs during every query, at the costs charged in Section 13 (and in Section
6 for the servers' setup). The persistent state of the servers is exactly the tables of
Section 6.

## 5. Encoding the database

A label is $(q,p)\in\mathbb F_2^{2h}\times\mathbb F_2^N$ ($m$ bits: $2h$ pivot digits, $N$
suffix digits). Order $\mathcal Q$ increasingly as binary integers, reading the first pivot
digit as the most significant bit. For a database index $\iota\in\{1,\dots,n\}$ let
$s=\iota-1$; its label $(i,x)$ has $i$ = the $(\lfloor s/2^N\rfloor+1)$-th element of $\mathcal Q$
and $x=(x_1,\dots,x_N)$ = the $N$-bit binary expansion of $s\bmod2^N$, most significant bit
first ($x_1$). Define $f:\mathbb F_2^{2h}\times\mathbb F_2^N\to\{0,1\}\subset\mathbb F_3$ by
$$f(q,p)=\begin{cases}DB[\iota]&\text{if }(q,p)\text{ is the label of }\iota\in\{1,\dots,n\},\\
0&\text{otherwise (all other labels, including every }q\notin\mathcal Q).\end{cases}$$

**Lemma 5 (capacity).** $|\mathcal Q|\,2^N\ge n$, so every index has a label, labels are
distinct, and $f(i,x)=DB[\iota]$ with $i\in\mathcal Q$.

*Proof.* $\binom{2h}h$ is the largest of $2h+1$ binomial coefficients summing to $4^h$, so
by Lemma 1, $|\mathcal Q|2^N\ge4^h2^N/(4(2h+1))\ge2^m/(4(m+1))\ge n$. $\square$

## 6. Preprocessing (deterministic)

Let $H_q(w)=\sum_{p\in\mathbb F_2^N}f(q,p)\chi_w(p)$ for $q\in\mathbb F_2^{2h}$,
$w\in\mathbb F_2^N$ (transient). The persistent tables are:

* **Server one:** for $b=0,\dots,N$,
  $\ \mathsf T_b(q,p)=\sum_{w:\,|w|=b}H_q(w)\chi_w(p)$, $(q,p)\in\mathbb F_2^{2h}\times\mathbb F_2^N$.
* **Server two:** $\mathsf W(a,w)=\sum_{q\in\mathbb F_2^{2h}}H_q(w)\chi_q(a)$ for
  $a\in\mathbb F_2^{2h}$, and
  $\mathsf F(q_0,\beta,w)=\sum_{q_1\in\mathbb F_2^h}H_{Zq_0+Rq_1}(w)\chi_\beta(q_1)$ for
  $q_0,\beta\in\mathbb F_2^h$.

Each table is an array of $2^m$ entries of $\mathbb F_3$ (two bits each) indexed by the
$m$-bit concatenation of its arguments. Nothing else persists (the input $n$ is given to
every algorithm; all public objects of Section 4 are recomputed when needed). The input
database is discarded.

*Computation.* Compute $R,Z$ and enumerate $\mathcal Q$ ($2^{3h}\mathrm{poly}(m)$); fill an
array with $f$ by one lexicographic scan ($O(m2^m)$). Obtain $H$ by the in-place butterfly
on the $N$ suffix coordinates (replace each pair of values differing in one coordinate by
their sum and difference): $N$ stages of $2^{m-1}$ butterflies with $O(m)$-bit address
arithmetic, $O(m^22^m)$ bit operations. $\mathsf W$: the butterfly of $H$ on the $2h$ pivot
coordinates, $O(m^22^m)$. For each $b$: copy $H$, zero the entries with $|w|\ne b$
($O(m)$ per entry), apply the suffix butterfly: $O(m^22^m)$ each, $O(m^32^m)$ in total.
$\mathsf F$: for each $(q_0,q_1)$ compute $Zq_0+Rq_1$ ($O(m^2)$) and copy the $2^N$ values
$H_{Zq_0+Rq_1}(\cdot)$ to position $(q_0,q_1,\cdot)$, then apply the butterfly on the $h$
coordinates $q_1$: $O(m^22^m+4^hm^2)$. Expanding the products of butterflies gives
exactly the displayed sums. Total for both servers, using (P2) and (P3):
$$P(n)=O(m^32^m)+2^{3h}\mathrm{poly}(m)=O(m^4n)+O(n^{0.34})=O(n\log^4n).$$

## 7. Query generation

On input $(n,\iota)$ the client computes $R,Z,\mathcal Q,G$, the label $(i,x)$ of $\iota$ and
$T_i$ (defined in Section 4.1; $i\in\mathcal Q$ by Lemma 5). It samples independent uniform
$A\in\mathbb F_2^{N\times2h}$, $B\in\mathbb F_2^{N\times h}$, $c\in\mathbb F_2^N$ and a uniform
affine map $\mu_1:\mathbb F_2^h\times\mathbb F_2^h\to\mathbb F_2^h$,
$\mu_1(q_0,u)=K_1q_0+K_2u+k_3$ (uniform $K_1,K_2\in\mathbb F_2^{h\times h}$,
$k_3\in\mathbb F_2^h$). It computes
$$y=x+Ai+c,\qquad D_0=B+\operatorname{diag}(y)G,\qquad L=A+D_0T_i,$$
$$\mu_*(q_0,u)=u+T_i(Zq_0+i)\ \ \text{(affine)},\qquad \mu_2=\mu_1+\mu_* .$$
It sends $Q_1=(A,B,c,\mu_1)$ to server one and $Q_2=(L,D_0,y,\mu_2)$ to server two (affine
maps as their matrices and constant vectors), and keeps everything as its state for this
query only. $\mathrm{Aff}$ denotes the set of all affine maps
$\mathbb F_2^h\times\mathbb F_2^h\to\mathbb F_2^h$ ($2h^2+h$ bits each); $\mu_*\in\mathrm{Aff}$
because $\mu_*(q_0,u)=(T_iZ)q_0+u+T_ii$. Each query has $3Nh+N+2h^2+h=O(m^2)=O(\log^2n)$ bits.

Both servers use the **slope** $\Delta\in\mathbb F_2^{N\times h}$: server one computes
$\Delta=AR$, server two computes $\Delta=LR+D_0$; these agree (Lemma 8(ii)).

## 8. Answers

**Keys.** The key set is $\mathcal K=\{(q_0,u):q_0\in\mathbb F_2^h,\ u\in\mathbb F_2^h\setminus\{0\}\}$,
in lexicographic order; $|\mathcal K|=2^h(2^h-1)$. For a key, the **key cube** is
$\mathbb F_2^h\times\mathbb F_2^N$ with points $(q_1,p')$; its $h$ first coordinates are the
*hidden* digits. The **interpolation coordinates** of the key are
$\mathcal I_u=[h]\sqcup\mathcal A_u$ (all hidden digits and the active suffix positions),
$|\mathcal I_u|=h+a_u$. Restrictions to $\mathcal A_u$ (such as $y_{\mathcal A_u}$, $(z_0)_{\mathcal A_u}$
and $p^\circ_{\mathcal A_u}$) list the positions of $\mathcal A_u$ in increasing order, and a cover word
$w_0\in\mathcal C_{a_u}$ is placed on those positions in the same order. Define
$$\operatorname{addr}_{q_0}(q_1,p')=(Zq_0+Rq_1,\ p'+\Delta q_1)\in\mathbb F_2^{2h}\times\mathbb F_2^N .$$
Characters on the key cube are $\chi_{(\beta,w)}(q_1,p')=(-1)^{\beta\cdot q_1+w\cdot p'}$.

### 8.1 Server two

**Projection.** For each $w\in\mathbb F_2^N$ in increasing order, send $\mathsf W(L^{\mathsf T}w,w)$.

**Exceptional entries.** For each key $(q_0,u)$ in order:

1. Compute $\mathcal A_u$, $a=a_u$, $D=D_u$. Let $\zeta_H=\mu_2(q_0,u)$,
   $w_H=\nu^{(\lambda_H)}(\zeta_H)$ and $J_H=\operatorname{supp}(\zeta_H+w_H)\subseteq[h]$.
   Let $\zeta_F=y_{\mathcal A_u}\in\mathbb F_2^{a}$, $w_0=\nu^{(\lambda)}(\zeta_F)$, and
   $J_F\subseteq\mathcal A_u$ the positions where $\zeta_F+w_0$ is one. Put
   $J=J_H\sqcup J_F$ (a set of key-cube coordinates), $s_H=|J_H|$, $s_F=|J_F|$, $s=s_H+s_F$.
   By Lemma 4(i), $s_H\le\lambda_Hh$ and $s_F\le\lambda a$.
2. For $(\beta,w)\in\mathbb F_2^h\times\mathbb F_2^N$ let $k(\beta,w)=|\beta|_{J_H}+|w|_{J_F}$
   and $\Omega(\beta,w)=Y^{s-2k(\beta,w)}M^{2|w|-N}$. Call $(\beta,w)$ **exceptional** if
   $\Omega>Y^{D}$ or $\Omega^{-1}>Y^{D}$ (exact rational comparisons; $Y=956/125$,
   $M=152467/100000$).
3. Send $\mathsf F(q_0,\ \beta+\Delta^{\mathsf T}w,\ w)$ for every exceptional $(\beta,w)$, in
   this order: triples $(k_H,k_F,b)$ with $0\le k_H\le s_H$, $0\le k_F\le s_F$,
   $k_F\le b\le k_F+N-s_F$ in lexicographic order, keeping a triple iff
   $Y^{s-2(k_H+k_F)}M^{2b-N}$ fails the two-sided test; then all $\beta$ with
   $|\beta|_{J_H}=k_H$ (free outside $J_H$) and all $w$ with $|w|_{J_F}=k_F$, $|w|=b$,
   generated by standard fixed-size subset iterators in lexicographic order.

### 8.2 Server one

For each key $(q_0,u)$ in order: compute $z_0=AZq_0+Bu+c$, $\mathcal A_u$, $a=a_u$, $D=D_u$.
For each pair $(w_H,w_0)\in\mathcal C^H\times\mathcal C_{a}$ in product order, let the
**centre** be $c^\circ=(\mu_1(q_0,u)+w_H,\ p^\circ)$ where $p^\circ_j=(z_0)_j$ for
$j\notin\mathcal A_u$ and $p^\circ_{\mathcal A_u}=(z_0)_{\mathcal A_u}+w_0$. For each
$T\subseteq\mathcal I_u$ with $|T|\le D$ (by size, then lexicographically) and each
$b=0,\dots,N$, send
$$\mathsf T_b\big(\operatorname{addr}_{q_0}(c^\circ+\mathbf 1_T)\big).$$

Both servers send each entry as two bits, in the stated public order, with no headers: the
client knows both queries, hence every count and position. Each server sends one reply and
nothing else; servers use no randomness and never communicate.

## 9. Reconstruction

1. **Projection value:** $\Psi=2^{-N}\sum_{w}\mathsf W(L^{\mathsf T}w,w)\,\chi_i(L^{\mathsf T}w)\,\chi_x(w)$.
2. For each key $(q_0,u)$ the client recomputes from its state what each server computed:
   $\Delta,z_0,\mathcal A_u,D,w_H,w_0,J_H,J_F,J,s$, the exceptional list, and the centre
   $c^\circ$ belonging to server two's choice $(w_H,w_0)$. For each $b=0,\dots,N$:
   * $I_b=\{k\in\{0,\dots,s\}:\ Y^{-D}\le Y^{s-2k}M^{2b-N}\le Y^{D}\}$ and $r_b=|I_b|$.
     If $r_b\ge1$, then $I_b=\{k_b,\dots,k_b+r_b-1\}$ (Lemma 10) and the client solves over
     $\mathbb F_3$ for $\gamma_{b,0},\dots,\gamma_{b,r_b-1}$ with
     $\sum_{l<r_b}\gamma_{b,l}\binom{k_b+j}{l}=(-1)^{k_b+j}$ for $0\le j<r_b$. Put
     $\Phi_b(k)=\sum_{l<r_b}\gamma_{b,l}\binom kl$ ($\Phi_b=0$ if $r_b=0$).
   * For $T\subseteq J$ with $|T|<r_b$:
     $\kappa_{b,T}=\sum_{l=|T|}^{r_b-1}\gamma_{b,l}\,2^{-l}(-1)^{|T|}\binom{s-|T|}{l-|T|}$.
   * $X_b=2^h\sum_{T\subseteq J,\,|T|<r_b}\kappa_{b,T}\,e_{b,T}$, where $e_{b,T}$ is server
     one's entry $\mathsf T_b(\operatorname{addr}_{q_0}(c^\circ+\mathbf 1_T))$.
   * $\Upsilon_b=\sum_{(\beta,w)\text{ exceptional},\ |w|=b}\epsilon_{\beta,w}\,
     \chi_{(\beta,w)}(c^\circ)\big((-1)^{k(\beta,w)}-\Phi_b(k(\beta,w))\big)$, where
     $\epsilon_{\beta,w}$ is server two's entry for $(\beta,w)$.

   Put $v_{q_0,u}=2^{-(h+N)}\sum_{b=0}^N(X_b+\Upsilon_b)$.
3. Output $\Psi-\sum_{(q_0,u)\in\mathcal K}v_{q_0,u}\in\mathbb F_3$ (it is $0$ or $1$; Theorem A).

## 10. Perfect correctness

**Lemma 6 (projection).** $\Psi=\sum_{q\in\mathbb F_2^{2h}}f(q,\ x+L(q+i))$ for every $L$.

*Proof.* $\mathsf W(L^{\mathsf T}w,w)=\sum_q\sum_pf(q,p)\chi_w(p)\chi_q(L^{\mathsf T}w)$ and
$\chi_q(L^{\mathsf T}w)=\chi_w(Lq)$, $\chi_i(L^{\mathsf T}w)=\chi_w(Li)$. Summing over $w$,
$\sum_w\chi_w(p+Lq+Li+x)=2^N[p=x+L(q+i)]$. $\square$

**Lemma 7 (key parametrisation).** For $(q_0,u)\in\mathbb F_2^h\times\mathbb F_2^h$ let
$q(q_0,u)=Zq_0+R\mu_*(q_0,u)$. (i) This is a bijection onto $\mathbb F_2^{2h}$, with inverse
$q\mapsto(q_0,T_i(q+i))$ where $q=Zq_0+Rq_1$. (ii)
$\Psi=f(i,x)+\sum_{(q_0,u)\in\mathcal K}f\big(q(q_0,u),\ x+L(q(q_0,u)+i)\big)$.

*Proof.* (i) For $q=Zq_0+Rq_1$, Lemma 2(i) gives $T_i(q+i)=T_iZq_0+q_1+T_ii$, which equals
$u$ iff $q_1=\mu_*(q_0,u)$. (ii) Reindex Lemma 6 by (i). The terms with $u=0$ are the $q$
with $T_i(q+i)=0$, i.e. $\operatorname{ones}(i)\subseteq\operatorname{supp}(q)$ (Lemma 2(ii)).
By Lemma 2(iii) the only such $q$ of weight $h$ is $q=i$; all others have weight $>h$,
are outside $\mathcal Q$, and contribute $f=0$. The term $q=i$ contributes $f(i,x)$. $\square$

**Lemma 8 (affine identity).** Fix a key $(q_0,u)$, let $q_1^*=\mu_*(q_0,u)$ and
$q=Zq_0+Rq_1^*$. Then (i) $x+L(q+i)=z_0+\Delta q_1^*+(\mathbb 1+Gu)\odot y$, where
$z_0=AZq_0+Bu+c$ and $\Delta=AR$; (ii) $LR+D_0=AR$.

*Proof.* (i) By Lemma 7(i), $T_i(q+i)=u$, so
$L(q+i)=A(q+i)+D_0u=Aq+Ai+Bu+y\odot(Gu)$. Substitute $Aq=AZq_0+ARq_1^*$ and
$Ai=x+y+c$: $x+L(q+i)=AZq_0+Bu+c+\Delta q_1^*+y+y\odot(Gu)$. (ii)
$LR=AR+D_0T_iR=AR+D_0$ by Lemma 2(i). $\square$

So on erased positions ($G_ju=1$) the $j$-th coordinate of $x+L(q+i)-\Delta q_1^*$ is
$(z_0)_j$, known to server one; on active positions it is $(z_0)_j+y_j$, with $y$ known to
server two. The hidden digits $q_1^*=\mu_1(q_0,u)+\mu_2(q_0,u)$ are split between the two
servers.

**Lemma 9 (key-cube transform).** Fix $q_0$ and let $V(q_1,p')=f(\operatorname{addr}_{q_0}(q_1,p'))$
on the key cube, with transform $\hat V(\beta,w)=\sum_{q_1,p'}V(q_1,p')\chi_{(\beta,w)}(q_1,p')$.
(i) $\hat V(\beta,w)=\mathsf F(q_0,\ \beta+\Delta^{\mathsf T}w,\ w)$. (ii) For every point
$\xi$ of the key cube and every $b$,
$\sum_{\beta}\sum_{|w|=b}\hat V(\beta,w)\chi_{(\beta,w)}(\xi)=2^h\,\mathsf T_b(\operatorname{addr}_{q_0}(\xi))$.

*Proof.* Substituting $p=p'+\Delta q_1$ and using $\chi_w(\Delta q_1)=\chi_{\Delta^{\mathsf T}w}(q_1)$,
$\sum_{p'}V(q_1,p')\chi_w(p')=H_{Zq_0+Rq_1}(w)\chi_{\Delta^{\mathsf T}w}(q_1)$. (i) Sum against
$\chi_\beta(q_1)$ over $q_1$. (ii) Write $\xi=(\xi_1,\xi_2)$. Summing over all $\beta$ first,
$\sum_\beta\chi_\beta(q_1+\xi_1)=2^h[q_1=\xi_1]$, leaving
$2^h\sum_{|w|=b}H_{Zq_0+R\xi_1}(w)\chi_w(\Delta\xi_1)\chi_w(\xi_2)
=2^h\mathsf T_b(Zq_0+R\xi_1,\ \xi_2+\Delta\xi_1)$. $\square$

**Lemma 10 (interval and interpolation).** Fix a key and $b$. (i) $I_b$ is a set of
consecutive integers with $|I_b|\le D+1$, and $(\beta,w)$ with $|w|=b$ is non-exceptional
iff $k(\beta,w)\in I_b$. (ii) For integers $a_0\ge0$, $r\ge1$, the matrix
$\big(\binom{a_0+j}{l}\big)_{0\le j,l<r}$ has determinant $1$, so the system defining
$\gamma_{b,\cdot}$ has a unique solution over $\mathbb F_3$, and $\Phi_b(k)=(-1)^k$ for all
$k\in I_b$.

*Proof.* (i) The condition reads $-D\le s-2k+(2b-N)\log_YM\le D$ ($Y>1$), i.e. $k$ lies in
a real interval of length $D$; such an interval contains at most $D+1$ consecutive
integers. $\Omega$ depends on $(\beta,w)$ only through $(k,b)$. (ii) Vandermonde's identity
$\binom{a_0+j}l=\sum_{p}\binom jp\binom{a_0}{l-p}$ factors the matrix as
$\big(\binom jp\big)_{j,p}$ (lower triangular, unit diagonal) times
$\big(\binom{a_0}{l-p}\big)_{p,l}$ (upper triangular, unit diagonal). $\square$

**Lemma 11 (subset identity).** Let $J$ be a set of $s$ key-cube coordinates and
$k(\xi)=|\xi|_J$. For every integer $l\ge0$, in $\mathbb F_3$,
$$\binom{k(\xi)}{l}=2^{-l}\sum_{T\subseteq J,\ |T|\le l}(-1)^{|T|}\binom{s-|T|}{l-|T|}\chi_\xi(\mathbf 1_T),
\qquad \chi_\xi(\mathbf 1_T)=(-1)^{|\xi|_T}.$$

*Proof.* $\binom{k(\xi)}l=\sum_{U\subseteq J,|U|=l}\prod_{j\in U}\xi_j$ and
$2\xi_j=1-(-1)^{\xi_j}$ (integers). Expanding
$\prod_{j\in U}(1-(-1)^{\xi_j})=\sum_{T\subseteq U}(-1)^{|T|}(-1)^{|\xi|_T}$ and counting the
$\binom{s-|T|}{l-|T|}$ sets $U$ of size $l$ containing $T$ gives the identity over the
integers; reduce modulo 3. Both sides vanish for $l>s$. $\square$

**Theorem A (correctness).** For every database, index and coin outcome,
$v_{q_0,u}=f\big(q(q_0,u),\,x+L(q(q_0,u)+i)\big)$ for every key, and the output equals
$f(i,x)=DB[\iota]$.

*Proof.* Fix a key, write $q_1^*=\mu_*(q_0,u)$ and
$\xi^*=(q_1^*,\ z_0+(\mathbb 1+Gu)\odot y)$. By Lemma 8(i) and the definition of $V$,
$V(\xi^*)=f(q,\,x+L(q+i))$ with $q=q(q_0,u)$.

*The target is a short translate of server one's centre.* For server two's choice
$(w_H,w_0)$: on the hidden digits $\mu_1+w_H+\mathbf 1_{J_H}=\mu_1+w_H+(\mu_2+w_H)=q_1^*$;
on active positions $(z_0+w_0)+\mathbf 1_{J_F}=z_0+w_0+(y_{\mathcal A_u}+w_0)=z_0+y$;
on erased positions both equal $z_0$. Hence $\xi^*=c^\circ+\mathbf 1_J$, and
$\chi_{(\beta,w)}(\xi^*)=\chi_{(\beta,w)}(c^\circ)(-1)^{k(\beta,w)}$.

*Splitting.* By inversion on the key cube,
$2^{h+N}V(\xi^*)=\sum_{b=0}^N\sum_{\beta,|w|=b}\hat V(\beta,w)\chi_{(\beta,w)}(c^\circ)(-1)^{k(\beta,w)}$.
For fixed $b$ write $(-1)^k=\Phi_b(k)+((-1)^k-\Phi_b(k))$. By Lemma 10 the second term
vanishes unless $(\beta,w)$ is exceptional; by Lemma 9(i) the exceptional part is exactly
$\Upsilon_b$ (server two sent $\hat V(\beta,w)$ for every exceptional pair). For the first term, by
Lemma 11 (applied with $J$) and the definition of $\kappa_{b,T}$,
$\Phi_b(k(\beta,w))=\sum_{T\subseteq J,|T|<r_b}\kappa_{b,T}\chi_{(\beta,w)}(\mathbf 1_T)$, so by
Lemma 9(ii)
$$\sum_{\beta,|w|=b}\hat V(\beta,w)\chi_{(\beta,w)}(c^\circ)\Phi_b(k)
=\sum_{T}\kappa_{b,T}\cdot2^h\,\mathsf T_b(\operatorname{addr}_{q_0}(c^\circ+\mathbf 1_T))=X_b .$$
Every entry used was sent by server one: $c^\circ$ is the centre of
$(w_H,w_0)\in\mathcal C^H\times\mathcal C_{a_u}$, $T\subseteq J\subseteq\mathcal I_u$, and
$|T|\le r_b-1\le D$ (Lemma 10(i)). Summing over $b$ gives
$2^{h+N}V(\xi^*)=\sum_b(X_b+\Upsilon_b)$, i.e. $v_{q_0,u}=V(\xi^*)$.

Finally Lemma 7(ii) gives $\Psi-\sum_{\mathcal K}v_{q_0,u}=f(i,x)=DB[\iota]$ (Lemma 5). No
step uses a rank condition on any mask; all cases (empty $\mathcal A_u$, $D=0$, $s=0$,
empty $I_b$, empty exceptional lists, coinciding centres, labels beyond $n$) are covered by
the same identities. $\square$

## 11. Perfect one-server privacy

**Theorem B.** For each server $j$, every $n$, $DB$ and indices $\iota,\iota'$:
$\mathsf{View}_j(DB,\iota)\equiv\mathsf{View}_j(DB,\iota')$.

*Proof.* Server one's query $(A,B,c,\mu_1)$ is uniform on its set and independent of
$\iota$. For server two fix $\iota$, hence $(i,x)$, $T_i$ and $\mu_*$. The map
$(A,B,c,\mu_1)\mapsto(L,D_0,y,\mu_2)$ of Section 7 is a bijection of
$\mathbb F_2^{N\times2h}\times\mathbb F_2^{N\times h}\times\mathbb F_2^N\times\mathrm{Aff}$ onto
itself: its inverse is $\mu_1=\mu_2+\mu_*$, $A=L+D_0T_i$, $c=y+x+Ai$,
$B=D_0+\operatorname{diag}(y)G$. Hence $Q_2$ is uniform for every index (no rank condition;
zero or singular masks included). Each server's persistent state is a deterministic
function of $DB$ alone (Section 6). Given its state and its query, everything else in its
view — the public objects (functions of $n$), the slope $\Delta$, the keys, centre and cover
choices, exceptional lists and their lengths, all addresses read, values read, transient
computations and the reply — is a deterministic function of $(n,\text{state},\text{query})$;
servers use no randomness. So each complete view is a fixed function of a uniformly
distributed query and has the same law for every index. The fallback uses fixed queries.
Privacy is only against a single server; the two queries together reveal the index. $\square$

## 12. Counting lemmas

**Lemma 12 (server one, per key).** For $m\ge m_1$, server one sends at most
$m\,2^{2\sqrt m}\,\theta_H^h\,\Theta(u)$ entries for key $(q_0,u)$.

*Proof.* The count is $(N+1)\,|\mathcal C^H|\,|\mathcal C_a|\sum_{j=0}^{\min(D,h+a)}\binom{h+a}j$.
Since $0<t<1$, $\sum_{j\le D}\binom{h+a}{j}\le\sum_j\binom{h+a}jt^{j-D}=t^{-D}(1+t)^{h+a}$.
With Lemma 4(ii) and $N+1\le m$ the count is at most
$m2^{2\sqrt m}t^{-D}F_H^hF_1^aF_0^{e}$ ($F_0=1$). As $D\le h\rho_H+e\rho_0+a\rho_1$ and
$t<1$, $t^{-D}\le t^{-h\rho_H}t^{-e\rho_0}t^{-a\rho_1}$, and (I3) gives
$F_jt^{-\rho_j}<\theta_j$. $\square$

**Lemma 13 (server two, per key).** For every query, server two sends fewer than
$2Y\,\theta_H^h\,\Theta(u)$ exceptional entries for key $(q_0,u)$.

*Proof.* An exceptional pair has $\Omega/Y^D>1$ or $\Omega^{-1}/Y^D>1$, so the count is at
most $Y^{-D}\sum_{(\beta,w)}(\Omega+\Omega^{-1})$. The sum of $\Omega$ factorises over
coordinates: a hidden digit in $J_H$ gives $Y+Y^{-1}$ (after distributing $Y^{s}$), a hidden
digit outside $J_H$ gives $2$, an active digit in $J_F$ gives $Y/M+M/Y=\sigma_1$, and every
other suffix digit gives $M^{-1}+M=\sigma_0$:
$\sum\Omega=(Y+1/Y)^{s_H}2^{h-s_H}\sigma_1^{s_F}\sigma_0^{N-s_F}$. Complementing all
coordinates maps $\Omega$ to $\Omega^{-1}$, so $\sum\Omega^{-1}$ is the same. As
$Y+1/Y>2$, $\sigma_1>\sigma_0$ (I1), $s_H\le\lambda_Hh$ and $s_F\le\lambda a$, the count is at
most $2Y^{-D}E_H^hE_1^aE_0^e$. As $D>h\rho_H+e\rho_0+a\rho_1-1$, $Y^{-D}<Y\cdot
Y^{-h\rho_H-e\rho_0-a\rho_1}$, and (I3) gives $E_jY^{-\rho_j}<\theta_j$. $\square$

Summing over keys with Lemma 3 (all prices exceed 1, so $\theta_H^h\Theta(u)\ge1$):
$$\sum_{(q_0,u)\in\mathcal K}\theta_H^h\Theta(u)\le2^h\theta_H^h(2^h-1)\bar\theta^N<2^{2h}\theta_H^h\bar\theta^N .\tag{12.1}$$

## 13. Bit-operation accounting and the exponent

**Public work per query** (each of the three parties recomputes what it needs):
$m,h,N$ by testing $m=0,1,\dots$ ($\mathrm{poly}(\log n)$); $R$ (Lemma 1)
$2^{3h}\mathrm{poly}(m)$; $Z$ $\mathrm{poly}(m)$; $G$ (Lemma 3) $2^h\mathrm{poly}(m)$; the
two block lists $2^{3\sqrt m}\mathrm{poly}(m)$. The client also enumerates $\mathcal Q$ to
find $i$ ($4^h\mathrm{poly}(m)$), computes $T_i$, $L$, $\mu_*$ ($\mathrm{poly}(m)$) and draws
$O(m^2)$ fair coins.

**Server two.** Projection: per $w$, compute $L^{\mathsf T}w$ ($O(m^2)$), form the $m$-bit
address, read two bits, append: $2^N\mathrm{poly}(m)$. Per key: $\mu_2(q_0,u)$,
$\mathcal A_u$, $D_u$ ($\mathrm{poly}(m)$); two cover searches ($2^{\sqrt m}\mathrm{poly}(m)$);
$O(m^3)$ triples, each with an exact comparison of $O(m)$-bit integers
($\mathrm{poly}(m)$); per exceptional entry: iterator steps, $\beta+\Delta^{\mathsf T}w$,
address, two-bit read, append ($\mathrm{poly}(m)$).

**Server one.** Per key: $z_0,\mu_1(q_0,u),\mathcal A_u,D_u$ ($\mathrm{poly}(m)$). Per sent
entry: advance the mixed-radix centre counter, the subset iterator or $b$; form
$c^\circ+\mathbf 1_T$ and $\operatorname{addr}_{q_0}$ ($O(m^2)$); read two bits; append:
$\mathrm{poly}(m)$.

**Client.** Everything above that it recomputes, plus: per key and $b$, $I_b$ by $O(m)$
exact comparisons, an $r_b\times r_b$ elimination over $\mathbb F_3$ with Pascal-recursion
binomials ($\mathrm{poly}(m)$); $\kappa_{b,T}$ in $O(m)$ field operations for each needed
$T$ (at most as many as server one's entries for that centre and $b$); one pass over both
replies, $\mathrm{poly}(m)$ per entry; $\Psi$ in $2^N\mathrm{poly}(m)$. Client memory is
transient.

Let $E_{\rm tot}=2^N+\sum_{\mathcal K}(\#\text{entries of server one}+\#\text{exceptional entries})$
be the total number of two-bit entries sent. By Lemmas 12, 13 and (12.1), for $m\ge m_1$,
$E_{\rm tot}\le2^N+(m2^{2\sqrt m}+2Y)\,2^{2h}\theta_H^h\bar\theta^N$, and the per-key overheads
$2^{\sqrt m}\mathrm{poly}(m)\le2^{\sqrt m}\mathrm{poly}(m)\theta_H^h\Theta(u)$ sum to the same
order. Therefore $U(n)$, $L(n)$ and $C(n)$ are each at most the bound (13.1) below. The
same holds for $T(n)$, because $T(n)=2E_{\rm tot}$ (see *Probes* below). For $m\ge m_1$:
$$\mathrm{poly}(m)\,2^{3\sqrt m}\Big(2^N+2^{2h}\theta_H^h\bar\theta^N+2^{3h}\Big)\qquad(m\ge m_1). \tag{13.1}$$

**Each term is at most $4\cdot2^{(\alpha-\eta)m}$.**
(a) $2^N<4\cdot2^{(\alpha-\eta)m}$ by (P4).
(b) With $N=m-2h$, $\log_2(2^{2h}\theta_H^h\bar\theta^N)=2h\,c_1+m\log_2\bar\theta$, and
$c_1>0$ (I5), so by (P4) $2h\le\delta_cm$ gives at most
$m\big[\delta_c(1+\tfrac12\log_2\theta_H)+(1-\delta_c)\log_2\bar\theta\big]
\le(\alpha-2.9\times10^{-7})m\le(\alpha-\eta)m$ by (I4).
(c) $3h\le\tfrac32\delta_cm\le(\alpha-\eta)m$ by (I6).

**Pure power.** By (13.1) and (P2), $2^{(\alpha-\eta)m}=2^{\alpha m}2^{-\eta m}<(8mn)^\alpha2^{-\eta m}$, so
$$U(n)\le n^{\alpha}\cdot\Big[12\,\mathrm{poly}(m)\,(8m)^{\alpha}\,2^{3\sqrt m-\eta m}\Big].$$
The bracket tends to $0$ as $m\to\infty$, and $m\ge\log_2n\to\infty$ (P1); hence
$U(n)=O(n^{\alpha})$, and likewise $L,C,T=O(n^\alpha)$. The constant is fixed but huge: the
bracket drops below $1$ only for astronomically large $m$, because the margin $\eta=10^{-7}$
must absorb the $2^{3\sqrt m}\mathrm{poly}(m)$ factors. The bounds are purely asymptotic.

**Communication.** $C(n)=2(3Nh+N+2h^2+h)+2E_{\rm tot}=O(n^\alpha)$.

**Probes.** Server one reads two bits of one $\mathsf T_b$ entry per sent entry; server two
reads two bits of $\mathsf W$ or $\mathsf F$ per sent entry; there are no other reads or
writes of persistent memory online. So $T(n)=2E_{\rm tot}=O(n^\alpha)$.

**Storage.** Server one: $(N+1)2^m$ two-bit entries, $2(N+1)2^m<16m^2n$ bits (as
$N+1\le m$ and (P2)). Server two: $2\cdot2^m$ two-bit entries, $<32mn$ bits. With (P3),
$S(n)=\max\le16(2\log_2n+8)^2n=O(n\log^2n)$; total $<16m^2n+32mn$. No other
database-dependent information persists; public objects are recomputed (Section 13) and are
not stored.

**Preprocessing.** $P(n)=O(n\log^4n)$ (Section 6).

## 14. Joint bounds and admission

For the single scheme $\Pi_n$ with the constants of Section 2 and the sizes of Section 3:

| Resource | Envelope in `bounds.json` | Growth index |
|---|---|---:|
| $T$ | $n^{24357/31250}$ | $24357/31250$ |
| $S$ | $n(\log_2n)^2$ | $1$ |
| $C$ | $n^{24357/31250}$ | $24357/31250$ |
| $P$ | $n(\log_2n)^4$ | $1$ |
| $U$ | $n^{24357/31250}$ | $24357/31250$ |
| $L$ | $n^{24357/31250}$ | $24357/31250$ |

All are worst case over databases, indices and coin outcomes, for all sufficiently large
$n$; correctness and privacy hold for every $n\ge1$. Storage $(1,2)\le(1,2)$; $C,U,L$ have
$a=24357/31250<9/10$; $P$ has $a=1\le3$. For $n^a$ with $a>0$ the growth index is $a$.
Claim 4 ($U$) has index $24357/31250=0.779424$. No constant-probe milestone is claimed.

## 15. Relation to prior work and claimed novelty

**Published constructions.** The finite-difference scheme of *Two-Server Private
Information Retrieval in Sublinear Time and Quasilinear Space* (EUROCRYPT 2026, ePrint
2025/2008) stores one truth table per server and has $T=n^{H(1/4)+o(1)}$; the challenge's
reference proof gives server-work index $41/50$. *Doubly-Efficient Private Information
Retrieval from Modular Forms* (arXiv:2611.11859) reports $n+1$ stored bits per server and
$O(n^{0.82})$ probes. The present scheme uses neither polynomial evaluations nor modular
forms: its tables are Walsh transforms over $\mathbb F_3$ of a binary-labelled encoding.

**Public challenge submissions whose components are used.**
* Submission `0ccb1267` (the unchanged candidate of GitHub PR #1287): queries $x$ and
  $x+i$, server one reading raw subcubes complementary to a public binary code, and a binary
  code chosen column by column by conditional expectation so that
  $\sum_{a\ne0}2^{q-|c(a)|}\le(2^d-1)(3/2)^q$. Lemma 3 is the weighted form of this
  derandomisation (prices $\theta_0,\theta_1$ instead of $1,2$), and the erased/active split of
  the suffix plays the role of the code's ones/zeros.
* Submission `65a5ecca` (GitHub PR #1321): Walsh transforms over $\mathbb F_3$, weight-filtered
  tables $\sum_{|u|=b}\hat f(u)\chi_u$ at the first server (our $\mathsf T_b$), the flat-sum
  identity (our Lemma 6), greedy block covers, interpolation of $(-1)^k$ on an interval of
  consecutive intersection sizes by binomial coefficients modulo 3 with the subset expansion
  (our Lemmas 10–11), and exceptional ("tail") frequencies answered by the other server.
  (Remark, not used in any proof: its index is $\approx0.7905496828$, the best public value we
  know of on this track.)

**Unpublished base.** The scheme K1 (index $0.781698$, the same storage class), found by an
AI research system, introduced: data labels on a middle layer of the pivot cube, so that a
selector moving only zeros of the requested label leaves the data layer (Lemma 7(ii) is the
present form); correction keys indexed by a pivot label and a short selector; and a masked
affine function supplying erased suffix coordinates to server one (Lemma 8). Its keys were
all $(q,u)$ with $q$ on the middle layer, about $2^{3h}$ of them. The **zero-tag correction**
of a related unpublished scheme H1 hides part of the pivot label from both servers by an
affine share and interpolates over it instead of enumerating it.

**What is new here.**
1. The pivot labels are restricted to those $a$ with $R_{\operatorname{ones}(a)}$ invertible
   for a public $R$ (Lemma 1, at least a quarter of the middle layer), so that
   $T_a(q+a)$ is the selector and $T_aR=I$. Writing $q=Zq_0+Rq_1$, each key $(q_0,u)$
   determines exactly one pivot label, so only $2^h(2^h-1)$ keys remain, all valid.
2. The remaining $h$ label digits $q_1^*$ are additively shared ($\mu_1,\mu_2$) and
   interpolated jointly with the active suffix digits, at an extra cost of $\theta_H^h$ per
   key instead of a factor $2^h$ in the number of keys.
3. Server two also receives $D_0$, so both servers know the same slope $\Delta=AR$
   (Lemma 8(ii)); this makes the hidden-label translation common to both servers, and a
   single extra partial transform $\mathsf F$ at server two answers all exceptions
   (Lemma 9). Everything stays in $\mathbb F_3$ with $O(n\log^2n)$ storage.

With the fixed prices of Section 2 this gives total online server work $O(n^{0.779424})$, below
both the base K1 ($0.781698$) and the public values listed above. The claim is a new upper
bound for one explicit construction; no lower bound, optimality or practical efficiency is
claimed.
