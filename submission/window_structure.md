# Radial coefficient windows and selected-field bounds for FINAL U34

All coefficients below are those already defined in proof.md. This file proves stronger bounds for the SAME algorithms in protocol.md;it introduces no target-dependent choice,private hint or uncharged cache.

## An exact coefficient generating function

Let the even radial dimension be D>=2,k=floor(D/4),ell=D+1-4k in{1,3}. Define over F3
H(x,u)=(1-u)(1+u²-x),
b_(k,n)=[x^k u^n](1+u)^(3-ell)/H(x,u), n>=0.
Negative coefficient indices mean zero. The complete original coefficient list satisfies
c_s=8^(-k)b_(k,k-s), 0<=s<=k;
c_(D-j)=c_(j+1), 0<=j<k;
all remaining coefficients are zero.                         (G)
Here8 is invertible in F3.

We derive(G) over Q before reducing. Regard the D+1 characters X_1,...,X_D,Y temporarily as independent signs,put v=D+1=4k+ell,and let w be their number of minus signs. The product defining G_D becomes
f_k(w)=product_(j=1)^k(1-w/(4j))
      =[z^k](1-z)^(w/4-1).
For an independent Fourier monomial of size s,averaging the independent bits gives its coefficient
a_s=[z^k](1-z)^(-1)A(z)^(v-s)B(z)^s,
A=(1+(1-z)^(1/4))/2, B=(1-(1-z)^(1/4))/2.
This is a rational formal-series identity,no division in F3.

Set u=B/A. Then
z=8u(1+u²)/(1+u)^4, A=1/(1+u),
u z'(u)/z(u)=(1-u)^3/((1+u²)(1+u)).
Coefficient change under an invertible formal variable z=z(u) gives
[z^k]F(u(z))=[u^k]F(u)(u/z(u))^k u z'(u)/z(u).
This follows by formal residue substitution;checking Laurent monomials gives it directly since derivatives of nonconstant powers have zero residue and z'/z has residue1. It is used over Q only. Substitution yields
a_s=8^(-k)[u^(k-s)](1+u)^(3-ell)/((1-u)(1+u²)^(k+1)).
Summing the latter rational series over k with weight x^k gives exactly the displayed H. Its coefficients are integers before the power-of-eight scaling,so reduction to F3 is legitimate.

The independent polynomial has Fourier degree at most k. Now specialize Y=product X_i. Monomials not containing Y give weights0..k with coefficients a_s;monomials containing Y give complementary weights D-j,j0..k-1,with coefficient a_(j+1). These two ranges are disjoint. Character uniqueness proves(G),including the zero middle segment. This also independently recovers the dyadic Fourier coefficients rather than positing a new kernel.

At u0 the rational series is1/(1-x),so b_(k,0)=1 and
c_k=8^(-k)!=0. Thus p_D,its active-label count,is at least binom(D,k).
The terms binom(D,j)3^(-j) have ratio(D-j)/(3(j+1)),so for even D their maximum is at j=k. Therefore
p_D>=binom(D,k)>=(1/3)2^(gamma D)/(D+1).                   (LB)
This concerns the specified radial kernel,not a general PIR lower bound.

## Uniform linear complexity of coefficient windows

For digits r,s in{0,1,2},let Lambda_(r,s) extract coefficients with indices congruent to(r,s) modulo3 and divide those indices by3. In characteristic3,H³=H(x³,u³),hence
Lambda_(r,s)(P/H)=Lambda_(r,s)(P H²)/H.
Let V be the eight-dimensional F3 space of polynomials with x-degree<=1 and u-degree<=3. If P lies in V,then P H² has degrees at most3,9;coefficient extraction puts its numerator back in V. Thus every iterated extraction has the same denominator and an eight-coordinate numerator. Both initial numerators1 and(1+u)² lie in V. This is a finite explicit linear recurrence,not an appeal to an external automatic-sequence theorem.

Fix k and a positive window length q. Choose h with q<=3^h<3q. In an aligned block n=B3^h+r,r0..3^h-1,the low h ternary digits of k are fixed. Applying the digit extractions corresponding to those fixed digits and r gives a numerator P_r in V. The coefficient at n is
b_(k,B3^h+r)=[x^floor(k/3^h) u^B]P_r/H.
For fixed high indices this is a LINEAR functional on V:each of its eight numerator coefficients is multiplied by a fixed coefficient of1/H and summed. There are only3^8 possible such functionals. Consequently,as B varies,there are at most3^8 different aligned block words,uniformly in k,h and ell.

Any length-q window is contained in two consecutive aligned blocks. It is determined by an offset less than3^h and an ordered pair of block types. Thus each row b_(k,n) has at most3^17 q distinct length-q windows,with a constant independent of k and q. Reversing a finite row segment preserves this bound. Formula(G) concatenates a reversed segment,a zero middle segment and a forward segment,with one fixed nonzero scalar. At most2(q-1) further windows cross joins. Hence the full coefficient list c_0,...,c_D has O(q) different length-q windows,UNIFORMLY in D. Mapping coefficients to their zero/nonzero indicators cannot increase the count.

A fiber pattern P_w is completely determined by the support window c_w,...,c_(w+t). Therefore the number of its distinct nonempty fields is O(t+1). Identical-list merging and complement normalization cannot increase that count. Fixed F schedules have bounded t;every adaptive schedule has t=O(log e). All selected fiber families consequently have O(log e) fields,each of O(e) bits of payload width. The constants are absolute;no state of this proof's recurrence is stored privately without charge.

## Why fixed C/W templates cannot be selected in large dimensions

Write d=e-2 and p=p_d for the common upper radial support of the lifted families. Consider the retained lifted j7 adaptive schedule at B1,t=min(d,floor(log2 e)+7). Let f count its nonempty outside fibers,including their anchor multiplicities. Its budget is
J_A=sum_P Q_P ceil(4|P|log2 3)<=4p log2 3+f.               (A)

We show f=o(p) with elementary counting. A fiber containing any low-block weight j in1..t-1 contains the full binomial layer of that weight,so has at least t labels. Such fibers number at most p/t. Every other nonempty fiber contains only the all-zero/all-one block patterns;charge it to an active label with one of these two extreme blocks.

Weights outside[d/8,7d/8] number at most
2 lambda^d, lambda=8/7^(7/8)<2^(3/4),
by the weighted binomial sum with parameter7. The strict inequality is equivalent to2^18<7^7. For a fixed middle total weight w,the fractions whose low block is all0 or all1 are respectively
binom(d-t,w)/binom(d,w)<=(1-w/d)^t,
binom(d-t,w-t)/binom(d,w)<=(w/d)^t.
These follow by the sequential sampling products;invalid binomials are zero. Both are at most(7/8)^t. Summing over active middle weights gives
f<=p/t+2(7/8)^t p+2 lambda^d.
Now t grows as Theta(log d),and(LB),gamma>3/4 imply lambda^d/p->0. Thus f/p->0. This is deterministic support counting;no correctness or expected-runtime assumption is probabilistic.

For a fixed C/W packet size s in1..252,let A=3^(4s),k_A=floor log2 A,K_A=2^(k_A+1)-A. The mean length of its complete canonical code over all A equally weighted words is
l_A=k_A+1-K_A/A>log2 A.
Indeed the Kraft mean of2^(-length) is1/A;strict convexity gives a strict inequality against2^(-mean length),because both unequal lengths occur and A is not a power of2. Let delta>0 be the minimum of l_A-log2 A over this FINITE set of sizes. No approximation to delta is needed by the algorithms.

For every mode count B,U_A(B)/B>=l_A. Headers are nonnegative,and flooring loses less than1. Every C/W shape therefore has
J_CW>=4p log2 3+delta sum Q_f-1
    >=4p log2 3+delta p/252-1.                            (CW)
Since f=o(p) and p->infinity,(A) is STRICTLY smaller than(CW) in all sufficiently large e. The public search minimizes T=2J first,so no C/W shape at ANY B can then be selected. This compares the deterministic public prices,not a lower bound on actual replies or on PIR. It assumes no uniform distribution of databases or field words. The algorithm still enumerates all55 shapes and needs no unknown threshold. Explicit kernels occur only at e8/e12.

## Stronger joint state and preprocessing envelopes

The algorithm definitions and exact public selections are those in protocol.md. The present lemmas sharpen their joint bounds.

For every selected fiber state,the field count is O(log e),word width O(e),and B is bounded. With E=O(log n),its stored state is O(N E log E). The exact convolution and word/code/address construction in protocol.md cost O(NE²) per field,including global O(E)-bit addresses;hence its complete private setup is O(NE² log E).

Selected C/W leaves have only finitely many possible local dimensions by the dominance proof. Their local field counts,word lengths and transform sizes are therefore bounded constants. With global addresses charged,their setup is at most a fixed constant times N E,and their persistent state at most a fixed constant times N. The same reasoning covers the two explicit dimensions. RAW has state ell and setup O(ell E).

Actual leaf lengths partition n,and padded N sum to less than4n. Public planning/metadata remain charged n^o(1) and eventually O(n). Summing ALL selected leaves therefore proves
S=O(n log2 n log2 log2 n),
P=O(n(log2 n)^2 log2 log2 n),
with the usual harmless constant interpretation for small n. All database copies,cost arrays,fields,code planes,pads,headers,writes and erasures are the same ones already charged. No persistent public cache or advice was added.

Since log E=O(E^(1/2)),the admitted grammar can express the simultaneous stronger envelopes
S=O(n(log2 n)^(3/2)), P=O(n(log2 n)^(5/2)).
The T,C,U,L envelopes and their common exact rational a are unchanged. These are all bounds for the SAME five algorithms and selections,not separately chosen protocols or a smaller probe-growth index.
