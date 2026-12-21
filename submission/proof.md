# Two-server PIR with successive projections and affine bucket reads

## 1. Result

Put $\alpha=0.774344$ exactly. We give a uniform single-round stateless-client protocol for any static $n$-bit database, $n\ge2$, and any index. Correctness is perfect and each noncolluding server's complete view is perfectly private. Joint worst-case bounds are
$$ T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2). $$
Constants are enormous. We make no constant-probe claim.

In an affine projection the zero tag isolates the requested bit. We divide the required corrections by the weight of the corresponding zero-tag pivot. Large weight restricts a public endpoint of the hidden read. Small weight leaves few requests, which we balance into public buckets and retrieve privately inside each bucket. A random affine shift lets the suffix interpolation share work with this extra hidden read. Inside each bucket we use several projection levels to reduce the cost of the remaining hidden address.

This combines the projection method of [DepirCheaper 55](https://github.com/Layr-Labs/doubly-efficient-pir/blob/72464f6d4f96694e47442ec91d927ad5a0b65808/submission/proof.md) with the layouts and affine lift of [our earlier bucket construction](https://github.com/Layr-Labs/doubly-efficient-pir/blob/d80bff8c9cf4ac83fe96fc9cc38bee7fb86d2eac/submission/proof.md). We also use the finite-difference method of Henzinger and Ragavan and DepirCheaper 28, 37, 39, 41 and the telescoping path of 51, using zero-based public ordering. We give the arguments here.

All strings and matrices use binary arithmetic, all database rows and coefficients use $\mathbb F_3$, two bits per element. Use base-two logs, binary entropy $H$, zero-based addresses, lexicographic choices and enumeration unless specified, independent fair bits for all fresh draws. Fix $K=10^{20}$.

## 2. Linear reads

A dictionary on $l$ bits stores values of fixed linear forms on an arbitrary length-$2^l$ field vector. Write $e_z$ for evaluation at $z$. A split writes $e_z=A+B$ for every coin outcome, each summand synthesized by client-only coefficients from a local address list on side 1 or 2 respectively. Each ordered list including repetitions must have target-independent law. List exponent $a$ means length at most $2^{al+o(l)}$ uniformly.

A path makes independent splits $A_j+B_j=e_z$, $j=0,\ldots,K$, starting at $(e_z,0)$ and ending at $(0,e_z)$ using full raw lists on the nonzero sides and empty lists on zero sides. Then
$$ H_j=A_j-A_{j+1}=B_{j+1}-B_j,\quad \sum_{j<K}H_j=e_z. $$
Each piece has two local representations by concatenation. Joint local laws are target-independent by independence and local processing. We may reverse sides or use a single piece with full lists on both sides. For a second domain, suppose for each piece we split its desired row $E=P_j+F_j$. Then
$$ e_z\otimes E=\sum_j[(A_j-A_{j+1})\otimes P_j+(B_{j+1}-B_j)\otimes F_j] . $$
Use corresponding representations also when reversed. Read Cartesian products of the relevant local lists in stored tensor dictionaries, multiplying coefficients privately. This is a linear identity on arbitrary arrays, costing one stored cell per pair.

## 3. Folded suffix split

On $N$ suffix bits we need $e_{x+Y}$ where side 1 locally has $x$ and side 2 has $Y$ supported on a public subset $S_0$ of size $s$. This terminology describes list generation by the client. Fix $0<\lambda,\eta<1/2$. For the active bits in order use a product cover $\mathcal C$ by splitting into 16 blocks as equal as possible (longer first). On a length-$b$ block greedily choose radius-$\lfloor\lambda b\rfloor$ balls covering most remaining words. Empty blocks are trivial. A ball of volume $V_b$ covers fraction at least $V_b/2^b$ for some center by averaging, giving $O((b+1)2^b/V_b)$ balls. For $k=\lfloor\lambda b\rfloor$, $\binom bk\ge 2^{bH(k/b)}/(b+1)$ since $k$ is a binomial mode at parameter $k/b$ by ratios. The floor costs $O(1)$ in the exponent by bounded derivative near $\lambda$. Thus $|\mathcal C|\le\operatorname{poly}(N+1)2^{(1-H(\lambda))s}$, constructed in $2^{3\lceil N/16\rceil}\operatorname{poly}(N+1)$ time by scanning centers and words at each step. Write $Y=c+D$ via the first covering centers, $a=|D|\le\lambda s$. Extend offsets by zeros.

Let $\chi_\beta(w)=(-1)^{\beta\cdot w}$. Store all Walsh rows $\chi_\beta$ on side 2. Bucket frequencies by weight starting at zero with width $\max(1,\lceil N/K\rceil)$. For every bucket $I$ and $w$ store on side 1
$$ T_I(w)=2^{-N}\sum_{\beta\in I}\chi_\beta(w)\chi_\beta . $$
These sum to $e_w$ by factoring one-bit character sums. Dictionaries ignore $S_0$. For degree $j=-1$ take only the full second list with inverse coefficients. For $0\le j\le N$ list on side 1 all $T_I(x+c'+e)$ for all buckets, $c'\in\mathcal C$, $e\subseteq S_0$, $|e|\le j$. Identify masks with sets. For a bucket beginning at weight $w_0$ put
$$ b_0=\lfloor a/2+\eta(w_0-N/2)-j/2\rfloor,\quad
 p(k)=(-1)^{b_0}\sum_{r=0}^j(-2)^r\binom{k-b_0}r , $$
overriding $b_0=0$ at $j=N$. For $k=|\beta\cap D|$ in $[b_0,b_0+j]$, $p(k)=(-1)^k$ by the binomial theorem. Use integer generalized binomials before field reduction, $\binom{-d}i=(-1)^i\binom{d+i-1}i$ for positive $d$. Multiplication of formal binomial series and expansion of each frequency bit as $(1-\chi_\beta(\text{unit vector}))/2$ give
$$
 \binom{k-b_0}r=\sum_{i=0}^r\binom{-b_0}{r-i}\binom ki,\qquad
 \binom ki=2^{-i}\sum_{e\subseteq D,\,|e|\le i}(-1)^{|e|}
 \binom{a-|e|}{i-|e|}\chi_\beta(e).
$$
Use these character coefficients of $p$ on the first list at $c'=c$, zero elsewhere. This supplies inverse multiplier $\chi_\beta(x+c)p(k)$. On side 2 list every exceptional $\beta$ outside the interval for its $k$, with coefficient $2^{-N}\chi_\beta(x+c)((-1)^k-p(k))$. This gives the desired evaluation. The lists only use their own inputs. Enumerate exceptions by total weight and intersection size, then feasible fixed-size subsets inside and outside $D$. Lexicographic successors give polynomial delay, also for the first list after setup. Coefficients take polynomial time per entry.

For $t,v>0$ put $y=2^v,X=y^{-t}$,
$$ M_0=y^\eta+y^{-\eta},\quad M_1=y^{1-\eta}+y^{-(1-\eta)},\quad
 V=1-H(\lambda)+\log(1+X),\quad B=\lambda\log(M_1/M_0). $$
Up to polynomial factors the first count and maximum second count over $0\le a\le\lfloor\lambda s\rfloor$ satisfy
$$ R_s(j)\le2^{sV+tvj},\quad F_s(j)\le2^{N\log M_0+sB-vj+2vN/K}. \tag{1} $$
Use the ball bound $(1+X)^s X^{-j}$ for $j\ge0$. At an exception $|2k-a-\eta(2|\beta|-N)|\ge j-2-2N/K$ by rounding. Summing $y$ raised to either sign of that statistic over frequencies gives $M_1^a M_0^{N-a}$ by factoring. Sum both signs and divide by $y^{j-2-2N/K}$, using $M_1\ge M_0\ge2$. The endpoint conventions also satisfy (1).

## 4. Outer split

For list exponents $(b,a)$ set $m=l+5$, $d=\lfloor zm/2\rfloor$, $N=m-2d$, $0<z<0.49$. Use a $2d$-bit pivot and $N$ suffix bits.

**Selector.** Put $\tau=\lceil\sqrt d\rceil$, $r=(\tau+1)\lceil\log(2d+1)\rceil$, $h=d+r$, $h_0=2d-h$. For every candidate pivot $a_*$ of weight in $[d-\tau,d]$ construct a rank-$h$ matrix $T_{a_*}$ with
$$ T_{a_*}(q+a_*)=0\ \Longrightarrow\ q=a_*\quad\text{for candidate }q. \tag{2} $$
Force zero on the one positions of $a_*$ in the difference $q+a_*$. Add $r$ parity rows excluding nonzero kernel words of weight at most $\tau$, greedily choosing columns outside sums of at most $\tau-1$ earlier columns including the empty sum. Encoding by padded index sequences shows fewer than $2^r$ forbidden choices, and search takes $2^{o(m)}$. Keep a basis of the equations and complete to rank $h$ with coordinate rows. Now on the kernel no one was lost, hence at most $\tau$ zeros changed within the slab, proving (2). For $d=0$, or $h>2d$, use both full raw lists with first coefficients evaluating the target and second zero. These public exceptions occur only at bounded lengths per fixed split.

**Embedding.** There are at least $2^{2d}/4$ candidates by Chebyshev (variance $d/2$) and symmetry. Choose $R$ with $h$ columns retaining at least a quarter of them with $T_{a_*}R$ invertible. At column $j+1$ maximize the number retaining independent images. By full rank the average survival fraction is $1-2^{j-h}$, and $\prod_{i=1}^h(1-2^{-i})\ge(1/2)(1-\sum_{i\ge2}2^{-i})=1/4$. Search all columns against all labels in $2^{4d+o(m)}$ time. Complete a basis $[Z\mid R]$ and write $q=Zq_0+Rq_1$, $q'=(q_0,q_1)$ in $h_0,h$ bits. Embed the input in the first $2^l$ pairs (retained pivot, arbitrary suffix) in order, zero elsewhere, possible since $2^m/16\ge2^l$. Locate targets by division by $2^N$ and the retained list. Denote the array by $f(q',s)$.

**Projection.** For a target $(a_*,s_*)$ with pivot coordinates $a'=(a_0,a_1)$, put
$$ M=(T_{a_*}R)^{-1}T_{a_*}Z,\qquad c=Ma_0+a_1. $$
The tag $u=q_1+M q_0+c$ vanishes precisely on the kernel translate in (2). With a public $N$ by $h$ matrix $G$ chosen below, draw independent uniform $y_*$ on $N$ bits and $E$ of size $N$ by $h_0$. Set
$$ r_*=s_*+y_*+Ea_0,\quad\Delta=\operatorname{diag}(y_*)G,\quad A=[E+\Delta M\mid\Delta]. $$
Side 2 stores the full unnormalized Walsh transform of $f$. List
$$ \widehat f(A^\top\beta,\beta)\qquad(\beta\in\mathbb F_2^N). $$
Coefficient $2^{-N}\chi_\beta(s_*+Aa')$ gives on summation
$$ \sum_{q'} f(q',s_*+A(q'+a')) $$
by character orthogonality in the suffix. By padding and (2) the zero tag supplies precisely the target.

For **every** $q_0$ and nonzero $u$ put
$$ z_*=u+M q_0+c,\quad x=r_*+E q_0,\quad S_0=\{i:(Gu)_i=0\},\quad Y=y_*\mathbf1_{S_0}. $$
At $q_1=z_*$ the suffix equals $x+y_*+\Delta u=x+Y$. On this $q_0$ slice generate a fresh independent child path for $e_{z_*}$ on $h$ bits. Tensor each piece by Section 2 with a suffix split for $e_{x+Y}$ of Section 3 chosen by Section 5, using fresh independent coins per key and piece. Subtract the result via client coefficients only. This accounts for each nonzero-tag term once. Store per slice the entire child dictionary on each side tensored with that side's entire suffix dictionary, including all path members with their assigned orientations. No copies per key or query are needed.

**Privacy and messages.** Each seed $(E,r_*)$ and $(y_*,A)$ separately has target-independent law since $r_*$ given $E$ is uniform and the left block of $A$ given $y_*$ is uniform. Given parent coins, local child lists jointly within each key have fixed target-independent law by induction and are independent across keys. Suffix lists are conditionally independent of these and each other with laws depending only on the local seed and public data since $x$ is local on side 1, $Y$ on side 2. Hence every local combined list has target-independent law, including order and repetitions.

At the root pad $n$ bits to $2^l$, $l=\lceil\log n\rceil$, and request entry $i-1$. Deterministic setup stores packed dictionary values in fixed order. The stateless client sends each server its list length and ordered absolute cell addresses as binary integers prefixed by bit length in unary with terminator (one digit for zero). Each replies once with the two-bit values in order. The client sums both dot products to recover the bit. All coefficients are private. At fixed database the whole honest view, including setup, addresses, intermediate computation, values and answer, is deterministic given the list and public length, proving perfect privacy.

## 5. Outer list bound

Let child piece exponents in parent side order be $a_i,b_i$ with $a_i+t b_i\le\psi$. For Section 3, $0<t,v<4$, set
$$ Q=t\log M_0+(1+t)\log((1+2^{(V+tB)/(1+t)})/2). $$
It suffices that
$$ a\ge1-z,\qquad b+ta\ge z(1+t)+(z/2)\psi+(1-z)Q+50/K. \tag{3} $$
The first pays for the projection. For $s=|S_0|$ and each piece minimize over degrees the dyadic
$$ 2^{\lceil h a_i\rceil-\lfloor mb\rfloor}R_s(j)+
 2^{\lceil h b_i\rceil-\lfloor ma\rfloor}F_s(j). \tag{4} $$
Compute counts exactly using cover size times ball size times bucket count, and maximizing over permitted folded weights the sum of $\binom ak\binom{N-a}{W-k}$ for exceptional pairs of total weight $W$, intersection $k$, with endpoint conventions. This takes polynomial time after covers. Let $D_s$ sum the minima over pieces. The sum of actual correction lengths per key divided by their respective budgets $2^{mb},2^{ma}$ is at most $2^{o(m)}D_s$.

Equate $ha_i-mb+sV+tvj$ and $hb_i-ma+N\log M_0+sB-vj$ over real $j$. Within $[0,N]$ round to nearest integer. Below zero take $-1$ since $M_0\ge2,B\ge0$. Above $N$ take $N$ since then exceptions vanish. Thus by (1) the log minimum is at most
$$ [h(a_i+t b_i)-m(b+ta)+Nt\log M_0+s(V+tB)]/(1+t)+2vN/K+O(\log m). $$
For independent uniform rows of $G$, $s=N-|Gu|$ is binomial $(N,1/2)$ for each nonzero $u$. Its exponential moment gives
$$ \mathbb E_G[2^{h_0}\sum_{u\ne0}D_{N-|Gu|}]\le
 2^{[2d(1+t)+h\psi+NQ-m(b+ta)]/(1+t)+2vN/K+o(m)} . $$
This is $2^{o(m)}$ or less by (3) and $h=zm/2+o(m)$. Fix rows greedily minimizing the conditional expectation on the left. For each of $2^h$ choices sum over nonzero tags with the known partial zero count plus the remaining binomial distribution. The mean cannot increase by averaging. This uses polynomial-bit dyadics in $2^{2h}\operatorname{poly}(m)$ time after computing the $D_s$ and proves worst-case list bounds.

## 6. Successive projections on the hidden word

Here we prove the hidden split used below, following the private read of [DepirCheaper 55](https://github.com/Layr-Labs/doubly-efficient-pir/blob/72464f6d4f96694e47442ec91d927ad5a0b65808/submission/proof.md). Use local notation in this section. We want an entry of any vector indexed by $h$ bits. Fix $k\in\{3,4,5\}$, $0<e\le0.2$ and $ke<1$. Put $b=h+5$, $\ell=2\lfloor eb/2\rfloor$. Apply the embedding of Section 4 with $m=b$, $z=e$, pivot length $\ell$ and internal tag length $h'=\ell/2+o(h)$. Use its public fallback when needed. The resulting array has blocks $P_1,\ldots,P_k$ of length $\ell$ followed by $b-k\ell$ bits. Let $R_j$ denote all coordinates after block $j$. For clarity, $q_j$ in this section is the entire physical word of block $j$, using basis coordinates only when specified. Write $y$ for a uniform mask on $R_1$.

**First projection.** Orient projections on side 1, raw values on side 2. In the first projection of Section 4 use $G_1$ for $G$ and add a fresh uniform matrix $D_1$ of the same size to $\Delta$. Keep $r_*$ unchanged. For each physical first block $q_1$ of tag $u_1\ne0$, its correction asks for the suffix
$$ z^1=x_1+y\mathbf1_{S_1},\qquad
 x_1=r_*+E q_{1,0}+D_1u_1,\qquad S_1=\{i:(G_1u_1)_i=0\}, $$
where $q_{1,0}$ denotes the first coordinate in the basis of Section 4. Indeed the extra shift is $D_1u_1$, zero on the target graph. No nonzero-tag terms are discarded, even when padded.

**Further projections.** At stage $j=2,\ldots,k$ use a public $|R_j|$ by $\ell$ binary matrix $G_j$ and a separate independent uniform matrix $D_j$ of that size for every physical prefix $q_1,\ldots,q_{j-1}$. On an active prefix, where all earlier tags are nonzero, the required remaining address is $z^{j-1}=x_{j-1}+y\mathbf1_{S_{j-1}}$. Use
$$ A_j=D_j+\operatorname{diag}((y\mathbf1_{S_{j-1}})|_{R_j})G_j . $$
On each inactive prefix use $A_j=D_j$. Store the full Walsh transform of each prefix slice on side 1 and list its entries at $(A_j^\top\beta,\beta)$ for every $\beta$ on $R_j$. On an active prefix use inverse coefficients
$$ 2^{-|R_j|}\chi_\beta(z^{j-1}|_{R_j}+A_j z^{j-1}|_{P_j}). $$
This returns a sum over all $q_j$ in the slice. The tag is $u_j=q_j+z^{j-1}|_{P_j}$. Zero tag gives the requested entry. Each nonzero tag asks for a correction with
$$ z^j=z^{j-1}|_{R_j}+A_j u_j=x_j+y\mathbf1_{S_j}, $$
$$ x_j=x_{j-1}|_{R_j}+D_j u_j,\qquad
 S_j=\{i\in S_{j-1}\cap R_j:(G_j u_j)_i=0\}. $$
Thus use signs $(-1)^{j-1}$ for successive projections, zero coefficients on inactive prefixes and sign $(-1)^k$ on the final raw corrections.

**Raw enumeration.** Side 2 lists original padded entries. Loop over all $q_1$ and independently all nonzero $u_1$ on $h'$ bits. Compute $x_1,S_1$ as above. At each subsequent step guess all bits of $y$ on $P_j\cap S_{j-1}$, obtaining the proposed next target block from $x_{j-1}$. Loop over all nonzero $u_j$, which fixes $q_j$ by addition to this proposal. Compute $x_j,S_j$ with the matrix of the current physical prefix, shared among guesses. After the last step list every tail differing from $x_k$ only within $S_k$. Keep duplicates. Use only the terms with correct initial tag and correct guesses, including the actual tail. Each required branch occurs uniquely with these choices. Selection and signs are client-only.

Even given $y$, the first projection matrix is uniform by the two independent masks $D_1,E$. Conditional on $y$, the target and all previous projection levels, each further level consists of independent uniform matrices, including inactive prefixes, by the fresh $D_j$. No activity flag is sent. The entire raw list uses just $E,r_*$ and the matrices $D_j$. The latter are independent of $(E,r_*)$, and $r_*$ is uniform given $E$. Hence either ordered list has target-independent law.

**Length and construction.** The projection length is $k2^{b-\ell}$. The raw length is
$$ 2^\ell \sum_{u_1,\ldots,u_k\ne0}
  2^{\sum_{j=2}^k|P_j\cap S_{j-1}|+|S_k|}, $$
where every tag is nonzero. For fixed tags, independent uniform rows of the $G_j$ make survival at a coordinate through $i$ tests have probability $2^{-i}$, independently across coordinates. Thus the mean length is at most
$$ 2^{k\ell+h'}\prod_{j=2}^k(1+2^{-(j-1)})^\ell
 (1+2^{-k})^{b-k\ell}. $$
Fix entries of all $G_j$ greedily to minimize the conditional mean. For each tuple of tags use the same product with the actual conditional survival probabilities at each coordinate. A failed fixed test gives zero survival, a passed fixed test contributes factor one, and each dot product with an unresolved selected bit contributes factor one half. Distinct tests here use distinct rows, so multiplication is exact. This takes $2^{(k-1/2)\ell+o(h)}$ bit operations with polynomial-bit dyadics, at most $2^{h+o(h)}$. No matrix choices depend on private data.

Put $c_j=\log(1+2^{-j})$. The two exponents are at most
$$ (1-e,B_k(e)),\qquad B_k(e)=C_k+D_k^{\rm rate}e, $$
where the next table lists $k,C_k,D_k^{\rm rate}$ rounding $c_k$ and $k+1/2+\sum_{j=1}^{k-1}c_j-kc_k$ upwards by less than $3\cdot10^{-9}$ each. The same exponents include bounded fallbacks.

```
3 0.169925003 3.897115593
4 0.087462843 5.226964234
5 0.044394121 6.442307843
```

## 6A. Paths

Use Section 2 with as many pieces as there are consecutive pairs of splits. Start on side 1 with the full raw endpoint. For the ordinary path take $k=5,4,3$ on the consecutive intervals cut by
$$ 0,\qquad 0.03543749,\qquad 0.06200868,\qquad 0.2. $$
For a restricted path take only $k=3$ on $[e_*,0.2]$. Subdivide every interval into $K$ equal parts and use independent splits at all positive subdivision points including both endpoints when positive, in order, retaining both choices at switches. Finish with the full raw endpoint on side 2. The last piece is priced at $(0.8,1)$. The first piece uses the first positive point's second rate and either the full first rate one or the restricted rate $1-e_*$ established below. At a switch the larger second rate pays for both lists. Each printed slope is below seven, so adding $10/K$ in each coordinate suffices for adjacent-list changes. These paths have constant length independent of $h$.

## 6B. The root and its public layouts

At the root only take $m=l+7$, $A_*=0.7743437<\alpha$, $z=1-A_*<0.226$, $D=h_0$. Use Section 4 with the revised embedding below and replace its correction stage by Sections 6B–6D. In physical pivot coordinates let
$$ \mathcal G_a=\{p':T_a(p'+a)=0\}. $$
Every such word contains the ones of label $a$. The correction for physical word $p'+Ru$ has zero-tag word $p'\in\mathcal G_{a_*}$ and nonzero tag $u$. Its private class is determined by $|p'|$. Use this table in increasing order with columns $\theta,\rho,e_*,\nu,t,v,\lambda,\eta,q$.


```
0.211292 0.2560548 0.0 0.1062702 0.1907096 2.603864342 0.465983735 0.211808199 0.698546523
0.216342 0.2465683 0.0648961 0.0861089 0.1560855 2.761749927 0.469242192 0.209449230 0.675271329
0.226168 0.2287287 0.0680605 0.0779137 0.152237 2.781425300 0.469638386 0.209128634 0.672738909
0.249936 0.1888233 0.074439 0.0597569 0.1443803 2.823176941 0.470471132 0.208429256 0.667605241
0.5 0.0 0.0910848 0 0.1231042 2.948668641 0.472904431 0.206175434 0.653960186
```

Take the first row with $|p'|\le(1+\theta)d$, using the last row also for every larger weight. Call the first class light, the last heavy and all others middle. Each middle class with preceding cutoff $\theta_-$ has four layouts, one per consecutive quarter of the $2d$ coordinates, longer blocks first. Assign the word to the first block such that the weight outside it exceeds $3(1+\theta_-)d/4$. Summing the outside weights proves existence. The light class has a single unrestricted layout. Each of these 13 layouts will use a bucket of dimension $k=\lfloor\rho h\rfloor$ up to logarithmic loss. The heavy class uses ordinary slices.

**Common embedding.** Keep slab labels having at least $0.248d$ ones in every quarter. At least $2^{2d}/8$ remain for large lengths by Section 4 and Chebyshev on each quarter under uniform words. For a bucket layout put
$$ S_a=\{p'\in\mathcal G_a: |p'|\le(1+\theta)d\},\qquad
 B=\sum_{j=0}^{\lfloor\theta d\rfloor+\tau}\binom{d+\tau}j . $$
The forced ones give $|S_a|\le B$. Since $\rho<1-H(\theta)$ we have $B2^k\le2^D$ eventually, by the ball estimate and $D,h=d+o(d)$. In each layout construct a $k$-dimensional physical subspace $V$ supported inside its chosen quarter in a middle layout, unrestricted in the light layout. Require $T_a$ injective on each $V$ for surviving labels. Choose columns successively maximizing label survival. On the allowed coordinates $T_a$ has rank at least $0.248d$ in a middle layout since it checks each one position. In the light layout it has rank $h$. If that lower bound is $w'$, a uniform next column loses at most fraction $2^{j-w'}$ in mean after $j$ independent images. Since $\rho<0.248$ on middle rows and $\rho<1$ on the light row, summing over columns and layouts leaves at least $2^{2d}/16$ labels eventually.

Choose the $h$ columns of a common $R$. In each layout, for every remaining label and every $x$ on $2d$ bits, maintain the count $L(x)$ of members of $S_a$ in $x+V+\operatorname{im} R_j$ after $j$ columns, counting all representations by the $V$ basis and the $j$ columns. Initially $L\le1$ by injectivity. Define
$$ P(l)=\sum_{i=0}^{2d+1}\binom li 1024^{-i},\qquad Z_*=\mathbb E_x[P(L(x))-1]. $$
Initially $Z_*\le2^{-h}/1024$ by $B2^k\le2^D$. A new column $v'$ gives counts $L(x)+L(x+v')$. Binomial convolution gives $P(l+l')\le P(l)P(l')$. Under uniform $v'$, independence of $x,x+v'$ gives $\mathbb E_{v'} Z_*'\le(1+Z_*)^2-1$. Concavity of $s/(1+s)$ bounds the mean new fraction by $1-(1+Z_*)^{-2}\le 2Z_* /(1+Z_*)$.

Let $F_j$ average over the fixed label list the sum of those fractions for the 13 layouts. Let $s_j$ be the fraction of labels for which $T_a R_j$ has rank $j$. For a uniform next column $\mathbb E s_{j+1}=(1-2^{j-h})s_j$. Hence one can greedily maximize
$$ s_j\prod_{i=j}^{h-1}(1-2^{i-h}) - 2^{h-j+1} F_j $$
at each new step without decreasing it, starting at least $1/4-26/1024$. In comparisons round each fraction in $F_j$ upwards to a multiple of $2^{-2h-16}$, losing at most $13\cdot2^{h-j+1}2^{-2h-16}$ at step $j$. The true final value exceeds $1/8$. Thus at least a fraction $1/8$ have $T_aR$ invertible and $Z_*<1$ in all layouts, since each violation of the latter costs at least $1/2$ before the factor two. For each of these labels $P(L(x))\le2^{2d+1}$ everywhere. Its degree-$(2d+1)$ term and $\binom li\ge(l/i)^i$ for $l\ge i$ give $L(x)\le2048(2d+1)$.

Retain these labels. Padding absorbs the total factor 128. Since $a\in S_a$, the representation count at $a$ shows $|V\cap\operatorname{im}R|\le2048(2d+1)$. Replace each $V$ by a complement of this intersection within $V$, losing only $O(\log d)$ dimensions and keeping every cap. In each layout take a complement $Z'$ to $R$ whose last columns are the retained $V$ basis. Fixing the first $D-k$ bits in this complement gives the desired buckets, with $k$ henceforth the reduced dimension. Each bucket contains at most $2048(2d+1)$ graph points of the allowed class. Enumerating all next columns, label words and $x$, with the displayed count updates, costs $2^{6d+o(d)}$ bit operations. Initial arrays can be formed by enumerating members of $S_a$ and their $V$-translates. The individual rational computations and rounded sums have polynomial bit length.

Use the Section 4 public full-list fallback also upon failure of any stated rank, cap, volume, dimension or label-count requirement. These decisions use all labels at the indicated stage, before any query, and are independent of the requested index. All such exceptions are bounded. Keep the root projection in one fixed basis $[Z\mid R]$. Write $Z'=ZU+RJ$ with $U$ invertible. New coordinates $(q'_0,q'_1)$ give old coordinates $(Uq'_0,q'_1+Jq'_0)$. Thus use the first seed $r_*,EU$ and $M'=MU+J$, with unchanged $c$, in all corrections in this layout. The tag $u$, the set $S_0$ and $Y$ are unchanged at the same physical word. The hidden word is $z_*=u+M'q'_0+c$. The corresponding physical zero-tag graph point is $p'=Z'q'_0+R(z_*+u)$. The layout changes only the dictionary indexing and the public linear processing of the first seed.

## 6C. Lifting a folded read through a hidden bucket position

For every layout, bucket and nonzero tag use exactly $2048(2d+1)$ slots. Assign corrections of that class and layout in coordinate order before drawing slot coins, fixing only $g,z_*$ to zero for unused slots and setting all their reconstruction coefficients to zero. Dummy slots use the same parent-derived $x(\cdot),Y$, degree rules, randomization and ordered lists as real slots. All layouts run. In one slot we need
$$ e_{z_*}\otimes e_g\otimes e_{x(g)+Y} $$
where $g$ is the desired position on $k$ bucket bits, $z_*$ the hidden $h$-bit word, and $Y$ the usual offset local to side 2. At position $q$ the complete first coordinate $q'_0(q)$ is affine, so $x(q)=r_*+EUq'_0(q)=x_0+E_0q$ is local to side 1.

For each suffix frequency $\beta$ we split $D_\beta=\chi_\beta(x(g))e_g$ into pieces each with two representations. On side 1 we use pairs $(q,w)$ denoting $\chi_\beta(w)e_q$ with coefficients independent of $\beta$. On side 2 we use Walsh rows on the bucket with coefficients allowed to depend on $\beta$.

**Public matrices.** Put $r=\lfloor\nu h\rfloor$. Choose public $k$-by-$r$ binary matrices $P,H$, writing $P_j,H_j$ for their first $j$ columns, with
$$ W_j=\sum_{v\in\mathbb F_2^j\setminus\{0\}}2^{k-|P_jv|}\le 2(r+1)2^j(3/2)^k,\qquad 1\le j\le r, $$
such that for each nonzero $v$ on $r$ bits some row has $(Pv)_i=0,(Hv)_i=1$. Indeed the number $Z_0$ of violations has mean $(2^r-1)(3/4)^k$ for independent uniform rows, while $W_j$ has mean $(2^j-1)(3/2)^k$. Fix row pairs greedily minimizing the conditional mean of $Z_0$ plus the sum of the ratios of the $W_j$ to their upper bounds. Initially it is below one for large sizes since $\nu<0.415037\rho$ and $\log(3/2)<0.584963$. Add failure of this initial test to the public fallback. Use current zero counts and violation flags, with factors $3/2$ and $3/4$ per remaining row, taking $2^{3r}\operatorname{poly}(k+1)$ operations.

Draw fresh uniform $y$ on $k$ bits and independent uniform $N$-by-$r$ binary $B$. Set
$$ i=g+y,\qquad L=H+\operatorname{diag}(y)P,\qquad C=B+E_0L. $$
Side 1 uses $i,B$ and side 2 uses $y,C$. Every prefix $L_j$ has full column rank by the row condition. Use the same subscript convention for $B,C$. Define
$$ F_{j,\beta}=\sum_{v\in\mathbb F_2^j}\chi_\beta(x(g+L_jv)+B_jv)e_{g+L_jv}. $$
Use the top piece $F_{r,\beta}$ and the differences $F_{j-1,\beta}-F_{j,\beta}$ for $1\le j\le r$. They sum to $F_{0,\beta}=D_\beta$.

On side 1, for the top piece list $(q,x(q))$ for every $q$, selecting only $q=g$. For its remaining terms use all nonzero $v$ at $j=r$, and for difference $j$ only vectors with last bit one, with negative sign since other terms cancel. For each such $v$ list
$$ q=i+H_jv+b,\qquad (q,x(q)+B_jv),\qquad \operatorname{supp}(b)\subseteq\{s:(P_jv)_s=0\}. $$
Choose privately just $q=g+L_jv$. It is present since $g+L_jv=i+H_jv+y\mathbf1_{P_jv=0}$. These extra lengths are at most $W_j$.

On side 2, for $F_{j,\beta}$ list the Walsh rows $\chi_\gamma$ with
$$ L_j^\top\gamma=C_j^\top\beta . $$
Their coefficients are $2^{j-k}\chi_\beta(x(g))\chi_\gamma(g)$ since $x(g+L_jv)+B_jv=x(g)+C_jv$, by Walsh inversion and the character sum over $v$. The length is $2^{k-j}$, using echelon form and free-bit enumeration. Concatenate both lists for differences.

**Combining the coordinates.** For each bucket piece $H_\beta$ take a fresh Section 2 hidden path. For each of its pieces $J'$ choose a Section 3 degree separately. Write the first multiplier at frequency $\beta$ as $\chi_\beta(w)P_\beta$ for first input $w$, so $P_\beta=\chi_\beta(c)p(|\beta\cap D|)$ in that section's notation. Put $E_\beta=\chi_\beta(Y)-P_\beta$, supported on its exceptional list, with the same endpoint conventions. Both factors are independent of $w$.

For each side-1 pair $(q,w)$ use the hidden first list of $J'$ times the raw bucket position $q$ times the Section 3 first list at $w$. Multiply its coefficients by the pair and hidden coefficients. On side 2 for each exceptional $\beta$ use the hidden second list of $J'$ times the indicated bucket Walsh rows times $\chi_\beta$, multiplying the hidden and bucket coefficients by $2^{-N}E_\beta$. The sum supplied is
$$ 2^{-N}\sum_\beta J'\otimes H_\beta\otimes\chi_\beta\,(P_\beta+E_\beta). $$
Hence summing over hidden and bucket pieces gives the desired tensor by inversion. All slot coins are fresh across slots. Conditional on the parent history, $i$ is uniform independent of $B$, and $y$ is uniform with $C$ independent uniform even given $y$. Thus each entire local list has a law using only its local parent data, since the hidden paths have target-independent marginals and independent coins even when several pieces share a bucket seed.

## 6D. Restricted endpoints and root costs

Orient hidden paths with projection on side 1 throughout this section. Use Section 6A's ordinary path for every difference and the light top, and its restricted path for every middle top. For heavy corrections use Section 4 in the original basis with one slot for every $q_0$ and every nonzero $u$. Privately zero out coefficients except for heavy words. Use the restricted path. Subtract all real corrections as in Section 4. Each occurs exactly once.

For the initial raw first endpoint of a middle top restrict the $v=0$ list at position $q$ to hidden words $z'$ with
$$ |Z'q'_0(q)+R(z'+u)|>(1+\theta_-)d . $$
At every nonzero $v$ instead require only that this word have weight outside the chosen quarter greater than $3(1+\theta_-)d/4$. The latter test is independent of the bucket position since the last columns of $Z'$ are supported inside that quarter. Thus every selected term contains $z_*$, even at shifted positions. Make the whole-weight restriction also for the heavy initial endpoint in its own coordinates. These are public filters applied only to the raw part of the first difference. For real slots that difference still equals the second component of the next split in the required sum. Unselected terms and dummy slots use zero coefficients even if the target is absent. Thus the restrictions preserve correctness and privacy.

For all rows except light,
$$ 0<e_*<2-2H((1+\theta_-)/2). $$
For each fixed $u$ the map $(q'_0,z')\mapsto Z'q'_0+R(z'+u)$ is bijective. Therefore the whole-weight list summed over buckets costs at most $2^{D+(1-e_*)h+o(h)}$ by the binomial tail on the $2d$ bits. The outside-weight test likewise has at most $2^{D+(1-3e_*/4)h+o(h)}$ passing pairs, using the tail on $3d/2+O(1)$ bits. In each bucket its count is constant across positions. For nonzero $v$ in the top piece multiply that bound by at most
$$ W_r/2^k\le2^{-(0.415037\rho-\nu)h+o(h)}. $$
This pays the remaining $e_*/4$ since $0<\nu<0.415037\rho-e_*/4$ in all bucket classes. Slot repetitions are polynomial. No per-bucket tail estimate is needed.

**Effective rates.** Factor out $2^D$ for all positions at each fixed $u$. A rate pair prices the first and second lists in that order. Use the pairs $(a,b)=(1-e,B_k(e))$ at the left subdivision points of each hidden segment of Section 6A, with $k$ here denoting the number of projections. Also use $(0.8,1)$ at the end. Price the initial restricted difference by the pair at $e_*$ and at each junction take the larger second rate. Add $10/K$ to both coordinates as in Section 6A. For heavy use these rates unchanged. For bucket pieces adjust by
$$
 \text{top}:\ (a,b-\nu),\qquad
 \text{difference }j:\ (a-0.415037\rho+j/h,\ b-j/h).
$$
These are upper rates in units of $h$, before suffix factors, by the two list lengths of Section 6C, the raw bounds just proved and $k=\rho h+o(h)$. The extra factor from $j-1$ is constant. When $h=0$ use the public fallback. Signed adjustments refer to aggregate lengths, with the factor $2^D$ retained.

For the top or heavy pieces take the folded parameters from their root row. For all differences take the light parameters. In (4) use the adjusted rates and $a=b=A_*$ as budgets. They apply to each group summed over buckets and slots, since at a given degree the first suffix count is uniform and the second uses a uniform upper bound. Thus $2^D$ times the sum of these minima times $2^{o(m)}$ bounds normalized lengths over the entire tag. For differences the adjusted weighted sum increases with $j$ since $t<1$, so for an upper bound substitute $j/h=\nu$.

Here are exact final checks. For each root row $0<t<1$, $0<v<4$, $0<\lambda,\eta<1/2$, $q-Q>10^{-9}$. For every bucket row $0<\rho<1-H(\theta)$, with $\rho<0.248$ for the middle rows. Each nonlight $e_*$ lies in $(0.06200868,0.2)$. For each applicable segment test its two endpoints including both junction values and test the extra final pair. Form the adjusted pair $(a',b')$ as above before the $10/K$ additions, using $\nu$ for $j/h$ on differences. For every test, with $\psi=a'+tb'+100/K$,
$$ (1+t)A_*-z(1+t+\psi/2)-(1-z)q>10^{-7}. \tag{5} $$
These rational comparisons extend through each segment by affineness. Thus Section 5's expectation bound applies termwise. Fix a single $G$ minimizing conditional means of the sum for all parts as in that section. There are polynomially many terms in $m$. Each has the required slack including the $50/K$ allowance, and the projection fits since $1-z=A_*$. This proves both list bounds $2^{A_*m+o(m)}$.

For completeness, all decimals are exact rationals. For interval verification normalize log arguments by powers of two to $x\in[1,2]$, put $w=(x-1)/(x+1)$ and sum $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ with upper remainder $2w^{121}/(121(1-w^2))$ for $\ln x$. Divide by the analogous bounds for $\ln 2$. For exponentials use reciprocals for negative arguments, and degree 100 of the Taylor series for $\exp x$, $0\le x\le8$, with upper remainder $2x^{101}/101!$. Both remainders follow by a geometric bound. Outward rounding to multiples of $10^{-30}$ after elementary function evaluations suffices. This gives a minimum surplus in (5) exceeding $1.38\cdot10^{-6}$ across 47 comparisons.

## 7. Bit costs

All split fractions, depths, grids and numbers of layout types are fixed independently of length. Bounded exceptions and all subexponential factors are uniform. All indexing, counters, elimination, copying, arithmetic and transient reads and writes are charged at polynomial bit cost per item. All sizes are $2^{O(m)}$, so addresses need $O(m+1)$ bits. The client generates public data afresh, with no advice.

A Section 6 dictionary stores $O(2^h)$ values per side including all paths. At each depth all physical prefixes together index $2^{h+5}$ entries. The raw entries also fit. A suffix dictionary has $O(2^N)$ entries. In one root layout with bucket dimension $k$ store the hidden and suffix dictionaries tensored with raw bucket entries on side 1, bucket Walsh entries on side 2. All slots and prefix lengths use the same dictionaries. Over $2^{D-k}$ buckets this takes $O(2^{D-k}2^{k+h+N})=O(2^l)$ entries. Heavy slices, full projection and fallback tables fit the same bound. Store only values in concatenated product order with at most logarithmic length metadata. Sizes and offsets follow by sums and products of dimensions and public fallback tests. Both servers together use linear bits.

For setup, Walsh transforms use pairwise sums and differences along successive bits by factoring the character. Invert after zeroing outside a bucket to make the weight tables. Apply successive transforms along each tensor axis, by linearity. The basis changes, permutations, padding, transforms and packing take $2^m\operatorname{poly}(m)$ bit operations. Root layouts cost $2^{6d+o(m)}$, including Section 6C since $r\le d$ eventually. The Section 6 embedding takes $2^{2\ell+o(h)}$ per split, with the matrices taking $2^{h+o(h)}$. The root test matrix and covers take $2^{2h+o(m)}+2^{3\lceil N/16\rceil+o(m)}$. These public choices can be reused across fibers. Even charging them to both servers gives the declared $O(n^2)$.

A crude client bound per hidden path is $2^{4h+o(h)}$. In Section 6 the number of prefix masks across levels is at most $k2^b$. Each can be generated with its list by looping over prefixes, determining true tags and activity forward from the target. For the raw side, enumeration with the stated guesses has polynomial cost per leaf after setup, including private selection, since every partial guess extends and the depth is bounded. The raw exponent is at most one by the table on the stated segments. The endpoint lists, setup, concatenations and client-only coefficients all fit this crude bound.

At root the public setup for the client costs at most $2^{\max(3z,3/16)m+o(m)}$. Keys including all slots and prefixes number $2^{2d+o(m)}$, so child generation costs at most $2^{3zm+o(m)}$ with $3z<0.68$. Even enumerating all bucket pairs and all $2^h$ raw hidden words to apply public filters fits this allowance. Here only Section 3 is used for suffixes. On side 1, for each bucket pair and hidden entry enumerate its first suffix list directly. On side 2 for each hidden entry enumerate the exceptional suffix frequencies, then the bucket Walsh rows at each frequency. Every such solution set is nonempty by full rank. Skip empty hidden lists. The overhead per pair and hidden entry even for empty suffix lists fits the child allowance. All other generation, bookkeeping, message processing and dot products cost $2^{o(m)}$ per address including projection, so client work is at most $2^{A_*m+o(m)}$.

Each header, address and reply entry costs $O(m+1)$ bits. Servers make two bit probes per field value including repetitions plus at most polynomial length overhead, with polynomial bit work per entry for parsing, addressing, memory access and reply generation. Thus combined $T,C,U$ are each at most $2^{A_*m+o(m)}$ in every execution. Since $m=\lceil\log n\rceil+7$ at root and $A_*<\alpha$, the strict gap absorbs all subexponential factors. The declared envelopes have indices $\alpha,1,\alpha,2,\alpha,\alpha$ in order $T,S,C,P,U,L$.

