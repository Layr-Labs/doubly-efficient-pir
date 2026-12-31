# 3 continued. Counting the raw list

Use normalized counts per $h$ outside single groups, with $e=\ell/h$ in limits. All polynomial and slot factors at bounded depth cost $o(1)$ in rates. We may take subsequential limits of all frequencies after fixing the grid indices since alphabets are fixed and the positive grid of $e$ is finite. This also makes the estimates uniform. Fixed mesh errors will be recorded separately.

## 3.5. Widths and entropy

Write $I_0(x)=1-H(x)$, $\phi(t)=\log((1+2^t)/2)$,
$$
 \Phi_b(t)=(1+b)\phi(t/(1+b))
    =\max_{0\le x\le1}\{tx-(1+b)I_0(x)\}.
$$
The optimizer and derivative are $1/(1+2^{-t/(1+b)})$. Thus $\Phi_b$ is increasing convex and 1-Lipschitz, nonincreasing in $b\ge0$.

Now $d$ is normalized, $D=d/e$ and $N=1-3e$ is the pool length. Its entering flag fraction is $\beta$. Put $\kappa=2.58D$ in A and M, and zero in H, so $k/h\to e\kappa$ with $k$ the integer quartet count. In the first-pivot empirical law write $Z=(W,\Omega)$ and $q=P+W$. Both $A,q$ are balanced and $P\ge A$. Define the first- and second-site flag indicators
$$
 a^{(1)}=\mathbf1_{W=0},\qquad a^{(2)}=(r_U-1)\mathbf1_{W=0}+\mathbf1_{\Omega=0},\qquad
 a=a^{(1)}+a^{(2)},\qquad x^{(s)}=\mathbb E[a^{(s)}\mathbf1_{q=0}]\quad(s=1,2),
$$
and put $x=x^{(1)}+x^{(2)}=\mathbb E[a\mathbf1_{q=0}]$. Stars contribute zero. For each $s\in\{1,2\}$, group $s$ of length $d'=\ell/2$ in §3.1 differs from the $s$th sites at $q=0$ by at most $\tau'=o(\ell)$ by the slab, so its normalized flag count tends to $ex^{(s)}$ (flag density $2x^{(s)}$ on its $d'$ sites). With normalized lengths $\mu_1=\min(1-D-\kappa,1/2)$ and $\mu_2=\max(0,1/2-D-\kappa)$ (so $m_s/h\to e\mu_s$), the minimum window rule on group $s$ gives source-part density $\chi_s$ satisfying
$$
         e\mu_s\chi_s\le 2e\mu_s x^{(s)}+1/Q_0 \qquad(s=1,2).                       \tag{18}
$$
The reserve has normalized flag count $e(\mathbb E a-x)$ and spare $s$ has $e(x^{(s)}-\mu_s\chi_s)$.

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
Aside from tags, width additions and $pe$, stage 3 charges $U_3$ per entering retained flag and $F$ for each other entering flag. At stage 2 each reserve flag costs $P_F$. Each spare flag and each deferred source flag costs $P_C$ since its position must be retained at stage 3. Each retained source flag costs $C_2$. These charges use separate counts in (R). Put $s_{\rm ret}=1-D-\kappa-x_2$, $\theta_1=\min(s_{\rm ret},1/2)$ and $\theta_2=\max(0,s_{\rm ret}-1/2)$. Because the source is ordered as $S_1$ followed by $S_2$ and its last $r^{(2)}$ positions are deferred, the retained source positions consist of the first $\theta_1\ell$ positions of $S_1$ and the first $\theta_2\ell$ positions of $S_2$, with $0\le\theta_s\le\mu_s$ for both $s\in\{1,2\}$. Applying the trailing rule to each $S_s$ bounds its retained flags before testing by $e\theta_s\chi_s+1/Q_0+o(1)$. Multiplying (18) by $\theta_s/\mu_s\le1$ (or taking zero directly when $\theta_s=0$) yields $e\theta_s\chi_s\le2e\theta_s x^{(s)}+1/Q_0$. Since $C_2\ge P_C$, the total of these charges is bounded up to mesh errors by
$$
 e\big[P_F(\mathbb E a-x)+P_C x+(C_2-P_C)(2\theta_1 x^{(1)}+2\theta_2 x^{(2)})\big]
 =e\mathbb E\big[a^{(1)}v_{q,1}+a^{(2)}v_{q,2}\big],                             \tag{21}
$$
where $v_{1,1}=v_{1,2}=P_F$ and
$$
 v_{0,1}=P_C+(C_2-P_C)\min(1,2s_{\rm ret}),\qquad
 v_{0,2}=P_C+(C_2-P_C)\max(0,2s_{\rm ret}-1).
$$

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
 &e\big[1.5+p+H(P,W\mid U)+\lambda E_0+\mathbb E[a^{(1)}v_{q,1}+a^{(2)}v_{q,2}]-(1+\lambda)\mathcal B\\
 &\qquad +\lambda(D-1.5)-iD+\lambda_2 x_2+\lambda_3 x_3\big]
      +N\Phi_\lambda(A_i)+2^{25}/Q_0+e2^{-36}+o(1).
 \end{aligned}                                                                \tag{25}
$$

The mesh allowance in units $1/Q_0$ includes $53$ twice for (20), $4\cdot53$ twice for the two cap substitutions, and 100 for (18) and the two source rotations, the balanced quartet window and the unused-pool minimum and rotation. These window errors are on total counts with coefficients below three since $B_0,B_1<2$ at the four multiplier choices in A. Because $x^{(1)},x^{(2)}\le\mathbb E[\mathbf1_{q=0}]=1/2$, $C_2-P_C\le1$, and on either side of $s_{\rm ret}=1/2$ only one of $v_{0,1},v_{0,2}$ varies (with slope $2(C_2-P_C)$ in $s_{\rm ret}$), (21) has $x_2$-slope at most $e$ and $D$-slope at most $e(1+\rho)$ in absolute value. Hence each $x_j$ has rate slope at most $4e$ in absolute value, adding at most $e$ from the pool by the 1-Lipschitz bounds and at most $e$ from the explicit width term.

For (19) allow $e2^{-41}$ since all $\lambda\le1$. Within $2^{-41}$ of a cap use its endpoint with $\lambda=0$. To bound this change put $\rho=2.58$ in A and zero in H. The first term of $NA_i$ is
$$
 R(z,w)=z\Phi_{\lambda_2}(F+(U_3-F)w/z),\qquad
 z=N',\quad w=e(1-D-\kappa-x_2-x_3).
$$
Both partial derivatives have absolute value at most one since $0\le w\le z$, $0\le F\le U_3\le1$, and $\Phi_{\lambda_2}$ and its derivative lie in $[0,1]$ on this range. Thus its absolute $D$ slope is at most $e(4\rho+1+\rho)$. Add $2e\rho$ for quartets, $e(1+\rho)$ for (21) and $e$ for $-ieD$. The outer price is 1-Lipschitz in $NA_i$, so $e(3+8\rho)<32e$ bounds the total slope at $\lambda=0$. This fits $e2^{-36}$.

Fix the empirical law, $i$ and all discrete choices including $\lambda,\lambda_j$. We verify the two-slope envelope $B(e)=C_*+\widehat D e+\delta_2(e-e_1)_+$ of (8) with $e_1=.056$, $e_2=.067$, $e_3=.073$ and $\delta_2=.0395$ separately on each of the four subintervals: $(0,e_1]$ and $[e_1,e_2]$ in A ($p=1$), $[e_2,e_3]$ in M ($p=.9$), and $[e_3,.195]$ in H ($p=0$). Put $D_1=(1/2-a_2)/(1+\rho)=20/179$ and $D_2=(1/2)/(1+\rho)=25/179$ in A, and split $[0,D_{\max}]$ into $[0,.08]$, $[.08,D_1]$, $[D_1,D_2]$ and $[D_2,.184]$. First fix $(D,x_2)$: $NA_i$ is separately convex in $e$ and $x_3$ since $R$ is a convex perspective with separately affine arguments, the outer increasing perspective $N\Phi_\lambda(A_i)$ preserves separate convexity, and the remaining terms of (25) minus $B(e)$ are separately affine in $e,x_3$ on each linear interval of $B$. Thus the maximum over $(e,x_3)$ is attained at an endpoint pair. Next fix that endpoint pair $(e,x_3)$: because $(N',w)$ is jointly affine in $(D,x_2)$, $NA_i$ and $N\Phi_\lambda(A_i)$ are jointly convex in $(D,x_2)$, and (21) is jointly affine in $(D,x_2)$ on each half-plane where $s_{\rm ret}-1/2$ has constant sign. In A we have $s_{\rm ret}\ge1/2$ throughout $[0,.08]\times[0,a_2]$ and $[.08,D_1]\times[0,a_2]$, and $s_{\rm ret}\le1/2$ throughout $[D_2,.184]\times[0,a_2]$, so the maximum on each rectangle is attained at its corners. On $[D_1,D_2]\times[0,a_2]$, when $\lambda_2=0$ ($x_2=a_2$) we have $s_{\rm ret}\le1/2$ everywhere; when $\lambda_2=\beta_2$ the line $s_{\rm ret}=1/2$ is the exact diagonal joining $(D_1,a_2)$ to $(D_2,0)$, partitioning $[D_1,D_2]\times[0,a_2]$ into two triangles whose vertices all lie among the four corners $\{D_1,D_2\}\times\{0,a_2\}$, so joint convexity on each triangle puts the maximum at a corner. In H, $s_{\rm ret}=1-D\in[.5,1]$ throughout $[0,.5]$, giving convexity in $D$ and maximum at $\{0,.5\}$. Thus it suffices to test the $e$-endpoints, the $D$-interval endpoints above, and $(\lambda_j,x_j)$ among $(0,a_j),(\beta_j,0),(\beta_j,a_j)$ in A. These bounds need no feasibility at extrapolated vertices. At zero use the continuous limit with $p=1$ in A, giving at most
$\phi(\phi(\phi(c)))+2^{-25}=\log(17/16)+2^{-25}<C_*$.

## 3.8. Six trials

At a positive vertex the auxiliary deficit (affecting only the second site when $r_u=1$) and the variational formula in §3.5 give
$$
 \mathbb E[a^{(1)}v_{q,1}+a^{(2)}v_{q,2}]-(1+\lambda)\mathcal B\le\mathbb E V_{UPW},\quad
 V_{uPW}=(1-W)\big(v_{q,1}+(r_u-1)v_{q,2}\big)+(2-r_u)\Phi_\lambda(v_{q,2}).
$$
Here $u$ indexes the predictor symbol. The first test and any repetition are fixed given $U,P,W$, leaving just the separate second-site test when present.
The full bucket matters here. Conditioning on $A$ can only decrease $H(W\mid P,U)$, so
$$
 H(P,W\mid U)+\lambda E_0
 \le H(P\mid U)+\lambda H(P\mid A,U)+(1+\lambda)H(W\mid P,U).
$$
Define $\mathcal L_s(X,Y)=s\log(2^{X/s}+2^{Y/s})$ for $s>0$ and $\mathcal L_0(X,Y)=\max(X,Y)$. The elementary inequality $sH(t)+(1-t)X+tY\le \mathcal L_s(X,Y)$ follows from nonnegativity of binary relative entropy or directly by differentiation.

Use seven trial numbers $\lambda,b_0,b_1,b_2,g_0,g_1,g_2$ and table index $j$ from a row below. Take $\lambda$ and $j$ common throughout the corresponding vertex reduction. With $\bar v_0=(v_{0,1}+v_{0,2})/2=P_C+(C_2-P_C)(1-D-\kappa-x_2)$, at the individual vertex set
$$
 \begin{aligned}
 b&=b_0+10b_1(\bar v_0-.45)+100b_2(P_F-.17),\\
 \gamma&=g_0+10g_1(\bar v_0-.45)+100g_2(P_F-.17),\\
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

In A use trial 0 (table 0) on $[0,.08]$, trial 1 (table 1) on $[.08,20/179]$, and trial 2 (table 2) on both $[20/179,25/179]$ and $[25/179,.184]$ for both choices of $i$ and both endpoints $e\in\{.056,.067\}$. Either works at shared endpoints. For the cap comparison use trial 3 (table 3) at $D=.184$ in A (with $e\in\{.056,.067\}$). In H use trial 4 (table 4) on $[0,.5]$ and trial 5 (table 4) for the cap comparison at $D=.5$ (both with $e\in\{.073,.195\}$).
~~~
trial j lambda b0 b1 b2 g0 g1 g2
0 0 0.71961482 -2.57384659 0.00780588 0.02288327 0.07621448 0.12309055 -0.04707866
1 1 0.53869292 -2.56502433 0.01549850 0.00810377 0.09116031 0.16808577 -0.04273585
2 2 0.43130514 -2.46794220 0.01512714 0.01474540 0.12823292 0.22343346 -0.00659179
3 3 0.00000000 -2.83060318 0.02802219 0.01720635 0.29945858 0.32081699 0.11801361
4 4 0.12883280 -2.79339566 0.02510110 0.01064763 0.18154197 0.22269637 -0.02116803
5 4 0.00000000 -2.85756606 0.05701844 0.01354980 0.37015750 0.18183927 -0.02190355
6 0 0.71534943 -2.59566073 0.00758704 0.02172574 0.07477603 0.13198708 -0.04677768
7 1 0.53254360 -2.56738112 0.01766567 0.00695633 0.11462940 0.11927468 -0.04872889
8 2 0.39534158 -2.49227788 0.02004091 0.00750285 0.15392804 0.21464779 -0.03270197
9 3 0.00000000 -2.81756017 0.04482086 0.00534778 0.28173515 0.38857823 -0.03167883
~~~
In A ($p=1$, $e\in\{.056,.067\}$) there are $1152$ tests with trials 0--3; in M ($p=.9$, $e\in\{.067,.073\}$) there are $1152$ tests with trials 6--9; in H ($p=0$, $e\in\{.073,.195\}$) there are $24$ tests with trials 4--5. All 2328 slacks exceed $.0000149$, covering $2^{-36}+10^{-10}$. All trial probabilities lie in $(.471,.897)$. Use §8's interval arithmetic with $\mathcal L_s(X,Y)=Y+s\log(1+2^{(X-Y)/s})$ for $s>0$. The absolute exponent is below 26 (so $|x|\ln2/4<5<8$). The following enclosures finish the proof of (8).

## 3.9. Evaluated intervals for (26)

Write (26) as $L-C_u<0$, with $C_u=-(b+Z_u)/2$. At a given trial, $D$, band, $(\lambda_2,x_2)$ and $\lambda_3$, this charge depends only on $u$. The other term $L$ depends on $e,x_3,i$ but not $u$. Thus one row per group gives an interval for every slack.

Use §8's outward arithmetic on exact inputs, never feeding printed rounding back. The next table gives lower endpoints for intervals one unit wide at scale $10^{-10}$. The digits indicate whether $\lambda_2,\lambda_3$ take their positive values. Compute $B_0$ by (22) on four flags ($o=1,a'=3$) and $B_1=C_2+3F$, setting both unused values to zero in H.

~~~
Band C2 U3 F PF PC B0 B1
A00 5849625007 5849625007 3219280948 1699250014 3219280948 7992816215 15507467853
A01 5849625007 5792398195 3198985941 1687978534 3184972109 7950805215 15446582830
A10 5715107505 5849625007 3219280948 1684674002 3171729662 7940185055 15372950352
A11 5715107505 5792398195 3198985941 1673584775 3138331093 7898293960 15312065328
M00 5849625007 5849625007 3469733443 1838926711 3219280948 8513553863 16258825337
M01 5849625007 5792398195 3446520735 1825935962 3184972109 8465112446 16189187212
M10 5715107505 5849625007 3469733443 1822008855 3171729662 8459372156 16124307836
M11 5715107505 5792398195 3446520735 1809242358 3138331093 8411079941 16054669710
H00 5849625007 5849625007 5849625007 3219280948 3219280948 0 0
~~~

**Row order.** The first digit $k$ selects a line below (also matching the trial index). The second digit $d\in\{0,1,2\}$ selects the $d$th $D$-point listed on that line (zero-based).
~~~
k Band Trial D-points
0 A 0 0 .08
1 A 1 .08 20/179
2 A 2 20/179 25/179 .184
3 A 3 .184
4 H 4 0 .5
5 H 5 .5
6 M 6 0 .08
7 M 7 .08 20/179
8 M 8 20/179 25/179 .184
9 M 9 .184
~~~
The letter gives the band. The next digit 0, 1 or 2 selects $(0,a_2),(\beta_2,0),(\beta_2,a_2)$ for $(\lambda_2,x_2)$. The final digit selects $0,\beta_3$ for $\lambda_3$. In H both digits are 0 and all four parameters vanish.

Between $R$ and the bar are $X_l$ in lexicographic order of $(e,x_3,i)$, last index fastest. In A use $e\in\{.056,.067\}$, $x_3=a_3$ for $\lambda_3=0$ and $x_3=0,a_3$ otherwise, with $i=0,1$. In H take $e\in\{.073,.195\}$ and $x_3=i=0$. After the bar are $Y_u$ in symbol order $0,1,2,3$.

**Decoding.** Put $q=10^7$. The printed integers give
$$
 qL_l\in[R-X_l-1,R-X_l],\qquad q C_u\in[R+Y_u,R+Y_u+1].
$$
Thus all 2328 individual slacks satisfy
$$
           C_u-L_l\in[(X_l+Y_u)/q,(X_l+Y_u+2)/q].
$$
Each row has $\min_l X_l=0$. The minima of $Y_u$ by first digit $k=0,\ldots,9$ are $897, 149, 149, 149, 93985, 97937, 79791, 56610, 36768, 12977$. Hence every slack is at least $.0000149$.

**Reproduction.** At each key use the band and exact rational $D$ to compute $p,\kappa$ and the seven prices of the first table, then $s_{\rm ret},v_{0,1},v_{0,2},\bar v_0,v_{1,1}=v_{1,2}=P_F,b,\gamma$. For each symbol form $T_{u0},T_{u1},t_u,Z_u,C_u$. For each column $l$ form $N,N',t,A_i$ and
$$
 L_l=1.5+p-iD+\lambda_2x_2+\lambda_3x_3+\lambda(D-1.5)
          +[N\Phi_\lambda(A_i)+2^{-25}-C_*]/e-\delta_2(e-e_1)_+/e .
$$
With interval ends denoted by superscripts $-,+$, take
$$
 R=\max_l\lceil qL_l^+\rceil,\qquad X_l=R-\lceil qL_l^+\rceil,\qquad
 Y_u=\lfloor q C_u^-\rfloor-R .
$$
Check the other two ends by $qL_l^-\ge R-X_l-1$ and $q C_u^+\le R+Y_u+1$. The 99 rows enclose 582 values of $L$ and 396 of $C$. We have $0.4710526<t_u<0.8968773$ and maximum absolute exponent below $25.544128$ in the positive-parameter log sums.

**Worked entry.** Key 11A21 uses $D=20/179$, trial 1, $\kappa=258/895$ and both positive multipliers ($x_2=.1$, so $s_{\rm ret}=1/2$ exactly, giving $v_{0,1}=C_2$ and $v_{0,2}=P_C$). In its third column $e=.056$, $x_3=.145$, $i=0$. Take symbol 0. Here $N=0.832$, $N'=85856/111875$. For $G'=F+(U_3-F)t$ and the other entries, these intervals have the indicated lower endpoints and width one in units of $10^{-12}$.
~~~
Quantity Lower Quantity Lower
G' 326616753998 Ai 173082478709
v01 571510750572 v02 313833109324
b -2568300699946 gamma 90131637590
T00 1965828493410 T01 1748058935462
t0 574135765468 L 1531497766740
C0 1531512949475 Slack 15182735
~~~
Thus $R=15314978$, $X_l=0$, $Y_0=151$, enclosing this slack between $.0000151$ and $.0000153$.

~~~
Key R x-values | y-values
00A00 11998613 0 0 33797 33797 | 156365 176675 250494 280218
00A01 12012244 158 158 0 0 16719 16719 16721 16721 | 153452 165082 252366 217751
00A10 11951743 0 0 11655 11655 | 141376 161660 266528 194425
00A11 11971026 7081 7081 5139 5139 1786 1786 0 0 | 130596 142539 261061 124181
00A20 12072031 0 0 11751 11751 | 149733 164388 239802 205795
00A21 12092330 7056 7056 5045 5045 1872 1872 0 0 | 139981 145999 234760 136530
01A00 12488556 3856 0 37844 33547 | 28503 43734 26047 160345
01A01 12503525 1978 110 1648 0 18761 16401 18555 16469 | 29705 35719 30480 101615
01A10 12441983 0 4999 11841 16371 | 10181 19591 38389 69730
01A11 12464493 7045 14046 4959 12174 1959 8444 0 6751 | 1747 2131 33650 1547
01A20 12562376 0 5148 11915 16632 | 8611 17771 5407 68575
01A21 12585920 7044 14193 4887 12249 2049 8718 0 6935 | 897 897 897 897
10A00 15088284 7185 0 46176 38498 | 24968 18565 58233 82537
10A01 15103206 5192 0 5298 350 26908 21166 27141 21705 | 23562 17732 56007 81763
10A10 15038211 0 1717 16756 17949 | 5789 5264 59325 93436
10A11 15055505 1767 5492 108 4072 1527 4674 0 3445 | 175 149 53226 88802
10A20 15158305 0 1885 16833 18235 | 7357 6441 35820 57525
10A21 15176636 1766 5655 33 4160 1620 4972 0 3649 | 2246 1885 29916 53063
11A00 15226863 10426 0 49479 38268 | 26043 20356 30935 34561
11A01 15242333 7646 0 7678 374 29439 20929 29581 21498 | 25793 20769 29535 34381
11A10 15175186 0 2011 16819 18003 | 6789 5869 31915 51383
11A11 15193774 1768 6581 46 5193 1603 5514 0 4326 | 1624 1268 25918 46810
11A20 15295326 0 2245 16886 18361 | 4925 4289 6038 4856
11A21 15314978 1796 6839 0 5376 1716 5914 18 4631 | 151 150 150 150
20A00 16740407 13770 0 56391 41778 | 19877 28376 21267 57271
20A01 16755924 10985 0 11326 708 36296 24382 36751 25295 | 20311 26408 22402 40371
20A10 16686554 1286 0 21610 19436 | 3383 5425 28610 19433
20A11 16703554 1417 2939 0 1879 4709 5261 3413 4411 | 487 149 26739 150
20A20 16806230 1034 0 21427 19566 | 2944 14517 2219 20854
20A21 16824597 1495 3263 0 2126 4873 5733 3480 4786 | 149 9246 149 381
21A00 16833406 17676 0 60343 41498 | 33684 65833 24042 79438
21A01 16849405 14198 0 14470 731 39570 24097 39939 25039 | 34932 64685 25900 61802
21A10 16777865 2066 0 22440 19152 | 31309 42882 30584 49219
21A11 16795281 1475 2916 0 1888 4828 4945 3461 4135 | 29465 38562 29465 29697
21A20 16897520 1751 0 22183 19286 | 14223 47866 3036 34859
21A21 16916365 1554 3304 0 2197 4985 5486 3518 4577 | 12206 43375 1656 13597
22A00 16981487 24257 0 66973 40939 | 49824 115741 23972 78979
22A01 16998244 19681 0 19838 762 45130 23532 45354 24510 | 52234 115652 26881 59062
22A10 16923244 3680 0 24116 18590 | 47602 93402 30546 63475
22A11 16940942 1571 2507 0 1525 5009 3964 3521 3210 | 47440 90743 30978 42940
22A20 17042870 3266 0 23742 18731 | 26720 91841 149 23353
22A21 17062093 1651 2993 0 1931 5150 4611 3560 3754 | 26189 88730 149 150
30A00 22810356 58929 0 123698 62231 | 19811 36156 18024 17446
30A01 22827443 54310 0 56364 2918 101505 44456 103642 47669 | 23695 37143 21907 24298
30A10 22750965 37860 0 79962 39466 | 1195 149 1195 16466
30A11 22766455 33199 0 33490 1132 58001 21973 58392 23412 | 149 1691 149 29140
30A20 22869113 37271 0 79422 39660 | 1936 18821 149 149
30A21 22885660 32619 0 32818 1040 57494 22189 57769 23511 | 5347 18362 3559 151
40H00 19064903 0 7169577 | 93985 93985 173926 93986
41H00 19709067 0 7169577 | 93985 214574 93985 93985
50H00 21106433 0 7256925 | 229002 371560 97937 2410857
60M00 11842597 0 0 102897 102897 | 282664 294565 369611 397669
60M01 11863025 9428 9428 0 0 103991 103991 94640 94640 | 274403 277146 366438 326734
60M10 11796861 0 0 92114 92114 | 268997 279550 387426 306448
60M11 11817862 11171 11171 0 0 95099 95099 84002 84002 | 257889 259626 381937 232666
60M20 11923586 0 0 92160 92160 | 270062 276060 353373 314364
60M21 11945626 11242 11242 0 0 95222 95222 84047 84047 | 259981 256878 348295 241702
61M00 12371355 31246 0 134232 102728 | 113166 122784 103530 244849
61M01 12392671 38343 9338 28747 0 133008 103718 123472 94469 | 109523 109471 103389 178461
61M10 12321792 22508 0 114708 91927 | 100567 103082 121988 154074
61M11 12343516 31308 11060 19997 0 115331 94784 104082 83815 | 94365 87406 119755 85264
61M20 12448444 22332 0 114568 91984 | 91782 94863 81795 148005
61M21 12471206 31209 11134 19824 0 115276 94922 103944 83870 | 86311 79792 79792 79791
70M00 14997230 35050 0 140529 105190 | 108260 101429 132147 217682
70M01 15018135 41672 8870 32514 0 138793 105671 129698 96897 | 102121 96422 124913 214742
70M10 14947433 26258 0 120904 94340 | 89638 93526 132352 263776
70M11 14968749 34593 10601 23711 0 121025 96699 110208 86194 | 81217 86199 123149 259299
70M20 15073764 26062 0 120745 94400 | 86474 83747 105670 176711
70M21 15096126 34477 10679 23518 0 120955 96845 110052 86254 | 78525 76908 96662 172004
71M00 15150962 49502 0 155010 105042 | 96365 83194 93566 103622
71M01 15172211 55195 8830 45963 0 152352 105478 143175 96749 | 91572 79586 87380 101108
71M10 15099613 37218 0 131894 94186 | 77174 73624 93233 155682
71M11 15121208 44606 10553 33663 0 131074 96490 120189 86041 | 70192 67758 85157 151841
71M20 15225912 36944 0 131653 94251 | 71100 62033 64539 60869
71M21 15248551 44414 10630 33393 0 130924 96641 119951 86104 | 64520 56610 56610 56610
80M00 17084723 54456 0 162265 107297 | 80664 59902 72590 250100
80M01 17105585 59700 8388 50870 0 159122 107253 150349 98972 | 75954 56841 66735 250243
80M10 17033147 42104 0 139036 96396 | 61195 42684 72514 267168
80M11 17054357 49049 10119 38500 0 137740 98228 127252 88219 | 54286 37293 64764 265662
80M20 17159143 41803 0 138769 96465 | 56376 42174 44355 223925
80M21 17181405 48835 10201 38205 0 137569 98387 126990 88287 | 49899 37274 36768 222094
81M00 17183219 68734 0 176565 107115 | 92429 88375 75498 226301
81M01 17204378 73153 8349 64254 0 172605 107026 163755 98790 | 88856 86507 70653 226519
81M10 17130256 53288 0 150244 96210 | 85263 71061 73242 252812
81M11 17151704 59392 10070 48786 0 148113 97987 137560 88033 | 79600 66975 66469 251795
81M20 17256219 52911 0 149897 96283 | 65370 66714 44908 194619
81M21 17278719 59105 10153 48416 0 147864 98152 137219 88104 | 60045 63018 38352 192875
82M00 17340190 91941 0 199796 106753 | 105536 124345 75837 153672
82M01 17361819 95062 8292 86044 0 194552 106602 185569 98428 | 103644 124144 72504 153069
82M10 17285001 71580 0 168566 95845 | 97827 107526 72681 198404
82M11 17306828 76358 9999 65654 0 165119 97544 154457 87669 | 93965 105301 67523 197326
82M20 17410917 71084 0 168091 95923 | 74423 96997 41777 115147
82M21 17433795 75956 10083 65167 0 164748 97716 153990 87745 | 70809 94997 36769 112647
90M00 22684798 128809 0 246821 116479 | 44776 55080 42989 67359
90M01 22704652 129826 6245 122571 0 239323 114100 232110 108013 | 44092 56707 42305 67609
90M10 22628483 107937 0 214890 105365 | 23960 37325 22173 178836
90M11 22648546 110650 7994 101674 0 209230 104882 200305 97053 | 21274 37437 19487 182787
90M20 22752996 107248 0 214226 105469 | 17250 29951 15463 15698
90M21 22774140 110069 8090 100997 0 208686 105093 199652 97155 | 14765 29551 12977 12977
~~~
