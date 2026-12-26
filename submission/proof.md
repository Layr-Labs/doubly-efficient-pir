# Two-server PIR with $S_0$-restricted on-the-fly $\mathbb F_3$-FWHT suffix splits (Family 8)

## 1. Result

For every integer $n \ge 2$, every static $n$-bit database $\mathrm{DB} \in \{0,1\}^n$, and every target $i \in [n]$, there is a uniform, single-round, stateless-client two-server information-theoretic PIR protocol with preprocessing, exact correctness ($\Pr = 1$ on every randomness branch), perfect complete-view privacy against either noncolluding server, and zero computational assumptions, private hints, or prior query state, satisfying jointly (in the worst case over inputs and randomness):
- Probes $T(n) = O(n^{\alpha})$,
- Storage per server $S(n) = O(n)$ bits (and combined $|D'_1| + |D'_2| = O(n)$ bits),
- Online communication $C(n) = O(n^{\alpha})$ bits,
- Preprocessing bit operations $P(n) = O(n^2)$,
- Total online server bit operations $U(n) = O(n^{\alpha})$,
- Online client bit operations $L(n) = O(n^{\alpha})$,

with $\alpha = 96/125 = 0.768$ (lowest terms, $\gcd(96, 125) = 1$). Constants are enormous; we make no constant-probe claim (`constant_probe_bound = null`).

**Key structural breakthrough (Family 8 vs. Families 1–7).** All prior constructions (including Henzinger–Ragavan `2611.11859`, `9b6fd716` at `0.774276`, and `ee2eeb86` at `0.7742718`) bucket Walsh frequencies in Section 3 by the **total weight** $|\beta|$ over all $N$ suffix coordinates, even though the offset $Y = y_* \mathbf 1_{S_0}$ is supported on the public $s$-bit set $S_0 = S_0(u) = \{i \in [N] : (Gu)_i = 0\}$. Storing precomputed $S_0$-specific bucket tables would multiply storage by $2^h$ ($n^{1.116}$). Instead, **side 1 stores no suffix bucket tables at all**—only the child dictionary tensored with raw $s \in \mathbb F_2^N$ ($O(2^m) = O(n)$ bits total)—and computes the $S_0$-restricted Walsh-bucket projections $T_{I, S_0}(w_{\mathrm{in}} + e) \otimes e_{w_{\mathrm{out}}}$ **on the fly** via a $2^s$-point $\mathbb F_3$-FWHT on the slice $S_0$ at fixed $w_{\mathrm{out}} = w|_{S_0^c}$. This eliminates the covering code $\mathcal C$ entirely ($\lambda = \eta = 1/2$), drops $Q_{S_0}(t)$ by $> 0.016$ at $t \approx 0.16$–$0.20$, and pushes the proved exponent from `0.7742718` down to **`96/125 = 0.768`** (`-0.0062718`). Side 1's extra FWHT work averages $2^{D + h} (3/2)^N = 2^{0.681256 m} \ll 2^{0.76799 m}$ (slack $> 0.086734$).

All logs are base $2$; $H(p) = -p\log p - (1-p)\log(1-p)$. All tables are certified inline via pure-integer outward-rounded interval arithmetic at internal scale $10^{35}$.

## 2. Linear reads and telescoping paths

A dictionary on $l$ bits stores fixed $\mathbb F_3$-linear forms on $\mathbb F_3^{2^l}$. Write $e_z$ for evaluation at $z \in \mathbb F_2^l$. A **linear split** writes $e_z = A + B$ identically for every coin outcome, where $A$ (side 1) and $B$ (side 2) are synthesized by client-only $\mathbb F_3$-coefficients from ordered queries to sides 1 and 2, each query transcript (with order and repetitions) having target-independent law.

A **telescoping path** draws independent splits $A_j + B_j = e_z$ ($j = 0, \dots, J$) with $(A_0, B_0) = (e_z, 0)$ (full raw list on side 1) and $(A_J, B_J) = (0, e_z)$ (full raw list on side 2). Then $H_j = A_j - A_{j+1} = B_{j+1} - B_j$ sums to $e_z$. If a second domain splits $E = P_j + F_j$ independently per piece, then $e_z \otimes E = \sum_{j=0}^{J-1} [(A_j - A_{j+1}) \otimes P_j + (B_{j+1} - B_j) \otimes F_j]$ identically on arbitrary arrays (and symmetrically with sides swapped).

## 3. $S_0$-restricted folded suffix split via on-the-fly $\mathbb F_3$-FWHT

On $N$ suffix bits we split $e_{w + Y}$, where side 1 holds $w \in \mathbb F_2^N$ and side 2 holds $Y \in \mathbb F_2^N$ supported on public $S_0 \subseteq [N]$ of size $s = |S_0|$ (write $S_0^c = [N] \setminus S_0$, $w = (w_{\mathrm{in}}, w_{\mathrm{out}}) \in \mathbb F_2^{S_0} \times \mathbb F_2^{S_0^c}$, $Y = (y_{\mathrm{in}}, 0)$, $a = |y_{\mathrm{in}}| \in [0, s]$). **No covering code is used** ($\mathcal C = \{0\}$, $D = Y$).

**On-the-fly $S_0$-restricted Walsh buckets (side 1).** Side 1 stores **only raw suffix coordinates** $s' \in \mathbb F_2^N$ (tensored with the child dictionary on $h$ bits; $O(2^{D+h+N}) = O(n)$ bits total, independent of $S_0$). Side 2 stores the full Walsh transform $\chi_\beta$ ($\beta \in \mathbb F_2^N$) tensored with the child dictionary ($O(n)$ bits total). For any $S_0$ of size $s$, partition $\{0, \dots, s\}$ into consecutive intervals $I$ starting at $w_0$ of width $W_{\mathrm{bkt}} = \max(1, \lceil N/K \rceil)$ ($K = 10^{20}$). Define
$$
T_{I, S_0}(w) := 2^{-s} \sum_{\substack{\beta_{\mathrm{in}} \in \mathbb F_2^{S_0} \\ |\beta_{\mathrm{in}}| \in I}} \chi_{\beta_{\mathrm{in}}}(w_{\mathrm{in}})\,\chi_{\beta_{\mathrm{in}}} \otimes e_{w_{\mathrm{out}}} = 2^{-N} \sum_{\substack{\beta \in \mathbb F_2^N \\ |\beta_{\mathrm{in}}| \in I}} \chi_\beta(w)\,\chi_\beta \pmod 3.
$$
Since $2^{-1} \equiv -1 \pmod 3$, $\sum_I T_{I, S_0}(w) = e_{w_{\mathrm{in}}} \otimes e_{w_{\mathrm{out}}} = e_w \pmod 3$. For $j = -1$, side 1 emits nothing and side 2 lists all $\beta \in \mathbb F_2^N$ with client coefficient $2^{-N} \chi_\beta(w + Y)$. For $0 \le j \le s$, given $(w, S_0, j)$ (for each fixed child entry):
1. Side 1 reads the $2^s$-element slice $g(z_{\mathrm{in}}) := \mathrm{entry}((z_{\mathrm{in}}, w_{\mathrm{out}}))$ from its raw suffix array ($2^s$ probes).
2. Side 1 computes $\widehat g = \mathrm{FWHT}_3(g)$ in $O(s \cdot 2^s)$ bit ops over $\mathbb F_3$.
3. For each bucket $I$ (at most $K + 1$ buckets), side 1 masks $\widehat g(\beta_{\mathrm{in}})$ to $|\beta_{\mathrm{in}}| \in I$, computes $2^{-s} \mathrm{FWHT}_3(\widehat g|_I)$ in $O(s \cdot 2^s)$ bit ops, and returns the values $T_{I, S_0}(w_{\mathrm{in}} + e) \otimes e_{w_{\mathrm{out}}}$ for all $e \subseteq S_0$ with $|e| \le j$.

Total side-1 compute and probe work per $(q_0, u, \text{child entry})$ is $O((K + 1)(s + 1) 2^s)$ bit ops and $2^s$ probes, while side-1 communication reply size is only $R_s(j) := (K + 1) \sum_{r=0}^j \binom{s}{r}$ $\mathbb F_3$-values (2 bits each).

**Exact interpolation and side-2 exceptions.** For each bucket $I$ starting at $w_0$, side 2 sets
$$
b_0 := \left\lfloor \frac{a + w_0 - \lfloor s/2 \rfloor - j}{2} \right\rfloor
$$
(or $b_0 = 0$ if $j = s$), and defines the degree-$j$ polynomial
$$
p(k) := (-1)^{b_0} \sum_{r=0}^j (-2)^r \binom{k - b_0}{r} \pmod 3,
$$
where generalized binomial coefficients $\binom{n}{r} = \frac{1}{r!} \prod_{t=0}^{r-1}(n - t)$ are defined for all $n \in \mathbb Z$. For every $k \in [b_0, b_0 + j]$, setting $d = k - b_0 \in [0, j]$ gives $\sum_{r=0}^j (-2)^r \binom{d}{r} = (1 - 2)^d = (-1)^d$, so $p(k) = (-1)^{b_0 + d} = (-1)^k$ identically in $\mathbb Z$ and $\mathbb F_3$. Expanding $\binom{k - b_0}{r} = \sum_{i=0}^r \binom{-b_0}{r-i} \binom{k}{i}$ and $\binom{k}{i} = 2^{-i} \sum_{e \subseteq y_{\mathrm{in}},\, |e| \le i} (-1)^{|e|} \binom{a - |e|}{i - |e|} \chi_{\beta_{\mathrm{in}}}(e)$ gives client-only $\mathbb F_3$-coefficients $\alpha_e$ supported on $e \subseteq y_{\mathrm{in}}$, $|e| \le j$ (zero elsewhere) such that
$$
\sum_{e \subseteq S_0,\, |e| \le j} \alpha_e\, T_{I, S_0}(w_{\mathrm{in}} + e) \otimes e_{w_{\mathrm{out}}} = 2^{-N} \sum_{\substack{\beta \in \mathbb F_2^N \\ |\beta_{\mathrm{in}}| \in I}} \chi_\beta(w)\, p(|\beta_{\mathrm{in}} \cap y_{\mathrm{in}}|)\,\chi_\beta \pmod 3.
$$
Side 2 lists every exceptional $\beta \in \mathbb F_2^N$ with $|\beta_{\mathrm{in}}| \in I$ and $k := |\beta_{\mathrm{in}} \cap y_{\mathrm{in}}| \notin [b_0, b_0 + j]$, with client coefficient $2^{-N} \chi_\beta(w)\big((-1)^k - p(k)\big)$. Summing side 1 and side 2 over all buckets $I$ yields $2^{-N} \sum_{\beta \in \mathbb F_2^N} \chi_\beta(w) (-1)^{|\beta_{\mathrm{in}} \cap y_{\mathrm{in}}|} \chi_\beta = e_{w + Y} \pmod 3$ identically on every randomness branch.

**Chernoff bounds.** For any $t, v > 0$, put $y = 2^v$, $X = y^{-t}$, $M = y^{1/2} + y^{-1/2} \ge 2$, $V = \log(1 + X)$, and $B = \log(M / 2)$. Up to $\operatorname{poly}(N + 1)$ factors, side-1 reply length $R_s(j)$ and worst-case side-2 exception count $F_s(j)$ over all $0 \le a \le s$ satisfy
$$
R_s(j) \le 2^{sV + tvj}, \qquad F_s(j) \le 2^{N + sB - vj + vN/K}. \tag{1}
$$
*Proof.* For $j \ge 0$, $\sum_{r=0}^j \binom{s}{r} \le (1 + X)^s X^{-j}$ gives $R_s(j)$ ($R_s(-1) = 0$). For $j = -1$, $F_s(-1) = 2^N \le 2^{N + sB + v}$; for $j = s$, $[0, s]$ contains all $k \in [0, a]$, so $F_s(s) = 0$. For $0 \le j < s$ and any exceptional $\beta$ with $|\beta_{\mathrm{in}}| \in [w_0, w_0 + W_{\mathrm{bkt}}]$, since $2 b_0 = a + w_0 - \lfloor s/2 \rfloor - j + \delta$ ($\delta \in \{-1, 0\}$) and $|\beta_{\mathrm{in}}| - w_0 \in [0, 1 + N/K]$, either $k \le b_0 - 1$ (giving $2k - a - (|\beta_{\mathrm{in}}| - s/2) \le -j - 1$) or $k \ge b_0 + j + 1$ (giving $2k - a - (|\beta_{\mathrm{in}}| - s/2) \ge j - N/K$). Thus every exception satisfies $|2k - a - (|\beta_{\mathrm{in}}| - s/2)| \ge j - 1 - N/K$. Writing $2k - a - (|\beta_{\mathrm{in}}| - s/2) = \sum_{i \in y_{\mathrm{in}}} (\beta_i - 1/2) - \sum_{i \in S_0 \setminus y_{\mathrm{in}}} (\beta_i - 1/2)$, summing $y^{\pm(2k - a - (|\beta_{\mathrm{in}}| - s/2))}$ over all $\beta \in \mathbb F_2^N$ yields exactly $2 \cdot 2^{N - s} (y^{1/2} + y^{-1/2})^s = 2 \cdot 2^{N + sB}$ (independent of $a$). Dividing by $y^{j - 1 - N/K}$ yields (1) up to the constant factor $2y$. $\square$

**Privacy.** Side 1's query specifies $(w, S_0, j)$ (with $j$ depending only on $s = |S_0|$ and piece index, never on $a$ or $y_{\mathrm{in}}$). Since $w$ is masked by uniform parent randomness and $S_0 = S_0(u)$ is enumerated across all $u \in \mathbb F_2^h \setminus \{0\}$, side 1's view is target-independent. Side 2 receives $(S_0, y_{\mathrm{in}}, j)$ and exceptional $\beta$, which depend only on $(u, y_*, s)$, independent of target $(a_*, s_*)$.

## 4. Outer split, common bucket embedding, and protocol interface

Identical to `9b6fd716` / `ee2eeb86` (Henzinger–Ragavan outer selector $T_a$ of rank $h = d + r$, $D = h_0 = 2d - h$, fixed-population common bucket embedding Lemma 4A, outer projection $A = [E + \Delta M \mid \Delta]$, $x = r_* + E q_0$, $S_0 = \{i : (Gu)_i = 0\}$, $Y = y_* \mathbf 1_{S_0}$), with the single change that Section 3's $S_0$-restricted on-the-fly $\mathbb F_3$-FWHT replaces the old total-weight bucket table lookup on side 1.

Specifically, for every $a_* \in \mathbb F_2^{2d}$ of weight in $[d - \tau, d]$ ($\tau = \lceil \sqrt d \rceil$, $r = (\tau + 1)\lceil \log(2d + 1) \rceil$), build rank-$h$ $T_{a_*} \in \mathbb F_2^{h \times 2d}$ checking all ones of $a_*$ plus $r$ parity rows with no nonempty dependency of weight $\le \tau$, so $T_{a_*}(q + a_*) = 0 \implies q = a_*$ for all candidates $q$. Lemma 4A builds common $R \in \mathbb F_2^{2d \times h}$, retained complements $V'_t \subseteq V_t$, and $|\mathcal L_{\mathrm{good}}| > |\mathcal L_0|/8$ with $T_a R$ invertible and cap $S_{\mathrm{cap}} := 2 C_{\mathrm{pen}}(2d + 1)$.

## 5. Outer list bound and on-the-fly FWHT work bound

If child pieces have exponents $(a_i, b_i)$ in parent side order with $a_i + t b_i \le \psi$, then for $t, v > 0$, putting
$$
Q_{S_0}(t, v) := t + (1 + t) \log\!\left(\frac{1 + 2^{(V + tB)/(1+t)}}{2}\right),
$$
parent exponents $(b, a)$ hold provided
$$
a \ge 1 - z, \qquad b + ta \ge z(1 + t) + (z/2)\psi + (1 - z)Q_{S_0} + 50/K. \tag{3}
$$
For each $s = |S_0|$ and piece $i$, pick $j \in \{-1, \dots, s\}$ minimizing
$$
2^{\lceil h a_i \rceil - \lfloor m b \rfloor} R_s(j) + 2^{\lceil h b_i \rceil - \lfloor m a \rfloor} F_s(j), \tag{4}
$$
and let $D_s$ sum the minima over pieces. Applying (1) bounds $\log$ of the minimum of (4) by $[h(a_i + tb_i) - m(b + ta) + N t + s(V + tB)]/(1 + t) + vN/K + O(\log m)$. Under uniform rows of $G$, $s = N - |Gu| \sim \mathrm{Bin}(N, 1/2)$, so
$$
\mathbb E_G\!\left[2^{h_0} \sum_{u \ne 0} D_{N - |Gu|}\right] \le 2^{[2d(1+t) + h\psi + N Q_{S_0} - m(b+ta)]/(1+t) + vN/K + o(m)} \le 2^{o(m)},
$$
and simultaneously for side-1 FWHT work,
$$
\mathbb E_G\!\left[\sum_{u \ne 0} 2^{N - |Gu|}\right] \le 2^h (3/2)^N.
$$
Combining both normalized expectations into the potential $\Phi(G) = 2^{-o(m)} 2^{h_0} \sum_{u \ne 0} D_{N-|Gu|} + 2^{-h}(3/2)^{-N} \sum_{u \ne 0} 2^{N-|Gu|}$ (initial mean $\le 2$) and fixing rows of $G$ bit-by-bit in $2^{2h}\operatorname{poly}(m)$ time yields a single deterministic public $G$ satisfying **both**:
1. Worst-case list/communication exponents $(b, a)$ bounded by $2^{A_* m + o(m)}$, and
2. Total side-1 FWHT work bounded by $O(\operatorname{poly}(m) \cdot 2^{D + h} (3/2)^N) = 2^{(z + (1-z)\log(3/2)) m + o(m)} \le 2^{0.681256 m + o(m)} \ll 2^{0.76799 m}$ (slack $> 0.086734$).

## 6. Stage-1 weight-class bucketed successive projections

Identical to `9b6fd716` / `ee2eeb86` with $M = 35$ shared bucketed classes (+1 heavy = $36$ total, $C_{\mathrm{in}} = 2^{11} = 2048$, $S_{\mathrm{in}} = 4096(2d' + 1)$). With $c_j = \log(1 + 2^{-j})$, $\gamma_k = \frac{1}{2}(c_1 - c_k)$, $\sigma_{k,c} = (1 - H((1 + \theta_{c-1})/2)) + \gamma_k \rho_c$ ($1 \le c \le 35$), and $\sigma_{k,36} = 1 - H((1 + \theta_{35})/2)$, side 2's exponent is at most $B_k(e) = C_k + D_k^{\mathrm{rate}} e$:

**Shared Stage-1 classes (`c`, $\theta_c$, $\rho_c$, `1-H(th)_lb`):**
```
1  0.145209 0.4022781 0.4022801956 | 2  0.176012 0.3287233 0.3287253905 | 3  0.192161 0.2940276 0.2940297209
4  0.202489 0.2731196 0.2731217490 | 5  0.209870 0.2587637 0.2587658237 | 6  0.215555 0.2480303 0.2480323984
7  0.220185 0.2394927 0.2394948363 | 8  0.224127 0.2323659 0.2323679954 | 9  0.227612 0.2261727 0.2261748005
10 0.230793 0.2206068 0.2206088786 | 11 0.233786 0.2154449 0.2154470086 | 12 0.236681 0.2105207 0.2105228046
13 0.239555 0.2056984 0.2057005235 | 14 0.242487 0.2008462 0.2008483299 | 15 0.245559 0.1958348 0.1958368727
16 0.248674 0.1908282 0.1908303082 | 17 0.251551 0.1862707 0.1862728407 | 18 0.254280 0.1820063 0.1820084448
19 0.256933 0.1779150 0.1779171298 | 20 0.259575 0.1738935 0.1738956357 | 21 0.262262 0.1698573 0.1698593860
22 0.264846 0.1660265 0.1660286417 | 23 0.267390 0.1623034 0.1623055313 | 24 0.269952 0.1586021 0.1586042492
25 0.272595 0.1548342 0.1548362978 | 26 0.275387 0.1509090 0.1509111248 | 27 0.278413 0.1467185 0.1467206103
28 0.281784 0.1421276 0.1421297375 | 29 0.285661 0.1369478 0.1369498813 | 30 0.290283 0.1309114 0.1309134643
31 0.296041 0.1236004 0.1236025277 | 32 0.303628 0.1143173 0.1143193703 | 33 0.314419 0.1017891 0.1017912488
34 0.331655 0.0833896 0.0833916505 | 35 0.365851 0.0525649 0.0525669735
```

**Stage-1 rate lines (`k`, $C_k$, $D_k^{\mathrm{rate}}$, `c_k_ub`, `min_sig_lb`, `rhs_ub`, `D_gap_lb`, `worst_c`):**
```
3 0.169925004 3.813635499  0.1699250015  0.0834800956  3.8136354957  0.0000000033  9
4 0.087462844 5.135551025  0.0874628413  0.0914132105  5.1355510216  0.0000000034  16
5 0.044394122 6.347233418  0.0443941194  0.0950744269  6.3472334146  0.0000000034  33
```

## 6A. Hidden telescoping paths

Set switches $e_1 = 0.03554456$, $e_2 = 0.06238081$, and $e_{\mathrm{hi}} = 0.215$. Build hidden telescoping paths over $k = 5, 4, 3$ with $K = 10^{20}$ subdivisions per active interval, exactly as in `9b6fd716`. Since $B_3(0.215) \le 0.98985663629 < 0.995 < 1$, the final piece is priced at $(0.785, 1)$.

## 6B. Root weight classes and cyclic-block common embedding

At the root set $m = l + 7$, $A_* = 0.76799 < \alpha = 96/125 = 0.768$, $z = 1 - A_* = 0.23201$, $d = \lfloor zm/2 \rfloor$, $N = m - 2d$, $D = h_0$. Classify nonzero-tag corrections by $|p'|$ using the 3 root rows below (columns: `class`, $\theta$, $\rho$, $p_c/q_c$, $e_*$, $\nu$, $e_T$, $e_D$, $t$, $v$, $q_{\mathrm{val}}$):

```
light 0.250782 0.1874748 1/1   0.0       0.0777990 0.0       0.0       0.2140000 3.016080309 0.694887694
mid1  0.287002 0.1351730 8/59  0.0916992 0.0436681 0.0916892 0.0792554 0.1880000 3.150229988 0.678324297
heavy 0.500000 0.0       0/1   0.1205127 0.0       0.1205027 0.0       0.1640000 3.293603571 0.663577992
```

With cyclic overlapping blocks ($q_c \le 59$), there are $M_{\mathrm{tot}} = 60$ layout entries across 60 distinct coordinate subsets (1 unrestricted light layout + 59 middle layout entries). Keep slab labels $a$ with $|a \cap I_s| \ge (\beta_c - 0.0001) d$ simultaneously across all 59 middle layouts (Hoeffding union bound leaves $\ge 2^{2d}/8$ labels eventually). Lemma 4A with $M = 60$, $C_{\mathrm{pen}} = 2048 = 2^{11}$ gives common $R$, retained $V'_t$, and cap $S_{\mathrm{root}} := 4096(2d + 1)$.

## 6C. Lifting a folded suffix read through a hidden bucket position

Identical to `9b6fd716` / `ee2eeb86`: for each layout, $b_{\mathrm{out}}$, $u \ne 0$, and slot, build public $(P, H)$ with $Z_0 = 0$ and $W_j \le 2(r + 1) 2^j (3/2)^k$ ($0 < \nu < 0.4150374\,\rho < \rho\log(4/3)$). Side 1 takes each $(q, w)$ in $F_{r,\beta}$ (and difference $j$), pairs it with $J'$'s hidden side-1 entry, and executes Section 3's on-the-fly $2^s$-point $\mathbb F_3$-FWHT on slice $S_0(u)$ at fixed $w_{\mathrm{out}}$, returning the $R_s(j)$ values $T_{I, S_0}(w_{\mathrm{in}} + e) \otimes e_{w_{\mathrm{out}}}$ ($e \subseteq S_0$, $|e| \le j$). Side 2 multiplies $J'$'s hidden side-2 list, $H_\beta$'s bucket Walsh rows, and Section 3's exceptional $\beta$ ($k \notin [b_0, b_0 + j]$). Exact correctness and privacy follow identically.

## 6D. Restricted endpoints, root costs, and exact rational certificate

All 23 active top and difference endpoints across all 3 rows (including both depths at active switches $e_1, e_2$ and final $(0.785, 1)$) are certified inline via pure-integer outward-rounded interval arithmetic at internal scale $10^{35}$:
1. $0.4150374 < 1 - \log(3/2)$ (gap $> 9.9 \times 10^{-8}$).
2. Shared Stage-1 table (35 classes): min $\rho$-gap $> 2.051e-06$, min $C_k$-gap $> 2.558e-09$, min $D_k$-gap $> 3.371e-09$, $B_3(0.215) \le 0.98985663629 < 0.995 < 1$.
3. Root table (3 rows): $\theta_0 < \dots < \theta_{1} < 1/2$; $0 < \rho < 1 - H(\theta)$, $0 < \nu < 0.4150374\,\rho$ on bucket rows; $\rho < \beta_c - 0.0001$ on middle rows; $0 < t < 1$, $0 < v < 8$, and $q_{\mathrm{val}} - Q_{S_0}(t, v) > 10^{-8}$ (min gap $> 9.953e-08$).
4. For all 23 active endpoints,
$$
(1 + t)A_* - z(1 + t + \psi/2) - (1 - z) q_{\mathrm{val}} > 10^{-5}. \tag{5}
$$
Minimum surplus $> 4.992521e-05$.
5. Side-1 on-the-fly FWHT work exponent: $z + (1 - z)\log(3/2) \le 0.68125536 < 0.76799$ (slack $> 0.08673464$).

```
class  rho_lb_1-H(th)  es_lb_2-2H     Q_S0_ub       q_gap_lb      min_surp_lb   worst_ep
light  0.1874847858    0.0000000000   0.6948875945  0.0000000995  0.0000515448  top:k4_e2
mid1   0.1351830215    0.0917092424   0.6783241969  0.0000001001  0.0000499252  top:k3_s
heavy  0.0000000000    0.1205226660   0.6635778925  0.0000000995  0.0002576607  top:k3_s
```

## 7. Uniform bit-operation and storage accounting

All counts (3 root classes, 60 bucket layout entries, 36 Stage-1 classes, $q_c \le 59$, $k \le 5$, $K = 10^{20}$) are finite absolute constants independent of $n$.

- **Storage $S(n) = O(n)$ (and combined).** Side 1 stores only the child dictionaries (across all 60 layouts and 36 Stage-1 classes) tensored with raw $s \in \mathbb F_2^N$—no $S_0$-specific suffix bucket tables—totaling $O(2^{D-k} \cdot 2^{k+h+N}) = O(2^m) = O(n)$ bits. Side 2 stores the child dictionaries tensored with full Walsh $\chi_\beta$ ($\beta \in \mathbb F_2^N$), totaling $O(2^m) = O(n)$ bits.
- **Preprocessing $P(n) = O(n^2)$.** $\mathbb F_3$-FWHT butterflies, common embeddings ($2^{6d+o(m)} = 2^{3zm+o(m)} \le 2^{0.70 m + o(m)}$), $(P, H)$ construction, Stage-1 greedy matrices, and greedy root $G$ minimizing $\Phi(G)$ ($2^{2h}\operatorname{poly}(m)$) take $O(n^2)$ bit ops.
- **Client work $L(n) = O(n^\alpha)$.** Client performs no FWHT; setup, filter scans, list generation, Section 3 coefficient synthesis, and $\mathbb F_3$ dot products cost $\le 2^{A_* m + o(m)}$.
- **Probes $T(n)$, communication $C(n)$, and server work $U(n)$ (all $O(n^\alpha)$).** Communication carries only the $R_s(j)$ reply values per query ($\le 2^{A_* m + o(m)}$ bits). Side 1's on-the-fly $2^s$-point $\mathbb F_3$-FWHT adds at most $O(\operatorname{poly}(m) \cdot 2^{D + h} (3/2)^N) = 2^{0.681256 m + o(m)} \ll 2^{0.76799 m}$ probes and bit ops (slack $> 0.086734$). Since $A_* = 0.76799 < 96/125 = \alpha$, the gap $10^{-5}$ absorbs all constants and $2^{o(m)}$ factors for large $n$ (small $n$ use public fallbacks), jointly proving all six bounds with indices $\alpha, 1, \alpha, 2, \alpha, \alpha$.
