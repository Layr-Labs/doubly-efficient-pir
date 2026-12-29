# 3 continued. Bounding the raw list

Use rates per $h$, retaining integer lengths in finite sums. Polynomial and slot factors at bounded depth cost $o(1)$. We can take subsequential limits of frequencies, separating choices of grids, widths and multipliers at bounded cost. This is uniform by compactness, fixed alphabets and the finite grid of positive $e$. We track fixed mesh losses separately.

## 3.5. Widths and entropy

Use $I_0(x)=1-H(x)$ and
$$
 \Phi_b(t)=(1+b)\log((1+2^{t/(1+b)})/2)
   =\max_{0\le x\le1}\{tx-(1+b)I_0(x)\}.
$$
The maximizer and derivative are $1/(1+2^{-t/(1+b)})$. Hence $\Phi_b$ is increasing convex and 1-Lipschitz, nonincreasing in $b\ge0$.

Write $e=\lim\ell/h$, $D=\lim d/\ell$, $N=1-3e$ and $\beta$ for the limiting pool flag fraction. Let $\kappa,\rho$ be the limiting counts of quartets and pairs per $\ell$. By (4) these are
$$
 \kappa=\min(5.25D,(.92-D)/2),\qquad
 \rho=\min(.875,8.55625D-1.3\kappa)
$$
in A and zero in H. In the empirical law of $(A,U,P,Z)$ put $q=P+W$. Both $A,q$ are balanced and $P\ge A$. Define
$$
 a^{(1)}=\mathbf1_{W=0},\qquad
 a^{(2)}=(r_U-1)a^{(1)}+\mathbf1_{\Omega=0},\qquad
 x_s=\mathbb E[a^{(s)}\mathbf1_{q=0}]\quad(s=1,2).
$$
Stars contribute zero. Each rotated half in §3.1 differs from the corresponding sites of $q=0$ by at most $\tau'=o(\ell)$. It has size $\ell/2$ and limiting density $2x_s$. The number of flags per $h$ in a prefix of limiting length $\theta\ell$ is thus bounded by
$$
                          2e\theta x_s+1/Q_0 .                        \tag{18}
$$

Put $f_0=\mathbb E(2-r_U)$ and $\mathcal B=f_0-H(\Omega\mid U,P,W)$. This averages $I_0$ of the conditional zero probability on cells with an auxiliary test, with stars costing zero. The first tag count and pivot filter have total rate at most
$$
           e[H(P,W\mid U)-1/2-\mathcal B]-NI_0(\beta).
$$
Indeed $l/\ell\to1/2$. The mass factors give $e[H(Z\mid U)-1-f_0]-NI_0(\beta)$ and we add $eH(P\mid U,Z)$ for the pivot. A multinomial is bounded by the exponential of the count times entropy, by giving words their type probabilities.

Write $E_0=H(P,W\mid A,U)$. We have $D\le D_{\max}$ and, if $D<D_{\max}-2^{-41}$,
$$
            D\ge1.5-E_0+\mathcal B+NI_0(\beta)/e-2^{-41}.              \tag{19}
$$
In (17) the term with $M_P$ alone allows even the cap up to mesh, since $A=1$ forces $P=1$ and hence $\log M_P\le\ell/2+o(\ell)$. For the other term $\ell^{-1}\log(M_Z M_P)$ is at most $H(P,Z\mid A,U)\le E_0+f_0-\mathcal B$ in the limit by conditioning. Subtract its log cost in (17) from the capacity and allow the limiting mesh loss $2^{-41}$. Near the cap use its endpoint with multiplier zero.

Denote the stage-$b$ deferral per $\ell$ by $u_b$, $b=2,3$. In A sum $v I_0(y/v)$ over sets of $Q_pQ_f$, with size $v$ and zero count $y$ per $h$, obtaining $\mathcal I$. A next grid width $r$ if present fails. There the binomial upper bound gives $1<2^r Q_pQ_f\le2^{r-h\mathcal I'}$ for the new empirical deficit. Only two chain sets change, transferring mass $z\le1/Q_0+o(1)$ to deferral. Splitting it off increases deficit weakly by concavity. Merging it with a set of size $a$ reduces deficit by at most $(a+z)H(z/(a+z))\le H(z)$ by including the group indicator. Using $H(1/Q_0)<52/Q_0$ and proximity to the cap at the last width gives $eu_b\ge\min(ea_b,\mathcal I)-53/Q_0$. Thus take $\lambda_b=\beta_b$ when $\mathcal I\le ea_b$, zero otherwise, and add the nonnegative charge
$$
               \lambda_b(eu_b-\mathcal I)+53/Q_0.                       \tag{20}
$$
At zero multiplier replace $u_b$ by $a_b$ up to mesh. In H take all $u_b,\lambda_b=0$.

## 3.6. Prices by group

At fixed widths and multipliers, for a price $g$ constant on a tested set and $\lambda=\lambda_b$ put $p_g=\Phi'_\lambda(g)$, $W_0(g)=(2p_g)^{-\lambda}$, $W_1(g)=(2(1-p_g))^{-\lambda}$. The tangent to $I_0$ at $p_g$ gives for $i$ zeros among $a>0$ tests
$$
 2^{-\lambda a I_0(i/a)}\le W_0(g)^i W_1(g)^{a-i},\qquad
 (2^g W_0(g)+W_1(g))/2=2^{\Phi_\lambda(g)}.                            \tag{R}
$$
First bound continuations per actual profile and use (R) for the deficit factors in (20). Apply (F) to the resulting nonnegative sums, dropping restrictions selecting widths and multipliers. Retain guess legality. The $Q_f$ factor averages free tests as independent fair bits. The factor $2^k m_\pi$ sums legal core guesses under the chain trial with one extension bit per quartet. Thus apart from polynomial factors charge $2^\ell$ times the uniform average over $v_I,Z$ and trial chain entries, with all legal guesses. We first price independent fair chain tests and then justify that comparison.

A surviving retained flag costs one bit for its two guesses. At stage 4 also charge one per surviving final flag, with multiplier zero. This gives $2^{\ell+o(h)}(3/2)^z$ in (6). With $l=\lambda_2$, $m=\lambda_3$ locally, put
$$
 C_2=\Phi_l(1),\quad U_3=\Phi_m(1),\quad F=\Phi_m(\tau),\quad
 P_F=\Phi_l(F),\quad P_C=\Phi_l(U_3).
$$
Aside from tags, $pe$ and width charges, stage 3 costs $U_3$ per entering flag at retained positions and $F$ elsewhere by (R). Write
$$
 n=N-e(4\kappa+2\rho),\qquad t=e(1-u_3-\rho)/n .
$$
The stage-3 retained singleton prefix has at most fraction $t$ of all singleton survivors up to mesh. This is a count bound before (F), so use $g=F+(U_3-F)t$ on that whole free set. Reserve and deferred source flags pay $P_F$ each. Retained source flags pay $C_2$, with controls counted jointly below.

**Late pairs.** For a flagged origin use free price $P_C$ if selected and $P_F$ otherwise. The partner is selected only at displacement one and then fails its test. For flags $o,a$ of origin and partner the factors $Y_z$ are therefore
$$
                   Y_0=2^{oP_C+aF},\qquad Y_1=2^{oP_F}.
$$

**Early quartets.** At fixed $v_I$ work in standardized order. The high bits of $w=T_x^{-1}(z,v_t)$ are fixed. Its low bit is a translate of $v_t$ since $T_x$ fixes $1$. For standardized effective symbol $a=w+\zeta_t$ keep selection $s_E(a)$. Compute member charges $A_0(a),A_1(a),A_2(a)$ at (control test, guess) $(0,0),(0,1),(1,0)$ using inputs $a,a+1,a$ respectively in §3.3. Sum over flagged members tested zero, charging one for the selection and $F$ for others. Put $y=0,1$ for status K,U respectively and
$$
 \begin{aligned}
 G_a&=\log(2^{A_0(a)}+y2^{A_1(a)})-A_2(a),\\
 V(a)&=A_2(a)+\Phi_l(G_a)-yC_2,\qquad Y_z=\operatorname{avg}_{\text{low bit of }a}2^{V(a)},\\
 b_a&=2^{A_0(a)}W_0(G_a),\quad d_a=y2^{A_1(a)}W_0(G_a),\quad f_a=2^{A_2(a)}W_1(G_a).
 \end{aligned}
$$
For K only the origin uses the chain bit, so $G_a$ is its price when flagged and zero otherwise. For U the class fixes all three charges. Thus $g=G_a$ is constant on every required set. At each fixed guess change the input to the effective low bit bijectively. Averaging over a fair control test and summing legal guesses gives $(b_a+d_a+f_a)/2=2^{V(a)+yC_2}$ by (R). This separates the claimed control charge $yC_2$ from the members.

**Chain comparison.** Given $v_I$ these factors separate by position. Only a control factor uses its own input. Split $Z$ by the first one, including all zero. Through the first one inputs are fixed, each paying probability $1/2$, and tests are zero. The next test if present is one. Later tests are independent fair even given all inputs by distinct free entries of the first-one column. Inputs after the first one stay uniform.

For a fixed noncontrol prefix input, including its probability, the ratio to the fair average is at most $\Phi'_\lambda(1)\le2/3$ by (R), or $1/2$ for unused tests. At fixed standardized input $a$ with test zero the two guesses use opposite effective low bits. The analogous ratio is
$$
          \frac{2(b_a+d_{a+1})}{b_a+d_a+f_a+b_{a+1}+d_{a+1}+f_{a+1}}<1.054.       \tag{U}
$$
Here $a+1$ is xor as in §3.3. Section 3.9 checks all eight inputs and 16 masks. A prefix reaching any control fixes at least $.08\ell$ noncontrols first, and there are at most $.42\ell$ controls. Since $.08c>.42\log(1.054)$ their product costs no more than the fair product. A forced test one costs at most twice its fair average by nonnegativity. Summing prefixes costs at most $2(\ell+1)$, also without controls.

**Inherited inputs.** For each group define $Z_0=\log\operatorname{avg}_zY_z$ and $Z_1=\log\max_z Y_z$. The product over groups is constant at fixed type. Summing by (K), bounding its maximum by the sum of the two arguments, costs at most
$$
      S(h)\big(2^{\sum Z_0}+\operatorname{poly}(h)2^{\sum Z_1-d}\big).       \tag{21}
$$
These are individual bits. The first term extends to all uniform displacement words and factors. The second uses the group maxima and only polynomially many types. No retention decision depends on this split.

## 3.7. Combining the charges

**Independent flags.** For $i=0,1$ and $b'$ members let
$$
 c_j=\frac{b'}{j+1}\operatorname{avg}_{|W|=j+1} Z_i(W),\qquad 0\le j<b',
$$
where $W$ is the flag mask. Standardization merely permutes flags and the four high-bit choices. Starting with this vector, take the largest first entry encountered while replacing adjacent $u,v$ by $.46u+.54v$ until empty. Denote this bound by $K_i,V_i,Q_i$ for K, U and pairs respectively.

Indeed at independent density $\beta>0$ the mean of $Z_i$ divided by $\beta$ is the expectation of $c_j$ at $j\sim\operatorname{Bin}(b'-1,\beta)$ by expansion, as the empty mask costs zero. For $\beta\le.54$ first keep trials independently with probability $\beta/.54$, then succeed with probability $.54$. Conditioning on the number kept gives the asserted bound. On $[0,1]$ the polynomial has derivative bounded in absolute value by $(b'-1)\max_j|c_{j+1}-c_j|$ by differentiating the binomial weights. This is below $.15$ for quartets and $.01$ for pairs by §3.9. Thus beyond $.54$ allow additional rate
$e(.42\cdot.15+.875\cdot.01)(\beta-.54)_+\le .072e(\beta-.54)_+$
using $\beta\le1$. The permutation guarantee transfers all estimates to actual groups up to mesh.

**Source and pool.** Put $s=1-D-\kappa-u_2$, $\theta_1=\min(.5,s)$, $\theta_2=s-\theta_1$. Retention uses the first $\theta_1\ell$ and $\theta_2\ell$ sites of the two rotated halves in limits. By (18) and $C_2\ge P_F$, reserve and source together cost at most
$$
        e[P_F\mathbb E(a^{(1)}+a^{(2)})+2(C_2-P_F)(\theta_1 x_1+\theta_2 x_2)] .
$$
Here $x_2$ is the empirical second-site statistic, distinct from the width $u_2$. The controls are the first $k$ of the first half. Since $V_i\ge K_i$, (18) permits charging them at U fraction $2x_1$. For fixed $i$ put
$$
 A_y=\frac{n\Phi_l(F+(U_3-F)t)+e[\kappa((1-y)K_i+yV_i)+\rho Q_i]}N.          \tag{22}
$$
Thus the pool costs $N\beta A_{2x_1}-ieD$ by (21), plus density and mesh errors. In H use $i=0$, $A_y=P_F$.

Multiply the slack in (19) by $e\lambda$ for a trial $\lambda\in(0,1)$, using zero near the cap. The density cost now allows
$$
       N[\beta A_y-(1+\lambda)I_0(\beta)]\le N\Phi_\lambda(A_y).
$$
In A, $A_y<.22$ by the vertex checks below. Thus the optimizer is below $.5385$. Since $I_0''\ge4/\ln2$, for $\beta>.54$ unused slack is at least $2N(\beta-.5385)^2/\ln2$. This absorbs the density error since $N>10e$ and $(\beta-.5385)^2\ge4\cdot.0015(\beta-.54)$.

Use the chord at $y=0,1$. Its contribution beyond $N\Phi_\lambda(A_0)$ is $2e x_1 c'$ with
$$
                 c'=\frac Ne[\Phi_\lambda(A_1)-\Phi_\lambda(A_0)].
$$
In A we may bound this by the common value $c_*$ computed at $e=.0745$ and $u_3=0$ if $m>0$, $u_3=.125$ otherwise. To see this, $c'=\kappa(V_i-K_i)\int_0^1\Phi'_\lambda(A_y)\,dy$. Each $A_y$ decreases weakly with $u_3$ and is convex in $e/N$ by the perspective in (22), with nonnegative initial derivative since $K_i,V_i\ge4P_F$, $Q_i\ge2P_F$, $1-u_3-\rho\ge0$. Use $c_*=0$ in H. Set
$$
 v_{0,1}=P_F+2(C_2-P_F)\theta_1+2c_*,\quad
 v_{0,2}=P_F+2(C_2-P_F)\theta_2,\quad v_{1,1}=v_{1,2}=P_F .
$$
Including (6), (20) and the two tag lengths, the resulting upper rate, maximized over $i$, is
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_0+
 \mathbb E(a^{(1)}v_{q,1}+a^{(2)}v_{q,2})-(1+\lambda)\mathcal B\\
 &\qquad+\lambda(D-1.5)-iD+l u_2+m u_3]+N\Phi_\lambda(A_0)
       +2^{-25}+e2^{-36}+o(1).                                         \tag{25}
 \end{aligned}
$$

**Meshes.** In units $1/Q_0$ allow $53$ twice for (20), ten for (18), and $100$ per permutation count ($16\cdot16+2\cdot4+2$), including the singleton rotation. Each group log price has magnitude below eight directly from the charge formulas. Before the chord, slopes in $u_2,u_3$ have magnitude at most $3e$ each, since $2x_s\le1$ and the perspective changes by at most $e$ per unit of $u_3$. Thus allow $2\cdot3\cdot53$ for the cap substitutions. All fit $2^{25}/Q_0=2^{-25}$. Allow $e2^{-41}$ for (19). Near $D_{\max}$ use its endpoint before the chord with $\lambda=0$. There $\rho$ is constant and $|\kappa'|\le1/2$. The partial derivatives of $z\Phi_l(F+(U_3-F)b/z)$ for $0\le b\le z$ have magnitude at most one by §3.5. Hence the $D$ slope of $NA_y$ has magnitude at most $2e+1.4e/2$ by (22). Adding the source and explicit $-ieD$ still gives less than $8e$. The width errors fit $e2^{-36}$.

**Vertices.** Fix the empirical law and discrete multipliers. Use $e$ endpoints $0,.061,.0745$ in A and $.0745,.195$ in H. Use $(\lambda_b,u_b)$ among $(0,a_b),(\beta_b,0),(\beta_b,a_b)$ in A. For $D$ split A at $.0672,.08,.16$, H nowhere. Indeed $NA_y$ is separately convex in $e,u_3,D$ on these intervals since $\kappa,\rho$ are affine there and the perspective has separately affine arguments. Thus checking $A_1<.22$ at the A vertices suffices. The increasing perspective $N\Phi_\lambda(A_y)$ preserves separate convexity.

Apply the vertex argument to (25) with $c'$ still in place of $c_*$. The chord is a fixed mixture with weights $1-2x_1,2x_1$ of the two convex perspectives. The remaining terms minus $B(e)$ are affine in $e,u_3$ separately and jointly affine in $D,u_2$ on either side of $s=.5$. This line crosses the A rectangle exactly on the diagonal from $(.0672,.08)$ to $(.08,0)$, so joint convexity on either triangle needs only its corners. Elsewhere the sign is constant, including H. This proves the reduction to all stated corners without needing feasibility at the extrapolated vertices. Only at those corners replace $c'$ by $c_*$ for common numerical rows. At zero the limiting rate is at most $\log(17/16)+2^{-25}<C_*$ by three iterations of $\Phi_0$ on $c$.

## 3.8. Trials

At a positive vertex optimize the auxiliary test using §3.5 to obtain
$$
 \mathbb E(a^{(1)}v_{q,1}+a^{(2)}v_{q,2})-(1+\lambda)\mathcal B
 \le\mathbb E V_{UPW},\quad
 V_{uPW}=(1-W)[v_{q,1}+(r_u-1)v_{q,2}]+(2-r_u)\Phi_\lambda(v_{q,2}).
$$
Conditioning gives
$H(P,W\mid U)+\lambda E_0\le H(P\mid U)+\lambda H(P\mid A,U)+(1+\lambda)H(W\mid P,U)$.
Use $\mathcal L_s(X,Y)=s\log(2^{X/s}+2^{Y/s})$, with maximum at $s=0$. By differentiation this bounds $sH(t)+(1-t)X+tY$ for $0\le t\le1$.

Take one trial row and price table $j$ throughout each interval. At the vertex put
$$
 \begin{aligned}
 \bar v&=P_F+(C_2-P_F)s,\\
 b&=b_0+10b_1(\bar v-.45)+100b_2(P_F-.17),\\
 \gamma&=g_0+10g_1(\bar v-.45)+100g_2(P_F-.17),\\
 T_{uP}&=\mathcal L_{1+\lambda}(V_{uP0}+\gamma(P-1/2),V_{uP1}+\gamma(1/2-P)).
 \end{aligned}
$$
The mean added price $\gamma(q-1/2)$ vanishes by balance. This charges $W$ given $U,P$. Write $\mathcal D=\mathcal D^{(j)}$. Use
$$
 t_u=\max\left(2^{T_{u1}-\mathcal D(1,u)-b},\frac1{1+2^{(T_{u0}-T_{u1})/(1+\lambda)}}\right).
$$
Bound $H(P\mid U)$ by cross entropy at these one-probabilities. When $A=1$, $P=1$ and the cost after subtracting $\mathcal D(1,u)$ is at most $b$. At $A=0$ absorb $\lambda H(P\mid A,U)$ as well, giving
$$
 Z_u=\mathcal L_\lambda(T_{u0}-\log(1-t_u),T_{u1}-\log t_u)-\mathcal D(0,u).
$$
As $A$ is balanced it suffices to check, for each symbol $u$,
$$
 L=1.5+p+\lambda(D-1.5)-iD+l u_2+m u_3+
 \frac{N\Phi_\lambda(A_0)+2^{-25}-C_*-\delta_2(e-e_1)_+}{e}
 <C_u=-(b+Z_u)/2 .                                                   \tag{26}
$$
A margin exceeding $2^{-36}+10^{-10}$ proves (8) by (H) and (25).

~~~
trial j lambda b0 b1 b2 g0 g1 g2
0 0 0.82581256 -2.05953868 0.02215900 0.01022752 0.27584638 0.34642055 -0.00394170
1 1 0.41786007 -2.47930637 0.02259725 0.01320125 0.41494345 0.40245895 0.08393979
2 2 0.08067360 -2.77053525 0.03306618 0.01293676 0.54319411 0.41050347 0.07465077
3 2 0.00000000 -2.79885024 0.04238160 0.01036799 0.84708332 0.61857632 -0.04350774
4 2 0.13325914 -2.50098062 0.04210415 -0.00489768 0.24928774 0.11959606 -0.02081457
5 2 0.00000000 -2.50140700 0.02495200 -0.01138300 0.24952100 0.41998400 -0.01727400
~~~

## 3.9. Evaluated intervals

Use §8 outward arithmetic throughout without feeding printed roundings back. For $\mathcal L_s$ with $s>0$ use $Y+s\log(1+2^{(X-Y)/s})$. The maximum absolute exponent is below $41.553$, so $|x|\ln2/4<8$.

Group digits indicate positive $l,m$ respectively. In these first two tables integer $a$ encloses the indicated value in $[a,a+1]10^{-9}$. Use the same scale for the last four columns of the second table, the maxima in (U) at K and U, then the largest derivative bounds of §3.7 over quartet and pair prices.

~~~
set C2 U3 F PF PC
A00 584962500 584962500 321928094 169925001 321928094
A01 584962500 579239819 319898594 168797853 318497210
A10 572394601 584962500 321928094 168562500 317483807
A11 572394601 579239819 319898594 167452387 314137984
H00 584962500 584962500 584962500 321928094 321928094
~~~

~~~
set K0 K1 V0 V1 Q0 Q1 prefK prefU der4 der2
A00 802228764 966537585 842933414 1298031143 422395124 643856189 963391136 1052631578 121266234 8412239
A01 798040539 962201899 838851191 1292484973 418832373 638395805 962471205 1052319708 120365350 8233682
A10 797226631 957839278 834754381 1283941735 419319779 639411902 926855131 1007539796 119464001 8242476
A11 793049329 953513081 830662603 1278372894 415813596 634036578 925962059 1007235864 118571760 8068670
~~~

To reproduce the second table, loop over masks $0,\ldots,15$ with bit zero for the standardized origin. For each effective $a=0,\ldots,7$ the four test forms, evaluated by parity on the word (control test, actual input), are $(8,1,3,7)$ or $(15,1,2,4)$ respectively. Evaluate $A_0,A_1,A_2$ at words $a,a+1,a+8$ using the same selected index $s_E(a)$, with $+$ denoting xor. Compute (U), then the four averages $Y_z$ over successive pairs of $2^{V(a)}$. Take the log of their average and of their maximum. For pairs use the four masks on origin and partner. The following rows enclose the intermediate $c_j$ at scale $10^{-7}$, first all $j$ for $i=0$ and then for $i=1$ in increasing order.

~~~
set c(i=0) c(i=1)
A00K 7951772 7992699 8038192 8089641 9020924 9425145 9818300 10195907
A00V 8357050 8399792 8445640 8496657 12877123 12940819 13004515 13068212
A00Q 4178525 4262647 6438561 6438561
A01K 7910155 7950945 7996255 8047457 8982280 9383498 9773812 10148804
A01V 8316711 8359189 8404717 8455315 12823010 12885874 12948738 13011602
A01Q 4143861 4226198 6383958 6383958
A10K 7903761 7943522 7987717 8037701 8943375 9341588 9729058 10101405
A10V 8276965 8318538 8363431 8413712 12730435 12797708 12864981 12932254
A10Q 4148688 4231113 6394119 6394119
A11K 7862244 7901872 7945891 7995636 8904782 9300022 9684676 10054428
A11V 8236507 8277830 8322418 8372297 12676043 12742516 12808988 12875460
A11Q 4114565 4195251 6340365 6340365
~~~

**Endpoint certificate.** Use all consecutive intervals on each line. Trials 3 and 5 are the cap comparisons.

~~~
trial band D-points
0 A 0 .0672 .08
1 A .08 .16
2 A .16 .24
3 A .24
4 H 0 .5
5 H .5
~~~

The six characters of each key are trial, zero-based position on its $D$ line, band, choice for $(l,u_2)$ in §3.7 order, indicator of positive $m$, and $i$. In H all three final digits are zero. Between $R$ and the bar give $X_j$ in lexicographic order of $(e,u_3)$. In A use $.061,.0745$ for $e$, and $.125$ for $u_3$ at zero $m$, $0,.125$ at positive $m$. In H use $.0745,.195$ with $u_3=0$. After the bar give $Y_u$ in symbol order.

At each key compute (22) at the common arguments for $c_*$, then $v_{0,1},v_{0,2},\bar v,b,\gamma,T_{uP},t_u,Z_u,C_u$. For each column compute (22) at the actual $e,u_3$, then $L_j$ of (26). With $q=10^7$ take $R=\max_j\lceil qL_j^+\rceil$, $X_j=R-\lceil qL_j^+\rceil$, $Y_u=\lfloor q C_u^-\rfloor-R$ from the upper and lower interval endpoints. Checking the other endpoints gives
$$
           R-X_j-1\le q L_j\le R-X_j,\qquad R+Y_u\le q C_u\le R+Y_u+1 .
$$
The maximum $A_y$ in A is in $[218283771,218283772]10^{-9}$. The optimizer at $.22$ with $\lambda=0$ lies in $[538049390,538049391]10^{-9}$. The smallest and largest $t_u$ lie in unit intervals starting at $463767516,904996416$ respectively at scale $10^{-9}$. The largest absolute log-sum exponent lies in $[41.552968,41.552969]$.

For example key 11A211 uses $D=.16$, $\kappa=.38$, $\rho=.875$, $l=.18$, $u_2=.08$, $m=.075$ and $i=1$. In its second column $e=.061$, $u_3=.125$. Use $e=.0745$, $u_3=0$ just for $c_*$. At symbol 3 these are lower ends of intervals one unit wide at scale $10^{-12}$.
~~~
Value Lower Value Lower
A0 195044074034 c* 64896918974
v01 605002308024 v02 167452387560
b -2511745321547 gamma -124283360471
T30 1852838684378 T31 1588022121275
t3 897634544578 L 1707303128716
C3 1707318082947 margin 14954230
~~~

Each row has $\min X_j=0$. The minima of $Y_u$ by trial are $149,148,149,149,149,379442$. The 99 rows enclose 294 left values and 396 symbol charges, giving all 1,176 margins in $[X_j+Y_u,X_j+Y_u+2]/q$, hence at least $.0000148$. This proves (8).

~~~
key R X | Y
00A000 10499775 0 32801 | 19246 17153 79859 90691
00A001 10499775 0 32801 | 19246 17153 79859 90691
00A010 10505744 182 0 15524 15540 | 21184 20122 82572 97763
00A011 10505744 182 0 15524 15540 | 21184 20122 82572 97763
00A100 10395158 0 11993 | 5286 4160 95632 149
00A101 10395158 0 11993 | 5286 4160 95632 149
00A110 10407544 6692 5005 1513 0 | 149 149 91367 330
00A111 10407544 6692 5005 1513 0 | 149 149 91367 330
00A200 10539158 0 11993 | 48485 57704 102392 174874
00A201 10539158 0 11993 | 48485 57704 102392 174874
00A210 10551544 6692 5005 1513 0 | 43869 54039 98548 174929
00A211 10551544 6692 5005 1513 0 | 43869 54039 98548 174929
01A000 11239771 0 32686 | 122567 107408 35874 242089
01A001 11001155 0 32338 | 166044 101849 106194 190230
01A010 11246790 137 0 15324 15426 | 125338 109921 39151 243304
01A011 11006662 29 0 14842 15082 | 171109 106925 111649 194231
01A100 11137079 0 11880 | 120868 120187 56216 316488
01A101 10890770 0 11542 | 174804 125325 136669 276500
01A110 11150509 6760 5117 1432 0 | 116788 116096 52670 312293
01A111 10903040 6990 5451 1299 0 | 172677 123459 134958 274754
01A200 11281079 0 11880 | 118735 104228 32110 218656
01A201 11034770 0 11542 | 171304 108089 111388 176399
01A210 11294509 6760 5117 1432 0 | 114927 100106 28811 212945
01A211 11047040 6990 5451 1299 0 | 169448 106191 109925 173136
02A000 11380733 0 32661 | 97767 80846 11391 95495
02A001 11096771 0 32217 | 147358 71252 93496 29648
02A010 11387952 128 0 15281 15401 | 100494 83022 14686 94528
02A011 11102190 1 0 14678 14962 | 152821 76486 99389 32006
02A100 11278408 0 11855 | 116697 100984 30729 214260
02A101 10985285 0 11424 | 178058 104339 123933 162818
02A110 11292040 6776 5142 1415 0 | 112673 96645 27217 208330
02A111 10997565 7080 5569 1257 0 | 176337 102627 122585 159780
02A200 11422408 0 11855 | 89328 71615 3433 59447
02A201 11129285 0 11424 | 149786 73300 96235 5129
02A210 11436040 6776 5142 1415 0 | 85473 67162 149 51574
02A211 11141565 7080 5569 1257 0 | 148233 71470 95112 149
10A000 17234637 0 44276 | 17498 81502 17671 138286
10A001 16955740 0 43703 | 33724 14695 75722 37510
10A010 17241796 0 771 26594 27633 | 19385 82421 20930 140069
10A011 16961213 0 935 25982 27232 | 37575 18019 80827 41868
10A100 17131330 0 23284 | 27652 76295 34088 168462
10A101 16843143 0 22729 | 55855 23797 103001 83288
10A110 17139008 756 0 6656 6138 | 29343 77944 36895 176188
10A111 16848993 598 0 5903 5589 | 59716 28047 107854 93765
10A200 17275330 0 23284 | 10596 76397 11218 122245
10A201 16987143 0 22729 | 37065 20241 79430 32192
10A210 17283008 756 0 6656 6138 | 11469 75920 13545 120411
10A211 16992993 598 0 5903 5589 | 40069 22345 83764 33119
11A000 17297382 0 44986 | 20697 92030 18047 109036
11A001 17037402 0 43344 | 42403 37340 78212 22828
11A010 17307234 0 208 27476 27762 | 19459 89119 18364 102920
11A011 17038300 0 625 25738 26561 | 50353 44028 87608 26480
11A100 17201458 0 23912 | 25565 85250 28187 163259
11A101 16927412 0 22296 | 63866 49283 103913 96919
11A110 17212308 1244 0 7919 6750 | 23702 82702 27603 163143
11A111 16929032 837 0 5804 5157 | 71526 56658 112740 106878
11A200 17345458 0 23912 | 2867 74006 1235 70927
11A201 17071412 0 22296 | 39470 34633 76206 152
11A210 17356308 1244 0 7919 6750 | 149 69257 149 60840
11A211 17073032 837 0 5804 5157 | 46239 39789 84494 148
20A000 21897211 0 61264 | 13894 127314 10862 118227
20A001 21655582 0 59114 | 149 9376 24731 149
20A010 21907191 0 1429 43521 45047 | 14224 126146 12058 125482
20A011 21656493 0 1976 41245 43474 | 8898 18001 34128 17199
20A100 21800041 0 39930 | 149 96463 1829 149822
20A101 21544019 0 37813 | 149 149 27761 53384
20A110 21809822 50 0 22515 22558 | 830 96886 3219 165396
20A111 21544813 0 482 20227 20954 | 9403 10312 37523 78699
20A200 21944041 0 39930 | 3053 117945 149 102685
20A201 21688019 0 37813 | 4349 15550 29015 150
20A210 21953822 50 0 22515 22558 | 3092 116100 1090 106538
20A211 21688813 0 482 20227 20954 | 12729 23464 38070 13763
21A000 21935842 0 61284 | 50778 172476 45315 103609
21A001 20859124 0 59257 | 902327 925496 922607 856493
21A010 21945752 0 1417 43544 45055 | 50860 170161 46366 104516
21A011 20859998 0 1950 41396 43592 | 910722 932868 931770 867089
21A100 21838588 0 39949 | 39821 148654 38616 179694
21A101 20748281 0 37955 | 904551 921792 927653 952708
21A110 21848323 62 0 22550 22577 | 40267 148034 39866 189587
21A111 20749050 0 458 20375 21070 | 913468 930813 937185 972244
21A200 21982588 0 39949 | 36298 157164 31286 70757
21A201 20892281 0 37955 | 901711 924882 922345 838339
21A210 21992323 62 0 22550 22577 | 36070 154189 32060 68403
21A211 20893050 0 458 20375 21070 | 909734 931565 931161 845646
30A000 22979860 0 66805 | 23765 30398 14143 1118797
30A001 21909182 0 64617 | 780545 772243 853960 1860641
30A010 22989814 0 1831 48987 50917 | 23919 30578 16531 1112385
30A011 21910060 0 2406 46667 49336 | 791240 783124 864695 1864931
30A100 22882185 0 45383 | 328 149 149 1069523
30A101 21797812 0 43229 | 784031 768923 856878 1838297
30A110 22891900 0 342 27844 28281 | 149 149 2182 1064253
30A111 21798584 0 903 25562 26720 | 794258 779491 867141 1843595
30A200 23026185 0 45383 | 10939 17504 2541 1087566
30A201 21941812 0 43229 | 782641 774544 856261 1844607
30A210 23035900 0 342 27844 28281 | 11185 17737 4986 1081025
30A211 21942584 0 903 25562 26720 | 793313 785362 866973 1848650
40H000 18795596 0 6940015 | 41517 417762 16720 2064588
41H000 19461892 0 6940015 | 30161 463900 149 1061902
50H000 20903933 0 7027117 | 409457 384805 379442 1625705
~~~
