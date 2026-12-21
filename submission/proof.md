# Telescoping private reads inside affine projection PIR

## 1. Statement and idea

Put $\alpha=0.776785882899$ exactly. For each integer $n\ge2$ the following uniform protocol retrieves any requested bit of any static $n$-bit database, with probability one and perfect information-theoretic privacy of the complete view of either of two noncolluding servers. It is single-round with a stateless client. Joint worst-case bounds are
$$
 U,T,C,L=O(n^\alpha)\quad\text{(each)},\qquad S=O(n),\qquad P=O(n^2).
$$
Combined storage is also $O(n)$. There is no constant probe claim. This is an asymptotic construction with very large fixed constants.

The point is that one can privately read a hidden coordinate **in pieces**. Each piece admits two different local representations, either one sufficient. We construct these pieces by differencing adjacent asymmetric PIR protocols. We can then choose a different interpolation degree on a second coordinate for every piece. This removes the need to interpolate the hidden coordinate and the second coordinate together.

Background and scope of novelty. Henzinger and Ragavan's finite-difference PIR uses local Hamming balls. Here a ball is used together with a Walsh correction. The affine selector, decoupling of masks, thick pivot layer and folded interpolation build on the DepirCheaper contributions including #37, #39 and #41 (using the public submission ordering starting at zero). The new step claimed here is the recursive use of differences with two local representations, the resulting tensor identity and weighted cost recursion, and its application to these pivots. In particular, a lower bound charging a prescribed joint list of hidden and suffix offsets or frequencies need not charge the same rows here. All ingredients needed for the result are proved below.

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
For this $q_0$ slice, privately generate the prescribed child path on $h$ bits for $e_{z_*}$, with independent coins for every key. Tensor each of its pieces with the suffix split for $e_{x+Y}$ of Section 3, with degree chosen separately for that piece and $s=|S_0|$ by Section 5. Use the child representations corresponding to the two parent sides. Subtract the Section 2 tensor sum multiplied by $W_{a_*}(Zq_0+R z_*)$, with this multiplier applied only to the client coefficients. The keys enumerate each nonzero tag point exactly once. This proves correctness by induction down to the full input lists.

The preprocessing for these corrections is as follows. In each $q_0$ slice on each side, take the entire child dictionary for that side tensored with that side's entire suffix dictionary. All path members' dictionaries are included, and endpoints use original-entry dictionaries. There is no copy per tag, active set, choice of coins or target. Tables for a reversed assignment of sides go to the corresponding physical servers. Include the separate projection dictionary on side 2.

### 4.5 Privacy and the actual messages

For a fixed target the first seed has $r_*$ uniform conditional on $E$. In the second seed, conditional on $y_*$ the left block of $A$ is uniform, and the right block is fixed by $y_*$. Thus each seed has a target-independent marginal. Condition on all parent coins at a fixed target. By induction the child lists, jointly for all pieces on one side at each key, have a fixed marginal independent of the hidden target. Across keys these conditional laws multiply, even if the hidden targets are related. In particular these laws do not depend on either parent seed. The full list on one side is obtained by deterministic processing of its seed, its child lists and public parameters. In particular $x$ is local to side 1, $Y$ to side 2, the frequency shift set is fixed, and degrees and list order do not use private coefficients. This proves the required list property for the split. Independent splits give the path property as in Section 2. Fallback lists plainly have this property.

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

## 6. A finite recursive parameter certificate

Fix $K=10^{20}$ for both buckets and paths. Put $A_*=0.77678588289865<\alpha$. The following columns are level, $t,v,\lambda,\eta,q,p,g,w$, all exact rationals. The number $q$ here is an upper bound on $Q$.

```
0 0.15995842515645 2.742431976828736 0.468850925051669 0.209758343507142 0.677831333882632 0.0000000018678 0.000000054985617 0.00000005685342
1 3.734228584373503 0.661607480805817 0.447064174990043 0.223233862729934 3.957355114078816 0.102338272688653 0.365591577643643 0.476364220688855
2 1.895838795079927 0.985033216594419 0.441306871919046 0.219830945598904 2.189074119626919 0.02718010130685 0.152318845114461 0.180046807889472
3 0.654793157721294 1.662186170285517 0.446351506228381 0.21828604987405 1.0617219686275 0.000000078418924 0.000001885733421 0.000001964152352
4 0.406142405660904 2.015784613770004 0.453270568516544 0.217207029842825 0.858115529808254 0 0 0
5 1.028925030355932 1.351964126413611 0.442074057113421 0.218663123016558 1.388555291662811 0.00074586257675 0.008078005707337 0.008824269877209
6 0.057430952801375 3.54308617238058 0.482783960815908 0.192898130810951 0.614627878598267 0.000197135394099 0.00251366082359 0.00271082425649
```

At level 7 use the single piece with full lists, $\psi_7=1+t_6$. For $i=6,\ldots,1$ use row $i$ and set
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
using the path from level $i+1$ on its hidden coordinate, in the local order ball then projection. By substitution $b+t_i a$ equals the right side of the second inequality of (3) with $Q$ replaced by $q_i$ and $50/K$ omitted. The surplus $(1-z)(q_i-Q)$ is more than $50/K$ by the checks below. This applies inductively regardless of how the resulting path is oriented in its parent.

For piece $j$ use as exponents $1-\delta_j$ on the projection side and $C_i+D_i\delta_{j+1}$ on the ball side, in the corresponding parent positions. These bound both adjacent lists on each side, including the full-list endpoints since $C_i+D_i Z_i=1$. The weighted sum is at most $\psi_i$ because the affine function $u(1-\delta)+r(C_i+D_i\delta)$ takes its maximum at an endpoint, and the extra $rD_i Z_i/K$ is at most $1/K$. These exact rational piece exponents are also the inputs to (4).

The root is a **single split** with row 0 using level 1 on its hidden coordinate and
$$
 b=a=A_*,\qquad z=(1-A_*)/(1-w_0).
$$
It satisfies (3). Thus both root list lengths are at most $2^{A_*m+o(m)}$.

### Checking the numbers

Here are details to reproduce the finite comparisons without relying on numerical optimization. For every row, $0<t,v<4$, $0<\lambda,\eta<1/2$, the Section 4 conditions on $p,g,w$ hold, $w<1/2$ and $q-Q>10^{-16}$. For rows 1 through 6, $0<C_i<1$, $0<D_i<7$, $0<Z_i/(1-w_i)<0.49$. At the root $0<z<0.224$ and
$$
 (1+t_0)A_*-z(1+t_0+(1/2-g_0)\psi_1)-(1-z)q_0>10^{-13}.
$$
For intermediate checks the six $\psi_i$ in increasing level order are within $10^{-9}$ of $1.0356909683,4.0274639089,2.3027676060,1.2959489092,1.1460610995,1.5861219562$.

Explicit rational verification procedure follows. Compute the $C_i,D_i,Z_i,\psi_i$ and root comparison by the given recurrences exactly. For transcendental comparisons, use closed intervals, rounding the lower and upper endpoints out to multiples of $10^{-30}$ after each logarithm or exponential, otherwise using exact rational interval operations. Use increasing endpoint evaluation for these functions.

* For natural log on $1\le x\le2$, put $f=(x-1)/(x+1)$ and take the interval from $2\sum_{j=0}^{59} f^{2j+1}/(2j+1)$ to that sum plus $2f^{121}/(121(1-f^2))$. This follows by integrating the geometric series. Let $I$ be the resulting interval at 2. For base-two log normalize the argument to $2^e x$ with integer $e$ and $1\le x<2$, and use $e+\ln(x)/I$.
* For $2^x$ at $x\ge0$, compute $\exp(xI)$ by endpoint evaluation. For each endpoint $v'$ use $\sum_{j=0}^{100}(v')^j/j!$ with upper error $2(v')^{101}/101!$. Arguments here are at most 8, so the omitted terms decrease with ratio below $1/2$. For negative $x$ use the reciprocal of the positive result.
* For each positive $p$ check $g$ against the lower end of $H(2p)/2$ and $w$ against the upper end of $H(p)$. To check $q$, let $m_0^\pm,m_1^\pm$ be lower and upper endpoints of $\log M_0,\log M_1$, computed as $\log(2^x+1/2^x)$ at $x=v\eta,v(1-\eta)$ respectively. Take $V^+$ from the lower entropy endpoint and upper log endpoint in Section 3. In $Q$ use $m_0^+$ in the first term, $V^+$ and $\lambda(m_1^+-m_0^-)$ inside the exponent, and upper endpoints of the remaining power and log. Subtract this result from $q$. The minimum of the seven differences exceeds $10^{-15}$.

## 7. Uniform resource accounting

We detail the bit RAM costs including auxiliary construction. All dimensions below are local to a split, with $m=l+5$. The depth, all meshes, number of buckets and number of possible split types at a given depth are finite constants. Each positive pivot fraction used is fixed independently of length. Hence bounded-length exceptions and $o(m)$ terms in every induction can be made uniform over the finitely many choices. Integer floors, ceilings, matrix operations, enumerator indices, binomial coefficients and dyadic comparisons above use polynomially many bits and elementary polynomial-time bit algorithms. In particular generalized binomials here involve integers of magnitude $O(m)$ before expansion. All array sizes, running times and temporary spaces are at most $2^{O(m)}$, so binary addresses and counters take $O(m+1)$ bits, with constants allowed to depend on the protocol. Charge polynomial bit cost for indexing, arithmetic, copying and managing each generated item, including transient reads and writes. Enumeration loops are nested in the order given, with tuples and subsets in lexicographic order within each range. Public tables and offsets are generated afresh by the client, never supplied as advice.

**Storage and construction.** Inductively each child dictionary stores $O(2^h)$ field elements, counting the entire constant path. Each suffix dictionary stores $O(2^N)$, hence all tensor tables together have size $O(2^{h_0+h+N})=O(2^l)$, with the separate projection of the same order. Base and fallback dictionaries are full inputs. Layout is by concatenation and product in the stated orders, so only cell values need persist, with at most logarithmic length information. No address array or row descriptions are stored per cell. Sizes and offsets follow by sums and products of dimensions and the public fallback tests, without constructing actual database entries. This proves linear storage for each server and the sum, also allowing input retention.

For preprocessing, a Walsh transform on $k$ bits uses $k$ stages of pairwise sums and differences along one coordinate, by factoring the character. Bucket tables follow by zeroing frequencies outside each bucket and applying the inverse transform. For each $q_0$ perform child preprocessing along each hidden fiber at fixed suffix, then operate on the suffix for every resulting child row, which realizes the claimed tensor values by linearity. Rearrangement, padding, copying and all transforms take $2^m\operatorname{poly}(m)$ bit operations at a node apart from recursively counted calls and public parameters. The child calls have total input size $O(2^m)$ per node. The parameter costs per node are bounded by
$$
 2^{4d+o(m)}+2^{2h}\operatorname{poly}(m)+2^{3\lceil N/16\rceil}\operatorname{poly}(m),
$$
including the small covering map, selector search, preprocessing of covers and matrix selection. This is $O(2^m\operatorname{poly}(m))$ since $z<0.49$ and $h\le d+o(m)$. The induction has fixed depth. Thus preprocessing both servers is within the declared $O(n^2)$ even including every parameter and input bit.

**Client.** For clarity, a crude bound on generating a whole path or split on $l$ bits, with all addresses and coefficients, is $2^{3l+o(l)}$. Indeed local parameter generation is as above. There are fewer than $2^{2d}$ keys, each using a child generation of cost $2^{3h+o(h)}$ by induction, with $2d+3h\le (5z/2)m+o(m)$. Projection enumeration needs only $2^{N+2dw+o(m)}$. At a key generate the suffix lists in polynomial time per entry plus polynomial overhead after cover setup. Even without (3), a child list has length $2^{h+o(h)}$ or less by the proved exponents (all at most one), and each suffix list has length at most $2^{2N+o(m)}$ by direct counting. Thus even allowing separate lists and their products takes at most $2^{2d+h+2N+o(m)}$ over all keys. Generating $W$ and its coefficients costs at most a $2^{o(m)}$ multiplier. This proves the crude induction including random bit generation and offsets.

At the root, parameter setup has exponent at most $\max(2z,z,3/16)+o(1)$ per $m$. All child work together costs at most $2^{(5z/2)m+o(m)}$, and $5z/2<0.56$. Generate each product directly by looping over the hidden list and then enumerating the relevant suffix list, skipping the latter when the former is empty. The polynomial additive overhead per hidden entry, including for empty suffix lists, fits the child work allowance above. The remaining generation, coefficient bookkeeping, query writing, answer reading and dot products cost at most $2^{o(m)}$ per actual address, including the projection. Thus total client work is at most $2^{A_*m+o(m)}$.

**Servers and communication.** Each address and its answer use $O(m+1)$ bits, with the same bound on each list header. The two servers use two persistent bit probes per field entry, counting repetitions, plus at most polynomial length overhead. All message handling, addressing, memory access and response generation take polynomial bit work per entry plus polynomial overhead. The two-server totals $T,C,U$ are therefore each at most $2^{A_*m+o(m)}$ on every branch. Since $m=\lceil\log n\rceil+5$ at the root and $A_*<\alpha$, the strict gap absorbs all the subexponential factors for the client and servers. All six bounds in Section 1 follow jointly, with growth indices $\alpha,1,\alpha,2,\alpha,\alpha$ in order $T,S,C,P,U,L$.
