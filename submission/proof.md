# Two-server PIR with Stage-1 bucketed successive projections and Hoeffding-tightened cyclic-block affine bucket reads

## 1. Result

Put $\alpha = 3871359/5000000 = 0.7742718$ exactly. We give a uniform, single-round, stateless-client two-server PIR-with-preprocessing protocol for every static $n$-bit database ($n \ge 2$) and every index $i \in [n]$. Correctness is perfect ($\Pr = 1$ on every randomness branch) and the complete view of either noncolluding server is perfectly private without computational assumptions, private hints, or prior query state. Joint worst-case bounds for one uniform protocol and parameter tuple are
$$
T(n),\, C(n),\, U(n),\, L(n) = O(n^\alpha)\ \text{each},\qquad S(n) = O(n)\ \text{(also combined)},\qquad P(n) = O(n^2).
$$
Constants are enormous; we make no constant-probe claim (`constant_probe_bound = null`).

Building on Henzinger–Ragavan (EUROCRYPT 2026), `7d6771fa`, `9afbbf2b` (`0.774344`), `d17641d6` (`0.774332`), `baf66ff4` (`0.774316`), `a574d9c8` (`0.7743152`), `fa3b671d` (`0.7743150`), `9b6fd716` (`0.774276`), `2e08ea5e` (`0.7742752`), `36710c47` (`0.774273`), `8b97ed0b` (`0.7742725`), and `ca04d285` (`0.7742722`), we refine `9b6fd716`'s **Stage-1 weight-class bucketed successive projections** from 12 to **416 shared bucketed classes** (+1 heavy = 417 total, $C_{\mathrm{in}} = 2^{14} = 16384$, $S_{\mathrm{in}} = 32768(2d'+1)$) and refine the Hoeffding-tightened root cyclic-block partition to 24 classes (22 middle, 12675 layout entries across 11703 distinct coordinate subsets, $q_c \le 1711$, $C_{\mathrm{pen}} = 2^{19} = 524288$, $S_{\mathrm{root}} = 1048576(2d+1)$, margin $0.0000005$), lowering the proved exponent to $3871359/5000000 = 0.7742718$ at $S(n) = O(n)$. All global, 416 Stage-1 classes, 1251 Stage-1 rate bounds, 24 root rows, and 209 active endpoint inequalities are certified inline in pure-integer outward-rounded interval arithmetic at internal scale $10^{35}$.

Vectors/matrices use $\mathbb F_2$; database rows, Walsh entries, and coefficients use $\mathbb F_3 = \{0, 1, 2\}$ (two bits each, $2^{-1} \equiv 2$, $(-1)^b \in \{1, 2\}$). Write $\log = \log_2$, $H(p) = -p\log p - (1-p)\log(1-p)$ ($H(0)=H(1)=0$), $|x|$ for Hamming weight, zero-based addresses, lexicographic order unless noted, and fresh independent fair bits. Fix $K = 10^{20}$.

## 2. Linear reads and telescoping paths

A dictionary on $l$ bits stores fixed $\mathbb F_3$-linear forms on $\mathbb F_3^{2^l}$. Write $e_z$ for evaluation at $z \in \mathbb F_2^l$. A **linear split** writes $e_z = A + B$ identically for every coin outcome, where $A$ (side 1) and $B$ (side 2) are synthesized by client-only $\mathbb F_3$-coefficients from ordered address lists into fixed dictionaries on sides 1 and 2, each ordered list (with order and repetitions) having target-independent law. List exponent $a$ means worst-case length $\le 2^{al + o(l)}$ uniformly.

A **telescoping path** draws independent splits $A_j + B_j = e_z$ ($j = 0, \dots, J$) with $(A_0, B_0) = (e_z, 0)$ (full raw list on side 1) and $(A_J, B_J) = (0, e_z)$ (full raw list on side 2). Then $H_j = A_j - A_{j+1} = B_{j+1} - B_j$ sums to $e_z$, with local representations by concatenation and target-independent joint laws. If a second domain splits $E = P_j + F_j$ independently per piece, then $e_z \otimes E = \sum_{j=0}^{J-1} [(A_j - A_{j+1}) \otimes P_j + (B_{j+1} - B_j) \otimes F_j]$ identically on arbitrary arrays (and symmetrically with sides swapped). Servers store Cartesian tensor products of dictionaries (one $\mathbb F_3$-cell per pair), and the client reads Cartesian products of local lists while multiplying coefficients privately.

## 3. Folded suffix split

On $N$ suffix bits we split $e_{x + Y}$, where side 1 holds $x \in \mathbb F_2^N$ and side 2 holds $Y \in \mathbb F_2^N$ supported on public $S_0 \subseteq [N]$ of size $s = |S_0|$. Fix $0 < \lambda, \eta < 1/2$.

**Covering code.** Split $S_0$ in order into 16 contiguous blocks as equal as possible (longer first). On a block of length $b$, greedily pick Hamming balls of radius $k_b = \lfloor \lambda b \rfloor$ covering the most uncovered words; volume $V_b \ge \binom{b}{k_b} \ge 2^{b H(k_b/b)}/(b+1)$ covers fraction $\ge V_b/2^b$ per step by averaging, giving $O((b+1) 2^b / V_b)$ centers. Bounded $H'$ near $\lambda$ makes the floor cost $O(1)$ in the exponent, yielding product cover $\mathcal C \subseteq \mathbb F_2^{S_0}$ of size $|\mathcal C| \le \operatorname{poly}(N+1)\, 2^{(1 - H(\lambda)) s}$ and radius $\le \lfloor \lambda s \rfloor$ in $2^{3\lceil N/16 \rceil}\operatorname{poly}(N+1)$ bit ops. Side 2 picks lex-first closest $c \in \mathcal C$ to $Y$ and writes $Y = c + D$, $a = |D| \le \lfloor \lambda s \rfloor$ (zero-extended).

**Walsh buckets and interpolation.** Put $\chi_\beta(w) = (-1)^{\beta \cdot w} \in \mathbb F_3$. Side 2 stores all $\chi_\beta$ ($\beta \in \mathbb F_2^N$). Bucket weights $\{0, \dots, N\}$ into consecutive intervals $I$ from $0$ of width $W_{\mathrm{bkt}} = \max(1, \lceil N/K \rceil)$; side 1 stores $T_I(w) = 2^{-N}\sum_{\beta \in I} \chi_\beta(w)\chi_\beta$ ($\sum_I T_I(w) = e_w$ mod $3$). Dictionaries ignore $S_0, \lambda, \eta$. For $j = -1$, side 1 emits nothing and side 2 lists all $\beta$ with coefficient $2^{-N}\chi_\beta(x + Y)$. For $0 \le j \le N$, side 1 lists $T_I(x + c' + e)$ for all $I$, $c' \in \mathcal C$, $e \subseteq S_0$, $|e| \le j$. For bucket $I$ starting at $w_0$, set $b_0 = \lfloor a/2 + \eta(w_0 - N/2) - j/2 \rfloor$ ($b_0 = 0$ if $j = N$) and $p(k) = (-1)^{b_0} \sum_{r=0}^j (-2)^r \binom{k - b_0}{r}$, matching $(-1)^k$ on $k = |\beta \cap D| \in [b_0, b_0 + j]$ in $\mathbb Z$ and $\mathbb F_3$. Expanding $\binom{k - b_0}{r} = \sum_{i=0}^r \binom{-b_0}{r-i}\binom{k}{i}$ and $\binom{k}{i} = 2^{-i}\sum_{e \subseteq D,\, |e| \le i} (-1)^{|e|} \binom{a-|e|}{i-|e|} \chi_\beta(e)$ gives client coefficients on side 1 at $c' = c, e \subseteq D$ (zero elsewhere), yielding multiplier $\chi_\beta(x + c) p(k)$. Side 2 lists every exceptional $\beta$ with $k \notin [b_0, b_0 + j]$ and coefficient $2^{-N}\chi_\beta(x + c)((-1)^k - p(k))$. Lists use only local inputs and public data; enumerating exceptions by $(|\beta|, k)$ and subsets takes $\operatorname{poly}(N+1)$ time per entry.

**Chernoff bounds.** For $t, v > 0$, put $y = 2^v$, $X = y^{-t}$, $M_0 = y^\eta + y^{-\eta}$, $M_1 = y^{1-\eta} + y^{-(1-\eta)}$ ($M_1 \ge M_0 \ge 2$), $V = 1 - H(\lambda) + \log(1 + X)$, $B = \lambda \log(M_1/M_0)$. Up to $\operatorname{poly}(N+1)$ factors, side 1's count $R_s(j)$ and worst-case side 2 count $F_s(j)$ over $0 \le a \le \lfloor \lambda s \rfloor$ satisfy
$$
R_s(j) \le 2^{sV + tvj},\qquad F_s(j) \le 2^{N \log M_0 + sB - vj + 2vN/K}. \tag{1}
$$
For $j \ge 0$, $\sum_{r=0}^j \binom{s}{r} \le (1+X)^s X^{-j}$ gives $R_s(j)$ ($R_s(-1) = 0$). For $j = -1$, $F_s(-1) = 2^N \le 2^{N\log M_0 + sB + v + 2vN/K}$; for $j = N$, $F_s(N) = 0$. For $0 \le j < N$, exceptions satisfy $|2k - a - \eta(2|\beta| - N)| \ge j - 3 - 2N/K$; summing $y^{\pm(2k - a - \eta(2|\beta|-N))}$ over $\beta$ gives $2 M_1^a M_0^{N-a}$, and dividing by $y^{j - 3 - 2N/K}$ gives (1).

## 4. Outer split, common bucket embedding, and protocol interface

On $l$ bits with exponents $(b, a)$, put $m = l + 7$, $d = \lfloor zm/2 \rfloor$, $N = m - 2d$ ($0 < z < 0.49$).

**Selector.** Set $\tau = \lceil \sqrt{d} \rceil$, $r = (\tau + 1)\lceil \log(2d + 1) \rceil$, $h = d + r$, $D = h_0 = 2d - h$. For every candidate $a_* \in \mathbb F_2^{2d}$ of weight in $[d - \tau, d]$, build a rank-$h$ matrix $T_{a_*} \in \mathbb F_2^{h \times 2d}$ checking all ones of $a_*$ plus $r$ parity rows with no nonempty dependency of weight $\le \tau$ (put $0$ on columns in $\operatorname{supp}(a_*)$, set the first $r$ columns outside $\operatorname{supp}(a_*)$ to $I_r$ when $h \le 2d$, and greedily pick the remaining columns outside sums of $\le \tau - 1$ earlier columns; $< (2d+1)^\tau < 2^r$ forbidden, $2^{o(m)}$ time), completed from $|a_*| + r \le h$ to rank $h$ with independent coordinate rows outside $\operatorname{supp}(a_*)$. Then $T_{a_*}(q + a_*) = 0 \implies q = a_*$ for every candidate $q$ (2). Put $\mathcal G_a = \{p' \in \mathbb F_2^{2d} : T_a(p' + a) = 0\}$. If $d = 0$ or $h > 2d$ (bounded small $l$), use the public **full-list fallback** (raw padded arrays on both servers, full lists sent, evaluation on side 1, zero on side 2).

**4A. Fixed-population common bucket embedding lemma.** Given $(d, h, D)$, a fixed pool $\mathcal L_0$ of candidates $a \in \mathbb F_2^{2d}$, $M \ge 1$ subspaces $V_t \subseteq \mathbb F_2^{2d}$ ($\dim V_t = k_t$) on which $T_a$ is injective for all $a \in \mathcal L_0$, subsets $S_{a,t} \subseteq \mathcal G_a$ containing $a$ with $|S_{a,t}| 2^{k_t} \le 2^D$, and power-of-2 $C_{\mathrm{pen}} \ge 32 M$ with $2 M \cdot 2^{-h-20} < 10^{-3}$, one deterministically finds in $M 2^{6d + o(d)}$ bit ops a rank-$h$ $R \in \mathbb F_2^{2d \times h}$, complements $V'_t \subseteq V_t$ with $V'_t \cap \operatorname{im}(R) = \{0\}$ and $\dim V'_t \ge k_t - \lfloor \log S_{\mathrm{cap}} \rfloor$, and $\mathcal L_{\mathrm{good}} \subseteq \mathcal L_0$ with $|\mathcal L_{\mathrm{good}}| > |\mathcal L_0|/8$ such that every $a \in \mathcal L_{\mathrm{good}}$ has $T_a R$ invertible and $|S_{a,t} \cap (x + V'_t + \operatorname{im}(R))| \le S_{\mathrm{cap}} := 2 C_{\mathrm{pen}}(2d + 1)$ for all $x \in \mathbb F_2^{2d}$ and $t \le M$.

*Proof.* Build $R$ column-by-column ($j = 0, \dots, h - 1$). After $R_j$, put $\mathcal L_j = \{a \in \mathcal L_0 : \operatorname{rank}(T_a R_j) = j\}$, $s_j = |\mathcal L_j|/|\mathcal L_0|$ ($s_0 = 1$). For every $a \in \mathcal L_0$ and $t \le M$, track $L_{j,a,t}(x) = |\{(s, u, \alpha) \in S_{a,t} \times V_t \times \mathbb F_2^j : s + u + R_j \alpha = x\}|$, $P(l) = \sum_{i=0}^{2d+1} \binom{l}{i} C_{\mathrm{pen}}^{-i}$, and $Z_{j,a,t} = \mathbb E_x[P(L_{j,a,t}(x)) - 1]$. Injectivity of $T_a$ on $V_t$ with $S_{a,t} \subseteq \mathcal G_a$ gives $L_{0,a,t}(x) \le 1$ and $Z_{0,a,t} = |S_{a,t}| 2^{k_t} 2^{-2d}/C_{\mathrm{pen}} \le 2^{-h}/C_{\mathrm{pen}}$. Appending uniform $v' \in \mathbb F_2^{2d}$ gives $L_{j+1,a,t}(x) = L_{j,a,t}(x) + L_{j,a,t}(x + v')$, $P(l + l') \le P(l) P(l')$ (Vandermonde), $\mathbb E_{v'}[1 + Z_{j+1,a,t}] \le (1 + Z_{j,a,t})^2$, and by concavity of $z/(1+z)$ on $z \ge 0$, $\mathbb E_{v'}[\frac{Z_{j+1,a,t}}{1 + Z_{j+1,a,t}}] \le \frac{(1 + Z_{j,a,t})^2 - 1}{(1 + Z_{j,a,t})^2} \le \frac{2 Z_{j,a,t}}{1 + Z_{j,a,t}}$. Set the fixed-population average over all $a \in \mathcal L_0$ (no survivor renormalization) $F_j = \frac{1}{|\mathcal L_0|} \sum_{a \in \mathcal L_0} \sum_{t=1}^M \frac{Z_{j,a,t}}{1 + Z_{j,a,t}}$ and $\Psi_j = s_j \prod_{i=j}^{h-1}(1 - 2^{i - h}) - 2^{h - j + 1} F_j$. By linearity over fixed $\mathcal L_0$, $\mathbb E_{v'}[s_{j+1}] = (1 - 2^{j-h}) s_j$ and $\mathbb E_{v'}[F_{j+1}] \le 2 F_j$, so $\mathbb E_{v'}[\Psi_{j+1}] \ge \Psi_j$. Rounding each term $\frac{Z_{j+1,a,t}}{1 + Z_{j+1,a,t}}$ upward to multiples of $\delta = 2^{-2h - 20}$ yields $\tilde F_{j+1}(v') \in [F_{j+1}(v'), F_{j+1}(v') + M\delta]$; picking $v'$ maximizing $\tilde\Psi_{j+1}(v') = s_{j+1}(v')\prod_{i=j+1}^{h-1}(1 - 2^{i-h}) - 2^{h-j}\tilde F_{j+1}(v')$ gives $\Psi_{j+1} \ge \tilde\Psi_{j+1} \ge \Psi_j - M 2^{h-j}\delta$. Since $\prod_{r=1}^h(1 - 2^{-r}) \ge \frac{3}{8}(1 - \sum_{r=3}^\infty 2^{-r}) = \frac{9}{32}$ and $2^{h+1} F_0 \le 2M/C_{\mathrm{pen}} \le \frac{1}{16}$, $\Psi_0 \ge \frac{7}{32} > 0.218$, total rounding loss $< 2M \cdot 2^{-h-20} < 10^{-3}$, and $\Psi_h = s_h - 2 F_h > 1/8$. Writing $w(a) = \sum_{t=1}^M \frac{Z_{h,a,t}}{1 + Z_{h,a,t}} \ge 0$ and $\mathcal L_{\mathrm{good}} = \{a \in \mathcal L_h : w(a) < 1/2\}$, $|\mathcal L_{\mathrm{good}}|/|\mathcal L_0| \ge \frac{1}{|\mathcal L_0|}\sum_{a \in \mathcal L_{\mathrm{good}}}(1 - 2w(a)) \ge \frac{1}{|\mathcal L_0|}\sum_{a \in \mathcal L_h}(1 - 2w(a)) \ge s_h - 2 F_h > 1/8$. Every $a \in \mathcal L_{\mathrm{good}}$ has $T_a R$ invertible ($\operatorname{rank} R = h$) and $Z_{h,a,t} < 1$ for all $t \le M$, so $P(L_{h,a,t}(x)) < 2^{2d} + 1 \le 2^{2d+1}$ and $L_{h,a,t}(x) \le 2 C_{\mathrm{pen}}(2d + 1) = S_{\mathrm{cap}}$ (else the $i = 2d+1$ term exceeds $(l/(C_{\mathrm{pen}}(2d+1)))^{2d+1} > 2^{2d+1}$). Since $\operatorname{rank} R = h$, $L_{h,a,t}(x) = |V_t \cap \operatorname{im}(R)| \cdot |S_{a,t} \cap (x + V_t + \operatorname{im}(R))|$; taking $x = a \in S_{a,t}$ gives $|V_t \cap \operatorname{im}(R)| \le S_{\mathrm{cap}}$, and a complement $V'_t$ of $V_t \cap \operatorname{im}(R)$ in $V_t$ drops $k_t$ by $\le \lfloor \log S_{\mathrm{cap}} \rfloor = O(\log d)$ while keeping $V'_t + \operatorname{im}(R) = V_t + \operatorname{im}(R)$. $\square$

**Outer projection, privacy, and messages.** Given retained $R$ and base complement $Z$ ($q = Z q_0 + R q_1$), embed $2^l$ entries into the first $2^l$ `(retained pivot, suffix)` pairs, zero elsewhere, giving $f(q_0, q_1, s)$. For target $(a_*, s_*)$ with coordinates $a' = (a_0, a_1)$, put $M = (T_{a_*} R)^{-1} T_{a_*} Z$, $c = M a_0 + a_1$, tag $u = q_1 + M q_0 + c$. With public $G \in \mathbb F_2^{N \times h}$ (Section 5), draw uniform $y_* \in \mathbb F_2^N$, $E \in \mathbb F_2^{N \times h_0}$, set $r_* = s_* + y_* + E a_0$, $\Delta = \operatorname{diag}(y_*) G$, $A = [E + \Delta M \mid \Delta]$. Side 2 lists $\widehat f(A^\top \beta, \beta)$ ($\beta \in \mathbb F_2^N$) with coefficient $2^{-N}\chi_\beta(s_* + A a')$, returning $f(a_0, a_1, s_*) + \sum_{q_0, u \ne 0} f(q_0, z_*, x + Y)$ where $z_* = u + M q_0 + c$, $x = r_* + E q_0$, $S_0 = \{i : (G u)_i = 0\}$, $Y = y_* \mathbf 1_{S_0}$. Subtract each $(q_0, u)$ correction via a child path on $h$ bits tensored with a Section 3 suffix split. Conditioned on $E$, $r_*$ is uniform; conditioned on $y_*$, $E + \Delta M$ is uniform. Given parent coins, child lists are target-independent and suffix lists depend only on local seeds ($x$ on side 1, $Y$ on side 2). At the root, zero-pad $DB \in \{0, 1\}^n$ to $2^l$ ($l = \lceil \log n \rceil$), query $i - 1$, discard raw $DB$ after setup, send list length and binary addresses prefixed by unary bit-length + zero terminator (one digit for zero), receive ordered two-bit values, and output the private dot-product sum. At fixed $(n, DB)$, each server's honest view is deterministic from its address list, proving perfect one-server view privacy.

## 5. Outer list bound

If child pieces have exponents $(a_i, b_i)$ in parent side order with $a_i + t b_i \le \psi$, then for $0 < t, v < 4$ and $0 < \lambda, \eta < 1/2$, with $Q(t, v, \lambda, \eta) = t\log M_0 + (1 + t)\log((1 + 2^{(V + tB)/(1+t)})/2)$, parent exponents $(b, a)$ hold provided
$$
a \ge 1 - z,\qquad b + t a \ge z(1 + t) + (z/2)\psi + (1 - z)Q + 50/K. \tag{3}
$$
For each $s = |S_0|$ and piece $i$, pick $j \in \{-1, \dots, N\}$ minimizing the exact dyadic
$$
2^{\lceil h a_i \rceil - \lfloor m b \rfloor} R_s(j) + 2^{\lceil h b_i \rceil - \lfloor m a \rfloor} F_s(j), \tag{4}
$$
and let $D_s$ sum the minima over pieces. Equating exponents over real $j$, rounding inside $[0, N]$ ($-1$ below $0$, $N$ above $N$), and applying (1) bounds $\log$ of the minimum of (4) by $[h(a_i + t b_i) - m(b + t a) + N t \log M_0 + s(V + tB)]/(1 + t) + 2vN/K + O(\log m)$. Under uniform rows of $G$, $s = N - |Gu| \sim \mathrm{Bin}(N, 1/2)$, so $\mathbb E_G[2^{h_0} \sum_{u \ne 0} D_{N - |Gu|}] \le 2^{[2d(1+t) + h\psi + NQ - m(b + ta)]/(1+t) + 2vN/K + o(m)} \le 2^{o(m)}$ by (3) ($2v < 8 < 50/(1+t)$). Greedily fixing rows of $G$ via exact conditional expectations ($\operatorname{poly}(m)$-bit dyadics, $2^{2h}\operatorname{poly}(m)$ time) yields worst-case bounds $2^{mb + o(m)}, 2^{ma + o(m)}$.

## 6. Stage-1 weight-class bucketed successive projections

Use local notation in Section 6. We split $e_{z_*}$ on arbitrary $g : \mathbb F_2^h \to \mathbb F_3$ (projections on side 1, raw reads on side 2). Fix $k \in \{3, 4, 5\}$ and rational $0 < e \le 0.215$ (Section 6A uses $k = 5$ only for $e \le 0.036$, $k = 4$ only for $e \le 0.063$, $k = 3$ for $e \le 0.215$, so $(k - 1/2)e < 0.54$). Put $b = h + 7$, $d' = \lfloor eb/2 \rfloor$, $\ell = 2d'$.

**Stage-1 bucket embedding.** Apply Section 4's selector $T_{a'}$ of rank $h' = d' + r'$ ($D' = 2d' - h'$) on candidates $a' \in \mathbb F_2^{2d'}$ of weight in $[d' - \tau', d']$ ($\ge 2^{2d'}/4$ by Chebyshev and symmetry). Using the 416 shared cutoffs $0 = \theta_0 < \theta_1 < \dots < \theta_{416} < 1/2$ and rates $\rho_c \in (0, 1 - H(\theta_c))$ below, set $k_c = \lfloor \rho_c d' \rfloor$ and $S_{a'}^{(c)} = \{p' \in \mathcal G_{a'} : |p'| \le (1 + \theta_c) d'\}$ ($|S_{a'}^{(c)}| \le \sum_{j=0}^{\lfloor \theta_c d' \rfloor + \tau'} \binom{d' + \tau'}{j}$, so $|S_{a'}^{(c)}| 2^{k_c} \le 2^{D'}$ eventually). Greedily pick 416 unrestricted $k_c$-dim subspaces $V_1, \dots, V_{416} \subseteq \mathbb F_2^{2d'}$ vector-by-vector maximizing survival with $T_{a'}$ injective on each $V_c$, keeping fraction $\ge 1 - \sum_{c=1}^{416} 2^{k_c - h'} \ge 1/2$ and leaving fixed $\mathcal L'_0$ of size $\ge 2^{2d'}/8$. Section 4A with $M = 416, C_{\mathrm{in}} = 16384 = 2^{14}$ yields common $R' \in \mathbb F_2^{2d' \times h'}$, retained complements $V'_c$ ($V'_c \cap \operatorname{im}(R') = \{0\}$, $k_c$ reduced by $O(\log d')$), and $|\mathcal L'_{\mathrm{good}}| > 2^{2d'}/64 > 2^{2d'}/128$ labels with $T_{a'} R'$ invertible and cap $S_{\mathrm{in}} := 32768(2d' + 1)$ for all $c \le 416$. Fix base complement $Z'$ to $R'$ and class-$c$ complements $Z'_c = Z' U_c + R' J_c$ ($U_c$ invertible) ending in the $V'_c$ basis. Embed $g$ into the first $2^h$ `(retained pivot, suffix R_1)` pairs ($|R_1| = b - \ell$, $2^b/128 = 2^h$), zero elsewhere, giving $g_{\mathrm{emb}}$, written $\tilde g(q_{1,0}, q_{1,1}, s_1)$ in $[Z' \mid R']$ and $\tilde g_c(q_{1,\mathrm{bkt}}, g_1, q'_{1,1}, s_1)$ in $[Z'_c \mid R']$ ($q'_{1,0} = (q_{1,\mathrm{bkt}}, g_1) \in \mathbb F_2^{D' - k_c} \times \mathbb F_2^{k_c}$). Small-$h$ failures use the public fallback.

**Stage 1 (shared projection).** For target $(a', s')$ with base coordinates $(a'_0, a'_1)$, put $M' = (T_{a'} R')^{-1} T_{a'} Z'$, $c' = M' a'_0 + a'_1$, $M'_c = M' U_c + J_c$. With public $G_1 \in \mathbb F_2^{R_1 \times h'}$ chosen below, draw uniform $y \in \mathbb F_2^{R_1}$, $E \in \mathbb F_2^{R_1 \times D'}$, $D_1 \in \mathbb F_2^{R_1 \times h'}$; set $r_* = s' + y + E a'_0$, $\Delta_1 = \operatorname{diag}(y) G_1 + D_1$, $A_1 = [E + \Delta_1 M' \mid \Delta_1]$. Side 1 lists $\widehat{\tilde g}(A_1^\top \beta, \beta)$ ($\beta \in \mathbb F_2^{R_1}$, length $2^{b - \ell}$) with coefficient $2^{-|R_1|}\chi_\beta(s' + A_1(a'_0, a'_1))$, returning $g(z_*)$ plus the sum over $u_1 = M' q_{1,0} + q_{1,1} + c' \ne 0$ of $\tilde g(q_{1,0}, q_{1,1}, z^{(1)})$ with $z^{(1)} = x_1 + y \mathbf 1_{S_1}$, $x_1 = r_* + E q_{1,0} + D_1 u_1$, $S_1 = \{i \in R_1 : (G_1 u_1)_i = 0\}$. Under $Z'_c = Z' U_c + R' J_c$, $q_{1,0} = U_c q'_{1,0}$, $q_{1,1} = q'_{1,1} + J_c q'_{1,0}$, $u_1 = M'_c q'_{1,0} + q'_{1,1} + c'$, $p'_1 = Z'_c q'_{1,0} + R'(q'_{1,1} + u_1) \in \mathcal G_{a'}$, and $x_1 = r_* + (E U_c) q'_{1,0} + D_1 u_1$. Partition active corrections ($u_1 \ne 0$) by $|p'_1|$ into 417 disjoint classes: $c \in \{1, \dots, 416\}$ takes $(1 + \theta_{c-1}) d' < |p'_1| \le (1 + \theta_c) d'$ (including $|p'_1| \le d'$ in $c = 1$); $c = 417$ (heavy) takes $|p'_1| > (1 + \theta_{416}) d'$.

**Stages $2, \dots, k$ (absorbing $g_1$ into $P_{2,c}$).** Fix $c \in \{1, \dots, 417\}$ ($k_{417} = 0$, $Z'_{417} = Z'$, $U_{417} = I$, $S_{\mathrm{slot},c} = S_{\mathrm{in}}$ for $c \le 416$, $S_{\mathrm{slot},417} = 1$). On each slice $(q_{1,\mathrm{bkt}}, q'_{1,1})$, at most $S_{\mathrm{slot},c}$ values of $g_1 \in \mathbb F_2^{k_c}$ lie in class $c$ with $u_1 \ne 0$ (distinct $g_1$ yield distinct $p'_1 \in S_{a'}^{(c)} \cap (Z'_c(q_{1,\mathrm{bkt}}, 0) + V'_c + \operatorname{im}(R'))$ since $V'_c \cap \operatorname{im}(R') = \{0\}$). Assign active $(g_1^*, u_1^*)$ in lex order of $g_1^*$ to slots $s < S_{\mathrm{slot},c}$; unused slots are inactive.

Partition $R_1$ contiguously into $R_{1,\mathrm{top},c} \sqcup P_{3,c} \sqcup \dots \sqcup P_{k,c} \sqcup R_{k,c}$ with $|R_{1,\mathrm{top},c}| = \ell - k_c \ge d' > 0$, $|P_{j,c}| = \ell$ ($3 \le j \le k$), $|R_{k,c}| = b - k\ell + k_c > 0$; set $P_{2,c} = (g_1, R_{1,\mathrm{top},c})$ (length $\ell$) and $R_{j,c} = P_{j+1,c} \sqcup \dots \sqcup R_{k,c}$ ($|R_{j,c}| = b - j\ell + k_c$). At stage $j \in \{2, \dots, k\}$, use public $G_{j,c} \in \mathbb F_2^{R_{j,c} \times \ell}$ and independent uniform $D_{j,c}(\pi) \in \mathbb F_2^{R_{j,c} \times \ell}$ per prefix $\pi = (q_{1,\mathrm{bkt}}, q'_{1,1}, s, q_2, \dots, q_{j-1})$. At $j = 2$ on an active slot with $(g_1^*, u_1^*)$, set $z^{(1)}|_{P_{2,c}} := (g_1^*, z^{(1)}|_{R_{1,\mathrm{top},c}})$. Inductively, $\pi$ is active if slot $s$ is active and earlier tags $u_t = q_t + z^{(t-1)}|_{P_{t,c}}$ ($2 \le t < j$) are nonzero, carrying $z^{(j-1)} = x_{j-1} + y \mathbf 1_{S_{j-1}}$ on $R_{j-1,c}$ ($R_{1,c} = R_1$). Put $A_{j,c}(\pi) = D_{j,c}(\pi) + \operatorname{diag}((y \mathbf 1_{S_{j-1}})|_{R_{j,c}}) G_{j,c}$ if $\pi$ is active and $D_{j,c}(\pi)$ otherwise. Side 1 stores for each $(q_{1,\mathrm{bkt}}, q'_{1,1}, q_2, \dots, q_{j-1})$ the Walsh transform of that slice of $\tilde g_c$ over $(P_{j,c}, R_{j,c})$ (shared across slots $s$) and lists $(A_{j,c}(\pi)^\top \beta_j, \beta_j)$ ($\beta_j \in \mathbb F_2^{R_{j,c}}$). On active prefixes, coefficient $2^{-|R_{j,c}|}\chi_{\beta_j}(z^{(j-1)}|_{R_{j,c}} + A_{j,c}(\pi) z^{(j-1)}|_{P_{j,c}})$ sums $\tilde g_c$ over $q_j \in \mathbb F_2^{P_{j,c}}$ ($q_2 = (q_{2,g}, q_{2,\mathrm{top}})$): $u_j = 0$ cancels the incoming term, while $u_j \ne 0$ leaves $z^{(j)} = x_j + y \mathbf 1_{S_j}$ with $x_j = x_{j-1}|_{R_{j,c}} + D_{j,c}(\pi) u_j$ and $S_j = \{i \in S_{j-1} \cap R_{j,c} : (G_{j,c} u_j)_i = 0\}$. Inactive prefixes get coefficient $0$. Signs $(-1)^{j-1}$ on stage $j$ and $(-1)^k$ on final leaves telescope to $g(z_*)$ identically.

**Side 2 raw enumeration and privacy.** Side 2 stores one copy of $g_{\mathrm{emb}}$. For each $c \le 417$, loop over $(q_{1,\mathrm{bkt}}, q'_{1,1})$, slot $s$, $u_1 \in \mathbb F_2^{h'} \setminus \{0\}$, and $g_1 \in \mathbb F_2^{k_c}$; for $c \ge 2$, keep only tuples passing the public full-weight filter $|Z'_c(q_{1,\mathrm{bkt}}, g_1) + R'(q'_{1,1} + u_1)| > (1 + \theta_{c-1}) d'$ (active class-$c$ targets satisfy $q'_{1,1} + u_1^* = M'_c(q_{1,\mathrm{bkt}}, g_1^*) + c'$, giving $p'_1$ and passing). Compute $x_1 = r_* + (E U_c)(q_{1,\mathrm{bkt}}, g_1) + D_1 u_1$, $S_1 = \mathrm{zeros}(G_1 u_1)$; enumerate $\tilde z_{1,\mathrm{top}}$ differing from $x_1|_{R_{1,\mathrm{top},c}}$ only inside $S_1$, set $\tilde z^{(1)}_{P_{2,c}} = (g_1, \tilde z_{1,\mathrm{top}})$, loop over $u_2 \ne 0$, put $q_2 = (q_{2,g}, q_{2,\mathrm{top}}) = \tilde z^{(1)}_{P_{2,c}} + u_2$, and compute $x_2, S_2$ via $D_{2,c}(q_{1,\mathrm{bkt}}, q'_{1,1}, s)$. For $j = 3, \dots, k$, enumerate $\tilde z_j$ differing from $x_{j-1}|_{P_{j,c}}$ inside $S_{j-1}$, loop over $u_j \ne 0$, set $q_j = \tilde z_j + u_j$, and update $x_j, S_j$ via $D_{j,c}(\pi)$. At leaf $k$, enumerate $s_{\mathrm{tail}}$ differing from $x_k$ inside $S_k$, emitting $g_{\mathrm{emb}}\big(Z'_c(q_{1,\mathrm{bkt}}, q_{2,g}) + R' q'_{1,1},\; (q_{2,\mathrm{top}}, q_3, \dots, q_k, s_{\mathrm{tail}})\big)$ (keeping duplicates). Client selects only the unique branch matching each active slot's true $(g_1^*, u_1^*)$ and $y$. Given $y$, $A_1$ is uniform via fresh $D_1, E$; inductively given $y$, target, and earlier stages, all $A_{j,c}(\pi)$ are i.i.d. uniform via fresh $D_{j,c}(\pi)$ with no activity flags. Side 2 uses only $(E, r_*, D_1, \{D_{j,c}(\pi)\})$ and public filters ($r_*$ uniform given $E$). Both lists are target-independent.

**List bounds and construction.** Side 1 emits $2^{b-\ell} + \sum_{c=1}^{417}(k-1) S_{\mathrm{slot},c} 2^{b-\ell} = \operatorname{poly}(h) 2^{(1-e)h}$ entries. On side 2, for fixed $u_1 \ne 0$, $(q_{1,\mathrm{bkt}}, g_1, q'_{1,1}) \mapsto Z'_c(q_{1,\mathrm{bkt}}, g_1) + R'(q'_{1,1} + u_1)$ is bijective onto $\mathbb F_2^{2d'}$, so the passing count $N_{\mathrm{pass},c} = \sum_{w > (1+\theta_{c-1})d'} \binom{2d'}{w} \le 2^{2d' H((1+\theta_{c-1})/2)}$ ($N_{\mathrm{pass},1} = 2^{2d'}$) factors out:
$$
L_{\mathrm{raw},c} = S_{\mathrm{slot},c}\, N_{\mathrm{pass},c} \sum_{u_1, \dots, u_k \ne 0} 2^{|R_{1,\mathrm{top},c} \cap S_1| + \sum_{j=3}^k |P_{j,c} \cap S_{j-1}| + |R_{k,c} \cap S_k|},
$$
with uniform-matrix mean $\mu_c \le S_{\mathrm{slot},c} N_{\mathrm{pass},c} 2^{h' + (k-1)\ell} (3/2)^{\ell - k_c} (\prod_{j=3}^k (1 + 2^{-(j-1)})^\ell) (1 + 2^{-k})^{b - k\ell + k_c}$. Put $\Phi = \sum_{c=1}^{417} L_{\mathrm{raw},c}/\mu_c$ ($\mathbb E[\Phi] = 417$). Fix entries of $G_1$ bit-by-bit minimizing exact rational $\mathbb E[\Phi \mid \text{fixed}]$ (clearing the 417 denominators $\mu_c$): with $G_{2,c}, \dots, G_{k,c}$ still uniform, each $u_1 \ne 0$ factors across $i \in R_1$ with factor $1 + p_i$ on $R_{1,\mathrm{top},c}$, $1 + 2^{-(j-2)} p_i$ on $P_{j,c}$ ($3 \le j \le k$), and $1 + 2^{-(k-1)} p_i$ on $R_{k,c}$, where $p_i = \Pr[(G_1 u_1)_i = 0 \mid \text{fixed}] \in \{0, 1/2, 1\}$ ($2^{h'+o(h)}$ ops). Then for each $c \le 417$, fix entries of $G_{2,c}, \dots, G_{k,c}$ bit-by-bit minimizing exact dyadic $\mathbb E[L_{\mathrm{raw},c} \mid \text{fixed}]$ (distinct rows act on distinct coordinates, so per-tuple means factor; $2^{(k-1/2)\ell + o(h)} \le 2^{0.55 h + o(h)}$ ops), giving $L_{\mathrm{raw},c} \le 417\mu_c$ for all $c \le 417$.

With $c_j = \log(1 + 2^{-j})$, $\gamma_k = \frac{1}{2}(c_1 - c_k)$, $\sigma_{k,c} = (1 - H((1 + \theta_{c-1})/2)) + \gamma_k \rho_c$ ($1 \le c \le 416$), and $\sigma_{k,417} = 1 - H((1 + \theta_{416})/2)$, side 2's exponent is at most $B_k(e) = C_k + D_k^{\mathrm{rate}} e$ using the exact tables below (scale-$10^{35}$ conservative $10^{-10}$ certificate columns included):

**Shared Stage-1 classes (416 classes; `c`, $\theta_c$, $\rho_c$, `1-H(th)_lb`):**
```
1  0.143379 0.4069777 0.4069798429 | 2  0.173091 0.3352708 0.3352729333 | 3  0.188201 0.3023050 0.3023071149
4  0.197489 0.2831203 0.2831224210 | 5  0.203813 0.2705090 0.2705111436 | 6  0.208410 0.2615654 0.2615674996
7  0.211909 0.2548820 0.2548840871 | 8  0.214664 0.2496942 0.2496962706 | 9  0.216893 0.2455444 0.2455465057
10 0.218735 0.2421470 0.2421490859 | 11 0.220284 0.2393122 0.2393142603 | 12 0.221605 0.2369105 0.2369126241
13 0.222747 0.2348461 0.2348481824 | 14 0.223744 0.2330527 0.2330547502 | 15 0.224623 0.2314783 0.2314804294
16 0.225403 0.2300867 0.2300887812 | 17 0.226102 0.2288438 0.2288459218 | 18 0.226732 0.2277271 0.2277292001
19 0.227303 0.2267178 0.2267198819 | 20 0.227823 0.2258009 0.2258030431 | 21 0.228298 0.2249654 0.2249674841
22 0.228736 0.2241965 0.2241986483 | 23 0.229140 0.2234888 0.2234908847 | 24 0.229514 0.2228348 0.2228368661
25 0.229862 0.2222272 0.2222293390 | 26 0.230187 0.2216608 0.2216628558 | 27 0.230490 0.2211334 0.2211354938
28 0.230775 0.2206380 0.2206401418 | 29 0.231043 0.2201728 0.2201749394 | 30 0.231296 0.2197342 0.2197363096
31 0.231535 0.2193203 0.2193224289 | 32 0.231761 0.2189294 0.2189314866 | 33 0.231976 0.2185579 0.2185599566
34 0.232180 0.2182057 0.2182077812 | 35 0.232374 0.2178711 0.2178731817 | 36 0.232560 0.2175506 0.2175526660
37 0.232738 0.2172441 0.2172461977 | 38 0.232908 0.2169516 0.2169537423 | 39 0.233071 0.2166714 0.2166735484
40 0.233227 0.2164035 0.2164055881 | 41 0.233378 0.2161443 0.2161464033 | 42 0.233523 0.2158956 0.2158976902
43 0.233663 0.2156556 0.2156577143 | 44 0.233799 0.2154226 0.2154247461 | 45 0.233930 0.2151984 0.2152004837
46 0.234056 0.2149828 0.2149849112 | 47 0.234179 0.2147725 0.2147745947 | 48 0.234298 0.2145691 0.2145712336
49 0.234414 0.2143710 0.2143731089 | 50 0.234526 0.2141798 0.2141819186 | 51 0.234636 0.2139921 0.2139942406
52 0.234743 0.2138097 0.2138117744 | 53 0.234847 0.2136324 0.2136345122 | 54 0.234949 0.2134586 0.2134607432
55 0.235048 0.2132901 0.2132921649 | 56 0.235145 0.2131250 0.2131270685 | 57 0.235241 0.2129616 0.2129637484
58 0.235334 0.2128035 0.2128056026 | 59 0.235425 0.2126488 0.2126509249 | 60 0.235515 0.2124959 0.2124980122
61 0.235603 0.2123465 0.2123485603 | 62 0.235690 0.2121988 0.2122008677 | 63 0.235775 0.2120545 0.2120566289
64 0.235859 0.2119120 0.2119141439 | 65 0.235942 0.2117713 0.2117734106 | 66 0.236024 0.2116323 0.2116344270
67 0.236104 0.2114968 0.2114988851 | 68 0.236184 0.2113613 0.2113633944 | 69 0.236263 0.2112275 0.2112296476
70 0.236340 0.2110972 0.2110993347 | 71 0.236417 0.2109670 0.2109690693 | 72 0.236494 0.2108368 0.2108388512
73 0.236569 0.2107100 0.2107120610 | 74 0.236644 0.2105832 0.2105853157 | 75 0.236719 0.2104565 0.2104586154
76 0.236792 0.2103332 0.2103353368 | 77 0.236866 0.2102083 0.2102104129 | 78 0.236939 0.2100851 0.2100872200
79 0.237012 0.2099620 0.2099640696 | 80 0.237084 0.2098405 0.2098426479 | 81 0.237156 0.2097192 0.2097212675
82 0.237228 0.2095978 0.2095999284 | 83 0.237300 0.2094765 0.2094786307 | 84 0.237372 0.2093553 0.2093573743
85 0.237443 0.2092357 0.2092378425 | 86 0.237515 0.2091146 0.2091166681 | 87 0.237586 0.2089951 0.2089972172
88 0.237658 0.2088740 0.2088761249 | 89 0.237730 0.2087530 0.2087550738 | 90 0.237802 0.2086320 0.2086340640
91 0.237874 0.2085110 0.2085130955 | 92 0.237946 0.2083901 0.2083921682 | 93 0.238019 0.2082675 0.2082696035
94 0.238092 0.2081450 0.2081470812 | 95 0.238166 0.2080208 0.2080229237 | 96 0.238240 0.2078967 0.2078988098
97 0.238315 0.2077710 0.2077730631 | 98 0.238390 0.2076453 0.2076473611 | 99 0.238466 0.2075179 0.2075200287
100 0.238542 0.2073906 0.2073927421 | 101 0.238619 0.2072617 0.2072638275 | 102 0.238697 0.2071312 0.2071332867
103 0.238776 0.2069990 0.2070011216 | 104 0.238856 0.2068652 0.2068673339 | 105 0.238937 0.2067298 0.2067319257
106 0.239019 0.2065928 0.2065948987 | 107 0.239102 0.2064542 0.2064562550 | 108 0.239186 0.2063139 0.2063159965
109 0.239272 0.2061704 0.2061724565 | 110 0.239359 0.2060252 0.2060273071 | 111 0.239448 0.2058768 0.2058788829
112 0.239538 0.2057268 0.2057288549 | 113 0.239630 0.2055735 0.2055755592 | 114 0.239724 0.2054169 0.2054190002
115 0.239819 0.2052587 0.2052608468 | 116 0.239917 0.2050957 0.2050977739 | 117 0.240017 0.2049294 0.2049314513
118 0.240120 0.2047581 0.2047602217 | 119 0.240224 0.2045853 0.2045874148 | 120 0.240332 0.2044060 0.2044080520
121 0.240442 0.2042234 0.2042254623 | 122 0.240556 0.2040342 0.2040363339 | 123 0.240672 0.2038419 0.2038439928
124 0.240792 0.2036430 0.2036451311 | 125 0.240916 0.2034377 0.2034397600 | 126 0.241044 0.2032258 0.2032278913
127 0.241176 0.2030074 0.2030095369 | 128 0.241312 0.2027826 0.2027847095 | 129 0.241454 0.2025480 0.2025501187
130 0.241600 0.2023070 0.2023090854 | 131 0.241752 0.2020562 0.2020583249 | 132 0.241910 0.2017958 0.2017978587
133 0.242075 0.2015240 0.2015260625 | 134 0.242247 0.2012409 0.2012429634 | 135 0.242426 0.2009465 0.2009485897
136 0.242614 0.2006376 0.2006396861 | 137 0.242811 0.2003142 0.2003162924 | 138 0.243017 0.1999764 0.1999784500
139 0.243235 0.1996192 0.1996212899 | 140 0.243463 0.1992460 0.1992481448 | 141 0.243705 0.1988504 0.1988525328
142 0.243961 0.1984324 0.1984345330 | 143 0.244232 0.1979905 0.1979925996 | 144 0.244521 0.1975198 0.1975219452
145 0.244829 0.1970190 0.1970210661 | 146 0.245158 0.1964848 0.1964868537 | 147 0.245511 0.1959125 0.1959146099
148 0.245891 0.1952976 0.1952996814 | 149 0.246301 0.1946354 0.1946374659 | 150 0.246745 0.1939197 0.1939218083
151 0.247229 0.1931413 0.1931434202 | 152 0.247745 0.1923135 0.1923155684 | 153 0.248219 0.1915548 0.1915569162
154 0.248654 0.1908601 0.1908622134 | 155 0.249056 0.1902194 0.1902215113 | 156 0.249428 0.1896276 0.1896297334
157 0.249775 0.1890766 0.1890786869 | 158 0.250098 0.1885645 0.1885665861 | 159 0.250400 0.1880864 0.1880885058
160 0.250683 0.1876390 0.1876411397 | 161 0.250950 0.1872175 0.1872196303 | 162 0.251201 0.1868218 0.1868238788
163 0.251439 0.1864470 0.1864490707 | 164 0.251664 0.1860930 0.1860951347 | 165 0.251877 0.1857583 0.1857604325
166 0.252080 0.1854397 0.1854417673 | 167 0.252273 0.1851370 0.1851390924 | 168 0.252457 0.1848487 0.1848507971
169 0.252633 0.1845732 0.1845752785 | 170 0.252802 0.1843088 0.1843109409 | 171 0.252964 0.1840557 0.1840577569
172 0.253119 0.1838136 0.1838157005 | 173 0.253268 0.1835811 0.1835831869 | 174 0.253411 0.1833581 0.1833601955
175 0.253550 0.1831415 0.1831435910 | 176 0.253683 0.1829344 0.1829364743 | 177 0.253812 0.1827336 0.1827357155
178 0.253937 0.1825392 0.1825413026 | 179 0.254058 0.1823511 0.1823532243 | 180 0.254175 0.1821694 0.1821714695
181 0.254289 0.1819924 0.1819944752 | 182 0.254399 0.1818217 0.1818237850 | 183 0.254507 0.1816542 0.1816562878
184 0.254612 0.1814914 0.1814935283 | 185 0.254713 0.1813349 0.1813370483 | 186 0.254813 0.1811801 0.1811821939
187 0.254910 0.1810300 0.1810320578 | 188 0.255005 0.1808830 0.1808850865 | 189 0.255097 0.1807407 0.1807428218
190 0.255188 0.1806001 0.1806021666 | 191 0.255277 0.1804626 0.1804646635 | 192 0.255364 0.1803282 0.1803303085
193 0.255449 0.1801970 0.1801990976 | 194 0.255533 0.1800674 0.1800694842 | 195 0.255616 0.1799394 0.1799414664
196 0.255697 0.1798145 0.1798165837 | 197 0.255777 0.1796912 0.1796932915 | 198 0.255855 0.1795710 0.1795731284
199 0.255932 0.1794525 0.1794545511 | 200 0.256009 0.1793339 0.1793360186 | 201 0.256084 0.1792185 0.1792206081
202 0.256158 0.1791047 0.1791067782 | 203 0.256232 0.1789909 0.1789929897 | 204 0.256304 0.1788802 0.1788823164
205 0.256376 0.1787696 0.1787716823 | 206 0.256447 0.1786605 0.1786626232 | 207 0.256517 0.1785530 0.1785551375
208 0.256587 0.1784456 0.1784476889 | 209 0.256656 0.1783397 0.1783418115 | 210 0.256725 0.1782339 0.1782359701
211 0.256793 0.1781296 0.1781316979 | 212 0.256861 0.1780254 0.1780274606 | 213 0.256929 0.1779212 0.1779232582
214 0.256996 0.1778185 0.1778206225 | 215 0.257062 0.1777175 0.1777195517 | 216 0.257129 0.1776149 0.1776169833
217 0.257195 0.1775139 0.1775159789 | 218 0.257261 0.1774129 0.1774150073 | 219 0.257327 0.1773120 0.1773140687
220 0.257393 0.1772111 0.1772131629 | 221 0.257459 0.1771102 0.1771122900 | 222 0.257525 0.1770094 0.1770114500
223 0.257591 0.1769085 0.1769106429 | 224 0.257656 0.1768093 0.1768113952 | 225 0.257722 0.1767086 0.1767106533
226 0.257788 0.1766078 0.1766099442 | 227 0.257855 0.1765056 0.1765077429 | 228 0.257921 0.1764050 0.1764071000
229 0.257988 0.1763029 0.1763049658 | 230 0.258055 0.1762008 0.1762028654 | 231 0.258122 0.1760987 0.1761007988
232 0.258190 0.1759951 0.1759972435 | 233 0.258258 0.1758916 0.1758937230 | 234 0.258327 0.1757866 0.1757887157
235 0.258396 0.1756816 0.1756837443 | 236 0.258466 0.1755752 0.1755772882 | 237 0.258536 0.1754688 0.1754708689
238 0.258607 0.1753609 0.1753629671 | 239 0.258679 0.1752515 0.1752535842 | 240 0.258751 0.1751421 0.1751442404
241 0.258825 0.1750298 0.1750318998 | 242 0.258899 0.1749175 0.1749196004 | 243 0.258974 0.1748037 0.1748058255
244 0.259050 0.1746885 0.1746905768 | 245 0.259127 0.1745718 0.1745738558 | 246 0.259206 0.1744520 0.1744541495
247 0.259285 0.1743324 0.1743344900 | 248 0.259366 0.1742097 0.1742118499 | 249 0.259448 0.1740856 0.1740877459
250 0.259532 0.1739586 0.1739606673 | 251 0.259617 0.1738300 0.1738321298 | 252 0.259704 0.1736985 0.1737006241
253 0.259793 0.1735641 0.1735661540 | 254 0.259883 0.1734281 0.1734302334 | 255 0.259976 0.1732877 0.1732898459
256 0.260070 0.1731459 0.1731480149 | 257 0.260167 0.1729996 0.1730017267 | 258 0.260266 0.1728504 0.1728524950
259 0.260368 0.1726967 0.1726988180 | 260 0.260472 0.1725401 0.1725422080 | 261 0.260579 0.1723791 0.1723811648
262 0.260689 0.1722136 0.1722156959 | 263 0.260803 0.1720422 0.1720443054 | 264 0.260920 0.1718664 0.1718685058
265 0.261040 0.1716862 0.1716883049 | 266 0.261164 0.1715001 0.1715022105 | 267 0.261293 0.1713066 0.1713087342
268 0.261426 0.1711073 0.1711093889 | 269 0.261564 0.1709006 0.1709026891 | 270 0.261707 0.1706866 0.1706886503
271 0.261855 0.1704652 0.1704672884 | 272 0.262010 0.1702335 0.1702356320 | 273 0.262169 0.1699961 0.1699981836
274 0.262322 0.1697678 0.1697698735 | 275 0.262470 0.1695471 0.1695491906 | 276 0.262612 0.1693355 0.1693376077
277 0.262748 0.1691330 0.1691351058 | 278 0.262880 0.1689366 0.1689386916 | 279 0.263007 0.1687477 0.1687498397
280 0.263131 0.1685635 0.1685655648 | 281 0.263250 0.1683867 0.1683888279 | 282 0.263365 0.1682160 0.1682181318
283 0.263478 0.1680484 0.1680505001 | 284 0.263587 0.1678868 0.1678888922 | 285 0.263692 0.1677312 0.1677332984
286 0.263795 0.1675786 0.1675807479 | 287 0.263896 0.1674291 0.1674312361 | 288 0.263994 0.1672841 0.1672862376
289 0.264089 0.1671436 0.1671457459 | 290 0.264182 0.1670062 0.1670082769 | 291 0.264274 0.1668702 0.1668723491
292 0.264363 0.1667388 0.1667409136 | 293 0.264450 0.1666104 0.1666124884 | 294 0.264536 0.1664835 0.1664855946
295 0.264619 0.1663611 0.1663631793 | 296 0.264702 0.1662387 0.1662408151 | 297 0.264783 0.1661193 0.1661214487
298 0.264862 0.1660030 0.1660050764 | 299 0.264940 0.1658881 0.1658902225 | 300 0.265017 0.1657748 0.1657768854
301 0.265093 0.1656630 0.1656650632 | 302 0.265167 0.1655541 0.1655562248 | 303 0.265241 0.1654453 0.1654474269
304 0.265313 0.1653395 0.1653416085 | 305 0.265385 0.1652337 0.1652358284 | 306 0.265456 0.1651295 0.1651315550
307 0.265526 0.1650267 0.1650287868 | 308 0.265595 0.1649254 0.1649275222 | 309 0.265664 0.1648242 0.1648262928
310 0.265731 0.1647259 0.1647280313 | 311 0.265799 0.1646262 0.1646283371 | 312 0.265865 0.1645295 0.1645316078
313 0.265932 0.1644313 0.1644334459 | 314 0.265997 0.1643361 0.1643382458 | 315 0.266063 0.1642395 0.1642416131
316 0.266128 0.1641444 0.1641464760 | 317 0.266192 0.1640507 0.1640528330 | 318 0.266257 0.1639557 0.1639577578
319 0.266321 0.1638621 0.1638641757 | 320 0.266384 0.1637700 0.1637720855 | 321 0.266448 0.1636765 0.1636785635
322 0.266511 0.1635844 0.1635865323 | 323 0.266575 0.1634910 0.1634930702 | 324 0.266638 0.1633990 0.1634010981
325 0.266701 0.1633071 0.1633091552 | 326 0.266764 0.1632151 0.1632172416 | 327 0.266828 0.1631218 0.1631238990
328 0.266891 0.1630299 0.1630320445 | 329 0.266954 0.1629381 0.1629402191 | 330 0.267018 0.1628449 0.1628469662
331 0.267081 0.1627531 0.1627551999 | 332 0.267145 0.1626599 0.1626620069 | 333 0.267209 0.1625667 0.1625688441
334 0.267274 0.1624722 0.1624742565 | 335 0.267338 0.1623791 0.1623811545 | 336 0.267403 0.1622845 0.1622866287
337 0.267469 0.1621886 0.1621906804 | 338 0.267535 0.1620927 0.1620947643 | 339 0.267601 0.1619968 0.1619988802
340 0.267668 0.1618995 0.1619015761 | 341 0.267735 0.1618022 0.1618043051 | 342 0.267804 0.1617021 0.1617041649
343 0.267872 0.1616034 0.1616055104 | 344 0.267942 0.1615019 0.1615039897 | 345 0.268012 0.1614004 0.1614025052
346 0.268083 0.1612975 0.1612996076 | 347 0.268155 0.1611932 0.1611952986 | 348 0.268228 0.1610875 0.1610895798
349 0.268302 0.1609804 0.1609824528 | 350 0.268377 0.1608718 0.1608739192 | 351 0.268453 0.1607619 0.1607639806
352 0.268530 0.1606505 0.1606526388 | 353 0.268609 0.1605364 0.1605384502 | 354 0.268688 0.1604222 0.1604243074
355 0.268770 0.1603038 0.1603058786 | 356 0.268852 0.1601854 0.1601874991 | 357 0.268937 0.1600627 0.1600648407
358 0.269023 0.1599387 0.1599407933 | 359 0.269111 0.1598118 0.1598139172 | 360 0.269201 0.1596821 0.1596842163
361 0.269292 0.1595510 0.1595531347 | 362 0.269386 0.1594157 0.1594177955 | 363 0.269483 0.1592761 0.1592782048
364 0.269581 0.1591351 0.1591372451 | 365 0.269683 0.1589885 0.1589906066 | 366 0.269787 0.1588391 0.1588411714
367 0.269894 0.1586854 0.1586875082 | 368 0.270004 0.1585275 0.1585296241 | 369 0.270117 0.1583654 0.1583675262
370 0.270234 0.1581977 0.1581997888 | 371 0.270354 0.1580258 0.1580278545 | 372 0.270479 0.1578468 0.1578488683
373 0.270608 0.1576622 0.1576642743 | 374 0.270741 0.1574720 0.1574740838 | 375 0.270880 0.1572734 0.1572754513
376 0.271023 0.1570692 0.1570712502 | 377 0.271173 0.1568551 0.1568572136 | 378 0.271328 0.1566341 0.1566362151
379 0.271490 0.1564033 0.1564054233 | 380 0.271659 0.1561628 0.1561648630 | 381 0.271836 0.1559110 0.1559131386
382 0.272021 0.1556482 0.1556502808 | 383 0.272215 0.1553728 0.1553749032 | 384 0.272420 0.1550821 0.1550842092
385 0.272634 0.1547790 0.1547810794 | 386 0.272861 0.1544578 0.1544598993 | 387 0.273101 0.1541186 0.1541207330
388 0.273354 0.1537615 0.1537636485 | 389 0.273624 0.1533810 0.1533830830 | 390 0.273910 0.1529784 0.1529805426
391 0.274216 0.1525484 0.1525505095 | 392 0.274544 0.1520882 0.1520903128 | 393 0.274895 0.1515966 0.1515987092
394 0.275273 0.1510682 0.1510702873 | 395 0.275681 0.1504990 0.1505010866 | 396 0.276124 0.1498823 0.1498844193
397 0.276607 0.1492116 0.1492136850 | 398 0.277134 0.1484817 0.1484837674 | 399 0.277714 0.1476807 0.1476827543
400 0.278354 0.1467996 0.1468016856 | 401 0.279065 0.1458242 0.1458263226 | 402 0.279860 0.1447379 0.1447400193
403 0.280756 0.1435190 0.1435211303 | 404 0.281773 0.1421425 0.1421445861 | 405 0.282940 0.1405720 0.1405740954
406 0.284292 0.1387646 0.1387667481 | 407 0.285878 0.1366610 0.1366631076 | 408 0.287768 0.1341774 0.1341794555
409 0.290058 0.1312017 0.1312038430 | 410 0.292895 0.1275663 0.1275683952 | 411 0.296506 0.1230201 0.1230221680
412 0.301265 0.1171662 0.1171682667 | 413 0.307838 0.1093359 0.1093379825 | 414 0.317551 0.0982995 0.0983016479
415 0.333509 0.0815265 0.0815285994 | 416 0.365617 0.0527507 0.0527528381
```

**Stage-1 rate lines (`k`, $C_k$, $D_k^{\mathrm{rate}}$, `c_k_ub`, `min_sig_lb`, `rhs_ub`, `D_gap_lb`, `worst_c`):**
```
3 0.169925004 3.812660532  0.1699250015  0.0844550625  3.8126605288  0.0000000032  57
4 0.087462844 5.134576032  0.0874628413  0.0923882032  5.1345760288  0.0000000032  153
5 0.044394122 6.346258498  0.0443941194  0.0960493468  6.3462584947  0.0000000033  384
```

## 6A. Hidden telescoping paths

Set switches $e_1 = 0.03554456$, $e_2 = 0.06238081$, and $e_{\mathrm{hi}} = 0.215$. For $e_{\mathrm{start}} \in [0, e_{\mathrm{hi}})$, build a Section 2 path from side-1 raw to side-2 full raw using Section 6 splits on active intervals of $[e_{\mathrm{start}}, e_{\mathrm{hi}}]$ cut by $e_1, e_2$: $k = 5$ on $[e_{\mathrm{start}}, e_1]$ if $e_{\mathrm{start}} < e_1$; $k = 4$ on $[\max(e_{\mathrm{start}}, e_1), e_2]$ if $e_{\mathrm{start}} < e_2$; $k = 3$ on $[\max(e_{\mathrm{start}}, e_2), e_{\mathrm{hi}}]$. Subdivide each active interval into $K = 10^{20}$ equal parts with independent splits at positive points (retaining both depths at switches strictly above $e_{\mathrm{start}}$). Since $B_3(0.215) < 0.9905 < 1$, price the final piece at $(0.785, 1)$. Within each constant-$k$ interval, slopes $< 7$ and lengths $< 1$ keep adjacent changes $\le 10/K$ per coordinate; switch pieces at $e_1, e_2$ take the larger of the two verified depths at that switch, and piece $0$ has $B_0 = 0$; path length $\le 3K + 4$.

## 6B. Root weight classes and cyclic-block common embedding

At the root set $m = l + 7$, $A_* = 0.77427179 < \alpha = 3871359/5000000 = 0.7742718$, $z = 1 - A_* = 0.22572821$, $d = \lfloor zm/2 \rfloor$, $N = m - 2d$, $D = h_0$. Apply Section 4 with the embedding below and replace its correction stage by Sections 6B–6D. Classify each nonzero-tag correction $p' + R u$ ($p' \in \mathcal G_{a_*}$) by $|p'|$ using the 24 root rows below (columns: `class`, $\theta$, $\rho$, $p_c/q_c$, $e_*$, $\nu$, $e_T$, $e_D$, $t$, $v$, $\lambda$, $\eta$, $q_{\mathrm{val}}$): `light` takes $|p'| \le (1 + \theta_0) d$, `mid1`–`mid22` take $(1 + \theta_-) d < |p'| \le (1 + \theta) d$, and `heavy` takes $|p'| > (1 + \theta_{22}) d$.

```
light 0.206381 0.26549199 1/1   0.0       0.11018905 0.0       0.0       0.1920000 2.598482899 0.465873592 0.211883853 0.699430134
mid1  0.209489 0.25949510 116/447 0.06189265 0.10770012 0.04583102 0.04583097 0.1802000 2.648501984 0.466919599 0.211184095 0.691391797
mid2  0.210332 0.25788308 49/190 0.06378497 0.10703107 0.04733516 0.04733511 0.1784000 2.656472286 0.467082439 0.211065864 0.690174012
mid3  0.210584 0.25740240 113/439 0.06430325 0.10683157 0.04775139 0.04775134 0.1778000 2.659128873 0.467137596 0.211027500 0.689768588
mid4  0.210661 0.25725563 62/241 0.06445860 0.10677066 0.04787589 0.04787584 0.1778000 2.659128873 0.467137596 0.211027500 0.689768588
mid5  0.210685 0.25720990 98/381 0.06450611 0.10675168 0.04791399 0.04791394 0.1776000 2.660020592 0.467155932 0.211014665 0.689633503
mid6  0.210692 0.25719656 98/381 0.06452092 0.10674614 0.04792499 0.04792494 0.1776000 2.660020592 0.467155932 0.211014665 0.689633503
mid7  0.210695 0.25719084 143/556 0.06452524 0.10674377 0.04792972 0.04792967 0.1776000 2.660020592 0.467155932 0.211014665 0.689633503
mid8  0.210696 0.25718894 152/591 0.06452709 0.10674298 0.04793129 0.04793124 0.1776000 2.660020592 0.467155932 0.211014665 0.689633503
mid9  0.210697 0.25718703 152/591 0.06452771 0.09014628 0.06452766 0.04793170 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid10 0.210699 0.25718322 161/626 0.06452832 0.09014471 0.06452827 0.04793233 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid11 0.210703 0.25717560 188/731 0.06452956 0.09014165 0.06452951 0.04793367 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid12 0.210712 0.25715845 440/1711 0.06453203 0.09013535 0.06453198 0.04793695 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid13 0.210730 0.25712416 406/1579 0.06453758 0.09012193 0.06453753 0.04794332 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid14 0.210768 0.25705177 82/319 0.06454869 0.09009364 0.06454864 0.04795619 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid15 0.210847 0.25690132 93/362 0.06457215 0.09003468 0.06457210 0.04798312 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid16 0.211013 0.25658535 146/569 0.06462094 0.08991140 0.06462089 0.04803977 0.1578000 2.753381522 0.469063616 0.209587024 0.676403197
mid17 0.211362 0.25592185 54/211 0.06472351 0.08965283 0.06472346 0.04815915 0.1578000 2.753381522 0.469063616 0.209587024 0.676403197
mid18 0.212102 0.25451848 183/719 0.06493942 0.08910630 0.06493937 0.04841098 0.1574000 2.755382334 0.469104095 0.209554719 0.676138924
mid19 0.213699 0.25150595 125/497 0.06539845 0.08793607 0.06539840 0.04895010 0.1570000 2.757395298 0.469144521 0.209522268 0.675874774
mid20 0.217275 0.24483952 178/727 0.06639473 0.08536135 0.06639468 0.05013847 0.1558000 2.763434358 0.469266913 0.209424726 0.675083061
mid21 0.225988 0.22904829 41/179 0.06865357 0.07933849 0.06865352 0.05292840 0.1530000 2.777742440 0.469554594 0.209191402 0.673240061
mid22 0.252358 0.18500583 116/627 0.07431953 0.06303463 0.07431948 0.06056977 0.1460000 2.814634864 0.470292492 0.208574809 0.668659523
heavy 0.500000 0.0       0/1   0.09287827 0.0       0.09287822 0.0       0.1230000 2.949347488 0.472916252 0.206159857 0.653894319
```

**Cyclic overlapping blocks.** For each middle class with $\beta_c = p_c/q_c$, partition $[2d]$ in order into $q_c$ consecutive pieces $B_0, \dots, B_{q_c-1}$ as equal as possible (longer first) and set $I_s = \bigcup_{r=0}^{p_c-1} B_{(s+r) \bmod q_c}$ ($0 \le s < q_c$). Every coordinate lies outside exactly $q_c - p_c$ layouts, so $\sum_{s=0}^{q_c-1} |p' \setminus I_s| = (q_c - p_c)|p'|$ for all $d \ge 1$. Hence $|p'| > (1 + \theta_-) d$ guarantees a lex-first layout $s$ with $|p' \setminus I_s| > (1 - \beta_c)(1 + \theta_-) d$; assign $p'$ there. Since $q_c \le 1711$, $|I_s| = 2\beta_c d + O(1)$ and $|[2d] \setminus I_s| = 2(1 - \beta_c) d + O(1)$. With 1 unrestricted light layout, there are $M_{\mathrm{tot}} = 12675$ bucket layout entries (11703 distinct coordinate subsets $I_s$); heavy uses ordinary slices.

**Root common embedding.** Keep slab labels $a$ (weight in $[d-\tau, d]$, initially $\ge 2^{2d}/4$) with $|a \cap I_s| \ge (\beta_c - 0.0000005) d$ in all 12674 middle layout entries simultaneously (Hoeffding failure $\le \exp(-\Omega(d))$ per layout; union bound leaves $\ge 2^{2d}/8$ labels eventually). For each layout $t \le 12675$ with $(\theta, \rho, \beta_c)$, set $k_t = \lfloor \rho h \rfloor$ and $S_{a,t} = \{p' \in \mathcal G_a : |p'| \le (1 + \theta) d\}$ ($\rho < 1 - H(\theta)$ gives $|S_{a,t}| 2^{k_t} \le 2^D$ eventually). Greedily build $k_t$-dim $V_t \subseteq \mathbb F_2^{I_t}$ maximizing survival with $T_a$ injective on $V_t$; $\operatorname{rank}(T_a|_{I_t}) \ge (\beta_c - 0.0000005) d > \rho d$ (so $\operatorname{rank}(T_a|_{I_t}) - k_t = \Omega(d)$ since $h = d + o(d)$, and rank is $h$ on light), leaving fixed $\mathcal L_0$ with $|\mathcal L_0| \ge 2^{2d}/16$. Section 4A with $M = 12675, C_{\mathrm{pen}} = 524288 = 2^{19}$ gives common $R \in \mathbb F_2^{2d \times h}$, retained $V'_t \subseteq \mathbb F_2^{I_t}$ ($V'_t \cap \operatorname{im}(R) = \{0\}$, retained $k_t = \rho h - O(\log d)$), and $|\mathcal L_{\mathrm{good}}| > 2^{2d}/128$ labels (fitting $m = l + 7$) with $T_a R$ invertible and cap $S_{\mathrm{root}} := 1048576(2d + 1)$ across all 12675 layouts. Complete $R$ to $Z'_t$ ending in the $V'_t$ basis, fix base $[Z \mid R]$, write $Z'_t = Z U_t + R J_t$ ($U_t$ invertible), and use side-1 seed $(r_*, E U_t)$, $M'_t = M U_t + J_t$, unchanged $c, u, S_0, Y$, $z_* = u + M'_t q'_0 + c$, and $p' = Z'_t q'_0 + R(z_* + u)$. Fixing the first $D - k_t$ bits of $q'_0$ gives buckets of cap $S_{\mathrm{root}}$ ($2^{6d + o(d)}$ setup; small-$l$ failures use fallback).

## 6C. Lifting a folded suffix read through a hidden bucket position

For every layout, bucket $b_{\mathrm{out}} \in \mathbb F_2^{D-k}$, and $u \ne 0$, use $S_{\mathrm{root}}$ slots, assigning active corrections in lex order of $g \in \mathbb F_2^k$ and dummy $(g, z_*) = (0, 0)$ with zero coefficients to unused slots. All 12675 bucket layouts and heavy run on every query. One slot needs $e_{z_*} \otimes e_g \otimes e_{x(g) + Y}$ with $x(q) = r_* + E U(b_{\mathrm{out}}, q) = x_0 + E_0 q$ local to side 1.

**Public matrices $(P, H)$.** For each layout with retained $k = \rho h - O(\log d)$ and class rate $\nu$, set $r = \lfloor \nu h \rfloor$ and greedily build $k \times r$ binary $P, H$ (prefixes $P_j, H_j$) row-pair by row-pair minimizing $\mathbb E[Z_0 + \sum_{j=1}^r W_j/(2(r+1) 2^j (3/2)^k)]$, where $Z_0$ counts $v \ne 0$ lacking a row with $(Pv)_s = 0, (Hv)_s = 1$ (mean $(2^r - 1)(3/4)^k$) and $W_j = \sum_{v \in \mathbb F_2^j \setminus \{0\}} 2^{k - |P_j v|}$ (mean $(2^j - 1)(3/2)^k$). Since $0 < \nu < 0.4150374\,\rho < \rho\log(4/3)$, the initial mean is $< 1$ eventually (small-$h$ fallback), achieving $Z_0 = 0$ and $W_j \le 2(r+1) 2^j (3/2)^k$ in $2^{3r}\operatorname{poly}(k+1)$ ops per layout.

**Affine bucket lift.** Draw fresh uniform $y \in \mathbb F_2^k$, $B \in \mathbb F_2^{N \times r}$; set $i = g + y$, $L = H + \operatorname{diag}(y) P$, $C = B + E_0 L$. Side 1 uses $(i, B)$; side 2 uses $(y, C)$. Every $L_j$ has full column rank $j$ by $Z_0 = 0$. Put $F_{j,\beta} = \sum_{v \in \mathbb F_2^j} \chi_\beta(x(g + L_j v) + B_j v) e_{g + L_j v}$; top $F_{r,\beta}$ and differences $F_{j-1,\beta} - F_{j,\beta}$ ($1 \le j \le r$) telescope to $F_{0,\beta} = \chi_\beta(x(g)) e_g$.
- **Side 1** (pairs $(q, w)$ denoting $\chi_\beta(w) e_q$): for $F_{r,\beta}$, list $(q, x(q))$ for all $q \in \mathbb F_2^k$ (selecting $q = g$) plus $(q, x(q) + B_r v)$ for $v \ne 0$ and $q = i + H_r v + b$ with $\operatorname{supp}(b) \subseteq \{s : (P_r v)_s = 0\}$ (selecting $q = g + L_r v$); for difference $j$, list only $v \in \mathbb F_2^j$ with last bit $1$ and negative sign. Extra lengths are $\le W_j$.
- **Side 2** (bucket Walsh rows $\chi_\gamma$): since $x(g + L_j v) + B_j v = x(g) + C_j v$, inversion gives $F_{j,\beta} = 2^{j-k}\chi_\beta(x(g))\sum_{L_j^\top \gamma = C_j^\top \beta} \chi_\gamma(g)\chi_\gamma$ (size $2^{k - j}$ via echelon form; differences concatenate $j - 1$ and $j$, size $3 \cdot 2^{k - j}$).

**Combining coordinates.** Each bucket piece $H_\beta$ uses a fresh Section 6A hidden path for $e_{z_*}$ and a Section 3 suffix degree per hidden piece $J'$. Writing Section 3's side-1 frequency multiplier as $\chi_\beta(w) P_\beta$ and side-2 residual as $E_\beta = \chi_\beta(Y) - P_\beta$, side 1 takes products of $J'$'s hidden side-1 list, raw bucket $q$, and Section 3's side-1 list at $w$; side 2 takes products of $J'$'s hidden side-2 list, $H_\beta$'s bucket Walsh rows at exceptional $\beta$, and $\chi_\beta$ (factor $2^{-N} E_\beta$). Summing supplies $e_{z_*} \otimes e_g \otimes e_{x(g) + Y}$ identically with exact one-server privacy (uniform $(i, B)$ and $(y, C)$, fresh slot/path coins).

## 6D. Restricted endpoints, root costs, and exact rational certificate

Orient Section 6 paths with projections on side 1 and raw reads on side 2. For `heavy`, run Section 4 in $[Z \mid R]$ with one slot per $(q_0, u)$ ($u \ne 0$), privately zeroing non-heavy words. Each root row runs Section 6A's path from $e_T$ on top/heavy and from $e_D$ on every difference $j = 1, \dots, r$.

**Public weight filters on initial raw first endpoints.** In every non-light row (preceding cutoff $\theta_-$, block fraction $\beta_c = p_c/q_c$), restrict the raw first endpoint $A_0$: (1) on `heavy` and the $v = 0$ term of a middle top, keep only $z' \in \mathbb F_2^h$ with whole weight $|Z' q'_0(q) + R(z' + u)| > (1 + \theta_-) d$; (2) on $v \ne 0$ terms of a middle top and all middle differences $j = 1, \dots, r$, keep only $z'$ with outside-block weight $|(Z' q'_0(q) + R(z' + u)) \setminus I| > (1 - \beta_c)(1 + \theta_-) d$. Since $V'_t \subseteq \mathbb F_2^{I_t}$, coordinates outside $I_t$ depend only on $(b_{\mathrm{out}}, z', u)$ and are invariant across all $q$ and all shifts $L_j v$, so every real target passes while preserving privacy.

Every non-light row has $0 < e_* < 2 - 2 H((1 + \theta_-)/2)$. By bijectivity of $(q'_0, z') \mapsto Z' q'_0 + R(z' + u)$ at fixed $u$, the whole-weight list totals $\le 2^{D + (1 - e_*) h + o(h)}$, and the outside-block list totals $\le 2^{D - k + (1 - (1 - \beta_c) e_*) h + o(h)}$ (constant per bucket across $q$). On a middle top, $v = 0$ costs $\le 2^{D + (1 - e_*) h + o(h)}$ and $v \ne 0$ multiplies by $W_r \le 2^{k + (-0.4150374\,\rho + \nu) h + o(h)}$, both fitting $2^{D + (1 - e_T) h + o(h)}$ since $e_T \le \min(e_*, (1 - \beta_c) e_* + 0.4150374\,\rho - \nu)$. On middle difference $j$, multiplying by $W_j \le 2^{k + (-0.4150374\,\rho + j/h) h + o(h)}$ gives $\le 2^{D + ((1 - e_D) - 0.4150374\,\rho + j/h) h + o(h)}$ since $e_D \le (1 - \beta_c) e_*$.

**Effective rates and verification.** Factor out $2^D$ at fixed $u$. Unadjusted path pairs are $(a, b) = (1 - e, B_k(e))$ plus final $(0.785, 1)$ ($+10/K$ per coordinate). Adjust heavy unchanged; adjust top to $(a, b - \nu)$ and difference $j$ to $(a - 0.4150374\,\rho + j/h, b - j/h)$ (note $b'$ may be negative while $D + b' h > 0.85 h > 0$, and Section 5's (3)–(4) hold for all real $(a_i, b_i)$). Use each row's $(t, v, \lambda, \eta)$ in (4) with budgets $A_*$. Since $0 < t < 1$, $a' + t b'$ on difference $j$ increases with $j/h \in [0, \nu]$, so $j/h = \nu$ upper-bounds all $j \le r$. All 209 active top and difference endpoints across all 24 rows (including both depths at active switches $e_1, e_2$ and final $(0.785, 1)$) are verified below.

All decimals are exact rationals. Check the finite inequalities:
1. $0.4150374 < 1 - \log(3/2)$ (gap $> 9.9 \times 10^{-8}$).
2. Shared Stage-1 table (416 classes): $0 < \theta_1 < \dots < \theta_{416} < 1/2$, $0 < \rho_c < 1 - H(\theta_c)$ ($1 \le c \le 416$, min gap $> 2.050e-06$); for $k \in \{3, 4, 5\}$, $C_k > c_k$ (min gap $> 2.558e-09$) and $D_k^{\mathrm{rate}} > k + \frac{1}{2} + \sum_{j=1}^{k-1} c_j - k c_k - \sigma_{k,c}$ for all $1 \le c \le 417$ (min gap $> 3.247e-09$); $B_3(0.215) \le 0.98964701838 < 0.995 < 1$.
3. Root table (24 rows): $\theta_0 < \dots < \theta_{22} < 1/2$; on bucket rows (`light`, `mid1`–`mid22`) $0 < \rho < 1 - H(\theta)$ and $0 < \nu < 0.4150374\,\rho$; on middle rows $\rho < \beta_c - 0.0000005$, $0 < e_T \le \min(e_*, (1 - \beta_c)e_* + 0.4150374\,\rho - \nu)$, $0 < e_D \le (1 - \beta_c)e_*$; on non-light rows $0 < e_* < 2 - 2 H((1 + \theta_-)/2)$; on `heavy` $0 < e_T \le e_*$; on all 24 rows $0 < t < 1$, $0 < v < 4$, $0 < \lambda, \eta < 1/2$, and $q_{\mathrm{val}} - Q(t, v, \lambda, \eta) > 10^{-9}$ (min gap $> 2.580e-09$).
4. For all 209 active endpoints across all 24 rows (including both depths at active switches $e_1, e_2$ and final $(0.785, 1)$), form $(a', b')$ before $+10/K$ and check, with $\psi = a' + t b' + 100/K$,
$$
(1 + t) A_* - z(1 + t + \psi/2) - (1 - z) q_{\mathrm{val}} > 10^{-7}. \tag{5}
$$
Affineness extends (5) across every segment. For exact integer interval verification, reduce $\ln$ arguments by powers of $2$ to $u \in [1, 2]$, set $w = (u - 1)/(u + 1)$, and enclose $\ln u$ by $2\sum_{j=0}^{59} w^{2j+1}/(2j+1)$ plus upper remainder $2 w^{121}/(121(1 - w^2))$ (dividing by $\ln 2$ for $\log u$); for $\exp(x)$ use reciprocals when $x < 0$ and degree-100 Taylor with upper remainder $2 x^{101}/101!$ for $0 \le x \le 8$. Outward rounding at internal integer scale $10^{35}$ certifies all global constants ($1 - \log(3/2) > 0.4150374992$), all 416 Stage-1 classes and 1251 Stage-1 rate bounds, all 24 root rows, and all 209 active endpoint comparisons in (5) with minimum $q$-gap $> 2.580e-09$ and minimum surplus $> 1.045810e-07$.

Evaluated outward-rounded root interval certificate (scale $10^{35}$, displayed conservatively to $10^{-10}$; `Q_ub` rounds up, lower-bound columns round down):

```
class  rho_lb_1-H(th)  es_lb_2-2H     Q_ub          q_gap_lb      min_surp_lb   worst_ep
light  0.2654920358    0.0000000000   0.6994301307  0.0000000033  0.0000001066  top:k4_e1
mid1   0.2594951538    0.0618927015   0.6913917937  0.0000000033  0.0000001063  top:k4_s
mid2   0.2578831333    0.0637850155   0.6901740092  0.0000000028  0.0000001076  top:k4_s
mid3   0.2574024474    0.0643033023   0.6897685849  0.0000000031  0.0000001104  top:k4_s
mid4   0.2572556811    0.0644586515   0.6897685849  0.0000000031  0.0000001116  top:k4_s
mid5   0.2572099462    0.0645061576   0.6896334996  0.0000000034  0.0000001069  top:k4_s
mid6   0.2571966079    0.0645209683   0.6896334996  0.0000000034  0.0000001052  top:k4_s
mid7   0.2571908915    0.0645252884   0.6896334996  0.0000000034  0.0000001048  top:k4_s
mid8   0.2571889861    0.0645271400   0.6896334996  0.0000000034  0.0000001045  top:k4_s
mid9   0.2571870807    0.0645277572   0.6765353766  0.0000000034  0.0000001057  top:k3_s
mid10  0.2571832699    0.0645283743   0.6765353766  0.0000000034  0.0000001050  top:k3_s
mid11  0.2571756484    0.0645296087   0.6765353766  0.0000000034  0.0000001061  top:k3_s
mid12  0.2571585005    0.0645320775   0.6765353766  0.0000000034  0.0000001046  top:k3_s
mid13  0.2571242069    0.0645376325   0.6765353766  0.0000000034  0.0000001144  top:k3_s
mid14  0.2570518185    0.0645487431   0.6765353766  0.0000000034  0.0000001084  top:k3_s
mid15  0.2569013669    0.0645722022   0.6765353766  0.0000000034  0.0000001098  top:k3_s
mid16  0.2565854043    0.0646209863   0.6764031943  0.0000000027  0.0000001053  top:k3_s
mid17  0.2559219001    0.0647235561   0.6764031943  0.0000000027  0.0000001118  top:k3_s
mid18  0.2545185289    0.0649394712   0.6761389214  0.0000000026  0.0000001136  top:k3_s
mid19  0.2515059963    0.0653985025   0.6758747710  0.0000000030  0.0000001066  top:k3_s
mid20  0.2448395748    0.0663947804   0.6750830577  0.0000000033  0.0000001063  top:k3_s
mid21  0.2290483448    0.0686536178   0.6732400577  0.0000000033  0.0000001091  top:k3_s
mid22  0.1850058803    0.0743195807   0.6686595205  0.0000000025  0.0000001089  top:k3_s
heavy  0.0000000000    0.0928783190   0.6538943158  0.0000000032  0.0000661810  top:k3_s
```

Fixing one common root matrix $G$ across all polynomially many groups via Section 5 proves worst-case list lengths $2^{A_* m + o(m)}$ on both servers.

## 7. Uniform bit-operation and storage accounting

All counts (24 root classes, 12675 bucket layouts, 417 Stage-1 classes, $q_c \le 1711$, $k \le 5$, $K = 10^{20}$) are constant. Small-$n$ fallbacks and subexponential factors are uniform; every indexing, elimination, arithmetic, and transient memory step costs polynomial bits per item. Addresses use $O(m + 1)$ bits; the client rebuilds public parameters uniformly from $n$ with no advice.

**Storage $S(n) = O(n)$ (and combined).** Each Section 6 split stores $O(2^h)$ entries per side across its 417 Stage-1 classes (shared across $S_{\mathrm{slot},c}$ slots) and stages $j \le k$; constant path length gives $O(2^h)$ hidden entries per side. Suffix dictionaries take $O(K 2^N) = O(2^N)$ entries per side. Each of the 12675 bucket layouts stores hidden and suffix dictionaries tensored with raw bucket entries on side 1 and bucket Walsh entries on side 2 (shared across all slots and difference lengths $j \le r$, as all differences share one starting point $e_D$), totaling $O(2^{D - k} 2^{k + h + N}) = O(2^m) = O(2^l)$ $\mathbb F_3$-values (2 bits each). Heavy slices, outer Walsh transform, and fallbacks fit the same bound. Flat packing uses $O(\log m)$ metadata, so $|D'_1|, |D'_2|$, and $|D'_1| + |D'_2|$ are $O(n)$ bits.

**Preprocessing $P(n) = O(n^2)$.** $\mathbb F_3$-FWHT butterflies, bucket masking/inversion, basis changes, permutations, padding, and packing take $2^m \operatorname{poly}(m)$ bit ops. Root common embedding over 12675 layouts takes $2^{6d + o(m)} = 2^{3zm + o(m)}$; per-layout Section 6C matrices $(P, H)$ take $12675 \cdot 2^{3r}\operatorname{poly}(k+1) \le 2^{0.34 h + o(h)}$. Section 6 Stage-1 common embedding on $\ell \le 0.215 h$ takes $2^{6d' + o(h)} \le 2^{0.65 h + o(h)}$, and bit-by-bit greedy $(G_1, \{G_{j,c}\})$ takes $2^{(k - 1/2)\ell + o(h)} \le 2^{0.55 h + o(h)}$. Root $G$ and 16-block covers take $2^{2h + o(m)} + 2^{3\lceil N/16 \rceil + o(m)}$. Charging all public setup to both servers gives $P(n) = O(n \operatorname{polylog} n + n^{0.68}) \le O(n^2)$.

**Client work $L(n) = O(n^\alpha)$.** Client public setup takes $2^{\max(3z, 3/16) m + o(m)} \le 2^{0.678 m + o(m)}$. Per Section 6 split, prefix masks number $\le 417 S_{\mathrm{in}} k 2^b = 2^{h + o(h)}$; on side 2, outer Stage-1 filter tests number $\le 417 S_{\mathrm{in}} 2^{\ell + h'} = 2^{1.5\ell + o(h)} \le 2^{0.33 h + o(h)}$ and every passing tuple extends with $\operatorname{poly}(h)$ work per leaf ($B_k(e) \le 1$), giving crude bound $2^{4h + o(h)}$ per hidden path. Across $2^{2d + o(m)}$ root keys (including $S_{\mathrm{root}}$ slots and bucket prefixes), child generation and root filter scans cost $\le 2^{2d + 4h + o(m)} = 2^{3zm + o(m)} \le 2^{0.678 m + o(m)} \ll 2^{A_* m}$. Suffix enumeration (direct on side 1; exceptions then full-rank $L_j^\top \gamma = C_j^\top \beta$ on side 2, skipping empty hidden lists), message encoding, and $\mathbb F_3$ dot products take $\operatorname{poly}(m)$ per address, giving $L(n) \le 2^{A_* m + o(m)}$.

**Probes $T(n)$, communication $C(n)$, and server work $U(n)$ (all $O(n^\alpha)$).** Each address and two-bit reply takes $O(m + 1)$ bits. Each server parses its list once, performs 2 bit probes per entry (counting repetitions), and spends $\operatorname{poly}(m)$ bit ops per entry on decoding, addressing, memory reads, and reply assembly, giving $T, C, U \le 2^{A_* m + o(m)}$. Since $m = \lceil \log n \rceil + 7$ and $A_* = 0.77427179 < 3871359/5000000 = \alpha$, the gap $5 \times 10^{-8}$ absorbs all constants and $2^{o(m)}$ factors for large $n$ (small $n$ are bounded constants), jointly proving all six bounds with indices $\alpha, 1, \alpha, 2, \alpha, \alpha$ in order $T, S, C, P, U, L$.
