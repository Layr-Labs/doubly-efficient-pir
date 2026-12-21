# Two-server PIR with weight classes and affine bucket reads

## 1. Result

Put $\alpha=0.774583$ exactly. We give a uniform single-round stateless-client protocol for any static $n$-bit database, $n\ge2$, and any index. Correctness is perfect and each noncolluding server's complete view is perfectly private. Joint worst-case bounds are
$$ T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2). $$
Constants are enormous. We make no constant-probe claim.

In an affine projection the zero tag isolates the requested bit. We divide the required corrections by the weight of the corresponding zero-tag pivot. Large weight restricts a public endpoint of the hidden read. Small weight leaves few requests, which we balance into public buckets and retrieve privately inside each bucket. A random affine shift lets the suffix interpolation share work with this extra hidden read. The new steps are in Sections 6A–6D.

We build on the finite-difference method of Henzinger and Ragavan and DepirCheaper #28,37,39,41, the telescoping path of #51, the nested projections of #52 and the adaptive pivots of #53 (zero-based public ordering). We include all proofs.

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

For list exponents $(b,a)$ set $m=l+5$, $d=\lfloor zm/2\rfloor$, $N=m-2d$, $0<z<0.49$. Use a $2d$-bit pivot and $N$ suffix bits. Take $p=g=w=0$ or $0<p<1/4,\ 0<g<H(2p)/2,\ H(p)<w<1$.

**Covering map.** For $p>0$ there is a binary linear map $J$ from $b'$ bits onto $k\ge b'H(2p)-O(\log(b'+2))$ bits even restricting inputs to weight at most $\lfloor2pb'\rfloor$. Indeed for ball size $M$, $r=\lfloor\log M\rfloor$, a random $r$-row map has expected ordered collisions at most $M+M^2/2^r$ since nonzero differences map uniformly. Some image has size at least $M^2/(M+M^2/2^r)\ge2^{r-1}$ by Cauchy-Schwarz. Adjoining a translate squares the uncovered fraction or better by averaging intersections. After $\lceil\log(r+1)\rceil$ steps fewer than one point remains uncovered. Quotient out the span of those translations to get surjectivity, then use Section 3's mode bound. Find the largest possible $k$ by exhaustive matrix and image search in $2^{O((b')^2)}$ time, recording one ball preimage $\omega_z$ per output.

**Selector.** Put $\tau=\lceil\sqrt d\rceil$, $r=(\tau+1)\lceil\log(2d+1)\rceil$, $h=d-\lfloor 2dg\rfloor+r$, $h_0=2d-h$. For every candidate pivot $a_*$ of weight in $[d-\tau,d]$ construct a rank-$h$ matrix $T_{a_*}$ and field multiplier $W_{a_*}$ with
$$ T_{a_*}(q+a_*)=0\ \Longrightarrow\ W_{a_*}(q)=[q=a_*]\quad\text{for candidate }q. \tag{2} $$
On successive complete blocks of $b'=\max(1,\lfloor d^{1/4}\rfloor)$ one positions, constrain the difference $q+a_*$ to lie in the image of $J^\top$ by elimination. Force zero on residual ones. At $p=0$ just force zero on all ones. The saved equations sum to at least $\lfloor2dg\rfloor$ eventually by the strict entropy gap. On each complete mapped block with difference $v'$ use multiplier
$$ 2^{-k}\sum_{z\in\mathbb F_2^k}\chi_{\omega_z}(v'). $$
At $v'=J^\top u'$ this is $[u'=0]$. Take their product $W_{a_*}$, empty product one. Its spectrum in $q$ is in the fixed ball $\mathcal U$ of radius $\lfloor 2dp\rfloor$, since block radii sum to at most $2p|a_*|$. Thus $|\mathcal U|\le2^{2dw}$ by the ball bound at $X=p/(1-p)$ or directly for zero. Coefficients are zero off products of representatives with zeros elsewhere, and otherwise $\chi_\omega(a_*)$ times the product of normalizations. Both value and coefficient computation take $2^{o(m)}$ time by the block formulas.

Add $r$ parity rows excluding nonzero kernel words of weight at most $\tau$, greedily choosing columns outside sums of at most $\tau-1$ earlier columns including the empty sum. Encoding by padded index sequences shows fewer than $2^r$ forbidden choices, and search takes $2^{o(m)}$. Keep a basis of the equations and complete to rank $h$ with coordinate rows. Now if the multiplier on the kernel is nonzero no one was lost, hence at most $\tau$ zeros changed within the slab, proving (2). For $d=0$, $h>2d$ or insufficient saved equations at **any** permitted weight, use both full raw lists with first coefficients evaluating the target and second zero. These public exceptions occur only at bounded lengths per fixed split.

**Embedding.** There are at least $2^{2d}/4$ candidates by Chebyshev (variance $d/2$) and symmetry. Choose $R$ with $h$ columns retaining at least a quarter of them with $T_{a_*}R$ invertible. At column $j+1$ maximize the number retaining independent images. By full rank the average survival fraction is $1-2^{j-h}$, and $\prod_{i=1}^h(1-2^{-i})\ge(1/2)(1-\sum_{i\ge2}2^{-i})=1/4$. Search all columns against all labels in $2^{4d+o(m)}$ time. Complete a basis $[Z\mid R]$ and write $q=Zq_0+Rq_1$, $q'=(q_0,q_1)$ in $h_0,h$ bits. Embed the input in the first $2^l$ pairs (retained pivot, arbitrary suffix) in order, zero elsewhere, possible since $2^m/16\ge2^l$. Locate targets by division by $2^N$ and the retained list. Denote the array by $f(q',s)$.

**Projection.** For a target $(a_*,s_*)$ with pivot coordinates $a'=(a_0,a_1)$, put
$$ M=(T_{a_*}R)^{-1}T_{a_*}Z,\qquad c=Ma_0+a_1. $$
The tag $u=q_1+M q_0+c$ vanishes precisely on the kernel translate in (2). With a public $N$ by $h$ matrix $G$ chosen below, draw independent uniform $y_*$ on $N$ bits and $E$ of size $N$ by $h_0$. Set
$$ r_*=s_*+y_*+Ea_0,\quad\Delta=\operatorname{diag}(y_*)G,\quad A=[E+\Delta M\mid\Delta]. $$
Side 2 stores the full unnormalized Walsh transform of $f$. List
$$ \widehat f(A^\top\beta+[Z\mid R]^\top\omega,\beta)
 \quad(\beta\in\mathbb F_2^N,\ \omega\in\mathcal U). $$
Coefficient $2^{-N}\chi_\beta(s_*+Aa')$ times the corresponding multiplier coefficient gives on summation
$$ \sum_{q'} W_{a_*}(q)\, f(q',s_*+A(q'+a')) $$
by character orthogonality in the suffix. By padding and (2) the zero tag supplies precisely the target.

For **every** $q_0$ and nonzero $u$ put
$$ z_*=u+M q_0+c,\quad x=r_*+E q_0,\quad S_0=\{i:(Gu)_i=0\},\quad Y=y_*\mathbf1_{S_0}. $$
At $q_1=z_*$ the suffix equals $x+y_*+\Delta u=x+Y$. On this $q_0$ slice generate a fresh independent child path for $e_{z_*}$ on $h$ bits. Tensor each piece by Section 2 with a suffix split for $e_{x+Y}$ of Section 3 or 5A chosen by Sections 5 and 5C, using fresh independent coins per key and piece. Subtract the result with multiplier $W_{a_*}(Zq_0+Rz_*)$ via client coefficients only. This accounts for each nonzero-tag term once. Store per slice the entire child dictionary on each side tensored with that side's entire suffix dictionary, including all path members with their assigned orientations. No copies per key or query are needed.

**Privacy and messages.** Each seed $(E,r_*)$ and $(y_*,A)$ separately has target-independent law since $r_*$ given $E$ is uniform and the left block of $A$ given $y_*$ is uniform. Given parent coins, local child lists jointly within each key have fixed target-independent law by induction and are independent across keys. Suffix lists are conditionally independent of these and each other with laws depending only on the local seed and public data since $x$ is local on side 1, $Y$ on side 2. Hence every local combined list has target-independent law, including order and repetitions.

At the root pad $n$ bits to $2^l$, $l=\lceil\log n\rceil$, and request entry $i-1$. Deterministic setup stores packed dictionary values in fixed order. The stateless client sends each server its list length and ordered absolute cell addresses as binary integers prefixed by bit length in unary with terminator (one digit for zero). Each replies once with the two-bit values in order. The client sums both dot products to recover the bit. All coefficients are private. At fixed database the whole honest view, including setup, addresses, intermediate computation, values and answer, is deterministic given the list and public length, proving perfect privacy.

## 5. Outer list bound

Let child piece exponents in parent side order be $a_i,b_i$ with $a_i+t b_i\le\psi$. For Section 3, $0<t,v<4$, set
$$ Q=t\log M_0+(1+t)\log((1+2^{(V+tB)/(1+t)})/2). $$
It suffices that
$$ a\ge1-z(1-w),\qquad b+ta\ge z(1+t)+z(1/2-g)\psi+(1-z)Q+50/K. \tag{3} $$
The first pays for the projection. For $s=|S_0|$ and each piece minimize over degrees the dyadic
$$ 2^{\lceil h a_i\rceil-\lfloor mb\rfloor}R_s(j)+
 2^{\lceil h b_i\rceil-\lfloor ma\rfloor}F_s(j). \tag{4} $$
Compute counts exactly using cover size times ball size times bucket count, and maximizing over permitted folded weights the sum of $\binom ak\binom{N-a}{W-k}$ for exceptional pairs of total weight $W$, intersection $k$, with endpoint conventions. This takes polynomial time after covers. Let $D_s$ sum the minima over pieces. The sum of actual correction lengths per key divided by their respective budgets $2^{mb},2^{ma}$ is at most $2^{o(m)}D_s$.

Equate $ha_i-mb+sV+tvj$ and $hb_i-ma+N\log M_0+sB-vj$ over real $j$. Within $[0,N]$ round to nearest integer. Below zero take $-1$ since $M_0\ge2,B\ge0$. Above $N$ take $N$ since then exceptions vanish. Thus by (1) the log minimum is at most
$$ [h(a_i+t b_i)-m(b+ta)+Nt\log M_0+s(V+tB)]/(1+t)+2vN/K+O(\log m). $$
For independent uniform rows of $G$, $s=N-|Gu|$ is binomial $(N,1/2)$ for each nonzero $u$. Its exponential moment gives
$$ \mathbb E_G[2^{h_0}\sum_{u\ne0}D_{N-|Gu|}]\le
 2^{[2d(1+t)+h\psi+NQ-m(b+ta)]/(1+t)+2vN/K+o(m)} . $$
This is $2^{o(m)}$ or less by (3) and $h=(1/2-g)zm+o(m)$. Fix rows greedily minimizing the conditional expectation on the left. For each of $2^h$ choices sum over nonzero tags with the known partial zero count plus the remaining binomial distribution. The mean cannot increase by averaging. This uses polynomial-bit dyadics in $2^{2h}\operatorname{poly}(m)$ time after computing the $D_s$ and proves worst-case list bounds.

## 5A. Nested suffix protocol

Levels 1 and 2 replace Section 3. Use local notation. Given $x,Y,S_0$ as there, we will get a first list law using only $x,S_0$ and a second using only $S_0$. Options always include one-sided raw lists, either listing every offset of $x$ on $S_0$ on side 1, or every entry on side 2.

Put $\sigma=s/N$. Take depth $j=1,2$ or $3$, using 3 only for $\sigma\in[0.43,0.60]$. Use $p=g=w=0$ at depth 1 and otherwise rows $j,p,g,w$ below satisfying Section 4.

```
2 0.06594 0.2812858208023 0.3505865146819
3 0.16223 0.4545828808054 0.6396178317558
```

Put
$$ r=1/2-g,\quad B=(1-w\sigma)^{-1},\quad H_*=r\sigma B,\quad M=1+H_*,
 \quad (V_1,V_2,V_3)=(1,B+M,B+13M). $$
Take $\delta>0$ on the $1/K$ grid with $\delta V_j\le1$, $D=\delta N$. Use first pivot length $l_1=\lfloor BD\rfloor$, rounding $\sigma$ down to the grid first for this floor only. Thus $|l_1-BD|\le10N/K+1$ by differentiation since $w<2/3$. Of the remaining $L=N-l_1$ positions only at depth 3 take a second pivot, of adaptive length $l_2$. The rest are the terminal $n_*$ bits.

**Fixed layouts.** Allow every permutation of $K^8$ consecutive nearly equal chunks before cutting the first pivot. Choose the first with active count $s_1$ on this pivot within $N/K$ of $\sigma l_1$ (active means in $S_0$). In random order the first $\lfloor l_1K^8/N\rfloor$ chunks have active count of mean within $N/K^8$ of $\sigma l_1$ and variance at most $K^8\lceil N/K^8\rceil^2$ by nonpositive covariance under sampling without replacement. Their length differs from $l_1$ by at most $K^8+N/K^8$, so Chebyshev suffices. For depth 3 allow rotations of the following $L$ bits starting at multiples of $\lfloor N/K\rfloor$ below $L$, and $l_2=\lfloor j'N/K\rfloor$ for positive integers $j'\le K$ with $l_2\le L$. Section 5B chooses these per first tag. Rotate all following data accordingly after the first projection.

Put $\epsilon=K^{-3}$. For a pivot of length $l'$ partition into $K^8$ nearly equal groups labeled by distinct nonzero vectors in $\lceil\log(K^8+1)\rceil$ bits. Use all linear forms on the labels as XOR masks constant on groups. Some mask balances the shifted pivot target on both active and inactive parts, meaning each weight within $\epsilon N$ of half its part size. This holds for any partition since group bits under a random form are pairwise independent uniform, giving each variance at most $K^8\lceil N/K^8\rceil^2/4$. Apply Chebyshev. Process every mask independently with coefficients zero except at the first balanced one. Its target belongs to the slab of shifted total weight within $2\epsilon N$ of $l'/2$.

For all these constantly many layouts store raw entries on both sides. Side 2 stores for each pivot and mask per preceding word the full Walsh transform on pivot and following bits after zeroing outside this pivot slab only. Also store unrestricted terminal transforms per preceding word. No copies depend on active sets or terminal dimensions.

Use $r_0=\lceil N/K^2\rceil$ parity rows excluding nonzero kernel words of weight at most $\lfloor4\epsilon N\rfloor$ on each pivot by Section 4's greedy method. At most $2^{NH(4\epsilon)}<2^{r_0}$ choices are forbidden by the ball estimate and $H(u)\le u\log(e/u)$ with Euler's $e$. For $N<K^{12}$ use full raw lists on both sides, selecting the target on side 1 only. Above that the variance bounds suffice. Use the same fallback on public failure of first cut balance, tag length $h_1>l_1$, or insufficient equation budget for any balanced weight below. All exceptions are bounded uniformly.

**First pivot.** Let $a_1,w'$ be pivot and following targets, $I$ the inactive pivot positions. Take $h_I=\min(|I|,\lceil |I|/2\rceil+\lceil\epsilon N\rceil)$ coordinate checks on $I$, shifted ones first. These are local to side 1. On active shifted ones apply Section 4's weighted selector with complete blocks of $\lfloor N^{1/4}\rfloor$ among the first at most $\lfloor s_1/2\rfloor$ ones. Check all remaining ones individually, all ones if $p=0$. Pad these active equations plus the parity rows on the entire pivot with zeros to
$$ h_U=\lceil r s_1\rceil+3r_0+3,\qquad h_1=h_I+h_U. $$
This fits since complete blocks require at most a fraction $1-2g$ of equations eventually and a balanced mask has at most $\epsilon N+O(N^{1/4}+1)$ residual ones. Also $h_1\le l_1$ eventually since $l_1\ge N/K-1$. At an unbalanced mask use zero rows for the $h_U$ checks and multiplier one. Write $T_1$ for the matrix, inactive rows first. Use the block multiplier on the difference from $a_1$, supported spectrally in the fixed active ball of radius $\lfloor p s_1\rfloor$. For the chosen mask the zero tag and nonzero multiplier force no loss of shifted ones. Within the slab at most $4\epsilon N$ positions then change, so parity isolates the target, with multiplier one.

On following active rows use fresh independent uniform $y,E$ with $E$ on $l_1$ columns and
$$ R=w'+y+Ea_1,\qquad A=E+\operatorname{diag}(y)G_1T_1 . $$
Elsewhere take $y,E,A$ zero and $R=w'$. The first seed uses $R,E$. With test matrices specified in 5B, side 2 lists its slab transform at $(A^\top\beta+\omega,\beta)$ for every following frequency and every indicated ball shift. Exactly as in Section 4 use phase $w'+Aa_1$ and multiplier coefficients to sum weighted slab entries at $(q_1,w'+A(q_1+a_1))$.

For each first word $q_1$ take every nonzero $u_1$ with inactive part given by the checks on $q_1+a_1$ and remaining $h_U$ bits free. On following active coordinates let $S'$ be the zeros of $G_1u_1$. Put
$$ v=R+Eq_1+y\mathbf1_{S'}. $$
This equals the required following argument at $u_1=T_1(q_1+a_1)$, and is known to side 1 off $S'$. Subtract the evaluation at $(q_1,v)$ with the multiplier and private indicators of actual tag, chosen mask and slab. This leaves the isolated target. Depth 1 reads raw entries on side 1 with all possible bits on $S'$. Depth 2 uses the terminal procedure at $v$ with unknown set $S'$.

**Depth 3.** After rotation write $v=(a_2,w'')$. The survivors $S'$ now define the active positions, $a$ on the second pivot and $b$ on terminal bits. Consider all $2^a$ completions $g'$ of $a_2$ on unknown bits. For each second mask and guess make $T_{g'}$ check all inactive bits by identity and on active bits use rank
$$ h_2=\min(a,\lceil a/2\rceil+2r_0+2),\qquad k_2=l_2-a+h_2\quad\text{total rows}. $$
At a balanced guess check shifted active ones and the parity equations restricted to active bits. Keep a basis and complete with active coordinate rows, possible since initial count is at most $a/2+\epsilon N+r_0$. At an unbalanced guess take any $h_2$ active coordinate rows. Zero tag isolates a balanced guess within the slab by the same no-loss argument.

On active terminal positions take fresh uniform $y_2,E_2$ and
$$ R_2=w''+y_2+E_2a_2,\qquad A'=E_2+\operatorname{diag}(y_2)G_2T_{a_2}. $$
Elsewhere sample independent uniform rows of $A'$ directly. Side 1 uses $R_2,E_2$ on active positions, $A'$ elsewhere. Side 2 lists the second slab transform on slice $q_1$ at $((A')^\top\beta,\beta)$ for all terminal frequencies. Phase $w''+A'a_2$ gives the slab sum with terminal argument $w''+A'(q_2+a_2)$.

For each $q_2$ group guesses by $u_2=T_{g'}(q_2+g')$, omitting zero. Let $V$ be the active terminal coordinates where $G_2u_2$ vanishes. Use terminal centers
$$ z_{g'}=R_2+E_2q_2+y_2\mathbf1_V\ \text{on active bits},\qquad
 z_{g'}=w''+A'(q_2+g')\ \text{elsewhere}. $$
These coincide on $V$, are locally known off $V$ and give the required argument at the true guess by substitution. Subtract the corresponding terminal read by private indicators of true guess, slab and selected mask. This again leaves precisely the desired term. For fixed $q_2$ the inactive tag is fixed. For fixed $u_2$ there are $2^a 2^{a-h_2}$ pairs of a guess and $q_2$ by full rank.

**Terminal and privacy.** In a group of centers $z$ agreeing on unknown part $V$ (one center at depth 2) take one fresh uniform terminal vector $y_f$. Put $J_f=\operatorname{diag}(y_f)G_f$ with $l_f$ columns common in number to the class below. For every center and nonzero $u_f$ side 1 supplies $z+J_fu_f$ by listing raw entries with these known bits off $V$, common $z+y_f$ where $G_fu_f$ is one on $V$, and arbitrary bits on remaining positions. It uses $y_f$ itself only off $V$. At full column rank side 2 lists Walsh rows on $\ker J_f^\top$. Phases at $z$ and normalization $2^{-(n_*-l_f)}$ sum over $z+\operatorname{im}J_f$ by orthogonality. Subtract the supplied nonzero-image rows. At deficient rank use a fixed dummy second list of the same $2^{n_*-l_f}$ length. Some nonzero kernel word already supplies the target, so select it privately without changing the first list. All centers can share the second list as only phases change.

Conditional on earlier draws and actual targets, $R$ on active rows is uniform given $E$, likewise $R_2$ given $E_2$. Other first-side data are locally known or fresh independent rows. Rotations, guesses and grouping use only this information. The common unknown vector receives a single independent uniform mask per group. Thus the first marginal uses only $x,S_0$.

For side 2, $A$ is uniform on original following active rows and zero elsewhere, $A'$ uniform on all terminal rows, even conditional on earlier history and current selectors. Fill second projections and terminal slots to Section 5B counts with independent dummy slopes or terminal masks of identical laws and zero coefficients. Emit addresses by stage, layout, masks, physical preceding words and count class, real slots ordered by branch labels before drawing that stage's coins, followed by padding. No pointers or labels are sent. Given earlier stages, each filled array has fixed product law since real and dummy slots within each class use identical distributions and dictionaries. Thus the second marginal uses only $S_0$.

## 5B. Simultaneous list bounds and adaptive cuts

Write $f(z)=\log((1+2^z)/2)$, $c_i=\log(1+2^{-i})$, $f(c_i)=c_{i+1}$, $c'=2f(c_1/2)$. Put
$$ p_m(d)=2^{-m}\binom md,\qquad
 H(r,m,d)=\min(2^r,\lceil64N(m+1)\max(1,2^r p_m(d))\rceil). $$

**Matrix lemma.** Use $m\le N$ tested rows, $r$ free and $i$ fixed tag coordinates. A deterministic binary matrix satisfies both of the following bounds for every zero count $d$.

* For each fixed part of the tag, at most $H(r,m,d)$ free completions give $d$ zeros.
* Over all **nonzero** tags, at most $4(m+1)2^{i+r}p_m(d)$ give $d$ zeros.

Build free columns first. For the first $j$ columns $C_j$, let $L_{j,d}(x)$ count $j$-bit words $u$ with $d$ zeros in $x+C_ju$. Put $q=m+1$, $p_d=p_m(d)$ locally,
$$ R_d=16q\max(1,2^rp_d),\qquad P_d(l)=\sum_{k=0}^N\binom lk R_d^{-k},
 \quad Z_j=\sum_d\mathbb E_x[P_d(L_{j,d}(x))-1] $$
for uniform $x$. Initially $Z_0=\sum_d p_d/R_d\le 2^{-r}/16$. Convolution gives $P_d(a)+P_d(b)-1\le P_d(a+b)\le P_d(a)P_d(b)$. With next column $v$ the two counts added are at $x,x+v$, independent arguments under uniform $x,v$. Thus always $Z_{j+1}\ge2Z_j$ and $\mathbb E_v Z_{j+1}\le2Z_j+Z_j^2$. Choose a column with
$$ Z_{j+1}\le2Z_j+2Z_j^2,\qquad L_{j,d}(v)\le 2q\,2^j p_d\quad\text{for all }d . $$
Indeed $\mathbb E_v L_{j,d}(v)=2^j p_d$. Apply Markov to these and $Z_{j+1}-2Z_j$, using strict excess and a union bound (zero means give no failures).

Now $1+2Z_r\le(1+2Z_0)^{2^r}\le e^{1/8}<2$. Thus $P_d(L_{r,d}(x))\le2^{m+1}$ at every shift. For $l\ge N$ its degree-$N$ term is at least $(l/(NR_d))^N$ by the binomial product. Hence $l=L_{r,d}(x)\le4NR_d$ even for $l<N$. This proves the cap for every possible fixed-column contribution. Append fixed columns retaining just the $q$ inequalities on $L_{j,d}(v)$. Each column adds exactly this many new nonzero tags to the zero-shift count. Summing the geometric bounds proves the second assertion including multiplicities. No rank condition is used.

Test every candidate column, shift and old tag, using $2^{2m+r+i}\operatorname{poly}(N)$ operations. Binomials with $O(N)$-bit tops and lower indices at most $N$ have polynomial bit length by the product formula. Common denominators use only polynomially many $R_d$ to powers at most $N$ and dyadics. Even repeating for earlier tags of length $h$ costs $2^{2N}\operatorname{poly}(N)$ when $h+m+r+i\le N$, as in both applications below.

**Padding and dimensions.** Choose $G_1$ by the lemma on $s'=s-s_1$ active following positions with $h_U$ free and $h_I$ fixed coordinates. Other rows may be zero. For each survivor count $W=|S'|$ put
$$ H_1=H(h_U,s',W),\qquad k=\log\max(1,2^{h_U}p_{s'}(W)). $$
Per first word there are at most $H_1$ such tags and $\log H_1\le k+O(\log(N+1))$. Depth 2 terminal class $W$ uses $H_f=H_1$ slots per first word and mask.

At depth 3 use
$$ l_2=\left\lfloor\frac NK\left\lfloor\frac{K(D+k)}N\right\rfloor\right\rfloor . $$
Compare the $K$th power of the argument of the log defining $k$ against powers of 2 since $KD$ is integral. Thus $D+k-N/K-1\le l_2\le D+k$. Choose the permitted cyclic start minimizing the second pivot survivor count $a$. The mean over all starts is $Wl_2/L$ and rounding a minimizing start down costs at most $N/K$, so
$$ a\le Wl_2/L+N/K,\qquad b=W-a. $$
For each first word, mask pair, $W$ and allowed start fill to $H_1$ second-projection slots, including unused starts. For each nonzero $u_1$ choose $G_2$ by the lemma on the $b$ surviving terminal rows with $h_2$ free bits and $l_2-a$ fixed bits. Put $d=|V|$, $H_2=H(h_2,b,d)$. The terminal class specifies $W$, start, $a,d$. For each pair of words and masks fill to $H_f=H_1H_2$ terminal slots per class by the cap with fixed inactive second tag. Include all integer counts in range even without real slots. Class counts are polynomial.

Use $l_f=\min(n_*,\lfloor D\rfloor+\lceil\log H_f\rceil)$ by bit lengths. We have
$$ |l_1-BD|\le10N/K+1,\quad |h_U-H_*D|\le10N/K+O(1),\quad |s'-\sigma L|\le N/K $$
by rounding and cut balance. Depth 2 clipping loses at most $30N/K+O(1)$ since $\log H_f\le h_U$ and $\delta(B+M)\le1$. At depth 3, $L\ge13MD$ since $l_1\le BD$ and $\delta(B+13M)\le1$. Thus $12(D+h_U)\le L$ for large $N$ when $\delta\ge1/100$ by the above errors, and for smaller $\delta$ directly since $B,M<3$. Hence $l_2/L\le1/12$ and there is no clipping since $\log H_f\le h_U+h_2$, $h_2\le l_2$.

The second log count per terminal class over physical slices is $N+\log H_f-l_f$. For the first projection the log is at most $N-l_1+ws_1$, for the second $N+\log H_1-l_2$ per class. These give total second log bound $N-D+100N/K+o(N)$ at every depth.

**First list.** Suppress polynomial factors including the number of classes. For each terminal class choose a common $G_f$ by conditional means. Each nonzero $u_1$ has multiplicity $2^{l_1-h_I}$ first words by the inactive coordinate checks. At depth 3 each nonzero $u_2$ has further multiplicity $2^{2a-h_2}$ of guesses and second words. Sum over earlier nonzero tags of this class and nonzero terminal tags $u_f$, weighting by these multiplicities times 2 raised to the number of zeros of $G_fu_f$ on $V$. This bounds raw lengths uniformly. Under independent uniform matrix bits each center contributes in mean at most $2^{l_f+c_1|V|}$ before multiplicities. Fix bits greedily minimizing the conditional mean. Each row factor has mean $3/2$ if an unassigned bit still has nonzero coefficient, and otherwise is determined. Comparisons are polynomial-bit dyadic. There are at most $2^N$ tag tuples per class since tag lengths fit the respective blocks. Only public data are used.

Use $p_m(d)2^{yd}\le2^{mf(y)}$ by the binomial theorem. At depth 1 the lemma and first word multiplicity give log length at most $l_1+h_U+c_1s'$ using $y=1$. At depth 2 the lemma's total frequency bound and terminal mean give count for $W$ at most
$$ 2^{l_1+h_U+D}p_{s'}(W)2^{k+c_1W}. $$
Expanding $2^k$ and using the binomial bound once with $c_1$ or twice with $c_1/2$ gives log bound
$$ l_1+h_U+D+\max(c_2s',h_U+c's'). \tag{5} $$

At depth 3 per first word and tag, at most $2^{k_2}p_b(d)$ second tags give count $d$ up to polynomial factors. Multiplying by the second word and guess multiplicity and terminal mean gives at most
$$ 2^{l_2+a+D+k}\,p_b(d)\,2^{c_1d}\max(1,2^{h_2}p_b(d)). $$
As in (5), using $h_2\le a/2+2r_0+3$ yields log bound $l_2+D+k+za+cb+2r_0+3$ maximized over $(z,c)=(1,c_2),(3/2,c')$. Multiply by first multiplicity and first-tag frequency bound. Since $z\ge c$, $l_2\le D+k$ and $a\le Wl_2/L+N/K$, the resulting count is bounded apart from a factor $2^{2r_0+2N/K+O(1)}$ by
$$ 2^{l_1+h_U+2D+2k}\,p_{s'}(W)\,2^{[c+(z-c)l_2/L]W}. $$

For $k=0$ take $\rho=0$, otherwise $\rho=2.3158$. Then $2k=\rho(h_U+\log p_{s'}(W))+(2-\rho)k$. The binomial bound gives
$$ p_{s'}(W)^{1+\rho} 2^{[c+(z-c)l_2/L]W}\le 2^{s' g(l_2/L)},\quad
 g(x)=(1+\rho) f\left(\frac{c+(z-c)x}{1+\rho}\right). $$
This local function is convex by differentiation, hence on $[0,1/12]$ at most $v+u x$ for $v=g(0)$ and $u=12(g(1/12)-v)$. Also $0\le u\le z-c$ since $0\le f'\le1$. Replace $s'$ by $\sigma L$ at cost at most $2N/K$ in the log. Thus the log count is at most
$$ l_1+(1+\rho)h_U+2D+\sigma(vL+uD)+(2-\rho+\sigma u)k+2r_0+4N/K+O(\log(N+1)). \tag{6} $$
Take the maximum over the two pairs in order and within each over $(\rho,k)=(0,0),(2.3158,0),(2.3158,h_U)$ since $0\le k\le h_U$.

### Rates

Per bit, up to $10^5/K+o(1)$, the first-list bound is the maximum of the lines of the indicated depth
$$ c\sigma+D_j(\sigma)\delta,\qquad
 D_j(\sigma)=\frac{d_0+d_1\sigma+d_2\sigma^2}{1-w\sigma} $$
with columns $j,c,d_0,d_1,d_2$. Use these rational upper bounds in the protocol.

```
1 0.584962500723 1.000000000002 -0.084962500720 0.000000000002
2 0.321928094889 2.000000000002 -0.453800430370 0.000000000002
2 0.307279801254 2.000000000002 -0.220437957538 0.000000000002
3 0.169925001444 3.000000000002 -1.023763121089 -0.243042255335
3 0.163671637872 3.000000000002 -0.940873588060 -0.224787053809
3 0.163671637872 3.000000000002 -0.955216314302 -0.208825678266
3 0.161805429134 3.000000000002 -0.725864320692 -0.428390216891
3 0.156106738020 3.000000000002 -0.666147442031 -0.395668150818
3 0.156106738020 3.000000000002 -0.680490168273 -0.367573081114
```

To reproduce the table, divide the depth 1 bound, (5) or (6) by $N$ and substitute
$$ l_1/N=B\delta,\quad h_U/N=H_*\delta,\quad L/N=1-B\delta,\quad s'/N=\sigma(1-B\delta). $$
Take the branches in the displayed order. Each substitution costs at most $12/K+O(1/N)$ before multiplication, by the length and balance estimates above. The stated error follows even charging $30/K$ twenty times with multipliers of magnitude 50, plus the explicit parity and grid errors. To check coefficients, take the constant-in-$\delta$ term $c\sigma$ and multiply its accompanying slope by $1-w\sigma$. This gives a quadratic. Evaluate this formal polynomial at $0,1/2,1$ without changing branches and interpolate. Each printed coefficient exceeds its true value by less than $3\cdot10^{-12}$, verifiable by the intervals of Section 6.

## 5C. Using the new splits in (4)

For rows $i=1,2$ take $t=t_i,q=q_i$ from Section 6 and
$$
 F(\sigma)=q-t-10^{-11}+(1+t)\big[2.88539(\sigma-1/2)^2+1.92359(\sigma-1/2)^4\big].
$$
We claim for **every** $0\le\delta\le1$ the following pair of suffix rates is achievable up to $10^6/K+o(1)$.
$$ F(\sigma)+t\delta,\qquad 1-\delta . \tag{7} $$
Here are all polynomial comparisons certifying this. For row 1 use low depth 2 and high depth 3 on $I=[0.43,0.60]$. For row 2 use low depth 1 and high depth 2 on $I=[0.40,0.68]$. Outside $I$ use just the low depth. For a low line $(c_A,D_A)$ and high line $(c_B,D_B)$ of Section 5B the tests are as follows.

* $D_A<t$ throughout $[0,1]$, and $c_A\sigma<F$ on both closed intervals outside the interior of $I$.
* On $I$, $D_B>D_A$, $c_B\sigma<F$, and
$$ F(D_B-D_A)>\sigma[c_A(D_B-t)+c_B(t-D_A)]. $$
* For low depth $j$ throughout $[0,1]$ we have $F+t/V_j>\sigma$. On $I$, $F+(t-D_A)/V_{j+1}>c_A\sigma$.

To check, clear positive denominators and take left minus right for each strict greater-than test. Here is short exact verification pseudocode in words. For polynomial $p$ of degree $n$ on $[a,b]$ expand $p(a+(b-a)X)=\sum p_j X^j$. Return success if all $\sum_{j=0}^k p_j\binom{k}{j}/\binom{n}{j}$ for $0\le k\le n$ are positive. Otherwise check both halves recursively, failing if still unresolved at depth 24. All tests succeed (depth at most 14). This is sufficient since the tested entries are coefficients in the nonnegative basis $\binom nk X^k(1-X)^{n-k}$ summing to one, by binomial expansion.

To see this suffices, subtract $t\delta$ from both families of lines. If all low lines are at most $F$, take the low depth, using the raw first list alone if $\delta V_j>1$ by the third test. If some low line exceeds $F$ then $\sigma\in I$ and
$$ 0\le\delta<\frac{c_A\sigma-F}{t-D_A}<1/V_{j+1} . $$
Every high line after subtraction is below $F$ at zero and at this middle endpoint by the second test, hence also at $\delta$. Use high depth in this case. When using a depth round $\delta$ down to the grid, losing at most $1/K$ in the second exponent and at most $50/K$ in the first by the table. If it rounds to zero take the full second list alone. This proves (7).

For (4) minimize over the permitted grid options and the two one-sided raw options. As counts use powers of two with exponents the ceilings of $N$ times the rational rates (maximum of printed lines, $1-\delta$ respectively), adding $10^5N/K$ inside each ceiling. For one-sided options use actual counts. These proxies suffice up to a uniform $2^{o(N)}$ by Section 5B including bounded exceptions. They use just $s,N$. The minimum and the outer $G$ are computed as in Section 5. The intersection argument now equates
$$ h a_i-m b+N(F(\sigma)+t\delta),\qquad h b_i-m a+N(1-\delta) $$
where here $a_i,b_i$ denote the piece exponents as in (4). For an intersection below zero take the full second list alone, above one take the raw first list alone by $F+t\ge\sigma$. Thus the log of the minimum is bounded by
$$ \frac{h(a_i+t b_i)-m(b+t a)+N(t+F(\sigma))}{1+t}+10^6 N/K+o(m). $$
The bracket in $F$ is at most $1-H(\sigma)$, since the series about $1/2$ has positive even terms starting with coefficients $2/\ln 2,4/(3\ln 2)$ by expanding the derivative and integrating, with endpoints by continuity. The binomial probability of $s$ is at most $2^{-N(1-H(\sigma))}$ by the binomial theorem. Hence summing over $s$ cancels this entropy cost, losing only a polynomial factor. The binomial mean proof of Section 5 now gives sufficiency of (3) with **$q$ in place of $Q$ and the $50/K$ term omitted**, since $10^{-11}/(1+t)>10^6/K$. This derandomization concerns the outer matrix only. The inner matrices are computed separately once $S_0$ is fixed.

## 6. Hidden-coordinate paths

Exact columns are row number, $t,v,\lambda,\eta,q,p,g,w$. Rows 1,2 use Section 5C. Rows 3,4 use Section 3 with $q>Q$. Row 5 uses only its last three parameters.

```
1 3.2 0 0 0 3.309127 0.06 0.2646804325 0.3274449193
2 1.3 0 0 0 1.567286 0 0 0
3 0.2 2.56641075596 0.46519245549 0.21231101125 0.7049327 0 0 0
4 0.79 1.52991522323 0.44424126075 0.21845920204 1.1776857 0 0 0
5 0 0 0 0 0 0.03 0.163722459575 0.194391857834
```

Use the following two chains, in order from parent to child
$$ (1,2,3),\qquad (4). $$
After the last row $i$ of each chain take a single full-list piece priced at $1+t_i$. Recompute the following for each chain, going backwards. With $\psi$ the price of the next path put
$$ C_i=q_i-t_i,\qquad D_i=t_i+\frac{1+t_i+(1/2-g_i)\psi-q_i}{1-w_i},\qquad Z_i=(1-C_i)/D_i. $$
A row-$i$ split at deficit $0<e\le Z_i$ uses Section 4 with
$$ z=e/(1-w_i),\qquad a=1-e,\qquad b=C_i+D_i e, $$
where $a$ is on projection, $b$ opposite, and the next path is in local order opposite then projection. By substitution $b+t_i a$ equals the right side of (3) with $q_i$ for $Q$ and $50/K$ omitted. This suffices by Section 5C or by $(1-z)(q_i-Q)>50/K$.

To build a full path for the preceding row of slope $T$, orient projection towards the side of larger weight among $(1,T)$, first if tied. Write $u=\max(1,T),r=\min(1,T)$. Use $e_j=jZ_i/K$, full raw projection at zero, full raw opposite at $Z_i$ and fresh splits in between. In (4) price each piece by $1-e_j$ on projection and $C_i+D_i e_{j+1}$ opposite, in preceding-row order. These dominate both adjacent lists including endpoints. Its price for the recurrence is bounded by
$$ \psi=\max(u+r C_i,u(1-Z_i)+r)+4/K $$
by affineness and $rD_i Z_i/K\le1/K$.

All rows satisfy Section 4 with $w<1/2$. Active slopes have $0<t<4$. Section 3 rows have $0<v<4$, $0<\lambda,\eta<1/2$, $q-Q>10^{-12}$. For both chains $0<C_i<1$, $0<D_i<7$, $0<Z_i/(1-w_i)<0.49$. Write $B_i(e)=C_i+D_i e$. In particular
$$ C_1=0.109127,\quad D_1<5.737775,\quad Z_1>0.15,\qquad
 C_2=0.267286,\quad D_2<2.935181,\quad Z_2>0.24 . $$
Use the exact recurrences.

## 6A. A third line from direct optimization

For $0.04\le e\le0.10$ row 5 achieves projection rate $1-e$ and opposite rate
$$ B_5(e)=0.15606+4.478e $$
up to $10^7/K+o(1)$ on both sides. Use Section 4 with row 5, $z=e/(1-w)$, and as its hidden path use row 4 directly with projection in the second position. Write $h'=(1/2-g)z,\ N'=1-z$. The hidden-piece rates are bounded by a point $(u,v)$ on the segment from $(1,0.73347)$ to $(0.38769,1)$, plus $1/K$ per coordinate. Indeed $1-Z_4<0.73347,\ C_4<0.38769$. Interpolate by the fraction $1-j/K$ of the way along the segment for piece $j$.

For $\sigma=s/N$ write
$$ E=2.88539(\sigma-1/2)^2+1.92359(\sigma-1/2)^4,\qquad
 \delta=(e+h'v+10^{-10})/N'-E . $$
Take only the full second suffix list when $\delta\le0$, otherwise use depth 2 of Section 5B rounded down in $\delta$ to the grid, using full second if it rounds to zero. This fits since $V_2<3$ and $3(e+h'+10^{-10})<N'$. Use the minimization and conditional means of (4) as in Section 5C with $a=1-e,b=B_5(e)$ and the above piece bounds.

To verify, at both endpoints of the $e$ interval, both segment endpoints, and each depth-2 line $(c,D)$, test
$$ B_5(e)-z-h'u-N'c\sigma+N'E-D(\sigma)(e+h'v-N'E)>10^{-6}. $$
Clearing $1-0.3505865146819\sigma$ and using the Section 5C subdivision on $[0,1]$ succeeds in depth at most 8. Separate affineness extends this to both whole segments. Thus when depth 2 is used, after adding $z$ for all keys and subtracting $N'E$ for the binomial probability bound, the first rate is at most $b$ even including the $10^{-10}$ perturbation since $D<4$. The second rate is at most
$$ z+h'v+N'(1-\delta-E)=1-e-10^{-10} $$
before grid errors. If taking only full second for $\delta\le0$ this upper bound still holds. Rounding down costs at most $1/K$ on the second side and cannot increase the printed first rate. The list proxies, hidden interpolation error and rounding thus fit the stated tolerance, using Section 5's mean argument separately on each term of (4). As before, only the minimum is needed in the protocol.

## 6B. The root and its public layouts

At the root only take $m=l+7$, $A_*=0.7745827<\alpha$, $z=1-A_*<0.226$, $p=g=w=0$, $D=h_0$. Use Section 4 with the revised embedding below and replace its correction stage by Sections 6B–6D. In physical pivot coordinates let
$$ \mathcal G_a=\{p':T_a(p'+a)=0\}. $$
Every such word contains the ones of label $a$. The correction for physical word $p'+Ru$ has zero-tag word $p'\in\mathcal G_{a_*}$ and nonzero tag $u$. Its private class is determined by $|p'|$. Use this table in increasing order with columns $\theta,\rho,e_*,\nu,t,v,\lambda,\eta,q$.

```
0.1905726 0.2973322 0.0 0.1234018 0.174283 2.674832338 0.467464870 0.210795363 0.687397241
0.1939788 0.290279 0.0527175 0.102902 0.165863 2.713861149 0.468268244 0.210205157 0.681756096
0.1968228 0.2844719 0.054631 0.099854 0.163586 2.724756727 0.468491005 0.210036227 0.680239494
0.1994194 0.2792346 0.0562554 0.0971388 0.161645 2.734164913 0.468682809 0.209888905 0.678949739
0.2019823 0.2741249 0.0577596 0.0945167 0.159842 2.743005864 0.468862581 0.209749242 0.677754220
0.2047067 0.2687578 0.0592642 0.0917876 0.158032 2.751981847 0.469044627 0.209606236 0.676556538
0.2078327 0.2626804 0.0608853 0.0887249 0.156075 2.761802948 0.469243263 0.209448374 0.675264404
0.2117387 0.2552069 0.0627729 0.084994 0.153786 2.773447141 0.469478019 0.209259331 0.673756809
0.217153 0.2450652 0.0651729 0.0799848 0.15086 2.788585711 0.469781981 0.209010526 0.671835614
0.2257909 0.2293985 0.0685759 0.0723482 0.146679 2.810732143 0.470224075 0.208640411 0.669102132
0.2430017 0.2000035 0.0741888 0.0582772 0.139691 2.849185475 0.470984212 0.207980646 0.664564965
0.5 0.0 0.0860497 0 0.124486 2.939890183 0.472737778 0.206340303 0.654834478
```

Take the first row with $|p'|\le(1+\theta)d$, using the last row also for every larger weight. Call the first class light, the last heavy and all others middle. Each middle class with preceding cutoff $\theta_-$ has three layouts, one per consecutive third of the $2d$ coordinates, longer blocks first. Assign the word to the first block such that the weight outside it exceeds $2(1+\theta_-)d/3$. Summing the outside weights proves existence. The light class has a single unrestricted layout. Each of these 31 layouts will use a bucket of dimension $k=\lfloor\rho h\rfloor$ up to logarithmic loss. The heavy class uses ordinary slices.

**Common embedding.** Keep slab labels having at least $0.30d$ ones in every third. At least $2^{2d}/8$ remain for large lengths by Section 4 and Chebyshev on each third under uniform words. For a bucket layout put
$$ S_a=\{p'\in\mathcal G_a: |p'|\le(1+\theta)d\},\qquad
 B=\sum_{j=0}^{\lfloor\theta d\rfloor+\tau}\binom{d+\tau}j . $$
The forced ones give $|S_a|\le B$. Since $\rho<1-H(\theta)$ we have $B2^k\le2^D$ eventually, by the ball estimate and $D,h=d+o(d)$. In each layout construct a $k$-dimensional physical subspace $V$ supported inside its chosen third in a middle layout, unrestricted in the light layout. Require $T_a$ injective on each $V$ for surviving labels. Choose columns successively maximizing label survival. On the allowed coordinates $T_a$ has rank at least $0.30d$ in a middle layout since it checks each one position. In the light layout it has rank $h$. If that lower bound is $w'$, a uniform next column loses at most fraction $2^{j-w'}$ in mean after $j$ independent images. Since $\rho<0.30$, summing over columns and layouts leaves at least $2^{2d}/16$ labels eventually.

Choose the $h$ columns of a common $R$. In each layout, for every remaining label and every $x$ on $2d$ bits, maintain the count $L(x)$ of members of $S_a$ in $x+V+\operatorname{im} R_j$ after $j$ columns, counting all representations by the $V$ basis and the $j$ columns. Initially $L\le1$ by injectivity. Define
$$ P(l)=\sum_{i=0}^{2d+1}\binom li 1024^{-i},\qquad Z_*=\mathbb E_x[P(L(x))-1]. $$
Initially $Z_*\le2^{-h}/1024$ by $B2^k\le2^D$. A new column $v'$ gives counts $L(x)+L(x+v')$. Binomial convolution gives $P(l+l')\le P(l)P(l')$. Under uniform $v'$, independence of $x,x+v'$ gives $\mathbb E_{v'} Z_*'\le(1+Z_*)^2-1$. Concavity of $s/(1+s)$ bounds the mean new fraction by $1-(1+Z_*)^{-2}\le 2Z_* /(1+Z_*)$.

Let $F_j$ average over the fixed label list the sum of those fractions for the 31 layouts. Let $s_j$ be the fraction of labels for which $T_a R_j$ has rank $j$. For a uniform next column $\mathbb E s_{j+1}=(1-2^{j-h})s_j$. Hence one can greedily maximize
$$ s_j\prod_{i=j}^{h-1}(1-2^{i-h}) - 2^{h-j+1} F_j $$
at each new step without decreasing it, starting at least $1/4-62/1024$. In comparisons round each fraction in $F_j$ upwards to a multiple of $2^{-2h-16}$, losing at most $31\cdot2^{h-j+1}2^{-2h-16}$ at step $j$. The true final value exceeds $1/8$. Thus at least a fraction $1/8$ have $T_aR$ invertible and $Z_*<1$ in all layouts, since each violation of the latter costs at least $1/2$ before the factor two. For each of these labels $P(L(x))\le2^{2d+1}$ everywhere. Its degree-$(2d+1)$ term and $\binom li\ge(l/i)^i$ for $l\ge i$ give $L(x)\le2048(2d+1)$.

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

Orient hidden paths with projection on side 1 throughout this section. The ordinary path uses row 1 from zero to $Z_1$. Use it for every difference and the light top. For a middle top start from a raw first endpoint, then take row 5 from $e_*$ through $0.1$, then row 2 from $0.1$ through $Z_2$, retaining both splits at the junction. For heavy corrections use Section 4 in the original basis with one slot for every $q_0$ and every nonzero $u$. Privately zero out coefficients except for heavy words. Use the raw first endpoint then row 2 from $e_*$ through $Z_2$. In each path take $K$ equal subdivisions per segment with independent splits, using only full raw second at the final endpoint. Subtract all real corrections as in Section 4. Each occurs exactly once.

For the initial raw first endpoint of a middle top restrict the $v=0$ list at position $q$ to hidden words $z'$ with
$$ |Z'q'_0(q)+R(z'+u)|>(1+\theta_-)d . $$
At every nonzero $v$ instead require only that this word have weight outside the chosen third greater than $2(1+\theta_-)d/3$. The latter test is independent of the bucket position since the last columns of $Z'$ are supported inside that third. Thus every selected term contains $z_*$, even at shifted positions. Make the whole-weight restriction also for the heavy initial endpoint in its own coordinates. These are public filters applied only to the raw part of the first difference. For real slots that difference still equals the second component of the next split in the required sum. Unselected terms and dummy slots use zero coefficients even if the target is absent. Thus the restrictions preserve correctness and privacy.

For all rows except light,
$$ 0<e_*<2-2H((1+\theta_-)/2). $$
For each fixed $u$ the map $(q'_0,z')\mapsto Z'q'_0+R(z'+u)$ is bijective. Therefore the whole-weight list summed over buckets costs at most $2^{D+(1-e_*)h+o(h)}$ by the binomial tail on the $2d$ bits. The outside-weight test likewise has at most $2^{D+(1-2e_*/3)h+o(h)}$ passing pairs, using the tail on $4d/3+O(1)$ bits. In each bucket its count is constant across positions. For nonzero $v$ in the top piece multiply that bound by at most
$$ W_r/2^k\le2^{-(0.415037\rho-\nu)h+o(h)}. $$
This pays the remaining $e_*/3$ since $0<\nu<0.415037\rho-e_*/3$ in all bucket classes. Slot repetitions are polynomial. No per-bucket tail estimate is needed.

**Effective rates.** Factor out $2^D$ for all positions at each fixed $u$. A rate pair prices the first and second lists in that order. For each hidden segment of row $i$ use the pairs
$$ (a,b)=(1-e,B_i(e)) $$
at the left subdivision points. Price the initial restricted difference by the pair at $e_*$ and at the junction take the larger second rate. Add $2\cdot10^7/K$ to both coordinates to pay for adjacent lists and Section 6A. For heavy use these rates unchanged. For bucket pieces adjust by
$$
 \text{top}:\ (a,b-\nu),\qquad
 \text{difference }j:\ (a-0.415037\rho+j/h,\ b-j/h).
$$
These are upper rates in units of $h$, before suffix factors, by the two list lengths of Section 6C, the raw bounds just proved and $k=\rho h+o(h)$. The extra factor from $j-1$ is constant. When $h=0$ use the public fallback. Signed adjustments refer to aggregate lengths, with the factor $2^D$ retained.

For the top or heavy pieces take the folded parameters from their root row. For all differences take the light parameters. In (4) use the adjusted rates and $a=b=A_*$ as budgets. They apply to each group summed over buckets and slots, since at a given degree the first suffix count is uniform and the second uses a uniform upper bound. Thus $2^D$ times the sum of these minima times $2^{o(m)}$ bounds normalized lengths over the entire tag. For differences the adjusted weighted sum increases with $j$ since $t<1$, so for an upper bound substitute $j/h=\nu$.

Here are exact final checks. For each root row $0<t<1$, $0<v<4$, $0<\lambda,\eta<1/2$, $q-Q>10^{-12}$. For every bucket row $0<\rho<1-H(\theta)$, $\rho<0.30$. Middle $e_*$ are in $(0.04,0.1)$ and the heavy $e_*<Z_2$. For each applicable segment test its two endpoints including both junction values. Form its adjusted pair $(a',b')$ as above before the $2\cdot10^7/K$ additions, using $\nu$ for $j/h$ on differences. For every test, with $\psi=a'+tb'+10^8/K$,
$$ (1+t)A_*-z(1+t+\psi/2)-(1-z)q>10^{-7}. \tag{8} $$
These rational comparisons extend through each segment by affineness. Thus Section 5's expectation bound applies termwise. Fix a single $G$ minimizing conditional means of the sum for all parts as in that section. There are polynomially many terms in $m$. Each has the required slack including the $50/K$ allowance, and the projection fits since $1-z=A_*$. This proves both list bounds $2^{A_*m+o(m)}$.

Use exact rational recurrences and closed interval arithmetic for all transcendental tests including Section 5B. Round endpoints outward to $10^{-30}$ after each log or exponential, using increasing endpoint evaluation. For $\ln x$, $1\le x\le2$, set $f=(x-1)/(x+1)$ and use $2\sum_{j=0}^{59}f^{2j+1}/(2j+1)$ with upper error $2f^{121}/(121(1-f^2))$ by geometric expansion. For base two normalize by powers of two then divide the natural log of the mantissa by the interval for $\ln2$. For $2^x$ use reciprocation for negative arguments, otherwise evaluate the exponential series at endpoints $v'$ of $x\ln2$ through degree 100 with upper error $2(v')^{101}/101!$ since $v'\le8$. Check $g,w$ against lower and upper entropy endpoints respectively and $q$ against upper $Q$, using upper $\log M_1$ and lower $\log M_0$ in $B$.

## 7. Bit costs

Depth, grids, masks, permutations and number of layout and split types are fixed constants. Positive split fractions are fixed independently of length. Bounded exceptions and all subexponential factors are therefore uniform. All indexing, counters, elimination, copying, arithmetic and transient reads and writes are charged at polynomial bit cost per item as above. All sizes are $2^{O(m)}$, so addresses need $O(m+1)$ bits. The client generates public data afresh, with no advice.

Inductively an entire child dictionary per side has $O(2^h)$ entries, each suffix dictionary $O(2^N)$, hence all products have $O(2^{h_0+h+N})=O(2^l)$ entries, including constant paths. Projection and raw tables also fit. Store only values in concatenated product order with at most logarithmic length metadata. Sizes and offsets follow by sums and products of dimensions and public fallback tests. Both servers together use linear bits.

For setup, Walsh transforms use pairwise sums and differences along successive bits by factoring the character. Invert after zeroing outside a bucket to make bucket tables. Along each slice first apply child preprocessing on hidden fibers at fixed suffix, then suffix preprocessing for each resulting row by linearity. Total child input size per node is $O(2^m)$. All other transforms, permutations, slab restrictions and packing take $2^m\operatorname{poly}(m)$ bit operations. Only the client needs inner test matrices. At root also index by layout, and along the bucket position use raw values on side 1 and a Walsh transform on side 2. Each layout over its $2^{D-k}$ buckets costs $O(2^{D-k}2^{k+h+N})$ entries. All prefix lengths and all slots share the same dictionaries, with only a constant family of hidden paths and suffix tables. The basis changes and extra transforms cost $2^m\operatorname{poly}(m)$. Root layout generation costs $2^{6d+o(m)}$, including Section 6C since $r\le d$ eventually. Even including outer parameter generation each node additionally costs at most
$$ 2^{4d+o(m)}+2^{2h}\operatorname{poly}(m)+2^{3\lceil N/16\rceil}\operatorname{poly}(m) $$
by Sections 3–5, within $O(2^m\operatorname{poly}(m))$ since $z<0.49$, $h\le d+o(m)$. Fixed depth gives the declared $O(n^2)$.

A crude client bound per path or split on $l$ bits is $2^{4l+o(l)}$. Allow $2^{3N+o(N)}$ per Section 5A suffix including Section 5B matrices, parity search even trying $2^N$ candidates against $2^N$ subsets, and covering maps on $O(N^{1/4})$ bits. Per layout enumerate first words and tags in $2^{2l_1}$ iterations, second words and guesses in $2^{2l_2}$ per branch ($l_2=0$ when absent), grouping by mergesort. Allow $2^{n_*}$ terminal tags with $2^{n_*}$ entries each. Padded slots per physical slice and class are at most $2^{l_1+l_2}$ since free tag lengths fit the pivots. Even scanning a full table per projection or flat slot fits the allowance, including seeds and coefficients at $2^{o(N)}$ overhead per item.

There are at most $2^{2d}$ keys, each generating a child at cost $2^{4h+o(h)}$ by induction. Section 3 suffix lists have length at most $2^{2N+o(m)}$ by direct counting and polynomial delay after setup. Generate each suffix once per key and piece. Child piece counts are at most $2^{h+o(h)}$ since their exponents are at most one. Even with products the suffix cost over keys is at most $2^{2d+h+3N+o(m)}$. Both $2d+4h$ and $2d+h+3N$ are at most $4m+o(m)$. Projection costs $2^{N+2dw+o(m)}$. This proves the crude induction.

At root the public setup for the client costs at most $2^{\max(3z,3/16)m+o(m)}$. Keys including all slots and prefixes number $2^{2d+o(m)}$, so child generation costs at most $2^{3zm+o(m)}$ with $3z<0.68$. Even enumerating all bucket pairs and all $2^h$ raw hidden words to apply public filters fits this allowance. Here only Section 3 is used for suffixes. On side 1, for each bucket pair and hidden entry enumerate its first suffix list directly. On side 2 for each hidden entry enumerate the exceptional suffix frequencies, then the bucket Walsh rows at each frequency. Every such solution set is nonempty by full rank. Skip empty hidden lists. The overhead per pair and hidden entry even for empty suffix lists fits the child allowance. All other generation, bookkeeping, message processing and dot products cost $2^{o(m)}$ per address including projection, so client work is at most $2^{A_*m+o(m)}$.

Each header, address and reply entry costs $O(m+1)$ bits. Servers make two bit probes per field value including repetitions plus at most polynomial length overhead, with polynomial bit work per entry for parsing, addressing, memory access and reply generation. Thus combined $T,C,U$ are each at most $2^{A_*m+o(m)}$ in every execution. Since $m=\lceil\log n\rceil+7$ at root and $A_*<\alpha$, the strict gap absorbs all subexponential factors. The declared envelopes have indices $\alpha,1,\alpha,2,\alpha,\alpha$ in order $T,S,C,P,U,L$.

