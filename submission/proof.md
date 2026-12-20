# A three-piece bound on the two-weight PIR correction count

**Research note · 20 December 2026 · revised with evaluated rational margins**

For a binomial-average model of the correction step used in recent two-server private information retrieval (PIR) constructions, the optimal growth exponent lies in

$$
[0.777306925977128759704186,\quad 0.777306925977128759704187].
$$

The endpoints are exact decimals. Sections 4 and 7 contain the analytic witness and the evaluated numerical bounds. The enclosure covers a larger parameter search than a single optimized tilted diamond. It allows a different downward-closed set of degrees, covering code and centering rule for every tag. A single erasure weight and two families of binomial coefficients force the lower endpoint. A weighted triangle achieves the upper endpoint at the level of the counting model.

This result concerns the cost of an explicit enumeration strategy under a specified averaging argument. It gives **no general lower bound for PIR**, no lower bound for every deterministic erasure matrix, and no new scored protocol. In particular, an upper envelope for the counted terms alone does not certify any of the six full resource claims required for a scored entry.

## 1. Background and scope

The motivation is [Yukon's DepirCheaper challenge](https://www.yukon.org/depircheaper) and its [cost model](https://github.com/Layr-Labs/doubly-efficient-pir/blob/f21931ad5a240929bf973f0102e9ad9b93a38e26/rules.md). See [sragavan99's hidden-label construction](https://github.com/Layr-Labs/doubly-efficient-pir/blob/b24744adc7528dc9df29d9a6f442fe710ee3381f/submission/proof.md), [yukonautominer's two-weight refinement](https://github.com/Layr-Labs/doubly-efficient-pir/blob/20668c5561c41450f45caaacee61e03720861ffe/submission/proof.md), and in particular [the later linear-storage formulation, §§4, 7 and 8](https://github.com/Layr-Labs/doubly-efficient-pir/blob/84da83580850d0b86fa910bd97c3f5459edf0a47/submission/proof.md) and [its constants](https://github.com/Layr-Labs/doubly-efficient-pir/blob/84da83580850d0b86fa910bd97c3f5459edf0a47/submission/certificate.md). These are prior submissions, not a claim that an independent referee has accepted them. Their public parameter choices guided the numerical search. The argument below defines and proves its own restricted statement. The previous version and the changes made after review are identified in Section 8.

In this family, one server enumerates shifted lookup positions. A second sends exceptional Fourier coefficients. The count trades a larger set of allowed shift degrees for a smaller exceptional set. The published first-moment approach sums over the binomial distribution of the weight of a binary linear image. Its conditional-expectation stage can select a specific matrix whose cost is below the average. We study the average itself, and also give a sufficient condition on an individual matrix. Logarithms in rates are base two. The notation $\ln$ and the entropy $J$ in the sign calculations use natural units.

## 2. Exact counting model

Let $m=h_0+h+N$ tend to infinity, with nonnegative integers $h_0,h,N$ and $h \ge (m-N)/2-o(m)$. Here $h$ denotes the hidden dimension, called $h_1$ in the linear-storage formulation. There is a projection charge of $2^N$. For database size $n$ with $m=\log_2 n+o(\log n)$, an exponential rate in $m$ is a polynomial exponent in $n$.

Choose a uniformly random binary $N$-by-$h$ matrix $G$. For every $q_0\in\{0,1\}^{h_0}$ and nonzero $u\in\{0,1\}^h$, let $w=|Gu|$, $s=N-w$, and index the $s$ zero positions of $Gu$ by a set $S\subseteq[N]$. Use one of the following charges for this pair.

* **Direct.** Charge $2^{h+s}$, the size of the full hidden and active-suffix enumeration.
* **Interpolated.** Fix a nonempty set $C\subseteq\{0,1\}^S$ and a downward-closed set $E\subseteq\mathbb Z_{\ge0}^2$ in coordinate order (if a pair belongs, every coordinatewise smaller nonnegative pair belongs). Charge the first list
  $$
  V=|C|\sum_{\substack{(i,j)\in E\\i\le h,\;j\le s}}\binom hi\binom sj.
  $$
  Draw uniform $X\in\{0,1\}^h$ and uniform $Y\in\{0,1\}^S$ as marginal distributions conditional on $G,q_0,u$ **and on the fixed mode, $C$ and $E$**. In particular, for a given tag these choices do not convey information about either shift. The two shifts may be dependent, and independence across tags is unnecessary. Fold $Y$ to $D=Y\oplus c$ with any $c\in C$, padding $D$ by zero outside $S$. For each frequency pair $(a,b)\in\{0,1\}^h\times\{0,1\}^N$, set $k_H=|\mathrm{supp}(a)\cap\mathrm{supp}(X)|$ and $k_S=|\mathrm{supp}(b)\cap\mathrm{supp}(D)|$. The second list costs at least one per pair for which
  $$
  (\lfloor 2|k_H-\mu_H|\rfloor,\ \lfloor 2|k_S-\mu_S|\rfloor)\notin E.
  $$
  Call the number of such pairs $T$. The centers may depend jointly on the two total weights $|a|,|b|$, on all query-side data and on the tag, but must be the same throughout that total-weight class. We charge $V+T$.

The mode, $C$ and $E$ are deterministic functions of the dimensions, the entire matrix and the tag. The choice of the particular $c$ within the fixed $C$ can use the realized shifts. There is no restriction to a common radius or a common slope. The model grants free selection of these objects and counts separate list entries with multiplicity across tags. Real bit-operation costs may exceed this count. Only the first list intersects $E$ with the degree rectangle automatically. For example, the untruncated set $Ki+j\le D_*$ with positive tilt $K$ and integral centers gives the pure weighted-deviation test for the second list. A triangle explicitly intersected with the rectangle gives an additional test on each coordinate. Section 6 makes the two tests agree by its choice of centers. More general shapes here are a relaxation for counting purposes, without a claim of a corresponding interpolation algorithm.

Write $W_m$ for the projection charge plus the expected sum of charges, averaging over the matrix and shifts. The theorem bounds $\inf \limsup_{m\to\infty}m^{-1}\log_2 W_m$ over these families. The lower bound also holds for the liminf of each family.

## 3. Two witnesses against any degree set

Let $H(t)=-t\log_2 t-(1-t)\log_2(1-t)$ with the continuous endpoint convention. Use the constants

$$
 A_0=0.777306925977128759704186,\quad R=\frac{1-A_0}{2A_0},\quad
 z=0.36854029014935961280668649964824,\quad \ell=1-z,\quad
 p=0.41378794144274952615767361502343.
$$

At $w=\lfloor zN\rfloor$, let $N$ grow with $h/N$ bounded and $\liminf h/N\ge R$. For any sequence of interpolated tags, pass to a subsequence on which
$\log_2|C|/s\to1-H(\lambda)$, with $0\le\lambda\le1/2$. For any $0\le d\le\lambda$ define

$$
 A(\lambda,d)=R H(p)+\ell\,[1-H(\lambda)+H(d)],
$$
$$
 B(\lambda,d)=R H(1/2+p)
 +a H\left(\frac12+\frac{g}{2a}\right)
 +(1-a)H\left(\frac12+\frac{g}{2(1-a)}\right),\qquad
 a=\ell\lambda,\quad g=\ell d.
$$

A zero-mass entropy term is zero. The tag's expected charge has lower exponential rate per $N$ at least $\min(A,B)$.

**Proof.** The elementary bounds $2^{bH(j/b)}/(b+1)\le\binom bj\le2^{bH(j/b)}$ follow by taking the modal term of a binomial distribution with success probability $j/b$. They also hold at the two endpoints.

Fix $\epsilon>0$ small. Put $p' = p-\epsilon$ and $d'=\max(0,d-\epsilon)$. If $(\lfloor p'h\rfloor,\lfloor d's\rfloor)\in E$, its term in $V$ alone gives the first exponent with $p',d'$ in place of $p,d$.

Otherwise, with probability tending to one, $|X|/h=1/2+o(1)$. Also, except with probability tending to zero, $|D|/s\in[\lambda-o(1),1-\lambda+o(1)]$. Indeed, for any fixed $0<\tau<\lambda$, a union of Hamming balls around the centers and their complements has probability at most
$2|C|\,2^{sH(\lambda-\tau)-s}=o(1)$. Take a slowly decreasing sequence of such $\tau$. At $\lambda=0$ the interval assertion is automatic. A union bound suffices even if the shifts are dependent.

Restrict to the single total-weight class $|a|=\lfloor h/2\rfloor$, $|b|=\lfloor N/2\rfloor$. For clarity, in the rest of this argument use $a'$ for the fraction $|D|/N$. Consider intersection sizes near
$$
 k_H=\frac{|X|\pm (p-\epsilon/2)h}{2},\qquad
 k_S=\frac{|D|\pm \max(0,d-\epsilon/2)s}{2}.
$$
Round to feasible integers within a bounded distance. Both signs are feasible for large dimensions by $p<1/2$, $d\le\lambda$, and the typical weight bounds. If the second deviation is zero choose a feasible nearest central integer. In each coordinate choose the sign farther from its center. Twice the distances after rounding and flooring dominate $\lfloor p'h\rfloor,\lfloor d's\rfloor$ respectively. When $d'=0$ the second constraint is automatic. Downward closure forces all frequency pairs with those intersections into the exceptional list.

Their exact count is
$$
 \binom{|X|}{k_H}\binom{h-|X|}{\lfloor h/2\rfloor-k_H}
 \binom{|D|}{k_S}\binom{N-|D|}{\lfloor N/2\rfloor-k_S}.
$$
The first two factors give hidden rate at least $R H(1/2+p-\epsilon/2)$ by entropy symmetry. The last two give the last two terms of $B$ with $a'$ in place of $a$ and $g'=\ell\max(0,d-\epsilon/2)$ in place of $g$, up to $o(1)$. For fixed $g'$, that sum is concave in $a'$ by concavity of the perspective $t H(1/2+g'/(2t))$, and symmetric under $a'\mapsto1-a'$. Since $a'\ge a-o(1)$ and $1-a'\ge a-o(1)$, the smallest limiting value is bounded below by the value at $a$. If $g'=0$ the sum is identically one. The typical event has probability $1-o(1)$, which preserves the lower rate in expectation.

The two cases can alternate. Taking the lesser exponent, then sending $\epsilon$ to zero, proves the assertion. This argument uses no assumption on the geometry of $E$ beyond downward closure.

## 4. Three ranges suffice for the lower bound

We need a witness degree fraction for **every** cover parameter, since the parameter may vary by tag. Here is a short analytic construction. Write $J(t)=(\ln 2)H(t)$ for entropy in natural units, $L=\ln 2$, $C=J(z)+(2R-2)L$. To avoid confusing the fixed central value $d$ with the variable witness of Section 3, denote that witness by $y$. Set
$$
 F(\lambda,y)=C+RJ(p)+\ell[L-J(\lambda)+J(y)],\qquad
 G_*(\lambda,y)=C+RJ(1/2+p)+aJ((1+q)/2)+bJ((1+r)/2),
$$
where $a=\ell\lambda,\ b=1-a,\ g=\ell y,\ q=g/a,\ r=g/b$. At $a=0$ use the continuous zero-mass convention. The scalar $G_*$ here is distinct from the binary matrix. These expressions are $L$ times $2R+H(z)-2$ plus the corresponding rate of Section 3, with the entire sum scaled by $L$. We prove that both are positive along the following path.

All parameters in this section are exact decimals from the table in Section 7. On $0.4\le\lambda\le0.5$ set
$$
 y=d+k(\lambda-x)-2(\lambda-x)^2,\qquad w=y'=k-4(\lambda-x).
$$
On $[0,0.38]$ take $y=\lambda$. On $[0.38,0.4]$ connect the indicated endpoint values by a straight line. We verify the three ranges in an order that allows the middle piece to follow directly from the other two.

### 4.1. The curved piece

We give explicit curvature estimates so that only one point requires tight arithmetic. Put $u=d-kx-2x^2$, $v=k+4x$, so $y=u+v\lambda-2\lambda^2$. Rational substitution at the two endpoints gives the following bounds throughout the piece:
$$
 .297<w<.698,\quad .389<y<.440,\quad .878<q<.975,\quad .329<r<.406.
$$
Indeed $w$ decreases, $y$ increases, $q=y/\lambda$ decreases because $u+2\lambda^2\ge u+.32>.110$, and $r=\ell y/(1-\ell\lambda)$ increases. In particular $0<y<\lambda$. Here $.631<\ell<.632$ and $b>.684$.

All derivatives below are along this curve. Since $J'(t)=\ln((1-t)/t)$ and $J''(t)=-1/[t(1-t)]$,
$$
 F''/\ell=\frac1{\lambda(1-\lambda)}-\frac{w^2}{y(1-y)}-4\ln\frac{1-y}{y}
 >4-\frac{.698^2}{.389\cdot.611}-4\cdot.47>0 .
$$
The log is bounded by $2\operatorname{atanh}(.222)\le2(.222)/(1-.222^2)<.47$ via the positive series. Differentiation of the two perspectives in $G_*$ gives
$$
 G_*''/\ell=4(\operatorname{atanh}q+\operatorname{atanh}r)
 -\frac{(q-w)^2}{\lambda(1-q^2)}
 -\frac{\ell(w+r)^2}{b(1-r^2)}.
$$
For example, with $f(q)=J((1+q)/2)$ one has $f'(q)=-\operatorname{atanh}q$ and $f''(q)=-1/(1-q^2)$. The second derivative of $a f(g/a)$ for affine $a$ is $f'(q)g''+f''(q)(g'-qa')^2/a$. The positive term above exceeds $4(.878+.878^3/3+.329)>5.7$. The last subtracted term is below $.632(.698+.406)^2/[.684(1-.406^2)]<1.36$.

To bound the remaining subtracted term by 4, clear its positive denominator. The required polynomial is
$$
 4\lambda(\lambda^2-y^2)-(u+2\lambda^2)^2>0.
$$
Use $T=1+t,\ X=.4+.5t,\ \lambda=X/T,\ t\ge0$. Define $Y_p=uT^2+vTX-2X^2$ and $J_p=uT^2+2X^2$. Multiplication by $T^5$ gives
$$
 4 X^3 T^2-4 X Y_p^2-J_p^2 T.
$$
The six coefficients in ascending order, each multiplied by $10^6$ and rounded down, are **782, 12781, 56694, 107567, 92344, 29311**. All are positive, including the leading coefficient which covers the endpoint $\lambda=.5$ after division by $T^5$. Therefore $G_*''/\ell>5.7-4-1.36>0$.

At the central point $\lambda=x,y=d$, the evaluated rational bounds in Section 7 give
$$
 F(x,d)>1.47343871\cdot 10^{-24},\qquad G_*(x,d)>1.19900438\cdot10^{-24},
 \qquad |F'(x)|, |G_*'(x)|<10^{-28}.
$$
Both functions lie above their tangent lines. As $|\lambda-x|\le.1$, the drop in either tangent is at most $10^{-29}$. This proves both signs on the entire curved piece.

### 4.2. The diagonal and connector

On the diagonal $F=C+RJ(p)+\ell L>.005$. The other expression is concave along an affine segment because each entropy perspective is concave, including at zero mass by continuity. At 0 it equals $C+RJ(1/2+p)+L>.20$. At $.38$ it equals $C+RJ(1/2+p)+b_{38}J(1/(2b_{38}))>.0008$ where $b_{38}=1-.38\ell$. The endpoint enclosures are in Section 7.

The connector stays in $0\le y\le\lambda$ and inherits positivity of $G_*$ by the same concavity. At the right end $F>.005-.632\cdot.011\cdot.47>.0017$, since $y(.4)>.389$ and $J'(.389)<.47$. Along the connector, $F''\le\ell/(.38\cdot.62)$ as the $J(y)$ term is concave. Its deficit below the chord through its endpoints is at most $.632(.02)^2/(8\cdot.38\cdot.62)<.00014$. This elementary interpolation inequality follows by subtracting the chord and adding a positive parabola of curvature minus the stated second-derivative bound. The resulting concave function is nonnegative at both endpoints. This proves positivity throughout.

Finally the direct alternative costs $2^{h+s}$ and $C+(R+\ell)L>.007$ by Section 7. For either mode the required lower estimate is uniform over the tags up to $o(1)$ in the exponent per $N$. Otherwise, a sequence of offending tags has a subsequence of direct tags or a subsequence with a convergent normalized log cover size. The preceding argument and Section 3 exclude both possibilities. This uniformity permits the choices to vary by tag.

## 5. From a tag to the rate

If $N/m$ tends to at least $A_0$ along a subsequence, the projection charge suffices there. If $N/m\to0$, each tag costs at least one and $h$ grows linearly, giving rate at least one. On any remaining convergent subsequence write $\rho=\lim(m-N)/(2N)\ge R$ and pass to a further subsequence with $h/N$ convergent. The mean number of tags at the chosen weight is
$$
 2^{h_0}(2^h-1)2^{-N}\binom{N}{\lfloor zN\rfloor}
 =2^{N(2\rho+H(z)-1+o(1))}.
$$
Each tag there costs at least $2^{N(2-2R-H(z)-o(1))}$ in shift expectation. Thus the rate per $m$ is at least
$$
 \frac{1+2(\rho-R)}{1+2\rho}\ge \frac1{1+2R}=A_0.
$$
Applying the argument to subsequences attaining the liminf proves the lower bound.

The same conclusion holds for any fixed matrix sequence with at least $2^{h-N(1-H(z))-o(m)}$ nonzero tags $u$ at that weight in the nontrivial regime. A uniform random binary matrix satisfies the condition with probability tending to one. For distinct nonzero $u,v$ the images $Gu,Gv$ are independent since the two vectors are linearly independent over the binary field. The variance of the count is therefore at most its mean. The mean grows exponentially because $R+H(z)>1$, by the multiplicity row of Section 7. Chebyshev's inequality gives the claim. No assertion about all derandomized matrices follows.

## 6. Matching upper bracket for the counting model

Let $A_1=A_0+10^{-24}$ and $R_1=(1-A_1)/(2A_1)$. Choose $N=A_1m+O(1)$ and $h,h_0=R_1N+O(1)$ with $h+h_0+N=m$. Use the exact positive rational parameters $K,\lambda,\eta,Y,V,\rho_H,C_0,C_1$ in Section 7. In particular $\lambda=x$. Here $Y$ is a scalar moment base, distinct from the shift vector of Section 2. Here $K$ is a tilt, $Y>1$, $0<V<1$, and $\lambda,\eta\in(0,1/2)$. For weight fraction $t=w/N$ put
$$
 D(t)=K\rho_H R_1+C_0+C_1t.
$$

Use interpolation at every weight. Cover the active cube by balls of radius $\lfloor\lambda s\rfloor$. Greedily choosing a center covering at least the average remaining mass gives at most $\mathrm{poly}(m)2^{s(1-H(\lambda))}$ centers by the binomial bound, with one center at $s=0$. Indeed if a ball has volume $v$, each step removes at least a fraction $v/2^s$ of the remaining points, so $\lceil(s+1)2^s/v\rceil$ steps suffice. Use $E=\{(i,j):Ki+j\le ND(t)\}$ inside the admissible rectangle. Since $V<1$, the first list has rate per $N$ bounded above by
$$
 A_t=R_1\log_2(1+V^K)+(1-t)[1-H(\lambda)+\log_2(1+V)]-D(t)\log_2 V
$$
up to a vanishing error, by summing $V^{Ki+j-ND(t)}$ against the binomial coefficients.

First define the raw centers
$$
 \nu_H=(|X|+(2|a|-h)/2)/2,\qquad
 \nu_S=(|D|+\eta(2|b|-N))/2
$$
where $D$ without an argument denotes the folded vector. For the actual exception test, choose the real centers
$$
 \mu_H=\nu_H,\qquad \mu_S=\min\{|D|,\max\{0,\nu_S\}\}.
$$
This projection onto the feasible interval uses only the permitted information. Indeed $2k_H-2\nu_H=h/2-|\mathrm{supp}(a)\mathbin{\triangle}\mathrm{supp}(X)|$, so the hidden degree index is at most $h/2$. Both $k_S$ and $\mu_S$ belong to $[0,|D|]$. Thus $2|k_S-\mu_S|\le 2|D|\le 2\lambda s\le s$. Even when $s=0$ both indices lie in the rectangle. An exceptional pair must therefore violate the weighted inequality. Removing the floors and undoing the projection can only increase the weighted distance, so
$$
 K|2k_H-2\nu_H|+|2k_S-2\nu_S|>ND(t).
$$
The next moment estimate uses the **raw** centers. Write $M(x)=x+1/x$. For any fixed shifts, summing $Y^{\pm K(2k_H-2\nu_H)}$ over the hidden frequencies gives $M(Y^{K/2})^h$ because each coordinate contributes a sign with coefficient of magnitude $1/2$. The analogous suffix sum is $M(Y^{1-\eta})^{|D|}M(Y^\eta)^{N-|D|}$. Summing the four sign choices and using $|D|\le\lambda s$ gives an upper exponent
$$
 B_t=R_1\log_2 M(Y^{K/2})+\lambda(1-t)\log_2 M(Y^{1-\eta})
 +(1-\lambda(1-t))\log_2 M(Y^\eta)-D(t)\log_2 Y.
$$
No rounding of the chosen centers is used. The powers in the moment estimate bound the count, independently of the signs needed for each exceptional pair.

The concavity tangent $H(t)\le -(1-t)\log_2(1-z)-t\log_2 z$ holds on the whole unit interval. The binomial contribution for weight $t$ has normalized log at most $2R_1+H(t)-1+o(1)$ before charging its lists. Thus it is enough that $2R_1+H(t)-2+A_t$ and $2R_1+H(t)-2+B_t$ are nonpositive. Replace $H(t)$ by its tangent, $V^K$ by $v_H$, and the three arguments of $M$ by $t_H,t_1,t_2$, respectively. The replacements are upper bounds because $M$ increases on $[1,\infty)$. Both resulting expressions are affine in $t$. Section 7 gives strictly positive slacks at both endpoints for each. Summing over at most $N+1$ weight classes, and adding the projection charge, gives $W_m\le 2^{N+o(m)}$. This proves the upper bracket.

## 7. Evaluated rational bounds

This section includes all constants and the evaluated sign checks. Decimal inputs are rationals, including trailing decimal digits. The lower proof uses $x,d,k$ on its curved piece. In Section 6 take $\lambda=x$, $\rho_H=$ rho, $\eta=$ eta and use C0, C1 for $C_0,C_1$. The last four inputs are positive rational upper bounds. The numbers below were obtained by integer division, with outward rounding as specified here.

~~~text
A0 0.777306925977128759704186
A1 0.777306925977128759704187
z 0.36854029014935961280668649964824
p 0.41378794144274952615767361502343
x 0.470131496670252983963712754298180462
d 0.428742498055118116645754024337372652
k 0.416805852806946808349750613338067247
K 1.213755793124745609807196453910336940
eta 0.208718733073468958742017225676278044
Y 6.993824636215162881624220812221438968
V 0.750524057181634332698769370110957029
rho 0.271851475133432574175692635061869543
C0 0.265597379099801279070191343577011792
C1 0.080898094308146027431714342367948311
vH 0.705867331458754506261732694
tH 3.255657451594990915213268869
t1 4.660225678064964265999249424
t2 1.500748058003741141049995470
~~~

### 7.1. Natural logarithms

For each row of the next table, $f$ is the indicated positive rational argument and $e$ is the exponent shown. Let $m_*=2^{-e}f\in[1,2]$ and $a_*/b_*=(m_*-1)/(m_*+1)$. The first row normalizes 2 to itself. With $M_0=10^{42}$ and $S_0=10^{34}$, the evaluated integers $T$ and $I$ in the table satisfy
$$
 T=\sum_{j=1,3,\ldots,95}\left\lfloor\frac{2M_0 a_*^j}{j b_*^j}\right\rfloor,\qquad
 I/S_0\le \ln f\le (I+1)/S_0 .
$$
Indeed $0\le a_*/b_*\le1/3$. The tail of the positive log series after the 48 terms is bounded by $9/(4\cdot97\cdot 3^{97})<1/M_0$ by summing a geometric series. The discarded fractions in the 48 floors sum to less than 48. Consequently $T\le M_0\ln m_*\le T+49$. With $T_2$ from the first row, the integer checks converting the middle column to the final column are
$$
 I\cdot10^8\ \le\ T+eT_2+\min(49e,0)
 \ \le\ T+49+eT_2+\max(49e,0)\ \le\ (I+1)10^8.
$$
The floors can be reproduced without logarithm software. Start the numerator at $2M_0 a_*$ and the denominator at $b_*$. At odd step $j$ add the quotient rounded down after **multiplying the denominator by $j$ for that quotient only**. Advance the numerator by a factor $a_*^2$ and the denominator by $b_*^2$. This gives the displayed $T$ by exact integer operations.

Here $j$ as a row label denotes $1/2+p$ and the label e denotes $1/(2b_{38})$. The labels 1-q2 and 1-r2 denote $1-q^2$ and $1-r^2$ at the central point, and oq and or denote $(1+q)/(1-q)$ and $(1+r)/(1-r)$. The labels MH, M1 and M2 denote $M(t_H), M(t_1), M(t_2)$ with $M(v)=v+1/v$. All argument labels are case sensitive.

~~~text
argument   e  T   I
2          0  693147180559945309417232121458176568075476    6931471805599453094172321214581765
z         -2  388089123338236776005510740231325253191904   -9982052377816538428289535026850279
1-z       -1  233426040621427085976499966202420667402392   -4597211399385182234407321552557560
p         -2  503892705996916709683926542594754061314222   -8824016551229739091505377003215991
1-p       -1  159073500365049922305080360752439390213338   -5340736801948953871121517607057372
j         -1  602990434562512454966540595709185219599148    -901567459974328544506915257489914
1-j       -4  321643501598876200343241495162915707205046  -24509452206409050373256869906697906
x         -2  631551517860164830721905860953720890215216   -7547428432597257881125583819626323
1-x       -1   58020770415355170207274544460470396767940   -6351264101445901392099575769977062
d         -2  539395583217286696162498535220315513072958   -8468987779026039226719657076960377
1-d       -1  133231976207443965865339852184775714866984   -5599152043525013435518922692734009
e         -1  274377228719997529209232906641103626735765   -4187699518399477802079992148170730
1-e       -2  313772196908283123221067411972100706142578  -10725221642116074956133968309442525
1-q2      -3  297574644871084376436298727220118056304675  -17818668968087515518153976371544117
1-r2      -1  532678029565210925309221378180376702027863   -1604691509947343841080107432777999
oq         4  305539029228669070920746661630310396357998   30781277514684503085896751474630166
or         1  118780197703683087225645271971968080934968    8119273782636283966428773934301446
V         -1  406163607009842730297158683035539796384143   -2869835735501025791200734384226368
Y          2  558733203746148733781812027530229009606360   19450275648660393526162762704465821
vH        -1  344819205631866787378846182707823812252208   -3483279749280785220383859387503528
tH         1  487247056761790782020265611290971215489958   11803942373217360914374977327491477
t1         2  152769514614334535460373330982092899972376   15390638757342251542948375738984460
t2         0  405963689131814198321438696814681383209780    4059636891318141983214386968146813
1+V        0  559915204352501343551892269273400852427393    5599152043525013435518922692734008
1+vH       0  534073680194895387112151761063874423679026    5340736801948953871121517610638744
MH         1  577403802759223636470957136990175414779495   12705509833191689458881892584483519
M1         2  197786267844430466490466697271270251848012   15840806289643210853249309401876233
M2         1   80234575497367192054005371677253417893218    7733817560573125014712374931354299
~~~

### 7.2. All sign decisions

The next table gives **lower and upper integers after scaling each expression by $10^{32}$**. Its entries use only rational linear combinations of the preceding log intervals. For each log term use the lower endpoint for a positive coefficient and the upper endpoint for a negative coefficient to bound the expression below. Reverse these choices for the upper bound. Finally round the lower endpoint down and the upper one up. In particular the two tiny central margins and the four upper-bound slacks have evaluated positive lower endpoints.

For the lower proof use $J(v)=-v\ln v-(1-v)\ln(1-v)$ and $J'(v)=\ln(1-v)-\ln v$. Put $F_0=C+R J(p)+\ell L$ and $G_0=C+RJ(j)+L$. The first five rows are respectively $C+(R+\ell)L$, $J(z)+(R-1)L$, $F_0$, $G_0$, and $G_0-L+b_{38}J(1/(2b_{38}))$. Write $U=\ln(1-q^2), W=\ln(1-r^2), Q_1=\ln(\mathrm{oq}), Q_2=\ln(\mathrm{or})$, again at $\lambda=x,y=d$. Expanding the entropy perspectives, the next four rows are
$$
\begin{aligned}
 F_{\rm star}&=F_0+\ell[J(d)-J(x)],\\
 G_{\rm star}&=G_0-[aU+bW+g(Q_1+Q_2)]/2,\\
 F_{\rm prime}&=\ell[kJ'(d)-J'(x)],\\
 G_{\rm prime}&=\ell[W-U-k(Q_1+Q_2)]/2 .
\end{aligned}
$$
These are the two function values and derivatives appearing in Section 4. For instance $aJ((1+q)/2)=aL-(aU+gQ_1)/2$ follows by expanding $J$ and using $aq=g$.

For the upper proof the four power rows are
$$
 \ln v_H-K\ln V,\quad
 \ln t_H-(K/2)\ln Y,\quad
 \ln t_1-(1-\eta)\ln Y,\quad
 \ln t_2-\eta\ln Y.
$$
Thus all four chosen rational majorants suffice. Define $z_0=1-z,z_1=z$ and $C_i^*=(2-2R_1)L+\ln z_i$. The remaining rows, for $i=0,1$, are
$$
\begin{aligned}
 {\rm capA}_i&=C_i^* - R_1\ln(1+v_H)
 -(1-i)[L-J(x)+\ln(1+V)] + D(i)\ln V,\\
 {\rm capB}_i&=C_i^* - R_1\ln M(t_H)
 -(1-i)x\ln M(t_1)-[1-(1-i)x]\ln M(t_2)+D(i)\ln Y .
\end{aligned}
$$
Each is a lower estimate on the slack in the corresponding tangent inequality, in natural units. Their positivity proves the two affine inequalities over the full interval.

~~~text
expression   lower integer   upper integer
direct              744721298207285626774318862924      744721298207285626774318862925
multiplicity       6431798869961406320271208204641     6431798869961406320271208204642
Fdiag               530716898903067889010272836599      530716898903067889010272836600
Gzero             20567832180734589684265479469812    20567832180734589684265479469813
G38                  82047611703005533268254894304       82047611703005533268254894305
Fstar                                    147343872                           147343873
Gstar                                    119900439                           119900440
Fprime                                          -1                                   1
Gprime                                           0                                   1
power-vH                                     86551                               86552
power-tH                                     28875                               28876
power-t1                                     16693                               16694
power-t2                                      9960                                9961
capA0                                     22932409                            22932410
capB0                                     22924927                            22924928
capA1                                     22932410                            22932411
capB1                                     22930282                            22930283
~~~

For clarity, the smallest cap lower endpoint is $22924927/10^{32}$, and the smallest power lower endpoint is $9960/10^{32}$. No sign decision is made from a rounded display of the leading exponent. The bracket width follows by subtraction of the two exact decimal endpoints.

## 8. Scope, provenance and revision

The enclosure leaves very little room for exponent improvements from changing only the degree region, the cover parameters or the permitted centers in this model. It does not exclude using a matrix with fewer critical tags, sharing work across tags, other shift distributions, a different exception test or a different projection algorithm.

This revision follows [Yukon submission 7de95f1b](https://api.yukon.org/api/submissions/7de95f1b-e250-4231-a363-b82e3d49cb6d), which was rejected because the available evidence did not establish the signs of its numerical inequalities. Sections 2, 3, 5 and 6 reuse the model and combinatorial arguments. Section 4 now gives a three-piece analytic proof in place of the earlier 94-interval witness. Section 7 supplies the evaluated logarithms and all endpoint margins. No judgment about the earlier submission is a premise here.

Developed using OpenAI Codex (GPT-6). AI critique is advisory. No independent human peer review or platform acceptance is claimed.
