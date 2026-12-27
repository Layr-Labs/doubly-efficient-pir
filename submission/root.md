## 4. Root projection with private sorted pairs

### 4.1. Fixed coordinates and screening

Set $l=\lceil\log n\rceil$, $m=l+1$. Let $b$ be twice the bit length of the bit length of $m$, using ordinary unsigned binary lengths. Take $d=b\lfloor z_*m/(2b)\rfloor$, $N=m-2d$. Then $2d/m\to z_*$ and $2^{O(b\log b)}=m^{o(1)}=o(d)$. Pad to $2^l$ database cells using the index $i-1$. Use $\tau,r_0,h_0,h,D$ of §2.1. The physical anchor $A$ has two halves $J=[d]$ and $O$ (exterior). Keep the slab $||A|-d|\le\tau$ and require $||A_J|-d/2|\le\tau$. Thus the exterior slab tolerance is $2\tau$.

Use $d/b$ blocks. Block $j$ takes the $j$-th consecutive $b$ positions from each half. Require
$$
 \sum_{\text{blocks }B}\big||A_B|-b\big|\le R_0=\lfloor 2d/\lfloor b^{1/4}\rfloor\rfloor.
$$
Correct each block to weight $b$ by flipping the first required exterior bits of the appropriate value. This always fits because a block with $t'$ special ones needs $b-t'$ exterior ones. Call this proxy $A^*$. It agrees exactly on $J$ and differs on at most $R_0=o(d)$ positions of $O$. For a uniform word the expected sum is at most $(d/b)\sqrt{2b}/2$ by variance, so the extra rejection fraction is $o(1)$ by Markov.

**Window layouts.** Fix $Q_{\rm ph}=2^{160}$. Partition the first $Q_{\rm ph}B_0$ special sites into $Q_{\rm ph}$ equal blocks of size $B_0=\lfloor d/Q_{\rm ph}\rfloor$. These are separate from the blocks used for the proxy. For every possible positive hidden path point $w$ use $\ell=2\lfloor wh/2\rfloor$ and $k_0=\lfloor\ell/B_0\rfloor$. Use as windows all choices of $k_0$ full blocks followed by the first $\ell-k_0 B_0$ positions of one unused block. Take selected full blocks in increasing order and the remaining positions of the hidden address in their canonical order. Check
$$
 B_0>0,\qquad 2^{80}\le k_0<Q_{\rm ph},\qquad 3Q_{\rm ph}/d+3/k_0+10^{-11}\le10^{-10}.
$$
These tests pass eventually since $.195/K\le w\le.195$, $h/d\to1$ and $.195Q_{\rm ph}/K>2^{80}+2$. Use all path starts including unused ones. Screen every complemented restriction for the applicable support tests at the start of hidden.md. If more than one rule applies to a length test all of them. A uniform word restricts uniformly. Thus the two slabs and all windows together reject $o(1)$ by Chebyshev and the union bound on a constant family. The sufficient size tests and the coverage checks in this section are public and use §1's fallback.

Choose a fixed matrix $H_\circ$ of size $2d$ by $h$ with column rank $h$, first $d$ rows of full row rank and full row rank on the ones of most screened $A$. For this use the §2.1 column minimization with three costs, the column-failure indicator, the nonzero left-kernel count on $[d]$, and the average such count on restrictions to the ones of screened $A$. The initial sum is at most
$$
 2^{h-2d}+2^{d-h}+2^{d+\tau-h}=o(1).
$$
Use the rank formulas there and retain only the successes. More than half the entire cube eventually survives, enough for all $2^l$ padded cells. Assign them in order to the first $2^l$ pairs of retained pivot and $N$-bit suffix, pivot first, with all unused entries zero. The client divides $i-1$ by $2^N$, looking up the quotient in the pivot table as a zero-based rank and using the remainder as suffix.

Fix a complement $Z$ giving a basis $[Z\mid H_\circ]$. Let $\pi$ take the first $D$ coordinates in this basis. Extend $[d]$ in order to an ordered set $I$ of $h$ independent rows of $H_\circ$. Given $\pi K'$ and $\zeta=K'|_I$, recover the physical word by solving
$$
 K'=Z\pi K'+H_\circ\gamma,\qquad
 \gamma=(H_\circ|_I)^{-1}(\zeta+(Z\pi K')|_I).
$$
These coordinates are fixed for all stored dictionaries. A different space will define the tag.

### 4.2. Coupling the two orders with fair bits

The first $2d$ rows of the $N$ by $h$ matrix of §4.3 are in consecutive blocks of $2b$ distinct row labels. Check $N\ge 2d$, true eventually. In one block a first object assigns the $2b$ row labels bijectively to the physical positions. A second object gives $b$ ordered pairs of row labels covering these labels, one pair per special position in order. Its unordered matching must be an occurrence in a public list specified below, retaining repeated occurrences. Write the pair at $i$ as $(U_i,V_i)$ locally. For compatibility the first object must assign $U_i$ to special position $i$ if $A_i=1$, and $V_i$ otherwise. The remaining $U$ labels go to exterior proxy ones, the remaining $V$ labels to exterior proxy zeros.

If the block has $t'$ special ones then each second object has $g=t'!(b-t')!$ compatible first objects. Given a first object color each label by whether it is special or exterior and by the proxy bit. Compatibility of an unordered matching means it pairs special ones with exterior zeros and special zeros with exterior ones. There are exactly $g$ compatible matchings among $F=(2b)!/(2^b b!)$, and each forces orientation and slot order.

Take a list of $M_b=10^4 b4^b$ matchings with repetitions. Require the compatible count for every such coloring (all $t'$) to be within relative error $1/16$ of $M_b p_b$ where
$$
 p_b=g/F=2^b\Big/\left(\binom{2b}b\binom b{t'}\right)\ge4^{-b}.
$$
Independent uniform matchings fail some test with probability at most $2\cdot4^{2b}\exp(-10^4 b/768)<1$. Indeed the binomial exponential moment at $v$ is at most $\exp(M_bp_b(e^v-1))$. Use Markov at $v=\ln(1\pm1/16)$ and $(1\pm x)\ln(1\pm x)\mp x\ge x^2/3$ on $[0,1/2]$ by differentiation. Find the first passing list by exact integer tests. Even trying $F^{M_b}$ lists with all their tests costs $2^{2^{O(b\log b)}}=2^{o(d)}$ bit operations.

There are $X=(2b)!$ first objects and $Y=M_b2^b b!$ second objects. Take the least power of two $D_b\ge64\max(X,Y)$. Reducing a uniform seed in $[0,D_b)$ modulo the respective size gives laws $\mu,\lambda$ within relative $1/64$ of uniform. For analysis project $\lambda$ uniformly to compatible first neighbors, giving law $\nu$. Under uniform second objects the first probabilities are proportional to their degrees, within relative $1/16$ of the common mean $Yg/X=M_bp_b$. Thus
$$
 \tfrac12<\frac{15\cdot63}{16\cdot65}\le\nu/\mu\le
 \frac{17\cdot65}{16\cdot63}<\tfrac32.
$$
For a set of second objects $B$ with first neighbor set of $\mu$-mass $x$, this gives $\lambda(B)\le\min(3x/2,(1+x)/2)\le2x-x^2$, using both the set and its complement.

Match the $D_b^2$ ordered first seed pairs bijectively to $D_b$ copies of each of the $D_b$ second seeds. Join a pair to a copy if either first object is compatible. Any set of copies with distinct object support $B$ has size at most $D_b^2\lambda(B)$ and exactly $D_b^2(2x-x^2)$ neighbors. Hall's condition holds. Find a perfect matching by augmenting paths (failure from an unmatched copy would yield a Hall violation on the reachable copies). All these finite constructions, including all balanced proxy blocks and bit operations, cost $2^{o(d)}$.

Independently per block draw the two first seeds by fair bits and use the matching for the proxy to obtain the second seed. Schedule all $2^{d/b}=2^{o(d)}$ first occurrence combinations, even with duplicates. Select privately the first compatible occurrence in each block. The other schedule uses the second word once. Each full marginal law is independent of the proxy and the index. All choices are transient and share storage.

### 4.3. Uniform coverage at the full paired profile

Use $N$ by $h$ candidate matrices $G_c$. For a first occurrence let $R$ consist of the first $2d$ rows of $G_c$ in the assigned physical order. At a nonzero tag $u$ write $\delta=Ru$, $M=|\delta_J|$ and $W_o=|\delta_O|$. On side 2 now let $U_i,V_i$ denote the test outcomes of the corresponding rows on $u$. In order, index the outcomes
$$
 (u_j,v_j)=(0,0),(1,1),(0,1),(1,0),\qquad j=0,1,2,3 .
$$
Write $N_j$ for the four counts. Use $l_t$ for the number of zeros on the $N-2d$ tail rows. Both profiles determine $s=N-|G_cu|$. For uniform independent matrix entries the profile probabilities at every fixed nonzero tag are
$$
 p'_1=2^{-N}\binom dM\binom d{W_o}\binom{N-2d}{l_t},\quad
 p'_2=2^{-N}\frac{d!}{\prod_j N_j!}\binom{N-2d}{l_t}.
$$
The first profile is $(M,W_o,l_t)$ and the second $(N_0,N_1,N_2,N_3,l_t)$. On matched schedules $s=2d-M-W_o+l_t$. Use just positive profiles. For side $a$ let $m_a$ count its possible profiles and $n_a$ count the candidate's nonzero tags in a particular profile. Require separately on each side
$$
 n_a\le 16m_a\,2^h p'_a\quad\text{for every profile on that side}. \tag{P}
$$

To find a public list of candidates, use the following tuples. In each block take a matching occurrence from §4.2, orient each pair into first and second endpoints and mark which endpoint goes to a special position. Let $J'$ consist of those special labels and $\mathcal U$ of all first endpoints. Also take any set $A'$ of row labels with
$$
 |A'|\le d+\tau,\qquad A'\triangle\mathcal U\subseteq[2d]\setminus J',\qquad |A'\triangle\mathcal U|\le R_0.
$$
All real choices occur, taking $A'$ to be the labels assigned to actual anchor ones. We can forget the order of pairs and the exterior bijections here because (P), column rank on all $2d$ rows and row rank on $A'$ are unchanged. The tuple count is at most
$$
 (M_b4^b)^{d/b}\sum_{j\le R_0}\binom dj=2^{4d+o(d)}
$$
by $R_0/d\to0$ and the entropy bound.

For the uncovered tuples average the following cost. Let $L_o$ count nonzero right-kernel vectors on the first $2d$ rows and $L'$ nonzero left-kernel vectors on $A'$.
$$
 8L_o+8L'+\sum_{a=1,2}\frac{1}{4m_a}\sum_{\text{profiles on }a}\frac{n_a}{2^h p'_a}.
$$
Under independent uniform entries the mean is at most $8(2^{h-2d}+2^{d+\tau-h})+1/2<1$ eventually by the kernel counts and profile probabilities. Choose one row at a time minimizing the conditional mean. The final cost below one gives column rank. At most $1/8$ of tuples fail the row test and at most $1/4$ each fail (P), since a profile failure contributes more than four. Remove all tuples passing all tests and repeat. Thus $8d+1$ candidates suffice eventually by geometric decrease with ratio $5/8$, since $8\log(8/5)>4$. Check coverage publicly.

If $a$ of the first $2d$ rows have rank $r'$ so far, the conditional mean of $L_o$ is $(2^{h-r'}-1)2^{a-2d}$. For $A'$ with $a$ fixed rows of rank $r'$ and $v$ to come, the mean of $L'$ is $2^{a-r'}-1+2^a(2^v-1)2^{-h}$. For any fixed nonzero tag, the prescribed rows give known bits and the rest are independent fair bits. For the first counts use shifted binomials. For the second multiply one generating polynomial per pair, with a variable for each of the four outcomes. Its factor is the average of the corresponding variables over the completions of this pair. This has one, two or four terms. Multiply by the shifted tail binomial in another variable. Only polynomially many exponents and profile denominators occur. Counting tuples and tags before divisions gives polynomial-bit arithmetic. The $2^h$ single-row trials times $2^h$ tags per tuple at polynomially many steps therefore fit $2^{6d+o(d)}$ bit work.

Privately choose the first candidate covering the real tuple of the selected occurrence. Its $R$ has column rank $h$ and its rows on $A$ are independent, by permutation of the checked rows.

**Private checks.** Build $T_A$ with $h$ rows starting with coordinate checks on $A$ and making both $T_AR$ and $T_AH_\circ$ invertible. Require every nonzero vector of weight at most $2\tau$ supported off $A$ to fail some check. For $r_0$ further independent fair row draws, the expected sum of the two nonzero left-kernel counts and the number of such small vectors still unchecked is at most
$$
 2\cdot2^{|A|+r_0-h}+(2d+1)^{2\tau}2^{-r_0}<1
$$
eventually. Old combinations cannot vanish and each combination involving a fresh row is uniform after either full-column-rank map. Greedily fix rows minimizing the conditional sum. For a matrix with $a$ rows of current rank $r'$ after multiplication and $a'$ rows to come the kernel count has mean $2^{a-r'}-1+2^a(2^{a'}-1)2^{-h}$. Each surviving small vector has probability $2^{-a'}$. The vectors take $2^{o(d)}$ work to enumerate per trial. Finally append rows increasing both ranks. Two proper subspaces cannot cover the space, since for incomparable subspaces the sum of vectors belonging to just one each lies outside both. All row trials fit $2^{2d+o(d)}$ work. Test the arithmetic sufficient conditions publicly with the worst slab size.

Put $T'=(T_AR)^{-1}T_A$. For each physical $K'$ set
$$
 u=T'(K'+A),\qquad \delta=Ru,\qquad P'=K'+\delta .
$$
Then $T_A(P'+A)=0$, so $P'\supseteq A$ and $A$ is the only slab word in this fiber by the extra checks. Projection $\pi$ is injective there since $\ker\pi=\operatorname{im}H_\circ$ and $T_AH_\circ$ is invertible.

### 4.4. Physical projection and prediction

For a true target with suffix $s_*$ draw independent uniform $y,E,D_0$ of sizes $N$, $N$ by $D$ and $N$ by $h$, after fixing the private choices above. Put
$$
 r_*=s_*+y+E\pi A,\qquad
 C=E\pi+(D_0+\operatorname{diag}(y)G_c)T'.
$$
Use (1) of proof.md with the physical pivot and this slope $C$ on side 2. At pivot $K'$ its suffix is
$$
 s_*+C(K'+A)=r_*+E\pi K'+D_0u+y\mathbf1_S,\qquad
 S=\{i:(G_cu)_i=0\}.
$$
At tag zero only the target can contribute by the support and fiber conditions. The slope $C$ is uniform even given $y$ and all earlier choices. Indeed the stack $(\pi,T')$ is invertible since $\ker\pi=\operatorname{im}H_\circ$ and $T'H_\circ$ is invertible. Thus the affine map from $(E,D_0)$ to $C$ is bijective. On the other side $(r_*,E,D_0)$ are jointly uniform because $y$ masks the translation.

**Scheduled tables.** Measure the local profile and guess the other one. Require both probabilities positive and the same $s,l_t$. In every table impose the following count tests including on guesses. The actual anchor weights $l_J,l_O$ obey
$$
 |l_J-d/2|\le\tau,\quad |l_O-d/2|\le2\tau,\quad |l_J+l_O-d|\le\tau.
$$
Within $J$ let $H_j$ count the anchor zeros and $S_j$ the reference zeros among the $N_j$ symbols of kind $j$. Check
$$
 \begin{aligned}
 &0\le S_j\le H_j\le N_j,\qquad \sum N_j=d,\qquad\sum H_j=d-l_J,\\
 & M=N_1+N_3+H_2-H_3,\quad W_o=H_1+H_3+N_1+N_2-H_1-H_2.
 \end{aligned}
$$
Indeed the special displacement equals $U_i$ on anchor ones and $V_i$ on anchor zeros. On the exterior the unused $U$ rows go to proxy ones and the unused $V$ rows to proxy zeros. Thus $j'=|\delta_O\cap A_O|$ satisfies
$$
 0\le j'\le\min(l_O,W_o),\qquad |j'-(H_1+H_3)|\le R_0.
$$
On exterior anchor zeros count additions to the reference separately by displacement bit $0,1$. Let those counts be $c_0,c_1$. They are between zero and their respective class sizes $n_0=d-l_O-W_o+j'$, $n_1=W_o-j'$. Put
$$
 p_O=l_O+c_0+c_1,\qquad k_O=p_O+W_o-2(j'+c_1),\qquad
 z_J=M+S_0+S_3-S_1-S_2 .
$$
Here $k_O$ is the exterior physical weight and $z_J$ the number of special physical zeros since $K'=P'+\delta$ and $P'\supseteq A$. Check $|k_O-d/2|\le2\tau$, $|z_J-d/2|\le\tau$, $|k_O-z_J|\le\tau$ and all counts in range. There are only polynomially many such tables. Every contributing correction has one true table.

**Eight prices on one window.** Use symbol $j$ for outcome $(u_j,v_j)$ in §4.3. The hidden bit $y_i'=1+K'_i$ is $U_i$ on anchor ones. It is $V_i$ on additions and $1+V_i$ on unadded anchor zeros. Thus the counts in symbol order where $y_i'\ne U_i$ are
$$
 (S_0,S_1,H_2-S_2,H_3-S_3).
$$
Use the cost tables $\mathcal D^{(r)}(y',j)$ for $0\le r<8$. The columns use the symbol order of §4.3.
~~~
table bit j0 j1 j2 j3
0 0 4.1714742 4.5610000 4.1075516 6.1014838
0 1 4.9465875 4.6408156 5.1064582 4.2476487
1 0 4.1589626 4.5598197 4.1007617 6.1500940
1 1 4.9652729 4.6554896 5.1084814 4.2403946
2 0 4.2072921 4.5639827 4.1354751 5.9426985
2 1 4.8955795 4.6076638 5.0900100 4.2561957
3 0 4.2228718 4.5652617 4.1392664 5.8714761
3 1 4.8657049 4.5855830 5.0818731 4.2657152
4 0 4.1109007 4.5313298 4.0810423 6.3003670
4 1 5.0517444 4.7103227 5.1214794 4.2086154
5 0 4.1195467 4.5400413 4.0847142 6.3003674
5 1 5.0342295 4.6941318 5.1173308 4.2042728
6 0 4.2441817 4.5642961 4.1516244 5.7543241
6 1 4.8246686 4.5574584 5.0665710 4.2657283
7 0 4.1377608 4.5335576 4.0995061 6.1419264
7 1 4.9713412 4.6777339 5.0641985 4.2580199
~~~
For each matrix separately drop its superscript and define
$$
 \begin{aligned}
 d_j&=\mathcal D(u_j,j),\qquad b_j=\mathcal D(1-u_j,j)-d_j,\\
 \rho&=(b_0,b_1,-b_2,-b_3),\qquad\gamma=(0,0,b_2,b_3),\\
 D_J&=d^{-1}\sum_j (d_jN_j+\rho_j S_j+\gamma_j H_j).
 \end{aligned}
$$
This gives the mean cost on the true word, and a convex combination of costs even on guessed classes by $0\le S_j\le H_j\le N_j$. The common threshold is
$$
 D_f=\max_{0\le r<8}\frac{\mathcal D^{(r)}(0,0)+\mathcal D^{(r)}(1,0)}2
 =4.58132255,\qquad
 \widehat D=\min(D_f,\max_{0\le r<8} D_J^{(r)}). \tag{9}
$$

If $D_J^{(r)}\le D_f$ for every $r$, use the actual outcome symbols as pattern and privately take the first §4.1 window on which all eight mean costs differ from their full means by at most $10^{-10}$. For existence, sample $k_0$ full window blocks uniformly without replacement. The block means for any one price have range below 2.3 and variance below two, by comparison to the midpoint. Two distinct sampled means have covariance minus the population variance divided by $Q_{\rm ph}-1$, by summing over distinct pairs. The sample mean has variance at most $2/k_0$. Thus failure of any $10^{-11}$ tolerance from its population mean has probability at most $16\cdot10^{22}/k_0<1$. Omitting the tail and appending the partial block change the means by at most $3Q_{\rm ph}/d+3/k_0$ combined. This proves simultaneous existence even though we do not know in advance which cost will bound a later branch.

Otherwise take constant symbol zero and the first window. The local slab bounds all eight mean costs by $D_f+3\tau'/\ell$. Check $3\tau'/\ell\le10^{-10}$ publicly, true eventually for each of the fixed finitely many positive lengths. These rules prove all the tests (H). The pattern rule depends only on the scheduled counts and the second order. All windows are scheduled.

### 4.5. One bucket layout per width

For the two classes of exterior zeros write $n_{g'}$ for the total and $c_{g'}$ for the additions. On the special zeros use the four classes of §4.4. For fixed assignments of these classes to positions use the bound on references
$$
 M_d=\prod_{g'=0,1}\binom{n_{g'}}{c_{g'}}\prod_{i=0}^3\binom{H_i}{S_i}.
$$
This counts all references with the specified additions, ignoring the extra checks of $T_A$. Set
$$
 L_0=\lceil h/K\rceil,\qquad
 k=L_0\left\lfloor\max(0,D-\lceil\log M_d\rceil)/L_0\right\rfloor .
$$
There are constantly many possible widths. To choose a single ordered basis for them, take all $A$ passing the slab conditions, all assignments of displacement bits on its exterior zeros, all assignments of the four symbols on special zeros and all count tables on these sets. For each take an indicator of the distinct images $\pi P'$ of those $M_d$ references. At positive width their count times $2^k$ is at most $2^D$. At width zero use the full quotient bound. Apply the doubling procedure of §2.2 in the $D$-dimensional space with lemma parameter $2d$. The number of sets is at most $2^{3.5d+o(d)}$, within the lemma, since there are $d+o(d)$ total zeros and $d/2+o(d)$ special zeros. They need only a scan of $2^{d+o(d)}$ additions per set. The $2^D$ trials and $2^D$ arguments per step and set fit $2^{6d+o(d)}$ total work.

For each $k$ express $\pi K'=U_k(b_{\rm pre},g)$, moving the first $k$ basis directions to the end, with $U_k$ the resulting invertible coordinate map, $b_{\rm pre}$ the first $D-k$ bits and $g$ the last $k$. The notation $U_k$ here denotes a matrix distinct from the pattern $U$. At fixed prefix $b_{\rm pre}$, candidate, class and tag, $\pi P'=\pi K'+\pi\delta$ ranges in **one coset** of the first $k$ directions. Thus at most $S(2d)$ projected reference points and hence at most that many $g$ occur. For the true checks, injectivity in §4.3 gives at most one term per such $g$. One can solve for $K'$ by the invertible stack $(\pi,T')$ given $b_{\rm pre},g,u,A$. Assign the contributing terms with retained $K'$ in order of $g$ to $S(2d)$ slots for this prefix, leaving unused slots inactive. Every nonzero correction with possible contribution is assigned exactly once.

Use $\zeta=K'|_I$ at each bucket position, with the fixed inverse of §4.1. For a true term we need
$$
 e_\zeta\otimes e_g\otimes e_{X(g)+Y},\quad
 X(q)=r_*+EU_k(b_{\rm pre},q)+D_0u=X_0+E_0 q,\quad
 Y=y\mathbf1_S . \tag{10}
$$
Here $E_0$ consists of the last $k$ columns of $EU_k$. Section 6 keeps the **same** $\zeta$ throughout, including at other bucket positions $q$. The inverse $\gamma$ can vary with $q$. The array at every $q$ and suffix vanishes when the complemented hidden word fails any of the window screens, which are tests on $\zeta$ alone. The same holds on every linear combination in these other factors, as required by §3.

### 4.6. Scheduling, coins and privacy

Side 1 schedules all first occurrence combinations. At each such occurrence use exactly the candidates passing (P) on the first side. For every nonzero tag measure $M,W_o,l_t$. The raw filter uses $\delta$ from this occurrence, candidate and tag. Side 2 uses the single second order and exactly the candidates passing (P) on that side. For each such candidate include one projection and on every nonzero tag measure the four counts and $l_t$. Each side guesses the other profile and takes all tables passing §4.4, then all prefixes, slots and pieces of §§4–7, in fixed local order.

Use the privately selected occurrence combination and the first covering candidate, matching the schedules at their actual profiles. Generate the selected projection with the joint coins of §4. Use fresh independent side-1 root triples $(r_*,E,D_0)$ on other copies and independent side-2 pairs $(C,y)$ on other candidates. Within each copy reuse its own seeds across the whole schedule. On the paired slots draw the bucket and hidden coins of §§3 and 6 for the true term or a dummy. In a paired slot with no term, take $g=0$ in the $k$-bit bucket, a zero hidden index and fresh lift coins, using the prescribed hidden dummy rule. Everywhere else generate just the appropriate one-side marginal, on bucket lists by uniform independent local seeds and on hidden lists by the §3 dummy rule. Retain the prescribed shared prefixes within a slot. Use zero coefficients on all unused copies, including all dummy projections. No transmitted marker indicates the pairing, the first successful candidate, any true slot or the active terms. The client knows the correspondence before receiving the replies.

The first list depends only on public data, the first seed pairs and its local uniform root triples and lower-level coins. Conditional on the target and both orders, the selected triple has the same independent uniform law as its dummies. Each §6 lift and each hidden path has its specified marginal given parent coins. Filtering and omissions use just this first schedule and its local data. The entire first list law is therefore index independent. Likewise the second order has fixed law. Given the orders and target its graph pairs $(C,y)$ are independent uniform, including on the chosen copy. The §6 pairs and §3 raw-side coins again have the prescribed marginal laws even given earlier data. The raw pattern is available from the second order, candidate, tag, window and table. The hidden graph list needs no pattern by §3.4. This proves exact marginal privacy with all repeated visits and list lengths included. The honest-server trace in §9 is deterministic given the list and the stored database encoding. The identities of §§4–7 recover the bit for every random branch.
