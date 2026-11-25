## 7. Binomial estimates for the enlarged budget

The construction and joint resource accounting are in [proof.md](proof.md).
Write $L=\log_2 n$, $\Lambda=\log_2 L$, $h=H_2(1/4)$,
$g=\log_2 3$, and
\[
 q(a)=\sqrt{2/\pi}\,e^{-2a^2},\qquad
 V(a)=\int_a^\infty q(x)\,dx,\qquad
 \nu=\frac{2}{3\ln 2}.
\]
For sufficiently large $L$ define $a_L>0$ by
$V(a_L)=p_L^0=1/(6L^2)$. This is unique by strict decrease.
For $a>0$, integration by parts gives
\[
 V(a)=q(a)/(4a)-\int_a^\infty q(x)/(4x^2)\,dx .
\]
Bounding the integral above by $V(a)/(4a^2)$ shows
$4a\le q(a)/V(a)\le 4a+1/a$. In particular
$\ln V(a)=-2a^2-\ln a+O(1)$ as $a\to\infty$, whence
$a_L^2=\ln L-\tfrac14\ln\ln L+O(1)$.

For $J_m\sim\operatorname{Bin}(m,1/2)$ put
\[
 V_m(a)=\Pr[J_m\le\lfloor m/2-a\sqrt m\rfloor].
\]
Uniformly for $m=L+O(\log L)$ and
$0\le a\le C\sqrt{\ln L}$ with fixed $C$, we have the relative
estimate
\[
 V_m(a)=V(a)\left(1+
       O\big((a+1)/\sqrt m+(\ln L)^2/m\big)\right).
\]
To prove it, choose fixed $C'>C$ with $(C')^2-C^2>2$.
At each integer $j=m/2-u\sqrt m$ with $|u|\le C'\sqrt{\ln L}$,
Stirling's formula gives
\[
 2^{-m}\binom mj=\frac{q(u)}{\sqrt m}
       \left(1+O\big((1+u^4)/m\big)\right).
\]
Indeed the entropy term in natural logarithms has difference
$-2u^2+O(u^4/m)$ from its value at $m/2$, and the factorial
prefactor has relative error $O((1+u^2)/m)$. Summing these
estimates up to $u=C'\sqrt{\ln L}$ gives relative error
$O((\ln L)^2/m)$. The Riemann sum for decreasing $q$ on
the positive half-line differs from $V(a)$ by
$O(q(a)/\sqrt m)$ plus the omitted tail. Dividing by $V(a)$
costs a factor $O(a+1)$ by the integral bounds above
(and continuity for bounded $a$). For the far binomial tail
use $V_m(u)\le e^{-2u^2}$, obtained by applying exponential
Markov to the sum of independent symmetric signs with
$\cosh z\le e^{z^2/2}$ and optimizing $z$.
Both discarded tails beyond $C'\sqrt{\ln L}$ are $O(L^{-3}V(a))$
by the chosen separation and the lower bound on $V(a)$.
Changing an endpoint by one lattice step obeys the same
relative error bound.

The shell at a reply radius
$r=m/4-\frac12 a_L\sqrt m+\Delta$, with $r$ an integer and
$\Delta=O(\log L)$, satisfies uniformly
\[
 \log_2\binom mr=
 hm-\tfrac g2 a_L\sqrt m-\nu a_L^2+
 g\Delta-\tfrac12\log_2 m+O(1).
\]
This uses $H_2'(1/4)=g$ and $H_2''(1/4)=-16/(3\ln 2)$.
The cross term between $a_L\sqrt m$ and $\Delta$ in the
quadratic term and the cubic Taylor error tend to zero.
The factorial prefactor contributes $-\frac12\log_2 m+O(1)$.
The sum of binomial counts up to such an $r$ is within a
fixed factor of the last term, by the bound below one on
the ratio of each preceding term to the following term.

## 8. Sharp probe scale with the logarithmic storage budget

The selected planner satisfies
\[
 \log_2 T(n)=hL-\tfrac g2 a_L\sqrt L-\nu a_L^2
   +(2h-\tfrac12)\log_2 L+(1-h)\log_2\Lambda+O(1).
\]
The lower estimate concerns the listed profiles and their exact
reply rules, with at most two parts or distinct table dimensions,
under the cap $6nb^2$ for $b=\lceil L\rceil$.

For an upper witness choose minus profiles of width
$t=1+\lceil(\log_2 L)/2\rceil$, modulus $\rho=2^t-1$,
and $p_L=p_L^0(1+2a_L/\sqrt L)$. Let $x=n/(tp_L)$.
Round $x$ up to a multiple of
$2^{\lfloor\log_2 x\rfloor-\lceil\log_2 L\rceil}$, producing
$Y\in[x,(1+1/L)x]$. Its binary expansion uses $O(\log L)$
distinct dimensions with
$m=L+2\log_2 L-\log_2 t+O(\log L)$ and
$m\le L+2\log_2 L-\log_2 t+O(1)$.
In each one choose
\[
 D=\lfloor m/2-a_L\sqrt m+C_0\rfloor .
\]
This is a legal prefix eventually for any fixed $C_0$.
Using $q(a)/V(a)\ge4a$ and the relative estimate in Section 7,
a sufficiently large constant $C_0$ ensures
\[
 K_D/2^m\ge p_L^0(1+4a_L/\sqrt L).
\]
For this implication the downward shift of the Gaussian
threshold by $(C_0-O(1))/\sqrt m$ increases its tail relative to
$V(a_L)$ by at least a constant times $C_0a_L/\sqrt L$,
whereas the binomial relative error is $O(a_L/\sqrt L)$.
The constants in that error can be fixed uniformly in a
neighborhood of $a_L$ before choosing $C_0$.
Since $\rho\ge\sqrt L$ and $\rho/2^m=o(p_L^0a_L/\sqrt L)$,
the minus-profile formula for complete groups gives
\[
 K/(t2^m)\ge(1-1/\rho)K_D/2^m-\rho/2^m
            \ge p_L^0(1+3a_L/\sqrt L)
\]
eventually. Its total rounded-layout capacity exceeds $n$ by
$\Omega(n a_L/\sqrt L)$. The length $tY\le (1+1/L)n/p_L$
is below $6nL^2$ by $\Omega(n L^2 a_L/\sqrt L)$.
Grid rounding loses only $O(n\log L/L^2)$ in either total,
so the witness is admitted by the actual integer grid.
The real cutoffs establish existence, while all protocol
choices use the integer profile search.

The witness has $k\le\lfloor m/4-\frac12a_L\sqrt m+C_0/2\rfloor$.
The two binomial tails and the fixed factor for its two
logical requests therefore cost
\[
 O\left(t\,2^{hm-\frac g2 a_L\sqrt m-\nu a_L^2}/\sqrt m\right)
\]
bits over both roles in each dimension. Uniformly
$a_L(\sqrt m-\sqrt L)=o(1)$ because $m=L+O(\log L)$.
The geometric sum of $2^{hm}$ over the distinct dimensions
is $O((nL^2/t)^h)$, and $t=\Theta(\Lambda)$.
These estimates prove the asserted upper bound.

For the lower bound, discard dimensions $m<L-3\log_2 L$.
Because $K\le b\,2^m$ for each table and dimensions
occur at most twice, these capacities sum to $O(n/L^2)$.
Discard singleton labels too. All remaining $m=L+O(\log L)$,
as $2^m\le 2M$ with $M=6nb^2$. The first five modes have at
most $m+1$ affine labels per table, which can also be discarded
at total cost $O((\log n)^2)$ labels. Suppose that for some
fixed $E>0$ the logarithm of the total probes is at most
\[
 hL-\tfrac g2 a_L\sqrt L-\nu a_L^2+
 (2h-\tfrac12)\log_2 L+(1-h)\log_2\Lambda-E.       \tag{1}
\]

We first bound the remaining high antichain labels of the
first five modes. For a table of dimension $m$ let $K_j$
denote its number of high labels of size $j$. Put
$u=\lfloor j/2\rfloor$, $v=\lceil j/2\rceil$.
The profile's two offset lists cover every disjoint split
into $U,V$ of sizes $u,v$ of each eligible high label.
There are $K_j\binom ju$ such edges. The maximum vertex
degrees of the full split graph are
$\binom{m-u}{v}$ and $\binom{m-v}{u}$.
Counting edges incident to the chosen vertices, the table
must have at least
\[
 \frac{K_j}{\binom mj}\binom m{\lfloor j/2\rfloor}
\]
reply offsets across both roles. The equality in this
count follows by comparing the edge counts for all $j$-sets
and using that the smaller side size is
$\binom m{\lfloor j/2\rfloor}$. The bound applies to affine
staircases too, since their additional parity rule retains
a covered split for every high label. Their profile costs
read all the indicated offsets.

Take $j_0=\lfloor m/2-a_L\sqrt m+C_2\log_2 L\rfloor$ for a
fixed $C_2$ sufficiently large. By the shell estimate of
Section 7 and $m=L+O(\log L)$,
$\binom m{\lfloor j_0/2\rfloor}\ge T(n)$ under (1),
since the increase from $C_2$ can dominate all uniform
$O(\log L)$ differences. Also $j_0<m/2$ for large $n$.
A uniform maximal chain meets an antichain at most once
and meets a particular $j$-set with probability $1/\binom mj$.
Thus the labels of sizes up to $j_0$ number at most
$\binom m{j_0}$. For higher sizes the split bound gives
$K_j\le T(n) f_j$ where
$f_j=\binom mj/\binom m{\lfloor j/2\rfloor}$.
For $j\ge j_0$ with $j+2\le m$, successive same-parity
ratios $f_{j+2}/f_j$ are bounded by a constant less than
one. Indeed their exact ratio is
\[
 \frac{(m-j)(m-j-1)}{(j+1)(j+2)}
       \frac{\lfloor j/2\rfloor+1}{m-\lfloor j/2\rfloor},
\]
which is uniformly at most
$(1+O(1/m))(m-j)^2/(j(2m-j))<1/2$ for
$j\ge .48m$ and large $m$. Here $j_0/m\to1/2$.
Also $f_{j_0+1}\le2 f_{j_0}$ from the adjacent binomial
ratio. Therefore the higher sizes sum to
$O(T(n)f_{j_0})=O(\binom m{j_0})$.
The local binomial estimate of Section 7 and
$q(a_L)/V(a_L)=O(a_L)$ give
\[
 \binom m{j_0}/2^m = O(p_L^0 a_L/\sqrt L)=o(p_L^0).
\]
So these antichain capacities are uniformly at most
$(1-\eta)p_L^0G$ for some fixed $\eta>0$ under (1).

For every other remaining part write $R_*=k$ for its
Fourier radius or $R_*=R_1$ for its band radius, and use
$t=1$ in bands. Its cost is at least $t\binom m{R_*}$
on its worst branch by the main proof. Set
\[
 d=L+2\log_2 L-\log_2\Lambda-m,\qquad v=t/\Lambda,\qquad
 r_m^-=\left\lfloor m/4-\tfrac12 a_L\sqrt m+
                \frac{hd-\log_2 v-E}{g}+C_1\right\rfloor .
\]
The shell estimate shows that
$\log_2(t\binom m{r_m^-})$ is at least the right side of (1)
plus $gC_1-O(1)$, uniformly for each fixed $E$ with the
error constant independent of it for sufficiently large $L$.
The binomial coefficients are nondecreasing through
$m/2$, and the permitted radii are at most $m/2$.
Choose $C_1$ large enough to force $R_*<r_m^-$ under (1).
In particular,
\[
 R_*\le m/4-(a_L/2+\delta_m)\sqrt m,\qquad
 \delta_m=\frac{E-hd+\log_2 v-gC_1}{g\sqrt m}
              =O(\log L/\sqrt L).
\]

For Fourier profiles, $D=m/2-a\sqrt m$ with
$a\ge a_L+2\delta_m-O(m^{-1/2})$ by the rounding in $k$.
The relative binomial estimate can therefore be applied at
this lower cutoff, using monotonicity if the actual
degree is smaller. In a minus profile or a plus profile
with $t>1$, the ratio to virtual capacity loses a factor
at least $\kappa 2^{-t}$ relative to $p_L^0$ for some fixed
$\kappa>0$, because $1/\rho\ge 2^{-t}$ for minus and
$1/(t+1)\ge 2^{-t}$ for plus.
For $\epsilon=O(\log L/\sqrt L)$,
\[
 V(a_L+\epsilon)/V(a_L)
  =1-\frac{q(a_L)}{V(a_L)}\epsilon+O(a_L^2\epsilon^2).
\]
This follows by Taylor expansion since
$V''(a)=4a q(a)$ and $q(a_L+\epsilon)/q(a_L)=1+o(1)$.
The remainder is $o(a_L/\sqrt L)$ here. Combining this
with the uniform relative binomial error and replacing
$\sqrt m$ by $\sqrt L$ gives, for
$\lambda_L=2q(a_L)/(g a_L V(a_L))$,
\[
 \frac{K}{G}\le p_L^0\left(
 1+\frac{a_L}{\sqrt L}
 \left[-\lambda_L E+O(1)+\lambda_L(hd-\log_2 v)
                    -\kappa\frac{\sqrt L}{a_L}2^{-t}\right]\right).
                                                        \tag{2}
\]
The $\lambda_L$ stay bounded above and away from zero.
The $O(1)$ is independent of fixed $E$ for large $L$.
For packed or unpacked ternary profiles ($t=1$) we instead
have $G\ge g2^m$ and $K/G\le(1/g+o(1))p_L^0$,
a fixed gap below $p_L^0$.

A compact band also has a fixed gap below $p_L^0$. Write
$D=m/2-a\sqrt m$ and $\ell=m/2-z\sqrt m$.
The radius bound and rounding in $R_1=D-\lceil\ell/2\rceil$
give $z\le a+u$ where $u=a-a_0\ge0$ and
$a_0=a_L+2\delta_m-1/\sqrt m$. In fact $z\ge a$ by legality.
We have $V_m(a_0)=(1+o(1))p_L^0$ uniformly.
If $u\ge1/a_L$, then
$K/2^m\le V_m(a_0+1/a_L)\le(e^{-3}+o(1))p_L^0$
using $q(a)/V(a)\ge4a$ and Section 7.
If $u<1/a_L$, then
\[
 K/2^m=V_m(a)-V_m(z+1/\sqrt m).
\]
By $q(a)/V(a)\le4a+1/a$ on this short interval,
$V(z+1/\sqrt m)/V(a)\ge e^{-6}$ for large $L$.
Relative binomial approximation gives
$K/2^m\le(1-e^{-6}+o(1))p_L^0$.
In both cases $G/2^m=1-V_m(z+1/\sqrt m)=1-o(1)$.
This proves the fixed gap assertion. The bands, antichains
and ternary profiles therefore satisfy
$K/G\le p_L^0(1-\lambda_L E a_L/\sqrt L)$ for any fixed $E$
and sufficiently large $L$.

To sum (2), the remaining Fourier lengths obey
$G/(nL^2)\le2v2^{-d}$. For $d\ge0$,
$v(hd-\log_2 v)_+\le C 2^{hd}$ by maximizing
$y(-\log_2 y)_+$ over $y>0$ with $y=v2^{-hd}$.
The weighted positive errors from these dimensions,
with weights $G/(nL^2)$, sum to
$O(\sum_{d\ge0}2^{-(1-h)d})=O(1)$ by the bounded
multiplicity of dimensions. For $d<0$ the error is bounded
above uniformly. If $t\ge\Lambda/4$ then $-\log_2 v\le2$.
Otherwise $\sqrt L\,2^{-t}/a_L\ge L^{1/4}/a_L$,
which dominates the possible $\log_2\Lambda$ term.
Their weighted error sum is $O(1)$ by the storage cap.

Let $W$ be the total length of remaining parts. The uniform
estimates show $K/G\le (1+o(1))p_L^0$ under (1), so capacity
after the discarded labels implies $p_L^0 W\ge n/2$ eventually.
Summing all ratios including (2) and adding discarded
capacities now gives
\[
 n\le p_L^0W-\lambda_L E\,p_L^0W a_L/\sqrt L
                      +O(n a_L/\sqrt L).
\]
But $p_L^0W\le n(b/L)^2=n+O(n/L)$.
Since $\lambda_L$ is bounded below, a sufficiently large
fixed $E$ contradicts this inequality. This establishes
the sharp lower estimate for the stated profiles.

## 9. Comparison and resource tradeoff

The predecessor with the shared cap $6n$ has probe scale
$hL-gc_W\sqrt L-\frac12\log_2 L+(1-h)\log_2\log_2 L+O(1)$
on the logarithmic scale, where $V(2c_W)=1/6$.
The proof of that lower scale uses the same bounded
multiplicity of dimensions. In the linear-cap regime, a
bounded-width Gaussian estimate at $2c_W$ is sufficient,
and the storage-constrained capacity ratio forces radii
around $m/4-c_W\sqrt m$. The exact earlier argument is
cited in the attribution. The new scale saves
$(g/2+o(1))\sqrt{L\ln L}$ from $hL$, since $a_L\sim\sqrt{\ln L}$.
This strictly improves the predecessor's probe count
asymptotically. At every finite size the planner can still
choose its earlier layouts because the cap only increases.
The larger tables use the permitted $O(n(\log n)^2)$ storage
and $O(n(\log n)^3)$ addressed preprocessing, together with
the stated online bounds.
