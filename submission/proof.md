# Two-server retrieval by covering physical slices and reusing pivot positions

## 1. Result and conventions

Let $\alpha=3868899/5000000=0.7737798$. For every integer $n\ge2$, static $n$-bit database and $i\in[n]$, the scheme below retrieves bit $i$ in one round from two noncolluding servers. It has perfect correctness on every random branch and perfect privacy of each server's complete view. The client has no setup hint or previous state. One uniform choice gives, in the worst case,
$$
 T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2).
$$
These are growth bounds with very large constants. There is no absolute constant probe claim.

**Source and new ideas.** We build on our 49389752-8c6e-42a6-8ec3-a9090323b05d (reported index 0.7737885), following 364c3d7b, cf7420a0, 7ee6d636, 3629877d, 70d19495, carni-ships' ee2eeb86 and the line through 9b6fd716. Henzinger and Ragavan (EUROCRYPT 2026) reconstruct derivatives from nearby evaluations. The present scheme uses linear reads of Walsh projections and corrections. We retain the root, synchronized interpolation, physical half orientations, simultaneous load method and the earlier pair and quartet selectors. The new first hidden projection groups physical words by sets of zeros they share. A constant family of partitions lets each real term find a representative set even though storage has to work for every displacement and anchor. We reindex the remaining words, use some of the new pivot bits to control the next selection, and let a position remain unfixed twice. A control can itself be uncertain. We count both discrepancy choices and separately pay for a rare input on which a whole group of masks vanishes. The price calculation uses the joint law of the reference, physical displacement and selected positions. The two §3 companions and this file give all proofs independently of prior submissions. The submitting account is FLYING-SNUFALUF. AI assistance included design, computation, writing and review.

Use binary spaces for indices and binary arithmetic for matrices and shifts. A binary vector also denotes its support, $|x|$ its weight. Write $\log=\log_2$, $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity at the ends, $I(x)=1-H((1+x)/2)$. All decimals are rational. Fix
$$
 K=10^{20},\quad Q_0=2^{50},\quad Q_{\rm ph}=2^{128},\quad
 A_*=0.77377975,\quad z=1-A_*,\quad f=0.41503749.
$$
Use public lexicographic orders (first optimizer for ties), contiguous blocks longer first, binary integer encoding and fresh independent fair bits unless reuse is specified. All public choices are computed from the input length. Test dimensions before use. If $d,h$ at the root or $d',\ell$ of a required split are nonpositive, or a required dimension, count or construction test fails, use the public full-list protocol for that whole input size. In this fallback alone each server keeps one uncoded two-bit field cell per database bit. Each query lists all starting addresses $0,2,\ldots,2n-2$ in order. Each reply gives all requested cells and the client takes its bit. Discarding a failed candidate label as part of the public selection is allowed. Whole-size fallback is triggered by failure of the required construction or surviving capacity. Zero bucket widths and zero uncertainty are allowed. Perform all fallback tests on the public parameters alone before generating any query, including the length bound on window error in §4. This includes testing every required rank and load cap and checking that at least $2^l$ root embedding pairs survive. Never base fallback on a private index, mask or activity choice. An empty local class schedule simply makes that window inactive with a dummy graph. Below we prove eventual success of all tests. The grids have fixed finite sizes, independent of $n$. A slot is a position in a public schedule. The client can disable its contribution by assigning zero coefficients.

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

For each candidate form a rank-$h_0$ matrix $T_a^0$ checking its ones by coordinate rows. Add $r_0$ parity rows zero on those positions. Outside them start with $I_{r_0}$ and take subsequent columns outside all sums of at most $2\tau-1$ earlier outside columns. There are fewer than $(2d+1)^{2\tau}<2^{r_0}$ forbidden sums, enumerable in $2^{o(d)}$ work. The last column of any nonempty dependency of size at most $2\tau$ would violate the construction. Complete to rank $h_0$ by independent coordinate rows.

Choose a binary $2d$ by $h$ matrix $R$ greedily, minimizing the conditional expectation of a sum under independent uniform completion. Include the indicator that $R$ lacks column rank and the average over candidate labels of the number of nonzero left-kernel vectors of $T_a^0 R$. The initial sum is at most $2^{h-2d}+2^{h_0-h}=o(1)$ by counting nonzero kernel vectors. At the root also include the total number of nonzero left-kernel vectors of the two restrictions of $R$ to its first and last $d$ rows. Their initial mean is at most $2^{1+d-h}=o(1)$. Finally at the root add $\mathcal P/(32(1+\mu))$ for the nonnegative exact price in §7.4 with $\mu=\mathbb E\mathcal P$ under the initial uniform choice of $R$ and additional uniform rows. The price is specified before any label selection, using the public size parameters alone.

Given $j$ columns the column-failure probability is one on a dependent prefix, else $1-\prod_{i=j}^{h-1}(1-2^{i-2d})$. For any of the left kernels with $s$ rows and prefix rank $r$ the conditional count is $(2^{s-r}-1)2^{j-h}$. Try every possible next column and take a minimizer. The final sum, still averaging the price over extra rows, is at most its initial value. Thus $R$ has full column rank. At the root both halves have full row rank and $\mathbb E[\mathcal P\mid R]\le32(1+\mu)$, since the initial potential is below $1/16$ eventually. Retain labels with the required full row rank after $T_a^0$. The basic local procedure retains $1-o(1)$ of its entire cube. In the mixed ranges of §3 this matrix selection is replaced by a list covering all slab anchors. At the root more than half the entire cube survives eventually.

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
Take $b=2d$ at the root (the local application in §3 can use larger $b$ and the corresponding $S(b)$) and one indicator of $\pi\mathcal S_{a,t}$ in $\mathbb F_2^D$ for each constraint with a trivial $\mathcal Z$. Build one ordered basis of the quotient by §2.2, using each new column as $v$ until the first $k_t$ columns are complete, then freezing that table. Its final mean is $2^{k_t-D}|\mathcal S_{a,t}|\le1$. If $V_t$ is the lift under $Z$ of the first $k_t$ directions, each coset of $V_t+\operatorname{im}R$ meets the set in at most $S(b)$ words by the load bound and injectivity. Same-width layouts always use the same basis. There are at most $2^{2d}2^{32}$ root constraints for large $d$, and the local count is bounded in §3. Root work in §§2.1–2.2 fits $2^{6d+o(d)}$ apart from the explicitly charged price oracle. This allows loops over all candidates and pivot words, and at most $2^{2d}$ trials and $2^{2d}$ arguments per step per anchor and fixed layout.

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
In particular the reference pivot and tag do not change with the basis. With $b$ fixed, distinct $g$ give distinct $p$ because of independence modulo $R$, all in the same coset of $V_t+\operatorname{im}R$. At the root there are at most $S(2d)$ choices of $g$ with $p\in\mathcal S_{a,t}$. In range H of §3 use the corresponding local load cap. The mixed ranges of §3 use (3) directly before the different bucketing described there. This applies whether we fix $\gamma$ and solve for $u$ or the reverse. A root heavy class always uses the base complement, $k=0$ and a single slot.

## 3. Hidden coordinate split

The companion files `hidden.md` (algorithm) and `rates.md` (counts) prove §3 in full, using §§1–2 above. Here is its interface. In the root correction use a physical orientation from §4 and write the resulting hidden index as $\zeta\in\mathbb F_2^h$. Let $V_*$ be the public quantity defined in §7.1, computed using the root tag. When its support and target conditions hold the hidden split gives an exact private split of $e_\zeta$ on the supported arrays with worst-case rates
$$
 (1-w,B_{V_*}(w)),\qquad
 B_{V_*}(w)=C_*+(D_*-\kappa V_*)w,\quad
 C_*=0.087743,\quad D_*=4.55275,\quad \kappa=0.22716,\quad \xi_0=-0.012405
 \tag{8}
$$
for each required $0<w\le0.195$, allowing $o(1)$ in rates. Here $V_*\in[\widetilde b_1,y_1/2+b_0]$ for the constants in §7.1. The slope lies between 3 and 6, $B_{V_*}(0.195)<1$, and the same $V_*$ applies to the entire slot. Dummy generation has the same respective marginal list laws.

For a start $e_0\in[0,0.194]$ which is a multiple of $1/K$, divide $[e_0,0.195]$ into $K$ equal steps. Place independent splits at every positive grid point, including a positive start, between the raw endpoints of §1. A difference between neighboring splits fits the rates at its left point plus $10/K$ in each component by concatenation. At the first piece these rates at $e_0$ cover the first actual split operands even if $e_0=0$. Charge its initial raw operand separately in §7. The final pair fits $(0.805,1)$. Every positive parameter $w$ is at least $0.195/K$ and for fixed $h$ the possible window lengths and numbers of path points come from sets of bounded cardinality. The rate estimates are uniform in the changing public parameters as shown in §3. Each path has $O(2^h)$ dictionary cells per side.

## 4. Root projection and classification

Set $l=\lceil\log n\rceil$ and zero-pad to $2^l$ cells, using the binary address $i-1$. In §2 take $m=l+1$, $d=\lfloor zm/2\rfloor$, $N=m-2d$ and use its $h,D$. Here $M=2^{32}$ and $\theta_i=i/(2M)$ for $0\le i\le M$. The light class uses $|p|\le(1+\theta_1)d$. Middle classes $2\le i<M$ use $(1+\theta_{i-1})d<|p|\le(1+\theta_i)d$. Heavy, class $M$, takes all $|p|>(1+\theta_{M-1})d$. Write $\theta=\theta_i$, $x=\theta_{i-1}$, and $\rho=1-H(\theta)$, including $\rho=0$ on heavy. The symbol $x(q)$ below will denote a separate vector-valued function.

For bucket grouping use one layout per non-heavy class with
$$
 k^{\rm req}=D-\left\lceil\log\sum_{i=0}^{\lfloor\theta d\rfloor+\tau}\binom{d+\tau}i\right\rceil.
$$
Take for $\mathcal S_{a,t}$ the words of $\mathcal G_a$ of weight at most $(1+\theta)d$. They add at most $\lfloor\theta d\rfloor+\tau$ ones among at most $d+\tau$ positions. This proves (2), and $k^{\rm req}=\rho h+o(h)>0$ eventually by §3.1. Indeed $\theta<1/2$ for each fixed non-heavy class, so eventually the sum is between its last term and $(d+\tau+1)$ times that term. Its logarithm is $dH(\theta)+o(d)$. Use $k=k^{\rm req}$ by the full quotient basis construction. Heavy uses $k=k^{\rm req}=0$.

**Screening.** Split the $2d$ physical positions of the root pivot into two halves $J$ of size $d$. For every positive hidden path point $w$ possible in §3, form $\ell=2\lfloor wh/2\rfloor$. This is less than $d$ eventually. In each half use the cyclic intervals $T$ of length $\ell$ starting at $\lfloor i d/Q_{\rm ph}\rfloor$, $0\le i<Q_{\rm ph}$, coordinates from zero. For every such path point construct the local §2.1 procedure first, with $2d'=\ell$, without root terms, with the modifications in §3.1 for each range, including screening on the slab alone in the mixed ranges. If any length occurs under two different rules, test both. Keep root candidates $K'$ only if $\mathbf1+K'_T$ belongs to the successful local slab labels at every one of these windows. A uniform $K'$ on the entire cube has uniform restriction to each window. Thus screening loses $o(1)$ of the cube by a union bound over a fixed finite family. There is no circularity. Include all possible starts on the fixed mesh before computing $R$. After the root §2.1 selection assign the padded cells in order to the first $2^l$ pairs (retained pivot, $N$-bit suffix) and put zero elsewhere. The more-than-half fraction suffices since $m=l+1$. Order first by pivot, then by suffix. The client divides $i-1$ by $2^N$. The quotient indexes the retained pivots from zero and the remainder is the suffix. A table of pivots by rank suffices for this conversion.

The root extension and suffix mask are coupled. Set
$$
 G=\begin{pmatrix}R\\G'\end{pmatrix},\qquad G'\in\mathbb F_2^{(N-2d)\times h}. \tag{9}
$$
This fits because $N\ge2d$. Use §2.1 with the price in §7.4 to choose $R$ and then fix $G'$ as proved there. The average in constructing these public matrices is over independent fair binary entries prior to fixing them. All realized queries use the resulting fixed matrices.

Use (3) with $D_0=0$, the common $G$ of (9), and put the projection on **side 2**. For each layout run every $b$ and every tag $u\ne0$, with $S(2d)$ slots or one on heavy. In (4) the client determines the $g$ whose $p$ is assigned to this layout and class, in order, with $\gamma=u+M_t(b,g)+c$. This partitions all corrections. Put the true $(g,\gamma)$ in the corresponding slots. A term with actual pivot outside the retained set is identically zero, so deactivate its slot. Assignment and activity are private.

**Physical halves.** Extend each half $J$ to an ordered set $H_J$ of $h$ independent rows of $R$, with that half first. This is possible by §2.1. For each layout and each fixed $b$, index the correction dictionary of this orientation by $(\zeta,q,\text{suffix})$ instead of $(\gamma',q,\text{suffix})$, using
$$
 \zeta=K'|_{H_J},\quad K'=Z_t(b,q)+R\gamma',\quad
 \gamma'=(R|_{H_J})^{-1}(\zeta+Z_t(b,q)|_{H_J}).
$$
This is bijective for every $q$. For a true slot set $K'=Z_t(b,g)+R\gamma$ and $\delta=Ru$, so $p=K'+\delta$. For a nonempty position set $T$ write
$$
 L(T)=y_1(2|p_T|/|T|-1)+b_0+(\widetilde b_1-b_0)|\delta_T|/|T|
$$
with the constants in §7.1. Select the half maximizing $L(J)$. It has score at least $V_*-o(1)$ by averaging, since $|p|>(1+x)d$ except on light, and on light $x=0$, $|p|\ge d-\tau$ by the selector. For each hidden path point in this orientation select a maximizing window within the half. The average over all starts is $L(J)$. Moving a best start by at most $d/Q_{\rm ph}+1$ loses at most $(2y_1+|\widetilde b_1-b_0|)(d/Q_{\rm ph}+1)/\ell$ in score. By $w\ge0.195/K$ and §8, $L(T)\ge V_*-10^{-10}$ eventually. Before assigning labels, preprocessing and query generation both check the following public bound $y_1\tau/d+(2y_1+|\widetilde b_1-b_0|)(d/Q_{\rm ph}+1)/\ell\le10^{-10}$ at every required length, using the whole-size fallback if any check fails. Its left side tends below the threshold by the same grid estimate.

Schedule both orientations on every slot with independent coins and give all but the selected one coefficient zero. Use dummy choices of $g,\zeta$ on inactive copies, with the prescribed dummy list laws. The required correction in the chosen orientation is
$$
 e_\zeta\otimes e_g\otimes e_{x(g)+Y},\quad
 x(q)=r+EU(b,q)=x_0+E_0 q,\quad
 S=\{i:(Gu)_i=0\},\quad Y=y\mathbf1_S. \tag{10}
$$
Here $E_0$ consists of the last $k$ columns of $EU$. The client may use $(r,E)$ in constructing side 1 lists and $y$ in constructing side 2 lists. Their respective laws are fixed. In particular on side 2, given $y$, $E+\Delta M_a$ in the projection is uniform and $\Delta$ is fixed. The seeds describe lists locally and are never sent separately. Keep the **same** $\zeta$ for the entire slot in this orientation, including every shifted $q$ of §6. Its inverse $\gamma'$ can vary with $q$. Screening implies all arrays in $\zeta$ at fixed $q$ and suffix vanish when a window label fails the corresponding success test, independently of $q$. Thus the same restriction holds on every linear combination along $q$ and suffix. This is why the restricted identities of §3 apply through every tensor product.

## 5. Folded suffix lists

For fixed support set $S$ of size $s$ on the $N$ coordinates, the first side uses a shift $w$ and the second uses $Y$ supported on $S$. The target is $e_{w+Y}$. For every class use $\lambda=0.46778$, $\eta=0.21041$.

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

**Prices.** Let $R_s(j)$ be the exact first length, counting repetitions. Let $F_s(j)$ be the maximum second length over integers $0\le a\le\lfloor\lambda s\rfloor$. Both are computable by polynomially many binomial operations after the cover counts are known. For the latter sum $\binom a{k'}\binom{N-a}{w'-k'}$ over exceptional pairs $(w',k')$ of total weight and intersection. This also permits enumeration using the two corresponding subsets in polynomial time per entry plus polynomial setup per list. Use $t=0.17085$, $v=2.6903$ throughout and define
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

Put $r'=\lfloor f k^{\rm req}\rfloor$ and $\nu=r'/h=f\rho+o(1)$, zero on heavy. On a non-heavy layout of dimension $k$, choose binary $k\times r'$ matrices $P,H_0$ with first $j$ columns $P_j,H_j$. Let $Z_0$ count nonzero $v'\in\mathbb F_2^{r'}$ with no coordinate satisfying $(Pv')_s=0$ and $(H_0v')_s=1$. Put
$$
 W_j=\sum_{0\ne v'\in\mathbb F_2^j}2^{k-|P_jv'|}.
$$
Independent uniform rows have $\mathbb E Z_0=(2^{r'}-1)(3/4)^k$ and $\mathbb E W_j=(2^j-1)(3/2)^k$. By §8, $f<\log(4/3)$, so $r'\le f k$ gives the former $o(1)$ for each non-heavy class. Greedily fix row pairs minimizing the conditional mean of
$$
 Z_0+\sum_{j=1}^{r'}\frac{W_j}{2(r'+1)2^j(3/2)^k}.
$$
This starts below 1 eventually. Compute it exactly by summing over vectors, using the same independent factors on unfixed rows. The work is $2^{3r'}\operatorname{poly}(h)$ by testing all row pairs. We get $Z_0=0$ and $W_j\le2(r'+1)2^j(3/2)^k$. Thus for **every** $y'\in\mathbb F_2^k$ the matrix $L=H_0+\operatorname{diag}(y')P$ and every initial column block $L_j$ have full column rank. Indeed any nonzero input has an output one in a position immune to the mask.

### 6.2. Two representations at each frequency

For a slot in (10) draw fresh uniform $y'$ and $B_{\rm full}\in\mathbb F_2^{N\times r'}$. Put $i'=g+y'$, $L=H_0+\operatorname{diag}(y')P$, $C_{\rm full}=B_{\rm full}+E_0L$. Use $(i',B_{\rm full})$ on side 1 and $(y',C_{\rm full})$ on side 2. Subscripts $B_j,C_j$ below denote the first $j$ columns of these matrices, with $B_0,C_0,L_0$ having zero columns. For frequency $\beta$ of the suffix define the following bucket functionals
$$
 F_{j,\beta}=\sum_{v'\in\mathbb F_2^j}\chi_\beta(x(g+L_jv')+B_jv')e_{g+L_jv'},\qquad 0\le j\le r'.
$$
Take as pieces the top $F_{r',\beta}$ and differences $F_{j-1,\beta}-F_{j,\beta}$ for $1\le j\le r'$. They sum to $F_{0,\beta}=\chi_\beta(x(g))e_g$.

On side 1 each piece is a list of pairs $(q,w)$ representing $\chi_\beta(w)e_q$, with client-only signs or zeros. On top list $(q,x(q))$ for every $q$, using only $q=g$ for $v'=0$. For each nonzero $v'$ of the top, list
$$
 q=i'+H_{r'}v'+b',\quad \operatorname{supp} b'\subseteq\{s:(P_{r'}v')_s=0\},\qquad w=x(q)+B_{r'}v'.
$$
The desired $q=g+L_{r'}v'$ occurs by taking the restriction of $y'$ to that zero set. A difference uses the same rule at $j$ only for $v'$ ending in 1, with negative sign since the other terms cancel. Thus shifted list lengths are at most $W_{r'}$ and $W_j$ respectively.

On side 2, $x(g+L_jv')+B_jv'=x(g)+C_jv'$. Inverting in the bucket coordinate and summing over $v'$ gives
$$
 F_{j,\beta}=2^{j-k}\chi_\beta(x(g))\sum_{\omega:\ L_j^\top\omega=C_j^\top\beta}\chi_\omega(g)\chi_\omega .
$$
Full column rank gives exactly $2^{k-j}$ solutions, enumerable by elimination. A difference uses both lists with their signs at length $3\cdot 2^{k-j}$. On heavy take $r'=k=0$ and the sole top piece, with empty bucket.

### 6.3. Product identity and privacy

For each bucket piece use a fresh path of §3 for $e_\zeta$, with the start specified in §7. For each hidden path difference $J'$ use the degree specified in §7. On side 1 take products of its side-1 representation, each raw bucket row $e_q$ and the §5 first list at the corresponding $w$. On side 2 at each exceptional $\beta$ take products of its side-2 representation, the bucket Walsh rows above and $\chi_\beta$ of the suffix, with the additional factor $2^{-N}E_\beta$ in the coefficients. In the frequency expansion the corresponding first product supplies $2^{-N}P_\beta$ times the same bucket piece, since $P_\beta$ does not depend on $w$. Both sides together thus supply $2^{-N}\chi_\beta(Y)$ times that piece, tensored with $J'$ and the suffix row. Sum over hidden differences, bucket pieces and frequencies to obtain (10). Use the overall minus sign of §2.3 for active corrections and coefficient zero everywhere on dummies.

For each side, all slots are processed in public order. Conditional on all root data and the target, the side-1 pair $(i',B_{\rm full})$ is uniform, and the side-2 pair $(y',C_{\rm full})$ is uniform since $B_{\rm full}$ masks the translation even given $y'$. The joint law of the prefixes on either side follows from this single uniform pair. These pairs are fresh across slots. Each hidden path has fixed one-side law even given its parent coins by §3. The two sides use only their respective local seeds from §4 and §6 plus public choices and these path lists. This establishes privacy for the entire construction once the filters and degrees below are seen to be local or public. The assignments of true terms, activity, phases and signs remain wholly with the client.

## 7. Public path starts from the flip count

### 7.1. How large can the first raw list be?

For a class with lower cutoff $x$ and a nonzero tag $u$, let $\delta=Ru$, $\omega=|\delta|/(2d)$. These are public. The unshifted initial raw operand in the top uses a candidate hidden address $\zeta'$ and bucket position $q$. Compute $\gamma'$ by the inverse of §4. At every non-light class retain this operand only for
$$
 K'=Z_t(b,q)+R\gamma',\qquad d-\tau\le |K'|\le d+\tau,\qquad |K'+\delta|>(1+x)d. \tag{12}
$$
At the required pair $q=g,\gamma'=\gamma$ the last test is the class condition by (4). If the slab test fails, the entire suffix at that actual pivot vanishes in the embedded array. Thus this change is exact on the padded input. Light uses no test.

Take constants
$$
 Y_0=1.54,\quad Z_0=0.894,\quad y_1=0.62293035,\quad
 b_0=-0.036715374,\quad b_1=-0.105381249 .
$$
Here $Z_0$ is a scalar local to this estimate. Set
$$
 E(x,\omega)=xy_1+(1-\omega)b_0+\omega b_1,\qquad
 e=\max(0,\min(0.194,\lfloor K E(x,\omega)\rfloor/K)).
$$
Use $e$ for the top start. It is zero on light. The physical windows and the hidden rate use
$$
 \widetilde b_1=b_1+\xi_0/\kappa,\qquad
 V_*=xy_1+(1-\omega)b_0+\omega\widetilde b_1=E(x,\omega)+\xi_0\omega/\kappa .
$$
Write $B(w)=B_{V_*}(w)$ in §§7.2–7.3. These public parameters are common to all lifts of this class and tag. The raw filter below uses the original $b_1$.

To count (12) use the uniform distribution on all words $K'$ and signs $\sigma_i=2K'_i-1$. A passing word has $|\sum_i\sigma_i|=2\big||K'|-d\big|\le2\tau=O(d^{2/3})=o(d)$ and $\sum_i(-1)^{\delta_i}\sigma_i>2dx$. In particular $Z_0^{\sum_i\sigma_i/2}\ge Z_0^\tau=2^{-o(d)}$. Hence
$$
 Y_0^{\sum_i(-1)^{\delta_i}\sigma_i/2} Z_0^{\sum_i\sigma_i/2}
 \ \ge\ Y_0^{dx}2^{-o(d)}.
$$
The expectation factors, with per-coordinate mean $(\sqrt{Y_0 X}+1/\sqrt{Y_0 X})/2$ for $X=Z_0$ on unflipped or $X=1/Z_0$ on flipped positions. This follows by averaging the two signs in each position. By §8,
$$
 y_1<\log Y_0,\quad b_i<\log Y_0+\log X+2-2\log(1+Y_0 X)
$$
for $i=0,1$ with these respective $X$. Markov gives at most $2^{2d-d E(x,\omega)+o(d)}$ passing words. Combining with the trivial $2^{2d}$ yields at most $2^{D+(1-e)h+o(h)}$, since $h=d+o(d)$. This also holds on light. For fixed $u$, $(b,q,\zeta')\mapsto K'$ is bijective, so this bounds the whole unshifted initial raw list at that tag, apart from $2^{o(h)}$ slot factors and the constant number of orientations.

### 7.2. Synchronizing just the required terms

For bucket difference $j$ use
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
Indeed there are $2^{D-k}$ buckets. The first lift costs $2^k+W_{r'}\le2^{k+o(h)}$ on top and $W_j\le2^{k-\Delta_j h+o(h)}$ on a difference. The second representation uses $2^{k-r'}$ and $3\cdot2^{k-j}$ rows per frequency respectively. These follow from §6, $f<\log(4/3)$ and $k=k^{\rm req}$. An unsynchronized difference starts at zero and its own first raw operand fits its ordinary first rate. The shifted top sublist left at an unsynchronized ending $j$ has at most $W_j$ pairs, so its initial raw rate is at most $1-\Delta_j<1-e$. Sum over at most $h$ endings. The unshifted part fits by §7.1.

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

### 7.4. Exact public price

Let $(a_i,b_i)$ be the assigned rates of piece $i$ including the $20/K$ in both components. By the product construction, counting all buckets and all $2^{o(h)}$ slot factors at this tag, the two lists have lengths at most
$$
 2^{D+h a_i+o(h)}R_s(j_s),\qquad 2^{D+h b_i+o(h)}F_s(j_s).
$$
All public rate calculations use rational inputs. In particular $\nu=r'/h$ here and $s=N-|Gu|$. The lift length $r'$ is calculated from the requested dimension, prior to any matrix selection.

For each piece and size choose $j_s\in\{-1,\ldots,N\}$ to minimize the exact dyadic
$$
 2^{\lceil h a_i\rceil-\lfloor mA_*\rfloor}R_s(j_s)
 +2^{\lceil h b_i\rceil-\lfloor mA_*\rfloor}F_s(j_s). \tag{13}
$$
Equate the two exponent bounds from (11) for real degree, ignoring polynomial factors and initially omitting $2vN/K$. Round to an integer in range, using $-1$ below zero and $N$ above $N$. In those two cases the first or second list vanishes and the other exponent increases by at most a constant compared with the crossing (the surviving exponent is monotone in the favorable direction beyond the crossing, with a possible one-step cost at $-1$). Thus the log of the minimum is bounded above by
$$
 \frac{h(a_i+t b_i)-m(1+t)A_*+Nt\log M_0+s(V+tB)}{1+t}
 +2vN/K+O(\log(m+1)).
$$
Here $V,B,M_0$ have the §5 meanings. This follows by adding the first exponent to $t$ times the second to cancel the degree.

Synchronized first pieces receive the same degree by the common rates and public tie rule. Denote each minimum by $D_{i,s}$ with dependence on $|Ru|$ implicit. In §2.1 use
$$
 \mathcal P=2^D\sum_{u\ne0}\sum_i D_{i,N-|Gu|}.
$$
Before $R$ or the bucket directions have been chosen this defines an exact dyadic price table in the two counts $|Ru|,|G'u|$. It uses no actual retained directions, labels or private target. The number of starts and path lengths is bounded by constants, including as $h$ varies. Only the $O(h+1)$ bucket piece count per layout can grow.

Write $W=(V+tB)/(1+t)$ using the §5 suffix parameters and
$$
 p_1=1/(1+2^W),\qquad Q=t\log M_0+(1+t)\log((1+2^W)/2).
$$
Before greedy fixing, for any one nonzero tag, the vector $Gu$ has independent fair bits with $\delta=Ru$ occupying its first $2d$ positions. Weighting by $2^{Ws}$ and normalizing multiplies the mean by the factor $((1+2^W)/2)^N$ and changes the bits to independent ones with probability $p_1$. More precisely $\mathbb E[2^{Ws}H_0(Gu)]=((1+2^W)/2)^N\mathbb E_{p_1}[H_0(Gu)]$ for any function $H_0$.

Under this biased law consider the rate factor $2^{h(a_i+t b_i)/(1+t)}$. Bound a maximum by a sum before averaging. The $20/K$ additions cost at most $40/K$ in weighted rate. Before this grid allowance consider three cases.

* Final pieces cost at most $0.805+t$.
* Write $E=E(x,\omega)$. For $E>0.194$ the start is capped at $0.194$ and $\kappa E+\xi_0\omega\ge0$ by §8. The ordinary bound is at most $1+tC_*-0.194g_*$.
* For $E\le0.194$ use $e\ge E-1/K$, even if $E<0$. In §7.3 the coefficient of the saving lies between zero and one. Charge another $1/K$ for rounding. The ordinary bound becomes
$$
 1+t(C_*-\nu)-[g_*+t(\kappa E+\xi_0\omega)]E .
$$
The biased probability of a particular $\omega$ is at most $2^{-2dD_2(\omega\Vert p_1)}$, by the binomial bound in §3.1, with
$$
 D_2(s\Vert p)=s\log(s/p)+(1-s)\log((1-s)/(1-p))
$$
using continuity. Recall $h=d+o(m)$, $x=\theta-1/(2M)$ and $\nu=f(1-H(\theta))+o(1)$, also on light and heavy. Thus the last case can use a common rate bound given by the supremum on $0\le\theta\le1/2,\ 0\le\omega\le1$ of
$$
 J(\theta,\omega)=1+tC_*-tf+tfH(\theta)
 -[g_*+t(\kappa E+\xi_0\omega)]E-2(1+t)D_2(\omega\Vert p_1).
$$
There are only $2d+1$ possible flip counts. This formula charges the probability in precisely the units of the numerator of $h/(1+t)$ times a rate.

This function is concave. In a direction $(u,v')$ put $dE=y_1u+(b_1-b_0)v'$. The contribution of the quadratic to the second directional derivative is
$$
 -2t\kappa(dE+\xi_0 v'/(2\kappa))^2+t\xi_0^2(v')^2/(2\kappa).
$$
The positive coefficient is below one. The second derivative of the divergence in its first argument is $1/(\ln(2)\omega(1-\omega))\ge4$, and $H$ is concave. This proves the claim in the interior and extends the tangent bound by continuity. With $h_*=g_*+t(2\kappa E+\xi_0\omega)$ the two derivatives are
$$
 J_\theta=tf\log((1-\theta)/\theta)-h_*y_1,\qquad
 J_\omega=-(b_1-b_0)h_*-t\xi_0 E-2(1+t)\log\frac{\omega(1-p_1)}{(1-\omega)p_1}.
$$
Use a single interior point and upper bound $J$ everywhere by its value there plus the sum of the absolute derivatives, since coordinate distances are at most one. For $\psi_0$ bounding all three cases, the biased mean of the sum of rate factors is at most $2^{h(\psi_0+100/K)/(1+t)+o(m)}$. This also covers the tag-dependent set of pieces by the uniform polynomial multiplicity.

Restoring the factors outside the biased mean and counting all tags using $D+h=2d$ gives
$$
 \log\mu\le
 \frac{2d(1+t)+h(\psi_0+100/K)+NQ-m(1+t)A_*}{1+t}
 +2vN/K+o(m). \tag{14}
$$
Section 8 bounds this by $o(m)$ since $2d/m\to z$, $h/m\to z/2$, $N/m\to1-z$ and $2v(1+t)<16<50$.

For the conditional mean in §2.1, if any unchosen column has nonzero coefficient in $u$, $Ru$ is still uniform, otherwise it is known. The independent $G'u$ is uniform. Sum by the two weights with binomial counts. This takes at most $2^{2d+h+o(m)}$ extra work, testing all columns and summing over tags. After choosing $R$ fix $G'$ row by row minimizing the conditional mean. Its unfixed rows add a binomial number of ones. This takes $2^{2h+o(m)}$ work. All tables and sums are dyadics of polynomial bit length before §2.1's single normalization. Thus $\mathcal P\le32(1+\mu)\le2^{o(m)}$ deterministically. Restoring $2^{\lfloor mA_*\rfloor}$ and all uniform subexponential factors bounds each correction list by $2^{mA_*+o(m)}$. The root projection adds $2^N=2^{mA_*+O(1)}$ entries. These are worst-case guarantees.

## 8. Numerical certificate

Use the decimal inputs already specified. In §3 let $c=\log(3/2)$, so $1-c>f+9\cdot10^{-9}$. The §7 constants satisfy $g_*=0.2221626625$, $\log Y_0>0.6229303509$, and the right sides for $b_0,b_1$ exceed $-0.0367153735,-0.1053812487$ respectively. The slope $D_*-\kappa V_*$ lies between 4.48 and 4.60 by $\widetilde b_1\le V_*\le y_1/2+b_0$. Direct substitution gives $B_{V_*}(0.195)<0.984$, $0<g_*+t\kappa V_*<1$, $|\widetilde b_1-b_0|<0.13$, $4K/(0.195 Q_{\rm ph})<10^{-14}$ and $0.194\kappa+\xi_0>0$. We have
$$
 0.75031901513<W<0.75031901514,\quad
 0.37283317415<p_1<0.37283317416,\quad
 Q<q=0.685091027 .
$$
At $(\theta,\omega)=(0.201366781003,0.373918406310)$,
$$
 J<0.981346862172,\qquad |J_\theta|<10^{-11},\qquad |J_\omega|<10^{-11}.
$$
The cap costs $1+tC_*-0.194g_*=0.971891335025$ and the final pair costs at most $0.805+t=0.97585$. Hence $\psi_0=0.98134687$ bounds all three cases, and
$$
 (1+t)A_*-z(1+t+(\psi_0+100/K)/2)-(1-z)q
 >2.09\cdot10^{-7}>50/K. \tag{15}
$$

**Reproduction by rational arithmetic.** Values in the certificate columns are rounded conservatively. One calculation for both sections works with interval endpoints on a $10^{-42}$ lattice, enclosing every operation outward. For positive logarithm arguments reduce each endpoint by exact powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding $2w^{121}/(121(1-w^2))$ on the upper side by geometric comparison. Divide by the enclosure of $\ln 2$ and restore the power of two. For $2^x$ use $\exp(x\ln 2)$ at endpoints, reciprocating for negative arguments. For $0\le y\le8$ use the sum through degree 100 for $\exp y$, adding $2y^{101}/101!$ on the upper side since the subsequent ratio is below $1/2$. All needed nonnegative exponential arguments are in range. Use exact rational operations for (15). For (8) and the estimates in the companion §3 maximize over finite choices by taking the maxima of the lower and upper endpoints respectively, and bound absolute errors by the larger absolute interval endpoint. Use the unrounded bounds for all intermediate calculations.

## 9. Complete protocol and bit charges

**Implementation and privacy.** Preprocess deterministically for the public length, with all tensor and slice dictionaries described above. Pack the two-bit cells contiguously on each server, discarding the original when done. The client regenerates public parameters, maps $i-1$ to its embedded pair, and constructs the two entire lists before receiving any reply. Send each count followed by that many absolute starting bit addresses. Encode each integer by a unary string of ones of its binary length, then zero, then that many binary digits, using one digit for zero. Each server returns the requested two-bit cells in order. The client knows their positions and sums the products with its private coefficients modulo 3. By (1), (3), §3 and the correction identity of §§6–7 this residue is the requested bit for every choice of coins. The full-list fallback uses the same read convention.

There is one message and one reply per server. No private hints, setup coins, other server messages or earlier query state are used. Counts, order and repetitions are included in the one-side list laws proved above. Filters are public predicates on that side's data and degrees are public, so deterministic list assembly and encoding preserve those laws. At fixed $n,DB$ the server's entire setup and honest trace including addresses, values, intermediate computations and reply are deterministic functions of the local query and database. This proves exact one-server view privacy.

**Storage.** Per hidden path the dictionary size is $O(2^h)$ per side by §3. Store grids for starts in §§7.1–7.2, all multiples of $1/K$ in $[0,0.194]$, including the constant number of width, orientation, physical partition, group count, permutation and rotation histories. Fresh uses of the grids share the stored arrays. The suffix dictionaries use $O((K+1)2^N)$ cells independently of all support sets and degrees. For a layout, partition the array into $2^{D-k}$ slices by $b$. Use raw bucket entries on side 1 and bucket Walsh entries on side 2. In the tensor each layout costs
$$
 O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells per side, shared over slots, tags, empirical classes at each fixed width, and difference lengths. The ordinary heavy slices, endpoint raw arrays and root Walsh transform fit this bound. The layout counts are absolute constants. With absolute addresses no retained auxiliary tables are required. Both the maximum and the sum of the two state sizes are $O(n)$ bits.

**Setup.** Transform whole arrays by binary Walsh butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting for each frequency interval. Each transform, permutation, padding or basis change takes polynomial bit work per cell. For tensor dictionaries operate along each coordinate factor for each fixed choice of the others. All slice and address maps, including label ranks and inverse ranks, can use transient arrays indexed by the pivot or its rank built during public generation. All persistent tables together cost $2^m\operatorname{poly}(m)$ bit work after public generation. Root screening costs $2^{2d+o(m)}$ after local choices. In §2 the root construction takes $2^{6d+o(m)}$. In §3 all dictionaries of public choices, including local masks, physical partition indices, inverse maps, bucketing bases and permutations, take $2^{3h+o(h)}$ per split. In §6 we have $3r'\le1.25h$. The root degree tables can use block covers for each possible size $s$, reindexed to any $S$, and binomial counts without enumerating the suffix cube. They cost $2^{3\lceil N/16\rceil+o(m)}$ and after the §2 extension the remaining rows cost $2^{2h+o(m)}$. All public generation including finite tests fits $2^{0.68m+o(m)}$ since $3z=0.67866075$ and $3z/2<0.34$. Charging it to both servers gives $P=O(n^2)$.

**Client.** Charge the same public generation to the client. A crude $2^{4h+o(h)}$ allowance per root key suffices before suffix expansion. Here a key includes layout, $b$, slot, tag and bucket piece. Indeed constructing each hidden split uses at most $2^{h+o(h)}$ prefix masks by §3, and at most $2^{\ell+h'+o(h)}$ initial guesses and tests. Every passing guess extends, with at most $2^{o(h)}$ overhead per raw leaf since depth is bounded and each extension set is nonempty eventually. Raw lengths are at most $2^{h+o(h)}$. Compute real slots and flags forward by scanning the $2^\ell$ initial pivots and at most $2^\ell$ children per later prefix. Address and charge all records, including inactive ones. Precompute the §3 control and profile matrices once per parameter choice and index them by the guessed or actual profiles. Root slot assignments can scan $2^k$ candidates, and bucket terms can even be tested by looping over all $2^{r'+k}$ possibilities, with hidden-address scans of at most $2^{h+o(h)}$ per term. These estimates fit the allowance including grid repetitions. There are at most $2^{2d+o(m)}$ keys, so the total preliminary cost fits $2^{3zm+o(m)}$.

For list products skip empty factors. On side 1 enumerate the block-center product, intervals and subsets only for retained hidden and bucket entries. On side 2 enumerate exceptions as in §5, followed by the full-rank solutions in §6.2, for nonempty hidden lists. Those solutions always exist. Each product has polynomial initial overhead per key or preliminary tuple and polynomial work per emitted address, including phases, integer binomials, counters, random bits, addressing, temporary storage access, encoding and reconstruction. Every address uses $O(m+1)$ bits, including for intermediate arrays, and numerical operands have polynomial bit length. Thus $L\le2^{A_*m+o(m)}$.

**Communication, probes and online server work.** Each message uses $O(m+1)$ bits per address plus one count field of that order, and each reply costs two bits per entry. Every occurrence makes two persistent bit probes, including repetitions. The servers parse once, compute the two bit addresses, read and append the answer in polynomial bit work per entry, including counters and all transient reads and writes. They do no private-coefficient arithmetic. The sums across both servers satisfy $C,T,U\le2^{A_*m+o(m)}$. Finally $m=\lceil\log n\rceil+1$ and $\alpha-A_*=5\cdot10^{-8}>0$ absorb all subexponential factors. Bounded fallback sizes are absorbed by constants. The six upper envelopes in claim order have exact indices $\alpha,1,\alpha,2,\alpha,\alpha$.
