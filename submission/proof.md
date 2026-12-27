# Private retrieval with weighted differences of suffix interpolants

## 1. Result and conventions

Use the following exact constants.
$$
 \alpha=.77367676=\frac{19341919}{25000000},\quad
 A_*=.7736767595,\quad t=.17375095,\quad D_f=4.559669955.
$$
For every static $n$-bit database, $n\ge2$, and every index, we give a uniform two-server protocol with one query and reply per server. It recovers the bit on every random branch. Each noncolluding server's complete view has the same distribution at every index. The stateless client gets no hint. Simultaneously, in worst-case bit costs,
$$
 T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2).
$$
The constants can be very large. We make no constant-probe claim.

**Organization.** A graph projection gives the target plus corrections. We express each correction twice, once for each server. Section 2 supplies coordinates and a simultaneous counting lemma. Section 3 (hidden.md and rates.md) proves (8) assuming (H). Section 4 (root.md) gives the outer schedules, their common window satisfying (H), and identity (10). Sections 5–6 finish the two representations. Section 7 counts their products. Section 8 certifies the constants and §9 accounts for all work.

**Contribution.** The paired labels and the tail have different counting constraints. We partition the Walsh frequencies by the two weights and telescope the products of consecutive interpolation differences under a single weighted degree bound. Each block can then use its own radius, tilt and velocity. A frequency requires correction only when the weighted sum of its two stabilization degrees exceeds that bound. The dictionaries are shared across all thresholds. This separates the two suffix prices while allowing cancellation between the bucket representations. For the hidden coordinates one choice of early quartets and a clipped count of late pairs suffice. Their prices use separate estimates for the two possible retention branches.

FLYING-SNUFALUF used OpenAI Codex assistance in the research, implementation, checks and writing. Our sorted-pair construction ad2522ce-535d-4456-b87f-36e8e103b51a builds on earlier contributions including carni-ships' ee2eeb86 and 9b6fd716. Their 9353f5db varies a public capacity by band. Our unscored daab119a, 40f960bd and a8a18df2 developed the pivot permutation, two site windows and a common input for four outputs. The present proof includes every construction and estimate it uses. Henzinger and Ragavan (EUROCRYPT 2026) use finite differences. The present construction uses dictionaries of Walsh projections.

Indices are binary vectors, identified with sets. Addition, dot products and matrices on indices use $\mathbb F_2$. Write $|x|$ for weight, use binary logs unless marked $\ln$, and put $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity. All decimals are exact. Fix
$$
 K=10^{20},\quad Q_0=2^{50},\quad Q_{\rm ph}=2^{160},
 \quad z_*=1-A_*,\quad f=.41503749.
$$
Use lexicographic order with first optimizer at ties, longer blocks first and independent fair bits except for specified sharing. A slot is a position in an ordered schedule.

**Fallback.** Before drawing coins test all required dimensions, capacities, ranks, load bounds, coverage and embedding counts. Discard labels where indicated. Empty class schedules disable only the respective windows. For private or draw-dependent choices in §§3–4 test the public sufficient bounds, valid for all allowed draws and anchors. On failure, including nonpositive required $d,h,d',\ell$, both servers store all $n$ bits in two-bit cells and return all cells in order. The client takes its bit. The decision depends only on length. We prove eventual success of the tests.

**Linear reads.** Store elements of $\mathbb F_3$ in two bits, initially encoding bits by 0 and 1. Write $e_x$ for the row returning entry $x$. A list gives ordered addresses of dictionary rows. Only the client knows the coefficients. We charge repeats and zero coefficients. A private split is an exact sum of two combinations, one per server, with each ordered list separately independent of the target in law. Tensor products use Cartesian dictionaries, lists and coefficients. Row identities hold on arbitrary arrays by linearity.

On $b$ bits let $\chi_\beta(x)=(-1)^{\beta\cdot x}$. Pairing gives $e_x=2^{-b}\sum_\beta\chi_\beta(x)\chi_\beta$ in $\mathbb F_3$. For a pivot $a$, suffix $s$ of length $N$ and binary matrix $A$ from pivot to suffix, read Walsh rows $(A^\top\beta,\beta)$ for all $\beta$. With coefficients $2^{-N}\chi_\beta(s+Aa)$ this gives
$$
              \sum_q e_{(q,s+A(q+a))}.                                  \tag{1}
$$
Only $A$ determines the list. Dummies may set all coefficients to zero.

**Paths.** Adjoin endpoints $(e_x,0),(0,e_x)$ to independent private splits $A_j+B_j=e_x$. Use full raw lists for the nonzero endpoints. Then
$J_j=A_j-A_{j+1}=B_{j+1}-B_j$
sums over $j$ to $e_x$. Either side represents each difference by concatenation. Deterministic repetition preserves the joint marginal law. We may publicly filter the first raw operand when the true term is retained or its coefficient vanishes. Activity affects only coefficients.

## 2. Common coordinates and a load bound

### 2.1. A pivot with surplus columns

For the root pivot of length $2d$, and locally with primes in §3, set
$$
 \tau=\lceil d^{2/3}\rceil,\quad r_0=(2\tau+1)\lceil\log(2d+1)\rceil,\qquad
 h_0=d+\tau+r_0,\quad h=h_0+\lceil\sqrt d\rceil,\quad D=2d-h.
$$
Use integer comparisons for ceilings. The slab $\big||a|-d\big|\le\tau$ contains fraction $1-o(1)$ of the cube by Chebyshev with variance $d/2$. Section 4 screens the root further.

For §3, form a rank-$h_0$ matrix $T_a^0$ for each slab anchor. Take coordinate rows on its ones and $r_0$ parity rows zero there. On the remaining positions make the parity submatrix start with $I_{r_0}$. Choose subsequent columns outside sums of at most $2\tau-1$ earlier columns. Fewer than $(2d+1)^{2\tau}<2^{r_0}$ sums are forbidden, enumerable in $2^{o(d)}$ work. A dependency of size at most $2\tau$ contradicts the choice of its last column. Complete to rank $h_0$ by coordinate rows.

Complete a $2d$ by $h$ matrix $R$ with uniform columns after a prefix of length $j$. Its probability of rank failure is one for a dependent prefix and otherwise
$1-\prod_{i=j}^{h-1}(1-2^{i-2d})$ by counting outside spans. For a rank-$s$ check $T$ with prefix image rank $r$, the expected number of nonzero left-kernel vectors of $TR$ is $(2^{s-r}-1)2^{j-h}$ since every survivor must vanish on every new column. The initial bounds are $2^{h-2d}$ and $2^{s-h}$. These fractions have polynomial bit length.

On success extend $T_a^0$ by coordinate rows to $T_a$ with $T_aR$ invertible, using the row span of $R$. The fiber $\mathcal G_a=\{p:T_a(p+a)=0\}$ consists of supersets of $a$. A second slab word could add at most $2\tau$ ones, excluded by parity. Complete $R$ to a basis $[Z\mid R]$.

### 2.2. Simultaneous loads

Consider at most $b$ column steps. Each table has binary arguments $(x,z)$ of total dimension at most $b$ and starts with a zero-one load $L$. Each step leaves a table unchanged or makes
$$
 L^+(x,z)=L(x,z)+L(x+v,z+s)
$$
where $s$ is fixed by the step and past choices, and a uniform trial gives uniform $v$ in the first space. Trials for different tables can be correlated. We use at most $2^{2b}(b+1)^8$ pairs (table, $z$). We will achieve at every point
$$
 L_{\rm end}(x,z)\le S(b)\max(1,\mathbb E_x L_{\rm end}(x,z)),
 \qquad S(b)=2^{32q},\quad q=\max(2,\lceil\sqrt b\rceil).
$$

For one table at $z$ write $m_i=\mathbb E_x L^i$, $\lambda=m_1$, $F(a)=1+2^q a$, and $D=m_q/(\lambda F(\lambda)^{q-1})$, zero at $\lambda=0$. Use primes for $z+s$, and $M=\max(1,D,D')$. Hölder interpolation gives $m_i\le\lambda M^{(i-1)/(q-1)}F(\lambda)^{i-1}$ for $1\le i\le q$. The new mean $\lambda+\lambda'$ is deterministic. Averaged over $x,v$, the two first arguments are independent. Hence the mixed terms in the new $q$th moment total at most
$(2^q-2)M\lambda\lambda'F(\lambda+\lambda')^{q-2}$.
The pure terms cost at most $M[\lambda F(\lambda)^{q-1}+\lambda'F(\lambda')^{q-1}]$. Factoring gives
$$
 F(\lambda+\lambda')^{q-1}-F(\lambda)^{q-1}\ge2^q\lambda' F(\lambda+\lambda')^{q-2},
$$
so $\mathbb E D^+\le M$.

Sum $2+\lceil D\rceil$ over the pairs, obtaining $S_j$ after $j$ steps. Since $3+M\le4+D+D'$, averaging gives $\mathbb E S_{j+1}\le2S_j$. Minimize $S_j/(2^j S_0)$ plus the conditional expectation of any specified nonnegative price of initial mean at most one, omitting empty summands. The sum stays at most two. If independent columns in dimension $D$ are required, use no added price and minimize outside the earlier span. The cumulative penalty is at most $\prod_{i=1}^D(1-2^{-i})^{-1}\le32/9$ by keeping the first two factors and using $1-\sum_{i\ge3}2^{-i}$ for the remaining product before inversion.

Thus $S_{\rm end}\le8\cdot 2^b S_0$ with $S_0\le3\cdot 2^{2b}(b+1)^8$. At final mean $\mu$ this gives
$$
 L(x,z)^q\le2^b\,8\cdot2^b S_0\,\mu F(\mu)^{q-1}.
$$
Taking logs with $b\le q^2$ and $\log(b+1)\le b$ gives the claim, including repeated columns by counting representations. Loads use $O(b+1)$ bits. Compute each rational ratio and ceiling separately in polynomial bit work per table entry. The rounded sum avoids a common denominator across exponentially many ratios.

**Bucket rule.** For subsets $\mathcal S$ of a $D$-bit cube with widths $0\le k\le D$, require at positive widths
$$
                       2^k|\mathcal S|\le2^D.                              \tag{2}
$$
Use their indicators with trivial second space. Choose one ordered basis by the independent-column rule, doubling each table on the first $k$ columns only. Its final mean is at most one. Thus fixing the other coordinates leaves at most $S(b)$ members. Width zero works directly. For mapped sets use the distinct images.

### 2.3. A graph in this basis

Consider an array with $2d$ pivot and $N$ suffix bits, supported on retained pivot labels, and target $(a,s)$ with $a$ retained. Write $a=Za_0+Ra_1$, $M_a=(T_aR)^{-1}T_a Z$ and $c=M_a a_0+a_1$. Draw independent uniform $y,E,D_0$ of dimensions $N,N\times D,N\times h$. For public $G$ of size $N\times h$ set
$$
 r=s+y+Ea_0,\quad \Delta=D_0+\operatorname{diag}(y)G,\qquad A=[E+\Delta M_a\mid\Delta].
$$
Apply (1) at $((a_0,a_1),s)$ in this basis. At pivot $Zq_0+Rq_1$ with tag $u=q_1+M_a q_0+c$ the suffix equals
$$
 X+y\mathbf1_S,\qquad X=r+Eq_0+D_0u,\quad S=\{i:(Gu)_i=0\}.                   \tag{3}
$$
The reference $p=Zq_0+R(q_1+u)$ satisfies $T_a(p+a)=0$. Thus at tag zero only the target contributes. Subtract the nonzero tags to recover it.

## 3. Hidden coordinate split

The proof of this section is in hidden.md and rates.md. Given the supported hidden coordinate $\zeta$ of length $h$ in §4, use a public price $\widehat D$ and a four-symbol pattern available only on side 2. Under the stated slab and window conditions the split of $e_\zeta$ has worst-case list rates, in log size per $h$,
$$
   (1-w,B(w)),\quad B(w)=C_*+\widehat D w,\quad C_*=.087463                 \tag{8}
$$
for every required $0<w\le.195$, up to $o(1)$. Here $4<\widehat D<4.60$, $B(.195)<1$, with one price for the slot. Section 3.4 supplies the padding and dummy laws.

For a start $e_0\in[0,.194]$ on the $1/K$ grid divide $[e_0,.195]$ into $K$ equal steps. Place independent splits at all positive points including a positive start. Use the path of §1. Each neighboring difference fits its left rates plus $10/K$ in both components by concatenation. Use the start rates also for the first actual split operands if $e_0=0$. We charge the initial raw operand separately. The final pair fits $(.805,1)$. Positive points are at least $.195/K$ and layouts range over boundedly many choices at each length. Each path uses $O(2^h)$ stored cells per side.

## 4. Root projection with private sorted pairs

Section 4 in root.md constructs the embedding, fixed coordinates, paired orders and schedules with profile bound (P). The answer is one side-2 graph minus the corrections (10). In a paired correction side 1 has the affine shift $X(q)$, and side 2 has $Y$ supported on the shared set $S$. The class fixes $k,\widehat D$ and the two profile counts. The predictor pattern is used only on side 2.

## 5. Two weighted blocks of suffix coordinates

The suffix target is $e_{w+Y}$ on $N$ bits. Side 1 has $w$ and side 2 has $Y$ supported on $S$. Both schedules know $S$ in the **original label order** of $G_c$. Fix blocks of lengths $b_1=2d$, $b_2=N-2d$, in this order. Write $S_i^\circ$ for the part of $S$ in block $i$ and $\sigma_i=|S_i^\circ|$. By §4.3 the common profile fields give
$$
 \sigma_1=2d-M-W_o=2N_0+N_2+N_3,\qquad \sigma_2=l_t.
$$
These are fixed at a paired slot even though its two schedules use different orders. Subscripts $i=1,2$ in this section refer to blocks. Use the rational constants
$$
 (\lambda_1,\eta_1,v_1)=(.46745585,.21001250,2.67632799),\qquad
 (\lambda_2,\eta_2,v_2)=(.46751471,.21075960,2.67724197).
$$
The $v_i$ price degrees and shifts. The common $t$ of §1 is used only in the bounds.

### 5.1. Centers and dictionaries

For block $i$ split $S_i^\circ$ in label order into 16 nearly equal parts. On each length $l$ greedily cover the cube by balls of radius $\lfloor\lambda_i l\rfloor$, always covering the most new words. For volume $V$ the average ball covers fraction $V/2^l$ of the remaining words. Iterating gives $O((l+1)2^l/V)$ centers. The binomial bound from §3.1 at $\lfloor\lambda_i l\rfloor$ gives $V\ge 2^{lH(\lambda_i)}/\operatorname{poly}(l+1)$ by bounded derivative near the fixed positive radius fraction, enlarging the constant for small lengths. Use the empty word on length zero. The product code $\mathcal C_i$ has radius at most $\lfloor\lambda_i\sigma_i\rfloor$ and size at most $\operatorname{poly}(N+1)2^{\sigma_i(1-H(\lambda_i))}$. Brute-force construction and tabulating nearest centers for all part lengths cost $2^{3\lceil N/16\rceil}\operatorname{poly}(N+1)$. Extend centers by zeros off $S_i^\circ$. Side 2 chooses a nearest center part by part to obtain $c_i$ for $Y_i$. Put
$$
 c=(c_1,c_2),\quad D_i=Y_i+c_i,\quad a_i=|D_i|\le\lfloor\lambda_i\sigma_i\rfloor .
$$

Partition the integer weights $0,\ldots,b_i$ from zero into intervals of width $\max(1,\lceil b_i/K\rceil)$, truncating the last. Write $\mathcal I_i$ for this ordered partition, of size at most $K+1$. A frequency $\beta=(\beta_1,\beta_2)$ belongs to the unique pair $I=(I_1,I_2)$ containing its weights $u_i=|\beta_i|$. Store on side 1 all
$$
 T_I(z)=2^{-N}\sum_{\beta:\,u_i\in I_i\ (i=1,2)}\chi_\beta(z)\chi_\beta
 \qquad(z\in\mathbb F_2^N).
$$
Store on side 2 all Walsh rows $\chi_\beta$. With zero-based lexicographic ranks, the suffix cell indices are $\operatorname{rank}(I)2^N+\operatorname{rank}(z)$ and $\operatorname{rank}(\beta)$ respectively. These dictionaries depend only on the lengths and the mesh. For $b_i=0$ the sole interval is $\{0\}$ and all words in that factor are empty.

### 5.2. Interpolation and shifts

Fix $I$ and let $u_i^0=\min I_i$. For $0\le k\le b_i$ set
$$
 L_{i,k}=\left\lfloor\frac{a_i+\eta_i(2u_i^0-b_i)-k}{2}\right\rfloor,
 \qquad L_{i,b_i}=0\quad\text{by override}.
$$
With $x_i=|\beta_i\cap D_i|$ and $L=L_{i,k}$ put
$$
 p_{i,k}(x_i)=(-1)^L\sum_{r=0}^k(-2)^r\binom{x_i-L}{r},
 \qquad p_{i,-1}=0,\qquad \Delta_{i,k}=p_{i,k}-p_{i,k-1}.
$$
All generalized binomials are taken over the integers before reduction in $\mathbb F_3$, using $\binom{-q}{r}=(-1)^r\binom{q+r-1}{r}$ for $q>0$. By the binomial theorem $p_{i,k}(x_i)=(-1)^{x_i}$ on $[L,L+k]$, hence everywhere feasible at $k=b_i$. This includes $b_i=0$, with $p_{i,0}=1$.

For threshold $\theta$ let
$$
 \mathcal K(\theta)=\{(k_1,k_2):0\le k_i\le b_i,\ k_i\text{ integral},\ v_1k_1+v_2k_2\le\theta\}.
$$
Use the finite menu $-1$ and all $v_1k_1+v_2k_2$ on this rectangle, in increasing order without duplicates. Our frequency multipliers are
$$
 P_\beta=\chi_\beta(c)\sum_{k\in\mathcal K(\theta)}
       \Delta_{1,k_1}(x_1)\Delta_{2,k_2}(x_2),\qquad
 E_\beta=\chi_\beta(Y)-P_\beta .
$$
Both are independent of $w$.

**First list.** For every $I$, every $c'\in\mathcal C_1\times\mathcal C_2$ and all $e_i\subseteq S_i^\circ$ with $(|e_1|,|e_2|)\in\mathcal K(\theta)$ list $T_I(w+c'+e)$, $e=(e_1,e_2)$. Each tuple is listed once, charging repeated addresses. To specify coefficients, for $0\le l\le\min(k,a_i)$ put
$$
 A_{i,k}(l)=(-1)^{L_{i,k}+l}
 \sum_{r=l}^k(-2)^r\sum_{j=l}^r
 \binom{-L_{i,k}}{r-j}2^{-j}\binom{a_i-l}{j-l},
$$
zero for other $l$ and for $k=-1$. For $c'=c$ and $e_i\subseteq D_i$ on both blocks take coefficient
$$
 \sum_{k\in\mathcal K(\theta)}
 \prod_{i=1}^2\big[A_{i,k_i}(|e_i|)-A_{i,k_i-1}(|e_i|)\big].
$$
Use zero elsewhere. Indeed comparing coefficients of the formal series $(1+z)^{-L}(1+z)^x$ gives
$\binom{x-L}r=\sum_{j=0}^r\binom{-L}{r-j}\binom xj$.
Expanding the intersection indicators by $(1-\chi_{\beta_i}(\{t'\}))/2$ on each site $t'$ gives
$$
 \binom{x_i}j=2^{-j}\sum_{e_i\subseteq D_i,\ |e_i|\le j}
 (-1)^{|e_i|}\binom{a_i-|e_i|}{j-|e_i|}\chi_{\beta_i}(e_i).
$$
These identities give $A_{i,k}(l)$ as the shift coefficients of $p_{i,k}$. Every shift used by a product at $k$ has $|e_i|\le k_i$ and is therefore listed. Thus the coefficient of $\chi_\beta$ supplied by side 1 is $2^{-N}\chi_\beta(w)P_\beta$.

**Second list.** At each frequency let $r_i$ be the least integer in $[0,b_i]$ such that every $p_{i,k}(x_i)$ for $r_i\le k\le b_i$ equals $(-1)^{x_i}$ in $\mathbb F_3$. This exists by the override. For $k>r_i$ we have $\Delta_{i,k}(x_i)=0$. If $v_1r_1+v_2r_2\le\theta$, the retained products include the whole rectangle $0\le k_i\le r_i$. All other products vanish and the rectangle telescopes to $(-1)^{x_1+x_2}$. Hence $P_\beta=\chi_\beta(Y)$. List just the Walsh rows satisfying
$$
                    v_1r_1+v_2r_2>\theta ,
$$
with coefficients $2^{-N}\chi_\beta(w)E_\beta$, allowing zero coefficients. In particular at $-1$ the first list is empty and all frequencies are listed on side 2. At $\theta_{\max}=v_1 b_1+v_2 b_2$ the second list is empty. Together the lists give $e_{w+Y}$ by Walsh inversion. Their respective address rules use only $(S,w)$ and $(S,Y)$ besides the shared parameters. Only the client uses the coefficients.

### 5.3. Exact counts and bounds

For $\sigma=(\sigma_1,\sigma_2)$ the exact first length and an upper bound on the second length are
$$
 \begin{aligned}
 R_\sigma(\theta)
   &=\left(\prod_i|\mathcal I_i||\mathcal C_i|\right)
      \sum_{k\in\mathcal K(\theta)}\prod_i\binom{\sigma_i}{k_i},\\
 F_\sigma(\theta)
   &=\max_{0\le a_i\le\lfloor\lambda_i\sigma_i\rfloor}
      \sum_{u_1,x_1,u_2,x_2}
      \mathbf1_{\{v_1r_1+v_2r_2>\theta\}}
      \prod_i\binom{a_i}{x_i}\binom{b_i-a_i}{u_i-x_i}.
 \end{aligned}
$$
All indices are integral, with $0\le u_i,x_i\le b_i$ and infeasible binomials zero. For the actual $a_i$ the inner sum is exact. Indeed $r_i$ depends only on $a_i,u_i,x_i$ and fixed parameters. Find it by adding one to the last incorrect degree, using $-1$ when all degrees are correct. An isolated earlier agreement need not persist. After constructing covers, even recomputing all interpolants per tuple takes $O((N+1)^{12})$ binomial evaluations across both counts. There are at most $(N+1)^6$ tuples of $a_i,u_i,x_i$, at most $(N+1)^2$ support size pairs and $(N+1)^2+1$ thresholds, and $O((N+1)^2)$ binomials for all degrees at a tuple. The integer binomials have $O(N+1)$ bits by the negative-index identity and the binomial theorem. The resulting counts and exact comparisons also use polynomially many bits. These computations require no scan of the suffix cube.

For actual enumeration use feasible size pairs on side 1. On side 2 take positive summands at the actual $a_i$ and enumerate subsets of $D_i$ and its complement of sizes $x_i,u_i-x_i$ in each block. This takes polynomial initialization per list and polynomial work per address, including coefficients, by lexicographic subset generation. Center products for side 1 are iterated only when a shift size pair exists.

For the analysis define
$$
 \begin{aligned}
 M_{i,0}&=2^{v_i\eta_i}+2^{-v_i\eta_i},&
 M_{i,1}&=2^{v_i(1-\eta_i)}+2^{-v_i(1-\eta_i)},\\
 V_i&=1-H(\lambda_i)+\log(1+2^{-tv_i}),&
 B_i&=\lambda_i\log(M_{i,1}/M_{i,0}),\qquad
 \epsilon_K=\frac2K\sum_i v_i\eta_i b_i .
 \end{aligned}
$$
Up to polynomial factors, uniformly for the whole menu,
$$
 R_\sigma(\theta)\le 2^{\sum_i\sigma_i V_i+t\theta},\qquad
 F_\sigma(\theta)\le 2^{\sum_i(b_i\log M_{i,0}+\sigma_iB_i)-\theta+\epsilon_K}.
 \tag{11}
$$
For the first bound price each retained pair by $2^{t(\theta-\sum_i v_i k_i)}\ge1$ and sum over all subsets.

For the second put $Z_i=2x_i-a_i-\eta_i(2u_i-b_i)$, and define $Z_i^0$ with $u_i^0$ in place of $u_i$. If $|Z_i^0|\le k<b_i$, then $x_i$ is in the interval before flooring its two endpoints. Since $x_i$ is integral, flooring both still contains it. Thus
$$
 r_i\le\min(b_i,\lceil|Z_i^0|\rceil)\le |Z_i|+1+2\eta_i b_i/K,
$$
using $u_i-u_i^0\le b_i/K$. A listed frequency satisfies $\sum_i v_i|Z_i|>\theta-\epsilon_K-v_1-v_2$. Bound $2^{\sum_i v_i|Z_i|}$ by the sum of $2^{\sum_i\pm v_i Z_i}$ over four sign choices. In each block the signed sum over frequencies factors over sites. Each site in $D_i$ contributes $M_{i,1}$ and each other site $M_{i,0}$, for either sign. Consequently the second count is bounded by
$$
 4\cdot 2^{v_1+v_2+\epsilon_K-\theta}
 \prod_i M_{i,1}^{a_i} M_{i,0}^{b_i-a_i}.
$$
Since $M_{i,1}\ge M_{i,0}\ge2$, taking the stated maximum gives (11). This deterministic counting argument covers empty blocks and both endpoints.

## 6. Private lookup of bucket and suffix

### 6.1. A common prefix family

For $k$ bucket bits put $r'=\lfloor fk\rfloor,\ \nu=r'/h$. Choose $k\times r'$ matrices $P,H_0$ with first $j$ columns $P_j,H_j$. Count in $Z_0$ the nonzero $v'$ with no row satisfying $(Pv')_i=0,\ (H_0v')_i=1$. Set
$$
 W_j=\sum_{0\ne v'\in\mathbb F_2^j}2^{k-|P_jv'|}.
$$
For independent fair rows the expectations are $(2^{r'}-1)(3/4)^k$ and $(2^j-1)(3/2)^k$ respectively. The first tends to zero at all positive widths since $k\ge\lceil h/K\rceil$ there and $f<\log(4/3)$. Minimize the conditional mean of
$$
 Z_0+\sum_{j=1}^{r'}\frac{W_j}{2(r'+1)2^j(3/2)^k}
$$
one row pair at a time. This starts below one eventually. Enumerating row choices and vectors with independent contributions of remaining rows costs $2^{3r'}\operatorname{poly}(h)$ exact work. Thus $W_j\le2(r'+1)2^j(3/2)^k$ and $Z_0=0$. Consequently $L=H_0+\operatorname{diag}(y')P$ has full column rank for every $k$-bit $y'$ since each nonzero input has a row immune to the mask. This also holds for its prefixes $L_j$.

### 6.2. Two representations at each frequency

For a slot of (10) independently draw a uniform $k$-bit $y'$ and a uniform $N\times r'$ matrix $B$. Here $B,C$ are local matrices indexed by their column prefixes. Side 1 uses $(i',B)$ with $i'=g+y'$. Side 2 uses $(y',C)$ with $C=B+E_0L$. With the same prefix convention, including empty blocks, define
$$
 F_{j,\beta}=\sum_{v'\in\mathbb F_2^j}
  \chi_\beta(X(g+L_jv')+B_jv')e_{g+L_jv'}.
$$
The top $F_{r',\beta}$ and the differences $F_{j-1,\beta}-F_{j,\beta}$ for $1\le j\le r'$ sum to $F_{0,\beta}=\chi_\beta(X(g))e_g$. At $k=0$ use just the top with empty bucket.

On side 1 list pairs $(q,w)$ for $\chi_\beta(w)e_q$. For the top at zero input list $(q,X(q))$ for all $q$ and take only $q=g$. For each nonzero top input, or each input ending in 1 for a difference, list
$$
 q=i'+H_jv'+b',\quad \operatorname{supp}b'\subseteq\{i:(P_jv')_i=0\},\qquad w=X(q)+B_jv'.
$$
Here $j=r'$ on top. Use the restriction of $y'$ to those zero sites for $b'$, yielding $q=g+L_jv'$. Set other coefficients to zero. The difference takes negative sign since inputs ending in zero cancel. The shifted sublist length is at most $W_j$.

On side 2 use $X(g+L_jv')+B_jv'=X(g)+C_jv'$. Invert in the bucket and sum over $v'$ to obtain
$$
 F_{j,\beta}=2^{j-k}\chi_\beta(X(g))
   \sum_{\omega:L_j^\top\omega=C_j^\top\beta}\chi_\omega(g)\chi_\omega.
$$
Full rank gives $2^{k-j}$ solutions enumerable by elimination. Use both lists on a difference at length $3\cdot2^{k-j}$.

### 6.3. Product identity and privacy

For each bucket piece use a fresh path of §3 for $e_\zeta$. For each path difference $J'$ use a suffix threshold as in §7. On side 1 take products of its first representation, the listed raw bucket rows and the first list of §5 at each corresponding $w$. At frequency $\beta$ this supplies the bucket piece tensored with $J'$ and the suffix Walsh row, multiplied by $2^{-N}P_\beta$ since $P_\beta$ is independent of $w$. On side 2 use the second representation of $J'$, the corresponding bucket Walsh lists and suffix Walsh row at each exceptional $\beta$, with multiplier $2^{-N}E_\beta$. Thus the multiplier becomes $2^{-N}\chi_\beta(Y)$. Summing over the path differences, bucket pieces and frequencies gives (10). Use the outer minus sign of §4.4 on true corrections and zero coefficients on dummies.

Each side processes every slot of its schedule. Given all root data and the target, each of $(i',B)$ and $(y',C)$ separately is uniform, the latter since $B$ masks the translation even given $y'$. This proves the joint laws of all prefixes. These draws are fresh across slots. The hidden paths have fixed one-side laws even conditional on their parent data. Thus §4's one-side laws extend to the two complete address lists, once we check below that all filters and thresholds are local or public. Only the client assigns coefficients, signs and activity.

## 7. Counting the two lists together

### 7.1. Initial raw length

Use the fields $W_o,p_O,M,S_j$ of §4. Let
$$
 C_d=\binom M{S_1+S_2}\binom{d-M}{S_0+S_3}
 \sum_{|k'-d/2|\le2\tau}
 \binom{W_o}{(k'+W_o-p_O)/2}\binom{d-W_o}{k'-(k'+W_o-p_O)/2}.
$$
Use zero for infeasible or noninteger indices. This is an upper bound on the number of physical words needed on the first list at a fixed displacement and given counts. For the exterior $O$, $k'$ is the physical weight there and the first lower index is the size of the intersection with the displacement. For the special region, specify the positions of zeros of the reference $K'+\delta$ separately for each displacement bit. On special reference zeros the anchor is zero, so this displacement equals the second endpoint of the ordered pair. There is no need to know which further positions are anchor zeros.

Omit classes with $C_d=0$ from both schedules. Start the top piece at
$$
 e=\min\left(.194,\ \frac1K\left\lfloor
 K\frac{2d-\lceil\log C_d\rceil}{h}\right\rfloor\right).
$$
In the unshifted initial top raw operand on side 1 apply exactly these tests on the listed physical word.
$$
 \begin{aligned}
 &\big||K'|-d\big|\le\tau,\qquad \big||K'_J|-d/2\big|\le\tau,\qquad
 \big||K'_O|-d/2\big|\le2\tau,\qquad |K'_O+\delta_O|=p_O,\\
 &\#\{i\in J:\delta_i=0,\ K'_i=\delta_i\}=S_0+S_3,\qquad
 \#\{i\in J:\delta_i=1,\ K'_i=\delta_i\}=S_1+S_2.
 \end{aligned}\tag{12}
$$
The candidate, tag, class and side-1 occurrence give all these tests. Recover $K'$ by §4.1 from the listed prefix, bucket index and hidden word. The tests keep the required entry on each active slot. This coordinate map is bijective, so at most $C_d\le2^{D+(1-e)h}$ entries occur before slot factors. Only this initial operand uses (12).

### 7.2. Synchronizing just the required terms

Temporarily use $j$ as in §6 for a bucket difference, separate from the counts in §4. Put
$$
 \Delta_j=\nu-j/h,\qquad d_j=\max(0,e-\Delta_j),\qquad
 \widehat d_j=\min(e,\lceil K d_j\rceil/K)
$$
and start its path at $\widehat d_j$. Call $j$ synchronized if $\Delta_j\le e$. For each class, tag and pair of support sizes use the **same suffix threshold** for the first hidden difference of the top and the first hidden difference of every synchronized $j$. All other thresholds may be chosen separately.

Each such first hidden difference is represented on side 1 by $e_\zeta-A$ for its own first private split operand $A$. Consider only the $e_\zeta$ terms before (12). At fixed frequency the common threshold, both cover choices and both interval rules give a common multiplier $P_\beta$ from §5. Up to the overall sign the contribution is
$$
 2^{-N}P_\beta e_\zeta\otimes
 \left(F_{r',\beta}+\sum_{j\ {\rm synchronized}}(F_{j-1,\beta}-F_{j,\beta})\right)\otimes\chi_\beta .
$$
Each nonzero top vector with last one at a synchronized $j$ is cancelled by the negative term of that difference. They use identical $q,w$ because the lift matrices use common prefixes. Delete these shifted raw sublists from the top and the initial raw operands of exactly those bucket differences. Leave all $-A$ terms and second-side representations unchanged. The two lists of shifts use the same rule, including the endpoints of §5. No equality between independent hidden splits is needed. Keep both occurrences for unsynchronized indices with their own thresholds. Apply (12) only to the remaining unshifted top raw part. The deleted blocks are identified by public sublist positions and the filter is local. These operations on the client preserve the privacy argument of §6.3 and are exact also for dummy slots.

### 7.3. List rates

At fixed $u$ strip off $2^D$. A piece is a choice of class, bucket piece and hidden path difference. Rates in this paragraph are before a common addition of $20/K$ in each component and allow $o(h)$ in log size. For an ordinary hidden pair $(a,b')=(1-w,B(w))$ or final $(0.805,1)$ use
$$
 (a,b'-\nu)\text{ on top},\qquad (a-\Delta_j,b'+\Delta_j-\nu)\text{ on bucket difference }j.
$$
Indeed there are $2^{D-k}$ buckets. The first lift costs $2^k+W_{r'}\le2^{k+o(h)}$ on top and $W_j\le2^{k-\Delta_j h+o(h)}$ on a difference. The second representation uses $2^{k-r'}$ and $3\cdot2^{k-j}$ rows per frequency respectively. These follow from §6 and $f<\log(4/3)$. An unsynchronized difference starts at zero and its own first raw operand fits its ordinary first rate. The shifted top sublist left at an unsynchronized ending $j$ has at most $W_j$ pairs, so its initial raw rate is at most $1-\Delta_j<1-e$. Sum over at most $h$ endings. The unshifted part fits by §7.1.

For the first top piece and all synchronized first pieces use the single pair $(1-e,B(e)-\nu)$. This covers the first actual splits on synchronized differences because
$$
 1-d_j-\Delta_j=1-e,\qquad B(d_j)+\Delta_j\le B(e)
$$
by slope at least 1. There is no additional raw operand on such differences. Raising the start by at most $1/K$ costs at most $6/K$ beyond §3's allowance. This componentwise domination permits the common threshold.

For an ordinary difference with grid point $w\ge\widehat d_j$, put $w'=\max(e,w)$, so $w'-w\le\Delta_j$. Then
$$
 1-w-\Delta_j+t(B(w)+\Delta_j-\nu)
 \le 1-w'+t(B(w')-\nu)+(1-t)(w'-w-\Delta_j)
 \le 1-w'+t(B(w')-\nu).
$$
For the final pair the excess over the top weighted sum is $-(1-t)\Delta_j\le0$. We have $0<1-t\widehat D<1$ by §§1 and 4.4. Since the hidden rate is affine, for all ordinary and synchronized non-final pieces the first rate plus $t$ times the second is at most
$$
 1+t(C_*-\nu)-(1-t\widehat D)e.
$$
Final pieces use at most $0.805+t(1-\nu)$. Individual adjusted rates may be negative since a common factor has been removed.

### 7.4. Choosing the threshold for unequal tag counts

Use the two profile probabilities $p'_1,p'_2$ of §4.3. Both representations use the same support sizes $\sigma$ by §5. Let $(a_\xi,b_\xi)$ be the rates assigned to a piece including both $20/K$ additions. Use the first minimizer in the menu of §5 of the exact dyadic
$$
 2^{\lceil h a_\xi\rceil}p'_1 R_\sigma(\theta)
 +2^{\lceil h b_\xi\rceil}p'_2 F_\sigma(\theta). \tag{13}
$$
Only class counts, rates and support sizes enter this decision. Synchronized pieces therefore use the same threshold. Every term in (13) is computable with polynomial-bit rational arithmetic, using the precomputed cover sizes. The bound by $F_\sigma$ avoids dependence on the actual discrepancies.

By (P) applied separately on each side, for fixed class counts, profile pair and piece, both lists together cost at most $2^{D+h+o(h)}$ times (13). Each side pays for every tag consistent with its own profile on that side's admissible candidates, guessing the other counts. The prefix, bucket and slot counts are included. Neither side has to identify the common tags. There are polynomially many profiles, tables, candidates and pieces at the fixed grids and $2^{d/b}=2^{o(h)}$ first occurrence combinations.

Put
$$
 A=h a_\xi+\log p'_1+\sum_i \sigma_i V_i,\qquad
 B=h b_\xi+\log p'_2+\sum_i(b_i\log M_{i,0}+\sigma_i B_i)+\epsilon_K .
$$
By (11) the log bounds on the two terms of (13) are $A+t\theta$ and $B-\theta$ up to $O(\log(m+1))$. They meet at $\theta_0=(B-A)/(1+t)$ with value $(A+tB)/(1+t)$. For $0\le\theta_0\le\theta_{\max}$ take the largest menu value at most $\theta_0$. The gap is at most $\max_i v_i$, since a path increasing one degree at a time from $(0,0)$ to $(b_1,b_2)$ supplies such a mesh. If $\theta_0<0$ take $-1$, losing the first term, with second bound at most $B+1$. If $\theta_0>\theta_{\max}$ take $\theta_{\max}$, losing the second term, with first bound at most $A+t\theta_0$. The minimizer does at least as well as these choices. The resulting log bound at this profile is
$$
 2d+\frac{h(a_\xi+t b_\xi)+
 \sum_i[b_i t\log M_{i,0}+\sigma_i(V_i+tB_i)]
 +\log p'_1+t\log p'_2+t\epsilon_K}{1+t}+o(m).
$$
All logarithms used to locate the crossing are for analysis only.

Define block quantities
$$
 W_i=\frac{V_i+t B_i}{1+t},\qquad
 p_i=\frac1{1+2^{W_i}},\qquad
 Q_i=t\log M_{i,0}+(1+t)\log((1+2^{W_i})/2).
$$
Here $W_i$ is separate from the prefix counts in §6. For each schedule $a$ multiply $p'_a$ by $2^{\sum_i\sigma_i W_i}$. The result is
$$
 \prod_i\left((1+2^{W_i})/2\right)^{b_i}
 \ \cdot\Pr_{\rm tilt}[\text{profile on side }a],
$$
where the bits are independent with one-probability $p_i$ in block $i$. Indeed each zero in that block gets weight $2^{W_i}$ and each one weight one. Neither order in §4.2 moves a site between the blocks. Under this tilted law the second schedule's ordered pairs have distribution
$$
 \pi=((1-p_1)^2,p_1^2,p_1(1-p_1),p_1(1-p_1)).
$$
For a distribution $m$ on a finite alphabet with positive comparison probabilities $\pi$, use $D_2(m\Vert\pi)=\sum_i m_i\log(m_i/\pi_i)$ with zero contributions at zero. Use the same notation on one-probabilities in the binary case. For $L$ independent samples of law $\pi$, a frequency vector $m$ has probability at most $2^{-L D_2(m\Vert\pi)}$ by taking the ratio of word probabilities under laws $\pi$ and $m$ on that type. This bounds the fixed profile probabilities in (13) without a random tag or a random database.

### 7.5. The two profiles after sorting

Pass to convergent subsequences of the normalized counts, keeping the range labels. In this subsection and §7.6 use $m=M/d$ locally for the special displacement frequency, distinct from the global bit length. Use $w=W_o/d$, $n_j=N_j/d$, $h_j=H_j/d$, $s_j=S_j/d$ for the other limits. Symbols have coordinate vectors $U=(0,1,0,1)$ and $V=(0,1,1,0)$ in the order of §4.3. These vectors list the two outcomes for each of the four kinds, not the length-$d$ test words. In dot products use $n,h,s$ for the four-component vectors and $d$ for the four costs $d_j$. Put $X$ equal to the limiting exterior additions divided by half the number of exterior sites. Thus
$$
 \begin{aligned}
 &0\le s_j\le h_j\le n_j,\quad \sum n_j=1,\quad\sum h_j=1/2,\quad m=U\cdot n+(V-U)\cdot h,\\
 &S^+=s_1+s_2,\quad S^-=s_0+s_3,\qquad m+S^--S^+=1/2,\\
 &z=2(h_1+h_3),\qquad a=2(n_1+n_2-h_1-h_2),\\
 &w=(a+z)/2,\qquad b_e=X/2+w-z .
 \end{aligned}
$$
Here $z$ and $a$ are the fractions of displacement ones on exterior anchor ones and zeros respectively, and $b_e$ counts additions at displacement ones per half exterior length. Indeed the set discrepancy of the proxy is vanishing in normalized units. The exterior physical slab then gives the last identity by the formula for $k_O$. In particular $0\le b_e\le a\le1$ and $0\le X-b_e\le1-a$. All coordinates lie in $[0,1]$.

For $F(x,y)=xH(y/x)$ on $0\le y\le x$ with $F(0,0)=0$, put
$$
 \begin{aligned}
 M_o&=F(a,b_e)+F(1-a,X-b_e),\\
 E_o&=2-F(2w,w-X/2)-F(2-2w,1-w+X/2),\\
 \mathcal M&=M_o/2+\sum_j F(h_j,s_j),\\
 E&=1+E_o/2-F(m,S^+)-F(1-m,S^-),\\
 \mathcal P&=D_2(w\Vert p_1)+D_2(m\Vert p_1)+tD_2(n\Vert\pi).
 \end{aligned}
$$
With $d$ now the root half-length in ratios, $\log C_d/d\to2-E$ by the binomial bounds on the two special factors and the exterior sum in §7.1. Every feasible exterior index $k'/d$ tends to $1/2$. The physical counts give admissible arguments for all perspectives. Likewise $\log M_d/d\to\mathcal M$ by §4.5. In particular $E\ge0$, $\mathcal M\le1$. Hence up to vanishing errors
$$
 e\ge\min(.194,E)-1/K,\qquad \nu\ge f(1-\mathcal M)-f/K.
$$
This uses the grids in §§4–7, $h/d\to1$ and the lower clipping of bucket length at zero. Under the first block's tilted law of §7.4 the first schedule pays the two binary divergences on its separate halves. The second pays the full four-symbol divergence on all pairs. Bounding the tail probabilities by one gives the combined penalty at least $\mathcal P$ per $h$ in the limit.

For each price table separately, suppress the superscript in §4.4. Put $D_J=d\cdot n+\rho\cdot s+\gamma\cdot h$, $\bar D=\min(D_J,D_f)$, $G=1-tD_f$. Then $\widehat D$ is the maximum of the four clipped prices. If $E\le.194$, substituting the bounds on $e,\nu$ in §7.3 gives an upper price equal to the maximum of
$$
 \mathcal J=1+tC_*-tf+tf\mathcal M-(1-t\bar D)E-\mathcal P
$$
for the four tables, since $1-t\widehat D>0$ and $E\ge0$. If $E>.194$ use $1+tC_*-.194G$, dropping the width and probability gains. The terminal pair uses $.805+t$. If $\psi_0$ bounds these prices, return to global notation for lengths. With $\epsilon_K$ of §5, the combined correction lengths have log at most
$$
 2d+\frac{h(\psi_0+100/K)+2d Q_1+(N-2d)Q_2+t\epsilon_K}{1+t}+o(m).
 \tag{14}
$$
The price is normalized by $h/(1+t)$, including $\mathcal P$. The two additions in §7.3 cost at most $40/K$ together and the grids of $e,\nu$ lose at most $(1+tf)/K$. The tilted tail probabilities cost at most one each even at zero tail length. The term $Q_1$ prices the paired labels and $Q_2$ the tail. All vanishing errors are uniform by compactness and continuity of entropy perspectives. They include the subexponential numbers of occurrence combinations and slot losses.

### 7.6. A global upper bound from one point

In this subsection $v_i$ denotes a trial ratio, independent of the velocity notation in §5. Fix a price table and use the ten variables
$$
 x=(X,n_0,n_1,n_2,h_0,h_1,h_2,s_0,s_1,s_2).
$$
Recover $n_3,h_3$ by the sums and $s_3=1/2-m+s_1+s_2-s_0$. All substitutions in §7.5 are affine up to the entropy and divergence terms. For a trial point $x_*$ write $\Delta=x-x_*$ and also use $\Delta$ before functions for their differences from the trial value. Take the ten argument pairs $(a_i,b_i)$ in order
$$
 (a,b_e),\ (1-a,X-b_e),\ (h_j,s_j)_{j=0}^3,\
 (2w,w-X/2),\ (2-2w,1-w+X/2),\ (m,S^+),\ (1-m,S^-).
$$
At each trial require $x_*\in[0,1]^{10}$, $D_J(x_*)<D_f$, $E(x_*)>0$, $0<b_i(x_*)<a_i(x_*)$ for all ten perspectives and positive masses for all divergences. Put $v_i=b_i(x_*)/a_i(x_*)$ and $l_i=\Delta b_i-v_i\Delta a_i$. Define $R$ by
$$
 (\ln2)\Delta^\top R\Delta=\sum_{i=1}^{10}r_i l_i^2+
 2[(\Delta m)^2+(\Delta w)^2]+\frac t2\sum_{j=0}^3(\Delta n_j)^2,\quad
 r=(tf,tf,4tf,4tf,4tf,4tf,G/2,G/2,2G,2G).
$$

For each perspective $F(a,b)$ the tangent at ratio $v$ exceeds it by $aD_2(b/a\Vert v)\ge2(b-va)^2/(a\ln2)$ by $-H''\ge4/\ln2$. Take limits at zero. Bound the ten denominators above by $1,1,1/2,1/2,1/2,1/2,2,2,1,1$. Use the same curvature on each binary divergence and the second derivative lower bound $1/\ln2$ for each individual summand of $D_2(n\Vert\pi)$. Thus, writing $R_M$ for tangent minus $\mathcal M$ and $R_E,R_P$ for $E,\mathcal P$ minus their tangents,
$$
 tfR_M+G R_E+R_P\ge\Delta^\top R\Delta .
$$

Let $d=\nabla D_J$ and $b=\nabla E(x_*)$. The excess of $\mathcal J$ over its tangent is
$$
 t(\Delta\bar D-\Delta D_J)E(x_*)+t\Delta\bar D\, b^\top\Delta
     -tfR_M-(1-t\bar D)R_E-R_P .
$$
The first term is nonpositive and $|\Delta\bar D|\le|d^\top\Delta|$. With $c_D=1/32,c_E=1/4$ we have $4c_Dc_E\ge t^2$. We check positive definiteness for each price table of
$$
                        R-c_D d d^\top-c_E b b^\top .
$$
Indeed $c_Du^2+c_Ev^2\ge2\sqrt{c_Dc_E}|uv|\ge t|uv|$. Thus the remaining terms sum to at most zero since $1-t\bar D\ge G$. The tangent bounds $\mathcal J$ globally. Each coordinate is in $[0,1]$, so it suffices to bound
$\mathcal J(x_*)+\|\nabla\mathcal J(x_*)\|_1$.
The argument includes all zero-mass faces.

## 8. Numerical certificate

Use the corresponding row of the two panels for each price table in §4.4.
~~~
j X n0 n1 n2
0 0.195266495561619 0.391502418796100 0.141315208632219 0.219530572547524
1 0.195328643293486 0.391542608584421 0.141387263506947 0.219383073689134
2 0.195341647791212 0.391688692261827 0.141549707243559 0.219189844832252
3 0.195138146564493 0.391830559796586 0.141672998552119 0.219235325911225
~~~
~~~
j h0 h1 h2 s0 s1 s2
0 0.184742967405870 0.058375308146783 0.121371904593920 0.154267540868239 0.045345427860928 0.092276718650532
1 0.183671453656753 0.057020246411123 0.122530576711722 0.153531860850326 0.044316879193070 0.093197813396818
2 0.189112517898260 0.061931717740369 0.117314621781305 0.158329281522488 0.048134610864984 0.089307905540776
3 0.196732179681720 0.069194816215007 0.109944937502366 0.164840889574501 0.053715574607808 0.083829913336524
~~~
All ten coordinates and argument pairs pass the conditions of §7.6 at each point. The four price ranges are below $2.3$, $D_f=4.559669955$, $G>.2$, $B(.195)<1$ and $\log(4/3)>f+9\cdot10^{-9}$. The checks of (8) in §§3.5–3.8 use these same prices. With $v_i$ denoting the trial ratios of §7.6, use
$$
 dF=-\log(1-v_i)\,da_i+\log((1-v_i)/v_i)\,db_i,\quad
 dD_2(y\Vert p_1)=\log\frac{y(1-p_1)}{(1-y)p_1}\,dy,\quad
 dD_2(n\Vert\pi)=\sum_j\log(n_j/\pi_j)\,dn_j .
$$
The last identity uses $\sum dn_j=0$. For each matrix in §7.6 remove the leading entry $q$ and replace the trailing block $A$ by $A-rr^\top/q$, where $r$ is the rest of the first column. All 40 successive pivots exceed $.000293$, proving positivity by completing squares. At each point $\mathcal J<.980105830579$ and $\|\nabla\mathcal J\|_1<10^{-11}$. The large-$E$ and terminal prices are below $.974893$ and $.978751$. Thus $\psi_0=.98010583078$ works.

Use the velocities of §5 and $\widetilde Q_i=Q_i+2tv_i\eta_i/K$ to include the term $t\epsilon_K$ in (14). We obtain
$$
 \begin{array}{c|c|c|c}
 i&W_i\text{ within }10^{-12}\text{ of}& p_i\text{ within }10^{-12}\text{ of}&
 \text{upper bound on }\widetilde Q_i\\ \hline
 1&.747280225769&.373325825720&.687039438541\\
 2&.747087523703&.373357075647&.687039258115
 \end{array}
$$
Substituting these upper bounds gives
$$
 (1+t)A_*
 -z_*\left(1+t+\frac{\psi_0+100/K}{2}+\widetilde Q_1\right)
 -(A_*-z_*)\widetilde Q_2>1.38\cdot10^{-9}.\tag{15}
$$
By §4.1, $2d/m\to z_*$, $h/m\to z_*/2$, $N/m\to A_*$ and $(N-2d)/m\to A_*-z_*$. Consequently (14) bounds the correction length by $2^{A_*m+o(m)}$. The root graphs add at most $O(d)2^N=2^{A_*m+o(m)}$ rows.

**Exact interval procedure.** Enclose every operation outward on a $10^{-42}$ lattice. Reduce positive logarithm endpoints by powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding the geometric tail bound $2w^{121}/(121(1-w^2))$ above. Divide by the interval for $\ln 2$ and restore the exponent. Compute $2^x=\exp(x\ln2)$ at endpoints, taking reciprocals for negative arguments. On $0\le y\le8$ sum $\exp y$ through degree 100, adding $2y^{101}/101!$ above since the next ratios are below a half. Use $(2^{x/4})^4$ for the log sums in §3.8. Use maxima of the respective endpoints for maxima, the larger absolute endpoint for norm bounds, and exact rational arithmetic in (15). Keep the full enclosures until the final comparisons.

## 9. Complete protocol and bit charges

**Implementation and privacy.** Preprocess deterministically for the public length, with all tensor and slice dictionaries described above. Pack the two-bit cells contiguously on each server, discarding the original when done. Within each layout use the displayed tensor order, with suffix index fastest as in §5.1. Choose lexicographic order for layout indices, slices and factors, and use the same order on all components of a union of dictionaries. Compute a cell's rank from the offset of its layout and slice, followed by mixed-radix indexing in those factors. Prefix sums of the public array lengths supply the offsets. The starting bit address is twice that zero-based cell rank. The client regenerates public parameters, maps $i-1$ to its embedded pair, and constructs the two entire lists before receiving any reply. Send each count followed by that many absolute starting bit addresses. Encode each integer by a unary string of ones of its binary length, then zero, then that many binary digits, using one digit for zero. Each server returns the requested two-bit cells in order. The client knows their positions and sums the products with its private coefficients modulo 3. By (1), the hidden projections of §3, the physical projection in §4.4 and the correction identity of §§6–7 this residue is the requested bit for every choice of coins. The full-list fallback uses the same read convention.

There is one message and one reply per server. No private hints, setup coins, other server messages or earlier query state are used. Counts, order and repetitions are included in the one-side list laws proved above. Filters, candidate eligibility and thresholds are functions of the corresponding side's schedule and its local data, so deterministic list assembly and encoding preserve those laws. At fixed $n,DB$ the server's entire setup and honest trace including addresses, values, intermediate computations and reply are deterministic functions of the local query and database. This proves exact one-server view privacy.

**Storage.** Per hidden path the dictionary size is $O(2^h)$ per side by §3. Store grids for starts in §§7.1–7.2, all multiples of $1/K$ in $[0,0.194]$, including the bounded choices of widths, group counts, source windows, allocations, permutations, rotations and retention branches. The small branch in §3.2 uses the **final** retained word in both inverse maps. Both branch layouts are stored in advance. Fresh uses of the grids share the stored arrays. The suffix dictionaries use $O((K+1)^2 2^N)$ cells independently of all support sets and thresholds. For a layout, partition the array into $2^{D-k}$ slices by $b_{\rm pre}$. Use raw bucket entries on side 1 and bucket Walsh entries on side 2. In the tensor each layout costs
$$
 O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells per side, shared over slots, tags, empirical classes at each fixed width, and difference lengths. The width-zero slices, endpoint raw arrays and root Walsh transform fit this bound. The root matrices, matching occurrences and two orders of §§4.2–4.4 select rows or local seeds, with no copy of a dictionary per order, occurrence or matrix. Only $H_\circ$ and the common quotient layout determine the root storage coordinates. The layout counts are absolute constants. With absolute addresses no retained auxiliary tables are required. Both the maximum and the sum of the two state sizes are $O(n)$ bits.

**Setup.** Transform whole arrays by binary Walsh butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting for each pair of frequency intervals. Each transform, permutation, padding or basis change takes polynomial bit work per cell. For tensor dictionaries operate along each coordinate factor for each fixed choice of the others. All slice and address maps, including ranks and inverse ranks, can use transient arrays indexed by the pivot or its rank built during public generation. All persistent tables together cost $2^m\operatorname{poly}(m)$ bit work after public generation. Root screening costs $2^{2d+o(m)}$ after local choices. In §§2 and 4 the root construction takes $2^{6d+o(m)}$ by the public tuple and quotient bounds. It includes the scans checking candidate coverage and all the local support tests. The private selection of ranks, checks and tag coordinates and the draw-dependent second pass in §3.3 are charged to the client. In §3 all dictionaries of public choices, including local masks, suffix permutations, inverse maps, bucketing bases and permutations, take $2^{3h+o(h)}$ per split. In §6 we have $3r'\le1.25h$. The root threshold tables can use block covers for each possible support size pair, reindexed to any $S$, and binomial counts without enumerating the suffix cube. They cost $2^{3\lceil N/16\rceil+o(m)}$ with polynomially many table counts, profiles and choices of threshold. All public generation including finite tests fits $2^{A_*m+o(m)}$ since $3z_*<A_*$ and $3N/16\le 3m/16$. Charging it to both servers gives $P=O(n^2)$.

**Client.** Charge the same public generation to the client. Draw the fair seeds and apply the block matchings of §4.2, test the candidates and construct the private $T_A$ once for the real projection, using $2^{2d+o(m)}$ extra bit work including the conditional means. The block tables cost $2^{o(d)}$ in total. Their exhaustive search counters have $2^{O(b\log b)}=m^{o(1)}$ bits. All $2^{d/b}$ first occurrence combinations are included in the counts below. A crude $2^{4h+o(h)}$ allowance per root key suffices before suffix expansion. Here a key includes occurrence combination on side 1, candidate copy, local profile, class counts, layout, $b_{\rm pre}$, slot, tag and bucket piece. Indeed constructing each hidden split uses at most $2^{h+o(h)}$ prefix masks by §3, and at most $2^{\ell+h'+o(h)}$ initial guesses and tests. Every passing guess extends, with at most $2^{o(h)}$ overhead per raw leaf since depth is bounded and each extension set is nonempty eventually. Raw lengths are at most $2^{h+o(h)}$. Compute real slots and flags forward by scanning the $2^\ell$ initial pivots and at most $2^\ell$ children per later prefix. Address and charge all records, including inactive ones. In mixed stage 2 prepare the first load construction before the quartet draws. After drawing the rows $R_{ij}$ perform the second construction of $G_f$ on the raw side. Section 3.3 bounds these second passes together by $2^{2h+6\ell+o(h)}$ per split, since it includes all initial histories. As $\ell\le.0738h+O(1)$ here, this fits the allowance even with the scheduled repetitions. In the other stages the tests can be prepared once per pivot flag word and remainder count. All these matrices are transient. Access them by the corresponding history or profile. Root slot assignments can scan $2^k$ candidates, and bucket terms can even be tested by looping over all $2^{r'+k}$ possibilities, with hidden-address scans of at most $2^{h+o(h)}$ per term. These estimates fit the allowance including grid repetitions. There are at most $2^{2d+o(m)}$ keys, so the total preliminary cost fits $2^{3z_*m+o(m)}$.

For list products skip empty factors. On side 1 enumerate the block-center product, interval pairs and feasible shift subsets only for retained hidden and bucket entries. On side 2 enumerate exceptions as in §5, followed by the full-rank solutions in §6.2, for nonempty hidden lists. Those solutions always exist. Each product has polynomial initial overhead per key or preliminary tuple and polynomial work per emitted address, including phases, integer binomials, counters, random bits, addressing, temporary storage access, encoding and reconstruction. Every address uses $O(m+1)$ bits, including for intermediate arrays, and numerical operands have polynomial bit length. Thus $L\le2^{A_*m+o(m)}$.

**Communication, probes and online server work.** Each message uses $O(m+1)$ bits per address plus one count field of that order, and each reply costs two bits per entry. Every occurrence makes two persistent bit probes, including repetitions. The servers parse once, compute the two bit addresses, read and append the answer in polynomial bit work per entry, including counters and all transient reads and writes. They do no private-coefficient arithmetic. The sums across both servers satisfy $C,T,U\le2^{A_*m+o(m)}$. Finally $m=\lceil\log n\rceil+1$ and $\alpha-A_*>0$ absorb all subexponential factors. Bounded fallback sizes are absorbed by constants. The six upper envelopes in claim order have exact indices $\alpha,1,\alpha,2,\alpha,\alpha$.
