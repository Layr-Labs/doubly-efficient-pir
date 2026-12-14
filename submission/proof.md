# Two-Server Information-Theoretic PIR with Proved Online Server Work $O(n^{7905496828261038506287860395051/10000000000000000000000000000000})$

## 1. Overview, Novelty, and Public Parameters

We construct a uniform family of single-round, stateless-client, two-server information-theoretic PIR-with-preprocessing protocols $\Pi_n = (\mathsf{Preprocess}, \mathsf{Query}, \mathsf{Answer}_0, \mathsf{Answer}_1, \mathsf{Reconstruct})$ for every $n \ge 2$, $DB \in \{0,1\}^n$, and $i \in [n] = \{0, \dots, n-1\}$. (Servers $0, 1$ correspond to servers $1, 2$ in `rules.md`.)

**Main Theorem.** Set $\alpha := 7905496828261038506287860395051 / 10^{31} = 0.7905496828261038506287860395051$ ($\gcd(7905496828261038506287860395051, 10^{31}) = 1$). For every $n \ge 2$, $\Pi_n$ achieves:
1. **Perfect correctness (Theorem 1):** For every $DB \in \{0,1\}^n$ and $i \in [n]$, $\Pr[\mathsf{Reconstruct}(n, i, st, a_0, a_1) = DB[i]] = 1$ (holding deterministically on every randomness branch $r \in \mathbb{F}_2^m$, as preprocessing and server replies are deterministic).
2. **Perfect one-server privacy (Theorem 2):** $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$ for each server $j \in \{0,1\}$, every $DB \in \{0,1\}^n$, and all $i, i' \in [n]$.
3. **Joint worst-case bit-RAM bounds (Theorem 3, holding on every execution branch):**
   - $T(n) = O(n^\alpha)$ bit probes (`constant_probe_bound = null`),
   - $S(n) = \max(|D'_0|, |D'_1|) = O(n \log_2 n)$ bits ($|D'_0| = (2m+3)2^m$, $|D'_1| = 2 \cdot 2^m$, total $(2m+5)2^m$ for $m \ge 32$),
   - $C(n) = O(n^\alpha)$ communication bits,
   - $P(n) = O(n (\log_2 n)^3)$ deterministic preprocessing bit operations,
   - $U(n) = O(n^\alpha)$ total online server bit operations (scored index $k(B_U) = 7905496828261038506287860395051 / 10^{31}$),
   - $L(n) = O(n^\alpha)$ client bit operations.

### 1.1 Relation to Published Work and Mathematical Novelty

Henzinger and Ragavan (EUROCRYPT 2026, ePrint 2025/2008) construct two-server PIR with $T(n) = n^{H(1/4)+o(1)} \approx n^{0.811278+o(1)}$ and reference server-work growth index $k = 41/50 = 0.82$. Punctured-flat $\mathbb{F}_3$ Walsh schemes reach $\approx \frac{1}{2}\log_2 3 \approx 0.792481$, and hybrid covering-code punctured-flat schemes with weight-filtered $\mathbb{F}_3$ Walsh tables approach the exact continuum saddle $\alpha^* = 0.79054968282610385062878603950493544\dots$ of this family.

This submission proves $k(B_U) = 7905496828261038506287860395051 / 10^{31}$ (within $1.65 \times 10^{-31}$ of $\alpha^*$) with three self-contained structural simplifications:
1. **Exact three-term exponential integer potential $\Psi(G)$:** Eliminates dynamic-programming tables via a one-line exact integer recurrence $2 T_{j-1}[w] = T_j[w] + T_j[w+1]$ over $O(m)$-bit positive integers, and proves code injectivity ($w(v) \ge 1$ for all $v \neq 0$) automatically for all $m \ge 32$ from $13 < 16 = 2^{32/8}$.
2. **Zero-powering log-bracketed rational certificate:** Choosing rational $Y$ and bracketing $r_a^- < Y^{a_0/Q} < r_a^+$ and $r_b^- < Y^{b_0/Q} < r_b^+$ via linear `artanh` inequalities enables compact 7–8 digit continued-fraction convergents ($\lambda = 47205875/98357654$, $\eta = 900030/4556287$, $\rho_1 = 2356203/67309664$) with scale-$10^{36}$ certification using only 2 base logs ($\ln(5/4)$ at $K=19$, $\ln(128/125)$ at $K=9$) and $K \le 9$ terms on all 18 reduced target rows, avoiding large integer powers.
3. **Stirling-free Stein–Lovász–Johnson covering bound:** An elementary proof gives $|\mathcal{C}(\ell)| \le 2(\ell+1)^2 C_{\mathrm{cov}}^\ell$ for every integer $\ell \ge 0$, hence 5-block size $K(L) \le 32(m+1)^{10} C_{\mathrm{cov}}^L$.

### 1.2 Exact Public Rational Constants and Mode Parameters

For $n \ge 2$, let $m := \lceil \log_2 n \rceil \ge 1$, so $2^{m-1} < n \le 2^m < 2n$ and $m < \log_2 n + 1$.
- **Fallback mode ($1 \le m \le 31$, $2 \le n \le 2^{31}$):** Server 0 stores and sends $\varepsilon$; Server 1 stores and sends the full $\mathbb{F}_3$ Walsh table $W$.
- **Active hybrid mode ($m \ge 32$, $n > 2^{31}$):** Uses the exact rational constants below:

| Symbol | Exact Rational Value | Role |
|---|---|---|
| $\lambda = p_\lambda / q_\lambda$ | $47205875 / 98357654$ | 5-block covering ratio ($q_\lambda - p_\lambda = 51151779$) |
| $\eta = a_0 / Q$ | $900030 / 4556287$ | Tail-window slope ($b_0 := Q - a_0 = 3656257$) |
| $\rho_1$ | $2356203 / 67309664$ | Degree slope in $D(w)$ |
| $\rho_0$ | $28366685943054093733865235579451 / 10^{32}$ | Degree intercept in $D(w)$ |
| $\tau, u_1$ | $7362243 / 20000000$, $5825593 / 5000000$ | Heavy threshold and Chernoff base ($u_1 > 1$) |
| $t$ | $210792229530391 / (25 \cdot 10^{13})$ | Ball Chernoff parameter ($t \in (0,1)$) |
| $Y$ | $51095315015760603 / (5 \cdot 10^{15})$ | Tail tilt base ($Y > 1$) |
| $\gamma_0$ | $29054968282610385062878603950509 / (5 \cdot 10^{31})$ | Per-codeword potential exponent ($\gamma_0 = 2\alpha_0 - 1$) |
| $\alpha_0$ | $79054968282610385062878603950509 / 10^{32}$ | Core exponential rate ($\alpha_0 = (1+\gamma_0)/2$) |
| $\alpha$ | $7905496828261038506287860395051 / 10^{31}$ | Proved final growth index ($\alpha - \alpha_0 = 10^{-32}$) |
| $U_C$ | $250201315900176948695262515497187 / (25 \cdot 10^{31})$ | Upper bound on $C_{\mathrm{cov}}$ |
| $U_{t1}$ | $1005989368135350613714879630213249 / 10^{33}$ | Upper bound on $t^{-\rho_1}$ |
| $r_a^-$ | $791343198032588710837568870192077 / (5 \cdot 10^{32})$ | Lower bracket for $Y^{a_0/Q}$ |
| $r_a^+$ | $1582686396065177421675137740384159 / 10^{33}$ | Upper bracket for $Y^{a_0/Q}$ |
| $r_b^-$ | $6456783244335970216944324170456497 / 10^{33}$ | Lower bracket for $Y^{b_0/Q}$ |
| $r_b^+$ | $3228391622167985108472162085228251 / (5 \cdot 10^{32})$ | Upper bracket for $Y^{b_0/Q}$ |
| $U_{M_1}$ | $6611659126359301510968661381007547 / 10^{33}$ | Upper bound on $M_1 = Y^{b_0/Q} + Y^{-b_0/Q}$ |
| $U_{M_2}$ | $442904701399283742981313872106561 / (2 \cdot 10^{32})$ | Upper bound on $M_2 = Y^{a_0/Q} + Y^{-a_0/Q}$ |
| $U_P$ | $3743404559039009189891540877237957 / 10^{33}$ | Upper bound on $U_{M_1}^\lambda U_{M_2}^{1-\lambda}$ |
| $U_{Y1}$ | $921860363121067225598578182014871 / 10^{33}$ | Upper bound on $Y^{-\rho_1}$ |
| $S_1$ | $15825593 / 10^7$ | Exact $(2 + u_1)/2$ |
| $S_2$ | $178165157693539617182499385139853 / (125 \cdot 10^{30})$ | Upper bound on $(U_C(1+t) + U_{t1})/2$ |
| $S_3$ | $1446221500834716750782548593155581 / (5 \cdot 10^{32})$ | Upper bound on $(U_P + U_{Y1} U_{M_2})/2$ |

For $m \ge 32$, define $d := \lfloor (1 - \alpha_0) m \rfloor$, $W_{\mathrm{th}} := \lfloor \tau m \rfloor$, $D_0 := \lceil \rho_0 m \rceil$, $D_0' := \lfloor \rho_0 m \rfloor$, and for $w \in \{1, \dots, W_{\mathrm{th}} - 1\}$,
$$D(w) := \lfloor \rho_0 m + \rho_1 w \rfloor = \left\lfloor \frac{28366685943054093733865235579451 \cdot 67309664 \cdot m + 2356203 \cdot 10^{32} \cdot w}{67309664 \cdot 10^{32}} \right\rfloor.$$
Here $\lfloor \cdot \rfloor$ denotes standard mathematical floor (toward $-\infty$). For all $m \ge 32$: $1 - \alpha_0 \in (0.209, 0.210) \implies 6 \le d < m$; $\tau = 0.36811215 \implies 11 \le W_{\mathrm{th}} < m$; and exact subtraction gives $\frac{1-\tau}{2} - (\rho_0 + \rho_1 \tau) = \frac{4078785894436900529657049120822121423}{2103427 \cdot 10^{32}} > 0$, so for every $1 \le w < W_{\mathrm{th}} \le \tau m$,
$$0 \le D(w) \le \rho_0 m + \rho_1 w < (\rho_0 + \rho_1 \tau) m < \frac{1 - \tau}{2} m < \frac{m - w}{2} < m - w.$$

---

## 2. Representations and Canonical Subroutines

### 2.1 Vectors, Database Padding, and $\mathbb{F}_3$ Walsh Transform

Identify $[2^m]$ with $\mathbb{F}_2^m$ via little-endian binary expansion $x = (x_0, \dots, x_{m-1}) \leftrightarrow \sum_{j=0}^{m-1} x_j 2^j$. Write $x \oplus y$ (XOR), $x \odot y$ (bitwise AND), $\overline{x} = \mathbf{1}_m \oplus x$, $|x| = \sum_j x_j$, $\mathrm{supp}(x) = \{j \in [m] : x_j = 1\}$, and $\langle u, x \rangle = |u \odot x| \bmod 2$. Pad $DB \in \{0,1\}^n$ to $DB_{\mathrm{pad}} : \mathbb{F}_2^m \to \{0,1\} \subset \mathbb{F}_3$ with $DB_{\mathrm{pad}}[x] = 0$ for $x \ge n$.

Encode $\mathbb{F}_3 = \{0,1,2\}$ in 2 bits ($0 \mapsto \mathtt{00}$, $1 \mapsto \mathtt{01}$, $2 \mapsto \mathtt{10}$), so $\mathbb{F}_3$ operations cost $O(1)$ bit ops and $2^{-k} \equiv (-1)^k \pmod 3$. For $f : \mathbb{F}_2^m \to \mathbb{F}_3$, its $\mathbb{F}_3$ Walsh–Hadamard transform is $\widehat{f}[u] := \sum_{x \in \mathbb{F}_2^m} (-1)^{\langle u, x \rangle} f[x] \pmod 3$, inverted exactly by $f[x] = 2^{-m} \sum_{u \in \mathbb{F}_2^m} (-1)^{\langle u, x \rangle} \widehat{f}[u] \pmod 3$, and computed in-place by the $m$-stage butterfly $\mathsf{FWHT}_{\mathbb{F}_3}$ (for $k = 0, \dots, m-1$ and each pair $(u, u \oplus 2^k)$ with $u_k = 0$, replace $(a[u], a[u \oplus 2^k]) \leftarrow (a[u] + a[u \oplus 2^k],\, a[u] - a[u \oplus 2^k]) \bmod 3$).

### 2.2 Uniform Online Subroutines (Deterministic Functions of $m$)

Every subroutine below depends only on $m$ (no persistent advice) and is recomputed identically by `Answer_0`, `Answer_1`, and `Reconstruct`.

1. **Exact-integer conditional-expectation code $G = \mathsf{BuildCode}(m) \in \mathbb{F}_2^{m \times d}$:**
   With $D_{\mathrm{base}} := 10^{67}$, define nine exact positive integers $(a_k, b_k, c_k)$ ($c_k = (a_k + b_k)/2$ exact since denominators of $u_1, U_C(1+t), U_{t1}, U_P, U_{Y1} U_{M_2}$ all divide $10^{66}$, making all $a_k, b_k$ even):
   - $a_1 = 2 \cdot 10^{67}$, $b_1 = u_1 D_{\mathrm{base}} = 11651186 \cdot 10^{60}$, $c_1 = 15825593 \cdot 10^{60}$;
   - $a_2 = U_C(1+t) D_{\mathrm{base}} = 1844653154961283261205110532024397149070264161872 \cdot 10^{19}$,
     $b_2 = U_{t1} D_{\mathrm{base}} = 1005989368135350613714879630213249 \cdot 10^{34}$,
     $c_2 = 1425321261548316937459995081118823074535132080936 \cdot 10^{19}$;
   - $a_3 = U_P D_{\mathrm{base}} = 3743404559039009189891540877237957 \cdot 10^{34}$,
     $b_3 = U_{Y1} U_{M_2} D_{\mathrm{base}} = 20414814442998578132386534953843667514100405532101295612209933431550$,
     $c_3 = 28924430016694335015650971863111618757050202766050647806104966715775$.

   Define positive integer prefactors (writing $u_1 = p_{1d}/p_{1n} = 5825593/5000000$, $t = p_{2d}/p_{2n} = 210792229530391/(25 \cdot 10^{13})$, $Y = p_{3d}/p_{3n} = 51095315015760603/(5 \cdot 10^{15})$):
   $$\hat{P}_1 := p_{1n}^{W_{\mathrm{th}}} p_{2d}^{D_0} p_{3d}^{D_0'}, \quad \hat{P}_2 := p_{1d}^{W_{\mathrm{th}}} p_{2n}^{D_0} p_{3d}^{D_0'}, \quad \hat{P}_3 := p_{1d}^{W_{\mathrm{th}}} p_{2d}^{D_0} p_{3n}^{D_0'}, \quad M_{\mathrm{int}} := p_{1d}^{W_{\mathrm{th}}} p_{2d}^{D_0} p_{3d}^{D_0'} D_{\mathrm{base}}^m.$$
   Initialize $w_v^{(0)} := 0$ for $v \in \mathbb{F}_2^d \setminus \{0\}$. For $j = 1, \dots, m$:
   - Compute $T_j[w] := \sum_{k=1}^3 \hat{P}_k c_k^{m-j} a_k^{j-w} b_k^w$ for $w = 0, \dots, j$.
   - For each $g \in \{0, \dots, 2^d - 1\}$, compute $\mathsf{Score}_j(g) := \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} T_j[w_v^{(j-1)} + \langle g, v \rangle]$.
   - Pick the smallest $g_j$ minimizing $\mathsf{Score}_j(g)$, store $g_j$ as row $j - 1$ of $G$, and set $w_v^{(j)} := w_v^{(j-1)} + \langle g_j, v \rangle$.

   For $v \in \mathbb{F}_2^d \setminus \{0\}$, set $c(v) := Gv \in \mathbb{F}_2^m$ ($c(v)_r = \langle g_{r+1}, v \rangle$), $w(v) := |c(v)| = w_v^{(m)}$, and $S_v := \{r \in [m] : c(v)_r = 0\}$ of size $L_v := m - w(v)$ listed in increasing order $s_{v,0} < \dots < s_{v,L_v-1}$. Define $\pi_v : \mathbb{F}_2^m \to \mathbb{F}_2^{L_v}$ by $(\pi_v(z))_t = z_{s_{v,t}}$ (also viewed as an integer in $[2^{L_v}]$) and $\iota_v : \mathbb{F}_2^{L_v} \to \mathbb{F}_2^m$ placing bit $t$ at $s_{v,t}$ and $0$ outside $S_v$. Partition $\mathbb{F}_2^d \setminus \{0\}$ into $\mathcal{H} := \{v \neq 0 : w(v) \ge W_{\mathrm{th}}\}$ and $\mathcal{L} := \{v \neq 0 : 1 \le w(v) < W_{\mathrm{th}}\}$ (Lemma 6 proves $w(v) \ge 1$ for all $v \neq 0$).

2. **Greedy covering codes $\mathcal{C}(\ell) = \mathsf{BuildCov}(\ell)$ for $\ell \in \{0, \dots, \lceil m/5 \rceil\}$:**
   Set $R(\ell) := \lfloor 47205875 \ell / 98357654 \rfloor$. For $\ell = 0$, $\mathcal{C}(0) := (0)$. For $\ell \ge 1$, initialize $\mathsf{uncov}[0 \dots 2^\ell - 1] \leftarrow 1$ and empty list $\mathcal{C}(\ell)$; while any $\mathsf{uncov}[x] = 1$, choose the smallest $c^* \in [2^\ell]$ maximizing $|\{x \in [2^\ell] : \mathsf{uncov}[x] = 1,\, |c^* \oplus x| \le R(\ell)\}|$, append $c^*$ to $\mathcal{C}(\ell)$, and mark all $x$ with $|c^* \oplus x| \le R(\ell)$ as covered.

3. **5-block folding $\mathsf{Fold}_5(x_{\mathrm{loc}}, L)$:**
   Partition $[L]$ into 5 consecutive blocks of sizes $L_j := \lfloor (L+j)/5 \rfloor$ ($j = 0,\dots,4$; $\sum_j L_j = L$, $L_j \le \lceil m/5 \rceil$). For each block $x^{(j)} \in \mathbb{F}_2^{L_j}$, let $k_j$ be the smallest index in $[|\mathcal{C}(L_j)|]$ with $|x^{(j)} \oplus \mathcal{C}(L_j)[k_j]| \le R(L_j)$. Output $a_{\mathrm{loc}} := (\mathcal{C}(L_0)[k_0], \dots, \mathcal{C}(L_4)[k_4]) \in \mathbb{F}_2^L$ and mixed-radix index $\mathrm{idx} := \sum_{j=0}^4 k_j \prod_{t < j} |\mathcal{C}(L_t)| \in [K(L)]$, where $K(L) := \prod_{j=0}^4 |\mathcal{C}(L_j)|$. For $v \in \mathcal{L}$, write $K_v := K(L_v)$, $B_v := \sum_{r=0}^{D(w(v))} \binom{L_v}{r}$, $a_v := \iota_v(a_{\mathrm{loc}})$, and $x_v^* := \iota_v(x_{\mathrm{loc}} \oplus a_{\mathrm{loc}})$; clearly $|x_v^*| \le \sum_{j=0}^4 R(L_{v,j}) \le \lambda L_v = \lambda(m - w(v))$.

4. **Lexicographic $r$-subset stepper $\mathsf{NextSubset}(E, N)$:**
   Represent an $r$-subset $E \subseteq [N]$ ($0 \le r \le N$) as $(e_0 < \dots < e_{r-1})$, starting at $(0, \dots, r-1)$. To advance: find the largest $p$ with $e_p < N - r + p$; if none exists, stop; else set $e_p \leftarrow e_p + 1$ and $e_q \leftarrow e_p + (q - p)$ for $q > p$ ($O(r \log N) \le O(m^2)$ bit ops).

5. **Canonical RREF nullspace basis $\mathsf{NullBasis}(y, G)$:**
   When $y \odot c(v) \neq 0$ for all $v \neq 0$, form the $d \times m$ binary matrix $M_y$ with rows $y \odot c(2^j)$ ($0 \le j < d$) and reduce to RREF over $\mathbb{F}_2$, yielding pivot columns $p_0 < \dots < p_{d-1}$ (rank $d$ by Lemma 2) and free columns $f_0 < \dots < f_{m-d-1}$. For $0 \le t < m - d$, define $\psi_t \in \mathbb{F}_2^m$ with $(\psi_t)_{f_t} = 1$, $(\psi_t)_{f_{t'}} = 0$ ($t' \neq t$), and $(\psi_t)_{p_r} = (M_y^{\mathrm{RREF}})_{r, f_t}$. Then $(\psi_0, \dots, \psi_{m-d-1})$ is a canonical basis of $L_y^\perp$, where $L_y := \{y \odot c(v) : v \in \mathbb{F}_2^d\}$.

6. **Tail window and output-sensitive enumeration of $\mathcal{T}_{v,b}(x_v^*)$:**
   For $v \in \mathcal{L}$, $s := |x_v^*|$, $D := D(w(v))$, and $b \in \{0, \dots, m\}$: if $D \ge s$, set $k_0 := 0, k_1 := s, d' := s$; if $D < s$, set
   $$k_0^{\mathrm{raw}} := \left\lfloor \frac{Q(s - D) + 2 a_0 b - a_0 m}{2Q} \right\rfloor, \qquad k_0 := \min(\max(0, k_0^{\mathrm{raw}}),\, s - D), \qquad k_1 := k_0 + D, \qquad d' := D.$$
   Define $\mathcal{T}_{v,b}(x_v^*) := \{u \in \mathbb{F}_2^m : |u| = b \text{ and } (|u \odot x_v^*| < k_0 \text{ or } |u \odot x_v^*| > k_1)\}$. To enumerate $\mathcal{T}_{v,b}(x_v^*)$ without scanning $\mathbb{F}_2^m$: sort $I_1 = (p_0 < \dots < p_{s-1}) = \mathrm{supp}(x_v^*)$ and $I_0 = (q_0 < \dots < q_{m-s-1}) = [m] \setminus I_1$; iterate $k$ in ascending order over $\{\max(0, b-(m-s)), \dots, \min(s, b)\} \setminus \{k_0, \dots, k_1\}$; for each $k$, iterate $A \subseteq [s]$ of size $k$ and nested $B \subseteq [m-s]$ of size $b - k$ via $\mathsf{NextSubset}$, forming $u = \sum_{a \in A} 2^{p_a} + \sum_{c \in B} 2^{q_c}$.

---

## 3. Complete Specification of the Five Uniform Algorithms and Wire Formats

1. **`Preprocess(DB)`** (deterministic; $DB \in \{0,1\}^n$):
   Compute $m = \lceil \log_2 n \rceil$, build $DB_{\mathrm{pad}}[0 \dots 2^m - 1]$ ($2^m$ bits), and discard $DB$. Copy $DB_{\mathrm{pad}}$ into a 2-bit/entry array $W[0 \dots 2^m - 1]$ and run $\mathsf{FWHT}_{\mathbb{F}_3}(W)$ in-place.
   - If $m \le 31$: output $D'_0 := \varepsilon$ and $D'_1 := W$.
   - If $m \ge 32$: for each $b \in \{0, \dots, m\}$, allocate $DB_b[0 \dots 2^m - 1]$ (2 bits/entry), set $DB_b[u] := W[u]$ if $|u| = b$ else $0$, and run $\mathsf{FWHT}_{\mathbb{F}_3}(DB_b)$ in-place, so $DB_b[x] = \sum_{|u|=b} (-1)^{\langle u, x \rangle} W[u] \pmod 3$. Output $D'_0 := (DB_{\mathrm{pad}}, DB_0, \dots, DB_m)$ and $D'_1 := W$.

2. **`Query(n, i)`** ($n \ge 2$, $i \in [n]$):
   Compute $m = \lceil \log_2 n \rceil$, sample $r \leftarrow \mathrm{Unif}(\mathbb{F}_2^m)$, set $y := r \oplus i$, and output $st := r$ ($m$ bits), $q_0 := r$ ($m$ bits), $q_1 := y$ ($m$ bits).

3. **`Answer_0(n, D'_0, q_0)`** (deterministic; $q_0 = r$):
   Compute $m = \lceil \log_2 n \rceil$. If $m \le 31$, return $a_0 := \varepsilon$. For $m \ge 32$, compute $G = \mathsf{BuildCode}(m)$, $\mathcal{H}$, $\mathcal{L}$, and $\mathcal{C}(\ell) = \mathsf{BuildCov}(\ell)$ ($\ell \le \lceil m/5 \rceil$), and emit $a_0$ as the deterministic bit concatenation:
   - **Heavy section:** For each $v \in \mathcal{H}$ in ascending order, for $z_{\mathrm{loc}} = 0, \dots, 2^{L_v} - 1$, append the 1-bit value $DB_{\mathrm{pad}}[r \oplus \iota_v(z_{\mathrm{loc}})]$ ($2^{L_v}$ bits per $v$).
   - **Light section:** For each $v \in \mathcal{L}$ in ascending order, for $\mathrm{idx} = 0, \dots, K_v - 1$ (decoding $(k_0,\dots,k_4)$ to $a_{\mathrm{loc}}$), for $b = 0, \dots, m$, for $r_{\mathrm{wt}} = 0, \dots, D(w(v))$, for each $r_{\mathrm{wt}}$-subset $E \subseteq [L_v]$ via $\mathsf{NextSubset}$ ($e_{\mathrm{loc}} = \sum_{t \in E} 2^t$), append the 2-bit value $DB_b[r \oplus \iota_v(a_{\mathrm{loc}} \oplus e_{\mathrm{loc}})]$ ($2 K_v (m+1) B_v$ bits per $v$).

4. **`Answer_1(n, D'_1, q_1)`** (deterministic; $q_1 = y$):
   Compute $m = \lceil \log_2 n \rceil$. If $m \le 31$, emit the $2 \cdot 2^m$ bits $(W[0], \dots, W[2^m - 1])$. For $m \ge 32$, compute $G, \mathcal{H}, \mathcal{L}, \mathcal{C}(\ell)$ as above and emit $a_1$ starting with a 2-bit case tag:
   - **Case A** ($\exists v \in \mathcal{H}$ with $y \odot c(v) = 0$): emit tag `00` (2 bits total).
   - **Case B** (not Case A; let $v^*$ be the smallest $v \in \mathcal{L}$ with $y \odot c(v) = 0$): emit tag `01`, then for $b = 0, \dots, m$ emit the 2-bit values $W[u]$ for $u \in \mathcal{T}_{v^*, b}(x_{v^*}^*)$ in canonical $(b, k, A, B)$ order, where $x_{v^*} = y \odot \overline{c(v^*)}$ and $x_{v^*}^*$ comes from $\mathsf{Fold}_5(\pi_{v^*}(x_{v^*}), L_{v^*})$.
   - **Case C** ($y \odot c(v) \neq 0$ for all $v \neq 0$): emit tag `10`, then the $2^{m-d}$ two-bit values $W[\bigoplus_{t=0}^{m-d-1} \mathrm{mask}_t \psi_t]$ ($\mathrm{mask} = 0, \dots, 2^{m-d}-1$) using $(\psi_0, \dots, \psi_{m-d-1}) = \mathsf{NullBasis}(y, G)$, then for each $v \in \mathcal{L}$ in ascending order and $b = 0, \dots, m$, emit the 2-bit values $W[u]$ for $u \in \mathcal{T}_{v,b}(x_v^*)$ in canonical $(b, k, A, B)$ order.

5. **`Reconstruct(n, i, st, a_0, a_1)`** (deterministic; $st = r$, $y := r \oplus i$):
   Compute $m = \lceil \log_2 n \rceil$. If $m \le 31$, return $2^{-m} \sum_{u=0}^{2^m-1} (-1)^{\langle u, i \rangle} W[u] \bmod 3$ from $a_1$. For $m \ge 32$, compute $G, \mathcal{H}, \mathcal{L}, \mathcal{C}(\ell)$, Pascal's triangle $\binom{a}{b}$ over $\mathbb{Z}$ and $\bmod\, 3$ ($0 \le b \le a \le m$), and each section's exact bit offset $\mathrm{off}(v)$ in $a_0$. Define $\mathsf{EvalLight}(v, \mathsf{tail}_v)$ (consuming $v$'s tail stream from $a_1$):
   - Compute $x_v = y \odot \overline{c(v)}$, $(a_{\mathrm{loc}}, \mathrm{idx}) = \mathsf{Fold}_5(\pi_v(x_v), L_v)$, $x_{v,\mathrm{loc}}^* = \pi_v(x_v) \oplus a_{\mathrm{loc}}$, $a_v = \iota_v(a_{\mathrm{loc}})$, $x_v^* = \iota_v(x_{v,\mathrm{loc}}^*)$, $s = |x_v^*|$, and seek $a_0$ to $\mathrm{off}(v) + 2 \cdot \mathrm{idx} \cdot (m+1) B_v$.
   - Set $\mathrm{tot} := 0 \in \mathbb{F}_3$. For $b = 0, \dots, m$: compute $(k_0, k_1, d')$; compute $c_t, \beta_r \in \mathbb{F}_3$ ($0 \le t, r \le d'$) per Lemma 3 and $P[k] := \sum_{t=0}^{d'} c_t \binom{k}{t} \bmod 3$ ($0 \le k \le s$); scan the $B_v$ entries for $(v, \mathrm{idx}, b)$ in $a_0$ in canonical $(r_{\mathrm{wt}}, E)$ order, adding $\beta_{r_{\mathrm{wt}}} \cdot \mathrm{entry} \bmod 3$ to $\mathrm{tot}$ whenever $r_{\mathrm{wt}} \le d'$ and $E \subseteq \mathrm{supp}(x_{v,\mathrm{loc}}^*)$; enumerate $u \in \mathcal{T}_{v,b}(x_v^*)$ in canonical $(k, A, B)$ order reading $W[u]$ from $\mathsf{tail}_v$, adding $((-1)^k - P[k])(-1)^{\langle u, r \oplus a_v \rangle} W[u] \bmod 3$ to $\mathrm{tot}$. Return $2^{-m} \cdot \mathrm{tot} \bmod 3$.

   Branch identically to `Answer_1` on $y \odot c(v) = 0$:
   - **Case A** (smallest $v^* \in \mathcal{H}$): return bit $a_0[\mathrm{off}(v^*) + \pi_{v^*}(y)]$.
   - **Case B** (smallest $v^* \in \mathcal{L}$): skip the 2-bit tag of $a_1$ and return $\mathsf{EvalLight}(v^*, \mathsf{tail}_{v^*})$.
   - **Case C**: compute $(\psi_0, \dots, \psi_{m-d-1}) = \mathsf{NullBasis}(y, G)$; skip the 2-bit tag of $a_1$ and read $W[u_{\mathrm{mask}}]$ for $\mathrm{mask} \in [2^{m-d}]$ to form $\Sigma := 2^{-(m-d)} \sum_{\mathrm{mask}} (-1)^{\langle u_{\mathrm{mask}}, i \rangle} W[u_{\mathrm{mask}}] \bmod 3$; set $H_{\mathrm{sum}} := \sum_{v \in \mathcal{H}} a_0[\mathrm{off}(v) + \pi_v(y \odot \overline{c(v)})] \bmod 3$ and $L_{\mathrm{sum}} := \sum_{v \in \mathcal{L}} \mathsf{EvalLight}(v, \mathsf{tail}_v) \bmod 3$ in ascending order of $v \in \mathcal{L}$; return $(\Sigma - H_{\mathrm{sum}} - L_{\mathrm{sum}}) \bmod 3$.

---

## 4. Stirling-Free Covering Code Bound (Proposition 1)

Define $C_{\mathrm{cov}} := (2\lambda)^\lambda (2(1-\lambda))^{1-\lambda}$. By Lemma 5(1), $C_{\mathrm{cov}} > 1$.

**Proposition 1.** *For every integer $\ell \ge 0$, $|\mathcal{C}(\ell)| \le 2(\ell + 1)^2 C_{\mathrm{cov}}^\ell$. Hence for every $L \in \{0, \dots, m\}$, $K(L) = \prod_{j=0}^4 |\mathcal{C}(L_j)| \le 32 (m + 1)^{10} C_{\mathrm{cov}}^L$.*

*Proof.* Since $C_{\mathrm{cov}} > 1$, for $\ell \in \{0, 1, 2, 3, 4\}$ we have $|\mathcal{C}(\ell)| \le 2^\ell \le 2(\ell+1)^2 \le 2(\ell+1)^2 C_{\mathrm{cov}}^\ell$ ($1 \le 2$, $2 \le 8$, $4 \le 18$, $8 \le 32$, $16 \le 50$). Assume $\ell \ge 5$, and set $R := R(\ell) = \lfloor \lambda \ell \rfloor$ and $V := \sum_{j=0}^R \binom{\ell}{j} \ge \binom{\ell}{R}$. Since $\lambda = 47205875/98357654 < 1/2$, $R < \ell$ and $1 \le V < 2^\ell$.

Let $p_j := \binom{\ell}{j} \lambda^j (1-\lambda)^{\ell-j}$ ($0 \le j \le \ell$), so $\sum_{j=0}^\ell p_j = 1$. Since $p_{j+1}/p_j = \frac{(\ell - j)\lambda}{(j+1)(1-\lambda)} \ge 1 \iff j + 1 \le \lambda(\ell+1)$, the maximum term is at $j^* := \lfloor \lambda(\ell+1) \rfloor \in \{R, R+1\}$ with $p_{j^*} \ge \frac{1}{\ell+1}$. If $j^* = R$, $p_R \ge \frac{1}{\ell+1} > \frac{1-\lambda}{\ell+1}$; if $j^* = R + 1$, then $R + 1 > \lambda \ell$ and $\ell - R \le \ell$ give $p_R = p_{R+1} \frac{(R+1)(1-\lambda)}{(\ell - R)\lambda} > \frac{1-\lambda}{\ell+1}$. Also, since $0 \le \lambda \ell - R < 1$ and $\frac{1-\lambda}{\lambda} > 1$,
$$\lambda^R (1-\lambda)^{\ell-R} = \left(\frac{C_{\mathrm{cov}}}{2}\right)^\ell \left(\frac{1-\lambda}{\lambda}\right)^{\lambda \ell - R} < \left(\frac{C_{\mathrm{cov}}}{2}\right)^\ell \frac{1-\lambda}{\lambda}.$$
Dividing cancels $1 - \lambda$ and gives $V \ge \binom{\ell}{R} = p_R / (\lambda^R (1-\lambda)^{\ell-R}) > \frac{\lambda}{\ell+1} (2 / C_{\mathrm{cov}})^\ell$, i.e. $\frac{2^\ell}{V} < \frac{\ell+1}{\lambda} C_{\mathrm{cov}}^\ell$.

Let $U_t$ be the number of uncovered points after $t$ greedy centers ($U_0 = 2^\ell$). Every uncovered point lies in $V$ balls of radius $R$, so averaging over $c \in \mathbb{F}_2^\ell$ guarantees a center covering $\ge U_t V / 2^\ell$ uncovered points; hence $U_t \le 2^\ell (1 - V/2^\ell)^t \le 2^\ell \exp(-t V / 2^\ell)$. With $t^* := \lceil \frac{2^\ell}{V} \ln V \rceil$, either the algorithm finishes in $\le t^*$ steps or $U_{t^*} \le \lfloor 2^\ell / V \rfloor$ uncovered points remain (each subsequent step covering $\ge 1$). Using $1 < 2^\ell / V$ and $\ln V < \ell \ln 2 < \frac{7}{10}\ell$ (since $\ln 2 < U_2 / 10^{36} < 7/10$),
$$|\mathcal{C}(\ell)| \le t^* + \left\lfloor \frac{2^\ell}{V} \right\rfloor < \frac{2^\ell}{V}(2 + \ln V) < \frac{\ell+1}{\lambda} C_{\mathrm{cov}}^\ell \left(2 + \frac{7}{10}\ell\right).$$
For every $\ell \ge 5$, $\frac{1}{\lambda}(2 + \frac{7}{10}\ell) = \frac{98357654(20 + 7\ell)}{472058750} < \frac{944117500(\ell+1)}{472058750} = 2(\ell+1)$ because $255613922\ell \ge 1278069610 > 1023035580$. Thus $|\mathcal{C}(\ell)| \le 2(\ell+1)^2 C_{\mathrm{cov}}^\ell$ for all $\ell \ge 0$. Multiplying over the 5 blocks ($\sum_{j=0}^4 L_j = L$, $L_j \le m$) gives $K(L) \le 32(m+1)^{10} C_{\mathrm{cov}}^L$. $\square$

---

## 5. Algebraic Identities and Perfect Correctness

**Lemma 1 (Affine-flat $\mathbb{F}_3$ Walsh identity).** *For any $d$-dimensional subspace $L \subseteq \mathbb{F}_2^m$, $i \in \mathbb{F}_2^m$, and $W = \mathsf{FWHT}_{\mathbb{F}_3}(DB_{\mathrm{pad}})$,*
$$\sum_{z \in L} DB_{\mathrm{pad}}[i \oplus z] = 2^{-(m - d)} \sum_{u \in L^\perp} (-1)^{\langle u, i \rangle} W[u] \pmod 3.$$

*Proof.* Substitute $DB_{\mathrm{pad}}[i \oplus z] = 2^{-m} \sum_{u} (-1)^{\langle u, i \oplus z \rangle} W[u] \pmod 3$ and exchange sums; over $\mathbb{Z}$, $\sum_{z \in L} (-1)^{\langle u, z \rangle} = 2^d \mathbf{1}[u \in L^\perp]$, and $2^{-m} \cdot 2^d = 2^{-(m-d)}$ in $\mathbb{F}_3$. $\square$

**Lemma 2 (Punctured-flat decomposition).** *Let $m \ge 32$, $G = \mathsf{BuildCode}(m)$, $y = r \oplus i$, $\varphi_y(v) := y \odot c(v)$, $L_y := \varphi_y(\mathbb{F}_2^d)$, and $x_v := y \odot \overline{c(v)}$. Then:*
1. *For every $v \neq 0$, $i \oplus \varphi_y(v) = r \oplus x_v$ and $\mathrm{supp}(x_v) \subseteq S_v$.*
2. *If $y \odot c(v^*) = 0$ for some $v^* \neq 0$, then $r \oplus x_{v^*} = i$ and $x_{v^*} = y$.*
3. *If $y \odot c(v) \neq 0$ for all $v \neq 0$, then $\varphi_y$ is injective, $\dim L_y = d$, $\dim L_y^\perp = m - d$, and*
   $$DB_{\mathrm{pad}}[i] = \sum_{z \in L_y} DB_{\mathrm{pad}}[i \oplus z] - \sum_{v \in \mathcal{H}} DB_{\mathrm{pad}}[r \oplus x_v] - \sum_{v \in \mathcal{L}} DB_{\mathrm{pad}}[r \oplus x_v] \pmod 3.$$

*Proof.* (1) $i \oplus (y \odot c(v)) = r \oplus (y \oplus (y \odot c(v))) = r \oplus (y \odot \overline{c(v)}) = r \oplus x_v$, with $\mathrm{supp}(x_v) \subseteq S_v$. (2) Immediate from $\varphi_y(v^*) = 0$. (3) $\varphi_y$ is $\mathbb{F}_2$-linear with trivial kernel, so $\dim L_y = d$, $\dim L_y^\perp = m - d$, and $L_y = \{0\} \sqcup \{\varphi_y(v) : v \in \mathcal{H} \sqcup \mathcal{L}\}$ (using Lemma 6(2), $w(v) \ge 1$ for all $v \neq 0$). Summing $DB_{\mathrm{pad}}[i \oplus z]$ over $z \in L_y$ and applying (1) gives the identity. $\square$

**Lemma 3 (Newton–Vandermonde $\mathbb{F}_3$ polynomial and Walsh expansion).** *For integers $s \ge 0$, $0 \le k_0 \le k_1 \le s$, $d' := k_1 - k_0$, define in $\mathbb{F}_3$ (with $\binom{k_0 - 1}{0} = 1$ and $\binom{r - 1}{r} = 0$ for $r \ge 1$):*
$$c_t := (-1)^{k_0} \sum_{j=t}^{d'} (-1)^{j-t} \binom{k_0 + j - t - 1}{j - t}, \quad \beta_r := \sum_{t=r}^{d'} (-1)^{t-r} \binom{s - r}{t - r} c_t, \quad P(k) := \sum_{t=0}^{d'} c_t \binom{k}{t}.$$
*Then (1) $P(k) \equiv (-1)^k \pmod 3$ for all $k \in \{k_0, \dots, k_1\}$, and (2) for any $x^* \in \mathbb{F}_2^m$ of weight $s$ and any $u \in \mathbb{F}_2^m$, identifying $E \subseteq \mathrm{supp}(x^*)$ with its indicator $\mathbf{1}_E \in \mathbb{F}_2^m$,*
$$P(|u \odot x^*|) \equiv \sum_{E \subseteq \mathrm{supp}(x^*),\, |E| \le d'} \beta_{|E|} (-1)^{\langle u, \mathbf{1}_E \rangle} \pmod 3.$$

*Proof.* (1) By Chu–Vandermonde $\binom{k - k_0}{j} = \sum_{t=0}^j \binom{k}{t} \binom{-k_0}{j-t}$ and upper negation $\binom{-k_0}{r} = (-1)^r \binom{k_0 + r - 1}{r}$ over $\mathbb{Z}$, exchanging sums yields $P(k) \equiv (-1)^{k_0} \sum_{j=0}^{d'} \binom{k - k_0}{j} \pmod 3$. For $q := k - k_0 \in \{0, \dots, d'\}$, $\sum_{j=0}^{d'} \binom{q}{j} = 2^q \equiv (-1)^q \pmod 3$, giving $P(k) \equiv (-1)^{k_0 + q} = (-1)^k \pmod 3$.
(2) Observe that $\binom{|u \odot x^*|}{t} = \sum_{S \subseteq \mathrm{supp}(x^*),\, |S| = t} \prod_{j \in S} u_j$. For $u_j \in \{0,1\}$, $u_j = \frac{1 - (-1)^{u_j}}{2} \equiv (-1)^{u_j} - 1 \pmod 3$, so for any $t$-subset $S \subseteq \mathrm{supp}(x^*)$, $\prod_{j \in S} u_j \equiv \sum_{E \subseteq S} (-1)^{t - |E|} (-1)^{\langle u, \mathbf{1}_E \rangle} \pmod 3$. Summing over all $t$-subsets $S \subseteq \mathrm{supp}(x^*)$, each $E \subseteq \mathrm{supp}(x^*)$ with $|E| = r \le t$ lies in $\binom{s-r}{t-r}$ such $S$; multiplying by $c_t$ and summing $t = 0, \dots, d'$ yields the Walsh expansion with coefficient $\beta_r$. $\square$

**Theorem 1 (Perfect Correctness).** *For every $n \ge 2$, $DB \in \{0,1\}^n$, and $i \in [n]$, $\Pr[\mathsf{Reconstruct}(n, i, st, a_0, a_1) = DB[i]] = 1$ (holding deterministically on every randomness branch $r \in \mathbb{F}_2^m$).*

*Proof.* For $1 \le m \le 31$, exact $\mathbb{F}_3$ Walsh inversion on $a_1 = W$ recovers $DB_{\mathrm{pad}}[i] = DB[i]$. Assume $m \ge 32$. For any $v \in \mathcal{L}$, $x_v = a_v \oplus x_v^*$ with $\mathrm{supp}(a_v), \mathrm{supp}(x_v^*) \subseteq S_v$ and $d' = \min(D(w(v)), s) \le D(w(v)) < L_v$, so every $E \subseteq \mathrm{supp}(x_{v,\mathrm{loc}}^*)$ of size $\le d'$ appears in Server 0's sub-block for $(v, \mathrm{idx}, b)$. Partitioning $2^m DB_{\mathrm{pad}}[(r \oplus a_v) \oplus x_v^*]$ by $b = |u|$ and splitting $(-1)^{|u \odot x_v^*|} = P(|u \odot x_v^*|) + ((-1)^{|u \odot x_v^*|} - P(|u \odot x_v^*|)) \pmod 3$:
- By Lemma 3(2) and $DB_b[z] = \sum_{|u|=b} (-1)^{\langle u, z \rangle} W[u] \pmod 3$, the $P$ part equals $\sum_{E \subseteq \mathrm{supp}(x_{v,\mathrm{loc}}^*),\, |E| \le d'} \beta_{|E|} DB_b[r \oplus a_v \oplus \iota_v(\mathbf{1}_E)] \pmod 3$, matching the scan of $a_0$.
- By Lemma 3(1), $(-1)^k - P(k) \equiv 0 \pmod 3$ on $[k_0, k_1]$, so the remainder sums only over $u \in \mathcal{T}_{v,b}(x_v^*)$, matching the lockstep scan of $\mathsf{tail}_v$ in $a_1$.

Multiplying by $2^{-m} \pmod 3$ proves $\mathsf{EvalLight}(v, \mathsf{tail}_v) = DB_{\mathrm{pad}}[r \oplus x_v]$. Now check all three cases: in Case A ($v^* \in \mathcal{H}$, $y \odot c(v^*) = 0$), Lemma 2(2) gives $r \oplus y = i$ and $\mathrm{supp}(y) \subseteq S_{v^*}$, so $a_0[\mathrm{off}(v^*) + \pi_{v^*}(y)] = DB[i]$; in Case B ($v^* \in \mathcal{L}$), Lemma 2(2) gives $\mathsf{EvalLight}(v^*, \mathsf{tail}_{v^*}) = DB[i]$; in Case C, Lemmas 1 and 2(3) yield $(\Sigma - H_{\mathrm{sum}} - L_{\mathrm{sum}}) \bmod 3 = DB_{\mathrm{pad}}[i] = DB[i]$. $\square$

---

## 6. Perfect One-Server View Indistinguishability

**Theorem 2 (Perfect One-Server Privacy).** *For every $n \ge 2$, $DB \in \{0,1\}^n$, $i, i' \in [n]$, and server $j \in \{0,1\}$, $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$.*

*Proof.* `Preprocess(DB)` is deterministic and independent of $i$, so $D'_j$ is a fixed deterministic function of $(n, DB)$ with zero setup randomness. `Answer_j(n, D'_j, q_j)` is deterministic, so all memory addresses probed, values read, internal states, outgoing reply length (Server 1's case tag and length depend solely on $(n, q_1)$), and outgoing bits $a_j$ form a deterministic function $\Phi_j(n, D'_j, q_j)$. Under $r \leftarrow \mathrm{Unif}(\mathbb{F}_2^m)$, $q_0 = r \sim \mathrm{Unif}(\mathbb{F}_2^m)$ and $q_1 = r \oplus i \sim \mathrm{Unif}(\mathbb{F}_2^m)$ both have distribution $\mathrm{Unif}(\mathbb{F}_2^m)$ independent of $i$. Applying the deterministic map $(n, D'_j, q) \mapsto (n, D'_j, q, \Phi_j(n, D'_j, q))$ to identically distributed inputs gives $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$. $\square$

---

## 7. Tail Bound, Exact `artanh` Certificate, and Potential Analysis

**Lemma 4 (Rational-slope hypergeometric tail bound with clamping).** *Let $Y > 1$, positive integers $a_0 + b_0 = Q$, $M_1 := Y^{b_0/Q} + Y^{-b_0/Q}$, and $M_2 := Y^{a_0/Q} + Y^{-a_0/Q}$. For all integers $m \ge 1$, $0 \le s, D \le m$, and any $x^* \in \mathbb{F}_2^m$ of weight $s$, the tail sets $\mathcal{T}_b(x^*)$ of Section 2.2(6) satisfy*
$$\sum_{b=0}^m |\mathcal{T}_b(x^*)| \le 2 Y^{-D} M_1^s M_2^{m-s}.$$

*Proof.* If $D \ge s$, every $\mathcal{T}_b(x^*)$ is empty. Assume $D < s$. Vectors $u \in \mathbb{F}_2^m$ with $|u| = b$ and $|u \odot x^*| = k$ have $\ell := |u \odot \overline{x^*}| = b - k \in [0, m-s]$ and count $\binom{s}{k}\binom{m-s}{\ell}$. Using $b_0 = Q - a_0$ and $b = k + \ell$,
$$E_-(k, \ell) := b_0(s - 2k) + a_0(2\ell - (m-s)) = Q(s - 2k) + 2 a_0 b - a_0 m.$$
- **Left tail ($0 \le k < k_0$):** Then $k_0 > 0$, so $k_0 = \min(\max(0, k_0^{\mathrm{raw}}), s-D)$ implies $k_0 \le k_0^{\mathrm{raw}} \le \frac{Q(s-D) + 2a_0 b - a_0 m}{2Q}$. Since $k \le k_0 - 1$, $2Qk \le Q(s-D) + 2a_0 b - a_0 m - 2Q$, giving $E_-(k, \ell) \ge Q(D + 2) > QD$, hence $1 < Y^{-D} Y^{\frac{b_0}{Q}(s-2k)} Y^{\frac{a_0}{Q}(2\ell-(m-s))}$.
- **Right tail ($k_1 < k \le s$):** Then $k_0 = k_1 - D < s - D$, so $k_0 = \max(0, k_0^{\mathrm{raw}}) \ge k_0^{\mathrm{raw}}$. Since $\lfloor x \rfloor + 1 > x$, $k \ge k_0^{\mathrm{raw}} + D + 1 > \frac{Q(s+D) + 2a_0 b - a_0 m}{2Q}$, giving $-E_-(k, \ell) = b_0(2k-s) + a_0((m-s)-2\ell) > QD$, hence $1 < Y^{-D} Y^{\frac{b_0}{Q}(2k-s)} Y^{\frac{a_0}{Q}((m-s)-2\ell)}$.

Summing over $b = 0, \dots, m$ (bijecting $(b, k) \leftrightarrow (k, \ell) \in [0, s] \times [0, m-s]$) bounds the left tail by $Y^{-D} \big(\sum_{k=0}^s \binom{s}{k} Y^{\frac{b_0}{Q}(s-2k)}\big) \big(\sum_{\ell=0}^{m-s} \binom{m-s}{\ell} Y^{\frac{a_0}{Q}(2\ell-(m-s))}\big) = Y^{-D} M_1^s M_2^{m-s}$, and by symmetry $(k, \ell) \mapsto (s-k, m-s-\ell)$ bounds the right tail by the same quantity. Adding both yields the bound. $\square$

**Lemma 5 (Exact rational `artanh` log certificate at scale $10^{36}$).** *For rational $r > 1$ with $z := (r-1)/(r+1) \in (0,1)$ and integer $K \ge 1$, $s_K(r) := 2\sum_{j=0}^{K-1} \frac{z^{2j+1}}{2j+1}$ and $\mathrm{rem}_K(r) := \frac{2 z^{2K+1}}{(2K+1)(1-z^2)}$ satisfy $s_K(r) < \ln r < s_K(r) + \mathrm{rem}_K(r)$ (for $0 < r < 1$, apply to $1/r$ and negate). Using $5/4$ ($K=19$), $128/125$ ($K=9$), $\ln 2 = 3\ln(5/4) + \ln(128/125)$, and Table 1 gives integers $L_x < 10^{36} \ln x < U_x$ proving all 13 strict inequalities:*
1. $C_{\mathrm{cov}} > 1$,
2. $C_{\mathrm{cov}} < U_C$,
3. $t^{-\rho_1} < U_{t1}$,
4. $r_a^- < Y^{a_0/Q} < r_a^+$ and $r_b^- < Y^{b_0/Q} < r_b^+$ (and hence $M_1 < U_{M_1}$ and $M_2 < U_{M_2}$),
5. $U_{M_1}^\lambda U_{M_2}^{1-\lambda} < U_P$,
6. $Y^{-\rho_1} < U_{Y1}$,
7. $B_1 := u_1^{-\tau} S_1 < 2^{\gamma_0}$,
8. $B_2 := t^{-\rho_0} S_2 < 2^{\gamma_0}$,
9. $B_3 := Y^{-\rho_0} S_3 < 2^{\gamma_0}$,
10. $2^{1 - \alpha_0 - 1/8} > u_1^{\tau}$.

*Proof.* Since $\sum_{j=K}^\infty \frac{z^{2j+1}}{2j+1} < \frac{z^{2K+1}}{(2K+1)(1-z^2)}$, rounding $L_r = \lfloor 10^{36} s_K(r) \rfloor$ and $U_r = \lfloor 10^{36}(s_K(r)+\mathrm{rem}_K(r))\rfloor + 1$ for $r > 1$ (reversed negated for $r < 1$) and propagating $\ln x = p\ln 2 + q\ln(5/4) + s\ln(128/125) + \ln r$ (worst-case signs for $p, q, s$) yields **Table 1**:

| $x$ | $p$ | $q$ | $s$ | $r = x / (2^p (5/4)^q (128/125)^s)$ | $K$ | $L_r$ | $U_r$ | $L_x$ | $U_x$ |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| $5/4$ | 0 | 0 | 0 | $5/4$ | 19 | 223143551314209755766295090309834503 | 223143551314209755766295090309834504 | 223143551314209755766295090309834503 | 223143551314209755766295090309834504 |
| $128/125$ | 0 | 0 | 0 | $128/125$ | 9 | 23716526617316042118346850528673057 | 23716526617316042118346850528673058 | 23716526617316042118346850528673057 | 23716526617316042118346850528673058 |
| $2$ | — | — | — | $3\ln(5/4)+\ln(128/125)$ | — | — | — | 693147180559945309417232121458176566 | 693147180559945309417232121458176570 |
| $u_1$ | 0 | 1 | -3 | $763572125696/762939453125$ | 5 | 828912948979064451506195174784107 | 828912948979064451506195174784108 | 152822884411240693862760733898599436 | 152822884411240693862760733898599441 |
| $S_1$ | 1 | -1 | 0 | $15825593/16000000$ | 8 | -10960282557742008761369962027256746 | -10960282557742008761369962027256745 | 459043346687993544889567069121085316 | 459043346687993544889567069121085322 |
| $2\lambda$ | 0 | 0 | -2 | $6187368448/6147353375$ | 7 | 6488223074739562946392154462462428 | 6488223074739562946392154462462429 | -40944830159892521290301546594883688 | -40944830159892521290301546594883685 |
| $2(1-\lambda)$ | 0 | 0 | 2 | $799246546875/805745901568$ | 7 | -8098966727753150654582345294106196 | -8098966727753150654582345294106195 | 39334086506878933582111355763239918 | 39334086506878933582111355763239921 |
| $U_C$ | 0 | 0 | 0 | $250201315900176948695262515497187/(25\cdot 10^{31})$ | 5 | 804939549927012460901364143222842 | 804939549927012460901364143222843 | 804939549927012460901364143222842 | 804939549927012460901364143222843 |
| $t$ | 0 | -1 | 2 | $210792229530391/209715200000000$ | 7 | 5122534394835900267428902530955217 | 5122534394835900267428902530955218 | -170587963684741771262172486721533173 | -170587963684741771262172486721533169 |
| $U_{t1}$ | 0 | 0 | 0 | $1005989368135350613714879630213249/10^{33}$ | 7 | 5971503167775129818999610512554165 | 5971503167775129818999610512554166 | 5971503167775129818999610512554165 | 5971503167775129818999610512554166 |
| $S_2$ | 1 | -1 | -4 | $178165157693539617182499385139853/181898940354585647583007812500000$ | 9 | -20740287764572758437855985297955014 | -20740287764572758437855985297955013 | 354397235011898626739693643735694816 | 354397235011898626739693643735694826 |
| $Y$ | 3 | 1 | 1 | $51095315015760603/51200000000000000$ | 6 | -2046721705048902557013933485486952 | -2046721705048902557013933485486951 | 2324254897906312823579324371727550306 | 2324254897906312823579324371727550321 |
| $r_a^-$ | 1 | -1 | 0 | $791343198032588710837568870192077/(8\cdot 10^{32})$ | 8 | -10879975322569885946927315718664469 | -10879975322569885946927315718664468 | 459123653923165667704009715429677593 | 459123653923165667704009715429677599 |
| $r_a^+$ | 1 | -1 | 0 | $1582686396065177421675137740384159/(16\cdot 10^{32})$ | 8 | -10879975322569885946927315718661310 | -10879975322569885946927315718661309 | 459123653923165667704009715429680752 | 459123653923165667704009715429680758 |
| $r_b^-$ | 3 | -1 | 0 | $6456783244335970216944324170456497/(64\cdot 10^{32})$ | 8 | 8833253617520983389913382233175394 | 8833253617520983389913382233175395 | 1865131243983147155875314656297870588 | 1865131243983147155875314656297870602 |
| $r_b^+$ | 3 | -1 | 0 | $3228391622167985108472162085228251/(32\cdot 10^{32})$ | 8 | 8833253617520983389913382233176169 | 8833253617520983389913382233176170 | 1865131243983147155875314656297871363 | 1865131243983147155875314656297871377 |
| $U_{M_1}$ | 3 | -1 | 1 | $6611659126359301510968661381007547/(65536\cdot 10^{29})$ | 8 | 8820107859733889558285323236156127 | 8820107859733889558285323236156128 | 1888834624842676104162033447829524378 | 1888834624842676104162033447829524393 |
| $U_{M_2}$ | 1 | 0 | 4 | $442904701399283742981313872106561/(4398046511104\cdot 10^{20})$ | 7 | 7023972331204523974010702592036684 | 7023972331204523974010702592036685 | 795037259360414001864630226164905478 | 795037259360414001864630226164905487 |
| $U_P$ | 2 | 0 | -3 | $3743404559039009189891540877237957/3725290298461914062500000000000000$ | 7 | 4850725981191786490315500797681686 | 4850725981191786490315500797681687 | 1319995507249134278969739192128015644 | 1319995507249134278969739192128015656 |
| $U_{Y1}$ | 0 | 0 | -3 | $921860363121067225598578182014871/931322574615478515625000000000000$ | 8 | -10211937020451474300462272237872656 | -10211937020451474300462272237872655 | -81361516872399600655502823823891830 | -81361516872399600655502823823891826 |
| $S_3$ | 2 | -1 | -4 | $1446221500834716750782548593155581/1455191522836685180664062500000000$ | 7 | -6183229004279884296824721565368970 | -6183229004279884296824721565368969 | 1062101474332136810297957028926457426 | 1062101474332136810297957028926457440 |

Clearing denominators yields strictly positive integer margins for all 13 inequalities:
1. $47205875 L_{2\lambda} + 51151779 L_{2(1-\lambda)} = 79171965742636816883024902526869594247122 > 0 \implies C_{\mathrm{cov}} > 1$.
2. $98357654 L_{U_C} - (47205875 U_{2\lambda} + 51151779 U_{2(1-\lambda)}) = 248849012584 > 0 \implies C_{\mathrm{cov}} < U_C$.
3. $67309664 L_{U_{t1}} + 2356203 L_t = 152001128441 > 0 \implies t^{-\rho_1} < U_{t1}$.
4. (a) $900030 L_Y - 4556287 U_{r_a^-} = 7643394267 > 0$, (b) $4556287 L_{r_a^+} - 900030 U_Y = 6709078194 > 0$, (c) $3656257 L_Y - 4556287 U_{r_b^-} = 1947589868 > 0$, (d) $4556287 L_{r_b^+} - 3656257 U_Y = 1464900684 > 0$. Exact rational arithmetic gives $(U_{M_1} - r_b^+) r_b^- - 1 = 812991242985911535735172514077873 / (2 \cdot 10^{65}) > 0$ and $(U_{M_2} - r_a^+) r_a^- - 1 = 321694645622918422176776655738871 / (25 \cdot 10^{64}) > 0$, so $M_1 < r_b^+ + 1/r_b^- < U_{M_1}$ and $M_2 < r_a^+ + 1/r_a^- < U_{M_2}$.
5. $98357654 L_{U_P} - (47205875 U_{U_{M_1}} + 51151779 U_{U_{M_2}}) = 73586818928 > 0 \implies U_{M_1}^\lambda U_{M_2}^{1-\lambda} < U_P$.
6. $67309664 L_{U_{Y1}} + 2356203 L_Y = 214964002998 > 0 \implies Y^{-\rho_1} < U_{Y1}$.
7. ($D_1 = 5 \cdot 10^{31}$): $29054968282610385062878603950509 L_2 - (5 \cdot 10^{31} U_{S_1} - 184056075 \cdot 10^{23} L_{u_1}) = 39441512204949843935223581121290654748118261932507247572094 > 0 \implies B_1 < 2^{\gamma_0}$.
8. ($D_2 = 10^{32}$): $58109936565220770125757207901018 L_2 - (10^{32} U_{S_2} - 28366685943054093733865235579451 L_t) = 7273868117291785240003697794721516165 > 0 \implies B_2 < 2^{\gamma_0}$.
9. ($D_2 = 10^{32}$): $58109936565220770125757207901018 L_2 - (10^{32} U_{S_3} - 28366685943054093733865235579451 L_Y) = 6995795647269567868129673927157506194 > 0 \implies B_3 < 2^{\gamma_0}$.
10. ($D_{\mathrm{inj}} = 10^{32}$): $8445031717389614937121396049491 L_2 - 36811215 \cdot 10^{24} U_{u_1} = 228053869665594854452374228854207800915900251881738067492752427906 > 0 \implies 2^{1 - \alpha_0} u_1^{-\tau} > 2^{1/8}$.

Also, exact checks give $2S_2 - (U_C(1+t)+U_{t1}) = 115683108489883 / (625 \cdot 10^{44}) > 0$ and $2S_3 - (U_P + U_{Y1} U_{M_2}) = 49717991889357974087755801331369 / (2 \cdot 10^{65}) > 0$. $\square$

**Lemma 6 (Three-term exact potential, automatic injectivity, and domination).** *For $m \ge 32$, define $\psi(w) := u_1^{-W_{\mathrm{th}}} 2^{m-w} u_1^w + t^{-D_0} (U_C(1+t))^{m-w} U_{t1}^w + Y^{-D_0'} U_P^{m-w} (U_{Y1} U_{M_2})^w$ and $\Psi(G) := \sum_{v \neq 0} \psi(w(v))$. Then $G = \mathsf{BuildCode}(m)$ satisfies:*
1. $\Psi(G) < 13 \cdot 2^{\alpha_0 m}$,
2. $w(v) \ge 1$ *for every $v \in \mathbb{F}_2^d \setminus \{0\}$ (so $\mathcal{H} \sqcup \mathcal{L} = \mathbb{F}_2^d \setminus \{0\}$),*
3. *For every $y \in \mathbb{F}_2^m$:* $\sum_{v \in \mathcal{H}} 2^{L_v} \le \Psi(G)$, $\sum_{v \in \mathcal{L}} K_v B_v \le 32(m+1)^{10} \Psi(G)$, and $\sum_{v \in \mathcal{L}} \sum_{b=0}^m |\mathcal{T}_{v,b}(x_v^*)| \le 2Y \cdot \Psi(G)$.

*Proof.* (1) Since $2 c_k = a_k + b_k$, the table $T_j[w] = \sum_{k=1}^3 \hat{P}_k c_k^{m-j} a_k^{j-w} b_k^w$ satisfies $\frac{1}{2}(T_j[w] + T_j[w+1]) = T_{j-1}[w]$ identically. As $g$ ranges over $\mathbb{F}_2^d$, $\langle g, v \rangle$ is $0$ and $1$ equally often for every $v \neq 0$, so $\frac{1}{2^d} \sum_g \mathsf{Score}_j(g) = \sum_{v \neq 0} T_{j-1}[w_v^{(j-1)}]$. Choosing a minimizer $g_j$ at each step gives by induction
$$M_{\mathrm{int}} \Psi(G) = \mathsf{Score}_m(g_m) \le (2^d - 1) T_0[0] = M_{\mathrm{int}} (2^d - 1)\left[u_1^{-W_{\mathrm{th}}} S_1^m + t^{-D_0}\!\left(\frac{U_C(1+t)+U_{t1}}{2}\right)^m + Y^{-D_0'}\!\left(\frac{U_P+U_{Y1}U_{M_2}}{2}\right)^m\right].$$
Using $u_1^{-W_{\mathrm{th}}} < u_1 u_1^{-\tau m}$, $t^{-D_0} < t^{-1} t^{-\rho_0 m}$, $Y^{-D_0'} < Y Y^{-\rho_0 m}$, $(U_C(1+t)+U_{t1})/2 < S_2$, $(U_P+U_{Y1}U_{M_2})/2 < S_3$, Lemma 5(7)–(9), $2^d \le 2^{(1-\alpha_0)m}$, $(1-\alpha_0) + \gamma_0 = \alpha_0$, and $u_1 + t^{-1} + Y = \frac{13248485107536481960141368985773}{1053961147651955 \cdot 10^{15}} < 13$, we get $\Psi(G) < 13 \cdot 2^{\alpha_0 m}$.

(2) If $w(v) = 0$ for some $v \neq 0$, then $u_1^{-W_{\mathrm{th}}} \ge u_1^{-\tau m}$ implies $(2 u_1^{-\tau})^m < \psi(0) \le \Psi(G) < 13 \cdot 2^{\alpha_0 m}$, so $(2^{1-\alpha_0} u_1^{-\tau})^m < 13$. Yet Lemma 5(10) gives $(2^{1-\alpha_0} u_1^{-\tau})^m > 2^{m/8} \ge 2^{32/8} = 16 > 13$ for all $m \ge 32$, contradiction.

(3) Term-by-term for each $v$:
- **Heavy ($w \ge W_{\mathrm{th}}$):** $u_1^{w - W_{\mathrm{th}}} \ge 1 \implies 2^{L_v} = 2^{m-w} \le u_1^{-W_{\mathrm{th}}} 2^{m-w} u_1^w < \psi(w)$.
- **Light Server 0 ($w < W_{\mathrm{th}}$):** Chernoff ($0 < t < 1$) gives $B_v \le t^{-D(w)} (1+t)^{m-w}$; $D(w) \le D_0 + \rho_1 w$ and Lemma 5(3) give $t^{-D(w)} \le t^{-D_0} U_{t1}^w$; Proposition 1 and Lemma 5(2) give $K_v \le 32(m+1)^{10} U_C^{m-w}$. Multiplying gives $K_v B_v < 32(m+1)^{10} \psi(w)$.
- **Light Server 1 ($w < W_{\mathrm{th}}$):** With $s = |x_v^*| \le \lambda(m-w)$, Lemma 4 gives $\sum_{b=0}^m |\mathcal{T}_{v,b}(x_v^*)| \le 2 Y^{-D(w)} M_1^s M_2^{m-s}$. Since $D(w) > D_0' + \rho_1 w - 1$, Lemma 5(6) gives $Y^{-D(w)} < Y \cdot Y^{-D_0'} U_{Y1}^w$. By Lemma 5(4)–(5) and $U_{M_1} > U_{M_2} > 0$, $M_1^s M_2^{m-s} < (U_{M_1}/U_{M_2})^{\lambda(m-w)} U_{M_2}^m = (U_{M_1}^\lambda U_{M_2}^{1-\lambda})^{m-w} U_{M_2}^w \le U_P^{m-w} U_{M_2}^w$. Multiplying gives $\sum_{b=0}^m |\mathcal{T}_{v,b}(x_v^*)| < 2Y \psi(w)$. $\square$

**Lemma 7 (Polynomial-prefactor absorption).** *With $\delta := \alpha - \alpha_0 = 10^{-32}$, for every fixed integer $p \ge 0$ and all $n \ge 2$, $m^p \cdot 2^{\alpha_0 m} \le C_p n^\alpha$, where $C_p := 2^\alpha (p+1)! / (\delta \ln 2)^{p+1}$.*

*Proof.* For $x = (\delta \ln 2) m > 0$, $2^{\delta m} = e^x > \frac{x^{p+1}}{(p+1)!} \ge \frac{(\delta \ln 2)^{p+1}}{(p+1)!} m^p$; since $2^m < 2n$, $m^p 2^{\alpha_0 m} < C_p n^\alpha$. $\square$

---

## 8. Complete Uniform Bit-RAM Accounting and Theorem 3

All work counts use the bit-RAM/Boolean-circuit model of `rules.md`, charging every bit access, $O(m)$-bit binary address computation, transient memory access, counter, and arithmetic operation. For $1 \le m \le 31$, all six resources are $O(1)$. Assume $m \ge 32$.

- **Storage $S(n)$:** $|D'_0| = 2^m + (m+1) \cdot 2 \cdot 2^m = (2m+3)2^m$ bits; $|D'_1| = 2 \cdot 2^m$ bits (zero persistent metadata or advice since $m$ is computed from $n$). Thus $S(n) = (2m+3)2^m < (4\log_2 n + 10)n = O(n \log_2 n)$ (total $|D'_0| + |D'_1| = (2m+5)2^m = O(n \log_2 n)$), satisfying $(1,1) \le (1,2)$.
- **Preprocessing $P(n)$:** Padding $DB_{\mathrm{pad}}$ ($O(m 2^m)$), one in-place $\mathsf{FWHT}_{\mathbb{F}_3}(W)$ ($m$ layers $\times 2^{m-1}$ pairs $\times O(m)$ addressing $= O(m^2 2^m)$), and $m+1$ weight-filtered copies (computing $|u|$ takes $O(m \log m)$ bit ops per entry, giving $O(m^2 \log m \cdot 2^m)$ across all $b$) plus $\mathsf{FWHT}_{\mathbb{F}_3}(DB_b)$ (table address width $m + O(\log m) = O(m)$ bits per butterfly pair, giving $(m+1) \cdot O(m^2 2^m) = O(m^3 2^m)$) yield deterministic $P(n) = O(m^3 2^m) = O(n (\log_2 n)^3)$ bit ops, within $a \le 3$.
- **Server Probes $T(n)$:** Server 0 makes $T_0(n) = \sum_{v \in \mathcal{H}} 2^{L_v} + \sum_{v \in \mathcal{L}} 2 K_v (m+1) B_v \le (1 + 64(m+1)^{11}) \Psi(G) = O(m^{11} 2^{\alpha_0 m})$ bit probes (2 probes per 2-bit $\mathbb{F}_3$ read). Server 1 makes at most Case C's probes: $T_1(n) \le 2 \cdot 2^{m-d} + 2 \sum_{v \in \mathcal{L}} \sum_{b=0}^m |\mathcal{T}_{v,b}(x_v^*)| < (4 + 52 Y) 2^{\alpha_0 m} = O(2^{\alpha_0 m})$ (since $m - d = \lceil \alpha_0 m \rceil$). Thus $T(n) = O(m^{11} 2^{\alpha_0 m}) = O(n^\alpha)$ by Lemma 7.
- **Communication $C(n)$:** Queries cost $2m$ bits; $|a_0| = T_0(n)$ bits; $|a_1| = 2 + T_1(n)$ bits (exact in Cases A, B, C). Hence $C(n) = 2m + 2 + T(n) = O(n^\alpha)$ by Lemma 7.
- **Online Server Work $U(n)$ (scored):**
  1. *Online parameter generation (both servers):* $m, d, W_{\mathrm{th}}, D_0, D_0'$ take $O(m^2)$ bit ops. In `BuildCode(m)`, every $a_k, b_k, c_k$ has $< 230$ bits and every $\hat{P}_k$ has $< 40 m + 100$ bits, so every $T_j[w]$ and $\mathsf{Score}_j(g)$ has $< 270 m + 200 = O(m)$ bits. Building $T_j[0 \dots j]$ takes $O(m^3 \log m)$ bit ops/row ($O(m^4 \log m)$ total); testing all $2^d$ candidates $g$ against $2^d - 1$ vectors $v$ (charging $O(\log m)$ address bits per bit read from the $O(m^2)$-bit table $T_j$) costs $O(m \log m \cdot 2^{2d})$ bit ops/row, $O(m^2 \log m \cdot 2^{2d})$ total (transient space $O(m^2 + m 2^d)$ bits). Since $2d \le 2(1-\alpha_0)m < 0.42 m < \alpha_0 m$, this is $o(2^{\alpha_0 m})$. Partitioning $\mathcal{H}, \mathcal{L}$ takes $O(m^2 2^d)$. Building $\mathcal{C}(\ell)$ for $\ell \le \lceil m/5 \rceil$ takes $\sum_\ell O(\ell 2^{3\ell}) = O(m 2^{0.6 m}) = o(2^{\alpha_0 m})$ bit ops (transient space $O(m 2^{m/5})$ bits).
  2. *Server 0 probing & packing:* Heavy loops take $O(m \log m \sum_{v \in \mathcal{H}} 2^{L_v}) = O(m \log m \cdot 2^{\alpha_0 m})$ (including $O(\log m)$ per bit scatter via $S_v$). Light loops take $O(m^2)$ per entry (including $\mathsf{NextSubset}$, $\iota_v$, XOR, $O(m)$-bit address to $DB_b$, and $O(m)$-bit reply cursor) across $\sum_{v \in \mathcal{L}} K_v (m+1) B_v$ entries, totaling $O(m^{13} 2^{\alpha_0 m})$ by Lemma 6(3).
  3. *Server 1 probing & packing:* Case tests take $O(m 2^d)$. $\mathsf{Fold}_5$ costs $O(m 2^{m/5})$ per $v$, totaling $O(m 2^{d + m/5}) = O(m 2^{0.41 m}) = o(2^{\alpha_0 m})$. Output-sensitive tail enumeration on $(I_1, I_0)$ via $\mathsf{NextSubset}$ spends $O(m^4)$ per $v$ on $(b, k)$ setup plus $O(m^2)$ per emitted $u \in \mathcal{T}_{v,b}(x_v^*)$, totaling $O(m^4 2^d + m^2 2^{\alpha_0 m}) = O(m^2 2^{\alpha_0 m})$ by Lemma 6(3). Case C's $\mathsf{NullBasis}(y, G)$ takes $O(d^2 m \log m) = O(m^3 \log m)$, and reading $2^{m-d}$ flat entries takes $O(m^2 \log m \cdot 2^{m-d}) = O(m^2 \log m \cdot 2^{\alpha_0 m})$.
  4. Summing all terms yields deterministic worst-case $U(n) = O(m^{13} 2^{\alpha_0 m}) = O(n^\alpha)$ by Lemma 7.
- **Client Work $L(n)$:** `Query` takes $O(m)$ bit ops. `Reconstruct` rebuilds $G, \mathcal{H}, \mathcal{L}, \mathcal{C}(\ell)$ ($o(2^{\alpha_0 m})$), builds integer and mod-3 Pascal's triangles ($O(m^3 \log m)$), computes section offsets $\mathrm{off}(v)$ ($O(m^2 2^d)$), handles Case A/C heavy reads ($O(m^2 2^d)$) and Case C's $\Sigma$ ($O(m^2 \log m \cdot 2^{\alpha_0 m})$), and runs $\mathsf{EvalLight}$ (one $v^*$ in Case B or all $v \in \mathcal{L}$ in Case C): per $v$, $\mathsf{Fold}_5$ costs $O(m 2^{m/5})$, seeking $a_0$ via $2 \cdot \mathrm{idx} \cdot (m+1) B_v$ costs $O(m^2)$, computing $c_t, \beta_r, P[k]$ across $b = 0, \dots, m$ costs $O(m^3 \log m)$ ($O(m^3 \log m \cdot 2^d) = o(2^{\alpha_0 m})$ total), scanning center $\mathrm{idx}$'s $(m+1) B_v$ entries in $a_0$ costs $O(m^3 B_v) \le O(m^3 K_v B_v)$, and lockstep tail scanning costs $O(m^4 + m^2 \sum_b |\mathcal{T}_{v,b}(x_v^*)|)$. Summing via Lemma 6(3) gives $L(n) = O(m^{13} 2^{\alpha_0 m}) = O(n^\alpha)$ by Lemma 7.

**Theorem 3 (Joint Bounds, Admission, and Score).** *For the single uniform scheme $\Pi_n$ and exact parameters of Sections 1–3, Theorems 1–2 prove perfect correctness and perfect one-server view privacy for every $n \ge 2$, and Section 8 proves all six worst-case bit-RAM envelopes matching `bounds.json` in exact order $T, S, C, P, U, L$: $T, C, U, L = O(n^{7905496828261038506287860395051/10000000000000000000000000000000})$ (growth index $7905496828261038506287860395051/10^{31} \le 9/10$, `constant_probe_bound = null`), $S = O(n \log_2 n)$ ($(1,1) \le (1,2)$, index $1$), and $P = O(n (\log_2 n)^3)$ (index $1 \le 3$).* $\square$
