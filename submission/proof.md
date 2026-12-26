# Two-server PIR by local list packing and rotation of surviving masks

## 1. Claim, conventions and plan

Set

$$
 \alpha=7742177/10000000=0.7742177,\qquad A=0.7742176,\qquad h=(1-A)/2.
$$

For all $n\ge2$ we give a uniform one-round stateless-client protocol for a static binary database. It has perfect correctness and perfect privacy against either single honest-but-curious server. For this one construction, in worst-case bit costs,

$$
 T,C,U,L=O(n^\alpha),\qquad S=O(n(\log_2 n)^2),
 \qquad P=O(n^2).
$$

More precisely the storage bound, both maximum and combined, is $O(n(\log_2 n)^2)$. No constant-probe assertion is made.

The outer operation retrieves a sum over a graph. Its other terms must be subtracted. A term has a public key, hidden labels and a suffix whose unknown part lives on a public set. We telescope private decompositions of a hidden read; for each difference we split the suffix into local offsets and exceptional frequencies. Two ideas lower the cost:

* **Local before global list packing.** For a small-support bucket, charge the entropy of only the admissible words **inside** the support before extending by the global pivot matrix. This allows bucket rate up to $\beta(2-H(\theta))$, not just $\beta$, while keeping a weight test outside the support.
* **Rotate the next pivot.** The side enumerating corrections knows the surviving uncertainty set for each guess. It takes a cyclic block with at most its share of survivors. The other side gets all layouts, not the choice. This gives an iterated convex mean in the raw-list exponent rather than independent fixed-coordinate prices.

This is a refinement of hidden-label, telescoping and bucketed masked-projection PIR (in particular Yukon 31afc0c3, 05acc5d1, cdb33aec, 7d6771fa, 9afbbf2b, d17641d6, 9b6fd716 and the refinements through ca04d285). Unlike the Henzinger–Ragavan finite-difference construction we do not recover derivatives of a database polynomial at two points; unlike modular-form methods no cone-delta theorem is required. No previous bound or protocol is assumed below.

Use base-two logs and binary entropy $H$, with $0\log 0=0$. Indices and affine maps are binary, addition is XOR, juxtaposition of matrices denotes composition, and $\odot$ means coordinatewise product. Values and linear combinations of reads are over $\mathbb F_3$ (two bits per residue). A row means a linear functional on an array; $[x]$ is evaluation at $x$. Tensor rows act on different coordinates. A Walsh row $W_b$ has entries $(-1)^{b\cdot x}$. On $s$ bits, $[x]=2^{-s}\sum_b(-1)^{b\cdot x}W_b$: pairing on a differing bit proves this, and 2 is invertible. In particular a sum over $(p,t+B(p+a))$ for all $p$ can be read with exactly $2^{\dim t}$ Walsh entries at $(B^Tb,b)$, using phase $(-1)^{b\cdot(t+Ba)}$ and normalization $2^{-\dim t}$. We use this identity on slices and also on row-valued arrays.

All choices not randomized are deterministic, with increasing binary order and first ties; use ordinary binary Gaussian elimination for bases, kernels and inverses. Floors, and $O(\log m)$ padding in lengths, cost at most $2^{o(m)}$ in counts. Here $m$ is the least positive integer with $2^m\ge64\lceil\sqrt m\rceil n$, hence $2^m=O(n\sqrt m)$ and $m=\log n+O(\log\log n)$. Put $d=\lfloor hm\rfloor$, $N=m-2d$. A cost called rate $b$ on length $s$ means an upper bound $2^{bs+o(m)}$; all uses are uniform over the indicated lists. Large fixed finite families really are constants, including the meshes in Section 7. Section 9 gives the small-size rule.

## 2. Pivots with simultaneous list bounds

We state the construction on $2d$ bits; it will also be used with a smaller parameter instead of $d$. A pivot label $a$ has weight $d$. We want a common $2d$ by $d$ matrix $R$ invertible on the one rows of each retained $a$. Write $T_a$ for restriction to those rows followed by that inverse. Thus $T_aR=I$ and

$$T_a(p+a)=0\quad\Longleftrightarrow\quad p\text{ contains every one of }a.$$

Among weight-$d$ labels this singles out $a$.

A fixed finite list of layouts is supplied. Each has constants $0<\theta<1/2$, $0<\rho<1-H(\theta)$ and support $I$ of size $2\beta d+O(1)$. Either $\beta=1$ with the entire support, or $0<\beta<1$ and

$$\rho<\beta(2-H(\theta))-10^{-8}. \tag{1}$$

For proper supports here $.2<\theta<.27$ and $.14<\beta<.22$. All weight comparisons here and below use the actual integer weights against the indicated rational thresholds. A word $p'$ is eligible for this layout and label if it contains $a$, has weight at most $(1+\theta)d$, and has inside weight at most $\beta(1+\theta)d$. We construct a subspace $V$ supported on $I$, disjoint from $\operatorname{im}R$, of dimension $k=\rho d+O(\log d)$, such that **each** coset of $V+\operatorname{im}R$ contains only $\operatorname{poly}(d)$ eligible words. The same retained labels and $R$ work for all layouts. At least $\binom{2d}d/8$ labels are retained for large $d$.

Here are details of a uniform construction. Initially take the middle layer. Require $|a\cap I|\ge(\beta-\epsilon)d$, $\epsilon=10^{-10}$, on all proper supports, identifying words with their supports. This removes a vanishing fraction: condition independent fair bits on total weight $d$ (cost at most $2d+1$). The lower-tail probability before conditioning is at most $2^{-|I|(1-H((\beta-\epsilon)d/|I|))}$ for large $d$, by the binary ball bound, with limiting divergence $1-H((\beta-\epsilon)/(2\beta))>0$. This is the exact binary relative-entropy exponent, not a fixed coarse balance deduction. The ball bound $\sum_{i\le xs}\binom si\le 2^{sH(x)}$ for $x\le1/2$ follows by weighting words by Bernoulli-$x$ probability, each such word having probability at least $2^{-sH(x)}$; complement for upper tails.

For a retained candidate the number of local words containing its inside ones and meeting the inside bound is at most

$$2^{[(\beta+\epsilon) H((\beta\theta+\epsilon)/(\beta+\epsilon))]d+o(d)}\le 2^{[\beta H(\theta)+5\epsilon]d+o(d)}.$$

Indeed at most $(\beta+\epsilon)d+O(1)$ free places and $(\beta\theta+\epsilon)d$ extra ones are available. For the last inequality differentiate $(\beta+x)H((\beta\theta+x)/(\beta+x))$; the derivative is $-\log((\beta\theta+x)/(\beta+x))<5$. For full support just use $2^{dH(\theta)}$. The global eligible set always has size at most $2^{dH(\theta)}$. Include the zero word additionally in each local and global set for the construction only.

**Column procedure.** On an ambient cube of length $b$ start a nonnegative integer count array $M_0$ for each test. A test is indexed by a candidate label and possibly a layout. Extend by $K$ common columns; appending $v$ sets $M_{j+1}(x)=M_j(x)+M_j(x+v)$. Suppose the initial maximum is bounded by an integer $B=\operatorname{poly}(d)$, $B\ge1$, and mean at most $2^{-K-\Omega(d)}$. For each live test put

$$F_j=2^{-b}\sum_x ((1+1/B)^{M_j(x)}-1).$$

Initially $F_0\le 3\operatorname{mean}(M_0)$, and averaging a uniform column gives $\mathbb E F_{j+1}=2F_j+F_j^2$ by independence of $x,x+v$ under the double average. Prune a label whenever any test exceeds $F_j>2^{j-K}/d^3$. Use as potential, summed over live labels,

$$\Pr(\text{rank success under uniform completion})
 -d^3 (1+d^{-3})^{K-j}2^{K-j}\sum_{\text{its tests}} F_j.$$

Here the success term is 1 unless a rank requirement is specified. Before pruning the expected next potential is at least the present one by the preceding formula and the live threshold. Pruning cannot decrease it: a removed label contributes a nonpositive amount. Take a maximizing column by enumeration. The sum is **not** renormalized on survivors. The initial penalty per label is exponentially small. At the end keep only successful live labels. For every live test, $(1+1/B)^{\max M_j}\le1+2^b$, so $\max M_j\le B(b+1)$ using $(1+1/B)^B\ge2$. During trials counts at most double. All powers, sums and comparisons thus use polynomially many bits (common denominators can be used).

First apply this separately for each layout on $I$, starting at its local indicator with $B=1$, $K=\lfloor\rho d\rfloor$. The local estimate and (1), or the full-support bound, give the required mean. Intersect the surviving sets; only a vanishing fraction is lost. Write $V_0$ for the list of columns extended by zeros. Next construct $R$ on the full cube with $K=d$. For each label and layout start at the global indicator summed over all $V_0$ shifts **with multiplicity**, by the same doubling updates. Its maximum is at most $2d+1$ by the local procedure and its mean is at most $2^{\lfloor\rho d\rfloor-2d}(1+2^{dH(\theta)})$. Require invertibility on the one rows of the label. Conditional success is zero for dependent restricted columns so far, otherwise $\prod_{i=j}^{d-1}(1-2^{i-d})$; initially this is at least $1/4$ by bounding the product after the factor $1/2$ by one minus the sum of the remaining deficits. This proves the retained fraction. Finally the kernel of $[V_0\mid R]$ has polynomial size by the zero-word test at zero. Keep a maximal subset of $V_0$ independent modulo $R$. This gives $V$ and the asserted simultaneous cap, for example $(2d+1)^2$.

These operations including all trials take $2^{6d+o(m)}$ bit operations: at most $2^{2d}$ labels, $2^{2d}$ candidate columns and $2^{2d}$ locations, times polynomial and fixed factors. Initial arrays can also be formed by the updates with the local bound on intermediate multiplicities. Complete $[V\mid R]$ to a basis $[Z_0\mid V\mid R]$ per layout. With no bucket use just $[Z\mid R]$. These bases and the retained labels are public.

## 3. Outer graph and its keys

In increasing order of retained pivots and then binary suffix, place the $n$ input bits in an array $f(p,s)$ of shape $(2d,N)$ in bit lengths. Fill other entries by zero. There is room since $\binom{2d}d\ge 4^d/(2\sqrt d)$ (induct by the consecutive ratio). This ordered injection is also used on smaller arrays below.

The client locates the requested $(a,s_*)$. Choose a fixed completion $[Z\mid R]$ and use $p=Zq+Rz$, $a=Za_0+Ra_1$. Write $M=T_a Z$, and choose a public binary $N$ by $d$ matrix $G$ as specified below. Sample independent uniform binary $y,E,D$ of shapes $N,N\times d,N\times d$. Define

$$\Delta=D+\operatorname{diag}(y)G,\quad B[Z\mid R]=[E+\Delta M\mid\Delta],\quad r=s_*+y+Ea_0.$$

Call server 1 side I and server 2 side II. Side I's local specification is $(r,E,D)$, side II's $(y,B)$. Each is jointly uniform: solve for $y$ given the first, and for $D,E$ given the second. Local specifications only generate address lists; the client can generate both. Side II supplies the graph sum $\sum_p f(p,s_*+B(p+a))$ by the full Walsh table at $2^N$ addresses as in Section 1. For the tag $u=T_a(p+a)$ the suffix equals

$$r+Eq+Du+w,\qquad w=y\odot(\mathbf 1+Gu). \tag{2}$$

The zero tag gives just the target among nonzero data positions. Subtract every other term as follows. For $u\ne0$ put $p'=p+Ru$. Then $p'$ contains $a$. Conversely every such $p'$ and $u\ne0$ gives a term (possibly zero). Assign it to the first root row of Section 8 with $|p'|\le(1+\theta)d$, the last row taking all remaining words irrespective of weight. For a middle row write $\beta=p_c/q_c$ in lowest terms. Split the $2d$ positions consecutively into $q_c$ almost equal pieces, and use all cyclic intervals of $p_c$ pieces. Some interval has $|p'\cap I|\le\beta |p'|$, since each position occurs $p_c$ times. Take the first such interval. Hence the inside cap of Section 2 applies, and for previous threshold $x$ the outside weight is at least $(1-\beta)(1+x)d$. Row one has full support; the last row has no bucket.

Use that layout's coordinates

$$p=Z_0 b+Vg+Rz,\qquad p'=Z_0 b+Vg+R(z+u).$$

Here $|b|_{\rm len}=d-k$ and $g$ has $k$ bits; in the last row $k=0$. In (2) the old $q$ is linear in $(b,g)$, independent of this new $z$. Thus on a key $(b,u)$ we want reads

$$f(b,g_*,z_*,\sigma+E_g g_*+w),$$

where $\sigma,E_g$ are known on I and $w$ on II. The desired pair $(g_*,z_*)$ is private. Per key pad to $(2d+1)^2$ slots by Section 2 (one suffices without a bucket, by $T_aR=I$). For assignment one simply enumerates $p$, computes $u,p'$, the class and the first qualifying support, and changes basis. The client runs all keys, layouts and slots; unused slots get arbitrary fixed targets with final coefficient zero. Only the client uses assignments. Counting keys for a fixed tag costs $2^{d-k}$ up to polynomial and fixed factors.

**Public erasure matrices.** We use this simple counting rule repeatedly. For all nonzero inputs to a random binary matrix, each output is uniform individually. If the output length is $b$, give a word of zero count $j$ weight $2^b/\binom bj$. Its expectation is $b+1$. Choose entries one bit at a time minimizing conditional total weight. Then the count at each $j$ is at most $(b+1)$ times the number of inputs times $2^{-b}\binom bj$. For fixed input the row parities are fixed or independent fair bits, so Pascal's triangle computes the conditional values exactly. This specifies $G$; write $L_u$ for the number of active positions (zeros of $Gu$).

## 4. A path of private decompositions of the $z$ row

On an arbitrary array on $d$ bits, decompose $[z_*]=X+Y$ into client combinations of listed rows on I and II, respectively. Each side's list law must be independent of $z_*$. Endpoint decompositions are $( [z_*],0)$ by listing all coordinates on I, and $(0,[z_*])$ by doing so on II. For interior parameter $e$ and depth $K=3,4,5$ in Section 7 we obtain lengths of rates $1-e$ and $B_K(e)$ on $d$ bits. This construction uses fresh randomness; it is not given either server's outer masks.

### First projection

Let $\ell=2\lfloor ed/2\rfloor$, $d'=\ell/2$, $s=d-\ell+\lceil\log(64\lceil\sqrt d\rceil)\rceil$. Embed the array by the ordered injection of Section 3 on $2d'$ pivot bits and $s$ tail bits, padding by zeros. Use the common pivot construction of Section 2 on $d'$ for the full-support inner layouts in Section 7. Denote the embedded target by $(a',t_*)$. Apply the graph operation of Section 3 with roles **reversed**, tail length $s$ and erasure matrix $G_1$. I supplies the graph projection, with local uniform mask $y'$ and slope. II holds the independent-of-target local specification of the raw side (uniform triple as in Section 3). Here and below independence of the target is marginal, not between sides.

Here the graph sum isolates a coordinate among the retained pivots because all other entries of the embedded array are identically zero as rows on the original array. To remove the nonzero-tag terms use $u_1$, physical first pivot $p_1$, and $p'_1=p_1+R'u_1$ as in Section 3. Partition by excess weight of $p'_1$ with the inner thresholds, again using an unrestricted last class. In a class with bucket dimension $k'$, write

$$p_1=Z'_0 b_1+V'g_1+R'z_1.$$

Group by **$(b_1,z_1)$ only**. For the true target, $u_1=T_{a'}(p_1+a')$ is determined by $p_1$, and the possible $p'_1$ for fixed group lie in one coset of $V'+\operatorname{im}R'$. They determine $g_1$ uniquely. Thus polynomially many slots per group suffice, including the unbucketed case. For an active slot the next target is $g_1$ followed by a tail of the form

$$\widetilde t + \mathbf 1_{S_1}\odot y',\qquad S_1=\{i:(G_1u_1)_i=0\}.$$

Here $\widetilde t$ is computable on II **given the guess** $(p_1,u_1)$, by (2). No information identifying a correct guess goes to either side.

### Further projections and the guess tree

For $j=2,\ldots,K$ take $s_j$ bits from the remaining tail of length $l_{j-1}$, where $l_1=s$, $s_2=\ell-k'$, $s_j=\ell$ thereafter, $l_j=l_{j-1}-s_j$. At step 2 prepend $g_1$ to these bits. This makes a pivot of length $\ell$ in every step. Write $S$ for the uncertain set in the old tail. Choose a block having

$$h_j=|S\cap\text{block}|\le (s_j/l_{j-1})|S|+O(\log d). \tag{3}$$

Only a **constant** menu is needed. The limiting ratio of lengths is rational, say $p/q$, since all rates used are fixed rationals. Use the $q$ cyclic blocks of $p$ consecutive almost equal pieces; each position occurs $p$ times. Trim or extend at the end to the required length, changing $O(\log d)$ positions. Minimize the intersection over the resulting menu. Order selected and residual positions canonically. The menu is fixed, the choice is not disclosed on I. On II it is made anew from each guess history.

At a node let the true pivot be $P_*$ and the residual target $t=\widetilde r+\mathbf 1_{S'}\odot y'_{\rm res}$, restricting and reordering $y'$ and $S$ to the residual positions. Use public $G_j$ of size $l_j\times\ell$. For this node give II an independent uniform $l_j\times\ell$ matrix $D_j$ and give I the slope

$$B_j=D_j+\operatorname{diag}(\mathbf 1_{S'}\odot y'_{\rm res})G_j.$$

I supplies the projection over all $P$ with tail $t+B_j(P+P_*)$. Its zero difference is the target. For each $u_j=P+P_*\ne0$ subtract the child read with physical prefix extended by $P$, base $\widetilde r+D_j u_j$, and uncertain set $S_j=S'\cap\{i:(G_j u_j)_i=0\}$. This is an identity even for a singular slope. At depth $K$ read these last children directly on II. Thus $X$ combines the projections with alternating signs starting positive, and $Y$ the final leaves with sign $(-1)^K$. Induction by subtraction proves equality of rows, not just equality on some input distribution.

The full node labels consist of class, group, slot, block choices so far including the current one, and previous physical projected pivots from step 2 onward. Run every such node on I, filling inactive slopes by fresh independent uniform matrices. There is at most one active history at any node: the slot fixes the first correction, then the chosen physical pivots specify all differences. Conditional on earlier choices, each live slope is uniform by fresh $D_j$. II uses independent $D_j$ at **all** nodes and does not see activity. In its raw traversal II loops over all physical $p_1$, nonzero $u_1$, computing the class from the full weight even if containment is false, and tries all slots in that group. It knows $g_1$ in this loop. At step $j$ it completes the $h_j$ unknown selected bits in all ways, uses every nonzero $u_j$, hence knows $P$, and continues with the stated base and set. At the end try all remaining uncertain bits. This generates a superset list with a definite position for every needed leaf. The client tracks the true branches using its coins. No selected subset of the list is sent. The two marginal specifications are therefore target independent, including the first projection. They may just be used by the client to generate address lists.

For I the first projection uses $2^s$ rows. Each later stage costs, apart from fixed and polynomial factors,

$$2^{\ell-k'}2^{(j-2)\ell}2^{l_j}=2^s.$$

This cancellation is why $g_1$ must be absorbed into the second pivot. Each fixed menu history at a given stage just permutes or changes basis on the padded index and slices by physical prefix. The needed tables are one partial Walsh transform per such layout, not one array per slot or guess.

### Counting the raw list on II

Write $c_j=\log(1+2^{-j})$ and $\phi(x)=\log((1+2^x)/2)$. Let $x$ be the previous inner threshold (zero for the first class), and $\rho$ the current bucket rate (zero for the last). For fixed $u_1$, the number of $p_1$ in the class is at most $2^{\ell H((1+x)/2)}$, by the upper tail applied to $p_1+R'u_1$ (trivially $2^\ell$ in the first class). The actual number does not depend on the nonzero $u_1$. This counts all guesses, including the unneeded ones.

We specify the matrices and a deterministic counting inequality. At stage one apply the public erasure rule of Section 3 to $G_1$. At each later stage and class, after fixing earlier matrices, consider the multiset of histories just before $u_j$ is chosen, including the $2^{h_j}$ completions. For counting one may omit the common first physical-word and slot multiplicities: the sets and block decisions depend only on the tag history. For each possible $a=|S'|$ let $M_a$ be the multiplicity of these histories times $2^\ell-1$. For each history and each nonzero $u_j$, with $b=|S_j|$, include weight

$$\frac{2^a}{M_a\binom ab}$$

in a common potential (skip empty groups). For uniform $G_j$ each such $b$ is binomial on $a$ positions. Thus total expectation is at most $(s+1)^2$. Fix its bits greedily as in Section 3, using for each term only the restricted rows. Consequently for each $a,b$ the outgoing multiplicity is at most $(s+1)^2 M_a2^{-a}\binom ab$. This uses no independence between histories. In particular for $0\le\xi\le1$, summing $2^{\xi b}$ at the output costs at most a polynomial times the sum at the input of

$$2^\ell 2^{h_j+\phi(\xi)(|S|-h_j)}$$

where the input now precedes pivot completions. By (3) the exponent after $\ell$ is bounded by $[s_j/l_{j-1}+(1-s_j/l_{j-1})\phi(\xi)]|S|+O(\log d)$. This remains in the range of coefficients $[0,1]$.

Starting at the leaf with coefficient 1 and applying this estimate backwards, then applying the stage-one binomial estimate, gives the following calculation in units of $d$. Define $F_K(e,\rho)$ by

1. Start $a=b=1-Ke+e\rho/2$ (final tail fraction).
2. For $j=K,K-1,\ldots,2$ set $v=e$ except $v=e(1-\rho/2)$ for $j=2$, then simultaneously set $a\gets v+b\phi(a/b)$, $b\gets b+v$.
3. Return $(K+1/2)e+b\phi(a/b)$.

The II rate for the class is at most

$$ F_K(e,\rho)-e\big(1-H((1+x)/2)\big). \tag{4}$$

Indeed there are at most $2^{\ell/2}$ first tags, $2^{(K-1)\ell}$ later tag sequences, and the above physical-word factor. At each reverse step $a/b$ is the incoming coefficient for a tail of relative length $b$. The final $b=1-e$ before integrating $G_1$. Rounding changes the exponent by $o(m)$; the tail fractions stay bounded away from zero. Matrix selection need only enumerate tag histories with their multiplicities, at most $2^{(K-1/2)\ell}$ histories. The denominators from counts and binomials have polynomially many distinct values of polynomial bit length. Greedy selection is thus uniform and cheap. Section 7 bounds (4) for the entire mesh.

## 5. Affine reads of a bucket

Fix a root class and key and write $k$ for the bucket dimension. For a bucketed row take $r_0=\lfloor\nu d\rfloor$, $\delta=1-c_1$; the parameters ensure $0<\nu<\delta\rho$. Use a $k\times r_0$ matrix $J$ such that for each $1\le j\le r_0$,

$$\sum_{v\in\mathbb F_2^j\setminus\{0\}} 2^{k-|Jv|}\le \operatorname{poly}(d)2^{k+j-\delta k}. \tag{5}$$

Here and below vectors in a prefix are zero-extended. For uniform entries the sum has expectation $(2^j-1)(3/2)^k$. Minimize the sum over prefixes divided by $2^j(3/2)^k$ by conditional expectation, bit by bit (each unassigned fair row contributes $3/2$ to the product). This gives (5).

For all but a fraction $\operatorname{poly}(d)2^{r_0-\delta k}<1/2$ of $w_0$, the matrix $H_0=\operatorname{diag}(w_0)J$ is injective, by (5) and a union bound. Choose at most $k+1$ public translates so every word has a good translate: each time enumerate all shifts and halve the remaining bad set by averaging. Sample $x_0$ uniform on $k$ bits on I. Run every translate $t_0$, with $w_0=g_*+x_0+t_0$ on II. For each use fresh uniform $N\times r_0$ matrix $C_0$ on I and give II

$$P_0=E_g H_0+C_0.$$

The entire vector of translated words on II has law independent of $g_*$, and conditional on them and prior specifications its new matrices are independent uniforms. I sees only independent coins. II can skip noninjective translates; I always does its full list. The client uses the first good translate. This covers **every** mask, not merely almost all masks.

For fixed $z$ row and suffix variable $s$ define $L_j$ to operate by summing the evaluations at

$$ (g_*+H_0 v,\ s+P_0 v),\qquad v\in\mathbb F_2^j.$$

Here $s=\sigma+E_g g_*+w$ is the desired suffix, and $L_0$ is the original read. Use

$$L_0=L_{r_0}-\sum_{j=1}^{r_0}(L_j-L_{j-1}).$$

Call the first term the top; each difference uses $v_j=1$. With no bucket use the top alone with zero dimensions. These operators commute with suffix translations and can be applied termwise to the suffix rows below. More explicitly:

* On I the shifted $g'=g_*+H_0v$ equals $x_0+t_0+w_0\odot(\mathbf1+Jv)$. Enumerate all its possibilities in the $2^{k-|Jv|}$ positions, with local suffix base $\sigma+E_g g'+C_0v$. The missing addend is still just $w$. Use (5) for nonzero $v$, and all $2^k$ possibilities at zero.
* On II, for any suffix frequency $\omega$, sum using the joint Walsh table in $g$ and suffix. The allowed $g$ frequencies $\lambda$ satisfy $H_{0,j}^T\lambda=P_{0,j}^T\omega$ with subscript $j$ denoting first columns. There are exactly $2^{k-j}$ on a good translate. Indeed the character sum over $v$ gives $2^j$ on this constraint and zero elsewhere; the client multiplies by $2^{j-k}(-1)^{\lambda\cdot g_*}$ and the suffix coefficient. Use two such lists for a difference, costing at most $3\cdot 2^{k-j}$. There is no enumeration of the $v$'s in this decoding on II.

For an initial all-$z$ list on I, retain at $v=0$ only entries with $|p'|\ge(1+x)d$ (omit this test in row one). Here $x$ is the previous root threshold. At $v\ne0$ use only the outside test of Section 3, computing the word with $g'$ and the enumerated $z$. This is valid because $V$ is supported on $I$ and $z$ is unchanged. No such test is made on a mixed $z$ row. Set $f_x=2-2H((1+x)/2)$. Across $b,g,z$ at fixed $u$ the full test saves $f_x d$ exponent bits by bijectivity. At fixed $v\ne0$, for each $b$ and $z$ the outside test is independent of $g'$; its fraction over $(b,z)$ is at most $2^{-(1-\beta) f_x d+o(m)}$ by the same bijection. Thus it multiplies the bound in (5), even for a mask-dependent sublist of $g'$ values. In the unrestricted light row take $f_x=0$.

## 6. Telescoping and suffix interpolation

### List prices before suffix multiplication

Use each root row's starting parameter $e_0$ and the path of Section 7. Begin with the all-I endpoint in Section 4, then take the interior splits starting at $e_0$ (at zero, take a first positive step), finishing at the all-II endpoint. Independently sample the splits for each slot; reuse the same split wherever its row is subtracted. If consecutive pairs are $(X_i,Y_i),(X_{i+1},Y_{i+1})$, then

$$D_i=X_i-X_{i+1}=Y_{i+1}-Y_i,\qquad \sum_i D_i=[z_*].$$

For each bucket top or difference and each $D_i$, use **its own** suffix decomposition $[s]=P+F$, applying $X_i-X_{i+1}$ to $P$ on I and $Y_{i+1}-Y_i$ to $F$ on II. This identity holds also after summing the simultaneous translations in Section 5: translate both suffix rows by $P_0v$ and evaluate the same $z$ difference at the shifted $g$. Thus different choices of suffix split do not affect cancellation. For example, on a difference branch at prefix $j$, the spectral term expands the signed difference of two affine sums at prefixes $j$ and $j-1$, not a sum of individually decoded shifts. The initial all-I row, whose client coefficient selects only the true $z_*$, is the only one on which weight filtering is used.

At a path point $(e,B)$ with $B=B_K(e)$ write down a price pair in units of $d$, for one fixed tag and all keys, not counting suffix factors:

$$a=2-e,\qquad b=1+B-\nu. \tag{6}$$

For the top this includes $2^{d-k}$ keys, the Section 5 $g$ list and the inner list. Nonzero shifts on I cost at most the unshifted list by (5). The initial all-I term fits at $e_0$ since

$$e_0\le f_x,\qquad e_0\le (1-\beta)f_x+\delta\rho-\nu \tag{7}$$

(the second is unnecessary without a bucket). For a difference at $j$, **subtract** $\nu-j/d$ from $a$ and **add** it to $b$, up to $o(1)$ from floors: on I only nonzero shifts occur, saving at least $\delta\rho-j/d$ on interior lists by (5), and on the initial list also the outside saving in (7). In particular the weighted price $(a+t b)/(1+t)$ for $0<t<1$ never increases. No branch is dropped for having a small probability.

For adjacent splits take the larger cost on each side, i.e. the smaller $e$ and larger $B$. Take both depths at a switch. Their two prices there differ only in $B$; use the larger. For the transition to the all-II endpoint take $(e,B)=(.215,1)$. Section 7 makes the interior adjacency loss negligible. These are upper bounds on actual generated lists, not just on terms with nonzero coefficients.

### The suffix split

For a tag let $L=L_u$. I knows the base, II knows $w$ supported on the $L$ active positions. Fix rational parameters $0<r,\eta<1/2$, $0<v<4$, $0<t<1$ from the root row. Cover the active cube by balls of radius $rL$ with at most $2^{L(1-H(r))+o(m)}$ centers. For uniform construction use blocks of length $\lfloor\sqrt m\rfloor$ (one possible shorter last block), each radius rounded down. Greedily cover at least the average fraction of uncovered words each step by exhaustive search. For block length $b$ and volume $V$ this takes $O((b+1)2^b/V)$ centers by geometric decay; $V\ge 2^{bH(\lfloor rb\rfloor/b)}/(b+1)$ by the modal binomial mass. Taking products gives the claim uniformly, including an empty cube. II picks the first covering center $c$ blockwise; I uses all centers. Write $w=c+z_0$, $a_0=|z_0|\le rL$ (these are suffix variables only).

For an integer degree $0\le D\le L$, consider suffix Walsh frequency $\omega$ of weight $b$ and let $j=|\operatorname{supp}(\omega)\cap\operatorname{supp}(z_0)|$. Its missing sign is $(-1)^j$. For each $b$ interpolate that sign on $D+1$ consecutive integers starting at the nearest integer to

$$\eta b+(a_0-\eta N)/2-D/2.$$

Use the basis $\binom ji$, $0\le i\le D$ over the integers, then reduce modulo 3. The determinant on consecutive integers is 1: subtract successive rows bottom up and use Pascal's identity, inducting from the first column. This works also for negative starts by the integer generalized binomial formula. Equivalently translate the forward-difference expansion by Vandermonde's identity. Values and coefficients can be computed in polynomial bit time by that expansion (arguments and orders $O(m)$, coefficients of polynomial bit length). There is no division by a factorial in the field.

On I use the inverse Walsh rows at the local base plus $c$ plus each offset supported on at most $D$ active positions, **separately for each full frequency weight** $b$. This synthesizes the interpolant: $\binom ji$ is the sum of products of $i$ frequency bits on subsets of $z_0$, and each bit is $(1-(-1)^{\omega_i})/2$. Thus the coefficient at an offset supported on $z_0$ of size $l$ for that binomial is $(-1)^l 2^{-i}\binom{a_0-l}{i-l}$ for $l\le i$, and zero otherwise. This avoids a second exponential expansion. By a weight-filtered inverse row at $q$ we mean $2^{-N}\sum_{|\omega|=b}(-1)^{\omega\cdot q} W_\omega$. On II request exceptional Walsh rows and have the client add exactly the sign error times the base-and-center phase and $2^{-N}$. Exceptions are frequencies outside the consecutive interval, hence

$$|j-\eta b-(a_0-\eta N)/2|\ge D/2.$$

This proves the suffix identity for every mask. The exceptional set and sign error do not depend on the base, so the joint-frequency calculation in Section 5 applies unchanged.

Put $C(x)=\log((2^x+2^{-x})/2)$, $C_0=C(v\eta)$, $C_1=C(v(1-\eta))$ in the following estimates. Apart from $o(m)$, the logarithmic suffix list bounds on I and II are

$$
 L[1-H(r)+\log(1+2^{-vt})]+vtD,\qquad
 N(1+C_0)+Lr(C_1-C_0)-vD. \tag{8}
$$

Indeed weight the offset sum by $2^{vt(D-i)}$ for size $i\le D$. For the two exceptional tails use $2^{\pm2v(j-\eta b-(a_0-\eta N)/2)}$ over a uniform frequency: the independent centered bits contribute factors $2^{C_1}$ on $z_0$ and $2^{C_0}$ elsewhere. Use $a_0\le rL$ and $C_1\ge C_0$. Enumerate exceptions by the two counts inside and outside $z_0$, generating combinations directly; do not scan the frequency cube.

Add $ad,bd$ to the two lines respectively, with any difference adjustment, and balance in real $D$. Rounding costs $O(1)$. If the crossing is negative, use all frequencies on II alone (its line at zero dominates that cost); if above $L$, use all active offsets on I alone (the first line at $L$ dominates that cost). The resulting maximum is at most the $1:t$ weighted mean of the lines, independent of $D$. No exact real optimization is needed by the protocol. For clarity, use the following integer rule. For fixed layout, tag length $L$, path step and top or difference, count upper list sizes before suffix multiplication by (i) on I, all possible keys times the unfiltered position counts of Section 5 times the mixed inner list sizes, and for the initial raw endpoint instead using the actual full-test count and the outside-test count over $(b,z)$ times the number of possible shifted positions per $v$; (ii) on II, key count times the constrained-frequency multiplicities per suffix frequency times the II inner sizes. Include all padding and repetitions. Use the full bound for every translate, including skipped ones. Inner list lengths here are the padded enumerations of Section 4 and are independent of coins. Multiply by the center count times the offset-ball size times $N+1$, and respectively the maximum exception count over $0\le a_0\le\lfloor rL\rfloor$, computed by the two binomial counts. For the one-sided choices instead multiply only the retained count by $2^N$ (II) or $2^L$ (I) and set the other product to zero. Choose the degree or one-sided alternative minimizing the maximum of these two integer products. This deterministic public choice attains at least the bound just proved. Counts use polynomial-bit arithmetic and loops over short indices, not over the suffix cube.

Finally sum over nonzero tags by the public erasure bound, paying $2^d$ times a polynomial times a binomial **average**. With

$$
 Z=1-H(r)+\log(1+2^{-vt})+tr(C_1-C_0),\qquad
 Q=\frac{t(1+C_0)}{1+t}+\phi\left(\frac{Z}{1+t}\right),
$$

the sum of the factors $2^{LZ/(1+t)}$ under this average is $2^{N\phi(Z/(1+t))}$. Thus the rate on $m$ bits is at most

$$h\left[2+\frac{1-e+t(B-\nu)}{1+t}\right]+A Q \tag{9}$$

plus the mesh loss. This counts both sides and all keys; the initial graph read separately costs rate $A$.

## 7. Inner certificate and the path

All decimal constants are exact. Set $J_*=10^{10}$. In the fenced inner and root data, **every integer field is divided by $J_*$**. The interior path uses depth 5 from 0 to $e_1=.0369847333$, depth 4 from $e_1$ to $e_2=.0643858366$, and depth 3 from $e_2$ to $.215$. Use the following rate bounds:

| $K$ | $C_K^+$ | $D_K$ |
|---|---:|---:|
|5|.0443941194|6.2154|
|4|.0874628413|5.0509|
|3|.1699250015|3.77015|

Use $B_K(e)=C_K^++D_K e$, except that the depth-3 line continues **from** $.067$ with slope $3.8$. These bounds follow from the inner classes below. On each path begin at the row's $e_0$, use both ends of each applicable linear piece and split each nonempty interval into $10^{10}$ equal parts; omit zero and include both sides of a depth change. This is a constant menu. Replacing a point by adjacent list maxima within a piece increases (9) by less than $10^{-9}$ by the step size and slopes. At zero use the left endpoint bound with $B=C_5^+$ for this comparison. At the last point $B_3(.215)<1$.

To check (4), $F_K$ is convex in $(e,\rho)$ **separately** on the relevant rectangles: $b\phi(a/b)$ is the perspective of the increasing convex $\phi$, hence convex in $(a,b)$ for $b>0$ (apply convexity with weights proportional to $b$), and increasing in $a$. Induct in the defining loop, where $b$ and the added sizes are affine in either parameter separately. At zero $F_K(0,\rho)=c_K$ by iterating $\phi$ on 1. For each $(K,E)$ below, write

$$p=(F_K(E,0)-c_K)/E,\quad g=(F_K(E,0)-F_K(E,1))/E.$$

By the chords in $\rho$ and $e$, $F_K(e,\rho)\le c_K+e(p-g\rho)$ on $[0,E]$. The following are outward bounds (last two columns in units $1/J_*$):

```text
K   E       upper p       lower g
5  .038    63059491753   2395166906
4  .065    51388583971   2255342473
3  .067    38510272605   1915306813
3  .215    38683263797   2008508105
```

The inner data are successive $(\theta,\rho)$ pairs, in reading order. Append one unrestricted class with $\rho=0$. Use the first satisfying the upper weight bound, as in Section 4.

```text inner
1375295089 4222679201   1663102102 3508058949   1810588741 3176119939   1901959597 2981187774
1964676531 2851930933   2010667999 2759434192   2046010728 2689646499   2074142800 2634889181
2097161515 2590601664   2116421406 2553900613   2132837518 2522871865   2147050951 2496193695
2159524663 2472923374   2170601630 2452369907   2180541586 2434014862   2189545035 2417461329
2197769401 2402399969   2205340177 2388585844   2212358789 2375822205   2218908259 2363948927
2225057353 2352834100   2230863673 2342367802   2236375992 2332457430   2241636045 2323024138
2246679924 2314000087   2251539170 2305326292   2256241651 2296950916   2260812265 2288827901
2265273520 2280915853   2269646018 2273177120   2273948859 2265577016   2278199998 2258083165
2282416555 2250664915   2286615097 2243292828   2290811901 2235938201   2295023213 2228572615
2299265494 2221167493   2303555683 2213693658   2307911472 2206120865   2312351608 2198417300
2316896229 2190549024   2321567252 2182479345   2326388831 2174168088   2331387897 2165570723
2336594816 2156637333   2342044202 2147311342   2347775923 2137527941   2353836379 2127212120
2360280131 2116276164   2367172014 2104616432   2374589908 2092109167   2382281021 2079187521
2389406868 2067257536   2396052062 2056168555   2402286677 2045796509   2408169395 2036038060
2413749880 2026806207   2419070601 2018026934   2424168248 2009636626   2429074850 2001580043
2433818663 1993808717   2438424883 1986279665   2442916240 1978954348   2447313481 1971797804
2451635784 1964777931   2455901112 1957864868   2460126525 1951030467   2464328461 1944247810
2468522994 1937490783   2472726083 1930733668   2476953815 1923950749   2481222654 1917115918
2485549703 1910202271   2489952981 1903181673   2494451738 1896024290   2499066815 1888698053
2503821054 1881168043   2508739790 1873395778   2513851444 1865338358   2519188244 1856947416
2524611478 1848442912   2529994806 1840023222   2535364578 1831646775   2540746878 1823272841
2546168035 1814860744   2551655142 1806369062   2557236608 1797754799   2562942768 1788972499
2568806574 1779973242   2574864414 1770703489   2581157088 1761103713   2587731018 1751106730
2594639757 1740635632   2601945919 1729601176   2609723679 1717898430   2618062069 1705402397
2627069390 1691962205   2636879230 1677393283   2647658819 1661466608   2659620866 1643893667
2673040716 1624304970   2688281867 1602218621   2705835028 1576993094   2726379978 1547754096
2750887501 1513277187   2780795556 1471791344   2818331987 1420633264   2867150440 1355600284
2933708305 1269641356   3030666968 1149926261   3187069304 970302441   3490986216 667395191
4668534559 31724751
```

Check in each class, with $x$ the preceding threshold or zero, using the **displayed** upper $p$ and lower $g$:

$$p-g\rho-1+H((1+x)/2)\le D_K.$$

For the last chord only, replace $D_K$ here by $(67D_3+148\cdot3.8)/215$. This gives the required bound at $.215$; between $.067$ and $.215$ use convexity between the two certified endpoints. The first three chords cover the other ranges. Indeed the depth-3 endpoint at $.215$ has rate at most $C_3^++(.067 D_3+.148\cdot 3.8)$, so linear interpolation from the bound at $.067$ gives the specified continuation. All positive rates have $\rho<1-H(\theta)$.

## 8. Root data and reproducible strict comparisons

Columns are $\theta,\rho,\beta,e_0,\nu,t,v,r,\eta$, in that order. The last threshold is only a sentinel. The first row uses one unrestricted support. Use the fractions $\beta$ reduced by gcd; there are 65,212,500,001 layouts with buckets counting cyclic multiplicity. This huge fixed number has no dependence on $n$.

```text root
2036067726 2709167272 10000000000 0 1124405809 1913800000 26011005193 4659255583 2118460551
2082755420 2618264345 2074979954 477309512 1086677686 1789600000 26539627258 4670319360 2111013312
2099962109 2585244828 2054187324 500925577 1072973348 1762100000 26661663591 4672853726 2109232325
2107193527 2571444718 2045464930 509858477 1067245785 1751600000 26708764819 4673829817 2108538771
2110387576 2565363790 2041615383 513651260 1064721972 1747200000 26728586839 4674240245 2108245872
2111828440 2562623522 2039879432 515333898 1063584658 1745200000 26737613422 4674427078 2108112290
2112484593 2561376232 2039089026 516094452 1063066986 1744300000 26741678773 4674511208 2108052087
2113548183 2559355230 2037807988 648691668 930037287 1586700000 27488062830 4689802761 2096569682
2115709361 2555251641 2035205606 649350044 928368966 1585900000 27492037736 4689883343 2096506262
2120121834 2546885891 2029895007 650688893 924969937 1584200000 27500491058 4690054682 2096371311
2129219481 2529690409 2018957003 653426799 917992119 1580900000 27516926317 4690387684 2096108626
2148360972 2493743439 1995993964 659090389 903442796 1574100000 27550901104 4691075553 2095564315
2190356705 2415972275 1945858473 671088306 872134604 1559600000 27623838830 4692549948 2094389907
2290702132 2236130282 1827481760 697799769 800556085 1527100000 27789805624 4695892864 2091687847
2598134678 1735352176 1478739075 763791120 607291249 1445800000 28220880219 4704495543 2084478226
5000000000 0 0 985126240 0 1197100000 29706504932 4733193038 2057579624
```

Here is a finite arithmetic certificate in loop form. Use lower bounds on the right of strict lower tests and upper bounds on the left. Fractions in the loops refer to the exact scaled rational inputs, not machine floats.

1. Check $c_K<C_K^+$ for the three depths; evaluate the four pairs of flows in Section 7 and compare to the displayed chord bounds. Check the 113 inner thresholds are strictly increasing in $(0,1/2)$ with $0<\rho<1-H(\theta)$, and the four chord tests for each of the 114 classes (including the unrestricted class). In the tests with the displayed chords the minimum surplus exceeds $10^{-11}$.
2. Starting with $x=0$, loop over the root rows. Check increasing thresholds, $0\le e_0<.215$, $0<t<1$, $0<v<4$, $0<r,\eta<1/2$ and (7). In each bucketed row check $0<\rho<1-H(\theta)$, $0<\nu<(1-c_1)\rho$ and for proper supports (1) and the ranges in Section 2. The last row has $\rho=\beta=\nu=0$.
3. For each row evaluate $Q$ in Section 6. Intersect each of the four closed path pieces with $[e_0,.215]$. On each nonempty intersection evaluate (9) at both ends using **that piece's** $B$. Also evaluate at $(.215,1)$. The 88 comparisons (including repeated endpoints) all give (9) $< A-10^{-7}$. Update $x\gets\theta$. This suffices by affinity, including at switches by using both values. In particular the strict gap exceeds the adjacency loss.

For reproducibility the following interval instructions suffice to verify these comparisons. Use integer endpoints in units $10^{-35}$, rounding each operation down and up, taking endpoint extrema for products, and reciprocating only positive intervals. For monotone functions use the two endpoints separately. To take a binary log pull out an exact power of 2 to leave $1\le z\le2$; enclose $\ln z$ by $2\sum_{i=0}^{40} w^{2i+1}/(2i+1)$, $w=(z-1)/(z+1)$, adding one upper unit for the tail, bounded by $2(1/3)^{83}/(83(1-1/9))$. Divide by the same enclosure of $\ln 2$ and add the integer exponent. For $2^x$ pull off $2^{\lfloor x\rfloor}$; on the fractional part times $\ln 2$ sum the exponential series through degree 37, adding one upper unit before rescaling (remainder $<3/38!$). Use exact $H(0)=0$. For the zero lower threshold in (7) use the identity $H(1/2)=1$. These calculations certify inequalities only; protocol decisions do not use approximate logarithms.

## 9. Realization and joint charges

**Preprocess.** Build all public maps deterministically. Store the full root transform on II. For each fixed root layout write the original array in coordinates $(b,g,z,s)$ of Section 3. Use the following dictionaries; each listed table is over all its free indices, not a separate full copy per value of a free index.

* On I use raw $z$ coordinates and each of the Section 4 projection dictionaries on the padded $z$ array (all fixed mesh steps, classes, rotations and stages). Cross each with raw $g$ and the Section 6 weight-filtered inverse rows on the suffix. Include ordinary raw suffix rows for the one-sided case. Slice by $b$ throughout.
* On II use raw $z$ or its padded physical coordinates for the leaves. Cross with the joint Walsh rows on $g$ and suffix, also when $g$ is empty. Slice by $b$. No preprocessed array depends on a target, mask, tag, slot, translate or random slope. For example the first inner graph sum merely selects the appropriate frequencies of a full transform on the padded $z$ coordinates. Products of rows on different coordinates can be tabulated in any order by linearity.

The number of full-size layouts other than frequency weights is constant. Each has at most $O(2^m\sqrt m)$ entries by the single inner padding; later permutations and slices do not expand this. There are $N+1$ weights. Thus both states together, and the maximum, have $O(2^m m^{3/2})=O(n(\log_2 n)^2)$ bits. No setup coins, client hints or external advice are used. Public layout descriptions need at most polynomial bits in $m$ (or can be regenerated); scratch arrays and the original input are discarded. For preprocessing, reindex and zero-fill by enumeration, using the ordered label lists, and take Walsh transforms by the two-entry butterfly $(x,y)\mapsto(x+y,x-y)$ on each bit in turn. Weight filtering masks out disallowed frequencies before the normalized inverse. Thus all copies, tables and transformations take $2^{m+o(m)}$ bit operations including explicit addresses. The public construction costs below also fit this bound, giving $P=O(n^2)$ for both states together.

**Query, answer, reconstruction.** The client regenerates the public maps. It builds both ordered lists of absolute bit addresses, retaining the coefficients and its randomness locally. Send a binary length followed by fixed-width addresses to each server, using self-delimiting integers for lengths (e.g. unary bit-length then digits). Each server reads and returns the bits in order, including repetitions, with no other interaction. Use $m^2$ bits per address, testing capacity in the small-size rule, so the server needs only $n$ to compute the width; alternatively the client can include the width in the header. No layout generation is required on the servers online. A residue uses two probes and is decoded canonically. The client combines the returned entries as in Sections 3–6, subtracts the nonzero-tag corrections from the root projection and outputs the resulting residue as a bit. It never has to evaluate an unqueried linear form. The graph identities, exact interpolation, selected good translates and telescoping prove this returns the requested entry for every coin string and every database, not just in expectation. All coins are fresh fair bits and the client keeps nothing between requests.

For privacy, condition on either side's own root specification. Its new bucket specification is independent of the requested pair in distribution, including the joint translate list on II. All interior split specifications have independent fresh coins across calls and target-independent marginal laws by Section 4, even conditional on earlier local specifications. Include the same scheduled families for dummy slots. Which translate, correction, center or guess the client uses has no effect on the other side's list; the side choosing centers or skipping bad translates does so from its own specification. Choices of active slots, coefficients, differences and signs that depend on the target are private: both sides generate the entire scheduled lists, including every difference. Consequently each address message, including order and length, has exactly the same distribution for every index. Given fixed $n,DB$ the server state is fixed and its complete honest view, including all transient work, data values, addresses and reply, is a deterministic function of this message. This proves perfect one-server view privacy; nothing is assumed about security against collusion.

**Bit accounting.** Uniform bit RAM with explicit binary addresses suffices. All array indices need only $O(m)$ significant bits for sufficiently large $m$, including fixed layout identifiers; zero-padding transmitted indices to $m^2$ bits is charged. Counts and rational comparisons used in public generation require only polynomial bit lengths: binomial coefficients have $O(m)$ bits here, common products of polynomially many distinct denominators suffice, and the higher powers in Section 2 were bounded there. Use schoolbook arithmetic, explicit bit reads and writes, and ordinary loop counters. Charge polynomial bit cost per elementary list or matrix operation, including randomness, headers, scratch traffic, membership tests, lookup and address calculation. In particular:

* The public pivot builders take at most $2^{6d+o(m)}$ total. Code construction by the stated greedy rules enumerates nonzero inputs or tag histories, and the translate search at most $2^{2k}$ pairs per greedy step. The small-block covers take $2^{o(m)}$. None require any online scan of a full database-sized table.
* The client can identify all active outer slots by enumerating physical pivots, and inner slots by enumerating first pivots. Lists indexed by words may use direct binary addressing with initialized arrays of the enumerated length, or sorting with polynomial overhead per record. For clarity, even without suffix multiplication, per key and slot one can afford $2^{2d+o(m)}$ work on the inner decompositions: each stage on I has $2^{d+O(\log m)}$ or fewer rows up to fixed or polynomial factors. On II, even enumerating **all** tail bits before any filtering, the tree has at most $2^{(K+1/2)\ell+s+o(m)}\le 2^{2d+o(m)}$ records, since $s=d-\ell+O(\log m)$ and the depth ranges give $(K-1/2)e<1$. This also suffices to compute lengths. Generating or filtering candidate shifted positions needs at most $2^{k+r_0}$ iterations per slot before multiplying by inner lists. There are at most $2^{2d-k+o(m)}$ slots per layout over all tags; even the product of these crude bounds is below $2^{6d+o(m)}$. This covers preparations, including dummy work, with $6h<.678<A$.
* After these preparations, enumerate only the required products. Offset subsets and pairs of weight counts have direct combination iterators, and linear-system solutions use affine bases. Exception lists and center lists can be generated once per needed specification, with polynomial delay per entry and polynomial overhead for an empty list; skip products with an empty factor. The interpolation coefficients for selected offsets use the binomial counts, not a loop over supersets. The client may mark the needed positions of the raw guess tree by a forward traversal, propagating true-branch flags and signs. In the projection lists, phases are computed directly from the target at the node. In shifted lists use the prescribed value of $g'$ for that $v$; on the frequency side solve the stated constraints and use phases, never summing over the whole shift subspace per returned item. Coefficients on products multiply. Hence query generation, combination and all transient storage accesses take polynomial bit cost per generated record in addition to the preparations. By (9) and the initial graph, the number of records is $2^{Am+o(m)}$ at most, including the polynomially many prefix differences and translates. This bounds $L$ with the same exponent.

For bounded small inputs, use the following public rule. If lengths, dimension, spacing or capacity requirements for public construction are not met, use the full-list protocol: both store the input, receive the same fixed request for the whole input and send it; the client indexes locally. In particular test positive pivot lengths for positive steps, room for all blocks and both ordered injections, the required retained counts and coset caps, that $k\ge r_0$ and the translate cover succeeds. All are deterministic tests on public parameters. Constructors may stop on failed live-set or capacity tests. The strict inequalities and constructions above imply success for every sufficiently large $m$. No switch depends on database, index or query coins. This makes a finite algorithm even though the constants make it impractical.

Both servers' probes total at most twice the number of residue records. Both messages and replies, and all server work including receiving, parsing, addressing, reading each requested bit, transient processing and constructing answers, have at most polynomial overhead on this count. Finally $2^{Am+o(m)}=O(n^\alpha)$ since $A<\alpha$ strictly. This proves the four pure-power claims jointly with storage and preprocessing, on every execution branch. A bound $n^a(\log_2 n)^b$ here has growth index $a$ by division of its log by $\log_2 n$; the indices in order are $\alpha,1,\alpha,2,\alpha,\alpha$. No score or mathematical acceptance is inferred from formatting checks.
