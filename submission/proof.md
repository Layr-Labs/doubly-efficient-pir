# Telescoped Decoupled K1Z PIR with Reversed Multi-Stage $D_k$-Masked Projection Stacks at $\alpha = 15511/20000 = 0.77555$

## 0. Summary and Novelty

We construct a uniform, single-round, stateless-client, two-server information-theoretic PIR-with-preprocessing family $\{\Pi_n\}_{n \ge 2}$ over static $n$-bit databases $DB \in \{0,1\}^n$ with **perfect correctness** ($\Pr = 1$ for every $n \ge 2$, $DB$, $i \in [n]$, and randomness branch), **exact one-server view indistinguishability**, and joint worst-case bit-RAM bounds (`pir-server-work-v1`):

| Resource | Proved Envelope | Growth Index | Cap |
|---|---|---:|---|
| $T(n)$ (online data-bit probes, both servers) | $O(n^{15511/20000})$ | `15511/20000` | none |
| $S(n)$ (max persistent bits per server) | $O(n(\log_2 n)^{3/2})$ | `1/1` | $(1,2)$ |
| $C(n)$ (total communication bits) | $O(n^{15511/20000})$ | `15511/20000` | $a \le 9/10$ |
| $P(n)$ (deterministic preprocessing bit ops) | $O(n(\log_2 n)^{7/2})$ | `1/1` | $a \le 3$ |
| $U(n)$ (total online server bit ops, **scored**) | $O(n^{15511/20000})$ | `15511/20000` | $a \le 9/10$ |
| $L(n)$ (total online client bit ops) | $O(n^{15511/20000})$ | `15511/20000` | $a \le 9/10$ |

Server 1 stores $350(N+1)2^m = O(n(\log_2 n)^{3/2})$ bits; Server 2 stores $4 \cdot 2^m = O(n\sqrt{\log_2 n})$ bits (combined $(350(N+1)+4)2^m$ bits; original $DB$ discarded). `constant_probe_bound = null`. Constants are independent of $DB$, $i$, and randomness.

**Prior work and novelty.** Building on prior benchmark submissions—the middle-layer pivot basis $(R,Z)$ (`31afc0c3`), decoupled outer projection (`05acc5d1`), 1D covering-code weight-filtered $\mathbb{F}_3$-Walsh interpolation with 5-block greedy cover (`65a5ecca`), and telescoping identity $e_{q_1^*} \otimes e_s = \sum_{j=0}^{J-1}((A_j - A_{j+1})\otimes P_j + (B_{j+1}-B_j)\otimes F_j)$ (`cdb33aec`), all re-proved self-contained below—our new contributions are:
1. **Reversed $K_j$-stage plain $D_k$-masked projection stack (`REV_DK`):** For $1 \le j \le J-1$, we decompose $e_{q_1^*} = A_j + B_j \pmod 3$ on $q_1^* \in \mathbb{F}_2^h$ without an inner middle layer, rotations, survivor classes, or dummy padded lists. Server 1 evaluates $K_j$-stage partial $q_1$-Walsh flat sums ($K_j 2^{h-\ell_j}$ entries, exponent $a_j = 1-\varepsilon_j$). Server 2 stores only $\mathsf{W},\mathsf{F}_{\mathrm{raw}}$ and returns an exact raw list of size $< 2^{b(K_j,\varepsilon_j)h + 1}$, where $b(K,\varepsilon) = (K+1)\varepsilon + \varepsilon\sum_{r=2}^K \log_2(1+2^{-(r-1)}) + (1-K\varepsilon)\log_2(1+2^{-K})$ is achieved by exact integer conditional expectations.
2. **Universal outer DP and concave linear-$D$ certificate:** A parameter-independent weight $\widetilde{W}(L)=\lfloor 2^N/\binom{N}{L}\rfloor$ derandomizes the outer erasure matrix $G$ uniformly for all $L$. Each step $j$ uses a linear degree $D_j(L)=\lfloor \theta_{0,j}N + \lambda_j L\rfloor$ on $(\tau_{1,j}N,\tau_{2,j}N)$ and raw reads outside. Strict concavity of $f_{1,j}$ yields a 2-point tangent bracket for Server 1, and a 2-sided Chernoff bound yields one closed-form inequality for Server 2. Across $J=42$ steps ($\sum K_j=174$), `certificate.md` certifies every bound by exact outward-rounded integer intervals, improving the exponent from prior submissions `0.776785882899` (`cdb33aec`) and `0.7756775` (`cc95e5b`) to **`15511/20000 = 0.77555`**.

---

## 1. Public Parameters, Notation, and Fallback Mode

Vectors over $\mathbb{F}_2$ use XOR $\oplus$, inner product $x \cdot y = \sum_t x_t y_t \bmod 2$, bitwise AND $\land$, complement $\overline{x}$, and Hamming weight $|x| = |\mathrm{supp}(x)|$. Identify $\mathbb{F}_2^k$ with $\{0,\dots,2^k-1\}$. Database and Walsh arithmetic uses $\mathbb{F}_3 = \{0,1,2\}$ ($2^{-1}\equiv 2$, $(-1)^b \in \{1,2\}$), stored as 2 bits per canonical residue (`00,01,10`).

Global exact rationals (`certificate.md`):
$$\alpha := \frac{15511}{20000},\quad \delta_p := \frac{11223}{50000},\quad \nu := 1-\delta_p = \frac{38777}{50000},\quad \kappa := \frac{\delta_p}{2} = \frac{11223}{100000},\quad \varepsilon_{\mathrm{buf}} := \frac{2}{10^6},\quad J := 42,\quad m_0 := 6\times 10^8.$$
For $1 \le j \le J-1$, `certificate.md` lists $K_j \in \{2,3,4,5\}$ and rational $\varepsilon_j \in (0, 1/K_j)$ with $\sum_{j=1}^{J-1} K_j = 174$, $\min_j \varepsilon_j = 0.0085$, $\max_j K_j\varepsilon_j = 0.2685 < 1$, $\max_j (K_j-1)\varepsilon_j = 0.1815$, and rational upper bounds $\overline{b}_j \ge b(K_j,\varepsilon_j)$ (with $a_0=1, \overline{b}_0=0$, $a_j=1-\varepsilon_j$ for $1\le j<J$, $a_J=0, \overline{b}_J=1$). For each $0 \le j \le J-1$, `certificate.md` lists rationals $(\rho_j,\lambda_j,\theta_{0,j},u_j,v_j,\tau_{1,j},\tau_{2,j},\ell_{a,j},\ell_{b,j})$ satisfying: $0<\tau_{1,j}<2/3<\tau_{2,j}<1$, $0.465\le\rho_j\le 0.495<1/2$, $\theta_{0,j}>0$, $\lambda_j+\theta_{0,j}/\tau_{2,j}>0$, $\lambda_j+\theta_{0,j}/\tau_{1,j}\le\rho_j$, $0<u_j\le v_j$, $\max_j(u_j+v_j)=3.444$, and $\overline{f}_{\mathrm{raw}}(\tau_{1,j}),\overline{f}_{\mathrm{raw}}(\tau_{2,j}),\overline{f}_{1,j}\le E_{1,j}$, $\overline{f}_{2,j}\le E_{2,j}$, where
$$E_{1,j} := \frac{\alpha-\delta_p-\kappa a_j}{\nu} - \varepsilon_{\mathrm{buf}}, \qquad E_{2,j} := \frac{\alpha-\delta_p-\kappa \overline{b}_{j+1}}{\nu} - \varepsilon_{\mathrm{buf}}.$$

For each $n \ge 2$, let $h(m) := \lfloor \delta_p m/2 \rfloor$, $N(m) := m - 2h(m)$, and
$$m := \min\!\left\{ m \ge 1 : \left\lceil \frac{9}{32}\binom{2h(m)}{h(m)} \right\rceil 2^{N(m)} \ge n \right\}, \qquad h := h(m),\quad N := N(m).$$
By Lemma 1(1), $\binom{2h}{h} \ge 4^h/(2\sqrt{h})$, so $\lceil \frac{9}{32}\binom{2h}{h}\rceil 2^{m-2h} > 2^m/(8\sqrt{m})$. Minimality at $m-1$ gives $2^m < 16\sqrt{m}\,n$ (so $m = \log_2 n + O(\log\log n)$ and $2^m = O(n\sqrt{\log_2 n})$). Also $\kappa m - 1 < h \le \kappa m$ and $\nu m \le N < \nu m + 2$.

**Fallback mode ($m < m_0$).** Here $n < 2^{m_0}$ is bounded by a constant. Both servers store $DB$ ($n$ bits; setup $O(n)$). Queries are empty; Server 1 returns $DB$ ($n$ bits); Server 2 returns the empty string; the client outputs $DB[i]$. Correctness and privacy are trivial and all six resources are $O(1)$.

**Active mode ($m \ge m_0$).** Here $h > 6.7\times 10^7$ and $N > 4.6\times 10^8$. For each $1\le j<J$, set $\ell_j := \lfloor \varepsilon_j h \rfloor$ ($\ell_j > 5.6\times 10^5$, $K_j\ell_j < 0.27h < h$). Partition $[h]=\{0,\dots,h-1\}$ contiguously into $P_{j,1}\sqcup\dots\sqcup P_{j,K_j}\sqcup R_{j,K_j}$ with $P_{j,r}:=\{(r-1)\ell_j,\dots,r\ell_j-1\}$ and $R_{j,r}:=\{r\ell_j,\dots,h-1\}$ ($0\le r\le K_j$). Thus $|P_{j,r}|=\ell_j$, $|R_{j,r}|=h-r\ell_j$, and $R_{j,r-1}=P_{j,r}\sqcup R_{j,r}$.

---

## 2. Middle-Layer Pivot Basis and Decoupled Outer Projection

**Lemma 1 (`BuildPivot(h)`).** For every $h \ge 1$: (1) $\binom{2h}{h} \ge 4^h/(2\sqrt{h})$. (2) A deterministic uniform algorithm running in $O(h^5 2^{4h})$ bit ops outputs $R \in \mathbb{F}_2^{2h\times h}$, $\mathcal{V}_R \subseteq \mathcal{M}_h := \{a \in \mathbb{F}_2^{2h}: |a|=h\}$ of size $|\mathcal{V}_R| \ge \lceil \frac{9}{32}\binom{2h}{h}\rceil \ge 2^{2h}/(8\sqrt{h})$ such that $R_{\mathrm{ones}(a)}$ is invertible over $\mathbb{F}_2$ for all $a \in \mathcal{V}_R$, and $Z \in \mathbb{F}_2^{2h\times h}$ of $h$ distinct standard-basis columns such that $[Z\mid R] \in \mathbb{F}_2^{2h\times 2h}$ is invertible.

*Proof.* (1) Induction: at $h=1$, $2=4/2$. For $h\to h+1$, $\binom{2h+2}{h+1}/\binom{2h}{h} = \frac{2(2h+1)}{h+1} \ge \frac{4\sqrt{h}}{\sqrt{h+1}}$ since $(2h+1)^2 = 4h^2+4h+1 > 4h(h+1)$.
(2) Let $p(r,t)$ be the probability that $t$ i.i.d. uniform vectors in $\mathbb{F}_2^h$ extend a rank-$r$ subspace to rank $h$:
$$p(h,0)=1,\quad p(r,0)=0\ (r<h),\qquad p(r,t)=2^{r-h}p(r,t-1)+(1-2^{r-h})p(r+1,t-1).$$
Note $2^{ht}p(r,t) \in [0, 2^{h^2}]$ is an exact integer (precomputed in $O(h^4)$ bit ops). Initially:
$$p(0,h) = \prod_{j=1}^h(1-2^{-j}) \ge \frac{1}{2}\cdot\frac{3}{4}\cdot\frac{7}{8}\cdot\frac{15}{16}\left(1-\sum_{j=5}^\infty 2^{-j}\right) = \frac{315}{1024}\cdot\frac{15}{16} = \frac{4725}{16384} > \frac{9}{32},$$
using $\prod(1-x_j)\ge 1-\sum x_j$ for $x_j\in[0,1]$. Build $R$ column by column ($c=1,\dots,h$), maintaining the rank $r_a$ of the first $c-1$ columns restricted to $\mathrm{ones}(a)$ for each $a\in\mathcal{M}_h$. For uniform $v\in\mathbb{F}_2^{2h}$, $v|_{\mathrm{ones}(a)}$ is uniform in $\mathbb{F}_2^h$, so $\Pr[r_a'=r_a+1]=1-2^{r_a-h}$. By the recurrence, $\mathbb{E}_v[\sum_{a\in\mathcal{M}_h} 2^{h(h-c)}p(r_a',h-c)] = 2^{-h}\sum_{a\in\mathcal{M}_h} 2^{h(h-c+1)}p(r_a,h-c+1)$. Picking the lex-first $v$ maximizing this integer potential yields, at $c=h$, $|\mathcal{V}_R|=\sum_a p(r_a,0) \ge \frac{9}{32}\binom{2h}{h}$, hence $|\mathcal{V}_R|\ge \lceil\frac{9}{32}\binom{2h}{h}\rceil$. Take lex-first $a^*\in\mathcal{V}_R$ and set $Z$'s columns to $\{e_p: p\notin\mathrm{ones}(a^*)\}$; cofactor expansion gives $\det[Z\mid R]=\det R_{\mathrm{ones}(a^*)}=1\pmod 2$. Cost: $h$ columns $\times 2^{2h}$ candidates $\times |\mathcal{M}_h|\le 2^{2h} \times O(h^3)$ bit ops (Gaussian elimination and $O(h^2)$-bit additions) $= O(h^5 2^{4h})$. $\square$

**Embedding and selector.** Inject $[n]$ into the first $n$ elements of $\mathcal{V}_R\times\mathbb{F}_2^N$ (lex order); define $f(a,s):=DB[i]$ on the image of $i$ and $0$ elsewhere, and $\tilde{f}(q_0,q_1,s):=f(Zq_0\oplus Rq_1,s)\in\{0,1\}\subset\mathbb{F}_3$. For $a\in\mathcal{V}_R$, put $T_a(x):=(R_{\mathrm{ones}(a)})^{-1}x_{\mathrm{ones}(a)}$, $M_a:=T_a Z$, $c_a:=T_a a$, and write $a=Za_0\oplus Ra_1$ (so $c_a=M_a a_0\oplus a_1$). For $x=Zq_0\oplus Rq_1$, let $u:=T_a(x\oplus a)=M_a q_0\oplus q_1\oplus c_a$, so $q_1=q_1^*(q_0,u):=M_a q_0\oplus u\oplus c_a$. If $x\in\mathcal{M}_h$ and $T_a(x\oplus a)=0$, then $x$ equals $1$ on all $h$ positions of $\mathrm{ones}(a)$, forcing $x=a$. Hence for $u=0$, $(q_0,q_1)=(a_0,a_1)$ gives $DB[i]$, while every $q_0\ne a_0$ gives $x\notin\mathcal{V}_R$ and $f(x,s)=0$.

**Decoupled outer projection.** Fix $G\in\mathbb{F}_2^{N\times h}$ (Lemma 4). On $(a,s_i)\in\mathcal{V}_R\times\mathbb{F}_2^N$, sample independent uniform $y\in\mathbb{F}_2^N$, $D_0,E_0\in\mathbb{F}_2^{N\times h}$, and set:
$$\Delta := \mathrm{diag}(y)G\oplus D_0,\quad A_Z := \Delta M_a\oplus E_0,\quad A := [A_Z\mid\Delta][Z\mid R]^{-1},\quad r_{\mathrm{eff}} := s_i\oplus y\oplus E_0 a_0.$$
Then $Ax = E_0 q_0\oplus\Delta u\oplus\Delta c_a$ and $Aa = E_0 a_0\oplus\Delta c_a$, so $\Delta c_a$ cancels identically:
$$s(q_0,u) := s_i\oplus A(x\oplus a) = s_i\oplus E_0(q_0\oplus a_0)\oplus \Delta u = \underbrace{(r_{\mathrm{eff}}\oplus E_0 q_0\oplus D_0 u)}_{s_{\mathrm{base}}(q_0,u)} \oplus (y\land\overline{Gu}).$$
Thus $s(q_0,u)$ is independent of $q_1^*$, equals $s_{\mathrm{base}}(q_0,u)$ on $E_u:=\mathrm{supp}(Gu)$ (known to Server 1), and equals $s_{\mathrm{base}}(q_0,u)\oplus y$ on $S_u:=\mathrm{zeros}(Gu)$ (masked by $y$, known to Server 2). Let $\mathsf{W}(\alpha,\beta):=\sum_{x,s}(-1)^{\alpha\cdot x\oplus\beta\cdot s}f(x,s)\bmod 3$ be the full $m$-bit $\mathbb{F}_3$-Walsh transform on Server 2, and put $s_{\mathrm{proj}}:=s_i\oplus Aa$. By $\mathbb{F}_2$-character orthogonality mod $3$:
$$2^{-N}\sum_{\beta\in\mathbb{F}_2^N}(-1)^{\beta\cdot s_{\mathrm{proj}}}\mathsf{W}(A^T\beta,\beta) \equiv \sum_{x\in\mathbb{F}_2^{2h}}f(x,s_i\oplus A(x\oplus a)) \equiv DB[i] + \sum_{q_0\in\mathbb{F}_2^h}\sum_{u\in\mathbb{F}_2^h\setminus\{0\}}\tilde{f}(q_0,q_1^*(q_0,u),s(q_0,u))\pmod 3.$$

---

## 3. Reversed $K$-Stage Plain $D_k$-Masked Projection Stack (`REV_DK`)

Fix integers $K,\ell\ge 1$ with $K\ell\le h$. Partition $[h]=P_1\sqcup\dots\sqcup P_K\sqcup R_K$ contiguously with $|P_r|=\ell$, $|R_K|=h-K\ell$, and set $R_r:=\{r\ell,\dots,h-1\}$ ($0\le r\le K$).

**Theorem 1 (`REV_DK`).**
1. *(Deterministic matrices.)* A uniform algorithm $\mathsf{BuildRevDK}(h,\ell,K)$ running in $O(Kh^4 2^{(K+1)\ell})$ bit ops outputs $G_r\in\mathbb{F}_2^{R_r\times P_r}$ ($1\le r\le K$) such that, with $S_0:=[h]$ and $S_r(u_1,\dots,u_r):=\{c\in R_r : (G_t u_t)_c=0\ \forall\,1\le t\le r\}$,
   $$L_2(h,\ell,K) := 2^\ell \sum_{u_1,\dots,u_K\in\mathbb{F}_2^\ell\setminus\{0\}} 2^{\sum_{r=2}^K |P_r\cap S_{r-1}(u_1,\dots,u_{r-1})| + |R_K\cap S_K(u_1,\dots,u_K)|} < 2^{(K+1)\ell}\!\left(\prod_{r=2}^K (1+2^{-(r-1)})^\ell\right)\!(1+2^{-K})^{h-K\ell}.$$
2. *(Exact split $e_{q_1^*}=A+B\pmod 3$.)* Fix $q_1^*\in\mathbb{F}_2^h$ and any $g:\mathbb{F}_2^h\to\mathbb{F}_3$. Sample independent uniform $y\in\mathbb{F}_2^h$ and $D_r(\bar{q}^{(r-1)})\in\mathbb{F}_2^{R_r\times P_r}$ ($1\le r\le K$, $\bar{q}^{(r-1)}=(q_1,\dots,q_{r-1})\in\mathbb{F}_2^{(r-1)\ell}$). Set $r_{\mathrm{eff}}:=q_1^*\oplus y$. Along each prefix $\bar{q}^{(r-1)}$, initialize $z^{(0)}:=q_1^*$, $S_0:=[h]$; for $t=1,\dots,r-1$, set $u_t^*:=q_t\oplus z^{(t-1)}_{P_t}$. If all $u_t^*\ne 0$ (*active prefix*), define $S_t:=S_{t-1}\cap R_t\cap\mathrm{zeros}(G_t u_t^*)$, $z^{(t)}_{P_t}:=q_t$, $z^{(t)}_{P_1\sqcup\dots\sqcup P_{t-1}}:=\bar{q}^{(t-1)}$, and for $c\in R_t$:
   $$z_c^{(t)} := z_c^{(t-1)} \oplus \big(\mathbf{1}_{c\in S_{t-1}}\cdot y_c\cdot (G_t u_t^*)_c\big) \oplus (D_t(\bar{q}^{(t-1)})u_t^*)_c.$$
   For each $(r,\bar{q}^{(r-1)})$, set $A_r(\bar{q}^{(r-1)}):=\mathrm{diag}((y\land\mathbf{1}_{S_{r-1}})_{R_r})G_r\oplus D_r(\bar{q}^{(r-1)})$ if $\bar{q}^{(r-1)}$ is active; otherwise sample $A_r(\bar{q}^{(r-1)})\in\mathbb{F}_2^{R_r\times P_r}$ fresh uniform (*dummy slice*).
   Let $\widehat{g}^{(r)}(\bar{q}^{(r-1)};\alpha_r,\beta_r):=\sum_{q_r\in\mathbb{F}_2^{P_r},v\in\mathbb{F}_2^{R_r}}(-1)^{\alpha_r\cdot q_r\oplus\beta_r\cdot v}g(\bar{q}^{(r-1)},q_r,v)\bmod 3$.
   - **Server 1 list** (from $\{A_r\}$): for all $1\le r\le K$, $\bar{q}^{(r-1)}$, $\beta_r\in\mathbb{F}_2^{R_r}$, return $\widehat{g}^{(r)}(\bar{q}^{(r-1)};A_r(\bar{q}^{(r-1)})^T\beta_r,\beta_r)$. Exact count: $L_1(h,\ell,K) = \sum_{r=1}^K 2^{(r-1)\ell}\cdot 2^{h-r\ell} = K\cdot 2^{h-\ell}$.
   - **Server 2 list** (from $(r_{\mathrm{eff}},\{D_r\})$): recursively track $(\bar{q}^{(r-1)},\tilde{z}^{(r-1)},S_{r-1})$ starting at $\tilde{z}^{(0)}:=r_{\mathrm{eff}}, S_0:=[h]$. At stage $r\le K$, enumerate all $2^{|P_r\cap S_{r-1}|}$ guesses for unknown bits of $z^{(r-1)}$ on $P_r\cap S_{r-1}$ (keeping $\tilde{z}^{(r-1)}$ on $P_r\setminus S_{r-1}$) and all $u_r\in\mathbb{F}_2^{P_r}\setminus\{0\}$; set $q_r:=(\text{guess})\oplus u_r$, update $\tilde{z}^{(r)}_c:=\tilde{z}^{(r-1)}_c\oplus (D_r(\bar{q}^{(r-1)})u_r)_c$ on $R_r$, $S_r:=S_{r-1}\cap R_r\cap\mathrm{zeros}(G_r u_r)$. At $r=K$, enumerate all $2^{|R_K\cap S_K|}$ flips on $R_K\cap S_K$ to form $z_{\mathrm{leaf}}$ (keeping $\bar{q}^{(K)}$ on $P_1\sqcup\dots\sqcup P_K$ and $\tilde{z}^{(K)}$ on $R_K\setminus S_K$), returning $g(z_{\mathrm{leaf}})$ in deterministic canonical traversal order of $(g_1,u_1,\dots,g_K,u_K,\mathrm{flip})$ so the client selects the unique branch matching the true guesses $g_r$ and leaf flip even when $z_{\mathrm{leaf}}$ values repeat. Exact count: $L_2(h,\ell,K)$.

   Then client-computable $\mathbb{F}_3$-linear combinations $A(g)$ of Server 1's list and $B(g)$ of Server 2's list (coefficients depending only on $q_1^*,r_{\mathrm{eff}},\{G_r,A_r,D_r\}$, not on $g$) satisfy $g(q_1^*)\equiv A(g)+B(g)\pmod 3$.
3. *(Exact uniformity.)* For every fixed $q_1^*$, Server 1's query $\{A_r(\bar{q}^{(r-1)})\}$ and Server 2's query $(r_{\mathrm{eff}},\{D_r(\bar{q}^{(r-1)})\})$ are each exact i.i.d. uniform over their full domains.

*Proof.*
**(1)** Let $m_c:=s-1$ for $c\in P_s$ ($2\le s\le K$), $m_c:=K$ for $c\in R_K$, and $D_{\mathrm{int}}:=\prod_{c\in R_1} 2^{m_c}$. Give every $\mathbf{u}=(u_1,\dots,u_K)\in(\mathbb{F}_2^\ell\setminus\{0\})^K$ initial integer weight $W(\mathbf{u}):=\prod_{c\in R_1}(2^{m_c}+1)$, marking all $c\in R_1$ alive. Note $W(\mathbf{u})/D_{\mathrm{int}}=\prod_{s=2}^K(1+2^{-(s-1)})^\ell\cdot (1+2^{-K})^{h-K\ell}$. For $r=1,\dots,K$ and each $c\in R_r$ ($1\le r\le m_c$), every tuple alive at $c$ carries coordinate-$c$ factor $2^{m_c}+2^{r-1}$ (dead tuples carry $2^{m_c}$). Choosing row $g_{r,c}\in\mathbb{F}_2^\ell$ of $G_r$ replaces the factor of an alive tuple by $2^{m_c}+2^r$ if $g_{r,c}\cdot u_r=0$ (stays alive), or $2^{m_c}$ if $g_{r,c}\cdot u_r=1$ (dies). Since $u_r\ne 0$, the exact average over uniform $g_{r,c}$ is $\frac{(2^{m_c}+2^r)+2^{m_c}}{2}=2^{m_c}+2^{r-1}$. Picking the lex-first minimizer of $\sum_{\mathbf{u}}W(\mathbf{u})$ never increases it. Every coordinate factor lies in $[2^{m_c},2^{m_c+1}]$, so $W(\mathbf{u})\le 2^{(K+1)h}$ ($O(Kh)$ bits). At termination ($r=m_c$), alive factors equal $2\cdot 2^{m_c}$ and dead factors equal $2^{m_c}$, so $\sum_{\mathbf{u}}W(\mathbf{u})/D_{\mathrm{int}} = \sum_{\mathbf{u}} 2^{\sum_{s=2}^K|P_s\cap S_{s-1}|+|R_K\cap S_K|}$. Multiplying by $2^\ell$ and using $(2^\ell-1)^K<2^{K\ell}$ proves the bound. For Server 2's count: stage 1 has $2^\ell(2^\ell-1)$ pairs $(q_1,u_1\ne 0)$; each stage $r\ge 2$ has $2^{|P_r\cap S_{r-1}|}(2^\ell-1)$ extensions; leaf $K$ has $2^{|R_K\cap S_K|}$ flips, matching $L_2(h,\ell,K)$ identically. Bit-RAM cost: maintaining the running table $W(\mathbf{u})$ and computing $W(\mathbf{u})/(2^{m_c}+2^{r-1})$ once per $(r,c,\mathbf{u})$ via exact division by a $(K+1)$-bit integer (for alive tuples), each candidate evaluation takes $O(Kh^2)$ bit ops, giving $\le Kh$ rows $\times 2^\ell$ candidates $\times <2^{K\ell}$ tuples $\times O(Kh^2)$ bit ops $= O(K^2 h^3 2^{(K+1)\ell})=O(Kh^4 2^{(K+1)\ell})$.

**(2)** By induction on $t\in\{0,\dots,K\}$, for every active prefix $\bar{q}^{(t)}$ and every $c\in R_t$:
$$z_c^{(t)} = \tilde{z}_c^{(t)} \oplus (\mathbf{1}_{c\in S_t}\cdot y_c). \tag{I}$$
Base $t=0$: $z^{(0)}=q_1^*=r_{\mathrm{eff}}\oplus y=\tilde{z}^{(0)}\oplus y$. Step $t-1\to t$ for $c\in R_t$: if $c\notin S_{t-1}$, $y_c$ is absent on both sides and both add $(D_t u_t^*)_c$; if $c\in S_{t-1}$ and $(G_t u_t^*)_c=1$, then $y_c\oplus y_c=0$ cancels on $z_c^{(t)}$ and $c\notin S_t$; if $c\in S_{t-1}$ and $(G_t u_t^*)_c=0$, $y_c$ remains and $c\in S_t$. Thus every true $z^{(r-1)}$ matches $\tilde{z}^{(r-1)}$ on $R_{r-1}\setminus S_{r-1}$, so Server 2's list contains every true leaf $(\bar{q}^{(K)}, z^{(K)}(\bar{q}^{(K)}))$.

For any active prefix $\bar{q}^{(r-1)}$, put $s_r(\bar{q}^{(r-1)}):=z_{R_r}^{(r-1)}\oplus A_r(\bar{q}^{(r-1)})z_{P_r}^{(r-1)}$. By $\mathbb{F}_2$-orthogonality on $\mathbb{F}_2^{R_r}$ mod $3$:
$$F^{(r)}(\bar{q}^{(r-1)}) := 2^{-|R_r|}\sum_{\beta_r\in\mathbb{F}_2^{R_r}}(-1)^{\beta_r\cdot s_r}\widehat{g}^{(r)}(\bar{q}^{(r-1)};A_r^T\beta_r,\beta_r) \equiv \sum_{q_r\in\mathbb{F}_2^{P_r}} g(\bar{q}^{(r-1)},q_r,s_r\oplus A_r q_r) \equiv g(z^{(r-1)}) + \sum_{u_r\ne 0} g(z^{(r)}(\bar{q}^{(r-1)},z_{P_r}^{(r-1)}\oplus u_r))\pmod 3.$$
(Writing $u_r=q_r\oplus z_{P_r}^{(r-1)}$ gives $s_r\oplus A_r q_r = z_{R_r}^{(r-1)}\oplus A_r u_r = z_{R_r}^{(r)}$.) Setting $A(g):=\sum_{r=1}^K(-1)^{r-1}\sum_{\bar{q}^{(r-1)}\text{ active}} F^{(r)}(\bar{q}^{(r-1)})$ and $B(g):=(-1)^K\sum_{\bar{q}^{(K)}\text{ active}}g(z^{(K)}(\bar{q}^{(K)}))$, all intermediate sums cancel, leaving $A(g)+B(g)\equiv g(z^{(0)})=g(q_1^*)\pmod 3$.

**(3)** For Server 2, $r_{\mathrm{eff}}=q_1^*\oplus y$ is uniform and independent of $\{D_r\}$. For Server 1, order $(r,\bar{q}^{(r-1)})$ by increasing $r$. Conditioned on $(q_1^*,y)$ and all prior $(A_t,D_t)$, whether $\bar{q}^{(r-1)}$ is active is already determined; if active, $A_r(\bar{q}^{(r-1)})$ is a fixed translate of fresh uniform $D_r(\bar{q}^{(r-1)})$, and if dummy, it is sampled fresh uniform. Thus Server 1's query is exact i.i.d. uniform, independent of $q_1^*$. $\square$

---

## 4. Linear-Degree 1D Covering-Code Weight-Filtered $\mathbb{F}_3$-Walsh Interpolation

For $\phi:\mathbb{F}_2^N\to\mathbb{F}_3$, let $\widehat{\phi}(\beta):=\sum_{s\in\mathbb{F}_2^N}(-1)^{\beta\cdot s}\phi(s)\bmod 3$ and $\mathsf{T}_b(\phi;s):=\sum_{|\beta|=b}(-1)^{\beta\cdot s}\widehat{\phi}(\beta)\bmod 3$ ($0\le b\le N$).

**Lemma 2 (5-block greedy cover).** For any $L\ge 50$ and $\rho\in[0.45,0.5)$, partition $[L]$ contiguously into 5 blocks of sizes $L_t\in\{\lfloor L/5\rfloor,\lceil L/5\rceil\}$ ($L_t\ge 10$). On each block $t$, run deterministic greedy set cover on $\mathbb{F}_2^{L_t}$ with Hamming balls of radius $r_t:=\lfloor \rho L_t\rfloor$ (lex-first tie-breaking), and set $\mathcal{C}_{L,\rho}:=\mathcal{C}_1\times\dots\times\mathcal{C}_5\subseteq\mathbb{F}_2^L$. Then: (1) covering radius is $\sum_{t=1}^5 r_t\le\lfloor\rho L\rfloor$; (2) $|\mathcal{C}_{L,\rho}|\le 32(L+1)^{10} 2^{L(1-H(\rho))}$; (3) $\mathsf{BuildCov}_5(L,\rho)$ takes $O(L^2 2^{3L/5})$ bit ops.

*Proof.* (1) $\sum r_t\le \sum\rho L_t=\rho L$. (2) On block $t$, ball volume $V_t\ge\binom{L_t}{r_t}\ge 2^{L_t H(r_t/L_t)}/(L_t+1)$ (largest term in $\sum_k\binom{L_t}{k}p^k(1-p)^{L_t-k}=1$ at $p=r_t/L_t$). Since $0<\rho-r_t/L_t<1/L_t$ and $\rho-1/L_t\ge 0.35$, $H'(\rho-1/L_t)\le\log_2(0.65/0.35)<1$, so $L_t H(r_t/L_t)>L_t H(\rho)-1$ by the mean value theorem, giving $V_t\ge 2^{L_t H(\rho)}/(2(L_t+1))$. Greedy leaves $\le 2^{L_t}(1-V_t/2^{L_t})^s < 2^{L_t}e^{-s V_t/2^{L_t}}\le 1$ at $s=\lceil\frac{2^{L_t}}{V_t}L_t\ln 2\rceil$ (using $1-x<e^{-x}$ for $x>0$), so $|\mathcal{C}_t|\le 2(L_t+1)^2 2^{L_t(1-H(\rho))}$. Multiplying over $t=1,\dots,5$ gives (2). (3) Each block has $\le 2^{L_t}$ rounds, centers, and ball points ($L_t\le L/5+1$), taking $O(L^2 2^{3L/5})$ bit ops. $\square$

**Lemma 3 (1D interpolation and Chernoff bound).** Fix $N\ge 1$, $S_u\subseteq[N]$ ($L=|S_u|\ge 50$), $\rho\in[0.45,0.5)$, $D\in\{0,\dots,\lfloor\rho L\rfloor\}$, $u>0$, $v\ge u$. Set $c:=u/(u+v)\in(0,1/2]$, $A_{\mathrm{base}}:=2\cosh u$, $W_{\mathrm{fac}}:=2\cosh v$, $y_{\mathrm{tilt}}:=e^{2(u+v)}$. For $y'\in\mathbb{F}_2^{S_u}$, let $c^*\in\mathcal{C}_{L,\rho}$ be the lex-first center closest to $y'$, $y_{\mathrm{fold}}:=y'\oplus c^*$, $Y_f:=\mathrm{supp}(y_{\mathrm{fold}})$, $w:=|y_{\mathrm{fold}}|\le\lfloor\rho L\rfloor$, $s_{\mathrm{cen}}:=s_{\mathrm{base}}\oplus c^*$. For each $b\in\{0,\dots,N\}$, set
$$k_0(b) := \begin{cases} 0 & \text{if } w\le D, \\ \min(w-D,\ \max(0,\ \lceil (w-D)/2 + c(b-N/2)\rceil)) & \text{if } w>D, \end{cases}$$
and $\mathcal{E}(u,y'):=\{\beta\in\mathbb{F}_2^N : |\beta\cap Y_f|\notin[k_0(|\beta|),k_0(|\beta|)+D]\}$. Then:
1. *(Exact split $\phi(s_{\mathrm{base}}\oplus y')\equiv P(\phi)+F(\phi)\pmod 3$.)* With client-computable $\alpha_{b,d},\delta_{b,k}\in\mathbb{F}_3$ (in $O(m^4)$ bit ops per $(u,y')$):
   $$P(\phi) := 2^{-N}\sum_{b=0}^N\sum_{d=0}^{\min(D,w)}\alpha_{b,d}\sum_{\substack{e\subseteq Y_f\\|e|=d}}\mathsf{T}_b(\phi;s_{\mathrm{cen}}\oplus e),\qquad F(\phi) := 2^{-N}\sum_{\beta\in\mathcal{E}(u,y')}\delta_{|\beta|,|\beta\cap Y_f|}(-1)^{\beta\cdot s_{\mathrm{cen}}}\widehat{\phi}(\beta),$$
   satisfy $\phi(s_{\mathrm{base}}\oplus y')\equiv P(\phi)+F(\phi)\pmod 3$ for every $\phi:\mathbb{F}_2^N\to\mathbb{F}_3$.
2. *(List sizes.)* Server 1's set $\mathcal{P}(u,s_{\mathrm{base}}):=\{(b,s_{\mathrm{base}}\oplus c\oplus e): 0\le b\le N, c\in\mathcal{C}_{L,\rho}, e\subseteq S_u, |e|\le D\}$ covers $P(\phi)$ and has size $\le 32(N+1)(L+1)^{11}2^{L(1-H(\rho)+H(D/L))}$. Server 2's set satisfies $|\mathcal{E}(u,y')|\le 2e^{-D(u+v)}A_{\mathrm{base}}^N(W_{\mathrm{fac}}/A_{\mathrm{base}})^{\rho L}$.
3. *(Output-sensitive enumeration.)* Iterating over $(w_1,w_0)$ ($0\le w_1\le w$, $0\le w_0\le N-w$) with $w_1\notin[k_0(w_1+w_0),k_0(w_1+w_0)+D]$ and emitting $\beta$ via combination iterators takes $O(m^2(|\mathcal{E}(u,y')|+m^2))$ bit ops.

*Proof.*
(1) Put $k_0:=k_0(b)$ and $Q_b(k):=(-1)^{k_0}\sum_{t=0}^D\binom{k-k_0}{t}\equiv\sum_{j=0}^D c_{b,j}\binom{k}{j}\pmod 3$, where $c_{b,j}:=(-1)^{k_0}\sum_{t=j}^D(-1)^{t-j}\binom{k_0+t-j-1}{t-j}\bmod 3$ ($\binom{k_0-1}{0}:=1$, and $\binom{k_0+r-1}{r}=0$ for $k_0=0, r\ge 1$, by Vandermonde). For $k\in[k_0,k_0+D]$, $(-1)^k=(-1)^{k_0}(1-2)^{k-k_0}\equiv Q_b(k)\pmod 3$ since $-2\equiv 1$. From $\mathbf{1}_{\beta_i=1}\equiv 2(1-(-1)^{\beta_i})\pmod 3$, for $0\le j\le\min(D,w)$ and $k=|\beta\cap Y_f|$:
$$\binom{k}{j} = \sum_{\substack{I\subseteq Y_f\\|I|=j}}\prod_{i\in I}\mathbf{1}_{\beta_i=1} \equiv 2^j\sum_{\substack{e\subseteq Y_f\\|e|\le j}}(-1)^{|e|}\binom{w-|e|}{j-|e|}(-1)^{\beta\cdot e}\pmod 3.$$
(For $j>w$, $\binom{k}{j}=0$.) Setting $\alpha_{b,d}:=\sum_{j=d}^{\min(D,w)}2^j(-1)^d\binom{w-d}{j-d}c_{b,j}\bmod 3$ and $\delta_{b,k}:=((-1)^k-Q_b(k))\bmod 3$ (zero on $[k_0,k_0+D]$) gives $P(\phi)+F(\phi)\equiv 2^{-N}\sum_\beta(-1)^{\beta\cdot(s_{\mathrm{cen}}\oplus y_{\mathrm{fold}})}\widehat{\phi}(\beta)\equiv\phi(s_{\mathrm{base}}\oplus y')\pmod 3$.
(2) Server 1: $D\le\rho L<L/2\implies\sum_{d=0}^D\binom{L}{d}\le (L+1)2^{L H(D/L)}$; multiply by $(N+1)$ and Lemma 2(2). Server 2: if $w\le D$, $\mathcal{E}(u,y')=\emptyset$. If $w>D$, put $Z(\beta):=(k-w/2)-c(b-N/2)$ and $k_0^{\mathrm{raw}}:=(w-D)/2+c(b-N/2)$. Checking all three clamping cases for $\beta\in\mathcal{E}(u,y')$: (a) $k_0^{\mathrm{raw}}<0\implies k>D\implies Z(\beta)=k-(k_0^{\mathrm{raw}}+D/2)>D/2$; (b) $k_0^{\mathrm{raw}}>w-D\implies k<w-D\implies -Z(\beta)>D/2$; (c) $k_0=\lceil k_0^{\mathrm{raw}}\rceil\in[k_0^{\mathrm{raw}},k_0^{\mathrm{raw}}+1)\implies$ either $k\le k_0-1<k_0^{\mathrm{raw}}$ ($-Z>D/2$) or $k\ge k_0+D+1\ge k_0^{\mathrm{raw}}+D+1$ ($Z\ge D/2+1>D/2$). Thus $|Z(\beta)|>D/2$ for all $\beta\in\mathcal{E}(u,y')$, so:
$$|\mathcal{E}(u,y')| \le y_{\mathrm{tilt}}^{-D/2}\sum_{\beta\in\mathbb{F}_2^N}(y_{\mathrm{tilt}}^{Z(\beta)}+y_{\mathrm{tilt}}^{-Z(\beta)}) = 2e^{-D(u+v)}(2\cosh v)^w(2\cosh u)^{N-w} \le 2e^{-D(u+v)}A_{\mathrm{base}}^N(W_{\mathrm{fac}}/A_{\mathrm{base}})^{\rho L}$$
since $(1-c)(u+v)=v\ge u=c(u+v)$ implies $W_{\mathrm{fac}}/A_{\mathrm{base}}\ge 1$ and $w\le\rho L$. (3) is immediate. $\square$

---

## 5. Complete Five-Algorithm Protocol (Active Mode $m \ge m_0$)

We use the telescoping identity: for $e_{q_1^*}=A_j+B_j$ ($0\le j\le J$) with $A_0=e_{q_1^*},B_0=0,A_J=0,B_J=e_{q_1^*}$ and $e_{s^*}=P_j+F_j$ ($0\le j<J$), since $B_{j+1}-B_j=A_j-A_{j+1}$:
$$e_{q_1^*}\otimes e_{s^*} = \sum_{j=0}^{J-1}\big((A_j-A_{j+1})\otimes P_j + (B_{j+1}-B_j)\otimes F_j\big)\pmod 3. \tag{T}$$

Public deterministic data (recomputed uniformly from $n$): $(R,Z,\mathcal{V}_R)$ from $\mathsf{BuildPivot}(h)$, $G$ from $\mathsf{BuildCode}_G(N,h)$ (Lemma 4), $\mathbf{G}_j=(G_{j,1},\dots,G_{j,K_j})$ from $\mathsf{BuildRevDK}(h,\ell_j,K_j)$ ($1\le j<J$), and $\mathcal{C}_{j,L}=\mathsf{BuildCov}_5(L,\rho_j)$ ($0\le j<J$, $\tau_{1,j}N<L<\tau_{2,j}N$).

- **`Preprocess(DB)`:** Form $\tilde{f}(q_0,q_1,s)=f(Zq_0\oplus Rq_1,s)\in\{0,1\}\subset\mathbb{F}_3$.
  - *Server 1 ($D'_1$):* For each $(q_0,q_1)$, compute $\mathsf{F}_{\mathrm{raw}}(q_0,q_1;\beta)$ via $N$-bit Stockham $\mathbb{F}_3$-FWHT (butterfly $(x,y)\mapsto(x+y,x-y)\bmod 3$). For each $b\in\{0,\dots,N\}$, mask to $|\beta|=b$ and run the unnormalized inverse $N$-bit $\mathbb{F}_3$-FWHT to store $\mathsf{T}_b(q_0,q_1;s)$. For each $1\le j<J$, $1\le r\le K_j$, $0\le b\le N$, $q_0\in\mathbb{F}_2^h$, $s\in\mathbb{F}_2^N$, and $\bar{q}^{(r-1)}\in\mathbb{F}_2^{(r-1)\ell_j}$, run an $(h-(r-1)\ell_j)$-bit $\mathbb{F}_3$-FWHT on $\mathsf{T}_b(q_0,(\bar{q}^{(r-1)},\cdot);s)$ to store $\mathsf{T}_b^{(j,r)}(q_0,\bar{q}^{(r-1)};\alpha_r,\beta_r;s)$. Total: $(1+\sum_{j=1}^{J-1}K_j)(N+1)\cdot 2\cdot 2^m = 350(N+1)2^m$ bits.
  - *Server 2 ($D'_2$):* Store full $m$-bit $\mathbb{F}_3$-FWHT $\mathsf{W}(\alpha,\beta)$ of $f$ ($2\cdot 2^m$ bits) and $\mathsf{F}_{\mathrm{raw}}(q_0,q_1;\beta)$ ($2\cdot 2^m$ bits). Total: $4\cdot 2^m$ bits.
  - Discard $DB$ and all temporary buffers. Deterministic; no secret setup randomness.

- **`Query(n, i)`:** Map $i\mapsto(a,s_i)\in\mathcal{V}_R\times\mathbb{F}_2^N$. Compute $a_0,a_1,M_a,c_a$. Sample uniform $y\in\mathbb{F}_2^N$, $D_0,E_0\in\mathbb{F}_2^{N\times h}$; compute $\Delta,A_Z,A,r_{\mathrm{eff}}$ (Section 2). For every $(q_0,u)\in\mathbb{F}_2^h\times(\mathbb{F}_2^h\setminus\{0\})$ and every $1\le t<J$, run Theorem 1(2) query generation on $q_1^*(q_0,u):=M_a q_0\oplus u\oplus c_a$ with fresh independent coins $(y_{q_0,u,t},\{D_{q_0,u,t,r}\})$ to obtain $(r_{q_0,u,t}^{\mathrm{eff}},\{A_{q_0,u,t,r}\},\{D_{q_0,u,t,r}\})$. Send $q_{\mathrm{S1}}:=(r_{\mathrm{eff}},E_0,D_0,\{A_{q_0,u,t,r}\})$ and $q_{\mathrm{S2}}:=(y,A,\{r_{q_0,u,t}^{\mathrm{eff}},D_{q_0,u,t,r}\})$. Retain $(a,s_i,y,E_0,D_0,A,r_{\mathrm{eff}},\{r_{q_0,u,t}^{\mathrm{eff}},A_{q_0,u,t,r},D_{q_0,u,t,r}\})$ as $st$ for this query only.

- **`Answer_1(n, D'_1, q_S1)`:** Loop over all $(q_0,u)\in\mathbb{F}_2^h\times(\mathbb{F}_2^h\setminus\{0\})$ and $0\le j<J$. Put $S_u:=\mathrm{zeros}(Gu)$, $L:=|S_u|$, $s_{\mathrm{base}}:=r_{\mathrm{eff}}\oplus E_0 q_0\oplus D_0 u$. Define $\mathcal{S}_j:=\{(b,s_{\mathrm{base}}\oplus e): 0\le b\le N, e\subseteq S_u\}$ if $j$ is **light** ($L\le\tau_{1,j}N$ or $L\ge\tau_{2,j}N$), or $\mathcal{S}_j:=\mathcal{P}_j(u,s_{\mathrm{base}})$ with $D_j(L):=\lfloor\theta_{0,j}N+\lambda_j L\rfloor$ (Lemma 3) if $j$ is **heavy** ($\tau_{1,j}N<L<\tau_{2,j}N$). For each $t\in\{j,j+1\}$ with $t<J$:
  - if $t=0$: append $\mathsf{T}_b(q_0,q_1;s)$ for all $q_1\in\mathbb{F}_2^h$ and $(b,s)\in\mathcal{S}_0$;
  - if $1\le t<J$: append $\mathsf{T}_b^{(t,r)}(q_0,\bar{q}^{(r-1)};A_{q_0,u,t,r}^T\beta_r,\beta_r;s)$ for all $1\le r\le K_t$, $\bar{q}^{(r-1)}$, $\beta_r\in\mathbb{F}_2^{R_{t,r}}$, and $(b,s)\in\mathcal{S}_j$.

- **`Answer_2(n, D'_2, q_S2)`:** First append $\mathsf{W}(A^T\beta,\beta)$ for all $\beta\in\mathbb{F}_2^N$. Then loop over all $(q_0,u)\in\mathbb{F}_2^h\times(\mathbb{F}_2^h\setminus\{0\})$ and $0\le j<J$. Put $S_u:=\mathrm{zeros}(Gu)$, $L:=|S_u|$, $y':=y|_{S_u}$. If $j$ is **light**, emit nothing ($\mathcal{E}_j=\emptyset$). If $j$ is **heavy**, pick lex-first $c^*\in\mathcal{C}_{j,L}$ closest to $y'$, enumerate $\mathcal{E}_j(u,y')$ output-sensitively (Lemma 3(3)), and for each $t\in\{j,j+1\}$ with $t\ge 1$:
  - if $1\le t<J$: append $\mathsf{F}_{\mathrm{raw}}(q_0,z_{\mathrm{leaf}};\beta)$ for all $z_{\mathrm{leaf}}\in\mathcal{L}_{2,t}(q_0,u)$ (Theorem 1(2)) and $\beta\in\mathcal{E}_j(u,y')$;
  - if $t=J$: append $\mathsf{F}_{\mathrm{raw}}(q_0,q_1;\beta)$ for all $q_1\in\mathbb{F}_2^h$ and $\beta\in\mathcal{E}_j(u,y')$.

- **`Reconstruct(n, i, st, a_1, a_2)`:** Compute $\Pi:=2^{-N}\sum_{\beta\in\mathbb{F}_2^N}(-1)^{\beta\cdot(s_i\oplus Aa)}\mathsf{W}(A^T\beta,\beta)\bmod 3$ and initialize $\Sigma_{\mathrm{corr}}:=0$. For each $(q_0,u)$ and $0\le j<J$, compute $q_1^*=q_1^*(q_0,u)$, $S_u$, $L$, $s_{\mathrm{base}}$, $y'$. Evaluate the linear forms $P_j$ (in light mode, $2^{-N}\sum_{b=0}^N\mathsf{T}_b(\cdot;s_{\mathrm{base}}\oplus y')$ with $F_j=0$; in heavy mode, Lemma 3(1) using $c^*,y_{\mathrm{fold}},k_0(b),\alpha_{b,d},\delta_{b,k}$) composed with $A_j-A_{j+1}$ (on Server 1's entries) and $B_{j+1}-B_j$ (on Server 2's entries) to obtain $v_{q_0,u,j}:=((A_j-A_{j+1})\otimes P_j)+((B_{j+1}-B_j)\otimes F_j)\bmod 3$. Add $v_{q_0,u,j}$ to $\Sigma_{\mathrm{corr}}$. Output $(\Pi-\Sigma_{\mathrm{corr}})\bmod 3\in\{0,1\}$.

All reply lengths are determined by public $n$, $(q_0,u,j)$, and the server's query; no framing headers or entry labels are transmitted.

---

## 6. Proof of Perfect Correctness

**Theorem 2.** For every $n\ge 2$, $DB\in\{0,1\}^n$, $i\in[n]$, and randomness branch, honest execution outputs $DB[i]$ with probability $1$.

*Proof.* Fallback mode ($m<m_0$) is immediate. For $m\ge m_0$, Section 2 gives $\Pi\equiv DB[i]+\sum_{q_0,u\ne 0}\tilde{f}(q_0,q_1^*(q_0,u),s(q_0,u))\pmod 3$. Fix any $(q_0,u)$, set $q_1^*:=q_1^*(q_0,u)$, $s^*:=s(q_0,u)=s_{\mathrm{base}}\oplus y'$, and $g(q_1,s):=\tilde{f}(q_0,q_1,s)$. Since $\mathsf{T}_b(\cdot;s)$ and $\mathsf{F}_{\mathrm{raw}}(\cdot;\beta)$ are $\mathbb{F}_3$-linear transforms in $s$ commuting with $q_1$-transforms, Theorem 1(2) gives $A_t(g)+B_t(g)\equiv g(q_1^*,\cdot)\pmod 3$ identically in $s$ for every $0\le t\le J$ (with $A_0=e_{q_1^*},B_0=0,A_J=0,B_J=e_{q_1^*}$), hence $A_j(g)-A_{j+1}(g)\equiv B_{j+1}(g)-B_j(g)\pmod 3$. By Lemma 3(1) (heavy $j$) or orthogonality (light $j$), $P_j(\phi)+F_j(\phi)\equiv\phi(s^*)\pmod 3$ for every $\phi:\mathbb{F}_2^N\to\mathbb{F}_3$. Therefore,
$$v_{q_0,u,j} \equiv P_j(A_j(g)-A_{j+1}(g)) + F_j(B_{j+1}(g)-B_j(g)) \equiv (P_j+F_j)(A_j(g)-A_{j+1}(g)) \equiv A_j(g)(s^*)-A_{j+1}(g)(s^*)\pmod 3.$$
Summing over $j=0,\dots,J-1$ telescopes to $A_0(g)(s^*)-A_J(g)(s^*)=g(q_1^*,s^*)=\tilde{f}(q_0,q_1^*,s^*)$. Summing over all $(q_0,u)$ yields $\Sigma_{\mathrm{corr}}\equiv\Pi-DB[i]\pmod 3$, so $(\Pi-\Sigma_{\mathrm{corr}})\bmod 3=DB[i]\in\{0,1\}$. $\square$

---

## 7. Proof of Exact One-Server View Privacy

**Theorem 3.** For every $n\ge 2$, $DB\in\{0,1\}^n$, $i,i'\in[n]$, and server $\sigma\in\{1,2\}$, $\mathsf{View}_\sigma(DB,i)\equiv\mathsf{View}_\sigma(DB,i')$.

*Proof.* Fallback mode is deterministic and independent of $i$. For $m\ge m_0$, $D'_1$ and $D'_2$ depend only on $(n,DB)$, and both `Answer` algorithms are deterministic functions of $(n,D'_\sigma,q_{\mathrm{S}\sigma})$ (including all accessed addresses, values, transient state, reply lengths, and outgoing messages). It suffices to show each $q_{\mathrm{S}\sigma}$ is exact uniform over its domain independently of $(a,s_i)$:
- **Server 1:** $D_0,E_0$ are fresh i.i.d. uniform, and conditioned on $(E_0,D_0)$, $r_{\mathrm{eff}}=(s_i\oplus E_0 a_0)\oplus y$ is a fixed translate of fresh uniform $y$, so $(r_{\mathrm{eff}},E_0,D_0)$ is exact uniform. Conditioned on $(a,s_i,y,E_0,D_0)$, each $q_1^*(q_0,u)$ is fixed, and each triple $(q_0,u,t)$ uses fresh independent coins, so by Theorem 1(3) $\{A_{q_0,u,t,r}\}$ is exact i.i.d. uniform and independent of $(r_{\mathrm{eff}},E_0,D_0)$.
- **Server 2:** $y$ is fresh uniform; conditioned on $y$, $\Delta=\mathrm{diag}(y)G\oplus D_0$ is uniform (translate of $D_0$); conditioned on $(y,D_0)$, $A_Z=\Delta M_a\oplus E_0$ is uniform (translate of $E_0$). Since $[Z\mid R]^{-1}$ is a bijection, $A=[A_Z\mid\Delta][Z\mid R]^{-1}$ is exact uniform independent of $y$. By Theorem 1(3), conditioned on $(a,s_i,y,E_0,D_0)$, the independent tuples $\{r_{q_0,u,t}^{\mathrm{eff}},D_{q_0,u,t,r}\}$ are exact i.i.d. uniform and independent of $(y,A)$.

There are no hints, inter-request state, online server-to-server messages, or computational assumptions. $\square$

---

## 8. Outer Erasure Derandomization, Concave Certificate, and Absorption

**Lemma 4 (Universal Pascal DP `BuildCode_G(N,h)`).** A deterministic uniform algorithm running in $O(m^4 2^{2h})$ bit ops outputs $G\in\mathbb{F}_2^{N\times h}$ such that for **every** $L\in\{0,\dots,N\}$,
$$c_L(G) := |\{u\in\mathbb{F}_2^h\setminus\{0\} : |\mathrm{zeros}(Gu)|=L\}| \le 2(N+1)\cdot 2^{h+N(H(L/N)-1)}.$$

*Proof.* Put $\widetilde{W}(L):=\lfloor 2^N/\binom{N}{L}\rfloor\in\{1,\dots,2^N\}$ (independent of all suffix parameters). Build the exact integer table $E[N][s]:=\widetilde{W}(s)$, $E[t][s]:=E[t+1][s]+E[t+1][s+1]$ ($0\le t<N$, $0\le s\le t$), so $E[t][s]=2^{N-t}\mathbb{E}_{Z\sim\mathrm{Bin}(N-t,1/2)}[\widetilde{W}(s+Z)]$ and $E[t][s]\le 2^{2N}$ ($O(m)$ bits). Fix rows $t=0,\dots,N-1$ of $G$ sequentially, tracking zero counts $s_t(u)$ for each $u\in\mathbb{F}_2^h\setminus\{0\}$; pick the lex-first $g\in\mathbb{F}_2^h$ minimizing $\sum_{u\ne 0}E[t+1][s_t(u)+(1-g\cdot u)]$. Since $u\ne 0\implies\Pr[g\cdot u=0]=1/2$, the average equals $\sum_{u\ne 0}E[t][s_t(u)]$, so after $N$ rows:
$$\sum_{L=0}^N c_L(G)\widetilde{W}(L) \le 2^{-N}(2^h-1)E[0][0] = (2^h-1)\sum_{L=0}^N \binom{N}{L}2^{-N}\!\left\lfloor\frac{2^N}{\binom{N}{L}}\right\rfloor \le (N+1)2^h.$$
Since $\binom{N}{L}\le 2^N$, $\widetilde{W}(L)\ge 2^{N-1}/\binom{N}{L}$. With $\binom{N}{L}\le 2^{NH(L/N)}$, this gives $c_L(G)\le 2(N+1)2^{h+N(H(L/N)-1)}$ simultaneously for all $L$. Bit-RAM cost: $O(m^3)$ for $E$ plus $N\cdot 2^{2h}\cdot O(m^2)=O(m^3 2^{2h})\le O(m^4 2^{2h})$ for row selection. $\square$

**Lemma 5 (Per-step bounds from `certificate.md`).** For every $0\le j<J$, every $L\in\{0,\dots,N\}$, and $\ell:=L/N$:
1. *(Light: $L\le\tau_{1,j}N$ or $L\ge\tau_{2,j}N$.)* $H(\ell)-1+\ell\le E_{1,j}$.
2. *(Heavy S1: $\tau_{1,j}N<L<\tau_{2,j}N$.)* $0\le D_j(L)\le\lfloor\rho_j L\rfloor$ and $H(\ell)-1+\ell(1-H(\rho_j)+H(D_j(L)/L))\le E_{1,j}$.
3. *(Heavy S2: $\tau_{1,j}N<L<\tau_{2,j}N$.)* With $A_{\mathrm{base},j}=2\cosh u_j$, $W_{\mathrm{fac},j}=2\cosh v_j$:
   $$N(H(\ell)-1) - \frac{D_j(L)(u_j+v_j)}{\ln 2} + N\log_2 A_{\mathrm{base},j} + \rho_j L\log_2\!\left(\frac{W_{\mathrm{fac},j}}{A_{\mathrm{base},j}}\right) \le N E_{2,j} + \frac{u_j+v_j}{\ln 2}.$$

*Proof.* (1) $f_{\mathrm{raw}}(\ell):=H(\ell)-1+\ell$ has $f''_{\mathrm{raw}}(\ell)=H''(\ell)<0$ and unique maximum at $\ell=2/3$. `certificate.md` certifies $0<\tau_{1,j}<2/3<\tau_{2,j}<1$ and $\overline{f}_{\mathrm{raw}}(\tau_{1,j}),\overline{f}_{\mathrm{raw}}(\tau_{2,j})\le E_{1,j}$.
(2) $x(\ell):=\lambda_j+\theta_{0,j}/\ell$ is strictly decreasing ($\theta_{0,j}>0$), and `certificate.md` gives $0<x(\tau_{2,j})\le x(\ell)\le x(\tau_{1,j})\le\rho_j<1/2$. Hence $0<\theta_{0,j}N+\lambda_j L\le\rho_j L$, so $0\le D_j(L)\le\lfloor\rho_j L\rfloor$ and $H(D_j(L)/L)\le H(x(\ell))$ (as $H$ increases on $[0,1/2]$). Put $f_{1,j}(\ell):=H(\ell)-1+\ell(1-H(\rho_j))+\ell H(x(\ell))$. Writing $g(\ell):=\ell H(x(\ell))$, we have $g'(\ell)=H(x)-(\theta_{0,j}/\ell)H'(x)$ and $g''(\ell)=(\theta_{0,j}^2/\ell^3)H''(x)<0$, so $f''_{1,j}(\ell)=H''(\ell)+g''(\ell)<0$ (**strictly concave**). At $\tau_{1,j}\le\ell_{a,j}<\ell_{b,j}\le\tau_{2,j}$, `certificate.md` certifies $\underline{f}'_{1,j}(\ell_{a,j})>0>\overline{f}'_{1,j}(\ell_{b,j})$. Hence the global maximizer lies in $(\ell_{a,j},\ell_{b,j})$ and the maximum is bounded by the intersection height $\overline{f}_{1,j}$ of the two upper tangent lines $\overline{f}_{1,j}(\ell_{a,j})+\overline{f}'_{1,j}(\ell_{a,j})(\ell-\ell_{a,j})$ and $\overline{f}_{1,j}(\ell_{b,j})+\underline{f}'_{1,j}(\ell_{b,j})(\ell-\ell_{b,j})$, which satisfies $\overline{f}_{1,j}\le E_{1,j}$.
(3) Since $D_j(L)>\theta_{0,j}N+\lambda_j L-1$, dividing by $N$ (after moving $(u_j+v_j)/\ln 2$ to the RHS) yields $f_{2,j}(\ell):=H(\ell)-1+\log_2 A_{\mathrm{base},j}-\theta_{0,j}(u_j+v_j)/\ln 2 + \ell\log_2 R_j$, where $R_j:=(W_{\mathrm{fac},j}/A_{\mathrm{base},j})^{\rho_j}e^{-\lambda_j(u_j+v_j)}$. For any $R>0$, $\max_{\ell\in[0,1]}(H(\ell)-1+\ell\log_2 R)=\log_2((1+R)/2)$ (attained at $\ell^*=R/(1+R)$). Hence $f_{2,j}(\ell)\le\overline{f}_{2,j}\le E_{2,j}$ by `certificate.md`. $\square$

**Lemma 6 (Per-step totals and finite-$m_0$ absorption).** For all $m\ge m_0=6\times 10^8$ and all $0\le j<J$:
1. Server 1 entries at step $j$: $M_{1,j}\le 2^{13}m^{13}\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}$.
2. Server 2 entries at step $j$: $M_{2,j}\le 2^{11}m^{2}\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}$.
3. Outer projection entries: $2^N < 4\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}$.
4. For all $m\ge m_0$, $2^{44}\cdot 16\cdot m^{17}\le 2^{\nu\varepsilon_{\mathrm{buf}} m}$, hence $2^{44}m^{16}\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}\le n^\alpha$.

*Proof.* Since $h\le\kappa m$, $2h\le\delta_p m$, $\nu m\le N<\nu m+2$, and $\ell_t>\varepsilon_t h-1$:
- For $t\in\{j,j+1\}$ ($t<J$): $L_1\le\max(2^h, 2K_t 2^{(1-\varepsilon_t)h})\le 10\cdot 2^{a_t\kappa m}$, summing to $<20\cdot 2^{a_j\kappa m}$ (as $a_j>a_{j+1}$).
- For $t\in\{j,j+1\}$ ($t\ge 1$): if $t=J$, $L_2=2^h=2^{\overline{b}_J h}$; if $1\le t<J$, Theorem 1(1) gives $L_2<2^{b(K_t,\varepsilon_t)h+K_t\log_2(1+2^{-K_t})}\le 2\cdot 2^{\overline{b}_t\kappa m}$ (since $K\log_2(1+2^{-K})\le K2^{-K}/\ln 2<1$), summing to $<4\cdot 2^{\overline{b}_{j+1}\kappa m}$.
Multiply by $2^h$ (for $q_0$) and sum over $L=0,\dots,N$ using Lemma 4 and Lemma 5, noting $\delta_p+a_j\kappa+\nu E_{1,j}=\delta_p+\overline{b}_{j+1}\kappa+\nu E_{2,j}=\alpha-\nu\varepsilon_{\mathrm{buf}}$ and $2^{NE_{i,j}}<4\cdot 2^{\nu E_{i,j}m}$ ($E_{i,j}<1$):
- $M_{1,j}\le 20\cdot 2(N+1)^2\cdot 32(N+1)^{11}\cdot 4\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}\le 2^{13}m^{13}\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}$ (using $N+1\le m$).
- $M_{2,j}\le 4\cdot 2(N+1)^2\cdot 2\cdot e^{3.444}\cdot 4\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}\le 2^{11}m^2\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}$ (as $e^{3.444}<32$).
- $2^N<4\cdot 2^{\nu m}<4\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}$ since $\alpha-\nu=10^{-5}>\varepsilon_{\mathrm{buf}}>\nu\varepsilon_{\mathrm{buf}}$.
For (4), $\nu\varepsilon_{\mathrm{buf}}=38777/25000000000>1.551\times 10^{-6}$, so at $m_0=6\times 10^8$, $48+17\log_2 m_0<545<930<\nu\varepsilon_{\mathrm{buf}} m_0$, and $\frac{d}{dm}(\nu\varepsilon_{\mathrm{buf}}m-17\log_2 m)=\nu\varepsilon_{\mathrm{buf}}-\frac{17}{m\ln 2}>1.55\times 10^{-6}-5\times 10^{-8}>0$ for all $m\ge m_0$. With $2^{\alpha m}<(16\sqrt{m})^\alpha n^\alpha<16m\cdot n^\alpha$, this gives $2^{44}m^{16}\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}<n^\alpha$. $\square$

---

## 9. Uniform Bit-RAM Complexity Accounting

In a uniform bit-addressed RAM, single-bit Boolean ops cost $1$; $b$-bit additions/comparisons cost $O(b)$; $b$-bit multiplications cost $O(b^2)$; addressing an array of size $2^k$ uses explicit $k$-bit binary addresses ($O(k)$ ops). Each 2-bit $\mathbb{F}_3$ persistent read counts as $2$ bit probes in $T(n)$. All bounds are worst-case over $DB,i$, and randomness.

- **Preprocessing $P(n)$ and storage $S(n)$:**
  - Public matrices/codes: $\mathsf{BuildPivot}(h)$ takes $O(m^5 2^{4h})=O(m^5 2^{0.44892m})=o(n)$; $\mathsf{BuildCode}_G(N,h)$ takes $O(m^4 2^{2h})=o(n)$; all $J-1$ calls to $\mathsf{BuildRevDK}$ take $O(Jm^4 2^{0.0443m})=o(n)$.
  - Forming $\tilde{f}$ takes $O(m^3 2^m)$. Building $\mathsf{F}_{\mathrm{raw}}$ takes $O(m^2 2^m)$. Building $\mathsf{T}_b$ ($0\le b\le N$) takes $O(m^3 2^m)$. Building all $174(N+1)$ partial-Walsh tables $\mathsf{T}_b^{(j,r)}$ (each a pass of $\le m2^{m-1}$ Stockham butterflies at $O(m)$ ops) takes $O(174(N+1)m^2 2^m)=O(m^3 2^m)$. Server 2's $\mathsf{W}$ takes $O(m^2 2^m)$. Hence $P(n)=O(m^3 2^m)=O(n(\log_2 n)^{7/2})$ (index $1\le 3$).
  - Persistent storage: $|D'_1|=350(N+1)2^m$ bits, $|D'_2|=4\cdot 2^m$ bits, combined $(350(N+1)+4)2^m$, so $S(n)=\max(|D'_1|,|D'_2|)=O(m2^m)=O(n(\log_2 n)^{3/2})$ (pair $(1,3/2)\le(1,2)$).

- **Online resources $T(n),C(n),U(n),L(n)$:**
  Set $M_{\mathrm{tot}}:=2^N+\sum_{j=0}^{J-1}(M_{1,j}+M_{2,j})$. By Lemma 6 ($J=42$, and $2^{13}+2^{11}+4<2^{14}$), $M_{\mathrm{tot}}\le 42\cdot 2^{14}m^{13}\cdot 2^{(\alpha-\nu\varepsilon_{\mathrm{buf}})m}$.
  - *Public covers & query communication:* Recomputing $(R,Z,G,\{\mathbf{G}_j\})$ takes $O(m^5 2^{0.44892m})$; building each required 5-block cover $\mathcal{C}_{j,L}$ once per query and caching it in transient query-local memory (size $O(Jm^{11}2^{0.004N})$) takes $O(Jm^3 2^{3N/5})=O(m^3 2^{0.4654m})$ (since $3\nu/5<0.4654<\alpha$). Generating, transmitting, and reading all queries $(r_{\mathrm{eff}},E_0,D_0,y,A,\{r_{q_0,u,t}^{\mathrm{eff}},A_{q_0,u,t,r},D_{q_0,u,t,r}\})$ takes $O(m^2+J2^{2h}\max_t(K_t h^2 2^{(K_t-1)\ell_t}))=O(m^2 2^{0.2449m})$ bits and ops (as $(2+0.1815)\kappa<0.2449<\alpha$).
  - *Server 1:* Each probed 2-bit residue costs $2$ bit probes, $O(m^2)$ ops for $\alpha_r=A^T\beta_r$ and combination-iterator enumeration of $(c,e)$, and $O(m)$ addressing ops: $T_1\le 2\sum_j M_{1,j}$ and $U_1=O(m^2\sum_j M_{1,j}+m^5 2^{0.4654m})$.
  - *Server 2:* Outer projection uses $2\cdot 2^N$ probes and $O(m^2 2^N)$ ops. Finding closest $c^*\in\mathcal{C}_{j,L}$ scans $|\mathcal{C}_{j,L}|$ centers per $(q_0,u,j)$, totaling $O(m^{11}2^{(0.2245+0.004)m})=O(m^{11}2^{0.229m})$ (as $\max_j(1-H(\rho_j))<0.004$). Output-sensitive enumeration of $\mathcal{E}_j(u,y')$ (Lemma 3(3)) takes $O(m^2(|\mathcal{E}_j|+m^2))$ ops (additive $O(m^4 2^{0.2245m})$). Generating $\mathcal{L}_{2,t}$ and probing $\mathsf{F}_{\mathrm{raw}}$ take $2$ probes and $O(m^2)$ ops per entry. Hence $T_2\le 2(2^N+\sum_j M_{2,j})$ and $U_2=O(m^2(2^N+\sum_j M_{2,j})+m^5 2^{0.4654m})$.
  - *Client:* Query generation, public recomputation, computing polynomial coefficients $c_{b,j},\alpha_{b,d},\delta_{b,k}$ ($O(m^4)$ per $(q_0,u,j)$, total $O(m^4 2^{0.2245m})$), scanning replies sequentially, evaluating flat sums $F^{(r)}$ ($O(m^2)$ per S1 entry), and combining $P_j,F_j$ take $L(n)=O(m^2 M_{\mathrm{tot}}+m^5 2^{0.4654m})$ bit ops.
  - By Lemma 6(4), $m^2\cdot 42\cdot 2^{14}m^{13}\le 2^{44}m^{16}$ gives:
    $$T(n)=O(n^\alpha),\quad C(n)=O(n^\alpha),\quad U(n)=O(n^\alpha),\quad L(n)=O(n^\alpha),$$
    where $\alpha = 15511/20000 = 0.77555 \le 9/10$. All six claims hold jointly for the same uniform protocol and parameters. Claim 4 ($U$) supplies the primary score **`15511/20000`**.
