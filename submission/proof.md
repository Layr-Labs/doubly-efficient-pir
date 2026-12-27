# Private retrieval with two different views of a row permutation

## 1. Result and conventions

Let $\alpha=386877/500000=0.773754$. For every integer $n\ge2$, static $n$-bit database and $i\in[n]$, the scheme below retrieves bit $i$ in one round from two noncolluding servers. It has perfect correctness on every random branch and perfect privacy of each server's complete view. The client has no setup hint or previous state. One uniform choice gives, in the worst case,
$$
 T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2).
$$
These are growth bounds with very large constants. There is no absolute constant probe claim.

**Source and new ideas.** This builds on our 420bb17b-e52c-4ff2-92e2-2b12c0eb6979 (reported index 0.7737798), after 49389752, 364c3d7b, cf7420a0, 7ee6d636, 3629877d, 70d19495, carni-ships' ee2eeb86 and the line through 9b6fd716. Henzinger and Ragavan (EUROCRYPT 2026) recover derivatives from nearby values. Here we read linear forms from Walsh tables. We retain the hidden split with physical partitions and fresh controls, the folded suffix, the bucket lift and synchronized cancellation. We replace the outer projection and its cost proof. Two coupled permutations let each server's schedule use a different count of displaced bits. Each schedule guesses the other count. A fixed space for storage and a different, privately permuted space for the correction terms keep the dictionaries linear in size. One permutation also predicts some bits on a physical half. A joint entropy bound prices disagreements and the number of possible references together. This file, the two §3 companions and the §4 construction give all proofs independently of earlier submissions. The submitting account is FLYING-SNUFALUF with AI assistance in design, computation, writing and review.

Use binary spaces for indices and binary arithmetic for matrices and shifts. A binary vector also denotes its support, $|x|$ its weight. Write $\log=\log_2$, $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity at the ends, $I(x)=1-H((1+x)/2)$. All decimals are rational. Fix
$$
 K=10^{20},\quad Q_0=2^{50},\quad Q_{\rm ph}=2^{128},\quad
 A_*=0.77375395,\quad z_*=1-A_*,\quad f=0.41503749.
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

The companion files `hidden.md` (algorithm) and `rates.md` (counts) prove §3 in full, using §§1–2 above. Here is its interface. In the root correction use the physical coordinates from §4 and write the resulting hidden index as $\zeta\in\mathbb F_2^h$. Let $V_*$ be the scheduled score threshold defined in §4. The raw side uses a pattern available on that side alone. The extra graph-side padding for this asymmetry is specified in hidden.md §3.3.3. When its support and target conditions hold the hidden split gives an exact private split of $e_\zeta$ on the supported arrays with worst-case rates
$$
 (1-w,B_{V_*}(w)),\qquad
 B_{V_*}(w)=C_*+(D_*-\kappa V_*)w,\quad
 C_*=0.087743,\quad D_*=4.55275,\quad \kappa=0.22716,\quad \xi_0=-0.012405
 \tag{8}
$$
for each required $0<w\le0.195$, allowing $o(1)$ in rates. Here $V_*\in[\widetilde b_1,y_1+b_0]$ for the constants in §4. The slope lies between 3 and 6, $B_{V_*}(0.195)<1$, and the same $V_*$ applies to the entire slot. Dummy generation has the same respective marginal list laws.

For a start $e_0\in[0,0.194]$ which is a multiple of $1/K$, divide $[e_0,0.195]$ into $K$ equal steps. Place independent splits at every positive grid point, including a positive start, between the raw endpoints of §1. A difference between neighboring splits fits the rates at its left point plus $10/K$ in each component by concatenation. At the first piece these rates at $e_0$ cover the first actual split operands even if $e_0=0$. Charge its initial raw operand separately in §7. The final pair fits $(0.805,1)$. Every positive parameter $w$ is at least $0.195/K$ and for fixed $h$ the possible window lengths and numbers of path points come from sets of bounded cardinality. The rate estimates are uniform in the changing public parameters as shown in §3. Each path has $O(2^h)$ dictionary cells per side.

## 4. Root projection and the two permutations

The companion `root.md` gives §4 in full. It constructs the data embedding, fixes the storage coordinates, specifies the joint choice of two permutations, and proves the tag counts (P) used below. The client recovers the answer from one root graph on side 2 by subtracting its signed corrections (10) in the fixed storage coordinates. A list may contain dummy copies. In each paired correction $X(q)$ is an affine shift available on the first side, and $Y$ is supported on the known mask set $S$ and available on the second. The class data specify the width $k$, predictor threshold $V_*$ and the two set counts used to choose degrees. The hidden split operates with the predicate (H) of hidden.md. Only the second side needs the actual predictor pattern.

## 5. Folded suffix lists

For fixed support set $S$ of size $s$ on the $N$ coordinates, the first side uses a shift $w$ and the second uses $Y$ supported on $S$. The target is $e_{w+Y}$. For every class use $\lambda=0.46771$, $\eta=0.210385$.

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

**Prices.** Let $R_s(j)$ be the exact first length, counting repetitions. Let $F_s(j)$ be the maximum second length over integers $0\le a\le\lfloor\lambda s\rfloor$. Both are computable by polynomially many binomial operations after the cover counts are known. For the latter sum $\binom a{k'}\binom{N-a}{w'-k'}$ over exceptional pairs $(w',k')$ of total weight and intersection. This also permits enumeration using the two corresponding subsets in polynomial time per entry plus polynomial setup per list. Use $t=0.1715$, $v=2.68725$ throughout and define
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

Write $\mathcal B_1=J,\ \mathcal B_2=J^c$. For each scheduled table let $r_J=j_1$, $r_{J^c}=r-j_1$, and use $p_J,p_{J^c}$ of §4.4. Put $\tau_J=\tau$, $\tau_{J^c}=2\tau$. An upper bound on the number of possible unshifted physical words at fixed displacement is
$$
 C_d=\prod_{L\in\{\mathcal B_1,\mathcal B_2\}}
 \sum_{|k'-d/2|\le\tau_L}
 \binom{r_L}{(k'+r_L-p_L)/2}\binom{d-r_L}{k'-(k'+r_L-p_L)/2}.
$$
Binomials with infeasible or nonintegral indices are zero. Indeed $k'$ is the weight of the word on the indicated half and the first lower index is the size of the intersection with $\delta$ there. The second-half tolerance follows from the whole slab and first-half slab. Drop classes with $C_d=0$ on both schedules. Set
$$
 e=\min\left(.194,\ \frac1K\left\lfloor
 K\frac{2d-\lceil\log C_d\rceil}{h}\right\rfloor\right)
$$
for the start on the top piece and put $B(w)=B_{V_*}(w)$ from (8). For the unshifted initial top raw operand on side 1 keep entries only at
$$
 \big||K'|-d\big|\le\tau,\quad
 \big||K'_J|-d/2\big|\le\tau,\quad |K'+\delta|=p,\quad
 |K'_J+\delta_J|=p_J .\tag{12}
$$
Here the given candidate permutation and public matrix give $\delta$. Recover the tested $K'$ from the listed $b,q,\zeta'$ by §4.1. This keeps the required entry of each active slot. The map $(b,q,\zeta')\mapsto K'$ is bijective, giving at most $C_d\le2^{D+(1-e)h}$ such entries before slot factors. Only this initial term uses (12).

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
For the final pair the excess over the top weighted sum is $-(1-t)\Delta_j\le0$. Define $g_*=1-tD_*>0$. The tag-dependent coefficient satisfies $0<g_*+t\kappa V_*<1$ by §8. Since the hidden rate is affine, for all ordinary and synchronized non-final pieces the first rate plus $t$ times the second is at most
$$
 1+t(C_*-\nu)-(g_*+t\kappa V_*)e.
$$
Final pieces use at most $0.805+t(1-\nu)$. Individual adjusted rates may be negative since a common factor has been removed.

### 7.4. Choosing the degree for unequal tag counts

Return to $i=(r,s),j_1,j_2$ of §4. Let $(a_\xi,b_\xi)$ be a piece's assigned rates including the $20/K$ additions. With $R_s,F_s$ the §5 lengths, minimize over suffix degrees $d_s=-1,\ldots,N$ the exact dyadic
$$
 2^{\lceil h a_\xi\rceil}p_{i j_1} R_s(d_s)
 +2^{\lceil h b_\xi\rceil}p_{i j_2} F_s(d_s). \tag{13}
$$
Use the first minimizing degree. Synchronized pieces use the same rates, hence the same degree. By (P) on each eligible candidate the sum of both lists for fixed class counts, profile and piece is bounded by $2^{D+h+o(h)}$ times (13). For each profile the first side uses all tags of its own count $j_1$ and guesses $j_2$, while the second uses all tags of its count $j_2$ and guesses $j_1$. Thus neither side has to locate the joint set of good tags. The prefix, bucket and slot counts are included. There are only polynomially many profiles, tables, candidates and pieces at the fixed grids.

By (11) the two log bounds inside (13), before rounding and $2vN/K+O(\log(m+1))$ losses, are
$$
 h a_\xi+\log p_{i j_1}+sV+tv d_s,\qquad
 h b_\xi+\log p_{i j_2}+N\log M_0+sB-v d_s .
$$
Here $V,B,M_0$ are the suffix parameters of §5. At their real crossing the common value is their weighted sum with weights $1,t$ divided by $1+t$. Rounding in range costs $O(1)$. If the crossing is below zero take $-1$, losing the first list, and if above $N$ take $N$, losing the second. The surviving bound is at most the crossing value up to a constant by monotonicity, including the possible step at $-1$. Thus the log total at this profile is at most
$$
 \begin{aligned}
 &2d+\frac{h(a_\xi+t b_\xi)+Nt\log M_0+s(V+tB)}{1+t}+\log p_i\\
 &\quad+\frac{\log(p_{i j_1}/p_i)+t\log(p_{i j_2}/p_i)}{1+t}
       +2vN/K+o(m).
 \end{aligned}
$$

Write
$$
 W=(V+tB)/(1+t),\quad
 p_1=1/(1+2^W),\quad Q=t\log M_0+(1+t)\log((1+2^W)/2).
$$
Then $p_i 2^{sW}$ is $((1+2^W)/2)^N$ times the probability of this profile under independent bits of one-probability $p_1$, by multiplying each zero weight by $2^W$ and normalizing. Bound this biased probability by that of $r$ alone, at most $2^{-2dD_2(r/(2d)\Vert p_1)}$ using §3.1 and
$$
 D_2(w\Vert p)=w\log(w/p)+(1-w)\log((1-w)/(1-p))
$$
with continuous endpoint conventions.

### 7.5. Charging the discrepancies on the first half

Take convergent subsequences of count proportions as in §3.4. In this rate calculation write $\theta,\omega,z,u,H_1$ for the respective limits of
$$
 p/d-1,\quad r/(2d),\quad j_2/d,\quad j_1/d,\quad (p_J-l_J)/d .
$$
Thus $u$ here is a real fraction, distinct from the tags. Use $x$ also for its limit in (9), and set
$$
 a=2\omega-z,\qquad b=\omega+\theta/2-z,\qquad
 H_2=\theta-H_1,\quad u_1=u,\quad u_2=2\omega-u.
$$
The two $H_i$ count additions per $d$ on the two halves, each of which has $d/2+o(d)$ anchor zeros. Among all anchor zeros, $a$ is the limiting number per $d$ of displacement ones and $b$ the number per $d$ of additions at those locations. Indeed $|j'-j_2|\le\tau$ and $p+r-2(j'+b')=d+O(\tau)$ in §4.4. These are checks on the table, so the conclusions apply also when the corresponding guesses need not be actual words.

With zero contributions for vanishing masses define
$$
 \begin{aligned}
 E&=\sum_{i=1,2}\left[1-u_i H\left(\frac12-\frac{H_i}{2u_i}\right)
 -(1-u_i) H\left(\frac12+\frac{H_i}{2(1-u_i)}\right)\right],\\
 L(w)&=2H(\omega)-H(w)-H(2\omega-w).
 \end{aligned}
$$
All five variables are in $[0,1]$. We have $0\le a,u_2\le1$, $0\le b\le a$, $0\le\theta-b\le1-a$, and $0\le H_i\le\min(u_i,1-u_i)$. The last conditions follow by $C_d>0$ since the normalized lower arguments in each contributing summand tend to $(u_i-H_i)/2$ and $(1-u_i+H_i)/2$. Let $\mathcal M=\lim d^{-1}\log M_d$, the sum of entropies of the addition fractions in the six classes, weighted by their sizes per $d$. The binomial estimates and the two grids give
$$
 \begin{aligned}
 e&\ge\min(.194,E)-1/K-o(1),&
 \nu&\ge f(1-\mathcal M)-f/K-o(1),\\
 \log(p_{i j_1}/p_i)&=-dL(u)+o(d),&
 \log(p_{i j_2}/p_i)&=-dL(z)+o(d).
 \end{aligned}
$$
Here $h/d\to1$ and the clipping of the bucket width can only raise its lower bound. Both joint probabilities are bounded by $p_i$, so both $L$ values are nonnegative.

The following two identities are consequences of (9) and the final consistency test in §4.4, including when one of the permutations is unknown.
$$
 \begin{aligned}
 x&=2H_1+\lim\frac2d\sum_{i\in J:A_i=0} B_i(1-2P'_i),\\
 z-u&=\lim\frac1d\sum_{i\in J:A_i=0} B_i(1-2\delta_i).
 \end{aligned}
$$
Each sum denotes an integer expression on the six class counts. Clipping $x$ to one has a vanishing effect. This retains the sign of the prediction disagreement in the two displacement classes.

In the case $E\le .194$ use the trial probabilities
$$
 q_0^*=.1765493,\qquad q_1^*=.2371506,\qquad
 \lambda'=2\kappa y_1 E/f .
$$
On an anchor zero with displacement bit $j$ use cost $C_j(v)=-\log(1-q_j^*)+v\log((1-q_j^*)/q_j^*)$ for binary addition $v$. The limiting total of those costs per $d$ is the affine function
$$
 M=-(1-a)\log(1-q_0^*)-a\log(1-q_1^*)
 +(\theta-b)\log\frac{1-q_0^*}{q_0^*}
 +b\log\frac{1-q_1^*}{q_1^*}.
$$
In each class on $J$ with $B_i=1$ let $v$ denote the empirical addition bit. The binary log-sum inequality gives
$$
 \begin{aligned}
 H(v)-\mathbb E[C_j(v)+\lambda'(1-2v)]
 &\le \log((1-q_j^*)2^{-\lambda'}+q_j^*2^{\lambda'})\\
 &\le -.619(1-2j)\lambda' .
 \end{aligned}
$$
Here $H(v)$ is the entropy of that bit. For the first inequality compare to the distribution proportional to the two terms. For the second, the negative log-sum is concave and vanishes at zero. At the other endpoint $\lambda'_{\max}=2\kappa y_1\cdot.194/f$, its ratio to $\lambda'_{\max}$ exceeds $.619$ for $j=0$ and is positive for $j=1$, checked in §8. On all other anchor zeros apply ordinary cross-entropy. Summing and using the two identities yields
$$
 tf\mathcal M-t\kappa y_1 x E
 \le tf M-2t\kappa y_1[H_1+.619(z-u)]E . \tag{D}
$$
No independence of prediction errors, displacements or additions has been used.

### 7.6. One tangent for the uncapped price

Use
$$
 \begin{aligned}
 G&=g_*+t\kappa[b_0+\Delta_b z+2y_1(H_1+.619(z-u))],\\
 \mathcal J&=1+tC_*-tf+tfM-GE-2(1+t)D_2(\omega\Vert p_1)-tL(z)-L(u).
 \end{aligned}
$$
For $E\le.194$ the correction rate in units of $h/(1+t)$ after the common terms is at most $\mathcal J$ before grid losses. Indeed apply §7.3 with the lower bounds on $e,\nu$, using $g_*+t\kappa V_*>0$, then substitute (9) and (D). The last three terms are exactly the costs from the biased probability and the two ratios in §7.4. For $E>.194$ the start reaches the cap in the limit. Use $1+tC_*-.194(g_*+t\kappa\widetilde b_1)$ then, dropping the width gain and probability costs. On the terminal pair use $.805+t$. If $\psi_0$ bounds all three comparisons, the log of the combined correction lengths is at most
$$
 2d+\frac{h(\psi_0+100/K)+NQ}{1+t}+2vN/K+o(m). \tag{14}
$$
The two grid additions in §7.3 cost at most $40/K$ together, and the rounding of $e,\nu$ costs at most $(1+tf)/K$. The $o(m)$ terms are uniform by the subsequence argument on the compact count domain with continuous entropy perspectives. This includes all polynomial and subexponential slot factors.

**Concavity on the enlarged domain.** The listed constraints in §7.5 are linear. We prove concavity of $\mathcal J$ throughout that domain, independently of which case is used. Combining the three relative-entropy and incidence costs gives
$$
 H(u)+H(u_2)+tH(z)+tH(a)
 +2(1+t)\big[\omega\log p_1+(1-\omega)\log(1-p_1)\big].
$$
For differentiation along any line in the interior write $U=|\dot u|$, $V=|\dot u_2|$, $Z=|\dot z|$ and $R=\sqrt{\ddot E}$. In this paragraph $U,V$ denote magnitudes of derivatives, separate from the predictor and suffix quantities. The convexity of $E$ follows from its four perspectives $mA(q)$ with $A(q)=1-H(q)$, $m$ one of $u,1-u,u_2,1-u_2$, and both $m$ and $mq$ affine. Thus $\ddot E=\sum m A''(q)\dot q^2$. Since $A$ lies in $[0,1]$, the sum of the terms $\dot m A(q)$ has magnitude at most $U+V$, pairing the two masses of each half. Also
$$
 A'(q)^2/A''(q)= q(1-q)\ln^2(q/(1-q))/\ln2<.8 .
$$
Indeed for $s=|\ln(q/(1-q))|$ the numerator is at most $s^2\exp(-s)\le4\exp(-2)$ and $\exp(1)>2.7$ by its series. As $\sum m=2$, Cauchy gives $|\dot E|\le U+V+1.3R$. Using $q=1/2-H_1/(2u)$ and $A''\ge4/\ln2$ gives
$$
 |\dot H_1|\le U+2u|\dot q|\le U+.84R .
$$
The numerical comparisons in §8 give $G>.18$ and $|\dot G|\le.08U+.036Z+.041R$. For the lower bound one can use $H_1\ge0,\ z-u\ge-1,\ b_0+\Delta_b z\ge b_1+\xi_0/\kappa$. All the terms involving $M$ are affine. Hence
$$
 \ddot{\mathcal J}
 \le -.18R^2+2(.08U+.036Z+.041R)(U+V+1.3R)
 -4(U^2+V^2)-4tZ^2\le0.
$$
For the last inequality bound each product $XR$ with $X\in\{U,V,Z\}$ by $5X^2+.05R^2$, and each product of two distinct members of $\{U,V,Z\}$ by half the sum of their squares. The resulting positive coefficients are at most $1.726,.526,.54,.12988$ on $U^2,V^2,Z^2,R^2$, respectively. These are strictly below the corresponding negative magnitudes. The tangent bound extends to the boundary by continuity.

## 8. Numerical certificate

In (8) the bound $\widetilde b_1\le V_*\le y_1+b_0$ gives $4.41<D_*-\kappa V_*<4.60$, $B_{V_*}(.195)<.984$ and $0<g_*+t\kappa V_*<1$. We have $|\Delta_b|<.13$, $4K/(.195Q_{\rm ph})<10^{-14}$ and $1-\log(3/2)>f+9\cdot10^{-9}$. For (D) the endpoint $\lambda'_{\max}$ lies in $(.13228656,.13228657)$ and the two ratios exceed $.619178$ and $.491465$. In the concavity check $G\ge g_*+t\kappa(\widetilde b_1-2y_1\cdot.619)>.1829$. The derivative bound follows by using $t\kappa$ times $2y_1(1+.619),|\Delta_b|+2y_1\cdot .619,2y_1\cdot.84$ for the coefficients of $U,Z,R$ respectively. The suffix computation gives
$$
 .749619061301482<W<.749619061301483,\quad
 .372946628011283<p_1<.372946628011284,\quad Q<q=.68552704.
$$
For the tangent take the point
$$
 \begin{aligned}
 (\theta,\omega,z)&=(.198423888658844,.374568840269821,.388179250543141),\\
 (u,H_1)&=(.374690153894617,.098193621763812).
 \end{aligned}
$$
Direct substitution gives $E$ between $.06117590$ and $.06117591$, $G$ between $.22107998$ and $.22107999$, $\mathcal J<.9810217207$ and each of the five absolute derivatives below $10^{-11}$. To calculate them one can use $H'(v)=\log((1-v)/v)$ and
$$
 d[mH(n/m)]=-\log(1-n/m)\,dm+\log((m-n)/n)\,dn
$$
in the interior. Each coordinate distance is at most one. The cap costs less than $.973732$ and the terminal bound is $.9765$. Thus $\psi_0=.981021722$ covers all cases and
$$
 (1+t)A_*-z_*(1+t+(\psi_0+100/K)/2)-A_*q
 >10^{-7}>50/K . \tag{15}
$$
In (14) we have $2d/m\to z_*$, $h/m\to z_*/2$, $N/m\to A_*$, and $2v(1+t)<50$. Thus the combined correction lists have size at most $2^{A_*m+o(m)}$. All root projections including dummy candidates add at most $O(d)2^N=2^{A_*m+o(m)}$ entries. These are worst-case bounds.

**Reproduction by rational arithmetic.** Values in the certificate columns are rounded conservatively. One calculation for both sections works with interval endpoints on a $10^{-42}$ lattice, enclosing every operation outward. For positive logarithm arguments reduce each endpoint by exact powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding $2w^{121}/(121(1-w^2))$ on the upper side by geometric comparison. Divide by the enclosure of $\ln 2$ and restore the power of two. For $2^x$ use $\exp(x\ln 2)$ at endpoints, reciprocating for negative arguments. For $0\le y\le8$ use the sum through degree 100 for $\exp y$, adding $2y^{101}/101!$ on the upper side since the subsequent ratio is below $1/2$. All needed nonnegative exponential arguments are in range. Use exact rational operations for (15). For (8) and the estimates in the companion §3 maximize over finite choices by taking the maxima of the lower and upper endpoints respectively, and bound absolute errors by the larger absolute interval endpoint. Use the unrounded bounds for all intermediate calculations.

## 9. Complete protocol and bit charges

**Implementation and privacy.** Preprocess deterministically for the public length, with all tensor and slice dictionaries described above. Pack the two-bit cells contiguously on each server, discarding the original when done. The client regenerates public parameters, maps $i-1$ to its embedded pair, and constructs the two entire lists before receiving any reply. Send each count followed by that many absolute starting bit addresses. Encode each integer by a unary string of ones of its binary length, then zero, then that many binary digits, using one digit for zero. Each server returns the requested two-bit cells in order. The client knows their positions and sums the products with its private coefficients modulo 3. By (1), the hidden projections of §3, the physical projection in §4.4 and the correction identity of §§6–7 this residue is the requested bit for every choice of coins. The full-list fallback uses the same read convention.

There is one message and one reply per server. No private hints, setup coins, other server messages or earlier query state are used. Counts, order and repetitions are included in the one-side list laws proved above. Filters, candidate eligibility and degrees are functions of the corresponding side's schedule and its local data, so deterministic list assembly and encoding preserve those laws. At fixed $n,DB$ the server's entire setup and honest trace including addresses, values, intermediate computations and reply are deterministic functions of the local query and database. This proves exact one-server view privacy.

**Storage.** Per hidden path the dictionary size is $O(2^h)$ per side by §3. Store grids for starts in §§7.1–7.2, all multiples of $1/K$ in $[0,0.194]$, including the constant number of width, physical partition, group count, local permutation and rotation choices. Fresh uses of the grids share the stored arrays. The suffix dictionaries use $O((K+1)2^N)$ cells independently of all support sets and degrees. For a layout, partition the array into $2^{D-k}$ slices by $b$. Use raw bucket entries on side 1 and bucket Walsh entries on side 2. In the tensor each layout costs
$$
 O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells per side, shared over slots, tags, empirical classes at each fixed width, and difference lengths. The width-zero slices, endpoint raw arrays and root Walsh transform fit this bound. The root matrices and permutations of §4.2–4.4 select rows or local seeds, with no copy of a dictionary per permutation or matrix. Only $H_\circ$ and the common quotient layout determine the root storage coordinates. The layout counts are absolute constants. With absolute addresses no retained auxiliary tables are required. Both the maximum and the sum of the two state sizes are $O(n)$ bits.

**Setup.** Transform whole arrays by binary Walsh butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting for each frequency interval. Each transform, permutation, padding or basis change takes polynomial bit work per cell. For tensor dictionaries operate along each coordinate factor for each fixed choice of the others. All slice and address maps, including label ranks and inverse ranks, can use transient arrays indexed by the pivot or its rank built during public generation. All persistent tables together cost $2^m\operatorname{poly}(m)$ bit work after public generation. Root screening costs $2^{2d+o(m)}$ after local choices. In §§2 and 4 the root construction takes $2^{6d+o(m)}$ by the public triple and quotient bounds. It includes the scans checking candidate coverage and all the local support tests. The private selection of the ranks, checks and tag coordinates for a query is charged below. In §3 all dictionaries of public choices, including local masks, physical partition indices, inverse maps, bucketing bases and permutations, take $2^{3h+o(h)}$ per split. In §6 we have $3r'\le1.25h$. The root degree tables can use block covers for each possible size $s$, reindexed to any $S$, and binomial counts without enumerating the suffix cube. They cost $2^{3\lceil N/16\rceil+o(m)}$ with polynomially many table counts, profiles and choices of degree. All public generation including finite tests fits $2^{0.68m+o(m)}$ since $3z_*=0.67873815$ and $3z_*/2<0.34$. Charging it to both servers gives $P=O(n^2)$.

**Client.** Charge the same public generation to the client. Sample the fixed number of bits for the two permutations, rank and unrank as in §4.2, test the candidates and construct the private $T_A$ once for the real projection, using $2^{2d+o(m)}$ extra bit work including the conditional means. No table indexed by all permutations is generated. A crude $2^{4h+o(h)}$ allowance per root key suffices before suffix expansion. Here a key includes candidate copy, local profile, class counts, layout, $b$, slot, tag and bucket piece. Indeed constructing each hidden split uses at most $2^{h+o(h)}$ prefix masks by §3, and at most $2^{\ell+h'+o(h)}$ initial guesses and tests. Every passing guess extends, with at most $2^{o(h)}$ overhead per raw leaf since depth is bounded and each extension set is nonempty eventually. Raw lengths are at most $2^{h+o(h)}$. Compute real slots and flags forward by scanning the $2^\ell$ initial pivots and at most $2^\ell$ children per later prefix. Address and charge all records, including inactive ones. Precompute the §3 control and profile matrices once per parameter choice and index them by the guessed or actual profiles. Root slot assignments can scan $2^k$ candidates, and bucket terms can even be tested by looping over all $2^{r'+k}$ possibilities, with hidden-address scans of at most $2^{h+o(h)}$ per term. These estimates fit the allowance including grid repetitions. There are at most $2^{2d+o(m)}$ keys, so the total preliminary cost fits $2^{3z_*m+o(m)}$.

For list products skip empty factors. On side 1 enumerate the block-center product, intervals and subsets only for retained hidden and bucket entries. On side 2 enumerate exceptions as in §5, followed by the full-rank solutions in §6.2, for nonempty hidden lists. Those solutions always exist. Each product has polynomial initial overhead per key or preliminary tuple and polynomial work per emitted address, including phases, integer binomials, counters, random bits, addressing, temporary storage access, encoding and reconstruction. Every address uses $O(m+1)$ bits, including for intermediate arrays, and numerical operands have polynomial bit length. Thus $L\le2^{A_*m+o(m)}$.

**Communication, probes and online server work.** Each message uses $O(m+1)$ bits per address plus one count field of that order, and each reply costs two bits per entry. Every occurrence makes two persistent bit probes, including repetitions. The servers parse once, compute the two bit addresses, read and append the answer in polynomial bit work per entry, including counters and all transient reads and writes. They do no private-coefficient arithmetic. The sums across both servers satisfy $C,T,U\le2^{A_*m+o(m)}$. Finally $m=\lceil\log n\rceil+1$ and $\alpha-A_*=5\cdot10^{-8}>0$ absorb all subexponential factors. Bounded fallback sizes are absorbed by constants. The six upper envelopes in claim order have exact indices $\alpha,1,\alpha,2,\alpha,\alpha$.
