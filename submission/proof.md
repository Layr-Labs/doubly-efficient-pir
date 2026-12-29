# Private retrieval with two kinds of quartets

## 1. Result and conventions

For every static $n$-bit database, $n\ge2$, and every index, we give a uniform two-server protocol with one query and reply per server. It recovers the bit on every random branch. Each noncolluding server's complete view has the same distribution at every index. The stateless client gets no hint. Simultaneously, in worst-case bit costs,
$$
 \alpha=\frac{9670959}{12500000}=0.77367672,\qquad
 T,C,U,L=O(n^\alpha)\ \text{each},\quad S=O(n)\ \text{also combined},\quad P=O(n^2).
$$
This bound has very large constants. We make no constant-probe claim.

**Contribution.** A retained control lets a group of four use just two inherited selector bits. The number of controls is limited by the source positions that must remain available for deferral. We now fill additional groups with three inherited bits each and test their origins on predecessor inputs. The two kinds use one selector and one inherited width budget. A common flag calculation bounds both. We count whole tags with their legal guesses before averaging the predecessor inputs. This permits removal of the late pairs and restores the spare sites to the third pivot.

FLYING-SNUFALUF used OpenAI Codex for research, checks and writing. We combine our ordered controls (0608f8aa) with our sequential quartets and spare sites (11dd5e08, c1832256). We use newjordan's two site classes and two-slope envelope (4d22bddc), our earlier sorted-pair framework (ad2522ce) and the balance refinement of carni-ships (e5b01c41). The controlled selector originated in our unscored fde71d46. Henzinger and Ragavan (EUROCRYPT 2026) use finite differences. Here the dictionaries store Walsh projections. All arguments are included.

Indices are binary vectors, identified with sets. Addition, dot products and matrices on indices use $\mathbb F_2$. Write $|x|$ for weight, use binary logs unless marked $\ln$, and put $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity. All decimals are exact. Fix
$$
 K=10^{20},\quad Q_0=2^{50},\quad Q_{\rm ph}=2^{160},\quad
 A_*=0.7736767122,\quad z_*=1-A_*,\quad f=.41503749.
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
   C_*=.087463,\quad e_1=0.06,\quad \delta_2=0.0325 \tag{8}
$$
for every required $0<w\le.195$, up to $o(1)$. Here $1<\widehat D\le\widehat D+\delta_2<\min(6,1/t)$ and $B(.195)<1$ by §8, with one price for the slot. Since $B$ is continuous piecewise linear, a step of at most $.195/K$ changes it by less than $2/K$. Section 3.4 supplies the padding and dummy laws.

For a start $e_0\in[0,.194]$ on the $1/K$ grid divide $[e_0,.195]$ into $K$ equal steps. Place independent splits at all positive points including a positive start. Use the path of §1. Each neighboring difference fits its left rates plus $10/K$ in both components by concatenation. Use the start rates also for the first actual split operands if $e_0=0$. We charge the initial raw operand separately. The final pair fits $(.805,1)$. Positive points are at least $.195/K$ and layouts range over boundedly many choices at each length. Each path uses $O(2^h)$ stored cells per side.

## 4. Root projection with private sorted pairs

Section 4 in root.md constructs the embedding, fixed coordinates, paired orders and schedules with profile bound (P). The answer is one side-2 graph minus the corrections (10). In a paired correction side 1 has the affine shift $X(q)$, and side 2 has $Y$ supported on the shared set $S$. The class fixes $k,\widehat D$ and the two profile counts. The predictor pattern is used only on side 2.

## 5. Folded suffix lists

For $s=|S|$ the target is $e_{w+Y}$ on $N$ bits. Side 1 uses $w$ and side 2 uses $Y$, supported on $S$. Both know $S$. Fix $\lambda=0.4675553864$, $\eta=0.2104995970$, $t=0.1731349736$ and $v=2.6797733590$.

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

For synchronized first pieces use $(1-e,B(e)-\nu)$ throughout. This covers (12) and the initial raw shifts still on top since each unsynchronized ending costs at most $W_j$ pairs with $1-\Delta_j<1-e$. Since $B$ has slope at least $\widehat D>1$ everywhere, $B(w)-w$ is strictly increasing, so $d_j+\Delta_j=e$ gives $B(d_j)+\Delta_j\le B(e)$ on synchronized endings. Start rounding costs at most $6/K$ beyond §3's $10/K$ since $B$ has slopes below $6$. Unsynchronized differences start at zero, so their own raw operands fit directly.

Treat the top as $\Delta=0$ and write $g(w)=tB(w)-w$. By (8) all slopes of $g$ lie in $(-(1-t),0)$. For $w,\Delta\ge0$ with $w\le.195$ and $w+\Delta\ge e$, first suppose $w\ge e$. Then $g(w)-(1-t)\Delta\le g(w)\le g(e)$. If $w<e$, then $g(w)-g(e)\le(1-t)(e-w)\le(1-t)\Delta$. Hence the first rate plus $t$ times the second before additions is at most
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

For each of the price tables separately, suppress the superscript in §4.4. With $d=(d_j)_j$ locally put $D_J=d\cdot n+\rho\cdot s+\gamma\cdot h$, $\bar D=\min(D_J,D_f)$, $G_1=1-tD_f$ and $G_2=1-t(D_f+\delta_2)$. Then $\widehat D$ is the maximum of the clipped prices, and $B(w)=\max(C_*+\widehat D w,\,C_*-\delta_2 e_1+(\widehat D+\delta_2)w)$. Since all slopes of $g$ lie in $(-1,0)$ and the grid gives $e\ge\min(.194,E)-1/K$ up to vanishing errors, in the limit we have $g(e)\le g(\min(.194,E))+1/K$. If $E\le.194$, substituting the bounds on $e,\nu$ in §7.3 gives an upper price equal to the maximum over the tables and both linear branches $s\in\{1,2\}$ of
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
At our trials $x_*\in[0,1]^{10}$, $D_J(x_*)<D_f$, $E(x_*)>0$, all ratios $v_i=b_i(x_*)/a_i(x_*)$ are interior and the masses for divergences are positive. The trial need not be a feasible count table. The tangent inequalities use only these domain conditions at the trial, and the mass bounds at the point being bounded. Put $l_i=\Delta b_i-v_i\Delta a_i$. Define $R$ by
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

Index each trial by the table $r$ of §4.4 followed by the branch $s=1,2$. Use $\delta_1=0$ and $G=G_s$. The trial coordinates are exact decimals.
~~~
id                  X                 n0                 n1                 n2
01 0.1936481244213693 0.3916337067633234 0.1412019551531825 0.2197140875211120
02 0.1961441231666160 0.3916254442461808 0.1412524877168054 0.2194031996017502
11 0.1936930665515627 0.3917006689216713 0.1413032455262939 0.2196431895377318
12 0.1962088874915148 0.3916912644113583 0.1413582044235002 0.2192814047375538
21 0.1937882411529298 0.3920051830617660 0.1415999614348768 0.2195542066590660
22 0.1963598145847869 0.3919999918058339 0.1416681682117586 0.2190843061037327
~~~
~~~
id                 h0                 h1                 h2                 s0                 s1                 s2
01 0.2215134919951424 0.0953801154440182 0.0845779065565312 0.1848094070559953 0.0740906531783950 0.0643232324367470
02 0.1722424327722460 0.0456558412230539 0.1339344790709634 0.1438508023719572 0.0354516549158850 0.1017303376173903
11 0.2281705794538749 0.1018263493309429 0.0780183548828903 0.1904843454747054 0.0790824338746303 0.0593453918057960
12 0.1828270600752656 0.0559061668070319 0.1234838851597376 0.1528057251557607 0.0433951881301221 0.0937938585230432
21 0.2375733302919590 0.1106676088818327 0.0689648944394001 0.1987146777151682 0.0858773890947419 0.0525249780914592
22 0.1991205823137358 0.0713612376879485 0.1076267705659168 0.1667847819603835 0.0553226213568134 0.0818228604307968
~~~

**Exact interval procedure.** Enclose every operation outward on a $10^{-42}$ lattice. Reduce positive logarithm endpoints by powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding the geometric tail bound $2w^{121}/(121(1-w^2))$ above. Divide by the interval for $\ln 2$ and restore the exponent. Compute $2^x=\exp(x\ln2)$ at endpoints, taking reciprocals for negative arguments. On $0\le y\le8$ sum $\exp y$ through degree 100, adding $2y^{101}/101!$ above since the next ratios are below a half. Use $(2^{x/4})^4$ for the log sums in §3.8. Use maxima of the respective endpoints for maxima, the larger absolute endpoint for norm bounds, and exact rational arithmetic in (15). Keep the full enclosures until the final comparisons.

### Evaluated enclosures for §§7.6–8

In every trial $n_j>0.141201$, $a_i>0.045655$ and $0.170865<v_i<0.837607$. Write $D=D_J(x_*)$, $g=\nabla\mathcal J(x_*)$ and $L_i=\log((1-v_i)/v_i)$. For each affine quantity $u$ of §7.5, $\partial_k u=u(x_*+e_k)-u(x_*)$. Thus the row for $l_i$ has entries $\partial_k b_i-v_i\partial_k a_i$. Differentiate the nonlinear terms by
$$
 dF=-\log(1-v_i)\,da_i+L_i\,db_i,\qquad
 dD_2(y\Vert p)=\log\frac{y(1-p)}{(1-y)p}\,dy,\qquad
 dD_2(n\Vert\pi)=\sum_j\log(n_j/\pi_j)\,dn_j.
$$
The last identity uses $\sum dn_j=0$. Hence
$$
 g_k=tf\partial_k\mathcal M-(1-t(D+\delta_s))\beta_k+tE d_k-\partial_k\mathcal P,\qquad
 \beta_k=\partial_k E,\quad d_k=\partial_k D_J .
$$
Form $R$ by summing the weighted outer products in §7.6 and dividing by $\ln 2$. Start $A=R-dd^\top/32-\beta\beta^\top/4$. In the displayed order record $q_k=A_{kk}$ and replace every remaining $A_{ij}$ by $A_{ij}-A_{ik}A_{kj}/q_k$ for $i,j>k$. For example,
$$
 \beta_X=(L_7-L_8)/4,\qquad q_X=(tf/2+G/4)/\ln 2-\beta_X^2/4,\qquad
 g_X=tf(L_1+L_2)/4-(1-t(D+\delta_s))\beta_X.
$$

Each integer $c$ at scale $s'$ certifies $c\le10^{s'}y<c+1$ for its quantity $y$, including negative entries. Use $s'=9$ for pivots $q$, $18$ for gradients $g$ and their one-norm $N_g$, and $15$ for all other entries. Both interval endpoints give the same scaled floor. In each column labeled by trial, $M,P,J$ denote $\mathcal M,\mathcal P,\mathcal J$ at that point.

~~~
k         q01        q11        q21
X   104056076  104047468  104027795
n0 3643929517 3616428998 3549478406
n1 3212927870 3210710445 3202638294
n2  456743518  454982520  448660791
h0 1164656752 1141268193 1083255173
h1  510727248  499684269  470207813
h2  588261390  576977093  540321720
s0  258640511  251662546  216637931
s1 1016041365 1003874443  953243528
s2     285046     341476     446001
~~~

~~~
k    g01   g11  g21
X      6   -72  -83
n0 -2304   410  841
n1  -870  1066 -580
n2 -3040  1334  277
h0  2014 -1574   96
h1  1715 -1726  157
h2  5180 -2647 -267
s0  1407   402 -683
s1 -2048   301   96
s2 -2605   -71   98
~~~

~~~
value              t01              t11              t21
D     4408701357856738 4409544013926969 4411703290089456
M      707340356453841  707202762933386  706869877130223
E       58860778068238   58848943898283   58861253946621
P         224342517932     224759134797     220163410248
J      979956446890927  979957529953258  979957298404310
Ng               21190             9604             3178
J+Ng   979956446890948  979957529953268  979957298404313
~~~

~~~
k         q02        q12        q22
X   101409352  101395920  101362510
n0 3629978643 3602442197 3535396551
n1 3211513829 3209271489 3201135574
n2  456665043  454900023  448565792
h0 1161674997 1138272230 1080174728
h1  510049175  498920539  469202255
h2  587835983  576477194  539598551
s0  257988531  250998064  215999744
s1  962887862  950405317  898723188
s2     297708     356115     458230
~~~

~~~
k    g02  g12  g22
X     44  -77  -87
n0   190  113  712
n1 -1312 -283  -22
n2 -1016  -85  491
h0  1206  284 -929
h1  1010  198 -770
h2  1992  189 -996
s0  -268   36  584
s1   386 -359 -284
s2   363  -74 -658
~~~

~~~
value              t02              t12              t22
D     4410472554622080 4411636104705269 4414640730510983
M      714743210676897  714624683313566  714328353493029
E       61175231136433   61178487856245   61231199930144
P         233809528058     235808468046     234268283925
J      979956473033523  979957529953118  979957475902734
Ng                7788             1697             5531
J+Ng   979956473033530  979957529953120  979957475902740
~~~

~~~
suffix            floor
M0     2154837252392042
M1     4564685364106222
V       789629343124276
B       506332798205755
W       747819542096076
p       373238371998881
Q       686625086639125
~~~

Thus $D_J(x_*)<D_f$ and $E(x_*)>0$ throughout. All 60 pivots are at least $0.000285046>0$, proving positive definiteness by completing squares. Summing the larger absolute endpoints of the printed gradient intervals gives upper bounds $(21194,7794,9608,1703,3184,5536)\cdot10^{-18}$ in trial order. The full-precision sums $J+N_g$ are below $0.979957529953269$ in every trial.

The table ranges are $1.75567045, 1.97183281, 2.40626763$. We have $D_f=4.57135328$, $G_1=0.208538870550926592$ and $G_2=0.202911983908926592$. All slopes of (8) are between $4.11653924$ and $4.60385328$ inclusive, with $1<4.11653924$ and $4.60385328<\min(6,1/t)$. We have $B(.195)\le 0.9832643896<1$, $32t^2<1$ and $0.0000000092788438185<\log(4/3)-f<0.0000000092788438186$. The two alternative prices are exactly
$$
 1+t(C_*-\delta_2 e_1)-.194G_2=0.975440366119125041152,\qquad .805+t=0.9781349736 .
$$
Hence $\psi_0=0.97995752995328$ suffices. With $Q<Q_{\rm up}=0.68662508663914$ we obtain
$$
 (1+t)A_*-z_*(1+t+(\psi_0+100/K)/2)-A_*Q_{\rm up}=0.0000000004966569576943383561>50/K. \tag{15}
$$
Since $2d/m\to z_*$, $h/m\to z_*/2$, $N/m\to A_*$ and $2v(1+t)=6.2874716975288966448<50$, (14) bounds total correction length by $2^{A_*m+o(m)}$. The root graph lists add at most $O(d)2^N=2^{A_*m+o(m)}$.

## 9. Protocol and bit costs

**Implementation.** Both servers preprocess deterministically for the public length, discarding the original after building the dictionaries. Store two-bit cells in layout, slice, then tensor order with suffix fastest, using prefix sums of array lengths and mixed-radix indexing. Absolute starting addresses are twice zero-based cell ranks. The client regenerates all public maps, embeds $i-1$ by §4.1 and constructs both whole lists before either reply. Send each count followed by the addresses, encoding any integer by ones for its binary length, a zero and those binary digits, with one digit at zero. Servers return the listed cells in order. The client sums products with private coefficients modulo 3. This is the requested bit on every tape by (1), §§3–4 and (10) as evaluated in §§5–7. Use the same read convention on fallback.

There is one message and reply per server, no hint or persistent client state. By §§3.4, 4.6 and 6.3 each ordered list law including length and repetitions is independent of the index. Filters and degrees in §7 use local or scheduled data. At fixed database and length the server's setup, all operations and probes, and its reply are deterministic given that query, proving complete one-server privacy.

**Storage and setup.** Layouts include all starts on the $1/K$ grid through $.194$, hence all required paths, and the bounded choices in §§3–4. A layout uses $2^{D-k}$ prefix slices, raw or Walsh bucket, the §3 dictionaries, and the §5 dictionaries of total size $O((K+1)2^N)$. This costs
$$
                     O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells, shared by all slots, tags, classes, degrees, candidate matrices and permutations of row labels. Only the common quotient and $H_\circ$ fix root storage coordinates. The width-zero cases, raw endpoints and root Walsh transform fit the same bound. Public parameters are regenerated, so the sum and maximum storage are $O(n)$ bits.

For each tensor factor transform full arrays by binary butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting on frequency intervals as needed. Preparation of the cells after public generation costs $2^m\operatorname{poly}(m)$ bit operations. Use transient indexed maps for ranks, slice offsets, permutations and inverses. The pivot screen costs $2^{2d+o(m)}$ after local choices. Public generation and checks in §§2–4 cost $2^{6d+o(m)}$ at root and $2^{3h+o(h)}$ per hidden split. Section 6 has $3r'\le1.25h$. Build covers by size, reindex to any support, and tabulate counts without scanning the suffix cube, in $2^{3\lceil N/16\rceil+o(m)}$ work. Including both servers gives $P=O(n^2)$.

**Client.** Charge that same public generation. The client draws the fair seeds and applies the matchings, tests candidates and computes private tag checks within §§4.2–4.3's work, with $2^{O(b\log b)}=m^{o(1)}$ bits in block-search counters. Charge all occurrence combinations. A root key specifies occurrence, candidate, scheduled class and profiles, tag, prefix, slot, bucket piece and layout. There are at most $2^{2d+o(m)}$ keys by $D+h=2d$. Allow $2^{4h+o(h)}$ operations per key before suffix expansion. Indeed slot assignment scans at most $2^k$ values. A split uses at most $2^{\ell+h'+o(h)}$ first guesses and $2^{2h+4\ell+o(h)}$ work for the §3.3 searches including the search after (B). Apply these per history as specified there. Every passing raw guess has an extension, so visiting raw prefixes at bounded depth costs at most subexponential overhead per leaf. Both split lists have length at most $2^{h+o(h)}$ by (8). Real graph assignments can scan $2^\ell$ pivots per prefix. Even testing all $2^{k+r'}$ bucket choices against all hidden entries fits the allowance. These bounds include inactive records, temporary tables and seeds. Thus all preliminary client costs fit $2^{.68m+o(m)}$ since $3z_*<.68$.

Skip empty products. Iterate cover products, intervals and subsets on side 1 after the deletions and filter. On side 2 generate exceptional subsets at each feasible pair of counts and enumerate the §6 solutions, always present by rank. This costs polynomial work per key, preliminary tuple and emitted address. This includes coefficients, random bits, signed binomials, addresses, temporary reads and writes, encoding and reconstruction. Per-address integers have $O(m+1)$ bits. With (14)–(15) this gives $L\le 2^{A_*m+o(m)}$.

**Online.** Each occurrence uses $O(m+1)$ communicated bits, including the count overhead up to one field per message, and two persistent bit probes. Parse, compute addresses, read and append answers in polynomial bit work per occurrence including counters and transient memory. Thus $T,C,U\le 2^{A_*m+o(m)}$ summed over both servers. Since $m=\lceil\log n\rceil+1$ and $\alpha-A_*=0.0000000078$ the claimed envelopes follow, including bounded fallback lengths. Their indices in claim order are $\alpha,1,\alpha,2,\alpha,\alpha$.
