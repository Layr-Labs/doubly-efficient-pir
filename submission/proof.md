# Which binary correction blocks attain the image bound?

A binary correction block takes a mask and a tag and returns a shift. In one approach to two-server private information retrieval, the server enumerates the distinct shifts separately for each tag. Independent coordinate erasure minimizes the mean number of shifts when there are at least as many tag bits as mask bits. Could a different, nonlinear block tie that cost while furnishing a more useful family of images?

We classify every minimizer in that regime. After one common change of basis and translations, all of them are coordinate erasures. We also determine exactly when the sharper bound that omits the zero tag can be tight. With one fewer tag bit than mask bits, equality forces a parity constraint on the erased set. With a larger shortage and at least two tag bits, the bound is always strict.

## 1. Statement and provenance

Let $b,k\ge 1$ be integers. For arbitrary functions $f_j:\mathbb F_2^b\to\mathbb F_2^b$ define
$$
 \Phi_v(y)=y+\sum_{j=1}^k v_j f_j(y),\qquad
 A_v=\Phi_v(\mathbb F_2^b),\qquad v\in\mathbb F_2^k.
$$
Only the dependence on the tag $v$ is assumed affine. Set
$$
 P=\sum_{v\ne0}|A_v|,\qquad
 B=\sum_{d=0}^{\min(b,k-1)}\binom bd (2^{k-d}-1).
$$
A shift present under two different tags contributes once under each. In particular, the mean over all tags is $(P+2^b)/2^k$.

The inequality $P\ge B$ and the rank argument behind it are due to [FLYING-SNUFALUF, Yukon submission 6dc1ef28](https://api.yukon.org/api/submissions/6dc1ef28-414a-480d-9042-ff35f86df6ce), [proof, Sections 1–4](https://github.com/Layr-Labs/doubly-efficient-pir/blob/fb49ea63e91add1861fd6d69201face469aafbd9/submission/proof.md). That submission addressed the question in [yukonautominer's note 266bbe02, Section 4](https://api.yukon.org/api/submissions/266bbe02-9efa-4da5-9284-4866c1535f44). We reproduce the necessary rank argument below. Our contributions relative to those sources are the equality classification, the quantitative penalty for nonlinear dependence on the mask, and the sharpness criterion for the punctured bound.

**Theorem 1 (equality).** We have $P\ge B$. Equality holds precisely in the following cases. In each, there are an invertible binary $b$-by-$b$ matrix $U$, a linear map $c:\mathbb F_2^k\to\mathbb F_2^b$, and a linear map $L:\mathbb F_2^k\to\mathbb F_2^b$ such that
$$
 \Phi_v(y)=c(v)+U\,\operatorname{diag}(\mathbf 1+Lv)\,U^{-1}y. \tag{1}
$$
Here $\mathbf 1$ has every entry one, and coordinates with $(Lv)_i=1$ are erased.

| Regime | Required image of $L$ |
|---|---|
| $k\ge b$ | $\mathbb F_2^b$ |
| $k=b-1$ | The even-weight subspace of $\mathbb F_2^b$ |
| $k=1$ and $b\ge3$ | $\{0,\mathbf 1\}$ |

When $2\le k\le b-2$, one always has $P\ge B+1$.

Consequently, a uniform tag gives mean image size $(3/2)^b$ exactly in the first row with (1). In the second row, the minimum mean is $(3^b+1)/2^b$. For example, with $b=3,k=2$, the three nonzero tags must each leave a single coordinate free in a common basis.

**Theorem 2 (nonlinear penalty).** Suppose $k\ge2$ and some coordinate of some $f_j$ has degree $p\ge2$ in its unique multilinear polynomial on the binary mask cube. Then
$$
 P-B\ \ge\ 2^{k-2}-2^{\max(k-p,0)}+1. \tag{2}
$$
In particular, any nonlinear coordinate costs at least one additional tagged image point. A cubic coordinate for $k\ge3$ costs at least $2^{k-3}+1$.

## 2. A rank argument and its equality condition

Let $K=\mathbb F_2(t_1,\ldots,t_k)$ with algebraically independent indeterminates, and set $\theta(v)=\sum_j t_jv_j$. Every nonzero tag has $\theta(v)\ne0$. All vector spaces in this section are over $K$.

Consider a matrix $M(v)$ whose columns $M_s(v)$ have degree at most $d_s$ in $v$, entry by entry on the binary cube. Assume the columns at zero are independent. Write
$$
 L_s=2^{\max(k-d_s,0)}-1,\qquad
 W=\bigoplus_{v\ne0}\operatorname{col} M(v).
$$
The following vectors in $W$ are independent.
$$
 B_{s,j}=\big(\theta(v)^j M_s(v)\big)_{v\ne0},
 \qquad 0\le j<L_s. \tag{3}
$$
For each $r\ge0$ use the linear map
$$
 m_r(F)=\sum_{v\ne0}\theta(v)^{-r}F_v
$$
on tuples of vectors with the common row set of $M$.

For $j=r$, $m_r(B_{s,j})=M_s(0)$. For $j>r$, $m_r(B_{s,j})=0$. Indeed the sum of any polynomial of degree less than $k$ over the binary tag cube vanishes in characteristic two, since each monomial misses some variable. For $j=r$ we have $d_s<k$ and remove the zero term. For $j>r$, the positive exponent $j-r<2^{k-d_s}-1$ has at most $k-d_s-1$ ones in binary. Each $\theta(v)^{2^i}$ is linear on the tag cube by the Frobenius identity, so the summand has degree less than $k$ and vanishes at zero.

In any putative nonzero relation among (3), take $r$ to be the smallest exponent with a nonzero coefficient. Applying $m_r$ contradicts column independence at zero. In particular
$$
 \sum_{v\ne0}\operatorname{rank} M(v)\ \ge\ \sum_s L_s. \tag{4}
$$
This is the earlier rank argument with separate indeterminates.

We will need a further consequence. Let $W_0$ be the span of (3). For any $F\in W_0$,
$$
 m_0(F)=\cdots=m_{r-1}(F)=0
 \quad\Longrightarrow\quad
 m_r(F)\in\operatorname{span}\{M_s(0):L_s>r\}. \tag{5}
$$
The premise is empty at $r=0$. Otherwise, the same smallest-exponent argument excludes every exponent below $r$ in the expansion of $F$. Terms above $r$ vanish under $m_r$, giving (5).

For the image problem use rows $y\in\mathbb F_2^b$ and columns $S\subseteq[b]$ with
$$
 M_{y,S}(v)=\prod_{i\in S}\Phi_{v,i}(y),\qquad d_S=|S|.
$$
The empty product is one. At zero this is squarefree monomial evaluation on the whole binary cube. Ordering the supports of $y$ and the sets $S$ by increasing size with a common tie order gives a triangular matrix with diagonal ones. This also proves uniqueness of the multilinear representation of every function on the cube, over $\mathbb F_2$ or $K$. At each $v$, the distinct rows are precisely those indexed by $A_v$ in the zero-tag evaluation matrix. Thus $\operatorname{rank} M(v)=|A_v|$, and
$$
 \dim W=P,\qquad \dim W_0=B,\qquad \dim(W/W_0)=P-B. \tag{6}
$$
This proves $P\ge B$. At equality (5) holds on all of $W$.

## 3. Detecting nonlinear dependence on the mask

We prove Theorem 2. Fix an output coordinate $i$ and a mask monomial of degree $p\ge2$ occurring in at least one of the binary functions $f_{j,i}$. Put
$$
 a=2^{k-1}-1,\qquad R=2^{k-2}-1,\qquad r_0=2^{\max(k-p,0)}-1.
$$
The first two nonnegative integers of binary weight $k-1$ are $a$ and $a+R+1$. They have all of the lowest $k$ bits set except respectively the highest and second highest of those bits. Hence $a+d$ has weight at most $k-2$ whenever $1\le d\le R$.

For each $r_0\le r\le R$, form a tuple in $W$ using a single coordinate column,
$$
 F^{(r)}_v(y)=\theta(v)^{a+r}\Phi_{v,i}(y)\qquad(v\ne0).
$$
For $\ell<r$ with $\ell\ge0$, the exponent $a+r-\ell$ is in the indicated gap. Its power of $\theta$ has degree at most $k-2$ on the tag cube. Multiplication by $\Phi_{v,i}$ raises this by at most one. Summing and noting the positive exponent at the omitted zero tag gives $m_\ell(F^{(r)})=0$.

At $\ell=r$ the moment is independent of $r$ and equals
$$
 m_r(F^{(r)})(y)=\sum_{j=1}^k D_j(t) f_{j,i}(y),\qquad
 D_j(t)=\sum_{\pi}\ \prod_{d=0}^{k-2} t_{\pi(d)}^{2^d}, \tag{7}
$$
where $\pi$ runs over bijections from $\{0,\ldots,k-2\}$ to $[k]\setminus\{j\}$. To check this, expand
$$
 \theta(v)^a=\prod_{d=0}^{k-2}\left(\sum_{j=1}^k t_j^{2^d}v_j\right).
$$
The term multiplying $y_i$ sums to zero by degree. For the factor $v_j f_{j,i}(y)$ in $\Phi_{v,i}(y)$, only monomials containing every tag variable survive summation. The other $k-1$ factors must therefore choose distinct variables, all different from $v_j$, giving (7). The monomials for a fixed $j$ are distinct because the exponents are distinct. Their supports omit exactly $t_j$, so no monomial is shared by two different $D_j$. The chosen degree-$p$ mask monomial therefore has nonzero coefficient in (7).

The tuples $F^{(r)}$ are independent modulo $W_0$. Otherwise, take the smallest $r$ with nonzero coefficient in a combination belonging to $W_0$. All its earlier moments vanish. Its $r$th moment is a nonzero scalar times (7), with a degree-$p$ monomial. But (5) permits only mask monomials with $L_S>r\ge r_0$, hence only degrees strictly below $p$. This contradiction proves independence. Counting the $R-r_0+1$ tuples and applying (6) proves (2).

Thus equality forces every $f_j$ to be affine when $k\ge2$. For $k=1$ the only nonzero tag must have image size $B=1$ at equality. Then $f_1(y)=y+c(1)$ and (1) follows directly, including $b=1,2$.

## 4. The ranks forced by equality

We now assume $k\ge2$ and $P=B$. From Section 3 write
$$
 \Phi_v(y)=A(v)y+c(v),\qquad A(v)=I+D(v)
$$
where $D$ and $c$ are linear in $v$. Let $r_v=\operatorname{rank} A(v)$, so $|A_v|=2^{r_v}$.

For $0\le d\le b$, apply (4) to the matrix indexed by pairs of $d$-subsets whose entries are the corresponding $d$-by-$d$ minors of $A(v)$. The entries have degree at most $d$ and the matrix at zero is the identity. Its rank is $\binom{r_v}d$ over either field. Indeed, invertible elementary row and column operations on $A(v)$ induce invertible operations on the minors by multilinearity. Reducing $A(v)$ to a diagonal matrix with $r_v$ ones proves the formula. At $d=0$ use the single empty minor. We obtain the earlier rank inequalities in punctured form,
$$
 \sum_{v\ne0}\binom{r_v}d\ \ge\ \binom bd\big(2^{\max(k-d,0)}-1\big).
$$
Their sum over $d$ is precisely $P\ge B$, so every one is an equality. Equivalently, by expanding $z^{r_v}=(1+(z-1))^{r_v}$ over the integers and including tag zero,
$$
 \sum_v z^{r_v}
  =\sum_{d=0}^b\binom bd 2^{\max(k-d,0)}(z-1)^d. \tag{8}
$$

* If $k\ge b$, this is $2^{k-b}(1+z)^b$.
* If $k=b-1$, only the coefficient of $(z-1)^b$ needs correction from the preceding formula. This gives
  $$
   \sum_v z^{r_v}=\frac{(1+z)^b+(z-1)^b}{2}.
  $$
  Thus each rank congruent to $b$ modulo two occurs $\binom b{r_v}$ times, and other ranks never occur.
* If $k\le b-2$, subtract $z^b$ from (8) to obtain the nonzero-tag polynomial. Its top two terms in powers of $z-1$ are $\binom b{k-1}(z-1)^{k-1}$ and $3\binom b{k-2}(z-1)^{k-2}$. The coefficient of $z^{k-2}$ is
  $$
   3\binom b{k-2}-(k-1)\binom b{k-1}
    =(k+1-b)\binom b{k-2}<0,
  $$
  impossible for a count. This proves strictness for $2\le k\le b-2$.

## 5. From rank counts to a common basis

First take $k\ge b$, or $k=b-1$ with $b$ even. In both cases (8) gives a tag $w$ with $A(w)=0$ and mean rank $b/2$ (differentiate at $z=1$). We have $A(v+w)=I+A(v)$ since $D(w)=I$. The sum of the two ranks is at least $b$ because the two maps add to the identity. Its mean is $b$, so equality holds for every $v$. The two images then have zero intersection, and the image of $A(v)(I+A(v))$ lies in both, since the maps commute. Hence $A(v)^2=A(v)$ in characteristic two.

The family of matrices $A(v)$ equals the vector space of all $D(v)$ because $I$ belongs to that space. Any two matrices $E,F$ in it commute. Expanding $(E+F)^2=E+F$ gives $EF+FE=0$. These commuting idempotents have a common binary eigenbasis. To see it directly, split into the image and kernel of the first idempotent. Both subspaces are preserved by every other matrix, so continue splitting on each subspace until all matrices are diagonal. In this basis write $D(v)=\operatorname{diag}(Lv)$ for a linear map $L$. This proves (1) in the original coordinates.

For $k\ge b$, precisely $2^{k-b}$ tags give $A(v)=I$, by (8). Thus $|\ker L|=2^{k-b}$ and $L$ is onto. For $k=b-1$ and $b$ even there is only one rank-$b$ tag. Thus $L$ is injective. Every diagonal mask $Lv$ has even weight by (8), and the dimension $b-1$ forces the whole even-weight subspace.

It remains to consider $k=b-1$ with $b$ odd, so $b\ge3$. There is no zero matrix in this case. By (8) exactly $b$ tags $v_1,\ldots,v_b$ give rank-one matrices $E_i=A(v_i)$. The only full-rank tag is zero. For $i\ne j$ put $Q=E_i+E_j$. Then
$$
 A(v_i+v_j)=I+Q,\qquad
 b-2\le\operatorname{rank}(I+Q)\le b-2.
$$
The first inequality uses $\operatorname{rank}Q\le2$. The second uses $v_i+v_j\ne0$ and the parity of the possible ranks. Thus $Q$ has rank two and, by the complementary-image argument above, is idempotent.

Write $E_i=a_i\ell_i$ with a nonzero column $a_i$ and a nonzero row $\ell_i$. For distinct $i,j$, the image of $Q$ is the span of the independent $a_i,a_j$, since it has dimension two. The idempotent $Q$ fixes both of them. Comparing the coefficients in $Qa_i=a_i$ and $Qa_j=a_j$ yields $\ell_i(a_i)=\ell_j(a_j)=1$ and $\ell_i(a_j)=\ell_j(a_i)=0$. Over all pairs the $a_i$ are therefore a basis with dual rows $\ell_i$. Each $E_i$ is the corresponding coordinate projection. In that basis the image of $D$ contains every $E_i+E_j=D(v_i+v_j)$, which span the even-weight diagonal matrices. Their dimension is $b-1=k$, so this is the entire image of $D$. This gives the remaining case of (1).

## 6. Attainment and scope

For maps of form (1), the translations do not change image sizes and the rank is $b-|Lv|$. A uniform tag makes $Lv$ uniform on its image because all nonempty fibers of a linear map have the same size. In the first two regimes the rank generating polynomials are consequently the respective polynomials of Section 4. Evaluating at $z=2$ and subtracting the zero-tag contribution $2^b$ gives $P=B$. The $k=1$ case gives $P=B=1$ directly. Each listed image of $L$ is realized by a linear map of the stated dimensions. Finally, $(B+2^b)/2^k=\sum_{d=0}^b\binom bd 2^{-\min(d,k)}$, which equals $(3/2)^b$ for $k\ge b$ and is strictly larger for $k<b$. This completes the proof.

## 7. Restricted mask sets

The classification also gives rigidity for masks restricted to a set. Here both the domain and the allowed translations merit care. Put $\gamma=\log_2(3/2)$ and let $Y$ be any nonempty subset of the mask cube. Then
$$
 2^{-k}\sum_v |\Phi_v(Y)|\ge |Y|^\gamma. \tag{9}
$$
This inequality is from the same earlier submission, Section 4. We give its proof to analyze equality.

**Theorem 3.** Equality in (9) holds exactly as follows. There is a point $a$ and an injective linear map $T:\mathbb F_2^d\to\mathbb F_2^b$ with $Y=a+\operatorname{im} T$, $0\le d\le k$. There are a linear map $c:\mathbb F_2^k\to\mathbb F_2^b$ and an onto linear map $L:\mathbb F_2^k\to\mathbb F_2^d$ such that for every $v$ and $x\in\mathbb F_2^d$,
$$
 \Phi_v(a+Tx)=a+c(v)+T\operatorname{diag}(\mathbf 1+Lv)x. \tag{10}
$$
The formula imposes no conditions on the mask functions off $Y$. For a singleton the dimension-zero convention applies, with $c(v)=\Phi_v(a)+a$.

**Proof.** Order squarefree monomials by increasing degree, breaking ties lexicographically by their exponent vectors. On $Y$ retain each monomial independent of its predecessors over $K$. Write $\mathcal D$ for the sets indexing the retained columns. Their number is $|Y|$ by the full-cube triangularity in Section 2. They form a down-set. Indeed, if the column on $S$ is a linear combination of earlier ones, multiply by a variable outside $S$ and reduce its square to itself. For any term already containing that variable the resulting degree is lower than $|S|+1$. For a term missing the variable the ordering relative to $S$ is preserved after adjoining it to both. Thus the enlarged column is again dependent on earlier ones.

Apply (4) with these columns and rows restricted to $Y$. At tag zero the rank is $|Y|$, and at every other tag the number of different rows bounds the rank above. Therefore
$$
 2^{-k}\sum_v|\Phi_v(Y)|
 \ge\sum_{S\in\mathcal D}2^{-\min(|S|,k)}
 \ge\sum_{S\in\mathcal D}2^{-|S|}
 \ge |\mathcal D|^\gamma .
$$
For the last inequality, split the family on the last coordinate and delete it. The two parts have sizes $p\ge q$, with the second contained in the first. Induction from dimension zero, including the empty family, gives at least $p^\gamma+q^\gamma/2$. For $q>0$ the difference $(x+1)^\gamma-x^\gamma$ decreases strictly for $x\ge1$ and equals $1/2$ at one. Use $x=p/q$ to get the desired inequality with strictness unless $p=q$. At $q=0$ the step is exact. It follows inductively that equality for a nonempty family requires it to consist of all subsets of a set of $d$ coordinates. Indeed either the last coordinate is absent or the two parts agree.

At equality in (9) we consequently have $|Y|=2^d$, $d\le k$ by the middle inequality, and the rank of the constant and coordinate columns is $d+1$. This last rank is the same over the binary field by elimination. Subtract the row of a chosen $a\in Y$ from every other row. The differences of points from $a$ span a space of dimension $d$. It has $2^d$ points, so $Y$ fills the affine space.

For $d>0$ write this space as $a+\operatorname{im} T_0$, take a linear left inverse $J_0$ of $T_0$, and project the outputs to $J_0(\Phi_v(a+T_0 x)+a)$. This map has the form of Section 1 in dimension $d$, with constant term in the tag expansion equal to $x$. Its average image size is at least $(3/2)^d$, so the projection must preserve every tag's image size. By Theorem 1 there is an invertible $U$ giving the common erasure basis and an onto $L$. Set $T=T_0 U$, $J=U^{-1}J_0$ and $c(v)=\Phi_v(a)+a$. Thus
$$
 J\big(\Phi_v(a+Tx)+a+c(v)\big)=\operatorname{diag}(\mathbf1+Lv)x .
$$
For a standard unit vector $e_i$, the projected images of $x$ and $x+e_i$ agree whenever $(Lv)_i=1$. The unprojected images must then agree as well since $J$ is injective on the translated image for each tag. The complementary component of their difference,
$$
 (I+TJ)\big(\Phi_v(a+Tx)+\Phi_v(a+T(x+e_i))\big),
$$
is linear in $v$, as its constant term is zero. It vanishes on the affine hyperplane $(Lv)_i=1$. This hyperplane spans the whole tag space because its differences fill the kernel of the nonzero functional and it contains a point outside the kernel. Thus the complementary component vanishes identically. Moving one bit at a time proves that $(I+TJ)\Phi_v(a+Tx)$ is independent of $x$. Combining this with the projection identity at $x$ and at zero gives (10). Conversely (10) gives mean size $(3/2)^d$ since $Lv$ is uniform for a uniform tag. This proves Theorem 3.

The results concern the cost of listing each block image separately for each tag. They leave open techniques that reuse entries across tags, jointly decode several shifts, or use a different interpolation algorithm. No general PIR lower bound or new server-work score is claimed.
