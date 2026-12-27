# Private retrieval by sampling two kinds of pivot positions separately

## 1. Result and conventions

Let $\alpha=38684323/50000000=0.77368646$. For every integer $n\ge2$, static $n$-bit database and $i\in[n]$, the following one-round protocol retrieves bit $i$ for all random tapes. Each noncolluding server's complete view has identical law at all indices. The client is stateless and receives no hint. The same uniform construction gives worst-case bit bounds
$$
 T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2).
$$
The exponent is for an upper envelope with large constants. There is no constant-probe claim.

**Construction.** A graph gives the required point plus corrections. Each server represents a correction in different coordinates. In a hidden correction, a displacement test can mark two sites. The first site always uses that test. Some second sites instead use a fresh test. After seeing the physical pivot, the raw side takes separate cyclic windows from the two lists of sites. The other side schedules every permitted allocation. This lets us transfer a larger share of the entering flags to the less costly continuation while keeping a public inverse for every suffix permutation.

**Proof map.** Sections 1–2 give the common projection and the deterministic load estimate. Section 3 (hidden.md, rates.md) proves (8) for any allowed window and any pattern obeying (H). Section 4 (root.md) constructs that window and the private outer schedules. Sections 5–6 combine the remaining coordinates. Section 7 bounds the two lists together, §8 supplies finite arithmetic and §9 accounts for all six bit bounds.

Our starting point is our pivot-dependent permutation (daab119a, unscored), extending our scored sorted-pair construction ad2522ce-535d-4456-b87f-36e8e103b51a. The new ingredient is the unequal two-site allocation and the corresponding conditional entropy bound. We also give a shared set of nineteen scalar trials for the 74 hidden cases. No prior result is assumed. Our preceding studies include b89f975e, 75f56813, 5b796a25, e2cce81e, 73e53ecf, 420bb17b, 49389752, 364c3d7b, cf7420a0, 7ee6d636, 3629877d and 70d19495. The lineage includes carni-ships' ee2eeb86 and 9b6fd716. Their 580c3324 and 9353f5db also vary the capacity by band. We keep the capacities from daab119a. Henzinger and Ragavan (EUROCRYPT 2026) use finite differences. Our dictionaries use Walsh projections. FLYING-SNUFALUF used AI assistance in research, programming, checking and writing.

Use binary vectors, also viewed as sets, with weight $|x|$. Indices, matrices and shifts use binary arithmetic. All logs are binary unless marked $\ln$. Let $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity at the ends. All decimals are rational. Set
$$
 K=10^{20},\quad Q_0=2^{50},\quad Q_{\rm ph}=2^{160},\quad
 A_*=0.77368645,\quad z_*=1-A_*,\quad f=0.41503749.
$$
Use lexicographic orders with first optimizer for ties, longer blocks first and independent fair bits except for stated sharing. A slot means a position in a public schedule. The client can assign it coefficient zero.

**Public fallback.** Before drawing coins, test the dimensions, grids, ranks, load and coverage conditions below, including the window tolerances and number of surviving embeddings. Discarding candidate labels where specified is part of these tests. For private choices use the public sufficient bounds on the entire slab of §4.3. An empty class schedule just disables that window. If a required test fails, including a nonpositive required dimension $d,h,d',\ell$, use full lists for that entire length. Each server then stores the $n$ input bits in two-bit cells and is asked for all of them in order. The client takes its bit. The decision depends only on $n$. All required tests succeed eventually, as proved below.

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

For §3 use the following checks. The root uses the same lengths with two spaces in §4. For each candidate form a rank-$h_0$ matrix $T_a^0$ checking its ones by coordinate rows. Add $r_0$ parity rows zero on those positions. Outside them start with $I_{r_0}$ and take subsequent columns outside all sums of at most $2\tau-1$ earlier outside columns. There are fewer than $(2d+1)^{2\tau}<2^{r_0}$ forbidden sums, enumerable in $2^{o(d)}$ work. The last column of any nonempty dependency of size at most $2\tau$ would violate the construction. Complete to rank $h_0$ by independent coordinate rows.

For uniform completion of a $2d$ by $h$ matrix $R$, after $j$ columns of full rank, column failure has probability $1-\prod_{i=j}^{h-1}(1-2^{i-2d})$ (one for a dependent prefix). For a rank-$s$ check matrix $T$ with $TR$ of prefix rank $r$, the conditional mean number of nonzero left-kernel vectors is $(2^{s-r}-1)2^{j-h}$. Each surviving vector must vanish on all new columns. In particular the initial column failure is at most $2^{h-2d}$ by a union bound, and the initial kernel count at most $2^{s-h}$. These are polynomial-bit quantities.

On success, extend $T_a^0$ by coordinate rows to an $h$-row $T_a$ with $T_aR$ invertible, possible since the rows of $R$ span. The fiber $\mathcal G_a=\{p:T_a(p+a)=0\}$ consists of supersets of $a$. A second slab word could add at most $2\tau$ ones, excluded by the parity checks. Use a complement $Z$ with basis $[Z\mid R]$.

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

The same argument allows arbitrary final mean $\mu$ at a given $z'$. Replace $(1+2^q)^{q-1}$ by $\mu(1+2^q\mu)^{q-1}$ in the load estimate to get $L\le S(b)\max(1,\mu)$. No intermediate step required a cap on means.

**Bucket rule.** For many subsets of a $D$-bit cube with individual widths $k\le D$, assume for positive widths
$$
 2^k|\mathcal S|\le 2^D. \tag{2}
$$
Use indicators with trivial $\mathcal Z$ and choose one ordered basis of $D$-space by the independent-column version. Double each table on the first $k$ columns and then freeze. The mean is at most one and the load counts members in a coset of those directions. Thus fixing the other coordinates leaves at most $S(b)$ members. At width zero this holds directly. For sets mapped to the cube, apply the rule to the distinct images.

### 2.3. A projection in these coordinates

Consider an array with $2d$ pivot bits and $N$ suffix bits supported on retained pivot labels, with the target label also retained. Write pivots $Z q_0+R q_1$ with lengths $D,h$. For a target pair $(a,s)$ with $a=Za_0+Ra_1$ set
$$
 M_a=(T_aR)^{-1}T_a Z,\qquad c=M_a a_0+a_1.
$$
Let $G$ be a public $N$ by $h$ binary matrix. Choose independent uniform $y$ and $E$ of dimensions $N$ and $N$ by $D$. Take an independent uniform $N$ by $h$ matrix $D_0$. Set
$$
 r=s+y+Ea_0,\quad \Delta=D_0+\operatorname{diag}(y)G,\qquad
 A=[E+\Delta M_a\mid \Delta].
$$
Apply (1) in this basis at $((a_0,a_1),s)$. With tag $u=q_1+M_a q_0+c$, its suffix at pivot $(q_0,q_1)$ equals
$$
 X+y\mathbf1_{S},\qquad X=r+E q_0+D_0u,\qquad S=\{i:(Gu)_i=0\}. \tag{3}
$$
The reference pivot $p=Z q_0+R(q_1+u)$ belongs to $\mathcal G_a$, since $T_a(p+a)=0$ by the definition of the tag. At $u=0$ the sole possibly nonzero input term is exactly the target. Recover it by subtracting the contributions for $u\ne0$ from the projection.

## 3. Hidden coordinate split

See `hidden.md` and `rates.md` for the proof of this section. In the root correction use the physical coordinates from §4 and write the resulting hidden index as $\zeta\in\mathbb F_2^h$. Use the scheduled price $\widehat D$ of §4. The raw side uses a four-symbol pattern available on that side alone. The extra graph-side padding for this asymmetry is specified in hidden.md §3.4. When its support and target conditions hold the hidden split gives an exact private split of $e_\zeta$ on the supported arrays with worst-case rates
$$
 (1-w,B(w)),\qquad B(w)=C_*+\widehat D w,\quad C_*=.087463 \tag{8}
$$
for each required $0<w\le0.195$, allowing $o(1)$ in rates. Here $4<\widehat D<4.60$, $B(.195)<1$ and the same $\widehat D$ applies to the entire slot. Dummy generation has the same respective marginal list laws.

For a start $e_0\in[0,0.194]$ which is a multiple of $1/K$, divide $[e_0,0.195]$ into $K$ equal steps. Place independent splits at every positive grid point, including a positive start, between the raw endpoints of §1. A difference between neighboring splits fits the rates at its left point plus $10/K$ in each component by concatenation. At the first piece these rates at $e_0$ cover the first actual split operands even if $e_0=0$. Charge its initial raw operand separately in §7. The final pair fits $(0.805,1)$. Every positive parameter $w$ is at least $0.195/K$ and for fixed $h$ the possible window lengths and numbers of path points come from sets of bounded cardinality. The rate estimates are uniform in the changing public parameters as shown in §3. Each path has $O(2^h)$ dictionary cells per side.

## 4. Root projection with private sorted pairs

The companion `root.md` gives §4 in full. It constructs the data embedding, fixes the storage coordinates, specifies the two coupled orders, and proves the tag counts (P) used below. The client recovers the answer from one root graph on side 2 by subtracting its signed corrections (10) in the fixed storage coordinates. A list may contain dummy copies. In each paired correction $X(q)$ is an affine shift available on the first side, and $Y$ is supported on the known mask set $S$ and available on the second. The class data specify the width $k$, threshold $\widehat D$ and the two profile counts used to choose degrees. Only the second side uses the predictor pattern.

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

For each price table separately, suppress the superscript in §4.4. Put $D_J=d\cdot n+\rho\cdot s+\gamma\cdot h$, $\bar D=\min(D_J,D_f)$, $G=1-tD_f$. Then $\widehat D$ is the maximum of the five clipped prices. If $E\le.172$, substituting the bounds on $e,\nu$ in §7.3 gives an upper price equal to the maximum of
$$
 \mathcal J=1+tC_*-tf+tf\mathcal M-(1-t\bar D)E-\mathcal P
$$
for the five tables, since $1-t\widehat D>0$ and $E\ge0$. If $E>.172$ use $1+tC_*-.172G$, dropping the width and probability gains. The terminal pair uses $.805+t$. If $\psi_0$ bounds these prices, return to global notation for lengths. The combined correction lengths have log at most
$$
 2d+\frac{h(\psi_0+100/K)+NQ}{1+t}+2vN/K+o(m). \tag{14}
$$
The price is normalized by $h/(1+t)$, including $\mathcal P$. The two additions of §7.3 cost at most $40/K$ together and the grids of $e,\nu$ lose at most $(1+tf)/K$. All vanishing errors are uniform by compactness and continuity of entropy perspectives. They include subexponential numbers of occurrence combinations and slot losses.

### 7.6. An affine bound in 32 cases

Drop the clip on $D_J$ in $\mathcal J$, which only increases the expression since $E\ge0$. Use intervals $[0,.0607]$ and $[.0607,.172]$ for $E$, with $\mu=.2346$ and $.2298$ respectively. For either interval $[a_0,a_1]$,
$$
 -(1-tD_J)E\le-\mu E+\max_{\omega\in\{a_0,a_1\}}\omega(\mu-1+tD_J).
$$
This follows by adding and subtracting $\mu E$. Thus at each endpoint and each price table it suffices to bound
$$
 1+tC_*-tf+\omega(\mu-1+tD_J)+tf\mathcal M-\mu E-\mathcal P.
$$
At $\omega=0$ one test covers all tables.

Fix one row of §8. Read the ten coordinates $X,n_0,n_1,n_2,h_0,h_1,h_2,s_0,s_1,s_2$. Recover $n_3,h_3$ using the sums and $s_3=1/2-m+s_1+s_2-s_0$. Form the ten **trial ratios** $v=y/x$ from these pairs $(x,y)$ in order.
$$
 (a,b_e),\ (1-a,X-b_e),\ (h_j,s_j)_{j=0}^3,\
 (2w,w-X/2),\ (2-2w,1-w+X/2),\ (m,S^+),\ (1-m,S^-).
$$
All are in $(0,1)$. In $tf\mathcal M-\mu E$ replace the corresponding $F(x,y)$ at variable inputs by the affine upper bound
$$
 -(x-y)\log(1-v)-y\log v .
$$
Retain the constant $-2\mu$. The coefficients of these ten terms are $tf/2$ twice, $tf$ four times, $\mu/2$ twice and $\mu$ twice. For each divergence in $\mathcal P$ use
$$
 D_2(r\Vert p')\ge\sum_i r_i\log(v_i/p'_i)
$$
with $v$ the trial distribution for the corresponding variable $m,w$ or $n$. These inequalities follow from nonnegativity of relative entropy, also for zero masses by continuity. Only fixed trial and comparison probabilities enter logarithms.

To check the resulting affine upper bound put $A'_j=n_j-h_j$, $B'_j=s_j$, $C'_j=h_j-s_j$. These masses are nonnegative. Family $A'$ has total $1/2$, as do $B',C'$ together. The hidden bits in the three families are $U_j,1-V_j,V_j$ respectively. Their overall one mass is $m+S^--S^+=1/2$. Also $D_J$ is the sum of each mass times its price at that bit and symbol.

Relax to just these constraints and $0\le X\le1$. Group the masses in a two by two table by membership in $A'$ and hidden bit. Both margins are balanced, so the table is a mixture of its diagonal and antidiagonal extremes. Within each cell maximize by putting all mass at one symbol and family. Thus test $X=0,1$, put half the mass on one of the four $A'$ states and half on one of the four $B',C'$ states of opposite hidden bit. This gives $2\cdot4\cdot4=32$ cases. Recover $n,h,s$ by addition and use §7.5 for all other coordinates. Evaluate only the affine expression at these extremes, even when the original entropy arguments would be infeasible.

## 8. Numerical certificate

All five tables have range below $2.3$, $4<\widehat D\le4.59224065$, $B(.195)<1$ and $1-tD_f>.2048$. Also $1-\log(3/2)>f+9\cdot10^{-9}$. Use the following trial rows. Both panels have the same order. At the zero endpoint use table 0 because the price drops out.
~~~
row omega mu table X n0 n1 n2
0 0.00000000 0.23460000 0 0.194569689985485 0.390665135789907 0.140294551363811 0.220681304967657
1 0.06070000 0.23460000 0 0.194474177786698 0.391688659901923 0.141238383153519 0.219636238482947
2 0.06070000 0.23460000 1 0.194374857349737 0.392087884590398 0.141679838243041 0.219343572373096
3 0.06070000 0.23460000 2 0.194442052830954 0.391837686289230 0.141434638328602 0.219364206739456
4 0.06070000 0.23460000 3 0.194435094639433 0.391867890908509 0.141470874923462 0.219334500451077
5 0.06070000 0.23460000 4 0.194429284200354 0.391897405825805 0.141505750370398 0.219306032593263
6 0.06070000 0.22980000 0 0.196515166736155 0.391653597421521 0.141250309201188 0.219444985473889
7 0.06070000 0.22980000 1 0.196405608813212 0.392045662709765 0.141691555243021 0.219054869612362
8 0.06070000 0.22980000 2 0.196477253865794 0.391798852829202 0.141446385937448 0.219123194036357
9 0.06070000 0.22980000 3 0.196469616950791 0.391828573268960 0.141482606664099 0.219087031568333
10 0.06070000 0.22980000 4 0.196463265832314 0.391857693924965 0.141517468741042 0.219053286086791
11 0.17200000 0.22980000 0 0.196295517690289 0.393423856839406 0.143008181240328 0.216727123868739
12 0.17200000 0.22980000 1 0.196067179451804 0.394405157682126 0.144273692016747 0.214369145331378
13 0.17200000 0.22980000 2 0.196185737222449 0.393763525010828 0.143572162376294 0.215173980230104
14 0.17200000 0.22980000 3 0.196169466675750 0.393838271157984 0.143675736777132 0.214981214859913
15 0.17200000 0.22980000 4 0.196156787563765 0.393912839255925 0.143775342262334 0.214809568589934
~~~
~~~
row h0 h1 h2 s0 s1 s2
0 0.193818784289641 0.068633492076594 0.111854436089140 0.160114486940685 0.052767638901627 0.085997292495478
1 0.197388661754972 0.071121570977541 0.108759156951943 0.164839349533256 0.055279195642316 0.082622325119361
2 0.212411244363464 0.084999264629855 0.094319270631190 0.177971551819921 0.065992313672950 0.071886459449385
3 0.208195372666851 0.081384439289914 0.098148097038199 0.174154091855693 0.063275811523355 0.074612274859759
4 0.208757603631912 0.081860323162039 0.097626934058370 0.174674134469946 0.063645332117474 0.074234068661794
5 0.209203060245771 0.082233716994873 0.097216129067145 0.175087532708580 0.063934502877420 0.073938170049399
6 0.160065805833404 0.033526698815297 0.146120747161463 0.133711301248851 0.026038265210121 0.110911763076188
7 0.185621522242591 0.057689606462821 0.121220574881740 0.155570504924925 0.044726380824371 0.092251213664144
8 0.177900173929135 0.050692843514647 0.128518159941528 0.148859139219448 0.039371144108949 0.097586966467633
9 0.179189366206379 0.051879120276424 0.127274932006152 0.149980436023820 0.040290506519347 0.096662141141010
10 0.180206256595403 0.052810366352767 0.126296712969160 0.150866413110704 0.041011580328578 0.095937087704263
11 0.130237438616712 0.000000049943578 0.177264469554709 0.111907635273282 0.000000039943578 0.133281322171018
12 0.136931247980920 0.000000049504371 0.173143712997806 0.119416067495877 0.000000039504371 0.132016418290015
13 0.133534594327483 0.000000050594229 0.174989720247547 0.115731213556458 0.000000040594229 0.132388590462844
14 0.134022084500902 0.000000050582288 0.174682710433082 0.116285137928209 0.000000040582288 0.132285310106481
15 0.134429775426474 0.000000050444319 0.174426925984891 0.116745750974229 0.000000040444319 0.132203578756575
~~~
The suffix and the 512 evaluations give
$$
 .74789809<W<.74789810,\qquad .37322563<p<.37322564,\qquad Q<Q_{\rm up}=.6865768432,
$$
and every affine price is below $.98012501$. The large-$E$ and terminal alternatives are below $.979834$ and $.978064$. Thus $\psi_0=.98012505$ suffices, and
$$
 (1+t)A_*-z_*(1+t+(\psi_0+100/K)/2)-A_*Q_{\rm up}>1.5\cdot10^{-8}>50/K. \tag{15}
$$
Since $2d/m\to z_*$, $h/m\to z_*/2$, $N/m\to A_*$ and $2v(1+t)<50$, (14) gives a total correction length at most $2^{A_*m+o(m)}$. The root projection lists add at most $O(d)2^N=2^{A_*m+o(m)}$. These are worst-case bounds.

**Reproduction by rational arithmetic.** Values in the certificate columns are rounded conservatively. One calculation for both sections works with interval endpoints on a $10^{-42}$ lattice, enclosing every operation outward. For positive logarithm arguments reduce each endpoint by exact powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding $2w^{121}/(121(1-w^2))$ on the upper side by geometric comparison. Divide by the enclosure of $\ln 2$ and restore the power of two. For $2^x$ use $\exp(x\ln 2)$ at endpoints, reciprocating for negative arguments. For $0\le y\le8$ use the sum through degree 100 for $\exp y$, adding $2y^{101}/101!$ on the upper side since the subsequent ratio is below $1/2$. For the two-term log sums in §3.8 evaluate $2^x$ as $(2^{x/4})^4$ to keep the arguments in range. Use exact rational operations for (15). For (8) and the estimates in the companion §3 maximize over finite choices by taking the maxima of the lower and upper endpoints respectively, and bound absolute errors by the larger absolute interval endpoint. Use the unrounded bounds for all intermediate calculations.

## 9. Complete protocol and bit charges

**Implementation and privacy.** Preprocess deterministically for the public length, with all tensor and slice dictionaries described above. Pack the two-bit cells contiguously on each server, discarding the original when done. The client regenerates public parameters, maps $i-1$ to its embedded pair, and constructs the two entire lists before receiving any reply. Send each count followed by that many absolute starting bit addresses. Encode each integer by a unary string of ones of its binary length, then zero, then that many binary digits, using one digit for zero. Each server returns the requested two-bit cells in order. The client knows their positions and sums the products with its private coefficients modulo 3. By (1), the hidden projections of §3, the physical projection in §4.4 and the correction identity of §§6–7 this residue is the requested bit for every choice of coins. The full-list fallback uses the same read convention.

There is one message and one reply per server. No private hints, setup coins, other server messages or earlier query state are used. Counts, order and repetitions are included in the one-side list laws proved above. Filters, candidate eligibility and degrees are functions of the corresponding side's schedule and its local data, so deterministic list assembly and encoding preserve those laws. At fixed $n,DB$ the server's entire setup and honest trace including addresses, values, intermediate computations and reply are deterministic functions of the local query and database. This proves exact one-server view privacy.

**Storage.** Per hidden path the dictionary size is $O(2^h)$ per side by §3. Store grids for starts in §§7.1–7.2, all multiples of $1/K$ in $[0,0.194]$, including the constant number of width, window, group count, local permutation and rotation choices. Fresh uses of the grids share the stored arrays. The suffix dictionaries use $O((K+1)2^N)$ cells independently of all support sets and degrees. For a layout, partition the array into $2^{D-k}$ slices by $b_{\rm pre}$. Use raw bucket entries on side 1 and bucket Walsh entries on side 2. In the tensor each layout costs
$$
 O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells per side, shared over slots, tags, empirical classes at each fixed width, and difference lengths. The width-zero slices, endpoint raw arrays and root Walsh transform fit this bound. The root matrices, matching occurrences and two orders of §§4.2–4.4 select rows or local seeds, with no copy of a dictionary per order, occurrence or matrix. Only $H_\circ$ and the common quotient layout determine the root storage coordinates. The layout counts are absolute constants. With absolute addresses no retained auxiliary tables are required. Both the maximum and the sum of the two state sizes are $O(n)$ bits.

**Setup.** Transform whole arrays by binary Walsh butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting for each frequency interval. Each transform, permutation, padding or basis change takes polynomial bit work per cell. For tensor dictionaries operate along each coordinate factor for each fixed choice of the others. All slice and address maps, including ranks and inverse ranks, can use transient arrays indexed by the pivot or its rank built during public generation. All persistent tables together cost $2^m\operatorname{poly}(m)$ bit work after public generation. Root screening costs $2^{2d+o(m)}$ after local choices. In §§2 and 4 the root construction takes $2^{6d+o(m)}$ by the public tuple and quotient bounds. It includes the scans checking candidate coverage and all the local support tests. The private selection of the ranks, checks and tag coordinates for a query is charged below. In §3 all dictionaries of public choices, including local masks, suffix permutations, inverse maps, bucketing bases and permutations, take $2^{3h+o(h)}$ per split. In §6 we have $3r'\le1.25h$. The root degree tables can use block covers for each possible size $s$, reindexed to any $S$, and binomial counts without enumerating the suffix cube. They cost $2^{3\lceil N/16\rceil+o(m)}$ with polynomially many table counts, profiles and choices of degree. All public generation including finite tests fits $2^{0.68m+o(m)}$ since $3z_*<0.68$ and $3z_*/2<0.34$. Charging it to both servers gives $P=O(n^2)$.

**Client.** Charge the same public generation to the client. Draw the fair seeds and apply the block matchings of §4.2, test the candidates and construct the private $T_A$ once for the real projection, using $2^{2d+o(m)}$ extra bit work including the conditional means. The block tables cost $2^{o(d)}$ in total. Their exhaustive search counters have $2^{O(b\log b)}=m^{o(1)}$ bits. All $2^{d/b}$ first occurrence combinations are included in the counts below. A crude $2^{4h+o(h)}$ allowance per root key suffices before suffix expansion. Here a key includes occurrence combination on side 1, candidate copy, local profile, class counts, layout, $b_{\rm pre}$, slot, tag and bucket piece. Indeed constructing each hidden split uses at most $2^{h+o(h)}$ prefix masks by §3, and at most $2^{\ell+h'+o(h)}$ initial guesses and tests. Every passing guess extends, with at most $2^{o(h)}$ overhead per raw leaf since depth is bounded and each extension set is nonempty eventually. Raw lengths are at most $2^{h+o(h)}$. Compute real slots and flags forward by scanning the $2^\ell$ initial pivots and at most $2^\ell$ children per later prefix. Address and charge all records, including inactive ones. Precompute the §3 control and profile matrices once per parameter choice and index them by the guessed or actual profiles. Root slot assignments can scan $2^k$ candidates, and bucket terms can even be tested by looping over all $2^{r'+k}$ possibilities, with hidden-address scans of at most $2^{h+o(h)}$ per term. These estimates fit the allowance including grid repetitions. There are at most $2^{2d+o(m)}$ keys, so the total preliminary cost fits $2^{3z_*m+o(m)}$.

For list products skip empty factors. On side 1 enumerate the block-center product, intervals and subsets only for retained hidden and bucket entries. On side 2 enumerate exceptions as in §5, followed by the full-rank solutions in §6.2, for nonempty hidden lists. Those solutions always exist. Each product has polynomial initial overhead per key or preliminary tuple and polynomial work per emitted address, including phases, integer binomials, counters, random bits, addressing, temporary storage access, encoding and reconstruction. Every address uses $O(m+1)$ bits, including for intermediate arrays, and numerical operands have polynomial bit length. Thus $L\le2^{A_*m+o(m)}$.

**Communication, probes and online server work.** Each message uses $O(m+1)$ bits per address plus one count field of that order, and each reply costs two bits per entry. Every occurrence makes two persistent bit probes, including repetitions. The servers parse once, compute the two bit addresses, read and append the answer in polynomial bit work per entry, including counters and all transient reads and writes. They do no private-coefficient arithmetic. The sums across both servers satisfy $C,T,U\le2^{A_*m+o(m)}$. Finally $m=\lceil\log n\rceil+1$ and $\alpha-A_*=10^{-8}>0$ absorb all subexponential factors. Bounded fallback sizes are absorbed by constants. The six upper envelopes in claim order have exact indices $\alpha,1,\alpha,2,\alpha,\alpha$.
