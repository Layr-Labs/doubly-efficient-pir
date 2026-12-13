# Gray-order punctured-affine-flats two-server PIR

We give one uniform, static, single-round, stateless-client, two-server protocol
with perfect correctness and perfect one-server view privacy for every $n\ge2$.
Put

$$\theta=\tfrac12\log_2 3,\qquad
\alpha=\frac{792481250360579}{1000000000000000}.$$

The six joint resource envelopes are
$T,C,U,L=O(n^\alpha)$, $S=O(n)$ per server, and
$P=O(n(\log_2 n)^2)$. More precisely, the proof establishes the intermediate
bounds $T,C=O(n^\theta)$ and $U,L=O(n^\theta(\log_2 n)^2)$, and gives
a self-contained exact rational certificate that $\theta<\alpha$.
The direct logarithmic work bound is retained even though the supported scored
envelope is the pure rational power. No constant-probe claim is made.

**Attribution and scope of the change.** The raw/F_3-Walsh architecture,
punctured-flat reconstruction, deterministic integer-FWHT code builder,
representations, and much of the proof and bit accounting below are adapted
from grittygrease's public submission
`78111da2-d18e-4122-9dd0-ce979c28453a`,
[*FWHT-Derandomized Punctured-Affine-Flats Two-Server PIR*](https://github.com/Layr-Labs/doubly-efficient-pir/blob/6370fa898a6d660cab970905f3545163a5d81ae1/submission/proof.md).
Its exact proof-file SHA-256 is
`ecd36bdec111849e2187d705c03cf86bd4ff8d295a63c7b1b5200391e99fdb22`.
Sections 1--6 preserve that source's algorithms and proofs except for the
explicitly specified Gray ordering of the Fourier reply and its matching
reconstruction, and the resulting accounting. All premises used here are proved
in this file; the source's platform status is not a mathematical premise.

The change replaces recomputing a sum of up to $m$ nullspace basis vectors for
each reply entry by one basis-vector update between successive entries. The
client follows the same order. This lowers the source's direct $U,L$ envelope
from $O(n^\theta(\log n)^3)$ to $O(n^\theta(\log n)^2)$ under the same
conservative bit-addressing convention. Gray enumeration is standard; no new
PIR architecture, code family, or exponent below $\theta$ is claimed. Section 7
also supplies a shorter series certificate for the stated rational envelope.
We do not inherit the source's historical-priority or literature-comparison
assertions. Henzinger--Ragavan's [finite-difference PIR](https://eprint.iacr.org/2025/2008)
and the challenge reference supply background, not an unproved ingredient of
this construction.

## 1. Notation, Public Parameters, and Representations

Throughout, all logarithms are base $2$ unless written $\ln$ (natural logarithm). Let $[n] = \{1, \dots, n\}$.

For any integer $n \ge 2$:
1. Define
   $$m := \lceil \log_2 n \rceil \ge 1, \qquad N := 2^m.$$
   Since $2^{m-1} < n \le 2^m$, we have $n \le N < 2n$ and $1 \le m < \log_2 n + 1 \le 2 \log_2 n$.
2. Identify $\{0, 1, \dots, N - 1\}$ with $\mathbb{F}_2^m$ via standard little-endian binary representation: an integer $x \in \{0, \dots, N-1\}$ corresponds to the bit vector $(x_0, x_1, \dots, x_{m-1}) \in \mathbb{F}_2^m$ with $x = \sum_{j=0}^{m-1} x_j 2^j$. For vectors $x, y \in \mathbb{F}_2^m$:
   - $x \oplus y$ denotes coordinatewise XOR (addition in $\mathbb{F}_2^m$),
   - $x \cdot y := \sum_{j=0}^{m-1} x_j y_j \bmod 2 \in \mathbb{F}_2$ denotes the standard inner product,
   - $x * y := (x_0 y_0, \dots, x_{m-1} y_{m-1}) \in \mathbb{F}_2^m$ denotes coordinatewise AND,
   - $\mathbf{1} := (1, \dots, 1) \in \mathbb{F}_2^m$, $\mathrm{supp}(x) := \{j \in \{0, \dots, m-1\} : x_j = 1\}$, and $\mathrm{wt}(x) := |\mathrm{supp}(x)|$.
3. Pad $DB \in \{0, 1\}^n$ with $N - n$ trailing zeros to $\widetilde{DB} \in \{0, 1\}^N$:
   $$\widetilde{DB}[x] := \begin{cases} DB[x + 1], & 0 \le x \le n - 1, \\ 0, & n \le x \le N - 1. \end{cases}$$
   For a client target $i \in [n]$, set $\iota := \mathrm{bin}_m(i - 1) \in \mathbb{F}_2^m$, so $\widetilde{DB}[\iota] = DB[i]$.
4. Define the public code-dimension parameter $d \in \mathbb{Z}_{\ge 0}$ as the largest non-negative integer satisfying the exact integer inequality
   $$2^{2d} \cdot 3^m \;\le\; 2^{2m}. \tag{1}$$

**Lemma 1 (Parameter range and bounds).** *Let $\theta := \frac{1}{2}\log_2 3$ and $\xi := 1 - \theta = 1 - \frac{1}{2}\log_2 3$. For every integer $n \ge 2$ ($m = \lceil \log_2 n \rceil \ge 1$):*
1. $0 \le d \le m - 1$, *with $d = 0$ if and only if $m \in \{1, 2, 3, 4\}$.*
2. $\xi m - 1 < d \le \xi m$ *and* $\theta m \le m - d < \theta m + 1$.
3. $2^d \le N^\xi < 2 n^\xi$, *$2^{m-d} < 2 N^\theta < 4 n^\theta$, and $2^d (3/2)^m \le 2^{m-d}$.*
4. $\theta - \xi = 2\theta - 1 = \log_2(3/2) > 1/2$.

*Proof.*
(1) For $m \ge 1$, $3^m < 4^m = 2^{2m}$, so $k = 0$ satisfies (1) and hence $d \ge 0$. For $k \ge m$, $2^{2k} \cdot 3^m \ge 2^{2m} \cdot 3^m > 2^{2m}$, so $d \le m - 1$. Direct check: $3^1 = 3 > 1 = 2^0$, $3^2 = 9 > 4 = 2^2$, $3^3 = 27 > 16 = 2^4$, $3^4 = 81 > 64 = 2^6$ (so $d = 0$ for $m \le 4$), whereas $2^2 \cdot 3^5 = 972 \le 1024 = 2^{10}$ and for $m \ge 5$, $(3/4)^m \le (3/4)^5 = 243/1024 < 1/4 = 2^{-2}$ (so $d \ge 1$ for all $m \ge 5$).
(2) Taking $\log_2$ of $2^{2d} 3^m \le 2^{2m} < 2^{2(d+1)} 3^m$ gives $2d + m\log_2 3 \le 2m < 2d + 2 + m\log_2 3$; dividing by $2$ yields $d \le (1 - \theta)m = \xi m < d + 1$, whence $\xi m - 1 < d \le \xi m$ and $\theta m \le m - d < \theta m + 1$.
(3) Since $N = 2^m < 2n$ and $0 < \xi, \theta < 1$, we have $2^d \le 2^{\xi m} = N^\xi < 2^\xi n^\xi < 2 n^\xi$ and $2^{m-d} < 2 \cdot 2^{\theta m} = 2 N^\theta < 2 \cdot 2^\theta n^\theta < 4 n^\theta$. Dividing (1) by $2^{m + d}$ gives $2^d (3/2)^m \le 2^{m - d}$.
(4) Since $(3/2)^2 = 9/4 > 2$, $\log_2(3/2) > 1/2$, so $\theta - \xi = 2\theta - 1 = \log_2 3 - 1 = \log_2(3/2) > 1/2$. $\square$

---

## 2. Deterministic Code Construction (`BuildCode`) via Exact Integer FWHT

When $d = 0$, the code is empty and `BuildCode(m, 0)` returns immediately. For $d \ge 1$, `BuildCode(m, d)` deterministically produces an $m \times d$ binary matrix $G$ with rows $g_0, g_1, \dots, g_{m-1} \in \mathbb{F}_2^d$. Each message $v \in \mathbb{F}_2^d$ defines a codeword $c(v) \in \mathbb{F}_2^m$ with coordinates $c(v)_j := g_j \cdot v \bmod 2$ for $j \in \{0, \dots, m-1\}$.

For each nonzero $v \in \mathbb{F}_2^d \setminus \{0\}$, define the *zero-complement block*
$$B_v := \{x \in \mathbb{F}_2^m : x * c(v) = 0\} = \{x \in \mathbb{F}_2^m : \mathrm{supp}(x) \cap \mathrm{supp}(c(v)) = \emptyset\},$$
which has cardinality $|B_v| = 2^{m - \mathrm{wt}(c(v))}$, and define the raw-list length
$$A(G) := \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} |B_v| = \sum_{v \in \mathbb{F}_2^d \setminus \{0\}} 2^{m - \mathrm{wt}(c(v))}.$$

### Algorithm `BuildCode(m, d)` ($d \ge 1$)
Set register width $B := 2m + 2$ bits (signed two's-complement integers, representing $[-2^{2m+1}, 2^{2m+1} - 1]$). Allocate transient arrays $T[0 \dots 2^d - 1]$ and $W[0 \dots 2^d - 1]$ of $B$-bit signed integers (each entry padded to the next power-of-two width $B' := 2^{\lceil \log_2 B \rceil} \in [2m+2, 4m+4)$ for explicit bit-concatenation addressing).
1. Initialize $T[0] \leftarrow 0$ and $T[v] \leftarrow 1$ for all $v \in \{1, \dots, 2^d - 1\}$.
2. For stage $j = 0, 1, \dots, m - 1$:
   - Copy $W[v] \leftarrow T[v]$ for all $v \in \{0, \dots, 2^d - 1\}$.
   - Compute the in-place exact integer Walsh–Hadamard transform of $W$: for $s = 0, 1, \dots, d - 1$, iterate over all $u \in \{0, \dots, 2^d - 1\}$ with bit $s$ equal to $0$, and set
     $$(W[u],\; W[u \oplus 2^s]) \;\leftarrow\; \bigl(W[u] + W[u \oplus 2^s],\; W[u] - W[u \oplus 2^s]\bigr).$$
   - Scan $g = 0, 1, \dots, 2^d - 1$ to choose $g_j \in \mathbb{F}_2^d$ minimizing $W[g]$, breaking ties by smallest unsigned integer value of $g$.
   - Update $T$ for stage $j + 1$: for each $v = 1, \dots, 2^d - 1$, compute $b = g_j \cdot v \bmod 2$; if $b = 0$, replace $T[v] \leftarrow 2 \cdot T[v]$ (1-bit left shift); if $b = 1$, leave $T[v]$ unchanged.
3. Return the $m$ rows $(g_0, \dots, g_{m-1}) \in (\mathbb{F}_2^d)^m$ and discard $T, W$.

**Lemma 2 (Potential invariant, overflow freedom, and injectivity of `BuildCode`).** *For every $m \ge 5$ ($d \ge 1$), `BuildCode(m, d)` executes without integer overflow in width $B = 2m + 2$ bits, and its output $G = (g_0, \dots, g_{m-1})$ satisfies:*
1. *At every stage $j \in \{0, \dots, m\}$, $T_j[0] = 0$ and $T_j[v] = 2^{j - \mathrm{wt}_j(c(v))}$ for all $v \neq 0$, where $\mathrm{wt}_j(c(v)) := |\{t < j : g_t \cdot v \equiv 1 \pmod 2\}|$.*
2. *Setting $S_j := \sum_{v \in \mathbb{F}_2^d} T_j[v]$, we have $S_j \le (2^d - 1)(3/2)^j$ for every $j \in \{0, \dots, m\}$.*
3. *In particular, the final raw-list length satisfies*
   $$A(G) = S_m \le (2^d - 1)\left(\frac{3}{2}\right)^m < 2^d\left(\frac{3}{2}\right)^m \le 2^{m - d} < 4 n^\theta. \tag{2}$$
4. *Every nonzero codeword has weight $\mathrm{wt}(c(v)) \ge d + 1 \ge 2$ (hence $G$ has full column rank $d$).*

*Proof.*
(1) Immediate by induction on $j$: at $j = 0$, $\mathrm{wt}_0(c(v)) = 0$ and $T_0[v] = 1 = 2^0$; at step $j \to j + 1$, if $g_j \cdot v = 0$ then $\mathrm{wt}_{j+1} = \mathrm{wt}_j$ and $T_{j+1}[v] = 2 T_j[v] = 2^{(j+1)-\mathrm{wt}_{j+1}}$, while if $g_j \cdot v = 1$ then $\mathrm{wt}_{j+1} = \mathrm{wt}_j + 1$ and $T_{j+1}[v] = T_j[v] = 2^{(j+1)-\mathrm{wt}_{j+1}}$.

(2) Base $j = 0$: $S_0 = 2^d - 1 = (2^d - 1)(3/2)^0$. For the inductive step $j \to j + 1$ ($0 \le j \le m - 1$), assume $S_j \le (2^d - 1)(3/2)^j$. Since $d \le m - 1$ and $j \le m - 1$,
$$S_j < 2^d \cdot 2^j \le 2^{2m - 2} < 2^{2m+1}.$$
During the $d$ butterfly passes on $W$, every entry after $t$ passes ($0 \le t \le d$) is a signed sum $\sum_{v \in C} (\pm 1) T_j[v]$ over a $2^t$-element subset $C \subseteq \mathbb{F}_2^d$. Since $T_j[v] \ge 0$, every intermediate value obeys $|W^{(t)}[u]| \le \sum_{v \in \mathbb{F}_2^d} T_j[v] = S_j < 2^{2m+1}$, so two's-complement arithmetic in width $B = 2m + 2$ bits never overflows. By standard induction on $t = 0, \dots, d$, after $d$ passes $W[g] = \widehat{T}_j(g) := \sum_{v \in \mathbb{F}_2^d} (-1)^{g \cdot v} T_j[v]$ for every $g \in \mathbb{F}_2^d$.

Now, for any candidate $g \in \mathbb{F}_2^d$, the resulting next-stage sum $S_{j+1}(g) = \sum_{v : g \cdot v = 0} 2 T_j[v] + \sum_{v : g \cdot v = 1} T_j[v]$ obeys the exact integer identity
$$2 S_{j+1}(g) = \sum_{v \in \mathbb{F}_2^d} \bigl(3 + (-1)^{g \cdot v}\bigr) T_j[v] = 3 S_j + \widehat{T}_j(g),$$
because $3 + (-1)^0 = 4 = 2 \cdot 2$ and $3 + (-1)^1 = 2 = 2 \cdot 1$, while $T_j[0] = 0$. Summing $\widehat{T}_j(g)$ over all $g \in \mathbb{F}_2^d$ gives
$$\sum_{g \in \mathbb{F}_2^d} \widehat{T}_j(g) = \sum_{v \in \mathbb{F}_2^d} T_j[v] \sum_{g \in \mathbb{F}_2^d} (-1)^{g \cdot v} = 2^d T_j[0] = 0,$$
because for every $v \neq 0$, choosing a coordinate $r$ with $v_r = 1$ pairs $g \leftrightarrow g \oplus e_r$ with opposite signs $(-1)^{g \cdot v} + (-1)^{(g \oplus e_r) \cdot v} = 0$. Since the sum of $2^d$ integers is $0$, their minimum is at most $0$: $\widehat{T}_j(g_j) = \min_g \widehat{T}_j(g) \le 0$. Hence
$$S_{j+1} = S_{j+1}(g_j) = \frac{3 S_j + \widehat{T}_j(g_j)}{2} \le \frac{3}{2} S_j \le (2^d - 1)\left(\frac{3}{2}\right)^{j+1}.$$

(3) Evaluating (2) at $j = m$ and applying Lemma 1(3) yields $A(G) = S_m \le (2^d - 1)(3/2)^m < 2^d (3/2)^m \le 2^{m - d} < 4 n^\theta$.

(4) For every $v \neq 0$, $2^{m - \mathrm{wt}(c(v))} = T_m[v] \le S_m < 2^{m - d}$, so $m - \mathrm{wt}(c(v)) \le m - d - 1$, i.e., $\mathrm{wt}(c(v)) \ge d + 1 \ge 2$. $\square$

---

## 3. Protocol Definition

There are no secret keys, no setup randomness, no private client hints, no server-to-server communication, and no inter-request client state. All parties compute $(m, d)$ uniformly from public $n$ (Section 6).

### 3.1 `Preprocess(n, DB)`
1. Compute $m = \lceil \log_2 n \rceil$ and $N = 2^m$.
2. **Server 0 state $D'_0$ ($N$ bits):** Copy $DB[1 \dots n]$ into $D'_0[0 \dots n-1]$ and set $D'_0[x] \leftarrow 0$ for $n \le x < N$, so $D'_0[x] = \widetilde{DB}[x]$.
3. **Server 1 state $D'_1$ ($2N$ bits):** Allocate an array of $N$ two-bit $\mathbb{F}_3$ residues (canonical binary encoding `00` $= 0$, `01` $= 1$, `10` $= 2$). Initialize $W[x] \leftarrow \widetilde{DB}[x] \in \{0, 1\} \subset \mathbb{F}_3$ for $0 \le x < N$. Execute $m$ in-place butterfly passes: for $s = 0, 1, \dots, m - 1$ and every $u \in \mathbb{F}_2^m$ with $u_s = 0$, update
   $$\bigl(W[u],\; W[u \oplus 2^s]\bigr) \;\leftarrow\; \bigl((W[u] + W[u \oplus 2^s]) \bmod 3,\;\; (W[u] - W[u \oplus 2^s]) \bmod 3\bigr).$$
   Store the resulting $2N$-bit array as $D'_1$.
4. Discard the input $DB$ and all transient workspace. Both servers retain no other database-dependent state or persistent metadata.

By induction on $s = 0, \dots, m$, after pass $s$, $W^{(s)}[u]$ equals $\sum_{x_0, \dots, x_{s-1}} (-1)^{\sum_{t < s} u_t x_t} \widetilde{DB}[x_0, \dots, x_{s-1}, u_s, \dots, u_{m-1}] \bmod 3$, so the final table stores the exact unsigned $\mathbb{F}_3$ Walsh–Hadamard transform:
$$W(u) \;\equiv\; \sum_{x \in \mathbb{F}_2^m} (-1)^{u \cdot x} \widetilde{DB}[x] \pmod 3, \qquad \forall u \in \mathbb{F}_2^m. \tag{3}$$

### 3.2 `Query(n, i)`
1. Compute $m = \lceil \log_2 n \rceil$ and $\iota = \mathrm{bin}_m(i - 1) \in \mathbb{F}_2^m$.
2. Sample $r \leftarrow \mathrm{Unif}(\mathbb{F}_2^m)$ ($m$ independent uniform bits) and set $y := \iota \oplus r \in \mathbb{F}_2^m$.
3. Output $q_0 := r$ ($m$ bits) to Server 0, $q_1 := y$ ($m$ bits) to Server 1, and transient state $st := (\iota, r, y)$ (discarded after `Reconstruct`).

### 3.3 `Answer_0(n, D'_0, q_0 = r)`
1. Compute $(m, d)$ from $n$. If $d = 0$, output the empty bit string $a_0 = \varepsilon$ ($0$ bits, $0$ probes) and halt.
2. Run $G \leftarrow \mathsf{BuildCode}(m, d)$.
3. Initialize empty reply bit buffer $a_0$ (final length $A(G)$ bits).
4. For $v = 1, 2, \dots, 2^d - 1$ in increasing unsigned binary order:
   - Compute $c(v) \in \mathbb{F}_2^m$ via $c(v)_j = g_j \cdot v \bmod 2$.
   - Record the sorted zero-coordinate list $Z_v = (j_0 < j_1 < \dots < j_{k_v - 1})$ where $c(v)_j = 0$, with $k_v = m - \mathrm{wt}(c(v))$.
   - For $t = 0, 1, \dots, 2^{k_v} - 1$ in increasing unsigned binary order:
     - Form $x(t) \in B_v$ by setting bit $j_s$ of $x(t)$ to bit $s$ of $t$ for each $0 \le s < k_v$, and $0$ at all coordinates where $c(v)_j = 1$.
     - Probe the single bit $D'_0[r \oplus x(t)]$ and append it to $a_0$.
5. Output $a_0$ (no randomness used; repetitions across distinct blocks $B_v$ are kept and charged).

### 3.4 `Answer_1(n, D'_1, q_1 = y)`
1. Compute $(m, d)$ from $n$.
2. If $d = 0$: use the standard basis $u^{(s)}=e_s$ for $0\le s<m$ and run the same Gray-order enumeration as Step 7 over all $2^m$ addresses, emitting flag `1` and two bits per residue. Output $a_1$ ($1+2^{m+1}$ bits) and halt.
3. If $d \ge 1$: run $G \leftarrow \mathsf{BuildCode}(m, d)$.
4. Form the $d \times m$ binary matrix $M_y$ with entries $(M_y)_{k, j} := y_j \cdot (g_j)_k$ for $k \in \{0, \dots, d-1\}$ and $j \in \{0, \dots, m-1\}$. Thus row $k$ of $M_y$ is $y * c(e_k)$, and the row space of $M_y$ is $L_y := \{y * c(v) : v \in \mathbb{F}_2^d\}$.
5. Run deterministic Gauss–Jordan elimination over $\mathbb{F}_2$ on $M_y$ to obtain its reduced row echelon form $R_y$ and rank $r_y := \mathrm{rank}_{\mathbb{F}_2}(M_y)$.
6. **Case 1 ($r_y < d$):** Output the 1-bit reply $a_1 := \texttt{0}$ ($0$ data-memory probes) and halt.
7. **Case 2 ($r_y = d$):** Let $p_0 < \dots < p_{d-1}$ be the $d$ pivot columns of $R_y$ and $f_0 < \dots < f_{m-d-1}$ be the $m - d$ free columns. Construct the canonical basis $u^{(0)}, \dots, u^{(m-d-1)} \in \mathbb{F}_2^m$ of $\ker(M_y) = L_y^\perp$: for each $s \in \{0, \dots, m-d-1\}$, define
   $$(u^{(s)})_{f_s} = 1, \qquad (u^{(s)})_{f_{s'}} = 0 \;\;(s' \neq s), \qquad (u^{(s)})_{p_k} = (R_y)_{k, f_s} \;\;(0 \le k < d).$$
   Emit 1-bit flag `1`. For $t = 0, 1, \dots, 2^{m-d} - 1$ in increasing unsigned binary order:
   - Set $u(0)=0$. For $t>0$, let $b(t)$ be the index of the least significant set bit of $t$ (counting from 0), and update $u(t)=u(t-1)\oplus u^{(b(t))}$. Thus $u(t)=\bigoplus_s \gamma(t)_s u^{(s)}$, where $\gamma(t)=t\mathbin{\mathrm{XOR}}\lfloor t/2\rfloor$ is the reflected binary Gray code.
   - Probe the 2 bits of $W(u(t))$ at bit addresses $2 u(t), 2 u(t) + 1$ in $D'_1$ and append them to $a_1$.
   Output $a_1$ ($1 + 2^{m-d+1}$ bits, $2^{m-d+1}$ probes).

### 3.5 `Reconstruct(n, i, st = (\iota, r, y), a_0, a_1)`
1. Compute $(m, d)$ from $n$. If $d \ge 1$, run $G \leftarrow \mathsf{BuildCode}(m, d)$. Read the leading flag bit $b_1 := a_1[0]$.
2. **Case 1 ($b_1 = 0$, hence $d \ge 1$ and $\mathrm{rank}(M_y) < d$):**
   Initialize block offset $\mathrm{off} \leftarrow 0$. For $v = 1, 2, \dots, 2^d - 1$:
   - Compute $c(v)$ and its zero-position list $Z_v = (j_0 < \dots < j_{k_v - 1})$.
   - If $y * c(v) = 0$: form the $k_v$-bit integer $t^* := \sum_{s=0}^{k_v - 1} y_{j_s} 2^s$, read the single bit $a_0[\mathrm{off} + t^*]$, output it, and halt.
   - Otherwise update $\mathrm{off} \leftarrow \mathrm{off} + 2^{k_v}$.
3. **Case 2 ($b_1 = 1$, hence $d = 0$ or $\mathrm{rank}(M_y) = d$):**
   - If $d = 0$, set $u^{(s)} := e_s$ ($0 \le s < m$). If $d \ge 1$, run the identical Gauss–Jordan RREF on $M_y$ to obtain the exact same basis $u^{(0)}, \dots, u^{(m-d-1)}$ of $L_y^\perp$.
   - Initialize $\Sigma \leftarrow 0 \in \mathbb{F}_3$. For $t = 0, 1, \dots, 2^{m-d} - 1$:
     - Enumerate the identical Gray-order addresses: $u(0)=0$ and $u(t)=u(t-1)\oplus u^{(b(t))}$ for $t>0$. Read the 2-bit residue $w_t\in\{0,1,2\}$ from $a_1[1+2t\dots 2+2t]$.
     - Compute $\sigma_t := 1$ if $u(t) \cdot \iota \equiv 0 \pmod 2$, else $\sigma_t := 2$ (representing $-1 \in \mathbb{F}_3$), and set $\Sigma \leftarrow (\Sigma + \sigma_t w_t) \bmod 3$.
   - Multiply $\Sigma \leftarrow (\kappa \cdot \Sigma) \bmod 3$, where $\kappa := 1$ if $m - d$ is even and $\kappa := 2$ if $m - d$ is odd (so $\kappa \equiv 2^{-(m-d)} \pmod 3$).
   - Initialize $P_{\mathrm{punc}} \leftarrow 0 \in \mathbb{F}_3$ and $\mathrm{off} \leftarrow 0$. For $v = 1, 2, \dots, 2^d - 1$ (empty loop when $d = 0$):
     - Compute $c(v)$ and its zero-position list $Z_v = (j_0 < \dots < j_{k_v - 1})$.
     - Form $t_v := \sum_{s=0}^{k_v - 1} y_{j_s} 2^s$, read $b_v := a_0[\mathrm{off} + t_v] \in \{0, 1\}$, set $P_{\mathrm{punc}} \leftarrow (P_{\mathrm{punc}} + b_v) \bmod 3$, and set $\mathrm{off} \leftarrow \mathrm{off} + 2^{k_v}$.
   - Output $(\Sigma - P_{\mathrm{punc}}) \bmod 3 \in \{0, 1\}$.

---

## 4. Perfect Correctness Proof

**Lemma 3 (Flat identity over $\mathbb{F}_3$).** *For every linear subspace $L \subseteq \mathbb{F}_2^m$ and every $\iota \in \mathbb{F}_2^m$, letting $L^\perp := \{u \in \mathbb{F}_2^m : u \cdot z = 0 \;\forall z \in L\}$,*
$$\sum_{u \in L^\perp} (-1)^{u \cdot \iota} W(u) \;\equiv\; |L^\perp| \cdot \sum_{x \in \iota \oplus L} \widetilde{DB}[x] \pmod 3. \tag{4}$$

*Proof.* Substituting (3) and interchanging the finite sums (valid in $\mathbb{Z}$, hence modulo $3$):
$$\sum_{u \in L^\perp} (-1)^{u \cdot \iota} W(u) \equiv \sum_{x \in \mathbb{F}_2^m} \widetilde{DB}[x] \sum_{u \in L^\perp} (-1)^{u \cdot (\iota \oplus x)} \pmod 3.$$
Let $z := \iota \oplus x$. If $z \in L = (L^\perp)^\perp$, then $u \cdot z = 0$ for every $u \in L^\perp$, so the inner sum equals $|L^\perp|$. If $z \notin L$, there exists $u_0 \in L^\perp$ with $u_0 \cdot z = 1$; the involution $u \mapsto u \oplus u_0$ on $L^\perp$ flips the sign of every term $(-1)^{u \cdot z}$, so the inner sum equals its own negative over $\mathbb{Z}$ and hence equals $0$ in $\mathbb{Z}$ and $\mathbb{F}_3$. Since $z \in L \iff x \in \iota \oplus L$, (4) follows. $\square$

**Lemma 4 (Rank characterization and nullspace basis).** *For $d \ge 1$ and $y \in \mathbb{F}_2^m$, consider the $\mathbb{F}_2$-linear map $\varphi_y : \mathbb{F}_2^d \to \mathbb{F}_2^m$, $\varphi_y(v) := y * c(v)$, with image $L_y = \mathrm{rowspace}(M_y)$.*
1. *$\mathrm{rank}_{\mathbb{F}_2}(M_y) < d$ if and only if there exists $v \in \mathbb{F}_2^d \setminus \{0\}$ such that $y * c(v) = 0$ (equivalently, $y \in \bigcup_{v \neq 0} B_v$).*
2. *When $\mathrm{rank}_{\mathbb{F}_2}(M_y) = d$, $\varphi_y$ is injective, $|L_y| = 2^d$, $|L_y^\perp| = 2^{m-d}$, and the vectors $u^{(0)}, \dots, u^{(m-d-1)}$ produced from the RREF $R_y$ form an $\mathbb{F}_2$-basis of $L_y^\perp = \ker(M_y)$.*

*Proof.*
(1) Since $c(v) = \bigoplus_{k=0}^{d-1} v_k c(e_k)$ and coordinatewise AND distributes over XOR, $\varphi_y(v) = \bigoplus_{k=0}^{d-1} v_k (y * c(e_k)) = v^T M_y$. Thus $\mathrm{rank}(M_y) < d \iff \ker(\varphi_y) \neq \{0\} \iff \exists v \neq 0$ with $y * c(v) = 0$.
(2) When $\mathrm{rank}(M_y) = d$, $\ker(\varphi_y) = \{0\}$, so $\varphi_y$ is injective, $\dim L_y = d$, $|L_y| = 2^d$, and $\dim L_y^\perp = m - d$. A vector $u \in \mathbb{F}_2^m$ lies in $L_y^\perp$ iff $u \cdot (y * c(e_k)) = 0$ for all $k$, i.e. $M_y u = 0$. Elementary row operations preserve $\ker(M_y) = \ker(R_y)$. For each free column $f_s$ and every row $k \in \{0, \dots, d-1\}$ of $R_y$, pivot $p_k$ has $(R_y)_{k, p_k} = 1$ and $(R_y)_{k, p_{k'}} = 0$ for $k' \neq k$, so $(R_y u^{(s)})_k = 1 \cdot (R_y)_{k, f_s} \oplus (R_y)_{k, f_s} \cdot 1 = 0$ in $\mathbb{F}_2$; hence $u^{(s)} \in \ker(R_y) = L_y^\perp$. Because $(u^{(s)})_{f_{s'}} = \delta_{s, s'}$, the $m - d$ vectors $u^{(0)}, \dots, u^{(m-d-1)}$ are linearly independent and therefore span $L_y^\perp$. $\square$

**Lemma 5 (Puncture coverage and exact reconstruction).** *For every integer $n \ge 2$, every $DB \in \{0,1\}^n$, every $i \in [n]$, and every $r \in \mathbb{F}_2^m$, $\mathsf{Reconstruct}(n, i, st, a_0, a_1) = DB[i]$.*

*Proof.* Set $\iota = \mathrm{bin}_m(i - 1)$ and $y = \iota \oplus r$.
- **Case 1 ($b_1 = 0$):** This occurs only when $d \ge 1$ and $\mathrm{rank}(M_y) < d$. By Lemma 4(1), the set $\{v \in \mathbb{F}_2^d \setminus \{0\} : y * c(v) = 0\}$ is nonempty, so the client's scan finds a first $v^*$ with $y * c(v^*) = 0$. Since $y_j = 0$ for every $j \notin Z_{v^*}$, the vector $x(t^*) \in B_{v^*}$ built from $t^* = \sum_{s=0}^{k_{v^*}-1} y_{j_s} 2^s$ satisfies $x(t^*) = y$. In `Answer_0`, block $B_{v^*}$ begins at bit offset $\mathrm{off} = \sum_{v=1}^{v^*-1} 2^{k_v}$ and places $D'_0[r \oplus x(t^*)]$ at bit $\mathrm{off} + t^*$. Hence the client outputs $a_0[\mathrm{off} + t^*] = D'_0[r \oplus y] = \widetilde{DB}[\iota] = DB[i]$.
- **Case 2 ($b_1 = 1$):** Here either $d = 0$ (so $L_y = \{0\}$, $L_y^\perp = \mathbb{F}_2^m$, $|L_y^\perp| = 2^m$, and $P_{\mathrm{punc}} = 0$) or $d \ge 1$ and $\mathrm{rank}(M_y) = d$ (so by Lemma 4(2), $t \mapsto u(t)$ bijects $\{0, \dots, 2^{m-d}-1\}$ onto $L_y^\perp$ and $|L_y^\perp| = 2^{m-d}$). In both subcases, the client computes the same basis as Server 1 and sums $\sum_{u \in L_y^\perp} (-1)^{u \cdot \iota} W(u) \bmod 3$. Since $2 \equiv -1 \pmod 3$, we have $2^2 \equiv 1 \pmod 3$, so $\kappa \equiv 2^{-(m-d)} \pmod 3$ satisfies $\kappa \cdot |L_y^\perp| = \kappa \cdot 2^{m-d} \equiv 1 \pmod 3$. By Lemma 3, after scaling by $\kappa$,
  $$\Sigma \;\equiv\; \sum_{x \in \iota \oplus L_y} \widetilde{DB}[x] \pmod 3.$$
  For $d = 0$, $\iota \oplus L_y = \{\iota\}$ and $P_{\mathrm{punc}} = 0$, so $(\Sigma - P_{\mathrm{punc}}) \bmod 3 \equiv \widetilde{DB}[\iota] = DB[i] \pmod 3$. For $d \ge 1$, Lemma 4(2) implies that $v \mapsto \iota \oplus (y * c(v))$ bijects $\mathbb{F}_2^d \setminus \{0\}$ onto $(\iota \oplus L_y) \setminus \{\iota\}$. For each $v \in \mathbb{F}_2^d \setminus \{0\}$, because $\iota = r \oplus y$ and $y \oplus (y * c(v)) = y * (\mathbf{1} \oplus c(v))$, we have
  $$\iota \oplus (y * c(v)) \;=\; r \oplus \bigl(y * (\mathbf{1} \oplus c(v))\bigr).$$
  The vector $x_v := y * (\mathbf{1} \oplus c(v))$ vanishes wherever $c(v)_j = 1$ and equals $y_j$ at every $j \in Z_v$, so $x_v = x(t_v) \in B_v$ with $t_v = \sum_{s=0}^{k_v-1} y_{j_s} 2^s$. Therefore $a_0[\mathrm{off}_v + t_v] = D'_0[r \oplus x(t_v)] = \widetilde{DB}[\iota \oplus (y * c(v))]$, and summing over all $v \in \mathbb{F}_2^d \setminus \{0\}$ yields
  $$P_{\mathrm{punc}} \;\equiv\; \sum_{x \in (\iota \oplus L_y) \setminus \{\iota\}} \widetilde{DB}[x] \pmod 3.$$
  Subtracting gives $(\Sigma - P_{\mathrm{punc}}) \bmod 3 \equiv \widetilde{DB}[\iota] = DB[i] \pmod 3$. Since $DB[i] \in \{0, 1\}$ are distinct canonical residues in $\{0, 1, 2\} = \mathbb{F}_3$, the client outputs $DB[i]$ with probability $1$ on every randomness branch. $\square$

---

## 5. Perfect One-Server View Privacy

**Lemma 6 (Perfect one-server view privacy).** *Fix any $n \ge 2$, any $DB \in \{0,1\}^n$, any indices $i, i' \in [n]$, and any server $j \in \{0, 1\}$. Then $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$.*

*Proof.* The setup states $D'_0$ and $D'_1$ are deterministic functions of $(n, DB)$ alone, independent of $i$ and query coins. During `Query`, $q_0 = r$ is uniform on $\mathbb{F}_2^m$, independently of $i$. For any fixed $i \in [n]$, the translation $r \mapsto \mathrm{bin}_m(i - 1) \oplus r$ is a bijection on $\mathbb{F}_2^m$, so $q_1 = y$ is also uniform on $\mathbb{F}_2^m$, independently of $i$. Both `Answer_0` and `Answer_1` are completely deterministic algorithms taking only $(n, D'_j, q_j)$ as input; therefore every quantity in $\mathsf{View}_j(DB, i)$ (including setup state, received query, all accessed memory addresses and values, all transient computations, whether Server 1 takes Case 1 or Case 2, the outgoing reply bits, and the reply length) is the image of $(n, D'_j, U)$ under a deterministic map independent of $i$, where $U \sim \mathrm{Unif}(\mathbb{F}_2^m)$. Hence $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$ for every $i, i' \in [n]$. $\square$

---

## 6. Uniform Bit-RAM Algorithms and Worst-Case Resource Accounting

We use the challenge's uniform bit-addressed RAM model: Boolean operations on individual bits have unit cost; every memory read or write uses an explicit binary address, and we conservatively charge $O(L)$ bit operations to generate/decode an $L$-bit address and transfer one bit. No unit-cost arbitrary-precision arithmetic, nonuniform advice, or free lookup tables are used. All transient arrays have size at most $O(N)$ bits in preprocessing and $O(2^m)$ bits online, so every address has length $O(m)$ bits.

### 6.1 Parameter computation (`m`, `d`)
Given $n \ge 2$ in binary (at most $m + 1$ bits):
- Compute $n - 1$ in $O(m)$ bit ops; its bit-length (highest set bit index plus $1$) is exactly $m = \lceil \log_2 n \rceil$.
- Compute $3^m$ in a $2m$-bit register by initializing $X \leftarrow 1$ and repeating $X \leftarrow X + (X \ll 1)$ exactly $m$ times. Since $3^m < 2^{2m}$, no overflow occurs; cost is $O(m^2)$ bit ops.
- Let $L_3 \in [m+1, 2m]$ be the bit-length of $3^m$. Because $3^m$ is odd and $> 1$ for $m \ge 1$, $3^m$ is not a power of $2$, so $2^{2k} \cdot 3^m \le 2^{2m} \iff 3^m \le 2^{2(m-k)} \iff 2(m - k) \ge L_3 \iff k \le m - \lceil L_3 / 2 \rceil$. Thus $d = m - \lceil L_3 / 2 \rceil$ is computed in $O(m^2)$ bit ops.

### 6.2 `BuildCode(m, d)` online cost
For $d \ge 1$, arrays $T, W$ hold $2^d$ entries of width $B = 2m + 2$ bits padded to $B' = 2^{\lceil \log_2 B \rceil} < 4m + 4$. Each bit address $(u \mathbin{\|} b)$ has length $d + \log_2 B' = O(m)$ bits. Reading or writing one $B$-bit entry therefore costs $O(B \cdot m) = O(m^2)$ bit ops; adding, subtracting, shifting, or comparing two $B$-bit signed integers costs $O(m)$ bit ops.
- Each stage $j \in \{0, \dots, m - 1\}$ performs:
  - Copying $T$ to $W$: $2^d \cdot O(m^2)$ bit ops.
  - $d$ butterfly passes, each visiting $2^{d-1}$ pairs $(u, u \oplus 2^s)$ (index generation $O(d)$, two $B$-bit reads, two $B$-bit add/sub, two $B$-bit writes): $d \cdot 2^{d-1} \cdot O(m^2) = O(d \cdot 2^d m^2)$ bit ops.
  - Linear scan for $\arg\min_g W[g]$: $2^d \cdot O(m^2)$ bit ops.
  - Updating $T[v]$ for $v = 1, \dots, 2^d - 1$ (computing $g_j \cdot v \bmod 2$ in $O(d)$ bit ops, conditional 1-bit shift in $O(m^2)$ bit ops): $O(2^d m^2)$ bit ops.
- Across all $m$ stages, total worst-case cost is **$O(m \cdot d \cdot 2^d m^2) = O(2^d m^4)$ bit operations**.

### 6.3 Storage $S(n)$ and Preprocessing $P(n)$
- **Storage:** $|D'_0| = N < 2n$ bits and $|D'_1| = 2N < 4n$ bits, with zero persistent auxiliary state or metadata. Hence
  $$S(n) = \max(|D'_0|, |D'_1|) = 2N < 4n = O(n), \qquad |D'_0| + |D'_1| = 3N < 6n = O(n).$$
- **Preprocessing:**
  - Computing $m$ and copying/zero-padding $DB$ into $D'_0$ and initializing $W$ takes $O(N m)$ bit ops.
  - In pass $s \in \{0, \dots, m-1\}$ of the in-place $\mathbb{F}_3$ butterfly, maintain $m$-bit masks $\mathrm{lo\_mask} = 2^s - 1$ and $\mathrm{bit}_s = 2^s$. For $p = 0, \dots, 2^{m-1} - 1$, form $u_0 = ((p \mathbin{\&} \neg\mathrm{lo\_mask}) \ll 1) \mathbin{|} (p \mathbin{\&} \mathrm{lo\_mask})$ and $u_1 = u_0 \mathbin{|} \mathrm{bit}_s$ in $O(m)$ bit ops. Reading the 4 bits of $W[u_0], W[u_1]$ at explicit $(m+1)$-bit addresses $2u_0, 2u_0+1, 2u_1, 2u_1+1$ costs $O(m)$ bit ops; computing $((a+b)\bmod 3, (a-b)\bmod 3)$ on 4 bits is a fixed $O(1)$-gate Boolean circuit; writing back the 4 bits and incrementing $p$ costs $O(m)$ bit ops.
  - Across $m$ passes of $N/2$ butterflies, total preprocessing bit-work is **$P(n) = O(N m^2) = O(n (\log_2 n)^2)$** bit operations.

### 6.4 Gray enumeration and its uniform bit cost

For an integer $t$ of width $q=m-d$, define
$\gamma(t)=t\mathbin{\mathrm{XOR}}(t\!\gg\!1)$ for $0\le t<2^q$.
It is a permutation: its most significant bit equals that of $t$, and each
successive bit of $t$ is recovered from the previous recovered bit and the
corresponding bit of $\gamma(t)$. If $t>0$ and $b=b(t)$ is its least set-bit
position, incrementing $t-1$ to $t$ flips exactly bits $0,\ldots,b$.
XOR with the right-shifted vector cancels all but bit $b$. Consequently

$$\gamma(t)\oplus\gamma(t-1)=e_{b(t)}.$$

For any ordered basis $(u^{(0)},\ldots,u^{(q-1)})$, starting at $u(0)=0$
and XORing $u^{(b(t))}$ at step $t>0$ therefore visits each vector of the
spanned subspace exactly once, in the order claimed by the algorithms.
This also handles $q=0$: the sequence contains only its initial zero vector.
Here $q\ge1$, but that special case makes the iterator completely specified.

Every transition scans at most $m$ counter bits to find $b(t)$, reads one
$m$-bit basis vector, updates the current $m$-bit address, and increments
the counter. Charge $O(m)$ per addressed scratch bit, including reads and
writes. Thus the transition, two-bit persistent read, and two-bit reply append
cost $O(m^2)$ bit operations in the worst case per emitted residue, not just
amortized over the traversal. The client uses the same recurrence and computes
$u(t)\cdot\iota$ by reading at most $m$ bits, also within $O(m^2)$.
Computing the initial basis by RREF costs $O(m^4)$, as in Section 6.2's bit
convention. All loops are deterministic, and no precomputed Gray-code table
or parameter advice is stored.

### 6.5 All online resources, including incoming and outgoing buffers

Let $F=2^{m-d}$ and set $A(G)=0$ when $d=0$.
Each raw block $B_v$ remains in ordinary binary order. Its address construction
and persistent read cost $O(m^2)$ per emitted bit. Constructing the code and
the at most $2^d-1$ codewords/zero-position lists costs $O(2^d m^4)$,
which includes all the $O(2^d m^3)$ block overhead. Thus server 0 uses
$A(G)$ probes and $O(A(G)m^2+2^d m^4)$ bit work.

Server 1 builds the code and $M_y$ and performs deterministic Gauss--Jordan
RREF in $O(2^d m^4)$ work, with no persistent data probes. In the deficient
case it emits only its flag. In the full-rank case it emits $F$ two-bit
residues in the Gray order just proved, for $2F$ persistent probes and
$O(Fm^2+2^d m^4)$ total bit work. The $d=0$ branch is the same Gray traversal
of the full ambient space; it occurs only for $m\le4$ and satisfies these
bounds as well. Reading each query, initializing registers and buffers,
constructing flags, and all memory addressing are included.

The client costs $O(m^2)$ for query generation and $O(2^d m^4)$ for code
generation, parameter handling, RREF and basis construction. In the deficient
case, searching the raw blocks and computing the selected reply index costs
$O(2^d m^3)$; in the full-rank case, its Gray-order Fourier sum costs
$O(Fm^2)$ and the puncture loop costs $O(2^d m^3)$. It receives and buffers
**all** reply bits even when only one raw bit is subsequently selected: charge
$O((A(G)+2F+1)m)$ for this, within the displayed bound. It discards all
request-specific state afterward. Intermediate masks and offset additions use
explicit $O(m)$-bit representations. No incoming data, repeated read, transient
memory access, or output bit is free in this accounting.

Therefore, for every database, index and random branch,

$$T\le A(G)+2F<3F<12n^\theta,$$
$$C=2m+|a_0|+|a_1|\le2m+1+A(G)+2F<2m+1+12n^\theta,$$
$$U,L=O(Fm^2+2^d m^4)
 =O(n^\theta(\log_2 n)^2+n^\xi(\log_2 n)^4).\tag{8}$$

All persistent state consists of the $N$ raw bits at server 0 and $2N$ Walsh
bits at server 1. Parameters and $G$ are generated anew and are transient;
the original database is discarded during setup. $T$ counts every persistent
bit read, including duplicate raw-list locations. Server and client transient
space is $O(F+2^d m+m^2)$ bits with buffered messages, plus $O(m)$ counters;
the polynomial term covers the matrices and bases. Its binary addresses have
$O(m)$ bits, as charged above. Setup workspace is $O(N+\operatorname{poly}(m))$
bits and is discarded. No randomized or amortized resource bound is used.

## 7. Exact rational envelope and logarithmic absorption

We prove $\theta<\alpha$ using positive finite sums and a geometric tail.
For $0<z<1$, integration of the uniformly convergent geometric series on
$[0,z]$ gives

$$\ln\frac{1+z}{1-z}=2\sum_{j=0}^{\infty}\frac{z^{2j+1}}{2j+1}.$$

Define fixed rational numbers

$$a=2\sum_{j=0}^{19}\frac1{(2j+1)3^{2j+1}},\qquad
b=2\sum_{j=0}^{19}\frac1{(2j+1)2^{2j+1}}
    +\frac8{3\cdot41\cdot2^{41}}.$$

The first sum is a strict lower bound on $\ln2$. For $\ln3$, substitute
$z=1/2$ and bound the tail by

$$2\sum_{j=20}^{\infty}\frac{2^{-(2j+1)}}{2j+1}
 <\frac2{41}\sum_{j=20}^{\infty}2^{-(2j+1)}
 =\frac8{3\cdot41\cdot2^{41}}.$$

Hence $0<a<\ln2$ and $\ln3<b$. With
$p=792481250360579$ and $q=1000000000000000$, clearing denominators gives
the exact integer-rational identity

$$2pa-qb=
\frac{810536337159232569501409152770936250907}
     {994526725216828028817258435737183846400}>0.$$

This is an equality of the explicitly displayed finite sums; both integers
are positive and it can be checked by ordinary common-denominator arithmetic.
It follows that
$\theta=\ln3/(2\ln2)<b/(2a)<p/q=\alpha$.
The fraction $p/q$ is reduced because $p$ ends in 579 and $q$ has only prime
factors 2 and 5. This proof does not use a floating-point logarithm or an
unreviewed numeric score. Its constants are part of the analysis and are not
nonuniform advice to the protocol.

To justify every absorption used here, for any fixed $\varepsilon>0$ and
integer $k\ge0$, put $x=\log_2 n\ge1$. The positive exponential series
implies

$$n^\varepsilon=e^{\varepsilon(\ln2)x}
 \ge\frac{(\varepsilon\ln2)^{k+1}}{(k+1)!}x^{k+1}.$$

Thus $(\log_2 n)^k=O(n^\varepsilon)$ with a constant independent of $n$,
the database, index and random coins. Since $\theta-\xi>1/2$, this shows
$n^\xi(\log_2 n)^4=O(n^\theta)$; (8) gives the direct bound
$U,L=O(n^\theta(\log_2 n)^2)$. Also $m=O(\log n)=O(n^\theta)$,
so $T,C=O(n^\theta)$. Finally apply the lemma with
$\varepsilon=\alpha-\theta>0$ to obtain

$$T,C,U,L=O(n^\alpha).$$

The positive gap is essential. We do not replace $n^\theta\log^2n$ by
$O(n^\theta)$ or assert a pure-power bound at the irrational exponent.
Large fixed constants in the rational envelope do not imply practical
performance at small database sizes.

## 8. Joint theorem and admission

The protocol above, with exactly the displayed $m,d$ and deterministic code
builder, has perfect correctness and perfect one-server view privacy for
every $n\ge2$. Section 4 uses the same Fourier sum over the same nullspace:
Gray order only permutes its terms. Sections 6.4--6.5 prove the work bound for
that actual enumeration, and all six resource statements apply simultaneously.

| Claim | Resource | Declared upper envelope | Exact growth index |
|---:|---|---|---:|
| 0 | T, total server persistent bit probes | $n^\alpha$ | $792481250360579/1000000000000000$ |
| 1 | S, maximum server persistent bits | $n$ | $1$ |
| 2 | C, both queries and replies including flag | $n^\alpha$ | $792481250360579/1000000000000000$ |
| 3 | P, both servers' preprocessing bit operations | $n(\log_2 n)^2$ | $1$ |
| 4 | U, both servers' total online bit operations | $n^\alpha$ | $792481250360579/1000000000000000$ |
| 5 | L, total client bit operations | $n^\alpha$ | $792481250360579/1000000000000000$ |

Each row denotes a worst-case Big-O bound. In fact $S=2N<4n$ and the total
state size is $3N<6n$. All setup, incoming and outgoing message handling,
address generation, transient reads/writes, finite-field arithmetic, flags,
code construction, and reconstruction have been charged above. The only
randomness is the client's exactly $m$ uniform bits; correctness and all
resource bounds hold on every branch.

The storage envelope $n$ is within $n\log^2 n$, and $\alpha<9/10$ for C,U,L;
P has exponent 1, within the cap 3. Every budget in `pir-server-work-v1` is
met. For $B(n)=n^a(\log_2 n)^b$ with $a>0$, the defined polynomial growth
index equals $a$, because $\log_2\log_2n/\log_2n\to0$. Thus the ASTs in
`bounds.json` and the six manifest scores equal the displayed indices; claim
4 supplies the scored objective only after all claims are accepted together.
The comparison is between proved upper envelopes, not a lower bound or a
claim of optimality. No constant-probe milestone is asserted.
