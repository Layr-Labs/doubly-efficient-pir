# Punctured-flat PIR with recursive Walsh preprocessing

The protocol has perfect correctness and perfect one-server view privacy for
every $n\ge2$. Define $\theta=\frac12\log_2 3$ and
$\alpha=\frac{792481250360578091}{1000000000000000000}$. The six joint
envelopes are $T,C,U,L=O(n^\alpha)$, $S=O(n)$ per server, and
$P=O(n(\log_2 n)^{5/4})$. Section 6 proves the direct bounds

$$P=O(n\log_2 n\,(1+\log_2\log_2 n)^3),\qquad
  U,L=O(n^\theta\log_2 n\,(1+\log_2\log_2 n)^2).$$

**Attribution.** The immediate source is our previous Gray-order construction,
Yukon submission `f05b7ea1-2d83-408a-bfe9-5ef83a4703b5`, whose proof has SHA-256
`f5e77d22bfe2f63bb0109af5d309ad3fbcdbc254422cf473ffc0893ec6f6041d`. It adapted grittygrease's raw/F$_3$ Walsh punctured-flat
protocol and deterministic integer-FWHT code builder in Yukon submission
`78111da2-d18e-4122-9dd0-ce979c28453a`. The Gray-order source supplied the
code, message formats, correctness and privacy proofs, and traversal.
The challenge's Henzinger--Ragavan finite-difference baseline uses a distinct
polynomial representation and provides context for the comparison. All
mathematical ingredients used here are established in the proof.

This version recursively gathers shorter slices into low-address scratch for
the Walsh preprocessing transform. Moving each slice into and out of scratch
shares the wide-address cost across multiple butterfly stages. In the online
algorithms, all per-entry vector operations and indexing use explicitly
charged short scratch addresses. The previous direct bounds were
$P=O(n(\log_2 n)^2)$ and $U,L=O(n^\theta(\log_2 n)^2)$.
The construction retains exponent $\theta$ in the direct online bound and
uses a tighter supported rational envelope, certified in Section 7.

[Gray-order source proof](https://github.com/Layr-Labs/doubly-efficient-pir/blob/bdee65d6ec412b9d67ab561589e616a8f5aa794e/submission/proof.md)
· [grittygrease's source proof](https://github.com/Layr-Labs/doubly-efficient-pir/blob/6370fa898a6d660cab970905f3545163a5d81ae1/submission/proof.md)
· [Henzinger--Ragavan](https://eprint.iacr.org/2025/2008)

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

Compute $m$ and $N$. Fill $D'_0$ with $\widetilde{DB}$ as $N$ raw bits. Fill
an array $W$ with the same values encoded in $N$ two-bit canonical $\mathbb F_3$
residues. For residue $w$ at offset $u$, bit $2u$ is $w\bmod2$ and bit
$2u+1$ is $\lfloor w/2\rfloor$. The client decodes reply pairs in that
order. Call `Transform(W,m,0)` as specified below, install $W$ as $D'_1$,
and discard all temporary state and the input database. This deterministic
setup produces the full state of each server.

`Transform(A,k,h)` acts on an array of $2^k$ residues indexed by $k$ bits,
with $k\ge1$ and recursion depth $h$.

1. If $k=1$, read both entries $a,b$ and replace them by $a+b,a-b$ modulo 3.
2. Otherwise put $p=\lfloor k/2\rfloor$, $q=k-p$. For each high $q$-bit
   assignment $z$ in increasing binary order, gather the $2^p$ entries
   $A[2^p z+x]$ in increasing low $p$-bit index $x$ into the first $2^p$
   entries of the scratch array at depth $h+1$. Call `Transform` there with
   width $p$, then scatter the result back to the same parent addresses.
3. For each low $p$-bit assignment $x$ in increasing binary order, gather
   the $2^q$ entries $A[x+2^p z]$ in increasing high $q$-bit index $z$ into
   the first $2^q$ entries at depth $h+1$. Call `Transform` there with width
   $q$, then scatter to the same parent addresses.

The call finishes each scatter before the next gather at that depth. Every
scratch entry read by a call has been filled before the call starts. The
depth arrays are reused during the sequential recursion.

For correctness of setup, the base butterfly expands one coordinate with
weights $(-1)^{ux}$ for $u,x\in\mathbb F_2$. By induction on $k$, the
first group of calls computes the Walsh transform on the low $p$ bits for
each fixed high assignment. The second group computes the transform on the
high $q$ bits for each fixed low frequency. Their weights multiply to
$(-1)^{u\cdot x}$ for the full vectors. Thus the final table is

$$W(u)=\sum_{x\in\mathbb F_2^m}(-1)^{u\cdot x}\widetilde{DB}[x]\pmod 3.\tag{3}$$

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

The algorithm uses a uniform bit-addressed RAM. Write
$\lambda=\lceil\log_2(m+2)\rceil$. An address is a binary integer. Addressed
reads and writes transfer one bit. Charge $O(w)$ bit operations to present a
$w$-bit address and transfer that bit, in addition to the operations that
construct the address. Binary address lengths can vary across disjoint
regions of a single RAM. A constant number of region tags in the low bits
determines the region. An offset of width $w$ and a tag of width $c=O(1)$
form the address $2^c\,\mathrm{offset}+\mathrm{tag}$, with no padding to
the maximum address length. For example, compact scratch with polynomially
many bits has $O(\lambda)$-bit addresses even while the database or answer
buffers use $O(m)$-bit addresses. The layout is determined from public $n$.

Section 6.3 gives the offset layout for the transform's depth arrays. All
control records, counters, matrix entries and online bases of polynomial
size occupy compact scratch. Multibit arithmetic is carried out by scanning
the bits with binary counters and spill space in that scratch. A scalar
index of $O(\lambda)$ bits can be assembled, incremented or compared in
$O(\lambda^2)$ charged operations by visiting its bits. Accordingly, a
straight scan of $\ell$ vector bits with at most a constant number of such
index operations and compact-memory accesses per scanned bit costs
$O(\ell\lambda^2)$. Padded strides equal to powers of two allow array
indices to be concatenated as binary fields. Long addresses are charged
separately per access. Constant-width F$_3$ arithmetic is Boolean work on
a constant number of bits. No arithmetic on a wide counter, indirect
register lookup, or persistent data access has unit cost by assumption.

### 6.1 Uniform parameters

From the binary input $n$, the bit length of $n-1$ gives $m$. Compute $3^m$
by iterating $X\leftarrow X+(X\ll1)$ from $X=1$ in a $2m$-bit register.
Since $3^m<2^{2m}$, the register holds all intermediate values. Let $L_3$
be its bit length. Since $3^m$ is odd and greater than 1, it is not a power
of two, so $3^m\le2^{2(m-d)}$ is equivalent to $2(m-d)\ge L_3$.
Thus $d=m-\lceil L_3/2\rceil$. Scanning and updating binary words with
compact addresses costs $O(m\lambda^2)$ per iteration, including shifts and
ripple-carry addition. Total parameter work is $O(m^2\lambda^2)=O(m^3)$.

### 6.2 `BuildCode(m,d)` online cost

The two temporary arrays use individual addresses of $O(m)$ bits. When
scanning one signed entry of $2m+2$ bits, form its address prefix once from
the $d$-bit entry index, then iterate the $O(\lambda)$-bit within-entry
counter in the low address field. This uses the padded stride from
Section 2 and costs $O(m\lambda^2)$ for the prefix plus $O(m)$ per addressed
bit, including the within-entry counter cost $O(\lambda^2)=O(m)$.
Thus an entry read or write, a signed addition or subtraction on entries,
an exact comparison or shift, and a dot product of two $d$-bit vectors
each cost $O(m^2)$ bit work. For the arithmetic, scan the bits using
compact control and propagate the carry or sign explicitly.

For each of the $m$ stages, copy or scan $O(2^d)$ entries, execute $d$
passes of $2^{d-1}$ pairs, and update the $2^d-1$ nonzero weights.
Including explicit address formation, zeroing the transient arrays, and
selecting the minimum finds the code in $O(2^dm^4)$ bit work. For $d=0$
the code is empty. Forming the rank-test matrix and computing its RREF
use $O(m^3)$ binary scalar operations and indexed matrix entries. Charging
$O(m)$ per inspected matrix bit bounds this work by $O(m^4)$.

### 6.3 Storage $S(n)$ and preprocessing $P(n)$

The two persistent states have $N$ and $2N$ bits respectively, with no
persistent metadata. Thus $S=2N<4n$ and their sum is $3N<6n$. In setup the
raw table, input, top transform array, depth arrays and compact control
records occupy separately tagged regions.

For $1\le h\le\lceil\log_2 m\rceil$, put $c_h=\lceil m/2^h\rceil$. Use
offsets $2^{c_h+1}+j$, $0\le j<2^{c_h+1}$, in the depth-array region.
Here $j$ counts individual bits within the depth array. These intervals are
disjoint because the positive $c_h$ decrease strictly until they reach 1.
A call at depth $h$ has width $k$ equal to $\lfloor m/2^h\rfloor$ or
$\lceil m/2^h\rceil$. This follows by induction, splitting each positive
width exceeding one into its floor and ceiling halves. Hence $c_h\le k+1$,
and every address used to read or write an entry of a width-$k$ call has
$O(k+1)$ bits. The initial call uses the top array with $O(m)$-bit addresses.
At $m=1$ it is a base case and requires no depth-array region. Depth
capacities total $O(N)$ bits, since their sum is bounded by
$2\lceil\log_2 m\rceil\cdot 2^{\lceil m/2\rceil}$ for $m\ge2$. The arrays
can be allocated once, including at most one initialization pass over all
their bits. All stack frames and other control use $O(\operatorname{poly}(m))$
compact bits, with addresses of length $O(\lambda)$.

For a width-$k$ node, outside the recursive calls, constructing positions
uses at most $O(k+\lambda)$ binary digits at a time. In the gather and
scatter loops, the parent index is the concatenation of the two counters
$z,x$. The child index equals the internal counter. To form a physical
depth address, prepend the single leading one at the bit position given
above, fill the short offset bits, and append the constant tag. Computing
the widths and positions, looking up indices within compact control,
copying and incrementing counters, presenting the long or short address,
and transferring each residue fit $O((k+\lambda)\lambda^2)$ bit operations
per visit. The same bound covers stack entry, return and loop
initialization if charged once per visited slice, since each slice has at
least two entries. There are $O(2^k)$ visits in total outside the recursive
calls. This includes the base case, which visits two entries and performs
one constant-width butterfly.

Let $W_k$ bound the work of one width-$k$ call, with global parameter $m$.
A width-$k$ internal node runs $2^{k-p}$ children of width $p$ and $2^{k-q}$
children of width $q$. Consequently

$$\frac{W_k}{2^k}\le
    \frac{W_p}{2^p}+\frac{W_q}{2^q}+O((k+\lambda)\lambda^2).$$

In the tree that splits the coordinate intervals, the widths at each depth
sum to at most $m$. The tree has $m$ leaves of width one and $2m-1$ nodes.
The sum of $k$ over all nodes is $O(m\lambda)$; summing the additive
$\lambda$ term also gives $O(m\lambda)$. This includes the base cases.
Therefore $W_m=O(Nm\lambda^3)$. Public parameter computation, initializing
the input and output arrays, any scratch initialization and releasing all
scratch fit that bound, using explicit addresses of length $O(m)$ for
initialization and copying. These costs are charged for both server states.
Substituting $N<2n$, $m=\lceil\log_2 n\rceil$ gives

$$P=O(n\log_2 n\,(1+\log_2\log_2 n)^3)
     =O(n(\log_2 n)^{5/4}).$$

For the last step put $z=\log_2 m$ and use
$2^{z/4}\ge ((\ln2)z/4)^4/4!$, so $(1+\log_2 m)^3=O(m^{1/4})$.
This cost is for the one actual deterministic setup, and the depth arrays
and control registers are discarded before any query.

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
$m$-bit basis vector, updates the current address, and increments the
counter. Store the basis as rows of padded power-of-two stride in compact
scratch. Selecting a row and its next bit takes $O(\lambda^2)$ bit work per
bit, including explicit compact addresses. The counter and address
updates each scan at most $m+1$ bits with the same charge. Forming the
persistent address and output-buffer position costs $O(m\lambda^2)$ as
well, and probing or writing an addressed bit there costs $O(m)$ once its
address is formed. The entire cost per emitted residue is therefore
$O(m\lambda^2)$. The client uses the same recurrence and processes the
parity $u(t)\cdot\iota$ by scanning $m$ bits in compact scratch, within the
same bound. RREF and basis construction use polynomial-size scratch and
$O(m^4)$ work by conservatively charging $O(m)$ per inspected matrix bit.

### 6.5 All online resources, including incoming and outgoing buffers

Let $F=2^{m-d}$ and set $A(G)=0$ when $d=0$. A raw block $B_v$ stays in
binary order. The zero-position list has at most $m$ entries of
$O(\lambda)$ bits each. The list, codeword, current address and counters
occupy compact scratch. Reading one list entry and using its index takes
$O(\lambda^2)$ work. Assembling the entire lookup address costs
$O(m\lambda^2)$, including XOR with $r$, selection of at most $m$ bits
from the counter and explicit raw and reply-buffer bit addresses.
Thus server 0 uses $A(G)$ probes and
$O(A(G)m\lambda^2+2^dm^4)$ work. The second term covers `BuildCode`, all
codewords and lists, and per-block control, even if each codeword needs
$O(m^3)$ preparation work.

Server 1 builds the code and $M_y$ and performs RREF in $O(2^dm^4)$ work,
with no persistent data probes. The deficient case sends one flag. The
full-rank case sends $F$ two-bit residues after the flag, using $2F$
persistent probes and $O(Fm\lambda^2+2^dm^4)$ total work. The $d=0$ case
uses the same bound, with the standard basis. These charges include
receiving both queries, all address construction, and buffering the replies.

Query generation and initialization are covered by $O(m^4)$. Client
reconstruction computes parameters, the code and any RREF basis within
$O(2^dm^4)$. Raw indexing in either branch scans at most $2^d-1$ blocks,
with $O(m^4)$ allowed per block. The full-rank Fourier sum costs
$O(Fm\lambda^2)$. The client receives and buffers every reply bit even when
reconstruction accesses only one buffered raw bit. Each buffer insertion
uses at most $O(m\lambda^2)$ work with an explicit binary counter, which
is paid within $O(Fm\lambda^2)$ since $A(G)<F$. All local state is freed
after retrieval.

Each query has the public length $m$. The client knows $A(G)$ from public
parameters and code generation, including the zero-length case. The first
bit of $a_1$ determines whether $2F$ further bits follow. Thus these
message formats need no additional length headers.

Thus, on every branch,

$$T\le A(G)+2F<3F<12n^\theta,$$
$$C=2m+|a_0|+|a_1|\le2m+1+A(G)+2F<2m+1+12n^\theta,$$
$$U,L=O(Fm\lambda^2+2^d m^4).\tag{8}$$

The persistent states are exactly the $N$ raw bits and $2N$ Walsh bits.
Every persistent bit read including repeats is charged to $T$. Transient
online space is $O(F+2^dm+\operatorname{poly}(m))$ bits, with the large
`BuildCode` and reply buffers in their own regions and compact controls
charged as above. Setup is deterministic and storage includes everything
retained. The resources are worst-case for each individual request.

## 7. Exact rational envelope and logarithmic absorption

We prove $\theta<\alpha$ using positive finite sums and a geometric tail.
For $0<z<1$, integration of the uniformly convergent geometric series on
$[0,z]$ gives

$$\ln\frac{1+z}{1-z}=2\sum_{j=0}^{\infty}\frac{z^{2j+1}}{2j+1}.$$

Define fixed rational numbers

$$a=2\sum_{j=0}^{24}\frac1{(2j+1)3^{2j+1}},\qquad
b=2\sum_{j=0}^{24}\frac1{(2j+1)2^{2j+1}}
       +\frac8{3\cdot51\cdot2^{51}}.$$

The first sum is strictly below $\ln 2$. For $\ln 3$, substitute $z=1/2$
and bound the tail by the geometric series

$$2\sum_{j=25}^{\infty}\frac{2^{-(2j+1)}}{2j+1}
 <\frac2{51}\sum_{j=25}^{\infty}2^{-(2j+1)}
 =\frac8{3\cdot51\cdot2^{51}}.$$

Hence $0<a<\ln 2$ and $\ln 3<b$. With $p=792481250360578091$ and $q=1000000000000000000$, common
denominator arithmetic gives

$$2pa-qb=\frac{2265319722399294243735225500825935301521402359853}{24253355081977886917123639880554397381257750118400}>0.$$

It follows that $\theta=\ln 3/(2\ln 2)<b/(2a)<p/q=\alpha$. The fraction
is reduced since $p$ is odd and coprime to 5 and $q=10^{18}$.

To justify every absorption used here, for any fixed $\varepsilon>0$ and
integer $k\ge0$, put $x=\log_2 n\ge1$. The positive exponential series
implies

$$n^\varepsilon=e^{\varepsilon(\ln2)x}
 \ge\frac{(\varepsilon\ln2)^{k+1}}{(k+1)!}x^{k+1}.$$

Thus $(\log_2 n)^k=O(n^\varepsilon)$ with a constant independent of $n$,
the database, index and random coins. Since $\theta-\xi>1/2$, this shows
$n^\xi(\log_2 n)^4=O(n^\theta)$; (8) gives the direct bound
$U,L=O(n^\theta m\lambda^2)$, since $2^d=O(n^\xi)$ and $F=O(n^\theta)$. Also $m=O(\log n)=O(n^\theta)$,
so $T,C=O(n^\theta)$. Finally apply the lemma with
$\varepsilon=\alpha-\theta>0$ to obtain

$$T,C,U,L=O(n^\alpha).$$

Because $m\lambda^2=O((\log_2 n)^3)$, the strict gap $\alpha-\theta$ suffices to absorb all displayed online logarithms.

## 8. Joint theorem and admission

The protocol above, with exactly the displayed $m,d$ and deterministic code
builder, has perfect correctness and perfect one-server view privacy for
every $n\ge2$. Section 4 uses the same Fourier sum over the same nullspace:
Gray order only permutes its terms. Sections 6.4--6.5 prove the work bound for
that actual enumeration, and all six resource statements apply simultaneously.

| Claim | Resource | Declared upper envelope | Exact growth index |
|---:|---|---|---:|
| 0 | T, total server persistent bit probes | $n^\alpha$ | $792481250360578091/1000000000000000000$ |
| 1 | S, maximum server persistent bits | $n$ | $1$ |
| 2 | C, both queries and replies including flag | $n^\alpha$ | $792481250360578091/1000000000000000000$ |
| 3 | P, both servers' preprocessing bit operations | $n(\log_2 n)^{5/4}$ | $1$ |
| 4 | U, both servers' total online bit operations | $n^\alpha$ | $792481250360578091/1000000000000000000$ |
| 5 | L, total client bit operations | $n^\alpha$ | $792481250360578091/1000000000000000000$ |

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
