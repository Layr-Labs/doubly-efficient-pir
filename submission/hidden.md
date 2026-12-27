# Section 3. Physical partitions and three further projections

This file describes the split in §3 of proof.md. The rates and their certificate follow in rates.md. The graph schedule includes the padding of §3.3.3 on every visit. As in §1 use the whole-size fallback on failure of any required public comparison, construction or eventual capacity. Dummy visits always remain scheduled.

## 3.1. Supported arrays and the hidden pivot

Write $h$ for the root hidden length. Here $e$ is the grid point $w$ of §3. Put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$ for $0<e\le.195$. Within the special region of §4 take its chosen ordered window $T$ of length $\ell$ as local pivot, complementing its bits. The other $h-\ell$ positions of the hidden address form the fresh suffix in order. The local target pivot is $a=\mathbf1+\zeta_T$. Write $U$ locally for the four-symbol pattern on $T$ prescribed in §4, including the constant pattern when prescribed. Only the raw side needs it.

Use the ranges
$$
 \mathrm A:\ (0,.0623],\qquad
 \mathrm B:\ (.0623,.07365],\qquad
 \mathrm H:\ (.07365,.195].
$$
In A and B, called mixed, screen the local anchor on just the §2.1 slab $||a|-d'|\le\tau'$. The construction in §3.2.1 covers every such anchor. In H apply the basic §2.1 procedure without root terms to obtain $R',Z'$ and screen on the successful local slab anchors. All screening sets have fraction $1-o(1)$ of the respective uniform cubes. In each case the array is zero on failed local labels by §4 of proof.md, even after any linear combinations in the other factors. These are exactly the support and target hypotheses needed in §2.3.

The pattern alphabet records the two outcomes in the order of §4.4. Impose both cost tests on the same active target.
$$
 \mathbb E\mathcal D^{(r)}(A,U)\le\widehat D+10^{-10},\quad r\in\{0,1\}. \tag{H}
$$
Use the costs and threshold of §4, sampling a position in $T$ uniformly. The choice of window there proves both inequalities (H). Other array entries need only pass the support screens.

Use $A,U,P$ both for local words (with $A=a$) and their bits at a uniformly sampled position. Here $P$ is the reference in (3), a superset of $A$. On empirical laws write $H(X\mid Y)$ for conditional entropy, the average of the entropies of $X$ at each value of $Y$, with zero contribution for missing values. Use
$$
 2^{mH(j/m)}/(m+1)\le\binom mj\le2^{mH(j/m)}
$$
for $0\le j\le m$, $m>0$, by comparing the modal mass of the binomial law of mean $j$ with $1/(m+1)$ and 1. Use $\binom00=1$.

## 3.2. Tags of a given profile

Use three mandatory projections and an optional fourth. In the first projection the tag length is $l=h'$ and its mask has $h-\ell$ fresh rows, as detailed in §§3.2.1–3.2.2. For stages 2,3,4 take $l=\ell$. The following is the basic rule there. In the mixed ranges use §§3.3.1–3.3.2 for stage 2 and the choice of axes at stage 3. Write $u$ for the number of uncertain fresh positions outside the current pivot. An uncertainty set need only contain the possible discrepancy positions. Use a binary $u$ by $l$ matrix $G$ on a nonzero tag $v$. In the basic rule use **reverse storage order** for the algebra of pivot bits, so the trailing $d_*$ bits to be deferred in storage come first in this order. Use a strictly lower triangular $l$ by $l$ matrix $J$ in algebra order with unit subdiagonal. Its remaining entries below the diagonal are free. Thus $Jv$ under an unrestricted uniform $v$ is uniform except for its first coordinate forced zero. Use the corresponding permutations back to storage order in the actual maps.

Let $\mathcal A$ be the uncertainty set on the pivot, and consider grid widths $d_*$ that are multiples of $\lceil h/Q_0\rceil$ up through $\lfloor g_j\ell\rfloor$ at stage $j=2,3,4$, using
$$
 (g_2,g_3,g_4)=
 \begin{cases}
 (.0834,.1175,0)&\mathrm A,\\
 (.0863,.122,0)&\mathrm B,\\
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
2. Fix the retained pivot outputs of $v+\Lambda Jv$ with a diagonal binary $\Lambda$. At most $S(h)\cdot2(h+1)^{8192}$ nonzero tags having selected this width are possible. The bound is uniform over offsets and masks. In stage 2 we require it only for masks zero on the inherited positions. In the mixed step the tested classes and output order for this assertion are those on an actual term of (5), with the entering data fixed.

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

Use this rule for $0<e\le .0623$ and $.0623<e\le .07365$. Put
$$
 \ell=2d',\quad l=h',\quad b_s=.414,\quad b=\lfloor b_s\ell\rfloor,\quad
 \eta_0=2^{-65},\quad L'_0=\lceil d'/2^{40}\rceil .
$$
Write $A$ for the anchor, $U$ for the raw side's pattern, and $\mathcal Q$ for the ordinary slab $||q|-\ell/2|\le\tau'$. By §3.1 the array vanishes outside this slab. Use the local checks $T_A^0$ of §2.1 for every $A\in\mathcal Q$. Rank success will be required only at the anchor of an active first projection.

**Partitions.** Each partition assigns every $q\in\mathcal Q$ one label $L$, a $b$-subset of $Z(q)=\{i:q_i=0\}$. We construct a constant number of partitions such that for each $q$ and every coloring of $Z(q)$ in twelve colors, some partition's assigned label satisfies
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
Use the complement for the lower tail. Set $\nu_0=\lfloor\eta_0^2\ell/32\rfloor$, $\lambda_0=2^{-\nu_0}$ and $T_{\rm cov}=\lceil640/\eta_0^2\rceil$. Check $24\le2^{\nu_0}$ and $24^\ell(2\lambda_0)^{T_{\rm cov}}<1$. Then (15a) fails conditionally with probability at most $24\cdot2^{-2\nu_0}\le\lambda_0$ by a union bound. The checks pass eventually since $\tau'=o(\ell)$ and $T_{\rm cov}(\nu_0-1)/\ell\to20>\log 24$.

Initially require coverage of all pairs of a slab word and a coloring, at most $24^\ell$ pairs. Begin each partition with every word unassigned and $B_q$ remaining requirements at $q$. For each label hitting an unassigned $q$ let $F_q(L)$ count those requirements failing (15a). While the sum $B$ of $B_q$ on unassigned words is positive, maximize
$$
 \sum_{q\ \mathrm{unassigned},\ L\subseteq Z(q)}(2\lambda_0 B_q-F_q(L))
$$
over all labels and assign every unassigned hit to the maximizer. For each unassigned word the expected summand conditional on a hit is at least $\lambda_0 B_q$. The mean objective is therefore at least $\lambda_0 p_{\min} B$. Thus we assign at least $p_{\min} B/2$ weight and at most a $2\lambda_0$ fraction of that assigned weight fails. After $O((\ell+1)/p_{\min})$ steps the unassigned weight is zero by geometric decrease and integrality. Finish the partition by repeatedly maximizing the number of unassigned hits, which takes the same order of steps by averaging. Carry forward only failed requirements. Within $T_{\rm cov}$ partitions none remain since their number is an integer below one. Repeat the first partition if needed to fill the schedule. Exact counts and dyadics suffice. Even $2^\ell$ steps per partition, $2^\ell$ trial labels per step and a scan of all requirements per trial cost at most $2^{7\ell+o(h)}$ bit operations.

**Padding.** Let $K_{\rm lab}$ be the maximum number of nonempty labels in one partition and put $c_*=\ell-\lceil\log K_{\rm lab}\rceil$. Then
$$
 c_*=D_s\ell+o(\ell),\qquad
 D_s=(1-b_s)H(1/(2-2b_s))=1-H(b_s)+\tfrac12 H(2b_s)<2/5.
$$
The equality follows by expanding entropy. At $b_s=.414$, $.35257<D_s<.35258$ by the arithmetic of §8. Indeed $p_{\min}=2^{-(1-D_s)\ell+o(\ell)}$ by the binomial bounds, giving the upper bound on $K_{\rm lab}$. Each label holds at most $\sum_{|j-\ell/2|\le\tau'}\binom{\ell-b}{j}=2^{D_s\ell+o(\ell)}$ words since its positions are zero. The slab holds $(1-o(1))2^\ell$ words by Chebyshev, giving the matching lower bound.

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
Thus the first $\ell$ fresh rows correspond to the physical pivot in order. For a first tag $v$ write $W=R'v$, $w=\#\{i:(G_o v)_i=0\}$ and $Q_o=2^{-(h-2\ell)}\binom{h-2\ell}w$. In a first correction the physical pivot is $q=P+W$ with $P\in\mathcal G_A$, hence $P\ge A$. On $Z(q)$ we have $W=P$, so $(A,U,P,W)$ has only twelve possible colors there. Put $J_0=\mathbf1_L$ and $\mathcal H=L,\ \mathcal O=[\ell]\setminus L$.

Use the full joint count table $t$ of $(A,U,P,W,J_0)$ and record $w$ separately. Schedule all tables with the given $U$ margin, $b$ selected positions, $A,P+W$ in the slab, $P\ge A$, $P=W$ on $\mathcal H$, (H) and (15a) for these twelve colors. Here (15a) compares each selected count to $2b_s$ times its count on the entire zero set. All tests use only counts. There are polynomially many tables. We may omit (H) only when constructing the universal public matrices and bases. Every scheduled raw or potentially active table must pass (H). There are extra graph dummies as in §3.3.3. Write $n^J$ for counts within a part $J$, suppressing the superscript for global counts. Define
$$
 \begin{aligned}
 Q_U&=2^{-\ell}\prod_j\binom{n_{U=j}}{n_{U=j,W=1}},\\
 M_H&=\prod_{i,j}\binom{n^{\mathcal H}_{A=i,U=j}}{n^{\mathcal H}_{A=i,U=j,P=1}},\\
 M_O&=\prod_{i,j}\binom{n^{\mathcal O}_{A=i,U=j}}{n^{\mathcal O}_{A=i,U=j,W=1}},\\
 M'_O&=\prod_{i,j,k}\binom{n^{\mathcal O}_{A=i,U=j,W=k}}{n^{\mathcal O}_{A=i,U=j,W=k,P=1}} .
 \end{aligned}
$$
The index $j$ ranges over the four symbols and $i,k$ over bits. Let $\sigma$ denote the global $(U,W)$ counts, $N_{\rm prof}$ the number of pairs $(\sigma,w)$ allowed by the $U$ margin and tail length, and $N_{\sigma,w}$ the number of nonzero tags of this profile for a fixed candidate. Require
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

There are at most $2^{2\ell}\operatorname{poly}(h)$ load tables per invocation from labels and anchors, within §2.2. Including all $4^\ell$ patterns $U$, trial columns and arguments each ranging over $2^{h-\ell}$ words, preparation costs $2^{2h+2\ell+o(h)}$ at most. This covers the rank and tag loops as well.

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
by dyadic comparisons. There are constantly many widths. For each chunk choose one ordered basis on the $c_*$-bit indices for **all** these sets by §2.2 with bound $2\ell$. Start with their indicators and double along successively chosen linearly independent directions, freezing each table when its own $k$ directions are complete. At positive width $2^kB_{t,w}\le 2^{c_*}$, and at zero width the initial density already suffices. Every coset of the first $k$ directions therefore meets its set at most $S(2\ell)$ times. Use the other basis coordinates as fixed prefix, and the first $k$ as inherited bits $g$. There are at most $2^{3\ell}\operatorname{poly}(h)$ sets per chunk, within the lemma's limits since $\ell/h$ stays bounded away from zero on the finite positive grid. Even allowing $2^\ell$ chunks per partition, $2^\ell$ trials and $2^\ell$ arguments per step costs $2^{6\ell+o(h)}$, including set construction by scanning indices. All the public costs above fit $2^{3h+o(h)}$ on both ranges.

**Using the buckets.** Schedule each candidate for the given $U$ with its own first graph and seeds. Activate only the first success at the true anchor. Use (3) with fresh uniform $D_0$, putting the graph on side 1. The first Walsh dictionary uses physical coordinates, mapping a pivot frequency of the graph by $[Z'\mid R']^{-\top}$. In (3) a zero tag puts $q$ in $\mathcal G_A$, so the only possible contribution there is the target. On an active graph skip zero-valued terms outside $\mathcal Q$ in the corrections. At each remaining nonzero tag term take the first partition passing (15a) on its true colors, then its assigned label and chunk, $t,w$, width and fixed prefix. Include the candidate, partition, label, chunk, $t,w$, width and prefix in the scheduled key. Schedule every such key, including every fixed prefix at its width. Assign terms by lexicographic $q$ to $S(2\ell)$ slots per key, appending the slot to the key. This suffices by uniqueness of the tag and the common bucket bound. All unused copies and descendants are inactive.

On the raw side guess candidate, partition, scheduled $t$, nonzero $v$ and whole physical $q$. Compute $W,w,P=q+W$ and require $q\in\mathcal Q$. Look up the unique assigned label and chunk in that partition. Test the prescribed $(U,P,W,J_0)$ counts. Never test the true tag equation, anchor success or partition priority on guesses. Before computing the new bucket coordinates, recover $(q_0,q_1)=[Z'\mid R']^{-1}q$ and use $X_1=r+E q_0+D_0v$ and the zero mask of $Gv$ in (3). Use the computed $w$ for the table's tail count. Compute the width, prefix and $g$, and guess every slot. These rules include each true history. For each $v$, the map $q\mapsto P$ is bijective before filtering. Its global $(U,P,W)$ count test alone leaves at most $2^{\ell H(P\mid U,W)}$ choices by the binomial bound. Thus the bound per candidate, partition and $t,w$ before slots is $8N_{\rm prof}2^l Q_U Q_o\,2^{\ell H(P\mid U,W)}$ by (S'). Each $q$ determined its own label in this partition. Even before filtering there are only $2^{\ell+l+o(h)}$ initial trials.

Pass $g$ as certain inherited positions. The $b$ fresh positions indexed by $L$ are all selected for the second pivot, uncertain exactly at $W_i=P_i=0$. Take $\ell-k-b$ ordinary positions by the representative permutation in §3.3.1 from the $h-2\ell$ tail, of which $w$ positions are uncertain. All $\ell-b$ positions indexed by $\mathcal O$ remain outside that pivot, with $\#\{i\in\mathcal O:W_i=0\}$ uncertain among them. Check $c_*\le.4\ell$ and $\ell-b-c_*\ge.20\ell$. These hold eventually since $1-b_s-D_s>.20$, and imply $\ell-k-b\ge.20\ell$. The tail has room since $h\ge3\ell$.

All later graphs act on the padded reindexed array. The correspondence between indices and physical words may be nonlinear. No relation between physical words at different indices is used. At final raw emission invert the chunk map at the **final** $g$, possibly changed by later projections. For a pad emit a fixed raw address with coefficient zero. The initial point of each correction has the same value under reindexing, and each later identity holds on the whole new slice, including its zeros. At fixed partition and width the chunks and prefixes partition at most $2^{h+1}$ cells after adjoining suffixes. Their layout and selected $L$ are independent of $U$, candidate and counts once the chunk is fixed. All of those schedules share dictionaries. Forward and inverse maps can be transient public tables.

### 3.2.2. The first projection in H

Here $l=h'$, $D'=\ell-l$. Use (3) with fresh uniform $D_0$ and a single matrix $G$ of size $(h-\ell)$ by $l$. Require at most $(h+1)2^l q(h-\ell,w)$ nonzero tags $v$ with $w$ zeros of $Gv$ for each $w$. For a uniform matrix the expectation meets the same bound without the factor $h+1$. Minimize the conditional mean of the sum of counts divided by $2^l q(h-\ell,w)$, trying each column as in §3.2.1. The initial sum of expectations is at most $h+1$ and work fits $2^{2h+o(h)}$.

Schedule all tables $t$ of counts of $(A,U,P)$ with the given $U$ margin, anchor slab, $P\ge A$ and (H). For each such table and anchor the set of references in $\mathcal G_A$ has size at most
$$
 M_t=\prod_{j=0,1,2,3}\binom{n_{A=0,U=j}}{n_{A=0,U=j,P=1}} .
$$
Use $L'_0=\lceil d'/2^{40}\rceil$ and width
$$
 k=L'_0\left\lfloor\max(0,D'-\lceil\log M_t\rceil)/L'_0\right\rfloor .
$$
Thus (2) or the full quotient bound for $k=0$ applies. Construct one ordered quotient basis across all successful anchors, $U$ and tables as in §2.2 with bound $2\ell$, omitting (H) for this public construction. This uses at most $2^{3\ell}\operatorname{poly}(h)$ sets and $2^{5\ell+o(h)}$ work, even scanning every pivot word per set for the indicators.

In (4) use local names $b_0,g,\gamma$ for the fixed slice, $k$-bit bucket and last $l$ pivot coordinates. Group the true nonzero-tag terms by $t,b_0,\gamma$ and assign $S(2\ell)$ slots as in §3.2.1. Distinct $g$ in this group give distinct references in one coset, so the cap follows from §2.3. Use the fresh suffix of (3) with certain inherited $g$ for stage 2. On the raw side guess the table, nonzero tag, whole pivot in this layout and slot. Require just the proposed $(U,P)$ counts of the reference computed by (4). At a fixed tag this leaves at most $2^{\ell H(P\mid U)}$ pivots by bijectivity before filtering. Use $X$ and the mask of (3) with that guessed pivot, and invert (4)'s pivot coordinates with the final bucket at emission. There are no special positions or groups on H.

## 3.3. Projections, raw enumeration and privacy

Put the window first in a scheduled copy, applying its public complementation. The first graph of either §3.2.1 or §3.2.2 is on side 1 and its raw corrections on side 2. Use the whole graph (1) with positive sign when active. The first projection uses (3) with $G$ fixed by the pattern and public rules of the visit, independent uniform $y,E,D_0$ and its own $r$. The parent key in the mixed ranges includes all the fields specified in §3.2.1, in particular the partition, chunk and prefix.

**Further projections.** At each later step the current unfixed domain consists of the inherited bucket of length $d$ followed by $N$ fresh coordinates. Its point has the form $X+Y$, the known word and a discrepancy confined to specified uncertainty sets. Initially use zero discrepancy on the inherited bits, and the fields just described on the fresh positions.

Under the basic rule for axis selection the next pivot contains the inherited bucket and $m=\ell-d$ fresh positions. Among the cyclic windows of that length in the fresh suffix starting at $\lfloor iN/Q_0\rfloor$, $0\le i<Q_0$, minimize the count $a$ of uncertain positions. If $s$ fresh positions are uncertain then $a\le ms/N+h/Q_0$ by averaging, since each position occurs at most $\lceil Q_0m/N\rceil$ times. Order the selected window so every trailing segment of length $D\le m$ has at least $aD/m-h/Q_0-1$ uncertain positions. To do so, subtract the mean from its indicator, rotate past a minimum prefix sum, then reverse. This gives the suffix property without loss. Round the rotation start down to the analogous $Q_0$ grid, which changes a count by at most $m/Q_0+1$. Use the empty order if $m=0$. Leave the other fresh positions in their complementary cyclic order. These choices range over fixed finite families.

In A and B choose the axes at steps 2 and 3 by §§3.3.1–3.3.2 instead. Locally write $P$ for the pivot, $R$ for all other unfixed positions, $\mathcal A$ for the uncertain part of $P$, and $\mathcal B$ for its uncertain positions being deferred at a given trial width. In the basic tests of §3.2 put $G$ rows on the $u$ uncertain positions of $R$ in order, and zeros elsewhere. Convert $J,G$ back to storage order. In the mixed second step use §3.3.2 for both matrices. For every scheduled prefix draw a fresh independent uniform matrix $D$ of size $|R|$ by $\ell$. All visits to that prefix reuse this same $D$. On a real prefix use
$$
 L=I+\operatorname{diag}(Y_P)J,\quad B=D+\operatorname{diag}(Y_R)G,\quad A_{\rm graph}=BL^{-1}.
$$
On a dummy use $A_{\rm graph}=D$. On side 1 take the graph list (1) at $X+Y$ on the current slice, with sign $(-1)^{j-1}$ for a true projection at stage $j$ and zero coefficients on dummies. The matrix $L$ is unit triangular in algebra order. Before the sign, the projection sums points indexed by pivot increments $Lv$, namely
$$
 X+Y+\binom{L}{B}v
  =X+\binom{v}{Dv}+Y\mathbf1_{\{\binom{J}{G}v=0\}}. \tag{5}
$$
The mask tests individual positions. Tag zero cancels the incoming term. For each other tag take its width from §3.2 and fix just the retained prefix of the resulting pivot in storage order, passing the rest to the next bucket. In A and B apply the output order of §3.3.2, carrying all stage-2 deferrals into the stage-3 suffix. On H every later width is zero. For each width and retained prefix take $2(h+1)^{8192} S(h)$ slots per parent in lexicographic tag order, enough by property 2 at the real mask $Y_P$ and offset $X_P+Y_P$.

Schedule every table, width from its public grid, permutation, fixed-prefix value and slot at all depths, including the optional projection. A scheduled prefix key contains the initial layout, table and slice, then each prior width, layout choice, retained coordinate value and slot, including all ancestor slots. It excludes the unsent tags, activity flags and guesses. Each scheduled graph uses one matrix draw shared by all raw guesses that reach this key. Only actual branches and their selected orders are active, with other slots and all their descendants inactive. Activate only the first graph for the chosen candidate and the window prescribed in §4 at that path point. Run the remaining candidates and windows with zero coefficients throughout. The positions of fixed coordinates are determined by the layout histories and already fixed prefix values. A deferred position acquires its final value only when subsequently fixed or completed.

**Raw lists.** Use the first guesses of §§3.2.1–3.2.2 on side 2. They give a table, a slice, a known word with an uncertainty set and a slot. Keep the raw dictionary on the original $h$ positions. At later stages use the order and matrix choices computed from the guessed history. Loop over nonzero $v$, computing its width and profile and using $Z(v)=\{i:(Jv)_i=0\}$. In the pivot enumerate
$$
 q_P=X_P+v+\xi,\qquad\operatorname{supp}\xi\subseteq(\mathcal A\setminus\mathcal B)\cap Z(v).
$$
Apply the prescribed output order and retain the prefix of this word. Its trailing bits are the known part of the new inherited bucket with uncertain positions $\mathcal B\cap Z(v)$. The fresh remainder has known part $X_R+Dv$ and uncertainty on the previously uncertain positions of $R$ where $Gv$ vanishes. The discrepancies on both parts are the corresponding restrictions of $Y$ on a true branch. Again guess all child slots. By (5) each necessary continuation has a unique corresponding sequence of true guesses, even when a discrepancy value at an uncertain position is zero.

After stage 3 let $z$ count all residual uncertain positions. Stop when $2^z\le2^\ell(3/2)^z$. Otherwise apply the fourth projection with width zero, then stop. To finish after stage $j$ enumerate all completions of the uncertain bits, undo all coordinate, chunk and basis changes to emit the actual raw address, and use sign $(-1)^j$ on the true completion of a true branch. If the final index is padding, use a fixed address with coefficient zero, even for a true completion. The client sets all other unused coefficients zero, retaining duplicates. In particular use the final, possibly altered, values in the original bucket coordinates. Substituting each signed projection and subtracting its nonzero-tag terms proves the split on the stated supported arrays. The direct cost at this decision is $2^z$. With width zero the fourth stage's profile bound gives at most
$$
 \operatorname{poly}(h)\,2^{\ell}(3/2)^z
$$
before subexponential slot factors. Indeed sum property 1 with weights $2^{w+r}$, using $\sum_iq(a,i)2^i=(3/2)^a$. Thus for any analysis parameter $0\le p\le1$ the conditional cost after stage 3 is at most
$$
 2^{p\ell+\tau z+o(h)},\qquad c=\log(3/2),\quad \tau=1-p(1-c), \tag{6}
$$
by geometric interpolation of the two costs. Neither $p$ nor the price masks below are query coins.

### 3.3.1. The second pivot and selection by inherited bits

On H use the basic rule throughout. In A and B we describe lengths in bits. Write $d=k_{t,w}$ for the number of certain inherited positions $I$ and $L$ for the label of the current chunk. Besides $I$, the stage-2 pivot contains all $b=|L|$ special positions and $m_{\rm b}=\ell-d-b$ ordinary positions from the tail of length $n_0=h-2\ell$. Let $\beta=w/n_0$ be the fraction of entering uncertainties in that **entire** tail. The tail positions outside the pivot form the pool. The $\ell-b$ matched positions indexed by $\mathcal O$ form a separate reserve. Neither the tail permutation nor the group allocation uses the reserve.

Let $a_2=g_2,a_3=g_3$ be as in §3.2. Fix $\sigma_P=.41504$ and use
~~~
range a2     a3     r2      r4      sigma2  sigma4
A     .0834  .1175  .059618 .096381 .219029 .564445
B     .0863  .122   .057800 .093283 .220577 .572004
~~~

If $d<.036\ell$ use the **small case**, with no pivot pairs or pool groups. Otherwise use the **paired case**, putting $b_P=\lfloor a_2\ell\rfloor$ ordered disjoint pairs first in the ordinary part of the pivot. There is room by $2a_2<.20$. These pairs supply all deferrals in this case. Order the pivot as $I,L$, then the ordinary positions. Both $I$ and $L$ are retained at every width.

**Pool allocation.** In the paired case choose nonnegative counts $k_2,k_4$ of disjoint pool pairs and quartets, on the $\lceil h/Q_0\rceil$ grid, maximizing
$$
 \beta(r_2k_2+r_4k_4),\qquad
 k=k_2+k_4\le(1-a_3)\ell,\qquad
 \beta(\sigma_2k_2+\sigma_4k_4)\le d-\sigma_P\beta b_P . \tag{17a}
$$
The right side is nonnegative as $\sigma_Pa_2<.036$. At $\beta=0$ use zero groups. In the small case set $b_P=k_2=k_4=k=0$. Put the pairs, then the quartets, at the beginning of the pool. Leave its last
$$
 n_q=n_0-m_{\rm b}-2k_2-4k_4\ge h-7\ell\ge .475h
$$
positions ungrouped.

**Selection.** For each size tuple including $d$ use one public $m_c$ by $d$ matrix $M$, constructed in §3.3.2. Use a row $B_j$ per pivot pair and a block $B$ of one or three rows per pool pair or quartet, so $m_c=b_P+k_2+3k_4$. Number members from zero. Interpret bit vectors as binary integers with exclusive-or addition and the dot product given by parity of the bitwise intersection. Put
$$
 s_2=(0,1),\qquad s_4=(0,0,1,2,1,3,2,3).
$$
For a pool group of size $j$ and retained output $q_I$ select member $s_j(Bq_I)$ for stage 3. Call $x=BX_I$ the entering symbol. For pivot pair $j$ the entering symbol $x_j=B_jX_I$ names the origin $o_j$ and the other member is the partner $t_j$. The first $r$ pairs are active at trial width $r$. In each active pair defer member $B_j q_I$, retaining the other. Thus entering symbols may affect private tests while the stored coordinate choices require only $q_I$ at that layout.

**Representative permutation.** Order all $n_0$ tail positions by a permutation from a public family of bounded size. The first $m_{\rm b}$ positions enter the pivot, with any pairs consecutive at the start, followed by the pool in the prescribed order. Before choosing a permutation the entering symbols are fixed by $X_I$. Call the entering uncertainty indicators flags. Use the first permutation meeting all the following tests, within $h/Q_0$ in each **count**. On $c$ blocks of size $j'$ the desired count of flag word $F$ is
$$
 c\,\beta^{|F|}(1-\beta)^{j'-|F|},
$$
with the continuous convention at 0 and 1.

* Test every word in each group class given by size and entering symbol $x$. Test the total flags in the ungrouped pool as singletons.
* At every trial width in the paired case test every two-bit word in each class of pivot pairs specified by $x_j$ and active status. Test the total flags among the other ordinary pivot positions.
* In the small case test the total flags in each of the retained and deferred ordinary portions at every trial width, with the trailing $r$ ordinary positions deferred.

For one count under a random permutation the expectation differs from the display by at most $6c/n_0\le6$, by comparing at most four draws with replacement to sampling without replacement until a repeat. Expose the permutation one image at a time. The conditional expectations for two next images differ by at most two by coupling completions by a transposition, affecting at most two blocks. The successive differences of conditional means have absolute value at most two and conditional mean zero. Their conditional exponential moments at $t$ are bounded by $\cosh(2t)\le\exp(2t^2)$ by convexity and the series. Multiplying these bounds and optimizing Markov's inequality gives two-sided tail $2\exp(-z^2/(8n_0))$ at distance $z$. Taking $z=h/(2Q_0)$ and summing over the fixed number of tests, including at most $Q_0+1$ widths, gives failure probability at most $\exp(-h/(64Q_0^2))$ eventually.

There are at most $2^{n_0+4k+b_P}\le2^{2h}$ inputs of flags and class assignments. Greedily choose each permutation minimizing the conditional expected number of still uncovered inputs it misses, image by image. Each round leaves at most the stated failure fraction of those uncovered at its start, so $256Q_0^2$ rounds suffice eventually. Given partial images and a fixed input, all remaining flag words with the prescribed number of ones are equiprobable. Enumerate at most $2^{n_0}$ such words and count failures exactly. The possible denominators are binomial coefficients indexed by the number of remaining ones, so even their product has polynomial bit length. The total work is $2^{2n_0+4k+b_P+o(h)}\le 2^{3h+o(h)}$. Check coverage publicly and schedule every family member.

### 3.3.2. Masks and the next two pivots in A and B

**Pivot tests.** For pair $j$ put
$$
 z_j=B_jv_I,\qquad u_j=v_{o_j},\qquad s_j=v_{o_j}+v_{t_j}.
$$
Here $s_j$ without an argument denotes a pair sum. Use zero rows of $J$ on $I$, and test $z_j$ at the origin. Form $Z$ from the sums in order, then all other individual pivot bits outside $I$ and the pairs in reverse pivot order. The fresh inputs have equivalent coordinates $(u,Z)$, with $u=(u_j)_j$. Use $T=J'Z$ of length $\ell-d-b_P$, strictly lower triangular with unit subdiagonal and free entries farther down. Its entries test the partners in order, then the individual positions of $Z$. This defines $J$ in (5). In the order $I$, successive pairs with origins first, then individuals in chain order, $J$ is strictly lower triangular, since each partner uses only earlier sums. Convert back to the scheduled pivot order for the graph.

**Remaining tests.** Zero the $G$ rows on certain positions. A free row uses all $\ell$ inputs. Use free rows on uncertain positions in the ungrouped pool and reserve. For an uncertain member of a group of size $j$, put $z=Bv_I$. Give member $s_j(x)$ a free row. In a pair the other member uses $z$. In a quartet use the three dot products with $z$ in increasing member order omitting $s_j(x)$, with rows of the following table indexed by $x=0,\ldots,7$.
$$
 (7,5,1),\ (1,7,5),\ (2,5,4),\ (6,1,4),
 (4,2,5),\ (6,7,2),\ (4,6,1),\ (2,6,7).
$$

**Widths.** Fix all layouts, permutations and masks before drawing the graph at this history. For nonzero tag $v$, (5) fixes $q_I=X_I+v_I$ since $I$ is certain. Thus a pool group selects $s_j(x+z)$. At trial width $r$ an active pair defers its origin for $z_j=0$, its partner for $z_j=1$. Keep the retained members in pivot order and append deferrals in increasing pair order. In the small case defer the trailing $r$ ordinary members. As always each member stays uncertain exactly if it entered uncertain and its test is zero.

For each group record its size, $x$ and entering flags in member order. For each pivot pair record $x_j$, active status and the two entering flags. These are patterns. The type records joint counts of patterns and increments $z,z_j$ (the corresponding blocks of $Mv_I$). It determines the selected status and prescribed tests in aggregate. In particular it gives the number $r_o$ of uncertain retained origins surviving their tests. The entering data and the type give all set sizes for the following six binomial masses.

For this width let $Q$ be the product of $q(a,i)$ of §3.2 over six disjoint sets of tests with $a$ rows and $i$ zeros. Use free rows on uncertain members separately for the ungrouped pool, reserve, selected group members and unselected group members. Also use chain tests on uncertain retained and deferred pivot positions separately. Omit the prescribed tests, including those at the pivot origins. Count the zeros on the retained chain set as $r_0$. Choose the largest width on the stage-2 grid with $2^r Q\le1$. Zero passes. Increasing the width changes only the last two sets, transferring at most one chain test per new deferral. Guess the surviving retained discrepancies as in §3.3. There are $2^{r_0+r_o}$ possibilities.

**Stage 3.** Put first the $k$ selected members in group order. Complete the pivot with a minimum cyclic window of length $\ell-k$ in the ungrouped pool of size $n_q$. Use the same grid of starts and trailing rotation as in §3.3 on this window alone. Its size is at least $a_3\ell$, enough for every third deferral, so all selected members are retained. The suffix consists of the unselected group members, the complementary cyclic order of the ungrouped pool, the reserve and **all** positions deferred at stage 2, in their respective orders. A deferred origin is treated like every other such position. Each position carries its current known part, uncertainty flag and true discrepancy on real histories. Stage 3 now uses the basic tests of §3.2, including the $G$ tests on uncertain positions in this suffix. A deferred axis is still an unfixed axis of the same slice, so putting it into the suffix needs no extra slot. If stage 4 is used, take the stage-3 deferral as inherited and apply the basic rule.

**Choosing the symbol matrix.** For each width and assignment of patterns, and every nonempty class $\mathcal T$ of $m_c$-bit words with specified type, require
$$
 2^{-d}|\{v_I:Mv_I\in\mathcal T\}|\le
 S(h)\max(2^{-d},|\mathcal T|/2^{m_c}). \tag{K}
$$
Use §2.2 with bound $h$ on indicators of $\mathcal T$ in the $m_c$-bit space, with no deterministic coordinates. Double with all $d$ columns of $M$. The final mean is $2^d|\mathcal T|/2^{m_c}$, so the general load bound at zero gives (K), including $d=0$. This one construction covers all entering symbols, even when these will depend on the resulting $M$. The active pairs at a trial width are specified by their indices. Thus there are at most $2^{3k_2+7k_4+3b_P}\operatorname{poly}(h)$ tables by counting the pattern bits and the possible count vectors. Trying every column against every argument uses
$$
 2^{5k_2+13k_4+5b_P+o(h)}\le 2^{h+o(h)}
$$
since $k\le.89\ell$, $b_P<.087\ell$ and $\ell\le .075h$. With no groups and no pairs use the empty matrix.

**Choosing the remaining columns.** For each entering pattern, apply §2.2 with bound $h$ to all extension tests below together with the count price (F1). Use the basis $v_I,u,Z$ for the free rows. Set columns outside $Z$ first. Then take columns of $Z$ in descending order, setting the free chain and free-$G$ entries together.

**Extensions at the second pivot.** Fix a positive trial width $r$, an affine offset, a diagonal discrepancy mask $\Lambda$ zero on $I$, and the retained output in (5). Thus $v_I$ is fixed, determining the orientations and tested sets. Only mask entries on retained positions matter. At an active pair use $s_j$ as free input. If the partner is retained then
$$
 v_{t_j}=c_j+\Lambda_{t_j}T_j,\qquad
 u_j=s_j+c_j+\Lambda_{t_j}T_j ,
$$
where the offsets absorb known input and output bits, and diagonal entries are denoted by their position. If the origin is retained, $u_j$ is fixed since its test is $z_j$, and $v_{t_j}=s_j+u_j$. In either case the sum determines both inputs once the earlier tests are evaluated. At each inactive pair $u_j$ is fixed and $s_j=c_j+\Lambda_{t_j}T_j$. Every retained individual input obeys the same last equation with its own test and mask.

Let $D=[1,r]$ and $R$ be the remaining indices of $Z$. In the paired case $Z_D$ consists of the active pair sums. In the small case it consists of the deferred individual inputs. In both cases the equations on the chain are
$$
 \begin{aligned}
 T_D&=J'_{DD}Z_D,\\
 Z_R&=a+\Lambda_R T_R,\qquad
 T_R=(I+J'_{RR}\Lambda_R)^{-1}(J'_{RR}a+J'_{RD}Z_D),\\
 u&=b'+K_1Z_D+K_2T_D .
 \end{aligned}
$$
Here $\Lambda_R$ uses the corresponding partner or individual masks. The last line has an offset and two rectangular diagonal matrices determined, apart from the offset, by the active orientations and retained masks. It is empty in the small case. The inverse exists by triangularity. Form $G_{\rm free}v$ on the whole tag.

Fix $Z_r$ to either value and change the other $r-1$ free inputs to $T_{2:r}$ by the unit lower triangular matrix $J'_{2:r,1:r-1}$. We need the effective columns of this new word into
$$
 (T_R,\ G_{\rm free}v).
$$
At column $i<r$ they are known and uniform under a uniform trial, even conditional on the new entries of $J'_{DD}$. Indeed, first consider the coefficient on $Z_i$ before the change of variables.

* The column into $T_R$ is the new free column on $R$ acted on by the fixed invertible $(I+J'_{RR}\Lambda_R)^{-1}$. The forced subdiagonal is inside $D$.
* The column into $Z_R$ now follows. The column into $u$ is known from $K_1,K_2$ and the conditioned chain entries. The columns of the free rows on $u,Z_R$ are already fixed, so their direct entries on $Z_i$ add a fresh uniform translation into $G_{\rm free}v$.

The change of variables adds to this stacked column a combination of the already fixed columns for $Z_{i+1},\ldots,Z_{r-1}$, using the inverse column as in §3.2. The coefficients need only chain entries in columns $i$ and later. The effective columns are independent of all unchosen lower-index columns, the value of $Z_r$ and the affine offsets.

Prepare tables for each width, $v_I$, retained mask off $I$, and passing tested count vector. No other retained output or offset need index the table. Use $T_{2:r}$ as deterministic arguments and the displayed stacked outputs as random-space arguments, allowing unrestricted coordinates for unused tests. Begin with the indicator of the count tests, treating $T_1$ as zero. The combined dimension is at most $h$ since the pivot tests use at most $\ell$ coordinates and there are at most $h-2\ell+d$ free rows. Double at each $i<r$ with the effective column and unit shift in deterministic argument $i$, leaving the table unchanged otherwise. At the end all deterministic shifts occur. The single forced zero costs at most a factor two in the initial density, so the final mean at every deterministic argument is at most $2^r Q\le1$. This holds also for $r=1$, with no doubling. The load at the affine offset and zero deterministic argument bounds compatible extensions for the chosen $Z_r$.

A retained output determines a single value of $v_I$. The mask on retained positions is fixed in property 2. There are at most $(h+1)^{6}$ vectors of tested counts and two choices of $Z_r$. Thus §2.2 gives property 2 with the stated $2(h+1)^{8192}S(h)$ slots. At width zero the whole output determines the tag by triangularity.

**Counting the tags.** At each trial width write $Q_c$ for the probability of a specified type for uniform $v_I$, computed by enumeration. For that type and each vector of six test counts require at most
$$
 \operatorname{poly}(h)\,2^\ell Q_c Q\tag{F1}
$$
nonzero tags. The requirement applies even before selecting the width or guessing retained discrepancies.

For a fixed nonzero tag the four free-row counts have their binomial law in the uniform column trial, independently of the chain. Take that expectation first. The four sizes are fixed for the type. Now enlarge the tag sum to all tags and use $2^\ell$ times uniform measure. The inputs $v_I,u,Z$ are independent uniform, by the invertible change on each pair. For each fixed $v_I$ the two chain test sets are fixed. For every chain, $T$ is uniform except for its initial forced zero, by the unit subdiagonal. Thus their two masses cost at most twice the corresponding binomial product. Summing over $v_I$ gives the required expectation with factor two. This also applies in the small case with $Q_c=1$.

As the additional price use the sum of counts divided by $2^\ell Q_c Q$ on positive profiles, then divided by twice the number of these profiles including widths. Zero denominators have zero counts for every choice by the mean argument. There are polynomially many profiles. The initial mean is at most one, so the final price at most two gives (F1). For conditional means enumerate nonzero tags. Their type and tested sets are determined. Each test on a free or chain row is fixed or fair according to the remaining free bits, independently across rows. Thus shifted binomial masses suffice and only polynomially many denominators of polynomial bit length are needed.

**Work and layouts.** The extension tables times their deterministic arguments number at most $2^{\ell+o(h)}$ for one entering pattern, since the masks off $I$, deterministic arguments and $v_I$ use at most $\ell-d-r+r-1+d$ bits. The table counts and dimensions meet §2.2 with $b=h$. Each trial column and each random-space argument use at most $h$ bits. The count price scans at most $2^\ell$ tags per trial. Do this separately for the pivot flags, at most $4k$ group flags and $d$ entering bits on $I$. Only the two uncertainty totals in the ungrouped pool and reserve matter, inserting the free rows in order. The whole preparation fits
$$
 2^{2h+2\ell+4k+d+o(h)}\le 2^{3h+o(h)}.
$$

Schedule all allocations, permutations, widths, window starts and rotations. Each choice is from a constant family. At fixed layout and width, fixing $q_I$ partitions the pivot domain and determines the deferred member of each active pair and the selected member of every group. Fixing the remaining retained outputs then partitions each part. Free axes can therefore vary between parts while preserving total size. No flags or private test matrices index stored dictionaries. The raw side reproduces every choice from its entering history and tag.

### 3.3.3. Privacy and dictionary size

The first graph is uniform given $y$ by the triangular affine bijection on $(E,D_0)$ in (3). Its second block $\Delta$ determines $D_0$ after removing $\operatorname{diag}(y)G$. The first block then determines $E$ after removing $\Delta M_a$. At every later prefix, given all earlier coins and the target, $D\mapsto BL^{-1}$ is a bijection, so the entire stage uses independent uniform graph matrices even when activity, stopping, $G,J$ and order choices depend on the true branch. Inactive first projections may draw a uniform graph and independent uniform raw-side seeds. On side 2 the joint initial seeds $(r,E,D_0)$ are independent uniform because $r$ is uniform given $E,D_0$. The whole raw enumeration is determined by those seeds, its pattern, public data and all the independent $D$'s. A guessed history computes everything it needs, including stopping, without true discrepancy values. Both marginal list laws therefore hold jointly across all scheduled prefixes, including dummies and repeated visits. Only the privately chosen correction needs to satisfy (H). No valid target has to be found for a dummy.

At the first projection one full Walsh dictionary in physical coordinates suffices for the window. Its graph uses $2^{h-\ell}$ reads per candidate. On later projections, fix a history of widths, public layout choices and mesh indices. Exclude the slots, activity flags, table counts and candidate from these storage indices. Each next order is then determined by its slice, including $L$ in the mixed ranges and any selected members computed from fixed output bits. The bases of §3.2.1 are common to all patterns and candidates at each partition and chunk, and those of §3.2.2 are common at each H layout. No stored dictionary depends on the flags, $X$, $Y$ or the private masks. At a given level, after adding any padding, the domains of size $2^{N+d}$ have total size at most $2^{h+1}$ per such history by the partition property. Each domain uses one full transform shared across slots, with $2^{N+d-\ell}$ graph reads per visit. The number of layout histories is bounded by an absolute constant. In particular, selecting a prefix in an exponentially large list of labels contributes only the size of that label's own padded chunks. All tables of counts, candidates and slot factors multiply the number of visits per slice by at most $2^{o(h)}$ at bounded depth. Thus the side-1 list has at most $2^{(1-e)h+o(h)}$ entries and each side stores $O(2^h)$ cells per split. The raw bound in (8) is proved in rates.md.

**When only the raw side has the pattern.** Make the following padding on side 1 at every hidden visit. For each window always take exactly $\ell+1$ candidate copies in the mixed ranges and one in H. In the mixed ranges include all physical partitions, chunks and their prefixes. In all ranges run all first table count vectors in the ambient alphabet, without checking the pattern margin or (H) for inclusion on this side. Include all width-grid possibilities, retaining the indicated order of slots. Thus the numbers of copies and count indices change by at most polynomial factors, with constant width choices. Include the remaining layouts and dummy descendants specified above. Invalid or unselected labels of this padded schedule have zero coefficients. No counterpart on side 2 is required for these additional dummies. On the raw side use exactly the tests already specified, including (H) and the $U$ margins. Match each actual history by its labels on both sides.

For clarity, the first physical Walsh addresses use the unaltered order of the suffix frequencies. For fixed $U$ and a given candidate the slope in its own basis is uniform, and conversion of the pivot frequencies by its invertible inverse transpose preserves the uniform physical slope law. The same is true on H, which has fixed first coordinates. Extra first dummies take independent uniform physical slopes. Later graph addresses require only the scheduled indices, fixed values and current slope. The chunk basis at its partition and width, the H quotient basis, and the maps $M$ at their sizes work for all entering patterns. The unexposed flags and test matrices can affect which slopes are used on true visits, but these slopes still have the joint conditional uniform law established above. Thus the entire ordered graph list has a common distribution for all $U$. This assertion concerns addresses only. Coefficients throughout are private. The extra graph copies share the same dictionaries and change log list lengths by $o(h)$.
