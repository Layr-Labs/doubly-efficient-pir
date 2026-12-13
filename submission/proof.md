# Antipodal Hybrid Punctured Affine Flats and Weight-Filtered Alman–Williams Rigidity over $\mathbb{F}_3$: Two-Server PIR with Server-Work Index $790871/1000000$

## 1. Main Theorem and Novelty

### Theorem 1 (Main Result)
There exists an explicit, uniform family of single-round, stateless-client, two-server PIR-with-preprocessing protocols $\Pi_n = (\mathsf{Preprocess}, \mathsf{Query}, \mathsf{Answer}_0, \mathsf{Answer}_1, \mathsf{Reconstruct})$ for every integer $n \ge 2$ and static database $DB \in \{0,1\}^n$ such that, without computational assumptions, private client hints, nonuniform advice, or online server-to-server communication:

1. **Perfect Correctness:** For every $n \ge 2$, $DB \in \{0,1\}^n$, and $i \in [n]$, $\Pr[\mathsf{Reconstruct}(n,i,st,a_0,a_1)=DB[i]]=1$ over the uniform client coins $r \in \mathbb{F}_2^m$ ($\mathsf{Preprocess}$, $\mathsf{Answer}_0$, $\mathsf{Answer}_1$, $\mathsf{Reconstruct}$ are deterministic).
2. **Perfect One-Server View Privacy:** For every $n \ge 2$, $DB \in \{0,1\}^n$, $i,i' \in [n]$, and $j \in \{0,1\}$, the complete view of server $j$ (persistent state, query, memory addresses/values read, intermediate computation, branch decisions, reply length, headers, outgoing reply) satisfies $\mathsf{View}_j(DB,i) \equiv \mathsf{View}_j(DB,i')$.
3. **Joint Deterministic Worst-Case Resource Bounds:** On every execution branch (worst case over $DB, i, r$), jointly for the same protocol and parameters under the bit-addressed RAM / bit-operation model:
   - $T(n) = O(n^{790871/1000000})$ (data-memory bit probes; index $790871/1000000$, `constant_probe_bound: null`),
   - $S(n) = (2m+3)2^m = O(n\log_2 n)$ (max per-server storage; total storage $(2m+5)2^m = O(n\log_2 n)$, index $1$),
   - $C(n) = O(n^{790871/1000000})$ (total communication including headers; index $790871/1000000$),
   - $P(n) = O(n(\log_2 n)^3)$ (total preprocessing bit ops across both servers; index $1$),
   - $U(n) = O(n^{790871/1000000})$ (**primary scored** total online server bit ops; index $790871/1000000$),
   - $L(n) = O(n^{790871/1000000})$ (total client bit ops; index $790871/1000000$).

In particular, $\alpha = 790871/1000000 = 0.790871 < 0.792441 < \frac{1}{2}\log_2(3) \approx 0.79248125 < H(1/4) \approx 0.811278 < 41/50 = 0.82$.

### Novelty Relative to Prior Constructions
- **Henzinger–Ragavan (EUROCRYPT 2026; ePrint 2025/2008):** Multilinear polynomial encoding of degree $\lfloor m/2 \rfloor$ over $\mathbb{F}_2$ with finite-difference Hamming balls gives $T(n), U(n) = n^{H(1/4)+o(1)} \approx n^{0.811278+o(1)}$ (and $O(n^{41/50})$ in the baseline).
- **Henzinger–Ragavan (arXiv:2611.11859, 2026):** Modular-form cone-delta functions achieve $n+1$ bits storage per server with $O(n^{0.82})$ probes.
- **Pure Punctured Affine Flats ($\frac{1}{2}\log_2 3$ barrier):** Asymmetric raw/Walsh–Hadamard encoding with a binary linear code $C = \{c(v): v \in \mathbb{F}_2^d\}$ sums the query-dependent flat $x^* \oplus L_y$ ($L_y = \{y*c(v)\}$) via $L_y^\perp$ in $2^{m-d}$ probes on Server 1, while Server 0 sends the full complementary cube $B_v = \{z : z \preceq \overline{c(v)}\}$ of size $2^{m-|c(v)|}$ for every $v \neq 0$. Since $\mathbb{E}[2^{m-|c|}] = (3/2)^m$, balancing $2^{m-d}$ against $(2^d-1)(3/2)^m$ hits the exact $\mathrm{BEC}(1/2)$ barrier $\frac{1}{2}\log_2(3) \approx 0.79248125$.
- **Basic Weight-Filtered Alman–Williams Hybrid ($0.792441$):** Replacing Server 0's full cube $B_v$ on light codewords ($|c(v)| < W$) by a single radius-$D$ weight-filtered $\mathbb{F}_3$ Hamming ball plus Server 1's universal hypergeometric tail (worst-case weight $s = |x_v| \le m/2$, tail cap $\approx 2^{H(1/2 - D/m)m}$) first broke $\frac{1}{2}\log_2(3)$ to $0.792441$, gaining $4.025 \times 10^{-5}$.
- **Our New Breakthrough — Antipodal Offset Folding + Rational-Slope Hypergeometric Tail Bounding ($0.790871$, 40$\times$ larger gain):**
  Every punctured offset $x_v \in B_v$ has support inside the $m - w$ free coordinates of $\overline{c(v)}$, so $x_v$ and its subcube complement $\overline{c(v)} \oplus x_v \in B_v$ satisfy $|x_v| + |\overline{c(v)} \oplus x_v| = m - w$.
  1. For each light codeword $v$, Server 0 transmits **two antipodal** radius-$D$ weight-filtered $\mathbb{F}_3$ Hamming balls inside $B_v$: one centered at $r$ and one centered at $r \oplus \overline{c(v)}$ (only a factor-$2$ overhead, zero exponent penalty!).
  2. Server 1 and Client deterministically fold $x_v$ to $x_v^* \in \{x_v, \overline{c(v)} \oplus x_v\}$ of Hamming weight $s^* = |x_v^*| \le \lfloor (m - w)/2 \rfloor$ (with matching base $r_v \in \{r, r \oplus \overline{c(v)}\}$ preserving $r_v \oplus x_v^* = r \oplus x_v$).
  3. Because $s^* \le (m - w)/2$ (around $0.32 m$ instead of $0.50 m$!), we introduce a **rational-slope window** $k_{\mathrm{lo}}(s, b) = \lfloor (2b + 5s - m - 5D)/10 \rfloor$ (slope $\eta = 1/5$ matched to $a_0 = 1, b_0 = 4, t = 5/8$) and prove a **4-line exact generating-function tail bound** that is monotonically increasing in $s$ and vanishes at the exact hypergeometric saddle point for $s^* = (m - w)/2$.
  4. This slashes the hypergeometric tail exponent dramatically, allowing the heavy/light cutoff to rise from $W \approx 0.3384m$ to $W \approx 0.3651m$ and the ball radius to shrink from $D \approx 0.3283m$ to $D \approx 0.30209m$, dropping the proved exponent from $0.792441$ to **$790871/1000000 = 0.790871$** (more than $0.00161$ below $\frac{1}{2}\log_2 3$) while preserving $O(n \log_2 n)$ storage and $O(n(\log_2 n)^3)$ preprocessing.

---

## 2. Notation, Parameters, and Deterministic Code Construction

### 2.1 Notation
For $n \ge 2$, set $m := \lceil \log_2 n \rceil \ge 1$ and $N := 2^m \in [n, 2n)$. Identify $x \in \mathbb{F}_2^m$ with $\sum_{j=0}^{m-1} x_j 2^j \in \{0,\dots,N-1\}$ via $\mathrm{bin}_m$. Zero-pad $DB \in \{0,1\}^n$ (1-based) to $DB_{\mathrm{pad}}[x] := DB[x+1]$ for $0 \le x < n$ and $0$ for $n \le x < N$. Write $x^* := \mathrm{bin}_m(i-1)$ for $i \in [n]$.

For $a,b \in \mathbb{F}_2^m$: $a \oplus b$ is bitwise XOR; $a * b$ is bitwise AND; $\bar{a} := \mathbf{1} \oplus a$; $\mathrm{supp}(a) := \{j : a_j=1\}$; $|a| := |\mathrm{supp}(a)|$; $a \preceq b$ means $\mathrm{supp}(a) \subseteq \mathrm{supp}(b)$; $\langle a,b\rangle_{\mathbb{Z}} := |a*b| \in \{0,\dots,m\}$; $\langle a,b\rangle := \langle a,b\rangle_{\mathbb{Z}} \bmod 2$. Note $(-1)^{\langle a,b\rangle} = (-1)^{\langle a,b\rangle_{\mathbb{Z}}} \in \{1, 2\} \subset \mathbb{F}_3$. Elements of $\mathbb{F}_3 = \{0,1,2\}$ use 2 bits (`00`$\mapsto 0$, `01`$\mapsto 1$, `10`$\mapsto 2$), with $O(1)$ bit ops per field op, $2 \equiv -1$, $2^{-1} \equiv -1$, and $(-2)^j \equiv 1 \pmod 3$. Identify $v \in \mathbb{F}_2^d$ with $\sum_{a=0}^{d-1} v_a 2^a \in \{0,\dots,2^d-1\}$ in canonical order.

### 2.2 Fixed Public Rational Parameters
$$\tau := \frac{3651}{10000},\quad \rho := \frac{30209}{100000},\quad \gamma_0 := \frac{581741}{1000000},\quad \delta_0 := \frac{1-\gamma_0}{2} = \frac{418259}{2000000},$$
$$\alpha_0 := \frac{1+\gamma_0}{2} = \frac{1581741}{2000000},\quad \alpha := \frac{790871}{1000000},\quad \varepsilon := \alpha - \alpha_0 = \frac{1}{2000000},$$
$$u_1 := \frac{23}{20},\quad v_2 := \frac{433}{500},\quad t := \frac{5}{8},\quad a_0 := 1,\quad b_0 := 4.$$
Define the exact positive rationals
$$M_1 := t^{-b_0} + t^{b_0} = \left(\frac{8}{5}\right)^4 + \left(\frac{5}{8}\right)^4 = \frac{17167841}{2560000}, \qquad M_2 := t^{-a_0} + t^{a_0} = \frac{8}{5} + \frac{5}{8} = \frac{89}{40}.$$
Notice $M_1 - M_2 = (t^{-4} - t^{-1})(1 - t^5) > 0$, so $M_1 > M_2 > 2$.

For any $n \ge 2$ ($m = \lceil \log_2 n \rceil$), every party deterministically computes:
$$W := \lfloor \tau m \rfloor,\qquad D := \lfloor \rho m \rfloor,\qquad \tilde{d} := \lfloor \delta_0 m \rfloor.$$
For every integer weight $w \in \{0, 1, \dots, m\}$, set $s_{\max}(m, w) := \lfloor (m - w)/2 \rfloor$ and define the exact positive integer **weight-indexed antipodal hypergeometric tail cap**:
$$T_{\mathrm{cap}}(m, w) := \left\lceil 2 \cdot t^{5 D} M_1^{s_{\max}(m, w)} M_2^{m - s_{\max}(m, w)} \right\rceil = \left\lceil \frac{2 \cdot 5^{5D} \cdot 17167841^{\lfloor(m-w)/2\rfloor} \cdot 89^{m - \lfloor(m-w)/2\rfloor}}{8^{5D} \cdot 2560000^{\lfloor(m-w)/2\rfloor} \cdot 40^{m - \lfloor(m-w)/2\rfloor}} \right\rceil.$$

### 2.3 Potential Function, Pascal DP, Uniform Guard, and Greedy Code
Define $F : \{0,\dots,m\} \to \mathbb{Z}_{>0}$ on the three disjoint, exhaustive branches covering $\{0, \dots, m\}$ for every $m \ge 1$:
$$F(w) := \begin{cases}
2^m + 2\sum_{t=0}^{D} \binom{m}{t} + T_{\mathrm{cap}}(m, 0), & w = 0, \\
2\sum_{t=0}^{\min(D, m-w)} \binom{m-w}{t} + T_{\mathrm{cap}}(m, w), & 1 \le w < W \text{ (light)}, \\
2^{m-w}, & \max(1, W) \le w \le m \text{ (heavy)}.
\end{cases}$$
Compute the exact integer Pascal DP table $E[r][a]$ ($0 \le r \le m$, $0 \le a \le m-r$) by
$$E[0][a] := F(a),\qquad E[r][a] := E[r-1][a] + E[r-1][a+1] = \sum_{x=0}^{r}\binom{r}{x}F(a+x).$$

**Uniform Dimension Guard:** Set $d := \tilde{d}$ if $\tilde{d} \ge 1$ and $(2^{\tilde{d}}-1)E[m][0] < 2^{2m}$; otherwise set $d := 0$ (fallback). Corollary 1 proves $d = \tilde{d} \ge 5$ for every $m \ge 25$ ($n > 2^{24}$).

**Greedy Code Construction (when $d \ge 1$):** Build $G \in \mathbb{F}_2^{m \times d}$ with rows $g_0,\dots,g_{m-1} \in \mathbb{F}_2^d$, codewords $c(v) = Gv \in \mathbb{F}_2^m$ ($c(v)_j = \langle g_j, v \rangle$), and potential $\Phi(G) := \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} F(|c(v)|)$. Set $\mathrm{wt}_0(v) := 0$ for $v \neq 0$. For $j = 0, \dots, m-1$:
1. For each $g \in \{0,\dots,2^d-1\}$, compute $\mathrm{Score}_j(g) := \sum_{v \neq 0} E[m-1-j][\mathrm{wt}_j(v) + \langle g, v\rangle]$.
2. Choose $g_j$ minimizing $\mathrm{Score}_j(g)$ (smallest canonical $g$ on ties), and set $\mathrm{wt}_{j+1}(v) := \mathrm{wt}_j(v) + \langle g_j, v\rangle$.

#### Proposition 1 (Conditional-Expectation Bound and Injectivity)
When $d = \tilde{d} \ge 1$, the constructed $G$ satisfies $\Phi(G) \le 2^{-m}(2^d - 1)E[m][0] < 2^m$ and $|c(v)| \ge 1$ for all $v \neq 0$.

*Proof.* Set $\Psi_j := 2^{-(m-j)}\sum_{v\neq 0} E[m-j][\mathrm{wt}_j(v)]$. For each fixed $v \neq 0$, as $g$ ranges uniformly over $\mathbb{F}_2^d$, $\langle g, v \rangle$ takes values $0$ and $1$ equally often, so
$$\frac{1}{2^d}\sum_{g \in \mathbb{F}_2^d} 2^{-(m-1-j)}\mathrm{Score}_j(g) = \sum_{v \neq 0} 2^{-(m-j)}\bigl(E[m-1-j][\mathrm{wt}_j(v)] + E[m-1-j][\mathrm{wt}_j(v)+1]\bigr) = \Psi_j.$$
Choosing $g_j = \arg\min_g \mathrm{Score}_j(g)$ guarantees $\Psi_{j+1} = 2^{-(m-1-j)}\mathrm{Score}_j(g_j) \le \Psi_j$. By induction, $\Phi(G) = \Psi_m \le \Psi_0 = 2^{-m}(2^d - 1)E[m][0] < 2^m$ by the guard. Since $F(w) > 0$ for all $w$ and $F(0) > 2^m$, no $v \neq 0$ can have $|c(v)| = 0$. $\square$

Call $v \neq 0$ **heavy** if $|c(v)| \ge \max(1, W)$ and **light** if $1 \le |c(v)| < W$. Define $B_v := \{z \in \mathbb{F}_2^m : z \preceq \overline{c(v)}\}$ ($|B_v| = 2^{m-|c(v)|}$).

---

## 3. Uniform Two-Server Protocol Specification

### 3.1 Canonical Bit-RAM Iterators, Antipodal Folding, and Subspace Basis
- **Canonical $k$-subsets:** Given sorted $S = (j_0 < \dots < j_{L-1}) \subseteq \{0,\dots,m-1\}$ and $0 \le k \le L$, enumerate all $\binom{L}{k}$ subsets in lexicographic order of index tuples $0 \le p_0 < \dots < p_{k-1} < L$ ($0 \in \mathbb{F}_2^m$ for $k=0$). Each step updates $(p_0,\dots,p_{k-1})$ and builds the $m$-bit vector in $O(m^2)$ bit ops.
- **Antipodal folding rule $\mathsf{Fold}(v, x_v) \to (f_v, x_v^*)$:** Given light $v$ (weight $w = |c(v)|$) and any $x_v \in B_v$:
  - If $|x_v| \le \lfloor (m - w)/2 \rfloor$, set $f_v := 0$ and $x_v^* := x_v$.
  - Otherwise ($|x_v| > \lfloor (m - w)/2 \rfloor$), set $f_v := 1$ and $x_v^* := \overline{c(v)} \oplus x_v \in B_v$.
  Since $x_v \preceq \overline{c(v)}$ and $|\overline{c(v)}| = m - w$, we have $|x_v| + |\overline{c(v)} \oplus x_v| = m - w$. Thus if $|x_v| \ge \lfloor (m-w)/2 \rfloor + 1$, then $|x_v^*| = (m - w) - |x_v| \le \lceil (m-w)/2 \rceil - 1 \le \lfloor (m-w)/2 \rfloor$. Hence in **both** cases,
  $$x_v^* \in B_v, \qquad |x_v^*| \le \left\lfloor \frac{m - w}{2} \right\rfloor = s_{\max}(m, w), \qquad \text{and} \qquad (r \oplus f_v \overline{c(v)}) \oplus x_v^* = r \oplus x_v.$$
- **Rational-slope window and tail set $\mathcal{T}_b(x)$:** For $x \in \mathbb{F}_2^m$ ($s = |x|$) and $b \in \{0,\dots,m\}$, set
  $$k_{\mathrm{lo}}(s, b) := \left\lfloor \frac{2b + 5s - m - 5D}{10} \right\rfloor,\qquad k_{\mathrm{hi}}(s, b) := k_{\mathrm{lo}}(s, b) + D,$$
  $$\mathcal{T}_b(x) := \bigl\{u \in \mathbb{F}_2^m : |u| = b,\; \langle u, x\rangle_{\mathbb{Z}} \notin [k_{\mathrm{lo}}(s,b),\, k_{\mathrm{hi}}(s,b)]\bigr\}.$$
  To enumerate $\mathcal{T}_b(x)$ in canonical order without scanning $\mathbb{F}_2^m$: let $S_1 = \mathrm{supp}(x)$ and $S_0 = \{0,\dots,m-1\}\setminus S_1$ (sorted). For $k = \max(0, b-(m-s)), \dots, \min(s, b)$ skipping $k \in [k_{\mathrm{lo}}(s,b), k_{\mathrm{hi}}(s,b)]$, iterate canonically over $k$-subsets $u_1$ of $S_1$ and $(b-k)$-subsets $u_2$ of $S_0$, emitting $u = u_1 \oplus u_2$. Every active $k$ satisfies $0 \le k \le s$ and $0 \le b-k \le m-s$, so every iteration emits a distinct $u \in \mathcal{T}_b(x)$ (zero empty loops).
- **Canonical basis of $L_y^\perp$:** For $y \in \mathbb{F}_2^m$, define $L_y := \{y * c(v) : v \in \mathbb{F}_2^d\}$ and $L_y^\perp := \{u : \langle u, z\rangle = 0\;\forall z \in L_y\}$. Form the $d \times m$ binary matrix $M_y$ with rows $y * c(e_0), \dots, y * c(e_{d-1})$ and compute its unique RREF over $\mathbb{F}_2$ (pivoting columns $0 \to m-1$). When $\mathrm{rank}(M_y) = d$, let $P = \{p_0 < \dots < p_{d-1}\}$ be the pivot columns and $F = \{f_0 < \dots < f_{m-d-1}\}$ be the free columns. For $t = 0,\dots,m-d-1$, define $u^{(t)} \in \mathbb{F}_2^m$ with bit $f_t = 1$, bits $f_{t'} = 0$ ($t' \neq t$), and bit $p_a = \mathrm{RREF}(M_y)_{a, f_t}$. Enumerate $L_y^\perp$ via $u(\beta) := \bigoplus_{t=0}^{m-d-1} \beta_t u^{(t)}$ for $\beta = 0,\dots,2^{m-d}-1$.

### 3.2 Protocol Algorithms

#### $\mathsf{Preprocess}(n, DB) \to (D'_0, D'_1)$ (Deterministic)
1. Compute $m = \lceil \log_2 n \rceil$, $N = 2^m$, and $DB_{\mathrm{pad}}[0\dots N-1]$.
2. Compute $W(u) := \sum_{x \in \mathbb{F}_2^m} (-1)^{\langle u,x\rangle} DB_{\mathrm{pad}}[x] \pmod 3$ ($u \in \mathbb{F}_2^m$) via the standard in-place $m$-stage $\mathbb{F}_3$ butterfly network (stride $h = 2^j$: $(A[x], A[x+h]) \leftarrow (A[x]+A[x+h], A[x]-A[x+h]) \bmod 3$).
3. **Server 1 state $D'_1$:** Flat bit array of $2N$ bits storing $W[0\dots N-1]$ (2 bits at offset $2u$).
4. **Server 0 state $D'_0$:** For each $b = 0,\dots,m$, build transient $M_b[u] := W(u)$ if $|u|=b$ else $0$, run the in-place $\mathbb{F}_3$ butterfly on $M_b$ to obtain
   $$DB_b[x] := \sum_{|u|=b} (-1)^{\langle u,x\rangle} W(u) \pmod 3 \qquad (x \in \mathbb{F}_2^m),$$
   and discard $M_b$ (and $W$ after $b=m$). Store $D'_0 = (DB_{\mathrm{pad}}, DB_0,\dots,DB_m)$ in $(2m+3)N$ bits: $DB_{\mathrm{pad}}[x]$ at offset $x$ (1 bit) and $DB_b[x]$ at offset $N + 2(bN + x)$ (2 bits). No code matrix $G$ or keys are stored persistently.

#### $\mathsf{Query}(n, i) \to (st, q_0, q_1)$ (Stateless Client)
Compute $m = \lceil \log_2 n \rceil$, $x^* = \mathrm{bin}_m(i-1)$; sample $r \sim \mathrm{Unif}(\mathbb{F}_2^m)$; set $y := x^* \oplus r$; output $st := (r,y)$, $q_0 := r$ ($m$ bits), $q_1 := y$ ($m$ bits).

#### $\mathsf{Answer}_0(n, D'_0, r) \to a_0$ (Deterministic)
1. Recompute $m, W, D, \tilde{d}, T_{\mathrm{cap}}(m, 0\dots m), F, E, d$, and (if $d \ge 1$) $G$ and all codewords $c(v)$ ($v=1,\dots,2^d-1$) in transient memory.
2. If $d = 0$, output $a_0 := \varepsilon$ ($0$ bits).
3. If $d \ge 1$: for $v = 1,\dots,2^d-1$ in canonical order, let $w = |c(v)|$ and $S_v = \{0,\dots,m-1\} \setminus \mathrm{supp}(c(v))$ (sorted):
   - **Heavy ($w \ge \max(1, W)$):** For $\ell = 0,\dots,2^{m-w}-1$, form $z \in B_v$ placing bit $a$ of $\ell$ at coordinate $S_v[a]$; read 1 bit $DB_{\mathrm{pad}}[r \oplus z]$ from $D'_0$ and append to $a_0$.
   - **Light ($1 \le w < W$):** For antipodal flip $f \in \{0, 1\}$, set base $r_{v,f} := r \oplus f \overline{c(v)}$. For $b = 0,\dots,m$ and $t = 0,\dots,\min(D, m-w)$, enumerate all $t$-subsets of $S_v$ canonically to form $z \in B_v$; read 2 bits $DB_b[r_{v,f} \oplus z]$ from $D'_0$ and append to $a_0$.

#### $\mathsf{Answer}_1(n, D'_1, y) \to a_1$ (Deterministic)
1. Recompute $m, W, D, \tilde{d}, T_{\mathrm{cap}}(m, 0\dots m), F, E, d$, and (if $d \ge 1$) $G$ and all $c(v)$ in transient memory.
2. If $d = 0$, read $W(0),\dots,W(N-1)$ (2 bits each) from $D'_1$ and output their $2N$-bit concatenation.
3. If $d \ge 1$, apply the first matching case:
   - **Case 1 (Heavy hit):** $\exists$ heavy $v$ with $y * c(v) = 0$. Output 2-bit header `00` ($0$ probes).
   - **Case 2 (Light hit):** $\exists$ light $v$ with $y * c(v) = 0$. Let $v^*$ be the smallest such $v$ in canonical order (so $y \in B_{v^*}$), compute $(f_{v^*}, y^*) := \mathsf{Fold}(v^*, y)$, and output 2-bit header `01`, followed for $b=0,\dots,m$ by 2-bit $W(u)$ for all $u \in \mathcal{T}_b(y^*)$ in canonical order.
   - **Case 3 (General):** $y * c(v) \neq 0$ for all $v \neq 0$ ($\dim L_y = d$). Output 2-bit header `10`, followed by: (i) 2-bit $W(u(\beta))$ for $\beta = 0,\dots,2^{m-d}-1$ via the canonical basis of $L_y^\perp$; (ii) for each light $v$ in canonical order, set $x_v := y * \overline{c(v)} \in B_v$, compute $(f_v, x_v^*) := \mathsf{Fold}(v, x_v)$, and for $b=0,\dots,m$ append 2-bit $W(u)$ for all $u \in \mathcal{T}_b(x_v^*)$ in canonical order.

#### $\mathsf{Reconstruct}(n, i, st=(r,y), a_0, a_1) \to \hat{b} \in \{0,1\}$ (Deterministic)
1. Recompute $m, W, D, \tilde{d}, T_{\mathrm{cap}}(m, 0\dots m), F, E, d$, and (if $d \ge 1$) $G$ and all $c(v)$. Precompute $\binom{a}{b} \bmod 3$ for $0 \le b \le a \le 2m$ via Pascal's recurrence mod $3$. Set $x^* := r \oplus y$.
2. If $d = 0$, output $(-1)^m \sum_{u=0}^{N-1} (-1)^{\langle u, x^*\rangle} W(u) \bmod 3 \in \{0,1\}$.
3. If $d \ge 1$, compute the deterministic starting bit offset $\mathrm{off}(v)$ of each block $v$ in $a_0$ from the exact integer binomials built in step 1: block $v$ has bit-length $2^{m-|c(v)|}$ if heavy and $2(m+1) L_{\mathrm{sub}}(|c(v)|)$ if light, where each $(v, f, b)$ sub-block has exact bit-length $L_{\mathrm{sub}}(w) := 2\sum_{t=0}^{\min(D, m-w)}\binom{m-w}{t}$ (so ball $f \in \{0, 1\}$ of light block $v$ starts at bit offset $\mathrm{off}(v) + f(m+1)L_{\mathrm{sub}}(|c(v)|)$).

   Define $\mathsf{RecoverLightBit}(v, r_v, x_v^*, \text{ball}_0, \text{tail}_1)$ for light $v$, base $r_v \in \mathbb{F}_2^m$, and folded offset $x_v^* \in B_v$ ($s := |x_v^*|$):
   - Set $\Sigma := 0 \in \mathbb{F}_3$. For $b = 0, \dots, m$:
     - Set $k_{\mathrm{lo}} := k_{\mathrm{lo}}(s,b)$, $k_{\mathrm{hi}} := k_{\mathrm{lo}} + D$, $k_0 := \max(0, k_{\mathrm{lo}})$, $k_1 := \min(s, k_{\mathrm{hi}})$.
     - **If $k_0 > k_1$ (empty clamped interval):** Advance the `a_0` read cursor past the $(v, f_v, b)$ sub-block by $L_{\mathrm{sub}}(|c(v)|)$ bits; stream $\text{tail}_1(b)$ in lockstep with canonical $\mathcal{T}_b(x_v^*)$ (advancing the `a_1` cursor by $2|\mathcal{T}_b(x_v^*)|$ bits, $0$ bits if empty) to compute $S_{v,b} := \sum_{u \in \mathcal{T}_b(x_v^*)} (-1)^{\langle u, r_v \oplus x_v^*\rangle} W(u) \pmod 3$.
     - **If $k_0 \le k_1$:** Let $r_{\deg} := k_1 - k_0 \in \{0,\dots,\min(s,D)\}$. Compute in $\mathbb{F}_3$ (with $\binom{-1}{0} := 1$ and $\binom{a}{b} := 0$ for $0 \le a < b$):
       $$c_t := (-1)^{k_0}\sum_{j=t}^{r_{\deg}} (-1)^{j-t}\binom{k_0+j-t-1}{j-t},\qquad \alpha_\ell := (-1)^\ell \sum_{t=\ell}^{r_{\deg}} (-1)^t c_t \binom{s-\ell}{t-\ell}$$
       for $0 \le t, \ell \le r_{\deg}$ (note $k_0+j-t-1 \le k_1 - 1 < s \le m < 2m$), and $Q(k) := \sum_{t=0}^{r_{\deg}} c_t \binom{k}{t} \pmod 3$ for $0 \le k \le s$.
       Stream Server 0's $(v, f_v, b)$ sub-block ($L_{\mathrm{sub}}(|c(v)|)$ bits) in lockstep with canonical $\{z \in B_v : |z| \le D\}$, accumulating $M_{v,b} := \sum_{z \preceq x_v^*,\, |z| \le r_{\deg}} \alpha_{|z|} DB_b[r_v \oplus z] \pmod 3$. Stream Server 1's $(v, b)$ tail sub-block ($2|\mathcal{T}_b(x_v^*)|$ bits) in lockstep with canonical $\mathcal{T}_b(x_v^*)$ (outer index $k = \langle u, x_v^*\rangle_{\mathbb{Z}}$), accumulating $R_{v,b} := \sum_{u \in \mathcal{T}_b(x_v^*)} (-1)^{\langle u, r_v\rangle}((-1)^k - Q(k)) W(u) \pmod 3$. Set $S_{v,b} := M_{v,b} + R_{v,b} \pmod 3$.
     - Update $\Sigma := \Sigma + S_{v,b} \pmod 3$.
   - Return $(-1)^m \Sigma \bmod 3 \in \{0,1\}$. (Because every $(v,b)$ sub-block advances the `a_1` cursor by exactly $2|\mathcal{T}_b(x_v^*)|$ bits, consecutive light blocks in Case 3 remain uniquely synchronized.)

   Branch on the 2-bit header of $a_1$:
   - **Header `00` (Heavy hit):** Find smallest heavy $v^*$ with $y * c(v^*) = 0$. Extract coordinate index $\ell(y)$ of $y$ on $S_{v^*}$ and output bit $\mathrm{off}(v^*) + \ell(y)$ of $a_0$.
   - **Header `01` (Light hit):** Find smallest light $v^*$ with $y * c(v^*) = 0$. Compute $(f_{v^*}, y^*) := \mathsf{Fold}(v^*, y)$, set $r_{v^*} := r \oplus f_{v^*} \overline{c(v^*)}$, select ball $f_{v^*}$ of block $v^*$ in $a_0$, and output $\mathsf{RecoverLightBit}(v^*, r_{v^*}, y^*, \text{ball}_0(v^*, f_{v^*}), \text{tail}_1)$.
   - **Header `10` (General):** Compute canonical basis of $L_y^\perp$ via RREF of $M_y$; stream the first $2^{m-d}$ entries of $a_1$ to compute $S_{\mathrm{flat}} := (-1)^{m-d}\sum_{\beta=0}^{2^{m-d}-1} (-1)^{\langle u(\beta), x^*\rangle} W(u(\beta)) \pmod 3$. Initialize $S_{\mathrm{other}} := 0$. For $v = 1,\dots,2^d-1$ with $x_v := y * \overline{c(v)} \in B_v$: if $v$ is heavy, read $b_v$ at bit $\mathrm{off}(v) + \ell(x_v)$ of $a_0$; if $v$ is light, compute $(f_v, x_v^*) := \mathsf{Fold}(v, x_v)$, set $r_v := r \oplus f_v \overline{c(v)}$, and compute $b_v := \mathsf{RecoverLightBit}(v, r_v, x_v^*, \text{ball}_0(v, f_v), \text{tail}_1(v))$ from ball $f_v$ of block $v$ in $a_0$ and the next sequential block of $a_1$; add $b_v$ to $S_{\mathrm{other}} \pmod 3$. Output $(S_{\mathrm{flat}} - S_{\mathrm{other}}) \bmod 3$.

---

## 4. Algebraic Foundations and Exact Light-Bit Recovery over $\mathbb{F}_3$

### Lemma 1 (Walsh–Hadamard Inversion and Poisson Summation over $\mathbb{F}_3$)
For every $n \ge 2$, $DB \in \{0,1\}^n$, $x \in \mathbb{F}_2^m$, and $k$-dimensional linear subspace $L \le \mathbb{F}_2^m$:
1. $\sum_{u \in \mathbb{F}_2^m} (-1)^{\langle u,x\rangle} W(u) \equiv 2^m DB_{\mathrm{pad}}[x] \equiv (-1)^m DB_{\mathrm{pad}}[x] \pmod 3$.
2. $\sum_{u \in L^\perp} (-1)^{\langle u,x\rangle} W(u) \equiv 2^{m-k}\sum_{z \in L} DB_{\mathrm{pad}}[x \oplus z] \equiv (-1)^{m-k}\sum_{z \in L} DB_{\mathrm{pad}}[x \oplus z] \pmod 3$.

*Proof.* Substituting $W(u) = \sum_{z'} (-1)^{\langle u, z'\rangle} DB_{\mathrm{pad}}[z']$ gives $\sum_{z'} DB_{\mathrm{pad}}[z'] \sum_{u \in L^\perp} (-1)^{\langle u, x \oplus z'\rangle} \pmod 3$. Over $\mathbb{Z}$, $\sum_{u \in L^\perp} (-1)^{\langle u, a\rangle}$ equals $|L^\perp| = 2^{m-k}$ if $a \in (L^\perp)^\perp = L$, and $0$ otherwise (as $u \mapsto \langle u, a\rangle$ is balanced on $L^\perp$). Setting $z = x \oplus z'$ and reducing mod $3$ ($2 \equiv -1$) gives (2); $L = \{0\}$ gives (1). $\square$

### Lemma 2 (Clamped Newton–Vandermonde Polynomial over $\mathbb{Z}$ and $\mathbb{F}_3$)
Let $0 \le k_0 \le k_0 + r_{\deg} \le s$. Define $\tilde{c}_t := (-1)^{k_0}\sum_{j=t}^{r_{\deg}} (-2)^j (-1)^{j-t}\binom{k_0+j-t-1}{j-t} \in \mathbb{Z}$ ($0 \le t \le r_{\deg}$, with $\binom{-1}{0}:=1$ and $\binom{a}{b}:=0$ for $0 \le a < b$), and $\tilde{Q}(k) := \sum_{t=0}^{r_{\deg}} \tilde{c}_t \binom{k}{t}$. Then:
1. For every integer $k \in [k_0, k_0 + r_{\deg}]$, $\tilde{Q}(k) = (-1)^k$ holds in $\mathbb{Z}$.
2. Modulo $3$, $\tilde{c}_t \equiv c_t$ and $Q(k) := \sum_{t=0}^{r_{\deg}} c_t \binom{k}{t} \equiv (-1)^k \pmod 3$ for all $k \in [k_0, k_0 + r_{\deg}]$.

*Proof.* In $\mathbb{Z}[[X]]$, for $k \ge k_0 \ge 0$, extracting $[X^j]$ from $(1+X)^{k-k_0} = (1+X)^k (1+X)^{-k_0}$ using $\binom{-k_0}{0}=1$ and $\binom{-k_0}{u} = (-1)^u \binom{k_0+u-1}{u}$ ($u \ge 1$) yields $\binom{k-k_0}{j} = \sum_{t=0}^{j} (-1)^{j-t}\binom{k_0+j-t-1}{j-t}\binom{k}{t}$. Swapping sums in $\tilde{Q}(k)$ for $k \in [k_0, k_0 + r_{\deg}]$ gives
$$\tilde{Q}(k) = (-1)^{k_0}\sum_{j=0}^{r_{\deg}} (-2)^j \binom{k-k_0}{j} = (-1)^{k_0}\sum_{j=0}^{k-k_0}\binom{k-k_0}{j}(-2)^j = (-1)^{k_0}(1-2)^{k-k_0} = (-1)^k,$$
since $\binom{k-k_0}{j} = 0$ for $j > k-k_0$. Reducing mod $3$ using $(-2)^j \equiv 1 \pmod 3$ proves (2). $\square$

### Lemma 3 (Exact Light-Bit Recovery over $\mathbb{F}_3$)
For any light $v$, any base $r_v \in \mathbb{F}_2^m$, and any offset $x_v^* \in B_v$ ($s = |x_v^*|$), given $\{DB_b[r_v \oplus z] : b \in [0,m],\, z \in B_v,\, |z| \le D\}$ and $\{W(u) : b \in [0,m],\, u \in \mathcal{T}_b(x_v^*)\}$, $\mathsf{RecoverLightBit}$ outputs $DB_{\mathrm{pad}}[r_v \oplus x_v^*] \in \{0,1\}$ exactly.

*Proof.* Fix $b \in \{0,\dots,m\}$ and set $S_{v,b}^* := \sum_{|u|=b} (-1)^{\langle u, r_v \oplus x_v^*\rangle} W(u) \pmod 3$. Since $\langle u, x_v^*\rangle_{\mathbb{Z}} \in [0,s]$ for all $u$, we have $\langle u, x_v^*\rangle_{\mathbb{Z}} \in [k_{\mathrm{lo}}, k_{\mathrm{hi}}] \iff \langle u, x_v^*\rangle_{\mathbb{Z}} \in [k_0, k_1]$.
- If $k_0 > k_1$, then $[k_{\mathrm{lo}}, k_{\mathrm{hi}}] \cap [0,s] = \emptyset$, so every $|u|=b$ lies in $\mathcal{T}_b(x_v^*)$ and $S_{v,b} = S_{v,b}^*$.
- If $k_0 \le k_1$, then $r_{\deg} = k_1 - k_0 \le \min(s, D)$. For every $u \in \mathbb{F}_2^m$ and $0 \le t \le r_{\deg} \le s$, substituting $u_j = \frac{1-(-1)^{u_j}}{2}$ in $\mathbb{Z}[1/2]$ gives
  $$\binom{\langle u, x_v^*\rangle_{\mathbb{Z}}}{t} = \sum_{\substack{T \subseteq \mathrm{supp}(x_v^*) \\ |T|=t}} \prod_{j \in T} \frac{1-(-1)^{u_j}}{2} = 2^{-t} \sum_{\substack{T \subseteq \mathrm{supp}(x_v^*) \\ |T|=t}} \sum_{z \preceq \mathbf{1}_T} (-1)^{|z|} (-1)^{\langle u,z\rangle}.$$
  Each $z \preceq x_v^*$ of weight $\ell \le t$ appears in $\binom{s-\ell}{t-\ell}$ subsets $T$. Multiplying by $c_t$, summing over $t$, and reducing mod $3$ ($2^{-t} \equiv (-1)^t$) yields $Q(\langle u, x_v^*\rangle_{\mathbb{Z}}) \equiv \sum_{z \preceq x_v^*,\, |z| \le r_{\deg}} \alpha_{|z|} (-1)^{\langle u, z\rangle} \pmod 3$. Since $x_v^* \in B_v$ and $r_{\deg} \le D$, every such $z$ lies in $\{z \in B_v : |z| \le D\}$, so
  $$\sum_{|u|=b} (-1)^{\langle u,r_v\rangle} Q(\langle u, x_v^*\rangle_{\mathbb{Z}}) W(u) \equiv \sum_{z \preceq x_v^*,\, |z| \le r_{\deg}} \alpha_{|z|} \sum_{|u|=b} (-1)^{\langle u, r_v \oplus z\rangle} W(u) \equiv \sum_{z \preceq x_v^*,\, |z| \le r_{\deg}} \alpha_{|z|} DB_b[r_v \oplus z] = M_{v,b} \pmod 3.$$
  By Lemma 2(2), $(-1)^k - Q(k) \equiv 0 \pmod 3$ for all $k \in [k_0, k_1]$, i.e., for all $|u|=b$ with $u \notin \mathcal{T}_b(x_v^*)$. Hence $S_{v,b}^* - M_{v,b} \equiv \sum_{u \in \mathcal{T}_b(x_v^*)} (-1)^{\langle u,r_v\rangle}((-1)^k - Q(k)) W(u) = R_{v,b} \pmod 3$, giving $S_{v,b} \equiv S_{v,b}^* \pmod 3$.

Summing over $b=0,\dots,m$ yields $\Sigma \equiv \sum_{u \in \mathbb{F}_2^m} (-1)^{\langle u, r_v \oplus x_v^*\rangle} W(u) \equiv (-1)^m DB_{\mathrm{pad}}[r_v \oplus x_v^*] \pmod 3$ by Lemma 1(1), so $(-1)^m \Sigma \bmod 3 = DB_{\mathrm{pad}}[r_v \oplus x_v^*] \in \{0,1\}$. $\square$

---

## 5. Proof of Perfect Correctness

### Theorem 2 (Perfect Correctness)
For every $n \ge 2$, $DB \in \{0,1\}^n$, $i \in [n]$, and $r \in \mathbb{F}_2^m$, $\mathsf{Reconstruct}(n,i,st,a_0,a_1) = DB[i]$.

*Proof.* Set $x^* = \mathrm{bin}_m(i-1)$ and $y = x^* \oplus r$, so $DB_{\mathrm{pad}}[x^*] = DB[i]$ and $r \oplus y = x^*$. All parties deterministically compute identical $m, W, D, d$ and (when $d \ge 1$) $G$ and $c(v)$.
- **Fallback ($d=0$):** Immediate from Lemma 1(1) on $W(0),\dots,W(N-1)$.
- **Case 1 (Header `00`, heavy hit):** Both Server 1 and Client select the same smallest heavy $v^*$ with $y * c(v^*)=0$, so $y \in B_{v^*}$ and bit $\mathrm{off}(v^*)+\ell(y)$ of $a_0$ is $DB_{\mathrm{pad}}[r \oplus y] = DB[i]$.
- **Case 2 (Header `01`, light hit):** Both select the same smallest light $v^*$ with $y * c(v^*)=0$ (so $y \in B_{v^*}$) and compute identical $(f_{v^*}, y^*) = \mathsf{Fold}(v^*, y)$. Server 0 sent ball $f_{v^*}$ centered at $r_{v^*} = r \oplus f_{v^*} \overline{c(v^*)}$, and Server 1 sent $\mathcal{T}_b(y^*)$. By Lemma 3, $\mathsf{RecoverLightBit}$ outputs $DB_{\mathrm{pad}}[r_{v^*} \oplus y^*] = DB_{\mathrm{pad}}[r \oplus y] = DB[i]$.
- **Case 3 (Header `10`, general):** Here $y * c(v) \neq 0$ for all $v \neq 0$, so $v \mapsto y * c(v)$ is an $\mathbb{F}_2$-linear bijection $\mathbb{F}_2^d \to L_y$, $\dim L_y = d$, $\mathrm{rank}(M_y) = d$, and Server 1 and Client form the same canonical basis of $L_y^\perp$. By Lemma 1(2),
  $$S_{\mathrm{flat}} \equiv \sum_{z \in L_y} DB_{\mathrm{pad}}[x^* \oplus z] = DB_{\mathrm{pad}}[x^*] + \sum_{v \neq 0} DB_{\mathrm{pad}}[x^* \oplus (y * c(v))] \pmod 3.$$
  Since $x^* \oplus (y * c(v)) = r \oplus y \oplus (y * c(v)) = r \oplus (y * \overline{c(v)}) = r \oplus x_v$ with $x_v \in B_v$: each heavy $v$ gives $b_v = DB_{\mathrm{pad}}[r \oplus x_v]$ directly from $a_0$; each light $v$ computes identical $(f_v, x_v^*) = \mathsf{Fold}(v, x_v)$ on Server 1 and Client, and Lemma 3 on base $r_v = r \oplus f_v \overline{c(v)}$ and offset $x_v^*$ gives $b_v = DB_{\mathrm{pad}}[r_v \oplus x_v^*] = DB_{\mathrm{pad}}[r \oplus x_v]$. Thus $(S_{\mathrm{flat}} - S_{\mathrm{other}}) \bmod 3 = DB_{\mathrm{pad}}[x^*] = DB[i] \in \{0,1\}$. $\square$

---

## 6. Proof of Perfect One-Server View Privacy

### Theorem 3 (Perfect One-Server View Indistinguishability)
For every $n \ge 2$, $DB \in \{0,1\}^n$, $i, i' \in [n]$, and $j \in \{0,1\}$, $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$.

*Proof.* Fix $n \ge 2$ and $DB \in \{0,1\}^n$. Because $\mathsf{Preprocess}(n, DB)$ is deterministic and independent of $i$, $(D'_0, D'_1)$ is a fixed constant. Because $\mathsf{Answer}_0$ and $\mathsf{Answer}_1$ are deterministic (zero server coins), each server's entire view $\mathsf{View}_j(DB, i)$—including $D'_j$, $q_j$, all memory addresses and bits probed, all transient computations, antipodal folding decisions $f_v$, case branches (including variable reply length and 2-bit header on Server 1), and outgoing reply $a_j$—is a deterministic function $\mathcal{F}_{j,n,DB}(q_j)$ of $q_j$. For Server 0, $q_0 = r \sim \mathrm{Unif}(\mathbb{F}_2^m)$ is independent of $i$. For Server 1, $q_1 = \mathrm{bin}_m(i-1) \oplus r$ is uniform on $\mathbb{F}_2^m$ for every $i \in [n]$ since XOR with $\mathrm{bin}_m(i-1)$ is a bijection. Thus $q_j(i) \equiv q_j(i')$, and applying $\mathcal{F}_{j,n,DB}$ gives $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$. $\square$

---

## 7. Rational-Slope Antipodal Hypergeometric Tail Bound

### Lemma 4 (Monotone Rational-Slope Hypergeometric Tail Bound)
Let $m \ge 1$, $0 \le D \le m$, $0 \le w \le m$, $0 \le s \le \lfloor (m-w)/2 \rfloor$, and $0 \le b \le m$. With $t = 5/8$, $M_1 = t^{-4} + t^4$, $M_2 = t^{-1} + t$, $k_{\mathrm{lo}} = \lfloor (2b + 5s - m - 5D)/10 \rfloor$, and $k_{\mathrm{hi}} = k_{\mathrm{lo}} + D$, for every $x \in \mathbb{F}_2^m$ of weight $|x| = s$:
$$|\mathcal{T}_b(x)| = \sum_{k < k_{\mathrm{lo}}} \binom{s}{k}\binom{m-s}{b-k} + \sum_{k > k_{\mathrm{hi}}} \binom{s}{k}\binom{m-s}{b-k} \le 2 \cdot t^{5D} M_1^{s} M_2^{m - s} \le T_{\mathrm{cap}}(m, w).$$

*Proof.* Set $\lambda := t^{10} \in (0, 1)$ (corresponding to $a_0 = 1, b_0 = 4, 2(a_0+b_0) = 10$). In $(1+\alpha)^s(1+\beta)^{m-s} = \sum_{k,j}\binom{s}{k}\binom{m-s}{j}\alpha^k\beta^j$ ($\alpha,\beta > 0$), all terms are nonnegative. Note $t^{-4}(1+t^8) = M_1$ and $t^{-1}(1+t^2) = M_2$.

1. **Left tail ($k \le k_{\mathrm{lo}} - 1$):** Set $x_L := t^{-2}$ (so $\lambda x_L = t^8$). Since $\lambda \in (0, 1)$, $\lambda^{k - (k_{\mathrm{lo}} - 1)} \ge 1$ for all $k \le k_{\mathrm{lo}} - 1$, giving
   $$\sum_{k \le k_{\mathrm{lo}}-1}\binom{s}{k}\binom{m-s}{b-k} \le \lambda^{-(k_{\mathrm{lo}}-1)} x_L^{-b} (1+t^8)^s (1+t^{-2})^{m-s}.$$
   By definition of floor, $k_{\mathrm{lo}} \le (2b + 5s - m - 5D)/10$, so $-10(k_{\mathrm{lo}} - 1) > -(2b + 5s - m - 5D)$. Since $t \in (0,1)$, $\lambda^{-(k_{\mathrm{lo}}-1)} x_L^{-b} < t^{-2b - 5s + m + 5D} \cdot t^{2b} = t^{5D - 5s + m}$ (note $b$ cancels identically!). Rewriting $(1+t^8)^s = t^{4s} M_1^s$ and $(1+t^{-2})^{m-s} = t^{-(m-s)} M_2^{m-s}$, the total power of $t$ is $5D - 5s + m + 4s - (m - s) = 5D$, yielding left tail $< t^{5D} M_1^s M_2^{m-s}$.

2. **Right tail ($k \ge k_{\mathrm{hi}} + 1$):** Set $x_R := t^2$ (so $\lambda^{-1} x_R = t^{-8}$). Since $\lambda \in (0, 1)$, $\lambda^{-k + (k_{\mathrm{hi}} + 1)} \ge 1$ for all $k \ge k_{\mathrm{hi}} + 1$, giving
   $$\sum_{k \ge k_{\mathrm{hi}}+1}\binom{s}{k}\binom{m-s}{b-k} \le \lambda^{k_{\mathrm{hi}}+1} x_R^{-b} (1+t^{-8})^s (1+t^2)^{m-s}.$$
   By definition of floor, $k_{\mathrm{lo}} > (2b + 5s - m - 5D)/10 - 1$, so $k_{\mathrm{hi}} + 1 = k_{\mathrm{lo}} + D + 1 > (2b + 5s - m + 5D)/10$, hence $10(k_{\mathrm{hi}} + 1) > 2b + 5s - m + 5D$. Since $t \in (0,1)$, $\lambda^{k_{\mathrm{hi}}+1} x_R^{-b} < t^{2b + 5s - m + 5D} \cdot t^{-2b} = t^{5D + 5s - m}$ (again $b$ cancels identically!). Rewriting $(1+t^{-8})^s = t^{-4s} M_1^s$ and $(1+t^2)^{m-s} = t^{m-s} M_2^{m-s}$, the total power of $t$ is $5D + 5s - m - 4s + (m - s) = 5D$, yielding right tail $< t^{5D} M_1^s M_2^{m-s}$.

Adding both tails gives $|\mathcal{T}_b(x)| \le 2 t^{5D} M_1^s M_2^{m-s}$. Finally, since $M_1 - M_2 = (t^{-4} - t^{-1})(1 - t^5) > 0$, $M_1 / M_2 > 1$, so $M_1^s M_2^{m-s} = M_2^m (M_1/M_2)^s$ is strictly increasing in $s$. Because $s \le \lfloor (m-w)/2 \rfloor = s_{\max}(m, w)$, we obtain $|\mathcal{T}_b(x)| \le 2 t^{5D} M_1^{s_{\max}(m,w)} M_2^{m - s_{\max}(m,w)} \le T_{\mathrm{cap}}(m, w)$. $\square$

---

## 8. Expected Potential Analysis and Exact Rational Certificate

Define the rational upper bound $R := \frac{386281}{100000}$ on $\sqrt{M_1 M_2}$, and the three algebraic bases:
$$B_1 := u_1^{-\tau}\!\left(1 + \frac{u_1}{2}\right), \qquad B_2 := v_2^{-\rho}\!\left(1 + \frac{v_2}{2}\right), \qquad B_3 := t^{5\rho} \cdot \frac{R + M_2}{2}.$$
First verify $\sqrt{M_1 M_2} < R$ by exact integer multiplication:
$$M_1 M_2 = \frac{17167841 \cdot 89}{2560000 \cdot 40} = \frac{1527937849}{102400000}, \qquad R^2 = \frac{386281^2}{100000^2} = \frac{149213010961}{10000000000},$$
and $1527937849 \cdot 100000 = 152793784900000 < 152794123224064 = 149213010961 \cdot 1024$. Thus $M_1 M_2 < R^2$ and $\sqrt{M_1 M_2} < R$.

### Lemma 5 (Chernoff Upper Bound on $2^{-m} E[m][0]$)
For every integer $m \ge 1$, $2^{-m} E[m][0] \le 2 + u_1 B_1^m + 2 B_2^m + 21 B_3^m$.

*Proof.* Decompose $2^{-m} E[m][0] = 2^{-m}\sum_{w=0}^{m}\binom{m}{w} F(w)$ into four parts:
- **Zero penalty:** $2^{-m} \cdot 2^m = 1$.
- **Heavy ($w \ge \max(1, W)$):** Since $u_1 = 23/20 > 1$, $u_1^{w - W} \ge 1$ for $w \ge W$, and $W > \tau m - 1$:
  $$\sum_{w=\max(1,W)}^{m}\binom{m}{w} 2^{-w} \le \sum_{w=W}^{m}\binom{m}{w} 2^{-w} \le u_1^{-W}\left(1 + \frac{u_1}{2}\right)^m < u_1 \cdot u_1^{-\tau m}\left(1 + \frac{u_1}{2}\right)^m = u_1 B_1^m.$$
- **Light Server-0 antipodal balls:** Extending $w \in \{0, \dots, \max(0, W-1)\}$ to all $0 \le w \le m$ and using $\binom{m}{w}\binom{m-w}{t} = \binom{m}{t}\binom{m-t}{w}$:
  $$2 \cdot 2^{-m}\sum_{w=0}^{m}\binom{m}{w}\sum_{t=0}^{\min(D,m-w)}\binom{m-w}{t} = 2\sum_{t=0}^{D}\binom{m}{t}2^{-t} \le 2 v_2^{-D}\left(1+\frac{v_2}{2}\right)^m \le 2 B_2^m,$$
  since $v_2 = 433/500 \in (0,1)$ (so $v_2^{t-D} \ge 1$ for $t \le D$, and $D \le \rho m \implies v_2^{-D} \le v_2^{-\rho m}$).
- **Light Server-1 tails:** The indices carrying $T_{\mathrm{cap}}(m, w)$ are $w \in \{0, \dots, \max(0, W-1)\}$. For every $w \in \{0, \dots, m\}$, $T_{\mathrm{cap}}(m, w) < 1 + 2 t^{5D} M_1^{\lfloor(m-w)/2\rfloor} M_2^{m - \lfloor(m-w)/2\rfloor}$. Since $M_1 > M_2$ and $\lfloor (m-w)/2 \rfloor \le (m-w)/2$, we have $M_1^{\lfloor(m-w)/2\rfloor} M_2^{m - \lfloor(m-w)/2\rfloor} \le M_1^{(m-w)/2} M_2^{(m+w)/2}$. Since $D > \rho m - 1$ and $t = 5/8 \in (0, 1)$, $2 t^{5D} < 2 t^{-5} t^{5\rho m}$, where $2 t^{-5} = 2 \cdot (8/5)^5 = \frac{65536}{3125} < 21$ (as $65536 < 65625 = 21 \cdot 3125$). Extending the sum over $w$ to all $0 \le w \le m$ and applying the binomial theorem:
  $$2^{-m}\sum_{w=0}^{\max(0,W-1)}\binom{m}{w} T_{\mathrm{cap}}(m, w) \le 1 + 21 t^{5\rho m} \cdot 2^{-m}\sum_{w=0}^{m}\binom{m}{w} M_1^{(m-w)/2} M_2^{(m+w)/2}$$
  $$= 1 + 21 t^{5\rho m} \left(\frac{\sqrt{M_1 M_2} + M_2}{2}\right)^m < 1 + 21 \left(t^{5\rho} \cdot \frac{R + M_2}{2}\right)^m = 1 + 21 B_3^m.$$

Summing all four parts yields $2^{-m} E[m][0] \le 2 + u_1 B_1^m + 2 B_2^m + 21 B_3^m$. $\square$

### Lemma 6 (Exact Rational Certificate: $B_1, B_2, B_3 < 2^{\gamma_0}$)
With $\gamma_0 = 581741/1000000$, we have strictly $B_1, B_2, B_3 < 2^{\gamma_0}$.

*Proof.* For any $z \in (0,1)$ and integer $K \ge 1$, $\ln\!\left(\frac{1+z}{1-z}\right) = 2\sum_{k=0}^{\infty}\frac{z^{2k+1}}{2k+1}$ satisfies
$$L(z,K) := 2\sum_{k=0}^{K-1}\frac{z^{2k+1}}{2k+1} < \ln\!\left(\frac{1+z}{1-z}\right) < L(z,K) + \frac{2 z^{2K+1}}{(2K+1)(1-z^2)} =: U(z,K).$$
For $p/q > 1$ with $z = (p-q)/(p+q)$, evaluating $L(z,K)$ and $U(z,K)$ in exact rational arithmetic and rounding outward to multiples of $10^{-9}$ yields strict integer brackets $\ell/10^9 < \ln(p/q) < h/10^9$:

| $\ln(p/q)$ | $z = \frac{p-q}{p+q}$ | $K$ | Lower $\ell$ ($\ell/10^9 < L$) | Upper $h$ ($U < h/10^9$) |
|---|---:|---:|---:|---:|
| $\ln(4/3)$ | $1/7$ | 5 | `287682072` | `287682073` |
| $\ln(9/8)$ | $1/17$ | 4 | `117783035` | `117783036` |
| $\ln(63/40)$ | $23/103$ | 8 | `454255272` | `454255273` |
| $\ln(23/20)$ | $3/43$ | 4 | `139761942` | `139761943` |
| $\ln(1433/1000)$ | $433/2433$ | 7 | `359770148` | `359770149` |
| $\ln(500/433)$ | $67/933$ | 4 | `143870370` | `143870371` |
| $\ln(5/4)$ | $1/9$ | 5 | `223143551` | `223143552` |
| $\ln(800000/608781)$ | $191219/1408781$ | 6 | `273153130` | `273153131` |

From $2 = (4/3)^2(9/8)$, we obtain the two-sided strict integer bracket on $10^9 \ln 2$:
$$693147179 = 2\cdot 287682072 + 117783035 < 10^9 \ln 2 < 2\cdot 287682073 + 117783036 = 693147182.$$
Now express $\ln B_1, \ln B_2, \ln B_3$ identically in terms of these eight logarithms:
1. $1 + u_1/2 = 63/40$ and $u_1 = 23/20$, so $\ln B_1 = \ln(63/40) - \frac{365100}{10^6}\ln(23/20)$.
2. $1 + v_2/2 = 1433/1000$ and $v_2^{-1} = 500/433$, so $\ln B_2 = \ln(1433/1000) + \frac{302090}{10^6}\ln(500/433)$.
3. Since $t = \frac{5}{8} = \frac{5}{4}\cdot 2^{-1}$ and $\frac{R + M_2}{2} = \frac{386281/100000 + 89/40}{2} = \frac{608781}{200000} = 4 \cdot \left(\frac{800000}{608781}\right)^{-1}$, we have $5\rho = \frac{1510450}{10^6}$ and $2 - 5\rho = \frac{489550}{10^6} > 0$, giving
   $$\ln B_3 = \frac{489550}{10^6}\ln 2 + \frac{1510450}{10^6}\ln\!\left(\frac{5}{4}\right) - \ln\!\left(\frac{800000}{608781}\right).$$

Multiplying by $10^{15}$ and replacing every positive-coefficient logarithm by its strict upper bound and every negative-coefficient logarithm by its strict lower bound yields:
- $10^{15}\gamma_0\ln 2 > 581741 \cdot 693147179 = \mathbf{403232133058639}$.
- $10^{15}\ln B_1 < 10^6\cdot 454255273 - 365100\cdot 139761942 = \mathbf{403228187975800}$ (margin $3945082839 > 0$).
- $10^{15}\ln B_2 < 10^6\cdot 359770149 + 302090\cdot 143870371 = \mathbf{403231949375390}$ (margin $183683249 > 0$).
- $10^{15}\ln B_3 < 489550\cdot 693147182 + 1510450\cdot 223143552 - 10^6\cdot 273153130 = \mathbf{403224251066500}$ (margin $7881992139 > 0$).

Hence $\ln B_1, \ln B_2, \ln B_3 < \gamma_0\ln 2$, i.e., $B_1, B_2, B_3 < 2^{\gamma_0}$. $\square$

### Corollary 1 (Guard Activation and Exponential Potential Bound for All $m \ge 25$)
For every $m \ge 25$ ($n > 2^{24}$): (1) $d = \tilde{d} = \lfloor \delta_0 m \rfloor \ge 5$; (2) $2^{m-d} < 2 \cdot 2^{\alpha_0 m}$; (3) $\Phi(G) < 27 \cdot 2^{\alpha_0 m}$.

*Proof.* By Lemmas 5 and 6 (using $u_1 = 23/20 < 2$ and $2^{\gamma_0 m} > 1$), $2^{-m}E[m][0] < (2 + 2 + 2 + 21)2^{\gamma_0 m} = 27\cdot 2^{\gamma_0 m}$, so $2^{-m}(2^{\tilde{d}}-1)E[m][0] < 27\cdot 2^{(\delta_0+\gamma_0)m} = 27\cdot 2^{\alpha_0 m}$. Since $1-\alpha_0 = \delta_0 = 418259/2000000 > 1/5$, for every $m \ge 25$ we have $\tilde{d} \ge 5$ and $2^{\delta_0 m} > 2^{m/5} \ge 32 > 27$, hence $2^{-m}(2^{\tilde{d}}-1)E[m][0] < 2^m$ and the guard sets $d = \tilde{d}$. Proposition 1 gives $\Phi(G) < 27\cdot 2^{\alpha_0 m}$, and $d > \delta_0 m - 1$ gives $2^{m-d} < 2\cdot 2^{(1-\delta_0)m} = 2\cdot 2^{\alpha_0 m}$. $\square$

---

## 9. Complete Bit-RAM Accounting for All Six Resources

### Lemma 7 (Polylog Absorption)
For any integer $k \ge 1$ and $n \ge 2$ ($m = \lceil \log_2 n \rceil$), $m^k 2^{\alpha_0 m} \le \frac{k!\,2^\alpha}{(\varepsilon\ln 2)^k} n^\alpha = O(n^{790871/1000000})$.

*Proof.* Since $x = \varepsilon m \ln 2 > 0$, $2^{\varepsilon m} = e^x > x^k/k!$, so $m^k 2^{\alpha_0 m} < \frac{k!}{(\varepsilon\ln 2)^k} 2^{\alpha m} < \frac{k!\,2^\alpha}{(\varepsilon\ln 2)^k} n^\alpha$ (as $2^m < 2n$). $\square$

We now verify all six bounds jointly for all $m \ge 25$ ($n > 2^{24}$) on every execution branch $r \in \mathbb{F}_2^m$, worst case over $DB, i$:

1. **Persistent Server Storage $S(n)$:** $|D'_0| = (2m+3)2^m$ bits, $|D'_1| = 2\cdot 2^m$ bits, zero persistent metadata/keys/$G$. Thus $S(n) = \max(|D'_0|,|D'_1|) = (2m+3)2^m = O(n\log_2 n)$ (index $1$, within $(1,2)$ cap); total storage $|D'_0|+|D'_1| = (2m+5)2^m = O(n\log_2 n)$.
2. **Preprocessing Bit Work $P(n)$:** Zero-padding takes $O(mN)$ bit ops. Each $m$-stage $\mathbb{F}_3$ FWHT performs $m \cdot (N/2)$ butterflies, each computing two $(m+1)$-bit addresses ($O(m)$ bit ops) and $O(1)$ bit ops for $\mathbb{F}_3$ add/sub, costing $O(m^2 N)$ bit ops even charging full address width on every bit access. Computing $W$ (1 FWHT for Server 1) plus $m+1$ masking passes ($O(mN)$ each) and $m+1$ FWHTs for $DB_0,\dots,DB_m$ (Server 0)—or $m+3$ FWHTs total if Server 0 recomputes $W$ independently—gives $P(n) = O((m+3)m^2 N) = O(m^3 2^m) = O(n(\log_2 n)^3)$ (index $1$, within $O(n^3\mathrm{polylog}\,n)$ cap).
3. **Data-Memory Bit Probes $T(n)$:** Every bit read from $D'_0$ or $D'_1$ is counted individually (no caching).
   - Server 0: $\sum_{v\text{ heavy}} 2^{m-|c(v)|} + 2(m+1)\sum_{v\text{ light}}\bigl(2\sum_{t=0}^{\min(D,m-|c(v)|)}\binom{m-|c(v)|}{t}\bigr) \le 2(m+1)\Phi(G)$.
   - Server 1: $0$ (Case 1); $\le 2(m+1)T_{\mathrm{cap}}(m, |c(v^*)|) \le 2(m+1)\Phi(G)$ (Case 2, Lemma 4, since $|y^*| \le \lfloor(m-|c(v^*)|)/2\rfloor$); $\le 2\cdot 2^{m-d} + 2(m+1)\sum_{v\text{ light}} T_{\mathrm{cap}}(m, |c(v)|) \le 2\cdot 2^{m-d} + 2(m+1)\Phi(G)$ (Case 3, Lemma 4, since $|x_v^*| \le \lfloor(m-|c(v)|)/2\rfloor$).
   - Total: $T(n) = T_0 + T_1 \le 2\cdot 2^{m-d} + 4(m+1)\Phi(G) < (4+108(m+1))2^{\alpha_0 m} = O(n^{790871/1000000})$ by Corollary 1 and Lemma 7 ($k=1$). `constant_probe_bound: null`.
4. **Communication $C(n)$:** $|q_0|+|q_1| = 2m$, $|a_0| = T_0$, $|a_1| = 2 + T_1$. Thus $C(n) = 2m + 2 + T_0 + T_1 = O(m\cdot 2^{\alpha_0 m}) = O(n^{790871/1000000})$.
5. **Total Online Server Bit Work $U(n)$ (Primary Scored Claim 4):** (Below we charge full address width on every transient and persistent bit access.)
   - *Shared parameter/code recomputation per server:* $m, W, D, \tilde{d}$ take $O(m^2)$ bit ops. For each $w \in \{0, \dots, m\}$, in $T_{\mathrm{cap}}(m, w) = \lceil (2\cdot 5^{5D} \cdot 17167841^{\lfloor(m-w)/2\rfloor} \cdot 89^{m-\lfloor(m-w)/2\rfloor}) / (8^{5D}\cdot 2560000^{\lfloor(m-w)/2\rfloor}\cdot 40^{m-\lfloor(m-w)/2\rfloor}) \rceil$, since $5^5 < 2^{12}$, $17167841 < 2^{25}$, and $89 < 2^7$, both numerator and denominator have $\le 25m + 2 = O(m)$ bits; computing each entry by repeated constant multiplication and one $O(m)$-bit division takes $O(m^2 \log m)$ bit ops, hence $O(m^3 \log m)$ bit ops for all $m+1$ entries. Moreover, since $M_1 < 8 = 2^3$, $M_2 < 4 = 2^2$, and $t^{5D} \le 1$, we have $T_{\mathrm{cap}}(m, w) < 2^{4m+2}$, $F(w) < 2^{4m+3}$, and $E[r][a] < 2^{5m+3}$ ($O(m)$ bits/entry). Building exact integer binomials $\binom{a}{b}$, $F$, and $E$ ($O(m^3)$-bit tables, $O(\log m)$-bit addresses) takes $O(m^3 \log m)$ bit ops; guard check takes $O(m \log m)$ bit ops. The row-by-row greedy DP performs $m \cdot 2^d \cdot (2^d-1)$ inner steps, each taking $O(m \log m)$ bit ops (inner product $\langle g, v\rangle$, $d$-bit lookup of $\mathrm{wt}_j(v)$, $O(\log m)$-bit lookup of $E$, adding an $O(m)$-bit integer to a $<2^{6m+3}$ sum): total $O(2^{2d}m^2 \log m)$ bit ops. Materializing all $c(v)$ takes $O(2^d m^2)$ bit ops. Since $2d \le 2\delta_0 m = 0.418259m < \alpha_0 m$, total setup is $O(m^3\log m + 2^{2d}m^2\log m) = o(2^{\alpha_0 m})$.
   - *Server 0 (`Answer_0`):* Heavy $v$: $O(m^2 \cdot 2^{m-|c(v)|})$ bit ops (coordinate scatter, $r \oplus z$, $m$-bit addressing, 1-bit read/write). Light $v$: for $f \in \{0, 1\}$, computing $r_{v,f}$ takes $O(m)$ bit ops and streaming all $m+1$ radius-$D$ sub-blocks costs $O(m^3 + (m+1)m^2 \cdot 2\sum_{t=0}^{\min(D,m-|c(v)|)}\binom{m-|c(v)|}{t}) = O(m^3 F(|c(v)|))$ bit ops. Summed over $v$: $U_0 = O(m^3\log m + 2^{2d}m^2\log m + m^3\Phi(G)) = O(m^3 2^{\alpha_0 m})$.
   - *Server 1 (`Answer_1`):* Testing $y*c(v)=0$ takes $O(2^d m^2)$ bit ops. Case 1 takes $O(1)$. Case 2 folds $(f_{v^*}, y^*) = \mathsf{Fold}(v^*, y)$ in $O(m)$ bit ops, iterates $b \in [0,m]$ and active $k$ ($O(m^4)$ overhead), emitting every $u \in \mathcal{T}_b(y^*)$ in $O(m^2)$ bit ops (paired subset iterators, $2u$ addressing, 2-bit read/write): $O(m^4 + (m+1)m^2 T_{\mathrm{cap}}(m, |c(v^*)|)) = O(m^4\Phi(G))$. Case 3 computes RREF of $M_y$ and the basis of $L_y^\perp$ in $O(m^3 \log m)$ bit ops, enumerates $2^{m-d}$ vectors $u(\beta)$ and reads $W(u(\beta))$ in $O(m^3 2^{m-d})$ bit ops, and for every light $v$ folds $(f_v, x_v^*) = \mathsf{Fold}(v, x_v)$ ($O(m)$ bit ops) and enumerates $\mathcal{T}_b(x_v^*)$ in $O(m^4 + (m+1)m^2 T_{\mathrm{cap}}(m, |c(v)|)) = O(m^4 F(|c(v)|))$ bit ops. Thus $U_1 = O(m^3\log m + 2^{2d}m^2\log m + m^3 2^{m-d} + m^4\Phi(G)) = O(m^4 2^{\alpha_0 m})$.
   - *Combined:* By Corollary 1 and Lemma 7 ($k=4$), $U(n) = U_0 + U_1 = O(m^4 2^{\alpha_0 m}) = O(n^{790871/1000000})$.
6. **Total Client Bit Work $L(n)$:**
   - `Query`: $O(m)$ bit ops.
   - `Reconstruct`: Shared parameter/code recomputation $O(m^3\log m + 2^{2d}m^2\log m)$; $\mathbb{F}_3$ Pascal triangle $\binom{a}{b}\bmod 3$ ($0 \le b \le a \le 2m$) takes $O(m^2 \log m)$ bit ops; block offsets $\mathrm{off}(v)$ and $L_{\mathrm{sub}}(|c(v)|)$ take $O(2^d m^2 \log m)$ bit ops. Case 1 takes $O(2^d m^2)$ bit ops. In Cases 2–3, RREF and streaming $L_y^\perp$ take $O(m^3\log m + m^3 2^{m-d})$ bit ops; direct heavy reads from $a_0$ take $O(2^d m^2)$ bit ops; each call to $\mathsf{RecoverLightBit}$ folds $(f_v, x_v^*)$ ($O(m)$ bit ops), computes $c_t, \alpha_\ell, Q(k) \bmod 3$ for each $b \in [0,m]$ in $O(m^2 \log m)$ bit ops ($O(m^3 \log m)$ total), streams Server 0's $(v, f_v, b)$ sub-block in lockstep with canonical $\{z \in B_v : |z| \le D\}$ in $O(m^2 \sum_{t=0}^{\min(D,m-|c(v)|)}\binom{m-|c(v)|}{t})$ bit ops, and streams Server 1's $(v,b)$ tail in lockstep with canonical $\mathcal{T}_b(x_v^*)$ in $O(m^3 + m^2 T_{\mathrm{cap}}(m, |c(v)|))$ bit ops, totaling $O(m^4 F(|c(v)|))$ per light $v$. Summing over all light $v$ gives $L(n) = O(m^4 2^{\alpha_0 m}) = O(n^{790871/1000000})$ by Corollary 1 and Lemma 7 ($k=4$).

---

## 10. Summary of Jointly Declared Resource Envelopes

| Claim | Resource | Proved Bound | `bounds.json` Pair | Growth Index | Cap |
|---:|---|---|---|---|---|
| 0 | $T(n)$ (probes) | $O(n^{790871/1000000})$ | $(790871/1000000, 0)$ | `790871/1000000` | `constant_probe_bound: null` |
| 1 | $S(n)$ (storage) | $O(n\log_2 n)$ (total $O(n\log_2 n)$) | $(1, 1)$ | `1/1` | $\le (1, 2)$ |
| 2 | $C(n)$ (comm.) | $O(n^{790871/1000000})$ | $(790871/1000000, 0)$ | `790871/1000000` | $a \le 9/10$ |
| 3 | $P(n)$ (preproc.) | $O(n(\log_2 n)^3)$ | $(1, 3)$ | `1/1` | $a \le 3$ |
| 4 | $U(n)$ (online server, **scored**) | $O(n^{790871/1000000})$ | $(790871/1000000, 0)$ | `790871/1000000` | $a \le 9/10$ |
| 5 | $L(n)$ (client) | $O(n^{790871/1000000})$ | $(790871/1000000, 0)$ | `790871/1000000` | $a \le 9/10$ |
