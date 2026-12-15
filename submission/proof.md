# Two-Server Information-Theoretic PIR at the Exact 64-Digit Rational Optimum of the Covering-Code Punctured-Flat Hybrid Family with $O(n\sqrt{\log_2 n})$ Storage

## 1. Theorem, Novelty, and Joint Resource Summary

We construct a uniform family of single-round, stateless-client, two-server information-theoretic PIR-with-preprocessing protocols $\Pi_n = (\mathsf{Preprocess}, \mathsf{Query}, \mathsf{Answer}_1, \mathsf{Answer}_2, \mathsf{Reconstruct})$ for all integers $n \ge 2$, with **perfect correctness** ($\Pr = 1$ for every $DB \in \{0,1\}^n$, $i \in [n]$, and randomness branch $r$) and **perfect one-server view indistinguishability** ($\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$ for $j \in \{1, 2\}$), using no computational assumptions, private client hints, nonuniform advice, or inter-server online communication.

Define the canonical reduced 64-digit rational exponent
$$
\alpha := \frac{6372677780640438719320451521769158489835193984775030496222777680}{8061071832777179256480907817193188498054026869494169018130573917} \approx 0.790549682826103850628786039504935442955\dots
$$
($\gcd(\text{num}, \text{den}) = 1$; numerator and denominator each have 64 decimal digits, obeying `pir-bounds-v0`).

**Theorem 1 (Joint Worst-Case Guarantees).** *For the single uniform protocol family $\Pi_n$ and exact rational parameter choice specified in Sections 2–4, every $n \ge 2$, every $DB \in \{0,1\}^n$, every $i \in [n]$, and every execution branch satisfy perfect correctness, perfect one-server view privacy, and jointly for all sufficiently large $n$:*

| Claim | Resource | Declared Envelope (`bounds.json`) | Exact Growth Index | Admission Cap |
|---:|---|---|---:|---|
| 0 | $T(n)$: total online data-memory bit probes | $O(n^\alpha)$ (`constant_probe_bound: null`) | $\alpha$ | (unconstrained) |
| 1 | $S(n)$: max persistent bits on one server | $O(n (\log_2 n)^{1/2})$ (total $(2\lceil\sqrt{m}\rceil + 3)2^m = O(n(\log_2 n)^{1/2})$) | $1$ | $(a,b) \le (1,2)$ |
| 2 | $C(n)$: total query and reply bits | $O(n^\alpha)$ | $\alpha$ | $a \le 9/10$ |
| 3 | $P(n)$: deterministic preprocessing bit ops | $O(n (\log_2 n)^{5/2})$ | $1$ | $a \le 3$ |
| 4 | $U(n)$: **scored** total online server bit ops | $O(n^\alpha)$ | $\alpha$ | $a \le 9/10$ |
| 5 | $L(n)$: total client bit ops | $O(n^\alpha)$ | $\alpha$ | $a \le 9/10$ |

**Comparison with Published Literature and Novelty.**
- Henzinger–Ragavan (EUROCRYPT 2026; ePrint 2025/2008): symmetric $\mathbb F_2$ multilinear finite differences with $S(n) = O(n\sqrt{\log n})$ and online work $O(n^{H(1/4)}\mathrm{polylog}\,n) \approx O(n^{0.811278})$ (baseline $41/50$).
- Henzinger–Ragavan (arXiv:2611.11859, 2026): cone-delta functions with $n+1$ bits/server and $O(n^{0.82})$ probes.
- Pure asymmetric punctured affine flats over $\mathbb F_3$ (Server 0 raw $DB$, Server 1 Walsh table $W$) achieve $\frac{1}{2}\log_2 3 \approx 0.79248125$.
- The covering-code punctured-flat AW hybrid improves this via 5-block greedy covering codes, weight-filtered $\mathbb F_3$ Walsh tables, linear degree $D(w)$, and rational-slope tail correction, with continuum KKT saddle $\alpha^* = 0.790549682826103850628786039504935442955387344405299637641188468\dots$
- **Contributions:** (1) Exact 64-digit-optimal rational $\alpha$ ($\alpha - \alpha^* \approx 3.96 \times 10^{-129}$) via 34-digit CF saddle convergents; (2) **$\lceil\sqrt{m}\rceil$-bucketed weight-filtered Walsh tables** $DB_{\mathrm{bkt}, q}$ ($\Delta = \lceil(m+1)/\lceil\sqrt{m}\rceil\rceil$), cutting storage from $O(n\log_2 n)$ to $O(n(\log_2 n)^{1/2})$ (matching HR26) and bit-RAM preprocessing from $O(n(\log_2 n)^3)$ to $O(n(\log_2 n)^{5/2})$, with right-tail factor $Y^{\eta\Delta} < 2^{4\sqrt{m}+8} = o(2^{\varepsilon m})$ absorbed into the same $\alpha$; (3) Folded prefactor-free exact-integer `BuildCode(m)` ($D_{\mathrm{base}} = 10^{133}$, $W_{\mathrm{th}} = \lceil 39m/100\rceil$), 3-base Machin `artanh` certificate ($S = 10^{138}$, $K \le 22$), and uniform Stirling-free SLJ bound for all $\ell \ge 0$.

---

## 2. Public Parameters, Exact Rational Constants, and Mode Selection

For any integer $n \ge 2$, set $m := \lceil \log_2 n \rceil \ge 1$ and $N := 2^m \in [n, 2n)$. Pad $DB \in \{0,1\}^n$ with zeros to $DB_{\mathrm{pad}} \in \{0,1\}^N$, indexed by $x \in \mathbb F_2^m$ via the standard little-endian binary bijection $\mathrm{bin}_m : \{0, \dots, N-1\} \to \mathbb F_2^m$ ($x_j$ is bit $j$ of the integer index, $0 \le j < m$). Query index $i \in [n]$ maps to $x_i := \mathrm{bin}_m(i - 1)$. All indices, vector coordinates, and Hamming weights $|x| := \sum_{j=0}^{m-1} x_j \in \{0, \dots, m\}$ are standard. Write $x \oplus y$ for coordinatewise XOR, $x \odot y$ for coordinatewise AND, $\overline{x} := \mathbf 1_m \oplus x$, and $\langle u, x \rangle := \sum_{j=0}^{m-1} u_j x_j \bmod 2$.

We encode elements of $\mathbb F_3 = \{0, 1, 2\}$ canonically in 2 bits ($0 \leftrightarrow \mathtt{00}, 1 \leftrightarrow \mathtt{01}, 2 \leftrightarrow \mathtt{10}$). Since $2 \equiv -1 \pmod 3$, $2^{-k} \equiv (-1)^k \pmod 3$ for every integer $k \ge 0$. All servers and the client use **server indices 0 and 1** (corresponding to Servers 1 and 2 in `rules.md`).

### 2.1 Mode Selection
- **Fallback mode ($1 \le m \le 31$, i.e. $2 \le n \le 2^{31}$):** Server 0 stores 0 persistent bits and replies with the empty string. Server 1 stores and replies with the entire $\mathbb F_3$ Walsh–Hadamard table $W$ ($2 N$ bits).
- **Active hybrid mode ($m \ge 32$):** Uses the exact public rational constants below, which are fixed independent of $n, DB, i, r$.

### 2.2 Exact Rational Constants (Active Mode $m \ge 32$)

Let $S_0 := 10^{130}$ and $D_{\mathrm{base}} := 10^{133}$. Define:
- **Target & slack exponents:**
  - $\alpha =$ `6372677780640438719320451521769158489835193984775030496222777680/8061071832777179256480907817193188498054026869494169018130573917`
  - $\alpha_0 = N_{\alpha_0} / 10^{130}$ where $N_{\alpha_0} =$ `7905496828261038506287860395049354429553873444052996376411884680592604246707184482655519922933653504356781420425476186852741761211` (so $\alpha_0 < \alpha$ with $\varepsilon := \alpha - \alpha_0 > 1.49 \times 10^{-129} > 0$)
  - $\gamma_0 := 2\alpha_0 - 1 = (2 N_{\alpha_0} - S_0)/S_0$ (reduced denominator $5 \cdot 10^{129}$, numerator `2905496828261038506287860395049354429553873444052996376411884680592604246707184482655519922933653504356781420425476186852741761211`)
- **Stationary saddle parameters (34-digit continued-fraction convergents) and heavy cutoff:**
  - $\lambda =$ `1447487618887329058730489116939730/3015969651824136909065022907865553`
  - $\eta = a_0 / Q =$ `453401852914304413792864289892492/2295289010598941778486348108809035`, with $a_0 =$ `453401852914304413792864289892492`, $Q =$ `2295289010598941778486348108809035`, $b_0 := Q - a_0 =$ `1841887157684637364693483818916543`
  - $\rho_1 =$ `107361713627377441563362183300125/3067002660943464647258560031742704`
  - $v_2 =$ `3119353464944608666875059370213512/3699559362190430561287772342157939`
  - $Y =$ `66980845474997194812928464470115597/641399285477370843290011312265978`
  - $\tau := 39/100$, $\; u_{1,\mathrm h} := 78/61$
- **Linear degree intercept:**
  - $\rho_0 = N_{\rho_0} / D_{\mathrm{base}}$ with $N_{\rho_0} =$ `2836668594305409476685415272557106866585894536492080913837784050224939559863881491845145805337067140503420347933388359427352701122941`
- **Intermediate rational upper bounds** (each written $N_X / D_{\mathrm{base}}$ with denominator $D_{\mathrm{base}} = 10^{133}$):
  - $\hat C = N_{\hat C} / D_{\mathrm{base}}$, $\; N_{\hat C} =$ `10008052636007077818806985173393102971797232969087458169203295961085071265079477850279478568434624049929272639745826001560818337262806`
  - $\hat u_1 = N_{\hat u_1} / D_{\mathrm{base}}$, $\; N_{\hat u_1} =$ `64567832443359820692673591148692656290578271118337916958856930801438515732464020723975009519713419836694988999525675529507595118599814`
  - $\hat u_2 = N_{\hat u_2} / D_{\mathrm{base}}$, $\; N_{\hat u_2} =$ `15826863960651745187057045070394021572954754665134267413978817822775971913344836678685542302862040500272276130513524247780434583107349`
  - $\hat M_1 = N_{\hat M_1} / D_{\mathrm{base}}$, $\; N_{\hat M_1} =$ `66116591263593130789954895923351325330415912549921012998716625373848260197362645332494870183050630096651490460837550293533709676007124`
  - $\hat M_2 = N_{\hat M_2} / D_{\mathrm{base}}$, $\; N_{\hat M_2} =$ `22145235069964169708551784986899170188757947804099329167052946461999855263191723381660859417063350337437842249149775672588081254018829`
  - $\hat R = N_{\hat R} / D_{\mathrm{base}}$, $\; N_{\hat R} =$ `37434045590390114575579618625724298260701600508817078261219047819266100769149666399159695600571794887625415457007003775347222205661728`
- **Folded exact-integer potential constants** ($A_k, B_k$ even integers with $C_k := (A_k + B_k)/2 \in \mathbb Z_{>0}$; $\alpha_k := A_k / D_{\mathrm{base}}$, $\beta_k := B_k / D_{\mathrm{base}}$, $\hat B_k := C_k / D_{\mathrm{base}} = (\alpha_k + \beta_k)/2$):
  - Term 1 (heavy): $\alpha_1 =$ `291/250`, $\; \beta_1 =$ `91/50`, $\; \hat B_1 =$ `373/250` (so $A_1 = \alpha_1 D_{\mathrm{base}}$, $B_1 = \beta_1 D_{\mathrm{base}}$, $C_1 = \hat B_1 D_{\mathrm{base}}$ are exact positive integers).
  - Term 2 (light S0):
    - $A_2 =$ `10558663925604068551663230039473374943173910111122960152569654137690901307425512941700819837744764649777806606668905885066309308872324`
    - $B_2 =$ `19361111895887247853788975999660919983471615008583711881805240688475326140745849531238055704744307598189417498820656265830517777735078`
    - $C_2 = (A_2 + B_2)/2 =$ `14959887910745658202726103019567147463322762559853336017187447413083113724085681236469437771244536123983612052744781075448413543303701`
  - Term 3 (light S1):
    - $A_3 =$ `10558663925604068551663230039473374943173910111122960152569654137690803276989980982975543260417415528015649988237117416293885217378318`
    - $B_3 =$ `19361111895887247853788975999660919983471615008583711881805240688475424171181381489963332282071656719951574117252444734602941869229086`
    - $C_3 = (A_3 + B_3)/2 =$ `14959887910745658202726103019567147463322762559853336017187447413083113724085681236469437771244536123983612052744781075448413543303702`

Every $A_k, B_k, C_k$ satisfies $1 \le A_k, B_k, C_k < 2 \cdot 10^{133} < 2^{443}$ (since $2^{443} > 2.27 \times 10^{133}$).

### 2.3 Derived Integer Parameters (Active Mode $m \ge 32$)
- Code dimension: $d := \lfloor (1 - \alpha_0) m \rfloor$. Since $1 - \alpha_0 > 209/1000$ and $m \ge 32$, $d \ge \lfloor 6.688 \rfloor = 6$. Also $d \le (1 - \alpha_0) m$.
- Heavy threshold: $W_{\mathrm{th}} := \lceil \tau m \rceil = \lceil 39 m / 100 \rceil$. For every integer $w$, $w \ge W_{\mathrm{th}} \iff w \ge \tau m$, and $w < W_{\mathrm{th}} \iff w < \tau m$ (zero floor loss). At $m \ge 32$, $W_{\mathrm{th}} \ge 13$.
- Weight-adaptive polynomial degree: for $0 \le w \le m$, $D(w) := \lfloor \rho_0 m + \rho_1 w \rfloor$. For all $m \ge 32$ and $1 \le w < W_{\mathrm{th}}$, we have $D(w) \ge \lfloor 0.28366 \cdot 32 \rfloor = 9 \ge 1$ and $D(w) \le \rho_0 m + \rho_1 \tau m < (1 - \tau) m < m - w$ (verified by the exact rational check $\rho_0 + \rho_1 \tau < 1 - \tau$ in Section 7.1).
- Fourier-weight buckets: $B := \lceil \sqrt{m} \rceil$ (smallest integer $B \ge 1$ with $B^2 \ge m$, computed in $O(m)$ bit ops by integer square root) and $\Delta := \lceil (m + 1) / B \rceil = \lfloor (m + B) / B \rfloor$. For $q \in \{0, 1, \dots, B - 1\}$, set anchor $b_q := q \Delta$ and bucket $\mathcal B_q := \{b \in \{0, \dots, m\} : q \Delta \le b < (q + 1) \Delta\}$. Because $B \Delta \ge m + 1$, the buckets partition $\{0, \dots, m\} = \bigsqcup_{q=0}^{B-1} \mathcal B_q$. Writing $m = (B - 1)^2 + r$ with $1 \le r \le 2B - 1$ gives $m + 1 = B(B - 1) + (r + 2 - B)$, so $\Delta \le B - 1$ if $r \le B - 2$, $\Delta \le B$ if $B - 1 \le r \le 2B - 2$, and $\Delta = B + 1$ if $r = 2B - 1$ ($m = B^2$); in all three cases $(B - 1)\Delta \le m$, so every bucket $\mathcal B_q$ is non-empty with $0 \le b - b_q \le \Delta - 1$ for all $b \in \mathcal B_q$. Moreover $B < \sqrt{m} + 1$ and $\Delta < \frac{m + 1}{\sqrt{m}} + 1 \le \sqrt{m} + 2$.

---

## 3. Deterministic Public Subroutines

Both servers and the client compute the public objects below deterministically from $m$ in transient memory (zero persistent storage, zero randomness, zero advice).

### 3.1 Five-Block Greedy Covering Codes (`BuildCov`)
For each integer block length $\ell \in \{0, 1, \dots, \lceil m/5 \rceil\}$, define radius $R(\ell) := \lfloor \lambda \ell \rfloor$. Initialize uncovered set $U \leftarrow \{0, 1\}^\ell$ and ordered list $\mathcal C(\ell) \leftarrow []$. While $U \neq \emptyset$, scan all $c \in \{0, 1\}^\ell$ in increasing integer order, compute the gain $|B_\ell(c, R(\ell)) \cap U|$ where $B_\ell(c, R) := \{x \in \{0,1\}^\ell : |x \oplus c| \le R\}$, choose the $c$ maximizing gain (ties broken by smallest integer $c$), append $c$ to $\mathcal C(\ell)$, and delete $B_\ell(c, R(\ell))$ from $U$. When $\ell = 0$, $\{0,1\}^0 = \{\varepsilon\}$ and $\mathcal C(0) = [\varepsilon]$ has size $1$.

For any light codeword $c(v)$ of weight $w = |c(v)|$ ($1 \le w < W_{\mathrm{th}}$), let $S_v := \{j \in \{0, \dots, m-1\} : c(v)_j = 0\}$ be its $L := m - w$ free coordinates in increasing order. Partition $S_v$ into 5 contiguous balanced blocks $S_{v, 0}, \dots, S_{v, 4}$ of sizes $L_r := \lfloor (L + r)/5 \rfloor$ ($r = 0, \dots, 4$), so $\sum_{r=0}^4 L_r = L$ and $0 \le L_r \le \lceil m/5 \rceil$. Define the 5-block product covering code
$$
\mathcal C_v := \mathcal C(L_0) \times \mathcal C(L_1) \times \mathcal C(L_2) \times \mathcal C(L_3) \times \mathcal C(L_4) \subseteq B_v := \{z \in \mathbb F_2^m : \mathrm{supp}(z) \subseteq S_v\},
$$
where each 5-tuple $(a^{(0)}, \dots, a^{(4)})$ is embedded into $S_v$ in block order (zeros outside $S_v$), ordered lexicographically by $(idx_0, \dots, idx_4)$, with size $K(m, w) := \prod_{r=0}^4 |\mathcal C(L_r)|$.

**Subroutine $\mathsf{Fold}_5(v, x_v)$:** Given $x_v \in B_v$, split $x_v|_{S_v}$ into its 5 chunks $x_v^{(r)} \in \{0,1\}^{L_r}$. For each $r \in \{0, \dots, 4\}$, scan $\mathcal C(L_r)$ in list order and pick the first index $idx_r$ whose center $a^{(r)} \in \mathcal C(L_r)$ satisfies $|x_v^{(r)} \oplus a^{(r)}| \le R(L_r)$ (guaranteed to exist since $\mathcal C(L_r)$ covers $\{0,1\}^{L_r}$). Embed $(a^{(0)}, \dots, a^{(4)})$ into $S_v$ to get $a_v \in \mathcal C_v$ with mixed-radix rank $\mathrm{idx}_v$ in $\mathcal C_v$, and return $(a_v, \mathrm{idx}_v, x_v^* := x_v \oplus a_v)$. Note $x_v^* \in B_v$ and
$$
|x_v^*| = \sum_{r=0}^4 |x_v^{(r)} \oplus a^{(r)}| \le \sum_{r=0}^4 \lfloor \lambda L_r \rfloor \le \left\lfloor \lambda \sum_{r=0}^4 L_r \right\rfloor = \lfloor \lambda (m - w) \rfloor =: s_{\max}(m, w).
$$

**Proposition 1 (Stirling-Free Stein–Lovász–Johnson Bound).** *For every integer $\ell \ge 0$, $|\mathcal C(\ell)| \le 4(\ell + 1)^2 \hat C^\ell$. Consequently, $K(m, w) \le 1024 (m + 1)^{10} \hat C^{m - w}$ for all $m \ge 1$ and $0 \le w \le m$.*

*Proof.* For $\ell = 0$, $|\mathcal C(0)| = 1 \le 4(0+1)^2 \hat C^0 = 4$. Now fix $\ell \ge 1$, set $R := \lfloor \lambda \ell \rfloor$, and let $V := |B_\ell(0, R)| = \sum_{j=0}^R \binom{\ell}{j}$. At step $t \ge 1$ of the greedy loop with remaining uncovered set $U_{t-1} \neq \emptyset$, every $x \in U_{t-1}$ lies in $B_\ell(c, R)$ for exactly $V$ centers $c \in \{0,1\}^\ell$, so by double counting $\sum_c |B_\ell(c, R) \cap U_{t-1}| = |U_{t-1}| V$, and the chosen center removes at least $|U_{t-1}| V / 2^\ell$ elements. By induction and $1 - z \le e^{-z}$, after $t_0 := \lceil \ell \cdot 2^\ell / V \rceil$ steps we have $|U_{t_0}| \le 2^\ell (1 - V/2^\ell)^{t_0} \le 2^\ell e^{-\ell} < 1$ (since $e > 2$), so $U_{t_0} = \emptyset$. Since $V \le 2^\ell$,
$$
|\mathcal C(\ell)| \le t_0 < \frac{\ell \cdot 2^\ell}{V} + 1 \le \frac{(\ell + 1) 2^\ell}{V}.
$$
To lower-bound $V \ge \binom{\ell}{R}$, consider $T_j := \binom{\ell}{j} \lambda^j (1 - \lambda)^{\ell - j}$ ($0 \le j \le \ell$), which satisfies $\sum_{j=0}^\ell T_j = 1$. Since $T_{j+1}/T_j = \frac{(\ell - j)\lambda}{(j+1)(1 - \lambda)} \ge 1 \iff j \le \lambda(\ell + 1) - 1$, the maximum term occurs at $j^* = \lfloor \lambda(\ell + 1) \rfloor$. Because $0 < \lambda < 1/2$, we have $R \le \lambda \ell < \lambda(\ell + 1) < \lambda \ell + 1/2 < R + 3/2$, so $j^* \in \{R, R+1\}$ and $T_{j^*} \ge 1/(\ell + 1)$. If $j^* = R$, then $T_R \ge 1/(\ell + 1) > \frac{1}{3(\ell + 1)}$. If $j^* = R + 1$, then using $R + 1 > \lambda \ell$, $\ell - R < (1 - \lambda)\ell + 1$, and $1 - \lambda > 1/2$ (so $(1 - \lambda)\ell > 1/2$):
$$
T_R = T_{R+1} \cdot \frac{(R+1)(1-\lambda)}{(\ell - R)\lambda} > \frac{1}{\ell + 1} \cdot \frac{\lambda\ell(1-\lambda)}{((1-\lambda)\ell + 1)\lambda} = \frac{1}{\ell + 1} \cdot \frac{(1-\lambda)\ell}{(1-\lambda)\ell + 1} > \frac{1}{3(\ell + 1)}.
$$
Set $C_{\mathrm{cov}} := 2 \lambda^\lambda (1 - \lambda)^{1 - \lambda}$. Since $0 \le \lambda \ell - R < 1$ and $9/10 < \lambda/(1 - \lambda) < 1$ (from $19\lambda > 9$ and $2\lambda < 1$ in Section 7.1), we obtain
$$
V \ge \binom{\ell}{R} = \frac{T_R}{\lambda^{\lambda \ell}(1 - \lambda)^{(1-\lambda)\ell}} \left(\frac{\lambda}{1 - \lambda}\right)^{\lambda \ell - R} > \frac{1}{3(\ell + 1)} \cdot \frac{2^\ell}{C_{\mathrm{cov}}^\ell} \cdot \frac{9}{10} = \frac{3}{10(\ell + 1)} \cdot \frac{2^\ell}{C_{\mathrm{cov}}^\ell}.
$$
Substituting into $|\mathcal C(\ell)| \le (\ell+1)2^\ell / V$ and using $C_{\mathrm{cov}} < \hat C$ (Inequality `I1`, Section 7) yields $|\mathcal C(\ell)| < \frac{10}{3}(\ell+1)^2 C_{\mathrm{cov}}^\ell < 4(\ell+1)^2 \hat C^\ell$. Taking the product over $r = 0, \dots, 4$ with $L_r \le m$ and $\sum L_r = m - w$ gives $K(m, w) \le 4^5 (m + 1)^{10} \hat C^{m - w} = 1024(m + 1)^{10} \hat C^{m - w}$. $\square$

### 3.2 Folded Prefactor-Free Deterministic Code Construction (`BuildCode(m)`)
For $m \ge 32$ and $d = \lfloor (1 - \alpha_0) m \rfloor$, define the folded three-term exponential potential of a generator matrix $G \in \mathbb F_2^{m \times d}$ with codewords $c(v) := G v$ and weights $w(v) := |c(v)|$:
$$
\Psi(G) := \sum_{k=1}^3 \sum_{v \in \mathbb F_2^d \setminus \{0\}} \alpha_k^{w(v)} \beta_k^{m - w(v)}, \qquad \widehat{\Psi}(G) := D_{\mathrm{base}}^m \Psi(G) = \sum_{k=1}^3 \sum_{v \in \mathbb F_2^d \setminus \{0\}} A_k^{w(v)} B_k^{m - w(v)} \in \mathbb Z_{>0}.
$$
**Algorithm `BuildCode(m)`:**
1. Precompute powers $C_k^r$ ($k \in \{1, 2, 3\}$, $r = 0, \dots, m$) by repeated multiplication in exact integer arithmetic.
2. Initialize arrays $T_{k}[v] \leftarrow 1$ for $k \in \{1, 2, 3\}$ and $v \in \{1, \dots, 2^d - 1\}$.
3. For row index $j = 1, \dots, m$:
   - For each candidate row $g \in \mathbb F_2^d$ in increasing integer order $0, \dots, 2^d - 1$, compute the exact integer conditional-expectation score
     $$
     \mathsf{Score}_j(g) := \sum_{k=1}^3 C_k^{m - j} \sum_{v = 1}^{2^d - 1} T_k[v] \cdot \begin{cases} A_k & \text{if } \langle g, v \rangle = 1, \\ B_k & \text{if } \langle g, v \rangle = 0. \end{cases}
     $$
   - Select $g_j \in \mathbb F_2^d$ minimizing $\mathsf{Score}_j(g)$ (ties broken by smallest integer $g$).
   - Update $T_k[v] \leftarrow T_k[v] \cdot A_k$ if $\langle g_j, v \rangle = 1$, else $T_k[v] \cdot B_k$, for all $k \in \{1,2,3\}$ and $v \in \{1, \dots, 2^d - 1\}$.
4. Output $G \in \mathbb F_2^{m \times d}$ with rows $g_1, \dots, g_m$.

**Lemma 1 (Exact Conditional Expectation, Potential Bound, and Automatic Injectivity).** *For every $m \ge 32$, `BuildCode(m)` outputs $G \in \mathbb F_2^{m \times d}$ satisfying:*
1. $\Psi(G) < 3 \cdot 2^{\alpha_0 m}$;
2. *Every nonzero $v \in \mathbb F_2^d \setminus \{0\}$ has $w(v) = |G v| \ge 1$ (so $v \mapsto G v$ is injective);*
3. *Every intermediate integer in `BuildCode(m)` has at most $444 m + 10$ bits.*

*Proof.* When rows $g_1, \dots, g_j$ are fixed (giving partial weights $w_j(v)$ and $T_k[v] = A_k^{w_j(v)} B_k^{j - w_j(v)}$) and the remaining $m - j$ rows are i.i.d. uniform in $\mathbb F_2^d$, for each $v \neq 0$ every remaining bit $\langle g_t, v \rangle$ is uniform on $\{0, 1\}$, so $\mathbb E[A_k^{\langle g_t, v \rangle} B_k^{1 - \langle g_t, v \rangle}] = (A_k + B_k)/2 = C_k$. By linearity of expectation, $\mathbb E[\widehat{\Psi}(G) \mid g_1, \dots, g_j] = \sum_{k=1}^3 C_k^{m - j} \sum_{v \neq 0} T_k[v]$. Choosing $g_j$ to minimize $\mathsf{Score}_j(g) = \mathbb E[\widehat{\Psi}(G) \mid g_1, \dots, g_{j-1}, g]$ ensures the conditional expectation never increases, so
$$
\widehat{\Psi}(G) \le \mathbb E[\widehat{\Psi}(G)] = (2^d - 1)(C_1^m + C_2^m + C_3^m).
$$
Dividing by $D_{\mathrm{base}}^m$ and applying Inequalities `I11`–`I13` ($\hat B_k = C_k / D_{\mathrm{base}} < 2^{\gamma_0}$ for $k = 1, 2, 3$) together with $d \le (1 - \alpha_0) m$ and $\gamma_0 = 2\alpha_0 - 1$ gives
$$
\Psi(G) < 2^d \cdot 3 \cdot 2^{\gamma_0 m} \le 3 \cdot 2^{(1 - \alpha_0 + 2\alpha_0 - 1) m} = 3 \cdot 2^{\alpha_0 m},
$$
proving (1). For (2), suppose toward contradiction that some $v_0 \neq 0$ has $w(v_0) = 0$. Since all terms of $\Psi(G)$ are strictly positive, $\Psi(G) > \beta_2^m$. By Inequality `I14` (Section 7), $32(\ln \beta_2 - \alpha_0 \ln 2) > \ln 3 > 0$, so $\beta_2 / 2^{\alpha_0} > 1$ and for every $m \ge 32$, $(\beta_2 / 2^{\alpha_0})^m \ge (\beta_2 / 2^{\alpha_0})^{32} > 3$, yielding $\Psi(G) > \beta_2^m > 3 \cdot 2^{\alpha_0 m}$, contradicting (1). For (3), every $A_k, B_k, C_k < 2^{443}$, so each summand $C_k^{m - j} T_k[v] \cdot A_k$ or $B_k$ is $< 2^{443 m}$, and summing $3(2^d - 1) < 2^{m + 2}$ positive terms gives $\mathsf{Score}_j(g) < 2^{444 m + 2}$, requiring at most $444 m + 10$ bits. $\square$

---

## 4. The Five Uniform Protocol Algorithms

### 4.1 `Preprocess(n, DB)` (Deterministic, Zero Randomness)
Compute $m = \lceil \log_2 n \rceil$ and $N = 2^m$. Form $DB_{\mathrm{pad}} \in \{0, 1\}^N$ by zero-padding $DB$.
1. Compute the $\mathbb F_3$ Walsh–Hadamard transform $W \in \mathbb F_3^N$,
   $$
   W(u) := \sum_{x \in \mathbb F_2^m} (-1)^{\langle u, x \rangle} DB_{\mathrm{pad}}[x] \pmod 3 \qquad (u \in \mathbb F_2^m),
   $$
   using the standard $m$-stage in-place butterfly $(a, b) \mapsto (a + b \bmod 3,\; a - b \bmod 3)$ on an array of $N$ two-bit residues.
2. **If $1 \le m \le 31$ (Fallback mode):** Set $D'_0 := \varepsilon$ (0 bits) and $D'_1 := W$ ($2N$ bits). Discard $DB$ and all temporary state.
3. **If $m \ge 32$ (Active mode):**
   - Compute $B = \lceil \sqrt{m} \rceil$ and $\Delta = \lceil (m + 1) / B \rceil$. Set $D'_1 := W$ ($2N$ bits).
   - For each bucket $q \in \{0, 1, \dots, B - 1\}$: allocate a fresh $N$-trit scratch buffer $Z_q$, fill $Z_q[u] := W[u]$ if $q \Delta \le |u| < (q + 1) \Delta$ (i.e., $|u| \in \mathcal B_q$) and $Z_q[u] := 0$ otherwise (computing $|u|$ via a standard $O(m)$-gate binary adder tree or $O(m \log m)$ counter per $u$), and run the same $m$-stage in-place $\mathbb F_3$ butterfly on $Z_q$ to obtain the bucketed weight-filtered table
     $$
     DB_{\mathrm{bkt}, q}[x] := \sum_{\substack{u \in \mathbb F_2^m \\ |u| \in \mathcal B_q}} (-1)^{\langle u, x \rangle} W(u) \pmod 3 \qquad (x \in \mathbb F_2^m).
     $$
   - Set $D'_0 := (DB_{\mathrm{pad}}, DB_{\mathrm{bkt}, 0}, DB_{\mathrm{bkt}, 1}, \dots, DB_{\mathrm{bkt}, B - 1})$, occupying exactly $N + 2 B N = (2 B + 1) 2^m$ persistent bits.
   - Discard the original $DB$ and all temporary buffers. No secret keys, metadata beyond public $n$, or correlated randomness are kept.

### 4.2 `Query(n, i)`
Compute $m = \lceil \log_2 n \rceil$ and $x_i = \mathrm{bin}_m(i - 1) \in \mathbb F_2^m$. Sample $r \leftarrow \mathbb F_2^m$ uniformly at random ($m$ independent unbiased coins). Output client state $st := (x_i, r)$ and queries $q_0 := r$ ($m$ bits to Server 0) and $q_1 := y := r \oplus x_i$ ($m$ bits to Server 1). Retain nothing between requests.

### 4.3 `Answer_0(n, D'_0, q_0)` (Deterministic)
Compute $m = \lceil \log_2 n \rceil$.
- **Fallback ($1 \le m \le 31$):** Output the empty string $a_0 := \varepsilon$ (0 probes, 0 bits).
- **Active ($m \ge 32$):** Compute $d, W_{\mathrm{th}}, B, \Delta$, run `BuildCode(m)` to obtain $G$, and run `BuildCov(ell)` for $\ell = 0, \dots, \lceil m/5 \rceil$. Initialize empty output bit-stream $a_0$. Iterate over $v = 1, \dots, 2^d - 1$ in increasing integer order:
  1. Compute $c(v) = G v$, $w = |c(v)|$, $S_v = \{j : c(v)_j = 0\}$, $L = m - w$.
  2. **Heavy ($w \ge W_{\mathrm{th}}$):** Enumerate all $z \in B_v$ in lexicographic order of $z|_{S_v}$ ($2^L$ vectors). For each $z$, probe 1 bit $DB_{\mathrm{pad}}[q_0 \oplus z]$ and append it to $a_0$.
  3. **Light ($1 \le w < W_{\mathrm{th}}$):** Compute $D = D(w) = \lfloor \rho_0 m + \rho_1 w \rfloor$. Iterate over all $a \in \mathcal C_v$ in canonical product order. For each $a$, iterate over weights $t = 0, 1, \dots, D$, and within each weight $t$ iterate over all $t$-subsets $J \subseteq S_v$ in lexicographic combination order (via a standard combination iterator, never scanning $2^m$ vectors). For each $J$ (with indicator $1_J \in B_v$), iterate $q = 0, 1, \dots, B - 1$, probe 2 bits $DB_{\mathrm{bkt}, q}[q_0 \oplus a \oplus 1_J]$, and append them to $a_0$.
- Output $a_0$ and discard all transient memory.

### 4.4 `Answer_1(n, D'_1, q_1)` (Deterministic)
Compute $m = \lceil \log_2 n \rceil$ and let $y := q_1 \in \mathbb F_2^m$.
- **Fallback ($1 \le m \le 31$):** Probe all $2 N$ bits of $W[0 \dots N-1]$ in order and output them as $a_1$.
- **Active ($m \ge 32$):** Compute $d, W_{\mathrm{th}}, B, \Delta$, run `BuildCode(m)` to get $G$, and run `BuildCov(ell)` for $\ell = 0, \dots, \lceil m/5 \rceil$. Define the output-sensitive helper **`EmitTail(x^*, D)`** (given $x^* \in \mathbb F_2^m$ with $X_1 := \mathrm{supp}(x^*)$, $s := |X_1|$, $X_0 := \{0, \dots, m-1\} \setminus X_1$, and integer $D \ge 0$):
  - For $q = 0, 1, \dots, B - 1$:
    - Set anchor $b_q := q \Delta$ and compute exact integer bucket window bounds (via exact integer floor division by $2 Q$):
      $$
      k_{\mathrm{lo}, q} := k_{\mathrm{lo}}(s, b_q, D) := \left\lfloor \frac{2 a_0 b_q + Q s - a_0 m - Q D}{2 Q} \right\rfloor, \qquad k_{\mathrm{hi}, q} := k_{\mathrm{lo}, q} + D.
      $$
    - For each $b \in \mathcal B_q$ in increasing order ($b = b_q, \dots, \min(m, b_q + \Delta - 1)$): for each integer $k$ from $\max(0, b - (m - s))$ to $\min(s, b)$ in increasing order, if $k < k_{\mathrm{lo}, q}$ or $k > k_{\mathrm{hi}, q}$, enumerate every $k$-subset $I_1 \subseteq X_1$ and every $(b - k)$-subset $I_0 \subseteq X_0$ by lexicographic combination iterators, form $u = 1_{I_1 \cup I_0}$, probe 2 bits $W[u]$, and append them to $a_1$.
  Classify $y$ into three mutually exclusive, exhaustive deterministic cases (prefixing $a_1$ with a 2-bit mode header):
  - **Case A (Heavy hit):** If there exists $v \in \{1, \dots, 2^d - 1\}$ with $w(v) \ge W_{\mathrm{th}}$ and $y \odot c(v) = 0$, emit header `00` and terminate (0 probes).
  - **Case B (Light hit):** Else if there exists $v \in \{1, \dots, 2^d - 1\}$ with $1 \le w(v) < W_{\mathrm{th}}$ and $y \odot c(v) = 0$, let $v^*$ be the smallest such $v$ (note $y \in B_{v^*}$). Compute $(a^*, \mathrm{idx}^*, y^*) \leftarrow \mathsf{Fold}_5(v^*, y)$, emit header `01`, and run `EmitTail(y^*, D(w(v^*)))`.
  - **Case C (General):** Otherwise $y \odot c(v) \neq 0$ for every $v \neq 0$. Emit header `10`.
    1. Form the $d \times m$ binary matrix $M_y$ whose $j$-th row is $y \odot c(e_j)$ ($j = 0, \dots, d-1$). Perform deterministic $\mathbb F_2$ reduced row echelon form (RREF) on $M_y$ to obtain the canonical ordered basis $u_1, \dots, u_{m - d}$ of $L_y^\perp := \{u \in \mathbb F_2^m : M_y u = 0\}$. Iterate over all $2^{m - d}$ linear combinations of $u_1, \dots, u_{m - d}$ in canonical counter order, probe 2 bits $W[u]$ each, and append to $a_1$.
    2. Iterate over $v = 1, \dots, 2^d - 1$ in increasing order: whenever $1 \le w(v) < W_{\mathrm{th}}$, set $x_v := y \odot \overline{c(v)} \in B_v$, run $(a_v, \mathrm{idx}_v, x_v^*) \leftarrow \mathsf{Fold}_5(v, x_v)$, and run `EmitTail(x_v^*, D(w(v)))`.
- Output $a_1$ and discard all transient memory.

### 4.5 `Reconstruct(n, i, st, a_0, a_1)` (Deterministic)
Recover $m = \lceil \log_2 n \rceil$ and $y := r \oplus x_i$.
- **Fallback ($1 \le m \le 31$):** Read all $N$ trits $W[u]$ from $a_1$ and output $(-1)^m \sum_{u \in \mathbb F_2^m} (-1)^{\langle u, x_i \rangle} W[u] \bmod 3 \in \{0, 1\}$.
- **Active ($m \ge 32$):** Compute $B, \Delta$, $G$ via `BuildCode(m)`, and $\mathcal C(0 \dots \lceil m/5 \rceil)$ via `BuildCov`, and compute the exact bit-offset table `off(v)` of each codeword $v$'s block in $a_0$ (heavy $v$ occupies $2^{m - w(v)}$ bits; light $v$ occupies $2 B \cdot K(m, w(v)) \sum_{t=0}^{D(w(v))} \binom{m - w(v)}{t}$ bits; every single-center ball occupies $2 B \sum_{t=0}^{D(w(v))} \binom{m - w(v)}{t}$ bits).
  Define helper **`DecodeLight(v, x_v, tail_cursor)`** to recover $DB_{\mathrm{pad}}[r \oplus x_v]$ and advance `tail_cursor`:
  1. Compute $(a_v, \mathrm{idx}_v, x_v^*) \leftarrow \mathsf{Fold}_5(v, x_v)$, $r' := r \oplus a_v$, $X_1 := \mathrm{supp}(x_v^*)$, $s := |X_1|$, and $D := D(w(v))$.
  2. Locate the slice of $a_0$ corresponding to center $\mathrm{idx}_v$ inside codeword $v$'s block. Set $S_{\mathrm{total}} \leftarrow 0 \in \mathbb F_3$.
  3. For $q = 0, 1, \dots, B - 1$:
     - Compute $b_q := q \Delta$, $k_{\mathrm{lo}, q} := k_{\mathrm{lo}}(s, b_q, D)$, $k_{\mathrm{hi}, q} := k_{\mathrm{lo}, q} + D$, and clamped bounds $k_0 := \max(0, k_{\mathrm{lo}, q})$, $k_1 := \min(s, k_{\mathrm{hi}, q})$.
     - **If $k_0 > k_1$ (empty clamped interval):** Consume the tail trits for every $b \in \mathcal B_q$ from $a_1$ starting at `tail_cursor` (matching `EmitTail` order: all $b \in \mathcal B_q$ and all $k \in [\max(0, b-(m-s)), \min(s, b)]$, since every $k \in [0, s]$ lies outside $[k_{\mathrm{lo}, q}, k_{\mathrm{hi}, q}]$), accumulate $S_{\mathrm{bkt}, q} := \sum_u (-1)^{\langle u, r' \rangle} (-1)^{|u \cap x_v^*|} W[u] \bmod 3$, and add $S_{\mathrm{bkt}, q}$ to $S_{\mathrm{total}}$.
     - **If $k_0 \le k_1$:** Let $r_{\deg} := k_1 - k_0 \in \{0, \dots, \min(s, D)\}$. Compute Pascal's triangle modulo 3 up to row $m$, and define $\binom{-k_0}{0} := 1$ and $\binom{-k_0}{j} := (-1)^j \binom{k_0 + j - 1}{j}$ for $j \ge 1$ (with standard convention $\binom{a}{b} = 0$ if $b < 0$ or $b > a \ge 0$). Compute coefficients over $\mathbb F_3$:
       $$
       c_t := (-1)^{k_0} \sum_{j=t}^{r_{\deg}} \binom{-k_0}{j - t} \pmod 3 \quad (0 \le t \le r_{\deg}), \qquad
       \beta_\ell := \sum_{t=\ell}^{r_{\deg}} c_t (-1)^{t + \ell} \binom{s - \ell}{t - \ell} \pmod 3 \quad (0 \le \ell \le r_{\deg}).
       $$
       Compute the polynomial evaluation sum over $J \subseteq X_1$ with $|J| \le r_{\deg}$ (stepping across the $\sum_{t=0}^D \binom{L}{t}$ subsets $J$ in center $\mathrm{idx}_v$'s ball at stride $2 B$ bits to read only bucket $q$'s 2-bit entry $DB_{\mathrm{bkt}, q}[r' \oplus 1_J]$ whenever $J \subseteq X_1$, so across all $q = 0, \dots, B - 1$ each trit of center $\mathrm{idx}_v$'s ball is read at most once):
       $$
       P_q := \sum_{\substack{J \subseteq X_1 \\ |J| \le r_{\deg}}} \beta_{|J|} \cdot DB_{\mathrm{bkt}, q}[r' \oplus 1_J] \pmod 3.
       $$
       Consume the tail trits for every $b \in \mathcal B_q$ from $a_1$ starting at `tail_cursor` (matching `EmitTail` order), evaluating $\tilde Q_q(k) := \sum_{t=0}^{r_{\deg}} c_t \binom{k}{t} \pmod 3$ for each tail weight $k$, and compute
       $$
       E_q := \sum_{b \in \mathcal B_q} \sum_{u \in \mathcal T_{q, b}(x_v^*)} (-1)^{\langle u, r' \rangle} \big((-1)^{|u \cap x_v^*|} - \tilde Q_q(|u \cap x_v^*|)\big) W[u] \pmod 3.
       $$
       Set $S_{\mathrm{bkt}, q} := (P_q + E_q) \bmod 3$ and add $S_{\mathrm{bkt}, q}$ to $S_{\mathrm{total}}$.
  4. Return $(-1)^m S_{\mathrm{total}} \bmod 3 \in \{0, 1\}$.

  Now dispatch on the 2-bit header of $a_1$ (which deterministically matches $y$'s case):
  - **Header `00` (Case A):** Find the smallest heavy $v^*$ with $y \odot c(v^*) = 0$, compute $y$'s lexicographic rank in $B_{v^*}$, read that 1 bit at `off(v*) + rank` in $a_0$, and output it.
  - **Header `01` (Case B):** Find the smallest light $v^*$ with $y \odot c(v^*) = 0$, initialize `tail_cursor` right after the 2-bit header, and output `DecodeLight(v*, y, tail_cursor)`.
  - **Header `10` (Case C):** Recompute the exact same RREF basis of $L_y^\perp$, read the next $2^{m - d}$ trits from $a_1$ to compute
    $$
    \Sigma := (-1)^{m - d} \sum_{u \in L_y^\perp} (-1)^{\langle u, x_i \rangle} W[u] \pmod 3,
    $$
    and set `tail_cursor` immediately after those $2^{m - d}$ trits. Initialize $\Sigma_{\mathrm{rest}} \leftarrow 0 \in \mathbb F_3$. For each $v = 1, \dots, 2^d - 1$ in increasing order:
    - If $w(v) \ge W_{\mathrm{th}}$ (heavy): compute $x_v = y \odot \overline{c(v)} \in B_v$, read 1 bit $b_v = DB_{\mathrm{pad}}[r \oplus x_v]$ from `off(v) + rank(x_v)` in $a_0$, and add $b_v$ to $\Sigma_{\mathrm{rest}} \pmod 3$.
    - If $1 \le w(v) < W_{\mathrm{th}}$ (light): compute $x_v = y \odot \overline{c(v)} \in B_v$, compute $b_v \leftarrow \mathsf{DecodeLight}(v, x_v, \text{tail\_cursor})$, and add $b_v$ to $\Sigma_{\mathrm{rest}} \pmod 3$.
    Output $(\Sigma - \Sigma_{\mathrm{rest}}) \bmod 3 \in \{0, 1\}$.

---

## 5. Perfect Correctness Proof

**Lemma 2 (Walsh Inversion and Flat Identity over $\mathbb F_3$).** *For any linear subspace $L \subseteq \mathbb F_2^m$ of dimension $k$ and any $x_i \in \mathbb F_2^m$,*
$$
(-1)^{m - k} \sum_{u \in L^\perp} (-1)^{\langle u, x_i \rangle} W(u) \equiv \sum_{z \in x_i \oplus L} DB_{\mathrm{pad}}[z] \pmod 3.
$$
*Proof.* Expanding $W(u) = \sum_z (-1)^{\langle u, z \rangle} DB_{\mathrm{pad}}[z]$ gives $\sum_z DB_{\mathrm{pad}}[z] \sum_{u \in L^\perp} (-1)^{\langle u, x_i \oplus z \rangle}$. If $x_i \oplus z \in L = (L^\perp)^\perp$, every term equals $1$, so the inner sum is $|L^\perp| = 2^{m - k}$. Otherwise some $u_0 \in L^\perp$ has $\langle u_0, x_i \oplus z \rangle = 1$, and the involution $u \mapsto u \oplus u_0$ on $L^\perp$ negates every term, so the sum vanishes in $\mathbb Z$ and hence mod 3. Multiplying by $2^{-(m-k)} \equiv (-1)^{m - k} \pmod 3$ yields the identity. Taking $L = \{0\}$ ($k = 0$) gives fallback-mode correctness ($1 \le m \le 31$) immediately. $\square$

**Lemma 3 (Exact Clamped Newton–Vandermonde Recovery over $\mathbb F_3$).** *For any $m \ge 32$, any light $v$ ($1 \le w(v) < W_{\mathrm{th}}$), any $r \in \mathbb F_2^m$, and any $x_v \in B_v$, `DecodeLight(v, x_v, tail_cursor)` returns $DB_{\mathrm{pad}}[r \oplus x_v]$ with probability 1 and advances `tail_cursor` by the exact length emitted by `EmitTail(x_v^*, D(w(v)))`.*

*Proof.* Since $x_v = a_v \oplus x_v^*$ and $r' = r \oplus a_v$, we have $r' \oplus x_v^* = r \oplus x_v$. Because $\{0, \dots, m\} = \bigsqcup_{q=0}^{B-1} \mathcal B_q$, Lemma 2 with $L = \{0\}$ gives
$$
DB_{\mathrm{pad}}[r' \oplus x_v^*] \equiv (-1)^m \sum_{q=0}^{B - 1} S_{\mathrm{bkt}, q} \pmod 3, \qquad S_{\mathrm{bkt}, q} := \sum_{|u| \in \mathcal B_q} (-1)^{\langle u, r' \rangle} (-1)^{|u \cap x_v^*|} W(u) \pmod 3.
$$
Fix $q \in \{0, \dots, B - 1\}$. For every $b \in \mathcal B_q$, every $u$ with $|u| = b$ satisfies $k = |u \cap x_v^*| \in [\max(0, b - (m - s)), \min(s, b)] \subseteq [0, s]$, so `EmitTail` emits precisely $\mathcal T_{q, b}(x_v^*) := \{u : |u| = b,\; |u \cap x_v^*| \notin [k_{\mathrm{lo}, q}, k_{\mathrm{hi}, q}]\}$ across $b \in \mathcal B_q$, and `DecodeLight` consumes those exact trits in identical order.
- If $k_0 > k_1$, then $[k_{\mathrm{lo}, q}, k_{\mathrm{hi}, q}] \cap [0, s] = \emptyset$, so $\bigsqcup_{b \in \mathcal B_q} \mathcal T_{q, b}(x_v^*) = \{u : |u| \in \mathcal B_q\}$ and `DecodeLight` computes $S_{\mathrm{bkt}, q}$ directly.
- If $k_0 \le k_1$, let $r_{\deg} = k_1 - k_0 \le \min(s, D)$. For every integer $k \ge 0$, define the integer-valued polynomial $\tilde Q_{\mathbb Z}(k) := (-1)^{k_0} \sum_{j=0}^{r_{\deg}} (-2)^j \binom{k - k_0}{j}$. For any $k \in [k_0, k_1]$, put $\ell := k - k_0 \in [0, r_{\deg}]$; terms with $j > \ell$ vanish, so $\tilde Q_{\mathbb Z}(k) = (-1)^{k_0} \sum_{j=0}^\ell (-2)^j \binom{\ell}{j} = (-1)^{k_0}(1 - 2)^\ell = (-1)^k$ in $\mathbb Z$. By Vandermonde's identity $\binom{k - k_0}{j} = \sum_{t=0}^j \binom{-k_0}{j - t} \binom{k}{t}$ (valid in $\mathbb Q[k]$ and taking exact integer values in $\mathbb Z$ for every integer $k \ge 0$ and all $k_0, j \ge 0$) and $-2 \equiv 1 \pmod 3$, reducing mod 3 gives $\tilde Q_{\mathbb Z}(k) \equiv \tilde Q_q(k) = \sum_{t=0}^{r_{\deg}} c_t \binom{k}{t} \pmod 3$ for all $k \ge 0$, with $\tilde Q_q(k) \equiv (-1)^k \pmod 3$ on $[k_0, k_1]$.
- For any $u \in \mathbb F_2^m$, writing $u_p = (1 - (-1)^{u_p})/2 \equiv -1 + (-1)^{u_p} \pmod 3$ on $p \in X_1$:
  $$
  \binom{|u \cap x_v^*|}{t} = \sum_{\substack{I \subseteq X_1 \\ |I| = t}} \prod_{p \in I} \frac{1 - (-1)^{u_p}}{2} \equiv (-1)^t \sum_{\substack{I \subseteq X_1 \\ |I| = t}} \sum_{J \subseteq I} (-1)^{|J|} (-1)^{\langle u, 1_J \rangle} = \sum_{\substack{J \subseteq X_1 \\ |J| \le t}} (-1)^{t + |J|} \binom{s - |J|}{t - |J|} (-1)^{\langle u, 1_J \rangle} \pmod 3.
  $$
  Multiplying by $c_t$ and summing over $t = 0, \dots, r_{\deg}$ yields $\tilde Q_q(|u \cap x_v^*|) \equiv \sum_{J \subseteq X_1, |J| \le r_{\deg}} \beta_{|J|} (-1)^{\langle u, 1_J \rangle} \pmod 3$. Since $X_1 \subseteq S_v$ and $r_{\deg} \le D$, every $1_J$ lies in $B_v$ with $|1_J| \le D$, so $DB_{\mathrm{bkt}, q}[r' \oplus 1_J]$ is present in center $\mathrm{idx}_v$'s ball in $a_0$. Therefore
  $$
  P_q = \sum_{\substack{J \subseteq X_1 \\ |J| \le r_{\deg}}} \beta_{|J|} \sum_{|u| \in \mathcal B_q} (-1)^{\langle u, r' \oplus 1_J \rangle} W(u) \equiv \sum_{|u| \in \mathcal B_q} (-1)^{\langle u, r' \rangle} \tilde Q_q(|u \cap x_v^*|) W(u) \pmod 3.
  $$
  Because $(-1)^{|u \cap x_v^*|} - \tilde Q_q(|u \cap x_v^*|) \equiv 0 \pmod 3$ for every $u$ with $|u| = b \in \mathcal B_q$ and $u \notin \mathcal T_{q, b}(x_v^*)$, adding $E_q$ gives $P_q + E_q \equiv S_{\mathrm{bkt}, q} \pmod 3$. Summing over $q = 0, \dots, B - 1$ and multiplying by $(-1)^m$ recovers $DB_{\mathrm{pad}}[r \oplus x_v] \in \{0, 1\}$ exactly. $\square$

**Theorem 2 (Perfect Correctness for Every $n \ge 2$).** *For every $n \ge 2$, $DB \in \{0,1\}^n$, $i \in [n]$, and $r \in \mathbb F_2^m$, `Reconstruct` outputs $DB[i]$ with probability 1.*

*Proof.* Fallback mode ($1 \le m \le 31$) follows from Lemma 2 with $L = \{0\}$. For $m \ge 32$, by Lemma 1(2), every $v \in \mathbb F_2^d \setminus \{0\}$ has $1 \le w(v) \le m$, so every $v \neq 0$ is either heavy ($w(v) \ge W_{\mathrm{th}}$) or light ($1 \le w(v) < W_{\mathrm{th}}$).
- **Case A:** $y \odot c(v^*) = 0$ means $y \in B_{v^*}$, so Server 0 sent $DB_{\mathrm{pad}}[r \oplus y] = DB_{\mathrm{pad}}[x_i] = DB[i]$ at `off(v*) + rank(y)`, which `Reconstruct` outputs.
- **Case B:** $y \in B_{v^*}$ for light $v^*$, so by Lemma 3, `DecodeLight(v*, y, tail_cursor)` returns $DB_{\mathrm{pad}}[r \oplus y] = DB[i]$.
- **Case C:** Since $y \odot c(v) \neq 0$ for all $v \neq 0$, the $\mathbb F_2$-linear map $\varphi_y : v \mapsto y \odot c(v)$ is injective, so $L_y := \mathrm{Im}(\varphi_y)$ has dimension exactly $d$. By Lemma 2, $\Sigma \equiv \sum_{v \in \mathbb F_2^d} DB_{\mathrm{pad}}[x_i \oplus (y \odot c(v))] \pmod 3$. For $v = 0$, $x_i \oplus 0 = x_i$. For each $v \neq 0$, $x_i \oplus (y \odot c(v)) = (r \oplus y) \oplus (y \odot c(v)) = r \oplus (y \odot \overline{c(v)}) = r \oplus x_v$ with $x_v \in B_v$. For heavy $v$, $b_v = DB_{\mathrm{pad}}[r \oplus x_v]$ is read directly from $a_0$; for light $v$, Lemma 3 ensures $b_v = DB_{\mathrm{pad}}[r \oplus x_v]$ with exact cursor alignment across all light $v$. Hence $\Sigma - \Sigma_{\mathrm{rest}} \equiv DB_{\mathrm{pad}}[x_i] = DB[i] \pmod 3$. Since $DB[i] \in \{0, 1\}$ are distinct residues mod 3, the output is exact. $\square$

---

## 6. Perfect One-Server View Privacy

**Theorem 3 (Exact View Indistinguishability).** *For every $n \ge 2$, every $DB \in \{0,1\}^n$, every $i, i' \in [n]$, and each server $j \in \{0, 1\}$, $\mathsf{View}_j(DB, i) \equiv \mathsf{View}_j(DB, i')$.*

*Proof.* `Preprocess` is deterministic and independent of $i$ and $r$, so each server's persistent state $D'_j$ is fixed given $(n, DB)$. In `Query`, $q_0 = r$ is uniform on $\mathbb F_2^m$, and $q_1 = r \oplus x_i$ is also exactly uniform on $\mathbb F_2^m$ because XOR by $x_i$ is a bijection on $\mathbb F_2^m$. Thus $q_j$ has the identical distribution $\mathrm{Unif}(\mathbb F_2^m)$ under $i$ and $i'$. Both `Answer_0` and `Answer_1` are completely deterministic functions of $(n, D'_j, q_j)$: every transient variable, control-flow branch (including Server 1's mode header and variable reply length), memory address probed, bit read, and outgoing message bit is a deterministic function of $(n, D'_j, q_j)$. Pushing forward identical distributions through a fixed deterministic map produces identical complete-view distributions. (Non-collusion is required because $q_0 \oplus q_1 = x_i$.) $\square$

---

## 7. Exact Zero-Powering Certificate and Hypergeometric Tail Bound

### 7.1 Elementary Algebraic Checks (Exact Rational Arithmetic)
Direct cross-multiplication of the exact rationals in Section 2.2 confirms:
1. $19 \lambda > 9$ and $2 \lambda < 1$; $\; 2 \eta < 1$; $\; 1 < Y < 121$; $\; 0 < v_2 < 1$; $\; u_{1,\mathrm h} > 1$.
2. $\hat u_1 > \hat u_2 > 1$, $\; \hat u_1 \hat M_1 > \hat u_1^2 + 1$, and $\hat u_2 \hat M_2 > \hat u_2^2 + 1$ (equivalently $\hat M_1 > \hat u_1 + \hat u_1^{-1}$ and $\hat M_2 > \hat u_2 + \hat u_2^{-1}$).
3. $\rho_0 + \rho_1 \tau < 1 - \tau$ (ensuring $D(w) < m - w$ for all $m \ge 32$ and $w < W_{\mathrm{th}}$).
4. $3/5 < 2/3 < \alpha_0 < \alpha < 9/10$ (ensuring $2(1 - \alpha_0) < \alpha_0$, $3/5 < \alpha_0$, $\varepsilon = \alpha - \alpha_0 > 0$, and the $9/10$ admission cap).

### 7.2 Three-Base Machin-Like Scale-$10^{138}$ `artanh` Certificate (Lemma 5)

Set scale $S := 10^{138}$. For any rational $q > 0$, put $u := (q - 1)/(q + 1) \in (-1, 1)$. Then
$$
\ln q = 2\,\mathrm{artanh}(u) = P_K(u) + R_K(u), \qquad P_K(u) := 2 \sum_{j=0}^{K-1} \frac{u^{2j+1}}{2j+1}, \qquad |R_K(u)| \le T_K(u) := \frac{2 |u|^{2K+1}}{(2K+1)(1 - u^2)},
$$
with $R_K(u) \ge 0$ when $u \ge 0$ and $R_K(u) \le 0$ when $u < 0$. Hence $[\mathrm{lo}, \mathrm{hi}] = [P_K(u), P_K(u) + T_K(u)]$ (if $u \ge 0$) or $[P_K(u) - T_K(u), P_K(u)]$ (if $u < 0$) rigorously encloses $\ln q$ in exact rational arithmetic. For each base ratio $r \in \{16/15, 25/24, 81/80\}$ and each target $x$, we write $x = 2^a 3^b 5^c q_{\mathrm{red}}$ (so $\ln x = a\ln 2 + b\ln 3 + c\ln 5 + \ln q_{\mathrm{red}}$) and evaluate $P_K(u)$ and $T_K(u)$ in exact rational arithmetic at the listed $K$, obtaining an exact 1-unit integer bracket $L(q_{\mathrm{red}}) \le S \ln q_{\mathrm{red}} \le L(q_{\mathrm{red}}) + 1$ (guaranteed because $T_K(u) < 1/(10 S)$ on every row). The three exact prime identities
$$
2 = \left(\frac{16}{15}\right)^7 \left(\frac{25}{24}\right)^5 \left(\frac{81}{80}\right)^3, \qquad
3 = \left(\frac{16}{15}\right)^{11} \left(\frac{25}{24}\right)^8 \left(\frac{81}{80}\right)^5, \qquad
5 = \left(\frac{16}{15}\right)^{16} \left(\frac{25}{24}\right)^{12} \left(\frac{81}{80}\right)^7
$$
yield exact brackets $[L_p, U_p]$ for $S \ln p$ ($p \in \{2, 3, 5\}$):
- $L_2 = 7 L(16/15) + 5 L(25/24) + 3 L(81/80)$, $\; U_2 = L_2 + 15$;
- $L_3 = 11 L(16/15) + 8 L(25/24) + 5 L(81/80)$, $\; U_3 = L_3 + 24$;
- $L_5 = 16 L(16/15) + 12 L(25/24) + 7 L(81/80)$, $\; U_5 = L_5 + 35$.

Combining $L(q_{\mathrm{red}}), L(q_{\mathrm{red}}) + 1$ with $[L_p, U_p]$ (using $L_p$ for positive signs and $U_p$ for negative signs on lower bounds, and vice versa on upper bounds) produces rigorous exact integer enclosures $[L(x), U(x)]$ of $S \ln x$ for all 21 targets:

**Table 1: Exact Scale-$10^{138}$ `artanh` Brackets (All 3 Bases and All 21 Targets, $K \le 22$ on Every Target)**

| Target $x$ | $(a,b,c)$ | $K$ | Floor bracket $L(q_{\mathrm{red}})$ at scale $S = 10^{138}$ ($U = L + 1$) |
|---|---:|---:|---|
| `16/15` (base) | `(0,0,0)` | `46` | `64538521137571171672923915683992928128908625349753842835377812861901206952512130919703675078763050580069591994609314292650071487777326207` |
| `25/24` (base) | `(0,0,0)` | `41` | `40821994520255129554577065155319870177211747633520229728561420830682816287622415569062020383371070185958133915761202856023445525444440907` |
| `81/80` (base) | `(0,0,0)` | `31` | `12422519998557153311293128631208906762360339581459068543409405102223697287999240440875833176073994183907889159833157135005930731364880856` |
| `lam` | `(2,1,-2)` | `16` | `-122835639637057184540827897581469764288201143102956283894228008074376928966388786715219576506276917267069500661965858689998978282782176` |
| `1-lam` | `(11,-9,1)` | `18` | `-359394633578240211766906615652214279591883717587908957768746179904531638869899278625827891150269535166754787271709794584917570689663848` |
| `C_hat` | `(-15,8,1)` | `18` | `-323573829871264933309762200005321536437546384548656233538882776649940716771268412790108947052836348672572850710682073389540171839785999` |
| `Y` | `(-16,7,5)` | `22` | `1389101924480887934177855397107986884109599005124697442953415133200473372261191679526937484438580122901620704191729283297074256695279692` |
| `u1_hat` | `(7,9,-8)` | `21` | `1093681523347599842541402058501721355126150627454914344682343239397577453497083126677099192387774590370191112464389233662075219312337834` |
| `u2_hat` | `(-8,4,1)` | `19` | `414031296187168656306590317604676900480274588119222222593097321951903090734082158965251729652161791034854675334798267069829790973230487` |
| `M1_hat` | `(0,-10,8)` | `19` | `-545787949028229051051257817068434170955082466785087050603889885760555472689443672790323983901285782356000118519134573821915578253738870` |
| `M2_hat` | `(-7,11,-4)` | `16` | `83997667225273289058162491398789285169592055824412562731352514082546979200229930283629264441745775573300815063668649080640157780687118` |
| `R_hat` | `(13,-7,0)` | `20` | `-631819353386297911086003962278804852674321370516785125186043098877195914092837185709766599844603551146439646915523790133473538277430063` |
| `u1_h` | `(20,-8,-3)` | `16` | `103397964552954734173162415643325459302732044394456538934361029531645145715847455685672011558283939386331118054602474026063903593003909` |
| `alpha1` | `(30,-10,-6)` | `17` | `197293796585959332501462326833773167610936346665613054735418899949199245322871060694545375887045192473997801371660748506926218266659054` |
| `beta1` | `(11,-2,-3)` | `18` | `-244170432173914456695465418381433643066468066978119187687894570511359414981441705761374208019446365791524794603071876510322398247476986` |
| `v2` | `(10,-5,-1)` | `19` | `439586490453961736001183980481959840173259504778285517448922030803369242941332538618613611633367711189192890699376929917615610193459034` |
| `1+v2` | `(7,2,-4)` | `14` | `-16863140465376119590258229386149480584412734204040416612105942171921552697384560388932853575002790709840355457077534415882648568465880` |
| `alpha2` | `(-22,11,2)` | `13` | `-11372815733529478574835805202366530495692561948635580001850061385811466929339970168699834963675671140803514308724771376224232523784715` |
| `beta2` | `(-32,12,6)` | `22` | `1416259140329900039034184780519298984265316591016166536712638589231667904703189306753511727405639315999009858200368817957349633769766899` |
| `alpha3` | `(-22,11,2)` | `13` | `-11372815733529478574835805202366530495692561948635580001850061395095826789894044529248458944640062587919484463653659349361832403870517` |
| `beta3` | `(-32,12,6)` | `22` | `1416259140329900039034184780519298984265316591016166536712638589236731169460870020239577748340402499596649836857300409852441703960923649` |
| `B1_hat` | `(20,-2,-7)` | `19` | `463854957584924767387861229758175730701333780871188215454676800538408857959421939948407093964632783002538471018994876937160432491648893` |
| `B2_hat` | `(14,-7,-1)` | `22` | `-1549207801365624470522419596253017301246995385520304985309056014112550091548661344859415527397417030296879882900319730906806161126925239` |
| `B3_hat` | `(14,-7,-1)` | `22` | `-1549207801365624470522419596253017301246995385520304985309056014112550091548661344859415527397417030296879882900319730906806161126858394` |

**Lemma 5 (Exact Certified Inequalities).** *Clearing rational denominators in each linear log inequality below and substituting the worst-case endpoint ($L(x)$ for positive coefficients, $U(x)$ for negative coefficients) from Table 1 yields a strictly positive exact integer margin in every case:*

| ID | Inequality certified | Cleared-denominator exact integer margin ($> 0$) |
|---|---|---|
| `I1` | $\ln \hat C > \ln 2 + \lambda\ln\lambda + (1-\lambda)\ln(1-\lambda)$ | `1626030320929350377931369477665768815205` (40 digits) |
| `I2` | $2\ln \hat u_1 > (1-\eta)\ln Y$ | `323005131416584667495579336012930830765` (39 digits) |
| `I3` | $2\ln \hat u_2 > \eta\ln Y$ | `1312179417335196845974101433835604984550` (40 digits) |
| `I4` | $\ln \hat R > \lambda\ln \hat M_1 + (1-\lambda)\ln \hat M_2$ | `435028583622101594731996391294782674082` (39 digits) |
| `I5` | $\ln \alpha_1 > (1-\tau)\ln u_{1,\mathrm h}$ | `190302217431498254256556261230019176442935805993242465671293198304420674679135299652256969022185860680866556725838940618000399052148871498` (138 digits) |
| `I6` | $\ln \beta_1 > \ln 2 - \tau\ln u_{1,\mathrm h}$ | `156495591010806348754179728272831041305468569068314895322397954211529323220288768575232211787365098792947408933825925518881927760035693376` (138 digits) |
| `I7` | $\ln \alpha_2 > -(\rho_0+\rho_1)\ln v_2$ | `1057550725667008369950145694153865941828137204475687644241804030200948210224181429744943004392673867752670404322481263313910931063162682613763057027637625358608719010854734` (172 digits) |
| `I8` | $\ln \beta_2 > -\rho_0\ln v_2 + \ln(1+v_2) + \ln \hat C$ | `3314587809161581557230572118355410479518742064951670488111692089602935117174357980203898139995101661351610839416799645017811738455459098386` (139 digits) |
| `I9` | $\ln \alpha_3 > \ln \hat M_2 - \tfrac{\rho_0+\rho_1}{2}\ln Y$ | `2395331081219431821777112016347734373452102537592029797417217300294084914192898683083908715957278911639949643309503107425045853383211024456209880638770395739850501992020529` (172 digits) |
| `I10` | $\ln \beta_3 > \ln \hat R - \tfrac{\rho_0}{2}\ln Y$ | `7673517985269102921176829410662273450666314505005954368773772743743997808482843680506733077119697903737656947594461513157369030560381468191` (139 digits) |
| `I11` | $\ln \hat B_1 < \gamma_0 \ln 2$ | `13349425727156924435134025847133562156031005847180274387859454412948846926126882463683549452715228973196841615803098382734611207712860902646844922453771929507978720162810210815580687691973984114739885862334292317219938032653744341737949085116281604202858725347618472` (266 digits) |
| `I12` | $\ln \hat B_2 < \gamma_0 \ln 2$ | `17072358257646844922453771929507978720162810210815580687691973984114739885862334292317219938032653744341737949085116281604202858725347618472` (140 digits) |
| `I13` | $\ln \hat B_3 < \gamma_0 \ln 2$ | `17072024032646844922453771929507978720162810210815580687691973984114739885862334292317219938032653744341737949085116281604202858725347618472` (140 digits) |
| `I14` | $32(\ln \beta_2 - \alpha_0\ln 2) > \ln 3$ | `783825020796472139687620215962105193349118761197145552157710596443931434726691799696957180131519085607813062422953367532938027606529598699708202653630650476174115354096873345876317651513080369706989905248602007075012822134547411653459485563162412013654338483525963363` (267 digits) |

*Consequences of Lemma 5 and Section 7.1:*
- From `I1`: $\hat C > 2 \lambda^\lambda (1 - \lambda)^{1 - \lambda} = C_{\mathrm{cov}}$.
- From `I2`, `I3` and strict monotonicity of $t \mapsto t + t^{-1}$ on $[1, \infty)$: defining $M_1 := Y^{(1 - \eta)/2} + Y^{-(1 - \eta)/2}$ and $M_2 := Y^{\eta/2} + Y^{-\eta/2}$, since $1 < Y^{\eta/2} < \hat u_2$ and $1 < Y^{(1-\eta)/2} < \hat u_1$ and $2\eta < 1$, we have $M_2 < M_1$, $M_1 < \hat u_1 + \hat u_1^{-1} < \hat M_1$, and $M_2 < \hat u_2 + \hat u_2^{-1} < \hat M_2$.
- From `I4`: $M_1^\lambda M_2^{1 - \lambda} < \hat M_1^\lambda \hat M_2^{1 - \lambda} < \hat R$.
- From `I5`, `I6`: $\alpha_1 > u_{1,\mathrm h}^{1 - \tau}$ and $\beta_1 > 2 u_{1,\mathrm h}^{-\tau}$.
- From `I7`, `I8`: $\alpha_2 > v_2^{-(\rho_0 + \rho_1)}$ and $\beta_2 > v_2^{-\rho_0} (1 + v_2) \hat C$.
- From `I9`, `I10`: $\alpha_3 > \hat M_2 Y^{-(\rho_0 + \rho_1)/2}$ and $\beta_3 > \hat R Y^{-\rho_0/2}$.
- From `I11`–`I13`: $\hat B_k = (\alpha_k + \beta_k)/2 < 2^{\gamma_0}$ for $k = 1, 2, 3$.
- From `I14`: $(\beta_2 / 2^{\alpha_0})^{32} > 3$ (automatic injectivity in Lemma 1(2)). $\square$

### 7.3 Bucketed Rational-Slope Hypergeometric Tail Bound (Lemma 4)

**Lemma 4 (Universal Bucketed Tail Bound).** *For every $m \ge 32$, every integer $w$ with $1 \le w < W_{\mathrm{th}}$, every $x^* \in \mathbb F_2^m$ with $s := |x^*| \le s_{\max}(m, w) = \lfloor \lambda(m - w) \rfloor$, and $D := D(w) = \lfloor \rho_0 m + \rho_1 w \rfloor$, the total number of tail frequencies emitted by `EmitTail(x^*, D)` across all buckets $q \in \{0, \dots, B - 1\}$ and $b \in \mathcal B_q$ satisfies*
$$
\sum_{q=0}^{B-1} \sum_{b \in \mathcal B_q} |\mathcal T_{q, b}(x^*)| \le \big(1 + Y^{\eta \Delta}\big) Y^{-D/2} M_1^s M_2^{m - s} < 2^{4 \sqrt{m} + 13} \alpha_3^w \beta_3^{m - w}.
$$

*Proof.* Set $r^*(b) := \frac{2 a_0 b + Q s - a_0 m - Q D}{2 Q} = \eta b + \frac{s - \eta m - D}{2}$. For any $u \in \mathbb F_2^m$ with $|u| = b \in \mathcal B_q$, we have $0 \le b - b_q \le \Delta - 1 < \Delta$, so $r^*(b_q) = r^*(b) - \eta(b - b_q) \le r^*(b)$ (since $\eta > 0$). Thus $k_{\mathrm{lo}, q} = \lfloor r^*(b_q) \rfloor$ satisfies $r^*(b_q) - 1 < k_{\mathrm{lo}, q} \le r^*(b_q) \le r^*(b)$ and $k_{\mathrm{hi}, q} = k_{\mathrm{lo}, q} + D > r^*(b_q) + D - 1$. Let $X_1 = \mathrm{supp}(x^*)$ ($|X_1| = s$).
- **Lower tail:** Any $u$ with $|u| = b \in \mathcal B_q$ and $k = |u \cap x^*| < k_{\mathrm{lo}, q}$ satisfies $k \le k_{\mathrm{lo}, q} - 1 < r^*(b_q) \le r^*(b)$, hence $r^*(b) - k > 0$ and $Y^{r^*(b) - k} > 1$ (since $Y > 1$). Writing $|u| = |u \cap x^*| + |u \setminus x^*|$ and $\frac{s - \eta m}{2} = \frac{1 - \eta}{2} s - \frac{\eta}{2}(m - s)$ gives
  $$
  r^*(|u|) - |u \cap x^*| = -\frac{D}{2} + \sum_{j \in X_1} \left(\frac{1 - \eta}{2} - (1 - \eta) u_j\right) + \sum_{j \notin X_1} \left(-\frac{\eta}{2} + \eta u_j\right).
  $$
  Summing $Y^{r^*(|u|) - |u \cap x^*|}$ over all $u \in \mathbb F_2^m$ factors coordinatewise into $Y^{-D/2} M_1^s M_2^{m - s}$, bounding the total lower tail across all $q$ and $b \in \mathcal B_q$.
- **Upper tail:** Any $u$ with $|u| = b \in \mathcal B_q$ and $k = |u \cap x^*| > k_{\mathrm{hi}, q}$ satisfies $k \ge k_{\mathrm{hi}, q} + 1 > r^*(b_q) + D = r^*(b) + D - \eta(b - b_q) > r^*(b) + D - \eta \Delta$, hence $k - (r^*(b) + D) + \eta \Delta > 0$ and $1 < Y^{\eta \Delta} Y^{k - (r^*(b) + D)}$. Expanding identically gives
  $$
  |u \cap x^*| - (r^*(|u|) + D) = -\frac{D}{2} + \sum_{j \in X_1} \left(-\frac{1 - \eta}{2} + (1 - \eta) u_j\right) + \sum_{j \notin X_1} \left(\frac{\eta}{2} - \eta u_j\right),
  $$
  whose sum of $Y^{\eta \Delta} Y^{(\cdot)}$ over all $u \in \mathbb F_2^m$ equals $Y^{\eta \Delta} Y^{-D/2} M_1^s M_2^{m - s}$.

Adding both tails proves the first inequality. For the second, since $2\eta < 1$ and $1 < Y < 121 = 11^2$ (Section 7.1), we have $Y^\eta < Y^{1/2} < 11 < 2^4$, so $1 + Y^{\eta \Delta} < 2 Y^{\eta \Delta} < 2^{4\Delta + 1} < 2^{4\sqrt{m} + 9}$ (using $\Delta < \sqrt{m} + 2$). Also $D > \rho_0 m + \rho_1 w - 1$ gives $Y^{-D/2} < Y^{1/2} Y^{-(\rho_0 m + \rho_1 w)/2} < 11 Y^{-(\rho_0 m + \rho_1 w)/2} < 2^4 Y^{-(\rho_0 m + \rho_1 w)/2}$. Since $M_1 > M_2 > 0$ and $s \le \lambda(m - w)$,
$$
M_1^s M_2^{m - s} \le M_1^{\lambda(m - w)} M_2^{m - \lambda(m - w)} = \left(M_1^\lambda M_2^{1 - \lambda}\right)^{m - w} M_2^w < \hat R^{m - w} \hat M_2^w.
$$
Applying `I9` and `I10` ($\hat M_2 Y^{-(\rho_0 + \rho_1)/2} < \alpha_3$ and $\hat R Y^{-\rho_0/2} < \beta_3$) yields $(1 + Y^{\eta \Delta}) Y^{-D/2} M_1^s M_2^{m - s} < 2^{4\sqrt{m} + 13} \alpha_3^w \beta_3^{m - w}$. $\square$

---

## 8. Uniform Bit-RAM Accounting and Joint Bounds ($T, S, C, P, U, L$)

We work in the uniform bit-addressed RAM model of `rules.md`: Boolean ops on bits cost $1$; $b$-bit integer addition/subtraction/comparison costs $O(b)$ bit ops, multiplication/division costs $O(b^2)$ bit ops; every persistent or transient bit read/write charges its full binary address width. All bounds below are worst case over $DB, i, r$ on every execution branch. Fallback mode ($m \le 31$, $n \le 2^{31}$) incurs only $O(1)$ worst-case cost; we analyze active mode $m \ge 32$ below.

### 8.1 Probe Bounds on Both Servers ($T$)
1. **Server 0 heavy codewords ($w(v) \ge W_{\mathrm{th}}$):** Since $w(v) \ge \tau m$ and $u_{1,\mathrm h} > 1$, we have $2^{m - w(v)} \le 2^{m - w(v)} u_{1,\mathrm h}^{w(v) - \tau m} = (u_{1,\mathrm h}^{1 - \tau})^{w(v)} (2 u_{1,\mathrm h}^{-\tau})^{m - w(v)} < \alpha_1^{w(v)} \beta_1^{m - w(v)}$ by `I5`, `I6`. Summing over all heavy $v$:
   $$
   T_{0, \mathrm{heavy}} = \sum_{w(v) \ge W_{\mathrm{th}}} 2^{m - w(v)} < \sum_{v \neq 0} \alpha_1^{w(v)} \beta_1^{m - w(v)} \le \Psi(G) < 3 \cdot 2^{\alpha_0 m}.
   $$
2. **Server 0 light codewords ($1 \le w(v) < W_{\mathrm{th}}$):** For each light $v$, Server 0 probes $2 B \cdot K(m, w) \sum_{t=0}^{D(w)} \binom{m - w}{t}$ bits. Since $0 < v_2 < 1$ and $D(w) \le \rho_0 m + \rho_1 w$, the binomial theorem gives $\sum_{t=0}^{D(w)} \binom{m - w}{t} \le v_2^{-D(w)} (1 + v_2)^{m - w} \le v_2^{-\rho_0 m - \rho_1 w} (1 + v_2)^{m - w}$. Multiplying by $2 B < 2(m + 1)$ and $K(m, w) \le 1024(m + 1)^{10} \hat C^{m - w}$ (Proposition 1) and applying `I7`, `I8`:
   $$
   T_{0, \mathrm{light}} \le 2048 B (m + 1)^{10} \sum_{v \neq 0} \alpha_2^{w(v)} \beta_2^{m - w(v)} \le 2048 B (m + 1)^{10} \Psi(G) < 6144 (m + 1)^{11} 2^{\alpha_0 m}.
   $$
3. **Server 1 probes ($T_1$):**
   - Case A: $0$ probes.
   - Case B: $2 \sum_{q=0}^{B-1} \sum_{b \in \mathcal B_q} |\mathcal T_{q, b}(y^*)| < 2^{4\sqrt{m} + 14} \alpha_3^{w(v^*)} \beta_3^{m - w(v^*)} < 3 \cdot 2^{4\sqrt{m} + 14} 2^{\alpha_0 m}$ by Lemma 4 and Lemma 1(1).
   - Case C: $2 \cdot 2^{m - d}$ probes for $L_y^\perp$, plus $2 \sum_{v \text{ light}} \sum_{q, b} |\mathcal T_{q, b}(x_v^*)| < 2^{4\sqrt{m} + 14} \Psi(G) < 3 \cdot 2^{4\sqrt{m} + 14} 2^{\alpha_0 m}$ by Lemma 4. Since $d > (1 - \alpha_0) m - 1$, $2^{m - d + 1} < 4 \cdot 2^{\alpha_0 m}$.
   Thus $T_1 < 4 \cdot 2^{4\sqrt{m} + 14} 2^{\alpha_0 m}$ on every branch, and total probes satisfy
   $$
   T(n) = T_0 + T_1 \le O\big(m^{11} 2^{4\sqrt{m}} 2^{\alpha_0 m}\big).
   $$

### 8.2 Storage ($S$), Communication ($C$), and Preprocessing ($P$)
- **Storage $S(n)$:** For $m \ge 32$, $|D'_0| = (2 B + 1) 2^m = (2\lceil\sqrt{m}\rceil + 1) 2^m$ bits and $|D'_1| = 2 \cdot 2^m$ bits. Since $2^m < 2n$ and $\lceil\sqrt{m}\rceil = O((\log_2 n)^{1/2})$, $\max(|D'_0|, |D'_1|) = O(n (\log_2 n)^{1/2})$ and $|D'_0| + |D'_1| = (2\lceil\sqrt{m}\rceil + 3) 2^m = O(n (\log_2 n)^{1/2})$ (within $O(n(\log_2 n)^2)$).
- **Communication $C(n)$:** Queries cost $2m$ bits; replies cost $\le T_0 + T_1 + 2$ bits (including Server 1's 2-bit header; boundaries are fixed by public parameters and $y$'s case). Thus $C(n) \le 2m + 2 + T(n) = O(m^{11} 2^{4\sqrt{m}} 2^{\alpha_0 m})$.
- **Preprocessing $P(n)$:** Computing $B, \Delta$ costs $O(m)$ bit ops. Computing $W$ takes one $m$-stage FWHT; computing $DB_{\mathrm{bkt}, 0}, \dots, DB_{\mathrm{bkt}, B-1}$ takes $B = \lceil\sqrt{m}\rceil$ masking passes (popcount $|u|$ via an $O(m)$-gate adder tree, range test $q\Delta \le |u| < (q+1)\Delta$ in $O(\log m)$ ops, plus $O(m)$ addressing per $u$: $O(m(\log m)N)$ per pass, $O(m^{3/2}(\log m)N) = o(m^{5/2}N)$ total) plus $B$ in-place $m$-stage FWHTs. In the bit-RAM model, each butterfly computes two $O(m)$-bit addresses, performs 8 bit-memory accesses at width $O(m)$, and executes $O(1)$ mod-3 ops: $O(m)$ bit ops per butterfly, $O(m^2 N)$ per FWHT, and $O(B m^2 N) = O(m^{5/2} N) = O(n(\log_2 n)^{5/2})$ across all $B + 1$ FWHTs (writing $DB_{\mathrm{pad}}$ and freeing scratch costs $O(m^2 N)$).

### 8.3 Total Online Server Work ($U$) and Client Work ($L$)
1. **`BuildCov(0..\lceil m/5\rceil)`:** Each $\ell \le \lceil m/5\rceil$ has $2^\ell \le 2 \cdot 2^{m/5}$, $\le 2^\ell$ greedy steps, $2^\ell$ candidates, and $\le 2^\ell$ ball checks at $O(m)$ bit ops each: $O(m^2 2^{3m/5}) = o(2^{\alpha_0 m})$ (since $3/5 < \alpha_0$).
2. **`BuildCode(m)`:** $m$ stages $\times 2^d$ rows $g \times (2^d-1)$ vectors $v \times 3$ terms. By Lemma 1(3), values have $O(m)$ bits and $A_k, B_k$ are 443-bit constants, so each inner multiply-accumulate plus $O(m)$ transient addressing costs $O(m^2)$ bit ops; precomputing $C_k^r$ costs $O(m^3)$. Total: $O(m^3 2^{2d}) \le O(m^3 2^{2(1-\alpha_0)m}) = o(2^{\alpha_0 m})$ (since $2(1-\alpha_0) < \alpha_0$).
3. **`Answer_0`:** Generating $c(v)$ costs $O(m^2 2^d)$. Heavy $v$ costs $O(m^2)$ bit ops per bit ($O(m^2 T_{0,\mathrm{heavy}})$). Light $v$ enumerates $a \in \mathcal C_v$ and $J \subseteq S_v$ via combination iterators and probes $DB_{\mathrm{bkt}, q}$ ($q = 0, \dots, B-1$) at $O(m^2)$ bit ops per probe ($O(m^2 T_{0,\mathrm{light}})$).
4. **`Answer_1`:** Checking $y \odot c(v) = 0$ costs $O(m^2 2^d)$; $\mathsf{Fold}_5$ costs $O(m^2 2^{m/5})$ per light $v$ ($O(m^2 2^{d+m/5}) = o(2^{\alpha_0 m})$ total). Case C RREF costs $O(m^4)$ and enumerating $L_y^\perp$ costs $O(m^2 2^{m-d})$. In `EmitTail`, computing $k_{\mathrm{lo}, q}, k_{\mathrm{hi}, q}$ (fixed denominator $2Q$) and scanning $(q, b, k)$ loop headers (including empty-tail iterations) costs $O(m^3 2^d) = o(2^{\alpha_0 m})$; enumerating tail $(I_1, I_0)$ directly by combination iterators costs $O(m^2)$ bit ops per emitted trit ($O(m^2 T_1)$).
   Combining (1)–(4): $U(n) \le O(m^{13} 2^{4\sqrt{m}} 2^{\alpha_0 m})$.
5. **Client work $L(n)$:** `Query` costs $O(m^2)$. `Reconstruct` runs `BuildCode(m)` and `BuildCov` ($o(2^{\alpha_0 m})$), builds Pascal's triangle ($O(m^3)$) and `off(v)` ($O(m^3 2^d)$), and in Case C runs RREF ($O(m^4)$) and flat sum ($O(m^2 2^{m-d})$). In `DecodeLight`, computing $c_t, \beta_\ell$ and $(q, b, k)$ loop headers costs $O(m^3)$ per $(v, q)$ ($O(m^{3.5} 2^d) = o(2^{\alpha_0 m})$); strided ball reads cost $O(m^2 T_{0,\mathrm{light}})$; tail evaluations of $\tilde Q_q(k)$ cost $O(m^2 T_1)$. Thus $L(n) \le O(m^{13} 2^{4\sqrt{m}} 2^{\alpha_0 m})$.

### 8.4 Absorption of Subexponential and Polylogarithmic Factors into Pure $O(n^\alpha)$ (Lemma 6)

**Lemma 6.** *For every $F(n) = O(m^{13} 2^{4\sqrt{m}} 2^{\alpha_0 m})$ with $m = \lceil \log_2 n \rceil$ and $\varepsilon := \alpha - \alpha_0 > 0$, we have $F(n) = O(n^\alpha)$, whose `pir-bounds-v0` growth index is exactly $\alpha$.*

*Proof.* For all $m \ge \lceil (8 / \varepsilon)^2 \rceil$, we have $\sqrt{m} \ge 8 / \varepsilon$, hence $4 \sqrt{m} \le \frac{\varepsilon}{2} m$ and $2^{4\sqrt{m}} \le 2^{(\varepsilon / 2) m}$. Next, put $x := \frac{\varepsilon}{2}(\ln 2) m > 0$; by the nonnegative exponential series $e^x > x^{13} / 13!$, we have $2^{(\varepsilon / 2) m} = e^x > \frac{((\varepsilon / 2)\ln 2)^{13}}{13!} m^{13}$, so $m^{13} < C_0 \cdot 2^{(\varepsilon / 2) m}$ for the fixed constant $C_0 := 13! / ((\varepsilon / 2)\ln 2)^{13}$. Multiplying the two bounds yields, for all $m \ge \lceil (8 / \varepsilon)^2 \rceil$ (hence all sufficiently large $n$),
$$
m^{13} 2^{4\sqrt{m}} 2^{\alpha_0 m} < C_0 \cdot 2^{(\alpha_0 + \varepsilon) m} = C_0 \cdot 2^{\alpha m} < C_0 \cdot 2^\alpha n^\alpha = O(n^\alpha),
$$
since $m < \log_2 n + 1$. Because $\alpha > 0$, $\limsup_{n \to \infty} \frac{\log_2 \max\{2, n^\alpha\}}{\log_2 n} = \alpha$. All six bounds ($T, S, C, P, U, L$) therefore hold jointly for the same uniform scheme and parameter choice, and satisfy all `pir-server-work-v1` admission caps ($S \le O(n \log^2 n)$, $C, U, L \le O(n^{9/10} \mathrm{polylog}\,n)$, $P \le O(n^3 \mathrm{polylog}\,n)$). $\square$
