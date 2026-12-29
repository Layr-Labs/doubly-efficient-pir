# 3 continued. Bounding the raw list

Use rates per $h$, retaining integer lengths in finite sums. Polynomial and slot factors at bounded depth cost $o(1)$. We can take subsequential limits of frequencies, separating choices of grids, widths and multipliers at bounded cost. This is uniform by compactness, fixed alphabets and the finite grid of positive $e$. We track fixed mesh losses separately.

## 3.5. Widths and entropy

Use $I_0(x)=1-H(x)$ and
$$
 \Phi_b(t)=(1+b)\log((1+2^{t/(1+b)})/2)
   =\max_{0\le x\le1}\{tx-(1+b)I_0(x)\}.
$$
The maximizer and derivative are $1/(1+2^{-t/(1+b)})$. Hence $\Phi_b$ is increasing convex and 1-Lipschitz, nonincreasing in $b\ge0$.

Write $e=\lim\ell/h$, $D=\lim d/\ell$, $N=1-3e$ and $\beta$ for the limiting pool flag fraction. Use $\kappa,\kappa_C$ for the limiting quartet counts in (4) per $\ell$, both zero in H. In the empirical law of $(A,U,P,Z)$ put $q=P+W$. Both $A,q$ are balanced and $P\ge A$. Define
$$
 a^{(1)}=\mathbf1_{W=0},\qquad
 a^{(2)}=(r_U-1)a^{(1)}+\mathbf1_{\Omega=0},\qquad
 x_s=\mathbb E[a^{(s)}\mathbf1_{q=0}]\quad(s=1,2).
$$
Stars contribute zero. Each rotated half in §3.1 differs from the corresponding sites of $q=0$ by at most $\tau'=o(\ell)$. It has size $\ell/2$ and limiting density $2x_s$. The number of flags per $h$ in a prefix of limiting length $\theta\ell$ is thus bounded by
$$
                          2e\theta x_s+1/Q_0 .                        \tag{18}
$$

Put $f_0=\mathbb E(2-r_U)$ and $\mathcal B=f_0-H(\Omega\mid U,P,W)$. This averages $I_0$ of the conditional zero probability on cells with an auxiliary test, with stars costing zero. The first tag count and pivot filter have total rate at most
$$
           e[H(P,W\mid U)-1/2-\mathcal B]-NI_0(\beta).
$$
Indeed $l/\ell\to1/2$. The mass factors give $e[H(Z\mid U)-1-f_0]-NI_0(\beta)$ and we add $eH(P\mid U,Z)$ for the pivot. A multinomial is bounded by the exponential of the count times entropy, by giving words their type probabilities.

Write $E_0=H(P,W\mid A,U)$. We have $D\le D_{\max}$ and, if $D<D_{\max}-2^{-41}$,
$$
            D\ge1.5-E_0+\mathcal B+NI_0(\beta)/e-2^{-41}.              \tag{19}
$$
In (17) the term with $M_P$ alone allows even the cap up to mesh, since $A=1$ forces $P=1$ and hence $\log M_P\le\ell/2+o(\ell)$. For the other term $\ell^{-1}\log(M_Z M_P)$ is at most $H(P,Z\mid A,U)\le E_0+f_0-\mathcal B$ in the limit by conditioning. Subtract its log cost in (17) from the capacity and allow the limiting mesh loss $2^{-41}$. Near the cap use its endpoint with multiplier zero.

Denote the stage-$b$ deferral per $\ell$ by $u_b$, $b=2,3$. In A sum $v I_0(y/v)$ over sets of $Q_pQ_f$, with size $v$ and zero count $y$ per $h$, obtaining $\mathcal I$. A next grid width $r$ if present fails. There the binomial upper bound gives $1<2^r Q_pQ_f\le2^{r-h\mathcal I'}$ for the new empirical deficit. Only two chain sets change, transferring mass $z\le1/Q_0+o(1)$ to deferral. Splitting it off increases deficit weakly by concavity. Merging it with a set of size $a$ reduces deficit by at most $(a+z)H(z/(a+z))\le H(z)$ by including the group indicator. Using $H(1/Q_0)<52/Q_0$ and proximity to the cap at the last width gives $eu_b\ge\min(ea_b,\mathcal I)-53/Q_0$. Thus take $\lambda_b=\beta_b$ when $\mathcal I\le ea_b$, zero otherwise, and add the nonnegative charge
$$
               \lambda_b(eu_b-\mathcal I)+53/Q_0.                       \tag{20}
$$
At zero multiplier replace $u_b$ by $a_b$ up to mesh. In H take all $u_b,\lambda_b=0$.

## 3.6. Prices by group

For a price $g$ constant on a tested set use $\lambda=\lambda_b$, $p_g=\Phi'_\lambda(g)$, $W_0(g)=(2p_g)^{-\lambda}$ and $W_1(g)=(2(1-p_g))^{-\lambda}$. The tangent to $I_0$ at $p_g$ gives for $i$ zeros among $a>0$ tests
$$
 2^{-\lambda a I_0(i/a)}\le W_0(g)^i W_1(g)^{a-i},\qquad
 (2^g W_0(g)+W_1(g))/2=2^{\Phi_\lambda(g)}.                            \tag{R}
$$

At fixed widths and multipliers first bound continuations per actual profile and apply (R) to the deficits in (20). Use (F) on these nonnegative sums, dropping restrictions selecting widths and multipliers but retaining guess legality. The factor $Q_f$ averages free tests as independent fair bits. The first mean $m_\pi$ sums legal guesses over full nonzero tags under the chain trial. Extend this resulting summand to tag zero with the same fair free-test averages. Thus apart from polynomial factors charge $2^\ell$ times a uniform average over $v_I,Z,u$ and trial chain entries with all legal guesses. No independence of constructed tests is required.

A surviving retained flag costs one bit for its two guesses. At stage 4 include one per surviving final flag and take multiplier zero, giving $2^{\ell+o(h)}(3/2)^z$ in (6) after the chain comparison below. With $l=\lambda_2$, $m=\lambda_3$ locally put
$$
 C_2=\Phi_l(1),\quad U_3=\Phi_m(1),\quad F=\Phi_m(\tau),\quad
 P_F=\Phi_l(F),\quad P_C=\Phi_l(U_3).
$$
Aside from tags, $pe$ and width charges, stage 3 costs $U_3$ per entering flag at retained positions and $F$ elsewhere by (R). Put
$$
 s=1-D-\kappa-u_2,\qquad n=N-4e\kappa,\qquad t=e(s-u_3)/n .
$$
The retained singleton prefix at stage 3 has at most fraction $t$ of singleton survivors up to mesh by the ordering rule. This is a count bound before (F), so at stage 2 use $g=F+(U_3-F)t$ on the whole singleton set. Reserve flags cost $P_F$. Spares and deferred source positions are retained at stage 3, so their flags cost $P_C$. Retained source flags cost $C_2$, with controls charged jointly below. Unselected quartet members stay outside the third pivot.

**Ordinary quartets.** Given $v_I$, every O selection is fixed. The only remaining use of $u$ in the charged summand is in the O origin tests. Indeed (B)'s known output values do not affect guess multiplicities, the continuation uses survivor counts and the free averages are already taken. Thus the O origins use distinct independent fair bits $u_{i-1}$, independent of all controlled charges and the chain. If $i=1$ is ordinary pay at most twice its fair average for the forced zero.

The three nonorigin tests $(1,3,4)$ give an invertible binary map on $w=T_x^{-1}z$. The origin is selected at $w=0,5$ giving triples $000,111$. The other selections at input pairs $1,3$ and $2,6$ and $4,7$ respectively have selected test one. Put $p_F=\Phi_0(F)$. At fixed $z$ let $Y_z$ be the factor after averaging the origin test. Each flagged nonorigin contributes log cost $F$ at test zero, zero otherwise. A flagged origin contributes $c$ when selected and $p_F$ otherwise. These tests lie outside (20).

For each entering mask with origin flag $o$ and $a$ flagged partners the maximum is attained at $000$. Under uniform $z$ start with the origin unselected and correct the two triples where it is selected. This gives the two mask prices for §3.7,
$$
 \log\operatorname{avg}_z Y_z
   =\log\big(2^{(o+a)p_F}+o(2^c-2^{p_F})(1+2^{aF})/8\big),\qquad
 \log\max_z Y_z=oc+aF .
$$

**Controlled quartets.** At fixed $v_I$ the high bits of $w=T_x^{-1}(z,v_t)$ are fixed and the low bit is a translate of $v_t$ since $T_x$ fixes $1$. At effective symbol $a=w+\zeta_t$ keep selection $s_E(a)$ in standardized order. Compute member charges $A_0(a),A_1(a),A_2(a)$ at (control test, guess) $(0,0),(0,1),(1,0)$ using inputs $a,a+1,a$ respectively in §3.3. Sum over flagged members tested zero, charging one for the selection and $F$ for others. Use $y=0,1$ for K,U respectively. Put
$$
 \begin{aligned}
 G_a&=\log(2^{A_0(a)}+y2^{A_1(a)})-A_2(a),\\
 V(a)&=A_2(a)+\Phi_l(G_a)-yC_2,\qquad
 Y_z=\operatorname{avg}_{\text{low bit of }a}2^{V(a)},\\
 b_a&=2^{A_0(a)}W_0(G_a),\quad d_a=y2^{A_1(a)}W_0(G_a),\quad f_a=2^{A_2(a)}W_1(G_a).
 \end{aligned}
$$
For K only the origin uses the chain test, so $G_a$ is its price when flagged and zero otherwise. Each U class fixes all three charges. Thus $g=G_a$ is constant on every required set. At each fixed guess change the input to the effective low bit bijectively. Averaging a fair control test and summing legal guesses gives $(b_a+d_a+f_a)/2=2^{V(a)+yC_2}$ by (R), separating the control charge $yC_2$ from the members.

**Chain comparison.** Given $v_I$ after the O averages, these factors separate by position. Only a control factor uses its own input. Split $Z$ by the first one, including all zero. Through the first one inputs are fixed, each paying probability $1/2$, with tests zero. The next test if present is one. Later tests are independent fair even given all inputs by distinct free entries of the first-one column. Inputs after the first one stay uniform.

At a fixed noncontrol prefix input, including its probability, the ratio to the fair average is at most $\Phi'_\lambda(1)\le2/3$ by (R), or $1/2$ for unused tests. At fixed standardized input $a$ with test zero the two guesses use opposite effective low bits. The analogous ratio is
$$
        \frac{2(b_a+d_{a+1})}{b_a+d_a+f_a+b_{a+1}+d_{a+1}+f_{a+1}}<1.054.     \tag{U}
$$
Here $a+1$ is xor. Section 3.9 checks all eight inputs and 16 masks for each controlled status. A prefix reaching a control fixes at least $.0727\ell$ noncontrols first and there are at most $.4273\ell$ controls. Since $.0727c>.4273\log(1.054)$ their product costs no more than the fair product. The forced test one if present costs at most twice its fair average by nonnegativity. Summing prefixes costs at most $2(\ell+1)$, also without controls.

**Inherited inputs.** At each status set $Z_0=\log\operatorname{avg}_zY_z$, $Z_1=\log\max_zY_z$ with $z$ ranging over two bits for K,U and three for O. After the preceding averages the product over groups depends only on the unrefined type. Summing by (K), bounding its maximum by the sum of the two arguments, costs at most
$$
           S(h)\big(2^{\sum Z_0}+\operatorname{poly}(h)2^{\sum Z_1-d}\big).   \tag{21}
$$
These are individual bits. The first term extends to all uniform displacement words and factors. The second uses group maxima and polynomially many types. The two kinds of quartets share this single type bound.

## 3.7. Combining the charges

**From masks to independent flags.** For each group kind and $i=0,1$ form
$$
 c_j=\frac4{j+1}\operatorname{avg}_{|W|=j+1} Z_i(W),\qquad 0\le j<4.
$$
Here $W$ is a member flag mask. Start with this vector. Record the first entry and replace adjacent $u,v$ by $.46u+.54v$ until empty. Use the largest recorded entry as a bound, denoted $K_i,V_i,O_i$ for K, U, O respectively. Standardization permutes the flags and the uniform displacements. On controlled groups $T_x$ fixes the low unit, hence permutes the four pairs averaged over that bit.

For independent flags of density $\beta>0$, $Z_i$ has mean $\beta$ times the expectation of $c_j$ at $j\sim\operatorname{Bin}(3,\beta)$ by expanding the binomial, since an empty mask costs zero. For $\beta\le.54$ first keep each trial independently with probability $\beta/.54$, then succeed with probability $.54$. Given the number kept the resulting expectation is the corresponding recorded entry. On $[0,1]$ the derivative of the expectation has absolute value at most $3\max_j|c_{j+1}-c_j|$ by differentiating. This is below $.15$ for all kinds by §3.9. For $\beta>.54$ add at most
$$
          .5777\cdot.15e(\beta-.54)_+\le .087e(\beta-.54)_+
$$
to the full rate. Here $\beta\le1$ and $\kappa\le.5777$. The permutation guarantee of §3.2 transfers the estimates to actual groups up to the stated mesh.

**Source and pool.** Put $s=1-D-\kappa-u_2$, $\theta_1=\min(.5,s)$, $\theta_2=s-\theta_1$. Retention takes prefixes of limiting lengths $\theta_1\ell,\theta_2\ell$ from the two rotated halves. The rest of these halves are spares and deferrals, priced at $P_C$ instead of $C_2$. By $C_2\ge P_C\ge P_F$ and (18), all sites outside the pool cost at most
$$
 e[P_F\mathbb E(a^{(1)}+a^{(2)})+(P_C-P_F)(x_1+x_2)
         +2(C_2-P_C)(\theta_1x_1+\theta_2x_2)] .
$$
Here $x_2$ denotes the second-site statistic, distinct from $u_2$. The controls are the first $k_C$ positions of the first half. For each $i$ let $y$ be the fraction of these with status U, taking zero for an empty set. Then $e\kappa_C y\le 2e\kappa_C x_1+1/Q_0$ by (18). Since $V_i\ge K_i$, we may price them at U fraction $2x_1$ up to mesh, without dividing the error by $\kappa_C$. Put
$$
 A_y=\frac{n\Phi_l(F+(U_3-F)t)+e[\kappa_C((1-y)K_i+yV_i)+(\kappa-\kappa_C)O_i]}N.                 \tag{22}
$$
Thus (21) gives pool cost $N\beta A_{2x_1}-ieD$ plus density and mesh errors. In H use $i=0$ and $A_y=P_F$.

Multiply the slack in (19) by $e\lambda$ for a trial $\lambda\in(0,1)$, using zero near the cap. Now
$$
          N[\beta A_y-(1+\lambda)I_0(\beta)]\le N\Phi_\lambda(A_y).
$$
In A we have $A_y<.22$ by the vertices below, so the maximizer is below $.5385$. By $I_0''\ge4/\ln2$ the unused slack for $\beta>.54$ is at least $2N(\beta-.5385)^2/\ln2$. This covers the density error since $N>10e$ and $(\beta-.5385)^2\ge4\cdot.0015(\beta-.54)$.

Take the chord at $y=0,1$. Its contribution beyond $N\Phi_\lambda(A_0)$ is $2e x_1 c'$ with
$$
 c'=\frac Ne[\Phi_\lambda(A_1)-\Phi_\lambda(A_0)]
   =\kappa_C(V_i-K_i)\int_0^1\Phi'_\lambda(A_y)\,dy .
$$
At fixed $D,u_2$ and multipliers, use the upper value $c_*$ obtained at $e=.0741$ and $u_3=0$ if $m>0$, $u_3=.1407$ otherwise. Indeed $A_y$ decreases weakly in $u_3$. It is convex in $e/N$ by the perspective in (22), with nonnegative initial derivative since $K_i,V_i,O_i\ge4P_F$ by §3.9 and $s-u_3\ge0$. Use $c_*=0$ in H. Write
$$
 v_{0,1}=P_C+2(C_2-P_C)\theta_1+2c_*,\quad
 v_{0,2}=P_C+2(C_2-P_C)\theta_2,\quad v_{1,1}=v_{1,2}=P_F .
$$
Including (6), (20) and the two tag lengths, the upper rate, maximized over $i$, is
$$
 \begin{aligned}
 &e[1.5+p+H(P,W\mid U)+\lambda E_0+
 \mathbb E(a^{(1)}v_{q,1}+a^{(2)}v_{q,2})-(1+\lambda)\mathcal B\\
 &\qquad+\lambda(D-1.5)-iD+l u_2+m u_3]+N\Phi_\lambda(A_0)
       +2^{-25}+e2^{-36}+o(1).                                         \tag{25}
 \end{aligned}
$$

**Meshes.** In units of $1/Q_0$ allow $53$ twice for (20), ten for (18) and $100$ per permutation count ($24\cdot16+2$), including the singleton rotation. Each group log price is below eight directly from the factors. Before the chord, slopes in $u_2,u_3$ have magnitude at most $3e$ each. Indeed $2x_s\le1$ and each width changes the singleton perspective by at most $e$ per unit. Thus allow $2\cdot3\cdot53$ for cap substitutions. All fit $2^{25}/Q_0=2^{-25}$.

Allow $e2^{-41}$ for (19). Near the A cap use its endpoint before the chord at $\lambda=0$. The partial derivatives of $z\Phi_l(F+(U_3-F)b/z)$ for $0\le b\le z$ have magnitude at most one by §3.5. The absolute slopes in $D$ of $\kappa,\kappa_C,\kappa-\kappa_C$ are below $1.31,2.31,3.62$ there. The singleton part of $NA_y$ thus has slope bounded by $(4\cdot1.31+2.31)e$, the group part by $(2.31\cdot1.4+3.62\cdot1.6)e$ by §3.9. The source and $-ieD$ add at most $3.31e$, so the total is below $22e$. In H only the source changes with $D$ and its slope is at most $e$. Thus these width errors fit $e2^{-36}$.

**Vertices.** Fix the empirical law and discrete multipliers. Use $e$ endpoints $0,.06,.0741$ in A and $.0741,.195$ in H. Take $(\lambda_b,u_b)$ among $(0,a_b),(\beta_b,0),(\beta_b,a_b)$ in A. Split the $D$ interval at $.06212942,.0727$ in A, nowhere in H. On each piece, $n=N-4e\kappa$ and $nt=e(s-u_3)$ are affine in $e$ and $u_3$ separately and jointly affine in $D,u_2$ at fixed $e,u_3$. Thus $NA_y$ is convex in each of these blocks by perspective. This proves that checking $A_1<.22$ at the A vertices suffices by subtracting $.22N$. The increasing perspective $N\Phi_\lambda(A_y)$ preserves the stated convexity.

Apply the reduction to (25) with $c'$ still in place of $c_*$. The chord is a fixed mixture of the two convex perspectives with weights $1-2x_1,2x_1$. The other terms minus $B(e)$ are affine in each block on either side of $s=.5$. This line crosses the A rectangle on the diagonal from $(.06212942,.0727)$ to $(.0727,0)$ in $(D,u_2)$. Take the vertices of each triangle. Elsewhere the sign is constant, including H. No feasibility is required at extrapolated vertices. Only now increase $c'$ to $c_*$ at each vertex for the common numerical rows. At zero the limiting rate is at most $\log(17/16)+2^{-25}<C_*$ by three iterations of $\Phi_0$ on $c$.

## 3.8. Trials

At a positive vertex optimize the auxiliary test using §3.5 to obtain
$$
 \mathbb E(a^{(1)}v_{q,1}+a^{(2)}v_{q,2})-(1+\lambda)\mathcal B
 \le\mathbb E V_{UPW},\quad
 V_{uPW}=(1-W)[v_{q,1}+(r_u-1)v_{q,2}]+(2-r_u)\Phi_\lambda(v_{q,2}).
$$
Conditioning gives
$H(P,W\mid U)+\lambda E_0\le H(P\mid U)+\lambda H(P\mid A,U)+(1+\lambda)H(W\mid P,U)$.
Use $\mathcal L_s(X,Y)=s\log(2^{X/s}+2^{Y/s})$, with maximum at $s=0$. By differentiation this bounds $sH(t)+(1-t)X+tY$ for $0\le t\le1$.

Take one trial row and price table $j$ throughout each interval. At the vertex put
$$
 \begin{aligned}
 \bar v&=P_C+(C_2-P_C)s,\\
 b&=b_0+10b_1(\bar v-.45)+100b_2(P_F-.17),\\
 \gamma&=g_0+10g_1(\bar v-.45)+100g_2(P_F-.17),\\
 T_{uP}&=\mathcal L_{1+\lambda}(V_{uP0}+\gamma(P-1/2),V_{uP1}+\gamma(1/2-P)).
 \end{aligned}
$$
The mean added price $\gamma(q-1/2)$ vanishes by balance. This charges $W$ given $U,P$. Write $\mathcal D=\mathcal D^{(j)}$. Use
$$
 t_u=\max\left(2^{T_{u1}-\mathcal D(1,u)-b},\frac1{1+2^{(T_{u0}-T_{u1})/(1+\lambda)}}\right).
$$
Bound $H(P\mid U)$ by cross entropy at these one-probabilities. When $A=1$, $P=1$ and the cost after subtracting $\mathcal D(1,u)$ is at most $b$. At $A=0$ absorb $\lambda H(P\mid A,U)$ as well, giving
$$
 Z_u=\mathcal L_\lambda(T_{u0}-\log(1-t_u),T_{u1}-\log t_u)-\mathcal D(0,u).
$$
As $A$ is balanced it suffices to check, for each symbol $u$,
$$
 L=1.5+p+\lambda(D-1.5)-iD+l u_2+m u_3+
 \frac{N\Phi_\lambda(A_0)+2^{-25}-C_*-\delta_2(e-e_1)_+}{e}
 <C_u=-(b+Z_u)/2 .                                                   \tag{26}
$$
A margin exceeding $2^{-36}+10^{-10}$ proves (8) by (H) and (25).

~~~
trial j lambda b0 b1 b2 g0 g1 g2
0 0 0.85099129 -2.03555530 0.02540537 0.00899631 0.24642556 0.31109888 -0.00219872
1 1 0.36233122 -2.51919284 0.01619696 0.00602233 0.20285351 0.22906663 -0.07115235
2 2 0.00000000 -2.81999203 0.04124969 0.01089564 0.56859503 0.60581351 -0.02860378
3 2 0.09774787 -2.50194037 0.01536735 -0.00759382 0.24836022 0.11528604 -0.03028718
4 2 0.00000000 -2.50006082 0.02495466 -0.01020517 0.24937757 0.41997906 -0.01781882
~~~

## 3.9. Evaluated intervals

Use §8 outward arithmetic throughout without feeding printed roundings back. For $\mathcal L_s$ with $s>0$ use $Y+s\log(1+2^{(X-Y)/s})$. The maximum absolute exponent is below $35.825$, so $|x|\ln2/4<8$.

Group digits indicate positive $l,m$ respectively. In these first two tables integer $a$ encloses the indicated value in $[a,a+1]10^{-9}$. Use the same scale for the last four columns of the second table, the maxima in (U) at K and U, then the largest derivative bounds of §3.7 over controlled and ordinary quartets.

~~~
set C2 U3 F PF PC
A00 584962500 584962500 321928094 169925001 321928094
A01 584962500 579211329 319888515 168792257 318480143
A10 572561977 584962500 321928094 168580519 317542696
A11 572561977 579211329 319888515 167464668 314179091
H00 584962500 584962500 584962500 321928094 321928094
~~~

~~~
set K0 K1 V0 V1 O0 O1 prefK prefU derC derO
A00 802228764 966537585 842933414 1298031143 796374588 1550746785 963391136 1052631578 121266234 8204903
A01 798019747 962180376 838830924 1292457433 792180683 1544628046 962466632 1052318159 120360879 8125753
A10 797293038 957954948 834865137 1284132538 796374588 1550746785 927344429 1008155813 119488041 8204903
A11 793094852 953607148 830753174 1278536353 792180683 1544628046 926446551 1007850277 118591256 8125753
~~~

To reproduce the second table, loop over masks $0,\ldots,15$ with bit zero for the standardized origin. For each effective $a=0,\ldots,7$ the four test forms, evaluated by parity on the word (control test, actual input), are $(8,1,3,7)$ or $(15,1,2,4)$ respectively. Evaluate $A_0,A_1,A_2$ at words $a,a+1,a+8$ using the same selected index $s_E(a)$, with $+$ denoting xor. Compute (U), then the four averages $Y_z$ over successive pairs of $2^{V(a)}$. Take the log of their average and of their maximum. At O use the ordinary mask expressions in §3.6 on the same 16 masks. The following rows enclose the intermediate $c_j$ at scale $10^{-7}$, first all $j$ for $i=0$ and then for $i=1$ in increasing order.

~~~
set c(i=0) c(i=1)
A00K 7951772 7992699 8038192 8089641 9020924 9425145 9818300 10195907
A00V 8357050 8399792 8445640 8496657 12877123 12940819 13004515 13068212
A00O 7951772 7951772 7965466 7992816 15507467 15507467 15507467 15507467
A01K 7909948 7950737 7996047 8047247 8982088 9383291 9773591 10148571
A01V 8316511 8358987 8404513 8455110 12822741 12885601 12948461 13011320
A01O 7909948 7909948 7923510 7950596 15446280 15446280 15446280 15446280
A10K 7904398 7944175 7988387 8038391 8944405 9342699 9730245 10102662
A10V 8278049 8319638 8364545 8414836 12732421 12799646 12866870 12934095
A10O 7951772 7951772 7965466 7992816 15507467 15507467 15507467 15507467
A11K 7862674 7902316 7946352 7996115 8905621 9300925 9685641 10055450
A11V 8237391 8278729 8323329 8373216 12677764 12744183 12810602 12877022
A11O 7909948 7909948 7923510 7950596 15446280 15446280 15446280 15446280
~~~

**Endpoint certificate.** Use all consecutive intervals on each line. Trials 2 and 4 are the cap comparisons.

~~~
trial band D-points
0 A 0 .06212942 .0727
1 A .0727 .1881
2 A .1881
3 H 0 .5
4 H .5
~~~

The six characters of each key are trial, zero-based position on its $D$ line, band, choice for $(l,u_2)$ in §3.7 order, indicator of positive $m$, and $i$. In H all three final digits are zero. Between $R$ and the bar give $X_j$ in lexicographic order of $(e,u_3)$. In A use $.06,.0741$ for $e$, and $.1407$ for $u_3$ at zero $m$, $0,.1407$ at positive $m$. In H use $.0741,.195$ with $u_3=0$. After the bar give $Y_u$ in symbol order.

At each key compute (22) at the common arguments for $c_*$, then $v_{0,1},v_{0,2},\bar v,b,\gamma,T_{uP},t_u,Z_u,C_u$. For each column compute (22) at the actual $e,u_3$, then $L_j$ of (26). With $q=10^7$ take $R=\max_j\lceil qL_j^+\rceil$, $X_j=R-\lceil qL_j^+\rceil$, $Y_u=\lfloor q C_u^-\rfloor-R$ from the upper and lower interval endpoints. Checking the other endpoints gives
$$
           R-X_j-1\le q L_j\le R-X_j,\qquad R+Y_u\le q C_u\le R+Y_u+1 .
$$
The maximum $A_y$ in A is in $[214987481,214987482]10^{-9}$. The optimizer at $.22$ with $\lambda=0$ lies in $[538049390,538049391]10^{-9}$. The smallest and largest $t_u$ lie in unit intervals starting at $469569171,903792220$ respectively at scale $10^{-9}$. The largest absolute log-sum exponent lies in $[35.824551,35.824552]$.

Key 11A211 has both kinds. Here $D=.1881$, $\kappa=.5777$, $\kappa_C=.1615$, $l=.1772$, $u_2=.0727$, $m=.0754$ and $i=1$. In its fourth column $e=.0741$, $u_3=.1407$, so $s-u_3=.0208$. Use $u_3=0$ just for $c_*$. At symbol 3 these are lower ends of intervals one unit wide at scale $10^{-12}$.
~~~
Value Lower Value Lower
A0 206801873836 c* 27646446508
v01 452929656490 v02 314179091165
b -2535959755518 gamma 5359447630
T30 1782561193621 T31 1537151289486
t3 892208788975 L 1787282661743
C3 1787285642794 margin 2981050
~~~

Each row has $\min X_j=0$. The minima of $Y_u$ by trial are $20877,29,41,6067,137061$. The 75 rows enclose 222 left values and 300 symbol charges, giving all 888 margins in $[X_j+Y_u,X_j+Y_u+2]/q$, hence at least $.0000029$. This proves (8).

~~~
key R X | Y
00A000 10049044 0 24844 | 37033 27698 47334 311972
00A001 10049044 0 24844 | 37033 27698 47334 311972
00A010 10066367 904 0 7022 6329 | 28414 20877 38982 313950
00A011 10066367 904 0 7022 6329 | 28414 20877 38982 313950
00A100 9999320 0 2820 | 51023 51057 73299 337596
00A101 9999320 0 2820 | 51023 51057 73299 337596
00A110 10032647 17926 15413 2311 0 | 24888 26749 47662 321783
00A111 10032647 17926 15413 2311 0 | 24888 26749 47662 321783
00A200 10073856 0 2915 | 79774 78030 84505 383177
00A201 10073856 0 2915 | 79774 78030 84505 383177
00A210 10107902 17887 15322 2380 0 | 54254 54214 59264 367674
00A211 10107902 17887 15322 2380 0 | 54254 54214 59264 367674
01A000 10485268 0 25188 | 157472 114439 79046 336570
01A001 10174042 0 25030 | 271281 176625 219654 352750
01A010 10507999 1157 0 7670 6661 | 150211 107692 71115 332687
01A011 10196427 1074 0 7404 6504 | 265137 171285 212728 350461
01A100 10441264 0 3146 | 158007 126062 91453 376999
01A101 10123119 0 2980 | 280701 197421 240734 403011
01A110 10479477 17825 15099 2575 0 | 133897 102650 66832 357528
01A111 10161149 17908 15263 2470 0 | 257565 175273 216972 384998
01A200 10515918 0 3211 | 173312 133092 93499 344331
01A201 10197731 0 3059 | 295515 204061 242367 369445
01A210 10554873 17817 15035 2650 0 | 149456 109627 69017 323111
01A211 10236492 17889 15187 2546 0 | 272635 181863 218748 349681
02A000 10559556 0 25232 | 155978 116678 77759 290770
02A001 10195388 0 25043 | 287889 187839 241317 307567
02A010 10583205 1206 0 7776 6704 | 148634 109617 69796 284543
02A011 10218633 1108 0 7461 6516 | 281852 182420 234533 303193
02A100 10516512 0 3190 | 168457 127103 89231 337317
02A101 10144249 0 2994 | 310402 209068 262419 365714
02A110 10555565 17823 15056 2627 0 | 144489 103526 64640 315982
02A111 10183092 17924 15251 2505 0 | 287567 186964 238827 346073
02A200 10591189 0 3249 | 168087 130677 88691 290262
02A201 10218876 0 3067 | 309848 212151 261935 317565
02A210 10630990 17823 14999 2705 0 | 144196 106949 64226 266754
02A211 10258454 17910 15180 2583 0 | 287097 189898 238479 295747
10A000 17605892 0 40562 | 6705 7370 45847 29610
10A001 17245947 0 40307 | 86490 2142 177350 29
10A010 17628597 4 0 21684 21830 | 29 2693 37472 26985
10A011 17268345 0 127 21386 21704 | 81924 29 170833 29
10A100 17562355 0 18271 | 16348 6990 58650 32538
10A101 17194206 0 18005 | 106413 13549 199588 15306
10A110 17585590 1762 174 1431 0 | 7677 29 48472 27409
10A111 17217270 1900 439 1264 0 | 99693 9011 191102 12673
10A200 17636413 0 18338 | 21530 30904 55599 54617
10A201 17268197 0 18091 | 113115 37865 198655 37137
10A210 17660401 1759 108 1515 0 | 13235 24574 45642 50373
10A211 17291996 1878 355 1349 0 | 106806 33978 190427 35401
11A000 17904451 0 40691 | 18475 90280 24467 52141
11A001 17807173 0 38383 | 13954 51159 40608 2378
11A010 17930470 232 0 22115 21957 | 12423 86976 16180 50314
11A011 17828781 0 408 19390 20064 | 13001 53115 37325 5827
11A100 17874987 0 18419 | 7779 69606 17119 57076
11A101 17774436 0 15996 | 7173 35041 36824 12132
11A110 17901258 1809 30 1686 0 | 29 64385 7318 53757
11A111 17798303 3593 2443 867 0 | 2507 33072 30009 12085
11A200 17949149 0 18450 | 7570 84751 9750 44767
11A201 17848268 0 16127 | 7835 50643 30534 29
11A210 17976206 1845 0 1776 1 | 29 79900 29 41404
11A211 17872827 3530 2314 956 0 | 3477 49139 23898 29
20A000 22754353 0 61741 | 19092 107301 19025 131236
20A001 22686421 0 58602 | 9844 18558 9777 42493
20A010 22780538 0 1397 42635 44122 | 14301 101141 14234 117750
20A011 22708407 0 2266 39245 41864 | 9336 16928 9270 33538
20A100 22724435 0 39126 | 4652 81858 4585 82305
20A101 22653113 0 35832 | 380 41 313 488
20A110 22749452 178 0 20469 20404 | 210 77142 143 77580
20A111 22673741 0 677 16752 17800 | 62 94 234 531
20A200 22797758 0 39166 | 11174 99270 11107 111705
20A201 22725986 0 36006 | 5935 14870 5868 27304
20A210 22823608 251 0 20607 20442 | 6016 92232 5949 94201
20A211 22747382 0 604 16950 17899 | 5331 12641 5265 14609
30H000 19419227 0 6996293 | 6084 159644 6067 7090
31H000 19907966 0 6996292 | 6144 466182 6077 7140
40H000 20968888 0 7062815 | 137128 503050 137061 1409706
~~~
