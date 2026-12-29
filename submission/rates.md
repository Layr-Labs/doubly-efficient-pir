# 3 continued. Counting the raw list

Use log rates per $h$, dropping $o(1)$ slot and polynomial losses. Subsequence limits suffice by compactness and fixed finite grids and alphabets.

## 3.5. Widths and prices

With $I_0=1-H$ put
$$
 \Phi_r(g)=(1+r)\log((1+2^{g/(1+r)})/2)=\max_{0\le t\le1}(tg-(1+r)I_0(t)).
$$
Its derivative and optimizer are $1/(1+2^{-g/(1+r)})$, so prices are increasing convex and 1-Lipschitz.

Use limits $e=\ell/h,D=d/\ell,N=1-3e$, pool density $\beta$, rates $\kappa,\kappa_C,b=.438,\omega=\min(b,6D)$ from (4) in A, all four zero in H. The empirical law of $(A,U,P,Z)$ has balanced $A,q=P+W$ and $P\ge A$. Put
$$
 a'_1=\mathbf1_{W=0},\quad a'_2=(r_U-1)a'_1+\mathbf1_{\Omega=0},\quad
 (x_1,x_2)=\mathbb E[(a'_1,a'_2)\mathbf1_{q=0}].
$$
Stars cost zero. Preferred half $t$ differs from the corresponding sites at $q=0$ by $\le\tau'=o(\ell)$. Hence its rotated prefix of length $\theta\ell$ has flag count per $h$
$$
 \le 2e\theta x_t+1/Q_0. \tag{18}
$$

Write $f_0=\mathbb E(2-r_U)$, $\mathcal B=f_0-H(\Omega\mid U,P,W)$, the average $I_0$ of conditional zero fractions on auxiliary cells. The initial rate is at most
$$
 e[H(P,W\mid U)-1/2-\mathcal B]-NI_0(\beta).
$$
Tag length over $\ell$ tends to $1/2$. Masses add $e[H(Z\mid U)-1-f_0]-NI_0(\beta)$ and pivot filtering adds $eH(P\mid U,Z)$. Use the multinomial bound from type product probabilities.

With $E_0=H(P,W\mid A,U)$ we have for $D<D_{\max}-2^{-41}$
$$
 D\ge1.5-E_0+\mathcal B+NI_0(\beta)/e-2^{-41}. \tag{19}
$$
In (17), $M_P$ alone permits the cap since $A=1$ forces $P=1$, giving $\log M_P\le\ell/2+o(\ell)$. In the other term use $\limsup\ell^{-1}\log(M_Z M_P)\le H(P,Z\mid A,U)\le E_0+f_0-\mathcal B$ by conditioning. Subtract from capacity allowing the limiting mesh. Fix §3.8 multiplier $\lambda$, zero near the cap.

Let $u_t=r_t/\ell$ in limits for $t=2,3$. In A sum $vI_0(w/v)$ on $Q_pQ_bQ_f$ sets of size $v$ and zero count $w$ per $h$ to get $\mathcal I$. A next grid width $r$ fails, giving $1<2^rQ_pQ_bQ_f\le2^{r-h\mathcal I'}$. Splitting off mass $z\le1/Q_0+o(1)$ weakly increases deficit by concavity. Merging it into mass $a$ loses at most $(a+z)H(z/(a+z))\le H(z)$ by including the group indicator.

At stage 2 only the retention cut and its translate by $C'$ move one step together, so each of 20 possible transfers among three noncontrol and two spare bins moves at most one step. Stage 3 has one transfer. Since $H(1/Q_0)<52/Q_0$, including proximity to the cap at the last point gives $eu_t\ge\min(ea_t,\mathcal I)-L_t/Q_0$, $(L_2,L_3)=(1100,53)$. Use $\lambda_t=\beta_t$ for $\mathcal I\le ea_t$, zero otherwise. Add
$$
 \lambda_t(eu_t-\mathcal I)+L_t/Q_0\ge0. \tag{20}
$$
At zero multiplier use $u_t=a_t$ within mesh. In H use $u_t=\lambda_t=0$.

## 3.6. Trial averages

For $i$ zeros in $a>0$ tests at price $g$, multiplier $r$, put $p_g=\Phi'_r(g)$, $W_0(g)=(2p_g)^{-r}$, $W_1(g)=(2(1-p_g))^{-r}$. The tangent to $I_0$ gives
$$
 2^{-raI_0(i/a)}\le W_0(g)^iW_1(g)^{a-i},\qquad
 (2^g W_0(g)+W_1(g))/2=2^{\Phi_r(g)}. \tag{R}
$$

Bound continuations per profile. Apply (R) to (20), then (F), dropping width and multiplier restrictions by positivity but keeping legal guesses. At stage 2 keep the release choice fixed, restricting inherited inputs to their corresponding displacement types; this does not condition the independent chain trial or any other tag inputs at fixed $v_I$. $Q_f$ averages free tests independently. The mean sums over full nonzero tags in the chain and ordinary-origin trials. Keep the indicators of vanishing bank arguments in these trials. Add tag zero with the same free average, yielding $2^\ell$ times a uniform full-tag and chain-trial average.

Each retained survivor costs one guess bit. Stage 4 includes final survivors at zero multiplier, giving $2^{\ell+o(h)}(3/2)^z$ in (6) by the chain calculation below.

**Continuation.** Put $l=\lambda_2,m=\lambda_3$. Use (6): $(p,\tau)=(1,c)$ in A and $(0,1)$ in H. In both bands use
$$
 C_2=\Phi_l(1),\quad U_3=\Phi_m(1),\quad F=\Phi_m(\tau),\quad P_F=\Phi_l(F).
$$
For fixed first trial separate stage-2 sums by release choice, width and multiplier, likewise stage-3 continuations within each. Apply (6) pointwise before (F) at stage 3. Hold both multipliers fixed in each enlarged sum. In particular the price $P_F$ can now distinguish both choices of $m$ at a given $l$.

**Controlled groups.** Use $(r,T,g_*)=(l,F,C_2)$ for a quartet, $(m,\tau,U_3)$ for a pair. Given inherited inputs $T_x$ fixing $1$ leaves only the low bit variable, a translated control input. Pairs use the input directly. Fix selection at effective symbol $a$ including the control guess. Let $y$ be the control flag. For (test, guess) $(0,0),(0,1),(1,0)$ use inputs $a,a+1,a$ with xor. On flagged members tested zero sum one for the selection, $T$ otherwise to get $A_0,A_1,A_2$. Put
$$
 \begin{aligned}
 G_a&=\log(2^{A_0}+y2^{A_1})-A_2,\quad V_a=A_2+\Phi_r(G_a)-yg_*,\\
 b_a&=2^{A_0}W_0(G_a),\quad d_a=y2^{A_1}W_0(G_a),\quad f_a=2^{A_2}W_1(G_a).
 \end{aligned}
$$
Each class fixes $G_a$. For K quartets only the origin uses the control test so $G_a$ is its price if flagged, zero otherwise. Each fixed guess permutes the input bit. A fair test with legal guesses gives $(b_a+d_a+f_a)/2=2^{V_a+yg_*}$ by (R). Average $2^{V_a}$ over the low bit for $Y_z$ given displacement $z$. For pairs without displacement write $Z_y(W)=\log Y$ at mask $W$.

**Ordinary quartets.** First price the two O banks as independent fair tests, then account for zero arguments. Forms $(1,3,4)$ give all triples once at uniform displacement. The origin is selected at $0,5$ giving $000,111$. Every selected partner tests one. Each flagged partner costs $F$ at zeros and its test is outside (20). On the origin use (R) with $r=l$ and price one when selected, $F$ otherwise, exactly the two flagged classes per bank. Its fair charge is thus $C_2$ or $P_F$. For origin flag $o$ and $a$ flagged partners the factor $Y_z$ peaks at $000$ since $C_2\ge P_F$. Starting with the unselected price and correcting the two selections gives, with $p_F=\Phi_0(F)$,
$$
 \log\operatorname{avg}_z Y_z=\log(2^{oP_F+ap_F}+o(2^{C_2}-2^{P_F})(1+2^{aF})/8),
 \qquad \log\max_z Y_z=oC_2+aF .
$$

**Zero arguments.** At fixed inherited and source inputs and chain trial, all group pivot inputs $u_i$ remain independent fair bits under the full-tag average. Indeed they enter charges only through the bank arguments: neither selection nor discrepancy legality elsewhere depends on them, and the free trials have already been averaged. For a zero bank argument, each flagged origin is forced to test zero. Relative to the fair average its charged factor increases by at most $2\Phi'_l(g)\le4/3$ at $g=1,F$, by (R), including both guesses when selected. A nonzero argument gives the fair average exactly. If the number of ordinary quartets is $b_o>0$, (4) gives $k_C\ge .133643\ell-1$, $b_o\le .465714\ell+1$ (the difference is largest at the last knot). With $b_1=\lceil b_o/2\rceil$, $b_2=b_o-b_1$, the conditional ratio after averaging over group inputs is at most
$$
 1+2^{-k_C}(4/3)^{b_1}+2^{-k_C-b_1}(4/3)^{b_1+b_2}=O(1).
$$
Indeed prefix vanishing is nested, and $b_1\log(4/3)\le .233\ell\cdot .416+O(1)<.133643\ell$ eventually while $b_2\le b_1$. With no O quartet nothing is lost. This bound is uniform even on the released types: it needs no saving from $v_I$ or $Z$. Thus after a bounded factor we may use the fair charges throughout.

**Chain.** At fixed inherited input factors now separate. Only controls use their own inputs. Split by first input one, including all zero. Through it inputs are fixed at probability $1/2$ each with tests zero. The next test if present is one. Later inputs remain uniform and later tests independent fair even given inputs by distinct free entries of that column.

For fixed noncontrol input including its probability the ratio to fair is at most $\Phi'_r(1)\le2/3$ by (R) since prices there are at most one, or $1/2$ on unused tests. For controls the guesses use opposite effective bits, giving
$$
 \frac{2(b_a+d_{a+1})}{b_a+d_a+f_a+b_{a+1}+d_{a+1}+f_{a+1}}. \tag{U}
$$
Section 3.9 bounds this by $1.054$ for quartets, $1.1$ for pairs. Reversal puts noncontrols first, offsetting all control losses since $.077c>.425\log(1.054)$ and $.124c>.438\log(1.1)$. The forced one costs at most twice its fair average by positivity. Summing prefixes costs at most $2(\ell+1)$.

For each quartet put $Z_0=\log\operatorname{avg}_zY_z$, $Z_1=\log\max_zY_z$ on two bits for K,U and three for O. The product is constant per unrefined type. Keep the release index $i$ fixed. For $i=0$, (K) bounds the mass of each such type by $S(h)$ times its uniform displacement probability. Enlarge to all displacements for the product average with these same prices. For $i=1$ the mass is at most $S(h)2^{-d}$ per type, so use the product of maxima. Thus for the restricted uniform-tag sum (not normalized conditionally) the bound in bits is
$$
 S(h)\operatorname{poly}(h)2^{\sum Z_i-id}. \tag{21}
$$
There are polynomially many types for fixed patterns. Sum both contributions after applying the corresponding continuation bounds. All test prices and class rules used in this enlargement are defined at the chosen $i$, including off its actual support.

## 3.7. Combining the charges

**Pairs at stage 3.** In A put $n=N-4e\kappa$, $s=1-D-\kappa-u_2$ and $\omega_i=\omega-iD$, $a_s=1-s-\omega_i$. Thus $ea_s$ is the leftover preferred mass. Let $x$ be the surviving singleton fraction after stage 2, $y$ the flagged fraction of pair controls and $z$ the flag density on the mixed pair pool. For status $i$ put locally
$$
 h_i(z)=(1-z)(Z_i(1)+Z_i(2)-2F)+z(Z_i(3)-2F),\quad q=h_0,\quad d_0=h_1-h_0 .
$$
With low mask bit for origin and empty charge zero, independent density $z$ gives excess $zh_i(z)$ per pair over $F$ per flag. At $\xi$ from §3.9 put $Q=q(\xi),R=\xi d_0(\xi)$. Both $q,d_0$ are positive increasing by §3.9. Thus
$$
 z[q(z)+y d_0(z)]\le Qz+Ry+.101(z-\xi)_+ .
$$
Below $\xi$ use monotonicity. Above it the difference from $Qz+Ry$ divided by $z-\xi$ is $zq'+y(d_0(\xi)+zd_0')\le q'+d_0(\xi)+d_0'<.101$.

Let $J,J',W$ count preferred control flags, leftover preferred flags and all entering flags per $h$. The stage-2 profile fixes these counts and $nx$ before (F), by the split of the deferred and spare bins at $C'$. Released axes have no flags, so only $b-\omega$ controls per $\ell$ require a singleton in either case. The windows give, up to mesh,
$$
 eby=J+e(b-\omega)x,\qquad 2ebz=J'+e(2b-a_s)x.
$$
The retained source flag count per $h$ is at most $J+e(1-b-\omega-u_3)x$. Charge $U_3$ there by (R) including controls, $F$ elsewhere plus pair excess. Put $\Delta=U_3-F$, $Q_j=Q+.101j$. By the permutation counts the total aside from tags, widths and $pe$ is at most
$$
 FW+(\Delta+R)J+\max_{j=0,1}\{Q_j J'/2+e(H_j x-.101bj\xi)\},
 \quad H_j=\Delta(1-2b-u_3)+(b-\omega)(\Delta+R)+(b-a_s/2)Q_j.
$$
Sum both terms after exponentiation, without replacing $z$ by $x$. Use $\sigma_j=F+eH_j/n$ on singleton tests in (R), $U_3+R$ on deferred and spare sites becoming controls, $F+Q_j/2$ on the remaining deferred and spare sites, $F$ on reserve sites. Unselected quartet members stay outside pivot three. Thus
$$
 P_A=\Phi_l(U_3+R),\quad P_M=\Phi_l(F+Q_j/2)
$$
price the future preferred controls and leftover preferred sites. In H take $i=j=0,P_A=P_M=P_F$ with no excess since $U_3=F$.

**Quartets.** Per status and term of (21) form
$$
 c_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}Z_i(W),\quad 0\le t<4 .
$$
Record the first entry and replace adjacent $u,v$ by $.46u+.54v$ until empty. Use the largest recorded value as $K_i,V_i,O_i$ for K,U,O respectively. Standardization permutes masks and displacements, preserving controlled low-bit pairs.

At independent density $\beta$ the mean is $\beta\mathbb E c_t$, $t\sim\operatorname{Bin}(3,\beta)$ by expansion. For $\beta\le.54$ keep trials independently with probability $\beta/.54$, then succeed with probability $.54$. Each kept count gives its recorded entry. Differentiation bounds the derivative of $\mathbb E c_t$ in magnitude by $3\max|c_{t+1}-c_t|<.15$ throughout by §3.9. Allow $.599357\cdot.15e(\beta-.54)_+$ since $\kappa\le.599357$. The permutation transfers these estimates up to mesh.

Write $x_-=\min(x_1,x_2)$ and $x_+=\max(x_1,x_2)$. For U fraction $a$ among controls (18) gives $e\kappa_C a\le2e\kappa_C x_-+1/Q_0$, also at limiting ties. Charge at $2x_-$ by $V_i\ge K_i$ without dividing the error. Put
$$
 A_{a,j}=\frac{n\Phi_l(\sigma_j)+e[\kappa_C((1-a)K_i+aV_i)+(\kappa-\kappa_C)O_i]}N. \tag{22}
$$
Pool cost is $N\beta A_{2x_-,j}-ieD-.101ebj\xi$ plus the stated errors. In H set $A_a=P_F$.

**Density and branch.** Add $e\lambda$ times (19) slack. Bound $\beta A_{a,j}-(1+\lambda)I_0(\beta)$ by $\Phi_\lambda(A_{a,j})$. In A, $A_{a,j}<.223$ by corners, so the optimizer is below $.539$. For $\beta>.54$ the unused rate by $I_0''\ge4/\ln2$ is at least $2N(\beta-.539)^2/\ln2$. This pays the density error since $N>10e$ and $(\beta-.539)^2\ge.004(\beta-.54)$.

Keep both $j$ branches throughout, and fix one for the following estimates. Write $A_a=A_{a,j}$. All local quantities use the same chosen branch.

**Prefixes.** Retention then preferred controls give nested lengths $s=1-D-\kappa-u_2,s+\omega_i$ per $\ell$. By (18) with lower density first, length $v$ costs at most $2eT(v)$ flags per $h$ up to mesh with $T(v)=x_-v+(x_+-x_-)(v-.5)_+$. Hence nonpool cost is bounded by
$$
 e[P_F\mathbb E(a'_1+a'_2)+2(P_M-P_F)T(1)+2(P_A-P_M)T(s+\omega_i)+2(C_2-P_A)T(s)]
$$
since $C_2\ge P_A\ge P_M\ge P_F$ by §3.9. The chord from $a=0$ to 1 with weights $1-2x_-,2x_-$ bounds the density price by $N\Phi_\lambda(A_0)$ plus $2ex_-c'$ where
$$
 c'=(N/e)[\Phi_\lambda(A_1)-\Phi_\lambda(A_0)]
 =\kappa_C(V_i-K_i)\int_0^1\Phi'_\lambda(A_a)\,da .
$$

**Corners.** Fix law, trial and multipliers. Use $e=0,.0751$ in A and $.0751,.195$ in H. In A take $(\lambda_t,u_t)$ among $(0,a_t),(\beta_t,0),(\beta_t,a_t)$. Split $D$ at every knot of (4) in A. Fix $\lambda$ over each piece. For each choice of $l,m$ keep the same continuation price, intercept $C_*$ and price table $\mathcal D$ throughout that piece including both endpoints, as specified in §3.9. Then $n,eH_j$ are separately affine in $e,u_3$ and jointly affine in $(D,u_2)$. Thus $NA_{a,j}$ is convex in each block by perspective. Check $A_1,\sigma_j$ upper bounds at corners by clearing $N,n$. At zero they tend to $P_F,F$.

The increasing perspective $N\Phi_\lambda(A_a)$ and fixed chord preserve convexity. Both variable $T$ terms are convex across $.5$ since $x_+\ge x_-$. Remaining terms minus the **single line** $C_*+e\mathbb E\mathcal D(A,U)$ are affine per block. We only pass to (8) after the comparison with that line, by (H) and the interpolation in §3.9. Thus corners suffice regardless of feasibility. At zero the rate is bounded by $\Phi_\lambda(P_F)+2^{-25}<C_*$ including the cap trial by §3.9.

At corners raise $T(v)$ to $x_1\min(v,.5)+x_2(v-.5)_+$, by ordering, and raise $x_-$ to $x_1$ in the chord. Use $c_*$ equal to $c'$ at $.0751$ and least allowed $u_3$ since $A_a$ decreases in $u_3$. In H use zero. By corners $.381\le s+\omega_i\le1$ in A. With $\theta=\min(1,2s)$, $\theta'=\min(1,2s+2\omega_i)$ (use $\omega_i=0$ in H), put
$$
 \begin{aligned}
 v_{0,1}&=P_M+(P_A-P_M)\theta'+(C_2-P_A)\theta+2c_*,\\
 v_{0,2}&=P_M+(P_A-P_M)(2s+2\omega_i-\theta')+(C_2-P_A)(2s-\theta),\qquad v_{1,t}=P_F .
 \end{aligned}
$$
Including (6),(20) and tags gives the maximum over corners and $i,j$ of
$$
 \begin{aligned}
 &e[1.5+p-.101bj\xi+H(P,W\mid U)+\lambda E_0+\mathbb E(a'_1v_{q,1}+a'_2v_{q,2})\\
 &\qquad -(1+\lambda)\mathcal B+\lambda(D-1.5)-iD+l u_2+m u_3]
 +N\Phi_\lambda(A_0)+2^{-25}+e2^{-35}+o(1). \tag{25}
 \end{aligned}
$$

**Meshes.** In $1/Q_0$ units use $1100+53$ for (20), 100 for prefixes, $386\cdot100$ for first permutation counts and 10000 for stage-3 windows and permutation. The latter covers 16 mixed mask errors of five at log prices below eight, and window errors below ten with coefficients below three. The two predicted fractions can equivalently be clipped to $[0,1]$ before applying the excess inequality, moving the corresponding counts by at most their window errors. Width slopes before the chord are below $4e$ by nested premiums, $2x_t\le1$, $|\partial_{u_3}H_j|\le1$ and explicit charges. Add $4(1100+53)$ for cap substitutions. All fit $2^{25}/Q_0$.

Near the cap use its endpoint at $\lambda=0$ with its $p$ throughout. In A $\omega$ is constant there. Both partials of $z\Phi_l(F+w/z)$ have magnitude at most one for $z=n,w=eH_j$ by $0\le F+w/z<1$. The last slope of $\kappa$ is $48238/36733<r=1.32$. The total absolute $D$ slope is at most $[4r+1.4(1+r)+1.6(1+2r)+2+r+1+.5(2+r)]e<21e$: respectively the singleton mass, controlled and ordinary groups, nested prefix, discount and change of $H_j$ via $a_s$, using $Q_j<1$. Indeed $s+\omega_i$ and $a_s$ have slope magnitude at most $2+r$, $2T$ is 1-Lipschitz and the nonnegative nested premiums sum to at most one. In H only the preferred premium varies, slope at most $e$. With $e2^{-41}$ for (19) this fits $e2^{-35}$.

## 3.8. Width trials

Optimizing the auxiliary test bounds sites with deficit by $\mathbb E V_{UPW}$ where
$$
 V_{uPW}=(1-W)[v_{q,1}+(r_u-1)v_{q,2}]+(2-r_u)\Phi_\lambda(v_{q,2}).
$$
Conditioning gives
$H(P,W\mid U)+\lambda E_0\le H(P\mid U)+\lambda H(P\mid A,U)+(1+\lambda)H(W\mid P,U)$.
Write $\mathcal L_r(X,Y)=r\log(2^{X/r}+2^{Y/r})$, with maximum at zero. By differentiation $\mathcal L_r\ge rH(t)+(1-t)X+tY$.

Use the interval multipliers and tables in §3.9. At each nonzero corner separately choose $b_*,\gamma$ by the key there and put
$$
 \begin{aligned}
 T_{uP}&=\mathcal L_{1+\lambda}(V_{uP0}+\gamma(P-1/2),V_{uP1}+\gamma(1/2-P)).
 \end{aligned}
$$
This absorbs $W$ given $U,P$ since $q$ is balanced. For table $\mathcal D$ take
$$
 t_u=\max\left(2^{T_{u1}-\mathcal D(1,u)-b_*},\frac1{1+2^{(T_{u0}-T_{u1})/(1+\lambda)}}\right).
$$
Use cross entropy at $t_u$ on $H(P\mid U)$. At $A=1$, $P=1$, so the price less $\mathcal D(1,u)$ is at most $b_*$. At $A=0$ absorb $\lambda H(P\mid A,U)$ as well, giving
$$
 Z_u=\mathcal L_\lambda(T_{u0}-\log(1-t_u),T_{u1}-\log t_u)-\mathcal D(0,u).
$$
By balance of $A$ subtract $e\mathbb E\mathcal D(A,U)$ in (25) via
$$
 L=1.5+p-.101bj\xi+\lambda(D-1.5)-iD+l u_2+m u_3+
 \frac{N\Phi_\lambda(A_0)+2^{-25}-C_*}{e}<C_u=-(b_*+Z_u)/2. \tag{26}
$$
A margin exceeding $2^{-35}+10^{-10}$ suffices by (H).

## 3.9. Finite certificate

Use §8 intervals. For $r>0$ use $Y+r\log(1+2^{(X-Y)/r})$ for $\mathcal L_r(X,Y)$. Absolute exponent is below $34$, so $|x|\ln 2/4<8$. All trial constants below are for the proof, not searches by the protocol.

Trials 0–4 take successive closed intervals of (4); trial 5 prices the A cap. Use 6 on $[0,.5]$ in H and 7 at its cap. Within $2^{-41}$ of either cap use its cap trial with the endpoint allowance of §3.7. Each trial fixes its multiplier before taking corners. In trials 0–4 use $(\beta_2,\beta_3,\xi)=(.181798,.074877,.289)$; in trial 5 use $(.199484,.075506,.297)$. The column $d$ selects one of two families (not an axis length). Use the cap parameters throughout the cap neighborhood.

~~~
trial d lambda
0 0 0.8259777
1 0 0.4204382
2 0 0.3575491
3 0 0.3413919
4 0 0.3209097
5 1 0.0000000
6 1 0.1058000
7 1 0.0000000
~~~

**Interpolated prices.** In A use key $dLM$ with $L=\mathbf1_{l>0}$ and $M=\mathbf1_{m>0}$, distinct from the left endpoint label below. In H use key 100. Use the listed intercept $C_*$ and shift $\delta$, both in $10^{-8}$ units, and take $\mathcal D=\mathcal D^{(2d)}+\delta-\delta_{d00}$ entrywise. In particular the two end keys $d00,d11$ are exactly the lines numbered $2d,2d+1$ in (8) and §4.4.

~~~
dLM intercept shift
000 8686700 1001000
001 8627818 1974506
010 8614836 2189140
011 8557100 3143700
100 8746300 0
101 8686268 996897
110 8667676 1305638
111 8608700 2285000
~~~
For each key let $w=(C_{2d}-C_*)/(C_{2d}-C_{2d+1})$ using (8). Direct cross multiplication gives $0\le w\le1$ and $\delta-\delta_{d00}\le w(\delta_{d11}-\delta_{d00})$. As the two public symbol tables in this family differ by the same constant in every entry, $C_*+e\mathbb E\mathcal D$ is bounded above by the corresponding convex combination. By (H) this is at most $B(e)+10^{-10}e$ on the selected window, including when using the flat predictor. For raw-side enumeration we can use the same conclusion on **every** table admitted by the (H) filter. No maximum of lines is subtracted inside the corner calculation.

**Local calculations.** For each A key $dLM$ loop over 16 masks (origin low) and $a=0,\ldots,7$. For K,U evaluate forms $(8,1,3,7),(15,1,2,4)$ on $a,a\mathbin{\rm xor}1,a+8$ with high bit the chain test and selection fixed at $s_E(a)$. Form (U), average adjacent pairs of $2^{V_a}$, then take logs of the average and maximum. For O use §3.6. Build each four-entry $c$ vector by mask weight and take the largest first entry under the reductions of §3.7. Similarly use forms $(3,1)$ on $a,a\mathbin{\rm xor}1,a+2$ for pairs, $a=0,1$; average $2^{V_a}$ before the log. The tables here give floors in units $10^{-5}$. The two slope columns are for $q,d_0$, and amp is $q'+d_0(\xi)+d_0'$.

~~~
dLM F K0 K1 V0 V1 O0 O1 maxU max3diff
000 32192 80222 96653 84293 129803 79637 155074 105263 12126
001 31990 79804 96220 83885 129249 79220 154466 105232 12036
010 32192 79718 95776 83468 128381 79149 153807 100714 11944
011 31990 79301 95344 83059 127825 78734 153199 100684 11855
100 32192 80222 96653 84293 129803 79637 155074 105263 12126
101 31988 79801 96217 83882 129245 79217 154462 105231 12035
110 32192 79677 95704 83399 128263 79110 153703 100331 11929
111 31988 79257 95269 82987 127702 78691 153090 100301 11840
~~~
Here maxU bounds (U) by its floor plus one unit, and max3diff likewise for $3\max|c_{t+1}-c_t|$ across all six vectors. The columns give $V_i\ge K_i$.

~~~
dLM p C2 U3 Q R PA amp maxU slopeQ slopeD
000 100000 58496 58496 14501 1561 33131 9842 109090 2599 1839
001 100000 58496 57924 14492 1535 32772 9738 107026 2563 1862
010 100000 57228 58496 14501 1561 32659 9842 109090 2599 1839
011 100000 57228 57924 14492 1535 32309 9738 107026 2563 1862
100 100000 58496 58496 14522 1609 33160 9857 109090 2599 1839
101 100000 58496 57920 14513 1582 32797 9752 107010 2563 1862
110 100000 57125 58496 14522 1609 32649 9857 109090 2599 1839
111 100000 57125 57920 14513 1582 32296 9752 107010 2563 1862
~~~
The intercepts are $Q-\xi q'$ and $R/\xi-\xi d_0'$, both positive. In particular $Q+.101<1$ and $F+(Q+.101)/2\le U_3+R\le1$, so the prefix prices are ordered. The next line gives floors in units $10^{-9}$ of the extreme $t_u$, maxima of $A_{1,0},A_{1,1},\sigma_1$, optimizer at $.223$ and zero multiplier, maximum quartet (U), maximum derivative bound, maximum amp and pair (U), and extreme A powers. The four subsequent lines give floors of $\Phi_\lambda(P_F)+2^{-25}$ in trials 0–5 in order $LM=00,01,10,11$, all below the corresponding intercept even with one unit added.
~~~
lo hi A0 A1 sigma1 opt pref der amp pref3 pmin pmax
473660665 912146559 218788990 219490834 345125180 538566199 1052631578 121266234 98573880 1090909090 1000000000 1000000000
86332400 86723303 86804821 86826998 86855890 87462871
85751604 86137350 86217793 86239677 86268188 86862509
85623326 86007937 86088144 86109963 86138390 86676583
85051526 85431099 85510255 85531789 85559844 86086400
~~~

**Corner data.** In A a key gives trial number, endpoint (L, R or cap C), pair branch $j$, then position 0–2 in the list $(l,u_2)=(0,.077),(\beta_2,0),(\beta_2,.077)$. Each line gives four pairs $(B_*,\Gamma)$ in order $(\mathbf1_{m>0},i)=00,01,10,11$. Use
$$
 b_*=10^{-7}B_*-\delta,\qquad \gamma=10^{-7}\Gamma .
$$
Use the shift of the corresponding $dLM$ key. For H take the single pair at each endpoint with $l=m=u_2=u_3=i=j=0$.
~~~
key B0 G0 B1 G1 B2 G2 B3 G3
0L00 -20579249 2264598 -20579249 2264596 -20594764 2228285 -20594764 2228285
0L01 -20526034 3423699 -20526034 3423697 -20548108 3309850 -20548108 3309848
0L02 -20473781 4318137 -20473781 4318137 -20493333 4253478 -20493333 4253478
0L10 -20572816 2313430 -20572816 2313423 -20592954 2255816 -20592954 2255816
0L11 -20525211 3525987 -20525211 3525985 -20543181 3429910 -20543181 3429909
0L12 -20496169 3992865 -20496169 3992865 -20517837 3900952 -20517837 3900954
0R00 -20664940 1342357 -20467899 1382830 -20695338 887281 -20465964 1360047
0R01 -20619417 2034539 -20531677 1837647 -20643692 2008162 -20530227 1815424
0R02 -20702683 835908 -20527985 1304195 -20734822 226618 -20526079 1281985
0R10 -20670796 1150031 -20403895 1380160 -20702298 601884 -20401307 1357364
0R11 -20630257 2032813 -20487528 1835596 -20640005 2006301 -20485555 1813359
0R12 -20700319 851393 -20474739 1302032 -20732075 257276 -20472221 1279809
1L00 -24300137 1327182 -24311155 1361482 -24309682 1316878 -24326560 1339668
1L01 -24262754 2008291 -24295316 1810900 -24279996 1983028 -24311146 1789765
1L02 -24306177 1482193 -24337578 1282326 -24320233 1456460 -24352335 1261040
1L10 -24296294 1373396 -24309628 1361507 -24305958 1363196 -24324756 1339674
1L11 -24263205 2008513 -24295166 1810955 -24280307 1983241 -24310946 1789815
1L12 -24306301 1482641 -24336773 1282386 -24322921 1457244 -24351490 1261094
1R00 -24341213 771338 -24343885 456075 -24355893 744476 -24360834 436566
1R01 -24323173 1242167 -24328787 932939 -24338790 1216356 -24344919 914007
1R02 -24384557 352628 -24365307 400572 -24407109 88821 -24381482 381538
1R10 -24344019 771696 -24341748 456079 -24358496 744824 -24356326 436472
1R11 -24326908 1242394 -24330671 933086 -24341899 1216546 -24345556 914091
1R12 -24360806 827328 -24365731 400669 -24371683 865477 -24379840 381548
2L00 -24881326 768630 -24797859 1436824 -24895260 742423 -24835334 800920
2L01 -24858565 1389706 -24768608 942081 -24874667 1351979 -24786988 1643874
2L02 -24918726 734983 -24859706 410697 -24930354 758193 -24887257 564846
2L10 -24881174 773466 -24772598 1658510 -24891042 747668 -24807736 1109798
2L11 -24849715 1441444 -24748893 954311 -24865279 1424191 -24769479 1726057
2L12 -24911043 710838 -24846550 410347 -24922454 684673 -24870577 537364
2R00 -24926387 397898 -24913461 38720 -24940916 371067 -24932412 14732
2R01 -24906628 878169 -24892157 517460 -24920488 852508 -24915081 500278
2R02 -24938816 513170 -24946810 -14526 -24953519 468145 -24962185 -31007
2R10 -24923287 399045 -24876747 755333 -24933415 373211 -24904885 225122
2R11 -24901129 882800 -24864245 519826 -24915000 857274 -24882054 564793
2R12 -24918958 866222 -24936017 -11555 -24932241 857072 -24939601 -24586
3L00 -25048834 402417 -24968161 1306165 -25060537 375872 -25003264 662274
3L01 -25003626 1211005 -24946194 598242 -25018646 1203999 -24958399 1300903
3L02 -25087259 358690 -25015753 2451 -25101038 333471 -25058357 416751
3L10 -25057801 404693 -24935776 1562712 -25073207 378246 -24975826 927417
3L11 -24991685 1279008 -24925086 664394 -25007359 1272042 -24937466 1488624
3L12 -25079679 362334 -24994494 6663 -25097309 333505 -25038404 452624
3R00 -25089534 107844 -25073408 -306708 -25103890 81135 -25095784 -323714
3R01 -25062980 602056 -25054278 187332 -25078792 575949 -25074921 170231
3R02 -25106805 52953 -25116376 -343386 -25124873 -95472 -25130455 -359620
3R10 -25062305 106416 -25037418 -68950 -25074586 79571 -25057421 -307514
3R11 -25024006 1155281 -25016048 195606 -25039896 1125001 -25043949 466735
3R12 -25085295 470650 -25083975 -332968 -25079046 747508 -25112953 -73001
4L00 -25230478 118392 -25177054 538337 -25220566 89998 -25201097 -96085
4L01 -25158141 1060895 -25111424 197895 -25181408 835750 -25168595 748091
4L02 -25242187 461027 -25204195 -235117 -25258807 417244 -25242479 565487
4L10 -25173769 120032 -25146567 262672 -25189734 89978 -25175905 -83643
4L11 -25141804 1178527 -25097471 258580 -25157574 1163840 -25143665 894400
4L12 -25233021 101551 -25168038 -322606 -25233654 182294 -25224248 180203
4R00 -25308651 -447301 -25322829 -971461 -25323988 -474033 -25335122 -986624
4R01 -25293104 63412 -25312277 -447006 -25307716 37557 -25328286 -461175
4R02 -25324465 -467072 -25338987 -977005 -25336979 -448935 -25354266 -991252
4R10 -25281677 -436989 -25276415 -405330 -25294146 -463578 -25295357 -824441
4R11 -25241754 91570 -25252245 -442442 -25240826 287289 -25258756 -457504
4R12 -25308291 -234116 -25310393 -970490 -25321373 -241703 -25337369 -984710
5C00 -28751320 -1034037 -28702013 81021 -28758153 -1128545 -28719088 -84813
5C01 -28688319 576320 -28628701 1321253 -28689648 484453 -28596981 1635420
5C02 -28757207 -598036 -28721259 9772 -28757482 -570084 -28731427 -105988
5C10 -28717915 -840651 -28617849 929006 -28721401 -880608 -28650578 994795
5C11 -28639647 576779 -28567373 1565712 -28639463 485164 -28549968 1793190
5C12 -28725473 -385004 -28636251 1305164 -28727818 -389352 -28631165 1402749
6L -25910505 125981
6R -26156480 -2016580
7C -26839494 -8759
~~~

**Reproduction of (26).** For an A key use $e=.0751$ and the indicated knot. Loop over the three lines and their four pairs. For $m=0$ use $u_3=.124$; for $m>0$ check both $0,.124$. In H check both $.0751,.195$ for each $D$ endpoint. For each such column:

1. Use (22) for $a=0,1$, first with the least allowed $u_3$ for $c_*$ (zero chord in H), then the current $u_3$ for $L$ and for the maxima above. In each case use the indicated branch throughout including the subtraction $.101bj\xi$ in (26).
2. Compute $s,\theta$ and both $v_{0,t}$, $v_{1,t}=P_F$. For each symbol compute $V_{uPW}$ at the four binary pairs, then both $T_{uP}$, $t_u,Z_u,C_u$ and subtract $L$.
3. For each trial, endpoint and branch group (combine H endpoints within trial) take the minimum separately for each symbol. Below are floors at scale $10^8$: for printed integer $q$ the scaled minimum is in $[q,q+1]$. Use the minimum of lower ends and minimum of upper ends to check these enclosures.

~~~
group columns u0 u1 u2 u3
0L0 18 10257 4166053 378334 10248
0L1 18 16071 4176058 529725 16084
0R0 18 426858 4613634 2329 2328
0R1 18 482820 4651715 91105 91087
1L0 18 11347 615258 216988 11330
1L1 18 20357 623799 308355 20366
1R0 18 2539 757915 2537 2556
1R1 18 92218 720410 92217 92226
2L0 18 4087 4085 168068 4115
2L1 18 27174 27175 271490 252828
2R0 18 3762 3763 3761 3773
2R1 18 62398 70514 130289 62381
3L0 18 4096 4095 7330 4823
3L1 18 32277 32275 124447 73216
3R0 18 2328 5733 2328 2328
3R1 18 86867 86866 99328 86876
4L0 18 5832 4133 4135 859264
4L1 18 36828 36827 48538 1619421
4R0 18 144450 16727 2679 2686
4R1 18 216652 216653 216652 216638
5C0 18 96803 111468 96803 96811
5C1 18 180444 180447 180444 182857
6 4 18521 631897 18521 18515
7C 2 2862489 2862492 2862489 5994204
~~~
These are $22\cdot18+4+2=402$ columns and 1608 comparisons. Every margin is above $.00002>2^{-35}+10^{-10}$. This proves (8), including mesh and window errors.
