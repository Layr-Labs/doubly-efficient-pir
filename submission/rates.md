# 3 continued. Counting the raw list

Use log rates per $h$, dropping $o(1)$ slot and polynomial losses. Subsequence limits suffice by compactness and fixed finite grids and alphabets.

## 3.5. Widths and prices

With $I_0=1-H$ put
$$
 \Phi_r(g)=(1+r)\log((1+2^{g/(1+r)})/2)=\max_{0\le t\le1}(tg-(1+r)I_0(t)).
$$
Its derivative and optimizer are $1/(1+2^{-g/(1+r)})$, so prices are increasing convex and 1-Lipschitz.

Use limits $e=\ell/h,D=d/\ell,N=1-3e$, pool density $\beta$, rates $\kappa,\kappa_C,b=.438,\omega=\min(b,146D/21)$ from (4) in A, all four zero in H. The empirical law of $(A,U,P,Z)$ has balanced $A,q=P+W$ and $P\ge A$. Put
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

**Zero arguments.** At fixed inherited and source inputs and chain trial, all group pivot inputs $u_i$ remain independent fair bits under the full-tag average. Indeed they enter charges only through the bank arguments: neither selection nor discrepancy legality elsewhere depends on them, and the free trials have already been averaged. For a zero bank argument, each flagged origin is forced to test zero. Relative to the fair average its charged factor increases by at most $2\Phi'_l(g)\le4/3$ at $g=1,F$, by (R), including both guesses when selected. A nonzero argument gives the fair average exactly. If the number of stage-two ordinary quartets is $b_o>0$, (4) gives $k_C\ge .12008\ell-1$, $b_o\le .49284\ell+1$ (the difference is largest at the last knot). With $b_1=\lceil b_o/2\rceil$, $b_2=b_o-b_1$, the conditional ratio after averaging over group inputs is at most
$$
 1+2^{-k_C}(4/3)^{b_1}+2^{-k_C-b_1}(4/3)^{b_1+b_2}=O(1).
$$
Indeed prefix vanishing is nested, and $b_1\log(4/3)\le .249\ell\cdot .416+O(1)<.12008\ell$ eventually while $b_2\le b_1$. With no O quartet nothing is lost. This bound is uniform even on the released types: it needs no saving from $v_I$ or $Z$. Thus after a bounded factor we may use the fair charges throughout.

For ordinary pairs let $o,a$ be the two flags in standardized order. With the same fair-bank convention and a displacement bit $z$, the factors are
$$
 Y_0=2^{oU_3+ac},\qquad Y_1=2^{oF} .
$$
At zero the selected origin costs $U_3$, and its partner tests zero outside the width product. At one the selected partner tests one. For ordinary quartets at stage three the earlier O formula applies with $l,F,C_2,P_F$ replaced simultaneously by $m,c,U_3,F$. The same partner tests work, and the origin has the same two possible prices as a pair origin. Thus selection and block suffice for the flagged bank counts even in a block with both sizes.

In the mixed ordinary layout, each stage-three origin bank has at most $.133\ell+1$ rows since $D\ge.082$ and $(.876-.082)/6<.133$. A vanishing argument has ratio at most $(4/3)$ per row by (R) at prices $1,c$. At fixed inherited input, for the first $j\ge1$ arguments to vanish, all $m_3$ source inputs and the group inputs in earlier blocks must vanish. Bound the stage-3 sum on the event of exactly $j$ initial vanishing arguments relative to the independent fair calculation (including a fair chain):
$$
 (2/3)^{m_3}2^{-\sum_{r<j}b_r}(4/3)^{\sum_{r\le j}b_r},
$$
where $b_r$ counts groups in block $r$. Indeed each fixed source input includes probability $1/2$ with forced test zero, at ratio at most $2/3$ including this probability, as below. Group inputs cost $1/2$ each, since after fair pricing they occur nowhere else. Drop the further restrictions for an upper bound. This is bounded since $.133\log(4/3)<.124c$ and the block sizes are nonincreasing. With no vanishing argument drop that condition and use the chain bound below. These bounds are uniform at each inherited input, before type summation.

**Chain.** At fixed inherited input factors now separate. Only controls use their own inputs. Split by first input one, including all zero. Through it inputs are fixed at probability $1/2$ each with tests zero. The next test if present is one. Later inputs remain uniform and later tests independent fair even given inputs by distinct free entries of that column.

For fixed noncontrol input including its probability the ratio to fair is at most $\Phi'_r(1)\le2/3$ by (R) since prices there are at most one, or $1/2$ on unused tests. For controls the guesses use opposite effective bits, giving
$$
 \frac{2(b_a+d_{a+1})}{b_a+d_a+f_a+b_{a+1}+d_{a+1}+f_{a+1}}. \tag{U}
$$
Section 3.9 bounds this by $1.054$ for quartets, $1.1$ for pairs. Reversal puts noncontrols first, offsetting all control losses since $.077c>.43\log(1.054)$ and $.124c>.438\log(1.1)$. The forced one costs at most twice its fair average by positivity. Summing prefixes costs at most $2(\ell+1)$.

For the prefix augmentation there is just one stage-three O bank. A zero argument requires all $B_p$ earlier pair inputs $u_i$ to vanish. Those are independent fair after replacing the bank charges by their fair prices; neither the pair factors nor the chain use these inputs. Thus its extra ratio is at most $2^{-B_p}(4/3)^{B_q}=O(1)$ by $B_p\ge.398\ell-O(1)$ and $B_q\le.0608\ell$. Use the same chain estimate for the controlled pairs, since the noncontrol length has not decreased.

For each quartet put $Z_0=\log\operatorname{avg}_zY_z$, $Z_1=\log\max_zY_z$ on two bits for K,U and three for O. The product is constant per unrefined type. Keep the release index $i$ fixed. For $i=0$, (K) bounds the mass of each such type by $S(h)$ times its uniform displacement probability. Enlarge to all displacements for the product average with these same prices. For $i=1$ the mass is at most $S(h)2^{-d}$ per type, so use the product of maxima. Thus for the restricted uniform-tag sum (not normalized conditionally) the bound in bits is
$$
 S(h)\operatorname{poly}(h)2^{\sum Z_i-id}. \tag{21}
$$
There are polynomially many types for fixed patterns. Sum both contributions after applying the corresponding continuation bounds. All test prices and class rules used in this enlargement are defined at the chosen $i$, including off its actual support.

**Pricing prefixes.** For $i=0$ sum separately for each released width $w$. Put $a_w=w/\ell$ in limits. Use $\eta=.14$ for $w<w_*$ in trials 0–5 of §3.9, zero at saturation $w=w_*$ or in trial 6. For positive $\eta$, maximality gives $p_T>2^{-w-L}$ (including the shortened last step). For a type with product $Y=\prod Y_z$, its mass times product is bounded by
$$
 S(h)p_TY\le S(h)2^{\eta(w+L)}(p_TY^{1/(1+\eta)})^{1+\eta} .
$$
The term inside parentheses is at most the unrestricted uniform average of the fractional power, since the product is constant on the type. The same bound holds at $\eta=0$ without any lower mass condition. Thus in (21) replace $Z_0$ by
$$
 Z_0^{(\eta)}=(1+\eta)\log\operatorname{avg}_z Y_z^{1/(1+\eta)}
$$
and **add** $\eta w$ bits plus $\eta L$ mesh. In particular the power is taken after the low-bit average, not before. In the O formula divide the three prices $C_2,P_F,F$ by $1+\eta$ inside the average (recompute $p_F$), then multiply its log by $1+\eta$. At saturation $a_w=D/10$; otherwise use the whole interval $[0,D/10]$.

In the mixed ordinary layout apply the same argument with the second (K) to the new full tag, at each fixed entering history. Put $Z^o_0=\log\operatorname{avg}_zY_z$, $Z^o_1=\log\max_zY_z$ for each size with its own uniform displacement. Use the sum of bounds (21) with $Z_i,i$ replaced by $Z^o_a,a$ for $a=0,1$. The index $a$ is common to the whole list of groups. The uniform term factors over all groups, and the exceptional term multiplies maxima for **both** sizes with just one factor $2^{-d}$. This discount is additional to the stage-two discount because it bounds a new tag average, not a second type of the same tag. In the prefix layout use this stage-three argument on just the $B_q$ ordinary quartets with $w$ in place of $d$. The controlled pairs have no displacement and their fair factors are unchanged.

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

**Mixed ordinary substitution.** In A when $i=1,D\ge.082$, put $\omega_i=0$, $a_s=1-s$, $b_4=\rho$, $b_2=.876-D-\rho$. There are no controls, $J=0$. The source retains at most $e(.124-u_3)x$ flags per $h$ up to mesh since the inherited outputs are certain. The pair list satisfies $2eb_2z=J'+e(2b_2-a_s)x$ up to mesh. The quartet window has density $x$ in the prediction, with its count error paid separately. All required counts before taking windows are fixed by stage 2, whose deferred and spare bins are now wholly outside controls.

For the pairs use the following excesses per group. Write $A_{oa}=Z^{o}_0(o,a)-(o+a)F$ for flags $o,a$. For independent density $z$ the average excess over $F$ per flag in the first type bound is
$$
 z(q_o+q'_o z),\qquad q_o=A_{10}+A_{01},\qquad q'_o=A_{11}-q_o .
$$
By §3.9, $0<q'_o<.027$, $q_o+.30q'_o<.1454$. Hence the excess is at most $.1454z+.027(z-.30)_+$, by splitting at $.30$ and using $z\le1$. The second type bound has excess $z(U_3+c-2F)\le .527z$ before its discount. For the quartets let $A(W)=Z^o_0(W)-|W|F$ on flag mask $W$. Form
$$
 d_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}A(W),\qquad t=0,1,2,3 .
$$
For independent density $x$ the first term's mean excess per quartet is $x\mathbb E d_t$, $t\sim\operatorname{Bin}(3,x)$. Record the first entry, repeatedly replacing neighbors $u,v$ by $.70u+.30v$ and recording the new first entry. The argument below for stage two, now with cutoff $.30$, bounds this excess by
$$
 R_*x+.017(x-.30)_+,\qquad R_*=\begin{cases}.0712&m=0,\\ .0762&m>0.\end{cases}
$$
Indeed §3.9 bounds the recorded entries by $R_*$ and the derivative of $\mathbb E d_t$ in magnitude by $.017$. The second term's mean excess is $x(U_3+3c-4F)\le1.055x$ since all flagged partners can survive at displacement zero.

Apply the permutation bounds to both lists. For the first type term take **four** branches because $z$ and $x$ may differ. Use $(p_2,p_4)=(0,0),(1,1),(1,0),(0,1)$ at $j=0,1,3,4$ respectively and put
$$
 Q_j=.1454+.027p_2,\qquad R_j=R_*+.017p_4,\qquad
 \delta_j=.0081p_2 b_2+.0051p_4 b_4.
$$
For the second type term use $j=2$ only, with $Q_2=.527$, $R_2=1.055$, $\delta_2=D$ (reduce $\delta_2$ by $.001$ in the cap trial for the density allowance below). In all five cases take
$$
 H_j=\Delta(.124-u_3)+(b_2-a_s/2)Q_j+b_4R_j,\quad
 \sigma_j=F+eH_j/n,\qquad P_A=P_M=\Phi_l(F+Q_j/2).
$$
Indeed the two excesses, before discounts, contribute $eb_2Q_jz+eb_4R_jx$. Thus aside from tags, widths and $pe$, sum the exponentials with rates $FW+Q_jJ'/2+e(H_jx-\delta_j)$. This uses the same allocation to stage-two tests as above, with only the leftover price on preferred sites not retained. For controlled pairs abbreviate $\delta_j=.101bj\xi$, and in H use $\delta_0=0$.

**Prefix substitution ($i=0$ in A).** Use $b_p=b-2.1a_w$, $b_q=3.2a_w$, $\omega_0=\omega-2.1a_w$ and $a_s=1-s-\omega_0$. Thus $b_p-\omega_0=b-\omega$ and $1-2b$ noncontrols remain. The earlier equations for $y,z$ hold with $b_p,\omega_0$ in place of $b,\omega$; the $w$ inherited inputs have no flags. Use the same controlled prices $Q_j,Q,R,P_A,P_M$ with $j=0,1$. Independently for the separate singleton quartet pool take
$$
 (R_o,d_o)=(R_*,0),(R_*+.017,.0051 b_q),(1.055,a_w)
$$
in order $o=0,1,2$, using the ordinary quartet estimates. Accordingly substitute
$$
 H_j=\Delta(1-2b-u_3)+(b-\omega)(\Delta+R)+(b_p-a_s/2)Q_j+b_q R_o,
 \qquad \delta_j=.101 b_p j\xi+d_o-\eta a_w .
$$
Indeed only $b_p$ pairs use the mixed pool, the additional excess is $eb_q R_o x$ before discount, and the stage-two power costs $e\eta a_w$. At zero width all three choices coincide. The term $-iD$ in (25) stays zero here: there is no other saving for a prefix.

**Stage-two quartets.** Per status and term of (21) form
$$
 c_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}Z_i(W),\quad 0\le t<4 .
$$
Record the first entry and replace adjacent $u,v$ by $.46u+.54v$ until empty. Use the largest recorded value as $K_i,V_i,O_i$ for K,U,O respectively. Use $Z_0^{(\eta)}$ for $i=0$ throughout, including in the density estimate. Standardization permutes masks and displacements, preserving controlled low-bit pairs.

At independent density $\beta$ the mean is $\beta\mathbb E c_t$, $t\sim\operatorname{Bin}(3,\beta)$ by expansion. For $\beta\le.54$ keep trials independently with probability $\beta/.54$, then succeed with probability $.54$. Each kept count gives its recorded entry. Differentiation bounds the derivative of $\mathbb E c_t$ in magnitude by $3\max|c_{t+1}-c_t|<.15$ throughout by §3.9. Allow $.61292\cdot.15e(\beta-.54)_+$ since $\kappa\le.61292$. The permutation transfers these estimates up to mesh.

Write $x_-=\min(x_1,x_2)$ and $x_+=\max(x_1,x_2)$. For U fraction $a$ among controls (18) gives $e\kappa_C a\le2e\kappa_C x_-+1/Q_0$, also at limiting ties. Charge at $2x_-$ by $V_i\ge K_i$ without dividing the error. Put
$$
 A_{a,j}=\frac{n\Phi_l(\sigma_j)+e[\kappa_C((1-a)K_i+aV_i)+(\kappa-\kappa_C)O_i]}N. \tag{22}
$$
Pool cost with branch subtraction is $N\beta A_{2x_-,j}-ieD-e\delta_j$ plus the stated errors. In H set $A_a=P_F$.

**Density and branch.** Add $e\lambda$ times (19) slack. Bound $\beta A_{a,j}-(1+\lambda)I_0(\beta)$ by $\Phi_\lambda(A_{a,j})$. In A except for $j=2$ at the cap, $A_{a,j}/(1+\lambda)<.226$ by corners: for $j\ne2$ even $A_{a,j}<.226$, and for $j=2$ outside the cap $A_{a,2}<.25$ and $\lambda>.32$. Thus the optimizer is below $.53915$. For $\beta>.54$ the unused rate by $I_0''\ge4/\ln2$ is at least $2N(\beta-.53915)^2/\ln2$. This pays the density error since $N>10e$ and $(\beta-.53915)^2\ge.0034(\beta-.54)$.

For mixed ordinary $j=2$ at the cap, $A_{a,2}<.25$ gives optimizer below $.544$ since $(.544/.456)^4>2$. Split $(\beta-.54)_+\le .005+(\beta-.545)_+$. The constant costs at most $.005\cdot.61292\cdot.15e<.001e$, included in $\delta_2$. The rest is covered as above using $(\beta-.544)^2\ge .004(\beta-.545)$ for $\beta>.545$.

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

**Corners.** Fix law, trial and multipliers. Use $e=0,.0751$ in A and $.0751,.195$ in H. In A take $(\lambda_t,u_t)$ among $(0,a_t),(\beta_t,0),(\beta_t,a_t)$. Split $D$ at every knot of (4) in A. Fix $\lambda$ over each piece. Use the layout of the piece's interior, taking both closed comparisons at the switch knot (including limits from below). For each choice of $l,m$ keep the same continuation price, intercept $C_*$ and price table $\mathcal D$ throughout that piece including both endpoints, as specified in §3.9. Then $n,eH_j$ are separately affine in $e,u_3$ and jointly affine in $(D,u_2,a_w)$ for a fixed prefix branch (omit $a_w$ otherwise). The prefix domain over a knot interval has vertices at its endpoints with $a_w=0,D/10$; for saturation use only $D/10$. At $a_w=0$ the unsaturated comparisons need no ordinary quartet branch split. Trial 6 uses both extremes with zero power parameter. The endpoint at $D=0$ also represents saturation there, for which the ordinary, untilted average is needed. Thus $NA_{a,j}$ is convex in each block by perspective. Check $A_1,\sigma_j$ upper bounds at corners by clearing $N,n$. At zero they tend to $P_F,F$.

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

**Meshes.** In $1/Q_0$ units use one for the prefix mesh since $L/h\to 1/Q_0$, $1100+53$ for (20), 100 for prefixes, $386\cdot100$ for first permutation counts and 10000 for stage-3 windows and permutation. The latter covers at most $4\cdot4+8\cdot16=144$ mask errors of six at log prices below eight, and window errors below ten with coefficients below three. The two predicted fractions can equivalently be clipped to $[0,1]$ before applying the excess inequality, moving the corresponding counts by at most their window errors. Width slopes before the chord are below $4e$ by nested premiums, $2x_t\le1$, $|\partial_{u_3}H_j|\le1$ and explicit charges. Add $4(1100+53)$ for cap substitutions. All fit $2^{25}/Q_0$.

Near the cap use its endpoint at $\lambda=0$ with its $p$ throughout. In A $\omega$ is constant there. Both partials of $z\Phi_l(F+w/z)$ have magnitude at most one for $z=n,w=eH_j$ by $0\le F+w/z<1$. The last slopes of $\kappa,\rho$ are $44022/39002<r=1.2$ and $-77995/39002$ of magnitude below $2$. The total absolute $D$ slope is at most
$$
 [4r+1.4(1+r)+1.6(1+2r)+2+r+2+1+.5(2+r)+2\cdot1.06]e<26e:
$$
respectively the singleton mass, controlled and ordinary stage-two groups, nested prefix, the two discounts together, and change of $H_j$ (last three terms). Indeed $s+\omega_i$ and $a_s$ have slope magnitude at most $2+r$, $2T$ is 1-Lipschitz and the nonnegative nested premiums sum to at most one. In the mixed formula write $b_2 Q_j+b_4R_j=(.876-D)Q_j+\rho(R_j-Q_j)$; $Q_j<1$, $|R_j-Q_j|<1.06$ and $|\delta_j'|\le1$. For a prefix take $a_w/D$ fixed. Then $|b_p'|,|\omega_0'|\le .21$, $|b_q'|\le.32$, $|\delta_j'|<1$; $|H_j'|\le .21+.5(2+r)+.32\cdot1.055$, covered by the same budget. In H only the preferred premium varies, slope at most $e$. With $e2^{-41}$ for (19) this fits $e2^{-35}$.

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

Trials 0–5 take successive closed intervals of (4); trial 6 prices the A cap. Use 7 on $[0,.5]$ in H and 8 at its cap. Within $2^{-41}$ of either cap use its cap trial with the endpoint allowance of §3.7. Each trial fixes its multiplier before taking corners. In trials 0–5 use $(\beta_2,\beta_3,\xi)=(.181798,.074877,.2875)$; in trial 6 use $(.199484,.075506,.297)$. The column $d$ selects one of two families (not an axis length). Use the cap parameters throughout the cap neighborhood.

~~~
trial d lambda
0 0 0.8849273
1 0 0.5100000
2 0 0.4239488
3 0 0.3679610
4 0 0.3470903
5 0 0.3204000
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

**Local calculations.** For each A key $dLM$ loop over 16 masks (origin low) and $a=0,\ldots,7$. For K,U evaluate forms $(8,1,3,7),(15,1,2,4)$ on $a,a\mathbin{\rm xor}1,a+8$ with high bit the chain test and selection fixed at $s_E(a)$. Form (U), average adjacent pairs of $2^{V_a}$, then take logs of the average and maximum. Use rows prefixed by t for $\eta=.14$ (take the fractional moment for the average column as in §3.6, leaving maxima unchanged); unprefixed rows use $\eta=0$. For O use §3.6. Build each four-entry $c$ vector by mask weight and take the largest first entry under the reductions of §3.7. Similarly use forms $(3,1)$ on $a,a\mathbin{\rm xor}1,a+2$ for controlled pairs, $a=0,1$; average $2^{V_a}$ before the log. The tables here give floors in units $10^{-5}$. The two slope columns are for $q,d_0$, and amp is $q'+d_0(\xi)+d_0'$.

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
t000 32192 80153 96653 83906 129803 79130 155074 105263 12126
t001 31990 79735 96220 83501 129249 78717 154466 105232 12036
t010 32192 79652 95776 83090 128381 78652 153807 100714 11944
t011 31990 79235 95344 82685 127825 78240 153199 100684 11855
~~~
Here maxU bounds (U) by its floor plus one unit, and max3diff likewise for $3\max|c_{t+1}-c_t|$ across all six vectors. The columns give $V_i\ge K_i$.

~~~
dLM p C2 U3 Q R PA amp maxU slopeQ slopeD
000 100000 58496 58496 14497 1552 33126 9839 109090 2599 1839
001 100000 58496 57924 14489 1526 32766 9735 107026 2563 1862
010 100000 57228 58496 14497 1552 32654 9839 109090 2599 1839
011 100000 57228 57924 14489 1526 32304 9735 107026 2563 1862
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
473663353 919973066 220275592 220502283 233258027 368975881 539082925 1052631578 121266234 98573880 1090909090 1000000000 1000000000
86289572 86618922 86718964 86790808 86819116 86856620 87462871
85709342 86034346 86133069 86203965 86231899 86268909 86862509
85581188 85905236 86003668 86074356 86102208 86139109 86676583
85009940 85329743 85426886 85496648 85524136 85560553 86086400
~~~

**Corner data.** In A a key gives trial number, endpoint (L, R or cap C), stage-three branch $j$, then position 0–2 in the list $(l,u_2)=(0,.077),(\beta_2,0),(\beta_2,.077)$. For $i=1$ use controlled pairs in trials 0–1 and mixed ordinary groups otherwise. For $i=0$ use the prefix substitution. Codes 0,1 include $i=0$ at $a_w=0$ with $\eta=.14$ in trials 0–5 and zero in trial 6. For $j=0,1$ each line gives four pairs $(B_*,\Gamma)$ in order $(\mathbf1_{m>0},i)=00,01,10,11$. For $j=2,3,4$ (trials 2–6 only) take only $01,11$ in this order. Codes 5,6 and 7,8 give $j=0,1$ respectively at $a_w=D/10$ for $i=0$ only, pairs $00,10$; take $\eta=.14$ for 5,6 and zero for 7,8. Check all three $o$ for each such pair. At $D=0$ include 7,8 too, with $a_w=0$. Trial 6 needs only 7,8 in addition to codes 0–4. Use
$$
 b_*=10^{-7}B_*-\delta,\qquad \gamma=10^{-7}\Gamma .
$$
Use the shift of the corresponding $dLM$ key. For H take the single pair at each endpoint with $l=m=u_2=u_3=i=j=0$.
~~~
key B0 G0 B1 G1 B2 G2 B3 G3
0L00 -20138247 2242520 -20138247 2242518 -20157097 2157162 -20157097 2157162
0L01 -20091734 3396945 -20091734 3396943 -20110053 3283475 -20110053 3283473
0L02 -20040930 4280037 -20040930 4280037 -20059846 4180648 -20059846 4180648
0L10 -20133921 2291240 -20133922 2291233 -20155396 2184294 -20155396 2184294
0L11 -20081886 3498209 -20081887 3498207 -20099562 3402650 -20099562 3402649
0L12 -20057406 3963113 -20057406 3963113 -20075178 3871451 -20075178 3871453
0L70 -20137878 2242497 -20157097 2157162
0L71 -20091404 3396923 -20109699 3283451
0L72 -20040942 4279819 -20059868 4180644
0L80 -20133927 2291232 -20155396 2184293
0L81 -20081466 3498181 -20099141 3402622
0L82 -20056998 3963087 -20074752 3871424
0R00 -20219966 1323627 -20209006 1372079 -20249970 870725 -20222718 1350058
0R01 -20200781 2014134 -20202944 1822567 -20214194 1987428 -20216128 1801155
0R02 -20256586 819545 -20231575 1292156 -20287831 230188 -20244682 1270683
0R10 -20225792 1132209 -20207175 1372033 -20257912 586704 -20220948 1349997
0R11 -20199693 2011841 -20201355 1822502 -20212984 1985704 -20214635 1801085
0R12 -20254551 834992 -20230000 1292137 -20285409 259803 -20243190 1270653
0R50 -20221043 1323663 -20250964 870753
0R51 -20201689 2014170 -20215064 1987462
0R52 -20257624 819574 -20288818 218124
0R60 -20226674 1132237 -20258705 586725
0R61 -20200459 2011872 -20213646 1985730
0R62 -20255375 835016 -20286158 250646
0R70 -20220663 1323651 -20250586 870742
0R71 -20201353 2014157 -20214731 1987450
0R72 -20257271 819565 -20288382 222838
0R80 -20226255 1132224 -20258287 586714
0R81 -20200090 2011858 -20213287 1985716
0R82 -20254984 835005 -20285719 255369
1L00 -23634662 1179290 -23600455 1325274 -23639733 1282556 -23614639 1303772
1L01 -23595222 1968376 -23589429 1771263 -23608891 1943283 -23603164 1750373
1L02 -23640236 1446363 -23625971 1246922 -23659578 1310663 -23639624 1225949
1L10 -23631347 1222070 -23586009 1324746 -23638974 1328566 -23600115 1303242
1L11 -23585179 1967999 -23576320 1770658 -23598637 1942899 -23589910 1749766
1L12 -23623086 1446163 -23611803 1246419 -23639065 1421035 -23625388 1225446
1L50 -23636041 1161490 -23642500 1290368
1L51 -23570881 1966901 -23587952 1941889
1L52 -23651219 1191528 -23674281 1007101
1L60 -23632403 1208435 -23640021 1312775
1L61 -23592355 1968388 -23605683 1943276
1L62 -23629046 1446477 -23644656 1421332
1L70 -23635426 1167521 -23641963 1294914
1L71 -23589086 1967984 -23602967 1942907
1L72 -23646762 1285492 -23667562 1117870
1L80 -23631784 1214480 -23638752 1331909
1L81 -23592359 1968396 -23605727 1943287
1L82 -23629124 1446490 -23642956 1421312
1R00 -23630157 739263 -23610985 1370004 -23643617 712801 -23642568 985652
1R01 -23592918 1205651 -23579638 899260 -23606261 1180151 -23592905 880563
1R02 -23672831 324827 -23644335 374815 -23697443 64042 -23653310 355650
1R10 -23617201 738960 -23603986 1455758 -23630789 712515 -23635615 1079253
1R11 -23576020 1204906 -23561676 898624 -23589400 1179415 -23575045 879937
1R12 -23641065 794274 -23635028 375518 -23655218 832274 -23643363 356215
1R50 -23661166 740914 -23674918 714416
1R51 -23648285 1208285 -23661596 1182750
1R52 -23696800 325756 -23717153 217071
1R60 -23654224 765162 -23669333 729773
1R61 -23613213 1206644 -23626576 1181130
1R62 -23680554 756855 -23712162 265913
1R70 -23660403 740888 -23674164 714391
1R71 -23647595 1208258 -23660910 1182724
1R72 -23696521 325751 -23716641 221701
1R80 -23654226 767605 -23669390 727648
1R81 -23613709 1206676 -23627089 1181162
1R82 -23680261 755687 -23711646 270561
2L00 -24420511 933185 -24343885 456075 -24441047 764740 -24360834 436566
2L01 -24405426 1247008 -24328787 932939 -24420262 1221407 -24344919 914007
2L02 -24436719 950614 -24365307 400572 -24444623 1071642 -24381482 381538
2L10 -24405929 1189832 -24341748 456079 -24430473 939948 -24356326 436472
2L11 -24409562 1247238 -24330671 933086 -24423548 1221462 -24345556 914091
2L12 -24441076 833154 -24365731 400669 -24451858 870995 -24379840 381548
2L20 -24360616 1475991 -24351654 1856633
2L21 -24328787 932939 -24344919 914007
2L22 -24365307 400572 -24381482 381538
2L30 -24341748 456079 -24356326 436472
2L31 -24330671 933086 -24345556 914091
2L32 -24365731 400669 -24379840 381548
2L40 -24343885 456075 -24360834 436566
2L41 -24328787 932939 -24344919 914007
2L42 -24365307 400572 -24381482 381538
2L50 -24427735 784876 -24441802 761433
2L51 -24413159 1247132 -24426787 1221496
2L52 -24447486 758962 -24446405 1049015
2L60 -24407384 1171567 -24422162 1134199
2L61 -24411418 1247214 -24425228 1221465
2L62 -24442312 833039 -24452653 870941
2L70 -24427430 792308 -24441560 762006
2L71 -24412888 1247173 -24426528 1221542
2L72 -24446631 773465 -24445861 1054354
2L80 -24406812 1177099 -24422653 1119000
2L81 -24410752 1247211 -24424731 1221471
2L82 -24442086 833067 -24452692 870980
2R00 -24424379 773336 -24449255 458648 -24437316 746458 -24479074 99026
2R01 -24363902 1243820 -24381920 934263 -24380339 1218087 -24402705 915470
2R02 -24473384 355307 -24475282 403555 -24497737 96769 -24485865 384305
2R10 -24436230 777002 -24448174 458990 -24446245 749964 -24474226 142599
2R11 -24402663 1245743 -24374396 934220 -24418498 1220017 -24395022 915393
2R12 -24450952 831967 -24469297 403700 -24461495 869853 -24484570 384604
2R20 -24379258 1341368 -24376625 1624983
2R21 -24328787 932939 -24344919 914007
2R22 -24365307 400572 -24381482 381538
2R30 -24448174 458990 -24474226 142599
2R31 -24374396 934220 -24395022 915393
2R32 -24469297 403700 -24484570 384604
2R40 -24449255 458648 -24479074 99026
2R41 -24381920 934263 -24402705 915470
2R42 -24475282 403555 -24485865 384305
2R50 -24440518 773323 -24454550 746474
2R51 -24395044 1244954 -24416865 1219471
2R52 -24473498 354925 -24488523 328604
2R60 -24422709 776087 -24437111 749295
2R61 -24394194 1245265 -24413730 1219692
2R62 -24448300 831652 -24460046 915131
2R70 -24440140 773206 -24454188 746366
2R71 -24398530 1245112 -24420247 1219630
2R72 -24472746 354862 -24487030 359252
2R80 -24424018 776186 -24438154 749380
2R81 -24394522 1245300 -24413788 1219716
2R82 -24448583 831692 -24459594 919609
3L00 -24920921 771244 -24900755 1287676 -24930201 744770 -24936457 922069
3L01 -24896494 1391299 -24848896 944178 -24912522 1353652 -24851711 1644776
3L02 -24943092 926260 -24936276 412981 -24953369 980157 -24948211 566512
3L10 -24927010 776820 -24875730 1659556 -24936744 751051 -24913601 1113922
3L11 -24892991 1436614 -24819864 956210 -24907860 1426033 -24822976 1726772
3L12 -24950645 732232 -24905490 412167 -24964150 714231 -24919884 538786
3L20 -24785070 1497384 -24782052 1854829
3L21 -24768608 942081 -24786988 1643874
3L22 -24859706 410697 -24887257 564846
3L30 -24875730 1659556 -24913601 1113922
3L31 -24819864 956210 -24822976 1726772
3L32 -24905490 412167 -24919884 538786
3L40 -24900755 1287676 -24936457 922069
3L41 -24848896 944178 -24851711 1644776
3L42 -24936276 412981 -24948211 566512
3L50 -24934962 772032 -24949072 745909
3L51 -24908579 1391610 -24923124 1353806
3L52 -24950324 737389 -24956285 938583
3L60 -24931567 777175 -24945622 751787
3L61 -24896025 1443274 -24910589 1414291
3L62 -24950674 714055 -24958924 834370
3L70 -24934642 772074 -24948773 745946
3L71 -24908335 1391676 -24921647 1353956
3L72 -24950501 737447 -24955816 943225
3L80 -24931308 777050 -24945231 751618
3L81 -24894449 1443257 -24909306 1418692
3L82 -24951301 713926 -24961248 778690
3R00 -24930861 398020 -24973587 40421 -24943658 371142 -25001303 -140544
3R01 -24921528 879027 -24892363 517466 -24936869 853471 -24915257 500283
3R02 -24968797 619008 -24991610 -13183 -24983010 585978 -25010771 -29558
3R10 -24938220 400229 -24942308 756561 -24947760 374360 -24977026 227128
3R11 -24930749 884686 -24877278 520185 -24945234 859236 -24898624 565238
3R12 -24955971 826472 -24967614 -10571 -24967160 858641 -24990716 -22986
3R20 -24845358 1556122 -24855824 1608850
3R21 -24889549 517461 -24901555 500293
3R22 -24946810 -14526 -24962185 -31007
3R30 -24942308 756561 -24977026 227128
3R31 -24877278 520185 -24898624 565238
3R32 -24967614 -10571 -24990716 -22986
3R40 -24973587 40421 -25001303 -140544
3R41 -24892363 517466 -24915257 500283
3R42 -24991610 -13183 -25010771 -29558
3R50 -24942667 398328 -24958418 371534
3R51 -24906628 878169 -24928723 852967
3R52 -24976776 479454 -24998919 246165
3R60 -24930539 399600 -24946716 374241
3R61 -24929163 884515 -24950773 859507
3R62 -24954940 867744 -24970967 795962
3R70 -24942017 398312 -24957336 371507
3R71 -24907857 878236 -24930893 853091
3R72 -24976279 483343 -24997668 271583
3R80 -24932437 399749 -24948004 374345
3R81 -24929157 884523 -24950092 859476
3R82 -24954730 867748 -24970600 799620
4L00 -25100356 406095 -25111607 1226981 -25109996 379449 -25142122 664926
4L01 -25083318 1180955 -25053285 600886 -25096962 1206909 -25061865 1302264
4L02 -25160952 363980 -25145893 6220 -25174741 338838 -25156846 418971
4L10 -25099941 408138 -25090456 1563441 -25109460 381255 -25118941 929682
4L11 -25071384 1250064 -25031679 667009 -25085157 1274996 -25038739 1489734
4L12 -25148603 367889 -25124293 10554 -25162245 338845 -25132844 454798
4L20 -24973206 1440452 -24978036 1633881
4L21 -24946194 598242 -24958399 1300903
4L22 -25015753 2451 -25058357 416751
4L30 -25090456 1563441 -25118941 929682
4L31 -25031679 667009 -25038739 1489734
4L32 -25124293 10554 -25132844 454798
4L40 -25111607 1226981 -25142122 664926
4L41 -25053285 600886 -25061865 1302264
4L42 -25145893 6220 -25156846 418971
4L50 -25101322 403797 -25116446 377357
4L51 -25085133 1213819 -25103585 1145538
4L52 -25162321 363835 -25179389 338981
4L60 -25095456 407662 -25110593 381243
4L61 -25073387 1281943 -25090254 1222244
4L62 -25147776 367630 -25167010 339043
4L70 -25100853 403789 -25115830 377346
4L71 -25084742 1213828 -25102572 1149048
4L72 -25161948 363833 -25179230 338978
4L80 -25096202 407734 -25110931 381284
4L81 -25072529 1281935 -25089230 1225756
4L82 -25147029 367594 -25165828 338972
4R00 -25137820 109196 -25186048 -303372 -25150797 82462 -25208217 -340969
4R01 -25113352 605218 -25104515 188671 -25127832 579089 -25126864 171637
4R02 -25186193 50533 -25197764 -340962 -25205198 -124152 -25219286 -356947
4R10 -25138288 112812 -25180065 -65129 -25147468 85773 -25203597 -303034
4R11 -25110108 1158163 -25102019 197957 -25127215 1128096 -25115899 468395
4R12 -25153688 700459 -25195217 -329561 -25163157 750931 -25207695 -70478
4R20 -25021372 1441335 -25037460 1405078
4R21 -25054278 187332 -25074069 170240
4R22 -25116376 -343386 -25130455 -359620
4R30 -25180065 -65129 -25203597 -303034
4R31 -25102019 197957 -25115899 468395
4R32 -25195217 -329561 -25207695 -70478
4R40 -25186048 -303372 -25208217 -340969
4R41 -25104515 188671 -25126864 171637
4R42 -25197764 -340962 -25219286 -356947
4R50 -25146061 109375 -25161368 82709
4R51 -25099780 602925 -25117184 576869
4R52 -25188605 55017 -25211675 -243617
4R60 -25131007 111978 -25146692 85481
4R61 -25112523 1158093 -25131515 1128043
4R62 -25165192 475247 -25169062 664958
4R70 -25146337 109387 -25161440 82715
4R71 -25099550 602923 -25116730 576861
4R72 -25188373 55022 -25211374 -241002
4R80 -25130310 111940 -25145418 85395
4R81 -25109665 1158021 -25128910 1127984
4R82 -25165172 475232 -25168769 667915
5L00 -25331678 121176 -25367728 541358 -25344754 93414 -25407156 -90792
5L01 -25282205 1065203 -25306221 202835 -25306254 841785 -25312239 750557
5L02 -25366535 413526 -25396681 -229915 -25382475 419888 -25396748 567798
5L10 -25298503 123692 -25354564 267054 -25311644 93597 -25385675 -78065
5L11 -25267952 1119801 -25281171 263254 -25281734 1168062 -25288725 896693
5L12 -25356690 112023 -25380752 -316363 -25361618 192119 -25380689 183646
5L20 -25173026 1472749 -25178124 1660613
5L21 -25143708 202752 -25168595 748091
5L22 -25204195 -235117 -25242479 565487
5L30 -25354564 267054 -25385675 -78065
5L31 -25281171 263254 -25288725 896693
5L32 -25380752 -316363 -25380689 183646
5L40 -25367728 541358 -25407156 -90792
5L41 -25306221 202835 -25312239 750557
5L42 -25396681 -229915 -25396748 567798
5L50 -25335335 121176 -25349608 93426
5L51 -25281784 1062802 -25302385 838058
5L52 -25375358 463690 -25391699 380716
5L60 -25302810 123719 -25318214 93695
5L61 -25270443 1182578 -25288053 1087564
5L62 -25355558 111335 -25364347 191919
5L70 -25335066 121177 -25349139 93424
5L71 -25280946 1062797 -25301761 841170
5L72 -25374355 463679 -25390804 383471
5L80 -25302255 123713 -25317489 93683
5L81 -25269730 1182581 -25287217 1090407
5L82 -25355056 111326 -25363350 191877
5R00 -25404003 -444435 -25475421 -966791 -25416879 -471218 -25482749 -701223
5R01 -25365699 65378 -25392615 -444763 -25380148 39538 -25409110 -458894
5R02 -25457234 -463145 -25487049 -972535 -25470200 -458617 -25503065 -986719
5R10 -25382749 -433678 -25455226 -401197 -25395474 -460238 -25476722 -650963
5R11 -25362888 115688 -25388930 -438550 -25358392 295265 -25405000 -453313
5R12 -25428217 -205451 -25482721 -965104 -25441279 -238268 -25499385 -979573
5R20 -25269317 1158759 -25295042 945937
5R21 -25301050 -343096 -25315356 -409401
5R22 -25355999 -797132 -25370419 -868416
5R30 -25455226 -401197 -25476722 -650963
5R31 -25388930 -438550 -25405000 -453313
5R32 -25482721 -965104 -25499385 -979573
5R40 -25475421 -966791 -25482749 -701223
5R41 -25392615 -444763 -25409110 -458894
5R42 -25487049 -972535 -25503065 -986719
5R50 -25404474 -444533 -25419916 -471235
5R51 -25366797 65325 -25383878 39555
5R52 -25460378 -463202 -25474539 -497548
5R60 -25412982 -432804 -25428945 -459250
5R61 -25371025 95356 -25381718 290785
5R62 -25434659 -92654 -25447190 33185
5R70 -25405063 -444511 -25420303 -471220
5R71 -25366832 65329 -25383690 39554
5R72 -25460348 -463197 -25474362 -496015
5R80 -25414440 -432750 -25430177 -459203
5R81 -25370115 102391 -25381108 290788
5R82 -25433480 -54076 -25446325 52723
6C00 -28693228 -125179 -28762835 -706470 -28715151 -264493 -28781524 -858967
6C01 -28562660 1504710 -28630645 1321257 -28609859 1163278 -28642515 1601562
6C02 -28696733 261997 -28764177 -323748 -28721360 51994 -28777220 -320912
6C10 -28655915 89217 -28723682 78949 -28677398 -43536 -28738480 60957
6C11 -28524415 1710106 -28618750 1565484 -28577069 1292730 -28627343 1774021
6C12 -28663022 392858 -28733260 254239 -28687891 153569 -28754021 134135
6C20 -28416790 2027374 -28462063 1811970
6C21 -28450038 1316564 -28484908 1629796
6C22 -28571778 142046 -28586143 53781
6C30 -28723682 78949 -28738480 60957
6C31 -28618750 1565484 -28627343 1774021
6C32 -28733260 254239 -28754021 134135
6C40 -28762835 -706470 -28781524 -858967
6C41 -28630645 1321257 -28642515 1601562
6C42 -28764177 -323748 -28777220 -320912
6C70 -28709415 -326136 -28728119 -405247
6C71 -28587231 1318404 -28619838 1120975
6C72 -28721758 78032 -28737222 -65320
6C80 -28640738 474993 -28663886 338946
6C81 -28534952 1672022 -28574120 1455714
6C82 -28656845 760177 -28692107 199620
7L -25902782 238554
7R -26156480 -2016580
8C -26792868 -7759
~~~

**Reproduction of (26).** For an A key use $e=.0751$ and the indicated knot. Loop over the three lines and all their pairs. For $m=0$ use $u_3=.124$; for $m>0$ check both $0,.124$. In H check both $.0751,.195$ for each $D$ endpoint. For each such column:

1. Use (22) for $a=0,1$, first with the least allowed $u_3$ for $c_*$ (zero chord in H), then the current $u_3$ for $L$ and for the maxima above. In each case use the indicated branch throughout including the subtraction $\delta_j$ in (26).
2. Compute $s,\theta$ and both $v_{0,t}$, $v_{1,t}=P_F$. For each symbol compute $V_{uPW}$ at the four binary pairs, then both $T_{uP}$, $t_u,Z_u,C_u$ and subtract $L$.
3. For each trial, endpoint and branch group (combine H endpoints within trial) take the minimum separately for each symbol. Below are floors at scale $10^8$: for printed integer $q$ the scaled minimum is in $[q,q+1]$. Use the minimum of lower ends and minimum of upper ends to check these enclosures.

~~~
group columns u0 u1 u2 u3
0L0 18 1205 4625459 282065 1209
0L1 18 3949 4632649 403668 3932
0L7 27 1205 4625459 282119 1209
0L8 27 3950 4632649 402170 3935
0R0 18 722352 5359251 260612 260602
0R1 18 773764 5390820 341461 341485
0R5 27 736254 5373702 262517 262515
0R6 27 790501 5410206 349094 349077
0R7 27 785263 5418214 313349 313352
0R8 27 839469 5453355 399880 399898
1L0 18 378211 1942222 379829 378203
1L1 18 388060 1977068 388058 388040
1L5 27 403729 2147155 407233 403734
1L6 27 416411 2142821 417269 416416
1L7 27 448002 2185141 448195 448018
1L8 27 460626 2180734 461357 460636
1R0 18 19019 1441837 26778 19000
1R1 18 48469 1436849 58199 48450
1R5 27 193393 2067160 129861 129868
1R6 27 236568 2136093 227070 227071
1R7 27 248904 2118523 187969 187980
1R8 27 292013 2186456 285100 285116
2L0 18 27363 722145 150299 27356
2L1 18 42492 705955 259349 42478
2L2 9 505624 676497 1135794 505631
2L3 9 708253 1777060 636934 4100510
2L4 9 662991 1762001 550186 3988111
2L5 27 53277 734638 155926 53258
2L6 27 81092 739579 272426 81104
2L7 27 107894 782734 213644 107892
2L8 27 133531 788647 331760 133515
2R0 18 31455 911254 1180 1197
2R1 18 119054 936633 100079 100081
2R2 9 361151 768056 867795 361166
2R3 9 132169 935443 98866 98896
2R4 9 79992 912466 2413 2403
2R5 27 87746 1080560 87745 87754
2R6 27 153990 1091491 179185 153995
2R7 27 151940 1122017 151940 151947
2R8 27 216511 1147368 244348 216515
3L0 18 1189 34892 4915 1200
3L1 18 31582 31579 37757 31787
3L2 9 57824 57824 613468 2316374
3L3 9 31531 125470 35824 249184
3L4 9 2326 53110 6095 2319
3L5 27 34424 39065 177176 34406
3L6 27 72745 72744 320350 73216
3L7 27 96294 96682 242042 96285
3L8 27 133030 133030 390059 133034
3R0 18 1197 296905 1196 1184
3R1 18 53102 236995 58084 53109
3R2 9 276911 276911 785217 1166553
3R3 9 147410 496819 52650 351476
3R4 9 85711 404971 4453 4372
3R5 27 29786 401344 29787 29775
3R6 27 99863 281599 154132 99849
3R7 27 111719 466822 111718 111730
3R8 27 180488 359956 237158 180490
4L0 18 1199 1198 2495 8219
4L1 18 24208 24209 40100 24218
4L2 9 162348 162348 623546 3281785
4L3 9 146469 216184 34625 21043
4L4 9 114037 205493 5756 11413
4L5 27 50889 50888 62527 50944
4L6 27 78010 78011 202972 425718
4L7 27 130096 130093 141847 130149
4L8 27 157157 157155 286115 541138
4R0 18 1195 166543 1193 1190
4R1 18 90795 90997 116383 90807
4R2 9 1890679 1890678 2308166 3771648
4R3 9 223360 404782 114588 87838
4R4 9 172591 397183 4857 4810
4R5 27 39939 217105 10368 10376
4R6 27 146784 146787 148302 146778
4R7 27 135729 310594 108816 108825
4R8 27 243250 251224 246819 243242
5L0 18 4106 1196 1196 1050822
5L1 18 31032 31033 64144 1744428
5L2 9 1787107 1787106 2118023 6288803
5L3 9 223937 233169 60130 1741000
5L4 9 207271 149759 32461 1054252
5L5 27 47603 42986 42986 1181826
5L6 27 95559 95558 113334 2296007
5L7 27 143187 138869 138868 1299384
5L8 27 190730 190731 207042 2402619
5R0 18 97933 57551 1194 1197
5R1 18 155202 150699 132375 132394
5R2 9 7858048 7858045 8129197 10402772
5R3 9 427658 563260 129913 129963
5R4 9 349159 525916 3679 3729
5R5 27 165736 155901 8585 8585
5R6 27 247494 228858 228857 228864
5R7 27 291982 280686 136442 136440
5R8 27 372461 355604 355607 355592
6C0 18 40968 40968 40968 41088
6C1 18 55609 55610 55609 55612
6C2 9 6992271 6992272 6992271 11523489
6C3 9 111714 474839 111714 53140
6C4 9 41380 349333 41380 41403
6C7 27 413360 413367 413360 654627
6C8 27 429535 429534 429535 1457904
7 4 31650 420383 31650 31662
8C 2 2748306 2748309 2748306 7739835
~~~
These are $26\cdot18+27\cdot9+48\cdot27+4+2=2013$ columns and 8052 comparisons. Every margin is above $.00001>2^{-35}+10^{-10}$. This proves (8), including mesh and window errors.
