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

On A and B let $d$ be the inherited length at stage 2, $D=d/e$, $b_s=.414$, $\xi=2b_s=.828$, $g=1-b_s=.586$ and $D_s=gH(1/(2g))$. The subscript in $D_s$ here refers to the selected fraction, so this is the same constant in both width cases. Write
$$
 N=1-2e,\qquad m=e(g-D),\qquad n=N-m.
$$
The $N$ tail positions have first-mask zero fraction $\beta$. Take $m$ ordinary positions from the tail for the second pivot. The remaining pool has size $n$. The $ge$ positions from the first mask on $\mathcal O$ form a separate reserve. We have $.35257<D_s<.35258$ and $m>.20e$ in the limit.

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

Keep $a_2,a_3,\eta,\nu,\sigma_P,r_j,\sigma_j$ of §3.3.1, with $j=2,4,S$. In the small case use just option $i=0$, with $L_0=Q_0^{\rm opt}=0$ for the two price coefficients (write $Q_i=0$ there, reserving $Q_0=2^{50}$ for the mesh). In the paired case put $k=\sum k_j$ and $d'=d-\sigma_P\beta e a_2\ge0$. This $d'$ is the available control budget in normalized units, unrelated to the earlier dimension. Let the fresh-control groups be enabled when the test on $L$ in (17a) allows them. Define
$$
 l_2=r_2/\sigma_2,\qquad l_S=r_S/\sigma_S,\qquad
 l_m=\frac{r_4-r_2}{\sigma_4-\sigma_2},\qquad
 l_f=\frac{r_4-r_S}{\sigma_4-\sigma_S}.
$$
Use options $i=1,2,3,4,5$ when enabled and $i=5,6,7$ otherwise. Put
$$
 \begin{aligned}
 (L_i)_{i=1}^7&=(l_S,l_2,l_m,l_f,0,l_2,l_m),\\
 Z_i&=\max(0,r_2-\sigma_2 L_i,r_4-\sigma_4 L_i),\\
 Q_i&=(1-a_3)Z_i+\mathbf1_{i\le5}\eta\,(r_S-\sigma_S L_i-Z_i)_+ .
 \end{aligned}
$$
Here $(x)_+=\max(x,0)$ and option 5 is the same for either status. By (17a) we obtain
$$
 \beta\sum_j r_j k_j
 \ \ge\ \min_{i\ \mathrm{applicable}}\{L_i d'+e \beta Q_i\}
       -3/Q_0-o(1). \tag{20}
$$
For $\beta>0$ consider the continuous problem charging a price $l\ge0$ per dimension. The maximum of reward minus cost, divided by $e \beta$, fills the $1-a_3$ budget with the best ordinary kind including zero, replacing up to $\eta$ by kind $S$ when enabled and more profitable. This gives the formula for $Q_i$ as a function of $l$. The optimum reward is the minimum after adding back $ld'$ in the original units, by the supporting lines to the upper boundary of the polygon of feasible costs and rewards with unused budget allowed. This also follows by linear programming duality, since zero counts are feasible and the polygon is bounded. The comparisons
$$
 0<\sigma_2<\sigma_S<\sigma_4,\qquad
 0<r_2<r_S<r_4<.1,\qquad 0<l_f<l_m<l_2<l_S<1
$$
follow by rational arithmetic. Thus the only necessary breakpoints are those displayed. Indeed $S$ has larger net reward than pairs up through $l_2$ and overtakes quartets at $l_f$. Above $l_S$ the net maximum is zero. Rounding each count down to its grid costs at most $3/Q_0+o(1)$. At $\beta=0$ option 5 gives zero.

### 3.4.3. The next two width tests

In (6) and in the following estimates use these parameters.
~~~
range p       beta2   beta3
A     1       .3043   .0742
B     .96777  .30075  .07246
H     0       0       0
~~~
We deal first with A and B. Write $\delta_j$ for the chosen width divided by $h$ at step $j=2,3$ and $x_j=\delta_j/e$. For a width test let $\mathcal I$ be the sum of the terms $u'I_0(w'/u')$ over all groups in its binomial product $Q$, with normalized group length $u'$ and zero count $w'$, using zero for empty groups. This includes each U control class separately in (F1), but excludes the prescribed origin tests of pivot pairs, $Q_c$ and the discrepancy counts $z_g$. Then $Q\le 2^{-h\mathcal I}$ and
$$
 \min(a_j e,\mathcal I)-53/Q_0-o(1)\le\delta_j\le a_j e+o(1). \tag{7}
$$
Indeed if there is a next grid point, its failure gives width greater than its own deficit. When testing that next width use the same tag and any already determined control guesses. In (F1) the pair statuses and base type can change, but only the two chain counts in the binomial tests can change. Each newly active pair moves at most one partner from retained to deferred. For the small case and step 3 only the corresponding two pivot counts can change. In either stage we transfer normalized mass $t\le1/Q_0+o(1)$ between these two sets. Splitting off that mass can only increase the summed deficit by concavity of entropy, then merging into the deferred set of previous tested length $B$ reduces it by at most $(B+t)H(t/(B+t))\le H(t)$ by the entropy of a group indicator. Use $H(1/Q_0)<52/Q_0$. At the last grid point (7) follows from proximity to the cap.

If $\mathcal I\le a_j e$ take $\lambda_j=\beta_j$ and otherwise take $\lambda_j=0$. By (7) the tag cost beyond the constant $e$ can use
$$
 -\mathcal I\ \le\ -(1+\lambda_j)\mathcal I+\lambda_j\delta_j+53/Q_0+o(1). \tag{21}
$$
When $\lambda_j=0$ the width differs from $a_j e$ by at most $53/Q_0+o(1)$. In the second summand in parentheses in (F1) there is a charge $-M_0/h$ in place of the pivot log mass. For this summand use (21) with **only** the free-row deficit on both sides, keeping the choice of $\lambda_2$ by the full deficit. This is valid since that smaller deficit is nonnegative and at most the full one. Keep $-M_0/h$ separately. Neither use modifies the control probability $Q_c$.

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

**Parts of the third pivot.** At entry to step 3 write $w_q$ for the uncertainty among the $n_q=n-2k_2-4k_4-4k_S$ ungrouped pool positions. Use $k=k_2+k_4+k_S$ also when it is zero. The ordinary window there has length $e-k$ and contains at most $(e-k)w_q/n_q$ uncertainty. By the trailing rotation, the retained part has uncertainty at most $(e-k-\delta_3)w_q/n_q$ up to mesh error since $\delta_3\le e-k$. All $k$ selected members are retained. The reserve and all second deferrals are outside the third pivot. If $w_b$ is the uncertainty in all pool groups, $a_b$ its selected part, $w_r$ the reserve uncertainty and $t_2$ that passed on the second deferrals, the total variable charge is at most
$$
 \left(F+D_3\frac{e(1-x_3)-k}{n_q}\right)w_q+
 F(w_r+t_2+w_b)+D_3 a_b. \tag{22}
$$
This allows any uncertainty on the selected members after their actual tests.

At step 2 the ungrouped pool initially has $\beta n_q$ uncertain positions up to the permutation errors. Applying (21) to the first term of (22) charges at most
$$
 \beta n_q\Phi_{\lambda_2}\left(F+D_3\frac{e(1-x_3)-k}{n_q}\right). \tag{23}
$$
Let $s_a$ be the entering uncertainty on the selected special positions and $s_u$ that on the reserve. The reserve costs $P_F s_u$ by the variational bound in (21). For free rows in the groups use $P_C$ per initially uncertain selected position and $P_F$ per initially uncertain unselected position. These bounds hold at fixed full type, which gives the free counts' set sizes. No origin test of a pivot pair has received a charge at this point.

### 3.4.4. Charging the control symbols and the exceptional input

The following calculation also specifies finite tests for the selector constants in (17a). Here we use **individual bits** within one pool group of size $j'$ with a given entering input $x$, status if applicable, and subset of initially uncertain members. Ignore the other members in charging. Given the selected member and each mask test, assign these costs.
* A free row costs $P_C$ if selected and $P_F$ otherwise.
* A prescribed row with test one costs zero. With test zero it costs $U_3$ if selected and $F$ otherwise.

For pairs or ordinary quartets, sum these costs using the symbol $z=Bv_I$ and the selector and rows of §3.3.2. Denote the sum by $V(z)$. For a group with a fresh control, work in the standardized order of that section. Write $u'$ for the effective increment in that order, with selected member $s_S(u')$. Its upper two bits depend bijectively on $Bv_I$ alone, since $T_x$ is invertible and fixes 1. Given the upper bits, a fair effective low bit remains fair after the coordinate change. For K use $w=u'$ in the prescribed rows of §3.3.2. Denote the sum by $V(u')$.

For U and given $u'$ compute three sums using the **same** selection $s_S(u')$ throughout.
~~~
sum   control test (Jv)_t   discrepancy    input w in prescribed rows
A0             0                 0                u'
A1             0                 1                u' xor 1
A2             1                 0                u'
~~~
Thus the row of member zero uses $7\cdot w+(Jv)_t$. With $G_*=\log(2^{A_0}+2^{A_1})-A_2$, use
$$
 V(u')=A_2+\Phi_{\lambda_2}(G_*)-C_2 . \tag{24}
$$
Here is why (24) includes all the control guess charges. Each U test class in (F1) has the same pattern and effective increment. With $b'$ members of this class (one per group) and $r'$ surviving tests, summing the discrepancy choices in (F1) with these prices gives
$$
 2^{(b'-r')A_2}\sum_{z'=0}^{r'}\binom{r'}{z'}2^{z'A_1+(r'-z')A_0}
 =2^{b'A_2+r'G_*}.
$$
For the regular contribution in (F1), the deficit with multiplier $1+\lambda_2$ bounds the log charge by $b'(A_2+\Phi_{\lambda_2}(G_*))$. In (24) we removed $C_2$ per control since that amount will be charged on all incoming uncertain retained pivot positions below.

**Pivot pairs and the remaining pivot.** In the regular term of (F1), an uncertain noncontrol tested on the chain costs $C_2$ when retained and $P_F$ if deferred. This follows from the retained $2^{r_0}$ guesses and the $Ft_2$ charge of (22), using the corresponding binomial deficits. For every U control restore its $C_2$ from (24). The only other pivot tests are prescribed on the origins of pivot pairs. Their cost is exact from the symbol $z_j$ with the factor $2^{r_o}$ for surviving retained origins. For one pair let $o,t'$ be the incoming flags at its origin and partner, respectively. The combined price $V$ for its two members, in bits, is
$$
 \begin{array}{c|cc}
 &z_j=0&z_j=1\\ \hline
 \text{inactive}&o+t'C_2&t'C_2\\
 \text{active}&oF+t'C_2&t'P_F
 \end{array} \tag{25}
$$
Indeed at $z_j=0$ the origin survives and is deferred if active. At $z_j=1$ it does not survive, and the partner is deferred if active.

These same upper prices apply for the exceptional term of (F1) after use of its factor $2^{-M_0}$. The prescribed origins are unchanged. Every other initially uncertain noncontrol has excess at most $1-C_2<.44$, since $t-\Phi_{\lambda_2}(t)$ is increasing and the unit survival prices are at most one. Each U control has $r'=b'$ in the calculation of (24), giving excess at most $.60$ by the test of $G_*-\Phi_{\lambda_2}(G_*)$ below. There are at most $M_0$ noncontrols and at most $\nu k_S h+h/Q_0+O(1)$ uncertain controls with $k_S$ in normalized units. Thus the excess is covered apart from $.60/Q_0+o(1)$ since
$$
 M_0/h\ge e(1-D_s-\eta)-o(1),\qquad
 .56(1-D_s-\eta)>.60\nu\eta .
$$
Recall that the exceptional term in (21) uses just the free-row deficit in this case. The single $\lambda_2\delta_2$ term will be restored below.

**A common dimension budget.** For each pivot pair and each pool group compute $R$ as $\log$ of the average of $2^V$ over all two or eight increments. Compute $T$ as $\max V$ for pairs or ordinary quartets. For a fresh control use instead
$$
 T=\log\max_{b'=0,2,4,6}\frac{2^{V(b')}+2^{V(b'+1)}}2 .
$$
For each sum keep the widths and price multipliers fixed. After the preceding upper bounds we may enlarge the charge with $Q_c$ by summing over all full types, even those that would have selected other widths or multipliers. For a fixed type the counts in each price are fixed, and dropping width restrictions in this sum only enlarges it. This sums the product of $2^V$ over the distribution of uniform $v_I$ and independent fair effective low bits. Average the low bits first. The product of group averages is determined by the base type in (K). Summing (K) over types now gives the upper bound
$$
 S(h)\left[2^{\sum R}+\operatorname{poly}(h)2^{\sum T-dh}\right], \tag{26}
$$
where sums run over both the pivot pairs and the pool groups. The pivot pair contribution uses the active status at this particular width. At each entry its pattern and base symbol determine both flags in the indicated order and its price. Indeed with independent uniform base symbols the mean factors, and in the other term there are polynomially many types with charges bounded by the products of the separate maxima. This argument uses no independence assumption on the outputs of $M$.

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
 B_j=b_jP_F+D_3\Phi'_{\lambda_2}(F),\qquad b_2=2,\quad b_4=b_S=4.
$$
At each input and status average $R,T$ over flag words with independent flag probability $\beta$. Use bars for these two averages. As in §3.3.1 the actual sums differ from the corresponding sums of averages by at most the mesh allowance. For S the standardized order permutes flags, so the two averages are independent of $x$. In this case use the mixture with the actual proportion of U controls. More precisely, if $k_U$ is the normalized number with U controls, $k_U\le\nu k_S+1/Q_0+o(1)$. Charge any excess in the sum by this count error, then use a mixture in $[0,\nu]$. An empty collection contributes zero. For $\beta\le.58$ the comparisons are
$$
 \bar R\le \beta(B_j-R_* r_j),\qquad
 \bar T\le \beta(B_j-R_* r_j+\sigma_j). \tag{27}
$$
On $[0,1]$ the same inequalities hold with $.0035$ added inside the parentheses for pairs and ordinary quartets and $.020$ for S.

To reproduce these finite tests, use the four mask pairs $\lambda_2,\lambda_3$ in each mixed range and every $x$ for the two ordinary kinds, using the standardized order for S. Check both endpoints $0,\nu$ of the mixture for S. For $Z=R,T$ and $a'=1,\ldots,b_j$ compute
$$
 z_{a'-1}=\frac{b_j}{a'}\frac{\sum_{|F'|=a'} Z(F')}{\binom{b_j}{a'}} .
$$
Here $F'$ is the set of flagged members. An empty set has cost zero. For $\beta>0$ this gives $\bar Z/\beta$ as the expected $z_X$ for $X$ binomial with parameters $b_j-1,\beta$, by cancelling one power of $\beta$. Use the original coefficients for the unit interval. For the shorter interval iterate on the coefficient list, recording the first entry then replacing adjacent entries $u,v$ by $.42u+.58v$ until the list is empty. These recorded entries suffice since a Bernoulli trial of probability $\beta$ can first be retained with probability $\beta/.58$ then succeed with probability $.58$. Conditional on how many were retained, the expected coefficient is precisely one of the recorded entries. Check the upper bounds against every coefficient. The comparisons at zero follow directly. The following are conservative lower bounds on the slacks, in coefficient units, and an upper bound on the loss at U controls from (24), over all flag sets and effective increments.
~~~
range  first (27)   second (27)  both relaxed  U loss
A      .00000503    .00000659    .00009106     .591637
B      .00000474    .00000674    .00009934     .592429
~~~
Use the parameters without rounding intermediate values. Section 8 of proof.md gives the interval procedure.

**Combining with (23).** Increase the three group counts from zero, holding $x_3$ fixed. In $n_q\Phi_{\lambda_2}(F+D_3 t)$ where $t=(e(1-x_3)-k)/n_q$, the negative derivative in $k_j$ is
$$
 b_j\Phi_{\lambda_2}(F+D_3t)+(1-b_jt)D_3\Phi'_{\lambda_2}(F+D_3t).
$$
Here $0\le t\le1/4$ throughout since $k\le e(1-a_3)$, $x_3\le a_3$ and $n\ge4e$. The derivative of the displayed quantity in $t$ is nonnegative by convexity. Its value at zero is $B_j$. After integration the first term of (26) together with (23) saves at least $R_*\beta\sum k_jr_j$ on the pool against (23) with zero groups, subject to the relaxed-case allowance. In the second term the same conclusion follows from (27), since (17a) covers $\beta\sum\sigma_j k_j$ with the dimension remaining after the pivot pair reservation. Use (20), multiplied by $R_*$, to bound the pool charge by the maximum over the applicable options of
$$
 \beta nH_f -R_*L_i(d-\sigma_P\beta e a_2),\qquad
 H_f=\Phi_{\lambda_2}(F+D_3(1-x_3)e/n)-R_*Q_i e/n. \tag{28}
$$
The small case uses $L_i=Q_i=0$, so this follows from (23) directly. If $\beta>.58$, add at most $e(.020\eta+.0035(1-a_3))<.00086$ for the relaxed comparisons.

### 3.4.5. Returning to the first pivot

We have $m=e(g-D)\ge .20 e$, $n=N-m>.80$, $N\ge .85$. With all mixed range and mask parameters,
$$
 .56<C_2<.59,\qquad .235<D_3<.28,\qquad P_F>.16,\qquad
 0\le Q_i\le(1-a_3)r_4<.09 .
$$
The price $H_f$ in (28) is increasing convex in $e/n$ for fixed $x_3$, since its derivative is at least $D_3(1-a_3)/2-R_*Q_i>0$. Thus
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
In the small case it is $(m-e x_2)C_2+e x_2 P_F$. The representative counts give these charges times $\beta$ up to mesh errors even at zero. Add (28) and the special and reserve charges to get (29). The $C_2$ removed from each U price in (24) has now been restored in $C_2s_a$. We have $0<A_o<.26$ on the full comparison domain. The numerator is positive by the ordinary formulas, nonnegative reservation and $nH_f>0$. The upper bound follows by the convexity and vertex check below.

For the two last incidences use
$$
 S_0=\xi\Pr(P=W=0),\qquad R_0=(1-\xi)\Pr(P=W=0)+\Pr(P=1,W=0).
$$
By (18) the two counts $s_a,s_u$ differ from $e S_0,e R_0$ respectively by at most $4e\eta_0$. This uses $A=0$ whenever $P=0$. When the fresh controls are disabled by the test on $L$ in the paired case we also have
$$
 2\Pr(P=W=0)-\nu\ge-4\eta_0/b_s. \tag{30}
$$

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

**Precision.** Use the actual grid widths first. At a fixed width there are at most $2\cdot4+8\cdot16+16\cdot16=392$ pool pattern counts, $2\cdot2\cdot4=16$ pivot pair counts and at most four more single counts needed in the ordinary or ungrouped positions. Each error is at most a unit $1/Q_0+o(1)$. Each count enters at most the two prices in (26), the separate ordinary estimate and the ungrouped count with coefficients of magnitude at most eight. This follows from the four prices below one in an individual group, (24), the 1-Lipschitz property and (25). Even 100 units per count costs below 50000 units. The control window error is at most one unit in count, costing at most 16 more in the two prices and one in the exceptional term. There is no division by a small group size in the error charges. Rounding the group allocation in (20) costs at most four units after multiplication by $R_*$. The stage-3 minimum window and trailing rotation contribute one unit each. Each use of (21) costs at most 53 units. In (31) when $\lambda_j=0$ we can replace $x_j$ by $a_j$ at an additional cost at most four times 53 units per width, by $|c+C_2-r_P|<2$, $D_3<1$, $0\le\Phi'_b\le1$ and the bound on the width changes in units of $h$. These are all covered by $2^{25}/Q_0$. The first mesh and two incidence errors cost at most $e\,2^{-40}$. The remaining integer, slot and schedule errors are $o(1)$.

### 3.4.6. Reducing to vertices

In the small case $i=0$ take $D\in[0,.04]$. At each other option take $D\in[.04,D_s]$, by the two algorithms of §3.3.1 and (19). Keep the empirical law, option, actual width case, mask pair and multiplier $\lambda$ fixed throughout. Use $0\le x_j\le a_j$, fixing $x_j=a_j$ at a capped mask $\lambda_j=0$. Take the closed interval of $e$ for the range. These extrapolations are after the width inequalities and allocation comparison. Their branch hypotheses need not hold at other points.

The numerator $N A_o$ in (29) is convex separately in $e,D$ and jointly in $x_2,x_3$ for these variations. Indeed its nonlinear part is
$$
 n H_f=n\Phi_{\lambda_2}\left((nF+D_3(1-x_3)e)/n\right)-R_*Q_i e.
$$
The perspective $n\Phi(t/n)$ is convex by Jensen with weights proportional to $n$. Its arguments $n,t$ are affine for each variation, and all the other terms are affine as well. The comparison $N A_o<.26 N$ therefore follows from the vertices. At zero use $A_o=P_F$. This justifies the bound used in the $\beta$ comparison. Another perspective, $N\Phi_\mu(A_o)$, is convex in $N,NA_o$ and increasing in the second argument. The remaining terms of (31) are affine in each stated variation. Thus it suffices to compare with (8) at the endpoints in $e,D$ and the specified width corners. At $e=0$ on range A use the limit at $p=1$, at most $\phi(\phi(\phi(c)))=\log(17/16)<.0874629$, still below $C_*$ with the mesh. Denote a positive endpoint by $E$.

## 3.5. Comparing with the line

The threshold $\widehat D$ and cost $\mathcal D$ are those of §4.4 in root.md. Here the local pattern $U$ has four symbols. By (H) its empirical mean cost $\mathbb E_\pi\mathcal D(A,U)$ paired with the anchor is at most $\widehat D+10^{-10}$. To compare with the line in (8), subtract $E\mathbb E_\pi\mathcal D(A,U)$ from the price in (31) and compare with $C_*$, allowing for this tolerance.

For each range, option $i$ and case $s$ we specify trial numbers $\lambda,b',g',r'$ and probabilities $t_j$. All $t_j$ lie strictly between $.000001$ and $.999999$. Define $f_j(1)=-\log t_j$, $f_j(0)=-\log(1-t_j)$. Put $q=P+W$ over the binary field and $\ell_q=1-\xi\mathbf1[q=0]$. For an atom $i'=(A,U,P,W)$ use the charges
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
 -\mathcal D(a',u)+\lambda G_s(i')+b'(2a'-1)+g'(q-1/2)
   +r'(2\mathbf1[p'=w'=0]-\nu)\right],
$$
where $a'$ is binary. The $b',g'$ terms have mean zero. The $r'$ term uses $0\le r'<.5$ and $r'=0$ except for options 6 and 7. In these two options its mean is at least $-4r'\eta_0/b_s$ by (30), allowing one selection error for each of the four symbols at $P=W=0$. This test uses only the disabled case, with no extra restriction when option 5 applies.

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
The same witness row will be used at every vertex of a fixed option, case and range. The slack on both mixed ranges is above $.00013$, covering $2^{-40}+240\eta_0+4r'\eta_0/b_s+10^{-10}$ after division by $E$. The added comparison terms including the tolerance for (H) are affine in $e$. Thus the endpoint comparison also holds at all intermediate points.

### 3.5.1. Numerical witnesses

In the next table, after the range, $i$ and $s$, read $\lambda,b',g',r'$ followed by $t_0,t_1,\ldots$, sixteen probabilities for $s=0$ and eight for $s=1$.
~~~
A 0 0 0.9990000000 1.0401680816 0.2800494266 0.0000000000 0.8285693398 0.8306444615 0.8388483819 0.8227946711 0.8568740259 0.8558358641 0.8855236152 0.8667399377 0.3704206870 0.3966899267 0.1501608990 0.1981494482 0.4304725892 0.4819560167 0.1162729665 0.1286369383
A 0 1 0.9990000000 0.6754997538 0.1002789191 0.0000000000 0.6345673529 0.0751248184 0.2417238824 0.0038695956 0.7572908549 0.1568450978 0.2025537818 0.0053363915
A 1 0 0.6084222264 0.8219895338 0.1920509811 0.0000000000 0.8211774162 0.8183864503 0.8377833462 0.8180061618 0.8567123721 0.8611080360 0.8948948937 0.8683103844 0.3305355138 0.3539682336 0.0732114404 0.1107401866 0.4210950370 0.4846604141 0.0492320359 0.0552501042
A 1 1 0.6140560409 0.5871351429 0.1418981452 0.0000000000 0.5825071114 0.0431988591 0.1211626439 0.0001196991 0.7736855887 0.1263249366 0.1196769432 0.0010545016
A 2 0 0.4810782832 0.7477965760 0.1637612531 0.0000000000 0.8255778139 0.8195957736 0.8378575352 0.8163711945 0.8639991819 0.8765503778 0.8997725137 0.8688817498 0.2977403404 0.3357606069 0.0429262038 0.0701437290 0.4196316042 0.4895118843 0.0278185306 0.0313737873
A 2 1 0.4859426489 0.5596423581 0.1459664407 0.0000000000 0.5463711577 0.0297691256 0.0751227252 0.0000110709 0.7892211693 0.0758681348 0.0666233064 0.0001400867
A 3 0 0.3158026076 0.6483948280 0.1265423767 0.0000000000 0.8279592509 0.8049767782 0.8394006725 0.8142759153 0.8754588821 0.8722463417 0.9098837463 0.8696487760 0.2571575220 0.2826957953 0.0117294492 0.0140121863 0.4232292910 0.5067037207 0.0067851599 0.0077015462
A 3 1 0.3194290093 0.5263577813 0.1537249748 0.0000000000 0.4606581860 0.0110382432 0.0225144983 0.0000012000 0.8770940967 0.0871570378 0.1541558009 0.0152338058
A 4 0 0.2340972684 0.5962896194 0.1147302890 0.0000000000 0.8369795257 0.8140010472 0.8422170738 0.8136782250 0.8754293374 0.8706057368 0.9036931848 0.8910173975 0.2180614390 0.2518514260 0.0035071306 0.0039925919 0.4284080815 0.5236856336 0.0220533859 0.0326003828
A 4 1 0.2371946329 0.5123109407 0.1578021196 0.0000000000 0.3822329121 0.0037297084 0.0065602795 0.0000012000 0.8478587324 0.1590746465 0.1808093793 0.0796117849
A 5 0 0.2097918317 0.5805621935 0.1099315582 0.0000000000 0.8351586601 0.8137805735 0.8422161284 0.8139537204 0.8788166841 0.8707902493 0.9115873043 0.8825180275 0.2047173871 0.2409036009 0.0020351768 0.0023190488 0.4269902875 0.5241605251 0.0211490719 0.0302958692
A 5 1 0.2126820317 0.5086505902 0.1587808276 0.0000000000 0.3503895516 0.0022492698 0.0037642124 0.0000012000 0.8568251319 0.1451163647 0.1893608766 0.1434567397
A 6 0 0.4826515481 0.8774863294 0.5396629988 0.4090695639 0.7884787663 0.7746325723 0.7909529603 0.7669413505 0.9052701657 0.8932203497 0.9270145565 0.8940007585 0.1902014070 0.2507304546 0.0260512958 0.0341577645 0.2067545549 0.3737016519 0.0190343187 0.0280145991
A 6 1 0.4865121598 0.5774992115 0.1932707028 0.0470007260 0.5196335246 0.0222370168 0.0716126023 0.0000112198 0.7716834886 0.0490599350 0.0831164341 0.0003891507
A 7 0 0.3174329400 0.7310192858 0.4027615881 0.2621358297 0.7990371205 0.7898393013 0.8034237847 0.7745911679 0.8981890566 0.8883830735 0.8797932026 0.8623388125 0.1668380192 0.2108099506 0.0080660562 0.0101156097 0.2442852921 0.3377112301 0.0145777158 0.0309074175
A 7 1 0.3197408592 0.5264151852 0.1537089081 0.0000000000 0.4608918381 0.0110708339 0.0225923320 0.0000012000 0.7982077954 0.0840375048 0.0680472077 0.0001848372
B 0 0 0.9990000000 1.0397689848 0.2746612305 0.0000000000 0.8279077499 0.8292926928 0.8391514835 0.8223494630 0.8561320347 0.8546203713 0.8847904276 0.8666104062 0.3691435524 0.3957409989 0.1450138315 0.1939225063 0.4313239260 0.4816497060 0.1163066135 0.1287586350
B 0 1 0.9990000000 0.6751300974 0.0976131338 0.0000000000 0.6386805407 0.0732580487 0.2418479103 0.0038695956 0.7576794187 0.1570329171 0.2026577033 0.0051618461
B 1 0 0.5868658584 0.8091899308 0.1817707427 0.0000000000 0.8222448863 0.8161389734 0.8381067563 0.8171957433 0.8581694672 0.8587018954 0.8946827439 0.8682782729 0.3243258443 0.3523068216 0.0652843486 0.1001579760 0.4218951313 0.4849440706 0.0454901424 0.0511364650
B 1 1 0.5931417008 0.5820803933 0.1399507682 0.0000000000 0.5783043241 0.0414179503 0.1138095802 0.0000870602 0.7788826386 0.1013359924 0.0957893045 0.0003782745
B 2 0 0.4682951747 0.7397818869 0.1554011907 0.0000000000 0.8257280245 0.8185044214 0.8382630460 0.8156444037 0.8644323525 0.8753118026 0.8993687793 0.8688145436 0.2947661062 0.3329020253 0.0395787208 0.0654979054 0.4210617592 0.4901719420 0.0258584812 0.0292042316
B 2 1 0.4737647083 0.5565222432 0.1440291622 0.0000000000 0.5428814839 0.0286805437 0.0709313960 0.0000082565 0.7881430631 0.0711840488 0.1226676510 0.0019533165
B 3 0 0.3085557653 0.6433376274 0.1284774260 0.0000000000 0.8299654841 0.8145643143 0.8401872685 0.8100369950 0.8750244066 0.8703078911 0.9116880327 0.8680833401 0.2541623373 0.2842089685 0.0109507276 0.0124422418 0.4241727459 0.5097047849 0.0063539827 0.0090200489
B 3 1 0.3119500049 0.5243295056 0.1518879175 0.0000000000 0.4562709779 0.0104408889 0.0207432638 0.0000012000 0.8046949195 0.0450004127 0.1060110736 0.0028829000
B 4 0 0.2312491291 0.5940607452 0.1114153797 0.0000000000 0.8346397271 0.8136188914 0.8421429545 0.8119886463 0.8760233187 0.8707470539 0.9006970601 0.9048354229 0.2163052209 0.2485515263 0.0033160157 0.0037794529 0.4281393918 0.5243645855 0.0169258845 0.0250900824
B 4 1 0.2341530380 0.5109905722 0.1558189151 0.0000000000 0.3804499919 0.0036296909 0.0061938349 0.0000012000 0.8512738627 0.1570749029 0.1889638415 0.1022463066
B 5 0 0.2076606258 0.5787923196 0.1067685517 0.0000000000 0.8349507452 0.8134033999 0.8421424216 0.8135392289 0.8800635447 0.8709280597 0.8982999582 0.8885261722 0.2093440226 0.2360154578 0.0019326854 0.0022048032 0.4267557514 0.5248396779 0.0201407252 0.0287919709
B 5 1 0.2103755774 0.5074052276 0.1568181434 0.0000000000 0.3492382886 0.0022066411 0.0035699245 0.0000012000 0.8578215293 0.1446416850 0.1897930656 0.1502412996
B 6 0 0.4688757606 0.8648218118 0.5255174536 0.3965894248 0.7890949268 0.7755066685 0.7893903476 0.7678021098 0.9049001954 0.8929304149 0.9161241940 0.8926597820 0.1890473653 0.2486211856 0.0244162926 0.0319312721 0.2214120674 0.3637617904 0.0174920682 0.0299782002
B 6 1 0.4742895522 0.5726165405 0.1866483747 0.0422338588 0.5182849627 0.0219035832 0.0678703617 0.0000083642 0.6796310089 0.0702048192 0.1338151257 0.0000083642
B 7 0 0.3099696387 0.7232927565 0.3926555534 0.2541969187 0.7994082405 0.7903261536 0.8084569248 0.7752615383 0.8979213370 0.8882554862 0.8756252993 0.8611108544 0.1660100836 0.2094426744 0.0074586963 0.0093412539 0.2400328933 0.3472773036 0.0146883945 0.0303035589
B 7 1 0.3122474248 0.5243773533 0.1518669903 0.0000000000 0.4565151375 0.0104734140 0.0208155567 0.0000743898 0.8976591040 0.1112041658 0.1357307143 0.0061184191
~~~

The finite comparison can be repeated as follows.
~~~
for each mixed range A,B:
    for i = 0,...,7 and s = 0,1:
        read the fixed trial row and compute all sixteen M entries
        for every positive endpoint E of the range:
            use D in {0,.04} for i=0, otherwise {.04,D_s}
            independently for j=2,3 take (lambda_j,x_j) from
                {(0,a_j),(beta_j,0),(beta_j,a_j)}
            compute R_*, H_f, J_d, A_o
            check 0 < A_o < .26 and (32) for each of the four symbols
~~~
Using §8's outward arithmetic, the least slacks of the 1152 tests in A and 2304 tests in B exceed $.00013324$ and $.00021741$ respectively. The separate group tests use no vertex data.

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
.07427   .53952542   .76601409   .50000000   .79486008
.195     .53968864   .76624583   .50000000   .79510055
~~~
At both endpoints $.07<\Gamma<.08$. The gaps
$$
 -\left[2.5-\Gamma+M_H+(T(E,0)+2^{25}/Q_0-C_*)/E\right]
$$
exceed $.0038257$ and $.69050$, respectively. For the power in $Z_{0j}$ halve the exponent and square the result as in §8. The comparisons cover the width and (H) tolerances. Interpolation at fixed empirical law finishes (8).
