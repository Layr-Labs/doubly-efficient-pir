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

**Zero arguments.** At fixed inherited and source inputs and chain trial, all group pivot inputs $u_i$ remain independent fair bits under the full-tag average. Indeed they enter charges only through the bank arguments: neither selection nor discrepancy legality elsewhere depends on them, and the free trials have already been averaged. For a zero bank argument, each flagged origin is forced to test zero. Relative to the fair average its charged factor increases by at most $2\Phi'_l(g)\le4/3$ at $g=1,F$, by (R), including both guesses when selected. A nonzero argument gives the fair average exactly. If the number of stage-two ordinary quartets is $b_o>0$, (4) gives $k_C\ge .117\ell-1$, $b_o\le .499\ell+1$ (the difference is largest at the last knot). With $b_1=\lceil b_o/2\rceil$, $b_2=b_o-b_1$, the conditional ratio after averaging over group inputs is at most
$$
 1+2^{-k_C}(4/3)^{b_1}+2^{-k_C-b_1}(4/3)^{b_1+b_2}=O(1).
$$
Indeed prefix vanishing is nested, and $b_1\log(4/3)\le .2505\ell\cdot .416+O(1)<.117\ell$ eventually while $b_2\le b_1$. With no O quartet nothing is lost. This bound is uniform even on the released types: it needs no saving from $v_I$ or $Z$. Thus after a bounded factor we may use the fair charges throughout.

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
Section 3.9 bounds this by $1.054$ for quartets, $1.1$ for pairs. Reversal puts noncontrols first, offsetting all control losses since $.075c>.4275\log(1.054)$ and $.124c>.438\log(1.1)$. The forced one costs at most twice its fair average by positivity. Summing prefixes costs at most $2(\ell+1)$.

For each quartet put $Z_0=\log\operatorname{avg}_zY_z$, $Z_1=\log\max_zY_z$ on two bits for K,U and three for O. The product is constant per unrefined type. Keep the release index $i$ fixed. For $i=0$, (K) bounds the mass of each such type by $S(h)$ times its uniform displacement probability. Enlarge to all displacements for the product average with these same prices. For $i=1$ the mass is at most $S(h)2^{-d}$ per type, so use the product of maxima. Thus for the restricted uniform-tag sum (not normalized conditionally) the bound in bits is
$$
 S(h)\operatorname{poly}(h)2^{\sum Z_i-id}. \tag{21}
$$
There are polynomially many types for fixed patterns. Sum both contributions after applying the corresponding continuation bounds. All test prices and class rules used in this enlargement are defined at the chosen $i$, including off its actual support.

In the mixed ordinary layout apply the same argument with the second (K) to the new full tag, at each fixed entering history. Put $Z^o_0=\log\operatorname{avg}_zY_z$, $Z^o_1=\log\max_zY_z$ for each size with its own uniform displacement. Use the sum of bounds (21) with $Z_i,i$ replaced by $Z^o_a,a$ for $a=0,1$. The index $a$ is common to the whole list of groups. The uniform term factors over all groups, and the exceptional term multiplies maxima for **both** sizes with just one factor $2^{-d}$. This second factor is available because it bounds a new tag average, not a second type of the same tag. When the two stages are combined in (25), however, we retain only **one** of the two available exceptional discounts and conservatively discard the other by replacing its factor $S(h)2^{-d}$ by the larger $S(h)$. Consequently (25) has only its displayed single $-iD$ term; no product $2^{-2d}$ and no per-pool discount is used.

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

**Mixed ordinary substitution.** In A when $i=1,D\ge.09$, put $b_4=\rho$, $b_2=.876-D-\rho$ and
$$\omega_i=D+\kappa+u_2-\omega_4,\qquad a_s=\omega_i,$$
so $s+\omega_i=1-\omega_4$. There are no controls. Split $J'$ into $J'_2,J'_4$ on the fixed pair-bound and quartet-bound spare segments. The two actual mixed-list densities obey
$$2eb_2z=J'_2+e(2b_2-\omega_i)x,\qquad 4eb_4z_4=J'_4+e(4b_4-\omega_4)x,$$
up to the established mesh. The source still contributes at most $e(.124-u_3)x$. Apply the pair excess at $z$ and the quartet excess at $z_4$; they need not be equal. The quartet deduction uses exactly one spare split and adds no stage-two width transfers. The joint type bound continues to apply the inherited-axis discount only once.

For the pairs use the following excesses per group. Write $A_{oa}=Z^{o}_0(o,a)-(o+a)F$ for flags $o,a$. For independent density $z$ the average excess over $F$ per flag in the first type bound is
$$
 z(q_o+q'_o z),\qquad q_o=A_{10}+A_{01},\qquad q'_o=A_{11}-q_o .
$$
By §3.9, $0<q'_o<.027$, $q_o+.30q'_o<.1454$. Hence the excess is at most $.1454z+.027(z-.30)_+$, by splitting at $.30$ and using $z\le1$. The second type bound has excess $z(U_3+c-2F)\le .528z$ before its discount. For the quartets let $A(W)=Z^o_0(W)-|W|F$ on flag mask $W$. Form
$$
 d_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}A(W),\qquad t=0,1,2,3 .
$$
For independent quartet density $z_4$ the first term's mean excess per quartet is $z_4\mathbb E d_t$, $t\sim\operatorname{Bin}(3,z_4)$. Record the first entry, repeatedly replacing neighbors $u,v$ by $.70u+.30v$ and recording the new first entry. The argument below for stage two, now with cutoff $.30$, bounds this excess by
$$
 R_*z_4+.017(z_4-.30)_+,\qquad R_*=\begin{cases}.0712&m=0,\\ .0762&m>0.\end{cases}
$$
Indeed §3.9 bounds the recorded entries by $R_*$ and the derivative of $\mathbb E d_t$ in magnitude by $.017$. The second term's mean excess is $z_4(U_3+3c-4F)\le1.055z_4$ since all flagged partners can survive at displacement zero.

Apply the permutation bounds to both lists. For the first type term take **four** branches because $z$ and $z_4$ may differ. Use $(p_2,p_4)=(0,0),(1,1),(1,0),(0,1)$ at $j=0,1,3,4$ respectively and put
$$
 Q_j=.1454+.027p_2,\qquad R_j=R_*+.017p_4,\qquad
 \delta_j=.0081p_2 b_2+.0051p_4 b_4.
$$
For the second type term use $j=2$ only, with $Q_2=.528$, $R_2=1.055$, $\delta_2=D$ (reduce $\delta_2$ by $.001$ in the cap trial for the density allowance below). In all five cases take
$$
 H_j=\Delta(.124-u_3)+(b_2-\omega_i/2)Q_j+(b_4-\omega_4/4)R_j,\quad
 \sigma_j=F+eH_j/n,\qquad P_A=\Phi_l(F+Q_j/2),\quad P_M=\Phi_l(F+R_j/4).
Here $Q_2/2=.264>.26375=R_2/4$, and on every other branch $Q_j/2>R_j/4>0$,
so $C_2\ge P_A\ge P_M\ge P_F$. The four-branch estimate also covers $z\ne z_4$.
$$
Indeed the two excesses, before discounts, contribute $eb_2Q_jz+eb_4R_jz_4$. Substituting the two displayed density identities gives exactly
$$Q_jJ'_2/2+R_jJ'_4/4+e[(b_2-\omega_i/2)Q_j+(b_4-\omega_4/4)R_j]x.$$
Since $J'=J'_2+J'_4$ and $Q_j/2\ge R_j/4$ on all five branches, the preferred part is at most $Q_jJ'_2/2+Q_jJ'_4/2=Q_jJ'/2$. Adding the source charge gives $H_jx$. Thus aside from tags, widths and $pe$, sum the exponentials with rates $FW+Q_jJ'/2+e(H_jx-\delta_j)$. This uses the same allocation to stage-two tests as above, with only the leftover price on preferred sites not retained. For controlled pairs abbreviate $\delta_j=.101bj\xi$, and in H use $\delta_0=0$.

**Stage-two quartets.** Per status and term of (21) form
$$
 c_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}Z_i(W),\quad 0\le t<4 .
$$
Record the first entry and replace adjacent $u,v$ by $.46u+.54v$ until empty. Use the largest recorded value as $K_i,V_i,O_i$ for K,U,O respectively. Standardization permutes masks and displacements, preserving controlled low-bit pairs.

At independent density $\beta$ the mean is $\beta\mathbb E c_t$, $t\sim\operatorname{Bin}(3,\beta)$ by expansion. For $\beta\le.54$ keep trials independently with probability $\beta/.54$, then succeed with probability $.54$. Each kept count gives its recorded entry. Differentiation bounds the derivative of $\mathbb E c_t$ in magnitude by $3\max|c_{t+1}-c_t|<.15$ throughout by §3.9. Allow $.616\cdot.15e(\beta-.54)_+$ since $\kappa\le.616$. The permutation transfers these estimates up to mesh.

Write $x_-=\min(x_1,x_2)$ and $x_+=\max(x_1,x_2)$. For U fraction $a$ among controls (18) gives $e\kappa_C a\le2e\kappa_C x_-+1/Q_0$, also at limiting ties. Charge at $2x_-$ by $V_i\ge K_i$ without dividing the error. Put
$$
 A_{a,j}=\frac{n\Phi_l(\sigma_j)+e[\kappa_C((1-a)K_i+aV_i)+(\kappa-\kappa_C)O_i]}N. \tag{22}
$$
Pool cost with branch subtraction is $N\beta A_{2x_-,j}-ieD-e\delta_j$ plus the stated errors. In H set $A_a=P_F$.

**Density and branch.** Add $e\lambda$ times (19) slack. Bound $\beta A_{a,j}-(1+\lambda)I_0(\beta)$ by $\Phi_\lambda(A_{a,j})$. In A except for $j=2$ at the cap, $A_{a,j}/(1+\lambda)<.226$ by corners: for $j\ne2$ even $A_{a,j}<.226$, and for $j=2$ outside the cap $A_{a,2}<.25$ and $\lambda>.32$. Thus the optimizer is below $.53915$. For $\beta>.54$ the unused rate by $I_0''\ge4/\ln2$ is at least $2N(\beta-.53915)^2/\ln2$. This pays the density error since $N>10e$ and $(\beta-.53915)^2\ge.0034(\beta-.54)$.

For $j=2$ at the cap, $A_{a,2}<.25$ gives optimizer below $.544$ since $(.544/.456)^4>2$. Split $(\beta-.54)_+\le .005+(\beta-.545)_+$. The constant costs at most $.005\cdot.616\cdot.15e<.001e$, included in $\delta_2$. The rest is covered as above using $(\beta-.544)^2\ge .004(\beta-.545)$ for $\beta>.545$.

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

**Corners.** Fix law, trial and multipliers. Use $e=0,.0751$ in A and $.0751,.195$ in H. In A take $(\lambda_t,u_t)$ among $(0,a_t),(\beta_t,0),(\beta_t,a_t)$. Split $D$ at every knot of (4) in A. Fix $\lambda$ over each piece. Use the layout of the piece's interior, taking both closed comparisons at the switch knot (including limits from below). For each choice of $l,m$ keep the same continuation price, intercept $C_*$ and price table $\mathcal D$ throughout that piece including both endpoints, as specified in §3.9.

On each such piece $\kappa,\rho,\omega_4,\kappa_C$ are independently affine by their tabulated interpolation; in particular there is **no** remaining pointwise minimum in the definition of $\kappa_C$. The expressions for $\omega$ and $C/\ell$ change only at $.068$, a listed knot, and the mixed-layout decision changes only at $.09$, also a listed knot. With $i,j,u_2$ fixed, the controlled-pool $F_s$, the mixed-pool $F_s,F_{s,2},F_{s,4}$, and all of $n,\kappa-\kappa_C,s,\omega_i,b_2,b_4$ are affine in $D$. Consequently $n,eH_j$ are separately affine in $e,u_3$ and jointly affine in $(D,u_2)$, including across the entire interval $[.068,.09]$. Thus $NA_{a,j}$ is convex in each block by perspective; the tabulated interpolated schedule itself, rather than an unproved interpolation of a minimum, enters this perspective. Check $A_1,\sigma_j$ upper bounds at corners by clearing $N,n$. At zero they tend to $P_F,F$.

The increasing perspective $N\Phi_\lambda(A_a)$ and fixed chord preserve convexity. Both variable $T$ terms are convex across $.5$ since $x_+\ge x_-$. Remaining terms minus the **single line** $C_*+e\mathbb E\mathcal D(A,U)$ are affine per block. We only pass to (8) after the comparison with that line, by (H) and the interpolation in §3.9. Thus corners suffice regardless of feasibility. At zero the rate is bounded by $\Phi_\lambda(P_F)+2^{-25}<C_*$ including the cap trial by §3.9.

At corners raise $T(v)$ to $x_1\min(v,.5)+x_2(v-.5)_+$, by ordering, and raise $x_-$ to $x_1$ in the chord. Use $c_*$ equal to $c'$ at $.0751$ and least allowed $u_3$ since $A_a$ decreases in $u_3$. In H use zero. By corners $0\le s+\omega_i\le1$ in A ($\ge.366$ for controlled pairs). With $\theta=\min(1,2s)$, $\theta'=\min(1,2s+2\omega_i)$ (use $\omega_i=0$ in H), put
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

Near the cap use its endpoint at $\lambda=0$ with its $p$ throughout. In A $\omega$ is constant there. Both partials of $z\Phi_l(F+w/z)$ have magnitude at most one for $z=n,w=eH_j$ by $0\le F+w/z<1$. The last slopes of $\kappa,\rho$ are $37500/32440<r=1.2$ and $-53000/32440$ of magnitude below $1.7$; the overflow slope has magnitude $27950/32440<.9$. The total absolute $D$ slope is at most
$$
 [4r+1.4(1+r)+1.6(1+2r)+2+r+2+1+.5(2+r)+1.7\cdot1.06]e<25e:
$$
respectively the singleton mass, controlled and ordinary stage-two groups, nested prefix, the two discounts together, and change of $H_j$ (last three terms). Indeed $s+\omega_i$ and $a_s$ have slope magnitude at most $2+r$, $2T$ is 1-Lipschitz and the nonnegative nested premiums sum to at most one. In the mixed formula write $b_2 Q_j+b_4R_j=(.876-D)Q_j+\rho(R_j-Q_j)$; $Q_j<1$, $|R_j-Q_j|<1.06$ and $|\delta_j'|\le1$. In H only the preferred premium varies, slope at most $e$. With $e2^{-41}$ for (19) this fits $e2^{-35}$.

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

Trials 0–5 take successive closed intervals of (4); trial 6 prices the A cap. Use 7 on $[0,.5]$ in H and 8 at its cap. Within $2^{-41}$ of either cap use its cap trial with the endpoint allowance of §3.7. Each trial fixes its multiplier before taking corners. In trials 0–5 use $(\beta_2,\beta_3,\xi)=(.181798,.074877,.288)$; in trial 6 use $(.208,.075506,.297)$. The column $d$ selects one of two families (not an axis length). Use the cap parameters throughout the cap neighborhood.

~~~
trial d lambda
0 0 0.8688613
1 0 0.4900000
2 0 0.4445003
3 0 0.3662262
4 0 0.3474360
5 0 0.3232622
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
110 32192 79657 95671 83367 128207 79091 153654 100331 11929
111 31988 79237 95235 82955 127646 78672 153041 100301 11840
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
110 100000 57076 58496 14522 1609 32631 9857 109090 2599 1839
111 100000 57076 57920 14513 1582 32278 9752 107010 2563 1862
~~~
For ordinary pairs, in order $m=0,.074877,.075506$, these are floors in units $10^{-8}$ from the two factors in §3.6. Also $F+.528/2<1$.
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
473661203 917292844 220494112 220723812 233198098 366061869 539082925 1052631578 121266234 98573880 1090909090 1000000000 1000000000
86300977 86641144 86693989 86793128 86818640 86852526 87462871
85720596 86056275 86108423 86206254 86231429 86264868 86862509
85592409 85927100 85979094 86076638 86101740 86135080 86648777
85021014 85351321 85402634 85498901 85523673 85556578 86058953
~~~

**Corner data.** In A a key gives trial number, endpoint (L, R or cap C), stage-three branch $j$, then position 0–2 in the list $(l,u_2)=(0,.075),(\beta_2,0),(\beta_2,.075)$. Use controlled pairs for $i=0$ or trials 0–1, mixed ordinary groups otherwise. For $j=0,1$ each line gives four pairs $(B_*,\Gamma)$ in order $(\mathbf1_{m>0},i)=00,01,10,11$. For $j=2,3,4$ (trials 2–6 only) take only $01,11$ in this order. Use
$$
 b_*=10^{-7}B_*-\delta,\qquad \gamma=10^{-7}\Gamma .
$$
Use the shift of the corresponding $dLM$ key. For H take the single pair at each endpoint with $l=m=u_2=u_3=i=j=0$.
~~~
key B0 G0 B1 G1 B2 G2 B3 G3
0L00 -20314259 2028326 -20324759 2251824 -20325862 2033816 -20325862 2034316
0L01 -20277339 3408253 -20277339 3408251 -20295945 3294552 -20295946 3294550
0L02 -20338350 1943079 -20338350 1942579 -20348504 1976444 -20348504 1976944
0L10 -20313209 2028706 -20321709 2300699 -20324625 2034244 -20324625 2034744
0L11 -20270685 3509900 -20270686 3509898 -20288419 3414126 -20288419 3414125
0L12 -20246064 3975708 -20246064 3975708 -20264058 3883848 -20264058 3883850
0R00 -20404145 1331348 -20406280 1380275 -20434360 877593 -20418991 1358122
0R01 -20384458 2023011 -20400974 1831640 -20397819 1996216 -20414221 1810146
0R02 -20441092 826327 -20430156 1300227 -20472557 224095 -20443266 1278665
0R10 -20409874 1139572 -20401719 1380070 -20442205 593045 -20401307 1357364
0R11 -20383156 2020699 -20399306 1831555 -20396461 1994480 -20412486 1810046
0R12 -20438897 841791 -20426387 1300082 -20470004 254140 -20438789 1278477
1L00 -23838886 1228543 -23823308 1336563 -23845082 1292955 -23837509 1314951
1L01 -23799804 1980346 -23811751 1783605 -23813748 1955158 -23825472 1762607
1L02 -23839032 1457060 -23849139 1257970 -23852853 1431592 -23862811 1236889
1L10 -23835409 1272719 -23821373 1336633 -23841672 1339034 -23835603 1315017
1L11 -23799473 1980536 -23810824 1783654 -23813445 1955349 -23824580 1762656
1L12 -23838307 1457499 -23847790 1258065 -23852099 1432227 -23861498 1236982
1R00 -23873010 751347 -23846959 832782 -23886977 723346 -23873531 504791
1R01 -23814067 1216472 -23789399 908666 -23831247 1191064 -23802382 889861
1R02 -23895597 636227 -23837126 381296 -23902066 775498 -23844823 361920
1R10 -23857018 1047377 -23822713 1247696 -23884374 726000 -23854276 892893
1R11 -23838999 1217818 -23776485 908238 -23853074 1192311 -23789779 889449
1R12 -23886247 807024 -23836887 382491 -23895371 883169 -23840844 362644
2L00 -24225261 1698410 -24290385 453925 -24287970 742406 -24300140 434161
2L01 -24235450 1237718 -24281671 930758 -24251575 1212027 -24291567 911567
2L02 -24288510 881188 -24313276 398532 -24295323 1002252 -24322910 379274
2L10 -24213606 1838352 -24306650 454673 -24234361 1705087 -24319107 435002
2L11 -24248691 1238408 -24295773 931473 -24262121 1212531 -24307964 912375
2L12 -24286003 824070 -24329119 399237 -24297288 862196 -24341224 380059
2L20 -24269655 453256 -24279507 433523
2L21 -24272633 930446 -24282808 911283
2L22 -24300907 398185 -24310877 378959
2L30 -24306650 454673 -24319107 435002
2L31 -24295773 931473 -24307964 912375
2L32 -24329119 399237 -24341224 380059
2L40 -24290385 453925 -24300140 434161
2L41 -24281671 930758 -24291567 911567
2L42 -24313276 398532 -24322910 379274
2R00 -24277109 768402 -24303118 454287 -24291289 741559 -24333349 -17700
2R01 -24260765 1238934 -24284768 930855 -24274345 1213058 -24296325 911733
2R02 -24322113 350026 -24317816 398660 -24339705 177424 -24330656 379500
2R10 -24283513 768937 -24301834 454438 -24297754 742093 -24314290 434767
2R11 -24267996 1239350 -24290113 931170 -24281879 1213482 -24302375 912075
2R12 -24298424 824441 -24323610 398979 -24310008 859163 -24335730 379802
2R20 -24245082 701177 -24257940 693537
2R21 -24240978 1001727 -24253750 992665
2R22 -24272627 483952 -24285277 474309
2R30 -24301834 454438 -24314290 434767
2R31 -24290113 931170 -24302375 912075
2R32 -24323610 398979 -24335730 379802
2R40 -24303118 454287 -24333349 -17732
2R41 -24284768 930855 -24296325 911733
2R42 -24317816 398660 -24330656 379500
3L00 -24954101 772976 -24929045 1666227 -24963389 746568 -24955428 1414435
3L01 -24887672 1551147 -24863202 944251 -24900977 1598413 -24869527 1644834
3L02 -24945246 1624892 -24952300 413137 -24957946 1631596 -24966396 566748
3L10 -24954165 778363 -24902710 1659563 -24963210 752571 -24925542 1111790
3L11 -24928395 1384826 -24840962 956483 -24941233 1427077 -24845769 1726905
3L12 -24987062 715968 -24927750 412572 -25000317 690007 -24942236 539190
3L20 -24797859 1436824 -24835334 800920
3L21 -24768608 942081 -24786988 1643874
3L22 -24859706 410697 -24887257 564846
3L30 -24902710 1659563 -24925542 1111790
3L31 -24840962 956483 -24845769 1726905
3L32 -24927750 412572 -24942236 539190
3L40 -24929045 1438227 -24955428 1414435
3L41 -24863202 944251 -24869527 1644834
3L42 -24952300 413137 -24966396 566748
3R00 -24968613 398946 -25026134 41674 -24981425 372084 -25049013 -254290
3R01 -24969535 881491 -24943237 518679 -24983878 855928 -24964440 501476
3R02 -25008304 692855 -25037948 -12072 -25026856 565549 -25058923 -28372
3R10 -24978980 403187 -24991877 757229 -24987769 377295 -25024586 228105
3R11 -24976623 887263 -24925954 521351 -24990283 861813 -24945713 566325
3R12 -25000085 798465 -25016415 -9298 -25009867 860251 -25037293 -21830
3R20 -24913461 38720 -24932412 14732
3R21 -24892157 517460 -24915081 500278
3R22 -24946810 -14526 -24962185 -31007
3R30 -24991877 757229 -25024586 228105
3R31 -24925954 521351 -24945713 566325
3R32 -25016415 -9298 -25037293 -21830
3R40 -25026134 41674 -25049013 -254386
3R41 -24943237 518679 -24964440 501476
3R42 -25037948 -12072 -25058923 -28372
4L00 -25114705 406832 -25191142 -49902 -25123703 380163 -25171517 792675
4L01 -25103855 1133786 -25082078 601250 -25115846 1207228 -25090646 1302397
4L02 -25179652 364931 -25175771 6637 -25192776 339762 -25185953 419316
4L10 -25112609 408937 -25115529 1562944 -25121554 382049 -25146990 929779
4L11 -25091248 1207756 -25058749 667336 -25103718 1275357 -25066095 1489814
4L12 -25165339 368886 -25152135 10938 -25178389 339837 -25160373 455131
4L20 -24968161 1306165 -25003264 662274
4L21 -24946194 598242 -24958399 1300903
4L22 -25015753 2451 -25058357 416751
4L30 -25115529 1562944 -25146990 929779
4L31 -25058749 667336 -25066095 1489814
4L32 -25152135 10938 -25160373 455131
4L40 -25144503 1094430 -25171517 792609
4L41 -25082078 601250 -25090646 1302397
4L42 -25175771 6637 -25185953 419316
4R00 -25164353 109771 -25219844 -302800 -25177019 83037 -25236378 -413332
4R01 -25149137 607121 -25136836 189316 -25162763 580989 -25157190 172240
4R02 -25207802 73825 -25233183 -340234 -25222792 12796 -25248982 -356408
4R10 -25150572 113521 -25199250 -65027 -25159214 86460 -25227630 -302754
4R11 -25131513 1050399 -25121191 198209 -25143975 1128346 -25134491 468611
4R12 -25188112 476431 -25213723 -329355 -25187255 751650 -25225839 -70283
4R20 -25073408 -306708 -25095784 -323714
4R21 -25054278 187332 -25074921 170231
4R22 -25116376 -343386 -25130455 -359620
4R30 -25199250 -65027 -25227630 -302754
4R31 -25121191 198209 -25134491 468611
4R32 -25213723 -329355 -25225839 -70283
4R40 -25219844 -302800 -25236378 -413332
4R41 -25136836 189316 -25157190 172240
4R42 -25233183 -340234 -25248982 -356408
5L00 -25334259 121031 -25380745 541183 -25347396 93225 -25416124 -91080
5L01 -25288641 711398 -25316066 202606 -25307909 841472 -25319586 750389
5L02 -25370602 187632 -25408098 -230100 -25383667 296673 -25406026 567640
5L10 -25297870 123416 -25364285 266794 -25310769 93318 -25391717 -78435
5L11 -25272924 1076814 -25288653 262997 -25285130 1167763 -25295462 896517
5L12 -25360192 111909 -25389381 -316671 -25363982 191949 -25388150 183453
5L20 -25177054 538337 -25201097 -96085
5L21 -25111424 197895 -25168595 748091
5L22 -25204195 -235117 -25242479 565487
5L30 -25364285 266794 -25391717 -78435
5L31 -25288653 262997 -25295462 896517
5L32 -25389381 -316671 -25388150 183453
5L40 -25380745 541183 -25416124 -91080
5L41 -25316066 202606 -25319586 750389
5L42 -25408098 -230100 -25406026 567640
5R00 -25404214 -444522 -25475213 -966940 -25416768 -471312 -25485428 -601815
5R01 -25362735 65237 -25391744 -444866 -25376969 39390 -25407812 -459010
5R02 -25446883 -218601 -25490831 -972577 -25463654 -349836 -25503804 -986837
5R10 -25395444 -433371 -25453685 -401836 -25408056 -459933 -25476458 -678285
5R11 -25332032 845715 -25413381 -437989 -25360964 449427 -25431620 -452693
5R12 -25410146 178028 -25489403 -964862 -25431227 -150685 -25495571 -979567
5R20 -25322829 -971461 -25335122 -986624
5R21 -25312277 -447006 -25328286 -461175
5R22 -25338987 -977005 -25354266 -991252
5R30 -25453685 -401836 -25476458 -678285
5R31 -25413381 -437989 -25431620 -452693
5R32 -25489403 -964862 -25495571 -979567
5R40 -25475213 -966940 -25485428 -616315
5R41 -25391744 -444866 -25407812 -459010
5R42 -25490831 -972577 -25503804 -986837
6C00 -28677883 -148625 -28782021 -738982 -28702121 -294296 -28799917 -680965
6C01 -28553593 1498676 -28661193 1321086 -28599571 1164836 -28661538 1601572
6C02 -28685323 290539 -28784097 -342302 -28711361 64270 -28795621 -142780
6C10 -28642815 112989 -28743512 28408 -28668597 -19766 -28757682 6776
6C11 -28568339 1453943 -28636474 1565230 -28559490 1382198 -28644365 1746905
6C12 -28649963 415217 -28753817 206610 -28679404 171949 -28766986 200923
6C20 -28702013 81021 -28719088 -84813
6C21 -28628701 1321253 -28596981 1635420
6C22 -28721259 9772 -28731427 -105988
6C30 -28743512 28408 -28757682 181137
6C31 -28636474 1565230 -28644365 1746905
6C32 -28753817 206610 -28766986 200923
6C40 -28782021 -738982 -28799917 -866965
6C41 -28661193 1321086 -28661538 1601572
6C42 -28784097 -342302 -28795621 -321280
7L -25916247 295851
7R -26156480 -2016580
8C -26780947 -8559
~~~

**Reproduction of (26).** For an A key use $e=.0751$ and the indicated knot. Loop over the three lines and all their pairs. For $m=0$ use $u_3=.124$; for $m>0$ check both $0,.124$. In H check both $.0751,.195$ for each $D$ endpoint. For each such column:

1. Use (22) for $a=0,1$, first with the least allowed $u_3$ for $c_*$ (zero chord in H), then the current $u_3$ for $L$ and for the maxima above. In each case use the indicated branch throughout including the subtraction $\delta_j$ in (26).
2. Compute $s,\theta$ and both $v_{0,t}$, $v_{1,t}=P_F$. For each symbol compute $V_{uPW}$ at the four binary pairs, then both $T_{uP}$, $t_u,Z_u,C_u$ and subtract $L$.
3. For each trial, endpoint and branch group (combine H endpoints within trial) take the minimum separately for each symbol. Below are floors at scale $10^8$: for printed integer $q$ the scaled minimum is in $[q,q+1]$. Use the minimum of lower ends and minimum of upper ends to check these enclosures.

~~~
group columns u0 u1 u2 u3
0L0 18 1314284 4391441 927352 3714
0L1 18 1160407 4401772 695471 18719
0R0 18 860701 4784011 135419 26067
0R1 18 937811 4805852 232395 109725
1L0 18 516399 1499249 321647 114387
1L1 18 550333 1493866 404011 124596
1R0 18 405444 1598048 119805 19169
1R1 18 455359 1606945 214741 64213
2L0 18 256109 985444 49845 2008
2L1 18 291291 965178 103773 106948
2L2 9 2017533 1733310 2390170 780867
2L3 9 1204880 1669997 1221765 106948
2L4 9 1088337 1745391 1029370 678639
2R0 18 248504 1171283 18650 223
2R1 18 350999 1143114 113804 61217
2R2 9 766709 948148 901920 763098
2R3 9 348935 1275421 111728 73505
2R4 9 250590 1203606 20749 15370
3L0 18 162478 131594 32415 29911
3L1 18 182261 19568 41928 285224
3L2 9 383695 63421 559577 3648577
3L3 9 180404 276693 40057 935823
3L4 9 164363 133455 31825 57490
3R0 18 199616 207784 16231 3525
3R1 18 297526 159031 106478 57798
3R2 9 511826 62524 727771 2487947
3R3 9 293752 436320 102550 160409
3R4 9 203383 348013 34511 29025
4L0 18 218501 10869 20671 28535
4L1 18 280314 37429 42652 45495
4L2 9 409473 155156 459165 4147192
4L3 9 276650 214371 38832 41752
4L4 9 239389 168662 30121 24159
4R0 18 206968 71698 14678 23092
4R1 18 324558 64602 144662 56297
4R2 9 1037506 616093 1163444 3692120
4R3 9 467350 661841 124951 443863
4R4 9 428985 630434 93310 286413
5L0 18 208121 844 1433 1021719
5L1 18 287114 17668 60823 1889017
5L2 9 926020 698536 932961 5758126
5L3 9 480398 535376 91994 1888085
5L4 9 484845 432159 135366 1023388
5R0 18 262085 15574 12144 14702
5R1 18 380347 129193 122699 413917
5R2 9 5734128 5161520 5826160 8750261
5R3 9 603425 736582 100950 413922
5R4 9 574439 702338 68835 58418
6C0 18 1574 61436 1574 63550
6C1 18 13331 14160 13331 423387
6C2 9 4225800 3710224 4225800 4903712
6C3 9 59559 605450 59559 47825
6C4 9 66871 430176 66871 328935
7 4 88124313 95999248 88124313 134243214
8C 2 93361210 103832176 93361210 144601807
~~~
These are $26\cdot18+27\cdot9+4+2=717$ columns and 2868 comparisons. Every margin is at least $223\cdot10^{-8}$. In particular every margin exceeds $10^{-6}>2^{-35}+10^{-10}$. This proves (8), including mesh and window errors.
