## 4. Root projection with private sorted pairs

A projection on side 2 gives the target plus corrections. We use two coordinate systems for the same physical pivot $K'$. Storage uses its first $h$ bits for the hidden split. A private tag determines the suffix mask and reference for counting corrections.

### 4.1. Screening and storage

Set $l=\lceil\log n\rceil$, $m=l+1$. Let $b$ be twice the bit length of the bit length of $m$, $d=b\lfloor z_*m/(2b)\rfloor$, $N=m-2d$. Then $2d/m\to z_*$ and $2^{O(b\log b)}=m^{o(1)}=o(d)$. Use $\tau,r_0,h_0,h,D$ of §2.1. Require $N\ge2d$, $d<h<2d$, true eventually. Screen possible target pivots (anchors) $A$. Write $J=[d]$ for the special half and $O$ for the exterior half. With $l_J,l_O$ their weights require
$$
 |l_J-d/2|\le\tau,\qquad |l_O-d/2|\le2\tau,\qquad |l_J+l_O-d|\le\tau .
$$

**Proxy.** Pair consecutive $b$-site blocks of $J$ and $O$ in order. Require
$$
 \sum_{\text{paired blocks }B}\big||A_B|-b\big|\le R_0=\lfloor 2d/\lfloor b^{1/4}\rfloor\rfloor .
$$
Make a proxy $A^*$ of weight $b$ per block by flipping the first necessary exterior bits of the required value. It agrees on $J$ and changes at most $R_0=o(d)$ bits. Under uniform $A$ the expected sum is at most $(d/b)\sqrt{2b}/2$ by variance, so Markov loses $o(1)$.

**Windows.** Independently partition the first $Q_{\rm ph}B_0$ positions of $J$ into $Q_{\rm ph}$ blocks of size $B_0=\lfloor d/Q_{\rm ph}\rfloor$. For every positive path point $w$ of §3 put $\ell=2\lfloor wh/2\rfloor$, $k_0=\lfloor\ell/B_0\rfloor$. Require
$$
 B_0>0,\qquad 2^{80}\le k_0<Q_{\rm ph},\qquad
 3Q_{\rm ph}/d+3/k_0+10^{-11}\le10^{-10},\qquad 3\tau'/\ell\le10^{-10},
$$
where $\tau'$ is for half-length $\ell/2$. These hold eventually by $h/d\to1$ and $.195/K\le w\le.195$ with $.195Q_{\rm ph}/K>2^{80}+2$. Use all choices of $k_0$ full blocks in increasing order followed, if needed, by the first $\ell-k_0 B_0$ sites of one unused block. Leave other hidden coordinates in order. A zero start uses no window at zero. Require the bitwise complement on every window to pass the §3 slab. Chebyshev loses $o(1)$ for all slabs together since there are constantly many, including all starts.

**Rank calculation.** For $a$ fixed rows of length $h$ and rank $r$ followed by $v$ independent uniform rows, the mean numbers of nonzero right and left kernel vectors are
$$
 (2^{h-r}-1)2^{-v},\qquad 2^{a-r}-1+2^a(2^v-1)2^{-h}.
$$
Each nonzero old right kernel vector survives with probability $2^{-v}$. Each row combination involving a new row is uniform. In the matrix searches below choose each row to minimize the mean under uniform completion. By averaging this cannot increase the objective.

Take $H_\circ=\begin{pmatrix}I_h\\ B_\circ\end{pmatrix}$ with $2d$ rows. For $B_\circ$ use the left count on rows indexed by ones of $A$, averaged over all screened $A$ (fallback if empty). The identity rows present are independent, so the initial mean is at most $2^{d+\tau-h}=o(1)$. Trying all $2^h$ rows against all screened pivots costs $2^{3d+o(d)}$. Discard rank failures, each costing at least one. More than half the cube eventually remains. Require at least $2^{l-N}$ retained pivots. Embed the zero-padded database in the first $2^l$ pairs of retained pivot and $N$-bit suffix, pivot first, with unused entries zero. Divide $i-1$ by $2^N$ for zero-based pivot rank and suffix.

Put $I=[h]$, $Z=\begin{pmatrix}0\\I_D\end{pmatrix}$ and let $\pi$ take the first $D$ coordinates in $[Z\mid H_\circ]$. The storage inverse at $p=\pi K'$, $\zeta=K'|_I$ is
$$
 K'=Zp+H_\circ\zeta=(\zeta,p+B_\circ\zeta).
$$

### 4.2. Coupling two orders with fair bits

Divide the first $2d$ row labels of an $N\times h$ matrix into consecutive blocks of $2b$, one per proxy block. A first object bijects its labels to the sites. A second object takes an occurrence from a public list of perfect matchings of the labels, orients each pair and orders the pairs by special site. For compatibility, assign the pair's first endpoint to special site $i$ if $A_i=1$ and its second otherwise. Assign unused first endpoints to exterior proxy ones and unused second endpoints to exterior proxy zeros.

For $t'$ special ones each second object has $g=t'!(b-t')!$ compatible first objects by the exterior assignments. Conversely color the labels of a first object by half and proxy bit. A matching must pair special ones with exterior zeros and special zeros with exterior ones. This forces orientation and order and allows $g$ of the $F=(2b)!/(2^b b!)$ matchings.

Use $M_b=10^4b4^b$ matchings with repetitions. Require the compatible count for every such coloring to be within relative $1/16$ of $M_bp_b$, where
$$
 p_b=g/F=2^b\Big/\left(\binom{2b}b\binom b{t'}\right)\ge4^{-b}.
$$
Independent uniform matchings fail some test with probability at most $2\cdot4^{2b}\exp(-10^4b/768)<1$. Indeed the count's exponential moment at $v$ is at most $\exp(M_bp_b(e^v-1))$. Apply Markov at $v=\ln(1\pm1/16)$ using $(1\pm x)\ln(1\pm x)\mp x\ge x^2/3$ on $[0,1/2]$ by differentiation. Search $F^{M_b}$ lists by integer tests in $2^{2^{O(b\log b)}}=2^{o(d)}$ bit work.

**Exact coupling.** The object counts are $X=(2b)!$, $Y=M_b2^b b!$. Take the least power of two $D_b\ge64\max(X,Y)$. Reducing a uniform seed in $[0,D_b)$ modulo either size gives laws $\mu,\lambda$ within relative $1/64$ of uniform by rounding. For analysis send each second object uniformly to its first neighbors, mapping $\lambda$ to $\nu$. Uniform second mass would give first probabilities proportional to degrees, whose mean is $Yg/X=M_bp_b$. Hence pointwise
$$
 \tfrac12<\frac{15\cdot63^2}{16\cdot65^2}\le\nu/\mu\le\frac{17\cdot65^2}{16\cdot63^2}<\tfrac32.
$$
For second objects $B$ with first neighborhood of $\mu$-mass $x$, apply these bounds there and on its complement. Then
$\lambda(B)\le\min(3x/2,(1+x)/2)\le2x-x^2$.

Match the $D_b^2$ ordered first seed pairs to $D_b$ copies of every second seed, requiring compatibility with either first object. Any subset of copies with object support $B$ has size at most $D_b^2\lambda(B)$ and exactly $D_b^2(2x-x^2)$ neighbors. This is Hall's condition. Use augmenting paths for a bijection, since failure from an unmatched copy violates the condition on reachable copies. Even for all balanced proxies the cost is $2^{o(d)}$ as $D_b=2^{O(b\log b)}$.

Independently per block draw two first seeds by fair bits and use the proxy's bijection to obtain the second seed, uniform by equal copy counts. Both marginal orders thus have index-independent laws. Schedule all $2^{d/b}=2^{o(d)}$ first occurrence combinations including duplicates and the single second order. Privately select the first compatible occurrence per block.

### 4.3. Candidate matrices and private tags

For a candidate $G_c$ of size $N\times h$ and tag $u\ne0$, each first occurrence orders the first $2d$ rows physically as $R$. Record $M=|\delta_J|$, $W_o=|\delta_O|$ for $\delta=Ru$. In second order classify the pairs of test bits on $u$ by
$$
 (u_j,v_j)=(0,0),(1,1),(0,1),(1,0),\qquad j=0,1,2,3,
$$
with counts $N_j$. Include the number $l_t$ of tail zeros on both sides. These profiles determine $s=N-|G_cu|$ as $2d-M-W_o+l_t$ or $2N_0+N_2+N_3+l_t$. Under independent fair matrix entries the bits are independent fair for each fixed nonzero tag. Thus the profile probabilities are
$$
 p'_1=2^{-N}\binom dM\binom d{W_o}\binom{N-2d}{l_t},\qquad
 p'_2=2^{-N}\frac{d!}{\prod_jN_j!}\binom{N-2d}{l_t}.
$$
Let $m_a$ count the polynomially many positive profiles on side $a$. Require of each local candidate, for every such profile,
$$
 n_a=\#\{\text{nonzero tags of this profile}\}\le16m_a2^h p'_a . \tag{P}
$$

**Public coverage.** In each block take a matching occurrence, orient every pair and mark its special endpoint. Write $J'$ for the special labels and $\mathcal U$ for first endpoints. Include every set $A'$ of labels with
$$
 |A'|\le d+\tau,\qquad A'\triangle\mathcal U\subseteq[2d]\setminus J',\qquad |A'\triangle\mathcal U|\le R_0 .
$$
This includes the actual labels of anchor ones by proxy compatibility. Order within halves and order of pairs affect neither profile counts nor ranks on the specified sets. There are at most
$$
 (M_b4^b)^{d/b}\sum_{j\le R_0}\binom dj=2^{4d+o(d)}
$$
tuples by the entropy bound. Write $L_o,L'$ for the nonzero right kernel count on the first $2d$ rows and the nonzero left kernel count on $A'$. Coverage requires $L_o=L'=0$ and (P) on both sides.

Average the following over uncovered tuples and minimize its conditional mean row by row.
$$
 8(L_o+L')+\sum_{a=1,2}\frac1{4m_a}\sum_{\text{profiles on }a}
              \frac{n_a}{2^h p'_a}.
$$
By §4.1 and the profile laws the initial mean is at most $8(2^{h-2d}+2^{d+\tau-h})+1/2<1$ eventually. Every failed tuple costs at least four. Remove successes and repeat, leaving less than a quarter each round. Require coverage within $8d+1$ candidates, ample by the tuple count.

For each tag, fixed rows give known bits, pending rows independent fair bits. Use shifted binomials on side 1 and the tail. On side 2 multiply one factor per pair averaging the corresponding symbol variable over its one, two or four completions. Coefficients in four variables give the count probabilities. Accumulate by profile before dividing, so only polynomially many polynomial-bit denominators occur. With §4.1 for both ranks, $2^h$ row trials times $2^h$ tags per tuple at polynomially many steps, including coverage checks, fit $2^{6d+o(d)}$ bit work.

**Private checks.** Privately select the first candidate covering the chosen combination's tuple. By the rank tests and row permutation both $R,H_\circ$ have full column rank and independent rows on $A$. Start $T_A$ with coordinate rows on $A$. Add $r_0$ rows by minimizing the conditional expected sum of nonzero left counts after multiplication by each matrix and the number of unchecked nonzero vectors off $A$ of weight at most $2\tau$. For independent uniform added rows each product has uniform new rows, and a surviving vector escapes $v$ more checks with probability $2^{-v}$. Thus §4.1 applies even though the products are coupled. Require publicly the initial upper bound
$$
 2\cdot2^{d+\tau+r_0-h}+(2d+1)^{2\tau}2^{-r_0}<1,
$$
true eventually. The final sum vanishes. Extend to $h$ rows increasing both ranks each time. Each failure set is a proper subspace by full column rank, and two cannot cover the space (if incomparable add one vector from each set difference). Trying all rows with $2^{o(d)}$ small vectors costs $2^{2d+o(d)}$.

Set $T'=(T_AR)^{-1}T_A$. At any physical pivot let
$$
 u=T'(K'+A),\qquad \delta=Ru,\qquad P'=K'+\delta .
$$
Then $T_A(P'+A)=0$, so $P'\supseteq A$ and the only slab word in this fiber is $A$, since another could add at most $2\tau$ ones. Also $\pi$ is injective there. Indeed $\ker\pi=\operatorname{im}H_\circ$ and $T'H_\circ$ is invertible, so the stack $(\pi,T')$ is invertible.

### 4.4. Projection and prediction

After these choices draw independent uniform $y,E,D_0$ of sizes $N$, $N\times D$, $N\times h$. For target suffix $s_*$ put
$$
 r_*=s_*+y+E\pi A,\qquad C=E\pi+(D_0+\operatorname{diag}(y)G_c)T'.
$$
Use (1) on side 2 in physical coordinates with slope $C$. Its suffix at $K'$ is
$$
 s_*+C(K'+A)=r_*+E\pi K'+D_0u+y\mathbf1_S,\qquad S=\{i:(G_cu)_i=0\}.
$$
At zero tag only the target can contribute by the fiber and slab support. Subtract every nonzero-tag term on retained pivots. Both schedules know $S$ from candidate and tag. Conditional on target and earlier choices, $(r_*,E,D_0)$ is jointly uniform since $y$ masks the shift. So is $(C,y)$ since at fixed $y$ the invertible stack makes $(E,D_0)\mapsto C$ bijective.

**Count tables.** Measure the local profile and guess the other, requiring positive probabilities and equal $s,l_t$. Schedule all integral counts below in range, including §4.1's three weight bounds on $l_J,l_O$. In $J$, let $H_j,S_j$ count anchor zeros and reference zeros in symbol $j$. Compatibility gives the following table, with $y_i'=1+K'_i$ the hidden complemented bit.
$$
 \begin{array}{c|c|c|c}
 (A_i,P'_i)&\text{count}&\delta_i&y_i'\\ \hline
 (1,1)&N_j-H_j&u_j&u_j\\
 (0,1)&H_j-S_j&v_j&v_j\\
 (0,0)&S_j&v_j&1-v_j
 \end{array}
$$
Count the two kinds of unused endpoints separately on the exterior. Impose
$$
 \begin{aligned}
 &0\le S_j\le H_j\le N_j,\qquad \sum N_j=d,\quad\sum H_j=d-l_J,\\
 &M=N_1+N_3+H_2-H_3,\qquad W_o=(H_1+H_3)+(N_1+N_2-H_1-H_2),\\
 &0\le j'\le\min(l_O,W_o),\qquad |j'-(H_1+H_3)|\le R_0,
 \end{aligned}
$$
where $j'=|\delta_O\cap A_O|$. On exterior anchor zeros of displacement $0,1$ take addition counts $0\le c_i\le n_i$ with $n_0=d-l_O-W_o+j'$, $n_1=W_o-j'$. Exterior reference weight, exterior physical weight and special physical zero count respectively are
$$
 p_O=l_O+c_0+c_1,\qquad k_O=p_O+W_o-2(j'+c_1),\qquad
 z_J=M+S_0+S_3-S_1-S_2 .
$$
Require $|k_O-d/2|\le2\tau$, $|z_J-d/2|\le\tau$, $|k_O-z_J|\le\tau$. Every correction has one true table among polynomially many.

**Prices.** Each row pair with ID $i$ specifies one table $\mathcal D^{(r,a)}(y',j)$ in symbol order. The intercept index is $r$ and the alternative is $a$. For $r=0,1$ take all $a=0,\ldots,4$ with $i=2a+r$. For $r=2,3$ take $a=5$ with $i=10,11$ respectively. The set of allowed alternatives at $r$ is denoted $I_r$.

~~~
id bit j0 j1 j2 j3
0 0 4.140616123 4.519689143 4.075267673 5.988053133
0 1 4.899606853 4.604239753 5.070090403 4.224973283
1 0 4.162043123 4.541116143 4.096694673 6.009480133
1 1 4.921033853 4.625666753 5.091517403 4.246400283
2 0 4.141686123 4.519666143 4.074024673 5.988035133
2 1 4.899606853 4.604239753 5.070090403 4.224973283
3 0 4.163113123 4.541093143 4.095451673 6.009462133
3 1 4.921033853 4.625666753 5.091517403 4.246400283
4 0 4.141716123 4.519696143 4.075274673 5.974065133
4 1 4.899606853 4.604239753 5.070090403 4.224973283
5 0 4.163143123 4.541123143 4.096701673 5.995492133
5 1 4.921033853 4.625666753 5.091517403 4.246400283
6 0 4.141576123 4.512696143 4.074974673 5.987925133
6 1 4.899606853 4.604239753 5.070090403 4.224973283
7 0 4.163003123 4.534123143 4.096401673 6.009352133
7 1 4.921033853 4.625666753 5.091517403 4.246400283
8 0 4.128290829 4.511639166 4.061933982 6.011065342
8 1 4.912114532 4.613568457 5.078412365 4.234755318
9 0 4.149717829 4.533066166 4.083360982 6.032492342
9 1 4.933541532 4.634995457 5.099839365 4.256182318
10 0 3.961302100 4.396783170 3.961302100 6.321573870
10 1 5.119145830 4.767384160 5.119145830 4.210370060
11 0 3.984152100 4.419633170 3.984152100 6.344423870
11 1 5.141995830 4.790234160 5.141995830 4.233220060
~~~
For each table suppress $(r,a)$ and put
$$
 \begin{aligned}
 d_j&=\mathcal D(u_j,j),\qquad b_j=\mathcal D(1-u_j,j)-d_j,\\
 \rho&=(b_0,b_1,-b_2,-b_3),\qquad\gamma=(0,0,b_2,b_3),\\
 D_J&=d^{-1}\sum_j(d_jN_j+\rho_j S_j+\gamma_j H_j).
 \end{aligned}
$$
Indeed $y_i'\ne u_j$ on counts $(S_0,S_1,H_2-S_2,H_3-S_3)$, so $D_J$ is the full mean, a convex combination even on guesses. Use
$$
 D_0^{\rm flat}=\max_{0\le r<4,\ a\in I_r}\frac{\mathcal D^{(r,a)}(0,0)+\mathcal D^{(r,a)}(1,0)}2=4.563073965,\qquad D_f=4.61. \tag{9}
$$

**One window for all prices.** Compute all twelve means from the scheduled counts before assigning any window. If some $D_J^{(r,a)}>D_f$, set every $\widehat D_r=D_0^{\rm flat}$ and use constant symbol zero and the first window. Its slab bounds every mean by $D_0^{\rm flat}+3\tau'/\ell$. Otherwise set
$$
 \widehat D_r=\max_{a\in I_r}D_J^{(r,a)}
$$
and use the symbol word restricted to each window as §3's pattern $U$. Privately take the first window approximating all twelve full means within $10^{-10}$. The cutoff and the four slopes depend only on counts. Each side already schedules those counts. Every width on a path uses these same slopes. At a given positive width the raw side checks (H) on all twelve tables simultaneously using the guessed hidden counts. Both sides know the resulting $B$ for use in (13). The graph schedule includes all windows and even hidden tables failing (H). The raw list tests every guess with the local pattern, also on inactive histories. No alternative index is sent. There is no new filter depending on private activity, no multiplication of layouts or slots, and the only new computations per count vector are a constant number of rational operations. Candidate generation still ignores (H).

For existence sample $k_0$ full blocks uniformly without replacement. For each price the population variance of block means is below $2$ by comparing to the midpoint of the range in §8. Two distinct draws have covariance minus that variance divided by $Q_{\rm ph}-1$ by summing over distinct pairs. Thus the sample mean has variance at most $2/k_0$. By Chebyshev the chance any of the twelve means differs from its population mean by more than $10^{-11}$ is at most $24\cdot10^{22}/k_0<1$. Omitting the tail of $J$ and appending the partial block change means by at most $3Q_{\rm ph}/d+3/k_0$ combined. Section 4.1 therefore guarantees (H) in both cases. All windows are scheduled. The pattern on each uses only the second order, candidate, tag and counts at this path point.

### 4.5. One bucket layout per width

Fix $A$, the displacement bits on exterior zeros, the symbols on special zeros and a count table on these classes. Ignoring extra checks, choose $c_i$ exterior additions and $S_j$ remaining special zeros per class. Use the resulting reference count and width
$$
 M_d=\prod_{i=0,1}\binom{n_i}{c_i}\prod_{j=0}^3\binom{H_j}{S_j},\qquad
 L_0=\lceil h/K\rceil,\qquad
 k=L_0\left\lfloor\max(0,D-\lceil\log M_d\rceil)/L_0\right\rfloor .
$$
There are at most $K+1$ widths. Apply §2.2's bucket rule with parameter $2d$ to the sets of distinct $\pi P'$ over these references for **all** such choices with slab weights. For $k>0$, $2^kM_d\le2^D$, and at zero width any image set fits. There are at most $2^{3.5d+o(d)}$ sets by $2^{2d}$ anchors, $d/2+o(d)$ exterior zeros and $d/2+o(d)$ special zeros. This fits the lemma, and scanning $2^{d+o(d)}$ additions per set plus $2^D$ trials and $2^D$ arguments per step fits $2^{6d+o(d)}$ work.

Move the first $k$ common basis directions to the end to obtain the invertible matrix $U_k$. Write $p=U_k(b_{\rm pre},g)$ for prefix of length $D-k$ and bucket index of length $k$. The target, selected orders, candidate, tag and class fix the assignments above. For each prefix, $\pi P'=p+\pi\delta$ stays in a single coset of those directions. Thus at most $S(2d)$ values of $g$ contribute. To assign slots, scan $g$ and invert the tag coordinates at $p=\pi K'$ by
$$
 \zeta=(T'H_\circ)^{-1}(u+T'A+T'Zp),\qquad K'=Zp+H_\circ\zeta .
$$
Keep retained pivots with the specified counts in order of $g$ in $S(2d)$ slots. This assigns each possible correction once, leaving unused slots inactive.

The term in a true slot is
$$
 e_\zeta\otimes e_g\otimes e_{X(g)+Y},\quad
 X(q)=r_*+EU_k(b_{\rm pre},q)+D_0u=X_0+E_0q,\quad
 Y=y\mathbf1_S . \tag{10}
$$
Here $E_0$ comprises the last $k$ columns of $EU_k$. At $k=0$ the index is empty. For any new bucket position $q$ of §6 **keep $\zeta$ fixed** and use §4.1's storage inverse with $p=U_k(b_{\rm pre},q)$. Window tests use only $\zeta$, so their failed entries vanish for every $q$ and suffix and after linear combinations in these factors, as §3 requires.

### 4.6. Scheduling and privacy

Side 1 takes every first occurrence combination, using $\delta$ locally in (12). Side 2 takes the second order once. Each uses exactly the candidates passing its own (P), with one projection per such candidate on side 2. For every nonzero tag use all §4.4 tables consistent with the local profile, then all prefixes, slots and pieces of §§4–7 in fixed local order, with the omissions and degrees of §7.

Each local order and candidate gives one copy. Pair the privately selected copies at the actual profiles, matching the other counts and slot indices. Use §4.4's joint coins there, fresh independent side-1 triples $(r_*,E,D_0)$ and side-2 pairs $(C,y)$ on other copies. Reuse these seeds throughout each copy. In each paired slot take a fresh §6 lift with its shared prefixes and fresh hidden paths per bucket piece. For an empty slot use $g=0$, zero nominal hidden index and the §3.4 dummy rule. In unpaired slots use just the local marginal, with uniform lift seeds and §3.4 padding. Give all unused terms and dummy projections zero coefficients. The client fixes correspondence and coefficients before replies and sends neither.

Condition on target and both orders. On each side the root seeds are independent uniforms across copies, including the selected one by §4.4. Given all root data each lift has the same respective marginal law by §6.3. Given parent coins each hidden path has its §3.4 marginal, using the pattern only on side 2. Thus the conditional law on either side uses only its own order. Filters, degrees, lengths and repetitions are local functions of these schedules and seeds. Section 4.2 gives index independence of each order, hence exact list privacy and the deterministic view guarantee of §9. The projection minus the corrections (10) evaluated by §§5–7 gives the target for every branch.
