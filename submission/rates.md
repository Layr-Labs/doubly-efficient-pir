# 3 continued. Counting the raw list

Use log rates per $h$, dropping $o(1)$ slot and polynomial losses. Subsequence limits suffice by compactness and fixed finite grids and alphabets.

## 3.5. Widths and prices

With $I_0=1-H$ put
$$
 \Phi_r(g)=(1+r)\log((1+2^{g/(1+r)})/2)=\max_{0\le t\le1}(tg-(1+r)I_0(t)).
$$
Its derivative and optimizer are $1/(1+2^{-g/(1+r)})$, so prices are increasing convex and 1-Lipschitz.

Use limits $e=\ell/h,D=d/\ell,N=1-3e$, pool density $\beta$, rates $\kappa,\kappa_C,b=.438,\omega=\min(b,219D/34)$ from (4) in A, all four zero in H. The empirical law of $(A,U,P,Z)$ has balanced $A,q=P+W$ and $P\ge A$. Put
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

**Zero arguments.** At fixed inherited and source inputs and chain trial, all group pivot inputs $u_i$ remain independent fair bits under the full-tag average. Indeed they enter charges only through the bank arguments: neither selection nor discrepancy legality elsewhere depends on them, and the free trials have already been averaged. For a zero bank argument, each flagged origin is forced to test zero. Relative to the fair average its charged factor increases by at most $2\Phi'_l(g)\le4/3$ at $g=1,F$, by (R), including both guesses when selected. A nonzero argument gives the fair average exactly. If the number of stage-two ordinary quartets is $b_o>0$, (4) gives $k_C\ge .11648\ell-1$, $b_o\le .50004\ell+1$ (the difference is largest at the last knot). With $b_1=\lceil b_o/2\rceil$, $b_2=b_o-b_1$, the conditional ratio after averaging over group inputs is at most
$$
 1+2^{-k_C}(4/3)^{b_1}+2^{-k_C-b_1}(4/3)^{b_1+b_2}=O(1).
$$
Indeed prefix vanishing is nested, and $b_1\log(4/3)\le .251\ell\cdot .416+O(1)<.11648\ell$ eventually while $b_2\le b_1$. With no O quartet nothing is lost. This bound is uniform even on the released types: it needs no saving from $v_I$ or $Z$. Thus after a bounded factor we may use the fair charges throughout.

For ordinary pairs let $o,a$ be the two flags in standardized order. With the same fair-bank convention and a displacement bit $z$, the factors are
$$
 Y_0=2^{oU_3+ac},\qquad Y_1=2^{oF} .
$$
At zero the selected origin costs $U_3$, and its partner tests zero outside the width product. At one the selected partner tests one. For ordinary quartets at stage three the earlier O formula applies with $l,F,C_2,P_F$ replaced simultaneously by $m,c,U_3,F$. The same partner tests work, and the origin has the same two possible prices as a pair origin. Thus selection and block suffice for the flagged bank counts even in a block with both sizes.

To justify the convention for both sizes, each stage-three origin bank has at most $.131\ell+1$ rows since $D\ge.09$ and $(.876-.09)/6=.131$. A vanishing argument has ratio at most $(4/3)$ per row by (R) at prices $1,c$. At fixed inherited input, for the first $j\ge1$ arguments to vanish, all $m_3$ source inputs and the group inputs in earlier blocks must vanish. Bound the stage-3 sum on the event of exactly $j$ initial vanishing arguments relative to the independent fair calculation (including a fair chain):
$$
 (2/3)^{m_3}2^{-\sum_{r<j}b_r}(4/3)^{\sum_{r\le j}b_r},
$$
where $b_r$ counts groups in block $r$. Indeed each fixed source input includes probability $1/2$ with forced test zero, at ratio at most $2/3$ including this probability, as below. Group inputs cost $1/2$ each, since after fair pricing they occur nowhere else. Drop the further restrictions for an upper bound. This is bounded since $.131\log(4/3)<.124c$ and the block sizes are nonincreasing. With no vanishing argument drop that condition and use the chain bound below. These bounds are uniform at each inherited input, before type summation.

**Chain.** At fixed inherited input factors now separate. Only controls use their own inputs. Split by first input one, including all zero. Through it inputs are fixed at probability $1/2$ each with tests zero. The next test if present is one. Later inputs remain uniform and later tests independent fair even given inputs by distinct free entries of that column.

For fixed noncontrol input including its probability the ratio to fair is at most $\Phi'_r(1)\le2/3$ by (R) since prices there are at most one, or $1/2$ on unused tests. For controls the guesses use opposite effective bits, giving
$$
 \frac{2(b_a+d_{a+1})}{b_a+d_a+f_a+b_{a+1}+d_{a+1}+f_{a+1}}. \tag{U}
$$
Section 3.9 bounds this by $1.054$ for quartets, $1.1$ for pairs. Reversal puts noncontrols first, offsetting all control losses since $.077c>.4275\log(1.054)$ and $.124c>.438\log(1.1)$. The forced one costs at most twice its fair average by positivity. Summing prefixes costs at most $2(\ell+1)$.

For each quartet put $Z_0=\log\operatorname{avg}_zY_z$, $Z_1=\log\max_zY_z$ on two bits for K,U and three for O. The product is constant per unrefined type. Keep the release index $i$ fixed. For $i=0$, (K) bounds the mass of each such type by $S(h)$ times its uniform displacement probability. Enlarge to all displacements for the product average with these same prices. For $i=1$ the mass is at most $S(h)2^{-d}$ per type, so use the product of maxima. Thus for the restricted uniform-tag sum (not normalized conditionally) the bound in bits is
$$
 S(h)\operatorname{poly}(h)2^{\sum Z_i-id}. \tag{21}
$$
There are polynomially many types for fixed patterns. Sum both contributions after applying the corresponding continuation bounds. All test prices and class rules used in this enlargement are defined at the chosen $i$, including off its actual support.

In the mixed ordinary layout apply the same argument with the second (K) to the new full tag, at each fixed entering history. Put $Z^o_0=\log\operatorname{avg}_zY_z$, $Z^o_1=\log\max_zY_z$ for each size with its own uniform displacement. Use the sum of bounds (21) with $Z_i,i$ replaced by $Z^o_a,a$ for $a=0,1$. The index $a$ is common to the whole list of groups. The uniform term factors over all groups, and the exceptional term multiplies maxima for **both** sizes with just one factor $2^{-d}$. This discount is additional to the stage-two discount because it bounds a new tag average, not a second type of the same tag.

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

**Mixed ordinary substitution.** In A when $i=1,D\ge.09$, put $a_s=1-s=D+\kappa+u_2$, $\omega_i=a_s-\omega_4$ (so $s+\omega_i=1-\omega_4$), $b_4=\rho$, $b_2=.876-D-\rho$. There are no controls, $J=0$. Let $J'_2,J'_4$ count surviving flags per $h$ on the $F_{s,2}$ pair-routed preferred sites and $F_{s,4}$ quartet-routed overflow spares respectively, and let $z,z_4$ be the flag densities on the mixed pair and quartet lists. The source retains at most $e(.124-u_3)x$ flags per $h$ up to mesh since the inherited outputs are certain. The pair and quartet lists satisfy $2eb_2z=J'_2+e(2b_2-\omega_i)x$ and $4eb_4z_4=J'_4+e(4b_4-\omega_4)x$ up to mesh. All required counts before taking windows are fixed by stage 2 via its fixed spare split at $d+k-F_{s,4}$, which requires zero extra width transfers.

For the pairs use the following excesses per group. Write $A_{oa}=Z^{o}_0(o,a)-(o+a)F$ for flags $o,a$. For independent density $z$ the average excess over $F$ per flag in the first type bound is
$$
 z(q_o+q'_o z),\qquad q_o=A_{10}+A_{01},\qquad q'_o=A_{11}-q_o .
$$
By §3.9, $0<q'_o<.027$, $q_o+.30q'_o<.1454$. Hence the excess is at most $.1454z+.027(z-.30)_+$, by splitting at $.30$ and using $z\le1$. The second type bound has excess $z(U_3+c-2F)\le .528z$ before its discount. For the quartets let $A(W)=Z^o_0(W)-|W|F$ on flag mask $W$. Form
$$
 d_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}A(W),\qquad t=0,1,2,3 .
$$
For independent density $z_4\in[0,1]$ the first term's mean excess per quartet is $z_4\mathbb E d_t$, $t\sim\operatorname{Bin}(3,z_4)$. Record the first entry, repeatedly replacing neighbors $u,v$ by $.70u+.30v$ and recording the new first entry. Below $.30$, $\mathbb E d_t\le R_*$ by the argument below for stage two at cutoff $.30$; above $.30$, $\mathbb E d_t\le R_*+.017(z_4-.30)$ since $|\partial_{z_4}\mathbb E d_t|<.017$, and multiplying by $z_4\le1$ bounds this excess for all $z_4\in[0,1]$ by
$$
 R_*z_4+.017(z_4-.30)_+,\qquad R_*=\begin{cases}.0712&m=0,\\ .0762&m>0.\end{cases}
$$
Indeed §3.9 bounds the recorded entries by $R_*$ and the derivative of $\mathbb E d_t$ in magnitude by $.017$. The second term's mean excess is $z_4(U_3+3c-4F)\le1.055z_4$ since all flagged partners can survive at displacement zero.

Apply the permutation bounds to both lists. For the first type term take **four** branches because $z$ and $z_4$ may independently cross $.30$. Use $(p_2,p_4)=(0,0),(1,1),(1,0),(0,1)$ at $j=0,1,3,4$ respectively and put
$$
 Q_j=.1454+.027p_2,\qquad R_j=R_*+.017p_4,\qquad
 \delta_j=.0081p_2 b_2+.0051p_4 b_4.
$$
For the second type term use $j=2$ only, with $Q_2=.528$, $R_2=1.055$, $\delta_2=D$ (reduce $\delta_2$ by $.001$ in the cap trial for the density allowance below). Since $Q_j/2>R_j/4>0$ in all five branches (for $j=2$, $.264>.26375$) and $F+.528/2<1$, in all five cases take
$$
 H_j=\Delta(.124-u_3)+(b_2-\omega_i/2)Q_j+(b_4-\omega_4/4)R_j,\quad
 \sigma_j=F+eH_j/n,\qquad P_A=\Phi_l(F+Q_j/2),\quad P_M=\Phi_l(F+R_j/4),
$$
satisfying $C_2\ge P_A\ge P_M\ge P_F$. Indeed the two excesses, before discounts, contribute $eb_2Q_jz+eb_4R_jz_4=Q_jJ'_2/2+R_jJ'_4/4+e((b_2-\omega_i/2)Q_j+(b_4-\omega_4/4)R_j)x$. Thus aside from tags, widths and $pe$, sum the exponentials with rates $FW+Q_jJ'_2/2+R_jJ'_4/4+e(H_jx-\delta_j)$. For controlled pairs abbreviate $\delta_j=.101bj\xi$, and in H use $\delta_0=0$.

**Stage-two quartets.** Per status and term of (21) form
$$
 c_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}Z_i(W),\quad 0\le t<4 .
$$
Record the first entry and replace adjacent $u,v$ by $.46u+.54v$ until empty. Use the largest recorded value as $K_i,V_i,O_i$ for K,U,O respectively. Standardization permutes masks and displacements, preserving controlled low-bit pairs.

At independent density $\beta$ the mean is $\beta\mathbb E c_t$, $t\sim\operatorname{Bin}(3,\beta)$ by expansion. For $\beta\le.54$ keep trials independently with probability $\beta/.54$, then succeed with probability $.54$. Each kept count gives its recorded entry. Differentiation bounds the derivative of $\mathbb E c_t$ in magnitude by $3\max|c_{t+1}-c_t|<.15$ throughout by §3.9. Allow $.61652\cdot.15e(\beta-.54)_+$ since $\kappa\le.61652$. The permutation transfers these estimates up to mesh.

Write $x_-=\min(x_1,x_2)$ and $x_+=\max(x_1,x_2)$. For U fraction $a$ among controls (18) gives $e\kappa_C a\le2e\kappa_C x_-+1/Q_0$, also at limiting ties. Charge at $2x_-$ by $V_i\ge K_i$ without dividing the error. Put
$$
 A_{a,j}=\frac{n\Phi_l(\sigma_j)+e[\kappa_C((1-a)K_i+aV_i)+(\kappa-\kappa_C)O_i]}N. \tag{22}
$$
Pool cost with branch subtraction is $N\beta A_{2x_-,j}-ieD-e\delta_j$ plus the stated errors. In H set $A_a=P_F$.

**Density and branch.** Add $e\lambda$ times (19) slack. Bound $\beta A_{a,j}-(1+\lambda)I_0(\beta)$ by $\Phi_\lambda(A_{a,j})$. In A except for $j=2$ at the cap, $A_{a,j}/(1+\lambda)<.226$ by corners: for $j\ne2$ even $A_{a,j}<.226$, and for $j=2$ outside the cap $A_{a,2}<.25$ and $\lambda>.32$. Thus the optimizer is below $.53915$. For $\beta>.54$ the unused rate by $I_0''\ge4/\ln2$ is at least $2N(\beta-.53915)^2/\ln2$. This pays the density error since $N>10e$ and $(\beta-.53915)^2\ge.0034(\beta-.54)$.

For $j=2$ at the cap, $A_{a,2}<.25$ gives optimizer below $.544$ since $(.544/.456)^4>2$. Split $(\beta-.54)_+\le .005+(\beta-.545)_+$. The constant costs at most $.005\cdot.61652\cdot.15e<.001e$, included in $\delta_2$. The rest is covered as above using $(\beta-.544)^2\ge .004(\beta-.545)$ for $\beta>.545$.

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

At corners raise $T(v)$ to $x_1\min(v,.5)+x_2(v-.5)_+$, by ordering, and raise $x_-$ to $x_1$ in the chord. Use $c_*$ equal to $c'$ at $.0751$ and least allowed $u_3$ since $A_a$ decreases in $u_3$. In H use zero. By corners $0\le s\le s+\omega_i\le1$ in A ($s+\omega_i\ge.366$ for controlled pairs and $s+\omega_i=1-\omega_4\in[.688,1]$ for mixed ordinary groups). With $\theta=\min(1,2s)$, $\theta'=\min(1,2s+2\omega_i)$ (use $\omega_i=0$ in H), put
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

**Meshes.** In $1/Q_0$ units use $1100+53$ for (20), 100 for prefixes, $386\cdot100$ for first permutation counts and 10000 for stage-3 windows and permutation. The latter covers $2\cdot4+8\cdot16=136$ mixed mask errors of five at log prices below eight (only $4\cdot4$ for controlled pairs), and window errors below ten with coefficients below three. The two predicted fractions can equivalently be clipped to $[0,1]$ before applying the excess inequality, moving the corresponding counts by at most their window errors. Width slopes before the chord are below $4e$ by nested premiums, $2x_t\le1$, $|\partial_{u_3}H_j|\le1$ and explicit charges. Add $4(1100+53)$ for cap substitutions. All fit $2^{25}/Q_0$.

Near the cap use its endpoint at $\lambda=0$ with its $p$ throughout. In A $\omega$ is constant there. Both partials of $z\Phi_l(F+w/z)$ have magnitude at most one for $z=n,w=eH_j$ by $0\le F+w/z<1$. On $[.15756,.19]$ the slopes of $\kappa,\rho,\omega_4$ are $36634/32440<r=1.2$, $-53000/32440$ of magnitude below $1.7$, and $27950/32440$ of magnitude below $r_4=0.9$. The total absolute $D$ slope is at most
$$
 [4r+1.4(1+r)+1.6(1+2r)+(1+r+r_4)+2+1+.5(1+r+r_4)+.27r_4+1.7\cdot1.06]e<25e:
$$
respectively the singleton mass, controlled and ordinary stage-two groups, nested prefixes ($|s'|\le1+r$, $|(s+\omega_i)'|\le r_4$), the two discounts together, and change of $H_j$ (last four terms, including $|\omega_i'|Q_j/2+\omega_4'R_j/4\le.5(1+r+r_4)+.27r_4$). Indeed $2T$ is 1-Lipschitz and the nonnegative nested premiums sum to at most one. In the mixed formula write $b_2 Q_j+b_4R_j=(.876-D)Q_j+\rho(R_j-Q_j)$; $Q_j<1$, $|R_j-Q_j|<1.06$ and $|\delta_j'|\le1$. In H only the preferred premium varies, slope at most $e$. With $e2^{-41}$ for (19) this fits $e2^{-35}$.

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

Trials 0–5 take successive closed intervals of (4); trial 6 prices the A cap. Use 7 on $[0,.5]$ in H and 8 at its cap. Within $2^{-41}$ of either cap use its cap trial with the endpoint allowance of §3.7. Each trial fixes its multiplier before taking corners. In trials 0–5 use $(\beta_2,\beta_3,\xi)=(.181798,.074877,.288)$; in trial 6 use $(.199484,.075506,.297)$. The column $d$ selects one of two families (not an axis length). Use the cap parameters throughout the cap neighborhood.

~~~
trial d lambda
0 0 0.8908613
1 0 0.4879000
2 0 0.4445003
3 0 0.3662262
4 0 0.3477360
5 0 0.3226622
6 1 0.0000000
7 1 0.1058000
8 1 0.0000000
~~~

**Interpolated prices.** In A use key $dLM$ with $L=\mathbf1_{l>0}$ and $M=\mathbf1_{m>0}$, distinct from the left endpoint label below. In H use key 111 for the line only (not for the multipliers). Use the listed intercept $C_*$ and shift $\delta$, both in $10^{-8}$ units, and take $\mathcal D=\mathcal D^{(2d)}+\delta-\delta_{d00}$ entrywise. In particular the two end keys $d00,d11$ are exactly the lines numbered $2d,2d+1$ in (8) and §4.4.

~~~
dLM intercept shift
000 8685845 1001000
001 8626963 1974506
010 8613981 2189140
011 8556245 3143700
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
000 100000 58496 58496 14499 1555 33128 9840 109090 2599 1839
001 100000 58496 57924 14490 1529 32768 9736 107026 2563 1862
010 100000 57228 58496 14499 1555 32656 9840 109090 2599 1839
011 100000 57228 57924 14490 1529 32305 9736 107026 2563 1862
100 100000 58496 58496 14522 1609 33160 9857 109090 2599 1839
101 100000 58496 57920 14513 1582 32797 9752 107010 2563 1862
110 100000 57125 58496 14522 1609 32649 9857 109090 2599 1839
111 100000 57125 57920 14513 1582 32296 9752 107010 2563 1862
~~~
For ordinary pairs, in order $m=0,.074877,.075506$, these are floors in units $10^{-8}$ from the two factors in §3.6. Also $F+.528/2<1$, giving mixed continuation floors (units $10^{-5}$, $C_2>P_{A,j}>P_{M,j}>P_F$):
~~~
dLM C2 PA0 PA1 PA2 PM0 PM1 PM2 PF
000 58496 21076 21844 32250 17984 18221 32235 16992
001 58496 20961 21729 32129 17940 18178 32114 16879
010 57228 20870 21624 31801 17831 18064 31786 16855
011 57228 20757 21511 31682 17788 18022 31667 16744
100 58496 21076 21844 32250 17984 18221 32235 16992
101 58496 20960 21728 32128 17939 18177 32113 16879
110 57125 20853 21606 31764 17818 18052 31749 16843
111 57125 20740 21492 31645 17775 18008 31630 16732
~~~
~~~
q_o slope at30 peak
13750352 2599520 14530208 52606881
13751971 2563594 14521050 52440769
13751979 2563312 14520973 52439459
~~~
Here at30 means $q_o+.30q'_o$ and peak means $U_3+c-2F$.

For ordinary quartets at stage three use the same $m$ order and scale. The next columns after the four $d_t$ are $3\max|d_{t+1}-d_t|$, the largest recorded entry at cutoff $.30$ and $U_3+3c-4F$.
~~~
d0 d1 d2 d3 derivative record peak4
7038932 7038932 7313470 7860983 1642539 7113015 105213762
7541591 7541591 7812125 8351675 1618651 7614594 105452930
7545520 7545520 7816022 8355510 1618463 7618515 105454790
~~~

For controlled pairs the intercepts are $Q-\xi q'$ and $R/\xi-\xi d_0'$, both positive. In particular $Q+.101<1$ and $F+(Q+.101)/2\le U_3+R\le1$, so the prefix prices are ordered. The next line gives floors in units $10^{-9}$ of the extreme $t_u$, maxima of $A_{1,j}$ for $j$ in $\{0\},\{1,3,4\},\{2\}$ respectively and of $\sigma_j$ over all branches, optimizer at $.226$ and zero multiplier, maximum quartet (U), maximum derivative bound, maximum amp and pair (U), and extreme A powers. The four subsequent lines give floors of $\Phi_\lambda(P_F)+2^{-25}$ in trials 0–6 in order $LM=00,01,10,11$, all below the corresponding intercept even with one unit added.
~~~
lo hi A0 A1 A2 sigma opt pref der amp pref3 pmin pmax
473661208 917679452 221007987 221308562 237796740 376222276 539082925 1052631578 121266234 98573880 1090909090 1000000000 1000000000
86285409 86643512 86693989 86793128 86818227 86853383 87462871
85705234 86058611 86108423 86206254 86231022 86265714 86862509
85577092 85929430 85979094 86076638 86101333 86135923 86676583
85005897 85353620 85402634 85498901 85523273 85557409 86086400
~~~

**Corner data.** In A a key gives trial number, endpoint (L, R or cap C), stage-three branch $j$, then position 0–2 in the list $(l,u_2)=(0,.077),(\beta_2,0),(\beta_2,.077)$. Use controlled pairs for $i=0$ or trials 0–1, mixed ordinary groups otherwise. For $j=0,1$ each line gives four pairs $(B_*,\Gamma)$ in order $(\mathbf1_{m>0},i)=00,01,10,11$. For $j=2,3,4$ (trials 2–6 only) take only $01,11$ in this order. Use
$$
 b_*=10^{-7}B_*-\delta,\qquad \gamma=10^{-7}\Gamma .
$$
Use the shift of the corresponding $dLM$ key. For H take the single pair at each endpoint with $l=m=u_2=u_3=i=j=0$.
~~~
key B0 G0 B1 G1 B2 G2 B3 G3
0L00 -20124759 2198041 -20124759 2198041 -20139862 2138447 -20139862 2138447
0L01 -20077339 3340797 -20077339 3340797 -20095945 3231537 -20095946 3231519
0L02 -20097121 3079930 -20097121 3079930 -20108737 3090594 -20108737 3090594
0L10 -20121709 2252650 -20121709 2252650 -20138125 2166668 -20138125 2166668
0L11 -20077035 3345971 -20077017 3346267 -20088612 3357819 -20088612 3357821
0L12 -20096064 3091658 -20096064 3091658 -20107177 3111301 -20107176 3111309
0R00 -20204145 1236634 -20094290 3061724 -20234360 745659 -20107603 3055323
0R01 -20184458 1860352 -20090974 3238408 -20197819 1838618 -20102924 3252936
0R02 -20241092 712216 -20116956 2988683 -20272557 79755 -20130066 2981831
0R10 -20209874 1039469 -20088767 3115769 -20242205 452047 -20102099 3109305
0R11 -20183156 1874196 -20086452 3291214 -20196461 1853875 -20099520 3285895
0R12 -20238897 728865 -20111551 3042433 -20270004 112538 -20124647 3036128
1L00 -23838886 1589524 -23823308 1360334 -23845082 1712961 -23837509 1335356
1L01 -23803228 2330195 -23811751 1715657 -23816248 2326507 -23825472 1698043
1L02 -23839032 1924685 -23849139 1219534 -23852853 1905881 -23862811 1199491
1L10 -23835409 1630157 -23821373 1358885 -23841672 1751482 -23835603 1333329
1L11 -23801973 2341880 -23810824 1710592 -23814773 2341800 -23824580 1692281
1L12 -23838307 1915216 -23847790 1206892 -23852099 1896841 -23861498 1185989
1R00 -23873010 1146657 -23846959 1230308 -23886977 1123001 -23873531 942672
1R01 -23828108 2097733 -23789399 2380228 -23841247 2091762 -23802382 2379379
1R02 -23895597 1064742 -23837126 1770744 -23902066 1201926 -23844823 1863234
1R10 -23857018 1425656 -23822713 1641760 -23884374 1136456 -23854276 1283804
1R11 -23838999 1889822 -23777615 2533497 -23853074 1866109 -23790862 2529108
1R12 -23886247 1209002 -23836887 1722150 -23895371 1280047 -23840844 1882208
2L00 -24275261 777057 -24290385 303057 -24287970 778568 -24300140 368109
2L01 -24235450 1681106 -24281671 624423 -24251575 1620097 -24291567 677994
2L02 -24288510 883475 -24313276 171736 -24295323 1005718 -24322910 237099
2L10 -24256606 1125567 -24178310 2453154 -24284361 814808 -24191057 2454482
2L11 -24248691 1417301 -24166713 2676282 -24262121 1402867 -24179220 2678376
2L12 -24286003 896096 -24201134 2395234 -24297288 924060 -24213724 2395630
2L20 -24142155 2573210 -24154772 2578822
2L21 -24144467 2687005 -24157052 2689892
2L22 -24165077 2514376 -24177707 2516490
2L30 -24178310 2453154 -24191057 2454482
2L31 -24166713 2676282 -24179220 2678376
2L32 -24201134 2395234 -24213724 2395630
2L40 -24290385 303057 -24300140 368109
2L41 -24281671 624423 -24291567 677994
2L42 -24313276 171736 -24322910 237099
2R00 -24277109 987837 -24303118 498669 -24291289 962564 -24333349 15373
2R01 -24260765 1407029 -24284768 949654 -24274345 1390601 -24296325 964734
2R02 -24322113 361840 -24317816 583651 -24339705 229416 -24330656 567452
2R10 -24283513 776393 -24301834 444040 -24297754 745331 -24314290 441346
2R11 -24267996 1233550 -24290113 758171 -24281879 1209596 -24302375 756483
2R12 -24298424 840596 -24323610 350948 -24310008 863242 -24335730 351297
2R20 -24170428 2336228 -24183243 2338088
2R21 -24172433 2452226 -24184985 2454856
2R22 -24192627 2280003 -24205277 2280992
2R30 -24301834 444067 -24314290 441372
2R31 -24290113 758195 -24302375 756507
2R32 -24323610 350975 -24335730 351324
2R40 -24303118 498643 -24333349 15343
2R41 -24284768 949631 -24296325 964712
2R42 -24317816 583626 -24330656 567427
3L00 -24954101 1209241 -24929045 1673956 -24963389 1278152 -24955428 1424844
3L01 -24937672 1348451 -24904465 1852460 -24950977 1370895 -24919527 1812511
3L02 -24995246 755996 -24952300 1592672 -25007446 766248 -24966396 1563703
3L10 -24954165 1160458 -24902710 2058914 -24963210 1234330 -24925542 1892342
3L11 -24928395 1403296 -24894662 1894780 -24941233 1436272 -24908269 1886167
3L12 -24987062 872254 -24927750 1957169 -25000317 861468 -24942236 1925405
3L20 -24797859 2061854 -24835334 1578302
3L21 -24768608 2373335 -24786988 2284678
3L22 -24859706 1391433 -24887257 1053488
3L30 -24902710 2058933 -24925542 1892361
3L31 -24894662 1894852 -24908269 1886239
3L32 -24927750 1957188 -24942236 1925423
3L40 -24929045 1673936 -24955428 1424823
3L41 -24904462 1852452 -24919527 1812437
3L42 -24952300 1592652 -24966396 1563683
3R00 -24968613 1138060 -25026134 81208 -24981425 1145152 -25049013 -220630
3R01 -24969535 1225385 -24943237 1812221 -24983878 1196671 -24964440 1659688
3R02 -25008304 699568 -25037948 237253 -25026856 574032 -25058923 -433
3R10 -24978980 874551 -24991877 808568 -24987769 958060 -25024586 338390
3R11 -24976623 1046823 -24926935 2028022 -24990283 1029303 -24945713 1924454
3R12 -25000085 804557 -25016415 662916 -25009867 865258 -25037293 460805
3R20 -24913461 807669 -24932412 662685
3R21 -24892157 968906 -24915081 709605
3R22 -24946810 657104 -24962185 599696
3R30 -24991877 808609 -25024586 338438
3R31 -24926935 2028060 -24945713 1924485
3R32 -25016415 662958 -25037293 460850
3R40 -25026134 81156 -25049013 -220688
3R41 -24943237 1812190 -24964440 1659656
3R42 -25037948 237205 -25058923 -485
4L00 -25114705 1424184 -25144503 1053377 -25124003 1490903 -25171517 750646
4L01 -25103855 1123778 -25092078 1949377 -25115846 1184552 -25103296 1983502
4L02 -25179652 508834 -25175771 776589 -25192776 499959 -25185953 823012
4L10 -25112609 1240471 -25115529 1526588 -25121554 1379330 -25146990 1174562
4L11 -25091248 1196558 -25078749 1955425 -25103718 1245429 -25088595 2023538
4L12 -25165339 567288 -25152135 1182033 -25178389 612464 -25160373 1263605
4L20 -24968161 2019015 -25003264 1591900
4L21 -24946194 2157856 -24958399 2183693
4L22 -25015753 1634184 -25058357 964861
4L30 -25115529 1526623 -25146990 1174600
4L31 -25078749 1955593 -25088595 2023702
4L32 -25152135 1182070 -25160373 1263641
4L40 -25144503 1053338 -25171517 750604
4L41 -25092078 1949211 -25103226 1985038
4L42 -25175771 776548 -25185953 822972
4R00 -25164353 668448 -25219844 -151753 -25177019 679408 -25236378 -281743
4R01 -25149137 886492 -25136836 1628103 -25162763 911504 -25157190 1484397
4R02 -25207802 47809 -25233183 -44555 -25222792 -13054 -25248982 -153778
4R10 -25150572 848470 -25199250 306736 -25159214 935112 -25227630 -120767
4R11 -25131513 1044841 -25131791 1668102 -25143975 1098440 -25144491 1662238
4R12 -25188112 424320 -25213723 376342 -25187255 716810 -25225839 375529
4R20 -25073408 744428 -25095784 502345
4R21 -25054278 804967 -25074921 601458
4R22 -25116376 275739 -25130455 251012
4R30 -25199250 318260 -25227630 -107325
4R31 -25132541 1662980 -25144711 1666382
4R32 -25213723 387483 -25225839 386728
4R40 -25219844 -165324 -25236378 -296110
4R41 -25136836 1620054 -25157190 1476037
4R42 -25233183 -57462 -25248982 -167307
5L00 -25334259 969176 -25380745 1150943 -25347396 1041909 -25416124 683484
5L01 -25288641 1116934 -25351066 1608293 -25307909 1006121 -25369586 1432485
5L02 -25370602 610252 -25408098 957900 -25383667 685284 -25406026 1238618
5L10 -25297870 1227742 -25364285 1395939 -25310769 1304523 -25391717 1116789
5L11 -25272924 1198421 -25338653 1661269 -25285130 1259303 -25350462 1667741
5L12 -25360192 221683 -25389381 1259363 -25363982 556983 -25394350 1395883
5L20 -25177054 1681623 -25201097 1468948
5L21 -25137924 2119246 -25168595 1787426
5L22 -25204195 1686064 -25242479 1145072
5L30 -25364285 1404504 -25391717 1126015
5L31 -25341153 1641173 -25355462 1581580
5L32 -25389381 1268110 -25395100 1390674
5L40 -25380745 1141818 -25416124 673058
5L41 -25348566 1628586 -25369586 1383684
5L42 -25408098 948413 -25406026 1229781
5R00 -25404214 581442 -25475213 -460266 -25416768 596198 -25485428 -402433
5R01 -25362735 760174 -25399897 1247780 -25376969 788201 -25412002 1250801
5R02 -25451883 -176691 -25490831 -434961 -25468654 -294100 -25503804 -469840
5R10 -25395444 -65549 -25453685 49911 -25408056 86821 -25476458 -241675
5R11 -25332032 948674 -25413381 924107 -25360964 577210 -25431620 798071
5R12 -25410146 428449 -25489403 -502528 -25431227 155367 -25495571 -323708
5R20 -25272829 1084362 -25285122 1118626
5R21 -25262277 879185 -25278286 810394
5R22 -25328987 260564 -25344266 199880
5R30 -25453685 63531 -25476458 -226424
5R31 -25413381 934541 -25431620 808924
5R32 -25489403 -485826 -25495571 -308098
5R40 -25475213 -476902 -25485428 -418782
5R41 -25399244 1250455 -25411116 1257890
5R42 -25490831 -451278 -25503804 -486519
6C00 -28657883 484983 -28782021 -524432 -28677121 366306 -28799917 -661414
6C01 -28553593 1588581 -28676793 1324011 -28599571 1137419 -28689271 1328619
6C02 -28685323 734750 -28784097 -160663 -28708861 350571 -28795621 -143210
6C10 -28592815 1103965 -28743512 208866 -28618597 719105 -28757682 181200
6C11 -28515339 1714466 -28670174 1373276 -28559490 1384862 -28684365 1354379
6C12 -28639912 512323 -28753817 358631 -28659351 469398 -28766986 347074
6C20 -28449353 1558863 -28499045 1151111
6C21 -28428701 1830454 -28396981 2357872
6C22 -28511099 1154074 -28531427 1100879
6C30 -28743512 218641 -28757682 191125
6C31 -28671474 1362450 -28694365 1220492
6C32 -28753817 367791 -28766986 356317
6C40 -28782021 -537424 -28799917 -675360
6C41 -28675643 1332857 -28688199 1336418
6C42 -28784097 -171686 -28795621 -154228
7L -25916247 295853
7R -26156480 -1693318
8C -26780947 -8557
~~~

**Reproduction of (26).** For an A key use $e=.0751$ and the indicated knot. Loop over the three lines and all their pairs. For $m=0$ use $u_3=.124$; for $m>0$ check both $0,.124$. In H check both $.0751,.195$ for each $D$ endpoint. For each such column:

1. Use (22) for $a=0,1$, first with the least allowed $u_3$ for $c_*$ (zero chord in H), then the current $u_3$ for $L$ and for the maxima above. In each case use the indicated branch throughout including the subtraction $\delta_j$ in (26).
2. Compute $s,\theta$ and both $v_{0,t}$, $v_{1,t}=P_F$. For each symbol compute $V_{uPW}$ at the four binary pairs, then both $T_{uP}$, $t_u,Z_u,C_u$ and subtract $L$.
3. For each trial, endpoint and branch group (combine H endpoints within trial) take the minimum separately for each symbol. Below are floors at scale $10^8$: for printed integer $q$ the scaled minimum is in $[q,q+1]$. Use the minimum of lower ends and minimum of upper ends to check these enclosures.

~~~
group columns u0 u1 u2 u3
0L0 18 142227 4643022 793578 142228
0L1 18 146825 4652778 816409 146828
0R0 18 414541 4895366 34036 34037
0R1 18 468000 4936638 119025 119026
1L0 18 153898 1470139 232140 153899
1L1 18 168231 1482945 311898 168232
1R0 18 25254 1140966 31904 25255
1R1 18 55337 1153460 129752 55337
2L0 18 19194 948888 123186 19196
2L1 18 52025 948964 239386 52025
2L2 9 1506810 2008933 2038364 1506830
2L3 9 926918 1833436 813297 813299
2L4 9 964160 1762963 1006594 964161
2R0 18 7236 1151956 3025 3025
2R1 18 79794 1157206 98247 79795
2R2 9 273873 1019336 671819 273884
2R3 9 215800 1296760 98253 98254
2R4 9 137439 1232990 8981 8981
3L0 18 7223 8057 47801 7225
3L1 18 28942 28942 67746 48540
3L2 9 12520 12520 591398 2658978
3L3 9 86631 162709 65816 65816
3L4 9 80280 160805 49758 49758
3R0 18 15388 159639 21425 15390
3R1 18 70119 147453 109750 70120
3R2 9 101024 101024 752300 1690494
3R3 9 176120 407923 105826 105828
3R4 9 92171 379250 25222 25222
4L0 18 18697 18697 41777 40783
4L1 18 45619 45619 67034 67035
4L2 9 52308 52308 508672 2900492
4L3 9 180552 167809 63214 63215
4L4 9 149120 113069 45604 45605
4R0 18 16138 60080 13368 13369
4R1 18 92099 94143 95910 92099
4R2 9 608298 608298 1163539 2734221
4R3 9 357189 561428 72806 72806
4R4 9 314749 569178 33991 33992
5L0 18 20732 13994 10786 10787
5L1 18 52233 52233 81174 81174
5L2 9 571324 571324 928613 4739421
5L3 9 408006 267549 60439 60454
5L4 9 408332 268511 34892 34892
5R0 18 123747 38100 9667 9667
5R1 18 156653 147952 115489 115489
5R2 9 5428976 5428976 5759962 8065374
5R3 9 564147 686519 95535 95537
5R4 9 518542 657333 38192 38192
6C0 18 18446 37747 18446 18446
6C1 18 45040 68530 45040 45042
6C2 9 4389434 4389434 4389434 10284662
6C3 9 25335 542305 25335 25336
6C4 9 40012 465186 40012 40013
7 4 75838 307352 75838 75841
8C 2 2703390 2703390 2703390 8857457
~~~
These are $26\cdot18+27\cdot9+4+2=717$ columns and 2868 comparisons. Every margin is above $.00002>2^{-35}+10^{-10}$. Every individual column enclosure (`717` rows, `2,868` comparisons) and binding corner trace is listed in `certificate.md` §§1–3. This proves (8), including mesh and window errors.
