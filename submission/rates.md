# 3 continued. Counting the raw list

Use normalized counts per $h$ outside single groups, with $e=\ell/h$ in limits. All polynomial and slot factors at bounded depth cost $o(1)$ in rates. We may take subsequential limits of all frequencies after fixing the grid indices since alphabets are fixed and the positive grid of $e$ is finite. This also makes the estimates uniform. Fixed mesh errors will be recorded separately.

## 3.5. Widths and entropy

Write $I_0(x)=1-H(x)$, $\phi(t)=\log((1+2^t)/2)$,
$$
 \Phi_b(t)=(1+b)\phi(t/(1+b))
    =\max_{0\le x\le1}\{tx-(1+b)I_0(x)\}.
$$
The optimizer and derivative are $1/(1+2^{-t/(1+b)})$. Thus $\Phi_b$ is increasing convex and 1-Lipschitz, nonincreasing in $b\ge0$.

Now $d$ is normalized, $D=d/e$ and $N=1-3e$ is the pool length. Its entering flag fraction is $\beta$. Put $\kappa=2.58D$ in A and zero in H, so $k/h\to e\kappa$ with $k$ the integer quartet count. In the first-pivot empirical law write $Z=(W,\Omega)$ and $q=P+W$. Both $A,q$ are balanced and $P\ge A$. Define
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

Set $E_0=H(P,W\mid A,U)$, $D_{\max}=.184$ in A and $.5$ in H. We have $0\le D\le D_{\max}$. If $D<D_{\max}-2^{-41}$ then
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

**Quartet charges and origin tests in $Q_p$.** In A, split the stage-2 nonzero tags $v=(v_I,Z,u)\ne(0,0,0)$ using the profile bit $\mathbf1_{(v_I,Z)=(0,0)}$ in (F).

*Case 1: $(v_I,Z)\ne(0,0)$.* After applying (F) on $G_f$ and dropping the width and multiplier restrictions with nonnegative tangent weights from (R), the free-row average depends only on the entering history and $r$. Summing over all $2^k$ values of $u$ gives $2^k$ times a nonnegative sum over $(v_I,Z)\ne(0,0)$ whose summand depends only on $\pi_1=(r,n_{\rm sel},n_{\rm nonorig},c_{\rm def},c_{\rm ret},c_{\rm sel},c_{\rm unsel})$ and entering-point constants. Apply (F1) to replace $N_{\pi_1}$ by $2P_{*,1}m_{\pi_1}$, averaging $H_o(v_I,Z)$ over independent fair bits for every $(v_I,Z)\ne(0,0)$, and then extend the nonnegative summand to $(v_I,Z)=(0,0)$. This gives $2^\ell$ times a uniform average over $(v_I,Z)$ with independent fair free rows, independent fair origin tests in $Q_p$, and independent fair chain bits $T_{2:m}$ (paying a factor two for $T_1=0$).

Condition on $v_I$ in this uniform average. Within a quartet suppress the index $i$. Directly check for the eight $x$ and eight $z$ of §3.2 that the triple of nonorigin tests runs through all binary triples, the origin is selected exactly at $000$ and $111$, and whenever a nonorigin is selected its test is one. Since flagged origins are tested in $Q_p$ separated by selection, a flagged origin costs $C_2=\Phi_{\lambda_2}(1)$ when selected and $P_F=\Phi_{\lambda_2}(F)$ otherwise; each flagged partner lies outside $Q_pQ_f$ and pays $F$ at a test zero, hence $p_F=\phi(F)$ on average. At fixed $z$ call the log charge $V(z)$. For origin flag $o$ and $a'$ flagged partners put $Y_z=2^{V(z)}$. Since $C_2\ge P_F$, the maximum log charge is $T=o C_2+a'F$, attained at $000$. The uniform average over the eight triples has logarithm $R$ with
$$
 2^R=2^{o P_F+a'p_F}
        +o(2^{C_2}-2^{P_F})(1+2^{a'F})/8 .                                  \tag{22}
$$
Indeed the second term corrects just the two triples where the origin is selected.

Define $B_0$ as $R$ at $o=1,a'=3$ and $B_1=C_2+3F$. For every flag word
$$
             R\le a'p_F+o(B_0-3p_F) .
$$
For $o=1$ divide (22) by $2^{a'p_F}$ and use $C_2\ge P_F$; with $b=2^F$, $(1+b^{a'})/((1+b)/2)^{a'}$ is nondecreasing in $a'$ by $(b-1)(b^{a'}-1)\ge0$. At all four multiplier choices in A, the band table of §3.9 directly gives $B_0>.789>4p_F$ (since $p_F=\phi(F)\le\phi(\phi(c))=\log(9/8)<.17$) and $C_2>.571>.322>F$. Hence both this bound and $T$ increase weakly with the number of flagged origins at fixed total flag count. The common shift makes at most a quarter of flags origins. Hence the respective sums in individual bits are at most $\beta k B_0,\beta k B_1$ up to mesh errors by the balanced window.

The product of $Y_z$ is constant at each type. Summing over the inherited input using (K), and bounding the maximum there by the sum of its two arguments, therefore costs at most
$$
              S(h)\big[2^{\sum R}+\operatorname{poly}(h)2^{\sum T-dh}\big].    \tag{23}
$$
The first term is the uniform sum over all displacement words, factoring over quartets. The second uses separate maxima and polynomially many types. No branch of the algorithm tests the type.

*Case 2: $(v_I,Z)=(0,0)$ and $u\ne0$.* Writing integer bit counts $\ell,d,m,k$ here, every tag $(0,0,u)$ with $u\ne0$ still has independent fair free rows under (F), giving the exact same free-row prices as Case 1. Since $(v_I,Z)=(0,0)$, all $a_{\rm def}$ deferred source flags, $a_{\rm ret}$ retained source flags, $o_0$ flagged origins (all selected), and $o_1$ flagged nonorigins pass their tests deterministically. In (20), each deterministic-zero set in $Q_p$ contributes full deficit $I_0(1)=1$, so Case 2 charges $(U_3-\lambda_2)a_{\rm def}+(1-\lambda_2)a_{\rm ret}+(1-\lambda_2)o_0+F o_1$ with $2^k-1<2^k$ tags. Compare this directly against Case 1's second term $2^{\ell-d}$ with actual charges $P_C a_{\rm def}+C_2 a_{\rm ret}+C_2 o_0+F o_1$ before bounding $\sum T\le\beta k B_1$: the $F o_1$ and free-row terms cancel identically. For any $b\ge0$ and $0\le g\le1$,
$$
 g-b-\Phi_b(g)=1-(1+b)\log(1+2^{-g/(1+b)})\le1-\log(3/2)=1-c,
$$
since $x\mapsto x\log(1+2^{-g/x})$ increases on $x>0$ and decreases in $g$. As $a_{\rm def}+a_{\rm ret}\le m$ and $o_0\le k$, the log ratio of Case 2 to Case 1's second term is at most
$$
 k-(\ell-d)+(1-c)m+(1-c)k=-cm+(1-c)k=k-c(\ell-d)\le0
$$
since $k\le2.58d\le.47472\ell<c(1-.184)\ell\le c(\ell-d)$ for every $D\le.184$. Thus Case 2 adds at most a factor two to (23), costing $o(1)$ in rate.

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

For (19) allow $e2^{-41}$ since all $\lambda\le1$. Within $2^{-41}$ of a cap use its endpoint with $\lambda=0$. To bound this change put $\rho=2.58$ in A and zero in H. The first term of $NA_i$ is
$$
 R(z,w)=z\Phi_{\lambda_2}(F+(U_3-F)w/z),\qquad
 z=N',\quad w=e(1-D-\kappa-x_2-x_3).
$$
Both partial derivatives have absolute value at most one since $0\le w\le z$, $0\le F\le U_3\le1$, and $\Phi_{\lambda_2}$ and its derivative lie in $[0,1]$ on this range. Thus its absolute $D$ slope is at most $e(4\rho+1+\rho)$. Add $2e\rho$ for quartets, $e(1+\rho)$ for (21) and $e$ for $-ieD$. The outer price is 1-Lipschitz in $NA_i$, so $e(3+8\rho)<32e$ bounds the total slope at $\lambda=0$. This fits $e2^{-36}$.

Fix the empirical law, $i$ and all discrete choices including $\lambda,\lambda_j$. We verify the two-slope envelope $B(e)=C_*+\widehat D e+\delta_2(e-e_1)_+$ of (8) with $e_1=.0612$, $e_2=.0724$ and $\delta_2=.037$ separately on each of the three linear intervals of $B$: $(0,e_1]$ and $[e_1,e_2]$ in A, and $[e_2,.195]$ in H. The function $NA_i$ is separately convex in $e,D,x_2,x_3$ on each interval below. Indeed $R$ is a convex perspective with separately affine arguments and $\kappa=\rho D$. The outer increasing perspective $N\Phi_\lambda(A_i)$ preserves separate convexity. Subtracting $B(e)$ leaves terms separately affine in $e,D,x_2,x_3$ on each of the three intervals. Take both endpoints of each $e$-interval and $D$-interval, using $(\lambda_j,x_j)$ among $(0,a_j),(\beta_j,0),(\beta_j,a_j)$ in A. These bounds need no feasibility at extrapolated vertices. At zero use the continuous limit with $p=1$ in A, giving at most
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
These statements include $\lambda=0$. Since $A$ is balanced, subtracting $e\mathbb E\mathcal D(A,U)+\delta_2(e-e_1)_+$ in (25) and dividing by $e$ requires only the four tests
$$
 1.5+p+\lambda(D-1.5)-iD+\lambda_2x_2+\lambda_3x_3+
 \frac{N\Phi_\lambda(A_i)+2^{-25}-C_*}{e}-\delta_2\frac{(e-e_1)_+}{e}+\frac{b+Z_u}{2}<0. \tag{26}
$$
The same selected window passes (H) for every table. The tolerance in (H) is affine after multiplying by $e$.

In A use trial 0 (table 0) on $[0,.107]$ and trial 1 (table 1) on $[.107,.184]$ for both choices of $i$ and both endpoints $e\in\{.0612,.0724\}$. Either works at the common endpoint. In H use trial 2 (table 2) on $[0,.5]$ at $e\in\{.0724,.195\}$. For the cap comparison use trial 3 (table 2) in both bands, just at $D=.184$ (with $e\in\{.0612,.0724\}$) or $D=.5$ (with $e\in\{.0724,.195\}$) respectively.
~~~
trial j lambda b0 b1 b2 g0 g1 g2
0 0 0.52571001 -2.40516557 0.02097501 0.00923884 0.10539070 0.13789197 -0.01593120
1 1 0.43246064 -2.44687907 0.01457021 0.02932569 0.12181244 0.19983393 -0.03090009
2 2 0.10302567 -2.80987624 0.02223545 0.00897053 0.18908068 0.19797020 -0.02762511
3 2 0.00000000 -2.85244096 0.05453717 0.00674271 0.34910392 0.24361077 -0.02086882
~~~
In A there are $5\cdot3^2\cdot2\cdot2\cdot4=720$ tests across $e\in\{.0612,.0724\}$. In H there are $(2+1)\cdot2\cdot4=24$ tests across $e\in\{.0724,.195\}$. All 744 slacks exceed $.0000148$, covering $2^{-36}+10^{-10}$. All trial probabilities lie in $(.479,.896)$. Use §8's interval arithmetic with $\mathcal L_s(X,Y)=Y+s\log(1+2^{(X-Y)/s})$ for $s>0$. The absolute exponent is below 33 (so $|x|\ln2/4<6<8$). The following enclosures finish the proof of (8).

## 3.9. Evaluated intervals for (26)

Write (26) as $L-C_u<0$, with $C_u=-(b+Z_u)/2$. At a given trial, $D$, band, $(\lambda_2,x_2)$ and $\lambda_3$, this charge depends only on $u$. The other term $L$ depends on $e,x_3,i$ but not $u$. Thus one row per group gives an interval for every slack.

Use §8's outward arithmetic on exact inputs, never feeding printed rounding back. The next table gives lower endpoints for intervals one unit wide at scale $10^{-10}$. The digits indicate whether $\lambda_2,\lambda_3$ take their positive values. Compute $B_0$ by (22) on four flags ($o=1,a'=3$) and $B_1=C_2+3F$, setting both unused values to zero in H.

~~~
Band C2 U3 F PF PC B0 B1
A00 5849625007 5849625007 3219280948 1699250014 3219280948 7992816215 15507467853
A01 5849625007 5792398195 3198985941 1687978534 3184972109 7950805215 15446582830
A10 5716858141 5849625007 3219280948 1684862296 3172345177 7940867663 15374700988
A11 5716858141 5792398195 3198985941 1673770713 3138934790 7898975013 15313815964
H00 5849625007 5849625007 5849625007 3219280948 3219280948 0 0
~~~

**Row order.** The first digit selects a line below. The second, 0 or 1, picks its left or right $D$ endpoint, using 0 on a singleton.
~~~
k Band Dlo Dhi Trial
0 A 0 .107 0
1 A .107 .184 1
2 A .184 .184 3
3 H 0 .5 2
4 H .5 .5 3
~~~
The letter gives the band. The next digit 0, 1 or 2 selects $(0,a_2),(\beta_2,0),(\beta_2,a_2)$ for $(\lambda_2,x_2)$. The final digit selects $0,\beta_3$ for $\lambda_3$. In H both digits are 0 and all four parameters vanish.

Between $R$ and the bar are $X_l$ in lexicographic order of $(e,x_3,i)$, last index fastest. In A use $e\in\{.0612,.0724\}$, $x_3=a_3$ for $\lambda_3=0$ and $x_3=0,a_3$ otherwise, with $i=0,1$. In H take $e\in\{.0724,.195\}$ and $x_3=i=0$. After the bar are $Y_u$ in symbol order $0,1,2,3$.

**Decoding.** Put $q=10^7$. The printed integers give
$$
 qL_l\in[R-X_l-1,R-X_l],\qquad q C_u\in[R+Y_u,R+Y_u+1].
$$
Thus all 744 individual slacks satisfy
$$
           C_u-L_l\in[(X_l+Y_u)/q,(X_l+Y_u+2)/q].
$$
Each row has $\min_l X_l=0$. The minima of $Y_u$ by first digit are $148, 148, 149, 149, 164$. Hence every slack is at least $.0000148$.

**Reproduction.** At each key use the band and $D$ to compute $p,\kappa$ and the seven prices of the first table, then $v_0,v_1,b,\gamma$. For each symbol form $T_{u0},T_{u1},t_u,Z_u,C_u$. For each column $l$ form $N,N',t,A_i$ and
$$
 L_l=1.5+p-iD+\lambda_2x_2+\lambda_3x_3+\lambda(D-1.5)
          +[N\Phi_\lambda(A_i)+2^{-25}-C_*]/e-\delta_2(e-e_1)_+/e .
$$
With interval ends denoted by superscripts $-,+$, take
$$
 R=\max_l\lceil qL_l^+\rceil,\qquad X_l=R-\lceil qL_l^+\rceil,\qquad
 Y_u=\lfloor q C_u^-\rfloor-R .
$$
Check the other two ends by $qL_l^-\ge R-X_l-1$ and $q C_u^+\le R+Y_u+1$. The 33 rows enclose 186 values of $L$ and 132 of $C$. We have $0.4794820<t_u<0.8951724$ and maximum absolute exponent below $32.562399$ in the positive-parameter log sums.

**Worked entry.** Key 01A21 uses $D=.107$, trial 0, $\kappa=0.27606$ and both positive multipliers. In its third column $e=.0612$, $x_3=.145$, $i=0$. Take symbol 3. Here $N=0.8164$, $N'=0.748820512$. For $G'=F+(U_3-F)t$ and the other entries, these intervals have the indicated lower endpoints and width one in units of $10^{-12}$.
~~~
Quantity Lower Quantity Lower
G' 327888054985 Ai 173876540077
v0 448445610459 v1 167377071317
b -2407914885205 gamma 107425961782
T30 2009361511344 T31 1704172011450
t3 894447119588 L 1550309907197
C3 1550324897897 Slack 14990700
~~~
Thus $R=15503100$, $X_l=0$, $Y_3=148$, enclosing this slack between $.0000148$ and $.0000150$.

~~~
Key R x-values | y-values
00A00 14954164 0 0 35036 35036 | 23477 22714 82973 398935
00A01 14976595 0 0 397 397 20078 20078 20652 20652 | 9586 9531 69719 387691
00A10 14916223 0 0 16105 16105 | 15695 14998 82883 428251
00A11 14938664 1378 1378 0 0 2771 2771 1567 1567 | 149 149 68146 416230
00A20 15027276 0 0 16207 16207 | 17267 18072 70783 361176
00A21 15050779 1454 1454 0 0 2963 2963 1665 1665 | 2155 3631 56301 348622
01A00 15406897 10648 0 45949 34509 | 31899 31501 35820 67422
01A01 15431205 8021 0 8156 503 28408 19516 28667 20229 | 22086 22103 25944 54587
01A10 15363812 0 1102 16364 16635 | 16435 17498 29494 114425
01A11 15390836 1598 5350 0 4111 3284 6128 1816 5103 | 2186 3728 15359 98774
01A20 15475018 0 1341 16434 17000 | 14058 13686 14106 17162
01A21 15503100 1679 5666 0 4346 3454 6588 1885 5462 | 149 149 149 148
10A00 16724038 13470 0 51461 37149 | 21114 56140 13826 208956
10A01 16748412 10841 0 11248 800 33881 22112 34414 23130 | 14885 37714 13094 120554
10A10 16679731 1681 0 20689 18123 | 12906 21291 25276 92049
10A11 16704871 1331 2302 0 1353 5623 5627 4426 4901 | 3889 149 21968 1176
10A20 16790505 1427 0 20506 18254 | 8866 32722 3423 91677
10A21 16816960 1412 2634 0 1603 5795 6108 4495 5279 | 149 11826 149 149
11A00 16982124 25037 0 63142 36219 | 73311 149681 14695 227192
11A01 17007825 20526 0 20715 863 43728 21168 43991 22262 | 70282 134071 16435 136879
11A10 16933205 4742 0 23879 17183 | 64195 114194 25956 127182
11A11 16958581 1513 1322 0 465 5973 3686 4551 3072 | 59484 97088 26216 36642
11A20 17043924 4306 0 23484 17326 | 55070 117016 149 92981
11A21 17070794 1599 1839 0 895 6123 4366 4591 3643 | 50332 99705 148 149
20A00 22815479 60137 0 117285 54453 | 45788 35736 44329 734959
20A01 22841697 55611 0 57709 3060 97589 39070 99777 42445 | 40035 30304 39185 716104
20A10 22765580 39363 0 77213 35057 | 6319 5678 6844 867149
20A11 22790115 34791 0 35152 1298 57700 19912 58170 21539 | 149 149 1220 852942
20A20 22874867 38739 0 76640 35254 | 31924 20560 31132 670195
20A21 22900398 34177 0 34441 1200 57162 20132 57509 21634 | 26325 15213 26163 651254
30H00 19599239 0 7285177 | 149 149 149 151
31H00 20114367 0 7285177 | 41940 235222 149 154
40H00 21234796 0 7357600 | 374090 190513 322973 164
~~~
