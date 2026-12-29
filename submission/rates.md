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

**Stopping weight.** Locally put $l=\lambda_2,m=\lambda_3$. In A use $P_F=.1709$ for $\lambda>0$, $.1699251$ otherwise. Set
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

At independent density $\beta$ the mean is $\beta\mathbb E c_t$, $t\sim\operatorname{Bin}(3,\beta)$ by expansion. For $\beta\le.54$ keep trials independently with probability $\beta/.54$, then succeed with probability $.54$. Each kept count gives its recorded entry. Differentiation bounds the derivative of $\mathbb E c_t$ in magnitude by $3\max|c_{t+1}-c_t|<.15$ throughout by §3.9. Allow $.565\cdot.15e(\beta-.54)_+$ since $\kappa\le.565$. The permutation transfers these estimates up to mesh.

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

**Corners.** Fix law, trial and multipliers. Use $e=0,.0749$ in A and $.0749,.195$ in H. In A take $(\lambda_t,u_t)$ among $(0,a_t),(\beta_t,0),(\beta_t,a_t)$. Split $D$ at every knot of (4) in A. Keep one $\lambda$ and one table throughout each piece, including its two endpoints. Then $n,eH_j$ are separately affine in $e,u_3$ and jointly affine in $(D,u_2)$. Thus $NA_{a,j}$ is convex in each block by perspective. Check $A_{1,1},\sigma_1$ upper bounds at corners by clearing $N,n$. At zero they tend to $P_F,F$.

The increasing perspective $N\Phi_\lambda(A_{a,0})$ and fixed chord preserve convexity. Both $T$ terms are convex across $.5$ since $x_+\ge x_-$. Remaining terms minus $B(e)$ are affine per block. Thus corners suffice regardless of feasibility. At zero the rate is bounded by $\Phi_\lambda(P_F)+2^{-25}<C_*$ including the cap trial by §3.9.

At corners raise $T(v)$ to $x_1\min(v,.5)+x_2(v-.5)_+$, by ordering, and raise $x_-$ to $x_1$ in the chord. Use $c_*$ equal to $c'$ at $.0749$ and least allowed $u_3$ since $A_{a,0}$ decreases in $u_3$. In H use zero. By corners $s+\omega\ge.606$ in A, $\ge.5$ in H. With $\theta=\min(1,2s)$ put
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

Near the cap use its endpoint at $\lambda=0$ with its $p$ throughout. In A $\omega$ is constant there. Both partials of $z\Phi_l(F+w/z)$ have magnitude at most one for $z=n,w=eH_j$ by $0\le F+w/z<1$. With $r=1$ bounding the last slope $35/37$ of $\kappa$, the total absolute $D$ slope is at most $[4r+1.4(1+r)+1.6(1+2r)+1+r+1]e<20e$. In H only the preferred premium varies, slope at most $e$. With $e2^{-41}$ for (19) this fits $e2^{-35}$.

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
 L=1.5+p+\lambda(D-1.5)-iD+l u_2+m u_3+
 \frac{N\Phi_\lambda(A_{0,0})+2^{-25}-C_*}{e}<C_u=-(b_*+Z_u)/2. \tag{26}
$$
A margin exceeding $2^{-35}+10^{-10}$ suffices by (H).

## 3.9. Finite certificate

Use §8 intervals. For $r>0$ use $Y+r\log(1+2^{(X-Y)/r})$ for $\mathcal L_r(X,Y)$. Absolute exponent is below $34$, so $|x|\ln 2/4<8$. All trial constants below are for the proof, not searches by the protocol.

Trials 0–4 take the successive closed intervals of (4); trial 5 prices the A cap. Use 6 on $[0,.5]$ in H and 7 at its cap. Within $2^{-41}$ of either cap one can use its cap trial with the endpoint allowance of §3.7. Each trial fixes its multiplier before taking corners.

~~~
trial table lambda
0 0 0.85177766
1 0 0.39333429
2 0 0.33595584
3 0 0.31319689
4 0 0.28400000
5 1 0.00000000
6 1 0.10499999
7 1 0.00000000
~~~

**Local calculations.** Bits $d,l,m$ below indicate positivity of $\lambda,\lambda_2,\lambda_3$ in A. For each $dl$ loop over 16 masks (origin low) and $a=0,\ldots,7$. For K,U evaluate forms $(8,1,3,7),(15,1,2,4)$ on $a,a\mathbin{\rm xor}1,a+8$ with high bit the chain test and selection fixed at $s_E(a)$. Form (U), average adjacent pairs of $2^{V_a}$, then take logs of the average and maximum. For O use §3.6. Build each four-entry $c$ vector by mask weight and take the largest first entry under the reductions of §3.7. Similarly use forms $(3,1)$ on $a,a\mathbin{\rm xor}1,a+2$ for pairs, $a=0,1$; average $2^{V_a}$ before the log. The tables here give floors in units $10^{-5}$. The two slope columns are for $q,d_0$, and amp is $q'+d_0(\xi)+d_0'$.

~~~
dl F K0 K1 V0 V1 O0 O1 maxU max3diff
00 32192 80222 96653 84293 129803 79637 155074 105263 12126
01 32441 80235 96315 83977 129077 80149 155821 100791 12056
10 32368 80585 97028 84646 130282 79998 155601 105290 12204
11 32619 80602 96695 84337 129566 80516 156355 100817 12134
~~~
Here maxU bounds (U) by its floor plus one unit, and max3diff likewise for $3\max|c_{t+1}-c_t|$ across all six vectors. The columns give $V_i\ge K_i$.

~~~
dlm p C2 U3 Q R PA amp maxU slopeQ slopeD
000 99999 58496 58496 14537 1644 33182 9868 109090 2599 1839
001 99181 58496 57927 14419 1608 32817 9757 107082 2558 1889
010 99000 57239 58496 14400 1632 32705 9856 109147 2592 1874
011 98171 57239 57927 14284 1597 32350 9746 107139 2551 1923
100 99295 58496 58496 14440 1636 33176 9859 109131 2594 1864
101 98469 58496 57927 14324 1600 32812 9749 107122 2553 1913
110 98287 57239 58496 14301 1624 32700 9847 109188 2587 1899
111 97450 57239 57927 14188 1589 32346 9738 107180 2546 1947
~~~
The intercepts are $Q-\xi q'$ and $R/\xi-\xi d_0'$, both positive. Next take floors in units $10^{-9}$ of the extreme $t_u$, maxima of $A_{1,0},A_{1,1},\sigma_1$, product bound of §3.7, optimizer at $.223$ and zero multiplier, maxima from the last two quartet columns, maximum amp and pair (U), and extreme A powers. The last line gives floors of $\Phi_\lambda(P_F)+2^{-25}$ in A, one per trial, all below $C_*$ even with one unit added.
~~~
lo hi A0 A1 sigma1 product opt pref der amp pref3 pmin pmax
473645809 921750537 219539848 222565040 352115449 301940596 538566199 1052900989 122046221 98684265 1091884981 974501900 999999287
86816363 87265685 87343616 87376412 87420185 87462923
~~~

**Corner data.** A key in A consists of the trial and L or R for left or right endpoint (C for cap). Each line appends the position in the ordered list $(l,u_2)=(0,.077),(.18,0),(.18,.077)$. The four consecutive pairs of integers on that line give $(b_*,\gamma)$ scaled by $10^7$ in order $(\mathbf1_{m>0},i)=00,01,10,11$. For H, take the single pair at each endpoint with $l=m=u_2=u_3=i=0$.
~~~
key b0 g0 b1 g1 b2 g2 b3 g3
0L0 -20489316 2061124 -20489314 2061153 -20489235 2063297 -20489235 2063294
0L1 -20418711 3341981 -20418711 3341986 -20417253 3385588 -20417253 3385589
0L2 -20419957 3419519 -20419957 3419517 -20415362 3474208 -20415362 3474207
0R0 -20561134 1424193 -20463186 1572950 -20572045 1170903 -20462175 1545480
0R1 -20478958 1977100 -20474718 1977714 -20480677 1950405 -20474807 1951003
0R2 -20601492 420447 -20465846 1445292 -20610730 135429 -20465119 1418576
1L0 -24705517 1417949 -24652948 1582054 -24715796 1240012 -24655713 1554694
1L1 -24662795 1986133 -24612217 1985119 -24659637 1959544 -24614907 1958492
1L2 -24706776 1455535 -24665830 1454579 -24708912 1429048 -24668520 1427952
1R0 -24731851 964204 -24715420 963849 -24749483 936972 -24718185 936488
1R1 -24672792 1385678 -24672792 1385678 -24675483 1359050 -24675483 1359050
1R2 -24778891 325572 -24726405 855138 -24789735 63818 -24729096 828510
2L0 -25252361 961913 -25238633 961280 -25254117 934515 -25240201 933879
2L1 -25219419 1384089 -25207582 1383464 -25221623 1357443 -25209743 1356822
2L2 -25256740 944529 -25245936 852463 -25261432 826423 -25247810 825816
2R0 -25279278 634921 -25266450 634388 -25281019 607528 -25268059 606996
2R1 -25245353 1066934 -25233161 1066343 -25247468 1040288 -25235266 1039702
2R2 -25285207 532293 -25271301 535443 -25292726 381122 -25273201 508803
3L0 -25473270 633248 -25434924 635416 -25474756 605856 -25436762 608121
3L1 -25417216 1271063 -25327075 1064457 -25426189 1039220 -25333868 1038038
3L2 -25485229 534888 -25432033 536743 -25485252 508129 -25437850 510230
3R0 -25499400 263660 -25481328 263006 -25500613 236268 -25482234 235609
3R1 -25468098 706739 -25418094 708229 -25469918 680097 -25423382 681726
3R2 -25514248 144614 -25479892 175141 -25529244 -227869 -25481294 148506
4L0 -25744712 265274 -25660038 265917 -25747563 238004 -25660992 238693
4L1 -25636623 931787 -25532762 1431677 -25647891 713483 -25546006 1226067
4L2 -25725197 177564 -25641692 180628 -25730099 151072 -25640962 153310
4R0 -25787656 -249442 -25795492 -249036 -25788547 -276813 -25796112 -276418
4R1 -25740004 212111 -25763881 209183 -25744967 185610 -25765456 182555
4R2 -25804039 -321127 -25788980 -321423 -25812182 -466355 -25790193 -348043
5C0 -28698219 -299536 -28698219 -299536 -28704974 -392974 -28704974 -392974
5C1 -28583011 1546500 -28580797 1268858 -28609664 1235063 -28588452 1178016
5C2 -28724019 -504748 -28719814 -426060 -28728826 -564928 -28719946 -418931
6L -25911816 100228
6R -26148397 -2017542
7C -26851486 -14286
~~~

**Reproduction of (26).** For an A key use $e=.0749$ and the indicated knot. Loop over the three lines and their four pairs. For $m=0$ use $u_3=.123$; for $m>0$ check both $0,.123$. In H check both $.0749,.195$ for each $D$ endpoint. For each such column:

1. Use (22) for $a=0,1$, first with the least allowed $u_3$ for $c_*$ (zero chord in H), then the current $u_3$ for $L$ and for the maxima above. For $j=1$ use the added $.13$ in $H_j$; only $j=0$ enters (26).
2. Compute $s,\theta$ and both $v_{0,t}$, $v_{1,t}=P_F$. For each symbol compute $V_{uPW}$ at the four binary pairs, then both $T_{uP}$, $t_u,Z_u,C_u$ and subtract $L$.
3. For each trial and endpoint group take the minimum separately for each symbol. Below are floors at scale $10^8$: for printed integer $q$ the scaled minimum is in $[q,q+1]$. Use the minimum of lower ends and minimum of upper ends to check these enclosures.

~~~
group columns u0 u1 u2 u3
0L 18 554583 5720944 860397 554571
0R 18 603168 5870316 9589 9572
1L 18 265828 1146729 389127 265822
1R 18 45973 1345570 12044 12056
2L 18 19516 42194 133853 19499
2R 18 17590 139836 17589 17592
3L 18 19501 19502 108365 60038
3R 18 32372 61211 13179 13178
4L 18 19502 19501 31440 919110
4R 18 137954 52315 8649 8650
5C 18 13997 14000 13997 13983
6 4 130842 822020 130842 130859
7C 2 3054206 3054203 3054206 5427539
~~~
These are $11\cdot18+4+2=204$ columns and 816 comparisons. Every margin is above $.00008>2^{-35}+10^{-10}$. This proves (8), including mesh and window errors.
