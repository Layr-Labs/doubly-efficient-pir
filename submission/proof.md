# Linear-Degree Covering-Code Hybrid Punctured Affine Flats and Weight-Filtered Alman–Williams Rigidity over $\mathbb{F}_3$: Two-Server PIR with Server-Work Index $790551/1000000$

## 1. Main Theorem and Novelty

### Theorem 1 (Main Result)
There exists an explicit, uniform family of single-round, stateless-client, two-server PIR-with-preprocessing protocols $\Pi_n = (\mathsf{Preprocess}, \mathsf{Query}, \mathsf{Answer}_0, \mathsf{Answer}_1, \mathsf{Reconstruct})$ for every integer $n \ge 2$ and static database $DB \in \{0,1\}^n$ such that, without computational assumptions, private client hints, nonuniform advice, or online server-to-server communication:

1. **Perfect Correctness:** For every $n \ge 2$, $DB \in \{0,1\}^n$, and $i \in [n]$, $\Pr[\mathsf{Reconstruct}(n,i,st,a_0,a_1)=DB[i]]=1$ over the uniform client coins $r \in \mathbb{F}_2^m$ ($\mathsf{Preprocess}$, $\mathsf{Answer}_0$, $\mathsf{Answer}_1$, $\mathsf{Reconstruct}$ are deterministic).
2. **Perfect One-Server View Privacy:** For every $n \ge 2$, $DB \in \{0,1\}^n$, $i,i' \in [n]$, and $j \in \{0,1\}$, the complete view of server $j$ (persistent state, query, memory addresses/values read, intermediate computation, branch decisions, reply length, headers, outgoing reply) satisfies $\mathsf{View}_j(DB,i) \equiv \mathsf{View}_j(DB,i')$.
3. **Joint Deterministic Worst-Case Resource Bounds:** On every execution branch (worst case over $DB, i, r$), jointly for the same protocol and parameters under the bit-addressed RAM / bit-operation model:
   - $T(n) = O(n^{790551/1000000})$ (data-memory bit probes; index $790551/1000000$, `constant_probe_bound: null`),
   - $S(n) = (2m+3)2^m = O(n\log_2 n)$ (max per-server storage; total storage $(2m+5)2^m = O(n\log_2 n)$, index $1$),
   - $C(n) = O(n^{790551/1000000})$ (total communication including headers; index $790551/1000000$),
   - $P(n) = O(n(\log_2 n)^3)$ (total preprocessing bit ops across both servers; index $1$),
   - $U(n) = O(n^{790551/1000000})$ (**primary scored** total online server bit ops; index $790551/1000000$),
   - $L(n) = O(n^{790551/1000000})$ (total client bit ops; index $790551/1000000$).

In particular, $\alpha = 790551/1000000 = 0.790551 < 0.790581 < 0.790871 < 0.792441 < \frac{1}{2}\log_2(3) \approx 0.79248125 < H(1/4) \approx 0.811278 < 41/50 = 0.82$.

### Novelty Relative to Prior Constructions
- **Henzinger–Ragavan (EUROCRYPT 2026; ePrint 2025/2008):** Multilinear polynomial encoding of degree $\lfloor m/2 \rfloor$ over $\mathbb{F}_2$ with finite-difference Hamming balls gives $T(n), U(n) = n^{H(1/4)+o(1)} \approx n^{0.811278+o(1)}$ (and $O(n^{41/50})$ in the baseline).
- **Henzinger–Ragavan (arXiv:2611.11859, 2026):** Modular-form cone-delta functions achieve $n+1$ bits storage per server with $O(n^{0.82})$ probes.
- **Pure Punctured Affine Flats ($\frac{1}{2}\log_2 3$ barrier):** Asymmetric raw/Walsh–Hadamard encoding with a binary linear code $C = \{c(v): v \in \mathbb{F}_2^d\}$ balances Server 1's $L_y^\perp$ flat sum ($2^{m-d}$) against Server 0's cubes $B_v$ ($\mathbb{E}[2^{m-|c|}] = (3/2)^m$), hitting the $\mathrm{BEC}(1/2)$ barrier $\frac{1}{2}\log_2(3) \approx 0.79248125$.
- **Constant-Degree Weight-Filtered Alman–Williams Hybrids ($0.792441 \to 0.790871 \to 0.790581$):** Replacing full cubes $B_v$ on light codewords ($1 \le |c(v)| < W$) by weight-filtered radius-$D$ $\mathbb{F}_3$ Hamming balls plus Server 1 hypergeometric tails first broke $\frac{1}{2}\log_2(3)$ to $0.792441$; antipodal $K=2$ folding dropped the exponent to $0.790871$; deterministic 5-block greedy covering-code folding ($\lambda = 12/25$) lowered it further to $0.790581$.
- **Our New Refinement — Weight-Adaptive Linear Polynomial Degree $D(w) = \lfloor \rho_0 m + w/25 \rfloor$ ($0.790551$):**
  A constant polynomial degree $D = \lfloor \rho m \rfloor$ across all light weights $w = |c(v)| < W$ leaves a mismatch between Server 0's ball-volume peak weight ($w_2^* \approx 0.343m$) and Server 1's hypergeometric tail peak weight ($w_3^* \approx 0.365m$). Allowing the public degree to scale linearly with the public codeword weight $w = |c(v)|$,
  $$D(w) := \left\lfloor \rho_0 m + \frac{w}{25} \right\rfloor = \left\lfloor \frac{11277 m + 1600 w}{40000} \right\rfloor,$$
  simultaneously trims Server 0's radius at lighter codewords and expands the polynomial interpolation window at heavier light codewords—without leaking anything about $x^*$ (since $w = |c(v)|$ depends only on the public code $G$) and without breaking the exact single-line binomial-theorem Chernoff factorization of $B_2$ and $B_3$ (because $v_2^{-D(w)} \le v_2^{-\rho_0 m} \hat{V}^w$ and $t^{5D(w)} < t^{-5} t^{5\rho_0 m} \hat{T}^w$ remain pure exponentials in $w$). Combined with 5-block greedy covering-code folding ($\lambda = 12/25$), the rational-slope window ($t = 63/100$, slope $1/5$), Pascal DP code construction, and an exact rational `artanh` certificate, this lowers the proved exponent from $0.790581$ to **$790551/1000000 = 0.790551$**—within $1.4 \times 10^{-6}$ of the continuous per-weight theoretical optimum ($\approx 0.7905497$) of this covering-code hybrid family—while preserving $O(n\log_2 n)$ storage and $O(n(\log_2 n)^3)$ preprocessing.

---

## 2. Notation, Parameters, Covering Codes, and Greedy Linear Code

### 2.1 Notation
For $n \ge 2$, set $m := \lceil \log_2 n \rceil \ge 1$ and $N := 2^m \in [n, 2n)$. Identify $x \in \mathbb{F}_2^m$ with $\sum_{j=0}^{m-1} x_j 2^j \in \{0,\dots,N-1\}$ via $\mathrm{bin}_m$. Zero-pad $DB \in \{0,1\}^n$ (1-based) to $DB_{\mathrm{pad}}[x] := DB[x+1]$ for $0 \le x < n$ and $0$ for $n \le x < N$. Write $x^* := \mathrm{bin}_m(i-1)$ for $i \in [n]$.

For $a,b \in \mathbb{F}_2^m$: $a \oplus b$ is bitwise XOR; $a * b$ is bitwise AND; $\bar{a} := \mathbf{1} \oplus a$; $\mathrm{supp}(a) := \{j : a_j=1\}$; $|a| := |\mathrm{supp}(a)|$; $a \preceq b$ means $\mathrm{supp}(a) \subseteq \mathrm{supp}(b)$; $\langle a,b\rangle_{\mathbb{Z}} := |a*b| \in \{0,\dots,m\}$; $\langle a,b\rangle := \langle a,b\rangle_{\mathbb{Z}} \bmod 2$. Note $(-1)^{\langle a,b\rangle} = (-1)^{\langle a,b\rangle_{\mathbb{Z}}} \in \{1, 2\} \subset \mathbb{F}_3$. Elements of $\mathbb{F}_3 = \{0,1,2\}$ use 2 bits (`00`$\mapsto 0$, `01`$\mapsto 1$, `10`$\mapsto 2$), with $O(1)$ bit ops per field op, $2 \equiv -1$, $2^{-1} \equiv -1$, and $(-2)^j \equiv 1 \pmod 3$. Identify $v \in \mathbb{F}_2^d$ with $\sum_{a=0}^{d-1} v_a 2^a \in \{0,\dots,2^d-1\}$ in canonical order.

### 2.2 Fixed Public Rational Parameters
$$\lambda := \frac{12}{25},\quad \tau := \frac{369}{1000},\quad \rho_0 := \frac{11277}{40000} = \frac{281925}{1000000},\quad \rho_1 := \frac{1}{25},\quad \gamma_0 := \frac{581101}{1000000},$$
$$\delta_0 := \frac{1-\gamma_0}{2} = \frac{418899}{2000000},\quad \alpha_0 := \frac{1+\gamma_0}{2} = \frac{1581101}{2000000},\quad \alpha := \frac{790551}{1000000},\quad \varepsilon := \alpha - \alpha_0 = \frac{1}{2000000},$$
$$u_1 := \frac{117}{100},\quad v_2 := \frac{2109}{2500},\quad t := \frac{63}{100}.$$
Define the exact positive rationals
$$M_1 := t^{-4} + t^{4} = \left(\frac{100}{63}\right)^4 + \left(\frac{63}{100}\right)^4 = \frac{10248155780267521}{1575296100000000}, \qquad M_2 := t^{-1} + t = \frac{100}{63} + \frac{63}{100} = \frac{13969}{6300}.$$
Notice $M_1 - M_2 = (t^{-4} - t^{-1})(1 - t^5) > 0$, so $M_1 > M_2 > 2$.

For any $n \ge 2$ ($m = \lceil \log_2 n \rceil$), every party deterministically computes:
$$W := \lfloor \tau m \rfloor,\qquad \tilde{d} := \lfloor \delta_0 m \rfloor,$$
and for every integer weight $w \in \{0, 1, \dots, m\}$, the **weight-adaptive polynomial degree** and folded-weight bound:
$$D(w) := \left\lfloor \rho_0 m + \rho_1 w \right\rfloor = \left\lfloor \frac{11277 m + 1600 w}{40000} \right\rfloor,\qquad s_{\max}(m, w) := \left\lfloor \frac{12(m - w)}{25} \right\rfloor.$$
Note that $0 \le D(w) \le \lfloor 12877 m / 40000 \rfloor < m$ for every $m \ge 1$ and $w \in \{0, \dots, m\}$. Define the exact positive integer **weight-indexed hypergeometric tail cap**:
$$T_{\mathrm{cap}}(m, w) := \left\lceil 2 \cdot t^{5 D(w)} M_1^{s_{\max}(m, w)} M_2^{m - s_{\max}(m, w)} \right\rceil = \left\lceil \frac{2 \cdot 63^{5D(w)} \cdot 10248155780267521^{s_{\max}(m,w)} \cdot 13969^{m - s_{\max}(m,w)}}{100^{5D(w)} \cdot 1575296100000000^{s_{\max}(m,w)} \cdot 6300^{m - s_{\max}(m,w)}} \right\rceil.$$

### 2.3 Deterministic 5-Block Greedy Covering Codes
For each integer block length $\ell \in \{0, 1, \dots, \lceil m/5 \rceil\}$, set block covering radius $R(\ell) := \lfloor 12\ell / 25 \rfloor$ and deterministically construct an ordered list $\mathcal{C}(\ell) = (a^{(\ell)}_0, \dots, a^{(\ell)}_{|\mathcal{C}(\ell)|-1})$ of vectors in $\{0,1\}^\ell$:
- If $\ell = 0$: $\mathcal{C}(0) := (\varepsilon)$ ($|\mathcal{C}(0)| = 1$).
- If $\ell \ge 1$: Initialize the uncovered set $U := \{0,1\}^\ell$ (stored as a $2^\ell$-bit array). While $U \neq \emptyset$:
  1. For each candidate $a \in \{0,\dots,2^\ell-1\}$ in canonical order, count $|\{z \in U : |a \oplus z| \le R(\ell)\}|$.
  2. Pick $a^*$ maximizing this count (smallest canonical $a^*$ on ties), append $a^*$ to $\mathcal{C}(\ell)$, and remove $\{z \in U : |a^* \oplus z| \le R(\ell)\}$ from $U$.

Since each round covers at least one vector (any $a \in U$ covers itself), the loop terminates in $|\mathcal{C}(\ell)| \le 2^\ell$ rounds, and every $x \in \{0,1\}^\ell$ has at least one $a \in \mathcal{C}(\ell)$ with $|x \oplus a| \le R(\ell)$.

For any $w \in \{0, \dots, m\}$, write $L := m - w$ and define the 5 balanced block lengths $L_j := \lfloor (L + j)/5 \rfloor$ ($j = 0,1,2,3,4$). Since $\sum_{j=0}^4 L_j = L$ and $0 \le L_j \le \lceil m/5 \rceil$, define the exact 5-block product covering-code size
$$K(m, w) := \prod_{j=0}^{4} |\mathcal{C}(L_j)| \le 2^{m - w}.$$

#### Proposition 1 (Elementary Stein–Lovász–Johnson Covering Bound)
Let $C_{\mathrm{cov}} := 2 \lambda^\lambda (1-\lambda)^{1-\lambda} = (24/25)^{12/25}(26/25)^{13/25}$. For every integer $\ell \ge 0$, $|\mathcal{C}(\ell)| \le 5(\ell+1)^2 C_{\mathrm{cov}}^\ell$. Consequently, for every $m \ge 1$ and $w \in \{0,\dots,m\}$,
$$K(m, w) \le 3125 (m + 1)^{10} C_{\mathrm{cov}}^{m - w}.$$

*Proof.* For $\ell = 0$, $|\mathcal{C}(0)| = 1 \le 5(0+1)^2 C_{\mathrm{cov}}^0$. Now fix $\ell \ge 1$ and let $R = \lfloor \lambda \ell \rfloor$, $V = \sum_{t=0}^R \binom{\ell}{t} \ge \binom{\ell}{R}$. Let $U_k$ be the uncovered set after $k$ greedy rounds ($|U_0| = 2^\ell$). At round $k + 1$, by double counting over all $a \in \{0,1\}^\ell$, the average coverage is $\frac{1}{2^\ell}\sum_{a \in \{0,1\}^\ell} |U_k \cap B(a, R)| = \frac{V}{2^\ell}|U_k|$. Since the greedy choice achieves at least the average, $|U_{k+1}| \le (1 - V/2^\ell)|U_k|$, so by induction and $1 - x \le e^{-x}$, $|U_k| \le 2^\ell e^{-k V / 2^\ell}$. At $k_0 := \lceil \ell \cdot 2^\ell / V \rceil$, $k_0 V / 2^\ell \ge \ell > \ell \ln 2$, so $|U_{k_0}| < 2^\ell \cdot 2^{-\ell} = 1$, forcing $U_{k_0} = \emptyset$. Thus
$$|\mathcal{C}(\ell)| \le k_0 < \frac{\ell \cdot 2^\ell}{\binom{\ell}{R}} + 1.$$
To lower-bound $\binom{\ell}{R}$ without Stirling's formula, set $p_k := \binom{\ell}{k}\lambda^k(1-\lambda)^{\ell-k}$ ($0 \le k \le \ell$). The ratio $p_{k+1}/p_k = \frac{(\ell-k)\lambda}{(k+1)(1-\lambda)}$ is $\ge 1$ iff $k + 1 \le \lambda(\ell+1)$, so $p_k$ is maximized at $k^* := \lfloor \lambda(\ell+1) \rfloor$, giving $p_{k^*} \ge \frac{1}{\ell+1}$ (since $\sum_{k=0}^\ell p_k = 1$). Because $\lambda \ell \le \lambda(\ell+1) < \lambda \ell + 1$, we have $k^* \in \{R, R+1\}$. If $k^* = R$, then $p_R \ge \frac{1}{\ell+1} > \frac{1}{2(\ell+1)}$. If $k^* = R + 1$, then since $R + 1 > \lambda \ell$ (even when $R = 0$) and $\ell - R \le \ell$,
$$\frac{p_{R+1}}{p_R} = \frac{(\ell - R)\lambda}{(R + 1)(1 - \lambda)} < \frac{\ell \lambda}{\lambda \ell (1 - \lambda)} = \frac{1}{1 - \lambda} = \frac{25}{13} < 2,$$
so again $p_R > \frac{1}{2(\ell+1)}$. Furthermore, since $R > \lambda \ell - 1$ and $\frac{1-\lambda}{\lambda} = \frac{13}{12} > 1$,
$$\lambda^{-R}(1-\lambda)^{-(\ell-R)} = \left(\frac{1-\lambda}{\lambda}\right)^R (1-\lambda)^{-\ell} > \frac{\lambda}{1-\lambda}\,\lambda^{-\lambda\ell}(1-\lambda)^{-(1-\lambda)\ell} = \frac{12}{13}\left(\frac{2}{C_{\mathrm{cov}}}\right)^\ell > \frac{1}{2}\left(\frac{2}{C_{\mathrm{cov}}}\right)^\ell.$$
Hence $\binom{\ell}{R} = p_R \lambda^{-R}(1-\lambda)^{-(\ell-R)} > \frac{1}{4(\ell+1)}(2/C_{\mathrm{cov}})^\ell$, which yields
$$|\mathcal{C}(\ell)| < 4\ell(\ell+1) C_{\mathrm{cov}}^\ell + 1 \le 5(\ell+1)^2 C_{\mathrm{cov}}^\ell$$
(since $C_{\mathrm{cov}}^{25} = (1 - \frac{1}{625})^{12}\frac{26}{25} \ge \frac{613}{625}\cdot\frac{26}{25} = \frac{15938}{15625} > 1$ by Bernoulli's inequality, so $C_{\mathrm{cov}} > 1$, and $\ell \ge 1$). Multiplying over $j = 0, \dots, 4$ using $L_j \le m$ and $\sum_{j=0}^4 L_j = m - w$ gives $K(m, w) \le \prod_{j=0}^4 5(m+1)^2 C_{\mathrm{cov}}^{L_j} = 3125(m+1)^{10} C_{\mathrm{cov}}^{m-w}$. $\square$

### 2.4 Potential Function, Pascal DP, Uniform Guard, and Greedy Linear Code
Define $F : \{0,\dots,m\} \to \mathbb{Z}_{>0}$ on three disjoint, exhaustive branches covering $\{0, \dots, m\}$ for every $m \ge 1$:
$$F(w) := \begin{cases}
2^m + K(m, 0)\sum_{t=0}^{D(0)} \binom{m}{t} + T_{\mathrm{cap}}(m, 0), & w = 0, \\
K(m, w)\sum_{t=0}^{\min(D(w), m-w)} \binom{m-w}{t} + T_{\mathrm{cap}}(m, w), & 1 \le w < W \text{ (light)}, \\
2^{m-w}, & \max(1, W) \le w \le m \text{ (heavy)}.
\end{cases}$$
Compute the exact integer Pascal DP table $E[r][a]$ ($0 \le r \le m$, $0 \le a \le m-r$) by
$$E[0][a] := F(a),\qquad E[r][a] := E[r-1][a] + E[r-1][a+1] = \sum_{x=0}^{r}\binom{r}{x}F(a+x).$$

**Uniform Dimension Guard:** Set $d := \tilde{d}$ if $\tilde{d} \ge 1$ and $(2^{\tilde{d}}-1)E[m][0] < 2^{2m}$; otherwise set $d := 0$ (fallback). Corollary 1 proves $d = \tilde{d} \ge 120$ for every $m \ge 600$ ($n > 2^{599}$).

**Greedy Linear Code Construction (when $d \ge 1$):** Build $G \in \mathbb{F}_2^{m \times d}$ with rows $g_0,\dots,g_{m-1} \in \mathbb{F}_2^d$, codewords $c(v) = Gv \in \mathbb{F}_2^m$ ($c(v)_j = \langle g_j, v \rangle$), and potential $\Phi(G) := \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} F(|c(v)|)$. Set $\mathrm{wt}_0(v) := 0$ for $v \neq 0$. For $j = 0, \dots, m-1$:
1. For each $g \in \{0,\dots,2^d-1\}$, compute $\mathrm{Score}_j(g) := \sum_{v \neq 0} E[m-1-j][\mathrm{wt}_j(v) + \langle g, v\rangle]$.
2. Choose $g_j$ minimizing $\mathrm{Score}_j(g)$ (smallest canonical $g$ on ties), and set $\mathrm{wt}_{j+1}(v) := \mathrm{wt}_j(v) + \langle g_j, v\rangle$.

#### Proposition 2 (Conditional-Expectation Bound and Injectivity)
When $d = \tilde{d} \ge 1$, the constructed $G$ satisfies $\Phi(G) \le 2^{-m}(2^d - 1)E[m][0] < 2^m$ and $|c(v)| \ge 1$ for all $v \neq 0$.

*Proof.* Set $\Psi_j := 2^{-(m-j)}\sum_{v\neq 0} E[m-j][\mathrm{wt}_j(v)]$. For each fixed $v \neq 0$, as $g$ ranges uniformly over $\mathbb{F}_2^d$, $\langle g, v \rangle$ takes values $0$ and $1$ equally often, so
$$\frac{1}{2^d}\sum_{g \in \mathbb{F}_2^d} 2^{-(m-1-j)}\mathrm{Score}_j(g) = \sum_{v \neq 0} 2^{-(m-j)}\bigl(E[m-1-j][\mathrm{wt}_j(v)] + E[m-1-j][\mathrm{wt}_j(v)+1]\bigr) = \Psi_j.$$
Choosing $g_j = \arg\min_g \mathrm{Score}_j(g)$ guarantees $\Psi_{j+1} = 2^{-(m-1-j)}\mathrm{Score}_j(g_j) \le \Psi_j$. By induction, $\Phi(G) = \Psi_m \le \Psi_0 = 2^{-m}(2^d - 1)E[m][0] < 2^m$ by the guard. Since $F(w) > 0$ for all $w$ and $F(0) > 2^m$, no $v \neq 0$ can have $|c(v)| = 0$. $\square$

Call $v \neq 0$ **heavy** if $|c(v)| \ge \max(1, W)$ and **light** if $1 \le |c(v)| < W$. Define $B_v := \{z \in \mathbb{F}_2^m : z \preceq \overline{c(v)}\}$ ($|B_v| = 2^{m-|c(v)|}$).

---

## 3. Uniform Two-Server Protocol Specification

### 3.1 Canonical Bit-RAM Iterators, 5-Block Covering Folding, and Subspace Basis
- **Canonical $k$-subsets:** Given sorted $S = (j_0 < \dots < j_{L-1}) \subseteq \{0,\dots,m-1\}$ and $0 \le k \le L$, enumerate all $\binom{L}{k}$ subsets in lexicographic order of index tuples $0 \le p_0 < \dots < p_{k-1} < L$ ($0 \in \mathbb{F}_2^m$ for $k=0$). Each step updates $(p_0,\dots,p_{k-1})$ and builds the $m$-bit vector in $O(m^2)$ bit ops.
- **5-block product covering code $\mathcal{C}_v \subseteq B_v$ and folding rule $\mathsf{Fold}_5(v, x_v) \to (\mathrm{idx}_v, a_v, x_v^*)$:**
  Given light $v$ (weight $w = |c(v)|$, sorted free coordinates $S_v = \{0,\dots,m-1\}\setminus\mathrm{supp}(c(v))$ of size $L = m - w$), partition $S_v$ sequentially into 5 contiguous blocks $S_{v,0}, \dots, S_{v,4}$ of sizes $L_j = \lfloor (L + j)/5 \rfloor$. Each 5-tuple $(c_0,\dots,c_4)$ with $0 \le c_j < |\mathcal{C}(L_j)|$ corresponds to a unique center $a(c_0,\dots,c_4) \in B_v$ (placing the $L_j$ bits of $a^{(L_j)}_{c_j}$ onto $S_{v,j}$, and $0$ outside $S_v$) and canonical mixed-radix index
  $$\mathrm{idx}(c_0,\dots,c_4) := \sum_{j=0}^{4} c_j \prod_{q=j+1}^{4} |\mathcal{C}(L_q)| \in \{0, 1, \dots, K(m, w) - 1\}.$$
  On input $x_v \in B_v$, $\mathsf{Fold}_5(v, x_v)$ extracts the 5 contiguous chunks $x^{(j)} \in \{0,1\}^{L_j}$ of $x_v$ on $S_{v,j}$; for each $j \in \{0,\dots,4\}$, finds the smallest index $c_j \in \{0,\dots,|\mathcal{C}(L_j)|-1\}$ such that $|x^{(j)} \oplus a^{(L_j)}_{c_j}| \le R(L_j) = \lfloor 12 L_j/25 \rfloor$; sets $\mathrm{idx}_v := \mathrm{idx}(c_0,\dots,c_4)$, $a_v := a(c_0,\dots,c_4) \in B_v$, and $x_v^* := x_v \oplus a_v \in B_v$. By the covering property on each block,
  $$x_v^* \in B_v, \qquad |x_v^*| = \sum_{j=0}^{4} |x^{(j)} \oplus a^{(L_j)}_{c_j}| \le \sum_{j=0}^{4} \left\lfloor \frac{12 L_j}{25} \right\rfloor \le \left\lfloor \frac{12(m-w)}{25} \right\rfloor = s_{\max}(m, w), \qquad (r \oplus a_v) \oplus x_v^* = r \oplus x_v.$$
- **Rational-slope window and tail set $\mathcal{T}_b(x; D_v)$:** For $x \in \mathbb{F}_2^m$ ($s = |x|$), $b \in \{0,\dots,m\}$, and integer degree $D_v \in \{0,\dots,m\}$, set
  $$k_{\mathrm{lo}}(s, b, D_v) := \left\lfloor \frac{2b + 5s - m - 5D_v}{10} \right\rfloor,\qquad k_{\mathrm{hi}}(s, b, D_v) := k_{\mathrm{lo}}(s, b, D_v) + D_v,$$
  $$\mathcal{T}_b(x; D_v) := \bigl\{u \in \mathbb{F}_2^m : |u| = b,\; \langle u, x\rangle_{\mathbb{Z}} \notin [k_{\mathrm{lo}}(s,b,D_v),\, k_{\mathrm{hi}}(s,b,D_v)]\bigr\}.$$
  Enumerate $\mathcal{T}_b(x; D_v)$ canonically without scanning $\mathbb{F}_2^m$: let $S_1 = \mathrm{supp}(x)$ and $S_0 = \{0,\dots,m-1\}\setminus S_1$ (sorted). For $k = \max(0, b-(m-s)), \dots, \min(s, b)$ skipping $k \in [k_{\mathrm{lo}}(s,b,D_v), k_{\mathrm{hi}}(s,b,D_v)]$, iterate canonically over $k$-subsets $u_1$ of $S_1$ and $(b-k)$-subsets $u_2$ of $S_0$, emitting $u = u_1 \oplus u_2$ (zero empty loops).
- **Canonical basis of $L_y^\perp$:** For $y \in \mathbb{F}_2^m$, define $L_y := \{y * c(v) : v \in \mathbb{F}_2^d\}$ and $L_y^\perp := \{u : \langle u, z\rangle = 0\;\forall z \in L_y\}$. Form the $d \times m$ binary matrix $M_y$ with rows $y * c(e_0), \dots, y * c(e_{d-1})$ and compute its unique RREF over $\mathbb{F}_2$ (pivoting columns $0 \to m-1$). When $\mathrm{rank}(M_y) = d$, let $P = \{p_0 < \dots < p_{d-1}\}$ be the pivot columns and $F = \{f_0 < \dots < f_{m-d-1}\}$ be the free columns. For $t = 0,\dots,m-d-1$, define $u^{(t)} \in \mathbb{F}_2^m$ with bit $f_t = 1$, bits $f_{t'} = 0$ ($t' \neq t$), and bit $p_a = \mathrm{RREF}(M_y)_{a, f_t}$. Enumerate $L_y^\perp$ via $u(\beta) := \bigoplus_{t=0}^{m-d-1} \beta_t u^{(t)}$ for $\beta = 0,\dots,2^{m-d}-1$.

### 3.2 Protocol Algorithms

#### $\mathsf{Preprocess}(n, DB) \to (D'_0, D'_1)$ (Deterministic)
1. Compute $m = \lceil \log_2 n \rceil$, $N = 2^m$, and $DB_{\mathrm{pad}}[0\dots N-1]$.
2. Compute $W(u) := \sum_{x \in \mathbb{F}_2^m} (-1)^{\langle u,x\rangle} DB_{\mathrm{pad}}[x] \pmod 3$ ($u \in \mathbb{F}_2^m$) via the standard in-place $m$-stage $\mathbb{F}_3$ butterfly network.
3. **Server 1 state $D'_1$:** Flat bit array of $2N$ bits storing $W[0\dots N-1]$ (2 bits at offset $2u$).
4. **Server 0 state $D'_0$:** For each $b = 0,\dots,m$, build transient $M_b[u] := W(u)$ if $|u|=b$ else $0$, run the in-place $\mathbb{F}_3$ butterfly on $M_b$ to obtain $DB_b[x] := \sum_{|u|=b} (-1)^{\langle u,x\rangle} W(u) \pmod 3$, and discard $M_b$ (and $W$ after $b=m$). Store $D'_0 = (DB_{\mathrm{pad}}, DB_0,\dots,DB_m)$ in $(2m+3)N$ bits ($DB_{\mathrm{pad}}[x]$ at offset $x$, $DB_b[x]$ at offset $N + 2(bN + x)$). No covering codes, generator matrix $G$, or keys are stored persistently.

#### $\mathsf{Query}(n, i) \to (st, q_0, q_1)$ (Stateless Client)
Compute $m = \lceil \log_2 n \rceil$, $x^* = \mathrm{bin}_m(i-1)$; sample $r \sim \mathrm{Unif}(\mathbb{F}_2^m)$; set $y := x^* \oplus r$; output $st := (r,y)$, $q_0 := r$ ($m$ bits), $q_1 := y$ ($m$ bits).

#### $\mathsf{Answer}_0(n, D'_0, r) \to a_0$ (Deterministic)
1. Recompute $m, W, \tilde{d}$, $D(0\dots m)$, the covering codes $\mathcal{C}(0),\dots,\mathcal{C}(\lceil m/5 \rceil)$, $K(m, 0\dots m)$, $T_{\mathrm{cap}}(m, 0\dots m)$, $F, E, d$, and (if $d \ge 1$) $G$ and all $c(v)$ ($v=1,\dots,2^d-1$) in transient memory.
2. If $d = 0$, output $a_0 := \varepsilon$ ($0$ bits).
3. If $d \ge 1$: for $v = 1,\dots,2^d-1$ in canonical order, let $w = |c(v)|$ and $S_v = \{0,\dots,m-1\} \setminus \mathrm{supp}(c(v))$ (sorted):
   - **Heavy ($w \ge \max(1, W)$):** For $\ell = 0,\dots,2^{m-w}-1$, form $z \in B_v$ placing bit $a$ of $\ell$ at coordinate $S_v[a]$; read 1 bit $DB_{\mathrm{pad}}[r \oplus z]$ from $D'_0$ and append to $a_0$.
   - **Light ($1 \le w < W$):** Set $D_v := D(w)$. Enumerate all $K(m, w)$ centers $a = a(c_0,\dots,c_4) \in \mathcal{C}_v$ in canonical mixed-radix order $\mathrm{idx} = 0, \dots, K(m, w) - 1$; set $r_{v,a} := r \oplus a$. For $b = 0,\dots,m$ and $t = 0,\dots,\min(D_v, m-w)$, enumerate all $t$-subsets of $S_v$ canonically to form $z \in B_v$; read 2 bits $DB_b[r_{v,a} \oplus z]$ from $D'_0$ and append to $a_0$.

#### $\mathsf{Answer}_1(n, D'_1, y) \to a_1$ (Deterministic)
1. Recompute $m, W, \tilde{d}$, $D(0\dots m)$, $\mathcal{C}(0),\dots,\mathcal{C}(\lceil m/5 \rceil)$, $K(m, 0\dots m)$, $T_{\mathrm{cap}}(m, 0\dots m)$, $F, E, d$, and (if $d \ge 1$) $G$ and all $c(v)$ in transient memory.
2. If $d = 0$, read $W(0),\dots,W(N-1)$ (2 bits each) from $D'_1$ and output their $2N$-bit concatenation.
3. If $d \ge 1$, apply the first matching case:
   - **Case 1 (Heavy hit):** $\exists$ heavy $v$ with $y * c(v) = 0$. Output 2-bit header `00` ($0$ probes).
   - **Case 2 (Light hit):** $\exists$ light $v$ with $y * c(v) = 0$. Let $v^*$ be the smallest such $v$ in canonical order (so $y \in B_{v^*}$), set $D_{v^*} := D(|c(v^*)|)$, compute $(\mathrm{idx}_{v^*}, a_{v^*}, y^*) := \mathsf{Fold}_5(v^*, y)$, and output 2-bit header `01`, followed for $b=0,\dots,m$ by 2-bit $W(u)$ for all $u \in \mathcal{T}_b(y^*; D_{v^*})$ in canonical order.
   - **Case 3 (General):** $y * c(v) \neq 0$ for all $v \neq 0$ ($\dim L_y = d$). Output 2-bit header `10`, followed by: (i) 2-bit $W(u(\beta))$ for $\beta = 0,\dots,2^{m-d}-1$ via the canonical basis of $L_y^\perp$; (ii) for each light $v$ in canonical order, set $D_v := D(|c(v)|)$ and $x_v := y * \overline{c(v)} \in B_v$, compute $(\mathrm{idx}_v, a_v, x_v^*) := \mathsf{Fold}_5(v, x_v)$, and for $b=0,\dots,m$ append 2-bit $W(u)$ for all $u \in \mathcal{T}_b(x_v^*; D_v)$ in canonical order.

#### $\mathsf{Reconstruct}(n, i, st=(r,y), a_0, a_1) \to \hat{b} \in \{0,1\}$ (Deterministic)
1. Recompute $m, W, \tilde{d}$, $D(0\dots m)$, $\mathcal{C}(0),\dots,\mathcal{C}(\lceil m/5 \rceil)$, $K(m, 0\dots m)$, $T_{\mathrm{cap}}(m, 0\dots m)$, $F, E, d$, and (if $d \ge 1$) $G$ and all $c(v)$. Precompute $\binom{a}{b} \bmod 3$ for $0 \le b \le a \le 2m$ via Pascal's recurrence mod $3$. Set $x^* := r \oplus y$.
2. If $d = 0$, output $(-1)^m \sum_{u=0}^{N-1} (-1)^{\langle u, x^*\rangle} W(u) \bmod 3 \in \{0,1\}$.
3. If $d \ge 1$, compute the deterministic starting bit offset $\mathrm{off}(v)$ of each block $v$ in $a_0$ from the exact integer binomials built in step 1: block $v$ has bit-length $2^{m-|c(v)|}$ if heavy and $K(m,|c(v)|)(m+1)L_{\mathrm{sub}}(|c(v)|)$ if light, where each $(v, \mathrm{idx}, b)$ sub-block has exact bit-length $L_{\mathrm{sub}}(w) := 2\sum_{t=0}^{\min(D(w), m-w)}\binom{m-w}{t}$ (so ball $\mathrm{idx} \in \{0,\dots,K(m,|c(v)|)-1\}$ of light block $v$ starts at exact bit offset $\mathrm{off}(v) + \mathrm{idx}\cdot(m+1)L_{\mathrm{sub}}(|c(v)|)$).

   Define $\mathsf{RecoverLightBit}(v, r_v, x_v^*, \text{ball}_0, \text{tail}_1)$ for light $v$ ($w := |c(v)|$, $D_v := D(w)$), base $r_v \in \mathbb{F}_2^m$, and folded offset $x_v^* \in B_v$ ($s := |x_v^*|$):
   - Set $\Sigma := 0 \in \mathbb{F}_3$. For $b = 0, \dots, m$:
     - Set $k_{\mathrm{lo}} := k_{\mathrm{lo}}(s,b,D_v)$, $k_{\mathrm{hi}} := k_{\mathrm{lo}} + D_v$, $k_0 := \max(0, k_{\mathrm{lo}})$, $k_1 := \min(s, k_{\mathrm{hi}})$.
     - **If $k_0 > k_1$ (empty clamped interval):** Advance the `a_0` read cursor past the $(v, \mathrm{idx}_v, b)$ sub-block by $L_{\mathrm{sub}}(w)$ bits; stream $\text{tail}_1(b)$ in lockstep with canonical $\mathcal{T}_b(x_v^*; D_v)$ (advancing the `a_1` cursor by $2|\mathcal{T}_b(x_v^*; D_v)|$ bits, $0$ bits if empty) to compute $S_{v,b} := \sum_{u \in \mathcal{T}_b(x_v^*; D_v)} (-1)^{\langle u, r_v \oplus x_v^*\rangle} W(u) \pmod 3$.
     - **If $k_0 \le k_1$:** Let $r_{\deg} := k_1 - k_0 \in \{0,\dots,\min(s,D_v)\}$. Compute in $\mathbb{F}_3$ (with $\binom{-1}{0} := 1$ and $\binom{a}{b} := 0$ for $0 \le a < b$):
       $$c_t := (-1)^{k_0}\sum_{j=t}^{r_{\deg}} (-1)^{j-t}\binom{k_0+j-t-1}{j-t},\qquad \alpha_\ell := (-1)^\ell \sum_{t=\ell}^{r_{\deg}} (-1)^t c_t \binom{s-\ell}{t-\ell}$$
       for $0 \le t, \ell \le r_{\deg}$ (note $k_0+j-t-1 \le k_1 - 1 < s \le m < 2m$), and $Q(k) := \sum_{t=0}^{r_{\deg}} c_t \binom{k}{t} \pmod 3$ for $0 \le k \le s$.
       Stream Server 0's $(v, \mathrm{idx}_v, b)$ sub-block ($L_{\mathrm{sub}}(w)$ bits) in lockstep with canonical $\{z \in B_v : |z| \le D_v\}$, accumulating $M_{v,b} := \sum_{z \preceq x_v^*,\, |z| \le r_{\deg}} \alpha_{|z|} DB_b[r_v \oplus z] \pmod 3$. Stream Server 1's $(v, b)$ tail sub-block ($2|\mathcal{T}_b(x_v^*; D_v)|$ bits) in lockstep with canonical $\mathcal{T}_b(x_v^*; D_v)$ (outer index $k = \langle u, x_v^*\rangle_{\mathbb{Z}}$), accumulating $R_{v,b} := \sum_{u \in \mathcal{T}_b(x_v^*; D_v)} (-1)^{\langle u, r_v\rangle}((-1)^k - Q(k)) W(u) \pmod 3$. Set $S_{v,b} := M_{v,b} + R_{v,b} \pmod 3$.
     - Update $\Sigma := \Sigma + S_{v,b} \pmod 3$.
   - Return $(-1)^m \Sigma \bmod 3 \in \{0,1\}$. (Each $(v,b)$ sub-block advances the `a_1` cursor by exactly $2|\mathcal{T}_b(x_v^*; D_v)|$ bits, synchronizing consecutive light blocks in Case 3.)

   Branch on the 2-bit header of $a_1$:
   - **Header `00` (Heavy hit):** Find smallest heavy $v^*$ with $y * c(v^*) = 0$. Extract coordinate index $\ell(y)$ of $y$ on $S_{v^*}$ and output bit $\mathrm{off}(v^*) + \ell(y)$ of $a_0$.
   - **Header `01` (Light hit):** Find smallest light $v^*$ with $y * c(v^*) = 0$. Compute $(\mathrm{idx}_{v^*}, a_{v^*}, y^*) := \mathsf{Fold}_5(v^*, y)$, set $r_{v^*} := r \oplus a_{v^*}$, select ball $\mathrm{idx}_{v^*}$ of block $v^*$ in $a_0$, and output $\mathsf{RecoverLightBit}(v^*, r_{v^*}, y^*, \text{ball}_0(v^*, \mathrm{idx}_{v^*}), \text{tail}_1)$.
   - **Header `10` (General):** Compute canonical basis of $L_y^\perp$ via RREF of $M_y$; stream the first $2^{m-d}$ entries of $a_1$ after the 2-bit header to compute $S_{\mathrm{flat}} := (-1)^{m-d}\sum_{\beta=0}^{2^{m-d}-1} (-1)^{\langle u(\beta), x^*\rangle} W(u(\beta)) \pmod 3$. Initialize $S_{\mathrm{other}} := 0$. For $v = 1,\dots,2^d-1$ with $x_v := y * \overline{c(v)} \in B_v$: if $v$ is heavy, read $b_v$ at bit $\mathrm{off}(v) + \ell(x_v)$ of $a_0$; if $v$ is light, compute $(\mathrm{idx}_v, a_v, x_v^*) := \mathsf{Fold}_5(v, x_v)$, set $r_v := r \oplus a_v$, and compute $b_v := \mathsf{RecoverLightBit}(v, r_v, x_v^*, \text{ball}_0(v, \mathrm{idx}_v), \text{tail}_1(v))$ from ball $\mathrm{idx}_v$ of block $v$ in $a_0$ and the next sequential block of $a_1$; add $b_v$ to $S_{\mathrm{other}} \pmod 3$. Output $(S_{\mathrm{flat}} - S_{\mathrm{other}}) \bmod 3$.

---

## 4. Algebraic Foundations and Exact Light-Bit Recovery over $\mathbb{F}_3$

### Lemma 1 (Walsh–Hadamard Inversion and Poisson Summation over $\mathbb{F}_3$)
For every $n \ge 2$, $DB \in \{0,1\}^n$, $x \in \mathbb{F}_2^m$, and $k$-dimensional linear subspace $L \le \mathbb{F}_2^m$:
1. $\sum_{u \in \mathbb{F}_2^m} (-1)^{\langle u,x\rangle} W(u) \equiv 2^m DB_{\mathrm{pad}}[x] \equiv (-1)^m DB_{\mathrm{pad}}[x] \pmod 3$.
2. $\sum_{u \in L^\perp} (-1)^{\langle u,x\rangle} W(u) \equiv 2^{m-k}\sum_{z \in L} DB_{\mathrm{pad}}[x \oplus z] \equiv (-1)^{m-k}\sum_{z \in L} DB_{\mathrm{pad}}[x \oplus z] \pmod 3$.

*Proof.* Substituting $W(u) = \sum_{z'} (-1)^{\langle u, z'\rangle} DB_{\mathrm{pad}}[z']$ gives $\sum_{z'} DB_{\mathrm{pad}}[z'] \sum_{u \in L^\perp} (-1)^{\langle u, x \oplus z'\rangle} \pmod 3$. Over $\mathbb{Z}$, $\sum_{u \in L^\perp} (-1)^{\langle u, a\rangle}$ equals $|L^\perp| = 2^{m-k}$ if $a \in (L^\perp)^\perp = L$, and $0$ otherwise. Setting $z = x \oplus z'$ and reducing mod $3$ ($2 \equiv -1$) gives (2); $L = \{0\}$ gives (1). $\square$

### Lemma 2 (Clamped Newton–Vandermonde Polynomial over $\mathbb{Z}$ and $\mathbb{F}_3$)
Let $0 \le k_0 \le k_0 + r_{\deg} \le s$. Define $\tilde{c}_t := (-1)^{k_0}\sum_{j=t}^{r_{\deg}} (-2)^j (-1)^{j-t}\binom{k_0+j-t-1}{j-t} \in \mathbb{Z}$ ($0 \le t \le r_{\deg}$, with $\binom{-1}{0}:=1$ and $\binom{a}{b}:=0$ for $0 \le a < b$), and $\tilde{Q}(k) := \sum_{t=0}^{r_{\deg}} \tilde{c}_t \binom{k}{t}$. Then:
1. For every integer $k \in [k_0, k_0 + r_{\deg}]$, $\tilde{Q}(k) = (-1)^k$ holds in $\mathbb{Z}$.
2. Modulo $3$, $\tilde{c}_t \equiv c_t$ and $Q(k) := \sum_{t=0}^{r_{\deg}} c_t \binom{k}{t} \equiv (-1)^k \pmod 3$ for all $k \in [k_0, k_0 + r_{\deg}]$.

*Proof.* In $\mathbb{Z}[[X]]$, for $k \ge k_0 \ge 0$, extracting $[X^j]$ from $(1+X)^{k-k_0} = (1+X)^k (1+X)^{-k_0}$ using $\binom{-k_0}{0}=1$ and $\binom{-k_0}{u} = (-1)^u \binom{k_0+u-1}{u}$ ($u \ge 1$) yields $\binom{k-k_0}{j} = \sum_{t=0}^{j} (-1)^{j-t}\binom{k_0+j-t-1}{j-t}\binom{k}{t}$. Swapping sums in $\tilde{Q}(k)$ for $k \in [k_0, k_0 + r_{\deg}]$ gives
$$\tilde{Q}(k) = (-1)^{k_0}\sum_{j=0}^{r_{\deg}} (-2)^j \binom{k-k_0}{j} = (-1)^{k_0}\sum_{j=0}^{k-k_0}\binom{k-k_0}{j}(-2)^j = (-1)^{k_0}(1-2)^{k-k_0} = (-1)^k,$$
since $\binom{k-k_0}{j} = 0$ for $j > k-k_0$. Reducing mod $3$ using $(-2)^j \equiv 1 \pmod 3$ proves (2). $\square$

### Lemma 3 (Exact Light-Bit Recovery over $\mathbb{F}_3$)
For any light $v$ ($w = |c(v)|$, $D_v = D(w)$), any base $r_v \in \mathbb{F}_2^m$, and any offset $x_v^* \in B_v$ ($s = |x_v^*|$), given $\{DB_b[r_v \oplus z] : b \in [0,m],\, z \in B_v,\, |z| \le D_v\}$ and $\{W(u) : b \in [0,m],\, u \in \mathcal{T}_b(x_v^*; D_v)\}$, $\mathsf{RecoverLightBit}$ outputs $DB_{\mathrm{pad}}[r_v \oplus x_v^*] \in \{0,1\}$ exactly.

*Proof.* Fix $b \in \{0,\dots,m\}$ and set $S_{v,b}^* := \sum_{|u|=b} (-1)^{\langle u, r_v \oplus x_v^*\rangle} W(u) \pmod 3$. Since $\langle u, x_v^*\rangle_{\mathbb{Z}} \in [0,s]$, $\langle u, x_v^*\rangle_{\mathbb{Z}} \in [k_{\mathrm{lo}}, k_{\mathrm{hi}}] \iff \langle u, x_v^*\rangle_{\mathbb{Z}} \in [k_0, k_1]$.
- If $k_0 > k_1$, every $|u|=b$ lies in $\mathcal{T}_b(x_v^*; D_v)$ and $S_{v,b} = S_{v,b}^*$.
- If $k_0 \le k_1$, then $r_{\deg} = k_1 - k_0 \le \min(s, D_v)$. For every $u \in \mathbb{F}_2^m$ and $0 \le t \le r_{\deg} \le s$, substituting $u_j = \frac{1-(-1)^{u_j}}{2}$ in $\mathbb{Z}[1/2]$ gives
  $$\binom{\langle u, x_v^*\rangle_{\mathbb{Z}}}{t} = 2^{-t} \sum_{\substack{T \subseteq \mathrm{supp}(x_v^*) \\ |T|=t}} \sum_{z \preceq \mathbf{1}_T} (-1)^{|z|} (-1)^{\langle u,z\rangle}.$$
  Each $z \preceq x_v^*$ of weight $\ell \le t$ appears in $\binom{s-\ell}{t-\ell}$ subsets $T$. Multiplying by $c_t$, summing over $t$, and reducing mod $3$ ($2^{-t} \equiv (-1)^t$) yields $Q(\langle u, x_v^*\rangle_{\mathbb{Z}}) \equiv \sum_{z \preceq x_v^*,\, |z| \le r_{\deg}} \alpha_{|z|} (-1)^{\langle u, z\rangle} \pmod 3$. Since $x_v^* \in B_v$ and $r_{\deg} \le D_v$, every such $z$ lies in $\{z \in B_v : |z| \le D_v\}$, so $\sum_{|u|=b} (-1)^{\langle u,r_v\rangle} Q(\langle u, x_v^*\rangle_{\mathbb{Z}}) W(u) \equiv M_{v,b} \pmod 3$. By Lemma 2(2), $(-1)^k - Q(k) \equiv 0 \pmod 3$ for all $u \notin \mathcal{T}_b(x_v^*; D_v)$, hence $S_{v,b}^* - M_{v,b} \equiv R_{v,b} \pmod 3$ and $S_{v,b} \equiv S_{v,b}^* \pmod 3$.

Summing over $b=0,\dots,m$ yields $\Sigma \equiv (-1)^m DB_{\mathrm{pad}}[r_v \oplus x_v^*] \pmod 3$ by Lemma 1(1), so $(-1)^m \Sigma \bmod 3 = DB_{\mathrm{pad}}[r_v \oplus x_v^*] \in \{0,1\}$. $\square$

---

## 5. Proof of Perfect Correctness

### Theorem 2 (Perfect Correctness)
For every $n \ge 2$, $DB \in \{0,1\}^n$, $i \in [n]$, and $r \in \mathbb{F}_2^m$, $\mathsf{Reconstruct}(n,i,st,a_0,a_1) = DB[i]$.

*Proof.* Set $x^* = \mathrm{bin}_m(i-1)$ and $y = x^* \oplus r$, so $DB_{\mathrm{pad}}[x^*] = DB[i]$ and $r \oplus y = x^*$. All parties deterministically compute identical $m, W, D(0\dots m), d$, covering codes $\mathcal{C}(\ell)$, and (when $d \ge 1$) $G$ and $c(v)$.
- **Fallback ($d=0$):** Immediate from Lemma 1(1).
- **Case 1 (Header `00`, heavy hit):** Both Server 1 and Client pick the same smallest heavy $v^*$ with $y * c(v^*)=0$, so $y \in B_{v^*}$ and bit $\mathrm{off}(v^*)+\ell(y)$ of $a_0$ is $DB_{\mathrm{pad}}[r \oplus y] = DB[i]$.
- **Case 2 (Header `01`, light hit):** Both pick the same smallest light $v^*$ with $y * c(v^*)=0$ (so $y \in B_{v^*}$, degree $D_{v^*} = D(|c(v^*)|)$) and compute identical $(\mathrm{idx}_{v^*}, a_{v^*}, y^*) = \mathsf{Fold}_5(v^*, y)$. Server 0 sent ball $\mathrm{idx}_{v^*}$ of radius $D_{v^*}$ centered at $r_{v^*} = r \oplus a_{v^*}$, and Server 1 sent $\mathcal{T}_b(y^*; D_{v^*})$. By Lemma 3, $\mathsf{RecoverLightBit}$ outputs $DB_{\mathrm{pad}}[r_{v^*} \oplus y^*] = DB_{\mathrm{pad}}[r \oplus y] = DB[i]$.
- **Case 3 (Header `10`, general):** Here $y * c(v) \neq 0$ for all $v \neq 0$, so $v \mapsto y * c(v)$ is a bijection $\mathbb{F}_2^d \to L_y$, $\dim L_y = d$, $\mathrm{rank}(M_y) = d$, and Server 1 and Client form the same canonical basis of $L_y^\perp$. By Lemma 1(2),
  $$S_{\mathrm{flat}} \equiv DB_{\mathrm{pad}}[x^*] + \sum_{v \neq 0} DB_{\mathrm{pad}}[x^* \oplus (y * c(v))] = DB_{\mathrm{pad}}[x^*] + \sum_{v \neq 0} DB_{\mathrm{pad}}[r \oplus x_v] \pmod 3,$$
  where $x_v = y * \overline{c(v)} \in B_v$. Each heavy $v$ gives $b_v = DB_{\mathrm{pad}}[r \oplus x_v]$ directly from $a_0$; each light $v$ (with public degree $D_v = D(|c(v)|)$) computes identical $(\mathrm{idx}_v, a_v, x_v^*) = \mathsf{Fold}_5(v, x_v)$ on Server 1 and Client, and Lemma 3 on base $r_v = r \oplus a_v$ and offset $x_v^*$ gives $b_v = DB_{\mathrm{pad}}[r_v \oplus x_v^*] = DB_{\mathrm{pad}}[r \oplus x_v]$. Thus $(S_{\mathrm{flat}} - S_{\mathrm{other}}) \bmod 3 = DB[i] \in \{0,1\}$. $\square$

---

## 6. Proof of Perfect One-Server View Privacy

### Theorem 3 (Perfect One-Server View Indistinguishability)
For every $n \ge 2$, $DB \in \{0,1\}^n$, $i, i' \in [n]$, and $j \in \{0,1\}$, $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$.

*Proof.* Fix $n \ge 2$ and $DB \in \{0,1\}^n$. Because $\mathsf{Preprocess}(n, DB)$ is deterministic and independent of $i$, $(D'_0, D'_1)$ is a fixed constant. Because $\mathsf{Answer}_0$ and $\mathsf{Answer}_1$ are deterministic (zero server coins), each server's entire view $\mathsf{View}_j(DB, i)$—including $D'_j$, $q_j$, all memory addresses and bits probed, all transient computations, covering-code folding choices $(\mathrm{idx}_v, a_v)$, case branches (including variable reply length and 2-bit header on Server 1), and outgoing reply $a_j$—is a deterministic function $\mathcal{F}_{j,n,DB}(q_j)$ of $q_j$. Both $q_0 = r$ and $q_1 = \mathrm{bin}_m(i-1) \oplus r$ are distributed as exact $\mathrm{Unif}(\mathbb{F}_2^m)$ for every $i \in [n]$. Applying $\mathcal{F}_{j,n,DB}$ yields $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$. $\square$

---

## 7. Rational-Slope Monotone Hypergeometric Tail Bound

### Lemma 4 (Monotone Rational-Slope Hypergeometric Tail Bound)
Let $m \ge 1$, $0 \le w \le m$, $D_v := D(w) \in \{0,\dots,m-1\}$, $0 \le s \le \lfloor 12(m-w)/25 \rfloor = s_{\max}(m,w)$, and $0 \le b \le m$. With $t = 63/100$, $M_1 = t^{-4} + t^4$, $M_2 = t^{-1} + t$, $k_{\mathrm{lo}} = \lfloor (2b + 5s - m - 5D_v)/10 \rfloor$, and $k_{\mathrm{hi}} = k_{\mathrm{lo}} + D_v$, for every $x \in \mathbb{F}_2^m$ of weight $|x| = s$:
$$|\mathcal{T}_b(x; D_v)| = \sum_{k < k_{\mathrm{lo}}} \binom{s}{k}\binom{m-s}{b-k} + \sum_{k > k_{\mathrm{hi}}} \binom{s}{k}\binom{m-s}{b-k} \le 2 \cdot t^{5D_v} M_1^{s} M_2^{m - s} \le T_{\mathrm{cap}}(m, w).$$

*Proof.* Set $\theta := t^{10} \in (0, 1)$, noting $t^{-4}(1+t^8) = M_1$ and $t^{-1}(1+t^2) = M_2$.
1. **Left tail ($k \le k_{\mathrm{lo}} - 1$):** Set $x_L := t^{-2}$ (so $\theta x_L = t^8$). Since $\theta^{k-(k_{\mathrm{lo}}-1)} \ge 1$ for $k \le k_{\mathrm{lo}}-1$ and $-10(k_{\mathrm{lo}}-1) > -(2b+5s-m-5D_v)$:
   $$\sum_{k \le k_{\mathrm{lo}}-1}\binom{s}{k}\binom{m-s}{b-k} \le \theta^{-(k_{\mathrm{lo}}-1)} x_L^{-b}(1+t^8)^s(1+t^{-2})^{m-s} < t^{5D_v-5s+m}\cdot t^{4s}M_1^s \cdot t^{-(m-s)}M_2^{m-s} = t^{5D_v}M_1^s M_2^{m-s}.$$
2. **Right tail ($k \ge k_{\mathrm{hi}} + 1$):** Set $x_R := t^2$ (so $\theta^{-1} x_R = t^{-8}$). Since $\theta^{-k+(k_{\mathrm{hi}}+1)} \ge 1$ for $k \ge k_{\mathrm{hi}}+1$ and $10(k_{\mathrm{hi}}+1) = 10(k_{\mathrm{lo}}+D_v+1) > 2b+5s-m+5D_v$:
   $$\sum_{k \ge k_{\mathrm{hi}}+1}\binom{s}{k}\binom{m-s}{b-k} \le \theta^{k_{\mathrm{hi}}+1} x_R^{-b}(1+t^{-8})^s(1+t^2)^{m-s} < t^{5D_v+5s-m}\cdot t^{-4s}M_1^s \cdot t^{m-s}M_2^{m-s} = t^{5D_v}M_1^s M_2^{m-s}.$$

Adding both tails gives $|\mathcal{T}_b(x; D_v)| \le 2 t^{5D_v} M_1^s M_2^{m-s}$. Since $M_1 - M_2 = (t^{-4}-t^{-1})(1-t^5) > 0$, $M_1^s M_2^{m-s}$ is strictly increasing in $s$, and $s \le s_{\max}(m,w)$ yields $|\mathcal{T}_b(x; D_v)| \le 2 t^{5D(w)} M_1^{s_{\max}(m,w)} M_2^{m - s_{\max}(m,w)} \le T_{\mathrm{cap}}(m, w)$. $\square$

---

## 8. Expected Potential Analysis and Exact Rational Certificate

Define the four rational upper bounds
$$\hat{C} := \frac{5004003}{5000000}\text{ (on }C_{\mathrm{cov}}\text{)},\quad \hat{R} := \frac{3717107}{1000000}\text{ (on }M_1^{12/25}M_2^{13/25}\text{)},\quad \hat{V} := \frac{1006827}{1000000}\text{ (on }v_2^{-1/25}\text{)},\quad \hat{T} := \frac{455867}{500000}\text{ (on }t^{1/5}\text{)},$$
and the three algebraic bases:
$$B_1 := u_1^{-\tau}\!\left(1 + \frac{u_1}{2}\right), \qquad B_2 := v_2^{-\rho_0}\!\left(\frac{\hat{V} + (1 + v_2)\hat{C}}{2}\right), \qquad B_3 := t^{5\rho_0} \cdot \frac{\hat{R} + M_2\hat{T}}{2}.$$

### Lemma 5 (Exact Rational Certificate: Auxiliary Bounds and $B_1, B_2, B_3 < 2^{\gamma_0}$)
With $\gamma_0 = 581101/1000000$, we have strictly:
1. $C_{\mathrm{cov}} < \hat{C}$,
2. $M_1^{12/25} M_2^{13/25} < \hat{R}$,
3. $v_2^{-1/25} < \hat{V}$,
4. $t^{1/5} < \hat{T}$, and
5. $B_1 < 2^{\gamma_0}$, $B_2 < 2^{\gamma_0}$, $B_3 < 2^{\gamma_0}$.

*Proof.* First, (4) holds by exact integer multiplication of fifth powers:
$$63 \cdot 500000^5 = 1968750000000000000000000000000 < 1968750923362125633970808410700 = 100 \cdot 455867^5,$$
so $t = 63/100 < (455867/500000)^5 = \hat{T}^5$, giving $t^{1/5} < \hat{T}$.

For (1)–(3) and (5), use the exact alternating-free `artanh` series: for $z \in (0,1)$ and integer $K \ge 1$, $\ln\!\left(\frac{1+z}{1-z}\right) = 2\sum_{k=0}^\infty \frac{z^{2k+1}}{2k+1}$ satisfies $L(z,K) < \ln\!\left(\frac{1+z}{1-z}\right) < U(z,K)$ where $L(z,K) := 2\sum_{k=0}^{K-1}\frac{z^{2k+1}}{2k+1}$ and $U(z,K) := L(z,K) + \frac{2z^{2K+1}}{(2K+1)(1-z^2)}$. Evaluating $L(z,K)$ and $U(z,K)$ in exact rational arithmetic for $z = (p-q)/(p+q)$ and rounding outward to multiples of $10^{-9}$ yields 15 strict integer brackets $\ell/10^9 < \ln(p/q) < h/10^9$:

| $\ln(p/q)$ | $z = \frac{p-q}{p+q}$ | $K$ | Lower $\ell$ ($\ell/10^9 < L$) | Upper $h$ ($U < h/10^9$) |
|---|---:|---:|---:|---:|
| $\ln(4/3)$ | $1/7$ | 5 | `287682072` | `287682073` |
| $\ln(9/8)$ | $1/17$ | 4 | `117783035` | `117783036` |
| $\ln(26/25)$ | $1/51$ | 3 | `39220713` | `39220714` |
| $\ln(25/24)$ | $1/49$ | 3 | `40821994` | `40821995` |
| $\ln(5004003/5000000)$ | $4003/10004003$ | 2 | `800279` | `800280` |
| $\ln(12602368800000000/10248155780267521)$ | $2354213019732479/22850524580267521$ | 5 | `206787030` | `206787031` |
| $\ln(13969/12600)$ | $1369/26569$ | 4 | `103143774` | `103143775` |
| $\ln(4000000/3717107)$ | $282893/7717107$ | 3 | `73348683` | `73348684` |
| $\ln(1006827/1000000)$ | $6827/2006827$ | 3 | `6803801` | `6803802` |
| $\ln(2500/2109)$ | $391/4609$ | 5 | `170076830` | `170076831` |
| $\ln(317/200)$ | $117/517$ | 8 | `460584407` | `460584408` |
| $\ln(117/100)$ | $17/217$ | 4 | `157003748` | `157003749` |
| $\ln(35648787327/25000000000)$ | $10648787327/60648787327$ | 7 | `354839305` | `354839306` |
| $\ln(63/50)$ | $13/113$ | 5 | `231111720` | `231111721` |
| $\ln(25200000000/18076893173)$ | $7123106827/43276893173$ | 6 | `332209492` | `332209493` |

From $2 = (4/3)^2(9/8)$, $693147179 < 10^9 \ln 2 < 693147182$.
- **Proof of (1):** $25 \ln C_{\mathrm{cov}} = 13\ln(26/25) - 12\ln(25/24)$, so $25\cdot 10^9 \ln C_{\mathrm{cov}} < 13\cdot 39220714 - 12\cdot 40821994 = 20005354 < 20006975 = 25\cdot 800279 < 25\cdot 10^9 \ln \hat{C}$ (margin $1621 > 0$).
- **Proof of (2):** Using $M_1 = 8 / (12602368800000000/10248155780267521)$, $M_2 = 2\cdot(13969/12600)$, and $\hat{R} = 4 / (4000000/3717107)$, we have $12\ln M_1 + 13\ln M_2 - 25\ln \hat{R} = 13\ln(13969/12600) + 25\ln(4000000/3717107) - 12\ln(12602368800000000/10248155780267521) - \ln 2$. Multiplying by $10^9$ gives $< 13\cdot 103143775 + 25\cdot 73348684 - 12\cdot 206787030 - 693147179 = 693141815 - 693147179 = -5364 < 0$.
- **Proof of (3):** $10^9\ln(1/v_2) = 10^9\ln(2500/2109) < 170076831 < 170095025 = 25\cdot 6803801 < 25\cdot 10^9\ln \hat{V}$ (margin $18194 > 0$).
- **Proof of (5):** Note $1 + u_1/2 = 317/200$, $\frac{\hat{V} + (1+v_2)\hat{C}}{2} = \frac{1006827/1000000 + (4609/2500)(5004003/5000000)}{2} = \frac{35648787327}{25000000000}$, $t = \frac{63}{100} = \frac{63}{50}\cdot 2^{-1}$, and $\frac{\hat{R} + M_2\hat{T}}{2} = \frac{3717107/1000000 + (13969/6300)(455867/500000)}{2} = \frac{18076893173}{6300000000} = 4 \cdot \left(\frac{25200000000}{18076893173}\right)^{-1}$. Since $5\rho_0 = \frac{1409625}{10^6}$ and $2 - 5\rho_0 = \frac{590375}{10^6} > 0$, multiplying by $10^{15}$ gives:
  - $10^{15}\gamma_0 \ln 2 > 581101 \cdot 693147179 = \mathbf{402788518864079}$.
  - $10^{15}\ln B_1 < 10^6\cdot 460584408 - 369000\cdot 157003748 = \mathbf{402650024988000}$ (margin $138493876079 > 0$).
  - $10^{15}\ln B_2 < 10^6\cdot 354839306 + 281925\cdot 170076831 = \mathbf{402788216579675}$ (margin $302284404 > 0$).
  - $10^{15}\ln B_3 < 590375\cdot 693147182 + 1409625\cdot 231111721 - 10^6\cdot 332209492 = \mathbf{402788135287875}$ (margin $383576204 > 0$).

Hence $B_1, B_2, B_3 < 2^{\gamma_0}$. $\square$

### Lemma 6 (Chernoff Upper Bound on $2^{-m} E[m][0]$)
For every integer $m \ge 1$, $2^{-m} E[m][0] \le 2 + u_1 B_1^m + 3125(m+1)^{10} B_2^m + 21 B_3^m$.

*Proof.* Decompose $2^{-m} E[m][0] = 2^{-m}\sum_{w=0}^{m}\binom{m}{w} F(w)$ into four parts:
- **Zero penalty:** $2^{-m} \cdot 2^m = 1$.
- **Heavy ($w \ge \max(1, W)$):** Since $u_1 = 117/100 > 1$ and $W > \tau m - 1$:
  $$\sum_{w=\max(1,W)}^{m}\binom{m}{w} 2^{-w} \le \sum_{w=W}^{m}\binom{m}{w} 2^{-w} \le u_1^{-W}\left(1 + \frac{u_1}{2}\right)^m < u_1 B_1^m.$$
- **Light Server-0 covering balls:** By Proposition 1 and Lemma 5(1), $K(m, w) \le 3125(m+1)^{10} \hat{C}^{m-w}$ for all $w \in \{0,\dots,m\}$. Extending $w \in \{0,\dots,\max(0, W-1)\}$ to all $0 \le w \le m$, using $v_2 \in (0,1)$ ($v_2^{t-D(w)} \ge 1$ for $t \le D(w)$), $D(w) \le \rho_0 m + w/25 \implies v_2^{-D(w)} \le v_2^{-\rho_0 m} (v_2^{-1/25})^w \le v_2^{-\rho_0 m} \hat{V}^w$ by Lemma 5(3), and applying the binomial theorem twice:
  $$2^{-m}\sum_{w=0}^{m}\binom{m}{w}\hat{C}^{m-w}\sum_{t=0}^{\min(D(w),m-w)}\binom{m-w}{t} \le v_2^{-\rho_0 m}\, 2^{-m}\sum_{w=0}^{m}\binom{m}{w}\hat{V}^w \bigl((1+v_2)\hat{C}\bigr)^{m-w} = B_2^m.$$
  Multiplying by $3125(m+1)^{10}$ bounds this part by $3125(m+1)^{10} B_2^m$.
- **Light Server-1 tails:** For every $w \in \{0,\dots,m\}$, $T_{\mathrm{cap}}(m, w) < 1 + 2 t^{5D(w)} M_1^{s_{\max}(m,w)} M_2^{m - s_{\max}(m,w)}$. Since $M_1 > M_2$ and $s_{\max}(m, w) = \lfloor \lambda(m-w) \rfloor \le \lambda(m-w)$, we have $M_1^{s_{\max}(m,w)} M_2^{m - s_{\max}(m,w)} \le (M_1^\lambda M_2^{1-\lambda})^{m-w} M_2^w \le \hat{R}^{m-w} M_2^w$ by Lemma 5(2). Since $D(w) > \rho_0 m + w/25 - 1$ and $t = 63/100 \in (0,1)$, we have $2 t^{5D(w)} < 2 t^{-5} t^{5\rho_0 m} (t^{1/5})^w < 21 t^{5\rho_0 m} \hat{T}^w$ by Lemma 5(4) and the exact check $2 t^{-5} = 2\cdot(100/63)^5 = \frac{20000000000}{992436543} < 21$ (as $20000000000 < 20841167403 = 21\cdot 992436543$). Extending over $w \in \{0,\dots,m\}$:
  $$2^{-m}\sum_{w=0}^{\max(0,W-1)}\binom{m}{w} T_{\mathrm{cap}}(m,w) \le 1 + 21 t^{5\rho_0 m} 2^{-m}\sum_{w=0}^{m}\binom{m}{w} \hat{R}^{m-w} (M_2 \hat{T})^w = 1 + 21\left(t^{5\rho_0}\frac{\hat{R}+M_2\hat{T}}{2}\right)^m = 1 + 21 B_3^m.$$

Summing all four parts yields $2^{-m}E[m][0] \le 2 + u_1 B_1^m + 3125(m+1)^{10} B_2^m + 21 B_3^m$. $\square$

### Corollary 1 (Guard Activation and Exponential Potential Bound for All $m \ge 600$)
For every $m \ge 600$ ($n > 2^{599}$): (1) $d = \tilde{d} = \lfloor \delta_0 m \rfloor \ge 120$; (2) $2^{m-d} < 2 \cdot 2^{\alpha_0 m}$; (3) $\Phi(G) < 3150(m+1)^{10} 2^{\alpha_0 m}$.

*Proof.* By Lemmas 5 and 6 (using $u_1 = 117/100 < 2$ and $2^{\gamma_0 m} > 1$), $2^{-m}E[m][0] < (2 + 2 + 21 + 3125(m+1)^{10})2^{\gamma_0 m} \le 3150(m+1)^{10} 2^{\gamma_0 m}$, so $2^{-m}(2^{\tilde{d}}-1)E[m][0] < 3150(m+1)^{10} 2^{(\delta_0+\gamma_0)m} = 3150(m+1)^{10} 2^{\alpha_0 m}$. Note $1 - \alpha_0 = \delta_0 = 418899/2000000 > 1/5$. We prove $3150(m+1)^{10} < 2^{m/5}$ for all $m \ge 600$ by induction:
- **Base $m = 600$:** Since $3150 < 4096 = 2^{12}$ and $601 < 1024 = 2^{10}$, $3150 \cdot 601^{10} < 2^{12} \cdot 2^{100} = 2^{112} < 2^{120} = 2^{600/5}$.
- **Step $m \to m+1$ ($m \ge 600$):** By Bernoulli's inequality, $(1 - \frac{1}{m+2})^{50} \ge 1 - \frac{50}{m+2} \ge 1 - \frac{50}{602} > \frac{1}{2}$, so $\left(\frac{m+2}{m+1}\right)^{50} = (1 - \frac{1}{m+2})^{-50} < 2$, hence $\left(\frac{m+2}{m+1}\right)^{10} < 2^{1/5}$.

Therefore, for every $m \ge 600$, $\tilde{d} \ge \lfloor 600/5 \rfloor = 120 \ge 1$ and $2^{-m}(2^{\tilde{d}}-1)E[m][0] < 3150(m+1)^{10} 2^{-\delta_0 m} \cdot 2^m < 2^m$, so the guard activates ($d = \tilde{d}$). Proposition 2 gives $\Phi(G) < 3150(m+1)^{10} 2^{\alpha_0 m}$, and $d > \delta_0 m - 1$ gives $2^{m-d} < 2\cdot 2^{\alpha_0 m}$. $\square$

---

## 9. Complete Bit-RAM Accounting for All Six Resources

### Lemma 7 (Polylog Absorption)
For any integer $k \ge 1$ and $n \ge 2$ ($m = \lceil \log_2 n \rceil$), $m^k 2^{\alpha_0 m} \le \frac{k!\,2^\alpha}{(\varepsilon\ln 2)^k} n^\alpha = O(n^{790551/1000000})$.

*Proof.* Since $x = \varepsilon m \ln 2 > 0$, $2^{\varepsilon m} = e^x > x^k/k!$, so $m^k 2^{\alpha_0 m} < \frac{k!}{(\varepsilon\ln 2)^k} 2^{\alpha m} < \frac{k!\,2^\alpha}{(\varepsilon\ln 2)^k} n^\alpha$ (as $2^m < 2n$). $\square$

We verify all six bounds jointly for all $m \ge 600$ ($n > 2^{599}$) on every execution branch $r \in \mathbb{F}_2^m$, worst case over $DB, i$:

1. **Persistent Server Storage $S(n)$:** $|D'_0| = (2m+3)2^m$ bits, $|D'_1| = 2\cdot 2^m$ bits, zero persistent covering codes/metadata/keys/$G$. Thus $S(n) = (2m+3)2^m = O(n\log_2 n)$ (index $1$, within $(1,2)$ cap); total storage $|D'_0|+|D'_1| = (2m+5)2^m = O(n\log_2 n)$.
2. **Preprocessing Bit Work $P(n)$:** Zero-padding takes $O(mN)$ bit ops. Each $m$-stage $\mathbb{F}_3$ FWHT performs $m\cdot(N/2)$ butterflies with $(m+1)$-bit per-bit addressing ($O(m^2 N)$ bit ops). Computing $W$ (1 FWHT) plus $m+1$ masking passes (even with sequential $O(m\log m)$ popcount per $u$, $O(m\log m \cdot N)$ per pass, totaling $O(m^2\log m\cdot N) = o(m^3 N)$) and $m+1$ FWHTs for $DB_0,\dots,DB_m$ (or $m+3$ FWHTs if Server 0 recomputes $W$ independently) gives $P(n) = O(m^3 2^m) = O(n(\log_2 n)^3)$ (index $1$, within $O(n^3\mathrm{polylog}\,n)$ cap).
3. **Data-Memory Bit Probes $T(n)$:** Every bit read from $D'_0$ or $D'_1$ is counted individually (no caching).
   - Server 0: $\sum_{v\text{ heavy}} 2^{m-|c(v)|} + 2(m+1)\sum_{v\text{ light}} K(m,|c(v)|)\sum_{t=0}^{\min(D(|c(v)|),m-|c(v)|)}\binom{m-|c(v)|}{t} \le 2(m+1)\Phi(G)$.
   - Server 1: $0$ (Case 1); $\le 2(m+1)T_{\mathrm{cap}}(m,|c(v^*)|) \le 2(m+1)\Phi(G)$ (Case 2, Lemma 4, as $|y^*| \le s_{\max}(m,|c(v^*)|)$); $\le 2\cdot 2^{m-d} + 2(m+1)\sum_{v\text{ light}} T_{\mathrm{cap}}(m,|c(v)|) \le 2\cdot 2^{m-d} + 2(m+1)\Phi(G)$ (Case 3, Lemma 4).
   - Total: $T(n) = T_0 + T_1 \le 2\cdot 2^{m-d} + 4(m+1)\Phi(G) = O(m^{11} 2^{\alpha_0 m}) = O(n^{790551/1000000})$ by Corollary 1 and Lemma 7 ($k=11$). `constant_probe_bound: null`.
4. **Communication $C(n)$:** $|q_0|+|q_1| = 2m$, $|a_0| = T_0$, $|a_1| = 2 + T_1$. Thus $C(n) = 2m + 2 + T_0 + T_1 = O(m^{11} 2^{\alpha_0 m}) = O(n^{790551/1000000})$.
5. **Total Online Server Bit Work $U(n)$ (Primary Scored Claim 4):** (Charging full address width on every transient and persistent bit access.)
   - *Shared parameter, covering-code, and linear-code recomputation per server:*
     - Computing $m, W, \tilde{d}$ and $D(0\dots m)$ takes $O(m^2 \log m)$ bit ops.
     - Building all deterministic greedy covering codes $\mathcal{C}(0),\dots,\mathcal{C}(\lceil m/5 \rceil)$: for each $\ell \le \lceil m/5 \rceil$, $|\mathcal{C}(\ell)| \le 2^\ell$, each greedy round tests $2^\ell$ candidates against $2^\ell$ vectors ($O(m \log m)$ bit ops for XOR/popcount and $\ell$-bit addressing of $U$), costing $O(2^{3\ell} m \log m)$ bit ops; summed over $\ell \le \lceil m/5 \rceil$, this is $O(m^2 \log m \cdot 2^{3m/5}) = O(m^2 \log m \cdot 2^{0.60 m}) = o(2^{\alpha_0 m})$. Computing $K(m, 0\dots m)$ ($O(m)$ bits each since $K(m,w) \le 2^m$) takes $O(m^3 \log m)$ bit ops.
     - Computing $T_{\mathrm{cap}}(m, w)$ for all $w \in \{0,\dots,m\}$: since $D(w) < m$, $s_{\max} \le m/2$, $63^5 < 2^{30}$, $100^5 < 2^{34}$, $10248155780267521 < 2^{54}$, $1575296100000000 < 2^{51}$, $13969 < 2^{14}$, $6300 < 2^{13}$, both numerator ($< 2^{71m+1}$) and denominator ($< 2^{73m}$) have $O(m)$ bits; repeated constant multiplication and one $O(m)$-bit division take $O(m^2 \log m)$ bit ops per $w$, hence $O(m^3 \log m)$ total. Since $M_1 < 8 = 2^3$, $M_2 < 4 = 2^2$, and $t^{5D(w)} \le 1$, we have $T_{\mathrm{cap}}(m, w) < 2^{4m+2}$, $F(w) < 2^{4m+3}$, and $E[r][a] < 2^{5m+3}$ ($O(m)$ bits/entry).
     - Building exact integer binomials $\binom{a}{b}$, $F$, $E$ ($O(m^3 \log m)$ bit ops), guard check ($O(m \log m)$), row-by-row greedy DP ($m \cdot 2^d \cdot (2^d-1)$ steps of $O(m \log m)$ bit ops = $O(2^{2d} m^2 \log m)$ bit ops, with $2d \le 2\delta_0 m = 0.418899m < \alpha_0 m$), and materializing all $c(v)$ ($O(2^d m^2)$ bit ops). Total shared setup: $O(m^2 \log m \cdot 2^{0.60 m} + m^3 \log m + 2^{2d} m^2 \log m) = o(2^{\alpha_0 m})$.
   - *Server 0 (`Answer_0`):* Heavy $v$: $O(m^2 2^{m-|c(v)|})$ bit ops. Light $v$ ($w = |c(v)|$, $D_v = D(w)$): enumerating all $K(m,w)$ centers $a \in \mathcal{C}_v$ ($O(m^2)$ bit ops per center to assemble $a$ and $r_{v,a} = r \oplus a$) and streaming $m+1$ radius-$D_v$ sub-blocks costs $O(K(m,w)(m^3 + (m+1)m^2 \sum_{t=0}^{\min(D_v,m-w)}\binom{m-w}{t})) = O(m^3 F(w))$ bit ops. Summed over $v$: $U_0 = o(2^{\alpha_0 m}) + O(m^3 \Phi(G)) = O(m^{13} 2^{\alpha_0 m})$.
   - *Server 1 (`Answer_1`):* Testing $y*c(v)=0$ takes $O(2^d m^2)$ bit ops. Each call to $\mathsf{Fold}_5(v, x)$ scans at most $\sum_{j=0}^4 |\mathcal{C}(L_j)| \le 5\cdot 2^{\lceil m/5 \rceil}$ block centers, reading an $L_j$-bit vector from transient memory (address width $O(m)$) and computing its Hamming distance in $O(m^2)$ bit ops per center, costing $O(m^2 \cdot 2^{m/5})$ bit ops (at most $2^d$ calls across Cases 2–3, totaling $O(m^2 \cdot 2^{(0.2095+0.20)m}) = o(2^{\alpha_0 m})$). Case 1 takes $O(1)$. Case 2 enumerates $\mathcal{T}_b(y^*; D_{v^*})$ in $O(m^4 + (m+1)m^2 T_{\mathrm{cap}}(m,|c(v^*)|)) = O(m^4 \Phi(G))$ bit ops. Case 3 computes RREF of $M_y$ ($O(m^3 \log m)$), streams $L_y^\perp$ ($O(m^3 2^{m-d})$), folds each light $v$ ($o(2^{\alpha_0 m})$ total), and enumerates $\mathcal{T}_b(x_v^*; D_v)$ in $O(\sum_{v\text{ light}}(m^4 + (m+1)m^2 T_{\mathrm{cap}}(m,|c(v)|))) = O(m^4 \Phi(G))$ bit ops. Thus $U_1 = o(2^{\alpha_0 m}) + O(m^3 2^{m-d} + m^4 \Phi(G)) = O(m^{14} 2^{\alpha_0 m})$.
   - *Combined:* By Corollary 1 and Lemma 7 ($k=14$), $U(n) = U_0 + U_1 = O(m^{14} 2^{\alpha_0 m}) = O(n^{790551/1000000})$.
6. **Total Client Bit Work $L(n)$:**
   - `Query`: $O(m)$ bit ops.
   - `Reconstruct`: Shared setup $o(2^{\alpha_0 m})$; $\mathbb{F}_3$ Pascal triangle $\binom{a}{b}\bmod 3$ ($O(m^2 \log m)$); block offsets $\mathrm{off}(v)$ and $L_{\mathrm{sub}}(|c(v)|)$ ($O(2^d m^2 \log m)$); Case 1 ($O(2^d m^2)$). In Cases 2–3, RREF and streaming $L_y^\perp$ ($O(m^3 \log m + m^3 2^{m-d})$), direct heavy reads ($O(2^d m^2)$), $\mathsf{Fold}_5$ calls ($o(2^{\alpha_0 m})$ total), and each $\mathsf{RecoverLightBit}$ call computes $c_t, \alpha_\ell, Q(k) \bmod 3$ ($O(m^3 \log m)$ total over $b$), streams one ball from $a_0$ in lockstep with $\{z \in B_v : |z| \le D_v\}$ ($O(m^3 F(|c(v)|))$), and streams one tail block from $a_1$ ($O(m^4 F(|c(v)|))$). Summing over light $v$ gives $L(n) = O(m^{14} 2^{\alpha_0 m}) = O(n^{790551/1000000})$ by Corollary 1 and Lemma 7 ($k=14$).

---

## 10. Summary of Jointly Declared Resource Envelopes

| Claim | Resource | Proved Bound | `bounds.json` Pair | Growth Index | Cap |
|---:|---|---|---|---|---|
| 0 | $T(n)$ (probes) | $O(n^{790551/1000000})$ | $(790551/1000000, 0)$ | `790551/1000000` | `constant_probe_bound: null` |
| 1 | $S(n)$ (storage) | $O(n\log_2 n)$ (total $O(n\log_2 n)$) | $(1, 1)$ | `1/1` | $\le (1, 2)$ |
| 2 | $C(n)$ (comm.) | $O(n^{790551/1000000})$ | $(790551/1000000, 0)$ | `790551/1000000` | $a \le 9/10$ |
| 3 | $P(n)$ (preproc.) | $O(n(\log_2 n)^3)$ | $(1, 3)$ | `1/1` | $a \le 3$ |
| 4 | $U(n)$ (online server, **scored**) | $O(n^{790551/1000000})$ | $(790551/1000000, 0)$ | `790551/1000000` | $a \le 9/10$ |
| 5 | $L(n)$ (client) | $O(n^{790551/1000000})$ | $(790551/1000000, 0)$ | `790551/1000000` | $a \le 9/10$ |
