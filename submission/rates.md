# Section 3 continued. Rate of the hidden split

This file completes the argument of `hidden.md` using the conventions of `proof.md`.

## 3.4. Count recursion for the raw list

In §§3.4–3.5 divide positional lengths and zero counts by $h$, and use rates per $h$. In particular the later pivot length is now $e$ up to $o(1)$, and the first tag length is $e/2+o(1)$. The number of slots per parent and all polynomial factors contribute only $o(1)$ since depth is fixed. Keep $c,\tau$ as in (6). Put
$$
 I_0(t)=1-H(t),\qquad
 \phi(a)=\log((1+2^a)/2),\qquad \Phi_b(a)=(1+b)\phi(a/(1+b))
 =\max_{0\le t\le1}\{at-(1+b)I_0(t)\}.
$$
The maximum follows by differentiation. Thus $\Phi_b$ increases in $a$, is convex, and decreases weakly in $b\ge0$. For $0\le x\le y$ the difference $\Phi_b(y)-\Phi_b(x)$ also decreases weakly in $b$, by integrating the derivative in the argument, $1/(1+2^{-a/(1+b)})$ for $a\ge0$.

**Width threshold.** In one profile let $u,w$ be the tested uncertain fresh length and its count from §3.2, and let $R,r$ and $B,t$ be respectively the uncertain retained and deferred pivot lengths and their zero counts. Here $R=|\mathcal A\setminus\mathcal B|/h$, $B=|\mathcal B|/h$ in terms of the original sets. Define
$$
 \mathcal I=u I_0(w/u)+R I_0(r/R)+B I_0(t/B)
$$
with zero contributions at zero lengths, including the empty pivot on stage 1. In the middle range stage 1 tests only the ordinary fresh positions and retains the extra factors of (S). At the quartet step use $u_o,w_o$ in the first term and retain $Q_c$ separately. By property 1 and the binomial upper bound the tag exponent is at most $e-\mathcal I+o(1)$, with $e/2$ in place of $e$ at stage 1. For the selected normalized width $\delta=d_*/h$,
$$
 \min(e g_j,\mathcal I)-53/Q_0-o(1)\le\delta\le eg_j+o(1). \tag{7}
$$
If there is a next grid width, it fails $2^{d_*}Q\le1$, so that next width exceeds its own normalized deficit by the binomial upper bound. Moving at most $\eta\le1/Q_0+o(1)$ uncertain positions in normalized units from retained to deferred decreases the deficit by at most $H(\eta)$. Splitting the moved group from the retained one increases deficit by entropy concavity. Merging it into the deferred group adds at most $(B+\eta)H(\eta/(B+\eta))\le H(\eta)$ in weighted entropy by the chain rule for a binary group label. Since $H(1/Q_0)<52/Q_0$, subtracting one grid step gives (7). At the last grid width only the cap rounding is needed.

### 3.4.1. A bound with two alternatives

For $e<e_-$ put $p=1$ and for $e>e_+$ put $p=0$. On these outer ranges set the analysis parameters $\beta_j,a_j,C_j,\Delta_j,\omega_j,\Omega_j$ to zero, omit both prefix selections, and use only option 0 with discount $D_0(\rho)=0$ in this section. For $e_-\le e\le e_+$ use $p=.93$ and
$$
 a_1=.52255,\quad a_2=.54808,\qquad
 \beta_1=.2054,\quad \beta_2=.2021,\quad \beta_3=.0693.
$$
Here $p$ controls (6) in the analysis only. On this middle range we need the larger of the two prices corresponding to the options
$$
 \begin{array}{c|cc}
  \text{option }i & \beta_{1i} & D_i(\rho)\\ \hline
 1 & \beta_1+r_c/\sigma & r_c\rho/(2\sigma)\\
 2 & \beta_1 & r_c g_c a_1
 \end{array}
$$
Use $\beta_{ji}=\beta_j$ for $j=2,3$ and for the outer option all three are zero. These options account for the two tests defining $k$. Recall $g_1=.125,\ g_2=.18,\ g_3=.235$ and use $\rho=k_t/d'\in[0,1]$. Define $f_0=1,\ f_1=a_1,\ f_2=a_1a_2$. On the middle range use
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
Let $N_{\min}=1-(2+4g_c)e_+$ and $N_*=1-(1+\xi_s)e_+$. On the middle range set
$$
 L_3=\Phi_{\beta_3}(\tau)+(1-g_c)e_- C_3,\qquad
 F_-=\Phi_{\beta_2}(\Phi_{\beta_3}(\tau)+e_- C_3),
$$
$$
 L_{21}=F_-+\frac{(1-\xi_s)e_-}{2(1-(1+\xi_s)e_-)}
             (\Phi_{\beta_2}(1)-F_-),\qquad L_{22}=L_{21}-r_cg_c e_+/N_*,
$$
$$
 \omega_3=C_3(g_3+g_2)e_+/N_{\min},\qquad
 \omega_2=\omega_3a_2+(\Delta_2g_2+C_2g_1)e_+/N_*.
$$
For the option under consideration take $L_2=L_{2i}$. We verify $0<\omega_{j+1}<L_{j+1}$ and
$$
 a_j\omega_{j+1}\le\Phi_{\beta_{ji}}(L_{j+1})-\Phi_{\beta_{ji}}(L_{j+1}-\omega_{j+1})\qquad(j=1,2). \tag{B}
$$
Use $\Omega_3=\Delta_3g_3 e_+/N_{\min}$ and $\Omega_2=\omega_3a_2+\Delta_2g_2 e_+/N_*$. On the outer ranges omit the shortfall estimates, with (A) and the differences of (B) holding with equality at the specified zeros.

For a fixed option and mask $\epsilon\in\{0,1\}^3$ define $\lambda_j=\epsilon_j\beta_{ji}$, $c_j=\Phi_{\lambda_j}(1)$, $A_4=\tau$ and for $j=3,2$ define
$$
 N A_j(N,d)=(e-d)c_j+n\Phi_{\lambda_j}(A_{j+1}(n,0)),\qquad n=N-e+d.
$$
Here the nominal $N$ counts fresh positions and $d$ the inherited length. All denominators used are bounded away from zero. Use $N\ge1-(j-1)e$ in the nominal recursion. The control block will be accounted for separately. Define
$$
 T_i(e,\rho)=\max_{\epsilon}\left[(1-e)\Phi_{\lambda_1}(A_2(1-e,e\rho/2))
      -e\sum_{j=1}^3 (1-\epsilon_j)\beta_{ji} g_j\right]. \tag{C}
$$
In the middle range let $r_H=\Pr(P=1\mid J_0=\mathcal H)$, so $r_H\ge1/2$ in the limit by the extra slab and $P\ge A$. Use $\pi_1=.10596,\pi_2=.10708,\ \pi_0=0$, with $r_H=0$ on the outer ranges. We prove an upper bound for the raw rate of
$$
 (3.5+p-(1-H(P\mid J_0,U)))e+
 \max_i[T_i(e,\rho)-eD_i(\rho)-\xi_s e(.199 r_H-\pi_i)]+131072/Q_0+o(1). \tag{L}
$$
The first two contributions before stages 2 and 3 are $eH(P\mid J_0,U)$ from the first public filter and $e/2$ from the first tag length.

### 3.4.2. Basic estimates for summing profiles

Write $x_2=c,\ x_3=\tau$. We have $A_3\le c$ and $c_j-\Phi_{\lambda_j}(x_j)\ge\Delta_j$ by the difference monotonicity. Increasing $d$ by $\delta$ at fixed $N$ decreases $N A_j$ by at least $C_j\delta$. This is direct for stage 3. At stage 2 the second term is convex in $n$ because $n A_3(n,0)$ is affine in $n$ and the perspective $n\Phi_b(v/n)$ is jointly convex by Jensen with weights proportional to the lengths. Extend to all larger $n$. Its limiting ratio to $n$ is $\Phi_{\lambda_2}(\Phi_{\lambda_3}(\tau))\le\Phi_{\lambda_2}(\phi(\tau))$. Forward secants are at most this limit. The first term decreases by $c_2\delta$, proving the assertion.

On the middle range the later price $A$ at each use below has $A\ge L_{j+1}$, as checked at those uses. Thus
$$
 \Phi_{\lambda_j}(A)-\Phi_{\lambda_j}(A-\omega_{j+1})\ge a_j\omega_{j+1}\quad(j=1,2)
$$
by convexity, difference monotonicity and (B).

At stages $j=2,3$ with $s$ uncertain fresh positions and $r_0$ uncertain inherited positions under the basic rule we first derive an upper bound on the continuation exponent of
$$
 (4-j+p)e+c r_0+\Omega_j(N f_{j-1}-s)_+
 +\max_{\epsilon}\left[A_j(N,d)s-e\sum_{l=j}^3(1-\epsilon_l)\beta_{li}g_l\right]. \tag{D}
$$
Here $u_+=\max(u,0)$. We account for mesh errors after the induction. Upper bounds involving maxima over masks can be summed by bounding the maximum by a sum of the corresponding costs. The number of masks is constant. At stage 4 the bound is $pe+\tau(s+r_0)$ from (6).

For a step $j=1,2$ let $n$ be the fresh length passed on and $\delta$ the new width. Let $d_0=e\rho/2$ at stage 1, zero otherwise. Fix a future mask. Apart from inherited, constant and mask penalty terms, the next fresh price is at most
$$
 A w-C_{j+1}f_j\delta+\omega_{j+1}(n f_j-w)_+,\qquad
 A=A_{j+1}(n,d_0). \tag{E}
$$
In fact the new bucket of length $d_0+\delta+o(1)$ reduces the price by at least $C_{j+1}\delta w/n$. Replacing $w/n$ by $f_j$ costs at most $C_{j+1}g_j e_+/n$ times the positive part in the middle range. Use lower bounds $N_*$ and $N_{\min}$ on the respective fresh denominators. These bounds also cover the ordinary components described below. Adding this coefficient to $\Omega_{j+1}$ is covered by $\omega_{j+1}$. On the outer ranges ignore the width decrease. At stage 3 use $A=\tau$ without a credit or penalty.

For $j=2,3$, let $a$ count uncertain fresh pivot bits, $a_*=(e-d)s/N$ and $u=s-a$, so $a\le a_*+1/Q_0+o(1)$. In the profile of §3.4, $B$ counts deferred uncertain positions before masking and $R=r_0+a-B$. Since only fresh positions can be deferred, the trailing-segment property gives
$$
 B\ge f_{j-1}\delta-(a_*-a)_+
       -(\delta/N)(N f_{j-1}-s)_+-1/Q_0-o(1).
$$
Substitute $a_*=(e-d)s/N$ into $B\ge a\delta/(e-d)-1/Q_0-o(1)$ and use $\delta\le e-d+o(1)$. If the limiting fresh pivot size is zero so is $\delta$ and the assertion follows trivially. The shortfall term after multiplying by $\Delta_j$ costs at most $\Delta_jg_j e_+/(N)$ times the positive part on the middle range.

Summing over tags in a fixed profile, keeping any quartet factor separate, charges the exponent $e-\mathcal I$ by property 1, plus $r$ for current guesses and $x_jt$ for inherited uncertainty passed to the next call. Add and subtract $\Delta_j B$ in $r+x_j t$. The combined credit $\Delta_j B+C_{j+1}f_j\delta$ (omit the second term at $j=3$) is at least $\beta_j\min(e g_j,\mathcal I)$ up to the shortfall just charged, $\Delta_j(a_*-a)_+$ and $54/Q_0+o(1)$, by (7) and (A). Now take the larger of $-\beta_j\mathcal I$ and $-\beta_j e g_j$. In the former alternative use $\epsilon_j=1$, in the latter use $\epsilon_j=0$ with its constant mask penalty. For either alternative the variational formula gives
$$
 r+x_jt+\Delta_jB-(1+\lambda_j)[R I_0(r/R)+B I_0(t/B)]
 \le c_j(R+B)\le c r_0+c_j a
$$
since $c_j-\Phi_{\lambda_j}(x_j)\ge\Delta_j$. This order of the bounds does not require the chosen width to be independent of the profile.

At $j=1,2$ the fresh terms satisfy
$$
 A w+\omega_{j+1}(n f_j-w)_+-(1+\lambda_j)u I_0(w/u)
 \le u\Phi_{\lambda_j}(A)+\omega_{j+1}a_j(n f_{j-1}-u)_+ . \tag{F}
$$
Expand the positive part as a maximum. Its two options are bounded by $u\Phi_{\lambda_j}(A)$ and $\omega_{j+1}n f_j+u\Phi_{\lambda_j}(A-\omega_{j+1})$. Apply the difference inequality after (B) with $f_j=a_j f_{j-1}$. This includes $u=0$. At $j=3$ the fresh bound is just $u\Phi_{\lambda_3}(\tau)$.

For $j=2$ use $u=s-a$ and $n=N-e+d$, giving $u\ge ns/N-1/Q_0-o(1)$ and $(n f_1-u)_+\le (N f_1-s)_++1/Q_0+o(1)$. The shortfalls are covered by $\Omega_j$. At either ordinary step, $A\le x_j$ for $A=A_3(n,0)$ or $\tau$ as appropriate, so replacing $a$ by $a_*$ in $c_j a+(s-a)\Phi_{\lambda_j}(A)$ absorbs the charge $\Delta_j(a_*-a)_+$ up to the mesh error. The result is $s A_j(N,d)$, establishing (D) backwards starting with stage 3 for the basic steps. Here $A_3(n,0)\ge L_3$ in the middle range since the fraction of its nominal window is at least $(1-g_c)e_-$.

On the outer ranges the first step has no pivot contribution, $u=n=1-e$ and zero shortfall in (F). The initial filter and tag count together with (D), (E) and (F) give (L) directly with option 0. The next parts of the proof address the middle range.

### 3.4.3. Joint price of the second and third projections

Use the normalized lengths
$$
 N=1-e,\quad b=\xi_s e,\quad N_o=N-b,\quad
 d_0=e\rho/2,\quad d=d_0+\delta_1,\quad n=N-e+d,\quad n_0=N-e+d_0 .
$$
Here $\delta_j$ is the deferred width after stage $j$ and $d$ is the inherited length entering stage 2. At that stage write $s_o$ for uncertain ordinary positions before selecting its window. Also let $s_a,s_u$ count the uncertain special positions among the selected and unselected ones, respectively. Both parts of the special positions have length $b/2$ up to $o(1)$. Put $m=e-d-b/2$ for the length of the ordinary window, $a_o$ for its uncertain count and $a_*=m s_o/N_o$. The uncertainty outside the pivot before masking is $u=s_o-a_o+s_u$. Thus, with the usual mesh errors,
$$
 a_o\le a_* ,\qquad u\ge(n-b/2)s_o/N_o+s_u. \tag{P}
$$
In §3.3.2 the quartet construction satisfies
$$
 n_q=n-4k,\quad |u_o-n_q u/n|\le 1/Q_0+o(1),\quad n_q\ge N_{\min}-o(1).
$$
Keep the notation $w_o$ there and let $w_b$ count post-mask uncertainties in the whole block and $a_b$ those at the selected members. Fix an analysis mask and write
$$
 F=\Phi_{\lambda_3}(\tau),\quad D_3'=c_3-F\ge C_3,\quad
 A_q=F+D_3'(e-k)/n_q .
$$

**The positions outside the quartets.** The argument for (D) at stage 3 applies on $n_q$ positions with $w_o$ uncertain and ordinary window length $e-k-\delta_2$. All deferred bits are in that window. In the trailing inequality use this length in place of $e-d$, so only the shortfall $(n_q f_2-w_o)_+$ is needed. The $k$ quartet selections add $c_3 a_b$ to the pivot price, and the other block positions add $F(w_b-a_b)$ outside. This follows by the same variational bounds, which charge per uncertain position. The common stage-3 tag length is still $e$. The ordinary part before replacing the width is $[F+D_3'(e-k-\delta_2)/n_q]w_o$. At the transition from stage 2 the fresh term of (E) thus becomes
$$
 A_q w_o-C_3 f_2\delta_2+\omega_3(n_q f_2-w_o)_+ +F w_b+D_3'a_b .
$$
Indeed the coefficient for the width decrease is at least $C_3$, and $n_q\ge N_{\min}-o(1)$ justifies the shortfall allowance. Also $A_q\ge L_3$ since $(e-k)/n_q\ge(1-g_c)e_--o(1)$. Apply (F) to $A_q,n_q,u_o,w_o$. The residual shortfall obeys
$$
 (n_q f_1-u_o)_+\le (n f_1-u)_++1/Q_0+o(1).
$$
All the width and pivot estimates at stage 2 still apply using the outside group for the fresh part of $\mathcal I$.

**The four-position groups.** To sum $2^{h(Fw_b+D_3'a_b)}$ with the weights $Q_c$ we give per-quartet prices in individual bits. Write $a',b'$ for the numbers of initially uncertain nonorigins and origins in that quartet. Under the uniform two-bit symbol law, averaging also over the independent origin indicator for an uncertain origin, the log of the factor is
$$
 R_{a'b'}=\log\left(
 \frac{2^{a'F+b'\phi(c_3)}+
  2^{b'\phi(F)}(3-a'+a'2^F)}4\right). \tag{Q}
$$
At zero symbol all $a'$ survive outside the next pivot, and the origin goes into it. At a nonzero symbol the selected member is certain, the origin is outside and the unique unmasked nonorigin ranges over the three choices. For any fixed symbol the log after averaging only over the origin test is at most $(a'+b')F$, since $F\ge\phi(c_3)$ by the checks below.

The actual control type law need not be a product. Apply (K) at each fixed type before adding the independent origin indicators. The conditional mean factor for the whole block is constant within a type because the joint pattern counts specify the factors in the product. The uniform-type part of (K) therefore gives the product over quartets of $2^{R_{a'b'}}$. The $2^{-d h}$ part can use the worst fixed symbols and a polynomial factor for the number of types. Here $d$ is normalized. Factors $2S(h)$ cost $2^{o(h)}$. This argument needs the count bound on each enlarged profile, without any independence assumption on the actual chosen tags.

For both choices of $\lambda_3$ we check
$$
 R_{a'b'}\le (a'+b')R_{31}/4+.010(3b'-a'),\qquad 4F-R_{31}\le\sigma .
$$
In summing the first comparison the polarity choice makes the last term nonpositive. The initial block uncertainty in normalized units is within $1/Q_0+o(1)$ of $4ku/n$. Thus after summing over the enlarged profile the block exponent is bounded up to mesh error by
$$
 \max(R_{31} k u/n,\ 4F k u/n-d)\le R_{31} k u/n .
$$
This uses $\sigma k u/n\le d$, including the case $u=0$.

**The net saving.** The combined ordinary and block charge at fixed mask, apart from width and shortfall terms already accounted for, is at most
$$
 \frac{u}{n}\big[n_q\Phi_{\lambda_2}(A_q)+k R_{31}\big]
 \le u\Phi_{\lambda_2}(A_3(n,0))-r_c k u/n . \tag{R}
$$
To prove the second inequality take $0\le x\le k$ and set $r=(e-x)/(n-4x)$. It is in $[0,1/4]$ since $n\ge 4e$. The negative derivative in $x$ of $(n-4x)\Phi_{\lambda_2}(F+D_3'r)$ is
$$
 4\Phi_{\lambda_2}(F+D_3'r)+(1-4r)D_3'\Phi'_{\lambda_2}(F+D_3'r).
$$
It increases weakly with $r$ by convexity, so bound it below at zero. The function and its derivative at $F>0$ decrease with the subscript. For both $\lambda_3$ we check
$$
 4\Phi_{\beta_2}(F)+D_3'/(1+2^{-F/(1+\beta_2)})-R_{31}>r_c .
$$
Integrating gives (R). Put
$$
 H_2(n)=\Phi_{\lambda_2}(A_3(n,0)),\quad F_2=H_2(n_0),\quad C=c_2.
$$
Thus apart from the width credit, the fresh charge at stage 2 is at most
$$
 H_2(n)u-r_c k u/n+\omega_3a_2(nf_1-u)_+ .
$$
By the maximal grid choice the negative term is bounded by the larger of $-r_c d/\sigma$ and $-r_c g_c e\,u/n$, up to $1/Q_0+o(1)$. This includes $u=0$. They give options 1 and 2 respectively. By (P) and $n-b/2\le N_o$ the shortfall satisfies
$$
 (n f_1-u)_+\le(N_o f_1-s_o)_++((b/2) f_1-s_u)_+
$$
up to the mesh error.

### 3.4.4. Passing the discounts to stage 1

Apply the pivot estimate at stage 2 to $R+B=a_o+s_a$. Here $R,B$ are the uncertain retained and deferred counts before testing. The trailing bound uses just the ordinary window, with $a_*,a_o,m,N_o,s_o$ in place of the corresponding basic data. Thus only $(N_o f_1-s_o)_+$ is needed in that bound. The term $\Delta_2(a_*-a_o)_+$ is absorbed on replacing $a_o$ by $a_*$ in
$$
 C a_o+H_2(n)(s_o-a_o)
$$
since $C-H_2(n)\ge\Delta_2$. The unselected special cost satisfies $H_2(n)s_u\le F_2s_u$ by monotonicity. Selected special positions cost $C s_a$, without any deferral.

The ordinary expression after replacement is $s_o/N_o$ times
$$
 mC+(n-b/2)H_2(n).
$$
If we use $n$ in place of $n-b/2$, increasing $\delta_1$ decreases the bracket at rate at least $C_2$ as proved in §3.4.2, because $m$ differs from $e-d$ by a constant. For the correction to this derivative,
$$
 (b/2)|H_2'(n)|\le (b/2)\cdot .3\cdot .6\,e/n^2.
$$
Indeed $A_3(n,0)=F+D_3'e/n$ from §3.4.3, $D_3'\le c-\Phi_{\beta_3}(\tau)<.3$ and $\Phi'_{\lambda_2}(A_3(n,0))\le\phi'(c)=.6$. In option 2 we also use (P) to obtain
$$
 -r_c g_c e\,u/n\le -r_c g_c e\,s_o/N_o +r_c g_c e b/(2n).
$$
Multiplying the derivative correction by $\delta_1\le g_1 e$ and using $n\ge1-2e$ bounds the total extra cost by $\mathcal E_i b$, with
$$
 \frac{.3\cdot.6\,g_1 e_+^2}{2(1-2e_+)^2}<\mathcal E_1=.00008,\qquad
 \frac{.3\cdot.6\,g_1 e_+^2}{2(1-2e_+)^2}
 +\frac{r_cg_c e_+}{2(1-2e_+)}<\mathcal E_2=.00191 .
$$

Define
$$
 A_o=F_2+(C-F_2)(e-d_0-b/2)/N_o,\qquad
 A=F_2+(C-F_2)(e-d_0)/N=A_2(N,d_0).
$$
Replacing $C_2\delta_1 s_o/N_o$ by $C_2 f_1\delta_1$ costs at most $(C_2g_1e_+/N_*)(N_o f_1-s_o)_+$. Adding the other ordinary shortfalls gives the allowance $\omega_2$ from §3.4.1. Therefore the variable terms entering stage 1 are at most
$$
 A_o s_o-C_2 f_1\delta_1+\omega_2(N_o f_1-s_o)_+
 +C s_a+F_2s_u+\omega_3a_2((b/2) f_1-s_u)_+ + \mathcal E_i b
$$
plus $-r_c(d_0+\delta_1)/\sigma$ in option 1 or $-r_cg_ce\,s_o/N_o$ in option 2. The other terms are the fixed stage lengths and mask penalties of (D).

Use (S) and (7) with the ordinary part of the first tag. In option 1 combine $r_c\delta_1/\sigma$ with the width term to permit $\beta_{11}=\beta_1+r_c/\sigma$ by (A), with no change to the shortfall. In option 2 retain $\beta_{12}=\beta_1$. Use this option's coefficient both for the information alternative and for its cap penalty. The fresh price in (F) is $A_o$ or $A_o-r_cg_ce/N_o$ respectively. It is at least $L_{2i}$ since
$$
 F_-\le F_2\le \phi\left(\phi(\tau)+\frac{e_+}{1-2e_+}(c-\phi(\tau))\right),\qquad
 (e-d_0-b/2)/N_o\ge\frac{(1-\xi_s)e_-}{2(1-(1+\xi_s)e_-)}.
$$
For the upper bound use monotonicity in $F$ at fixed $c_3$ in $F+(c_3-F)e/n_0$. Now (F) has $u=n=N_o$ and zero final shortfall. In option 2 the derivative of $\Phi_{\lambda_1}$ above $L_{22}$ is at least $a_1$ by (B). The ordinary contribution including the separate options is consequently bounded by
$$
 N_o\Phi_{\lambda_1}(A_o)-eD_i(\rho)
$$
apart from the first mask penalty. In option 1 the subtracted term is $r_cd_0/\sigma$.

### 3.4.5. The marked prefix cost

Expand the remaining shortfall into its two linear alternatives, using $z'=0$ or $z'=\omega_3a_2$. Fix a pattern $U$ and a profile of first tags $v$ from (S). For each such tag, enumerate the reference words by their joint bit counts with that tag on $\mathcal H$. Their rate on the marked part is at most $bH(P\mid U,v,J_0=\mathcal H)$, using $v$ here also for the single tag bit at the sampled position. This works because the raw guesses at any one tag map bijectively to unrestricted references before filtering. By (S) and the chain rule, including the two additional binomial factors from that count changes this price to at most
$$
 b H(P\mid U,J_0=\mathcal H)-b(1-H(v\mid P,U,J_0=\mathcal H)).
$$
Thus after the overall reference charge $e H(P\mid J_0,U)$ one may price the special tests as if their tag bits were independent fair, by the variational formula separately in each $(P,U)$ group. There are only polynomially many joint count types. No independence of the actual tags is assumed.

Up to $o(h)$ differences, each special position is selected precisely for $P_i=v_i$, by the systematic prefix and its slab test. The selected fraction is $1/2+o(1)$, and a position is uncertain exactly for $v_i=0$. Price a selection at $-.12$ and add back $.06$ per special position. In $C s_a+F_2s_u+z'((b/2)f_1-s_u)$ the two possible bit costs before the constant term become $C-.12,0$ for $P_i=0$ and $F_2-z',-.12$ for $P_i=1$. The resulting contribution per unit of $b$ including $\mathcal E_i$ is bounded by
$$
 R=(1-r_H)\phi(C-.12)+r_H(\phi(F_2+.12-z')-.12)+.06+z'(.523)/2+\mathcal E_i ,
$$
where we used $f_1<.523$.

Set $\beta=.332$ in option 1 and $.206$ in option 2, upper bounds on $\lambda_1$ in the respective options. We have
$$
 N\Phi_{\lambda_1}(A)-N_o\Phi_{\lambda_1}(A_o)\ \ge\ b B,\qquad
 B=\Phi_\beta(F_2)+\frac{C-F_2}{2(1+2^{-F_2/(1+\beta)})}.
$$
Indeed take the negative derivative of $(N-x)\Phi_{\lambda_1}(F_2+(C-F_2)v_x)$ on $0\le x\le b$, where $v_x=(e-d_0-x/2)/(N-x)$. It is the function at that argument plus $(1/2-v_x)(C-F_2)$ times its first derivative. This expression increases with $v_x\in[0,1/2]$ by convexity. Use $v_x=0$ and then the upper bound on the subscript, as in (R).

We verify
$$
 B-R\ge .199r_H-\pi_i. \tag{V}
$$
Use $.180\le F_2\le.192$, $.57\le C\le c$, $0\le z'\le.006$, justified by §3.5. At fixed $F_2,C,z'$ the comparison is affine in $r_H$, so it suffices to test $1/2$ and 1. Write $p'=1/(1+2^{-F_2/(1+\beta)})$ and $q'=\phi'(F_2+.12-z')$. The three derivatives of $B-R$ with respect to $C,z',F_2$ are
$$
 p'/2-(1-r_H)\phi'(C-.12),\qquad
 r_H q'-.523/2,\qquad
 \tfrac12\left(p'+(C-F_2)(\ln 2)p'(1-p')/(1+\beta)\right)-r_H q'.
$$
For $r_H=1/2$ their signs throughout the box are $-,+,+$, and for $r_H=1$ they are $+,+,-$. The two worst corners are therefore $(F_2,C,z')=(.180,c,0)$ and $(.192,.57,0)$, respectively. The direct comparisons appear below.

Consequently the sum of ordinary and marked charges, apart from the first mask penalty, is bounded by
$$
 N\Phi_{\lambda_1}(A)-e D_i(\rho)-\xi_s e(.199r_H-\pi_i).
$$
Inserting the fixed lengths and all mask penalties gives (L).

For the rounding allowance, (7) loses at most $54/Q_0+o(1)$ per width since the coefficients are below one. The minimum windows, trailing rotations, quartet block and rounding $k$ each cost at most $1/Q_0+o(1)$ in their respective count comparisons. A window estimate enters the pivot price, shortfall and substitution of the proportional count. The block error enters the ordinary price, shortfall and both alternatives for the maximum block price. Each use costs at most $2/Q_0+o(1)$, since for these middle-range substitutions $N_o,n,n_q$ all exceed $.68$, the remaining multipliers are at most one, and $(x)_+$ is 1-Lipschitz. On the outer ranges the shortfall coefficients vanish, there are no marked or quartet terms and the ordinary pivot replacement uses the window error with coefficient at most one. Even $256/Q_0$ per stage plus $o(1)$ suffices. The fixed mesh of quotient widths is charged separately in §3.5. Floors and adjustments using the marked slab are $o(1)$, uniformly at bounded depth. All profile, slot and mask factors already fit $2^{o(h)}$.

## 3.5. Conditional entropies and certificate

We show (L) is at most $B_{V_*}(e)+o(1)$ in (8) of proof.md. Take a convergent subsequence of empirical tables and parameters as needed by compactness, keeping the range and option fixed. For each nonempty part $J$ of $\{\mathcal H,\mathcal O\}$ let
$$
 \Omega_J=\Pr(U=1\mid J_0=J),\qquad
 \chi_J=2\Pr(A=U\mid J_0=J)-1 .
$$
In the limit $\Pr(A=1\mid J_0=J)=1/2$ by the slabs, and $\Pr(A=1,U=1\mid J_0=J)=\Omega_J/2+\chi_J/4$. Also $P\ge A$, $\rho\ge1-2H(P\mid A,J_0,U)-2^{-40}$ and (H) holds with the part averages of $\chi_J,\Omega_J$ weighted by $\xi_s,1-\xi_s$. These necessary conditions do not depend on $e$ within each range. Entropy perspectives extend continuously at zero masses. No realizing instance is needed at either endpoint to use these conditions.

At fixed option write $\bar T=T_i-eD_i(\rho)$. Both $T_i$ and $\bar T$ are separately convex in $e,\rho$. The lengths in (C) are affine in each separately. The perspective $n\Phi_\lambda(v/n)$ is convex by Jensen with weights proportional to lengths, and is nondecreasing in $v$. Induction in the nominal recursion, subtraction of affine terms and taking the maximum therefore preserve this convexity. Check the ends of the three intervals, using closed intervals for bounding each option and always selecting the middle algorithm at the two junctions. At zero use the continuous limit of the low range, independent of $\rho$, with $T_0(0,0)+131072/Q_0<C_*$. At a positive endpoint $E$ write
$$
 \Gamma=(\bar T(E,0)-\bar T(E,1))/E,\qquad
 S_*=(\bar T(E,0)-C_*+131072/Q_0)/E+3.5+p-D_* .
$$
The secant gives $\bar T(E,\rho)\le\bar T(E,0)-\Gamma E\rho$. We need
$$
 1-H(P\mid J_0,U)+\Gamma\rho+\xi_s(.199 r_H-\pi_i)
 \ge S_*+\kappa V_*. \tag{M}
$$
Give the two parts costs $d_{\mathcal H}=.199$ and $d_{\mathcal O}=0$. For each part $J$ and $j=0,1$ choose $0<z_{j,J}<1$. Within a cell of positive mass with $U=j,J_0=J$ write $a,r$ for the probabilities of $A=1,P=1$. For $z=z_{j,J}$,
$$
 (1-a)H((r-a)/(1-a))\le -(r-a)\log z-(1-r)\log(1-z)
$$
by entropy concavity with zero contribution on the left if $a=1$. The left is the entropy of $P$ given $A$ in the cell. Multiply by $2\Gamma$, add $H(r)-d_J r$ and maximize the resulting upper bound over $0\le r\le1$. Differentiation gives an upper bound of $Z_{j,J}+2\Gamma(a-1/2)\log z$, where
$$
 Z_{j,J}=\log(2^{-d_J}z^{-2\Gamma}+(1-z)^{-2\Gamma})+\Gamma\log z .
$$
Averaging the extra term after $Z_{j,J}$ over $U$ in part $J$ gives $-s_J\chi_J$ with $s_J=(\Gamma/2)\log(z_{0,J}/z_{1,J})$. Put
$$
 M_J=\max_{j=0,1}(Z_{j,J}+\kappa b_j+j\xi_0)+|s_J-\kappa y_1| .
$$
By $|\chi_J|\le1$, averaging over the parts and applying (H) gives (M) whenever $0<\Gamma<1$ and
$$
 1+\Gamma-S_*-\xi_s(M_{\mathcal H}+\pi_i)-(1-\xi_s)M_{\mathcal O}
 >.00006. \tag{W}
$$
Omit the first weighted term on the outer ranges. The margin covers $2^{-40}\Gamma+10^{-10}\kappa$. Since every convergent subsequence obeys the bound, no sequence of classes and coin outcomes can exceed the rate by a fixed positive amount asymptotically.

**Arithmetic.** Use the interval rule of §8. For (A) the smallest gap exceeds $.0000112$ and for (B) both options have all gaps above $.00000068$. We have
$$
 .01048<\omega_3<.01050,\quad .01330<\omega_2<.01332,\quad
 L_3>.3402,\quad L_{21}>.1844,\quad L_{22}>.1809 .
$$
Also $\omega_3a_2<.006,\ F_->.18072$, the upper expression for $F_2$ in §3.4.4 is below $.19122$ and $\Phi_{\beta_2}(1)>.571$. The two error terms bounded by $\mathcal E_i$ are below $.00007911,.00188675$ respectively. The two possible first subscripts have upper bounds $.331168,.2054$.

For (Q) evaluate $a'=0,1,2,3$ and $b'=0,1$. The empty and full cases of the linear comparison hold with equality. The other six cases have margins above $.0031$ for each $\lambda_3$. Here are outward bounds, with the last column a lower bound on the left side of the test following (R).

~~~
lambda3  F lower      phi(c3) upper   R31 upper      4F-R31 upper    saving lower
0        .3394297810  .3219280949     .7721158078    .5856033166     .0746495009
.0693    .3373568121  .3187417493     .7665997887    .5828274599     .0737657954
~~~

For (V) substitute the full interval boxes in the derivative expressions, bounding a product by all four pairs of endpoints. Across the two options the signs claimed are certified by the following bounds. The last two columns give lower bounds for $B-R$ at the minimizing corners.

~~~
r_H   dC bound  dz' lower  dF2 bound    option 1    option 2
.5    <-.024    .0138      >.009       -.00645258  -.00756848
1     >.26      .289       <-.25        .09311605   .09202810
~~~

For (W) use the endpoint witnesses below. In order each pair of columns gives $z_{0,J},z_{1,J}$ on the indicated part. The margin is a lower bound for the left side of (W). Dashes indicate an empty part.

~~~
range option E H0 H1 O0 O1 margin
low 0 .029 - - .25089587774 .05357511196 0.000117885489876
Q 1 .029 .22961294774 .08261953191 .27782017416 .09996549833 0.008206445195341
Q 2 .029 .18261662094 .03576382709 .24777551647 .04852461228 0.001638804409361
Q 1 .07181 .22970159190 .08272457254 .27788239363 .10007637317 0.002115990616778
Q 2 .07181 .18262695461 .03577191245 .24778136514 .04853398185 0.000073000949629
high 0 .07181 - - .23009186625 .02258924230 0.000120249260338
high 0 .195 - - .23053056745 .02315560856 0.694219034839996
~~~
For each endpoint use all eight masks in (C) at $\rho=0,1$, starting from $A_4=\tau$ and lengths $N_2=1-E,\ N_3=1-2E+E\rho/2,\ N_4=1-3E+E\rho/2$. At steps 3 and 2 use $m=N_j-N_{j+1}$ and $n=N_{j+1}$. Take the maximum of lower endpoints and maximum of upper endpoints separately, and subtract $E D_i(\rho)$ before computing $\Gamma,S_*$. For reference, $T_0(0,0)<.087463$, and at $E=.07181$ the two middle values of $T_i(E,0)$ are in $(.10388384,.10388385)$ and $(.10418199,.10418200)$. Use $z^v=2^{v\log z}$ on the positive inputs. Only the exact integer and rational choices define the algorithms. All analytic prices here certify the rates.
