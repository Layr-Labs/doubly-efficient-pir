# How far can the two-weight PIR correction count be tuned?

**Research note · 19 December 2026 · preliminary, independently checkable calculation**

For a binomial-average model of the correction step used in recent two-server private information retrieval (PIR) constructions, the optimal growth exponent lies in

$$
[0.777306925977128759704186,\quad 0.777306925977128759704187].
$$

The endpoints are exact decimals. The enclosure covers a larger parameter search than a single optimized tilted diamond. It allows a different downward-closed set of degrees, covering code and centering rule for every tag. A single erasure weight and two families of binomial coefficients force the lower endpoint. A weighted triangle achieves the upper endpoint at the level of the counting model.

This result concerns the cost of an explicit enumeration strategy under a specified averaging argument. It gives **no general lower bound for PIR**, no lower bound for every deterministic erasure matrix, and no new scored protocol. In particular, an upper envelope for the counted terms alone does not certify any of the six full resource claims required for a scored entry.

## 1. Background and scope

The motivation is [Yukon's DepirCheaper challenge](https://www.yukon.org/depircheaper) and its [cost model](https://github.com/Layr-Labs/doubly-efficient-pir/blob/f21931ad5a240929bf973f0102e9ad9b93a38e26/rules.md). See [sragavan99's hidden-label construction](https://github.com/Layr-Labs/doubly-efficient-pir/blob/b24744adc7528dc9df29d9a6f442fe710ee3381f/submission/proof.md), [yukonautominer's two-weight refinement](https://github.com/Layr-Labs/doubly-efficient-pir/blob/20668c5561c41450f45caaacee61e03720861ffe/submission/proof.md), and in particular [the later linear-storage formulation, §§4, 7 and 8](https://github.com/Layr-Labs/doubly-efficient-pir/blob/84da83580850d0b86fa910bd97c3f5459edf0a47/submission/proof.md) and [its constants](https://github.com/Layr-Labs/doubly-efficient-pir/blob/84da83580850d0b86fa910bd97c3f5459edf0a47/submission/certificate.md). These are prior submissions, not a claim that an independent referee has accepted them. Their public parameter choices guided the numerical search. The argument below defines and proves its own restricted statement.

In this family, one server enumerates shifted lookup positions. A second sends exceptional Fourier coefficients. The count trades a larger set of allowed shift degrees for a smaller exceptional set. The published first-moment approach sums over the binomial distribution of the weight of a binary linear image. Its conditional-expectation stage can select a specific matrix whose cost is below the average. We study the average itself, and also give a sufficient condition on an individual matrix. All logarithms below are base two unless explicitly written as natural logarithms.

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

## 4. A continuous certificate

For every $\lambda\in[0,1/2]$ the enclosed rational certificate supplies $d\in[0,\lambda]$ for which both
$$
 2R+H(z)-2+A(\lambda,d)>0,\qquad
 2R+H(z)-2+B(\lambda,d)>0
$$
hold. The exact verifier is check.py with witness.json. Each adjacent pair of rows supplies a closed interval $[x,y]$ and the linearly interpolated witness $d(\lambda)$ between its endpoints.

The second expression is concave along the segment by the perspective argument above. For the first, the only convex term is $-\ell H(\lambda)$. On $x>0$, its second derivative is at most $3\ell/[2x(1-x)]$ since $\ln 2>2/3$. The deficit below the endpoint chord is at most
$3\ell(y-x)^2/[16x(1-x)]$ by the quadratic remainder bound for linear interpolation. The other nonconstant term $\ell H(d)$ is concave. At the first segment, $d=0$ identically and $H$ increases, so check the first expression at its right endpoint. The verifier proves all 188 inequalities over 94 segments. The knots are a proof of existence, not a grid extrapolation. It also checks $2R+H(z)-2+R+\ell>0$ for direct tags.

The lower rate applies uniformly over choices at a fixed $m$ up to $o(1)$. Otherwise an infinite sequence of offending tags has a subsequence with convergent normalized center count, or a subsequence of direct tags, contradicting the preceding bound. This compactness step allows the chosen method to vary by tag.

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

The same conclusion holds for any fixed matrix sequence with at least $2^{h-N(1-H(z))-o(m)}$ nonzero tags $u$ at that weight in the nontrivial regime. A uniform random binary matrix satisfies the condition with probability tending to one. For distinct nonzero $u,v$ the images $Gu,Gv$ are independent since the two vectors are linearly independent over the binary field. The variance of the count is therefore at most its mean. The mean grows exponentially because $R+H(z)>1$, checked in check.py. Chebyshev's inequality gives the claim. No assertion about all derandomized matrices follows.

## 6. Matching upper bracket for the counting model

Let $A_1=A_0+10^{-24}$ and $R_1=(1-A_1)/(2A_1)$. Choose $N=A_1m+O(1)$ and $h,h_0=R_1N+O(1)$ with $h+h_0+N=m$. Use the exact positive rational parameters $K,\lambda,\eta,Y,V,\rho_H,C_0,C_1$ denoted K, LAM, ETA, Y, V, RH, C0, C1 in upper.py. Here $K$ is a tilt, $Y>1$, $0<V<1$, and $\lambda,\eta\in(0,1/2)$. For weight fraction $t=w/N$ put
$$
 D(t)=K\rho_H R_1+C_0+C_1t.
$$

Use interpolation at every weight. Cover the active cube by balls of radius $\lfloor\lambda s\rfloor$. Greedily choosing a center covering at least the average remaining mass gives at most $\mathrm{poly}(m)2^{s(1-H(\lambda))}$ centers by the binomial bound, with one center at $s=0$. Use $E=\{(i,j):Ki+j\le ND(t)\}$ inside the admissible rectangle. Since $V<1$, the first list has rate per $N$ bounded above by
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

The concavity tangent $H(t)\le -(1-t)\log_2(1-z)-t\log_2 z$ applies over the entire unit interval. After substituting this tangent, both $2R_1+H(t)-2+A_t$ and $2R_1+H(t)-2+B_t$ are bounded by affine functions. The script upper.py checks both endpoints of each affine bound with strict negative margins. It bounds the four positive powers by rational majorants, using monotonicity of $M$ above one. Summing at most $N+1$ binomial weight classes gives $W_m\le 2^{N+o(m)}$. This completes the bracket without using a prior correctness judgment as a premise.

## 7. Verification and interpretation

The two checkers use rational arithmetic. For a normalized mantissa $x\in[1,2]$, let $t=(x-1)/(x+1)$. The logarithm series $2\sum_{j=0}^{71} t^{2j+1}/(2j+1)$ has positive omitted tail at most $9\cdot3^{-145}/(4\cdot145)$. This is less than one unit at scale $2^{200}$. Repeated flooring of the powers incurs less than $9/8$ units of error by geometric contraction. The verifier budgets three units per summand before doubling, plus one for the tail, then divides by a positive interval for $\ln 2$. The witness generator is optional.

The meaningful consequence is that almost no exponent improvement is available by retuning the degree shape, cover or centers alone within this model. Better schemes could exploit a deterministic matrix with fewer critical tags, combine entries across tags, change the masking distribution, exploit exceptional-set structure beyond total-weight classes, or avoid the projection charge. None of these possibilities is excluded.

This research note was developed with OpenAI Codex (GPT-6). An AI critique is advisory. No independent human peer review or acceptance of this note is claimed.

## Appendix. Exact arithmetic transcript

The following plain-text listings are part of the proof. They specify finite rational operations and all of their inputs. File names are labels for the listings. No experiment, model call, prior judgment or external data is required. Each witness row gives a horizontal endpoint and its linearly interpolated vertical coordinate, as rational strings. The first listing uses require to signal a failed inequality. In the second listing import from check denotes the definitions of the first listing.

### check.py

~~~python
"""Exact, dependency-free verifier for the correction-count certificate.
All decimals in this file and witness.json denote exact rationals.
No floating point, numerical special functions, or search is used here.
"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import json, sys

A0=F("0.777306925977128759704186")
Z=F("0.36854029014935961280668649964824")
P=F("0.41378794144274952615767361502343")
R=(1-A0)/(2*A0)
L=1-Z
B=1<<200
J=72
def require(cond,what):
    if not cond:raise ValueError(what)
def logmant(n,d):
    """Return integers enclosing B ln(n/d), for 1 <= n/d <= 2."""
    require(0<d<=n<=2*d,'mantissa')
    u,v=n-d,n+d
    u2,v2=u*u,v*v
    term=(B*u)//v
    total=0
    for j in range(J):
        total+=term//(2*j+1)
        term=(term*u2)//v2
    # Every downward-rounded power has error < 9/8 in B-units.
    # Including integer division, each summand has error < 3 units.
    # Omitted tail < 1 unit by the inequality verified in main.
    return 2*total,2*total+6*J+1
LN2=logmant(2,1)
def log2q(x):
    n=x.numerator;d=x.denominator
    require(n>0,'positive logarithm argument')
    k=n.bit_length()-d.bit_length()
    if k>=0:d*=1<<k
    else:n*=1<<(-k)
    if n<d:k-=1;n*=2
    lo,hi=logmant(n,d)
    return k+F(lo,LN2[1]),k+F(hi,LN2[0])
@lru_cache(None)
def entropy(x):
    require(0<=x<=1,'entropy argument')
    if x==0 or x==1:return F(0),F(0)
    l,u=log2q(x);v,w=log2q(1-x)
    return -x*u-(1-x)*w,-x*l-(1-x)*v
def lo(x):return entropy(x)[0]
def hi(x):return entropy(x)[1]
def dual(lam,d):
    """Lower enclosures for the two excess exponents, including the tag cost."""
    require(0<=d<=lam<=F(1,2),'invalid coverage witness')
    c=lo(Z)+2*R-2
    a=L*lam;g=L*d
    v1=c+R*lo(P)+L*(1-hi(lam)+lo(d))
    v2=c+R*lo(F(1,2)+P)+(1-a)*lo(F(1,2)+g/(2*(1-a)))
    if a:v2+=a*lo(F(1,2)+g/(2*a))
    return v1,v2
def interval(x,y,dx,dy):
    require(x<y,'positive interval')
    ax,bx=dual(x,dx);ay,by=dual(y,dy)
    if x==0:
        require(dx==0 and dy==0,'first segment must be flat')
        return ay,min(bx,by)
    # ln(2) > 2/3, so L*3/(2*x*(1-x)) bounds the positive second
    # derivative of the first certificate function along an affine segment.
    gap=L*3*(y-x)**2/(16*x*(1-x))
    return min(ax,ay)-gap,min(bx,by)
def check(path):
    require(9*B<4*(2*J+1)*3**(2*J+1),'log tail')
    require(0<Z<F(1,2) and 0<P<F(1,2),'fixed parameters')
    require(lo(Z)+2*R-2+R+L>0,'heavy alternative')
    require(R+lo(Z)>1,'tag multiplicity exponent')
    data=json.loads(Path(path).read_text())
    points=[(F(str(a)),F(str(d))) for a,d in data]
    require(points[0]==(0,0) and points[-1][0]==F(1,2),'coverage endpoints')
    mins=[F(1),F(1)]
    for i,((x,dx),(y,dy)) in enumerate(zip(points,points[1:])):
        bounds=interval(x,y,dx,dy)
        for j,val in enumerate(bounds):
            require(val>0,('nonpositive excess',i,j))
            mins[j]=min(mins[j],val)
    print('PASS',len(points)-1,'continuous segments, 2 inequalities each')
    print('strict excesses exceed 1e-{} and 1e-{}'.format(*(len(str(z.denominator))-len(str(z.numerator))+1 for z in mins)))
    print('alpha >=',A0)
    return mins
if __name__=='__main__':check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('witness.json'))
~~~

### upper.py

~~~python
"""Exact upper bracket on the two-weight, binomial-average counting model."""
from check import F, Z, A0, log2q, lo, require
HI=F('0.777306925977128759704187')
R1=(1-HI)/(2*HI)
K=F('1.213755793124745609807196453910336940')
LAM=F('0.470131496670252983963712754298180462')
ETA=F('0.208718733073468958742017225676278044')
Y=F('6.993824636215162881624220812221438968')
V=F('0.750524057181634332698769370110957029')
RH=F('0.271851475133432574175692635061869543')
C0=F('0.265597379099801279070191343577011792')
C1=F('0.080898094308146027431714342367948311')
VH=F('0.705867331458754506261732693389062')
MH=F('3.255657451594990915213268868059907')
M1=F('4.660225678064964265999249423222033')
M2=F('1.500748058003741141049995469850515')
def lg(x):return log2q(x)[1]
def low(x):return log2q(x)[0]
def phi(x):return lg(x+1/x)
def verify():
    require(0<V<1<Y and 0<ETA<F(1,2) and 0<LAM<F(1,2),'domains')
    require(1<M2<M1 and 1<MH and 0<VH<1 and K>0 and RH>0 and C0>0 and C1>0,'parameters')
    require(HI-A0==F(1,10**24),'bracket width')
    for name,x,base,power in [('VH',VH,V,K),('MH',MH,Y,K/2),('M1',M1,Y,1-ETA),('M2',M2,Y,ETA)]:
        require(low(x)>power*lg(base),name+' power upper bound')
    margins=[]
    for z in [0,1]:
        D=K*RH*R1+C0+C1*z
        tangent=-low(Z if z else 1-Z)
        u=(1-z)*LAM
        a=R1*lg(1+VH)+(1-z)*(1-lo(LAM)+lg(1+V))-D*low(V)
        b=R1*phi(MH)+u*phi(M1)+(1-u)*phi(M2)-D*low(Y)
        for cost in [a,b]:
            delta=2-2*R1-tangent-cost
            require(delta>0,'upper-bound endpoint')
            margins.append(delta)
    print('PASS four power inequalities, four affine endpoints, width 1e-24')
    return margins
if __name__=='__main__':verify()
~~~

### witness.json

~~~json
[
["0", "0"],
["1/2048", "0"],
["1151/262144", "1151/262144"],
["1087/131072", "1087/131072"],
["1055/65536", "1055/65536"],
["1039/32768", "1039/32768"],
["1031/16384", "1031/16384"],
["3085/32768", "3085/32768"],
["1027/8192", "1027/8192"],
["3077/16384", "3077/16384"],
["1025/4096", "1025/4096"],
["5123/16384", "5123/16384"],
["3073/8192", "3009061476904039579398152579/8029431115496685782782636136"],
["13315/32768", "2960760292865442075627698579/7479299097582161418040227167"],
["7169/16384", "3732932555278256846737861379/9027327071589964480982534672"],
["29699/65536", "3265416658982728875413218573/7752253678732741938521374883"],
["60421/131072", "2725307103814243465141713224/6415595716871955476305016953"],
["121865/262144", "906082816009208840669413091/2124415571493020891546311967"],
["244753/524288", "1905830170485099586775938798/4459658926601560913075767829"],
["15361/32768", "1630678576108711863340562927/3808426058382887856747862055"],
["984127/2097152", "2806086596961172670030251468/6550437708417668851990541791"],
["492575/1048576", "3839239900597243796243722201/8957925667837800566723134025"],
["3941623/8388608", "36708390309249335672349355/85639853862262334298270514"],
["1971323/4194304", "2961982647935624729881662650/6909418739317052469410495137"],
["7886315/16777216", "3012861478238346505189506499/7027686857769656357618308988"],
["15773653/33554432", "2552526969182207895911781929/5953751424124170436453437552"],
["31548329/67108864", "4140121685562675763276247039/9656661924060649733949444639"],
["63097681/134217728", "3619277444185390326780151666/8441751795042006494562525487"],
["3943669/8388608", "1376981658106635731894376273/3211704938883534200485767545"],
["126198431/268435456", "4287112594612248007534547945/9999326859021509296535641391"],
["252397885/536870912", "2373440568268944616188340499/5535838757107922399274033825"],
["63099727/134217728", "3276567761372898655122690574/7642288349207213695206700989"],
["504798839/1073741824", "4224680150313811428436364870/9853662838311756171022424087"],
["1009598701/2147483648", "4270829522452704510071548663/9961297226670327036558254888"],
["2019198425/4294967296", "1408345368344674986670845061/3284828741034685817231445621"],
["4038397873/8589934592", "2227818194524989913649662658/5196168888969438698813821045"],
["8076796769/17179869184", "2776803191812536983210930464/6476622534229630138087145767"],
["32307188099/68719476736", "2732314368367212790163376229/6372856601736238292810320512"],
["16153594561/34359738368", "3038524041552036838215971129/7087060677088532219569988571"],
["64614379267/137438953472", "3004875503072856487394017197/7008578695463976237068942965"],
["129228759557/274877906944", "300738779160803887336970101/701443833777770528119458919"],
["32307190145/68719476736", "392442969354693646819904603/915334898729962302902978319"],
["258457522183/549755813888", "2065931891727887360747166797/4818584362936398922482160493"],
["516915045389/1099511627776", "2714735280028212728303121952/6331854893378372042736359779"],
["129228761603/274877906944", "2228999397374263705690461723/5198923384046868543675108331"],
["2067660186671/4398046511104", "3788361147025665343691985138/8835982357480060195845669695"],
["1033830093847/2199023255552", "3870454828248237395584659455/9027457848611458937338678172"],
["4135320376411/8796093022208", "3761164148067078701927799045/8772548010827106543036925508"],
["8270640753845/17592186044416", "4132778830668801203615490554/9639302960694874105325699821"],
["16541281508713/35184372088832", "2625615005835195913446103531/6123990548650041345511138810"],
["66165126035875/140737488355328", "3396451858253903444185943000/7921892216687899742791343789"],
["33082563018449/70368744177664", "2507782342186947588731726195/5849157369711973337353274373"],
["132330252074819/281474976710656", "3440882295928436922280803927/8025521872810845838288942264"],
["264660504150661/562949953421312", "2273442803353575472977767621/5302583284076905473091961206"],
["66165126037921/140737488355328", "2791278964042902416265393356/6510385550087373659901870673"],
["264660504152707/562949953421312", "970081687049949316781236199/2262620783920378720674775703"],
["132330252076865/281474976710656", "3808205163634945812322052647/8882266584024743007174794078"],
["2067660188717/4398046511104", "3018324791253724788574640270/7039947765682315370067466689"],
["66165126039967/140737488355328", "3056683600753870233056580593/7129415942157303406465713369"],
["33082563020495/70368744177664", "2128276647544775560456804507/4963997404401748031608813484"],
["16541281510759/35184372088832", "1739956507730193224796887996/4058278606771598832359202973"],
["8270640755891/17592186044416", "1690507118630865034678457585/3942942736477094661451584528"],
["4135320378457/8796093022208", "2656353615439610200690401120/6195685352335519340148459181"],
["516915047435/1099511627776", "1327101365755787425864880206/3095334312479029818631175647"],
["2067660190763/4398046511104", "3499447791120679403017141055/8162120166281765045524239732"],
["1033830095893/2199023255552", "3885198524539903895474656962/9061846071956700529744740157"],
["258457524229/549755813888", "3936955450118021770424167303/9182564041360204319850510611"],
["516915049481/1099511627776", "3316132043818893261296263747/7734554078715316979930738975"],
["64614381313/137438953472", "2098081003797068515384385900/4893569000354883127116048119"],
["129228763649/274877906944", "2634820624854368630546632099/6145461715395391254619401504"],
["252399931/536870912", "1795186811243857474015247290/4187097852695962166199825579"],
["32307192191/68719476736", "1327725261774406528874403888/3096789413375090061929554055"],
["16153596607/34359738368", "2523416256336043793233277713/5885621717119514813931364531"],
["8076798815/17179869184", "1697745237479566232557975166/3959824672420471572503258523"],
["4038399919/8589934592", "4239765490894298948335368409/9888837649852093190588586188"],
["2019200471/4294967296", "4259205914695472164594149257/9934179383696098032742732028"],
["1009600747/2147483648", "472666201398837096166236767/1102447226097562392211858460"],
["504800885/1073741824", "1490488922386588934203313894/3476416575127620197710704373"],
["126200477/268435456", "3717537389041890411851575047/8670776705414990968857460603"],
["252401977/536870912", "3442255929079311250369422074/8028695911340311870274688303"],
["31550375/67108864", "3845874438502754524515627378/8970076548691677415412041211"],
["63101773/134217728", "3183301611196449521463304289/7424643738000705044979569686"],
["15775699/33554432", "3956594070689495599627938918/9228181096480799489867879129"],
["7888361/16777216", "261330556577720829875468719/609497513477927401034372761"],
["986173/2097152", "2508113733896587702704856905/5849291231944831517884670936"],
["3945715/8388608", "1921563423675394786281159373/4480838908420174431765103758"],
["1973369/4194304", "3078028079566195913531548503/7176717100097753131329687563"],
["246799/524288", "608091329335717945456148611/1417488378498057270651744722"],
["988219/2097152", "1065663529625914960259447961/2482940646939347452185544388"],
["494621/1048576", "1385033182519816119322391067/3225542836106310121763708596"],
["123911/262144", "1964290413013089829985562821/4570289554285800310398018893"],
["248845/524288", "3330224186949013674741049129/7734149740066928009082808180"],
["62467/131072", "4255970514255771345356193470/9866259688377888836971253403"],
["31745/65536", "4046693268912384653881098983/9316451674100624357909879756"],
["1/2", "1797898577285583805904184231/4088492878573981504995697816"]
]
~~~
