# Section 3 continued. Raw enumeration and its rate

This proves (8) of proof.md for the algorithm of hidden.md. Section numbers 3.1–3.3 refer to hidden.md. Here $e$ is the positive hidden split parameter.

## 3.4. The initial width and nominal rates

In §§3.4–3.5 divide positional lengths and zero counts by $h$, and use rates per $h$. In particular the later pivot length is now $e$ up to $o(1)$, and the first tag length is $e/2+o(1)$. The number of slots per parent and all polynomial factors contribute only $o(1)$ since depth is fixed. Keep $c,\tau$ as in (6). Put
$$
 I_0(t)=1-H(t),\qquad
 \phi(a)=\log((1+2^a)/2),\qquad \Phi_b(a)=(1+b)\phi(a/(1+b))
 =\max_{0\le t\le1}\{at-(1+b)I_0(t)\}.
$$
The maximum follows by differentiation. Thus $\Phi_b$ increases in $a$, is convex, and decreases weakly in $b\ge0$. For $0\le x\le y$ the difference $\Phi_b(y)-\Phi_b(x)$ also decreases weakly in $b$, by integrating the derivative in the argument, $1/(1+2^{-a/(1+b)})$ for $a\ge0$.

From (6) the terminal bound after the third projection at total uncertainty $z$ is $pe+\tau z+o(1)$ for any $p\in[0,1]$, with $\tau=1-p(1-c)$.

### 3.4.1. Saturation of the first quotient

Pass to convergent subsequences of empirical tables, lengths and counts as needed, holding fixed the range and finite case labels. Write $N=1-e,\ b=\xi_s e,\ N_o=N-b$. On each nonempty part the limit of $\Pr(A=1\mid J_0)$ is $1/2$ by the slabs. Define
$$
 h_H=\xi_s H(P\mid A,U,J_0=\mathcal H),\qquad
 h_O=(1-\xi_s)H(P\mid A,U,J_0=\mathcal O)
$$
with zero contribution from an empty part. Because $P\ge A$, each is at most half the corresponding part weight. Let $s_o$ be the ordinary uncertainty after the first mask, i.e. the ordinary zero count divided by $h$, and put $I_o=N_o I_0(s_o/N_o)$.

In the mixed ranges the actual normalized inherited length $d=k_{t,w}/h$ satisfies
$$
 e/2\ge d\ge e(1/2-h_O)-\max(0,e h_H-I_o)-e\,2^{-41}-o(1). \tag{18}
$$
Indeed by (17) and the binomial bounds, $\log M_J/h\le e h_J+o(1)$ and $\log Q_o/h\le-I_o+o(1)$. The first tag has only $o(h)$ more bits than the marked part. The slot and rank losses are subexponential and the width rounding loses at most $e\,2^{-41}+o(1)$. Use the analytical parameters
$$
 \begin{array}{c|c|c|c}
  s & \text{condition}&\rho&\delta_1\\ \hline
  0 & I_o\le e h_H&1-2h_O-2h_H&I_o\\
  1 & I_o>e h_H&1-2h_O&0 .
 \end{array}
$$
In range H take $s=0,\rho=1-2h_O,\delta_1=0$ using the bound $N_t$ directly. In all cases $0\le\rho\le1$ and
$$
 d\ge d_0+\delta_1-e\,2^{-41}-o(1),\qquad d_0=e\rho/2,\quad
 0\le\delta_1\le g_1 e,\quad g_1=.25 .
$$
Here $g_1$ and $\delta_1$ are for the estimates only. There is no deferred first tag coordinate. The ordinary factor in (S) contributes exponent $-I_o$. The extra two marked factors will be used in §3.4.6.

### 3.4.2. Three prices for the two group sizes

Use the following constants along with the choices $r_j,\sigma_j,g_c$ in §3.3.2 and $g_2,g_3$ of §3.2.
~~~
range  p      a1       a2       beta1     beta2     beta3
A      1      .52025   .54544   .20937    .20569    .07358
B      .9479  .5224    .5478    .20658    .20327    .07056
H      0      0        0        0         0         0
~~~
In the mixed ranges define
$$
 L=\frac{r_4-r_2}{\sigma_4-\sigma_2},\qquad
 (L_1,Q_1)=(r_2/\sigma_2,0),\quad
 (L_2,Q_2)=(L,(r_2-\sigma_2 L)g_c),\quad
 (L_3,Q_3)=(0,r_4 g_c).
$$
The three options here refer to the allocation problem (17a), distinct from the stage indices. One has $0<L<.17<r_2/\sigma_2<1$ and $r_2-\sigma_2 L>0$ by rational arithmetic. With normalized $d,k_j$ and $y=u/n$ from (17a), the maximum saving obeys
$$
 y(r_2 k_2+r_4 k_4)\ \ge\
 \min_{i=1,2,3}(L_i d+Q_i e\,y)-2/Q_0-o(1). \tag{19}
$$
At $y=0$ this uses option 3. Otherwise divide both costs and gains in the continuous problem by $g_c e y$, putting weights $k_j/(g_c e)$ on the two points $(\sigma_j,r_j)$ and the unused weight on $(0,0)$. Their upper boundary has slopes $r_2/\sigma_2,L$, followed by a constant ray for a cost budget beyond $\sigma_4$. This gives the stated minimum. Rounding both counts down to the grid gives the loss in (19). Use the sole option $i=0$ with $L_i=Q_i=0$ in range H.

For each option and each pair of binary mask bits $\epsilon_2,\epsilon_3$ use
$$
 \lambda_1=\begin{cases}
 \beta_1+\min(.17,L_i)&s=0,\\
 0&s=1 ,
 \end{cases}\qquad
 \lambda_j=\epsilon_j\beta_j\ (j=2,3),\qquad c_j=\Phi_{\lambda_j}(1).
$$
The masks and $p$ are for analysis only. Set $F=\Phi_{\lambda_3}(\tau)$, $D'_3=c_3-F$ and define, for $n$ a remaining fresh length and $n_0=N-e+d_0$,
$$
 A_3(n)=F+D'_3 e/n,\qquad H_i(n)=\Phi_{\lambda_2}(A_3(n))-Q_i e/n,\qquad
 F_2=H_i(n_0),\quad C=c_2,\quad A=F_2+(C-F_2)(e-d_0)/N.
$$
Here $A,C$ denote local prices. When used inside an empirical probability $A$ still denotes the anchor bit. Set
$$
 T_{i,s}(e,\rho)=\max_{\epsilon_2,\epsilon_3}\left[
 N\Phi_{\lambda_1}(A)-eL_i\rho/2
 -e\sum_{j=2}^3(1-\epsilon_j)\beta_j g_j\right].\tag{C}
$$

Write $r_H=\Pr(P=1\mid J_0=\mathcal H)$ in the mixed ranges. Then $1/2\le r_H\le1$ in the limit. Use $r_H=0$ on range H. The incidence prices use $d_H$ from this table and $\pi=\pi_S$ in the saturated case $s=1$, $\pi=\pi_i$ if $s=0$.
~~~
range d_H   pi_S    pi_1    pi_2     pi_3
A     .206  .10745  .10995  .10971   .1091
B     .2012 .10478  .10742  .107105  .1065
~~~
Take $d_H=\pi=0$ in range H. We prove the following raw rate bound. Maximize it over the applicable option $i$, always using the same $s$ and $\rho$ as in §3.4.1.
$$
 (3.5+p-(1-H(P\mid J_0,U)))e+
 T_{i,s}(e,\rho)-\xi_s e(d_H r_H-\pi)
 +262144/Q_0+4e\,2^{-41}+o(1). \tag{L}
$$
The fixed contributions before the uncertainty prices are $eH(P\mid J_0,U)$ for the references, $e/2$ for the first tag, $2e$ for the next two tags and $pe$ from (6).

**Shortfall parameters.** Set $f_0=1,\ f_1=a_1,\ f_2=a_1a_2$. On each mixed range use $e_-,e_+$ for its two endpoints, including zero for the lower endpoint of A. Define
$$
 C_3=\Delta_3=\Phi_{\beta_3}(1)-\Phi_{\beta_3}(\tau),\quad
 C_2=\Phi_{\beta_2}(1)-\Phi_{\beta_2}(\phi(\tau)),\quad
 \Delta_2=\Phi_{\beta_2}(1)-\Phi_{\beta_2}(c).
$$
We verify
$$
 \beta_1\le C_2 f_1,\qquad \beta_2\le C_3 f_2+\Delta_2 f_1,\qquad
 \beta_3\le\Delta_3 f_2. \tag{A}
$$
Put $N_{\min}=1-(2+4g_c)e_+$ and $N_*=1-1.5e_+$. Use lower prices $B_3,B_2$ defined by
$$
 B_3=\Phi_{\beta_3}(\tau)+(1-g_c)e_-C_3,\qquad
 F_-=\Phi_{\beta_2}(\Phi_{\beta_3}(\tau)+e_- C_3)-r_4g_c e_-,
$$
$$
 B_2=F_-+\frac{e_-}{4(1-1.5e_-)}(\Phi_{\beta_2}(1)-F_-).
$$
Define
$$
 \omega_3=C_3(g_3+g_2)e_+/N_{\min},\qquad
 \omega_2=\omega_3a_2+(\Delta_2g_2+C_2g_1)e_+/N_*.
$$
For $\beta'_1=\beta_1+.17$, $\beta'_2=\beta_2$ check $0<\omega_{j+1}<B_{j+1}$ and
$$
 a_j\omega_{j+1}\le\Phi_{\beta'_j}(B_{j+1})-\Phi_{\beta'_j}(B_{j+1}-\omega_{j+1})
 \qquad (j=1,2).\tag{B}
$$
In range H set $C_j,\Delta_j,\omega_j$ to zero and omit the lower-price tests. Inequalities (A) and the difference comparison of (B) then hold with both sides zero.

### 3.4.3. Two steps with deferred positions

In this section upper bounds suppress the additive grid errors totaled in §3.4.6 and vanishing terms from integer rounding. The number of profiles is polynomial, the slot losses are subexponential at bounded depth and all price maxima have boundedly many alternatives. Thus one may first bound each alternative at fixed earlier history, using sums of costs in place of maxima before summing over tags.

For a later width test the product of tested masses satisfies $Q\le 2^{-h\mathcal I}$ where
$$
 \mathcal I=R I_0(r/R)+B I_0(t/B)+\sum_\nu u_\nu I_0(w_\nu/u_\nu).
$$
Here $R,B$ are the uncertain retained and deferred pivot lengths before this test, $r,t$ their counts of surviving uncertainty, and $(u_\nu,w_\nu)$ are the one or three fresh free-row groups and counts. Empty groups contribute zero. For the normalized chosen width $\delta_j$ at $j=2,3$,
$$
 \min(e g_j,\mathcal I)-53/Q_0-o(1)\le\delta_j\le e g_j+o(1). \tag{7}
$$
A next grid step, if any, fails the test, so that next width exceeds its own deficit by the binomial upper bound. The fresh groups and symbols do not change. Moving normalized mass at most $\eta\le1/Q_0+o(1)$ between the pivot counts decreases the deficit by at most $H(\eta)$. Splitting off the moved group increases deficit by concavity, then merging it into the deferred group increases the entropy term by at most $(B+\eta)H(\eta/(B+\eta))\le H(\eta)$ by the chain rule with the group indicator. Since $H(1/Q_0)<52/Q_0$, this proves (7), including the single grid loss. At the last grid point the cap gives (7).

**Basic pivot and fresh estimates.** Write $x_2=c,\ x_3=\tau$. Use $r+x_j t$ for the cost of surviving pivot uncertainty. For stage 3 this follows from (6), since only retained ones need guessing immediately. For stage 2 it follows from the stage-3 estimate below, which prices incoming inherited uncertainty at most $c$. Add and subtract $\Delta_j B$. We have $c_j-\Phi_{\lambda_j}(x_j)\ge\Delta_j$ by difference monotonicity. Thus the variational formula gives
$$
 r+x_j t+\Delta_j B-(1+\lambda_j)[R I_0(r/R)+B I_0(t/B)]
 \le c_j(R+B).
$$

Let an ordinary window of length $m$ in $N'$ positions with $s'$ uncertain have $a$ uncertain and $a_*=ms'/N'$. It contains all $\delta_j$ deferred positions. Using $a\le a_*+1/Q_0+o(1)$ and the trailing estimate in §3.3 gives
$$
 B\ge f_{j-1}\delta_j-(a_*-a)_+
       -(\delta_j/N')(N'f_{j-1}-s')_+-1/Q_0-o(1).
$$
Indeed use $B\ge a\delta_j/m-1/Q_0-o(1)$ and $\delta_j\le m$, with the assertion direct for the empty window. Here $(u)_+=\max(u,0)$. If the remaining ordinary uncertain positions cost at most $\Phi_{\lambda_j}(x_j)$ per position, the loss $\Delta_j(a_*-a)_+$ from this bound is absorbed on replacing $a$ by $a_*$ in the ordinary price. The window's cost coefficient is $c_j$, larger by at least $\Delta_j$. Inherited uncertain positions are retained, and cost at most $c_j\le c$ each. Other positions forced into the pivot before the ordinary window cost $c_j$ per uncertain position.

In the tag count we pay $e-\mathcal I$ up to $o(1)$, retaining $Q_c$ separately on the grouped step. The saving $\Delta_3 B$ at stage 3, or $\Delta_2 B+C_3 f_2\delta_2$ at stage 2, is at least $\beta_j\min(e g_j,\mathcal I)$ up to the shortfalls just described and the grid allowance, by (A) and (7). The additional stage-2 saving is derived below. Thus use the larger of $-\beta_j\mathcal I$ and $-\beta_j e g_j$. The first gives the multiplier $1+\lambda_j=1+\beta_j$ on the information terms, and the second gives $1+\lambda_j=1$ with the constant mask penalty in (C). For example, on the grouped step the profile count times this width discount is bounded, apart from the stated shortfall and mesh charges, by $2^{\ell+o(h)}Q_c(T)Q\,2^{-h(\epsilon_2\beta_2\mathcal I+(1-\epsilon_2)\beta_2e g_2)}$ before the surviving bits are priced. Only the five binomial factors in $Q$ earn the information discount. The control mass $Q_c(T)$ occurs once, without an extra power. This justifies the coefficients even for profile-dependent widths.

At stage 3 the remaining fresh cost follows immediately by maximizing $\tau w-(1+\lambda_3)u I_0(w/u)$, giving $uF$. At $j=1,2$ the following applies to an ordinary group of size $u$ with $w$ remaining uncertain and ambient length $n'$. For a price $A'\ge B_{j+1}$ on the mixed ranges use
$$
 A' w+\omega_{j+1}(n' f_j-w)_+-(1+\lambda_j)u I_0(w/u)
 \le u\Phi_{\lambda_j}(A')+\omega_{j+1}a_j(n'f_{j-1}-u)_+ .\tag{F}
$$
Expand the positive part as a maximum. The two bounds are $u\Phi_{\lambda_j}(A')$ and $\omega_{j+1}n'f_j+u\Phi_{\lambda_j}(A'-\omega_{j+1})$. The difference comparison of (B) holds at $A'$ by convexity and $\lambda_j\le\beta'_j$. Apply $f_j=a_j f_{j-1}$. This includes $u=0$. In range H this is just the original variational formula.

### 3.4.4. Pricing the two alphabets together

Keep $N=1-e$, $n=N-e+d$ and $n_0=N-e+d_0$. At entry to stage 2 write $s_a,s_u$ for the selected and unselected special uncertainties, each drawn from length $b/2$ up to $o(1)$. The ordinary window of length $m=e-d-b/2$ has $a_o$ uncertain and $a_*=m s_o/N_o$. Thus the uncertainty outside the stage-2 pivot before testing is
$$
 u=s_o-a_o+s_u\ge(n-b/2)s_o/N_o+s_u\tag{P}
$$
up to the mesh error. In the mixed ranges put $y=u/n$, $k=k_2+k_4$ and $n_q=n-2k_2-4k_4$. Use zero group sizes in H. Among those $n_q$ outside positions let $u_q,w_q$ be the before and after uncertainty counts in stage 2. The block condition gives $|u_q-n_q y|\le6/Q_0+o(1)$. Let $w_b$ be the total uncertainty in the groups after masking and $a_b$ the part among selected members.

**Applying stage 3.** The ordinary stage-3 window has length $e-k-\delta_2$ in $n_q$ positions with $w_q$ uncertain. It contains every stage-3 deferral. The other $k$ selected members contribute $c_3 a_b$ to the pivot price and the unselected members contribute $F(w_b-a_b)$. Write
$$
 A_q=F+D'_3(e-k)/n_q,\qquad
 \Omega_3=\Delta_3g_3 e_+/N_{\min}
$$
with $\Omega_3=0$ on H. For one mask the stage-3 argument of §3.4.3 gives, apart from the fixed stage lengths and mask penalty,
$$
 c r_0+[A_q-D'_3\delta_2/n_q]w_q+
 \Omega_3(n_q f_2-w_q)_++F w_b+D'_3a_b .
$$
Here $r_0$ counts uncertainty inherited from stage 2, and $D'_3\ge C_3$. The trailing shortfall uses only the ordinary window and $n_q\ge N_{\min}$ in the mixed ranges. This proves the inherited charge used for stage 2. In the negative term use $-C_3 f_2\delta_2$, paying at most $(C_3g_2 e_+/N_{\min})(n_q f_2-w_q)_+$ in those ranges. Together the shortfalls fit $\omega_3$. This supplies the additional stage-2 width saving used in §3.4.3.

Apply (F) to $A_q,n_q,u_q,w_q$. We have $A_q\ge B_3$ in the mixed ranges by $(e-k)/n_q\ge(1-g_c)e_-$, and $A_q\le c$ since $e-k\le n_q$. The resulting outside charge, up to the mesh errors, is at most
$$
 y n_q\Phi_{\lambda_2}(A_q)+\omega_3a_2(n f_1-u)_+,
$$
using $(n_q f_1-u_q)_+\le(n f_1-u)_++6/Q_0+o(1)$.

**Origins and controls.** In the mixed ranges write $P_C=\Phi_{\lambda_2}(c_3)$ and $P_F=\Phi_{\lambda_2}(F)$. For a fixed control type use the variational formula at $c_3,F$ with the two origin-group deficits. This prices each initially uncertain origin at $P_C$ if selected and $P_F$ otherwise. There is no ordinary-window shortfall on these positions. More explicitly in individual bits let $I=m I_0(w/m)$ and $q(m,w)$ be the free-bit binomial mass. For unit price $v$ put $a=v/(1+\lambda_2)$ and $p'=2^a/(1+2^a)$. Then
$$
 q(m,w)2^{vw-\lambda_2 I}
 =\Pr[\operatorname{Bin}(m,p')=w]\,2^{m\phi(a)+\lambda_2(aw-I)}
 \le \Pr[\operatorname{Bin}(m,p')=w]\,2^{m\Phi_{\lambda_2}(v)}.
$$
This includes the empty group by continuity. Dropping count restrictions only increases the sum. Every uncertain nonorigin with zero test contributes $F$ since it has to be outside the pivot.

Let $A_T$ be the exponential of these combined bit charges to base two. It is fixed by the control type $T$. Restoring integer control length $m_c$ and using $dh$ input bits with $d$ normalized, (K) gives
$$
 \sum_T Q_c(T)A_T
 \le 2 S(h)\left[\sum_T 2^{-m_c}|T|A_T+2^{-dh}\sum_T A_T\right].
$$
The uniform-symbol sum factors over groups. Use $a',b'$ for the numbers of initially uncertain nonorigins and origins of one group of size $j$. In individual bits its log factors are
$$
 R_2(a',b')=\log\left((2^{b'P_F}+2^{a'F+b'P_C})/2\right),
$$
$$
 R_4(a',b')=\log\left(2^{a'\phi(F)+b'P_F}
   +(2^{a'F}+1)(2^{b'P_C}-2^{b'P_F})/8\right).\tag{Q}
$$
In a pair the nonzero increment selects a certain member and leaves the origin unselected. Zero selects the origin and leaves the nonorigin unchanged. In a quartet, first charge the origin at its unselected price. The three nonorigin tests are independent under the uniform law by the table in §3.3.2. The two increments selecting the origin yield all zero and all one test bits. Correcting just the two terms gives (Q).

Put $R_j=R_j(j-1,1)$. For both sizes,
$$
 R_j(a',b')\le a'\phi(F)+b'\big(R_j-(j-1)\phi(F)\big).
$$
At $b'=0$ there is equality. Write $X=2^F,\ M_0'=(1+X)/2,\ Y=2^{P_C},\ W=2^{P_F}$. For pairs with $b'=1$ use
$$
 (W+XY)/2-M_0'(W+Y)/2=(X-1)(Y-W)/4\ge0 .
$$
For quartets the normalized factor $2^{R_4(a',1)}/(M_0')^{a'}$ is $W+(Y-W)(1+X^{a'})/(8(M_0')^{a'})$. It increases weakly with $a'$ since $2(1+X^{a'+1})-(1+X)(1+X^{a'})=(X-1)(X^{a'}-1)\ge0$.

Each translation switch balances the origins up to mesh errors. Thus the uniform-symbol sum has rate at most $y\sum_j k_j R_j$. For the other term from (K) there are polynomially many types, with log price at most $a'F+b'P_C$ for any symbol. In §3.5 we check for each size and mask
$$
 (j-1)F+P_C-R_j\le\sigma_j,\qquad
 jP_F+(c_3-F)\Phi'_{\lambda_2}(F)-R_j\ge r_j .\tag{R}
$$
The first comparison and (17a) give the same bound for the second term of (K), since
$$
 y\sum_j k_j((j-1)F+P_C)-d\le y\sum_j k_j R_j .
$$
There is one cap for the two sizes together. The actual controls need not be independent.

**Combining the prices.** In $n_q\Phi_{\lambda_2}(A_q)$ increase the two group counts successively from zero. At the current counts use $t=(e-k_2-k_4)/n_q$. The negative partial derivative in $k_j$ is
$$
 j\Phi_{\lambda_2}(F+D'_3 t)+(1-jt)D'_3\Phi'_{\lambda_2}(F+D'_3 t).
$$
Its derivative in $t$ is nonnegative on $[0,1/4]$ by convexity. This covers the whole rectangle up to the final counts since $n\ge4e$ and $k\le e$. Use $t=0$ and (R), then integrate. After adding the groups we save at least $y\sum k_j r_j$. By (19), the total fresh charge in stage 2, apart from the width credit, is bounded by the largest over $i$ of
$$
 H_i(n) u-L_i d+\omega_3a_2(n f_1-u)_+ . \tag{20}
$$
This holds also on H with $k=0$ and no group discount, directly by the ordinary calculation.

### 3.4.5. Passing the price through the whole first quotient

We use $H_i$ from §3.4.2. On each mixed range the derivative of $\Phi_{\lambda_2}(F+D'_3 x)-Q_i x$ is at least $C_3/2-Q_i>0$ for $x\ge0$ by §3.5. Hence $H_i$ decreases in $n$ and is bounded below by $F_-$ since $e/n\ge e_-$. For both $H_i(n)$ and $F_2=H_i(n_0)$ use
$$
 H_i(n),\ F_2\ \le\
 \phi\left(\phi(\tau)+\frac{e_+}{1-2e_+}(c-\phi(\tau))\right).
$$
Indeed $F\le\phi(\tau)$, $c_3\le c$, $n,n_0\ge1-2e_+$, and the argument in the outer $\Phi$ before the discount is a convex combination of $F,c_3$. In all ranges $C-H_i(n)\ge\Delta_2$. On H we just use $Q_i=0$ and $H_i$ is nonincreasing.

Apply the stage-2 pivot estimate to $R+B=a_o+s_a$. In the ordinary window of length $m$ use $a_*,a_o,N_o,s_o$ from (P) in the trailing estimate. No special position is deferred. The charge $\Delta_2(a_*-a_o)_+$ is absorbed by replacing $a_o$ by $a_*$ in $C a_o+H_i(n)(s_o-a_o)$. By (P) the shortfall in (20) splits using
$$
 (n f_1-u)_+\le(N_o f_1-s_o)_++((b/2)f_1-s_u)_+
$$
up to mesh errors, since $n-b/2\le N_o$. The other terms of (20) and the pivot price yield
$$
 \frac{s_o}{N_o}\left[(e-d-b/2)C+(n-b/2)H_i(n)\right]
 + C s_a+H_i(n)s_u-L_i d . \tag{21}
$$

The derivative in $d$ of the bracket with $n$ instead of $n-b/2$ is at most $-C_2$. Indeed $n H_i(n)=n\Phi_{\lambda_2}(F+D'_3 e/n)-Q_i e$ is convex by the perspective inequality, and its limiting ratio to $n$ is $\Phi_{\lambda_2}(F)\le\Phi_{\lambda_2}(\phi(\tau))$. All forward secants are at most this limit. Subtract $C=c_2$ and use difference monotonicity. The additional derivative of $-b H_i(n)/2$ is nonnegative and bounded above by $(b/2)(.3)(.6)e/n^2$, since $D'_3<.3$ and $\Phi'_{\lambda_2}(A_3(n))\le\phi'(c)=.6$ on the mixed ranges. This correction is smaller than $C_2$. On H both $b$ and $C_2$ are zero by convention and the same nonincrease holds.

Thus (21) is nonincreasing. Its absolute derivative is below 4 for $0\le d\le e/2$ using $L_i<1$, $n\ge1-2e$, $b\le e/2$ and the displayed bounds. The substitution of $d_0+\delta_1$ from §3.4.1 therefore costs at most $4e\,2^{-41}+o(1)$. Both arguments are in the indicated range, since $\delta_1\le e h_H$ when $s=0$. For the unselected specials replace $H_i(n_0+\delta_1)$ by $F_2$. Retain the main decrease $-C_2\delta_1$ in the bracket, with the derivative correction costing at most $b\mathcal E_s$, where
$$
 \mathcal E_0=.00017>
 \frac{.3\cdot.6\, g_1 e_+^2}{2(1-2e_+)^2},\qquad \mathcal E_1=0
$$
in the mixed ranges.

Put $A_o=F_2+(C-F_2)(e-d_0-b/2)/N_o$. Then $A_o\ge B_2$ in the mixed ranges by $C\ge\Phi_{\beta_2}(1)$ and $(e-d_0-b/2)/N_o\ge e_-/(4(1-1.5e_-))$. Replacing the saving $C_2\delta_1 s_o/N_o$ by $C_2f_1\delta_1$ costs at most $(C_2g_1e_+/N_*)(N_o f_1-s_o)_+$. With the trailing and outside shortfalls the total ordinary coefficient is covered by $\omega_2$. The variable terms including the first ordinary deficit are at most
$$
 \begin{split}
 &A_o s_o-I_o-(C_2f_1+L_i)\delta_1+\omega_2(N_o f_1-s_o)_+ -L_i d_0\\
 &\qquad +C s_a+F_2 s_u+\omega_3a_2((b/2)f_1-s_u)_+ + b\mathcal E_s .
 \end{split}
$$
In the mixed case with $s=0$, $(C_2f_1+L_i)\delta_1\ge\lambda_1 I_o$ by (A). With $s=1$ both sides of that comparison vanish, and likewise on H. Use (F) with $u=n'=N_o$ and $w=s_o$. This bounds the first line by $N_o\Phi_{\lambda_1}(A_o)-L_i d_0$. In range H this is already the desired variable price since $b=0$ and $A_o=A$.

### 3.4.6. Cost of the marked half

In the mixed ranges expand the remaining shortfall into its two linear alternatives, using $z'=0$ or $z'=\omega_3a_2$. Fix a pattern $U$ and a profile of first tags $v$ from (S). For each such tag, enumerate the reference words by their joint bit counts with that tag on $\mathcal H$. Their rate on the marked part is at most $bH(P\mid U,v,J_0=\mathcal H)$, using $v$ here also for the single tag bit at the sampled position. Here the tag fixes its ordinary count and the table then fixes the layout. This works because the raw guesses at any one tag map bijectively to unrestricted references before filtering. By (S) and the chain rule, including the two additional binomial factors from that count changes this price to at most
$$
 b H(P\mid U,J_0=\mathcal H)-b(1-H(v\mid P,U,J_0=\mathcal H)).
$$
Thus after the overall reference charge $e H(P\mid J_0,U)$ one may price the special tests as if their tag bits were independent fair, by the variational formula separately in each $(P,U)$ group. There are only polynomially many joint count types. No independence of the actual tags is assumed.

Up to $o(h)$ differences, each special position is selected precisely for $P_i=v_i$, by the systematic prefix and its slab test. The selected fraction is $1/2+o(1)$, and a position is uncertain exactly for $v_i=0$. Price a selection at $-.12$ and add back $.06$ per special position. In $C s_a+F_2s_u+z'((b/2)f_1-s_u)$ the two possible bit costs before the constant term become $C-.12,0$ for $P_i=0$ and $F_2-z',-.12$ for $P_i=1$. The resulting contribution per unit of $b$ including $\mathcal E_s$ is bounded by
$$
 R=(1-r_H)\phi(C-.12)+r_H(\phi(F_2+.12-z')-.12)+.06+z'(.523)/2+\mathcal E_s ,
$$
where we used $f_1<.523$.

Use $\beta=\lambda_1$ for each option and case. We have
$$
 N\Phi_{\lambda_1}(A)-N_o\Phi_{\lambda_1}(A_o)\ \ge\ b B,\qquad
 B=\Phi_\beta(F_2)+\frac{C-F_2}{2(1+2^{-F_2/(1+\beta)})}.
$$
Indeed take the negative derivative of $(N-x)\Phi_{\lambda_1}(F_2+(C-F_2)v_x)$ on $0\le x\le b$, where $v_x=(e-d_0-x/2)/(N-x)$. It is the function at that argument plus $(1/2-v_x)(C-F_2)$ times its first derivative. This expression increases with $v_x\in[0,1/2]$ by convexity. Use $v_x=0$ for a lower bound.

We verify
$$
 B-R\ge d_H r_H-\pi. \tag{V}
$$
Use $F_2$ in $[.1673,.1804]$ for A and $[.1784,.1891]$ for B, $\Phi_{\beta_2}(1)\le C\le c$ and $0\le z'\le.006$, justified by §3.5. At fixed $F_2,C,z'$ the comparison is affine in $r_H$, so it suffices to test $1/2$ and 1. Write $p'=1/(1+2^{-F_2/(1+\beta)})$ and $q'=\phi'(F_2+.12-z')$. The three derivatives of $B-R$ with respect to $C,z',F_2$ are
$$
 p'/2-(1-r_H)\phi'(C-.12),\qquad
 r_H q'-.523/2,\qquad
 \tfrac12\left(p'+(C-F_2)(\ln 2)p'(1-p')/(1+\beta)\right)-r_H q'.
$$
For $r_H=1/2$ their signs throughout the box are $-,+,+$, and for $r_H=1$ they are $+,+,-$. The minimizing corners $(F_2,C,z')$ are therefore the lower $F_2$ endpoint with $c,0$ and the upper $F_2$ endpoint with $\Phi_{\beta_2}(1),0$ respectively. The finite comparisons appear below.

Consequently the sum of ordinary and marked charges apart from the later mask penalties is bounded by
$$
 N\Phi_{\lambda_1}(A)-L_i e\rho/2-\xi_s e(d_H r_H-\pi).
$$
Inserting the fixed lengths and all mask penalties gives (L).

For the rounding allowance, (7) costs at most $54/Q_0+o(1)$ per width. The two window counts and their trailing rotations each lose at most $1/Q_0+o(1)$ per step. They enter the pivot, proportional replacement, group counts and shortfall comparisons. Each block has initial count error at most $3/Q_0+o(1)$, and each origin count differs from its proportional value by at most $4/Q_0+o(1)$. These enter the two terms of (K) with coefficients bounded by four. The outside count error is at most $6/Q_0+o(1)$ and enters the price and its shortfall. The allocation rounding in (19) loses at most $2/Q_0+o(1)$. The middle substitutions use denominators above $.63$, slope multipliers at most one, and the positive part is 1-Lipschitz. Thus even $1024/Q_0$ per step plus $o(1)$ suffices. In range H the shortfall and group terms vanish, leaving just the window replacement with coefficient at most one. The quotient grid is charged separately in (L). The marked slab errors, floors and all slot and count factors are uniform at bounded depth and contribute only $o(1)$.

## 3.5. The upper line and rational certificate

Use the same limiting empirical laws as in §3.4.1. For each nonempty part $J$ put
$$
 \Omega_J=\Pr(U=1\mid J_0=J),\qquad
 \chi_J=2\Pr(A=U\mid J_0=J)-1 .
$$
Here $A$ denotes the anchor bit. By (H) the average of $y_1\chi_J+b_0+(\widetilde b_1-b_0)\Omega_J$ with part weights $\xi_s,1-\xi_s$ is at least $V_*-10^{-10}$.

For a fixed option $i,s$ the nominal $T=T_{i,s}$ is separately convex in $e,\rho$. Indeed the lengths used for $n_0$ are affine in either variable separately. The expression $n_0F_2$ is a convex perspective minus $Q_i e$. More precisely, the perspective $n\Phi_\lambda(v/n)$ is convex by Jensen with weights proportional to lengths, and is nondecreasing in $v$. Here the input numerator for $F_2$ before the discount is $n_0 F+D'_3 e$. Adding the affine pivot term gives $NA$, with $A$ now the price in §3.4.2. The remaining perspective and the finite maximum preserve convexity after subtraction of the indicated affine terms.

Hence it suffices to verify the endpoint comparisons on each closed interval. The algorithm at a junction is as in §3.1. Hold the empirical law and the formula for $\rho$ in the actual saturation case fixed when bounding at other $e$. The inequality has already been derived for the actual case. There is no need for the branch test to pass or that law to be attained at the comparison endpoint. At zero use the limit of the range A prices, independent of $\rho$. For every positive endpoint $E$ take
$$
 \Gamma=(T(E,0)-T(E,1))/E,\qquad
 S_*=(T(E,0)-C_*+262144/Q_0)/E+3.5+p-D_* .
$$
Applying the chord $T(E,\rho)\le T(E,0)-E\Gamma\rho$, we need
$$
 1-H(P\mid J_0,U)+\Gamma\rho+\xi_s(d_Hr_H-\pi)
 \ \ge\ S_*+\kappa V_*+4\cdot2^{-41}.
$$
The witnesses below have $0<\Gamma<1$.

Call the two parts $\mathcal H,\mathcal O$. Use $d_J=d_H,0$ respectively and set $G_J=2\Gamma$ except that $G_{\mathcal H}=0$ when $s=1$. Thus the part-weighted sum of $G_J H(P\mid A,U,J_0=J)$ equals $\Gamma(1-\rho)$ by the two formulas for $\rho$, including the ordinary-only case. In each part use the indicated trial probabilities $q_0,q_1$ for $P=1$ at $U=0,1$ and put
$$
 x_j=-\log(1-q_j),\qquad y'_j=-\log q_j-d_J,\qquad Z_{1j}=y'_j,
$$
$$
 Z_{0j}=\begin{cases}
 x_j+G_J\log(1+2^{(y'_j-x_j)/G_J})&G_J>0,\\
 \max(x_j,y'_j)&G_J=0 .
 \end{cases}
$$
At $U=j$ the cross-entropy against $q_j$ upper bounds the entropy of $P$, by concavity. Subtracting $d_J P$ gives costs $x_j,y'_j$ on the two possible bits. At $A=1$ we must have $P=1$. At $A=0$ maximize the expected cost plus $G_J$ times the binary entropy of the conditional bit, giving $Z_{0j}$ by differentiation or the linear maximum. Add the physical score times $\kappa$ and maximize over $U$ for each $A$. Since $A$ is balanced within each part, the resulting upper bound is
$$
 M_J^*=\tfrac12\sum_{a=0}^1\max_{j=0,1}
 [Z_{aj}+\kappa y_1(2\mathbf1[a=j]-1)+\kappa b_j+j\xi_0].
$$
This uses $\kappa\widetilde b_1=\kappa b_1+\xi_0$. Therefore (H) suffices if
$$
 1+\Gamma-S_*-\xi_s(M_{\mathcal H}^*+\pi)-(1-\xi_s)M_{\mathcal O}^* > .0002. \tag{W}
$$
The margin covers the quotient and score tolerances. Omit the empty part in H. With these inequalities (L) gives (8), since otherwise a sequence violating it by a fixed positive amount would have a convergent subsequence to which the argument applies.

### 3.5.1. Finite comparisons

Compute as in proof.md §8, using unrounded enclosures throughout. In both mixed ranges $N_{\min}>.63,\ N_*>.89,\ 4e_+<1-2e_+$ and $13 g_c e_+<1$. Also $c+c^2<1$, $c-\Phi_{\beta_3}(\tau)<.3$, $C_3/2>r_4g_c$, $C_2>.39$ and $L_i<1$. The derivative correction per unit of marked length in §3.4.5 is below $.000162$. Here are lower bounds for the minimum gaps of (A) and (B), upper bounds for the two shortfall coefficients, lower bounds for $B_2,B_3$, and the boxes for $F_2$ used in (V).

~~~
range A_gap B_gap omega2 omega3 B2 B3 Fmin Fmax
A .0000268 .000000177 .011526 .005330 .16731 .31993 .1673 .1804
B .0000251 .000000247 .013797 .006699 .18519 .33653 .1784 .1891
~~~
In each range compute $\Phi_{\beta_2}(1)>.57$ and use it for the exact lower endpoint of $C$. For each of the three options with $s=0$ and the common subscript zero for $s=1$, evaluate the derivatives at both values of $r_H$ using the full boxes in §3.4.6 and both endpoints of each primitive operation. For $p'$ and $q'$ there use the monotonicity of $1/(1+2^{-x})$. The signs agree as stated, with absolute lower bounds $.022,.012,.008$ respectively. The 16 corner margins in (V), left minus right, all exceed $.000025$.

For (R) test both sizes and all four pairs of later mask bits. Here are lower bounds for the margins in the order of the two comparisons, taking minima over the eight cases per range.
~~~
range   dimension   saving
A       .0000085    .0000117
B       .0000137    .0000110
~~~
At zero the maximum of (C) is below $.087463$ and leaves room for the grid error. At each positive endpoint compute (C) at $\rho=0,1$ by taking the maximum over the four pairs of masks, using zero prices and penalties for the mask subscripts in H. Take maxima of lower and upper endpoints separately. The resulting $\Gamma$ lie between $.0734$ and $.239$. For (W) these are the trial probabilities in order of $j=0,1$ on each part. Dashes indicate the empty part. The margin column gives lower bounds for the left side of (W).
~~~
range E i s H0 H1 O0 O1 margin
A 0.062355 1 0 0.582237321399 0.681740872145 0.594336017880 0.695907219075 0.006496902079300
A 0.062355 1 1 0.500000002099 0.585449309027 0.594766937865 0.696411782688 0.057144979958541
A 0.062355 2 0 0.562631666006 0.658784637435 0.576139308924 0.674600717794 0.000237729866435
A 0.062355 2 1 0.500000002099 0.585449309027 0.576661150139 0.675211740949 0.026066333839764
A 0.062355 3 0 0.541880277826 0.634486865794 0.556516277601 0.651624137632 0.004585560114326
A 0.062355 3 1 0.500000002099 0.585449309027 0.557019178490 0.652212983587 0.015740086679555
B 0.062355 1 0 0.580229054381 0.679389395079 0.592226175070 0.693436807055 0.007212750514756
B 0.062355 1 1 0.500000002558 0.585449309566 0.592709431763 0.694002651647 0.053655210527644
B 0.062355 2 0 0.561003010467 0.656877646923 0.574331020356 0.672483395219 0.000260211831972
B 0.062355 2 1 0.500000002558 0.585449309566 0.574904546931 0.673154936689 0.023776676684237
B 0.062355 3 0 0.541558788988 0.634110434959 0.555903190771 0.650906275114 0.003837091124823
B 0.062355 3 1 0.500000002558 0.585449309566 0.556439086554 0.651533754743 0.014250129421264
B 0.07245 1 0 0.580259818295 0.679425416503 0.592254628978 0.693470123697 0.006989838776444
B 0.07245 1 1 0.500000002558 0.585449309566 0.592688064736 0.693977633025 0.055302243693147
B 0.07245 2 0 0.561043694869 0.656925284233 0.574369165318 0.672528059102 0.000258648510434
B 0.07245 2 1 0.500000002558 0.585449309566 0.574876033188 0.673121549987 0.025430123574674
B 0.07245 3 0 0.541590734587 0.634147840017 0.555933876542 0.650942205041 0.004326132985163
B 0.07245 3 1 0.500000002558 0.585449309566 0.556402471561 0.651490882298 0.015916112523659
H 0.07245 0 0 - - 0.542293026152 0.634970152237 0.000421188061238
H 0.195 0 0 - - 0.542635824487 0.635371534332 0.700656803208202
~~~

For example at the first row the two values of (C) before the subtraction for marked positions $T(E,0)$ and $T(E,1)$ lie in $(.09788801536,.09788801537)$ and $(.08311987677,.08311987678)$. Across all 20 comparisons the minimum exceeds $.0002377$. These numerical tests enter the proof only. The algorithms use exact integer and rational operations.
