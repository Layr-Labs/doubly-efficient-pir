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
For each of $.061$ in A and $.061,.0738$ in B there are $(4\cdot2+1)\cdot2\cdot3^2\cdot4=648$ tests. In H there are $(2+1)\cdot4=12$ at each of $.0738,.195$. All 1,968 comparisons have slack above $.000007$, covering $2^{-38}+10^{-10}$. All trial probabilities lie in $(.48,.90)$. Use §8's interval arithmetic, evaluating $\mathcal L_s(X,Y)$ for $s>0$ by $Y+s\log(1+2^{(X-Y)/s})$. The absolute exponent is below 35. This proves (8).
