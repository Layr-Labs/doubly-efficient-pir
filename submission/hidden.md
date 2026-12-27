# Section 3. The hidden split in (8), construction and privacy

Use the definitions, public fallback and load lemma of proof.md. We first construct the fixed bases used in the root screening of §4. We then describe a split at a positive grid point of (8) for any scheduled root class and tag. No private data are needed to prepare the dictionaries or public parameters. The quantitative proof continues in `rates.md`.

## 3.1. Supported arrays and the hidden pivot

Write $h$ for the root hidden length. In this file $e$ denotes the hidden grid point $w$ of §3, not the root start. Put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$, for $0<e\le0.195$. The hidden input has exactly $h$ bits of address. The selected half $J$ forms the first $d$ of these bits by §4. Within that half take the selected cyclic window $T$ of length $\ell$ as local pivot, complementing its bits. The other $h-\ell$ positions in order form the fresh suffix. The local target pivot is $a=\mathbf 1+\zeta_T$ and the public local displacement pattern is $U=\delta_T$ where $\delta=Ru$ at the root.

The middle range is $e_-=.029\le e\le e_+=.07181$. Put $\xi_s=3/8$ on it and zero elsewhere, and $b=\lfloor\xi_s\ell\rfloor$. Mark the first $b$ pivot positions by $\mathcal H$, the rest by $\mathcal O$, writing $J_0$ for this two-valued marker. Use the same marker on corresponding local words. At $b=0$ ignore the empty part.

**Physical prefix.** Before root screening, for each required split apply §2.1 with parameter $d'$ and no root terms, with the following local refinements. On $\mathcal H$ require the weight also to be within $\tau'$ of $b/2$. The extra discard on the full uniform cube is $o(1)$ by Chebyshev. Give the first $b$ rows of $R'$ the first $b$ unit vectors of length $l=h'$. Choose its remaining rows by minimizing the conditional mean of the sum of the numbers of nonzero right-kernel vectors of $R'$ and the average over candidates of nonzero left-kernel vectors of $T_a^0R'$ (all matrices in local dimensions).

For independent uniform remaining rows the first mean is at most $2^{l-b}2^{-(\ell-b)}$. A nonzero left combination of the base checks is nonzero before multiplying by $R'$. If supported on $\mathcal H$, it stays nonzero. Otherwise it has a uniform product, so the averaged second mean is at most $2^{h'_0-l}$. Both bounds tend to zero. Try each possible next row and count explicitly over labels and kernel vectors. A right vector needs every fixed row product zero and one fair test per future row. A left combination using any future row gives a uniform product, otherwise it is known. This fits $2^{4\ell+o(h)}$ work. Thus $R'$ has full column rank and the successful local labels still form fraction $1-o(1)$ of the cube. Complete the checks as in §2.1. Choose $Z'$ with all rows on $\mathcal H$ zero, possible by surjectivity of $R'$ on those coordinates. Reordering or changing that basis preserves these zero rows.

Include both slabs and the rank conditions in every corresponding root screen. At use time the slice vanishes on each failed local pivot even after bucket or suffix linear combinations, by §4. For an active target the local anchor $a$ survives. The pointwise identity of §2.3 therefore applies. The target also satisfies
$$
 y_1(2\Pr[A=U]-1)+b_0+(\widetilde b_1-b_0)\Pr[U=1]\ \ge\ V_*-10^{-10}, \tag{H}
$$
using the constants and $V_*$ of §§7.1 and 3. Probabilities in (H) use a uniformly sampled position in $T$, with $A$ the bit of $a$ there and $U$ used also for the corresponding public bit. Indeed $A=U$ exactly at the one positions of $(K'+\delta)_T$ in §4. The maximizing half and window give (H). The support condition on other array entries only concerns the slab and rank tests. They need not satisfy (H).

**Classes.** For a reference pivot $P\in\mathcal G_a$ use the joint counts $n_{iap}$ of $(i,A,P)$ with $i=(J_0,U)$ ranging over four values, and $a,p$ as subscripts ranging over bits. Require $P\ge A$ coordinatewise. Schedule all count tables with these conditions, the given margin on $i$, both slab restrictions on $A$, and (H). The number is polynomial in $h$. Assign true nonzero-tag terms to their unique table.

With $n_{ia}=\sum_p n_{iap}$ use
$$
 N_t=\prod_{i}\binom{n_{i0}}{n_{i01}},\quad
 L_0'=\lceil d'/2^{40}\rceil,\quad
 k_t=L_0'\left\lfloor\frac{\max(0,D'-\lceil\log N_t\rceil)}{L_0'}\right\rfloor .
$$
This uses bit lengths. At fixed successful anchor and pattern, the subset of $\mathcal G_a$ with table $t$ has size at most $N_t$ by choosing which zero positions turn into ones. It has size at most $2^{D'}$ in every case. This proves (2) also when $k_t=0$. We choose the quotient basis in §2.2 once over **all** successful anchors, all binary $U$ of length $\ell$ and all tables, including those later removed by the public score test. For this preparation ignore (H) and the root-dependent margin except for consistency with the tested $U$. There are at most $2^{2\ell}(\ell+1)^4$ constraints since at fixed $a,U$ only the four counts of additions can vary, as allowed with $b=\ell$. Direct enumeration of trial columns, constraints and quotient arguments or pivot words costs at most $2^{4\ell+o(h)}$ bit operations. We now have at most $S(\ell)$ relevant choices of bucket position at every local slice as in (4). The ordered coordinates are common to all classes with the same $k_t$, and there are only a constant number of widths.

Use the elementary binomial bounds
$$
 2^{nH(i/n)}/(n+1)\le\binom ni\le 2^{nH(i/n)}
$$
for $n>0$ by bounding the modal mass of the binomial law of mean $i$. Use $\binom00=1$ and zero entropy contribution at empty groups. Write $H(P\mid J_0,U)$ and $H(P\mid A,J_0,U)$ for averages of binary entropies conditional on the indicated bits of the empirical table. Then
$$
 \log N_t\le \ell H(P\mid A,J_0,U),\qquad
 k_t/d'\ge1-2H(P\mid A,J_0,U)-2^{-40}-o(1).
$$
For fixed nonzero first tag, (4) maps guesses of the whole local pivot bijectively to the reference word $P$. On the raw list require the public $(J_0,U,P)$ counts, giving at most $2^{\ell H(P\mid J_0,U)}$ guesses by binomial counts. Also discard guesses failing the actual physical prefix slab, as described in §3.3. These tests involve no true anchor.

## 3.2. Tags of a given profile

Use three mandatory projections and an optional fourth. We give the basic rule first. In the middle range apply the refinements in §§3.2.1 and 3.3.1–3.3.2. In this local lemma let $l$ be tag length ($h'$ at stage 1 and $\ell$ later), and $u$ the number of uncertain fresh coordinates outside the current pivot. At stage 1 take $u=h-\ell$. Uncertainty sets need only contain the possible discrepancy positions. Let $G$ be a binary $u$ by $l$ matrix acting on a nonzero tag $v$. At stages 2,3,4 use **reverse storage order** for the algebra of pivot bits, so the trailing $d_*$ bits to be deferred in storage come first in this order. Use a strictly lower triangular $l$ by $l$ matrix $J$ in algebra order with unit subdiagonal. Its remaining entries below the diagonal are free. Thus $Jv$ under an unrestricted uniform $v$ is uniform except for its first coordinate forced zero. Use the corresponding permutations back to storage order in the actual maps.

Let $\mathcal A$ be the uncertainty set on the pivot, and consider grid widths $d_*$ that are multiples of $\lceil h/Q_0\rceil$ up through $\lfloor g_j\ell\rfloor$ at stage $j$, with
$$
 (g_1,g_2,g_3,g_4)=(0.125,0.18,0.235,0).
$$
For each proposed width set $\mathcal B=\mathcal A\cap[1,d_*]$ in algebra order. Use the counts of zero coordinates
$$
 w=\#\{Gv=0\},\qquad r=\#\{(Jv)_{\mathcal A\setminus\mathcal B}=0\},\qquad
 t=\#\{(Jv)_{\mathcal B}=0\}.
$$
The first stage has no pivot test, uses no $J$, and takes $\mathcal A=\mathcal B=\varnothing$, $r=t=0$. Set
$$
 q(a,i)=2^{-a}\binom ai,\qquad
 Q=q(u,w)q(|\mathcal A|-|\mathcal B|,r)q(|\mathcal B|,t).
$$
Use the largest grid width satisfying $2^{d_*}Q\le1$, recomputing the profile at each trial width. Width zero always passes.

For each pattern $\mathcal A$ and size $u$ we construct one deterministic choice, simultaneously for all these widths, with the following properties.

1. At each width and count triple there are at most $4(h+1)^4 2^l Q$ nonzero tags with that triple.
2. At the first stage fix the first $l-d_*$ tag bits. At a later stage fix the retained pivot outputs of $v+\Lambda Jv$ with any diagonal binary $\Lambda$. In either case at most $2(h+1)^3 S(h)$ nonzero tags having selected this width are possible. This is uniform over offsets, patterns and masks.

**Counting all tags.** In the column choices below try all free bits of the current column, pricing future free bits as independent fair bits. Include as the additional price in §2.2 the conditional mean of
$$
 \frac1{2(h+1)^4}\sum_{d_*,w,r,t}\frac{N_{d_*wrt}}{2^l Q},
$$
where $N$ counts nonzero tags of that profile at that trial width, before any choice of width. Use the full feasible ranges with nonempty binomial classes. For fixed $J$ a nonzero tag has uniform $Gv$ under random $G$. The unrestricted-tag law of $Jv$ costs at most a factor two relative to uniform bits. Enlarging the sum over tags only after averaging $Gv$ gives $\mathbb E N\le 2\cdot2^l Q$. This also holds without $J$ at stage 1. The initial price is therefore at most one. Conditional means are exact. For a given tag, each output coordinate is fixed or fair according to whether any pending free bit is used. These bits are independent between rows and between the two matrices. The three count probabilities are shifted binomial probabilities and multiply. The final price at most two gives property 1.

**Extensions at the first stage.** Choose columns of $G$ from last to first. For each positive width and each passing $w$ start a load at the indicator of the strings of length $u$ with $w$ zeros. Double on the last $d_*$ columns and then freeze, with trivial deterministic coordinates. Final mean is $2^{d_*}q(u,w)\le1$. At the fixed prefix contribution the load counts exactly those extensions. Use §2.2 with $b=h$ and sum over $w$.

**Extensions at later stages.** For a positive trial width abbreviate $d=d_*$ in this paragraph, $D=[1,d]$, $R=[d+1,\ell]$ in algebra order. Fixing the retained outputs is equivalent to
$$
 v_R=a+\Lambda z_R,\quad z_R=(Jv)_R,\quad
 z_R=(I+J_{RR}\Lambda)^{-1}(J_{RR}a+J_{RD}v_D),\qquad
 Gv=G_Ra+G_R\Lambda z_R+G_Dv_D.
$$
Here $\Lambda$ is restricted to $R$, the known offset is in $a$, and the inverse exists by triangularity. Fix $v_d$ to either bit value. The vector $z'=(Jv)_{2:d}$ is the unit lower triangular transform of $v_{1:d-1}$ by $T=J_{2:d,1:d-1}$. Thus $(z_R,Gv)$ is an affine function of $z'$.

Choose columns of $J,G$ together from $\ell$ down to 1. For $i<d$ the effective column of $z'_i$ in this affine function is known as soon as column $i$ is chosen, and is conditionally uniform under a uniform trial. In fact denote the stacked coefficients of $v_j$ in the equations for $(z_R,Gv)$ by $C_j$. The needed column is
$$
 C_i+\sum_{j=i+1}^{d-1} C_j(T^{-1})_{ji}.
$$
The relevant column of the inverse uses only columns $i,\ldots,d-1$ of $T$. Even conditioning on newly chosen entries of $T$, the two columns $J_{R,i},G_i$ are independent uniform since the forced subdiagonal lies in $D$. Their map to $C_i$ is invertible by the displayed equations. All later columns are fixed. Neither $a$ nor $v_d$ affects the effective columns.

Use one load table per passing $(d,w,r,t,\Lambda)$ with $\mathcal X$ the space of $(z_R,Gv)$ and $\mathcal Z$ that of $z'$. Start with the indicator of the count tests, treating coordinate 1 of $Jv$ as zero. When choosing column $i<d$ double with the uniform effective column above and the deterministic unit shift at $i$ in $\mathcal Z$. Earlier choices in descending order with $i\ge d$ leave this table unchanged. All $2^{d-1}$ deterministic shifts occur in the final sum. The final mean over $\mathcal X$ at every $z'$ is therefore $2^{d-1}$ times the initial density on the product. The forced zero costs at most a factor two, giving mean at most $2^d Q\le1$. The load at the affine offset in $\mathcal X$ and zero in $\mathcal Z$ counts the compatible extensions. This includes $d=1$, when no doubling is needed. The two choices of $v_d$ and at most $(h+1)^3$ profiles give property 2 by §2.2. At zero width the whole output determines $v$ by invertibility.

**Work for both properties.** At a later stage there are polynomially many width and count choices. Per choice there are $2^{\ell-d}$ masks, $2^{d-1}$ deterministic arguments and $2^{u+\ell-d}$ random-space arguments. The dimension and count limits of §2.2 hold with $b=h$ since $u+\ell\le h$. There are at most $2^{u+\ell}$ trial columns per step and $2^\ell$ patterns $\mathcal A$, with polynomially many sizes. The resulting table work, including the tag loops for the count price, is at most $2^{2h+2\ell+o(h)}$ by multiplying these bounds. At stage 1 the same upper bound covers the $2^u$ trials and $2^u+2^{h'}$ words per trial up to polynomial factors. The price sum has polynomially many rational terms with polynomial-bit denominators after integer tag counts or dyadic conditional sums. All tables needed for a split can be built by the client without the database.

### 3.2.1. A systematic first tag

Use $b$ from §3.1. Call the first $b$ positions of the initial fresh suffix special, and the remaining $h-\ell-b$ ordinary. For the first projection put the first $b$ rows of $G$ equal to the first $b$ rows of $R'$. Thus special position $i$ is uncertain exactly when the first tag has bit $v_i=0$. Use only the ordinary rows for the width rule and property 2. Write $Q_o=q(h-\ell-b,w_o)$ with $w_o$ counting zeros among these ordinary mask outputs. For a given $U|_{\mathcal H}$ let $\mathcal H_j=\{i\in\mathcal H:U_i=j\}$ and $w_j=|\{i\in\mathcal H_j:v_i=0\}|$ for $j=0,1$. Require the following replacement of property 1 at every profile and trial width,
$$
 \#\{\text{nonzero tags in profile}\}
 \le\operatorname{poly}(h)\,2^l Q_o\prod_{j=0}^1q(|\mathcal H_j|,w_j). \tag{S}
$$
For independent uniform ordinary rows each nonzero tag has ordinary probability $Q_o$. After this average enlarge the sum to all tags. The first $b$ bits are now independent fair bits under the uniform count. This proves the initial mean estimate without the polynomial. Use the same additional price as in §3.2 dividing by the right side without that polynomial, normalized by the number of profiles and widths. Conditional counts use just fixed and fair ordinary outputs. The simultaneous extension bound still holds for every fixed prefix, with load tables on the ordinary rows only. Even preparing all $2^b$ choices for the special displacement pattern by the earlier bound costs at most $2^{2h+2\ell+b+o(h)}\le2^{2.43h+o(h)}$ on the middle range. The other ranges have $b=0$.

## 3.3. Projections, raw enumeration and privacy

**First projection.** Put the chosen window first in a scheduled copy of the hidden array, with the fixed complementation from §3.1. Use (3) on the local pivot with a fresh uniform $D_0$ and the stage-1 matrix with $u=h-\ell$. The projection is on side 1. For each true nonzero tag $u_1$ use its table $t$ from §3.1 and formula (4) locally with slice label $b_0$, bucket $g$ and coordinate $\gamma$ of length $h'$. Use local names $X_1,S_1$ for the known shift and zero set. The incoming suffix is $X_1+y\mathbf1_{S_1}$. Group by table, slice label, width $d_1$ chosen by §3.2, and the first $h'-d_1$ bits of $\gamma$. Because $\gamma+u_1=M_t(b_0,g)+c$, the reference word is determined by $g$ at fixed anchor, table and slice label. At most $S(\ell)$ choices qualify by (2). For each such $g$ the retained prefix of $\gamma$ fixes the corresponding prefix of $u_1$. Property 2 gives a slot bound of $S(\ell)2(h+1)^3S(h)$ per group. Assign in lexicographic order with inactive slots as needed. The initial inherited bucket consists of $g$ and the last $d_1$ bits of $\gamma$. Both are known to the raw enumeration on a guess. These coordinates remain variable in the data slices. On the marked positions we have
$$
 \gamma_{\mathcal H}=P_{\mathcal H}+(u_1)_{\mathcal H}
$$
by (4) and the systematic rows. This is the actual physical prefix of the first correction. Inactivate the entire branch if its weight differs from $b/2$ by more than $\tau'$, since every array entry there vanishes before any further projection. All $b$ bits are retained since $h'-\lfloor g_1\ell\rfloor\ge b$.

**Further projections.** At each later step the current unfixed domain consists of the inherited bucket of length $d$ followed by $N$ fresh coordinates. Its point has the form $X+Y$, the known word and a discrepancy confined to specified uncertainty sets. Initially use zero discrepancy on the inherited bits, and the fields just described on the fresh positions.

Under the basic rule the next pivot contains the inherited bucket and $m=\ell-d$ fresh positions. Among the cyclic windows of that length in the fresh suffix starting at $\lfloor iN/Q_0\rfloor$, $0\le i<Q_0$, minimize the count $a$ of uncertain positions. If $s$ fresh positions are uncertain then $a\le ms/N+h/Q_0$ by averaging, since each position occurs at most $\lceil Q_0m/N\rceil$ times. Order the selected window so every trailing segment of length $D\le m$ has at least $aD/m-h/Q_0-1$ uncertain positions. To do so, subtract the mean from its indicator, rotate past a minimum prefix sum, then reverse. This gives the suffix property without loss. Round the rotation start down to the analogous $Q_0$ grid, which changes a count by at most $m/Q_0+1$. Use the empty order if $m=0$. Leave the other fresh positions in their complementary cyclic order. These choices range over fixed finite families.

Let $P$ denote this pivot and $R$ the remaining fresh positions locally. The set $\mathcal A$ is the uncertain part of $P$. Extend the §3.2 matrix $G$ with $u=s-a$ rows to $R$ by putting those rows in the uncertain positions in order and zeros elsewhere. Use $J,G$ with columns and pivot coordinates changed back to storage order after the reverse convention. For every scheduled prefix draw a fresh independent uniform matrix $D$ of size $|R|$ by $\ell$. All visits to that prefix reuse this same $D$. On a real prefix use
$$
 L=I+\operatorname{diag}(Y_P)J,\quad B=D+\operatorname{diag}(Y_R)G,\quad A_{\rm graph}=BL^{-1}.
$$
On a dummy use $A_{\rm graph}=D$. On side 1 take the graph list (1) at $X+Y$ on the current slice, with sign $(-1)^{j-1}$ for a true projection at stage $j$ and zero coefficients on dummies. The matrix $L$ is unit triangular in algebra order. Before the sign, the projection sums points indexed by pivot increments $Lv$, namely
$$
 X+Y+\binom{L}{B}v
  =X+\binom{v}{Dv}+Y\mathbf1_{\{\binom{J}{G}v=0\}}. \tag{5}
$$
The mask tests individual positions. Tag zero cancels the incoming term. For each other tag take its width from §3.2 and fix just the retained prefix of the resulting pivot in storage order, passing the rest to the next bucket. Deferred bits all lie in the fresh window. Indeed $k_t\le D'\le\ell/2$, $g_1+g_2\le1/2$ and consecutive later caps sum to at most one. In particular $d_*\le m$. The prior inherited positions are now all fixed. For each width and retained prefix take $2(h+1)^3 S(h)$ slots per parent in lexicographic tag order, enough by property 2 at the real mask $Y_P$ and offset $X_P+Y_P$.

Schedule every table, width from its public grid, permutation, fixed-prefix value and slot at all depths, including the optional projection. A scheduled prefix key contains the initial layout, table and slice, then each prior width, layout choice, retained coordinate value and slot, including all ancestor slots. It excludes the unsent tags, activity flags and guesses. Each scheduled graph uses one matrix draw shared by all raw guesses that reach this key. Only actual branches and their selected orders are active, with other slots and all their descendants inactive. For the selected physical orientation the first projection of only the chosen window is active at that path point. For other orientations or windows run the entire local schedule with zero coefficients. The positions of fixed coordinates are determined by the layout histories and already fixed prefix values. A deferred position acquires its final value only when subsequently fixed or completed.

**Raw lists.** Side 2 uses the raw array on $h$ bits. Guess every scheduled first class, $(b_0,g,\gamma)$ and nonzero first tag $u_1$. For every guess form $P=Z_t(b_0,g)+R'(\gamma+u_1)$ in local notation. Require its public $(J_0,U,P)$ count test of §3.1. The equality for the true tag in (4) uses the private anchor and is never a test on guesses. Apply the same physical prefix slab test to the guessed $\gamma$. These tests include every needed first correction. Compute $X_1=r+E U_t(b_0,g)+D_0u_1$ and $S_1$ by (3)–(4) with the guessed inputs, writing $U_t$ for the quotient change of basis to distinguish it from the displacement pattern, and use the resulting width, prefix and inherited bits. Guess all slot indices. At later stages use the order and matrix choices computed from the guessed history. Loop over nonzero $v$, computing its width and profile and using $Z(v)=\{i:(Jv)_i=0\}$. In the pivot enumerate
$$
 q_P=X_P+v+\xi,\qquad\operatorname{supp}\xi\subseteq(\mathcal A\setminus\mathcal B)\cap Z(v).
$$
Retain the prefix of this word. Its trailing bits are the known part of the new inherited bucket with uncertain positions $\mathcal B\cap Z(v)$. The fresh remainder has known part $X_R+Dv$ and uncertainty on the previously uncertain positions of $R$ where $Gv$ vanishes. The discrepancies on both parts are the corresponding restrictions of $Y$ on a true branch. Again guess all child slots. By (5) each necessary continuation has a unique corresponding sequence of true guesses, even when a discrepancy value at an uncertain position is zero.

After stage 3 let $z$ count all residual uncertain positions. Stop when $2^z\le2^\ell(3/2)^z$. Otherwise apply the fourth projection with width zero, then stop. To finish after stage $j$ enumerate all completions of the uncertain bits, undo all coordinate and basis changes to emit the actual raw address, and use sign $(-1)^j$ on the true completion of a true branch. The client sets all other coefficients zero, retaining duplicates. In particular use the final, possibly altered, values in the original bucket coordinates. Substituting each signed projection and subtracting its nonzero-tag terms proves the split on the stated supported arrays. The direct cost at this decision is $2^z$. With width zero the fourth stage's profile bound gives at most
$$
 \operatorname{poly}(h)\,2^{\ell}(3/2)^z
$$
before subexponential slot factors. Indeed sum property 1 with weights $2^{w+r}$, using $\sum_iq(a,i)2^i=(3/2)^a$. Thus for any analysis parameter $0\le p\le1$ the conditional cost after stage 3 is at most
$$
 2^{p\ell+\tau z+o(h)},\qquad c=\log(3/2),\quad \tau=1-p(1-c), \tag{6}
$$
by geometric interpolation of the two costs. Neither $p$ nor the price masks below are query coins.

### 3.3.1. Selecting the second pivot

In the middle range the fresh part of the stage-2 pivot starts with exactly $\lfloor b/2\rfloor$ special positions. In index order prefer those with $\gamma_i=0$ and fill in order from the others if needed. For a passing prefix this changes at most $\tau'+1=o(h)$ selections from the zero set. Fill the rest of the fresh pivot by the minimum-window rule among ordinary positions, with trailing rotation on that window alone. All deferrals are then ordinary because $1-1/2-g_1-\xi_s/2=.1875>g_2$. The remaining space is the unselected special positions in order and then the ordinary complement in cyclic order. Apply the next change on this whole remaining space.

Selection is fixed by the stored slice's $\gamma_{\mathcal H}$ in every scheduled prefix, also for the extension to failing prefixes. A raw guess can compute the same layout from its guessed prefix. At fixed widths and mesh choices the children partition each parent slice, so this variation adds no factor to persistent space.

### 3.3.2. Choosing a coordinate from each quartet

Implement the following change for
$$
 e_-=0.029\le e\le e_+=0.07181,\qquad
 g_c=0.585,\quad \sigma=0.586,\quad r_c=0.0737.
$$
Here $g_c,\sigma$ determine the algorithm and $r_c$ is an analysis constant. Use the stage-2 window of §3.3.1. The $d=k_t+d_1$ inherited positions $I$ in its pivot are certain, in storage order, and their output in (5) is
$$
 q_I=X_I+v_I.
$$
All these positions will be fixed at this step. Let $n$ be the remaining fresh length just outside the stage-2 pivot and $u$ its number of uncertain positions before this step's masking. These are local integers here. Choose the largest nonnegative multiple $k$ of $\lceil h/Q_0\rceil$ satisfying
$$
 k\le g_c\ell,\qquad \sigma k u\le d n.
$$
Use $k$ quartets. At $k=0$ omit the quartet operations. The following choices of block, polarity, width and ordinary windows are scheduled in full with independent dummies, just as for the preceding permutations. Matrix choices are deterministic and do not require separate arrays.

Choose a cyclic block of $4k$ in the remaining positions with its number of uncertain positions within $h/Q_0+2$ of $4ku/n$. Use starting positions $\lfloor i n/Q_0\rfloor$ for $0\le i<Q_0$. Indeed the mean count over all starts is $4ku/n$, a step changes the count by at most one, and the mesh displaces a start by at most $n/Q_0+1$. There is ample space, since $n-4k\ge h-(2+4g_c)\ell>0.68h$. In order along the block divide into quartets numbered internally by the two-bit vectors $00,01,10,11$.

For each $(k,d)$ fix a $2k$ by $d$ binary control matrix $M$ as constructed below. Read its output as $k$ two-bit symbols. For a publicly scheduled two-bit polarity $o$, the stage-3 pivot on the slice with this fixed stage-2 prefix uses member
$$
 (M q_I)_i+o
$$
of quartet $i$. For the masking rule in stage 2, call the member at $(M X_I)_i+o$ the origin and label each member by its two-bit offset from that origin. Choose $o$ to minimize the number of uncertain origins, at most one fourth of the block uncertainty by averaging. This depends only on the entering history and occurs before drawing this step's $D$. Write $z_i=(M v_I)_i$. The selected member has offset $z_i$ in the new numbering. No stored transform needs to know the origins.

Use a free row of $G$ on each uncertain origin. At each uncertain member of nonzero offset $j$ prescribe the row $v\mapsto\lambda_j\cdot z_i$, where
$$
 \lambda_{10}=10,\qquad \lambda_{01}=11,\qquad \lambda_{11}=01.
$$
Use zero rows on already certain positions. With $z_i$ nonzero, the selected member is certain after (5) since $\lambda_j\cdot j=1$. Exactly one of the three nonzero offsets has zero test bit before ignoring already certain positions. This surviving offset ranges bijectively over the three as nonzero $z_i$ varies. With $z_i=0$ all three prescribed tests have result zero.

Write $d_2$ for the stage-2 deferred width. In stage 3 use the inherited bits first, then the $k$ selected members, then an ordinary minimum window of length $\ell-d_2-k$ in the $n-4k$ outside positions. Apply the trailing rotation only to this window. The other three members of each quartet in physical order, followed by the ordinary complementary cyclic order, form the remaining fresh positions. All deferred positions of stage 3 lie in the ordinary window since $g_2+g_3+g_c=1$. Use the full pivot uncertainties and all the remaining fresh uncertainties in the basic stage-3 matrices and profiles.

**Universal controls.** For every assignment of four uncertainty flags per quartet (in offset order), classify each $k$-symbol string by the joint counts of its four-bit flag pattern and two-bit symbol. For any resulting nonempty set $T$ of strings require
$$
 2^{-d}|\{x:Mx\in T\}|
 \le 2 S(h)\max(|T|/4^k,2^{-d}). \tag{K}
$$
Apply §2.2 on $2k$ bits with $b=h$, no deterministic coordinates or additional price. Use an indicator of each $T$ and double by the successive columns of $M$ until
$$
 j=\min(d,2k-\lceil\log |T|\rceil).
$$
The final mean is $2^j|T|/4^k\le1$. Each setting of the remaining $d-j$ bits gives a translate at which the first $j$ columns contribute at most $S(h)$ preimages. Division by $2^d$ proves (K). This includes $d=0$. There are at most $2^{4k}(h+1)^{64}$ tables, within §2.2's bound eventually. Profile counts, table construction and the greedy choices fit $2^{8k+o(h)}$ work by trying $2^{2k}$ columns against $2^{2k}$ arguments per table. The elementary construction requires no rank condition on $M$.

**Stage-2 counts.** On the outside $n_o=n-4k$ positions use $u_o$ for the uncertainty count and $w_o$ for the number remaining uncertain after this projection. In the width and extension tests (§3.2) use $u_o,w_o$ for the fresh group. Keep both pivot factors. Use the enlarged profile below only for counting tags, with no extra width for it.

Record the control type of (K) and, within each of its cells having an uncertain origin, how many origin rows have zero test bit. Denote by $Q_c$ the probability of this enlarged part under a uniform vector of $d$ input bits to $M$ and independent fair origin test bits on uncertain origins. Compute it exactly by counting inputs to $M$ and using conditional binomial masses. A zero probability means the profile cannot occur. Replace property 1 with the bound
$$
 \operatorname{poly}(h)\,2^\ell Q Q_c
$$
on each enlarged profile at every trial width, with $Q$ using the outside fresh group. There are polynomially many profiles because the flag and symbol alphabets are fixed. Given the profile we know the number of residual uncertainties in the entire block and among the selected members.

For the proof, fix $J$ and any nonzero tag. The free origin and outside rows of $G$ give independent fair test bits in the random construction. After this average enlarge the sum to all tags with these same independent tests. In reverse algebra order all fresh pivot positions precede the inherited ones. Since $\mathcal A$ in stage 2 consists only of fresh positions, $(Jv)_{\mathcal A}$ uses no control inputs $v_I$. For uniform unrestricted tags it is independent of $v_I$ and uniform up to the possible forced first zero. Thus the expected count is at most $2^{\ell+1}Q Q_c$. As in §3.2 sum the ratios to $2^\ell Q Q_c$ over positive profiles and all trial widths, dividing by twice the number of summands, to give the additional price of initial mean at most one. During column selection for a fixed tag each pending free row test is fixed or fair and different rows are independent. The conditional sums use binomial counts for each cell with its fixed contribution added. The mass $Q_c$ is a fixed public denominator for that profile. This gives polynomial-bit rational comparisons. The load constraints for property 2 involve only $J$ and outside rows, so the required uniform effective columns and the slot bounds are unchanged.

One can tabulate matrices for every pattern on the block and every $X_I$. Even allowing separate positions for every choice of origin via these $d$ bits and four polarities costs at most $2^{2h+2\ell+4k+d+o(h)}$, by §3.2. Count control inputs once per pattern before minimizing. The resulting work fits $2^{2.43h+o(h)}$ because $d\le0.75\ell$ and $2+(2+4g_c+0.75)e_+<2.43$.

**Lists on these layouts.** In (5) use the specified rows of $G$ for the whole block. The raw side can compute each choice using the guessed entering history and apply the actual mask tests at its guessed tag. This determines $q_I$ without any discrepancy guess. On a true branch the resulting choice agrees exactly with the stored stage-3 slice. The graph-side schedule fixes the member from $q_I$, the layout and the public matrix alone. Each stage-2 prefix describes a slice. Within any such slice and fixed layout the next permutation is fixed, and the child slices again partition the parent, even though their permutations can differ across parents. Thus all width and layout histories cost only a constant number of arrays per split. The subexponential slot factors and empirical classes reuse these arrays. Inactive layouts take zero coefficients throughout. All active and dummy graph masks have the same conditional uniformity used below.

### 3.3.3. Privacy and dictionary size

The first graph is uniform given $y$ by the bijective translation of $(E,D_0)$ in (3). At every later prefix, given all earlier coins and the target, $D\mapsto BL^{-1}$ is a bijection, so the entire stage uses independent uniform graph matrices even when activity, stopping, $G,J$ and order choices depend on the true branch. Inactive first projections may draw a uniform graph and independent uniform raw-side seeds. On side 2 the joint initial seeds $(r,E,D_0)$ are independent uniform because $r$ is uniform given $E,D_0$. The whole raw enumeration is determined by those seeds, public data and all the independent $D$'s. A guessed history computes everything it needs, including stopping, without true discrepancy values. Both marginal list laws therefore hold jointly across all scheduled prefixes, including dummies and repeated visits. Only the privately chosen correction needs to satisfy (H). No valid target has to be found for a dummy.

Every first projection can use its own full Walsh dictionary for the fixed window. For fixed layout and width choices with remaining domain length $N+d$, there are $2^{h-N-d}$ fixed slices and $2^{N+d-\ell}$ graph reads each, before slot factors. Each slice uses one full transform shared across slots, masks and classes of a given width. In particular the directions freed within the original pivot at stage 2 are precisely the first $k_t$ quotient directions and the last $d_1$ columns of $R'$. They and their bases are fixed by the lengths independently of $U$. This is why there is no factor for the number of public displacement patterns in storage. The first graph itself uses $2^{h-\ell}$ entries. There are constantly many width and layout histories, polynomially many count tables and $2^{o(h)}$ slot factors at bounded depth. Thus side 1 uses $2^{(1-e)h+o(h)}$ reads, and there are only $O(2^h)$ stored cells per side per split.

The remaining list bounds and the comparison with (8) are proved in `rates.md`.
