# Gray-Code Streaming Punctured-Affine-Flat Two-Server PIR under Strict Explicit-Address Bit-RAM

## Provenance, Scope, and Claimed Contributions

This submission presents a self-contained, uniform, single-round, stateless-client two-server information-theoretic PIR scheme with preprocessing satisfying all six resource envelopes jointly under the `pir-server-work-v1` and `pir-joint-bounds-v0` contract.

Let $\theta = \frac{1}{2}\log_2 3 \approx 0.79248125036057809\dots$ and let
$$
\alpha = \frac{P}{Q} = \frac{1692802933680684038723686761240097303856134035664445156711831788}{2136079475584388374837405183669259626032564806512169789943947407}
\approx 0.792481250360578.
$$

**Relation to prior work.**
- Relative to the challenge reference baseline (Henzinger and Ragavan, *Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*, EUROCRYPT 2026, ePrint 2025/2008; index $41/50 = 0.82$, $S = O(n\log_2 n)$, $P = O(n^2(\log_2 n)^4)$; and Henzinger and Ragavan, *Doubly-Efficient PIR from Modular Forms*, arXiv:2611.11859, 2026), we use the asymmetric raw-table and $\mathbb{F}_3$ Walsh–Hadamard punctured-affine-flat architecture.
- That punctured-affine-flat architecture and the exact 64-digit rational upper neighbor $\alpha$ of $\theta = \frac{1}{2}\log_2 3$ originate in DEV submission `1c58ad0e` and production submission `0ccb1267-e12b-45e8-bb75-9dca8e468467` (which declares direct online server work $O(n^\theta (\log_2 n)^5)$ and uses a 31-file sentinel codec plus a negative logarithmic power $(\log_2 n)^{-10000}$). The compact two-bit $\mathbb{F}_3$ representation and exact integer conditional-expectation generator follow our earlier production submission `fa14dc60-66b7-462e-95c3-146b5657530d` (which had index $65/82$, $P = O(n(\log_2 n)^3)$, and $U, L = O(n^\theta (\log_2 n)^4)$). Both `0ccb1267` and `fa14dc60` are declared as material dependencies.
- **No primary exponent below $\theta = \frac{1}{2}\log_2 3$ is claimed.** Instead, this submission delivers four concrete mathematical and algorithmic improvements within a compact, 100% strict explicit-address bit-RAM proof:
  1. **Binary Reflected Gray Code (BRGC) streaming across Server 1, Server 2, and Client:** replaces from-scratch per-element address and subspace-vector recomputation with single-bit ripple-carry Gray-code updates on Server 1 ($B_v$) and Server 2 ($L_y^\perp$), dedicated ripple-carry read/write pointers (`pos_1`, `pos_2`) into reply buffers, and a single running parity bit $p \leftarrow p \oplus \pi_{\mathrm{ctz}(s)}$ in `Reconstruct` (using precomputed $\pi_t = h_t \cdot \iota \bmod 2$) plus inverse-BRGC prefix-XOR indexing $G^{-1}(b)$ into $a_1$. Under per-array explicit-address bit-RAM (charging full binary address width on every bit read/write, with no free maintained-address-register assumption), this cuts direct online server work from $O(n^\theta (\log_2 n)^4)$–$O(n^\theta (\log_2 n)^5)$ down to $U(n) = O(n^\theta \log_2 n \log_2(\log_2 n + 2))$ (and $O(n^\theta (\log_2 n)^2)$ under uniform single-address-space $O(\log_2 n)$-per-access bit-RAM), and cuts direct client work to $L(n) = O(n^\theta \log_2 n)$ (and $O(n^\theta (\log_2 n)^2)$ under uniform single-address-space bit-RAM).
  2. **Unpadded exact $n$-bit raw storage on Server 1:** Server 1 stores only the exact $n$ bits of $DB$ ($|D'_1| = n$) and handles indices $x \ge n$ by virtual zero-padding without persistent probes, reducing combined persistent storage from $3N$ (up to $6n$) to $n + 2N < 5n$ bits with $S(n) = \max(|D'_1|, |D'_2|) = 2N < 4n = O(n)$.
  3. **Strict bit-RAM preprocessing $P(n) = O(n (\log_2 n)^2)$:** tightens `fa14dc60`'s $O(n(\log_2 n)^3)$ accounting via an explicit bit-RAM analysis of the $m$-pass in-place $\mathbb{F}_3$ butterfly without assuming unit-cost consumption of unchanged address registers.
  4. **Clean asymptotic envelopes (no negative logarithmic power artifact) and an independent 123-term Machin-like integer certificate:** declares clean machine-readable envelopes $T, C, U, L = O(n^\alpha)$, $S = O(n)$, $P = O(n(\log_2 n)^2)$ (matching the exact 64-digit growth index $\alpha$ without $(\log_2 n)^{-10000}$), backed by a new 123-term Machin-like $\operatorname{artanh}(1/19), \operatorname{artanh}(1/49), \operatorname{artanh}(1/161)$ exact integer recurrence in Section 8 and `submission/certificate.md`.

---

## 1. Notation, Parameters, and Explicit-Address Bit-RAM Model

Fix an integer $n \ge 2$ and a database $DB \in \{0, 1\}^n$ indexed by $i \in [n] = \{1, \dots, n\}$. All logarithms are base $2$ unless written $\ln$ (natural logarithm).

### 1.1 Domain, Virtual Padding, and Vector Operations
- Let $m = \lceil \log_2 n \rceil \ge 1$ and $N = 2^m$, so $n \le N < 2n$ and $\log_2 n \le m < \log_2 n + 1 \le 2 \log_2 n$.
- Identify each integer $x \in \{0, \dots, N-1\}$ with its $m$-bit binary vector $\mathrm{bin}_m(x) \in \mathbb{F}_2^m$ (least-significant bit at index $0$). For target index $i \in [n]$, write $\iota = \mathrm{bin}_m(i - 1) \in \mathbb{F}_2^m$.
- Define the virtual zero-padded function $DB_{\mathrm{pad}} : \mathbb{F}_2^m \to \{0, 1\}$ by
  $$
  DB_{\mathrm{pad}}[\mathrm{bin}_m(x)] = \begin{cases} DB[x + 1] & \text{if } 0 \le x < n, \\ 0 & \text{if } n \le x < N. \end{cases}
  $$
  Server 1 does **not** store the $N - n$ padding zeros; it stores only $D'_1[x] = DB[x+1]$ for $0 \le x < n$ and evaluates $DB_{\mathrm{pad}}[x]$ via an explicit comparison $x < n$.
- For $u, x \in \mathbb{F}_2^m$, write $u \oplus x$ for bitwise XOR, $u \cdot x = \sum_{j=0}^{m-1} u_j x_j \bmod 2$ for the $\mathbb{F}_2$ inner product, $u * x$ for bitwise AND ($(u * x)_j = u_j x_j$), $\mathbf{1} = (1, \dots, 1) \in \mathbb{F}_2^m$, $\mathrm{supp}(x) = \{j \in \{0, \dots, m-1\} : x_j = 1\}$, and $\mathrm{wt}(x) = |\mathrm{supp}(x)|$. For a linear subspace $L \subseteq \mathbb{F}_2^m$, write $L^\perp = \{u \in \mathbb{F}_2^m : u \cdot z = 0 \text{ for all } z \in L\}$.

### 1.2 Public Code Dimension $d$
Define the public integer
$$
d = \max\left\{t \in \mathbb{Z}_{\ge 0} : 2^{2t} \cdot 3^m \le 2^{2m}\right\}. \tag{1}
$$
Since $3^m < 4^m = 2^{2m}$ for all $m \ge 1$, the set in (1) contains $t = 0$ and is bounded above by $m - 1$, so $d \in \{0, 1, \dots, m - 1\}$ is uniquely defined for every $n \ge 2$. Specifically, $d = 0$ for $1 \le m \le 4$ ($2 \le n \le 16$) and $d \ge 1$ for $m \ge 5$ ($n \ge 17$). By maximality of $d$,
$$
2^{2d} \cdot 3^m \le 2^{2m} < 2^{2(d+1)} \cdot 3^m,
$$
which gives both
$$
2^d \le \left(\frac{2}{\sqrt{3}}\right)^m, \qquad 2^{2d} \le \left(\frac{4}{3}\right)^m, \qquad \text{and} \qquad 2^{m - d} < 2 \cdot 3^{m/2} = 2 N^\theta < 2(2n)^\theta < 4 n^\theta. \tag{2}
$$
Moreover, since $2^{2m - 2d} \ge 3^m$, we have $2^{m - d} \ge 3^{m/2}$, while $(2^d - 1)(3/2)^m < 2^d (3/2)^m = 2^{m - d} \cdot \frac{2^{2d} 3^m}{2^{2m}} \le 2^{m - d}$.

### 1.3 $\mathbb{F}_3$ Walsh–Hadamard Transform
Define $W : \mathbb{F}_2^m \to \mathbb{F}_3 = \{0, 1, 2\}$ by
$$
W(u) = \sum_{x \in \mathbb{F}_2^m} (-1)^{u \cdot x} DB_{\mathrm{pad}}[x] \bmod 3, \tag{3}
$$
where $DB_{\mathrm{pad}}[x] \in \{0, 1\} \subset \mathbb{F}_3$ and $(-1)^0 = 1$, $(-1)^1 = 2 \equiv -1 \pmod 3$. Each residue $W(u) \in \{0, 1, 2\}$ is encoded in exactly $2$ persistent bits (`00` for $0$, `01` for $1$, `10` for $2$), stored consecutively at bit addresses $2u$ and $2u + 1$ in Server 2's $2N$-bit persistent array $D'_2$.

### 1.4 Explicit-Address Bit-RAM Cost Model
We charge all computation (`P`, `U`, `L`) in the **strict explicit-address bit-RAM model** required by `rules.md`, explicitly tracking both per-array addressing and single-address-space charging:
- Every elementary Boolean operation on single bits costs $1$ bit operation.
- Every allocated memory array $M$ (persistent or transient) of $L \ge 1$ bits is indexed by an explicit binary address of width $w(L) = \lceil \log_2 \max(2, L) \rceil$ bits.
- **Dedicated address-register consumption rule:** An array access `M[addr]` directly consumes the $w(L)$ bits of its dedicated $w(L)$-bit address register (matching uniform Boolean-circuit / multi-tape RAM bit cost) at cost $O(w(L))$ bit operations per single-bit read or write. No free maintained-address-register read/write or unit-cost multi-bit word arithmetic is assumed; every bit access charges its full address width $O(w(L))$. Random bit-indexed reads/writes inside an $L$-bit array (including reading/flipping a bit at a variable position $j$ inside a $w$-bit register) likewise charge $O(w(L))$ bit operations per bit.
- Specifically, under **per-array explicit-address bit-RAM**:
  - Access to persistent arrays $D'_1$ ($n$ bits), $D'_2$ ($2N$ bits), input $DB$ ($n$ bits), and reply buffers $a_1, a_2$ (length $\le 2N + 1$ bits) uses address width $\le m + 2$, costing $O(m)$ bit operations per bit access.
  - Access to transient arrays of size $O(m)$ or $O(m^2)$ bits (vectors $r, y, \iota, x_{\mathrm{addr}}, u, c(v)$, ripple counters $k, s$, pointers $\mathrm{pos}_1, \mathrm{pos}_2$, padded index list $Z_v$, RREF matrix $R$, padded basis table $H$, and parity vector $\pi$) uses explicit address width $O(\log_2(m + 2))$ bits, costing $O(\log_2(m + 2))$ bit operations per bit access.
  - Access to the transient potential array $W_{\mathrm{pot}}$ in `BuildGenerator` (size $< (m + 1) 2^d$ bits) uses address width $O(m)$ bits, costing $O(m)$ bit operations per bit access.
- **Uniform single-address-space robustness:** Under the coarser single-address-space convention that charges uniform $O(m)$ bit operations for every bit access even inside $O(m^2)$-bit local scratch arrays, we verify in Section 7 that $P(n) = O(n (\log_2 n)^2)$ still holds identically and the direct online bounds remain $U(n), L(n) = O(n^\theta (\log_2 n)^2)$, yielding the exact same machine-readable envelopes $U(n), L(n) = O(n^\alpha)$ cleanly.

---

## 2. Binary Reflected Gray Code (BRGC) Lemmas

For any integer width $w \ge 1$ and $k \in \{0, 1, \dots, 2^w - 1\}$, define the $w$-bit **Binary Reflected Gray Code** map $G_w : \{0, \dots, 2^w - 1\} \to \{0, \dots, 2^w - 1\}$ by
$$
G_w(k) = k \oplus \lfloor k / 2 \rfloor, \tag{4}
$$
where $\oplus$ is bitwise XOR on $w$-bit integers (bit $t$ of $G_w(k)$ is $k_t \oplus k_{t+1}$ for $0 \le t \le w - 2$, and bit $w - 1$ is $k_{w-1}$). For $k \ge 1$, let $\mathrm{ctz}(k) = \max\{t \ge 0 : 2^t \mid k\} \in \{0, \dots, w - 1\}$ denote the number of trailing zero bits of $k$.

**Lemma 1 (BRGC Bijection, Single-Bit Step, Inverse, and Ripple-Carry Cost).** For every integer $w \ge 1$:
1. *(Bijection and prefix-XOR inverse.)* $G_w$ is a bijection on $\{0, \dots, 2^w - 1\}$ with $G_w(0) = 0$. Given $b = G_w(k)$ with bits $b_{w-1}, \dots, b_0$, the unique preimage $k = G_w^{-1}(b)$ has bits
   $$
   k_{w-1} = b_{w-1}, \qquad k_t = k_{t+1} \oplus b_t \quad (t = w - 2, w - 3, \dots, 0). \tag{5}
   $$
2. *(Single-bit transition.)* For every $k \in \{1, \dots, 2^w - 1\}$,
   $$
   G_w(k) \oplus G_w(k - 1) = 2^{\mathrm{ctz}(k)}. \tag{6}
   $$
3. *(Ripple-carry counter and companion position index.)* Maintaining a binary counter initialized to $k = 0$ (with a carry-out bit at position $w$ when incrementing through $2^w$) and incrementing $k \leftarrow k + 1$ for $k = 1, \dots, M$ ($M \ge 1$) by scanning from bit $0$ upward, flipping every trailing `1` bit to `0` until flipping the first `0` bit at position $t$ to `1`, produces $t = \mathrm{ctz}(k)$ directly at step $k$. Across all $M$ increments, the total number of counter bits read and flipped is
   $$
   \sum_{k=1}^{M} (\mathrm{ctz}(k) + 1) = \sum_{j \ge 0} \left\lfloor \frac{M}{2^j} \right\rfloor < 2M \tag{7}
   $$
   (in particular, $2^{w+1} - 2 - w$ for $M = 2^w - 1$ and $2^{w+1} - 1 < 2 \cdot 2^w$ for $M = 2^w$). Moreover, maintaining a companion binary bit-position index $\beta$ initialized to $0$ and updated at step $k$ by ripple-incrementing $\beta$ from $0$ to $r = \mathrm{ctz}(k)$ and ripple-decrementing $\beta$ back from $r$ to $0$ performs $2 \sum_{j=1}^r (\mathrm{ctz}(j) + 1) \le 4r$ bit updates to $\beta$ at step $k$, hence $< 4M$ total bit updates to $\beta$ and strictly $< 6M$ combined bit updates to counter and index across $k = 1, \dots, M$ (and likewise $< 6M$ when initialized to $1$ and incremented across $k = 2, \dots, M$).

*Proof.*
1. From $b_{w-1} = k_{w-1}$ and $b_t = k_t \oplus k_{t+1}$ for $0 \le t \le w - 2$, downward induction recovers $k_t = k_{t+1} \oplus b_t$ uniquely; hence $G_w$ is injective on a finite set of size $2^w$, therefore bijective with inverse (5). Clearly $G_w(0) = 0 \oplus 0 = 0$.
2. Let $t = \mathrm{ctz}(k) \in \{0, \dots, w - 1\}$. Then $k$ ends in $10^t$ in binary while $k - 1$ ends in $01^t$, and their higher bits coincide. Therefore $k \oplus (k - 1) = 2^{t+1} - 1$ and $\lfloor k / 2 \rfloor \oplus \lfloor (k - 1) / 2 \rfloor = 2^t - 1$. XORing these two identities yields $G_w(k) \oplus G_w(k - 1) = (2^{t+1} - 1) \oplus (2^t - 1) = 2^t$.
3. When incrementing $k - 1$ (ending in $01^t$) to $k$ (ending in $10^t$), the carry propagates through the $t$ trailing `1`-bits at positions $0, \dots, t - 1$ and stops at position $t = \mathrm{ctz}(k)$, touching $t + 1$ bits. Since $\mathrm{ctz}(k) + 1 = \sum_{j \ge 0} \mathbf{1}_{2^j \mid k}$, swapping the order of summation gives $\sum_{k=1}^{M} (\mathrm{ctz}(k) + 1) = \sum_{j \ge 0} \lfloor M / 2^j \rfloor < M \sum_{j=0}^{\infty} 2^{-j} = 2M$ (strict because the tail $j > \lfloor \log_2 M \rfloor$ is strictly positive), and similarly $\sum_{k=1}^{M} \mathrm{ctz}(k) = \sum_{j \ge 1} \lfloor M / 2^j \rfloor < M$. At step $k$ with $r = \mathrm{ctz}(k)$, incrementing $\beta$ from $j - 1$ to $j$ touches $\mathrm{ctz}(j) + 1$ bits, and decrementing $\beta$ from $j$ to $j - 1$ propagates borrow through the exact same $\mathrm{ctz}(j)$ trailing `0`-bits and flips bit $\mathrm{ctz}(j)$, touching $\mathrm{ctz}(j) + 1$ bits. By the same bound applied to $r$, the index bit updates at step $k$ are $2 \sum_{j=1}^r (\mathrm{ctz}(j) + 1) = 2 \sum_{p \ge 0} \lfloor r / 2^p \rfloor \le 4r$ (zero if $r = 0$, strictly $< 4r$ if $r \ge 1$). Summing over $k = 1, \dots, M$ yields $\le 4 \sum_{k=1}^{M} \mathrm{ctz}(k) < 4M$ index bit updates and $< 2M + 4M = 6M$ combined bit updates. Omitting $k = 1$ (when starting from $1$ and advancing to $M$) only reduces the nonnegative sum, keeping it $< 6M$. $\square$

---

## 3. Deterministic Code Construction and Codeword-Zero Blocks

For $d = 0$, the generator matrix $G$ is empty and there are no nonzero messages $v$. For $d \ge 1$, we construct a public deterministic binary generator matrix $G \in \mathbb{F}_2^{m \times d}$ with rows $g_0, \dots, g_{m-1} \in \mathbb{F}_2^d$, encoding each $v \in \mathbb{F}_2^d$ as $c(v) = Gv \in \mathbb{F}_2^m$ with $c(v)_j = g_j \cdot v \bmod 2$. Define the potential
$$
\Phi(G) = \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} 2^{-\mathrm{wt}(c(v))}. \tag{8}
$$

**Algorithm `BuildGenerator(m, d)`.**
- If $d = 0$, return the empty matrix.
- Identify each $v \in \{1, \dots, 2^d - 1\}$ and each candidate row $g \in \{0, \dots, 2^d - 1\}$ with its $d$-bit vector $\mathrm{bin}_d(\cdot) \in \mathbb{F}_2^d$.
- Allocate a transient integer array $W_{\mathrm{pot}}[1..2^d - 1]$ where each entry has fixed width $m + 1$ bits (sufficient since $W_{\mathrm{pot}}[v] \le 2^m$ throughout). Initialize $W_{\mathrm{pot}}[v] = 1$ for all $v$.
- For stage $j = 0, 1, \dots, m - 1$:
  - For each candidate row $g \in \{0, \dots, 2^d - 1\}$, compute the exact $(m + d + 1)$-bit integer score
    $$
    S_j(g) = \sum_{v=1}^{2^d - 1} W_{\mathrm{pot}}[v] \cdot \bigl(2 - (g \cdot v \bmod 2)\bigr).
    $$
  - Choose $g_j \in \{0, \dots, 2^d - 1\}$ minimizing $S_j(g)$, breaking ties by choosing the smallest integer $g$.
  - Update $W_{\mathrm{pot}}[v] \leftarrow W_{\mathrm{pot}}[v] \cdot \bigl(2 - (g_j \cdot v \bmod 2)\bigr)$ for every $v \in \{1, \dots, 2^d - 1\}$.
- Return $G$ (stored as an $m \times d$ bit array).

**Lemma 2 (Potential Bound, Injectivity, and Raw-List Length).** For every $m \ge 1$ and $d \ge 1$ satisfying (1), `BuildGenerator(m, d)` produces $G \in \mathbb{F}_2^{m \times d}$ with
$$
\Phi(G) \le (2^d - 1)\left(\frac{3}{4}\right)^m < 1, \tag{9}
$$
every $v \in \mathbb{F}_2^d \setminus \{0\}$ has $\mathrm{wt}(c(v)) \ge 1$ (so $v \mapsto c(v)$ is injective), and the concatenated raw-list length satisfies
$$
A := \sum_{v=1}^{2^d - 1} 2^{m - \mathrm{wt}(c(v))} = 2^m \Phi(G) \le (2^d - 1)\left(\frac{3}{2}\right)^m < 2^{m - d} < 2 \cdot 3^{m/2} < 4 n^\theta. \tag{10}
$$

*Proof.* After $j \in \{0, \dots, m\}$ rows are fixed, let $\mathrm{wt}_j(c(v)) = \sum_{t=0}^{j-1} (g_t \cdot v \bmod 2)$. By induction on $j$, $W_{\mathrm{pot}}[v] = 2^{j - \mathrm{wt}_j(c(v))} \in \{1, \dots, 2^j\}$. Set $\Psi_j = 2^{-j}(3/4)^{m-j} \sum_{v=1}^{2^d-1} W_{\mathrm{pot}}[v]$. At $j = 0$, $\Psi_0 = (2^d - 1)(3/4)^m$; at $j = m$, $\Psi_m = \Phi(G)$. For each fixed $v \ne 0$, the nonzero linear functional $g \mapsto g \cdot v \bmod 2$ takes values $0$ and $1$ equally often ($2^{d-1}$ times each) over $g \in \mathbb{F}_2^d$, so $\frac{1}{2^d} \sum_{g \in \mathbb{F}_2^d} (2 - (g \cdot v \bmod 2)) = \frac{3}{2}$. Summing over $v$ gives $\frac{1}{2^d} \sum_g S_j(g) = \frac{3}{2} \sum_{v=1}^{2^d - 1} W_{\mathrm{pot}}[v]$. Since $g_j$ minimizes $S_j(g)$, the updated sum satisfies $\sum_v W_{\mathrm{pot}}^{\text{new}}[v] = S_j(g_j) \le \frac{3}{2} \sum_v W_{\mathrm{pot}}[v]$, whence $\Psi_{j+1} \le 2^{-(j+1)}(3/4)^{m-j-1} \cdot \frac{3}{2}\sum_v W_{\mathrm{pot}}[v] = \Psi_j$. By induction, $\Phi(G) = \Psi_m \le \Psi_0 = (2^d - 1)(3/4)^m$.

From (1), $2^{2d} 3^m \le 2^{2m}$, so $(2^d (3/4)^m)^2 = \frac{2^{2d} 3^m}{2^{2m}} \cdot (3/4)^m \le (3/4)^m < 1$, giving $\Phi(G) < 2^d(3/4)^m < 1$. Because every summand $2^{-\mathrm{wt}(c(v))}$ is positive and strictly less than $1$, every $v \ne 0$ has $\mathrm{wt}(c(v)) \ge 1$. Finally,
$$
A = 2^m \Phi(G) \le (2^d - 1)\left(\frac{3}{2}\right)^m < 2^d \left(\frac{3}{2}\right)^m = 2^{m - d} \cdot \frac{2^{2d} 3^m}{2^{2m}} \le 2^{m - d},
$$
and the last two inequalities in (10) follow directly from (2). $\square$

**Codeword-zero blocks in BRGC order.** For each $v \in \{1, \dots, 2^d - 1\}$, let $Z_v = (j_0 < j_1 < \dots < j_{s_v - 1})$ be the sorted list of zero positions of $c(v)$, where $s_v = |Z_v| = m - \mathrm{wt}(c(v)) \in \{0, \dots, m - 1\}$. Define the subcube
$$
B_v = \{x \in \mathbb{F}_2^m : x * c(v) = 0\}, \qquad |B_v| = 2^{s_v}.
$$
For $b \in \{0, \dots, 2^{s_v} - 1\}$, let $\mathrm{expand}_v(b) \in B_v$ place bit $t$ of $b$ at coordinate $j_t \in Z_v$ ($0 \le t < s_v$) and $0$ elsewhere; conversely, for $x \in B_v$, let $\mathrm{rank}_v(x) = \sum_{t=0}^{s_v - 1} x_{j_t} 2^t \in \{0, \dots, 2^{s_v} - 1\}$. (When $s_v = 0$, i.e., $c(v) = \mathbf{1}$ and $Z_v = \emptyset$, which occurs, for instance, when $d = 1$ and $5 \le m \le 9$, we have $B_v = \{0\}$, $|B_v| = 1$, $\mathrm{expand}_v(0) = 0$, and $\mathrm{rank}_v(0) = 0$.) Define the **BRGC ordering** of $B_v$ by
$$
\mathrm{gray\_expand}_v(k) = \begin{cases} 0 & \text{if } s_v = 0 \text{ and } k = 0, \\ \mathrm{expand}_v(G_{s_v}(k)) & \text{if } s_v \ge 1 \text{ and } 0 \le k < 2^{s_v}. \end{cases} \tag{11}
$$
By Lemma 1, $\mathrm{gray\_expand}_v$ is a bijection $\{0, \dots, 2^{s_v} - 1\} \to B_v$, starting at $\mathrm{gray\_expand}_v(0) = 0$, and for $s_v \ge 1$ and every $k \in \{1, \dots, 2^{s_v} - 1\}$,
$$
\mathrm{gray\_expand}_v(k) \oplus \mathrm{gray\_expand}_v(k - 1) = e_{j_{\mathrm{ctz}(k)}}, \tag{12}
$$
where $e_j \in \mathbb{F}_2^m$ is the $j$-th standard basis vector. The unique BRGC position of any $x \in B_v$ is $k = G_{s_v}^{-1}(\mathrm{rank}_v(x))$ when $s_v \ge 1$ (and $k = 0$ when $s_v = 0$).

---

## 4. The Five Uniform Protocol Algorithms

The protocol is uniform, single-round, deterministic in setup and server answering, and uses a stateless client with $m$ fresh unbiased random bits per query and zero server-to-server online communication.

1. **`Preprocess(n, DB)`.**
   - Compute $m = \lceil \log_2 n \rceil$ and $N = 2^m$.
   - Allocate Server 1's persistent $n$-bit array $D'_1[0..n-1]$ and copy $D'_1[x] \leftarrow DB[x+1]$ for $x = 0, \dots, n - 1$. (**Exact $n$ bits; no zero-padding stored.**)
   - Allocate Server 2's persistent $2N$-bit array $D'_2$ representing $N$ two-bit residues $W[0..N-1] \in \{0, 1, 2\}^N$. Initialize $W[x] \leftarrow DB[x+1]$ (encoding `00` or `01`) for $0 \le x < n$ and $W[x] \leftarrow 0$ (`00`) for $n \le x < N$.
   - Execute the standard in-place $m$-pass $\mathbb{F}_3$ Walsh–Hadamard butterfly: for pass $s = 0, 1, \dots, m - 1$ and every $x \in \{0, \dots, N-1\}$ whose bit $s$ equals $0$, set $x' = x \oplus 2^s$, read the two 2-bit residues $a = W[x]$ and $b = W[x']$, and write $W[x] \leftarrow (a + b) \bmod 3$ and $W[x'] \leftarrow (a - b) \bmod 3$. By standard induction on $s$, after pass $s$, $W[u] = \sum_{x \in \{0,1\}^m : x_{>s} = u_{>s}} (-1)^{\sum_{t=0}^s u_t x_t} DB_{\mathrm{pad}}[x] \bmod 3$; hence after pass $m - 1$, $W$ equals (3) identically.
   - Discard $DB$ and all temporary state. The public parameter $n$ is supplied on every query (even storing $n$ explicitly would add only $O(\log_2 n)$ bits).

2. **`Query(n, i)`.**
   - Compute $m = \lceil \log_2 n \rceil$ and $\iota = \mathrm{bin}_m(i - 1) \in \mathbb{F}_2^m$.
   - Sample $r \leftarrow \mathbb{F}_2^m$ uniformly at random ($m$ independent unbiased coins) and compute $y = \iota \oplus r$.
   - Send $q_1 = r$ ($m$ bits) to Server 1 and $q_2 = y$ ($m$ bits) to Server 2.
   - Keep transient state $st = (\iota, r, y)$ only for `Reconstruct`; retain nothing across queries.

3. **`Answer_1(n, D'_1, q_1)`.** *(Raw server; receives $r = q_1$.)*
   - Compute $m, d$ from $n$. If $d = 0$, return the empty bit string ($0$ bits, $0$ probes).
   - Run `BuildGenerator(m, d)` in transient memory. Perform a pre-pass over $v = 1, \dots, 2^d - 1$, computing $c(v) = Gv$ and $s_v = m - \mathrm{wt}(c(v))$, to accumulate the exact total reply length $A = \sum_{v=1}^{2^d - 1} 2^{s_v}$ (since $A < 2^{m-d} < N$, $A$ fits in $m$ bits). Allocate the exact reply buffer $a_1[0..A-1]$ and initialize an $m$-bit ripple-carry write pointer $\mathrm{pos}_1 \leftarrow 0$.
   - Let $w_Z = 2^{\lceil \log_2 \lceil \log_2(m+2) \rceil \rceil} = O(\log_2(m+2))$ be the power-of-$2$ bit width used to store each entry of $Z_v$ (so accessing entry $Z_v[t]$ uses pure bit concatenation of $t$ and the $\log_2 w_Z$ intra-entry offset bits, with zero multiplication).
   - For $v = 1, 2, \dots, 2^d - 1$ in order:
     - Compute $c(v) = Gv \in \mathbb{F}_2^m$ and store the sorted zero-position list $Z_v = (j_0 < \dots < j_{s_v - 1})$ of length $s_v = m - \mathrm{wt}(c(v))$ in $s_v \cdot w_Z$ bits.
     - Initialize the dedicated $m$-bit address register $x_{\mathrm{addr}} \leftarrow r$ (corresponding to $k = 0$, $\mathrm{gray\_expand}_v(0) = 0$).
     - **Step $k = 0$:** Compare $x_{\mathrm{addr}} < n$. If $x_{\mathrm{addr}} < n$, probe the single persistent bit $D'_1[x_{\mathrm{addr}}]$ and write it to $a_1[\mathrm{pos}_1]$; otherwise perform $0$ persistent probes and write `0` to $a_1[\mathrm{pos}_1]$. Ripple-increment $\mathrm{pos}_1$ by $1$ (omitted after the final bit of the final block).
     - **Steps $k = 1, \dots, 2^{s_v} - 1$ (executed only when $s_v \ge 1$):** Allocate an $(s_v + 1)$-bit ripple counter initialized to $0$ (bit $s_v$ serves as carry-out termination flag) and a $\lceil \log_2(m+2) \rceil$-bit index register $t$ initialized to $0$. Repeat until carry-out sets bit $s_v$ of the counter:
       - Ripple-increment the counter from bit $0$ upward while incrementing $t$ by $1$ on each trailing `1`-bit flipped to `0`, stopping at the first `0`-bit flipped to `1` (producing $t = \mathrm{ctz}(k)$). If $t = s_v$ (carry-out), exit the block loop.
       - Read $j_t = Z_v[t]$ and flip single bit $j_t$ of $x_{\mathrm{addr}}$: $x_{\mathrm{addr}}[j_t] \leftarrow 1 \oplus x_{\mathrm{addr}}[j_t]$. Reset $t$ back to $0$ by decrementing $t$ down to $0$.
       - Compare $x_{\mathrm{addr}} < n$. If $x_{\mathrm{addr}} < n$, probe $D'_1[x_{\mathrm{addr}}]$ and write it to $a_1[\mathrm{pos}_1]$; otherwise perform $0$ persistent probes and write `0` to $a_1[\mathrm{pos}_1]$. Ripple-increment $\mathrm{pos}_1$ by $1$ (omitted after the final bit).
   - Return $a_1$ (a 0-indexed bit string of exact length $A$, keeping and charging every block including any repeated addresses across distinct blocks $v$).

4. **`Answer_2(n, D'_2, q_2)`.** *(Walsh server; receives $y = q_2$.)*
   - Compute $m, d$ from $n$ and run `BuildGenerator(m, d)` in transient memory.
   - If $d \ge 1$, scan $v = 1, \dots, 2^d - 1$, compute $c(v) = Gv$, and test whether $y * c(v) = 0$. If any $v \ge 1$ satisfies $y * c(v) = 0$ (the **exceptional branch**, i.e., $y \in \bigcup_{v \ne 0} B_v$), perform **zero** persistent probes and return the 1-bit reply $a_2 = \texttt{0}$.
   - Otherwise (the **full-rank branch**: either $d = 0$, or $d \ge 1$ and $y * c(v) \ne 0$ for all $v \ne 0$):
     - Compute the canonical basis $h_0, \dots, h_{m-d-1} \in \mathbb{F}_2^m$ of $L_y^\perp$ (where $L_y = \{y * c(v) : v \in \mathbb{F}_2^d\}$, with $L_y = \{0\}$ when $d = 0$):
       - If $d = 0$, set $h_t = e_t$ for $t = 0, \dots, m - 1$, and store $h_0, \dots, h_{m-1}$ in the same padded $m \times w_H$ binary basis array $H$ with $w_H = 2^{\lceil \log_2 m \rceil} < 2m$ (padded with $0$s in columns $m, \dots, w_H - 1$).
       - If $d \ge 1$, form the $d \times m$ binary matrix $B_y$ with rows $b_a = y * c(e_a)$ ($a = 0, \dots, d - 1$, where $e_a$ is the $a$-th standard basis vector of $\mathbb{F}_2^d$). By Lemma 3 below, $\mathrm{rank}(B_y) = d$. Compute its unique reduced row echelon form (RREF) $R \in \mathbb{F}_2^{d \times m}$ with pivot columns $p_0 < \dots < p_{d-1}$ and complementary free columns $f_0 < \dots < f_{m-d-1}$. Let $w_H = 2^{\lceil \log_2 m \rceil} < 2m$ be the padded power-of-$2$ row width, and store the $(m - d) \times w_H$ binary basis array $H$ whose $t$-th row holds $h_t$ in columns $0, \dots, m - 1$ (padded with $0$s in columns $m, \dots, w_H - 1$, so addressing $H[t, j]$ is pure bit concatenation `(t, j)` with zero multiplication), defined by
         $$
         (h_t)_{f_t} = 1, \qquad (h_t)_{f_{t'}} = 0 \ \ (t' \ne t), \qquad (h_t)_{p_r} = R_{r, f_t} \ \ (0 \le r < d). \tag{13}
         $$
     - Allocate the exact reply buffer $a_2[0..2^{m-d+1}]$, write leading header bit $a_2[0] \leftarrow \texttt{1}$, and initialize a dedicated $(m - d + 2)$-bit ripple-carry write pointer $\mathrm{pos}_2 \leftarrow 1$.
     - Allocate a dedicated $(m + 1)$-bit persistent-address register $\mathrm{addr}_2 = (u, b)$ initialized to $0$ (bits $1..m$ hold $u \in \mathbb{F}_2^m$, bit $0$ holds residue-bit selector $b \in \{0, 1\}$, so $2u$ and $2u + 1$ differ solely in bit $0$).
     - **Step $s = 0$:** Probe $D'_2[\mathrm{addr}_2]$ ($b = 0$) and write to $a_2[\mathrm{pos}_2]$; ripple-increment $\mathrm{pos}_2$; flip bit $0$ of $\mathrm{addr}_2$ ($b = 1$), probe $D'_2[\mathrm{addr}_2]$, write to $a_2[\mathrm{pos}_2]$, flip bit $0$ back to $0$, and ripple-increment $\mathrm{pos}_2$.
     - **Steps $s = 1, \dots, 2^{m-d} - 1$:** Note $m - d \ge 1$ always (since $d \le m - 1$). Allocate an $(m - d + 1)$-bit ripple counter (bit $m - d$ is carry-out termination flag) and a $\lceil \log_2(m+2) \rceil$-bit index register $t$, both initialized to $0$. Repeat until carry-out sets bit $m - d$:
       - Ripple-increment the counter while incrementing $t$, obtaining $t = \mathrm{ctz}(s)$. If $t = m - d$ (carry-out), exit.
       - Update $u \leftarrow u \oplus h_t$ in bits $1..m$ of $\mathrm{addr}_2$ by scanning $j = 0, \dots, m - 1$, reading $H[t, j]$, and XORing into bit $j + 1$ of $\mathrm{addr}_2$. Reset $t$ back to $0$ by decrementing $t$ down to $0$.
       - Probe $D'_2[\mathrm{addr}_2]$ ($b = 0$) and write to $a_2[\mathrm{pos}_2]$; ripple-increment $\mathrm{pos}_2$; flip bit $0$ of $\mathrm{addr}_2$ ($b = 1$), probe $D'_2[\mathrm{addr}_2]$, write to $a_2[\mathrm{pos}_2]$, flip bit $0$ back to $0$, and ripple-increment $\mathrm{pos}_2$ (omitted after final bit).
   - Return $a_2$ (length $1$ bit in the exceptional branch, or $1 + 2^{m - d + 1}$ bits in the full-rank branch).

5. **`Reconstruct(n, i, st, a_1, a_2)`.**
   - Compute $m, d$ from $n$ and run `BuildGenerator(m, d)` in transient memory.
   - **Exceptional branch test:** If $d \ge 1$, scan $v = 1, \dots, 2^d - 1$ maintaining the $m$-bit cumulative block offset $\mathrm{off}(v) = \sum_{v'=1}^{v-1} 2^{s_{v'}}$ (updated via $\mathrm{off}(v+1) = \mathrm{off}(v) + 2^{s_v}$). If $y * c(v) = 0$ for some $v \ge 1$, let $v^*$ be the smallest such $v$: compute $b = \mathrm{rank}_{v^*}(y)$, compute the BRGC step $k = G_{s_{v^*}}^{-1}(b)$ via (5) (with $k = 0$ if $s_{v^*} = 0$), read the single bit $a_1[\mathrm{off}(v^*) + k]$, and output it.
   - **Full-rank branch** (no $v \ge 1$ has $y * c(v) = 0$, including $d = 0$):
     - Recompute the identical canonical basis $h_0, \dots, h_{m-d-1}$ of $L_y^\perp$ via RREF on $B_y$ (or $h_t = e_t$ if $d = 0$).
     - **Parity-bit precomputation:** Allocate an $(m - d)$-bit array $\pi[0..m-d-1]$ and compute
       $$
       \pi_t = h_t \cdot \iota \bmod 2 \qquad (t = 0, \dots, m - d - 1). \tag{14}
       $$
     - **Parity-only BRGC streaming of $a_2$:** Initialize a dedicated $(m - d + 2)$-bit ripple-carry read pointer $\mathrm{pos}_2 \leftarrow 1$ (skipping header bit $a_2[0] = \texttt{1}$), running 1-bit parity $p \leftarrow 0$ (since $u(0) = 0 \implies u(0) \cdot \iota = 0$), and 2-bit $\mathbb{F}_3$ accumulator $\Sigma_{\mathrm{raw}} \leftarrow 0$.
       - **Step $s = 0$:** Read the 2-bit residue $W_0$ via $a_2[\mathrm{pos}_2]$, ripple-increment $\mathrm{pos}_2$, read $a_2[\mathrm{pos}_2]$, ripple-increment $\mathrm{pos}_2$, and set $\Sigma_{\mathrm{raw}} \leftarrow W_0 \bmod 3$.
       - **Steps $s = 1, \dots, 2^{m-d} - 1$:** Allocate an $(m - d + 1)$-bit ripple counter (bit $m - d$ is carry-out termination flag) and a $\lceil \log_2(m+2) \rceil$-bit index register $t$, both initialized to $0$. Repeat until carry-out sets bit $m - d$:
         - Ripple-increment the counter while incrementing $t$, obtaining $t = \mathrm{ctz}(s)$. If $t = m - d$ (carry-out), exit.
         - Read the single bit $\pi[t]$, flip $p \leftarrow p \oplus \pi[t]$, and reset $t$ back to $0$ by decrementing $t$ down to $0$.
         - Read the 2-bit residue $W_s$ via $a_2[\mathrm{pos}_2]$, ripple-increment $\mathrm{pos}_2$, read $a_2[\mathrm{pos}_2]$, ripple-increment $\mathrm{pos}_2$ (omitted after final bit), and update $\Sigma_{\mathrm{raw}} \leftarrow (\Sigma_{\mathrm{raw}} + (-1)^p W_s) \bmod 3$.
     - Set $\sigma = 1$ if $m - d$ is even and $\sigma = 2$ if $m - d$ is odd (so $\sigma \cdot 2^{m-d} \equiv 1 \pmod 3$), and set $\Sigma = \sigma \cdot \Sigma_{\mathrm{raw}} \bmod 3$.
     - **Puncture subtraction:** Initialize $P_{\mathrm{sum}} = 0 \in \mathbb{F}_3$. If $d \ge 1$, scan $v = 1, \dots, 2^d - 1$ maintaining $\mathrm{off}(v)$: compute $x_v = y * (\mathbf{1} \oplus c(v)) \in B_v$, compute $b_v = \mathrm{rank}_v(x_v)$, compute $k_v = G_{s_v}^{-1}(b_v)$ via (5) ($k_v = 0$ if $s_v = 0$), read the single bit $a_1[\mathrm{off}(v) + k_v] \in \{0, 1\}$, and update $P_{\mathrm{sum}} \leftarrow (P_{\mathrm{sum}} + a_1[\mathrm{off}(v) + k_v]) \bmod 3$.
     - Output the low bit of the canonical 2-bit residue $(\Sigma - P_{\mathrm{sum}}) \bmod 3 \in \{0, 1\}$ (whose high bit is `0` and low bit equals $DB[i]$).

---

## 5. Proof of Perfect Correctness ($\Pr = 1$)

Fix any $n \ge 2$, any $DB \in \{0, 1\}^n$, any $i \in [n]$ ($\iota = \mathrm{bin}_m(i - 1)$), and any mask $r \in \mathbb{F}_2^m$, with $y = \iota \oplus r$.

**Lemma 3 (Full Rank and Canonical Basis of $L_y^\perp$).** Assume $d \ge 1$ and $y * c(v) \ne 0$ for all $v \in \mathbb{F}_2^d \setminus \{0\}$. Then the linear map $\phi_y : \mathbb{F}_2^d \to \mathbb{F}_2^m$, $\phi_y(v) = y * c(v)$, is injective, $L_y = \mathrm{Im}(\phi_y)$ has dimension $d$, $B_y$ has full rank $d$, and the vectors $h_0, \dots, h_{m-d-1}$ defined by (13) form a basis of $L_y^\perp$ of size $2^{m - d}$.

*Proof.* Linearity of $v \mapsto c(v) = Gv$ implies $\phi_y(v_1 \oplus v_2) = y * c(v_1 \oplus v_2) = (y * c(v_1)) \oplus (y * c(v_2))$, so $\phi_y$ is $\mathbb{F}_2$-linear and $L_y = \mathrm{rowspace}(B_y)$. Its kernel is $\{v \in \mathbb{F}_2^d : y * c(v) = 0\} = \{0\}$ by hypothesis, so $\mathrm{rank}(B_y) = \dim L_y = d$. The unique RREF $R$ of $B_y$ therefore has $d$ pivot columns $p_0 < \dots < p_{d-1}$ and $m - d$ free columns $f_0 < \dots < f_{m-d-1}$ with $\mathrm{rowspace}(R) = L_y$. For each $t \in \{0, \dots, m - d - 1\}$ and every row $r' \in \{0, \dots, d - 1\}$ of $R$, $(R h_t^T)_{r'} = R_{r', p_{r'}} (h_t)_{p_{r'}} \oplus R_{r', f_t} (h_t)_{f_t} = R_{r', f_t} \oplus R_{r', f_t} = 0$, so $h_t \in \ker(R) = L_y^\perp$. Restricting $h_0, \dots, h_{m-d-1}$ to the free columns yields $I_{m-d}$, so they are linearly independent and span the $(m - d)$-dimensional space $L_y^\perp$. $\square$

**Lemma 4 (Exact Alignment of BRGC Streams and Virtual Padding).**
1. In `Answer_1`, for every $v \in \{1, \dots, 2^d - 1\}$ and every $k \in \{0, \dots, 2^{s_v} - 1\}$, the bit emitted at index $\mathrm{off}(v) + k$ of $a_1$ equals $DB_{\mathrm{pad}}[r \oplus \mathrm{gray\_expand}_v(k)]$ identically.
2. In the full-rank branch, for every $s \in \{0, \dots, 2^{m-d} - 1\}$, let $u(s) = \bigoplus_{t=0}^{m-d-1} (G_{m-d}(s))_t h_t \in L_y^\perp$. Then $s \mapsto u(s)$ is a bijection $\{0, \dots, 2^{m-d} - 1\} \to L_y^\perp$; the $s$-th residue $W_s$ emitted by `Answer_2` equals $W(u(s))$; and the running parity bit $p$ at step $s$ of `Reconstruct` equals $u(s) \cdot \iota \bmod 2$.

*Proof.*
1. At $k = 0$, $x_{\mathrm{addr}} = r = r \oplus \mathrm{gray\_expand}_v(0)$. For $s_v \ge 1$ and step $k \ge 1$, flipping bit $j_{\mathrm{ctz}(k)}$ updates $x_{\mathrm{addr}}$ by XORing with $e_{j_{\mathrm{ctz}(k)}}$, so by induction and (12), $x_{\mathrm{addr}} = r \oplus \mathrm{gray\_expand}_v(k)$. Comparing $x_{\mathrm{addr}} < n$ returns $D'_1[x_{\mathrm{addr}}] = DB[x_{\mathrm{addr}} + 1] = DB_{\mathrm{pad}}[x_{\mathrm{addr}}]$ when $x_{\mathrm{addr}} < n$, and returns `0` $= DB_{\mathrm{pad}}[x_{\mathrm{addr}}]$ when $x_{\mathrm{addr}} \ge n$.
2. Because $G_{m-d}$ is a bijection on $\{0, \dots, 2^{m-d} - 1\}$ (Lemma 1) and $h_0, \dots, h_{m-d-1}$ is a basis of $L_y^\perp$ (Lemma 3, and trivially for $d = 0$), $s \mapsto u(s)$ is a bijection onto $L_y^\perp$. At $s = 0$, $u = 0 = u(0)$ and $p = 0 = u(0) \cdot \iota$. For each $s \ge 1$, by (6), $G_{m-d}(s) \oplus G_{m-d}(s - 1) = 2^{\mathrm{ctz}(s)}$, so $u(s) = u(s - 1) \oplus h_{\mathrm{ctz}(s)}$, matching `Answer_2`'s update identically. Taking the $\mathbb{F}_2$ inner product with $\iota$ gives $u(s) \cdot \iota = (u(s - 1) \cdot \iota) \oplus (h_{\mathrm{ctz}(s)} \cdot \iota) = (u(s - 1) \cdot \iota) \oplus \pi_{\mathrm{ctz}(s)} \pmod 2$, matching `Reconstruct`'s single-bit update $p \leftarrow p \oplus \pi_{\mathrm{ctz}(s)}$ identically. $\square$

**Theorem 1 (Perfect Correctness).** For every $n \ge 2$, $DB \in \{0, 1\}^n$, $i \in [n]$, and $r \in \mathbb{F}_2^m$, `Reconstruct` outputs $DB[i]$ with probability $1$.

*Proof.*
- **Case 1 (Exceptional branch: $d \ge 1$ and $\exists v \ge 1$ with $y * c(v) = 0$).** Let $v^*$ be the smallest such $v$. Then $y \in B_{v^*}$, and $k = G_{s_{v^*}}^{-1}(\mathrm{rank}_{v^*}(y))$ satisfies $\mathrm{gray\_expand}_{v^*}(k) = y$. By Lemma 4(1), $a_1[\mathrm{off}(v^*) + k] = DB_{\mathrm{pad}}[r \oplus y] = DB_{\mathrm{pad}}[\iota] = DB[i]$.
- **Case 2 (Full-rank branch: $d = 0$, or $d \ge 1$ and $y * c(v) \ne 0$ for all $v \ne 0$).** By Lemma 4(2) and (3), the sum accumulated in `Reconstruct` is
  $$
  \Sigma_{\mathrm{raw}} \equiv \sum_{u \in L_y^\perp} (-1)^{u \cdot \iota} W(u)
  \equiv \sum_{x \in \mathbb{F}_2^m} DB_{\mathrm{pad}}[x] \sum_{u \in L_y^\perp} (-1)^{u \cdot (x \oplus \iota)} \pmod 3.
  $$
  By $\mathbb{F}_2$-character orthogonality on the linear subspace $L_y^\perp$ (where $(L_y^\perp)^\perp = L_y$), $\sum_{u \in L_y^\perp} (-1)^{u \cdot z}$ equals $|L_y^\perp| = 2^{m - d}$ if $z \in L_y$ and $0$ otherwise (as an integer, hence also modulo $3$). Since $\sigma \cdot 2^{m - d} \equiv 1 \pmod 3$, multiplying by $\sigma$ gives
  $$
  \Sigma \equiv \sigma \cdot \Sigma_{\mathrm{raw}} \equiv \sum_{z \in L_y} DB_{\mathrm{pad}}[\iota \oplus z] \pmod 3.
  $$
  For $d = 0$, $L_y = \{0\}$ and $P_{\mathrm{sum}} = 0$, so $(\Sigma - P_{\mathrm{sum}}) \bmod 3 = DB_{\mathrm{pad}}[\iota] = DB[i]$.
  For $d \ge 1$, by Lemma 3 the map $v \mapsto y * c(v)$ is a bijection $\mathbb{F}_2^d \to L_y$, so
  $$
  \Sigma \equiv DB_{\mathrm{pad}}[\iota] + \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} DB_{\mathrm{pad}}\bigl[\iota \oplus (y * c(v))\bigr] \pmod 3.
  $$
  For every $v \ne 0$, since $\iota = r \oplus y$ and $y \oplus (y * c(v)) = y * (\mathbf{1} \oplus c(v)) = x_v$, we have $\iota \oplus (y * c(v)) = r \oplus x_v$, and $x_v * c(v) = y * (\mathbf{1} \oplus c(v)) * c(v) = 0$, so $x_v \in B_v$. Letting $k_v = G_{s_v}^{-1}(\mathrm{rank}_v(x_v))$, we have $\mathrm{gray\_expand}_v(k_v) = x_v$, so Lemma 4(1) gives $a_1[\mathrm{off}(v) + k_v] = DB_{\mathrm{pad}}[r \oplus x_v]$. Summing over $v \in \mathbb{F}_2^d \setminus \{0\}$ gives $P_{\mathrm{sum}} \equiv \sum_{v \ne 0} DB_{\mathrm{pad}}[\iota \oplus (y * c(v))] \pmod 3$. Therefore $(\Sigma - P_{\mathrm{sum}}) \bmod 3 \equiv DB_{\mathrm{pad}}[\iota] \pmod 3$. Since $DB_{\mathrm{pad}}[\iota] = DB[i] \in \{0, 1\} \subset \{0, 1, 2\}$, the canonical residue mod $3$ equals $DB[i]$ identically. $\square$

---

## 6. Proof of Perfect One-Server Privacy

**Theorem 2 (Perfect One-Server View Privacy).** Fix any $n \ge 2$, any $DB \in \{0, 1\}^n$, any $i, i' \in [n]$, and either server $j \in \{1, 2\}$. Then $\mathrm{View}_j(DB, i) \equiv \mathrm{View}_j(DB, i')$.

*Proof.* `Preprocess(n, DB)` is deterministic and depends solely on $(n, DB)$, so each server's persistent state $D'_j$ is a fixed constant independent of the target index. Both `Answer_1` and `Answer_2` are deterministic functions of $(n, D'_j, q_j)$; hence Server $j$'s entire view — persistent state $D'_j$, received query $q_j$, complete sequence of memory addresses and values probed, every transient computation step, and outgoing reply $a_j$ — is a deterministic function $F_j(n, D'_j, q_j)$ of $q_j$ alone (for fixed $n, DB$). In particular, Server 1's virtual zero-padding branch decisions (`x_addr < n` versus `x_addr >= n`, which govern its exact probe count and probed address transcript) depend solely on $(n, r)$, and Server 2's exceptional-versus-full-rank branch decisions (which govern its probe count $0$ versus $2^{m-d+1}$ and reply length $1$ versus $1 + 2^{m-d+1}$) depend solely on $(n, y)$.
- For Server 1, $q_1 = r$ is uniform on $\mathbb{F}_2^m$ for every $i \in [n]$.
- For Server 2, for any fixed $i \in [n]$ ($\iota = \mathrm{bin}_m(i - 1)$), the translation $r \mapsto \iota \oplus r$ is a bijection on $\mathbb{F}_2^m$, so $q_2 = y = \iota \oplus r$ is also uniform on $\mathbb{F}_2^m$ for every $i \in [n]$.

Because $q_j(i) \equiv q_j(i') \sim \mathrm{Unif}(\mathbb{F}_2^m)$ and $\mathrm{View}_j(DB, i) = F_j(n, D'_j, q_j(i))$, it follows that $\mathrm{View}_j(DB, i) \equiv \mathrm{View}_j(DB, i')$ identically. $\square$

---

## 7. Joint Worst-Case Resource Proofs (`T, S, C, P, U, L`)

Every bound below holds worst-case over all $n \ge 2$, all $DB \in \{0, 1\}^n$, all $i \in [n]$, and all randomness branches $r \in \mathbb{F}_2^m$, for the single parameter choice $m = \lceil \log_2 n \rceil$, $N = 2^m$, and $d$ from (1). Recall $m < 2 \log_2 n$, $N < 2n$, and from (2) and (10), $A < 2^{m - d} < 2 \cdot 3^{m/2} < 4 n^\theta$.

### 7.1 Persistent Storage $S(n) = O(n)$
- Server 1 stores $D'_1$ of exact length $|D'_1| = n$ bits.
- Server 2 stores $D'_2$ of exact length $|D'_2| = 2 N < 4 n$ bits.
- Maximum per server: $S(n) = \max(|D'_1|, |D'_2|) = 2 N < 4 n = O(n)$ (index $1$, well within $O(n(\log_2 n)^2)$). Combined persistent storage across both servers is $|D'_1| + |D'_2| = n + 2 N < 5 n$ bits.

### 7.2 Total Persistent Bit Probes $T(n) = O(n^\theta) = O(n^\alpha)$
- Server 1 probes at most $1$ bit per entry of $a_1$ (and $0$ bits when $x_{\mathrm{addr}} \ge n$), so $T_1 \le A < 2^{m - d}$.
- Server 2 performs $0$ persistent probes in the exceptional branch, and $2 \cdot 2^{m - d} = 2^{m - d + 1}$ persistent bit probes ($2$ bits for each of $2^{m-d}$ residues $W(u)$) in the full-rank branch, so $T_2 \le 2^{m - d + 1}$.
- Total probes: $T(n) = T_1 + T_2 \le A + 2^{m - d + 1} < 3 \cdot 2^{m - d} < 12 n^\theta = O(n^\theta)$. Since $\alpha > \theta$ (Section 8), $n^\theta / n^\alpha = n^{-(\alpha - \theta)} \to 0$, so $T(n) = O(n^\alpha)$ (index $\alpha$). No constant-probe bound is claimed (`constant_probe_bound: null`).

### 7.3 Total Communication $C(n) = O(n^\theta) = O(n^\alpha)$
- Queries: $|q_1| = m$ bits, $|q_2| = m$ bits.
- Replies: $|a_1| = A$ bits; $|a_2| = 1$ bit (exceptional) or $1 + 2^{m - d + 1}$ bits (full-rank).
- Total communication: $C(n) \le 2m + 1 + A + 2^{m - d + 1} < 2m + 1 + 3 \cdot 2^{m - d} = O(n^\theta) = O(n^\alpha)$ (index $\alpha < 9/10$).

### 7.4 Total Preprocessing Work $P(n) = O(n (\log_2 n)^2)$
Under strict explicit-address bit-RAM (Section 1.4), tracking both per-array addressing and uniform single-address-space $O(m)$ charging:
- Computing $m = \lceil \log_2 n \rceil$ and $N = 2^m$ from binary $n$: $O(m^2)$ bit ops.
- Copying $DB[1..n]$ into $D'_1[0..n-1]$: $n$ iterations, each comparing $x < n$ ($O(m \log_2(m+2))$ bit ops under per-array addressing, or $O(m^2)$ under uniform $O(m)$ charging), reading $DB[x+1]$ and writing $D'_1[x]$ at dedicated $m$-bit address register $x$ ($O(m)$ bit ops each), and ripple-incrementing $x$: total $O(n m \log_2(m+2)) \le O(n m^2)$ bit ops (and $O(n m^2)$ under uniform $O(m)$ charging).
- Initializing $D'_2$ ($W[0..N-1]$): $N$ iterations using an $(m + 1)$-bit address register $\mathrm{addr} = (x, b)$ (bits $1..m$ hold $x \in \{0, \dots, N-1\}$, bit $0$ holds residue bit $b \in \{0, 1\}$), terminating via carry-out into bit $m + 1$ of an $(m+2)$-bit register. Each iteration compares $x < n$ ($O(m \log_2(m+2))$ per-array, $O(m^2)$ uniform-$O(m)$), reads $DB[x+1]$ when $x < n$ ($O(m)$), writes $2$ bits of $W[x]$ by flipping bit $0$ of $\mathrm{addr}$ ($O(m)$), and ripple-increments $x$: total $O(N m \log_2(m+2)) \le O(N m^2)$ bit ops (and $O(N m^2)$ under uniform $O(m)$ charging).
- In-place $m$-pass $\mathbb{F}_3$ Walsh–Hadamard butterfly: $m$ passes $s = 0, \dots, m - 1$. In pass $s$, maintain the dedicated $(m + 2)$-bit register $\mathrm{addr} = (\text{carry}, x, b)$ (bits $1..m$ hold $x \in \{0, \dots, N-1\}$, bit $0$ holds residue-bit selector $b \in \{0, 1\}$, and bit $m + 1$ is the carry-out termination flag so no $x < N$ comparison is performed). Advance $x$ via ripple increment using a $\lceil \log_2(m+2) \rceil$-bit bit-position index $\beta$ initialized to $0$: during each increment, increment $\beta$ from $0$ to $\mathrm{ctz}(x)$ while clearing trailing `1`s, flip the stopping `0` bit to `1`, and decrement $\beta$ back to $0$. By Lemma 1(3), the total number of bit updates to $x$ and $\beta$ across the entire pass ($M = N$) is $< 6 N$ ($< 2N$ counter bit updates plus $< 4N$ index bit updates), costing $O(N \log_2(m+2))$ per-array (or $O(N m)$ under uniform $O(m)$ charging — strictly $O(N m)$ per pass, zero $\log_2 m$ blowup). Testing bit $s + 1$ of $\mathrm{addr}$ costs $O(\log_2(m+2))$ per-array (or $O(m)$ uniform-$O(m)$). For each of the $N/2$ indices $x$ with bit $s$ equal to $0$:
  - Flip bit $s + 1$ of $\mathrm{addr}$ in place to form $(x', 0)$ ($x' = x \oplus 2^s$), read $W[x']$ (two bit reads with bit $0$ flipped $0 \to 1 \to 0$), flip bit $s + 1$ back to $(x, 0)$, read $W[x]$ (two bit reads), compute $(a+b) \bmod 3$ and $(a-b) \bmod 3$ in $O(1)$ Boolean gates, write $W[x]$ (two bit writes), flip bit $s + 1$ to $(x', 0)$, write $W[x']$ (two bit writes), and flip bit $s + 1$ back to $(x, 0)$.
  - Each of the $8$ persistent bit accesses into $D'_2$ consumes the dedicated $(m+1)$-bit address register $\mathrm{addr}$ at cost $O(m)$ bit ops per bit, totaling $O(m)$ bit ops per butterfly; the four single-bit flips of bit $s + 1$ and eight flips of bit $0$ cost $O(\log_2(m+2))$ per-array (and $O(m)$ even under uniform $O(m)$ charging).
  - Across $N/2$ butterflies per pass and $m$ passes: $m \cdot (N/2) \cdot O(m) = O(N m^2) = O(n (\log_2 n)^2)$ bit operations.
- Total preprocessing: $P(n) = O(n (\log_2 n)^2)$ bit operations (index $1 \le 3$), valid under both per-array explicit-address bit-RAM and uniform single-address-space $O(m)$ charging.

### 7.5 Total Online Server Bit Work $U(n) = O(n^\theta \log_2 n \log_2(\log_2 n + 2)) = O(n^\alpha)$
First bound the shared online sub-routines:
- **Computing $m, d$:** From binary $n$, $m = \lceil \log_2 n \rceil$ takes $O(m^2)$ bit ops. Computing $3^m$ by $m$ multiplications of an $O(m)$-bit integer by $3$ (via shift-and-add) and finding $d$ via (1) takes $O(m^3)$ bit ops.
- **`BuildGenerator(m, d)` ($d \ge 1$):** $m$ stages; in each stage we iterate over $2^d$ candidate rows $g$ and $2^d - 1$ messages $v$. Computing $g \cdot v \bmod 2$ takes $O(d \log_2(m+2)) \le O(m^2)$ bit ops; reading the $(m+1)$-bit entry $W_{\mathrm{pot}}[v]$ at $O(m)$ per bit and adding $W_{\mathrm{pot}}[v]$ or $2 W_{\mathrm{pot}}[v]$ into the $(m+d+1)$-bit score $S_j(g)$ takes $O(m^2)$ bit ops; updating $W_{\mathrm{pot}}[v]$ takes $O(m^2)$ bit ops. Total bit ops for `BuildGenerator`: $O(m \cdot 2^{2d} \cdot m^2) = O(m^3 \cdot 2^{2d})$.
  By (2), $2^{2d} \le (4/3)^m$, and since $(4/3)^2 / 3 = 16/27 < 2/3$,
  $$
  \frac{m^3 \cdot 2^{2d}}{3^{m/2}} \le m^3 \left(\frac{16}{27}\right)^{m/2} \xrightarrow{m \to \infty} 0,
  $$
  so `BuildGenerator(m, d)` uses $o(3^{m/2}) = o(n^\theta)$ bit ops (and similarly every $O(m^3 2^d)$ and $O(m^4)$ overhead below is $o(n^\theta)$).

Now bound each server's online bit work under per-array explicit-address bit-RAM (noting uniform single-address-space $O(m)$ charging in parentheses):
- **Server 1 (`Answer_1`):**
  - If $d = 0$: $O(m^2)$ bit ops.
  - If $d \ge 1$: `BuildGenerator` takes $o(n^\theta)$ bit ops. The pre-pass computing $A = \sum_{v=1}^{2^d - 1} 2^{s_v}$ over $v = 1, \dots, 2^d - 1$ takes $O(m^3 2^d) = o(n^\theta)$ bit ops. Across the entire reply $a_1[0..A-1]$, by Lemma 1(3) the dedicated $m$-bit ripple-carry write pointer $\mathrm{pos}_1$ and its companion bit-position index perform $< 6A$ combined bit updates, costing $O(A \log_2(m+2))$ per-array (or $O(A m)$ uniform-$O(m)$). For each $v \in \{1, \dots, 2^d - 1\}$:
    - Computing $c(v) = Gv$ and storing padded $Z_v$ (entry width $w_Z = O(\log_2(m+2))$) takes $O(m^3)$ bit ops; summed over $2^d - 1$ messages this is $O(m^3 2^d) = o(n^\theta)$.
    - Initializing $x_{\mathrm{addr}} \leftarrow r$ takes $O(m \log_2(m+2))$ bit ops.
    - Across steps $k = 0, \dots, 2^{s_v} - 1$ (terminating via carry-out into bit $s_v$):
      - When $s_v \ge 1$, by Lemma 1(3), all ripple increments of the $(s_v + 1)$-bit counter (including carry-out at $2^{s_v}$) and matching increment/decrement updates of the $\lceil \log_2(m+2) \rceil$-bit index $t$ perform $< 6 \cdot 2^{s_v}$ combined bit updates, costing $O(2^{s_v} (\log_2(m+2))^2) = o(2^{s_v} m)$ per-array (and $O(2^{s_v} m \log_2(m+2)) \le O(2^{s_v} m^2)$ uniform-$O(m)$).
      - At each step $k \ge 1$: reading $j_t = Z_v[t]$ (pure bit concatenation into $s_v \cdot w_Z$ bits) and flipping bit $j_t$ of $x_{\mathrm{addr}}$ costs $O((\log_2(m+2))^2)$ per-array (and $O(m \log_2(m+2))$ uniform-$O(m)$).
      - At each step $k \ge 0$: comparing $x_{\mathrm{addr}} < n$ (scanning $m$ bits) costs $O(m \log_2(m+2))$ per-array (and $O(m^2)$ uniform-$O(m)$); probing $D'_1[x_{\mathrm{addr}}]$ when $x_{\mathrm{addr}} < n$ consumes dedicated register $x_{\mathrm{addr}}$ at cost $O(m)$; writing $1$ bit to $a_1[\mathrm{pos}_1]$ consumes dedicated register $\mathrm{pos}_1$ at cost $O(m)$.
    - Total per block $B_v$: $O(m^3 + 2^{s_v} \cdot m \log_2(m+2))$ per-array (and $O(m^3 + 2^{s_v} m^2)$ uniform-$O(m)$). Summing over $v = 1, \dots, 2^d - 1$:
      $$
      U_1(n) = o(n^\theta) + O\bigl(A \cdot m \log_2(m + 2)\bigr) = O\bigl(n^\theta \log_2 n \log_2(\log_2 n + 2)\bigr).
      $$
- **Server 2 (`Answer_2`):**
  - `BuildGenerator` takes $o(n^\theta)$ bit ops. Scanning $v = 1, \dots, 2^d - 1$ to test $y * c(v) = 0$ takes $O(m^3 2^d) = o(n^\theta)$ bit ops.
  - In the exceptional branch: emitting `0` takes $O(1)$ bit ops, so $U_2 = o(n^\theta)$.
  - In the full-rank branch: forming $B_y$, computing its RREF $R$ via Gaussian elimination ($O(d^2 m) = O(m^3)$ row-bit operations at $O(\log_2(m+2))$ each), and writing the $(m-d) \times w_H$ padded basis array $H$ ($w_H < 2m$) via (13) take $O(m^4) = o(n^\theta)$ bit ops.
  - Across steps $s = 0, \dots, 2^{m-d} - 1$ (terminating via carry-out into bit $m - d$):
    - By Lemma 1(3), all ripple increments of the $(m - d + 1)$-bit counter (including carry-out at $2^{m-d}$) and matching updates of $t$ perform $< 6 \cdot 2^{m-d}$ combined bit updates, costing $O(2^{m-d} (\log_2(m+2))^2) = o(2^{m-d} m)$ per-array (and $O(2^{m-d} m \log_2(m+2))$ uniform-$O(m)$). Likewise, the $(m - d + 2)$-bit write pointer $\mathrm{pos}_2$ advances $2^{m-d+1} - 1$ times (from $1$ to $2^{m-d+1}$), performing $< 6 \cdot 2^{m-d+1}$ combined pointer and index bit updates, costing $O(2^{m-d} \log_2(m+2))$ per-array (and $O(2^{m-d} m)$ uniform-$O(m)$).
    - At each step $s \ge 1$: updating $u \leftarrow u \oplus h_t$ scans $j = 0, \dots, m - 1$, reading $H[t, j]$ (pure bit concatenation `(t, j)`) and XORing into bit $j + 1$ of $\mathrm{addr}_2$, costing $O(m \log_2(m+2))$ bit ops per-array (and $O(m^2)$ uniform-$O(m)$).
    - At each step $s \ge 0$: probing the 2 persistent bits of $D'_2[\mathrm{addr}_2]$ (flipping bit $0$ of $\mathrm{addr}_2$) and writing 2 bits to $a_2[\mathrm{pos}_2]$ each consume their dedicated $O(m)$-bit address register ($m + 1$ bits for $\mathrm{addr}_2$ and $m - d + 2$ bits for $\mathrm{pos}_2$) at cost $O(m)$ bit ops.
  - Total for Server 2:
    $$
    U_2(n) = o(n^\theta) + O\bigl(2^{m-d} \cdot m \log_2(m + 2)\bigr) = O\bigl(n^\theta \log_2 n \log_2(\log_2 n + 2)\bigr).
    $$

Combining both servers gives worst-case total online server bit work
$$
U(n) = U_1(n) + U_2(n) = O\bigl(n^\theta \log_2 n \log_2(\log_2 n + 2)\bigr) \tag{15}
$$
under per-array explicit-address bit-RAM, and $U(n) = O(n^\theta (\log_2 n)^2)$ under uniform single-address-space $O(m)$ charging.

By Section 8, $\alpha - \theta > 10^{-128} > 0$. Since $\lim_{n \to \infty} n^{-(\alpha - \theta)} (\log_2 n)^2 = 0$, we have $U(n) = O(n^\alpha)$ (scored growth index $\alpha < 9/10$) under both conventions.

### 7.6 Total Client Bit Work $L(n) = O(n^\theta \log_2 n) = O(n^\alpha)$
- **`Query(n, i)`:** Converting $i - 1$ to $m$ bits, drawing $m$ random bits $r$, computing $y = \iota \oplus r$, and writing $q_1, q_2$ take $O(m^2)$ bit ops.
- **`Reconstruct(n, i, st, a_1, a_2)`:**
  - `BuildGenerator` takes $o(n^\theta)$ bit ops.
  - Exceptional-branch scan over $v = 1, \dots, 2^d - 1$: computing $c(v)$, testing $y * c(v) = 0$, and updating the $m$-bit offset $\mathrm{off}(v+1) = \mathrm{off}(v) + 2^{s_v}$ (adding an $m$-bit vector with a single `1` at bit $s_v$ takes $O(m \log_2(m+2))$ per-array, or $O(m^2)$ uniform-$O(m)$) take $O(m^3)$ per $v$, totaling $O(m^3 2^d) = o(n^\theta)$ bit ops. If hit at $v^*$, computing $b = \mathrm{rank}_{v^*}(y)$, computing $k = G_{s_{v^*}}^{-1}(b)$ via (5), adding $\mathrm{off}(v^*) + k$, and reading $1$ bit of $a_1$ take $O(m^2)$ bit ops.
  - In the full-rank branch:
    - Computing RREF basis $h_0, \dots, h_{m-d-1}$ takes $O(m^4) = o(n^\theta)$ bit ops.
    - Precomputing $\pi_t = h_t \cdot \iota \bmod 2$ for $t = 0, \dots, m - d - 1$ takes $O(m^2 \log_2(m+2)) = o(n^\theta)$ bit ops.
    - Parity-only BRGC streaming loop over $s = 0, \dots, 2^{m-d} - 1$ (terminating via carry-out into bit $m - d$):
      - By Lemma 1(3), all ripple increments of the $(m-d+1)$-bit counter (including carry-out at $2^{m-d}$) and matching updates of $t$ perform $< 6 \cdot 2^{m-d}$ combined bit updates, costing $O(2^{m-d} (\log_2(m+2))^2) = o(2^{m-d} m)$ per-array (and $O(2^{m-d} m \log_2(m+2)) \le O(2^{m-d} m^2)$ uniform-$O(m)$).
      - By Lemma 1(3), all $2^{m-d+1} - 1$ ripple increments of the dedicated $(m - d + 2)$-bit read pointer $\mathrm{pos}_2$ (from $1$ to $2^{m-d+1}$) perform $< 6 \cdot 2^{m-d+1}$ combined pointer and index bit updates, costing $O(2^{m-d} \log_2(m+2)) = o(2^{m-d} m)$ per-array (and $O(2^{m-d} m)$ uniform-$O(m)$).
      - At each step $s \ge 1$: reading the **single bit** $\pi[t]$ costs $O(\log_2(m+2))$ per-array (or $O(m)$ uniform-$O(m)$), and flipping $p \leftarrow p \oplus \pi[t]$ costs $1$ bit op.
      - At each step $s \ge 0$: reading the $2$ bits of $W_s$ from $a_2[\mathrm{pos}_2]$ consumes the dedicated $(m - d + 2)$-bit address register $\mathrm{pos}_2$ at cost $O(m)$ bit ops; updating the 2-bit residue $\Sigma_{\mathrm{raw}} \leftarrow (\Sigma_{\mathrm{raw}} + (-1)^p W_s) \bmod 3$ costs $O(1)$ bit ops.
      - Total for the Walsh accumulation loop: $O(2^{m-d} \cdot m) = O(n^\theta \log_2 n)$ bit ops under per-array addressing (and $O(2^{m-d} m^2) = O(n^\theta (\log_2 n)^2)$ under uniform $O(m)$ charging).
    - Puncture subtraction loop over $v = 1, \dots, 2^d - 1$: computing $x_v$, $b_v = \mathrm{rank}_v(x_v)$, $k_v = G_{s_v}^{-1}(b_v)$ via (5), updating $\mathrm{off}(v+1) = \mathrm{off}(v) + 2^{s_v}$, forming $\mathrm{off}(v) + k_v$, reading $a_1[\mathrm{off}(v) + k_v]$, and adding mod $3$ take $O(m^3)$ bit ops per $v$, totaling $O(m^3 2^d) = o(n^\theta)$ bit ops.
- Total client bit work:
  $$
  L(n) = O(n^\theta \log_2 n) = O(n^\alpha) \tag{16}
  $$
  under per-array explicit-address bit-RAM, and $L(n) = O(n^\theta (\log_2 n)^2) = O(n^\alpha)$ under uniform single-address-space $O(m)$ charging (index $\alpha < 9/10$).

---

## 8. Elementary Machin-Like Certificate for $\alpha > \theta = \frac{1}{2}\log_2 3$

We now prove $\frac{3}{4} < \theta < \alpha < \frac{9}{10}$ and $\alpha - \theta > 10^{-128}$ using only elementary prime-factor identities and positive-term hyperbolic arctangent series, with every integer step tabulated explicitly in `submission/certificate.md`.

**Step 1 (Exact rational factorizations).** By prime factorization:
$$
\left(\frac{10}{9}\right)^7 \left(\frac{24}{25}\right)^2 \left(\frac{81}{80}\right)^3
= \frac{2^7 5^7 \cdot 2^6 3^2 \cdot 3^{12}}{3^{14} \cdot 5^4 \cdot 2^{12} 5^3}
= \frac{2^{13} 3^{14} 5^7}{2^{12} 3^{14} 5^7} = 2,
$$
$$
\left(\frac{10}{9}\right)^{11} \left(\frac{24}{25}\right)^3 \left(\frac{81}{80}\right)^5
= \frac{2^{11} 5^{11} \cdot 2^9 3^3 \cdot 3^{20}}{3^{22} \cdot 5^6 \cdot 2^{20} 5^5}
= \frac{2^{20} 3^{23} 5^{11}}{2^{20} 3^{22} 5^{11}} = 3.
$$
Using $\ln\left(\frac{M+1}{M-1}\right) = 2 \operatorname{artanh}\!\left(\frac{1}{M}\right) = 2 \sum_{k=0}^\infty \frac{1}{(2k+1) M^{2k+1}}$ (convergent with strictly positive terms for every integer $M \ge 2$), define
$$
A = \operatorname{artanh}\!\left(\frac{1}{19}\right) = \frac{1}{2}\ln\!\left(\frac{10}{9}\right), \quad
B = \operatorname{artanh}\!\left(\frac{1}{49}\right) = \frac{1}{2}\ln\!\left(\frac{25}{24}\right), \quad
C = \operatorname{artanh}\!\left(\frac{1}{161}\right) = \frac{1}{2}\ln\!\left(\frac{81}{80}\right).
$$
Taking natural logarithms of the two exact factorizations above yields
$$
\ln 2 = 2(7 A - 2 B + 3 C) = 14 A - 4 B + 6 C > 0, \qquad \ln 3 = 2(11 A - 3 B + 5 C),
$$
and cancelling the common factor of $2$ between $\ln 3$ and $2 \ln 2$ gives
$$
\theta = \frac{\ln 3}{2 \ln 2} = \frac{11 A - 3 B + 5 C}{\ln 2} = \frac{11 A - 3 B + 5 C}{14 A - 4 B + 6 C}. \tag{17}
$$

**Step 2 (Linearization of $\alpha > \theta$).** Define the exact integers $c_A = 14 P - 11 Q$, $c_B = 4 P - 3 Q$, and $c_C = 5 Q - 6 P$. As displayed explicitly in `submission/certificate.md`, all three are strictly positive ($c_A, c_B, c_C > 0$), $\gcd(P, Q) = 1$ (certified by an explicit Bezout identity $x P + y Q = 1$), $4 P - 3 Q > 0$ ($\alpha > 3/4$), and $9 Q - 10 P > 0$ ($\alpha < 9/10$). Multiplying $\alpha - \theta = \frac{P}{Q} - \frac{11A - 3B + 5C}{\ln 2}$ by $Q \ln 2 > 0$ yields the exact identity
$$
(P - Q \theta) \ln 2 = (14 P - 11 Q) A - (4 P - 3 Q) B - (5 Q - 6 P) C = c_A A - c_B B - c_C C. \tag{18}
$$

**Step 3 (Exact integer floor/ceiling recurrences at scale $S = 10^{135}$).** Fix $S = 10^{135}$, $K_A = 52$, $K_B = 40$, $K_C = 31$.
- *Lower bound on $S \cdot A$:* Define $u_0 = \lfloor S / 19 \rfloor$, $u_{k+1} = \lfloor u_k / 361 \rfloor$, and $a_k = \lfloor u_k / (2k + 1) \rfloor$. By the elementary integer identity $\lfloor \lfloor X / a \rfloor / b \rfloor = \lfloor X / (ab) \rfloor$ for positive integers $a, b$, induction gives $u_k = \lfloor S / 19^{2k+1} \rfloor$ and $a_k = \lfloor S / ((2k+1) 19^{2k+1}) \rfloor \le S / ((2k+1) 19^{2k+1})$. Dropping all strictly positive terms $k \ge 52$ gives
  $$
  A_{\mathrm{lo}} := \sum_{k=0}^{51} a_k < S \cdot A.
  $$
- *Upper bound on $S \cdot B$:* Define $v_0 = \lceil S / 49 \rceil$, $v_{k+1} = \lceil v_k / 2401 \rceil$, and $b_k = \lceil v_k / (2k + 1) \rceil$. By induction, $v_k \ge S / 49^{2k+1}$ and $b_k \ge S / ((2k+1) 49^{2k+1})$ for all $k \ge 0$. For the tail $k \ge 40$, since $2k + 1 \ge 81$ and $49^2 = 2401$,
  $$
  \sum_{k=40}^\infty \frac{S}{(2k+1) 49^{2k+1}} < \frac{S}{81 \cdot 49^{81}} \sum_{j=0}^\infty 2401^{-j} = \frac{2401 \cdot S}{81 \cdot 2400 \cdot 49^{81}} \le \left\lceil \frac{2401 v_{40}}{81 \cdot 2400} \right\rceil =: B_{\mathrm{tail}} = 1.
  $$
  Hence $B_{\mathrm{hi}} := \sum_{k=0}^{39} b_k + B_{\mathrm{tail}} > S \cdot B$.
- *Upper bound on $S \cdot C$:* Define $w_0 = \lceil S / 161 \rceil$, $w_{k+1} = \lceil w_k / 25921 \rceil$, $c_k = \lceil w_k / (2k+1) \rceil$, and $C_{\mathrm{tail}} := \lceil \frac{25921 w_{31}}{63 \cdot 25920} \rceil = 1$. By the identical argument ($161^2 = 25921$, $2 \cdot 31 + 1 = 63$), $C_{\mathrm{hi}} := \sum_{k=0}^{30} c_k + C_{\mathrm{tail}} > S \cdot C$.

**Step 4 (Conclusion).** All 123 recurrence pairs $(u_k, a_k)$, $(v_k, b_k)$, $(w_k, c_k)$ together with $v_{40}, w_{31}$, the exact sums $A_{\mathrm{lo}}, B_{\mathrm{hi}}, C_{\mathrm{hi}}$, and the exact products $c_A A_{\mathrm{lo}}, c_B B_{\mathrm{hi}}, c_C C_{\mathrm{hi}}$ are tabulated without omission in `submission/certificate.md`, yielding
$$
\Delta := c_A A_{\mathrm{lo}} - c_B B_{\mathrm{hi}} - c_C C_{\mathrm{hi}} = 24251145768293804155519859138032683101063099212696049888365047194426410 > 0.
$$
By (18) and the inequalities $A_{\mathrm{lo}} < S A$, $B_{\mathrm{hi}} > S B$, $C_{\mathrm{hi}} > S C$ with $c_A, c_B, c_C > 0$, we conclude $(P - Q \theta) \ln 2 > \Delta / S > 0$. Since $0 < \ln 2 < 1$ (as $e > 1 + 1 + 1/2 > 2$) and $\Delta > 10^7 Q$, we obtain $\alpha - \theta > \frac{\Delta}{S Q} > 10^{-128} > 0$, which completes the proof of all six claims jointly. $\square$
