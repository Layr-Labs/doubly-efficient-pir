## 7. Capacity limits for the Fourier and compact modes

The protocol, planner, and bit accounting are in [proof.md](proof.md).
Write $h=H_2(1/4)$, $g=\log_2 3$, $L=\log_2 n$, and
\[
 Q(a)=\tfrac12+\sqrt{2/\pi}\int_0^a e^{-2z^2}\,dz,\qquad
 A(c)=1-Q(2c).
\]
Let $c_W>0$ solve $A(c_W)=1/6$. Existence and uniqueness follow
from the strict increase of $Q$ from $1/2$ to $1$ on the positive
half-line. Also $c_W>1/40$, since
$Q(1/20)\le1/2+(4/5)(1/20)<5/6$.

For $J_m\sim\operatorname{Bin}(m,1/2)$, the distribution function
of $(m/2-J_m)/\sqrt m$ differs uniformly from $Q$ by $O(m^{-1/2})$.
This is the Berry–Esseen bound for $m$ independent symmetric signs,
which have unit variance and finite absolute third moment. The
factor $1/2$ in the normalization matches the variance of $Q$.
Rounding a threshold changes the Gaussian estimate by $O(m^{-1/2})$,
since $Q'$ is bounded. [Berry's proof](https://doi.org/10.1090/S0002-9947-1941-0003498-3).

In a Fourier prefix with width $t$, degree $D=m/2-a\sqrt m$,
and probe radius $k=\lfloor D/2\rfloor$,
\[
 K/(t2^m)=1-Q(a)+O(m^{-1/2}).
\]
Thus $k\le m/4-c\sqrt m$ gives $a\ge2c-O(m^{-1/2})$ and
$K/(t2^m)\le A(c)+O(m^{-1/2})$. The length for a wide
prefix ($t>1$) is $G=(t+1)2^m$. In that case
\[
 K/G\le\tfrac{t}{t+1}\big(A(c)+O(m^{-1/2})\big).
\]
For $t=1$ even packed ternary profiles have $G\ge g2^m$,
so their ratio is at most $A(c)/g+O(m^{-1/2})$.
All errors are uniform in the endpoints and widths.

For a compact band write $D=m/2-a\sqrt m$ and
$\ell=m/2-z\sqrt m$. The same normal estimate gives
$K/2^m=Q(z)-Q(a)+O(m^{-1/2})$ and $G/2^m=Q(z)+O(m^{-1/2})$.
Together with $G/2^m\ge1/2$ this gives
$K/G=1-Q(a)/Q(z)+O(m^{-1/2})$. If
$R_1\le m/4-c\sqrt m$, then $a-z/2\ge c-1/(2\sqrt m)$
because $R_1=D-\lceil\ell/2\rceil$. Denote
\[
 F_c=\max_{a\ge 2c}\big(1-Q(a)/Q(2a-2c)\big),\qquad c>0 .
\]
The maximum exists by continuity, positivity at an interior
point, and the bound $1-Q(a)\to0$. The function decreases
with $c$ because the feasible interval shrinks and the objective
decreases at each common point. For $c'=c-1/(2\sqrt m)>0$
the ratio bound is $K/G\le F_{c'}+O(m^{-1/2})$.

Here is an exact check that $F_{1/40}<1/6$. Put $f=Q'/Q$.
The derivative of $\ln(Q(2a-2c)/Q(a))$ is
$2f(2a-2c)-f(a)$. At a critical point the derivative of
$\ln(f(2a-2c)/f(a))$ is $-12a+16c<0$, using
$f'(a)/f(a)=-4a-f(a)$. Thus every critical point is a strict
downward crossing. Since the objective is zero at the boundary
and tends to zero at infinity with positive values inside, its
maximizer is the unique critical point.
For $0\le z\le61/100$ use the rational polynomials
\[
 E_j(z)=\sum_{k=0}^j\frac{(-2z^2)^k}{k!},\qquad
 I_j(z)=\sum_{k=0}^j\frac{(-2)^k z^{2k+1}}{k!(2k+1)}.
\]
The alternating Taylor sums give $E_5\le e^{-2z^2}\le E_6$ and
$Q_-=1/2+(797/1000)I_5\le Q\le Q_+=1/2+(4/5)I_6$.
At $c=1/40$ the derivative sign is that of
$2e^{-2z^2}Q(a)-e^{-2a^2}Q(z)$ for $z=2a-1/20$.
Direct rational substitution gives
\[
\begin{aligned}
2E_5(3/5)Q_-(13/40)-E_6(13/40)Q_+(3/5)&>4/1000,\\
2E_6(61/100)Q_+(33/100)-E_5(33/100)Q_-(61/100)&<-5/1000,\\
Q_-(13/40)&>7418/10000,\\
Q_+(61/100)&<8899/10000 .
\end{aligned}
\]
The optimizer lies between $13/40$ and $33/100$, so
$F_{1/40}\le1-Q(13/40)/Q(61/100)<1/6$ because
$6\cdot7418>5\cdot8899$.

## 8. Sharp scale at the shared table cap

For the selected planner,
\[
 \log_2 T(n)=hL-gc_W\sqrt L-\tfrac h2\log_2 L+O(1).
\]
The lower bound concerns the listed profiles and exact reply rules,
with at most two parts or distinct table dimensions, under $6n$.

For the upper bound take a witness width $t=\lceil\sqrt L\rceil$
for every part, which is available for large $n$. Let
$p_L=1/6+2/\sqrt L$ and $x=n/(t p_L)$. Round $x$ upwards to a
multiple of $2^{\lfloor\log_2 x\rfloor-\lceil\log_2 L\rceil}$.
The result $Y$ lies in $[x,(1+1/L)x]$. Use one table per power of
two in the binary expansion of $Y$. There are $O(\log L)$ of them,
with dimensions $m=L-\log_2 t+O(\log L)$ and
$m\le L-\log_2 t+O(1)$. In each dimension take
\[
 D=\lfloor m/2-2c_W\sqrt m+C_0\rfloor
\]
for a sufficiently large fixed $C_0$. This is a legal prefix
eventually. By $Q'(2c_W)>0$ and the uniform error bound in
Section 7, we can choose $C_0$ so that
$K/(t2^m)\ge1/6+3/\sqrt L$ for all these dimensions.
The total bit capacity before rounding exceeds $n$ by at
least $tY/\sqrt L$. The combined table length is $(t+1)Y$
and is below $6n$ by $\Omega(n/\sqrt L)$, since
$1+1/t\le1+1/\sqrt L$, $6p_L=1+12/\sqrt L$, and the
relative virtual rounding error is at most $1/L$.
The grid loses at most $O(u_g\log L)=O(n\log L/L^2)$
in either total, so it accepts this layout eventually.
Real constants specify an existence witness here. The protocol
uses only the integer choices in the public search.

The radius of each witness is at most
$r_m^+=\lfloor m/4-c_W\sqrt m+C_0/2\rfloor$.
Stirling's formula and the entropy derivative at $1/4$ give
$\binom m{r_m^+}=O(2^{hm-gc_W\sqrt m}/\sqrt m)$.
The preceding binomial terms decrease geometrically, with ratio
bounded above by a constant less than one because
$r_m^+=m/4+O(\sqrt m)$. The two offset tails and both roles
therefore use $O(t\,2^{hm-gc_W\sqrt m}/\sqrt m)$ probes in
each part. Here $\sqrt m=\sqrt L+O(\log L/\sqrt L)$.
Sum $2^{hm}$ over distinct dimensions up to
$L-\log_2 t+O(1)$ to obtain $O((n/t)^h)$. Multiplication by
$t/\sqrt L$ gives $O(n^h3^{-c_W\sqrt L}L^{-h/2})$ probes,
as required.

For the lower bound, the sum of capacities in dimensions
$m<L-3\log_2 L$ is $O(n/L^2)$, since every capacity is at most
$b2^m$, where $b=\lceil L\rceil$, and each dimension occurs at
most twice. A singleton contributes at most one position per
part. All other dimensions have $m=L+O(\log L)$, since
$2^m\le12n$ for any stored table. The first five profiles have
antichains of high labels and at most $m+1$ affine labels.
A uniform maximal chain meets each subset $W$ with probability
$1/\binom m{|W|}$ and meets any antichain in at most one label.
Thus their capacities are at most
$\binom m{\lfloor m/2\rfloor}+m+1=O(2^m/\sqrt m)$.
Their total virtual length is $O(n)$ under the cap, so the
capacities outside the relevant bands and Fourier prefixes
sum to $O(n/\sqrt L)$.

Suppose for some fixed $E>0$ the worst-case probes are at most
$2^{hL-gc_W\sqrt L}L^{-h/2}2^{-E}$. For each remaining part use
radius $R=R_1$ for a band or $R=k$ for a Fourier prefix. Use
$t=1$ for bands. Every such part costs at least
$t\binom mR$ probes on its worst branch by Section 3 of the
main proof, so this also lower bounds the total worst-case
probe count. Let
\[
 d=L-\tfrac12\log_2 L-m,\qquad v=t/\sqrt L,\qquad
 r_m^-=\left\lfloor m/4-c_W\sqrt m+
             \frac{hd-\log_2 v-E}{g}+C_1\right\rfloor.
\]
Uniformly over these dimensions and widths, $|r_m^--m/4|$
is at most $(c_W+1)\sqrt m$ eventually for each fixed $E$.
Stirling and Taylor expansion on that interval give
\[
 \log_2\!\left(t\binom m{r_m^-}\right)
 \ge hm+g(r_m^--m/4)-\tfrac12\log_2 m+\log_2 t-O(1)
 \ge hL-gc_W\sqrt L-\tfrac h2\log_2 L-E+gC_1-O(1).
\]
The error constants here are independent of $E$, with the
large-$n$ threshold allowed to depend on it. The binomial
coefficients are nondecreasing up to each allowed maximum
radius, which is at most $m/2$. Fix $C_1$ large enough.
The hypothesized probes then force $R<r_m^-$ and
$R\le m/4-(c_W+\delta_m)\sqrt m$, where
\[
 \delta_m=\frac{E-hd+\log_2 v-gC_1}{g\sqrt m}=O(\log L/\sqrt L).
\]

For a wide prefix use the ratio bound in Section 7 and the Taylor
expansion $A(c_W+\delta)=1/6-s\delta+O(\delta^2)$ with
$s=2Q'(2c_W)>0$. Since $A(c_W+\delta_m)$ stays bounded below by
a positive constant, the prefactor $t/(t+1)$ decreases the ratio
by at least $\kappa/(t+1)$ for a fixed $\kappa>0$. The error
$O(\delta_m^2)$ is $o(L^{-1/2})$. Replacing $1/\sqrt m$ by
$1/\sqrt L$ makes an $o(L^{-1/2})$ error as well. Setting
$\lambda=s/g$ and using $\sqrt L/(t+1)\ge1/(2v)$ yields
\[
 K/G\le \tfrac16+
 \frac{-\lambda E+O(1)+\lambda(hd-\log_2 v)-\kappa/(2v)}{\sqrt L}.
\]
The $O(1)$ is independent of fixed $E$ for sufficiently large $L$.
For compact bands and packed ternary prefixes there is a fixed
gap below $1/6$ by Section 7. The band bound uses $c_W>1/40$
and $F_{1/40}<1/6$. The ternary bound uses $A(c_W)/g<1/6$.
Thus their ratios are at most $1/6-\lambda E/\sqrt L$
eventually for every fixed $E$.

It remains to sum the positive errors for wide parts. Their
normalized length satisfies $G/n=(v+1/\sqrt L)2^{-d}
\le2v2^{-d}$. For $d\ge0$,
\[
 v(hd-\log_2 v)_+\le C\,2^{hd}
\]
for an absolute constant $C$, by maximizing
$u(-\log_2 u)_+$ with $u=v2^{-hd}$. Their weighted positive
error sum, before dividing by $\sqrt L$, is
$O(\sum_{d\ge0}2^{-(1-h)d})=O(1)$ when weighting by $G/n$.
This uses the at-most-two multiplicity of dimensions. For $d<0$,
the expression $\lambda(hd-\log_2 v)-\kappa/(2v)$ is bounded
above by a constant because $-\lambda\log_2 v-\kappa/(2v)$
is bounded above on $v>0$. Their weighted sum is $O(1)$
by $\sum G/n\le6$.

Let $W$ be the total length of the remaining bands and prefixes.
Since every profile has $K\le G$, the discarded capacities imply
$W\ge n-O(n/\sqrt L)$. Summing all capacity estimates now gives
\[
 n\le W/6-\lambda E W/\sqrt L+O(n/\sqrt L).
\]
As $W\le6n$, a sufficiently large fixed $E$ contradicts this
inequality. This proves the claimed lower scale.

## 9. Comparison to the packed ternary planner

Let $c_P$ satisfy $A(c_P)=g/6$, the packed ternary limiting
coefficient. We have $1/40<c_P<c_W$ because
$Q(1/20)<1-g/6<5/6$ and $g>1$.
Fix any $c'$ strictly between $c_P$ and $c_W$. If a layout of
the predecessor used at most $n^h3^{-c'\sqrt L}$ probes on an
unbounded sequence of sizes, discard the small dimensions and
antichains as in Section 8. The binomial radius estimate there,
or the same Stirling estimate with an $O(\log L)$ adjustment,
gives $R\le m/4-(c'-o(1))\sqrt m$ uniformly in the remaining
dimensions. All predecessor Fourier profiles have width one,
so their ratios are at most $A(c')/g+o(1)<1/6$. Compact bands
have ratios at most $F_{1/40}+o(1)<1/6$. The cap and discarded
capacities give fewer than $n$ positions, a contradiction.
The stated new upper probe scale is strictly smaller than
$n^h3^{-c'\sqrt L}$ for all sufficiently large sizes. All
predecessor profiles and layouts are available at every size
by using $t=1$ for its Fourier parts.
