# 3. The hidden split

For (8) use graphs on side 1, raw reads on side 2. At each positive $e=w$ set $d'=\lfloor eh/2\rfloor$, $\ell=2d'$ and use primed parameters from §2.1 at $d'$. Give each §4.1 window $T$ a layout with its bits first and complemented. Section 4 supplies support in $\mathcal Q=\{q:\big||q|-d'\big|\le\tau'\}$, target $A=\mathbf1+\zeta_T\in\mathcal Q$ and a selected window satisfying
$$
 \mathbb E\mathcal D^{(j)}(A,U)\le\widehat D+10^{-10}
 \qquad (0\le j<3). \tag{H}
$$
Here $U$ is §4.4's four-symbol word on this window, available only on the raw side. Expectations use a uniform position. Band A uses four stages for $0<e\le.0745$ and H uses three for $.0745<e\le.195$. Use §1's public checks and fallback throughout.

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
Take $D_{\max}=.24$ in A and $.5$ in H. Use width
$$
 d=\min\left(\lfloor D_{\max}\ell\rfloor,
 L_0\left\lfloor\max(0,\ell-\lceil\log B\rceil)/L_0\right\rfloor\right),
 \qquad L_0=\lceil d'/2^{40}\rceil.
$$
There are boundedly many widths. Apply (2) with parameter $2\ell$ across all sets since $2^d B\le2^\ell$ at positive width. One ordered basis works for all $2^{3\ell+o(h)}$ sets, in $2^{5\ell+o(h)}$ work including enumeration. Keep the first $d$ basis coordinates as inherited word $g$, the rest as prefix $b_0$. Each prefix leaves at most $S(2\ell)$ pivots per set.

Use the first successful candidate on the selected window and assign true corrections per table and prefix to these slots in pivot order. On every window the raw side loops over its pattern's candidates, tables, nonzero tags, pivots and slots. Compute the reference, tests and bucket, checking the slab of $q$, the $(U,P,Z)$ counts and $w$. For anchor tests use only table counts. This includes all true terms. Before filtering there are at most $2^{\ell+l+o(h)}$ trials. For fixed table and tag, $q\mapsto P$ is bijective before filtering, leaving at most $M(P\mid U,Z)\le2^{\ell H(P\mid U,Z)}$ guesses.

**Ordering rule.** On any list of $n$ sites rotate to a cyclic start $\lfloor in/Q_0\rfloor$, $0\le i<Q_0$, so every prefix has at most its proportional flag count plus $h/Q_0+1$. Indeed subtract the mean from the indicators and start after a maximum prefix sum, then round the start down on this grid. Take the empty choice at zero length.

**Sizes.** Use $D=d/\ell$. In A set
$$
 k=\left\lfloor\min(5.25d,(.92\ell-d)/2)\right\rfloor,\qquad
 j=\left\lfloor\min(.875\ell,8.55625d-1.3k)\right\rfloor .                 \tag{4}
$$
In H set $k=j=0$. Here $k$ counts early quartets and $j$ late pairs. We have $k\le.42\ell$, $j\ge0$ and the pool has at least $4k+2j+\ell$ sites since $(4+4\cdot.42+2\cdot.875).0745<1$ and $4\cdot.195<1$.

For $s=1,2$ separately list the $s$th sites with $q_i=0$ then those with $q_i=1$, each in index order. Apply the ordering rule to the first $d'$ sites on each list. Concatenate those two rotated halves. Take the first $m=\ell-d-k$ positions as source, its first $k$ as controls, and all unused sites before the pool as reserve in physical order. In A, $m-k\ge.08\ell$. For fixed sizes and rotation indices $a$ this permutation $\Pi$ into source, reserve, pool gives a bijection
$$
                (q,s)\longmapsto (b_0,g,\Pi_{q,d,a}s) .                 \tag{16}
$$
It is defined even off the slab. Recover $q$ from the prefix and inherited bits at the address being read, then undo the permutation. On the raw history $X$ and flags are permuted together and $g$ is certain.

## 3.2. Later projections

Enter with $X+Y$, raw history knowing $X$ and flags supporting $Y$. In each stage use $\ell$ pivot axes $P$ and remaining axes $R$. With tests $J,G$ and translations $D_0$ below put $L=I+\operatorname{diag}(Y_P)J$, $B=D_0+\operatorname{diag}(Y_R)G$. The matrix $J$ is strictly lower triangular, so apply (1) with slope $BL^{-1}$. Increment $Lv$ gives
$$
 X+Y+\binom L B v=X+\binom v{D_0v}+Y\mathbf1_{\{\binom JGv=0\}}.            \tag{5}
$$
Subtract all nonzero tags to recover the entering point. Carry the displayed known part and keep only flags tested zero. Guess discrepancies on surviving flags of retained outputs, allowing zero, using zero off those flags. Fix these outputs, leaving the other sites and updated flags for the next stage. Guess all child slots. Each true term has one matching guess sequence. Use sign $(-1)^{b-1}$ at graph $b$, and after the last graph enumerate all completions of remaining flags on side 2 with sign $(-1)^b$ on the correct one. All unused coefficients vanish. This proves the identity by substitution once the slots suffice.

In A at stages $b=2,3$ defer $r$ outputs, a multiple of $\lceil h/Q_0\rceil$ up to $a_b\ell$ as in §3.3. Use
$$
               a_2=.08,\quad a_3=.125,\quad \beta_2=.18,\quad\beta_3=.075 .
$$
Otherwise $r=0$. With $z$ surviving flags after stage 3 the terminal cost including stage 4 in A is at most
$$
         2^{p\ell+\tau z+o(h)},\quad c=\log(3/2),\quad \tau=1-p(1-c),         \tag{6}
$$
where $p=1$ in A by §3.6, $p=0$ in H by direct enumeration.

**Stage 2 selectors.** Use inherited axes $I$ with $X_I=g$, source and physical member zero of every quartet as pivots. Take one binary matrix $M$ per size choice, with a block $B'$ per group, one row per pair then two per quartet. At a word $w$ the symbol is $B'w_I$, appending $w_t$ as low bit for a quartet with control $t$ in corresponding order. Use binary integers with xor and parity dot products. Write $x$ for this symbol on $X$, $z=B'v_I$. Select the member indexed from zero at the **output** symbol by
$$
              s_2=(0,1),\qquad s_E=(0,1,2,1,3,0,2,3).
$$
A quartet has status K if its control is certain and U if flagged (distinct from the predictor $U$). A pattern gives kind, $x$, status when present, and entering member flags. A type counts patterns jointly with $z$. For each pattern assignment and type let $\mathcal T$ consist of all compatible displacement words $(z)$ of length $m_c=j+2k$. For uniform $v_I$ require
$$
 \Pr(Mv_I\in\mathcal T)\le S(h)\max(2^{-d},|\mathcal T|2^{-m_c}).           \tag{K}
$$
Use §2.2 with parameter $h$ on all $2^{3j+8k+o(h)}$ indicators, doubling on the $d$ columns at zero and dividing by $2^d$. This covers even $x$ depending on $M$. Trials and arguments each take $m_c$ bits, giving work $2^{5j+12k+o(h)}\le 2^{h+o(h)}$.

**Filling the groups.** Put $\beta=w/n_0$. Permute the pool into pairs then quartets then singletons. In each class (kind, $x$, status if present) require every member flag word count within $h/Q_0$ of its prediction under independent flags of density $\beta$, including the singleton counts. Classes are known before filling.

For a uniform permutation each mean differs from prediction by at most six, by coupling with replacement until a repeat, probability at most $6/n_0$ per group. Reveal images successively. Swapping two possible next images in completions changes a count by at most two, so its centered conditional increments lie in $[-2,2]$. By convexity their conditional exponential moments at $t$ are bounded by $\cosh(2t)\le\exp(2t^2)$ by the series. Multiplying and optimizing Markov gives two-sided tail $2\exp(-u^2/(8h))$. At $u=h/(2Q_0)$ sum over the boundedly many counts. Failure is eventually below $\exp(-h/(64Q_0^2))$.

Cover all $\le2^{n_0+4(k+j)}\le2^{2h}$ flag and class inputs by $256Q_0^2$ permutations. For each, choose images successively minimizing the conditional expected number still missed. The uncovered count falls by a factor at most $\exp(-h/(64Q_0^2))$ per round, leaving fewer than one. Enumerate remaining flag words of the required weight for conditional probabilities, with denominators dividing the remaining factorial. Work fits $2^{2n_0+4(k+j)+o(h)}\le2^{3h+o(h)}$. Check coverage publicly and take the first passing permutation on each history.

**Retention.** Stage 2 retains $I'$, the source except the last $r$ noncontrols, and all quartet selections. Permute the groups at fixed $I'$ and retained control word to place selections in prescribed slots, keeping unselected members in order. This is a bijection of the entire slice since both symbol inputs stay in known positions. Invert using their final values and then undo (16) using the resulting inherited bits.

Stage 3 takes the $j$ pair selections and the first $\ell-j$ singletons after the ordering rule by surviving flags. Retain all except the final $r$ singletons. Stage 4 takes the first $\ell$ remaining sites, available since even after three retentions $h-3\ell\ge\ell$. Keep the current order on complements. Every stage after the first fixes exactly $\ell-r$ outputs.

## 3.3. Tests, widths and loads

At stage 2 write $v=(v_C,u)$ with core $v_C=(v_I,Z)$, using $Z$ for source inputs in reverse order and $u$ for quartet pivots. Test $I$ by zero. Elsewhere after the first stage put $v=v_C=Z$ in reverse pivot order, $m=\ell$, without groups or inherited axes. Test the corresponding chain positions by $T=J'Z$, where $J'$ is strictly lower triangular with subdiagonal ones and free entries farther below.

**Quartets.** Standardize by $w=T_x^{-1}(z,v_t)$ and member order $\pi_x(0),\ldots,\pi_x(3)$. The linear maps $T_x$ fix the low unit vector $1$. These triples $(T_x(2),T_x(4),\pi_x)$ in order of $x$ give invertibility and $s_E(x+T_x a)=\pi_x(s_E(a))$ by checking eight inputs.
~~~
(2,4,0123) (5,3,1032) (2,5,2103) (4,3,1230)
(5,2,3012) (3,4,0321) (3,5,2301) (4,2,3210)
~~~
Use tests in standardized order
$$
 \begin{array}{c|cccc}
 K&T_t&1\cdot w&3\cdot w&7\cdot w\\
 U&7\cdot w+T_t&1\cdot w&2\cdot w&4\cdot w .
 \end{array}
$$
Call these $H_{ia}v_C$ in original member order. Use $H_{i0}$ on the pivot of quartet $i$, so $J$ is strictly triangular. After constructing the chain draw independent uniform core rows $R_{ia}$ for original members $a\ne0$, with $R_{i0}=0$. Give nonpivot members the translation $u_i+R_{ia}v_C$, so every member output is
$$
             X_{ia}+u_i+R_{ia}v_C+Y_{ia}\mathbf1_{\{H_{ia}v_C=0\}} .       \tag{B}
$$
Test a flagged pair partner (the member other than the origin $s_2(x)$) by $z$. Use zero tests on other unflagged remainder sites outside quartets. Construct free rows $G_f$ on the full tag for the remaining flagged sites, including pair origins, after (B). Then draw independent uniform full translation rows for every remainder site outside quartets.

**Widths.** First guess discrepancies $\zeta_t$ on surviving U controls, zero on the rest. These specify selections via $I'=X_I+v_I$ and $X_t+v_t+\zeta_t$. Refine the type to count each quartet's effective low bit $v_t+\zeta_t$ jointly, so its standardized effective symbol $w+\zeta_t$ is known per class.

At trial width $r$ use products of masses $q(a,i)$ for $i$ zeros on sets of $a$ tests.

* $Q_p$ uses flagged noncontrol chain positions separated by retention. For K with flagged standardized origin use $T_t$ once, separating selected and unselected origins. For U use $T_t$ in the class of its pattern, $z$ and effective low bit.
* $Q_f$ uses free rows, separating singletons, reserve, selected pair origins and unselected pair origins at stage 2, one set elsewhere.

Take the largest width passing $2^rQ_pQ_f\le1$. Zero passes. Only the two noncontrol sets change with width. Guess the remaining retained discrepancies. The core profile $\pi$ records refined type, $Q_p$ counts and discrepancy-one counts per U class. In a U class of size $a$ with $i$ test zeros and $j'$ discrepancy ones, the outcomes (test, guess) $(0,0),(0,1),(1,0)$ have counts $i-j',j',a-i$. Together with effective symbols these give all required survival counts. The full profile adds free counts $\nu$.

**Two searches.** Use §2.2 with parameter $h$ and independent fair free entries in each trial, first for the chain and then for $G_f$. Each search handles its multiplicities and all its load constraints simultaneously. Include every needed actual mask and retained value as a label or offset, so only raw history and draws available so far enter the choices.

At each trial width count tag and legal retained guess pairs before width decisions. Include guesses on controls and selected quartet members. For the chain let $N_\pi$ count core pairs **including zero core**, $m_\pi=\mathbb E N_\pi$ and $N_\pi^0$ its zero-core part. For $G_f$ count $N_{\pi,\nu}^{\rm full}$ on nonzero full tags. In search $j$ add as price the average of count divided by trial mean over the $P_j$ positive-mean profile and width pairs, zero for an empty family. Its initial expectation is at most one, so each final count is at most $2P_j$ times its mean. A zero mean forces zero count.

Given the chain and (B) draws the second mean is exactly
$$
 (2^{k} N_\pi-N_\pi^0)\,Q_f(\nu\mid\pi).
$$
Indeed $\pi$ and entering flags fix the free set sizes, including pair origins by pattern and $z$. The extension $u$ does not affect selections or guess legality. Of $2^{k}$ extensions per pair exactly one is excluded at zero core and each included tag gives independent fair free tests in this trial. Thus
$$
 N_{\pi,\nu}^{\rm full}\le4P_1P_2\,2^{k}m_\pi Q_f(\nu\mid\pi). \tag{F}
$$

Compute conditional expectations by enumerating tags and guess words (zero required off surviving flags). These fix selections and tested sets. Each selected quartet test at fixed core depends only on its own control's chain bit. Thus all legality conditions reduce to checking individual bits or pinning single chain bits, rejecting conflicts. At fixed input each independent trial row is fair if a pending entry acts on a one, fixed otherwise. Use the pin probabilities and shifted binomials on remaining rows. Polynomially many dyadic means of polynomial bit length suffice, hence also polynomial bits for the price denominators.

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

**Free row search.** After the (B) draws the selected quartet member $j_i$ with retained output $o_i$ determines
$$
 u_i=o_i+X_{ij_i}+Y_{ij_i}
 +(R_{ij_i}+Y_{ij_i}H_{ij_i})v_C .
$$
Thus $v$ is affine in $Z_D$, which appears directly among its coordinates. Include every passing count pair at positive width with the preceding labels, $b$ and all selected quartet masks. The $o_i$ affect only the constant. Take
$$
 f(s,x)=\mathbf1_{\mathcal B}(s)\mathbf1_\nu(x)
$$
for deterministic argument $Z_D$ and free test outputs $G_fv$. Choose columns on $u,v_I$ first, then on $Z$ in descending order. For $i\le r$ the shift consists of the $i$th unit vector and a fresh uniform direct column translated by a fixed combination of columns on $u,Z_R$. Hence the same lemma applies. Its mean is
$$
 |\mathcal B|Q_f\le2S(h)
$$
by passing and $Q_f\le1$. At the true affine offset at most $2S(h)^2$ tags remain. Width zero gives at most one directly.

The retained $I'$ fixes $v_I$. Apart from counts all labels are fixed at the entering point and retained word. Refined types have at most $16+2\cdot1024$ cells (pair patterns with $z$, and quartets of both statuses with $z$ and effective bit). Including two counts per U class and eight other tested sets, $(h+1)^{50000}S(h)^4$ slots suffice per width and retained word.

**Work.** At fixed entering history labels plus deterministic arguments use at most $d+k+2(m-r)+k+r\le2\ell$ bits besides counts in either search, covering $v_I$, effective controls, retained chain mask and constant, selected masks and $Z_D$. The joint arguments fit in $h$ bits since the number of free rows plus $r$ is at most the current dimension. Polynomially many count vectors thus fit the pair bound of §2.2 eventually. Either price can enumerate $2^{2\ell}$ tags and guesses per trial. With at most $2^h$ trials and $2^h$ random arguments per step, work per history fits $2^{2h+2\ell+o(h)}$. This includes constructing the indicators, by solving once per deterministic argument. At stage 2 there are at most $2^{2\ell+o(h)}$ initial guesses including slots. In later stages both searches can be prepared per pivot flag word and remainder flag count, placing free rows in flagged order. Thus all searches including those after (B) fit $2^{2h+4\ell+o(h)}\le 2^{3h+o(h)}$. Check the sufficient dimensions and table counts publicly. These bounds hold for every draw. Allow zero inherited width, empty words and empty products.

## 3.4. Scheduling, privacy and storage

Side 1 takes every window and all $\ell+1$ candidate indices even if the pattern needs fewer. Include every ambient table even failing (H) or the pattern margin, all widths, prefixes and slots. At later keys include all layouts, widths, retained words and slots with all ancestor indices. Layouts specify sizes, permutation indices and rotations. Use one first graph per window and candidate, then one graph per entering key. Assign true tags in order to slots at their actual width and retained word. Side 2 uses §3.1's filters and guessed histories. Only coefficients indicate real terms.

In (3) the first slope is uniform given $y$ by the bijection on $E,D_0$, also after the pivot basis change. The raw triple $(r,E,D_0)$ is jointly uniform since $y$ masks the translation. Use independent seeds per candidate and window. At later keys fix the possible true entering history before fresh draws. The core and quartet pivot increments are $L_C v_C$ and $u_i+Y_{i0}H_{i0}v_C$, with $L_C$ invertible. Hence in $BL^{-1}$ every quartet member $a\ne0$ has a unit at its physical pivot, zeros at all other quartet pivots, and core row
$$
        (R_{ia}+Y_{ia}H_{ia}+Y_{i0}H_{i0})L_C^{-1}.
$$
These rows are independent uniform by the bijections on the $R_{ia}$, since all chain and quartet tests are fixed first. Conditional also on those draws and resulting tests, all other slope rows are independent uniform by the fresh translations.

Use these same laws on dummies, with shape determined by the scheduled axes alone. Induction on keys gives a graph list law independent of the target and pattern. Share fresh raw seeds per key across all guesses, which may compute different tests. The raw list depends only on its own uniform seeds, pattern and public parameters. Both assertions include order, lengths and repetitions.

Use one physical first transform per window and the raw array for inverse lookups. At fixed layout and widths (16) partitions the array by prefix. Each later reindexing partitions each parent after a bijection. For dimension $s$ the child slices have total size $2^s$ and their graph reads total $2^{s-\ell}$ per visit by (1). The layout and width grids have bounded cardinality, including (4) since $d$ has boundedly many choices. All empirical schedules and slots at depth at most four cost $2^{o(h)}$ in reads, sharing dictionaries. Thus storage is $O(2^h)$ cells per split and side, with $2^{h-\ell+o(h)}$ graph reads. Sections 3.5–3.9 bound raw reads.
