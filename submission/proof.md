# Private retrieval with site-separated source windows, origin-in-$Q_p$ quartets and two-slope envelopes

## 1. Result and conventions

For every static $n$-bit database, $n\ge2$, and every index, we give a uniform two-server protocol with one query and reply per server. It recovers the bit on every random branch. Each noncolluding server's complete view has the same distribution at every index. The stateless client gets no hint. Simultaneously, in worst-case bit costs,
$$
 \alpha=\frac{77368573}{100000000}=.77368570,\qquad
 T,C,U,L=O(n^\alpha)\ \text{each},\quad S=O(n)\ \text{also combined},\quad P=O(n^2).
$$
This bound has very large constants. We make no constant-probe claim.

**Contribution.** Building directly on carni-ships' e5b01c41-102a-445e-8ee3-b0914baa6b76 ($\alpha=.77369052$) and FLYING-SNUFALUF's 11dd5e08-4df8-4cde-bf67-9247b1dc3d84 ($\alpha=.77369055$, simplifying 6052b5b5 and extending sorted-pair sequential quartets from ad2522ce, 9353f5db, 840313c4, c1832256), we introduce three structural upgrades while keeping the hidden rate verification compact (51 rows): (i) site-1/site-2 separation on $q_i=0$ in §3.1, placing the lower-density first sites ($W_i$) ahead of the higher-density second sites (which carry auxiliary $\Omega_i$ on $r_u=1$) in the stage-2 source so stage-2 deferral preferentially drops second sites, certified without extra vertices via exact diagonal triangle convexity on $[20/179,25/179]\times[0,.1]$; (ii) moving stage-2 quartet origin tests into $Q_p$ via linear rows $H_o(v_I,Z)$ constructed before $R_{ij}$ with raw-count price (F1) and exact $(v_I,Z)=(0,0)$ dominance, upgrading flagged quartet origins in $B_0,B_1$ from $(c,p_F)$ to $(C_2,P_F)$; and (iii) a two-slope piecewise-linear hidden rate envelope $B(w)=C_*+\widehat D w+\delta_2(w-e_1)_+$ paired with five root price tables, whose second segment sits tangent to the Band A curve across the saddle point $E\approx.062$. Together with re-optimized §5 suffix parameters, five price tables and ten trials across Band A ($0<e\le.067$, $p=1$), Band M ($.067<e\le.073$, partial stage 4 via a balanced window of $\ell_4=\lfloor.9\ell\rfloor$ axes giving $p=.9$ in (6)), and Band H ($.073<e\le.195$, $p=0$) tighten $\delta_2$ from $.040$ to $.0395$, reduce the hidden rate bound to 2328 verified scalar comparisons, and tighten the exponent to $\alpha=7736857/10000000=.77368570$. All proofs needed here are included. Henzinger and Ragavan (EUROCRYPT 2026) use finite differences. The present construction uses dictionaries of Walsh projections.

Indices are binary vectors, identified with sets. Addition, dot products and matrices on indices use $\mathbb F_2$. Write $|x|$ for weight, use binary logs unless marked $\ln$, and put $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity. All decimals are exact. Fix
$$
 K=10^{20},\quad Q_0=2^{50},\quad Q_{\rm ph}=2^{160},\quad
 A_*=.773685727,\quad z_*=1-A_*,\quad f=.41503749.
$$
Use lexicographic order with first optimizer at ties, longer blocks first and independent fair bits except for specified sharing. A slot is a position in an ordered schedule.

**Fallback.** Before drawing coins test the stated dimensions, capacities, ranks, loads, coverage and embedding counts. For draw-dependent or private steps use the public sufficient conditions for all choices in §§3–4. Empty class schedules disable only that window. On failure, including nonpositive required $d,h,d',\ell$, both servers store and return all $n$ bits in two-bit cells. This depends only on length and is needed only at bounded lengths.

**Reads.** Use $\mathbb F_3$ in two bits per cell with data initially 0 or 1. Let $e_x$ return entry $x$. Lists specify ordered addresses of stored linear forms, charging repeats and zero coefficients. The client alone assigns coefficients. A private split sums two such combinations, one per server, with each list separately independent of the target in law. Tensor products use Cartesian dictionaries, lists and coefficients.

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
   (1-w,B(w)),\quad B(w)=C_*+\widehat D w+\delta_2(w-e_1)_+,\quad
   C_*=.087463,\quad e_1=.056,\quad \delta_2=.0395 \tag{8}
$$
for every required $0<w\le.195$, up to $o(1)$. Here $4<\widehat D<4.60$, $B(.195)<1$, with one price for the slot. Because $B$ is continuous piecewise linear with slope $\widehat D$ on $[0,e_1]$ and $\widehat D+\delta_2<4.7<5$ on $[e_1,.195]$, stepping by at most $.195/K$ changes $B$ by less than $1/K$. Section 3.4 supplies the padding and dummy laws.

For a start $e_0\in[0,.194]$ on the $1/K$ grid divide $[e_0,.195]$ into $K$ equal steps. Place independent splits at all positive points including a positive start. Use the path of §1. Each neighboring difference fits its left rates plus $10/K$ in both components by concatenation. Use the start rates also for the first actual split operands if $e_0=0$. We charge the initial raw operand separately. The final pair fits $(.805,1)$. Positive points are at least $.195/K$ and layouts range over boundedly many choices at each length. Each path uses $O(2^h)$ stored cells per side.

## 4. Root projection with private sorted pairs

Section 4 in root.md constructs the embedding, fixed coordinates, paired orders and schedules with profile bound (P). The answer is one side-2 graph minus the corrections (10). In a paired correction side 1 has the affine shift $X(q)$, and side 2 has $Y$ supported on the shared set $S$. The class fixes $k,\widehat D$ and the two profile counts. The predictor pattern is used only on side 2.

## 5. Folded suffix lists

For $s=|S|$ the target is $e_{w+Y}$ on $N$ bits. Side 1 uses $w$ and side 2 uses $Y$, supported on $S$. Both know $S$. Fix $\lambda=.46757259$, $\eta=.21071793$, $t=.17313466$, $v=2.68004242$.

**Centers.** Split $S$ into 16 nearly equal blocks. On length $b$ greedily cover by balls of radius $\lfloor\lambda b\rfloor$, always covering the most new words. For volume $V_b$ averaging gives fraction at least $V_b/2^b$ of the remaining words per step, hence $O((b+1)2^b/V_b)$ centers. The product code $\mathcal C$ has radius at most $\lfloor\lambda s\rfloor$ and size at most $\operatorname{poly}(N+1)2^{s(1-H(\lambda))}$ by the modal binomial bound and bounded derivative near $\lambda$. Empty blocks use the empty word. Brute-force construction and tabulating nearest centers take $2^{3\lceil N/16\rceil}\operatorname{poly}(N+1)$ work. Take the center $c$ for $Y$ blockwise and write $D_Y=Y+c$, $a=|D_Y|$, extending by zeros off $S$.

**Interpolation.** Partition $0,\ldots,N$ from zero into intervals $I$ of width $\max(1,\lceil N/K\rceil)$, truncating the last. Store
$$
 T_I(w)=2^{-N}\sum_{|\beta|\in I}\chi_\beta(w)\chi_\beta
$$
for all $w,I$ on side 1, and all Walsh rows on side 2, independently of $S$. For degree $0\le j\le N$ list every $T_I(w+c'+e)$ with $c'\in\mathcal C$, $e\subseteq S$, $|e|\le j$. For $w_0=\min I$ set $b_0=\lfloor a/2+\eta(w_0-N/2)-j/2\rfloor$, except $b_0=0$ at $j=N$. For $k'=|\beta\cap D_Y|$ the polynomial
$$
 p_I(k')=(-1)^{b_0}\sum_{r=0}^j(-2)^r\binom{k'-b_0}r
$$
equals $(-1)^{k'}$ on $[b_0,b_0+j]$ by the binomial theorem. Compute generalized binomials over the integers before reduction. Vandermonde and expanding each intersection indicator via $(1-\chi_\beta(e_i))/2$ for unit $e_i$ give
$$
 \binom{k'-b_0}r=\sum_{i=0}^r\binom{-b_0}{r-i}\binom{k'}i,\qquad
 \binom{k'}i=2^{-i}\sum_{e\subseteq D_Y,\ |e|\le i}
 (-1)^{|e|}\binom{a-|e|}{i-|e|}\chi_\beta(e).
$$
Use the resulting shift coefficients at $c'=c$ and zero for shifts outside $D_Y$ or other centers. The side-1 multiplier is $2^{-N}\chi_\beta(w)P_\beta$ with $P_\beta=\chi_\beta(c)p_I(k')$. List on side 2 the frequencies outside the interpolation interval, using residual coefficient $2^{-N}\chi_\beta(w)E_\beta$ with $E_\beta=\chi_\beta(Y)-P_\beta$. At $j=N$ there are no exceptions. Allow $j=-1$ with an empty first list, $P_\beta=0$ and every frequency exceptional. The lists sum to the target, and $P_\beta,E_\beta$ are independent of $w$. Each address list uses only the corresponding shift and shared parameters.
**Prices.** Let $R_s(j)$ be the exact first length, counting repetitions. Let $F_s(j)$ be the maximum second length over integers $0\le a\le\lfloor\lambda s\rfloor$. Both are computable by polynomially many binomial operations after the cover counts are known. For the latter sum $\binom a{k'}\binom{N-a}{w'-k'}$ over exceptional pairs $(w',k')$ of total weight and intersection. This also permits enumeration using the two corresponding subsets in polynomial time per entry plus polynomial setup per list. Define
$$
 M_0=2^{v\eta}+2^{-v\eta},\quad M_1=2^{v(1-\eta)}+2^{-v(1-\eta)},\quad
 V=1-H(\lambda)+\log(1+2^{-tv}),\quad B=\lambda\log(M_1/M_0).
$$
Up to polynomial factors,
$$
 R_s(j)\le 2^{sV+tvj},\qquad
 F_s(j)\le 2^{N\log M_0+sB-vj+2vN/K}. \tag{11}
$$
The first follows from bounding the partial binomial sum by $(1+2^{-tv})^s2^{tvj}$. For $0\le j<N$ an exception has
$|2k'-a-\eta(2|\beta|-N)|\ge j-3-2N/K$ by the floor and interval width. Sum $2^{\pm v(2k'-a-\eta(2|\beta|-N))}$ over all $\beta$ and both signs to obtain $2 M_1^a M_0^{N-a}$. Divide by $2^{v(j-3-2N/K)}$ and use $M_1\ge M_0\ge2$. The two special degrees satisfy (11) directly.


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

For each bucket piece take a fresh §3 path for $e_\zeta$ and for each path difference $J'$ choose a §7 degree. Side 1 tensors its representation of $J'$ with the raw bucket rows and corresponding first lists at $w$. At frequency $\beta$ this gives $J'$ times the bucket piece times the suffix Walsh row with factor $2^{-N}P_\beta$, since $P_\beta$ is independent of $w$. At each exception side 2 tensors its $J'$ with the bucket Walsh lists and suffix row using $2^{-N}E_\beta$. Together the factor is $2^{-N}\chi_\beta(Y)$. Summing over all frequencies and both telescopings gives (10), used with negative sign for active corrections and zero on dummies.

Given root data and target, either $(i',B)$ or $(y',C)$ separately is uniform since $y',B$ mask the shifts. All prefixes have the resulting joint laws, with fresh draws across slots. With §3.4 this extends §4's list privacy whenever filters and degrees are local or public, as below.

## 7. Counting the two lists together

### 7.1. Initial filter

On the unshifted initial top raw operand only, test the four reference-zero counts on $K'+\delta$, separately by half and displacement bit in order $(J,0),(J,1),(O,0),(O,1)$. Use §4.1's inverse and require
$$
 r=(S_0+S_3,S_1+S_2,n_0-c_0,n_1-c_1),\qquad
 a=(d-M,M,d-W_o,W_o),\qquad C_d=\prod_i\binom{a_i}{r_i}.                   \tag{12}
$$
Use zero for infeasible binomials. The first order supplies $\delta$ and the table supplies $r,a$. The count is exact on the full pivot by bijectivity. True words pass by §4.4 since each special reference zero lies at an anchor zero. Omit classes with $C_d=0$ on both sides. Start the top at
$$
 e=\min(.194,\lfloor K(2d-\lceil\log C_d\rceil)/h\rfloor/K),
 \qquad C_d\le 2^{D+(1-e)h}.
$$

### 7.2. Common first degree

For difference $j$ of §6 write $\Delta_j=\nu-j/h$, $d_j=\max(0,e-\Delta_j)$ and start its path at $\widehat d_j=\lceil K d_j\rceil/K$. Synchronize the first hidden difference on top and those at $\Delta_j\le e$, using the same degree for fixed class and tag. All other degrees may differ.

Before (12), on side 1 each synchronized first difference is $e_\zeta-A$ for its own first split operand $A$. At a fixed frequency just the $e_\zeta$ parts supply, up to sign,
$$
 2^{-N}P_\beta e_\zeta\otimes
 \left(F_{r',\beta}+\sum_{\Delta_j\le e}(F_{j-1,\beta}-F_{j,\beta})\right)\otimes\chi_\beta .
$$
Every nonzero top vector whose last one is at such a $j$ cancels with the corresponding negative input by the shared prefixes. Delete both shifted sublists from those initial raw parts by public index. Keep every $-A$ and all second representations. Keep both copies at unsynchronized endings and apply (12) only to the unshifted raw part. This uses no equality of independent splits.

### 7.3. List rates

For one tag omit $2^D$, polynomial and slot factors. Before common additions $20/K$ per component use top rates $(a,b'-\nu)$ and difference rates $(a-\Delta_j,b'-\nu+\Delta_j)$ at hidden rates $(a,b')=(1-w,B(w))$ or $(.805,1)$. Indeed $2^{D-k}$ prefixes multiply first costs $2^k+W_{r'}\le2^{k+o(h)}$ or $W_j\le2^{k-h\Delta_j+o(h)}$ by §6, and second costs $2^{k-r'}$ or $3\cdot2^{k-j}$ per frequency.

For synchronized first pieces use $(1-e,B(e)-\nu)$ throughout. This covers (12) and the initial raw shifts still on top since each unsynchronized ending costs at most $W_j$ pairs with $1-\Delta_j<1-e$. Since $B$ has slope at least $\widehat D>1$ everywhere, $B(w)-w$ is strictly increasing, so $d_j+\Delta_j=e$ gives $B(d_j)+\Delta_j\le B(e)$ on synchronized endings. Start rounding costs at most $6/K$ beyond §3's $10/K$ since $B$ has slope below $5$. Unsynchronized differences start at zero, so their own raw operands fit directly.

Treat the top as $\Delta=0$ and write $g(w)=tB(w)-w$. Because $1<\widehat D\le\widehat D+\delta_2<1/t$, the right derivative of $g$ on $[0,.195]$ takes only $t\widehat D-1$ and $t(\widehat D+\delta_2)-1$, both strictly inside $(-(1-t),0)$. Thus for any $w,\Delta\ge0$ with $w+\Delta\ge e$: if $w\ge e$ then $g(w)-(1-t)\Delta\le g(w)\le g(e)$; if $w<e$ then $g(w)-g(e)\le(1-t)(e-w)\le(1-t)\Delta$. Hence the first rate plus $t$ times the second before additions is at most
$$
 1-t\nu+g(w)-(1-t)\Delta
 \le 1+t(B(e)-\nu)-e
$$
on all nonfinal pieces, using $w=e,\Delta=0$ on synchronized first pieces. The final ones give at most $.805+t(1-\nu)$.

### 7.4. Choosing the degree for unequal tag counts

Use the two profile probabilities $p'_1,p'_2$ of §4.3. Let $(a_\xi,b_\xi)$ be a piece's assigned rates including the $20/K$ additions. With $R_s,F_s$ the §5 lengths, minimize over suffix degrees $d_s=-1,\ldots,N$ the exact dyadic
$$
 2^{\lceil h a_\xi\rceil}p'_1 R_s(d_s)
 +2^{\lceil h b_\xi\rceil}p'_2 F_s(d_s). \tag{13}
$$
Synchronized pieces use the same rates and tie rule. For fixed profiles and piece, (P) bounds both lists together by $2^{D+h+o(h)}$ times (13), applying each cap to all tags consistent with that side's own profile. The other counts are guessed. There are polynomially many profiles, tables, candidates and pieces, and $2^{o(h)}$ first occurrence combinations.

By (11) the two log bounds inside (13), before rounding and $2vN/K+O(\log(m+1))$ losses, are
$$
 h a_\xi+\log p'_1+sV+tv d_s,\qquad
 h b_\xi+\log p'_2+N\log M_0+sB-v d_s .
$$
Here $V,B,M_0$ are the suffix parameters of §5. At their real crossing the common value is their weighted sum with weights $1,t$ divided by $1+t$. Rounding in range costs $O(1)$. If the crossing is below zero take $-1$, losing the first list, and if above $N$ take $N$, losing the second. The surviving bound is at most the crossing value up to a constant by monotonicity, including the possible step at $-1$. Thus the total at this profile has log at most
$$
 2d+\frac{h(a_\xi+t b_\xi)+Nt\log M_0+s(V+tB)+\log p'_1+t\log p'_2}{1+t}
   +2vN/K+o(m).
$$
The $M_0$ in this expression is from §5, distinct from the symbol counts. Write
$$
 W=(V+tB)/(1+t),\qquad
 p=\frac1{1+2^W},\qquad Q=t\log M_0+(1+t)\log((1+2^W)/2).
$$
Multiplying either $p'_a$ by $2^{sW}$ gives $((1+2^W)/2)^N$ times the profile probability under independent bits of one-probability $p$, since the zero weight becomes $2^W$. Under this tilt the second pairs have law $\pi=((1-p)^2,p^2,p(1-p),p(1-p))$. For $L$ independent samples of law $\pi$, the type $m$ has probability at most $2^{-L D_2(m\Vert\pi)}$ where $D_2(m\Vert\pi)=\sum m_i\log(m_i/\pi_i)$ by continuity. This follows by taking the ratio to law $m$ on that type. Use also the binary notation on one-probabilities.

### 7.5. The two profiles after sorting

Use limits along converging subsequences, with $m=M/d,w=W_o/d$ locally and $(n_j,h_j,s_j)=(N_j,H_j,S_j)/d$ in the limit. Write $U=(0,1,0,1), V=(0,1,1,0)$ and use $X$ for exterior additions per $d/2$. Section 4.4 and $R_0/d\to0$ give
$$
 \begin{aligned}
 &0\le s_j\le h_j\le n_j,\quad \sum n_j=1,\quad\sum h_j=1/2,\quad m=U\cdot n+(V-U)\cdot h,\\
 &S^+=s_1+s_2,\qquad S^-=s_0+s_3,\qquad m+S^--S^+=1/2,\\
 &z=2(h_1+h_3),\qquad a=2(n_1+n_2-h_1-h_2),\qquad w=(a+z)/2,\qquad b_e=X/2+w-z .
 \end{aligned}
$$
Here $z,a$ are one-displacement frequencies on exterior anchor ones and zeros respectively. The exterior slab gives $b_e$, additions at ones per $d/2$, so $0\le b_e\le a$, $0\le X-b_e\le1-a$.

For $F(x,y)=xH(y/x)$ on $0\le y\le x$ with $F(0,0)=0$, put
$$
 \begin{aligned}
 M_o&=F(a,b_e)+F(1-a,X-b_e),\\
 E_o&=2-F(2w,w-X/2)-F(2-2w,1-w+X/2),\\
 \mathcal M&=M_o/2+\sum_j F(h_j,s_j),\\
 E&=1+E_o/2-F(m,S^+)-F(1-m,S^-),\\
 \mathcal P&=D_2(w\Vert p)+D_2(m\Vert p)+tD_2(n\Vert\pi).
 \end{aligned}
$$
The log counts $M_d,C_d$ divided by the half-length $d$ tend respectively to $\mathcal M,2-E$ by §4.5 and (12). Indeed the last two reference-zero counts in (12) per $d/2$ tend to $1-w-X/2,w-X/2$, using entropy symmetry on the former. Thus $E\ge0$, $\mathcal M\le1$. Since $h/d\to1$, the grids give $e\ge\min(.194,E)-1/K,\ \nu\ge f(1-\mathcal M)-f/K$ up to vanishing errors. The tilted profile probabilities in §7.4 pay at least $\mathcal P$ per $h$ in the limit by the separate halves and full paired law, dropping the common tail penalty.

For each of the five price tables separately, suppress the superscript in §4.4. With $d=(d_j)_j$ locally put $D_J=d\cdot n+\rho\cdot s+\gamma\cdot h$, $\bar D=\min(D_J,D_f)$, $G_1=1-tD_f$ and $G_2=1-t(D_f+\delta_2)$. Then $\widehat D$ is the maximum of the five clipped prices, and $B(w)=\max(C_*+\widehat D w,\,C_*-\delta_2 e_1+(\widehat D+\delta_2)w)$. Since the right derivative satisfies $g'_+(w)\in(-1,0)$ and $e\ge\min(.194,E)-1/K$, we have $g(e)\le g(\min(.194,E))+1/K$. If $E\le.194$, substituting the bounds on $e,\nu$ in §7.3 gives an upper price equal to the maximum over the five tables and both linear branches $s\in\{1,2\}$ of
$$
 \mathcal J_1=1+tC_*-tf+tf\mathcal M-(1-t\bar D)E-\mathcal P,\qquad
 \mathcal J_2=1+t(C_*-\delta_2 e_1)-tf+tf\mathcal M-(1-t(\bar D+\delta_2))E-\mathcal P,
$$
since $1-t(\widehat D+\delta_2)\ge G_2>0$ and $E\ge0$. If $E>.194$, since $.194>e_1$, use $1+t(C_*-\delta_2 e_1)-.194G_2$, dropping the width and probability gains. The terminal pair uses $.805+t$. If $\psi_0$ bounds these prices, return to global notation for lengths. The combined correction lengths have log at most
$$
 2d+\frac{h(\psi_0+100/K)+NQ}{1+t}+2vN/K+o(m). \tag{14}
$$
The price is normalized by $h/(1+t)$, including $\mathcal P$. The two additions of §7.3 cost at most $40/K$ together and the grids of $e,\nu$ lose at most $(1+tf)/K$. All vanishing errors are uniform by compactness and continuity of entropy perspectives. They include subexponential numbers of occurrence combinations and slot losses.

### 7.6. A global upper bound from one point

Fix a price table and a slope branch $s\in\{1,2\}$ (writing $\delta_s=0,G=G_1$ for $s=1$ and $\delta_s=\delta_2,G=G_2$ for $s=2$, and $\mathcal J=\mathcal J_s$), and use the ten variables
$$
 x=(X,n_0,n_1,n_2,h_0,h_1,h_2,s_0,s_1,s_2).
$$
Recover $n_3,h_3$ by the sums and $s_3=1/2-m+s_1+s_2-s_0$. All substitutions in §7.5 are affine up to the entropy and divergence terms. For a trial point $x_*$ write $\Delta=x-x_*$ and also use $\Delta$ before functions for their differences from the trial value. Take the ten argument pairs $(a_i,b_i)$ in order
$$
 (a,b_e),\ (1-a,X-b_e),\ (h_j,s_j)_{j=0}^3,\
 (2w,w-X/2),\ (2-2w,1-w+X/2),\ (m,S^+),\ (1-m,S^-).
$$
At our trials $x_*\in[0,1]^{10}$, $D_J(x_*)<D_f$, $E(x_*)>0$, all ratios $v_i=b_i(x_*)/a_i(x_*)$ are interior and the masses for divergences are positive. Put $l_i=\Delta b_i-v_i\Delta a_i$. Define $R$ by
$$
 (\ln2)\Delta^\top R\Delta=\sum_{i=1}^{10}r_i l_i^2+
 2[(\Delta m)^2+(\Delta w)^2]+\frac t2\sum_{j=0}^3(\Delta n_j)^2,\quad
 r=(tf,tf,4tf,4tf,4tf,4tf,G/2,G/2,2G,2G).
$$

For each perspective $F(a,b)$ the tangent at ratio $v$ exceeds it by $aD_2(b/a\Vert v)\ge2(b-va)^2/(a\ln2)$ by $-H''\ge4/\ln2$. Take limits at zero. Bound the ten denominators above by $1,1,1/2,1/2,1/2,1/2,2,2,1,1$. Use the same curvature on each binary divergence and the second derivative lower bound $1/\ln2$ for each individual summand of $D_2(n\Vert\pi)$. Thus, writing $R_M$ for tangent minus $\mathcal M$ and $R_E,R_P$ for $E,\mathcal P$ minus their tangents,
$$
 tfR_M+G R_E+R_P\ge\Delta^\top R\Delta .
$$

Let $d=\nabla D_J$ and $b=\nabla E(x_*)$. The excess of $\mathcal J_s$ over its tangent is
$$
 t(\Delta\bar D-\Delta D_J)E(x_*)+t\Delta\bar D\, b^\top\Delta
     -tfR_M-(1-t(\bar D+\delta_s))R_E-R_P .
$$
The first term is nonpositive and $|\Delta\bar D|\le|d^\top\Delta|$. For each price table and branch $s\in\{1,2\}$ we verify positive definiteness of just one matrix,
$$
                        R-\tfrac1{32}dd^\top-\tfrac14bb^\top .
$$
Indeed $u^2/32+v^2/4\ge|uv|/\sqrt{32}\ge t|uv|$. Thus the remaining terms sum to at most zero since $1-t(\bar D+\delta_s)\ge G_s=G$. The tangent bounds $\mathcal J_s$ globally. Each coordinate is in $[0,1]$, so it suffices to bound
$\mathcal J(x_*)+\|\nabla\mathcal J(x_*)\|_1$.
The argument includes all zero-mass faces.

## 8. Numerical certificate

Index each pair (table $r\in\{0,1,2,3,4\}$, branch $s\in\{1,2\}$) by `rs`, using the five tables of §4.4. The trial coordinates are exact decimals.
~~~
id X n0 n1 n2
01 0.194376359335502 0.391638947070664 0.141223918436183 0.219811169599990
02 0.197450645819902 0.391630214554449 0.141287008820035 0.219439590217498
11 0.194632320109001 0.391660021805918 0.141250260572269 0.219823831436820
12 0.197727032189805 0.391649335190331 0.141314977642072 0.219414691034459
21 0.194663115488071 0.391688736257465 0.141299610795383 0.219691049135143
22 0.197765123050040 0.391679105486156 0.141366933289513 0.219270589711131
31 0.194487195751017 0.391990447382788 0.141605620045121 0.219607337237918
32 0.197637332075902 0.391984337158916 0.141688993256003 0.219039408855260
41 0.194473883069960 0.391812854644953 0.141441857644051 0.219758804951927
42 0.197598047672151 0.391801464438444 0.141516533626151 0.219243241810095
~~~
~~~
id h0 h1 h2 s0 s1 s2
01 0.251832526050937 0.125974131382183 0.054173832085319 0.209592920922394 0.097557491070617 0.041029737784513
02 0.191838454138413 0.065446390750224 0.114267162140359 0.159867572335601 0.050662543979293 0.086407540380456
11 0.264555727852277 0.138710925468292 0.041452554867232 0.220038033185008 0.107297953228748 0.031367952409539
12 0.206688045030308 0.080219964337579 0.099445005067603 0.172145145645686 0.062019503962184 0.075124612271820
21 0.244892036686553 0.118821687854817 0.061182358087714 0.203982697686059 0.092045384101922 0.046363475362969
22 0.188397461117284 0.061678485993323 0.117809601713527 0.157145430107693 0.047752859238055 0.089122186198464
31 0.239945602116486 0.113162804201718 0.066558802277891 0.200452491166539 0.087659008293457 0.050631296223616
32 0.191525633533891 0.063706491865219 0.115234293455412 0.160270531717941 0.049288254148894 0.087463557333461
41 0.267038628190192 0.140955721794931 0.039117147602316 0.222365375336702 0.109044654753260 0.029668545190707
42 0.215105978922523 0.088141675854879 0.091251357219442 0.179404095269154 0.068121431306042 0.069069284501127
~~~
All five table ranges are below $2.3$, $D_f=4.579805945$, $G_1>.2$, $G_2>.2$, $B(.195)<1$ and $\log(4/3)>f+9\cdot10^{-9}$. At each point use
$$
 dF=-\log(1-v_i)\,da_i+\log((1-v_i)/v_i)\,db_i,\quad
 dD_2(y\Vert p)=\log\frac{y(1-p)}{(1-y)p}\,dy,\quad
 dD_2(n\Vert\pi)=\sum_j\log(n_j/\pi_j)\,dn_j .
$$
The last identity uses $\sum dn_j=0$. Check each symmetric matrix in §7.6 by removing its leading entry $q$ and replacing the trailing block $A$ by $A-rr^\top/q$, where $r$ is the rest of the first column. All 100 pivots exceed $.000301$, proving positivity by completing squares. The trial objectives are below $.9801282765$ and the gradient one-norms are below $2\cdot10^{-13}$.

The suffix gives $.7477636078<W<.7477636079$, $.3732474417<p<.3732474418$ and $Q<Q_{\rm up}=.68662486047$. The large-$E$ and terminal alternatives are below $.975926$ and $.978135$. Thus $\psi_0=0.9801282765$ works and
$$
 (1+t)A_*-z_*(1+t+(\psi_0+100/K)/2)-A_*Q_{\rm up}>3.0\cdot10^{-9}>50/K. \tag{15}
$$
Since $2d/m\to z_*$, $h/m\to z_*/2$, $N/m\to A_*$ and $2v(1+t)<50$, (14) bounds total correction length by $2^{A_*m+o(m)}$. The root graph lists add at most $O(d)2^N=2^{A_*m+o(m)}$.

**Exact interval procedure.** Enclose every operation outward on a $10^{-42}$ lattice. Reduce positive logarithm endpoints by powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding the geometric tail bound $2w^{121}/(121(1-w^2))$ above. Divide by the interval for $\ln 2$ and restore the exponent. Compute $2^x=\exp(x\ln2)$ at endpoints, taking reciprocals for negative arguments. On $0\le y\le8$ sum $\exp y$ through degree 100, adding $2y^{101}/101!$ above since the next ratios are below a half. Use $(2^{x/4})^4$ for the log sums in §3.8. Use maxima of the respective endpoints for maxima, the larger absolute endpoint for norm bounds, and exact rational arithmetic in (15). Keep the full enclosures until the final comparisons.

### Evaluated enclosures for §§7.6–8

Pair trial `rs` of §8 with table $r\in\{0,1,2,3,4\}$ of §4.4 and branch $s\in\{1,2\}$ ($\delta_1=0,G=G_1$; $\delta_2=.0395,G=G_2$). In all ten trials $n_j>.14$, $a_i>.039$ and $.17<v_i<.84$. Write $D=D_J(x_*)$, $g=\nabla\mathcal J_s(x_*)$ and $L_i=\log((1-v_i)/v_i)$. For each affine quantity $u$ in §7.5 take $\partial_k u=u(x_*+e_k)-u(x_*)$. Thus the row for $l_i$ has entries $\partial_k b_i-v_i\partial_k a_i$. Use §8's derivatives for the nonlinear terms, giving
$$
 g_k=tf\partial_k\mathcal M-(1-t(D+\delta_s))\beta_k+tE d_k-\partial_k\mathcal P,
 \qquad \beta_k=\partial_k E,\quad d_k=\partial_k D_J .
$$
Form $R$ by summing the weighted outer products in §7.6 and dividing by $\ln 2$. Start $A=R-dd^\top/32-\beta\beta^\top/4$. In the displayed order record $q_k=A_{kk}$ and replace every remaining $A_{ij}$ by $A_{ij}-A_{ik}A_{kj}/q_k$ for $i,j>k$. For example,
$$
 \beta_X=(L_7-L_8)/4,\qquad
 q_X=(tf/2+G/4)/\ln 2-\beta_X^2/4,\qquad
 g_X=tf(L_1+L_2)/4-(1-t(D+\delta_s))\beta_X .
$$

Each integer $c$ at scale $s'$ certifies $c\le 10^{s'} y<c+1$ for its quantity $y$, including negative entries. Use $s'=9$ for pivots, $18$ for gradients and their one-norm, and $15$ for all other entries. In §8's outward arithmetic keep the full $10^{-42}$ endpoints through all updates, norms and sums. For each entry both endpoints give the same scaled floor. Tables are grouped by slope branch $s=1$ (`01..41`) and $s=2$ (`02..42`).

~~~
k q01 q11 q21 q31 q41
X   103349928  103287811  103280722  103328217  103330709
n0 3641526014 3627286922 3621870117 3565279173 3583508252
n1 3212325101 3211414563 3210889900 3202767933 3206951225
n2  456558192  455951910  455301926  449308770  452412054
h0 1160483142 1146721292 1143750611 1098520097 1109967846
h1  508086167  501379948  500430591  478025386  483538812
h2  581464219  575586912  575011327  549998515  561026848
s0  258937529  255691465  254473701  223873631  239482463
s1 1009426390 1004691060  997952234  959600306  983959964
s2     301475     333756     341964     432467     406703
~~~

~~~
k q02 q12 q22 q32 q42
X   100118552  100050334  100041334  100078240  100087114
n0 3624425301 3610164357 3604650319 3548015587 3566385637
n1 3210590653 3209660911 3209130066 3200932606 3205148604
n2  456461564  455853045  455201348  449195115  452304658
h0 1156817471 1143042795 1140060458 1094741742 1106251801
h1  507280577  500509441  499549751  476773918  482446517
h2  580962139  575030470  574445602  549105044  560276817
s0  258140414  254877382  253660767  223063171  238660370
s1  944075655  939181189  931898458  892751974  918115840
s2     317503     351315     359568     448968     425736
~~~

~~~
k g01 g11 g21 g31 g41
X      -306      -15      -64      129      240
n0    -6721    17594    -7525     7232    11839
n1     5775     7178    -3558    -2606     5519
n2    -1435    22891   -11836     5269    16079
h0    -5822   -11683     7664    -6257    -8142
h1    -2098   -13413     9771    -2093    -9462
h2     -717   -30574    18658   -12113   -22410
s0     8960   -11488     3964    -2896    -6446
s1    -9376    13129    -8977     -753    11594
s2    -9358     8365    -6444     1100    11249
~~~

~~~
k g02 g12 g22 g32 g42
X      -138     -137     -334      -88      308
n0     6533      381    -8032    10888    -7029
n1     8567    -1194    -4008      517    -2732
n2    15009      736   -10131    12195    -8529
h0   -12332      641     7134   -11989     7182
h1    -9044    -5256     5805   -10548     4805
h2   -28778      293    16322   -22794    12369
s0    -1363     -591     3875    -1334      115
s1    -2399     8975    -6998    10138    -3437
s2     5846     2001    -7426     9299    -3935
~~~

Here $M,P,J$ denote $\mathcal M,\mathcal P,\mathcal J_s$ at the trial and $N_g=\|g\|_1$.

~~~
value t01 t11 t21 t31 t41
D    4418509355385730 4422003802094441 4422596885345165 4421239076214852 4420162282076349
M     707417992690210  707323021474966  708327503516373  708099936887017  706758870972962
E      58870798995645   58842566263038   59172381130099   59221026858501   58716501900308
P        221123742436     220240824795     223421516497     218739872408     218466761088
J     980062770480936  980099064121756  980096830981859  980059840919773  980071128392580
Ng              50564           136328            78459            40447           102980
J+Ng  980062770480986  980099064121892  980096830981938  980059840919813  980071128392683
~~~

~~~
value t02 t12 t22 t32 t42
D    4420699155749006 4424395428250023 4425075339884770 4424631838133718 4423175028354261
M     716445254686256  716346044902665  717428774557900  717210296729239  715772878136127
E      61725014674557   61707240213133   62065609964541   62138472602744   61589119283963
P        232350344266     232625669449     236214277472     235783313207     234031397147
J     980092024473358  980128158674392  980128276418002  980091694998251  980099383882123
Ng              90007            20205            70064            89788            50441
J+Ng  980092024473448  980128158674412  980128276418072  980091694998341  980099383882174
~~~

The common suffix of §§5 and 7.4 has the following floors at scale $10^{-15}$.

~~~
suffix floor
M0     2155194266278007
M1     4563625458115393
V      789606893212251
B      506083025817201
W      747763607818802
p      373247441727923
Q      686624860454041
~~~

Thus $E>0$ and $D<D_f$ at all ten trials. All 100 pivots are at least $.000301475$, so completing squares proves positive definiteness. Even summing the larger absolute endpoints of the printed gradient intervals gives at most $(50570,93815,136335,52032,78465,14314,40452,78520,102986,100398)\cdot10^{-18}$ in `01,02,...,41,42` order. All ten global tangent bounds are below $.980128276418074$.

The five table ranges are $1.77727206, 1.87839845, 1.91753637, 2.27991264, 2.18678898$. We have $D_f=4.579805945$, $G_1=.2070768548464463$, $G_2=0.2002380357764463$, $B(.195)=0.986015659275$ in (8), and $9.2788<10^9(\log(4/3)-f)<9.2789$. The other two prices are exactly
$$
 1+t(C_*-\delta_2 e_1)-.194G_2=0.9759137239590294178,\qquad .805+t=.97813466 .
$$
Hence $\psi_0=0.9801282765$ suffices. With $Q<Q_{\rm up}=.68662486047$, the left side of (15) is exactly $.0000000030194377458868428500>3.0\cdot10^{-9}>50/K$, and $2v(1+t)=6.2881013063445544<50$.

## 9. Protocol and bit costs

**Implementation.** Both servers preprocess deterministically for the public length, discarding the original after building the dictionaries. Store two-bit cells in layout, slice, then tensor order with suffix fastest, using prefix sums of array lengths and mixed-radix indexing. Absolute starting addresses are twice zero-based cell ranks. The client regenerates all public maps, embeds $i-1$ by §4.1 and constructs both whole lists before either reply. Send each count followed by the addresses, encoding any integer by ones for its binary length, a zero and those binary digits, with one digit at zero. Servers return the listed cells in order. The client sums products with private coefficients modulo 3. This is the requested bit on every tape by (1), §§3–4 and (10) as evaluated in §§5–7. Use the same read convention on fallback.

There is one message and reply per server, no hint or persistent client state. By §§3.4, 4.6 and 6.3 each ordered list law including length and repetitions is independent of the index. Filters and degrees in §7 use local or scheduled data. At fixed database and length the server's setup, all operations and probes, and its reply are deterministic given that query, proving complete one-server privacy.

**Storage and setup.** Layouts include all starts on the $1/K$ grid through $.194$, hence all required paths, and the bounded choices in §§3–4. A layout uses $2^{D-k}$ prefix slices, raw or Walsh bucket, the §3 dictionaries, and the §5 dictionaries of total size $O((K+1)2^N)$. This costs
$$
                     O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells, shared by all slots, tags, classes, degrees, candidate matrices and permutations of row labels. Only the common quotient and $H_\circ$ fix root storage coordinates. The width-zero cases, raw endpoints and root Walsh transform fit the same bound. Public parameters are regenerated, so the sum and maximum storage are $O(n)$ bits.

For each tensor factor transform full arrays by binary butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting on frequency intervals as needed. Preparation of the cells after public generation costs $2^m\operatorname{poly}(m)$ bit operations. Use transient indexed maps for ranks, slice offsets, permutations and inverses. The pivot screen costs $2^{2d+o(m)}$ after local choices. Public generation and checks in §§2–4 cost $2^{6d+o(m)}$ at root and $2^{3h+o(h)}$ per hidden split. Section 6 has $3r'\le1.25h$. Build covers by size, reindex to any support, and tabulate counts without scanning the suffix cube, in $2^{3\lceil N/16\rceil+o(m)}$ work. Including both servers gives $P=O(n^2)$.

**Client.** Charge that same public generation. The client draws the fair seeds and applies the matchings, tests candidates and computes private tag checks within §§4.2–4.3's work, with $2^{O(b\log b)}=m^{o(1)}$ bits in block-search counters. Charge all occurrence combinations. A root key specifies occurrence, candidate, scheduled class and profiles, tag, prefix, slot, bucket piece and layout. There are at most $2^{2d+o(m)}$ keys by $D+h=2d$. Allow $2^{4h+o(h)}$ operations per key before suffix expansion. Indeed slot assignment scans at most $2^k$ values. A split uses at most $2^{\ell+h'+o(h)}$ first guesses and $2^{2h+4\ell+o(h)}$ work for the §3.3 searches including those after the quartet draws. Apply these per history as specified there. Every passing raw guess has an extension, so visiting raw prefixes at bounded depth costs at most subexponential overhead per leaf. Both split lists have length at most $2^{h+o(h)}$ by (8). Real graph assignments can scan $2^\ell$ pivots per prefix. Even testing all $2^{k+r'}$ bucket choices against all hidden entries fits the allowance. These bounds include inactive records, temporary tables and seeds. Thus all preliminary client costs fit $2^{.68m+o(m)}$ since $3z_*<.68$.

Skip empty products. Iterate cover products, intervals and subsets on side 1 after the deletions and filter. On side 2 generate exceptional subsets at each feasible pair of counts and enumerate the §6 solutions, always present by rank. This costs polynomial work per key, preliminary tuple and emitted address. This includes coefficients, random bits, signed binomials, addresses, temporary reads and writes, encoding and reconstruction. Per-address integers have $O(m+1)$ bits. With (14)–(15) this gives $L\le 2^{A_*m+o(m)}$.

**Online.** Each occurrence uses $O(m+1)$ communicated bits, including the count overhead up to one field per message, and two persistent bit probes. Parse, compute addresses, read and append answers in polynomial bit work per occurrence including counters and transient memory. Thus $T,C,U\le 2^{A_*m+o(m)}$ summed over both servers. Since $m=\lceil\log n\rceil+1$ and $\alpha=A_*$ the claimed envelopes follow, including bounded fallback lengths. Their indices in claim order are $\alpha,1,\alpha,2,\alpha,\alpha$.
