# Two-server PIR with Stage-1 bucketed successive projections and Hoeffding-tightened cyclic-block affine bucket reads

## 1. Result

Put $\alpha = 7742719/10000000 = 0.7742719$ exactly. We give a uniform, single-round, stateless-client two-server PIR-with-preprocessing protocol for every static $n$-bit database ($n \ge 2$) and every index $i \in [n]$. Correctness is perfect ($\Pr = 1$ on every randomness branch) and the complete view of either noncolluding server is perfectly private without computational assumptions, private hints, or prior query state. Joint worst-case bounds for one uniform protocol and parameter tuple are
$$
T(n),\, C(n),\, U(n),\, L(n) = O(n^\alpha)\ \text{each},\qquad S(n) = O(n)\ \text{(also combined)},\qquad P(n) = O(n^2).
$$
Constants are enormous; we make no constant-probe claim (`constant_probe_bound = null`).

Building on Henzinger–Ragavan (EUROCRYPT 2026), `7d6771fa`, `9afbbf2b` (`0.774344`), `d17641d6` (`0.774332`), `baf66ff4` (`0.774316`), `a574d9c8` (`0.7743152`), `fa3b671d` (`0.7743150`), `9b6fd716` (`0.774276`), `2e08ea5e` (`0.7742752`), `36710c47` (`0.774273`), `8b97ed0b` (`0.7742725`), and `ca04d285` (`0.7742722`), we refine `9b6fd716`'s **Stage-1 weight-class bucketed successive projections** from 12 to **268 shared bucketed classes** (+1 heavy = 269 total, $C_{\mathrm{in}} = 2^{14} = 16384$, $S_{\mathrm{in}} = 32768(2d'+1)$) and refine the Hoeffding-tightened root cyclic-block partition to 19 classes (17 middle, 8306 layout entries across 8306 distinct coordinate subsets, $q_c \le 1094$, $C_{\mathrm{pen}} = 2^{19} = 524288$, $S_{\mathrm{root}} = 1048576(2d+1)$, margin $0.000001$), lowering the proved exponent to $7742719/10000000 = 0.7742719$ at $S(n) = O(n)$. All global, 268 Stage-1 classes, 807 Stage-1 rate bounds, 19 root rows, and 165 active endpoint inequalities are certified inline in pure-integer outward-rounded interval arithmetic at internal scale $10^{35}$.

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

**Stage-1 bucket embedding.** Apply Section 4's selector $T_{a'}$ of rank $h' = d' + r'$ ($D' = 2d' - h'$) on candidates $a' \in \mathbb F_2^{2d'}$ of weight in $[d' - \tau', d']$ ($\ge 2^{2d'}/4$ by Chebyshev and symmetry). Using the 268 shared cutoffs $0 = \theta_0 < \theta_1 < \dots < \theta_{268} < 1/2$ and rates $\rho_c \in (0, 1 - H(\theta_c))$ below, set $k_c = \lfloor \rho_c d' \rfloor$ and $S_{a'}^{(c)} = \{p' \in \mathcal G_{a'} : |p'| \le (1 + \theta_c) d'\}$ ($|S_{a'}^{(c)}| \le \sum_{j=0}^{\lfloor \theta_c d' \rfloor + \tau'} \binom{d' + \tau'}{j}$, so $|S_{a'}^{(c)}| 2^{k_c} \le 2^{D'}$ eventually). Greedily pick 268 unrestricted $k_c$-dim subspaces $V_1, \dots, V_{268} \subseteq \mathbb F_2^{2d'}$ vector-by-vector maximizing survival with $T_{a'}$ injective on each $V_c$, keeping fraction $\ge 1 - \sum_{c=1}^{268} 2^{k_c - h'} \ge 1/2$ and leaving fixed $\mathcal L'_0$ of size $\ge 2^{2d'}/8$. Section 4A with $M = 268, C_{\mathrm{in}} = 16384 = 2^{14}$ yields common $R' \in \mathbb F_2^{2d' \times h'}$, retained complements $V'_c$ ($V'_c \cap \operatorname{im}(R') = \{0\}$, $k_c$ reduced by $O(\log d')$), and $|\mathcal L'_{\mathrm{good}}| > 2^{2d'}/64 > 2^{2d'}/128$ labels with $T_{a'} R'$ invertible and cap $S_{\mathrm{in}} := 32768(2d' + 1)$ for all $c \le 268$. Fix base complement $Z'$ to $R'$ and class-$c$ complements $Z'_c = Z' U_c + R' J_c$ ($U_c$ invertible) ending in the $V'_c$ basis. Embed $g$ into the first $2^h$ `(retained pivot, suffix R_1)` pairs ($|R_1| = b - \ell$, $2^b/128 = 2^h$), zero elsewhere, giving $g_{\mathrm{emb}}$, written $\tilde g(q_{1,0}, q_{1,1}, s_1)$ in $[Z' \mid R']$ and $\tilde g_c(q_{1,\mathrm{bkt}}, g_1, q'_{1,1}, s_1)$ in $[Z'_c \mid R']$ ($q'_{1,0} = (q_{1,\mathrm{bkt}}, g_1) \in \mathbb F_2^{D' - k_c} \times \mathbb F_2^{k_c}$). Small-$h$ failures use the public fallback.

**Stage 1 (shared projection).** For target $(a', s')$ with base coordinates $(a'_0, a'_1)$, put $M' = (T_{a'} R')^{-1} T_{a'} Z'$, $c' = M' a'_0 + a'_1$, $M'_c = M' U_c + J_c$. With public $G_1 \in \mathbb F_2^{R_1 \times h'}$ chosen below, draw uniform $y \in \mathbb F_2^{R_1}$, $E \in \mathbb F_2^{R_1 \times D'}$, $D_1 \in \mathbb F_2^{R_1 \times h'}$; set $r_* = s' + y + E a'_0$, $\Delta_1 = \operatorname{diag}(y) G_1 + D_1$, $A_1 = [E + \Delta_1 M' \mid \Delta_1]$. Side 1 lists $\widehat{\tilde g}(A_1^\top \beta, \beta)$ ($\beta \in \mathbb F_2^{R_1}$, length $2^{b - \ell}$) with coefficient $2^{-|R_1|}\chi_\beta(s' + A_1(a'_0, a'_1))$, returning $g(z_*)$ plus the sum over $u_1 = M' q_{1,0} + q_{1,1} + c' \ne 0$ of $\tilde g(q_{1,0}, q_{1,1}, z^{(1)})$ with $z^{(1)} = x_1 + y \mathbf 1_{S_1}$, $x_1 = r_* + E q_{1,0} + D_1 u_1$, $S_1 = \{i \in R_1 : (G_1 u_1)_i = 0\}$. Under $Z'_c = Z' U_c + R' J_c$, $q_{1,0} = U_c q'_{1,0}$, $q_{1,1} = q'_{1,1} + J_c q'_{1,0}$, $u_1 = M'_c q'_{1,0} + q'_{1,1} + c'$, $p'_1 = Z'_c q'_{1,0} + R'(q'_{1,1} + u_1) \in \mathcal G_{a'}$, and $x_1 = r_* + (E U_c) q'_{1,0} + D_1 u_1$. Partition active corrections ($u_1 \ne 0$) by $|p'_1|$ into 269 disjoint classes: $c \in \{1, \dots, 268\}$ takes $(1 + \theta_{c-1}) d' < |p'_1| \le (1 + \theta_c) d'$ (including $|p'_1| \le d'$ in $c = 1$); $c = 269$ (heavy) takes $|p'_1| > (1 + \theta_{268}) d'$.

**Stages $2, \dots, k$ (absorbing $g_1$ into $P_{2,c}$).** Fix $c \in \{1, \dots, 269\}$ ($k_{269} = 0$, $Z'_{269} = Z'$, $U_{269} = I$, $S_{\mathrm{slot},c} = S_{\mathrm{in}}$ for $c \le 268$, $S_{\mathrm{slot},269} = 1$). On each slice $(q_{1,\mathrm{bkt}}, q'_{1,1})$, at most $S_{\mathrm{slot},c}$ values of $g_1 \in \mathbb F_2^{k_c}$ lie in class $c$ with $u_1 \ne 0$ (distinct $g_1$ yield distinct $p'_1 \in S_{a'}^{(c)} \cap (Z'_c(q_{1,\mathrm{bkt}}, 0) + V'_c + \operatorname{im}(R'))$ since $V'_c \cap \operatorname{im}(R') = \{0\}$). Assign active $(g_1^*, u_1^*)$ in lex order of $g_1^*$ to slots $s < S_{\mathrm{slot},c}$; unused slots are inactive.

Partition $R_1$ contiguously into $R_{1,\mathrm{top},c} \sqcup P_{3,c} \sqcup \dots \sqcup P_{k,c} \sqcup R_{k,c}$ with $|R_{1,\mathrm{top},c}| = \ell - k_c \ge d' > 0$, $|P_{j,c}| = \ell$ ($3 \le j \le k$), $|R_{k,c}| = b - k\ell + k_c > 0$; set $P_{2,c} = (g_1, R_{1,\mathrm{top},c})$ (length $\ell$) and $R_{j,c} = P_{j+1,c} \sqcup \dots \sqcup R_{k,c}$ ($|R_{j,c}| = b - j\ell + k_c$). At stage $j \in \{2, \dots, k\}$, use public $G_{j,c} \in \mathbb F_2^{R_{j,c} \times \ell}$ and independent uniform $D_{j,c}(\pi) \in \mathbb F_2^{R_{j,c} \times \ell}$ per prefix $\pi = (q_{1,\mathrm{bkt}}, q'_{1,1}, s, q_2, \dots, q_{j-1})$. At $j = 2$ on an active slot with $(g_1^*, u_1^*)$, set $z^{(1)}|_{P_{2,c}} := (g_1^*, z^{(1)}|_{R_{1,\mathrm{top},c}})$. Inductively, $\pi$ is active if slot $s$ is active and earlier tags $u_t = q_t + z^{(t-1)}|_{P_{t,c}}$ ($2 \le t < j$) are nonzero, carrying $z^{(j-1)} = x_{j-1} + y \mathbf 1_{S_{j-1}}$ on $R_{j-1,c}$ ($R_{1,c} = R_1$). Put $A_{j,c}(\pi) = D_{j,c}(\pi) + \operatorname{diag}((y \mathbf 1_{S_{j-1}})|_{R_{j,c}}) G_{j,c}$ if $\pi$ is active and $D_{j,c}(\pi)$ otherwise. Side 1 stores for each $(q_{1,\mathrm{bkt}}, q'_{1,1}, q_2, \dots, q_{j-1})$ the Walsh transform of that slice of $\tilde g_c$ over $(P_{j,c}, R_{j,c})$ (shared across slots $s$) and lists $(A_{j,c}(\pi)^\top \beta_j, \beta_j)$ ($\beta_j \in \mathbb F_2^{R_{j,c}}$). On active prefixes, coefficient $2^{-|R_{j,c}|}\chi_{\beta_j}(z^{(j-1)}|_{R_{j,c}} + A_{j,c}(\pi) z^{(j-1)}|_{P_{j,c}})$ sums $\tilde g_c$ over $q_j \in \mathbb F_2^{P_{j,c}}$ ($q_2 = (q_{2,g}, q_{2,\mathrm{top}})$): $u_j = 0$ cancels the incoming term, while $u_j \ne 0$ leaves $z^{(j)} = x_j + y \mathbf 1_{S_j}$ with $x_j = x_{j-1}|_{R_{j,c}} + D_{j,c}(\pi) u_j$ and $S_j = \{i \in S_{j-1} \cap R_{j,c} : (G_{j,c} u_j)_i = 0\}$. Inactive prefixes get coefficient $0$. Signs $(-1)^{j-1}$ on stage $j$ and $(-1)^k$ on final leaves telescope to $g(z_*)$ identically.

**Side 2 raw enumeration and privacy.** Side 2 stores one copy of $g_{\mathrm{emb}}$. For each $c \le 269$, loop over $(q_{1,\mathrm{bkt}}, q'_{1,1})$, slot $s$, $u_1 \in \mathbb F_2^{h'} \setminus \{0\}$, and $g_1 \in \mathbb F_2^{k_c}$; for $c \ge 2$, keep only tuples passing the public full-weight filter $|Z'_c(q_{1,\mathrm{bkt}}, g_1) + R'(q'_{1,1} + u_1)| > (1 + \theta_{c-1}) d'$ (active class-$c$ targets satisfy $q'_{1,1} + u_1^* = M'_c(q_{1,\mathrm{bkt}}, g_1^*) + c'$, giving $p'_1$ and passing). Compute $x_1 = r_* + (E U_c)(q_{1,\mathrm{bkt}}, g_1) + D_1 u_1$, $S_1 = \mathrm{zeros}(G_1 u_1)$; enumerate $\tilde z_{1,\mathrm{top}}$ differing from $x_1|_{R_{1,\mathrm{top},c}}$ only inside $S_1$, set $\tilde z^{(1)}_{P_{2,c}} = (g_1, \tilde z_{1,\mathrm{top}})$, loop over $u_2 \ne 0$, put $q_2 = (q_{2,g}, q_{2,\mathrm{top}}) = \tilde z^{(1)}_{P_{2,c}} + u_2$, and compute $x_2, S_2$ via $D_{2,c}(q_{1,\mathrm{bkt}}, q'_{1,1}, s)$. For $j = 3, \dots, k$, enumerate $\tilde z_j$ differing from $x_{j-1}|_{P_{j,c}}$ inside $S_{j-1}$, loop over $u_j \ne 0$, set $q_j = \tilde z_j + u_j$, and update $x_j, S_j$ via $D_{j,c}(\pi)$. At leaf $k$, enumerate $s_{\mathrm{tail}}$ differing from $x_k$ inside $S_k$, emitting $g_{\mathrm{emb}}\big(Z'_c(q_{1,\mathrm{bkt}}, q_{2,g}) + R' q'_{1,1},\; (q_{2,\mathrm{top}}, q_3, \dots, q_k, s_{\mathrm{tail}})\big)$ (keeping duplicates). Client selects only the unique branch matching each active slot's true $(g_1^*, u_1^*)$ and $y$. Given $y$, $A_1$ is uniform via fresh $D_1, E$; inductively given $y$, target, and earlier stages, all $A_{j,c}(\pi)$ are i.i.d. uniform via fresh $D_{j,c}(\pi)$ with no activity flags. Side 2 uses only $(E, r_*, D_1, \{D_{j,c}(\pi)\})$ and public filters ($r_*$ uniform given $E$). Both lists are target-independent.

**List bounds and construction.** Side 1 emits $2^{b-\ell} + \sum_{c=1}^{269}(k-1) S_{\mathrm{slot},c} 2^{b-\ell} = \operatorname{poly}(h) 2^{(1-e)h}$ entries. On side 2, for fixed $u_1 \ne 0$, $(q_{1,\mathrm{bkt}}, g_1, q'_{1,1}) \mapsto Z'_c(q_{1,\mathrm{bkt}}, g_1) + R'(q'_{1,1} + u_1)$ is bijective onto $\mathbb F_2^{2d'}$, so the passing count $N_{\mathrm{pass},c} = \sum_{w > (1+\theta_{c-1})d'} \binom{2d'}{w} \le 2^{2d' H((1+\theta_{c-1})/2)}$ ($N_{\mathrm{pass},1} = 2^{2d'}$) factors out:
$$
L_{\mathrm{raw},c} = S_{\mathrm{slot},c}\, N_{\mathrm{pass},c} \sum_{u_1, \dots, u_k \ne 0} 2^{|R_{1,\mathrm{top},c} \cap S_1| + \sum_{j=3}^k |P_{j,c} \cap S_{j-1}| + |R_{k,c} \cap S_k|},
$$
with uniform-matrix mean $\mu_c \le S_{\mathrm{slot},c} N_{\mathrm{pass},c} 2^{h' + (k-1)\ell} (3/2)^{\ell - k_c} (\prod_{j=3}^k (1 + 2^{-(j-1)})^\ell) (1 + 2^{-k})^{b - k\ell + k_c}$. Put $\Phi = \sum_{c=1}^{269} L_{\mathrm{raw},c}/\mu_c$ ($\mathbb E[\Phi] = 269$). Fix entries of $G_1$ bit-by-bit minimizing exact rational $\mathbb E[\Phi \mid \text{fixed}]$ (clearing the 269 denominators $\mu_c$): with $G_{2,c}, \dots, G_{k,c}$ still uniform, each $u_1 \ne 0$ factors across $i \in R_1$ with factor $1 + p_i$ on $R_{1,\mathrm{top},c}$, $1 + 2^{-(j-2)} p_i$ on $P_{j,c}$ ($3 \le j \le k$), and $1 + 2^{-(k-1)} p_i$ on $R_{k,c}$, where $p_i = \Pr[(G_1 u_1)_i = 0 \mid \text{fixed}] \in \{0, 1/2, 1\}$ ($2^{h'+o(h)}$ ops). Then for each $c \le 269$, fix entries of $G_{2,c}, \dots, G_{k,c}$ bit-by-bit minimizing exact dyadic $\mathbb E[L_{\mathrm{raw},c} \mid \text{fixed}]$ (distinct rows act on distinct coordinates, so per-tuple means factor; $2^{(k-1/2)\ell + o(h)} \le 2^{0.55 h + o(h)}$ ops), giving $L_{\mathrm{raw},c} \le 269\mu_c$ for all $c \le 269$.

With $c_j = \log(1 + 2^{-j})$, $\gamma_k = \frac{1}{2}(c_1 - c_k)$, $\sigma_{k,c} = (1 - H((1 + \theta_{c-1})/2)) + \gamma_k \rho_c$ ($1 \le c \le 268$), and $\sigma_{k,269} = 1 - H((1 + \theta_{268})/2)$, side 2's exponent is at most $B_k(e) = C_k + D_k^{\mathrm{rate}} e$ using the exact tables below (scale-$10^{35}$ conservative $10^{-10}$ certificate columns included):

**Shared Stage-1 classes (268 classes; `c`, $\theta_c$, $\rho_c$, `1-H(th)_lb`):**
```
1  0.143426 0.4068566 0.4068586512 | 2  0.173165 0.3351039 0.3351060022 | 3  0.188300 0.3020963 0.3020983851
4  0.197614 0.2828675 0.2828696485 | 5  0.203963 0.2702143 0.2702163645 | 6  0.208585 0.2612286 0.2612307009
7  0.212108 0.2545051 0.2545071696 | 8  0.214888 0.2492752 0.2492773298 | 9  0.217142 0.2450835 0.2450855646
10 0.219008 0.2416459 0.2416480010 | 11 0.220582 0.2387691 0.2387712051 | 12 0.221928 0.2363255 0.2363276188
13 0.223095 0.2342192 0.2342212504 | 14 0.224117 0.2323838 0.2323859109 | 15 0.225021 0.2307676 0.2307697031
16 0.225827 0.2293323 0.2293344054 | 17 0.226551 0.2280476 0.2280497014 | 18 0.227207 0.2268873 0.2268893872
19 0.227804 0.2258344 0.2258365039 | 20 0.228350 0.2248740 0.2248761247 | 21 0.228852 0.2239932 0.2239952925
22 0.229316 0.2231809 0.2231829690 | 23 0.229747 0.2224279 0.2224299930 | 24 0.230148 0.2217287 0.2217307884
25 0.230523 0.2210760 0.2210781035 | 26 0.230876 0.2204627 0.2204647545 | 27 0.231207 0.2198885 0.2198905510
28 0.231521 0.2193446 0.2193466602 | 29 0.231817 0.2188326 0.2188346799 | 30 0.232099 0.2183455 0.2183475752
31 0.232367 0.2178831 0.2178852496 | 32 0.232623 0.2174421 0.2174441676 | 33 0.232868 0.2170204 0.2170225344
34 0.233103 0.2166165 0.2166185661 | 35 0.233328 0.2162301 0.2162322057 | 36 0.233546 0.2158562 0.2158582548
37 0.233755 0.2154980 0.2155001018 | 38 0.233958 0.2151505 0.2151525676 | 39 0.234154 0.2148152 0.2148173321
40 0.234345 0.2144888 0.2144909459 | 41 0.234530 0.2141730 0.2141750923 | 42 0.234710 0.2138659 0.2138680392
43 0.234885 0.2135677 0.2135697649 | 44 0.235057 0.2132747 0.2132768435 | 45 0.235225 0.2129889 0.2129909633
46 0.235389 0.2127100 0.2127121081 | 47 0.235551 0.2124348 0.2124368653 | 48 0.235709 0.2121665 0.2121686211
49 0.235865 0.2119019 0.2119039686 | 50 0.236019 0.2116408 0.2116429001 | 51 0.236171 0.2113833 0.2113854082
52 0.236321 0.2111294 0.2111314854 | 53 0.236469 0.2108790 0.2108811246 | 54 0.236616 0.2106305 0.2106326287
55 0.236762 0.2103839 0.2103859941 | 56 0.236907 0.2101391 0.2101412171 | 57 0.237051 0.2098962 0.2098982944
58 0.237195 0.2096534 0.2096555370 | 59 0.237339 0.2094108 0.2094129450 | 60 0.237482 0.2091701 0.2091722013
61 0.237625 0.2089295 0.2089316204 | 62 0.237768 0.2086891 0.2086912024 | 63 0.237912 0.2084472 0.2084492676
64 0.238057 0.2082037 0.2082058195 | 65 0.238202 0.2079604 0.2079625385 | 66 0.238348 0.2077156 0.2077177487
67 0.238495 0.2074694 0.2074714534 | 68 0.238644 0.2072199 0.2072219823 | 69 0.238794 0.2069689 0.2069710149
70 0.238946 0.2067148 0.2067168835 | 71 0.239101 0.2064558 0.2064579251 | 72 0.239257 0.2061954 0.2061974883
73 0.239416 0.2059301 0.2059322417 | 74 0.239578 0.2056601 0.2056621964 | 75 0.239743 0.2053853 0.2053873638
76 0.239912 0.2051040 0.2051060921 | 77 0.240084 0.2048180 0.2048200594 | 78 0.240261 0.2045239 0.2045259560
79 0.240442 0.2042234 0.2042254623 | 80 0.240628 0.2039148 0.2039169373 | 81 0.240819 0.2035983 0.2036004029
82 0.241017 0.2032705 0.2032725716 | 83 0.241220 0.2029347 0.2029367827 | 84 0.241431 0.2025860 0.2025881051
85 0.241650 0.2022245 0.2022265783 | 86 0.241877 0.2018501 0.2018522436 | 87 0.242114 0.2014598 0.2014618510
88 0.242361 0.2010534 0.2010554561 | 89 0.242618 0.2006310 0.2006331167 | 90 0.242889 0.2001862 0.2001883323
91 0.243173 0.1997207 0.1997228296 | 92 0.243472 0.1992313 0.1992334238 | 93 0.243788 0.1987149 0.1987169532
94 0.244123 0.1981682 0.1981702824 | 95 0.244478 0.1975898 0.1975919320 | 96 0.244857 0.1969735 0.1969755683
97 0.245263 0.1963144 0.1963165381 | 98 0.245698 0.1956098 0.1956118599 | 99 0.246167 0.1948517 0.1948537535
100 0.246675 0.1940324 0.1940345356 | 101 0.247227 0.1931445 0.1931466330 | 102 0.247807 0.1922141 0.1922162366
103 0.248338 0.1913646 0.1913667258 | 104 0.248827 0.1905842 0.1905863355 | 105 0.249279 0.1898645 0.1898666347
106 0.249699 0.1891972 0.1891992979 | 107 0.250090 0.1885772 0.1885792600 | 108 0.250457 0.1879963 0.1879983508
109 0.250800 0.1874543 0.1874563659 | 110 0.251124 0.1869431 0.1869452332 | 111 0.251429 0.1864627 0.1864648102
112 0.251719 0.1860066 0.1860086759 | 113 0.251993 0.1855762 0.1855782995 | 114 0.252255 0.1851652 0.1851673091
115 0.252504 0.1847751 0.1847771979 | 116 0.252742 0.1844027 0.1844047636 | 117 0.252971 0.1840447 0.1840468213
118 0.253190 0.1837028 0.1837048843 | 119 0.253401 0.1833737 0.1833757842 | 120 0.253604 0.1830574 0.1830594823
121 0.253800 0.1827523 0.1827543854 | 122 0.253990 0.1824568 0.1824589075 | 123 0.254174 0.1821709 0.1821730225
124 0.254353 0.1818931 0.1818951533 | 125 0.254526 0.1816247 0.1816268298 | 126 0.254695 0.1813628 0.1813649301
127 0.254860 0.1811073 0.1811094386 | 128 0.255021 0.1808582 0.1808603402 | 129 0.255178 0.1806155 0.1806176201
130 0.255332 0.1803776 0.1803797198 | 131 0.255484 0.1801430 0.1801450855 | 132 0.255632 0.1799147 0.1799167942
133 0.255778 0.1796897 0.1796917507 | 134 0.255922 0.1794678 0.1794699482 | 135 0.256063 0.1792508 0.1792529188
136 0.256203 0.1790355 0.1790375776 | 137 0.256342 0.1788218 0.1788239213 | 138 0.256478 0.1786129 0.1786150178
139 0.256614 0.1784042 0.1784062543 | 140 0.256749 0.1781971 0.1781991641 | 141 0.256882 0.1779932 0.1779952767
142 0.257015 0.1777894 0.1777915230 | 143 0.257148 0.1775858 0.1775879029 | 144 0.257279 0.1773854 0.1773874753
145 0.257411 0.1771835 0.1771856489 | 146 0.257543 0.1769819 0.1769839539 | 147 0.257674 0.1767818 0.1767839169
148 0.257806 0.1765804 0.1765824838 | 149 0.257938 0.1763791 0.1763811821 | 150 0.258071 0.1761764 0.1761784882
151 0.258205 0.1759723 0.1759744051 | 152 0.258339 0.1757684 0.1757704572 | 153 0.258474 0.1755630 0.1755651241
154 0.258611 0.1753548 0.1753568892 | 155 0.258749 0.1751452 0.1751472772 | 156 0.258888 0.1749342 0.1749362910
157 0.259030 0.1747188 0.1747209012 | 158 0.259173 0.1745020 0.1745041477 | 159 0.259318 0.1742824 0.1742845196
160 0.259466 0.1740584 0.1740605103 | 161 0.259617 0.1738300 0.1738321298 | 162 0.259770 0.1735988 0.1736008990
163 0.259927 0.1733617 0.1733638054 | 164 0.260087 0.1731203 0.1731223716 | 165 0.260250 0.1728745 0.1728766083
166 0.260418 0.1726214 0.1726235146 | 167 0.260591 0.1723610 0.1723631093 | 168 0.260768 0.1720948 0.1720969149
169 0.260951 0.1718198 0.1718219436 | 170 0.261139 0.1715376 0.1715397202 | 171 0.261334 0.1712452 0.1712472678
172 0.261535 0.1709440 0.1709461142 | 173 0.261745 0.1706297 0.1706317986 | 174 0.261962 0.1703053 0.1703073516
175 0.262185 0.1699722 0.1699742998 | 176 0.262400 0.1696514 0.1696535473 | 177 0.262606 0.1693444 0.1693465448
178 0.262805 0.1690482 0.1690502747 | 179 0.262997 0.1687626 0.1687647056 | 180 0.263183 0.1684862 0.1684883223
181 0.263363 0.1682190 0.1682210996 | 182 0.263538 0.1679594 0.1679615307 | 183 0.263707 0.1677090 0.1677110774
184 0.263873 0.1674632 0.1674652767 | 185 0.264034 0.1672250 0.1672270750 | 186 0.264191 0.1669929 0.1669949768
187 0.264344 0.1667669 0.1667689679 | 188 0.264495 0.1665440 0.1665460837 | 189 0.264642 0.1663272 0.1663292661
190 0.264787 0.1661135 0.1661155553 | 191 0.264929 0.1659043 0.1659064171 | 192 0.265069 0.1656983 0.1657003708
193 0.265207 0.1654953 0.1654974101 | 194 0.265343 0.1652954 0.1652975288 | 195 0.265477 0.1650986 0.1651007208
196 0.265610 0.1649034 0.1649055128 | 197 0.265741 0.1647113 0.1647133682 | 198 0.265871 0.1645207 0.1645228158
199 0.266001 0.1643303 0.1643323884 | 200 0.266129 0.1641429 0.1641450126 | 201 0.266257 0.1639557 0.1639577578
202 0.266384 0.1637700 0.1637720855 | 203 0.266511 0.1635844 0.1635865323 | 204 0.266638 0.1633990 0.1634010981
205 0.266765 0.1632137 0.1632157829 | 206 0.266891 0.1630299 0.1630320445 | 207 0.267018 0.1628449 0.1628469662
208 0.267145 0.1626599 0.1626620069 | 209 0.267273 0.1624736 0.1624757114 | 210 0.267401 0.1622874 0.1622895367
211 0.267530 0.1620999 0.1621020295 | 212 0.267660 0.1619111 0.1619131928 | 213 0.267791 0.1617209 0.1617230292
214 0.267924 0.1615280 0.1615300916 | 215 0.268058 0.1613337 0.1613358349 | 216 0.268193 0.1611382 0.1611402620
217 0.268330 0.1609398 0.1609419288 | 218 0.268470 0.1607373 0.1607393949 | 219 0.268611 0.1605335 0.1605355599
220 0.268755 0.1603254 0.1603275387 | 221 0.268902 0.1601132 0.1601153407 | 222 0.269051 0.1598983 0.1599004175
223 0.269204 0.1596778 0.1596798940 | 224 0.269360 0.1594531 0.1594552233 | 225 0.269520 0.1592229 0.1592249771
226 0.269684 0.1589871 0.1589891694 | 227 0.269852 0.1587457 0.1587478146 | 228 0.270026 0.1584960 0.1584980579
229 0.270204 0.1582407 0.1582427889 | 230 0.270388 0.1579771 0.1579791590 | 231 0.270579 0.1577037 0.1577057616
232 0.270776 0.1574220 0.1574240551 | 233 0.270980 0.1571305 0.1571326376 | 234 0.271193 0.1568266 0.1568286878
235 0.271414 0.1565116 0.1565136721 | 236 0.271645 0.1561827 0.1561847832 | 237 0.271886 0.1558400 0.1558420713
238 0.272139 0.1554807 0.1554827504 | 239 0.272404 0.1551048 0.1551068865 | 240 0.272684 0.1547082 0.1547103027
241 0.272978 0.1542924 0.1542945034 | 242 0.273290 0.1538518 0.1538539343 | 243 0.273621 0.1533852 0.1533873086
244 0.273974 0.1528884 0.1528905449 | 245 0.274350 0.1523603 0.1523624081 | 246 0.274753 0.1517954 0.1517974841
247 0.275186 0.1511897 0.1511918166 | 248 0.275654 0.1505366 0.1505387171 | 249 0.276161 0.1498309 0.1498329784
250 0.276714 0.1490632 0.1490653234 | 251 0.277318 0.1482273 0.1482293907 | 252 0.277984 0.1473086 0.1473106945
253 0.278721 0.1462957 0.1462977752 | 254 0.279542 0.1451719 0.1451739973 | 255 0.280465 0.1439143 0.1439163677
256 0.281510 0.1424978 0.1424998581 | 257 0.282706 0.1408861 0.1408882240 | 258 0.284089 0.1390352 0.1390372897
259 0.285709 0.1368843 0.1368864188 | 260 0.287635 0.1343513 0.1343534074 | 261 0.289968 0.1313180 0.1313200937
262 0.292855 0.1276172 0.1276192624 | 263 0.296528 0.1229926 0.1229947472 | 264 0.301371 0.1170376 0.1170396517
265 0.308068 0.1090672 0.1090693058 | 266 0.317988 0.0978179 0.0978199521 | 267 0.334373 0.0806659 0.0806680061
268 0.367766 0.0510566 0.0510586890
```

**Stage-1 rate lines (`k`, $C_k$, $D_k^{\mathrm{rate}}$, `c_k_ub`, `min_sig_lb`, `rhs_ub`, `D_gap_lb`, `worst_c`):**
```
3 0.169925004 3.812685521  0.1699250015  0.0844300737  3.8126855176  0.0000000034  71
4 0.087462844 5.134601089  0.0874628413  0.0923631464  5.1346010857  0.0000000033  173
5 0.044394122 6.346283477  0.0443941194  0.0960243680  6.3462834736  0.0000000034  184
```

## 6A. Hidden telescoping paths

Set switches $e_1 = 0.03554456$, $e_2 = 0.06238081$, and $e_{\mathrm{hi}} = 0.215$. For $e_{\mathrm{start}} \in [0, e_{\mathrm{hi}})$, build a Section 2 path from side-1 raw to side-2 full raw using Section 6 splits on active intervals of $[e_{\mathrm{start}}, e_{\mathrm{hi}}]$ cut by $e_1, e_2$: $k = 5$ on $[e_{\mathrm{start}}, e_1]$ if $e_{\mathrm{start}} < e_1$; $k = 4$ on $[\max(e_{\mathrm{start}}, e_1), e_2]$ if $e_{\mathrm{start}} < e_2$; $k = 3$ on $[\max(e_{\mathrm{start}}, e_2), e_{\mathrm{hi}}]$. Subdivide each active interval into $K = 10^{20}$ equal parts with independent splits at positive points (retaining both depths at switches strictly above $e_{\mathrm{start}}$). Since $B_3(0.215) < 0.9905 < 1$, price the final piece at $(0.785, 1)$. Within each constant-$k$ interval, slopes $< 7$ and lengths $< 1$ keep adjacent changes $\le 10/K$ per coordinate; switch pieces at $e_1, e_2$ take the larger of the two verified depths at that switch, and piece $0$ has $B_0 = 0$; path length $\le 3K + 4$.

## 6B. Root weight classes and cyclic-block common embedding

At the root set $m = l + 7$, $A_* = 0.77427185 < \alpha = 7742719/10000000 = 0.7742719$, $z = 1 - A_* = 0.22572815$, $d = \lfloor zm/2 \rfloor$, $N = m - 2d$, $D = h_0$. Apply Section 4 with the embedding below and replace its correction stage by Sections 6B–6D. Classify each nonzero-tag correction $p' + R u$ ($p' \in \mathcal G_{a_*}$) by $|p'|$ using the 19 root rows below (columns: `class`, $\theta$, $\rho$, $p_c/q_c$, $e_*$, $\nu$, $e_T$, $e_D$, $t$, $v$, $\lambda$, $\eta$, $q_{\mathrm{val}}$): `light` takes $|p'| \le (1 + \theta_0) d$, `mid1`–`mid17` take $(1 + \theta_-) d < |p'| \le (1 + \theta) d$, and `heavy` takes $|p'| > (1 + \theta_{17}) d$.

```
light 0.206386 0.2654818 1/1   0.0       0.1101844 0.0       0.0       0.1920000 2.598482899 0.465873592 0.211883853 0.699430146
mid1  0.209496 0.2594812 171/659 0.0618952 0.1076939 0.0458344 0.0458339 0.1802000 2.648501984 0.466919599 0.211184095 0.691391809
mid2  0.210340 0.2578674 131/508 0.0637888 0.1070241 0.0473393 0.0473388 0.1784000 2.656472286 0.467082439 0.211065864 0.690174024
mid3  0.210592 0.2573867 87/338 0.0643077 0.1068246 0.0477551 0.0477546 0.1778000 2.659128873 0.467137596 0.211027500 0.689768600
mid4  0.210669 0.2572399 71/276 0.0644631 0.1067637 0.0478802 0.0478797 0.1778000 2.659128873 0.467137596 0.211027500 0.689768600
mid5  0.210693 0.2571942 116/451 0.0645106 0.1067447 0.0479181 0.0479176 0.1776000 2.660020592 0.467155932 0.211014665 0.689633515
mid6  0.210700 0.2571809 125/486 0.0645254 0.1067392 0.0479294 0.0479289 0.1776000 2.660020592 0.467155932 0.211014665 0.689633515
mid7  0.210709 0.2571637 233/906 0.0645297 0.0901372 0.0645292 0.0479338 0.1580000 2.752372065 0.469043602 0.209603367 0.676535392
mid8  0.210727 0.2571294 9/35  0.0645353 0.0901235 0.0645348 0.0479400 0.1580000 2.752372065 0.469043602 0.209603367 0.676535392
mid9  0.210766 0.2570551 173/673 0.0645464 0.0900953 0.0645459 0.0479537 0.1580000 2.752372065 0.469043602 0.209603367 0.676535392
mid10 0.210847 0.2569009 93/362 0.0645705 0.0900349 0.0645700 0.0479814 0.1580000 2.752372065 0.469043602 0.209603367 0.676535392
mid11 0.211017 0.2565773 39/152 0.0646205 0.0899089 0.0646200 0.0480397 0.1578000 2.753381522 0.469063616 0.209587024 0.676403209
mid12 0.211375 0.2558967 141/551 0.0647255 0.0896435 0.0647250 0.0481619 0.1578000 2.753381522 0.469063616 0.209587024 0.676403209
mid13 0.212134 0.2544574 57/224 0.0649470 0.0890827 0.0649465 0.0484198 0.1574000 2.755382334 0.469104095 0.209554719 0.676138936
mid14 0.213773 0.2513664 275/1094 0.0654179 0.0878823 0.0654174 0.0489732 0.1570000 2.757395298 0.469144521 0.209522268 0.675874786
mid15 0.217449 0.2445175 67/274 0.0664406 0.0852375 0.0664401 0.0501937 0.1556000 2.764456417 0.469287154 0.209408267 0.674951228
mid16 0.226443 0.2282406 139/609 0.0687640 0.0790335 0.0687635 0.0530686 0.1528000 2.778775546 0.469575303 0.209174680 0.673108663
mid17 0.253990 0.1824584 129/707 0.0746213 0.0621116 0.0746208 0.0610053 0.1456000 2.816790871 0.470335546 0.208538208 0.668398972
heavy 0.500000 0.0       0/1   0.0940965 0.0       0.0940960 0.0       0.1224000 2.953186508 0.472989168 0.206087605 0.653515288
```

**Cyclic overlapping blocks.** For each middle class with $\beta_c = p_c/q_c$, partition $[2d]$ in order into $q_c$ consecutive pieces $B_0, \dots, B_{q_c-1}$ as equal as possible (longer first) and set $I_s = \bigcup_{r=0}^{p_c-1} B_{(s+r) \bmod q_c}$ ($0 \le s < q_c$). Every coordinate lies outside exactly $q_c - p_c$ layouts, so $\sum_{s=0}^{q_c-1} |p' \setminus I_s| = (q_c - p_c)|p'|$ for all $d \ge 1$. Hence $|p'| > (1 + \theta_-) d$ guarantees a lex-first layout $s$ with $|p' \setminus I_s| > (1 - \beta_c)(1 + \theta_-) d$; assign $p'$ there. Since $q_c \le 1094$, $|I_s| = 2\beta_c d + O(1)$ and $|[2d] \setminus I_s| = 2(1 - \beta_c) d + O(1)$. With 1 unrestricted light layout, there are $M_{\mathrm{tot}} = 8306$ bucket layout entries (8306 distinct coordinate subsets $I_s$); heavy uses ordinary slices.

**Root common embedding.** Keep slab labels $a$ (weight in $[d-\tau, d]$, initially $\ge 2^{2d}/4$) with $|a \cap I_s| \ge (\beta_c - 0.000001) d$ in all 8305 middle layout entries simultaneously (Hoeffding failure $\le \exp(-\Omega(d))$ per layout; union bound leaves $\ge 2^{2d}/8$ labels eventually). For each layout $t \le 8306$ with $(\theta, \rho, \beta_c)$, set $k_t = \lfloor \rho h \rfloor$ and $S_{a,t} = \{p' \in \mathcal G_a : |p'| \le (1 + \theta) d\}$ ($\rho < 1 - H(\theta)$ gives $|S_{a,t}| 2^{k_t} \le 2^D$ eventually). Greedily build $k_t$-dim $V_t \subseteq \mathbb F_2^{I_t}$ maximizing survival with $T_a$ injective on $V_t$; $\operatorname{rank}(T_a|_{I_t}) \ge (\beta_c - 0.000001) d > \rho d$ (so $\operatorname{rank}(T_a|_{I_t}) - k_t = \Omega(d)$ since $h = d + o(d)$, and rank is $h$ on light), leaving fixed $\mathcal L_0$ with $|\mathcal L_0| \ge 2^{2d}/16$. Section 4A with $M = 8306, C_{\mathrm{pen}} = 524288 = 2^{19}$ gives common $R \in \mathbb F_2^{2d \times h}$, retained $V'_t \subseteq \mathbb F_2^{I_t}$ ($V'_t \cap \operatorname{im}(R) = \{0\}$, retained $k_t = \rho h - O(\log d)$), and $|\mathcal L_{\mathrm{good}}| > 2^{2d}/128$ labels (fitting $m = l + 7$) with $T_a R$ invertible and cap $S_{\mathrm{root}} := 1048576(2d + 1)$ across all 8306 layouts. Complete $R$ to $Z'_t$ ending in the $V'_t$ basis, fix base $[Z \mid R]$, write $Z'_t = Z U_t + R J_t$ ($U_t$ invertible), and use side-1 seed $(r_*, E U_t)$, $M'_t = M U_t + J_t$, unchanged $c, u, S_0, Y$, $z_* = u + M'_t q'_0 + c$, and $p' = Z'_t q'_0 + R(z_* + u)$. Fixing the first $D - k_t$ bits of $q'_0$ gives buckets of cap $S_{\mathrm{root}}$ ($2^{6d + o(d)}$ setup; small-$l$ failures use fallback).

## 6C. Lifting a folded suffix read through a hidden bucket position

For every layout, bucket $b_{\mathrm{out}} \in \mathbb F_2^{D-k}$, and $u \ne 0$, use $S_{\mathrm{root}}$ slots, assigning active corrections in lex order of $g \in \mathbb F_2^k$ and dummy $(g, z_*) = (0, 0)$ with zero coefficients to unused slots. All 8306 bucket layouts and heavy run on every query. One slot needs $e_{z_*} \otimes e_g \otimes e_{x(g) + Y}$ with $x(q) = r_* + E U(b_{\mathrm{out}}, q) = x_0 + E_0 q$ local to side 1.

**Public matrices $(P, H)$.** For each layout with retained $k = \rho h - O(\log d)$ and class rate $\nu$, set $r = \lfloor \nu h \rfloor$ and greedily build $k \times r$ binary $P, H$ (prefixes $P_j, H_j$) row-pair by row-pair minimizing $\mathbb E[Z_0 + \sum_{j=1}^r W_j/(2(r+1) 2^j (3/2)^k)]$, where $Z_0$ counts $v \ne 0$ lacking a row with $(Pv)_s = 0, (Hv)_s = 1$ (mean $(2^r - 1)(3/4)^k$) and $W_j = \sum_{v \in \mathbb F_2^j \setminus \{0\}} 2^{k - |P_j v|}$ (mean $(2^j - 1)(3/2)^k$). Since $0 < \nu < 0.4150374\,\rho < \rho\log(4/3)$, the initial mean is $< 1$ eventually (small-$h$ fallback), achieving $Z_0 = 0$ and $W_j \le 2(r+1) 2^j (3/2)^k$ in $2^{3r}\operatorname{poly}(k+1)$ ops per layout.

**Affine bucket lift.** Draw fresh uniform $y \in \mathbb F_2^k$, $B \in \mathbb F_2^{N \times r}$; set $i = g + y$, $L = H + \operatorname{diag}(y) P$, $C = B + E_0 L$. Side 1 uses $(i, B)$; side 2 uses $(y, C)$. Every $L_j$ has full column rank $j$ by $Z_0 = 0$. Put $F_{j,\beta} = \sum_{v \in \mathbb F_2^j} \chi_\beta(x(g + L_j v) + B_j v) e_{g + L_j v}$; top $F_{r,\beta}$ and differences $F_{j-1,\beta} - F_{j,\beta}$ ($1 \le j \le r$) telescope to $F_{0,\beta} = \chi_\beta(x(g)) e_g$.
- **Side 1** (pairs $(q, w)$ denoting $\chi_\beta(w) e_q$): for $F_{r,\beta}$, list $(q, x(q))$ for all $q \in \mathbb F_2^k$ (selecting $q = g$) plus $(q, x(q) + B_r v)$ for $v \ne 0$ and $q = i + H_r v + b$ with $\operatorname{supp}(b) \subseteq \{s : (P_r v)_s = 0\}$ (selecting $q = g + L_r v$); for difference $j$, list only $v \in \mathbb F_2^j$ with last bit $1$ and negative sign. Extra lengths are $\le W_j$.
- **Side 2** (bucket Walsh rows $\chi_\gamma$): since $x(g + L_j v) + B_j v = x(g) + C_j v$, inversion gives $F_{j,\beta} = 2^{j-k}\chi_\beta(x(g))\sum_{L_j^\top \gamma = C_j^\top \beta} \chi_\gamma(g)\chi_\gamma$ (size $2^{k - j}$ via echelon form; differences concatenate $j - 1$ and $j$, size $3 \cdot 2^{k - j}$).

**Combining coordinates.** Each bucket piece $H_\beta$ uses a fresh Section 6A hidden path for $e_{z_*}$ and a Section 3 suffix degree per hidden piece $J'$. Writing Section 3's side-1 frequency multiplier as $\chi_\beta(w) P_\beta$ and side-2 residual as $E_\beta = \chi_\beta(Y) - P_\beta$, side 1 takes products of $J'$'s hidden side-1 list, raw bucket $q$, and Section 3's side-1 list at $w$; side 2 takes products of $J'$'s hidden side-2 list, $H_\beta$'s bucket Walsh rows at exceptional $\beta$, and $\chi_\beta$ (factor $2^{-N} E_\beta$). Summing supplies $e_{z_*} \otimes e_g \otimes e_{x(g) + Y}$ identically with exact one-server privacy (uniform $(i, B)$ and $(y, C)$, fresh slot/path coins).

## 6D. Restricted endpoints, root costs, and exact rational certificate

Orient Section 6 paths with projections on side 1 and raw reads on side 2. For `heavy`, run Section 4 in $[Z \mid R]$ with one slot per $(q_0, u)$ ($u \ne 0$), privately zeroing non-heavy words. Each root row runs Section 6A's path from $e_T$ on top/heavy and from $e_D$ on every difference $j = 1, \dots, r$.

**Public weight filters on initial raw first endpoints.** In every non-light row (preceding cutoff $\theta_-$, block fraction $\beta_c = p_c/q_c$), restrict the raw first endpoint $A_0$: (1) on `heavy` and the $v = 0$ term of a middle top, keep only $z' \in \mathbb F_2^h$ with whole weight $|Z' q'_0(q) + R(z' + u)| > (1 + \theta_-) d$; (2) on $v \ne 0$ terms of a middle top and all middle differences $j = 1, \dots, r$, keep only $z'$ with outside-block weight $|(Z' q'_0(q) + R(z' + u)) \setminus I| > (1 - \beta_c)(1 + \theta_-) d$. Since $V'_t \subseteq \mathbb F_2^{I_t}$, coordinates outside $I_t$ depend only on $(b_{\mathrm{out}}, z', u)$ and are invariant across all $q$ and all shifts $L_j v$, so every real target passes while preserving privacy.

Every non-light row has $0 < e_* < 2 - 2 H((1 + \theta_-)/2)$. By bijectivity of $(q'_0, z') \mapsto Z' q'_0 + R(z' + u)$ at fixed $u$, the whole-weight list totals $\le 2^{D + (1 - e_*) h + o(h)}$, and the outside-block list totals $\le 2^{D - k + (1 - (1 - \beta_c) e_*) h + o(h)}$ (constant per bucket across $q$). On a middle top, $v = 0$ costs $\le 2^{D + (1 - e_*) h + o(h)}$ and $v \ne 0$ multiplies by $W_r \le 2^{k + (-0.4150374\,\rho + \nu) h + o(h)}$, both fitting $2^{D + (1 - e_T) h + o(h)}$ since $e_T \le \min(e_*, (1 - \beta_c) e_* + 0.4150374\,\rho - \nu)$. On middle difference $j$, multiplying by $W_j \le 2^{k + (-0.4150374\,\rho + j/h) h + o(h)}$ gives $\le 2^{D + ((1 - e_D) - 0.4150374\,\rho + j/h) h + o(h)}$ since $e_D \le (1 - \beta_c) e_*$.

**Effective rates and verification.** Factor out $2^D$ at fixed $u$. Unadjusted path pairs are $(a, b) = (1 - e, B_k(e))$ plus final $(0.785, 1)$ ($+10/K$ per coordinate). Adjust heavy unchanged; adjust top to $(a, b - \nu)$ and difference $j$ to $(a - 0.4150374\,\rho + j/h, b - j/h)$ (note $b'$ may be negative while $D + b' h > 0.85 h > 0$, and Section 5's (3)–(4) hold for all real $(a_i, b_i)$). Use each row's $(t, v, \lambda, \eta)$ in (4) with budgets $A_*$. Since $0 < t < 1$, $a' + t b'$ on difference $j$ increases with $j/h \in [0, \nu]$, so $j/h = \nu$ upper-bounds all $j \le r$. All 165 active top and difference endpoints across all 19 rows (including both depths at active switches $e_1, e_2$ and final $(0.785, 1)$) are verified below.

All decimals are exact rationals. Check the finite inequalities:
1. $0.4150374 < 1 - \log(3/2)$ (gap $> 9.9 \times 10^{-8}$).
2. Shared Stage-1 table (268 classes): $0 < \theta_1 < \dots < \theta_{268} < 1/2$, $0 < \rho_c < 1 - H(\theta_c)$ ($1 \le c \le 268$, min gap $> 2.050e-06$); for $k \in \{3, 4, 5\}$, $C_k > c_k$ (min gap $> 2.558e-09$) and $D_k^{\mathrm{rate}} > k + \frac{1}{2} + \sum_{j=1}^{k-1} c_j - k c_k - \sigma_{k,c}$ for all $1 \le c \le 269$ (min gap $> 3.375e-09$); $B_3(0.215) \le 0.98965239102 < 0.995 < 1$.
3. Root table (19 rows): $\theta_0 < \dots < \theta_{17} < 1/2$; on bucket rows (`light`, `mid1`–`mid17`) $0 < \rho < 1 - H(\theta)$ and $0 < \nu < 0.4150374\,\rho$; on middle rows $\rho < \beta_c - 0.000001$, $0 < e_T \le \min(e_*, (1 - \beta_c)e_* + 0.4150374\,\rho - \nu)$, $0 < e_D \le (1 - \beta_c)e_*$; on non-light rows $0 < e_* < 2 - 2 H((1 + \theta_-)/2)$; on `heavy` $0 < e_T \le e_*$; on all 19 rows $0 < t < 1$, $0 < v < 4$, $0 < \lambda, \eta < 1/2$, and $q_{\mathrm{val}} - Q(t, v, \lambda, \eta) > 10^{-9}$ (min gap $> 1.469e-08$).
4. For all 165 active endpoints across all 19 rows (including both depths at active switches $e_1, e_2$ and final $(0.785, 1)$), form $(a', b')$ before $+10/K$ and check, with $\psi = a' + t b' + 100/K$,
$$
(1 + t) A_* - z(1 + t + \psi/2) - (1 - z) q_{\mathrm{val}} > 10^{-7}. \tag{5}
$$
Affineness extends (5) across every segment. For exact integer interval verification, reduce $\ln$ arguments by powers of $2$ to $u \in [1, 2]$, set $w = (u - 1)/(u + 1)$, and enclose $\ln u$ by $2\sum_{j=0}^{59} w^{2j+1}/(2j+1)$ plus upper remainder $2 w^{121}/(121(1 - w^2))$ (dividing by $\ln 2$ for $\log u$); for $\exp(x)$ use reciprocals when $x < 0$ and degree-100 Taylor with upper remainder $2 x^{101}/101!$ for $0 \le x \le 8$. Outward rounding at internal integer scale $10^{35}$ certifies all global constants ($1 - \log(3/2) > 0.4150374992$), all 268 Stage-1 classes and 807 Stage-1 rate bounds, all 19 root rows, and all 165 active endpoint comparisons in (5) with minimum $q$-gap $> 1.469e-08$ and minimum surplus $> 1.028403e-07$.

Evaluated outward-rounded root interval certificate (scale $10^{35}$, displayed conservatively to $10^{-10}$; `Q_ub` rounds up, lower-bound columns round down):

```
class  rho_lb_1-H(th)  es_lb_2-2H     Q_ub          q_gap_lb      min_surp_lb   worst_ep
light  0.2654823203    0.0000000000   0.6994301307  0.0000000153  0.0000001082  top:k4_e1
mid1   0.2594817427    0.0618957224   0.6913917937  0.0000000153  0.0000001056  top:k4_s
mid2   0.2578678649    0.0637893103   0.6901740092  0.0000000148  0.0000001031  top:k4_s
mid3   0.2573871965    0.0643082311   0.6897685849  0.0000000151  0.0000001034  top:k4_s
mid4   0.2572404356    0.0644635864   0.6897685849  0.0000000151  0.0000001107  top:k4_s
mid5   0.2571947024    0.0645110943   0.6896334996  0.0000000154  0.0000001042  top:k4_s
mid6   0.2571813645    0.0645259056   0.6896334996  0.0000000154  0.0000001063  top:k4_s
mid7   0.2571642164    0.0645302259   0.6765353766  0.0000000154  0.0000001028  top:k3_s
mid8   0.2571299223    0.0645357808   0.6765353766  0.0000000154  0.0000001098  top:k3_s
mid9   0.2570556281    0.0645468913   0.6765353766  0.0000000154  0.0000001050  top:k3_s
mid10  0.2569013669    0.0645709674   0.6765353766  0.0000000154  0.0000001094  top:k3_s
mid11  0.2565777937    0.0646209863   0.6764031943  0.0000000147  0.0000001106  top:k3_s
mid12  0.2558972054    0.0647260287   0.6764031943  0.0000000147  0.0000001047  top:k3_s
mid13  0.2544579493    0.0649475210   0.6761389214  0.0000000146  0.0000001059  top:k3_s
mid14  0.2513669367    0.0654183898   0.6758747710  0.0000000150  0.0000001043  top:k3_s
mid15  0.2445179801    0.0664411317   0.6749512134  0.0000000146  0.0000001038  top:k3_s
mid16  0.2282410682    0.0687645152   0.6731086483  0.0000000147  0.0000001110  top:k3_s
mid17  0.1824589075    0.0746217958   0.6683989567  0.0000000153  0.0000001041  top:k3_s
heavy  0.0000000000    0.0940970033   0.6535152730  0.0000000150  0.0001394099  top:k3_s
```

Fixing one common root matrix $G$ across all polynomially many groups via Section 5 proves worst-case list lengths $2^{A_* m + o(m)}$ on both servers.

## 7. Uniform bit-operation and storage accounting

All counts (19 root classes, 8306 bucket layouts, 269 Stage-1 classes, $q_c \le 1094$, $k \le 5$, $K = 10^{20}$) are constant. Small-$n$ fallbacks and subexponential factors are uniform; every indexing, elimination, arithmetic, and transient memory step costs polynomial bits per item. Addresses use $O(m + 1)$ bits; the client rebuilds public parameters uniformly from $n$ with no advice.

**Storage $S(n) = O(n)$ (and combined).** Each Section 6 split stores $O(2^h)$ entries per side across its 269 Stage-1 classes (shared across $S_{\mathrm{slot},c}$ slots) and stages $j \le k$; constant path length gives $O(2^h)$ hidden entries per side. Suffix dictionaries take $O(K 2^N) = O(2^N)$ entries per side. Each of the 8306 bucket layouts stores hidden and suffix dictionaries tensored with raw bucket entries on side 1 and bucket Walsh entries on side 2 (shared across all slots and difference lengths $j \le r$, as all differences share one starting point $e_D$), totaling $O(2^{D - k} 2^{k + h + N}) = O(2^m) = O(2^l)$ $\mathbb F_3$-values (2 bits each). Heavy slices, outer Walsh transform, and fallbacks fit the same bound. Flat packing uses $O(\log m)$ metadata, so $|D'_1|, |D'_2|$, and $|D'_1| + |D'_2|$ are $O(n)$ bits.

**Preprocessing $P(n) = O(n^2)$.** $\mathbb F_3$-FWHT butterflies, bucket masking/inversion, basis changes, permutations, padding, and packing take $2^m \operatorname{poly}(m)$ bit ops. Root common embedding over 8306 layouts takes $2^{6d + o(m)} = 2^{3zm + o(m)}$; per-layout Section 6C matrices $(P, H)$ take $8306 \cdot 2^{3r}\operatorname{poly}(k+1) \le 2^{0.34 h + o(h)}$. Section 6 Stage-1 common embedding on $\ell \le 0.215 h$ takes $2^{6d' + o(h)} \le 2^{0.65 h + o(h)}$, and bit-by-bit greedy $(G_1, \{G_{j,c}\})$ takes $2^{(k - 1/2)\ell + o(h)} \le 2^{0.55 h + o(h)}$. Root $G$ and 16-block covers take $2^{2h + o(m)} + 2^{3\lceil N/16 \rceil + o(m)}$. Charging all public setup to both servers gives $P(n) = O(n \operatorname{polylog} n + n^{0.68}) \le O(n^2)$.

**Client work $L(n) = O(n^\alpha)$.** Client public setup takes $2^{\max(3z, 3/16) m + o(m)} \le 2^{0.678 m + o(m)}$. Per Section 6 split, prefix masks number $\le 269 S_{\mathrm{in}} k 2^b = 2^{h + o(h)}$; on side 2, outer Stage-1 filter tests number $\le 269 S_{\mathrm{in}} 2^{\ell + h'} = 2^{1.5\ell + o(h)} \le 2^{0.33 h + o(h)}$ and every passing tuple extends with $\operatorname{poly}(h)$ work per leaf ($B_k(e) \le 1$), giving crude bound $2^{4h + o(h)}$ per hidden path. Across $2^{2d + o(m)}$ root keys (including $S_{\mathrm{root}}$ slots and bucket prefixes), child generation and root filter scans cost $\le 2^{2d + 4h + o(m)} = 2^{3zm + o(m)} \le 2^{0.678 m + o(m)} \ll 2^{A_* m}$. Suffix enumeration (direct on side 1; exceptions then full-rank $L_j^\top \gamma = C_j^\top \beta$ on side 2, skipping empty hidden lists), message encoding, and $\mathbb F_3$ dot products take $\operatorname{poly}(m)$ per address, giving $L(n) \le 2^{A_* m + o(m)}$.

**Probes $T(n)$, communication $C(n)$, and server work $U(n)$ (all $O(n^\alpha)$).** Each address and two-bit reply takes $O(m + 1)$ bits. Each server parses its list once, performs 2 bit probes per entry (counting repetitions), and spends $\operatorname{poly}(m)$ bit ops per entry on decoding, addressing, memory reads, and reply assembly, giving $T, C, U \le 2^{A_* m + o(m)}$. Since $m = \lceil \log n \rceil + 7$ and $A_* = 0.77427185 < 7742719/10000000 = \alpha$, the gap $5 \times 10^{-8}$ absorbs all constants and $2^{o(m)}$ factors for large $n$ (small $n$ are bounded constants), jointly proving all six bounds with indices $\alpha, 1, \alpha, 2, \alpha, \alpha$ in order $T, S, C, P, U, L$.
