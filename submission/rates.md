# 3 continued. The raw rate

Normalize lengths by $h$ except within an individual group, writing $e=\ell/h$ in limits. Integer rounding and all polynomial and slot factors at bounded depth cost $o(1)$ in rates. Indeed there are polynomially many profiles and we can bound the continuations uniformly at each one before summing. Equivalently take subsequential limits of all frequencies, since the alphabets are fixed and the positive grid values of $e$ form a finite set. We account separately for the fixed meshes.

## 3.5. Entropy and widths

Write
$$
 I_0(x)=1-H(x),\quad \phi(t)=\log((1+2^t)/2),\quad
 \Phi_b(t)=(1+b)\phi(t/(1+b))
 =\max_{0\le x\le1}\{tx-(1+b)I_0(x)\}.
$$
The optimizer and derivative are $\Phi'_b(t)=1/(1+2^{-t/(1+b)})$. Thus $\Phi_b$ is increasing convex and 1-Lipschitz, decreasing weakly in $b\ge0$. This charges $t$ per zero test against a binomial deficit with multiplier $1+b$.

In A and B let $d$ now be inherited length divided by $h$, and put
$$
 D=d/e,\quad N=1-3e,\qquad m=e(1-\xi-D),\qquad n=N-m.
$$
The latter three are the tail, its ordinary pivot portion and the pool. Here $\xi=2b_s$ is both the limiting fraction of marked zero positions and the size of the label source divided by $\ell$. Use the §3.1 law of $(A,U,P,Z,J)$, $Z=(W,\Omega)$, $q=P+W$. Both $A$ and $q$ are balanced in the limit, $P\ge A$, and $J=1$ only on $q=0$ with total mass $b_s$. For each of the eighteen cells $i=(A,U,P,Z)$ on $q=0$,
$$
 |\Pr(i,J=1)-\xi\Pr(i)|\le\epsilon. \tag{18}
$$
Let $f_0=\mathbb E(2-r_U)$ and $\mathcal B=f_0-H(\Omega\mid U,P,W)$. This deficit averages $I_0(\Pr(\Omega=0\mid U,P,W))$ over the cells having an auxiliary bit, with their actual probabilities. Stars have zero cost. The first tag count and pivot filter give rate at most
$$
 e[H(P,W\mid U)-1/2-\mathcal B]-NI_0(\beta).
$$
Indeed $l/\ell\to1/2$ and the masses yield $e[H(Z\mid U)-1-f_0]-NI_0(\beta)$, to which we add $eH(P\mid U,Z)$ for the pivot. This uses the multinomial upper bound by the entropy, obtained by giving all words of the type their product probabilities.

Set $E_0=H(P,W\mid A,U,J)$ and $c_0=D_s+1/2$. We have $0\le D\le D_{\max}=.206$. Whenever $D<D_{\max}$,
$$
 D\ge c_0-E_0+\mathcal B+NI_0(\beta)/e-2^{-41}. \tag{19}
$$
To see this, $\ell^{-1}\log(M_ZM_P)$ is at most $H(P,Z\mid A,U,J)\le E_0+f_0-\mathcal B$ in the limit by conditioning. The other term of (17) uses $\ell^{-1}\log M_P$. On $J=1$ or $A=1$, $P$ is known. Else encode $q$ instead, since $W$ is given. Use trial probability $1/3$ for zero. With $y=\Pr(q=0\mid A=0)$, the resulting upper bound is
$$
 \tfrac12[(1-\xi)y\log 3+(1-y)c]+18\epsilon\log 3<.30
$$
by (18), where $c=\log(3/2)$. As $D_s-.30>D_{\max}+.07$, that term alone would allow the full cap. Subtracting the larger term from the capacity in the first width rule, allowing $2^{-41}$ for the mesh, proves (19). At $D=D_{\max}$ we will simply put the multiplier of (19) equal to zero.

Let the widths of stages 2 and 3 be $e x_j$ with $0\le x_j\le a_j$. At each stage let $\mathcal I$ sum $uI_0(y/u)$ on its tested sets in $Q_fQ_p$ with length $u$ and zero count $y$. A next grid point fails, hence its width exceeds its own deficit. Only the two chain sets change, transferring mass $z\le1/Q_0+o(1)$ to deferral, since each newly active pair moves at most one partner. Splitting off this mass increases the summed deficit by concavity. Merging it into a set of size $a$ reduces it by at most $(a+z)H(z/(a+z))\le H(z)$ by including the group indicator. At the last grid point use proximity to the cap. Thus $ex_j\ge\min(ea_j,\mathcal I)-53/Q_0$ in limits. Choose $\lambda_j=\beta_j$ from the table in §3.2 if $\mathcal I\le ea_j$, zero otherwise. The tag charge beyond $e$ uses
$$
 -\mathcal I\le -(1+\lambda_j)\mathcal I+\lambda_j e x_j+53/Q_0 . \tag{20}
$$
For the exceptional term of (F) apply this inequality to the free-row deficit alone, keeping the same multiplier, valid since this deficit is smaller. Keep $-M_0/h$ separately when $M_0$ denotes a bit count. At $\lambda_j=0$ we may replace $x_j$ by $a_j$ within mesh errors below.

## 3.6. Prices at the groups

We spell out how to use the mean count (F). Take each actual profile's continuation bound before multiplying by (F), keeping the widths and actual choices of $\lambda_j$ fixed. The profile fields suffice by the three control multiplicities of §3.3 and the other counts there. At a fixed nonzero tag and fixed guesses average the free $G$ rows first. Exactly $Q_f$ is obtained for the determined partition. Then enlarge the remaining nonnegative sum to all tags at $2^\ell$ times uniform mass. The coordinates $v_I,u,Z,v_C$ of a uniform mixed tag are independent and uniform. When $(u,Z)\ne0$ the free coefficients of $H_c$ give independent fair control tests conditional on the inputs, chain and $L_c$. Replace those tests by fair bits and extend this part to all inputs. For every fixed chain matrix the chain tests are now uniform apart from their initial forced zero by the unit subdiagonal, costing at most twice uniform mass. This unrestricted chain bound also applies directly to ordinary stages.

For the controls hold the discrepancy bits fixed and change $v_t$ to $v_t+\zeta_t$ bijectively in the sum before testing guesses. Together with $v_I$ these bits fix the type and all tested sets. At given outcomes there are $2^{r_0+r_o}$ choices off the controls and $\prod_g\binom{r_g}{z_g}$ on them with the indicated discrepancy counts. Thus this regular part of $m_\pi$ is bounded by
$$
 2^{\ell+1} Q_c Q_f Q_p\, 2^{r_0+r_o}\prod_g\binom{r_g}{z_g}. \tag{R}
$$
For ordinary stages use $Q_c=1$ and no prescribed origins. In the mixed stage also allow the exceptional input $(u,Z)=0$, of mass $2^{-M_0}$, with zero chain tests and control tests $L_cv_C$. This part retains $Q_f$, the same off-control guess factor and the actual allowed control guesses summed over uniform $v_I,v_C$ and the free entries of $L_c$. We bound its weighted contribution below. In both terms apply (20) on profiles passing the width test before dropping those restrictions to sum nonnegative charges at fixed widths and multipliers.

Use $p,\tau$ in (6) with the range table, and define
$$
 C_2=\Phi_{\lambda_2}(1),\quad U_3=\Phi_{\lambda_3}(1),\quad
 F=\Phi_{\lambda_3}(\tau),\quad D_3=U_3-F,\quad
 P_C=\Phi_{\lambda_2}(U_3),\quad P_F=\Phi_{\lambda_2}(F).
$$
Apart from $pe$, both tag lengths and the two width terms in (20), the stage-3 variational bound charges $U_3$ per incoming retained pivot flag (one bit per surviving guess) and $F$ per other flag (terminal cost $\tau$ per survivor). Write $k_j,k$ for normalized group counts, $n_q=n-\sum b_jk_j$ for the ungrouped pool size. The minimum and rotation rules bound the retained share of its flags by
$$
 t=(e(1-x_3)-k)/n_q
$$
in count up to mesh errors. Applying (20) at stage 2 to these free tests gives at most $\beta n_q f(t)$ with $f(t)=\Phi_{\lambda_2}(F+D_3 t)$ by the representative permutation. The reserve costs $P_F$ per entering flag. At the pivot a flagged chain position costs $C_2$ retained and $P_F$ deferred by (R) and (20). Flagged controls will receive $C_2$ separately.

**Group prices in bits.** At a fixed symbol and incoming flag word sum costs over flagged pool members only. The stage-3 selected member has survival price $U_3$, the others $F$. A prescribed test costs its survival price for zero, zero for one. A free test costs $\Phi_{\lambda_2}$ of its survival price by (20). Denote the sum by $V$ for ordinary groups and for S with K control. For S work in standardized order, where the two high bits are bijective in the base symbol $z$ alone, and the effective low bit is translated at fixed $z$.

For S with U control fix the standardized **effective** symbol $a$, using selection $s_S(a)$ throughout. Compute three such sums $A_0,A_1,A_2$ at (control test, discrepancy) $(0,0),(0,1),(1,0)$ respectively, using the actual input $w=a,a+1,a$ respectively in the prescribed rows. Set
$$
 G_*=\log(2^{A_0}+2^{A_1})-A_2,\qquad V=A_2+\Phi_{\lambda_2}(G_*)-C_2.
$$
Indeed summing $\binom{r_g}{z_g}$ in (R) against these prices gives $2^{|g|A_2+r_g G_*}$ for the class. Applying its deficit in (20) yields $V+C_2$ per control. This uses the same effective symbol even when the discrepancy changes the raw test inputs.

For each pivot pair with flags $o,t'$ in origin, partner order use
$$
\begin{array}{c|cc}
 V&z=0&z=1\\ \hline
 \mathrm{inactive}&o+t'C_2&t'C_2\\
 \mathrm{active}&oF+t'C_2&t'P_F .
\end{array}
$$
The origin survives exactly at $z=0$, being deferred then only if active. This accounts for the retained origin guesses in (R).

**Averaging and the exceptional input.** For each object form $Y_z=2^V$, averaging this quantity over the two effective low bits for S at each fixed $z$. Put
$$
 R=\log\operatorname{avg}_z Y_z,\qquad T=\log\max_z Y_z .
$$
The regular sum over $Q_c$ may use all types at the fixed width and multipliers, since restrictions on their selection only reduce it. This is legitimate after the bounds above at fixed profile, since the full type and count fields determine the charged counts. It gives the product average over uniform $v_I$ and independent fair effective low bits.

For the exceptional input keep the free-row bound at stage 2. The prescribed pivot origins are unchanged, and each other flagged noncontrol costs at most $1-C_2$ extra since $t-\Phi_{\lambda_2}(t)$ is increasing and the survival charges are at most one. At fixed $v_I$, split the uniform $v_C$ by its first one, including the all-zero case. Up to and including that first one the inputs are fixed with probability factor $1/2$ each and the control tests vanish. Later inputs are uniform. Their tests are independent fair bits even conditional on these inputs, by the independent entries of $L_c$ in the first-one column. For K a prescribed input contributes one summand of its regular average with the same factor $1/2$, so there is no loss. A fair K input gives its ordinary average.

For U at fixed high bits use the standardized low bit $l=0,1$ as a subscript. Set
$$
 \begin{aligned}
 a_l&=2^{A_0(l)},\quad b_l=2^{A_1(l)},\quad d_l=2^{A_2(l)},\quad
 G_l=\log((a_l+b_l)/d_l),\\
 R_t'&=\tfrac12\sum_{l=0,1}d_l2^{\Phi_t(G_l)},\qquad q_l=a_l+b_{1-l}.
 \end{aligned}
$$
Here the regular average is $R_{\lambda_2}'$, temporarily restoring $C_2$. For a fair later control the sum over all allowed guesses gives $R_0'$ since we dropped its deficit. For an input fixed to standardized bit $l$ the zero test allows both discrepancies, giving $q_l/2$ including the input probability. This uses $T_x(1)=1$.

At fixed effective symbol, changing from sum 0 to sum 1 toggles only members 0 and 1. Changing from 0 to 2 toggles just member 0, from 1 to 2 just member 1. Each costs at most $c$. Thus
$$
 q_{1-l}\ge(2/3)^2 q_l,\qquad d_0+d_1\ge(2/3)q_l,\qquad
 R_0'=(q_l+q_{1-l}+d_0+d_1)/4\ge(19/18)q_l/2 .
$$
Also $1-c\le G_l\le 1+c<1.6$. For $G\ge0$ integrate the difference of the two logistic derivatives using the slope bound $(\ln 2)/4$ on the unscaled logistic function, giving
$$
 0\le\Phi_0(G)-\Phi_t(G)\le \frac{\ln2}{8}\frac{t}{1+t}G^2 .
$$
At $t=\lambda_2\le1/2$ this loss on $G_l$ is below $.075<\log(19/18)$. Hence fixed inputs are covered and each fair U control costs at most $.075$ extra. Multiplying at fixed $v_I$, including the first-one split, therefore gives the same product of regular conditional averages up to a polynomial and an exceptional multiplier bounded by
$$
 2^{-C_2 M_0+.075k_S}\le 2^{-.023\ell}
$$
since $M_0\ge.171\ell$, $k_S\le.829\ell$ and $C_2\ge1/2$. This calculation makes no restriction on the density of uncertain controls.

After low-bit averaging the product of $Y_z$ depends only on the base type. By (K), summing over the polynomially many types costs at most
$$
 S(h)\big[2^{\sum R}+\operatorname{poly}(h)2^{\sum T-dh}\big]. \tag{21}
$$
The sums here are in individual bits. The uniform term factors over the blocks and the other term uses their separate maxima. No independence of the blocks of $Mv_I$ is assumed.

**Finite bounds.** At fixed entering symbols, active statuses and K or U status, average $R,T$ over independent incoming member flags of probability $\beta$. This is justified in the sums by the representative permutation and mesh errors. For S the standardized order permutes these flags. The means for pivot pairs are as follows. For inactive pairs they are $\beta(c+C_2),\beta(1+C_2)$. For active pairs the $R$ mean is $\beta[(1-\beta)r_0+\beta r_1]$ by enumerating the four flag words, with
$$
 r_0=\phi(F)+\log((2^{C_2}+2^{P_F})/2),\quad
 r_1=\log((2^{F+C_2}+2^{P_F})/2),\quad
 r_P=\max(r_0,.42r_0+.58r_1).
$$
Use $\beta r_P$ since paired cases have $\beta\le.58$. The active $T$ mean is $\beta(F+C_2)$. Both $T$ means exceed the respective bounds on $R$ by at most $\beta\sigma_P$, since $1-c<\sigma_P$ and $F+C_2<r_P+\sigma_P$.

For pool groups use $j=2,4,K,U$, the last two referring to control status on S ($b_K=b_U=4$). Put $R_*=1+.013\mathbf1_{\lambda_3=0}$, $B_j=b_jP_F+f'(0)$. For $\beta\le.58$ the means satisfy
$$
 \bar R\le\beta(B_j-R_*r_j),\qquad
 \bar T\le\beta(B_j-R_*r_j+\sigma_j). \tag{22}
$$
To check, use both choices of each $\lambda_j$, every $x$ on ordinary groups and standardized order on S, separately for K and U. For $Z=R,T$ start with the $b_j$ coefficients $(b_j/a)\operatorname{avg}_{|F'|=a}Z(F')$, $a=1,\ldots,b_j$, for flagged sets $F'$. The empty set costs zero. Cancelling one power of $\beta$ gives $\bar Z/\beta$ as their expectation at binomial index $(b_j-1,\beta)$ from zero. Check the first coefficient and replace adjacent entries $u,v$ by $.42u+.58v$ repeatedly until empty. These tests suffice by first retaining trials with probability $\beta/.58$, then succeeding at $.58$ and conditioning on the retained number. The minimum coefficient slacks exceed $.0000047,.0000066$ respectively. These numbers and all mask comparisons use §8's arithmetic.

Set $t_0=e(1-x_3)/n$. Then $0\le t\le t_0\le1/4$ since $n\ge4e$ and $b_j\le4$. Convexity gives
$$
 n_q[f(t)-f(0)]\le(n-k/t_0)[f(t_0)-f(0)]
 \le n[f(t_0)-f(0)]-k f'(0).
$$
Use continuity at zero. Thus the ungrouped charge plus the $\beta B_j$ terms cost at most $\beta n f(t_0)$. By the two control-window counts, the sum of the K and U coefficients gives the mixtures in (A) up to a mesh error. This only uses sums, with no division by actual group counts. The dimension constraint in (A) covers the $\sigma_j$ and $\sigma_P$ differences in the second term of (21). Both terms therefore save at least $R_*\beta\sum_{j=2,4,L,T}r_jk_j$ from the pool charge up to errors.

## 3.7. Paying for control positions from two sources

Use option 0 for $D<.022$ with $L_0=0$ and $Q_0^{\rm opt}(D,x)=0$ for the two price coefficients. Below $Q_i^{\rm opt}$ is unrelated to the mesh $Q_0$. In the paired case put $d'=e(D-\sigma_P\beta a_2)$, nonnegative in the limit by the eligibility test. For a dimension price $l\ge0$ write
$$
 \begin{aligned}
 Z(l)&=\max(0,r_2-l\sigma_2,r_4-l\sigma_4),\\
 P_l(x)&=(1-x)(r_K-l\sigma_K)+x(r_U-l\sigma_U).
 \end{aligned}
$$
In the continuous relaxation of (A) the maximum reward equals the minimum over $l\ge0$ of
$$
 l d'+e\beta\left[(1-a_3)Z(l)+\xi(P_l(\chi)-Z(l))_+
       +(\eta_*-D-\xi)(P_l(\beta)-Z(l))_+\right],
$$
with positive part denoted by a subscript $+$. Indeed at a given price use ordinary groups or none at the best net rate $Z(l)$. For each control source replace up to its entire capacity if its net rate is better. Both replacements fit since $\eta_*-D<1-a_3$. Supporting lines on the upper boundary of the polygon of costs and rewards (allowing unused dimension) give the stated equality, also when the budget is zero. Equivalently this is finite linear programming duality. At $\beta=0$ the minimum is zero. Rounding the four counts down to their grids loses at most $4/Q_0+o(1)$, since the coefficients are below one. Integer floors or a vanishing budget perturbation also cost only $o(1)$ by the bounded piecewise linear rates, using the actual normalized quantities before passing to limits.

For $l\in[0,.46]$ drop the positive part on the label term, keeping its signed argument. In the ordinary-control term use $P_l(.58)$ in place of $P_l(\beta)$. This decreases the bound since $\beta\le.58$ and $P_l$ decreases. Indeed $0<r_K-r_U+l(\sigma_U-\sigma_K)<.146$. Let $(r_T^*,\sigma_T^*)=.42(r_K,\sigma_K)+.58(r_U,\sigma_U)$. Use
$$
 \begin{aligned}
 L_1&=0,\quad L_2=(r_4-r_T^*)/(\sigma_4-\sigma_T^*),\quad
 L_3=(r_4-r_2)/(\sigma_4-\sigma_2),\\
 L_4&=r_2/\sigma_2,\quad L_5=r_T^*/\sigma_T^*,\quad L_6=L_7=.46 .
 \end{aligned}
$$
In both ranges $0<L_2<L_3<L_4<L_5<.46$, $r_2<r_T^*<r_4$ and $\sigma_2<\sigma_T^*<\sigma_4$ by rational comparison. Thus $Z$ and $\max(Z,P_l(.58))$ are affine between these breakpoints. For $i=1,\ldots,6$ set
$$
 Q_i^{\rm opt}(D,x)=(1-a_3)Z(L_i)+\xi(P_{L_i}(x)-Z(L_i))
  +(\eta_*-D-\xi)(P_{L_i}(.58)-Z(L_i))_+ .
$$
For $l\ge.46$ drop all the nonnegative terms apart from $l d'\ge.46d'$, giving option 7 with $Q_7^{\rm opt}=0$. Minimizing on the pieces, the guaranteed reward is therefore at least
$$
 \min_{i=1,\ldots,7}\{ L_i d'+e\beta Q_i^{\rm opt}(D,\chi)\} \tag{23}
$$
up to rounding. This last step uses affine prices in $l$ at **fixed** $D,\beta,\chi$.

Write $s_L,s_R$ for normalized initial flag counts in the label and reserve. For the two test sites put
$$
 a=r_U\mathbf1_{W=0}+\mathbf1_{\Omega=0},\qquad x=\mathbb E[a\mathbf1_{q=0}]\in[0,1].
$$
A star contributes zero to $a$. Use $A_o(x)$ below, reserving $A$ without a subscript for the anchor. For an applicable option put
$$
 \begin{aligned}
 J_d&=\begin{cases}(C_2-P_F)x_2&i=0,\\
 (C_2-c)a_2+(c+C_2-r_P)x_2-R_*L_i\sigma_Pa_2&i>0,\end{cases}\\
 NA_o(x)&=mC_2-eJ_d+n f(t_0)-eR_*Q_i^{\rm opt}(D,x).
 \end{aligned}
$$
Then the variable charge after the first pivot is at most the maximum of
$$
 N\beta A_o(x)+C_2s_L+P_Fs_R-eR_*L_i D . \tag{24}
$$
Indeed the ordinary pivot charges divided by $\beta$ in the paired case total
$(m-2ea_2)C_2+e(a_2-x_2)(c+C_2)+ex_2r_P$ before the dimension reservation. For simple pivots they give $mC_2-e(C_2-P_F)x_2$. These count estimates restore $C_2$ for every U, including the ordinary controls by their window bound.

By (18), $s_L/e$ and $s_R/e$ differ from $\xi x$ and $\mathbb E a-\xi x$ respectively by at most $36\epsilon$. Thus $|\chi-x|\le36\epsilon/\xi$. The price change from use of $x$ in (24) costs at most $36\epsilon e R_*\cdot .146$ since the label term has factor $\xi$. Here and below use limiting counts.

For each option take a number $\lambda\in(0,1)$ if $D<D_{\max}$, and zero otherwise. Add the slack of (19) times $e\lambda$ when it applies. In either case the terms in tail density combine as
$$
 N[\beta A_o(x)-(1+\lambda)I_0(\beta)]\le N\Phi_\lambda(A_o(x)).
$$
**Large densities.** If $D\ge.022$ and $\beta>.58$, the algorithm uses the simple pivot. For the comparison use option 1 of (24) at the same widths. Relative to this price the actual extra charge divided by $e\beta$ is
$$
 R_* Q_1^{\rm opt}(D,x)+(C_2-c)a_2+(c+P_F-r_P)x_2<.100
$$
apart from the indicated incidence error. This follows by subtraction from the simple cost. Check at $x=0$ where $Q_1^{\rm opt}$ is largest and at both ends of $x_2$ for all mask pairs. No groups need to exist at that density. For option 1, $A_o(x)<.192$ by the vertices below, so the optimizing density is below $.534$. The second derivative gives slack at least $2N(\beta-.534)^2/\ln2$. Divided by $\beta$ this increases above $.58$, where already $2\cdot.777\cdot.046^2/\ln2>.0047>.0741\cdot.58\cdot.100$. Hence the extra charge is covered before any extrapolation.

**Combining label and reserve.** Include the first charge, (6), (20), (24) and the two further tags. Apart from the errors below the bound for an option is
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_0-(1+\lambda)\mathcal B
 +\lambda(D-c_0)-R_*L_iD+\lambda_2x_2+\lambda_3x_3]\\
 &\qquad+C_2s_L+P_Fs_R+N\Phi_\lambda(A_o(x)).
 \end{aligned}
$$
Use the chord on $0\le x\le1$ since $A_o$ is affine in $x$. Define
$$
 v_0=\xi C_2+(1-\xi)P_F+\frac Ne[\Phi_\lambda(A_o(1))-\Phi_\lambda(A_o(0))],
 \qquad v_1=P_F.
$$
Using (18) now gives the following bound for a positive point.
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_0+\mathbb E[a v_q]-(1+\lambda)\mathcal B
 +\lambda(D-c_0)-R_*L_iD+\lambda_2x_2+\lambda_3x_3]\\
 &\quad+N\Phi_\lambda(A_o(0))+2^{25}/Q_0+e2^{-40}+o(1).
 \end{aligned}\tag{25}
$$

**Meshes.** In units $1/Q_0$ allow nine per permutation count for at most $2\cdot4+8\cdot16+16\cdot16+4\cdot4+4=412$ counts. Even 100 times each such error suffices for the two means, ordinary charge and ungrouped counts since all individual charges have magnitude below eight and the variational functions are 1-Lipschitz. The two control windows and status mixture need at most 100 more units, since each excess group changes either charge by at most 16. No error is divided by a small class size. Allow eight for rounding in (23) including its multiplier, two for the third pivot window and rotation, and $53$ per use of (20) plus $4\cdot53$ per capped width replacement by $|c+C_2-r_P|<2$ and $0<D_3<1$. These fit $2^{25}$ units. The first width mesh and incidence errors fit $e2^{-40}$.

**Vertices.** Fix the empirical law and each discrete price choice. Use endpoints of the range for $e$, endpoints of $[0,.022]$ for option 0 and $[.022,D_{\max}]$ for other uncapped comparisons, the single point $D=D_{\max}$ for capped comparisons, and $(\lambda_j,x_j)$ among $(0,a_j),(\beta_j,0),(\beta_j,a_j)$. Branch conditions need not hold at extrapolated points. The functions $NA_o(0)$ and $NA_o(1)$ are separately convex in $e,D,x_2,x_3$ since $nf(e(1-x_3)/n)$ is a convex perspective with separately affine arguments, and all other terms are separately affine including $eQ_i^{\rm opt}$. At every positive vertex these satisfy $NA_o(j)<.207N$ for $j=0,1$ and $NA_o(j)<.192N$ on option 1, so the bound extends to every $x\in[0,1]$. For the zero endpoint $p=1$, $A_o(j)=P_F<.18$. The chord form of (25) is a convex combination of perspectives $N\Phi_\lambda(A_o(j))$, each increasing in the second argument $NA_o(j)$, plus separately affine terms. This proves the reduction to vertices, taking the continuous limit for the combined expression at zero. There with the mesh it is at most $\phi(\phi(\phi(c)))+2^{25}/Q_0=\log(17/16)+2^{-25}<C_*$.

## 3.8. Finite price comparisons

At each positive vertex use the remaining auxiliary deficit in (25). Conditional on $(U,P,W)$, the first $r_U$ tests are fixed and the other test, when present, is charged by the variational formula of §3.5. Thus
$$
 \mathbb E[a v_q]-(1+\lambda)\mathcal B\le\mathbb E V_{UPW},\qquad
 V_{uPW}=r_u(1-W)v_q+(2-r_u)\Phi_\lambda(v_q).
$$
The repeated test contributes twice for zero, but its entropy was counted only once.

Use one row $(\mathcal D,\lambda,b',g')$ per range and option, with a common row within each range for all cap comparisons. For uncapped rows let $f_j(i)$ be minus the log probability of $i$ at trial one-probability $t_j\in(10^{-6},1-10^{-6})$. Set
$$
 G_0=(1-\xi\mathbf1_{q=0})f_{4A+U}(q)+(1-A)f_{8+2U+q}(P).
$$
Then $E_0\le\mathbb E G_0+360\epsilon$. Use the chain rule in $q,P$. Marking fixes $q=0$. For unmarked positions apply cross-entropy given $A,U$ and use (18) on at most eighteen cells each of price below 20. Drop conditioning on $J$ when charging $P$ given $A,U,q$, and use that $A=1$ forces $P=1$. Set $G_0=0$ for a cap row, where $\lambda=0$ and no entropy bound is needed.

At fixed $u,P,W$ put
$$
 M_{uPW}=\max_{A\le P}\{-\mathcal D(A,u)+\lambda G_0+b'(2A-1)+g'(q-1/2)\}.
$$
The balanced terms have mean zero. Conditional on $U=u$, apply the log sum bound for entropy plus mean charge on $P,W$. Subtracting $e\mathbb E\mathcal D(A,U)$ in (25) therefore requires only
$$
 1.5+p+\lambda(D-c_0)-R_*L_iD+\lambda_2x_2+\lambda_3x_3+
 \frac{N\Phi_\lambda(A_o(0))+2^{-25}-C_*}{e}
 +\log\sum_{P,W}2^{M_{uPW}+V_{uPW}}<0. \tag{26}
$$
All comparisons have slack above $.00004$, covering $2^{-40}+360\epsilon+10^{-10}$. The tolerance in (H) is affine after multiplication by $e$. This proves (8) throughout the mixed ranges.

**Mixed certificate.** For rows 0 through 7 use the corresponding option at its two $D$ endpoints. Row 8 covers options 1 through 7 at the cap. Use cost indices $4,0,0,1,2,2,4,4,3$ in this order in both ranges. Every admissible table passes (H) for all costs. Below each row gives the range, row number, $\lambda,b',g'$ and for uncapped rows the sixteen $t_j$ in order from zero.
~~~
A 0 0.9990000 1.0513128 0.2546886 0.691005752 0.712446006 0.699901681 0.654742980 0.754167111 0.776967935 0.738029626 0.755953277 0.334325440 0.402211405 0.229596238 0.261549280 0.429966856 0.477285281 0.065125190 0.085728691
A 1 0.2237907 0.6577683 0.2198937 0.688306071 0.638894308 0.693809996 0.636503039 0.755285442 0.783397292 0.760527177 0.782790168 0.207993136 0.250088905 0.019230557 0.028605513 0.389595396 0.467589846 0.000258278 0.000470873
A 2 0.2382030 0.6681905 0.1890134 0.684138538 0.639927714 0.698802658 0.631656442 0.751100959 0.813539720 0.762585222 0.778796711 0.214371805 0.257534181 0.028700249 0.035903602 0.386353355 0.461298798 0.000058988 0.000079229
A 3 0.3018690 0.6979826 0.2114810 0.686541693 0.642054744 0.699585665 0.633853179 0.750910008 0.782986824 0.761003899 0.778082925 0.232042177 0.276835124 0.041159130 0.060303730 0.387944559 0.460110690 0.000423729 0.000628532
A 4 0.4686738 0.7808029 0.2685670 0.691773319 0.646215688 0.714520262 0.640233938 0.750069342 0.776588949 0.750409321 0.776235584 0.265602581 0.311736074 0.089077446 0.129204647 0.411511030 0.458895890 0.006108898 0.008862829
A 5 0.5683997 0.8405039 0.2270179 0.686501951 0.646736723 0.696878399 0.634984188 0.742132120 0.787428352 0.749255327 0.768333924 0.287292626 0.334374031 0.113086008 0.166471015 0.406329865 0.469346057 0.012613089 0.018123596
A 6 0.6669315 0.8807649 0.3229622 0.695307646 0.660721007 0.705600409 0.638237070 0.747858674 0.776017911 0.751869800 0.772437500 0.296378715 0.342426813 0.140558970 0.193144393 0.394126641 0.457723638 0.024681080 0.035096089
A 7 0.6669063 0.8711586 0.1822955 0.681177822 0.643227560 0.696281658 0.640846581 0.737232968 0.779960257 0.742205464 0.760451461 0.302025384 0.351755630 0.142160122 0.206230833 0.416905953 0.472813505 0.025380904 0.035100201
A 8 0 0.5161929 0.1605718
B 0 0.9990000 1.0509350 0.2545863 0.692405581 0.718265474 0.699079950 0.654488752 0.758367319 0.782139070 0.738760126 0.756578877 0.333858719 0.402456971 0.227186294 0.261978227 0.429294547 0.478570119 0.065078046 0.085877979
B 1 0.2248144 0.6585156 0.1899605 0.684511867 0.634087361 0.700297694 0.631609872 0.752584294 0.781470378 0.765130154 0.780849639 0.208347172 0.251108756 0.019440387 0.029113211 0.388750930 0.465736429 0.000290119 0.000527467
B 2 0.2433282 0.6723015 0.1410095 0.677042206 0.641351876 0.692732611 0.624314634 0.746085903 0.810098563 0.757644638 0.774712020 0.215718377 0.260342890 0.025950668 0.039461165 0.384410424 0.459889196 0.000065979 0.000095456
B 3 0.3028257 0.6992203 0.1730174 0.681833948 0.633286854 0.695080753 0.628045205 0.747296962 0.776491770 0.757618618 0.775296861 0.231690395 0.277037796 0.041033595 0.060667824 0.386682808 0.459675533 0.000431011 0.000643727
B 4 0.4632891 0.7757553 0.2663973 0.690850564 0.649884758 0.703511015 0.611001661 0.750794343 0.779293944 0.759869012 0.782038593 0.265174802 0.312646752 0.088045962 0.125696843 0.405398153 0.474197665 0.010079102 0.014260990
B 5 0.5482587 0.8289318 0.2251156 0.684698553 0.640931283 0.696335259 0.634322670 0.743235539 0.785660427 0.750867243 0.769689352 0.282270482 0.331136261 0.120610704 0.167596464 0.404584708 0.470163002 0.011097922 0.016037744
B 6 0.6693373 0.8811449 0.3213783 0.693877201 0.660447139 0.702497833 0.645978230 0.748207231 0.776273725 0.756726692 0.773827647 0.296685161 0.344436625 0.141264932 0.194393305 0.399869734 0.466998199 0.024774655 0.035155168
B 7 0.6654335 0.8703297 0.1816830 0.682377601 0.641981103 0.695242871 0.640371211 0.738021820 0.780165816 0.743088039 0.761260458 0.301888523 0.352873363 0.141290897 0.205037211 0.415798692 0.474048674 0.025182584 0.034950978
B 8 0 0.5163217 0.1390621
~~~
For (26) use all three mask and width choices per step, $.0624$ for A and both $.0624,.0741$ for B. For each option and endpoint pair compute the sixteen maxima $M_{uPW}$, $A_o$ at zero and one, the four cell prices per symbol and finally the four log sums. This gives $(8\cdot2+7)3^2\cdot4=828$ comparisons per positive $e$, hence 2,484 overall. The least slacks exceed $.0003269$ in A and $.00004381$ in B by §8's arithmetic.

**Range H.** Use cost table 5. Put $\rho=1-2H(P\mid A,U)\in[0,1]$ by balance and $P\ge A$. Section 3.1 gives inherited length at least $e\rho/2-e2^{-41}$. With $\beta$ the first suffix flag fraction the first charge is $e/2+eH(P\mid U)-(1-e)I_0(\beta)$. Use $p=0$ in (6). Each incoming flag to stage 3 costs $c$, and at stage 2 each costs $c$ in the pivot and $\phi(c)$ outside by the same binomial bound. The minimum window at step 2, the inherited lower bound and maximization over $\beta$ therefore give
$$
 e[2.5+H(P\mid U)]+T(e,\rho)+2^{-25}+e2^{-41}+o(1),\qquad
 T(e,\rho)=(1-e)\phi\left(\frac{c(e-e\rho/2)+(1-2e+e\rho/2)\phi(c)}{1-e}\right).
$$
Use separate convexity in $e,\rho$. At each endpoint put $\Gamma=(T(e,0)-T(e,1))/e$ and interpolate in $\rho$, giving the upper bound $T(e,0)-e\Gamma\rho$. For trial one-probabilities $t_u$ put $v_u=-\log(1-t_u)$, $w_u=-\log t_u$ and
$$
 Z_{1u}=w_u,\qquad Z_{0u}=v_u+2\Gamma\log(1+2^{(w_u-v_u)/(2\Gamma)}).
$$
Cross-entropy on $P$ given $U$, then the binary log sum at $A=0$ for the extra entropy $2\Gamma H(P\mid A,U)$, give after subtracting the cost
$$
 2.5-\Gamma+\tfrac12\sum_{a=0,1}\max_u(Z_{au}-\mathcal D(a,u))
 +(T(e,0)+2^{-25}-C_*)/e<0 .
$$
The endpoint trials are
~~~
E       q0           q1           q2           q3
.0741   .543156692   .665603653   .509261146   .890719298
.195    .543223470   .665685485   .509323757   .890828807
~~~
Here each $q_u$ in the table gives $t_u$. Both endpoints satisfy $.07<\Gamma<.08$ and the respective slacks exceed $.0001499$ and $.68924$. For powers in this test halve the exponent and square as in §8. Thus (H) and interpolation prove (8).
