# 3 continued. Counting the raw list

Use normalized counts per $h$ outside single groups, with $e=\ell/h$ in limits. All polynomial and slot factors at bounded depth cost $o(1)$ in rates. We may take subsequential limits of all frequencies after fixing the grid indices since alphabets are fixed and the positive grid of $e$ is finite. This also makes the estimates uniform. Fixed mesh errors will be recorded separately.

## 3.5. Widths and entropy

Write $I_0(x)=1-H(x)$, $\phi(t)=\log((1+2^t)/2)$,
$$
 \Phi_b(t)=(1+b)\phi(t/(1+b))
    =\max_{0\le x\le1}\{tx-(1+b)I_0(x)\}.
$$
The optimizer and derivative are $1/(1+2^{-t/(1+b)})$. Thus $\Phi_b$ is increasing convex and 1-Lipschitz, nonincreasing in $b\ge0$.

Now $d$ is normalized, $D=d/e$ and $N=1-3e$ is the pool length. Its entering flag fraction is $\beta$. Put $\kappa=\min(2.53D,.4048)$ in mixed bands and zero in H, so $k/h\to e\kappa$ with $k$ the integer quartet count. In the first-pivot empirical law write $Z=(W,\Omega)$ and $q=P+W$. Both $A,q$ are balanced and $P\ge A$. Define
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
      +N\Phi_\lambda(A_i)+2^{25}/Q_0+e2^{-38}+o(1).
 \end{aligned}                                                                \tag{25}
$$

The mesh allowance in units $1/Q_0$ includes $53$ twice for (20), $4\cdot53$ twice for the corresponding cap substitutions and 100 for windows and rotations. The latter use (18), one source rotation, one balanced group window and one unused-pool minimum and rotation. All their errors concern total counts, with coefficients below three by $B_0,B_1<2$ at the eight mixed multiplier choices. For either $x_j$ the rate has absolute slope at most $4e$. Indeed (21) contributes at most $e$ since $x\le1$, the unused pool at most $e(U_3-F)$ by the 1-Lipschitz bounds, and the explicit width term at most $e$. For (19) allow $e2^{-41}$ or replace $D$ by its cap endpoint within $2^{-41}$. Near either cap the quartet fraction is constant, so (21), the unused pool and $-ieD$ together change by at most $3e2^{-41}$. All fit the displayed allowances.

Fix the empirical law, $i$ and all discrete choices including $\lambda,\lambda_j$. The function $NA_i$ is separately convex in $e,D,x_2,x_3$ on each interval below. Its first term is a convex perspective with separately affine arguments $N'$ and $e(1-D-\kappa-x_2-x_3)$, and the quartet fraction is affine there. The outer increasing perspective $N\Phi_\lambda(A_i)$ preserves separate convexity. The remaining terms are separately affine. Take both endpoints of the band of $e$ and interval of $D$, using $(\lambda_j,x_j)$ among $(0,a_j),(\beta_j,0),(\beta_j,a_j)$ in mixed bands. These bounds need no feasibility at extrapolated vertices. At zero use the continuous limit with $p=1$ in A, giving at most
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

In both mixed bands use trials 0, 1, 2, 3 on $[0,.102],[.102,.124],[.124,.16],[.16,.24]$ respectively for both choices of $i$. Either interval works at ties. The quartet fraction reaches its plateau at $.16$. Use trial 3 in H on $[0,.5]$. At either cap use trial 4 instead, just at $D=.24$ or $.5$ respectively.
~~~
trial j lambda b0 b1 b2 g0 g1 g2
0 0 0.52015142 -2.40007452 0.01119733 0.00756527 0.10285578 0.13413362 -0.06031496
1 0 0.46951679 -2.44429239 0.01719468 0.00914013 0.11475539 0.25243090 -0.03022666
2 0 0.44287176 -2.46388442 0.02181520 0.00566346 0.11972470 0.18534691 -0.09327401
3 1 0.08837988 -2.80089201 0.03164133 0.00767042 0.31527443 0.33383101 -0.04971905
4 1 0.00000000 -2.81378906 0.07225372 0.00675655 0.36859785 0.22809130 -0.00871893
~~~
For each of $.0602$ in A and $.0602,.0738$ in B there are $(4\cdot2+1)\cdot2\cdot3^2\cdot4=648$ tests. In H there are $(2+1)\cdot4=12$ at each of $.0738,.195$. All 1,968 comparisons have slack above $.000024$, covering $2^{-38}+10^{-10}$. All trial probabilities lie in $(.47,.90)$. Use §8's interval arithmetic, evaluating $\mathcal L_s(X,Y)$ for $s>0$ by $Y+s\log(1+2^{(X-Y)/s})$. The absolute exponent is below 38. The enclosures below finish the proof of (8).

## 3.9. Evaluated intervals for (26)

Separate the left side of (26) into $L-C_u$, writing $L$ for the sum through the term divided by $e$ and $C_u=-(b+Z_u)/2$. At fixed trial, $D$, band, $(\lambda_2,x_2)$ and $\lambda_3$, $C_u$ is independent of $e,x_3,i$. Indeed it depends on those parameters only through $P_F,v_0,v_1$, which are fixed here. Conversely $L$ does not depend on $u$. This permits an interval for **each** scalar slack using one row per group.

**Arithmetic.** All following intervals enclose evaluations at the exact inputs, with no feedback of printed rounding into the calculation. Use the outward operations in §8. For an integer in the next table the unit is $10^{-10}$ and the endpoints are that integer and its successor in these units. The two digits after the band indicate whether $\lambda_2,\lambda_3$ respectively equal their positive values. Use (22) at a flagged origin and three flagged partners to get $B_0$, and $B_1=c+3F$. In H set both unused terms to zero.

~~~
Band C2 U3 F PF PC B0 B1
A00 5849625007 5849625007 3219280948 1699250014 3219280948 7992816215 15507467853
A01 5849625007 5794254997 3199642858 1688343264 3186084450 7952164607 15448553583
A10 5720384889 5849625007 3219280948 1685241729 3173585412 7992816215 15507467853
A11 5720384889 5794254997 3199642858 1674504475 3141235306 7952164607 15448553583
B00 5849625007 5849625007 3295366017 1741569025 3219280948 8150562752 15735723060
B01 5849625007 5794254997 3274885736 1730168017 3186084450 8108062511 15674282216
B10 5720384889 5849625007 3295366017 1726894470 3173585412 8150562752 15735723060
B11 5720384889 5794254997 3274885736 1715674303 3141235306 8108062511 15674282216
H00 5849625007 5849625007 5849625007 3219280948 3219280948 0 0
~~~

**Row order.** The first digit of a key selects one line below, then digit 0 or 1 specifies its left or right $D$ endpoint. Use only digit 0 on a singleton.
~~~
k Band Dlo Dhi Trial
0 AB 0 .102 0
1 AB .102 .124 1
2 AB .124 .16 2
3 AB .16 .24 3
4 AB .24 .24 4
5 H 0 .5 3
6 H .5 .5 4
~~~
The letter gives the band. The next digit 0, 1 or 2 selects $(0,a_2),(\beta_2,0),(\beta_2,a_2)$ for $(\lambda_2,x_2)$. The final digit selects $0,\beta_3$ for $\lambda_3$. In H both digits are 0 and all four parameters vanish.

Within the row, the entries before the bar after $R$ are $X_l$ in lexicographic order of $(e,x_3,i)$ with $i$ varying fastest. Use $e$ from $\{.0602\},\{.0602,.0738\},\{.0738,.195\}$ in A, B, H respectively. In mixed bands use $x_3=a_3$ if $\lambda_3=0$ and $x_3=0,a_3$ otherwise, with $i=0,1$. In H use $x_3=i=0$. After the bar the four entries $Y_u$ follow symbol order $0,1,2,3$.

**Decoding.** Put $q=10^7$. The printed integers give
$$
 qL_l\in[R-X_l-1,R-X_l],\qquad q C_u\in[R+Y_u,R+Y_u+1].
$$
Consequently the 1,968 individual slack intervals are
$$
           C_u-L_l\in[(X_l+Y_u)/q,(X_l+Y_u+2)/q].
$$
Each row has $\min_l X_l=0$. The minima of $Y_u$ by first digit are $248,249,249,249,249,249,85524$. Thus **every slack is at least $.0000248$**.

**Reproduction.** At each key compute $p,\kappa$ by the band and $D$, then compute $C_2,U_3,F,P_F,P_C,B_0,B_1$ as above. For the four symbols form $v_0,v_1,b,\gamma,T_{u0},T_{u1},t_u,Z_u,C_u$ once in this order. For each triple giving a column $l$ form $N,N',t,A_i$ by §§3.5–3.7 and compute
$$
 L_l=1.5+p-iD+\lambda_2x_2+\lambda_3x_3+\lambda(D-1.5)
          +[N\Phi_\lambda(A_i)+2^{-25}-C_*]/e .
$$
With interval ends denoted by superscripts $-,+$, take
$$
 R=\max_l\lceil qL_l^+\rceil,\qquad X_l=R-\lceil qL_l^+\rceil,\qquad
 Y_u=\lfloor q C_u^-\rfloor-R .
$$
For both other ends check $qL_l^-\ge R-X_l-1$ and $q C_u^+\le R+Y_u+1$. The 111 rows enclose 492 values of $L$ and 444 values of $C$. Across this calculation $.4796654<t_u<.8968996$, and the maximum absolute exponent in the positive-parameter log sums is below $37.954017$.

**A tight entry.** Key 21B21 uses $D=.16$, trial 2, $\kappa=.4048$, and both positive multipliers. In its second column $e=.0602$, $x_3=0$, $i=1$. Take symbol 3. Here $N=.8194$, $N'=.72192416$. The following intervals use integer lower endpoints in units of $10^{-12}$ and have width one unit. The input of $\Phi_{\lambda_2}$ in $A_i$ is written $G'=F+(U_3-F)t$.
~~~
Quantity Lower Quantity Lower
G' 334929813399 Ai 201367382653
v0 405477008903 v1 171567430389
b -2472709491622 gamma 22582659977
T30 1885450209535 T31 1622460430480
t3 893231758790 L 1681809675764
C3 1681834648363 Slack 24972598
~~~
Thus $R=16818097$, $X_l=0$, $Y_3=249$, enclosing this slack between $.0000249$ and $.0000251$. The narrower slack above is from the full-precision calculation.

~~~
Key R x-values | y-values
00A00 15049813 0 0 | 12601 28301 94756 13471
00A01 15070358 0 0 4119 4119 | 249 16264 82537 249
00A10 15002061 0 0 | 30906 41953 120206 26949
00A11 15021451 0 0 2427 2427 | 18316 29487 107975 13102
00A20 15091854 0 0 | 35286 58243 108152 39271
00A21 15112059 0 0 2365 2365 | 23119 46394 96119 26403
00B00 15028803 0 0 40611 40611 | 6305 21266 87189 10155
00B01 15043171 0 0 1351 1351 22283 22283 23836 23836 | 564 15895 81564 3818
00B10 14974708 0 0 17224 17224 | 31608 42059 119588 31743
00B11 14988971 938 938 608 608 136 136 0 0 | 24567 35197 112891 23722
00B20 15066100 0 0 17325 17325 | 34206 56396 105820 40473
00B21 15081124 898 898 509 509 211 211 0 0 | 27641 50204 99373 33482
01A00 15466244 0 9776 | 18088 86564 26551 23880
01A01 15490890 0 12158 3885 16372 | 6982 76620 14601 13655
01A10 15430338 0 9888 | 13539 76307 31043 23241
01A11 15453687 0 12273 2231 14829 | 2291 66021 19187 12679
01A20 15520250 0 10077 | 13367 87292 15162 18201
01A21 15544408 0 12460 2166 14950 | 2432 77497 3414 8198
01B00 15451568 629 0 41536 40014 | 4648 71544 12141 4723
01B01 15469364 0 1866 1130 3320 22624 23510 23902 25206 | 819 68938 7452 2055
01B10 15409526 497 0 18001 16554 | 6912 68299 23387 12492
01B11 15427112 851 2852 336 2656 364 1331 0 1378 | 1845 64250 17696 8389
01B20 15500844 311 0 17889 16682 | 5166 77523 5995 3956
01B21 15519401 841 3026 265 2768 445 1648 0 1614 | 249 73803 249 248
10A00 16182454 0 8378 | 17167 23065 35226 21383
10A01 16207133 0 10762 4026 15128 | 5905 12799 23773 11140
10A10 16146500 0 8494 | 11632 10768 38317 12100
10A11 16169881 0 10881 2370 13586 | 249 249 26925 1908
10A20 16236332 0 8690 | 12768 24125 25749 19038
10A21 16260522 0 11074 2304 13713 | 1704 13988 14512 8728
10B00 16169611 2072 0 44797 41802 | 2891 8246 17948 4403
10B01 16185989 0 425 1270 2030 24417 23828 25837 25680 | 249 6608 15150 2775
10B10 16127507 1935 0 21225 18308 | 4147 2763 27824 2443
10B11 16143205 377 942 0 895 1652 1147 1428 1348 | 761 249 24463 249
10B20 16218739 1743 0 21108 18439 | 3556 14371 13611 6816
10B21 16235486 439 1193 0 1083 1806 1545 1499 1664 | 249 11998 10165 4261
11A00 16261169 0 9855 | 27469 44614 32250 30898
11A01 16286727 0 12751 3970 17135 | 16401 34569 20839 20165
11A10 16227761 0 9986 | 17623 28506 31159 23881
11A11 16251991 0 12886 2323 15617 | 6474 18282 19843 13509
11A20 16317621 0 10224 | 17050 38651 17350 18012
11A21 16342659 0 13121 2257 15785 | 6179 28728 6160 7188
11B00 16250342 2860 0 45635 41553 | 10852 27427 12713 10718
11B01 16266802 0 173 1219 1799 24480 23321 25833 25200 | 9202 26806 10754 9395
11B10 16210840 2705 0 22046 18046 | 7752 18095 18359 11035
11B11 16226649 420 753 0 733 1755 685 1476 923 | 5338 16612 15812 9397
11B20 16302056 2472 0 21879 18180 | 5503 26534 2954 2625
11B21 16318956 483 1046 0 963 1904 1131 1541 1285 | 3084 25069 249 249
20A00 16632409 0 8907 | 25623 27472 28299 161490
20A01 16657986 0 11804 4048 16273 | 15059 17805 16504 147537
20A10 16598976 0 9040 | 13892 14763 22899 186480
20A11 16623224 0 11941 2399 14756 | 3028 4635 11029 172434
20A20 16688792 0 9283 | 17205 21008 14795 129158
20A21 16713848 0 12181 2333 14928 | 6793 11482 3190 115526
20B00 16622777 3838 0 47622 42539 | 6337 5158 10344 132625
20B01 16639077 803 0 2100 1710 26278 24118 27710 26084 | 5662 5537 8342 129359
20B10 16583242 3680 0 24012 19012 | 1908 449 11970 169384
20B11 16598311 642 0 297 64 2954 884 2751 1208 | 818 249 9781 165898
20B20 16674410 3443 0 23842 19149 | 3299 4054 2165 105136
20B21 16690278 408 1 0 1 2806 1039 2520 1279 | 2667 4465 249 102076
21A00 16751655 0 10783 | 55585 60393 40197 79412
21A01 16778665 0 14517 3953 19014 | 45568 51475 28660 65612
21A10 16722378 0 10933 | 36171 41215 27364 110276
21A11 16748014 0 14674 2321 17530 | 25885 31892 15781 96672
21A20 16812242 0 11247 | 37940 44393 18058 39347
21A21 16838682 0 14982 2252 17769 | 28070 35601 6714 25843
21B00 16745879 5689 0 49540 42033 | 31519 32078 17825 37156
21B01 16762720 1776 0 2984 1741 27342 23602 28659 25608 | 32280 34097 16970 34941
21B10 16710599 5507 0 25911 18481 | 19341 20920 11935 80391
21B11 16726157 1589 0 1170 108 3991 339 3693 720 | 19724 22422 10930 78251
21B20 16801742 5200 0 25657 18624 | 19272 21508 1011 2279
21B21 16818097 1286 0 803 42 3762 500 3378 794 | 20076 23548 249 249
30A00 21595396 11400 0 | 55551 84705 50957 53766
30A01 21619016 7654 0 13001 6066 | 49104 79880 43993 45859
30A10 21565535 11201 0 | 28822 47480 31031 23974
30A11 21587753 7447 0 11135 4398 | 22162 42290 23991 16793
30A20 21654189 10788 0 | 42066 76760 34643 35580
30A21 21677226 7039 0 10652 4321 | 35794 72010 27876 27405
30B00 21605023 28585 0 90548 59556 | 19819 48824 13469 20239
30B01 21622119 24648 0 27242 3302 68074 40827 70793 44459 | 20192 50812 13345 18873
30B10 21569213 28345 0 66547 35657 | 249 19104 550 951
30B11 21585005 24399 0 25342 1639 44352 17222 45433 19201 | 309 20630 249 249
30B20 21659464 27939 0 66203 35837 | 10846 45270 1749 5079
30B21 21676064 23999 0 24870 1567 44036 17422 45022 19306 | 11305 47246 1733 3383
31A00 21592915 0 789015 | 159161 202611 145310 135936
31A01 21621094 0 792754 5262 798735 | 149290 194339 134826 122488
31A10 21564205 0 789207 | 130815 165328 123506 124516
31A11 21590981 0 792956 3614 797278 | 120790 156825 112988 112609
31A20 21653316 0 789621 | 139931 187608 123727 104698
31A21 21680905 0 793363 3538 797609 | 130210 179380 113420 90957
31B00 21586931 0 771822 62014 831548 | 137979 180765 122625 111862
31B01 21608766 0 775754 2515 778975 43503 816774 46116 820299 | 134748 179123 118802 104760
31B10 21552310 0 772057 38263 807892 | 116777 151027 107792 111258
31B11 21572840 0 775997 872 777564 20037 793416 21024 795301 | 113292 149058 103833 105640
31B20 21643009 0 772462 38312 808464 | 123290 170195 105658 83872
31B21 21664339 0 776395 800 777891 20107 794002 20999 795792 | 120121 168511 101923 76416
40A00 22735751 0 781080 | 56822 48747 66867 1177102
40A01 22764061 0 784823 5760 791366 | 48001 39481 60655 1149563
40A10 22706907 0 781289 | 14776 21967 15196 1331925
40A11 22733808 0 785043 4103 789917 | 5575 12756 8265 1309695
40A20 22795734 0 781740 | 43108 30707 59504 1087395
40A21 22823450 0 785485 4025 790280 | 34362 21457 53352 1059654
40B00 22731171 0 763630 68528 829670 | 38671 23165 45944 1104617
40B01 22753110 0 767571 3010 771350 49927 814798 53041 818904 | 36497 20647 46407 1084299
40B10 22696386 0 763885 44666 805910 | 2907 2820 610 1268123
40B11 22717014 0 767835 1359 769951 26351 791340 27830 793796 | 249 249 249 1253019
40B20 22786802 0 764327 44717 806532 | 29688 9986 43345 1020029
40B21 22808233 0 768270 1285 770311 26425 791975 27806 794332 | 27497 7388 43775 999404
50H00 19673780 0 6883835 | 151237 658 174082 212563
51H00 20115679 0 6883835 | 242024 164560 238293 249
60H00 21075967 0 6944894 | 532982 269468 412239 85524
~~~
