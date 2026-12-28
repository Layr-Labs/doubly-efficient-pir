# 3 continued. Counting the raw list

Use normalized counts per $h$ outside single groups, with $e=\ell/h$ in limits. All polynomial and slot factors at bounded depth cost $o(1)$ in rates. We may take subsequential limits of all frequencies after fixing the grid indices since alphabets are fixed and the positive grid of $e$ is finite. This also makes the estimates uniform. Fixed mesh errors will be recorded separately.

## 3.5. Widths and entropy

Write $I_0(x)=1-H(x)$, $\phi(t)=\log((1+2^t)/2)$,
$$
 \Phi_b(t)=(1+b)\phi(t/(1+b))
    =\max_{0\le x\le1}\{tx-(1+b)I_0(x)\}.
$$
The optimizer and derivative are $1/(1+2^{-t/(1+b)})$. Thus $\Phi_b$ is increasing convex and 1-Lipschitz, nonincreasing in $b\ge0$.

Now $d$ is normalized, $D=d/e$ and $N=1-3e$ is the pool length. Its entering flag fraction is $\beta$. Put $\kappa=2.55D$ in A and zero in H, so $k/h\to e\kappa$ with $k$ the integer quartet count. In the first-pivot empirical law write $Z=(W,\Omega)$ and $q=P+W$. Both $A,q$ are balanced and $P\ge A$. Define
$$
 a=r_U\mathbf1_{W=0}+\mathbf1_{\Omega=0},\qquad
 x=\mathbb E[a\mathbf1_{q=0}].
$$
Stars contribute zero. The first $\ell$ sites of the list in §3.1 differ from the sites at $q=0$ by at most $2\tau'=o(\ell)$ by the slab. Thus their flag fraction tends to $x$. By the minimum window rule the source density $\chi$ satisfies
$$
         e(1-D-\kappa)\chi\le e(1-D-\kappa)x+1/Q_0.                                   \tag{18}
$$
The reserve and spare sites have respective normalized flag counts $e(\mathbb E a-x)$ and $e[x-(1-D-\kappa)\chi]$.

Let $f_0=\mathbb E(2-r_U)$ and $\mathcal B=f_0-H(\Omega\mid U,P,W)$. This deficit averages $I_0(\Pr(\Omega=0\mid U,P,W))$ over the cells having an auxiliary bit, with their actual probabilities. Stars have zero cost. The first tag count and pivot filter give rate at most
$$
 e[H(P,W\mid U)-1/2-\mathcal B]-NI_0(\beta).
$$
Indeed $l/\ell\to1/2$ and the masses yield $e[H(Z\mid U)-1-f_0]-NI_0(\beta)$, to which we add $eH(P\mid U,Z)$ for the pivot. This uses the multinomial upper bound by the entropy, obtained by giving all words of the type their product probabilities.

Set $E_0=H(P,W\mid A,U)$, $D_{\max}=.188$ in A and $.5$ in H. We have $0\le D\le D_{\max}$. If $D<D_{\max}-2^{-41}$ then
$$
 D\ge 1.5-E_0+\mathcal B+NI_0(\beta)/e-2^{-41}. \tag{19}
$$
Indeed $\ell^{-1}\log(M_ZM_P)$ is at most $H(P,Z\mid A,U)\le E_0+f_0-\mathcal B$ in the limit by conditioning. The term of (17) using $M_P$ alone satisfies $\ell^{-1}\log M_P\le1/2+o(1)$ since $A=1$ forces $P=1$. The capacity is $\ell$ and the mesh loses at most $2^{-41}$ in the limit. Thus the $M_P$ term alone permits at least the capped width minus this error. Subtracting the other term's log from the capacity proves (19) in the stated range. Within $2^{-41}$ of the cap use its endpoint comparison at $D_{\max}$ with multiplier zero and allow the width perturbation below.

In A let the widths of stages 2 and 3 be $e x_j$ with $0\le x_j\le a_j$. Let $\mathcal I$ at a stage sum $uI_0(y/u)$ over the tested sets of $Q_fQ_p$, of normalized lengths $u$ and zero counts $y$. If a next grid width $r$ exists, it fails. At its empirical deficit $\mathcal I'$ the binomial upper estimate gives $1<2^r Q_pQ_f\le2^{r-h\mathcal I'}$, so $r/h>\mathcal I'$. Only the two chain sets can change, transferring mass $z\le1/Q_0+o(1)$ to deferral. Splitting off this mass increases the summed deficit by concavity. Merging it into a set of size $a$ reduces it by at most $(a+z)H(z/(a+z))\le H(z)$ by including the group indicator. At the last grid point use proximity to the cap. Since $H(1/Q_0)<52/Q_0$, we get $ex_j\ge\min(ea_j,\mathcal I)-53/Q_0$ in limits. Take $\lambda_j=\beta_j$ from §3.2 if $\mathcal I\le ea_j$, zero otherwise. The following quantity can therefore be added to a rate.
$$
 0\le\lambda_j(e x_j-\mathcal I)+53/Q_0. \tag{20}
$$
At $\lambda_j=0$ we may replace $x_j$ by $a_j$ within the mesh errors below.

## 3.6. Fair test prices

For a price $g$ at a test zero and zero at a one set $p_g=\Phi'_{\lambda_j}(g)$,
$W_0=(2p_g)^{-\lambda_j}$, $W_1=(2(1-p_g))^{-\lambda_j}$. The tangent to $I_0$ at $p_g$ gives, for $i$ zeros among $a>0$ tests of one set,
$$
 2^{-\lambda_j a I_0(i/a)}\le W_0^iW_1^{a-i},
 \qquad (2^gW_0+W_1)/2=2^{\Phi_{\lambda_j}(g)} .                            \tag{R}
$$
After (20) use this replacement at each trial width and multiplier, taking a constant $g$ per tested set. First bound the continuation for each actual profile. A surviving retained flag costs one for its two guesses. All charges will depend only on recorded counts. Apply (F), then drop the restrictions selecting this width and these multipliers, using nonnegative summands. Thus the free rows are averaged independently at each nonzero tag. Extend the resulting fair-row expression also to zero, bounding the sum by $2^\ell$ times a uniform-tag average. In that average the chain outputs after the first are independent fair bits since the subdiagonal gives a bijection from $Z_{1:m-1}$ to $T_{2:m}$. The first forced zero costs at most twice its fair average. This reasoning uses trial means, without assuming independence of the constructed tests.

In stage 4 include a bit per surviving flag even for final completions and take multiplier zero. By (R) this gives $2^{\ell+o(h)}(3/2)^z$ as needed in (6). At stages 2 and 3 take $x_j=\lambda_j=0$ in H. With (6) set
$$
 C_2=\Phi_{\lambda_2}(1),\quad U_3=\Phi_{\lambda_3}(1),\quad
 F=\Phi_{\lambda_3}(\tau),\quad P_F=\Phi_{\lambda_2}(F),\quad P_C=\Phi_{\lambda_2}(U_3).
$$
Aside from tags, width additions and $pe$, stage 3 charges $U_3$ per entering retained flag and $F$ for each other entering flag. At stage 2 each reserve flag costs $P_F$. Each spare flag and each deferred source flag costs $P_C$ since its position must be retained at stage 3. Each retained source flag costs $C_2$. These charges use separate counts in (R). The trailing rule gives at most $\chi e(1-D-\kappa-x_2)$ retained source flags up to mesh errors, counting the flags before testing. Therefore the total of these charges is bounded up to mesh errors by
$$
 e[P_F(\mathbb E a-x)+P_C x+(C_2-P_C)(1-D-\kappa-x_2)\chi].
$$
By (18) this is at most, again up to mesh errors,
$$
       e\mathbb E[a v_q],\qquad
 v_1=P_F,\quad v_0=P_C+(C_2-P_C)(1-D-\kappa-x_2).                                \tag{21}
$$
Indeed $0\le1-D-\kappa-x_2\le1-D-\kappa$ and $C_2\ge P_C$.

Write $N'=N-4e\kappa$ and $t=e(1-D-\kappa-x_2-x_3)/N'$. The balanced quartet window leaves $\beta N'$ flags in the unused pool up to mesh error. At stage 3 exactly $m-r^{(2)}-r^{(3)}$ of its sites are retained. By the minimum window and trailing rule together, the number of survivors retained there is at most $t$ times the number of pool survivors outside the quartets, up to mesh errors. This holds for each profile before (F). Thus use $g=F+(U_3-F)t$ on this whole free-row count. Its normalized charge is at most $\beta N'\Phi_{\lambda_2}(g)$ up to mesh errors. In H this is simply $\beta N P_F$ since $U_3=F=c$.

**Quartet charges.** Condition on $v_I$ in the uniform average. All origins except the first use distinct independent fair bits of $u_1,\ldots,u_k$, independent of the chain. These inputs enter no other charge after free-row averaging. We may again pay a factor two for the first test. Within a quartet suppress the index $i$. Directly check the following for the eight $x$ and eight $z$ of §3.2. The triple of nonorigin tests runs through all binary triples. The origin is selected exactly at triples $000$ and $111$. Whenever a nonorigin is selected its test is one.

For a flagged origin the cost after its test average is $c=\phi(1)$ when selected and $p_F=\phi(F)$ otherwise. Each flagged partner pays $F$ at a test zero. These tests lie outside $Q_pQ_f$. At fixed $z$ call the sum $V(z)$. For origin flag $o$ and $a'$ flagged partners put $Y_z=2^{V(z)}$. The maximum log charge is $T=o c+a'F$, attained at $000$. The uniform average has logarithm $R$ with
$$
 2^R=2^{(o+a')p_F}
        +o(2^c-2^{p_F})(1+2^{a'F})/8 .                                      \tag{22}
$$
Indeed the second term corrects just the two triples where the origin is selected.

Define $B_0$ as $R$ at $o=1,a'=3$ and $B_1=c+3F$. For every flag word
$$
             R\le a'p_F+o(B_0-3p_F) .
$$
For $o=1$ divide (22) by $2^{a'p_F}$. With $b=2^F$, $(1+b^{a'})/((1+b)/2)^{a'}$ is nondecreasing in $a'$ by $(b-1)(b^{a'}-1)\ge0$. Since $B_0\ge4p_F$ and $c\ge F$, both this bound and $T$ increase weakly with the number of flagged origins at fixed total flag count. The common shift makes at most a quarter of flags origins. Hence the respective sums in individual bits are at most $\beta k B_0,\beta k B_1$ up to mesh errors by the balanced window.

The product of $Y_z$ is constant at each type. Summing over the inherited input using (K), and bounding the maximum there by the sum of its two arguments, therefore costs at most
$$
              S(h)\big[2^{\sum R}+\operatorname{poly}(h)2^{\sum T-dh}\big].    \tag{23}
$$
The first term is the uniform sum over all displacement words, factoring over quartets. The second uses separate maxima and polynomially many types. No branch of the algorithm tests the type.

## 3.7. Combined bound

Use $i=0,1$ for the two terms of (23) and just $i=0$ in H. At each choice put
$$
            A_i=\frac{N'\Phi_{\lambda_2}(F+(U_3-F)t)+e\kappa B_i}{N}.
$$
Thus the pool and quartet cost is at most
$$
                         N\beta A_i-ieD                                      \tag{24}
$$
maximized over the choices, up to mesh and vanishing errors. At each uncapped comparison add $e\lambda$ times the slack of (19) for the trial $\lambda$ below. Use $\lambda=0$ near the cap. Combining the pool with the tail cost of §3.5 uses
$\beta A_i-(1+\lambda)I_0(\beta)\le\Phi_\lambda(A_i)$.
Including (6), (20), (21) and the stage-2 and stage-3 tag factors, the raw rate is bounded by the largest of
$$
 \begin{aligned}
 &e\big[1.5+p+H(P,W\mid U)+\lambda E_0+\mathbb E[a v_q]-(1+\lambda)\mathcal B\\
 &\qquad +\lambda(D-1.5)-iD+\lambda_2 x_2+\lambda_3 x_3\big]
      +N\Phi_\lambda(A_i)+2^{25}/Q_0+e2^{-36}+o(1).
 \end{aligned}                                                                \tag{25}
$$

The mesh allowance in units $1/Q_0$ includes $53$ twice for (20), $4\cdot53$ twice for the two cap substitutions, and 100 for (18), one source rotation, the balanced quartet window and the unused-pool minimum and rotation. These window errors are on total counts with coefficients below three since $B_0,B_1<2$ at the four multiplier choices in A. Each $x_j$ has rate slope at most $4e$ in absolute value. Indeed (21) contributes at most $e$ since $x\le1$, the pool at most $e$ by the 1-Lipschitz bounds, and the explicit width term at most $e$.

For (19) allow $e2^{-41}$ since all $\lambda\le1$. Within $2^{-41}$ of a cap use its endpoint with $\lambda=0$. To bound this change put $\rho=2.55$ in A and zero in H. The first term of $NA_i$ is
$$
 R(z,w)=z\Phi_{\lambda_2}(F+(U_3-F)w/z),\qquad
 z=N',\quad w=e(1-D-\kappa-x_2-x_3).
$$
Both partial derivatives have absolute value at most one since $0\le w\le z$, $0\le F\le U_3\le1$, and $\Phi_{\lambda_2}$ and its derivative lie in $[0,1]$ on this range. Thus its absolute $D$ slope is at most $e(4\rho+1+\rho)$. Add $2e\rho$ for quartets, $e(1+\rho)$ for (21) and $e$ for $-ieD$. The outer price is 1-Lipschitz in $NA_i$, so $e(3+8\rho)<32e$ bounds the total slope at $\lambda=0$. This fits $e2^{-36}$.

Fix the empirical law, $i$ and all discrete choices including $\lambda,\lambda_j$. The function $NA_i$ is separately convex in $e,D,x_2,x_3$ on each interval below. Indeed $R$ is a convex perspective with separately affine arguments and $\kappa=\rho D$. The outer increasing perspective $N\Phi_\lambda(A_i)$ preserves separate convexity. The remaining terms are separately affine. Take both endpoints of the band of $e$ and interval of $D$, using $(\lambda_j,x_j)$ among $(0,a_j),(\beta_j,0),(\beta_j,a_j)$ in A. These bounds need no feasibility at extrapolated vertices. At zero use the continuous limit with $p=1$ in A, giving at most
$\phi(\phi(\phi(c)))+2^{-25}=\log(17/16)+2^{-25}<C_*$.

## 3.8. Four trials

At a positive vertex the auxiliary deficit and the variational formula in §3.5 give
$$
 \mathbb E[a v_q]-(1+\lambda)\mathcal B\le\mathbb E V_{UPW},\quad
 V_{uPW}=r_u(1-W)v_q+(2-r_u)\Phi_\lambda(v_q).
$$
Here $u$ indexes the predictor symbol. The first test and any repetition are fixed given $U,P,W$, leaving just the separate test when present.
The full bucket matters here. Conditioning on $A$ can only decrease $H(W\mid P,U)$, so
$$
 H(P,W\mid U)+\lambda E_0
 \le H(P\mid U)+\lambda H(P\mid A,U)+(1+\lambda)H(W\mid P,U).
$$
Define $\mathcal L_s(X,Y)=s\log(2^{X/s}+2^{Y/s})$ for $s>0$ and $\mathcal L_0(X,Y)=\max(X,Y)$. The elementary inequality $sH(t)+(1-t)X+tY\le \mathcal L_s(X,Y)$ follows from nonnegativity of binary relative entropy or directly by differentiation.

Use seven trial numbers $\lambda,b_0,b_1,b_2,g_0,g_1,g_2$ and table index $j$ from a row below. Take $\lambda$ and $j$ common throughout the corresponding vertex reduction. At the individual vertex set
$$
 \begin{aligned}
 b&=b_0+10b_1(v_0-.45)+100b_2(P_F-.17),\\
 \gamma&=g_0+10g_1(v_0-.45)+100g_2(P_F-.17),\\
 T_{uP}&=\mathcal L_{1+\lambda}\big(
         V_{uP0}+\gamma(P-1/2),\,V_{uP1}+\gamma(1/2-P)\big).
 \end{aligned}
$$
As $q=P+W$ is balanced, the mean added price $\gamma(q-1/2)$ vanishes. Apply $\mathcal L_{1+\lambda}$ to $W$ conditional on $U,P$, leaving the mean charge $T_{UP}$. Write $\mathcal D=\mathcal D^{(j)}$ for the chosen table. For each $u$ take
$$
 t_u=\max\left(2^{T_{u1}-\mathcal D(1,u)-b},\quad
      \frac1{1+2^{(T_{u0}-T_{u1})/(1+\lambda)}}\right).
$$
Charge $H(P\mid U)$ by the cross entropy at these trial one-probabilities. At $A=1$ we have $P=1$, so the resulting price minus $\mathcal D(1,u)$ is at most $b$. At $A=0$ also absorb $\lambda H(P\mid A,U)$ by $\mathcal L_\lambda$, obtaining
$$
 Z_u=\mathcal L_\lambda(T_{u0}-\log(1-t_u),\,T_{u1}-\log t_u)-\mathcal D(0,u).
$$
These statements include $\lambda=0$. Since $A$ is balanced, subtracting $e\mathbb E\mathcal D(A,U)$ in (25) requires only the four tests
$$
 1.5+p+\lambda(D-1.5)-iD+\lambda_2x_2+\lambda_3x_3+
 \frac{N\Phi_\lambda(A_i)+2^{-25}-C_*}{e}+\frac{b+Z_u}{2}<0. \tag{26}
$$
The same selected window passes (H) for every table. The tolerance in (H) is affine after multiplying by $e$.

In A use trials 0 and 1 on $[0,.109],[.109,.188]$ respectively for both choices of $i$. Either works at the common endpoint. In H use trial 2 on $[0,.5]$. For the cap comparison use trial 3 in both bands, just at $D=.188$ or $.5$ respectively.
~~~
trial j lambda b0 b1 b2 g0 g1 g2
0 0 0.50357456 -2.41380905 0.01341106 0.00824022 0.08333121 0.16559608 -0.01173500
1 0 0.44244249 -2.46107495 0.01990232 0.00941484 0.13329122 0.20921491 -0.05046809
2 1 0.10968238 -2.80381480 0.02281078 0.00903795 0.19395580 0.19804194 -0.02512264
3 1 0.00000000 -2.85610099 0.05296064 0.00823923 0.34953546 0.23826037 -0.02789456
~~~
At $e=.0722$ in A there are $5\cdot3^2\cdot2\cdot4=360$ tests. In H there are $(2+1)\cdot4=12$ at each of $.0722,.195$. All 384 slacks exceed $.000014$, covering $2^{-36}+10^{-10}$. All trial probabilities lie in $(.48,.90)$. Use §8's interval arithmetic with $\mathcal L_s(X,Y)=Y+s\log(1+2^{(X-Y)/s})$ for $s>0$. The absolute exponent is below 31. The following enclosures finish the proof of (8).

## 3.9. Evaluated intervals for (26)

Write (26) as $L-C_u<0$, with $C_u=-(b+Z_u)/2$. At a given trial, $D$, band, $(\lambda_2,x_2)$ and $\lambda_3$, this charge depends only on $u$. The other term $L$ depends on $e,x_3,i$ but not $u$. Thus one row per group gives an interval for every slack.

Use §8's outward arithmetic on exact inputs, never feeding printed rounding back. The next table gives lower endpoints for intervals one unit wide at scale $10^{-10}$. The digits indicate whether $\lambda_2,\lambda_3$ take their positive values. Compute $B_0$ by (22) on four flags and $B_1=c+3F$, setting both unused values to zero in H.

~~~
Band C2 U3 F PF PC B0 B1
A00 5849625007 5849625007 3219280948 1699250014 3219280948 7992816215 15507467853
A01 5849625007 5792754610 3199112028 1688048540 3185185619 7951066132 15446961093
A10 5718029935 5849625007 3219280948 1684988350 3172757219 7992816215 15507467853
A11 5718029935 5792754610 3199112028 1673964090 3139546912 7951066132 15446961093
H00 5849625007 5849625007 5849625007 3219280948 3219280948 0 0
~~~

**Row order.** The first digit selects a line below. The second, 0 or 1, picks its left or right $D$ endpoint, using 0 on a singleton.
~~~
k Band Dlo Dhi Trial
0 A 0 .109 0
1 A .109 .188 1
2 A .188 .188 3
3 H 0 .5 2
4 H .5 .5 3
~~~
The letter gives the band. The next digit 0, 1 or 2 selects $(0,a_2),(\beta_2,0),(\beta_2,a_2)$ for $(\lambda_2,x_2)$. The final digit selects $0,\beta_3$ for $\lambda_3$. In H both digits are 0 and all four parameters vanish.

Between $R$ and the bar are $X_l$ in lexicographic order of $(e,x_3,i)$, last index fastest. In A use $e=.0722$, $x_3=a_3$ for $\lambda_3=0$ and $x_3=0,a_3$ otherwise, with $i=0,1$. In H take $e=.0722,.195$ and $x_3=i=0$. After the bar are $Y_u$ in symbol order $0,1,2,3$.

**Decoding.** Put $q=10^7$. The printed integers give
$$
 qL_l\in[R-X_l-1,R-X_l],\qquad q C_u\in[R+Y_u,R+Y_u+1].
$$
Thus all 384 individual slacks satisfy
$$
           C_u-L_l\in[(X_l+Y_u)/q,(X_l+Y_u+2)/q].
$$
Each row has $\min_l X_l=0$. The minima of $Y_u$ by first digit are $149,149,1794,2306,206505$. Hence every slack is at least $.0000149$.

**Reproduction.** At each key use the band and $D$ to compute $p,\kappa$ and the seven prices of the first table, then $v_0,v_1,b,\gamma$. For each symbol form $T_{u0},T_{u1},t_u,Z_u,C_u$. For each column $l$ form $N,N',t,A_i$ and
$$
 L_l=1.5+p-iD+\lambda_2x_2+\lambda_3x_3+\lambda(D-1.5)
          +[N\Phi_\lambda(A_i)+2^{-25}-C_*]/e .
$$
With interval ends denoted by superscripts $-,+$, take
$$
 R=\max_l\lceil qL_l^+\rceil,\qquad X_l=R-\lceil qL_l^+\rceil,\qquad
 Y_u=\lfloor q C_u^-\rfloor-R .
$$
Check the other two ends by $qL_l^-\ge R-X_l-1$ and $q C_u^+\le R+Y_u+1$. The 33 rows enclose 96 values of $L$ and 132 of $C$. We have $.4819332<t_u<.8964713$ and maximum absolute exponent below $30.719749$ in the positive-parameter log sums.

**Worked entry.** Key 01A21 uses $D=.109$, trial 0, $\kappa=.27795$ and both positive multipliers. In its third column $e=.0722$, $x_3=.117$, $i=0$. Take symbol 3. Here $N=.7834$, $N'=.70312804$. For $G'=F+(U_3-F)t$ and the other entries, these intervals have the indicated lower endpoints and width one in units of $10^{-12}$.
~~~
Quantity Lower Quantity Lower
G' 330965046746 Ai 176041183327
v0 451142880455 v1 167396409064
b -2415801193827 gamma 88279089196
T30 1992678170663 T31 1681268941856
t3 895008603407 L 1586667436574
C3 1586682415218 Slack 14978643
~~~
Thus $R=15866675$, $X_l=0$, $Y_3=149$, enclosing this slack between $.0000149$ and $.0000151$.

~~~
Key R x-values | y-values
00A00 15343152 0 0 | 8176 9540 88652 4591
00A01 15359215 0 0 1130 1130 | 149 3142 80911 6021
00A10 15313586 0 0 | 8912 7292 96163 13151
00A11 15328843 307 307 0 0 | 311 149 88047 13761
00A20 15406504 0 0 | 10440 20964 82199 23595
00A21 15422666 372 372 0 0 | 2173 14262 74219 24486
01A00 15769406 0 372 | 35604 91972 41987 23668
01A01 15790013 0 3011 875 4259 | 28748 87113 34515 24484
01A10 15752848 0 443 | 11156 63515 26260 17055
01A11 15772702 519 3606 0 3454 | 3628 57852 18318 17461
01A20 15845922 0 702 | 7466 69763 8054 149
01A21 15866675 589 3930 0 3709 | 149 64360 149 149
10A00 16629741 1544 0 | 30793 36208 35271 188324
10A01 16648838 0 1096 1021 2507 | 26291 31602 30695 176403
10A10 16613082 1470 0 | 5377 5582 18000 171874
10A11 16631353 375 1549 0 1558 | 149 149 12887 159732
10A20 16705785 1200 0 | 5303 13091 5368 142216
10A21 16725227 445 1885 0 1823 | 149 7811 149 129721
11A00 16894174 4999 0 | 89335 114183 51003 82905
11A01 16913523 458 0 1260 1472 | 88761 113556 49782 71563
11A10 16886879 4944 0 | 47161 68856 17573 75601
11A11 16905002 557 165 0 268 | 46252 67890 16195 65290
11A20 16979521 4479 0 | 43022 68334 1904 11978
11A21 16999006 632 697 0 724 | 41886 67113 149 149
20A00 22826214 41952 0 | 63702 56979 122951 786369
20A01 22845974 37392 0 39774 3347 | 64242 57259 123567 767461
20A10 22818764 41873 0 | 1794 1848 60759 851976
20A11 22837104 37297 0 38295 1948 | 1880 1936 60910 836948
20A20 22910113 41205 0 | 25250 16559 84679 689703
20A21 22929297 36639 0 37552 1861 | 25855 16850 85360 670721
30H00 19582586 0 7115532 | 2307 2307 2307 2306
31H00 20130997 0 7115531 | 28133 213102 2308 2307
40H00 21323584 0 7192511 | 277491 206505 234932 1059604
~~~
