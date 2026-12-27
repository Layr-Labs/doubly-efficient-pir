# Section 3. Projection with a fixed physical half, pairs and quartets

Use the definitions, public fallback and load lemma of proof.md. We first construct the fixed bases used in the root screening of §4. We then describe a split at a positive grid point of (8) for any scheduled root class and tag. No private data are needed to prepare the dictionaries or public parameters. The quantitative proof continues in `rates.md`.

## 3.1. Supported arrays and the hidden pivot

Write $h$ for the root hidden length. In this file $e$ denotes the hidden grid point $w$ of §3, not the root start. Put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$, for $0<e\le0.195$. The hidden input has exactly $h$ bits of address. The selected half $J$ forms the first $d$ of these bits by §4. Within that half take the selected cyclic window $T$ of length $\ell$ as local pivot, complementing its bits. The other $h-\ell$ positions in order form the fresh suffix. The local target pivot is $a=\mathbf 1+\zeta_T$ and the public local displacement pattern is $U=\delta_T$ where $\delta=Ru$ at the root.

There are three ranges for the hidden parameter $e$.
$$
 \mathrm A:\ (0,.062355],\qquad \mathrm B:\ (.062355,.07245],\qquad
 \mathrm H:\ (.07245,.195].
$$
We call A and B the mixed ranges. In them put $\xi_s=1/2$, and in H put $\xi_s=0$. Write $b=\xi_s\ell$. Mark the first $b$ pivot positions by $\mathcal H$, the rest by $\mathcal O$, writing $J_0$ for this two-valued marker. Use the same marker on corresponding local words. At $b=0$ ignore the empty part. The range labels are separate from the bit variables $A,P$.

**Physical prefix.** Before root screening, for each required split apply §2.1 with parameter $d'$ and no root terms, with the following local refinements. On $\mathcal H$ require the weight also to be within $\tau'$ of $b/2$. The extra discard on the full uniform cube is $o(1)$ by Chebyshev. Give the first $b$ rows of $R'$ the first $b$ unit vectors of length $l=h'$. Choose its remaining rows by minimizing the conditional mean of the sum of the numbers of nonzero right-kernel vectors of $R'$ and the average over candidates of nonzero left-kernel vectors of $T_a^0R'$ (all matrices in local dimensions).

For independent uniform remaining rows the first mean is at most $2^{l-b}2^{-(\ell-b)}$. A nonzero left combination of the base checks is nonzero before multiplying by $R'$. If supported on $\mathcal H$, it stays nonzero. Otherwise it has a uniform product, so the averaged second mean is at most $2^{h'_0-l}$. Both bounds tend to zero. Try each possible next row and count explicitly over labels and kernel vectors. A right vector needs every fixed row product zero and one fair test per future row. A left combination using any future row gives a uniform product, otherwise it is known. This fits $2^{4\ell+o(h)}$ work. Thus $R'$ has full column rank and the successful local labels still form fraction $1-o(1)$ of the cube. Complete the checks as in §2.1. Choose $Z'$ with all rows on $\mathcal H$ zero, possible by surjectivity of $R'$ on those coordinates. Reordering or changing that basis preserves these zero rows.

Include both slabs and the rank conditions in every corresponding root screen. At use time the slice vanishes on each failed local pivot even after bucket or suffix linear combinations, by §4. For an active target the local anchor $a$ survives. The pointwise identity of §2.3 therefore applies. The target also satisfies
$$
 y_1(2\Pr[A=U]-1)+b_0+(\widetilde b_1-b_0)\Pr[U=1]\ \ge\ V_*-10^{-10}, \tag{H}
$$
using the constants and $V_*$ of §§7.1 and 3. Probabilities in (H) use a uniformly sampled position in $T$, with $A$ the bit of $a$ there and $U$ used also for the corresponding public bit. Indeed $A=U$ exactly at the one positions of $(K'+\delta)_T$ in §4. The maximizing half and window give (H). The support condition on other array entries only concerns the slab and rank tests. They need not satisfy (H).

**Classes.** For a reference pivot $P\in\mathcal G_a$ use the joint counts $n_{iap}$ of $(i,A,P)$ with $i=(J_0,U)$ ranging over four values, and $a,p$ as subscripts ranging over bits. Require $P\ge A$ coordinatewise. Schedule all count tables with these conditions, the given margin on $i$, both slab restrictions on $A$, and (H). The number is polynomial in $h$. Assign true nonzero-tag terms to their unique table.

For each table $t$ and $n_{ia}=\sum_p n_{iap}$ use
$$
 M_J=\prod_{i=(J,u)}\binom{n_{i0}}{n_{i01}}\quad (u=0,1),\qquad
 N_t=M_{\mathcal H}M_{\mathcal O},\qquad L_0'=\lceil d'/2^{40}\rceil .
$$
At fixed successful $a$ and displacement pattern, $M_J$ bounds the number of possible restrictions of $P$ to part $J$. Use 1 for the empty part. Write $M_H,M_O$ for these two products. The first quotient layout will be chosen after a test matrix in §3.2.1.

Use the elementary binomial bounds
$$
 2^{nH(i/n)}/(n+1)\le\binom ni\le 2^{nH(i/n)}
$$
for $n>0$ by bounding the modal mass of the binomial law of mean $i$. Use $\binom00=1$ and zero entropy contribution at empty groups. Write $H(P\mid J_0,U)$ and $H(P\mid A,J_0,U)$ for averages of binary entropies conditional on the indicated bits of the empirical table. Then $\log N_t\le\ell H(P\mid A,J_0,U)$ and each product has the corresponding part bound.

With fixed table, nonzero first tag and applicable layout, (4) maps guesses of the whole local pivot bijectively to the reference word $P$. On the raw list require its public $(J_0,U,P)$ counts. Thus at most $2^{\ell H(P\mid J_0,U)}$ guesses per such tag pass before the additional physical slab test. No raw test uses the true anchor.

## 3.2. Tags of a given profile

Use three mandatory projections and an optional fourth. In the first projection the tag length is $l=h'$ and its mask has $h-\ell$ fresh rows, as detailed in §3.2.1. For stages 2,3,4 take $l=\ell$. The following is the basic rule there. The mixed ranges refine stage 2 in §3.3.2. Write $u$ for the number of uncertain fresh positions outside the current pivot. An uncertainty set need only contain the possible discrepancy positions. Use a binary $u$ by $l$ matrix $G$ on a nonzero tag $v$. At stages 2,3,4 use **reverse storage order** for the algebra of pivot bits, so the trailing $d_*$ bits to be deferred in storage come first in this order. Use a strictly lower triangular $l$ by $l$ matrix $J$ in algebra order with unit subdiagonal. Its remaining entries below the diagonal are free. Thus $Jv$ under an unrestricted uniform $v$ is uniform except for its first coordinate forced zero. Use the corresponding permutations back to storage order in the actual maps.

Let $\mathcal A$ be the uncertainty set on the pivot, and consider grid widths $d_*$ that are multiples of $\lceil h/Q_0\rceil$ up through $\lfloor g_j\ell\rfloor$ at stage $j=2,3,4$, using
$$
 (g_2,g_3,g_4)=
 \begin{cases}
 (.09715,.12755,0)&\mathrm A,\\
 (.10125,.13645,0)&\mathrm B,\\
 (.10125,.13645,0)&\mathrm H .
 \end{cases}
$$
For each proposed width set $\mathcal B=\mathcal A\cap[1,d_*]$ in algebra order. Use the counts of zero coordinates
$$
 w=\#\{Gv=0\},\qquad r=\#\{(Jv)_{\mathcal A\setminus\mathcal B}=0\},\qquad
 t=\#\{(Jv)_{\mathcal B}=0\}.
$$
Use
$$
 q(a,i)=2^{-a}\binom ai,\qquad
 Q=q(u,w)q(|\mathcal A|-|\mathcal B|,r)q(|\mathcal B|,t).
$$
Use the largest grid width satisfying $2^{d_*}Q\le1$, recomputing the profile at each trial width. Width zero always passes.

For each pattern $\mathcal A$ and size $u$ we construct one deterministic choice, simultaneously for all these widths, with the following properties.

1. At each width and count triple there are at most $4(h+1)^4 2^l Q$ nonzero tags with that triple.
2. Fix the retained pivot outputs of $v+\Lambda Jv$ with a diagonal binary $\Lambda$. At most $S(h)\cdot2(h+1)^{16}$ nonzero tags having selected this width are possible. The bound is uniform over offsets and masks. In stage 2 we require and use it only for masks zero on the inherited positions.

**Counting all tags.** In the column choices below try all free bits of the current column, pricing future free bits as independent fair bits. Include as the additional price in §2.2 the conditional mean of
$$
 \frac1{2(h+1)^4}\sum_{d_*,w,r,t}\frac{N_{d_*wrt}}{2^l Q},
$$
where $N$ counts nonzero tags of that profile at that trial width, before any choice of width. Use the full feasible ranges with nonempty binomial classes. For fixed $J$ a nonzero tag has uniform $Gv$ under random $G$. The unrestricted-tag law of $Jv$ costs at most a factor two relative to uniform bits. Enlarging the sum over tags only after averaging $Gv$ gives $\mathbb E N\le 2\cdot2^l Q$. The initial price is therefore at most one. Conditional means are exact. For a given tag, each output coordinate is fixed or fair according to whether any pending free bit is used. These bits are independent between rows and between the two matrices. The three count probabilities are shifted binomial probabilities and multiply. The final price at most two gives property 1.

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

**Work for both properties.** At a later stage there are polynomially many width and count choices. Per choice there are $2^{\ell-d}$ masks, $2^{d-1}$ deterministic arguments and $2^{u+\ell-d}$ random-space arguments. The dimension and count limits of §2.2 hold with $b=h$ since $u+\ell\le h$. There are at most $2^{u+\ell}$ trial columns per step and $2^\ell$ patterns $\mathcal A$, with polynomially many sizes. The resulting table work, including the tag loops for the count price, is at most $2^{2h+2\ell+o(h)}$ by multiplying these bounds. The price sum has polynomially many rational terms with polynomial-bit denominators after integer tag counts or dyadic conditional sums. All tables needed for a split can be built by the client without the database.

### 3.2.1. Choosing the first quotient after fixing all its tag coordinates

Let $l=h'$ and $v$ denote the first tag. The first $b$ positions of the fresh suffix are called special, the other $u_o=h-\ell-b$ ordinary. Put the first $b$ rows of $G$ equal to the systematic rows of $R'$, so that special bit $i$ is uncertain precisely when $v_i=0$. Let $G_o$ consist of the ordinary rows. Use $H$ as a subscript for restriction to $\mathcal H$. In (4) write $\pi_R(P)$ for the coefficient of $R'$ in the original basis of the local pivot. Reordering or changing the complementary basis within the same space leaves $\pi_R$ unchanged. For the true first correction at a fixed whole $\gamma$ we have
$$
 v=\gamma+\pi_R(P),\qquad v_H=\gamma_H+P_H .
$$

**Mask choice.** Write $w$ for the number of zeros of $G_o v$ and $Q_o=q(u_o,w)$. For given $U_H$ let $\mathcal H_j=\{i\in\mathcal H:U_i=j\}$ and $w_j=|\{i\in\mathcal H_j:v_i=0\}|$ for $j=0,1$. Choose one $G_o$ per $U_H$ to satisfy two conditions. The first is a count for each $(w,w_0,w_1)$,
$$
 \#\{\text{nonzero tags in profile}\}
 \le\operatorname{poly}(h)\,2^l Q_o\prod_{j=0}^1q(|\mathcal H_j|,w_j). \tag{S}
$$
For independent uniform rows of $G_o$, any nonzero tag has ordinary probability $Q_o$. Enlarge the sum after that average to all tags. Their first $b$ bits are independent fair under the uniform count. This proves the initial mean bound without the polynomial. Use the additional price of §3.2 with ratios to these mean bounds, normalized by the number of profiles. The conditional sums count fixed and fair outputs.

For the second condition in the mixed ranges, at fixed $U_H$ take all $a_H,\gamma_H$, consistent counts of the added ones of $P_H$ by $U$ and every $w$. Let $V$ consist of those $v$ for which $P_H=\gamma_H+v_H$ contains $a_H$ and has these addition counts. The other $l-b$ bits of $v$ are unrestricted. Require
$$
 |\{v\in V:\#\{G_o v=0\}=w\}|\le
 S(h)\max(1,2^{l-b} M_H Q_o). \tag{16}
$$
Use §2.2 with dimension bound $h$. Start one table per choice at the indicator
$$
 L(x,z')=\mathbf1[\#\{x=0\}=w]\,\mathbf1[z'\in V]
$$
on $u_o$ random-space and $l$ deterministic bits. The tests count zero coordinates. Double with each uniform trial column of $G_o$ and the corresponding deterministic unit vector. In the final table the load at $(0,0)$ counts exactly the tags in (16), and its mean over $x$ at every $z'$ is $|V|Q_o$ since all deterministic shifts occur once. Here $|V|=2^{l-b}M_H$. The general mean bound in §2.2 gives (16) simultaneously with (S). In range H we need only the price for (S), so can minimize its conditional expectation alone.

At fixed $U_H$ we have at most $2^{2b}(h+1)^3$ tables with $2^l$ deterministic arguments each, within the limits of §2.2 since $l=b+o(h)$ on the mixed ranges. Also $u_o+l\le h$. The preparation work on those ranges even looping over $2^b$ input patterns and $2^{u_o}$ trial columns and all $2^{u_o+l}$ arguments per table fits $2^{2h-\ell+o(h)}$. The price uses at most $2^l$ tags per trial with polynomially many count choices. The ordinary-only case in range H fits $2^{2h+o(h)}$.

**Quotient.** For every successful anchor $a$, all $U$, all consistent count tables $t$, each entire $\gamma$ and each $w$, take the subset of $\mathcal G_a$ in this table satisfying the ordinary test of $w$ zeros for $G_o(\gamma+\pi_R(P))$. Omit the root score test during public preparation. The size is bounded by
$$
 B_{t,w}=M_O S(h)\max(1,2^{l-b}M_H Q_o) \tag{17}
$$
on the mixed ranges. Indeed each distinct $P_H$ gives a distinct $v_H$ represented in (16), and there are at most $M_O$ possibilities for the rest. On range H take $B_{t,w}=N_t$ with the same subset definition. Use
$$
 k_{t,w}=L'_0\left\lfloor
 \frac{\max(0,D'-\lceil\log B_{t,w}\rceil)}{L'_0}
 \right\rfloor .
$$
Use exact dyadic comparisons with powers of two. Equation (2) follows by the size bound at positive width, and by quotient injectivity at zero. The width count is bounded by an absolute constant.

Apply §2.2 with dimension bound $2\ell$ to choose one common ordered quotient basis across all these subsets. At most $2^{2\ell+l}\operatorname{poly}(h)$ constraints occur, within $2^{4\ell}$ eventually. Trying all $2^{D'}$ directions at each step, including enumeration of the $2^\ell$ physical words if needed, costs at most $2^{2\ell+l+D'+\ell+o(h)}=2^{4\ell+o(h)}$. The resulting slot cap is $S(2\ell)$. All choices of local checks, matrix tables and bases can precede the selection of root labels.

## 3.3. Projections, raw enumeration and privacy

**First projection.** Put the chosen window first in a scheduled copy, with the fixed complementation from §3.1. Use (3) with the first mask of §3.2.1 and a fresh uniform $D_0$ on side 1. For each term of the first graph with nonzero tag $u_1$, use the reference of that term and the true anchor to determine $t$. Determine $w$ from this tag. A tag can occur in several classes. Now use (4) in that layout with local names $b_0,g,\gamma$ for the slice, quotient bucket and $l$-bit coordinate. Neither the tag nor the reference changes under reordering of the basis. The incoming suffix is $X_1+y\mathbf1_{S_1}$ with (3)–(4) used locally.

Group by $t,w,b_0$ and the entire $\gamma$. The next scheduled key includes all four and the assigned slot. By (17) and (2) at most $S(2\ell)$ positions $g$ qualify per group, including the same conclusion using $N_t$ on H. For each such position the reference and hence the tag are determined by the anchor. Assign in lexicographic order with inactive slots as needed. The only inherited positions are now $g$, certain on the correct raw guess. In particular none of $\gamma$ is deferred. On the marked positions of the physical pivot the actual word is $\gamma_H=P_H+(u_1)_H$. Inactivate the entire branch if its weight on $\mathcal H$ differs from $b/2$ by more than $\tau'$, since every array entry there vanishes before the next projection.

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
The mask tests individual positions. Tag zero cancels the incoming term. For each other tag take its width from §3.2 and fix just the retained prefix of the resulting pivot in storage order, passing the rest to the next bucket. Deferred bits all lie in the fresh window. Indeed $k_{t,w}\le D'\le\ell/2$, $g_2<1/4$ and consecutive later caps sum to at most one. In particular $d_*\le m$. The prior inherited positions are now all fixed. For each width and retained prefix take $2(h+1)^{16} S(h)$ slots per parent in lexicographic tag order, enough by property 2 at the real mask $Y_P$ and offset $X_P+Y_P$.

Schedule every table, width from its public grid, permutation, fixed-prefix value and slot at all depths, including the optional projection. A scheduled prefix key contains the initial layout, table and slice, then each prior width, layout choice, retained coordinate value and slot, including all ancestor slots. It excludes the unsent tags, activity flags and guesses. Each scheduled graph uses one matrix draw shared by all raw guesses that reach this key. Only actual branches and their selected orders are active, with other slots and all their descendants inactive. For the selected physical orientation the first projection of only the chosen window is active at that path point. For other orientations or windows run the entire local schedule with zero coefficients. The positions of fixed coordinates are determined by the layout histories and already fixed prefix values. A deferred position acquires its final value only when subsequently fixed or completed.

**Raw lists.** Side 2 uses the raw array on $h$ bits. Guess the first table and nonzero tag $u_1$, compute the ordinary zero count $w$ of $G_o u_1$ and use the corresponding width before guessing $(b_0,g,\gamma)$. Include the resulting $w$ in the scheduled prefix key. For every guess form $P=Z_t(b_0,g)+R'(\gamma+u_1)$ in local notation. Require its public $(J_0,U,P)$ count test of §3.1. The equality for the true tag in (4) uses the private anchor and is never a test on guesses. Apply the same physical prefix slab test to the guessed $\gamma$. These tests include every needed first correction. Compute $X_1=r+E U_t(b_0,g)+D_0u_1$ and $S_1$ by (3)–(4) with the guessed inputs, writing $U_t$ for the quotient change of basis to distinguish it from the displacement pattern, and use the resulting width, prefix and inherited bits. Guess all slot indices. At later stages use the order and matrix choices computed from the guessed history. Loop over nonzero $v$, computing its width and profile and using $Z(v)=\{i:(Jv)_i=0\}$. In the pivot enumerate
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

In the mixed ranges the fresh part of the stage-2 pivot starts with exactly $\lfloor b/2\rfloor$ special positions. In index order prefer those with $\gamma_i=0$ and fill in order from the others if needed. For a passing prefix this changes at most $\tau'+1=o(h)$ selections from the zero set. Fill the rest of the fresh pivot by the minimum-window rule among ordinary positions, with trailing rotation on that window alone. All deferrals are then ordinary because $1-1/2-\xi_s/2=1/4>g_2$. The remaining space is the unselected special positions in order and then the ordinary complement in cyclic order. Apply the next change on this whole remaining space.

Selection is fixed by the stored slice's $\gamma_{\mathcal H}$ in every scheduled prefix, also for the extension to failing prefixes. A raw guess can compute the same layout from its guessed prefix. At fixed widths and mesh choices the children partition each parent slice, so this variation adds no factor to persistent space.

### 3.3.2. A choice between groups of two and four

Use this part in ranges A and B. After the stage-2 pivot is chosen let $n$ be the length of the remaining fresh positions and $u$ their uncertainty before this step's masking. Here $n$ is a local length. Let $I$ be the $d=k_{t,w}$ inherited positions of this pivot, in storage order. Their complete output is $q_I=X_I+v_I$ because the inherited word is certain. They will all be fixed at this step.

**Allocation.** Use the following constants.
~~~
range g_c     r2       r4       s2      s4
A     .7753   .05699   .09769   .2176   .56705
B     .7623   .054115  .09272   .22002  .57903
~~~
Here the columns s2 and s4 denote $\sigma_2,\sigma_4$, separate from the amounts of uncertainty in the rate proof. Use nonnegative counts $k_2,k_4$ of groups of the two sizes, each a multiple of $\lceil h/Q_0\rceil$. With $y=u/n$, maximize
$$
 y(r_2k_2+r_4k_4),\qquad
 k_2+k_4\le g_c\ell,\qquad y(\sigma_2 k_2+\sigma_4 k_4)\le d . \tag{17a}
$$
At $u=0$ take zero counts. A finite grid and rational comparisons suffice. Select a cyclic block of length $2k_2$ in the remaining positions and then one of length $4k_4$ in the complement, using the induced order there. At each step minimize the absolute difference between its uncertainty count and its length times the current fraction. Use the same $Q_0$ mesh of starting positions as in §3.3. The count has the desired mean over all starts, changes by at most one per shift, and the mesh displaces a start by at most $h/Q_0+1$. Thus for each block the count differs from $j k_j y$ by at most $3h/Q_0+O(1)$ for $j=2,4$, including the change in the second fraction. In fact that change costs at most $(h/Q_0+2)4k_4/(n-2k_2)$ in count and $4k_4\le n-2k_2$. Writing $n_q=n-2k_2-4k_4$, there is room since
$$
 n_q\ge h-(2+4g_c)\ell>.63h.
$$
Divide each block consecutively into its groups. Use the empty layout for zero counts.

**Symbols.** Put $m_c=k_2+3k_4$. For each $(k_2,k_4,d)$ use a single binary $m_c$ by $d$ matrix $M$ chosen below. Read $Mx$ as one bit per pair and three bits per quartet. A group uses the corresponding symbols $x$ of $M X_I$ and $z$ of $M v_I$. Its public selection for the next pivot is
$$
 s((M q_I)_{\rm group})+o=s(x+z)+o .
$$
Here $o$ is a scheduled translation on member labels, a bit for pairs and two bits for quartets. Addition on integer labels always means bitwise exclusive or at the indicated width. Within the group call the member at $s(x)+o$ the origin. Only the mask assignment needs $x$. For a pair use the identity map $s$. For a quartet use the map on three-bit integers with
$$
 s^{-1}(0)=\{0,1\},\quad s^{-1}(1)=\{2,4\},\quad
 s^{-1}(2)=\{3,6\},\quad s^{-1}(3)=\{5,7\}.
$$

For each size separately choose a translation on an initial segment of its groups and another on the remainder to minimize the discrepancy between the number of uncertain origins and $1/j$ times the uncertainty in that block. Schedule every pair of translations and every switch index $\lfloor i k_j/Q_0\rfloor$ for $0\le i\le Q_0$. The average over constant translations is the target. Use a minimizing and a maximizing count as the two endpoints, moving the switch one group at a time. The count changes by at most one at a time. Thus the mesh incurs at most $h/Q_0+2$ discrepancy. The block, translations and counts are chosen on the entering history before drawing the current random graph matrix. On the raw side they can be computed at each guess. They require only a constant number of scheduled choices.

On all already certain rows use zero. Give uncertain origins free rows of $G$. For an uncertain nonorigin of a pair use the row returning $z$. In each quartet prescribe the following rows for the nonorigins. For a label $j\ne s(x)$, the member numbered $j+o$ uses $L_{x,j}\cdot z$ as its mask test bit. These are linear functions of $v$ for the given input $X_I$. The three row labels are in increasing order of $j$ with $s(x)$ omitted.
~~~
x   s(x)   L1   L2   L3
0   0      7    5    1
1   0      1    7    5
2   1      2    5    4
3   2      6    1    4
4   1      4    2    5
5   3      6    7    2
6   2      4    6    1
7   3      2    6    7
~~~
Three facts about this table use the formal tests also at already certain positions. At each $x$ the three forms are independent. If $s(x+z)=j\ne s(x)$, its own test is one. The two values of $z$ giving the origin produce three zeros and three ones respectively. One can verify all three facts by the following finite check, where a dot product is the parity of a bitwise intersection.
~~~
for x = 0,...,7:
    J = increasing list of labels other than s(x)
    for z = 0,...,7:
        w[z] = triple of dot products of the row at x with z
        if s(x xor z) differs from s(x):
            check w[z] has bit 1 at the column of s(x xor z) in J
    check all eight w[z] are distinct
    check the two w[z] with s(x xor z) = s(x) are 000 and 111
~~~
In particular a selected nonorigin in either size is always certain after (5).

Write $d_2$ for the stage-2 deferred width. In stage 3 use the inherited positions first, followed by the $k_2+k_4$ selected members, first from the pairs then the quartets, then an ordinary minimum window of length $\ell-d_2-k_2-k_4$ on the $n_q$ outside positions. Use the trailing rotation only on this window. It contains every deferred position of stage 3 because $g_2+g_3+g_c=1$. Use the complementary group members in induced order, then the ordinary complementary cyclic order, as the remaining fresh positions. All pivot and remaining fresh uncertainties now use the basic stage-3 rule.

**Common controls.** For each assignment of group patterns, consisting of $x$ and the uncertainty flags in untranslated label order, classify $m_c$-bit words by joint counts of group size, pattern and symbol $z$. Use a separate table in §2.2 for every nonempty set $T$ of words of a given type for that pattern assignment. Require
$$
 2^{-d}|\{v_I:M v_I\in T\}|
 \le 2S(h)\max(|T|/2^{m_c},2^{-d}). \tag{K}
$$
Choose the columns of $M$ by §2.2 with dimension bound $h$ on indicator tables of $T$ in the $m_c$-bit random space, with no extra price or deterministic coordinates. Freeze each table after $j=\min(d,m_c-\lceil\log |T|\rceil)$ columns. Its final mean is at most one. Each of the $2^{d-j}$ settings of the remaining bits gives a translate at which the first $j$ columns have at most $S(h)$ preimages. This proves (K), including at $d=0$. The fixed alphabet gives at most $2^{3k_2+7k_4}\operatorname{poly}(h)$ tables, within §2.2's limits. Trying all columns against all arguments costs at most $2^{5k_2+13k_4+o(h)}$ since both loops have length $2^{m_c}$. Here $13g_c e<1$ on both ranges. No rank condition is needed.

**Replacing the stage-2 profile.** The fresh positions outside the groups and the two sets of origins, selected and unselected, supply the free rows of $G$ on their uncertain positions. Use one count of zeros per such set, for three disjoint sets in total. Retain both pivot factors in $Q$, replacing $q(u,w)$ by the product of the three respective binomial masses. Use this new $Q$ in the largest-width test, computing the sets for the current tag. The control type in (K) is recorded for counting only. It determines all group counts needed for the free-row sizes and the numbers of surviving uncertain nonorigins. These additional data do not change when testing a different width at this tag.

For property 2 note the following order of the construction. The matrix $M$ and the entering pattern are fixed. For the load tables try all $2^d$ possible inherited inputs $v_I$ of the control map. Each specifies a partition of the free rows, independent of the free matrix columns. Include in §3.2 all the corresponding indicators with the three counts for this partition. Only the free rows enter these tables in place of the fresh rows in that argument. Their effective columns remain uniform under a uniform trial, so the mean is bounded with the product of the three masses used in the new $Q$. Indeed under uniform free outputs the three counts concern disjoint positions. On a fixed retained output and offset, $\Lambda_I=0$ means $v_I$ is determined, so use just the tables and the admissible profiles for that one input when bounding the actual extensions. There are at most $(h+1)^5$ choices of the tested counts. The earlier factor of two for the last deferred tag bit and the load bound suffice, within the stated slot cap. In particular there is no multiplicative $2^d$ on this number of slots.

For property 1 record the five counts and the control type. Let $Q_c$ be its exact control-type probability under $M v_I$ for uniform $v_I$. Compute this probability by counting inputs. Omit zero masses. Require at most
$$
 \operatorname{poly}(h)\,2^\ell Q Q_c
$$
nonzero tags for each enlarged profile and trial width. To prove this, fix $J$ and any nonzero tag. Free rows of $G$ give independent fair bits under random choice, and the partition into tested sets is determined given $v_I$ and the entering pattern. After this average enlarge to all tags with the same conditional probabilities. In reverse order all fresh pivot positions precede $I$. An uncertain pivot position must be fresh, so the tested part of $Jv$ is independent of $v_I$ under unrestricted uniform tags. It is uniform up to the possible forced zero. Thus the expected count is at most $2^{\ell+1}Q Q_c$. Sum ratios to $2^\ell Q Q_c$ over positive profiles and widths, dividing by twice the number of summands, to obtain an additional price with initial mean at most one in §2.2. For a given tag at any column step the control data are fixed and the pending row tests are independent fixed or fair bits. Thus the conditional binomial probabilities with known offsets can be computed as before. This proves the desired simultaneous counts.

In addition to §3.2 the load calculation tries the $2^d$ inherited inputs. At each actual use the number of deterministic slices times tables remains below $2^{2h}$ eventually, since the earlier exponent for these indices is at most $\ell$ plus logarithmic terms before adding $d\le\ell/2$. One may tabulate separate matrices for all $2^{2k_2+4k_4}$ block flag patterns and $2^d$ known words $X_I$. Use the free rows outside the groups in order, so only their number matters. Count control inputs once per pattern before minimizing. The translations come from a constant schedule. Total work fits
$$
 2^{2h+2\ell+2k_2+4k_4+2d+o(h)}\le 2^{3h+o(h)}
$$
since $2+(2+4g_c+1.5)e<3$ in either mixed range. All matrices and choices are independent of the database.

In (5) use the assigned mask rows on all group members. The raw side at every guessed tag can determine the selection $s(x+z)+o$ and all updated uncertainty sets, also on its inaccurate guesses. The graph side schedules all counts, mesh choices and fixed prefixes, using $s((M q_I)_{\rm group})+o$ and never needing $X_I$. For each scheduled visit the graph-side addressing rule uses the public widths, counts, layout and mesh indices of that visit, the fixed prefix values (including $\gamma_H,q_I$), and its current graph slope. The actual control inputs, uncertainty flags and unexposed tag can determine activity and the slope translation, but never remove visits or change their stored dictionaries. As in §3.3.1, the next permutation is fixed on each stored prefix slice. An order can depend on the prefix without increasing the number of cells. All matrices $D$ are drawn independently per scheduled prefix, after determining entering choices for that projection on an actual branch. Inactive graph copies have their usual uniform draws.

### 3.3.3. Privacy and dictionary size

The first graph is uniform given $y$ by the triangular affine bijection on $(E,D_0)$ in (3). Its second block $\Delta$ determines $D_0$ after removing $\operatorname{diag}(y)G$. The first block then determines $E$ after removing $\Delta M_a$. At every later prefix, given all earlier coins and the target, $D\mapsto BL^{-1}$ is a bijection, so the entire stage uses independent uniform graph matrices even when activity, stopping, $G,J$ and order choices depend on the true branch. Inactive first projections may draw a uniform graph and independent uniform raw-side seeds. On side 2 the joint initial seeds $(r,E,D_0)$ are independent uniform because $r$ is uniform given $E,D_0$. The whole raw enumeration is determined by those seeds, public data and all the independent $D$'s. A guessed history computes everything it needs, including stopping, without true discrepancy values. Both marginal list laws therefore hold jointly across all scheduled prefixes, including dummies and repeated visits. Only the privately chosen correction needs to satisfy (H). No valid target has to be found for a dummy.

Every first projection can use its own full Walsh dictionary for the fixed window. For fixed layout and width choices with remaining domain length $N+d$, there are $2^{h-N-d}$ fixed slices and $2^{N+d-\ell}$ graph reads each, before slot factors. Each slice uses one full transform shared across slots, masks and classes of a given width. In particular the directions freed within the original pivot at stage 2 are precisely the first $k_{t,w}$ quotient directions. They and their bases are fixed by the lengths independently of $U$. This is why there is no factor for the number of public displacement patterns in storage. The first graph itself uses $2^{h-\ell}$ entries. There are constantly many width and layout histories, polynomially many count tables and $2^{o(h)}$ slot factors at bounded depth. Thus side 1 uses $2^{(1-e)h+o(h)}$ reads, and there are only $O(2^h)$ stored cells per side per split.

The remaining list bounds and the comparison with (8) are proved in `rates.md`.
