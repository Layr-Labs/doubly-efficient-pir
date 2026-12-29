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

Let $u_t=r_t/\ell$ in limits for $t=2,3$. In A sum $vI_0(w/v)$ on $Q_pQ_f$ sets of size $v$ and zero count $w$ per $h$ to get $\mathcal I$. A next grid width $r$ fails, giving $1<2^rQ_pQ_f\le2^{r-h\mathcal I'}$. Splitting off mass $z\le1/Q_0+o(1)$ weakly increases deficit by concavity. Merging it into mass $a$ loses at most $(a+z)H(z/(a+z))\le H(z)$ by including the group indicator.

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

Bound continuations per profile. Apply (R) to (20), then (F), dropping width and multiplier restrictions by positivity but keeping legal guesses. At stage 2 keep the release choice fixed, restricting inherited inputs to their corresponding displacement types; this does not condition the independent chain trial or any other tag inputs at fixed $v_I$. $Q_f$ averages free tests independently. The first mean sums over full nonzero tags in the chain trial. Add tag zero with the same free average, yielding $2^\ell$ times a uniform full-tag and chain-trial average.

Each retained survivor costs one guess bit. Stage 4 includes final survivors at zero multiplier, giving $2^{\ell+o(h)}(3/2)^z$ in (6) by the chain calculation below.

**Stopping weight.** Locally put $l=\lambda_2,m=\lambda_3$. In A use $P_F=.16855$ for $l>0$, $.1699251$ otherwise. Set
$$
 H_r^*(v)=(1+r)\log(2^{1+v/(1+r)}-1),\quad F=H_l^*(P_F),\quad
 \tau=H_m^*(F),\quad p=(1-\tau)/(1-c).
$$
Here $c=\log(3/2)$ and $0<p<1$ by §3.9. In H use $p=0,\tau=1$. Since $H_r^*$ inverts $\Phi_r$, use in both bands
$$
 C_2=\Phi_l(1),\quad U_3=\Phi_m(1),\quad F=\Phi_m(\tau),\quad P_F=\Phi_l(F).
$$

For fixed first trial separate stage-2 sums by release choice, width and multiplier, likewise stage-3 continuations within each. Apply (6) pointwise before (F) at stage 3, holding $p$ fixed in enlarged sums through stage 2. This needs no independence of stopping.

**Controlled groups.** Use $(r,T,g_*)=(l,F,C_2)$ for a quartet, $(m,\tau,U_3)$ for a pair. Given inherited inputs $T_x$ fixing $1$ leaves only the low bit variable, a translated control input. Pairs use the input directly. Fix selection at effective symbol $a$ including the control guess. Let $y$ be the control flag. For (test, guess) $(0,0),(0,1),(1,0)$ use inputs $a,a+1,a$ with xor. On flagged members tested zero sum one for the selection, $T$ otherwise to get $A_0,A_1,A_2$. Put
$$
 \begin{aligned}
 G_a&=\log(2^{A_0}+y2^{A_1})-A_2,\quad V_a=A_2+\Phi_r(G_a)-yg_*,\\
 b_a&=2^{A_0}W_0(G_a),\quad d_a=y2^{A_1}W_0(G_a),\quad f_a=2^{A_2}W_1(G_a).
 \end{aligned}
$$
Each class fixes $G_a$. For K quartets only the origin uses the control test so $G_a$ is its price if flagged, zero otherwise. Each fixed guess permutes the input bit. A fair test with legal guesses gives $(b_a+d_a+f_a)/2=2^{V_a+yg_*}$ by (R). Average $2^{V_a}$ over the low bit for $Y_z$ given displacement $z$. For pairs without displacement write $Z_y(W)=\log Y$ at mask $W$.

**Ordinary quartets.** After free averaging only O origin tests use quartet inputs in charges. Translations affect neither selections nor survival counts. Thus predecessors are distinct fair bits independent of controls and chain. Pay twice the fair average for a missing one.

Forms $(1,3,4)$ give all triples once at uniform displacement. The origin is selected at $0,5$ giving $000,111$. Every selected partner tests one. Averaging the predecessor, a flagged origin costs $c$ if selected, $p_F=\Phi_0(F)$ otherwise. Each flagged partner costs $F$ at zeros. These tests lie outside (20). Thus for origin flag $o$ and $a$ flagged partners the factor $Y_z$ peaks at $000$. Correcting the two selections gives
$$
 \log\operatorname{avg}_zY_z=\log(2^{(o+a)p_F}+o(1.5-2^{p_F})(1+2^{aF})/8),
 \qquad \log\max_zY_z=oc+aF .
$$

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

At independent density $\beta$ the mean is $\beta\mathbb E c_t$, $t\sim\operatorname{Bin}(3,\beta)$ by expansion. For $\beta\le.54$ keep trials independently with probability $\beta/.54$, then succeed with probability $.54$. Each kept count gives its recorded entry. Differentiation bounds the derivative of $\mathbb E c_t$ in magnitude by $3\max|c_{t+1}-c_t|<.15$ throughout by §3.9. Allow $.595\cdot.15e(\beta-.54)_+$ since $\kappa\le.595$. The permutation transfers these estimates up to mesh.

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

**Corners.** Fix law, trial and multipliers. Use $e=0,.0751$ in A and $.0751,.195$ in H. In A take $(\lambda_t,u_t)$ among $(0,a_t),(\beta_t,0),(\beta_t,a_t)$. Split $D$ at every knot of (4) in A. Fix $\lambda$ over each piece. For each choice of $l,m$ keep the same stopping power, intercept $C_*$ and price table $\mathcal D$ throughout that piece including both endpoints, as specified in §3.9. Then $n,eH_j$ are separately affine in $e,u_3$ and jointly affine in $(D,u_2)$. Thus $NA_{a,j}$ is convex in each block by perspective. Check $A_1,\sigma_j$ upper bounds at corners by clearing $N,n$. At zero they tend to $P_F,F$.

The increasing perspective $N\Phi_\lambda(A_a)$ and fixed chord preserve convexity. Both variable $T$ terms are convex across $.5$ since $x_+\ge x_-$. Remaining terms minus the **single line** $C_*+e\mathbb E\mathcal D(A,U)$ are affine per block. We only pass to (8) after the comparison with that line, by (H). Thus corners suffice regardless of feasibility. At zero the rate is bounded by $\Phi_\lambda(P_F)+2^{-25}<C_*$ including the cap trial by §3.9.

At corners raise $T(v)$ to $x_1\min(v,.5)+x_2(v-.5)_+$, by ordering, and raise $x_-$ to $x_1$ in the chord. Use $c_*$ equal to $c'$ at $.0751$ and least allowed $u_3$ since $A_a$ decreases in $u_3$. In H use zero. By corners $.386\le s+\omega_i\le1$ in A. With $\theta=\min(1,2s)$, $\theta'=\min(1,2s+2\omega_i)$ (use $\omega_i=0$ in H), put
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

Near the cap use its endpoint at $\lambda=0$ with its $p$ throughout. In A $\omega$ is constant there. Both partials of $z\Phi_l(F+w/z)$ have magnitude at most one for $z=n,w=eH_j$ by $0\le F+w/z<1$. The last slope of $\kappa$ is $42877/35191<r=1.22$. The total absolute $D$ slope is at most $[4r+1.4(1+r)+1.6(1+2r)+2+r+1+.5(2+r)]e<20e$: respectively the singleton mass, controlled and ordinary groups, nested prefix, discount and change of $H_j$ via $a_s$, using $Q_j<1$. Indeed $s+\omega_i$ and $a_s$ have slope magnitude at most $2+r$, $2T$ is 1-Lipschitz and the nonnegative nested premiums sum to at most one. In H only the preferred premium varies, slope at most $e$. With $e2^{-41}$ for (19) this fits $e2^{-35}$.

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

Trials 0–4 take successive closed intervals of (4); trial 5 prices the A cap. Use 6 on $[0,.5]$ in H and 7 at its cap. Within $2^{-41}$ of either cap use its cap trial with the endpoint allowance of §3.7. Each trial fixes its multiplier before taking corners. In trials 0–4 use $(\beta_2,\beta_3,\xi)=(.1828,.074371,.290)$; in trial 5 use $(.199484,.075506,.297)$. These are analysis choices only. The table column gives two indices, respectively for $l=0$ and $l>0$ (in H only the first applies). With index $r$, use $\mathcal D^{(r)}$ and intercept $C_*=C_r$ from (8), distinct from the stage price denoted by $C_2$ in §§3.6–3.7. The cap proof uses its own parameters throughout the cap neighborhood.

~~~
trial tables lambda
0 01 0.8171125
1 01 0.4059065
2 01 0.3450229
3 01 0.3312773
4 01 0.3104495
5 23 0.0000000
6 2- 0.1058000
7 2- 0.0000000
~~~

**Local calculations.** Bits $d,l,m$ below indicate cap trial, positive $\lambda_2$, positive $\lambda_3$ in A. For each $dl$ loop over 16 masks (origin low) and $a=0,\ldots,7$. For K,U evaluate forms $(8,1,3,7),(15,1,2,4)$ on $a,a\mathbin{\rm xor}1,a+8$ with high bit the chain test and selection fixed at $s_E(a)$. Form (U), average adjacent pairs of $2^{V_a}$, then take logs of the average and maximum. For O use §3.6. Build each four-entry $c$ vector by mask weight and take the largest first entry under the reductions of §3.7. Similarly use forms $(3,1)$ on $a,a\mathbin{\rm xor}1,a+2$ for pairs, $a=0,1$; average $2^{V_a}$ before the log. The tables here give floors in units $10^{-5}$. The two slope columns are for $q,d_0$, and amp is $q'+d_0(\xi)+d_0'$.

~~~
dl F K0 K1 V0 V1 O0 O1 maxU max3diff
00 32192 80222 96653 84293 129803 79637 155074 105263 12126
01 32193 79718 95774 83466 128377 79639 155077 100692 11944
10 32192 80222 96653 84293 129803 79637 155074 105263 12126
11 32213 79718 95748 83440 128319 79679 155135 100334 11938
~~~
Here maxU bounds (U) by its floor plus one unit, and max3diff likewise for $3\max|c_{t+1}-c_t|$ across all six vectors. The columns give $V_i\ge K_i$.

~~~
dlm p C2 U3 Q R PA amp maxU slopeQ slopeD
000 99999 58496 58496 14504 1567 33135 9844 109090 2599 1839
001 99182 58496 57928 14386 1532 32772 9732 107086 2558 1889
010 99996 57222 58496 14503 1567 32661 9844 109091 2599 1840
011 99178 57222 57928 14385 1532 32307 9732 107086 2558 1889
100 99999 58496 58496 14522 1609 33160 9857 109090 2599 1839
101 99170 58496 57920 14402 1572 32791 9744 107057 2557 1890
110 99918 57125 58496 14511 1608 32648 9856 109095 2598 1842
111 99088 57125 57920 14391 1572 32290 9743 107061 2557 1893
~~~
The intercepts are $Q-\xi q'$ and $R/\xi-\xi d_0'$, both positive. In particular $Q+.101<1$ and $F+(Q+.101)/2\le U_3+R\le1$, so the prefix prices are ordered. The next line gives floors in units $10^{-9}$ of the extreme $t_u$, maxima of $A_{1,0},A_{1,1},\sigma_1$, optimizer at $.223$ and zero multiplier, maximum quartet (U), maximum derivative bound, maximum amp and pair (U), and extreme A powers. The two subsequent lines give floors of $\Phi_\lambda(P_F)+2^{-25}$ in trials 0–5 respectively for $l=0,l>0$, all below the corresponding intercept even with one unit added.
~~~
lo hi A0 A1 sigma1 opt pref der amp pref3 pmin pmax
473660681 915284434 219523031 220237186 347005928 538566199 1052631606 121266313 98573872 1090955454 990886722 999999287
86339132 86741543 86822019 86841206 86871044 87462923
85629396 86025326 86104506 86123383 86152741 86735092
~~~

**Corner data.** In A a key gives trial number, endpoint (L, R or cap C), pair branch $j$, then position 0–2 in the list $(l,u_2)=(0,.077),(\beta_2,0),(\beta_2,.077)$. Each line gives four pairs $(B_*,\Gamma)$ in order $(\mathbf1_{m>0},i)=00,01,10,11$. Use
$$
 b_*=10^{-7} B_*-\delta_r,\qquad \gamma=10^{-7}\Gamma,\qquad
 (\delta_0,\delta_1,\delta_2,\delta_3)=(.00936772,.02118136,0,.01202995).
$$
The offset only encodes the dual number; the prices printed in §4.4 are final. For H take the single pair at each endpoint with $l=m=u_2=u_3=i=j=0$.
~~~
key B0 G0 B1 G1 B2 G2 B3 G3
0L00 -20600082 2265656 -20600082 2265654 -20611058 2193644 -20611058 2193640
0L01 -20526034 3423699 -20526034 3423697 -20548108 3309850 -20548108 3309848
0L02 -20499892 4352413 -20499892 4352413 -20504788 4281910 -20504788 4281910
0L10 -20604772 2315071 -20604773 2315064 -20609245 2221066 -20609246 2221056
0L11 -20531281 3526379 -20531281 3526377 -20546762 3430137 -20546762 3430136
0L12 -20523683 3994806 -20523683 3994806 -20529763 3901778 -20529763 3901780
0R00 -20690029 1386622 -20467899 1382830 -20708319 887766 -20465964 1360047
0R01 -20619417 2034539 -20531677 1837647 -20643692 2008162 -20530227 1815424
0R02 -20726365 873066 -20527985 1304195 -20751260 196539 -20526079 1281985
0R10 -20696834 1162674 -20403895 1380160 -20718599 602438 -20401307 1357364
0R11 -20630257 2032813 -20487528 1835596 -20640005 2006301 -20485555 1813359
0R12 -20723508 950239 -20474739 1302032 -20748561 227157 -20472221 1279809
1L00 -24362605 1569833 -24337093 1362826 -24388509 1321042 -24337099 1340207
1L01 -24324331 2012149 -24341538 1813571 -24326123 1985887 -24341986 1791528
1L02 -24362419 1485314 -24376241 1284282 -24376479 1459545 -24376433 1262244
1L10 -24359117 1570193 -24331331 1362626 -24384669 1367399 -24331300 1340007
1L11 -24321586 2012167 -24336842 1813357 -24323389 1985908 -24337300 1791317
1L12 -24358434 1485527 -24371050 1284113 -24360031 1459273 -24371256 1262077
1R00 -24406329 774345 -24371609 457182 -24417838 747295 -24370172 436933
1R01 -24396047 1245982 -24384994 935545 -24396868 1219357 -24384348 915811
1R02 -24456632 713191 -24407906 402235 -24481676 131111 -24406920 382515
1R10 -24395161 774043 -24366240 457048 -24407028 747019 -24364798 436802
1R11 -24392644 1245824 -24380525 935383 -24393493 1219203 -24379915 915653
1R12 -24443627 713719 -24403130 402116 -24445395 903876 -24402188 382399
2L00 -24921950 770572 -24893610 470769 -24936939 744386 -24897945 799748
2L01 -24932956 1245100 -24859441 943505 -24929932 1354180 -24835243 1646020
2L02 -24991456 711772 -24923731 410835 -24990621 759970 -24933812 565240
2L10 -24910200 774847 -24887714 479948 -24937102 749418 -24869338 1109315
2L11 -24925561 1245075 -24848626 954517 -24919830 1426506 -24819168 1728321
2L12 -24985616 711786 -24901094 410300 -24989485 685561 -24918660 537577
2R00 -24943557 398629 -24961948 31357 -24955459 371676 -24967508 14538
2R01 -24943548 879989 -24926623 517743 -24958931 854377 -24924469 500344
2R02 -25015605 350939 -24998891 -12706 -25004830 646290 -24994135 -29910
2R10 -24924452 399094 -24922597 34352 -24946387 373750 -24945217 21155
2R11 -24953412 884854 -24897047 519986 -24969538 859329 -24922664 565068
2R12 -25014677 353087 -24959471 -10840 -24991395 859819 -24991772 -22819
3L00 -25048834 402417 -25018813 34487 -25060537 375872 -25066845 29095
3L01 -25066258 884187 -25015617 595673 -25055842 1205532 -24991113 1302180
3L02 -25133715 355803 -25089131 -1726 -25140047 330646 -25075828 416937
3L10 -25057801 404693 -25012055 42333 -25073207 378246 -25041599 119404
3L11 -25056023 884463 -24997625 660876 -25043701 1273586 -24967479 1489941
3L12 -25130062 354801 -25069234 771 -25129931 328327 -25057253 452785
3R00 -25108023 108562 -25129154 -307402 -25108498 81310 -25138933 -324292
3R01 -25113617 603158 -25084524 187340 -25113637 576660 -25074921 170231
3R02 -25149508 65180 -25153622 -342245 -25162582 -45049 -25143937 -359216
3R10 -25062305 106416 -25051064 -303757 -25074586 79571 -25060618 -316764
3R11 -25094212 658522 -25052050 195486 -25078923 1126044 -25053382 466808
3R12 -25146788 223337 -25114329 -333493 -25123924 749679 -25122608 -72671
4L00 -25306831 116909 -25240928 -302937 -25303982 89761 -25254191 -318617
4L01 -25228709 601249 -25197511 197544 -25222395 819670 -25184270 748429
4L02 -25302244 72069 -25267350 -236830 -25297918 417880 -25257174 565817
4L10 -25283434 117405 -25163367 -301581 -25277499 90270 -25206849 -307520
4L11 -25211761 718514 -25174588 258363 -25196780 1165423 -25159980 894795
4L12 -25286129 72590 -25243242 -324054 -25285838 180793 -25239622 180236
4R00 -25366386 -445484 -25385319 -970101 -25367132 -472708 -25384103 -985540
4R01 -25331063 64880 -25370325 -445251 -25330996 38439 -25362988 -460148
4R02 -25377156 -465445 -25395653 -975737 -25378403 -463631 -25395162 -990361
4R10 -25281677 -436989 -25264940 -956984 -25294146 -463578 -25290843 -971237
4R11 -25288649 88368 -25274397 -442835 -25286205 287911 -25258756 -457504
4R12 -25353777 -347740 -25332073 -971180 -25351902 54399 -25337369 -984710
5C00 -28751320 -1034037 -28719536 -277793 -28758153 -1128545 -28717016 -291646
5C01 -28688319 576320 -28629627 1321306 -28689648 484453 -28596981 1635420
5C02 -28757207 -598036 -28718130 9689 -28757482 -570084 -28731427 -105988
5C10 -28718138 -902130 -28661177 865732 -28721401 -880608 -28650578 994795
5C11 -28639647 576779 -28581989 1561006 -28639463 485164 -28549968 1793190
5C12 -28725473 -385004 -28639956 1305457 -28727818 -389352 -28631165 1402749
6L -25914703 125996
6R -26156480 -2016580
7C -26843694 -8753
~~~

**Reproduction of (26).** For an A key use $e=.0751$ and the indicated knot. Loop over the three lines and their four pairs. For $m=0$ use $u_3=.124$; for $m>0$ check both $0,.124$. In H check both $.0751,.195$ for each $D$ endpoint. For each such column:

1. Use (22) for $a=0,1$, first with the least allowed $u_3$ for $c_*$ (zero chord in H), then the current $u_3$ for $L$ and for the maxima above. In each case use the indicated branch throughout including the subtraction $.101bj\xi$ in (26).
2. Compute $s,\theta$ and both $v_{0,t}$, $v_{1,t}=P_F$. For each symbol compute $V_{uPW}$ at the four binary pairs, then both $T_{uP}$, $t_u,Z_u,C_u$ and subtract $L$.
3. For each trial, endpoint and branch group (combine H endpoints within trial) take the minimum separately for each symbol. Below are floors at scale $10^8$: for printed integer $q$ the scaled minimum is in $[q,q+1]$. Use the minimum of lower ends and minimum of upper ends to check these enclosures.

~~~
group columns u0 u1 u2 u3
0L0 18 23496 4407689 359912 23495
0L1 18 33118 4420653 522969 33111
0R0 18 476629 4936608 23496 23505
0R1 18 537013 4959095 116425 116444
1L0 18 23497 674685 167519 23482
1L1 18 34908 666703 204224 34900
1R0 18 23508 867760 23509 23494
1R1 18 112159 870006 112159 112159
2L0 18 23476 23478 148494 23512
2L1 18 50933 50933 231296 145382
2R0 18 23495 118335 23495 23488
2R1 18 83017 83031 105827 83017
3L0 18 23582 23581 32792 26323
3L1 18 55807 55809 236588 280155
3R0 18 23501 52979 23501 23495
3R1 18 119757 119759 120588 119760
4L0 18 25997 23462 23462 758980
4L1 18 65660 65661 67860 1451021
4R0 18 147354 30770 7198 7198
4R1 18 214083 212948 212951 212937
5C0 18 31960 31962 31960 48062
5C1 18 36284 36284 36284 36323
6 4 60519 673904 60519 60539
7C 2 2904490 2904492 2904490 6036182
~~~
These are $22\cdot18+4+2=402$ columns and 1608 comparisons. Every margin is above $.00007>2^{-35}+10^{-10}$. This proves (8), including mesh and window errors.
