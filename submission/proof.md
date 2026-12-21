# Limits of erasure-based correction lists for two-server PIR

**Unscored research for DepirCheaper**

Can a carefully chosen erasure matrix reduce the cost of the two correction lists in a two-server private information retrieval (PIR) protocol? In the model below, every matrix incurs a growth exponent of at least

$$
 A=0.777306925977128759704186.
$$

This extends a previous bound on the mean over random matrices to **every** binary matrix, including matrices with a kernel. The bound also applies when the matrix is selected separately for each outer label. The proof does not assert that every code has many words of a particular weight. A short band of Fourier levels forces a weighted contribution from a whole interval of weights. The essential estimate is that the cost of a tag grows fast enough throughout this interval, even when its interpolation parameters are reoptimized.

The argument also works for pairwise differences of arbitrary binary codebooks. Two companion results describe how much the pivot representation and local erasure rule can change. In `pivots.md` we prove a rank bound for translated isolating graphs and use it to derive the hidden-shift hypothesis from private additive shares in a common-matrix model. In `blocks.md` we study equality in a local image-size bound. These are separate statements. The spectral argument does not assume that general nonlinear block rules produce pairwise differences.

The theorem concerns a particular way of counting work. It gives no general lower bound on PIR or on algorithms that share work between tags. It proposes no new protocol, resource tuple or numeric leaderboard score.

## 1. Counting model and theorem

Let $m=h_0+h+N$ grow, for nonnegative integers satisfying $h\ge (m-N)/2-o(m)$. For every outer label $q_0\in\{0,1\}^{h_0}$ choose any binary $N$-by-$h$ matrix $G$, possibly depending on $q_0$. Charge a projection term $2^N$ once. For every $(q_0,u)$ with $0\ne u\in\mathbb F_2^h$ let $w=|Gu|$, $S$ the zero positions of $Gu$, and $b_S=|S|=N-w$. Vertical bars on binary vectors mean Hamming weight.

The tag $(q_0,u)$ incurs one of the following charges.

* Direct enumeration costs $2^{h+b_S}$.
* For interpolation fix a nonempty cover set $C\subseteq\{0,1\}^S$ and a down-set $E\subseteq\mathbb Z_{\ge0}^2$ in coordinatewise order. The first list costs
  $$
  V=|C|\sum_{(i,j)\in E,\ i\le h,\ j\le b_S}
                  \binom hi\binom{b_S}j.
  $$
  The random shifts $X\in\{0,1\}^h$ and $Y\in\{0,1\}^S$ have respective marginal Shannon entropies at least $h-o(m)$ and $b_S-o(m)$ in bits, given the matrices, tag and fixed choices. The two deficits must be sublinear uniformly over all interpolated tags. This includes uniform marginals. Fold $Y$ to $D=Y\oplus c'$, choosing any $c'\in C$ even after observing the shifts, and extend $D$ by zeros outside $S$. Use this single folded vector for every frequency pair of this tag in this execution. For frequencies $a'\in\{0,1\}^h$ and $b'\in\{0,1\}^N$ let $k_H,k_S$ be their support intersection sizes with $X,D$, respectively. Charge one more entry for each frequency pair satisfying
  $$
   (\lfloor 2|k_H-\mu_H|\rfloor,\ \lfloor 2|k_S-\mu_S|\rfloor)\notin E .
  $$
  The two real centers may depend on the shifts, tag and all query data, and on the two weights $|a'|,|b'|$, provided they are constant within each such weight class. Denote the number of these pairs by $T$. Charge $V+T$.

The choice of mode, $C$ and $E$ may depend arbitrarily on the matrices and tag and is fixed before sampling the shifts. There is no independence requirement between shifts or tags. The lists are counted separately for each tag. Let $W_m$ be the projection term plus the sum of expected charges, with the expectation over shifts only.

**Theorem.** Every such family satisfies
$$
 \liminf_{m\to\infty} \frac{\log_2 W_m}{m}\ge A .
 \tag{1}
$$
In particular this is a worst-case obstruction for the same counting convention. When $m=\log_2 n+o(\log n)$ it is also a lower bound on the corresponding exponent in $n$.

**Pairwise variant.** The same conclusion holds when every outer label instead has an arbitrary list of $2^h$ binary words $c_i$ of length $N$, with repetitions allowed. Use one tag for each ordered pair $i\ne j$, replacing $Gu$ by $c_i\oplus c_j$ throughout. Sum these charges and divide by $2^h$ for each outer label. This normalization gives the **average** over the choice of a base word, hence also bounds the maximum over such choices from below. There is no lower bound here for a specially designated base word. A linear list $c_i=Gi$ realizes the original difference counts when choices depend only on $i\oplus j$.

## 2. A positive Fourier test for arbitrary matrices

Use natural logarithms except where indicated. Set $L=\ln 2$, $J(t)=-t\ln t-(1-t)\ln(1-t)$ with $0\ln0=0$, and $f(v)=J((1+v)/2)$. Define

$$
 R=\frac{1-A}{2A},\qquad z=0.36854029014935961280668649964824,\qquad
 \ell=1-z,\qquad \tau=\tfrac12-\sqrt{z\ell}.
$$

Here $.017<\tau<.018$, $J(\tau)/L<.128<R$ (Section 6). For $s\in[\ell,1]$ put
$$
 r_s=\frac{s-1/2-\sqrt{(s-1/2)^2-\tau(1-\tau)}}{1-\tau},\qquad
 P(s,r)=2[s\ln(1+r)+(1-s)\ln(1-r)-\tau\ln r]-J(\tau),
 \qquad \Psi(s)=P(s,r_s).
$$

**Lemma 1.** Suppose $N\to\infty$ and $\liminf h/N\ge R$. There are nonnegative weights $M_N(w)$, independent of $G$, with
$$
 \sum_{u\ne0}M_N(|Gu|)\ge 2^h,\qquad
 M_N(w)=0\quad\text{if }s=1-w/N<\ell-N^{-1/4},
 \tag{2}
$$
for all sufficiently large $N$, and on their support
$$
 M_N(w)\le\exp\{N[\Psi(\max(s,\ell))+o(1)]\}
 \tag{3}
$$
uniformly in $w$.

**Proof.** On $\mathbb F_2^N$ use the characters $\chi_B(v)=(-1)^{\sum_{j\in B}v_j}$ indexed by subsets of $[N]$. Normalize the sum of the characters on level $j$ as
$$
 e_j(v)=\binom Nj^{-1/2}\sum_{|B|=j}\chi_B(v),\qquad
 X_*(v)=N-2|v|=\sum_{i=1}^{N}\chi_{\{i\}}(v).
$$
The $e_j$ are orthonormal under uniform averaging by cancellation of every nonconstant character. Multiplication by $X_*$ links only neighboring levels, with coefficient $\sqrt{(j+1)(N-j)}$ between $e_j$ and $e_{j+1}$. Indeed multiplication toggles one position of $B$, and every set of size $j+1$ can be obtained from $j+1$ smaller sets.

Take $t=\lfloor\tau N\rfloor$, $b=\lfloor\sqrt N\rfloor$ and
$$
 Q=\sum_{i=1}^b\sin\frac{\pi i}{b+1}\ e_{t-b+i},\qquad
 \nu=(2\ell-1)N-N^{3/4}.
$$
On this band the two-neighbor recurrence and the sine addition law give, coefficientwise in the $e_j$ basis,
$$
 X_* Q\ \ge\ 2\sqrt{(t-b)(N-t)}\cos\frac{\pi}{b+1}\ Q .
$$
Outside the band all new coefficients are nonnegative. The multiplier equals $(2\ell-1)N+O(\sqrt N)$ since $2\sqrt{\tau(1-\tau)}=2\ell-1$. Thus $(X_*-\nu)Q$ dominates $N^{3/4}Q/2$ coefficientwise for large $N$. The same order holds in character coefficients. Products of characters are characters, so multiplication by $Q$, with nonnegative coefficients, preserves that order. Consequently $F_*=(X_*-\nu)Q^2$ has nonnegative Fourier coefficients and constant coefficient at least $N^{3/4}\mathbb E Q^2/2$, which tends to infinity by orthonormality.

The average of a character on $Gu$ over **all** tags $u$ is zero or one, by linearity, even when $G$ has a kernel. So $\sum_u F_*(Gu)$ is at least $2^h$ times the constant coefficient. Removing $u=0$ costs at most
$$
 O(N)b^2\max_{t-b<j\le t}\binom Nj
 \le \exp\{N[J(\tau)+o(1)]\}=o(2^h).
$$
Take $M_N(|v|)=\max(0,F_*(v))$. These values are radial by symmetry, and positivity requires $s>\ell-N^{-1/4}/2$. This proves (2). For the pairwise variant the identical estimate holds with $2^{-h}\sum_{i\ne j}$ in place of $\sum_{u\ne0}$. Indeed the average of $\chi_B(c_i\oplus c_j)$ over all ordered pairs is the square of the mean of $\chi_B(c_i)$, which is nonnegative. Removing the diagonal after normalizing by $2^h$ costs exactly $F_*(0)$, as before.

To bound a level, its unnormalized sum is the coefficient of $Z^j$ in
$(1+Z)^{N-w}(1-Z)^w$. On the circle of radius $r=r_s$ for $s\ge\ell$ the maximum modulus occurs at the positive real point. In fact the log modulus divided by $N$ is
$$
 \tfrac{s}{2}\ln(1+r^2+2r v)+\tfrac{1-s}{2}\ln(1+r^2-2r v),
 \qquad v=\cos(\arg Z).
$$
It is concave in $v$, and its derivative at $1$ is nonnegative precisely when $2s-1\ge2r/(1+r^2)$. Equality holds at $s=\ell$, $r_\ell=\sqrt{\tau/(1-\tau)}$, and $r_s$ decreases thereafter. For $s$ just below $\ell$ use $r_\ell$ instead. The maximum log modulus per coordinate differs from its value at $\ell$ by $o(1)$ uniformly there, since $r_\ell<1$.

The coefficient is bounded in absolute value by the maximum modulus times $r^{-j}$ by averaging around the circle. The radii lie in a compact subinterval of $(0,1)$. Uniformly on the band,
$\ln\binom Nj=NJ(\tau)+o(N)$ by
$$
 (b'+1)^{-1}\exp(b'J(j/b'))\le\binom{b'}j\le\exp(b'J(j/b')),
 \tag{4}
$$
which follows by bounding the modal probability of a binomial law of parameter $j/b'$ between $1/(b'+1)$ and $1$. Thus the squared normalized levels satisfy (3). The polynomially many levels can be bounded by their maximum times the band length. Summation and the extra factor $X_*-\nu$ cost only polynomial factors, proving the lemma.

## 3. A lower bound for each individual tag

For any sequence of tags with $1-w/N\to s\in[\ell,1]$, assume $h/N$ stays bounded and has lower limit at least $R$. Write $B_*=(2-2R)L-J(z)$ and $\kappa(\delta)=\Psi(\ell+\delta)-\Psi(\ell)$. We will show that the lower limit of the natural log of expected charge divided by $N$ is at least
$$
 B_*+\kappa(s-\ell)=(1-2R)L+\Psi(s).
 \tag{5}
$$
Here $\Psi(\ell)=L-J(z)$ follows by substituting $r_\ell$ and using $(1+r_\ell)^2=2\ell/(1-\tau)$ and $(1-r_\ell)^2=2z/(1-\tau)$.

Suppose first that the tag is interpolated. Pass to a subsequence on which $\ln|C|/b_S\to L-J(\lambda)$ with $0\le\lambda\le1/2$. Fix
$$
 p=0.41378794144274952615767361502343 .
$$
For any $0\le g\le s\lambda$, with $a=s\lambda$, $b=1-a$, a lower bound on the rate is the smaller of
$$
 F=R J(p)+s[L-J(\lambda)+J(g/s)],\qquad
 G_*=R J(1/2+p)+a f(g/a)+b f(g/b).
 \tag{6}
$$
Use the continuous zero-mass convention. These are the two possible costs forced by a single test of the degree set.

Indeed take a small $\epsilon>0$. If $(\lfloor(p-\epsilon)h\rfloor,\lfloor\max(0,g/s-\epsilon)b_S\rfloor)\in E$, one summand of $V$ yields the first rate as $\epsilon\downarrow0$, by (4). Otherwise use $|X|=h/2+o(h)$ and $|D|/b_S\in[\lambda-o(1),1-\lambda+o(1)]$, jointly with probability tending to one. To justify this under the entropy hypothesis, in a cube of dimension $d_0$ any event of uniform measure at most $2^{-\gamma m}$ and actual probability $p_0$ gives entropy at most $1+d_0-\gamma m p_0$. This follows by recording membership and bounding the conditional entropies by the logarithms of the respective set sizes. Hence $p_0=o(1)$ for every fixed $\gamma>0$. For $X$ each fixed positive relative deviation from half has exponentially small uniform probability by (4) and $h=\Omega(m)$. For the second assertion, for any fixed $0<\eta<\lambda$ the balls of radius $(\lambda-\eta)b_S$ around the words of $C$ and their complements have combined relative size at most $2|C|(b_S+1)\exp(b_S[J(\lambda-\eta)-L])=2^{-\Omega(m)}$ or smaller, since $b_S=\Omega(m)$ and $J(\lambda-\eta)<J(\lambda)$. The entropy observation applies. Let the two tolerances go to zero sufficiently slowly. At $\lambda=0$ the interval is automatic.

Within the frequency class $|a'|=\lfloor h/2\rfloor$, $|b'|=\lfloor N/2\rfloor$, consider intersections nearest to
$$
 \frac{|X|\pm(p-\epsilon/2)h}{2},\qquad
 \frac{|D|\pm\max(0,g/s-\epsilon/2)b_S}{2}.
$$
Both signs in each coordinate are feasible up to bounded integer rounding on the typical event. For the second this uses $\min(|D|,N-|D|)\ge\lambda b_S-o(N)$, with the nearest feasible central integer sufficient at zero deviation. Choose in each coordinate the sign farther from its center. The floors of twice the distances then dominate the absent degree pair for all large sizes, including the automatic second inequality at degree zero. Downward closure puts all frequency pairs realizing these intersections on the exceptional list.

Their number is
$$
 \binom{|X|}{k_H}\binom{h-|X|}{\lfloor h/2\rfloor-k_H}
 \binom{|D|}{k_S}\binom{N-|D|}{\lfloor N/2\rfloor-k_S}.
$$
By (4), symmetry and continuity, the hidden part gives at least $R J(1/2+p)$ in the limit as $\epsilon\downarrow0$. For any limit $a'$ of $|D|/N$ the suffix gives $a'f(g/a')+(1-a')f(g/(1-a'))$. This function is concave in $a'$ by concavity of the entropy perspective, and symmetric around $1/2$. Since $a'\in[a,1-a]$ its minimum is attained at an endpoint, giving (6). Continuity at zero mass follows from $0\le f\le L$. The typical event has probability $1-o(1)$ and the bound is uniform there by subsequence compactness. This proves the claimed minimum, permitting either case along subsequences.

## 4. A witness throughout the forced interval

Write $s=\ell+\delta$, $0\le\delta\le z$. The key estimate is
$$
 \min(F,G_*)\ge B_*+\kappa(\delta)
 \quad\text{for every }\lambda\in[0,1/2]
 \tag{7}
$$
using the following explicit $g$. All input decimals are exact.
$$
 \begin{aligned}
 x&=0.470131496670252983963712754298180462,\\
 d&=0.428742498055118116645754024337372652,\\
 k&=0.416805852806946808349750613338067247,\\
 c&=0.080898094308146027431714342367948311.
 \end{aligned}
$$
Let $y(\lambda)=d+k(\lambda-x)-2(\lambda-x)^2$ for $.4\le\lambda\le.5$, use $y(\lambda)=\lambda$ up to $.38$, and interpolate linearly from $.38$ to $.4$. Set
$$
 g=\ell y(\lambda)-c\delta\min(1,\lambda/.38).
 \tag{8}
$$
In particular $g$ depends on the active fraction $s$, which is necessary for our estimate away from $s=\ell$. The inequalities $0\le g\le s\lambda$ follow from $c z<.03$, $\ell>.631$, and $y\le\lambda$ (on the curved piece $0<y'<.7$ and $y(.4)<.4$).

The derivative of $P(s,r)$ with respect to $r$ vanishes at $r_s$ by its quadratic formula. Thus
$$
 \Psi'(s)=4\operatorname{atanh}(r_s),\qquad
 L_0:=\Psi'(\ell+) = \ln(\ell/z)\in(.538,.539).
$$
The derivative decreases, so $\kappa(\delta)\le L_0\delta$. Direct enumeration has rate at least $(R+s)L$, which exceeds (5) since $(R+\ell)L-B_*>.007$ and $L>L_0$. This handles the direct case. We now prove (7).

### 4.1. Neighborhood of the point of contact

Take $0\le\delta\le.002$, $.46\le\lambda\le.48$. At $(\delta,\lambda)=(0,x)$ both functions $H\in\{F,G_*\}$ satisfy
$$
 H-B_*>1.19\cdot10^{-24},\qquad
 |H_\lambda|<10^{-28},\qquad |H_\delta-L_0|<10^{-28}
 \tag{9}
$$
by Section 6. We bound their variation from below.

Write $u=g/a$, $v=g/s$, $r=g/b$, $D=\operatorname{atanh}(u)+\operatorname{atanh}(r)$, $W=\tfrac12\ln((1-r^2)/(1-u^2))$ and $g'=\ell y'(\lambda)$. Differentiation gives
$$
 \begin{aligned}
 F_\lambda&=-sJ'(\lambda)+g'J'(v),&
 F_\delta&=L-J(\lambda)-\ln(1-v)-c J'(v),\\
 (G_*)_\lambda&=sW-g'D,&
 (G_*)_\delta&=\lambda W+cD.
 \end{aligned}
$$
Here $J'(v)=\ln((1-v)/v)$. At $\delta=0$, throughout the indicated range of $\lambda$,
$$
 \begin{gathered}
 .290<a<.304,\quad b>.696,\quad .901<u<.923,\quad .377<r<.393,\\
 .424<v<.433,\quad .238<g'<.289,\quad
 |g'-su|<.346,\quad |g'+sr|<.538 .
 \end{gathered}
$$
To check these bounds at the endpoints, observe that $y$ increases, $y'$ decreases, $y/\lambda$ decreases since $\lambda y'-y<0$, and $r$ increases. For the last two bounds use $s<.632$ and the preceding intervals. Differentiating once more gives, at $\delta=0$,
$$
 \begin{aligned}
 F_{\lambda\lambda}&=\frac{s}{\lambda(1-\lambda)}
             -\frac{(g')^2}{g(1-v)}-4\ell J'(v),\\
 (G_*)_{\lambda\lambda}&=4\ell D-
  \frac{(g'-su)^2}{a(1-u^2)}-\frac{(g'+sr)^2}{b(1-r^2)},\\
 F_{\lambda\delta}&=-J'(\lambda)+\frac{g'(v+c)}{g(1-v)},\\
 (G_*)_{\lambda\delta}&= W+\frac{(g'-su)(c+\lambda u)}{a(1-u^2)}
                  +\frac{(g'+sr)(c-\lambda r)}{b(1-r^2)} .
 \end{aligned}
$$
The displayed bounds give $H_{\lambda\lambda}>.9$ and $|H_{\lambda\delta}|<5$. For example $D>1.47+.39$, so the second derivative in the second row exceeds
$4(.631)(1.86)-.346^2/[.290(1-.923^2)]-.538^2/[.696(1-.393^2)]>1.4$.
In the last row $0<W<1$ and the other terms are negative with combined magnitude below $4.4$. For the first two derivatives of $F$ used here, $g>.267$, $0<J'(v)<.31$ and $0<J'(\lambda)<.17$ suffice.

For the whole rectangle, $g>.267$, $v<.433$, $u<.923$, $r<.394$, $a>.290$, $b>.695$. For instance $g\le.27321$ and $b>.695$ give the stated upper bound on $r$. Therefore
$$
 F_{\delta\delta}=-\frac{(v+c)^2}{g(1-v)}>-8,\qquad
 (G_*)_{\delta\delta}
 =-\frac{(c+\lambda u)^2}{a(1-u^2)}
  -\frac{(c-\lambda r)^2}{b(1-r^2)}>-8.
$$
First integrating in $\lambda$ along $\delta=0$ and then in $\delta$, with $e=|\lambda-x|$, gives
$$
 H\ge B_*+L_0\delta+.45e^2-5e\delta-4\delta^2
 \ge B_*+L_0\delta-18\delta^2.
$$
The positive margin in (9) absorbs both derivative residuals. On the other hand, $\operatorname{atanh}'\ge1$ and
$$
 r_\ell-r_{\ell+t}=\frac{\sqrt{(2\ell-1)t+t^2}-t}{1-\tau}.
$$
Integrating the derivative difference yields
$$
 L_0\delta-\kappa(\delta)
 \ge \frac{8\sqrt{2\ell-1}}{3(1-\tau)}\delta^{3/2}
       -\frac{2\delta^2}{1-\tau}
 \ge 1.38\delta^{3/2}-2.04\delta^2\ge18\delta^2 .
$$
This proves (7) on the rectangle.

### 4.2. Chords on the remainder

For fixed $\lambda$ the two rates in (6) are concave in $\delta$ because $g$ is affine there and the entropy perspectives are concave. We use an affine upper bound $U(\delta)$ on $\kappa(\delta)$ in each of the nine intervals in Section 6. It suffices to check $H-B_*-U$ at the two interval endpoints for each allowed $\lambda$. On the first interval the central rectangle has already been treated, so only $\lambda\le.46$ or $\lambda\ge.48$ is needed.

For $0\le\lambda\le.38$, write $g/s=\beta\lambda$ with $0\le\beta\le1$ independent of $\lambda$. Here $F$ is convex in $\lambda$, since
$$
 \frac{1}{s}F_{\lambda\lambda}=
 \frac{1}{\lambda(1-\lambda)}-
 \frac{\beta}{\lambda(1-\beta\lambda)}\ge0
$$
on the interior. Use its tangent at $.22$, evaluated at both ends. The rate $G_*$ is concave in $\lambda$ on this piece by the same perspective property, so check its endpoints.

For $.38\le\lambda\le.5$ use knots $j/200$, $76\le j\le100$, including the corner $.4$. Between successive allowed knots, with spacing $\Delta=.005$, the deficit of $F$ below its chord is at most $5\Delta^2/8$. Indeed $sJ(g/s)$ is concave since $g$ is concave on each single mesh interval (the corner at $.4$ is a knot) and $J$ is increasing up to $1/2$. The remaining term $-sJ(\lambda)$ has second derivative at most $1/(.38\cdot.62)<5$. Subtracting a quadratic of curvature $5$ proves the chord bound.

On the linear piece $G_*$ is concave. On the curved piece replace $g$ by the chord of $g$ between two successive knots. The resulting rate is concave there and matches the original values at both ends. Returning from the chord to $g$ adds at most $\ell\Delta^2/2$ to its argument. The magnitude of the derivative of $G_*$ in that argument is bounded by
$$
 \operatorname{atanh}(.975)+\operatorname{atanh}(.5)<2.8.
$$
Indeed $g/a\le y(.4)/.4<.975$ and $g/b\le.5$ because the latter ratio increases with $\lambda$ and at $\lambda=.5$ the inequality $g\le b/2$ holds at both endpoints $\delta=0,z$ and is affine in $\delta$. The same bounds hold for smaller arguments. Thus the chord deficit is below $.9\Delta^2$. Both deficits are smaller than $23\cdot10^{-6}$, covered by the endpoint margins in Section 6. This completes (7).

## 5. From individual tags to the theorem

Combining Sections 3 and 4 proves (5) by taking a subsequence realizing the lower limit, then passing to a fixed mode and, if necessary, a limiting normalized log cover size. The proof applies also when $1-w/N$ approaches $\ell$ from below.

Pass to any subsequence with a limiting $N/m$. If this limit is at least $A$, projection suffices. If it is zero, every tag costs at least one, the total tag multiplicity after any normalization is $2^{h_0}(2^h-1)$ and $h\ge m/2-o(m)$, proving (1). In the remaining case $N\to\infty$, $h/N$ is bounded and $\liminf h/N\ge R$. On all weights where $M_N(w)>0$, (3) and (5) imply
$$
 \mathbb E[\text{charge at the tag}]
 \ge 2^{(1-2R)N-o(N)}M_N(w).
$$
The error is uniform over tags. Otherwise along an offending subsequence we could select a violating tag and pass to a limit of $1-w/N$, necessarily in $[\ell,1]$ by (2), contradicting (3), (5) and continuity. Apply (2) or its pairwise variant to each outer label separately and then sum to obtain
$$
 W_m\ge 2^{h_0+h+(1-2R)N-o(m)}=2^{m-2RN-o(m)} .
$$
Since $1-2RA=A$, this proves (1) on every such subsequence, hence in general.

## 6. Reproducible rational certificate

All that remains is arithmetic for (9), Section 4.2 and a few inequalities with ample slack. This section supplies the finite checks as part of the proof.

For $\delta=0$, $\lambda=x$ the following are the floors of the indicated quantities multiplied by $10^{34}$ using the rational log approximations below, in order:
$$
 \begin{array}{c|rrrrrr}
 &F-B_*&G_*-B_*&F_\lambda&(G_*)_\lambda&F_\delta-L_0&(G_*)_\delta-L_0\\ \hline
 &14734387250&11990043929&0&7&62&64
 \end{array}
$$
In (6) use $s=\ell$, $g=\ell d$ and in the derivative formulas use $g'=\ell k$. Each unscaled error is below $10^{-42}$, proving (9).

In the grid table below the first two columns are the endpoints of the $\delta$ interval. In the first row take $U=L_0\delta$. In the other rows, with $r$ in column three, use
$$
 U=P(\ell+\delta,r)-L+J(z).
$$
These are affine upper bounds since $r_s$ minimizes $P(s,r)$ over $0<r\le r_\ell$. After multiplying the derivative by $r(1-r^2)/2$, its sign is that of $-(1-\tau)r^2+(2s-1)r-\tau$, nonpositive up to the smaller root $r_s$, then nonnegative up to $r_\ell$. Every listed radius is below $r_\ell$.

The last four columns give lower bounds in units of $10^{-6}$, minimizing over **both** endpoints of each row. In every case subtract $B_*+U$ before taking the minimum.

* Column I uses the tangent to $F$ at $q=.22$, evaluated at $0,.38$. Its slope is $s[\beta J'(\beta q)-J'(q)]$ with $\beta=(\ell-c\delta/.38)/s$.
* Column II uses $G_*$ at zero.
* Columns III and IV use $F,G_*$ respectively at all $j/200$, $76\le j\le100$, omitting $j=93,94,95$ in the first row only. The $.38$ endpoint for $G_*$ is included here.

~~~text
left    right     r           I       II       III      IV
0       .002      slope       4932    204601      48      65
.002    .004      .108117     4877    203843     106     100
.004    .008      .099033     4682    202239     290     248
.008    .016      .087563     4601    199394     767     619
.016    .032      .073775     4520    194583    1987    1452
.032    .064      .058321     4889    186938    4919    3173
.064    .128      .042585     6780    175709   11227    6357
.128    .256      .028419    11681    160639   22822   11927
.256    z         .020277    20248    151863   43642   20317
~~~

For clarity, the following finite arithmetic procedure yields these entries without relying on floating-point computation. For $1\le q\le2$, write $(q-1)/(q+1)=a/b$ in lowest terms, and set
$$
 S(q)=10^{-50}\sum_{i=1,3,\ldots,119}
       \left\lfloor\frac{2\cdot10^{50}a^i}{i b^i}\right\rfloor.
$$
The positive series for $2\operatorname{atanh}(a/b)$ bounds the omitted tail by $9\cdot 3^{-121}/(4\cdot121)<10^{-50}$, and the 60 floors lose at most $60\cdot10^{-50}$. Use $L=S(2)$ in the arithmetic, and for $v>0$ normalize $v=2^e q$ with $1\le q<2$, using $e S(2)+S(q)$ for $\ln v$. Use the definitions of $J,f,J'$ and $\operatorname{atanh}(v)=\ln((1+v)/(1-v))/2$ with these approximations. The normalized exponents have $|e|\le10$ for the log arguments in the tables. Approximate $\tau$ by
$$
 \tfrac12-10^{-55}\left\lfloor\sqrt{\lfloor 10^{110}z\ell\rfloor}\right\rfloor .
$$
The error is at most $10^{-55}$, affecting the grid expressions by less than $20\cdot10^{-55}$ since $|2\ln r+J'(\tau)|<20$ throughout that short interval. Each remaining expression is linear in fewer than 100 log occurrences, with coefficients bounded by 10, giving absolute error below $10^{-42}$. For the grid take the rational minimum in each column, subtract $10^{-42}$ and round down in units of $10^{-6}$. The following pseudocode specifies the loops, where the factors in (6) with zero mass are evaluated as zero.

~~~text
for each row:
    start four empty lists
    for delta in [left, right]:
        s = ell + delta
        B = B_* + U(delta)
        append F(.22) + slope * (q - .22) - B for q in [0,.38] to I
        append G_*(0) - B to II
        for j from 76 through 100:
            if left = 0 and 92 < j < 96: continue
            evaluate (8) and (6) at lambda = j/200
            append F - B to III and G_* - B to IV
    report floor(10^6 * (minimum - 10^(-42))) on each list
~~~

The same formula for logs, with the same error allowance, gives $.127<J(\tau)/L<.128$, $.538<L_0<.539$, and $.0074<(R+\ell)L-B_*<.0075$. For the first comparison one may multiply through by $L$.

## 7. Provenance and limitations

The setting comes from [DepirCheaper](https://www.yukon.org/depircheaper) and its [server-work rules](https://github.com/Layr-Labs/doubly-efficient-pir/blob/f21931ad5a240929bf973f0102e9ad9b93a38e26/rules.md). [sragavan99's hidden-label interpolation](https://github.com/Layr-Labs/doubly-efficient-pir/blob/b24744adc7528dc9df29d9a6f442fe710ee3381f/submission/proof.md) and [yukonautominer's two-weight scheme](https://github.com/Layr-Labs/doubly-efficient-pir/blob/84da83580850d0b86fa910bd97c3f5459edf0a47/submission/proof.md) motivate the counts.

The counting convention, the question about deterministic matrices, the constants, the test of one missing degree pair and the curve at $\delta=0$ come from [FLYING-SNUFALUF, “A three-piece bound on the two-weight PIR correction count,” §§2–5 and 7](https://github.com/Layr-Labs/doubly-efficient-pir/blob/4b07c15011aeac910407cf96be1b990630f288dc/submission/proof.md). That note uses a binomial average or a hypothesis on a single weight's multiplicity. The new steps here are the replacement of this hypothesis by a spectral weight, the extension (8) away from the contact point and the uniform comparison with the spectral exponent. The pairwise variant and entropy relaxation also extend the model. The positive Fourier test uses classical ideas from the first McEliece–Rodemich–Rumsey–Welch bound and the [spectral method of Barg and Nogin](https://arxiv.org/abs/cs/0512025). All estimates used here are derived above.

The theorem leaves open different projection methods, costs that exploit coincidences across tags, nonlinear erasure rules, extra information at the correction stage and different interpolation or exception criteria. In particular it does not certify the costs of any submitted implementation. No prior submission's review status is used as a premise.
