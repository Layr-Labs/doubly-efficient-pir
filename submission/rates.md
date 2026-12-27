# 3 continued. Counting the raw list

Use normalized counts per $h$ outside single groups, with $e=\ell/h$ in limits. All polynomial and slot factors at bounded depth cost $o(1)$ in rates. We may take subsequential limits of all frequencies after fixing the grid indices since alphabets are fixed and the positive grid of $e$ is finite. This also makes the estimates uniform. Fixed mesh errors will be recorded separately.

## 3.5. Widths and entropy

Write $I_0(x)=1-H(x)$, $\phi(t)=\log((1+2^t)/2)$,
$$
 \Phi_b(t)=(1+b)\phi(t/(1+b))
    =\max_{0\le x\le1}\{tx-(1+b)I_0(x)\}.
$$
The optimizer and derivative are $1/(1+2^{-t/(1+b)})$. Thus $\Phi_b$ is increasing convex and 1-Lipschitz, nonincreasing in $b\ge0$.

Now $d$ is normalized, $D=d/e$ and $N=1-3e$ is the pool length. Its entering flag fraction is $\beta$. Put $\kappa=\min(2.52D,.4032)$ in mixed bands and zero in H, so $k/h\to e\kappa$ with $k$ the integer quartet count. In the first-pivot empirical law write $Z=(W,\Omega)$ and $q=P+W$. Both $A,q$ are balanced and $P\ge A$. Define
$$
 a=r_U\mathbf1_{W=0}+\mathbf1_{\Omega=0},\qquad
 x=\mathbb E[a\mathbf1_{q=0}].
$$
Stars contribute zero. Before filling, the list of sites at zeros has length $\ell+o(\ell)$ and flag density tending to $x$. It needs at most $o(\ell)$ fill sites. By the minimum window rule its source density $\chi$ satisfies
$$
         e(1-D-\kappa)\chi\le e(1-D-\kappa)x+1/Q_0.                                   \tag{18}
$$
The reserve has normalized flag count $e[\mathbb E a-(1-D-\kappa)\chi]$.

Let $f_0=\mathbb E(2-r_U)$ and $\mathcal B=f_0-H(\Omega\mid U,P,W)$. This deficit averages $I_0(\Pr(\Omega=0\mid U,P,W))$ over the cells having an auxiliary bit, with their actual probabilities. Stars have zero cost. The first tag count and pivot filter give rate at most
$$
 e[H(P,W\mid U)-1/2-\mathcal B]-NI_0(\beta).
$$
Indeed $l/\ell\to1/2$ and the masses yield $e[H(Z\mid U)-1-f_0]-NI_0(\beta)$, to which we add $eH(P\mid U,Z)$ for the pivot. This uses the multinomial upper bound by the entropy, obtained by giving all words of the type their product probabilities.

Set $E_0=H(P,W\mid A,U)$, $D_{\max}=.24$ in the mixed bands and $.5$ in H. We have $0\le D\le D_{\max}$. If $D<D_{\max}-2^{-41}$ then
$$
 D\ge 1.5-E_0+\mathcal B+NI_0(\beta)/e-2^{-41}. \tag{19}
$$
Indeed $\ell^{-1}\log(M_ZM_P)$ is at most $H(P,Z\mid A,U)\le E_0+f_0-\mathcal B$ in the limit by conditioning. The term of (17) using $M_P$ alone satisfies $\ell^{-1}\log M_P\le1/2+o(1)$ since $A=1$ forces $P=1$. The capacity is $\ell$ and the mesh loses at most $2^{-41}$ in the limit. Thus the $M_P$ term alone permits at least the capped width minus this error. Subtracting the other term's log from the capacity proves (19) in the stated range. Within $2^{-41}$ of the cap use its endpoint comparison at $D_{\max}$ with multiplier zero and allow the width perturbation below.

In mixed bands let the widths of stages 2 and 3 be $e x_j$ with $0\le x_j\le a_j$. Let $\mathcal I$ at a stage sum $uI_0(y/u)$ over the tested sets of $Q_fQ_p$, of normalized lengths $u$ and zero counts $y$. If a next grid width $r$ exists, it fails. At its empirical deficit $\mathcal I'$ the binomial upper estimate gives $1<2^r Q_pQ_f\le2^{r-h\mathcal I'}$, so $r/h>\mathcal I'$. Only the two chain sets can change, transferring mass $z\le1/Q_0+o(1)$ to deferral. Splitting off this mass increases the summed deficit by concavity. Merging it into a set of size $a$ reduces it by at most $(a+z)H(z/(a+z))\le H(z)$ by including the group indicator. At the last grid point use proximity to the cap. Since $H(1/Q_0)<52/Q_0$, we get $ex_j\ge\min(ea_j,\mathcal I)-53/Q_0$ in limits. Take $\lambda_j=\beta_j$ from §3.2 if $\mathcal I\le ea_j$, zero otherwise. The following quantity can therefore be added to a rate.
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
 C_2=\Phi_{\lambda_2}(1),\qquad U_3=\Phi_{\lambda_3}(1),\qquad
 F=\Phi_{\lambda_3}(\tau),\qquad P_F=\Phi_{\lambda_2}(F).
$$
Aside from tags, width additions and $pe$, stage 3 charges $U_3$ per entering retained flag and $F$ for each other entering flag. At stage 2 each source flag costs $C_2$ retained or $P_F$ deferred. Each reserve flag costs $P_F$. The trailing rule on the source defers at least $\chi e x_2$ flags up to a mesh error. Combining the source and reserve and using (18) gives, up to mesh errors,
$$
       e\mathbb E[a v_q],\qquad
 v_1=P_F,\quad v_0=P_F+(C_2-P_F)(1-D-\kappa-x_2).                                \tag{21}
$$
Indeed $0\le1-D-\kappa-x_2\le1-D-\kappa$ and $C_2\ge P_F$.

Write $N'=N-4e\kappa$ and $t=e(1-x_3)/N'$. The balanced quartet window leaves $\beta N'$ flags in the unused pool up to mesh error. Of its survivors at most fraction $t$ are retained in stage 3 up to mesh errors by the minimum window and trailing rule. This applies at each profile before (F), so use $g=F+(U_3-F)t$ on this whole free-row count. Its normalized charge is at most $\beta N'\Phi_{\lambda_2}(g)$. In H this is simply $\beta N P_F$ since $U_3=F=c$.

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
      +N\Phi_\lambda(A_i)+2^{25}/Q_0+e2^{-38}+o(1).
 \end{aligned}                                                                \tag{25}
$$

The mesh allowance in units $1/Q_0$ includes $53$ twice for (20), $4\cdot53$ twice for the corresponding cap substitutions and 100 for windows and rotations. The latter use (18), one source rotation, one balanced group window and one unused-pool minimum and rotation. All their errors concern total counts, with coefficients below three by $B_0,B_1<2$ at the eight mixed multiplier choices. For each $x_j$ the rate before the mesh has slope bounded by $4e$ since (21) and the variational functions are 1-Lipschitz in each corresponding price and $\mathbb E[a\mathbf1_{q=0}]\le1$. For (19) allow $e2^{-41}$ or replace $D$ by its cap endpoint within $2^{-41}$. In the latter region the quartet fraction is constant, so (21) and $-ieD$ together change by at most $2e2^{-41}$. All fit the displayed allowances.

Fix the empirical law, $i$ and all discrete choices including $\lambda,\lambda_j$. The function $NA_i$ is separately convex in $e,D,x_2,x_3$ on each interval below. Its first term is a convex perspective with separately affine arguments $N'$ and $e(1-x_3)$, and the quartet fraction is affine there. The outer increasing perspective $N\Phi_\lambda(A_i)$ preserves separate convexity. The remaining terms are separately affine. Take both endpoints of the band of $e$ and interval of $D$, using $(\lambda_j,x_j)$ among $(0,a_j),(\beta_j,0),(\beta_j,a_j)$ in mixed bands. These bounds need no feasibility at extrapolated vertices. At zero use the continuous limit with $p=1$ in A, giving at most
$\phi(\phi(\phi(c)))+2^{-25}=\log(17/16)+2^{-25}<C_*$.

## 3.8. Five trials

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

In both mixed bands use trials 0, 1, 2, 3 on $[0,.105],[.105,.125],[.125,.16],[.16,.24]$ respectively for both choices of $i$. Either interval works at ties. The quartet fraction reaches its plateau at $.16$. Use trial 3 in H on $[0,.5]$. At either cap use trial 4 instead, just at $D=.24$ or $.5$ respectively.
~~~
trial j lambda b0 b1 b2 g0 g1 g2
0 0 0.4956264 -2.4215763 0.0105263 0.0082814 0.1377909 0.1244500 -0.0539959
1 0 0.4279751 -2.4786013 0.0142939 0.0097185 0.2035815 0.2175612 -0.0202935
2 0 0.3811968 -2.5081997 0.0212036 0.0069921 0.1851784 0.1648346 -0.0847314
3 1 0.0954304 -2.8198239 0.0216656 0.0096327 0.4068827 0.3135463 -0.0486437
4 1 0.0000000 -2.7981696 0.0653446 0.0056269 0.3920934 0.2177967 -0.0045504
~~~
For each of $.061$ in A and $.061,.0738$ in B there are $(4\cdot2+1)\cdot2\cdot3^2\cdot4=648$ tests. In H there are $(2+1)\cdot4=12$ at each of $.0738,.195$. All 1,968 comparisons have slack above $.000007$, covering $2^{-38}+10^{-10}$. All trial probabilities lie in $(.48,.90)$. Use §8's interval arithmetic, evaluating $\mathcal L_s(X,Y)$ for $s>0$ by $Y+s\log(1+2^{(X-Y)/s})$. The absolute exponent is below 35. The following enclosures finish the proof of (8).

## 3.9. Evaluated intervals for (26)

Separate the left side of (26) into $L-C_u$, writing $L$ for the sum through the term divided by $e$ and $C_u=-(b+Z_u)/2$. At fixed trial, $D$, band, $(\lambda_2,x_2)$ and $\lambda_3$, $C_u$ is independent of $e,x_3,i$. Indeed it depends on those parameters only through $P_F,v_0,v_1$, which are fixed here. Conversely $L$ does not depend on $u$. This permits an interval for **each** scalar slack using one row per group.

**Arithmetic.** All following intervals enclose evaluations at the exact inputs, with no feedback of printed rounding into the calculation. Use the outward operations in §8. For an integer in the next table the unit is $10^{-10}$ and the endpoints are that integer and its successor in these units. The two digits after the band indicate whether $\lambda_2,\lambda_3$ respectively equal their positive values. Use (22) at a flagged origin and three flagged partners to get $B_0$, and $B_1=c+3F$. In H set both unused terms to zero.

~~~
Band C2 U3 F PF B0 B1
A00 5849625007 5849625007 3219280948 1699250014 7992816215 15507467853
A01 5849625007 5792825930 3199137260 1688062548 7951118344 15447036787
A10 5725380199 5849625007 3219280948 1685779401 7992816215 15507467853
A11 5725380199 5792825930 3199137260 1674759103 7951118344 15447036787
B00 5849625007 5849625007 3293866694 1740734135 8147450425 15731225092
B01 5849625007 5792825930 3272876260 1729049764 8103894023 15668253789
B10 5725380199 5849625007 3293866694 1726635615 8147450425 15731225092
B11 5725380199 5792825930 3272876260 1715129376 8103894023 15668253789
H00 5849625007 5849625007 5849625007 3219280948 0 0
~~~

**Row order.** The first digit of a key selects one line below, then digit 0 or 1 specifies its left or right $D$ endpoint. Use only digit 0 on a singleton.
~~~
k Band Dlo Dhi Trial
0 AB 0 .105 0
1 AB .105 .125 1
2 AB .125 .16 2
3 AB .16 .24 3
4 AB .24 .24 4
5 H 0 .5 3
6 H .5 .5 4
~~~
The letter gives the band. The next digit 0, 1 or 2 selects $(0,a_2),(\beta_2,0),(\beta_2,a_2)$ for $(\lambda_2,x_2)$. The final digit selects $0,\beta_3$ for $\lambda_3$. In H both digits are 0 and all four parameters vanish.

Within the row, the entries before the bar after $R$ are $X_l$ in lexicographic order of $(e,x_3,i)$ with $i$ varying fastest. Use $e$ from $\{.061\},\{.061,.0738\},\{.0738,.195\}$ in A, B, H respectively. In mixed bands use $x_3=a_3$ if $\lambda_3=0$ and $x_3=0,a_3$ otherwise, with $i=0,1$. In H use $x_3=i=0$. After the bar the four entries $Y_u$ follow symbol order $0,1,2,3$.

**Decoding.** Put $q=10^7$. The printed integers give
$$
 qL_l\in[R-X_l-1,R-X_l],\qquad q C_u\in[R+Y_u,R+Y_u+1].
$$
Consequently the 1,968 individual slack intervals are
$$
           C_u-L_l\in[(X_l+Y_u)/q,(X_l+Y_u+2)/q].
$$
Each row has $\min_l X_l=0$. The minima of $Y_u$ by first digit are $72,74,72,198,2685,30536,214537$. Thus **every slack is at least $.0000072$**.

**Reproduction.** At each key compute $p,\kappa$ by the band and $D$, then compute $C_2,U_3,F,P_F,B_0,B_1$ as above. For the four symbols form $v_0,v_1,b,\gamma,T_{u0},T_{u1},t_u,Z_u,C_u$ once in this order. For each triple giving a column $l$ form $N,N',t,A_i$ by §§3.5–3.7 and compute
$$
 L_l=1.5+p-iD+\lambda_2x_2+\lambda_3x_3+\lambda(D-1.5)
          +[N\Phi_\lambda(A_i)+2^{-25}-C_*]/e .
$$
With interval ends denoted by superscripts $-,+$, take
$$
 R=\max_l\lceil qL_l^+\rceil,\qquad X_l=R-\lceil qL_l^+\rceil,\qquad
 Y_u=\lfloor q C_u^-\rfloor-R .
$$
For both other ends check $qL_l^-\ge R-X_l-1$ and $q C_u^+\le R+Y_u+1$. The 111 rows enclose 492 values of $L$ and 444 values of $C$. Across this calculation $.4866503<t_u<.8974625$, and the maximum absolute exponent in the positive-parameter log sums is below $34.426879$.

**A tight entry.** Key 21B21 uses $D=.16$, trial 2, $\kappa=.4032$, and both positive multipliers. In its third column $e=.061$, $x_3=.141$, $i=0$. Take symbol 3. Here $N=.817$, $N'=.7186192$. The following intervals use integer lower endpoints in units of $10^{-12}$ and have width one unit. The input of $\Phi_{\lambda_2}$ in $A_i$ is written $G'=F+(U_3-F)t$.
~~~
Quantity Lower Quantity Lower
G' 345662148043 Ai 184134610436
v0 315200224676 v1 171512937684
b -2535724244002 gamma -49837603270
T30 1725284137777 T31 1558097168913
t3 890768787971 L 1811483900064
C3 1811491206959 Slack 7306895
~~~
Thus $R=18114840$, $X_l=0$, $Y_3=72$, enclosing this slack between $.0000072$ and $.0000074$. The narrower slack above is from the full-precision calculation.

~~~
Key R x-values | y-values
00A00 15485504 0 0 | 11373 39489 133207 13879
00A01 15504243 0 0 1410 1410 | 74 28181 122404 72
00A10 15381520 0 0 | 29392 46334 167883 18753
00A11 15400246 287 287 0 0 | 17517 34370 156586 3952
00A20 15520936 0 0 | 38079 72473 151498 42326
00A21 15539662 287 287 0 0 | 26675 61061 140583 28569
00B00 15458793 0 0 37171 37171 | 10274 38346 130326 21546
00B01 15472767 1308 1308 0 0 21008 21008 19910 19910 | 4168 32265 124713 13056
00B10 15350414 0 0 16392 16392 | 34881 52074 171283 34543
00B11 15366466 3592 3592 602 602 2804 2804 0 0 | 26079 43213 163060 22926
00B20 15489830 0 0 16392 16392 | 41827 76172 153489 54280
00B21 15505882 3592 3592 602 602 2804 2804 0 0 | 33514 67885 145662 43738
01A00 16170877 0 12273 | 11724 122069 16557 14787
01A01 16190093 0 14801 1516 16667 | 2012 112746 6942 5055
01A10 16074243 0 12591 | 12488 110290 35874 24184
01A11 16093247 186 15306 0 15464 | 2423 100523 25987 13681
01A20 16213659 0 12591 | 9736 124107 9637 9710
01A21 16232663 186 15306 0 15464 | 74 114825 74 75
01B00 16142742 0 1812 36981 37603 | 4423 113242 8945 7121
01B01 16157103 1206 5662 0 4800 20673 23859 19723 23345 | 74 109336 4676 2945
01B10 16042065 0 2146 16211 17170 | 11333 107952 34110 24206
01B11 16058584 3675 8465 781 5909 2668 6191 0 3954 | 4232 101197 27173 16845
01B20 16181481 0 2146 16211 17170 | 7094 119975 6674 6540
01B21 16198000 3675 8465 781 5909 2668 6191 0 3954 | 411 113724 74 74
10A00 17126735 0 10213 | 11454 35543 32994 17637
10A01 17145988 0 12743 1719 14829 | 1509 25892 23645 8238
10A10 17029918 0 10547 | 10168 19183 50403 9396
10A11 17048771 0 13078 12 13450 | 74 9400 40959 77
10A20 17169334 0 10547 | 9832 38256 27218 16612
10A21 17188187 0 13078 12 13450 | 151 28841 18125 7382
10B00 17099434 311 0 39640 38084 | 4216 27205 23553 8326
10B01 17113308 1004 3342 0 2697 22785 23792 22040 23505 | 74 23374 20030 4775
10B10 16998251 0 40 18522 17319 | 9340 17197 47170 5664
10B11 17013817 2698 5385 0 3042 3966 5328 1500 3312 | 2929 11114 41436 76
10B20 17137667 0 40 18522 17319 | 7471 34899 22684 12534
10B21 17153233 2698 5385 0 3042 3966 5328 1500 3312 | 1492 29202 17316 7046
11A00 17243825 0 11624 | 20031 60357 21078 19784
11A01 17263170 0 14638 1741 16815 | 10356 50922 11946 10264
11A10 17148410 0 12015 | 16571 43110 36277 23497
11A11 17167336 0 15030 32 15492 | 6776 33586 27075 14191
11A20 17287826 0 12015 | 13040 56680 10630 9414
11A21 17306752 0 15030 32 15492 | 3641 47494 1766 77
11B00 17216853 911 0 40197 37657 | 11124 50543 10167 10235
11B01 17230200 983 3226 0 2671 22712 23225 21997 23056 | 7886 47563 7492 7189
11B10 17117040 501 0 18981 16853 | 14068 39592 31577 19135
11B11 17132160 2678 5331 0 3075 3897 4825 1459 2923 | 8491 34303 26618 14089
11B20 17256456 501 0 18981 16853 | 9071 51900 4682 5146
11B21 17271576 2678 5331 0 3075 3897 4825 1459 2923 | 3907 46967 74 77
20A00 17896148 0 9770 | 18433 21077 18662 199090
20A01 17915521 0 12787 1894 15131 | 9166 12054 9172 187429
20A10 17800597 0 10175 | 9661 9619 24630 268013
20A11 17819550 0 13192 181 13817 | 74 74 14948 255109
20A20 17940013 0 10175 | 13612 17064 10121 171223
20A21 17958966 0 13192 181 13817 | 4562 8249 863 159837
20B00 17871477 2821 0 43864 39360 | 5050 6484 6278 192992
20B01 17882783 832 1169 0 779 24292 22841 23732 22844 | 4555 6378 5474 190698
20B10 17771506 2396 0 22606 18528 | 3450 2963 18947 272523
20B11 17784602 2531 3292 0 1198 5453 4431 3166 2698 | 388 73 15709 266692
20B20 17910922 2396 0 22606 18528 | 5427 7713 2873 170144
20B21 17924018 2531 3292 0 1198 5453 4431 3166 2698 | 2918 5580 74 165882
21A00 18084772 0 11268 | 56896 61377 28153 44587
21A01 18104307 0 15134 1933 17644 | 48297 53339 19156 35190
21A10 17991679 0 11772 | 42633 47242 28797 136114
21A11 18010761 0 15639 218 16426 | 33752 38707 19647 125452
21A20 18131095 0 11772 | 43268 48367 11562 11346
21A21 18150177 0 15639 218 16426 | 34900 40537 2818 2167
21B00 18061672 4865 0 45826 38468 | 38886 40986 11784 27969
21B01 18071314 1046 227 252 0 24407 20963 23903 21181 | 40912 43731 13321 29852
21B10 17964172 4336 0 24467 17636 | 31764 34797 19095 130306
21B11 17975424 2495 2206 0 270 5324 2411 3089 885 | 31408 34932 18384 128770
21B20 18103588 4336 0 24467 17636 | 30511 33319 365 72
21B21 18114840 2495 2206 0 270 5324 2411 3089 885 | 30685 34184 74 72
30A00 21995218 7935 0 | 48030 80957 45632 44585
30A01 22011087 4045 0 7195 3876 | 43071 75727 41059 33716
30A10 21900431 7300 0 | 34671 44770 47620 29002
30A11 21915839 3409 0 4817 2123 | 29388 39134 42800 17429
30A20 22039847 7300 0 | 35733 71609 31445 20241
30A21 22055255 3409 0 4817 2123 | 31091 66695 27180 9818
30B00 21987083 24639 0 79581 51804 | 15596 49483 11794 33917
30B01 21996619 20558 0 20972 1128 57686 33824 58418 35463 | 17504 51128 14094 29718
30B10 21888320 23972 0 57858 30745 | 9119 20487 20373 26592
30B11 21898093 20501 611 19188 0 36877 13683 35848 13547 | 9973 20990 21700 20956
30B20 22027736 23972 0 57858 30745 | 7823 44663 2162 13620
30B21 22037509 20501 611 19188 0 36877 13683 35848 13547 | 9338 45914 4060 9163
31A00 22063628 0 792066 | 118510 172963 99199 48898
31A01 22083386 0 795955 3150 799831 | 110271 164517 91255 34924
31A10 21969476 0 792701 | 108704 145017 104098 92450
31A11 21988774 0 796591 1407 798714 | 100183 136226 95952 78155
31A20 22108892 0 792701 | 101086 157131 80447 13783
31A21 22128190 0 796591 1407 798714 | 93144 148978 72795 198
31B00 22038788 0 775361 54941 827165 | 100543 155715 80158 52065
31B01 22052406 0 779443 415 780571 37129 813267 37860 814906 | 98997 153975 78911 44587
31B10 21940692 0 776028 33885 806772 | 97424 134696 91450 102437
31B11 21955250 1314 781423 0 780812 17690 794496 16661 794360 | 94166 131175 88574 93213
31B20 22080108 0 776028 33885 806772 | 87679 144456 65988 21167
31B21 22094666 1314 781423 0 780812 17690 794496 16661 794360 | 85018 141596 63619 12671
40A00 23299817 0 783219 | 65223 36619 85727 1049325
40A01 23319678 0 787118 3711 791624 | 55501 28250 76707 1045874
40A10 23205176 0 783913 | 21186 27657 25236 1407046
40A11 23224575 0 787815 1956 790553 | 11425 19432 16054 1405079
40A20 23344592 0 783913 | 50889 19488 74484 990429
40A21 23363991 0 787815 1956 790553 | 41453 11357 65752 987010
40B00 23276417 0 766251 61387 824204 | 50963 17256 68896 1011187
40B01 23290107 0 770348 972 772101 43477 810208 44777 812502 | 47891 15635 66543 1014940
40B10 23177803 0 766982 40227 803770 | 12772 13474 14702 1369191
40B11 23191886 769 771848 0 771848 23392 790854 22919 791359 | 8776 11116 11299 1373574
40B20 23317219 0 766982 40227 803770 | 41262 4938 62279 957888
40B21 23331302 769 771848 0 771848 23392 790854 22919 791359 | 37609 2685 59348 960786
50H00 19562449 0 6879386 | 200193 30536 245259 588205
51H00 20039601 0 6879386 | 278015 269448 263313 991439
60H00 21075967 0 6944894 | 493737 214537 436491 490300
~~~
