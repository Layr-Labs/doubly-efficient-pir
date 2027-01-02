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
In (17), $M_P$ alone permits the cap since $A=1$ forces $P=1$, giving $\log M_P\le\ell/2+o(\ell)$. In the other term use $\limsup\ell^{-1}\log(M_Z M_P)\le H(P,Z\mid A,U)\le E_0+f_0-\mathcal B$ by conditioning. Subtract from capacity allowing the limiting mesh. The multiplier $\lambda$ for this inequality is chosen in §§3.7–3.9. It is zero near the cap.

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

**Continuation.** Put $l=\lambda_2,m=\lambda_3$. Use (6). For A trials 0–5 use $\theta_s=0$ on $[0,.064]$ and $\theta_s=.0015$ on $[.064,.0751]$, in each case for the entire closed interval. The cap trial 6 uses $\theta_s=0$ on all of $[0,.0751]$. This is a fixed choice for each interval before taking corners or averaging. In H take $(p,\tau)=(0,1)$. In both bands use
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
 Y_0=2^{oU_3+a\tau},\qquad Y_1=2^{oF} .
$$
At zero the selected origin costs $U_3$, and its partner tests zero outside the width product. At one the selected partner tests one. For ordinary quartets at stage three the earlier O formula applies with $l,F,C_2,P_F$ replaced simultaneously by $m,\tau,U_3,F$. The same partner tests work, and the origin has the same two possible prices as a pair origin. Thus selection and block suffice for the flagged bank counts even in a block with both sizes.

To justify the convention for both sizes, each stage-three origin bank has at most $.131\ell+1$ rows since $D\ge.09$ and $(.876-.09)/6=.131$. A vanishing argument has ratio at most $(4/3)$ per row by (R) at prices $1,\tau$. At fixed inherited input, for the first $j\ge1$ arguments to vanish, all $m_3$ source inputs and the group inputs in earlier blocks must vanish. Bound the stage-3 sum on the event of exactly $j$ initial vanishing arguments relative to the independent fair calculation (including a fair chain):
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

In the mixed ordinary layout apply the same argument with the second (K) to the new full tag, at each fixed entering history. Put $Z^o_0=\log\operatorname{avg}_zY_z$, $Z^o_1=\log\max_zY_z$ for each size with its own uniform displacement. Use the sum of bounds (21) with $Z_i,i$ replaced by $Z^o_a,a$ for $a=0,1$. The index $a$ is common to the whole list of groups. The uniform term factors over all groups, and the exceptional term multiplies maxima for **both** sizes with just one factor $2^{-d}$. **Two stages, one factor per exceptional stage.** To see exactly which factors multiply, fix a complete entering history for stage three, including the previous tag, the guessed discrepancies, the entering flag pattern and the chosen permutations. In particular the earlier inherited output is fixed on the raw side even when it remains a free coordinate of the graph layout. It specifies the input offsets for the new selector. It does not specify the increment of the new graph. After (F) for this history, enlargement by positivity gives the full new tag sum as above. In its normalized average the new inherited increment is uniform on $d$ bits. The single joint (K) bound for $M'$ is simultaneous for every entering pattern, so the new exceptional term costs $S(h)2^{-d}$ times its product of maxima, uniformly over those histories. The ordinary term costs $S(h)$ times its product of averages. One can sum both positive upper bounds.

Insert these continuation bounds before applying (F) and (21) at stage two. On the released branch the earlier displacement type is itself exceptional, supplying its own $S(h)2^{-d}$ by (K) for $M$. The two exceptional restrictions thus produce $S(h)^2 2^{-2d}$ together, by nested summation. This uses no independence of private histories or random matrix choices. The new exceptional alternative has index $j=2$ in §3.7. Its discount enters $-\delta_2$ in addition to $-iD$ from the earlier stage. The cap correction weakens $\delta_2$ by $.001$. A pair list and a quartet list in the same stage share one type and receive only one discount in total.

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
up to the established mesh. The source still contributes at most $e(.124-u_3)x$. Apply the pair excess at $z$ and the quartet excess at $z_4$; they need not be equal. The quartet deduction uses exactly one spare split and adds no stage-two width transfers. The joint type bound continues to apply the stage-three inherited-axis discount only once.

For the pairs use the following excesses per group. Write $A_{oa}=Z^{o}_0(o,a)-(o+a)F$ for flags $o,a$. For independent density $z$ the average excess over $F$ per flag in the first type bound is
$$
 z(q_o+q'_o z),\qquad q_o=A_{10}+A_{01},\qquad q'_o=A_{11}-q_o .
$$
By §3.9, $0<q'_o<.027$, $q_o+.30q'_o<.1454$. Hence the excess is at most $.1454z+.027(z-.30)_+$, by splitting at $.30$ and using $z\le1$. The second type bound has excess $z(U_3+\tau-2F)\le .528z$ before its discount. For the quartets let $A(W)=Z^o_0(W)-|W|F$ on flag mask $W$. Form
$$
 d_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}A(W),\qquad t=0,1,2,3 .
$$
For independent quartet density $z_4$ the first term's mean excess per quartet is $z_4\mathbb E d_t$, $t\sim\operatorname{Bin}(3,z_4)$. Record the first entry, repeatedly replacing neighbors $u,v$ by $.70u+.30v$ and recording the new first entry. The argument below for stage two, now with cutoff $.30$, bounds this excess by
$$
 R_*z_4+.017(z_4-.30)_+,\qquad R_*=\begin{cases}.0712&m=0,\\ .0762&m>0.\end{cases}
$$
Indeed §3.9 bounds the recorded entries by $R_*$ and the derivative of $\mathbb E d_t$ in magnitude by $.017$. The second term's mean excess is $z_4(U_3+3\tau-4F)\le1.055z_4$ since all flagged partners can survive at displacement zero.

Apply the permutation bounds to both lists. For the first type term take **four** branches because $z$ and $z_4$ may differ. Use $(p_2,p_4)=(0,0),(1,1),(1,0),(0,1)$ at $j=0,1,3,4$ respectively and put
$$
 Q_j=.1454+.027p_2,\qquad R_j=R_*+.017p_4,\qquad
 \delta_j=.0081p_2 b_2+.0051p_4 b_4.
$$
For the second type term use $j=2$ only, with $Q_2=.528$, $R_2=1.055$, $\delta_2=D$ (reduce $\delta_2$ by $.001$ in the cap trial for the density allowance below). In all five cases take
$$
 H_j=\Delta(.124-u_3)+(b_2-\omega_i/2)Q_j+(b_4-\omega_4/4)R_j,\quad
 \sigma_j=F+eH_j/n,\qquad P_A=\Phi_l(F+Q_j/2),\quad P_M=\Phi_l(F+R_j/4).
$$
Here $Q_2/2=.264>.26375=R_2/4$, and on every other branch $Q_j/2>R_j/4>0$,
so $C_2\ge P_A\ge P_M\ge P_F$. The four-branch estimate also covers $z\ne z_4$.
Indeed the two excesses, before discounts, contribute $eb_2Q_jz+eb_4R_jz_4$. Substituting the two displayed density identities gives exactly
$$Q_jJ'_2/2+R_jJ'_4/4+e[(b_2-\omega_i/2)Q_j+(b_4-\omega_4/4)R_j]x.$$
Adding the source charge and retaining the two preferred terms separately gives
$$
 FW+Q_jJ'_2/2+R_jJ'_4/4+e(H_jx-\delta_j).
$$
The stage-two preferred list after retention consists of the deferred positions followed by the spares. The last $\omega_4$ fraction per $\ell$ is quartet-bound. The preceding $\omega_i$ fraction is pair-bound. Apply (R) to these portions separately, with prices $P_A$ for the pair-bound portion and $P_M$ for the quartet-bound portion. In the nested formula below, $s+\omega_i=1-\omega_4$ ends the portion with price at least $P_A$. For controlled pairs abbreviate $\delta_j=.101bj\xi$, and in H use $\delta_0=0$.

**Stage-two quartets.** Per status and term of (21) form
$$
 c_t=\frac4{t+1}\operatorname{avg}_{|W|=t+1}Z_i(W),\quad 0\le t<4 .
$$
Record the first entry and replace adjacent $u,v$ by $.46u+.54v$ until empty. Use the largest recorded value as $K_i,V_i,O_i$ for K,U,O respectively. Standardization permutes masks and displacements, preserving controlled low-bit pairs.

At independent density $\beta$ the mean is $\beta\mathbb E c_t$, $t\sim\operatorname{Bin}(3,\beta)$ by expansion. For $\beta\le.54$ keep trials independently with probability $\beta/.54$, then succeed with probability $.54$. Each kept count gives its recorded entry. Differentiation bounds the derivative of $\mathbb E c_t$ in magnitude by $3\max|c_{t+1}-c_t|<.15$ throughout by §3.9. Allow $.6165\cdot.15e(\beta-.54)_+$ since $\kappa\le.6165$. The permutation transfers these estimates up to mesh.

Write $x_-=\min(x_1,x_2)$ and $x_+=\max(x_1,x_2)$. For U fraction $a$ among controls (18) gives $e\kappa_C a\le2e\kappa_C x_-+1/Q_0$, also at limiting ties. Charge at $2x_-$ by $V_i\ge K_i$ without dividing the error. Put
$$
 A_{a,j}=\frac{n\Phi_l(\sigma_j)+e[\kappa_C((1-a)K_i+aV_i)+(\kappa-\kappa_C)O_i]}N. \tag{22}
$$
Pool cost with branch subtraction is $N\beta A_{2x_-,j}-ieD-e\delta_j$ plus the stated errors. In H set $A_a=P_F$.

**First take the deferral endpoints.** We take a maximum in $u_2$ before adding any multiple of the slack in (19). This order allows a different first-width multiplier $\lambda$ at each endpoint. Here is the precise argument. Fix the initial law including pool density $\beta$, the values $e,D$, the branches $i,j$, both later multipliers $l,m$, and $u_3$. All raw counts have already been bounded per profile, with the indicated continuation estimates summed by positivity. In particular no change to the physical layout or width selection is made at this step.

The nonpool charge at this point is the nested prefix expression under **Prefixes** below. Apart from affine terms and constants, the $u_2$ dependence in the combined estimate is
$$
 N\beta A_{2x_-,j}
 +2e(P_A-P_M)T(s+\omega_i)+2e(C_2-P_A)T(s).
$$
The density error $.6165\cdot.15e(\beta-.54)_+$ is independent of $u_2$. The two arguments of $T$ are affine in $u_2$, and $T$ is convex with nonnegative premiums. At fixed $D$ the function $H_j$ is affine in $u_2$, while $n$ and all group sizes in (22) are fixed. Hence $N\beta A_{2x_-,j}$ is convex in $u_2$ by convexity of $\Phi_l$. For $l=\beta_2$ take the larger of the two upper estimates at $0,.075$ in band A. For $l=0$ only $.075$ is needed by (20) within the mesh. Band H has only zero deferral. These are analytical endpoints and need not be attained by the profile.

Crucially, (19) uses only first-stage quantities and still holds at both endpoints with the same law, $D$ and $e$. Add its slack separately at each endpoint, then optimize the density as below. In particular we never interpolate two values of $\lambda$ multiplied by a varying slack. The choice of $\lambda$ may depend on the branch, the fixed multipliers and the endpoint just taken. It is constant on each remaining interval of $D$ specified in §3.9, for all $e,u_3$ in that trial. This choice takes place after the full-tag averages and does not change their laws.

**Density and branch.** Add $e\lambda$ times (19) slack. Bound $\beta A_{a,j}-(1+\lambda)I_0(\beta)$ by $\Phi_\lambda(A_{a,j})$. In A except for $j=2$ at the cap, $A_{a,j}/(1+\lambda)<.226$ by corners: for $j\ne2$ even $A_{a,j}<.226$, and for $j=2$ outside the cap $A_{a,2}<.25$ and $\lambda>.32$. Thus the optimizer is below $.53915$. For $\beta>.54$ the unused rate by $I_0''\ge4/\ln2$ is at least $2N(\beta-.53915)^2/\ln2$. This pays the density error since $N>10e$ and $(\beta-.53915)^2\ge.0034(\beta-.54)$.

For $j=2$ at the cap, $A_{a,2}<.25$ gives optimizer below $.544$ since $(.544/.456)^4>2$. Split $(\beta-.54)_+\le .005+(\beta-.545)_+$. The constant costs at most $.005\cdot.6165\cdot.15e<.001e$, included in $\delta_2$. The rest is covered as above using $(\beta-.544)^2\ge .004(\beta-.545)$ for $\beta>.545$.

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

**Remaining corners.** After taking $u_2$ as above, fix law, trial, branches and multipliers. Use both endpoints in each A interval specified in §3.6, including both estimates at $.064$, and $.0751,.195$ in H. In A take $(\lambda_t,u_t)$ among $(0,a_t),(\beta_t,0),(\beta_t,a_t)$. Split $D$ at every knot of (4) in A and at the extra interior points specified in §3.9 where applicable. Fix $\lambda$ over each piece. Use the layout of the piece's interior, taking both closed comparisons at the switch knot (including limits from below). For each choice of $l,m$ keep the same continuation price, intercept $C_*$ and family of price tables $(\mathcal D_a)_{a\in I_{2d}}$ throughout that piece including both endpoints, as specified in §3.9.

On each such piece $\kappa,\rho,\omega_4,\kappa_C$ are independently affine by their tabulated interpolation; in particular there is **no** remaining pointwise minimum in the definition of $\kappa_C$. The expressions for $\omega$ and $C/\ell$ change only at $.068$, a listed knot, and the mixed-layout decision changes only at $.09$, also a listed knot. With $i,j,u_2$ fixed, the controlled-pool $F_s$, the mixed-pool $F_s,F_{s,2},F_{s,4}$, and all of $n,\kappa-\kappa_C,s,\omega_i,b_2,b_4$ are affine in $D$. Consequently $n,eH_j$ are separately affine in $e,u_3$ and jointly affine in $(D,u_2)$, including across the entire interval $[.068,.09]$. Thus $NA_{a,j}$ is convex in each block by perspective; the tabulated interpolated schedule itself, rather than an unproved interpolation of a minimum, enters this perspective. Check $A_1,\sigma_j$ upper bounds at corners by clearing $N,n$. At zero they tend to $P_F,F$.

The increasing perspective $N\Phi_\lambda(A_a)$ and fixed chord preserve convexity. Both variable $T$ terms are convex across $.5$ since $x_+\ge x_-$. Remaining terms minus the **single line** $C_*+e(\max_a\mathbb E\mathcal D_a(A,U)-\epsilon_0)$ are affine per block. We only pass to (8) after the comparison with that line, by (H) and the interpolation in §3.9. Thus corners suffice regardless of feasibility. In particular for trials 0–5 on $[.064,.0751]$ the choice $p=.9985$ is fixed in both endpoint comparisons. The chord uses a fixed weight $2x_-$ on one endpoint and $1-2x_-$ on the other in the perspective argument, so it need not have the same numerical slope at both width corners. At a fixed law of $(A,U)$ and fixed key $dLM$, all alternatives $a$ of the shifted table have the same intercept. Here the price index $a$ is separate from the control fraction in (22). The maximum of the table **means** depends on the law and key alone. It is constant in the corner variables, so subtracting this one affine line preserves each convexity argument. To prove the comparison at a corner we may use any one alternative there, since its mean is bounded by this common slope. Different corners can therefore have different witnesses, even across the common boundary. We never interpolate a maximum with different intercepts. The adaptive stop changes only the terminal price. The control ratios (U) are checked again at the new price. The noncontrol and vanishing-argument bounds still use the original $c=\log(3/2)$, since $\tau\le1$. At zero the rate is bounded by $\Phi_\lambda(P_F)+2^{-25}<C_*$ including the cap trial by §3.9.

At corners raise $T(v)$ to $x_1\min(v,.5)+x_2(v-.5)_+$, by ordering, and raise $x_-$ to $x_1$ in the chord. Use $c_*$ equal to $c'$ at the current positive corner width and least allowed $u_3$ since $A_a$ decreases in $u_3$. In H use zero. By corners $0\le s+\omega_i\le1$ in A ($\ge.366$ for controlled pairs). With $\theta=\min(1,2s)$, $\theta'=\min(1,2s+2\omega_i)$ (use $\omega_i=0$ in H), put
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

Near the cap use its endpoint at $\lambda=0$ with its $p$ throughout. In A $\omega$ is constant there. Both partials of $z\Phi_l(F+w/z)$ have magnitude at most one for $z=n,w=eH_j$ by $0\le F+w/z<1$. The last slope of $\kappa_C$ has magnitude $69098349/32440000<2.2$. The last slopes of $\kappa,\rho$ are $36664299/32440000<r=1.2$ and $-53000/32440$ of magnitude below $1.7$; the overflow slope has magnitude $27950/32440<.9$. The total absolute $D$ slope is at most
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
This absorbs $W$ given $U,P$ since $q$ is balanced. Use the alternative specified for this corner in the ledger. Suppressing its index, for table $\mathcal D$ take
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
A margin exceeding $\epsilon_0+2^{-35}+10^{-10}$ suffices by (H). Indeed the positive-corner estimate includes $2^{-25}$ in $L$, and multiplying the remaining margin by $e$ pays the common slope decrease $\epsilon_0$ and the cap and window losses. Each ledger row uses its printed $a$ for the whole comparison. Its conclusion with that individual slope implies the common-line bound of §3.7, since $e$ is nonnegative. At zero width all the alternatives have the same intercept. The ledger choices concern only these inequalities and never direct the protocol.

## 3.9. Finite certificate

Use §8 intervals. For $r>0$ use $Y+r\log(1+2^{(X-Y)/r})$ for $\mathcal L_r(X,Y)$. Absolute exponent is below $34$, so $|x|\ln 2/4<8$. All trial constants below are for the proof, not searches by the protocol.

Trials 0–5 take successive closed intervals of (4); trial 6 prices the A cap. Use 7 on $[0,.5]$ in H and 8 at its cap. Within $2^{-41}$ of either cap use its cap trial with the endpoint allowance of §3.7. Use the default multiplier below unless the override table at the end of this section applies. Each resulting trial fixes its multiplier after taking the $u_2$ endpoint and before taking any remaining corners. In trials 0–5 use $(\beta_2,\beta_3,\xi)=(.181798,.074877,.288)$; in trial 6 use $(.208,.075506,.297)$. The column $d$ selects one of two families (not an axis length). Use the cap parameters throughout the cap neighborhood.

~~~
trial d lambda
0 0 0.883761300
1 0 0.515000000
2 0 0.443842610
3 0 0.368997681
4 0 0.348764560
5 0 0.322750640
6 1 0.000000000
7 1 0.105800000
8 1 0.000000000
~~~

**Interpolated prices.** In A use key $dLM$ with $L=\mathbf1_{l>0}$ and $M=\mathbf1_{m>0}$, distinct from the left endpoint label below. In H use key 111 for the line only (not for the multipliers). Use the listed intercept $C_*$ and shift $\delta$, both in $10^{-8}$ units, and take $\mathcal D_a=\mathcal D^{(2d,a)}+\delta-\delta_{d00}$ for every $a\in I_{2d}$ entrywise. In particular the two end keys $d00,d11$ are exactly the price tables at $2d,2d+1$ with the corresponding intercepts in (8), for every alternative of §4.4.

~~~
dLM intercept shift
000 8685429 1001000
001 8626947 1967793
010 8613965 2182427
011 8555829 3143700
100 8746300 0
101 8686268 996897
110 8667676 1305638
111 8608700 2285000
~~~
For each key let $w=(C_{2d}-C_*)/(C_{2d}-C_{2d+1})$ using (8). Direct cross multiplication gives $0\le w\le1$ and $\delta-\delta_{d00}\le w(\delta_{d11}-\delta_{d00})$. For each alternative the two end tables differ by the same constant in every entry, independent of the alternative. Apply the interpolation to the one alternative maximizing the mean at the fixed law. Thus $C_*+e(\max_a\mathbb E\mathcal D_a-\epsilon_0)$ is bounded by the convex combination of the two end lines using their respective maximum means with the same $\epsilon_0$ subtracted from both slopes. This comparison is made after bounding every corner at the fixed key. By (H) this is at most $B(e)+10^{-10}e$ on the selected window, including when using the flat predictor. For raw-side enumeration we can use the same conclusion on **every** table admitted by the (H) filter. No maximum of lines is subtracted inside the corner calculation.

**Local calculations.** For each A key $dLM$ loop over 16 masks (origin low) and $a=0,\ldots,7$. For K,U evaluate forms $(8,1,3,7),(15,1,2,4)$ on $a,a\mathbin{\rm xor}1,a+8$ with high bit the chain test and selection fixed at $s_E(a)$. Form (U), average adjacent pairs of $2^{V_a}$, then take logs of the average and maximum. For O use §3.6. Build each four-entry $c$ vector by mask weight and take the largest first entry under the reductions of §3.7. Similarly use forms $(3,1)$ on $a,a\mathbin{\rm xor}1,a+2$ for controlled pairs, $a=0,1$; average $2^{V_a}$ before the log. In the local tables, prefix the key by L for the first interval (or cap), R for the second interval. Use R also at its right endpoint. The tables here give floors in units $10^{-5}$. The two slope columns are for $q,d_0$, and amp is $q'+d_0(\xi)+d_0'$.

~~~
dLM F K0 K1 V0 V1 O0 O1 maxU max3diff
L000 32192 80222 96653 84293 129803 79637 155074 105263 12126
L001 31990 79804 96220 83885 129249 79220 154466 105232 12036
L010 32192 79718 95776 83468 128381 79149 153807 100714 11944
L011 31990 79301 95344 83059 127825 78734 153199 100684 11855
L100 32192 80222 96653 84293 129803 79637 155074 105263 12126
L101 31988 79801 96217 83882 129245 79217 154462 105231 12035
L110 32192 79657 95671 83367 128207 79091 153654 100150 11922
L111 31988 79237 95235 82955 127646 78672 153041 100120 11833
R000 32230 80299 96733 84368 129905 79714 155186 105268 12143
R001 32027 79880 96299 83960 129350 79296 154577 105237 12053
R010 32230 79795 95856 83543 128484 79226 153919 100720 11961
R011 32027 79377 95423 83134 127927 78809 153310 100689 11872
~~~
Here maxU bounds (U) by its floor plus one unit, and max3diff likewise for $3\max|c_{t+1}-c_t|$ across all six vectors. The columns give $V_i\ge K_i$.

~~~
dLM p C2 U3 Q R PA amp maxU slopeQ slopeD
L000 100000 58496 58496 14499 1555 33128 9840 109090 2599 1839
L001 100000 58496 57924 14490 1529 32768 9736 107026 2563 1862
L010 100000 57228 58496 14499 1555 32656 9840 109090 2599 1839
L011 100000 57228 57924 14490 1529 32305 9736 107026 2563 1862
L100 100000 58496 58496 14522 1609 33160 9857 109090 2599 1839
L101 100000 58496 57920 14513 1582 32797 9752 107010 2563 1862
L110 100000 57076 58496 14522 1609 32631 9857 109090 2599 1839
L111 100000 57076 57920 14513 1582 32278 9752 107010 2563 1862
R000 99850 58496 58496 14478 1553 33127 9838 109099 2598 1845
R001 99850 58496 57924 14470 1527 32767 9735 107035 2562 1867
R010 99850 57228 58496 14478 1553 32655 9838 109099 2598 1845
R011 99850 57228 57924 14470 1527 32304 9735 107035 2562 1867
~~~
For ordinary pairs, with rows L0,L1,C1,R0,R1 indicating $(\theta_s,m)=(0,0),(0,.074877),(0,.075506),(.0015,0),(.0015,.074877)$, these are floors in units $10^{-8}$ from the two factors in §3.6. Also $F+.528/2<1$.
~~~
case q_o slope at30 peak
L0 13750352 2599520 14530208 52606881
L1 13751971 2563594 14521050 52440769
C1 13751979 2563312 14520973 52439459
R0 13729977 2598546 14509541 52594423
R1 13732274 2562623 14501061 52429158
~~~
Here at30 means $q_o+.30q'_o$ and peak means $U_3+\tau-2F$.

For ordinary quartets at stage three use the same $m$ order and scale. The next columns after the four $d_t$ are $3\max|d_{t+1}-d_t|$, the largest recorded entry at cutoff $.30$ and $U_3+3\tau-4F$.
~~~
case d0 d1 d2 d3 derivative record peak4
L0 7038932 7038932 7313470 7860983 1642539 7113015 105213762
L1 7541591 7541591 7812125 8351675 1618651 7614594 105452930
C1 7545520 7545520 7816022 8355510 1618463 7618515 105454790
R0 7028260 7028260 7302959 7850794 1643503 7102387 105251102
R1 7532329 7532329 7803021 8342887 1619597 7605375 105491964
~~~

For controlled pairs the intercepts are $Q-\xi q'$ and $R/\xi-\xi d_0'$, both positive. In particular $Q+.101<1$ and $F+(Q+.101)/2\le U_3+R\le1$, so the prefix prices are ordered. The optimizer at $.226$ for zero multiplier is below $.53915$. For clarity, the needed finite bounds on $A_1$ and $\sigma$ are in certificate.md. For $e=0$, these are upper endpoints for $10^9(\Phi_\lambda(P_F)+2^{-25})$, ordered by column $0,\ldots,6$ and row $LM=00,01,10,11$.
~~~
86290395 86613459 86694778 86789425 86816814 86853257 87462872
85710153 86028955 86109201 86202600 86229627 86265590 86862510
85581997 85899861 85979871 86072995 86099943 86135800 86648778
85010738 85324438 85403401 85495306 85521900 85557288 86058954
~~~
Each default value is strictly below the corresponding intercept in the same units. The last column of the override table below verifies the additional zero-width tests. The two ledgers supply $b_*,\gamma$ directly in signed units of $10^{-10}$, with the shift already included. In H use $l=m=u_2=u_3=i=j=0$, $F=C_2=U_3=\log(3/2)$, $P_F=P_A=P_M=A_0=\log(5/4)$ and line 111 for $C_*,\mathcal D$. Then $s=1-D$, $v_{0,1}=C_2$ and $v_{0,2}=P_F+(1-2D)(C_2-P_F)$.

**Corner data.** A group name gives trial, endpoint L, X, Y, R or cap C, then $j$. In trials 0–1 and on $i=0$ use controlled pairs. Use the mixed layout otherwise in A. Positions $0,1,2$ stand for $(l,u_2)=(0,.075),(\beta_2,0),(\beta_2,.075)$. The code $2M+i$ selects the multiplier $m=M\beta_3$ and release flag $i$. For $j=0,1$ all codes occur. For $j=2,3,4$ only codes 1 and 3 occur. For H the group is 7 or 8C and the ledger supplies $D,e$.

**Reproduction of (26).** For an A key use the indicated endpoint and multiplier, including the overrides below. The ledger prefixes L,R,T,C mean respectively $(e,\theta_s)=(.064,0),(.064,.0015),(.0751,.0015),(.0751,0)$. The first three apply to trials 0–5 and C applies to trial 6. Loop over the ledger rows in the group. For $m=0$ use $u_3=.124$; for $m>0$ check both $0,.124$. In H check both $.0751,.195$ for each $D$ endpoint. For each such column:

1. Use (22) for $a=0,1$, first with the least allowed $u_3$ for $c_*$ (zero chord in H), then the current $u_3$ for $L$ and for the maxima above. In each case use the indicated branch throughout including the subtraction $\delta_j$ in (26).
2. Compute $s,\theta$ and both $v_{0,t}$, $v_{1,t}=P_F$. For each symbol compute $V_{uPW}$ with $q=P\mathbin{\rm xor}W$ in **both** terms, including the auxiliary $\Phi_\lambda(v_{q,2})$, at the four binary pairs, then both $T_{uP}$, $t_u,Z_u,C_u$ and subtract $L$.
3. For each ledger record use its specified alternative at all four symbols and check all four differences $C_u-L$. The last integer is the floor of their minimum scaled by $10^8$. The ledgers have $3\cdot664+63+6=2061$ columns and $8244$ comparisons. Every margin is at least $7379\cdot10^{-8}$, which exceeds $\epsilon_0+2^{-35}+10^{-10}$. This proves (8) with the mesh and window errors.

**Multiplier overrides.** The four-digit key concatenates trial number, branch $j$, position and code $2M+i$ as defined above. It fixes $l,m,u_2,i,j$ within that trial. An unlisted key uses the default multiplier. A single entry replaces the default on the entire trial interval. For two entries, write $D=(1-x)D_L+xD_R$ using the original consecutive knots. Split at $x=.5$ for trial 3 and key `4020`, and at $x=.6$ for trial 5 (with a further split at $x=.85$ for key `5020`, written `0.328/0.3235 0.3205`, using interior labels U and V at $x=.85$). Use the first multiplier on the closed left part, with endpoints L and X, and the second on the closed right part, with endpoints Y and R (for `5020`, Y and U on $[.6,.85]$ and V and R on $[.85,1]$). X, Y, U and V evaluate the same interpolated $D,\kappa,\kappa_C,\rho,\omega_4,\omega$ by (4) with their respective multipliers. These extra comparisons introduce no physical knots. In each of L,R,T as ledger prefixes there are sixteen extra columns.

The final column gives the ceiling of $10^9(\Phi_\lambda(P_F)+2^{-25})$ at the smaller multiplier of the row (the only one if there is one), using the L prefix and its key $0LM$. This suffices for both intervals by the variational formula for $\Phi_\lambda$, decreasing in $\lambda$ at fixed argument. Every entry is below the corresponding intercept scaled by $10^9$. The same $\lambda$ is used throughout (19), the density, chord and entropy calculations for each such comparison.

~~~
key first second zero
1001 0.518 - 86610198
2003 0.44084261 - 86112759
2020 0.44084261 - 85983418
2022 0.44084261 - 85406901
2403 0.44084261 - 86112759
3000 0.371997681 - 86785433
3003 0.365997681 - 86206557
3020 0.37 0.364 86079577
3022 0.37 0.36 85507035
3203 0.371997681 - 86198661
3403 0.365997681 - 86206557
4003 0.34576456 - 86233704
4010 0.35176456 - 86095896
4020 0.343 0.335 86118742
4022 0.34 - 85533670
4201 0.35176456 - 86812701
4203 0.35176456 - 86225569
5010 0.32875064 - 86127405
5012 0.32575064 - 85553136
5020 0.328/0.3235 0.3205 86138969
5022 0.328 0.32205 85558260
~~~
