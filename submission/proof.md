# Linear-Storage $O(n \log_2 n)$-Circuit-Setup Two-Server PIR at the Exact 64-Digit Covering-Code Hybrid Optimum

## 0. Overview, Main Theorem, and Relation to Prior Work

We construct an explicit, uniform, single-round, stateless-client, two-server information-theoretic PIR-with-preprocessing protocol family $\{\Pi_n\}_{n \ge 2}$ over static $n$-bit databases $DB \in \{0,1\}^n$ achieving **perfect correctness** ($\Pr = 1$ on every randomness branch), **perfect one-server view indistinguishability**, and **joint worst-case resource bounds** under `pir-server-work-v1`:

$$\alpha := \frac{6372677780640438719320451521769158489835193984775030496222777680}{8061071832777179256480907817193188498054026869494169018130573917} \approx 0.7905496828261038506\dots,$$

$$T(n) = O(n^\alpha), \quad S(n) = O(n), \quad C(n) = O(n^\alpha), \quad P(n) = O(n \log_2 n), \quad U(n) = O(n^\alpha), \quad L(n) = O(n^\alpha),$$

with combined two-server storage $|D'_0| + |D'_1| = O(n)$ and `constant_probe_bound = null`.

### Relation to Published Work and Claimed Contribution

1. **Published foundations.** Multi-server IT-PIR (Chor–Goldreich–Kushilevitz–Sudan, FOCS 1995), PIR with preprocessing (Beimel–Ishai–Malkin, CRYPTO 2000), and geometric polynomial encodings (Woodruff–Yekhanin, CCC 2005) led to Henzinger–Ragavan (EUROCRYPT 2026; ePrint 2025/2008), achieving $S(n) = O(n\sqrt{\log_2 n})$ and $T, C, U, L = O(n^{0.82})$ (asymptotically $n^{H(1/4)+o(1)} \approx n^{0.81128}$ via multilinear finite differences), and Henzinger–Ragavan (arXiv:2611.11859, 2026), achieving $n+1$ bits/server and $O(n^{0.82})$ probes via modular forms.
2. **Benchmark lineage.** Within this track, punctured-flat $\mathbb{F}_3$-Walsh encodings achieved $\frac{1}{2}\log_2 3 \approx 0.79248125$ with $S(n) = O(n)$ and $P(n) = O(n \log_2 n)$ via a uniform 20-gate-butterfly Stockham $\mathbb{F}_3$-Walsh Boolean circuit. Covering-code + hypergeometric polynomial-approximation hybrids then reached the 64-digit continuum KKT optimum $\alpha$, and constant-capped balanced weight bucketing achieved $S(n) = O(n)$ at this $\alpha$ with bit-RAM preprocessing $P(n) = O(n (\log_2 n)^2)$.
3. **Novelty claimed here.** We establish a **strict joint multi-resource Pareto improvement** simultaneously attaining: (i) $T, C, U, L = O(n^\alpha)$ at the exact 64-digit continuum optimum $\alpha$, (ii) strict linear storage $S(n) = O(n)$ (and $|D'_0| + |D'_1| = O(n)$) via constant-capped balanced weight bucketing ($B = \min(B_0, m+1)$, $B_0 = 10^{130}$), and (iii) strict $P(n) = O(n \log_2 n)$ deterministic preprocessing via an explicit **L-uniform fan-in-2 Stockham $\mathbb{F}_3$-Walsh Boolean circuit family** $C_n$ decoupled from online code construction $\mathsf{BuildCode}(m)$. The proof is completely self-contained, combining a Stirling-free covering-code proof (Proposition 1), a single-pass disjoint-bucket generating-function tail bound without an extraneous $B$-factor (Lemma 4), and a zero-powering exact `artanh` integer certificate (`certificate.md`).

---

## 1. Public Parameters, Encodings, and Balanced Bucketing

### 1.1 Indexing, Dimension, and Canonical $\mathbb{F}_3$ Encoding

For any $n \ge 2$, let $m := \lceil \log_2 n \rceil \ge 1$ and $N := 2^m$, so $n \le N < 2n$ and $1 \le m \le \log_2 n + 1 \le 2\log_2 n$. Identify $\{0,\dots,N-1\}$ with $\mathbb{F}_2^m = \{0,1\}^m$ via $x = \sum_{j=0}^{m-1} x_j 2^j$, with bitwise XOR $\oplus$, AND $\land$, complement $\overline{x}$, Hamming weight $|x| = \sum_j x_j$, support $\operatorname{supp}(x) = \{j : x_j = 1\}$, and inner product $\langle u, x \rangle = |u \land x| \in \mathbb{Z}_{\ge 0}$ (parity $\langle u, x \rangle_{\mathbb{F}_2} = \langle u, x \rangle \bmod 2$). Indices $i \in [n] = \{0,\dots,n-1\}$ are zero-based (1-based shifts by $-1$ in $O(m)$ bit ops).

Encode $\mathbb{F}_3 = \{0,1,2\}$ canonically as ordered 2-bit pairs $(a_1, a_0) \in \{0,1\}^2$:
$$0 \mapsto (0,0), \qquad 1 \mapsto (0,1), \qquad 2 \mapsto (1,0),$$
never producing $(1,1)$. Any bit $b \in \{0,1\} \subseteq \mathbb{F}_3$ encodes as $(0, b)$.

### 1.2 Exact Rational Constants and Mode Selection

All numerical constants — $\alpha, \gamma_0, \alpha_0 = (1+\gamma_0)/2, \delta_0 = (1-\gamma_0)/2$, $B_0 = 10^{130}$, $\tau = 37/100$, $u_1 = 6/5$, $(\lambda, \eta, y, v_2, \rho_0, \rho_1)$, and rational bounds $(U_C, U_V, U_T, r_1^+, r_2^+, U_{M_1}, U_{M_2}, U_R, U_{A_2}, U_{A_3})$ — are fixed reduced rationals given verbatim in `certificate.md`, Section 1, along with exact zero-log checks `R1`–`R9` and cleared-denominator integer log inequalities `I1`–`I9`. Directly from `certificate.md`, $\frac{1}{2} < \gamma_0 < \frac{3}{5}$, $\frac{3}{4} < \alpha_0 < \frac{4}{5}$, $\frac{1}{5} < \delta_0 < \frac{1}{4}$, and $\varepsilon_{\mathrm{rem}} := \alpha - \alpha_0 - 2/B_0 > 10^{-129}$ (`R9`).

For given $n \ge 2$ ($m = \lceil \log_2 n \rceil$):
- **Small-$m$ fallback ($1 \le m < 32$):** $d := 0$, $B := 0$.
- **Active regime ($m \ge 32$):** set $B := \min(B_0, m+1)$, $d := \lfloor \delta_0 m \rfloor$, $W_{\mathrm{cut}} := \lfloor \tau m \rfloor = \lfloor 37m/100 \rfloor$, and for $0 \le w \le m$,
  $$D(w) := \lfloor \rho_0 m + \rho_1 w \rfloor, \qquad s_{\max}(m, w) := \lfloor \lambda(m - w) \rfloor.$$
  Since $m \ge 32$, we have $W_{\mathrm{cut}} \ge 11 \ge 2$, $W_{\mathrm{cut}} < m$, $d \ge 6$, and $D(w) \ge 0$ (`R4`), so $\{0\}$, $\{1,\dots,W_{\mathrm{cut}}-1\}$, and $\{W_{\mathrm{cut}},\dots,m\}$ are nonempty and disjoint. Online parties deterministically construct $G = \mathsf{BuildCode}(m) \in \mathbb{F}_2^{m \times d}$ (Section 8) and test the **dimension guard** $\Phi(G) < 2^m$. If it holds (guaranteed for all $m \ge 600$ by Corollary 1), they run active mode; if $32 \le m < 600$ and $\Phi(G) \ge 2^m$, they run the $d = 0$ fallback mode on the same preprocessed tables $(D'_0, D'_1)$.

### 1.3 Proposition 0 (Constant-Capped Balanced Weight Bucketing)

**Proposition 0.** *For $m \ge 1$ and $B = \min(B_0, m+1)$, set $q_{\mathrm{sz}} := \lfloor (m+1)/B \rfloor$, $r_{\mathrm{sz}} := (m+1) \bmod B$, endpoints $b_q := q \cdot q_{\mathrm{sz}} + \min(q, r_{\mathrm{sz}})$ ($0 \le q \le B$), and buckets $\mathcal{B}_q := [b_q, b_{q+1}) \cap \mathbb{Z}$ ($0 \le q < B$). Then:*
1. *$0 = b_0 < b_1 < \dots < b_B = m+1$, so $\mathcal{B}_0,\dots,\mathcal{B}_{B-1}$ are nonempty and partition $\{0,\dots,m\}$ disjointly.*
2. *Every $b \in \mathcal{B}_q$ satisfies $0 \le b - b_q \le \lfloor m/B \rfloor \le m/B_0$.*

*Proof.* Since $1 \le B \le m+1$, we have $q_{\mathrm{sz}} \ge 1$, $0 \le r_{\mathrm{sz}} < B$, $b_0 = 0$, $b_B = B q_{\mathrm{sz}} + r_{\mathrm{sz}} = m+1$, and $b_{q+1} - b_q = q_{\mathrm{sz}} + \mathbf{1}_{q < r_{\mathrm{sz}}} \ge 1$, proving (1). For $b \in \mathcal{B}_q$, $b - b_q \le b_{q+1} - b_q - 1$: if $r_{\mathrm{sz}} = 0$ then $m+1 = B q_{\mathrm{sz}}$ and $b - b_q \le q_{\mathrm{sz}} - 1 = \lfloor m/B \rfloor$; if $r_{\mathrm{sz}} \ge 1$ then $m = B q_{\mathrm{sz}} + (r_{\mathrm{sz}} - 1)$ and $b - b_q \le q_{\mathrm{sz}} = \lfloor m/B \rfloor$. Finally, $m+1 \le B_0 \implies B = m+1 \implies \lfloor m/B \rfloor = 0 \le m/B_0$, while $m+1 > B_0 \implies B = B_0 \implies \lfloor m/B \rfloor \le m/B_0$. $\square$

---

## 2. Deterministic 5-Block Greedy Covering Codes

For each integer $\ell \ge 0$, let $R(\ell) := \lfloor \lambda \ell \rfloor$ and define $\mathcal{C}(\ell) \subseteq \{0,1\}^\ell$: set $\mathcal{C}(0) := \{0\}$, and for $\ell \ge 1$ initialize $U := \{0,1\}^\ell$, $\mathcal{C}(\ell) := \emptyset$, and while $U \neq \emptyset$ append the lexicographically first $c^* \in \{0,1\}^\ell$ maximizing $\mathrm{gain}(c) := |\{x \in U : |x \oplus c| \le R(\ell)\}|$ and delete $\{x \in U : |x \oplus c^*| \le R(\ell)\}$ from $U$. Set $C_{\mathrm{cov}} := 2 \lambda^\lambda (1 - \lambda)^{1 - \lambda}$.

**Proposition 1 (Stirling-Free Covering-Code Bound).** *For every integer $\ell \ge 0$, $\mathcal{C}(\ell)$ covers $\{0,1\}^\ell$ within Hamming radius $R(\ell) = \lfloor \lambda \ell \rfloor$ and satisfies $|\mathcal{C}(\ell)| \le 8(\ell + 1)^2 C_{\mathrm{cov}}^\ell$.*

*Proof.* Coverage holds upon termination ($U = \emptyset$), and $|\mathcal{C}(0)| = 1 \le 8$. Fix $\ell \ge 1$, $R := R(\ell)$, and $V := \sum_{j=0}^R \binom{\ell}{j} \ge \binom{\ell}{R}$.

*Step 1 (Stein–Lovász–Johnson bound).* Let $U_t$ be the number of uncovered vectors after $t$ steps ($U_0 = 2^\ell$). Each uncovered vector lies in $V$ radius-$R$ balls, so averaging over all $2^\ell$ centers gives $\max_c \mathrm{gain}(c) \ge U_t V / 2^\ell$ and $U_t \le 2^\ell (1 - V/2^\ell)^t \le 2^\ell e^{-tV/2^\ell}$. At $t_0 := \lceil (2^\ell/V)\ln(2^\ell) \rceil$, $U_{t_0} \le 1$, so at most one additional step finishes. Using $\ln 2 < 1$ and $2^\ell / V \ge 1$,
$$|\mathcal{C}(\ell)| \le t_0 + 1 < \frac{2^\ell}{V}\ell\ln 2 + 2 \le (\ell + 2)\frac{2^\ell}{V}.$$

*Step 2 (Stirling-free binomial lower bound).* Let $p_k := \binom{\ell}{k}\lambda^k(1-\lambda)^{\ell-k}$. Since $\sum_{k=0}^\ell p_k = 1$, its maximizer $k^*$ satisfies $p_{k^*} \ge \frac{1}{\ell+1}$. From $p_{k+1}/p_k = \frac{\ell-k}{k+1}\frac{\lambda}{1-\lambda}$, $p_k$ is unimodal with $k^* = \lfloor \lambda(\ell+1) \rfloor$. Since $0 < \lambda < 1/2$ (`R1`), $k^* \in \{R, R+1\}$. If $k^* = R$, $p_R \ge \frac{1}{\ell+1} > \frac{1}{2(\ell+1)}$. If $k^* = R+1$, then $R+1 \le \ell$ (as $\lambda(\ell+1) < (\ell+1)/2 \le \ell$), $R+1 > \lambda\ell$, and $\ell - R \le \ell$, so
$$\frac{p_R}{p_{R+1}} = \frac{R+1}{\ell - R}\cdot\frac{1-\lambda}{\lambda} > \frac{\lambda\ell}{\ell}\cdot\frac{1-\lambda}{\lambda} = 1 - \lambda > \frac{1}{2} \implies p_R > \frac{1}{2(\ell+1)}.$$
Also $\lambda^R(1-\lambda)^{\ell-R} = \lambda^{\lambda\ell}(1-\lambda)^{(1-\lambda)\ell}\left(\frac{1-\lambda}{\lambda}\right)^{\lambda\ell - R}$. By `R1` ($2/5 < \lambda < 1/2$), $1 < \frac{1-\lambda}{\lambda} < \frac{3}{2} < 2$ and $0 \le \lambda\ell - R < 1$, so the fractional-part factor is $< 2$, giving
$$V \ge \binom{\ell}{R} = \frac{p_R}{\lambda^R(1-\lambda)^{\ell-R}} > \frac{1}{4(\ell+1)}\lambda^{-\lambda\ell}(1-\lambda)^{-(1-\lambda)\ell}.$$
Substituting into Step 1 and using $\ell + 2 \le 2(\ell + 1)$ ($\ell \ge 1$) yields $|\mathcal{C}(\ell)| < 4(\ell+1)(\ell+2)C_{\mathrm{cov}}^\ell \le 8(\ell+1)^2 C_{\mathrm{cov}}^\ell$. $\square$

### 2.1 Deterministic 5-Block Folding $\mathsf{Fold}_5$

For any nonempty $S \subseteq \{0,\dots,m-1\}$ of size $L = |S|$ (ordered increasingly), partition $S$ into five consecutive blocks $S^{(0)},\dots,S^{(4)}$ of sizes $\ell_j(L) := \lfloor (L+j)/5 \rfloor$ ($\sum_{j=0}^4 \ell_j(L) = L$, $\ell_j(L) \le \lceil m/5 \rceil$). Define the product center set $\mathcal{A}_S := \{a \in \{0,1\}^m : \operatorname{supp}(a) \subseteq S,\; a|_{S^{(j)}} \in \mathcal{C}(\ell_j(L))\;\forall j\}$, indexed canonically by $\mathrm{idx} \in \{0,\dots,K(m, m-L)-1\}$ in mixed-radix order on $\prod_{j=0}^4 \{0,\dots,|\mathcal{C}(\ell_j(L))|-1\}$, where $K(m, w) := \prod_{j=0}^4 |\mathcal{C}(\ell_j(m-w))|$. Given $x \in \{0,1\}^m$ with $\operatorname{supp}(x) \subseteq S$, $\mathsf{Fold}_5(S, x)$ chooses for each $j$ the first $c_j \in \mathcal{C}(\ell_j(L))$ with $|x|_{S^{(j)}} \oplus c_j| \le R(\ell_j(L))$, forms $a \in \mathcal{A}_S$ with $a|_{S^{(j)}} = c_j$, sets $x^* := x \oplus a$, and returns $(a, x^*, \mathrm{idx}(a))$. Then $x = a \oplus x^*$, $\operatorname{supp}(x^*) \subseteq S$, $|x^*| \le \sum_{j=0}^4 \lfloor \lambda \ell_j(L) \rfloor \le \lfloor \lambda L \rfloor = s_{\max}(m, m-L)$, and by Proposition 1 and `I1` ($C_{\mathrm{cov}} < U_C$),
$$K(m, w) \le 8^5 \prod_{j=0}^4 (\ell_j(m-w)+1)^2 U_C^{\ell_j(m-w)} \le 32768 (m+1)^{10} U_C^{m-w}.$$

---

## 3. Uniform Stockham $\mathbb{F}_3$-Walsh Boolean-Circuit Preprocessing

Given $DB \in \{0,1\}^n$, define $DB_{\mathrm{pad}}[x] = DB[x]$ for $x < n$ and $0$ for $n \le x < N$, its $\mathbb{F}_3$-Walsh transform $W$, and (for $m \ge 32$, $0 \le q < B$) the unnormalized bucket-filtered inverse tables $DB^{(q)}$:
$$W(u) := \sum_{x \in \{0,1\}^m} (-1)^{\langle u, x \rangle} DB_{\mathrm{pad}}[x] \bmod 3, \qquad DB^{(q)}[x] := \sum_{\substack{u \in \{0,1\}^m \\ |u| \in \mathcal{B}_q}} (-1)^{\langle u, x \rangle} W(u) \bmod 3.$$

### 3.1 Exact 20-Gate Fan-In-2 $\mathbb{F}_3$ Butterfly $\mathsf{BF}_3$

For canonical 2-bit $\mathbb{F}_3$ inputs $(a_1, a_0)$ and $(b_1, b_0)$, define $\mathsf{BF}_3((a_1,a_0),(b_1,b_0)) \mapsto ((s_1,s_0),(d_1,d_0))$ over fan-in-2 $\{\land, \lor, \neg\}$:
1. **Zero indicators (4 gates):** $a_{\mathrm{nz}} = a_1 \lor a_0$, $b_{\mathrm{nz}} = b_1 \lor b_0$, $a_z = \neg a_{\mathrm{nz}}$, $b_z = \neg b_{\mathrm{nz}}$.
2. **Shared minterms (8 AND gates):** $p_{10} = a_0 \land b_z$, $p_{20} = a_1 \land b_z$, $p_{01} = a_z \land b_0$, $p_{02} = a_z \land b_1$, $p_{22} = a_1 \land b_1$, $p_{11} = a_0 \land b_0$, $p_{21} = a_1 \land b_0$, $p_{12} = a_0 \land b_1$.
3. **Recombination (8 OR gates):** $s_0 = (p_{10} \lor p_{01}) \lor p_{22}$, $s_1 = (p_{20} \lor p_{02}) \lor p_{11}$, $d_0 = (p_{10} \lor p_{02}) \lor p_{21}$, $d_1 = (p_{20} \lor p_{01}) \lor p_{12}$.

*Exhaustive 9-input check:* $s_0 = 1 \iff (a,b) \in \{(1,0),(0,1),(2,2)\}$ ($a+b \equiv 1$) and $s_1 = 1 \iff (a,b) \in \{(2,0),(0,2),(1,1)\}$ ($a+b \equiv 2$); $d_0 = 1 \iff (a,b) \in \{(1,0),(0,2),(2,1)\}$ ($a-b \equiv 1$) and $d_1 = 1 \iff (a,b) \in \{(2,0),(0,1),(1,2)\}$ ($a-b \equiv 2$). Each pair is mutually exclusive, producing canonical encodings of $(a+b)\bmod 3$ and $(a-b)\bmod 3$ in **20 gates**.

### 3.2 Stockham Perfect-Shuffle Circuit $\mathsf{FWHT}_m$

On $N = 2^m$ canonical $\mathbb{F}_3$ pairs $L^{(0)}[0..N-1]$, $\mathsf{FWHT}_m$ has $m$ stages $t = 1,\dots,m$, each with $2^{m-1}$ butterflies $j \in \{0,\dots,2^{m-1}-1\}$:
$$\big(L^{(t)}[2j],\; L^{(t)}[2j+1]\big) := \mathsf{BF}_3\!\left(L^{(t-1)}[j],\; L^{(t-1)}[j + 2^{m-1}]\right).$$

**Claim (Normal-Order Stockham Invariant).** *For every $0 \le t \le m$ and $y = (y_{m-1}\dots y_0)_2$,*
$$L^{(t)}[y] = \sum_{x_{m-1},\dots,x_{m-t} \in \{0,1\}} (-1)^{\sum_{r=0}^{t-1} y_{t-1-r} x_{m-1-r}} L^{(0)}[x_{m-1},\dots,x_{m-t}, y_{m-1},\dots,y_t] \bmod 3.$$
*At $t = m$, $L^{(m)}[u] = \sum_{x \in \{0,1\}^m} (-1)^{\langle u, x \rangle} L^{(0)}[x] \bmod 3$ in exact normal bit order, using exactly $10 m N$ gates.*

*Proof.* Clear at $t = 0$. For $t - 1 \to t$, write $y = 2j + y_0$ with $j = (y_{m-1},\dots,y_1)_2$; then $j$ and $j + 2^{m-1}$ have bits $(x_{m-t}, y_{m-1},\dots,y_1)$ for $x_{m-t} \in \{0,1\}$. By the inductive hypothesis and $\mathsf{BF}_3$,
$$L^{(t)}[2j+y_0] = \sum_{x_{m-t} \in \{0,1\}} (-1)^{y_0 x_{m-t}} L^{(t-1)}[x_{m-t}, y_{m-1},\dots,y_1]$$
gives the stage-$t$ formula. At $t = m$, the sign exponent is $\sum_{r=0}^{m-1} u_{m-1-r} x_{m-1-r} = \langle u, x \rangle$. Gate count: $m \cdot 2^{m-1} \cdot 20 = 10 m N$. $\square$

### 3.3 Lemma 1 (L-Uniform Preprocessing, $P(n) = O(n \log_2 n)$, $S(n) = O(n)$)

**Lemma 1.** *For every $n \ge 2$, deterministic $\mathsf{Preprocess}(DB)$ is computed by an explicitly L-uniform (LOGSPACE-uniform) fan-in-2 Boolean circuit $C_n$ over $\{\land, \lor, \neg\}$:*
1. *For $m < 32$: $D'_0 = DB_{\mathrm{pad}}$ ($N$ bits), $D'_1 = W$ ($2N$ bits), $|C_n| = 10 m N + 2$ gates.*
2. *For $m \ge 32$: $D'_0 = (DB_{\mathrm{pad}}, DB^{(0)},\dots,DB^{(B-1)})$ ($(2B+1)N$ bits), $D'_1 = W$ ($2N$ bits), $|C_n| = 10(B+1) m N + 2 \le 20(B_0+1) n \lceil \log_2 n \rceil + 2 = O(n \log_2 n)$ gates.*
*Hence $S(n) = \max(|D'_0|, |D'_1|) \le (2B_0+1)N < 2(2B_0+1)n = O(n)$ and $|D'_0| + |D'_1| \le (2B_0+3)N = O(n)$. The original input $DB$ is discarded after setup ($DB_{\mathrm{pad}} \subseteq D'_0$ is charged inside $|D'_0|$).*

*Proof.* Build $C_n$ as: (i) constant-0 wire $z_0 := DB[0] \land (\neg DB[0])$ (2 gates); (ii) pad $DB_{\mathrm{pad}}[x] = DB[x]$ ($x < n$) and $z_0$ ($x \ge n$), feed canonical pairs $(z_0, DB_{\mathrm{pad}}[x])$ to forward $\mathsf{FWHT}_m$ ($k = 0$) outputting $W[0..N-1]$ ($10 m N$ gates; stop if $m < 32$); (iii) for $m \ge 32$ and each $q \in \{0,\dots,B-1\}$, run parallel $\mathsf{FWHT}_m$ ($k = q + 1$) whose stage-0 input at $u$ is wired to $W[u]$ if $b_q \le |u| < b_{q+1}$ and to $(z_0, z_0)$ otherwise (0 gates), outputting $DB^{(q)}[0..N-1]$ ($10 B m N$ gates). Total gates: $10(B+1)mN + 2 = O(n \log_2 n)$. (If bounded fan-out $\le 2$ is also imposed, each $\mathsf{BF}_3$ input wire has fan-out $4$ ($2$ copy gates $x \lor x$ per wire, $8$ per butterfly), each $DB[x]$ ($x < n$) and $W[u]$ bit uses at most $1$ copy gate to separate the $D'_0$/$D'_1$ output tap (plus $2$ copy gates on $DB[0]$ feeding $z_0$), and $z_0$ feeds at most $(2B+1)N - 2n \le (2B_0+1)N$ leaves (two $(z_0,z_0)$ wires per masked position across $B-1$ inverse transforms, $N$ high-bits in $k=0$, and up to $2(N-n)$ padding wires), which a balanced binary fan-out tree implements in $< (2B_0+1)N$ copy gates — preserving $O(n \log_2 n)$ size and L-uniformity.)

*L-uniformity:* Label gates by $O(\log n)$-bit tuples `(0,0)` ($\neg DB[0]$), `(0,1)` ($z_0$), and `(1, k, t, j, g)` ($0 \le k \le B$, $1 \le t \le m$, $0 \le j < 2^{m-1}$, $0 \le g < 20$). Given $n$ in binary and a gate ID, a deterministic log-space TM computes $m = \lceil \log_2 n \rceil$, sets $B = 0$ if $m < 32$ and $B = \min(B_0, m+1)$ if $m \ge 32$, computes $q_{\mathrm{sz}}, r_{\mathrm{sz}}, b_q, b_{q+1}$, and popcounts $|x|$ — all $O(\log m + 1) = O(\log n)$-bit integers — and emits predecessors:
- $t = 1, k = 0$: canonical pairs $(z_0, DB_{\mathrm{pad}}[j])$ and $(z_0, DB_{\mathrm{pad}}[j + 2^{m-1}])$;
- $t = 1, k = q+1 \ge 1$ ($m \ge 32$): for $x \in \{j, j + 2^{m-1}\}$, if $b_q \le |x| < b_{q+1}$ wire to output slot $(x \bmod 2)$ of butterfly $(0, m, \lfloor x/2 \rfloor)$, else $(z_0, z_0)$;
- $t \ge 2$ ($m \ge 2$): output slot $(j \bmod 2)$ of butterflies $(k, t-1, \lfloor j/2 \rfloor)$ and $(k, t-1, \lfloor j/2 \rfloor + 2^{m-2})$.
All wiring uses $O(\log n)$ space. $\square$

---

## 4. Complete Online Protocol Specification

Servers are indexed $0, 1$ (corresponding to Servers 1, 2 in `rules.md`, holding $D'_0, D'_1$). All online algorithms are deterministic given client randomness $r \leftarrow \{0,1\}^m$.

### 4.1 Common Online Setup & $\mathsf{Query}$

Given $n$ ($m = \lceil \log_2 n \rceil$), each online party sets $\mathsf{active} := \mathrm{false}$ if $m < 32$; otherwise it computes $B, b_0,\dots,b_B$, $d, W_{\mathrm{cut}}, D(w), s_{\max}(m,w)$, covering codes $\mathcal{C}(0),\dots,\mathcal{C}(\lceil m/5 \rceil)$, potential $F(m,w)$, and $G = \mathsf{BuildCode}(m)$ (Section 8), setting $\mathsf{active} := (\Phi(G) < 2^m)$. If $\mathsf{active} = \mathrm{true}$, it computes all $c_G(v) = Gv$ ($v \in \{1,\dots,2^d-1\}$), partitions them into $V_{\mathrm{heavy}}(G) = \{v \neq 0 : |c_G(v)| \ge W_{\mathrm{cut}}\}$ and $V_{\mathrm{light}}(G) = \{v \neq 0 : 1 \le |c_G(v)| < W_{\mathrm{cut}}\}$, and records $S_v = \{0,\dots,m-1\} \setminus \operatorname{supp}(c_G(v))$ (increasing) and $B_v = \{x : x \land c_G(v) = 0\}$.

**$\mathsf{Query}(n, i)$:** sample $r \leftarrow \{0,1\}^m$ uniformly ($m$ fair coins), set $y := i \oplus r$, state $st := (i, r)$, and send $q_0 := r$ to Server 0 and $q_1 := y$ to Server 1.

### 4.2 Fallback Mode ($\mathsf{active} = \mathrm{false}$)

- $\mathsf{Answer}_0$: output $a_0 := \varepsilon$ (0 probes, 0 bits).
- $\mathsf{Answer}_1$: read and output all $2N$ bits of $W[0..N-1]$.
- $\mathsf{Reconstruct}$: output $(-1)^m \sum_{u=0}^{N-1} (-1)^{\langle u, i \rangle} W[u] \bmod 3 \in \{0,1\}$.

### 4.3 Active Mode ($\mathsf{active} = \mathrm{true}$)

**$\mathsf{Answer}_0(n, D'_0, r)$** (depends solely on $n, D'_0, r$): emit $a_0 = a_0^{\mathrm{heavy}} \parallel a_0^{\mathrm{light}}$:
1. *$a_0^{\mathrm{heavy}}$:* for each $v \in V_{\mathrm{heavy}}(G)$ (increasing $v$), for each $x \in B_v$ in increasing order of the $(m-w_v)$-bit integer $x|_{S_v}$, probe and append the 1-bit value $DB_{\mathrm{pad}}[r \oplus x]$.
2. *$a_0^{\mathrm{light}}$:* for each $v \in V_{\mathrm{light}}(G)$ (increasing $v$, $w_v = |c_G(v)|$), for each center $a \in \mathcal{A}_{S_v}$ in canonical mixed-radix index order $\mathrm{idx} \in \{0,\dots,K(m,w_v)-1\}$, for each $t = 0,\dots,\min(D(w_v), m-w_v)$, for each $t$-subset $e \subseteq S_v$ in lexicographic order (combination iterator), for each bucket $q = 0,\dots,B-1$, probe and append the 2-bit value $DB^{(q)}[r \oplus a \oplus e]$.

**Tail Window & $\mathsf{EmitTail}(v, x^*)$:** For $v \in V_{\mathrm{light}}(G)$ ($w = w_v$) and folded $x^* \in B_v$ with $A = \operatorname{supp}(x^*)$ ($|A| = s \le s_{\max}(m,w)$) and $\bar{A} = \{0,\dots,m-1\} \setminus A$, writing $\eta = p_\eta / q_\eta$ in reduced form, define for $q \in \{0,\dots,B-1\}$:
$$k_{\mathrm{lo}}(q, s, w) := \left\lfloor \frac{q_\eta(s - D(w)) + p_\eta(2b_q - m)}{2 q_\eta} \right\rfloor, \qquad k_{\mathrm{hi}}(q, s, w) := k_{\mathrm{lo}}(q, s, w) + D(w),$$
$$k_0(q, s, w) := \max(0, k_{\mathrm{lo}}), \qquad k_1(q, s, w) := \min(s, k_{\mathrm{hi}}),$$
$$\mathcal{T}_q(x^*) := \big\{u \in \{0,1\}^m : |u| \in \mathcal{B}_q,\; \langle u, x^* \rangle \notin [k_0, k_1]\big\}.$$
(If $k_0 > k_1$, $[k_0, k_1] = \emptyset$ and every $u$ with $|u| \in \mathcal{B}_q$ lies in $\mathcal{T}_q(x^*)$.) Subroutine $\mathsf{EmitTail}(v, x^*)$ loops over $q = 0,\dots,B-1$, $b \in [b_q, b_{q+1})$, and $k \in \{0,\dots,s\} \setminus [k_0, k_1]$: setting $j := b - k$, if $0 \le j \le m - s$ it iterates lexicographically over all $k$-subsets $I_A \subseteq A$ and $j$-subsets $I_{\bar{A}} \subseteq \bar{A}$, forms $u$ with $\operatorname{supp}(u) = I_A \cup I_{\bar{A}}$, probes $W[u]$ (2 bits), and appends it.

**$\mathsf{Answer}_1(n, D'_1, y)$:** Let $v^*(y)$ be the smallest $v \in \{1,\dots,2^d-1\}$ with $y \land c_G(v) = 0$, or $\bot$ if none exists. Emit a **2-bit mode header**:
- **Mode `00` ($v^*(y) \in V_{\mathrm{heavy}}(G)$):** output `00` (0 probes, 2 bits).
- **Mode `01` ($v^*(y) \in V_{\mathrm{light}}(G)$):** output `01`, set $v := v^*(y)$, run $(a_v, x_v^*, \mathrm{idx}_v) := \mathsf{Fold}_5(S_v, y)$, and run $\mathsf{EmitTail}(v, x_v^*)$.
- **Mode `10` ($v^*(y) = \bot$):** output `10`.
  1. Form $M_y \in \mathbb{F}_2^{d \times m}$ with rows $y \land c_G(e_1),\dots,y \land c_G(e_d)$, compute its $\mathbb{F}_2$-RREF, and extract the standard free-variable basis $h_1,\dots,h_{m-d}$ of $L_y^\perp = \ker_{\mathbb{F}_2}(M_y)$ in increasing free-column order (each $h_t$ has $1$ at the $t$-th free column, $0$ at all other free columns, and pivot bits determined by the RREF rows).
  2. For each $\beta \in \{0,1\}^{m-d}$ in increasing integer order, form $u(\beta) = \bigoplus_{t=1}^{m-d} \beta_t h_t$, probe $W[u(\beta)]$ (2 bits), and append it.
  3. For each $v \in V_{\mathrm{light}}(G)$ (increasing $v$), set $x_v := y \land \overline{c_G(v)} \in B_v$, run $(a_v, x_v^*, \mathrm{idx}_v) := \mathsf{Fold}_5(S_v, x_v)$, and run $\mathsf{EmitTail}(v, x_v^*)$.

**$\mathsf{Reconstruct}(n, i, (i, r), a_0, a_1)$:** Set $y := i \oplus r$, compute $v^*(y)$, precompute the $(2m+1)\times(2m+1)$ Pascal triangle mod 3 (using the standard convention $\binom{a}{b} = 0$ for $0 \le a < b$), and compute the starting bit-offset $\mathrm{base}_v$ within $a_0^{\mathrm{heavy}}$ (for $v \in V_{\mathrm{heavy}}$, block size $2^{m-w_v}$) and within $a_0^{\mathrm{light}}$ (for $v \in V_{\mathrm{light}}$, block size $2 B K(m,w_v)\operatorname{Vol}(m-w_v, D(w_v))$; note $a_0^{\mathrm{light}}$ begins at bit $|a_0^{\mathrm{heavy}}|$ of $a_0$).

Define $\mathsf{RecoverLight}(v, x_v, \text{stream})$ for $v \in V_{\mathrm{light}}(G)$, $x_v \in B_v$:
1. Run $(a_v, x_v^*, \mathrm{idx}_v) := \mathsf{Fold}_5(S_v, x_v)$; set $r_{\mathrm{base}} := r \oplus a_v$, $A := \operatorname{supp}(x_v^*)$, $s := |x_v^*|$.
2. For each $q = 0,\dots,B-1$, compute $k_0, k_1$. If $k_0 > k_1$, set $\tilde{Q}_q(k) := 0$ ($\forall k$). Otherwise set $r_{\deg}(q) := k_1 - k_0 \le \min(D(w_v), s)$ and compute over $\mathbb{F}_3$ (using the mod-3 Pascal triangle, with the $j = t$ term of $c_{q,t}$ equal to $1$ and $\binom{a}{b} = 0$ for $0 \le a < b$, so when $k_0 = 0$ all $j > t$ terms vanish and $c_{q,t} = 1$):
   $$c_{q,t} := (-1)^{k_0}\sum_{j=t}^{r_{\deg}(q)} (-1)^{j-t}\binom{k_0 + j - t - 1}{j - t} \bmod 3, \qquad \alpha_{q,a} := (-1)^a\sum_{t=a}^{r_{\deg}(q)} (-1)^t c_{q,t}\binom{s - a}{t - a} \bmod 3,$$
   and $\tilde{Q}_q(k) := \sum_{t=0}^{r_{\deg}(q)} c_{q,t}\binom{k}{t} \bmod 3$ for $0 \le k \le s$.
3. *Polynomial part ($a_0$):* Jump to bit offset $\mathrm{base}_v + \mathrm{idx}_v \cdot 2B\operatorname{Vol}(m-w_v, D(w_v))$ within $a_0^{\mathrm{light}}$ (i.e., bit $|a_0^{\mathrm{heavy}}| + \mathrm{base}_v + \mathrm{idx}_v \cdot 2B\operatorname{Vol}(m-w_v, D(w_v))$ of $a_0$). Initialize $S_{\mathrm{poly}} := 0 \in \mathbb{F}_3$. Scan $t = 0,\dots,\min(D(w_v), m-w_v)$ and all $t$-subsets $e \subseteq S_v$ lexicographically in lockstep with Server 0: if $e \land \overline{x_v^*} = 0$ (i.e. $e \subseteq A$), read $DB^{(q)}[r_{\mathrm{base}} \oplus e]$ for $q = 0,\dots,B-1$ and whenever $k_0(q) \le k_1(q)$ and $t \le r_{\deg}(q)$ add $\alpha_{q,t} DB^{(q)}[r_{\mathrm{base}} \oplus e] \bmod 3$ to $S_{\mathrm{poly}}$; else advance the cursor by $2B$ bits.
4. *Tail part ($a_1$):* Initialize $S_{\mathrm{tail}} := 0 \in \mathbb{F}_3$. Run the exact $(q, b, k, I_A, I_{\bar{A}})$ loop of $\mathsf{EmitTail}(v, x_v^*)$, reading each 2-bit $W[u]$ from `stream` and adding $(-1)^{\langle u, r_{\mathrm{base}}\rangle}((-1)^k - \tilde{Q}_q(k)) W[u] \bmod 3$ to $S_{\mathrm{tail}}$.
5. Return $(-1)^m(S_{\mathrm{poly}} + S_{\mathrm{tail}}) \bmod 3$.

Finish by mode:
- **Mode `00` ($v = v^*(y) \in V_{\mathrm{heavy}}$):** output $a_0^{\mathrm{heavy}}[\mathrm{base}_v + \mathrm{int}(y|_{S_v})]$.
- **Mode `01` ($v = v^*(y) \in V_{\mathrm{light}}$):** output $\mathsf{RecoverLight}(v, y, a_1[2:])$.
- **Mode `10` ($v^*(y) = \bot$):** compute the same free-variable RREF basis $h_1,\dots,h_{m-d}$ of $L_y^\perp$, read $W[u(\beta)]$ from $a_1[2 : 2 + 2^{m-d+1}]$ to form $\Sigma := (-1)^{m-d}\sum_\beta (-1)^{\langle u(\beta), i\rangle} W[u(\beta)] \bmod 3$; place a cursor at bit $2 + 2^{m-d+1}$ of $a_1$, sum $b_v = DB_{\mathrm{pad}}[r \oplus x_v]$ over $v \in V_{\mathrm{heavy}}$ (from $a_0^{\mathrm{heavy}}$) and $v \in V_{\mathrm{light}}$ in increasing order of $v$ (via $\mathsf{RecoverLight}(v, x_v, \text{cursor})$) where $x_v = y \land \overline{c_G(v)}$, giving $S_{\mathrm{punc}}$; output $(\Sigma - S_{\mathrm{punc}}) \bmod 3$.

---

## 5. Perfect Correctness Proof

### 5.1 Lemma 2 (Clamped Newton–Vandermonde $\mathbb{F}_3$ Identity)

**Lemma 2.** *For every $v \in V_{\mathrm{light}}(G)$ and $x_v \in B_v$, $\mathsf{RecoverLight}(v, x_v, \text{stream})$ returns $DB_{\mathrm{pad}}[r \oplus x_v]$ identically.*

*Proof.* By $\mathbb{F}_3$-Walsh inversion ($2^m \equiv (-1)^m \not\equiv 0 \pmod 3$), $r \oplus x_v = r_{\mathrm{base}} \oplus x_v^*$, and Proposition 0's partition $\bigsqcup_{q=0}^{B-1} \mathcal{B}_q = \{0,\dots,m\}$,
$$DB_{\mathrm{pad}}[r \oplus x_v] = (-1)^m \sum_{q=0}^{B-1} \sum_{|u| \in \mathcal{B}_q} (-1)^{\langle u, r_{\mathrm{base}} \rangle} (-1)^{\langle u, x_v^* \rangle} W(u) \bmod 3.$$
Fix $q \in \{0,\dots,B-1\}$. If $k_0 > k_1$, $\tilde{Q}_q \equiv 0$, $S_{\mathrm{poly}}$ receives $0$ from bucket $q$, and $\mathcal{T}_q(x_v^*) = \{u : |u| \in \mathcal{B}_q\}$, so $S_{\mathrm{tail}}$ supplies the exact bucket-$q$ sum. If $k_0 \le k_1$, let $r_{\deg} = k_1 - k_0$ and define the integer-valued polynomial $Q(k) := (-1)^{k_0}\sum_{j=0}^{r_{\deg}} (-2)^j \binom{k - k_0}{j}$. For every integer $k \in [k_0, k_1]$, $0 \le k - k_0 \le r_{\deg}$ so
$$Q(k) = (-1)^{k_0}\sum_{j=0}^{k-k_0} (-2)^j \binom{k-k_0}{j} = (-1)^{k_0}(1-2)^{k-k_0} = (-1)^k \quad (\text{in }\mathbb{Z},\text{ hence mod }3).$$
By Chu–Vandermonde $\binom{k-k_0}{j} = \sum_{t=0}^j \binom{-k_0}{j-t}\binom{k}{t}$ (with $\binom{-k_0}{0}=1$, $\binom{-k_0}{d}=(-1)^d\binom{k_0+d-1}{d}$ for $d \ge 1$) and $(-2)^j \equiv 1 \pmod 3$, we have $Q(k) \equiv \sum_{t=0}^{r_{\deg}} c_{q,t}\binom{k}{t} \equiv \tilde{Q}_q(k) \pmod 3$ for all $k \ge 0$; thus $(-1)^k - \tilde{Q}_q(k) \equiv 0 \pmod 3$ on $[k_0, k_1]$.

Next, using $u_j = \frac{1 - (-1)^{u_j}}{2}$ for $u_j \in \{0,1\}$ and $A = \operatorname{supp}(x_v^*)$ ($|A| = s$),
$$\binom{\langle u, x_v^* \rangle}{t} = \sum_{\substack{T \subseteq A \\ |T|=t}} \prod_{j \in T} u_j = 2^{-t} \sum_{\substack{e \subseteq A \\ |e| \le t}} (-1)^{|e|} \binom{s - |e|}{t - |e|} (-1)^{\langle u, e \rangle}.$$
Using $2^{-t} \equiv (-1)^t \pmod 3$ and summing over $t = 0,\dots,r_{\deg}$ gives $\tilde{Q}_q(\langle u, x_v^*\rangle) \equiv \sum_{e \subseteq A, |e| \le r_{\deg}} \alpha_{q,|e|}(-1)^{\langle u, e \rangle} \pmod 3$, whence
$$\sum_{|u| \in \mathcal{B}_q} (-1)^{\langle u, r_{\mathrm{base}}\rangle} \tilde{Q}_q(\langle u, x_v^*\rangle) W(u) \equiv \sum_{\substack{e \subseteq A \\ |e| \le r_{\deg}}} \alpha_{q,|e|} DB^{(q)}[r_{\mathrm{base}} \oplus e] \pmod 3.$$
Since $A \subseteq S_v$ and $r_{\deg} \le \min(D(w_v), s)$, every needed $e$ lies in Server 0's block $(v, \mathrm{idx}_v)$, so $S_{\mathrm{poly}}$ sums the left-hand side over all $q$, $S_{\mathrm{tail}}$ corrects $\tilde{Q}_q(k)$ to $(-1)^k$ on every $u \in \mathcal{T}_q(x_v^*)$ (and they already match outside $\mathcal{T}_q(x_v^*)$), and multiplying by $(-1)^m \bmod 3$ yields $DB_{\mathrm{pad}}[r \oplus x_v]$. $\square$

### 5.2 Lemma 3 (Punctured-Flat $\mathbb{F}_3$ Identity) and Theorem 1

**Lemma 3.** *If $\mathsf{active} = \mathrm{true}$ and $v^*(y) = \bot$ (Mode `10`), then:*
1. *$\psi_y(v) := y \land c_G(v)$ is an injective $\mathbb{F}_2$-linear map $\mathbb{F}_2^d \to \mathbb{F}_2^m$, so $L_y = \psi_y(\mathbb{F}_2^d) = \operatorname{rowspan}(M_y)$ has dimension $d$ and $L_y^\perp = \ker_{\mathbb{F}_2}(M_y)$ has dimension $m - d$.*
2. *For every $v \neq 0$, $i \oplus \psi_y(v) = r \oplus x_v$ where $x_v := y \land \overline{c_G(v)} \in B_v$.*
3. *$DB[i] \equiv (-1)^{m-d}\sum_{u \in L_y^\perp} (-1)^{\langle u, i \rangle} W(u) - \sum_{v \neq 0} DB_{\mathrm{pad}}[r \oplus x_v] \pmod 3$.*

*Proof.* (1) Bitwise AND distributes over XOR, so $\psi_y$ is $\mathbb{F}_2$-linear; $v^*(y) = \bot$ means $\ker(\psi_y) = \{0\}$, hence $\dim L_y = d$ and $\dim L_y^\perp = m - d$. (2) $y = \psi_y(v) \oplus x_v$ and $i = r \oplus y$ imply $i \oplus \psi_y(v) = r \oplus x_v$, with $x_v \land c_G(v) = 0$. (3) By character orthogonality $\sum_{u \in L_y^\perp} (-1)^{\langle u, z \rangle} = 2^{m-d}\mathbf{1}_{z \in L_y}$,
$$\sum_{u \in L_y^\perp} (-1)^{\langle u, i \rangle} W(u) \equiv 2^{m-d} \sum_{z \in L_y} DB_{\mathrm{pad}}[i \oplus z] \equiv (-1)^{m-d}\!\left(DB[i] + \sum_{v \neq 0} DB_{\mathrm{pad}}[r \oplus x_v]\right) \pmod 3,$$
using $DB_{\mathrm{pad}}[i] = DB[i]$ ($i < n$), $2^{m-d} \equiv (-1)^{m-d} \pmod 3$, and (2). Multiplying by $(-1)^{m-d}$ gives (3). $\square$

**Theorem 1 (Perfect Correctness).** *For every $n \ge 2$, $DB \in \{0,1\}^n$, $i \in [n]$, and $r \in \{0,1\}^m$, $\mathsf{Reconstruct}$ outputs $DB[i]$ with probability $1$.*

*Proof.* Fallback mode recovers $DB[i]$ by $\mathbb{F}_3$-Walsh inversion. In active mode: Mode `00` reads $DB_{\mathrm{pad}}[r \oplus y] = DB[i]$ directly from $a_0^{\mathrm{heavy}}$; Mode `01` recovers $DB_{\mathrm{pad}}[r \oplus y] = DB[i]$ by Lemma 2; Mode `10` has $V_{\mathrm{heavy}} \sqcup V_{\mathrm{light}} = \mathbb{F}_2^d \setminus \{0\}$ (since $\Phi(G) < 2^m$ and $F(m,0) = 2^m$ forbid $|c_G(v)| = 0$), recovers every heavy puncture bit from $a_0^{\mathrm{heavy}}$ and every light puncture bit by Lemma 2, and subtracts their sum from $\Sigma$ to obtain $DB[i] \bmod 3 \in \{0,1\}$ by Lemma 3. $\square$

---

## 6. Theorem 2 (Perfect One-Server View Indistinguishability)

**Theorem 2.** *For every $n \ge 2$, $DB \in \{0,1\}^n$, $i, i' \in [n]$, and server $j \in \{0,1\}$, $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$.*

*Proof.* Both $\mathsf{Preprocess}(DB)$ and $\mathsf{Answer}_j(n, D'_j, q_j)$ are deterministic with no server randomness, and $(D'_0, D'_1)$ depends only on $DB$. Hence for fixed $(n, DB)$, Server $j$'s complete view (local state $D'_j$, received query $q_j$, all persistent/transient addresses and values accessed, internal execution transcript, and outgoing reply $a_j$ including mode header and length) is a deterministic function $\mathcal{F}_{j,n,DB}(q_j)$ of $q_j$. Since $q_0 = r \sim \mathrm{Unif}(\{0,1\}^m)$ and $q_1 = i \oplus r \sim \mathrm{Unif}(\{0,1\}^m)$ (as $r \mapsto i \oplus r$ is a bijection on $\{0,1\}^m$) for every $i \in [n]$, we have $q_j(i) \equiv q_j(i')$, whence $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$. $\square$

---

## 7. Lemma 4 (Disjoint-Bucket Hypergeometric Tail Bound)

For $m \ge 32$ and $1 \le w \le W_{\mathrm{cut}} - 1$, define the exact positive integer
$$T_{\mathrm{base}}(m, w) := \left\lceil 2 y^{-D(w)} U_{M_1}^{s_{\max}(m, w)} U_{M_2}^{m - s_{\max}(m, w)} \right\rceil.$$

**Lemma 4.** *For every $m \ge 32$, $v \in V_{\mathrm{light}}(G)$ of weight $w \in \{1,\dots,W_{\mathrm{cut}}-1\}$, and $x^* \in B_v$ of weight $s = |x^*| \le s_{\max}(m,w)$,*
$$\sum_{q=0}^{B-1} |\mathcal{T}_q(x^*)| < 2^{2 \lfloor m/B \rfloor} T_{\mathrm{base}}(m, w).$$

*Proof.* Let $A = \operatorname{supp}(x^*)$ ($|A| = s$) and $\bar{A} = \{0,\dots,m-1\} \setminus A$. For $u \in \{0,1\}^m$ with $b = |u|$, $k = |u|_A|$, $j = b - k = |u|_{\bar{A}}|$, set
$$Z(u) := (2k - s) - \eta(2b - m) = (1 - \eta)\sum_{r \in A}(2u_r - 1) - \eta\sum_{r \in \bar{A}}(2u_r - 1),$$
since $(2k-s) + (2j-(m-s)) = 2b - m$. Factoring across coordinates gives, for both signs $\sigma \in \{+1, -1\}$,
$$\sum_{u \in \{0,1\}^m} y^{\sigma Z(u)} = \prod_{r \in A}\!\left(y^{\sigma(1-\eta)} + y^{-\sigma(1-\eta)}\right)\prod_{r \in \bar{A}}\!\left(y^{-\sigma\eta} + y^{\sigma\eta}\right) = M_1^s M_2^{m-s},$$
where $M_1 = y^{1-\eta} + y^{-(1-\eta)}$ and $M_2 = y^\eta + y^{-\eta}$.

Fix $q \in \{0,\dots,B-1\}$ and $u \in \mathcal{T}_q(x^*)$. Set $c_q := \frac{s + \eta(2b_q - m)}{2}$ (so $k_{\mathrm{lo}} = \lfloor c_q - D(w)/2 \rfloor$, $k_{\mathrm{hi}} = k_{\mathrm{lo}} + D(w)$) and $\Delta_q := b - b_q \in [0, \lfloor m/B \rfloor]$ (Proposition 0). Then $2(k - c_q) = Z(u) + 2\eta\Delta_q$. Since $0 \le k \le s$ and $k \notin [k_0, k_1]$:
- *Upper tail ($k > k_1$):* $k_1 = k_{\mathrm{hi}}$, so $k \ge k_{\mathrm{hi}} + 1 > c_q + D(w)/2 \implies Z(u) > D(w) - 2\eta\lfloor m/B \rfloor$, whence $1 < y^{2\eta\lfloor m/B \rfloor} y^{-D(w)} y^{Z(u)}$ ($y > 1$, `R3`).
- *Lower tail ($k < k_0$):* $k_0 = k_{\mathrm{lo}}$, so $k \le k_{\mathrm{lo}} - 1 < c_q - D(w)/2 \implies -Z(u) - 2\eta\Delta_q > D(w) \implies -Z(u) > D(w)$ ($\eta > 0$, `R2`), whence $1 < y^{-D(w)} y^{-Z(u)}$.

Because $\mathcal{B}_0,\dots,\mathcal{B}_{B-1}$ are disjoint (Proposition 0), $\mathcal{T}_0(x^*),\dots,\mathcal{T}_{B-1}(x^*)$ are **pairwise disjoint** subsets of $\{0,1\}^m$. Summing over $\bigsqcup_{q=0}^{B-1} \mathcal{T}_q(x^*)$ at once yields
$$\sum_{q=0}^{B-1} |\mathcal{T}_q(x^*)| < y^{-D(w)}\!\left(y^{2\eta\lfloor m/B \rfloor}\sum_{u} y^{Z(u)} + \sum_{u} y^{-Z(u)}\right) = \big(1 + y^{2\eta\lfloor m/B \rfloor}\big) y^{-D(w)} M_1^s M_2^{m-s}.$$
By `R2` ($2\eta < 1/2$) and `R3` ($1 < y < 16$), $y^{2\eta} < 16^{1/2} = 2^2$, so $1 + y^{2\eta\lfloor m/B \rfloor} \le 2 \cdot 2^{2\lfloor m/B \rfloor}$. By `I4`–`I5`, $1 < y^{1-\eta} < r_1^+$ and $1 < y^\eta < r_2^+$; since $z \mapsto z + z^{-1}$ strictly increases on $[1,\infty)$, `R5` gives $M_1 < U_{M_1}$ and $M_2 < U_{M_2}$. By `R6` ($0 < U_{M_2} < U_{M_1}$), $M_1^s M_2^{m-s} < U_{M_1}^{s_{\max}(m,w)} U_{M_2}^{m - s_{\max}(m,w)}$. Combining yields the lemma. $\square$

---

## 8. Deterministic Code Construction $\mathsf{BuildCode}(m)$ and Potential Bounds

For $m \ge 32$ and $w \in \{0,\dots,m\}$, define the exact positive integer potential
$$F(m, w) := \begin{cases}
  2^m & w = 0, \\
  K(m, w)\cdot\operatorname{Vol}(m - w, D(w)) + T_{\mathrm{base}}(m, w) & 1 \le w \le W_{\mathrm{cut}} - 1, \\
  2^{m - w} & W_{\mathrm{cut}} \le w \le m,
\end{cases}$$
where $\operatorname{Vol}(L, D) := \sum_{t=0}^{\min(D, L)} \binom{L}{t}$, and $\Phi(G) := \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} F(m, |c_G(v)|)$.

**Algorithm $\mathsf{BuildCode}(m)$:**
1. Compute the Pascal DP table $E[0][k] := F(m, k)$ and $E[r][k] := E[r-1][k] + E[r-1][k+1]$ for $1 \le r \le m$, $0 \le k \le m - r$ (so $E[r][k] = \sum_{j=0}^r \binom{r}{j} F(m, k+j)$).
2. Set $w^{(0)}[v] := 0$ for all $v \in \mathbb{F}_2^d \setminus \{0\}$.
3. For $t = 1,\dots,m$: choose the lexicographically first $g_t \in \mathbb{F}_2^d$ minimizing
   $$S(t, g) := \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} E[m - t]\big[w^{(t-1)}[v] + \langle g, v \rangle_{\mathbb{F}_2}\big],$$
   and update $w^{(t)}[v] := w^{(t-1)}[v] + \langle g_t, v \rangle_{\mathbb{F}_2}$.
4. Return $G$ with rows $g_1,\dots,g_m$ and $\Phi(G) = S(m, g_m)$.

### 8.1 Lemma 5 (Exact Binomial Potential Bound)

**Lemma 5.** *For every $m \ge 32$, $G = \mathsf{BuildCode}(m)$ satisfies $\Phi(G) \le (2^d - 1) 2^{-m} E[m][0] < 32804 (m + 1)^{10} 2^{\alpha_0 m}$.*

*Proof.* For each $t$ and $v \neq 0$, $\langle g, v \rangle_{\mathbb{F}_2}$ is uniform on $\{0,1\}$ as $g$ ranges over $\mathbb{F}_2^d$, so
$$S(t, g_t) \le \frac{1}{2^d}\sum_{g \in \mathbb{F}_2^d} S(t, g) = \frac{1}{2}\sum_{v \neq 0} E[m-t+1][w^{(t-1)}[v]] = \frac{1}{2} S(t-1, g_{t-1})$$
(with $S(0, \cdot) = (2^d-1)E[m][0]$). Inducting $t = 1,\dots,m$ yields $\Phi(G) = S(m, g_m) \le (2^d-1) 2^{-m} E[m][0]$.

Now split $2^{-m} E[m][0] = 2^{-m}\sum_{w=0}^m \binom{m}{w} F(m, w) = S_0 + S_1 + S_2 + S_3$:
1. *$w = 0$:* $S_0 = 2^{-m}\binom{m}{0} 2^m = 1$.
2. *Heavy ($W_{\mathrm{cut}} \le w \le m$):* Since $w \ge W_{\mathrm{cut}} > \tau m - 1$ and $u_1 = 6/5 > 1$, $1 < \frac{6}{5} u_1^{-\tau m} u_1^w$, so
   $$S_1 = \sum_{w=W_{\mathrm{cut}}}^m \binom{m}{w} 2^{-w} < \frac{6}{5} u_1^{-\tau m}\!\left(1 + \frac{u_1}{2}\right)^m = \frac{6}{5}\!\left(\frac{8}{5}\cdot\left(\frac{6}{5}\right)^{-37/100}\right)^m = \frac{6}{5} B_1^m < 2 \cdot 2^{\gamma_0 m} \quad (\text{`I7`}),$$
   where $B_1 := (8/5)(6/5)^{-37/100}$.
3. *Light Server 0 ($1 \le w \le W_{\mathrm{cut}}-1$):* By Section 2.1, $K(m,w) \le 32768(m+1)^{10} U_C^{m-w}$. Since $0 < v_2 < 1$ (`R4`), $D(w) \le \rho_0 m + \rho_1 w$, and $v_2^{-\rho_1} < U_V$ (`I2`), we have $\operatorname{Vol}(m-w, D(w)) \le v_2^{-D(w)}(1+v_2)^{m-w} \le v_2^{-\rho_0 m} U_V^w (1+v_2)^{m-w}$. Setting $B_2 := U_{A_2} v_2^{-\rho_0}$, `R7` and `I8` give
   $$S_2 \le 32768(m+1)^{10} v_2^{-\rho_0 m}\!\left(\frac{(1+v_2)U_C + U_V}{2}\right)^m < 32768(m+1)^{10} B_2^m < 32768(m+1)^{10} 2^{\gamma_0 m}.$$
4. *Light Server 1 ($1 \le w \le W_{\mathrm{cut}}-1$):* Since $D(w) > \rho_0 m + \rho_1 w - 1$, $1 < y < 16$ (`R3`), $y^{-\rho_1} < U_T$ (`I3`), $s_{\max}(m,w) \le \lambda(m-w)$, $0 < U_{M_2} < U_{M_1}$ (`R6`), and $U_{M_1}^\lambda U_{M_2}^{1-\lambda} < U_R$ (`I6`),
   $$T_{\mathrm{base}}(m, w) < 1 + 2y \cdot y^{-\rho_0 m} U_T^w U_R^{m-w} U_{M_2}^w < 1 + 32 y^{-\rho_0 m} U_R^{m-w}(U_{M_2} U_T)^w.$$
   Setting $B_3 := U_{A_3} y^{-\rho_0}$, summing over $w$ and applying `R8` and `I9` gives
   $$S_3 < 1 + 32 y^{-\rho_0 m}\!\left(\frac{U_R + U_{M_2} U_T}{2}\right)^m < 1 + 32 B_3^m < 1 + 32 \cdot 2^{\gamma_0 m}.$$

Adding all four terms gives $2^{-m} E[m][0] < (32768 + 32 + 2 + 1 + 1)(m+1)^{10} 2^{\gamma_0 m} = 32804(m+1)^{10} 2^{\gamma_0 m}$. Multiplying by $2^d - 1 < 2^{\delta_0 m}$ and using $\delta_0 + \gamma_0 = \alpha_0$ yields the lemma. $\square$

### 8.2 Corollary 1 (Guard Activation) and Lemma 6 (Polynomial Absorption)

**Corollary 1.** *For every $m \ge 600$ ($n > 2^{599}$), $\Phi(G) < 2^m$, hence $\mathsf{active} = \mathrm{true}$ and $\operatorname{rank}_{\mathbb{F}_2}(G) = d$.*

*Proof.* By Lemma 5 and `R9` ($\alpha_0 < 4/5$), it suffices to show $32804(m+1)^{10} < 2^{m/5}$ for $m \ge 600$. At $m = 600$, $32804 \cdot 601^{10} = 201684035820004752122555301656804 < 1329227995784915872903807060280344576 = 2^{120}$. For $m \to m+1$ ($m \ge 600$), the LHS ratio is $\le (602/601)^{10}$ while the RHS ratio is $2^{1/5}$; since $(602/601)^{50} = \sum_{k=0}^{50}\binom{50}{k}601^{-k} < \sum_{k=0}^\infty (50/601)^k = 601/551 < 2$, we have $(602/601)^{10} < 2^{1/5}$. Since $F(m,w) \ge 0$ and $F(m,0) = 2^m$, $\Phi(G) < 2^m$ forces $|c_G(v)| \ge 1$ for all $v \neq 0$, so $\operatorname{rank}_{\mathbb{F}_2}(G) = d$. $\square$

**Lemma 6.** *For any fixed integer $p \ge 0$ and $C_p := p!(4 \cdot 10^{129})^p$, every $m \ge 32$ (with $B = \min(B_0, m+1)$ and $n > 2^{m-1}$) satisfies*
$$(m + 1)^p \cdot 2^{2\lfloor m/B \rfloor} \cdot 2^{\alpha_0 m} < 2 C_p \cdot n^\alpha.$$

*Proof.* By Proposition 0, $2^{2\lfloor m/B \rfloor} 2^{\alpha_0 m} \le 2^{(\alpha_0 + 2/B_0)m} = 2^{(\alpha - \varepsilon_{\mathrm{rem}})m}$. Using $e^z > z^p/p!$ with $z = \varepsilon_{\mathrm{rem}} m \ln 2$, $\ln 2 > 1/2$ (`certificate.md` Sec. 3), $\varepsilon_{\mathrm{rem}} > 10^{-129}$ (`R9`), and $m+1 \le 2m$:
$$(m+1)^p \le 2^p m^p < \frac{2^p p!}{(\varepsilon_{\mathrm{rem}}\ln 2)^p} 2^{\varepsilon_{\mathrm{rem}} m} < C_p 2^{\varepsilon_{\mathrm{rem}} m}.$$
Since $2^{\alpha m} < (2n)^\alpha < 2 n^\alpha$, multiplying proves the claim. $\square$

---

## 9. Explicit-Address Bit-RAM Accounting and Joint Theorem

We account for all six resources jointly in the bit-RAM / uniform-circuit model of `rules.md`, charging every bit operation, explicit binary address computation, persistent and transient memory read/write, counter, arithmetic, RREF, combination iterator, and serialization. Every online party's combined persistent and transient memory fits in $2^{O(m)}$ bits, so **every single-bit memory read or write (persistent or transient) uses an explicit $O(m)$-bit binary address and is charged $O(m)$ bit operations** (reading or writing an $O(m)$-bit integer in transient RAM is conservatively charged $O(m^2)$ bit operations). All bounds hold deterministically in the worst case over every $DB \in \{0,1\}^n$, $i \in [n]$, and $r \in \{0,1\}^m$.

The finite prefix $m < 600$ ($n \le 2^{599}$) has bounded constant cost $O(1)$, absorbed into asymptotic constants. Assume $m \ge 600$ ($\mathsf{active} = \mathrm{true}$ by Corollary 1) and define $\Psi(m) := 2^{2\lfloor m/B \rfloor} \cdot 32804(m+1)^{10} 2^{\alpha_0 m}$. By Lemma 5, $\Phi(G) < \Psi(m)$, and $2^{m-d} < 2 \cdot 2^{(1-\delta_0)m} = 2 \cdot 2^{\alpha_0 m} < \Psi(m)$.

### 9.1 Online Setup (Each Party, Explicit $O(m)$-Bit Addressing)

1. *Parameters & buckets:* $O(Bm^2 + m^3) = O(m^3)$ bit ops (as $B \le m+1$).
2. *5-block covering codes $\mathcal{C}(0),\dots,\mathcal{C}(\lceil m/5 \rceil)$:* For each $\ell \le (m+4)/5$, greedy set cover over $2^\ell$ centers and $\le 2^\ell$ ball offsets with a $2^\ell$-bit uncovered array (charging $O(m)$ bit ops per transient bit access) takes $O(m \cdot \ell \cdot 2^{3\ell}) = O(m^2 2^{3\ell})$ bit ops; summed over $\ell$, total $O(m^3 2^{3m/5}) \ll O(2^{\alpha_0 m})$ (since $\alpha_0 > 3/4 > 3/5$).
3. *Computing $F(m, w)$:* Pascal triangle of $\binom{a}{b}$ ($0 \le a, b \le m$, $m+1$ bits each) and $\operatorname{Vol}(m-w, D(w))$ take $O(m^4)$ bit ops; $K(m,w)$ takes $O(m^4)$; $T_{\mathrm{base}}(m,w)$ raises fixed constant-bit rationals to powers $\le m$ ($O(m)$-bit integers, $O(m^4)$ per $w$), total $O(m^5)$. Every $F(m,w) \le 2^{2m} + 1 + 2 \cdot 16^m < 2^{4m+2}$ (`R6`), at most $4m+2$ bits.
4. *$\mathsf{BuildCode}(m)$:* Table $E[r][k]$ has $O(m^2)$ entries of $\le 5m+2$ bits, built in $O(m^4)$ bit ops. Row selection tests $2^d$ candidates against $2^d - 1$ vectors over $m$ rows, charging $O(m^2)$ per $(g, v)$ pair (parity, transient lookup of $w^{(t-1)}[v]$ and $E[m-t][\cdot]$, and $O(m)$-bit addition): total $O(m^3 2^{2d})$ bit ops. Since $\gamma_0 > 1/2$, $2d \le (1-\gamma_0)m < m/2 < \alpha_0 m$, so $O(m^3 2^{2d}) = O(m^3 2^{m/2}) \ll O(2^{\alpha_0 m})$. Codeword generation takes $O(m^3 2^d)$.
Total setup: $O(m^5 + m^3 2^{3m/5}) = O(\Psi(m))$ bit ops.

### 9.2 Server 0, Server 1, and Client Online Resources

- **Explicit persistent addressing:** $DB_{\mathrm{pad}}[x]$ is at bit address $x$ in $D'_0$; $DB^{(q)}[x]$ is at bit address $N + 2(qN + x)$ in $D'_0$ ($O(m)$-bit address computed in $O(m)$ bit ops); $W[u]$ is at bit address $2u$ in $D'_1$ ($O(m)$ bit ops).
- **Server 0 ($T_0, |a_0|, U_0$):**
  $$T_0(n) = |a_0| = \sum_{v \in V_{\mathrm{heavy}}} 2^{m-w_v} + \sum_{v \in V_{\mathrm{light}}} 2 B K(m,w_v)\operatorname{Vol}(m-w_v, D(w_v)) \le 2 B_0 \Phi(G) < 2 B_0 \Psi(m).$$
  Under global $O(m)$-bit transient addressing, advancing combination/mixed-radix iterators, reading $m$-bit centers $a$ from $\mathcal{C}(\ell_j)$, forming $r \oplus x$ or $r \oplus a \oplus e$, and performing each persistent probe take $O(m^2)$ bit ops per probe, giving $U_0(n) = O(\Psi(m) + m^2 T_0(n)) = O(m^2 \Psi(m))$.
- **Server 1 ($T_1, |a_1|, U_1$):** Mode classification takes $O(m^2 2^d)$ bit ops; $\mathsf{Fold}_5$ scans $\le 5 \cdot 2^{\lceil m/5 \rceil}$ centers ($O(m^2 2^{m/5})$ per $v$), totaling $O(m^2 2^{d + m/5}) \ll O(2^{\alpha_0 m})$ across all $v$ ($\delta_0 + 1/5 < 9/20 < \alpha_0$). In Mode `10`, $\mathbb{F}_2$-RREF takes $O(m^3 d) = O(m^4)$ bit ops, and computing $u(\beta) = \bigoplus_{t=1}^{m-d} \beta_t h_t$ directly in $O(m)$-bit-addressed transient RAM takes $O(m^3)$ bit ops per $\beta$, giving $2^{m-d+1}$ probes and $O(m^3 2^{m-d}) = O(m^3 \Psi(m))$ bit ops. By Lemma 4, across all light $v$, total tail probes are $< 2 \cdot 2^{2\lfloor m/B \rfloor} \Phi(G) < 2\Psi(m)$, so $T_1(n) < 4\Psi(m)$ and $|a_1| \le 2 + T_1(n) < 2 + 4\Psi(m)$. In $\mathsf{EmitTail}$, computing $k_0, k_1$ takes $O(B_0 m^2)$ per $v$, the partitioned outer $(q,b,k)$ loop visits each $(b,k)$ at most once ($(m+1)^2$ iterations at $O(m^2)$ each $= O(m^4)$ per $v$), and each inner combination yields a distinct $u \in \mathcal{T}_q(x_v^*)$ in $O(m^2)$ bit ops; hence $U_1(n) = O(m^4 2^d + m^3 \Psi(m)) = O(m^3 \Psi(m))$.
- **Client ($L(n)$):** $\mathsf{Query}$ uses $O(m^2)$ bit ops (under $O(m)$-bit transient addressing) and sends $|q_0| + |q_1| = 2m$ bits. $\mathsf{Reconstruct}$ runs setup ($O(\Psi(m))$), $(2m+1)^2$ mod-3 Pascal triangle ($O(m^3)$), $a_0$ offset table ($O(m^3 2^d)$), mode/folding ($O(m^2 2^{d+m/5})$), Mode `10` RREF + $\Sigma$ ($O(m^3 2^{m-d})$), and per light $v$: mod-3 coefficients ($O(B_0 m^3)$ per $v$), jump + lockstep scan of center block $\mathrm{idx}_v$ in $a_0^{\mathrm{light}}$ ($O(m^2 B_0 \operatorname{Vol}(m-w_v, D(w_v)))$ per $v$, summing to $O(m^2 B_0 \Phi(G))$), and lockstep tail processing ($O(m^4 2^d + m^2 T_1(n))$). Total: $L(n) = O(m^3 \Psi(m))$.

### 9.3 Theorem 3 (Joint Resource Summary)

**Theorem 3.** *For every $n \ge 2$, the uniform protocol family $\{\Pi_n\}_{n \ge 2}$ satisfies perfect correctness (Theorem 1), perfect one-server view indistinguishability (Theorem 2), and the joint worst-case resource bounds below on every randomness branch (constants independent of $DB, i, r$):*

| Resource | Proved upper bound | Envelope | Growth index | Reference |
|---|---|---|---:|---|
| $T(n)$ | $T_0 + T_1 < (2B_0 + 4)\Psi(m)$ | $O(n^\alpha)$ | $\alpha$ | Lemmas 4–6, Sec. 9.2 |
| $S(n)$ | $\max(|D'_0|, |D'_1|) \le (2B_0 + 1)2^m$ (total $\le (2B_0 + 3)2^m$) | $O(n)$ | $1$ | Lemma 1 |
| $C(n)$ | $2m + |a_0| + |a_1| \le 2m + 2 + (2B_0 + 4)\Psi(m)$ | $O(n^\alpha)$ | $\alpha$ | Lemmas 4–6, Sec. 9.2 |
| $P(n)$ | $10(B+1)m 2^m + 2 \le 20(B_0 + 1)n\lceil \log_2 n \rceil + 2$ | $O(n \log_2 n)$ | $1$ | Lemma 1 |
| $U(n)$ | $U_0 + U_1 = O(m^3 \Psi(m))$ | $O(n^\alpha)$ | $\alpha$ | Lemmas 4–6, Sec. 9.1–9.2 |
| $L(n)$ | $O(m^3 \Psi(m))$ | $O(n^\alpha)$ | $\alpha$ | Lemmas 4–6, Sec. 9.1–9.2 |

*Proof.* Since $m^3 \Psi(m) \le 32804 (m+1)^{13} 2^{2\lfloor m/B \rfloor} 2^{\alpha_0 m}$, Lemma 6 ($p = 13$) gives $T, C, U, L = O(n^\alpha)$ for all $n > 2^{599}$, and hence all $n \ge 2$ after absorbing the finite prefix $2 \le n \le 2^{599}$. Lemma 1 gives $S(n) = O(n)$ (and $|D'_0| + |D'_1| = O(n)$) and $P(n) = O(n \log_2 n)$. All six bounds hold jointly for the exact same scheme and parameters, matching `bounds.json` and `submission.json`, with `constant_probe_bound = null`. $\square$
