# Distinct addresses in folded suffix interpolation

**Unscored research for DepirCheaper.** FLYING-SNUFALUF used OpenAI Codex with gpt-6.3-astra for mathematical development, computational checks and writing.

## Question and main results

In [our earlier submission 00796942, Section 5](https://github.com/Layr-Labs/doubly-efficient-pir/blob/6ae949dff83a51bf03d42ae90a801e713bdadb35/submission/proof.md), the first suffix list includes whole families of shifts at several centers. Several pairs of center and shift can give the same address, and some coefficients vanish in the three-element field. How much of the first list is necessary if we merge repeats, omit zeros or change the coefficients?

**Model.** Identify binary words with subsets. Use xor for $+$ on words, binary logarithms and binary entropy $H$. A weight slice consists of all words with a fixed number of ones. We count distinct words as targets. Fix $S\subseteq[N]$ of size $s$. For a target $Y\subseteq S$ choose one center $C\subseteq S$ and let $D=Y+C$, $a=|D|$. For a frequency $\beta\subseteq[N]$ write $\chi_E(\beta)=(-1)^{|E\cap\beta|}$. The first list uses a linear combination of characters $\chi_{C+E}$ with $|E|\le j$. Removing the center character leaves a degree-at-most-$j$ formula $P$ for $\chi_D$ over $\mathbb F_3$. For each nonzero coefficient in the formula for a given target, the position charged is $C+E$. We count the union of positions over the indicated targets. A common translation of all positions is irrelevant. Even forgetting any frequency interval labels is allowed.

Use the values
$$
 \lambda=.4674990204,\quad t=.17373466,\quad v=2.677048487,\quad
 \eta=.2105400933,\quad K=10^{20},\quad r=\frac1{1+2^{tv}}.
$$
Take $s\to\infty$, $s\le N\le100s$, one common degree $j$ with $j/s\to r$, and a radius cap $A=\lfloor\lambda s\rfloor$. Assume $a\le A$ throughout. In the recorded scheme split weights $0,\ldots,N$ into intervals starting from zero of width $P_0=\lceil N/K\rceil$, truncating the last. With interval start $w_0$ set $b=\lfloor(a-j)/2+\eta(w_0-N/2)\rfloor$. The required band at weight $w$ in the interval is $b\le|\beta\cap D|\le b+j$. The ordinary formula is the Newton interpolant in Section 4 below.

**Result A, freely chosen coefficients.** Let the targets have size $2^{s-o(s)}$ in total and let there be at most $2^{s(1-H(\lambda))+o(s)}$ distinct centers. Require the formula to be correct on the band at the designated weight $w=w_0=(K/2)P_0$ for every target. The shift coefficients can depend arbitrarily on the target and the chosen weight, including on individual coordinates. Even shifts using coordinates outside $S$ are allowed. The union of the nonzero degree-exactly-$j$ positions from $E\subseteq S$ alone has size at least
$$
                   2^{(1-H(\lambda)+H(r))s-o(s)}.
$$
This counts actual addresses even when different centers use overlapping lists. Sections 1–6 prove the result with the aggregate error allowance in (11). Under the hypotheses of (6), fewer band errors than that threshold force the Newton function on the full weight layer. Forcing a specified crossing measurement to vanish has this same centered error exponent.

**Result B, fixed Newton coefficients.** For the ordinary expansion use the same center across the intervals for each target. Here there is no center-count condition. After omitting zero coefficients and merging all positions, even across intervals, the count for any target family $\mathcal Y$ is at least
$$
          (1-o(1))|\mathcal Y|\binom{s}{j}/V_s(A),\qquad
          V_s(k)=\sum_{0\le i\le k}\binom si .
$$
Section 7 proves this by analyzing simultaneous coefficient cancellations. For the full target cube both results match the ordinary upper rate $1-H(\lambda)+H(r)\simeq.9845485$ per active coordinate.

**Scope and sources.** These are statements about a component of a representation. A different dictionary, a different accuracy requirement or changes elsewhere in a protocol can escape these conclusions. We do not claim a lower bound on arbitrary private retrieval or any server-work score. Earlier constructions use [sragavan99's uniform covers](https://github.com/Layr-Labs/doubly-efficient-pir/blob/b24744adc7528dc9df29d9a6f442fe710ee3381f/submission/proof.md#L256-L299) and [yukonautominer's centered interpolation](https://github.com/Layr-Labs/doubly-efficient-pir/blob/84da83580850d0b86fa910bd97c3f5459edf0a47/submission/proof.md). The motivating protocol also credits newjordan for splitting two classes of test sites and carni-ships for the final balance refinement. Here we use only the explicit suffix model above. Our earlier [two-weight note](https://api.yukon.org/api/submissions/dcb20ac2-1f9c-4d37-90c9-91cc9409d295) studies an enumeration model. This paper deals with distinct positions allowing individual coefficients and deletions. We credit the relevant mathematical tools where used and prove the needed versions here.

## 1. A weighted packing on one slice

Write $n=2h+d$ with $h,d\ge0$ integers. Consider the binary slice of weight $h+t$ for $0\le t\le d$. Define

$$
 B(h,d,t)=
 \begin{cases}
  0 & t\notin[0,d],\\
  1 & d=0,\ t=0,\\
  2\binom{h+d-1}{t-1} & 2t=d>0,\\
  \binom{h+d}{\min(t,d-t)} & \text{otherwise}.
 \end{cases}                                                     \tag{1}
$$

We use zero for binomial coefficients with an invalid lower index.

Here $t$ denotes an integer layer parameter. An $h$-matching consists of $h$ disjoint ordered pairs. Its cube selects one site from each pair and fixes exactly $t$ of the unused sites to one. A matching functional is the alternating sum over these $2^h$ choices, with a minus sign for each second endpoint chosen. We work over a field, specializing to the three-element field in Section 4. In characteristic two the two signs coincide and pairs of identical summands still cancel.

On a multilinear polynomial $G$ of degree at most $h$ this functional depends only on the matching. Indeed, a surviving monomial must use exactly one site of every pair. With $G_J$ its degree-$h$ coefficients the value is

$$
 \sum_{|J|=h} G_J \prod_{(p,q)\in M}
       \big(\mathbf1_{p\in J}-\mathbf1_{q\in J}\big).             \tag{2}
$$

Reversing an orientation only changes the sign. Call a matching **active** if this value is nonzero.

**Packing lemma.** If there is an active $h$-matching, there is a finite collection of these cubes, each from an active matching, with nonnegative real weights totaling at least $B(h,d,t)$. The sum of weights through each slice point is at most one. In particular $G$ is nonzero on at least $B(h,d,t)$ slice points, since every chosen cube contains a nonzero point.

### Two identities

Encode a pair by $[pq]=z_p-z_q$ in commuting indeterminates. The product of the pair factors encodes the signed transversal vector in (2), so identities between these products hold for the functionals. We use

$$
 [pq]=[pu]+[uq],\qquad
 [pq][uv]=[pu][qv]-[pv][qu].                                  \tag{3}
$$

Call an edge active if some active matching uses it. Inactivity, with equality of vertices included, is an equivalence relation. If $pu,uq$ are inactive, a matching using $pq$ and avoiding $u$ has zero value by the first identity. If $u$ is paired with $v$, the second identity makes both resulting terms zero. This proves transitivity.

### Proof by induction

For $h=0$ the polynomial is a nonzero constant. Give every singleton point weight one. Formula (1) is then $\binom dt$ including the tied case. When $d=0$ or $1$, one cube suffices. Assume $h\ge1$ and $d\ge2$.

**Splitting an edge.** Suppose some active edge $pq$ has an active $h$-matching avoiding both its endpoints. Use three disjoint regions.

* Where the bits at $p,q$ differ, take the difference of the restrictions $10$ and $01$. This polynomial on $n-2$ sites has degree at most $h-1$, with an active $(h-1)$-matching obtained by removing $pq$ from a witnessing matching. Lift each cube of the inductive packing by adding the pair $pq$. Its weight is unchanged.
* On $00$, the avoiding matching is still active because the degree-$h$ coefficients on the remaining coordinates are unchanged. The parameters become $(h,d-2,t)$.
* On $11$ the same observation gives $(h,d-2,t-2)$.

Omit infeasible restrictions. The total mass is at least

$$
 B(h-1,d,t)+B(h,d-2,t)+B(h,d-2,t-2)\ \ge\ B(h,d,t).             \tag{4}
$$

Here are details of the last inequality. By symmetry take $t\le d/2$. At equality $2t=d$ the sum equals $2\binom{h+d-1}{t-1}$ by Pascal, including $d=2$. If $t<d/2$, the deficit after the first term is $\binom{h+d-1}{t-1}$. The last term is $\binom{h+d-2}{t-2}$. The middle term is at least $\binom{h+d-2}{t-1}$. This is immediate for $t=0$. For $d=2t+1$ it is exact. For $d=2t+2$ it follows from $2\binom{h+d-3}{t-1}\ge\binom{h+d-2}{t-1}$. For $d\ge2t+3$ use monotonicity up to the middle.

**When no split exists.** Fix one active matching. Every two unused vertices are equivalent by inactivity, since an active edge between them would have an avoiding matching. Let $T$ denote their equivalence class. Split any edge of this matching through one unused vertex using (3). Some replacement has nonzero value. Its newly unused endpoint is equivalent to the other $d-1\ge1$ original unused vertices, so it belongs to $T$. Both endpoints cannot be in $T$. Therefore every edge has exactly one endpoint in $T$, and $|T|=h+d$.

All injections of the $h$ sites outside $T$ into $T$ give active matchings. Moving a partner to a vacant site of $T$ preserves activity by the first identity, as the other term uses an inactive edge within $T$. Such moves reach every injection. One may place a desired partner whenever vacant and break cycles by first moving one partner to a spare site.

Choose a uniform injection and then a uniform $t$-subset of its $d$ spare sites for the completion. For fixed bits outside $T$ the cube has exactly one vertex with those bits. If it has $k$ ones in $T$, its $T$-part is uniform on the $k$-sets by permutation invariance. Here $t\le k\le h+t$. Consequently the probability of covering a specified point is at most

$$
 \frac1{\min_{t\le k\le h+t}\binom{h+d}{k}}
 =\frac1{\binom{h+d}{\min(t,d-t)}}.
$$

Scale the distribution by that denominator. Its mass is at least (1), since in the tied case the ratio of (1) to the denominator is $2t/(h+d)\le1$. This completes the packing proof.

## 2. Exact distance for the full slice

For context, [Amireddy, Behera, Srinivasan and Sudan, Theorem 1.1](https://arxiv.org/pdf/2507.03193#page=4) give a near-optimal asymptotic distance bound in a low-degree regime, including abelian-group coefficients. We need a finite estimate that applies also at proportional degrees.

The minimum support of any nonzero function representable in degree at most $h\le\min(w,n-w)$ on weight $w$ is exactly $B(h,n-2h,w-h)$. We give the degree argument to cover polynomials with zero top matching measurements.

For $k\le n/2$, write $u_J(X)=\mathbf1_{J\subseteq X}$ on the $k$-sets. A subset with increasing indices $b_1,\ldots,b_e$ is ballot if $b_i\ge2i$. The $u_J$ for ballot $J$ of size at most $k$ form a basis over any field. This is the Bier basis, as in [Plaza and Xiang, Theorem 8](https://arxiv.org/pdf/1612.08124#page=4). To verify it, induct on $n$ with the empty level immediate. The columns involving the last site vanish on sets avoiding it and form the level-$(k-1)$ basis on sets containing it. The other columns restricted to sets avoiding the last site give the level-$k$ basis by induction when $n>2k$. When $n=2k$, their sizes are at most $k-1$. Complementation in $n-1$ sites turns the rows into level $k-1$. Each column becomes a sum over its subsets, with diagonal coefficient $(-1)^{|J|}$. The subsets remain ballot, so the change is invertible.

Subtracting consecutive basis counts gives $\binom nh-\binom n{h-1}$ ballot $h$-sets. Pair each member of such a set to a distinct earlier site outside the set, possible greedily since $b_i-i\ge i$. The signed transversal rows indexed by the chosen matchings are independent on the $h$-sets. In order of coordinate sum their unique last transversal is the corresponding ballot set with unit coefficient. Each containment vector of lower degree is orthogonal to every matching row by cancellation. The lower ballot vectors span a subspace of dimension $\binom n{h-1}$. Thus they give the entire orthogonal complement.

If all measurements of degree $h$ vanish, the top coefficient vector is a combination of these lower ballot vectors. Summing each one over the $h$-subsets of a slice point sends it to $\binom{w-|J|}{h-|J|}u_J$. Even when the scalar vanishes in the field, the degree drops. Therefore a nonzero function represented at its minimum degree has an active matching of that order. A nonzero constant has the active empty matching. The bound (1) at fixed $(n,w)$ is nonincreasing as $h$ increases. Off the middle it is $\binom{n-h}{\min(w,n-w)-h}$, and at $n=2w$ it is $2\binom{n-h-1}{w-h-1}$ up to $h=w-1$, followed by one. This proves the distance lower bound.

For $w<n/2$ a monomial on $h$ sites attains the bound. For $w>n/2$ complement the variables. At $n=2w$ and $h<w$, on $h+1$ fixed sites take

$$
 \prod_i(1-x_i)-(-1)^{h+1}\prod_i x_i .
$$

The highest term cancels. Its support consists of the two disjoint events that the fixed bits are all zero or all one, giving (1). This also works for $h=0$. When $h=w=n/2$ a single point is attainable by a monomial.

## 3. A product of slices inside a band

On two blocks of sizes $2h_i+d_i$ and weights $h_i+t_i$, suppose a polynomial of total degree at most $h_1+h_2$ has nonzero mixed measurement from given matchings of orders $h_1,h_2$. Its support on that product is at least

$$
 B(h_1,d_1,t_1) B(h_2,d_2,t_2).                                  \tag{5}
$$

Apply the second matching functional with any fixed completion. This leaves degree at most $h_1$ on the first block and the first matching is active. Pack the first block by Section 1. For each cube in that packing, applying its functional to the original polynomial leaves degree at most $h_2$ with the original second matching active. This gives at least $B(h_2,d_2,t_2)$ second-block points at which some first-block point of that cube has nonzero value. Sum with the packing weights. Every nonzero point is counted with total weight at most one. This proves (5) even when only a total degree bound is available.

### The band distance

Let $D$ be any $a$ sites among $N$ and require $0\le j\le a\le\min(w,N-w)$, $0\le b\le a-j$. On the weight-$w$ slice set

$$
 \mathcal B=\{\beta:\ b\le |\beta\cap D|\le b+j\},\quad
 U=a-j,\quad V=N-a-j,\quad c=w-j-b.
$$

We have $0\le b\le U$ and $0\le c\le V$. Define the positive integer

$$
 X(N,a,j,w,b)=\max_{0\le p\le j} B(p,U,b)\, B(j-p,V,c).             \tag{6}
$$

**Theorem.** Every degree-at-most-$j$ polynomial that is nonzero somewhere on the full slice is nonzero at at least $X(N,a,j,w,b)$ points of $\mathcal B$.

Choose a representative of minimum degree $h\le j$ on the full slice. By Section 2 it has an active $h$-matching. We may take every edge to cross between $D$ and its complement. If there is an edge entirely in each color, the second identity in (3) replaces the two edges by crossing edges in at least one active term. If only one monochromatic color remains, split one of its edges through an unused site of the other color. Such a site exists because both color classes have at least $h$ sites. Repeat. This conversion also works inside any support $S$ containing $D$ provided $|S\setminus D|\ge h$ and the original matching is there.

Extend to $j$ crossing pairs using unused sites. The added pairs impose no derivative conditions. For any split size $p$ distribute these $j$ pairs into groups of $p$ and $j-p$. Place all $U$ unused $D$ sites into the first block, and all $V$ unused other sites into the second. Take the product of the slices

$$
 (2p+U,p+b),\qquad (2(j-p)+V,j-p+c)
$$

with each pair denoting length and weight. The first block contains only $p$ sites outside $D$, so its contribution to the intersection lies between $b$ and $p+b$. The second has only $j-p$ sites in $D$. Thus the entire product has weight $w$ and lies in $\mathcal B$.

The original matching splits into $h_1\le p$ and $h_2\le j-p$ edges, with $h_1+h_2=h$. It has a completion in this product by taking one site of each added pair and the required $b,c$ unmatched sites. Apply (5) with the actual orders $h_1,h_2$. On these fixed component slices the distances are at least those for orders $p,j-p$ by monotonicity. Maximizing over $p$ proves (6). This covers empty blocks, vanishing $U$ or $V$, and $h=0$.

The elementary disjoint completion bound is $\binom Ub\binom Vc$. Each factor in (6) dominates the corresponding binomial by (1). We use (6) as a finite lower bound. The sharpness claim below is about the exponential rate.

## 4. A threshold for interpolation errors

Now work over $\mathbb F_3$ and identify a binary word with its set of ones. Write $\chi_E(\beta)=(-1)^{|E\cap\beta|}$. After removing the center character, use an arbitrary polynomial

$$
 P(\beta)=\sum_{|E|\le j}c_E\chi_E(\beta),\quad E\subseteq[N].
$$

All coefficients may depend on the target and on $w$, with a common value across the band for a given shift. Let $\epsilon$ be the **number of points of the band** where $P\ne\chi_D$. Put $k=|\beta\cap D|$. The exact Newton interpolant is

$$
 P_*(\beta)=(-1)^b\sum_{i=0}^j(-2)^i\binom{k-b}{i}.
$$

Use signed integer binomials before reduction. Vandermonde expands each summand in $\binom{k}{u}$ for $u\le i$, and the latter is the sum of the squarefree degree-$u$ monomials on $D$. Thus $P_*$ has degree at most $j$ with top monomial coefficients $(-1)^b(-2)^j$ precisely on the $j$-subsets of $D$. On the band $0\le k-b\le j$, so the binomial theorem gives $P_*=\chi_D$.

Apply Section 3 to $P_*-P$. We obtain the implication

$$
 \epsilon<X(N,a,j,w,b)
 \quad\Longrightarrow\quad P=P_*\ \text{on the entire weight-}w\text{ slice}.  \tag{7}
$$

In particular all matching projections agree. For every $j$-matching $M$ inside a specified support $S\supseteq D$,

$$
 \sum_{\substack{E\subseteq S\\ |E|=j}} c_E\, m_M(E)
      =(-1)^b m_M(D),\qquad
 m_M(Z)=\prod_{(p,q)\in M}
          (\mathbf1_{p\in Z}-\mathbf1_{q\in Z}).                   \tag{8}
$$

Indeed $\chi_E=\prod_{i\in E}(1-2\beta_i)$, so the monomial measurement (2) has the common factor $(-2)^j$. A surviving term must use one vertex of every edge, which leaves no room for off-support coordinates. If every transversal of even one all-crossing matching is missing, or its signed sum is wrong, the threshold $X$ is mandatory.

For (7) the outside-band errors are consequently fixed as well. At $k=b-1$ the sum in $P_*$ becomes $(-1)^b(2^{j+1}-1)$. At $k=b+j+1$ it omits the nonzero last binomial term. Either adjacent layer, when present, therefore consists entirely of errors. The total slice error count is at least the smaller of $X$ and the combined sizes of those two layers.

### An obstruction to a stronger exponential threshold

Fix a $j$-subset $J$ of $D$ and take

$$
 P=P_*-(-1)^b(-2)^j\prod_{i\in J}\beta_i.
$$

The coefficient of $\chi_J$ becomes zero. Pair $J$ to any $j$ distinct sites outside $D$. No other transversal belongs entirely to $D$, so this matching projection is missing. Its band errors are exactly the words of $\mathcal B$ containing $J$. Their number is

$$
 \sum_{z=\max(0,b-j)}^{b}\binom{U}{z}\binom{N-a}{w-j-z}
 \ \le\ \binom{N-j}{w-j}.                                       \tag{9}
$$

This is one defective matching, with no assertion that every projection can be suppressed at this cost.

## 5. Centered exponents and the actual mesh

Write $L=N-j$, $T=N-2j$, $\theta=T/(2L)$, and suppose $T>0$. Put

$$
 e=|b-U/2|+|c-V/2|,\qquad R=\lceil e+3\rceil,\qquad
 V_L(R)=\sum_{i=0}^{\min(L,R)}\binom Li.
$$

The finite lower bound

$$
 X\ \ge\ \frac{2^{LH(\theta)}}{(2L)^2(L+1)^4 V_L(R)}               \tag{10}
$$

is uniform in the sizes of the two blocks. If $T=0$, the slice has $N=2j$ and $X=1$ directly.

For (10) choose $p$ nearest to $jU/T$. Write $n_1=U+p$, $n_2=V+j-p$. These are the upper binomial arguments in (1) before a possible tied adjustment. We have $|\theta n_1-U/2|,|\theta n_2-V/2|\le1/4$. Put $k_1=\min(b,U-b)$ and $k_2=\min(c,V-c)$. The respective factors in (6) are at least $\binom{n_i}{k_i}/(n_i+1)$ by the tied ratio in (1). For a mode $\ell_i=\lfloor(n_i+1)\theta\rfloor$ of the binomial law the mass is at least $1/(n_i+1)$. Since $|\ell_i-\theta n_i|\le1$ and $\theta\ge1/(2L)$,

$$
 \binom{n_i}{\ell_i}\ \ge\,
 \frac{2^{n_iH(\theta)}}{(2L)(n_i+1)}.
$$

Every word of the two mode weights can be reached from one of weights $k_1,k_2$ by at most $|\ell_1-k_1|+|\ell_2-k_2|\le e+5/2$ bit changes. Their combined count is therefore at most $V_L(R)\binom{n_1}{k_1}\binom{n_2}{k_2}$. This proves (10).

If $w=N/2+o(N)$ and $b=U/2+o(N)$, then $e=o(N)$ and $\log_2 V_L(R)=o(N)$. The upper bound (9) and lower bound (10) match on the exponential scale. With $x=j/N$ the threshold rate per $N$ is

$$
 \Psi(x)=(1-x)H\left(\frac{1/2-x}{1-x}\right).
$$

The simple completion rate is $1-2x$. For $0<x<1/2$, the gain is positive by strict concavity of $H$ above its chord $H(u)=2u$ between the endpoints $0,1/2$. At $x=0$ or $1/2$ the gain vanishes by continuity.

For the recorded parameters, write $s=|S|$, $\lambda=.4674990204$, $t=.17373466$, $v=2.677048487$, $\eta=.2105400933$, $K=10^{20}$ and $j/s\to r=1/(1+2^{tv})$. The following rates are per $N$ and rounded to six decimal places.

| Limit of $N/s$ | Simple completions | Centered threshold | Gain |
|---:|---:|---:|---:|
| 1 | .159808 | .335427 | .175619 |
| 1.6 | .474880 | .668505 | .193624 |
| 2 | .579904 | .749175 | .169271 |
| 100 | .991598 | .995786 | .004188 |

There are two useful choices of actual weight. Assume $s\le N\le100s$, $j+.01s\le a\le\lambda s$ and write $P_0=\lceil N/K\rceil$. For the interval starting at $w_0$, the offset is $b=\lfloor U/2+\eta(w_0-N/2)\rfloor$.

* At $w=\lfloor N/2\rfloor$ we have $|w_0-N/2|\le P_0$, so $e\le2\eta P_0+5/2$. The rate loss in (10) is at most $H(2\eta/K)+o(1)<3\cdot10^{-19}+o(1)$ using $V_L(R)\le V_N(R)$. The tiny constant is retained because $K$ is fixed.
* At $w=w_0=(K/2)P_0$ the weight is an actual interval start for sufficiently large $N$ and differs from $N/2$ by less than $K/2$. Hence $e=O(K)$, a constant, and (10) loses only a polynomial factor against $2^{LH(\theta)}$. This choice applies when testing the whole frequency cube or this designated slice.

In both cases $0\le b\le U$ and $a\le w\le N-a$ eventually by the displayed radius bounds. If centers are supported in $S$, their count is at most $2^{s(1-H(\lambda))+o(s)}$, and the targets have size $2^{s-o(s)}$, discarding those with $a<j+.01s$ loses a vanishing fraction. Their number is at most the center count times $V_s(\lfloor j+.01s\rfloor)$, and $r+.01<\lambda$.

For reproducible numerical bounds compare $\log_2((1-u)/u)$ with $tv$ at the endpoints $.420095819622941435292$ and $.420095819622941435293$. These enclose $r$. Monotonicity of $H$ up to $1/2$ bounds $\Psi$ since both positive factors decrease in $x$. Reduce log arguments by powers of two to $1\le y\le2$, put $z=(y-1)/(y+1)$ and use $2\sum_{i=0}^{34}z^{2i+1}/(2i+1)$ for the lower natural logarithm. Adding $2z^{71}/(71(1-z^2))$ gives the upper endpoint. Use the same bounds for $\ln 2$. Divide by the interval for $\ln 2$ and restore powers of two to obtain binary logarithms. Use this expansion for $H(\lambda)$ and $H(r)$, bounding $H$ at endpoints on its increasing branch. This gives $.9845485<1-H(\lambda)+H(r)<.9845486$.

## 6. Aggregate errors and distinct addresses

We now count distinct addresses. Fix the same $N,S,s,w,j$ for a nonempty set $\mathcal Y$ of targets supported on $S$. Each target chooses one center $C(Y)\subseteq S$ from a set of $M\ge1$ centers. Its residual $D=Y+C(Y)$ uses xor and satisfies $j\le a=|D|\le\lambda s<s/2$, $a\le\min(w,N-w)$. Allow a separate offset $0\le b\le a-j$ and a separate polynomial $P$ as in Section 4 for each target. Define

$$
 X_Y=X(N,a,j,w,b),\quad
 \epsilon_Y=\#\{\text{errors in the target's band}\},\qquad
 \mathcal R=\bigcup_{Y\in\mathcal Y}
    \{C(Y)+E:\ E\subseteq S,\ |E|=j,\ c_E(Y)\ne0\}.
$$

Only degree exactly $j$ on $S$ enters $\mathcal R$, even though the polynomial may use all $N$ variables. The same bound holds for the entire first list after merging, or after a common translation of the addresses.

Let $p=j/s$, $q=(\lambda-p)/(1-2p)$ and assume $0<p<\lambda<1/2$, $q\ge(1-\lambda)/2$. At the record values $q$ tends to a number strictly between $.296$ and $.297$, so the hypothesis holds. Write $\rho_a$ for the rank over $\mathbb F_3$ of the matrix with rows all $j$-matchings on $S$, columns all $a$-subsets, and entries $m_M(D)$ as in (8). Write $\gamma=\min_a \rho_a/\binom{s}{j}$ over the represented radii and $[x]_+=\max(x,0)$.

Then

$$
 \boxed{\displaystyle
 |\mathcal R|\ \ge\,
 \frac{\gamma^2}{(s+1)^5 M^3}\,
 2^{s(H(p)-4H(\lambda))}
 \left[|\mathcal Y|-\sum_{Y\in\mathcal Y}\frac{\epsilon_Y}{X_Y}\right]_+^4 .} \tag{11}
$$

In particular if $M\le2^{s(1-H(\lambda))+o(s)}$ and the positive bracket is $2^{s-o(s)}$, the rate of distinct positions is at least $1-H(\lambda)+H(r)$ per $s$. For example, for $|\mathcal Y|=2^{s-o(s)}$ it suffices that the mean band error count be at most $(1-\delta)\min_{Y\in\mathcal Y} X_Y$ for a fixed $0<\delta<1$. Then the bracket is at least $\delta|\mathcal Y|$. An upper bound on the total errors per target, including off-band frequencies, also bounds its band errors.

### Rank on a radius class

For $j/s\to r\in(0,1/2)$ the number $\gamma$ is bounded away from zero uniformly in the stated radii. To see this, fix a power $K'=3^u$, remove $c=(a-j)\bmod K'$ coordinates forced present in the column sets, and restrict to matchings avoiding these coordinates. This produces the matching matrix on $n=s-c$ sites at radius $a'=a-c\le n/2$. On $j$-sets its row space has dimension $\binom nj-\binom n{j-1}$ by Section 2. Sending a row to its sums over the $j$-subsets of each $a'$-set gives the matching row on that slice by factorization over the pairs.

On ballot containment vectors of level $j$, this inclusion map multiplies $u_J$ by $\binom{a'-|J|}{j-|J|}$ and places it at level $a'$. The resulting unscaled ballot vectors remain independent. For $j-|J|<K'$ the multiplier is one modulo three by $(1+z)^{a'-j}=(1+z^{K'})^{(a'-j)/K'}$. Thus the kernel has dimension at most $\binom n{j-K'}$. Consequently

$$
 \rho_a\ge\binom nj-\binom n{j-1}-\binom n{j-K'}.
$$

Choose $r/(1-r)<\alpha<1$, then $K'$ with $\alpha+\alpha^{K'}<1$. The last two coefficients are eventually at most $\alpha$ and $\alpha^{K'}$ times the first. Also $\binom nj/\binom sj\ge2^{-K'}$ eventually because $c<K'$ is bounded and $r<1/2$. This proves the rank assertion. At the recorded ratio, $\alpha=3/4$ and $K'=9$ suffice.

Call a target good if $\epsilon_Y<X_Y$. For each label $L=(C,a)$ let $\mathcal D_L$ be the good residuals there, $g_L=|\mathcal D_L|$, and let $\mathcal E_L$ be the union of their active $j$-sets in $S$. A uniform permutation of a basis of columns retains independence, since it merely permutes and reorients matching rows. Its expected intersection with $\mathcal D_L$ is $\rho_a g_L/\binom{s}{a}$. By (8) all good columns, up to individual signs, are in the span of the matching columns of $\mathcal E_L$. Therefore

$$
 |\mathcal E_L|\ge\frac{\rho_a g_L}{\binom{s}{a}}.                  \tag{12}
$$

### Overlap across centers

Let $U$ have independent bits of parameter $p$ on $S$, let $Z$ independently have independent bits of parameter $q$ and let $V=U+Z$ by xor. Each bit of $V$ has parameter $\lambda$. For any two sets of words $E,F$ we have

$$
 \Pr(U\in E,V\in F)\ge [\Pr(U\in E)\Pr(V\in F)]^2.               \tag{13}
$$

At one position the joint law dominates one half of its independent product law because the smallest pointwise ratio is $q/(1-\lambda)$. Hence it is an equal mixture of that product and a coupling with the same marginals. Normalize nonnegative functions $f(U),g(V)$ to have means one, omitting the trivial zero-mean case. Then $\mathbb E(fg)\ge1-\sigma_f\sigma_g/2$ by Cauchy on the second coupling. On the first component the variables are independent, so

$$
 \mathbb E[(fg-1)^2]\ge
 \tfrac12[(1+\sigma_f^2)(1+\sigma_g^2)-1]\ge\sigma_f\sigma_g.
$$

Expanding gives $\mathbb E[(fg)^2]\ge1$. Undo normalization to get a lower bound by $(\mathbb E f\,\mathbb E g)^2$. This tensorizes by conditioning on one pair of bits, using induction on the other positions and applying the one-bit inequality to the two resulting conditional means. Indicators give (13).

Put $P_j=2^{-sH(p)}$ and $P_a'=\lambda^a(1-\lambda)^{s-a}$. Applying (13) and (12) to each label yields

$$
 \sum_L\Pr(U\in\mathcal E_L,V\in\mathcal D_L)
 \ge P_j^2\sum_L\left(\frac{P_a'\rho_a}{\binom{s}{a}}\right)^2g_L^4.
$$

Each summand on the left counts pairs of an address $x=C+U$ and a target $Y=C+V$. Each pair determines its label and both words because the target has one chosen center. Its probability is $P_j\Pr(Z=x+Y)$. At fixed $x$ the sum is at most $P_j$. Thus the left side is at most $P_j|\mathcal R|$, with every distinct address counted once.

Finally $P_a'\ge2^{-sH(\lambda)}$, $\binom{s}{a}\le2^{sH(\lambda)}$, and $\binom{s}{j}\ge2^{sH(p)}/(s+1)$. There are at most $(s+1)M$ labels, so $\sum_L g_L^4\ge(\sum_Lg_L)^4/((s+1)M)^3$. Each excluded target spends at least its threshold, hence $\sum_Lg_L\ge[|\mathcal Y|-\sum_Y\epsilon_Y/X_Y]_+$. These inequalities give (11).

**Application to Result A.** At the designated start discard the targets with $a<j+.01s$ as in Section 5. The remaining set has size $2^{s-o(s)}$. Its band errors vanish under the stated assumption, so (11) applies with the bracket equal to the remaining size. The logarithm of the right side is at least
$$
 s\big[H(r)-4H(\lambda)+4-3(1-H(\lambda))\big]-o(s)
   =s(1-H(\lambda)+H(r))-o(s).
$$
Discarding targets cannot increase the required union. The same reasoning gives this exponent whenever the positive bracket on the retained family remains $2^{s-o(s)}$.

## 7. The Newton list with any number of centers

Return to the expansion of $P_*$ in Section 4 on the whole cube before restricting each formula to its interval. Count a position $C+E$, $E\subseteq D$, just once if its coefficient is nonzero for some assigned target and some interval. Write $R$ for this union. This section alone does not permit changing the expansion on the slice. It allows any number of centers, including a different center for every target.

### 7.1. A coefficient identity and a gap bound

For $i=|E|\le\min(j,a)$ the coefficient is
$$
 \alpha_{b,i}=(-1)^b[z^{j-i}]f_b(z),\qquad
 f_b(z)=(1-z)^{-b}(1+z)^{b+j-a}.                                   \tag{14}
$$
All powers here use formal series, with integer coefficients reduced modulo three. Expand $\binom{|\beta\cap D|-b}{r'}$ by Vandermonde. In $\binom{|\beta\cap D|}{u}$ each $u$-subset gives a product of the indicators $(1-\chi_{\{k\}})/2$, so the coefficient at $E$ is $(-1)^i2^{-u}\binom{a-i}{u-i}$. Writing $u=i+v'$, $r'=u+h$ and removing $(-1)^b$ leaves
$$
 \sum_{h+v'\le j-i}(-2)^h\binom{-b}{h}(-1)^{v'}\binom{a-i}{v'}
 =[x^{j-i}](1-x)^{a-i-1}(1-2x)^{-b}.
$$
For any power series $F$, $[x^k]F(x)=[z^k](1+z)^{k-1}F(z/(1+z))$. For an input monomial of degree $u<k$ the right side vanishes since $k-1-u<k-u$. Degree $k$ gives one and higher terms give zero. Substitution proves (14). In particular all size-$j$ shifts inside $D$ survive when $a\ge j$.

Sort the distinct offsets of one target, let their span be $L$, and suppose adjacent jumps are at most $m\ge1$. For $0\le p\le L$ the series $f_b$ cannot all have zero coefficients throughout $p,\ldots,p+m-1$. At $p=0$ the constant coefficient is one. Otherwise truncate each $f_b$ to a polynomial $Q_b$ of degree below $p$. A common gap gives agreement modulo $z^{p+m}$. For consecutive offsets with jump $d$ we obtain
$$
             Q_{b+d}(1-z)^d=Q_b(1+z)^d
$$
exactly, since each side has degree below $p+m$. Chaining gives $Q_{\max}(1-z)^L=Q_{\min}(1+z)^L$. The two linear factors are coprime over $\mathbb F_3$, forcing $(1-z)^L$ to divide $Q_{\min}$ of degree below $p\le L$ and constant term one. This contradiction proves the assertion.

### 7.2. Restoring a short range of ranks

Let $w_*=P_0\lfloor N/P_0\rfloor$, the last interval start. The jumps are at most $m=\lceil\eta P_0\rceil$, with span $L\ge\lfloor\eta w_*\rfloor$ for each target. As $w_*\ge N-P_0+1\ge(1-1/K)N$, eventually
$$
            A-j\le L,\qquad 2j-A>2m,\qquad m/s<10^{-12}.
$$
Indeed $r$ lies between $.42009$ and $.42010$, while $s\le N\le100s$. Let $W_j$ be the Hamming $m$-neighborhood of $R$. It has size at most $V_s(m)|R|$.

For a high target, meaning $a\ge j$, every shift $C+E$ with $E\subseteq D$ and $2j-A\le|E|\le j$ lies in $W_j$. Apply the gap bound at $p=j-|E|\le A-j$. Some degree between $p$ and $p+m-1\le j$ gives an active shift size by (14). Every subset of that size works. Delete at most $m-1$ elements of $E$.

For a low target let $k=j-a>0$. Its minimum offset is at most zero and its maximum at least $-k$, since $w_*\ge N/2$. If there is a $b\in[-k,0]$, $f_b$ is a degree-$k$ polynomial with leading coefficient $(-1)^{-b}$. Thus $\alpha_{b,a}=1$ and the point $Y$ itself is in $R$. Otherwise adjacent offsets straddle the interval. Then $k<m$, so $a=j-k>m$. The positive offset $b$ in that pair satisfies $b<m$. Since $(1-z)^b f_b=(1+z)^{k+b}$ has a nonzero coefficient at $k+b$, some coefficient in $f_b$ at degree $k$ through $k+b$ is nonzero. Removing at most $b$ directions from $D$ gives a point in $R$, proving $Y\in W_j$.

### 7.3. Counting the new positions

The following counting step uses the set-pairs argument in [David Ellis's proof of Meshulam's bound, Theorems 3–4](https://arxiv.org/pdf/1003.2960#page=6). We use only incidences at a specified rank. This restriction is needed because a new position can belong to another chosen face away from the charged points.

Starting at $W_j$, adjoin successively for $i=j+1,\ldots,A$ all the size-$i$ shifts within the high residuals to obtain $W_i$. Then $\mathcal Y\subseteq W_A$. For $x\in W_i\setminus W_{i-1}$ choose a witness $x=C+F$ with $|F|=i$, $F\subseteq D$. Consider the face consisting of $C+E$ with $E\subseteq F$. At each of its $\binom ij$ points $z$ of rank $j$ charge one incidence. These points lie in $R$ by (14).

Fix a charged point $z$. The new vertices $x$ incident to it all have distance $i-j$ from $z$. If another such $x'$ is in the face of $x$, its rank in that face is $i-\operatorname{dist}(x,x')\ge2j-i\ge2j-A$ and strictly less than $i$. All those ranks already lie in $W_{i-1}$ by Section 7.2 and the intervening additions. That contradicts newness. The same argument applies in the reverse direction.

For each incident $x$ take $P_x$ to be the coordinates where $x$ differs from $z$ and $Q_x=S\setminus F$ for its witness. They are disjoint with sizes $i-j,s-i$. Both cross intersections for distinct vertices are nonempty by the preceding paragraph. In a uniform permutation of $S$ the events that all of $P_x$ precedes all of $Q_x$ are mutually exclusive. A coordinate from each cross intersection would otherwise have to precede the other. Each event has probability $1/\binom{s-j}{i-j}$. Counting at all $z$ now gives
$$
 |W_i\setminus W_{i-1}|\binom ij\le |R|\binom{s-j}{i-j},\qquad
 |\mathcal Y|\le |R|\left[V_s(m)+\frac{V_s(A)-V_s(j)}{\binom sj}\right].  \tag{15}
$$
The second inequality sums the first by $\binom{s-j}{i-j}/\binom ij=\binom si/\binom sj$ and adds the initial neighborhood.

By comparing the modal mass at mean $k$ with the total mass for $s$ Bernoulli trials of mean $k/s$,
$$
 2^{sH(k/s)}/(s+1)\le\binom sk\le 2^{sH(k/s)}.
$$
The volume through $k\le s/2$ is at most $s+1$ times that coefficient. Now $H(10^{-12})<10^{-9}$ by $H(u)\le u\log_2(\exp(1)/u)$, whereas $H(\lambda)-H(r)>.015$. Hence $V_s(m)\binom{s}{j}$ and $V_s(j)$ are exponentially smaller than $V_s(A)$. Formula (15) proves Result B.

## 8. Attainability of the address exponent

A uniformly translated radius-$A$ ball covers the fraction $V_s(A)2^{-s}$ of any remaining set in expectation. Greedily selecting a center with at least this coverage leaves no point uncovered after $O((s+1)2^s/V_s(A))$ steps by geometric decay. Use the Newton expansion for each assigned residual on each interval. It satisfies Result A's band requirement and uses at most $V_s(j)$ shifts per center and interval. There are at most $K+1$ intervals. This proves the claimed upper rate. Splitting $S$ into sixteen nearly equal blocks and covering separately with radii rounded down, as in the motivating protocol, preserves that rate and respects the global cap.

Finally $H(r)=\log_2(1+2^{-tv})+tvr$ by the formula for $r$. Thus the address exponent agrees with the leading first-list charge in the motivating interpolation at this degree. This is an address count for a fixed support and a common degree. It does not establish the necessity of using that degree or any lower bound for a complete two-server protocol.
