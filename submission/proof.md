# Private retrieval with two sources of control bits and sequential tests

## 1. Result and conventions

Let $\alpha=7736919/10000000=0.7736919$. For every integer $n\ge2$, static $n$-bit database and $i\in[n]$, the scheme below retrieves bit $i$ in one round from two noncolluding servers. It has perfect correctness on every random branch and perfect privacy of each server's complete view. The client has no setup hint or previous state. One uniform choice gives, in the worst case,
$$
 T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2).
$$
These are growth bounds with very large constants. There is no absolute constant probe claim.

**Sources and new results.** This builds on our ad2522ce-535d-4456-b87f-36e8e103b51a (index 0.773699), which used sorted row pairs and selection by inherited bits. We also draw on our 5b796a25 and unscored e2cce81e, and the earlier line through 73e53ecf, 420bb17b, 49389752, 364c3d7b, cf7420a0, 7ee6d636, 3629877d, 70d19495, carni-ships' ee2eeb86 and 9b6fd716. Henzinger and Ragavan (EUROCRYPT 2026) recover derivatives from nearby values. Here we read Walsh projections in shared dictionaries. The new hidden construction uses controls from two sources. A control test can use earlier control inputs. Splitting at the first nonzero input bounds the exceptional contribution even for a highly uncertain label. We price the two sources separately using their observed flag fractions. An affine bound on the resulting allocation and a chord on a single empirical proportion allow eight simultaneous supporting tables in the outer proof. All arguments appear here and in the three companion files, without reliance on any earlier verdict. Building directly on FLYING-SNUFALUF's adc56be9-de1a-4843-8d41-7fe0ef4f7ab4 (193423/250000 = 0.773692) and carni-ships' ee2eeb86-de90-47e2-b5be-655daa5c3fba (0.7742718), this refinement sets per-range pivot capacity bounds eta_*=0.8322 in range A and eta_*=0.8266 in range B (respecting 1-eta_* >= 2*a_2 in each range), unlocking a uniform -0.000048 shift across all eight cost tables D^(0..7) and tightening psi_0 from 0.980228759 to 0.980228269. Submitted by carni-ships with AI assistance.

Use binary spaces for indices and binary arithmetic for matrices and shifts. A binary vector also denotes its support, $|x|$ its weight. Write $\log=\log_2$, $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity at the ends, $I(x)=1-H((1+x)/2)$. All decimals are rational. Fix
$$
 K=10^{20},\quad Q_0=2^{50},\quad Q_{\rm ph}=2^{160},\quad
 A_*=0.77369189,\quad z_*=1-A_*,\quad f=0.41503749.
$$
Use public lexicographic orders (first optimizer for ties), contiguous blocks longer first, binary integer encoding and fresh independent fair bits unless reuse is specified. All public choices are computed from the input length. Test dimensions before use. If $d,h$ at the root or $d',\ell$ of a required split are nonpositive, or a required dimension, count or construction test fails, use the public full-list protocol for that whole input size. In this fallback alone each server keeps one uncoded two-bit field cell per database bit. Each query lists all starting addresses $0,2,\ldots,2n-2$ in order. Each reply gives all requested cells and the client takes its bit. Discarding a failed candidate label as part of the public selection is allowed. Whole-size fallback is triggered by failure of the required construction or surviving capacity. Zero bucket widths and zero uncertainty are allowed. Perform all fallback tests on the public parameters alone before generating any query, including the length bound on window error in §4. This includes testing every required rank and load cap and checking that at least $2^l$ root embedding pairs survive. For the private checks of §4.3, test the public sufficient bounds for the entire slab, without scanning permutations. Never base fallback on a private index, mask or activity choice. An empty local class schedule simply makes that window inactive with a dummy graph. Below we prove eventual success of all tests. The grids have fixed finite sizes, independent of $n$. A slot is a position in a public schedule. The client can disable its contribution by assigning zero coefficients.

**Linear reads.** Data start as $0,1$ and all dictionary cells and linear combinations use $\mathbb F_3$ with two bits per element. Write $e_q$ for the functional returning the entry at $q$. A list consists of ordered addresses in a fixed dictionary of linear forms. The client alone assigns coefficients. Zero coefficients and repeated addresses incur the full charge. A split of a functional is a sum of two such combinations, one on each side, exact for all coins. For a private split the marginal law of each ordered list is independent of the target. Tensor products use the corresponding Cartesian dictionary, lists and product coefficients, so identities hold on arbitrary arrays by linearity.

On $b$ binary coordinates write $\chi_\beta(x)=(-1)^{\beta\cdot x}$. The unnormalized Walsh transform at $\beta$ is the row $\chi_\beta$ applied to the array. Orthogonality by pairing gives $e_x=2^{-b}\sum_\beta\chi_\beta(x)\chi_\beta$ in $\mathbb F_3$, where 2 is invertible. In particular for target $(a,s)$ and a matrix $A$ mapping pivot to suffix of length $N$, reading the Walsh rows $(A^\top\beta,\beta)$ with coefficients $2^{-N}\chi_\beta(s+Aa)$ gives
$$
 \sum_q e_{(q,s+A(q+a))}. \tag{1}
$$
The list is determined by $A$ alone. This allows dummy projections with all coefficients zero.

**Paths.** For independent private splits $A_j+B_j=e_x$ include endpoints $(e_x,0)$ and $(0,e_x)$ represented on the appropriate side by full raw lists. The differences $J_j=A_j-A_{j+1}=B_{j+1}-B_j$ sum to $e_x$ and each has a representation on either side by concatenating the neighboring lists. The zero operand needs no reads. Within one side shared lists can be repeated deterministically. The law follows from independence of the original splits. We will sometimes publicly filter the initial raw list while keeping its true term or multiplying the whole expression by zero. Only coefficients can depend on which slots are real.

## 2. Common coordinates and simultaneous multiplicity control

### 2.1. An extension with surplus columns

Use the following for a root pivot of length $2d$, and with local primed notation at each first hidden pivot. Put
$$
 \tau=\lceil d^{2/3}\rceil,\quad r_0=(2\tau+1)\lceil\log(2d+1)\rceil,\quad
 h_0=d+\tau+r_0,\quad h=h_0+\lceil\sqrt d\rceil,\quad D=2d-h.
$$
Use integer comparisons for all ceilings. The candidate slab $||a|-d|\le\tau$ has fraction $1-o(1)$ of the cube by Chebyshev with variance $d/2$. Root screening in §4 will remove only another $o(1)$ fraction before the root procedure.

The rest of this subsection describes the basic local construction for §3. The root will use the same lengths and rank formulas with the two spaces in §4. For each candidate form a rank-$h_0$ matrix $T_a^0$ checking its ones by coordinate rows. Add $r_0$ parity rows zero on those positions. Outside them start with $I_{r_0}$ and take subsequent columns outside all sums of at most $2\tau-1$ earlier outside columns. There are fewer than $(2d+1)^{2\tau}<2^{r_0}$ forbidden sums, enumerable in $2^{o(d)}$ work. The last column of any nonempty dependency of size at most $2\tau$ would violate the construction. Complete to rank $h_0$ by independent coordinate rows.

Choose a binary $2d$ by $h$ matrix $R$ greedily, minimizing the conditional expectation of a sum under independent uniform completion. Include the indicator that $R$ lacks column rank and the average over candidate labels of the number of nonzero left-kernel vectors of $T_a^0 R$. The initial sum is at most $2^{h-2d}+2^{h_0-h}=o(1)$ by counting nonzero kernel vectors.

Given $j$ columns the column-failure probability is one on a dependent prefix, else $1-\prod_{i=j}^{h-1}(1-2^{i-2d})$. For any of the left kernels with $s$ rows and prefix rank $r$ the conditional count is $(2^{s-r}-1)2^{j-h}$. Try every possible next column and take a minimizer. The final sum is at most its initial value, hence $R$ has full column rank. Retain labels with the required full row rank after $T_a^0$. The basic local procedure retains $1-o(1)$ of its entire cube. In the mixed ranges of §3 this matrix selection is replaced by a list covering all slab anchors.

Extend each successful $T_a^0$ by coordinate rows to an $h$-row $T_a$ with $T_aR$ invertible, possible since the physical rows of $R$ span the row space. The fiber $\mathcal G_a=\{p:T_a(p+a)=0\}$ consists of supersets of $a$ and contains no other slab word. Indeed any such word could add only $2\tau$ ones. Fix a complement $Z$ with basis $[Z\mid R]$. Projection $\pi$ onto its $D$ base coordinates along $R$ is injective on the fiber since any difference $R b$ there has $T_aR b=0$.

### 2.2. One integer moment for many load tables

Here is a deterministic construction lemma used for both quotient buckets and tag profiles. In a given use let $b$ bound each argument dimension and the number of column steps. Each constraint has its own load table. The random trials across tables may be arbitrarily correlated. A constraint has arguments $(x,z')$ in binary spaces $\mathcal X,\mathcal Z$ of total dimension at most $b$ and starts with a zero-one load. Each step either leaves a table alone or doubles it by
$$
 L^+(x,z')=L(x,z')+L(x+v,z'+s).
$$
Here $s$ is fixed given the step and past choices, while $v$ is uniform in $\mathcal X$ for a uniform trial. In the basic form assume that the final mean over $x$ for each $z'$ is at most one. The number of pairs (table, $z'$) is at most $2^{2b}(b+1)^8$ in our uses. Set $q=\max(2,\lceil\sqrt b\rceil)$.

For fixed $z'$ write $m_i=\mathbb E_x L^i$, $\lambda=m_1$, $F(t)=1+2^q t$ and
$$
 D_{z'}=m_q/(\lambda F(\lambda)^{q-1}),
$$
zero when $\lambda=0$. Primes on moments refer to $z'+s$. With $M=\max(1,D_{z'},D_{z'+s})$, interpolation by Hölder gives
$m_i\le\lambda M^{(i-1)/(q-1)}F(\lambda)^{i-1}$ for $1\le i\le q$. In the average over $x,v$ the two $\mathcal X$ arguments are independent. Mixed terms of the $q$th power therefore sum to at most $(2^q-2)M\lambda\lambda'F(\lambda+\lambda')^{q-2}$. Pure terms sum to at most $M(\lambda F(\lambda)^{q-1}+\lambda' F(\lambda')^{q-1})$. Since
$$
 F(\lambda+\lambda')^{q-1}-F(\lambda)^{q-1}\ge 2^q\lambda' F(\lambda+\lambda')^{q-2}
$$
by factoring the difference, the new expected ratio is at most $M$. The denominator uses the new mean $\lambda+\lambda'$, the same for every trial.

Let $S$ sum $2+\lceil D_{z'}\rceil$ over all tables and $z'$. Then $\mathbb E S^+\le2S$ since $3+M\le4+D_{z'}+D_{z'+s}$. At step $j$ (number of columns chosen) minimize $S_j/(2^j S_0)$ plus the conditional expectation of any specified nonnegative price of initial mean at most one. Omit empty summands. The resulting sum never exceeds two. Where we require independent successive columns in a $D$-dimensional space, there is no added price, and we minimize outside the previous span instead. This costs at most a cumulative factor
$\prod_{i=1}^D(1-2^{-i})^{-1}\le32/9$
by retaining the first two factors of the product and bounding the rest below by $1-\sum_{i\ge3}2^{-i}$.

In either use $S_{\rm end}\le 8\cdot 2^b S_0$. Since $S_0\le3\cdot 2^{2b}(b+1)^8$, final loads obey
$$
 L(x,z')^q\le 2^b\,8\cdot2^b S_0(1+2^q)^{q-1},
 \qquad L(x,z')\le S(b)=2^{32q}=2^{o(b)}.
$$
The last bound follows by taking logs and using $\log(b+1)\le b\le q^2$. This proof counts representations even with repeated columns. All loads have $O(b+1)$ bits. Each moment and ceiling is computed separately by polynomial-bit arithmetic per table point. Summing the rounded integers avoids a common denominator over exponentially many ratios.

We will also need the following version without a bound on that final mean. If it is $\mu$ at one deterministic argument, the same proof through the estimate on $S_{\rm end}$ gives
$$
 L^q\le 2^b\,8\cdot2^b S_0\,\mu(1+2^q\mu)^{q-1}
 \le2^b\,8\cdot2^b S_0(1+2^q)^{q-1}\max(1,\mu)^q.
$$
The step calculation imposed no upper bound on intermediate means. This proves $L\le S(b)\max(1,\mu)$ with the same choice procedure and arithmetic.

**Quotient application.** For each requested width $k_t\le D$ and anchor $a$ take a possibly empty set $\mathcal S_{a,t}\subseteq\mathcal G_a$ with
$$
 2^{k_t}|\mathcal S_{a,t}|\le2^D. \tag{2}
$$
Take the indicated lemma parameter $b$ and one indicator of $\pi\mathcal S_{a,t}$ in $\mathbb F_2^D$ for each constraint with a trivial $\mathcal Z$. Build one ordered basis of the quotient by §2.2, using each new column as $v$ until the first $k_t$ columns are complete, then freezing that table. Its final mean is $2^{k_t-D}|\mathcal S_{a,t}|\le1$. If $V_t$ is the lift under $Z$ of the first $k_t$ directions, each coset of $V_t+\operatorname{im}R$ meets the set in at most $S(b)$ words by the load bound and injectivity. Same-width layouts always use the same basis. Construction costs and counts are given at the applications. For a projected set without injectivity one uses its indicator of distinct images, bounding the number of distinct projected points on each coset. Width zero works directly even when the original set has more words than the quotient.

### 2.3. A projection in these coordinates

Consider an array with $2d$ pivot bits and $N$ suffix bits supported on retained pivot labels, with the target label also retained. Write pivots $Z q_0+R q_1$ with lengths $D,h$. For a target pair $(a,s)$ with $a=Za_0+Ra_1$ set
$$
 M_a=(T_aR)^{-1}T_a Z,\qquad c=M_a a_0+a_1.
$$
Let $G$ be a public $N$ by $h$ binary matrix. Choose independent uniform $y$ and $E$ of dimensions $N$ and $N$ by $D$. Take an additional $N$ by $h$ matrix $D_0$, either zero or fresh uniform as specified. Set
$$
 r=s+y+Ea_0,\quad \Delta=D_0+\operatorname{diag}(y)G,\qquad
 A=[E+\Delta M_a\mid \Delta].
$$
Apply (1) in this basis at $((a_0,a_1),s)$. With tag $u=q_1+M_a q_0+c$, its suffix at pivot $(q_0,q_1)$ equals
$$
 X+y\mathbf1_{S},\qquad X=r+E q_0+D_0u,\qquad S=\{i:(Gu)_i=0\}. \tag{3}
$$
The reference pivot $p=Z q_0+R(q_1+u)$ belongs to $\mathcal G_a$. At $u=0$ the sole possibly nonzero input term is exactly the target. Recover it by subtracting the contributions for $u\ne0$ from the projection.

For a layout let $k=\dim V_t$. Use the ordered quotient basis moved cyclically to put its first $k$ directions last. This gives a complement $Z_t=Z U$ ending in a basis of $V_t$, where $U$ is invertible. Write $q'_0=(b,g)$ with lengths $D-k,k$ and the other coordinate as $\gamma$ of length $h$. Thus $q_0=U q'_0$, $q_1=\gamma$. Put $M_t=M_aU$. The formulas become
$$
 u=\gamma+M_t(b,g)+c,\quad p=Z_t(b,g)+R(\gamma+u),\quad
 X=r+EU(b,g)+D_0u. \tag{4}
$$
In particular the reference pivot and tag do not change with the basis. With $b$ fixed, distinct $g$ give distinct $p$ because of independence modulo $R$, all in the same coset of $V_t+\operatorname{im}R$. In range H of §3 the corresponding bound is $S(2\ell)$ choices of $g$ for a fixed projected set. The mixed ranges of §3 use (3) directly before the different bucketing described there. This applies whether we fix $\gamma$ and solve for $u$ or the reverse.

## 3. Hidden coordinate split

The companion files `hidden.md` (algorithm) and `rates.md` (counts) prove §3 in full, using §§1–2 above. Here is its interface. In the root correction use the physical coordinates from §4 and write the resulting hidden index as $\zeta\in\mathbb F_2^h$. Use the scheduled price $\widehat D$ of §4. The raw side uses a four-symbol pattern available on that side alone. The extra graph-side padding for this asymmetry is specified in hidden.md §3.4. When its support and target conditions hold the hidden split gives an exact private split of $e_\zeta$ on the supported arrays with worst-case rates
$$
 (1-w,B(w)),\qquad B(w)=C_*+\widehat D w,\quad C_*=.087463 \tag{8}
$$
for each required $0<w\le0.195$, allowing $o(1)$ in rates. Here $4<\widehat D<4.59$, $B(.195)<1$ and the same $\widehat D$ applies to the entire slot. Dummy generation has the same respective marginal list laws.

For a start $e_0\in[0,0.194]$ which is a multiple of $1/K$, divide $[e_0,0.195]$ into $K$ equal steps. Place independent splits at every positive grid point, including a positive start, between the raw endpoints of §1. A difference between neighboring splits fits the rates at its left point plus $10/K$ in each component by concatenation. At the first piece these rates at $e_0$ cover the first actual split operands even if $e_0=0$. Charge its initial raw operand separately in §7. The final pair fits $(0.805,1)$. Every positive parameter $w$ is at least $0.195/K$ and for fixed $h$ the possible window lengths and numbers of path points come from sets of bounded cardinality. The rate estimates are uniform in the changing public parameters as shown in §3. Each path has $O(2^h)$ dictionary cells per side.

## 4. Root projection with private sorted pairs

The companion `root.md` gives §4 in full. It constructs the data embedding, fixes the storage coordinates, specifies the two coupled orders, and proves the tag counts (P) used below. The client recovers the answer from one root graph on side 2 by subtracting its signed corrections (10) in the fixed storage coordinates. A list may contain dummy copies. In each paired correction $X(q)$ is an affine shift available on the first side, and $Y$ is supported on the known mask set $S$ and available on the second. The class data specify the width $k$, threshold $\widehat D$ and the two profile counts used to choose degrees. The predicted hidden splits require all tests in (H) of hidden.md. Only the second side needs the actual predictor pattern.

## 5. Folded suffix lists

For fixed support set $S$ of size $s$ on the $N$ coordinates, the first side uses a shift $w$ and the second uses $Y$ supported on $S$. The target is $e_{w+Y}$. For every class use $\lambda=0.4675622$, $\eta=0.2104957$.

**Covering.** Split $S$ into 16 nearly equal blocks. On a block of length $a_0>0$ greedily choose Hamming balls of radius $\lfloor\lambda a_0\rfloor$ covering as many new words as possible. For volume $V_0$ each step covers fraction at least $V_0/2^{a_0}$ of uncovered words by averaging. It therefore takes $O((a_0+1)2^{a_0}/V_0)$ steps. The modal binomial bound and bounded derivative of $H$ near $\lambda$ give a product code $\mathcal C$ of size at most $\operatorname{poly}(N+1)2^{s(1-H(\lambda))}$ and radius at most $\lfloor\lambda s\rfloor$. Empty blocks contribute the empty word. Construct the block lists in $2^{3\lceil N/16\rceil}\operatorname{poly}(N+1)$ operations by brute-force counting at each step. While constructing each block cover, also tabulate the first closest center for every word of that block within the same work bound. For the realized $Y$, retrieve the center $c$ blockwise and put $D_Y=Y+c$, $a=|D_Y|$. All words are extended by zeros off $S$.

**Dictionaries and lists.** Partition frequency weights $0,\ldots,N$ into consecutive intervals $I$ starting at 0 of width $\max(1,\lceil N/K\rceil)$, truncating the last. Use
$$
 T_I(w)=2^{-N}\sum_{\beta:\ |\beta|\in I}\chi_\beta(w)\chi_\beta
$$
on side 1 at every $w$ and the ordinary Walsh dictionary on side 2. Neither depends on $S$ or the row. For suffix degree $j=-1$, take nothing on side 1 and all frequencies on side 2 with inverse Walsh coefficients. For $0\le j\le N$ list on side 1, in fixed order, $T_I(w+c'+e)$ for all $I$, $c'\in\mathcal C$, $e\subseteq S$ with $|e|\le j$.

At weight interval $I$ starting at $w_0$ put $b_0=\lfloor a/2+\eta(w_0-N/2)-j/2\rfloor$, except $b_0=0$ at $j=N$. With $k'=|\beta\cap D_Y|$, use the polynomial
$$
 p_I(k')=(-1)^{b_0}\sum_{r'=0}^j(-2)^{r'}\binom{k'-b_0}{r'}.
$$
It equals $(-1)^{k'}$ for $b_0\le k'\le b_0+j$ by binomial expansion. Form generalized binomials over the integers first. Vandermonde with negative shift and expansion of each intersection indicator as $(1-\chi_\beta(e_i))/2$ give
$$
 \binom{k'-b_0}{r'}=\sum_{i=0}^{r'}\binom{-b_0}{r'-i}\binom{k'}i,\qquad
 \binom{k'}i=2^{-i}\sum_{e\subseteq D_Y,\ |e|\le i}
 (-1)^{|e|}\binom{a-|e|}{i-|e|}\chi_\beta(e),
$$
where $e_i$ is a unit vector. Use these coefficients on side 1 only at $c'=c,e\subseteq D_Y$, zero otherwise. Thus its frequency multiplier, apart from $2^{-N}$, is $\chi_\beta(w)P_\beta$ with $P_\beta=\chi_\beta(c)p_I(k')$. For $j=-1$ define $P_\beta=0$. The second side lists all exceptional frequencies outside the interpolation interval, interpreted as all for $j=-1$ and none for $j=N$. Its residual coefficient is $2^{-N}\chi_\beta(w)E_\beta$ where $E_\beta=\chi_\beta(Y)-P_\beta$. Together the lists are exact, with $P_\beta,E_\beta$ independent of $w$. For either list addresses depend only on its own shift and public parameters. The coefficients are private.

**Prices.** Let $R_s(j)$ be the exact first length, counting repetitions. Let $F_s(j)$ be the maximum second length over integers $0\le a\le\lfloor\lambda s\rfloor$. Both are computable by polynomially many binomial operations after the cover counts are known. For the latter sum $\binom a{k'}\binom{N-a}{w'-k'}$ over exceptional pairs $(w',k')$ of total weight and intersection. This also permits enumeration using the two corresponding subsets in polynomial time per entry plus polynomial setup per list. Use $t=0.1730632$, $v=2.6801013$ throughout and define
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

## 6. Reading a hidden bucket position together with the suffix

### 6.1. Public matrices

Put $r'=\lfloor f k\rfloor$ and $\nu=r'/h$. For positive width $k$, choose binary $k\times r'$ matrices $P,H_0$ with first $j$ columns $P_j,H_j$. Let $Z_0$ count nonzero $v'\in\mathbb F_2^{r'}$ with no coordinate satisfying $(Pv')_s=0$ and $(H_0v')_s=1$. Put
$$
 W_j=\sum_{0\ne v'\in\mathbb F_2^j}2^{k-|P_jv'|}.
$$
Independent uniform rows have $\mathbb E Z_0=(2^{r'}-1)(3/4)^k$ and $\mathbb E W_j=(2^j-1)(3/2)^k$. By §8, $f<\log(4/3)$, so $r'\le f k$ gives the former $o(1)$ for each positive width because $k\ge\lceil h/K\rceil$. Greedily fix row pairs minimizing the conditional mean of
$$
 Z_0+\sum_{j=1}^{r'}\frac{W_j}{2(r'+1)2^j(3/2)^k}.
$$
This starts below 1 eventually. Compute it exactly by summing over vectors, using the same independent factors on unfixed rows. The work is $2^{3r'}\operatorname{poly}(h)$ by testing all row pairs. We get $Z_0=0$ and $W_j\le2(r'+1)2^j(3/2)^k$. Thus for **every** $y'\in\mathbb F_2^k$ the matrix $L=H_0+\operatorname{diag}(y')P$ and every initial column block $L_j$ have full column rank. Indeed any nonzero input has an output one in a position immune to the mask.

### 6.2. Two representations at each frequency

For a slot in (10) draw fresh uniform $y'$ and $B_{\rm full}\in\mathbb F_2^{N\times r'}$. Put $i'=g+y'$, $L=H_0+\operatorname{diag}(y')P$, $C_{\rm full}=B_{\rm full}+E_0L$. Use $(i',B_{\rm full})$ on side 1 and $(y',C_{\rm full})$ on side 2. Subscripts $B_j,C_j$ below denote the first $j$ columns of these matrices, with $B_0,C_0,L_0$ having zero columns. For frequency $\beta$ of the suffix define the following bucket functionals
$$
 F_{j,\beta}=\sum_{v'\in\mathbb F_2^j}\chi_\beta(X(g+L_jv')+B_jv')e_{g+L_jv'},\qquad 0\le j\le r'.
$$
Take as pieces the top $F_{r',\beta}$ and differences $F_{j-1,\beta}-F_{j,\beta}$ for $1\le j\le r'$. They sum to $F_{0,\beta}=\chi_\beta(X(g))e_g$.

On side 1 each piece is a list of pairs $(q,w)$ representing $\chi_\beta(w)e_q$, with client-only signs or zeros. On top list $(q,X(q))$ for every $q$, using only $q=g$ for $v'=0$. For each nonzero $v'$ of the top, list
$$
 q=i'+H_{r'}v'+b',\quad \operatorname{supp} b'\subseteq\{s:(P_{r'}v')_s=0\},\qquad w=X(q)+B_{r'}v'.
$$
The desired $q=g+L_{r'}v'$ occurs by taking the restriction of $y'$ to that zero set. A difference uses the same rule at $j$ only for $v'$ ending in 1, with negative sign since the other terms cancel. Thus shifted list lengths are at most $W_{r'}$ and $W_j$ respectively.

On side 2, $X(g+L_jv')+B_jv'=X(g)+C_jv'$. Inverting in the bucket coordinate and summing over $v'$ gives
$$
 F_{j,\beta}=2^{j-k}\chi_\beta(X(g))\sum_{\omega:\ L_j^\top\omega=C_j^\top\beta}\chi_\omega(g)\chi_\omega .
$$
Full column rank gives exactly $2^{k-j}$ solutions, enumerable by elimination. A difference uses both lists with their signs at length $3\cdot 2^{k-j}$. At width zero take $r'=k=0$ and the sole top piece, with empty bucket.

### 6.3. Product identity and privacy

For each bucket piece use a fresh path of §3 for $e_\zeta$, with the start specified in §7. For each hidden path difference $J'$ use the degree specified in §7. On side 1 take products of its side-1 representation, each raw bucket row $e_q$ and the §5 first list at the corresponding $w$. On side 2 at each exceptional $\beta$ take products of its side-2 representation, the bucket Walsh rows above and $\chi_\beta$ of the suffix, with the additional factor $2^{-N}E_\beta$ in the coefficients. In the frequency expansion the corresponding first product supplies $2^{-N}P_\beta$ times the same bucket piece, since $P_\beta$ does not depend on $w$. Both sides together thus supply $2^{-N}\chi_\beta(Y)$ times that piece, tensored with $J'$ and the suffix row. Sum over hidden differences, bucket pieces and frequencies to obtain (10). Use the overall minus sign of §4.4 for active corrections and coefficient zero everywhere on dummies.

For each side, all slots are processed in the order of that schedule. Conditional on all root data and the target, the side-1 pair $(i',B_{\rm full})$ is uniform, and the side-2 pair $(y',C_{\rm full})$ is uniform since $B_{\rm full}$ masks the translation even given $y'$. The joint law of the prefixes on either side follows from this single uniform pair. These pairs are fresh across slots. Each hidden path has fixed one-side law even given its parent coins by §3. The two sides use only their respective local seeds from §4 and §6 plus the choices of §4.6 and these path lists. This establishes privacy for the entire construction once the filters and degrees below are seen to be local or public. The assignments of true terms, activity, phases and signs remain wholly with the client.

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
and start its path at $\widehat d_j$. Call $j$ synchronized if $\Delta_j\le e$. For each class, tag and support size use the **same suffix degree** for the first hidden difference of the top and the first hidden difference of every synchronized $j$. All other degrees may be chosen separately.

Each such first hidden difference is represented on side 1 by $e_\zeta-A$ for its own first private split operand $A$. Consider only the $e_\zeta$ terms before (12). At fixed frequency the common degree, cover and interval rule give a common multiplier $P_\beta$ from §5. Up to the overall sign the contribution is
$$
 2^{-N}P_\beta e_\zeta\otimes
 \left(F_{r',\beta}+\sum_{j\ {\rm synchronized}}(F_{j-1,\beta}-F_{j,\beta})\right)\otimes\chi_\beta .
$$
Each nonzero top vector with last one at a synchronized $j$ is cancelled by the negative term of that difference. They use identical $q,w$ because the lift matrices use common prefixes. Delete these shifted raw sublists from the top and the initial raw operands of exactly those bucket differences. Leave all $-A$ terms and second-side representations unchanged. This needs no equality between independent hidden splits. Keep both occurrences for unsynchronized indices with their own degrees. Apply (12) only to the remaining unshifted top raw part. The deleted blocks are identified by public sublist positions and the filter is local. These operations on the client preserve the privacy argument of §6.3 and are exact also for dummy slots.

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
by slope at least 1. There is no additional raw operand on such differences. Raising the start by at most $1/K$ costs at most $6/K$ beyond §3's allowance. This componentwise domination permits the common degree.

For an ordinary difference with grid point $w\ge\widehat d_j$, put $w'=\max(e,w)$, so $w'-w\le\Delta_j$. Then
$$
 1-w-\Delta_j+t(B(w)+\Delta_j-\nu)
 \le 1-w'+t(B(w')-\nu)+(1-t)(w'-w-\Delta_j)
 \le 1-w'+t(B(w')-\nu).
$$
For the final pair the excess over the top weighted sum is $-(1-t)\Delta_j\le0$. We have $0<1-t\widehat D<1$ by §8. Since the hidden rate is affine, for all ordinary and synchronized non-final pieces the first rate plus $t$ times the second is at most
$$
 1+t(C_*-\nu)-(1-t\widehat D)e.
$$
Final pieces use at most $0.805+t(1-\nu)$. Individual adjusted rates may be negative since a common factor has been removed.

### 7.4. Choosing the degree for unequal tag counts

Use the two profile probabilities $p'_1,p'_2$ of §4.3. Let $(a_\xi,b_\xi)$ be a piece's assigned rates including the $20/K$ additions. With $R_s,F_s$ the §5 lengths, minimize over suffix degrees $d_s=-1,\ldots,N$ the exact dyadic
$$
 2^{\lceil h a_\xi\rceil}p'_1 R_s(d_s)
 +2^{\lceil h b_\xi\rceil}p'_2 F_s(d_s). \tag{13}
$$
Use the first minimizing degree. Synchronized pieces use the same rates, hence the same degree. By (P) separately on each side the sum of both lists for fixed class counts, profile and piece is bounded by $2^{D+h+o(h)}$ times (13). Each list pays for every tag consistent with its own profile on a locally admissible candidate, guessing the other counts. This requires no assumption that either list can identify the common tags. The prefix, bucket and slot counts are included. There are only polynomially many profiles, tables, candidates and pieces at the fixed grids. The $2^{d/b}=2^{o(h)}$ first occurrence combinations contribute only to the $o(h)$ term.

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
For each $a=1,2$, $p'_a2^{sW}$ equals $((1+2^W)/2)^N$ times the probability of that profile under independent bits of one-probability $p$, by multiplying the zero weight by $2^W$ and normalizing. Here the two schedules have the same $s$ at a fixed class. Under this tilted law each ordered pair of the second schedule has symbol distribution
$$
 \pi=((1-p)^2,p^2,p(1-p),p(1-p)).
$$
For a distribution $m$ on a finite alphabet with positive comparison probabilities $\pi$, use $D_2(m\Vert\pi)=\sum_i m_i\log(m_i/\pi_i)$ with zero contributions at zero. Use the same notation on one-probabilities in the binary case. For $L$ independent samples of law $\pi$, the frequency vector $m$ has probability at most $2^{-L D_2(m\Vert\pi)}$. Indeed the ratio to the probability under law $m$ is that power of two on every word of the given type. These are estimates for the profile probabilities in (13), valid without a random tag or a random input database.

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
 \mathcal P&=D_2(w\Vert p)+D_2(m\Vert p)+tD_2(n\Vert\pi).
 \end{aligned}
$$
With $d$ now the root half-length in ratios, $\log C_d/d\to2-E$ by the binomial bounds on the two special factors and the exterior sum in §7.1. Every feasible exterior index $k'/d$ tends to $1/2$. The physical counts give admissible arguments for all perspectives. Likewise $\log M_d/d\to\mathcal M$ by §4.5. In particular $E\ge0$, $\mathcal M\le1$. Hence up to vanishing errors
$$
 e\ge\min(.194,E)-1/K,\qquad \nu\ge f(1-\mathcal M)-f/K.
$$
This uses the grids in §§4–7, $h/d\to1$ and the lower clipping of bucket length at zero. In the tilted probabilities the first schedule pays the two binary divergences on its separate halves. The second pays the full four-symbol divergence on all pairs. Bounding the tail probabilities by one gives the combined penalty at least $\mathcal P$ per $h$ in the limit.

For each price table separately, suppress the superscript in §4.4. Put $D_J=d\cdot n+\rho\cdot s+\gamma\cdot h$, $\bar D=\min(D_J,D_f)$, $G=1-tD_f$. Then $\widehat D$ is the maximum of the eight clipped prices. If $E\le.194$, substituting the bounds on $e,\nu$ in §7.3 gives an upper price equal to the maximum of
$$
 \mathcal J=1+tC_*-tf+tf\mathcal M-(1-t\bar D)E-\mathcal P
$$
for the eight tables, since $1-t\widehat D>0$ and $E\ge0$. If $E>.194$ use $1+tC_*-.194G$, dropping the width and probability gains. The terminal pair uses $.805+t$. If $\psi_0$ bounds these prices, return to global notation for lengths. The combined correction lengths have log at most
$$
 2d+\frac{h(\psi_0+100/K)+NQ}{1+t}+2vN/K+o(m). \tag{14}
$$
The price is normalized by $h/(1+t)$, including $\mathcal P$. The two additions of §7.3 cost at most $40/K$ together and the grids of $e,\nu$ lose at most $(1+tf)/K$. All vanishing errors are uniform by compactness and continuity of entropy perspectives. They include subexponential numbers of occurrence combinations and slot losses.

### 7.6. A supporting tangent for each cost

Use the ten free coordinates $(X,n_0,n_1,n_2,h_0,h_1,h_2,s_0,s_1,s_2)$. At the interior trial point below, $D_J<D_f$. Hats indicate this point and deltas indicate its displacement to another allowed point. Write $L_E$ for the linear change on the tangent of $E$, $R_E,R_P$ for the errors above the tangents of $E,\mathcal P$, and $R_M$ for the tangent of $\mathcal M$ minus its value. The three remainders are nonnegative by entropy concavity. The affine substitutions are made before taking derivatives. Expanding the product in $\mathcal J$ gives the excess over the tangent
$$
 t(\Delta\bar D-\Delta D_J)\hat E+t\Delta\bar D L_E
 -(1-t\bar D)R_E-R_P-tfR_M.
$$
Its first term is nonpositive. Since $|\Delta\bar D|\le|\Delta D_J|$, we need only dominate $t|\Delta D_J L_E|$ by $\mathcal K=G R_E+R_P+tfR_M$.

Write $M^-=1-m,\ M^+=m,\ u_\pm=\hat S^\pm/\hat M^\pm$, $v_j=\hat s_j/\hat h_j$, and
$$
 e_\pm=\Delta S^\pm-u_\pm\Delta M^\pm,\quad
 b'_j=\Delta s_j-v_j\Delta h_j,\quad
 g=\frac{\hat X}{2}\left(\frac1{1-\hat w}-\frac1{\hat w}\right).
$$
Then $\mathcal K\ge\sum\omega_i T_i^2$ with
$$
 \begin{aligned}
 T&=(|\Delta X+g\Delta w|,|\Delta w|,|\Delta m|,
       \|e\|_1,\|b'\|_1,\|\Delta n\|_1),\\
 \omega&=(G/2,2,2,2G,4tf,t/2)/\ln2.
 \end{aligned}
$$
Indeed the remainder of $-F(x,y)$ is $xD_2(y/x\Vert\hat y/\hat x)$, at least $2(\Delta y-(\hat y/\hat x)\Delta x)^2/(x\ln2)$ by the second derivative of negative entropy. Cauchy with masses summing to one and one half gives the fourth and fifth weights. For $E_o$ the bound is
$$
 \frac{1}{4\ln2}\left[
 \frac{(\Delta X-(\hat X/\hat w)\Delta w)^2}{w}
 +\frac{(\Delta X+(\hat X/(1-\hat w))\Delta w)^2}{1-w}\right]
 \ge \frac{(\Delta X+g\Delta w)^2}{\ln2}.
$$
This gives the first weight with the factor one half. The remainders of the two binary divergences are the divergences from their trial values, giving the second and third weights. The corresponding categorical remainder is $D_2(n\Vert\hat n)$. Grouping the positive and negative changes of $n$ separately by the log-sum inequality gives the last since each group's absolute change is $\|\Delta n\|_1/2$. The inequalities extend to faces by continuity.

To bound the first variation of $D_J$, solve the four-by-four linear system
$$
 \gamma_j+v_j\rho_j=\theta+\lambda'(V_j-U_j)+v_j B_{V_j},
 \qquad j=0,1,2,3
$$
for $\theta,\lambda',B_0,B_1$. In this calculation $u_0,u_1$ denote $u_-,u_+$ respectively. The coordinates of $U,V$ are written in uppercase to distinguish them from these trial ratios. Using $\sum\Delta h_j=0$ and $(V-U)\cdot\Delta h=\Delta m-U\cdot\Delta n$ now gives
$$
 \begin{aligned}
 \Delta D_J={}&(d-\lambda'U)\cdot\Delta n+
  (\lambda'+B_1u_1-B_0u_0)\Delta m\\
 &+B_0e_-+B_1 e_+ + \sum_j(\rho_j-B_{V_j})b'_j .
 \end{aligned}
$$
The elimination uses exactly the two raw counts from the first schedule.

With ${\rm rad}(x)=(\max x-\min x)/2$, use
$$
 \begin{aligned}
 A={}&(0,0,|\lambda'+B_1u_1-B_0u_0|,\max_i|B_i|,
       \max_j|\rho_j-B_{V_j}|,{\rm rad}(d-\lambda'U)),\\
 B={}&\left(\tfrac12|\partial_X E_o|,\tfrac12|\partial_w E_o-g\partial_X E_o|,
 |H(u_0)-H(u_1)|,\max_i |H'(u_i)|,0,0\right).
 \end{aligned}
$$
A common constant may be subtracted from each coefficient of $\Delta n$. The formulas for the special part of $E$ follow by differentiating $F(M^\pm,S^\pm)$ with $\Delta S^\pm=u_\pm\Delta M^\pm+e_\pm$. Consequently $|\Delta D_J|\le A\cdot T,\ |L_E|\le B\cdot T$. For $K_D=\sum A_i^2/\omega_i,\ K_E=\sum B_i^2/\omega_i$, the numerical certificate gives $t^2K_DK_E<.604$. Cauchy twice now proves $t|\Delta D_J L_E|\le\mathcal K$ throughout the domain.

## 8. Numerical certificate

Each cost table has range below $2.3$ and $4<\widehat D\le4.58132255$. Thus $B(.195)<1$ and $0<1-t\widehat D<1$. We have $1-\log(3/2)>f+9\cdot10^{-9}$. For §7.6 use one trial point per table. Its ten free coordinates are split across the following two panels.
~~~
table X n0 n1 n2 h0
0 .195663224205782 .391708902283873 .141342172192211 .219306547335155 .188258710034553
1 .195665475884930 .391743234240604 .141381696077346 .219264399218943 .189263847391975
2 .195600310463302 .391639310950189 .141258944122517 .219465593761615 .188498948813432
3 .195406811708742 .391597217505472 .141207691993984 .219516784108592 .187308639025228
4 .195712096988016 .391883582585056 .141516881906376 .219191359575214 .194872727451709
5 .195541552206386 .391866185830848 .141498332575724 .219194938151823 .193802601029547
6 .194980841974676 .391559537036335 .141154905935596 .219633241979940 .187666653476492
7 .195578784073396 .391693641101328 .141350679093189 .219263921362132 .188611001758630
~~~
~~~
table h1 h2 s0 s1 s2
0 .061386581105432 .118040128791406 .157363523493353 .047675088610970 .089715903407132
1 .062286595941388 .117080901690548 .158255162572905 .048374282248082 .089002005129593
2 .061929466397776 .117699761243066 .157391968419907 .048071056306582 .089428704442965
3 .060901442682486 .118817061594401 .156342546333207 .047287711269801 .090287515977248
4 .067506980593644 .111682179778073 .163113847485284 .052397916879868 .084948294340131
5 .066476635684427 .112727355999434 .162237121273693 .051623402085362 .085755269146283
6 .061481678034813 .118390798898872 .156571668889677 .047750200155971 .090000334052517
7 .061493852987218 .117778708486878 .157703683099085 .047734260474107 .089685035262290
~~~
Compute $n_3,h_3$ by the mass equalities and $s_3=1/2-m+s_1+s_2-s_0$. At each point $0<s_j<h_j<n_j$, $0<b_e<a<1$, $0<X-b_e<1-a$ and all other ratios used in derivatives are interior. The suffix calculation gives
$$
 .74789809<W<.74789810,\quad .37322563<p<.37322564,\quad Q<Q_{\rm up}=.6865768432.
$$
At all eight points the following strict comparisons hold.
$$
 \begin{aligned}
 .0601&<E<.0608,\qquad 4.429<D_J<4.441,\qquad \mathcal M<.7133,\\
 \mathcal J&<.980228255,\qquad K_D<12.053,\qquad K_E<1.672 .
 \end{aligned}
$$
Auxiliary derived quantities at the eight trial points (all `max |∇J| < 6×10^-14`):
~~~
table w a b_e D_J J
0 0.374923170804569 0.362444019261056 0.085352460559378 4.439168299179316 0.980228254114
1 0.374933848581830 0.362557195328706 0.085456084689341 4.439305430366832 0.980226206422
2 0.374896600186792 0.362190620486580 0.085094175531439 4.438084452755885 0.980227438737
3 0.374880271206060 0.362011943651378 0.084835078299689 4.435286460136411 0.980203129420
4 0.374964173880091 0.363038162219746 0.085930036833663 4.440430136358754 0.980225230790
5 0.374959322014705 0.362978558087372 0.085790012175860 4.438069994080292 0.980201804716
6 0.374858218606487 0.361831341963702 0.084463544344553 4.429331716355816 0.980148513985
7 0.374952328735717 0.362684077962450 0.085521141263431 4.438228270553048 0.980215704140
~~~
The absolute derivatives of $\mathcal J$ at the respective points are all below $10^{-11}$. Differentiate after all affine substitutions using $H'(x)=\log((1-x)/x)$,
$$
 \begin{aligned}
 dF(x,y)&=-\log(1-y/x)\,dx+\log((x-y)/y)\,dy,\\
 dD_2(x\Vert p)&=(H'(p)-H'(x))\,dx,\quad
 dD_2(n\Vert\pi)=\sum_j\log(n_j/\pi_j)\,dn_j .
 \end{aligned}
$$
The last formula uses $\sum dn_j=0$. Solve the four equations in §7.6 by Gaussian elimination with largest absolute pivot. The pivots exclude zero. These solutions are given within $10^{-6}$ per coordinate.
~~~
table theta lambda B0 B1
0 0.891769 0.281305 -0.291735 -1.228060
1 0.924900 0.294794 -0.299813 -1.286569
2 0.798658 0.245572 -0.268216 -1.072585
3 0.753679 0.225685 -0.260123 -0.990979
4 1.051876 0.364115 -0.315834 -1.534182
5 1.041592 0.343058 -0.329563 -1.495374
6 0.691829 0.199547 -0.248737 -0.883940
7 0.933091 0.322135 -0.282379 -1.346236
~~~
With unrounded values every $t^2K_DK_E<.604$. Each free coordinate distance is at most one. The capped and terminal alternatives are below $.974953$ and $.978064$. Thus $\psi_0=.980228269$ works uniformly, and
$$
 (1+t)A_*-z_*(1+t+(\psi_0+100/K)/2)-A_*Q_{\rm up}
 >2.9\cdot10^{-8}>50/K . \tag{15}
$$
Since $2d/m\to z_*$, $h/m\to z_*/2$, $N/m\to A_*$ and $2v(1+t)<50$, (14) gives a total correction length at most $2^{A_*m+o(m)}$. The root projection lists add at most $O(d)2^N=2^{A_*m+o(m)}$. These are worst-case bounds.

**Reproduction by rational arithmetic.** Values in the certificate columns are rounded conservatively. One calculation for both sections works with interval endpoints on a $10^{-42}$ lattice, enclosing every operation outward. For positive logarithm arguments reduce each endpoint by exact powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding $2w^{121}/(121(1-w^2))$ on the upper side by geometric comparison. Divide by the enclosure of $\ln 2$ and restore the power of two. For $2^x$ use $\exp(x\ln 2)$ at endpoints, reciprocating for negative arguments. For $0\le y\le8$ use the sum through degree 100 for $\exp y$, adding $2y^{101}/101!$ on the upper side since the subsequent ratio is below $1/2$. For the H log-sums in §3.8 use $2^x=(2^{x/2})^2$ to keep the arguments in range. Use exact rational operations for (15). For (8) and the estimates in the companion §3 maximize over finite choices by taking the maxima of the lower and upper endpoints respectively, and bound absolute errors by the larger absolute interval endpoint. Use the unrounded bounds for all intermediate calculations.

## 9. Complete protocol and bit charges

**Implementation and privacy.** Preprocess deterministically for the public length, with all tensor and slice dictionaries described above. Pack the two-bit cells contiguously on each server, discarding the original when done. The client regenerates public parameters, maps $i-1$ to its embedded pair, and constructs the two entire lists before receiving any reply. Send each count followed by that many absolute starting bit addresses. Encode each integer by a unary string of ones of its binary length, then zero, then that many binary digits, using one digit for zero. Each server returns the requested two-bit cells in order. The client knows their positions and sums the products with its private coefficients modulo 3. By (1), the hidden projections of §3, the physical projection in §4.4 and the correction identity of §§6–7 this residue is the requested bit for every choice of coins. The full-list fallback uses the same read convention.

There is one message and one reply per server. No private hints, setup coins, other server messages or earlier query state are used. Counts, order and repetitions are included in the one-side list laws proved above. Filters, candidate eligibility and degrees are functions of the corresponding side's schedule and its local data, so deterministic list assembly and encoding preserve those laws. At fixed $n,DB$ the server's entire setup and honest trace including addresses, values, intermediate computations and reply are deterministic functions of the local query and database. This proves exact one-server view privacy.

**Storage.** Per hidden path the dictionary size is $O(2^h)$ per side by §3. Store grids for starts in §§7.1–7.2, all multiples of $1/K$ in $[0,0.194]$, including the constant number of width, physical partition, group count, local permutation and rotation choices. Fresh uses of the grids share the stored arrays. The suffix dictionaries use $O((K+1)2^N)$ cells independently of all support sets and degrees. For a layout, partition the array into $2^{D-k}$ slices by $b_{\rm pre}$. Use raw bucket entries on side 1 and bucket Walsh entries on side 2. In the tensor each layout costs
$$
 O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells per side, shared over slots, tags, empirical classes at each fixed width, and difference lengths. The width-zero slices, endpoint raw arrays and root Walsh transform fit this bound. The root matrices, matching occurrences and two orders of §§4.2–4.4 select rows or local seeds, with no copy of a dictionary per order, occurrence or matrix. Only $H_\circ$ and the common quotient layout determine the root storage coordinates. The layout counts are absolute constants. With absolute addresses no retained auxiliary tables are required. Both the maximum and the sum of the two state sizes are $O(n)$ bits.

**Setup.** Transform whole arrays by binary Walsh butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting for each frequency interval. Each transform, permutation, padding or basis change takes polynomial bit work per cell. For tensor dictionaries operate along each coordinate factor for each fixed choice of the others. All slice and address maps, including label ranks and inverse ranks, can use transient arrays indexed by the pivot or its rank built during public generation. All persistent tables together cost $2^m\operatorname{poly}(m)$ bit work after public generation. Root screening costs $2^{2d+o(m)}$ after local choices. In §§2 and 4 the root construction takes $2^{6d+o(m)}$ by the public tuple and quotient bounds. It includes the scans checking candidate coverage and all the local support tests. The private selection of the ranks, checks and tag coordinates for a query is charged below. In §3 all dictionaries of public choices, including local masks, physical partition indices, inverse maps, bucketing bases and permutations, take $2^{3h+o(h)}$ per split. In §6 we have $3r'\le1.25h$. The root degree tables can use block covers for each possible size $s$, reindexed to any $S$, and binomial counts without enumerating the suffix cube. They cost $2^{3\lceil N/16\rceil+o(m)}$ with polynomially many table counts, profiles and choices of degree. All public generation including finite tests fits $2^{0.68m+o(m)}$ since $3z_*=0.67892409$ and $3z_*/2<0.34$. Charging it to both servers gives $P=O(n^2)$.

**Client.** Charge the same public generation to the client. Draw the fair seeds and apply the block matchings of §4.2, test the candidates and construct the private $T_A$ once for the real projection, using $2^{2d+o(m)}$ extra bit work including the conditional means. The block tables cost $2^{o(d)}$ in total. Their exhaustive search counters have $2^{O(b\log b)}=m^{o(1)}$ bits. All $2^{d/b}$ first occurrence combinations are included in the counts below. A crude $2^{4h+o(h)}$ allowance per root key suffices before suffix expansion. Here a key includes occurrence combination on side 1, candidate copy, local profile, class counts, layout, $b_{\rm pre}$, slot, tag and bucket piece. Indeed constructing each hidden split uses at most $2^{h+o(h)}$ prefix masks by §3, and at most $2^{\ell+h'+o(h)}$ initial guesses and tests. Every passing guess extends, with at most $2^{o(h)}$ overhead per raw leaf since depth is bounded and each extension set is nonempty eventually. Raw lengths are at most $2^{h+o(h)}$. Compute real slots and flags forward by scanning the $2^\ell$ initial pivots and at most $2^\ell$ children per later prefix. Address and charge all records, including inactive ones. Precompute the §3 control and profile matrices once per parameter choice and index them by the guessed or actual profiles. Root slot assignments can scan $2^k$ candidates, and bucket terms can even be tested by looping over all $2^{r'+k}$ possibilities, with hidden-address scans of at most $2^{h+o(h)}$ per term. These estimates fit the allowance including grid repetitions. There are at most $2^{2d+o(m)}$ keys, so the total preliminary cost fits $2^{3z_*m+o(m)}$.

For list products skip empty factors. On side 1 enumerate the block-center product, intervals and subsets only for retained hidden and bucket entries. On side 2 enumerate exceptions as in §5, followed by the full-rank solutions in §6.2, for nonempty hidden lists. Those solutions always exist. Each product has polynomial initial overhead per key or preliminary tuple and polynomial work per emitted address, including phases, integer binomials, counters, random bits, addressing, temporary storage access, encoding and reconstruction. Every address uses $O(m+1)$ bits, including for intermediate arrays, and numerical operands have polynomial bit length. Thus $L\le2^{A_*m+o(m)}$.

**Communication, probes and online server work.** Each message uses $O(m+1)$ bits per address plus one count field of that order, and each reply costs two bits per entry. Every occurrence makes two persistent bit probes, including repetitions. The servers parse once, compute the two bit addresses, read and append the answer in polynomial bit work per entry, including counters and all transient reads and writes. They do no private-coefficient arithmetic. The sums across both servers satisfy $C,T,U\le2^{A_*m+o(m)}$. Finally $m=\lceil\log n\rceil+1$ and $\alpha-A_*=3\cdot10^{-8}>0$ absorb all subexponential factors. Bounded fallback sizes are absorbed by constants. The six upper envelopes in claim order have exact indices $\alpha,1,\alpha,2,\alpha,\alpha$.
