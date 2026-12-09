# Asymmetric Two-Server PIR from Punctured Affine Flats: Server-Work Index 65/82

## Provenance and Scope

This submission presents a compact, single-file, self-contained construction and
bit-operation proof of a two-server information-theoretic PIR scheme with
preprocessing achieving worst-case total online server bit-work
$U(n) = O(n^{65/82}(\log_2 n)^4)$, giving polynomial growth index
$65/82 \approx 0.7926829$, jointly with linear storage $S(n) = O(n)$ and
preprocessing $P(n) = O(n(\log_2 n)^3)$.

**Relation to prior work.** Relative to the repository reference baseline
(Henzinger and Ragavan, *Two-Server Private Information Retrieval in Sublinear
Time and Quasilinear Space*, EUROCRYPT 2026, ePrint 2025/2008; index
$41/50 = 0.82$, $S = O(n\log_2 n)$, $P = O(n^2(\log_2 n)^4)$), this construction
replaces symmetric multilinear polynomial evaluation with an asymmetric
raw-table and $\mathbb{F}_3$ Walsh–Hadamard punctured-affine-flat architecture.
That asymmetric punctured-affine-flat architecture was introduced in internal
testing summarized in the repository's public report
`depir-cheaper-yukon-summary.pdf` (submission `1c58ad0e`, and re-evaluated in
production candidate `0ccb1267`). This proof is written independently and
completely from scratch, establishing every algorithm, exact integer-scaled
derandomization step, bit-level RAM charge, and an elementary three-line
hand-checkable rational certificate for $3^{41} < 2^{65}$ (avoiding any
negative-logarithmic-power absorption or large finite-layout table claims). It
also tightens the direct polylogarithmic online server work bound to
$O(n^{65/82}(\log_2 n)^4)$ with explicit binary addressing throughout.

---

## 1. Notation, Public Parameters, and Representations

Fix an integer $n \ge 2$ and a database $DB \in \{0,1\}^n$ indexed by
$i \in [n] = \{1, \dots, n\}$. All logarithms are base $2$.

1. **Padded domain.** Let $m = \lceil \log_2 n \rceil \ge 1$ and $N = 2^m$, so
   $n \le N < 2n$ and $\log_2 n \le m < \log_2 n + 1 \le 2\log_2 n$.
   Identify each integer $x \in \{0, \dots, N-1\}$ with its $m$-bit binary
   vector $\mathrm{bin}_m(x) \in \mathbb{F}_2^m$ (least-significant bit at
   coordinate $0$). For an index $i \in [n]$, write $\iota = \mathrm{bin}_m(i-1)
   \in \mathbb{F}_2^m$. Define the zero-padded database $DB_{\mathrm{pad}} :
   \mathbb{F}_2^m \to \{0,1\}$ by
   $$DB_{\mathrm{pad}}[\mathrm{bin}_m(t)] = \begin{cases} DB[t+1] & \text{if } 0 \le t < n,\\ 0 & \text{if } n \le t < N. \end{cases}$$
   Thus $DB_{\mathrm{pad}}[\iota] = DB[i]$ for every $i \in [n]$.

2. **Vector operations.** For $u, x \in \mathbb{F}_2^m$, write $u \oplus x$ for
   coordinatewise XOR, $u \cdot x = \sum_{j=0}^{m-1} u_j x_j \bmod 2$ for the
   $\mathbb{F}_2$ inner product, $u * x$ for the coordinatewise AND
   $(u * x)_j = u_j x_j$, $\mathbf{1} = (1,\dots,1) \in \mathbb{F}_2^m$,
   $\mathrm{supp}(x) = \{j \in \{0,\dots,m-1\} : x_j = 1\}$, and
   $\mathrm{wt}(x) = |\mathrm{supp}(x)|$. For a linear subspace
   $L \subseteq \mathbb{F}_2^m$, write
   $L^\perp = \{u \in \mathbb{F}_2^m : u \cdot z = 0 \ \forall z \in L\}$.

3. **Code dimension $d$.** Define the public integer parameter
   $$d = \max\left\{t \in \mathbb{Z}_{\ge 0} : 2^{2t} \cdot 3^m \le 2^{2m}\right\}.\tag{1}$$
   Because $3^m < 4^m = 2^{2m}$ for every $m \ge 1$, the set in (1) contains
   $t = 0$ and is bounded above by $m$, so $d \in \{0, 1, \dots, m-1\}$ is
   uniquely defined for every $n \ge 2$. (Specifically, $d = 0$ for
   $1 \le m \le 4$ and $d \ge 1$ for $m \ge 5$.)

4. **Walsh–Hadamard transform over $\mathbb{F}_3$.** Define
   $W : \mathbb{F}_2^m \to \mathbb{F}_3 = \{0, 1, 2\}$ by
   $$W(u) = \sum_{x \in \mathbb{F}_2^m} (-1)^{u \cdot x} DB_{\mathrm{pad}}[x] \bmod 3,\tag{2}$$
   where each bit $DB_{\mathrm{pad}}[x] \in \{0,1\}$ is viewed as an element of
   $\mathbb{F}_3$ and $(-1)^0 = 1$, $(-1)^1 = 2 \equiv -1 \pmod 3$.
   Each residue $W(u) \in \{0,1,2\}$ is stored as a fixed 2-bit integer
   (`00`, `01`, `10`).

---

## 2. Deterministic Code Construction (Method of Conditional Expectations)

For $d = 0$, the code is empty ($G$ has $0$ columns and there are no nonzero
messages $v \in \mathbb{F}_2^0$). For $d \ge 1$, we construct a deterministic,
public generator matrix $G \in \mathbb{F}_2^{m \times d}$ with rows
$g_0, \dots, g_{m-1} \in \mathbb{F}_2^d$. Each message $v \in \mathbb{F}_2^d$
maps to the codeword $c(v) = Gv \in \mathbb{F}_2^m$ whose $j$-th bit is
$c(v)_j = g_j \cdot v \bmod 2$.

Define the potential
$$\Phi(G) = \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} 2^{-\mathrm{wt}(c(v))}.\tag{3}$$

**Algorithm `BuildGenerator(m, d)`.**
- If $d = 0$, return the empty matrix.
- Identify each integer $v \in \{1, \dots, 2^d - 1\}$ and each candidate row
  $g \in \{0, \dots, 2^d - 1\}$ with its $d$-bit binary vector
  $\mathrm{bin}_d(\cdot) \in \mathbb{F}_2^d$ (least-significant bit at
  coordinate $0$).
- Maintain an array of positive integers $W_{\mathrm{pot}}[v]$ for
  $v \in \{1, \dots, 2^d - 1\}$. Initialize $W_{\mathrm{pot}}[v] = 1$
  for all $v$.
- For stage $j = 0, 1, \dots, m-1$:
  - For each candidate row $g \in \{0, 1, \dots, 2^d - 1\}$ (identified with
    $\mathbb{F}_2^d$), compute the exact integer score
    $$S_j(g) = \sum_{v=1}^{2^d - 1} W_{\mathrm{pot}}[v] \cdot \bigl(2 - (g \cdot v \bmod 2)\bigr).$$
  - Select $g_j \in \{0, \dots, 2^d - 1\}$ minimizing $S_j(g)$, breaking ties
    deterministically by choosing the smallest integer $g$.
  - Update $W_{\mathrm{pot}}[v] \leftarrow W_{\mathrm{pot}}[v] \cdot
    \bigl(2 - (g_j \cdot v \bmod 2)\bigr)$ for every $v \in \{1, \dots, 2^d - 1\}$.
- Return the $m \times d$ binary matrix $G$ with rows $g_0, \dots, g_{m-1}$.

**Lemma 1 (Potential bound and injectivity of $c$).** For every $m \ge 1$ and
$d \ge 1$ satisfying (1), `BuildGenerator(m, d)` produces $G \in \mathbb{F}_2^{m \times d}$
with
$$\Phi(G) \le (2^d - 1)\left(\frac{3}{4}\right)^m < 1,\tag{4}$$
and therefore $\mathrm{wt}(c(v)) \ge 1$ for every $v \in \mathbb{F}_2^d \setminus \{0\}$.

*Proof.* After $j \in \{0, \dots, m\}$ rows have been fixed, let
$\mathrm{wt}_j(c(v)) = \sum_{t=0}^{j-1} (g_t \cdot v \bmod 2)$. By induction on
$j$, $W_{\mathrm{pot}}[v] = 2^{j - \mathrm{wt}_j(c(v))} \in \{1, \dots, 2^j\}$
at the end of stage $j-1$ (starting from $W_{\mathrm{pot}}[v] = 1 = 2^{0-0}$
at $j = 0$). Define
$$\Psi_j = 2^{-j}\left(\frac{3}{4}\right)^{m-j} \sum_{v=1}^{2^d - 1} W_{\mathrm{pot}}[v]
 = \sum_{v=1}^{2^d - 1} 2^{-\mathrm{wt}_j(c(v))}\left(\frac{3}{4}\right)^{m-j}.$$
At $j = 0$, $\Psi_0 = (2^d - 1)(3/4)^m$; at $j = m$, $\Psi_m = \Phi(G)$.
Fix stage $j \in \{0, \dots, m-1\}$. For every fixed $v \in \mathbb{F}_2^d
\setminus \{0\}$, the linear functional $g \mapsto g \cdot v \bmod 2$ takes
value $0$ on exactly $2^{d-1}$ elements of $\mathbb{F}_2^d$ and value $1$ on
exactly $2^{d-1}$ elements. Hence
$$\frac{1}{2^d} \sum_{g \in \mathbb{F}_2^d} \bigl(2 - (g \cdot v \bmod 2)\bigr)
 = \frac{1}{2}(2 + 1) = \frac{3}{2}.$$
Summing over $v \in \{1, \dots, 2^d - 1\}$ yields
$$\frac{1}{2^d} \sum_{g \in \mathbb{F}_2^d} S_j(g)
 = \frac{3}{2} \sum_{v=1}^{2^d - 1} W_{\mathrm{pot}}[v].$$
Because $g_j$ minimizes $S_j(g)$, the updated sum satisfies
$\sum_{v=1}^{2^d - 1} W_{\mathrm{pot}}^{\text{new}}[v] = S_j(g_j) \le
\frac{3}{2}\sum_{v=1}^{2^d - 1} W_{\mathrm{pot}}[v]$. Multiplying by
$2^{-(j+1)}(3/4)^{m-j-1}$ gives
$$\Psi_{j+1} \le 2^{-(j+1)}\left(\frac{3}{4}\right)^{m-j-1} \cdot \frac{3}{2}
 \sum_{v=1}^{2^d - 1} W_{\mathrm{pot}}[v] = \Psi_j.$$
Therefore $\Phi(G) = \Psi_m \le \Psi_0 = (2^d - 1)(3/4)^m$.
To verify $(2^d - 1)(3/4)^m < 1$, note from (1) that $2^{2d} 3^m \le 2^{2m}$, so
$$\left(2^d \left(\frac{3}{4}\right)^m\right)^2
 = \frac{2^{2d} \cdot 3^m}{2^{2m}} \cdot \frac{3^m}{2^{2m}}
 \le 1 \cdot \left(\frac{3}{4}\right)^m < 1.$$
Hence $\Phi(G) < 2^d(3/4)^m < 1$. Because every summand $2^{-\mathrm{wt}(c(v))}$
in (3) is positive and strictly less than $1$, every $v \ne 0$ satisfies
$\mathrm{wt}(c(v)) \ge 1$. $\square$

**Codeword-zero blocks and the raw list.** For each $v \in \{1, \dots, 2^d - 1\}$,
let $Z_v = \{j \in \{0, \dots, m-1\} : c(v)_j = 0\}$ in increasing order
$j_0 < j_1 < \dots < j_{s_v - 1}$, where $s_v = |Z_v| = m - \mathrm{wt}(c(v))$.
Define the block
$$B_v = \{x \in \mathbb{F}_2^m : \mathrm{supp}(x) \cap \mathrm{supp}(c(v)) = \emptyset\}
 = \{x \in \mathbb{F}_2^m : x * c(v) = 0\},\qquad |B_v| = 2^{s_v}.$$
Enumerate $B_v$ in canonical order $\mathrm{expand}_v(0), \dots,
\mathrm{expand}_v(2^{s_v} - 1)$, where for $k \in \{0, \dots, 2^{s_v} - 1\}$,
$\mathrm{expand}_v(k) \in \mathbb{F}_2^m$ places the $t$-th bit of $k$ at
coordinate $j_t \in Z_v$ and $0$ elsewhere. Conversely, any $x \in B_v$ has
exact rank $\mathrm{rank}_v(x) = \sum_{t=0}^{s_v - 1} x_{j_t} 2^t \in
\{0, \dots, 2^{s_v} - 1\}$. (When $s_v = 0$, i.e., $c(v) = \mathbf{1}$ and
$Z_v = \emptyset$, the empty sum convention gives $B_v = \{0\}$, $|B_v| = 1$,
$\mathrm{expand}_v(0) = 0$, and $\mathrm{rank}_v(0) = 0$; this occurs for
$d = 1$ and $5 \le m \le 9$, i.e., $17 \le n \le 512$.) The **raw list** is the concatenation of all blocks
$B_1, B_2, \dots, B_{2^d - 1}$ in order (keeping any repeated addresses across
different blocks and charging every occurrence). Its total length is
$$A = \sum_{v=1}^{2^d - 1} |B_v| = \sum_{v=1}^{2^d - 1} 2^{m - \mathrm{wt}(c(v))} = 2^m \Phi(G).\tag{5}$$
For $d = 0$, the raw list is empty and $A = 0$.

---

## 3. The Five Protocol Algorithms

The protocol is uniform, single-round, deterministic in setup and server
answering, and uses a stateless client with no private hints or server-to-server
online communication.

1. **`Preprocess(n, DB)`.**
   - Compute $m = \lceil \log_2 n \rceil$ and $N = 2^m$.
   - Build $DB_{\mathrm{pad}} \in \{0,1\}^N$ by copying $DB$ into positions
     $0, \dots, n-1$ and writing $0$ to positions $n, \dots, N-1$. This $N$-bit
     array is Server 1's persistent state $D'_1$.
   - Initialize an array $W$ of $N$ two-bit entries with $W[x] = DB_{\mathrm{pad}}[x]
     \in \{0, 1\} \subset \mathbb{F}_3$ for $x \in \{0, \dots, N-1\}$.
   - Perform the in-place $\mathbb{F}_3$ Walsh–Hadamard butterfly in $m$ passes
     $s = 0, 1, \dots, m-1$: for every $x \in \{0, \dots, N-1\}$ with bit $s$
     equal to $0$, let $x' = x \oplus 2^s$, read $a = W[x]$ and $b = W[x']$, and
     write $W[x] \leftarrow (a + b) \bmod 3$ and $W[x'] \leftarrow (a - b) \bmod 3$.
     By standard induction on $s$, after pass $s$, $W[u] = \sum_{x \in \{0,1\}^m:\,
     x_{>s}=u_{>s}} (-1)^{\sum_{t=0}^s u_t x_t} DB_{\mathrm{pad}}[x] \bmod 3$;
     hence after pass $m-1$, $W$ equals (2) identically. This $2N$-bit array is
     Server 2's persistent state $D'_2$.
   - Discard the original $DB$ and all temporary state. Neither server keeps any
     other persistent data (the public integer $n$ is supplied to each server on
     every query; even storing $n$ or $m$ explicitly would add only $O(\log n)$
     bits).

2. **`Query(n, i)`.**
   - Compute $m = \lceil \log_2 n \rceil$ and $\iota = \mathrm{bin}_m(i-1) \in \mathbb{F}_2^m$.
   - Sample $r \leftarrow \mathbb{F}_2^m$ uniformly at random ($m$ independent
     unbiased coins) and set $y = \iota \oplus r$.
   - Send $q_1 = r$ ($m$ bits) to Server 1 and $q_2 = y$ ($m$ bits) to Server 2.
   - Retain transient state $st = (\iota, r, y)$ only until `Reconstruct` finishes;
     retain nothing across queries.

3. **`Answer_1(n, D'_1, q_1)`.** (Raw server; receives $r = q_1$.)
   - Compute $m, d$ from $n$ and run `BuildGenerator(m, d)` in transient memory.
   - If $d = 0$, return the empty bit string ($0$ bits, $0$ probes).
   - Otherwise, for $v = 1, \dots, 2^d - 1$ in order: compute $c(v) = Gv$, find
     the sorted zero-position list $Z_v$, and for $k = 0, \dots, 2^{|Z_v|} - 1$,
     compute $x = \mathrm{expand}_v(k)$, probe the single bit
     $D'_1[r \oplus x] = DB_{\mathrm{pad}}[r \oplus x]$, and append it to reply $a_1$.
   - Return $a_1$ (0-indexed bit string of exact length $A$, indexed by
     $0, \dots, A-1$, contrasting with 1-indexed $DB[1..n]$).

4. **`Answer_2(n, D'_2, q_2)`.** (Walsh server; receives $y = q_2$.)
   - Compute $m, d$ from $n$ and run `BuildGenerator(m, d)` in transient memory.
   - If $d \ge 1$, scan $v = 1, \dots, 2^d - 1$, compute $c(v) = Gv$, and test
     whether $y * c(v) = 0$. If any $v \ge 1$ satisfies $y * c(v) = 0$ (i.e.,
     $y \in \bigcup_{v \ne 0} B_v$), perform **zero** persistent memory probes
     and return the 1-bit reply $a_2 = \texttt{0}$.
   - Otherwise (either $d = 0$, or $d \ge 1$ and $y \notin \bigcup_{v \ne 0} B_v$):
     - If $d = 0$, set the canonical basis of $L_y^\perp = \mathbb{F}_2^m$ to
       $h_t = e_t$ ($t = 0, \dots, m-1$), where $e_t$ is the $t$-th standard
       basis vector ($1$ at coordinate $t$, $0$ elsewhere).
     - If $d \ge 1$, form the $d \times m$ binary matrix $B_y$ whose rows are
       $b_a = y * c(e_a)$ for $a = 0, \dots, d-1$ (where $e_a$ is the $a$-th
       standard basis vector of $\mathbb{F}_2^d$). By Lemma 3 below, $B_y$ has
       full rank $d$. Compute its unique reduced row echelon form (RREF)
       $R \in \mathbb{F}_2^{d \times m}$ over $\mathbb{F}_2$, with pivot columns
       $p_0 < \dots < p_{d-1}$ and complementary free columns
       $f_0 < \dots < f_{m-d-1}$. For each $t \in \{0, \dots, m-d-1\}$, define
       $h_t \in \mathbb{F}_2^m$ explicitly by
       $$(h_t)_{f_t} = 1, \qquad (h_t)_{f_{t'}} = 0 \ \ (t' \ne t),
         \qquad (h_t)_{p_r} = R_{r, f_t} \ \ (0 \le r < d).$$
       For every row $r$ of $R$, $(R h_t^T)_r = R_{r, p_r}(h_t)_{p_r} \oplus
       R_{r, f_t}(h_t)_{f_t} = R_{r, f_t} \oplus R_{r, f_t} = 0$, so
       $h_t \in \ker(R) = \ker(B_y) = L_y^\perp$; moreover, restricting
       $h_0, \dots, h_{m-d-1}$ to the free columns yields $I_{m-d}$, so they
       are linearly independent and form a unique canonical basis of $L_y^\perp$.
     - Output the 1-bit header $\texttt{1}$, then for each $\beta \in \{0, \dots,
       2^{m-d} - 1\}$ in increasing integer order, compute
       $u(\beta) = \bigoplus_{t=0}^{m-d-1} \beta_t h_t$, probe the 2 bits of
       $D'_2[u(\beta)] = W(u(\beta))$ at addresses $2u(\beta)$ and
       $2u(\beta)+1$, and append them to $a_2$.
   - Return $a_2$ (length $1$ bit in the empty branch, or $1 + 2^{m-d+1}$ bits
     in the Walsh branch).

5. **`Reconstruct(n, i, st, a_1, a_2)`.**
   - Compute $m, d$ from $n$ and run `BuildGenerator(m, d)` in transient memory.
   - If $d \ge 1$, scan $v = 1, \dots, 2^d - 1$ maintaining the cumulative offset
     $\mathrm{off}(v) = \sum_{v'=1}^{v-1} 2^{m - \mathrm{wt}(c(v'))}$. If
     $y * c(v) = 0$ for some $v \ge 1$, let $v^*$ be the first such $v$: then
     $y \in B_{v^*}$, so read the single bit at 0-based index
     $\mathrm{off}(v^*) + \mathrm{rank}_{v^*}(y)$ of $a_1$ and output it.
   - Otherwise (no $v \ge 1$ has $y * c(v) = 0$, including $d = 0$):
     - Recompute the identical canonical basis $h_0, \dots, h_{m-d-1}$ of
       $L_y^\perp$ via RREF on $B_y$ (or $h_t = e_t$ when $d = 0$).
     - Compute $\Sigma_{\mathrm{raw}} \in \mathbb{F}_3$ by reading the $2^{m-d}$
       two-bit residues $W(u(\beta))$ after the leading $\texttt{1}$-bit of $a_2$:
       $$\Sigma_{\mathrm{raw}} = \sum_{\beta=0}^{2^{m-d}-1} (-1)^{u(\beta) \cdot \iota} W(u(\beta)) \bmod 3.$$
     - Set $\sigma = 1$ if $m - d$ is even and $\sigma = 2$ if $m - d$ is odd
       (so $\sigma \cdot 2^{m-d} \equiv 1 \pmod 3$), and compute
       $\Sigma = \sigma \cdot \Sigma_{\mathrm{raw}} \bmod 3$.
     - Initialize $P_{\mathrm{sum}} = 0 \in \mathbb{F}_3$. If $d \ge 1$, scan
       $v = 1, \dots, 2^d - 1$ with cumulative offset $\mathrm{off}(v)$: compute
       $x_v = y * (\mathbf{1} \oplus c(v)) \in B_v$, read the bit at 0-based
       index $\mathrm{off}(v) + \mathrm{rank}_v(x_v)$ of $a_1$, and update
       $P_{\mathrm{sum}} \leftarrow (P_{\mathrm{sum}} + a_1[\mathrm{off}(v) + \mathrm{rank}_v(x_v)]) \bmod 3$.
     - Output $(\Sigma - P_{\mathrm{sum}}) \bmod 3 \in \{0, 1\}$.

---

## 4. Proof of Perfect Correctness

**Lemma 2 (Character orthogonality and affine flat sum).** For every linear
subspace $L \subseteq \mathbb{F}_2^m$ and every $\iota \in \mathbb{F}_2^m$,
$$\sum_{u \in L^\perp} (-1)^{u \cdot \iota} W(u)
 \equiv |L^\perp| \cdot \sum_{z \in L} DB_{\mathrm{pad}}[\iota \oplus z] \pmod 3.\tag{6}$$

*Proof.* Substituting (2) into the left-hand side and exchanging finite sums,
$$\sum_{u \in L^\perp} (-1)^{u \cdot \iota} W(u)
 \equiv \sum_{x \in \mathbb{F}_2^m} DB_{\mathrm{pad}}[x]
        \sum_{u \in L^\perp} (-1)^{u \cdot (\iota \oplus x)} \pmod 3.$$
For any $z \in \mathbb{F}_2^m$, if $z \in (L^\perp)^\perp = L$ then $u \cdot z = 0$
for all $u \in L^\perp$ and the inner sum equals $|L^\perp|$. If $z \notin L$,
there exists $u_0 \in L^\perp$ with $u_0 \cdot z = 1$; the bijection
$u \mapsto u \oplus u_0$ on $L^\perp$ negates every summand $(-1)^{u \cdot z}$,
so the sum over $\mathbb{Z}$ equals its own negative and hence is $0$ (both over
$\mathbb{Z}$ and in $\mathbb{F}_3$). Setting $z = \iota \oplus x$ (so
$x = \iota \oplus z$) gives (6). $\square$

**Lemma 3 (Injectivity of $\varphi_y$).** Suppose $d \ge 1$ and
$y \notin \bigcup_{v \ne 0} B_v$. Then the $\mathbb{F}_2$-linear map
$\varphi_y : \mathbb{F}_2^d \to \mathbb{F}_2^m$ defined by
$\varphi_y(v) = y * c(v)$ is injective, so $L_y = \mathrm{Im}(\varphi_y)$ has
dimension $d$ and $|L_y^\perp| = 2^{m-d}$.

*Proof.* Because $v \mapsto c(v) = Gv$ is $\mathbb{F}_2$-linear and
coordinatewise multiplication by fixed $y$ is $\mathbb{F}_2$-linear,
$\varphi_y$ is $\mathbb{F}_2$-linear. For any $v \in \mathbb{F}_2^d \setminus \{0\}$,
$\varphi_y(v) = 0 \iff y * c(v) = 0 \iff y \in B_v$. Since
$y \notin \bigcup_{v \ne 0} B_v$, $\ker(\varphi_y) = \{0\}$, so
$\dim_{\mathbb{F}_2} L_y = d$ and $\dim_{\mathbb{F}_2} L_y^\perp = m - d$. $\square$

**Theorem 1 (Perfect correctness).** For every $n \ge 2$, every
$DB \in \{0,1\}^n$, every $i \in [n]$, and every random string
$r \in \mathbb{F}_2^m$, `Reconstruct` outputs $DB[i]$ with probability $1$.

*Proof.* Set $\iota = \mathrm{bin}_m(i-1)$ and $y = \iota \oplus r$.

- *Case 1: $d \ge 1$ and $y \in \bigcup_{v \ne 0} B_v$.* Let $v^*$ be the first
  $v \ge 1$ with $y * c(v) = 0$. Then $y \in B_{v^*}$, and by construction of
  `Answer_1`, the bit at index $\mathrm{off}(v^*) + \mathrm{rank}_{v^*}(y)$ of
  $a_1$ is $DB_{\mathrm{pad}}[r \oplus y] = DB_{\mathrm{pad}}[\iota] = DB[i]$.
  `Reconstruct` outputs this bit directly.

- *Case 2: $d = 0$, or $d \ge 1$ and $y \notin \bigcup_{v \ne 0} B_v$.*
  Let $L_y = \{0\}$ when $d = 0$ and $L_y = \mathrm{Im}(\varphi_y)$ when
  $d \ge 1$. In both cases $\dim L_y = d$, $|L_y^\perp| = 2^{m-d}$, and both
  Server 2 and the client compute the exact same canonical basis of $L_y^\perp$.
  Notice $2^{m-d} \equiv 1 \pmod 3$ if $m-d$ is even and $2^{m-d} \equiv 2 \pmod 3$
  if $m-d$ is odd; since $2 \cdot 2 \equiv 1 \pmod 3$, $\sigma \cdot 2^{m-d}
  \equiv 1 \pmod 3$ in both parities. By Lemma 2,
  $$\Sigma \equiv \sum_{z \in L_y} DB_{\mathrm{pad}}[\iota \oplus z] \pmod 3.$$
  When $d = 0$, $L_y = \{0\}$ and $P_{\mathrm{sum}} = 0$, so
  $\Sigma - P_{\mathrm{sum}} \equiv DB_{\mathrm{pad}}[\iota] = DB[i] \pmod 3$.
  When $d \ge 1$, Lemma 3 shows that the $2^d$ vectors $\varphi_y(v) = y * c(v)$
  ($v \in \mathbb{F}_2^d$) are pairwise distinct, with $\varphi_y(0) = 0$.
  For every $v \in \mathbb{F}_2^d \setminus \{0\}$,
  $$\iota \oplus (y * c(v)) = (r \oplus y) \oplus (y * c(v))
   = r \oplus \bigl(y * (\mathbf{1} \oplus c(v))\bigr) = r \oplus x_v.$$
  Because $x_v * c(v) = y * (\mathbf{1} \oplus c(v)) * c(v) = 0$, we have
  $x_v \in B_v$, so $a_1[\mathrm{off}(v) + \mathrm{rank}_v(x_v)] =
  DB_{\mathrm{pad}}[r \oplus x_v] = DB_{\mathrm{pad}}[\iota \oplus \varphi_y(v)]$.
  Therefore $P_{\mathrm{sum}} \equiv \sum_{z \in L_y \setminus \{0\}}
  DB_{\mathrm{pad}}[\iota \oplus z] \pmod 3$, and hence
  $$\Sigma - P_{\mathrm{sum}} \equiv DB_{\mathrm{pad}}[\iota] = DB[i] \pmod 3.$$
  Since $DB[i] \in \{0, 1\}$ and $0 \not\equiv 1 \pmod 3$, reducing modulo $3$
  into $\{0, 1, 2\}$ recovers $DB[i]$ uniquely and deterministically for every
  $r \in \mathbb{F}_2^m$. $\square$

---

## 5. Proof of Perfect One-Server View Privacy

**Theorem 2 (Perfect one-server view privacy).** Fix any $n \ge 2$, any
$DB \in \{0,1\}^n$, any $j \in \{1, 2\}$, and any two indices $i, i' \in [n]$.
Then $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$.

*Proof.* `Preprocess(n, DB)` is deterministic and takes no query index or query
randomness as input, so Server $j$'s persistent state $D'_j$ is identical under
$i$ and $i'$. During `Query(n, i)`, $r$ is uniform on $\mathbb{F}_2^m$:
- For Server 1, $q_1 = r$ is uniform on $\mathbb{F}_2^m$, independent of $i$.
- For Server 2, $q_2 = \mathrm{bin}_m(i-1) \oplus r$. Because translation
  $r \mapsto \iota \oplus r$ is a bijection on $\mathbb{F}_2^m$, $q_2$ is also
  uniform on $\mathbb{F}_2^m$, identically distributed for every $i \in [n]$.

Server $j$'s entire online execution (`Answer_j`) is a deterministic function
of $(n, D'_j, q_j)$ using no additional randomness: this includes all transient
computations (such as `BuildGenerator(m, d)` and RREF), the branch decision
(including whether $a_2$ is the 1-bit empty reply or the $(1 + 2^{m-d+1})$-bit
Walsh reply), the exact sequence of memory addresses probed, the values read,
and the outgoing reply $a_j$. Because $(n, D'_j, q_j)$ has the exact same joint
distribution for $i$ and $i'$, applying the deterministic execution map yields
identical full view distributions $\mathsf{View}_j(DB, i) \equiv
\mathsf{View}_j(DB, i')$. (Colluding servers could compute
$q_1 \oplus q_2 = \mathrm{bin}_m(i-1)$, so privacy relies strictly on
non-collusion.) $\square$

---

## 6. Elementary Asymptotic and Rational Certificate Bounds

**Lemma 4 (Elementary certificate $3^{41} < 2^{65}$).** The exact integers
satisfy $3^{41} < 2^{65}$, and consequently
$$3^{m/2} < 2^{(65/82) m} \qquad \text{for every integer } m \ge 1.\tag{7}$$

*Proof.* All arithmetic below is exact integer multiplication:
1. $3^{12} = 531{,}441$ and $2^{19} = 524{,}288$. Multiplying by $67$ and $68$:
   $$531{,}441 \times 67 = 35{,}606{,}547 < 35{,}651{,}584 = 524{,}288 \times 68,$$
   so $3^{12} / 2^{19} < 68 / 67$.
2. Moreover $3^5 = 243$ and $2^8 = 256$, while $68^3 = 314{,}432$ and
   $67^3 = 300{,}763$. Multiplying:
   $$68^3 \times 243 = 314{,}432 \times 243 = 76{,}406{,}976
     < 76{,}995{,}328 = 300{,}763 \times 256 = 67^3 \times 256.$$
3. Combining Steps 1 and 2,
   $$\frac{3^{41}}{2^{65}}
    = \left(\frac{3^{12}}{2^{19}}\right)^3 \cdot \frac{3^5}{2^8}
    < \left(\frac{68}{67}\right)^3 \cdot \frac{243}{256} < 1.$$
Thus $3^{41} < 2^{65}$. Raising to the positive power $m / 82$ gives
$3^{m/2} = (3^{41})^{m/82} < (2^{65})^{m/82} = 2^{(65/82)m}$. $\square$

**Lemma 5 (Unified bounds on $2^{m-d}$, $A$, and $2^{2d}$).** For every integer
$n \ge 2$ with $m = \lceil \log_2 n \rceil$, $N = 2^m < 2n$, and $d$ from (1):
1. $2^{m-d} < 2 \cdot 3^{m/2} < 2 \cdot (2n)^{65/82}$.
2. $A < 2^{m-d} < 2 \cdot (2n)^{65/82}$.
3. $2^{2d} < 2^{(2/3)m} < (2n)^{65/82}$.
4. $m \le 2 \cdot 3^{m/2} < 2 \cdot (2n)^{65/82}$.

*Proof.*
1. By maximality of $d$ in (1), $2^{2(d+1)} \cdot 3^m > 2^{2m}$, so
   $2^{2(m-d)} < 4 \cdot 3^m$. Taking square roots and applying (7) with
   $2^m = N < 2n$ yields $2^{m-d} < 2 \cdot 3^{m/2} < 2 \cdot 2^{(65/82)m}
   < 2 \cdot (2n)^{65/82}$.
2. For $d = 0$, $A = 0 < 2^m$. For $d \ge 1$, Lemma 1 and (5) give
   $A = 2^m \Phi(G) \le (2^d - 1)(3/2)^m < 2^d \cdot 3^m / 2^m$. From (1),
   $2^{2d} 3^m \le 2^{2m}$, so dividing by $2^{m+d}$ gives
   $2^d 3^m / 2^m \le 2^{m-d}$; thus $A < 2^{m-d}$.
3. From (1), $2^{2d} \le 2^{2m} / 3^m$. Since $3^3 = 27 > 16 = 2^4$, we have
   $3^m > 2^{(4/3)m}$ for all $m \ge 1$, so $2^{2d} < 2^{(2/3)m}$. Because
   $2/3 = 164/246 < 195/246 = 65/82$, $2^{(2/3)m} < 2^{(65/82)m} < (2n)^{65/82}$.
4. For $m = 1$, $1 < 2\sqrt{3}$; for $m \ge 1$, $m^2 \le 4 \cdot 3^m$ holds by
   induction since $(m+1)^2 \le 3 m^2$ for $m \ge 2$ and $4 \le 36$ for $m=2$.
   Taking square roots gives $m \le 2 \cdot 3^{m/2} < 2 \cdot (2n)^{65/82}$. $\square$

---

## 7. Uniform Bit-Operation Accounting (Bit-Addressed RAM Model)

We work in the uniform bit-addressed RAM model required by `rules.md`: Boolean
operations on single bits cost $1$; all memory addresses (both persistent and
transient) are explicit binary strings of length $O(m) = O(\log_2 n)$. We apply
one uniform conservative addressing rule throughout: every single-bit memory
read or write at an explicit $O(m)$-bit address (including address formation
and indexing) is charged $O(m)$ bit operations, so reading or writing a $w$-bit
value costs at most $O(w m)$ bit operations (and $w$ persistent bit probes in
$T$ when targeting persistent database-dependent memory). Arithmetic on $b$-bit
integers uses standard bit-level addition/shift/comparison in $O(b)$ Boolean
operations (hence $O(b m)$ bit operations including transient bit accesses).
All bounds below are worst-case over every $DB$, every $i \in [n]$, and every
random string $r \in \mathbb{F}_2^m$.

1. **Parameter computation ($m, d$).** Given $n$ in binary, $m = \lceil \log_2 n \rceil$
   is computed from the bit-length of $n - 1$ in $O(m^2)$ bit operations under
   the uniform addressing rule. Computing $3^m$ by $m$ multiplications by $3$
   (each a shift-and-add on $O(m)$-bit integers, $O(m^2)$ bit operations each)
   and finding the largest integer $t \in \{0, \dots, m\}$ with
   $2^{2t} 3^m \le 2^{2m}$ via at most $m+1$ shifts and $O(m)$-bit comparisons
   costs $O(m^3)$ bit operations in total.

2. **`BuildGenerator(m, d)` cost.** For $d = 0$, the cost is $O(1)$. For
   $d \ge 1$, $W_{\mathrm{pot}}$ stores $2^d - 1$ unsigned integers of width
   $m + 1$ bits (since $W_{\mathrm{pot}}[v] \le 2^m$), using $(2^d - 1)(m+1)$
   transient bits with explicit $O(m)$-bit addresses. There are $m$ stages; each
   stage iterates over $2^d$ candidate rows $g$ and $2^d - 1$ messages $v$. For
   each $(g, v)$ pair:
   - computing $g \cdot v \bmod 2$ takes $O(d m) = O(m^2)$ bit operations;
   - reading the $(m+1)$-bit integer $W_{\mathrm{pot}}[v]$ at its explicit
     $O(m)$-bit address takes $O(m^2)$ bit operations;
   - shifting by $0$ or $1$ bit and adding into the $(2m+2)$-bit accumulator
     $S_j(g)$ takes $O(m^2)$ bit operations.
   Comparing $S_j(g)$ against the running minimum ($O(m^2)$ per candidate $g$)
   and updating $W_{\mathrm{pot}}$ after each stage ($O(2^d m^2)$ per stage)
   are dominated by the inner loop. Total bit operations for
   `BuildGenerator(m, d)`:
   $$O(m \cdot 2^d \cdot 2^d \cdot m^2) = O(2^{2d} m^3).\tag{8}$$

3. **Preprocessing $P(n)$ and persistent storage $S(n)$.**
   - Copying and zero-padding $DB$ into $D'_1$ ($N$ bits) and initializing $W$
     ($2N$ bits) take $O(N m^2)$ bit operations (explicit $O(m)$-bit counter
     increments and bit accesses).
   - Each of the $m$ butterfly passes executes $N/2$ butterflies. For each
     butterfly $(x, x \oplus 2^s)$, computing addresses $2x, 2x+1, 2x', 2x'+1$
     of length $m + 1$, reading two 2-bit residues, performing fixed 2-bit mod-3
     addition and subtraction via constant-size Boolean logic, writing back
     two 2-bit residues, and updating the $m$-bit loop counter takes $O(m^2)$
     bit operations under the uniform $O(m)$-per-bit-access rule. Across $m$
     passes and $N/2$ butterflies, setup bit work is
     $$P(n) = O(N m^3) = O\bigl(n (\log_2 n)^3\bigr).$$
   - Persistent storage after discarding $DB$ and temporary setup arrays:
     $|D'_1| = N$ bits and $|D'_2| = 2N$ bits, so
     $$S(n) = \max(|D'_1|, |D'_2|) = 2N < 4n = O(n),
       \qquad |D'_1| + |D'_2| = 3N < 6n = O(n).$$

4. **Online probes $T(n)$ and communication $C(n)$.**
   - Server 1 probes exactly $A$ persistent bits ($1$ bit per raw-list entry).
   - Server 2 probes either $0$ bits (empty branch) or $2 \cdot 2^{m-d} =
     2^{m-d+1}$ persistent bits (Walsh branch, $2$ bits per residue).
   - Worst-case total bit probes across both servers (attained whenever
     $y \notin \bigcup_{v \ne 0} B_v$, which always exists because $A < 2^{m-d}
     \le N$, so $\bigcup_{v \ne 0} B_v \subsetneq \mathbb{F}_2^m$):
     $$T(n) = A + 2^{m-d+1} < 3 \cdot 2^{m-d} < 6 \cdot (2n)^{65/82} = O(n^{65/82}).$$
   - Worst-case total communication (two $m$-bit queries, $A$-bit reply $a_1$,
     and at most $(1 + 2^{m-d+1})$-bit reply $a_2$):
     $$C(n) = 2m + A + 2^{m-d+1} + 1 < 11 \cdot (2n)^{65/82} = O(n^{65/82})$$
     by Lemma 5 (parts 1, 2, and 4).

5. **Total online server work $U(n)$ (scored objective).**
   - *Server 1 (`Answer_1`):* Parameter computation $O(m^3)$ plus
     `BuildGenerator(m, d)` in $O(2^{2d} m^3)$. For each $v \in \{1, \dots, 2^d-1\}$,
     computing $c(v) = Gv$ and scanning $Z_v$ takes $O(m^3)$ bit operations
     under the uniform addressing rule ($O(2^d m^3)$ total). For each of the $A$
     raw-list entries, incrementing an $m$-bit loop counter $k < 2^{|Z_v|}$
     (valid for all $|Z_v| \in \{0, \dots, m-1\}$, including the single
     iteration $k = 0$ when $|Z_v| = 0$), expanding $x = \mathrm{expand}_v(k)$
     into $m$ bits, computing $r \oplus x$, probing $1$ bit of $D'_1$ at
     explicit $m$-bit address $r \oplus x$, and appending to $a_1$ at an
     explicit $O(m)$-bit output index takes $O(m^2)$ bit operations
     (conservatively $O(m^3)$). Thus Server 1 uses
     $O(2^{2d} m^3 + 2^d m^3 + A m^3)$ bit operations.
   - *Server 2 (`Answer_2`):* Parameter computation $O(m^3)$ plus
     `BuildGenerator(m, d)` in $O(2^{2d} m^3)$. Testing $y * c(v) = 0$ for all
     $v \in \{1, \dots, 2^d - 1\}$ takes $O(2^d m^3)$ bit operations. In the
     non-empty branch, forming the $d \times m$ matrix $B_y$ takes $O(d m^2)
     \le O(m^3)$ bit operations, and $\mathbb{F}_2$ RREF performs at most $d$
     pivot steps, each scanning at most $d$ rows of length $m$ at $O(m)$ bit
     operations per accessed bit, taking $O(d^2 m^2) \le O(m^4)$ bit
     operations. Extracting the $m - d$ basis vectors $h_0, \dots, h_{m-d-1}$
     takes $O(m^3)$ bit operations. For each of the $2^{m-d}$ counters $\beta$,
     computing $u(\beta) = \bigoplus_{t} \beta_t h_t$ takes $O(m^3)$ bit
     operations under the uniform addressing rule, probing the 2 bits of
     $D'_2[u(\beta)]$ at explicit addresses $2u(\beta)$ and $2u(\beta)+1$ and
     appending them to $a_2$ takes $O(m^2)$ bit operations. Thus Server 2 uses
     $O(2^{2d} m^3 + 2^d m^3 + m^4 + 2^{m-d} m^3)$ bit operations.
   - *Combined total online server work:* Since $A < 2^{m-d}$, $2^d \le 2^{2d}
     < (2n)^{65/82}$, and $m \le 2\log_2 n$,
     $$U(n) = O\bigl((2^{2d} + 2^{m-d} + A) m^3 + m^4\bigr)
            = O\bigl(n^{65/82} (\log_2 n)^4\bigr).$$
     (For every $n \ge 2$, $2^{m-d} \ge 2$ so $m^4 \le 2^{m-d} m^4$ and
     $O(n^{65/82} (\log_2 n)^4)$ uniformly dominates every term with an extra
     logarithmic factor of margin.)

6. **Client computation $L(n)$.**
   - `Query`: computing $m = \lceil \log_2 n \rceil$ and $\iota = \mathrm{bin}_m(i-1)$,
     sampling $m$ uniform coins $r$, and computing $y = \iota \oplus r$ takes
     $O(m^2)$ bit operations under the uniform addressing rule.
   - `Reconstruct`: Parameter computation $O(m^3)$ plus `BuildGenerator(m, d)`
     in $O(2^{2d} m^3)$. Scanning $v = 1, \dots, 2^d - 1$ to track cumulative
     offsets $\mathrm{off}(v)$ (each at most $A < N$, so $m$-bit additions) and
     test $y * c(v) = 0$ takes $O(2^d m^3)$ bit operations.
     - In the empty-reply branch, computing $\mathrm{rank}_{v^*}(y)$ and reading
       one bit of $a_1$ takes $O(m^2)$ bit operations.
     - In the Walsh branch, RREF for $h_0, \dots, h_{m-d-1}$ takes $O(m^4)$ bit
       operations; streaming through the $2^{m-d}$ vectors $u(\beta)$, computing
       $u(\beta) \cdot \iota \bmod 2$, reading 2 bits from $a_2$, and accumulating
       $\Sigma_{\mathrm{raw}} \bmod 3$ takes $O(2^{m-d} m^3)$ bit operations;
       finally scanning $v = 1, \dots, 2^d - 1$, computing $x_v$, ranking $x_v$
       in $B_v$, reading $a_1[\mathrm{off}(v) + \mathrm{rank}_v(x_v)]$, and
       accumulating $P_{\mathrm{sum}} \bmod 3$ takes $O(2^d m^3)$ bit operations.
   - Total client work:
     $$L(n) = O\bigl((2^{2d} + 2^{m-d}) m^3 + m^4\bigr)
            = O\bigl(n^{65/82} (\log_2 n)^4\bigr).$$

---

## 8. Joint Bounds Summary and Admission Check

For the single uniform scheme and parameter choice defined in Sections 1–3, all
six worst-case resource bounds hold simultaneously on every database, index, and
randomness branch:

| Claim | Resource | Full proved upper envelope | Exact growth index | Admission cap |
|---:|---|---|---:|---|
| 0 | $T(n)$, both servers' online bit probes | $n^{65/82}$ | $65/82$ | (unbounded) |
| 1 | $S(n)$, max persistent bits on one server | $n$ | $1$ | $n(\log_2 n)^2$ |
| 2 | $C(n)$, total communication bits | $n^{65/82}$ | $65/82$ | $n^{9/10}\mathrm{polylog}\,n$ |
| 3 | $P(n)$, both servers' preprocessing bit ops | $n(\log_2 n)^3$ | $1$ | $n^3\mathrm{polylog}\,n$ |
| 4 | $U(n)$, both servers' online bit ops (**scored**) | $n^{65/82}(\log_2 n)^4$ | $65/82$ | $n^{9/10}\mathrm{polylog}\,n$ |
| 5 | $L(n)$, client bit ops per query | $n^{65/82}(\log_2 n)^4$ | $65/82$ | $n^{9/10}\mathrm{polylog}\,n$ |

All admission caps are satisfied strictly:
- Storage: $(1, 0) \le (1, 2)$.
- Communication, online server work, and client work: $65/82 = 650/820 < 738/820 = 9/10$.
- Preprocessing: $1 \le 3$.
- For any envelope $n^a (\log_2 n)^b$ with $a > 0$, $\limsup_{n\to\infty} \frac{\log_2(n^a (\log_2 n)^b)}{\log_2 n} = a$, so claim 4 ($U$) yields exact growth index $65/82 \approx 0.7926829268$. No constant-probe milestone is claimed (`constant_probe_bound` is `null`).
