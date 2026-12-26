# Two-server PIR with Stage-1 bucketed successive projections and Hoeffding-tightened cyclic-block affine bucket reads

## 1. Result

Put $\alpha = 9678397/12500000 = 0.77427176$ exactly. We give a uniform, single-round, stateless-client two-server PIR-with-preprocessing protocol for every static $n$-bit database ($n \ge 2$) and every index $i \in [n]$. Correctness is perfect ($\Pr = 1$ on every randomness branch) and the complete view of either noncolluding server is perfectly private without computational assumptions, private hints, or prior query state. Joint worst-case bounds for one uniform protocol and parameter tuple are
$$
T(n),\, C(n),\, U(n),\, L(n) = O(n^\alpha)\ \text{each},\qquad S(n) = O(n)\ \text{(also combined)},\qquad P(n) = O(n^2).
$$
Constants are enormous; we make no constant-probe claim (`constant_probe_bound = null`).

Building on Henzinger–Ragavan (EUROCRYPT 2026), `7d6771fa`, `9afbbf2b` (`0.774344`), `d17641d6` (`0.774332`), `baf66ff4` (`0.774316`), `a574d9c8` (`0.7743152`), `fa3b671d` (`0.7743150`), `9b6fd716` (`0.774276`), `2e08ea5e` (`0.7742752`), `36710c47` (`0.774273`), `8b97ed0b` (`0.7742725`), and `ca04d285` (`0.7742722`), we refine `9b6fd716`'s **Stage-1 weight-class bucketed successive projections** from 12 to **478 shared bucketed classes** (+1 heavy = 479 total, $C_{\mathrm{in}} = 2^{14} = 16384$, $S_{\mathrm{in}} = 32768(2d'+1)$) and refine the Hoeffding-tightened root cyclic-block partition to 24 classes (22 middle, 15781 layout entries across 15330 distinct coordinate subsets, $q_c \le 2244$, $C_{\mathrm{pen}} = 2^{19} = 524288$, $S_{\mathrm{root}} = 1048576(2d+1)$, margin $0.0000002$), lowering the proved exponent to $9678397/12500000 = 0.77427176$ at $S(n) = O(n)$. All global, 478 Stage-1 classes, 1437 Stage-1 rate bounds, 24 root rows, and 207 active endpoint inequalities are certified inline in pure-integer outward-rounded interval arithmetic at internal scale $10^{35}$.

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

**Stage-1 bucket embedding.** Apply Section 4's selector $T_{a'}$ of rank $h' = d' + r'$ ($D' = 2d' - h'$) on candidates $a' \in \mathbb F_2^{2d'}$ of weight in $[d' - \tau', d']$ ($\ge 2^{2d'}/4$ by Chebyshev and symmetry). Using the 478 shared cutoffs $0 = \theta_0 < \theta_1 < \dots < \theta_{478} < 1/2$ and rates $\rho_c \in (0, 1 - H(\theta_c))$ below, set $k_c = \lfloor \rho_c d' \rfloor$ and $S_{a'}^{(c)} = \{p' \in \mathcal G_{a'} : |p'| \le (1 + \theta_c) d'\}$ ($|S_{a'}^{(c)}| \le \sum_{j=0}^{\lfloor \theta_c d' \rfloor + \tau'} \binom{d' + \tau'}{j}$, so $|S_{a'}^{(c)}| 2^{k_c} \le 2^{D'}$ eventually). Greedily pick 478 unrestricted $k_c$-dim subspaces $V_1, \dots, V_{478} \subseteq \mathbb F_2^{2d'}$ vector-by-vector maximizing survival with $T_{a'}$ injective on each $V_c$, keeping fraction $\ge 1 - \sum_{c=1}^{478} 2^{k_c - h'} \ge 1/2$ and leaving fixed $\mathcal L'_0$ of size $\ge 2^{2d'}/8$. Section 4A with $M = 478, C_{\mathrm{in}} = 16384 = 2^{14}$ yields common $R' \in \mathbb F_2^{2d' \times h'}$, retained complements $V'_c$ ($V'_c \cap \operatorname{im}(R') = \{0\}$, $k_c$ reduced by $O(\log d')$), and $|\mathcal L'_{\mathrm{good}}| > 2^{2d'}/64 > 2^{2d'}/128$ labels with $T_{a'} R'$ invertible and cap $S_{\mathrm{in}} := 32768(2d' + 1)$ for all $c \le 478$. Fix base complement $Z'$ to $R'$ and class-$c$ complements $Z'_c = Z' U_c + R' J_c$ ($U_c$ invertible) ending in the $V'_c$ basis. Embed $g$ into the first $2^h$ `(retained pivot, suffix R_1)` pairs ($|R_1| = b - \ell$, $2^b/128 = 2^h$), zero elsewhere, giving $g_{\mathrm{emb}}$, written $\tilde g(q_{1,0}, q_{1,1}, s_1)$ in $[Z' \mid R']$ and $\tilde g_c(q_{1,\mathrm{bkt}}, g_1, q'_{1,1}, s_1)$ in $[Z'_c \mid R']$ ($q'_{1,0} = (q_{1,\mathrm{bkt}}, g_1) \in \mathbb F_2^{D' - k_c} \times \mathbb F_2^{k_c}$). Small-$h$ failures use the public fallback.

**Stage 1 (shared projection).** For target $(a', s')$ with base coordinates $(a'_0, a'_1)$, put $M' = (T_{a'} R')^{-1} T_{a'} Z'$, $c' = M' a'_0 + a'_1$, $M'_c = M' U_c + J_c$. With public $G_1 \in \mathbb F_2^{R_1 \times h'}$ chosen below, draw uniform $y \in \mathbb F_2^{R_1}$, $E \in \mathbb F_2^{R_1 \times D'}$, $D_1 \in \mathbb F_2^{R_1 \times h'}$; set $r_* = s' + y + E a'_0$, $\Delta_1 = \operatorname{diag}(y) G_1 + D_1$, $A_1 = [E + \Delta_1 M' \mid \Delta_1]$. Side 1 lists $\widehat{\tilde g}(A_1^\top \beta, \beta)$ ($\beta \in \mathbb F_2^{R_1}$, length $2^{b - \ell}$) with coefficient $2^{-|R_1|}\chi_\beta(s' + A_1(a'_0, a'_1))$, returning $g(z_*)$ plus the sum over $u_1 = M' q_{1,0} + q_{1,1} + c' \ne 0$ of $\tilde g(q_{1,0}, q_{1,1}, z^{(1)})$ with $z^{(1)} = x_1 + y \mathbf 1_{S_1}$, $x_1 = r_* + E q_{1,0} + D_1 u_1$, $S_1 = \{i \in R_1 : (G_1 u_1)_i = 0\}$. Under $Z'_c = Z' U_c + R' J_c$, $q_{1,0} = U_c q'_{1,0}$, $q_{1,1} = q'_{1,1} + J_c q'_{1,0}$, $u_1 = M'_c q'_{1,0} + q'_{1,1} + c'$, $p'_1 = Z'_c q'_{1,0} + R'(q'_{1,1} + u_1) \in \mathcal G_{a'}$, and $x_1 = r_* + (E U_c) q'_{1,0} + D_1 u_1$. Partition active corrections ($u_1 \ne 0$) by $|p'_1|$ into 479 disjoint classes: $c \in \{1, \dots, 478\}$ takes $(1 + \theta_{c-1}) d' < |p'_1| \le (1 + \theta_c) d'$ (including $|p'_1| \le d'$ in $c = 1$); $c = 479$ (heavy) takes $|p'_1| > (1 + \theta_{478}) d'$.

**Stages $2, \dots, k$ (absorbing $g_1$ into $P_{2,c}$).** Fix $c \in \{1, \dots, 479\}$ ($k_{479} = 0$, $Z'_{479} = Z'$, $U_{479} = I$, $S_{\mathrm{slot},c} = S_{\mathrm{in}}$ for $c \le 478$, $S_{\mathrm{slot},479} = 1$). On each slice $(q_{1,\mathrm{bkt}}, q'_{1,1})$, at most $S_{\mathrm{slot},c}$ values of $g_1 \in \mathbb F_2^{k_c}$ lie in class $c$ with $u_1 \ne 0$ (distinct $g_1$ yield distinct $p'_1 \in S_{a'}^{(c)} \cap (Z'_c(q_{1,\mathrm{bkt}}, 0) + V'_c + \operatorname{im}(R'))$ since $V'_c \cap \operatorname{im}(R') = \{0\}$). Assign active $(g_1^*, u_1^*)$ in lex order of $g_1^*$ to slots $s < S_{\mathrm{slot},c}$; unused slots are inactive.

Partition $R_1$ contiguously into $R_{1,\mathrm{top},c} \sqcup P_{3,c} \sqcup \dots \sqcup P_{k,c} \sqcup R_{k,c}$ with $|R_{1,\mathrm{top},c}| = \ell - k_c \ge d' > 0$, $|P_{j,c}| = \ell$ ($3 \le j \le k$), $|R_{k,c}| = b - k\ell + k_c > 0$; set $P_{2,c} = (g_1, R_{1,\mathrm{top},c})$ (length $\ell$) and $R_{j,c} = P_{j+1,c} \sqcup \dots \sqcup R_{k,c}$ ($|R_{j,c}| = b - j\ell + k_c$). At stage $j \in \{2, \dots, k\}$, use public $G_{j,c} \in \mathbb F_2^{R_{j,c} \times \ell}$ and independent uniform $D_{j,c}(\pi) \in \mathbb F_2^{R_{j,c} \times \ell}$ per prefix $\pi = (q_{1,\mathrm{bkt}}, q'_{1,1}, s, q_2, \dots, q_{j-1})$. At $j = 2$ on an active slot with $(g_1^*, u_1^*)$, set $z^{(1)}|_{P_{2,c}} := (g_1^*, z^{(1)}|_{R_{1,\mathrm{top},c}})$. Inductively, $\pi$ is active if slot $s$ is active and earlier tags $u_t = q_t + z^{(t-1)}|_{P_{t,c}}$ ($2 \le t < j$) are nonzero, carrying $z^{(j-1)} = x_{j-1} + y \mathbf 1_{S_{j-1}}$ on $R_{j-1,c}$ ($R_{1,c} = R_1$). Put $A_{j,c}(\pi) = D_{j,c}(\pi) + \operatorname{diag}((y \mathbf 1_{S_{j-1}})|_{R_{j,c}}) G_{j,c}$ if $\pi$ is active and $D_{j,c}(\pi)$ otherwise. Side 1 stores for each $(q_{1,\mathrm{bkt}}, q'_{1,1}, q_2, \dots, q_{j-1})$ the Walsh transform of that slice of $\tilde g_c$ over $(P_{j,c}, R_{j,c})$ (shared across slots $s$) and lists $(A_{j,c}(\pi)^\top \beta_j, \beta_j)$ ($\beta_j \in \mathbb F_2^{R_{j,c}}$). On active prefixes, coefficient $2^{-|R_{j,c}|}\chi_{\beta_j}(z^{(j-1)}|_{R_{j,c}} + A_{j,c}(\pi) z^{(j-1)}|_{P_{j,c}})$ sums $\tilde g_c$ over $q_j \in \mathbb F_2^{P_{j,c}}$ ($q_2 = (q_{2,g}, q_{2,\mathrm{top}})$): $u_j = 0$ cancels the incoming term, while $u_j \ne 0$ leaves $z^{(j)} = x_j + y \mathbf 1_{S_j}$ with $x_j = x_{j-1}|_{R_{j,c}} + D_{j,c}(\pi) u_j$ and $S_j = \{i \in S_{j-1} \cap R_{j,c} : (G_{j,c} u_j)_i = 0\}$. Inactive prefixes get coefficient $0$. Signs $(-1)^{j-1}$ on stage $j$ and $(-1)^k$ on final leaves telescope to $g(z_*)$ identically.

**Side 2 raw enumeration and privacy.** Side 2 stores one copy of $g_{\mathrm{emb}}$. For each $c \le 479$, loop over $(q_{1,\mathrm{bkt}}, q'_{1,1})$, slot $s$, $u_1 \in \mathbb F_2^{h'} \setminus \{0\}$, and $g_1 \in \mathbb F_2^{k_c}$; for $c \ge 2$, keep only tuples passing the public full-weight filter $|Z'_c(q_{1,\mathrm{bkt}}, g_1) + R'(q'_{1,1} + u_1)| > (1 + \theta_{c-1}) d'$ (active class-$c$ targets satisfy $q'_{1,1} + u_1^* = M'_c(q_{1,\mathrm{bkt}}, g_1^*) + c'$, giving $p'_1$ and passing). Compute $x_1 = r_* + (E U_c)(q_{1,\mathrm{bkt}}, g_1) + D_1 u_1$, $S_1 = \mathrm{zeros}(G_1 u_1)$; enumerate $\tilde z_{1,\mathrm{top}}$ differing from $x_1|_{R_{1,\mathrm{top},c}}$ only inside $S_1$, set $\tilde z^{(1)}_{P_{2,c}} = (g_1, \tilde z_{1,\mathrm{top}})$, loop over $u_2 \ne 0$, put $q_2 = (q_{2,g}, q_{2,\mathrm{top}}) = \tilde z^{(1)}_{P_{2,c}} + u_2$, and compute $x_2, S_2$ via $D_{2,c}(q_{1,\mathrm{bkt}}, q'_{1,1}, s)$. For $j = 3, \dots, k$, enumerate $\tilde z_j$ differing from $x_{j-1}|_{P_{j,c}}$ inside $S_{j-1}$, loop over $u_j \ne 0$, set $q_j = \tilde z_j + u_j$, and update $x_j, S_j$ via $D_{j,c}(\pi)$. At leaf $k$, enumerate $s_{\mathrm{tail}}$ differing from $x_k$ inside $S_k$, emitting $g_{\mathrm{emb}}\big(Z'_c(q_{1,\mathrm{bkt}}, q_{2,g}) + R' q'_{1,1},\; (q_{2,\mathrm{top}}, q_3, \dots, q_k, s_{\mathrm{tail}})\big)$ (keeping duplicates). Client selects only the unique branch matching each active slot's true $(g_1^*, u_1^*)$ and $y$. Given $y$, $A_1$ is uniform via fresh $D_1, E$; inductively given $y$, target, and earlier stages, all $A_{j,c}(\pi)$ are i.i.d. uniform via fresh $D_{j,c}(\pi)$ with no activity flags. Side 2 uses only $(E, r_*, D_1, \{D_{j,c}(\pi)\})$ and public filters ($r_*$ uniform given $E$). Both lists are target-independent.

**List bounds and construction.** Side 1 emits $2^{b-\ell} + \sum_{c=1}^{479}(k-1) S_{\mathrm{slot},c} 2^{b-\ell} = \operatorname{poly}(h) 2^{(1-e)h}$ entries. On side 2, for fixed $u_1 \ne 0$, $(q_{1,\mathrm{bkt}}, g_1, q'_{1,1}) \mapsto Z'_c(q_{1,\mathrm{bkt}}, g_1) + R'(q'_{1,1} + u_1)$ is bijective onto $\mathbb F_2^{2d'}$, so the passing count $N_{\mathrm{pass},c} = \sum_{w > (1+\theta_{c-1})d'} \binom{2d'}{w} \le 2^{2d' H((1+\theta_{c-1})/2)}$ ($N_{\mathrm{pass},1} = 2^{2d'}$) factors out:
$$
L_{\mathrm{raw},c} = S_{\mathrm{slot},c}\, N_{\mathrm{pass},c} \sum_{u_1, \dots, u_k \ne 0} 2^{|R_{1,\mathrm{top},c} \cap S_1| + \sum_{j=3}^k |P_{j,c} \cap S_{j-1}| + |R_{k,c} \cap S_k|},
$$
with uniform-matrix mean $\mu_c \le S_{\mathrm{slot},c} N_{\mathrm{pass},c} 2^{h' + (k-1)\ell} (3/2)^{\ell - k_c} (\prod_{j=3}^k (1 + 2^{-(j-1)})^\ell) (1 + 2^{-k})^{b - k\ell + k_c}$. Put $\Phi = \sum_{c=1}^{479} L_{\mathrm{raw},c}/\mu_c$ ($\mathbb E[\Phi] = 479$). Fix entries of $G_1$ bit-by-bit minimizing exact rational $\mathbb E[\Phi \mid \text{fixed}]$ (clearing the 479 denominators $\mu_c$): with $G_{2,c}, \dots, G_{k,c}$ still uniform, each $u_1 \ne 0$ factors across $i \in R_1$ with factor $1 + p_i$ on $R_{1,\mathrm{top},c}$, $1 + 2^{-(j-2)} p_i$ on $P_{j,c}$ ($3 \le j \le k$), and $1 + 2^{-(k-1)} p_i$ on $R_{k,c}$, where $p_i = \Pr[(G_1 u_1)_i = 0 \mid \text{fixed}] \in \{0, 1/2, 1\}$ ($2^{h'+o(h)}$ ops). Then for each $c \le 479$, fix entries of $G_{2,c}, \dots, G_{k,c}$ bit-by-bit minimizing exact dyadic $\mathbb E[L_{\mathrm{raw},c} \mid \text{fixed}]$ (distinct rows act on distinct coordinates, so per-tuple means factor; $2^{(k-1/2)\ell + o(h)} \le 2^{0.55 h + o(h)}$ ops), giving $L_{\mathrm{raw},c} \le 479\mu_c$ for all $c \le 479$.

With $c_j = \log(1 + 2^{-j})$, $\gamma_k = \frac{1}{2}(c_1 - c_k)$, $\sigma_{k,c} = (1 - H((1 + \theta_{c-1})/2)) + \gamma_k \rho_c$ ($1 \le c \le 478$), and $\sigma_{k,479} = 1 - H((1 + \theta_{478})/2)$, side 2's exponent is at most $B_k(e) = C_k + D_k^{\mathrm{rate}} e$ using the exact tables below (scale-$10^{35}$ conservative $10^{-10}$ certificate columns included):

**Shared Stage-1 classes (478 classes; `c`, $\theta_c$, $\rho_c$, `1-H(th)_lb`):**
```
1  0.143370 0.4070010 0.4070030528 | 2  0.173076 0.3353047 0.3353067774 | 3  0.188181 0.3023472 0.3023492937
4  0.197464 0.2831709 0.2831729926 | 5  0.203783 0.2705680 0.2705701235 | 6  0.208375 0.2616328 0.2616348914
7  0.211869 0.2549578 0.2549598907 | 8  0.214620 0.2497765 0.2497786130 | 9  0.216844 0.2456352 0.2456372749
10 0.218680 0.2422480 0.2422501132 | 11 0.220224 0.2394216 0.2394236904 | 12 0.221541 0.2370265 0.2370286420
13 0.222678 0.2349705 0.2349726078 | 14 0.223670 0.2331855 0.2331875796 | 15 0.224543 0.2316213 0.2316234473
16 0.225319 0.2302363 0.2302384092 | 17 0.226013 0.2290018 0.2290039446 | 18 0.226638 0.2278935 0.2278956146
19 0.227204 0.2268926 0.2268946855 | 20 0.227718 0.2259859 0.2259879952 | 21 0.228189 0.2251570 0.2251590595
22 0.228622 0.2243965 0.2243986051 | 23 0.229021 0.2236971 0.2236992210 | 24 0.229390 0.2230515 0.2230535799
25 0.229732 0.2224541 0.2224561732 | 26 0.230052 0.2218960 0.2218980597 | 27 0.230350 0.2213770 0.2213790666
28 0.230630 0.2208900 0.2208920805 | 29 0.230892 0.2204349 0.2204369780 | 30 0.231140 0.2200046 0.2200067077
31 0.231373 0.2196008 0.2196029167 | 32 0.231594 0.2192182 0.2192203288 | 33 0.231803 0.2188568 0.2188588792
34 0.232002 0.2185130 0.2185150528 | 35 0.232191 0.2181867 0.2181888009 | 36 0.232371 0.2178763 0.2178783536
37 0.232543 0.2175798 0.2175819488 | 38 0.232707 0.2172975 0.2172995530 | 39 0.232864 0.2170273 0.2170294143
40 0.233015 0.2167677 0.2167697871 | 41 0.233160 0.2165185 0.2165206495 | 42 0.233299 0.2162799 0.2162819803
43 0.233433 0.2160499 0.2160520439 | 44 0.233562 0.2158287 0.2158308239 | 45 0.233687 0.2156145 0.2156165914
46 0.233807 0.2154089 0.2154110467 | 47 0.233924 0.2152087 0.2152107522 | 48 0.234037 0.2150153 0.2150174100
49 0.234146 0.2148289 0.2148310092 | 50 0.234252 0.2146477 0.2146498303 | 51 0.234355 0.2144718 0.2144738657
52 0.234455 0.2143010 0.2143031079 | 53 0.234552 0.2141354 0.2141375496 | 54 0.234647 0.2139734 0.2139754782
55 0.234740 0.2138148 0.2138168890 | 56 0.234830 0.2136614 0.2136634818 | 57 0.234918 0.2135114 0.2135135465
58 0.235004 0.2133650 0.2133670788 | 59 0.235088 0.2132220 0.2132240747 | 60 0.235170 0.2130824 0.2130845301
61 0.235250 0.2129463 0.2129484410 | 62 0.235329 0.2128120 0.2128141033 | 63 0.235407 0.2126794 0.2126815152
64 0.235483 0.2125503 0.2125523737 | 65 0.235557 0.2124246 0.2124266751 | 66 0.235630 0.2123006 0.2123027182
67 0.235703 0.2121767 0.2121788039 | 68 0.235773 0.2120579 0.2120600221 | 69 0.235843 0.2119392 0.2119412796
70 0.235912 0.2118222 0.2118242717 | 71 0.235980 0.2117069 0.2117089969 | 72 0.236047 0.2115934 0.2115954535
73 0.236113 0.2114815 0.2114836398 | 74 0.236178 0.2113715 0.2113735544 | 75 0.236243 0.2112614 0.2112635028
76 0.236306 0.2111548 0.2111568696 | 77 0.236369 0.2110482 0.2110502682 | 78 0.236432 0.2109416 0.2109436984
79 0.236494 0.2108368 0.2108388512 | 80 0.236555 0.2107336 0.2107357251 | 81 0.236616 0.2106305 0.2106326287
82 0.236676 0.2105292 0.2105312514 | 83 0.236736 0.2104278 0.2104299028 | 84 0.236796 0.2103265 0.2103285830
85 0.236855 0.2102269 0.2102289799 | 86 0.236914 0.2101273 0.2101294046 | 87 0.236972 0.2100294 0.2100315440
88 0.237031 0.2099299 0.2099320238 | 89 0.237089 0.2098321 0.2098342174 | 90 0.237146 0.2097360 0.2097381234
91 0.237204 0.2096383 0.2096403702 | 92 0.237262 0.2095405 0.2095426438 | 93 0.237319 0.2094445 0.2094466285
94 0.237376 0.2093485 0.2093506391 | 95 0.237434 0.2092509 0.2092529922 | 96 0.237491 0.2091550 0.2091570550
97 0.237548 0.2090590 0.2090611437 | 98 0.237605 0.2089632 0.2089652583 | 99 0.237663 0.2088656 0.2088677172
100 0.237720 0.2087698 0.2087718840 | 101 0.237778 0.2086723 0.2086743960 | 102 0.237836 0.2085748 0.2085769348
103 0.237894 0.2084774 0.2084795004 | 104 0.237952 0.2083800 0.2083820928 | 105 0.238010 0.2082826 0.2082847119
106 0.238069 0.2081836 0.2081856795 | 107 0.238128 0.2080846 0.2080866748 | 108 0.238188 0.2079839 0.2079860204
109 0.238247 0.2078850 0.2078870716 | 110 0.238308 0.2077827 0.2077847976 | 111 0.238368 0.2076821 0.2076842291
112 0.238430 0.2075782 0.2075803383 | 113 0.238491 0.2074761 0.2074781530 | 114 0.238554 0.2073705 0.2073726484
115 0.238617 0.2072651 0.2072671754 | 116 0.238680 0.2071596 0.2071617338 | 117 0.238744 0.2070526 0.2070546509
118 0.238809 0.2069438 0.2069459280 | 119 0.238875 0.2068335 0.2068355668 | 120 0.238942 0.2067215 0.2067235688
121 0.239010 0.2066078 0.2066099356 | 122 0.239078 0.2064942 0.2064963391 | 123 0.239148 0.2063773 0.2063794399
124 0.239218 0.2062605 0.2062625794 | 125 0.239290 0.2061403 0.2061424207 | 126 0.239363 0.2060185 0.2060206350
127 0.239437 0.2058951 0.2058972241 | 128 0.239513 0.2057684 0.2057705229 | 129 0.239590 0.2056401 0.2056422013
130 0.239669 0.2055085 0.2055105954 | 131 0.239749 0.2053753 0.2053773740 | 132 0.239830 0.2052404 0.2052425389
133 0.239914 0.2051007 0.2051027648 | 134 0.239999 0.2049593 0.2049613835 | 135 0.240087 0.2048130 0.2048150725
136 0.240176 0.2046651 0.2046671612 | 137 0.240268 0.2045122 0.2045143299 | 138 0.240362 0.2043561 0.2043582453
139 0.240459 0.2041952 0.2041972525 | 140 0.240558 0.2040309 0.2040330168 | 141 0.240660 0.2038618 0.2038638853
142 0.240766 0.2036861 0.2036882082 | 143 0.240874 0.2035072 0.2035093076 | 144 0.240986 0.2033218 0.2033238783
145 0.241101 0.2031315 0.2031335850 | 146 0.241221 0.2029330 0.2029351294 | 147 0.241344 0.2027297 0.2027318301
148 0.241472 0.2025183 0.2025203932 | 149 0.241605 0.2022987 0.2023008338 | 150 0.241742 0.2020727 0.2020748167
151 0.241885 0.2018370 0.2018390586 | 152 0.242034 0.2015915 0.2015935797 | 153 0.242190 0.2013347 0.2013367553
154 0.242352 0.2010682 0.2010702556 | 155 0.242522 0.2007887 0.2007908170 | 156 0.242699 0.2004980 0.2005001134
157 0.242885 0.2001928 0.2001948932 | 158 0.243081 0.1998715 0.1998735570 | 159 0.243287 0.1995341 0.1995361508
160 0.243504 0.1991790 0.1991810874 | 161 0.243733 0.1988047 0.1988067891 | 162 0.243976 0.1984080 0.1984100567
163 0.244234 0.1979872 0.1979893403 | 164 0.244508 0.1975410 0.1975431025 | 165 0.244800 0.1970661 0.1970681952
166 0.245112 0.1965594 0.1965614953 | 167 0.245447 0.1960162 0.1960182874 | 168 0.245806 0.1954350 0.1954371336
169 0.246195 0.1948064 0.1948085475 | 170 0.246615 0.1941291 0.1941311892 | 171 0.247072 0.1933936 0.1933957148
172 0.247570 0.1925940 0.1925961010 | 173 0.248046 0.1918315 0.1918336069 | 174 0.248482 0.1911346 0.1911367257
175 0.248884 0.1904934 0.1904954899 | 176 0.249256 0.1899011 0.1899032186 | 177 0.249602 0.1893512 0.1893533002
178 0.249924 0.1888403 0.1888423549 | 179 0.250224 0.1883649 0.1883670369 | 180 0.250506 0.1879188 0.1879208690
181 0.250770 0.1875016 0.1875037338 | 182 0.251019 0.1871087 0.1871107899 | 183 0.251254 0.1867383 0.1867403756
184 0.251476 0.1863887 0.1863908413 | 185 0.251686 0.1860584 0.1860605484 | 186 0.251885 0.1857458 0.1857478683
187 0.252075 0.1854475 0.1854496124 | 188 0.252256 0.1851636 0.1851657414 | 189 0.252428 0.1848941 0.1848962177
190 0.252592 0.1846373 0.1846394407 | 191 0.252750 0.1843902 0.1843922523 | 192 0.252901 0.1841541 0.1841561935
193 0.253045 0.1839291 0.1839312400 | 194 0.253184 0.1837121 0.1837142475 | 195 0.253318 0.1835031 0.1835052001
196 0.253447 0.1833020 0.1833040823 | 197 0.253571 0.1831088 0.1831108794 | 198 0.253691 0.1829219 0.1829240205
199 0.253807 0.1827414 0.1827434945 | 200 0.253919 0.1825672 0.1825692907 | 201 0.254028 0.1823977 0.1823998449
202 0.254133 0.1822346 0.1822367028 | 203 0.254235 0.1820762 0.1820783023 | 204 0.254334 0.1819225 0.1819246363
205 0.254430 0.1817736 0.1817756980 | 206 0.254524 0.1816278 0.1816299306 | 207 0.254615 0.1814868 0.1814888793
208 0.254704 0.1813489 0.1813509889 | 209 0.254791 0.1812142 0.1812162553 | 210 0.254875 0.1810841 0.1810862224
211 0.254958 0.1809557 0.1809577900 | 212 0.255038 0.1808319 0.1808340494 | 213 0.255117 0.1807098 0.1807119031
214 0.255195 0.1805892 0.1805913496 | 215 0.255270 0.1804734 0.1804754762 | 216 0.255345 0.1803575 0.1803596455
217 0.255417 0.1802464 0.1802484882 | 218 0.255489 0.1801353 0.1801373703 | 219 0.255559 0.1800273 0.1800293766
220 0.255628 0.1799209 0.1799229621 | 221 0.255696 0.1798160 0.1798181251 | 222 0.255762 0.1797143 0.1797164051
223 0.255828 0.1796126 0.1796147181 | 224 0.255893 0.1795125 0.1795146041 | 225 0.255956 0.1794155 0.1794176011
226 0.256019 0.1793185 0.1793206281 | 227 0.256081 0.1792231 0.1792252237 | 228 0.256143 0.1791277 0.1791298485
229 0.256203 0.1790355 0.1790375776 | 230 0.256263 0.1789432 0.1789453339 | 231 0.256322 0.1788526 0.1788546542
232 0.256381 0.1787619 0.1787640008 | 233 0.256439 0.1786728 0.1786749097 | 234 0.256496 0.1785853 0.1785873793
235 0.256553 0.1784978 0.1784998736 | 236 0.256609 0.1784118 0.1784139270 | 237 0.256665 0.1783259 0.1783280040
238 0.256721 0.1782400 0.1782421048 | 239 0.256776 0.1781557 0.1781577626 | 240 0.256831 0.1780713 0.1780734433
241 0.256885 0.1779886 0.1779906793 | 242 0.256939 0.1779058 0.1779079373 | 243 0.256993 0.1778231 0.1778252174
244 0.257047 0.1777404 0.1777425195 | 245 0.257100 0.1776593 0.1776613744 | 246 0.257154 0.1775766 0.1775787202
247 0.257207 0.1774955 0.1774976179 | 248 0.257260 0.1774144 0.1774165369 | 249 0.257312 0.1773349 0.1773370064
250 0.257365 0.1772539 0.1772559674 | 251 0.257418 0.1771728 0.1771749496 | 252 0.257470 0.1770934 0.1770954811
253 0.257523 0.1770124 0.1770145053 | 254 0.257576 0.1769315 0.1769335507 | 255 0.257628 0.1768520 0.1768541441
256 0.257681 0.1767711 0.1767732315 | 257 0.257734 0.1766902 0.1766923401 | 258 0.257787 0.1766094 0.1766114699
259 0.257840 0.1765285 0.1765306208 | 260 0.257893 0.1764477 0.1764497929 | 261 0.257947 0.1763654 0.1763674618
262 0.258000 0.1762846 0.1762866766 | 263 0.258054 0.1762023 0.1762043890 | 264 0.258108 0.1761200 0.1761221234
265 0.258163 0.1760363 0.1760383569 | 266 0.258218 0.1759525 0.1759546132 | 267 0.258273 0.1758688 0.1758708923
268 0.258328 0.1757851 0.1757871941 | 269 0.258384 0.1756999 0.1757019976 | 270 0.258441 0.1756132 0.1756153040
271 0.258498 0.1755265 0.1755286348 | 272 0.258555 0.1754399 0.1754419901 | 273 0.258613 0.1753518 0.1753538503
274 0.258672 0.1752621 0.1752642169 | 275 0.258731 0.1751725 0.1751746097 | 276 0.258791 0.1750814 0.1750835106
277 0.258851 0.1749903 0.1749924386 | 278 0.258912 0.1748978 0.1748998764 | 279 0.258974 0.1748037 0.1748058255
280 0.259037 0.1747082 0.1747102873 | 281 0.259101 0.1746112 0.1746132631 | 282 0.259166 0.1745127 0.1745147544
283 0.259231 0.1744142 0.1744162775 | 284 0.259298 0.1743127 0.1743148037 | 285 0.259366 0.1742097 0.1742118499
286 0.259435 0.1741053 0.1741074176 | 287 0.259505 0.1739994 0.1740015082 | 288 0.259576 0.1738920 0.1738941235
289 0.259649 0.1737817 0.1737837533 | 290 0.259723 0.1736698 0.1736719120 | 291 0.259799 0.1735550 0.1735570907
292 0.259876 0.1734387 0.1734408028 | 293 0.259955 0.1733194 0.1733215407 | 294 0.260036 0.1731972 0.1731993078
295 0.260119 0.1730720 0.1730741079 | 296 0.260203 0.1729454 0.1729474522 | 297 0.260290 0.1728142 0.1728163287
298 0.260379 0.1726801 0.1726822497 | 299 0.260470 0.1725431 0.1725452189 | 300 0.260564 0.1724016 0.1724037358
301 0.260660 0.1722572 0.1722593107 | 302 0.260760 0.1721068 0.1721089413 | 303 0.260862 0.1719535 0.1719556415
304 0.260967 0.1717958 0.1717979143 | 305 0.261075 0.1716337 0.1716357666 | 306 0.261188 0.1714641 0.1714662055
307 0.261303 0.1712916 0.1712937412 | 308 0.261423 0.1711118 0.1711138840 | 309 0.261548 0.1709245 0.1709266470
310 0.261677 0.1707314 0.1707335409 | 311 0.261811 0.1705310 0.1705330817 | 312 0.261950 0.1703232 0.1703252842
313 0.262095 0.1701066 0.1701086707 | 314 0.262238 0.1698931 0.1698951986 | 315 0.262377 0.1696857 0.1696878439
316 0.262509 0.1694890 0.1694910648 | 317 0.262637 0.1692983 0.1693003728 | 318 0.262761 0.1691137 0.1691157562
319 0.262880 0.1689366 0.1689386916 | 320 0.262994 0.1687671 0.1687691655 | 321 0.263106 0.1686006 0.1686027078
322 0.263213 0.1684417 0.1684437684 | 323 0.263317 0.1682873 0.1682893669 | 324 0.263419 0.1681359 0.1681380127
325 0.263517 0.1679906 0.1679926669 | 326 0.263612 0.1678497 0.1678518386 | 327 0.263705 0.1677119 0.1677140401
328 0.263795 0.1675786 0.1675807479 | 329 0.263883 0.1674484 0.1674504759 | 330 0.263969 0.1673211 0.1673232202
331 0.264052 0.1671984 0.1672004558 | 332 0.264134 0.1670771 0.1670792206 | 333 0.264213 0.1669604 0.1669624681
334 0.264291 0.1668451 0.1668472389 | 335 0.264368 0.1667314 0.1667335313 | 336 0.264442 0.1666222 0.1666242953
337 0.264515 0.1665145 0.1665165752 | 338 0.264587 0.1664083 0.1664103695 | 339 0.264658 0.1663036 0.1663056765
340 0.264727 0.1662019 0.1662039684 | 341 0.264794 0.1661031 0.1661052422 | 342 0.264861 0.1660044 0.1660065492
343 0.264927 0.1659073 0.1659093617 | 344 0.264991 0.1658131 0.1658151502 | 345 0.265055 0.1657189 0.1657209689
346 0.265117 0.1656277 0.1656297598 | 347 0.265179 0.1655365 0.1655385791 | 348 0.265240 0.1654468 0.1654488969
349 0.265300 0.1653586 0.1653607118 | 350 0.265359 0.1652719 0.1652740223 | 351 0.265417 0.1651867 0.1651888273
352 0.265475 0.1651016 0.1651036572 | 353 0.265532 0.1650179 0.1650199798 | 354 0.265589 0.1649342 0.1649363264
355 0.265645 0.1648521 0.1648541641 | 356 0.265700 0.1647714 0.1647734915 | 357 0.265755 0.1646907 0.1646928412
358 0.265810 0.1646101 0.1646122133 | 359 0.265864 0.1645310 0.1645330732 | 360 0.265917 0.1644533 0.1644554195
361 0.265971 0.1643742 0.1643763221 | 362 0.266023 0.1642981 0.1643001745 | 363 0.266076 0.1642205 0.1642225832
364 0.266128 0.1641444 0.1641464760 | 365 0.266180 0.1640683 0.1640703887 | 366 0.266232 0.1639922 0.1639943215
367 0.266283 0.1639176 0.1639197364 | 368 0.266335 0.1638416 0.1638437087 | 369 0.266386 0.1637671 0.1637691625
370 0.266437 0.1636925 0.1636946354 | 371 0.266487 0.1636195 0.1636215883 | 372 0.266538 0.1635450 0.1635470993
373 0.266589 0.1634705 0.1634726294 | 374 0.266639 0.1633975 0.1633996384 | 375 0.266690 0.1633231 0.1633252066
376 0.266740 0.1632502 0.1632522529 | 377 0.266791 0.1631758 0.1631778590 | 378 0.266841 0.1631028 0.1631049425
379 0.266892 0.1630285 0.1630305867 | 380 0.266943 0.1629542 0.1629562500 | 381 0.266993 0.1628813 0.1628833895
382 0.267044 0.1628070 0.1628090909 | 383 0.267095 0.1627327 0.1627348113 | 384 0.267146 0.1626585 0.1626605510
385 0.267198 0.1625828 0.1625848543 | 386 0.267249 0.1625085 0.1625106326 | 387 0.267301 0.1624329 0.1624349754
388 0.267353 0.1623572 0.1623593381 | 389 0.267406 0.1622802 0.1622822667 | 390 0.267459 0.1622031 0.1622052160
391 0.267512 0.1621261 0.1621281860 | 392 0.267565 0.1620491 0.1620511766 | 393 0.267619 0.1619706 0.1619727355
394 0.267673 0.1618922 0.1618943159 | 395 0.267728 0.1618124 0.1618144662 | 396 0.267783 0.1617325 0.1617346386
397 0.267839 0.1616513 0.1616533826 | 398 0.267896 0.1615686 0.1615706992 | 399 0.267953 0.1614859 0.1614880398
400 0.268010 0.1614033 0.1614054042 | 401 0.268068 0.1613192 0.1613213434 | 402 0.268127 0.1612338 0.1612358587
403 0.268187 0.1611469 0.1611489513 | 404 0.268248 0.1610585 0.1610606226 | 405 0.268309 0.1609702 0.1609723213
406 0.268371 0.1608805 0.1608826004 | 407 0.268434 0.1607894 0.1607914613 | 408 0.268499 0.1606954 0.1606974595
409 0.268564 0.1606014 0.1606034887 | 410 0.268630 0.1605060 0.1605081039 | 411 0.268697 0.1604092 0.1604113067
412 0.268766 0.1603096 0.1603116544 | 413 0.268836 0.1602085 0.1602105936 | 414 0.268907 0.1601060 0.1601081259
415 0.268980 0.1600007 0.1600028102 | 416 0.269054 0.1598940 0.1598960918 | 417 0.269130 0.1597844 0.1597865310
418 0.269207 0.1596735 0.1596755717 | 419 0.269286 0.1595597 0.1595617756 | 420 0.269367 0.1594430 0.1594451461
421 0.269450 0.1593236 0.1593256867 | 422 0.269535 0.1592013 0.1592034011 | 423 0.269622 0.1590762 0.1590782930
424 0.269712 0.1589468 0.1589489292 | 425 0.269804 0.1588147 0.1588167520 | 426 0.269898 0.1586797 0.1586817654
427 0.269996 0.1585390 0.1585411035 | 428 0.270096 0.1583955 0.1583976435 | 429 0.270199 0.1582479 0.1582499562
430 0.270306 0.1580945 0.1580966156 | 431 0.270416 0.1579370 0.1579390631 | 432 0.270529 0.1577752 0.1577773058
433 0.270647 0.1576064 0.1576084907 | 434 0.270769 0.1574320 0.1574340601 | 435 0.270895 0.1572519 0.1572540246
436 0.271027 0.1570634 0.1570655404 | 437 0.271163 0.1568694 0.1568714776 | 438 0.271305 0.1566669 0.1566689973
439 0.271453 0.1564560 0.1564581181 | 440 0.271608 0.1562353 0.1562374362 | 441 0.271769 0.1560063 0.1560083972
442 0.271938 0.1557661 0.1557681807 | 443 0.272115 0.1555147 0.1555168162 | 444 0.272301 0.1552508 0.1552529163
445 0.272497 0.1549730 0.1549751007 | 446 0.272703 0.1546813 0.1546834123 | 447 0.272920 0.1543744 0.1543764821
448 0.273150 0.1540494 0.1540515381 | 449 0.273394 0.1537051 0.1537072351 | 450 0.273653 0.1533401 0.1533422389
451 0.273928 0.1529531 0.1529552277 | 452 0.274222 0.1525400 0.1525420843 | 453 0.274536 0.1520994 0.1521015278
454 0.274874 0.1516260 0.1516280963 | 455 0.275237 0.1511185 0.1511205686 | 456 0.275630 0.1505701 0.1505721709
457 0.276055 0.1499783 0.1499803758 | 458 0.276517 0.1493364 0.1493385389 | 459 0.277023 0.1486352 0.1486373408
460 0.277578 0.1478683 0.1478703608 | 461 0.278190 0.1470251 0.1470271790 | 462 0.278869 0.1460927 0.1460948369
463 0.279627 0.1450558 0.1450579260 | 464 0.280479 0.1438952 0.1438973390 | 465 0.281444 0.1425870 0.1425890912
466 0.282547 0.1410998 0.1411018926 | 467 0.283821 0.1393928 0.1393949057 | 468 0.285310 0.1374123 0.1374144459
469 0.287073 0.1350877 0.1350898279 | 470 0.289197 0.1323162 0.1323183021 | 471 0.291806 0.1289551 0.1289572368
472 0.295092 0.1247895 0.1247916070 | 473 0.299363 0.1194871 0.1194891591 | 474 0.305152 0.1125001 0.1125022153
475 0.313471 0.1028583 0.1028604153 | 476 0.326528 0.0886583 0.0886603522 | 477 0.350431 0.0655455 0.0655476139
478 0.415737 0.0205830 0.0205850940
```

**Stage-1 rate lines (`k`, $C_k$, $D_k^{\mathrm{rate}}$, `c_k_ub`, `min_sig_lb`, `rhs_ub`, `D_gap_lb`, `worst_c`):**
```
3 0.169925004 3.812655564  0.1699250015  0.0844600306  3.8126555607  0.0000000033  67
4 0.087462844 5.134571071  0.0874628413  0.0923931643  5.1345710678  0.0000000032  302
5 0.044394122 6.346253504  0.0443941194  0.0960543406  6.3462535009  0.0000000031  324
```

## 6A. Hidden telescoping paths

Set switches $e_1 = 0.03554456$, $e_2 = 0.06238081$, and $e_{\mathrm{hi}} = 0.215$. For $e_{\mathrm{start}} \in [0, e_{\mathrm{hi}})$, build a Section 2 path from side-1 raw to side-2 full raw using Section 6 splits on active intervals of $[e_{\mathrm{start}}, e_{\mathrm{hi}}]$ cut by $e_1, e_2$: $k = 5$ on $[e_{\mathrm{start}}, e_1]$ if $e_{\mathrm{start}} < e_1$; $k = 4$ on $[\max(e_{\mathrm{start}}, e_1), e_2]$ if $e_{\mathrm{start}} < e_2$; $k = 3$ on $[\max(e_{\mathrm{start}}, e_2), e_{\mathrm{hi}}]$. Subdivide each active interval into $K = 10^{20}$ equal parts with independent splits at positive points (retaining both depths at switches strictly above $e_{\mathrm{start}}$). Since $B_3(0.215) < 0.9905 < 1$, price the final piece at $(0.785, 1)$. Within each constant-$k$ interval, slopes $< 7$ and lengths $< 1$ keep adjacent changes $\le 10/K$ per coordinate; switch pieces at $e_1, e_2$ take the larger of the two verified depths at that switch, and piece $0$ has $B_0 = 0$; path length $\le 3K + 4$.

## 6B. Root weight classes and cyclic-block common embedding

At the root set $m = l + 7$, $A_* = 0.77427175 < \alpha = 9678397/12500000 = 0.77427176$, $z = 1 - A_* = 0.22572825$, $d = \lfloor zm/2 \rfloor$, $N = m - 2d$, $D = h_0$. Apply Section 4 with the embedding below and replace its correction stage by Sections 6B–6D. Classify each nonzero-tag correction $p' + R u$ ($p' \in \mathcal G_{a_*}$) by $|p'|$ using the 24 root rows below (columns: `class`, $\theta$, $\rho$, $p_c/q_c$, $e_*$, $\nu$, $e_T$, $e_D$, $t$, $v$, $\lambda$, $\eta$, $q_{\mathrm{val}}$): `light` takes $|p'| \le (1 + \theta_0) d$, `mid1`–`mid22` take $(1 + \theta_-) d < |p'| \le (1 + \theta) d$, and `heavy` takes $|p'| > (1 + \theta_{22}) d$.

```
light 0.206381 0.26549199 1/1   0.0       0.11018905 0.0       0.0       0.1920000 2.598482899 0.465873592 0.211883853 0.699430134
mid1  0.209489 0.25949510 75/289 0.06189265 0.10770012 0.04583054 0.04583049 0.1802000 2.648501984 0.466919599 0.211184095 0.691391797
mid2  0.210333 0.25788117 409/1586 0.06378497 0.10703028 0.04733601 0.04733596 0.1784000 2.656472286 0.467082439 0.211065864 0.690174012
mid3  0.210585 0.25740049 313/1216 0.06430387 0.10683078 0.04775197 0.04775192 0.1778000 2.659128873 0.467137596 0.211027500 0.689768588
mid4  0.210662 0.25725373 62/241 0.06445922 0.10676987 0.04787635 0.04787630 0.1778000 2.659128873 0.467137596 0.211027500 0.689768588
mid5  0.210686 0.25720799 107/416 0.06450672 0.10675089 0.04791485 0.04791480 0.1776000 2.660020592 0.467155932 0.211014665 0.689633503
mid6  0.210693 0.25719465 116/451 0.06452154 0.10674535 0.04792620 0.04792615 0.1776000 2.660020592 0.467155932 0.211014665 0.689633503
mid7  0.210695 0.25719084 116/451 0.06452586 0.10674377 0.04792940 0.04792935 0.1776000 2.660020592 0.467155932 0.211014665 0.689633503
mid8  0.210696 0.25718894 134/521 0.06452709 0.10674298 0.04793087 0.04793082 0.1776000 2.660020592 0.467155932 0.211014665 0.689633503
mid9  0.210698 0.25718513 170/661 0.06452771 0.09014582 0.06452766 0.04793203 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid10 0.210702 0.25717750 197/766 0.06452894 0.09014272 0.06452889 0.04793333 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid11 0.210710 0.25716226 287/1116 0.06453141 0.09013651 0.06453136 0.04793592 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid12 0.210727 0.25712987 577/2244 0.06453635 0.09012427 0.06453630 0.04794206 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid13 0.210762 0.25706320 100/389 0.06454684 0.09009782 0.06454679 0.04795377 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid14 0.210835 0.25692417 102/397 0.06456845 0.09004376 0.06456840 0.04797902 0.1580000 2.752372065 0.469043602 0.209603367 0.676535380
mid15 0.210988 0.25663292 29/113 0.06461352 0.08993003 0.06461347 0.04803124 0.1578000 2.753381522 0.469063616 0.209587024 0.676403197
mid16 0.211310 0.25602064 85/332 0.06470805 0.08969132 0.06470800 0.04814118 0.1578000 2.753381522 0.469063616 0.209587024 0.676403197
mid17 0.211992 0.25472679 148/581 0.06490723 0.08918712 0.06490718 0.04837315 0.1576000 2.754374402 0.469083967 0.209570957 0.676271045
mid18 0.213460 0.25195539 161/639 0.06533011 0.08811059 0.06533006 0.04886974 0.1570000 2.757395298 0.469144521 0.209522268 0.675874774
mid19 0.216729 0.24585034 237/964 0.06624514 0.08575067 0.06624509 0.04995868 0.1560000 2.762430576 0.469246364 0.209441259 0.675214936
mid20 0.224591 0.23153758 185/799 0.06830617 0.08028118 0.06830612 0.05249055 0.1534000 2.775684639 0.469513241 0.209225401 0.673502973
mid21 0.247541 0.19264256 309/1604 0.07339556 0.06581470 0.07339551 0.05925634 0.1472000 2.808196641 0.470163981 0.208683918 0.669441988
mid22 0.320000 0.09561849 1/4   0.08932905 0.01735299 0.08932900 0.06699674 0.1350000 2.876156848 0.471508992 0.207498139 0.661541834
heavy 0.500000 0.0       0/1   0.15036254 0.0       0.15036249 0.0       0.1000000 3.111859706 0.475896349 0.202921516 0.639605058
```

**Cyclic overlapping blocks.** For each middle class with $\beta_c = p_c/q_c$, partition $[2d]$ in order into $q_c$ consecutive pieces $B_0, \dots, B_{q_c-1}$ as equal as possible (longer first) and set $I_s = \bigcup_{r=0}^{p_c-1} B_{(s+r) \bmod q_c}$ ($0 \le s < q_c$). Every coordinate lies outside exactly $q_c - p_c$ layouts, so $\sum_{s=0}^{q_c-1} |p' \setminus I_s| = (q_c - p_c)|p'|$ for all $d \ge 1$. Hence $|p'| > (1 + \theta_-) d$ guarantees a lex-first layout $s$ with $|p' \setminus I_s| > (1 - \beta_c)(1 + \theta_-) d$; assign $p'$ there. Since $q_c \le 2244$, $|I_s| = 2\beta_c d + O(1)$ and $|[2d] \setminus I_s| = 2(1 - \beta_c) d + O(1)$. With 1 unrestricted light layout, there are $M_{\mathrm{tot}} = 15781$ bucket layout entries (15330 distinct coordinate subsets $I_s$); heavy uses ordinary slices.

**Root common embedding.** Keep slab labels $a$ (weight in $[d-\tau, d]$, initially $\ge 2^{2d}/4$) with $|a \cap I_s| \ge (\beta_c - 0.0000002) d$ in all 15780 middle layout entries simultaneously (Hoeffding failure $\le \exp(-\Omega(d))$ per layout; union bound leaves $\ge 2^{2d}/8$ labels eventually). For each layout $t \le 15781$ with $(\theta, \rho, \beta_c)$, set $k_t = \lfloor \rho h \rfloor$ and $S_{a,t} = \{p' \in \mathcal G_a : |p'| \le (1 + \theta) d\}$ ($\rho < 1 - H(\theta)$ gives $|S_{a,t}| 2^{k_t} \le 2^D$ eventually). Greedily build $k_t$-dim $V_t \subseteq \mathbb F_2^{I_t}$ maximizing survival with $T_a$ injective on $V_t$; $\operatorname{rank}(T_a|_{I_t}) \ge (\beta_c - 0.0000002) d > \rho d$ (so $\operatorname{rank}(T_a|_{I_t}) - k_t = \Omega(d)$ since $h = d + o(d)$, and rank is $h$ on light), leaving fixed $\mathcal L_0$ with $|\mathcal L_0| \ge 2^{2d}/16$. Section 4A with $M = 15781, C_{\mathrm{pen}} = 524288 = 2^{19}$ gives common $R \in \mathbb F_2^{2d \times h}$, retained $V'_t \subseteq \mathbb F_2^{I_t}$ ($V'_t \cap \operatorname{im}(R) = \{0\}$, retained $k_t = \rho h - O(\log d)$), and $|\mathcal L_{\mathrm{good}}| > 2^{2d}/128$ labels (fitting $m = l + 7$) with $T_a R$ invertible and cap $S_{\mathrm{root}} := 1048576(2d + 1)$ across all 15781 layouts. Complete $R$ to $Z'_t$ ending in the $V'_t$ basis, fix base $[Z \mid R]$, write $Z'_t = Z U_t + R J_t$ ($U_t$ invertible), and use side-1 seed $(r_*, E U_t)$, $M'_t = M U_t + J_t$, unchanged $c, u, S_0, Y$, $z_* = u + M'_t q'_0 + c$, and $p' = Z'_t q'_0 + R(z_* + u)$. Fixing the first $D - k_t$ bits of $q'_0$ gives buckets of cap $S_{\mathrm{root}}$ ($2^{6d + o(d)}$ setup; small-$l$ failures use fallback).

## 6C. Lifting a folded suffix read through a hidden bucket position

For every layout, bucket $b_{\mathrm{out}} \in \mathbb F_2^{D-k}$, and $u \ne 0$, use $S_{\mathrm{root}}$ slots, assigning active corrections in lex order of $g \in \mathbb F_2^k$ and dummy $(g, z_*) = (0, 0)$ with zero coefficients to unused slots. All 15781 bucket layouts and heavy run on every query. One slot needs $e_{z_*} \otimes e_g \otimes e_{x(g) + Y}$ with $x(q) = r_* + E U(b_{\mathrm{out}}, q) = x_0 + E_0 q$ local to side 1.

**Public matrices $(P, H)$.** For each layout with retained $k = \rho h - O(\log d)$ and class rate $\nu$, set $r = \lfloor \nu h \rfloor$ and greedily build $k \times r$ binary $P, H$ (prefixes $P_j, H_j$) row-pair by row-pair minimizing $\mathbb E[Z_0 + \sum_{j=1}^r W_j/(2(r+1) 2^j (3/2)^k)]$, where $Z_0$ counts $v \ne 0$ lacking a row with $(Pv)_s = 0, (Hv)_s = 1$ (mean $(2^r - 1)(3/4)^k$) and $W_j = \sum_{v \in \mathbb F_2^j \setminus \{0\}} 2^{k - |P_j v|}$ (mean $(2^j - 1)(3/2)^k$). Since $0 < \nu < 0.4150374\,\rho < \rho\log(4/3)$, the initial mean is $< 1$ eventually (small-$h$ fallback), achieving $Z_0 = 0$ and $W_j \le 2(r+1) 2^j (3/2)^k$ in $2^{3r}\operatorname{poly}(k+1)$ ops per layout.

**Affine bucket lift.** Draw fresh uniform $y \in \mathbb F_2^k$, $B \in \mathbb F_2^{N \times r}$; set $i = g + y$, $L = H + \operatorname{diag}(y) P$, $C = B + E_0 L$. Side 1 uses $(i, B)$; side 2 uses $(y, C)$. Every $L_j$ has full column rank $j$ by $Z_0 = 0$. Put $F_{j,\beta} = \sum_{v \in \mathbb F_2^j} \chi_\beta(x(g + L_j v) + B_j v) e_{g + L_j v}$; top $F_{r,\beta}$ and differences $F_{j-1,\beta} - F_{j,\beta}$ ($1 \le j \le r$) telescope to $F_{0,\beta} = \chi_\beta(x(g)) e_g$.
- **Side 1** (pairs $(q, w)$ denoting $\chi_\beta(w) e_q$): for $F_{r,\beta}$, list $(q, x(q))$ for all $q \in \mathbb F_2^k$ (selecting $q = g$) plus $(q, x(q) + B_r v)$ for $v \ne 0$ and $q = i + H_r v + b$ with $\operatorname{supp}(b) \subseteq \{s : (P_r v)_s = 0\}$ (selecting $q = g + L_r v$); for difference $j$, list only $v \in \mathbb F_2^j$ with last bit $1$ and negative sign. Extra lengths are $\le W_j$.
- **Side 2** (bucket Walsh rows $\chi_\gamma$): since $x(g + L_j v) + B_j v = x(g) + C_j v$, inversion gives $F_{j,\beta} = 2^{j-k}\chi_\beta(x(g))\sum_{L_j^\top \gamma = C_j^\top \beta} \chi_\gamma(g)\chi_\gamma$ (size $2^{k - j}$ via echelon form; differences concatenate $j - 1$ and $j$, size $3 \cdot 2^{k - j}$).

**Combining coordinates.** Each bucket piece $H_\beta$ uses a fresh Section 6A hidden path for $e_{z_*}$ and a Section 3 suffix degree per hidden piece $J'$. Writing Section 3's side-1 frequency multiplier as $\chi_\beta(w) P_\beta$ and side-2 residual as $E_\beta = \chi_\beta(Y) - P_\beta$, side 1 takes products of $J'$'s hidden side-1 list, raw bucket $q$, and Section 3's side-1 list at $w$; side 2 takes products of $J'$'s hidden side-2 list, $H_\beta$'s bucket Walsh rows at exceptional $\beta$, and $\chi_\beta$ (factor $2^{-N} E_\beta$). Summing supplies $e_{z_*} \otimes e_g \otimes e_{x(g) + Y}$ identically with exact one-server privacy (uniform $(i, B)$ and $(y, C)$, fresh slot/path coins).

## 6D. Restricted endpoints, root costs, and exact rational certificate

Orient Section 6 paths with projections on side 1 and raw reads on side 2. For `heavy`, run Section 4 in $[Z \mid R]$ with one slot per $(q_0, u)$ ($u \ne 0$), privately zeroing non-heavy words. Each root row runs Section 6A's path from $e_T$ on top/heavy and from $e_D$ on every difference $j = 1, \dots, r$.

**Public weight filters on initial raw first endpoints.** In every non-light row (preceding cutoff $\theta_-$, block fraction $\beta_c = p_c/q_c$), restrict the raw first endpoint $A_0$: (1) on `heavy` and the $v = 0$ term of a middle top, keep only $z' \in \mathbb F_2^h$ with whole weight $|Z' q'_0(q) + R(z' + u)| > (1 + \theta_-) d$; (2) on $v \ne 0$ terms of a middle top and all middle differences $j = 1, \dots, r$, keep only $z'$ with outside-block weight $|(Z' q'_0(q) + R(z' + u)) \setminus I| > (1 - \beta_c)(1 + \theta_-) d$. Since $V'_t \subseteq \mathbb F_2^{I_t}$, coordinates outside $I_t$ depend only on $(b_{\mathrm{out}}, z', u)$ and are invariant across all $q$ and all shifts $L_j v$, so every real target passes while preserving privacy.

Every non-light row has $0 < e_* < 2 - 2 H((1 + \theta_-)/2)$. By bijectivity of $(q'_0, z') \mapsto Z' q'_0 + R(z' + u)$ at fixed $u$, the whole-weight list totals $\le 2^{D + (1 - e_*) h + o(h)}$, and the outside-block list totals $\le 2^{D - k + (1 - (1 - \beta_c) e_*) h + o(h)}$ (constant per bucket across $q$). On a middle top, $v = 0$ costs $\le 2^{D + (1 - e_*) h + o(h)}$ and $v \ne 0$ multiplies by $W_r \le 2^{k + (-0.4150374\,\rho + \nu) h + o(h)}$, both fitting $2^{D + (1 - e_T) h + o(h)}$ since $e_T \le \min(e_*, (1 - \beta_c) e_* + 0.4150374\,\rho - \nu)$. On middle difference $j$, multiplying by $W_j \le 2^{k + (-0.4150374\,\rho + j/h) h + o(h)}$ gives $\le 2^{D + ((1 - e_D) - 0.4150374\,\rho + j/h) h + o(h)}$ since $e_D \le (1 - \beta_c) e_*$.

**Effective rates and verification.** Factor out $2^D$ at fixed $u$. Unadjusted path pairs are $(a, b) = (1 - e, B_k(e))$ plus final $(0.785, 1)$ ($+10/K$ per coordinate). Adjust heavy unchanged; adjust top to $(a, b - \nu)$ and difference $j$ to $(a - 0.4150374\,\rho + j/h, b - j/h)$ (note $b'$ may be negative while $D + b' h > 0.85 h > 0$, and Section 5's (3)–(4) hold for all real $(a_i, b_i)$). Use each row's $(t, v, \lambda, \eta)$ in (4) with budgets $A_*$. Since $0 < t < 1$, $a' + t b'$ on difference $j$ increases with $j/h \in [0, \nu]$, so $j/h = \nu$ upper-bounds all $j \le r$. All 207 active top and difference endpoints across all 24 rows (including both depths at active switches $e_1, e_2$ and final $(0.785, 1)$) are verified below.

All decimals are exact rationals. Check the finite inequalities:
1. $0.4150374 < 1 - \log(3/2)$ (gap $> 9.9 \times 10^{-8}$).
2. Shared Stage-1 table (478 classes): $0 < \theta_1 < \dots < \theta_{478} < 1/2$, $0 < \rho_c < 1 - H(\theta_c)$ ($1 \le c \le 478$, min gap $> 2.050e-06$); for $k \in \{3, 4, 5\}$, $C_k > c_k$ (min gap $> 2.558e-09$) and $D_k^{\mathrm{rate}} > k + \frac{1}{2} + \sum_{j=1}^{k-1} c_j - k c_k - \sigma_{k,c}$ for all $1 \le c \le 479$ (min gap $> 3.108e-09$); $B_3(0.215) \le 0.98964595026 < 0.995 < 1$.
3. Root table (24 rows): $\theta_0 < \dots < \theta_{22} < 1/2$; on bucket rows (`light`, `mid1`–`mid22`) $0 < \rho < 1 - H(\theta)$ and $0 < \nu < 0.4150374\,\rho$; on middle rows $\rho < \beta_c - 0.0000002$, $0 < e_T \le \min(e_*, (1 - \beta_c)e_* + 0.4150374\,\rho - \nu)$, $0 < e_D \le (1 - \beta_c)e_*$; on non-light rows $0 < e_* < 2 - 2 H((1 + \theta_-)/2)$; on `heavy` $0 < e_T \le e_*$; on all 24 rows $0 < t < 1$, $0 < v < 4$, $0 < \lambda, \eta < 1/2$, and $q_{\mathrm{val}} - Q(t, v, \lambda, \eta) > 10^{-9}$ (min gap $> 2.548e-09$).
4. For all 207 active endpoints across all 24 rows (including both depths at active switches $e_1, e_2$ and final $(0.785, 1)$), form $(a', b')$ before $+10/K$ and check, with $\psi = a' + t b' + 100/K$,
$$
(1 + t) A_* - z(1 + t + \psi/2) - (1 - z) q_{\mathrm{val}} > 10^{-8}. \tag{5}
$$
Affineness extends (5) across every segment. For exact integer interval verification, reduce $\ln$ arguments by powers of $2$ to $u \in [1, 2]$, set $w = (u - 1)/(u + 1)$, and enclose $\ln u$ by $2\sum_{j=0}^{59} w^{2j+1}/(2j+1)$ plus upper remainder $2 w^{121}/(121(1 - w^2))$ (dividing by $\ln 2$ for $\log u$); for $\exp(x)$ use reciprocals when $x < 0$ and degree-100 Taylor with upper remainder $2 x^{101}/101!$ for $0 \le x \le 8$. Outward rounding at internal integer scale $10^{35}$ certifies all global constants ($1 - \log(3/2) > 0.4150374992$), all 478 Stage-1 classes and 1437 Stage-1 rate bounds, all 24 root rows, and all 207 active endpoint comparisons in (5) with minimum $q$-gap $> 2.548e-09$ and minimum surplus $> 1.783402e-08$.

Evaluated outward-rounded root interval certificate (scale $10^{35}$, displayed conservatively to $10^{-10}$; `Q_ub` rounds up, lower-bound columns round down):

```
class  rho_lb_1-H(th)  es_lb_2-2H     Q_ub          q_gap_lb      min_surp_lb   worst_ep
light  0.2654920358    0.0000000000   0.6994301307  0.0000000033  0.0000000232  top:k4_e1
mid1   0.2594951538    0.0618927015   0.6913917937  0.0000000033  0.0000000202  top:k4_s
mid2   0.2578812247    0.0637850155   0.6901740092  0.0000000028  0.0000000180  top:k4_s
mid3   0.2574005410    0.0643039184   0.6897685849  0.0000000031  0.0000000186  top:k4_s
mid4   0.2572537754    0.0644592684   0.6897685849  0.0000000031  0.0000000186  top:k4_s
mid5   0.2572080407    0.0645067747   0.6896334996  0.0000000034  0.0000000179  top:k4_s
mid6   0.2571947024    0.0645215855   0.6896334996  0.0000000034  0.0000000197  top:k4_s
mid7   0.2571908915    0.0645259056   0.6896334996  0.0000000034  0.0000000199  top:k4_s
mid8   0.2571889861    0.0645271400   0.6896334996  0.0000000034  0.0000000187  top:k4_s
mid9   0.2571851753    0.0645277572   0.6765353766  0.0000000034  0.0000000179  top:k3_s
mid10  0.2571775538    0.0645289915   0.6765353766  0.0000000034  0.0000000178  top:k3_s
mid11  0.2571623111    0.0645314603   0.6765353766  0.0000000034  0.0000000179  top:k3_s
mid12  0.2571299223    0.0645363980   0.6765353766  0.0000000034  0.0000000213  top:k3_s
mid13  0.2570632474    0.0645468913   0.6765353766  0.0000000034  0.0000000204  top:k3_s
mid14  0.2569242168    0.0645684979   0.6765353766  0.0000000034  0.0000000261  top:k3_s
mid15  0.2566329737    0.0646135749   0.6764031943  0.0000000027  0.0000000239  top:k3_s
mid16  0.2560206935    0.0647081035   0.6764031943  0.0000000027  0.0000000226  top:k3_s
mid17  0.2547268387    0.0649072772   0.6762710425  0.0000000025  0.0000000195  top:k3_s
mid18  0.2519554425    0.0653301634   0.6758747710  0.0000000030  0.0000000234  top:k3_s
mid19  0.2458503850    0.0662451914   0.6752149329  0.0000000031  0.0000000187  top:k3_s
mid20  0.2315376302    0.0683062248   0.6735029702  0.0000000028  0.0000000194  top:k3_s
mid21  0.1926426121    0.0733956139   0.6694419847  0.0000000033  0.0000000184  top:k3_s
mid22  0.0956185422    0.0893290967   0.6615418306  0.0000000034  0.0000876345  top:k3_s
heavy  0.0000000000    0.1503625900   0.6396050547  0.0000000033  0.0038880057  top:k3_s
```

Fixing one common root matrix $G$ across all polynomially many groups via Section 5 proves worst-case list lengths $2^{A_* m + o(m)}$ on both servers.

## 7. Uniform bit-operation and storage accounting

All counts (24 root classes, 15781 bucket layouts, 479 Stage-1 classes, $q_c \le 2244$, $k \le 5$, $K = 10^{20}$) are constant. Small-$n$ fallbacks and subexponential factors are uniform; every indexing, elimination, arithmetic, and transient memory step costs polynomial bits per item. Addresses use $O(m + 1)$ bits; the client rebuilds public parameters uniformly from $n$ with no advice.

**Storage $S(n) = O(n)$ (and combined).** Each Section 6 split stores $O(2^h)$ entries per side across its 479 Stage-1 classes (shared across $S_{\mathrm{slot},c}$ slots) and stages $j \le k$; constant path length gives $O(2^h)$ hidden entries per side. Suffix dictionaries take $O(K 2^N) = O(2^N)$ entries per side. Each of the 15781 bucket layouts stores hidden and suffix dictionaries tensored with raw bucket entries on side 1 and bucket Walsh entries on side 2 (shared across all slots and difference lengths $j \le r$, as all differences share one starting point $e_D$), totaling $O(2^{D - k} 2^{k + h + N}) = O(2^m) = O(2^l)$ $\mathbb F_3$-values (2 bits each). Heavy slices, outer Walsh transform, and fallbacks fit the same bound. Flat packing uses $O(\log m)$ metadata, so $|D'_1|, |D'_2|$, and $|D'_1| + |D'_2|$ are $O(n)$ bits.

**Preprocessing $P(n) = O(n^2)$.** $\mathbb F_3$-FWHT butterflies, bucket masking/inversion, basis changes, permutations, padding, and packing take $2^m \operatorname{poly}(m)$ bit ops. Root common embedding over 15781 layouts takes $2^{6d + o(m)} = 2^{3zm + o(m)}$; per-layout Section 6C matrices $(P, H)$ take $15781 \cdot 2^{3r}\operatorname{poly}(k+1) \le 2^{0.34 h + o(h)}$. Section 6 Stage-1 common embedding on $\ell \le 0.215 h$ takes $2^{6d' + o(h)} \le 2^{0.65 h + o(h)}$, and bit-by-bit greedy $(G_1, \{G_{j,c}\})$ takes $2^{(k - 1/2)\ell + o(h)} \le 2^{0.55 h + o(h)}$. Root $G$ and 16-block covers take $2^{2h + o(m)} + 2^{3\lceil N/16 \rceil + o(m)}$. Charging all public setup to both servers gives $P(n) = O(n \operatorname{polylog} n + n^{0.68}) \le O(n^2)$.

**Client work $L(n) = O(n^\alpha)$.** Client public setup takes $2^{\max(3z, 3/16) m + o(m)} \le 2^{0.678 m + o(m)}$. Per Section 6 split, prefix masks number $\le 479 S_{\mathrm{in}} k 2^b = 2^{h + o(h)}$; on side 2, outer Stage-1 filter tests number $\le 479 S_{\mathrm{in}} 2^{\ell + h'} = 2^{1.5\ell + o(h)} \le 2^{0.33 h + o(h)}$ and every passing tuple extends with $\operatorname{poly}(h)$ work per leaf ($B_k(e) \le 1$), giving crude bound $2^{4h + o(h)}$ per hidden path. Across $2^{2d + o(m)}$ root keys (including $S_{\mathrm{root}}$ slots and bucket prefixes), child generation and root filter scans cost $\le 2^{2d + 4h + o(m)} = 2^{3zm + o(m)} \le 2^{0.678 m + o(m)} \ll 2^{A_* m}$. Suffix enumeration (direct on side 1; exceptions then full-rank $L_j^\top \gamma = C_j^\top \beta$ on side 2, skipping empty hidden lists), message encoding, and $\mathbb F_3$ dot products take $\operatorname{poly}(m)$ per address, giving $L(n) \le 2^{A_* m + o(m)}$.

**Probes $T(n)$, communication $C(n)$, and server work $U(n)$ (all $O(n^\alpha)$).** Each address and two-bit reply takes $O(m + 1)$ bits. Each server parses its list once, performs 2 bit probes per entry (counting repetitions), and spends $\operatorname{poly}(m)$ bit ops per entry on decoding, addressing, memory reads, and reply assembly, giving $T, C, U \le 2^{A_* m + o(m)}$. Since $m = \lceil \log n \rceil + 7$ and $A_* = 0.77427175 < 9678397/12500000 = \alpha$, the gap $5 \times 10^{-8}$ absorbs all constants and $2^{o(m)}$ factors for large $n$ (small $n$ are bounded constants), jointly proving all six bounds with indices $\alpha, 1, \alpha, 2, \alpha, \alpha$ in order $T, S, C, P, U, L$.
