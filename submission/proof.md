# Two-Server Punctured-Affine-Flat PIR with Uniform $O(n \log_2 n)$ Stockham-Circuit Setup and Gray-Code Streaming Online Execution

## 1. Summary, Novelty, and Computational Model

This submission gives a complete, self-contained proof of a uniform, single-round, stateless-client, two-server information-theoretic PIR protocol with preprocessing for every database size $n \ge 2$, achieving perfect correctness, perfect one-server view privacy, linear storage $S(n) = O(n)$, uniform Boolean-circuit preprocessing $P(n) = O(n \log_2 n)$, and total online server bit-work growth index
$$\alpha^* = \frac{1692802933680684038723686761240097303856134035664445156711831788}{2136079475584388374837405183669259626032564806512169789943947407} \approx 0.792481250360578,$$
strictly above $\theta = \frac{1}{2}\log_2 3$.

### Comparison with published constructions and claimed contributions

1. **Compared to Henzinger–Ragavan (EUROCRYPT 2026; challenge reference, index $41/50 = 0.82$):**
   The reference protocol stores identical truth tables of a degree-$\lfloor m/2 \rfloor$ multilinear polynomial over $\mathbb{F}_2$ ($S(n) = O(n \log_2 n)$), probes Hamming balls of radius $\lfloor m/4 \rfloor$ on both servers ($T, C = O(n^{41/50})$, $U, L = O(n^{41/50}(\log_2 n)^4)$), and spends $P(n) = O(n^2 (\log_2 n)^4)$ preprocessing work. Our protocol uses an asymmetric raw/$\mathbb{F}_3$-Walsh punctured-affine-flat architecture, lowering the proved online server-work growth index from $41/50 = 0.82$ to $\alpha^* \approx 0.79248125$, reducing storage to $S(n) = O(n)$, and reducing preprocessing to $P(n) = O(n \log_2 n)$.
2. **Compared to Henzinger–Ragavan (Modular Forms, arXiv:2611.11859, 2026):**
   That paper achieves $n+1$ stored bits per server at probe exponent $0.82$ for two servers. Our protocol achieves a strictly smaller online server-work exponent ($\alpha^* \approx 0.79248125$) at linear storage ($|D'_1| = n$ bits on Server 1, $|D'_2| = 2N < 4n$ bits on Server 2, combined $< 5n$ bits).
3. **Specific technical contributions within the punctured-affine-flat architecture:**
   - **DLOGTIME-uniform Stockham $\mathbb{F}_3$ Walsh Boolean circuit for `Preprocess` ($P(n) = O(n \log_2 n)$):** We give an explicit 20-gate fan-in-2 Boolean butterfly for $(a, b) \mapsto (a + b \bmod 3, a - b \bmod 3)$ on canonical 2-bit $\mathbb{F}_3$ residues and an $m$-stage Stockham perfect-shuffle circuit family $\{C_n\}_{n \ge 2}$ with an explicit $O(\log n)$-space wiring rule and exact gate count at most $10 m N + 2N + n < 20 n \lceil \log_2 n \rceil + 5n = O(n \log_2 n)$, with zero dynamic memory addressing or nonuniform advice. (We also note an explicit 3-tape Turing machine realization in $O(n \log_2 n)$ bit-tape steps.)
   - **Strict explicit-address bit-RAM online streaming via Binary Reflected Gray Codes (BRGC):** Both servers and the client stream codeword-zero subcubes and Walsh dual subspaces in BRGC order via ripple-carry counters, achieving direct worst-case online server work $U(n) = O(n^\theta \log_2 n \log_2(\log_2 n + 2))$ under per-array explicit-address bit-RAM (and $O(n^\theta (\log_2 n)^2)$ under single-flat-address-space bit-RAM) and direct client work $L(n) = O(n^\theta \log_2 n)$ (resp. $O(n^\theta (\log_2 n)^2)$), with unpadded exact $n$-bit storage on Server 1.
   - **Clean non-artifact machine-readable envelopes and an independent two-series integer certificate (`certificate.md`):** Using only the two rational factorizations $2 = (4/3)^2(9/8)$ and $3 = (4/3)^3(9/8)^2$ (81 terms of $\operatorname{artanh}(1/7)$ and 57 terms of $\operatorname{artanh}(1/17)$ at scale $10^{135}$) plus an explicit Bézout coprimality identity, we prove $\gcd(P, Q) = 1$ and $\alpha^* - \theta > 10^{-128}$, yielding clean envelopes $T, C, U, L = O(n^{\alpha^*})$, $S = O(n)$, and $P = O(n \log_2 n)$ without negative-logarithmic artifacts.

No online polynomial growth index below $\theta = \frac{1}{2}\log_2 3$ is claimed.

### Computational model

Following `rules.md`, bit-operation complexity is counted under uniform Boolean circuits and explicit-address bit-RAM algorithms:
- **`Preprocess`** is specified as an explicit DLOGTIME-uniform fan-in-2 Boolean circuit family $\{C_n\}_{n \ge 2}$ over $\{\text{AND}, \text{OR}, \text{NOT}\}$ (unit cost per Boolean gate; zero nonuniform advice; all $n$ input bits $DB[0 \dots n-1]$ mapped to the $n + 2N$ persistent output bits $(D'_1, D'_2)$).
- **`Query`, `Answer_1`, `Answer_2`, and `Reconstruct`** are implemented on a strict explicit-address bit-RAM: every Boolean operation on single bits costs $1$; every read or write of a single bit in an array of $L$ bits is charged its explicit binary address width $\lceil \log_2 \max(2, L) \rceil$ bit operations for address formation and indexing (per-array convention). We also verify that under the harsher uniform single-address-space convention (charging $\Theta(\log_2 n)$ bit operations for every scratch and persistent bit access), both $U(n)$ and $L(n)$ remain $O(n^\theta (\log_2 n)^2) = o(n^{\alpha^*})$ and satisfy the exact same declared envelopes $O(n^{\alpha^*})$.
- Persistent data-memory bit probes $T(n)$ count every bit read from $D'_1$ and $D'_2$ during online answering (1 bit per raw probe on Server 1, 2 bits per $\mathbb{F}_3$ residue probe on Server 2).

---

## 2. Public Parameters and Deterministic Binary Generator

All logarithms are base $2$. Fix an integer $n \ge 2$ and let $DB \in \{0, 1\}^n$ be indexed by $i \in [n] = \{1, \dots, n\}$. Write $\iota = \mathrm{bin}_m(i - 1) \in \mathbb{F}_2^m$ for the $m$-bit binary representation of $i - 1$ (bit $j \in \{0, \dots, m-1\}$ has weight $2^j$, so $\sum_{j=0}^{m-1} \iota_j 2^j = i - 1$).

### 2.1 Public integers $m, N, d$

Define uniformly from $n$:
$$m = \lceil \log_2 n \rceil \ge 1, \qquad N = 2^m \in [n, 2n),$$
$$d = \max\left\{ t \in \mathbb{Z}_{\ge 0} : 2^{2t} \cdot 3^m \le 2^{2m} \right\}.$$

Let $\theta = \frac{1}{2}\log_2 3 \approx 0.79248125$ and $\xi = 1 - \theta = 1 - \frac{1}{2}\log_2 3 \approx 0.20751875$. Taking $\log_2$ of $2^{2t} 3^m \le 2^{2m}$ gives $t \le (1 - \frac{1}{2}\log_2 3) m = \xi m$, so
$$d = \lfloor \xi m \rfloor.$$
In particular, $d = 0$ for $m \in \{1, 2, 3, 4\}$ (i.e., $2 \le n \le 16$) and $d \ge 1$ for $m \ge 5$ ($n \ge 17$). Set $K = 2^{m - d}$. Since $\xi m - 1 < d \le \xi m$, we have
$$N^\theta = 2^{\theta m} \le K = 2^{m - d} < 2 \cdot 2^{\theta m} = 2 N^\theta.$$
Furthermore, since $N < 2n$ and $2^\theta = \sqrt{3} < 2$,
$$K < 2 N^\theta < 2 \cdot 2^\theta n^\theta = 2\sqrt{3}\, n^\theta < 4 n^\theta.$$

For vectors $x, y \in \mathbb{F}_2^m$, write $x \oplus y$ for coordinatewise XOR, $x \cdot y = \sum_{j=0}^{m-1} x_j y_j \bmod 2$ for the standard $\mathbb{F}_2$ inner product, $x * y$ for the coordinatewise AND ($(x * y)_j = x_j y_j$), $\mathrm{supp}(x) = \{j \in \{0,\dots,m-1\} : x_j = 1\}$, and $\mathrm{wt}(x) = |\mathrm{supp}(x)|$.

### 2.2 Deterministic generator matrix $G \in \mathbb{F}_2^{m \times d}$

When $d = 0$, $G$ is the empty $m \times 0$ matrix and $\mathbb{F}_2^d \setminus \{0\} = \emptyset$.

When $d \ge 1$, we identify each nonzero message $v \in \mathbb{F}_2^d \setminus \{0\}$ with its integer value in $\{1, \dots, 2^d - 1\}$ (bit $t$ of $v$ is $v_t$ for $t \in \{0, \dots, d-1\}$), and each candidate row $g \in \mathbb{F}_2^d$ with an integer in $\{0, \dots, 2^d - 1\}$. We construct rows $g_0, g_1, \dots, g_{m-1} \in \mathbb{F}_2^d$ deterministically one row at a time via the method of conditional expectations:

- Initialize an integer weight table $W_0[v] = 1$ for every $v \in \{1, \dots, 2^d - 1\}$, so $\Psi_0 = \sum_{v=1}^{2^d - 1} W_0[v] = 2^d - 1$.
- For $j = 0, 1, \dots, m - 1$:
  1. For each candidate row $g \in \{0, \dots, 2^d - 1\}$, compute the exact non-negative integer score
     $$S_j(g) = \sum_{\substack{v \in \mathbb{F}_2^d \setminus \{0\} \\ g \cdot v = 1}} W_j[v].$$
  2. Choose $g_j \in \{0, \dots, 2^d - 1\}$ to be the **smallest integer** maximizing $S_j(g)$.
  3. Update for every $v \in \{1, \dots, 2^d - 1\}$:
     $$W_{j+1}[v] = \begin{cases} W_j[v] & \text{if } g_j \cdot v = 1, \\ 2 W_j[v] & \text{if } g_j \cdot v = 0. \end{cases}$$

For each $v \in \mathbb{F}_2^d$, define its codeword $c(v) = G v \in \mathbb{F}_2^m$ by $c(v)_j = g_j \cdot v \in \mathbb{F}_2$ ($0 \le j \le m - 1$). For each $v \in \mathbb{F}_2^d \setminus \{0\}$, define the codeword-zero subcube
$$B_v = \{ x \in \mathbb{F}_2^m : \mathrm{supp}(x) \cap \mathrm{supp}(c(v)) = \emptyset \}, \qquad s_v = m - \mathrm{wt}(c(v)), \qquad |B_v| = 2^{s_v}.$$
Define the raw-list length
$$A = \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} |B_v| = \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} 2^{m - \mathrm{wt}(c(v))},$$
with $A = 0$ when $d = 0$.

**Lemma 1 (Potential Bound and Code Injectivity).** For every $m \ge 1$ and $d = \lfloor \xi m \rfloor$:
1. $A \le (2^d - 1)(3/2)^m < K = 2^{m - d}$.
2. If $d \ge 1$, then $\mathrm{wt}(c(v)) \ge 1$ for every $v \in \mathbb{F}_2^d \setminus \{0\}$; hence $v \mapsto c(v)$ is injective and $\mathrm{rank}(G) = d$.

*Proof.* For $d = 0$, $A = 0 < 2^m = K$ and claim (2) is vacuous. Assume $d \ge 1$. By induction on $j \in \{0, \dots, m\}$, $W_j[v] = 2^{j - \mathrm{wt}_j(c(v))}$, where $\mathrm{wt}_j(c(v)) = |\{0 \le r < j : g_r \cdot v = 1\}|$. Set $\Psi_j = \sum_{v \ne 0} W_j[v]$. At stage $j$, for any $g \in \mathbb{F}_2^d$, the updated potential if row $j$ were set to $g$ is
$$\Psi_{j+1}(g) = \sum_{v \ne 0} (2 - (g \cdot v)) W_j[v] = 2\Psi_j - S_j(g).$$
Averaging $S_j(g)$ over all $2^d$ vectors $g \in \mathbb{F}_2^d$: for every fixed $v \ne 0$, the linear functional $g \mapsto g \cdot v$ equals $1$ on exactly $2^{d-1}$ vectors $g \in \mathbb{F}_2^d$, so
$$\frac{1}{2^d} \sum_{g \in \mathbb{F}_2^d} S_j(g) = \frac{1}{2} \sum_{v \ne 0} W_j[v] = \frac{1}{2} \Psi_j.$$
Since $g_j$ maximizes $S_j(g)$, we have $S_j(g_j) \ge \frac{1}{2}\Psi_j$, and hence $\Psi_{j+1} = 2\Psi_j - S_j(g_j) \le \frac{3}{2}\Psi_j$. By induction from $\Psi_0 = 2^d - 1$,
$$A = \Psi_m \le (2^d - 1)\left(\frac{3}{2}\right)^m = 2^d\left(\frac{3}{2}\right)^m - \left(\frac{3}{2}\right)^m.$$
By definition of $d$, $2^{2d} 3^m \le 2^{2m}$, so dividing by $2^{m + d}$ yields $2^d (3/2)^m \le 2^{m - d} = K$. Since $(3/2)^m > 0$, we get $A < K$. Finally, for any $v \ne 0$, $2^{m - \mathrm{wt}(c(v))} \le A < K \le 2^m$, forcing $m - \mathrm{wt}(c(v)) < m$ and thus $\mathrm{wt}(c(v)) \ge 1$. $\square$

---

## 3. Binary Reflected Gray Code (BRGC) Preliminaries

For any integer $s \ge 0$ and step $k \in \{0, \dots, 2^s - 1\}$, define the $s$-bit Binary Reflected Gray Code (BRGC) word $G_s(k) = k \oplus \lfloor k/2 \rfloor \in \{0, 1\}^s$ (with $G_0(0) = 0$).

**Lemma 2 (BRGC Bijection, Single-Bit Step, and Ripple-Carry Cost).** For every integer $s \ge 0$:
1. $G_s : \{0, \dots, 2^s - 1\} \to \{0, 1\}^s$ (identifying $\{0, 1\}^0 = \{0\}$ when $s = 0$) is a bijection with $G_s(0) = 0$ and explicit prefix-XOR inverse
   $$G_s^{-1}(g) = \begin{cases} 0 & \text{if } s = 0, \\ \bigoplus_{r=0}^{s-1} \lfloor g / 2^r \rfloor & \text{if } s \ge 1. \end{cases}$$
2. When $s \ge 1$, for every $k \in \{1, \dots, 2^s - 1\}$, $G_s(k) \oplus G_s(k - 1) = e_{\mathrm{ctz}(k)}$, where $\mathrm{ctz}(k) = \max\{t \ge 0 : 2^t \mid k\} \in \{0, \dots, s - 1\}$ is the number of trailing zeros in the binary expansion of $k$. (When $s = 0$, the set $\{1, \dots, 2^0 - 1\}$ is empty and this condition holds vacuously.)
3. For any integer $M \ge 1$, performing $M$ ripple-carry increments from $0$ on a $\lceil \log_2(M+1) \rceil$-bit binary counter flips a total of $\sum_{k=1}^{M} (\mathrm{ctz}(k) + 1) = \sum_{t \ge 0} \lfloor M / 2^t \rfloor < 2M$ bits, and yields $\mathrm{ctz}(k)$ directly at step $k$ as the index of the unique bit changing from $0$ to $1$. In particular, stepping $k$ from $0$ to $2^s - 1$ performs $0 < 2 \cdot 2^0$ flips when $s = 0$, and $2^{s+1} - 2 - s < 2 \cdot 2^s$ flips when $s \ge 1$.

*Proof.* For $s = 0$, $G_0(0) = G_0^{-1}(0) = 0$ is trivially a bijection on $\{0\}$ and $M = 2^0 - 1 = 0$ requires $0$ flips. For $s \ge 1$: (1) Writing $g = G_s(k)$ in bits, $g_t = k_t \oplus k_{t+1}$ (with $k_s = 0$), so by telescoping $\bigoplus_{r=t}^{s-1} g_r = k_t$, which is the $t$-th bit of $\bigoplus_{r=0}^{s-1} \lfloor g/2^r \rfloor$. (2) Write $k = (2q + 1)2^t$ where $t = \mathrm{ctz}(k)$; then $k - 1 = 2q \cdot 2^t + (2^t - 1)$, so $k \oplus (k - 1) = 2^{t+1} - 1$ and $\lfloor k/2 \rfloor \oplus \lfloor (k-1)/2 \rfloor = 2^t - 1$; XORing gives $G_s(k) \oplus G_s(k-1) = 2^t = e_t$. (3) In $M$ increments $k = 1, \dots, M$, bit $t \ge 0$ flips whenever $2^t \mid k$, which happens $\lfloor M / 2^t \rfloor$ times; summing over $t \ge 0$ gives $\sum_{t \ge 0} \lfloor M / 2^t \rfloor < M \sum_{t \ge 0} 2^{-t} = 2M$, and for $M = 2^s - 1$ gives $\sum_{t=0}^{s-1} (2^{s-t} - 1) = 2^{s+1} - 2 - s < 2 \cdot 2^s$. $\square$

---

## 4. The Five Uniform Protocol Algorithms

### 4.1 Encodings and Persistent Server States

We represent each residue $a \in \mathbb{F}_3 = \{0, 1, 2\}$ as a 2-bit pair $(a_1, a_0) \in \{0, 1\}^2$ via $0 \mapsto (0,0)$, $1 \mapsto (0,1)$, $2 \mapsto (1,0)$; the pattern $(1,1)$ never appears. For $DB \in \{0, 1\}^n$, define its virtual zero-padded extension $DB' : \mathbb{F}_2^m \to \{0, 1\}$ by $DB'[x] = DB[x + 1]$ if the integer value of $x$ satisfies $x < n$ (indexing $DB$ 1-based by $i \in [n]$), and $DB'[x] = 0$ if $n \le x < N$. Define the $\mathbb{F}_3$-valued Walsh–Hadamard transform of $DB'$ by
$$W(u) = \sum_{x \in \mathbb{F}_2^m} (-1)^{u \cdot x} DB'[x] \bmod 3 \in \mathbb{F}_3 \qquad (u \in \mathbb{F}_2^m).$$

The two servers hold distinct persistent states and discard the original input $DB$ and all temporary state after setup:
- **Server 1** stores $D'_1 = (DB[1], \dots, DB[n]) \in \{0, 1\}^n$ (**exact $n$ bits**, no zero padding stored).
- **Server 2** stores $D'_2 = (W(0), \dots, W(N - 1)) \in \{0, 1\}^{2N}$ (**exact $2N$ bits**, two bits per canonical $\mathbb{F}_3$ residue).
- No setup randomness, private keys, or persistent auxiliary metadata are stored; public $n$ determines $m, N, d, G$ uniformly.

### 4.2 `Preprocess(n, DB)` via DLOGTIME-Uniform Stockham Boolean Circuit

We construct $(D'_1, D'_2)$ using an explicit DLOGTIME-uniform fan-in-2 Boolean circuit family $\{C_n\}_{n \ge 2}$ over the basis $\{\text{AND}, \text{OR}, \text{NOT}\}$ (standard unbounded fan-out):

1. **Constant-`0` wire and Server 1 output $D'_1$ ($n$ bits):** Synthesize a single constant-`0` wire $z_0 = DB[1] \land \neg DB[1]$ ($2$ gates, valid for all $n \ge 2$). Wire each input bit $DB[x + 1]$ ($0 \le x < n$) to output $D'_1[x]$.
2. **Layer 0 initialization of Walsh table ($2N$ wires):** For $0 \le x < n$, connect $A^{(0)}[x] = (z_0, DB[x+1])$; for $n \le x < N$, connect $A^{(0)}[x] = (z_0, z_0)$. (No additional Boolean gates beyond the $2$ gates creating $z_0$ are needed; conservatively charging $2N + n$ for initialization/output wiring still satisfies $10mN + 2 \le 10mN + 2N + n$ for all $n \ge 2$.)
3. **20-gate $\mathbb{F}_3$ butterfly subcircuit $\mathsf{Bfly}(a_1, a_0, b_1, b_0) \to (s_1, s_0, d_1, d_0)$:**
   For valid 2-bit residues $a = (a_1, a_0)$ and $b = (b_1, b_0)$ in $\{0, 1, 2\}$, define the 20 fan-in-2/1 Boolean gates:
   - $a_{\mathrm{nz}} = a_1 \lor a_0$, $a_z = \neg a_{\mathrm{nz}}$, $b_{\mathrm{nz}} = b_1 \lor b_0$, $b_z = \neg b_{\mathrm{nz}}$ (2 OR, 2 NOT);
   - $p_1 = a_z \land b_0$, $p_2 = a_z \land b_1$, $p_3 = a_0 \land b_z$, $p_4 = a_1 \land b_z$, $p_5 = a_1 \land b_1$, $p_6 = a_0 \land b_0$, $p_7 = a_1 \land b_0$, $p_8 = a_0 \land b_1$ (8 AND);
   - $s_0 = (p_1 \lor p_3) \lor p_5$, $s_1 = (p_2 \lor p_4) \lor p_6$, $d_0 = (p_2 \lor p_3) \lor p_7$, $d_1 = (p_1 \lor p_4) \lor p_8$ (8 OR).

   **Verification on all 9 valid pairs $(a, b) \in \{0, 1, 2\}^2$:**
   Since $a_z = 1 \iff a = 0$, $a_0 = 1 \iff a = 1$, $a_1 = 1 \iff a = 2$ (and similarly for $b$), and $-b \bmod 3$ swaps $(b_1, b_0) \mapsto (b_0, b_1)$:
   - $s_0 = 1 \iff (a, b) \in \{(0,1), (1,0), (2,2)\} \iff a + b \equiv 1 \pmod 3$;
   - $s_1 = 1 \iff (a, b) \in \{(0,2), (2,0), (1,1)\} \iff a + b \equiv 2 \pmod 3$;
   - $d_0 = 1 \iff (a, b) \in \{(0,2), (1,0), (2,1)\} \iff a - b \equiv 1 \pmod 3$;
   - $d_1 = 1 \iff (a, b) \in \{(0,1), (2,0), (1,2)\} \iff a - b \equiv 2 \pmod 3$.
   In all remaining cases both output bits are $0$, encoding $0 \in \mathbb{F}_3$. Never is $(1, 1)$ produced.
4. **$m$ Stockham perfect-shuffle stages:** For each stage $t = 0, 1, \dots, m - 1$ and each butterfly index $j \in \{0, \dots, 2^{m-1} - 1\}$:
   $$(A^{(t+1)}[2j], \; A^{(t+1)}[2j + 1]) = \mathsf{Bfly}\!\left(A^{(t)}[j], \; A^{(t)}[j + 2^{m-1}]\right).$$
5. **Server 2 output $D'_2$ ($2N$ bits):** Output $D'_2[u] = A^{(m)}[u]$ for all $0 \le u < N$.

**Lemma 3 (Stockham Circuit Correctness and Uniformity).** For every $n \ge 2$ and $DB \in \{0, 1\}^n$, $A^{(m)}[u] = W(u)$ for every $u \in \mathbb{F}_2^m$. Moreover, $\{C_n\}_{n \ge 2}$ is DLOGTIME-uniform and has gate count at most $10 m N + 2N + n$.

*Proof.* Write an $m$-bit index MSB-first as $(b_{m-1}, \dots, b_0)$ representing $\sum_{r=0}^{m-1} b_r 2^r$. We prove by induction on $t \in \{0, \dots, m\}$ that
$$A^{(t)}[(x_{m-t-1}, \dots, x_0, u_{m-1}, \dots, u_{m-t})] = \sum_{x_{m-1}, \dots, x_{m-t} \in \{0,1\}} (-1)^{\sum_{r=m-t}^{m-1} u_r x_r} DB'[x_{m-1}, \dots, x_0] \pmod 3.$$
For $t = 0$, the sum is empty and $A^{(0)}[x] = DB'[x] \in \{0, 1\} \subset \mathbb{F}_3$. Assume the invariant holds at stage $t < m$. For any $j = (x_{m-t-2}, \dots, x_0, u_{m-1}, \dots, u_{m-t}) \in \{0, 1\}^{m-1}$, index $j$ prepends $x_{m-t-1} = 0$ and index $j + 2^{m-1}$ prepends $x_{m-t-1} = 1$. The butterfly writes their sum $A^{(t)}[j] + A^{(t)}[j + 2^{m-1}]$ to $2j$ (appending $u_{m-t-1} = 0$ at the LSB) and their difference $A^{(t)}[j] - A^{(t)}[j + 2^{m-1}]$ to $2j + 1$ (appending $u_{m-t-1} = 1$ at the LSB). This multiplies the $x_{m-t-1} = 1$ term by $(-1)^{u_{m-t-1}}$ and sums over $x_{m-t-1} \in \{0, 1\}$, preserving the invariant at $t + 1$. At $t = m$, the index is $(u_{m-1}, \dots, u_0) = u$ and $A^{(m)}[u] = W(u)$.

For uniformity, every butterfly gate is uniquely addressed by $(t, j, g)$ with $0 \le t < m$, $0 \le j < 2^{m-1}$, and $0 \le g < 20$ (plus the two constant-`0` gates forming $z_0 = DB[1] \land \neg DB[1]$). Given $n$ in binary and a gate ID, $m = \lceil \log_2 n \rceil$ and the gate's type and 1 or 2 input wire IDs are computed explicitly as follows:
- Internal wires of butterfly $(t, j)$ follow the fixed 20-gate DAG of Section 4.2.
- The 4 external inputs to butterfly $(t, j)$ are the two 2-bit residues $A^{(t)}[j]$ and $A^{(t)}[j + 2^{m-1}]$:
  - At stage $t = 0$, $A^{(0)}[x]$ reads $(z_0, DB[x+1])$ if $x < n$ and $(z_0, z_0)$ if $x \ge n$.
  - At any stage $t \ge 1$ (which occurs only when $m \ge 2$, so $2^{m-1}$ is even), stage $t - 1$ wrote the outputs of butterfly $(t - 1, j')$ to $A^{(t)}[2j']$ (sum $(s_1, s_0)$) and $A^{(t)}[2j' + 1]$ (difference $(d_1, d_0)$). Therefore $A^{(t)}[j]$ comes from butterfly $(t - 1, \lfloor j / 2 \rfloor)$ — taking its sum output pair $(s_1, s_0)$ when $j \bmod 2 = 0$ and its difference output pair $(d_1, d_0)$ when $j \bmod 2 = 1$ — and $A^{(t)}[j + 2^{m-1}]$ comes from butterfly $(t - 1, \lfloor j / 2 \rfloor + 2^{m-2})$, taking the same parity output pair (since $(j + 2^{m-1}) \bmod 2 = j \bmod 2$).
- Output wire $D'_1[x]$ ($0 \le x < n$) connects to $DB[x+1]$, and output wire $D'_2[u]$ ($0 \le u < N$) connects to the sum output pair of butterfly $(m - 1, \lfloor u / 2 \rfloor)$ when $u$ is even and its difference output pair when $u$ is odd.

Every wire lookup uses only bit-shifts, bit-parity checks, and integer comparison against $n$, running in $O(m)$ time and $O(\log m)$ workspace with zero nonuniform advice. The exact gate count over $\{\text{AND}, \text{OR}, \text{NOT}\}$ is $20 \cdot m \cdot 2^{m-1} + 2 = 10 m N + 2 \le 10 m N + 2N + n$. $\square$

*(Remark on alternative preprocessing models.)* The identical $m$-stage Stockham schedule executes on a single fixed 3-tape Turing machine (marking the midpoint $N/2$ once during Layer-0 padding, then streaming halves onto Tapes 2 and 3 and writing interleaved butterfly outputs back to Tape 1 in $m$ passes) in $O(m N) = O(n \log_2 n)$ bit-tape operations. On a per-array explicit-address bit-RAM, recursive half-splitting ($m = \lfloor m/2 \rfloor + \lceil m/2 \rceil$) achieves $O(n \log_2 n \log_2(\log_2 n + 2))$, and standard in-place flat-RAM butterflies achieve $O(n (\log_2 n)^2)$. Claim 3 establishes $P(n) = O(n \log_2 n)$ directly under the uniform Boolean circuit model authorized by `rules.md`.

### 4.3 `Query(n, i)`

1. Compute $m = \lceil \log_2 n \rceil$ and $\iota = \mathrm{bin}_m(i - 1) \in \mathbb{F}_2^m$.
2. Sample $m$ independent uniform random bits $r = (r_0, \dots, r_{m-1}) \leftarrow \{0, 1\}^m$.
3. Compute $y = \iota \oplus r \in \mathbb{F}_2^m$.
4. Output queries $q_1 = r$ ($m$ bits) to Server 1 and $q_2 = y$ ($m$ bits) to Server 2, and transient per-query client state $st = (\iota, r, y)$ ($3m$ bits). Retain no state after `Reconstruct`.

### 4.4 `Answer_1(n, D'_1, q_1)` (Strict Explicit-Address Bit-RAM)

Server 1 receives $q_1 = r \in \mathbb{F}_2^m$ and uses no randomness:
1. Compute $m, N, d$ and reconstruct $G$ deterministically via Section 2.2.
2. If $d = 0$, return the empty bit string $a_1 = \varepsilon$ ($A = 0$ bits, $0$ probes).
3. If $d \ge 1$, compute $A = \Psi_m = \sum_{v=1}^{2^d - 1} W_m[v] < K \le 2^m$ from the final weight table $W_m$ of Section 2.2, and allocate output buffer $a_1$ of $A$ bits with an $m$-bit ripple-carry write pointer `pos_1` initialized to $0$ (sufficient since $A < 2^m$, so even a post-write increment reaches $A < 2^m$). For $v = 1, 2, \dots, 2^d - 1$:
   - Compute $c = c(v) = G v \in \mathbb{F}_2^m$, and store the ascending list of zero-coordinate indices $Z_v = (z_0 < z_1 < \dots < z_{s_v - 1}) = \{j : c_j = 0\}$ in a transient array of $s_v \le m$ entries of width $\lceil \log_2(m+1) \rceil$ bits (empty when $s_v = 0$, which occurs e.g. for $d = 1$, $17 \le n \le 512$, where $c(1) = 1^m$ and $B_1 = \{0^m\}$).
   - Initialize an $m$-bit address register $x_{\mathrm{addr}} \leftarrow r$, and when $s_v \ge 1$ an $s_v$-bit ripple-carry counter $k \leftarrow 0$ (when $s_v = 0$, the loop below executes a single iteration $k = 0$ with no counter flips).
   - For step $k = 0, 1, \dots, 2^{s_v} - 1$:
     - If $k > 0$ (only possible when $s_v \ge 1$), let $t = \mathrm{ctz}(k)$ (the bit position incremented from $0$ to $1$ in the ripple-carry update of $k$), look up $p = Z_v[t]$, and flip bit $p$ of $x_{\mathrm{addr}}$ (so $x_{\mathrm{addr}} = r \oplus x$ where $x \in B_v$ has restriction $G_{s_v}(k)$ on $Z_v$).
     - Compare the $m$-bit integer $x_{\mathrm{addr}}$ against $n$: if $x_{\mathrm{addr}} < n$, probe bit $D'_1[x_{\mathrm{addr}}]$ (1 persistent bit probe, explicit $m$-bit address); otherwise set the bit to $0$ (0 persistent probes).
     - Write the bit to $a_1[\text{pos\_1}]$ and ripple-increment `pos_1` by $1$.
4. Send $a_1$ ($A$ bits) and discard all transient memory.

### 4.5 `Answer_2(n, D'_2, q_2)` (Strict Explicit-Address Bit-RAM)

Server 2 receives $q_2 = y \in \mathbb{F}_2^m$ and uses no randomness:
1. Compute $m, N, d$ and reconstruct $G$ deterministically via Section 2.2.
2. Form the $d \times m$ binary matrix $M_y$ whose row $t \in \{0, \dots, d - 1\}$ is $y * c(e_t)$, i.e., $(M_y)_{t, j} = y_j \cdot (g_j)_t$ (when $d = 0$, $M_y$ is the $0 \times m$ matrix of rank $0 = d$).
3. Perform deterministic Gauss–Jordan elimination over $\mathbb{F}_2$ on $M_y$ scanning columns $j = 0, \dots, m - 1$ in order, computing its Reduced Row Echelon Form (RREF) and rank $\rho = \mathrm{rank}(M_y)$.
4. **Rank-deficient branch ($\rho < d$):** Send the 1-bit reply $a_2 = (0)$ (0 persistent probes) and discard all transient memory.
5. **Full-rank branch ($\rho = d$):** Let $P_{\mathrm{piv}}$ ($|P_{\mathrm{piv}}| = d$) be the pivot columns and $F_{\mathrm{free}} = (f_0 < f_1 < \dots < f_{r - 1})$ ($r = m - d$) be the non-pivot columns. For each $t \in \{0, \dots, r - 1\}$, read off the canonical nullspace basis vector $h_t \in \mathbb{F}_2^m$ of $L_y^\perp = \ker(M_y)$: set $(h_t)_{f_t} = 1$, $(h_t)_{f_{t'}} = 0$ for $t' \ne t$, and $(h_t)_{p_a} = (\mathrm{RREF}(M_y))_{a, f_t}$ for each pivot row $a \in \{0, \dots, d - 1\}$ with pivot column $p_a$.
   - Allocate reply buffer $a_2$ of $1 + 2K$ bits with an $(m + 2)$-bit ripple-carry write pointer `pos_2` initialized to $0$; write leading flag bit `1` to $a_2[\text{pos\_2}]$ and ripple-increment `pos_2` to $1$.
   - Initialize $m$-bit address register $u \leftarrow 0^m$ and $r$-bit ripple-carry counter $k \leftarrow 0$ (note $r = m - d \ge 1$ for all $m \ge 1$).
   - For step $k = 0, 1, \dots, 2^r - 1$:
     - If $k > 0$, let $t = \mathrm{ctz}(k)$ and update $u \leftarrow u \oplus h_t$ bit by bit.
     - Probe the two persistent bits $(w_1, w_0)$ of $D'_2[u]$ (at explicit $(m+1)$-bit addresses $2u$ and $2u + 1$, obtained by appending $0$ or $1$ as LSB to $u$; 2 persistent bit probes).
     - Write $w_1$ to $a_2[\text{pos\_2}]$, ripple-increment `pos_2` by $1$, write $w_0$ to $a_2[\text{pos\_2}]$, and ripple-increment `pos_2` by $1$.
   - Send $a_2$ ($1 + 2K$ bits) and discard all transient memory.

### 4.6 `Reconstruct(n, i, st, a_1, a_2)` (Strict Explicit-Address Bit-RAM)

Given $st = (\iota, r, y)$ and replies $(a_1, a_2)$:
1. Compute $m, N, d$ and reconstruct $G$ deterministically via Section 2.2.
2. Read the leading flag bit `flag` $= a_2[0]$.
3. **If `flag == 0` (rank-deficient branch):**
   - Scan $v = 1, 2, \dots, 2^d - 1$ maintaining cumulative block offset $\text{off}_v = \sum_{w=1}^{v-1} 2^{s_w}$: compute $c = G v$ and $Z_v = (z_0 < \dots < z_{s_v - 1}) = \{j : c_j = 0\}$ ($s_v = |Z_v|$).
   - At the first $v$ satisfying $y * c = 0$ (which exists by Lemma 5 below), extract the $s_v$-bit LSB-first integer $\mathrm{rank}_v(y) = \sum_{t=0}^{s_v - 1} y_{z_t} 2^t$ (defined as $0$ when $s_v = 0$), compute its BRGC step index $k = G_{s_v}^{-1}(\mathrm{rank}_v(y))$ via Lemma 2(1) ($k = 0$ when $s_v = 0$), read the single bit $a_1[\text{off}_v + k]$, discard all transient state, and output that bit.
4. **If `flag == 1` (full-rank branch):**
   - Form $M_y$ and compute the same canonical RREF nullspace basis $h_0, \dots, h_{r-1} \in \mathbb{F}_2^m$ ($r = m - d$) of $L_y^\perp$ as in `Answer_2`.
   - Precompute the $r$ single parity bits $\pi_t = h_t \cdot \iota \bmod 2 \in \{0, 1\}$ ($0 \le t < r$) in an $r$-bit transient array $\pi$.
   - Initialize running parity bit $p \leftarrow 0$, $\mathbb{F}_3$ accumulator $\mathrm{acc} \leftarrow 0$, $r$-bit ripple-carry counter $k \leftarrow 0$, and $(m+2)$-bit ripple-carry read pointer `pos_2` $\leftarrow 1$.
   - For step $k = 0, 1, \dots, 2^r - 1$:
     - If $k > 0$, let $t = \mathrm{ctz}(k)$ and update the single bit $p \leftarrow p \oplus \pi_t$.
     - Read $w_1 = a_2[\text{pos\_2}]$, ripple-increment `pos_2` by $1$, read $w_0 = a_2[\text{pos\_2}]$, and ripple-increment `pos_2` by $1$, forming $w = (w_1, w_0) \in \mathbb{F}_3$.
     - Update $\mathrm{acc} \leftarrow (\mathrm{acc} + w) \bmod 3$ if $p = 0$, else $\mathrm{acc} \leftarrow (\mathrm{acc} - w) \bmod 3$.
   - Compute $\Sigma = \mathrm{acc} \bmod 3$ if $r$ is even, and $\Sigma = (-\mathrm{acc}) \bmod 3$ if $r$ is odd (multiplying by $2^{-r} \equiv (-1)^r \pmod 3$).
   - Initialize $\mathrm{punc} \leftarrow 0$ and $\text{off} \leftarrow 0$. For $v = 1, 2, \dots, 2^d - 1$:
     - Compute $c = G v$, $Z_v = (z_0 < \dots < z_{s_v - 1})$, $x_v = y * (\mathbf{1} \oplus c)$, extract the LSB-first integer $\mathrm{rank}_v(x_v) = \sum_{t=0}^{s_v - 1} (x_v)_{z_t} 2^t$ ($0$ when $s_v = 0$), compute $k = G_{s_v}^{-1}(\mathrm{rank}_v(x_v))$ via Lemma 2(1), read $b_v = a_1[\text{off} + k] \in \{0, 1\}$, update $\mathrm{punc} \leftarrow (\mathrm{punc} + b_v) \bmod 3$, and update $\text{off} \leftarrow \text{off} + 2^{s_v}$.
   - Compute $\mathrm{out} = (\Sigma - \mathrm{punc}) \bmod 3 \in \{0, 1\}$, discard all transient state, and output $\mathrm{out}$.

---

## 5. Perfect Correctness Proof

We prove $\Pr[\mathsf{Reconstruct}(n, i, st, a_1, a_2) = DB[i]] = 1$ for every $n \ge 2$, every $DB \in \{0, 1\}^n$, every $i \in [n]$, and every mask $r \in \mathbb{F}_2^m$.

**Lemma 4 (Character Orthogonality and Affine-Flat Identity over $\mathbb{F}_3$).** For every linear subspace $L \subseteq \mathbb{F}_2^m$ with orthogonal complement $L^\perp = \{u \in \mathbb{F}_2^m : u \cdot z = 0 \; \forall z \in L\}$ and every $\iota \in \mathbb{F}_2^m$,
$$\sum_{u \in L^\perp} (-1)^{u \cdot \iota} W(u) \equiv |L^\perp| \cdot \sum_{z \in L} DB'[\iota \oplus z] \pmod 3.$$

*Proof.* Expanding $W(u) = \sum_{x \in \mathbb{F}_2^m} (-1)^{u \cdot x} DB'[x] \bmod 3$ and exchanging the finite sums gives
$$\sum_{u \in L^\perp} (-1)^{u \cdot \iota} W(u) \equiv \sum_{x \in \mathbb{F}_2^m} DB'[x] \sum_{u \in L^\perp} (-1)^{u \cdot (\iota \oplus x)} \pmod 3.$$
If $\iota \oplus x \in (L^\perp)^\perp = L$, every term in the inner sum is $+1$, so it equals $|L^\perp|$. If $\iota \oplus x \notin L$, there exists $u_0 \in L^\perp$ with $u_0 \cdot (\iota \oplus x) = 1$; the involution $u \mapsto u \oplus u_0$ of $L^\perp$ negates every term, so the inner sum equals $0$ in $\mathbb{Z}$ and hence modulo $3$. Writing $x = \iota \oplus z$ ($z \in L$) yields the identity. $\square$

**Lemma 5 (Rank Equivalence and Injectivity).** Let $\varphi_y : \mathbb{F}_2^d \to \mathbb{F}_2^m$ be the $\mathbb{F}_2$-linear map $\varphi_y(v) = y * c(v)$, with image $L_y = \varphi_y(\mathbb{F}_2^d)$. Then:
1. $L_y$ is the row space of $M_y$, so $\dim L_y = \mathrm{rank}(M_y)$ and $L_y^\perp = \ker(M_y)$.
2. $\mathrm{rank}(M_y) < d \iff \ker(\varphi_y) \ne \{0\} \iff y \in \bigcup_{v \in \mathbb{F}_2^d \setminus \{0\}} B_v$.

*Proof.* Since $c(v) = \bigoplus_{t=0}^{d-1} v_t c(e_t)$ and coordinatewise AND distributes over XOR, $\varphi_y(v) = \bigoplus_{t=0}^{d-1} v_t (y * c(e_t)) = v^T M_y$. Hence $L_y$ is the row space of $M_y$, $\dim L_y = \mathrm{rank}(M_y)$, and $u \in L_y^\perp \iff M_y u = 0$. Moreover, $\mathrm{rank}(M_y) < d \iff \exists v \ne 0$ with $y * c(v) = 0 \iff \exists v \ne 0$ with $\mathrm{supp}(y) \cap \mathrm{supp}(c(v)) = \emptyset \iff y \in \bigcup_{v \ne 0} B_v$. $\square$

**Lemma 6 (BRGC Indexing and Unpadded Virtual-Zero Equivalence).** For every $v \in \mathbb{F}_2^d \setminus \{0\}$ and every $x \in B_v$, the entry of $a_1$ at index $\text{off}_v + G_{s_v}^{-1}(\mathrm{rank}_v(x))$ equals $DB'[r \oplus x]$, where $\mathrm{rank}_v(x) = \sum_{t=0}^{s_v-1} x_{z_t} 2^t$ ($0$ when $s_v = 0$).

*Proof.* When $s_v = 0$, $B_v = \{0^m\}$, so $x = 0^m$, $\mathrm{rank}_v(x) = 0$, $k = G_0^{-1}(0) = 0$, and `Answer_1` executes a single iteration $k = 0$ with $x_{\mathrm{addr}} = r = r \oplus 0^m$, writing $DB'[r] = DB'[r \oplus x]$ at position $\text{off}_v + 0$. When $s_v \ge 1$, by Lemma 2, as $k$ runs from $0$ to $2^{s_v} - 1$, $G_{s_v}(k)$ visits every element of $\{0, 1\}^{s_v}$ once, flipping bit $\mathrm{ctz}(k)$ at step $k \ge 1$. Since `Answer_1` initializes $x_{\mathrm{addr}} = r$ at $k = 0$ and flips coordinate $Z_v[\mathrm{ctz}(k)]$ at step $k \ge 1$, at step $k$ we have $x_{\mathrm{addr}} = r \oplus x^{(k)}$, where $x^{(k)} \in B_v$ is the unique vector in $B_v$ with $\mathrm{rank}_v(x^{(k)}) = G_{s_v}(k)$. Because `Answer_1` reads $D'_1[x_{\mathrm{addr}}] = DB[x_{\mathrm{addr}} + 1] = DB'[x_{\mathrm{addr}}]$ when $x_{\mathrm{addr}} < n$ and outputs $0 = DB'[x_{\mathrm{addr}}]$ when $x_{\mathrm{addr}} \ge n$, it writes $DB'[r \oplus x^{(k)}]$ at position $\text{off}_v + k$. Setting $k = G_{s_v}^{-1}(\mathrm{rank}_v(x))$ yields $x^{(k)} = x$ and thus $a_1[\text{off}_v + k] = DB'[r \oplus x]$. $\square$

**Theorem 1 (Perfect Correctness).** For every $n \ge 2$, $DB \in \{0, 1\}^n$, $i \in [n]$, and $r \in \mathbb{F}_2^m$, `Reconstruct` outputs $DB[i] = DB'[\iota]$.

*Proof.* Consider the two exhaustive cases for $\rho = \mathrm{rank}(M_y)$:
- **Case 1 ($\rho < d$, so `flag == 0`):** Necessarily $d \ge 1$. By Lemma 5(2), $y \in \bigcup_{v \ne 0} B_v$, so the scan in `Reconstruct` finds the smallest $v \in \{1, \dots, 2^d - 1\}$ with $y * c(v) = 0$, meaning $y \in B_v$. By Lemma 6, $a_1[\text{off}_v + G_{s_v}^{-1}(\mathrm{rank}_v(y))] = DB'[r \oplus y] = DB'[\iota] = DB[i]$.
- **Case 2 ($\rho = d$, so `flag == 1`):** This always holds when $d = 0$ (where $L_y = \{0\}$, $L_y^\perp = \mathbb{F}_2^m$, $r = m$, and there are no puncture terms), and holds when $d \ge 1$ and $y \notin \bigcup_{v \ne 0} B_v$. By Lemma 5, $\dim L_y = d$, $\dim L_y^\perp = r = m - d$, and the RREF basis $h_0, \dots, h_{r-1}$ spans $L_y^\perp$. By Lemma 2, as $k$ runs from $0$ to $2^r - 1$, `Answer_2` visits each $u^{(k)} = \bigoplus_{t : (G_r(k))_t = 1} h_t \in L_y^\perp$ exactly once and sends $W(u^{(k)})$. In `Reconstruct`, the running parity bit starts at $p = 0 = u^{(0)} \cdot \iota$ and at step $k \ge 1$ updates $p \leftarrow p \oplus \pi_{\mathrm{ctz}(k)} = (u^{(k-1)} \oplus h_{\mathrm{ctz}(k)}) \cdot \iota = u^{(k)} \cdot \iota \bmod 2$. Hence $\mathrm{acc} \equiv \sum_{u \in L_y^\perp} (-1)^{u \cdot \iota} W(u) \pmod 3$. Since $|L_y^\perp| = 2^r \equiv (-1)^r \pmod 3$ and $((-1)^r)^{-1} \equiv (-1)^r \pmod 3$, Lemma 4 gives
  $$\Sigma \equiv (-1)^r \mathrm{acc} \equiv \sum_{z \in L_y} DB'[\iota \oplus z] \pmod 3.$$
  Because $\varphi_y$ is injective, $L_y = \{0\} \sqcup \{\varphi_y(v) : v \in \mathbb{F}_2^d \setminus \{0\}\}$ with all $2^d$ elements distinct. For each $v \ne 0$, since $\iota = r \oplus y$,
  $$\iota \oplus \varphi_y(v) = r \oplus y \oplus (y * c(v)) = r \oplus \bigl(y * (\mathbf{1} \oplus c(v))\bigr) = r \oplus x_v,$$
  where $x_v = y * (\mathbf{1} \oplus c(v))$ satisfies $\mathrm{supp}(x_v) \cap \mathrm{supp}(c(v)) = \emptyset$, so $x_v \in B_v$. By Lemma 6, $b_v = a_1[\text{off}_v + G_{s_v}^{-1}(\mathrm{rank}_v(x_v))] = DB'[r \oplus x_v] = DB'[\iota \oplus \varphi_y(v)]$. Therefore
  $$\Sigma - \mathrm{punc} \equiv DB'[\iota] + \sum_{v \ne 0} DB'[\iota \oplus \varphi_y(v)] - \sum_{v \ne 0} DB'[\iota \oplus \varphi_y(v)] = DB'[\iota] = DB[i] \pmod 3.$$
  Since $DB[i] \in \{0, 1\}$ and $0 \not\equiv 1 \pmod 3$, the canonical residue $\mathrm{out} \in \{0, 1\}$ equals $DB[i]$ deterministically on every randomness branch. $\square$

---

## 6. Perfect One-Server View Privacy

**Theorem 2 (Perfect One-Server View Indistinguishability).** Fix any $n \ge 2$, any $DB \in \{0, 1\}^n$, any two indices $i, i' \in [n]$, and either server $j \in \{1, 2\}$. Then $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$.

*Proof.* `Preprocess` is deterministic and takes only $(n, DB)$, so the persistent state $D'_j$ is a fixed deterministic function of $(n, DB)$, independent of $i$ and of client randomness. For any fixed $i \in [n]$ with $\iota = \mathrm{bin}_m(i - 1)$, `Query` draws $r \sim \mathrm{Unif}(\mathbb{F}_2^m)$, so $q_1 = r$ is uniform on $\mathbb{F}_2^m$, and since $r \mapsto \iota \oplus r$ is a bijection on $\mathbb{F}_2^m$, $q_2 = \iota \oplus r$ is also uniform on $\mathbb{F}_2^m$. Thus each individual server's received query distribution is $\mathrm{Unif}(\mathbb{F}_2^m)$, identically for $i$ and $i'$. Both `Answer_1` and `Answer_2` are deterministic algorithms of $(n, D'_j, q_j)$ using no local randomness and no inter-server communication; consequently, every component of $\mathsf{View}_j(DB, i)$ — including $D'_j$, $q_j$, all persistent memory addresses and values probed, all intermediate transient states, the branch flag and variable reply length of Server 2, and the outgoing reply $a_j$ — is a deterministic function of $(n, D'_j, q_j)$. The pushforward of $\mathrm{Unif}(\mathbb{F}_2^m)$ under this deterministic map is identical for $i$ and $i'$. There are no private client hints, no correlated setup coins, no inter-request state, and no computational assumptions. $\square$

---

## 7. Joint Worst-Case Resource Analysis

All bounds below hold jointly for the single protocol and parameter choice of Sections 2 and 4, worst-case over all $DB \in \{0, 1\}^n$, $i \in [n]$, and $r \in \mathbb{F}_2^m$.

### 7.1 Persistent Storage $S(n)$

Server 1 stores $|D'_1| = n$ bits; Server 2 stores $|D'_2| = 2N$ bits. Since $n \le N < 2n$,
$$S(n) = \max(|D'_1|, |D'_2|) = 2N < 4n = O(n), \qquad |D'_1| + |D'_2| = n + 2N < 5n.$$
No auxiliary persistent state or setup metadata is kept. This satisfies the storage admission cap $O(n (\log_2 n)^2)$ with normal form $(1, 0)$ and growth index $1$.

### 7.2 Online Persistent Data-Memory Bit Probes $T(n)$

- Server 1 probes at most $1$ persistent bit per step of `Answer_1` (and $0$ when $x_{\mathrm{addr}} \ge n$), so $T_1 \le A$.
- Server 2 probes $0$ persistent bits on the rank-deficient branch and exactly $2K$ persistent bits ($2$ bits per $u \in L_y^\perp$) on the full-rank branch, so $T_2 \le 2K$.
By Lemma 1 and Section 2.1, $A < K < 2N^\theta < 2\sqrt{3}\,n^\theta$, hence
$$T(n) = T_1 + T_2 \le A + 2K < 3K < 6 N^\theta < 6\sqrt{3}\,n^\theta < 11 n^\theta.$$
(No constant-probe bound is claimed; `constant_probe_bound` is `null`.)

### 7.3 Total Online Communication $C(n)$

Queries $(q_1, q_2)$ use $m + m = 2m$ bits. Replies $(a_1, a_2)$ use $A$ bits plus either $1$ bit (flag `0`) or $1 + 2K$ bits (flag `1`). With public $n$, lengths are publicly known and the 1-bit flag fully frames $a_2$. Hence
$$C(n) \le 2m + A + 1 + 2K < 2m + 1 + 3K < 2\lceil \log_2 n \rceil + 1 + 11 n^\theta = O(n^\theta).$$

### 7.4 Preprocessing Bit Operations $P(n)$

By Lemma 3, the DLOGTIME-uniform Boolean circuit family $\{C_n\}_{n \ge 2}$ computes $(D'_1, D'_2)$ from $(n, DB)$ in at most
$$P(n) \le 10 m N + 2N + n < 20 n \lceil \log_2 n \rceil + 5n = O(n \log_2 n)$$
fan-in-2 Boolean bit operations, including copying $DB$ into $D'_1$, zero-padding Layer 0, and executing all $m$ Stockham butterfly stages. This satisfies the preprocessing cap $O(n^3 \mathrm{polylog}\, n)$ with normal form $(1, 1)$ and growth index $1$.

### 7.5 Total Online Server Bit Work $U(n)$ (Scored)

We charge every phase of `Answer_1` and `Answer_2` under strict per-array explicit-address bit-RAM (and also note the flat single-address-space bound):

1. **Parameter and generator reconstruction (both servers):**
   - Computing $m = \lceil \log_2 n \rceil$, $N = 2^m$, and $d = \max\{t : 2^{2t} 3^m \le 2^{2m}\}$ by exact binary integer arithmetic on $O(m)$-bit numbers ($3^m$ by repeated multiplication by $3$, shifting by $2t$, comparing against $2^{2m}$) costs $O(m^3)$ bit operations (even with explicit $O(\log m)$ scratch-register indexing).
   - When $d \ge 1$, constructing $G$ runs $m$ stages over $2^d$ candidates $g$ and $2^d - 1$ messages $v$. Each weight $W_j[v]$ has at most $j + 1 \le m + 1$ bits, and the table $W$ has size $(2^d - 1)(m + 1)$ bits (address width $O(d + \log m) = O(m)$). Computing $g \cdot v$ ($O(d \log m)$), reading $W_j[v]$ ($O(m^2)$), and adding to $S_j(g)$ ($O(m \log m)$) costs $O(m^2)$ bit ops per $(j, g, v)$ triple, totaling $O(m \cdot 2^{2d} \cdot m^2) = O(2^{2d} m^3)$ bit operations. Since $2d \le 2\xi m = (2 - \log_2 3) m$ and $2 - \log_2 3 < \frac{1}{2}\log_2 3 = \theta$ (equivalently $4 < 3^{3/2}$, i.e., $16 < 27$), we have
     $$2^{2d} \le N^{2 - \log_2 3} = O(n^{2 - \log_2 3}), \qquad 2 - \log_2 3 \approx 0.41504 < 0.79248 \approx \theta,$$
     so $O(2^{2d} m^3) = o(n^\theta)$.
2. **`Answer_1` streaming loop:**
   - Computing $A = \sum_{v=1}^{2^d - 1} W_m[v]$ from $W_m$ takes $O(2^d m \log(m+2)) = o(n^\theta)$ bit ops. Across all $v \in \{1, \dots, 2^d - 1\}$, computing $c(v) = G v$ and building $Z_v$ (size $s_v \le m$ entries of width $O(\log m)$) costs $O(2^d m^2 \log(m+2)) = o(n^\theta)$.
   - For each block $B_v$ ($2^{s_v}$ steps):
     - By Lemma 2(3), the $s_v$-bit ripple-carry counter $k$ performs $< 2 \cdot 2^{s_v}$ bit updates ($0$ when $s_v = 0$), each costing $O(\log(m+2))$ bit ops to index into the $s_v$-bit counter register: $O(2^{s_v} \log(m+2))$ total.
     - Looking up $p = Z_v[\mathrm{ctz}(k)]$ ($\lceil \log_2(m+1) \rceil$ bit reads from an $O(m \log m)$-bit array) costs $O((\log(m+2))^2)$ per step ($k > 0$).
     - Flipping bit $p$ of the $m$-bit register $x_{\mathrm{addr}}$ costs $O(\log(m+2))$ per step ($k > 0$).
     - Comparing $m$-bit $x_{\mathrm{addr}}$ with $n$ and probing $D'_1[x_{\mathrm{addr}}]$ (if $x_{\mathrm{addr}} < n$) at its explicit $m$-bit address costs $O(m \log(m+2))$ bit ops per step under strict per-array bit-RAM.
     - Writing the bit into $a_1[\text{pos\_1}]$ (explicit $m$-bit address) costs $O(m)$ bit ops per step, and by Lemma 2(3) the $A$ ripple-carry increments of `pos_1` perform $< 2A$ bit updates total, costing $O(A \log(m+2))$ across all blocks.
   - Summing over all $v \in \{1, \dots, 2^d - 1\}$ ($\sum_v 2^{s_v} = A < K$): `Answer_1` uses $O(A \cdot m \log(m+2) + 2^{2d} m^3) = O(n^\theta \log_2 n \log_2(\log_2 n + 2))$ bit operations.
3. **`Answer_2` RREF and streaming loop:**
   - Constructing $M_y$ ($d \times m$ bits) and computing its RREF and nullspace basis $h_0, \dots, h_{r-1}$ ($r \cdot m \le m^2$ bits) by Gauss–Jordan elimination over $\mathbb{F}_2$ costs $O(m^3 \log(m+2))$ bit operations (even charging $O(\log m)$ per bit access in $M_y$ and $H$).
   - On the rank-deficient branch, emitting `0` costs $O(1)$ additional bit ops.
   - On the full-rank branch ($K = 2^r$ steps):
     - By Lemma 2(3), the $r$-bit ripple-carry counter $k$ performs $< 2K$ bit updates ($O(K \log(m+2))$ bit ops).
     - Updating $u \leftarrow u \oplus h_{\mathrm{ctz}(k)}$ reads $m$ bits from the $(r \cdot m)$-bit array $H$ (address width $O(\log(m+2))$) and XORs them into $u$, costing $O(m \log(m+2))$ bit ops per step.
     - Probing the 2 persistent bits $(w_1, w_0)$ of $D'_2[u]$ at explicit $(m+1)$-bit addresses $2u, 2u+1$ and writing them sequentially to $a_2[\text{pos\_2}]$ costs $O(m)$ bit ops per step, and by Lemma 2(3) the $1 + 2K$ unit ripple-carry increments of `pos_2` perform $< 2(1 + 2K)$ bit updates total, costing $O(K \log(m+2))$ across the loop.
   - Total for `Answer_2`: $O(K \cdot m \log(m+2) + 2^{2d} m^3) = O(n^\theta \log_2 n \log_2(\log_2 n + 2))$ bit operations.

Combining both servers gives direct worst-case total online server bit work
$$U(n) = O\!\left(n^\theta \log_2 n \cdot \log_2(\log_2 n + 2)\right)$$
under per-array explicit-address bit-RAM. Under the harsher single-flat-address-space bit-RAM convention (charging $O(m)$ for every bit access including small $O(m^2)$-bit arrays), each step of `Answer_1` and `Answer_2` costs $O(m^2)$ bit ops, giving $U(n) = O(n^\theta (\log_2 n)^2)$. In **both** conventions, since $\alpha^* - \theta > 10^{-128} > 0$ (Section 8 and `certificate.md`),
$$U(n) = O\!\left(n^\theta (\log_2 n)^2\right) = o(n^{\alpha^*}) = O(n^{\alpha^*}).$$

### 7.6 Total Client Bit Work $L(n)$

- **`Query`:** Computing $m, \iota$, drawing $m$ random bits $r$, and computing $y = \iota \oplus r$ costs $O(m^2)$ bit operations.
- **`Reconstruct`:**
  - Reconstructing $G$ costs $O(2^{2d} m^3) = o(n^\theta)$ bit ops.
  - On `flag == 0`: scanning $v = 1, \dots, 2^d - 1$ takes $O(2^d m^2 \log m) = o(n^\theta)$ bit ops; prefix-XOR inversion $G_{s_v}^{-1}$ takes $O(m^2 \log m)$ bit ops; reading $a_1[\text{off}_v + k]$ takes $O(m)$ bit ops.
  - On `flag == 1`: computing $M_y$, RREF basis $h_0, \dots, h_{r-1}$, and all $r$ parity bits $\pi_t = h_t \cdot \iota \bmod 2$ takes $O(m^3 \log(m+2))$ bit ops. Streaming $a_2$ over $K = 2^r$ steps uses:
    - $< 2K$ ripple-carry bit updates on $k$ ($O(K \log(m+2))$ total),
    - reading the single bit $\pi_{\mathrm{ctz}(k)}$ from the $r$-bit array $\pi$ ($O(\log(m+2))$ per step),
    - reading the two bits $w_1, w_0$ sequentially from $a_2[\text{pos\_2}]$ at explicit $(m+2)$-bit addresses ($O(m)$ per step),
    - updating $p$ and the 2-bit $\mathbb{F}_3$ accumulator $\mathrm{acc}$ ($O(1)$ per step),
    - performing $2K$ unit ripple-carry increments of `pos_2` ($< 4K$ bit updates by Lemma 2(3), costing $O(K \log(m+2))$ total — never computing `pos_2 + 1`).
    Thus streaming $a_2$ costs $O(K m) = O(n^\theta \log_2 n)$ bit ops under per-array explicit-address bit-RAM!
  - Subtracting the $2^d - 1$ puncture bits from $a_1$ computes $c(v), Z_v, x_v, G_{s_v}^{-1}(\mathrm{rank}_v(x_v))$, and probes $a_1[\text{off}_v + k]$ once per $v \ne 0$, costing $O(2^d m^2 \log(m+2)) = o(n^\theta)$ bit ops.
  - Total client work: $L(n) = O(n^\theta \log_2 n)$ under per-array explicit-address bit-RAM (and $O(n^\theta (\log_2 n)^2)$ under single-flat-address-space bit-RAM). In both conventions, $L(n) = o(n^{\alpha^*}) = O(n^{\alpha^*})$.

---

## 8. Exact Rational Certificate and Joint Resource Summary

In `certificate.md`, using the exact rational identities $2 = (4/3)^2(9/8)$ and $3 = (4/3)^3(9/8)^2$ with $a = \operatorname{artanh}(1/7)$ and $b = \operatorname{artanh}(1/17)$, we prove:
1. $P$ and $Q$ are 64-digit positive integers satisfying an explicit Bézout identity $u P + v Q = 1$, so $\gcd(P, Q) = 1$ and $\alpha^* = P/Q$ is canonical under `pir-bounds-v0`.
2. $\theta = \frac{3a + 2b}{4a + 2b}$, and explicit integer-scaled enclosures at scale $10^{135}$ (81 terms for $a$, 57 terms for $b$, with rigorous geometric tail bounds) verify
   $$\alpha^* - \theta = \frac{(4P - 3Q) a - (2Q - 2P) b}{Q(4a + 2b)} > 10^{-128} > 0.$$
3. By the exponential Taylor-series lower bound $n^\varepsilon > (\varepsilon \ln 2 \cdot \log_2 n)^r / r!$ for $\varepsilon = \alpha^* - \theta > 10^{-128}$ and any integer $r > c$, we have $n^\theta (\log_2 n)^c = o(n^{\alpha^*}) = O(n^{\alpha^*})$ for every fixed $c \ge 0$.

For this single uniform protocol and parameter choice, all six declared resource bounds hold jointly and worst-case for all sufficiently large $n$ (with correctness and perfect privacy for all $n \ge 2$):

| Claim | Resource | Direct worst-case bound | Declared envelope (`bounds.json`) | Growth index |
|---:|---|---|---|---|
| 0 | $T(n)$, total persistent bit probes | $< 11 n^\theta$ | $n^{\alpha^*}$ | $\alpha^*$ |
| 1 | $S(n)$, max persistent bits on one server | $2N < 4n$ (total $n + 2N < 5n$) | $n$ | $1$ |
| 2 | $C(n)$, total query and reply bits | $< 2\lceil \log_2 n \rceil + 1 + 11 n^\theta$ | $n^{\alpha^*}$ | $\alpha^*$ |
| 3 | $P(n)$, total preprocessing bit operations | $< 20 n \lceil \log_2 n \rceil + 5n$ | $n \log_2 n$ | $1$ |
| 4 | $U(n)$, total online server bit operations (**scored**) | $O(n^\theta \log_2 n \log_2(\log_2 n + 2))$ | $n^{\alpha^*}$ | $\alpha^*$ |
| 5 | $L(n)$, total client bit operations | $O(n^\theta \log_2 n)$ | $n^{\alpha^*}$ | $\alpha^*$ |

Every admission budget of `pir-server-work-v1` is satisfied: $S(n) = O(n) \le O(n (\log_2 n)^2)$, $P(n) = O(n \log_2 n) \le O(n^3 \mathrm{polylog}\, n)$, and $\alpha^* < 4/5 < 9/10$ for $C, U, L$. Under `pir-bounds-v0`, $k(n^{\alpha^*}) = \alpha^*$ and $k(n) = k(n \log_2 n) = 1$, so claim 4 ($U$) supplies the scored polynomial growth index $\alpha^* = P/Q \approx 0.792481250360578$ upon atomic acceptance of all six claims.
