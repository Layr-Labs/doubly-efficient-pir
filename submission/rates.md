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

At stage 2 only the retention cut and its translate by $C$ move one step together, so each of 20 possible transfers among three noncontrol and two spare bins moves at most one step. Stage 3 has one transfer. Since $H(1/Q_0)<52/Q_0$, including proximity to the cap at the last point gives $eu_t\ge\min(ea_t,\mathcal I)-L_t/Q_0$, $(L_2,L_3)=(1100,53)$. Use $\lambda_t=\beta_t$ for $\mathcal I\le ea_t$, zero otherwise. Add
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

Bound continuations per profile. Apply (R) to (20), then (F), dropping width and multiplier restrictions by positivity but keeping legal guesses. $Q_f$ averages free tests independently. The first mean sums over full nonzero tags in the chain trial. Add tag zero with the same free average, yielding $2^\ell$ times a uniform full-tag and chain-trial average.

Each retained survivor costs one guess bit. Stage 4 includes final survivors at zero multiplier, giving $2^{\ell+o(h)}(3/2)^z$ in (6) by the chain calculation below.

**Stopping weight.** Locally put $l=\lambda_2,m=\lambda_3$. In A use $P_F=.17112$ for $\lambda>0$, $.1699251$ otherwise. Set
$$
 H_r^*(v)=(1+r)\log(2^{1+v/(1+r)}-1),\quad F=H_l^*(P_F),\quad
 \tau=H_m^*(F),\quad p=(1-\tau)/(1-c).
$$
Here $c=\log(3/2)$ and $0<p<1$ by §3.9. In H use $p=0,\tau=1$. Since $H_r^*$ inverts $\Phi_r$, use in both bands
$$
 C_2=\Phi_l(1),\quad U_3=\Phi_m(1),\quad F=\Phi_m(\tau),\quad P_F=\Phi_l(F).
$$

For fixed first trial separate stage-2 sums by width and multiplier, likewise stage-3 continuations within each. Apply (6) pointwise before (F) at stage 3, holding $p$ fixed in enlarged sums through stage 2. This needs no independence of stopping.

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

For each quartet put $Z_0=\log\operatorname{avg}_zY_z$, $Z_1=\log\max_zY_z$ on two bits for K,U and three for O. The product is constant per unrefined type. Apply (K) once jointly, replacing max by sum, to obtain in individual bits
$$
 S(h)(2^{\sum Z_0}+\operatorname{poly}(h)2^{\sum Z_1-d}). \tag{21}
$$
The uniform term factors. The other uses group maxima per type.

## 3.7. Combining the charges

**Pairs at stage 3.** In A let $n=N-4e\kappa$, $x$ the surviving singleton fraction after stage 2, and $y$ the flagged fraction of pair controls. For status $i$ put locally
$$
 h_i(x)=(1-x)(Z_i(1)+Z_i(2)-2F)+x(Z_i(3)-2F),\quad q=h_0,\quad d_0=h_1-h_0 .
$$
With low mask bit for origin and empty charge zero, independent density $x$ gives excess $xh_i(x)$ per pair over $F$ per flag. At $\xi=.303$ put $Q=q(\xi),R=\xi d_0(\xi)$. Both $q,d_0$ are positive increasing by §3.9. Thus
$$
 x[q(x)+y d_0(x)]\le Qx+Ry+.13(x-\xi)_+ .
$$
Below $\xi$ use monotonicity. Above it the difference from $Qx+Ry$ divided by $x-\xi$ is $xq'+y(d_0(\xi)+xd_0')\le q'+d_0(\xi)+d_0'<.13$.

At stage 3 let $J,W$ count preferred control flags and all flags per $h$. By windows, prefix order and permutation up to mesh, $eby=J+e(b-\omega)x$ and retained source flags per $h$ are at most $J+e(1-b-\omega-u_3)x$. Charge $U_3$ there by (R) including controls, $F$ elsewhere plus pair excess. With $\Delta=U_3-F$, aside from tags, widths and $pe$ this costs
$$
 FW+(\Delta+R)J+\max_{j=0,1}e(H_j x-.13bj\xi),\quad
 H_j=\Delta(1-2b-u_3)+(b-\omega)(\Delta+R)+b(Q+.13j).
$$
The stage-2 profile fixes $W,J,nx$ before (F). Sum both terms after exponentiation. Use $\sigma_j=F+eH_j/n$ on singleton tests in (R), $U_3+R$ on deferred and spare sites becoming controls, $F$ on other deferred, spare and reserve sites. Unselected quartet members stay outside pivot three. Thus $P_A=\Phi_l(U_3+R)$ prices future preferred controls. In H take $i=j=0,P_A=P_F$, with no excess since $U_3=F$.

**Quartets.** Per status and term of (21) form
$$
 c_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}Z_i(W),\quad 0\le t<4 .
$$
Record the first entry and replace adjacent $u,v$ by $.46u+.54v$ until empty. Use the largest recorded value as $K_i,V_i,O_i$ for K,U,O respectively. Standardization permutes masks and displacements, preserving controlled low-bit pairs.

At independent density $\beta$ the mean is $\beta\mathbb E c_t$, $t\sim\operatorname{Bin}(3,\beta)$ by expansion. For $\beta\le.54$ keep trials independently with probability $\beta/.54$, then succeed with probability $.54$. Each kept count gives its recorded entry. Differentiation bounds the derivative of $\mathbb E c_t$ in magnitude by $3\max|c_{t+1}-c_t|<.15$ throughout by §3.9. Allow $.558\cdot.15e(\beta-.54)_+$ since $\kappa\le.558$. The permutation transfers these estimates up to mesh.

Write $x_-=\min(x_1,x_2)$ and $x_+=\max(x_1,x_2)$. For U fraction $a$ among controls (18) gives $e\kappa_C a\le2e\kappa_C x_-+1/Q_0$, also at limiting ties. Charge at $2x_-$ by $V_i\ge K_i$ without dividing the error. Put
$$
 A_{a,j}=\frac{n\Phi_l(\sigma_j)+e[\kappa_C((1-a)K_i+aV_i)+(\kappa-\kappa_C)O_i]}N. \tag{22}
$$
Pool cost is $N\beta A_{2x_-,j}-ieD-.13ebj\xi$ plus the stated errors. In H set $A_{a,0}=P_F$.

**Density and branch.** Add $e\lambda$ times (19) slack. Bound $\beta A_{a,j}-(1+\lambda)I_0(\beta)$ by $\Phi_\lambda(A_{a,j})$. In A, $A_{a,j}<.223$ by corners, so the optimizer is below $.539$. For $\beta>.54$ the unused rate by $I_0''\ge4/\ln2$ is at least $2N(\beta-.539)^2/\ln2$. This pays the density error since $N>10e$ and $(\beta-.539)^2\ge.004(\beta-.54)$.

For $0\le j\le1$ the derivative of $N\Phi_\lambda(A_{a,j})-.13ebj\xi$ is
$$
 .13eb[\Phi'_\lambda(A_{a,j})\Phi'_l(\sigma_j)-\xi]\le0 .
$$
Indeed the product is at most $(1+2^{-\max A_{1,1}})^{-1}(1+2^{-\max \sigma_1})^{-1}<.302$ by §3.9. Thus use $j=0$ only.

**Prefixes.** Retention then preferred controls give nested lengths $s=1-D-\kappa-u_2,s+\omega$ per $\ell$. By (18) with lower density first, length $v$ costs at most $2eT(v)$ flags per $h$ up to mesh with $T(v)=x_-v+(x_+-x_-)(v-.5)_+$. Hence nonpool cost is bounded by
$$
 e[P_F\mathbb E(a'_1+a'_2)+2(P_A-P_F)T(s+\omega)+2(C_2-P_A)T(s)]
$$
since $C_2\ge P_A\ge P_F$. The chord from $a=0$ to 1 with weights $1-2x_-,2x_-$ bounds the density price by $N\Phi_\lambda(A_{0,0})$ plus $2ex_-c'$ where
$$
 c'=(N/e)[\Phi_\lambda(A_{1,0})-\Phi_\lambda(A_{0,0})]
 =\kappa_C(V_i-K_i)\int_0^1\Phi'_\lambda(A_{a,0})\,da .
$$

**Corners.** Fix law, trial and multipliers. Use $e=0,.0746$ in A and $.0746,.195$ in H. In A take $(\lambda_t,u_t)$ among $(0,a_t),(\beta_t,0),(\beta_t,a_t)$. Split $D$ only at $.073$, the common knot of $\omega,\kappa,\kappa_C$ in A. Then $n,eH_j$ are separately affine in $e,u_3$ and jointly affine in $(D,u_2)$. Thus $NA_{a,j}$ is convex in each block by perspective. Check $A_{1,1},\sigma_1$ upper bounds at corners by clearing $N,n$. At zero they tend to $P_F,F$.

The increasing perspective $N\Phi_\lambda(A_{a,0})$ and fixed chord preserve convexity. Both $T$ terms are convex across $.5$ since $x_+\ge x_-$. Remaining terms minus $B(e)$ are affine per block. Thus corners suffice regardless of feasibility. At zero the rate is bounded by $\Phi_\lambda(P_F)+2^{-25}<C_*$ including the cap trial by §3.9.

At corners raise $T(v)$ to $x_1\min(v,.5)+x_2(v-.5)_+$, by ordering, and raise $x_-$ to $x_1$ in the chord. Use $c_*$ equal to $c'$ at $.0746$ and least allowed $u_3$ since $A_{a,0}$ decreases in $u_3$. In H use zero. By corners $s+\omega\ge.622$ in A, $\ge.5$ in H. With $\theta=\min(1,2s)$ put
$$
 v_{0,1}=P_A+(C_2-P_A)\theta+2c_*,\quad
 v_{0,2}=P_F+(P_A-P_F)(2s+2\omega-1)+(C_2-P_A)(2s-\theta),\quad v_{1,t}=P_F .
$$
Including (6),(20) and tags gives the maximum over corners and $i$ of
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_0+\mathbb E(a'_1v_{q,1}+a'_2v_{q,2})\\
 &\qquad -(1+\lambda)\mathcal B+\lambda(D-1.5)-iD+l u_2+m u_3]
 +N\Phi_\lambda(A_{0,0})+2^{-25}+e2^{-35}+o(1). \tag{25}
 \end{aligned}
$$

**Meshes.** In $1/Q_0$ units use $1100+53$ for (20), 100 for prefixes, $386\cdot100$ for first permutation counts and 10000 for stage-3 windows and permutation. The latter covers 16 mask errors of eight at log prices below eight and window errors below ten with coefficients below three. Width slopes before the chord are below $4e$ by nested premiums, $2x_t\le1$, $|\partial_{u_3}H_j|\le1$ and explicit charges. Add $4(1100+53)$ for cap substitutions. All fit $2^{25}/Q_0$.

Near the cap use its endpoint at $\lambda=0$ with its $p$ throughout. In A $\omega$ is constant there. Both partials of $z\Phi_l(F+w/z)$ have magnitude at most one for $z=n,w=eH_j$ by $0\le F+w/z<1$. With $r=298/233$ the total absolute $D$ slope is at most $[4r+1.4(1+r)+1.6(1+2r)+1+r+1]e<20e$. In H only the preferred premium varies, slope at most $e$. With $e2^{-41}$ for (19) this fits $e2^{-35}$.

## 3.8. Five trials

Optimizing the auxiliary test bounds sites with deficit by $\mathbb E V_{UPW}$ where
$$
 V_{uPW}=(1-W)[v_{q,1}+(r_u-1)v_{q,2}]+(2-r_u)\Phi_\lambda(v_{q,2}).
$$
Conditioning gives
$H(P,W\mid U)+\lambda E_0\le H(P\mid U)+\lambda H(P\mid A,U)+(1+\lambda)H(W\mid P,U)$.
Write $\mathcal L_r(X,Y)=r\log(2^{X/r}+2^{Y/r})$, with maximum at zero. By differentiation $\mathcal L_r\ge rH(t)+(1-t)X+tY$.

Fix one row per interval. At each corner put
$$
 \begin{aligned}
 \bar v&=P_F+(P_A-P_F)(s+\omega)+(C_2-P_A)s,\\
 b_*&=b_0+10b_1(\bar v-.45)+100b_2(P_F-.17),\\
 \gamma&=g_0+10g_1(\bar v-.45)+100g_2(P_F-.17),\\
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
 L=1.5+p+\lambda(D-1.5)-iD+l u_2+m u_3+
 \frac{N\Phi_\lambda(A_{0,0})+2^{-25}-C_*}{e}<C_u=-(b_*+Z_u)/2. \tag{26}
$$
A margin exceeding $2^{-35}+10^{-10}$ suffices by (H).

~~~
trial table lambda b0 b1 b2 g0 g1 g2
0 0 0.86084338 -2.03970051 0.02056238 0.00857792 0.24389361 0.30933722 -0.00280247
1 0 0.33421379 -2.51776668 0.01734204 -0.01093528 0.21725092 0.17161205 -0.03324296
2 1 0.00000000 -2.81051868 0.04232586 0.03801297 0.78600917 0.58545669 -0.05190012
3 1 0.10474379 -2.50167533 0.01799371 -0.00750910 0.24838105 0.15211918 -0.02997314
4 1 0.00000000 -2.50006082 0.02495466 -0.01020517 0.24937757 0.41997906 -0.01781882
~~~

## 3.9. Finite certificate

Use §8 intervals throughout. Compute $\mathcal L_r$ for $r>0$ by $Y+r\log(1+2^{(X-Y)/r})$. Absolute exponent is below $33.133$, so $|x|\ln2/4<8$.

~~~
Cstar ep cap a2 a3 beta2 beta3 hinge rho slope b omegaSlope xi PF0 PF1
.087463 .0746 .181 .077 .123 .18 .0745 .073 425/73 133/108 .438 6 .303 .1699251 .17112
~~~

Next four tables enclose each entry by $[q,q+1]10^{-4}$ for printed $q$. Digits $d,l,m$ indicate positive $\lambda,\lambda_2,\lambda_3$. Quartet prices depend only on $d,l$. Final columns here bound (U).

~~~
dl F K0 K1 V0 V1 O0 O1 prefK prefU
00 3219 8022 9665 8429 12980 7963 15507 9633 10526
01 3244 8023 9631 8397 12907 8014 15582 9279 10079
10 3240 8066 9711 8472 13039 8007 15571 9643 10529
11 3265 8068 9678 8441 12967 8059 15647 9289 10082
~~~

Loop over 16 masks with low bit for origin. For each $a=0,\ldots,7$ apply parity forms $(8,1,3,7)$ or $(15,1,2,4)$ on $a,a+1,a+8$ with control test high and fixed selection $s_E(a)$. Compute (U), average adjacent pairs of $2^{V_a}$, then take logs of average and maximum. For O use §3.6 directly. List $c_t$ for $i=0,1$ in order.

~~~
dlS c0 c1 c2 c3 c0 c1 c2 c3
00K 7951 7992 8038 8089 9020 9425 9818 10195
00U 8357 8399 8445 8496 12877 12940 13004 13068
00O 7951 7951 7965 7992 15507 15507 15507 15507
01K 7954 7994 8039 8089 8990 9392 9783 10159
01U 8326 8368 8413 8464 12797 12865 12933 13001
01O 8002 8002 8016 8044 15582 15582 15582 15582
10K 7995 8036 8082 8134 9061 9469 9865 10245
10U 8399 8442 8489 8540 12934 12999 13063 13128
10O 7995 7995 8009 8037 15571 15571 15571 15571
11K 7999 8039 8084 8134 9032 9437 9831 10209
11U 8370 8412 8457 8509 12855 12924 12993 13062
11O 8047 8047 8061 8089 15647 15647 15647 15647
~~~

For pairs use forms $(3,1)$ on $a,a+1,a+2$ at selection $a=0,1$. These are $Z_y(W)$ for $W=1,2,3$ at the two statuses.

~~~
dlm K1 K2 K3 U1 U2 U3
000 4594 3219 8073 4150 4150 8744
001 4563 3239 8058 4138 4138 8721
010 4605 3244 8109 4165 4165 8778
011 4574 3264 8094 4154 4154 8755
100 4604 3240 8104 4163 4163 8774
101 4573 3261 8089 4152 4152 8751
110 4615 3265 8140 4179 4179 8808
111 4584 3286 8126 4168 4168 8786
~~~

These give positive intercepts and slopes for $q,d_0$. Last columns give $q'+d_0(\xi)+d_0'$ and maximum (U).

~~~
dlm p C2 U3 Q R PA amp pref
000 9999 5849 5849 1453 164 3318 986 10909
001 9918 5849 5792 1441 160 3281 975 10708
010 9900 5723 5849 1440 163 3270 985 10914
011 9817 5723 5792 1428 159 3235 974 10713
100 9913 5849 5849 1441 163 3317 985 10914
101 9830 5849 5792 1430 159 3281 974 10713
110 9812 5723 5849 1427 162 3269 984 10919
111 9728 5723 5792 1416 158 3234 973 10718
~~~

At $10^9$ scale take floors of extreme $t_u$, maxima of $A_{1,0},A_{1,1},\sigma_1$, derivative product bound, optimizer at $.223$ and zero multiplier, maximal quartet prefix and derivative bounds, pair slope expression and prefix bound, and extreme A powers. Last line gives zero endpoints for trials 0,1,2.

~~~
lo hi A0 A1 sigma1 product opt pref der amp pref3 pmin pmax
472396018 914079061 218513300 221547007 352351715 301863977 538566199 1052961733 122222309 98684265 1091976516 972875393 999999287
86923211 87460970 87462923
~~~

**Endpoints.** Trials 0–4 use $D$ lists A $(0,.073)$, A $(.073,.181)$, A cap $(.181)$, H $(0,.5)$, H cap $(.5)$. Keys give trial, zero-based position, band, $(l,u_2)$ choice in §3.7 order, positive $m$ bit and $i$. In H all three final digits vanish. List $X_j$ by $(e,u_3)$ with $.0746$ in A and $u_3=.123$ at zero $m$, $0,.123$ otherwise. In H use $.0746,.195$ and $u_3=0$. After the bar list $Y_u$ in symbol order.

Form $c_*$, site and symbol prices per key. Calculate (22),(26) per column. At $q=10^7$ use $R=\max_j\lceil qL_j^+\rceil$, $X_j=R-\lceil qL_j^+\rceil$, $Y_u=\lfloor q C_u^-\rfloor-R$ from interval endpoints. Check the other ends for
$$
 R-X_j-1\le qL_j\le R-X_j,\qquad R+Y_u\le qC_u\le R+Y_u+1 .
$$

Key 11A211 uses $D=.181$, $\kappa=.558$, $\kappa_C=.184$, $\omega=.438$, $s=.184$, $i=1$ and both positive multipliers. Take column two $u_3=.123$ except zero for $c_*$. For symbol 3 these are floors at $10^{12}$, arg for $\sigma_0$ of (22), cp for $c_*$ and b0trial for $b_*$.

~~~
quantity floor quantity floor
H0 62303023919 arg 334222726819
A00 211055593635 A10 216872840610
cp 31956875526 PA 323451170145
v01 478976103899 v02 208288805515
b0trial -2542979707749 gamma -23853665739
T30 1710500489237 T31 1511909223935
t3 892734491441 L 1829726367578
C3 1829734568985 slack 8201406
~~~

Here $R=18297264,X_1=0,Y_3=81$ indexing from zero. Each $\min X_j=0$. Trial minima of $Y_u$ are $311,69,59,82,131818$. Thus the 63 rows enclose 96 left values and 252 charges, giving all 384 margins at least $.0000059$. This proves (8).

~~~
key R X | Y
00A000 9853074 0 | 387 544872 23264 419084
00A001 9853074 0 | 387 544872 23264 419084
00A010 9852793 907 0 | 668 545153 23545 419365
00A011 9852793 907 0 | 668 545153 23545 419365
00A100 9738988 0 | 8937 553447 49047 366159
00A101 9738988 0 | 8937 553447 49047 366159
00A110 9737827 3192 0 | 10098 554608 50208 367320
00A111 9737827 3192 0 | 10098 554608 50208 367320
00A200 9877588 0 | 29912 582235 47973 486810
00A201 9877588 0 | 29912 582235 47973 486810
00A210 9876427 3192 0 | 31073 583396 49134 487971
00A211 9876427 3192 0 | 31073 583396 49134 487971
01A000 10399763 0 | 51258 612611 4223 530773
01A001 10031151 0 | 195835 698697 171103 549296
01A010 10407133 1205 0 | 50641 611973 2908 526762
01A011 10038519 1096 0 | 195112 697944 169695 545083
01A100 10294653 0 | 62412 619043 21898 576458
01A101 9918324 0 | 215614 713958 197214 604885
01A110 10301014 3442 0 | 62916 619541 21572 575044
01A111 9924684 3338 0 | 216010 714346 196790 603280
01A200 10433253 0 | 49398 613459 813 515840
01A201 10056924 0 | 202181 707795 175906 542421
01A210 10439614 3442 0 | 49566 613554 311 512208
01A211 10063284 3338 0 | 202244 707777 175313 538591
10A000 17976332 0 | 74 12307 62216 176072
10A001 17612410 0 | 79548 8451 192026 150689
10A010 17983683 47 0 | 212 13100 61116 174296
10A011 17619864 0 105 | 79586 9073 190885 148686
10A100 17871170 0 | 610 69 76622 198486
10A101 17499429 0 | 86502 3698 212112 181290
10A110 17877514 2313 0 | 1775 1800 76442 198138
10A111 17505769 2167 0 | 87659 5366 211982 180825
10A200 18009770 0 | 2792 20843 60589 172645
10A201 17638029 0 | 91660 26106 199926 156171
10A210 18016114 2313 0 | 3710 22379 60304 171545
10A211 17644369 2167 0 | 92587 27579 199706 154955
11A000 18410862 0 | 25897 96275 27315 40599
11A001 18246245 0 | 73929 105197 98587 38385
11A010 18418213 0 0 | 25292 96411 25903 36127
11A011 18254267 0 682 | 72680 104635 96555 33190
11A100 18315632 0 | 7738 67034 24206 82877
11A101 18152333 0 | 53580 74355 92978 79431
11A110 18321974 2265 0 | 8164 68152 23715 80080
11A111 18158664 1599 0 | 54035 75458 92541 76594
11A200 18454232 0 | 2177 75271 1382 6919
11A201 18290933 0 | 49381 83317 71828 3786
11A210 18460574 2265 0 | 2385 76186 805 3254
11A211 18297264 1599 0 | 49624 84218 71311 81
20A000 22915612 0 | 25440 72859 25440 78822
20A001 22772689 0 | 27219 39531 27219 45494
20A010 22925882 0 2065 | 21987 69673 21987 71344
20A011 22783857 0 2978 | 22522 35061 22522 36732
20A100 22821464 0 | 59 29402 59 29402
20A101 22679836 0 | 155 59 155 59
20A110 22828678 224 0 | 266 31427 266 35776
20A111 22687703 0 667 | 59 1055 59 5404
20A200 22960064 0 | 775 49580 775 42416
20A201 22818436 0 | 1886 14562 1886 7398
20A210 22967278 224 0 | 59 48878 59 36105
20A211 22826303 0 667 | 59 12832 59 59
30H000 19296900 0 6755001 | 1278 94178 1278 370
31H000 19820618 0 6755000 | 82 346445 82 86
40H000 20956142 0 6825069 | 131818 392337 131818 1532468
~~~
