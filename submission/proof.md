# Two-server PIR via simultaneous affine list bounds and adaptive pivots

## 1. Result

Put $\alpha=0.7756775$ exactly. We give a uniform single-round stateless-client protocol for any static $n$-bit database, $n\ge2$, and any index. Correctness is perfect and each noncolluding server's complete view is perfectly private. Joint worst-case bounds are
$$ T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2). $$
Constants are enormous. We make no constant-probe claim.

Beyond local Hamming balls as in the finite-difference method of Henzinger and Ragavan we use affine projections and Walsh corrections. We build on DepirCheaper #28,37,39,41, the telescoping path of #51 and our nested projections with grouped guesses in #52 (zero-based public ordering). The new step in Section 5B controls *every* translate of a binary image and simultaneously its nonzero-tag frequencies. This allows adapting the length and location of another pivot privately. We include all proofs.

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

**Matrix lemma.** Use $m\le N$ tested rows, $r$ free and $i$ fixed tag coordinates. There is a deterministic binary matrix for which, for every zero count $d$:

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

At level $i=1,2$ take $t=t_i,q=q_i$ from Section 6 and
$$
 F(\sigma)=q-t-10^{-11}+(1+t)\big[2.88539(\sigma-1/2)^2+1.92359(\sigma-1/2)^4\big].
$$
We claim for **every** $0\le\delta\le1$ the following pair of suffix rates is achievable up to $10^6/K+o(1)$:
$$ F(\sigma)+t\delta,\qquad 1-\delta . \tag{7} $$
Here are all polynomial comparisons certifying this. At level 1 use low depth 2 and high depth 3 on $I=[0.43,0.60]$. At level 2 use low depth 1 and high depth 2 on $I=[0.40,0.68]$. Outside $I$ use just the low depth. For a low line $(c_A,D_A)$ and high line $(c_B,D_B)$ of Section 5B:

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

## 6. Certificate

Set $A_*=0.7756774995<\alpha$. Exact columns are level, $t,v,\lambda,\eta,q,p,g,w$. Use Section 3 on rows 0,3,4 with $q>Q$ and Section 5C on rows 1,2 with zero columns unused.

```
0 0.16216746652 2.7316214167576 0.4686310058636 0.2099288660922 0.67929661944 0 0 0
1 3.51153705227 0 0 0 3.60447727098 0.06604526302 0.2815718565153 0.3509889412317
2 1.68149768469 0 0 0 1.90582441808 0.00541763727 0.0431404892285 0.0485794140576
3 0.50749271522 1.8482343513201 0.4498211410551 0.2178679947427 0.93925706765 0 0 0
4 0.59272282612 1.734082477206 0.4476340079934 0.2181558158155 1.00955372324 0.005611059 0.0443951518628 0.0500290500324
```

Level 5 uses the single piece with full lists, $\psi_5=1+t_4$. For $i=4,\ldots,1$ put
$$ C_i=q_i-t_i,\quad D_i=t_i+\frac{1+t_i+(1/2-g_i)\psi_{i+1}-q_i}{1-w_i},\quad Z_i=(1-C_i)/D_i. $$
With $u=\max(1,t_{i-1})$, $r=\min(1,t_{i-1})$ set
$$ \psi_i=\max(u+r C_i,u(1-Z_i)+r)+4/K . $$
Take a path with projection side in the parent position of weight $u$ (first if tied), starting full on projection and ending full on the other side. Put $\delta_j=jZ_i/K$. At $0<j<K$ take Section 4 with
$$ z=\delta_j/(1-w_i),\quad a=1-\delta_j,\quad b=C_i+D_i\delta_j, $$
using level $i+1$ on its hidden coordinate in local order first side then projection. By substitution $b+t_i a$ equals the right side of (3) with $q_i$ for $Q$ and $50/K$ omitted. This suffices by Section 5C or by $(1-z)(q_i-Q)>50/K$. For piece $j$ use $1-\delta_j$ on projection and $C_i+D_i\delta_{j+1}$ on the other side as the rational inputs to (4) in parent order. They bound both adjacent lists including endpoints since $C_i+D_i Z_i=1$. The weighted sum is at most $\psi_i$ by affineness and $rD_i Z_i/K\le1/K$.

The root is a single split with row 0 using level 1, $a=b=A_*$ and $z=(1-A_*)/(1-w_0)$. Here are reproducible checks. All outer rows satisfy Section 4 with $w<1/2$, $0<t<4$. Section 3 rows have $0<v<4$, $0<\lambda,\eta<1/2$, $q-Q>10^{-12}$. At levels 1 through 4, $0<C_i<1$, $0<D_i<7$, $0<Z_i/(1-w_i)<0.49$. The $\psi_i$ in increasing order are within $10^{-9}$ of $1.0150718798,3.7358637857,2.1132620371,1.2115386438$. At root $0<z<0.225$ and
$$ (1+t_0)A_*-z(1+t_0+(1/2-g_0)\psi_1)-(1-z)q_0>10^{-13}. $$
Thus (3) holds and the root lengths are at most $2^{A_*m+o(m)}$.

Use exact rational recurrences and closed interval arithmetic for all transcendental tests including Section 5B. Round endpoints outward to $10^{-30}$ after each log or exponential, using increasing endpoint evaluation. For $\ln x$, $1\le x\le2$, set $f=(x-1)/(x+1)$ and use $2\sum_{j=0}^{59}f^{2j+1}/(2j+1)$ with upper error $2f^{121}/(121(1-f^2))$ by geometric expansion. For base two normalize by powers of two then divide the natural log of the mantissa by the interval for $\ln2$. For $2^x$ use reciprocation for negative arguments, otherwise evaluate the exponential series at endpoints $v'$ of $x\ln2$ through degree 100 with upper error $2(v')^{101}/101!$ since $v'\le8$. Check $g,w$ against lower and upper entropy endpoints respectively and $q$ against upper $Q$, using upper $\log M_1$ and lower $\log M_0$ in $B$.

## 7. Bit costs

Depth, grids, masks, permutations and number of layout and split types are fixed constants. Positive split fractions are fixed independently of length. Bounded exceptions and all subexponential factors are therefore uniform. All indexing, counters, elimination, copying, arithmetic and transient reads and writes are charged at polynomial bit cost per item as above. All sizes are $2^{O(m)}$, so addresses need $O(m+1)$ bits. The client generates public data afresh, with no advice.

Inductively an entire child dictionary per side has $O(2^h)$ entries, each suffix dictionary $O(2^N)$, hence all products have $O(2^{h_0+h+N})=O(2^l)$ entries, including constant paths. Projection and raw tables also fit. Store only values in concatenated product order with at most logarithmic length metadata. Sizes and offsets follow by sums and products of dimensions and public fallback tests. Both servers together use linear bits.

For setup, Walsh transforms use pairwise sums and differences along successive bits by factoring the character. Invert after zeroing outside a bucket to make bucket tables. Along each slice first apply child preprocessing on hidden fibers at fixed suffix, then suffix preprocessing for each resulting row by linearity. Total child input size per node is $O(2^m)$. All other transforms, permutations, slab restrictions and packing take $2^m\operatorname{poly}(m)$ bit operations. Only the client needs inner test matrices. Even including outer parameter generation each node additionally costs at most
$$ 2^{4d+o(m)}+2^{2h}\operatorname{poly}(m)+2^{3\lceil N/16\rceil}\operatorname{poly}(m) $$
by Sections 3–5, within $O(2^m\operatorname{poly}(m))$ since $z<0.49$, $h\le d+o(m)$. Fixed depth gives the declared $O(n^2)$.

A crude client bound per path or split on $l$ bits is $2^{4l+o(l)}$. Allow $2^{3N+o(N)}$ per Section 5A suffix including Section 5B matrices, parity search even trying $2^N$ candidates against $2^N$ subsets, and covering maps on $O(N^{1/4})$ bits. Per layout enumerate first words and tags in $2^{2l_1}$ iterations, second words and guesses in $2^{2l_2}$ per branch ($l_2=0$ when absent), grouping by mergesort. Allow $2^{n_*}$ terminal tags with $2^{n_*}$ entries each. Padded slots per physical slice and class are at most $2^{l_1+l_2}$ since free tag lengths fit the pivots. Even scanning a full table per projection or flat slot fits the allowance, including seeds and coefficients at $2^{o(N)}$ overhead per item.

There are at most $2^{2d}$ keys, each generating a child at cost $2^{4h+o(h)}$ by induction. Section 3 suffix lists have length at most $2^{2N+o(m)}$ by direct counting and polynomial delay after setup. Generate each suffix once per key and piece. Child piece counts are at most $2^{h+o(h)}$ since their exponents are at most one. Even with products the suffix cost over keys is at most $2^{2d+h+3N+o(m)}$. Both $2d+4h$ and $2d+h+3N$ are at most $4m+o(m)$. Projection costs $2^{N+2dw+o(m)}$. This proves the crude induction.

At root setup for the client costs at most $2^{\max(2z,z,3/16)m+o(m)}$ and child generation at most $2^{3zm+o(m)}$ with $3z<0.675$. Here only Section 3 is used. Loop over each hidden entry and enumerate its suffix list directly, skipping enumeration for empty hidden lists. The polynomial additive overhead per hidden entry even for empty suffix lists fits the child allowance. All other generation, bookkeeping, message processing and dot products cost $2^{o(m)}$ per actual address including projection, so client work is at most $2^{A_*m+o(m)}$.

Each header, address and reply entry costs $O(m+1)$ bits. Servers make two bit probes per field value including repetitions plus at most polynomial length overhead, with polynomial bit work per entry for parsing, addressing, memory access and reply generation. Thus combined $T,C,U$ are each at most $2^{A_*m+o(m)}$ in every execution. Since $m=\lceil\log n\rceil+5$ at root and $A_*<\alpha$, the strict gap absorbs all subexponential factors. The declared envelopes have indices $\alpha,1,\alpha,2,\alpha,\alpha$ in order $T,S,C,P,U,L$.

