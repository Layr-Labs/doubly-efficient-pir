# 3. The hidden split

Use graphs on side 1 and raw reads on side 2. At each positive point $e$ of (8) put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$, using primed parameters of §2.1 at $d'$. Place each §4.1 window $T$ first and complemented in its layout. Section 4 supplies support on $\mathcal Q=\{q:\big||q|-d'\big|\le\tau'\}$, a target $A=\mathbf1+\zeta_T\in\mathcal Q$ and a selected window satisfying
$$
 \mathbb E\mathcal D^{(j)}(A,U)\le\widehat D+10^{-10}
 \qquad (0\le j<2). \tag{H}
$$
Average over positions. Only the raw side uses §4.4's four-symbol word $U$. Put $e_A=.0749$. Schedule four stages in A, $0<e\le e_A$, and three in H, $e_A<e\le.195$. Apply §1 throughout.

## 3.1. First pivot and bucket

Apply (3) in basis $[Z'\mid R']$ with $l=h'$ tag bits, $h-\ell$ suffix sites and fresh uniform translations. Only the target contributes at tag zero. Each correcting $q\in\mathcal Q$ has tag $v=(T_AR')^{-1}T_A(q+A)\ne0$, reference $P=q+R'v\supseteq A$ and known suffix part $X=r+Eq_0+D_0v$. Flag the zeros of $Gv$. The discrepancy from $X$ is $y$ restricted to the flags.

**Tests.** Begin the suffix with two sites per pivot position $i$. With $(r_0,r_1,r_2,r_3)=(1,2,1,2)$ test $W_i=(R'v)_i$ on the first $r_{U_i}$ of the two. A repeat controls distinct discrepancies. On unused second sites test $\Omega_i$ from $F'v$ in order, with $f_U=\sum_i(2-r_{U_i})$ rows in $F'$. Otherwise set $\Omega_i=*$. Put $Z_i=(W_i,\Omega_i)$. Complete $Gv$ by $G_ov$ on the pool of $n_0=h-3\ell$ remaining sites.

Record the pool flag count $w$ and counts of $(A,U,P,Z)$ with the given $U$ margin, $A\le P$, $A,q=P+W\in\mathcal Q$ and (H). Let $M(B\mid C)$ be the product of multinomials for $B$ within letters of $C$. Use $q(a,j)=2^{-a}\binom aj$ and empty products one. The binomial lies between $2^{aH(j/a)}/(a+1)$ and $2^{aH(j/a)}$ by bounding the modal probability at mean $j$. Put
$$
 Q_o=q(n_0,w),\quad Q_U=2^{-\ell-f_U}M(Z\mid U),\quad
 M_Z=M(Z\mid A,U),\quad M_P=M(P\mid A,U,Z).
$$

**Candidates.** Construct at most $\ell+1$ stacks $(R',F',G_o)$ per $U$, ignoring (H) in public generation. Initially all slab anchors are uncovered. Use §2.2 with parameter $h$ and independent fair column trials per stack. For every slab anchor, compatible $(A,U,Z)$ counts and $w$, double the count indicator of density $2^{-\ell-f_U}M_Z Q_o$ on all $l$ columns. At zero this bounds tag multiplicity by $S(h)\max(1,2^{l-\ell-f_U}M_ZQ_o)$.

For each of the $N_{\rm prof}$ profiles $p$ of $(U,Z)$ counts and $w$ let $n_p$ count its nonzero tags. Add the price
$$
 8\mathbf1_{\operatorname{rank}R'<l}
 +8\operatorname{avg}_{A\text{ uncovered}}\#\{x\ne0:x^\top T_A^0R'=0\}
 +\sum_p\frac{n_p}{4N_{\rm prof}2^lQ_UQ_o}.
$$
Its initial mean is at most $8(2^{l-\ell}+2^{h'_0-l})+1/4<1$ eventually. Use §2.1's conditional rank means. A tag output is uniform if a pending column participates, fixed otherwise. Final price at most two gives full column rank, $n_p\le8N_{\rm prof}2^lQ_UQ_o$ and full row rank of $T_A^0R'$ on at least three quarters of uncovered anchors. Remove successes and repeat until covered, within $\ell+1$ rounds since there are at most $2^\ell$ anchors. Complete $T_A$ on successes and choose a complement $Z'$ per $R'$ by §2.1. With $4^\ell$ patterns, $2^{\ell+o(h)}$ tables per stack and at most $h-\ell$ bits per trial or argument, work fits $2^{2h+2\ell+o(h)}$ including ranks and profile sums.

**One basis.** For each pattern, candidate, successful anchor and table take the correcting pivots realizing it with their true tags. Each tag fixes $Z$, leaving at most $M_P$ references with one pivot each. The size is at most
$$
 B=S(h)M_P\max(1,2^{l-\ell-f_U}M_ZQ_o). \tag{17}
$$
With $D_{\max}=.178$ in A and $.5$ in H use
$$
 d=\min\left(\lfloor D_{\max}\ell\rfloor,
 L_0\left\lfloor\max(0,\ell-\lceil\log B\rceil)/L_0\right\rfloor\right),
 \qquad L_0=\lceil d'/2^{40}\rceil.
$$
The width grid is bounded, with $2^d B\le2^\ell$ at positive width. Apply (2) at $2\ell$ to all $2^{3\ell+o(h)}$ sets in $2^{5\ell+o(h)}$ work including enumeration. In this basis keep the first $d$ coordinates as inherited $g$, the rest as prefix $b_0$ leaving at most $S(2\ell)$ pivots per set.

On the selected window use the first successful candidate, assigning true corrections per table and prefix to slots in pivot order. On every window the raw side loops over the pattern's candidates, tables, nonzero tags, pivots and slots in $2^{\ell+l+o(h)}$ trials. Compute tests, reference and bucket. Check $q\in\mathcal Q$, $(U,P,Z)$ counts and $w$, using only table counts for anchor checks. True terms pass. At fixed table and tag $q\mapsto P$ is bijective before filtering, leaving at most $M(P\mid U,Z)\le2^{\ell H(P\mid U,Z)}$ guesses.

**Order.** On any list of $n$ sites use cyclic starts $\lfloor in/Q_0\rfloor$, $0\le i<Q_0$, with the empty choice at zero length. A balanced window has flag count within $h/Q_0+2$ of proportional by averaging over exact starts and using adjacent differences at most one. For every prefix to have at most its proportional count plus $h/Q_0+1$, subtract the mean from indicators and start after a maximum prefix sum. In both rules round down to the grid, exchanging at most $h/Q_0+1$ entries.

For $s=1,2$ list the $s$th sites at $q_i=0$ then at $q_i=1$ in index order. Rotate the first $d'$ of each list by the prefix rule. Concatenate these preferred halves with the one containing fewer flags first, site 1 first at ties. The other halves form the reserve in site order. For fixed order bit and rotations $a$ the permutation into preferred, reserve, pool gives a bijection
$$
 (q,s)\longmapsto(b_0,g,\Pi_{q,d,a}s). \tag{16}
$$
Even off the slab recover $q$ from the prefix and inherited bits at the address being read, then invert by the recorded indices without flag counts. Schedule both orders. On the raw history permute $X$ and flags together, with $g$ certain.

## 3.2. Later projections

Enter with $X+Y$, raw history knowing $X$ and flags supporting $Y$. For $\ell$ pivots $P$ and remainder $R$ put $L=I+\operatorname{diag}(Y_P)J$ and $B_*=D_0+\operatorname{diag}(Y_R)G$ with §3.3's tests and translations. Since $J$ is strictly lower triangular apply (1) with slope $B_*L^{-1}$. Increment $Lv$ gives
$$
 X+Y+\binom L{B_*}v=X+\binom v{D_0v}+Y\mathbf1_{\{\binom JGv=0\}}. \tag{5}
$$
Subtract nonzero tags. Carry the displayed known part and flags tested zero. Fix retained outputs, guessing both discrepancies on surviving flags and zero elsewhere. Guess every child slot. Each true term has one correct continuation. Graph $j$ has sign $(-1)^{j-1}$. After the last graph list all remaining flag completions on side 2 with sign $(-1)^j$ on the correct one. Set unused coefficients to zero. Substitution proves the identity once slots suffice.

At stages $j=2,3$ in A defer $r_j$ outputs, a multiple of $\lceil h/Q_0\rceil$ up to $a_j\ell$ chosen in §3.3. Put
$$
 a_2=.0745,\quad a_3=.1225,\quad\beta_2=.185,\quad\beta_3=.0745 .
$$
Elsewhere defer zero. With $z$ flags left at a child after stage 3, stop in H or if $4^z\le2^\ell3^z$. Otherwise take stage 4 and stop. This raw decision precedes fourth-stage draws. Stage 4 costs at most $2^{\ell+o(h)}(3/2)^z$ by §3.6. For $c=\log(3/2)$ the terminal charge in A is thus at most
$$
 2^{o(h)}\min(2^z,2^\ell(3/2)^z)\le2^{p\ell+\tau z+o(h)},\qquad
 \tau=1-p(1-c) \tag{6}
$$
for every $p\in[0,1]$ by the weighted geometric mean. In H use the right side with $p=0$. Only the analysis uses $p$.

**Sizes.** Write $D=d/\ell$. In A interpolate $b_T,b_S,b_O$ linearly between consecutive rows. The last two columns give $\kappa=2b_T+b_S+b_O$ and $\kappa_C=b_T+b_S$.
~~~
D bT bS bO kappa kappaC
0 0 0 0 0 0
.079 .1695 .169 0 .508 .3385
.178 .1325 0 .350 .615 .1325
~~~
For $j=T,S,O$ take $n_j=\lfloor b_j\ell\rfloor$ and
$$
 k=2n_T+n_S+n_O,\quad k_C=n_T+n_S,\quad
 B=\lfloor .4385\ell\rfloor,\quad C=\min(B,\lfloor877d/158\rfloor). \tag{4}
$$
In H set all these counts and fractions to zero. In A, $m=\ell-d-k\ge k_C+.0745\ell$ and $k_C\le .3385\ell$ by the rows. Also $d\le C\le d+k$ eventually. For the upper bound before flooring, $D+\kappa-\min(.4385,877D/158)$ is at least $1.8D$ on the lower segment and $.1485$ on the upper. Floors lose less than four, and $d=0,1,2$ on the first segment give $(k,C)=(0,0),(6,5),(12,11)$. The pool leaves $n_s=n_0-4k\ge2\ell$ singletons since $(5+4\cdot.615)e_A<1$. In H, $m\ge.5\ell$ and $n_s\ge\ell$.

**Stage 2.** Pivot on the inherited axes $I$ with $X_I=g$, the first $m$ preferred sites as source, and physical member zero of each of $k$ quartets. Call the other $d+k$ preferred sites spares. Each of the first $n_T$ source positions controls two consecutive quartets. Each of the next $n_S$ controls one. These are the $k_C$ controls, all in the cheaper preferred half. Status K means certain and U means flagged at entry. The last $n_O$ quartets are ordinary, of status O.

Use binary integers with xor, low unit 1 and parity dot products. For each size take a publicly fixed binary matrix $M$ on the $d$ inherited bits. At an address $q$ use three-bit symbols as follows.
* For a single controlled quartet or the first in a shared block use $(M_iq_I,q_t)$ with two rows and the control $t$ as low bit.
* For the second use $M_iq_I+q_t\mathbf e_{\rm low}$ with three rows and the same control.
* For O use $M_iq_I$ with three rows.

At the output select the member indexed from zero by
$$
                       s_E=(0,1,2,1,3,0,2,3).
$$
Let $x_i$ be the symbol at $X$, $z_i=M_iv_I$ and $s_E(x_i)$ the origin. A pattern specifies status, entering symbol and member flags for a group, treating a shared block as one group with two symbols and eight flags. The base type counts patterns jointly with the corresponding $z_i$, using both displacements together for shared blocks. For every pattern assignment and type let $\mathcal T$ contain all compatible displacement words of length $m_c=3k-k_C$. For uniform $v_I$ require
$$
 \Pr(Mv_I\in\mathcal T)\le S(h)\max(2^{-d},|\mathcal T|2^{-m_c}).        \tag{K}
$$
Use §2.2 at $h$ to double these count indicators on all $d$ columns. Evaluate at zero and divide by $2^d$. The uniform bound includes symbols depending on $M$. Pattern labels cost at most $15n_T+8n_S+7n_O$ bits. With $m_c$ bits each for trial and argument the sum is $25n_T+12n_S+13n_O\le13k$, and $13\cdot .615e_A<1$. Fill the pool by the permutation rule below, with the same classes before adding flags, and density $\beta=w/n_0$.

**Delay.** In A take $i=1$ on a sparse type, meaning $2^d|\mathcal T|\le2^{m_c}$, and $i=0$ otherwise. Put $I_d=id$, $L=i\lfloor3(C-d)/4\rfloor$. In H use $i=I_d=L=0$. Retain every selected member and the source except its last $r_2$ noncontrols. Also retain the inherited outputs unless $i=1$. In that case keep all $d$ as free axes for stage 3. These outputs are certain, and for the given base type (K) leaves at most $S(h)$ possible inherited inputs. The raw side makes this decision per tag before testing widths. The graph side schedules both layouts in A. Thus stage 2 fixes $\ell-r_2-I_d$ outputs.

**Stage 3 in A.** Set $C'=C-I_d-L\ge0$. Use in order
* the $I_d$ delayed axes as inherited, tested by zero and now retained,
* a source of $B-I_d-L$ controls and $\ell-2B$ noncontrols,
* physical member zero of each of $B+L$ pairs, the first $I_d+2L$ ordinary and the rest controlled in order.

This gives $\ell$ pivots. The source starts with the first $C'$ unused preferred sites, deferred sites first. Let $x$ be the surviving flag fraction among the $n_s$ singletons. Take the other $B-C$ controls from a balanced window there, then the noncontrols from a balanced window on its complement. Keep complements in cyclic order. Rotate noncontrols by the prefix rule. The first error transfers to the remainder, so noncontrol prefixes have at most their length times $x$ plus $4h/Q_0+O(1)$ flags. Retain selections and the source except the last $r_3$ noncontrols, possible since $\ell-2B\ge.123\ell$.

For ordinary pairs use a matrix $M_3$ with $I_d$ columns and $I_d+2L$ rows. Select the member given by its row applied to the inherited output field, with entering symbol $x_j$ and displacement $z_j$ as before. Require (K) on the ordinary pairs with $d,m_c$ replaced by $I_d,I_d+2L$ and base type counting symbol, both flags and displacement. Labels, argument and trial total at most $5(I_d+2L)\le5\ell<h$ bits. For a controlled pair select by its control output bit and let $x_j=X_t$.

The total singleton demand is $\ell+B-C+2L\le\ell+1.5B<2\ell$. The remaining pool before filling pairs has at least $\ell$ sites and flag count within $3h/Q_0+O(1)$ of length times $x$. Fill by the permutation rule with classes (ordinary or control status, $x_j$).

**Permutation rule.** Before filling, classes are fixed. Require every ordered member flag word count per class within $h/Q_0$ of prediction under independent flags at the list's actual density, including both unused-site counts. For pairs this also gives error at most $8h/Q_0+O(1)$ per count at density $x$, since a two-bit word probability is 2-Lipschitz and the number of groups is at most the list length.

A uniform permutation changes each predicted mean by at most 28. Couple with replacement sampling until a repeat, of probability at most $\binom82$ divided by list length per group. On revealing images successively, swapping two next images in completions changes a count by at most two. Thus centered conditional increments lie in $[-2,2]$ with exponential moments bounded by $\cosh(2t)\le\exp(2t^2)$ by convexity and the series. Multiply and optimize Markov for two-sided tail $2\exp(-u^2/(8h))$. At $u=h/(2Q_0)$ sum over at most $128\cdot256+24\cdot16+2$ counts in stage 2 or $6\cdot4+2$ in stage 3. Failure is eventually below $\exp(-h/(64Q_0^2))$.

Cover all $\le2^{2h}$ flag and class inputs by $256Q_0^2$ permutations per size. Indeed the list uses at most $h$ flags and classes at most $7n_T+4n_S+3n_O\le4k$ or $3(B+L)$ bits. Choose images successively minimizing the conditional expected number still missed. Each round reduces that count by a factor at most $\exp(-h/(64Q_0^2))$, leaving fewer than one. Enumerate remaining flag words of prescribed weight, equiprobable with denominators dividing the remaining factorial. This fits $2^{3h+o(h)}$ work. Check coverage and use the first passing permutation.

**Slices.** At each fixed inherited field and control output, put selections first and companions in member order. This permutes the whole slice before fixing any fields, even if some remain free. Invert with the actual final address fields, undoing layouts through (16) in reverse. No earlier snapshot is needed. In H stage 3 uses the first $\ell$ remaining axes as source. Stage 4 does likewise since $h-3\ell\ge\ell$. Keep complement order. After stage 2 each stage fixes $\ell-r_j$ outputs.

## 3.3. Tests, widths and loads

Locally write $d_0,g',t',m$ for the number of inherited axes, individual groups, controls and source positions. These are $(d,k,k_C,\ell-d-k)$ at stage 2, $(I_d,B+L,B-I_d-L,\ell-I_d-B-L)$ at stage 3 in A, and $(0,0,0,\ell)$ at later stages otherwise. Use tag $v=(v_I,Z,u_1,\ldots,u_{g'})$ with $d_0$ inherited inputs, reversed source inputs $Z$ and one physical pivot input $u_i$ per quartet or pair. Test the inherited axes by zero. Test source positions by $T=J'Z$ with $J'$ strictly lower triangular, subdiagonal ones and free entries farther below.

**Group tests.** For quartet $i$ suppress $i$ in $x_i,z_i$. Use member order $\pi_x(0),\ldots,\pi_x(3)$ and input $w=T_x^{-1}w_0$, where $w_0$ is the symbol at tag $v$. Thus it is $(z,v_t)$ on singles and first shared quartets, $z+v_t\mathbf e_{\rm low}$ on second shared quartets and $z$ on O. The linear $T_x$ fix the low unit vector $1$. These triples $(T_x(2),T_x(4),\pi_x)$ in order of $x$ give invertibility and $s_E(x+T_xa)=\pi_x(s_E(a))$ by checking eight inputs.
~~~
(2,4,0123) (5,3,1032) (2,5,2103) (4,3,1230)
(5,2,3012) (3,4,0321) (3,5,2301) (4,2,3210)
~~~
Use the following tests in that standardized order with $u_0=0$.
$$
 \begin{array}{c|cccc}
 K&T_t&1\cdot w&3\cdot w&7\cdot w\\
 U&7\cdot w+T_t&1\cdot w&2\cdot w&4\cdot w\\
 O&u_{i-1}&1\cdot w&3\cdot w&4\cdot w
 \end{array}
$$
On the second quartet of a K block alone replace $T_t$ by $u_{i-1}$, the preceding physical pivot input. For U both quartets use the same $T_t$. In pairs use order $x_i,1+x_i$ with tests $(u_{i-1},z_i)$ on ordinary pairs and $(v_t+T_t,v_t)$ on controlled pairs of either status. The tests all precede the member input.

Write all tests in original order as $H_{ia}v_{<i}$ with $v_{<i}=(v_I,Z,u_1,\ldots,u_{i-1})$. Use $H_{i0}$ on the pivot, making $J$ strictly lower triangular. After constructing the chain set $R_{i0}=0$ and draw independent uniform rows $R_{ia}$ on all preceding coordinates for $a\ne0$. Give nonpivots translation $u_i+R_{ia}v_{<i}$. Every member output is
$$
 X_{ia}+u_i+R_{ia}v_{<i}+Y_{ia}\mathbf1_{\{H_{ia}v_{<i}=0\}}. \tag{B}
$$
On remaining sites outside groups and pivots use zero tests off flags and free rows $G_f$ on the full tag for flags. Construct $G_f$ after (B), then draw the remaining translation rows independently uniformly on the full tag.

**Widths.** Guess one discrepancy $\zeta_t$ per surviving control and zero on other controls. Together $I'=X_I+v_I$ and $X_t+v_t+\zeta_t$ determine selections. Refine the quartet type by the effective bit $v_t+\zeta_t$ per control. Each of its quartets has standardized effective symbol $w+\zeta_t\mathbf e_{\rm low}$. Record the ordinary pair type and counts of controlled pair classes (status, $X_t$, member flags, effective bit), with the effective bit giving the standardized selection.

At trial width $r$ form products of masses $q(a,i)$ for $i$ zeros on sets of $a$ tests.

* In $Q_p$ separate flagged noncontrol chain sites by retention. For K controls with flagged origin on the single or first quartet use $T_t$ once, splitting by selection of that origin. For U blocks use $T_t$ once per control by refined type cell. For controlled pairs use $T_t$ by their classes above. Predecessor tests enter neither product.
* In $Q_f$ use free rows, separating spares, reserve and singletons at stage 2, with one set elsewhere.
* At stage 2 split the deferred chain and spare sets further by membership among the $C'$ future preferred controls, with $C'=0$ in H. Take the first $\min(C',r)$ deferred sites in source order and the first $(C'-r)_+$ spares. The base type fixes $C'$ before trying widths.

Use the largest width passing $2^r Q_p Q_f\le1$. Zero passes. Only noncontrol chain and spare sets may change with width. Guess the other retained discrepancies. Let $\pi$ record types, $Q_p$ counts, discrepancy-one counts by control class and surviving selected and unselected flags separately on all groups using predecessor tests. In a control class of size $a$ with $i$ test zeros and $j$ guessed ones, (test, guess) outcomes $(0,0),(0,1),(1,0)$ have counts $i-j,j,a-i$. For U a single outcome with the refined cell determines both quartets' survivals in a shared block. On K only the first or single origin uses $T_t$ so its split counts suffice. Include the controlled pair classes. Add free counts $\nu$ for the full profile.

**Two searches.** Apply §2.2 at $h$ with independent fair free entries, first to the chain then $G_f$, including all loads below. At each trial width count pairs of a **full nonzero tag** and a legal retained guess word, including controls and selected members, before width decisions. Write $N_\pi,N_{\pi,\nu}$ for these counts. Include all $u_i$ even in $N_\pi$ since predecessor tests affect legality. Translations in (B) leave flags, selections and guess legality unchanged.

In search $j$ add the average of count divided by trial mean over the $P_j$ positive-mean profile and width pairs, zero for an empty family. Its initial mean is at most one and final price at most two. Zero means force zero counts. Write $m_\pi$ for the first trial mean. Given the chain and (B) draws, the second mean is $N_\pi Q_f(\nu)$ because independent trial rows give independent fair bits at each nonzero tag. Thus
$$
 N_{\pi,\nu}\le4P_1P_2 m_\pi Q_f(\nu). \tag{F}
$$
Enumerate tags and guesses for conditional means. They fix predecessor tests, selections and chain classes. A common control guess occurs only once. Guessed ones require zero tests, pinning individual bits or rejecting conflicts since a controlled member uses only its control's chain bit at fixed tag. Trial rows are independently fair if a pending entry acts on a one, fixed otherwise. Use pin probabilities and shifted binomials on remaining disjoint sets. Polynomially many polynomial-bit dyadic means give polynomial-bit price denominators.

**Load calculation.** Start a §2.2 indicator $f(s,x)$ with $t$ deterministic bits $s$ and random argument $x$. Double by columns $(D_i,C_i)$ in descending order $t,\ldots,1$ with $D$ unit lower triangular and $C_i$ uniform given the past and $D_i$ in the trial. Then simultaneously at all offsets $x_0$
$$
 \sum_{a\in\mathbb F_2^t}f(Da,x_0+Ca)
 \le S(h)\max(1,\sum_s\mathbb E_x f(s,x)).
$$
Earlier shifts preserve the load by pairing subsets. Add their combination making $D_i$ the $i$th unit vector. Given $D_i$ this preserves uniformity and every trial load, so §2.2 applies with the same price. Each deterministic argument occurs once, giving the mean.

Fix an entering point, positive trial width $r$ and retained word. The retained controls fix the effective bits. When $I'$ is retained it fixes $v_I$. In the sparse case at stage 2 there are at most $S(h)$ choices per base type by (K), for the fixed entering pattern. Fix one choice. Now all selections are known. Locally let $D=[1,r]$ index deferred chain positions and $R$ the rest. With $\Lambda=\operatorname{diag}(Y_R)$ and $b$ the retained chain output plus $X_R+Y_R$, (5) gives
$$
 T_D=J'_{DD}Z_D,\quad Z_R=b+\Lambda T_R,\quad
 T_R=A(J'_{RR}b+J'_{RD}Z_D),\quad A=(I+J'_{RR}\Lambda)^{-1}.
$$
The inverse exists by triangularity.

Include every $r,v_I$, effective bit word, $\Lambda$ and chain count vector in the chain search, even failing widths. Fix $Z_r$ either way. Use the count indicator with $T_1=0$, deterministic argument $T_{2:r}$ and random argument $T_R$. At columns $i<r$ in descending order use shifts $(J'_{2:r,i},A J'_{R,i})$. The subdiagonal lies in $D$, giving the triangular first part, with $A$ fixed before the fresh second part. Offsets cover all $b,Z_r$. The sum of means is at most $2^{r-1}\cdot2Q_p$ by conditioning on $T_1=0$. Summing both choices of $Z_r$, the set $\mathcal B$ of $Z_D$ satisfying chain counts alone has size at most $2S(h)\max(1,2^rQ_p)$.

After (B), each selected member $a_i$ with retained value $o_i$ determines
$$
 u_i=o_i+X_{ia_i}+Y_{ia_i}+(R_{ia_i}+Y_{ia_i}H_{ia_i})v_{<i}.
$$
Thus $u_i$ is affine in $Z_D$ inductively even for tests on $u_{i-1}$. Only the affine constant uses $o_i$. Include all passing counts in the free search with preceding labels, $b$ and all selected masks. Use
$$
 f(s,x)=\mathbf1_{\mathcal B}(s)\mathbf1_\nu(x)
$$
on deterministic $Z_D$ and free outputs. Choose $G_f$ columns on $u,v_I$ first, then on $Z$ in descending order. At $i\le r$ the deterministic shift is the $i$th unit vector and the effective free column is the fresh direct column plus fixed combinations of columns on $u,Z_R$. Offsets cover the affine constants. The sum of means is $|\mathcal B|Q_f\le2S(h)$ by passing, leaving at most $2S(h)^2$ tags per count pair and fixed $v_I$. Width zero gives uniqueness at fixed $v_I$ directly.

For the slot bound sum also over the possible $v_I$ in the sparse case. Refined shared cells number at most $2\cdot8^2\cdot256\cdot32\cdot2=2^{21}$. Other cells number below $2^{13}$, including pairs. With two extra counts per control cell and fewer than fifty additional counts, $(h+1)^{2^{26}}S(h)^5$ slots suffice per width, layout and retained word. Pattern assignments are fixed on entry. Slot labels can contain all counts.

**Work.** Labels plus deterministic arguments per history use at most $d_0+t'+2(m-r)+g'+r\le2\ell$ bits besides counts for $v_I$, effective bits, retained mask and constant, selected masks and $Z_D$. Thus $2^{2\ell+o(h)}$ pairs (table, deterministic argument) fit §2.2 eventually. Joint arguments fit $h$ bits since free rows plus $r$ fit the current dimension. With $2^{2\ell}$ tag and guess words, at most $2^h$ trials and $2^h$ random arguments per step, work fits $2^{2h+2\ell+o(h)}$ per history including solving per deterministic argument. There are at most $2^{2\ell+o(h)}$ initial guesses with slots and at most that many extensions per guess. Thus the searches including post-draw steps fit $2^{2h+6\ell+o(h)}<2^{3h}$ eventually in A and stage 2 fits $2^{2h+4\ell+o(h)}$ in H. Stage 3 in H and 4 in A can be prepared per pivot flag word and remainder flag count in flagged order. All searches fit $2^{3h+o(h)}$. Check sufficient dimensions and table bounds publicly for all draws. Allow empty sets and zero inherited length.

## 3.4. Scheduling, privacy and storage

On side 1 use every window and all $\ell+1$ candidate indices including dummies. Include all ambient tables even failing (H) or pattern margins, all widths, prefixes and slots. Later schedule all layouts (sizes, order bit, starts, permutations), widths, retained words and slots with ancestor indices. Include both stage-2 delay choices in A at their proper dimensions, and every fourth graph key there, padding direct stops. Use one graph per window and candidate, then per entering key. Assign true tags in order to slots at actual widths and retained words, giving one true term per active key inductively. Side 2 follows §3.1's filters and guessed histories. Only coefficients indicate activity.

In (3) the first slope is uniform given $y$ by the bijection on $E,D_0$, also after inverse transpose on pivot frequencies. The raw triple $(r,E,D_0)$ is jointly uniform since $y$ masks the translation. Use independent seeds per window and candidate. At each later key fix its possible true entering history before fresh draws. Let $L_{<i}$ be the preceding principal block of $L$, invertible by triangularity. The increment at group pivot $i$ is $u_i+Y_{i0}H_{i0}v_{<i}$. Thus in $B_*L^{-1}$ each nonpivot member has a unit at its own pivot, zeros at later pivots and preceding row
$$
 (R_{ia}+Y_{ia}H_{ia}+Y_{i0}H_{i0})L_{<i}^{-1}.
$$
These rows are independent uniform by rowwise bijections since all pivot and group tests are fixed before the draws. Conditional on those draws and subsequent tests all other slopes are independent uniform by fresh translations.

Use the same laws on dummies with shape determined by scheduled axes alone. Induction gives a graph law independent of target and pattern. Share fresh raw seeds per key across guesses, which may compute different tests. The raw list including stopping uses only its pattern, public parameters and uniform seeds. Both assertions include lengths, order and repetitions.

Use a common physical first transform per window and raw inverse lookups. For each layout (16) partitions by prefix. Each later bijection partitions its parent. If $b_0$ outputs are fixed in a dimension $s$ slice then the $2^{b_0}$ children total $2^s$ cells. The next graph reads $2^{s-b_0-\ell}$ per child, hence $2^{s-\ell}$ over all children. This also accounts for the delayed field. Width and layout grids are bounded since (4) uses only length and width. Empirical schedules and slots at bounded depth cost $2^{o(h)}$ in reads, sharing dictionaries. Thus storage is $O(2^h)$ cells per split and side, with $2^{h-\ell+o(h)}$ graph reads.
