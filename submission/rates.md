# 3 continued. The raw rate

Normalize site counts and widths by $h$ except inside a single group or binomial calculation. Keep $\ell$ for the integer pivot length and write $e=\ell/h$ in limits. Integer rounding and all polynomial and slot factors at bounded depth cost $o(1)$ in rates. Indeed there are polynomially many profiles and we can bound the continuations uniformly at each one before summing. Equivalently take subsequential limits of all frequencies, since the alphabets are fixed and the positive grid values of $e$ form a finite set. We can also separate paths by all the grid widths and multiplier choices, with only a bounded factor. We account separately for the fixed meshes.

## 3.5. Entropy and widths

Write
$$
 I_0(x)=1-H(x),\quad \phi(t)=\log((1+2^t)/2),\quad
 \Phi_b(t)=(1+b)\phi(t/(1+b))
 =\max_{0\le x\le1}\{tx-(1+b)I_0(x)\}.
$$
The optimizer and derivative are $\Phi'_b(t)=1/(1+2^{-t/(1+b)})$. Thus $\Phi_b$ is increasing convex and 1-Lipschitz, decreasing weakly in $b\ge0$. This charges $t$ per zero test against a binomial deficit with multiplier $1+b$.

Let $d$ now be the inherited length divided by $h$, $D=d/e$ and $N=1-3e$ the pool length. Keep its entering flag fraction $\beta$. The normalized number of early quartets is $k_E=e c_E$ with $c_E=\min(4.5D,(.925-D)/2)$ in mixed bands and zero in H. In the empirical law of $(A,U,P,Z)$ from §3.1 use $Z=(W,\Omega)$ and $q=P+W$. Both $A$ and $q$ are balanced in the limit and $P\ge A$. Define
$$
 a_1=\mathbf1_{W=0},\qquad a_2'=(r_U-1)a_1+\mathbf1_{\Omega=0},
 \qquad a=a_1+a_2'.
$$
Stars contribute zero. For a comparison value $\theta$ from §§3.7–3.8 put
$$
        x=\mathbb E\big[\mathbf1_{q=0}((1+\theta)a_1+(1-\theta)a_2')\big].
$$
We have $0\le x\le1$. Each list before filling in (16) has $\ell/2+o(\ell)$ sites, and $(1+\theta)(1-D-c_E)\le1$ at the comparisons used. Thus each list needs at most $o(\ell)$ fill positions, even at equality. A minimum window in each list has at most its proportional flag count plus $h/Q_0$. Since the algorithm minimizes across all listed choices including this $\theta$,
$$
                   e(1-D-c_E)\chi\le e(1-D-c_E)x+2/Q_0 .                     \tag{18}
$$
The actual source and reserve have normalized flag counts $e(1-D-c_E)\chi$ and $e[\mathbb E a-(1-D-c_E)\chi]$ respectively.

Let $f_0=\mathbb E(2-r_U)$ and $\mathcal B=f_0-H(\Omega\mid U,P,W)$. This deficit averages $I_0(\Pr(\Omega=0\mid U,P,W))$ over the cells having an auxiliary bit, with their actual probabilities. Stars have zero cost. The first tag count and pivot filter give rate at most
$$
 e[H(P,W\mid U)-1/2-\mathcal B]-NI_0(\beta).
$$
Indeed $l/\ell\to1/2$ and the masses yield $e[H(Z\mid U)-1-f_0]-NI_0(\beta)$, to which we add $eH(P\mid U,Z)$ for the pivot. This uses the multinomial upper bound by the entropy, obtained by giving all words of the type their product probabilities.

Set $E_0=H(P,W\mid A,U)$, $D_{\max}=.24$ in the mixed bands and $.5$ in H. We have $0\le D\le D_{\max}$. If $D<D_{\max}-2^{-41}$ then
$$
 D\ge 1.5-E_0+\mathcal B+NI_0(\beta)/e-2^{-41}. \tag{19}
$$
Indeed $\ell^{-1}\log(M_ZM_P)$ is at most $H(P,Z\mid A,U)\le E_0+f_0-\mathcal B$ in the limit by conditioning. The term of (17) using $M_P$ alone satisfies $\ell^{-1}\log M_P\le1/2+o(1)$ since $A=1$ forces $P=1$. The capacity is $\ell$ and the mesh loses at most $2^{-41}$ in the limit. Thus the $M_P$ term alone permits at least the capped width minus this error. Subtracting the other term's log from the capacity proves (19) in the stated range. Within $2^{-41}$ of the cap use its endpoint comparison at $D_{\max}$ with multiplier zero and allow the width perturbation below.

In mixed bands let the widths of stages 2 and 3 be $e x_j$ with $0\le x_j\le a_j$. The width $e x_2$ counts only deferred chain positions, even when all $d$ inherited axes also move to the third pivot. Let $\mathcal I$ at a stage sum $uI_0(y/u)$ over the tested sets of $Q_fQ_p$, of normalized lengths $u$ and zero counts $y$. If a next grid width $r$ exists, it fails. At that width let $\mathcal I_{\rm next}$ be the empirical deficit. The upper binomial estimate of §3.1 gives $1<2^r Q_pQ_f\le 2^{r-h\mathcal I_{\rm next}}$, so $r/h>\mathcal I_{\rm next}$. Only the two noncontrol chain sets can change, transferring mass $z\le1/Q_0+o(1)$ to deferral. Splitting off this mass increases the summed deficit by concavity. Merging it into a set of size $a$ reduces it by at most $(a+z)H(z/(a+z))\le H(z)$ by including the group indicator. At the last grid point use proximity to the cap. Since $H(1/Q_0)<52/Q_0$, we get $ex_j\ge\min(ea_j,\mathcal I)-53/Q_0$ in limits. Take $\lambda_j=\beta_j$ from §3.2 if $\mathcal I\le ea_j$, zero otherwise. The following quantity can therefore be added to a rate.
$$
 0\le\lambda_j(e x_j-\mathcal I)+53/Q_0. \tag{20}
$$
At $\lambda_j=0$ we may replace $x_j$ by $a_j$ within the mesh errors below.

## 3.6. Prices at the groups

**Charging one test at a time.** Use (F) at fixed widths and multipliers, bounding the continuations first for each actual profile. Terms without tested rows use empty products. In H take $p=\lambda_2=\lambda_3=x_2=x_3=0$. The profile fields specify all charged counts, including the three U outcomes in §3.3. For $\lambda=\lambda_j$ and a real $g$ constant on a tested set put
$$
 p_g=\Phi_\lambda'(g),\qquad W_0(g)=(2p_g)^{-\lambda},\qquad
 W_1(g)=(2(1-p_g))^{-\lambda}.
$$
For $i$ zeros among $a>0$ tests, the tangent to $I_0$ at $p_g$ and direct substitution give
$$
 2^{-\lambda a I_0(i/a)}\le W_0(g)^i W_1(g)^{a-i},
 \qquad \tfrac12[2^g W_0(g)+W_1(g)]=2^{\Phi_\lambda(g)}. \tag{R}
$$

After (20) replace each deficit factor by the product of $W_b(g)$ for its outcomes $b$. This needs no independence assumption. At an actual profile first bound the continuation in terms of the recorded counts. Then apply (F), keeping the retention branch fixed. All the summands are nonnegative, so for fixed width and multipliers we may drop the restrictions on how those choices were made. Legal guesses still require zero tests wherever ones are guessed. Keep the restriction on the base type until applying (K).

The product $Q_f(\nu\mid\pi)$ in (F) averages free tests as independent fair outputs. The remaining factor in (F) is $2^{h k_E}m_\pi$ with our normalized $k_E$. It sums core guesses under the chain trial and supplies one extension bit per early group. Thus apart from polynomial factors the cost is bounded by $2^\ell$ times the average over uniform $v_I,Z$ and the independent free chain entries, with each legal guess charged. This includes the zero core. No independence of the constructed tests is required. We calculate first as if all chain tests were independent fair bits and then prove the comparison with the chain trial.

**Prices in bits.** A tested flag with price $g$ at test zero and zero at test one costs $\Phi_\lambda(g)$ in the fair average by (R). Each surviving retained flag other than a control contributes one bit for its two guesses. Below we count the control guesses jointly with their quartet. At stage 4 include also one bit per surviving final flag for completions. All prices there use $\lambda=0$, giving the bound $2^{\ell+o(h)}(3/2)^z$ in §3.2 after the chain comparison.

With (6) put
$$
 C_2=\Phi_{\lambda_2}(1),\qquad U_3=\Phi_{\lambda_3}(1),\qquad
 F=\Phi_{\lambda_3}(\tau),\qquad D_3=U_3-F,\qquad
 P_C=\Phi_{\lambda_2}(U_3),\qquad P_F=\Phi_{\lambda_2}(F).
$$
Apart from $pe$, tag lengths and (20), stage 3 charges $U_3$ per entering retained flag and $F$ per other entering flag. Thus at stage 2 a noncontrol source flag costs $C_2$ retained and $P_F$ deferred. Each reserve flag costs $P_F$. In H we have $U_3=F=c$ so every entering stage-2 source flag costs $c$ and each reserve or pool flag costs $\phi(c)$, regardless of the third pivot choice.

In mixed bands write $k$ for the normalized pair count. Use $r_s=r_n=0$ on the regular branch and $r_s=\min(k,d)$, $r_n=d-r_s$ on the small branch, all normalized. Define
$$
 N'=N-4e c_E,\quad n_q=N'-2k,\quad
 t=(e(1-x_3)-k)/n_q,\quad f(t)=\Phi_{\lambda_2}(F+D_3 t).
$$
The stage-3 ungrouped window has length $e-k-r_n$ and defers $e x_3$ positions. By the minimum window and trailing rule its retained flag count is at most $(t-r_n/n_q)$ times the total number of ungrouped survivors up to mesh errors. Use $g=F+D_3(t-r_n/n_q)$ on those free tests at stage 2. Their charge is at most $\beta n_q f(t-r_n/n_q)$ by the pool permutation comparison.

**Late pairs.** Put $s=r_s/k$ for $k>0$, zero otherwise. The minimum window on the original selections retains at most $1-s$ times their total surviving flags up to mesh errors. Charge a surviving selected member $F+(1-s)D_3$ and every other survivor $F$. This uses the aggregate counts at each profile, allowing one weight (R) on the original selected free set even on the small branch. For origin and partner flags $o,t'$ the two charges at displacement $z=0,1$ are
$$
 V_s(0)=o f(1-s)+t' F,\qquad V_s(1)=oP_F .
$$
At zero the origin is selected and the partner test is zero. At one the partner is selected and its test is one. The origin uses a free test in both cases. In particular $f(1)=P_C$.

**Early quartets.** A surviving selected member costs one for its two guesses and every other survivor costs $F$. For a group with control $t$ and entering symbol $x$ use the standardized order of §3.3. At fixed $z$ the high bits of $w$ are fixed. Its low bit is a translation of $v_t$ since $T_x$ fixes 1. Keep the selection $s_E(a)$ at the effective symbol $a=w+\zeta_t$ with low bit $l$. Compute the member sums $A_0(l),A_1(l),A_2(l)$ over the flagged members at (control test, guessed discrepancy) $(0,0),(0,1),(1,0)$ with actual inputs $w=a,a+1,a$ respectively. Apply the four tests of §3.3 with this control test. Use $i=0$ for K and $i=1$ for U. Set
$$
 \begin{aligned}
 G_l&=\log(2^{A_0(l)}+i\,2^{A_1(l)})-A_2(l),&
 V(l)&=A_2(l)+\Phi_{\lambda_2}(G_l)-i C_2,\\
 a_l&=2^{A_0(l)}W_0(G_l),&
 b_l&=i\,2^{A_1(l)}W_0(G_l),\qquad d_l=2^{A_2(l)}W_1(G_l).
 \end{aligned}
$$
Use $\lambda=\lambda_2$ and $g=G_l$ in (R). For K only the origin uses the chain test, so $G_l$ equals its survival price when flagged and zero otherwise. Thus $g$ is constant on each of the two K sets and the unused test needs no weight. For U the class fixes all three sums. At each fixed guess change $v_t$ to $v_t+\zeta_t$ bijectively. At each effective low bit the legal guesses averaged over the fair control test contribute
$(a_l+b_l+d_l)/2=2^{V(l)+i C_2}$ by (R). This accounts for $C_2$ per flagged control separately from the member price.

**Comparison with the chain.** At fixed $v_I$ the dependence on the chain factors by position. Only a control factor uses that position's own input, with one distinct control per controlled group. Split $Z$ by its first one, including the all-zero case. Through the first one the inputs are fixed, each paying probability $1/2$, with tests zero. The next test if present is one. Later tests are independent fair even conditional on all inputs, by distinct free entries in the first-one column. Inputs after the first one stay uniform.

At a fixed noncontrol prefix input the ratio to the fair average including the input probability is at most $\Phi'_\lambda(1)\le2/3$ by (R), or $1/2$ for an unused test. At a fixed standardized control input of low bit $l$, with test zero, the two possible guesses use opposite effective low bits. Thus the contribution including the input probability is $q_l/2$, where $q_l=a_l+b_{1-l}$. This includes K because its second guess has coefficient zero. The fair average is $(q_l+q_{1-l}+d_0+d_1)/4$. Check
$$
              \frac{2q_l}{q_l+q_{1-l}+d_0+d_1}<1.054 .                       \tag{U}
$$
Use the displayed formulas at both statuses, all eight standardized inputs and all 16 flag words, for both choices of each multiplier in each mixed band. A prefix reaching a control already fixes every noncontrol. They number at least $.075\ell$, and there are at most $.417\ell$ controls. The product through the first one therefore costs at most the fair product since $.075\log(3/2)>.417\log(1.054)$. This includes the all-zero case. The forced test at one if present costs at most twice its fair average by nonnegativity. Summing over prefixes costs at most $2(\ell+1)$, including stages without controls.

**Two type bounds.** At displacement $z$ let $Y_z=2^{V_s(z)}$ for a pair and $Y_z=\operatorname{avg}_l 2^{V(l)}$ for a quartet. At $s=0$ put
$$
     R=\log\operatorname{avg}_zY_z,\qquad T=\log\max_zY_z .
$$
Use $T^{(s)}$ for the corresponding maximum price with the actual $s$, unchanged for controlled groups. After the low-bit averages the group product is constant on each base type. For regular types (K) uses the uniform term $|\mathcal T|2^{-m_c}$. For small types it uses $2^{-dh}$, since $d$ is now normalized. Thus the two contributions to the group average over the inherited input are bounded respectively by
$$
   S(h)2^{\sum R},\qquad
   S(h)\operatorname{poly}(h)\,2^{\sum T^{(s)}-dh}.                          \tag{21}
$$
The sums here are in individual bits. For the first term extend the type sum to the full symbol cube with uniform mass and factor over the groups. The second uses separate maxima and polynomially many types. Keep the corresponding ungrouped price on each branch. The proof needs no independence of the blocks of $Mv_I$.

**Finite group prices.** Calculate the following numbers separately at each of the eight choices of mixed band and multipliers $(\lambda_2,\lambda_3)$. For a group of $b'$ members and $Z=R,T$ define
$$
 c_j(Z)=\frac{b'}{j+1}\operatorname{avg}_{|W'|=j+1}Z(W'),\qquad 0\le j<b',
$$
where $W'$ is its flag set. Write $B(Z)$ for the largest of the first entries encountered while starting with this vector and repeatedly replacing each adjacent pair $u,v$ by $.46u+.54v$ until empty. The empty flag word has zero price. For independent flags of density $\beta>0$, $\bar Z/\beta$ is the expectation of the original coefficients at index $\operatorname{Bin}(b'-1,\beta)$ by the binomial formula. At $\beta\le.54$ this is at most $B(Z)$ by retaining trials first with probability $\beta/.54$, then succeeding at $.54$, conditioning on the number retained. The polynomial extends to zero. On the entire unit interval its derivative in absolute value is bounded by $(b'-1)\max_j|c_{j+1}-c_j|$ by differentiating the binomial weights. This is below $.01$ on pairs and $.15$ on quartets. Use §8 arithmetic on the four pair flag words and on the same standardized cases as (U). Standardization permutes flags, and the high-bit transformation permutes the four choices of $z$, because $T_x$ fixes the low unit vector.

With $b_*=f'(0)=D_3\Phi'_{\lambda_2}(F)$ define
$$
 \begin{aligned}
 r_*&=2P_F+b_*-B(R_{\rm pair}),&
 t_*&=P_C+F-2P_F-b_*,\\
 h_E(y)&=B(R_{\rm quartet,y})-4P_F,&
 H_E(y)&=B(T_{\rm quartet,y})-4P_F .
 \end{aligned}
$$
For $y=0,1$ use respectively K and U, extending the last two functions affinely. At every choice check
$$
 \begin{gathered}
 0<r_*<.07,\quad 0<t_*<.17,\quad .13<b_*<.15,\quad
 0<D_3<.28,\quad 0<C_2-P_F<.42,\quad F<.33,\\
 0<h_E(0)<h_E(1)<.17,\quad 0<H_E(0)<H_E(1)<.63,\\
 H_E(1)-H_E(0)>(t_*/\sigma)(\sigma_E(1)-\sigma_E(0)).
 \end{gathered}
$$
The pair maximum $T$ is attained at $z=0$ with mean $\beta(P_C+F)$. Hence the independent-flag prices obey
$$
 \begin{array}{c|cc}
       &\bar R/\beta&\bar T/\beta\\ \hline
 \text{pair}&\le 2P_F+b_*-r_*&=2P_F+b_*+t_*\\
 \text{quartet, status }y&\le4P_F+h_E(y)&\le4P_F+H_E(y)
 \end{array}                                                                \tag{22}
$$
with an addition to each upper bound for $\beta>.54$ of $.01(\beta-.54)$ on pairs and $.15(\beta-.54)$ on quartets. At $\beta=0$ both unnormalized charges vanish. The pool permutation gives these comparisons for actual groups up to mesh errors.

## 3.7. Combining the pool, source and reserve

**Small branch.** The pair maximum $T^{(s)}$ is also attained at $z=0$ since $f(1-s)\ge f(0)=P_F$. With a flagged origin the reduction is $f(1)-f(1-s)\ge s b_*$ by convexity. The flagged origin count is $\beta k$ up to permutation errors. Thus the pairs save at least $\beta b_*r_s$ within those errors, including $k=0$. Also $t-r_n/n_q\ge0$ by the third-pivot capacity. Convexity saves another $\beta b_*r_n$ by using $\beta n_q f(t-r_n/n_q)$ instead of $\beta n_q f(t)$. Together these save $\beta b_*d$ on this branch, in addition to $d$ from (21).

**Pool.** Put $b=e(1-x_3)$, $t'=b/N'$, $t_0=b/N$. In mixed bands $N'>.655$ and $e/N'<.113$, so $t\le t'$ since $N'\ge2b$ and $n_q=N'-2k$. Convexity gives
$$
 n_q[f(t)-f(0)]\le (N'-k/t')[f(t')-f(0)]
                    \le N'[f(t')-f(0)]-k b_* .
$$
Use continuity at zero. On $N'\le n\le N$ the negative derivative of $n[f(b/n)-f(0)]$ lies between zero and $.014(.113)^2/2<.0001$ by $0\le f''\le(\ln2)D_3^2/4<.014$. Replacing $N'$ by $N$ on the far right therefore costs at most $.0004 e c_E$.

Use the control window to mix quartet statuses at $\chi$. Put
$$
  h_*(y)=c_E(h_E(y)+.0004),\qquad H_*(y)=c_E(H_E(y)+.0004).
$$
Adding (22) cancels the $k b_*$ term. Using $f(0)=P_F$, the pool charge including the type gain from (21), up to the density and mesh errors below, is at most $\beta N f(t_0)$ plus
$$
 \begin{cases}
  e\beta h_*(\chi)-r_*\beta k&\text{regular},\\
  e\beta H_*(\chi)+t_*\beta k-d(1+b_*\beta)&\text{small}.
 \end{cases}
$$
The total additional charge in (22) for large density is at most
$e(.417\cdot.15+.882\cdot.01)(\beta-.54)_+\le .072e(\beta-.54)_+$ since $\beta\le1$.

**Pair count.** Define $u(y)=(\xi D-c_E\sigma_E(y))/\sigma$. After multiplying (A) by $\beta$ and normalizing, up to rounding,
$$
 \beta k=e\min\left(\beta(1-a_3),\max(0,D/\sigma+\beta u(\chi))\right).          \tag{23}
$$
This holds also at $\beta=0$ and the rounding error is at most $1/Q_0+o(1)$ even at arbitrarily small positive $\beta$. On the regular branch lower bound the minimum by dropping the inner maximum with zero. On the small branch upper bound it by dropping the outer minimum. Thus the respective extra terms are bounded by the maximum of $e[\delta_i+\beta\Gamma_i(\chi)]$ on rows $0,1$ and $2,3$ of
$$
 \begin{array}{c|cc}
 i&\delta_i&\Gamma_i(y)\\ \hline
 0&0&h_*(y)-r_*(1-a_3)\\
 1&-r_*D/\sigma&h_*(y)-r_*u(y)\\
 2&(t_*/\sigma-1)D&H_*(y)+t_*u(y)-b_*D\\
 3&-D&H_*(y)-b_*D .
 \end{array}
$$
Each $\Gamma_i$ is affine nondecreasing in $y$, including row 2 by the last strict coefficient check.

**Source.** Every entering source flag retained at stage 2 costs $C_2$, including U controls. The error of the control window transfers to the noncontrols, so the trailing rotation defers at least $\chi e x_2$ flags up to mesh errors. Each deferred flag costs $P_F$. Adding the reserve gives
$$
               eP_F\mathbb E a+e\chi(C_2-P_F)(1-D-c_E-x_2)
$$
as an upper bound up to these errors. At a fixed option put
$$
 A_o(y)=f(t_0)+\frac eN\Gamma_i(y),\qquad
 v_*=P_F+(C_2-P_F)(1-D-c_E-x_2).
$$
In H use just $\delta_i=0$ and $A_o=P_F$, with no density error. The charge after the first pivot apart from tags, terminal $pe$, widths and the stated errors is at most the maximum over options of
$$
            N\beta A_o(\chi)+eP_F\mathbb E a+e\chi(v_*-P_F)+e\delta_i .        \tag{24}
$$
We have $1-D-c_E>.41$ since in mixed bands $D\le.24$ and $c_E\le(.925-D)/2$, while in H $D\le.5$. Thus $v_*>P_F$. By monotonicity and (18) replace $\chi$ by $x$ within mesh errors.

**First width and density.** Use a trial $\lambda\in(0,1)$ in (19), zero within $2^{-41}$ of the cap. Add $e\lambda$ times its slack when used. For mixed cases the vertex tests below give $A_o(y)<.21$ everywhere. Thus the maximizer $\Phi'_\lambda(A_o(x))$ is below $.537$. By $I_0''\ge4/\ln2$ the unused slack in
$$
           N[\beta A_o(x)-(1+\lambda)I_0(\beta)]\le N\Phi_\lambda(A_o(x))
$$
when $\beta>.54$ is at least $2N(\beta-.537)^2/\ln2$. This pays the entire density error $.072 e(\beta-.54)$ since $N>10 e$ and $(\beta-.537)^2\ge4\cdot.003(\beta-.54)$. The variational inequality applies directly elsewhere.

Use the chord of $\Phi_\lambda$ at $A_o(0),A_o(1)$. Put
$$
 v_0=v_*+\frac Ne[\Phi_\lambda(A_o(1))-\Phi_\lambda(A_o(0))],\qquad
 v_1=P_F .
$$

Set $v^\pm_0=P_F+(1\pm\theta)(v_0-P_F)$ and $v^\pm_1=P_F$. Then the combined site charge is
$$
 P_F\mathbb E a+(v_0-P_F)x=\mathbb E\left[a_1v_q^++a'_2v_q^-\right].
$$
Together with the first charge, (6), (20), (24) and two more tags, the bound for each option at positive $e$ is
$$
 \begin{aligned}
 &e\left[1.5+p+H(P,W\mid U)+\lambda E_0
      +\mathbb E\left[a_1v_q^++a'_2v_q^-\right]-(1+\lambda)\mathcal B\right.\\
 &\qquad\left.{}+\lambda(D-1.5)+\delta_i+\lambda_2x_2+\lambda_3x_3\right]
     +N\Phi_\lambda(A_o(0))+2^{25}/Q_0+e2^{-38}+o(1).
 \end{aligned}                                                               \tag{25}
$$

**Mesh allowances.** In units of $1/Q_0$ the pool permutation uses $2\cdot4+2\cdot8\cdot16+2<300$ flag counts, including ungrouped singletons. Allow twenty units per count charged at 100 each for the means, maxima, flagged origins and ungrouped contribution, since individual group log prices have magnitude below eight. Allow 200 units for the control window and mixture, ten for (23), eight for (18) and twenty for other windows and rotations. Indeed the control error transfers without division loss, the small-branch windows use total survivor counts with coefficients at most one, and (24) has coefficient below $e$ in $\chi$ by the group constants and $c_E<.417$. Allow $53$ per use of (20) and $4\cdot53$ per capped substitution there, since (24) and the width charges have total width coefficient at most $4e$ per $x_j$. All fit $2^{25}$. At the first width lose at most $e2^{-41}$ from (19) or replace $D$ by its cap endpoint within $2^{-41}$. In the latter comparison $\theta=0$ and $c_E$ has slope $-1/2$ in mixed bands. The slopes of $\delta_i,\Gamma_i(x)$ in $D$ have magnitude at most one since $\frac12(.63+.0004)+(.17/.219)(.139+.455/2)+.15<1$. Thus (24) after replacement of $\chi$ by $x$ varies by at most $4e2^{-41}$, also in H. These fit $e2^{-38}$.

**Endpoints.** In mixed bands use the following $D$ intervals for uncapped comparisons and the fixed value of $\theta$ on each. The trial numbers refer to §3.8.
~~~
trial Dlo    Dhi    theta
0     0      .040   0
1     .040   .065   .26
2     .065   .078   .54
3     .078   .0925  .74
4     .0925  .130   1
5     .130   .160   1
6     .160   .200   1
7     .200   .240   1
~~~
At the mixed cap use trial 8, $D=.24$, $\theta=0$. In H use trial 9 for $[0,.5]$ uncapped and trial 10 at the cap $D=.5$, both with $\theta=0$. At shared endpoints either applicable comparison suffices. We have $(1+\theta)(1-D-c_E)\le1$ by the left endpoints and monotonicity. In particular the choice $\theta=1$ requires only the first list. The function $c_E$ is affine on each interval because $.0925$ is a breakpoint.

Fix the empirical law and all discrete trial choices, including $\lambda$. Thus $x$ is fixed. In mixed bands take $(\lambda_j,x_j)$ among $(0,a_j),(\beta_j,0),(\beta_j,a_j)$, with all four entries zero in H. Take both endpoints of the applicable $D$ interval and the band of $e$. Indeed, with the multiplier pair fixed, the constants in (22) are fixed. For $y=0,1$ the expression $N A_o(y)$ is separately convex in $e,D,x_2,x_3$ because $N f(e(1-x_3)/N)$ is a convex perspective with separately affine arguments and $e\Gamma_i(y)$ is separately affine. Thus the upper tests $N A_o(y)<.21N$ at mixed vertices suffice throughout. The chord in (25) is a convex combination with fixed weights $1-x,x$ of the perspectives $N\Phi_\lambda(A_o(y))$ increasing in $N A_o(y)$, plus separately affine terms. The same endpoint reduction follows even when extrapolating past the original branch conditions. As $e$ goes to zero in A, $p=1$ and $A_o(y)$ tends to $P_F<.21$. The limit of the entire expression including the mesh is at most
$$
             \phi(\phi(\phi(c)))+2^{-25}=\log(17/16)+2^{-25}<C_* .
$$

## 3.8. Conditional entropy bounds and trial numbers

At each positive vertex use the auxiliary deficit in (25). Given $U,P,W$, the first test and any repetition are fixed. The variational formula in §3.5 applied to the remaining test when present gives
$$
 \mathbb E[a_1v_q^++a'_2v_q^-]-(1+\lambda)\mathcal B\le\mathbb E V_{UPW},
 \qquad
 V_{uPW}=(1-W)[v_q^++(r_u-1)v_q^-]+(2-r_u)\Phi_\lambda(v_q^-).
$$
Thus a repeated zero contributes both site prices, with its entropy counted once.

The full bucket matters here. Conditioning on $A$ can only decrease $H(W\mid P,U)$, so
$$
 H(P,W\mid U)+\lambda E_0
 \le H(P\mid U)+\lambda H(P\mid A,U)+(1+\lambda)H(W\mid P,U).
$$
Define $\mathcal L_s(X,Y)=s\log(2^{X/s}+2^{Y/s})$ for $s>0$ and $\mathcal L_0(X,Y)=\max(X,Y)$. The elementary inequality $sH(t)+(1-t)X+tY\le \mathcal L_s(X,Y)$ follows from nonnegativity of binary relative entropy or directly by differentiation.

Use seven trial numbers $\lambda,b_0,b_1,b_2,g_0,g_1,g_2$ and table index $j$ from a row below. Take $\lambda$ and $j$ common throughout the corresponding vertex reduction. At the individual vertex set
$$
 \begin{aligned}
 b&=b_0+10b_1(v_*-.45)+100b_2(P_F-.17),\\
 \gamma&=g_0+10g_1(v_*-.45)+100g_2(P_F-.17),\\
 T_{uP}&=\mathcal L_{1+\lambda}\big(
         V_{uP0}+\gamma(P-1/2),\,V_{uP1}+\gamma(1/2-P)\big).
 \end{aligned}
$$
As $q=P+W$ is balanced, the mean added price $\gamma(q-1/2)$ vanishes. Apply $\mathcal L_{1+\lambda}$ to $W$ conditional on $U,P$, leaving the mean charge $T_{UP}$. Write $\mathcal D=\mathcal D^{(j)}$ for the chosen table. For each $u$ take
$$
 t_u=\max\left(2^{T_{u1}-\mathcal D(1,u)-b},\quad
      \frac1{1+2^{(T_{u0}-T_{u1})/(1+\lambda)}}\right).
$$
Charge $H(P\mid U)$ by the cross entropy at these trial one-probabilities. At $A=1$ we have $P=1$, so the resulting price minus $\mathcal D(1,u)$ is at most $b$. At $A=0$ also absorb $\lambda H(P\mid A,U)$ by $\mathcal L_\lambda$, obtaining
$$
 Z_u=\mathcal L_\lambda(T_{u0}-\log(1-t_u),\,T_{u1}-\log t_u)-\mathcal D(0,u).
$$
These statements include $\lambda=0$. Since $A$ is balanced, subtracting $e\mathbb E\mathcal D(A,U)$ in (25) requires only the four tests
$$
 1.5+p+\lambda(D-1.5)+\delta_i+\lambda_2x_2+\lambda_3x_3+
 \frac{N\Phi_\lambda(A_o(0))+2^{-25}-C_*}{e}+\frac{b+Z_u}{2}<0. \tag{26}
$$
The same selected window passes (H) for every table. The tolerance in (H) is affine after multiplying by $e$.

Each trial is common to all four options and both mixed bands where applicable. The index $j$ in §4.4 starts at zero. All entries are exact decimals.
~~~
trial j lambda b0 b1 b2 g0 g1 g2
0 0 0.995002 -1.911899 0.014640 0.010367 0.130971 0.237793 -0.010550
1 0 0.823807 -2.062115 0.021483 0.010286 0.278524 0.351154 -0.004561
2 0 0.690727 -2.177866 0.024477 0.008768 0.188809 0.195980 -0.010523
3 0 0.630537 -2.235545 0.017044 0.012400 0.156060 0.154608 0.059670
4 1 0.419941 -2.478601 0.021664 0.012594 0.414270 0.403326 0.084119
5 1 0.362896 -2.519247 0.028279 0.014306 0.420541 0.356282 0.126984
6 2 0.127681 -2.705072 0.025124 0.008549 0.486760 0.391547 -0.045576
7 2 0.122583 -2.704012 0.028200 0.009878 0.547370 0.421699 0.024180
8 3 0.000000 -2.798813 0.042148 0.007480 0.831558 0.637343 -0.017515
9 2 0.133250 -2.500927 0.042106 -0.004083 0.249286 0.119596 -0.020841
10 3 0.000000 -2.501407 0.024952 -0.011383 0.249521 0.419984 -0.017274
~~~
At each positive mixed $e$ endpoint this gives $(8\cdot2+1)\cdot4\cdot3^2\cdot4=2448$ comparisons. Take $.0625$ for A and both $.0625,.0738$ for B. H gives $(2+1)\cdot4=12$ per endpoint at $.0738,.195$. The 7,368 comparisons have slack above $.0000099$, covering $2^{-38}+10^{-10}$. All trial one-probabilities are in $(.48,.92)$. Use §8's interval arithmetic throughout, evaluating $\mathcal L_s(X,Y)$ at $s>0$ as $Y+s\log(1+2^{(X-Y)/s})$. The exponent inside has absolute value below 28, so compute $2^z$ as $((2^{z/4})^2)^2$. This proves (8).
