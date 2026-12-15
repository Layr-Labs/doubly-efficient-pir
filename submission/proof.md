# Decoupled Tilted-Diamond Two-Weight Hidden-Label Interpolation PIR at $\alpha \approx 0.777307$

## 0. Overview, Main Theorem, and Relation to Prior Work

We construct an explicit, uniform, single-round, stateless-client, two-server information-theoretic PIR-with-preprocessing protocol family $\{\Pi_n\}_{n \ge 2}$ over static $n$-bit databases $DB \in \{0,1\}^n$ achieving **perfect correctness** ($\Pr = 1$ on every randomness branch), **perfect one-server view indistinguishability**, and **joint worst-case resource bounds** across all six tracked resources under `pir-server-work-v1`:

$$\alpha := \frac{925928797113358207889802671746453463180187823658606825593541088}{1191201012327789875480110441692446350823109940294897521174813575} \approx 0.7773069259771287597\dots,$$

$$T(n) = O(n^\alpha), \quad S(n) = O(n\sqrt{\log_2 n}), \quad C(n) = O(n^\alpha), \quad P(n) = O(n(\log_2 n)^{7/2}), \quad U(n) = O(n^\alpha), \quad L(n) = O(n^\alpha),$$

with combined two-server storage $|D'_1| + |D'_2| = O(n\sqrt{\log_2 n})$ and `constant_probe_bound = null`.

### Relation to Published Work and Claimed Contribution

1. **Published foundations.** Multi-server IT-PIR (Chor–Goldreich–Kushilevitz–Sudan, FOCS 1995), PIR with preprocessing (Beimel–Ishai–Malkin, CRYPTO 2000), and geometric polynomial encodings (Woodruff–Yekhanin, CCC 2005) led to Henzinger–Ragavan (EUROCRYPT 2026; ePrint 2025/2008), achieving $S(n) = O(n\sqrt{\log_2 n})$ and $T, C, U, L = O(n^{0.82})$ (asymptotically $n^{H(1/4)+o(1)} \approx n^{0.81128}$ via multilinear finite differences), and Henzinger–Ragavan (arXiv:2611.11859, 2026), achieving $n+1$ bits/server and $O(n^{0.82})$ probes via modular forms.
2. **Track lineage.** Subsequent constructions over $\mathbb{F}_3$-Walsh transforms reduced the online exponent to $\frac{1}{2}\log_2 3 \approx 0.79248$ via punctured flats, then to $\approx 0.79055$ via covering-code folding and weight-filtered polynomial-tail interpolation (with linear storage via constant-capped balanced weight bucketing), and recently to $0.779424$ via middle-layer hidden-label interpolation (`K1Z`) with $S(n) = O(n(\log_2 n)^2)$ and $P(n) = O(n(\log_2 n)^4)$.
3. **Novelty claimed here.** We strictly improve the primary scored online server-work index by **more than $0.00211$** (from $0.779424$ down to $\alpha \approx 0.777306925977$, as a pure power $O(n^\alpha)$ with no logarithmic factors) while simultaneously improving storage from $O(n(\log_2 n)^2)$ to **$O(n\sqrt{\log_2 n})$** and deterministic bit-RAM preprocessing from $O(n(\log_2 n)^4)$ to **$O(n(\log_2 n)^{7/2})$**. This is achieved by four coordinated innovations:
   - **Decoupled affine projection:** Choosing $A R = \Delta := \mathrm{diag}(y) G \oplus D_0$ and $A Z = \Delta(T_a Z) \oplus E_0$ decouples the hidden pivot digits $q_1^{(2)}$ completely from the masked suffix $s(q)$ (eliminating cross-slope coupling and simplifying both server queries to exact uniform distributions).
   - **Two-weight partial-Walsh bucketing at $\eta_H = 1/2$:** Filtering $\mathsf{F}(q_0; \alpha, \beta)$ jointly by $(|\alpha|, |\beta|)$ with exact hidden-pivot slope $\eta_H = 1/2$ makes the hidden-pivot generating-function factor $(y^{\kappa/2} + y^{-\kappa/2})^h$ completely independent of $|q_1^{(2)}|$, eliminating covering codes on the hidden pivot digits while cutting the hidden-digit price from $\approx 2^{0.9525 h}$ to $\approx 2^{0.9071 h}$.
   - **Closed-form 2D tilted-diamond centered Newton–Vandermonde interpolation:** An explicit 3-line telescoping identity yields exact $\mathbb{F}_3$ interpolation of $(-1)^{k_H + k_S}$ on the tilted diamond $c_H |k_H - \mu_H| + c_S |k_S - \mu_S| \le D/2$ with optimal weight ratio $\kappa = c_H / c_S \approx 1.2138$, pushing the exponent from $\approx 0.777392$ down to $\alpha \approx 0.777306925977$.
   - **Constant-capped 2D balanced weight bucketing + elementary $\binom{2h}{h} \ge 4^h/(2\sqrt{h})$:** Using $B_H, B_S \le B_0 = 10^{131}$ and a single-pass disjoint-2D-bucket tail bound (Lemma 4) keeps server storage at $O(2^m) = O(n\sqrt{\log_2 n})$ while certifying all 13 inequalities via a zero-powering `artanh` integer certificate (`certificate.md`).

---

## 1. Public Parameters, Middle-Layer Pivot Matrix $R$, and Balanced Bucketing

### 1.1 Label Length, Bit Conventions, and Canonical $\mathbb{F}_3$ Encoding

For any $n \ge 2$, define the label length $m = m(n)$ as the least integer $m \ge 1$ satisfying
$$2^m \ge 8 \lceil \sqrt{m} \rceil n.$$
Since $n \ge 2$ and $2^5 = 32 < 48 = 8\lceil \sqrt{5} \rceil \cdot 2 \le 64 = 2^6$, we have $m \ge 6$ for every $n \ge 2$. Moreover, for every $n \ge 2$:
- If $m = 6$, then $2^6 = 64 < 96 = 16\lceil\sqrt{6}\rceil \cdot 2 \le 16\lceil\sqrt{m}\rceil n$.
- If $m > 6$, minimality of $m$ gives $2^{m-1} < 8\lceil\sqrt{m-1}\rceil n \le 8\lceil\sqrt{m}\rceil n$, hence $2^m < 16\lceil\sqrt{m}\rceil n$.

Thus for every $n \ge 2$,
$$8\lceil\sqrt{m}\rceil n \le 2^m < 16\lceil\sqrt{m}\rceil n, \qquad m = \log_2 n + O(\log\log n) = O(\log_2 n), \qquad 2^m = O(n\sqrt{\log_2 n}).$$

We identify $\{0, \dots, 2^k - 1\}$ with $\mathbb{F}_2^k = \{0,1\}^k$ via standard binary expansion $x = \sum_{j=0}^{k-1} x_j 2^j$, with bitwise XOR $\oplus$, AND $\land$, complement $\overline{x}$, Hamming weight $|x| = \sum_j x_j$, support $\operatorname{supp}(x) = \{j : x_j = 1\}$ (also written $\mathrm{ones}(x)$), and inner product $\langle u, x \rangle = |u \land x| \in \mathbb{Z}_{\ge 0}$ (parity $\langle u, x \rangle_{\mathbb{F}_2} = \langle u, x \rangle \bmod 2$). Indices $i \in [n] = \{0, \dots, n - 1\}$ are zero-based (1-based shifts by $-1$ in $O(m)$ bit ops). Elements of $\mathbb{F}_3 = \{0, 1, 2\}$ are encoded canonically as 2-bit pairs: $0 \mapsto (0,0)$, $1 \mapsto (0,1)$, $2 \mapsto (1,0)$; $(1,1)$ is never produced.

### 1.2 Exact Rational Constants and Regime Selection

All 29 numerical constants — $\alpha, \alpha_0, \delta_0 = 1 - \alpha_0, t_H, t_N, B_0 = 10^{131}, \tau = 9/20, u_1 = 6/5, \kappa = c_H / c_S$ (with $c_H = \operatorname{num}(\kappa)$, $c_S = \operatorname{den}(\kappa)$ in lowest terms), $\lambda_S, \eta_S, y, v_S, \rho_H, \rho_0, \rho_1$, and auxiliary bounds $U_C, U_{v_H}, U_V, U_T, r_H^+, r_1^+, r_2^+, U_{M_H}, U_{M_1}, U_{M_2}, U_R, U_{A_2}, U_{A_3}$ — are fixed reduced rationals printed verbatim in `certificate.md`, Section 1, accompanied by zero-log checks `R1`–`R10` and cleared-denominator integer log inequalities `I1`–`I13`. In particular, $\frac{1}{5} < \delta_0 < \frac{1}{4}$ (`R9`) and $\varepsilon_{\mathrm{rem}} := \alpha - \alpha_0 - 8/B_0 > 10^{-129}$ (`R10`).

- **Small-$m$ fallback ($m < 64$):** a finite prefix of $n$ (every $n$ with $m < 64$ satisfies $n < 2^{64}$); handled by the trivial fallback in Section 4.2.
- **Active regime ($m \ge 64$):** set
  $$h := \left\lfloor \frac{\delta_0 m}{2} \right\rfloor, \qquad N := m - 2h, \qquad W_{\mathrm{cut}} := \left\lfloor \frac{9 N}{20} \right\rfloor, \qquad B_H := \min(B_0, h + 1), \qquad B_S := \min(B_0, N + 1).$$
  Since $\frac{1}{5} < \delta_0 < \frac{1}{4}$ and $m \ge 64$: $h \ge \lfloor 64/10 \rfloor = 6 \ge 1$, $2h \le \lfloor m/4 \rfloor$, $N = m - 2h \ge \lceil 3m/4 \rceil \ge 48$, and $2 \le 21 \le W_{\mathrm{cut}} < N$. Also
  $$\delta_0 m - 2 < 2h \le \delta_0 m, \qquad (1 - \delta_0) m \le N < (1 - \delta_0) m + 2.$$
  For every integer $w \in \{0, \dots, N\}$, define
  $$D(w) := \lfloor c_H \rho_H h + c_S(\rho_0 N + \rho_1 w) \rfloor \ge 0, \qquad s_{\max}(N, w) := \lfloor \lambda_S(N - w) \rfloor.$$

### 1.3 Proposition 0 (Constant-Capped Balanced Weight Bucketing)

**Proposition 0.** *For any integer $L \ge 1$ and $B := \min(B_0, L + 1)$, set $q_{\mathrm{sz}} := \lfloor (L + 1)/B \rfloor$, $r_{\mathrm{sz}} := (L + 1) \bmod B$, endpoints $b_q := q \cdot q_{\mathrm{sz}} + \min(q, r_{\mathrm{sz}})$ ($0 \le q \le B$), and buckets $\mathcal{B}_q := [b_q, b_{q+1}) \cap \mathbb{Z}$ ($0 \le q < B$). Then:*
1. *$0 = b_0 < b_1 < \dots < b_B = L + 1$, so $\mathcal{B}_0, \dots, \mathcal{B}_{B-1}$ are nonempty and partition $\{0, \dots, L\}$ disjointly.*
2. *Every $b \in \mathcal{B}_q$ satisfies $0 \le b - b_q \le \lfloor L/B \rfloor \le L/B_0$.*

*Proof.* Since $1 \le B \le L + 1$, $q_{\mathrm{sz}} \ge 1$, $0 \le r_{\mathrm{sz}} < B$, $b_0 = 0$, $b_B = B q_{\mathrm{sz}} + r_{\mathrm{sz}} = L + 1$, and $b_{q+1} - b_q = q_{\mathrm{sz}} + \mathbf{1}_{q < r_{\mathrm{sz}}} \ge 1$. For $b \in \mathcal{B}_q$, $b - b_q \le b_{q+1} - b_q - 1$: if $r_{\mathrm{sz}} = 0$ then $L + 1 = B q_{\mathrm{sz}}$ and $b - b_q \le q_{\mathrm{sz}} - 1 = \lfloor L/B \rfloor$; if $r_{\mathrm{sz}} \ge 1$ then $L = B q_{\mathrm{sz}} + (r_{\mathrm{sz}} - 1)$ and $b - b_q \le q_{\mathrm{sz}} = \lfloor L/B \rfloor$. Finally, $L + 1 \le B_0 \implies B = L + 1 \implies \lfloor L/B \rfloor = 0 \le L/B_0$, and $L + 1 > B_0 \implies B = B_0 \implies \lfloor L/B \rfloor \le L/B_0$. $\square$

We apply Proposition 0 independently to $L = h$ (yielding buckets $\mathcal{B}_0^H, \dots, \mathcal{B}_{B_H - 1}^H$ with endpoints $b_p^H$) and to $L = N$ (yielding buckets $\mathcal{B}_0^S, \dots, \mathcal{B}_{B_S - 1}^S$ with endpoints $b_q^S$).

### 1.4 Lemma 1 (Deterministic Middle-Layer Pivot Matrix $R$, Complement $Z$, and Label Bijection)

Let $\mathcal{M}_h := \{a \in \mathbb{F}_2^{2h} : |a| = h\}$ be the middle layer of $\{0,1\}^{2h}$ ($|\mathcal{M}_h| = \binom{2h}{h}$). For any $R \in \mathbb{F}_2^{2h \times h}$ and $a \in \mathcal{M}_h$, let $R_{\mathrm{ones}(a)} \in \mathbb{F}_2^{h \times h}$ be the $h \times h$ submatrix formed by the $h$ rows of $R$ indexed by $\mathrm{ones}(a)$ in increasing order, and let
$$\mathcal{V}_R := \big\{a \in \mathcal{M}_h : R_{\mathrm{ones}(a)} \text{ is invertible over } \mathbb{F}_2\big\}.$$

**Algorithm $\mathsf{BuildPivot}(h)$:**
1. Precompute exact integer weights $W_{\mathrm{inv}}(k) := 2^{\binom{h+1}{2}} \prod_{r=1}^{h - k} (1 - 2^{-r}) \in \mathbb{Z}_{\ge 1}$ for $k = 0, \dots, h$ (with empty product $1$ at $k = h$, so $W_{\mathrm{inv}}(k) = 2^{\binom{h+1}{2} - \binom{h-k+1}{2}} \prod_{r=1}^{h-k}(2^r - 1)$ is a positive integer of at most $h^2$ bits).
2. For each $a \in \mathcal{M}_h$, maintain an alive flag $\mathrm{alive}[a] := \mathrm{true}$, count $k[a] := 0$, and an RREF basis $U[a]$ of the $k[a]$ rows selected so far.
3. For row index $t = 0, 1, \dots, 2h - 1$:
   - For each candidate row $v \in \mathbb{F}_2^h$ in increasing integer order $0, \dots, 2^h - 1$, compute the exact integer score
     $$J(t, v) := \sum_{\substack{a \in \mathcal{M}_h \\ \mathrm{alive}[a]}} \begin{cases} W_{\mathrm{inv}}(k[a]) & \text{if } a_t = 0, \\ W_{\mathrm{inv}}(k[a] + 1) & \text{if } a_t = 1 \text{ and } v \notin \operatorname{span}(U[a]), \\ 0 & \text{if } a_t = 1 \text{ and } v \in \operatorname{span}(U[a]). \end{cases}$$
   - Let $r_t \in \mathbb{F}_2^h$ be the lexicographically first maximizer of $J(t, v)$. For each alive $a$ with $a_t = 1$: if $r_t \in \operatorname{span}(U[a])$ set $\mathrm{alive}[a] := \mathrm{false}$; else insert $r_t$ into $U[a]$ (maintaining RREF) and increment $k[a]$.
4. Set $R \in \mathbb{F}_2^{2h \times h}$ to have rows $r_0, \dots, r_{2h - 1}$, and $\mathcal{V}_R := \{a \in \mathcal{M}_h : \mathrm{alive}[a]\}$ (listed in increasing binary integer order).
5. Find the lexicographically first $h$ linearly independent rows $I_{\mathrm{piv}} \subseteq \{0, \dots, 2h - 1\}$ of $R$ via $\mathbb{F}_2$ Gaussian elimination, let $Z \in \mathbb{F}_2^{2h \times h}$ have columns $\{e_j : j \in \{0, \dots, 2h - 1\} \setminus I_{\mathrm{piv}}\}$ in increasing order of $j$, and compute $[Z \mid R]^{-1} \in \mathbb{F}_2^{2h \times 2h}$.

**Lemma 1.** *For every $m \ge 64$ ($h = \lfloor \delta_0 m / 2 \rfloor \ge 6$, $N = m - 2h$), $\mathsf{BuildPivot}(h)$ deterministically outputs $R, Z \in \mathbb{F}_2^{2h \times h}$ such that:*
1. *$|\mathcal{V}_R| \ge \frac{9}{32}\binom{2h}{h} > \frac{1}{4}\binom{2h}{h} \ge \frac{2^{2h}}{8\sqrt{h}} \ge \frac{2^{2h}}{8\lceil\sqrt{m}\rceil}$, hence $|\mathcal{V}_R| \cdot 2^N \ge \frac{2^m}{8\lceil\sqrt{m}\rceil} \ge n$.*
2. *$[Z \mid R] \in \mathbb{F}_2^{2h \times 2h}$ is invertible over $\mathbb{F}_2$.*
3. *The map $i \mapsto (a(i), s(i))$ defined by $\mathrm{idx}_a := \lfloor i / 2^N \rfloor$, $s(i) := i \bmod 2^N$, and $a(i) := \mathcal{V}_R[\mathrm{idx}_a]$ is a well-defined injection $[n] \hookrightarrow \mathcal{V}_R \times \mathbb{F}_2^N$.*

*Proof.* (1) For any alive $a \in \mathcal{M}_h$ at step $t$ with $a_t = 1$, $U[a]$ spans a $k[a]$-dimensional subspace of $\mathbb{F}_2^h$, so a uniformly random $v \in \mathbb{F}_2^h$ avoids $\operatorname{span}(U[a])$ with probability $1 - 2^{k[a] - h} = 1 - 2^{-(h - k[a])}$. Since $W_{\mathrm{inv}}(k) = (1 - 2^{-(h - k)}) W_{\mathrm{inv}}(k + 1)$, the average of $J(t, v)$ over all $v \in \mathbb{F}_2^h$ equals the previous step's score $J(t - 1, r_{t-1})$ (initially $|\mathcal{M}_h| W_{\mathrm{inv}}(0)$). Because $r_t$ maximizes $J(t, v)$, induction yields
$$2^{\binom{h+1}{2}} |\mathcal{V}_R| = J(2h - 1, r_{2h - 1}) \ge \binom{2h}{h} W_{\mathrm{inv}}(0) = 2^{\binom{h+1}{2}} \binom{2h}{h} \prod_{r=1}^h (1 - 2^{-r}).$$
Since $\prod_{r=1}^h (1 - 2^{-r}) = \frac{1}{2}\cdot\frac{3}{4}\prod_{r=3}^h(1 - 2^{-r}) > \frac{3}{8}(1 - \sum_{r=3}^\infty 2^{-r}) = \frac{9}{32} > \frac{1}{4}$, we obtain $|\mathcal{V}_R| > \frac{1}{4}\binom{2h}{h}$. Next, $\binom{2h}{h} \ge \frac{4^h}{2\sqrt{h}}$ holds for every $h \ge 1$ by induction: at $h = 1$, $\binom{2}{1} = 2 = \frac{4}{2\sqrt{1}}$, and for $h \to h + 1$,
$$\frac{\binom{2h+2}{h+1}}{\binom{2h}{h}} = 4\cdot\frac{2h + 1}{2h + 2} \ge 4\sqrt{\frac{h}{h + 1}} \iff (2h + 1)^2(h + 1) \ge 4h(h + 1)^2 \iff 4h^2 + 4h + 1 \ge 4h^2 + 4h.$$
Hence $|\mathcal{V}_R| \ge \frac{4^h}{8\sqrt{h}} = \frac{2^{2h}}{8\sqrt{h}} \ge \frac{2^{2h}}{8\lceil\sqrt{m}\rceil}$ (as $h < m$), and $|\mathcal{V}_R|\cdot 2^N \ge \frac{2^m}{8\lceil\sqrt{m}\rceil} \ge n$.

(2) Since $|\mathcal{V}_R| \ge 1$, $R$ has at least one invertible $h \times h$ submatrix, so $\operatorname{rank}_{\mathbb{F}_2}(R) = h$ and $I_{\mathrm{piv}}$ has size $h$. If $Z x_0 \oplus R x_1 = 0$, restricting to rows $I_{\mathrm{piv}}$ gives $R_{I_{\mathrm{piv}}} x_1 = 0$ (since $Z$ is zero on $I_{\mathrm{piv}}$), forcing $x_1 = 0$, and then $Z x_0 = 0$ forces $x_0 = 0$ (as columns of $Z$ are distinct standard basis vectors). Thus $[Z \mid R]$ is invertible. (3) Immediate from $|\mathcal{V}_R|\cdot 2^N \ge n$. $\square$

---

## 2. Deterministic 5-Block Greedy Suffix Covering Codes

For each integer $\ell \ge 0$, let $R_{\mathrm{cov}}(\ell) := \lfloor \lambda_S \ell \rfloor$ and define the deterministic greedy covering code $\mathcal{C}(\ell) \subseteq \{0,1\}^\ell$: set $\mathcal{C}(0) := \{0\}$, and for $\ell \ge 1$ initialize $U := \{0,1\}^\ell$, $\mathcal{C}(\ell) := \emptyset$, and while $U \neq \emptyset$ append the lexicographically first $c^* \in \{0,1\}^\ell$ maximizing $|\{x \in U : |x \oplus c| \le R_{\mathrm{cov}}(\ell)\}|$ and remove $\{x \in U : |x \oplus c^*| \le R_{\mathrm{cov}}(\ell)\}$ from $U$. Set $C_{\mathrm{cov}}(\lambda_S) := 2\lambda_S^{\lambda_S}(1 - \lambda_S)^{1 - \lambda_S}$.

**Proposition 1 (Stirling-Free Covering-Code Bound).** *For every integer $\ell \ge 0$, $\mathcal{C}(\ell)$ covers $\{0,1\}^\ell$ within Hamming radius $R_{\mathrm{cov}}(\ell) = \lfloor \lambda_S \ell \rfloor$ and satisfies $|\mathcal{C}(\ell)| \le 8(\ell + 1)^2 C_{\mathrm{cov}}(\lambda_S)^\ell$.*

*Proof.* Coverage holds upon termination, and $|\mathcal{C}(0)| = 1 \le 8$. Fix $\ell \ge 1$, $R_{\mathrm{cov}} := \lfloor \lambda_S \ell \rfloor$, and $V := \sum_{j=0}^{R_{\mathrm{cov}}} \binom{\ell}{j} \ge \binom{\ell}{R_{\mathrm{cov}}}$. By the Stein–Lovász–Johnson averaging bound, after $t$ steps at most $U_t \le 2^\ell(1 - V/2^\ell)^t \le 2^\ell e^{-tV/2^\ell}$ points remain uncovered; at $t_0 := \lceil(2^\ell/V)\ln(2^\ell)\rceil$, $U_{t_0} \le 1$, so at most one additional step finishes, giving $|\mathcal{C}(\ell)| \le t_0 + 1 < \frac{2^\ell}{V}\ell\ln 2 + 2 \le (\ell + 2)2^\ell/V$ (using $\ln 2 < 1$ and $2^\ell/V \ge 1$).

Set $p_k := \binom{\ell}{k}\lambda_S^k(1-\lambda_S)^{\ell-k}$; since $\sum_{k=0}^\ell p_k = 1$, its unimodal maximizer $k^* = \lfloor \lambda_S(\ell+1)\rfloor$ satisfies $p_{k^*} \ge \frac{1}{\ell+1}$. By `R1` ($2/5 < \lambda_S < 1/2$), $k^* \in \{R_{\mathrm{cov}}, R_{\mathrm{cov}} + 1\}$. If $k^* = R_{\mathrm{cov}}$, $p_{R_{\mathrm{cov}}} \ge \frac{1}{\ell+1} > \frac{1}{2(\ell+1)}$; if $k^* = R_{\mathrm{cov}} + 1$, then $R_{\mathrm{cov}} + 1 \le \ell$, $R_{\mathrm{cov}} + 1 > \lambda_S \ell$, and $\ell - R_{\mathrm{cov}} \le \ell$, so $\frac{p_{R_{\mathrm{cov}}}}{p_{R_{\mathrm{cov}}+1}} = \frac{R_{\mathrm{cov}}+1}{\ell - R_{\mathrm{cov}}}\frac{1-\lambda_S}{\lambda_S} > 1 - \lambda_S > \frac{1}{2}$, again giving $p_{R_{\mathrm{cov}}} > \frac{1}{2(\ell+1)}$. Finally, since $1 < \frac{1-\lambda_S}{\lambda_S} < \frac{3}{2} < 2$ (`R1`) and $0 \le \lambda_S \ell - R_{\mathrm{cov}} < 1$, we have $\lambda_S^{R_{\mathrm{cov}}}(1-\lambda_S)^{\ell - R_{\mathrm{cov}}} < 2\lambda_S^{\lambda_S\ell}(1-\lambda_S)^{(1-\lambda_S)\ell}$, so $V > \frac{1}{4(\ell+1)}\lambda_S^{-\lambda_S\ell}(1-\lambda_S)^{-(1-\lambda_S)\ell}$. Substituting into Step 1 and using $\ell + 2 \le 2(\ell + 1)$ yields $|\mathcal{C}(\ell)| \le 8(\ell+1)^2 C_{\mathrm{cov}}(\lambda_S)^\ell$. $\square$

### 2.1 Deterministic 5-Block Suffix Folding $\mathsf{Fold}_5$

For any coordinate subset $S \subseteq \{0, \dots, N - 1\}$ of size $L = |S|$ (ordered increasingly), partition $S$ into five consecutive blocks $S^{(0)}, \dots, S^{(4)}$ of sizes $\ell_j(L) := \lfloor (L + j)/5 \rfloor$ ($\sum_{j=0}^4 \ell_j(L) = L$, $\ell_j(L) \le \lceil N/5 \rceil$). Define $\mathcal{A}_S := \{a_S \in \mathbb{F}_2^N : \operatorname{supp}(a_S) \subseteq S,\; a_S|_{S^{(j)}} \in \mathcal{C}(\ell_j(L))\;\forall j\}$, indexed canonically by $\mathrm{idx}_S \in \{0, \dots, K_S(N, N - L) - 1\}$ in mixed-radix order, where $K_S(N, w) := \prod_{j=0}^4 |\mathcal{C}(\ell_j(N - w))|$. Given $x \in \mathbb{F}_2^N$ with $\operatorname{supp}(x) \subseteq S$, $\mathsf{Fold}_5(S, x)$ picks the first $c_j \in \mathcal{C}(\ell_j(L))$ within radius $R_{\mathrm{cov}}(\ell_j(L))$ of $x|_{S^{(j)}}$ for each $j$, assembles $a_S \in \mathcal{A}_S$, sets $x_S^* := x \oplus a_S$, and outputs $(a_S, x_S^*, \mathrm{idx}_S(a_S))$. Then $x = a_S \oplus x_S^*$, $\operatorname{supp}(x_S^*) \subseteq S$, $|x_S^*| \le \lfloor \lambda_S L \rfloor = s_{\max}(N, N - L)$, and by Proposition 1 and `I1` ($C_{\mathrm{cov}}(\lambda_S) < U_C$),
$$K_S(N, w) \le 8^5 \prod_{j=0}^4 (\ell_j(N - w) + 1)^2 U_C^{\ell_j(N - w)} \le 32768(N + 1)^{10} U_C^{N - w}.$$

---

## 3. Deterministic Preprocessing $\mathsf{Preprocess}(DB)$

We number the two servers Server 1 and Server 2 (matching `rules.md`, producing $(D'_1, D'_2)$). Original $DB$ is discarded after setup.

- **Fallback ($m < 64$):** set $D'_1 := \varepsilon$ (0 bits) and $D'_2 := DB$ ($n$ bits).
- **Active ($m \ge 64$):**
  1. Run $\mathsf{BuildPivot}(h)$ (Lemma 1) to obtain $R, Z \in \mathbb{F}_2^{2h \times h}$, $[Z \mid R]^{-1}$, and $\mathcal{V}_R$.
  2. Build the 1-bit database table $f : \mathbb{F}_2^{2h} \times \mathbb{F}_2^N \to \{0, 1\}$ ($2^m$ bits) by setting $f(a(i), s(i)) := DB[i]$ for all $i \in \{0, \dots, n - 1\}$ and $f(q, s) := 0$ for all other $(q, s) \in \mathbb{F}_2^{2h} \times \mathbb{F}_2^N$.
  3. Build the basis-transformed 1-bit table $\tilde{f} : \mathbb{F}_2^h \times \mathbb{F}_2^h \times \mathbb{F}_2^N \to \{0, 1\}$ ($2^m$ bits) defined by
     $$\tilde{f}(q_0, q_1, s) := f(Z q_0 \oplus R q_1, s).$$
  4. **Server 2 tables ($D'_2 = (\mathsf{W}, \mathsf{F})$):**
     - Full $m$-bit $\mathbb{F}_3$-Walsh transform $\mathsf{W} : \mathbb{F}_2^{2h} \times \mathbb{F}_2^N \to \mathbb{F}_3$ ($2 \cdot 2^m$ bits):
       $$\mathsf{W}(\omega, \beta) := \sum_{q \in \mathbb{F}_2^{2h}} \sum_{s \in \mathbb{F}_2^N} (-1)^{\langle \omega, q \rangle + \langle \beta, s \rangle} f(q, s) \bmod 3.$$
     - Partial $(h + N)$-bit $\mathbb{F}_3$-Walsh transform $\mathsf{F} : \mathbb{F}_2^h \times \mathbb{F}_2^h \times \mathbb{F}_2^N \to \mathbb{F}_3$ ($2 \cdot 2^m$ bits), leaving $q_0 \in \mathbb{F}_2^h$ untransformed:
       $$\mathsf{F}(q_0;\, \alpha, \beta) := \sum_{q_1 \in \mathbb{F}_2^h} \sum_{s \in \mathbb{F}_2^N} (-1)^{\langle \alpha, q_1 \rangle + \langle \beta, s \rangle} \tilde{f}(q_0, q_1, s) \bmod 3.$$
  5. **Server 1 tables ($D'_1 = (\tilde{f}, \{\mathsf{T}^{(p, q)}\})$):**
     Store $\tilde{f}$ ($2^m$ bits) and, for every $(p, q) \in \{0, \dots, B_H - 1\} \times \{0, \dots, B_S - 1\}$, compute the unnormalized 2D weight-bucketed inverse $\mathbb{F}_3$-Walsh table $\mathsf{T}^{(p, q)} : \mathbb{F}_2^h \times \mathbb{F}_2^h \times \mathbb{F}_2^N \to \mathbb{F}_3$ ($2 \cdot 2^m$ bits each):
     $$\mathsf{T}^{(p, q)}(q_0;\, q_1, s) := \sum_{\substack{\alpha \in \mathbb{F}_2^h \\ |\alpha| \in \mathcal{B}_p^H}} \sum_{\substack{\beta \in \mathbb{F}_2^N \\ |\beta| \in \mathcal{B}_q^S}} (-1)^{\langle \alpha, q_1 \rangle + \langle \beta, s \rangle} \mathsf{F}(q_0;\, \alpha, \beta) \bmod 3.$$

Each Walsh transform is computed deterministically via the standard $k$-stage Cooley–Tukey / Stockham $\mathbb{F}_3$-FWHT butterfly algorithm (20 Boolean ops per canonical 2-bit $\mathbb{F}_3$ butterfly, $k \cdot 2^{k-1}$ butterflies per $2^k$-entry transform).

**Storage and Preprocessing Lemma (Summary; full accounting in Section 9).** For $m \ge 64$, $|D'_1| = (2 B_H B_S + 1)2^m \le (2 B_0^2 + 1)2^m = O(n\sqrt{\log_2 n})$, $|D'_2| = 4 \cdot 2^m = O(n\sqrt{\log_2 n})$, total two-server storage $|D'_1| + |D'_2| \le (2 B_0^2 + 5)2^m = O(n\sqrt{\log_2 n})$, and deterministic explicit-address bit-RAM preprocessing runs in $P(n) = O(m^3 2^m) = O(n(\log_2 n)^{7/2})$ bit operations.

---

## 4. Complete Online Protocol Specification

All online algorithms are deterministic given the client's fresh uniform query randomness.

### 4.1 Common Online Setup

For $m \ge 64$, Server 1, Server 2, and Client deterministically compute $m, h, N, W_{\mathrm{cut}}, B_H, B_S$, bucket endpoints $b_p^H, b_q^S$, degrees $D(w)$, $s_{\max}(N, w)$, the 5-block suffix covering codes $\mathcal{C}(0), \dots, \mathcal{C}(\lceil N/5 \rceil)$ (Section 2), and the deterministic erasure matrix $G = \mathsf{BuildCode}_G(h, N) \in \mathbb{F}_2^{N \times h}$ (Section 8). For each $u \in \mathbb{F}_2^h \setminus \{0\}$, set $g_u := G u \in \mathbb{F}_2^N$, $w_u := |g_u|$, $S_u := \{0, \dots, N - 1\} \setminus \operatorname{supp}(g_u)$ (ordered increasingly), and partition $\mathbb{F}_2^h \setminus \{0\}$ into
$$U_{\mathrm{heavy}} := \{u \neq 0 : w_u \ge W_{\mathrm{cut}}\}, \qquad U_{\mathrm{light}} := \{u \neq 0 : 0 \le w_u < W_{\mathrm{cut}}\}.$$
Additionally, **only the Client** runs $\mathsf{BuildPivot}(h)$ (Lemma 1) to obtain $R, Z, [Z \mid R]^{-1}, \mathcal{V}_R$.

### 4.2 Fallback Mode ($m < 64$)

- $\mathsf{Query}(n, i)$: $st := i$, $q_{\mathrm{S1}} := \varepsilon$, $q_{\mathrm{S2}} := \varepsilon$.
- $\mathsf{Answer}_1$: $a_1 := \varepsilon$ (0 probes, 0 bits).
- $\mathsf{Answer}_2$: read and output all $n$ bits of $D'_2 = DB$.
- $\mathsf{Reconstruct}(n, i, st, a_1, a_2)$: output bit $a_2[i] = DB[i]$.

### 4.3 Active Mode ($m \ge 64$)

#### $\mathsf{Query}(n, i)$

1. Map $i \mapsto (a, s_i) := (a(i), s(i)) \in \mathcal{V}_R \times \mathbb{F}_2^N$ (Lemma 1).
2. Compute $(a_0, a_1) := [Z \mid R]^{-1} a \in \mathbb{F}_2^h \times \mathbb{F}_2^h$ (so $a = Z a_0 \oplus R a_1$).
3. Compute $(R_{\mathrm{ones}(a)})^{-1} \in \mathbb{F}_2^{h \times h}$ and form the $h \times 2h$ matrix $T_a$ defined by $T_a v := (R_{\mathrm{ones}(a)})^{-1} v_{\mathrm{ones}(a)}$ (so $T_a R = I_h$). Compute $M_a := T_a Z \in \mathbb{F}_2^{h \times h}$ and $c_a := T_a a \in \mathbb{F}_2^h$.
4. Sample fresh uniform independent binary randomness:
   $$y \leftarrow \mathbb{F}_2^N, \qquad D_0 \leftarrow \mathbb{F}_2^{N \times h}, \qquad E_0 \leftarrow \mathbb{F}_2^{N \times h}, \qquad M_1 \leftarrow \mathbb{F}_2^{h \times h}, \qquad c_1 \leftarrow \mathbb{F}_2^h.$$
5. Compute the decoupled projection and share values:
   $$r_{\mathrm{eff}} := s_i \oplus y \oplus E_0 a_0 \in \mathbb{F}_2^N, \qquad M_2 := M_a \oplus M_1 \in \mathbb{F}_2^{h \times h}, \qquad c_2 := c_a \oplus c_1 \in \mathbb{F}_2^h,$$
   $$\Delta := \mathrm{diag}(y) G \oplus D_0 \in \mathbb{F}_2^{N \times h}, \qquad A_Z := \Delta M_a \oplus E_0 \in \mathbb{F}_2^{N \times h}, \qquad A := [A_Z \mid \Delta] \cdot [Z \mid R]^{-1} \in \mathbb{F}_2^{N \times 2h}.$$
6. Output $st := (a, s_i, r_{\mathrm{eff}}, y, D_0, E_0, M_1, c_1, M_2, c_2, A)$, query $q_{\mathrm{S1}} := (r_{\mathrm{eff}}, E_0, D_0, M_1, c_1)$ to Server 1, and query $q_{\mathrm{S2}} := (y, A, M_2, c_2)$ to Server 2.

#### $\mathsf{Answer}_1(n, D'_1, q_{\mathrm{S1}})$

Server 1 emits $a_1 = a_1^{\mathrm{heavy}} \parallel a_1^{\mathrm{light}}$:
1. **Heavy section ($a_1^{\mathrm{heavy}}$):** For each $u \in U_{\mathrm{heavy}}$ (increasing integer order of $u \in \{1, \dots, 2^h - 1\}$) and each $q_0 \in \mathbb{F}_2^h$ (increasing integer order), set $s^{(1)}(q_0, u) := r_{\mathrm{eff}} \oplus E_0 q_0 \oplus D_0 u$. For each $q_1 \in \mathbb{F}_2^h$ (increasing order) and each $x \in \mathbb{F}_2^N$ with $\operatorname{supp}(x) \subseteq S_u$ (increasing order of the $(N - w_u)$-bit integer $x|_{S_u}$), probe and append the 1-bit value $\tilde{f}(q_0, q_1, s^{(1)}(q_0, u) \oplus x)$.
2. **Light section ($a_1^{\mathrm{light}}$):** For each $u \in U_{\mathrm{light}}$ (increasing $u$, $L_S := N - w_u$, $D_u := D(w_u)$) and each $q_0 \in \mathbb{F}_2^h$ (increasing $q_0$):
   Set $q_1^{(1)}(q_0, u) := u \oplus M_1 q_0 \oplus c_1$ and $s^{(1)}(q_0, u) := r_{\mathrm{eff}} \oplus E_0 q_0 \oplus D_0 u$.
   - For each center $a_S \in \mathcal{A}_{S_u}$ in canonical mixed-radix index order $\mathrm{idx}_S \in \{0, \dots, K_S(N, w_u) - 1\}$:
     - For each integer $t_H = 0, 1, \dots, \min(h, \lfloor D_u / c_H \rfloor)$:
       - For each integer $t_S = 0, 1, \dots, \min(L_S, \lfloor (D_u - c_H t_H) / c_S \rfloor)$:
         - For each $t_H$-subset $e_H \subseteq \{0, \dots, h - 1\}$ in lexicographic order and each $t_S$-subset $e_S \subseteq S_u$ in lexicographic order:
           - For $p = 0, \dots, B_H - 1$ and $q = 0, \dots, B_S - 1$:
             - Probe and append the 2-bit value $\mathsf{T}^{(p, q)}\big(q_0;\; q_1^{(1)}(q_0, u) \oplus e_H,\; s^{(1)}(q_0, u) \oplus a_S \oplus e_S\big)$.

#### Tilted-Diamond Tail Definition and $\mathsf{Answer}_2(n, D'_2, q_{\mathrm{S2}})$

For any $u \in U_{\mathrm{light}}$ ($D_u = D(w_u)$), folded suffix $x_S^* \in \mathbb{F}_2^N$ ($\operatorname{supp}(x_S^*) = A_S \subseteq S_u$, $s_S = |x_S^*| \le s_{\max}(N, w_u)$), and hidden pivot share $q_1^{(2)} \in \mathbb{F}_2^h$ ($\operatorname{supp}(q_1^{(2)}) = A_H$, $s_H = |q_1^{(2)}|$), writing $\eta_S = p_\eta / q_\eta$ in reduced form, define for every $(p, q) \in [B_H] \times [B_S]$ the integer centers
$$\mu_H(p, s_H) := \left\lfloor \frac{2 s_H + 2 b_p^H - h}{4} \right\rfloor, \qquad \mu_S(q, s_S) := \left\lfloor \frac{q_\eta s_S + p_\eta(2 b_q^S - N)}{2 q_\eta} \right\rfloor,$$
and the 2D tilted-diamond tail set
$$\mathcal{T}_{p, q}(q_1^{(2)}, x_S^*, u) := \Big\{(\alpha, \beta) \in \mathbb{F}_2^h \times \mathbb{F}_2^N : |\alpha| \in \mathcal{B}_p^H,\; |\beta| \in \mathcal{B}_q^S,\; c_H \big|\langle \alpha, q_1^{(2)} \rangle - \mu_H\big| + c_S \big|\langle \beta, x_S^* \rangle - \mu_S\big| > \lfloor D_u / 2 \rfloor \Big\}.$$

Server 2 emits $a_2 = a_2^{\mathrm{proj}} \parallel a_2^{\mathrm{tail}}$:
1. **Projection section ($a_2^{\mathrm{proj}}$):** For every $\beta \in \mathbb{F}_2^N$ in increasing integer order, compute $\omega(\beta) := A^T \beta \in \mathbb{F}_2^{2h}$, probe $\mathsf{W}(\omega(\beta), \beta)$ (2 bits), and append it ($2 \cdot 2^N$ bits).
2. **Tail section ($a_2^{\mathrm{tail}}$):** For each $u \in U_{\mathrm{light}}$ (increasing $u$), set $y_u := y \land \overline{g_u}$ and run $(a_S, x_S^*, \mathrm{idx}_S) := \mathsf{Fold}_5(S_u, y_u)$. Then for each $q_0 \in \mathbb{F}_2^h$ (increasing $q_0$), set $q_1^{(2)} := M_2 q_0 \oplus c_2$ and run $\mathsf{EmitTail2D}(q_0, u, q_1^{(2)}, x_S^*)$:
   - Loop over $p = 0, \dots, B_H - 1$, $q = 0, \dots, B_S - 1$, $b_H \in \mathcal{B}_p^H$, $b_S \in \mathcal{B}_q^S$, $k_H \in \{0, \dots, s_H\}$, $k_S \in \{0, \dots, s_S\}$ satisfying $c_H |k_H - \mu_H(p, s_H)| + c_S |k_S - \mu_S(q, s_S)| > \lfloor D_u / 2 \rfloor$:
     - Set $j_H := b_H - k_H$ and $j_S := b_S - k_S$. If $0 \le j_H \le h - s_H$ and $0 \le j_S \le N - s_S$:
       - Iterate lexicographically over all $k_H$-subsets $I_{A_H} \subseteq A_H$, $j_H$-subsets $I_{\bar{A}_H} \subseteq \bar{A}_H$, $k_S$-subsets $I_{A_S} \subseteq A_S$, and $j_S$-subsets $I_{\bar{A}_S} \subseteq \bar{A}_S$; form $(\alpha, \beta)$ with $\operatorname{supp}(\alpha) = I_{A_H} \cup I_{\bar{A}_H}$ and $\operatorname{supp}(\beta) = I_{A_S} \cup I_{\bar{A}_S}$, probe $\mathsf{F}(q_0; \alpha, \beta)$ (2 bits), and append it.

#### $\mathsf{Reconstruct}(n, i, st, a_1, a_2)$

1. Precompute the $(3m + 2) \times (3m + 2)$ Pascal triangle modulo 3 (with $\binom{a}{b} = 0$ for $0 \le a < b$), defining $\binom{A}{d} \bmod 3$ for any $A \in [-2m, 2m]$ and $0 \le d \le m$ via $\binom{A}{0} = 1$ and $\binom{A}{d} = (-1)^d \binom{-A + d - 1}{d} \bmod 3$ when $A < 0$. (Since $\kappa < 5/4$ and $\rho_H, \rho_0, \rho_1 < 1/2$ by `R3`–`R4`, $D_u / c_S < \frac{5}{8} h + N < m$, so every index $j_H, j_S \le m$, $0 \le d \le m$, $|\mu_H|, |\mu_S| \le m$, $A = \lfloor j/2 \rfloor - \mu \in [-m, \frac{3}{2}m] \subseteq [-2m, 2m]$, and $-A + d - 1 < 3m + 2$.)
2. Compute exact starting bit-offsets: $\mathrm{base}_u^{\mathrm{heavy}} := \sum_{u' \in U_{\mathrm{heavy}},\, u' < u} 2^{2h + N - w_{u'}}$ within $a_1^{\mathrm{heavy}}$ (with $|a_1^{\mathrm{heavy}}| = \sum_{u \in U_{\mathrm{heavy}}} 2^{2h + N - w_u}$), and $\mathrm{base}_u^{\mathrm{light}} := \sum_{u' \in U_{\mathrm{light}},\, u' < u} 2^h K_S(N, w_{u'}) \cdot 2 B_H B_S \operatorname{Vol}_{c_H, c_S}(h, N - w_{u'}, D_{u'})$ within $a_1^{\mathrm{light}}$ (where $a_1^{\mathrm{light}}$ starts at bit $|a_1^{\mathrm{heavy}}|$ of $a_1$, and each $(q_0, \mathrm{idx}_S)$ block has size $2 B_H B_S \operatorname{Vol}_{c_H, c_S}(h, N - w_u, D_u)$ bits, with $\operatorname{Vol}_{c_H, c_S}(h, L_S, D) := \sum_{c_H t_H + c_S t_S \le D} \binom{h}{t_H}\binom{L_S}{t_S}$).
3. **Projection sum ($\Sigma_{\mathrm{proj}}$):** Read $a_2^{\mathrm{proj}} = a_2[0 : 2 \cdot 2^N]$ in order of $\beta \in \mathbb{F}_2^N$ and compute
   $$\Sigma_{\mathrm{proj}} := (-1)^N \sum_{\beta \in \mathbb{F}_2^N} (-1)^{\langle A^T \beta, a \rangle + \langle \beta, s_i \rangle} \mathsf{W}(A^T \beta, \beta) \bmod 3.$$
4. **Heavy corrections ($S_{\mathrm{heavy}}$):** Initialize $S_{\mathrm{heavy}} := 0 \in \mathbb{F}_3$. For each $u \in U_{\mathrm{heavy}}$ and $q_0 \in \mathbb{F}_2^h$, set $q_1 := u \oplus (M_1 \oplus M_2) q_0 \oplus (c_1 \oplus c_2)$ and $y_u := y \land \overline{g_u}$, read the single bit $\tilde{f}(q_0, q_1, s^{(1)}(q_0, u) \oplus y_u)$ at offset $\mathrm{base}_u^{\mathrm{heavy}} + ((q_0 \cdot 2^h + q_1) \cdot 2^{N - w_u} + \mathrm{int}(y_u|_{S_u}))$ in $a_1^{\mathrm{heavy}}$, and add it modulo 3 to $S_{\mathrm{heavy}}$.
5. **Light corrections ($S_{\mathrm{light}}$):** Initialize $S_{\mathrm{light}} := 0 \in \mathbb{F}_3$ and place a stream cursor at bit $2 \cdot 2^N$ of $a_2$. For each $u \in U_{\mathrm{light}}$ (increasing $u$): compute $(a_S, x_S^*, \mathrm{idx}_S) := \mathsf{Fold}_5(S_u, y \land \overline{g_u})$, $A_S := \operatorname{supp}(x_S^*)$, $s_S := |x_S^*|$, $D_u := D(w_u)$. For each $q_0 \in \mathbb{F}_2^h$ (increasing $q_0$):
   - Set $q_1^{(1)} := u \oplus M_1 q_0 \oplus c_1$, $q_1^{(2)} := M_2 q_0 \oplus c_2$, $s_{\mathrm{base}} := r_{\mathrm{eff}} \oplus E_0 q_0 \oplus D_0 u \oplus a_S$, $A_H := \operatorname{supp}(q_1^{(2)})$, $s_H := |q_1^{(2)}|$, $t_H^{\max} := \min(s_H, \lfloor D_u / c_H \rfloor)$, $t_S^{\max} := \min(s_S, \lfloor D_u / c_S \rfloor)$.
   - Initialize $S_{\mathrm{poly}} := S_{\mathrm{tail}} := 0 \in \mathbb{F}_3$; for each $(p, q) \in [B_H] \times [B_S]$, set $\mu_H := \mu_H(p, s_H)$, $\mu_S := \mu_S(q, s_S)$, and compute over $\mathbb{F}_3$ (using the mod-3 signed binomial table) for $0 \le t_H, a_H \le t_H^{\max}$ and $0 \le t_S, a_S \le t_S^{\max}$:
     $$C_{p,q}(t_H, t_S) := (-1)^{\mu_H + \mu_S} \sum_{\substack{j_H \ge t_H,\, j_S \ge t_S \\ c_H j_H + c_S j_S \le D_u}} (-1)^{\lfloor j_H/2 \rfloor + j_H + \lfloor j_S/2 \rfloor + j_S} \binom{\lfloor j_H/2 \rfloor - \mu_H}{j_H - t_H}\binom{\lfloor j_S/2 \rfloor - \mu_S}{j_S - t_S} \bmod 3,$$
     $$\alpha_{p,q}(a_H, a_S) := (-1)^{a_H + a_S} \sum_{t_H = a_H}^{t_H^{\max}} \sum_{t_S = a_S}^{t_S^{\max}} (-1)^{t_H + t_S} C_{p,q}(t_H, t_S) \binom{s_H - a_H}{t_H - a_H}\binom{s_S - a_S}{t_S - a_S} \bmod 3,$$
     and $Q_{p,q}(k_H, k_S) := \sum_{t_H=0}^{t_H^{\max}} \sum_{t_S=0}^{t_S^{\max}} C_{p,q}(t_H, t_S) \binom{k_H}{t_H}\binom{k_S}{t_S} \bmod 3$ for all $0 \le k_H \le s_H$, $0 \le k_S \le s_S$.
   - *Polynomial part ($S_{\mathrm{poly}}$):* Jump to bit offset $|a_1^{\mathrm{heavy}}| + \mathrm{base}_u^{\mathrm{light}} + (q_0 \cdot K_S(N, w_u) + \mathrm{idx}_S) \cdot 2 B_H B_S \operatorname{Vol}_{c_H, c_S}(h, N - w_u, D_u)$ in $a_1$, and scan all $(t_H, t_S, e_H, e_S)$ in lockstep with Server 1: if $e_H \subseteq A_H$ and $e_S \subseteq A_S$, read $\mathsf{T}^{(p,q)}$ for all $(p, q)$ and add $\alpha_{p,q}(t_H, t_S) \cdot \mathsf{T}^{(p,q)}$ mod 3 to $S_{\mathrm{poly}}$; else advance the cursor by $2 B_H B_S$ bits.
   - *Tail part ($S_{\mathrm{tail}}$):* Run the exact loop of $\mathsf{EmitTail2D}(q_0, u, q_1^{(2)}, x_S^*)$ reading each 2-bit $\mathsf{F}(q_0; \alpha, \beta)$ from `cursor` and adding $(-1)^{\langle \alpha, q_1^{(1)} \rangle + \langle \beta, s_{\mathrm{base}} \rangle}((-1)^{k_H + k_S} - Q_{p,q}(k_H, k_S)) \mathsf{F}(q_0; \alpha, \beta) \bmod 3$ to $S_{\mathrm{tail}}$.
   - Add $(-1)^{h + N}(S_{\mathrm{poly}} + S_{\mathrm{tail}}) \bmod 3$ to $S_{\mathrm{light}}$.
6. Output $(\Sigma_{\mathrm{proj}} - S_{\mathrm{heavy}} - S_{\mathrm{light}}) \bmod 3 \in \{0, 1\}$.

---

## 5. Perfect Correctness Proof

### 5.1 Lemma 2 (Decoupled Affine Projection & Middle-Layer Zero-Tag Isolation)

**Lemma 2.** *For every active $m \ge 64$, every $i \in [n]$ with $(a, s_i) = (a(i), s(i)) \in \mathcal{V}_R \times \mathbb{F}_2^N$, and every query randomness $(y, D_0, E_0, M_1, c_1)$:*
1. *$T_a R = I_h$, and for every $q \in \mathbb{F}_2^{2h}$ with $T_a(q \oplus a) = 0$ and $q \neq a$, we have $f(q, s) = 0$ for all $s \in \mathbb{F}_2^N$.*
2. *Writing $q = Z q_0 \oplus R q_1$, the map $(q_0, u) \mapsto q(q_0, u) := Z q_0 \oplus R(u \oplus M_a q_0 \oplus c_a)$ is a bijection between $\mathbb{F}_2^h \times (\mathbb{F}_2^h \setminus \{0\})$ and $\{q \in \mathbb{F}_2^{2h} : T_a(q \oplus a) \neq 0\}$.*
3. *For every $(q_0, u) \in \mathbb{F}_2^h \times (\mathbb{F}_2^h \setminus \{0\})$, letting $q = q(q_0, u)$, $q_1 = u \oplus M_a q_0 \oplus c_a = q_1^{(1)}(q_0, u) \oplus q_1^{(2)}(q_0)$, and $s(q) := s_i \oplus A(q \oplus a)$, we have the exact decoupled identity*
   $$s(q) = \big(r_{\mathrm{eff}} \oplus E_0 q_0 \oplus D_0 u\big) \;\oplus\; \big(y \land \overline{g_u}\big) = s^{(1)}(q_0, u) \oplus y_u.$$
4. *Over $\mathbb{F}_3$,*
   $$DB[i] \equiv (-1)^N \sum_{\beta \in \mathbb{F}_2^N} (-1)^{\langle A^T\beta, a \rangle + \langle \beta, s_i \rangle} \mathsf{W}(A^T\beta, \beta) - \sum_{u \in \mathbb{F}_2^h \setminus \{0\}} \sum_{q_0 \in \mathbb{F}_2^h} \tilde{f}\big(q_0,\; q_1^{(1)}(q_0, u) \oplus q_1^{(2)}(q_0),\; s^{(1)}(q_0, u) \oplus y_u\big) \pmod 3.$$

*Proof.*
1. By definition $T_a R = (R_{\mathrm{ones}(a)})^{-1} R_{\mathrm{ones}(a)} = I_h$. If $T_a(q \oplus a) = 0$, invertibility of $R_{\mathrm{ones}(a)}$ gives $(q \oplus a)_{\mathrm{ones}(a)} = 0$, i.e., $q_j = a_j = 1$ for all $j \in \mathrm{ones}(a)$. If $q \neq a$, then $q$ has at least one additional $1$ outside $\mathrm{ones}(a)$, so $|q| > h$, whence $q \notin \mathcal{M}_h$ and $f(q, s) = 0$ for all $s$.
2. Since $[Z \mid R]$ is invertible, every $q \in \mathbb{F}_2^{2h}$ has a unique representation $q = Z q_0 \oplus R q_1$. Using $T_a R = I_h$, $u = T_a(q \oplus a) = T_a Z q_0 \oplus q_1 \oplus T_a a \iff q_1 = u \oplus M_a q_0 \oplus c_a$, proving the bijection.
3. By definition $A[Z \mid R] = [A_Z \mid \Delta]$, so $A Z = \Delta M_a \oplus E_0$ and $A R = \Delta = \mathrm{diag}(y) G \oplus D_0$. Using $q = Z q_0 \oplus R(u \oplus M_a q_0 \oplus c_a)$ and $a = Z a_0 \oplus R a_1$ (noting $c_a = T_a a = T_a Z a_0 \oplus a_1 = M_a a_0 \oplus a_1$):
   $$A q = (\Delta M_a \oplus E_0) q_0 \oplus \Delta(u \oplus M_a q_0 \oplus c_a) = E_0 q_0 \oplus \Delta u \oplus \Delta c_a,$$
   $$A a = (\Delta M_a \oplus E_0) a_0 \oplus \Delta a_1 = E_0 a_0 \oplus \Delta(M_a a_0 \oplus a_1) = E_0 a_0 \oplus \Delta c_a.$$
   The $\Delta c_a$ terms cancel identically, giving $A(q \oplus a) = E_0 q_0 \oplus E_0 a_0 \oplus (\mathrm{diag}(y) G \oplus D_0) u$. Substituting $s_i = r_{\mathrm{eff}} \oplus y \oplus E_0 a_0$ and $y \oplus (y \land g_u) = y \land \overline{g_u} = y_u$ yields $s(q) = s_i \oplus A(q \oplus a) = (r_{\mathrm{eff}} \oplus E_0 q_0 \oplus D_0 u) \oplus y_u$.
4. Consider the $2h$-dimensional subspace $L := \{(v, Av) : v \in \mathbb{F}_2^{2h}\} \subseteq \mathbb{F}_2^m$; its orthogonal complement is $L^\perp = \{(A^T\beta, \beta) : \beta \in \mathbb{F}_2^N\}$ of size $2^N$. By character orthogonality $\sum_{(\omega, \beta) \in L^\perp} (-1)^{\langle \omega, z_1 \rangle + \langle \beta, z_2 \rangle} = 2^N \mathbf{1}_{(z_1, z_2) \in L}$,
   $$\sum_{\beta \in \mathbb{F}_2^N} (-1)^{\langle A^T\beta, a \rangle + \langle \beta, s_i \rangle} \mathsf{W}(A^T\beta, \beta) \equiv 2^N \sum_{v \in \mathbb{F}_2^{2h}} f(a \oplus v, s_i \oplus Av) \equiv (-1)^N \sum_{q \in \mathbb{F}_2^{2h}} f(q, s(q)) \pmod 3,$$
   using $2^N \equiv (-1)^N \pmod 3$ and $q = a \oplus v$. By parts (1)–(3), $q = a$ contributes $f(a, s_i) = DB[i]$, all other $q$ with $T_a(q \oplus a) = 0$ contribute $0$, and all $q$ with $T_a(q \oplus a) \neq 0$ are bijectively indexed by $(q_0, u)$ with $f(q, s(q)) = \tilde{f}(q_0, q_1^{(1)} \oplus q_1^{(2)}, s^{(1)} \oplus y_u)$. Rearranging gives (4). $\square$

### 5.2 Lemma 3 (3-Line Closed-Form 2D Tilted-Diamond Centered Newton–Vandermonde Identity)

**Lemma 3.** *For every $u \in U_{\mathrm{light}}$, every $q_0 \in \mathbb{F}_2^h$, and every $(p, q) \in [B_H] \times [B_S]$:*
1. *For every integer $z \in \mathbb{Z}$, $\sum_{j=0}^{\infty} (-1)^{\lfloor j/2 \rfloor} 2^j \binom{z + \lfloor j/2 \rfloor}{j} = (-1)^z$ (finite sum, as $\binom{z + \lfloor j/2 \rfloor}{j} = 0$ for $j > 2|z|$).*
2. *The polynomial $Q_{p,q}(k_H, k_S)$ of Section 4.3 satisfies $Q_{p,q}(k_H, k_S) \equiv (-1)^{k_H + k_S} \pmod 3$ for every $(k_H, k_S) \in \{0,\dots,s_H\} \times \{0,\dots,s_S\}$ in the tilted diamond $c_H |k_H - \mu_H| + c_S |k_S - \mu_S| \le \lfloor D_u / 2 \rfloor$.*
3. *The client's per-key light recovery $(-1)^{h+N}(S_{\mathrm{poly}} + S_{\mathrm{tail}}) \bmod 3$ equals $\tilde{f}(q_0, q_1^{(1)} \oplus q_1^{(2)}, s_{\mathrm{base}} \oplus x_S^*)$ identically.*

*Proof.*
1. Write $\psi_j(z) := \binom{z + \lfloor j/2 \rfloor}{j}$. Whenever $j > 2|z|$, we have $0 \le z + \lfloor j/2 \rfloor < j$ (check $j = 2t - 1 \ge 2|z| + 1 \implies t - 1 \ge |z| \implies 0 \le z + t - 1 \le 2t - 2 < j$; $j = 2t \ge 2|z| + 2 \implies t \ge |z| + 1 \implies 0 < z + t \le 2t - 1 < j$), so $\psi_j(z) = 0$. Group $S(z) := \sum_{j \ge 0} (-1)^{\lfloor j/2 \rfloor} 2^j \psi_j(z)$ into even/odd pairs $T_t(z) := (-1)^t 2^{2t}\big[\binom{z+t}{2t} + 2\binom{z+t}{2t+1}\big]$ ($t \ge 0$). By Pascal's identity $\binom{z+1+t}{2t} = \binom{z+t}{2t} + \binom{z+t}{2t-1}$ and $\binom{z+1+t}{2t+1} = \binom{z+t}{2t+1} + \binom{z+t}{2t}$,
   $$T_t(z+1) + T_t(z) = (-1)^t 2^{2t}\left[\binom{z+t}{2t-1} + 4\binom{z+t}{2t} + 4\binom{z+t}{2t+1}\right] = (-1)^t 2^{2t}\binom{z+t}{2t-1} - (-1)^{t+1}2^{2(t+1)}\binom{z+t+1}{2t+1}.$$
   Setting $U_t(z) := (-1)^t 2^{2t}\binom{z+t}{2t-1}$ ($U_0(z) = 0$, $U_t(z) = 0$ for large $t$), the sum telescopes: $S(z+1) + S(z) = \sum_{t \ge 0}(U_t(z) - U_{t+1}(z)) = U_0(z) = 0$. Since $S(0) = 1$, $S(z) = (-1)^z$ for every $z \in \mathbb{Z}$.
2. Define over $\mathbb{Z}$ the truncated 2D centered Newton polynomial
   $$\widehat{Q}(k_H, k_S) := (-1)^{\mu_H + \mu_S} \sum_{\substack{j_H, j_S \ge 0 \\ c_H j_H + c_S j_S \le D_u}} (-1)^{\lfloor j_H/2 \rfloor + \lfloor j_S/2 \rfloor} 2^{j_H + j_S} \psi_{j_H}(k_H - \mu_H) \psi_{j_S}(k_S - \mu_S).$$
   For any $(k_H, k_S)$ with $c_H |k_H - \mu_H| + c_S |k_S - \mu_S| \le \lfloor D_u / 2 \rfloor \le D_u / 2$, every $(j_H, j_S)$ with $\psi_{j_H}(k_H - \mu_H)\psi_{j_S}(k_S - \mu_S) \neq 0$ satisfies $j_H \le 2|k_H - \mu_H|$ and $j_S \le 2|k_S - \mu_S|$, hence $c_H j_H + c_S j_S \le 2(c_H|k_H-\mu_H| + c_S|k_S-\mu_S|) \le D_u$. Thus $\widehat{Q}(k_H, k_S)$ contains all nonzero terms of $(-1)^{\mu_H+\mu_S} S(k_H - \mu_H) S(k_S - \mu_S) = (-1)^{k_H + k_S}$. Expanding $\psi_j(k - \mu) = \sum_{t=0}^j \binom{\lfloor j/2 \rfloor - \mu}{j - t}\binom{k}{t}$ by Chu–Vandermonde, noting $2^j \equiv (-1)^j \pmod 3$, and observing $\binom{k_H}{t_H} = 0$ for $t_H > s_H \ge k_H$ and $\binom{k_S}{t_S} = 0$ for $t_S > s_S \ge k_S$, yields $\widehat{Q}(k_H, k_S) \equiv Q_{p,q}(k_H, k_S) \pmod 3$ on $\{0,\dots,s_H\}\times\{0,\dots,s_S\}$.
3. By $(h+N)$-bit $\mathbb{F}_3$-Walsh inversion and Proposition 0's 2D bucket partition $\bigsqcup_{p,q} (\mathcal{B}_p^H \times \mathcal{B}_q^S) = \{0,\dots,h\} \times \{0,\dots,N\}$,
   $$\tilde{f}(q_0, q_1^{(1)}\oplus q_1^{(2)}, s_{\mathrm{base}}\oplus x_S^*) \equiv (-1)^{h+N}\sum_{p=0}^{B_H-1}\sum_{q=0}^{B_S-1}\sum_{\substack{|\alpha|\in\mathcal{B}_p^H \\ |\beta|\in\mathcal{B}_q^S}} (-1)^{\langle \alpha, q_1^{(1)}\rangle + \langle \beta, s_{\mathrm{base}}\rangle}(-1)^{\langle \alpha, q_1^{(2)}\rangle + \langle \beta, x_S^*\rangle}\mathsf{F}(q_0; \alpha, \beta) \pmod 3.$$
   Using $\alpha_r = (1 - (-1)^{\alpha_r})/2$ and $\beta_r = (1 - (-1)^{\beta_r})/2$ with $2^{-1} \equiv -1 \pmod 3$:
   $$\binom{\langle \alpha, q_1^{(2)}\rangle}{t_H}\binom{\langle \beta, x_S^*\rangle}{t_S} \equiv (-1)^{t_H + t_S} \sum_{\substack{e_H \subseteq A_H, |e_H|\le t_H \\ e_S \subseteq A_S, |e_S|\le t_S}} (-1)^{|e_H|+|e_S|}\binom{s_H-|e_H|}{t_H-|e_H|}\binom{s_S-|e_S|}{t_S-|e_S|}(-1)^{\langle \alpha, e_H\rangle + \langle \beta, e_S\rangle} \pmod 3.$$
   Multiplying by $C_{p,q}(t_H, t_S)$ and summing over $t_H, t_S$ gives $Q_{p,q}(\langle\alpha, q_1^{(2)}\rangle, \langle\beta, x_S^*\rangle) \equiv \sum_{e_H \subseteq A_H, e_S \subseteq A_S, c_H|e_H|+c_S|e_S|\le D_u} \alpha_{p,q}(|e_H|, |e_S|)(-1)^{\langle\alpha, e_H\rangle+\langle\beta, e_S\rangle} \pmod 3$. Summing against $(-1)^{\langle\alpha, q_1^{(1)}\rangle+\langle\beta, s_{\mathrm{base}}\rangle}\mathsf{F}(q_0;\alpha,\beta)$ produces $\sum \alpha_{p,q}(|e_H|, |e_S|) \mathsf{T}^{(p,q)}(q_0; q_1^{(1)}\oplus e_H, s_{\mathrm{base}}\oplus e_S)$, which $S_{\mathrm{poly}}$ accumulates over all $(p, q)$ (since $A_S \subseteq S_u$ and every $(e_H, e_S)$ with $c_H|e_H|+c_S|e_S|\le D_u$ is present in Server 1's block). Adding $S_{\mathrm{tail}}$ corrects $Q_{p,q}(k_H, k_S)$ to $(-1)^{k_H+k_S}$ on every $(\alpha,\beta) \in \mathcal{T}_{p,q}$ (and part (2) guarantees exact agreement outside $\mathcal{T}_{p,q}$). Multiplying by $(-1)^{h+N}$ yields $\tilde{f}(q_0, q_1^{(1)}\oplus q_1^{(2)}, s_{\mathrm{base}}\oplus x_S^*)$. $\square$

**Theorem 1 (Perfect Correctness).** *For every $n \ge 2$, $DB \in \{0,1\}^n$, $i \in [n]$, and every client randomness branch, $\mathsf{Reconstruct}$ outputs $DB[i]$ with probability $1$.*

*Proof.* Immediate for $m < 64$ (Server 2 sends $DB$ directly). For $m \ge 64$, every heavy term $u \in U_{\mathrm{heavy}}$ is read directly from $a_1^{\mathrm{heavy}}$, every light term $u \in U_{\mathrm{light}}$ is recovered identically by Lemma 3(3) (using $s_{\mathrm{base}} \oplus x_S^* = s^{(1)} \oplus a_S \oplus x_S^* = s^{(1)} \oplus y_u$), and Lemma 2(4) yields $(\Sigma_{\mathrm{proj}} - S_{\mathrm{heavy}} - S_{\mathrm{light}}) \bmod 3 = DB[i] \in \{0, 1\}$. $\square$

---

## 6. Theorem 2 (Perfect One-Server View Indistinguishability)

**Theorem 2.** *For every $n \ge 2$, $DB \in \{0,1\}^n$, $i, i' \in [n]$, and server $j \in \{1, 2\}$, $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$.*

*Proof.* Both $\mathsf{Preprocess}(DB)$ and $\mathsf{Answer}_j(n, D'_j, q_{\mathrm{S}j})$ are completely deterministic with no server randomness, and $(D'_1, D'_2)$ depends solely on $DB$. Thus for fixed $(n, DB)$, Server $j$'s complete view (stored state $D'_j$, received query $q_{\mathrm{S}j}$, all persistent/transient memory accesses, internal execution state, and outgoing reply $a_j$) is a deterministic function of $q_{\mathrm{S}j}$. For $m < 64$, $q_{\mathrm{S1}} = q_{\mathrm{S2}} = \varepsilon$ is constant. For $m \ge 64$, fix any $i \in [n]$ with $(a, s_i) = (a(i), s(i))$, $(a_0, a_1) = [Z \mid R]^{-1} a$, $M_a = T_a Z$, and $c_a = T_a a$:
- **Server 1 query $q_{\mathrm{S1}} = (r_{\mathrm{eff}}, E_0, D_0, M_1, c_1)$:** $(E_0, D_0, M_1, c_1)$ are sampled independently and uniformly, and conditioned on them, $r_{\mathrm{eff}} = (s_i \oplus E_0 a_0) \oplus y$ is masked by the fresh independent uniform $y \in \mathbb{F}_2^N$. Hence $q_{\mathrm{S1}}$ is exactly uniform on $\mathbb{F}_2^N \times \mathbb{F}_2^{N \times h} \times \mathbb{F}_2^{N \times h} \times \mathbb{F}_2^{h \times h} \times \mathbb{F}_2^h$, independent of $i$.
- **Server 2 query $q_{\mathrm{S2}} = (y, A, M_2, c_2)$:** $y$ is uniform on $\mathbb{F}_2^N$. Conditioned on $y$, $\Delta = \mathrm{diag}(y) G \oplus D_0$ is masked by fresh uniform $D_0$, so $\Delta$ is uniform on $\mathbb{F}_2^{N \times h}$ independent of $y$. Conditioned on $(y, \Delta)$, $A_Z = \Delta M_a \oplus E_0$ is masked by fresh uniform $E_0$, so $A_Z$ is uniform on $\mathbb{F}_2^{N \times h}$ independent of $(y, \Delta)$. Since $[Z \mid R]$ is a fixed invertible matrix, $A = [A_Z \mid \Delta][Z \mid R]^{-1}$ is uniform on $\mathbb{F}_2^{N \times 2h}$ independent of $y$. Finally, $M_2 = M_a \oplus M_1$ and $c_2 = c_a \oplus c_1$ are masked by fresh uniform $(M_1, c_1)$ independent of $(y, D_0, E_0)$. Hence $q_{\mathrm{S2}}$ is exactly uniform on $\mathbb{F}_2^N \times \mathbb{F}_2^{N \times 2h} \times \mathbb{F}_2^{h \times h} \times \mathbb{F}_2^h$, independent of $i$.

Thus $q_{\mathrm{S}j}(i) \equiv q_{\mathrm{S}j}(i')$, whence $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$ for $j \in \{1, 2\}$. $\square$

---

## 7. Lemma 4 (Single-Pass Disjoint-2D-Bucket Tilted-Diamond Tail Bound)

For $m \ge 64$ and $0 \le w \le W_{\mathrm{cut}} - 1$, define the exact positive integer
$$T_{\mathrm{base}}(h, N, w) := \left\lceil 2^{16} \cdot y^{-\lfloor D(w) / c_S \rfloor} \cdot U_{M_H}^h \cdot U_{M_1}^{s_{\max}(N, w)} U_{M_2}^{N - s_{\max}(N, w)} \right\rceil.$$

**Lemma 4.** *For every $m \ge 64$, every $u \in U_{\mathrm{light}}$ ($w = w_u < W_{\mathrm{cut}}$), every $q_1^{(2)} \in \mathbb{F}_2^h$ (of arbitrary weight $s_H = |q_1^{(2)}| \in \{0,\dots,h\}$), and every $x_S^* \in \mathbb{F}_2^N$ with $s_S = |x_S^*| \le s_{\max}(N, w)$,*
$$\sum_{p=0}^{B_H - 1} \sum_{q=0}^{B_S - 1} |\mathcal{T}_{p, q}(q_1^{(2)}, x_S^*, u)| < 2^{4\lfloor h / B_H \rfloor + 2\lfloor N / B_S \rfloor} T_{\mathrm{base}}(h, N, w).$$

*Proof.* Write $A_H = \operatorname{supp}(q_1^{(2)})$ ($|A_H| = s_H$), $\bar{A}_H = [h] \setminus A_H$, $A_S = \operatorname{supp}(x_S^*)$ ($|A_S| = s_S$), $\bar{A}_S = [N] \setminus A_S$. For any $(\alpha, \beta) \in \mathbb{F}_2^h \times \mathbb{F}_2^N$, set $k_H = \langle \alpha, q_1^{(2)} \rangle$, $k_S = \langle \beta, x_S^* \rangle$, and
$$Z_H(\alpha) := (2 k_H - s_H) - \frac{1}{2}(2|\alpha| - h) = \frac{1}{2}\sum_{r \in A_H}(2\alpha_r - 1) - \frac{1}{2}\sum_{r \in \bar{A}_H}(2\alpha_r - 1),$$
$$Z_S(\beta) := (2 k_S - s_S) - \eta_S(2|\beta| - N) = (1 - \eta_S)\sum_{r \in A_S}(2\beta_r - 1) - \eta_S\sum_{r \in \bar{A}_S}(2\beta_r - 1).$$
Factoring across independent coordinates yields, for every sign pair $(\sigma_H, \sigma_S) \in \{+1, -1\}^2$ and **every** $s_H \in \{0, \dots, h\}$:
$$\sum_{\alpha \in \mathbb{F}_2^h} \sum_{\beta \in \mathbb{F}_2^N} y^{\sigma_H \kappa Z_H(\alpha) + \sigma_S Z_S(\beta)} = \left(y^{\kappa/2} + y^{-\kappa/2}\right)^h M_{1,S}^{s_S} M_{2,S}^{N - s_S} = M_H^h M_{1,S}^{s_S} M_{2,S}^{N - s_S}.$$

Now fix any $(p, q) \in [B_H] \times [B_S]$ and any $(\alpha, \beta) \in \mathcal{T}_{p,q}$. Set $c_H^{\mathrm{mid}} := \frac{2s_H + 2b_p^H - h}{4}$ (so $0 \le c_H^{\mathrm{mid}} - \mu_H < 1$), $c_S^{\mathrm{mid}} := \frac{s_S + \eta_S(2b_q^S - N)}{2}$ (so $0 \le c_S^{\mathrm{mid}} - \mu_S < 1$), $\Delta_p^H := |\alpha| - b_p^H \in [0, \lfloor h/B_H \rfloor]$, and $\Delta_q^S := |\beta| - b_q^S \in [0, \lfloor N/B_S \rfloor]$ (Proposition 0). Observe
$$2(k_H - c_H^{\mathrm{mid}}) = Z_H(\alpha) + \Delta_p^H, \qquad 2(k_S - c_S^{\mathrm{mid}}) = Z_S(\beta) + 2\eta_S \Delta_q^S.$$
Because $(\alpha, \beta) \in \mathcal{T}_{p,q}$, we have $c_H |k_H - \mu_H| + c_S |k_S - \mu_S| > \lfloor D(w)/2 \rfloor$, and since the left-hand side is an integer, $c_H |k_H - \mu_H| + c_S |k_S - \mu_S| \ge \lfloor D(w)/2 \rfloor + 1 > D(w)/2$, i.e., $c_H |2k_H - 2\mu_H| + c_S |2k_S - 2\mu_S| > D(w)$. By the triangle inequality (using $0 \le 2(c_H^{\mathrm{mid}} - \mu_H) < 2$, $0 \le 2(c_S^{\mathrm{mid}} - \mu_S) < 2$, $\Delta_p^H \le \lfloor h/B_H \rfloor$, and $\Delta_q^S \le \lfloor N/B_S \rfloor$), dividing by $c_S$ (with $\kappa = c_H / c_S$ and $\lfloor D(w)/c_S \rfloor \le D(w)/c_S$) yields
$$\kappa |Z_H(\alpha)| + |Z_S(\beta)| > \lfloor D(w)/c_S \rfloor - 2(\kappa + 1) - \kappa\lfloor h/B_H \rfloor - 2\eta_S\lfloor N/B_S \rfloor.$$
Hence, since $y > 1$ (`R3`), for every $(\alpha, \beta) \in \mathcal{T}_{p,q}$,
$$1 < y^{2(\kappa + 1) + \kappa\lfloor h/B_H \rfloor + 2\eta_S\lfloor N/B_S \rfloor} \cdot y^{-\lfloor D(w)/c_S \rfloor} \sum_{\sigma_H, \sigma_S \in \{\pm 1\}} y^{\sigma_H \kappa Z_H(\alpha) + \sigma_S Z_S(\beta)}.$$
By Proposition 0, the sets $\mathcal{T}_{p,q}$ are **pairwise disjoint** across all $(p, q) \in [B_H] \times [B_S]$. Summing over $\bigsqcup_{p,q} \mathcal{T}_{p,q}$ in one pass gives
$$\sum_{p=0}^{B_H-1}\sum_{q=0}^{B_S-1} |\mathcal{T}_{p,q}| < 4 y^{2(\kappa+1)} \cdot y^{\kappa\lfloor h/B_H \rfloor + 2\eta_S\lfloor N/B_S \rfloor} \cdot y^{-\lfloor D(w)/c_S \rfloor} M_H^h M_{1,S}^{s_S} M_{2,S}^{N - s_S}.$$
By `R2` ($2\eta_S < 1/2$) and `R3` ($1 < y < 8$ and $1 < \kappa < 5/4$): $4 y^{2(\kappa+1)} < 4 \cdot 8^{9/2} = 2^{31/2} < 2^{16}$, $y^\kappa < 8^{5/4} < 2^4$, and $y^{2\eta_S} < 8^{1/2} < 2^2$. Finally, `I5`–`I7` and `R5` (monotonicity of $z + z^{-1}$ on $[1, \infty)$) give $M_H < U_{M_H}$, $M_{1,S} < U_{M_1}$, $M_{2,S} < U_{M_2}$, and `R6` ($0 < U_{M_2} < U_{M_1}$) gives $M_{1,S}^{s_S} M_{2,S}^{N - s_S} < U_{M_1}^{s_{\max}(N, w)} U_{M_2}^{N - s_{\max}(N, w)}$. Combining yields the lemma. $\square$

---

## 8. Deterministic Erasure Matrix $\mathsf{BuildCode}_G(h, N)$ and Potential Bounds

For $m \ge 64$ and $w \in \{0, \dots, N\}$, define the exact positive integer potential
$$F(h, N, w) := \begin{cases}
  K_S(N, w) \cdot \operatorname{Vol}_{c_H, c_S}(h, N - w, D(w)) + T_{\mathrm{base}}(h, N, w) & 0 \le w \le W_{\mathrm{cut}} - 1, \\
  2^{h + N - w} & W_{\mathrm{cut}} \le w \le N,
\end{cases}$$
and for any matrix $G \in \mathbb{F}_2^{N \times h}$, $\Phi(G) := \sum_{u \in \mathbb{F}_2^h \setminus \{0\}} F(h, N, |G u|)$. (Unlike punctured-flat schemes, $G u = 0$ does not affect correctness, so $w = 0$ is handled identically and no dimension guard is needed.)

**Algorithm $\mathsf{BuildCode}_G(h, N)$:**
1. Compute the Pascal DP table $E[0][k] := F(h, N, k)$ and $E[r][k] := E[r - 1][k] + E[r - 1][k + 1]$ for $1 \le r \le N$, $0 \le k \le N - r$ (so $E[r][k] = \sum_{j=0}^r \binom{r}{j} F(h, N, k + j)$).
2. Set $w^{(0)}[u] := 0$ for all $u \in \mathbb{F}_2^h \setminus \{0\}$.
3. For row $t = 1, \dots, N$: pick the lexicographically first $g_t \in \mathbb{F}_2^h$ minimizing $S(t, g) := \sum_{u \neq 0} E[N - t][w^{(t-1)}[u] + \langle g, u \rangle_{\mathbb{F}_2}]$, and set $w^{(t)}[u] := w^{(t-1)}[u] + \langle g_t, u \rangle_{\mathbb{F}_2}$.
4. Return $G \in \mathbb{F}_2^{N \times h}$ with rows $g_1, \dots, g_N$.

### 8.1 Lemma 5 (Exact Binomial Potential Bound)

**Lemma 5.** *For every $m \ge 64$, $G = \mathsf{BuildCode}_G(h, N)$ satisfies*
$$2^h \cdot \Phi(G) < 2^{25} (N + 1)^{10} 2^{\alpha_0 m}.$$

*Proof.* By the standard conditional-expectation invariant, averaging $S(t, g)$ over $g \in \mathbb{F}_2^h$ gives $S(t, g_t) \le \frac{1}{2} S(t - 1, g_{t-1})$ (starting at $(2^h - 1) E[N][0]$), so $\Phi(G) \le (2^h - 1) 2^{-N} E[N][0] < 2^h \cdot 2^{-N} E[N][0]$, and $2^h \Phi(G) < 2^{2h} (S_1 + S_2 + S_3)$ where $2^{-N} E[N][0] = S_1 + S_2 + S_3$:

1. **Heavy term ($W_{\mathrm{cut}} \le w \le N$):** Since $w \ge W_{\mathrm{cut}} = \lfloor 9N/20 \rfloor > \frac{9}{20} N - 1$ and $u_1 = 6/5 > 1$, $1 < \frac{6}{5} u_1^{-(9/20)N} u_1^w$. With $B_1 := (8/5)(6/5)^{-9/20}$ (since $(6/5)^{9/20} < (6/5)^{1/2} < 8/5$, we have $1 < B_1 < 8/5 < 2$, hence $\frac{6}{5} B_1^2 < 5$),
   $$S_1 = 2^h \sum_{w=W_{\mathrm{cut}}}^N \binom{N}{w} 2^{-w} < \frac{6}{5} 2^h u_1^{-(9/20)N}\!\left(1 + \frac{u_1}{2}\right)^N = \frac{6}{5} 2^h B_1^N.$$
   Since $2h \le \delta_0 m$, $h \le \frac{\delta_0}{2} m$, and $N < (1 - \delta_0) m + 2$, `I13` ($2^{(3/2)\delta_0} B_1^{1-\delta_0} < 2^{\alpha_0}$) gives
   $$2^{2h} S_1 < \frac{6}{5} B_1^2 \left(2^{(3/2)\delta_0} B_1^{1-\delta_0}\right)^m < 5 \cdot 2^{\alpha_0 m}.$$
2. **Light Server 1 term ($0 \le w \le W_{\mathrm{cut}} - 1$):** By Section 2.1, $K_S(N, w) \le 32768(N+1)^{10} U_C^{N - w}$. Since $0 < v_S < 1$ (`R4`), $v_H := v_S^\kappa < U_{v_H}$ (`I2`), $D(w)/c_S \le \kappa\rho_H h + \rho_0 N + \rho_1 w$, and $v_S^{-\rho_1} < U_V$ (`I3`):
   $$\operatorname{Vol}_{c_H, c_S}(h, N - w, D(w)) \le v_S^{-D(w)/c_S} (1 + v_H)^h (1 + v_S)^{N - w} < \big((1 + U_{v_H}) v_S^{-\kappa\rho_H}\big)^h v_S^{-\rho_0 N} U_V^w (1 + v_S)^{N - w}.$$
   Summing over $w = 0, \dots, N$ and applying `R7`, `I9` ($\theta_{H,1} := (1 + U_{v_H}) v_S^{-\kappa\rho_H} < 2^{t_H}$), and `I11` ($B_2 := U_{A_2} v_S^{-\rho_0} < 2^{t_N}$) gives
   $$S_2 < 32768(N + 1)^{10} \theta_{H,1}^h B_2^N < 32768(N + 1)^{10} 2^{t_H h + t_N N}.$$
3. **Light Server 2 term ($0 \le w \le W_{\mathrm{cut}} - 1$):** Since $\lfloor D(w)/c_S \rfloor > \kappa\rho_H h + \rho_0 N + \rho_1 w - 2$, $1 < y < 8$ (`R3`, so $y^2 < 64$), $y^{-\rho_1} < U_T$ (`I4`), $s_{\max}(N, w) \le \lambda_S(N - w)$, $0 < U_{M_2} < U_{M_1}$ (`R6`), and $U_{M_1}^{\lambda_S} U_{M_2}^{1-\lambda_S} < U_R$ (`I8`):
   $$T_{\mathrm{base}}(h, N, w) < 1 + 2^{16} \cdot 64 \cdot \big(U_{M_H} y^{-\kappa\rho_H}\big)^h y^{-\rho_0 N} U_R^{N - w} (U_{M_2} U_T)^w.$$
   Summing over $w$ and applying `R8`, `I10` ($\theta_{H,2} := U_{M_H} y^{-\kappa\rho_H} < 2^{t_H}$), and `I12` ($B_3 := U_{A_3} y^{-\rho_0} < 2^{t_N}$) gives
   $$S_3 < 1 + 2^{22} \theta_{H,2}^h B_3^N < 1 + 2^{22} 2^{t_H h + t_N N}.$$

Finally, since $2h \le \delta_0 m$, $h \le \frac{\delta_0}{2} m$, $N < (1 - \delta_0) m + 2$, and $0 < t_N < 1$ (from `R9`), we have by `R9` ($\delta_0 + \frac{\delta_0}{2} t_H + (1 - \delta_0) t_N < \alpha_0$):
$$2^{2h + t_H h + t_N N} < 2^{2 t_N} \cdot 2^{\big(\delta_0 + \frac{\delta_0}{2} t_H + (1 - \delta_0) t_N\big) m} < 4 \cdot 2^{\alpha_0 m}.$$
Combining $2^{2h}(S_1 + S_2 + S_3)$ (noting $2^{2h} \cdot 1 < 2^{\alpha_0 m}$ since $\delta_0 < 1/4 < 3/4 < \alpha_0$):
$$2^h \Phi(G) < 5 \cdot 2^{\alpha_0 m} + 4 \cdot 32768(N+1)^{10} 2^{\alpha_0 m} + 2^{\alpha_0 m} + 4 \cdot 2^{22} 2^{\alpha_0 m} < 2^{25}(N + 1)^{10} 2^{\alpha_0 m}. \qquad \square$$

### 8.2 Lemma 6 (Elementary Polynomial & $\sqrt{\log_2 n}$ Absorption)

**Lemma 6.** *For any fixed integer $p \ge 0$, there exists an explicit constant $C_p := 16 (p + 1)! (4 \cdot 10^{129})^{p + 1}$ such that for every $m \ge 64$ (with $2^m < 16\lceil\sqrt{m}\rceil n$),*
$$(m + 1)^p \cdot 2^{4\lfloor h/B_H \rfloor + 2\lfloor N/B_S \rfloor} \cdot 2^{\alpha_0 m} < C_p \cdot n^\alpha.$$

*Proof.* By Proposition 0, $4\lfloor h/B_H \rfloor + 2\lfloor N/B_S \rfloor \le \frac{4h + 2N}{B_0} = \frac{2m}{B_0} < \frac{8m}{B_0}$. By `R10`, $\alpha_0 + 8/B_0 = \alpha - \varepsilon_{\mathrm{rem}}$ with $\varepsilon_{\mathrm{rem}} > 10^{-129}$. Since $2^m < 16\lceil\sqrt{m}\rceil n \le 16(m + 1) n$ and $\alpha < 1$, we have $2^{\alpha m} < (16(m + 1))^\alpha n^\alpha < 16(m + 1) n^\alpha$. Using $e^z > z^{p+1}/(p+1)!$ at $z = \varepsilon_{\mathrm{rem}} m \ln 2$ with $\ln 2 > 1/2$ (`certificate.md` Sec. 3) and $m + 1 \le 2m$:
$$(m + 1)^{p + 1} \le 2^{p+1} m^{p+1} < \frac{2^{p+1}(p+1)!}{(\varepsilon_{\mathrm{rem}}\ln 2)^{p+1}} 2^{\varepsilon_{\mathrm{rem}} m} < (p+1)!(4\cdot 10^{129})^{p+1} 2^{\varepsilon_{\mathrm{rem}} m}.$$
Multiplying by $2^{(\alpha - \varepsilon_{\mathrm{rem}}) m} / (m + 1) < 16 \cdot 2^{-\varepsilon_{\mathrm{rem}} m} n^\alpha$ gives the lemma. $\square$

---

## 9. Explicit-Address Bit-RAM Accounting and Joint Theorem

We account for all six resources jointly in the explicit-address bit-RAM model of `rules.md`. Every party's combined persistent and transient memory fits in $2^{O(m)}$ bits, so **every single-bit read or write (persistent or transient) uses an explicit $O(m)$-bit binary address and is charged $O(m)$ bit operations** (reading, writing, or adding an $O(m)$-bit integer in transient RAM is conservatively charged $O(m^2)$ bit operations). All bounds hold deterministically in the worst case over every $DB \in \{0,1\}^n$, $i \in [n]$, and randomness branch. The finite prefix $m < 64$ has $O(1)$ cost, absorbed into asymptotic constants; assume $m \ge 64$ below and set
$$\Psi(m) := 2^{4\lfloor h/B_H \rfloor + 2\lfloor N/B_S \rfloor} \cdot 2^{25}(m + 1)^{10} 2^{\alpha_0 m}.$$
By Lemma 5, $2^h \Phi(G) < \Psi(m)$, and $2^N < 4 \cdot 2^{\alpha_0 m} < \Psi(m)$.

### 9.1 Preprocessing $P(n)$ and Storage $S(n)$

1. *$\mathsf{BuildPivot}(h)$:* $2h$ stages $\times 2^h$ candidates $\times \binom{2h}{h} < 2^{2h}$ middle-layer vectors; each alive $a$ maintains an $h \times h$ RREF basis ($O(m^2)$ bits, updated in $O(m^3)$ bit ops under $O(m)$-bit addressing) and adds an $O(m^2)$-bit integer $W_{\mathrm{inv}}(k)$ ($O(m^3)$ bit ops): total $O(m^4 2^{3h}) = O(m^4 2^{(3/2)\delta_0 m}) = O(m^4 2^{(3/8)m}) = o(n)$ (since $\delta_0 < 1/4$). Computing $Z, [Z \mid R]^{-1}, \mathcal{V}_R$ takes $O(m^4 2^{2h}) = o(n)$.
2. *Building $f, \tilde{f}$ and FWHTs:* Populating $f$ and $\tilde{f}$ takes $O(m^2 2^m)$ bit ops. Each of the $2 + B_H B_S \le 2 + B_0^2 = O(1)$ transforms ($\mathsf{W}$, $\mathsf{F}$, and $\mathsf{T}^{(p,q)}$) performs at most $m \cdot 2^{m-1}$ butterflies; under global $O(m)$-bit addressing of counters and table entries, each butterfly costs $O(m^2)$ bit ops, giving $P(n) = O(m^3 2^m) = O(n(\log_2 n)^{7/2})$.
3. *Storage $S(n)$:* $|D'_1| = (2 B_H B_S + 1)2^m \le (2 B_0^2 + 1)2^m = O(n\sqrt{\log_2 n})$, $|D'_2| = 4 \cdot 2^m = O(n\sqrt{\log_2 n})$, and $|D'_1| + |D'_2| \le (2 B_0^2 + 5)2^m = O(n\sqrt{\log_2 n})$. Original $DB$ is discarded.

### 9.2 Online Setup, Server 1, Server 2, and Client Bit-Work

- **Online setup (Server 1, Server 2, Client):** Computing parameters and buckets takes $O(m^3)$ bit ops; 5-block suffix covering codes $\mathcal{C}(0),\dots,\mathcal{C}(\lceil N/5 \rceil)$ take $O(m^3 2^{3N/5}) = O(m^3 2^{(3/5)m}) \ll O(2^{\alpha_0 m})$ (since $\alpha_0 > 3/4 > 3/5$); computing $F(h, N, w)$ ($O(m)$-bit Pascal triangle, $\operatorname{Vol}_{c_H, c_S}$, $K_S$, and exact rational powers for $T_{\mathrm{base}}$, where $K_S \le 2^m$, $\operatorname{Vol}_{c_H,c_S} \le 2^m$, and $T_{\mathrm{base}} \le 1 + 2^{16}\cdot 16^m$ by `R6`, so every $F(h, N, w) < 2^{4m + 20}$) takes $O(m^6)$ bit ops; $\mathsf{BuildCode}_G(h, N)$ ($E[r][k]$ of $\le 5m + 20$ bits, $N$ rows $\times 2^h \times 2^h$ pairs at $O(m^2)$ each) takes $O(m^4 + m^3 2^{2h}) = O(m^3 2^{m/4}) \ll O(2^{\alpha_0 m})$. Client additionally runs $\mathsf{BuildPivot}(h)$ in $O(m^4 2^{(3/8)m}) \ll O(2^{\alpha_0 m})$. Total setup per party: $O(\Psi(m))$.
- **Server 1 ($T_1, |a_1|, U_1$):**
  $$T_1(n) = |a_1| = \sum_{u \in U_{\mathrm{heavy}}} 2^h \cdot 2^{h + N - w_u} + \sum_{u \in U_{\mathrm{light}}} 2^h \cdot 2 B_H B_S K_S(N, w_u) \operatorname{Vol}_{c_H, c_S}(h, N - w_u, D_u) \le 2 B_0^2 \cdot 2^h \Phi(G) < 2 B_0^2 \Psi(m).$$
  Under global $O(m)$-bit addressing, computing $q_1^{(1)}, s^{(1)}$, advancing iterators, forming addresses in $\tilde{f}$ and $\mathsf{T}^{(p,q)}$, and performing each persistent probe take $O(m^2)$ bit ops per probe, giving $U_1(n) = O(\Psi(m) + m^2 T_1(n)) = O(m^2 \Psi(m))$.
- **Server 2 ($T_2, |a_2|, U_2$):** Projection reads $2 \cdot 2^N$ bits of $\mathsf{W}$ ($O(m^3 2^N) = O(m^3 \Psi(m))$ bit ops to form $A^T\beta$ and probe). Folding $y \land \overline{g_u}$ across all $u \in U_{\mathrm{light}}$ takes $O(m^2 2^{h + N/5}) = O(m^2 2^{(\delta_0/2 + 1/5)m}) \ll O(2^{\alpha_0 m})$. By Lemma 4, total tail probes across all $(q_0, u)$ are $< 2 \cdot 2^{4\lfloor h/B_H \rfloor + 2\lfloor N/B_S \rfloor} \cdot 2^h \Phi(G) < 2\Psi(m)$, so $T_2(n) = |a_2| < 2\cdot 2^N + 2\Psi(m) < 10\Psi(m)$. In $\mathsf{EmitTail2D}$, because $\mathcal{B}_p^H \times \mathcal{B}_q^S$ partitions $\{0,\dots,h\} \times \{0,\dots,N\}$, each 4-tuple $(b_H, b_S, k_H, k_S)$ is visited at most once per key ($(m+1)^4$ outer iterations at $O(m^2)$ each $= O(m^6)$ per key, totaling $O(m^6 2^{2h}) \ll O(2^{\alpha_0 m})$), and each yielded $(\alpha,\beta) \in \mathcal{T}_{p,q}$ takes $O(m^2)$ bit ops. Hence $U_2(n) = O(m^3 \Psi(m))$.
- **Client ($L(n)$) and Queries:** $\mathsf{Query}$ samples $N + 2Nh + h^2 + h = O(m^2)$ random bits, performs $O(m^3)$ binary matrix operations ($O(m^4)$ bit ops under $O(m)$-bit addressing), and sends $|q_{\mathrm{S1}}| + |q_{\mathrm{S2}}| = O(m^2)$ bits. $\mathsf{Reconstruct}$ runs setup ($O(\Psi(m))$), $(3m+2)^2$ mod-3 Pascal triangle ($O(m^3)$), offset table ($O(m^3 2^h)$), projection sum ($O(m^3 2^N)$), heavy lookups ($O(m^3 2^{2h})$), light $\mathsf{Fold}_5$ ($O(m^2 2^{h + N/5})$), and per light key $(q_0, u)$: affine vectors ($O(m^3)$ per key), mod-3 tables $C_{p,q}, \alpha_{p,q}, Q_{p,q}$ ($O(B_0^2 m^6)$ per key, totaling $O(B_0^2 m^6 2^{2h}) \ll O(2^{\alpha_0 m})$), jump + lockstep scan of center block $\mathrm{idx}_S$ in $a_1^{\mathrm{light}}$ ($O(m^2 B_0^2 \operatorname{Vol}_{c_H, c_S})$ per key, totaling $O(m^2 B_0^2 \cdot 2^h \Phi(G))$), and lockstep tail processing ($O(m^6 2^{2h} + m^2 T_2)$). Total: $L(n) = O(m^3 \Psi(m))$.

### 9.3 Theorem 3 (Joint Resource Summary)

**Theorem 3.** *For every $n \ge 2$, the uniform protocol family $\{\Pi_n\}_{n \ge 2}$ satisfies perfect correctness (Theorem 1), perfect one-server view indistinguishability (Theorem 2), and the joint worst-case resource bounds below on every randomness branch (constants independent of $DB, i$, and randomness):*

| Resource | Proved upper bound ($m \ge 64$) | Envelope | Growth index | Reference |
|---|---|---|---:|---|
| $T(n)$ | $T_1 + T_2 < (2B_0^2 + 10)\Psi(m)$ | $O(n^\alpha)$ | $\alpha$ | Lemmas 4–6, Sec. 9.2 |
| $S(n)$ | $\max(|D'_1|, |D'_2|) \le (2B_0^2 + 1)2^m$ (total $\le (2B_0^2 + 5)2^m$; also holds for $m < 64$) | $O(n\sqrt{\log_2 n})$ | $1$ | Lemma 1, Sec. 9.1 |
| $C(n)$ | $O(m^2) + |a_1| + |a_2| < O(m^2) + (2B_0^2 + 10)\Psi(m)$ | $O(n^\alpha)$ | $\alpha$ | Lemmas 4–6, Sec. 9.2 |
| $P(n)$ | $O(m^3 2^m)$ | $O(n(\log_2 n)^{7/2})$ | $1$ | Lemma 1, Sec. 9.1 |
| $U(n)$ | $U_1 + U_2 = O(m^3 \Psi(m))$ | $O(n^\alpha)$ | $\alpha$ | Lemmas 4–6, Sec. 9.2 |
| $L(n)$ | $O(m^3 \Psi(m))$ | $O(n^\alpha)$ | $\alpha$ | Lemmas 4–6, Sec. 9.2 |

*Proof.* Since $m^3 \Psi(m) \le 2^{25}(m + 1)^{13} 2^{4\lfloor h/B_H \rfloor + 2\lfloor N/B_S \rfloor} 2^{\alpha_0 m}$, Lemma 6 ($p = 13$) immediately proves $T(n), C(n), U(n), L(n) = O(n^\alpha)$ for all $m \ge 64$, and hence for all $n \ge 2$ after absorbing the finite prefix $m < 64$. Section 9.1 proves $S(n) = O(n\sqrt{\log_2 n})$ (and $|D'_1| + |D'_2| = O(n\sqrt{\log_2 n})$) and $P(n) = O(n(\log_2 n)^{7/2})$. All six bounds hold jointly for the exact same scheme and parameters, matching `bounds.json` and `submission.json`, with `constant_probe_bound = null`. $\square$
