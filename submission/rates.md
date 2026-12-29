# 3 continued. Counting the raw list

Use log rates per $h$, dropping $o(1)$ slot and polynomial losses. Subsequence limits suffice by compactness and fixed finite grids and alphabets.

## 3.5. Widths and prices

With $I_0=1-H$ put
$$
 \Phi_r(g)=(1+r)\log((1+2^{g/(1+r)})/2)=\max_{0\le t\le1}(tg-(1+r)I_0(t)).
$$
Its derivative and optimizer are $1/(1+2^{-g/(1+r)})$, so prices are increasing convex and 1-Lipschitz.

Use limits $e=\ell/h,D=d/\ell,N=1-3e$, pool density $\beta$, rates $\kappa,\kappa_C,b=.4385,\omega=\min(b,877D/158)$ from (4) in A, all four zero in H. For the stage-2 branch $i$ use
$$
 \zeta=.75i(\omega-D),\quad v=\omega-iD-\zeta,\quad
 b_c=b-iD-\zeta,\quad\rho=iD+2\zeta
$$
in A, and zeros in H. These are $L,C'$, controlled and ordinary pair counts per $\ell$ respectively. The empirical law of $(A,U,P,Z)$ has balanced $A,q=P+W$ and $P\ge A$. Put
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

Bound continuations per profile. Apply (R) to (20), then (F), dropping width and multiplier restrictions by positivity but keeping legal guesses. $Q_f$ averages free tests independently. The first mean sums over full nonzero tags in the chain trial. Add tag zero with the same free average, yielding $2^\ell$ times a uniform full-tag and chain-trial average.

Each retained survivor costs one guess bit. Stage 4 includes final survivors at zero multiplier, giving $2^{\ell+o(h)}(3/2)^z$ in (6) by the chain calculation below.

**Stopping weight.** Locally put $l=\lambda_2,m=\lambda_3$. In A use $P_F=.17108$ for $\lambda>0$, $.1699251$ otherwise. Set
$$
 H_r^*(v)=(1+r)\log(2^{1+v/(1+r)}-1),\quad F=H_l^*(P_F),\quad
 \tau=H_m^*(F),\quad p=(1-\tau)/(1-c).
$$
Here $c=\log(3/2)$ and $0<p<1$ by §3.9. In H use $p=0,\tau=1$. Since $H_r^*$ inverts $\Phi_r$, use in both bands
$$
 C_2=\Phi_l(1),\quad U_3=\Phi_m(1),\quad F=\Phi_m(\tau),\quad P_F=\Phi_l(F).
$$

For fixed first trial separate stage-2 sums by width and multiplier, likewise stage-3 continuations within each. Apply (6) pointwise before (F) at stage 3, holding $p$ fixed in enlarged sums through stage 2. This needs no independence of stopping.

**Controlled groups.** At fixed inherited displacement each control input bit toggles a pair of effective choices. The low unit is fixed by every $T_x$. Before adding the guess a single quartet has a standardized word $a$ paired with $a+1$. In a shared block write $a=(a_1,a_2)$ and use $\bar a=(a_1+1,a_2+1)$, with xor on the low bits. Indeed given both standardized words, recover the control input and first two displacement bits by $T_x$ on the first word. Apply the second $T_{x'}$ and remove the control input to obtain the other three displacement bits. Thus the 32 unordered pairs of joint choices each occur once as the five displacement bits vary. A single quartet has four pairs. A controlled two-member group has the pair $0,1$ and no inherited displacement.

Use $(r,T,g_*)=(l,F,C_2)$ for quartets, $(m,\tau,U_3)$ for a controlled pair. For an effective choice $a$, keep its selections fixed. With $y=0,1$ the control flag, take (chain test, guess) events $(0,0),(0,1),(1,0)$, using standardized test inputs $a,\bar a,a$ respectively. For each event sum over entering member flags whose test is zero, charging one for a selection and $T$ for any companion. Write $A_0,A_1,A_2$ for the three sums. In a shared U block include both quartets, using one event. In a shared K block include just the first for now. Put
$$
 \begin{aligned}
 G_a&=\log(2^{A_0}+y2^{A_1})-A_2,\\
 b_a&=2^{A_0}W_0(G_a),\qquad d_a=y2^{A_1}W_0(G_a),\qquad f_a=2^{A_2}W_1(G_a).
 \end{aligned}
$$
In a shared K block multiply all three weights by the second quartet's factor, the average of $2^{A'}$ over the fair preceding physical input, with $A'$ its member charge. This factor uses the second effective word and is independent of the chain test. In K quartets only a flagged single or first origin needs a chain tangent and $G_a$ is its price in that case. For every tangent the class used in $Q_p$ fixes the price.

At each fixed guess, moving from actual to effective input permutes the two choices. Averaging fair test and input, summing the legal guesses and extracting $yg_*$ for the control, gives the factor and fixed-input ratio
$$
 Y_z=\frac{b_a+d_a+f_a+b_{\bar a}+d_{\bar a}+f_{\bar a}}{4\cdot2^{yg_*}},
 \qquad R_a=\frac{2(b_a+d_{\bar a})}{4\cdot2^{yg_*}Y_z}.               \tag{U}
$$
The ratio fixes the input corresponding to $a$ at test zero and includes its probability $1/2$. For controlled pairs write $Z_y(W)=\log Y$ at entering mask $W$ in standardized order.

**Predecessors.** After free averaging only the specified group tests use the individual physical group inputs in the charges. They use distinct preceding inputs since a first shared quartet cannot immediately precede an O group. Average them as independent fair bits, paying a factor two if the first predecessor is missing. There is no extra tag restriction on them after (F) is enlarged.

For ordinary quartets the last three forms $(1,3,4)$ give all triples once. The origin is selected at standardized symbols $0,5$ giving $000,111$. Every selected partner tests one. With origin flag $o$ and $a$ flagged partners, the fair predecessor costs $c$ at a selected flagged origin, $p_F=\Phi_0(F)$ otherwise if flagged. Each flagged partner costs $F$ at test zero. Thus the factor peaks at $000$. Correcting the two origin selections gives
$$
 \log\operatorname{avg}_z Y_z=\log(2^{(o+a)p_F}+o(1.5-2^{p_F})(1+2^{aF})/8),\qquad
 \log\max_z Y_z=oc+aF .
$$
For ordinary pairs with flags $o,a$ on origin and partner the log factors at displacement 0 and 1 are $oc+a\tau$ and $o\Phi_0(\tau)$ respectively. In fact the partner survives only at displacement zero, when the origin is selected.

**Chain.** At fixed inherited inputs the factors now separate. Only controls use their own source inputs in a member charge. Split by first input one of the reversed source, including all zero. Through it inputs are fixed with probability $1/2$ each and tests zero. The next test if present is one. Later inputs are uniform and later tests are independent fair even given inputs, by distinct free entries of that first-one column.

On fixed noncontrol inputs including their probabilities, the ratio to the fair average is at most $\Phi'_r(1)\le2/3$ by (R) since the prices are at most one, or $1/2$ on unused tests. For fixed control inputs use (U) in either orientation. A forced test one costs at most twice its fair average. There are at most $\ell+1$ prefix choices. We account for the ratios in §3.7.

**Displacement averages.** For quartets, including groups of two, use $Z_0=\log\operatorname{avg}_zY_z$, $Z_1=\log\max_z Y_z$ per mask, averaging the common low bit before either operation. Standardizing only permutes masks and pairs of choices. Keep the base type through (K). After the prefix bound the product of the fair factors is constant per base type. In the dense branch $i=0$ its mass is bounded using $S(h)|\mathcal T|2^{-m_c}$. Summing gives the product average at independent displacements. In the sparse branch $i=1$ use $S(h)2^{-d}$ and the product of maxima, summed over polynomially many types. Each branch uses its own continuation prices held fixed upon enlarging sums. Thus the two log bounds in bits up to $o(h)$ are
$$
                         \sum Z_i-id .                               \tag{21}
$$
For ordinary pairs apply the new (K) at stage 3, bounding the maximum by the sum, with mean or peak and loss $0$ or $I_d$ respectively. This bound holds for each entering history before applying (F) to stage 2.

## 3.7. Combining the charges

**Pairs in A.** Let $n=N-4e\kappa$, $x$ the surviving singleton fraction after stage 2, and $y$ the flagged fraction of controlled pair controls (zero if absent). With low mask bit for the origin, and empty charge zero, write
$$
 h_a(x)=(1-x)(Z_a(1)+Z_a(2)-2F)+x(Z_a(3)-2F),\qquad
 q=h_0,\quad d_0=h_1-h_0 .
$$
At independent density $x$ the controlled excess over $F$ per entering member flag is $x[q(x)+y d_0(x)]$ per pair. Set $\xi=.315$, $Q=q(\xi)$, $R=\xi d_0(\xi)$. We have positive increasing $q,d_0$ and $q'+d_0(\xi)+d_0'<.13$ by §3.9. Thus
$$
 x[q(x)+y d_0(x)]\le Qx+Ry+.13(x-\xi)_+.
$$
Below $\xi$ use monotonicity. Above it subtract $Qx+Ry$ and divide by $x-\xi$ to get $xq'+y(d_0(\xi)+xd_0')$.

For ordinary pairs write $Z(o,a)=\log((2^{oc+a\tau}+2^{o\Phi_0(\tau)})/2)$ and
$$
 q_0=Z(1,0)+Z(0,1)-2F,\quad q_1=Z(1,1)-Z(1,0)-Z(0,1),
 \quad Q_o=q_0+\xi q_1,\quad P_o=c+\tau-2F.
$$
Their excess is $x(q_0+xq_1)$ for the mean or $xP_o$ for the peak. As $0<q_1<.13$ the mean is bounded by $xQ_o+.13(x-\xi)_+$.

Let $J,W$ count preferred control flags and all flags at stage 3 per $h$. By the windows and permutation, up to mesh, $eb_cy=J+e(b-\omega)x$ and retained source flags per $h$ are at most $J+e(1-2b-u_3+b-\omega)x$. Charge $U_3$ there including controls, $F$ elsewhere plus pair excess. For $\Delta=U_3-F$ this costs, aside from tags, widths and $pe$,
$$
 \begin{aligned}
 & FW+(\Delta+R)J+\max_{j,r\in\{0,1\}}e[H_{jr}x-.13(b+\zeta)j\xi-irD],\\
 & H_{jr}=\Delta(1-2b-u_3)+(b-\omega)(\Delta+R)+b_c Q\\
 &\hspace{4em}+\rho[Q_o+r(P_o-Q_o)]+.13(b+\zeta)j .
 \end{aligned}
$$
Here $j$ prices the positive part and $r$ the ordinary peak, paying $I_d/h\to eiD$ in the peak term. The stage-2 profile fixes $W,J,nx$ before (F). Sum the four terms after exponentiating. Use $\sigma_{jr}=F+eH_{jr}/n$ on stage-2 singleton tests in (R), $U_3+R$ on deferred and spare sites becoming controls, $F$ on other deferred, spare and reserve sites. Unselected quartet members stay outside pivot three. Thus $P_A=\Phi_l(U_3+R)$ prices future preferred controls. In H use $i=j=r=0,P_A=P_F$ and no pair excess since $U_3=F$.

**Mask averages.** For a mask function $f$ on $b'$ bits denote its mean at independent flag density $\beta$ by $M_f(\beta)$. For each $Z_i$ of (21), $b'=4$ or $8$, set
$$
 c_t=\frac{b'}{t+1}\operatorname{avg}_{|W|=t+1}Z_i(W),\qquad 0\le t<b'.
$$
Then $M_{Z_i}(\beta)=\beta\mathbb E c_t$, $t\sim\operatorname{Bin}(b'-1,\beta)$. To bound the last expectation through $.54$, record the first entry and replace each adjacent $u,v$ by $.46u+.54v$, repeating until empty. Use the largest recorded value. Indeed one may keep trials independently with probability $\beta/.54$, then succeed with probability $.54$ on kept trials. Each kept count gives its recorded mean. Differentiating the binomial weights bounds the absolute derivative on $[0,1]$ by $(b'-1)\max|c_{t+1}-c_t|$.

Denote these upper bounds for K,U,O singles by $K_i,V_i,O_i$ and for K,U shared blocks by $K_i^*,V_i^*$. The derivative bounds are below $.15$ on singles and $.58$ on shared blocks. For a shared mask let $f(W)=\log\max(1,\max_a R_a)$, taking all joint choices. Use coefficients $\operatorname{avg}_{|W|=t}f(W)$ for $0\le t\le8$ with thinning to $.55$, giving $M_f\le.18$ up to that threshold and absolute derivative below $.81$ everywhere. This bounds the positive logs over **all** shared blocks, including any fixed prefix. The permutations transfer the independent averages up to mesh.

The fixed-prefix ratios in (U) are below $1.054$ for single quartets and $1.1$ for controlled pairs. A prefix reaching controls has already fixed every noncontrol, by reversal. At the knots of (4) and hence between them,
$$
 \begin{aligned}
 .18 b_T+b_S\log(1.054)&<a_2 c,\qquad b\log(1.1)<(1-2b)c,\\
 .58 b_T+.15(b_S+b_O)&<.14,\qquad .81 b_T<.14 .
 \end{aligned}
$$
Thus the factors $2/3$ pay the first line. Combining the two derivative errors and the prefix cost leaves at most
$$
             e[.14\beta(\beta-.54)_++ .14(\beta-.55)_+]                 \tag{23}
$$
besides mesh and vanishing terms.

**Pool charge.** Put $x_-=\min(x_1,x_2)$, $x_+=\max(x_1,x_2)$ and
$$
 B_i(a)=b_T[(1-a)K_i^*+aV_i^*]+b_S[(1-a)K_i+aV_i]+b_O O_i .
$$
The flagged premiums satisfy $V_i^*-K_i^*\ge V_i-K_i\ge0$. Charge the smaller premium on all controls and the difference on shared controls. Both are prefixes of the cheaper half, so (18) allows the substitution $a=2x_-$ for each upper count, including at limiting ties. This uses no division by a vanishing fraction. The pool cost is at most
$$
 \begin{aligned}
 &N\beta A_{2x_-,j,r}-e[iD+irD+.13(b+\zeta)j\xi]+\text{(23)},\\
 &A_{a,j,r}=(n\Phi_l(\sigma_{jr})+eB_i(a))/N .                            \tag{22}
 \end{aligned}
$$
In H use $A_{a,0,0}=P_F$ and omit (23).

**Removing the switches.** Add $e\lambda$ times (19) slack with grid loss. The density penalty becomes $-N(1+\lambda)I_0(\beta)$. Relax $\beta$ to $[0,1]$ with all other arguments fixed. In A §3.9 gives $A_{a,j,r}<.246$, $\sigma_{jr}<.383$ over the full switches. For $\beta\ge.55$ the derivative of the upper bound divided by $N$ is at most
$$
           .246-\log(.55/.45)+.1[1.46\cdot.14+.14]<0
$$
since $N>10e$. Thus keep only $\beta\le.55$. For continuous $j,r\in[0,1]$,
$$
    \beta\Phi'_l(\sigma_{jr})\le.55/(1+2^{-.383})<\xi .
$$
The $j$ derivative is therefore nonpositive. The $r$ derivative is at most $e[\rho\xi(P_o-Q_o)-iD]\le0$ since $P_o>Q_o$ and the ratio $\rho\xi(P_o-Q_o)/D$ is below $.942$ at the two positive knots. Both sides vanish at zero and the comparison is affine on each piece. This removes both switches.

Now write $A_a=A_{a,0,0}$. We have $A_a<.226$ in A. The maximizing density for $\beta A_a-(1+\lambda)I_0(\beta)$ is at most $.54-\epsilon$ where $\epsilon=.54-\Phi'_0(.226)>.000917$. At $\beta>.54$ the unused curvature gives at least $2N(\beta-.54+\epsilon)^2/\ln2$ by $I_0''\ge4/\ln2$. This pays (23) through $.55$ since $(y+\epsilon)^2\ge4\epsilon y$ and $80\epsilon/\ln2>.55\cdot.14$. Hence in both bands we may use $\Phi_\lambda(A_a)$ for the net price per $N$.

**Prefixes.** Retention then preferred controls give nested lengths $s=1-D-\kappa-u_2,s+v$ per $\ell$. Both lie in $[0,1]$ by the knots. By (18) with lower density first, a length $z$ costs at most $2eT(z)$ flags per $h$ up to mesh with $T(z)=x_-z+(x_+-x_-)(z-.5)_+$. Nonpool cost is bounded by
$$
 e[P_F\mathbb E(a'_1+a'_2)+2(P_A-P_F)T(s+v)+2(C_2-P_A)T(s)]
$$
since $C_2\ge P_A\ge P_F$. Use the chord from $a=0$ to 1 with weights $1-2x_-,2x_-$ on the density price. This gives $N\Phi_\lambda(A_0)$ plus $2ex_-c'$ where
$$
 c'=(N/e)[\Phi_\lambda(A_1)-\Phi_\lambda(A_0)]
    =(B_i(1)-B_i(0))\int_0^1\Phi'_\lambda(A_a)\,da .
$$

**Corners.** Fix law, trial, branch $i$ and multipliers. Take $e=0,e_A$ in A and $e_A,.195$ in H. In A take $(\lambda_t,u_t)$ among $(0,a_t),(\beta_t,0),(\beta_t,a_t)$. Split $D$ at $.079$ only, the common knot of (4) and $v$. Then $n,eH_{jr}$ are separately affine in $e,u_3$ and jointly affine in $(D,u_2)$. Thus $NA_{a,j,r}$ is convex in each block by perspective. Bound $A,\sigma$ at corners by clearing $N,n$. The largest switch is $j=r=1$ by the positive coefficients. At zero the limits are $P_F,F$.

The increasing perspective $N\Phi_\lambda(A_a)$ and the fixed chord preserve convexity. Both $T$ terms are convex across $.5$ since $x_+\ge x_-$. Remaining terms minus $B(e)$ are affine per block. Thus corners suffice regardless of feasibility. At zero the rate is bounded by $\Phi_\lambda(P_F)+2^{-25}<C_*$ including the cap trial by §3.9.

At corners raise $T(z)$ to $x_1\min(z,.5)+x_2(z-.5)_+$ by ordering, and raise $x_-$ to $x_1$ in the chord. Use $c_*$ equal to $c'$ at $e_A$ and least allowed $u_3$ since $A_a$ decreases in $u_3$. In H use zero. With $\theta=\min(1,2s)$ and $\psi=\min(1,2(s+v))$ put
$$
 \begin{aligned}
 v_{0,1}&=P_F+(P_A-P_F)\psi+(C_2-P_A)\theta+2c_*,\\
 v_{0,2}&=P_F+(P_A-P_F)(2(s+v)-\psi)+(C_2-P_A)(2s-\theta),\quad
 v_{1,t}=P_F .
 \end{aligned}
$$
Including (6),(20) and tags gives the maximum over corners and $i$ of
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_0+\mathbb E(a'_1v_{q,1}+a'_2v_{q,2})\\
 &\qquad -(1+\lambda)\mathcal B+\lambda(D-1.5)-iD+l u_2+m u_3]
 +N\Phi_\lambda(A_0)+2^{-25}+e2^{-35}+o(1). \tag{25}
 \end{aligned}
$$

**Meshes.** In $1/Q_0$ units use $1100+53$ for (20), 100 for prefixes, $100(128\cdot256+24\cdot16+2)$ for the first permutation and 20000 for the stage-3 windows and permutation. A mask charge or positive prefix cost uses fewer than 32 bits by (U) and the eight-member cap. In stage 3 there are at most 24 member counts with error eight at prices below eight, and window errors below ten at coefficients below three. Width slopes before the chord have magnitude below $4e$ by the nested premiums, $2x_t\le1$, $|\partial_{u_3}H_{jr}|\le1$ and explicit charges. Add $4(1100+53)$ for cap substitutions. All fit $2^{25}/Q_0$.

Near the cap use its endpoint at $\lambda=0$ with its $p$ throughout. In A, $\omega$ is then constant, $|v'|\le1$, $|H_{00}'|\le1$ by the pair prices, primes here denoting $D$ derivatives. Both partials of $z\Phi_l(F+w/z)$ have magnitude at most one for $z=n,w=eH_{00}$ since $0\le F+w/z<1$. With $r=107/99$, bound the absolute $D$ slope before the chord in units of $e$ by
$$
      4r+1+2.8|b_T'|+1.4|b_S'|+1.6|b_O'|+(2+r)+1 <32 .
$$
Here $2+r$ covers both nested premiums together. In H only the preferred premium varies, slope at most $e$. With $e2^{-41}$ for (19) this fits $e2^{-35}$.

## 3.8. Five trials

Optimizing the auxiliary test bounds sites with deficit by $\mathbb E V_{UPW}$ where
$$
 V_{uPW}=(1-W)[v_{q,1}+(r_u-1)v_{q,2}]+(2-r_u)\Phi_\lambda(v_{q,2}).
$$
Conditioning gives
$H(P,W\mid U)+\lambda E_0\le H(P\mid U)+\lambda H(P\mid A,U)+(1+\lambda)H(W\mid P,U)$.
Write $\mathcal L_r(X,Y)=r\log(2^{X/r}+2^{Y/r})$ for $r>0$, using $\max(X,Y)$ at $r=0$. By differentiation $\mathcal L_r\ge rH(t)+(1-t)X+tY$.

Fix one trial per interval before taking corners. Use trial 2 or 4 within $2^{-41}$ of the corresponding cap. The adjustments below are arithmetic bounds only. At each corner put
$$
 \begin{aligned}
 \bar v&=P_F+(P_A-P_F)(s+v)+(C_2-P_A)s,\\
 b_*&=b_0+10b_1(\bar v-.45)+100b_2(P_F-.17)+b_3 i,\\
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
 \frac{N\Phi_\lambda(A_0)+2^{-25}-C_*}{e}<C_u=-(b_*+Z_u)/2. \tag{26}
$$
A margin exceeding $2^{-35}+10^{-10}$ suffices by (H).

~~~
trial table lambda b0 b1 b2 g0 g1 g2 b3
0 0 0.87438851 -2.07386007 0.00866970 0.00851897 0.08569488 0.09286648 -0.00886741 0.00454616
1 0 0.32144502 -2.55656026 0.01666132 -0.01146710 0.24787236 0.16900765 0.03313634 0.01012373
2 1 0.00000000 -2.82790415 0.03894984 0.03800538 0.46894912 0.28354061 -0.05124175 0.01464546
3 1 0.10824638 -2.50255687 0.01911565 -0.00852057 0.24860601 0.16098335 -0.02853904 0
4 1 0.00000000 -2.49960261 0.02495565 -0.00976763 0.24932904 0.41997739 -0.01800398 0
~~~

## 3.9. Finite certificate

Use §8 intervals throughout. Compute $\mathcal L_r$ for $r>0$ by $Y+r\log(1+2^{(X-Y)/r})$. Absolute log-sum exponents are below $31.841$, so $|x|\ln2/4<8$. An inner exponent in $2^{A_j}$ is at most eight by the block size. The other local powers use absolute exponents below ten from the event definitions.

~~~
Cstar eA cap a2 a3 beta2 beta3 hinge b omegaSlope xi PF0 PF1
.087463 .0749 .178 .0745 .1225 .185 .0745 .079 .4385 877/158 .315 .1699251 .17108
~~~

The next four tables enclose each entry in $[q,q+1]10^{-4}$ for printed $q$. Digits $d,l,m$ indicate positive $\lambda,\lambda_2,\lambda_3$. Quartet prices depend only on $d,l$. Use mask bit zero for origin. Take the maxima in (U) over both orientations. To reproduce the first two tables use these loops.

* On each of 16 masks, loop over $a=0,\ldots,7$. For K,U apply the parity forms $(8,1,3,7)$ or $(15,1,2,4)$ at $a,a+1,a+8$ with xor and control test high. Keep $s_E(a)$ as the selection. Use (U) in adjacent pairs. For O use the direct formula in §3.6. Take log average and log maximum of the factors and thin their mask coefficients as in §3.7.
* On each ordered pair of masks, loop over $a,a'=0,\ldots,7$ and their simultaneous low flips. For U add the two charges at each common event before (U). For K apply (U) using the first quartet and multiply the weights by the second quartet's average over its high bit. Use all 32 pairs to get the two log prices, then use the eight-bit thinning. The suffix s means shared. LK, LU bound the positive prefix log means after thinning to $.55$. Last columns are derivative bounds for peak price coefficients and prefix means at each status. Shared mean price derivative bounds are below $.041$.

~~~
dl F K0 K1 V0 V1 O0 O1 prefK prefU
00 3219 8022 9665 8429 12980 7963 15507 9633 10526
01 3244 8023 9630 8397 12905 8016 15583 9271 10068
10 3240 8065 9709 8471 13037 8006 15569 9643 10529
11 3265 8067 9675 8439 12963 8059 15647 9280 10071
~~~
~~~
dl K0s K1s V0s V1s LK LU dK dLK dU dLU
00 16044 20924 16904 27281 294 1794 5673 5508 2984 8025
01 16098 20945 16834 27063 134 1292 5679 4989 2872 7990
10 16130 21023 16987 27396 299 1796 5715 5518 2993 8029
11 16185 21046 16919 27180 137 1295 5722 5000 2880 7994
~~~
For controlled pairs use forms $(3,1)$ with control test bit 2 at effective inputs 0 and 1, applying (U) directly for each mask. For ordinary pairs use $Z(o,a)$ above. Here amp is $q'+d_0(\xi)+d_0'$ and pref the maximum in (U) for controlled pairs. The final table lists intercept and slope of $q,d_0$ and the ordinary coefficients $q_0,q_1$.
~~~
dlm p C2 U3 Q R PA amp pref Qo Po
000 9999 5849 5849 1456 171 3322 989 10909 1456 5260
001 9918 5849 5792 1445 167 3286 977 10708 1486 5294
010 9897 5720 5849 1442 170 3273 987 10914 1442 5252
011 9814 5720 5792 1431 166 3238 976 10714 1472 5286
100 9916 5849 5849 1445 170 3321 988 10913 1445 5253
101 9833 5849 5792 1433 166 3285 977 10713 1475 5288
110 9813 5720 5849 1431 169 3273 986 10919 1431 5245
111 9729 5720 5792 1419 165 3237 976 10718 1461 5279
~~~
~~~
dlm q dq d0 dd0 q0 q1
000 1375 259 487 183 1375 259
001 1364 255 473 188 1404 259
010 1361 259 481 187 1361 259
011 1350 255 468 192 1391 258
100 1363 259 482 186 1363 259
101 1353 255 469 191 1393 258
110 1349 258 477 190 1349 258
111 1339 254 464 195 1380 258
~~~
At $10^9$ scale take floors of extreme $t_u$, largest absolute log-sum exponent and maxima of $A_{1,0,0},A_{1,1,1},\sigma_{11}$ over A corners. The two remaining entries are $.55\Phi'_0(\max\sigma_{11})$ and largest $\rho\xi(P_o-Q_o)/D$ at positive knots. Then give maximal single quartet ratio and derivative, pair amp and ratio, and extreme A stopping powers. The last line gives floors of the three A zero endpoints including the mesh allowance, $\Phi_\lambda(P_F)+2^{-25}$.

~~~
tmin tmax exp Amax amax1 tmax1 conditioned peak_ratio
472981928 919471826 31840501268 224847471 241090928 382160356 311211344 941319702
~~~
~~~
maxprefix maxder pairGain pairPrefix pmin pmax
1052950690 122190291 98905052 1091973560 972927922 999999287
86892731 87458429 87462923
~~~

**Endpoints.** Trials 0–4 use $D$ lists A $(0,.079)$, A $(.079,.178)$, A cap $(.178)$, H $(0,.5)$, H cap $(.5)$. Keys give trial, zero-based position, band, $(l,u_2)$ choice in §3.7 order, positive $m$ bit and $i$. In H all three final digits vanish. List $X_j$ by $(e,u_3)$ with $e_A$ in A and $u_3=.1225$ at zero $m$, $0,.1225$ otherwise. In H use $e_A,.195$ and $u_3=0$. After the bar list $Y_u$ in symbol order.

Form $c_*$, site and symbol prices per key. Calculate (22),(26) per column. At $q=10^7$ use $R=\max_j\lceil qL_j^+\rceil$, $X_j=R-\lceil qL_j^+\rceil$, $Y_u=\lfloor q C_u^-\rfloor-R$ from interval endpoints. Check the other ends for
$$
 R-X_j-1\le qL_j\le R-X_j,\qquad R+Y_u\le qC_u\le R+Y_u+1 .
$$

Key 11A211 uses $D=.178$, $\kappa=.615$, $\kappa_C=.1325$, $\omega=.4385$, $s=.1325$, $s+v=.197625$, $i=1$ and both positive multipliers. Use column two $u_3=.1225$ except zero for $c_*$. For symbol 3 these are floors at $10^{12}$, with arg for $\sigma_{00}$, cp for $c_*$, btrial for $b_*$ and left for $L$. Here $v_{0,2}=P_F$ exactly.
~~~
quantity floor quantity floor
H00 92490276507 arg 338307345311
A0 215170549312 A1 223023052912
cp 42991385493 PA 323755252424
v01 383218386880 v02 171080000000
btrial -2583637135113 gamma -113338731777
T30 1627671940184 T31 1495956003563
t3 887362523070 left 1870191915240
C3 1889209821305 slack 19017906064
~~~
Here $R=18701920,X_1=0,Y_3=190178$ indexing from zero. Each $\min X_j=0$. Trial minima of $Y_u$ are $399,74,62,3929,13175$. The 63 rows enclose 96 left values and 252 charges, giving all 384 margins at least $.0000062$. This proves (8).

~~~
key R X | Y
00A000 9651472 0 | 8297 534805 87673 210028
00A001 9651472 0 | 881 548237 71297 411872
00A010 9650826 897 0 | 8943 535451 88319 210674
00A011 9650826 897 0 | 1527 548883 71943 412518
00A100 9534684 0 | 31392 571863 132026 262415
00A101 9534684 0 | 24701 585391 116115 463041
00A110 9533139 3226 0 | 32937 573408 133571 263960
00A111 9533139 3226 0 | 26246 586936 117660 464586
00A200 9672509 0 | 37076 566293 109982 230729
00A201 9672509 0 | 29456 579663 93452 433416
00A210 9670964 3226 0 | 38621 567838 111527 232274
00A211 9670964 3226 0 | 31001 581208 94997 434961
01A000 10311560 0 | 45051 563149 9857 17232
01A001 10206782 0 | 103775 587887 54154 77239
01A010 10318588 1171 0 | 44357 562731 8262 14280
01A011 10220309 825 0 | 91350 575600 41661 64350
01A100 10208569 0 | 62338 574843 37553 66051
01A101 10094957 0 | 132123 606014 87791 140381
01A110 10214564 3451 0 | 62726 575337 36915 64245
01A111 10107396 3136 0 | 120771 594796 76367 128615
01A200 10346394 0 | 39094 561175 1124 6368
01A201 10232782 0 | 103977 592600 52264 76119
01A210 10352389 3451 0 | 39245 561590 399 4274
01A211 10245221 3136 0 | 92608 581367 40829 64293
10A000 18234059 0 | 170 10107 65902 129215
10A001 18138840 0 | 14783 12945 74877 295300
10A010 18241116 0 50 | 524 11200 64971 127863
10A011 18152924 0 484 | 1970 267 61947 281947
10A100 18131073 0 | 1659 97 82834 152148
10A101 18026895 0 | 26620 13581 96357 343861
10A110 18137049 2261 0 | 3112 2196 82886 152268
10A111 18039407 1862 0 | 15370 2473 84985 332185
10A200 18268898 0 | 156 16082 60769 125543
10A201 18164720 0 | 20970 24865 76589 298220
10A210 18274874 2261 0 | 1364 17991 60726 124964
10A211 18177232 1862 0 | 9694 13719 65197 286401
11A000 18610021 0 | 23793 83751 27142 33007
11A001 18646201 0 | 63334 162668 43207 233004
11A010 18617117 0 89 | 23448 84243 25912 29427
11A011 18660437 0 960 | 49983 149404 29767 218995
11A100 18515541 0 | 8040 57680 28527 68906
11A101 18551910 0 | 50296 137957 41354 290150
11A110 18521516 2222 0 | 8834 59255 28322 67034
11A111 18564095 1388 0 | 38991 126748 29959 278301
11A200 18653366 0 | 74 63316 611 3037
11A201 18689735 0 | 34829 137455 12169 202147
11A210 18659341 2222 0 | 649 64695 325 380
11A211 18701920 1388 0 | 23505 126217 758 190178
20A000 22953699 0 | 24167 34304 24167 59970
20A001 23013938 0 | 43473 52274 43473 62101
20A010 22963620 0 2089 | 21607 32249 21607 46149
20A011 23031318 0 3214 | 27060 35731 27060 43112
20A100 22860310 0 | 62 62 62 196662
20A101 22920701 0 | 12958 33984 12958 304236
20A110 22867127 245 0 | 496 1372 496 188842
20A111 22934629 0 835 | 62 20956 62 289260
20A200 22998135 0 | 62 13976 62 11100
20A201 23058526 0 | 13049 26702 13049 15589
20A210 23004952 245 0 | 382 14743 382 63
20A211 23072454 0 835 | 62 13588 62 62
30H000 19197895 0 6709079 | 3929 54549 3929 18219
31H000 19739127 0 6709079 | 4592 287406 4592 15850
40H000 20911867 0 6780794 | 13175 383310 13175 2280541
~~~
