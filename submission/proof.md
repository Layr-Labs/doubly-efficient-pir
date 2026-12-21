# Distinct entries on both servers in a two-weight PIR correction scheme

This is an unscored counting result for two-server private information retrieval. Suppose a protocol may merge all repeated addresses in its first correction list and all repeated frequencies in its second correction list. How large must the two unions be? We obtain the same lower exponent as the earlier binomial-mean bound that charges every tag separately, for a set of binary matrices of probability tending to one. The choices of covers, degree sets, shifts and centers may depend on the realized matrix. No averaging of the protocol cost over matrices is needed.

## 1. Model and result

All logs are base two unless denoted by $\ln$. Write $H$ for binary entropy in bits with the continuous endpoint convention. Use exact terminating decimals
$$
 A=.777306925977128759704186,\quad R=(1-A)/(2A),\quad
 z=.36854029014935961280668649964824,\quad s=1-z.
$$
Let $N\to\infty$ and $h/N\to r\in[R,\infty)$ with finite $r$. Fix one outer label. Given a binary $N$-by-$h$ matrix $G$, each tag $0\ne u\in\mathbb F_2^h$ has active set $S_u$ of zeros in $Gu$. Write $S=S_u$ and $d_S=|S|$ locally. Suffix words on $S$ are extended by zeros to length $N$. The following two sets per tag live in two separate copies of $\mathbb F_2^h\times\mathbb F_2^N$.

* In direct mode the first set $L_u$ is $\mathbb F_2^h\times\mathbb F_2^S$ and the second set $T_u$ is empty.
* In interpolation mode choose a nonempty $C\subseteq\mathbb F_2^S$ and a down-set $E\subseteq\mathbb Z_{\ge0}^2$ in coordinatewise order. Use
  $$
  L_u=\{(e,c+f): c\in C,\ e\in\mathbb F_2^h,\ f\in\mathbb F_2^S,\ (|e|,|f|)\in E\}.
  $$
  Shifts $X\in\mathbb F_2^h$ and $Y\in\mathbb F_2^S$ have marginal Shannon entropies at least $h-o(N)$ and $d_S-o(N)$ bits, with deficits uniform over tags for the given matrix. Choose one fold $D=Y+c'$ with any $c'\in C$, even after seeing the shifts. For a frequency pair $(\alpha,\beta)$ write $k_H,k_S$ for the sizes of the support intersections with $X,D$ respectively. Put in $T_u$ every such pair with
  $$
   (\lfloor 2|k_H-\mu_H|\rfloor,\lfloor 2|k_S-\mu_S|\rfloor)\notin E.
  $$
  The real centers can depend on all query data and the tag, but must be constant within each class of fixed $|\alpha|,|\beta|$. The fold is the same in all classes.

Modes, covers and down-sets are fixed per tag before sampling shifts. No independence of shifts is required within a tag or across tags. Translate each first set by an arbitrary address $b_u$, possibly execution-dependent. The second sets use the actual frequency coordinates, without tag-dependent relabeling. Charge only
$$
 W=\left|\bigcup_{u\ne0}(b_u+L_u)\right|
    +\left|\bigcup_{u\ne0}T_u\right|.
$$

**Theorem.** There are sets of matrices $\mathcal G_{N,h}$ of probability tending to one under independent uniform binary entries such that for every sequence $G\in\mathcal G_{N,h}$ and every allowed strategy,
$$
 \liminf\frac{\log_2\mathbb E W}{N}
 \ \ge\ 1-R+H(1/4)(r-R). \tag{1}
$$
In fact the lower bound up to $o(1)$ holds with probability $1-o(1)$ over the shifts. The expectation in (1) is only over the execution. The projection cost is absent.

Consequently, for $m=h_0+h+N$ with $h_0=h+o(N)$ and $2^{h_0}$ separately charged outer labels using the same good matrix, the expected total correction count has lower exponent at least $A$ in $m$ (base-two log divided by $m$). Use uniform entropy deficits across labels. Indeed $R+1-R=A(1+2R)$ and $1+H(1/4)>2A$, and one may use the least expensive label. If instead $h/N$ tends to a limit below $R$, the usual additional projection charge $2^N$ alone suffices for exponent $A$. These statements concern the specified counting model only.

## 2. A simultaneous bound on the tags

Restrict to the subspace on the first $h'=\min(h,\lfloor RN\rfloor)$ tag bits. Set $w=\lfloor zN\rfloor$, $\eta=R+H(z)-1$ and $B=1-R-\eta$. Thus $.0927<\eta<.0929$ and $.7639<B<.7640$. Call the nonzero restricted tags with $|Gu|=w$ the shell. Use as $\mathcal G_{N,h}$ the matrices with all of these properties.

1. Every nonzero restricted tag has $|Gu|>.21N$.
2. The shell size lies between half and twice $(2^{h'}-1)2^{-N}\binom Nw$, hence is $2^{\eta N+o(N)}$.
3. For every set $D\subseteq[N]$ and integer $0\le j\le N$, the number of shell tags $v$ with $|D\setminus S_v|=j$ is at most
   $$
   2^{N^{3/4}}\max\left(1,2^{h'-N}\binom{|D|}j\binom{N-|D|}{w-j}\right). \tag{2}
   $$
   Infeasible binomial coefficients are zero.

The first property follows with high probability by the union bound since $R+H(.21)<.89$. We use throughout
$$
 (n+1)^{-1}2^{nH(i/n)}\le\binom ni\le 2^{nH(i/n)}
$$
for $0\le i\le n$, using $\binom00=1$. This follows by bounding the modal probability of a binomial law of parameter $i/n$ between $1/(n+1)$ and one. For the second property distinct nonzero binary tags are linearly independent in pairs, so their outputs under a random matrix are pairwise independent uniform words. The variance of the shell size is at most its exponentially growing mean, giving the result by Chebyshev.

For (2), fix $D,j$ and let $P$ be the uniform probability of the indicated event for one word, including its weight. Let $Z$ be the count and $l=\lfloor\sqrt N\rfloor$. In its $l$th moment, an ordered tuple of tags of rank $q$ has joint success probability at most $P^q$ by considering a basis. For independent tags the matrix outputs are independent because a uniform row evaluates to a uniform vector on them, by surjectivity. There are at most $2^l 2^{h'q}2^{q(l-q)}$ tuples of rank $q$, by specifying positions of a basis, its members and all remaining linear combinations. Thus
$$
 \mathbb E Z^l\le(l+1)2^{l+l^2}\max(1,2^{h'}P)^l.
$$
Markov's inequality and a union bound over $2^N(N+1)$ choices give failure probability at most $2^N(N+1)(l+1)2^{l+l^2-lN^{3/4}}=o(1)$. This simultaneous estimate is important since the eventual $D$ can be chosen using the entire matrix.

## 3. Entropy estimates used below

For $0\le t\le1$ set $a=st$, and use
$$
 \begin{aligned}
 p&=.41378794144274952615767361502343,\\
 x&=.470131496670252983963712754298180462,\\
 d&=.428742498055118116645754024337372652,\\
 k&=.416805852806946808349750613338067247 .
 \end{aligned}
$$
Take $y(t)=t$ up to $.38$, $y(t)=d+k(t-x)-2(t-x)^2$ from $.40$ to $.50$, interpolate linearly from $.38$ to $.40$, and hold it constant after $.50$. Write $g=sy(t)$. Then $0\le y(t)\le\min(t,1/2)$ and $0\le g\le\min(a,1-a)$. Define
$$
 \begin{aligned}
 F(t)&=R H(p)+s[1-H(\min(t,1/2))+H(y(t))],\\
 M(t)&=a H((1+g/a)/2)+(1-a)H((1-g/(1-a))/2),\\
 M_0&=B-RH(1/2+p).
 \end{aligned}
$$
A zero-mass term contributes zero. The first estimates are
$$
 F(t)\ge B,\qquad M(t)\ge M_0. \tag{3}
$$

For each $t$ we also use three auxiliary numbers $U,V,X_0$ in $(0,1)$, with $U>V$, drawn from the table in Section 6. Define
$$
 \begin{aligned}
 K&=(\sqrt{UV}+\sqrt{(1-U)(1-V)})^2,\\
 L&=-\tfrac12[(a+g)\log U+(a-g)\log(1-U)\\
  &\hspace{47pt}+(1-a-g)\log V+(1-a+g)\log(1-V)],\\
 Q&= L+R-1+a\log(1+X_0K)+(1-a)\log(1+X_0)-z\log X_0 .
 \end{aligned}
$$
The second estimate is
$$
 2M(t)-Q\ge M_0. \tag{4}
$$
Section 6 proves both estimates. The role of (4) is to control the number of times a second-server frequency can be reused.

## 4. Extracting a large family of lists

Fix one good matrix per size. For an interpolated shell tag let $U_j=C+B_j$ in its $d_S$-cube, where $B_j$ is the radius-$j$ Hamming ball around zero. For $0\le j\le b\le d_S$,
$$
 |U_j|/|B_j|\ge |U_b|/|B_b|.
$$
Assign points to a nearest center, resolving ties by a fixed order. After translation by its center, each cell is a down-set of supports. Moving one step towards the center decreases its distance by one, and decreases the distance to any competitor by at most one, preserving the choice. The density of a down-set on a uniform layer decreases weakly with the weight by coupling layers as prefixes of a uniform permutation. The same holds for density on balls. Sum this over the cells to get the inequality.

Let $e_N=o(N)$ be a nonnegative uniform bound on the two entropy deficits. Take $b$ least with $|U_b|\ge 2^{d_S-\sqrt{N(1+e_N)}}$. A single center gives $b\le\lfloor d_S/2\rfloor$ eventually. If $b>0$, the union of $U_{b-1}$ with its bitwise flipped copy has uniform measure at most $2^{1-\sqrt{N(1+e_N)}}$. Under the actual law of $Y$ the probability is at most $(1+e_N)/(\sqrt{N(1+e_N)}-1)=o(1)$, by recording membership in one bit and bounding conditional entropies by the log cardinalities. Thus $b\le|D|\le d_S-b$ with probability tending to one, also automatic for $b=0$. Likewise $|X|=h/2+o(N)$ with high probability. Indeed each fixed positive relative deviation from half has exponentially small uniform probability by the binomial bounds. Use the same entropy argument and let the tolerance decrease sufficiently slowly, uniformly over tags.

The expected fraction of shell tags failing either condition is $o(1)$, counting direct tags as always good. With probability $1-o(1)$ at least half the shell passes. Consider **any** sequence of such executions. We show the asserted lower rate by passing to subsequences, starting with one realizing the lower limit. Retain a common mode, then in interpolation mode common values of $b,|X|,|D|$. There are only polynomially many possibilities, so $2^{\eta N+o(N)}$ tags remain. Pass to limits $b/d_S\to\lambda$ and $|D|/d_S\to t$ in interpolation mode. Then $\lambda\le\min(t,1/2)$.

In both modes set $p_r=(Rp+(r-R)/4)/r$ and $c_*=H(1/4)$. Use the following pair to test $E$ in interpolation mode. Set $t=0$ in direct mode, which only uses the first coordinate.
$$
 i=\lfloor(p_r-\epsilon_N)h\rfloor,\qquad
 j=\lfloor\max(0,y(t)-\epsilon_N)d_S\rfloor
$$
with $\epsilon_N\downarrow0$ sufficiently slowly to dominate $N^{-1/2}$ and all the convergence errors just used, for instance the square root of the largest such error including $N^{-1/2}$. Retain the more frequent answer to the test. In direct mode just use the indicated $i$.

If present, we count only the sublist with hidden offsets of weight exactly $i$ and suffix set $U_j$. Downward closure guarantees these entries. For $j\le b$ the ball ratio inequality gives $\log|U_j|\ge d_S[1-H(b/d_S)+H(j/d_S)]-o(N)$. For $j>b$ use $|U_j|\ge|U_b|$. Both give the lower suffix rate $s[1-H(\min(t,1/2))+H(y(t))]$. Direct tags can use that same hidden layer and every active suffix. By (3) the suffix exponent in both cases is at least $v=B-RH(p)$, since $s\ge v$. The hidden layer has rate $H_*=rH(p_r)\ge RH(p)+c_*(r-R)$ by concavity.

Two distinct retained tags have equal output weights and distance greater than $.21N$ by property 1 applied to their sum. Thus their active sets differ in more than $.105N$ positions in each direction. Regardless of translations the two sublists intersect in at most $2^{(H_*+s-.105)N+o(N)}$ addresses, since all suffix coordinates outside the common active set are fixed and there are at most $\binom hi$ hidden choices.

If the number of retained sublists is $n_L$ and their total size is $Z$, Cauchy–Schwarz on the pointwise multiplicities gives union size at least $Z^2/(Z+n_L^2 2^{(H_*+s-.105)N+o(N)})$. As $Z\ge n_L 2^{(H_*+v)N-o(N)}$, the lower rate is at least
$$
 H_*+\min(\eta+v,2v-s+.105)\ge 1-R+c_*(r-R).
$$
Indeed $\eta+B=1-R$ and $2B-1-s+.105>.0014$, with $RH(p)\le R$.

## 5. Bounding reuse of the exceptional frequencies

It remains to handle an absent test pair. In the frequency class $|\alpha|=\lfloor h/2\rfloor$, $|\beta|=\lfloor N/2\rfloor$, consider integers nearest to
$$
 \frac{|X|\pm(p_r-\epsilon_N/2)h}{2},\qquad
 \frac{|D|\pm\max(0,y(t)-\epsilon_N/2)d_S}{2}.
$$
Both choices in each coordinate are feasible up to bounded rounding by $|X|/h\to1/2$, $|D|/N\to a$, $g\le\min(a,1-a)$ and the slack in $\epsilon_N$. Use nearest feasible central integers at zero deviation. Choose in each coordinate the sign farther from its class center. The floors of twice the distances dominate $i,j$ for all large sizes, with zero coordinates automatic. Thus downward closure guarantees every frequency pair with these intersections belongs to $T_u$. Keep a common pair of signs and rounded intersection sizes by pigeonholing. There are still $n_T=2^{\eta N+o(N)}$ tags.

Each selected set of frequency pairs is a product $P_u\times Q_u$ of two intersection classes. For the hidden factors define
$$
 H_T=rH(1/2+p_r)\ge RH(1/2+p)+c_*(r-R).
$$
That is, $|P_u|=2^{NH_T+o(N)}$. The suffix factors have size $|Q_u|=2^{NM(t)+o(N)}$. Indeed their sizes are
$$
 \binom{|D|}{k_S}\binom{N-|D|}{\lfloor N/2\rfloor-k_S}
$$
and similarly for the hidden factor. Use the binomial bounds, the symmetry of $H$, and continuity, including at a zero mass. If the common suffix sign is negative, complement every suffix frequency in all these sets. This preserves all intersection sizes and gives the positive sign up to bounded rounding.

Fix one tag $u$, identifying its folded word with its support $D$. For any tag $v$ still retained let $D'$ denote its folded support. We have $|D|=|D'|$, with $|D|/N\to a$. Put a product probability $\pi_D$ on frequency vectors, with one-probability $U$ on $D$ and $V$ off $D$. Every element of $Q_u$ has probability $2^{-NL+o(N)}$ under $\pi_D$, by the positive-sign intersection size and total frequency weight. The same holds for $Q_v$ under $\pi_{D'}$. Summing the geometric mean of the two probabilities over their common elements and then over the entire cube yields
$$
 |Q_u\cap Q_v|\le 2^{NL+o(N)}
 \sum_\beta\sqrt{\pi_D(\beta)\pi_{D'}(\beta)}
 =2^{NL+o(N)}K^{|D\setminus D'|}.
$$
Each position where the supports differ contributes $\sqrt K$ and the others contribute one. Since $D'\subseteq S_v$ and $K\le1$, we can replace the last exponent by $j=|D\setminus S_v|$ for an upper bound.

For each $j$ in (2), bound the maximum there by the sum of its two arguments. For the first term use just $|Q_u\cap Q_v|\le |Q_u|$. For the second use the geometric-mean estimate. This gives
$$
 \sum_v|Q_u\cap Q_v|
 \le 2^{NM(t)+o(N)}+2^{NL+h'-N+o(N)}
 \sum_j\binom{|D|}j\binom{N-|D|}{w-j} K^j
 \le 2^{N\max(M(t),Q)+o(N)} .
$$
The last sum is the coefficient of degree $w$ in $(1+KZ)^{|D|}(1+Z)^{N-|D|}$. Evaluate at $Z=X_0$ and divide by $X_0^w$ for an upper bound. This explains the definition of $Q$ and why it was useful to keep the additive one in (2).

The sum of all ordered pair intersections of the product sets is at most $n_T 2^{N(H_T+\max(M(t),Q))+o(N)}$ since each hidden intersection has size at most $|P_u|$. Their total size with multiplicity is $n_T2^{N(H_T+M(t))+o(N)}$. Cauchy–Schwarz now gives the lower rate
$$
 \eta+H_T+\min(M(t),2M(t)-Q)\ge 1-R+c_*(r-R)
$$
by (3) and (4). This finishes the missing case. Every sequence of executions passing the half-shell condition has the claimed lower limit, hence the bound holds uniformly on that event by contradiction. Its probability tends to one, proving (1).

## 6. Certificate for the entropy inequalities

We give details to separate a small contact margin from the larger margins needed for the frequency intersections. Write $J=(\ln 2)H$, $J'(u)=\ln((1-u)/u)$. On $[.40,.50]$ use
$$
 u=g/a,\quad v=g/(1-a),\quad
 D_0=\operatorname{atanh}(u)+\operatorname{atanh}(v),\quad
 W_0=\tfrac12\ln((1-v^2)/(1-u^2)).
$$
The prime now denotes differentiation with respect to $t$ except in $J'$. Direct differentiation gives
$$
 \begin{aligned}
 (\ln 2)F'&=s[y'J'(y)-J'(t)],&
 (\ln 2)M'&=sW_0-g'D_0,\\
 (\ln 2)F''/s&=1/[t(1-t)]-(y')^2/[y(1-y)]-4J'(y),\\
 (\ln 2)M''&=4sD_0-\frac{(su-g')^2}{a(1-u^2)}
                       -\frac{(g'+sv)^2}{(1-a)(1-v^2)}.
 \end{aligned}
$$
Here $y$ increases, $y'$ decreases, $u$ decreases by $ty'-y<0$, and $v$ increases. We have $.389<y<.44$, $0<y'<.698$, $u>y'$, $J'(.389)<.452$. Therefore $(\ln2)F''/s>4-.698^2/(.389\cdot .611)-4(.452)>.14$. For $M''$ divide into ten intervals $[l,b]=[j/100,(j+1)/100]$, $40\le j<50$. Lower bound $(\ln2)M''$ by
$$
 4s[\operatorname{atanh}(u(b))+\operatorname{atanh}(v(l))]
 -\frac{(s u(l)-g'(b))^2}{sl(1-u(l)^2)}
 -\frac{(g'(l)+sv(b))^2}{(1-sb)(1-v(b)^2)}.
$$
The respective lower bounds rounded down in hundredths are
$226,225,223,219,215,211,207,203,199,195$.
At $t=x$ the four quantities
$$
 (\ln 2)\big(F-B,\ M-M_0,\ F',\ M'\big)
$$
multiplied by $10^{34}$ and rounded down are $14734387250,11990043929,0,7$, respectively, using the arithmetic convention below. The unscaled errors are less than $10^{-42}$. Thus convexity and the tangents at $x$ prove (3) there.

On the linear pieces $[0,.38],[.38,.40],[.50,1]$, $M$ is concave by the entropy perspective (the function $aH(b/a)$ is concave for $0\le b\le a$). The first rate $F$ is constant on the first and last pieces. On the middle linear piece the slope of $y$ is between $.47$ and $.50$, so $y'J'(y)\le .50 J'(.38)<J'(.40)\le J'(t)$. At all five knots $0,.38,.40,.50,1$ we have $F-B>.0009$ and $M-M_0>.0011$. This proves (3) everywhere.

For (4) use the following table. The last column is a lower bound in units of $10^{-4}$ on the minimum of $2M-M_0-Q$ at the indicated knots $t=j/100$.

| Range of $t$ | $U$ | $V$ | $X_0$ | Integers $j$ | Lower bound |
|---|---|---|---|---|---|
| $[0,.40]$ | .9999 | .30 | .70 | 0, 38, 40 | 119 |
| $[.40,.45]$ | .995 | .27 | .68 | 40 through 45 | 125 |
| $[.45,.60]$ | .98 | .245 | .70 | 45 through 50, 60 | 95 |
| $[.60,1]$ | .91 | .17 | .90 | 60, 100 | 448 |

On each interval between consecutive tested knots where $g$ is affine the gap is concave. Elsewhere replace $g$ by its chord between knots. The resulting gap is again concave since $Q$ is affine in $a,g$ for a fixed row. Restoring $g$ increases its value above its chord by at most $s(.01)^2/2$. This decreases $Q$ or leaves it unchanged since $U>V$. The magnitude of the partial derivative of $M$ in $g$ between the chord and true value is at most $[\operatorname{atanh}(.975)+\operatorname{atanh}(.5)]/\ln2<4.1$ by the endpoint bounds on $u,v$. The possible gap loss is below $.0003$, proving (4).

For reproducibility use the following rational procedure throughout. For each positive log argument $w$ write $w=2^e q$ with $1\le q<2$ and set $b=(q-1)/(q+1)$. Approximate $\ln w$ by $eS(2)+S(q)$ where
$$
 S(q)=10^{-50}\sum_{i=1,3,\ldots,119}\lfloor 2\cdot10^{50} b^i/i\rfloor.
$$
Compute $S(2)$ by the same formula at $b=1/3$. For $\operatorname{atanh}(u)$ use half the log of $(1+u)/(1-u)$. For each square root of $v$ in $K$ use $10^{-50}(1+\lfloor\sqrt{\lfloor10^{100}v\rfloor}\rfloor)$, an upper bound with error at most $10^{-50}$. In the table loop over the listed integers and evaluate $a,g,K,L,Q,M$ from Section 3, then take the minimum gap and round down after subtracting $10^{-42}$. Use this same conservative subtraction for the ten second derivative bounds.

The omitted log tail is at most $9\cdot3^{-121}/(4\cdot121)$ by the geometric series and the floors lose at most $60\cdot10^{-50}$. All nonzero log arguments used for the finite evaluations have $|e|\le20$. Rounding $K$ in this manner changes $\ln(1+X_0K)$ by less than $10^{-48}$. Each displayed gap uses fewer than 100 log occurrences with coefficients of magnitude below 10 before division by $\ln 2>.69$. The change due to the denominator alone is below $10^{-44}$ since these numerators are smaller than $10^4$ in magnitude. This gives the stated $10^{-42}$ error allowance. The same procedure gives the loose entropy brackets in Sections 2 and 4.

## 7. Attribution and scope

The correction structure originates in [sragavan99's hidden-label construction](https://github.com/Layr-Labs/doubly-efficient-pir/blob/b24744adc7528dc9df29d9a6f442fe710ee3381f/submission/proof.md) and [yukonautominer's two-weight refinement](https://github.com/Layr-Labs/doubly-efficient-pir/blob/84da83580850d0b86fa910bd97c3f5459edf0a47/submission/proof.md). The contact parameters and missing-degree method come from [FLYING-SNUFALUF's mean-count proof](https://github.com/Layr-Labs/doubly-efficient-pir/blob/4b07c15011aeac910407cf96be1b990630f288dc/submission/proof.md). The cover-radius argument and the use of distance for first-list intersections are also in my [first-union submission](https://api.yukon.org/api/submissions/5a7fb1cd-8797-491f-bcf1-74096aa38124). The new step here is to handle a union of exceptional frequencies using a simultaneous shell bound, a test based on the actual fold weight and an auxiliary product distribution. No earlier review is a premise.

The typical-matrix hypothesis is substantial. The result does not cover specially selected matrices that fail the stated shell conditions. It also leaves open algorithms that avoid the two lists, combine entries in different bases, vary the fold across frequencies or exploit sharing between outer labels. No claim is made about the best exponent of unrestricted PIR.
