# Section 3. Physical partitions and three further projections

This file describes the split in §3 of proof.md. The rates and their certificate follow in rates.md. The graph schedule includes the padding of §3.3.3 on every visit. As in §1 use the whole-size fallback on failure of any required public comparison, construction or eventual capacity. Dummy visits always remain scheduled.

## 3.1. Supported arrays and the hidden pivot

Write $h$ for the root hidden length. In this file $e$ denotes the hidden grid point $w$ of §3, not the root start. Put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$, for $0<e\le0.195$. The hidden input has exactly $h$ bits of address. The first physical half $J$ forms the first $d$ of these bits by §4. Within that half take the selected cyclic window $T$ of length $\ell$ as local pivot, complementing its bits. The other $h-\ell$ positions in order form the fresh suffix. The local target pivot is $a=\mathbf 1+\zeta_T$ and the local pattern $U$ is the restriction of the predictor in §4 to $T$. The raw side has this pattern for its own schedule. The graph side can operate without it.

Use the ranges
$$
 \mathrm A:\ (0,.063104],\qquad
 \mathrm B:\ (.063104,.07427],\qquad
 \mathrm H:\ (.07427,.195].
$$
In A and B, called mixed, screen the local anchor on just the §2.1 slab $||a|-d'|\le\tau'$. The construction in §3.2.1 covers every such anchor. In H apply the basic §2.1 procedure without root terms to obtain $R',Z'$ and screen on the successful local slab anchors. All screening sets have fraction $1-o(1)$ of the respective uniform cubes. In each case the array is zero on failed local labels by §4 of proof.md, even after any linear combinations in the other factors. These are exactly the support and target hypotheses needed in §2.3.

Throughout this file the pattern is a parameter for generating a raw list. The target of an active split also satisfies
$$
 y_1(2\Pr[A=U]-1)+b_0+(\widetilde b_1-b_0)\Pr[U=1]\ \ge\ V_*-10^{-10}, \tag{H}
$$
using the constants of §§3 and 4. Probabilities in (H) use a uniformly sampled position in $T$, with $A$ the bit of $a$ there and $U$ used also for the corresponding pattern bit. The predictor and maximizing window in §4 give (H). The support condition on other array entries only concerns the applicable screening tests. They need not satisfy (H).

Use $A,U,P$ both for local words (with $A=a$) and their bits at a uniformly sampled position. Here $P$ is the reference in (3), a superset of $A$. On empirical laws write $H(X\mid Y)$ for conditional entropy, the average of the entropies of $X$ at each value of $Y$, with zero contribution for missing values. Use
$$
 2^{mH(j/m)}/(m+1)\le\binom mj\le2^{mH(j/m)}
$$
for $0\le j\le m$, $m>0$, by comparing the modal mass of the binomial law of mean $j$ with $1/(m+1)$ and 1. Use $\binom00=1$.

## 3.2. Tags of a given profile

Use three mandatory projections and an optional fourth. In the first projection the tag length is $l=h'$ and its mask has $h-\ell$ fresh rows, as detailed in §§3.2.1–3.2.2. For stages 2,3,4 take $l=\ell$. The following is the basic rule there. The mixed ranges refine stage 2 in §3.3.2. Write $u$ for the number of uncertain fresh positions outside the current pivot. An uncertainty set need only contain the possible discrepancy positions. Use a binary $u$ by $l$ matrix $G$ on a nonzero tag $v$. At stages 2,3,4 use **reverse storage order** for the algebra of pivot bits, so the trailing $d_*$ bits to be deferred in storage come first in this order. Use a strictly lower triangular $l$ by $l$ matrix $J$ in algebra order with unit subdiagonal. Its remaining entries below the diagonal are free. Thus $Jv$ under an unrestricted uniform $v$ is uniform except for its first coordinate forced zero. Use the corresponding permutations back to storage order in the actual maps.

Let $\mathcal A$ be the uncertainty set on the pivot, and consider grid widths $d_*$ that are multiples of $\lceil h/Q_0\rceil$ up through $\lfloor g_j\ell\rfloor$ at stage $j=2,3,4$, using
$$
 (g_2,g_3,g_4)=
 \begin{cases}
 (.12229,.12229,0)&\mathrm A,\\
 (.12747,.12747,0)&\mathrm B,\\
 (0,0,0)&\mathrm H .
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

For the basic rule, at each pattern $\mathcal A$ and size $u$ construct one deterministic choice with the following properties at all widths. In the mixed second step §3.3.2 replaces property 1 by (F1) and proves property 2 for the modified tests.

1. At each width and count triple there are at most $4(h+1)^4 2^l Q$ nonzero tags with that triple.
2. Fix the retained pivot outputs of $v+\Lambda Jv$ with a diagonal binary $\Lambda$. At most $S(h)\cdot2(h+1)^{8192}$ nonzero tags having selected this width are possible. The bound is uniform over offsets and masks. In stage 2 we require and use it only for masks zero on the inherited positions.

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

### 3.2.1. A physical partition for the first correction in A and B

Use this rule for $0<e\le .063104$ and $.063104<e\le .07427$. Put
$$
 \ell=2d',\quad l=h',\quad b_s=2/5,\quad b=\lfloor b_s\ell\rfloor,\quad
 \eta_0=2^{-65},\quad L'_0=\lceil d'/2^{40}\rceil .
$$
Write $A$ for the anchor, $U$ for the raw side's pattern, and $\mathcal Q$ for the ordinary slab $||q|-\ell/2|\le\tau'$. By §3.1 the array vanishes outside this slab. Use the local checks $T_A^0$ of §2.1 for every $A\in\mathcal Q$. Rank success will be required only at the anchor of an active first projection.

**Partitions.** Each partition assigns every $q\in\mathcal Q$ one label $L$, a $b$-subset of $Z(q)=\{i:q_i=0\}$. We construct a constant number of partitions such that for each $q$ and every coloring of $Z(q)$ in six colors, some partition's assigned label satisfies
$$
 \big||L\cap C|-2b_s |C|\big|\le\eta_0\ell
 \quad\text{for every color class }C. \tag{15a}
$$
The colors are used to prove coverage and choose an active copy. Looking up a label in one partition uses just $q$.

A uniform $b$-subset of $[\ell]$ hits $q$ (lies in $Z(q)$) with probability at least
$$
 p_{\min}=\binom{\ell/2-\tau'}b\Big/\binom\ell b.
$$
Given a hit, $X=|L\cap C|$ has mean $bp$ for $p=|C|/|Z(q)|$, within $2\tau'+1$ of $2b_s|C|$. Check $b\le\ell/2-\tau'$ and $2\tau'+1\le\eta_0\ell/2$. Conditional on a hit,
$\mathbb E(1+t)^X\le(1+pt)^b$ for $t>0$ by expanding over ordered draws, since the chance any $j$ specified draws all have the color is at most $p^j$. At $t=\eta_0/4$, using $\ln(1+t)\ge t-t^2/2$, the upper tail at $bp+\eta_0\ell/2$ is at most
$$
 \exp(-t\eta_0\ell/2+(bp+\eta_0\ell/2)t^2/2)\le\exp(-\eta_0^2\ell/16).
$$
Use the complement for the lower tail. Set $\nu_0=\lfloor\eta_0^2\ell/32\rfloor$, $\lambda_0=2^{-\nu_0}$ and $T_{\rm cov}=\lceil640/\eta_0^2\rceil$. Check $12\le2^{\nu_0}$ and $12^\ell(2\lambda_0)^{T_{\rm cov}}<1$. Then (15a) fails conditionally with probability at most $12\cdot2^{-2\nu_0}\le\lambda_0$ by a union bound. The checks pass eventually since $\tau'=o(\ell)$ and $T_{\rm cov}(\nu_0-1)/\ell\to20>\log 12$.

Initially require coverage of all pairs of a slab word and a coloring, at most $12^\ell$ pairs. Begin each partition with every word unassigned and $B_q$ remaining requirements at $q$. For each label hitting an unassigned $q$ let $F_q(L)$ count those requirements failing (15a). While the sum $B$ of $B_q$ on unassigned words is positive, maximize
$$
 \sum_{q\ \mathrm{unassigned},\ L\subseteq Z(q)}(2\lambda_0 B_q-F_q(L))
$$
over all labels and assign every unassigned hit to the maximizer. For each unassigned word the expected summand conditional on a hit is at least $\lambda_0 B_q$. The mean objective is therefore at least $\lambda_0 p_{\min} B$. Thus we assign at least $p_{\min} B/2$ weight and at most a $2\lambda_0$ fraction of that assigned weight fails. After $O((\ell+1)/p_{\min})$ steps the unassigned weight is zero by geometric decrease and integrality. Finish the partition by repeatedly maximizing the number of unassigned hits, which takes the same order of steps by averaging. Carry forward only failed requirements. Within $T_{\rm cov}$ partitions none remain since their number is an integer below one. Repeat the first partition if needed to fill the schedule. Exact counts and dyadics suffice. Even $2^\ell$ steps per partition, $2^\ell$ trial labels per step and a scan of all requirements per trial cost at most $2^{6\ell+o(h)}$ bit operations.

**Padding.** Let $K_{\rm lab}$ be the maximum number of nonempty labels in one partition and put $c_*=\ell-\lceil\log K_{\rm lab}\rceil$. Then
$$
 c_*=D_s\ell+o(\ell),\qquad
 D_s=(1-b_s)H(1/(2-2b_s))=1-H(b_s)+\tfrac12 H(2b_s)<2/5.
$$
The equality follows by expanding entropy, the inequality from $6^6<16\cdot5^5$. Indeed $p_{\min}=2^{-(1-D_s)\ell+o(\ell)}$ by the binomial bounds, giving the upper bound on $K_{\rm lab}$. Each label holds at most $\sum_{|j-\ell/2|\le\tau'}\binom{\ell-b}{j}=2^{D_s\ell+o(\ell)}$ words since its positions are zero. The slab holds $(1-o(1))2^\ell$ words by Chebyshev, giving the matching lower bound.

In each partition cut each nonempty label in lexicographic order into chunks of $2^{c_*}$ words, padding its last chunk with zero entries at every suffix. The total padded size per partition before suffixes is at most
$$
 |\mathcal Q|+K_{\rm lab}2^{c_*}\le2^{\ell+1}.
$$
Use $c_*$-bit indices within chunks. Each chunk belongs to a single label.

**Matrices and classes.** For each $U$ prepare at most $\ell+1$ candidates, each with
$$
 G=\begin{pmatrix}R'\\G_o\end{pmatrix},\qquad R'\in\mathbb F_2^{\ell\times l},
 \qquad G_o\in\mathbb F_2^{(h-2\ell)\times l}.
$$
Thus the first $\ell$ fresh rows correspond to the physical pivot in order. For a first tag $v$ write $W=R'v$, $w=\#\{i:(G_o v)_i=0\}$ and $Q_o=2^{-(h-2\ell)}\binom{h-2\ell}w$. In a first correction the physical pivot is $q=P+W$ with $P\in\mathcal G_A$, hence $P\ge A$. On $Z(q)$ we have $W=P$, so $(A,U,P,W)$ has only six possible colors there. Put $J_0=\mathbf1_L$ and $\mathcal H=L,\ \mathcal O=[\ell]\setminus L$.

Use the full joint count table $t$ of $(A,U,P,W,J_0)$ and record $w$ separately. Schedule all tables with the given $U$ margin, $b$ selected positions, $A,P+W$ in the slab, $P\ge A$, $P=W$ on $\mathcal H$, (H) and (15a) for these six colors. Here (15a) compares each selected count to $2b_s$ times its count on the entire zero set. All tests use only counts. There are polynomially many tables. We may omit (H) only when constructing the universal public matrices and bases. Every scheduled raw or potentially active table must pass (H). There are extra graph dummies as in §3.3.3. Write $n^J$ for counts within a part $J$, suppressing the superscript for global counts. Define
$$
 \begin{aligned}
 Q_U&=2^{-\ell}\prod_j\binom{n_{U=j}}{n_{U=j,W=1}},\\
 M_H&=\prod_{i,j}\binom{n^{\mathcal H}_{A=i,U=j}}{n^{\mathcal H}_{A=i,U=j,P=1}},\\
 M_O&=\prod_{i,j}\binom{n^{\mathcal O}_{A=i,U=j}}{n^{\mathcal O}_{A=i,U=j,W=1}},\\
 M'_O&=\prod_{i,j,k}\binom{n^{\mathcal O}_{A=i,U=j,W=k}}{n^{\mathcal O}_{A=i,U=j,W=k,P=1}} .
 \end{aligned}
$$
Indices in the products range over bits. Let $\sigma$ denote the global $(U,W)$ counts, $N_{\rm prof}$ the number of pairs $(\sigma,w)$ allowed by the $U$ margin and tail length, and $N_{\sigma,w}$ the number of nonzero tags of this profile for a fixed candidate. Require
$$
 N_{\sigma,w}\le 8N_{\rm prof}\,2^l Q_U Q_o . \tag{S'}
$$
Separately, fix any used label $L$, slab anchor $A$, table consistent with the actual $(A,U,J_0)$ counts, and tail count $w$. Require at most
$$
 S(h)\max(1,2^{l-\ell}M_H M_O Q_o) \tag{16'}
$$
tags with the specified $(A,U,P=W)$ counts on $\mathcal H$, $(A,U,W)$ counts on $\mathcal O$ and tail count. For fixed $A,U,L$ these tests use only $Gv$.

Start with all slab anchors uncovered. While any remain, construct a candidate using §2.2 with bound $h$, random space of dimension $h-\ell$ and no deterministic coordinates. Begin one table per (16') with the indicator of those tests on the output word. Its density is $2^{-\ell}M_H M_O Q_o$ by the disjoint groups of positions. Double on every column of $G$. The final load at zero counts the required tags, even including the zero tag if it passes. Its mean over offsets is $2^{l-\ell}M_H M_O Q_o$. The general mean bound proves (16').

In the same column choices include the conditional mean of the price
$$
 8\mathbf1_{\operatorname{rank} R'<l}
 +8\operatorname{avg}_{A\ \mathrm{uncovered}}
   \#\{x\ne0:x^\top T_A^0R'=0\}
 +\frac1{4N_{\rm prof}}\sum_{\sigma,w}\frac{N_{\sigma,w}}{2^l Q_U Q_o}.
$$
Under uniform independent columns the initial mean is at most $8(2^{l-\ell}+2^{h'_0-l})+1/4$, eventually below one by §2.1. Each nonzero tag has uniform output under this initial trial law, so $\mathbb E N_{\sigma,w}=(2^l-1)Q_UQ_o$. Conditional on a column prefix, its output remains uniform if any future column participates and is fixed otherwise. Use the prefix rank formulas of §2.1 for the first two terms. There are polynomially many distinct profile denominators, so all comparisons have polynomial bit cost per summed term. The final price at most two gives (S'), full column rank of $R'$ and full row rank of $T_A^0 R'$ at all but at most a quarter of the uncovered anchors. Remove the successes. Starting with at most $2^\ell$ anchors gives coverage within $\ell+1$ candidates. Test coverage publicly. Complete $T_A$ at each success and fix a common complement $Z'$ for that candidate as in §2.1. The fiber contains no other slab word, regardless of the other anchors' ranks for this candidate.

There are at most $2^{2\ell}\operatorname{poly}(h)$ load tables per invocation from labels and anchors, within §2.2. Including all $2^\ell$ patterns $U$, trial columns and arguments each ranging over $2^{h-\ell}$ words, preparation costs $2^{2h+\ell+o(h)}$ at most. This covers the rank and tag loops as well.

**Common buckets.** In a fixed partition and chunk form a set of real indices for each $U$, candidate, successful $A$, $t,w$. Include every $q$ in the chunk whose tag and reference
$$
 v=(T_A R')^{-1}T_A(q+A),\qquad P=q+R'v
$$
have $v\ne0$ and the prescribed counts. These are the unique values in (3) at that physical $q$. No priority among partitions is needed in these sets. For each tag in (16'), $W$ is fixed, hence so is $P_{\mathcal H}$, and $P_{\mathcal O}$ has at most $M'_O$ possibilities. The set size is thus at most
$$
 B_{t,w}=S(h)M'_O\max(1,2^{l-\ell}M_H M_O Q_o). \tag{17'}
$$
Choose
$$
 k=k_{t,w}=L'_0\left\lfloor
  \frac{\max(0,c_*-\lceil\log B_{t,w}\rceil)}{L'_0}
 \right\rfloor
$$
by dyadic comparisons. There are constantly many widths. For each chunk choose one ordered basis on the $c_*$-bit indices for **all** these sets by §2.2 with bound $2\ell$. Start with their indicators and double along successively chosen linearly independent directions, freezing each table when its own $k$ directions are complete. At positive width $2^kB_{t,w}\le 2^{c_*}$, and at zero width the initial density already suffices. Every coset of the first $k$ directions therefore meets its set at most $S(2\ell)$ times. Use the other basis coordinates as fixed prefix, and the first $k$ as inherited bits $g$. There are at most $2^{2\ell}\operatorname{poly}(h)$ sets per chunk, within the lemma's limits since $\ell/h$ stays bounded away from zero on the finite positive grid. Even allowing $2^\ell$ chunks per partition, $2^\ell$ trials and $2^\ell$ arguments per step costs $2^{5\ell+o(h)}$, including set construction by scanning indices. All the public costs above fit $2^{3h+o(h)}$ on both ranges.

**Using the buckets.** Schedule each candidate for the given $U$ with its own first graph and seeds. Activate only the first success at the true anchor. Use (3) with fresh uniform $D_0$, putting the graph on side 1. The first Walsh dictionary uses physical coordinates, mapping a pivot frequency of the graph by $[Z'\mid R']^{-\top}$. In (3) a zero tag puts $q$ in $\mathcal G_A$, so the only possible contribution there is the target. On an active graph skip zero-valued terms outside $\mathcal Q$ in the corrections. At each remaining nonzero tag term take the first partition passing (15a) on its true colors, then its assigned label and chunk, $t,w$, width and fixed prefix. Include the candidate, partition, label, chunk, $t,w$, width and prefix in the scheduled key. Schedule every such key, including every fixed prefix at its width. Assign terms by lexicographic $q$ to $S(2\ell)$ slots per key, appending the slot to the key. This suffices by uniqueness of the tag and the common bucket bound. All unused copies and descendants are inactive.

On the raw side guess candidate, partition, scheduled $t$, nonzero $v$ and whole physical $q$. Compute $W,w,P=q+W$ and require $q\in\mathcal Q$. Look up the unique assigned label and chunk in that partition. Test the prescribed $(U,P,W,J_0)$ counts. Never test the true tag equation, anchor success or partition priority on guesses. Before computing the new bucket coordinates, recover $(q_0,q_1)=[Z'\mid R']^{-1}q$ and use $X_1=r+E q_0+D_0v$ and the zero mask of $Gv$ in (3). Use the computed $w$ for the table's tail count. Compute the width, prefix and $g$, and guess every slot. These rules include each true history. For each $v$, the map $q\mapsto P$ is bijective before filtering. Its global $(U,P,W)$ count test alone leaves at most $2^{\ell H(P\mid U,W)}$ choices by the binomial bound. Thus the bound per candidate, partition and $t,w$ before slots is $8N_{\rm prof}2^l Q_U Q_o\,2^{\ell H(P\mid U,W)}$ by (S'). Each $q$ determined its own label in this partition. Even before filtering there are only $2^{\ell+l+o(h)}$ initial trials.

Pass $g$ as certain inherited positions. The $b$ fresh positions indexed by $L$ are all selected for the second pivot, uncertain exactly at $W_i=P_i=0$. Use the minimum-window rule for $\ell-k-b$ ordinary positions on the $h-2\ell$ tail alone. That whole tail has $w$ uncertain positions. All $\ell-b$ positions indexed by $\mathcal O$ remain outside that pivot, with $\#\{i\in\mathcal O:W_i=0\}$ uncertain among them. Check $c_*\le2\ell/5$, eventually true since $D_s<2/5$. Thus $\ell-k-b\ge\ell/5$, enough for every stage-2 deferral. The tail has room since $h\ge3\ell$.

All later graphs act on the padded reindexed array. The correspondence between indices and physical words may be nonlinear. No relation between physical words at different indices is used. At final raw emission invert the chunk map at the **final** $g$, possibly changed by later projections. For a pad emit a fixed raw address with coefficient zero. The initial point of each correction has the same value under reindexing, and each later identity holds on the whole new slice, including its zeros. At fixed partition and width the chunks and prefixes partition at most $2^{h+1}$ cells after adjoining suffixes. Their layout and selected $L$ are independent of $U$, candidate and counts once the chunk is fixed. All of those schedules share dictionaries. Forward and inverse maps can be transient public tables.

### 3.2.2. The first projection in H

Here $l=h'$, $D'=\ell-l$. Use (3) with fresh uniform $D_0$ and a single matrix $G$ of size $(h-\ell)$ by $l$. Require at most $(h+1)2^l q(h-\ell,w)$ nonzero tags $v$ with $w$ zeros of $Gv$ for each $w$. For a uniform matrix the expectation meets the same bound without the factor $h+1$. Minimize the conditional mean of the sum of counts divided by $2^l q(h-\ell,w)$, trying each column as in §3.2.1. The initial sum of expectations is at most $h+1$ and work fits $2^{2h+o(h)}$.

Schedule all tables $t$ of counts of $(A,U,P)$ with the given $U$ margin, anchor slab, $P\ge A$ and (H). For each such table and anchor the set of references in $\mathcal G_A$ has size at most
$$
 M_t=\prod_{j=0,1}\binom{n_{A=0,U=j}}{n_{A=0,U=j,P=1}} .
$$
Use $L'_0=\lceil d'/2^{40}\rceil$ and width
$$
 k=L'_0\left\lfloor\max(0,D'-\lceil\log M_t\rceil)/L'_0\right\rfloor .
$$
Thus (2) or the full quotient bound for $k=0$ applies. Construct one ordered quotient basis across all successful anchors, $U$ and tables as in §2.2 with bound $2\ell$. This uses at most $2^{2\ell}\operatorname{poly}(h)$ sets and $2^{4\ell+o(h)}$ work, even scanning every pivot word per set for the indicators.

In (4) use local names $b_0,g,\gamma$ for the fixed slice, $k$-bit bucket and last $l$ pivot coordinates. Group the true nonzero-tag terms by $t,b_0,\gamma$ and assign $S(2\ell)$ slots as in §3.2.1. Distinct $g$ in this group give distinct references in one coset, so the cap follows from §2.3. Use the fresh suffix of (3) with certain inherited $g$ for stage 2. On the raw side guess the table, nonzero tag, whole pivot in this layout and slot. Require just the proposed $(U,P)$ counts of the reference computed by (4). At a fixed tag this leaves at most $2^{\ell H(P\mid U)}$ pivots by bijectivity before filtering. Use $X$ and the mask of (3) with that guessed pivot, and invert (4)'s pivot coordinates with the final bucket at emission. There are no special positions or groups on H.

## 3.3. Projections, raw enumeration and privacy

Put the window first in a scheduled copy, applying its public complementation. The first graph of either §3.2.1 or §3.2.2 is on side 1 and its raw corrections on side 2. Use the whole graph (1) with positive sign when active. The first projection uses (3) with $G$ fixed by the pattern and public rules of the visit, independent uniform $y,E,D_0$ and its own $r$. The parent key in the mixed ranges includes all the fields specified in §3.2.1, in particular the partition, chunk and prefix.

**Further projections.** At each later step the current unfixed domain consists of the inherited bucket of length $d$ followed by $N$ fresh coordinates. Its point has the form $X+Y$, the known word and a discrepancy confined to specified uncertainty sets. Initially use zero discrepancy on the inherited bits, and the fields just described on the fresh positions.

Under the basic rule the next pivot contains the inherited bucket and $m=\ell-d$ fresh positions. Among the cyclic windows of that length in the fresh suffix starting at $\lfloor iN/Q_0\rfloor$, $0\le i<Q_0$, minimize the count $a$ of uncertain positions. If $s$ fresh positions are uncertain then $a\le ms/N+h/Q_0$ by averaging, since each position occurs at most $\lceil Q_0m/N\rceil$ times. Order the selected window so every trailing segment of length $D\le m$ has at least $aD/m-h/Q_0-1$ uncertain positions. To do so, subtract the mean from its indicator, rotate past a minimum prefix sum, then reverse. This gives the suffix property without loss. Round the rotation start down to the analogous $Q_0$ grid, which changes a count by at most $m/Q_0+1$. Use the empty order if $m=0$. Leave the other fresh positions in their complementary cyclic order. These choices range over fixed finite families.

Let $P$ denote this pivot and $R$ the remaining fresh positions locally. Here the letters $P,R$ are local to the current map. The set $\mathcal A$ is the uncertain part of $P$. Extend the §3.2 matrix $G$ with $u=s-a$ rows to $R$ by putting those rows in the uncertain positions in order and zeros elsewhere. Use $J,G$ with columns and pivot coordinates changed back to storage order after the reverse convention. For every scheduled prefix draw a fresh independent uniform matrix $D$ of size $|R|$ by $\ell$. All visits to that prefix reuse this same $D$. On a real prefix use
$$
 L=I+\operatorname{diag}(Y_P)J,\quad B=D+\operatorname{diag}(Y_R)G,\quad A_{\rm graph}=BL^{-1}.
$$
On a dummy use $A_{\rm graph}=D$. On side 1 take the graph list (1) at $X+Y$ on the current slice, with sign $(-1)^{j-1}$ for a true projection at stage $j$ and zero coefficients on dummies. The matrix $L$ is unit triangular in algebra order. Before the sign, the projection sums points indexed by pivot increments $Lv$, namely
$$
 X+Y+\binom{L}{B}v
  =X+\binom{v}{Dv}+Y\mathbf1_{\{\binom{J}{G}v=0\}}. \tag{5}
$$
The mask tests individual positions. Tag zero cancels the incoming term. For each other tag take its width from §3.2 and fix just the retained prefix of the resulting pivot in storage order, passing the rest to the next bucket. Use the orders of §§3.3.1–3.3.2 on A and B. They can defer a previously deferred position at stage 3. On H every later width is zero. For each width and retained prefix take $2(h+1)^{8192} S(h)$ slots per parent in lexicographic tag order, enough by property 2 at the real mask $Y_P$ and offset $X_P+Y_P$.

Schedule every table, width from its public grid, permutation, fixed-prefix value and slot at all depths, including the optional projection. A scheduled prefix key contains the initial layout, table and slice, then each prior width, layout choice, retained coordinate value and slot, including all ancestor slots. It excludes the unsent tags, activity flags and guesses. Each scheduled graph uses one matrix draw shared by all raw guesses that reach this key. Only actual branches and their selected orders are active, with other slots and all their descendants inactive. In the fixed first physical half activate only the first graph for the chosen candidate and maximizing window at that path point. Run the remaining candidates and windows with zero coefficients throughout. The positions of fixed coordinates are determined by the layout histories and already fixed prefix values. A deferred position acquires its final value only when subsequently fixed or completed.

**Raw lists.** Use the first guesses of §§3.2.1–3.2.2 on side 2. They give a table, a slice, a known word with an uncertainty set and a slot. Keep the raw dictionary on the original $h$ positions. At later stages use the order and matrix choices computed from the guessed history. Loop over nonzero $v$, computing its width and profile (on the mixed second step first guess the specified control discrepancies of §3.3.2, keeping them in the enumeration below) and using $Z(v)=\{i:(Jv)_i=0\}$. In the pivot enumerate
$$
 q_P=X_P+v+\xi,\qquad\operatorname{supp}\xi\subseteq(\mathcal A\setminus\mathcal B)\cap Z(v).
$$
Retain the prefix of this word. Its trailing bits are the known part of the new inherited bucket with uncertain positions $\mathcal B\cap Z(v)$. The fresh remainder has known part $X_R+Dv$ and uncertainty on the previously uncertain positions of $R$ where $Gv$ vanishes. The discrepancies on both parts are the corresponding restrictions of $Y$ on a true branch. Again guess all child slots. By (5) each necessary continuation has a unique corresponding sequence of true guesses, even when a discrepancy value at an uncertain position is zero.

After stage 3 let $z$ count all residual uncertain positions. Stop when $2^z\le2^\ell(3/2)^z$. Otherwise apply the fourth projection with width zero, then stop. To finish after stage $j$ enumerate all completions of the uncertain bits, undo all coordinate, chunk and basis changes to emit the actual raw address, and use sign $(-1)^j$ on the true completion of a true branch. If the final index is padding, use a fixed address with coefficient zero, even for a true completion. The client sets all other unused coefficients zero, retaining duplicates. In particular use the final, possibly altered, values in the original bucket coordinates. Substituting each signed projection and subtracting its nonzero-tag terms proves the split on the stated supported arrays. The direct cost at this decision is $2^z$. With width zero the fourth stage's profile bound gives at most
$$
 \operatorname{poly}(h)\,2^{\ell}(3/2)^z
$$
before subexponential slot factors. Indeed sum property 1 with weights $2^{w+r}$, using $\sum_iq(a,i)2^i=(3/2)^a$. Thus for any analysis parameter $0\le p\le1$ the conditional cost after stage 3 is at most
$$
 2^{p\ell+\tau z+o(h)},\qquad c=\log(3/2),\quad \tau=1-p(1-c), \tag{6}
$$
by geometric interpolation of the two costs. Neither $p$ nor the price masks below are query coins.

### 3.3.1. Selecting the second pivot

On H use the basic rule. In the mixed ranges write $d=k_{t,w}$. Use all $d$ inherited bits, the special set $L$ and the minimum ordinary window from §3.2.1 with the trailing rotation on just that window. The remaining fresh positions before the permutation of §3.3.2 are the $\ell-b$ positions corresponding to $\mathcal O$ in order, then the tail complement in cyclic order. At fixed widths and mesh choices this partition depends on the stored slice through its label $L$. Its size is independent of the label.

Use the following parameters in §3.3.2. The common cap for stages 2 and 3 is $a=g_2=g_3$ and $\eta=.39$, $\nu=.5$.
~~~
range a       r2      r4      rS      sigma2  sigma4  sigmaS
A     .12229  .059884 .098309 .089585 .218333 .563877 .219903
B     .12747  .058127 .095320 .086757 .219922 .571502 .223133
~~~

### 3.3.2. Selecting one position per group

Use the following in the mixed ranges. We give lengths here in bits, before division by $h$. Let $I$ be the $d$ certain inherited positions at stage 2 and $L$ the selected special positions of §3.3.1. Write $n=h-2\ell+d$ for the number of fresh positions outside this pivot, $u$ for the number of them uncertain and $y=u/n$. We form disjoint groups there and take one member of each into the stage-3 pivot. The selection will be determined by retained outputs of stage 2. This allows the client to correlate the selections with the mask tests while the stored layout needs only the fixed slice.

**Allocation.** Use pairs, quartets and quartets with a fresh control, indexed by $j=2,4,S$ with sizes $b_j=2,4,4$. Use the given constants $a,\eta,\nu,r_j,\sigma_j$. Maximize
$$
 y\sum_j r_j k_j,\qquad
 k=\sum_j k_j\le(1-a)\ell,\qquad
 k_S\le\eta\ell,\qquad y\sum_j\sigma_j k_j\le d \tag{17a}
$$
over nonnegative counts $k_j$ on the $\lceil h/Q_0\rceil$ mesh. Require $k_S=0$ when more than a fraction $\nu$ of $L$ is uncertain. Take all counts zero if $y=0$. Use the minimum cyclic window rule on $L$ to pick $k_S$ distinct controls, assigning them in order to the $S$ groups. This fits eventually since $\eta=.39$. At most $\nu k_S+h/Q_0+1$ are uncertain. Put these immediately after $I$ in storage order, then the remaining positions of $L$ in order and the rotated ordinary window. Its length $\ell-d-|L|$ exceeds $a\ell$ eventually by $d\le .41\ell$, $|L|=.4\ell+o(h)$ and $a\le .128$. In particular all controls are retained at every trial width. After the permutation specified below use consecutive groups in order $2,4,S$, leaving
$$
 n_q=n-2k_2-4k_4-4k_S\ge h-6\ell\ge .55h
$$
positions outside them. Here $\ell\le .075h$ throughout the mixed ranges.

**Control symbols.** For each tuple of counts and $d$ we choose one binary matrix $M$ of size $m_c$ by $d$, with $m_c=k_2+3k_4+2k_S$. Its outputs consist of one, three or two bits respectively per group. For a group let $B$ be its block of rows. On a pivot word $q$ use the symbol $b(q)=Bq_I$ in the first two kinds and $b(q)=(Bq_I,q_t)$ in kind $S$, where $t$ is its own fresh control, the low bit. Use binary integers with addition by exclusive or, and dot products by parity of the bitwise intersection. With members numbered from zero, the selected member is $s_j(b(q))$ for the following lists in argument order.
$$
 s_2=(0,1),\qquad s_4=(0,0,1,2,1,3,2,3),\qquad
 s_S=(0,1,2,1,3,0,2,3).
$$
Let $x=b(X_P)$ be the entering symbol for this group and label each fresh control K if certain, U if uncertain. Neither $x$ nor this status is used by the stored selection.

**Permuting the remaining positions.** The groups already have classes $(j,x,\text{status})$, omitting status off $S$. Take the first permutation from a public family on the $n$ positions such that in each class of size $c$ every flag word $F\in\{0,1\}^{b_j}$ occurs within $h/Q_0$ of
$$
 c\, y^{|F|}(1-y)^{b_j-|F|},
$$
with the continuous convention at $0,1$. Flags are the entering uncertainties in member order. The family has bounded size independent of $h$ and works for every flag string and class assignment.

Here is a uniform construction. Under a random permutation each expected count differs from the display by at most $6c/n\le6$. Indeed up to four draws with replacement agree with sampling without replacement until a repeat, whose probability is at most $6/n$. Expose the permutation one image at a time. The conditional expectations for two next images differ by at most two, by coupling completions by a transposition, which affects at most two groups. The successive differences of the conditional means therefore have absolute value at most two and conditional mean zero. Their conditional exponential moments at $t$ are bounded by $\cosh(2t)\le\exp(2t^2)$ by convexity on $[-2,2]$ and the series. Multiplying these bounds and optimizing Markov's inequality gives two-sided tail $2\exp(-z^2/(8n))$ at distance $z$. Taking $z=h/(2Q_0)$ and summing over the constant number of counts gives failure probability at most $\exp(-h/(64Q_0^2))$ eventually.

There are at most $2^{n+4k}\le 2^{2h}$ inputs of flags and class assignments. Greedily choose each permutation minimizing the conditional expected number of still uncovered inputs it misses, image by image. Conditional averaging shows that each round leaves at most the stated failure fraction of those uncovered at its start. Thus $256Q_0^2$ rounds suffice eventually. Given partial images and a fixed input, all remaining flag words with the prescribed number of ones are equiprobable. Enumerate at most $2^n$ such words and count failures exactly. The possible denominators are binomial coefficients indexed by the number of remaining ones, so even their product has polynomial bit length. The total work is $2^{2n+4k+o(h)}\le 2^{3h+o(h)}$. Check coverage publicly before use. Schedule every family member, independent of the actual flags.

**Mask rows.** In reverse order the stage-2 pivot consists of $M_0=\ell-d-k_S$ other fresh positions, then the fresh controls, then $I$. On its first $M_0$ rows and columns use the strictly lower triangular $J$ of §3.2 with unit subdiagonal. In each control row of $J$ use free entries on these $M_0$ inputs. Set all other entries of $J$ to zero. Thus (5) still holds. A free row of $G$ has all $\ell$ entries free. Use such rows on uncertain positions outside the groups. Throughout, set $G$ rows on certain positions to zero. For uncertain group members prescribe rows as follows.

In kinds $2,4$ set $z=Bv_I$. Give the origin $s_j(x)$ a free row. The remaining member of a pair uses $z$. For a quartet use the three dot products with $z$ in increasing member order omitting the origin, with rows of the following table indexed by $x=0,\ldots,7$.
$$
 (7,5,1),\ (1,7,5),\ (2,5,4),\ (6,1,4),
 (4,2,5),\ (6,7,2),\ (4,6,1),\ (2,6,7).
$$

In kind $S$ use an invertible linear map $T_x$ fixing $1$ and a member permutation $\pi_x$. The triples $(T_x(2),T_x(4),\pi_x(0)\pi_x(1)\pi_x(2)\pi_x(3))$ in order are
~~~
(2,4,0123) (5,3,1032) (2,5,2103) (4,3,1230)
(5,2,3012) (3,4,0321) (3,5,2301) (4,2,3210)
~~~
For $w=T_x^{-1}(Bv_I,v_t)$ use member order $\pi_x(0),\ldots,\pi_x(3)$. For K give the first member a free row and use dot products of $1,3,7$ with $w$ on the others. For U use in order
$$
 7\cdot w+(Jv)_t,\qquad 1\cdot w,\qquad 2\cdot w,\qquad 4\cdot w.
$$
These prescriptions are linear in $v$ even in the first U row, which uses a row of $J$. The table satisfies $s_S(x+T_x w)=\pi_x(s_S(w))$. To check both assertions about $T_x$, for each row tabulate $T_x w$ by adding the images of the set bits of $w=0,\ldots,7$. The eight outputs are distinct and the selector gives the eight images under $\pi_x$ of $0,1,2,1,3,0,2,3$.

**Width and raw guesses.** Given the entering history, choose all these layouts and matrices before the graph draw. At a nonzero tag $v$, let $\zeta$ be the retained discrepancy in (5), zero off the surviving uncertain retained positions. For the actual term use the true values. On the raw side first guess $\zeta_t$ on every surviving U control. Thus $q_I=X_I+v_I$ and $q_t=X_t+v_t+\zeta_t$ are known at every trial width. In particular the selection in kind $S$ is $\pi_x(s_S(w+\zeta_t))$, with $\zeta_t$ added in the low bit. A member is still uncertain precisely when initially uncertain and its own test is zero, even if selected.

A group pattern consists of $(j,x,\text{status},F)$. Form the joint counts of patterns, base symbols $Bv_I$ and, in kind $S$, effective low bits $v_t+\zeta_t$. Call this the full type. For the width test use the product $Q=Q_{\rm free}Q_{\rm pivot}$ of the following binomial masses $q(\text{number tested},\text{number of zeros})$ from §3.2.

1. In $Q_{\rm free}$ test the free rows of $G$ in three sets, those outside the groups, those selected in the groups and those unselected in the groups.
2. In $Q_{\rm pivot}$ test $Jv$ separately on uncertain retained positions other than controls, on uncertain deferred positions, and on each class $g$ of U controls with the same pattern, base symbol and effective low bit. There are at most $8\cdot16\cdot4\cdot2=1024$ such classes.

Take the largest passing width of §3.2. Only the first two pivot sets change with width. Now guess the other retained discrepancies as in §3.3. The actual term is covered, since its initial guesses yield the same free-row and control classes, hence the same width. Write $r$ for the first pivot zero count, $r_g$ for each U zero count and $z_g$ for the number of ones among the corresponding $r_g$ discrepancies. The $z_g$ are recorded for counting alone. The full type and these counts determine the numbers of surviving uncertain prescribed members, selected and unselected. Indeed within a U class the test $(Jv)_t$ and $\zeta_t$ have multiplicities determined by $r_g,z_g$, which together with the class data specify all prescribed outcomes.

At stage 3 put first the $k$ selected members in group order, then a minimum window of length $\ell-k-d_2$ from the $n_q$ outside positions, then the $d_2$ inherited positions from stage 2. Use the trailing rotation of §3.3 separately on the window and on the inherited positions. Leave the unselected members in order followed by the complementary cyclic order outside. All selected members are retained since $\max(d_2,d_3)\le a\ell\le\ell-k$. Positions deferred twice are updated by (5) each time, with their actual address determined on final fixing or completion.

**Common matrix.** For each assignment of group patterns and each nonempty class $T$ of $m_c$-bit words with specified joint counts of pattern and base symbol require
$$
 2^{-d}|\{v_I:Mv_I\in T\}|\le S(h)\max(2^{-d},|T|/2^{m_c}). \tag{K}
$$
Apply §2.2 with bound $h$ to indicators of $T$ in the $m_c$-bit space with no deterministic coordinates. Double with all $d$ columns of $M$. The final mean is $2^d|T|/2^{m_c}$, so the general load bound at zero gives (K) also for $d=0$. The alphabet is fixed. There are at most $2^{3k_2+7k_4+8k_S}\operatorname{poly}(h)$ tables, by counting the pattern bits and possible count vectors. Trying every column against every argument costs $2^{5k_2+13k_4+12k_S+o(h)}$, within $2^{h+o(h)}$ since $\ell\le .075h$.

**Slot bound.** Use the extension construction of §3.2 with just the free rows in place of $G$. For a fixed entering pattern include tables for all $v_I$ and all control outputs $q_t$. Each choice determines the partition of the free rows and of the U tests, independently of the trial columns. For every passing width and tested count vector start with the corresponding indicator. Omit $I$ from the pivot in the extension calculation, absorbing the known contribution from $v_I$ into the free-row offset. For width $d_2>0$ the deferred positions are in the first $M_0$ coordinates in algebra order. For each column $i<d_2$ the pivot entries on all retained rows outside $I$ are free, including the control rows. The forced subdiagonal lies inside the deferred block. The same invertible change of column variables as in §3.2 therefore gives uniform effective columns, regardless of the dependence of prescribed rows on $J$. The disjoint count tests give mean at most $2^{d_2}Q\le1$, including the factor two for the first forced zero.

At a fixed retained output and offset, the mask vanishes on $I$, fixing $v_I$, and the outputs of all controls are fixed. Only that one partition is needed to bound actual extensions. There are at most $(h+1)^{1029}$ tested count vectors, two choices of the last deferred tag bit and load at most $S(h)$ per table. Width zero gives uniqueness by triangularity. Thus $2(h+1)^{8192}S(h)$ slots suffice, with no factor for possible control inputs.

**Counting tags and guesses.** For a specified full type put $Q_c$ equal to its probability for uniform $v_I$ and a separate uniform word of $k_S$ effective low bits. Compute it by enumeration. For each trial width, full type, vector of tested counts and vector $(z_g)$, require that the number of pairs of a nonzero tag and a permitted retained guess be at most
$$
 \operatorname{poly}(h)\,2^\ell Q_c Q_{\rm free}
 2^r \prod_g\binom{r_g}{z_g}
 \left(Q_{\rm pivot}+2^{-M_0}\mathbf1_{\mathrm{zero}}\right), \tag{F1}
$$
where the indicator requires zero at every tested pivot position. Width selection can only reduce this count. No exceptional term enters the width test.

To see the initial mean bound, first fix a nonzero tag, the pivot tests and a guess. Under the random free rows the three sets give exactly $Q_{\rm free}$. Their sizes are fixed by the type. Only after taking this average enlarge the tag sum to unrestricted uniform tags times $2^\ell$. All tested pivot bits depend only on the first $M_0$ inputs and $J$. When these inputs are nonzero the random control rows supply independent fair tests. After averaging those rows, enlarge the first inputs to all words for the other tests. Their unit subdiagonal gives uniformity except for one forced zero. Thus this contribution to the law of the tested bits is bounded pointwise by twice uniform mass. The zero input on the first $M_0$ bits contributes separately the mass $2^{-M_0}$ at the all-zero outcome.

For fixed test bits and discrepancy word, change variables from the control tag bits $v_t$ to $v_t+\zeta_t$, a bijection. We can now sum first over $v_I$ and the independent effective low bits, fixing the partition and contributing the type mass $Q_c$. In each partition the uniform test law gives $Q_{\rm pivot}$ and the exceptional term requires all zeros. For either law there are $2^r\prod_g\binom{r_g}{z_g}$ choices of discrepancies on those outcomes. This proves the desired mean with factor two. The change of variables precedes imposing the class counts on guesses, since those classes themselves depend on the effective low bits.

Include in §2.2 the additional price of §3.2, using ratios to the expression in (F1) without its polynomial and dividing the sum by twice the number of positive profiles including widths. Zero masses have no pairs. By the final price bound of two, the polynomial in (F1) can be four times that number of positive profiles, polynomial since the alphabet is fixed. This holds simultaneously with the slot bound. To compute the conditional means for each nonzero tag one can enumerate every trial retained guess word, setting all other entries zero. The partition is then known. Require a zero test wherever the guess is one, rejecting inconsistent guesses. Given the columns already fixed, the pivot and free-row tests for that tag are each fixed or fair, independently across rows. Compute the remaining counts by shifted binomial sums. Prescribed rows have no tests in this price. All ratios have polynomial bit length and there are polynomially many denominators.

**Work and layouts.** For one entering pattern, the number of extension tables times deterministic arguments is at most $2^{\ell+k_S+o(h)}$. Indeed the retained masks off $I$ and deferred arguments use at most $\ell-d$ bits together, and $v_I$ and the control outputs add $d+k_S$. The argument dimensions and number of column steps fit $h$ as in §3.2. Trial columns and all arguments per table each cost at most $2^{h+o(h)}$ to enumerate since $n+\ell\le h$. The price uses at most $2^{2\ell+o(h)}$ tag and guess pairs per trial. Prepare separate choices for the pivot flags, the at most $4k$ group flags and the $d+k_S$ entering bits on $I$ and the controls. Outside the groups only the number of free rows matters, inserted in order. The total work fits
$$
 2^{2h+2\ell+4k+d+2k_S+o(h)}\le 2^{3h+o(h)}.
$$

Schedule all counts on the allocation grid, control window starts, permutation indices, widths, window starts and rotations. Each choice is from a constant family. At each stored prefix the selection uses only $M$, the scheduled layout and the fixed $q_I,q_t$. The flags, entering symbols and tags can affect activity and mask rows privately. They never index a stored dictionary. For any fixed scheduled choices we only permute free axes and fix a prefix on each parent slice, so the children still partition it, including when an inherited position is deferred again. Every guessed history can reproduce the choices from its own entering data and guesses.

### 3.3.3. Privacy and dictionary size

The first graph is uniform given $y$ by the triangular affine bijection on $(E,D_0)$ in (3). Its second block $\Delta$ determines $D_0$ after removing $\operatorname{diag}(y)G$. The first block then determines $E$ after removing $\Delta M_a$. At every later prefix, given all earlier coins and the target, $D\mapsto BL^{-1}$ is a bijection, so the entire stage uses independent uniform graph matrices even when activity, stopping, $G,J$ and order choices depend on the true branch. Inactive first projections may draw a uniform graph and independent uniform raw-side seeds. On side 2 the joint initial seeds $(r,E,D_0)$ are independent uniform because $r$ is uniform given $E,D_0$. The whole raw enumeration is determined by those seeds, its pattern, public data and all the independent $D$'s. A guessed history computes everything it needs, including stopping, without true discrepancy values. Both marginal list laws therefore hold jointly across all scheduled prefixes, including dummies and repeated visits. Only the privately chosen correction needs to satisfy (H). No valid target has to be found for a dummy.

At the first projection one full Walsh dictionary in physical coordinates suffices for the window. Its graph uses $2^{h-\ell}$ reads per candidate. On later projections, fix a history of widths, public layout choices and mesh indices. Exclude the slots, activity flags, table counts and candidate from these storage indices. Each next order is then determined by its slice, including $L$ in the mixed ranges and any selected members computed from fixed output bits. The bases of §3.2.1 are common to all patterns and candidates at each partition and chunk, and those of §3.2.2 are common at each H layout. No stored dictionary depends on the flags, $X$, $Y$ or the active control tests. At a given level, after adding any padding, the domains of size $2^{N+d}$ have total size at most $2^{h+1}$ per such history by the partition property. Each domain uses one full transform shared across slots, with $2^{N+d-\ell}$ graph reads per visit. The number of layout histories is bounded by an absolute constant. In particular, selecting a prefix in an exponentially large list of labels contributes only the size of that label's own padded chunks. All tables of counts, candidates and slot factors multiply the number of visits per slice by at most $2^{o(h)}$ at bounded depth. Thus the side-1 list has at most $2^{(1-e)h+o(h)}$ entries and each side stores $O(2^h)$ cells per split. The raw bound in (8) is proved in rates.md.

**When only the raw side has the pattern.** Make the following padding on side 1 at every hidden visit. For each window always take exactly $\ell+1$ candidate copies in the mixed ranges and one in H. In the mixed ranges include all physical partitions, chunks and their prefixes. In all ranges run all first table count vectors in the ambient alphabet, without checking the pattern margin or (H) for inclusion on this side. Include all width-grid possibilities, retaining the indicated order of slots. Thus the numbers of copies and count indices change by at most polynomial factors, with constant width choices. Include the remaining layouts and dummy descendants specified above. Invalid or unselected labels of this padded schedule have zero coefficients. No counterpart on side 2 is required for these additional dummies. On the raw side use exactly the tests already specified, including (H) and the $U$ margins. Match each actual history by its labels on both sides.

For clarity, the first physical Walsh addresses use the unaltered order of the suffix frequencies. For fixed $U$ and a given candidate the slope in its own basis is uniform, and conversion of the pivot frequencies by its invertible inverse transpose preserves the uniform physical slope law. The same is true on H, which has fixed first coordinates. Extra first dummies take independent uniform physical slopes. Later graph addresses require only the scheduled indices, fixed values and current slope. The chunk basis at its partition and width, the H quotient basis, and the maps $M$ at their sizes work for all entering patterns. The unexposed flags and test matrices can affect which slopes are used on true visits, but these slopes still have the joint conditional uniform law established above. Thus the entire ordered graph list has a common distribution for all $U$. This assertion concerns addresses only. Coefficients throughout are private. The extra graph copies share the same dictionaries and change log list lengths by $o(h)$.
