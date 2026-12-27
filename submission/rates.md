# Section 3 continued. Bounding the raw list

We prove (8) of proof.md for the construction in hidden.md. We first count histories with specified widths and empirical data, then compare an upper bound with the required line at finitely many points. All numerical witnesses can be checked using the rational arithmetic in §8. They do not enter the queries.

## 3.4. Rates before the first mask is averaged

Use bits per $h$ for rates and divide lengths and counts by $h$ unless referring to individual groups or explicitly working in bits. Pass to convergent subsequences of the normalized lengths and empirical laws. The positive grid of $e$ values is fixed and finite over all permitted starts. There are polynomially many integer count vectors at any one stage, since the alphabets are fixed. Products of the slot and profile factors at bounded depth are $2^{o(h)}$. We may bound every continuation uniformly given the entering history, summing the counts in each profile against that bound. Maxima over the finitely many price alternatives below can be replaced by sums before summing over earlier tags. All vanishing errors in rates are uniform by these bounds, or equivalently by the subsequence argument on the compact sets of empirical laws. We give a separate allowance for the fixed meshes.

Keep $c=\log(3/2)$ and put
$$
 I_0(x)=1-H(x),\qquad \phi(t)=\log((1+2^t)/2),\qquad
 \Phi_b(t)=(1+b)\phi(t/(1+b)).
$$
For $b\ge0$, differentiation gives
$$
 \Phi_b(t)=\max_{0\le x\le1}[tx-(1+b)I_0(x)],\qquad
 \Phi'_b(t)=1/(1+2^{-t/(1+b)}).
$$
Thus each price is increasing, convex and 1-Lipschitz in $t$, and decreases weakly in $b$. This allows a charge $t$ per surviving uncertainty, minus $1+b$ times the deficit of its binomial count, to be bounded by $\Phi_b(t)$ per tested position.

### 3.4.1. First mask and the two bounds on bucket width

On A and B let $d$ be the inherited length at stage 2, $D=d/e$, $b_s=.40$, $\xi=2b_s=.80$, $g=1-b_s=.60$ and $D_s=gH(1/(2g))$. The subscript in $D_s$ here refers to the selected fraction, so this is the same constant in both width cases. Write
$$
 N=1-2e,\qquad m=e(g-D),\qquad n=N-m.
$$
The $N$ tail positions have first-mask zero fraction $\beta$. Take $m$ ordinary positions from the tail for the second pivot. The remaining pool has size $n$. The $ge$ positions from the first mask on $\mathcal O$ form a separate reserve. We have $.39001<D_s<.39002$ and $m>.20e$ in the limit.

Use the actual limiting empirical law of $(A,U,P,W,J_0)$ from §3.2.1. Write $q=P+W$ and $\pi$ for the marginal on $(A,U,P,W)$ supported on the twenty-four cells $A\le P$. Both $A$ and $q$ are balanced by the two slabs. We have $\Pr(J_0=1)=b_s$. Selection requires $q=0$, and at each of its twelve cells $i$,
$$
 |\Pr(i,J_0=1)-\xi\pi_i|\le\eta_0,\qquad \eta_0=2^{-65}. \tag{18}
$$
Apply (S') and the count after the raw test of $(U,P,W,J_0)$. In bounding multiplicities alone we may forget $J_0$ after fixing this table. A guessed physical word determines its own label in each partition. Thus the rate for the first tag, pivot, class and slot is at most
$$
 e/2-e+eH(W\mid U)-N I_0(\beta)+eH(P\mid U,W)
 = e[H(P,W\mid U)-1/2]-N I_0(\beta).
$$
Only count tables and observable tests are used here. In particular we do not enumerate the words $A$ with the given counts in making the raw list.

Define
$$
 \begin{aligned}
 E_0&=H(P,W\mid A,U,J_0),&
 B_0&=D_s+1/2-E_0+N I_0(\beta)/e,\\
 E_1&=gH(P\mid A,U,W,J_0=0),&
 B_1&=D_s-E_1.
 \end{aligned}
$$
Then
$$
 0\le D\le D_s,\qquad D\ge\min(B_0,B_1)-2^{-41}. \tag{19}
$$
Indeed (17') has $\log M'_O/\ell\le E_1+o(1)$. Adding $\ell^{-1}\log(M_H M_O)$ gives at most $E_0+o(1)$ by the chain rule, since on $J_0=1$ we have $P=W$. Also $l/\ell\to1/2$ and $h^{-1}\log Q_o\le-N I_0(\beta)+o(1)$. Subtract the larger of the two log bounds in (17') from $c_*$ and divide by $\ell$. Clipping a negative bound at zero is harmless and the width mesh loses at most $2^{-41}+o(1)$ in these units. Choose case $s\in\{0,1\}$ attaining the minimum for this actual table. We will keep this case in our upper bound even at comparison points where its branch condition need not hold.

### 3.4.2. Group allocation

Use the same $a_2,a_3,r_j,\sigma_j,\sigma_P$ as in §3.3.1, now with $k_2,k_4$ normalized. Put $k=k_2+k_4$. For the small case use only option 0 and set $L_0=Z_0=0$ for the price coefficients. For the paired case put $d'=d-\sigma_P\beta e a_2\ge0$ and use options 1, 2, 3 with
$$
 (L_1,L_2,L_3)=
 (r_2/\sigma_2,(r_4-r_2)/(\sigma_4-\sigma_2),0),\qquad
 Z_i=(1-a_3)\max(0,r_2-L_i\sigma_2,r_4-L_i\sigma_4).
$$
Then (17a) gives
$$
 \beta\sum_{j=2,4} r_j k_j
 \ \ge\ \min_{i\ \mathrm{applicable}}\{L_i d'+e\beta Z_i\}-2/Q_0-o(1). \tag{20}
$$
In the small case set $d'=0$. For the paired case with $\beta>0$, per unit of capacity $e\beta(1-a_3)$ the achievable cost and reward pairs in the continuous relaxation are the convex hull of $(0,0),(\sigma_2,r_2),(\sigma_4,r_4)$. The slopes of its upper boundary followed by a constant continuation are exactly $L_1>L_2>0=L_3$, by substitution. Thus the maximum at the allowed cost is the minimum of the three displayed lines after scaling back. Rounding down both counts to the grid loses at most $2/Q_0+o(1)$, since $r_j<1$. For $\beta=0$ the third line gives zero.

### 3.4.3. The next two width tests

In (6) and in the following estimates use these parameters.
~~~
range p       beta2   beta3
A     1       .3043   .0742
B     .96777  .30075  .07246
H     0       0       0
~~~
We deal first with A and B. Write $\delta_j$ for the chosen width divided by $h$ at step $j=2,3$ and $x_j=\delta_j/e$. For a width test let $\mathcal I$ be the sum of the terms $u'I_0(w'/u')$ over all groups in its binomial product $Q$, with normalized group length $u'$ and zero count $w'$, using zero for empty groups. This excludes $Q_c$ and all prescribed tests on pivot pairs and pool groups. Free rows are included. Then $Q\le 2^{-h\mathcal I}$ and
$$
 \min(a_j e,\mathcal I)-53/Q_0-o(1)\le\delta_j\le a_j e+o(1). \tag{7}
$$
Indeed if there is a next grid point, its failure gives width greater than its own deficit. When testing the next width with the same tag the pair statuses and type can change, but only the two chain counts in the binomial tests can change. Each newly active pair moves at most one partner from retained to deferred. For the small case and step 3 only the corresponding two pivot counts can change. In either stage we transfer normalized mass $t\le1/Q_0+o(1)$ between these two sets. Splitting off that mass can only increase the summed deficit by concavity of entropy, then merging into the deferred set of previous tested length $B$ reduces it by at most $(B+t)H(t/(B+t))\le H(t)$ by the entropy of a group indicator. Use $H(1/Q_0)<52/Q_0$. At the last grid point (7) follows from proximity to the cap.

If $\mathcal I\le a_j e$ take $\lambda_j=\beta_j$ and otherwise take $\lambda_j=0$. By (7) the tag cost beyond the constant $e$ can use
$$
 -\mathcal I\ \le\ -(1+\lambda_j)\mathcal I+\lambda_j\delta_j+53/Q_0+o(1). \tag{21}
$$
When $\lambda_j=0$ the width differs from $a_j e$ by at most $53/Q_0+o(1)$.

Write
$$
 \begin{aligned}
 \tau&=1-p(1-c),& C_2&=\Phi_{\lambda_2}(1),&
 U_3&=\Phi_{\lambda_3}(1),\\
 F&=\Phi_{\lambda_3}(\tau),& D_3&=U_3-F,&
 P_C&=\Phi_{\lambda_2}(U_3),\quad P_F=\Phi_{\lambda_2}(F).
 \end{aligned}
$$
Suppress $o(1)$ and the mesh errors totaled below. All estimates with ratios of small widths can first be used with actual lengths and the convention for zero widths. The terminal cost is $pe+\tau z$ for residual uncertainty $z$. Hence, excluding the constants $pe$ and $e+\lambda_3\delta_3$, the step-3 profile bound and (21) charge $U_3$ per entering uncertain position in the retained pivot, and $F$ per entering uncertain position elsewhere. In fact the former contributes one guess bit per surviving retained position and the latter contributes $\tau$ per remaining uncertainty. Apply the variational formula to the three binomial factors.

**Parts of the third pivot.** At entry to step 3 write $w_q$ for the uncertainty among the $n_q=n-2k_2-4k_4$ ungrouped pool positions. Use $k=k_2+k_4$ also when it is zero. The ordinary window there has length $e-k$ and contains at most $(e-k)w_q/n_q$ uncertainty. By the trailing rotation, the retained part has uncertainty at most $(e-k-\delta_3)w_q/n_q$ up to mesh error since $\delta_3\le e-k$. All $k$ selected members are retained. The reserve and all second deferrals are outside the third pivot. If $w_b$ is the uncertainty in all pool groups, $a_b$ its selected part, $w_r$ the reserve uncertainty and $t_2$ that passed on the second deferrals, the total variable charge is at most
$$
 \left(F+D_3\frac{e(1-x_3)-k}{n_q}\right)w_q+
 F(w_r+t_2+w_b)+D_3 a_b. \tag{22}
$$
This allows any uncertainty on the selected members after their actual tests.

At step 2 the ungrouped pool initially has $\beta n_q$ uncertain positions up to the permutation errors. Applying (21) to the first term of (22) charges at most
$$
 \beta n_q\Phi_{\lambda_2}\left(F+D_3\frac{e(1-x_3)-k}{n_q}\right). \tag{23}
$$
Let $s_a$ be the entering uncertainty on the selected special positions and $s_u$ that on the reserve. The reserve costs $P_F s_u$ by the variational bound in (21). For free rows in the groups use $P_C$ per initially uncertain selected position and $P_F$ per initially uncertain unselected position. These bounds hold at fixed type, which gives the free counts' set sizes. No origin test of a pivot pair has received a charge at this point.

### 3.4.4. Charging the selector symbols

At the mixed second step, (F1) and the retained guesses give at most $\operatorname{poly}(h)2^\ell Q_c Q 2^{r_0+r_o}$ histories for each type and tested counts. We already charged the free-row factors of $Q$ and their surviving uncertainties. Since the type determines the joint counts of the prescribed tests and selections, their contribution to (22) can be added group by group.

For an individual group at fixed entering symbol $x$ and flag word, ignore unflagged members. Sum the following individual costs into $V(z)$ using §3.3.2 at increment $z$. The selected member is $s_j(x+z)$.
* A free row costs $P_C$ if selected and $P_F$ otherwise.
* A prescribed row with test one costs zero. With test zero it costs $U_3$ if selected and $F$ otherwise.

**Pivot pairs and the remaining pivot.** At an uncertain position tested on the chain the cost is $C_2$ when retained and $P_F$ when deferred. Indeed use the $2^{r_0}$ guesses and the $Ft_2$ charge of (22) with their deficits in (21). The prescribed origins incur their exact costs from the increment $z_j$, including $2^{r_o}$ for the retained survivors. For a pivot pair write $o,t'$ for the entering flags of the origin and partner. In bits the combined price is
$$
 \begin{array}{c|cc}
 &z_j=0&z_j=1\\ \hline
 \text{inactive}&o+t'C_2&t'C_2\\
 \text{active}&oF+t'C_2&t'P_F
 \end{array} \tag{25}
$$
Indeed at $z_j=0$ the origin survives and is deferred if active. At $z_j=1$ it does not survive, and the partner is deferred if active.

**Dimension.** For each pivot pair and pool group form
$$
 R=\log\operatorname{avg}_{z}2^{V(z)},\qquad T=\max_z V(z).
$$
For a fixed width and multipliers use the sum of the two bullet charges as $V$ on a pool group and (25) as $V$ on a pivot pair. The type determines their total. The remaining charges depend on total counts and entering data. Thus in (F1) we can upper bound the sum of $Q_c$ times the product of $2^V$ by extending to every type, even those that would not select the given width or multipliers. Apply (K) and sum. With independent uniform increments the mean factors, and the other term costs at most the product of the separate maxima per type. In normalized length notation this bounds the sum by
$$
 S(h)\left[2^{\sum R}+\operatorname{poly}(h)2^{\sum T-dh}\right]. \tag{26}
$$
The sums use actual groups and actual pivot pairs. This argument does not assume independence of the blocks of $Mv_I$.

For each pivot pair average each of $R,T$ over the four flag patterns of two independent bits of parameter $\beta$. The representative permutation justifies these averages in the sum, with the fixed mesh allowance. For an inactive pair the averages are $\beta(c+C_2)$ and $\beta(1+C_2)$. For an active pair the first is at most $\beta r_P$ where
$$
 r_P=\max\left\{
   \phi(F)+\log\frac{2^{C_2}+2^{P_F}}2,\quad
   \log\frac{2^{F+C_2}+2^{P_F}}2
 \right\}.
$$
Indeed (25) gives $\beta(1-\beta)$ times the first expression plus $\beta^2$ times the second. The second average, of $T$, is $\beta(F+C_2)$. The excess of the second average over the **bound used** on the first is at most $\beta\sigma_P$ in either case, since $1-c<\sigma_P$ and $F+C_2<r_P+\sigma_P$ in every mask comparison. Thus (26) can charge all pairs by the mean bounds while reserving $\sigma_P\beta b_P$ individual bits of the dimension in its second term. This is exactly the reduction used in (17a). For the small case there is no reservation.

**Finite group comparisons.** Retain an extra saving when the third width is capped. Define $R_* = 1+.013\mathbf1_{\lambda_3=0}$ and put
$$
 B_j=b_jP_F+D_3\Phi'_{\lambda_2}(F),\qquad b_2=2,\quad b_4=4.
$$
At each $x$ average $R,T$ over flag words with independent flag probability $\beta$, denoting averages by bars. As in §3.3.1 actual sums differ from the predicted sums by at most the mesh allowance. For $\beta\le .58$ the comparisons are
$$
 \bar R\le \beta(B_j-R_* r_j),\qquad
 \bar T\le \beta(B_j-R_* r_j+\sigma_j). \tag{27}
$$
On $[0,1]$ use the same inequalities with $.0035$ added inside both parentheses.

Use the four mask pairs $\lambda_2,\lambda_3$ in each mixed range and every $x$ for each group size. For $Z=R,T$ and $a'=1,\ldots,b_j$ compute
$$
 z_{a'-1}=\frac{b_j}{a'}\frac{\sum_{|F'|=a'} Z(F')}{\binom{b_j}{a'}} .
$$
Here $F'$ is the set of flagged members. An empty set has cost zero. For $\beta>0$ this gives $\bar Z/\beta$ as the expected $z_X$ for $X$ binomial with parameters $b_j-1,\beta$, by cancelling one power of $\beta$. Use the original coefficients for the unit interval. For the shorter interval iterate on the coefficient list, recording the first entry then replacing adjacent entries $u,v$ by $.42u+.58v$ until the list is empty. These recorded entries suffice since a Bernoulli trial of probability $\beta$ can first be retained with probability $\beta/.58$ then succeed with probability $.58$. Conditional on how many were retained, the expected coefficient is precisely one of the recorded entries. Check the upper bounds against every coefficient. The comparisons at zero follow directly. The following are conservative lower bounds on the slacks, in coefficient units, over all the masks and group inputs.
~~~
range  first (27)   second (27)  both relaxed
A      .00000503    .00000659    .00009106
B      .00000474    .00000674    .00009934
~~~
Use the parameters without rounding intermediate values. Section 8 of proof.md gives the interval procedure.

**Combining with (23).** Increase the two group counts from zero, holding $x_3$ fixed. In $n_q\Phi_{\lambda_2}(F+D_3 t)$ where $t=(e(1-x_3)-k)/n_q$, the negative derivative in $k_j$ is
$$
 b_j\Phi_{\lambda_2}(F+D_3t)+(1-b_jt)D_3\Phi'_{\lambda_2}(F+D_3t).
$$
Here $0\le t\le1/4$ throughout since $k\le e(1-a_3)$, $x_3\le a_3$ and $n\ge4e$. The derivative of the displayed quantity in $t$ is nonnegative by convexity. Its value at zero is $B_j$. After integration the first term of (26) together with (23) saves at least $R_*\beta\sum k_jr_j$ on the pool against (23) with zero groups, subject to the relaxed-case allowance. In the second term the same conclusion follows from (27), since (17a) covers $\beta\sum\sigma_j k_j$ with the dimension remaining after the pivot pair reservation. Use (20), multiplied by $R_*$, to bound the pool charge by the maximum over the applicable options of
$$
 \beta nH_f -R_*L_i(d-\sigma_P\beta e a_2),\qquad
 H_f=\Phi_{\lambda_2}(F+D_3(1-x_3)e/n)-R_*Z_i e/n. \tag{28}
$$
The small case uses $L_i=Z_i=0$, so this follows from (23) directly. If $\beta>.58$, add at most $.0035e(1-a_3)<.00024$ for the relaxed comparisons.

### 3.4.5. Returning to the first pivot

We have $m=e(g-D)\ge .20 e$, $n=N-m>.80$, $N\ge .85$. With all mixed range and mask parameters,
$$
 .56<C_2<.59,\qquad .235<D_3<.28,\qquad P_F>.16,\qquad
 0\le Z_i\le(1-a_3)r_4<.09 .
$$
The price $H_f$ in (28) is increasing convex in $e/n$ for fixed $x_3$, since its derivative is at least $D_3(1-a_3)/2-R_*Z_i>0$. Thus
$$
 P_F\le H_f\le \Phi_{\lambda_2}(F+D_3(.075)/(.80))<.22 .
$$
These finite inequalities can be checked by substitution for both ranges and the four mask pairs.

Use the following discount $J_d$ in the paired and small cases respectively.
$$
 \begin{aligned}
 J_d&=(C_2-c)a_2+(c+C_2-r_P)x_2 - R_*L_i\sigma_P a_2,\\
 J_d&=(C_2-P_F)x_2.
 \end{aligned}
$$
The variable charge from steps 2 and 3 before restoring the two $\lambda_j\delta_j$ terms is bounded for an option by
$$
 A_o N\beta+C_2s_a+P_F s_u-R_*L_i eD,\qquad
 A_o=\frac{m C_2-e J_d+n H_f}{N}. \tag{29}
$$
Indeed in the paired case the ordinary pivot contribution before the reservation term, divided by the entering density when positive, is
$$
 (m-2ea_2)C_2+e(a_2-x_2)(c+C_2)+e x_2 r_P.
$$
In the small case it is $(m-e x_2)C_2+e x_2 P_F$. The representative counts give these charges times $\beta$ up to mesh errors even at zero. Add (28) and the special and reserve charges to get (29). Each entering uncertainty in $L$ costs $C_2$ since its position is retained and tested on the chain. We have $0<A_o<.26$ on the full comparison domain. The numerator is positive by the ordinary formulas, nonnegative reservation and $nH_f>0$. The upper bound follows by the convexity and vertex check below.

For the two last incidences use
$$
 S_0=\xi\Pr(P=W=0),\qquad R_0=(1-\xi)\Pr(P=W=0)+\Pr(P=1,W=0).
$$
By (18) the two counts $s_a,s_u$ differ from $e S_0,e R_0$ respectively by at most $4e\eta_0$. This uses $A=0$ whenever $P=0$.

Add the first-mask rate from §3.4.1, $2e$ for the next two tags, $pe$ from (6) and $\lambda_j\delta_j$ from (21). For each option $i$ and actual width case $s$, choose a nonnegative multiplier $\lambda<1$ as given below. Add the nonnegative quantity $e\lambda(D-B_s+2^{-41})$ from (19). This turns the first deficit into $-(1+\mu)N I_0(\beta)$ where $\mu=(1-s)\lambda$. Here $B_s$ is the selected width bound of (19) with its actual label law. Put $c_s=D_s+(1-s)/2$. Applying the variational formula to the terms in $\beta$ gives an upper bound on the rate of the raw list by the maximum of
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_s
    +(\lambda-R_*L_i)D-\lambda c_s+\lambda_2 x_2+\lambda_3 x_3]\\
 &\qquad+N\Phi_\mu(A_o)+e(C_2 S_0+P_F R_0)
   +2^{25}/Q_0+e\,2^{-40}+o(1).
 \end{aligned}\tag{31}
$$

This includes the relaxed tests at $\beta>.58$. In the variational formula the maximizing $\beta_*=\Phi'_\mu(A_o)$ is at most $1/(1+2^{-.26})<.55$. The second derivative of $I_0$ is at least $4/\ln 2$ in the interior, so the gap including the length factor $N$ is at least
$$
 2N(1+\mu)(\beta-\beta_*)^2/\ln 2>.002 .
$$
The same comparison holds by continuity at the endpoints. Hence this gap covers the entire extra charge after (28).

**Precision.** Use the actual grid widths first. There are at most $2\cdot4+8\cdot16=136$ pool pattern counts, $2\cdot2\cdot4=16$ pivot pair counts and at most four more single counts for ordinary or ungrouped regions. One count error costs at most a unit $1/Q_0+o(1)$ before multiplication. Each enters at most the two prices in (26), the ordinary estimate and the ungrouped count, with coefficients of magnitude at most eight by (22), (23), (25), the 1-Lipschitz bound and at most four unit charges per group. Even 100 units per count costs below 16000 units, with no division by small group sizes. Rounding (20) costs at most four units after multiplication by $R_*$. The stage-3 window and trailing rotation cost one unit each. Each use of (21) costs at most 53 units. For $\lambda_j=0$ replacing $x_j$ in (31) by $a_j$ costs at most four more times 53 units per width by $|c+C_2-r_P|<2$, $D_3<1$ and $0\le\Phi'_b\le1$. All these fit $2^{25}/Q_0$. The first-width mesh and the two incidence errors fit $e\,2^{-40}$. Other integer, slot and schedule errors vanish in rates.

### 3.4.6. Reducing to vertices

In the small case $i=0$ take $D\in[0,.036]$. At each other option take $D\in[.036,D_s]$, by the two algorithms of §3.3.1 and (19). Keep the empirical law, option, actual width case, mask pair and multiplier $\lambda$ fixed throughout. Use $0\le x_j\le a_j$, fixing $x_j=a_j$ at a capped mask $\lambda_j=0$. Take the closed interval of $e$ for the range. These extrapolations are after the width inequalities and allocation comparison. Their branch hypotheses need not hold at other points.

The numerator $N A_o$ in (29) is convex separately in $e,D$ and jointly in $x_2,x_3$ for these variations. Indeed its nonlinear part is
$$
 n H_f=n\Phi_{\lambda_2}\left((nF+D_3(1-x_3)e)/n\right)-R_*Z_i e.
$$
The perspective $n\Phi(t/n)$ is convex by Jensen with weights proportional to $n$. Its arguments $n,t$ are affine for each variation, and all the other terms are affine as well. The comparison $N A_o<.26 N$ therefore follows from the vertices. At zero use $A_o=P_F$. This justifies the bound used in the $\beta$ comparison. Another perspective, $N\Phi_\mu(A_o)$, is convex in $N,NA_o$ and increasing in the second argument. The remaining terms of (31) are affine in each stated variation. Thus it suffices to compare with (8) at the endpoints in $e,D$ and the specified width corners. At $e=0$ on range A use the limit at $p=1$, at most $\phi(\phi(\phi(c)))=\log(17/16)<.0874629$, still below $C_*$ with the mesh. Denote a positive endpoint by $E$.

## 3.5. Comparing with the line

The threshold $\widehat D$ and cost $\mathcal D$ are those of §4.4 in root.md. Here the local pattern $U$ has four symbols. By (H) its empirical mean cost $\mathbb E_\pi\mathcal D(A,U)$ paired with the anchor is at most $\widehat D+10^{-10}$. To compare with the line in (8), subtract $E\mathbb E_\pi\mathcal D(A,U)$ from the price in (31) and compare with $C_*$, allowing for this tolerance.

For each range, option $i$ and case $s$ we specify trial numbers $\lambda,b',g'$ and probabilities $t_j$. All $t_j$ lie strictly between $.000001$ and $.999999$. Define $f_j(1)=-\log t_j$, $f_j(0)=-\log(1-t_j)$. Put $q=P+W$ over the binary field and $\ell_q=1-\xi\mathbf1[q=0]$. For an atom $i'=(A,U,P,W)$ use the charges
$$
 \begin{aligned}
 G_0(i')&=\ell_q f_{4A+U}(q)+\mathbf1[A=0] f_{8+2U+q}(P),\\
 G_1(i')&=\mathbf1[A=0]\ell_q f_{2U+W}(P).
 \end{aligned}
$$
Then $E_s\le\mathbb E_\pi G_s+240\eta_0$. For $s=0$ use
$$
 \begin{aligned}
 E_0&=H(q\mid A,U,J_0)+H(P\mid q,A,U,J_0)\\
 &\le g H(q\mid A,U,J_0=0)+H(P\mid q,A,U).
 \end{aligned}
$$
Selection fixes $q=0$. In the second term $A=1$ forces $P=1$. Each conditional entropy is bounded by cross-entropy with the indicated $t_j$, by concavity of binary entropy and its tangent. For $s=1$ apply the same argument directly to $E_1$. In either case the unselected atom masses can be replaced in the cross-entropy by $\ell_q\pi_{i'}$ using (18) with at most twelve errors of size $\eta_0$, each times a price below 20.

For $u\in\{0,1,2,3\}$, $p',w'\in\{0,1\}$ and $i'=(a',u,p',w')$ put
$$
 M_{up'w'}=\max_{0\le a'\le p'}\left[
 -\mathcal D(a',u)+\lambda G_s(i')+b'(2a'-1)+g'(q-1/2)\right],
$$
where $a'$ is binary. The $b',g'$ terms have mean zero.

At each vertex set
$$
 (V_{00},V_{01},V_{10},V_{11})=(\xi C_2+(1-\xi)P_F,0,P_F,0).
$$
Then $C_2 S_0+P_F R_0=\mathbb E_\pi V_{PW}$. For a fixed $U=u$ the entropy of $(P,W)$ plus its conditional mean of $M_{uPW}+V_{PW}$ is at most
$$
 \log\sum_{p',w'=0,1}2^{M_{up'w'}+V_{p'w'}}.
$$
This is cross-entropy against the distribution proportional to these terms. Equivalently apply Jensen to the log of their ratio to the actual probabilities over the positive cells. Thus the needed finite upper bound for each of the four symbols is
$$
 \begin{aligned}
 0\ >\ &1.5+p+\lambda_2x_2+\lambda_3x_3-R_*L_iD+\lambda(D-c_s)\\
 &+\frac{N\Phi_\mu(A_o)+2^{25}/Q_0-C_*}{E}
 +\log\sum_{p',w'=0,1}2^{M_{up'w'}+V_{p'w'}}. \tag{32}
 \end{aligned}
$$
The same witness row will be used at every vertex of a fixed option, case and range. The slack on both mixed ranges is above $.00024$, covering $2^{-40}+240\eta_0+10^{-10}$ after division by $E$. The added comparison terms including the tolerance for (H) are affine in $e$. Thus the endpoint comparison also holds at all intermediate points.

### 3.5.1. Numerical witnesses

In the next table, after the range, $i$ and $s$, read $\lambda,b',g'$ followed by $t_0,t_1,\ldots$, sixteen probabilities for $s=0$ and eight for $s=1$.
~~~
A 0 0 0.9990000000 1.0277701285 0.2780795175 0.8198708406 0.8168080129 0.8176765078 0.7998294310 0.8563429930 0.8501232391 0.8635664231 0.8469696955 0.3635489762 0.3958677654 0.2456532522 0.3016316766 0.4263420152 0.4771518743 0.0718312525 0.0802617244
A 0 1 0.9990000000 0.7048911405 0.1364548282 0.5962385993 0.0753529813 0.3972408699 0.0119235698 0.6960044513 0.1637608424 0.1186383515 0.0000235031
A 1 0 0.4813343231 0.7462059990 0.1607735374 0.8046783744 0.8281443162 0.8141809178 0.7934163301 0.8589361112 0.8568663461 0.8740206770 0.8498305935 0.2844098606 0.3240037799 0.1305967487 0.1871826886 0.4001897919 0.4643281375 0.0099814153 0.0113953129
A 1 1 0.4860543327 0.5607987949 0.1429198059 0.5210719651 0.0384139121 0.2288713919 0.0006279970 0.7399842716 0.1007812711 0.0650996299 0.0001403577
A 2 0 0.3157108375 0.6580316418 0.1722222016 0.8045897674 0.7981946964 0.7995591535 0.7963375913 0.8623317164 0.8558817399 0.9032025113 0.8548156491 0.2229989342 0.2563452786 0.0630071827 0.0722666125 0.3544258255 0.4736047422 0.0013506549 0.0015513789
A 2 1 0.3197479740 0.5087059324 0.1442190225 0.4653054143 0.0218117509 0.1332265802 0.0000419715 0.7437295103 0.1401316631 0.1496156661 0.0152765322
A 3 0 0.2101351186 0.5757254581 0.1628665679 0.8024250917 0.7975821042 0.7996029615 0.7760646575 0.8639882130 0.8573063671 0.9091941648 0.9692759954 0.1861962509 0.2160256387 0.0278974055 0.0321583180 0.3910493601 0.5092200071 0.0179809585 0.0304626564
A 3 1 0.2128539130 0.4749840777 0.1476820300 0.3946941680 0.0095786333 0.0603042530 0.0000021825 0.8079992866 0.1564146089 0.1884117759 0.1436341317
B 0 0 0.9990000000 1.0273932392 0.2725111796 0.8187869118 0.8141926782 0.8179678705 0.7993257015 0.8554943201 0.8495556381 0.8628667139 0.8468144560 0.3702829242 0.4030268522 0.2494933587 0.3029509037 0.4271382957 0.4768447601 0.0718472812 0.0803395914
B 0 1 0.9990000000 0.7043557356 0.1337615921 0.5966817524 0.0756334276 0.4047074119 0.0114719805 0.6974625863 0.1635729332 0.1187265292 0.0000235906
B 1 0 0.4683350841 0.7380029784 0.1814614659 0.8065771744 0.8311140185 0.8189580644 0.7954600115 0.8611670169 0.8586174557 0.8668163565 0.8519810286 0.2815670955 0.3212376015 0.1370576771 0.1947997567 0.4074399991 0.4571513994 0.0090070393 0.0102916688
B 1 1 0.4738772353 0.5566286581 0.1406673796 0.5187057389 0.0375495957 0.2230659353 0.0005522888 0.7437378189 0.1079009887 0.1175518742 0.0019531295
B 2 0 0.3084634860 0.6522073115 0.1700264536 0.8043546451 0.7979071729 0.8006784660 0.7850343294 0.8627314581 0.8562166892 0.9048172118 0.8744866309 0.2211652350 0.2546388271 0.0606611943 0.0696804200 0.3530800878 0.4746705108 0.0061803804 0.0089436511
B 2 1 0.3122676871 0.5058644395 0.1422234940 0.4626550782 0.0211975988 0.1285580169 0.0000351153 0.7869826450 0.2126894664 0.1033849255 0.0028986849
B 3 0 0.2078352883 0.5734438298 0.1573549554 0.8027757235 0.7968999474 0.8006376902 0.7760339837 0.8637597373 0.8573594319 0.9020963595 0.9703532576 0.1858493660 0.2153231821 0.0272260071 0.0314366660 0.3956456511 0.5105363084 0.0171109236 0.0288747689
B 3 1 0.2105968986 0.4737211512 0.1430613652 0.3940435580 0.0094999465 0.0590047730 0.0000021960 0.8106755423 0.1587600199 0.1889878307 0.1504739257
~~~

The finite comparison can be repeated as follows.
~~~
for each mixed range A,B:
    for i = 0,...,3 and s = 0,1:
        read the fixed trial row and compute all sixteen M entries
        for every positive endpoint E of the range:
            use D in {0,.036} for i=0, otherwise {.036,D_s}
            independently for j=2,3 take (lambda_j,x_j) from
                {(0,a_j),(beta_j,0),(beta_j,a_j)}
            compute R_*, H_f, J_d, A_o
            check 0 < A_o < .26 and (32) for each of the four symbols
~~~
Using §8's outward arithmetic the least slacks of the 576 tests in A and 1152 tests in B exceed $.00025123$ and $.00046212$ respectively.

### 3.5.2. Range H

Here take no groups, all later widths zero, $p=0$, $N'=1-e$ and $\rho=1-2H(P\mid A,U)$. The anchor is balanced, so $0\le\rho\le1$. By §3.2.2 and the binomial estimates, the inherited width at step 2 satisfies
$$
 e/2\ge d\ge e\rho/2-e\,2^{-41}
$$
in the limit. The first tag and pivot give $e/2+eH(P\mid U)-N'I_0(\beta)$ for ordinary zero fraction $\beta$. From (6) each residual uncertain bit costs at most one. At step 3 the binomial bound with $\phi(1)=c$ therefore charges $c$ on each entering uncertainty. At step 2 we have $c$ per uncertain pivot position and $\phi(c)$ per uncertain position outside, since the former is guessed at once and the latter passed to stage 3. These charges exclude the two tag lengths. Use the minimum window at step 2 to bound its uncertain count by $(e-d)\beta$ up to mesh error. Substituting the lower bound on $d$ increases the bound since $c\ge\phi(c)$. The variational formula on $\beta$ now gives total rate at most
$$
 e[2.5+H(P\mid U)]+T(e,\rho)+2^{25}/Q_0+e\,2^{-41}+o(1)
$$
where
$$
 T(e,\rho)=(1-e)\phi\left(
   \frac{c(e-e\rho/2)+(1-2e+e\rho/2)\phi(c)}{1-e}\right).
$$
The same perspective argument gives separate convexity in $e$ and $\rho$. At each endpoint $E$ set $\Gamma=(T(E,0)-T(E,1))/E$ and use $T(E,\rho)\le T(E,0)-E\Gamma\rho$.

It remains to bound $H(P\mid U)+2\Gamma H(P\mid A,U)-\mathbb E\mathcal D(A,U)$. For trials $q_j$ on $P=1$ at each $U=j$, put $v_j=-\log(1-q_j)$, $w_j=-\log q_j$,
$$
 Z_{1j}=w_j,\quad Z_{0j}=v_j+2\Gamma\log(1+2^{(w_j-v_j)/(2\Gamma)}),\quad
 M_H=\tfrac12\sum_{a'=0}^1\max_{j=0,1,2,3}
 [Z_{a'j}-\mathcal D(a',j)].
$$
Apply cross-entropy to the first entropy. At $A=1$ the bit $P$ is forced to one. At $A=0$ maximize the expected charge plus $2\Gamma$ times the conditional binary entropy by the binary log sum as for (32). As $A$ is balanced, $M_H$ is the desired upper bound.

Use the following probabilities.
~~~
E        q0          q1          q2          q3
.07427   .54792508   .65417137   .50000000   .85287164
.195     .54818939   .65448694   .50000000   .85328306
~~~
At both endpoints $.07<\Gamma<.08$. The gaps
$$
 -\left[2.5-\Gamma+M_H+(T(E,0)+2^{25}/Q_0-C_*)/E\right]
$$
exceed $.0120396$ and $.698848$, respectively. For the power in $Z_{0j}$ halve the exponent and square the result as in §8. The comparisons cover the width and (H) tolerances. Interpolation at fixed empirical law finishes (8).
