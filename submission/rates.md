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
Each class fixes $G_a$. For K quartets only the origin uses the control test so $G_a$ is its price if flagged, zero otherwise. Each fixed guess permutes the input bit. A fair test with legal guesses gives $(b_a+d_a+f_a)/2=2^{V_a+yg_*}$ by (R). Average $2^{V_a}$ over the low bit for $Y_z$ given displacement $z$. For controlled pairs without displacement write $Z_y(W)=\log Y$ at mask $W$.

**Ordinary quartets.** First price the two O banks as independent fair tests, then account for zero arguments. Forms $(1,3,4)$ give all triples once at uniform displacement. The origin is selected at $0,5$ giving $000,111$. Every selected partner tests one. Each flagged partner costs $F$ at zeros and its test is outside (20). On the origin use (R) with $r=l$ and price one when selected, $F$ otherwise, exactly the two flagged classes per bank. Its fair charge is thus $C_2$ or $P_F$. For origin flag $o$ and $a$ flagged partners the factor $Y_z$ peaks at $000$ since $C_2\ge P_F$. Starting with the unselected price and correcting the two selections gives, with $p_F=\Phi_0(F)$,
$$
 \log\operatorname{avg}_z Y_z=\log(2^{oP_F+ap_F}+o(2^{C_2}-2^{P_F})(1+2^{aF})/8),
 \qquad \log\max_z Y_z=oC_2+aF .
$$

**Zero arguments.** At fixed inherited and source inputs and chain trial, all group pivot inputs $u_i$ remain independent fair bits under the full-tag average. Indeed they enter charges only through the bank arguments: neither selection nor discrepancy legality elsewhere depends on them, and the free trials have already been averaged. For a zero bank argument, each flagged origin is forced to test zero. Relative to the fair average its charged factor increases by at most $2\Phi'_l(g)\le4/3$ at $g=1,F$, by (R), including both guesses when selected. A nonzero argument gives the fair average exactly. If the number of ordinary quartets is $b_o>0$, (4) gives $k_C\ge .125889\ell-1$, $b_o\le .481222\ell+1$ (the difference is largest at the last knot). With $b_1=\lceil b_o/2\rceil$, $b_2=b_o-b_1$, the conditional ratio after averaging over group inputs is at most
$$
 1+2^{-k_C}(4/3)^{b_1}+2^{-k_C-b_1}(4/3)^{b_1+b_2}=O(1).
$$
Indeed prefix vanishing is nested, and $b_1\log(4/3)\le .241\ell\cdot .416+O(1)<.125889\ell$ eventually while $b_2\le b_1$. With no O quartet nothing is lost. This bound is uniform even on the released types: it needs no saving from $v_I$ or $Z$. Thus after a bounded factor we may use the fair charges throughout.

For ordinary pairs let $o,a$ be the two flags in standardized order. With the same fair-bank convention and a displacement bit $z$, the factors are
$$
 Y_0=2^{oU_3+ac},\qquad Y_1=2^{oF} .
$$
At zero the selected origin costs $U_3$, and its partner tests zero outside the width product. At one the selected partner tests one. To justify the convention here, each origin bank has at most $.131\ell+1$ rows since $D\ge.09$ and $(.876-.09)/6=.131$. A vanishing argument has ratio at most $(4/3)$ per row by (R) at prices $1,c$. At fixed inherited input, for the first $j\ge1$ arguments to vanish, all $m_3$ source inputs and the group inputs in earlier blocks must vanish. Bound the stage-3 sum on the event of exactly $j$ initial vanishing arguments relative to the independent fair calculation (including a fair chain):
$$
 (2/3)^{m_3}2^{-\sum_{r<j}b_r}(4/3)^{\sum_{r\le j}b_r},
$$
where $b_r$ counts groups in block $r$. Indeed each fixed source input includes probability $1/2$ with forced test zero, at ratio at most $2/3$ including this probability, as below. Group inputs cost $1/2$ each, since after fair pricing they occur nowhere else. Drop the further restrictions for an upper bound. This is bounded since $.131\log(4/3)<.124c$ and the block sizes are nonincreasing. With no vanishing argument drop that condition and use the chain bound below. These bounds are uniform at each inherited input, before type summation.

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

At ordinary pairs apply the same argument with the second (K) to the new tag, at each fixed entering history. With $Z^{o}_0=\log((Y_0+Y_1)/2)$ and $Z^{o}_1=\log Y_0$, use the sum of bounds (21) with $Z_i,i$ replaced by $Z^{o}_a,a$ for $a=0,1$. Here $a$ distinguishes the two terms of the type bound only: no axes are released by stage 3. The $-d$ in its second term is additional to the stage-two discount because it bounds a **new** full-tag average. No multiplication of probabilities for two types of the same tag is used.

## 3.7. Combining the charges

**Pairs at stage 3.** In A put $n=N-4e\kappa$, $s=1-D-\kappa-u_2$ and $\omega_i=\omega-iD$, $a_s=1-s-\omega_i$. Thus $ea_s$ is the leftover preferred mass. Let $x$ be the surviving singleton fraction after stage 2, $y$ the flagged fraction of pair controls and $z$ the flag density on the mixed pair pool. First consider controlled pairs. For control status $i$ (local to the next formula) put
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

**Ordinary pair substitution.** In A when $i=1,D\ge.09$, replace $\omega_i$ by zero, $a_s$ by $1-s$ and the pair count rate by $b_o=1-D-.124$. There are no controls, $J=0$. The source retains at most $e(.124-u_3)x$ flags per $h$ up to mesh since the inherited outputs are certain. The mixed list satisfies $2eb_o z=J'+e(2b_o-a_s)x$ up to mesh. As before the counts for this estimate are fixed by stage 2, whose deferred and spare bins are now wholly outside controls.

Write $A_{oa}=Z^{o}_0(o,a)-(o+a)F$ for flags $o,a$. For independent density $z$ the average excess over $F$ per flag in the first type bound is
$$
 z(q_o+q'_o z),\qquad q_o=A_{10}+A_{01},\qquad q'_o=A_{11}-q_o .
$$
By §3.9, $0<q'_o<.027$, $q_o+.30q'_o<.1454$. Hence the excess is at most $.1454z+.027(z-.30)_+$, by splitting at $.30$ and using $z\le1$. The second type bound has excess $z(U_3+c-2F)\le .527z$ before its discount. The permutation rule applies to both. Therefore use three branches
$$
 (Q_j,\delta_j)=(.1454,0),\ (.1724,.0081b_o),\ (.527,D),\qquad j=0,1,2
$$
respectively, with
$$
 H_j=\Delta(.124-u_3)+(b_o-a_s/2)Q_j,\quad
 \sigma_j=F+eH_j/n,\quad P_A=P_M=\Phi_l(F+Q_j/2).
$$
Indeed aside from tags, widths and $pe$, sum the exponentials with rates $FW+Q_jJ'/2+e(H_jx-\delta_j)$. This uses the same allocation to stage-two tests as above, with only the leftover price on preferred sites not retained. For controlled pairs abbreviate $\delta_j=.101bj\xi$, and in H use $\delta_0=0$.

**Quartets.** Per status and term of (21) form
$$
 c_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}Z_i(W),\quad 0\le t<4 .
$$
Record the first entry and replace adjacent $u,v$ by $.46u+.54v$ until empty. Use the largest recorded value as $K_i,V_i,O_i$ for K,U,O respectively. Standardization permutes masks and displacements, preserving controlled low-bit pairs.

At independent density $\beta$ the mean is $\beta\mathbb E c_t$, $t\sim\operatorname{Bin}(3,\beta)$ by expansion. For $\beta\le.54$ keep trials independently with probability $\beta/.54$, then succeed with probability $.54$. Each kept count gives its recorded entry. Differentiation bounds the derivative of $\mathbb E c_t$ in magnitude by $3\max|c_{t+1}-c_t|<.15$ throughout by §3.9. Allow $.607111\cdot.15e(\beta-.54)_+$ since $\kappa\le.607111$. The permutation transfers these estimates up to mesh.

Write $x_-=\min(x_1,x_2)$ and $x_+=\max(x_1,x_2)$. For U fraction $a$ among controls (18) gives $e\kappa_C a\le2e\kappa_C x_-+1/Q_0$, also at limiting ties. Charge at $2x_-$ by $V_i\ge K_i$ without dividing the error. Put
$$
 A_{a,j}=\frac{n\Phi_l(\sigma_j)+e[\kappa_C((1-a)K_i+aV_i)+(\kappa-\kappa_C)O_i]}N. \tag{22}
$$
Pool cost with branch subtraction is $N\beta A_{2x_-,j}-ieD-e\delta_j$ plus the stated errors. In H set $A_a=P_F$.

**Density and branch.** Add $e\lambda$ times (19) slack. Bound $\beta A_{a,j}-(1+\lambda)I_0(\beta)$ by $\Phi_\lambda(A_{a,j})$. In A, $A_{a,j}<.226$ by corners, so the optimizer is below $.53915$. For $\beta>.54$ the unused rate by $I_0''\ge4/\ln2$ is at least $2N(\beta-.53915)^2/\ln2$. This pays the density error since $N>10e$ and $(\beta-.53915)^2\ge.0034(\beta-.54)$.

Keep all applicable $j$ branches throughout, and fix one for the following estimates. Write $A_a=A_{a,j}$. All local quantities use the same chosen branch.

**Prefixes.** Retention then preferred controls give nested lengths $s=1-D-\kappa-u_2,s+\omega_i$ per $\ell$. By (18) with lower density first, length $v$ costs at most $2eT(v)$ flags per $h$ up to mesh with $T(v)=x_-v+(x_+-x_-)(v-.5)_+$. Hence nonpool cost is bounded by
$$
 e[P_F\mathbb E(a'_1+a'_2)+2(P_M-P_F)T(1)+2(P_A-P_M)T(s+\omega_i)+2(C_2-P_A)T(s)]
$$
since $C_2\ge P_A\ge P_M\ge P_F$ by §3.9. The chord from $a=0$ to 1 with weights $1-2x_-,2x_-$ bounds the density price by $N\Phi_\lambda(A_0)$ plus $2ex_-c'$ where
$$
 c'=(N/e)[\Phi_\lambda(A_1)-\Phi_\lambda(A_0)]
 =\kappa_C(V_i-K_i)\int_0^1\Phi'_\lambda(A_a)\,da .
$$

**Corners.** Fix law, trial and multipliers. Use $e=0,.0751$ in A and $.0751,.195$ in H. In A take $(\lambda_t,u_t)$ among $(0,a_t),(\beta_t,0),(\beta_t,a_t)$. Split $D$ at every knot of (4) in A. Fix $\lambda$ over each piece. Use the layout of the piece's interior, taking both closed comparisons at the switch knot (including limits from below). For each choice of $l,m$ keep the same continuation price, intercept $C_*$ and price table $\mathcal D$ throughout that piece including both endpoints, as specified in §3.9. Then $n,eH_j$ are separately affine in $e,u_3$ and jointly affine in $(D,u_2)$. Thus $NA_{a,j}$ is convex in each block by perspective. Check $A_1,\sigma_j$ upper bounds at corners by clearing $N,n$. At zero they tend to $P_F,F$.

The increasing perspective $N\Phi_\lambda(A_a)$ and fixed chord preserve convexity. Both variable $T$ terms are convex across $.5$ since $x_+\ge x_-$. Remaining terms minus the **single line** $C_*+e\mathbb E\mathcal D(A,U)$ are affine per block. We only pass to (8) after the comparison with that line, by (H) and the interpolation in §3.9. Thus corners suffice regardless of feasibility. At zero the rate is bounded by $\Phi_\lambda(P_F)+2^{-25}<C_*$ including the cap trial by §3.9.

At corners raise $T(v)$ to $x_1\min(v,.5)+x_2(v-.5)_+$, by ordering, and raise $x_-$ to $x_1$ in the chord. Use $c_*$ equal to $c'$ at $.0751$ and least allowed $u_3$ since $A_a$ decreases in $u_3$. In H use zero. By corners $0\le s+\omega_i\le1$ in A ($\ge.373$ for controlled pairs). With $\theta=\min(1,2s)$, $\theta'=\min(1,2s+2\omega_i)$ (use $\omega_i=0$ in H), put
$$
 \begin{aligned}
 v_{0,1}&=P_M+(P_A-P_M)\theta'+(C_2-P_A)\theta+2c_*,\\
 v_{0,2}&=P_M+(P_A-P_M)(2s+2\omega_i-\theta')+(C_2-P_A)(2s-\theta),\qquad v_{1,t}=P_F .
 \end{aligned}
$$
Including (6),(20) and tags gives the maximum over corners and $i,j$ of
$$
 \begin{aligned}
 &e[1.5+p-\delta_j+H(P,W\mid U)+\lambda E_0+\mathbb E(a'_1v_{q,1}+a'_2v_{q,2})\\
 &\qquad -(1+\lambda)\mathcal B+\lambda(D-1.5)-iD+l u_2+m u_3]
 +N\Phi_\lambda(A_0)+2^{-25}+e2^{-35}+o(1). \tag{25}
 \end{aligned}
$$

**Meshes.** In $1/Q_0$ units use $1100+53$ for (20), 100 for prefixes, $386\cdot100$ for first permutation counts and 10000 for stage-3 windows and permutation. The latter covers 16 mixed mask errors of five at log prices below eight, and window errors below ten with coefficients below three. The two predicted fractions can equivalently be clipped to $[0,1]$ before applying the excess inequality, moving the corresponding counts by at most their window errors. Width slopes before the chord are below $4e$ by nested premiums, $2x_t\le1$, $|\partial_{u_3}H_j|\le1$ and explicit charges. Add $4(1100+53)$ for cap substitutions. All fit $2^{25}/Q_0$.

Near the cap use its endpoint at $\lambda=0$ with its $p$ throughout. In A $\omega$ is constant there. Both partials of $z\Phi_l(F+w/z)$ have magnitude at most one for $z=n,w=eH_j$ by $0\le F+w/z<1$. The last slope of $\kappa$ is $34426/29109<r=1.2$. The total absolute $D$ slope is at most
$$
 [4r+1.4(1+r)+1.6(1+2r)+2+r+2+1+.5(2+r)]e<22e:
$$
respectively the singleton mass, controlled and ordinary groups, nested prefix, discounts and change of $H_j$. Indeed $s+\omega_i$ and $a_s$ have slope magnitude at most $2+r$, $2T$ is 1-Lipschitz and the nonnegative nested premiums sum to at most one. The ordinary pair count has slope $-1$, and all $Q_j<1$. In H only the preferred premium varies, slope at most $e$. With $e2^{-41}$ for (19) this fits $e2^{-35}$.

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
 L=1.5+p-\delta_j+\lambda(D-1.5)-iD+l u_2+m u_3+
 \frac{N\Phi_\lambda(A_0)+2^{-25}-C_*}{e}<C_u=-(b_*+Z_u)/2. \tag{26}
$$
A margin exceeding $2^{-35}+10^{-10}$ suffices by (H).

## 3.9. Finite certificate

Use §8 intervals. For $r>0$ use $Y+r\log(1+2^{(X-Y)/r})$ for $\mathcal L_r(X,Y)$. Absolute exponent is below $34$, so $|x|\ln 2/4<8$. All trial constants below are for the proof, not searches by the protocol.

Trials 0–5 take successive closed intervals of (4); trial 6 prices the A cap. Use 7 on $[0,.5]$ in H and 8 at its cap. Within $2^{-41}$ of either cap use its cap trial with the endpoint allowance of §3.7. Each trial fixes its multiplier before taking corners. In trials 0–5 use $(\beta_2,\beta_3,\xi)=(.181798,.074877,.289)$; in trial 6 use $(.199484,.075506,.297)$. The column $d$ selects one of two families (not an axis length). Use the cap parameters throughout the cap neighborhood.

~~~
trial d lambda
0 0 0.8475384
1 0 0.4900000
2 0 0.4610587
3 0 0.3546471
4 0 0.3421333
5 0 0.3233085
6 1 0.0000000
7 1 0.1058000
8 1 0.0000000
~~~

**Interpolated prices.** In A use key $dLM$ with $L=\mathbf1_{l>0}$ and $M=\mathbf1_{m>0}$, distinct from the left endpoint label below. In H use key 111 for the line only (not for the multipliers). Use the listed intercept $C_*$ and shift $\delta$, both in $10^{-8}$ units, and take $\mathcal D=\mathcal D^{(2d)}+\delta-\delta_{d00}$ entrywise. In particular the two end keys $d00,d11$ are exactly the lines numbered $2d,2d+1$ in (8) and §4.4.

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

**Local calculations.** For each A key $dLM$ loop over 16 masks (origin low) and $a=0,\ldots,7$. For K,U evaluate forms $(8,1,3,7),(15,1,2,4)$ on $a,a\mathbin{\rm xor}1,a+8$ with high bit the chain test and selection fixed at $s_E(a)$. Form (U), average adjacent pairs of $2^{V_a}$, then take logs of the average and maximum. For O use §3.6. Build each four-entry $c$ vector by mask weight and take the largest first entry under the reductions of §3.7. Similarly use forms $(3,1)$ on $a,a\mathbin{\rm xor}1,a+2$ for controlled pairs, $a=0,1$; average $2^{V_a}$ before the log. The tables here give floors in units $10^{-5}$. The two slope columns are for $q,d_0$, and amp is $q'+d_0(\xi)+d_0'$.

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
For ordinary pairs, in order $m=0,.074877,.075506$, these are floors in units $10^{-8}$ from the two factors in §3.6. Also $F+.527/2<1$.
~~~
q_o slope at30 peak
13750352 2599520 14530208 52606881
13751971 2563594 14521050 52440769
13751979 2563312 14520973 52439459
~~~
Here at30 means $q_o+.30q'_o$ and peak means $U_3+c-2F$.

For controlled pairs the intercepts are $Q-\xi q'$ and $R/\xi-\xi d_0'$, both positive. In particular $Q+.101<1$ and $F+(Q+.101)/2\le U_3+R\le1$, so the prefix prices are ordered. The next line gives floors in units $10^{-9}$ of the extreme $t_u$, maxima of $A_{1,0},A_{1,1},A_{1,2}$ and of $\sigma_j$ over all branches, optimizer at $.226$ and zero multiplier, maximum quartet (U), maximum derivative bound, maximum amp and pair (U), and extreme A powers. The four subsequent lines give floors of $\Phi_\lambda(P_F)+2^{-25}$ in trials 0–6 in order $LM=00,01,10,11$, all below the corresponding intercept even with one unit added.
~~~
lo hi A0 A1 A2 sigma opt pref der amp pref3 pmin pmax
473660665 909234707 220577637 220940418 225713752 355411973 539082925 1052631578 121266234 98573880 1090909090 1000000000 1000000000
86316419 86641144 86674376 86808766 86825969 86852460 87462871
85735834 86056275 86089069 86221685 86238661 86264803 86862509
85607602 85927100 85959798 86092024 86108950 86135015 86676583
85036008 85351321 85383591 85514085 85530790 85556513 86086400
~~~

**Corner data.** In A a key gives trial number, endpoint (L, R or cap C), pair branch $j$, then position 0–2 in the list $(l,u_2)=(0,.077),(\beta_2,0),(\beta_2,.077)$. Use controlled pairs for $i=0$ or trials 0–1, ordinary pairs otherwise. For $j=0,1$ each line gives four pairs $(B_*,\Gamma)$ in order $(\mathbf1_{m>0},i)=00,01,10,11$. For $j=2$ (trials 2–6 only) take only $01,11$ in this order. Use
$$
 b_*=10^{-7}B_*-\delta,\qquad \gamma=10^{-7}\Gamma .
$$
Use the shift of the corresponding $dLM$ key. For H take the single pair at each endpoint with $l=m=u_2=u_3=i=j=0$.
~~~
key B0 G0 B1 G1 B2 G2 B3 G3
0L00 -20464597 2258830 -20464597 2258828 -20478328 2225623 -20478328 2225623
0L01 -20416468 3416820 -20416469 3416818 -20435180 3302931 -20435180 3302929
0L02 -20362254 4309953 -20362254 4309953 -20378966 4245195 -20378966 4245195
0L10 -20461712 2307784 -20461712 2307777 -20476539 2253149 -20476539 2253149
0L11 -20410372 3518645 -20410372 3518643 -20428143 3422706 -20428143 3422705
0L12 -20385724 3985168 -20385724 3985168 -20404014 3893163 -20404013 3893165
0R00 -20545012 1337275 -20467899 1382830 -20575435 882840 -20465964 1360047
0R01 -20524685 2029849 -20531677 1837647 -20538033 2002983 -20530227 1815424
0R02 -20582384 831513 -20527985 1304195 -20614191 220493 -20526079 1281985
0R10 -20550526 1145205 -20403895 1380160 -20583043 597862 -20401307 1357364
0R11 -20523122 2027514 -20487528 1835596 -20536470 2001232 -20485555 1813359
0R12 -20579945 846983 -20474739 1302032 -20611406 250917 -20472221 1279809
1L00 -23762888 1214676 -23763382 1333631 -23768833 1289125 -23777613 1312054
1L01 -23722042 1975718 -23751650 1780321 -23735611 1950555 -23765360 1759356
1L02 -23761319 1452967 -23789655 1255133 -23776371 1427588 -23803334 1234085
1L10 -23759258 1259346 -23760558 1333672 -23765202 1335147 -23774817 1312093
1L11 -23720966 1975869 -23749932 1780338 -23734573 1950709 -23763674 1759373
1L12 -23759803 1453375 -23787471 1255204 -23773253 1428133 -23801186 1234154
1R00 -23795141 749047 -23704097 431337 -23809220 722627 -23717137 412002
1R01 -23740793 1212955 -23696951 904834 -23758132 1187662 -23709783 886072
1R02 -23811340 778885 -23728496 376527 -23816631 955915 -23741119 357677
1R10 -23778184 1070286 -23776443 434181 -23805598 747540 -23790441 414841
1R11 -23762502 1214140 -23768669 908025 -23776125 1188562 -23782302 889256
1R12 -23805616 802554 -23801053 379302 -23818138 840597 -23814573 360442
2L00 -24046530 770725 -24014810 442993 -24061647 734502 -24023662 423350
2L01 -23998724 1225902 -24007283 918223 -24015788 1200543 -24016414 899149
2L02 -24062727 865278 -24038106 387877 -24069087 998742 -24046880 368739
2L10 -24030246 1115239 -24068846 445225 -24057700 801758 -24080805 425667
2L11 -23998919 1225905 -24058416 920616 -24015283 1200369 -24069965 901618
2L12 -24062782 814749 -24091368 390017 -24073663 852663 -24102956 370949
2L20 -23991725 442816 -24000350 423193
2L21 -23997927 918387 -24007279 899340
2L22 -24024837 388054 -24033847 368945
2R00 -24038140 756861 -24086266 265037 -24051221 730169 -24108516 -24352
2R01 -23991884 1225179 -24017447 918335 -24007080 1199481 -24028539 899338
2R02 -24095486 340636 -24098442 389183 -24117459 78486 -24111602 370159
2R10 -24043626 758395 -24080138 330433 -24049418 731310 -24103359 18424
2R11 -24007336 1225867 -24018526 918484 -24022867 1200247 -24030290 899514
2R12 -24074554 814268 -24097589 389342 -24084968 862285 -24110152 370331
2R20 -24118571 447315 -24131024 427755
2R21 -24115048 923294 -24127525 904313
2R22 -24145992 392249 -24158316 373187
3L00 -24953633 773052 -24939798 1438376 -24962809 746628 -24988569 808293
3L01 -24931515 1350310 -24875499 944513 -24946004 1354828 -24876885 1644942
3L02 -24996321 739660 -24964653 413421 -25007037 762660 -24973864 566901
3L10 -24952188 778327 -24913196 1659697 -24961377 752542 -24952726 1114794
3L11 -24921931 1405299 -24852419 956731 -24935956 1426976 -24852307 1727000
3L12 -24983301 715808 -24938903 412836 -24996540 689844 -24948872 539330
3L20 -24797859 1436824 -24835334 800920
3L21 -24768608 942081 -24786988 1643874
3L22 -24859706 410697 -24887257 564846
3R00 -24980973 401454 -25051519 -263801 -24990346 374341 -25061106 -181726
3R01 -24982181 882184 -24961721 519073 -24996281 856621 -24974850 501688
3R02 -25028345 529773 -25053005 -11762 -25046257 473451 -25065421 -28289
3R10 -24992418 404190 -25014407 592014 -25001245 378310 -25034620 228253
3R11 -24988438 909171 -24946127 521792 -25003663 862647 -24957470 566558
3R12 -25014277 810902 -25035825 -8846 -25024297 860910 -25047710 -21639
3R20 -24913461 38720 -24932412 14732
3R21 -24892157 517460 -24915081 500278
3R22 -24946810 -14526 -24962185 -31007
4L00 -25076742 404312 -25125726 591747 -25085880 377483 -25135392 660263
4L01 -25062940 1138248 -25130447 602244 -25075392 1205906 -25109933 1301335
4L02 -25139583 362346 -25165278 5156 -25152921 337154 -25162389 417246
4L10 -25073036 405913 -25091903 1195284 -25078925 378711 -25116245 927447
4L11 -25049926 1211806 -25075121 667647 -25061257 1273757 -25068655 1489835
4L12 -25137604 367063 -25169032 11220 -25150556 337805 -25160485 455093
4L20 -24968161 1306165 -25003264 662274
4L21 -24946194 598242 -24958399 1300903
4L22 -25015753 2451 -25058357 416751
4R00 -25122060 108672 -25183924 -434042 -25134117 81912 -25191642 -321370
4R01 -25119586 605538 -25113008 188733 -25132090 579296 -25119222 171304
4R02 -25156445 348392 -25197403 -341364 -25172389 268669 -25207601 -357652
4R10 -25108870 110314 -25164017 -65915 -25117346 83190 -25180439 -304120
4R11 -25089960 1059945 -25083321 197256 -25102862 1127126 -25086433 467609
4R12 -25146947 474268 -25176927 -330412 -25145081 750143 -25178905 -71431
4R20 -25073408 -306708 -25095784 -323714
4R21 -25054278 187332 -25074921 170231
4R22 -25116376 -343386 -25130455 -359620
5L00 -25246344 118796 -25306023 540153 -25260779 91023 -25328821 -93106
5L01 -25214484 993720 -25238854 200838 -25236073 838365 -25234335 749099
5L02 -25288795 461922 -25331273 -231982 -25303027 418117 -25322063 566544
5L10 -25216266 123635 -25289188 265384 -25224859 93006 -25305298 -80515
5L11 -25198536 1080669 -25213962 261283 -25210619 1165588 -25209477 895325
5L12 -25284055 105948 -25311533 -318753 -25286488 186476 -25303292 181777
5L20 -25177054 538337 -25201097 -96085
5L21 -25111424 197895 -25168595 748091
5L22 -25204195 -235117 -25242479 565487
5R00 -25310825 -447237 -25381021 -727450 -25323988 -474033 -25397607 -984715
5R01 -25293104 63412 -25312277 -447006 -25307716 37557 -25328286 -461175
5R02 -25365147 -465884 -25399307 -975201 -25377578 -453824 -25407904 -989634
5R10 -25286964 -436819 -25374296 -674633 -25300142 -463384 -25388279 -821410
5R11 -25265015 543113 -25324942 -440375 -25288066 292145 -25335952 -455294
5R12 -25340402 -222247 -25396483 -967336 -25356884 -238373 -25408643 -982113
5R20 -25322829 -971461 -25335122 -986624
5R21 -25312277 -447006 -25328286 -461175
5R22 -25338987 -977005 -25354266 -991252
6C00 -28736837 -1034472 -28752478 -851846 -28758153 -1128545 -28748621 -425499
6C01 -28640127 573279 -28628701 1321253 -28689648 484453 -28621445 1631915
6C02 -28707624 -599975 -28750017 -323718 -28757482 -570084 -28751779 -133588
6C10 -28701582 -796684 -28746118 -811000 -28721401 -880608 -28747754 -512447
6C11 -28639647 576779 -28613719 1563922 -28639463 485164 -28623643 1607523
6C12 -28725473 -385004 -28757954 -606662 -28727818 -389352 -28764427 -445177
6C20 -28702013 81021 -28719088 -84813
6C21 -28628701 1321253 -28596981 1635420
6C22 -28721259 9772 -28731427 -105988
7L -25896505 125981
7R -26144856 -2017241
8C -26825494 -8759
~~~

**Reproduction of (26).** For an A key use $e=.0751$ and the indicated knot. Loop over the three lines and all their pairs. For $m=0$ use $u_3=.124$; for $m>0$ check both $0,.124$. In H check both $.0751,.195$ for each $D$ endpoint. For each such column:

1. Use (22) for $a=0,1$, first with the least allowed $u_3$ for $c_*$ (zero chord in H), then the current $u_3$ for $L$ and for the maxima above. In each case use the indicated branch throughout including the subtraction $\delta_j$ in (26).
2. Compute $s,\theta$ and both $v_{0,t}$, $v_{1,t}=P_F$. For each symbol compute $V_{uPW}$ at the four binary pairs, then both $T_{uP}$, $t_u,Z_u,C_u$ and subtract $L$.
3. For each trial, endpoint and branch group (combine H endpoints within trial) take the minimum separately for each symbol. Below are floors at scale $10^8$: for printed integer $q$ the scaled minimum is in $[q,q+1]$. Use the minimum of lower ends and minimum of upper ends to check these enclosures.

~~~
group columns u0 u1 u2 u3
0L0 18 2995 4048268 586173 2981
0L1 18 9599 4059875 742692 9588
0R0 18 254433 4303277 2994 3004
0R1 18 310601 4341350 92561 92551
1L0 18 101113 1464440 256665 101120
1L1 18 116161 1477031 333229 116169
1R0 18 73750 1603169 134903 73742
1R1 18 116563 1592711 249886 116556
2L0 18 39871 1241891 170650 39856
2L1 18 74916 1247502 294102 74926
2L2 9 2021851 2823546 2735093 2957731
2R0 18 34935 1417169 13359 13375
2R1 18 121614 1450887 119182 119189
2R2 9 3118825 3550047 3933154 382074
3L0 18 3063 3063 36518 432494
3L1 18 27292 27292 56332 838960
3L2 9 2594309 2706382 3289784 6285308
3R0 18 5130 111876 4224 4223
3R1 18 69315 69499 71983 69321
3R2 9 5864321 5943259 6573171 8477008
4L0 18 3000 3002 3163 4934
4L1 18 33886 33886 33912 38819
4L2 9 5933506 5904730 6591877 8349039
4R0 18 2988 17087 2986 2998
4R1 18 66801 66802 81865 66887
4R2 9 8495390 8398623 9233235 9965421
5L0 18 2989 2989 10613 164252
5L1 18 38552 38550 63379 1044637
5L2 9 8506729 8370686 9173948 10528205
5R0 18 67263 59948 4019 4037
5R1 18 138605 138679 137803 137786
5R2 9 11931519 11516125 12787827 12388699
6C0 18 34946 184876 34946 34953
6C1 18 168144 221177 168144 168150
6C2 9 11400903 11054781 11400903 10545409
7 4 331297 944673 331297 331292
8C 2 3175266 3175269 3175266 6306981
~~~
These are $26\cdot18+9\cdot9+4+2=555$ columns and 2220 comparisons. Every margin is above $.00002>2^{-35}+10^{-10}$. This proves (8), including mesh and window errors.
