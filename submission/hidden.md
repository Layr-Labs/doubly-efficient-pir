# 3. The hidden split

For (8) use graphs on side 1, raw reads on side 2. At each positive $e=w$ set $d'=\lfloor eh/2\rfloor$, $\ell=2d'$ and use primed parameters from §2.1 at $d'$. Give each §4.1 window $T$ a layout with its bits first and complemented. Section 4 supplies support in $\mathcal Q=\{q:\big||q|-d'\big|\le\tau'\}$, target $A=\mathbf1+\zeta_T\in\mathcal Q$ and a selected window satisfying
$$
 \mathbb E\mathcal D^{(j)}(A,U)\le\widehat D+10^{-10}
 \qquad (0\le j<5). \tag{H}
$$
Here $U$ is §4.4's four-symbol word on this window, available only on the raw side. Expectations use a uniform position. In band A, $0<e\le.067$, use four stages with full stage 4 ($p=1$). In band M, $.067<e\le.073$, use four stages with a balanced partial stage-4 window of width $\ell_4=\lfloor.9\ell\rfloor$ ($p=.9$). In H, $.073<e\le.195$, use three stages ($p=0$). Use §1's public checks and fallback throughout.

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
Take $D_{\max}=.184$ in A and $.5$ in H. Use width
$$
 d=\min\left(\lfloor D_{\max}\ell\rfloor,
 L_0\left\lfloor\max(0,\ell-\lceil\log B\rceil)/L_0\right\rfloor\right),
 \qquad L_0=\lceil d'/2^{40}\rceil.
$$
There are boundedly many widths. Apply (2) with parameter $2\ell$ across all sets since $2^d B\le2^\ell$ at positive width. One ordered basis works for all $2^{3\ell+o(h)}$ sets, in $2^{5\ell+o(h)}$ work including enumeration. Keep the first $d$ basis coordinates as inherited word $g$, the rest as prefix $b_0$. Each prefix leaves at most $S(2\ell)$ pivots per set.

Use the first successful candidate on the selected window and assign true corrections per table and prefix to these slots in pivot order. On every window the raw side loops over its pattern's candidates, tables, nonzero tags, pivots and slots. Compute the reference, tests and bucket, checking the slab of $q$, the $(U,P,Z)$ counts and $w$. For anchor tests use only table counts. This includes all true terms. Before filtering there are at most $2^{\ell+l+o(h)}$ trials. For fixed table and tag, $q\mapsto P$ is bijective before filtering, leaving at most $M(P\mid U,Z)\le2^{\ell H(P\mid U,Z)}$ guesses.

**Window rule.** On $N$ sites use cyclic starts $\lfloor iN/Q_0\rfloor$, $0\le i<Q_0$, with empty choices at zero length. A minimum window of length $b$ has at most its proportional flag count plus $h/Q_0$ by averaging since each site belongs to at most $\lceil bQ_0/N\rceil$ starts. A balanced window comes within $h/Q_0+2$ of proportional by taking an exact start (adjacent counts differ by at most one) and rounding. To make every trailing segment have at least its proportional count within a window minus $h/Q_0+1$, subtract the window mean from the indicators, start after a minimum prefix sum, reverse the resulting order and round the start on that window's grid.

Put $D=d/\ell$. Use $k=\lfloor2.58d\rfloor$ quartets in A and zero in H. Set $m=\ell-d-k$, $m_1=\min(m,d')$ and $m_2=m-m_1$ (recalling $d'=\ell/2$). Separately for $s\in\{1,2\}$, list the $s$th site of each $q_i=0$ in pivot order followed by the $s$th site of each $q_i=1$ in pivot order; call the first $d'$ sites of this list group $s$ and the remaining $d'$ sites reserve $s$. Within group $s$ take a minimum window of length $m_s$ and apply the trailing rule to form $S_s$, keeping the remaining $d'-m_s$ sites of group $s$ in complementary cyclic order as spare $s$. Form the source of length $m$ as $S_1$ followed by $S_2$, the spare of length $d+k$ as spare 1 followed by spare 2, and the reserve of length $\ell$ as reserve 1 followed by reserve 2. With $j$ indexing the four starts (minimum and trailing on each group, empty at zero length), permutation $\Pi$ into source, spare, reserve and pool gives a bijection
$$
                   (q,s)\mapsto(b_0,g,\Pi_{q,d,j}s) .                    \tag{16}
$$
This uses only $q$ and the public layout indices even off the slab. Invert by recovering $q$ from the prefix and inherited bits at the address being read. On the raw history $g$ is certain and the known suffix part and flags are permuted identically.

## 3.2. Later projections

Enter with $X+Y$, known part $X$ and flags supporting $Y$. In each later stage use $\ell$ pivot axes $P$ and remaining axes $R$. With the linear tests $J,G$ and translations $D_0$ below, put
$$
 L=I+\operatorname{diag}(Y_P)J,\qquad B=D_0+\operatorname{diag}(Y_R)G .
$$
Since $J$ is strictly triangular in the given order, apply (1) with slope $BL^{-1}$. At increment $Lv$ from the target this gives
$$
 X+Y+\binom L B v=X+\binom v{D_0v}+Y\mathbf1_{\{\binom JGv=0\}}.              \tag{5}
$$
Subtract the nonzero-tag terms from the graph. Each uses the known part displayed and keeps only flags tested zero. Guess every surviving discrepancy on outputs being fixed, including a zero choice, using zero off those flags. Carry all unfixed outputs with updated flags and guess child slots. Each true tag has a unique correct guess. The graph at stage $j$ has sign $(-1)^{j-1}$. After the last projection list all completions on side 2 with sign $(-1)^j$ on the correct one, zero coefficients on every unused term. This proves the identity by substitution once the slots suffice.

In A take
$$
             a_2=.1,\quad a_3=.145,\quad \beta_2=.195,\quad\beta_3=.075 .
$$
At stages $j=2,3$ defer $r$ output axes, a multiple of $\lceil h/Q_0\rceil$ at most $a_j\ell$. The choice is in §3.3. In H and at stage 4 set $r=0$. With $z$ flags after stage 3, H lists $2^z$ completions while stage 4 in A costs at most $2^{\ell+o(h)}(3/2)^z$ raw entries by §3.6. In M, apply the §3.1 balanced window rule to choose $\ell_4=\lfloor.9\ell\rfloor$ axes for stage 4, leaving the remaining $\ell-\ell_4$ axes untested ($2^{z_{\rm out}}$ completions and zero stage-4 tag bits). By balance, the window contains $z_{\rm in}\ge.9z-h/Q_0-2$ surviving flags, so the terminal cost is at most $2^{\ell_4+o(h)}(3/2)^{z_{\rm in}}2^{z_{\rm out}}=2^{\ell_4+z+o(h)}(3/4)^{z_{\rm in}}$. Since $(3/4)^{z_{\rm in}}$ decreases in $z_{\rm in}$, this satisfies
$$
          2^{p\ell+\tau z+o(h)},\qquad c=\log(3/2),\qquad \tau=1-p(1-c),       \tag{6}
$$
with $p=1$ in A, $p=.9$ in M, and $p=0$ in H.

**Quartets at stage 2.** Take the $d$ inherited bits $I$ with $X_I=g$, the $m$ source axes and one physical pivot per quartet. Write $v=(v_I,Z,u)$ in that order, reversing the source for $Z$. For each quartet $i$ set $x_i=M_i X_I,\ z_i=M_i v_I$, using three-row blocks of a public $3k$ by $d$ matrix $M$. Interpret symbols as binary integers with xor and parity dot products. At an output with inherited word $I'=X_I+v_I$ select member $s(x_i+z_i)$, numbered from zero, where
$$
                        s=(0,0,1,2,1,3,2,3).
$$
Call $s(x_i)$ the origin. Take a balanced window of $4k$ pool sites, in consecutive groups of four, using one common cyclic shift within every group. Take the first of the four shifts minimizing the number of flagged origins. This is at most a quarter of all flags in the window by averaging. Unused pool sites stay in complementary cyclic order.

A type records counts of $(x_i,\text{four flags},z_i)$. For each assignment of symbols and flag words and each type let $\mathcal T$ be all compatible words $(z_i)$. Require for uniform $v_I$
$$
          \Pr[Mv_I\in\mathcal T]\le S(h)\max(2^{-d},|\mathcal T|2^{-3k}).       \tag{K}
$$
Use §2.2 with parameter $h$ on all $2^{7k+o(h)}$ indicators, doubling on the $d$ columns and evaluating at zero. This covers $x_i$ depending on $M$ and costs $2^{13k+o(h)}$ since trials and arguments have $3k$ bits each. In A and M, $k\le.47472\ell$ and $13k\le.44680647h$.

**Tests.** Test $I$ by zero, source positions by $T=J'Z$ with $J'$ strictly lower triangular, subdiagonal ones and free entries farther below. Among quartet $i$ use the three forms below on $z_i$ for its nonorigins in increasing member order, for $x_i=0,\ldots,7$.
$$
       (7,5,1),(1,7,5),(2,5,4),(6,1,4),(4,2,5),(6,7,2),(4,6,1),(2,6,7).
$$
For each flagged origin test the origin of quartet $i$ by $h_i^\top(v_I,Z)$, where the rows of $H_o$ on $(v_I,Z)$ are constructed in §3.3 before drawing $R_{ij}$; use zero on unflagged origins. Thus each test $H_{ij}$ acts on $v_{<i}=(v_I,Z,u_1,\ldots,u_{i-1})$. Use physical member zero as the quartet pivot. Set $R_{i0}=0$ and draw independent uniform rows $R_{ij}$ on these preceding coordinates for members $j\ne0$. All quartet outputs in (5) are
$$
        X_{ij}+u_i+R_{ij}v_{<i}+Y_{ij}\mathbf1_{\{H_{ij}v_{<i}=0\}}.            \tag{B}
$$
This specifies the pivot test and the three remainder tests and translations. At stages 3 and 4 use just the chain, with $m=\ell,d=k=0$ and $Z$ in reverse pivot order. In all stages after the first take free test rows $G_f$ on the full tag for all remaining flagged remainder sites, zero tests on the other such sites. Construct $G_f$ after (B), then draw the remaining translation rows independently uniformly on the full tag.

**Slices.** At stage 2 fix $I'$, every selected member and the source except its last $r$ positions. The selector uses only $I'$ and the layout, so first permute each quartet at fixed $I'$ to put its selection into a fixed slot and leave the rest in member order. This is a bijection on the entire slice. Its inverse and (16) always use the final inherited bits. Write $r^{(j)}$ for the width actually deferred in stage $j$.

At stage 3 use as pivots, in order, the $r^{(2)}$ deferred source sites, the $d+k$ spare sites, and a minimum window of $m-r^{(2)}$ sites of the unused pool by its current flags. Apply the trailing rule to this window. There are exactly $\ell$ pivots. Fix all their outputs except the last $r^{(3)}$, which lie within this window. At stage 4 take the first $\ell$ remaining axes. Keep the current order on complements unless otherwise specified. In A and M, $m\ge.34128\ell$ and $m-r^{(2)}\ge.24128\ell>.145\ell$, with $4\ell+4k\le.42707892h$. In H, $m\ge.5\ell$ and $4\ell\le.78h$. Hence $h-3\ell-4k\ge\ell$ throughout. Each stage after the first fixes $\ell-r$ outputs.

## 3.3. Widths, loads and counts

Test each trial width by $2^r Q_pQ_f\le1$ and take the largest passing one. Zero passes. The two products use the masses $q(a,i)$ of §3.1 for $i$ zeros on sets of $a$ tests. In $Q_p$ use flagged chain positions (separating deferred and retained) and, at stage 2 in A, flagged quartet origins (separating those selected and unselected at $v_I$). In $Q_f$ use free rows, separating spare sites, reserve and unused pool at stage 2. Record these counts, the number $n_{\rm sel}$ of selected flagged origins (at stage 2 in A), the numbers of surviving selected and other quartet flags, and the indicator $\mathbf1_{(v_I,Z)=(0,0)}$ as a profile.

**Load calculation.** Start a §2.2 table $f(s,x)$ with $t$ deterministic bits $s$ and random argument $x$. Double by columns $(D_i,C_i)$ in descending order $i=t,\ldots,1$ with $D$ unit lower triangular and $C_i$ uniform in the trial given the past and $D_i$. The lemma gives
$$
         \sum_v f(Dv,x_0+Cv)\le S(h)\max(1,\sum_s\mathbb E_x f(s,x))
$$
at all offsets. Indeed the current load is invariant under earlier shifts by pairing subsets. Subtract a combination of them to make $D_i$ the $i$th unit vector. This leaves the load unchanged and preserves uniformity given $D_i$. All deterministic arguments occur once at completion, giving the displayed mean.

First choose $J'$ by this rule. Fix the entering point, a positive trial width $r$, the retained output and $v_I$ given by $I'$. Writing $D=[1,r]$ and $R$ for the other chain indices, the retained equations give
$$
 T_D=J'_{DD} Z_D,\qquad Z_R=b+\Lambda T_R,\qquad
 T_R=A(J'_{RR}b+J'_{RD}Z_D),\quad A=(I+J'_{RR}\Lambda)^{-1},
$$
with $\Lambda$ the diagonal of the retained discrepancies and $b$ their output plus entering point. The inverse exists by triangularity. Fix $Z_r$ either way. For every chain flag word, retained mask, trial width and chain count vector use the count indicator on deterministic $T_{2:r}$ and random $T_R$, taking $T_1=0$. Choosing chain columns in descending order, at $i<r$ the shifts are $(J'_{2:r,i},A J'_{R,i})$. The subdiagonal lies inside $D$, giving the required triangular first part, and $A$ is fixed before the fresh second part. The sum of means is at most $2^{r-1}\cdot2Q_{\rm chain}$ by conditioning on $T_1=0$. Arbitrary offsets include every $b$. Thus the set $\mathcal B_0$ of possible $Z_D$ at the chain counts has size at most $2S(h)\max(1,2^r Q_{\rm chain})$.

At stage 2 in A and M, next choose the matrix $H_o$ on $(v_I,Z)$ for the flagged origins before drawing $R_{ij}$. Fix the entering history (hence $M,J'$ and the origin flags), $v_I$, retained chain mask, $b$, trial width $r$ and chain-plus-origin counts. Once $v_I$ is fixed, the selected and unselected flagged origin sets are fixed, and $Z_R=b+\Lambda A(J'_{RR}b+J'_{RD}Z_D)$ is affine in $Z_D$ with linear part $\Lambda A J'_{RD}$ independent of $b$. Include the §2.2 table
$$
 f_o(s,x)=\mathbf1_{\mathcal B_0}(s)\,\mathbf1_{\rm origin\ counts}(x)
$$
with deterministic argument $Z_D$ and random argument $x=H_o(v_I,Z)$ restricted to flagged origins, using $v_I$, retained chain mask, $b$, $r$ and the counts as labels. Choose the columns of $H_o$ on $v_I$ first, then on $Z$ in descending order $i=m,\ldots,1$, leaving each trial-$r$ table unchanged until $i\le r$. At $i\le r$ the effective origin column is the fresh direct column translated by fixed combinations of those on $Z_R$, and the deterministic shift is the $i$th unit vector. With $Q_p=Q_{\rm chain}Q_{\rm orig}$ and $Q_{\rm orig}\le1$, the sum of means is $|\mathcal B_0|Q_{\rm orig}\le2S(h)\max(1,2^r Q_p)$. Thus the surviving subset $\mathcal B_1\subseteq\mathcal B_0$ has size at most $2S(h)^2\max(1,2^r Q_p)$. In H, at later stages, or when $k=0$ or no origins are flagged, $H_o$ is empty and $\mathcal B_1=\mathcal B_0$.

Also include one raw-count price in choosing $H_o$. For each trial width $r$ and step-1 profile $\pi_1=(r,n_{\rm sel},n_{\rm nonorig},c_{\rm def},c_{\rm ret},c_{\rm sel},c_{\rm unsel})$—recording $r$, the number $n_{\rm sel}$ of selected flagged origins, the number $n_{\rm nonorig}$ of surviving flagged nonorigins, and the four $Q_p$ zero counts—let $N_{\pi_1}$ count pairs $(v_I,Z)\ne(0,0)$ realizing $\pi_1$, with mean $m_{\pi_1}$ under independent fair entries of $H_o$. For each of the $P_{*,1}\le(h+1)^7$ positive means include $N_{\pi_1}/(P_{*,1}m_{\pi_1})$ in the price sum, omitting an empty sum. Its initial mean is at most one, giving
$$
                    N_{\pi_1}\le 2P_{*,1}m_{\pi_1} .                     \tag{F1}
$$
Zero means force zero counts. Enumerate all $2^{d+m}-1<2^\ell$ nonzero pairs $(v_I,Z)$ to compute conditional means: at each fixed pair, $(n_{\rm sel},n_{\rm nonorig},c_{\rm def},c_{\rm ret})$ are fixed by $M,J'$ and each flagged origin row gives either a fixed bit or an independent fair bit, so two shifted binomials give the conditional distribution of $(c_{\rm sel},c_{\rm unsel})$.

After (B), each selected equation in order determines $u_i$ affinely in $Z_D$, since its earlier inputs are already affine (and on any selected flagged origin $\mathbf1_{\{h_i^\top(v_I,Z)=0\}}=1+h_i^\top(v_I,Z)$ over $\mathbb F_2$). Its linear part uses the selected mask and preceding linear parts, independently of the output value. For every passing count vector include the table
$$
 f(s,x)=\mathbf1_{\mathcal B_1}(s)\,\mathbf1_{\rm free\ counts}(x)
$$
with deterministic argument $Z_D$. Include $v_I$, retained chain mask, $b$ and all selected masks as labels. Choose the columns of $G_f$ on $u,v_I$ first, then on $Z$ in descending order. At $i\le r$ the effective free column is the fresh direct column translated by fixed combinations of those on $u,Z_R$, and the deterministic shift is the $i$th unit vector. The sum of means is $|\mathcal B_1|Q_f\le2S(h)^2$ by passing. The offset includes the constants from the selected equations. This leaves at most $2S(h)^3$ tags per retained word and counts. At width zero the triangular equations give uniqueness directly. All non-count labels above are fixed at the true point and retained word, so $(h+1)^{16}S(h)^4$ slots per retained word and width suffice.

**Raw count.** In choosing $G_f$ include one extra price as in §2.2. For each trial width and profile count nonzero tags before testing which width is taken. Call the count $N_\pi$ and its mean $m_\pi$ with independent fair free rows. For each of the $P_*$ positive means include $N_\pi/(P_*m_\pi)$ in the sum, omitting an empty sum. Its initial mean is at most one. Hence
$$
                    N_\pi\le 2P_*m_\pi .                                  \tag{F}
$$
Zero means force zero counts. Enumerate nonzero tags to compute conditional means. At a fixed tag each free row gives either a fixed bit or an independent fair one according to its pending entries. Shifted binomials give all count probabilities. There are polynomially many profiles with polynomial-bit rational arithmetic.

**Generation.** The first search for $J'$ has at most $2^{2m+o(h)}$ labels with deterministic arguments and $m$ bits per trial or argument, so fits $2^{4\ell+o(h)}$. The origin search for $H_o$ has label and deterministic bits totaling at most $d+2(m-r)+r\le2\ell$, joint arguments of length at most $k+r\le\ell<h$, at most $d+m<h$ column steps, and at most $2^{2\ell}(h+1)^5\le2^{2h}(h+1)^8$ pairs (table, $z$); including (F1) it fits $2^{2\ell+2k+o(h)}\ll2^{2h+2\ell+o(h)}$ per entering history. For the free-row search the label and deterministic bits total at most $d+2(m-r)+k+r\le2\ell$ with at most $(h+1)^8$ passing count vectors, giving at most $2^{2\ell}(h+1)^8\le2^{2h}(h+1)^8$ pairs (table, $z$). Joint arguments fit in $h$ since the number of free rows plus $r$ is at most the current dimension. Even including (F) the search fits $2^{2h+2\ell+o(h)}$ per entering history. At stage 2 at most $2^{2\ell+o(h)}$ initial guesses and slots occur per split since $l/\ell\to1/2$. Later the tests can be prepared per pivot flag word and remainder flag count using flagged order, without quartets. Thus the total fits $2^{2h+4\ell+o(h)}<2^{3h}$ eventually. Check the dimension and table bounds publicly. The lemma guarantees them at all draws. Empty sets and zero inherited length are allowed.

## 3.4. Scheduling and storage

Side 1 takes all windows and all $\ell+1$ candidate indices, padding missing indices with dummies even if a pattern's search finishes early. Include every ambient table even failing (H) or the pattern margin, all widths, prefixes and slots. At later keys include all possible layouts, widths, retained words and slots with all ancestor indices. A layout records sizes, cyclic starts, rotations and the common shift. Assign true tags in order to slots at their actual width and retained word. The corresponding raw histories on side 2 use §3.1's filters and the rules above. Only coefficients indicate real terms.

In (3) the first slope is uniform given $y$ by the bijection on $E,D_0$, also after the pivot basis change. The other triple $(r,E,D_0)$ is jointly uniform since $y$ masks the translation. Use independent seeds per candidate and window and the same marginal laws on dummies. At each later key fix its possible true entering history before fresh draws. Write $L_{<i}$ for the invertible preceding pivot increment map. In the physical slope of (5), a nonpivot member $j$ of quartet $i$ has unit coefficient at its own pivot, zeros at later pivots, and preceding row
$$
             (R_{ij}+Y_{ij}H_{ij}+Y_{i0}H_{i0})L_{<i}^{-1}.
$$
These preceding parts are independent uniform since all pivot and quartet tests (including $H_o$) are fixed before drawing the $R_{ij}$. Given them and the subsequent tests all other slope rows are independent uniform on the full pivot by the fresh translations. Use this same layout-dependent law on dummies. On the raw side share fresh translation seeds at each key across guesses, which may construct different tests. Inductively the graph law is independent of the target and pattern. The raw list depends only on its pattern, public parameters and own uniform seeds. This includes lengths and repetitions.

Use the physical first transform for every candidate and the raw array for inverse lookups. At fixed layout and widths (16) partitions the array by prefix. Thereafter each parent slice of dimension $s$ splits after a bijection into all slices at fixed retained output. Their total size is $2^s$ and their graph reads total $2^{s-\ell}$ per visit by (1). Sizes and layout grids have bounded cardinality since $k$ is determined by size and first width. All empirical schedules and slot factors at depth at most four cost $2^{o(h)}$ in reads, sharing dictionaries. Thus storage is $O(2^h)$ cells per split and side, with $2^{h-\ell+o(h)}$ graph reads. The next sections bound the raw reads.
