# Two-Server Information-Theoretic PIR via Saddle-Matched 323/673-Radius 16/81-Slope 5-Block Covering-Code Hybrid Punctured Affine Flats over $\mathbb{F}_3$

## Executive Overview and Claimed Theorem

We construct a uniform, single-round, stateless-client, two-server information-theoretic Private Information Retrieval (PIR) protocol with preprocessing achieving **perfect correctness** ($\Pr = 1$ for every $n \ge 2$, every database $DB \in \{0,1\}^n$, every index $i \in [n]$, and every client randomness branch $r \in \mathbb{F}_2^m$), **perfect one-server view indistinguishability** ($\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$ for each server $j \in \{0, 1\}$), zero computational assumptions, zero private client hints, and zero nonuniform advice, with the following six **joint worst-case deterministic resource bounds** under the challenge bit-RAM model (`pir-server-work-v1`):

- **Total online data-memory bit probes (Claim 0):** $T(n) = O(n^{7905496829/10000000000})$ (`constant_probe_bound: null`).
- **Maximum persistent server storage (Claim 1):** $S(n) = \max(|D'_0|, |D'_1|) = (2m + 3)2^m = O(n \log_2 n)$ bits (total persistent storage across both servers $|D'_0| + |D'_1| = (2m + 5)2^m = O(n \log_2 n)$ bits), within the $O(n \log^2 n)$ admission cap.
- **Total communication (Claim 2):** $C(n) = O(n^{7905496829/10000000000})$ bits (including both $m$-bit queries, both replies, and a 2-bit Server 1 mode header), within the $O(n^{0.9}\mathrm{polylog}\,n)$ cap.
- **Total preprocessing bit operations (Claim 3):** $P(n) = O(n (\log_2 n)^3)$ across both servers, within the $O(n^3\mathrm{polylog}\,n)$ cap.
- **Total online server bit operations (Claim 4, scored objective):** $U(n) = O(n^{7905496829/10000000000})$ summed across both servers, with exact canonical rational growth index `7905496829/10000000000` ($\gcd(7905496829, 10000000000) = 1$).
- **Total client bit operations (Claim 5):** $L(n) = O(n^{7905496829/10000000000})$, within the $O(n^{0.9}\mathrm{polylog}\,n)$ cap.

All constants in all six Big-$O$ bounds are absolute and independent of $DB$, $i$, and client randomness $r$.

### Mathematical Novelty and Comparison to Published and Prior Constructions

Published two-server information-theoretic doubly-efficient PIR protocols with quasilinear or linear storage—Henzinger–Ragavan (EUROCRYPT 2026; ePrint 2025/2008) via homogeneous multilinear polynomials and finite-difference Hermite interpolation, and Henzinger–Ragavan (*Doubly-Efficient PIR from Modular Forms*, arXiv:2611.11859, 2026) via Fourier-sparse cone-delta functions—achieve probe and online-work exponent $H(1/4) \approx 0.811278$ (stated conservatively as $41/50 = 0.82$ in the challenge reference). Asymmetric punctured affine flats over $\mathbb{F}_3$ lower the exponent to $\frac{1}{2}\log_2 3 \approx 0.79248125$, where raw complementary subcubes $B_v$ are bottlenecked by the $\mathrm{BEC}(1/2)$ random-coding saddle point at codeword weight $w \approx m/3$.

Hybridizing punctured affine flats with weight-filtered Alman–Williams polynomial rigidity over $\mathbb{F}_3$, 5-block greedy covering-code folding ($\lambda = 12/25$), weight-adaptive linear polynomial degrees, and the saddle-matched coprime tail slope $16/81$ reduced the proved exponent to $0.79054969$. However, fixing the covering radius at $\lambda = 12/25 = 0.480000$ incurs a strict structural floor strictly above $0.79054968488$, because the exact continuum saddle point of the covering-code Alman–Williams hybrid punctured-flat linear-code family lies at $(w^*, \lambda^*, \rho^*) \approx (0.35289917, 0.47994105, 0.29602024)$ with continuum optimum $\alpha^* \approx 0.790549682826$ and exact tail slope $\eta^* \approx 0.19753584$.

This submission breaks the $\lambda = 12/25$ structural floor and certifies the exponent to within $7.4 \times 10^{-11}$ of $\alpha^*$ via three tightly integrated refinements:
1. **Saddle-matched rational covering radius $\lambda = 323/673 \approx 0.47994056$:** Matches $\lambda^*$ to $4.8 \times 10^{-7}$ while retaining the exact Stirling-free Stein–Lovász–Johnson 5-block bound $|\mathcal{C}(\ell)| \le 5(\ell+1)^2 C_{\mathrm{cov}}^\ell$ (Proposition 1) with zero extra runtime overhead.
2. **Saddle-matched coprime slope $a_0/Q = 16/81$ ($b_0 = 65$) and tangent linear degree $D(w) = \lfloor \frac{2836686264 m + 350000000 w}{10000000000} \rfloor$ ($\rho_1 = 7/200$):** Matches both $\eta^*$ and the continuum tangent $D^*(w)$ at $w^*$, preserving the elementary 4-line zero-floor-loss generating-function bound (Lemma 4).
3. **Scale-$10^{14}$ power-of-2 logarithmic reduction and truncated-exponential certification (Lemma 5):** Certifying $t^{81} < \hat{T}_1$, $M_1 < \hat{M}_1$, $M_2 < \hat{M}_2$, $C_{\mathrm{cov}} > 1$, and $B_1, B_2, B_3 < 2^{\gamma_0}$ via $\ln(2^p q^{\pm 1})$ and $e^{-x} < (\sum_{j=0}^k x^j/j!)^{-1}$ eliminates all high-power rational expansions, keeps every `artanh` series to $K \le 13$ terms, and certifies **`7905496829/10000000000 = 0.7905496829`** (intermediate exponent $\alpha_0 = 0.79054968288$ is within $5.4 \times 10^{-11}$ of $\alpha^*$).

---

## 1. Notation, Conventions, and Public Parameters

All logarithms are base $2$ ($\log_2$) unless written $\ln$ (natural logarithm). For integers $a, b \in \mathbb{Z}$, we use the standard binomial conventions: $\binom{a}{0} = 1$ for all $a \in \mathbb{Z}$; $\binom{a}{b} = 0$ whenever $b < 0$ or $0 \le a < b$; and for $b \ge 1$, $\binom{a}{b} = \frac{1}{b!}\prod_{j=0}^{b-1}(a - j)$, so in particular $\binom{-k}{r} = (-1)^r \binom{k + r - 1}{r}$ for all $k \ge 0, r \ge 1$ (with the $k=0, r \ge 1$ case yielding $\binom{r-1}{r} = 0$).

For any database size $n \ge 2$:
- Let $m := \lceil \log_2 n \rceil \ge 1$ and $N := 2^m$, so $n \le N < 2n$ and $m < \log_2 n + 1$.
- Pad $DB \in \{0,1\}^n$ with $N - n$ trailing zeros to obtain $DB_{\mathrm{pad}} \in \{0,1\}^N$, indexed by $x \in \mathbb{F}_2^m = \{0,1\}^m$ via the standard binary representation $\mathrm{bin}_m(idx) \in \{0,1\}^m$ ($0 \le idx \le N - 1$, where query index $i \in [n] = \{1,\dots,n\}$ maps to $x_i := \mathrm{bin}_m(i - 1)$).
- For $x, y \in \mathbb{F}_2^m$: $x \oplus y$ is bitwise XOR; $x * y$ is coordinatewise AND; $\overline{x} := \mathbf{1}_m \oplus x$ is bitwise complement; $\mathrm{supp}(x) := \{j \in [m] : x_j = 1\}$; $|x| := |\mathrm{supp}(x)|$ is Hamming weight; $e \preceq x$ means $\mathrm{supp}(e) \subseteq \mathrm{supp}(x)$; $\langle u, x \rangle_{\mathbb{Z}} := |u * x| \in \{0, \dots, m\}$ is the integer inner product; and $\langle u, x \rangle := \langle u, x \rangle_{\mathbb{Z}} \bmod 2 \in \{0, 1\}$.
- Elements of $\mathbb{F}_3 = \{0, 1, 2\}$ are stored in canonical 2-bit encoding (`00` $\leftrightarrow 0$, `01` $\leftrightarrow 1$, `10` $\leftrightarrow 2$). Since $\gcd(2, 3) = 1$, $2^{-1} \equiv 2 \pmod 3$, and for any integer $k \ge 0$, $2^{-k} \equiv 1 \pmod 3$ if $k$ is even and $2^{-k} \equiv 2 \pmod 3$ if $k$ is odd.

### Fixed Public Rational Constants

The protocol depends solely on $n$ (hence $m$) and the following fixed universal rational constants (independent of $n, DB, i, r$):

$$\tau := \frac{369}{1000}, \qquad \lambda := \frac{323}{673}, \qquad \rho_0 := \frac{2836686264}{10000000000}, \qquad \rho_1 := \frac{7}{200} = \frac{350000000}{10000000000},$$

$$a_0 := 16, \qquad b_0 := 65, \qquad Q := a_0 + b_0 = 81, \qquad u_1 := \frac{117}{100}, \qquad v_2 := \frac{843168}{1000000} = \frac{26349}{31250}, \qquad t := \frac{971713}{1000000},$$

$$\gamma_0 := \frac{58109936576}{100000000000}, \qquad \alpha_0 := \frac{1 + \gamma_0}{2} = \frac{79054968288}{100000000000}, \qquad \delta_0 := 1 - \alpha_0 = \frac{20945031712}{100000000000}, \qquad \alpha := \frac{7905496829}{10000000000}.$$

Note that $\alpha - \alpha_0 = 2 \cdot 10^{-11} > 0$, $\delta_0 + \gamma_0 = \alpha_0$, and $\delta_0 > 1/5$. We also fix the three explicit rational runtime constants certified in Lemma 5:

$$\hat{T}_1 := \frac{97854104957}{1000000000000} \in (0, 1), \qquad \hat{M}_1 := \frac{6611847057}{1000000000}, \qquad \hat{M}_2 := \frac{110725838557}{50000000000},$$

satisfying $t^{81} < \hat{T}_1 < 1$, $t^{-65} + t^{65} < \hat{M}_1$, $t^{-16} + t^{16} < \hat{M}_2$, $\hat{M}_1 > \hat{M}_2 > 1$, and $2 / \hat{T}_1 < 21$.

For each $m \ge 1$, define:
- Heavy/light weight threshold: $W := \lfloor \tau m \rfloor = \lfloor 369 m / 1000 \rfloor \in \{0, \dots, m\}$.
- Weight-adaptive linear polynomial degree for $0 \le w \le m$:
  $$D(w) := \left\lfloor \rho_0 m + \rho_1 w \right\rfloor = \left\lfloor \frac{2836686264 m + 350000000 w}{10000000000} \right\rfloor.$$
  For every $0 \le w < W$ (so $w \le \frac{369}{1000} m$), we have
  $$0 \le D(w) \le \left(\frac{2836686264}{10000000000} + \frac{7}{200}\cdot\frac{369}{1000}\right) m = \frac{2965836264}{10000000000} m < \frac{631}{1000} m \le m - w,$$
  so $0 \le D(w) \le m - w$ holds unconditionally for every light weight $w \in \{0, \dots, W - 1\}$.
- Candidate code dimension: $\tilde{d} := \lfloor \delta_0 m \rfloor = \lfloor 20945031712 m / 100000000000 \rfloor$.

---

## 2. Deterministic 5-Block Greedy Covering Codes and Code Derandomization

All objects in this section depend **only on the public integer $m$** (never on $DB, i, r$) and are reconstructed deterministically in transient scratch memory by Server 0, Server 1, and Client on each query; no persistent lookup table is stored.

### 2.1 Greedy Covering Codes $\mathcal{C}(\ell)$ and 5-Block Product Folding

For each integer $\ell \in \{0, 1, \dots, \lceil m / 5 \rceil\}$, set covering radius $R(\ell) := \lfloor 323 \ell / 673 \rfloor$ and define an ordered list of centers $\mathcal{C}(\ell) \subseteq \{0,1\}^\ell$ by the deterministic greedy set-cover algorithm:
1. Initialize the uncovered set $U := \{0,1\}^\ell$ and $\mathcal{C}(\ell) := ()$.
2. While $U \neq \emptyset$: for each candidate $c \in \{0,1\}^\ell$ in increasing integer order, compute $\mathrm{cov}(c) := |\{ x \in U : |x \oplus c| \le R(\ell) \}|$. Choose the lexicographically smallest $c^*$ maximizing $\mathrm{cov}(c)$, append $c^*$ to $\mathcal{C}(\ell)$, and remove $\{ x \in U : |x \oplus c^*| \le R(\ell) \}$ from $U$.

Since $|c \oplus c| = 0 \le R(\ell)$, every uncovered element is covered by itself, so each iteration removes at least one element and the algorithm terminates with $\bigcup_{c \in \mathcal{C}(\ell)} \{ x \in \{0,1\}^\ell : |x \oplus c| \le R(\ell) \} = \{0,1\}^\ell$. For $\ell = 0$, $\mathcal{C}(0) = (\varepsilon)$ has size $1$.

**Proposition 1 (Stirling-free Stein–Lovász–Johnson bound).** *Let $C_{\mathrm{cov}} := (646/673)^{323/673} (700/673)^{350/673} > 1$. For every integer $\ell \ge 0$,*
$$|\mathcal{C}(\ell)| \le 5 (\ell + 1)^2 C_{\mathrm{cov}}^\ell.$$

*Proof.* First, $C_{\mathrm{cov}} > 1$ holds strictly (both by strict convexity of $x \mapsto x\ln x$ at $\lambda \neq 1/2$ and by the exact integer check $673 \cdot 10^{14} \ln C_{\mathrm{cov}} > 54175013606651 > 0$ in Lemma 5). For $\ell = 0$, $|\mathcal{C}(0)| = 1 \le 5$. For $\ell \in \{1, 2\}$, $R(\ell) = 0$ and $|\mathcal{C}(\ell)| = 2^\ell \le 4 < 5(\ell+1)^2 C_{\mathrm{cov}}^\ell$.

Now fix $\ell \ge 3$ and let $V_\ell := \sum_{j=0}^{R(\ell)} \binom{\ell}{j} \ge \binom{\ell}{R(\ell)}$ be the Hamming ball volume of radius $R := R(\ell)$. At any step with $|U| = u \ge 1$ uncovered points, double counting pairs $(c, x) \in \{0,1\}^\ell \times U$ with $|x \oplus c| \le R$ gives $\sum_{c \in \{0,1\}^\ell} \mathrm{cov}(c) = u V_\ell$, so the greedy choice satisfies $\mathrm{cov}(c^*) \ge u V_\ell / 2^\ell$. Therefore after $t$ iterations, $|U_t| \le 2^\ell (1 - V_\ell / 2^\ell)^t \le 2^\ell \exp(-t V_\ell / 2^\ell)$ using $1 - x \le e^{-x}$. Choosing $t_0 := \lceil (\ell \ln 2) \cdot 2^\ell / V_\ell \rceil$ gives $|U_{t_0}| \le 2^\ell e^{-\ell \ln 2} = 1$, so at most one additional iteration suffices:
$$|\mathcal{C}(\ell)| \le t_0 + 1 \le \frac{\ell \ln 2 \cdot 2^\ell}{V_\ell} + 2 \le (\ell + 2) \frac{2^\ell}{\binom{\ell}{R}}.$$
Next we lower-bound $\binom{\ell}{R} / 2^\ell$ without Stirling's formula. Consider the $\mathrm{Binomial}(\ell, \lambda)$ probabilities $p_j := \binom{\ell}{j} \lambda^j (1-\lambda)^{\ell - j}$ for $\lambda = 323/673$ ($\sum_{j=0}^\ell p_j = 1$). The ratio of adjacent terms is
$$\frac{p_{j+1}}{p_j} = \frac{\ell - j}{j + 1} \cdot \frac{\lambda}{1 - \lambda} = \frac{323(\ell - j)}{350(j + 1)}.$$
Thus $p_{j+1} \ge p_j \iff 323\ell - 323j \ge 350j + 350 \iff j \le \frac{323\ell - 350}{673}$. Hence the maximum term $p_{j^*}$ occurs at $j^* = \lfloor \frac{323\ell + 323}{673} \rfloor \in \{R, R + 1\}$, so $p_{j^*} \ge \frac{1}{\ell + 1}$.
- If $j^* = R$, then $p_R \ge \frac{1}{\ell + 1}$.
- If $j^* = R + 1$, then since $R \le \frac{323\ell}{673}$, $R \ge \frac{323\ell - 672}{673}$, and $R + 1 > \frac{323\ell}{673} \ge \frac{969}{673} > 1$, we have $p_R = p_{R+1} \cdot \frac{350(R+1)}{323(\ell - R)} > \frac{1}{\ell+1} \cdot \frac{350 \cdot (323\ell/673)}{323(\ell - (323\ell - 672)/673)} = \frac{1}{\ell+1} \cdot \frac{350\ell}{350\ell + 672} \ge \frac{1050}{1722(\ell+1)} > \frac{1}{2(\ell+1)}$.
In both cases, $p_R > \frac{1}{2(\ell+1)}$, i.e.,
$$\frac{\binom{\ell}{R}}{2^\ell} > \frac{1}{2(\ell+1) (2\lambda)^R (2(1-\lambda))^{\ell - R}}.$$
Since $2\lambda = 646/673 < 700/673 = 2(1-\lambda)$ and $R = \lfloor \lambda \ell \rfloor > \lambda \ell - 1$, we have $(2\lambda)^R (2(1-\lambda))^{\ell - R} = C_{\mathrm{cov}}^\ell \left(\frac{700}{646}\right)^{\lambda \ell - R} < \frac{350}{323} C_{\mathrm{cov}}^\ell$. Combining these inequalities yields
$$|\mathcal{C}(\ell)| \le (\ell + 2) \cdot 2(\ell + 1) \cdot \frac{350}{323} C_{\mathrm{cov}}^\ell = \frac{700}{323}(\ell + 2)(\ell + 1) C_{\mathrm{cov}}^\ell \le 5(\ell + 1)^2 C_{\mathrm{cov}}^\ell$$
for all $\ell \ge 3$ (since $\frac{700}{323}(\ell+2) \le \frac{700}{323} \cdot \frac{5}{4}(\ell+1) = \frac{875}{323}(\ell+1) < 5(\ell+1)$). $\square$

**5-Block Product Code $\mathcal{C}_v$ and Folding $\mathsf{Fold}_5$.** Given any codeword $c(v) \in \mathbb{F}_2^m$ of weight $w = |c(v)|$, let $S_v := [m] \setminus \mathrm{supp}(c(v))$ be the $L := m - w$ free coordinates listed in increasing order $j_0 < j_1 < \dots < j_{L-1}$. Identify $B_v := \{ z \in \mathbb{F}_2^m : z \preceq \overline{c(v)} \}$ with $\{0,1\}^L$ via the restriction/embedding bijections $\mathsf{ext}_v : B_v \to \{0,1\}^L$ and $\mathsf{emb}_v : \{0,1\}^L \to B_v$. Partition $\{0, \dots, L - 1\}$ consecutively into 5 balanced blocks of sizes $L_r := \lfloor (L + r) / 5 \rfloor$ for $r = 0, 1, 2, 3, 4$, so $\sum_{r=0}^4 L_r = L$ and every $L_r \le \lceil m / 5 \rceil$. Define the product covering code
$$\mathcal{C}_v := \mathcal{C}(L_0) \times \mathcal{C}(L_1) \times \mathcal{C}(L_2) \times \mathcal{C}(L_3) \times \mathcal{C}(L_4) \subseteq \{0,1\}^L,$$
indexed by mixed-radix index $c_{\mathrm{idx}} = \sum_{r=0}^4 \iota_r \prod_{q=0}^{r-1} |\mathcal{C}(L_q)| \in \{0, \dots, K(m, w) - 1\}$ (with block $r = 0$ least significant), where
$$K(m, w) := |\mathcal{C}_v| = \prod_{r=0}^4 |\mathcal{C}(L_r)| \le \prod_{r=0}^4 \left(5 (L_r + 1)^2 C_{\mathrm{cov}}^{L_r}\right) \le 3125 (m + 1)^{10} C_{\mathrm{cov}}^{m - w}.$$
Define the folding maximum weight
$$s_{\max}(m, w) := \sum_{r=0}^4 R(L_r) = \sum_{r=0}^4 \left\lfloor \frac{323 L_r}{673} \right\rfloor \le \left\lfloor \frac{323(m - w)}{673} \right\rfloor \le \frac{323}{673}(m - w).$$
Given $x_v \in B_v$, $\mathsf{Fold}_5(v, x_v)$ splits $\mathsf{ext}_v(x_v) = (z_0, \dots, z_4) \in \prod_{r=0}^4 \{0,1\}^{L_r}$, finds for each $r$ the smallest index $\iota_r \in \{0, \dots, |\mathcal{C}(L_r)| - 1\}$ such that $|z_r \oplus \mathcal{C}(L_r)[\iota_r]| \le R(L_r)$, and outputs $c_{\mathrm{idx}}$, $a_v := \mathsf{emb}_v(\mathcal{C}(L_0)[\iota_0], \dots, \mathcal{C}(L_4)[\iota_4]) \in B_v$, and $x_v^* := x_v \oplus a_v \in B_v$. By construction, $x_v^* \in B_v$, $(r \oplus a_v) \oplus x_v^* = r \oplus x_v$, and $|x_v^*| \le s_{\max}(m, w)$.

### 2.2 Exact Integer Potential and Derandomized Linear Code $G$

For each weight $w \in \{0, 1, \dots, m\}$, define the integer tail-cap and weight-cost functions:
- For $1 \le w < W$:
  $$T_{\mathrm{cap}}(m, w) := \left\lceil 2 \cdot \hat{T}_1^{D(w)} \cdot \hat{M}_1^{s_{\max}(m, w)} \cdot \hat{M}_2^{m - s_{\max}(m, w)} \right\rceil,$$
  $$F(m, w) := K(m, w) \sum_{j = 0}^{D(w)} \binom{m - w}{j} + T_{\mathrm{cap}}(m, w).$$
- For $w = 0$: $F(m, 0) := 2^m$.
- For $\max(1, W) \le w \le m$: $F(m, w) := 2^{m - w}$.

Note that when $W = 0$ (which occurs for $m \in \{1, 2\}$), the interval $1 \le w < W$ is empty and all $w \in \{1, \dots, m\}$ fall in the heavy branch $\max(1, W) \le w \le m$, so $F(m, w)$ has mutually disjoint, exhaustive branches for every $m \ge 1$ and $0 \le w \le m$.

Given any generator matrix $G = [g_1, \dots, g_m] \in \mathbb{F}_2^{\tilde{d} \times m}$ with columns $g_j \in \mathbb{F}_2^{\tilde{d}}$ and codewords $c(v) := (\langle v, g_1 \rangle, \dots, \langle v, g_m \rangle) \in \mathbb{F}_2^m$ for $v \in \mathbb{F}_2^{\tilde{d}}$, define the exact integer potential
$$\Phi(G) := \sum_{v \in \mathbb{F}_2^{\tilde{d}} \setminus \{0\}} F(m, |c(v)|).$$

**Deterministic Construction of $G$ and Guard Rule:**
- If $\tilde{d} = 0$, set $d := 0$ (fallback mode).
- If $\tilde{d} \ge 1$: precompute the integer table $E(j, w) := \sum_{r=0}^{m - j} \binom{m - j}{r} F(m, w + r)$ for all $0 \le j \le m$ and $0 \le w \le j$ (note $E(m, w) = F(m, w)$ and $E(j, w) = E(j+1, w) + E(j+1, w+1)$ by Pascal's identity). Initialize partial weights $w_0(v) := 0$ for all $v \in \mathbb{F}_2^{\tilde{d}} \setminus \{0\}$. For stages $j = 0, 1, \dots, m - 1$:
  - For each candidate column $g \in \mathbb{F}_2^{\tilde{d}}$ in increasing integer order $0, \dots, 2^{\tilde{d}} - 1$, compute the exact non-negative integer
    $$S_{j+1}(g) := \sum_{v \in \mathbb{F}_2^{\tilde{d}} \setminus \{0\}} E\big(j + 1, \; w_j(v) + \langle v, g \rangle\big).$$
  - Select the lexicographically smallest $g^* \in \mathbb{F}_2^{\tilde{d}}$ minimizing $S_{j+1}(g)$, set $g_{j+1} := g^*$, and update $w_{j+1}(v) := w_j(v) + \langle v, g^* \rangle$ for all $v \neq 0$.
- For uniform random $g_{j+1} \in \mathbb{F}_2^{\tilde{d}}$, each nonzero $v$ has $\Pr[\langle v, g_{j+1} \rangle = 1] = 1/2$, so
  $$\frac{1}{2^{\tilde{d}}} \sum_{g \in \mathbb{F}_2^{\tilde{d}}} S_{j+1}(g) = \frac{1}{2} \sum_{v \neq 0} \big(E(j+1, w_j(v)) + E(j+1, w_j(v) + 1)\big) = \frac{1}{2} \sum_{v \neq 0} E(j, w_j(v)) = \frac{1}{2} S_j(g_j),$$
  where $S_0 := \sum_{v \neq 0} E(0, 0) = (2^{\tilde{d}} - 1)\sum_{w=0}^m \binom{m}{w} F(m, w)$. By induction, the final integer score $S_m(g_m) = \Phi(G)$ satisfies
  $$\Phi(G) \le 2^{-m} S_0 = \mathbb{E}_{G_{\mathrm{rand}}}[\Phi(G_{\mathrm{rand}})].$$
- **Guard rule:** If $\Phi(G) < 2^m$, set $d := \tilde{d}$ (active hybrid mode); otherwise set $d := 0$ (fallback mode). Whenever $d = \tilde{d} \ge 1$, the strict inequality $\Phi(G) < 2^m = F(m, 0)$ implies that $|c(v)| \ge 1$ for every $v \in \mathbb{F}_2^d \setminus \{0\}$, so $v \mapsto c(v)$ is injective and $\mathrm{rank}_{\mathbb{F}_2}(G) = d$. Partition $\mathbb{F}_2^d \setminus \{0\}$ into the **heavy** set $\mathcal{H} := \{ v \neq 0 : |c(v)| \ge \max(1, W) \}$ and the **light** set $\mathcal{L} := \{ v \neq 0 : 1 \le |c(v)| < W \}$.

---

## 3. Complete Specification of the Five Algorithms

### Algorithm 1: $\mathsf{Preprocess}(n, DB)$
Deterministic, zero setup randomness, zero private keys.
1. Compute $m = \lceil \log_2 n \rceil$, $N = 2^m$, and form $DB_{\mathrm{pad}} \in \{0,1\}^N$ by appending $N - n$ zeros.
2. Compute the $\mathbb{F}_3$ Walsh–Hadamard transform $W[0 \dots N-1] \in \mathbb{F}_3^N$:
   $$W(u) := \sum_{x \in \mathbb{F}_2^m} (-1)^{\langle u, x \rangle} DB_{\mathrm{pad}}[x] \pmod 3 \qquad (u \in \mathbb{F}_2^m)$$
   using an in-place $m$-stage Cooley–Tukey butterfly $(a, b) \mapsto (a + b \bmod 3, \; a - b \bmod 3)$.
3. For each weight $b = 0, 1, \dots, m$, construct a masked copy $W_b[u] := W(u)$ if $|u| = b$ else $0$, and apply the same in-place $m$-stage $\mathbb{F}_3$ butterfly to obtain the weight-filtered inverse Walsh table
   $$DB_b[x] := \sum_{\substack{u \in \mathbb{F}_2^m \\ |u| = b}} (-1)^{\langle u, x \rangle} W(u) \pmod 3 \qquad (x \in \mathbb{F}_2^m).$$
4. **Persistent server states:**
   - **Server 0** stores $D'_0 := (DB_{\mathrm{pad}}, DB_0, DB_1, \dots, DB_m)$, occupying exactly $N + 2(m + 1)N = (2m + 3)2^m$ bits.
   - **Server 1** stores $D'_1 := (W)$, occupying exactly $2N = 2 \cdot 2^m$ bits.
   Discard the original $DB$ and all temporary buffers. No other persistent state is kept.

### Algorithm 2: $\mathsf{Query}(n, i)$
1. Compute $m = \lceil \log_2 n \rceil$ and $x_i := \mathrm{bin}_m(i - 1) \in \mathbb{F}_2^m$.
2. Sample $r \leftarrow \mathbb{F}_2^m$ uniformly at random (exactly $m$ independent fair bits).
3. Set $q_0 := r \in \{0,1\}^m$ (for Server 0), $q_1 := y := x_i \oplus r \in \{0,1\}^m$ (for Server 1), and ephemeral client state $st := (x_i, r)$. Discard $st$ after $\mathsf{Reconstruct}$.

### Algorithm 3: $\mathsf{Answer}_0(n, D'_0, q_0)$
Deterministic (no server randomness), receiving $r = q_0 \in \mathbb{F}_2^m$.
1. Compute $m = \lceil \log_2 n \rceil$, $W = \lfloor 369 m / 1000 \rfloor$, greedy covering codes $\mathcal{C}(0), \dots, \mathcal{C}(\lceil m/5 \rceil)$, and the derandomized matrix $G$ and guarded dimension $d \in \{0, \tilde{d}\}$ in transient memory.
2. **Fallback ($d = 0$):** Output the empty bit string $a_0 := \varepsilon$ ($0$ bits, $0$ probes).
3. **Active mode ($d \ge 1$):** Stream $a_0$ in canonical deterministic order:
   - **Heavy section:** For each $v \in \mathcal{H}$ in increasing integer order $1, \dots, 2^d - 1$, enumerate $z \in B_v$ in increasing integer order of $\mathsf{ext}_v(z) \in \{0, \dots, 2^{m - |c(v)|} - 1\}$, probe $DB_{\mathrm{pad}}[r \oplus z]$ ($1$ bit), and append it to $a_0$.
   - **Light section:** For each $v \in \mathcal{L}$ in increasing integer order, let $w := |c(v)|$, $L := m - w$, $D_v := D(w)$. For each center index $c_{\mathrm{idx}} \in \{0, \dots, K(m, w) - 1\}$ (mixed-radix order with block $0$ least significant) with center $a \in B_v$, for each $b \in \{0, \dots, m\}$, and for each offset $e \in B_v$ with $|e| \le D_v$ (enumerated via a deterministic combination iterator on $S_v$ in increasing weight $t = 0, \dots, D_v$, then lexicographic order within each weight), probe the 2-bit residue $DB_b[r \oplus a \oplus e]$ and append it to $a_0$.

### Algorithm 4: $\mathsf{Answer}_1(n, D'_1, q_1)$
Deterministic (no server randomness), receiving $y = q_1 \in \mathbb{F}_2^m$.
1. Compute $m$, $W$, $\mathcal{C}(0), \dots, \mathcal{C}(\lceil m/5 \rceil)$, $G$, and guarded dimension $d \in \{0, \tilde{d}\}$ identically to Server 0.
2. **Fallback ($d = 0$):** Emit 2-bit mode header `11`, then probe and emit all $2^m$ canonical 2-bit residues $W(u)$ for $u = 0, \dots, 2^m - 1$ (total $2 + 2 \cdot 2^m$ bits).
3. **Active mode ($d \ge 1$):** Check whether there exists $v \in \mathbb{F}_2^d \setminus \{0\}$ with $y * c(v) = 0$ (equivalently $y \in B_v$). If so, let $v^*$ be the smallest such integer $v \in \{1, \dots, 2^d - 1\}$.
   - **Case 1 (Heavy hit: $v^* \in \mathcal{H}$):** Emit 2-bit header `00` and terminate (total $2$ bits, $0$ probes).
   - **Case 2 (Light hit: $v^* \in \mathcal{L}$):** Emit 2-bit header `01`, then run the **Light-Tail Subroutine** $\mathsf{EmitTails}(v^*, y)$ below.
   - **Case 3 (Full punctured flat: $y * c(v) \neq 0$ for all $v \neq 0$):** Emit 2-bit header `10`.
     1. **Flat section:** Form the $d \times m$ matrix $M_y$ over $\mathbb{F}_2$ whose $j$-th row is $y * c(e_j)$ ($j = 1, \dots, d$, where $e_j$ is the $j$-th standard basis vector of $\mathbb{F}_2^d$). Compute its reduced row echelon form (RREF) to obtain the canonical basis $u_1, \dots, u_{m-d}$ of $L_y^\perp := \ker(M_y) \subseteq \mathbb{F}_2^m$. Enumerate $u = \sum_{\ell=1}^{m-d} \beta_\ell u_\ell$ in increasing integer order of $(\beta_1, \dots, \beta_{m-d}) \in \{0,1\}^{m-d}$, probe the 2-bit residue $W(u)$, and append it to $a_1$.
     2. **Light-tail section:** For each $v \in \mathcal{L}$ in increasing integer order, compute $x_v := y * \overline{c(v)} \in B_v$ and run $\mathsf{EmitTails}(v, x_v)$.

**Subroutine $\mathsf{EmitTails}(v, x_v)$.** Compute $(c_{\mathrm{idx}}, a_v, x_v^*) := \mathsf{Fold}_5(v, x_v)$, $s := |x_v^*|$, and $D_v := D(|c(v)|)$. Let $X := \mathrm{supp}(x_v^*)$ ($|X| = s$) and $\overline{X} := [m] \setminus X$ ($|\overline{X}| = m - s$). For each $b = 0, 1, \dots, m$:
- Compute exact integers
  $$k_{\mathrm{lo}} := \left\lfloor \frac{32 b + 81 s - 16 m - 81 D_v}{162} \right\rfloor, \qquad k_{\mathrm{hi}} := k_{\mathrm{lo}} + D_v.$$
- For each integer $k$ from $\max(0, b - (m - s))$ to $\min(b, s)$ in increasing order such that $k < k_{\mathrm{lo}}$ or $k > k_{\mathrm{hi}}$:
  - Enumerate every $k$-subset $I_{\mathrm{in}} \subseteq X$ (lexicographic combination iterator) and every $(b - k)$-subset $I_{\mathrm{out}} \subseteq \overline{X}$ (lexicographic combination iterator), form $u := 1_{I_{\mathrm{in}}} \oplus 1_{I_{\mathrm{out}}} \in \mathcal{T}_b(x_v^*)$, probe the 2-bit residue $W(u)$, and append it to $a_1$.

### Algorithm 5: $\mathsf{Reconstruct}(n, i, st, a_0, a_1)$
Given $st = (x_i, r)$, $y := x_i \oplus r$, and replies $(a_0, a_1)$:
1. Recompute $m, W, \mathcal{C}(0), \dots, \mathcal{C}(\lceil m/5 \rceil), G, d$ identically. Read the 2-bit header $h$ of $a_1$.
2. **Fallback ($d = 0$, $h = \texttt{11}$):** Compute and output $2^{-m} \sum_{u \in \mathbb{F}_2^m} (-1)^{\langle u, x_i \rangle} W(u) \bmod 3 \in \{0, 1\}$.
3. **Active mode ($d \ge 1$):** Precompute exact cursor offsets in $a_0$ for every heavy $v \in \mathcal{H}$ (each occupies $2^{m - |c(v)|}$ bits) and every light $v \in \mathcal{L}$ (each occupies $2(m+1) K(m, |c(v)|) \sum_{j=0}^{D(|c(v)|)} \binom{m - |c(v)|}{j}$ bits). Define the **Light-Point Recovery Subroutine** $\mathsf{RecoverLight}(v, x_v)$ which consumes the next stream slice of $a_1$ for $(v, x_v)$ and reads Server 0's slice for $(v, c_{\mathrm{idx}})$:
   - Compute $(c_{\mathrm{idx}}, a_v, x_v^*) := \mathsf{Fold}_5(v, x_v)$, $s := |x_v^*|$, $D_v := D(|c(v)|)$, $X := \mathrm{supp}(x_v^*)$.
   - Initialize accumulator $\mathrm{tot} := 0 \in \mathbb{F}_3$. For each $b = 0, 1, \dots, m$:
     1. Compute $k_{\mathrm{lo}} := \lfloor (32 b + 81 s - 16 m - 81 D_v) / 162 \rfloor$, $k_{\mathrm{hi}} := k_{\mathrm{lo}} + D_v$, $k_0 := \max(0, k_{\mathrm{lo}})$, and $k_1 := \min(s, k_{\mathrm{hi}})$.
     2. **Polynomial contribution $\mathrm{poly}_b \in \mathbb{F}_3$:**
        - If $k_0 > k_1$ (empty clamped interval): set $\mathrm{poly}_b := 0$ and $\deg := -1$ (representing $P_{b, s} \equiv 0$).
        - If $k_0 \le k_1$: set $\deg := k_1 - k_0 \in \{0, \dots, \min(s, D_v)\}$ and compute for $j = 0, \dots, \deg$:
          $$c_j := (-1)^{k_0} \sum_{t = j}^{\deg} (-1)^{t - j} \binom{k_0 + t - j - 1}{t - j} \pmod 3,$$
          where the $t = j$ summand is $1$ (so when $k_0 = 0$, $c_j \equiv 1 \pmod 3$ for all $j$), and then compute for $f = 0, \dots, \deg$:
          $$\beta_f := \sum_{j = f}^{\deg} c_j \binom{s - f}{j - f} 2^{j - f} \pmod 3.$$
          Scan the $(v, c_{\mathrm{idx}}, b)$ ball slice of $a_0$ sequentially in canonical iterator order (every $e \in B_v$ with $|e| \le D_v$): whenever $e \preceq x_v^*$ and $|e| \le \deg$, add $\beta_{|e|} \cdot DB_b[r \oplus a_v \oplus e] \pmod 3$ to $\mathrm{poly}_b$.
     3. **Tail contribution $\mathrm{tail}_b \in \mathbb{F}_3$:** Enumerate $u \in \mathcal{T}_b(x_v^*)$ in the exact same iterator order as $\mathsf{EmitTails}$, consuming the 2-bit residue $W(u)$ from $a_1$. For each such $u$, set $k := \langle u, x_v^* \rangle_{\mathbb{Z}}$, evaluate $P_{b, s}(k) := \sum_{j=0}^{\deg} c_j \binom{k}{j} \pmod 3$ (with empty sum $0$ if $\deg = -1$), and add
        $$W(u) \cdot (-1)^{\langle u, r \oplus a_v \rangle} \cdot \big((-1)^k - P_{b, s}(k)\big) \pmod 3$$
        to $\mathrm{tail}_b$.
     4. Update $\mathrm{tot} := (\mathrm{tot} + \mathrm{poly}_b + \mathrm{tail}_b) \bmod 3$.
   - Return $(2^{-m} \cdot \mathrm{tot}) \bmod 3 \in \{0, 1\}$.
4. **Branch dispatch using $y$:** Find the smallest $v^* \ge 1$ with $y * c(v^*) = 0$, if any.
   - **Case 1 ($h = \texttt{00}$, $v^* \in \mathcal{H}$):** Read and output bit $\mathsf{ext}_{v^*}(y)$ from Server 0's heavy slice for $v^*$.
   - **Case 2 ($h = \texttt{01}$, $v^* \in \mathcal{L}$):** Output $\mathsf{RecoverLight}(v^*, y)$.
   - **Case 3 ($h = \texttt{10}$, no hit):** Compute the exact same canonical RREF basis $u_1, \dots, u_{m-d}$ of $L_y^\perp$, consume the $2^{m-d}$ residues $W(u)$ from $a_1$, and compute
     $$\Sigma := 2^{d - m} \sum_{u \in L_y^\perp} (-1)^{\langle u, x_i \rangle} W(u) \pmod 3.$$
     Initialize $\mathrm{punc} := 0 \in \mathbb{F}_3$. For each $v \in \mathcal{H}$, set $x_v := y * \overline{c(v)} \in B_v$ and add bit $\mathsf{ext}_v(x_v)$ from Server 0's heavy slice for $v$ to $\mathrm{punc} \pmod 3$. For each $v \in \mathcal{L}$ in increasing integer order, set $x_v := y * \overline{c(v)} \in B_v$ and add $\mathsf{RecoverLight}(v, x_v)$ to $\mathrm{punc} \pmod 3$. Output $(\Sigma - \mathrm{punc}) \bmod 3 \in \{0, 1\}$.

---

## 4. Algebraic Identities and Perfect Correctness

**Lemma 1 (Character Orthogonality and Flat Identity over $\mathbb{F}_3$).** *For any linear subspace $L \subseteq \mathbb{F}_2^m$ and any $x_i \in \mathbb{F}_2^m$,*
$$2^{\dim L - m} \sum_{u \in L^\perp} (-1)^{\langle u, x_i \rangle} W(u) \equiv \sum_{z \in L} DB_{\mathrm{pad}}[x_i \oplus z] \pmod 3.$$

*Proof.* Expanding $W(u)$ and swapping finite sums gives
$$\sum_{u \in L^\perp} (-1)^{\langle u, x_i \rangle} W(u) = \sum_{x \in \mathbb{F}_2^m} DB_{\mathrm{pad}}[x] \sum_{u \in L^\perp} (-1)^{\langle u, x_i \oplus x \rangle}.$$
If $x_i \oplus x \in (L^\perp)^\perp = L$, every inner summand is $1$, summing to $|L^\perp| = 2^{m - \dim L}$. Otherwise some $u_0 \in L^\perp$ has $\langle u_0, x_i \oplus x \rangle = 1$; the bijection $u \mapsto u \oplus u_0$ on $L^\perp$ negates every summand, so the inner sum vanishes over $\mathbb{Z}$ and hence in $\mathbb{F}_3$. Multiplying by $2^{\dim L - m} \equiv |L^\perp|^{-1} \pmod 3$ yields the identity. $\square$

**Lemma 2 (Injectivity and Puncture Coverage).** *Suppose $d \ge 1$ and $y * c(v) \neq 0$ for all $v \in \mathbb{F}_2^d \setminus \{0\}$. Then $\varphi_y : v \mapsto y * c(v)$ is an injective $\mathbb{F}_2$-linear map onto $L_y := \varphi_y(\mathbb{F}_2^d)$, so $\dim L_y = d$. Moreover, the $2^d - 1$ points $x_i \oplus \varphi_y(v)$ ($v \neq 0$) are distinct, none equals $x_i$, and each equals $r \oplus x_v$ where $x_v := y * \overline{c(v)} \in B_v$.*

*Proof.* Since $v \mapsto c(v)$ and coordinatewise multiplication by $y$ are $\mathbb{F}_2$-linear, $\varphi_y$ is $\mathbb{F}_2$-linear with trivial kernel by hypothesis, so $\dim L_y = d$ and $\varphi_y(v)$ are $2^d - 1$ distinct nonzero vectors for $v \neq 0$. Since $x_i = r \oplus y$, we have $x_i \oplus (y * c(v)) = r \oplus (y \oplus (y * c(v))) = r \oplus (y * \overline{c(v)}) = r \oplus x_v$, and $x_v * c(v) = 0$ implies $x_v \in B_v$. $\square$

**Lemma 3 (Weight-Filtered Alman–Williams Recovery over $\mathbb{F}_3$).** *For every $v \in \mathcal{L}$, every $x_v \in B_v$, every $r \in \mathbb{F}_2^m$, and every $DB_{\mathrm{pad}} \in \{0,1\}^N$, the subroutine $\mathsf{RecoverLight}(v, x_v)$ returns $DB_{\mathrm{pad}}[r \oplus x_v] \in \{0, 1\}$.*

*Proof.* Write $(c_{\mathrm{idx}}, a_v, x_v^*) = \mathsf{Fold}_5(v, x_v)$ with $s = |x_v^*|$, $X = \mathrm{supp}(x_v^*)$, and $r \oplus x_v = (r \oplus a_v) \oplus x_v^*$. By Walsh inversion (Lemma 1 with $L = \{0\}$),
$$2^m DB_{\mathrm{pad}}[r \oplus x_v] \equiv \sum_{b = 0}^m \sum_{|u| = b} W(u) (-1)^{\langle u, r \oplus a_v \rangle} (-1)^{\langle u, x_v^* \rangle_{\mathbb{Z}}} \pmod 3.$$
Fix $b \in \{0, \dots, m\}$ and let $k_0 = \max(0, k_{\mathrm{lo}})$, $k_1 = \min(s, k_{\mathrm{hi}})$.
- **Case $k_0 > k_1$:** Then either $k_{\mathrm{lo}} > s$ or $k_{\mathrm{hi}} < 0$. Since $k = \langle u, x_v^* \rangle_{\mathbb{Z}} \in [0, s]$ for every $u$, every $u$ with $|u| = b$ satisfies $k \notin [k_{\mathrm{lo}}, k_{\mathrm{hi}}]$ and therefore belongs to $\mathcal{T}_b(x_v^*)$. With $P_{b, s} \equiv 0$, we have $\mathrm{poly}_b = 0$ and $\mathrm{tail}_b \equiv \sum_{|u|=b} W(u)(-1)^{\langle u, r \oplus a_v \rangle}(-1)^k \pmod 3$.
- **Case $k_0 \le k_1$:** Put $\deg = k_1 - k_0 \le \min(s, D_v)$ and consider the integer-valued polynomial
  $$P_{b, s}(k) := (-1)^{k_0} \sum_{t = 0}^{\deg} \binom{k - k_0}{t} \pmod 3.$$
  For every integer $k \in [k_0, k_1]$, put $q := k - k_0 \in \{0, \dots, \deg\}$; since $\binom{q}{t} = 0$ for $t > q$,
  $$P_{b, s}(k) \equiv (-1)^{k_0} \sum_{t = 0}^{q} \binom{q}{t} = (-1)^{k_0} 2^q \equiv (-1)^{k_0} (-1)^q = (-1)^k \pmod 3.$$
  By the Chu–Vandermonde identity $\binom{k - k_0}{t} = \sum_{j = 0}^t \binom{k}{j} \binom{-k_0}{t - j} = \sum_{j = 0}^t \binom{k}{j} (-1)^{t - j} \binom{k_0 + t - j - 1}{t - j}$ (valid for all $k \in \mathbb{Z}_{\ge 0}, k_0 \ge 0, t \ge 0$ with the $t = j$ factor equal to $1$), exchanging the sums over $t$ and $j$ yields $P_{b, s}(k) \equiv \sum_{j = 0}^{\deg} c_j \binom{k}{j} \pmod 3$ with the exact coefficients $c_j$ computed by $\mathsf{RecoverLight}$.
  Now for $u \in \{0,1\}^m$ and $k = \sum_{p \in X} u_p$, $\binom{k}{j} = \sum_{E \subseteq X, |E| = j} \prod_{p \in E} u_p$. In $\mathbb{F}_3$, $u_p \equiv 2 + (-1)^{u_p} \pmod 3$ (check: $u_p = 0 \Rightarrow 2 + 1 \equiv 0$; $u_p = 1 \Rightarrow 2 - 1 \equiv 1$). Expanding each product gives
  $$\prod_{p \in E} (2 + (-1)^{u_p}) = \sum_{F \subseteq E} 2^{|E| - |F|} (-1)^{\langle u, 1_F \rangle}.$$
  Grouping by $F \subseteq X$ (each $F$ of size $f \le \deg$ has exactly $\binom{s - f}{j - f}$ supersets $E \subseteq X$ of size $j$) yields
  $$P_{b, s}(\langle u, x_v^* \rangle_{\mathbb{Z}}) \equiv \sum_{\substack{F \subseteq X \\ |F| \le \deg}} \beta_{|F|} (-1)^{\langle u, 1_F \rangle} \pmod 3.$$
  Since $X \subseteq S_v$ and $\deg \le D_v$, every $e = 1_F$ lies in $B_v$ with $|e| \le D_v$, so Server 0 supplied $DB_b[r \oplus a_v \oplus e]$ in the $(v, c_{\mathrm{idx}}, b)$ slice. Multiplying by $W(u)(-1)^{\langle u, r \oplus a_v \rangle}$ and summing over $|u| = b$ gives
  $$\sum_{|u| = b} W(u) (-1)^{\langle u, r \oplus a_v \rangle} P_{b, s}(\langle u, x_v^* \rangle_{\mathbb{Z}}) \equiv \sum_{\substack{e \preceq x_v^* \\ |e| \le \deg}} \beta_{|e|} DB_b[r \oplus a_v \oplus e] = \mathrm{poly}_b \pmod 3.$$
  Finally, since $P_{b, s}(k) \equiv (-1)^k \pmod 3$ for all $k \in [k_0, k_1] = [0, s] \cap [k_{\mathrm{lo}}, k_{\mathrm{hi}}]$, the residual error $(-1)^k - P_{b, s}(k)$ vanishes for all $u \notin \mathcal{T}_b(x_v^*)$, so $\mathrm{poly}_b + \mathrm{tail}_b \equiv \sum_{|u| = b} W(u) (-1)^{\langle u, r \oplus a_v \rangle} (-1)^k \pmod 3$.

Summing over $b = 0, \dots, m$ and multiplying by $2^{-m} \pmod 3$ recovers $DB_{\mathrm{pad}}[r \oplus x_v] \in \{0, 1\}$ identically (distinct residues $0 \not\equiv 1 \pmod 3$). $\square$

**Theorem 1 (Perfect Correctness).** *For every integer $n \ge 2$, every $DB \in \{0,1\}^n$, every $i \in [n]$, and every $r \in \mathbb{F}_2^m$, $\mathsf{Reconstruct}(n, i, st, a_0, a_1) = DB[i]$ with probability $1$.*

*Proof.* All three parties compute the exact same public $(m, W, \mathcal{C}(0)\dots\mathcal{C}(\lceil m/5\rceil), G, d, \mathcal{H}, \mathcal{L})$.
- If $d = 0$, Walsh inversion (Lemma 1 with $L = \{0\}$) returns $DB_{\mathrm{pad}}[x_i] = DB[i]$.
- If $d \ge 1$ and Case 1 holds ($v^* \in \mathcal{H}$, $y \in B_{v^*}$), Server 0 sent $DB_{\mathrm{pad}}[r \oplus y] = DB_{\mathrm{pad}}[x_i] = DB[i]$ at position $\mathsf{ext}_{v^*}(y)$ of the heavy slice for $v^*$.
- If $d \ge 1$ and Case 2 holds ($v^* \in \mathcal{L}$, $y \in B_{v^*}$), Lemma 3 ensures $\mathsf{RecoverLight}(v^*, y) = DB_{\mathrm{pad}}[r \oplus y] = DB[i]$.
- If $d \ge 1$ and Case 3 holds ($y * c(v) \neq 0$ for all $v \neq 0$), Lemmas 1 and 2 give $\Sigma \equiv DB_{\mathrm{pad}}[x_i] + \sum_{v \neq 0} DB_{\mathrm{pad}}[r \oplus x_v] \pmod 3$. Heavy terms are read directly from Server 0's heavy slices; light terms are recovered verbatim by Lemma 3 with exact stream-cursor synchronization because both Server 1 and Client iterate over $v \in \mathcal{L}$ and $u \in \mathcal{T}_b(x_v^*)$ in the identical deterministic order. Subtracting $\mathrm{punc}$ from $\Sigma$ mod 3 yields $DB_{\mathrm{pad}}[x_i] = DB[i]$. $\square$

---

## 5. Perfect One-Server View Privacy

**Theorem 2 (Perfect One-Server View Indistinguishability).** *Fix any $n \ge 2$, any $DB \in \{0,1\}^n$, any two indices $i, i' \in [n]$, and either server $j \in \{0, 1\}$. Then $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$.*

*Proof.* $\mathsf{Preprocess}$ is a deterministic function of $(n, DB)$ independent of all future queries, so the persistent state $D'_j$ is fixed identically for $i$ and $i'$. Neither server uses local randomness, there is no inter-server communication, and the client is stateless between requests.
- For **Server 0**, its received query is $q_0 = r \sim \mathrm{Unif}(\mathbb{F}_2^m)$, whose distribution is manifestly independent of $i$.
- For **Server 1**, its received query is $q_1 = y = x_i \oplus r$. Because $r \mapsto x_i \oplus r$ is a bijection on $\mathbb{F}_2^m$, $q_1 \sim \mathrm{Unif}(\mathbb{F}_2^m)$ for every fixed $i \in [n]$, so the distribution of $q_1$ is identical for $i$ and $i'$.

For each server $j \in \{0, 1\}$, its entire view—consisting of $D'_j$, $q_j$, all persistent and transient memory addresses and read/written bit values, all intermediate computations, the 2-bit mode header (for Server 1), the exact reply length, and the outgoing reply $a_j$—is a deterministic function of $(n, D'_j, q_j)$. Since $(n, D'_j, q_j)$ has the exact same distribution under $i$ and $i'$, the complete view $\mathsf{View}_j(DB, i)$ is identically distributed to $\mathsf{View}_j(DB, i')$. $\square$

---

## 6. Coprime 16/81-Slope Hypergeometric Tail Bound and Exact Rational Certificate

**Lemma 4 (Coprime 16/81-Slope Generating-Function Tail Bound).** *For every integer $m \ge 1$, every $x^* \in \mathbb{F}_2^m$ of weight $s = |x^*| \in \{0, \dots, m\}$, every $b \in \{0, \dots, m\}$, every integer $D \ge 0$, and every $t \in (0, 1)$, let*
$$k_{\mathrm{lo}} := \left\lfloor \frac{32 b + 81 s - 16 m - 81 D}{162} \right\rfloor, \qquad k_{\mathrm{hi}} := k_{\mathrm{lo}} + D, \qquad M_1 := t^{-65} + t^{65}, \qquad M_2 := t^{-16} + t^{16}.$$
*Then $M_1 > M_2 > 2$, and the tail set $\mathcal{T}_b(x^*) := \{ u \in \mathbb{F}_2^m : |u| = b,\; \langle u, x^* \rangle_{\mathbb{Z}} \notin [k_{\mathrm{lo}}, k_{\mathrm{hi}}] \}$ satisfies*
$$|\mathcal{T}_b(x^*)| \le 2 \cdot t^{81 D} M_1^s M_2^{m - s}.$$

*Proof.* First, $M_1 - M_2 = (t^{-65} - t^{-16})(1 - t^{81}) > 0$ since $0 < t < 1 \implies t^{-65} > t^{-16}$ and $t^{81} < 1$, and $M_2 = (t^{-8} - t^8)^2 + 2 > 2$. Partition $\mathcal{T}_b(x^*) = \mathcal{T}_b^{\mathrm{L}} \sqcup \mathcal{T}_b^{\mathrm{R}}$ into the left tail ($k \le k_{\mathrm{lo}} - 1$) and right tail ($k \ge k_{\mathrm{lo}} + D + 1$), writing $k := \langle u, x^* \rangle_{\mathbb{Z}} \in \{0, \dots, s\}$ and $q := b - k = |u|_{\overline{\mathrm{supp}(x^*)}}| \in \{0, \dots, m - s\}$. Observe the exact linear identity
$$65(s - 2k) + 16\big(2q - (m - s)\big) = 65 s - 130 k + 32(b - k) - 16 m + 16 s = 81 s + 32 b - 16 m - 162 k.$$
- **Left tail ($k \le k_{\mathrm{lo}} - 1$):** Since $k < k_{\mathrm{lo}} \le \frac{32 b + 81 s - 16 m - 81 D}{162}$, the identity gives $65(s - 2k) + 16(2q - (m - s)) > 81 D$. Because $t \in (0, 1)$, raising $t^{-1} > 1$ to both sides yields
  $$1 < t^{81 D} \cdot (t^{65})^k (t^{-65})^{s - k} \cdot (t^{-16})^q (t^{16})^{(m - s) - q}.$$
  Summing this strictly positive upper bound over all $u \in \mathbb{F}_2^m$ (dropping the $|u| = b$ constraint) gives
  $$|\mathcal{T}_b^{\mathrm{L}}| \le t^{81 D} \sum_{k=0}^s \binom{s}{k} (t^{65})^k (t^{-65})^{s - k} \sum_{q=0}^{m - s} \binom{m - s}{q} (t^{-16})^q (t^{16})^{(m - s) - q} = t^{81 D} M_1^s M_2^{m - s}.$$
- **Right tail ($k \ge k_{\mathrm{lo}} + D + 1$):** Since $k_{\mathrm{lo}} > \frac{32 b + 81 s - 16 m - 81 D}{162} - 1$, we have $k > \frac{32 b + 81 s - 16 m + 81 D}{162}$, so $65(2k - s) + 16((m - s) - 2q) = 162 k - 81 s - 32 b + 16 m > 81 D$. Hence
  $$1 < t^{81 D} \cdot (t^{-65})^k (t^{65})^{s - k} \cdot (t^{16})^q (t^{-16})^{(m - s) - q},$$
  and summing over all $u \in \mathbb{F}_2^m$ again gives $|\mathcal{T}_b^{\mathrm{R}}| \le t^{81 D} M_1^s M_2^{m - s}$.

Adding both bounds yields $|\mathcal{T}_b(x^*)| \le 2 t^{81 D} M_1^s M_2^{m - s}$. $\square$

### Exact Rational Certificate (Zero Floating-Point Arithmetic)

We certify all numerical inequalities using two elementary, unconditional exact-rational tools:
1. **`artanh` bracket:** For any rational $r > 1$, let $z := (r - 1)/(r + 1) \in (0, 1)$. Then $\ln r = 2 \sum_{j=0}^\infty \frac{z^{2j+1}}{2j+1}$, so for any integer $K \ge 1$,
   $$L_K(r) := 2 \sum_{j=0}^{K-1} \frac{z^{2j+1}}{2j+1} < \ln r < L_K(r) + \frac{2 z^{2K+1}}{(2K+1)(1 - z^2)} =: U_K(r),$$
   since $\frac{z^{2j+1}}{2j+1} \le \frac{z^{2K+1}}{2K+1} z^{2(j-K)}$ for all $j \ge K$.
2. **Truncated exponential bound:** For any rational $x > 0$ and integer $k \ge 1$, $e^x = \sum_{j=0}^\infty \frac{x^j}{j!} > \sum_{j=0}^k \frac{x^j}{j!}$, hence $e^{-x} < \big(\sum_{j=0}^k \frac{x^j}{j!}\big)^{-1}$.

Define the fixed exact auxiliary rationals:
$$u_{130} := \frac{4797021657}{2 \cdot 10^{11}}, \quad u_{32} := \frac{99805947757}{25 \cdot 10^{10}}, \quad \hat{C} := \frac{1000805301999}{10^{12}}, \quad \hat{V} := \frac{1005988476503}{10^{12}},$$
$$\hat{R} := \frac{748689549497}{2 \cdot 10^{11}}, \quad \hat{S} := \frac{2041499323651}{10^{12}},$$
and the three exact rational averages:
$$A_1 := \frac{u_1 + 2}{2} = \frac{317}{200}, \qquad A_2 := \frac{\hat{V} + (1 + v_2)\hat{C}}{2} = \frac{89082524480559151}{625 \cdot 10^{14}}, \qquad A_3 := \frac{\hat{R} + \hat{S}}{2} = \frac{180779595973}{625 \cdot 10^8}.$$

**Lemma 5 (Exact Rational Certificate).** *Let $B_1 := u_1^{-\tau} A_1$, $B_2 := v_2^{-\rho_0} A_2$, and $B_3 := \hat{T}_1^{\rho_0} A_3$. Then the following inequalities hold strictly:*
1. *$C_{\mathrm{cov}} > 1$, $t^{81} < \hat{T}_1 < 1$, $2 / \hat{T}_1 < 21$, $M_1 < \hat{M}_1$, and $M_2 < \hat{M}_2$ (at $t = 971713/1000000$).*
2. *$C_{\mathrm{cov}} < \hat{C}$, $v_2^{-7/200} < \hat{V}$, $\hat{M}_1^{323/673} \hat{M}_2^{350/673} < \hat{R}$, and $\hat{M}_2 \hat{T}_1^{7/200} < \hat{S}$.*
3. *$B_1 < 2^{\gamma_0}$, $B_2 < 2^{\gamma_0}$, and $B_3 < 2^{\gamma_0}$.*

*Proof.* First, $2 / \hat{T}_1 = 2000000000000 / 97854104957 < 21$ since $21 \cdot 97854104957 = 2054936204097 > 2000000000000$.

Next, evaluating $L_K(r)$ and $U_K(r)$ in exact rational arithmetic at scale $10^{14}$ produces the 18 strict integer brackets $\ell(r) < 10^{14} \ln r < u(r)$ in Table 1:

| Symbol | Exact Rational $r > 1$ | $K$ | Lower $\ell(r)$ | Upper $u(r)$ |
|---|---|---:|---:|---:|
| $2$ | $2/1$ | $13$ | $69314718055993$ | $69314718055995$ |
| $1/t$ | $1000000/971713$ | $3$ | $2869478561140$ | $2869478561144$ |
| $1+u_{130}$ | $204797021657/200000000000$ | $3$ | $2370198382113$ | $2370198382115$ |
| $1+u_{32}$ | $349805947757/250000000000$ | $8$ | $33591764788529$ | $33591764788531$ |
| $8/\hat{M}_1$ | $8000000000/6611847057$ | $6$ | $19057849311380$ | $19057849311382$ |
| $\hat{M}_2/2$ | $110725838557/100000000000$ | $5$ | $10188703712281$ | $10188703712282$ |
| $1/(8\hat{T}_1)$ | $125000000000/97854104957$ | $7$ | $24483609281230$ | $24483609281231$ |
| $673/646$ | $673/646$ | $4$ | $4094582586212$ | $4094582586213$ |
| $700/673$ | $700/673$ | $4$ | $3933500539867$ | $3933500539868$ |
| $\hat{C}$ | $1000805301999/1000000000000$ | $2$ | $80497791732$ | $80497791733$ |
| $1/v_2$ | $31250/26349$ | $6$ | $17058905257931$ | $17058905257933$ |
| $\hat{V}$ | $1005988476503/1000000000000$ | $3$ | $597061684355$ | $597061684356$ |
| $4/\hat{R}$ | $800000000000/748689549497$ | $4$ | $6628731672690$ | $6628731672692$ |
| $\hat{S}/2$ | $2041499323651/2000000000000$ | $3$ | $2053731991746$ | $2053731991747$ |
| $u_1$ | $117/100$ | $6$ | $15700374880966$ | $15700374880967$ |
| $A_1$ | $317/200$ | $10$ | $46058440732924$ | $46058440732925$ |
| $A_2$ | $89082524480559151/62500000000000000$ | $8$ | $35439662472165$ | $35439662472168$ |
| $4/A_3$ | $250000000000/180779595973$ | $8$ | $32418233040431$ | $32418233040432$ |

Using $\ln(2^p q^{\pm 1}) = p \ln 2 \pm \ln q$, Table 1 immediately implies the six derived scale-$10^{14}$ brackets:
- $10^{14} \ln \hat{M}_1 \in (3\ell(2) - u(8/\hat{M}_1), \; 3u(2) - \ell(8/\hat{M}_1)) = (188886304856597, \; 188886304856605)$,
- $10^{14} \ln \hat{M}_2 \in (\ell(2) + \ell(\hat{M}_2/2), \; u(2) + u(\hat{M}_2/2)) = (79503421768274, \; 79503421768277)$,
- $10^{14} \ln(1/\hat{T}_1) \in (3\ell(2) + \ell(1/(8\hat{T}_1)), \; 3u(2) + u(1/(8\hat{T}_1))) = (232427763449209, \; 232427763449216)$,
- $10^{14} \ln \hat{R} \in (2\ell(2) - u(4/\hat{R}), \; 2u(2) - \ell(4/\hat{R})) = (132000704439294, \; 132000704439300)$,
- $10^{14} \ln \hat{S} \in (\ell(2) + \ell(\hat{S}/2), \; u(2) + u(\hat{S}/2)) = (71368450047739, \; 71368450047742)$,
- $10^{14} \ln A_3 \in (2\ell(2) - u(4/A_3), \; 2u(2) - \ell(4/A_3)) = (106211203071554, \; 106211203071559)$.

**Part 1 ($C_{\mathrm{cov}} > 1$ and truncated-exponential bounds for $M_1, M_2, \hat{T}_1$):** From rows 8–9 of Table 1, $673 \cdot 10^{14} \ln C_{\mathrm{cov}} > 350 \ell(700/673) - 323 u(673/646) = 54175013606651 > 0$, so $C_{\mathrm{cov}} > 1$. From row 2, $130 \ln(1/t) > x_{130} := 130 \cdot 2869478561140 / 10^{14}$ and $32 \ln(1/t) > x_{32} := 32 \cdot 2869478561140 / 10^{14}$. Exact rational evaluation of the truncated exponential series yields
$$t^{130} = e^{-130\ln(1/t)} < \left(\sum_{j=0}^{26} \frac{x_{130}^j}{j!}\right)^{-1} < u_{130}, \qquad t^{32} = e^{-32\ln(1/t)} < \left(\sum_{j=0}^{18} \frac{x_{32}^j}{j!}\right)^{-1} < u_{32}.$$
Hence $\ln M_1 = 65 \ln(1/t) + \ln(1 + t^{130}) < 65 \ln(1/t) + \ln(1 + u_{130})$ and $\ln M_2 = 16 \ln(1/t) + \ln(1 + t^{32}) < 16 \ln(1/t) + \ln(1 + u_{32})$. At scale $10^{14}$:
- $10^{14} \ln M_1 < 65 u(1/t) + u(1+u_{130}) = 188886304856475 < 188886304856597 < 10^{14}\ln \hat{M}_1$ (margin $122$), so $M_1 < \hat{M}_1$.
- $10^{14} \ln M_2 < 16 u(1/t) + u(1+u_{32}) = 79503421766835 < 79503421768274 < 10^{14}\ln \hat{M}_2$ (margin $1439$), so $M_2 < \hat{M}_2$.
- $10^{14} \ln(1/\hat{T}_1) < 232427763449216 < 232427763452340 = 81 \ell(1/t) < 10^{14} \ln(1/t^{81})$ (margin $3124$), so $t^{81} < \hat{T}_1$.

**Part 2 (Four auxiliary sub-checks):** Clearing denominators at scale $10^{14}$:
- $673 \cdot 10^{14} \ln C_{\mathrm{cov}} < 350 u(700/673) - 323 \ell(673/646) = 54175013607324 < 54175013835636 = 673 \ell(\hat{C}) < 673 \cdot 10^{14} \ln \hat{C}$ (margin $228312$), so $C_{\mathrm{cov}} < \hat{C}$.
- $200 \cdot 10^{14} \ln(v_2^{-7/200}) < 7 u(1/v_2) = 119412336805531 < 119412336871000 = 200 \ell(\hat{V}) < 200 \cdot 10^{14} \ln \hat{V}$ (margin $65469$), so $v_2^{-7/200} < \hat{V}$.
- $673 \cdot 10^{14} \ln(\hat{M}_1^{323/673}\hat{M}_2^{350/673}) < 323 \cdot 188886304856605 + 350 \cdot 79503421768277 = 88836474087580365 < 88836474087644862 = 673 \cdot 132000704439294 < 673 \cdot 10^{14}\ln\hat{R}$ (margin $64497$), so $\hat{M}_1^{323/673}\hat{M}_2^{350/673} < \hat{R}$.
- $200 \cdot 10^{14} \ln(\hat{M}_2 \hat{T}_1^{7/200}) < 200 \cdot 79503421768277 - 7 \cdot 232427763449209 = 14273690009510937 < 14273690009547800 = 200 \cdot 71368450047739 < 200 \cdot 10^{14}\ln\hat{S}$ (margin $36863$), so $\hat{M}_2 \hat{T}_1^{7/200} < \hat{S}$.

**Part 3 (Main exponent bounds at scale $10^{25} = 10^{11} \cdot 10^{14}$):** First,
$$10^{25} \gamma_0 \ln 2 > 58109936576 \cdot \ell(2) = 4027873870017075246699968 =: \mathrm{RHS}.$$
Using $\tau = 369/1000$ and $\rho_0 = 28366862640 / 10^{11}$:
- $10^{25} \ln B_1 < 10^{11} u(A_1) - 369 \cdot 10^8 \ell(u_1) = 4026500240184854600000000 < \mathrm{RHS}$ (margin $1373629832220646699968 > 0$).
- $10^{25} \ln B_2 < 28366862640 \cdot u(1/v_2) + 10^{11} u(A_2) = 4027873869457359181323120 < \mathrm{RHS}$ (margin $559716065376848 > 0$).
- $10^{25} \ln B_3 < 10^{11} \cdot 106211203071559 - 28366862640 \cdot 232427763449209 = 4027873867669775680348240 < \mathrm{RHS}$ (margin $2347299566351728 > 0$).

Hence $\ln B_1, \ln B_2, \ln B_3 < \gamma_0 \ln 2$, i.e., $B_1, B_2, B_3 < 2^{\gamma_0}$. $\square$

---

## 7. Potential Bound and Guard Activation

**Lemma 6 (Expected Potential Bound).** *For every integer $m \ge 1$ with $\tilde{d} = \lfloor \delta_0 m \rfloor \ge 1$, the deterministic code $G$ satisfies*
$$\Phi(G) \le \mathbb{E}_{G_{\mathrm{rand}}}[\Phi(G_{\mathrm{rand}})] < 3150 (m + 1)^{10} 2^{\alpha_0 m}.$$

*Proof.* For each nonzero $v \in \mathbb{F}_2^{\tilde{d}} \setminus \{0\}$, $|c(v)| \sim \mathrm{Bin}(m, 1/2)$, so $\mathbb{E}[\Phi(G_{\mathrm{rand}})] = (2^{\tilde{d}} - 1) \cdot 2^{-m} \sum_{w=0}^m \binom{m}{w} F(m, w)$. Split the weighted sum $Z := 2^{-m} \sum_{w=0}^m \binom{m}{w} F(m, w)$ into four parts:
1. **$w = 0$:** $2^{-m} \binom{m}{0} F(m, 0) = 2^{-m} \cdot 2^m = 1$.
2. **Heavy weights ($w \ge \max(1, W)$):** Since $u_1 > 1$ and $W = \lfloor \tau m \rfloor > \tau m - 1$, every $w \ge W$ satisfies $1 \le u_1^{w - W} < u_1 \cdot u_1^{w - \tau m}$. Extending the sum to all $0 \le w \le m$:
   $$2^{-m} \sum_{w = \max(1, W)}^m \binom{m}{w} 2^{m - w} < u_1 \cdot u_1^{-\tau m} \sum_{w=0}^m \binom{m}{w} u_1^w 2^{-w} = u_1 \left(u_1^{-\tau} \frac{u_1 + 2}{2}\right)^m = u_1 B_1^m.$$
3. **Light covering-ball term ($1 \le w < W$):** By Proposition 1 and Lemma 5, $K(m, w) \le 3125(m+1)^{10} \hat{C}^{m - w}$. Since $v_2 \in (0, 1)$, $\sum_{j=0}^{D(w)} \binom{m-w}{j} \le v_2^{-D(w)} \sum_{j=0}^{m-w} \binom{m-w}{j} v_2^j = v_2^{-D(w)} (1 + v_2)^{m-w}$. Because $D(w) \le \rho_0 m + \frac{7}{200} w$ and $v_2 < 1$, $v_2^{-D(w)} \le v_2^{-\rho_0 m} (v_2^{-7/200})^w \le v_2^{-\rho_0 m} \hat{V}^w$ with zero floor loss. Extending to all $0 \le w \le m$ yields
   $$2^{-m} \sum_{w=1}^{W-1} \binom{m}{w} K(m, w) \sum_{j=0}^{D(w)} \binom{m-w}{j} \le 3125(m+1)^{10} v_2^{-\rho_0 m} \sum_{w=0}^m \binom{m}{w} 2^{-m} \hat{V}^w \big((1+v_2)\hat{C}\big)^{m-w} = 3125(m+1)^{10} B_2^m.$$
4. **Light tail-cap term ($1 \le w < W$):** Using $\lceil x \rceil < 1 + x$, $s_{\max}(m, w) \le \frac{323}{673}(m - w)$, $\hat{M}_1 > \hat{M}_2 > 1$, and $D(w) > \rho_0 m + \frac{7}{200} w - 1$ (with $\hat{T}_1 \in (0, 1)$ and $2 / \hat{T}_1 < 21$ from Lemma 5):
   $$T_{\mathrm{cap}}(m, w) < 1 + \frac{2}{\hat{T}_1} \cdot \hat{T}_1^{\rho_0 m} \cdot (\hat{T}_1^{7/200})^w \cdot (\hat{M}_1^{323/673} \hat{M}_2^{350/673})^{m - w} \hat{M}_2^w < 1 + 21 \hat{T}_1^{\rho_0 m} \hat{R}^{m - w} \hat{S}^w.$$
   Extending to all $0 \le w \le m$ yields
   $$2^{-m} \sum_{w=1}^{W-1} \binom{m}{w} T_{\mathrm{cap}}(m, w) < 1 + 21 \hat{T}_1^{\rho_0 m} \sum_{w=0}^m \binom{m}{w} 2^{-m} \hat{R}^{m - w} \hat{S}^w = 1 + 21 B_3^m.$$

Combining all four parts with $B_1, B_2, B_3 < 2^{\gamma_0}$ (Lemma 5), $1 \le 2^{\gamma_0 m}$, and $2 + u_1 + 21 + 3125(m+1)^{10} \le 3150(m+1)^{10}$ gives
$$\Phi(G) < 2^{\tilde{d}} \cdot 3150(m+1)^{10} 2^{\gamma_0 m} \le 3150(m+1)^{10} 2^{(\delta_0 + \gamma_0) m} = 3150(m+1)^{10} 2^{\alpha_0 m}. \qquad \square$$

**Corollary 1 (Guard Activation).** *For every integer $m \ge 600$ (i.e., every $n > 2^{599}$), $\tilde{d} = \lfloor \delta_0 m \rfloor \ge 125 \ge 1$, the guard activates with $d = \tilde{d}$, and $\Phi(G) < 3150(m+1)^{10} 2^{\alpha_0 m} < 2^m$.*

*Proof.* Since $\delta_0 = 20945031712 / 10^{11} > 1/5$, for $m \ge 600$ we have $\tilde{d} \ge \lfloor 600/5 \rfloor = 120$ (in fact $\lfloor 600 \delta_0 \rfloor = 125$) and $2^{(1 - \alpha_0) m} = 2^{\delta_0 m} > 2^{m/5}$. We prove $3150(m+1)^{10} < 2^{m/5}$ for all $m \ge 600$ by induction:
- **Base case ($m = 600$):** Exact integer comparison gives $3150 \cdot 601^{10} = 19366684332185555700099048903150 < 1329227995784915872903807060280344576 = 2^{120}$.
- **Inductive step ($m \to m + 1$, $m \ge 600$):** The ratio of consecutive LHS values is $\left(\frac{m+2}{m+1}\right)^{10} \le \left(\frac{602}{601}\right)^{10}$. Raising to the fifth power gives $(602/601)^{50} < 1.09 < 2$ (verified in integers: $602^{50} < 2 \cdot 601^{50}$), so $\left(\frac{m+2}{m+1}\right)^{10} < 2^{1/5}$, preserving the strict inequality for all $m \ge 600$. $\square$

---

## 8. Uniform Bit-RAM Resource Accounting and Joint Bounds

We charge every operation on a uniform bit-addressed RAM with explicit binary addresses. Single-bit Boolean operations and single-bit reads/writes cost $1$; $b$-bit integer addition/subtraction/comparison costs $O(b)$ bit operations; $b$-bit integer multiplication/division costs $O(b^2)$ bit operations; reading/writing a $b$-bit value in a table of size $M$ using $\lceil \log_2 M \rceil$-bit addresses costs $O(b \log M)$ bit operations (conservatively charging full address-width indexing on every bit access).

**Lemma 7 (Elementary Absorption of Polynomial Factors).** *For every fixed integer $c \ge 1$, $(m + 1)^c 2^{\alpha_0 m} = O(n^\alpha)$, where $\alpha - \alpha_0 = 2 \cdot 10^{-11} > 0$.*

*Proof.* Put $\varepsilon := (\alpha - \alpha_0) \ln 2 = 2 \cdot 10^{-11} \ln 2 > 0$. By the Taylor series of the exponential, $2^{(\alpha - \alpha_0) m} = e^{\varepsilon m} > \frac{(\varepsilon m)^c}{c!}$ for all $m \ge 1$, so $(m + 1)^c \le 2^c m^c < \frac{2^c c!}{\varepsilon^c} 2^{(\alpha - \alpha_0) m}$. Since $m = \lceil \log_2 n \rceil < \log_2 n + 1$, we have $2^{\alpha m} < 2^\alpha n^\alpha$, hence $(m + 1)^c 2^{\alpha_0 m} < \frac{2^{c + \alpha} c!}{\varepsilon^c} n^\alpha = O(n^\alpha)$. $\square$

**Theorem 3 (Joint Worst-Case Bounds for $T, S, C, P, U, L$).** *For the single uniform protocol and parameter choice of Sections 1–3, all six resource bounds hold simultaneously in the worst case over all $DB \in \{0,1\}^n$, all $i \in [n]$, and all client randomness branches $r \in \mathbb{F}_2^m$:*

1. **Storage $S(n) = O(n \log_2 n)$:** Server 0 stores $DB_{\mathrm{pad}}$ ($2^m$ bits) and $DB_0, \dots, DB_m$ ($2(m+1)2^m$ bits), so $|D'_0| = (2m + 3) 2^m$ bits. Server 1 stores $W$ ($2 \cdot 2^m$ bits), so $|D'_1| = 2 \cdot 2^m$ bits. Thus
   $$S(n) = \max(|D'_0|, |D'_1|) = (2m + 3)2^m < 2(2\log_2 n + 5) n = O(n \log_2 n),$$
   and total persistent storage across both servers is $|D'_0| + |D'_1| = (2m + 5)2^m = O(n \log_2 n)$ bits. This satisfies the $O(n \log^2 n)$ admission cap.

2. **Preprocessing $P(n) = O(n (\log_2 n)^3)$:** Padding $DB$ takes $O(m 2^m)$ bit ops. One in-place $m$-stage $\mathbb{F}_3$ butterfly performs $m$ stages of $2^{m-1}$ 2-bit butterflies, each taking $O(m)$ bit ops for explicit $m$-bit address generation, bit reads/writes, and $\mathbb{F}_3$ arithmetic, totaling $O(m^2 2^m)$ bit ops. Computing $W$ takes one butterfly. For each $b = 0, \dots, m$, masking $W \to W_b$ computes $|u|$ for every $u \in \{0, \dots, 2^m - 1\}$ in $O(m)$ bit ops (or $O(1)$ amortized via Gray/counter popcount, conservatively charged $O(m^2)$ per entry with explicit $m$-bit addressing) for $O(m^2 2^m)$ bit ops, followed by one butterfly ($O(m^2 2^m)$ bit ops). Across all $m + 1$ tables plus $W$ and copying $DB_{\mathrm{pad}}$:
   $$P(n) = O\big((m + 2) m^2 2^m\big) = O(m^3 2^m) = O\big(n (\log_2 n)^3\big),$$
   well inside the $O(n^3 \mathrm{polylog}\,n)$ admission cap. Transient setup memory is $O(2^m)$ bits and is discarded before the online phase.

3. **Data-memory bit probes $T(n) = O(n^{7905496829/10000000000})$:** For $m \ge 600$, Corollary 1 gives $d = \tilde{d} = \lfloor \delta_0 m \rfloor$ and $\Phi(G) < 3150(m+1)^{10} 2^{\alpha_0 m}$.
   - **Server 0 probes:** For each $v \in \mathcal{H}$, $2^{m - |c(v)|} = F(m, |c(v)|)$ bit probes. For each $v \in \mathcal{L}$, $2(m + 1) K(m, |c(v)|) \sum_{j=0}^{D(|c(v)|)} \binom{m - |c(v)|}{j} \le 2(m + 1) F(m, |c(v)|)$ bit probes. Summing over all $v \neq 0$:
     $$T_0(n) \le 2(m + 1) \Phi(G) < 6300(m + 1)^{11} 2^{\alpha_0 m}.$$
   - **Server 1 probes:** In Case 1, $0$ probes. In Case 2, for the single $v^* \in \mathcal{L}$, Lemma 4 and Lemma 5 give $|\mathcal{T}_b(x^*)| \le T_{\mathrm{cap}}(m, |c(v^*)|) \le F(m, |c(v^*)|)$ per $b \in \{0, \dots, m\}$, so $T_1 \le 2(m + 1) \Phi(G)$. In Case 3, the flat section makes $2 \cdot 2^{m - d} \le 4 \cdot 2^{(1 - \delta_0) m} = 4 \cdot 2^{\alpha_0 m}$ bit probes (since $d > \delta_0 m - 1$), and the light-tail section makes at most $\sum_{v \in \mathcal{L}} 2(m + 1) T_{\mathrm{cap}}(m, |c(v)|) \le 2(m + 1) \Phi(G)$ bit probes. Thus across all branches:
     $$T(n) = T_0(n) + T_1(n) \le 4 \cdot 2^{\alpha_0 m} + 4(m + 1) \Phi(G) \le 12604(m + 1)^{11} 2^{\alpha_0 m} = O(n^\alpha)$$
     by Lemma 7. No constant-probe bound is claimed (`constant_probe_bound: null`).

4. **Communication $C(n) = O(n^{7905496829/10000000000})$:** Queries $(q_0, q_1)$ use $2m$ bits. Every bit emitted by Server 0 and every post-header bit emitted by Server 1 corresponds 1-to-1 with a persistent bit probe, plus the 2-bit Server 1 mode header. Thus
   $$C(n) = 2m + 2 + T(n) = O(n^\alpha),$$
   well inside the $O(n^{0.9}\mathrm{polylog}\,n)$ admission cap.

5. **Total online server bit operations $U(n) = O(n^{7905496829/10000000000})$ (scored Claim 4):** For $m \ge 600$, we charge every online step on both servers explicitly:
   - **Public parameter & Pascal table computation:** Computing $m, W, \tilde{d}$, Pascal's triangle up to row $2m$ (entries of $O(m)$ bits), and $T_{\mathrm{cap}}(m, w)$ for $1 \le w < W$ (exact integer powers of the three fixed rational constants $\hat{T}_1, \hat{M}_1, \hat{M}_2$, producing $O(m)$-bit numerators/denominators multiplied $O(m)$ times) takes $O(m^4)$ bit operations per server.
   - **Greedy covering codes $\mathcal{C}(0), \dots, \mathcal{C}(\lceil m/5 \rceil)$:** For each $\ell \le \lceil m/5 \rceil$, $|\{0,1\}^\ell| = 2^\ell \le 2 \cdot 2^{m/5}$. At most $2^\ell$ greedy rounds test $2^\ell$ candidate centers against $2^\ell$ elements, performing $O(\ell)$-bit XOR/popcount and $O(\ell)$-bit counter updates with $O(\ell)$-bit scratch addressing ($O(\ell^2)$ bit ops per pair), costing $O(m^2 2^{3m/5}) = O(m^2 2^{0.60 m})$ bit operations per server.
   - **Derandomized generator matrix $G$:** Building $E(j, w)$ for $0 \le j \le m, 0 \le w \le j$ uses $O(m^2)$ additions of $O(m)$-bit integers in an $O(m^3)$-bit table ($O(m^3 \log m) \le O(m^4)$ bit ops including table addressing). The $m$ stages loop over $2^{\tilde{d}}$ candidate columns and $2^{\tilde{d}} - 1$ nonzero $v$, each requiring an $O(m)$-bit inner product, $O(m)$-bit table lookup, and $O(m)$-bit accumulation ($O(m^2)$ bit ops including $O(m)$-bit transient addressing), totaling $O(m^3 2^{2\tilde{d}}) \le O(m^3 2^{2\delta_0 m})$ bit operations per server. Note $2\delta_0 = 0.41890063424 < 0.60 < \alpha_0$, so both setup stages are $O(m^3 2^{0.60 m}) = o(2^{\alpha_0 m})$.
   - **Server 0 online work:** Enumerating all $v \in \mathbb{F}_2^d \setminus \{0\}$ and computing $c(v), |c(v)|, S_v$ takes $O(m^2 2^d) = o(2^{\alpha_0 m})$ bit ops. For each heavy $v \in \mathcal{H}$, enumerating $z \in B_v$ by an $(m - |c(v)|)$-bit counter, forming the $m$-bit address $r \oplus z$, probing $DB_{\mathrm{pad}}$, and streaming to $a_0$ costs $O(m^2)$ bit ops per emitted bit. For each light $v \in \mathcal{L}$, enumerating all $K(m, |c(v)|)$ product centers (each in $O(m^2)$ bit ops), looping over $b = 0, \dots, m$, and advancing a deterministic combination iterator over $e \in B_v$ with $|e| \le D(|c(v)|)$ (at most $O(m^2)$ bit ops per emitted subset, plus $O(m)$ bit ops to form the $(m + \lceil \log_2(m+1) \rceil)$-bit address into $DB_b$ and read/emit 2 bits) costs $O(m^2)$ bit ops per emitted probe bit, plus $O(m^3 K(m, |c(v)|))$ loop overhead (bounded by $O(m^3) \cdot T_0(n)$). Hence Server 0's online bit work is $O(m^3 (2^{0.60 m} + T_0(n))) = O(m^{14} 2^{\alpha_0 m})$.
   - **Server 1 online work:** Testing $y * c(v) = 0$ for all $v \neq 0$ takes $O(m^2 2^d) = o(2^{\alpha_0 m})$ bit ops. In Case 3, forming $M_y$ and computing its RREF over $\mathbb{F}_2$ on an $O(m^2)$-bit scratch matrix takes $O(d m^2 \log m) = O(m^3 \log m) \le O(m^4)$ bit ops (including table addressing); enumerating all $2^{m-d}$ vectors $u \in L_y^\perp$ via incremental binary-counter XOR of basis vectors in increasing integer order, probing $W(u)$ (explicit $m$-bit address), and streaming 2 bits costs $O(m^2 2^{m - d}) = O(m^2 2^{\alpha_0 m})$ bit ops. For each light $v \in \mathcal{L}$ (or the single $v^*$ in Case 2): running $\mathsf{Fold}_5(v, x_v)$ checks at most $5 \cdot 2^{\lceil m/5 \rceil}$ centers at $O(m^2)$ bit ops per center ($O(m^2 2^{m/5})$ per $v$, totaling $O(m^2 2^{(\delta_0 + 1/5) m}) = O(m^2 2^{0.41 m}) = o(2^{\alpha_0 m})$ across all $v \in \mathcal{L}$). For each $(v, b)$, computing $k_{\mathrm{lo}}, k_{\mathrm{hi}}$ and initializing combination iterators takes $O(m^3)$ bit ops (totaling $O(m^4 2^{\delta_0 m}) = o(2^{\alpha_0 m})$ even when tails are empty); each emitted $u \in \mathcal{T}_b(x_v^*)$ is produced directly by the paired combination iterators on $X$ and $\overline{X}$ without scanning non-tail vectors, costing $O(m^2)$ bit ops per probe bit (including $m$-bit address indexing into $W$). Hence Server 1's online bit work is $O(m^4 2^{0.60 m} + m^2 T_1(n)) = O(m^{13} 2^{\alpha_0 m})$.
   - **Combined online server work:**
     $$U(n) = U_0(n) + U_1(n) = O\big(m^{14} 2^{\alpha_0 m}\big) = O\big(n^{7905496829/10000000000}\big)$$
     by Lemma 7, well inside the $O(n^{0.9}\mathrm{polylog}\,n)$ admission cap.

6. **Client bit operations $L(n) = O(n^{7905496829/10000000000})$:** Query generation draws $m$ uniform bits and XORs $x_i \oplus r$ in $O(m^2)$ bit ops. During reconstruction, recomputing $m, W$, Pascal's triangle (including mod-3 binomials up to row $2m$), $\mathcal{C}(0) \dots \mathcal{C}(\lceil m/5 \rceil)$, $G$, and exact $a_0$ stream offsets takes $O(m^3 2^{0.60 m})$ bit ops. In Case 1, direct cursor read takes $O(m^2)$ bit ops. In Case 3, RREF for $L_y^\perp$ and accumulating $\Sigma$ over $2^{m-d}$ streamed residues takes $O(m^2 2^{m-d})$ bit ops, and scanning heavy punctures takes $O(m^2 2^d)$ bit ops. For each light $v \in \mathcal{L}$ (or $v^*$ in Case 2): $\mathsf{Fold}_5$ takes $O(m^2 2^{m/5})$ bit ops; for each $b \in \{0, \dots, m\}$, computing $c_0, \dots, c_{\deg}$ and $\beta_0, \dots, \beta_{\deg}$ via the Chu–Vandermonde formulas takes $O(m^3)$ bit ops (total $O(m^4 2^{\delta_0 m})$); scanning Server 0's $(v, c_{\mathrm{idx}}, b)$ ball slice sequentially (testing $e \preceq x_v^*$ and $|e| \le \deg$ and accumulating $\beta_{|e|} \cdot DB_b[\cdot]$) takes $O(m^2)$ bit ops per entry of that slice (total $O(m^2 T_0(n))$); and scanning Server 1's streamed tail $\mathcal{T}_b(x_v^*)$ (evaluating $P_{b, s}(k) = \sum_{j=0}^{\deg} c_j \binom{k}{j} \bmod 3$ in $O(m^2)$ bit ops per $u$, or $O(1)$ lookup from a precomputed $(s+1)$-entry table of $P_{b, s}(0 \dots s)$ built in $O(m^3)$ bit ops per $(v, b)$) takes $O(m^2)$ bit ops per tail entry (total $O(m^2 T_1(n))$). Summing all terms yields
   $$L(n) = O\big(m^4 2^{0.60 m} + m^2 (T_0(n) + T_1(n))\big) = O\big(m^{13} 2^{\alpha_0 m}\big) = O\big(n^{7905496829/10000000000}\big)$$
   by Lemma 7, well inside the $O(n^{0.9}\mathrm{polylog}\,n)$ admission cap. $\square$

---

## 9. Summary Table of Jointly Declared Bounds and Admission Verification

| Claim | Resource | Declared Envelope (`bounds.json`) | Exact Growth Index | Admission Cap |
|---:|---|---|---:|---|
| 0 | $T(n)$ (data-memory bit probes) | $n^{7905496829/10000000000}$ | `7905496829/10000000000` | `constant_probe_bound: null` |
| 1 | $S(n)$ (max per-server storage) | $n \log_2 n$ (total $(2m+5)2^m$) | `1/1` | $(a, b) \le (1, 2)$ |
| 2 | $C(n)$ (total communication) | $n^{7905496829/10000000000}$ | `7905496829/10000000000` | $a \le 9/10$ |
| 3 | $P(n)$ (total preprocessing) | $n (\log_2 n)^3$ | `1/1` | $a \le 3$ |
| 4 | $U(n)$ (total online server work, **scored**) | $n^{7905496829/10000000000}$ | `7905496829/10000000000` | $a \le 9/10$ |
| 5 | $L(n)$ (total client work) | $n^{7905496829/10000000000}$ | `7905496829/10000000000` | $a \le 9/10$ |

Every expression is in the `pir-bounds-v0` grammar, every rational index matches $\max(0, a)$ identically, all six bounds hold jointly for the single uniform protocol and parameter choice above, and Claim 4 ($U$) supplies the exact rational objective score **`7905496829/10000000000`**.
