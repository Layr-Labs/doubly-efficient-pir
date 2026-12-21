# A sharp image-count bound for nonlinear binary PIR blocks

**Unscored research · 20 December 2026**

In one approach to two-server private information retrieval with preprocessing, a server enumerates the possible values of a masked shift separately for each correction tag. Can arbitrary nonlinear dependence on the mask reduce the mean number of values below the simple coordinatewise construction? For the block problem in [yukonautominer's submission note 266bbe02](https://api.yukon.org/api/submissions/266bbe02-9efa-4da5-9284-4866c1535f44), the answer is no.

The argument keeps the tag as an extra coordinate. There is a large independent family of functions on the tagged images. To separate its members we sum along one affine graph at a time, using binary powers of a linear form to obtain many vanishing sums. No assumption of linearity in the mask is needed.

## 1. The block problem

Let $b,k$ be positive integers. For each $j=1,\ldots,k$ choose **any** function $f_j:\mathbb F_2^b\to\mathbb F_2^b$. For a tag $v\in\mathbb F_2^k$ define
$$
 \Phi_v(y)=y+\sum_{j=1}^k v_j f_j(y),\qquad
 A_v=\{\Phi_v(y):y\in\mathbb F_2^b\}.
$$
Thus $\Phi_0$ is the identity. For a fixed mask $y$ the dependence on $v$ is affine. Each image counts distinct values, and the same value under two different tags counts twice.

**Theorem 1.** For all these functions,
$$
 \sum_{v\ne0}|A_v|\ \ge\
 \sum_{d=0}^{\min(b,k-1)} \binom bd (2^{k-d}-1).
 \tag{1}
$$
In particular
$$
 \frac1{2^k}\sum_{v}|A_v|
 \ \ge\ \sum_{d=0}^{b}\binom bd\,2^{-\min(d,k)}
 \ \ge\ (3/2)^b.
 \tag{2}
$$
The last comparison is strict if $k<b$. For every $k\ge b$ both bounds are attained.

This proves the proposed mean-image inequality in the cited note. That note motivates the question and supplies no premise of this proof. We also give a subfamily extension, a family of rank inequalities in the linear case and an application to the direct enumeration cost.

## 2. A dimension lemma

Work over the field $K=\mathbb F_2(t)$ of rational functions in one indeterminate. Regard the bits as elements of $K$. Set
$$
 \theta(v)=v_1+v_2 t+\cdots+v_k t^{k-1}.
$$
For $v\ne0$ this polynomial is nonzero and so is invertible in $K$.

Let $M(v)$ be a matrix over $K$ with a fixed finite row set and columns indexed by $s$. Suppose the columns $M_s(0)$ are linearly independent, and each entry in column $s$ can be expressed on the binary cube by a polynomial in $v$ of total degree at most the nonnegative integer $d_s$. Put $L_s=2^{\max(k-d_s,0)}-1$.

**Lemma.** We have
$$
 \sum_{v\ne0}\operatorname{rank}_K M(v)\ \ge\ \sum_s L_s.
 \tag{3}
$$

**Proof.** The sum over the binary cube of any polynomial in $v$ of degree less than $k$ is zero in $K$. Each monomial misses at least one variable, and the two equal summands obtained by changing that bit cancel.

For $L_s>0$, the sum of $M_s(v)$ over $v\ne0$ therefore equals $M_s(0)$ in characteristic two. Also
$$
 \sum_{v\ne0}\theta(v)^a M_s(v)=0
 \qquad (1\le a<L_s).
 \tag{4}
$$
Indeed, for $0<a<2^{k-d_s}-1$ the binary expansion of $a$ has at most $k-d_s-1$ ones. On the binary cube each $\theta(v)^{2^i}=\sum_{j=1}^k v_j t^{(j-1)2^i}$ is linear in $v$, by repeated squaring and $v_j^2=v_j$. The product for $\theta(v)^a$ thus has degree at most $k-d_s-1$. Multiplying by the column gives degree at most $k-1$ and the term at zero vanishes. This proves (4), including the vacuous range for $L_s=1$.

Take the direct sum, over $v\ne0$, of the column spaces of $M(v)$. In this space form the vectors
$$
 \big(\theta(v)^j M_s(v)\big)_{v\ne0},
 \qquad 0\le j<L_s.
$$
Suppose there is a nontrivial linear relation over $K$. Let $e$ be the smallest exponent with any nonzero coefficient. Divide the component at each $v\ne0$ by $\theta(v)^e$ and sum the components as vectors on the common row set. All terms with $j>e$ vanish by (4), since $1\le j-e<L_s$ for such a term. The terms with $j=e$ give the same nontrivial combination of the columns $M_s(0)$. This contradicts their independence. The dimension of the direct sum gives (3). $\square$

Including $v=0$ adds one unit of rank for each column, so the all-tag mean rank is at least $\sum_s 2^{-\min(d_s,k)}$. The argument also works with no columns.

## 3. Proof of Theorem 1

Use rows $y\in\mathbb F_2^b$ and columns $S\subseteq\{1,\ldots,b\}$. Define
$$
 M_{y,S}(v)=\prod_{i\in S}(\Phi_v(y))_i,
$$
with empty product one. For each fixed $y$ the degree in $v$ is at most $|S|$. At zero, identify $y$ with its support. The entry is then one precisely for $S\subseteq\operatorname{supp}(y)$. Ordering rows and columns by increasing size with the same tie order gives a triangular matrix with diagonal ones.

At every tag the rows are evaluations at the points of $A_v$, with repetitions. Distinct evaluations are independent since they form a subset of the rows of the invertible matrix at zero. Thus $\operatorname{rank}_K M(v)=|A_v|$. Applying (3) proves (1). Adding $2^b$ and dividing by $2^k$ gives the first inequality of (2). Replacing $\min(d,k)$ by $d$ gives the binomial expansion of $(1+1/2)^b$, with a strict decrease when $b>k$.

For $k\ge b$ take $f_j(y)=y_j e_j$ for the first $b$ coordinates, with $e_j$ the $j$th coordinate vector, and zero for the remaining functions. Each coordinate of $\Phi_v(y)$ is free if $v_j=0$ and forced to zero if $v_j=1$. Averaging the product of the coordinate image sizes over all tags gives $((2+1)/2)^b$. When $k\ge b$, the two right sides of (2) coincide and the zero tag has fixed size. This gives equality in (1) as well. $\square$

## 4. Two refinements

**Restriction of masks.** For any nonempty $Y\subseteq\mathbb F_2^b$, put $A_v(Y)=\Phi_v(Y)$ and $\gamma=\log_2(3/2)$. Then
$$
 2^{-k}\sum_v |A_v(Y)|\ge |Y|^\gamma.
 \tag{5}
$$

To see this, order the squarefree monomials by increasing degree and within each degree lexicographically by their bit vectors. Retain a monomial when its evaluation on $Y$ is independent of the earlier ones over $K$. The resulting family $\mathcal D$ of subsets has size $|Y|$ because the full evaluation matrix on $Y$ has that row rank. It is downward closed. In fact if the monomial on $S$ is a combination of earlier monomials, multiply by a variable $x_i$ outside $S$ and reduce $x_i^2=x_i$. Each term in the combination is still earlier than the monomial on $S\cup\{i\}$. For equal original degree, a term containing $i$ now wins by smaller degree and a term missing $i$ preserves the lexicographic order. This proves the assertion by successive additions.

Apply the lemma with rows in $Y$ and columns in $\mathcal D$. Repeated rows at $v$ bound the rank above by $|A_v(Y)|$, so the mean is at least $\sum_{S\in\mathcal D}2^{-|S|}$. This last sum is at least $|\mathcal D|^\gamma$ for every downward-closed family. Induct on the number of coordinates, with the empty family and dimension zero immediate. Splitting by the last coordinate and removing it yields two downward-closed families of sizes $a\ge c$ respectively, with the second included in the first. Induction gives $a^\gamma+c^\gamma/2$. If $c>0$, the function $(x+1)^\gamma-x^\gamma$ decreases on $x\ge1$ and equals $1/2$ at one. Use $x=a/c$ to get $a^\gamma+c^\gamma/2\ge(a+c)^\gamma$. For $c=0$ the inequality is equality. This proves (5).

**Linear blocks.** If all $f_j$ are linear over $\mathbb F_2$, let $r_v$ be the binary rank of $\Phi_v$. For every $0\le d\le b$,
$$
 2^{-k}\sum_v\binom{r_v}{d}\ge \binom bd 2^{-\min(d,k)}.
 \tag{6}
$$
Indeed, take the matrix of all $d$-row by $d$-column minors of the binary matrix of $\Phi_v$, indexed by row and column subsets. Its entries have degree at most $d$ in $v$ and the matrix at zero is the identity. Its rank is $\binom{r_v}{d}$, with the convention of zero for $d>r_v$. To verify this, invertible elementary row operations on the original matrix act by invertible row operations on the minors by multilinearity and alternation, and likewise for columns. For instance adding one row to another changes a minor involving only the receiving row of the two by adding the minor with that row replaced. A minor involving both is unchanged. Reduction to a diagonal matrix with $r_v$ ones gives the stated rank over either field. For $d=0$ use the single empty minor equal to one. The all-tag version of (3) gives (6).

Consequently for every real $q\ge1$,
$$
 2^{-k}\sum_v q^{r_v}\ \ge\ \big((1+q)/2\big)^b.
 \tag{7}
$$
Multiply (6) by $(q-1)^d$, sum and use the binomial theorem. The same coordinate construction attains (7) for $k\ge b$. The proof of this refinement uses the linearity hypothesis.

## 5. Consequence for direct enumeration

Here is a precise application inspired by the direct option in [the two-weight counting model, Section 2](https://github.com/Layr-Labs/doubly-efficient-pir/blob/4b07c15011aeac910407cf96be1b990630f288dc/submission/proof.md). We specify the count independently.

Let $m=h_0+h+N$ tend to infinity through integer dimensions with $h_0\ge0$, $h,N\ge1$, and $h\ge(m-N)/2-o(m)$. Split $N$ into positive block lengths $b_i$. In each block fix functions as in Section 1 with tag length $k_i\ge1$. Draw independent uniform binary $k_i$-by-$h$ matrices $G_i$, after fixing the blocks and functions. Define
$$
 W=2^N+2^{h_0+h}\sum_{u\in\mathbb F_2^h\setminus\{0\}}\prod_i |A^{(i)}_{G_i u}|.
 \tag{8}
$$
The first term charges projection. The second enumerates all $2^{h_0}$ outer labels, all $2^h$ hidden positions and all possible block outputs for each nonzero tag, with repetitions across tags charged separately. Product image sizes correspond to allowing all combinations of block masks.

The infimum of the limiting upper rates $m^{-1}\log_2\mathbb E W$ in (8) is
$$
 \alpha_{\rm dir}=\frac{3}{5-2\gamma},\qquad \gamma=\log_2(3/2).
 \tag{9}
$$
Indeed, for each fixed nonzero $u$, the block tags $G_i u$ are independent and uniform since each independent row has uniform inner product with $u$. Their values include zero. No independence across different $u$ is needed. By (2) and linearity of expectation,
$$
 \mathbb E W\ge 2^N+2^{h_0+h}(2^h-1)(3/2)^N.
$$
Writing $x=N/m$, the rate is at least the larger of $x$ and $\frac32(1-x)+\gamma x-o(1)$, since $2^h-1\ge2^{h-1}$. The increasing and decreasing lines intersect at (9), proving the lower bound even for the limiting lower rate. Conversely take $N=\alpha_{\rm dir}m+O(1)$, split the remainder as evenly as possible with $h\ge h_0$, and use single-bit blocks with $k_i=b_i=1$ and $f_1(y)=y$. The displayed bound on $\mathbb E W$ is an equality, and the two terms have the same limiting exponent. This proves (9).

**Scope.** This theorem settles the mean over all block tags and bounds the punctured sum separately. It leaves open further savings from sharing values across tags, selecting particular matrices below the average, exploiting overlaps between untagged images or using interpolation in place of direct enumeration. It is not a general PIR lower bound. No new protocol, six-resource guarantee, numerical score or acceptance of earlier submissions is asserted.

Developed with OpenAI Codex (GPT-6). The provenance links identify the originating question and the counting convention. All mathematical arguments are given here.
