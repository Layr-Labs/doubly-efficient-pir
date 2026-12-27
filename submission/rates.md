# 3 continued. The raw rate

Normalize lengths by $h$ except within an individual group, writing $e=\ell/h$ in limits. Integer rounding and all polynomial and slot factors at bounded depth cost $o(1)$ in rates. Indeed there are polynomially many profiles and we can bound the continuations uniformly at each one before summing. Equivalently take subsequential limits of all frequencies, since the alphabets are fixed and the positive grid values of $e$ form a finite set. We can also separate paths by all the grid widths and multiplier choices, with only a bounded factor. We account separately for the fixed meshes.

## 3.5. Entropy and widths

Write
$$
 I_0(x)=1-H(x),\quad \phi(t)=\log((1+2^t)/2),\quad
 \Phi_b(t)=(1+b)\phi(t/(1+b))
 =\max_{0\le x\le1}\{tx-(1+b)I_0(x)\}.
$$
The optimizer and derivative are $\Phi'_b(t)=1/(1+2^{-t/(1+b)})$. Thus $\Phi_b$ is increasing convex and 1-Lipschitz, decreasing weakly in $b\ge0$. This charges $t$ per zero test against a binomial deficit with multiplier $1+b$.

Let $d$ now be the inherited length divided by $h$, $D=d/e$, $N=1-3e$ the pool length, and $\beta$ its entering flag fraction from §3.1. Write $k_E=e c_E$ for the normalized number of early quartets, so $c_E=\min(3.5D,.315)$ on the grouped branch and zero otherwise. Use the empirical law of $(A,U,P,Z)$, $Z=(W,\Omega)$ and $q=P+W$. Both $A$ and $q$ are balanced in the limit and $P\ge A$. Define
$$
 a=r_U\mathbf1_{W=0}+\mathbf1_{\Omega=0},\qquad
 x=\mathbb E[a\mathbf1_{q=0}]\in[0,1].
$$
Stars contribute zero to $a$. There are $2|\{i:q_i=0\}|=\ell+o(\ell)$ sites in the list for (16), with flag fraction tending to $x$. The cyclic minimum and the $o(\ell)$ possible filling positions give
$$
 e(1-D-c_E)\chi\le e(1-D-c_E)x+1/Q_0. \tag{18}
$$
The source and reserve have initial flag counts divided by $h$ equal to $e(1-D-c_E)\chi$ and $e[\mathbb E a-(1-D-c_E)\chi]$ respectively.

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

In mixed bands let the widths of stages 2 and 3 be $e x_j$ with $0\le x_j\le a_j$. Let $\mathcal I$ at a stage sum $uI_0(y/u)$ over the tested sets of $Q_fQ_p$, of normalized lengths $u$ and zero counts $y$. If a next grid point exists, it fails. Thus its width exceeds its own deficit up to $o(1)$ by the lower binomial bound. Only the two noncontrol chain sets can change, transferring mass $z\le1/Q_0+o(1)$ to deferral. Splitting off this mass increases the summed deficit by concavity. Merging it into a set of size $a$ reduces it by at most $(a+z)H(z/(a+z))\le H(z)$ by including the group indicator. At the last grid point use proximity to the cap. Since $H(1/Q_0)<52/Q_0$, we get $ex_j\ge\min(ea_j,\mathcal I)-53/Q_0$ in limits. Take $\lambda_j=\beta_j$ from §3.2 if $\mathcal I\le ea_j$, zero otherwise. The following quantity can therefore be added to a rate.
$$
 0\le\lambda_j(e x_j-\mathcal I)+53/Q_0. \tag{20}
$$
At $\lambda_j=0$ we may replace $x_j$ by $a_j$ within the mesh errors below.

## 3.6. Prices at the groups

**Charging one test at a time.** Use (F) at fixed widths and multipliers, bounding the continuations first for each actual profile. Terms without tested rows use empty products. In H take $p=\lambda_2=\lambda_3=x_2=x_3=0$. The profile fields specify all charged counts, including the three U outcomes in §3.3. For $\lambda=\lambda_j$ and a real $g$ constant on a tested set put
$$
 p_g=\Phi_\lambda'(g),\qquad W_0(g)=(2p_g)^{-\lambda},\qquad
 W_1(g)=(2(1-p_g))^{-\lambda}.
$$
For $i$ zeros among $a>0$ tests, the tangent to $I_0$ at $p_g$ and direct substitution give
$$
 2^{-\lambda a I_0(i/a)}\le W_0(g)^i W_1(g)^{a-i},
 \qquad \tfrac12[2^g W_0(g)+W_1(g)]=2^{\Phi_\lambda(g)}. \tag{R}
$$

Thus after (20) we can replace each deficit factor by one weight $W_b(g)$ per outcome $b$, without any independence assumption. All ensuing sums of trial weights are nonnegative. At a full profile use the second (F) of §3.3 to bound the number of occurrences by a polynomial times its conditional trial mean. Sum at the given width, dropping the restrictions on how the width and multipliers were chosen. Legal guesses still require zero tests wherever ones are guessed.

At each nonzero full tag, after conditioning on the chain and the fresh quartet rows, the free $G$ tests in this trial are independent fair bits. Average them first. The entering free flags, the free sets and their charges are specified by the core profile and entering data. In particular the number of selected flagged late origins is determined by the patterns and their $z$ symbols. Extend the resulting expression to the full zero tag using the same fair averages there. Now the quartet inputs $u_i$ do not affect any remaining weight or guess condition. Sum them freely and apply the first (F) to the core profiles, again dropping width and multiplier restrictions in the trial sum. This gives the factor $2^\ell$ times an average over uniform inputs and the independent free entries of the chain. In particular $v_I$ and $Z$ are uniform and independent. With no early groups the same argument omits the $u_i$. First compute prices using fair independent chain outputs. The comparison to the chain trial follows below.

**Prices in bits.** A tested flag with price $g$ at test zero and zero at test one costs $\Phi_\lambda(g)$ in the fair average by (R). Each surviving retained flag other than a control contributes one bit for its two guesses. At stage 4 include also one bit per surviving final flag for completions. All prices there use $\lambda=0$, giving the bound $2^{\ell+o(h)}(3/2)^z$ in §3.2 after the chain comparison.

With (6) put
$$
 C_2=\Phi_{\lambda_2}(1),\qquad U_3=\Phi_{\lambda_3}(1),\qquad
 F=\Phi_{\lambda_3}(\tau),\qquad D_3=U_3-F,\qquad
 P_C=\Phi_{\lambda_2}(U_3),\qquad P_F=\Phi_{\lambda_2}(F).
$$
Apart from $pe$, tag lengths and (20), stage 3 charges $U_3$ per entering retained flag and $F$ per other entering flag. Thus at stage 2 a noncontrol source flag costs $C_2$ retained and $P_F$ deferred. Each reserve flag costs $P_F$. In H we have $U_3=F=c$ so every entering stage-2 source flag costs $c$ and each reserve or pool flag costs $\phi(c)$, regardless of the third pivot choice.

In mixed bands let $k_2,k_4,k=k_2+k_4$ be the normalized late counts. Put
$$
 N'=N-4e c_E,\qquad n_q=N'-2k_2-4k_4,\qquad
 t=(e(1-x_3)-k)/n_q,\qquad f(t)=\Phi_{\lambda_2}(F+D_3t).
$$
The stage-3 minimum window and trailing rotation bound the retained share of ungrouped surviving flags by $t$, in the sense of an upper bound $t$ times the number of survivors plus mesh errors. Use $g=F+D_3t$ on the corresponding free tests at stage 2. The charge is at most $\beta n_q f(t)$ up to mesh errors by the permutation comparison. With no groups the pool count is exact.

For each late group and fixed $z$ select the member $s_j(x+z)$ as in §3.2. Sum over flagged members, using price $U_3$ for a selected survivor and $F$ for any other survivor. A prescribed test pays this at zero and zero at one. A free test pays $P_C$ selected or $P_F$ unselected. Call the resulting sum $V$.

**Early quartets.** A selected survivor here costs **one**, for its two guesses at stage 2. Every other survivor costs $F$ since it stays out of the stage-3 pivot. In standardized order the effective symbol is $w+\zeta_t$ and selection uses $s_E$ at that symbol. Given $z$, the high bits of $w$ are fixed, while its low bit is a translation of $v_t$ since $T_x$ fixes 1.

For K take $\zeta_t=0$. Sum the member prices as before, using the three prescribed tests and the control's chain output as the origin test. Its fair price on a flagged origin is $C_2$ selected or $P_F$ unselected, using (R) on the corresponding K set. This gives $V$ at the effective low bit.

For U fix a standardized effective symbol $a$ with low bit $l$. Keep selection $s_E(a)$ throughout. Compute three sums $A_0(l),A_1(l),A_2(l)$ over flagged members at (control test, discrepancy) $(0,0),(0,1),(1,0)$ using inputs $w=a,a+1,a$ respectively. All four tests use their prescribed formulas with this control test. Put
$$
 \begin{aligned}
 G_l&=\log(2^{A_0(l)}+2^{A_1(l)})-A_2(l),\qquad
 V(l)=A_2(l)+\Phi_{\lambda_2}(G_l)-C_2,\\
 a_l&=2^{A_0(l)}W_0(G_l),\qquad b_l=2^{A_1(l)}W_0(G_l),\qquad
 d_l=2^{A_2(l)}W_1(G_l),
 \end{aligned}
$$
using $\lambda=\lambda_2$ and $g=G_l$ on this U class. In the fair average change $v_t$ to $v_t+\zeta_t$ bijectively at each fixed guess. At each effective low bit, summing over legal guesses and averaging over the control test gives $(a_l+b_l+d_l)/2=2^{V(l)+C_2}$ by (R). Thus $C_2$ is restored per U control separately from the quartet price.

**Justification for one chain.** At fixed $v_I$ the dependence on $Z$ and the chain factors by position, since only a control factor also uses that position's input. Each early quartet belongs to one distinct control. Split $Z$ by the first one, including the all-zero case. Through the first one the inputs are fixed, each paying probability $1/2$, with tests zero. The next test if present is one. Every later test is independent fair even conditional on all inputs, by distinct free entries in the first-one column. Inputs after the first one stay uniform.

For a noncontrol at a fixed prefix input, the ratio to the fair average including the input probability is at most $\Phi'_\lambda(1)\le2/3$ by (R), or $1/2$ for an unused test. For K at a fixed input, forcing the test zero costs at most $4/3$ times its fair-test contribution. The two low-bit prices after fair-test averaging differ by at most $C_2-P_F+3F<1.41$, since $F<.33$ and $C_2-P_F<.42$ in the eight mixed mask comparisons. Hence the ratio including input probability is at most $(4/3)/(1+2^{-1.41})<1$.

For U the fixed input low bit $l$ gives $q_l/2$ with $q_l=a_l+b_{1-l}$, since the two guesses at test zero give opposite effective bits. The fair average is $(q_l+q_{1-l}+d_0+d_1)/4$. The ratio satisfies
$$
       \frac{2q_l}{q_l+q_{1-l}+d_0+d_1}<1.06 .                               \tag{U}
$$
Check by the displayed formulas for all eight standardized symbols, all 16 flag words and the two choices of each multiplier in each mixed band. The maximum is below $1.054$. A prefix reaching any control has fixed every noncontrol, so the total through the first one is at most the fair product since $.13\log(3/2)>.315\log(1.06)$. The same holds on the all-zero input. The single forced one costs at most twice its fair average by nonnegativity. Summing over at most $\ell+1$ prefix choices proves the comparison up to a factor $2(\ell+1)$. The proof includes stages with no controls.

**Grouping the symbol frequencies.** At a displacement symbol $z$ let $Y_z=2^V$ for a late group and $Y_z=\operatorname{avg}_l 2^{V(l)}$ for an early group. Put
$$
 R=\log\operatorname{avg}_z Y_z,\qquad T=\log\max_zY_z .
$$
The product after low-bit averaging is constant on each base type. Thus (K) bounds its average over the inherited input by
$$
 S(h)\left[2^{\sum R}+\operatorname{poly}(h)2^{\sum T-dh}\right].             \tag{21}
$$
The sums here are in individual bits. The first term extends the type sum to the full symbol cube with uniform mass and factors over the groups. The second uses the separate maxima and polynomially many base types. The proof needs no independence of the blocks of $Mv_I$.

**Finite comparisons.** At fixed kind, entering symbol and control status let bars denote averages under independent flags of density $\beta$. These apply up to mesh errors by the pool permutation rule. For early groups the standardization only permutes the flags. Use $R_*=1+.013\mathbf1_{\lambda_3=0}$ in mixed bands and $R_*=1$ in H. For each mixed group kind $j$ define the mean bound $B_j$ and excess $\sigma_j$ by
$$
 \begin{array}{c|cc}
 j&B_j&\sigma_j\\ \hline
 2,4 & jP_F+ f'(0)-R_*r_j &\text{as in §3.2}\\
 \text{early with status }y &4P_F+H_E(y)-.0004&\sigma_E(y)
 \end{array}
$$
where $y=0,1$ indicates K,U and $f'(0)=D_3\Phi'_{\lambda_2}(F)$. For $\beta\le.58$ the means satisfy
$$
               \bar R\le\beta B_j,\qquad \bar T\le\beta(B_j+\sigma_j).         \tag{22}
$$
Here and in (U) use §8's outward arithmetic. For a group of size $b'$ and each $Z=R,T$ form $b'$ coefficients $(b'/a)\operatorname{avg}_{|W'|=a}Z(W')$, $a=1,\ldots,b'$, for flagged sets $W'$. The empty set costs zero. Cancelling one factor of $\beta$ gives $\bar Z/\beta$ as their expectation at binomial index $(b'-1,\beta)$ from zero. Compare the first coefficient to its bound, replace adjacent entries $u,v$ by $.42u+.58v$ and repeat until empty. This suffices since one may first retain trials with probability $\beta/.58$ and then succeed at $.58$, conditioning on the number retained. The case $\beta=0$ is immediate. Check both choices of each multiplier in each band and every $x$ on late groups, using standardized order on early groups. The minimum slacks for these coefficient checks exceed $.0000046$ and $.0000065$ respectively.

## 3.7. Combining the pool, source and reserve

**Pool.** In a mixed band put $b=e(1-x_3)$, $t'=b/N'$, $t_0=b/N$. We have $N'>.68$ and $e/N'<.11$. In particular $t\le t'$ because $N'\ge4b$ and the late groups have size at most four. Convexity gives
$$
 n_q[f(t)-f(0)]\le (N'-k/t')[f(t')-f(0)]
 \le N'[f(t')-f(0)]-k f'(0).
$$
Use continuity at zero. On $N'\le n\le N$ the derivative of $n[f(b/n)-f(0)]$ is $f(b/n)-f(0)-(b/n)f'(b/n)$. Its negative is at most $.014(.11)^2/2<.0001$ since $0\le f''\le(\ln 2)D_3^2/4<.014$ at all mask choices. Replacing $N'$ by $N$ on the far right therefore costs at most $.0004 e c_E$.

Add the ungrouped and group charges using (22) and $f(0)=P_F$. The terms in $k f'(0)$ cancel, and the $.0004$ allowance is included in $H_E$. The control window gives the mixture at $\chi$, within mesh errors. Thus the pool charge in the first term of (21) is at most
$$
        \beta N f(t_0)+e c_E\beta H_E(\chi)-R_*\beta(r_2k_2+r_4k_4).
$$
In the second term of (21) the extra price is at most $\beta(\sigma_2 k_2+\sigma_4 k_4+\sigma_E(\chi)e c_E)-d\le0$ by (A). The same pool formula applies in the simple case with zero groups, by the ungrouped calculation alone. In H take $f(t_0)=P_F$.

**Three slopes.** For the grouped case put
$$
 L_1=0,\qquad L_2=\frac{r_4-r_2}{\sigma_4-\sigma_2},\qquad
 L_3=\frac{r_2}{\sigma_2},\qquad
 Q_i^{\rm opt}=(1-a_3)\max(0,r_2-L_i\sigma_2,r_4-L_i\sigma_4).
$$
Up to rounding, the maximum reward $\beta(r_2k_2+r_4k_4)$ in (A) is
$$
  \min_{1\le i\le3}
    e\left[L_i\big(D-\beta c_E\sigma_E(\chi)\big)+\beta Q_i^{\rm opt}\right]. \tag{23}
$$
Indeed for positive $\beta$ the feasible cost and reward pairs per available slot, after dividing by $\beta$, lie in the triangle with vertices $(0,0),(\sigma_2,r_2),(\sigma_4,r_4)$ and fill it in the continuous relaxation. Its upper boundary has consecutive slopes $L_3,L_2$ with $0<L_2<L_3<.3$ by direct substitution. Allowing unused budget appends the horizontal line. Evaluating the minimum of these three lines at the available budget gives (23), also at $\beta=0$. Rounding group counts down to the grids preserves feasibility and loses at most $2/Q_0+o(1)$ in normalized reward. Integer floors in the other parameters change the continuous value by $o(1)$ by the same formula. In the simple case and H use only option zero with $L_0=Q_0^{\rm opt}=0$. The mesh constant $Q_0$ is distinct from $Q_i^{\rm opt}$.

**Source.** Every entering source flag retained at stage 2 costs $C_2$, including U controls. The noncontrol count differs from the proportional prediction by the control-window error. The trailing rotation thus defers at least the proportional flag count $\chi e x_2$ in normalized units up to mesh errors. Each such flag costs $P_F$. Adding the reserve gives at most
$$
          eP_F\mathbb E a+e\chi(C_2-P_F)(1-D-c_E-x_2).
$$
For each applicable option define
$$
 \begin{aligned}
   A_o(y)&=f(t_0)+\frac eN
     \left[c_E(H_E(y)+R_*L_i\sigma_E(y))-R_*Q_i^{\rm opt}\right],\\
   v_*&=P_F+(C_2-P_F)(1-D-c_E-x_2).
 \end{aligned}
$$
After removing the tags, terminal $pe$ and width terms of (20), the variable charge after the first pivot is bounded, up to mesh errors, by the maximum over those options of
$$
         N\beta A_o(\chi)+eP_F\mathbb E a+e\chi(v_*-P_F)-eR_*L_iD.            \tag{24}
$$
Here $A_o(y)$ is nondecreasing affine in $y$, and $v_*>P_F$ since $1-D-c_E\ge.445$ in mixed bands and at least $1/2$ in H. By (18) substitute $x$ for $\chi$ within mesh errors.

**First width and pool density.** Use a trial $\lambda\in(0,1)$ in (19), zero within $2^{-41}$ of the cap. When using (19) add $e\lambda$ times its slack to the bound. Combine the tail terms by
$$
 N[\beta A_o(x)-(1+\lambda)I_0(\beta)]\le N\Psi_\lambda(A_o(x)),
 \qquad
 \Psi_\lambda(t)=
 \begin{cases}
 .58t-(1+\lambda)I_0(.58)&\text{mixed simple case},\\
 \Phi_\lambda(t)&\text{otherwise}.
 \end{cases}
$$
In the mixed simple case $A_o(x)=f(t_0)<.20$ by checking the largest $e$ and smallest $x_3$ for each pair of mask multipliers. The unrestricted maximizing density is below $.58$ since $\Phi'_\lambda(.20)<.58$. Hence $\beta>.58$ gives the stated endpoint bound by concavity. In every case $\Psi_\lambda$ is increasing and convex.

Use its chord at $A_o(0),A_o(1)$. Put
$$
 v_0=v_*+\frac Ne[\Psi_\lambda(A_o(1))-\Psi_\lambda(A_o(0))],\qquad
 v_1=P_F .
$$
Since $x=\mathbb E[a\mathbf1_{q=0}]$, the site terms now become $e\mathbb E[a v_q]$. Together with the first charge, (6), (20), (24) and two more tags the bound for an option at positive $e$ is
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_0+\mathbb E[a v_q]-(1+\lambda)\mathcal B\\
 &\qquad+\lambda(D-1.5)-R_*L_iD+\lambda_2x_2+\lambda_3x_3]
 +N\Psi_\lambda(A_o(0))+2^{25}/Q_0+e2^{-38}+o(1).
 \end{aligned}                                                               \tag{25}
$$

**Meshes and endpoints.** In units of $1/Q_0$ the pool permutation has at most $2\cdot4+8\cdot16+16\cdot16+2<1024$ flag counts, including the ungrouped singletons. Even twenty units per count charged at 100 each suffice for both means, the origin counts and the ungrouped contribution, since all individual group log prices have magnitude below eight and the variational functions are 1-Lipschitz. For the remaining bounds allow 100 units for the control count and mixture, eight for rounding (23), five for (18), and ten for the other windows and rotations. Indeed the coefficient of $\chi$ in (24) has magnitude less than $e$ by the formulas above and the eight mask comparisons, and the control count errors transfer to complementary counts without division loss. Allow $53$ per use of (20), and $4\cdot53$ for each capped width replacement, since the normalized charge before (25) has width coefficients bounded by $4e$ for each $x_j$. These allowances fit $2^{25}$ units. For the first width, lose at most $e2^{-41}$ from (19) or substitute the cap endpoint within $2^{-41}$. For the latter $c_E$ is locally constant, so (24) changes by at most $4e2^{-41}$ by $R_*\le1.013$, $L_i<.3$ and $C_2-P_F<1$. These fit $e2^{-38}$.

Fix the empirical law and each discrete trial choice. In the grouped case split $D$ into $[0,.09]$ and $[.09,.24]$ so $c_E$ is affine in each. For the simple case use $[0,.24]$, and for H use $[0,.5]$. At a cap comparison use just its endpoint. In mixed bands take $(\lambda_j,x_j)$ among $(0,a_j),(\beta_j,0),(\beta_j,a_j)$. In H all four entries are zero. It suffices to take both endpoints of each remaining $D$ interval and both endpoints of the band of $e$. Indeed for $y=0,1$ the expression $NA_o(y)$ is separately convex in $e,D,x_2,x_3$ since $N f(e(1-x_3)/N)$ is a convex perspective with separately affine arguments, and the remaining terms are separately affine. The chord expression in (25) is a convex combination with fixed weights $1-x,x$ of the perspectives $N\Psi_\lambda(A_o(y))$ increasing in the argument $NA_o(y)$, plus separately affine terms. Branch conditions need not hold at extrapolated vertices. Take the continuous limit for the whole expression at zero. In band A, $p=1$ so at zero, with the mesh, the rate is at most
$$
           \phi(\phi(\phi(c)))+2^{-25}=\log(17/16)+2^{-25}<C_* .
$$

## 3.8. Five numbers per conditional comparison

At each positive vertex use the auxiliary deficit in (25). Given $U,P,W$, the first $r_U$ tests are fixed. An auxiliary test when present is charged by the variational formula of §3.5. Thus
$$
 \mathbb E[a v_q]-(1+\lambda)\mathcal B\le\mathbb E V_{UPW},\qquad
 V_{uPW}=r_u(1-W)v_q+(2-r_u)\Phi_\lambda(v_q).
$$
A repeated zero contributes twice, with its entropy counted once.

The full bucket matters here. Conditioning on $A$ can only decrease $H(W\mid P,U)$, so
$$
 H(P,W\mid U)+\lambda E_0
 \le H(P\mid U)+\lambda H(P\mid A,U)+(1+\lambda)H(W\mid P,U).
$$
Define $\mathcal L_s(X,Y)=s\log(2^{X/s}+2^{Y/s})$ for $s>0$ and $\mathcal L_0(X,Y)=\max(X,Y)$. The elementary inequality $sH(t)+(1-t)X+tY\le \mathcal L_s(X,Y)$ follows from nonnegativity of binary relative entropy or directly by differentiation.

Use five trial numbers $\lambda,b_0,b_1,g_0,g_1$ from a row below. The multiplier $\lambda$ is common throughout the corresponding vertex reduction. At the vertex itself set
$$
 b=b_0+10b_1(v_*-.45),\quad g=g_0+10g_1(v_*-.45),\qquad
 T_{uP}=\mathcal L_{1+\lambda}(V_{uP0}+g(P-1/2),\,V_{uP1}+g(1/2-P)).
$$
As $q=P+W$ is balanced, the mean added price $g(q-1/2)$ is zero. Applying $\mathcal L_{1+\lambda}$ to $W$ conditional on $U,P$ leaves the mean charge $T_{UP}$. Write $\mathcal D$ for the chosen cost table. For each $u$ take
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
 1.5+p+\lambda(D-1.5)-R_*L_iD+\lambda_2x_2+\lambda_3x_3+
 \frac{N\Psi_\lambda(A_o(0))+2^{-25}-C_*}{e}+\frac{b+Z_u}{2}<0. \tag{26}
$$
The same selected window passes (H) for every table. The tolerance in (H) is affine after multiplying by $e$.

Use cost table 0 in uncapped mixed comparisons, table 1 at the mixed cap and throughout H. M in the rows below means both mixed bands. Option $i=0$ means the simple case in M. The column cap is one only for the comparison with $\lambda=0$. All decimals specify exact rationals.

~~~
band  i   Dlo   Dhi   cap   lambda      b0          b1          g0          g1
M     0   0.00  0.24  0     0.9320158  -2.0042742   0.0559075   0.0252724  -0.7656958
M     0   0.24  0.24  1     0.0000000  -2.8021403   0.0915316   0.3189108   0.4498431
M     1   0.00  0.09  0     0.5625654  -2.3316051   0.0244918   0.1548665   0.1051575
M     1   0.09  0.24  0     0.2501053  -2.5078340   0.0701229   0.1699664   0.1040825
M     1   0.24  0.24  1     0.0000000  -2.7682095   0.0661284   0.3285185   0.1947924
M     2   0.00  0.09  0     0.5829953  -2.3218536   0.0149792   0.1250544   0.1524801
M     2   0.09  0.24  0     0.2800504  -2.5423451   0.0307351   0.2143931   0.1353462
M     2   0.24  0.24  1     0.0000000  -2.7706477   0.0627076   0.3302712   0.1925388
M     3   0.00  0.09  0     0.6395954  -2.2738487   0.0106642   0.1147300   0.1497287
M     3   0.09  0.24  0     0.4324414  -2.4506908   0.0143682   0.2627020   0.2053527
M     3   0.24  0.24  1     0.0000000  -2.7424417   0.0811683   0.2297438   0.1120970
H     0   0.00  0.50  0     0.1079860  -2.6176564   0.0216860  -0.1966622   0.1875541
H     0   0.50  0.50  1     0.0000000  -2.6724943  -0.0920754   0.0015430   0.0000532
~~~

For each positive mixed $e$ endpoint there are $(3+3\cdot5)3^2\cdot4=648$ comparisons, using $.0625$ for A and both $.0625,.0738$ for B. H gives $(2+1)\cdot4=12$ per endpoint at $.0738,.195$. At all 1,968 comparisons $.475<t_u<.916$ and the slack exceeds $.00008997$, covering $2^{-38}+10^{-10}$. Use §8's interval arithmetic. Evaluate $\mathcal L_s(X,Y)$ for $s>0$ as $Y+s\log(1+2^{(X-Y)/s})$. The exponent inside has absolute value below 40. Evaluate $2^z$ there as $((2^{z/4})^2)^2$. This proves the raw bound of (8) and completes the split.
