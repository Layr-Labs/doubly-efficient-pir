# Two-server PIR with Stage-1 bucketed successive projections and cyclic-block affine bucket reads

## 1. Result

Put $\alpha = 30971/40000 = 0.774275$ exactly. We give a uniform, single-round, stateless-client two-server PIR-with-preprocessing protocol for every static $n$-bit database ($n \ge 2$) and every index $i \in [n]$. Correctness is perfect ($\Pr = 1$ on every randomness branch) and the complete view of either noncolluding server is perfectly private without computational assumptions, private client hints, or prior query state. Joint worst-case bit-operation and memory bounds for the same uniform protocol and parameter choice are
$$
T(n),\, C(n),\, U(n),\, L(n) = O(n^\alpha)\ \text{each},\qquad S(n) = O(n)\ \text{(also combined)},\qquad P(n) = O(n^2).
$$
Hidden constants are enormous. We make no constant-probe claim (`constant_probe_bound = null`).

**Novelty and relation to prior work.** Building on the finite-difference and middle-layer slab framework of Henzinger and Ragavan (EUROCRYPT 2026) and prior benchmark submissions—specifically the telescoping path, folded weight-bucketed $\mathbb F_3$-Walsh suffix split, successive alternating-sign masked projections (`7d6771fa`), and quarter-block affine bucket layouts (`9afbbf2b` at `96793/125000 = 0.774344`)—we prove every component self-contained below and introduce four structural improvements lowering the proved exponent by $0.000069$ while retaining exact linear combined storage $S(n) = O(n)$:

1. **Stage-1 weight-class bucketed successive projections (Section 6):** Inside each depth-$k$ ($k \in \{3, 4, 5\}$) masked projection split, Stage 1 uses a middle-layer slab pivot of length $\ell = 2d'$. Rather than fixing all $2d'$ physical pivot coordinates before Stage 2 and paying $(3/2)^{2d'}$ Stage-2 guesses, we partition Stage-1 zero-tag corrections by Hamming weight into 16 bucketed classes and 1 heavy class using one common embedding $R'$. In class $c \le 16$, a $k_c$-bit bucket coordinate $g_1$ is absorbed into Stage 2's projection block $P_{2,c} = (g_1, R_{1,\mathrm{top},c})$, shrinking $R_{1,\mathrm{top},c}$ to $2d' - k_c$ bits and shifting $k_c$ bits into the $k$-times-filtered tail $R_{k,c}$, while side 2 applies the exact full-weight filter $|Z'_c(q_{1,\mathrm{bkt}}, g_1) + R'(q'_{1,1} + u_1)| > (1 + \theta_{k,c-1}) d'$ directly. The two savings add, cutting the raw slope $D_k^{\mathrm{rate}}$ by $0.0825$ ($k=3$), $0.0903$ ($k=4$), and $0.0939$ ($k=5$) at constant-factor linear storage.
2. **Cyclic overlapping fractional blocks (Section 6B):** Replacing four disjoint quarters ($\beta = 1/4$, capping middle $\rho < 0.248$) with $q_c$ cyclic layouts of $p_c$ consecutive pieces out of $q_c$ equal pieces of $[2d]$ lets each middle class set $\beta_c = p_c/q_c$ just above $\rho_c$, with exact averaging $\sum_{s=0}^{q_c-1} |p' \setminus I_s| = (q_c - p_c)|p'|$ valid for every $d$.
3. **Outside-block weight filtering on bucket differences (Section 6D):** Every affine bucket shift $L_j v$ in Section 6C acts inside the chosen cyclic block $I$, leaving $|(Z' q'_0(q) + R(z' + u)) \setminus I|$ invariant across all bucket positions $q$ and all differences $j = 1, \dots, r$. Applying this public filter to the initial raw first endpoint of every difference $j$ raises its starting point from $0$ to $e_D \le (1 - \beta_c) e_*$.
4. **Decoupled bucket-lift rate $\nu_c$ and extended cutoff $e_{\mathrm{hi}} = 0.215$ (Sections 6A, 6D):** Optimizing $\nu_c \in (0, 0.4150374\,\rho_c)$ decouples the $v=0$ and $v \ne 0$ endpoints on the top bucket piece ($e_T \le \min(e_*, (1 - \beta_c)e_* + 0.4150374\,\rho_c - \nu_c)$); one folded suffix tuple $(t, v, \lambda, \eta)$ per root row certifies all 12 root classes (329 bucket layouts) and all 101 endpoint inequalities with minimum surplus $> 1.496 \times 10^{-6}$ under $10^{-30}$ outward-rounded integer intervals.

Binary vectors and matrices use $\mathbb F_2$; database rows, Walsh entries, and coefficients use $\mathbb F_3 = \{0, 1, 2\}$ (two bits each, $2^{-1} \equiv 2$, $(-1)^b \in \{1, 2\}$). Write $\log$ for $\log_2$, $H(p) = -p\log p - (1-p)\log(1-p)$ ($H(0)=H(1)=0$), $|x|$ for Hamming weight, zero-based addresses, lexicographic tie-breaking and enumeration unless noted, and independent uniform fair bits for fresh draws. Fix $K = 10^{20}$.

---

## 2. Linear reads and telescoping paths

A dictionary on $l$ bits stores fixed $\mathbb F_3$-linear forms on an arbitrary vector in $\mathbb F_3^{2^l}$. Write $e_z$ for evaluation at $z \in \mathbb F_2^l$. A **linear split** writes $e_z = A + B$ identically for every coin outcome, where $A$ (side 1) and $B$ (side 2) are synthesized by client-only $\mathbb F_3$-coefficients from ordered address lists into fixed dictionaries on sides 1 and 2. Each ordered list (including order and repetitions) must have target-independent distribution. List exponent $a$ means worst-case length at most $2^{al + o(l)}$ uniformly.

A **telescoping path** draws independent splits $A_j + B_j = e_z$ ($j = 0, \dots, J$) with $A_0 = e_z, B_0 = 0$ (full raw list on side 1, empty on side 2) and $A_J = 0, B_J = e_z$ (empty on side 1, full raw on side 2). Then $H_j = A_j - A_{j+1} = B_{j+1} - B_j$ satisfies $\sum_{j=0}^{J-1} H_j = e_z$. Each piece has two local representations by list concatenation; joint local laws stay target-independent by independence across $j$. Sides may be reversed, or one piece with full lists on both sides may be used. If a second domain splits its functional $E = P_j + F_j$ independently per piece, then
$$
e_z \otimes E = \sum_{j=0}^{J-1} \big[ (A_j - A_{j+1}) \otimes P_j + (B_{j+1} - B_j) \otimes F_j \big]
$$
identically on arbitrary arrays (and symmetrically when reversed). Servers store Cartesian tensor products of dictionaries (one $\mathbb F_3$-cell per address pair), and the client reads Cartesian products of local lists while multiplying coefficients privately.

---

## 3. Folded suffix split

On $N$ suffix bits we split $e_{x + Y}$, where side 1 locally holds $x \in \mathbb F_2^N$ and side 2 locally holds $Y \in \mathbb F_2^N$ supported on a public subset $S_0 \subseteq [N]$ of size $s = |S_0|$. Fix constants $0 < \lambda, \eta < 1/2$.

**Covering code.** Partition $S_0$ in order into 16 contiguous blocks as equal as possible (longer first). On each block of length $b$, greedily pick Hamming balls of radius $k_b = \lfloor \lambda b \rfloor$ covering the most uncovered words (lex-first); empty blocks are trivial. A ball of volume $V_b \ge \binom{b}{k_b}$ covers at least fraction $V_b / 2^b$ of remaining words by averaging, giving $O((b+1) 2^b / V_b)$ centers. Since $k_b$ maximizes $\binom{b}{r} p^r (1-p)^{b-r}$ at $p = k_b/b$, $\binom{b}{k_b} \ge 2^{b H(k_b/b)} / (b+1)$; bounded $H'$ near $\lambda$ makes the floor cost $O(1)$ in the exponent. Taking the 16-fold product gives a cover $\mathcal C \subseteq \mathbb F_2^{S_0}$ of size $|\mathcal C| \le \operatorname{poly}(N+1)\, 2^{(1 - H(\lambda)) s}$ and radius $\sum k_b \le \lfloor \lambda s \rfloor$, built deterministically in $2^{3 \lceil N/16 \rceil} \operatorname{poly}(N+1)$ bit operations. Side 2 picks the lex-first closest center $c \in \mathcal C$ to $Y$ and writes $Y = c + D$ with $a = |D| \le \lfloor \lambda s \rfloor$, zero-extended outside $S_0$.

**Weight-bucketed Walsh dictionaries and polynomial interpolation.** Put $\chi_\beta(w) = (-1)^{\beta \cdot w} \in \mathbb F_3$. Side 2 stores all Walsh rows $\chi_\beta$ ($\beta \in \mathbb F_2^N$). Bucket weights $\{0, \dots, N\}$ into consecutive intervals $I$ starting at $0$ of width $W_{\mathrm{bkt}} = \max(1, \lceil N/K \rceil)$. Side 1 stores
$$
T_I(w) = 2^{-N} \sum_{\beta \in I} \chi_\beta(w)\, \chi_\beta \qquad (\text{all buckets } I,\ w \in \mathbb F_2^N),
$$
which sum to $e_w$ by $\mathbb F_2$-orthogonality mod $3$. Dictionaries ignore $S_0, \lambda, \eta$.

For degree $j = -1$, side 1 emits nothing and side 2 lists all $\beta \in \mathbb F_2^N$ with coefficients $2^{-N}\chi_\beta(x + Y)$. For $0 \le j \le N$, side 1 lists $T_I(x + c' + e)$ for all buckets $I$, $c' \in \mathcal C$, and $e \subseteq S_0$ with $|e| \le j$. For bucket $I$ starting at weight $w_0$, set
$$
b_0 = \lfloor a/2 + \eta(w_0 - N/2) - j/2 \rfloor,\qquad
p(k) = (-1)^{b_0} \sum_{r=0}^j (-2)^r \binom{k - b_0}{r},
$$
overriding $b_0 = 0$ when $j = N$. For $k = |\beta \cap D| \in [b_0, b_0 + j]$, the binomial theorem gives $p(k) = (-1)^k$ in $\mathbb Z$ and $\mathbb F_3$. Using integer generalized binomials $\binom{-d}{i} = (-1)^i \binom{d + i - 1}{i}$ ($d > 0$) before reducing mod $3$ and $\mathbf 1_{\beta_i = 1} = (1 - \chi_\beta(e_i))/2$:
$$
\binom{k - b_0}{r} = \sum_{i=0}^r \binom{-b_0}{r - i} \binom{k}{i},\qquad
\binom{k}{i} = 2^{-i} \sum_{e \subseteq D,\, |e| \le i} (-1)^{|e|} \binom{a - |e|}{i - |e|} \chi_\beta(e).
$$
Client coefficients place this character expansion on side 1 at $c' = c, e \subseteq D$ (zero elsewhere), yielding multiplier $\chi_\beta(x + c) p(k)$. Side 2 lists every exceptional $\beta$ with $k \notin [b_0, b_0 + j]$ (for its bucket $I$) with client coefficient $2^{-N} \chi_\beta(x + c)((-1)^k - p(k))$. Summing both sides gives $e_{x + Y}$ identically. Lists use only local inputs ($x$ on side 1, $Y$ on side 2) and public data; enumerating exceptions by $(|\beta|, k)$ and fixed-size subsets has $\operatorname{poly}(N+1)$ delay and coefficient cost per entry.

**Chernoff list bounds.** For $t, v > 0$, put $y = 2^v$, $X = y^{-t}$, $M_0 = y^\eta + y^{-\eta}$, $M_1 = y^{1-\eta} + y^{-(1-\eta)}$, $V = 1 - H(\lambda) + \log(1 + X)$, and $B = \lambda \log(M_1 / M_0)$ (note $M_1 \ge M_0 \ge 2$). Up to $\operatorname{poly}(N+1)$ factors, side 1's list count $R_s(j)$ and worst-case side 2 count $F_s(j)$ over $0 \le a \le \lfloor \lambda s \rfloor$ satisfy
$$
R_s(j) \le 2^{sV + tvj},\qquad F_s(j) \le 2^{N \log M_0 + sB - vj + 2vN/K}. \tag{1}
$$
For $j \ge 0$, $\sum_{r=0}^j \binom{s}{r} \le (1 + X)^s X^{-j}$ gives $R_s(j)$ (and $R_s(-1) = 0$). For $j = -1$, $F_s(-1) = 2^N \le 2^{N\log M_0 + sB + v + 2vN/K}$ directly since $M_0 \ge 2$ and $B, v > 0$. For $j = N$, $b_0 = 0$ gives $F_s(N) = 0$. For $0 \le j < N$, every exceptional $\beta$ has $|k - (b_0 + j/2)| > j/2$; since $w_0 \le |\beta| \le w_0 + W_{\mathrm{bkt}}$ and $b_0 = a/2 + \eta(w_0 - N/2) - j/2 - \delta$ ($\delta \in [0, 1)$), we have $|2k - a - \eta(2|\beta| - N)| \ge j - 3 - 2N/K$. Summing $y^{\pm(2k - a - \eta(2|\beta|-N))}$ over all $\beta \in \mathbb F_2^N$ factors into $M_1^a M_0^{N-a}$ per sign; adding both signs and dividing by $y^{j - 3 - 2N/K}$ gives (1) since $a \le \lambda s$ and $M_1/M_0 \ge 1$.

---

## 4. Outer split and protocol interface

For an outer split on $l$ bits with target list exponents $(b, a)$, set $m = l + 5$ (at the root $m = l + 7$ in Section 6B), $d = \lfloor z m / 2 \rfloor$, and $N = m - 2d$ ($0 < z < 0.49$), splitting into a $2d$-bit pivot and $N$-bit suffix.

**Selector.** Put $\tau = \lceil \sqrt{d} \rceil$, $r = (\tau + 1)\lceil \log(2d + 1) \rceil$, $h = d + r$, $h_0 = 2d - h$. For every candidate $a_* \in \mathbb F_2^{2d}$ of weight in $[d - \tau, d]$, deterministically build a rank-$h$ matrix $T_{a_*} \in \mathbb F_2^{h \times 2d}$ such that
$$
T_{a_*}(q + a_*) = 0 \implies q = a_* \qquad \text{for every candidate } q. \tag{2}
$$
Include coordinate rows checking all ones of $a_*$, plus $r$ parity rows whose columns have no nonempty dependency of weight $\le \tau$ (greedily pick each column outside all sums of $\le \tau - 1$ earlier columns; fewer than $(2d + 1)^\tau < 2^r$ choices are forbidden, taking $2^{o(m)}$ time). Keep a row basis and complete to rank $h$ with coordinate rows. On $\ker(T_{a_*})$ no one of $a_*$ is lost, so candidate $q$ has $|q + a_*| \le \tau$, forcing $q = a_*$. If $d = 0$ or $h > 2d$ (boundedly many small $l$), use the public **full-list fallback**: store raw padded arrays on both servers, send both full lists, evaluate on side 1, zero on side 2.

**Embedding.** At least $2^{2d}/4$ words lie in $[d - \tau, d]$ by Chebyshev (variance $d/2$) and symmetry. Greedily choose $R \in \mathbb F_2^{2d \times h}$ column-by-column maximizing the count of candidates with $\operatorname{rank}(T_{a_*} R_{j+1}) = j + 1$. By full rank, average survival at column $j + 1$ is $1 - 2^{j - h}$, preserving at least fraction $\prod_{i=1}^h (1 - 2^{-i}) \ge \frac{1}{2}(1 - \sum_{i \ge 2} 2^{-i}) = 1/4$ in $2^{4d + o(m)}$ time. Complete to an invertible basis $[Z \mid R]$, write $q = Z q_0 + R q_1$, and embed the $2^l$ entries into the first $2^l$ pairs of `(retained pivot, suffix)` in lex order (zero elsewhere; valid since $2^m/16 \ge 2^l$). Denote the array by $f(q_0, q_1, s)$.

**Projection.** For target $(a_*, s_*)$ with pivot coordinates $a' = (a_0, a_1)$, put $M = (T_{a_*} R)^{-1} T_{a_*} Z$ and $c = M a_0 + a_1$. The tag $u = q_1 + M q_0 + c$ vanishes iff $T_{a_*}(q + a_*) = 0$. Given public $G \in \mathbb F_2^{N \times h}$ (Section 5), draw independent uniform $y_* \in \mathbb F_2^N$, $E \in \mathbb F_2^{N \times h_0}$, and set $r_* = s_* + y_* + E a_0$, $\Delta = \operatorname{diag}(y_*) G$, $A = [E + \Delta M \mid \Delta]$. Side 2 stores the full unnormalized Walsh transform $\widehat f$ and lists $\widehat f(A^\top \beta, \beta)$ ($\beta \in \mathbb F_2^N$). Client coefficient $2^{-N}\chi_\beta(s_* + A a')$ gives
$$
\sum_{q_0, q_1} f\big(q_0, q_1,\; s_* + A(q' + a')\big) = f(a_0, a_1, s_*) + \sum_{q_0 \in \mathbb F_2^{h_0}} \sum_{u \in \mathbb F_2^h \setminus \{0\}} f\big(q_0,\; z_*,\; x + Y\big) \pmod 3,
$$
with $z_* = u + M q_0 + c$, $x = r_* + E q_0$, $S_0 = \{i : (G u)_i = 0\}$, $Y = y_* \mathbf 1_{S_0}$, by padding, (2), and $s_* + A(q' + a') = x + y_* + \Delta u = x + Y$. For every $(q_0, u)$ ($u \ne 0$), generate a fresh child path for $e_{z_*}$ on $h$ bits, tensor each piece (Section 2) with a Section 3 suffix split for $e_{x + Y}$, and subtract privately. Per $q_0$-slice, each server stores its child dictionary tensored with its suffix dictionary (shared across all $u$).

**Privacy and messages.** Conditioned on $E$, $r_*$ is uniform; conditioned on $y_*$, $E + \Delta M$ is uniform, so parent seeds $(E, r_*)$ and $(y_*, A)$ separately have target-independent laws. Given parent coins, child lists have target-independent joint laws by induction and are independent across keys; suffix lists depend only on local seeds ($x$ on side 1, $Y$ on side 2) and public data. Hence each server's ordered address list has target-independent law. At the root, pad $DB \in \{0, 1\}^n$ with zeros to $2^l$ ($l = \lceil \log n \rceil$), query $i - 1$, discard raw $DB$ after setup, send list length and absolute cell addresses as unary bit-length + zero terminator + binary integer (one digit for zero), receive ordered two-bit $\mathbb F_3$-values, and output the private dot-product sum in $\{0, 1\}$. At fixed $(n, DB)$, each server's entire honest view is deterministic given its address list, proving perfect one-server view privacy.

---

## 5. Outer list bound

Suppose child pieces have exponents $(a_i, b_i)$ in parent side order with $a_i + t b_i \le \psi$. For $0 < t, v < 4$ and $0 < \lambda, \eta < 1/2$, set $Q(t, v, \lambda, \eta) = t \log M_0 + (1 + t)\log\big((1 + 2^{(V + tB)/(1+t)})/2\big)$. Parent exponents $(b, a)$ follow if
$$
a \ge 1 - z,\qquad b + t a \ge z(1 + t) + (z/2)\psi + (1 - z)Q + 50/K. \tag{3}
$$
The first covers the $2^N$ projection. For each $s = |S_0|$ and piece $i$, choose $j \in \{-1, \dots, N\}$ minimizing the exact dyadic
$$
2^{\lceil h a_i \rceil - \lfloor m b \rfloor} R_s(j) + 2^{\lceil h b_i \rceil - \lfloor m a \rfloor} F_s(j), \tag{4}
$$
computing $R_s(j), F_s(j)$ exactly in $\operatorname{poly}(N+1)$ time after building covers. Let $D_s$ sum the minima over pieces; normalized correction lengths per key sum to at most $2^{o(m)} D_s$. Equating $h a_i - m b + sV + tvj = h b_i - m a + N\log M_0 + sB - vj$ over real $j$, rounding inside $[0, N]$ (taking $-1$ below $0$ since $M_0 \ge 2, B \ge 0$, and $N$ above $N$ since $F_s(N) = 0$), and using (1) bounds $\log$ of the minimum of (4) by $[h(a_i + t b_i) - m(b + t a) + N t \log M_0 + s(V + tB)]/(1 + t) + 2vN/K + O(\log m)$. Under uniform rows of $G$, $s = N - |Gu| \sim \mathrm{Bin}(N, 1/2)$ for every $u \ne 0$, giving
$$
\mathbb E_G\!\left[2^{h_0} \sum_{u \ne 0} D_{N - |Gu|}\right] \le 2^{[2d(1+t) + h\psi + NQ - m(b + ta)]/(1+t) + 2vN/K + o(m)} \le 2^{o(m)}
$$
by (3) and $2v < 8 < 50/(1+t)$. Greedily fix rows of $G$ minimizing this exact conditional expectation using current zero counts and remaining exact binomials ($\operatorname{poly}(m)$-bit dyadics, $2^{2h}\operatorname{poly}(m)$ bit operations), proving worst-case list bounds $2^{mb + o(m)}, 2^{ma + o(m)}$.

---

## 6. Stage-1 weight-class bucketed successive projections on a hidden word

Use local notation in Section 6. We split $e_{z_*}$ on an arbitrary $g : \mathbb F_2^h \to \mathbb F_3$ with projections on side 1 and raw reads on side 2. Fix $k \in \{3, 4, 5\}$ and rational $0 < e \le 0.215$ (in Section 6A, $k = 5$ uses $e \le 0.036$ and $k = 4$ uses $e \le 0.063$, so $(k + 1/2)e < 0.76$ always). Put $b = h + 7$, $d' = \lfloor eb/2 \rfloor$, and $\ell = 2d'$.

**Stage-1 common bucket embedding.** Apply Section 4's selector $T_{a'}$ of rank $h' = d' + r'$ ($r' = (\lceil \sqrt{d'} \rceil + 1)\lceil \log(2d'+1) \rceil$, $D' = 2d' - h'$) on candidate pivots $a' \in \mathbb F_2^{2d'}$ of weight in $[d' - \tau', d']$. For the given $k$, use the 16 cutoffs $0 = \theta_{k,0} < \theta_{k,1} < \dots < \theta_{k,16} < 1/2$ and bucket rates $\rho_{k,c} \in (0, 1 - H(\theta_{k,c}))$ in the Stage-1 tables below. Put $k_c = \lfloor \rho_{k,c} d' \rfloor$, $\mathcal G_{a'} = \{p' \in \mathbb F_2^{2d'} : T_{a'}(p' + a') = 0\}$, and $S_{a'}^{(c)} = \{p' \in \mathcal G_{a'} : |p'| \le (1 + \theta_{k,c}) d'\}$. Forced ones give $|S_{a'}^{(c)}| \le B_c := \sum_{j=0}^{\lfloor \theta_{k,c} d' \rfloor + \tau'} \binom{d' + \tau'}{j}$, so $B_c 2^{k_c} \le 2^{D'}$ for all large $d'$.

Greedily build 16 unrestricted $k_c$-dimensional subspaces $V_1, \dots, V_{16} \subseteq \mathbb F_2^{2d'}$ maximizing candidate survival with $T_{a'}$ injective on every $V_c$; since $\operatorname{rank}(T_{a'}) = h' > k_c$ and $16 \cdot 2^{k_c - h'} \to 0$, at least $2^{2d'}/8$ labels survive eventually. Next build one common $2d' \times h'$ matrix $R'$ across all 16 classes using Section 6B's potential with $C_{\mathrm{in}} = 1024$ (starting $\ge 1/4 - 32/1024 = 7/32 > 1/8$, rounding $F_j$ upwards to multiples of $2^{-2h' - 18}$), retaining at least $2^{2d'}/128$ labels $a'$ with $T_{a'} R'$ invertible and coset representation count $L_c(x) \le 2048(2d' + 1) =: S_{\mathrm{in}}$ for every $c \le 16$. Replace each $V_c$ by a complement of $V_c \cap \operatorname{im}(R')$ inside $V_c$, reducing $k_c$ by only $O(\log d')$ (hence $0 \le k_c \le D' \le d'$ automatically since $V_c \cap \operatorname{im}(R') = \{0\}$ and $\dim(\operatorname{im}(R')) = h'$) while preserving $S_{\mathrm{in}}$.

Pick a base complement $Z'$ to $R'$ (basis $[Z' \mid R']$), and for each $c \le 16$ a complement $Z'_c = Z' U_c + R' J_c$ ($U_c$ invertible) whose last $k_c$ columns are the retained $V_c$ basis. Embed $g$ into the first $2^h$ pairs of `(retained pivot, suffix R_1)` ($|R_1| = b - \ell$, valid since $2^b/128 = 2^h$), zero elsewhere, obtaining $g_{\mathrm{emb}}$. Write $g_{\mathrm{emb}}$ in $[Z' \mid R']$ as $\tilde g(q_{1,0}, q_{1,1}, s_1)$, and in $[Z'_c \mid R']$ as $\tilde g_c(q_{1,\mathrm{bkt}}, g_1, q'_{1,1}, s_1)$ where $q'_{1,0} = (q_{1,\mathrm{bkt}}, g_1) \in \mathbb F_2^{D' - k_c} \times \mathbb F_2^{k_c}$. Use the public full-list fallback on $h$ bits if any requirement fails at small $h$.

**Stage 1 (shared projection).** Let the embedded target be $(a', s')$ with base coordinates $(a'_0, a'_1) \in \mathbb F_2^{D'} \times \mathbb F_2^{h'}$, $M' = (T_{a'} R')^{-1} T_{a'} Z'$, $c' = M' a'_0 + a'_1$, and $M'_c = M' U_c + J_c$. With public $G_1 \in \mathbb F_2^{R_1 \times h'}$ chosen below, draw independent uniform $y \in \mathbb F_2^{R_1}$, $E \in \mathbb F_2^{R_1 \times D'}$, and $D_1 \in \mathbb F_2^{R_1 \times h'}$. Set $r_* = s' + y + E a'_0$, $\Delta_1 = \operatorname{diag}(y) G_1 + D_1$, and $A_1 = [E + \Delta_1 M' \mid \Delta_1]$. Side 1 stores the Walsh transform of $\tilde g$ and lists $\widehat{\tilde g}(A_1^\top \beta, \beta)$ ($\beta \in \mathbb F_2^{R_1}$, length $2^{b - \ell}$). Inverse coefficient $2^{-|R_1|}\chi_\beta(s' + A_1(a'_0, a'_1))$ returns $g(z_*)$ plus the sum over $(q_{1,0}, q_{1,1})$ with $u_1 = M' q_{1,0} + q_{1,1} + c' \ne 0$ of $\tilde g(q_{1,0}, q_{1,1}, z^{(1)})$, where
$$
z^{(1)} = x_1 + y \mathbf 1_{S_1},\qquad x_1 = r_* + E q_{1,0} + D_1 u_1,\qquad S_1 = \{i \in R_1 : (G_1 u_1)_i = 0\}.
$$
Under $Z'_c = Z' U_c + R' J_c$, we have $q_{1,0} = U_c q'_{1,0}$, $q_{1,1} = q'_{1,1} + J_c q'_{1,0}$, invariant $u_1 = M'_c q'_{1,0} + q'_{1,1} + c'$, invariant zero-tag pivot $p'_1 = Z'_c q'_{1,0} + R'(q'_{1,1} + u_1) \in \mathcal G_{a'}$, and $x_1 = r_* + (E U_c) q'_{1,0} + D_1 u_1$. Partition active Stage-1 corrections ($u_1 \ne 0$) by $|p'_1|$ into 17 disjoint classes: class $c \in \{1, \dots, 16\}$ holds $(1 + \theta_{k,c-1}) d' < |p'_1| \le (1 + \theta_{k,c}) d'$ (including $|p'_1| \le d'$ in class 1); class 17 (heavy) holds $|p'_1| > (1 + \theta_{k,16}) d'$.

**Stages $2, \dots, k$ (absorbing $g_1$ into $P_{2,c}$).** Fix class $c \in \{1, \dots, 17\}$, with $k_{17} = 0$, $Z'_{17} = Z'$, $U_{17} = I$, $S_{\mathrm{slot},c} = S_{\mathrm{in}}$ ($c \le 16$), $S_{\mathrm{slot},17} = 1$. On each slice $(q_{1,\mathrm{bkt}}, q'_{1,1}) \in \mathbb F_2^{D' - k_c} \times \mathbb F_2^{h'}$, at most $S_{\mathrm{slot},c}$ values of $g_1 \in \mathbb F_2^{k_c}$ have $p'_1$ in class $c$ and $u_1 \ne 0$ (for $c \le 16$, $p'_1 \in S_{a'}^{(c)} \cap (Z'_c(q_{1,\mathrm{bkt}}, 0) + V_c + \operatorname{im}(R'))$ and $V_c \cap \operatorname{im}(R') = \{0\}$, so distinct $g_1$ give distinct coset members; for $c = 17$, $k_{17} = 0$). Assign active $(g_1^*, u_1^*)$ in lex order of $g_1^*$ to slots $s \in \{0, \dots, S_{\mathrm{slot},c} - 1\}$; mark remaining slots inactive.

Partition $R_1$ contiguously into $R_{1,\mathrm{top},c} \sqcup P_{3,c} \sqcup \dots \sqcup P_{k,c} \sqcup R_{k,c}$ with $|R_{1,\mathrm{top},c}| = \ell - k_c \ge d' > 0$, $|P_{j,c}| = \ell$ ($3 \le j \le k$), and $|R_{k,c}| = b - k\ell + k_c > 0$. Set $P_{2,c} = (g_1, R_{1,\mathrm{top},c})$ (length $\ell$) and $R_{j,c} = P_{j+1,c} \sqcup \dots \sqcup R_{k,c}$ ($|R_{j,c}| = b - j\ell + k_c$). At Stage $j \in \{2, \dots, k\}$, use public $G_{j,c} \in \mathbb F_2^{R_{j,c} \times \ell}$ and independent uniform $D_{j,c}(\pi) \in \mathbb F_2^{R_{j,c} \times \ell}$ for every prefix $\pi = (q_{1,\mathrm{bkt}}, q'_{1,1}, s, q_2, \dots, q_{j-1})$. For Stage 2 on an active slot with $(g_1^*, u_1^*)$, define $z^{(1)}|_{P_{2,c}} := (g_1^*, z^{(1)}|_{R_{1,\mathrm{top},c}})$. Inductively for $j = 2, \dots, k$, $\pi$ is active if slot $s$ is active and every earlier tag $u_t = q_t + z^{(t-1)}|_{P_{t,c}}$ ($2 \le t < j$) is nonzero, with remaining address $z^{(j-1)} = x_{j-1} + y \mathbf 1_{S_{j-1}}$ on $R_{j-1,c}$ ($R_{1,c} = R_1$). Put $A_{j,c}(\pi) = D_{j,c}(\pi) + \operatorname{diag}((y \mathbf 1_{S_{j-1}})|_{R_{j,c}}) G_{j,c}$ on active prefixes and $A_{j,c}(\pi) = D_{j,c}(\pi)$ on inactive prefixes. Side 1 stores for each $(q_{1,\mathrm{bkt}}, q'_{1,1}, q_2, \dots, q_{j-1})$ the Walsh transform of that slice of $\tilde g_c$ over $(P_{j,c}, R_{j,c})$ (shared across slots $s$) and lists entries at $(A_{j,c}(\pi)^\top \beta_j, \beta_j)$ ($\beta_j \in \mathbb F_2^{R_{j,c}}$). On active prefixes, client coefficient $2^{-|R_{j,c}|}\chi_{\beta_j}(z^{(j-1)}|_{R_{j,c}} + A_{j,c}(\pi) z^{(j-1)}|_{P_{j,c}})$ returns the sum over $q_j \in \mathbb F_2^{P_{j,c}}$ of $\tilde g_c$ at $(q_{1,\mathrm{bkt}}, q'_{1,1}, q_2, \dots, q_j)$ and suffix $z^{(j-1)}|_{R_{j,c}} + A_{j,c}(\pi)(q_j + z^{(j-1)}|_{P_{j,c}})$ (at $j = 2$, $q_2 = (q_{2,g}, q_{2,\mathrm{top}})$ gives both the physical in-bucket coordinate $q_{2,g}$ and $R_{1,\mathrm{top},c}$). Zero tag $u_j = 0$ cancels the incoming term; nonzero $u_j \ne 0$ leaves $z^{(j)} = x_j + y \mathbf 1_{S_j}$ with $x_j = x_{j-1}|_{R_{j,c}} + D_{j,c}(\pi) u_j$ and $S_j = \{i \in S_{j-1} \cap R_{j,c} : (G_{j,c} u_j)_i = 0\}$. Inactive prefixes get coefficient zero. Signs $(-1)^{j-1}$ on Stage $j$ and $(-1)^k$ on final raw leaves cancel all intermediate sums identically across all 17 classes, leaving $g(z_*)$.

**Side 2 raw enumeration (with full-weight filter).** Side 2 stores one copy of $g_{\mathrm{emb}}$. For each class $c \in \{1, \dots, 17\}$, loop over $(q_{1,\mathrm{bkt}}, q'_{1,1})$, slot $s$, $u_1 \in \mathbb F_2^{h'} \setminus \{0\}$, and $g_1 \in \mathbb F_2^{k_c}$. For $c \ge 2$, apply the exact public full-weight filter $|Z'_c(q_{1,\mathrm{bkt}}, g_1) + R'(q'_{1,1} + u_1)| > (1 + \theta_{k,c-1}) d'$ and skip failing tuples (every active class-$c$ target has $q'_{1,1} + u_1^* = M'_c(q_{1,\mathrm{bkt}}, g_1^*) + c'$, so this word equals $p'_1$ and passes). On each passing tuple, compute $x_1 = r_* + (E U_c)(q_{1,\mathrm{bkt}}, g_1) + D_1 u_1$ and $S_1 = \mathrm{zeros}(G_1 u_1)$. Enumerate every proposed block $\tilde z_{1,\mathrm{top}}$ differing from $x_1|_{R_{1,\mathrm{top},c}}$ only inside $S_1$, form $\tilde z^{(1)}_{P_{2,c}} = (g_1, \tilde z_{1,\mathrm{top}})$, loop over $u_2 \in \mathbb F_2^\ell \setminus \{0\}$, set $q_2 = (q_{2,g}, q_{2,\mathrm{top}}) = \tilde z^{(1)}_{P_{2,c}} + u_2$, and compute $x_2, S_2$ via $D_{2,c}(q_{1,\mathrm{bkt}}, q'_{1,1}, s)$. For $j = 3, \dots, k$, enumerate every proposed block $\tilde z_j$ differing from $x_{j-1}|_{P_{j,c}}$ only inside $S_{j-1}$, loop over $u_j \ne 0$, set $q_j = \tilde z_j + u_j$, and compute $x_j, S_j$ via $D_{j,c}(\pi)$. At leaf $k$, enumerate every tail $s_{\mathrm{tail}}$ differing from $x_k$ only inside $S_k$, emitting $g_{\mathrm{emb}}$ at physical address $\big(Z'_c(q_{1,\mathrm{bkt}}, q_{2,g}) + R' q'_{1,1},\; (q_{2,\mathrm{top}}, q_3, \dots, q_k, s_{\mathrm{tail}})\big)$ (keeping repetitions). The client selects only the unique branch matching each active slot's true $(g_1^*, u_1^*)$ and true $y$ on every guessed subset.

**Privacy.** Given $y$, $A_1$ is uniform by fresh $D_1, E$. By induction on $j = 2, \dots, k$, given $y$, target, and earlier levels, every $A_{j,c}(\pi)$ (active or inactive) is independent uniform via fresh $D_{j,c}(\pi)$ with no activity flags. Side 2's list depends only on $(E, r_*, D_1, \{D_{j,c}(\pi)\})$ and the public filter; since $r_*$ is uniform given $E$, both ordered lists are target-independent.

**List lengths and greedy construction of $(G_1, \{G_{j,c}\})$.** Side 1 emits $2^{b - \ell}$ at Stage 1 plus $S_{\mathrm{slot},c} 2^{(D'-k_c)+h'+(j-2)\ell} \cdot 2^{b-j\ell+k_c} = S_{\mathrm{slot},c} 2^{b-\ell}$ per class and stage $j \ge 2$, totaling $\operatorname{poly}(h) 2^{(1 - e) h}$ (exponent $1 - e$). On Side 2, for each class $c$ and fixed $u_1 \ne 0$, $(q_{1,\mathrm{bkt}}, g_1, q'_{1,1}) \mapsto Z'_c(q_{1,\mathrm{bkt}}, g_1) + R'(q'_{1,1} + u_1)$ is a bijection onto $\mathbb F_2^{2d'}$, so the passing count $N_{\mathrm{pass},c} = \sum_{w > (1 + \theta_{k,c-1}) d'} \binom{2d'}{w} \le 2^{2d' H((1 + \theta_{k,c-1})/2)}$ ($N_{\mathrm{pass},1} = 2^{2d'}$) is independent of $u_1$ and factors out:
$$
L_{\mathrm{raw},c} = S_{\mathrm{slot},c}\, N_{\mathrm{pass},c} \sum_{u_1, \dots, u_k \ne 0} 2^{|R_{1,\mathrm{top},c} \cap S_1| + \sum_{j=3}^k |P_{j,c} \cap S_{j-1}| + |R_{k,c} \cap S_k|}.
$$
Under uniform rows of $G_1, G_{j,c}$, coordinates survive $i$ tests independently with probability $2^{-i}$, giving mean
$$
\mu_c = \mathbb E[L_{\mathrm{raw},c}] \le S_{\mathrm{slot},c}\, N_{\mathrm{pass},c}\, 2^{h' + (k-1)\ell} (3/2)^{\ell - k_c} \left(\prod_{j=3}^k (1 + 2^{-(j-1)})^\ell\right) (1 + 2^{-k})^{b - k\ell + k_c}.
$$
Form $\Phi = \sum_{c=1}^{17} L_{\mathrm{raw},c} / \mu_c$ ($\mathbb E[\Phi] = 17$). Greedily fix rows of $G_1$ one by one, then for each $c$ fix rows of $G_{2,c}, \dots, G_{k,c}$, minimizing the exact conditional expectation of $\Phi$. Distinct rows act on distinct coordinates of $R_1$, so every tuple's conditional expectation factors across coordinates (an alive coordinate facing $t$ remaining unfixed tests contributes $1 + 2^{-t}$; an eliminated coordinate contributes $1$). With exact $\operatorname{poly}(h)$-bit rationals (or exact dyadics after clearing the 17 denominators $\mu_c$; once $G_1$ is fixed, each $G_{j,c}$ minimizes the dyadic $L_{\mathrm{raw},c}$ alone), checking $2^\ell$ candidate rows against $2^{h' + (k-1)\ell}$ tuples takes $2^{(k + 1/2)\ell + o(h)} \le 2^{h + o(h)}$ bit operations since $(k + 1/2)e < 0.76$. At termination $\Phi \le 17$, so $L_{\mathrm{raw},c} \le 17 \mu_c$ for all $c = 1, \dots, 17$.

Put $c_j = \log(1 + 2^{-j})$, $\gamma_k = \frac{1}{2}\log\!\big(\frac{3/2}{1 + 2^{-k}}\big)$, $\sigma_{k,c} = (1 - H((1 + \theta_{k,c-1})/2)) + \gamma_k \rho_{k,c}$ ($1 \le c \le 16$), and $\sigma_{k,17} = 1 - H((1 + \theta_{k,16})/2)$. Then Side 2's combined exponent is at most $B_k(e) = C_k + D_k^{\mathrm{rate}} e$, where the exact tables below satisfy $\rho_{k,c} < 1 - H(\theta_{k,c})$, $C_k > c_k$, and $D_k^{\mathrm{rate}} > k + \frac{1}{2} + \sum_{j=1}^{k-1} c_j - k c_k - \min_{1 \le c \le 17} \sigma_{k,c}$ (including fallbacks).

**Stage-1 rate table (`k C_k D_k^rate`):**
```
3 0.169925003 3.814583065
4 0.087462843 5.136688664
5 0.044394121 6.348452219
```

**Stage-1 inner classes (`c=1..16`, pairs `theta_{k,c} rho_{k,c}`):**

$k = 3$:
```
0.147001 0.397713  0.178904 0.322324  0.196141 0.285855  0.207608 0.263112
0.216218 0.246796  0.223264 0.233915  0.229435 0.222972  0.235165 0.213091
0.240778 0.203666  0.246572 0.194198  0.252884 0.18418   0.260177 0.172984
0.269201 0.159682  0.281382 0.14267   0.299972 0.118741  0.334987 0.080057
```

$k = 4$:
```
0.161161 0.362918  0.195446 0.287271  0.213739 0.251428  0.225783 0.22941
0.234745 0.213806  0.242018 0.201617  0.248337 0.191366  0.254159 0.182194
0.25982  0.173523  0.265617 0.164893  0.27188  0.155848  0.279053 0.14584
0.287846 0.134075  0.299585 0.119214  0.31727  0.09861   0.350024 0.065908
```

$k = 5$:
```
0.167844 0.347249  0.203204 0.271708  0.221955 0.236276  0.234239 0.21467
0.243341 0.199445  0.250697 0.187617  0.257065 0.177712  0.262911 0.16889
0.268574 0.160587  0.274353 0.152356  0.280573 0.143767  0.287668 0.134308
0.296327 0.123243  0.307833 0.109341  0.325065 0.090193  0.356744 0.06005
```

---

## 6A. Hidden telescoping paths

Put switch points $e_1 = 0.03554218$, $e_2 = 0.06237184$, and upper endpoint $e_{\mathrm{hi}} = 0.215$. For any $e_{\mathrm{start}} \in [0, e_{\mathrm{hi}})$, build a Section 2 path from the side-1 raw endpoint to the side-2 full raw endpoint using Section 6 splits on the active intervals of $[e_{\mathrm{start}}, e_{\mathrm{hi}}]$ cut by $e_1, e_2$: $k = 5$ on $[e_{\mathrm{start}}, e_1]$ if $e_{\mathrm{start}} < e_1$; $k = 4$ on $[\max(e_{\mathrm{start}}, e_1), e_2]$ if $e_{\mathrm{start}} < e_2$; $k = 3$ on $[\max(e_{\mathrm{start}}, e_2), e_{\mathrm{hi}}]$. Subdivide each active interval into $K = 10^{20}$ equal parts, placing independent splits at all positive subdivision points (retaining both depths at any switch strictly above $e_{\mathrm{start}}$). Since $B_3(e_{\mathrm{hi}}) < 0.991 < 1$, price the final piece at $(0.785, 1)$. The initial piece uses the side-1 raw rate ($1$ if $e_{\mathrm{start}} = 0$, or $1 - e_{\mathrm{start}}$) and the first positive split's second rate; at a switch, the larger second rate pays for both lists. All slopes are $< 7$ and interval lengths $< 1$, so adjacent-list changes are at most $10/K$ per coordinate. Path length is at most $3K + 4$, independent of $h$.

---

## 6B. Root weight classes and cyclic-block common embedding

At the root set $m = l + 7$, $A_* = 0.7742747 < \alpha = 0.774275$, $z = 1 - A_* = 0.2257253$, $d = \lfloor zm/2 \rfloor$, $N = m - 2d$, $D = h_0$. Apply Section 4 with the embedding below and replace its correction stage by Sections 6B–6D. Put $\mathcal G_a = \{p' \in \mathbb F_2^{2d} : T_a(p' + a) = 0\}$. Classify each nonzero-tag correction $p' + R u$ ($p' \in \mathcal G_{a_*}$) by $|p'|$ using the 12 root rows below (columns: `class`, $\theta$, $\rho$, $p_c/q_c$, $e_*$, $\nu$, $e_T$, $e_D$, $t$, $v$, $\lambda$, $\eta$, $q_{\mathrm{val}}$): `light` takes $|p'| \le (1 + \theta_0) d$, `mid1`–`mid10` take $(1 + \theta_-) d < |p'| \le (1 + \theta) d$, and `heavy` takes $|p'| > (1 + \theta_{10}) d$.

```
light 0.206566 0.2651297 1/1   0.0       0.1100357 0.0       0.0       0.1919323 2.598830783 0.465877745 0.211877036 0.699383755
mid1  0.209665 0.259155  6/23  0.0620025 0.107556  0.0458309 0.0458279 0.1800663 2.649106332 0.46693086  0.211171568 0.691301272
mid2  0.21055  0.2574642 8/31  0.063891  0.1068542 0.047406  0.047403  0.1782322 2.65717372  0.467098705 0.211054696 0.69006061
mid3  0.210796 0.2569954 8/31  0.0644356 0.1066597 0.04781   0.047807  0.177761  2.659260019 0.467142039 0.211024299 0.689742251
mid4  0.21105  0.256512  9/35  0.0645874 0.0898508 0.0645874 0.0479792 0.1578633 2.752823352 0.469061679 0.209592764 0.676445037
mid5  0.211562 0.2555391 10/39 0.0647444 0.0894541 0.0647444 0.0481432 0.1576737 2.753770658 0.469080857 0.209577597 0.676319747
mid6  0.21253  0.253706  11/43 0.0650613 0.0886508 0.0650613 0.0484177 0.1572907 2.755687487 0.469119643 0.209546856 0.67606674
mid7  0.214303 0.2503693 11/43 0.0656627 0.0871121 0.0656627 0.0488652 0.156563  2.7593427   0.469193536 0.209488017 0.675586337
mid8  0.218769 0.2420836 9/37  0.0667715 0.084229  0.0667715 0.0505297 0.1552188 2.766138152 0.46933076  0.209378228 0.674700014
mid9  0.229855 0.2222385 9/40  0.0696067 0.0765727 0.0696067 0.0539451 0.1517647 2.783874071 0.469687531 0.209088339 0.672428918
mid10 0.2669   0.1630159 1/6   0.0769061 0.054837  0.0769061 0.0640884 0.1427482 2.832133268 0.470648308 0.208275889 0.666545035
heavy 0.5      0.0       0/1   0.1040255 0.0       0.1040255 0.0       0.1162648 2.993598813 0.473748656 0.205315152 0.649658224
```

**Cyclic overlapping blocks.** For each middle class with $\beta_c = p_c/q_c$, partition $[2d]$ in order into $q_c$ consecutive pieces $B_0, \dots, B_{q_c-1}$ as equal as possible (longer first, sizes $\lfloor 2d/q_c \rfloor$ or $\lceil 2d/q_c \rceil$). Set $I_s = \bigcup_{r=0}^{p_c-1} B_{(s+r) \bmod q_c}$ ($0 \le s < q_c$). Every coordinate lies outside exactly $q_c - p_c$ layouts, so $\sum_{s=0}^{q_c-1} |p' \setminus I_s| = (q_c - p_c)|p'|$ for every $d \ge 1$. Hence $|p'| > (1 + \theta_-) d$ guarantees a lex-first layout $s$ with $|p' \setminus I_s| > (1 - \beta_c)(1 + \theta_-) d$; assign $p'$ there. Since $q_c \le 43$, $|I_s| = 2\beta_c d + O(1)$ and $|[2d] \setminus I_s| = 2(1 - \beta_c) d + O(1)$. Together with 1 unrestricted light layout, there are $M_{\mathrm{tot}} = 1 + (23 + 31 + 31 + 35 + 39 + 43 + 43 + 37 + 40 + 6) = 329$ bucket layouts; heavy uses ordinary slices.

**Common embedding.** Keep slab labels $a$ satisfying $|a \cap I_s| \ge (\beta_c - 0.0005) d$ in all 328 middle cyclic layouts simultaneously. Under uniform $a$, $|a \cap I_s|$ has mean $|I_s|/2 = \beta_c d + O(1)$ and variance $\le d/2$, so Chebyshev gives failure probability $O(1/d)$ per layout; summing over 328 layouts and intersecting with the slab leaves $\ge 2^{2d}/8$ labels for large $d$. For each bucket layout with $(\theta, \rho, \beta_c)$, set $k = \lfloor \rho h \rfloor$, $S_a = \{p' \in \mathcal G_a : |p'| \le (1 + \theta) d\}$, $B = \sum_{j=0}^{\lfloor \theta d \rfloor + \tau} \binom{d + \tau}{j}$; $\rho < 1 - H(\theta)$ yields $|S_a| \le B$ and $B 2^k \le 2^D$ eventually. Greedily build $k$-dimensional $V \subseteq \mathbb F_2^{I}$ maximizing label survival with $T_a$ injective on $V$. Since $T_a$ checks every one of $a$, $\operatorname{rank}(T_a|_I) \ge (\beta_c - 0.0005) d$ (and $h$ on light), strictly exceeding $\rho d$ on every row, so summing column losses over all 329 layouts leaves $\ge 2^{2d}/16$ labels eventually.

Build one common $R \in \mathbb F_2^{2d \times h}$ across all 329 layouts with $C_{\mathrm{pen}} = 16384 = 2^{14}$. In each layout, after $j$ columns $R_j$, maintain the representation count $L_j(x) = |\{(s, u, \alpha) \in S_a \times V \times \mathbb F_2^j : s + u + R_j \alpha = x\}|$ (initially $L_0 \le 1$ by injectivity). Put $P(l) = \sum_{i=0}^{2d+1} \binom{l}{i} C_{\mathrm{pen}}^{-i}$ and $Z_* = \mathbb E_x[P(L_j(x)) - 1]$. Initially $Z_* \le 2^{-h}/C_{\mathrm{pen}}$ by $B 2^k \le 2^D$. Adding column $v'$ updates counts to $L_j(x) + L_j(x + v')$, so Vandermonde gives $P(l + l') \le P(l) P(l')$, independence gives $\mathbb E_{v'}[Z_*'] \le (1 + Z_*)^2 - 1$, and concavity of $s/(1+s)$ bounds the expected new fraction by $2 Z_*/(1 + Z_*)$. Let $F_j$ average over surviving labels the sum of $Z_*/(1 + Z_*)$ over all 329 layouts, and let $s_j$ be the fraction with $\operatorname{rank}(T_a R_j) = j$. Greedily maximizing $s_j \prod_{i=j}^{h-1}(1 - 2^{i - h}) - 2^{h - j + 1} F_j$ (rounding each term of $F_j$ upwards to $2^{-2h - 24}$) starts at $\ge 1/4 - 658/16384 > 0.2098$, loses $< 10^{-4}$ in rounding, and finishes $> 1/8$. Hence at least fraction $1/8$ of surviving labels ($\ge 2^{2d}/128$ total, fitting $m = l + 7$) have $T_a R$ invertible and $Z_* < 1$ in all 329 layouts, giving $P(L_h(x)) \le 2^{2d+1}$ and thus $L_h(x) \le 2 C_{\mathrm{pen}}(2d + 1) = 32768(2d + 1) =: S_{\mathrm{root}}$ via the degree-$(2d+1)$ term and $\binom{l}{i} \ge (l/i)^i$. Since $\operatorname{rank}(R) = h$, $L_h(x) = |V \cap \operatorname{im}(R)| \cdot |S_a \cap (x + V + \operatorname{im}(R))|$; with $a \in S_a$, this gives $|V \cap \operatorname{im}(R)| \le S_{\mathrm{root}}$. Replace each $V$ by a complement of $V \cap \operatorname{im}(R)$ inside $V$, reducing each layout's retained dimension $k$ by only $O(\log d)$ while preserving $S_{\mathrm{root}}$. Complete $R$ to a complement $Z'$ whose last $k$ columns are the retained $V$ basis, and fix a base basis $[Z \mid R]$. Writing $Z' = Z U + R J$ ($U$ invertible) gives old coordinates $(U q'_0, q'_1 + J q'_0)$, side-1 seed $(r_*, E U)$, $M' = M U + J$, unchanged $c, u, S_0, Y$, $z_* = u + M' q'_0 + c$, and $p' = Z' q'_0 + R(z_* + u)$. Fixing the first $D - k$ bits of $q'_0$ gives buckets of cap $S_{\mathrm{root}}$. Setup costs $2^{6d + o(d)}$ bit operations; any small-$l$ failure triggers Section 4's public fallback.

---

## 6C. Lifting a folded suffix read through a hidden bucket position

For every layout, bucket index $b_{\mathrm{out}} \in \mathbb F_2^{D-k}$, and nonzero $u$, use $S_{\mathrm{root}}$ slots. Assign active corrections in lex order of bucket position $g \in \mathbb F_2^k$; unused slots take dummy $(g, z_*) = (0, 0)$ with zero coefficients and identical randomization and lists. All 329 bucket layouts and heavy run on every query. One slot needs $e_{z_*} \otimes e_g \otimes e_{x(g) + Y}$, where $x(q) = r_* + E U(b_{\mathrm{out}}, q) = x_0 + E_0 q$ is local to side 1.

**Public matrices $(P, H)$.** For each bucket layout with retained dimension $k = \rho h - O(\log d)$ and class rate $\nu$, set $r = \lfloor \nu h \rfloor$ and greedily build $k \times r$ binary $P, H$ (prefixes $P_j, H_j$) row-pair by row-pair so that: (i) every $v \in \mathbb F_2^r \setminus \{0\}$ has some row $s$ with $(Pv)_s = 0, (Hv)_s = 1$; and (ii) for $1 \le j \le r$, $W_j := \sum_{v \in \mathbb F_2^j \setminus \{0\}} 2^{k - |P_j v|} \le 2(r + 1) 2^j (3/2)^k$. Minimize the exact conditional mean of $Z_0 + \sum_{j=1}^r W_j / (2(r+1) 2^j (3/2)^k)$, where violation count $Z_0$ has mean $(2^r - 1)(3/4)^k$. Since $0 < \nu < 0.4150374\,\rho$ and $0.4150374 < \log(4/3)$, the initial mean is below $1$ for large $h$ (adding small-$h$ failure to fallback), taking $2^{3r}\operatorname{poly}(k+1)$ operations per layout.

**Affine bucket lift.** Draw fresh uniform $y \in \mathbb F_2^k$, $B \in \mathbb F_2^{N \times r}$, and set $i = g + y$, $L = H + \operatorname{diag}(y) P$, $C = B + E_0 L$. Side 1 uses $(i, B)$; side 2 uses $(y, C)$. By (i), every prefix $L_j$ has full column rank $j$. Put $F_{j,\beta} := \sum_{v \in \mathbb F_2^j} \chi_\beta(x(g + L_j v) + B_j v) e_{g + L_j v}$ ($0 \le j \le r$). The top piece $F_{r,\beta}$ and differences $F_{j-1,\beta} - F_{j,\beta}$ ($1 \le j \le r$) sum to $F_{0,\beta} = \chi_\beta(x(g)) e_g$.
- **Side 1** (pairs $(q, w)$ denoting $\chi_\beta(w) e_q$, coefficients independent of $\beta$): for $F_{r,\beta}$, list $(q, x(q))$ for all $q \in \mathbb F_2^k$ (selecting $q = g$ for $v = 0$) plus $(q, x(q) + B_r v)$ for $v \ne 0$ and $q = i + H_r v + b$ with $\operatorname{supp}(b) \subseteq \{s : (P_r v)_s = 0\}$ (selecting $q = g + L_r v$). For difference $j$, list only $v \in \mathbb F_2^j$ with last bit $1$ and negative sign. Extra lengths are $\le W_j$.
- **Side 2** (bucket Walsh rows $\chi_\gamma$): since $x(g + L_j v) + B_j v = x(g) + C_j v$, Walsh inversion gives $F_{j,\beta} = 2^{j-k}\chi_\beta(x(g))\sum_{L_j^\top \gamma = C_j^\top \beta} \chi_\gamma(g) \chi_\gamma$ (exact size $2^{k - j}$ via echelon form); differences concatenate $j - 1$ and $j$ (size $3 \cdot 2^{k - j}$).

**Combining coordinates.** For each bucket piece $H_\beta$, take a fresh Section 6A hidden path for $e_{z_*}$ and choose a Section 3 suffix degree per hidden piece $J'$. Writing Section 3's side-1 frequency multiplier as $\chi_\beta(w) P_\beta$ ($P_\beta$ independent of $w$) and side-2 residual as $E_\beta = \chi_\beta(Y) - P_\beta$, query on side 1 the product of $J'$'s hidden side-1 list, raw bucket $q$, and Section 3's side-1 list at $w$, and on side 2 for each exceptional $\beta$ the product of $J'$'s hidden side-2 list, the bucket Walsh rows of $H_\beta$ at $\beta$, and $\chi_\beta$ (coefficient factor $2^{-N} E_\beta$). Summing supplies $2^{-N}\sum_\beta J' \otimes H_\beta \otimes \chi_\beta(P_\beta + E_\beta)$, giving $e_{z_*} \otimes e_g \otimes e_{x(g) + Y}$. Given parent coins, $(i, B)$ and $(y, C)$ are separately uniform and all slot/hidden coins are fresh, preserving exact one-server privacy.

---

## 6D. Restricted endpoints, root costs, and exact rational certificate

Orient Section 6 paths with projections on side 1 and raw reads on side 2. For `heavy`, use Section 4 in $[Z \mid R]$ with one slot per $(q_0, u)$ ($u \ne 0$), privately zeroing non-heavy words. For each root row, run Section 6A's path starting at $e_T$ on the top/heavy piece and at $e_D$ on every difference $j = 1, \dots, r$.

**Public filters on initial raw first endpoints.** In every non-light row (preceding cutoff $\theta_-$, block fraction $\beta_c = p_c/q_c$), restrict the raw first endpoint $A_0$ as follows: (1) for `heavy` and the $v = 0$ term of a middle top, keep only $z' \in \mathbb F_2^h$ with whole weight $|Z' q'_0(q) + R(z' + u)| > (1 + \theta_-) d$; (2) for the $v \ne 0$ terms of a middle top and for all middle differences $j = 1, \dots, r$, keep only $z'$ with outside-block weight $|(Z' q'_0(q) + R(z' + u)) \setminus I| > (1 - \beta_c)(1 + \theta_-) d$. Because $V \subseteq \mathbb F_2^I$, coordinates outside $I$ depend only on $(b_{\mathrm{out}}, z', u)$ and are invariant across all bucket positions $q$ and all shifts $L_j v$. Thus every real target passes in both top and differences, dummy slots carry zero coefficients, and correctness and privacy are preserved.

Every non-light row has $0 < e_* < 2 - 2 H((1 + \theta_-)/2)$. By bijectivity of $(q'_0, z') \mapsto Z' q'_0 + R(z' + u)$ for fixed $u$, the whole-weight list summed across buckets has size $\le 2^{D + (1 - e_*) h + o(h)}$, and the outside-block list has size $\le 2^{D - k + (1 - (1 - \beta_c) e_*) h + o(h)}$ (constant per bucket across $q$). On a middle top, $v = 0$ costs $\le 2^{D + (1 - e_*) h + o(h)}$ and $v \ne 0$ multiplies the outside-block list by $W_r \le 2^{(1 - 0.4150374\,\rho + \nu) h + o(h)}$, costing $\le 2^{D + (1 - (1 - \beta_c) e_* - (0.4150374\,\rho - \nu)) h + o(h)}$; both fit $2^{D + (1 - e_T) h + o(h)}$ since $e_T \le \min(e_*, (1 - \beta_c) e_* + 0.4150374\,\rho - \nu)$. On middle difference $j$, multiplying by $W_j$ gives $\le 2^{D + ((1 - e_D) - 0.4150374\,\rho + j/h) h + o(h)}$ since $e_D \le (1 - \beta_c) e_*$. Light ($e_T = e_D = 0$) and heavy ($e_T = e_*$) follow directly; $S_{\mathrm{root}}$ is $2^{o(h)}$.

**Effective rates and verification.** Factor out $2^D$ at fixed $u$. Unadjusted path pairs are $(a, b) = (1 - e, B_k(e))$ plus final $(0.785, 1)$ (with $+10/K$ per coordinate). Adjust heavy unchanged; for bucket pieces adjust top to $(a, b - \nu)$ and difference $j$ to $(a - 0.4150374\,\rho + j/h, b - j/h)$. Use each root row's $(t, v, \lambda, \eta)$ for both its top/heavy and difference pieces in (4) with budgets $a_{\mathrm{bud}} = b_{\mathrm{bud}} = A_*$. Since $0 < t < 1$, $a' + t b'$ on difference $j$ increases with $j/h \in [0, \nu]$, so $j/h = \nu$ upper-bounds all $1 \le j \le r$.

All table decimals are exact rationals. Verify the finite checks:
1. $0.4150374 < 1 - \log(3/2)$ (gap $> 9.9 \times 10^{-8}$).
2. Stage-1 tables ($k \in \{3, 4, 5\}$): $0 < \theta_{k,1} < \dots < \theta_{k,16} < 1/2$, $0 < \rho_{k,c} < 1 - H(\theta_{k,c})$ ($1 \le c \le 16$), $C_k > \log(1 + 2^{-k})$, and $D_k^{\mathrm{rate}} > k + \frac{1}{2} + \sum_{j=1}^{k-1}\log(1 + 2^{-j}) - k\log(1 + 2^{-k}) - \sigma_{k,c}$ ($1 \le c \le 17$).
3. Root table (12 rows): $\theta_0 < \dots < \theta_{10} < 1/2$; on bucket rows $0 < \rho < 1 - H(\theta)$ and $0 < \nu < 0.4150374\,\rho$; on middle rows $\rho < \beta_c - 0.0005$, $0 < e_T \le \min(e_*, (1 - \beta_c)e_* + 0.4150374\,\rho - \nu)$, $0 < e_D \le (1 - \beta_c)e_*$; on non-light rows $0 < e_* < 2 - 2 H((1 + \theta_-)/2)$; on all rows $0 < t < 1$, $0 < v < 4$, $0 < \lambda, \eta < 1/2$, and $q_{\mathrm{val}} - Q(t, v, \lambda, \eta) > 10^{-9}$ (min gap $> 1.00 \times 10^{-8}$).
4. For every root row and every active segment endpoint of its top/heavy path (and difference path at $j/h = \nu$ on bucket rows)—including both depths at active switches $e_1, e_2$ and final $(0.785, 1)$—form $(a', b')$ before $+10/K$ and verify, with $\psi = a' + t b' + 100/K$,
$$
(1 + t) A_* - z(1 + t + \psi/2) - (1 - z) q_{\mathrm{val}} > 10^{-6}. \tag{5}
$$
Affineness extends (5) across every segment. To certify every transcendental check in exact integer intervals, reduce $\ln$ arguments by powers of $2$ to $u \in [1, 2]$, set $w = (u - 1)/(u + 1)$, and enclose $\ln u$ by $2\sum_{j=0}^{59} w^{2j+1}/(2j+1)$ with upper remainder $2 w^{121}/(121(1 - w^2))$ (dividing by $\ln 2$ for $\log u$); for $\exp(x)$ use reciprocals when $x < 0$ and degree-100 Taylor with upper remainder $2 x^{101}/101!$ for $0 \le x \le 8$. Outward rounding to $10^{-30}$ certifies all checks and all 101 comparisons in (5) with minimum surplus $> 1.496 \times 10^{-6}$ (`mid8` top start $e_T = 0.0667715$, $k = 3$). Fixing one common root matrix $G$ across all polynomially many groups via Section 5 gives worst-case list lengths $2^{A_* m + o(m)}$ on both servers.

---

## 7. Uniform bit-operation and storage accounting

All counts (12 root classes, 329 bucket layouts, 17 Stage-1 classes per $k \in \{3, 4, 5\}$), denominators ($q_c \le 43$), depths ($k \le 5$), and $K = 10^{20}$ are constant. Small-$n$ fallbacks and subexponential factors are uniform; every indexing, elimination, arithmetic, and transient memory step is charged at polynomial bit cost per item. Addresses take $O(m + 1)$ bits; the client rebuilds public parameters uniformly from $n$ with no advice.

**Storage $S(n) = O(n)$ (and combined).** Each Section 6 split stores $O(2^h)$ entries per side across its 17 Stage-1 classes (shared across $S_{\mathrm{slot},c}$ slots) and stages $j \le k$; all paths have constant length, giving $O(2^h)$ hidden entries per side. Suffix dictionaries take $O(K 2^N) = O(2^N)$ entries per side. Each of the 329 root bucket layouts stores hidden and suffix dictionaries tensored with raw bucket entries on side 1 and bucket Walsh entries on side 2 (shared across all slots and difference lengths $j \le r$, since all differences share one starting point $e_D$), costing $O(2^{D - k} 2^{k + h + N}) = O(2^m) = O(2^l)$ $\mathbb F_3$-values (2 bits each). Heavy slices, outer Walsh transform, and fallbacks fit the same bound. Flat packing needs $O(\log m)$ metadata, so $|D'_1|, |D'_2|$, and $|D'_1| + |D'_2|$ are $O(n)$ bits.

**Preprocessing $P(n) = O(n^2)$.** $\mathbb F_3$-FWHT butterflies, bucket masking/inversion, basis changes, permutations, padding, and packing take $2^m \operatorname{poly}(m)$ bit operations. Root common embedding over 329 layouts takes $2^{6d + o(m)} = 2^{3zm + o(m)}$; per-layout Section 6C matrices $(P, H)$ take $329 \cdot 2^{3r}\operatorname{poly}(k+1) \le 2^{0.34 h + o(h)}$. Section 6 Stage-1 common embedding on $\ell \le 0.215 h$ takes $2^{6d' + o(h)} \le 2^{0.65 h + o(h)}$, and greedy $(G_1, \{G_{j,c}\})$ takes $2^{(k + 1/2)\ell + o(h)} \le 2^{h + o(h)}$. Root $G$ and 16-block covers take $2^{2h + o(m)} + 2^{3\lceil N/16 \rceil + o(m)}$. Charging all public setup to both servers gives $P(n) = O(n \operatorname{polylog} n + n^{0.68}) \le O(n^2)$.

**Client work $L(n) = O(n^\alpha)$.** Client public setup takes $2^{\max(3z, 3/16) m + o(m)} = 2^{0.678 m + o(m)}$. Per Section 6 split, prefix masks number $\le 17 S_{\mathrm{in}} k 2^b = 2^{h + o(h)}$; on side 2, outer Stage-1 filter tests number $\le 17 S_{\mathrm{in}} 2^{\ell + h'} = 2^{1.5\ell + o(h)} \le 2^{0.33 h + o(h)}$ and every passing tuple extends with $\operatorname{poly}(h)$ work per leaf ($B_k(e) \le 1$), giving crude bound $2^{4h + o(h)}$ per hidden path. Across $2^{2d + o(m)}$ root keys (including $S_{\mathrm{root}}$ slots and bucket prefixes), child generation and raw root filter scans take $\le 2^{2d + 4h + o(m)} = 2^{3zm + o(m)} = 2^{0.678 m + o(m)} \ll 2^{A_* m}$. Suffix enumeration (direct on side 1; exceptional frequencies then nonempty full-rank $L_j^\top \gamma = C_j^\top \beta$ on side 2, skipping empty hidden lists), message encoding, and $\mathbb F_3$ dot products take $\operatorname{poly}(m)$ per address, yielding $L(n) \le 2^{A_* m + o(m)}$.

**Probes $T(n)$, communication $C(n)$, and server work $U(n)$ (all $O(n^\alpha)$).** Each address and two-bit reply uses $O(m + 1)$ bits. Each server parses its list once, performs 2 bit probes per entry (counting repetitions), and spends $\operatorname{poly}(m)$ bit operations per entry on decoding, addressing, memory access, and reply assembly, giving $T, C, U \le 2^{A_* m + o(m)}$. Since $m = \lceil \log n \rceil + 7$ and $A_* = 0.7742747 < 30971/40000 = \alpha$, the gap $3 \times 10^{-7}$ absorbs all constants and $2^{o(m)}$ factors for large $n$ (small $n$ are bounded constants), jointly proving all six bounds with indices $\alpha, 1, \alpha, 2, \alpha, \alpha$ in order $T, S, C, P, U, L$.
