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

Let $d$ now be the inherited length divided by $h$, $D=d/e$, $N=1-3e$ the pool length, and $\beta$ its entering flag fraction from §3.1. Use the empirical law of $(A,U,P,Z)$, $Z=(W,\Omega)$ and $q=P+W$. Both $A$ and $q$ are balanced in the limit and $P\ge A$. Define
$$
 a_1=\mathbf1_{W=0},\quad
 a'_2=(r_U-1)a_1+\mathbf1_{\Omega=0},\quad
 a=a_1+a'_2,\qquad
 x=\mathbb E\!\left[\mathbf1_{q=0}\big((1+\vartheta)a_1+(1-\vartheta)a'_2\big)\right].
$$
Stars count as zero. The variables $a_1,a'_2$ are the two flag indicators. We use the following **comparison** allocations. In H, within $2^{-41}$ of the cap and in the mixed case $D<.036$, use $\vartheta=0$. For other mixed widths use
$$
 \begin{array}{c|cccc}
 D &[.036,.13]&[.13,.16]&[.16,.19]&[.19,.24]\\ \hline
 \vartheta&.035&.145&.19&.23 .
 \end{array}
$$
Use either permitted row at ties between adjacent intervals. These choices are for bounding the minimum, so they need not be known to the schedule. At each comparison $(1+\vartheta)(1-D)\le1$. Each zero-site list has $\ell/2+o(\ell)$ members on the slab. Thus even at an endpoint only $o(\ell)$ filling sites are needed. The two list densities tend to $2\mathbb E[\mathbf1_{q=0}a_1]$ and $2\mathbb E[\mathbf1_{q=0}a'_2]$. Taking the two length-weighted proportions gives $0\le x\le1$. By the cyclic average bound in §3.2 used twice, and minimization over all triples,
$$
 e(1-D)\chi\le e(1-D)x+2/Q_0. \tag{18}
$$
The source and reserve have initial flag counts divided by $h$ equal to $e(1-D)\chi$ and $e[\mathbb E a-(1-D)\chi]$ respectively.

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

In mixed bands let the widths of stages 2 and 3 be $e x_j$ with $0\le x_j\le a_j$. Let $\mathcal I$ at a stage sum $uI_0(y/u)$ over the tested sets of $Q_fQ_p$, of normalized lengths $u$ and zero counts $y$. A next grid point fails, hence its width exceeds its own deficit. Only the two noncontrol chain sets can change, transferring mass $z\le1/Q_0+o(1)$ to deferral, since each newly active pair moves at most one partner. Splitting off this mass increases the summed deficit by concavity. Merging it into a set of size $a$ reduces it by at most $(a+z)H(z/(a+z))\le H(z)$ by including the group indicator. At the last grid point use proximity to the cap. Thus $ex_j\ge\min(ea_j,\mathcal I)-53/Q_0$ in limits. Take $\lambda_j=\beta_j$ from §3.2 if $\mathcal I\le ea_j$, zero otherwise. The following quantity can therefore be added to a rate.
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
Thus after adding (20), replace the deficit factor by one weight $W_b(g)$ per outcome $b$. This works before requiring any independence. At each actual profile (F) bounds its multiplicity by a polynomial times the trial mean before width choice. With the weights inserted, enlarge the sum of these nonnegative trial contributions to all profiles at the same trial width, dropping the restrictions on how that width and the multipliers were chosen. There are only polynomially many width and multiplier choices. Legal guesses still require zero tests wherever ones are guessed.

For nonzero tags first average free $G$ rows, independent fair bits in the trial at each fixed tag, independently of the chain. Then extend the resulting nonnegative expression to all tags at $2^\ell$ times uniform mass, using the same fair-row expression at zero. Now $v_I,u,Z$ are uniform and independent. First compute prices with chain outputs treated as fresh fair bits. We justify this comparison below.

**Charges in bits.** A test with charge $g$ at zero and zero at one costs $\Phi_\lambda(g)$ after averaging by (R). Off the controls each retained surviving flag contributes one bit by summing over its two guesses. This also proves the stage-4 estimate of §3.2 using $\lambda=0$, one bit per surviving flag including completions. With (6) put
$$
 C_2=\Phi_{\lambda_2}(1),\qquad U_3=\Phi_{\lambda_3}(1),\qquad
 F=\Phi_{\lambda_3}(\tau),\qquad D_3=U_3-F,\qquad
 P_C=\Phi_{\lambda_2}(U_3),\qquad P_F=\Phi_{\lambda_2}(F).
$$
Apart from $pe$, tag lengths and (20), stage 3 charges $U_3$ per entering retained pivot flag and $F$ per other entering flag. Thus at stage 2 a noncontrol chain flag costs $C_2$ retained and $P_F$ deferred. The reserve costs $P_F$ per entering flag. Write $k_j,k$ for the normalized group counts, $n_q=N-\sum b_j k_j$ for ungrouped pool size. In mixed bands the stage-3 minimum and rotation bound the retained ungrouped flag count by the fraction
$$
 t=(e(1-x_3)-k)/n_q
$$
of its survivors, up to mesh errors. Use $g=F+D_3t$ on these free tests. Their charge is at most $\beta n_q f(t)$ for $f(t)=\Phi_{\lambda_2}(F+D_3t)$ by the permutation comparison. In H there are no groups, $U_3=F=c$ and each pool or reserve flag costs $P_F$ independently of the third pivot choice.

For a pivot pair let $o,t'$ be the origin and partner flags. The origin survives exactly at $z=0$. The charge is
$$
\begin{array}{c|cc}
 V&z=0&z=1\\ \hline
 \mathrm{inactive}&o+t'C_2&t'C_2\\
 \mathrm{active}&oF+t'C_2&t'P_F .
\end{array}
$$

In a pool group sum over flagged members, with survival price $U_3$ for the selected member and $F$ for the others. A prescribed test costs that price at zero and zero at one. A free test costs $\Phi_{\lambda_2}$ of that price. Write $V$ for the sum on ordinary groups and S with K control. On S work in standardized order. At fixed $z$ the high bits are fixed and the low input bit is a translation of $v_t$, since $T_x$ fixes 1.

For U fix the standardized effective symbol $a$ with low bit $l$. Keep selection $s_S(a)$ throughout. Compute three member sums $A_0(l),A_1(l),A_2(l)$ at (control test, discrepancy) $(0,0),(0,1),(1,0)$ using actual inputs $w=a,a+1,a$ respectively. With $\lambda=\lambda_2$ put
$$
 \begin{aligned}
 G_l&=\log(2^{A_0(l)}+2^{A_1(l)})-A_2(l),\qquad
 V(l)=A_2(l)+\Phi_{\lambda_2}(G_l)-C_2,\\
 a_l&=2^{A_0(l)}W_0(G_l),\qquad b_l=2^{A_1(l)}W_0(G_l),\qquad d_l=2^{A_2(l)}W_1(G_l).
 \end{aligned}
$$
Use $g=G_l$ on this U class. In the fair average, at each fixed guess change $v_t$ to $v_t+\zeta_t$ bijectively. At each effective low bit the sum over legal guesses averaged over the test is $(a_l+b_l+d_l)/2=2^{V(l)+C_2}$ by (R). This restores $C_2$ per U control separately from the member charge.

**Justification for one chain.** At fixed $v_I$, after free-row averaging and summing guesses, dependence on the chain factors over its positions. Only control factors also use their corresponding $Z$ input. Indeed partner tests use the orientation fixed by $v_I$, and an S factor uses only its control and its fixed high bits. Split $Z$ by its first one, including the all-zero case. Through the first one the inputs are fixed, each paying probability $1/2$, with tests zero. The next test if present is one. All later tests are independent fair bits even conditional on all inputs, by distinct free entries in that first-one column. Inputs after the first one stay uniform.

At a fixed prefix bit in a noncontrol position, half the contribution at zero is at most the fair average. For K it gives one term of the low-bit average with its correct probability. For U the fixed standardized input $l$ contributes $q_l/2$ with $q_l=a_l+b_{1-l}$, since the two guesses give opposite effective bits. At a fixed effective symbol, changing from sum 0 to 1 toggles only members 0 and 1, from 0 to 2 only member 0, and from 1 to 2 only member 1. Each member costs at most $U_3\le c$. Thus $G_l\ge1-c>0$, so $W_1(G_l)\ge W_0(G_l)$. Comparing $a_l,b_l$ at each common index and then $d_l$ with either gives
$$
 q_{1-l}\ge(2/3)^2 q_l,\qquad d_0+d_1\ge(2/3)q_l,\qquad
 \tfrac14(q_l+q_{1-l}+d_0+d_1)\ge q_l/2 .
$$
The left side of the last inequality is the fair average. The single forced one costs at most twice its fair average by nonnegativity. With at most $\ell+1$ choices for the prefix, the total is at most $2(\ell+1)$ times the fair product. This argument includes the stages with no controls.

For each pair or group put $Y_z=2^V$, averaging this quantity over the two effective low bits for S, and set
$$
 R=\log\operatorname{avg}_z Y_z,\qquad T=\log\max_z Y_z .
$$
After this averaging the product depends only on the base type. By (K), summing over the polynomially many types costs at most
$$
 S(h)\big[2^{\sum R}+\operatorname{poly}(h)2^{\sum T-dh}\big]. \tag{21}
$$
The sums are in individual bits. The uniform term factors over the blocks and the other term uses their separate maxima. No independence of the blocks of $Mv_I$ is assumed.

**Finite bounds.** At fixed entering symbols, activity and control status, average $R,T$ for the pivot pairs with independent flags of density $\chi$, and for the pool groups with independent flags of density $\beta$. These are the two permutation comparisons of §3.2 up to mesh errors. For S the standardized order permutes the flags. For inactive pivot pairs the means are $\chi(c+C_2),\chi(1+C_2)$. For active pairs the $R$ mean is $\chi[(1-\chi)r_0+\chi r_1]\le\chi r_P$ by the four flag words, where
$$
 r_0=\phi(F)+\log((2^{C_2}+2^{P_F})/2),\quad
 r_1=\log((2^{F+C_2}+2^{P_F})/2),\quad
 r_P=\max(r_0,r_1).
$$
The active $T$ mean is $\chi(F+C_2)$. Both $T$ means exceed their respective bounds on $R$ by at most $\chi\sigma_P$, since $1-c<\sigma_P$ and $F+C_2<r_P+\sigma_P$. This uses the full interval $0\le\chi\le1$.

For pool groups use $j=2,4,K,U$, the last two referring to control status on S ($b_K=b_U=4$). Put $R_*=1+.013\mathbf1_{\lambda_3=0}$, $B_j=b_jP_F+f'(0)$. For $\beta\le.58$ the means satisfy
$$
 \bar R\le\beta(B_j-R_*r_j),\qquad
 \bar T\le\beta(B_j-R_*r_j+\sigma_j). \tag{22}
$$
To check, use both choices of each $\lambda_j$, every $x$ on ordinary groups and standardized order on S, separately for K and U. For $Z=R,T$ start with the $b_j$ coefficients $(b_j/a)\operatorname{avg}_{|F'|=a}Z(F')$, $a=1,\ldots,b_j$, for flagged sets $F'$. The empty set costs zero. Cancelling one power of $\beta$ gives $\bar Z/\beta$ as their expectation at binomial index $(b_j-1,\beta)$ from zero. Check the first coefficient and replace adjacent entries $u,v$ by $.42u+.58v$ repeatedly until empty. These tests suffice by first retaining trials with probability $\beta/.58$, then succeeding at $.58$ and conditioning on the retained number. The minimum coefficient slacks exceed $.0000046,.0000065$ respectively. These numbers and all mask comparisons use §8's arithmetic.

In the mixed bands set $t_0=e(1-x_3)/N$. Then $0\le t\le t_0\le1/4$ since $N\ge4e$ and $b_j\le4$. Convexity gives
$$
 n_q[f(t)-f(0)]\le(N-k/t_0)[f(t_0)-f(0)]
 \le N[f(t_0)-f(0)]-k f'(0).
$$
Use continuity at zero. The ungrouped charge and the $\beta B_j$ terms together cost at most $\beta N f(t_0)$. By the control-window count the K and U prices give the mixture in (A), up to mesh errors. Only sums are used here. Condition (A) pays for the $\sigma_j$ and $\sigma_P$ differences in the second term of (21). Thus both terms save at least $R_*\beta\sum_{j=2,4,S}r_j k_j$ against the pool charge, up to errors.

In H every flag entering step 3 costs $c$ since both $U_3$ and $F$ equal $c$. Consequently the source charge is $C_2=c$ per entering flag and the reserve and pool charge is $P_F=\phi(c)$ per entering flag. This follows directly from (R) at the ordinary stages. No group estimates or permutation comparison are needed in H.

## 3.7. The common source for pairs and controls

Use option 0 with $L_0=0$ and $Q_0^{\rm opt}=0$ when $D<.036$ in the mixed bands. Also use it in H, with $a_2=a_3=0$ and $R_*=1$. The mesh constant $Q_0$ is distinct from the functions $Q_i^{\rm opt}$.

In the paired case put $d'=e(D-\sigma_P\chi a_2)\ge0$. At a dimension price $L\ge0$ put
$$
 Z(L)=\max(0,r_2-L\sigma_2,r_4-L\sigma_4),\qquad
 P_L(y)=(1-y)(r_K-L\sigma_K)+y(r_U-L\sigma_U).
$$
The continuous maximum reward in (A), divided by $h$, is the minimum over $L\ge0$ of
$$
 Ld'+e\beta\left[(1-a_3)Z(L)+(\eta_*-D)(P_L(\chi)-Z(L))_+\right].
$$
Indeed for a given price use an ordinary group or none at the best net rate $Z(L)$, replacing up to capacity by S if its net rate is better. The S capacity fits since $\eta_*<1-a_3$. Minimizing the supporting line in the cost and reward plane gives equality by finite linear programming duality. At $\beta=0$ the reward is zero. Rounding group counts down to their grids loses at most $3/Q_0+o(1)$ in normalized reward, since all coefficients are below one. Integer floors perturb the continuous optimum by $o(1)$ by the same piecewise linear formula with actual budgets. One may restrict the slope to $L\le2$, since at $2$ all group net rates are nonpositive and the objective thereafter cannot decrease.

Use
$$
 L_c=(r_4-r_2)/(\sigma_4-\sigma_2),\qquad L_p=r_2/\sigma_2 .
$$
By rational arithmetic $0<.0205<L_c<L_p<.46$, and $Z$ has breakpoints $L_c,L_p$. For $0\le L\le .0205$ omit the positive part entirely. From $.0205$ through $.46$ use the signed argument of the positive part. On each resulting interval the lower estimate is affine in $L$ at fixed $\chi,D,\beta$. For $L\ge.46$ keep only $.46d'$. Thus use the following seven options in order, with indices $1$ through $7$.
$$
 (L_i,\theta_i)=(0,0),(.0205,0),(.0205,1),(L_c,1),(L_p,1),(.46,1),(.46,0).
$$
At the last option $Z(.46)=0$. For positive options set
$$
 Q_i^{\rm opt}(D,y)=(1-a_3)Z(L_i)+\theta_i(\eta_*-D)(P_{L_i}(y)-Z(L_i)).
$$
Up to rounding the reward is at least
$$
 \min_{1\le i\le7}\{L_i d'+e\beta Q_i^{\rm opt}(D,\chi)\}. \tag{23}
$$

**Combining the source and reserve.** For each option put
$$
 \begin{aligned}
 J_i&=\begin{cases}
 (C_2-P_F)x_2&i=0,\\
 (C_2-c)a_2+(c+C_2-r_P)x_2-R_*L_i\sigma_Pa_2&i>0 ,
 \end{cases}\\
 A_o(y)&= f(t_0)-\frac eN R_*Q_i^{\rm opt}(D,y),\qquad
 v_* = P_F+(C_2-P_F)(1-D)-J_i.
 \end{aligned}
$$
Here $f(t_0)=\Phi_{\lambda_2}(F+D_3e(1-x_3)/N)$, also $P_F$ in H. After removing the tags, terminal $pe$ and width terms of (20), the variable charge after the first pivot is bounded by the maximum over the applicable options of
$$
 N\beta A_o(\chi)+eP_F\mathbb E a+e\chi(v_*-P_F)-eR_*L_iD . \tag{24}
$$
In the paired case the source before the dimension reservation costs at most
$$
 e\chi[(1-D-2a_2)C_2+(a_2-x_2)(c+C_2)+x_2 r_P].
$$
This includes $C_2$ for all flagged controls. In the simple case the trailing rotation permits at most $e\chi[(1-D)C_2-(C_2-P_F)x_2]$. Adding the reserve and the pool gives (24) using (23), and H follows from its flag charges directly.

Each $A_o(y)$ is nondecreasing and affine in $y$, since $r_K>r_U$ and $\sigma_K<\sigma_U$. At all vertices below $v_*>P_F$ and $0\le r_K-r_U+L_i(\sigma_U-\sigma_K)<.15$. The difference $v_*-P_F$ is affine in $D,x_2$ at fixed price choices, so these bounds extend to their intervals. By (18) we may replace $\chi$ by $x$ at mesh cost at most $8/Q_0$, using $1-D\ge1/2$ and the factor $e$ on every varying term.

Use a trial $\lambda\in(0,1)$ for (19), zero within $2^{-41}$ of the cap. Add $e\lambda$ times its slack whenever used. The tail terms combine by
$$
 N[\beta A_o(x)-(1+\lambda)I_0(\beta)]\le N\Phi_\lambda(A_o(x)).
$$

**Large pool densities.** For a mixed $D\ge.036$ with $\beta>.58$ the algorithm takes the simple pivot. Compare to option 1 of (24) at the same widths. Before replacing $\chi$ by $x$, the actual extra charge divided by $e$ is
$$
 \chi[(C_2-c)a_2+(c+P_F-r_P)x_2]+\beta R_*(1-a_3)r_4
 \le .014+.087\beta .
$$
Check these constants at the endpoints of $x_2$ for all mask pairs. For option 1, $A_o(x)<.179$ by the vertices below, including the limit at zero. Its optimizing density is below $.531$. The second derivative gives unused slack at least $2N(\beta-.531)^2/\ln2$. At $.58$ this exceeds $e(.014+.087\beta)$ by over $.00068$, using $N>.78$ and $e\le.0732$. The difference is increasing thereafter. Thus the same comparison applies without any groups at such densities.

**Total bound.** Use the chord of $\Phi_\lambda(A_o(x))$ on $0\le x\le1$. Set
$$
 v_0=v_*+\frac Ne[\Phi_\lambda(A_o(1))-\Phi_\lambda(A_o(0))],\qquad
 v_1=P_F .
$$
To charge the separate windows put
$$
 v_0^\pm=P_F+(1\pm\vartheta)(v_0-P_F),\qquad v_1^\pm=P_F,\qquad
 H_v=a_1v_q^+ + a'_2v_q^-.
$$
Then $\mathbb E H_v=P_F\mathbb E a+(v_0-P_F)x$, the exact linear charge after using the chord.
With the first charge, (6), (20), (24) and two more tags, the bound for an option at positive $e$ is
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_0+\mathbb E H_v-(1+\lambda)\mathcal B\\
 &\qquad+\lambda(D-1.5)-R_*L_iD+\lambda_2x_2+\lambda_3x_3]
 +N\Phi_\lambda(A_o(0))+2^{25}/Q_0+e2^{-38}+o(1).
 \end{aligned}\tag{25}
$$

**Meshes and vertices.** In units $1/Q_0$ allow nine per permutation count for at most $2\cdot4+8\cdot16+16\cdot16+4\cdot4+4=412$ counts. Even 100 times each such error suffices for the two means, ordinary charge and ungrouped counts since individual charges have magnitude below eight and the variational functions are 1-Lipschitz. Allow 100 more for the control window and mixture since an excess group changes either charge by at most 16. Allow eight for rounding (23), eight for (18), four for source or pool windows and rotations, $53$ per use of (20), and $4\cdot53$ per capped width replacement by $|c+C_2-r_P|<2$ and $0\le D_3<1$. These fit $2^{25}$ units. For the first width, lose at most $e2^{-41}$ from (19) or replace the actual $D$ by its cap endpoint within $2^{-41}$. In the latter comparison of (24) the change is bounded by $4e2^{-41}$ since $0\le L_i\le.46$, $|P_{L_i}(x)-Z(L_i)|<1$, $R_*\le1.013$ and $|C_2-P_F|<1$. These fit $e2^{-38}$.

Fix the empirical law and each discrete price choice. Take both endpoints for $e$ in the band. In a mixed band use both endpoints of $[0,.036]$ for option 0 and both endpoints of each comparison interval in §3.5 for positive uncapped options. Keep the allocation fixed throughout each interval, so $x$ depends only on the fixed empirical law. Use only $D=.24$ and $\vartheta=0$ when capped. Take $(\lambda_j,x_j)$ among $(0,a_j),(\beta_j,0),(\beta_j,a_j)$. In H take $D=0,.5$ uncapped and $.5$ capped with no later widths or multipliers. Branch conditions need not hold at extrapolated vertices. For each $y=0,1$, $NA_o(y)$ is separately convex in $e,D,x_2,x_3$ since $N f(e(1-x_3)/N)$ is a convex perspective with separately affine arguments, and $e Q_i^{\rm opt}(D,y)$ is separately affine. At positive mixed vertices $0<A_o(y)<.193$ and on option 1 $A_o(y)<.179$. At zero $A_o(y)=P_F<.179$. The chord expression in (25) is a convex combination of perspectives $N\Phi_\lambda(A_o(y))$ increasing in their second arguments $NA_o(y)$, plus separately affine terms. This proves the reduction to vertices, taking the continuous limit for the whole expression at zero. There with the mesh it is at most $\phi(\phi(\phi(c)))+2^{25}/Q_0=\log(17/16)+2^{-25}<C_*$.

## 3.8. Conditional comparisons

At each positive vertex use the auxiliary deficit in (25). Given $U,P,W$, the first test and any copy of it are fixed. An auxiliary test when present is charged by the variational formula of §3.5. Thus
$$
 \mathbb E H_v-(1+\lambda)\mathcal B\le\mathbb E V_{UPW},\qquad
 V_{uPW}=(1-W)[v_q^++(r_u-1)v_q^-]+(2-r_u)\Phi_\lambda(v_q^-).
$$
A repeated zero pays both site charges with its entropy counted once.

The full bucket matters here. Conditioning on $A$ can only decrease $H(W\mid P,U)$, so
$$
 H(P,W\mid U)+\lambda E_0
 \le H(P\mid U)+\lambda H(P\mid A,U)+(1+\lambda)H(W\mid P,U).
$$
Define $\mathcal L_s(X,Y)=s\log(2^{X/s}+2^{Y/s})$ for $s>0$ and $\mathcal L_0(X,Y)=\max(X,Y)$. The elementary inequality $sH(t)+(1-t)X+tY\le \mathcal L_s(X,Y)$ follows from nonnegativity of binary relative entropy or directly by differentiation.

Use the seven trial numbers $\lambda,b_0,b_1,b_2,g_0,g_1,g_2$ from a row below. The multiplier $\lambda$ is common throughout the corresponding vertex reduction. At the vertex itself set
$$
 \begin{aligned}
 b&=b_0+10b_1(v_*-.45)+100b_2(P_F-.17),\\
 g&=g_0+10g_1(v_*-.45)+100g_2(P_F-.17).
 \end{aligned}
$$
Then set
$$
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
 \frac{N\Phi_\lambda(A_o(0))+2^{-25}-C_*}{e}+\frac{b+Z_u}{2}<0. \tag{26}
$$
The same selected window passes (H) for every table. The tolerance in (H) is affine after multiplying by $e$.

Use trial 7 for option 0 uncapped in both mixed bands and trial 18 in H uncapped. Use trial 1 for **every** cap comparison. For positive uncapped options the following entries are trial numbers, with the four columns in the order of the intervals in §3.5.

~~~
band option I II III IV
A 1 2 4 0 13
A 2 2 11 0 10
A 3 2 3 4 13
A 4 14 15 5 12
A 5 16 15 15 12
A 6 17 15 15 15
A 7 6 14 3 4
B 1 2 8 9 13
B 2 2 8 9 10
B 3 14 11 12 13
B 4 14 15 5 13
B 5 16 14 15 12
B 6 17 16 15 5
B 7 6 14 11 8
~~~

Column $j$ indexes the table in §4.4. All entries are exact rationals.

~~~
trial j lambda b0 b1 b2 g0 g1 g2
0 3 0.197552 -2.656966 0.032952 0.005825 0.093256 0.272818 -0.084855
1 1 0 -2.849599 0.045912 0.009843 0.131359 0.488283 -0.016113
2 2 0.290863 -2.584767 0.023901 0.008431 0.077154 0.295729 -0.026712
3 3 0.215328 -2.639997 0.022113 0.007488 0.125473 0.245662 -0.038487
4 3 0.205427 -2.649123 0.029152 0.007756 0.114484 0.282973 -0.017231
5 3 0.224691 -2.630548 0.020808 0.008218 0.135688 0.231748 -0.035079
6 0 0.630997 -2.23077 0.026659 0.006047 0.10209 0.073348 -0.000368
7 0 0.999 -1.930112 0.032699 0.011607 0.174456 -0.019515 0.002215
8 3 0.210212 -2.647759 0.027429 0.013023 0.069215 0.31496 0.062376
9 3 0.200081 -2.655432 0.033822 0.009418 0.069949 0.320252 0.037015
10 4 0.159621 -2.696466 0.020913 0.011171 0.109846 0.245139 0.005726
11 3 0.215612 -2.642305 0.031448 0.014292 0.078764 0.357978 0.079505
12 3 0.20416 -2.650494 0.03135 0.009178 0.089255 0.296806 0.033557
13 4 0.16183 -2.692506 0.0218 0.010847 0.135818 0.243454 0.005421
14 2 0.302919 -2.573156 0.021737 0.014429 0.087395 0.247531 0.061922
15 3 0.248019 -2.61564 0.031721 0.010868 0.036171 0.388771 0.045431
16 2 0.406805 -2.484527 0.020495 0.013796 0.014785 0.246945 0.076916
17 0 0.638131 -2.213172 0.033251 0.002081 0.133514 0.08824 0
18 3 0.132201 -2.556287 0.041976 0 -0.049078 0.094724 0
~~~

At each positive $e$ endpoint a mixed band requires
$(2+7\cdot4\cdot2+7)3^2\cdot4=2340$ comparisons. H requires $(2+1)\cdot4=12$. Use $.0625$ for A, both $.0625,.0732$ for B and $.0732,.195$ for H. At all 7,044 comparisons $.001<t_u<.99$ and the slack in (26) exceeds $.000020$, covering $2^{-38}+10^{-10}$. Use §8's interval arithmetic. For $\mathcal L_s$ with positive $s$ evaluate $Y+s\log(1+2^{(X-Y)/s})$. The absolute exponent there is below 40, so compute the exponential as $((2^{z/4})^2)^2$ at exponent $z$. This completes (8).
