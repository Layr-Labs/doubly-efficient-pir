# Nested PIR projections with shared terminal Walsh lists

## 1. Statement and idea

Put $\alpha=0.775734972$ exactly. For each integer $n\ge2$ the following uniform protocol retrieves any requested bit of any static $n$-bit database, with probability one and perfect information-theoretic privacy of the complete view of either of two noncolluding servers. It is single-round with a stateless client. Joint worst-case bounds are
$$
 U,T,C,L=O(n^\alpha)\quad\text{(each)},\qquad S=O(n),\qquad P=O(n^2).
$$
Combined storage is also $O(n)$. There is no constant probe claim. This is an asymptotic construction with very large fixed constants.

The pivot, Walsh and interpolation methods build on DepirCheaper #28, #37, #39 and #41 (public submission order starting at zero). We retain the telescope of #51, which differences adjacent private reads and pairs their two representations with independent choices of suffix split. Unlike using only local Hamming balls as in the finite-difference approach of Henzinger and Ragavan, this permits zero-tag projections and separate frequency corrections. The new contribution over #51 is a nested suffix protocol with masked slabs, guessed selectors, shared terminal reads and variable dimensions under worst-case privacy padding. Sections 5A-5C give this improvement. All arguments needed here are included.

Use binary strings with XOR, binary matrices over $\mathbb F_2$, but table entries, row functionals and their linear combinations over $\mathbb F_3$ (two bits per element). Logarithms are base two. All choices of order, ties and completions use lexicographic order, or the first available independent vector in the specified order. All random bits mentioned are fresh independent fair bits except where explicit dependencies are given.

## 2. Linear reads, paths and tensors

On an $l$-bit domain, the input is a vector $f$ of $2^l$ field elements. Write $e_z$ for the row evaluating $f$ at $z$. A dictionary is a fixed ordered collection of rows. Preprocessing stores their values. A split for $e_z$ generates two local lists of row addresses with
$$e_z=A+B,$$
where $A$ is a combination of the first list and $B$ of the second, for every outcome of the coins. The client computes all coefficients and never sends them. Each local list, including its length, order and repetitions, must have a law independent of $z$. We describe local seeds from which the respective lists are deterministic, but the client will send just the lists. A list exponent $a$ means length at most $2^{al+o(l)}$ uniformly in target and coins. Lists are concatenated for addition or subtraction, retaining repetitions. The input, including a zero extension or fixed rearrangement of it, need not have independent entries.

A path consists of splits $A_j+B_j=e_z$, $0\le j\le K$, generated independently given $z$. Start with $(e_z,0)$ and end with $(0,e_z)$ by listing every input entry on the appropriate side, using the desired unit coefficient vector privately. For $0\le j<K$ set
$$
 H_j=A_j-A_{j+1}=B_{j+1}-B_j,\qquad \sum_j H_j=e_z.
$$
Thus the same row $H_j$ is available from either side. Each side uses only its two adjacent lists, without any information about the opposite side. All these lists jointly on one side have target-independent law by independence and local postprocessing. Zero sides may use empty lists. One may interchange the roles of the sides. We will also use a single piece $e_z$ with full lists on both sides.

Suppose a second desired evaluation row is $E$, and for each piece we have an identity $E=P_j+F_j$ on this second domain. Use the first representation of $H_j$ with $P_j$ and the second with $F_j$. Then
$$
 e_z\otimes E=\sum_j\big((A_j-A_{j+1})\otimes P_j+
                      (B_{j+1}-B_j)\otimes F_j\big).
$$
If the side assignments are interchanged, interchange the representations here too. Each product uses the Cartesian product of the two relevant local lists and the product of their coefficients. One reads a single stored field element per pair, the value of the tensor row on the two-dimensional input. This is an identity of linear functionals on **arbitrary** inputs, with no multiplication of returned values from different servers. For list exponents $(a_j,b_j)$ in first, second order, the quantity needed from the pieces will be a bound $\psi$ on $\max_j(a_j+t b_j)$ at a prescribed $t>0$.

## 3. A folded suffix split

The following identity only needs local availability of two masks. Privacy of their use is proved in Section 4. On $N$ suffix bits the first side knows $x$, the second knows $Y$ supported on a public subset $S_0$ of size $s$, and we want $e_{x+Y}$. Public parameters are rationals $0<\lambda,\eta<1/2$, a positive fixed integer $K$, and a degree $j\in\{-1,0,\ldots,N\}$. The dictionaries below are independent of $S_0,x,Y,j$.

**Cover.** In the increasing order of $S_0$ take 16 consecutive blocks as equal as possible, allowing empty blocks, longer blocks first. On a block of length $b$ greedily choose centers of radius $\lfloor\lambda b\rfloor$ balls covering the most still uncovered words until all are covered. Use the Cartesian product $\mathcal C_s$ of these covers, extending by zeros. Its radius is at most $\lambda s$ and
$$|\mathcal C_s|\le\operatorname{poly}(N+1)2^{(1-H(\lambda))s},\qquad
 H(p)=-p\log p-(1-p)\log(1-p).$$
Indeed, a ball of volume $V_b$ covers at least a $V_b/2^b$ fraction of any remaining set for some center, by averaging. This takes at most $O((b+1)2^b/V_b)$ steps by geometric decay. For $k=\lfloor\lambda b\rfloor$ the term $k$ is a mode of the binomial distribution of parameter $k/b$ (by ratios), so $\binom bk\ge 2^{bH(k/b)}/(b+1)$. The entropy exponent differs from $bH(\lambda)$ by a bounded amount for fixed $\lambda$, by bounded derivative nearby, with small lengths handled by a constant. Empty blocks use the singleton cover. All needed block covers can be computed in $2^{3\lceil N/16\rceil}\operatorname{poly}(N+1)$ bit operations by trying every center against every word at every step. The second side chooses the first covering center in each block for $Y$, giving $Y=c+D$ with $a=|D|\le\lambda s$. These choices can be tabulated during the same computation.

**Dictionaries.** Write $\chi_\beta(w)=(-1)^{\beta\cdot w}$ and use $\chi_\beta$ also for the row indexed by $\beta$. The second dictionary consists of all such rows. Group frequencies by weight in consecutive buckets of width $\max(1,\lceil N/K\rceil)$ starting at zero. There are at most $K+1$ buckets. For each bucket $I$ and each $w$ store on the first side the row value for
$$
 T_I(w)=2^{-N}\sum_{\beta\in I}\chi_\beta(w)\chi_\beta .
$$
Here and below negative powers of 2 in a field identity are taken in the field. The sum over buckets is $e_w$, since summing characters factors into one-bit sums.

**Lists and reconstruction.** At $j=-1$ take no first list and the full second list with the ordinary inverse coefficients for $x+Y$. Otherwise the first list contains, for every bucket, every $c'\in\mathcal C_s$, and every $e$ supported in $S_0$ of weight at most $j$, the address for $T_I(x+c'+e)$. On a bucket starting at weight $w_0$ use
$$
 \mu=a/2+\eta(w_0-N/2),\qquad b_0=\lfloor\mu-j/2\rfloor,\qquad
 p(k)=(-1)^{b_0}\sum_{r=0}^j(-2)^r\binom{k-b_0}r .
$$
For $j=N$ override $b_0=0$. Binomial coefficients are integer generalized binomials reduced afterwards, including $\binom{-d}i=(-1)^i\binom{d+i-1}i$ for $d>0$. For $k=|\beta\cap D|$ in $[b_0,b_0+j]$, $p(k)=(-1)^k$ by the binomial theorem. Identify sets with masks. The identities
$$
 \binom{k-b_0}r=\sum_{i=0}^r\binom{-b_0}{r-i}\binom ki,\qquad
 \binom ki=2^{-i}\sum_{\substack{e\subseteq D\\ |e|\le i}}
  (-1)^{|e|}\binom{a-|e|}{i-|e|}\chi_\beta(e)
$$
follow by multiplying formal series for $(1+X)^{k-b_0}$ and by expanding products of $\beta_u=(1-\chi_\beta(e_u^{\rm bit}))/2$ on $i$ positions of $D$, where $e_u^{\rm bit}$ flips bit $u$. This yields coefficients of $p$ in characters on subsets of $D$ in polynomial time per subset, independent of $\beta$ within a bucket. Use them on the first list at $c'=c$, with other coefficients zero. This supplies the inverse sum with multiplier $\chi_\beta(x+c)p(k)$. On the second side list all $\beta$ outside the indicated interval for their bucket's $k$, using coefficient
$$2^{-N}\chi_\beta(x+c)\big((-1)^k-p(k)\big).$$
The sum now evaluates at $x+c+D$ exactly, even at interval endpoints and at $j=N$ where there are no exceptions. The second list uses only $Y$ and public parameters. Its generation loops over weight and intersection size, then the two fixed-size subsets inside and outside $D$. Feasibility is checked before enumerating, and successive subsets use ordinary lexicographic successors with polynomial delay. The first list likewise uses polynomial time per entry after cover preparation. In either case allow a polynomial additive cost even for empty lists.

**Counting.** For $t,v>0$ put
$$
 y=2^v,\quad X=y^{-t},\quad
 M_0=y^\eta+y^{-\eta},\quad M_1=y^{1-\eta}+y^{-(1-\eta)},\quad
 V=1-H(\lambda)+\log(1+X),\quad B=\lambda\log(M_1/M_0).
$$
For each degree, let $R_s(j)$ count the first list, and $F_s(j)$ be the maximum size of the second list over $0\le a\le\lfloor\lambda s\rfloor$. Up to factors polynomial in $N+1$ they satisfy
$$
 R_s(j)\le 2^{sV+tvj},\qquad
 F_s(j)\le 2^{N\log M_0+sB-vj+2vN/K}.
 \tag{1}
$$
Indeed the ball sum is at most $(1+X)^s X^{-j}$ for $j\ge0$. At an exceptional frequency,
$$
 |2k-a-\eta(2|\beta|-N)|\ge j-2-2N/K,
$$
by the interval definition and $0\le|\beta|-w_0\le N/K$. Summing $y$ raised to either sign of the statistic inside the absolute value over all frequencies gives $M_1^a M_0^{N-a}$ by factoring over bits. Sum the two signs and divide by $y^{j-2-2N/K}$, using $M_1\ge M_0\ge2$. The endpoint list conventions satisfy (1) as well.

## 4. A weighted pivot split

Here is a split on $l$ bits with prescribed exponents $b$ on side 1 (the ball side) and $a$ on side 2 (the projection side). Set
$$
 m=l+5,\quad d=\lfloor zm/2\rfloor,\quad N=m-2d,\qquad 0<z<0.49 .
$$
Binary coordinates are a pivot of length $2d$ and a suffix of length $N$. A parameter $p$ is either zero, with $g=w=0$, or satisfies
$$0<p<1/4,\qquad 0<g<H(2p)/2,\qquad H(p)<w<1.$$
We will reduce the hidden dimension by about $2dg$ bits at the cost of at most $2^{2dw}$ frequency shifts per suffix frequency. This trade is used inside the recursion.

### 4.1 A small covering map

For $p>0$ and length $b'$ there is a full-row-rank binary linear map taking the ball of radius $\lfloor 2pb'\rfloor$ onto all strings of length at least $b'H(2p)-O(\log(b'+2))$ (i.e., its output dimension has this lower bound). Here is a proof. Write $M$ for the ball size, $r'=\lfloor\log M\rfloor$. Under a uniformly random binary $r'$-row matrix the expected number of ordered colliding pairs is at most $M+M^2/2^{r'}$ since every nonzero difference maps uniformly. Some image has size at least $M^2/(M+M^2/2^{r'})\ge 2^{r'-1}$ by Cauchy-Schwarz. For a set of uncovered fraction $f$, adjoining a translate of the covered set can reduce the uncovered fraction to at most $f^2$ by averaging the intersection of two uncovered sets. After $\lceil\log(r'+1)\rceil$ such steps the uncovered cardinality is below one. This enlarges the original image by adding the span of the translating vectors, so quotienting out that span makes the original ball surject. The binomial mode estimate of Section 3 gives the dimension bound. No randomness is required to find the map. Try all binary matrices up to $b'$ rows in decreasing row count, testing the image explicitly, in $2^{O((b')^2)}$ times a polynomial. Record the first preimage in the ball of each output.

### 4.2 Selectors and weights

Let $\tau=\lceil\sqrt d\rceil$, $r=(\tau+1)\lceil\log(2d+1)\rceil$ and
$$
 h=d-\lfloor 2dg\rfloor+r,\qquad h_0=2d-h .
$$
Candidate pivot labels $a_*$ have weight in $[d-\tau,d]$. We construct for each such label a binary rank-$h$ matrix $T_{a_*}$ with $2d$ columns and a multiplier $W_{a_*}(q)$ over the ternary field. Among candidate labels $q$ we require
$$
 T_{a_*}(q+a_*)=0 \quad\Longrightarrow\quad
 W_{a_*}(q)=[q=a_*]. \tag{2}
$$

For $p>0$ group the one positions of $a_*$ in order into complete blocks of length $b'=\max(1,\lfloor d^{1/4}\rfloor)$ and a remainder. On each complete block constrain the difference $q+a_*$ to belong to the image of the transpose of the map from Section 4.1. Use linear equations obtained by elimination. Force zero difference on the remaining one positions. The sum of the map output dimensions over complete blocks is at least $\lfloor2dg\rfloor$ for all sufficiently large $d$, uniformly over the slab of weights, by the strict inequality on $g$. If $p=0$ simply force zero difference on all one positions.

For a map $J$ with $k$ rows on a complete block let $\omega_z$ be the recorded preimage of $z\in\mathbb F_2^k$. Use as block multiplier on difference $v'$ the field value
$$ 2^{-k}\sum_{z\in\mathbb F_2^k}\chi_{\omega_z}(v'). $$
For $v'=J^\top u'$ this is $[u'=0]$ by character orthogonality. Take $W_{a_*}$ to be the product of the block multipliers, with empty product one. Thus on the kernel of the equations it tests that no one position was lost. Its expansion in characters of $q$ is supported on the **fixed** ball
$$ \mathcal U=\{\omega\in\mathbb F_2^{2d}:|\omega|\le\lfloor 2dp\rfloor\},\qquad
 |\mathcal U|\le 2^{2dw} .$$
Indeed the sum of block radii is at most $2p|a_*|$. The ball estimate follows by the binomial bound with $X=p/(1-p)$, or directly for $p=0$. Given $\omega$, check that it is zero off the blocks and that each block equals the recorded representative of its image. If so the coefficient is $\chi_\omega(a_*)$ times the product of the normalizations, otherwise zero. The client can compute these coefficients, and $W_{a_*}(q)$ itself by the factored formula, in $2^{o(m)}$ time per argument.

Add $r$ binary parity rows that exclude any nonzero kernel word of weight at most $\tau$. Choose their columns greedily outside all sums of at most $\tau-1$ earlier columns, including the empty sum. Fewer than $2^r$ choices are forbidden, as is seen by encoding each sum by a padded sequence of earlier indices. This takes $2^{o(d)}$ times a polynomial. The equations so far have rank at most $h$. Keep independent rows and complete to rank $h$ with coordinate rows. Now if no one was lost, at most $\tau$ zeros could have changed within the slab, so the parity rows prove (2).

The construction uses a simple uniform fallback. If $d=0$, $h>2d$, or the required total output dimension fails for some allowed weight, use both full input lists, with the first evaluating the target and the second having zero coefficients. These tests are public and fail to allow the main construction only for bounded lengths at each fixed parameter choice. The same convention applies inside paths. All grids and the depth are fixed independently of $n$.

### 4.3 Common coordinates and embedding

There are at least $2^{2d}/4$ candidate labels, by symmetry and Chebyshev's inequality for weight of mean $d$ and variance $d/2$ (at least half in the symmetric slab). Choose a common $2d$ by $h$ binary matrix $R$ such that $T_{a_*}R$ is invertible for at least a quarter of them. At column $j+1$, retain as many as possible of the labels with independent first $j$ images by extending those images independently, meaning the new column must be outside their span for a label to survive. The average surviving fraction over columns is $1-2^{j-h}$ by full row rank. The product over steps is at least $1/4$ since the first factor in $\prod_{i=1}^h(1-2^{-i})$ is $1/2$ and the remaining product is at least $1-\sum_{i=2}^h2^{-i}$. Search all columns against all labels in $2^{4d+o(m)}$ time. Complete to a basis $[Z\mid R]$ and write $q=Zq_0+Rq_1$ with $h_0,h$ coordinate bits respectively.

Call the survivors valid. Place the $2^l$ input entries in order in the first $2^l$ pairs (valid pivot, arbitrary suffix) in lexicographic order, zero elsewhere. There are enough pairs because $2^m/16\ge2^l$. Denote this array by $f(q_0,q_1,s')$. For a target placed at $(a_*,s_*)$ with pivot coordinates $(a_0,a_1)$, put
$$
 M=(T_{a_*}R)^{-1}T_{a_*}Z,\qquad c=Ma_0+a_1 .
$$
Then the tag $u=q_1+M q_0+c$ vanishes precisely on the kernel translate in (2). The map to a target pair can be computed without enumerating suffixes, by division by $2^N$ and the list of valid pivots.

### 4.4 Projection and all corrections

Fix a public binary $N$ by $h$ matrix $G$ chosen in Section 5. Generate independent uniform $y_*\in\mathbb F_2^N$ and $E\in\mathbb F_2^{N\times h_0}$. The first local seed is $(E,r_*)$, the second $(y_*,A)$, where
$$
 r_*=s_*+y_*+Ea_0,\qquad
 \Delta=\operatorname{diag}(y_*)G,\qquad
 A=[\,E+\Delta M\mid\Delta\,] .
$$
Side 2 stores the full Walsh transform of $f$ in the basis coordinates and suffix. Write $q'=(q_0,q_1)$ and $a'=(a_0,a_1)$. List the transform values
$$
 \widehat f(A^\top\beta+[Z\mid R]^\top\omega,\beta)
 \quad(\beta\in\mathbb F_2^N,\ \omega\in\mathcal U)
$$
using the unnormalized transform (the sum against the given character). The client coefficient is
$2^{-N}\chi_\beta(s_*+Aa')$ times the coefficient of $\chi_\omega(q)$ in $W_{a_*}$. Summing first over $\omega$ applies the multiplier and summing over $\beta$ forces the suffix to equal $s_*+A(q'+a')$. This gives
$$
 \sum_{q'} W_{a_*}(q)\, f(q_0,q_1,s_*+A(q'+a')) .
$$
By (2) and zero padding, the zero tag portion is exactly the desired entry.

For **every** $q_0$ and every nonzero $u\in\mathbb F_2^h$ generate a correction, even if its coefficient is zero. For this public key set
$$
 z_* = u+M q_0+c,\quad x=r_*+E q_0,\quad
 S_0=\{i:(Gu)_i=0\},\quad Y=y_*\mathbf 1_{S_0}
$$
where the last product is coordinatewise. At $q_1=z_*$ we have
$s_*+A(q'+a')=x+y_*+\Delta u=x+Y$.
For this $q_0$ slice, privately generate the prescribed child path on $h$ bits for $e_{z_*}$, with independent coins for every key. Tensor each of its pieces with the suffix split for $e_{x+Y}$ of Section 3 or 5A, choosing the option separately for that piece and $s=|S_0|$ by Section 5 or 5C. Use independent fresh suffix coins for every key and piece, independently of the child coins. Use the child representations corresponding to the two parent sides. Subtract the Section 2 tensor sum multiplied by $W_{a_*}(Zq_0+R z_*)$, with this multiplier applied only to the client coefficients. The keys enumerate each nonzero tag point exactly once. This proves correctness by induction down to the full input lists.

The preprocessing for these corrections is as follows. In each $q_0$ slice on each side, take the entire child dictionary for that side tensored with that side's entire suffix dictionary. All path members' dictionaries are included, and endpoints use original-entry dictionaries. There is no copy per tag, active set, choice of coins or target. Tables for a reversed assignment of sides go to the corresponding physical servers. Include the separate projection dictionary on side 2.

### 4.5 Privacy and the actual messages

For a fixed target the first seed has $r_*$ uniform conditional on $E$. In the second seed, conditional on $y_*$ the left block of $A$ is uniform, and the right block is fixed by $y_*$. Thus each seed has a target-independent marginal. Condition on all parent coins at a fixed target. By induction the child lists, jointly for all pieces on one side at each key, have a fixed marginal independent of the hidden target. Across keys these conditional laws multiply, even if the hidden targets are related. In particular these laws do not depend on either parent seed. Given the parent coins, the suffix lists on either side are independent across keys and pieces and of these child lists. Their local laws use only the corresponding parent seed and public parameters by Section 3 or 5A. Thus so does the law of the combined list on that side. In particular $x$ is local to side 1, $Y$ to side 2, the frequency shift set is fixed, and option and list order do not use private coefficients. This proves the required list property for the split. Independent splits give the path property as in Section 2. Fallback lists plainly have this property.

At the root use $l=\lceil\log n\rceil$, embed the database in order in the first $n$ entries, pad the rest with zeros and request entry $i-1$ using zero-based addresses. Preprocess the stated dictionaries deterministically, retaining just packed field values in a fixed order. The client runs all list and coefficient generation, retaining the ordered coefficients. The single message to each server gives the list length and the ordered explicit absolute cell addresses in that server's tables. Use self-delimiting binary integers (prefix the bit length in unary, with a terminator, using one digit for zero). The server reads each cell and replies once with the two-bit values in order. The client sums both dot products and decodes the resulting 0 or 1. No previous query state is used. For fixed database, setup is fixed, and every address, accessed value, intermediate operation and outgoing answer of an honest server is a deterministic function of its list, the public length and setup. Hence its **complete view** has identical law for all indices.

## 5. Balancing the lists and choosing the matrix

Fix a split with suffix parameters $t,v,\lambda,\eta$ from Section 3. Let $(a_i,b_i)$ bound the child piece list exponents in parent side order, with $a_i+t b_i\le\psi$. The child can be a single full-list piece. Define
$$
 Q=t\log M_0+(1+t)\log\left(\frac{1+2^{(V+tB)/(1+t)}}{2}\right).
$$
We show it suffices for the two desired list exponents $b,a$ that
$$
 a\ge 1-z(1-w),\qquad
 b+t a\ge z(1+t)+z(1/2-g)\psi+(1-z)Q+ 50/K .
 \tag{3}
$$
Here $0<t,v<4$. The first inequality pays for $2^N|\mathcal U|$ on side 2. We prove the second for the total correction lengths.

For each $s$ and piece $i$, minimize over integer $-1\le j\le N$ the dyadic expression
$$
 2^{\lceil h a_i\rceil-\lfloor m b\rfloor}R_s(j)
 +2^{\lceil h b_i\rceil-\lfloor m a\rfloor}F_s(j) . \tag{4}
$$
Use the minimizing degree. The counts are computed exactly. Multiply number of buckets, product cover size and ball volume for $R_s$ when $j\ge0$. For $F_s$ maximize over the stated range of $a$ in Section 3 (folded weight, unrelated to the exponent here), summing $\binom{a}{k}\binom{N-a}{W-k}$ for exceptional pairs of weight $W$ and intersection size $k$. Use the special endpoint conventions. All counts take polynomial time after block covers, including maxima over all possible folded weights. Let $D_s$ be the sum of these minima over pieces. For a fixed key the two actual correction lengths divided respectively by $2^{mb},2^{ma}$ sum to at most $2^{o(m)}D_s$ by the child bounds. The subexponential factor is uniform since there are finitely many parameter choices and levels.

To bound (4), consider the affine expressions in a real $j$
$$
 h a_i-m b+sV+tvj,\qquad
 h b_i-m a+N\log M_0+sB-vj .
$$
At their intersection the common value is
$$
 J_i=\frac{h(a_i+t b_i)-m(b+t a)+Nt\log M_0+s(V+tB)}{1+t}.
$$
If the intersection lies in $[0,N]$, rounding to a nearest integer loses a bounded additive amount in the exponents. If it is negative take degree $-1$, with zero first count and second count $2^N$, covered by the second estimate at the intersection since $M_0\ge2$ and $B\ge0$. If it exceeds $N$ take $N$, with zero second count and first estimate no greater than at the intersection. Thus (1) bounds the minimum by $\operatorname{poly}(m)2^{J_i+2vN/K}$, including all dyadic roundings.

For uniform independent rows of $G$, every nonzero $u$ gives $s=N-|Gu|$ binomial with parameters $N,1/2$. Only the expectation is used. Taking the binomial mean of $2^{s(V+tB)/(1+t)}$ gives precisely the factor in $Q$ raised to the $N$th power. There are fewer than $2^{2d}$ keys and a fixed number of pieces. Consequently
$$
 \mathbb E_G\left[2^{h_0}\sum_{u\ne0}D_{N-|Gu|}\right]\le
 2^{\frac{m}{1+t}\left[z(1+t)+z(1/2-g)\psi+(1-z)Q-b-ta\right]+2vN/K+o(m)} .
$$
Here $h=(1/2-g)zm+o(m)$. Under (3) the right hand side is at most $2^{o(m)}$.

Choose rows in order minimizing the exact conditional expectation on the left. For each of $2^h$ candidate rows, loop over nonzero $u$ and use the known partial zero count plus the binomial distribution for remaining rows. Average over candidate rows equals the previous conditional expectation, so this achieves the bound deterministically. All these comparisons are on dyadics with polynomially many bits, in $2^{2h}\operatorname{poly}(m)$ bit operations after the counts. No logs or real optimization are needed in the protocol. This proves (3) including the worst case over query coins.

## 5A. A second family of suffix splits

Only at levels 1 and 2 we replace Section 3. This section uses local notation. The goal is again $e_{x+Y}$ on $N$ bits, $Y$ supported on $S_0$, $\sigma=|S_0|/N$. We require that given $x,Y,S_0$, the first list law use only $x,S_0$ and the second only $S_0$. Public parameters are understood. We can always use a raw first list with every offset of $x$ on $S_0$ and no second list, or the full second list alone.

The idea is to project again on the uncertain positions, charging only guesses for the unknown part of a pivot tag. For a second such pivot we even allow the selector to vary with the guess. Guesses with equal tag can **share** a terminal Walsh list, though their target points may differ. The length of that list will depend on counts of surviving positions.

### Layout and dictionaries

Take depth $j=1,2$ or $3$, using 3 only for $0.44\le\sigma\le0.60$. Use $(p,g,w)=(0,0,0)$ at depth 1 and the following rows $j,p,g,w$ otherwise, satisfying the inequalities of Section 4.

```
2 0.0763 0.308154370197 0.389005902458
3 0.15777 0.4497326343362 0.6289478952776
```

Put
$$
 r=1/2-g,\quad B=(1-w\sigma)^{-1},\quad H_*=r\sigma B,\quad M=1+H_*,
 \qquad V_1=1,\quad V_2=B+M,\quad V_3=B+2M+\sigma M/2 .
$$
Use a multiple $\delta$ of $1/K$ in $(0,1]$ satisfying $\delta V_j\le1$. Put $D=\delta N$. Take first pivot $P_1$ of length $l_1=\lfloor BD\rfloor$, then **only at depth 3** a second pivot $P_2$ of length $l_2=\lfloor MD\rfloor$, then terminal bits $P_*$ of length $n_*$. For these floors alone round $\sigma$ down to the $1/K$ grid first. Both lengths thus differ from the unrounded expressions by at most $10N/K+1$, by differentiation using $w<2/3$.

Store the following for all these constantly many layouts, including every permutation of $K^8$ consecutive as-equal-as-possible chunks of the $N$ bits prior to cutting into pivots and terminal. Choose the first permutation for which each block has active count $s_i=|P_i\cap S_0|$ within $N/K$ of $\sigma |P_i|$, including $s_*$ on the terminal block. Such a permutation exists for large $N$. For a cut at position $d'$ the first $\lfloor d'K^8/N\rfloor$ chunks in random order have active count of mean within $N/K^8$ of $\sigma d'$ and variance at most $K^8\lceil N/K^8\rceil^2$ by nonpositive covariance in sampling without replacement. Their length differs from $d'$ by at most $K^8+N/K^8$. Chebyshev gives simultaneous deviations from the means at most $N/(4K)$ at the at most two cuts with positive probability. Difference the prefixes.

Put $\epsilon=K^{-3}$. For each pivot of length $l$, partition its positions into $K^8$ nearly equal groups, label them by distinct nonzero binary vectors in dimension $\lceil\log(K^8+1)\rceil$, and take as masks all binary linear forms on the labels, constant within groups. For any pivot target and any partition into active and inactive positions some mask balances the shifted target (XOR with the mask), meaning weight within $\epsilon N$ of half on **each** part. Indeed the mask bits on groups are pairwise independent uniform under a random form, and each weight has variance at most $K^8\lceil N/K^8\rceil^2/4$. Apply Chebyshev and a union bound. Process all masks with independent coins, giving final nonzero coefficients only to the first balanced mask. Its shifted target is in the slab of total shifted weight within $2\epsilon N$ of $l/2$.

For each pivot and mask store on side 2, per fixed preceding word, the full Walsh transform on the pivot and all following bits after zeroing entries outside this pivot slab. Earlier slabs are not imposed on these tables. Store also the full terminal Walsh tables for each preceding word, and raw entries on both sides. This is $O(2^N)$ field elements per side. In particular no copies depend on $S_0$ or on a variable dimension of a flat.

Use $r_0=\lceil N/K^2\rceil$ parity rows on each pivot excluding nonzero kernel words of weight at most $\lfloor4\epsilon N\rfloor$, by the greedy columns of Section 4.2 (zero rows suffice if the threshold is zero). The number of forbidden sums is at most $2^{NH(4\epsilon)}<2^{r_0}$ using the ball estimate and $H(u)\le u\log(e/u)$ with Euler's $e$. For $N<K^{12}$ use full lists. Above that the displayed variance bounds suffice. If the permutation search fails, a used pivot is empty, the first tag dimension below exceeds $l_1$, or its required equation count cannot be met for **every** balanced weight, use full lists too. These are public tests on the option and $S_0$ alone. The following bounds show failures are confined to bounded lengths uniformly. Full lists in this section mean reading both entire raw arrays with client coefficients selecting the target on side 1 alone.

### First pivot

Let $a_1$ be the pivot target, $w'$ the following target. Partition $P_1$ into $A_1=P_1\cap S_0$ and $I_1=P_1\setminus S_0$. In a mask, take $h_I=\min(|I_1|,\lceil |I_1|/2\rceil+\lceil\epsilon N\rceil)$ coordinate checks on $I_1$, shifted target ones first. These depend only on side 1 information. On $A_1$ use the weighted selector of Section 4.2 on the shifted ones. Use complete blocks of length $\lfloor N^{1/4}\rfloor$ on the first at most $\lfloor s_1/2\rfloor$ such ones, forcing every remaining shifted one by an individual equation. Use the same block multiplier on the **difference** from $a_1$. For $p=0$ simply check all shifted ones. With the parity rows on the entire pivot included, pad these latter checks with zero rows to
$$ h_U=\lceil r s_1\rceil+3r_0+3,\qquad h_1=h_I+h_U .$$
Indeed on complete blocks at most a fraction $1-2g$ of equations is needed for large $N$, with at most $\epsilon N+O(N^{1/4}+1)$ remaining ones at balanced weights. This gives the stated budget uniformly, and $h_1\le l_1$ eventually since $l_1\ge N/K-1$. At an unbalanced mask use zero rows for the $h_U$ checks and multiplier one. Denote the matrix by $T_1$ with inactive rows first. The multiplier $W$ has spectrum in the fixed ball of radius $\lfloor p s_1\rfloor$ on $A_1$. At the selected mask, within the slab, $T_1(q_1+a_1)=0$ and $W(q_1)\ne0$ imply no shifted one was lost. The difference then has weight at most $4\epsilon N$, hence is zero by parity. At equality $W=1$.

On following positions of $S_0$ sample independent uniform $y,E$ and put
$$
 R=w'+y+Ea_1,\qquad A=E+\operatorname{diag}(y)G_1T_1
$$
with $G_1$ public on $h_1$ columns. On other positions take $y,E,A$ zero and $R=w'$. The first seed uses $R,E$. Side 2 lists its slab transform at $(A^\top\beta+\omega,\beta)$ for every following frequency $\beta$ and every $\omega$ in the fixed ball. As in Section 4.4, inverse coefficients with phase $w'+Aa_1$ and the multiplier coefficients sum the slab entries at $(q_1,w'+A(q_1+a_1))$ weighted by $W(q_1)$.

For every first word $q_1$ take all nonzero tags $u_1=(u_I,u_U)$ with $u_I$ fixed by the inactive checks on $q_1+a_1$ and $u_U$ arbitrary. At depth 3 drop masks unbalanced on $I_1$ and words outside the slab from **side 1** work only. Write
$$
 S'=\{t\in S_0\text{ following }P_1:(G_1u_1)_t=0\},\qquad v=R+Eq_1+y\mathbf1_{S'} .
$$
This is the right following word when $u_1=T_1(q_1+a_1)$, by substitution. Side 1 knows $v$ outside $S'$. Subtract the evaluation at $(q_1,v)$ with factor $W(q_1)$, using client-only indicators of the actual tag, selected mask and slab. This leaves precisely the desired zero-tag term. At depth 1 use raw entries on side 1 with all possible bits on $S'$. At depth 2 use the terminal procedure below at $v$ with unknown set $S'$. At depth 3 proceed as follows.

### Second pivot with grouped guesses

Write the current word $v=(a_2,w'')$. Put $A_2=P_2\cap S'$, $I_2=P_2\setminus S'$, $a=|A_2|$, $b=|P_*\cap S'|$. For each second mask consider **every** completion $g'$ of $a_2$ on the $a$ unknown bits. Make $T_{g'}$ check all inactive bits by the identity and on the active bits use rank
$$ h_2=\min(a,\lceil a/2\rceil+2r_0+2),\qquad k=l_2-a+h_2 $$
with $k$ total rows. At a balanced guess check shifted active ones and the parity equations restricted to active bits. Keep a basis and complete with active coordinate rows. This fits since the count before reduction is at most $a/2+\epsilon N+r_0$. At an unbalanced guess take any $h_2$ active coordinate rows. At a balanced guess the zero tag within the slab forces equality to the guess by the same no-loss and parity argument.

Use $G_2$ on $k$ columns determined by public data and $u_1$. On the $b$ surviving terminal positions sample fresh uniform $y_2,E_2$ and set
$$
 R_2=w''+y_2+E_2a_2,\qquad A'=E_2+\operatorname{diag}(y_2)G_2T_{a_2}.
$$
Everywhere else on the terminal take independent uniform rows of $A'$ directly. Side 1 uses $R_2,E_2$ on survivors and $A'$ elsewhere. Side 2 lists the second slab transform on the $q_1$ slice at $((A')^\top\beta,\beta)$ for all terminal frequencies. Inversion with phase $w''+A'a_2$ gives the slab sum with terminal argument $w''+A'(q_2+a_2)$.

For each $q_2$ group all guesses by $u_2=T_{g'}(q_2+g')$, omitting zero. Each group has the same unknown set $V$ consisting of survivor positions with $(G_2u_2)_t=0$. Define terminal words $z_{g'}$ as
$$
 R_2+E_2q_2+y_2\mathbf1_V \text{ on survivors},\qquad
 w''+A'(q_2+g') \text{ elsewhere}.
$$
They coincide on $V$ and are known to side 1 off $V$. At the true guess this is exactly the required argument. Subtract the corresponding terminal read from the slab sum, using only the actual guess, selected mask and words in the slab by private coefficients. Again this leaves the wanted term. For fixed $q_2$ the inactive tag is fixed, so at most $2^{h_2}$ groups occur. For fixed $u_2$ there are exactly $2^a 2^{a-h_2}$ pairs of a guess and $q_2$ by full rank. We count all such pairs with repetitions.

### Terminal read and privacy

For a group of centers $z$ with common unknown part on $V$ (a singleton at depth 2), use one fresh uniform vector $y_f$ on all $n_*$ terminal bits. Put $L=\operatorname{diag}(y_f)G_f$ with a common public matrix of $l_f$ columns for its count class below. For each center and every nonzero $u_f$ side 1 supplies $z+Lu_f$ by listing raw entries with these known bits off $V$, the common $z+y_f$ where $G_fu_f$ is one on $V$, and arbitrary bits on remaining positions. It uses $y_f$ itself only off $V$. If $L$ has full column rank, side 2 lists the Walsh rows on $\ker L^\top$. Phases at $z$ and normalization $2^{-(n_*-l_f)}$ sum over $z+\operatorname{im} L$ by orthogonality. Subtract the supplied nonzero-image rows. Otherwise a nonzero kernel word already supplies the target, so use it alone with a fixed dummy second list of the same $2^{n_*-l_f}$ length. All centers can use the same second list since the phases are private.

For the first marginal, given earlier draws and the actual targets, $R$ on active positions is uniform given $E$, and likewise $R_2$ given $E_2$ on survivors. The other data used are locally known or fresh independent rows. The completions, grouping and skipped branches use only this local information. At the terminal the **one** common unknown vector is uniformly masked independently of the bits used elsewhere. Thus the sequential first-side law depends only on $x,S_0$.

For the second marginal, $A$ is uniform on the original following active rows and zero elsewhere. $A'$ is uniform on all terminal rows. These laws hold conditional on the earlier history, even given the current selectors. Fill to exactly $2^{h_U}$ second-pivot slots per $q_1$ and mask pair with independent dummy slopes of the same law. Fill terminal slots to the class counts below with independent vectors of the same law, also in wholly skipped branches. Give dummies zero coefficients. Emit addresses by stage, masks, physical preceding words and count class, with real slots in lexicographic branch order determined **before** drawing that stage's coins, followed by padding. Emit no internal labels or pointers. At each stage the filled array conditional on earlier draws has a fixed product law because its real and dummy slots within each class use identical distributions and dictionaries. Thus the second marginal depends only on $S_0$. This proof does not require independence between the two sides.

## 5B. Worst-case counts for the new splits

Write $f(z)=\log((1+2^z)/2)$ and $c_i=\log(1+2^{-i})$, so $f(c_i)=c_{i+1}$. Use
$$
 (\lambda_2,M_2)=(\log(1.035),40),\quad
 (\lambda_3,M_3)=(\log(1.059),24),\quad
 \nu=\log(1.39874),\quad X=0.7928 .
$$
For $j=2,3$ set $\gamma_j=c_2-f(\lambda_j)-f(c_1-\lambda_j)>0$. We have $0<\lambda_j<c_1$ and $M_j(\lambda_j-f(\lambda_j))<1$.

**Class bound.** For $m'$ designated rows of a binary test matrix consider tags with some bits fixed and $r'$ bits free. Let $d'$ count zero dot products on those rows. For $\theta>0$ the sum of $2^{\theta d'}$ over the free bits is largest when fixed bits are zero. Expand the product of $1+(2^\theta-1)[\text{dot product}=0]$ over rows. Each subset gives an affine system with at most as many solutions as the homogeneous one. For independent uniform rows the expected homogeneous sum is at most
$$ 2^{\theta m'}+2^{r'+f(\theta)m'}\le 2\cdot 2^{Q'},\quad Q'=\max(\theta m',r'+f(\theta)m'). $$
This pays separately for the zero tag. We choose matrices keeping this sum at most three times the displayed upper bound, so the number with any fixed $d'$ is bounded by
$$ H(r',m',\theta,d')=\min(2^{r'},\lceil 8\cdot 2^{Q'-\theta d'}\rceil). $$
In particular $Q'=r'+f(\lambda_j)m'$ for $\theta=\lambda_j,m'\le M_j r'$.

**Slots and dimension.** At depth 2 take $m'=\min(M_2 h_U,s_*)$, and $d'$ the number of zeros of $G_1u_1$ on the first $m'$ initially active terminal positions. For each $q_1$, mask and class $d'$ use $H_f=H(h_U,m',\lambda_2,d')$ terminal slots.

At depth 3 put $t'=\min(s_2,\max(0,\lfloor |I_1|/2-\epsilon N\rfloor))$, $n'=s_2-t'$. On the first $t'$ initially active positions of $P_2$ put unit rows in $G_1$ reading the first $t'$ inactive tag bits, corresponding to shifted ones in every retained mask. Denote the number of zero tests here by $a_0$. Let $a_1'$ count zero tests among the other $n'$ initially active positions of $P_2$, so $a=a_0+a_1'$. Use
$$
 Q'=\max(\nu n',h_U+f(\nu)n'),\qquad H_1=H(h_U,n',\nu,a_1').
$$
This bounds the number of first tags per $q_1$ with given $(a_0,a_1',b)$ by applying the class bound just to the $n'$ rows. Fix $G_2$ separately for each nonzero $u_1$. With $m'=\min(M_3 h_2,b)$ let $d'$ count zeros of $G_2u_2$ on the first $m'$ surviving terminal positions. For every $q_1,q_2$, mask pair and class $(a_0,a_1',b,d')$ use
$$ H_f=H_1 H(h_2,m',\lambda_3,d') $$
slots. This suffices since the inactive second tag is fixed given the branch and $q_2$. Count all classes over the integer ranges $0\le a_0\le t'$, $0\le a_1'\le n'$, $0\le b\le s_*$, $0\le d'\le m'$ as applicable, even if empty.

In both cases set $l_f=\min(n_*,\lfloor D\rfloor+\lceil\log H_f\rceil)$. Ignoring length rounding, the upper bounds on $\log H_f$ are $h_U$ and $h_U+h_2$ respectively, with $h_U$ approximately $H_*D$ and $h_2\le s_2/2+2r_0+3$. Thus $\delta V_j\le1$ pays for all pivots and this dimension. More precisely $|h_U-H_*D|\le 10N/K+O(1)$ and $|s_2-\sigma MD|\le 11N/K+1$, so clipping loses at most $50N/K+O(1)$. The second list log per class over physical slices is $N+\log H_f-l_f$. For the first projection the log is at most $N-l_1+ws_1$, for the second $N+h_U-l_2$. Thus including all masks and polynomially many classes, the second list log is at most $N-D+100N/K+o(N)$ at every depth.

**First-side potentials.** Initially all unprescribed matrix bits are independent uniform. Fix $G_1$ first, then each $G_2$ if used, then a common $G_f$ per class. At each choice take at most three nonnegative potentials, each divided by its own initial mean (omit identically zero terms). Minimize the conditional mean of their sum bit by bit, so each ends at most three times its mean. Include the homogeneous sum above whenever a class bound is used. We describe the other potentials by estimating first-list lengths backwards. Ignore constant factors for masks, ceilings of positive counts and the factors of three.

For any terminal center the mean raw count over $G_f$ is at most $2^{l_f+c_1|V|}$, summing over nonzero terminal tags. For the final choice minimize the total raw count using the tag multiplicities or their public upper bounds below. Explicitly sum over nonzero earlier tags of the class and nonzero terminal tags, with each summand the multiplicity times $2$ raised to the number of zeros on $V$ of the terminal test. This upper bounds every realized length, independently of centers, masks and earlier coins.

At depth 1 or 2 each nonzero $u_1$ has $2^{l_1-h_I}$ first words. At depth 1 use the sum over such tags of $2^{|S'|}$ as potential. Its mean gives first-list log at most $l_1+h_U+c_1s_*+O(1)$. At depth 2 the mean per word and tag over the last matrix is bounded up to constant factors by
$$ 2^{D+h_U+f(\lambda_2)m'}\,2^{c_1|S'|-\lambda_2d'}. $$
For $G_1$ use the sum of the last factors over nonzero tags. Each has expectation $2^{(s_*-m')c_2+f(c_1-\lambda_2)m'}$ by independence over rows. Thus the log bound is
$$ l_1+2h_U+D+c_2s_*-\gamma_2\min(M_2 h_U,s_*)+O(1). \tag{5} $$

At depth 3, for a fixed first tag and retained word, the terminal mean per guess and second word with nonzero tag is at most a constant times
$$ 2^{D+Q'-\nu a_1'+h_2+f(\lambda_3)m'}\,2^{c_1|V|-\lambda_3d'}. $$
For $G_2$ use the sum of the last factors over nonzero $u_2$. Each has expectation $2^{(b-m')c_2+f(c_1-\lambda_3)m'}$. Sum using multiplicity $2^{2a-h_2}$ and at most $2^{l_2-a+h_2}$ tags. Since $a/2\le h_2\le a/2+2r_0+3$, the resulting log is at most
$$ D+Q'+l_2+3a/2-\nu a_1'+c_2 b-\gamma_3\min(M_3a/2,b)+2r_0+O(1). $$
For each first tag the retained word count is at most
$$ W_1=X^{-l_1/2+h_I-|u_I|-\lceil5\epsilon N\rceil-3}(1+X)^{l_1-h_I}. $$
Indeed all but at most $2\epsilon N+2$ checked positions are shifted target ones. Therefore at least $h_I-|u_I|-2\epsilon N-2$ shifted ones of the word are forced. Its shifted weight is at most $l_1/2+2\epsilon N$, so sum powers of $X<1$ over the free bits.

For $G_1$ take two potentials summing $W_1 2^{z a-\nu a_1'+y b}$ over nonzero tags for
$$ (z,y)=(3/2-M_3\gamma_3/2,c_2),\quad (3/2,c_2-\gamma_3) .$$
Their sum covers the minimum above by taking both alternatives. For a fixed nonzero tag the nonsystematic random rows give factor $2^{n'f(z-\nu)+s_* f(y)}$. Only **after** this expectation extend the remaining sum over tags to include zero for an upper bound. The average of $X^{h_I-|u_I|}2^{z a_0}$ over all tag bits is
$$ ((1+2^z X)/2)^{t'}((1+X)/2)^{h_I-t'} .$$
Thus with $L_0=\log((1+X)/2)-(\log X)/2$, $L_z=\log((1+2^z X)/(1+X))$, the log bound is the larger of
$$ l_1+h_U+l_2+D+Q'+n'f(z-\nu)+l_1 L_0+t'L_z+s_* f(y)+2r_0+5\epsilon N+O(1). \tag{6} $$

All these choices are uniform. Each sum uses products over independent rows. For a partially assigned row the dot product is fair if a remaining coefficient is nonzero and determined otherwise. Thus conditional means follow by substituting the corresponding mean of each factor. The caps use powers of rationals and bit lengths, and the factors for matrix comparisons are rational or in $\mathbb Q(\sqrt2)$ since $M_3$ is even. Common factors like $X^{-l_1/2}$ cancel on normalization. Comparisons in that quadratic field reduce to signs and squaring. All summands have polynomial bit lengths, with common denominators given by products of fixed denominators raised to $O(N)$ powers and dyadic factors, so the sums also do. At most polynomially many bits per matrix are fixed, and the number of tag tuples summed, including all earlier tags and all classes, is at most $\operatorname{poly}(N)2^N$ since $h_1\le l_1,k\le l_2,l_f\le n_*$. The class counts include the zero tag for the homogeneous bound alone.

### Rates

Per bit, up to $10^5/K+o(1)$, the first-list bound is the maximum of the lines of the indicated depth
$$ c\sigma+D_j(\sigma)\delta,\qquad
 D_j(\sigma)=\frac{d_0+d_1\sigma+d_2\sigma^2}{1-w\sigma} $$
with columns $j,c,d_0,d_1,d_2$. Use these rational upper bounds in the protocol.

```
1 0.584962500723 1.000000000002 -0.084962500720 0.000000000002
2 0.321928094889 2.000000000002 -0.362115061879 0.000000000002
2 0.317383773997 2.000000000002 -0.322698416846 0.000000000002
3 0.169925001444 2.896304716285 -0.360624553834 -0.493768480370
3 0.169925001444 3.007230228757 -0.643133725588 -0.365387611759
3 0.165981153670 2.897273196105 -0.297205290819 -0.528746185576
3 0.165981153670 3.008198708578 -0.579714462572 -0.400365316966
```

To reproduce the table, divide the depth 1 bound, (5) or (6) by $N$ and substitute
$$ l_1/N=B\delta,\quad h_U/N=H_*\delta,\quad
 l_2/N=M\delta,\quad t'/N=(1-\sigma)B\delta/2,\quad
 s_i/N=\sigma |P_i|/N .$$
Only use the second pivot substitutions at depth 3. There $\sigma M\ge(1-\sigma)B/2$ on the allowed interval. Expand the minimum in (5) into the two alternatives in order. In (6) for each pair $(z,y)$ take both alternatives of $Q'$ in order. All substitutions are within $30/K+O(1/N)$ of the true normalized quantities including $s_*,n'$, by the length, chunk and balance bounds. The stated error follows even charging $30/K$ twenty times with multipliers of magnitude 50 (all log factors are below 3 in absolute value, and $M_j\gamma_j<1$), plus the explicit parity and slab errors. To check coefficients, take the constant-in-$\delta$ term $c\sigma$ and multiply its accompanying slope by $1-w\sigma$. This gives a quadratic. Evaluate this formal polynomial at $0,1/2,1$ without changing branches and interpolate. Each printed coefficient exceeds its true value by less than $3\cdot10^{-12}$, verifiable by the intervals of Section 6.

## 5C. Using the new splits in (4)

At level $i=1,2$ take $t=t_i,q=q_i$ from Section 6 and
$$
 F(\sigma)=q-t-10^{-11}+(1+t)\big[2.88539(\sigma-1/2)^2+1.92359(\sigma-1/2)^4\big].
$$
We claim for **every** $0\le\delta\le1$ the following pair of suffix rates is achievable up to $10^6/K+o(1)$:
$$ F(\sigma)+t\delta,\qquad 1-\delta . \tag{7} $$
Here are all polynomial comparisons certifying this. At level 1 use low depth 2 and high depth 3 on $I=[0.44,0.60]$. At level 2 use low depth 1 and high depth 2 on $I=[0.40,0.68]$. Outside $I$ use just the low depth. For a low line $(c_A,D_A)$ and high line $(c_B,D_B)$ of Section 5B:

* $D_A<t$ throughout $[0,1]$, and $c_A\sigma<F$ on both closed intervals outside the interior of $I$.
* On $I$, $D_B>t$ and
$$ F(D_B-D_A)>\sigma[c_A(D_B-t)+c_B(t-D_A)]. $$
* For each depth on its allowed range $F+t/V_j>\sigma$.

To check, clear positive denominators and take left minus right for each strict greater-than test, also checking $\sigma M>(1-\sigma)B/2$ at depth 3 on its range. Here is short exact verification pseudocode in words. For polynomial $p$ of degree $n$ on $[a,b]$ expand $p(a+(b-a)X)=\sum p_j X^j$. Return success if all $\sum_{j=0}^k p_j\binom{k}{j}/\binom{n}{j}$ for $0\le k\le n$ are positive. Otherwise check both halves recursively, failing if still unresolved at depth 24. All tests succeed (depth at most 14). This is sufficient since the tested entries are coefficients in the nonnegative basis $\binom nk X^k(1-X)^{n-k}$ summing to one, by binomial expansion.

Indeed, subtract $t\delta$ from both families of lines. Outside $I$ the low lines suffice. On $I$ each decreasing low line intersects each increasing high line below $F$, by the second test. Thus for any $\delta$ it is impossible to have both a low and a high line exceeding $F$. Take the depth whose maximum suffices. If $\delta V_j>1$ take the raw first list alone by the third test. Otherwise round $\delta$ down to the grid, losing at most $1/K$ in the second exponent and at most $50/K$ in the first by the table. If it rounds to zero take the full second list alone. This proves (7).

For (4) minimize over the permitted grid options and the two one-sided raw options. As counts use powers of two with exponents the ceilings of $N$ times the rational rates (maximum of printed lines, $1-\delta$ respectively), adding $10^5N/K$ inside each ceiling. For one-sided options use actual counts. These proxies suffice up to a uniform $2^{o(N)}$ by Section 5B including bounded exceptions. They use just $s,N$, not the particular active set. The minimum and the outer $G$ are computed as in Section 5. The intersection argument now equates
$$ h a_i-m b+N(F(\sigma)+t\delta),\qquad h b_i-m a+N(1-\delta) $$
where here $a_i,b_i$ denote the piece exponents as in (4). For an intersection below zero take the full second list alone, above one take the raw first list alone by $F+t\ge\sigma$. Thus the log of the minimum is bounded by
$$ \frac{h(a_i+t b_i)-m(b+t a)+N(t+F(\sigma))}{1+t}+10^6 N/K+o(m). $$
The bracket in $F$ is at most $1-H(\sigma)$, since the series about $1/2$ has positive even terms starting with coefficients $2/\ln 2,4/(3\ln 2)$ by expanding the derivative and integrating, with endpoints by continuity. The binomial probability of $s$ is at most $2^{-N(1-H(\sigma))}$ by the binomial theorem. Hence summing over $s$ cancels this entropy cost, losing only a polynomial factor. The binomial mean proof of Section 5 now gives sufficiency of (3) with **$q$ in place of $Q$ and the $50/K$ term omitted**, since $10^{-11}/(1+t)>10^6/K$. This derandomization concerns the outer matrix only. The inner matrices are computed separately once $S_0$ is fixed.

## 6. A finite recursive parameter certificate

Fix $K=10^{20}$ for both buckets and paths. Put $A_*=0.7757349715<\alpha$. The following columns are level, $t,v,\lambda,\eta,q,p,g,w$, all exact rationals. At levels 0,3,4 use Section 3 with $Q$ bounded by $q$. At levels 1,2 the zero columns are unused and $q$ is as in Section 5C.

```
0 0.16183557645 2.7332361894017 0.4686638984414 0.2099035077072 0.67907623784 0 0 0
1 3.52812461883 0 0 0 3.62740796355 0.06800203296 0.2868386909063 0.3584230025216
2 1.69393510209 0 0 0 1.91928369881 0.00593227979 0.0464574636816 0.0524152807417
3 0.5158260834 1.8361484913949 0.4495821202901 0.2179039850276 0.94605459877 0 0 0
4 0.57350665729 1.758113371656 0.4480803461149 0.2181042983439 0.99356115831 0.00510208408 0.0410718112033 0.0461927692524
```

At level 5 use the single piece with full lists, $\psi_5=1+t_4$. For $i=4,\ldots,1$ use row $i$ and set
$$
 C_i=q_i-t_i,\qquad
 D_i=t_i+\frac{1+t_i+(1/2-g_i)\psi_{i+1}-q_i}{1-w_i},\qquad
 Z_i=\frac{1-C_i}{D_i}.
$$
With $T=t_{i-1}$, $u=\max(1,T)$ and $r=\min(1,T)$, set
$$\psi_i=\max\{u+r C_i,\ u(1-Z_i)+r\}+4/K .$$
For the path at this level let $\delta_j=j Z_i/K$, $0\le j\le K$. Place the projection side in the position with larger weight among $1,T$ (first if tied), ball side in the other. Start with the full list on the projection side and end with the full list on the ball side. For $0<j<K$ take a split from Section 4 with
$$
 z=\delta_j/(1-w_i),\quad a=1-\delta_j,\quad b=C_i+D_i\delta_j ,
$$
using the path from level $i+1$ on its hidden coordinate, in the local order ball then projection. By substitution $b+t_i a$ equals the right side of the second inequality of (3) with $Q$ replaced by $q_i$ and $50/K$ omitted. At levels 1,2 this suffices by Section 5C. Elsewhere the surplus $(1-z)(q_i-Q)$ is more than $50/K$ by the checks below. This applies inductively regardless of how the resulting path is oriented in its parent.

For piece $j$ use as exponents $1-\delta_j$ on the projection side and $C_i+D_i\delta_{j+1}$ on the ball side, in the corresponding parent positions. These bound both adjacent lists on each side, including the full-list endpoints since $C_i+D_i Z_i=1$. The weighted sum is at most $\psi_i$ because the affine function $u(1-\delta)+r(C_i+D_i\delta)$ takes its maximum at an endpoint, and the extra $rD_i Z_i/K$ is at most $1/K$. These exact rational piece exponents are also the inputs to (4).

The root is a **single split** with row 0 using level 1 on its hidden coordinate and
$$
 b=a=A_*,\qquad z=(1-A_*)/(1-w_0).
$$
It satisfies (3). Thus both root list lengths are at most $2^{A_*m+o(m)}$.

### Checking the numbers

Here are details to reproduce the finite comparisons without relying on numerical optimization. For every row, $0<t<4$, the Section 4 conditions on $p,g,w$ hold and $w<1/2$. For the Section 3 rows, $0<v<4$, $0<\lambda,\eta<1/2$ and $q-Q>10^{-12}$. For rows 1 through 4, $0<C_i<1$, $0<D_i<7$, $0<Z_i/(1-w_i)<0.49$. At the root $0<z<0.225$ and
$$
 (1+t_0)A_*-z(1+t_0+(1/2-g_0)\psi_1)-(1-z)q_0>10^{-13}.
$$
For intermediate checks the four $\psi_i$ in increasing level order are within $10^{-9}$ of $1.0160675773,3.7534732156,2.1241636175,1.2166750681$.

Explicit rational verification procedure follows. Compute the $C_i,D_i,Z_i,\psi_i$ and root comparison by the given recurrences exactly. For transcendental comparisons, use closed intervals, rounding the lower and upper endpoints out to multiples of $10^{-30}$ after each logarithm or exponential, otherwise using exact rational interval operations. Use increasing endpoint evaluation for these functions.

* For natural log on $1\le x\le2$, put $f=(x-1)/(x+1)$ and take the interval from $2\sum_{j=0}^{59} f^{2j+1}/(2j+1)$ to that sum plus $2f^{121}/(121(1-f^2))$. This follows by integrating the geometric series. Let $I$ be the resulting interval at 2. For base-two log normalize the argument to $2^e x$ with integer $e$ and $1\le x<2$, and use $e+\ln(x)/I$.
* For $2^x$ at $x\ge0$, compute $\exp(xI)$ by endpoint evaluation. For each endpoint $v'$ use $\sum_{j=0}^{100}(v')^j/j!$ with upper error $2(v')^{101}/101!$. Arguments here are at most 8, so the omitted terms decrease with ratio below $1/2$. For negative $x$ use the reciprocal of the positive result.
* For each positive $p$ check $g$ against the lower end of $H(2p)/2$ and $w$ against the upper end of $H(p)$. To check $q$, let $m_0^\pm,m_1^\pm$ be lower and upper endpoints of $\log M_0,\log M_1$, computed as $\log(2^x+1/2^x)$ at $x=v\eta,v(1-\eta)$ respectively. Take $V^+$ from the lower entropy endpoint and upper log endpoint in Section 3. In $Q$ use $m_0^+$ in the first term, $V^+$ and $\lambda(m_1^+-m_0^-)$ inside the exponent, and upper endpoints of the remaining power and log. Subtract this result from $q$. For Section 5B also use the stated interval operations for $f$, the tilt and entropy comparisons and the coefficient checks, including $M_j\gamma_j<1$.

## 7. Uniform resource accounting

We detail the bit RAM costs including auxiliary construction. All dimensions below are local to a split, with $m=l+5$. The depth, all meshes, number of buckets and number of possible split types at a given depth are finite constants. Each positive pivot fraction used is fixed independently of length. Hence bounded-length exceptions and $o(m)$ terms in every induction can be made uniform over the finitely many choices. Integer floors, ceilings, matrix operations, enumerator indices, binomial coefficients and dyadic comparisons above use polynomially many bits and elementary polynomial-time bit algorithms. In particular generalized binomials here involve integers of magnitude $O(m)$ before expansion. All array sizes, running times and temporary spaces are at most $2^{O(m)}$, so binary addresses and counters take $O(m+1)$ bits, with constants allowed to depend on the protocol. Charge polynomial bit cost for indexing, arithmetic, copying and managing each generated item, including transient reads and writes. Enumeration loops are nested in the order given, with tuples and subsets in lexicographic order within each range. Public tables and offsets are generated afresh by the client, never supplied as advice.

**Storage and construction.** Inductively each child dictionary stores $O(2^h)$ field elements, counting the entire constant path. Each suffix dictionary stores $O(2^N)$, hence all tensor tables together have size $O(2^{h_0+h+N})=O(2^l)$, with the separate projection of the same order. Base and fallback dictionaries are full inputs. Layout is by concatenation and product in the stated orders, so only cell values need persist, with at most logarithmic length information. No address array or row descriptions are stored per cell. Sizes and offsets follow by sums and products of dimensions and the public fallback tests, without constructing actual database entries. This proves linear storage for each server and the sum, also allowing input retention.

Only the client needs the Section 5A parity rows, selectors and query matrices. Its dictionaries require just the constantly many permutations, coordinate masks, slab restrictions, raw tables and transforms described there. For preprocessing, a Walsh transform on $k$ bits uses $k$ stages of pairwise sums and differences along one coordinate, by factoring the character. Bucket tables follow by zeroing frequencies outside each bucket and applying the inverse transform. For each $q_0$ perform child preprocessing along each hidden fiber at fixed suffix, then operate on the suffix for every resulting child row, which realizes the claimed tensor values by linearity. Rearrangement, padding, copying and all transforms take $2^m\operatorname{poly}(m)$ bit operations at a node apart from recursively counted calls and public parameters. The child calls have total input size $O(2^m)$ per node. The parameter costs per node are bounded by
$$
 2^{4d+o(m)}+2^{2h}\operatorname{poly}(m)+2^{3\lceil N/16\rceil}\operatorname{poly}(m),
$$
including the small covering map, selector search, preprocessing of covers and matrix selection. This is $O(2^m\operatorname{poly}(m))$ since $z<0.49$ and $h\le d+o(m)$. The induction has fixed depth. Thus preprocessing both servers is within the declared $O(n^2)$ even including every parameter and input bit.

**Client.** A crude bound on generating a whole path or split on $l$ bits with all addresses and coefficients is $2^{4l+o(l)}$. For a Section 5A suffix on $N$ bits allow $2^{3N+o(N)}$. Besides the conditional means counted in Section 5B this includes the greedy parity rows (even testing each of at most $2^N$ candidates against all $2^N$ subsets), and Section 4.1 on blocks of size $O(N^{1/4})$. For the lists one can enumerate first words and tags in at most $2^{2l_1}$ iterations, and second words and guesses in at most $2^{2l_2}$ per branch, taking $l_2=0$ when absent. Group by sorting on the tags with polynomial bit overhead per item by mergesort. For each terminal request allow all $2^{n_*}$ flat tags with $2^{n_*}$ raw entries each. For second-side padding the total slots per physical slice and class are at most $2^{l_1+l_2}$ since the free tag lengths are bounded by the pivot lengths. Enumerating all frequencies and shifts even by scanning full tables per projection call fits $2^{3N+o(N)}$. Coefficients, seeds and offsets are included, with at most $2^{o(N)}$ work per item. These bounds cover empty lists too.

At any split there are at most $2^{2d}$ keys, each using a child generation of cost $2^{4h+o(h)}$ by induction. Projection enumeration takes $2^{N+2dw+o(m)}$. The Section 3 suffix lists have length at most $2^{2N+o(m)}$ by direct counting and polynomial delay after setup. Generate each suffix once per key and piece. A child piece list has length $2^{h+o(h)}$ or less by the proved exponents. Thus even allowing the Cartesian products, the suffix cost over keys is bounded by $2^{2d+h+3N+o(m)}$. Both $2d+4h$ and $2d+h+3N$ are at most $4m+o(m)$. This proves the crude induction.

At the root, parameter setup has exponent at most $\max(2z,z,3/16)+o(1)$ per $m$. All child work together costs at most $2^{3zm+o(m)}$, and $3z<0.675$. The root uses Section 3 only. Generate each product directly by looping over the hidden list and then enumerating the relevant suffix list, skipping the latter when the former is empty. The polynomial additive overhead per hidden entry, including for empty suffix lists, fits the child work allowance above. The remaining generation, coefficient bookkeeping, query writing, answer reading and dot products cost at most $2^{o(m)}$ per actual address, including the projection. Thus total client work is at most $2^{A_*m+o(m)}$.

**Servers and communication.** Each address and its answer use $O(m+1)$ bits, with the same bound on each list header. The two servers use two persistent bit probes per field entry, counting repetitions, plus at most polynomial length overhead. All message handling, addressing, memory access and response generation take polynomial bit work per entry plus polynomial overhead. The two-server totals $T,C,U$ are therefore each at most $2^{A_*m+o(m)}$ on every branch. Since $m=\lceil\log n\rceil+5$ at the root and $A_*<\alpha$, the strict gap absorbs all the subexponential factors for the client and servers. All six bounds in Section 1 follow jointly, with growth indices $\alpha,1,\alpha,2,\alpha,\alpha$ in order $T,S,C,P,U,L$.
