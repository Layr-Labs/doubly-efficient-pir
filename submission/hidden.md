# 3. The hidden split

We construct the split in (8) using §§1–2. Its graph side is side 1 and its raw side is side 2. The first graph supplies a correction for every other contributing pivot. A bucket leaves some pivot bits unfixed but known on the raw side. Their outputs help choose one member of a quartet to retain at the next step. Section 3.5 onward in `rates.md` bounds the raw list. Use §1's public fallback for failed construction and capacity tests. Use a separate copy for each window of §4.1. At $e=w$ put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$, and use primed parameters from §2.1 at $d'$. Put the window first and complement its bits. The target pivot is $A=\mathbf1+\zeta_T$. The raw side alone uses the four-symbol word $U$ from §4.4. Impose simultaneously
$$
 \mathbb E\mathcal D^{(j)}(A,U)\le\widehat D+10^{-10}
 \quad\text{for every cost table }j. \tag{H}
$$
The average samples a uniform window position. The selected window satisfies (H). We also write a word for its sampled letter. Use bands A, B, H with right endpoints $.0625,.0738,.195$, open on the left and closed on the right. A and B are the mixed bands. In every band screen the pivot only by the slab $\mathcal Q$ of §2.1. The slab retains fraction $1-o(1)$, and §4 ensures the target passes and the slices vanish off this screen.

## 3.1. First pivot, bucket and order of the suffix

Use (3) with $l=h'$ tag bits, pivot basis $[Z'\mid R']$, $h-\ell$ suffix rows of $G$, and fresh uniform $D_0$. The projection goes on side 1. The zero-tag fiber contributes only the target. Each other potentially contributing physical pivot $q$ has a unique tag $v=(T_A R')^{-1}T_A(q+A)$, reference $P=q+R'v\supseteq A$, and suffix with known part $X=r+Eq_0+D_0v$ from (3). Flag the zero tests of $Gv$ as uncertain. The actual discrepancy is $y$ restricted to them. Before clipping, use the first bucket width
$$
 k=L_0\left\lfloor\max(0,c_*-\lceil\log B\rceil)/L_0\right\rfloor,\qquad
 L_0=\lceil d'/2^{40}\rceil ,
$$
where $c_*=\ell$ and $B$ is given below. Use $q(a,j)=2^{-a}\binom aj$ for a binomial mass when two arguments are present. We use $2^{aH(j/a)}/(a+1)\le\binom aj\le 2^{aH(j/a)}$ by bounding a modal binomial probability with mean $j$ between $1/(a+1)$ and one. Empty factors equal one.

**First tests.** At symbol $u=0,1,2,3$ use multiplicity $r_u=1,2,1,2$ respectively. In the first $2\ell$ suffix positions put two consecutive sites per pivot position $i$. Give the first site test $W_i=(R'v)_i$. Give the second the same test for $r_{U_i}=2$, otherwise a separate test $\Omega_i$ from $F'v$. Here $F'$ has $f_U=\sum_i(2-r_{U_i})$ rows in position order. Put $\Omega_i=*$ on the repeated sites, and $Z_i=(W_i,\Omega_i)$. A repeated test controls two **distinct** discrepancies. Use $G_o v$ on the remaining $h-3\ell$ sites. This describes $Gv$ in (3). All $h-\ell$ rows of $D_0$ are fresh. The site order is fixed independently of $U$.

For each $U$ take up to $\ell+1$ candidates for $(R',F',G_o)$ with independent fair entries in the trial law. Write $w$ for the number of zeros of $G_o v$, and $Q_o=q(h-3\ell,w)$. Record $w$ and counts of $(A,U,P,Z)$ with the given $U$ margin, $A,q=P+W$ in the slab, $A\le P$, and (H). Here $M(B\mid C)$ is the product over conditioning letters of the multinomial counts of $B$ given $C$. Put
$$
 Q_U=2^{-\ell-f_U}M(Z\mid U),\qquad
 M_Z=M(Z\mid A,U),\qquad M_P=M(P\mid A,U,Z).
$$
Require both bounds below.

* At each profile consisting of the $(U,Z)$ counts and $w$, at most $8N_{\rm prof}2^l Q_U Q_o$ nonzero tags realize it, where $N_{\rm prof}$ counts the polynomially many possible profiles.
* At each slab anchor and table consistent with its $(A,U)$ counts, at most $S(h)\max(1,2^{l-\ell-f_U}M_ZQ_o)$ tags realize the $(A,U,Z)$ counts and $w$.

Apply §2.2 with parameter $h$ to the second indicators, doubling on every column of the independent row stack. Its output has $\ell+f_U+h-3\ell\le h-\ell$ bits and the indicators have density $2^{-\ell-f_U}M_Z Q_o$. Use the general load at zero. Start with all slab anchors uncovered. In each candidate include as additional price
$$
 8\mathbf1_{\operatorname{rank}R'<l}
 +8\operatorname{avg}_{A\text{ uncovered}}\#\{x\ne0:x^\top T_A^0R'=0\}
 +\sum_{\rm profiles}\frac{\#\text{nonzero tags}}{4N_{\rm prof}2^lQ_UQ_o}.
$$
The initial mean is at most $8(2^{l-\ell}+2^{h'_0-l})+1/4<1$ eventually. Use §2.1 for conditional ranks. A tag output is uniform if any pending column participates and fixed otherwise. The price ends at most two, implying the first bound, full column rank, and success of $T_A^0R'$ on at least three quarters of uncovered anchors. Remove successes and repeat, achieving coverage within $\ell+1$ candidates. Complete $T_A$ on successes and choose a complement per candidate as in §2.1. Public preparation can ignore (H). There are at most $2^{\ell+o(h)}$ tables per invocation from the slab anchors, and $4^\ell$ patterns. Trials and arguments each have at most $h-\ell$ bits, giving total work $2^{2h+2\ell+o(h)}$ including the rank and profile sums.

**Full physical bucket.** Form one set of physical words $q\in\mathcal Q$ per pattern, candidate, successful anchor and table. Require the true tag of $q$ to be nonzero and its $P,Z,w$ to satisfy the counts. Every tag counted in the second bound fixes $Z$ and allows at most $M_P$ references. For each, $q=P+W$ is fixed. Thus a bound on set size is
$$
 B=S(h)M_P\max(1,2^{l-\ell-f_U}M_ZQ_o). \tag{17}
$$
Cap $k$ at $\lfloor D_{\max}\ell\rfloor$ with $D_{\max}=.24$ in the mixed bands and $D_{\max}=.5$ in H. There are constantly many possible widths. At dimension $\ell$ apply §2.2 with parameter $2\ell$ once to these sets, extending a single ordered basis by independent columns. Freeze each constraint at its width. For $k>0$ we have $2^kB\le2^\ell$ and for $k=0$ the initial mean is at most one. Keep the first $k$ basis coordinates as the inherited word $g$, writing the others as prefix $b_0$. For a fixed prefix and constraint there are at most $S(2\ell)$ contributing $q$. With $2^{3\ell+o(h)}$ sets over all patterns and anchors, and $2^\ell$ trials and arguments, this takes $2^{5\ell+o(h)}$ work including enumeration.

**Source and reserve.** Call the last $n_0=h-3\ell$ positions of the suffix the pool, with flag fraction $\beta=w/n_0$. Write $d=k$ for the inherited length, $D=d/\ell$. In the mixed bands take the grouped case when $\beta\le.58$, the simple case otherwise. Set
$$
 k_E=\min(\lfloor 7d/2\rfloor,\lfloor .315\ell\rfloor)
$$
in the grouped case and $k_E=0$ in the simple case and H. Each of the $k_E$ early quartets below will supply one stage-2 pivot axis. We therefore need a source of $m=\ell-d-k_E$ more axes.

List both sites for every physical $q_i=0$, in order, among the first $2\ell$ suffix positions. Take a minimum cyclic window of $m$ sites for the entering flags, with the grid of §3.2. If the list is too short, take all of it and fill from the remaining sites among the first $2\ell$ in order. At a slab word at most $2\tau'$ sites need filling. Call the chosen list the source, with flag fraction $\chi$. The unused sites among the first $2\ell$ are the reserve, in physical order.

For fixed sizes and grid index $j$ this gives a permutation $\Pi_{q,d,k_E,j}$ putting source, reserve and pool in that order, defined on the entire cube even off the slab. Before stage 2 reindex the storage coordinates by
$$
 (q,s)\longmapsto(b_0,g,\Pi_{q,d,k_E,j}s).                                  \tag{16}
$$
Here $s$ is an arbitrary suffix. This is a bijection on each fixed prefix. Recover $q$ from $b_0,g$ and undo its own permutation. The offset of a grid start may vary with the word. At fixed public indices the permutation uses neither the pattern $U$ nor the candidate nor any test outcomes. The raw algorithm chooses $j$ from the flags. The graph schedule includes every start and applicable size. Later operations may change $g$. Invert (16) with the **final** $g$ and hence the **final** physical pivot.

**Correspondence.** On the active first graph use the first successful candidate. Skip zero tags and pivots outside the slab when assigning corrections. For each candidate, table, width and prefix assign true corrections in pivot order to $S(2\ell)$ slots. On side 2 guess candidate, table, nonzero tag, whole pivot and slot. Compute its reference, suffix fields and bucket. Require the slab of $q$, the $(U,P,Z)$ counts and $w$. Only the prescribed counts are used for the anchor. At fixed tag the reference is bijective in $q$ before filtering, so the counts leave at most $2^{\ell H(P\mid U,Z)}$ pivot guesses. The loops before filtering take at most $2^{\ell+l+o(h)}$ trials.

Apply (16) to each history's point in (3). Use $g$ as certain bits and apply the same permutation to $X$ and the flags. On a true history this also permutes the actual discrepancy, by linearity. All true histories occur. Later graphs use the full reindexed slices.

## 3.2. Recursion and choice of axes

Write the current point as $X+Y$ with $X$ known on the raw history and $Y$ supported on the flags. At stage $j=2,3$ and optionally 4 use a pivot $P$ of $\ell$ axes and remainder $R$. Locally $P$ denotes axes. With tests $J,G$ and translation matrix $D_0$ as specified below, form
$$
 L=I+\operatorname{diag}(Y_P)J,\qquad B=D_0+\operatorname{diag}(Y_R)G.
$$
In this formula $I$ is the identity. The pivot tests $J$ are strictly triangular in a specified algebra order. Apply (1) on side 1 with slope $BL^{-1}$. At pivot increment $Lv$ the point is
$$
  X+Y+\binom L B v=X+\binom v{D_0v}+Y\mathbf1_{\{\binom JGv=0\}}.              \tag{5}
$$
The tests are coordinatewise. The zero tag gives the entering point, obtained by subtracting every nonzero-tag term from the graph.

A width $r$ retains $\ell-r$ outputs. In a quartet the retained member may differ from the physical pivot member. On the raw side loop over nonzero $v$. Start from the known part $X+(v,D_0v)$ of (5). On retained flagged positions whose tests vanish, add individually guessed discrepancies, using zero elsewhere. On unfixed positions keep exactly the entering flags with zero tests. Guess all child slots. For a true term its actual discrepancies give exactly one correct sequence of guesses, including zero guesses. Graph signs are $(-1)^{j-1}$ starting with the first projection. At the end enumerate all completions of the remaining flags on side 2 with sign $(-1)^j$ on the correct completion and zero on unused occurrences. For padding use one fixed legal address with coefficient zero. Successive substitution proves the identity for every random branch.

After stage 3 with $z$ residual flags stop if $2^z\le2^\ell(3/2)^z$, otherwise use stage 4 at width zero and stop. Section 3.6 bounds stage 4 by $2^{\ell+o(h)}(3/2)^z$ entries. Thus at any $0\le p\le1$ the terminal charge is
$$
 2^{p\ell+\tau z+o(h)},\qquad c=\log(3/2),\quad \tau=1-p(1-c).                \tag{6}
$$

Width and group count grids use nonnegative multiples of $\lceil h/Q_0\rceil$. In $N$ positions use cyclic starts $\lfloor iN/Q_0\rfloor$, $0\le i<Q_0$. A minimum window has at most its proportional flag count plus $h/Q_0$ by averaging, since each position belongs to at most the ceiling of its average number of windows. When required, rotate a window so that the trailing $r$ positions for every $r$ have at least their proportional flag count within the window minus $h/Q_0+1$. Subtract the mean from its indicator, start after a minimum prefix sum, reverse and round the starting index to the preceding grid value. Use empty choices at length zero.

**Sizes and controls.** Denote the inherited axes by $I$. In a mixed band cap the widths of stages 2 and 3 at $\lfloor a_j\ell\rfloor$. Use these constants for the algorithm and rates.
~~~
band  a2    a3     p     beta2  beta3   r2       r4       sigma2   sigma4
 A   .080  .117   1      .277   .0755  .059802  .096938  .219163  .564664
 B   .082  .1203  .971   .272   .073   .058202  .094232  .220576  .571495
~~~
Use $p=0$ in H and all widths after the first equal to zero there. In the grouped case take $k_E$ pool quartets called early groups, and $k_2$ pairs and $k_4$ quartets called late groups, all disjoint. Define
$$
 H_E(y)=.124(1-y)+.1643y+.0004,\qquad
 \sigma_E(y)=.168(1-y)+.459y.
$$
Choose grid counts $k_2,k_4$ maximizing $\beta(r_2k_2+r_4k_4)$ subject to
$$
 k=k_2+k_4\le(1-a_3)\ell,\qquad
 \beta(\sigma_2 k_2+\sigma_4 k_4+\sigma_E(\chi) k_E)\le d .                  \tag{A}
$$
Zero late counts are feasible since $.58\cdot.459\cdot3.5<1$. Use them at $\beta=0$, keeping the early groups. In the simple case and H all group counts are zero.

For the $k_E$ controls take a cyclic window in the source with flag count within $h/Q_0+2$ of $\chi k_E$. Its exact-start average is proportional, successive counts differ by at most one and rounding costs at most $h/Q_0+1$. Use one control per early quartet, in order. A control is K if certain and U if flagged. These status letters refer only to groups. In mixed bands rotate the remaining noncontrols by the trailing rule. They number $\ell-d-2k_E\ge.13\ell>a_2\ell$.

**Group outputs.** Use a common binary matrix $M$ on the $d$ inherited inputs, with blocks of $1,3,2$ rows for late pairs, late quartets and early quartets respectively. Fill the groups in that order from the permuted pool below, leaving ungrouped positions last. For a block $B'$ the symbol on a word $q$ is $B'q_I$, appending the control value $q_t$ as **low** bit on an early group. Write $x$ for the symbol on $X$ before the graph and $z=B'v_I$. Use binary integers, xor and parity dot products. Select the member indexed from zero by the following function of the **output** symbol, in the same order of group kinds.
$$
   s_2=(0,1),\qquad s_4=(0,0,1,2,1,3,2,3),\qquad s_E=(0,1,2,1,3,0,2,3).
$$
The required entering symbols use only $I$ and controls and are known before assigning pool sites.

At stage 2 the physical pivot consists of $I$, the source, and **original member zero** from each early quartet. Order controls before the remaining source. Retain $I$, controls, all noncontrols except the last $r$ at width $r$, and just the selected member of each early quartet. The other three members join the remainder. In mixed stage 3 take the $k$ selected late members and fill by a minimum window of length $\ell-k$ on the ungrouped pool after stage 2. Rotate it by the trailing rule and defer its last $r$ positions at width $r$. The window has at least $a_3\ell$ positions and the pool has room since $1-.0738(3+4(.89+.315))>.0738$. In H take a minimum window of length $\ell$ from all remaining positions for stage 3, feasible since $1-3\cdot.195>.195$. At stage 4 in any band take stage-3 deferrals first with their current flags and fill by a minimum window from the others. Keep fixed orders for retained outputs and complements, using group order, original member order among unused members and complementary cyclic order for windows. Check every integer capacity publicly.

**Symbol counts.** A group pattern records kind, $x$, control status if present and the entering flags on its members. A base type counts patterns jointly with their $z$ symbols. Put $m_c=k_2+3k_4+2k_E$. For each pattern assignment and base type let $\mathcal T$ consist of the corresponding $m_c$-bit symbol words. Require
$$
 \Pr_{v_I}(Mv_I\in\mathcal T)\le
 S(h)\max(2^{-d},|\mathcal T|2^{-m_c})                                      \tag{K}
$$
under uniform input. Apply §2.2 with parameter $h$ to indicators on $m_c$ bits, doubling on all $d$ columns and using the general mean bound at zero. This includes $x$ depending on $M$. There are at most $2^{3k_2+7k_4+8k_E+o(h)}$ tables by the fixed alphabets and polynomially many types. The argument length is below $h$ and the log table count below $2h$. Including trials and arguments the work is $2^{5k_2+13k_4+12k_E+o(h)}\le2^{2h+o(h)}$ since $.0738(13\cdot.89+12\cdot.315)<2$.

**Pool permutations.** For every class specified by kind, $x$ and control status, require the count of each flag word within $h/Q_0$ of the prediction from independent flags of density $\beta$. Include the two singleton counts on the ungrouped pool. Under a uniform permutation the mean of each count differs from prediction by at most six by coupling draws with replacement until a repeat. On exposing images successively, the conditional expectations for two possible next images differ by at most two by exchanging those two images in the completions. Thus the centered increments have conditional exponential moment at $t$ at most $\cosh(2t)\le\exp(2t^2)$ by convexity and the series. Multiplying and optimizing Markov gives two-sided tail $2\exp(-u^2/(8h))$ at deviation $u$. Use $u=h/(2Q_0)$ and sum over the bounded number of tests. Failure is eventually below $\exp(-h/(64Q_0^2))$.

Cover all $\le2^{n_0+4(k+k_E)}\le2^{2h}$ flag and class inputs by $256Q_0^2$ permutations. For each permutation minimize the expected number still missed by choosing images successively. The failure fraction bounds the remaining proportion at every round. Enumerate remaining flag words at their given weight to compute conditional probabilities with polynomially many binomial denominators of polynomial bit length. The work fits $2^{2n_0+4(k+k_E)+o(h)}\le2^{3h+o(h)}$. Check coverage publicly and use the first passing choice.

## 3.3. Tests, width choice and load bounds

For stage 2 in the mixed bands write $v=(v_C,u)$, where the core $v_C=(v_I,Z)$ consists of the inherited and source inputs. In $Z$ put noncontrols in reverse order followed by controls in order. The $k_E$ remaining inputs $u_i$ are the pivot bits of the early quartets. In every other graph after the first use $Z=v$ in reverse pivot order, with no $v_I$, $u$ or groups in the rules below. This includes H with the inherited positions treated as ordinary pivot inputs.

**Chain and early tests.** Use zero tests on $I$ in mixed stage 2. On $Z$ use a single chain $T=J'Z$, with $J'$ strictly lower triangular, subdiagonal all ones and farther entries below the diagonal free. Each row tests its own position. On an early quartet with control $t$, work in standardized member order $\pi_x(0),\ldots,\pi_x(3)$ with $w=T_x^{-1}(z,v_t)$. The invertible linear maps $T_x$ fix the low unit vector $1$ and satisfy
$s_E(x+T_x a)=\pi_x(s_E(a))$. Check the eight inputs for each triple $(T_x(2),T_x(4),\pi_x)$ in order of $x$.
~~~
(2,4,0123) (5,3,1032) (2,5,2103) (4,3,1230)
(5,2,3012) (3,4,0321) (3,5,2301) (4,2,3210)
~~~
Use these four tests, in standardized order.
$$
 \begin{array}{c|cccc}
 K&T_t&1\cdot w&3\cdot w&7\cdot w\\
 U&7\cdot w+T_t&1\cdot w&2\cdot w&4\cdot w
 \end{array}
$$
In K the control itself is certain, leaving its chain test available for the standardized origin. These tests are linear in the core inputs. Write the test back in original member order as $H_{ij}v_C$ for member $j$ of quartet $i$. Use the test for original member zero on its physical pivot axis. Thus $J$ in (5) is strictly triangular in the order $I,Z,u$, or just $Z$ when the other lists are empty.

After choosing the chain put $R_{i0}=0$ and draw independent uniform core rows $R_{ij}$ for original $j=1,2,3$. For these three rows of $D_0$ use the form $u_i+R_{ij}v_C$ and in $G$ use the corresponding test. Equation (5) gives every member, including the physical pivot member, the output
$$
 X_{ij}+u_i+R_{ij}v_C+Y_{ij}\mathbf1_{\{H_{ij}v_C=0\}} .                     \tag{B}
$$
Any one selected output therefore determines $u_i$ once the core inputs and actual discrepancies are fixed.

**Remaining rows.** On the rest of the remainder use zero rows of $G$ on unflagged positions. Use free rows on all $\ell$ inputs on flagged positions outside late groups, and on a flagged origin $s_j(x)$ of a late group. For a flagged nonorigin of a pair use $z$. For a late quartet use dot products with $z$ in increasing nonorigin order, with triples at $x=0,\ldots,7$ given by
$$
 (7,5,1),(1,7,5),(2,5,4),(6,1,4),(4,2,5),(6,7,2),(4,6,1),(2,6,7).
$$
After constructing these tests draw all remaining rows of $D_0$ independently and uniformly on the full tag. Thus with no early groups $D_0$ is just a fresh uniform matrix.

**Widths and profiles.** Before choosing the width, guess discrepancies $\zeta_t$ on surviving U controls and use zero on the other controls. Now $q_I=X_I+v_I$ and $q_t=X_t+v_t+\zeta_t$ determine all selections. Refine the base type by recording also the effective low bit $v_t+\zeta_t$ for early groups. Their standardized effective symbol is $w+\zeta_t$ since $T_x$ fixes 1.

At each trial width use products $Q_p,Q_f$ of binomial masses $q(a,i)$ on sets of $a$ tested positions with $i$ zeros.

* In $Q_p$ separate flagged noncontrol chain positions into retained and deferred. Take two further sets of K controls with flagged standardized origin, according as that origin is selected or unselected. Include a set for each U class given by group pattern, $z$ and effective low bit, at most $8\cdot16\cdot4\cdot2=1024$ classes.
* In $Q_f$ use the free $G$ rows, separately for ungrouped pool, reserve, selected and unselected late members in mixed stage 2, or one set elsewhere.

Other tests enter neither product. Choose the largest grid width within the cap satisfying $2^rQ_p Q_f\le1$. Zero passes. Only the two noncontrol sets can change with width for fixed control guesses. Guess the remaining discrepancies on surviving retained positions, including the selected early members.

At a trial width a full profile records the refined type, all tested counts and the number of discrepancy ones among the controls of each U class. These determine all charges. Indeed in a class of size $a$ with $i$ zeros and $j$ discrepancy ones the (test, discrepancy) outcomes $(0,0),(0,1),(1,0)$ have counts $i-j,j,a-i$. These and the effective symbol determine all prescribed survivals. The core profile omits only the free $G$ counts. The fixed alphabets give polynomially many profiles.

**Mean-count condition.** In each of the two constructions below let $N_\pi$ count the specified tags with all legal retained guess words at a profile $\pi$ before imposing the width choice, and let $m_\pi$ be the mean under the trial of independent fair free entries. Require
$$
                    N_\pi\le 2P_* m_\pi,                                     \tag{F}
$$
where $P_*$ counts positive means over all trial widths. Use as extra price in §2.2 the average of $N_\pi/m_\pi$ over those profiles, zero for an empty family. Initial expectation is at most one so the final price at most two gives (F). Zero means always give zero counts.

**First pass, the chain.** Before drawing the $R_{ij}$ choose $J'$ with (F) for core profiles, counting all core tags including zero and all legal retained guesses. The $u_i$ do not affect the profile or legality. To compute conditional means enumerate the core tag and guesses. They fix the effective symbols, selections and tested sets. A guessed one requires a zero test. On an early member this is either a prescribed check or a restriction on the single control test. For example at zero control guess the standardized origin is selected only at symbols $0,5$, both orthogonal to 7, and all selected nonorigins have test one. A nonzero control guess already requires $T_t=0$. Reject inconsistent requirements. Each chain row before these restrictions is fixed or fair according as no pending entry or some pending entry acts on a one in its input. Use independence at fixed input and shifted binomial counts on the remaining fair rows.

At a fixed entering point and retained output, the inherited tag, control outputs and selections are fixed. Let $D=[1,r]$ in the chain and let $R$ denote the remaining chain indices. At positive width take $Z_D$ as the free inputs. With $\Lambda$ the diagonal matrix of discrepancies on retained chain positions, the retained equations are
$$
 T_D=J'_{DD}Z_D,\qquad Z_R=b+\Lambda T_R,\qquad
 T_R=(I+J'_{RR}\Lambda)^{-1}(J'_{RR}b+J'_{RD}Z_D).
$$
The inverse is unit triangular. There is one completion on the core for every $Z_D$ before testing the counts.

Use §2.2 with parameter $h$ for each positive width, $v_I$, effective controls, retained core mask and chain count vector. Start with the count indicator on random arguments $T_R$ and deterministic arguments $T_{2:r}$, with $T_1=0$ and unused positions unrestricted. Choose columns of $J'$ in descending order. Fix $Z_r$ either way for the analysis, changing $Z_{1:r-1}$ to $T_{2:r}$ by the unit lower triangular submatrix. At step $i<r$, conditional on the new entries within $D$, the entries into $R$ are all fresh because the forced subdiagonal lies within $D$. The fixed invertible multiplier above gives a uniform column to $T_R$. The change of variables adds only a combination of fixed later columns. Indeed the inverse column uses inputs $i$ and later, and its entries use only columns $i$ and later. Double on this effective column with the deterministic unit shift corresponding to $i$. The construction works at every affine offset.

All deterministic shifts occur, so the final mean is at most $2^{r-1}\cdot 2Q_p$, allowing for the forced zero. Include all chain count vectors, without imposing the passing rule. The general-mean bound at the affine offset and zero deterministic argument, summing over $Z_r$, bounds the set $\mathcal B$ of compatible $Z_D$ by
$$
                     |\mathcal B|\le2S(h)\max(1,2^r Q_p).
$$
This holds for every $b$. It includes $r=1$ and also holds directly at $r=0$.

**Second pass, the remaining free rows.** Draw the $R_{ij}$. At fixed retained data the core inputs are affine in $Z_D$. By (B) every $u_i$ is uniquely affine in the same variables once the selected member's actual mask is fixed. This conclusion also holds when the selected member differs from the physical pivot member.

Choose the free rows $G_f$ of the remaining tests by §2.2 with parameter $h$. At positive width take a constraint for each passing pair of count vectors, including the labels of the first pass, $b$ and the selected early masks. On deterministic argument $s\in\mathbb F_2^r$ and random argument $v'$ of length the number of free tests, use the indicator
$$
                   \mathbf1_{\mathcal B}(s)\mathbf1_{\text{required free counts}}(v').
$$
Fix columns on $u,v_I$ first and then $Z$ columns in reverse order. For $i\le r$ the effective column into $G_f v$ from $Z_i$ is the new uniform column translated by already fixed columns on $u,Z_R$. Only the linear parts of their expressions are needed. In particular no other retained-output value is required as a label. Double by this effective column and the deterministic unit shift at $i$. The final mean for every deterministic argument is $|\mathcal B|Q_f\le2S(h)$ by passing. The load at zero deterministic argument and the actual affine offset counts the compatible extensions and is at most $2S(h)^2$. Only one choice of the labels besides the counts applies to the actual retained output and entering data. At width zero all inputs are determined directly. Thus $(h+1)^{8192}S(h)^3$ slots suffice per width and retained output, including the polynomially many tested vectors.

Include (F) on full profiles with nonzero full tag and legal retained guesses, conditional on the fixed chain and $R_{ij}$. At a given tag and guess, check the core profile and legality. The remaining count sets are fixed. Each output of a free row is fixed or fair by its pending entries, so use shifted binomials again. In both passes all means and comparison sums have polynomial bit length, by the polynomial number of profiles and free entries. The second pass is deterministic given the raw history and the indicated draws, before the fresh translations on its rows.

**Work.** For the first pass at mixed stage 2, precompute over core flags, at most $4(k+k_E)$ pool flags and $d+k_E$ entering bits on the inherited axes and controls. Other free positions need only counts. Constraints times deterministic arguments number at most $2^{\ell+k_E+o(h)}$ since retained chain masks and deterministic arguments use at most $m$ bits combined. The joint argument and trial dimensions are at most $h$. Enumerating tags and guesses costs at most $2^{2\ell+o(h)}$ per trial. The work fits $2^{3h+o(h)}$ since
$$
     2+.0738\big(2+4(.89+.315)+.24+2\cdot.315\big)<3.
$$
In the second pass the labels and deterministic arguments use at most $2m+k_E+d+k_E+r=2\ell-d+r\le3\ell$ bits in addition to polynomially many counts. The free row count plus $r$ is at most $h-2\ell+d-3k_E+r\le h$. Each pass therefore fits $2^{2h+3\ell+o(h)}$ including enumeration for (F). The client can perform this second pass separately for each initial raw history, of which there are at most $2^{2\ell+o(h)}$ per split. Even $2^{2h+6\ell+o(h)}$ fits $2^{3h+o(h)}$ here. The lemma guarantees success at every draw, so the public fallback checks only the sufficient size conditions.

Outside mixed stage 2 take $v_C=v$, $m=\ell$, and omit all inherited, control and quartet labels in these two passes. There are no intervening draws and the choices can be prepared once per pivot flag word and remainder flag count. The retained mask, $b$ and deterministic arguments together take at most $2\ell$ bits. Free row count plus $r$ is at most $h$. Both passes therefore fit $2^{2h+3\ell+o(h)}\le2^{3h+o(h)}$ even in H.

## 3.4. Scheduling, privacy and storage

On side 1 include every window and $\ell+1$ candidate positions in every band. Include all ambient count tables even if they fail (H) or the $U$ margin, all widths, fixed prefixes and slots. At later stages include all layout choices (branches, sizes, windows, permutations and rotations), widths, retained outputs and slots, also for the optional stage. Include all ancestor indices and slots in each key. At an active parent assign actual tags to slots in tag order at their widths and retained outputs. Only the selected window, candidate and layouts and their assigned descendants have active coefficients. Dummies have zero coefficients. The raw side takes the tests of §3.1 and makes its own later choices from the guessed history. Each true term has the corresponding scheduled key. No tags, guesses or activity markers are sent.

First slopes are uniform given $y$ by (3), since the second block determines $D_0$ and the first then determines $E$. The inverse transpose pivot basis change on Walsh frequencies preserves uniform physical slopes. On side 2 the first seeds $(r,E,D_0)$ are jointly uniform since $y$ masks the translation. Use independent seeds per window and candidate, with independent marginal draws for dummies.

At every later key use fresh independent raw draws shared by all raw guesses reaching that key. For a graph with early groups write $L_C$ for the invertible core increment map. In the normalized slope $BL^{-1}$ the row for original member $j\ne0$ in group $i$ has a unit entry at the column of its physical base, zeros at all other base columns, and core part
$$
               (R_{ij}+Y_{ij}H_{ij}+Y_{i0}H_{i0})L_C^{-1}.
$$
Indeed the two increments in (B) have the same coefficient on $u_i$. These core parts are independent uniform rows conditional on the earlier data, since the tests and masks in this formula are fixed before the $R_{ij}$ draws. All remaining physical rows are independent uniform on the entire pivot given those draws by the fresh uniform translations and invertibility of $L$. This also applies to every row when there are no early groups. Draw this same fixed slope law on graph dummies. The shapes use only the public layout, including the original base member regardless of $x$. Thus the ordered graph addresses have a common joint law even across different $U$. The raw list is determined entirely by its pattern, public choices, initial raw seeds and the later independent draws. This proves both marginals, including repetitions and stopping. Only the client uses true discrepancies for coefficients.

For storage fix a history of public layouts and widths, excluding candidates, slots, empirical tables and activity. The first graph uses one physical transform per window. The bijection (16) partitions $2^h$ cells by prefix. The starts are grid indices, so their number is bounded even when their offsets vary with $q$. Each further layout partitions every slice. In mixed stage 2 fix the inherited and control outputs first. They determine every retained early member and every late selection, so the remaining retained outputs give disjoint child slices even when axes vary. All bases, symbol matrices and axis selections for storage are common at their public indices. Masks and flags require no stored copies. A slice on $a$ bits uses one Walsh transform and $2^{a-\ell}$ graph reads per visit. The bounded number of layout histories gives $O(2^h)$ cells per side including raw storage. Polynomial empirical schedules and subexponential slot factors at bounded depth give side 1 at most $2^{h-\ell+o(h)}$ reads. All public generation fits $2^{3h+o(h)}$ as above.
