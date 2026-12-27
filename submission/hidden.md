# Section 3. Physical partitions and three further projections

This file describes the split in §3 of proof.md. The rates and their certificate follow in rates.md. The graph schedule includes the padding of §3.3.3 on every visit. As in §1 use the whole-size fallback on failure of any required public comparison, construction or eventual capacity. Dummy visits always remain scheduled.

## 3.1. Supported arrays and the hidden pivot

Write $h$ for the root hidden length. Here $e$ is the grid point $w$ of §3. Put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$ for $0<e\le.195$. Within the special region of §4 take its chosen cyclic window $T$ of length $\ell$ as local pivot, complementing its bits. The other $h-\ell$ positions of the hidden address form the fresh suffix in order. The local target pivot is $a=\mathbf1+\zeta_T$. Write $U$ locally for the four-symbol pattern on $T$ prescribed in §4, including the constant pattern when prescribed. Only the raw side needs it.

Use the ranges
$$
 \mathrm A:\ (0,.0627],\qquad
 \mathrm B:\ (.0627,.07427],\qquad
 \mathrm H:\ (.07427,.195].
$$
In A and B, called mixed, screen the local anchor on just the §2.1 slab $||a|-d'|\le\tau'$. The construction in §3.2.1 covers every such anchor. In H apply the basic §2.1 procedure without root terms to obtain $R',Z'$ and screen on the successful local slab anchors. All screening sets have fraction $1-o(1)$ of the respective uniform cubes. In each case the array is zero on failed local labels by §4 of proof.md, even after any linear combinations in the other factors. These are exactly the support and target hypotheses needed in §2.3.

In this file a pattern symbol $j=2r+u$ encodes two bits. The active target satisfies
$$
 \mathbb E\mathcal D(A,U)\le\widehat D+10^{-10}. \tag{H}
$$
Use the costs and threshold of §4, sampling a position in $T$ uniformly. The choice of window there proves (H). Other array entries need only pass the support screens.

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
2. Fix the retained pivot outputs of $v+\Lambda Jv$ with a diagonal binary $\Lambda$. At most $S(h)\cdot2(h+1)^{8192}$ nonzero tags having selected this width are possible. The bound is uniform over offsets and masks. In stage 2 we require it only for masks zero on the inherited positions. In the mixed step the tested classes and output order for this assertion are those on an actual term of (5), with the entering data fixed and the corresponding control discrepancies.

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

Use this rule for $0<e\le .0627$ and $.0627<e\le .07427$. Put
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

**Raw lists.** Use the first guesses of §§3.2.1–3.2.2 on side 2. They give a table, a slice, a known word with an uncertainty set and a slot. Keep the raw dictionary on the original $h$ positions. At later stages use the order and matrix choices computed from the guessed history. Loop over nonzero $v$, computing its width and profile (on the mixed second step first guess the specified control discrepancies of §3.3.2, keeping them in the enumeration below) and using $Z(v)=\{i:(Jv)_i=0\}$. In the pivot enumerate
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

### 3.3.1. The second pivot and its controls

On H use the basic rule throughout. In A and B we describe lengths in bits. Write $d=k_{t,w}$ for the number of certain inherited positions $I$ and $L$ for the label of the current chunk. Besides $I$, the stage-2 pivot contains all $b=|L|$ special positions and $m_{\rm b}=\ell-d-b$ ordinary positions from the tail of length $n_0=h-2\ell$. Let $\beta=w/n_0$ be the fraction of entering uncertainties in that **entire** tail. The tail positions outside the pivot form the pool. The $\ell-b$ matched positions indexed by $\mathcal O$ form a separate reserve. Neither the tail permutation nor the group allocation uses the reserve.

Use $a_2=g_2,a_3=g_3$ of §3.2 and the following parameters.
$$
 \eta=.413,\qquad \nu=.505,\qquad \sigma_P=.41504.
$$
~~~
range a2     a3     r2      r4      rS      sigma2  sigma4  sigmaS
A     .0834  .1175  .059618 .096381 .087957 .219029 .564445 .219837
B     .0863  .122   .057800 .093283 .085007 .220577 .572004 .222989
~~~

In the **small case** $d<.04\ell$ use no pivot pairs and no pool groups. Put $b_P=k_2=k_4=k_S=k=0$ in what follows. In the **paired case** $d\ge.04\ell$ put $b_P=\lfloor a_2\ell\rfloor$ and use $b_P$ disjoint ordered pairs at the start of the ordinary part of this pivot. This fits since $2a_2<.20$. These pairs will determine which ordinary positions to defer. The groups described next are disjoint from the pivot and supply positions for stage 3.

**Allocation.** In the paired case use pool groups of kinds $j=2,4,S$, with sizes $b_j=2,4,4$ respectively. Kind S has one fresh control in $L$. Maximize
$$
 \beta\sum_j r_j k_j,\qquad
 k=\sum_j k_j\le(1-a_3)\ell,\qquad k_S\le\eta\ell,\qquad
 \beta\sum_j\sigma_j k_j\le d-\sigma_P\beta b_P \tag{17a}
$$
over nonnegative counts $k_j$ on the $\lceil h/Q_0\rceil$ mesh. Require $k_S=0$ if more than a fraction $\nu$ of $L$ is uncertain. The right side of the dimension constraint is nonnegative since $\sigma_P a_2<.04$. Take all group counts zero at $\beta=0$, keeping the pivot pairs. Here and at stage 3, for a minimum cyclic window on a list of length $N>0$ use just the starts $\lfloor iN/Q_0\rfloor$ from zero for $0\le i<Q_0$, with the averaging bound of §3.3. Use the empty window for length zero. Choose $k_S$ distinct controls by this rule on $L$, minimizing the number uncertain and assigning them in order to the S groups. This fits since $\eta<b_s$. At most $\nu k_S+h/Q_0+1$ are uncertain. Put $I$ first in the pivot, then these controls, the other positions of $L$ in order and the ordinary positions. All controls are retained at every trial width. In the pool place the groups consecutively by kind $2,4,S$ and leave the rest ungrouped. The ungrouped part has size
$$
 n_q=n_0-m_{\rm b}-2k_2-4k_4-4k_S\ge h-7\ell\ge .475h.
$$

**Control symbols.** At each tuple of counts and $d$ use a public binary matrix $M$ of size $m_c$ by $d$, with $m_c=k_2+3k_4+2k_S+b_P$. Use one, three or two rows per pool group respectively and one row $B_j$ per pivot pair, even when there are no pool groups. For a group write $B$ for its block of rows. On a pivot output $q$ use the symbol $b(q)=Bq_I$ in the first two kinds and $b(q)=(Bq_I,q_t)$ in kind S, where $t$ is its fresh control, the low bit. Use binary integers with addition by exclusive or and dot products by parity of the bitwise intersection. Number the members from zero. The member selected for stage 3 is $s_j(b(q))$ using the lists in argument order
$$
 s_2=(0,1),\qquad s_4=(0,0,1,2,1,3,2,3),\qquad
 s_S=(0,1,2,1,3,0,2,3).
$$
Write $x=b(X_P)$ for the entering symbol and label each fresh control K if certain, U if uncertain. The U here is a control status, separate from the prediction word. For pivot pair $j$ let $x_j=B_jX_I$. Number its members 0 and 1 and call member $x_j$ the origin $o_j$, the other the partner $t_j$. A width $r$ uses precisely pairs $j\le r$ as active pairs. These designations can affect the private mask rows. Stored layouts only need the scheduled choices and the retained outputs, as detailed below.

**Representative permutation.** Order all $n_0$ tail positions by a permutation from a public family of bounded size. The first $m_{\rm b}$ positions enter the pivot, with any pairs consecutive at the start, followed by the pool in the prescribed order. Before choosing a permutation all entering symbols and statuses used above are fixed, since they use just $I$ and the positions in $L$. Call the entering uncertainty indicators flags. Use the first permutation meeting all the following tests, within $h/Q_0$ in each **count**. On $c$ blocks of size $j'$ the desired count of flag word $F$ is
$$
 c\,\beta^{|F|}(1-\beta)^{j'-|F|},
$$
with the continuous convention at 0 and 1.

* Test every word in each group class given by kind, $x$ and control status if applicable. Test the total flags in the ungrouped pool as singletons.
* At every trial width in the paired case test every two-bit word in each class of pivot pairs specified by $x_j$ and active status. Test the total flags among the other ordinary pivot positions.
* In the small case test the total flags in each of the retained and deferred ordinary portions at every trial width, with the trailing $r$ ordinary positions deferred.

For one count under a random permutation the expectation differs from the display by at most $6c/n_0\le6$, by comparing at most four draws with replacement to sampling without replacement until a repeat. Expose the permutation one image at a time. The conditional expectations for two next images differ by at most two by coupling completions by a transposition, affecting at most two blocks. The successive differences of conditional means have absolute value at most two and conditional mean zero. Their conditional exponential moments at $t$ are bounded by $\cosh(2t)\le\exp(2t^2)$ by convexity and the series. Multiplying these bounds and optimizing Markov's inequality gives two-sided tail $2\exp(-z^2/(8n_0))$ at distance $z$. Taking $z=h/(2Q_0)$ and summing over the fixed number of tests, including at most $Q_0+1$ widths, gives failure probability at most $\exp(-h/(64Q_0^2))$ eventually.

There are at most $2^{n_0+4k+b_P}\le2^{2h}$ inputs of flags and class assignments. Greedily choose each permutation minimizing the conditional expected number of still uncovered inputs it misses, image by image. Each round leaves at most the stated failure fraction of those uncovered at its start, so $256Q_0^2$ rounds suffice eventually. Given partial images and a fixed input, all remaining flag words with the prescribed number of ones are equiprobable. Enumerate at most $2^{n_0}$ such words and count failures exactly. The possible denominators are binomial coefficients indexed by the number of remaining ones, so even their product has polynomial bit length. The total work is $2^{2n_0+4k+b_P+o(h)}\le 2^{3h+o(h)}$. Check coverage publicly and schedule every family member.

### 3.3.2. Masks and the next two pivots in A and B

**The second pivot tests.** Use (5) with the following linear $J$. Write $\mathcal C$ for the $k_S$ controls. In a pivot pair put
$$
 z_j=B_jv_I,\qquad u_j=v_{o_j},\qquad s_j=v_{o_j}+v_{t_j}.
$$
Here and below $s_j$ without an argument denotes a pair sum. Use the test $(Jv)_{o_j}=z_j$. Form a word $Z$ consisting of $s_1,\ldots,s_{b_P}$ followed by the individual inputs at the other fresh noncontrol pivot positions outside the pairs in reverse pivot order. Put $M_0=\ell-d-k_S$. The $M_0$ fresh noncontrol inputs have equivalent coordinates $(u,Z)$, with $u=(u_j)_j$ and $Z$ having length $M_0-b_P$. Use a strictly lower triangular chain $T=J'Z$ of this length with unit subdiagonal and free entries farther below it. The $T$ entries are the tests of the partners in order and then of the corresponding individual positions. Give each control a free row on all $(u,Z)$ and use zero rows on $I$. In the small case $u$ is empty and $Z$ starts with the ordinary inputs in reverse order.

The order $I$, pairs successively, individual positions in chain order, then controls is triangular with zero diagonal. In particular a partner test uses only earlier pair sums. Thus $I+\operatorname{diag}(Y_P)J$ in (5) is invertible for every discrepancy. Use canonical pivot coordinates in the graph, with this triangular construction converted back to those coordinates.

**The remaining tests.** Use zero $G$ rows on certain positions. A free $G$ row uses all $\ell$ inputs. Use free rows on the uncertain positions in the ungrouped pool and reserve. For the uncertain group members use the following rules.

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

**Retained outputs and widths.** Given an entering history choose the pivot, layout, permutation and all masks before its graph draw. At a nonzero tag $v$ let $\zeta$ denote the discrepancy in the pivot output of (5) on retained positions. Its support is confined to surviving uncertain retained positions. Use the true discrepancy on an actual term. On the raw side first guess $\zeta_t$ on every surviving U control, setting it zero on all other controls. Thus
$$
 q_I=X_I+v_I,\qquad q_t=X_t+v_t+\zeta_t\quad(t\in\mathcal C)
$$
are known at every trial width. In particular the selected member in kind S is $\pi_x(s_S(w+\zeta_t))$ with the discrepancy added in the low bit, since $T_x$ fixes 1. A group member remains uncertain precisely when initially uncertain and its own test is zero, even if selected.

At a trial width $r$ on the stage-2 grid defer in each active pair $j\le r$ the member numbered
$$
 B_j q_I=x_j+z_j .
$$
Thus it is the origin when $z_j=0$ and the partner otherwise. Retain the other member and both members of the inactive pairs. Keep the retained positions in pivot order, starting with $I,\mathcal C$, and append the deferred positions in increasing pair order. In the small case simply defer the trailing $r$ ordinary positions. In each case the order is determined by the width and $q_I$ for this layout. The graph uses its initial order before this reordering.

For a pool group the pattern consists of the kind, $x$, control status if applicable, and incoming flag word. Its base symbol is $Bv_I$. In kind S also use the effective low bit $v_t+\zeta_t$. For a pivot pair the pattern consists of $x_j$, active status and the two incoming flags in member order. Its base symbol is $z_j$. Form the joint counts of patterns and base symbols, also recording the effective low bit in each S count. These counts are the full type. The base type omits the low bits by summation.

For this width form $Q=Q_{\rm free}Q_{\rm pivot}$ by multiplying $q(a,i)$ of §3.2 over the following disjoint sets of tested rows, where $a$ is the set size and $i$ the number of zero tests. Empty sets contribute one.

1. In $Q_{\rm free}$ count free rows on uncertain positions separately in the ungrouped pool, the reserve, the selected group members and the unselected group members.
2. In $Q_{\rm pivot}$ count $T$ tests on uncertain retained positions and on uncertain deferred positions separately. In addition count control tests separately for each class $g$ of U controls given by the group pattern, base symbol and effective low bit. There are at most $8\cdot16\cdot4\cdot2=1024$ such classes.

Only the pivot-pair origins have their tests prescribed on the fresh noncontrols. Omit these origin tests from the products. Free rows at pool group origins still count. Choose the largest width with $2^r Q\le1$, including zero. Between successive trials only the two $T$ sets can change. Each newly activated pair transfers at most one partner between them. The small case transfers at most one position per unit of width. Now guess all remaining discrepancies on surviving uncertain retained positions, including any such origins, keeping the initial control guesses. The actual term has its own such history, giving exactly its partition of the tests and its chosen width.

Write $r_0$ for the zero count on the retained $T$ set, $r_o$ for the number of initially uncertain retained origins with $z_j=0$, and $r_g$ for the zero count in U class $g$. Among the $r_g$ record also the number $z_g$ of ones in their discrepancies, for counting only. The full type determines $r_o$ and all set sizes in the products. The type and the counts determine the numbers of surviving uncertain prescribed group members, selected and unselected. Indeed within a U class the pairs of control test and discrepancy $(0,0),(0,1),(1,0)$ have multiplicities $r_g-z_g,z_g,|g|-r_g$. The base symbol and effective low bit then determine $w$ for the prescribed rows in each of these cases. All prescribed tests for the other groups follow from their symbols alone.

**Stage 3.** Put first the $k$ selected members in group order. Complete the pivot with a minimum cyclic window of length $\ell-k$ in the ungrouped pool of size $n_q$. Apply the trailing rotation of §3.3 to this window alone. Its size is at least $a_3\ell$, enough for every third deferral, so all selected members are retained. The suffix consists of the unselected group members, the complementary cyclic order of the ungrouped pool, the reserve and **all** positions deferred at stage 2, in their respective orders. A deferred origin is treated like every other such position. Each position carries its current known part, uncertainty flag and true discrepancy on real histories. Stage 3 now uses the basic tests of §3.2, including the $G$ tests on uncertain positions in this suffix. A deferred axis is still an unfixed axis of the same slice, so putting it into the suffix needs no extra slot. If stage 4 is used, take the stage-3 deferral as inherited and apply the basic rule.

**Choosing the symbol matrix.** For each width and assignment of patterns, and every nonempty class $\mathcal T$ of $m_c$-bit words with specified base type, require
$$
 2^{-d}|\{v_I:Mv_I\in\mathcal T\}|\le
 S(h)\max(2^{-d},|\mathcal T|/2^{m_c}). \tag{K}
$$
Use §2.2 with bound $h$ on indicators of $\mathcal T$ in the $m_c$-bit space, with no deterministic coordinates. Double with all $d$ columns of $M$. The final mean is $2^d|\mathcal T|/2^{m_c}$, so the general load bound at zero gives (K), including $d=0$. This one construction covers all entering symbols, even when these will depend on the resulting $M$. The active pairs at a trial width are specified by their indices. Thus there are at most $2^{3k_2+7k_4+8k_S+3b_P}\operatorname{poly}(h)$ tables by counting the pattern bits and the possible count vectors. Trying every column against every argument uses
$$
 2^{5k_2+13k_4+12k_S+5b_P+o(h)}\le 2^{h+o(h)}
$$
since $k\le.89\ell$, $b_P<.087\ell$ and $\ell\le .075h$. With no groups and no pairs use the empty matrix.

**Choosing the remaining columns.** For a fixed entering pattern, use the load procedure of §2.2 with bound $h$ for all the following extension tests together with the additional count price below. Use the basis $v_I,u,Z,v_{\mathcal C}$ for the free rows. Fix free entries in columns outside $Z$ first, one column at a time. Then choose columns of $Z$ in descending order, taking the free chain entries, the control entries and the free-$G$ entries of each column together. The prescribed rows follow from these choices. We verify both required properties.

**Extensions at the second pivot.** Fix a positive trial width $r$, an affine offset, a diagonal discrepancy mask $\Lambda$ zero on $I$, and the retained output in (5). In particular $v_I$ and the control outputs are fixed. This fixes the pair orientations at the output, the effective low bits and all sets of tests. Only mask entries on retained positions matter. At an active pair use $s_j$ as free input. If the partner is retained then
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
Here $\Lambda_R$ uses the corresponding partner or individual masks. The last line has an offset and two rectangular diagonal matrices determined, apart from the offset, by the active orientations and retained masks. It is empty in the small case. The inverse exists by triangularity. Next form the control tests $T_{\mathcal C}$ on $(u,Z)$ and use $v_{\mathcal C}=a_{\mathcal C}+\Lambda_{\mathcal C}T_{\mathcal C}$. Finally form $G_{\rm free}v$ on the whole tag.

Fix $Z_r$ to either value and change the other $r-1$ free inputs to $T_{2:r}$ by the unit lower triangular matrix $J'_{2:r,1:r-1}$. We need the effective columns of this new word into
$$
 (T_R,\ T_{\mathcal C},\ G_{\rm free}v).
$$
At column $i<r$ they are known and uniform under a uniform trial, even conditional on the new entries of $J'_{DD}$. Indeed, first consider the coefficient on $Z_i$ before the change of variables.

* The column into $T_R$ is the new free column on $R$ acted on by the fixed invertible $(I+J'_{RR}\Lambda_R)^{-1}$. The forced subdiagonal is inside $D$.
* This determines the column into $Z_R$. The column into $u$ is known from $K_1,K_2$ and the conditioned entries on $D$. All direct control columns on $u,Z_R$ are already fixed. Thus the new direct column on $Z_i$ into $T_{\mathcal C}$ adds an independent uniform translation.
* This also determines the column into $v_{\mathcal C}$. All free-$G$ columns on $u,Z_R,v_{\mathcal C}$ are already fixed. The new free-$G$ column on $Z_i$ gives a further independent uniform translation.

The change of variables adds to this stacked column a combination of the already fixed columns for $Z_{i+1},\ldots,Z_{r-1}$, using the inverse column as in §3.2. The coefficients need only chain entries in columns $i$ and later. The effective columns are independent of all unchosen lower-index columns, the value of $Z_r$ and the affine offsets.

Prepare tables for each width, $v_I$, control output word, retained mask off $I$, and passing tested count vector. No other retained output or offset need index the table. Use $T_{2:r}$ as deterministic arguments and the displayed stacked outputs as random-space arguments, allowing unrestricted coordinates for unused tests. Begin with the indicator of the count tests, treating $T_1$ as zero. The combined dimension is at most $h$ since the pivot tests use at most $\ell$ coordinates and there are at most $h-2\ell+d$ free rows. Double at each $i<r$ with the effective column and unit shift in deterministic argument $i$, leaving the table unchanged otherwise. At the end all deterministic shifts occur. The single forced zero costs at most a factor two in the initial density, so the final mean at every deterministic argument is at most $2^r Q\le1$. This holds also for $r=1$, with no doubling. The load at the affine offset and zero deterministic argument bounds compatible extensions for the chosen $Z_r$.

For a given retained output only its one $v_I$ and control output word apply. The mask on retained positions is fixed in property 2. There are at most $(h+1)^{1030}$ vectors of tested counts and two choices of $Z_r$. Thus §2.2 gives property 2 with the stated $2(h+1)^{8192}S(h)$ slots. At width zero the whole output determines the tag by triangularity. This also explains why no slots are charged for guessing control discrepancies on the raw side.

**Counting tags and guesses.** For each trial width let $Q_c$ be the probability of the specified full type for a uniform $v_I$, using all symbols of $Mv_I$ together with a separate uniform word of $k_S$ effective low bits. Compute it by enumeration. For each trial width, full type, tested count vector and vector $(z_g)$ require that the number of pairs of a nonzero tag and a permitted retained guess at that width be at most
$$
 \operatorname{poly}(h)\,2^\ell Q_c Q_{\rm free}\,2^{r_0+r_o}
 \prod_g\binom{r_g}{z_g}
 \left(Q_{\rm pivot}+2^{-M_0}\mathbf1_{\mathrm{zero}}\right). \tag{F1}
$$
The indicator requires that every test counted in $Q_{\rm pivot}$ be zero. It imposes no condition on origins. Choosing the largest passing width can only reduce the count. The exceptional summand plays no part in choosing a width.

First average over the free $G$ rows for a fixed nonzero tag, pivot tests and guess. The four sets have sizes determined by the full type and the entering pattern, so their binomial mass is exactly $Q_{\rm free}$. The remaining tag sum can now be enlarged to all tags, using $2^\ell$ times the uniform law. Under this law the coordinates $v_I,u,Z,v_{\mathcal C}$ are independent uniform words by the bijection on each pair. For nonzero $(u,Z)$ the free control rows supply independent fair tests given the inputs and chain. For this contribution, after replacing those tests by fair bits, enlarge the sum on $(u,Z)$ to all words. For every fixed chain the vector $T$ is then uniform except for its forced first zero. The joint law of the chain and control tests in this upper bound costs at most twice uniform mass. Separately $(u,Z)=0$ contributes mass $2^{-M_0}$ at the all-zero chain and control tests. Both calculations leave the independent uniform $v_I,v_{\mathcal C}$.

For any fixed guessed discrepancy bits on the controls, changing $v_t$ to $v_t+\zeta_t$ there is a bijection. Make this change in the sum over tags and guesses **before** imposing the counts on control discrepancies. Now fix $v_I$ and the effective low bits. They determine the full type, all tested sets and the retained positions. The type contributes probability $Q_c$ on summing these inputs. For each such partition the fair test law contributes $Q_{\rm pivot}$ and the exceptional law requires all tested zeros. Given the tested outcomes, each surviving uncertain retained chain position or origin gives two guesses, and each class $g$ gives $\binom{r_g}{z_g}$ choices. This proves the mean bound with factor two, including the small case with $Q_c=1$, $r_o=0$ and no controls.

Use as the additional price the sum of the counts divided by the right side of (F1) without its polynomial, divided in turn by twice the number of positive profiles including widths. Zero masses have no pairs by the mean bound on the finite uniform trial space. There are polynomially many profiles since the alphabets are fixed. The initial price is at most one, so the final price at most two gives (F1) with polynomial four times the number of positive profiles. For its conditional expectation enumerate nonzero tags and candidate retained guess words with zeros elsewhere. Given a tag and guess the tested partition is known. Require a zero test wherever a one is guessed, rejecting guesses outside the allowed positions or inconsistent with the origin tests or counts. For each chain, control or free-$G$ row the output on the fixed tag is fixed or fair under the unchosen bits in its transformed input coordinates. These rows are independent. Thus the remaining joint probabilities use shifted binomial sums after accounting for any forced tests. Prescribed group rows enter none of these tests. All ratios have polynomial bit length and only polynomially many denominators are needed.

**Work and layouts.** For one entering pattern the number of extension tables times deterministic arguments is at most $2^{\ell+k_S+o(h)}$. Indeed the retained masks off $I$ and the deterministic arguments use at most $\ell-d-r+r-1$ bits, and $v_I$ and control outputs add $d+k_S$. In particular $z_j$ on every pair is determined by $v_I$. The table count and dimension conditions of §2.2 hold with $b=h$. At most $\ell$ column steps are needed. A trial column uses at most $h$ bits, as does the random-space argument of each table. The count price enumerates at most $2^{2\ell}$ tag and guess pairs per trial. Prepare separate choices for the pivot flags, the at most $4k$ group flags and the $d+k_S$ entering bits on $I$ and the controls. These include everything needed to determine the origins. For the ungrouped pool and reserve only the two numbers of uncertain positions matter, with rows inserted in order. Thus the total work fits
$$
 2^{2h+2\ell+4k+d+2k_S+o(h)}\le 2^{3h+o(h)}.
$$

Schedule all counts on the allocation grid, control window starts, permutation indices, widths, window starts and rotations. Each choice is from a constant family. At fixed choices and width, fixing $q_I$ first partitions the pivot domain. In each part the deferred member of each active pair is determined by $B_jq_I$. Fixing the remaining retained outputs then partitions that part, with the free axes possibly different in different parts. The stage-3 selection uses only the scheduled layout, $M$ and the retained $q_I,q_t$. In this way all children partition the parent slice. The flags, entering symbols and tags can affect activity and mask rows privately. They never index a stored dictionary. Every guessed history can reproduce the choices from its own entering data and guesses.

### 3.3.3. Privacy and dictionary size

The first graph is uniform given $y$ by the triangular affine bijection on $(E,D_0)$ in (3). Its second block $\Delta$ determines $D_0$ after removing $\operatorname{diag}(y)G$. The first block then determines $E$ after removing $\Delta M_a$. At every later prefix, given all earlier coins and the target, $D\mapsto BL^{-1}$ is a bijection, so the entire stage uses independent uniform graph matrices even when activity, stopping, $G,J$ and order choices depend on the true branch. Inactive first projections may draw a uniform graph and independent uniform raw-side seeds. On side 2 the joint initial seeds $(r,E,D_0)$ are independent uniform because $r$ is uniform given $E,D_0$. The whole raw enumeration is determined by those seeds, its pattern, public data and all the independent $D$'s. A guessed history computes everything it needs, including stopping, without true discrepancy values. Both marginal list laws therefore hold jointly across all scheduled prefixes, including dummies and repeated visits. Only the privately chosen correction needs to satisfy (H). No valid target has to be found for a dummy.

At the first projection one full Walsh dictionary in physical coordinates suffices for the window. Its graph uses $2^{h-\ell}$ reads per candidate. On later projections, fix a history of widths, public layout choices and mesh indices. Exclude the slots, activity flags, table counts and candidate from these storage indices. Each next order is then determined by its slice, including $L$ in the mixed ranges and any selected members computed from fixed output bits. The bases of §3.2.1 are common to all patterns and candidates at each partition and chunk, and those of §3.2.2 are common at each H layout. No stored dictionary depends on the flags, $X$, $Y$ or the active control tests. At a given level, after adding any padding, the domains of size $2^{N+d}$ have total size at most $2^{h+1}$ per such history by the partition property. Each domain uses one full transform shared across slots, with $2^{N+d-\ell}$ graph reads per visit. The number of layout histories is bounded by an absolute constant. In particular, selecting a prefix in an exponentially large list of labels contributes only the size of that label's own padded chunks. All tables of counts, candidates and slot factors multiply the number of visits per slice by at most $2^{o(h)}$ at bounded depth. Thus the side-1 list has at most $2^{(1-e)h+o(h)}$ entries and each side stores $O(2^h)$ cells per split. The raw bound in (8) is proved in rates.md.

**When only the raw side has the pattern.** Make the following padding on side 1 at every hidden visit. For each window always take exactly $\ell+1$ candidate copies in the mixed ranges and one in H. In the mixed ranges include all physical partitions, chunks and their prefixes. In all ranges run all first table count vectors in the ambient alphabet, without checking the pattern margin or (H) for inclusion on this side. Include all width-grid possibilities, retaining the indicated order of slots. Thus the numbers of copies and count indices change by at most polynomial factors, with constant width choices. Include the remaining layouts and dummy descendants specified above. Invalid or unselected labels of this padded schedule have zero coefficients. No counterpart on side 2 is required for these additional dummies. On the raw side use exactly the tests already specified, including (H) and the $U$ margins. Match each actual history by its labels on both sides.

For clarity, the first physical Walsh addresses use the unaltered order of the suffix frequencies. For fixed $U$ and a given candidate the slope in its own basis is uniform, and conversion of the pivot frequencies by its invertible inverse transpose preserves the uniform physical slope law. The same is true on H, which has fixed first coordinates. Extra first dummies take independent uniform physical slopes. Later graph addresses require only the scheduled indices, fixed values and current slope. The chunk basis at its partition and width, the H quotient basis, and the maps $M$ at their sizes work for all entering patterns. The unexposed flags and test matrices can affect which slopes are used on true visits, but these slopes still have the joint conditional uniform law established above. Thus the entire ordered graph list has a common distribution for all $U$. This assertion concerns addresses only. Coefficients throughout are private. The extra graph copies share the same dictionaries and change log list lengths by $o(h)$.
