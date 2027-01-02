# 3. The hidden split

Use graphs on side 1 and raw reads on side 2. At each positive point $e$ of (8) put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$, using primed parameters of §2.1 at $d'$. Place each §4.1 window $T$ first and complemented in its layout. Section 4 supplies support on $\mathcal Q=\{q:\big||q|-d'\big|\le\tau'\}$, a target $A=\mathbf1+\zeta_T\in\mathcal Q$ and a selected window satisfying
$$
 \mathbb E\mathcal D^{(j,a)}(A,U)\le\widehat D_j+10^{-10}
 \qquad (0\le j<4,\ a\in I_j). \tag{H}
$$
Average over positions for each individual table. Test their conjunction once, with no extra copies of the history. Only the raw side uses §4.4's four-symbol word $U$. Schedule four stages in A, $0<e\le.0751$, and three in H, $.0751<e\le.195$. Apply §1 throughout.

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
With $D_{\max}=.19$ in A and $.5$ in H use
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
 a_2=.075,\quad a_3=.124.
$$
The analytic multipliers $\beta_2,\beta_3$ of (20) are given in §3.9.
Elsewhere defer zero.

**Adaptive stop.** At a child after stage 3 let $z$ count all remaining flags. In H stop here. In A use the following test on the raw history, before drawing any fourth-stage coins. Stop here if $4^z\le 2^\ell 3^z$. Otherwise take stage 4 and stop. On stopping after stage 3 list all $2^z$ completions on the raw side, with coefficient $-1$ on the true completion and zero elsewhere. Indeed the next correction to the first three signed graphs has negative sign. The graph side still schedules the fourth graph on every A key, with its usual dummy law and zero coefficients on stopped keys. The raw side makes this decision on every guessed history, including inactive ones, since $z$ depends only on earlier tests, guesses and the active layout of that guess. Neither side needs any message about stopping. On a continuing key the entering point is fixed before the fourth draw. Hence the conditional graph law is the same on stopped, continuing and empty keys, by §3.4. Use a fixed supply of fresh fourth-stage seeds at all keys, ignoring the unused seeds on the raw side. Never send a true-history flag. Conditional on the same earlier raw transcript, including the local pattern and seeds, the entire stops-and-continuations list is a function of these data and fresh raw seeds. So even recording all such decisions on the raw side would preserve its index-independent marginal. The graph side has no stop indicator and its fixed schedule cannot distinguish the dummy from the corresponding real graph. These are separate marginal claims, not a claim of joint independence of the two lists. All raw completions use the physical inverse already needed for terminal reads.

Put $c=\log(3/2)$. By §3.6 a continuing A child costs at most $2^{\ell+cz+o(h)}$ raw entries. The test compares $2^z$ and $2^\ell(3/2)^z$ exactly. Thus, for any $0\le\theta_s\le1$, the A cost is bounded by
$$
 2^{o(h)}\min(2^z,2^{\ell+cz})\le 2^{p\ell+\tau z+o(h)},\qquad
 p=1-\theta_s,\quad \tau=c+(1-c)\theta_s. \tag{6}
$$
In H take $(p,\tau)=(0,1)$. The parameter $\theta_s$ is used only in the estimate. The decision rule itself is identical at every A width. For each guessed history the comparison has polynomial bit cost and direct enumeration uses polynomial work per entry. No new layout is required.

**Sizes.** Put $D=d/\ell$. In A define $\kappa,\rho,\omega_4,\kappa_C$ independently by linear interpolation between consecutive knots of this table. In particular, $\kappa_C$ is the tabulated piecewise-affine schedule itself, not a minimum of two other schedules. The last two rows check the control capacities.
~~~
D 0 0.068 0.09 0.11 0.13554 0.15756 0.19
kappa 0 0.4275 0.474065673 0.515881704 0.552593153 0.579835701 0.6166
rho 0 0 0 0.155898692 0.320882386 0.443 0.39
omega4 0 0 0 0 0 0.28307 0.31102
kappa_C 0 0.4275 0.360134327 0.298318296 0.236066847 0.186698349 0.1176
omega 0 0.438 0.438 0.438 0.438 0.438 0.438
~~~
Use
$$
 k=\lfloor\kappa\ell\rfloor,\quad k_C=\lfloor\kappa_C\ell\rfloor,\quad
 B=\lfloor.438\ell\rfloor,\quad C=\min(B,\lfloor219d/34\rfloor). \tag{4}
$$
More explicitly, for consecutive knots $D_q<D_{q+1}$ and $t=(D-D_q)/(D_{q+1}-D_q)$, every tabulated rate $r\in\{\kappa,\rho,\omega_4,\kappa_C\}$ satisfies $r(D)=(1-t)r(D_q)+tr(D_{q+1})$. In H set all these group and control parameters zero. In A use $\omega=\min(.438,219D/34)$; its two expressions coincide exactly at the listed knot $D=.068$, and each is affine on either side. Likewise the limiting expression for $C/\ell$ has no unlisted switch.

**Affine control lemma.** At every knot the table gives $\kappa_C\le\kappa$ and $D+\kappa+\kappa_C\le.9242$. On each knot interval, using the same $t$ for all three interpolants makes each left side affine, so both inequalities hold throughout by taking the corresponding convex combination of their endpoint forms. In particular this needs no minimum operation and introduces no interior kink. The interval $[.068,.09]$ has endpoint values of $\kappa-\kappa_C$ equal to $0,.113931346$ and of $.9242-D-\kappa-\kappa_C$ equal to $.0012,0$. The slopes of $\kappa_C$ and $\kappa-\kappa_C$ there are $-67365673/22000000$ and $113931346/22000000$ respectively. Thus $0\le k_C\le k\le.6166\ell$, $k_C\le.4275\ell$, and $m=\ell-d-k\ge k_C+.075\ell$ by rounding down, using also $.9242<.925=1-a_2$. Also $d\le C\le d+k$ by flooring $D\le\min(.438,219D/34)\le D+\kappa$ on every piece. The pool leaves $n_s=n_0-4k\ge2\ell$ singletons in A since $(5+4\cdot.6166).0751<1$. In H, $m\ge.5\ell$, $n_s\ge\ell$.

**Stage 2.** Pivot on inherited axes $I$ with $X_I=g$, the first $m$ preferred sites as source and original member zero of each of $k$ quartets. Call the other $d+k$ preferred sites spares. The first $k_C$ source sites control the first $k_C$ quartets respectively. Status K or U denotes a certain or flagged control, O an ordinary quartet.

Use binary integers with xor and parity dot products. For each size choice take a binary matrix $M$ on the $d$ inherited bits. Block $M_i$ has two rows for a controlled quartet and three for O. At word $q$ take symbol $M_iq_I$, appending the control bit $q_t$ as low bit when present. Write $x_i$ for this symbol on $X$, $z_i=M_iv_I$. At the **output** symbol select the member indexed from zero by
$$
 s_E=(0,1,2,1,3,0,2,3).
$$
Call $s_E(x_i)$ the origin. A pattern gives status, $x_i$ and entering member flags. A type counts patterns jointly with $z_i$. For every pattern assignment and type let $\mathcal T$ contain all compatible displacement words $(z_i)$ of length $m_c=3k-k_C$. For uniform $v_I$ require
$$
 \Pr(Mv_I\in\mathcal T)\le S(h)\max(2^{-d},|\mathcal T|2^{-m_c}). \tag{K}
$$
Double all $2^{7k+k_C+o(h)}$ indicators on the $d$ columns by §2.2 at $h$, evaluating at zero and dividing by $2^d$. This covers symbols depending on $M$. Trials and arguments each use $m_c$ bits so work fits $2^{13k-k_C+o(h)}$ with $13\cdot.6166\cdot.0751<1$.

Fill the quartets then singletons from the pool by the permutation rule below with classes (status, $x_i$) at density $\beta=w/n_0$. Among the source retain its first $m-r_2$ sites; additionally retain one output per quartet.

**Type-dependent release.** In A the raw history knows the pattern assignment and the displacement type at its tag, before any chain or free tests are needed. Use $i=1$ if $|\mathcal T|2^d\le 2^{m_c}$, and $i=0$ otherwise. Compute the cardinality by multinomials within patterns. Take $i=0$ in H. For $i=0$ retain the inherited output $I'=X_I+v_I$ too. For $i=1$ leave all of $I'$ in the child as its first $d$ free axes. These bits have no flags: their values are known on the raw side. In this case (K) bounds the number of possible $v_I$ per type by $S(h)$, a cost for slots, not a restriction on which $I'$ values occur in the physical array. Schedule both layouts in A, irrespective of type.

**Stage 3 in A.** Use the mixed ordinary layout exactly when $i=1$ and $D\ge.09$; otherwise use the controlled pair layout. Here and below $D$ for the decision is the actual ratio, not a limiting value. The raw history determines the layout. Both shapes are scheduled on side 1 wherever dimensionally possible.

**Controlled pairs.** Put $C'=C-id$. Take the $id$ released axes followed by the first $C'$ unused preferred positions as controls, starting the latter with the deferred sites. Let $x$ be the surviving flag fraction among the $n_s$ singletons. Take $B-C$ more controls in a balanced window there, then $\ell-2B$ noncontrols in a balanced window on its complement. Keep complements in cyclic order. Rotate the noncontrols by the prefix rule. The first window's error transfers to the remainder, so retained noncontrol prefixes have at most their length times $x$ plus $4h/Q_0+O(1)$ flags.

**Pair pool.** Now include **all** $F_s=d+k+r_2-C'$ leftover preferred positions (deferred sites and spares outside the controls). Complete this list to $2B$ with a balanced window from the remaining singletons. Indeed $0\le F_s\le .634\ell+O(1)<2B$ by (4) at the knots and $n_s\ge2\ell$. The singleton part has count within $4h/Q_0+O(1)$ of its size times $x$, by transferring the two earlier window errors through complements. Keep all unused positions in prescribed order. Fill $B$ pairs by the rule below on exactly these $2B$ sites, one per control in order, classes (status, $X_t$). Select the original member indexed by the output bit of $t$. Pivot on controls then noncontrols as source and member zero of each pair. Retain selections and source except the last $r_3$ noncontrols, possible since $\ell-2B\ge.124\ell$. All sizes, window starts and permutations are among the bounded layout choices; in particular no layout specifies a flag word.

**Mixed ordinary groups.** In this layout alone use
$$
 m_3=\lfloor .124\ell\rfloor,\quad B_o=\ell-d-m_3,\quad B_4=\lfloor\rho\ell\rfloor,\quad B_2=B_o-B_4,\quad F_{s,4}=\lfloor\omega_4\ell\rfloor .
$$
Use $B_2$ ordinary pairs, then $B_4$ ordinary quartets (O). Pivot on all $d$ released axes as inherited inputs, $m_3$ noncontrol singleton sites as source and original member zero of each of the $B_o$ groups. Split the $F_s=d+k+r_2$ leftover preferred positions in their established deferred-then-spare order into the first $F_{s,2}=F_s-F_{s,4}$ pair-bound sites and the last $F_{s,4}$ quartet-bound sites. The latter cut is at fixed index $d+k-F_{s,4}$ within the spare bin, including its endpoint when $F_{s,4}=0$. Choose disjoint balanced singleton windows in order: the prefix-rotated source, the $2B_2-F_{s,2}$ pair completions, and the $4B_4-F_{s,4}$ quartet completions. Keep unused sites in order. The four windows have the same $4h/Q_0+O(1)$ density transfer bound as before. Apply the permutation rule separately to the mixed pair list and mixed quartet list at their actual densities.

Indeed $b_4=\rho$, $b_2=.876-D-\rho$ are the limiting rates per $\ell$. At every knot from $.09$ on,
$$
 b_2>.27,\quad 0\le b_4<.444,\qquad 2b_2-(D+\kappa+.075-\omega_4)>.018,
 \quad 0\le\omega_4<\kappa-.02,\qquad 4b_4-\omega_4\ge0 .
$$
These inequalities extend by affinity and $B_2\ge b_2\ell$. Even $m_3+2B_2+4B_4<3\ell$ eventually and $n_s\ge3\ell$ since $(6+4\cdot.6166).0751<1$.

Write $I$ for this stage's inherited positions. Use a second binary matrix $M'$ on these $d$ inputs with one row per pair and three per quartet. At group $a$ let $x_a=M'_a X_I$, $z_a=M'_a v_I$ for the **new** tag. Multiply the inherited output by $M'_a$ to obtain the selector symbol $x_a+z_a$. Use this bit directly as member index for pairs, and apply $s_E$ for quartets. Retain all inherited outputs, all selections and the source except its last $r_3$ positions. The inherited outputs thus determine the inverse permutations in this stage; the earlier inherited outputs are recovered later in the reverse traversal, not guessed from the new tag.

Require (K) for $M'$ with $m_c=B_2+3B_4$ and patterns consisting of group size, $x_a$ and the entering member flags. Use **one joint type** counting these patterns with displacements. Stage three does not release axes. For the fixed group sizes, use all $2^{3B_2+7B_4+o(h)}$ indicators over assignments and types, with trials and arguments of $m_c$ bits, in $2^{5B_2+13B_4+o(h)}$ work, within $2^{h+o(h)}$ since $(5\cdot.786+13\cdot.444)\cdot.0751=.7286202<1$. Apply the permutation rule separately to the pair and quartet lists, with classes $x_a$. All matrices here are shared by size, not chosen from private histories.

**Permutation rule.** Before filling, classes are fixed. Require every ordered member flag word count per class within $h/Q_0$ of prediction under independent flags at the list's actual density, including both unused-site counts. For pairs use the mixed list density, not the singleton density. For stage-three quartets use their own list density. Changing the total predicted flag count by $4h/Q_0+O(1)$ costs at most another $4h/Q_0+O(1)$ per count: for groups of size $a$ the word probability is $a$-Lipschitz by coupling, with $1/a$ as many groups as sites.

A uniform permutation changes each predicted mean by at most six. Couple with replacement sampling until a repeat, of probability at most six divided by list length per group. On revealing images successively, swapping two next images in completions changes a count by at most two. Thus centered conditional increments lie in $[-2,2]$ with exponential moments bounded by $\cosh(2t)\le\exp(2t^2)$ by convexity and the series. Multiply and optimize Markov for two-sided tail $2\exp(-u^2/(8h))$. At $u=h/(2Q_0)$ sum over at most $24\cdot16+2$ counts. Failure is eventually below $\exp(-h/(64Q_0^2))$.

Cover all $\le2^{2h}$ flag and class inputs by $256Q_0^2$ permutations per size. Indeed the list uses at most $h$ flags and classes at most $4k$ at stage two, $2B$ for controlled pairs, or $B_2+3B_4$ for mixed ordinary groups, each at most $h$ bits. Choose images successively minimizing the conditional expected number still missed. Each round reduces that count by a factor at most $\exp(-h/(64Q_0^2))$, leaving fewer than one. Enumerate remaining flag words of prescribed weight, equiprobable with denominators dividing the remaining factorial. This fits $2^{3h+o(h)}$ work. Check coverage and use the first passing permutation.

**Slices.** Move selections to designated slots, companions in member order. This is bijective since all selector inputs remain at designated positions, including $I'$ even when free. In a released layout, after undoing later stages, read $I'$ from the child itself and combine it with the retained controls to undo the quartet permutation. In particular the layout does not store a separate child array for each possible displacement or type. Invert with their final values, undoing layouts through (16) in reverse. In H stage 3 uses the first $\ell$ remaining axes as source. Stage 4 does likewise since $h-3\ell\ge\ell$. Keep complement order. Stage 2 fixes $\ell-r_2-id$ outputs, stage 3 fixes $\ell-r_3$; use zero deferrals where unspecified.

## 3.3. Tests, widths and loads

Use $g'$ groups, $t'$ controls and $m$ source sites. Take $(g',t')=(k,k_C)$ at stage 2 and $(g',t',m)=(B,B,\ell-B)$ at stage 3 in A. For mixed ordinary groups override this by $(B_o,0,m_3)$ with $d$ inherited positions. Elsewhere after stage 1 take $(0,0,\ell)$. Write $v=(v_I,Z,u_1,\ldots,u_{g'})$ with source inputs $Z$ reversed and group pivot inputs $u_i$. Test $I$ by zero, using $d=0$ locally except at stage 2 and in the mixed ordinary layout. Test source positions by $T=J'Z$ with $J'$ strictly lower triangular, subdiagonal ones and free entries farther below.

**Group tests.** For quartets suppress $i$ in $x_i,z_i$. Use member order $\pi_x(0),\ldots,\pi_x(3)$ and input $w=T_x^{-1}(z,v_t)$ for K,U or $w=T_x^{-1}z$ for O. The linear $T_x$ fix the low unit vector $1$. These triples $(T_x(2),T_x(4),\pi_x)$ in order of $x$ give invertibility and $s_E(x+T_xa)=\pi_x(s_E(a))$ by checking eight inputs.
~~~
(2,4,0123) (5,3,1032) (2,5,2103) (4,3,1230)
(5,2,3012) (3,4,0321) (3,5,2301) (4,2,3210)
~~~
Use the following tests in that standardized order.
$$
 \begin{array}{c|cccc}
 K&T_t&1\cdot w&3\cdot w&7\cdot w\\
 U&7\cdot w+T_t&1\cdot w&2\cdot w&4\cdot w\\
 O&L_i^o&1\cdot w&3\cdot w&4\cdot w
 \end{array}
$$
For controlled pairs use standardized order $X_t,1+X_t$ and tests $(v_t+T_t,v_t)$ at either status. Only the output bit selects the physical member. For ordinary pairs use standardized order $x_i,1+x_i$ with tests $(L_i^o,z_i)$: selection is the origin for $z_i=0$, the partner for $z_i=1$.

Stage 2 has three consecutive blocks: the $k_C$ controlled quartets followed by the O quartets in two blocks of sizes $\lceil(k-k_C)/2\rceil,\lfloor(k-k_C)/2\rfloor$. In each O block starting after $j$ groups put $a=(v_I,Z,u_1,\ldots,u_j)$. Use a new bank $L_i^o=G_i^o a$ at the standardized origin, with one row for each flagged origin and zero on unflagged ones. For mixed ordinary groups take six consecutive blocks of sizes differing by at most one, using the same bank rule from $j=0$ onwards, with no controlled groups. Thus the tests in original order have form $H_{ia}v_{<i}$ with $v_{<i}=(v_I,Z,u_1,\ldots,u_{i-1})$ (in a member subscript $a$ denotes the member). Use $H_{i0}$ on the pivot, making $J$ strictly lower triangular.

First construct the chain. Within a block of groups set $R_{i0}=0$ and draw independent uniform rows $R_{ia}$ on all preceding coordinates for $a\ne0$. Use this rule first on the controlled groups, then for each O block in turn construct its own $G^o$ and use the rule on that block. For controlled pairs just use one controlled block. Give nonpivots translation $u_i+R_{ia}v_{<i}$. Every member output is
$$
 X_{ia}+u_i+R_{ia}v_{<i}+Y_{ia}\mathbf1_{\{H_{ia}v_{<i}=0\}}. \tag{B}
$$
On remaining sites outside groups and pivots use zero tests off flags and free rows $G_f$ on the full tag for flags. Construct $G_f$ after (B), then draw the remaining translation rows independently uniformly on the full tag.

**Widths.** Guess discrepancies $\zeta_t$ on surviving controls, zero otherwise. Together $I'=X_I+v_I$ and $X_t+v_t+\zeta_t$ determine selections. Record the effective bit $v_t+\zeta_t$ jointly with the quartet type on controlled quartets, giving standardized effective symbol $w+\zeta_t$. For mixed ordinary groups keep the joint displacement type; apply the O quartet rule also at stage three. For controlled pairs record counts of classes (status, $X_t$, member flags, effective bit), the last bit being the standardized selection.

At trial width $r$ form products of masses $q(a,i)$ for $i$ zeros on sets of $a$ tests.

* In $Q_p$ separate flagged noncontrol chain sites by retention. For K quartets with flagged standardized origin use $T_t$ once, splitting by origin selection. For U quartets use $T_t$ by class of pattern, $z$ and effective bit. For controlled pairs use $T_t$ by the pair classes above. O partner tests enter no product.
* Put $Q_b$ equal to the analogous product for flagged O origins, separating selected from unselected and by block, also in the mixed ordinary layout. Write $Q_b=\prod_{a=1}^6 Q_{ba}$, one for an absent bank. Include both set sizes and zero counts even when the bank argument vanishes; the split by block is not inferred from the aggregate displacement type.
* In $Q_f$ use free rows, separating spares, reserve and singletons at stage 2 and using one set elsewhere.
* Stage 2 split the deferred chain and spare sets further by membership among the $C'$ future preferred controls in A, using $C'=0$ for mixed ordinary groups. In the mixed layout also split the fixed spare bin at $d+k-F_{s,4}$. That cut never meets the moving retention cut, so it adds no width transfers and only one free-test count. These are the first $\min(C',r)$ deferred sites in source order followed by the first $(C'-r)_+$ spares. This split is determined at each trial tag and width, before the test draws.

Use the largest width passing $2^r Q_p Q_b Q_f\le1$. Zero passes. Only noncontrol chain and spare sets may change with width. Guess remaining retained discrepancies. Let $\pi$ record the refined type or pair classes, $Q_p,Q_b$ counts, discrepancy-one counts per control class and surviving selected and other O flags separately. Within a class of size $a$ with $i$ test zeros and $j$ guessed ones, (test, guess) outcomes $(0,0),(0,1),(1,0)$ have counts $i-j,j,a-i$. With effective bits these determine member survivals. For K quartets only the origin depends on $T_t$ and its split counts suffice. Add free counts $\nu$ for the full profile.

**Searches.** Apply §2.2 at $h$ with independent fair free entries, successively to the chain, up to six O banks and $G_f$, including the loads below. Empty banks can be treated as vacuous searches. For each trial width count pairs of a **full nonzero tag** and a legal retained guess word, including controls and selected members, before width decisions. Write $N_{\pi,\nu}$ for these profile counts. Include every $u_i$. At a fixed tag and guesses with tests fixed, the translations do not enter selections, flag counts or guess legality. In particular the random trials for these counts need not simulate the translations.

Let $m_{\pi,\nu}$ be the mean over independent trials of all (at most eight) searches. In each search with preceding banks fixed add the average, over the $P$ initially positive-mean profile and width pairs for this search, of the conditional expected final count divided by its mean at the start of this search. Average also over all still future banks inside each expectation. Use zero for an empty family. The initial price is at most one, final at most two. A zero conditional mean forces zero on all completions. Thus with $P_*$ the polynomial number of all profile and width pairs,
$$
 N_{\pi,\nu}\le (2P_*)^8 m_{\pi,\nu}. \tag{F}
$$
For a fixed nonzero tag the free rows have count law $Q_f$; each O bank separately has the corresponding product law if $a\ne0$, otherwise all its tests give zero. These laws concern trials, not the optimized matrices.

Enumerate tags and guesses for conditional means. They fix all bank arguments, selections, chain classes and all O partner tests. Guessed ones require zero tests, pinning individual bits or rejecting conflicts since a controlled member uses only its control's chain bit at fixed tag. Trial rows are independently fair if a pending entry acts on a one, fixed otherwise. Use pin probabilities and shifted binomials on remaining disjoint sets. Polynomially many polynomial-bit dyadic means give polynomial-bit price denominators.

**Load calculation.** Start a §2.2 indicator $f(s,x)$ with $t$ deterministic bits $s$ and random argument $x$. Double by columns $(D_i,C_i)$ in descending order $t,\ldots,1$ with $D$ unit lower triangular and $C_i$ uniform given the past and $D_i$ in the trial. Then simultaneously at all offsets $x_0$
$$
 \sum_{a\in\mathbb F_2^t}f(Da,x_0+Ca)
 \le S(h)\max(1,\sum_s\mathbb E_x f(s,x)).
$$
Earlier shifts preserve the load by pairing subsets. Add their combination making $D_i$ the $i$th unit vector. Given $D_i$ this preserves uniformity and every trial load, so §2.2 applies with the same price. Each deterministic argument occurs once, giving the mean.

Fix an entering point, positive trial width $r$ and retained word. With no release at this stage (in particular at stage 3) these determine $v_I$ via $I'$. With release, condition further on the unrefined displacement type and any one of its at most $S(h)$ possible $v_I$ at that point. In both cases the effective bits follow by subtracting $X_t$ from retained control values, hence all selections are fixed. Locally let $D=[1,r]$ index deferred chain positions and $R$ the rest. With $\Lambda=\operatorname{diag}(Y_R)$ and $b$ the retained chain output plus $X_R+Y_R$, (5) gives
$$
 T_D=J'_{DD}Z_D,\quad Z_R=b+\Lambda T_R,\quad
 T_R=A(J'_{RR}b+J'_{RD}Z_D),\quad A=(I+J'_{RR}\Lambda)^{-1}.
$$
The inverse exists by triangularity.

Include every $r,v_I$, effective bit word, $\Lambda$ and chain count vector in the chain search, even failing widths. Fix $Z_r$ either way. Use the count indicator with $T_1=0$, deterministic argument $T_{2:r}$ and random argument $T_R$. At columns $i<r$ in descending order use shifts $(J'_{2:r,i},A J'_{R,i})$. The subdiagonal lies in $D$, giving the triangular first part, with $A$ fixed before the fresh second part. Offsets cover all $b,Z_r$. The sum of means is at most $2^{r-1}\cdot2Q_p$ by conditioning on $T_1=0$. Summing both choices of $Z_r$, the set $\mathcal B$ of $Z_D$ satisfying chain counts alone has size at most $2S(h)\max(1,2^rQ_p)$.

In each group block, after (B), each selected member $a_i$ with retained value $o_i$ determines
$$
 u_i=o_i+X_{ia_i}+Y_{ia_i}+(R_{ia_i}+Y_{ia_i}H_{ia_i})v_{<i}.
$$
Thus $u_i$ is affine in $Z_D$ inductively. Only the constant uses $o_i$. Apply the following count search to each of the O banks and then to $G_f$. For an O bank all earlier blocks have already been solved, so the argument $a$ is affine with direct coordinates $Z_D$. For $G_f$ all groups have been solved, and the full tag is likewise affine. In each search include the preceding labels, $b$, selected masks of groups already solved, and count choices (even if not yet passing). Starting with $\mathcal B$ above, use
$$
 f(s,x)=\mathbf1_{\mathcal B}(s)\mathbf1_{\text{bank counts}}(x)
$$
on deterministic $Z_D$ and this bank's test bits. Choose columns on the available $u,v_I$ first, then on $Z$ in descending order. At $i\le r$ the deterministic shift is the $i$th unit vector and the effective random column is the fresh direct column plus fixed combinations of columns on $u,Z_R$. Offsets cover all affine constants. The bound on the number remaining is $S(h)\max(1,|\mathcal B|Q)$ with $Q=Q_{ba}$ for the current block or $Q_f$. This is a load bound even at argument zero. Feed the actual surviving subset into the next search: include the previously solved selected member values $o_i$ as labels for this subset. They determine all previous offsets together with the existing labels and masks. No offset from a later draw is needed to construct an earlier bank.

Since each $Q\le1$, the final bound is at most $2S(h)^8\max(1,2^r Q_p Q_b Q_f)$, hence at most $2S(h)^8$ at passing widths. Width zero gives uniqueness at fixed $v_I$ directly.

For a released layout multiply the per-count bound (also at width zero) by $S(h)$ to sum over $v_I$, since the refined counts give the unrefined displacement type. Apart from counts and this choice all labels are fixed at the given point and retained word. Refined types have at most $2\cdot1024$ controlled cells and $1024$ O cells, or $32$ controlled pair cells or $16+1024$ mixed ordinary cells. With two extra counts per control class and fewer than a hundred other counts including all bank splits, $(h+1)^{50000}S(h)^9$ slots suffice per width and retained word.

**Work.** Labels plus deterministic arguments per history use at most $d+t'+2(m-r)+2g'+r\le 3\ell$ bits besides counts for $v_I$, effective bits, retained mask and constant, selected masks, previous selected values and $Z_D$. Thus $2^{3\ell+o(h)}$ pairs (table, deterministic argument) fit §2.2 eventually. Joint arguments fit $h$ bits since free rows plus $r$ fit the current dimension. With $2^{2\ell}$ tag and guess words, at most $2^h$ trials and $2^h$ random arguments per step, work fits $2^{2h+3\ell+o(h)}$ per history including solving per deterministic argument. There are at most $2^{2\ell+o(h)}$ initial guesses with slots and at most that many extensions per guess. Thus the searches including post-draw steps fit $2^{2h+7\ell+o(h)}<2^{3h}$ eventually in A and stage 2 fits $2^{2h+5\ell+o(h)}$ in H. Stage 3 in H and 4 in A can be prepared per pivot flag word and remainder flag count in flagged order. All searches fit $2^{3h+o(h)}$. Check sufficient dimensions and table bounds publicly for all draws. Allow empty sets and zero inherited length.

## 3.4. Scheduling, privacy and storage

On side 1 use every window and all $\ell+1$ candidate indices including dummies. Include all ambient tables even failing (H) or pattern margins, all widths, prefixes and slots. Later schedule all layouts (including both release choices in A, sizes, order bit, starts and permutations), widths, retained words and slots with ancestor indices. Include every fourth graph key in A. Use one graph per window and candidate, then per entering key. Assign true tags in order to slots at actual widths and retained words, giving one true term per active key inductively. Side 2 follows §3.1's filters and guessed histories. Only coefficients indicate activity.

In (3) the first slope is uniform given $y$ by the bijection on $E,D_0$, also after inverse transpose on pivot frequencies. The raw triple $(r,E,D_0)$ is jointly uniform since $y$ masks the translation. Use independent seeds per window and candidate. At each later key fix its possible true entering history before fresh draws. Let $L_{<i}$ be the preceding principal block of $L$, invertible by triangularity. The increment at group pivot $i$ is $u_i+Y_{i0}H_{i0}v_{<i}$. Thus in $B_*L^{-1}$ each nonpivot member has a unit at its own pivot, zeros at later pivots and preceding row
$$
 (R_{ia}+Y_{ia}H_{ia}+Y_{i0}H_{i0})L_{<i}^{-1}.
$$
These rows are independent uniform by rowwise bijections block by block: tests up to and including the current block are fixed before its draws. In particular, an O bank may depend on translations of previous blocks but cannot change their slopes. Conditional on those draws and subsequent tests all other slopes are independent uniform by fresh translations.

Use the same laws on dummies with shape determined by scheduled axes alone. Induction gives a graph law independent of target and pattern. Share fresh raw seeds per key across guesses, which may compute different tests. The raw list uses only its pattern, public parameters and uniform seeds. Both assertions include lengths, order and repetitions.

Use a common physical first transform per window and raw inverse lookups. For each layout (16) partitions by prefix. Each later bijection partitions its parent. From dimension $s$, fixing $a$ outputs gives $2^a$ children of dimension $s-a$, hence $2^s$ cells and $2^{s-\ell}$ reads per visit when a graph follows. This applies also with $a=\ell-r_2-d$ in a released layout. Width and layout grids are bounded since (4) uses only length and width. Empirical schedules and slots at bounded depth cost $2^{o(h)}$ in reads, sharing dictionaries. Thus storage is $O(2^h)$ cells per split and side, with $2^{h-\ell+o(h)}$ graph reads.
