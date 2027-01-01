# Two-server retrieval with an adaptive stop in the hidden split

## 1. Result and conventions

For every static $n$-bit database, $n\ge2$, and every index, we give a uniform two-server protocol with one query and reply per server. It recovers the bit on every random branch. Each noncolluding server's complete view has the same distribution at every index. The stateless client gets no hint. Simultaneously, in worst-case bit costs,
$$
 \alpha=\frac{77366696537909}{100000000000000}=0.77366696537909,\qquad
 T,C,U,L=O(n^\alpha)\ \text{each},\quad S=O(n)\ \text{also combined},\quad P=O(n^2).
$$
This bound has very large constants. We make no constant-probe claim.

The numerical checks appear in §8, certificate.md and the two complete column ledgers. All protocol definitions and verification data are included here.

**Construction.** We use a Walsh projection and subtract the extra terms. For each correction we split a hidden coordinate, synchronize the initial operands across several bucket sums, then choose the degree of a suffix interpolation by comparing the two list lengths. The implementation and joint bit bounds are in §9.

**Provenance and changes.** We build on the joint width and symbol price construction in our first submission e7700bd8-1967-4186-a5f0-06e53c85e70d at commit 4eda2fc6050512288a3428f55c343e5d75f044a4 in Layr-Labs/doubly-efficient-pir, which adapts newjordan's mixed-group submission at 8bc2b9b7961dcb2772ba34c98d19903193a46816. We reuse the root projection, hidden layout and counting argument, suffix method, notation and much of the exposition. Our change is to let each raw child stop after the third graph when this saves work. We bound the cheaper of two continuations using different exponents on the two sides of width $.064$, keeping both proofs at the common boundary. This allows two lower symbol price tables, new width multipliers and new joint witnesses. Relative to the earlier declared exponent $0.77366701450997$ the decrease is $0.00000004913088$. No previous review verdict is assumed.

This refines FLYING-SNUFALUF's controlled-pair construction (00796942), including the ordered controls, sequential quartets, spare sites and private orders of 0608f8aa, c1832256, 11dd5e08 and ad2522ce. It uses newjordan's separated sites (4d22bddc) and the balance margin approach of carni-ships (e5b01c41). Earlier controlled selectors and mixed counts appeared in fde71d46 and 545c76fd. The width schedule builds on 665bd71a. The idea of releasing inherited bits for sparse types is from FLYING-SNUFALUF (c678757b); we combine it with mixed pair pools rather than sharing controls. We use newjordan's mixed displacement construction (777935b1) via e52ee374, retaining the stage-two ordinary banks and interpolated continuation prices. The earlier c90acb4d supplies the second selector map for pairs and the sequential third-stage origin banks. No prior verdict is assumed.

Indices are binary vectors, identified with sets. Addition, dot products and matrices on indices use $\mathbb F_2$. Write $|x|$ for weight, use binary logs unless marked $\ln$, and put $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity. All decimals are exact. Fix
$$
 K=10^{20},\quad Q_0=2^{50},\quad Q_{\rm ph}=2^{160},\quad
 A_*=0.77366696537809,\quad z_*=1-A_*,\quad f=.41503749.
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

The proof of this section is in hidden.md and rates.md. Given the supported hidden coordinate $\zeta$ of length $h$ in §4, use four public slopes $\widehat D_r$ and a four-symbol pattern available only on side 2. Under the stated slab and window conditions the split of $e_\zeta$ has worst-case list rates, in log size per $h$,
$$
   (1-w,B(w)),\qquad B(w)=\max_{0\le r<4}(C_r+\widehat D_r w),\qquad
 (C_0,C_1,C_2,C_3)=(.08685429,.08555829,.087463,.086087). \tag{8}
$$
This holds for all required $0<w\le.195$, up to $o(1)$. Each slope satisfies $1<\widehat D_r<\min(6,1/t)$ and $B(.195)<1$ by §§4.4 and 8. A step of at most $.195/K$ changes $B$ by less than $2/K$. Section 3.4 gives the padding and dummy laws.

For a start $e_0\in[0,.194]$ on the $1/K$ grid divide $[e_0,.195]$ into $K$ equal steps. Place independent splits at all positive points including a positive start. Use the path of §1. Each neighboring difference fits its left rates plus $10/K$ in both components by concatenation. Use the start rates also for the first actual split operands if $e_0=0$. We charge the initial raw operand separately. The final pair fits $(.805,1)$. Positive points are at least $.195/K$ and layouts range over boundedly many choices at each length. Each path uses $O(2^h)$ stored cells per side.

## 4. Root projection with private sorted pairs

Section 4 in root.md constructs the embedding, fixed coordinates, paired orders and schedules with profile bound (P). The answer is one side-2 graph minus the corrections (10). In a paired correction side 1 has the affine shift $X(q)$, and side 2 has $Y$ supported on the shared set $S$. The class fixes $k,(\widehat D_r)_r$ and the two profile counts. The predictor pattern is used only on side 2.

## 5. Folded suffix lists

For $s=|S|$ the target is $e_{w+Y}$ on $N$ bits. Side 1 uses $w$ and side 2 uses $Y$, supported on $S$. Both know $S$. Fix $\lambda=0.4674990204$, $\eta=0.2105400933$, $t=0.1737346600$ and $v=2.6770484870$.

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

For synchronized first pieces use $(1-e,B(e)-\nu)$ throughout. This covers (12) and the initial raw shifts still on top since each unsynchronized ending costs at most $W_j$ pairs with $1-\Delta_j<1-e$. Since $B$ has all slopes above one, $B(w)-w$ is strictly increasing, so $d_j+\Delta_j=e$ gives $B(d_j)+\Delta_j\le B(e)$ on synchronized endings. Start rounding costs at most $6/K$ beyond §3's $10/K$ since $B$ has slope below $6$. Unsynchronized differences start at zero, so their own raw operands fit directly.

Treat the top as $\Delta=0$ and write $g(w)=tB(w)-w$. By (8) the slope of $g$ lies in $(-(1-t),0)$. For $w,\Delta\ge0$ with $w\le.195$ and $w+\Delta\ge e$, first suppose $w\ge e$. Then $g(w)-(1-t)\Delta\le g(w)\le g(e)$. If $w<e$, then $g(w)-g(e)\le(1-t)(e-w)\le(1-t)\Delta$. Hence the first rate plus $t$ times the second before additions is at most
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

Take limits also along a fixed choice of branch of (9), using the limit on that branch at equality. Since all slopes of $g$ are in $(-1,0)$, $g(e)\le g(\min(.194,E))+1/K$ in the limit. Put $G=1-tD_f>0$. For $E\le.194$ in the regular branch, take the maximizing line $r$ at $E$, and use $C_*=C_r$, $D=\sum_j(d_j n_j+\rho_j s_j+\gamma_j h_j)$ for that table and $(C^+,\bar D)=(C_*,D)$. In the constant-predictor branch instead take **a table that triggered the cutoff**, hence $D\ge D_f$, with $C_*=C_r$ but $(C^+,\bar D)=(C_2,D_0^{\rm flat})$. In both cases $B(E)=C^++\bar D E$. Here $C_2$ denotes the third intercept in (8), not the local stage price of §3.6. Inserting the bounds on $e,\nu$ in §7.3 and subtracting the tilt penalty gives, apart from grids,
$$
       \mathcal J=1+tC^+-tf+tf\mathcal M-(1-t\bar D)E-\mathcal P.
$$
Indeed $E\ge0$ and $1-t\bar D\ge G$. For $E>.194$ use $1+t(.087463)-.194G$, dropping the width and probability gains. The terminal pair uses $.805+t$. If $\psi_0$ bounds these prices, return to global notation for lengths. The combined correction lengths have log at most
$$
 2d+\frac{h(\psi_0+100/K)+NQ}{1+t}+2vN/K+o(m). \tag{14}
$$
The price is normalized by $h/(1+t)$, including $\mathcal P$. The two additions of §7.3 cost at most $40/K$ together and the grids of $e,\nu$ lose at most $(1+tf)/K$. All vanishing errors are uniform by compactness and continuity of entropy perspectives. They include subexponential numbers of occurrence combinations and slot losses.

### 7.6. A scalar bound using the two balanced bits

Fix one table. Write $D=D_J$, $T_0=tf$ and $G=1-tD_f$. A star denotes the trial in §8 and $\Delta y=y-y_*$. In order, use the ten pairs $(a_i,b_i)$
$$
 (a,b_e),(1-a,X-b_e),\ (h_j,s_j)_{j=0}^3,
 \ (2w,w-X/2),(2-2w,1-w+X/2),(m,S^+),(1-m,S^-).
$$
Put $v_i=b_{i*}/a_{i*}$, $H_i=H(v_i)$, $L_i=\log((1-v_i)/v_i)$ and $l_i=b_i-v_i a_i$. Form $\mathcal M^o,E^o,\mathcal P^o$ by substituting
$$
 F_i^o=H_i a_i+L_i l_i,\qquad
 D_2^o(y\Vert p)=y\log(y_*/p)+(1-y)\log((1-y_*)/(1-p)),\qquad
 D_2^o(n\Vert\pi)=\sum_j n_j\log(n_{j*}/\pi_j).
$$
We bound $\mathcal J=1+tC^+-T_0+T_0\mathcal M-(1-t\bar D)E-\mathcal P$ above by
$$
 \mathcal L=1+tC_*-T_0+T_0\mathcal M^o-(1-tD_*)E^o-\mathcal P^o+tE_*\Delta D.
$$

**Curvature.** With inclusive ranges set
$$
 Y=(\|l_{1:2}\|_1,\|l_{3:6}\|_1,\|l_{7:8}\|_1,\|l_{9:10}\|_1,
 |\Delta m|,|\Delta w|,\|\Delta n\|_1),\quad
 \omega=(T_0,4T_0,G/2,2G,2,2,t/2),\quad R=\sum_i\omega_iY_i^2 .
$$
Each loss $F_i^o-F_i=a_iD_2(b_i/a_i\Vert v_i)$ is at least $2l_i^2/(a_i\ln2)$ by $-H''\ge4/\ln2$, with zero loss at zero mass. Cauchy gives $\sum l_i^2/a_i\ge(\sum |l_i|)^2/\sum a_i$ on each block, whose masses total $1,1/2,2,1$ respectively. Divergences minus their affine forms are divergences from the trial. Grouping $\Delta n$ by sign leaves a binary divergence and nonnegative conditional divergences, giving at least $\|\Delta n\|_1^2/(2\ln2)$. Since $1-t\bar D\ge G>0$, $D_*<D_0^{\rm flat}$ and $E_*>.059$, we have $|\bar D-D_*|\le|D-D_*|$. Also $C^+-C_*+(\bar D-D)E_*\le0$: this is equality on the regular branch and otherwise follows from $.087463-.08555829=.00190471<.059(4.61-4.563073965)=.002768636065$. Thus expansion gives
$$
 \mathcal J-\mathcal L\le t(\bar D-D_*)(E^o-E_*)+t[C^+-C_*+(\bar D-D)E_*]-R/\ln2
 \le t|\Delta D|\,|E^o-E_*|-R/\ln2 .
$$

**Bounding the product.** Let $r_j=v_{3+j}$, $\epsilon=(-1,-1,1,1)$ and $\theta_j=\gamma_j+\rho_jr_j$. Set
$$
 \mu=\frac{\epsilon\cdot\theta}{\epsilon\cdot r},\quad u=\theta-\mu r,\quad
 b=u_1-u_0,\quad c=u_2-u_1,\quad k=\frac{-b}{2(2-v_1-v_2)},\quad d'=(d_0,d_1,d_2,d_3)+(0,b-c,b,-c).
$$
Then $u-u_0\mathbf1=(0,b,b+c,-c)$. Substitute $\Delta s_j=l_{3+j}+r_j\Delta h_j$. Use $h_1+h_2=n_1+n_2-a/2$, $h_2-h_3=m-n_1-n_3$, $\sum\Delta s_j=l_9+l_{10}+(v_9-v_{10})\Delta m$ and $l_1-l_2=(2-v_1-v_2)\Delta a-2\Delta w$. Thus
$$
 \Delta D=d'\cdot\Delta n+\sum_j(\rho_j-\mu)l_{3+j}
 +\mu(l_9+l_{10})+k(l_1-l_2+2\Delta w)+(c+\mu(v_9-v_{10}))\Delta m .
$$
For $E^o-E_*$ the last four $l_i$ have coefficients $-L_7/2,-L_8/2,-L_9,-L_{10}$ and $\Delta m,\Delta w$ have coefficients $H_{10}-H_9,H_8-H_7$. Take maximum absolute coefficients within each block, using half the range of $d'$ since $\sum\Delta n_j=0$. This gives $|\Delta D|\le A_D\cdot Y$ and $|E^o-E_*|\le A_E\cdot Y$. With $Z(A)=\sum A_i^2/\omega_i$, weighted Cauchy bounds the product by $\sqrt{Z(A_D)Z(A_E)}\,R$. Section 8 verifies $(t\ln2)^2Z(A_D)Z(A_E)<1$ throughout. This proves the bound. In fact $R=0$ fixes $n,m,w,a,X$. Then $\Delta h$ is proportional to $\epsilon$, and $\Delta s_j=r_j\Delta h_j$ with zero sum forces $\Delta h=0$ since $\epsilon\cdot r\ne0$.

**Balancing.** Split $n_j$ into cells of mass $(n_j-h_j,h_j-s_j,s_j)$. Their anchor-zero and physical-zero bits are respectively
$$
 (0,U_j),\quad (1,V_j),\quad (1,1-V_j).
$$
Both marginals have mean $1/2$ by $\sum h_j=m+S^--S^+=1/2$. Also $0\le X\le1$. Evaluate $\mathcal L$ at $X=0,1$ on each unit cell, setting $(n_j,h_j,s_j)$ to $(1,0,0),(1,1,0),(1,1,1)$ respectively and all other entries zero. Use $S^+=s_1+s_2$, $S^-=s_0+s_3$ directly. Only affine functions are evaluated, so the cells need not satisfy the constraints. Group these 24 values by the two bits. If $C_{ab}$ bounds each group above, affinity and equality of opposite group masses give
$$
 \mathcal J\le \mathcal L\le\tfrac12\max(C_{00}+C_{11},C_{01}+C_{10}).
$$

## 8. Numerical certificate

Keep rational calculations exact or round operations outward on a $10^{-42}$ lattice. Use full intervals until the printed comparisons. Reduce positive log endpoints by powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding $2w^{121}/(121(1-w^2))$ above by the geometric tail. Divide by the interval for $\ln2$ and restore the exponent. Compute $2^x=\exp(x\ln2)$ by reciprocals for negative arguments. For $0\le y\le8$ sum $\exp y$ through degree 100, adding $2y^{101}/101!$ above since subsequent ratios are below a half. Use $(2^{x/4})^4$ for §3.8's log sums. Maximize endpointwise and bound absolute values by the larger absolute endpoint.

Each trial row starts with the table number. Divide the trial coordinates by $10^{14}$. Recover $n_3,h_3$ by the sums and $s_3=1/2-m+s_1+s_2-s_0$.
~~~
id X n0 n1 n2 h0 h1 h2 s0 s1 s2
0 19467107991831 39153600211793 14138485368814 21956894023138 21062134746430 8425629015377 9552450040136 17583833390646 6541460780614 7262005616063
1 19633824318284 39152963929749 14142095275816 21933538142558 18010480797521 5337183152322 12611787065635 15047374287916 4142244961880 9578828605028
2 19385979482690 39177788026577 14163610705219 21936311533769 20859210482986 8128994802928 9800701768317 17481596998931 6319833434380 7484173001061
3 19565660408424 39177185862464 14168209763279 21903364876561 18129949101970 5339740643753 12544600960051 15208711972606 4148480823881 9567531294690
~~~
All trials have positive $n_j$ and $a_i$ and $0<v_i<1$. After the ID, the first four columns give floors at scale $10^9$ for $D_*,E_*,\epsilon\cdot r,\mu$. The last four give ceilings of the group maxima at scale $10^{14}$.
~~~
id D E denominator mu 00 01 10 11
0 4402831626 59704019 -53778014 -538220408 91257427795647 85991131010234 109992089070257 104725792284838
1 4425593735 61258262 -55171942 -538871111 91250148823534 85959051155878 110024161973692 104733064306048
2 4392770648 59409101 -62762426 -583834671 91035146614155 86003341991672 109974673509529 104942868887044
3 4417618546 61071980 -64510132 -585207451 91023805366561 85963390425168 110014636629370 104954221687970
~~~
Round each coefficient upward to thousandths. Evaluate $Z$ on those rounded vectors and round upward to thousandths again. The rows give both vectors and both $Z$ bounds in thousandths, then the ceiling of $10^5(t\ln 2)^2 Z_DZ_E$ using these bounds and the actual $t\ln2$.
~~~
id AD1 AD2 AD3 AD4 AD5 AD6 AD7 AE1 AE2 AE3 AE4 AE5 AE6 AE7 ZD ZE cross
0 229 1297 0 539 324 458 399 0 0 384 779 33 32 0 9280 3007 40468
1 230 1297 0 539 325 460 399 0 0 387 793 34 33 0 9287 3086 41562
2 406 1742 0 584 585 812 647 0 0 382 779 33 32 0 18984 2992 82371
3 408 1744 0 586 586 815 648 0 0 386 793 34 32 0 19055 3078 85056
~~~

In table order the price ranges are $1.91279046,1.91279046,2.36027177,2.36027177$ and their squared maximum divided by four is $1.392720707064733225<2$. The symbol-zero means are $4.520661488,4.542088488,4.540223965,4.563073965$. The smallest price and (9) give $1<3.9613021\le\widehat D_r\le D_f=4.61<\min(6,1/t)$. We have $G=0.1990832174$, $B(.195)\le 0.986275<1$, $3f=1.24511247<1.25$ and $\lfloor10^{19}(\log(4/3)-f)\rfloor=92788438185$.

The largest opposite sum in printed units is $195983220080491$. The two other prices are $1+t(.087463)-.194G=0.97657321039198$ and $.805+t=0.97873466$. Thus $\psi_0=0.97991610040437$ suffices. For $M_0,M_1,V,B,W,p,Q$ of §§5 and 7.4 the floors at scale $10^{15}$ are
~~~
2154578748313062 4558264085275095 789163583549128 505403224524207 747161748571644 373345038692966 687028316533049
~~~
With $Q<Q_{\rm up}=0.68702831653325$ and $A_*=0.77366696537809$, exact outward-directed arithmetic gives
$$
 (1+t)A_*-z_*(1+t+(\psi_0+100/K)/2)-A_*Q_{\rm up}\ge 0.00000000000177643432>50/K. \tag{15}
$$
Here $2v(1+t)=6.28428919138491884<50$, $3z_*=0.67899910386573<.68$ and $\alpha-A_*=0.000000000001>0$. Since $2d/m\to z_*$, $h/m\to z_*/2$ and $N/m\to A_*$, (14) bounds the correction length by $2^{A_*m+o(m)}$. The root graph lists add at most $O(d)2^N=2^{A_*m+o(m)}$.

## 9. Protocol and bit costs

**Implementation.** Both servers preprocess deterministically for the public length, discarding the original after building the dictionaries. Store two-bit cells in layout, slice, then tensor order with suffix fastest, using prefix sums of array lengths and mixed-radix indexing. Absolute starting addresses are twice zero-based cell ranks. The client regenerates all public maps, embeds $i-1$ by §4.1 and constructs both whole lists before either reply. Send each count followed by the addresses, encoding any integer by ones for its binary length, a zero and those binary digits, with one digit at zero. Servers return the listed cells in order. The client sums products with private coefficients modulo 3. This is the requested bit on every tape by (1), §§3–4 and (10) as evaluated in §§5–7. Use the same read convention on fallback.

There is one message and reply per server, no hint or persistent client state. By §§3.4, 4.6 and 6.3 each ordered list law including length and repetitions is independent of the index. Filters and degrees in §7 use local or scheduled data. At fixed database and length the server's setup, all operations and probes, and its reply are deterministic given that query, proving complete one-server privacy.

**Storage and setup.** Layouts include all starts on the $1/K$ grid through $.194$, hence all required paths, and the bounded choices in §§3–4. A layout uses $2^{D-k}$ prefix slices, raw or Walsh bucket, the §3 dictionaries, and the §5 dictionaries of total size $O((K+1)2^N)$. This costs
$$
                     O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells, shared by all slots, tags, classes, degrees, candidate matrices and permutations of row labels. Only the common quotient and $H_\circ$ fix root storage coordinates. The width-zero cases, raw endpoints and root Walsh transform fit the same bound. Public parameters are regenerated, so the sum and maximum storage are $O(n)$ bits.

For each tensor factor transform full arrays by binary butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting on frequency intervals as needed. Preparation of the cells after public generation costs $2^m\operatorname{poly}(m)$ bit operations. Use transient indexed maps for ranks, slice offsets, permutations and inverses. The pivot screen costs $2^{2d+o(m)}$ after local choices. Public generation and checks in §§2–4 cost $2^{6d+o(m)}$ at root and $2^{3h+o(h)}$ per hidden split. Section 6 has $3r'\le1.25h$. Build covers by size, reindex to any support, and tabulate counts without scanning the suffix cube, in $2^{3\lceil N/16\rceil+o(m)}$ work. Including both servers gives $P=O(n^2)$.

**Client.** Charge that same public generation. The client draws the fair seeds and applies the matchings, tests candidates and computes private tag checks within §§4.2–4.3's work, with $2^{O(b\log b)}=m^{o(1)}$ bits in block-search counters. Charge all occurrence combinations. A root key specifies occurrence, candidate, scheduled class and profiles, tag, prefix, slot, bucket piece and layout. There are at most $2^{2d+o(m)}$ keys by $D+h=2d$. Allow $2^{4h+o(h)}$ operations per key before suffix expansion. Indeed slot assignment scans at most $2^k$ values. A split uses at most $2^{\ell+h'+o(h)}$ first guesses and $2^{3h+o(h)}$ work for all the §3.3 searches, including those done after fresh draws for each history. Every passing raw guess has an extension, so visiting raw prefixes at bounded depth costs at most subexponential overhead per leaf. Both split lists have length at most $2^{h+o(h)}$ by (8). Real graph assignments can scan $2^\ell$ pivots per prefix. Even testing all $2^{k+r'}$ bucket choices against all hidden entries fits the allowance. These bounds include inactive records, temporary tables and seeds. Thus all preliminary client costs fit $2^{.68m+o(m)}$ since $3z_*<.68$.

Skip empty products. Iterate cover products, intervals and subsets on side 1 after the deletions and filter. On side 2 generate exceptional subsets at each feasible pair of counts and enumerate the §6 solutions, always present by rank. This costs polynomial work per key, preliminary tuple and emitted address. This includes coefficients, random bits, signed binomials, addresses, temporary reads and writes, encoding and reconstruction. Per-address integers have $O(m+1)$ bits. With (14)–(15) this gives $L\le 2^{A_*m+o(m)}$.

**Online.** Each occurrence uses $O(m+1)$ communicated bits, including the count overhead up to one field per message, and two persistent bit probes. Parse, compute addresses, read and append answers in polynomial bit work per occurrence including counters and transient memory. Thus $T,C,U\le 2^{A_*m+o(m)}$ summed over both servers. Since $m=\lceil\log n\rceil+1$ and $\alpha-A_*=0.000000000001$ the claimed envelopes follow, including bounded fallback lengths. Their indices in claim order are $\alpha,1,\alpha,2,\alpha,\alpha$.
