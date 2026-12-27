# 3. The hidden split

For (8) use graphs on side 1, raw reads on side 2. At each positive $e=w$ set $d'=\lfloor eh/2\rfloor$, $\ell=2d'$ and use primed parameters from §2.1 at $d'$. Give each §4.1 window $T$ a layout with its bits first and complemented. Section 4 supplies support in $\mathcal Q=\{q:\big||q|-d'\big|\le\tau'\}$, target $A=\mathbf1+\zeta_T\in\mathcal Q$ and a selected window satisfying
$$
 \mathbb E\mathcal D^{(j)}(A,U)\le\widehat D+10^{-10}
 \qquad (0\le j<4). \tag{H}
$$
Here $U$ is §4.4's four-symbol word on this window, available only on the raw side. Expectations use a uniform position. Take consecutive bands A, B, H with right endpoints $.0625,.0738,.195$, open left and closed right. A and B are mixed. Use §1's public checks and fallback throughout.

## 3.1. First pivot, bucket and order of the suffix

Apply (3) in the pivot basis $[Z'\mid R']$ with $l=h'$ tag bits, $h-\ell$ suffix sites and fresh uniform translations. Tag zero contributes only the target. A correcting pivot $q\in\mathcal Q$ has tag $v=(T_A R')^{-1}T_A(q+A)\ne0$, reference $P=q+R'v\supseteq A$ and known suffix part $X=r+Eq_0+D_0v$. Flag the zeros of $Gv$. The discrepancy from $X$ is $y$ restricted to those flags.

**Tests and tables.** Put two consecutive sites per pivot position $i$ first in the suffix. With multiplicities $(r_0,r_1,r_2,r_3)=(1,2,1,2)$ test $W_i=(R'v)_i$ on $r_{U_i}$ sites starting with the first. A repeat controls two distinct discrepancies. For a remaining second site test $\Omega_i$ from $F'v$, in order, where $F'$ has $f_U=\sum_i(2-r_{U_i})$ rows. Otherwise put $\Omega_i=*$. Write $Z_i=(W_i,\Omega_i)$. The last $n_0=h-3\ell$ sites, the pool, test $G_o v$. This defines $Gv$.

Record the number $w$ of pool flags and counts of $(A,U,P,Z)$ with the given $U$ margin, $A\le P$, $A,q=P+W\in\mathcal Q$ and (H). Here and below $M(B\mid C)$ multiplies the multinomials for $B$ within letters of $C$. Write $q(a,j)=2^{-a}\binom aj$, using empty factors one. The binomial coefficient is between $2^{aH(j/a)}/(a+1)$ and $2^{aH(j/a)}$ by bounding the modal probability at mean $j$. Put
$$
 Q_o=q(n_0,w),\quad Q_U=2^{-\ell-f_U}M(Z\mid U),\quad
 M_Z=M(Z\mid A,U),\quad M_P=M(P\mid A,U,Z).
$$

**Candidates.** For each $U$ construct at most $\ell+1$ stacks $(R',F',G_o)$. Initially all slab anchors are uncovered. For each stack use §2.2 with parameter $h$ and independent fair column trials. For every slab anchor take all compatible $(A,U,Z)$ counts and $w$. Double each count indicator on all $l$ columns. Its density is $2^{-\ell-f_U}M_Z Q_o$, so the final mean is $2^{l-\ell-f_U}M_ZQ_o$. At argument zero §2.2 bounds the number of realizing tags by $S(h)\max(1,2^{l-\ell-f_U}M_ZQ_o)$.

For a profile $p$ of $(U,Z)$ counts and $w$ let $n_p$ count its nonzero tags. Use all $N_{\rm prof}$ possible profiles and add the price
$$
 8\mathbf1_{\operatorname{rank}R'<l}
 +8\operatorname{avg}_{A\text{ uncovered}}\#\{x\ne0:x^\top T_A^0R'=0\}
 +\sum_p\frac{n_p}{4N_{\rm prof}2^lQ_UQ_o}.
$$
Its initial mean is at most $8(2^{l-\ell}+2^{h'_0-l})+1/4<1$ eventually by §2.1. For conditional means use those rank formulas. A tag output is uniform when a pending column participates, fixed otherwise. Final price at most two gives full column rank, $n_p\le8N_{\rm prof}2^l Q_UQ_o$ and full row rank of $T_A^0R'$ on at least three quarters of uncovered anchors. Remove successes and repeat until covered, within the stated count since there are at most $2^\ell$ anchors. Complete $T_A$ on successes and choose each complement $Z'$ by §2.1. In public generation ignore (H), so the common basis below works for every threshold. With $4^\ell$ patterns, $2^{\ell+o(h)}$ tables per stack and at most $h-\ell$ bits per argument or trial, work fits $2^{2h+2\ell+o(h)}$, including ranks and profile sums.

**One physical basis.** For fixed pattern, candidate, successful anchor and table take the set of correcting $q$ realizing it with their true tags. Each counted tag fixes $Z$, leaving at most $M_P$ references and one pivot per reference. Thus the set size is bounded by
$$
 B=S(h)M_P\max(1,2^{l-\ell-f_U}M_ZQ_o). \tag{17}
$$
Take $D_{\max}=.24$ in mixed bands and $.5$ in H. Use width
$$
 d=k=\min\left(\lfloor D_{\max}\ell\rfloor,
 L_0\left\lfloor\max(0,\ell-\lceil\log B\rceil)/L_0\right\rfloor\right),
 \qquad L_0=\lceil d'/2^{40}\rceil.
$$
There are boundedly many widths. Apply (2) with parameter $2\ell$ across all sets since $2^d B\le2^\ell$ at positive width. One ordered basis works for all $2^{3\ell+o(h)}$ sets, in $2^{5\ell+o(h)}$ work including enumeration. Keep the first $d$ basis coordinates as inherited word $g$, the rest as prefix $b_0$. Each prefix leaves at most $S(2\ell)$ pivots per set.

Use the first successful candidate on the selected window and assign true corrections per table and prefix to these slots in pivot order. On every window the raw side loops over its pattern's candidates, tables, nonzero tags, pivots and slots. Compute the reference, tests and bucket, checking the slab of $q$, the $(U,P,Z)$ counts and $w$. For anchor tests use only table counts. This includes all true terms. Before filtering there are at most $2^{\ell+l+o(h)}$ trials. For fixed table and tag, $q\mapsto P$ is bijective before filtering, leaving at most $M(P\mid U,Z)\le2^{\ell H(P\mid U,Z)}$ guesses.

**Source and reserve.** Set $D=d/\ell$, $\beta=w/n_0$. Use two kinds of pool groups in both mixed bands, early quartets E and late pairs. The number of early quartets is
$$
 k_E=\min\left(\lfloor 4.5d\rfloor,\left\lfloor(.925\ell-d)/2\right\rfloor\right)
$$
in mixed bands, zero in H. Each provides one pivot axis in stage 2. Besides $g$ and those axes, this pivot needs $m=\ell-d-k_E$ source sites. The two real bounds for $k_E/\ell$ cross at $D=.0925$, with common value $.41625$.

Make two lists in pivot order, first and second sites respectively at $q_i=0$. For each $\theta\in\{0,.26,.54,.74,1\}$ take cyclic windows (§3.2) with separate grid starts, $\lfloor(1+\theta)m/2\rfloor$ sites from the first list and the rest of $m$ from the second. If short take the entire list and fill in order from like sites with $q_i=1$. Concatenate and minimize the flag fraction $\chi$ over $\theta$ and both starts. Unused sites before the pool form the reserve in physical order.

For fixed sizes and index $j$ of these three choices put source, reserve and pool in that order by $\Pi$, even off the slab. Reindex the entire array by
$$
 (q,s)\longmapsto(b_0,g,\Pi_{q,d,k_E,j}s). \tag{16}
$$
At fixed sizes and index the rule uses neither $U$ nor candidate or test outcomes. On the history $g$ is certain. Permute $X$ and the flags identically since $\Pi$ is linear at fixed $q$. To invert, recover $q$ from the prefix and the inherited bits at the address being read, then undo its permutation.

## 3.2. Recursion and choice of axes

**One recursion step.** Enter with $X+Y$, where the raw history knows $X$ and flags supporting $Y$. At stages $j=2,3$ and optionally 4 let $P$ denote $\ell$ pivot axes and $R$ the remainder. Use §3.3's tests $J,G$ and translations $D_0$. Put
$$
 L=I+\operatorname{diag}(Y_P)J,\qquad B=D_0+\operatorname{diag}(Y_R)G.
$$
Here $I$ is identity. Since $J$ is strictly triangular in the specified algebra order, apply (1) with slope $BL^{-1}$. Pivot increment $Lv$ gives
$$
 X+Y+\binom L B v=X+\binom v{D_0v}+Y\mathbf1_{\{\binom JGv=0\}}. \tag{5}
$$
The test is coordinatewise. Subtract all nonzero tags from this graph to isolate the entering point.

For each nonzero tag start with the known part $X+(v,D_0v)$. Only entering flags with zero tests survive. On retained outputs add guessed discrepancies on surviving flags, zero elsewhere, guessing controls first. On the rest carry the surviving flags. Guess every child slot. Each true term has one matching guess sequence, using the actual discrepancies even when zero. Use graph signs $(-1)^{j-1}$ starting at stage 1. After the last graph enumerate all completions of the remaining flags on side 2 with sign $(-1)^j$ on the correct occurrence. All unused coefficients vanish, also on any padding by a fixed legal address. This proves the identity by substitution once the slots suffice.

With $z$ flags after stage 3 stop if $2^z\le2^\ell(3/2)^z$. Otherwise take stage 4 at width zero and stop. Section 3.6 bounds this extra step by $2^{\ell+o(h)}(3/2)^z$ raw entries. Bounding the minimum by a weighted geometric mean gives terminal charge for $0\le p\le1$
$$
 2^{p\ell+\tau z+o(h)},\qquad c=\log(3/2),\quad \tau=1-p(1-c). \tag{6}
$$

**Grids.** Use multiples of $\lceil h/Q_0\rceil$ for later widths and late group counts. In $N$ sites use cyclic starts $\lfloor iN/Q_0\rfloor$, $0\le i<Q_0$, with empty choices at zero length. The following rules apply to any flag word.

* A minimum window has at most its proportional flag count plus $h/Q_0$. For length $b$ each site belongs to at most $\lceil bQ_0/N\rceil$ starts by counting grid points in a cyclic interval of length $b$. Average over starts.
* A balanced window is within $h/Q_0+2$ of proportional. Over exact starts counts average to proportional and adjacent counts differ by at most one. Rounding a start back to the grid costs at most $h/Q_0+1$.
* To make every trailing segment have at least its proportional count within a window minus $h/Q_0+1$, subtract the window mean from the indicators, start after a minimum prefix sum, reverse and round the start on that window's grid.

**Groups and controls.** In mixed bands cap the widths of stages $j=2,3$ at $\lfloor a_j\ell\rfloor$. Use
$$
 a_2=.073,\quad a_3=.118,\quad \beta_2=.170,\quad\beta_3=.071,\quad
 \sigma=.219,\quad \xi=.139,\quad \sigma_E(y)=.168(1-y)+.455y .
$$
Take $p=1$ in A and $p=.978$ in B in (6). In H take $p=0$, no groups and widths zero at stages 2 and later. Use $k$ locally for the **number of late pairs**. At $\beta>0$ in a mixed band round down to the late grid the following nonnegative real value, otherwise take $k=0$.
$$
 \min\left((1-a_3)\ell,\quad
 \max\left(0,\frac{d(1+\xi\beta)-\beta k_E\sigma_E(\chi)}{\beta\sigma}\right)\right).
 \tag{A}
$$
This rule uses the same integer counts for every later choice of multipliers.

Take a balanced window of $k_E$ source controls, one per E in window order. Its flag count is within $h/Q_0+2$ of $\chi k_E$. A control has status K if certain and U if flagged, distinct from the predictor $U$. Keep every control in stage 2. Rotate the noncontrols by the trailing rule in mixed bands. They number $\ell-d-2k_E\ge .075\ell>a_2\ell$.

**Selectors.** Let $I$ be the inherited axes with $X_I=g$. Fix one binary matrix $M$ on these $d$ bits per size choice. It has one block $B'$ per group, pairs first with one row apiece, then quartets with two rows apiece. The group symbol at a word $q$ is $B'q_I$, appending $q_t$ as **low** bit for E with control $t$. Write $x$ for its value on $X$ and $z=B'v_I$. Use binary integers, xor and parity dot products. Select the member indexed from zero by applying the indicated list to the **output** symbol.
$$
                   s_2=(0,1),\qquad s_E=(0,1,2,1,3,0,2,3).
$$

A group pattern gives kind, $x$, control status if present and entering member flags. A base type counts patterns jointly with $z$. For each assignment of patterns and base type let $\mathcal T$ be all compatible displacement words $(z)$ of length $m_c=k+2k_E$. For uniform $v_I$ require
$$
 \Pr_{v_I}(Mv_I\in\mathcal T)
 \le S(h)\max(2^{-d},|\mathcal T|2^{-m_c}). \tag{K}
$$
Double each indicator on all $d$ columns by §2.2 with parameter $h$, evaluating at zero and dividing by $2^d$. Including every assignment covers even $x$ depending on $M$. Pattern bits and polynomially many types give at most $2^{3k+8k_E+o(h)}$ tables. Here $k\le.882\ell$, $k_E<.417\ell$ and $e\le.0738$ in mixed bands. Thus the argument dimension is below $h$ and log table count below $2h$. Trials and arguments cost $2^{5k+12k_E+o(h)}\le 2^{2h+o(h)}$.

**Pool order.** Fill these groups from a permuted pool, leaving ungrouped sites last. The classes (kind, $x$, control status) are known before filling. In every class require each member flag word count within $h/Q_0$ of its prediction under independent flags of density $\beta$. Include the two ungrouped singleton counts.

For a uniform permutation each mean differs from prediction by at most six. Coupling to replacement sampling until a repeat costs at most $6/n_0$ per group. Exposing images successively, exchanging two possible next images in completions changes any count by at most two. Hence centered conditional increments lie in $[-2,2]$ with exponential moment at $t$ at most $\cosh(2t)\le\exp(2t^2)$ by convexity and the series. Multiplying and optimizing Markov gives two-sided tail $2\exp(-u^2/(8h))$. Take $u=h/(2Q_0)$ and sum over boundedly many tests. Failure is eventually below $\exp(-h/(64Q_0^2))$.

Cover all $\le2^{n_0+4(k+k_E)}\le2^{2h}$ flag and class inputs by $256Q_0^2$ permutations. For each, choose images successively minimizing the expected number still missed. The missed count drops by a factor at most $\exp(-h/(64Q_0^2))$ per round, leaving fewer than one. Enumerate remaining flag words of the required weight for conditional probabilities. There are polynomially many binomial denominators of polynomial bit length. Work fits $2^{2n_0+4(k+k_E)+o(h)}\le2^{3h+o(h)}$. Check coverage publicly and take the first passing permutation on each history.

**Retention and third pivot.** The stage-2 pivot uses $I$, source with controls first in window order, and original member zero of each E quartet. At width $r$ retain all source outputs except the trailing $r$ noncontrols and retain each selected E output. Leave its three companions with updated flags even if one was the physical pivot member.

In mixed stage 2 use the small branch exactly for tags with $2^d|\mathcal T|<2^{m_c}$, tested by integer multinomials. Use the regular branch otherwise, including equality.

* Regular retains $I'=X_I+v_I$ as well, giving $\ell-r$ retained outputs. Take $r_s=r_n=0$.
* Small retains $\ell-r-d$ outputs, carrying all $d$ certain bits of $I'$ to be retained at stage 3. Take $r_s=\min(d,k)$, $r_n=d-r_s$.

For the mixed third pivot take deferred $I'$ first when present, then a minimum window of $k-r_s$ of the pair selections, then a minimum window of length $\ell-k-r_n$ on the ungrouped pool. Both minima use surviving flags. The total is $\ell$ since $r_s+r_n$ equals the number of inherited axes carried. We have $k+r_n\le\max(k,d)\le(1-a_3)\ell$. Apply the trailing rule to the last window, deferring its last $r$ sites at stage-3 width $r$. The ungrouped pool suffices since $1-.0738(3+2\cdot.882+4\cdot.417)>.0738$.

In H retain the stage-2 pivot and take a minimum window of $\ell$ remaining sites for stage 3. At stages 3 and 4 retain all pivot outputs except the stated deferrals. Stage 4 takes stage-3 deferrals first and fills by a minimum window of other sites. Even after three retentions $h-3\ell\ge\ell$ sites remain. Use group order, original member order among unused members and complementary cyclic order for windows.

**Moving selections.** A layout records sizes, branch, permutation indices, windows and rotations by their grid indices. Write the mixed stage-2 output as $(I',t',z')$ with $t'$ the retained control word and $z'$ all other sites. At fixed layout apply
$$
 (I',t',z')\longmapsto (I',t',P_{I',t'}z')
$$
and a fixed reordering. The permutation puts selected E members in designated retained slots, puts the required selections and window in the next pivot and orders the complement as above. Both selector inputs remain in known positions. This is a bijection of the **entire** slice. Only then split on retained values and transform children. The raw history knows $I'$ and guesses surviving control discrepancies, so it permutes the point and flags the same way. On the small branch a later graph may change $I'$ and even which E members occupy retained slots. Undo the permutation using $I',t'$ at the final address, then invert (16) with the resulting inherited bits.

## 3.3. Tests, width choice and load bounds

In mixed stage 2 write $v=(v_C,u)$ with core $v_C=(v_I,Z)$. Use zero tests on $I$. In $Z$ put source noncontrols in reverse order then controls in order. The $u_i$ correspond to physical member zero of each E quartet. Elsewhere after stage 1 take $v=v_C=Z$ in reverse pivot order and $m=\ell$, with no groups, $v_I$ or $u$. This includes H. Undo algebra orders for storage. In each case the chain $T=J'Z$ tests the corresponding positions, with $J'$ strictly lower triangular, subdiagonal ones and all entries farther below free.

**Controlled quartets.** For control $t$ standardize by $w=T_x^{-1}(z,v_t)$ and member order $\pi_x(0),\ldots,\pi_x(3)$. Use linear $T_x$ fixing the low unit vector $1$. These triples $(T_x(2),T_x(4),\pi_x)$ in order of $x$ give invertibility and $s_E(x+T_x a)=\pi_x(s_E(a))$ by checking eight inputs.
~~~
(2,4,0123) (5,3,1032) (2,5,2103) (4,3,1230)
(5,2,3012) (3,4,0321) (3,5,2301) (4,2,3210)
~~~
Use tests in standardized order
$$
 \begin{array}{c|cccc}
 K&T_t&1\cdot w&3\cdot w&7\cdot w\\
 U&7\cdot w+T_t&1\cdot w&2\cdot w&4\cdot w
 \end{array}
$$
Write the E tests in original order as $H_{ij}v_C$. Use $H_{i0}$ on its pivot, so $J$ in (5) is strictly triangular in order $I,Z,u$. All other member tests go in $G$. After constructing the chain set $R_{i0}=0$ and draw independent uniform core rows $R_{ij}$ for original $j=1,2,3$. Use $u_i+R_{ij}v_C$ for those rows of $D_0v$. Every E output, including member zero, is then
$$
 X_{ij}+u_i+R_{ij}v_C+Y_{ij}\mathbf1_{\{H_{ij}v_C=0\}} . \tag{B}
$$

**Other remainder tests.** In a pair the origin is member $s_2(x)$ and the partner is the other member. Test the partner by $z$ when flagged. Outside E use zero tests on unflagged remainder sites. Use free rows $G_f$ on all other flagged remainder sites, including flagged pair origins, acting on the full tag. Construct them **after** the draws in (B), then draw every remaining $D_0$ row independently uniformly on the full tag.

**Profiles and widths.** First guess discrepancies $\zeta_t$ on surviving U controls, using zero on the rest. Together $I'=X_I+v_I$ and $X_t+v_t+\zeta_t$ determine selections. Refine the base type by including each controlled group's effective low bit $v_t+\zeta_t$. The standardized effective symbol is $w+\zeta_t$ since $T_x$ fixes 1.

For each trial width form two products of masses $q(a,i)$ for $i$ zeros on $a$ tests, using just these sets.

* $Q_p$ uses chain tests. Separate flagged noncontrols by retained or deferred. For K with flagged standardized origin use $T_t$ once, separating selected and unselected origins. For U use one set per class of pattern, $z$ and effective low bit, at most $8\cdot16\cdot4\cdot2=1024$ classes.
* $Q_f$ uses $G_f$, split in mixed stage 2 into ungrouped pool, reserve, selected and unselected pair origins. Use all pair selections before any small-branch removals. Elsewhere take one set.

Take the largest grid width within its cap passing $2^rQ_pQ_f\le1$. Zero passes. Only the two noncontrol sets vary with width at fixed control guesses. Guess the other surviving retained discrepancies including selected E members.

Core profile $\pi$ records refined type, $Q_p$ counts and number of discrepancy ones per U class. Full profile $(\pi,\nu)$ adds $Q_f$ counts. In a U class of size $a$ with $i$ test zeros and $j$ discrepancy ones the outcomes $(0,0),(0,1),(1,0)$ have counts $i-j,j,a-i$. Together with effective symbols these give the prescribed survivals for §§3.5–3.7. All fields are aggregate, giving polynomially many profiles.

**Two searches.** Use §2.2 with parameter $h$ and independent fair free entries in each trial, first for the chain and then for $G_f$. Each search handles its multiplicities and all its load constraints simultaneously. Include every needed actual mask and retained value as a constraint or offset, so only raw history and draws available so far enter the choices.

At each trial width count tag and legal retained guess pairs before width or branch decisions. Include guesses on controls and selected E members. For the chain let $N_\pi$ count core pairs **including zero core**, $m_\pi=\mathbb E N_\pi$ and $N_\pi^0$ its zero-core part. For $G_f$ count $N_{\pi,\nu}^{\rm full}$ on nonzero full tags. In search $j$ add as price the average of count divided by trial mean over the $P_j$ positive-mean profile and width pairs, zero for an empty family. Its initial expectation is at most one, so each final count is at most $2P_j$ times its mean. A zero mean forces zero count.

Given the chain and (B) draws the second mean is exactly
$$
 (2^{k_E} N_\pi-N_\pi^0)\,Q_f(\nu\mid\pi).
$$
Indeed $\pi$ and entering flags fix the free set sizes, including pair origins by pattern and $z$. Neither $u$ nor deferring certain $I'$ affects selections or guess legality. Of $2^{k_E}$ extensions per pair exactly one is excluded at zero core and each included tag gives independent fair free tests in this trial. Thus
$$
 N_{\pi,\nu}^{\rm full}\le4P_1P_2\,2^{k_E}m_\pi Q_f(\nu\mid\pi). \tag{F}
$$

Compute conditional expectations by enumerating tags and guess words (zero required off surviving flags). These fix selections and tested sets. Each selected E test at fixed core depends only on its own control's chain bit. Thus all legality conditions reduce to checking individual bits or pinning single chain bits, rejecting conflicts. At fixed input each independent trial row is fair if a pending entry acts on a one, fixed otherwise. Use the pin probabilities and shifted binomials on remaining rows. Polynomially many dyadic means of polynomial bit length suffice, hence also polynomial bits for the price denominators.

**One load lemma for both searches.** Start a §2.2 table with indicator $f(s,x)$ with $t$ deterministic coordinates $s$ and random argument $x$. Use shifts $(D_i,C_i)$ in order $i=t,\ldots,1$ and write $D,C$ for the matrices of these columns. Suppose $D$ is unit lower triangular and $C_i$ is uniform in the trial given the past and $D_i$. The §2.2 search then gives simultaneously at all offsets $x_0$,
$$
 \sum_{a\in\mathbb F_2^t} f(Da,x_0+Ca)
 \le S(h)\max\left(1,\sum_s\mathbb E_x f(s,x)\right).
$$
Indeed the current load is invariant under every earlier shift, by pairing subsets differing in that shift. Add a combination of earlier shifts to make $D_i$ the $i$th unit vector, possible because their first parts span the trailing coordinates. This leaves every trial load unchanged. The translation added to $C_i$ is fixed given the past and $D_i$, preserving uniformity. Thus §2.2 applies unchanged across tables, with the same added price. The sum expands the final load at $(0,x_0)$. All deterministic arguments occur once, giving the stated mean, also when $t=0$.

Fix the entering point, trial width $r$, retained output and $v_I$ if present. These fix effective controls and all selections. Locally write $D=[1,r]$ for the deferred chain indices and $R$ for the rest. All retained chain equations in (5) give, with $\Lambda=\operatorname{diag}(Y_R)$ and $b$ the retained chain output plus $X_R+Y_R$,
$$
 T_D=J'_{DD}Z_D,\qquad Z_R=b+\Lambda T_R,\qquad
 T_R=A(J'_{RR}b+J'_{RD}Z_D),\quad A=(I+J'_{RR}\Lambda)^{-1}.
$$
The inverse exists by triangularity. Thus each $Z_D$ gives one core completion before count tests. Let $\mathcal B$ consist of those $Z_D$ passing the prescribed chain counts alone.

**Chain search.** Include every positive $r$, $v_I$, effective control word, $\Lambda$ and chain count vector, even failing widths. Fix $Z_r$ either way. Use the count indicator with $T_1=0$, deterministic argument $T_{2:r}$ and random argument $T_R$. Choose chain columns in descending order. At each $i<r$ the shifts are
$$
 (J'_{2:r,i},\,A J'_{R,i}).
$$
The first parts form a unit lower triangular matrix. Given the past and the first part of this shift, the second part is uniform since the forced subdiagonal lies inside $D$ and $A$ is already fixed. The lemma's mean is at most $2^{r-1}\cdot 2Q_p$ by conditioning fair chain bits on $T_1=0$. All $b$ and both values of $Z_r$ are covered by the offsets. Summing both values of $Z_r$ yields
$$
 |\mathcal B|\le 2S(h)\max(1,2^r Q_p).
$$
This covers $r=1$, and at $r=0$ the core is already determined.

**Free row search.** After the (B) draws the selected E member $j_i$ with retained output $o_i$ determines
$$
 u_i=o_i+X_{ij_i}+Y_{ij_i}
 +(R_{ij_i}+Y_{ij_i}H_{ij_i})v_C .
$$
Thus $v$ is affine in $Z_D$, which appears directly among its coordinates. Include every passing count pair at positive width with the preceding labels, $b$ and all selected E masks. The $o_i$ affect only the constant. Take
$$
 f(s,x)=\mathbf1_{\mathcal B}(s)\mathbf1_\nu(x)
$$
for deterministic argument $Z_D$ and free test outputs $G_fv$. Choose columns on $u,v_I$ first, then on $Z$ in descending order. For $i\le r$ the shift consists of the $i$th unit vector and a fresh uniform direct column translated by a fixed combination of columns on $u,Z_R$. Hence the same lemma applies. Its mean is
$$
 |\mathcal B|Q_f\le2S(h)
$$
by passing and $Q_f\le1$. At the true affine offset at most $2S(h)^2$ tags remain. Width zero gives at most one directly.

In mixed stage 2 regular retention fixes $v_I$ via $I'$. For each small base type the strict branch test and (K) give at most $S(h)$ possible $v_I$. For fixed $v_I$, or where absent, all labels besides counts are unique at the given point and retained word. The refined alphabets have at most $16+2\cdot1024$ cells (pairs and quartets of both statuses), plus two counts per U class and eight other tested sets. Thus $(h+1)^{50000}S(h)^4$ slots suffice per width, branch and retained word.

**Work.** In mixed stage 2 let $n_c=k_E$. Apart from polynomial choices, the labels and deterministic arguments of the first search use at most $d+n_c+(m-r)+r\le\ell+n_c$ bits. Prepare for core flags, at most $4(k+k_E)$ group flags, and $d+n_c$ entering bits on $I$ and controls. Remaining sites need only counts. The argument and trial dimensions are each at most $h$. Either price takes $2^{2\ell+o(h)}$ work per trial. Thus the first searches fit
$$
 2^{2h+2\ell+4(k+k_E)+d+2n_c+o(h)}\le2^{3h+o(h)}
$$
since $.0738(2+4\cdot1.299+.24+2\cdot.417)<1$.

In the second search labels and deterministic arguments use at most
$$
 d+n_c+2(m-r)+k_E+r=2\ell-d-r\le2\ell
$$
bits besides counts. The free row count plus $r$ is at most $h-2\ell+d-3k_E+r\le h$ by excluding three companions per E pivot. The client does this search after the draws at each of at most $2^{2\ell+o(h)}$ initial histories. Even scanning $2^r$ inputs per $\mathcal B$, together they fit $2^{2h+6\ell+o(h)}\le2^{3h+o(h)}$ uniformly in the draws.

Outside mixed stage 2 both searches can be prepared per pivot flag word and remainder flag count, placing free rows in flagged order. Labels and deterministic arguments take at most $2\ell$ bits besides counts and free row count plus $r$ is at most $h$. Work fits $2^{2h+3\ell+o(h)}\le2^{3h+o(h)}$. These dimensions and table counts meet §2.2 eventually. Check sufficient bounds publicly, including for the draw-dependent pass. Nonpositive $d',\ell,m,n_0$ trigger §1. Local bucket width $d=0$ is allowed. Use empty words and unit products for empty sets.

## 3.4. Scheduling, privacy and storage

**Keys.** Side 1 takes every window and $\ell+1$ candidate positions, all ambient count tables even failing (H) or the $U$ margin, all widths, prefixes and slots. Schedule all possible layouts and descendants including both retention branches where applicable, retained words, slots and optional graphs. Keys include all ancestor indices and slots. Use one first graph per window and candidate, then one graph per entering key. Output choices index children. Assign true tags in order to slots at their actual width, branch and retained word. Use only the selected window, candidate, layouts and assigned descendants for active coefficients. Side 2 uses §3.1's filters and the guessed history thereafter. Every true term has a key. No tags, guesses or activity markers are sent.

**Marginal laws.** At fixed target and parent data the first slope is uniform given $y$ by (3), since its second block fixes $D_0$ and its first then fixes $E$. The inverse transpose on pivot frequencies preserves uniform physical slopes. The raw triple $(r,E,D_0)$ is jointly uniform since $y$ masks the translation. Use independent seeds per window and candidate, with fresh marginal draws on dummies.

At each later key fix the entering history of its possible true term before fresh draws. With $L_C$ the invertible core increment matrix in (5), the increments on the core and E pivots are $L_C v_C$ and $u_i+Y_{i0}H_{i0}v_C$. Thus in $BL^{-1}$ each original E member $j\ne0$ has a unit at its own physical pivot and zero at all other E pivots, with core part
$$
 (R_{ij}+Y_{ij}H_{ij}+Y_{i0}H_{i0})L_C^{-1}.
$$
These parts are independent uniform by the rowwise bijections in $R_{ij}$ given all preceding data and chain tests. Conditional also on those draws and the resulting $G_f$, all other slopes are jointly uniform on the entire pivot by fresh translations and invertibility of $L$. Without E this covers every row.

Use this same law on graph dummies. Its shape depends only on scheduled physical axes. Induction on keys gives a graph list law independent of the target and $U$. Share one set of fresh raw seeds per key among all guesses reaching it, even when they compute different tests. These seeds have product uniform law given entering data. At fixed pattern and public parameters the raw list depends only on its own uniform seeds, equally on true and dummy uses. Both conclusions include order, repetitions and stopping.

**Storage.** Use one physical first transform per window and the original raw array for inverse lookups. Fix layouts and widths without candidates, empirical tables, slots or activity. Map (16) partitions $2^h$ cells by prefix. Every subsequent reindexing partitions each parent after a bijection. In particular at stage 2 from dimension $s=h-\ell+d$ retain $b=\ell-r$ or $\ell-r-d$. In either branch $2^b$ child slices of dimension $s-b$ cost $2^s$ cells. Since a graph in dimension $a$ reads $2^{a-\ell}$ rows, the child reads sum to at most $2^{s-\ell+o(h)}$ with slot factors. Layout histories have bounded cardinality, even for word-dependent offsets, since sizes use bounded grids and the permutation families have bounded size. Thus storage including raw cells is $O(2^h)$ per side. Polynomial table schedules and subexponential slot factors at bounded depth give at most $2^{h-\ell+o(h)}$ graph reads. Public generation takes $2^{3h+o(h)}$ work. Sections 3.5–3.8 bound the raw reads.
