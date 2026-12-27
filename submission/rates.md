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

In A and B put $D=d/e$ for normalized inherited length $d$, and
$$
 N=1-2e,\qquad m=e(g-D),\qquad n=N-m.
$$
These are the whole tail, its ordinary pivot portion and the pool. Use the empirical law of $(A,U,P,W,J)$ from §3.1, with $q=P+W$. Both $A$ and $q$ are balanced in the limit, $P\ge A$, and $J=1$ only on $q=0$ with total mass $b_s$. On each of twelve cells $i=(A,U,P,W)$ with $q=0$,
$$
 |\Pr(i,J=1)-\xi\Pr(i)|\le\epsilon. \tag{18}
$$
The first tag count and raw pivot test give rate at most
$$
 e[H(P,W\mid U)-1/2]-NI_0(\beta).
$$
Indeed $l/\ell\to1/2$, the two factors $Q_U,Q_o$ contribute $e[H(W\mid U)-1]-NI_0(\beta)$ and the pivot adds $eH(P\mid U,W)$. A pivot fixes its own label. Here conditional entropy is averaged over the conditioning variable, with empty cells contributing zero.

Put $E_0=H(P,W\mid A,U,J)$, $E_1=gH(P\mid A,U,W,J=0)$, $c_s=D_s+(1-s)/2$ for $s=0,1$. At least one $s$ satisfies
$$
 0\le D\le D_s,\qquad
 D\ge c_s-E_s+(1-s)NI_0(\beta)/e-2^{-41}. \tag{19}
$$
Indeed $\ell^{-1}\log M_3\le E_1$ and $\ell^{-1}\log(M_1M_2M_3)\le E_0$ in limits by the entropy chain rule and $P=W$ on $J=1$. Subtract the larger bound in (17) from the capacity, allowing the first width mesh. Fix this $s$ on the actual profile.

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
 2^{-C_2 M_0+.075k_S}\le 2^{-.021\ell}
$$
since $M_0\ge.1678\ell$, $k_S\le.8322\ell$ and $C_2\ge1/2$ (and in range B, $M_0\ge.1734\ell$, $k_S\le.8266\ell$). This calculation makes no restriction on the density of uncertain controls.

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
Use $\beta r_P$ for this price when $\beta\le.58$. For larger $\beta$ add $.012\beta$ per active pair, since $r_1<r_P+.012$ in all masks. The active $T$ mean is $\beta(F+C_2)$. Both $T$ means exceed the respective bounds on $R$ by at most $\beta\sigma_P$, since $1-c<\sigma_P$ and $F+C_2<r_P+\sigma_P$.

For pool groups use $j=2,4,K,U$, the last two referring to control status on S ($b_K=b_U=4$). Put $R_*=1+.013\mathbf1_{\lambda_3=0}$, $B_j=b_jP_F+f'(0)$. For $\beta\le.58$ the means satisfy
$$
 \bar R\le\beta(B_j-R_*r_j),\qquad
 \bar T\le\beta(B_j-R_*r_j+\sigma_j). \tag{22}
$$
On the full interval add $.034$ inside both parentheses. To check, use both choices of each $\lambda_j$, every $x$ on ordinary groups and standardized order on S, separately for K and U. For $Z=R,T$ start with the $b_j$ coefficients $(b_j/a)\operatorname{avg}_{|F'|=a}Z(F')$, $a=1,\ldots,b_j$, for flagged sets $F'$. The empty set costs zero. Cancelling one power of $\beta$ gives $\bar Z/\beta$ as their expectation at binomial index $(b_j-1,\beta)$ from zero. Check the first coefficient and replace adjacent entries $u,v$ by $.42u+.58v$ repeatedly until empty. These tests suffice by first retaining trials with probability $\beta/.58$, then succeeding at $.58$ and conditioning on the retained number. The minimum short coefficient slacks exceed $.0000048,.0000067$ respectively. Check also the original coefficients with the full-interval allowance. The slack there exceeds $.0014$. These numbers and all mask comparisons use §8's arithmetic.

Set $t_0=e(1-x_3)/n$. Then $0\le t\le t_0\le1/4$ since $n\ge4e$ and $b_j\le4$. Convexity gives
$$
 n_q[f(t)-f(0)]\le(n-k/t_0)[f(t_0)-f(0)]
 \le n[f(t_0)-f(0)]-k f'(0).
$$
Use continuity at zero. Thus the ungrouped charge plus the $\beta B_j$ terms cost at most $\beta n f(t_0)$. By the two control-window counts, the sum of the K and U coefficients gives the mixtures in (A) up to a mesh error. This only uses sums, with no division by actual group counts. The dimension constraint in (A) covers the $\sigma_j$ and $\sigma_P$ differences in the second term of (21). Both terms therefore save at least $R_*\beta\sum_{j=2,4,L,T}r_jk_j$ from the pool charge up to errors.

## 3.7. Paying for control positions from two sources

Use option 0 in the simple case with $L_0=0$ and $Q_0^{\rm opt}(D,x)=0$ for the two price coefficients. Below $Q_i^{\rm opt}$ is unrelated to the mesh $Q_0$. In the paired case put $d'=e(D-\sigma_P\beta a_2)$, nonnegative in the limit by the eligibility test. For a dimension price $l\ge0$ write
$$
 \begin{aligned}
 Z(l)&=\max(0,r_2-l\sigma_2,r_4-l\sigma_4),\\
 P_l(x)&=(1-x)(r_K-l\sigma_K)+x(r_U-l\sigma_U).
 \end{aligned}
$$
In the continuous relaxation of (A) the maximum reward equals the minimum over $l\ge0$ of
$$
 l d'+e\beta\left[(1-a_3)Z(l)+b_s(P_l(\chi)-Z(l))_+
       +(\eta_*-D-b_s)(P_l(\beta)-Z(l))_+\right],
$$
with positive part denoted by a subscript $+$. Indeed at a given price use ordinary groups or none at the best net rate $Z(l)$. For each control source replace up to its entire capacity if its net rate is better. Both replacements fit since $\eta_*-D<1-a_3$. Supporting lines on the upper boundary of the polygon of costs and rewards (allowing unused dimension) give the stated equality, also when the budget is zero. Equivalently this is finite linear programming duality. At $\beta=0$ the minimum is zero. Rounding the four counts down to their grids loses at most $4/Q_0+o(1)$, since the coefficients are below one. Integer floors or a vanishing budget perturbation also cost only $o(1)$ by the bounded piecewise linear rates, using the actual normalized quantities before passing to limits.

For $l\in[0,.46]$ drop the positive part on the label term, keeping its signed argument. In the ordinary-control term use $P_l(.54)$ in place of $P_l(\beta)$. This replacement is conservative for $\beta\le.54$ since $P_l$ decreases. Otherwise the possible overestimate in reward is at most
$$
 e\beta(\eta_*-D-b_s)\cdot .145(\beta-.54)
$$
by $0<r_K-r_U+l(\sigma_U-\sigma_K)<.145$. Let $(r_T^*,\sigma_T^*)=.46(r_K,\sigma_K)+.54(r_U,\sigma_U)$. Use
$$
 \begin{aligned}
 L_1&=0,\quad L_2=(r_4-r_T^*)/(\sigma_4-\sigma_T^*),\quad
 L_3=(r_4-r_2)/(\sigma_4-\sigma_2),\\
 L_4&=r_2/\sigma_2,\quad L_5=r_T^*/\sigma_T^*,\quad L_6=L_7=.46 .
 \end{aligned}
$$
In both ranges $0<L_2<L_3<L_4<L_5<.46$, $r_2<r_T^*<r_4$ and $\sigma_2<\sigma_T^*<\sigma_4$ by rational comparison. Thus $Z$ and $\max(Z,P_l(.54))$ are affine between these breakpoints. For $i=1,\ldots,6$ set
$$
 Q_i^{\rm opt}(D,x)=(1-a_3)Z(L_i)+b_s(P_{L_i}(x)-Z(L_i))
  +(\eta_*-D-b_s)(P_{L_i}(.54)-Z(L_i))_+ .
$$
For $l\ge.46$ drop all the nonnegative terms apart from $l d'\ge.46d'$, giving option 7 with $Q_7^{\rm opt}=0$. Minimizing on the pieces, the guaranteed reward is therefore at least
$$
 \min_{i=1,\ldots,7}\{ L_i d'+e\beta Q_i^{\rm opt}(D,\chi)\} \tag{23}
$$
apart from the indicated losses. This last step uses affine prices in $l$ at **fixed** $D,\beta,\chi$.

Write $s_L,s_R$ for normalized initial flag counts in the label and reserve. Let $x=2\Pr(P=W=0)\in[0,1]$. Use $A_o(x)$ below, reserving $A$ without a subscript for the anchor. For an applicable option put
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

By (18), $s_L,s_R$ are within $4e\epsilon$ of $e\xi\Pr(P=W=0)$ and $e[(1-\xi)\Pr(P=W=0)+\Pr(P=1,W=0)]$ respectively. There are four contributing cells since $P=0$ forces $A=0$. Thus $|\chi-x|\le4\epsilon/b_s$. The change from using $x$ instead of $\chi$ in (24) is at most $4\epsilon e R_*\cdot .145$ since the label term has factor $b_s$. These estimates are covered by the incidence allowance.

For each option and case $s$, choose $0<\lambda<1$ as supplied below. Add the nonnegative slack of (19) times $e\lambda$. The terms depending on the original tail density combine as
$$
 N[\beta A_o(x)-(1+\mu)I_0(\beta)],\qquad \mu=(1-s)\lambda .
$$
Their maximum $N\Phi_\mu(A_o(x))$ is reached at $\beta_*<.536$, since $A_o(x)<.207$ by the vertex checks below. The gap is at least $2N(\beta-\beta_*)^2/\ln2$ by the second derivative.

* In a paired case with $.54<\beta\le.58$, the only extra loss is the ordinary-control replacement in (23) times $R_*$. It costs at most $.0024(\beta-.54)$ since $.074\cdot.58\cdot1.013\cdot .380\cdot.145<.0024$. This fits the gap by $(\beta-.536)^2\ge4\cdot .004(\beta-.54)$ and $N\ge.85$.
* For paired $\beta>.58$, the total added loss is at most
$$
 .074[\,.034\cdot.89+.012\cdot.087+1.013\cdot .380\cdot.145\cdot.46\,]
 <.00417
$$
by the full-interval comparisons and $\eta_*-D-b_s\le.380$. The gap exceeds $.00474$.
* If the simple case has $D>.022$, the eligibility test implies $D\le\sigma_P\beta a_2$ and $\beta>.58$ since $.58\sigma_Pa_2<.022$. Use $D=.022$ in its price. Decreasing $D$ can only increase $NA_o$ at fixed $e>0$, by its derivative $e[-C_2+f(t_0)-t_0 f'(t_0)]<0$ using $C_2>.56$, $f(t_0)<.22$ (substitute $e<.075,n>.80$). The remaining increase needed to cover the original larger width is at most $.074(\sigma_P\cdot.087-.022)<.00106$ from $e\lambda D$, within the gap at the substituted width.

These uses of the density gap precede extrapolation to other vertices. Zero-measure limiting cases follow by continuity.

**The cost of the two label cases.** Combine the first charge with (6), (20) and (24), including the two further tag lengths. At a positive point $e$, the maximum over the applicable options is bounded by the maximum of
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_s
 +\lambda(D-c_s)-R_*L_iD+\lambda_2x_2+\lambda_3x_3]\\
 &\quad+C_2s_L+P_F s_R+N\Phi_\mu(A_o(x))+2^{25}/Q_0+e2^{-40}+o(1).
 \end{aligned}
$$
The function $A_o$ is affine in $x$. Use the chord of $\Phi_\mu(A_o(x))$ on $[0,1]$. Since $x=2\Pr(P=W=0)$ this adds one term only to the price of cell 00 in the following equivalent upper bound, using (18) and the same error allowance. Write
$$
 \begin{aligned}
 V_{00}&=\xi C_2+(1-\xi)P_F+\frac{2N}e[\Phi_\mu(A_o(1))-\Phi_\mu(A_o(0))],\\
 V_{10}&=P_F,\qquad V_{01}=V_{11}=0.
 \end{aligned}
$$
The resulting price upper bound for an option is
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_s+\mathbb E V_{PW}
 +\lambda(D-c_s)-R_*L_iD+\lambda_2x_2+\lambda_3x_3]\\
 &\quad+N\Phi_\mu(A_o(0))+2^{25}/Q_0+e2^{-40}+o(1).
 \end{aligned}\tag{25}
$$

**Meshes.** In units $1/Q_0$ allow nine per permutation count for at most $2\cdot4+8\cdot16+16\cdot16+4\cdot4+4=412$ counts. Even 100 times each such error suffices for the two means, ordinary charge and ungrouped counts since all individual charges have magnitude below eight and the variational functions are 1-Lipschitz. The two control windows and status mixture need at most 100 more units, since each excess group changes either charge by at most 16. No error is divided by a small class size. Allow eight for rounding in (23) including its multiplier, two for the third pivot window and rotation, and $53$ per use of (20) plus $4\cdot53$ per capped width replacement by $|c+C_2-r_P|<2$ and $0<D_3<1$. These fit $2^{25}$ units. The first width mesh and incidence errors fit $e2^{-40}$.

**Vertices.** Fix the empirical law and each discrete price choice. Use endpoints of the range for $e$, endpoints of $[0,.022]$ for option 0 and $[.022,D_s]$ otherwise for $D$, and $(\lambda_j,x_j)$ among $(0,a_j),(\beta_j,0),(\beta_j,a_j)$. Branch conditions need not hold at extrapolated points. The functions $NA_o(0)$ and $NA_o(1)$ are separately convex in $e,D,x_2,x_3$ since $nf(e(1-x_3)/n)$ is a convex perspective with separately affine arguments, and all other terms are separately affine including $eQ_i^{\rm opt}$. At every positive vertex these satisfy $NA_o(j)<.207N$ for $j=0,1$, so the bound extends to every $x\in[0,1]$. For the zero endpoint $p=1$, $A_o(j)=P_F<.207$. The chord form of (25) is a convex combination of perspectives $N\Phi_\mu(A_o(j))$, each increasing in the second argument $NA_o(j)$, plus separately affine terms. This proves the reduction to vertices, taking the continuous limit for the combined expression at zero. There with the mesh it is at most $\phi(\phi(\phi(c)))+2^{25}/Q_0=\log(17/16)+2^{-25}<C_*$.

## 3.8. Finite price comparisons

Use one row $(\mathcal D,\lambda,b',g')$ per range, option and $s$ as in the certificate. Write $f_j(i)$ for minus the log probability of bit $i$ in a trial Bernoulli law of one-probability $t_j\in(10^{-6},1-10^{-6})$. For the atom $(A,U,P,W)$ write $\ell_q=1-\xi\mathbf1_{q=0}$ and
$$
 G_0=\ell_q f_{4A+U}(q)+(1-A) f_{8+2U+q}(P),\qquad
 G_1=(1-A)\ell_q f_{2U+W}(P).
$$
Then $E_s\le\mathbb E G_s+240\epsilon$. For $E_0$ use the chain rule in $q,P$, observing that selection fixes $q$, and drop conditioning on $J$ when charging $P$. In either case $A=1$ forces $P=1$. Apply cross-entropy to each term and (18) on at most twelve cells each of price below 20.

At fixed $U=u,P,W$ maximize over binary $A$ as follows.
$$
 M_{uPW}=\max_{A\le P}\{-\mathcal D(A,u)+\lambda G_s+b'(2A-1)
 +g'(q-1/2)\}.
$$
The balanced terms have mean zero. Conditional on $U=u$, entropy plus mean charge on $P,W$ is bounded by the log sum of the exponentials of these charges by cross-entropy. Subtracting $e\mathbb E\mathcal D(A,U)$ in (25) therefore requires at each **positive** vertex and each $u$ just the test
$$
 1.5+p+\lambda(D-c_s)-R_*L_iD+\lambda_2x_2+\lambda_3x_3+
 \frac{N\Phi_\mu(A_o(0))+2^{-25}-C_*}{e}
 +\log\sum_{P,W}2^{M_{uPW}+V_{PW}}<0. \tag{26}
$$
All $1152+2304$ tests have slack above $.00002$, covering $2^{-40}+240\epsilon+10^{-10}$. The cost tolerance in (H) is affine after multiplication by $e$. This proves (8) throughout the mixed ranges.

**Mixed certificate.** For options $i=0,\ldots,7$ in order, use these zero-based indices $j$ of cost tables from §4.4, in both ranges.
~~~
s    i0 i1 i2 i3 i4 i5 i6 i7
0    6  1  1  0  2  2  3  3
1    6  4  4  5  5  5  5  5
~~~
Use $\mathcal D=\mathcal D^{(j)}$ for the entire comparison at that option and case. The choice may depend on these proof cases since every admissible table passes (H) for **all** costs. In the next table each row gives range, $i,s$, then $\lambda,b',g'$ and the $t_j$ in order from zero (sixteen for $s=0$, eight for $s=1$).
~~~
A 0 0 0.9990 1.0332 0.2802 0.85869 0.85416 0.86481 0.85039 0.89860 0.89332 0.91073 0.89119 0.34068 0.37323 0.22726 0.24816 0.42477 0.47369 0.08122 0.08894
A 0 1 0.9990 0.6090 0.1526 0.6455 0.0636 0.4275 0.0021 0.8103 0.1261 0.2025 0.0053
A 1 0 0.2101 0.6353 0.1676 0.8523 0.8483 0.8666 0.9658 0.9053 0.8977 0.9493 0.9182 0.2034 0.2296 0.0196 0.0219 0.3677 0.4603 0.0002 0.0003
A 1 1 0.2136 0.5599 0.1544 0.5594 0.0149 0.0472 0.0000012000 0.7728 0.1267 0.0032 0.0000012000
A 2 0 0.2360 0.6540 0.1315 0.8485 0.8642 0.8597 0.8443 0.9034 0.8880 0.9262 0.8947 0.2153 0.2439 0.0378 0.0321 0.3788 0.4459 0.0000745724 0.0000834070
A 2 1 0.2403 0.5671 0.1091 0.5725 0.0176 0.1347 0.0000012000 0.7630 0.1176 0.0000910512 0.0000012000
A 3 0 0.3014 0.6896 0.1254 0.84134 0.85173 0.85822 0.84229 0.90359 0.89915 0.92373 0.89321 0.23270 0.26768 0.05053 0.05317 0.38285 0.44887 0.00056 0.00063
A 3 1 0.3060 0.5758 0.1180 0.58479 0.02049 0.10444 0.0000012000 0.76389 0.11810 0.00064 0.0000012000
A 4 0 0.4671 0.7650 0.2006 0.85295 0.86840 0.86471 0.84520 0.90397 0.90227 0.93957 0.89499 0.27037 0.30390 0.10575 0.11931 0.37267 0.45146 0.00801 0.00895
A 4 1 0.4741 0.6100 0.0791 0.6385 0.0390 0.3780 0.0000132483 0.7603 0.1234 0.0078 0.0000012000
A 5 0 0.58856 0.83278 0.19561 0.85243 0.85334 0.85997 0.84276 0.88734 0.89484 0.91951 0.89268 0.30494 0.32930 0.14440 0.19482 0.40101 0.46282 0.01831 0.02044
A 5 1 0.5969 0.6336 0.0860 0.6791 0.0468 0.4041 0.0001 0.7615 0.1247 0.0201 0.0000012000
A 6 0 0.6674 0.8750 0.2538 0.8547 0.8493 0.8646 0.8305 0.9037 0.8967 0.9031 0.8976 0.2992 0.3348 0.1574 0.1751 0.4120 0.4518 0.0453 0.0530
A 6 1 0.6763 0.6490 0.0908 0.6798 0.0570 0.4159 0.0004 0.7619 0.1256 0.0308 0.0000012000
A 7 0 0.6673 0.8675 0.2083 0.85549 0.85034 0.86294 0.84732 0.90050 0.89405 0.91604 0.89219 0.30545 0.33851 0.16061 0.17711 0.41037 0.46610 0.02965 0.03276
A 7 1 0.6755 0.6393 0.0732 0.7189 0.0679 0.4417 0.0003 0.7770 0.1267 0.0314 0.0000012000
B 0 0 0.9990 1.0327 0.2831 0.8589 0.8488 0.8657 0.8506 0.8990 0.8935 0.9073 0.8915 0.3408 0.3736 0.2262 0.2500 0.4277 0.4714 0.0813 0.0890
B 0 1 0.9990 0.6087 0.1510 0.6428 0.0625 0.4277 0.0021 0.8107 0.1262 0.2024 0.0052
B 1 0 0.2079 0.6333 0.1579 0.8516 0.8475 0.8632 0.9621 0.9050 0.8975 0.9310 0.9295 0.2028 0.2292 0.0191 0.0214 0.3840 0.4552 0.0002 0.0003
B 1 1 0.2116 0.5593 0.1415 0.5587 0.0147 0.0461 0.0000012000 0.7742 0.1149 0.0018 0.0000012000
B 2 0 0.2334 0.6520 0.1296 0.8484 0.8586 0.8597 0.8441 0.9036 0.8877 0.9268 0.8950 0.2143 0.2430 0.0326 0.0314 0.3793 0.4473 0.0000678203 0.0000840177
B 2 1 0.2375 0.5663 0.0995 0.5713 0.0173 0.1131 0.0000012000 0.7640 0.1182 0.0000818521 0.0000012000
B 3 0 0.2942 0.6841 0.1496 0.85058 0.84516 0.86041 0.84440 0.90379 0.89594 0.92601 0.89511 0.23265 0.26268 0.04548 0.05094 0.38372 0.45078 0.00048 0.00054
B 3 1 0.2988 0.5738 0.1184 0.58255 0.01993 0.09979 0.0000012000 0.76585 0.11795 0.00054 0.0000012000
B 4 0 0.4552 0.7578 0.2052 0.85332 0.84780 0.86413 0.84573 0.90466 0.89711 0.93856 0.89567 0.26737 0.30082 0.10074 0.11252 0.37452 0.46133 0.00723 0.00808
B 4 1 0.4627 0.6075 0.0756 0.6255 0.0363 0.3788 0.0000095654 0.7610 0.1234 0.0070 0.0000407009
B 5 0 0.5672 0.8199 0.1965 0.8521 0.8539 0.8611 0.8431 0.9032 0.8922 0.9197 0.8933 0.2948 0.3313 0.1370 0.1922 0.4013 0.4622 0.0163 0.0182
B 5 1 0.5762 0.6293 0.0822 0.6838 0.0444 0.4099 0.0000876888 0.7619 0.1247 0.0177 0.0000012000
B 6 0 0.6651 0.8733 0.2513 0.8545 0.8490 0.8805 0.8396 0.9038 0.8969 0.9100 0.9011 0.2990 0.3348 0.1569 0.1748 0.4159 0.4452 0.0417 0.0492
B 6 1 0.6748 0.6485 0.0882 0.6616 0.0600 0.4233 0.0003 0.7622 0.1257 0.0306 0.0000012000
B 7 0 0.6651 0.8654 0.2212 0.8565 0.8513 0.8638 0.8483 0.9016 0.8950 0.9137 0.8932 0.3054 0.3387 0.1603 0.1768 0.4130 0.4651 0.0294 0.0325
B 7 1 0.6740 0.6386 0.0702 0.6913 0.0673 0.4455 0.0003 0.7777 0.1269 0.0312 0.0000012000
~~~
To reproduce (26), use all three mask and width choices per step given under Vertices, all endpoints for $D$, $.0622$ for A and both $.0622,.0738$ for B. For every row compute the sixteen maxima $M_{uPW}$, the two values of $A_o$, the cell prices including the chord and finally the four log sums. With per-range $\eta_*$ ($0.8322$ in A, $0.8266$ in B) and all eight cost tables shifted uniformly by $-0.000048$, the least slacks exceed $.000162$ and $.000020$ respectively, using §8's arithmetic.

**Range H.** Use cost table 7. Put $\rho=1-2H(P\mid A,U)\in[0,1]$ by balance and $P\ge A$. Section 3.1 gives inherited length at least $e\rho/2-e2^{-41}$. With $\beta$ the first suffix flag fraction the first charge is $e/2+eH(P\mid U)-(1-e)I_0(\beta)$. Use $p=0$ in (6). Each incoming flag to stage 3 costs $c$, and at stage 2 each costs $c$ in the pivot and $\phi(c)$ outside by the same binomial bound. The minimum window at step 2, the inherited lower bound and maximization over $\beta$ therefore give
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
.0738   .543137883   .665724744   .509280752   .890514925
.195   .543204975   .665806979   .509343662   .890624929
~~~
Here each $q_u$ in the table gives $t_u$. Both endpoints satisfy $.07<\Gamma<.08$ and the respective slacks exceed $.000101$ and $.69371$. For powers in this test halve the exponent and square as in §8. Thus (H) and interpolation prove (8).
