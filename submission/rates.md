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

On A and B let $d$ be the inherited length at stage 2, $D=d/e$, $b_s=.4$, $\xi=2b_s=.8$, $g=1-b_s=.6$ and $D_s=gH(1/(2g))$. The subscript in $D_s$ here refers to the selected fraction, so this is the same constant in both width cases. Write
$$
 N=1-2e,\qquad n=N+eD,\qquad m=e(g-D).
$$
The $N$ tail positions have first-mask zero fraction $\beta$. The ordinary window of length $m$ in this tail completes the second pivot after the inherited and special positions. The $n$ positions outside the second pivot consist of the rest of the tail and $ge$ positions of the first mask coming from $W$.

Use the actual limiting empirical law of $(A,U,P,W,J_0)$ from §3.2.1. Write $q=P+W$ and $\pi$ for the marginal on $(A,U,P,W)$ supported on the twelve cells $A\le P$. Both $A$ and $q$ are balanced by the two slabs. We have $\Pr(J_0=1)=b_s$. Selection requires $q=0$, and at each of its six cells $i$,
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

Keep $a,\eta,\nu,r_j,\sigma_j$ of §3.3.1, with $j=2,4,S$. Use $y'=u/n$ for the stage-2 entering uncertainty fraction outside the pivot, and $k=\sum k_j$. Let the fresh-control groups be enabled when the test on $L$ in (17a) allows them. Define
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
 Q_i&=(1-a)Z_i+\mathbf1_{i\le5}\eta\,(r_S-\sigma_S L_i-Z_i)_+ .
 \end{aligned}
$$
Here $(x)_+=\max(x,0)$ and option 5 is the same for either status. By (17a) we obtain
$$
 y'\sum_j r_j k_j
 \ \ge\ \min_{i\ \mathrm{applicable}}\{L_i d+e y' Q_i\}
       -3/Q_0-o(1). \tag{20}
$$
For $y'>0$ consider the continuous problem charging a price $l\ge0$ per dimension. The maximum of reward minus cost, divided by $e y'$, fills the $1-a$ budget with the best ordinary kind including zero, replacing up to $\eta$ by kind $S$ when enabled and more profitable. This gives the formula for $Q_i$ as a function of $l$. The optimum reward is the minimum after adding back $ld$ in the original units, by the supporting lines to the upper boundary of the polygon of feasible costs and rewards with unused budget allowed. This also follows by linear programming duality, since zero counts are feasible and the polygon is bounded. The comparisons
$$
 0<\sigma_2<\sigma_S<\sigma_4,\qquad
 0<r_2<r_S<r_4<.1,\qquad 0<l_f<l_m<l_2<l_S<1
$$
follow by rational arithmetic. Thus the only necessary breakpoints are those displayed. Indeed $S$ has larger net reward than pairs up through $l_2$ and overtakes quartets at $l_f$. Above $l_S$ the net maximum is zero. Rounding each count down to its grid costs at most $3/Q_0+o(1)$. At $y'=0$ option 5 gives zero.

### 3.4.3. The next two width tests

In (6) and in the following estimates use these parameters.
~~~
range p       beta2   beta3
A     1       .21104  .07858
B     .96777  .20905  .07361
H     0       0       0
~~~
We deal first with A and B. Write $\delta_j$ for the chosen width divided by $h$ at step $j=2,3$ and $x_j=\delta_j/e$. For a width test let $\mathcal I$ be the sum of the terms $u'I_0(w'/u')$ over all groups in its binomial product $Q$, with normalized group length $u'$ and zero count $w'$, using zero for empty groups. This includes each U control class separately in (F1), but excludes $Q_c$ and the discrepancy counts $z_g$. Then $Q\le 2^{-h\mathcal I}$ and
$$
 \min(ae,\mathcal I)-53/Q_0-o(1)\le\delta_j\le ae+o(1). \tag{7}
$$
Indeed if there is a next grid point, its failure gives width greater than its own deficit. When testing that next width use the same tag and any already determined control guesses. All the classes in (F1) except the retained noncontrols and deferred positions remain unchanged. In either stage we transfer normalized mass $t\le1/Q_0+o(1)$ between these two sets. Splitting off that mass can only increase the summed deficit by concavity of entropy, then merging into the deferred set of previous tested length $B$ reduces it by at most $(B+t)H(t/(B+t))\le H(t)$ by the entropy of a group indicator. Use $H(1/Q_0)<52/Q_0$. At the last grid point (7) follows from proximity to the cap.

If $\mathcal I\le ae$ take $\lambda_j=\beta_j$ and otherwise take $\lambda_j=0$. By (7) the tag cost beyond the constant $e$ can use
$$
 -\mathcal I\ \le\ -(1+\lambda_j)\mathcal I+\lambda_j\delta_j+53/Q_0+o(1). \tag{21}
$$
When $\lambda_j=0$ the width differs from $ae$ by at most $53/Q_0+o(1)$. In the second summand in parentheses in (F1) there is a charge $-M_0/h$ in place of the pivot log mass. For this summand use (21) with **only** the free-row deficit on both sides, keeping the choice of $\lambda_2$ by the full deficit. This is valid since that smaller deficit is nonnegative and at most the full one. Keep $-M_0/h$ separately. Neither use modifies the control probability $Q_c$.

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

**Accounting for a repeated deferral.** Put $v=\max(x_2,x_3)$, $w_*=\min(x_2,x_3)$, $\gamma=\min(1,\delta_3/\delta_2)$ if $\delta_2>0$ and $\gamma=0$ otherwise. At entry to stage 3 let $t_2$ be the uncertainty in its inherited positions, $w_q$ the uncertainty in the $n_q=n-2k_2-4k_4-4k_S$ outside positions, $w_b$ the uncertainty in all groups and $a_b$ the part of it selected. The rotation leaves at least $\gamma t_2$ inherited uncertainties deferred. The minimum window outside has length $m_3=e-k-\delta_2$, with at most $m_3 w_q/n_q$ uncertainties. If $m_3>0$, its trailing rotation leaves at most the fraction $1-(\delta_3-\delta_2)_+/m_3$ of this bound retained. For $m_3=0$ there are none retained there. The resulting variable rate is at most
$$
 (U_3-D_3\gamma)t_2+
 \left(F+D_3\frac{e(1-v)-k}{n_q}\right)w_q+
 Fw_b+D_3a_b . \tag{22}
$$
All group selections are retained. This formula accounts for uncertain selections of any kind, including those where a fresh control has a nonzero discrepancy.

For stage 2 let $a_o$ be the uncertainty in its ordinary window, $s_a$ that of its selected specials, and $s_u$ that on the other $ge$ positions of $W$. Then
$$
 u=N\beta-a_o+s_u,\qquad a_o\le m\beta .
$$
The outside positions before the second mask have uncertainty $u_q=n_q y'$ to within the permutation mesh errors by §3.3.2. Using the second term of (22) on their surviving uncertainties, (21) gives a charge at most
$$
 y'n_q\Phi_{\lambda_2}\left(F+D_3\frac{e(1-v)-k}{n_q}\right). \tag{23}
$$
For free rows in the groups the analogous charges are $P_C$ on a selected initially uncertain position and $P_F$ if unselected, by (22). These are valid for a fixed full control type, which determines the free group sizes.

### 3.4.4. Charging the control symbols and the exceptional input

The following calculation also specifies finite tests for the selector constants in (17a). Here we use **individual bits** within one group of size $j'$ with a given entering input $x$, status if applicable, and subset of initially uncertain members. Ignore the other members in charging. Given the selected member and each mask test, assign these costs.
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

**The pivot charge.** Let $B_*$ be the uncertainty entering the deferred positions of step 2, all in the ordinary window. For noncontrol retained positions the $2^r$ guesses in (F1) and pivot deficit give $C_2$ each when uncertain. On deferred uncertain positions use the first term of (22). Including the amounts removed in (24) gives total pivot cost
$$
 C_2(a_o+s_a)-[C_2-\Phi_{\lambda_2}(U_3-D_3\gamma)]B_*.
$$
Since $B_*\ge a_o\delta_2/m$ by the trailing rotation and $\gamma\delta_2=e w_*$, convexity bounds this from above by
$$
 C_2(a_o+s_a)-\frac{a_o}{m}e J_d,\qquad
 J_d=(C_2-P_C)x_2+(P_C-P_F)w_* . \tag{25}
$$
In particular the small ratio defining $\gamma$ introduces no division of an additive error.

For the exceptional contribution of (F1), the U class has $r'=b'$ and no pivot deficit. Its excess over (24) with $C_2$ restored is at most $.59$ per control by the test below for $G_*-\Phi_{\lambda_2}(G_*)$. The other uncertain pivot positions have excess at most $1-C_2<.44$ each. Indeed $t-\Phi_{\lambda_2}(t)$ is increasing and their unit survival charges are at most one. There are at most $M_0$ of the latter positions and at most $\nu k_S h+h/Q_0+O(1)$ uncertain fresh controls, writing $k_S$ here in normalized units. The extra cost is covered by the exceptionally small mass $2^{-M_0}$ itself, since
$$
 M_0/h\ge e(1-D_s-\eta)-o(1),\qquad
 .56(1-D_s-\eta)>.59\nu\eta.
$$
Allow $.59/Q_0$ for the mesh. This proves (25) together with exactly the same group prices for the two contributions. The width credit of (21) is still included only once.

**A common dimension budget.** For each group compute $R$ as $\log$ of the average of $2^V$ over all two or eight increments. Compute $T$ as $\max V$ for pairs or ordinary quartets. For a fresh control use instead
$$
 T=\log\max_{b'=0,2,4,6}\frac{2^{V(b')}+2^{V(b'+1)}}2 .
$$
For each sum keep the widths and price multipliers fixed. After the preceding upper bounds we may enlarge the charge with $Q_c$ by summing over all full types, even those that would have selected other widths or multipliers. For a fixed type the counts in each price are fixed, and dropping width restrictions in this sum only enlarges it. This sums the product of $2^V$ over the distribution of uniform $v_I$ and independent fair effective low bits. Average the low bits first. The product of group averages is determined by the base type in (K). Summing (K) over types now gives the upper bound
$$
 S(h)\left[2^{\sum R}+\operatorname{poly}(h)2^{\sum T-dh}\right], \tag{26}
$$
where sums are over individual groups. Indeed with independent uniform base symbols the mean factors, and in the other term there are polynomially many types with charges bounded by the products of the separate maxima. This argument uses no independence assumption on the outputs of $M$.

**Finite group comparisons.** Put
$$
 B_j=b_jP_F+D_3\Phi'_{\lambda_2}(F),\qquad b_2=2,\quad b_4=b_S=4.
$$
At each input and status average $R,T$ over flag words with independent flag probability $y'$. Use bars for these two averages. As in §3.3.2 the actual sums differ from the corresponding sums of averages by at most the mesh allowance. For S the standardized order permutes flags, so the two averages are independent of $x$. In this case use the mixture with the actual proportion of U controls. More precisely, if $k_U$ is the normalized number with U controls, $k_U\le\nu k_S+1/Q_0+o(1)$. Charge any excess in the sum by this count error, then use a mixture in $[0,\nu]$. An empty collection contributes zero. For $y'\le.63$ the comparisons are
$$
 \bar R\le y'(B_j-r_j),\qquad
 \bar T\le y'(B_j-r_j+\sigma_j). \tag{27}
$$
On $[0,1]$ the same inequalities hold with $.003$ added inside the parentheses for pairs and ordinary quartets and $.030$ for S.

To reproduce these finite tests, use the four mask pairs $\lambda_2,\lambda_3$ in each mixed range and every $x$ for the two ordinary kinds, using the standardized order for S. Check both endpoints $0,\nu$ of the mixture for S. For $Z=R,T$ and $a'=1,\ldots,b_j$ compute
$$
 z_{a'-1}=\frac{b_j}{a'}\frac{\sum_{|F'|=a'} Z(F')}{\binom{b_j}{a'}} .
$$
Here $F'$ is the set of flagged members. An empty set has cost zero. For $y'>0$ this gives $\bar Z/y'$ as the expected $z_X$ for $X$ binomial with parameters $b_j-1,y'$, by cancelling one power of $y'$. Use the original coefficients for the unit interval. For the shorter interval iterate on the coefficient list, recording the first entry then replacing adjacent entries $u,v$ by $.37u+.63v$ until the list is empty. These recorded entries suffice since a Bernoulli trial of probability $y'$ can first be retained with probability $y'/.63$ then succeed with probability $.63$. Conditional on how many were retained, the expected coefficient is precisely one of the recorded entries. Check the upper bounds against every coefficient. The comparisons at zero follow directly. The following are conservative lower bounds on the slacks, in coefficient units, and an upper bound on the loss at U controls from (24), over all flag sets and effective increments.
~~~
range  first (27)   second (27)  both relaxed  U loss
A      .00000380    .00000752    .00002995     .581565
B      .00000410    .00000843    .00004278     .582440
~~~
Use the parameters without rounding intermediate values. Section 8 of proof.md gives the interval procedure.

**Combining with (23).** Increase the three group counts from zero, with $v$ held fixed. In $n_q\Phi_{\lambda_2}(F+D_3 t)$ where $t=(e(1-v)-k)/n_q$, the negative derivative in $k_j$ is
$$
 b_j\Phi_{\lambda_2}(F+D_3t)+(1-b_jt)D_3\Phi'_{\lambda_2}(F+D_3t).
$$
Here $0\le t\le1/4$ throughout since $k\le e(1-a)$, $v\le a$ and $n\ge4e$. The derivative of the displayed quantity in $t$ is nonnegative by convexity. Its value at zero is $B_j$. After integrating and using (27), the first term of (26) gives saving at least $y'\sum_jk_j r_j$ against (23) with zero groups. For the second term use the same argument with the $T$ prices and apply $y'\sum_j\sigma_j k_j\le d$ from (17a). In either case (20) gives an upper bound, maximized over applicable options, of
$$
 H_f u-L_i d,\qquad
 H_f=\Phi_{\lambda_2}\left(F+D_3(1-v)e/n\right)-Q_i e/n . \tag{28}
$$
For $y'>.63$ add at most $e(.030\eta+.003(1-a))<.00108$ to this rate for the relaxed tests. We will absorb this at the first mask.

### 3.4.5. Returning to the first pivot

Use (25) and (28). The bounded quantities needed here and at all later extrapolated points satisfy
$$
 \begin{aligned}
 .56<C_2<.59,\quad &.235<D_3<.28,\quad P_F>.16,\quad
 0\le Q_i\le (1-a)r_4<.09,\\
 P_F\le H_f&\le\Phi_{\lambda_2}(F+D_3(.075)/(.85))<.22,\qquad
 C_2-(C_2-P_F)a/.20>.26.
 \end{aligned}
$$
These use the parameters of §§3.3.1 and 3.4.3 for the eight choices of range and mask pair, and the formula for $Q_i$. The function $\Phi_{\lambda_2}(F+D_3(1-v)t)-Q_i t$ is convex increasing for $t\ge0$, since its derivative is at least $D_3(1-a)/2-Q_i>0$. As $m\ge .20 e$ and $J_d\le(C_2-P_F)a$, the coefficient of $a_o$ is positive. Thus we may substitute $a_o=m\beta$ in (25) plus (28) up to the mesh errors. This gives
$$
 A_o N\beta+C_2s_a+H_f s_u-L_i eD,\qquad
 A_o=\frac{C_2m-eJ_d+(N-m)H_f}{N}. \tag{29}
$$
In particular $0<A_o\le.22+.59\cdot .6\cdot .075/.85<.26$.

For the two last incidences use
$$
 S_0=\xi\Pr(P=W=0),\qquad R_0=(1-\xi)\Pr(P=W=0)+\Pr(P=1,W=0).
$$
By (18) the two counts $s_a,s_u$ differ from $e S_0,e R_0$ respectively by at most $2e\eta_0$. This uses $A=0$ whenever $P=0$. When the fresh controls are disabled we also have
$$
 2\Pr(P=W=0)-\nu\ge-2\eta_0/b_s. \tag{30}
$$

Add the first-mask rate from §3.4.1, $2e$ for the next two tags, $pe$ from (6) and $\lambda_j\delta_j$ from (21). For each option $i$ and actual width case $s$, choose a nonnegative multiplier $\lambda<1$ as given below. Add the nonnegative quantity $e\lambda(D-B_s+2^{-41})$ from (19). This turns the first deficit into $-(1+\mu)N I_0(\beta)$ where $\mu=(1-s)\lambda$. Here $B_s$ is the selected width bound of (19) with its actual label law. Put $c_s=D_s+(1-s)/2$. Applying the variational formula to the terms in $\beta$ gives an upper bound on the rate of the raw list by the maximum of
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_s
    +(\lambda-L_i)D-\lambda c_s+\lambda_2 x_2+\lambda_3 x_3]\\
 &\qquad+N\Phi_\mu(A_o)+e(C_2 S_0+H_f R_0)
   +262144/Q_0+e\,2^{-40}+o(1).
 \end{aligned}\tag{31}
$$

This includes $y'>.63$. In fact $u\le N\beta+ge$, $n\ge N$ imply $\beta>.63-.6\cdot.075/.85>.577$ in this case in the limit. In the variational formula the maximizing $\beta_*=\Phi'_\mu(A_o)$ is at most $1/(1+2^{-.26})<.55$. The second derivative of $I_0$ is at least $4/\ln 2$ in the interior, so the gap including the length factor $N$ is at least
$$
 2N(1+\mu)(\beta-\beta_*)^2/\ln 2>.00178 .
$$
The same comparison holds by continuity at the endpoints. Hence this gap covers the entire extra charge after (28).

**Fixed precision.** We spell out the allowance in (31). Work first at actual widths, including in (22) and (25). The minimum-window and trailing errors are each at most $1/Q_0+o(1)$ in normalized counts. In (22) the window error is multiplied by a fraction at most one and the two rotations cost at most one such error each. In (25) the count error is applied before multiplying by a price difference bounded by one, and the ordinary minimum substitution in (29) costs at most one more such unit. For the permutation estimates there are $2\cdot4+8\cdot16+16\cdot16=392$ pattern counts, each within one unit, where a unit means $1/Q_0+o(1)$. They enter (23) through counts with coefficients at most four and (26) through prices of absolute value at most eight. The latter follows directly from the four individual prices below one, (24), $\Phi_b(0)=0$ and the 1-Lipschitz property. The error of at most one unit in the control proportion times $k_S$ costs at most 16 units for either group sum and one for the exceptional charge. There is no division by a group count in these errors. The loss in (20) is at most three units. Each (21) costs at most 53 units. After (29) we can set each width with $\lambda_j=0$ exactly to its cap, changing that normalized width by at most 53 units. In (31) this costs at most four times the width change, since $eJ_d,e v$ are 1-Lipschitz in either width, $n,N\ge.85$, $e\le.075$ and all the price derivatives in their arguments are at most one. These bounds in total are below $262144$ units. The separate allowance $e\,2^{-40}$ in (31) covers the first mesh $e\,2^{-41}$ and the two incidence errors. Integer rounding, finite schedules and subexponential slot bounds contribute $o(1)$.

### 3.4.6. Reducing (31) to its endpoints

We upper bound the term $eR_0 H_f$ by
$$
 eR_0 P_F+e\max(R_0,.55g)(H_f-P_F).
$$
This only increases the price. Keep the empirical law, option, case, mask pair, $\lambda$ and other constants fixed throughout interpolation. Allow $0\le D\le D_s$, $0\le x_2,x_3\le a$, $x_j=a$ when $\lambda_j=0$, and the closed $e$ interval of the range being considered. These relaxations are made after the width inequalities and $y'$ tests have been used. We no longer require their hypotheses at auxiliary points.

On each of the two triangles $x_2\le x_3$ and $x_3\le x_2$ the modified bound is convex jointly in this pair of variables. It is separately convex in $D$ and in $e$. To see this let
$$
 Y=C_2m-eJ_d+nH_f,\qquad Z=eH_f,\qquad
 NA_o=Y-gZ.
$$
First $Y$ is convex in each stated variation. Indeed $nH_f$ is the perspective of $\Phi_{\lambda_2}$ with affine numerator $nF+D_3(1-v)e$, minus $Q_i e$. Here $v,w_*$ are affine on each triangle. The convexity of a perspective $n\Phi(t/n)$ for $n>0$ follows from Jensen with weights proportional to $n$. Also $Z$ is convex in the triangle variables at fixed $e,D$ by (28). In the other variations, $H_f$ is increasing convex as a function of $e/n$. This ratio is convex in $D$ and increasing convex in $e$ separately, as follows from $n=1-(2-D)e$. Multiplication by $e$ preserves convexity in $e$ for a nondecreasing convex function on this nonnegative interval, proving the assertion for $Z$.

The nonlinear part in these variables, up to affine terms, is
$$
 N\Phi_\mu((Y-gZ)/N)+\max(R_0,.55g)Z.
$$
It is jointly convex in $(Y,Z,N)$ and increasing in $Y$. At the formula values its derivative in $Z$ is nonnegative by $\Phi'_\mu(A_o)\le.55$. For an interior point first increase $Z$ to its chord value holding $Y$ fixed. By convexity in $Z$ this cannot decrease the expression. Then increase $Y$ to its chord and apply joint convexity with $N$ affine. This proves the required convexity. Use continuity at zero.

Thus it suffices to use the endpoints in $e,D$ and the corners $x_j=0,a$ respecting the cap restrictions. Splitting along the diagonal adds no vertices since the two caps agree. At $e=0$ the price excluding the mesh is at most $\phi(\phi(\phi(c)))=\log(17/16)<.087463$ because $p=1$ on A. This is below $C_*$ even with the mesh. A positive endpoint will be denoted by $E$.

## 3.5. Comparing with the upper line

For an atom $i'=(A,U,P,W)$ use the score
$$
 \mathcal L_{i'}=\kappa y_1(2\mathbf1[A=U]-1)+\kappa b_U+U\xi_0
$$
with $b_0,b_1$ from §4 of proof.md. By (H) the mean is at least $\kappa(V_*-10^{-10})$. To compare with (8) add $E\mathcal L_{i'}$ in expectation to our price and compare with $C_*+ED_*$, allowing for this tolerance.

For each range, option $i$ and case $s$ we specify trial numbers $\lambda,b',g',r'$ and probabilities $t_j$. All $t_j$ lie strictly between $.000001$ and $.999999$. Define $f_j(1)=-\log t_j$, $f_j(0)=-\log(1-t_j)$. Put $q=P+W$ over the binary field and $\ell_q=1-\xi\mathbf1[q=0]$. Use the atom charges
$$
 \begin{aligned}
 G_0(i')&=\ell_q f_{2A+U}(q)+\mathbf1[A=0] f_{4+2U+q}(P),\\
 G_1(i')&=\mathbf1[A=0]\ell_q f_{2U+W}(P).
 \end{aligned}
$$
Then $E_s\le\mathbb E_\pi G_s+120\eta_0$. For $s=0$ use
$$
 \begin{aligned}
 E_0&=H(q\mid A,U,J_0)+H(P\mid q,A,U,J_0)\\
 &\le g H(q\mid A,U,J_0=0)+H(P\mid q,A,U).
 \end{aligned}
$$
Selection fixes $q=0$. In the second term $A=1$ forces $P=1$. Each conditional entropy is bounded by cross-entropy with the indicated $t_j$, by concavity of binary entropy and its tangent. For $s=1$ apply the same argument directly to $E_1$. In either case the unselected atom masses can be replaced in the cross-entropy by $\ell_q\pi_{i'}$ using (18) with at most six errors of size $\eta_0$, each times a price below 20.

For $u,p',w'\in\{0,1\}$ and $i'=(a',u,p',w')$ put
$$
 M_{up'w'}=\max_{0\le a'\le p'}\left[
 \mathcal L_{i'}+\lambda G_s(i')+b'(2a'-1)+g'(q-1/2)
   +r'(2\mathbf1[p'=w'=0]-\nu)\right],
$$
where $a'$ is binary. The $b',g'$ terms have mean zero. The $r'$ term uses $0\le r'<.5$ and $r'=0$ except for options 6 and 7. In these two options its mean is at least $-2r'\eta_0/b_s$ by (30). This test uses only the disabled case, with no extra restriction when option 5 applies.

At each vertex take both $h_f=H_f$ and $h_f=P_F$ and form
$$
 h_0=.55g(H_f-h_f),\quad
 (V_{00},V_{01},V_{10},V_{11})
    =(\xi C_2+(1-\xi)h_f,0,h_f,0).
$$
Then $C_2 S_0+R_0 h_f=\mathbb E_\pi V_{PW}$. The maximum over the two rows after adding $h_0$ is exactly the modified incidence expression of §3.4.6 per unit $E$. For a fixed $U=u$ the entropy of $(P,W)$ plus its conditional mean of $M_{uPW}+V_{PW}$ is bounded by
$$
 \log\sum_{p',w'}2^{M_{up'w'}+V_{p'w'}}.
$$
This is the cross-entropy inequality for the distribution proportional to the four terms, equivalently Jensen applied to the log of their ratios to the actual probabilities on positive cells.

Consequently the finite test, for both $u$ and both $h_f$, is
$$
 \begin{aligned}
 D_*\ >\ &1.5+p+\lambda_2x_2+\lambda_3x_3-L_iD+\lambda(D-c_s)+h_0\\
 &+\frac{N\Phi_\mu(A_o)+262144/Q_0-C_*}{E}
 +\log\sum_{p',w'}2^{M_{up'w'}+V_{p'w'}}. \tag{32}
 \end{aligned}
$$
Use the same row of witnesses at every vertex of its range, option and case. We will have slack above $.0002$ on both ranges. This more than covers $2^{-40}+120\eta_0+2r'\eta_0/b_s+\kappa10^{-10}$ after division by $E$. All comparison terms outside (31) when interpolating, including correction for (H), are affine in $e$. This establishes the upper line for intermediate points as well.

### 3.5.1. Witnesses for the mixed ranges

In the following table the four numbers after $s$ are $\lambda,b',g',r'$ and the remaining numbers are $t_0,t_1,\ldots$, eight for $s=0$ and four for $s=1$.
~~~
A 1 0 0.61673444 0.66374020 0.22141311 0.00000000 0.80833427 0.80183229 0.85962250 0.85387431 0.29049671 0.32878152 0.15397617 0.17427102
A 1 1 0.62170135 0.40288561 0.13629868 0.00000000 0.55831209 0.05424818 0.29703554 0.00231229
A 2 0 0.48423289 0.57835241 0.19737844 0.00000000 0.80671841 0.79995657 0.86121237 0.85494959 0.26797085 0.30566364 0.11941550 0.13609929
A 2 1 0.48853307 0.36187595 0.13585214 0.00000000 0.53507955 0.04386234 0.23968558 0.00079106
A 3 0 0.32232817 0.46498800 0.17222744 0.00000000 0.80460174 0.79781288 0.86321117 0.85634663 0.23163741 0.26688170 0.06878220 0.07905187
A 3 1 0.32530877 0.30955823 0.13818821 0.00000000 0.48862753 0.02785413 0.14628582 0.00006699
A 4 0 0.23715182 0.39937419 0.16182373 0.00000000 0.80343731 0.79695985 0.86415199 0.85714667 0.20570966 0.23822229 0.03947535 0.04554944
A 4 1 0.23934372 0.28129076 0.14166939 0.00000000 0.44501422 0.01745297 0.08639204 0.00000481
A 5 0 0.21193973 0.37887559 0.15928155 0.00000000 0.80308427 0.79678722 0.86438006 0.85740452 0.19647462 0.22784602 0.03097272 0.03577600
A 5 1 0.21392948 0.27293198 0.14320267 0.00000000 0.42670302 0.01414584 0.06817949 0.00000147
A 6 0 0.48434624 0.67317321 0.49625775 0.35505916 0.77166783 0.76100069 0.88547517 0.87707772 0.19018814 0.25053183 0.08503003 0.11193827
A 6 1 0.48859430 0.37260030 0.17163032 0.03803418 0.51908386 0.03768666 0.23254381 0.00068002
A 7 0 0.32234230 0.52089430 0.36113256 0.21364467 0.78230633 0.77360071 0.87875393 0.87084451 0.17400177 0.21972513 0.05176556 0.06519542
A 7 1 0.32535924 0.30949048 0.13777308 0.00000000 0.48882288 0.02790986 0.14637168 0.00006719
B 1 0 0.59674854 0.65062768 0.21439148 0.00000000 0.80783777 0.80120753 0.86013433 0.85419613 0.28757709 0.32627799 0.14924191 0.16928931
B 1 1 0.60118675 0.39630099 0.13395687 0.00000000 0.55569151 0.05298694 0.28934299 0.00202799
B 2 0 0.47289452 0.57025778 0.19239249 0.00000000 0.80630701 0.79944652 0.86164320 0.85520191 0.26602085 0.30406426 0.11628788 0.13277221
B 2 1 0.47662257 0.35774801 0.13370058 0.00000000 0.53314584 0.04307548 0.23407438 0.00070270
B 3 0 0.31524810 0.45934114 0.16860908 0.00000000 0.80423522 0.79738589 0.86358360 0.85655748 0.22994476 0.26541070 0.06645192 0.07648810
B 3 1 0.31794367 0.30671303 0.13607980 0.00000000 0.48658737 0.02727748 0.14166155 0.00005705
B 4 0 0.23428564 0.39667732 0.15921027 0.00000000 0.80314857 0.79661093 0.86442107 0.85734745 0.20505786 0.23779085 0.03856439 0.04455605
B 4 1 0.23658473 0.27989176 0.13954968 0.00000000 0.44446084 0.01734473 0.08465086 0.00000435
B 5 0 0.20985581 0.37675912 0.15679372 0.00000000 0.80280340 0.79644459 0.86464350 0.85760034 0.19606034 0.22766785 0.03034633 0.03509703
B 5 1 0.21194201 0.27176842 0.14108618 0.00000000 0.42654274 0.01411929 0.06699182 0.00000135
B 6 0 0.47295760 0.66199606 0.48295268 0.34407517 0.77217126 0.76155601 0.88521082 0.87675833 0.18962244 0.24932413 0.08314633 0.10923125
B 6 1 0.47667995 0.36732226 0.16570115 0.03395623 0.51854489 0.03749141 0.22768648 0.00061191
B 7 0 0.31532974 0.51312297 0.35089548 0.20595766 0.78264208 0.77394273 0.87853765 0.87068623 0.17374875 0.21911173 0.05030399 0.06328051
B 7 1 0.31799988 0.30665048 0.13568112 0.00000000 0.48678205 0.02733209 0.14174914 0.00005723
~~~

For reproducibility the full comparison can be made as follows, with all parameters of §3 held at their exact rational values.
~~~
for each range A,B:
    for i = 1,...,7 and s = 0,1:
        take that row of witnesses and compute all eight M values
        for each positive endpoint E of the range and D in {0,D_s}:
            for j = 2,3 independently take (lambda_j,x_j) from
                    {(0,a),(beta_j,0),(beta_j,a)}
            compute v,w_*,J_d,H_f,A_o with e = E and check (32)
                    for each h_f in {H_f,P_F}, u in {0,1}
~~~
With the outward arithmetic of §8, the least slacks over the 1008 tests in A and 2016 tests in B exceed $.00021016$ and $.00020580$, respectively. The finite group tests in §3.4.4 use no vertex parameters. Those tests and (32) together certify the mixed comparisons.

### 3.5.2. Range H

Here take no groups, all later widths zero, $p=0$, $N'=1-e$ and $\rho=1-2H(P\mid A,U)$. The anchor is balanced, so $0\le\rho\le1$. By §3.2.2 and the binomial estimates, the inherited width at step 2 satisfies
$$
 e/2\ge d\ge e\rho/2-e\,2^{-41}
$$
in the limit. The first tag and pivot give $e/2+eH(P\mid U)-N'I_0(\beta)$ for ordinary zero fraction $\beta$. From (6) each residual uncertain bit costs at most one. At step 3 the binomial bound with $\phi(1)=c$ therefore charges $c$ on each entering uncertainty. At step 2 we have $c$ per uncertain pivot position and $\phi(c)$ per uncertain position outside, since the former is guessed at once and the latter passed to stage 3. These charges exclude the two tag lengths. Use the minimum window at step 2 to bound its uncertain count by $(e-d)\beta$ up to mesh error. Substituting the lower bound on $d$ increases the bound since $c\ge\phi(c)$. The variational formula on $\beta$ now gives total rate at most
$$
 e[2.5+H(P\mid U)]+T(e,\rho)+262144/Q_0+e\,2^{-41}+o(1)
$$
where
$$
 T(e,\rho)=(1-e)\phi\left(
   \frac{c(e-e\rho/2)+(1-2e+e\rho/2)\phi(c)}{1-e}\right).
$$
The same perspective argument gives separate convexity in $e$ and $\rho$. At each endpoint $E$ set $\Gamma=(T(E,0)-T(E,1))/E$ and use $T(E,\rho)\le T(E,0)-E\Gamma\rho$.

It remains to bound $H(P\mid U)+2\Gamma H(P\mid A,U)+\mathbb E\mathcal L$. For trial probabilities $q_0,q_1$ on $P=1$ given $U$, put $v_j=-\log(1-q_j)$, $w_j=-\log q_j$,
$$
 Z_{1j}=w_j,\quad
 Z_{0j}=v_j+2\Gamma\log(1+2^{(w_j-v_j)/(2\Gamma)}),\qquad
 M_H=\tfrac12\sum_{a'=0}^1\max_{j=0,1}
 [ Z_{a'j}+\kappa y_1(2\mathbf1[a'=j]-1)+\kappa b_j+j\xi_0].
$$
Use cross-entropy on the first entropy. When $A=1$ the bit $P$ is forced to one. When $A=0$ maximize the expected charge plus $2\Gamma$ times the conditional binary entropy by the two-term log sum as for (32). Since $A$ is balanced, $M_H$ is the desired upper bound.

Use $q_1=q_0\,2^{2\kappa y_1+\kappa(b_1-b_0)+\xi_0}$ and take $q_0=.5390972227$ for $E=.07427$ and $.5394222913$ for $E=.195$. On both, $.07<\Gamma<.08$ and $0<q_1<1$. The gaps
$$
 D_*-\left[2.5-\Gamma+M_H+(T(E,0)+262144/Q_0-C_*)/E\right]
$$
exceed $.01556$ and $.69998$ respectively. These comparisons cover the width and score errors also here. Interpolation in $e$ at fixed empirical law finishes (8).
