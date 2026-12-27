## 4. Root projection and the two permutations

### 4.1. Fixed coordinates and screening

Set $l=\lceil\log n\rceil$, $m=l+1$, $d=\lfloor z_* m/2\rfloor$ and $N=m-2d$. Pad to $2^l$ database cells, using the index $i-1$. Use $\tau,r_0,h_0,h,D$ of §2.1. Write $A$ for the physical root anchor of length $2d$, $J=[d]$ for the first half. In a permutation of rows our convention is $(\rho v)_{\rho(i)}=v_i$.

Keep anchors in the slab $||A|-d|\le\tau$ also satisfying $||A_J|-d/2|\le\tau$. For every positive hidden path point $w$ possible in §3 take $\ell=2\lfloor wh/2\rfloor$ and every cyclic window in $J$ of length $\ell$ starting at $\lfloor i d/Q_{\rm ph}\rfloor$ from zero for $0\le i<Q_{\rm ph}$. Eventually $0<\ell<d$. On every such window test the complemented word for the applicable §3.1 support conditions in hidden.md. If a length occurs under two rules, test both. Use all possible path starts including those unused at the given size. A uniform physical word restricts uniformly to each window. The extra slab test and all window tests discard only $o(1)$ of the cube by Chebyshev and the union bound on a constant family.

Choose a fixed matrix $H_\circ$ of size $2d$ by $h$ with column rank $h$, first $d$ rows of full row rank and full row rank on the ones of most screened $A$. For this use the §2.1 column minimization with three costs, the column-failure indicator, the nonzero left-kernel count on $J$, and the average such count on restrictions to the ones of screened $A$. The initial sum is at most
$$
 2^{h-2d}+2^{d-h}+2^{d+\tau-h}=o(1).
$$
Use the rank formulas there and retain only the successes. More than half the entire cube eventually survives, enough for all $2^l$ padded cells. Assign them in order to the first $2^l$ pairs of retained pivot and $N$-bit suffix, pivot first, with all unused entries zero. The client divides $i-1$ by $2^N$, looking up the quotient in the pivot table as a zero-based rank and using the remainder as suffix.

Fix a complement $Z$ giving a basis $[Z\mid H_\circ]$. Let $\pi$ take the first $D$ coordinates in this basis. Extend $J$ in order to an ordered set $I$ of $h$ independent rows of $H_\circ$. Given $\pi K'$ and $\zeta=K'|_I$, recover the physical word by solving
$$
 K'=Z\pi K'+H_\circ\gamma,\qquad
 \gamma=(H_\circ|_I)^{-1}(\zeta+(Z\pi K')|_I).
$$
These coordinates are fixed for all stored dictionaries. A different space will define the tag.

### 4.2. A pair of choices with exact marginal laws

Make a balanced proxy $A^*$ by changing the first $||A|-d|$ bits of the appropriate value. Thus $|A^*|=d$ and $|A^*\triangle A|\le\tau$. Let $Q_A$ transpose in order the positions of $J\setminus A^*$ with those of $A^*\setminus J$ and fix all other positions. It sends $J$ to $A^*$ and fixes $J\cap A^*$.

The client needs a permutation $\rho$ on side 1 and $\sigma=Q_A^{-1}\rho$ on side 2. We can include one extra candidate on side 1. This allows exact privacy with a fixed number of fair bits.

Let $P=(2d)!$, $M=2^{\lceil\log(P^2)\rceil}=cP+r$, $0\le r<P$, so $c\ge P$. Write $\rho_i$ for the permutation of lexicographic rank $i$ from zero, using vectors of images. Draw a uniform integer in $[0,M)$ and write it as $sP+i$ with $0\le i<P$. Use the two candidates of ranks $i$ and $s\bmod P$, even if identical. Select the second exactly when
$$
 i<r,\qquad s=\operatorname{rank}(Q_A\rho_i).
$$
For every $i<r$ there are $c+1$ seeds at $i$ and exactly one such selection. Counting a transfer even when the two are equal, each permutation occurs $c$ times from first choices. The additional choices give one occurrence at $Q_A\rho_i$ for each $i<r$. Therefore $\sigma$ has exactly $c+\mathbf1_{i<r}$ seeds at rank $i$, independently of $A$. The full pair on side 1 also has law independent of $A$. There is no claim of uniformity of either permutation separately. Ranking and unranking by successive factorial blocks needs polynomial bit work and integers of $O(d\log(d+1))$ bits. Set
$$
 T=\sigma^{-1}J=\rho^{-1}A^* .
$$
Only the client sees the selection. The schedules in §4.6 will use the whole pair on one side and just $\sigma$ on the other.

### 4.3. Public matrices with two separate tests

For a matrix candidate $c$ use
$$
 G_c=\begin{pmatrix}R_c\\G'_c\end{pmatrix}\in\mathbb F_2^{N\times h}
$$
with $2d$ rows in $R_c$ (the sizes give $N\ge2d$). For a nonzero tag $u\in\mathbb F_2^h$ and a set $S_*$ of size $d$ among those rows put
$$
 r=|R_cu|,\qquad s=N-|G_cu|,\qquad j=\left|(R_cu)_{S_*}\right|.
$$
Thus $j$ counts the ones on $S_*$. For $i=(r,s)$ write
$$
 p_i=2^{-N}\binom{2d}r\binom{N-2d}{s-2d+r},\qquad
 p_{ij}=2^{-N}\binom dj\binom d{r-j}\binom{N-2d}{s-2d+r}.
$$
Binomials with invalid indices are zero. For an independent fair matrix and fixed $u\ne0$ these are the profile probabilities for $i$ and $(i,j)$. Let $M_{\rm pr}$ count the latter profiles with positive probability. A candidate is admissible at $S_*$ if the counts of nonzero tags satisfy
$$
 N_{S_*ij}\le16 M_{\rm pr}\,2^h p_{ij}\quad\text{for all profiles}. \tag{P}
$$

Prepare a list of $O(d)$ candidates with column rank $h$ on $R_c$ covering all triples $(S_1,S_2,B)$ with $|S_1|=|S_2|=d$ and $|B\triangle S_2|\le\tau$. A candidate covers the triple if it is admissible at both sets and $R_c|_B$ has full row rank. Start with all triples uncovered. At a round minimize by conditional means the sum
$$
 8\mathbf1_{\operatorname{rank}R_c<h}
 +\operatorname{avg}_{S_1,S_2,B}
 \left(8L_B+
 \frac1{4M_{\rm pr}}\sum_{a=1,2}\sum_{i,j}
             \frac{N_{S_aij}}{2^h p_{ij}}\right).
$$
The average is over the uncovered triples, omitting zero denominators, and $L_B$ counts nonzero vectors in the left kernel of $R_c|_B$. Initially the mean is at most $8(2^{h-2d}+2^{d+\tau-h})+1/2<1$ eventually. The realized value below one gives column rank. At most $1/8$ of the triples fail the row test and at most $1/4$ fail each admissibility test, since a failure contributes more than four before averaging. Remove the covered triples and continue. There are at most $2^{4d+o(d)}$ triples, hence $8d+1$ rounds suffice eventually by geometric decrease with ratio $5/8$. Test coverage publicly.

Choose $R_c$ column by column using the §2.1 rank formulas. At any given tag the first output word $R_cu$ is fixed or uniform, according to whether any unchosen column is used. The tail $G'_cu$ is still uniform. After $R_c$ fix the tail row by row, using a binomial count on remaining positions. These computations use only polynomially many profile denominators apart from a common normalization, hence polynomial bit lengths. At each round tabulate the three marginal multiplicities in one scan of the uncovered triples. Each of the three averaged terms then sums over at most $2^{2d}$ sets with these weights. Trying $2^{2d}$ columns with $2^h$ tags per set costs $2^{5d+o(d)}$ at most. The tail trials cost $2^{2d+2h+o(d)}$. Tabulate success by individual set and update uncovered triples by another scan.

On the selected $\rho$ use the first candidate covering
$$
 (S_1,S_2,B)=(\rho^{-1}J,\sigma^{-1}J,\rho^{-1}A).
$$
Such a candidate exists since $S_2=\rho^{-1}A^*$. This joint choice is private to the client. Write $R=\rho R_c$ for this candidate. The rows indexed by $A$ are independent in both $R$ and $H_\circ$. Choose $T_A$ with $h$ rows starting with the coordinate checks on $A$ and with both $T_A R,T_A H_\circ$ invertible. Also demand that every vector supported off $A$ of weight $1,\ldots,2\tau$ fails at least one check. To see this, append $r_0$ independent fair rows in the sense of random draws. The expected sum of the two counts of nonzero left-kernel vectors and the number of such small vectors still unchecked is at most
$$
 2\cdot 2^{|A|+r_0-h}+(2d+1)^{2\tau}2^{-r_0}<1
$$
eventually. For the first two terms each nonzero combination involving a new row is uniform after multiplication by either full-column-rank matrix. Old combinations cannot vanish. Greedily fix these rows minimizing this sum in conditional expectation. For each matrix, with $a$ rows of current rank $r'$ and $b$ rows to come, the conditional count is $2^{a-r'}-1+2^a(2^b-1)2^{-h}$. Each surviving small vector has conditional probability $2^{-b}$. One can enumerate the vectors in $2^{o(d)}$ work per trial, and all trials fit $2^{2d+o(d)}$. Finally append rows one by one which increase both ranks. The two forbidden inverse images are proper subspaces whose union cannot cover the space. Indeed if neither contains the other, the sum of two vectors, each in just one of them, lies in neither. All arithmetic sufficient conditions use the worst slab value of $|A|$ and can be tested publicly.

Write $T'=(T_A R)^{-1}T_A$. For each physical $K'$ define
$$
 u=T'(K'+A),\quad \delta=Ru,\quad P'=K'+\delta .
$$
Then $P'\supseteq A$ since $T_A(P'+A)=0$. In this fiber no slab word other than $A$ is possible, by the extra checks. For each fixed $u$, $\pi$ is injective on the allowed $P'$ by invertibility of $T_A H_\circ$. These properties also hold when $T_A$ is selected after the private permutation.

### 4.4. Projection, predictor and class counts

Draw independent uniform $y,E,D_0$ of sizes $N$, $N$ by $D$, and $N$ by $h$. For the target suffix $s_*$ put
$$
 r_*=s_*+y+E\pi A,\qquad
 C=E\pi+(D_0+\operatorname{diag}(y)G_c)T'.
$$
Use the Walsh projection (1) with **physical** pivot and $C$ on side 2. At pivot $K'$ its suffix is
$$
 s_*+C(K'+A)=X+y\mathbf1_S,\qquad
 X=r_*+E\pi K'+D_0u,\qquad S=\{i:(G_cu)_i=0\}.
$$
For $u=0$ only the target can contribute. For any fixed $y$ and private choices before these draws, $C$ is uniform, since the map $(\pi,T')$ is invertible. In fact the kernel of $\pi$ is $\operatorname{im}H_\circ$ and $T'H_\circ$ is invertible. On side 1, $(r_*,E,D_0)$ are uniform. There is no need for $R$ to agree with $H_\circ$.

For a correction write $j_1,j_2$ for the counts $j$ of §4.3 on $S_1,S_2$. At a nonzero tag put
$$
 U=(\sigma R_cu)|_J,\qquad z=j_2/d=|U|/d,\qquad j_1=|\delta_J|,\qquad
 B_i=\delta_i+U_i\quad(i\in J).
$$
The vector $U$ is available for the second list. For a selected pair of schedules, $\sigma=Q_A^{-1}\rho$ gives $U_i=\delta_{Q_A(i)}$. Thus $1+K'_i=U_i$ on all first-half ones of $A$ except at most $\tau$ positions, since $P'_i=1$ there and $Q_A$ fixes proxy ones in $J$. On first-half zeros of $A$ the equality holds exactly when $P'_i+B_i=1$ in the binary field.

Use the following class table at fixed $(r,s,j_1,j_2)$.
* Include $l'=|A|$, $l_J=|A\cap J|$, and $j'=|\delta\cap A|$. Impose $|l'-d|\le\tau$, $|l_J-d/2|\le\tau$ and $|j'-j_2|\le\tau$. The latter holds because $T=\rho^{-1}A^*$.
* Partition the zero positions of $A$ in $J$ by the two bits $(\delta_i,B_i)$, and those outside $J$ by $\delta_i$ alone. In each of these six classes $g'$ record the number $n_{g'}$ of positions and the number $c_{g'}$ on which $P'_i=1$.
* Impose all size and support conditions on these counts. In particular the two parts have total sizes $d-l_J,d-l'+l_J$ and the classes with displacement bit one total $r-j'$. Let $p=l'+\sum c_{g'}$ and $b'$ be the total additions on the displacement-one classes. The physical weight $p+r-2(j'+b')$ must be within $\tau$ of $d$. Require $p_{i j_1},p_{i j_2}>0$ for $i=(r,s)$.
* Record the number $j'_J$ of displacement ones on anchor ones in $J$. Require $0\le j'_J\le l_J$ and $0\le j'-j'_J\le l'-l_J$. On $J$ the zero-anchor displacement-one classes must total $j_1-j'_J$. Let $p_J$ be $l_J$ plus the additions in $J$, and $b'_J$ the additions there on displacement-one positions. Impose $|p_J+j_1-2(j'_J+b'_J)-d/2|\le\tau$ from the first-half slab. Set $p_{J^c}=p-p_J$.
* Finally impose the consistency condition
$$
 \left|j_2-j_1-\sum_{i\in J:A_i=0} B_i(1-2\delta_i)\right|\le\tau.
$$
The sum is given by the six class counts. It measures the change of weight from $\delta_J$ to $U$ on anchor zeros. On anchor ones the remaining change is bounded by $\tau$ by the proxy agreement. This test will also be required on guessed classes.

Use all such nonnegative integer tables with $0\le c_{g'}\le n_{g'}$ and $j'\le\min(l',r)$. They are polynomial in number. At true terms the reference is a superset of $A$ and the active physical word is retained. Thus the table exists and is unique. At a dummy the table need only pass the count checks. In particular the first side never tests the bits of $B_i$. Define from counts
$$
 \begin{aligned}
 x&=\min\left(1,\frac2d\#\{i\in J:A_i=0,\ P'_i+B_i=1\}\right),\\
 y_1&=.62293035,\qquad b_0=-.036715374,\qquad b_1=-.105381249,\\
 \widetilde b_1&=b_1+\xi_0/\kappa,\qquad \Delta_b=\widetilde b_1-b_0,\qquad
 V_*=y_1 x+b_0+\Delta_b z .
 \end{aligned}\tag{9}
$$
Use $V_*$ on the whole slot. For the true $\zeta=K'|_I$, on the half $J$ the score
$$
 y_1(2\Pr[1+\zeta_i=U_i]-1)+b_0+\Delta_b\Pr[U_i=1]
$$
is at least $V_*-4 y_1\tau/d$ by the two agreement facts and first-half slab. At each positive hidden point select a maximizing window of its prescribed length on the public mesh in $J$, using this same score locally. The average over unrestricted cyclic starts is the half score. Moving an optimal start to the mesh loses at most $(2y_1+|\Delta_b|)(d/Q_{\rm ph}+1)/\ell$. Before use check the sum of this bound and $4 y_1\tau/d$ is at most $10^{-10}$ for every required length. This holds eventually since the grid is finite, $w\ge .195/K$, $h/d\to1$ and §8 gives the numerical comparison. This proves condition (H) of hidden.md with the restriction of $U$ to the window. Inactive slots need no such window. They have the dummy lists of §3.

### 4.5. One bucket layout per width

For actual assignments of $A,\delta,B$ use the bound on references
$$
 M_d=\prod_{g'}\binom{n_{g'}}{c_{g'}}.
$$
This counts all references with the specified additions, ignoring the extra checks of $T_A$. Set
$$
 L_0=\lceil h/K\rceil,\qquad
 k=L_0\left\lfloor\max(0,D-\lceil\log M_d\rceil)/L_0\right\rfloor .
$$
There are constantly many possible widths. To choose a single ordered basis for them, take all $A$ passing the two slab conditions, all assignments of the displacement bits on its zeros, all assignments of the $B_i$ on its first-half zeros and all count tables on these sets. For each take an indicator of the distinct images $\pi P'$ of those $M_d$ references. At positive width their count times $2^k$ is at most $2^D$. At width zero use the full quotient bound. Apply the doubling procedure of §2.2 in the $D$-dimensional space with lemma parameter $2d$. The number of sets is at most $2^{(2+1+1/2)d+o(d)}$, within the lemma, since the two zero sets have sizes $d+o(d)$ and $d/2+o(d)$. They need only a scan of $2^{d+o(d)}$ additions per set. The $2^D$ trials and $2^D$ arguments per step and set fit $2^{6d+o(d)}$ total work.

For each $k$ express $\pi K'=U_k(b,g)$, moving the first $k$ basis directions to the end, with $U_k$ the resulting invertible coordinate map, $b$ the first $D-k$ bits and $g$ the last $k$. The notation $U_k$ here denotes a matrix distinct from the pattern $U$. At fixed prefix $b$, candidate, class and tag, $\pi P'=\pi K'+\pi\delta$ ranges in **one coset** of the first $k$ directions. Thus at most $S(2d)$ projected reference points and hence at most that many $g$ occur. For the true checks, injectivity in §4.3 gives at most one term per such $g$. One can solve for $K'$ by the invertible stack $(\pi,T')$ given $b,g,u,A$. Assign the contributing terms with retained $K'$ in order of $g$ to $S(2d)$ slots for this prefix, leaving unused slots inactive. Every nonzero correction with possible contribution is assigned exactly once.

Use $\zeta=K'|_I$ at each bucket position, with the fixed inverse of §4.1. For a true term we need
$$
 e_\zeta\otimes e_g\otimes e_{X(g)+Y},\quad
 X(q)=r_*+EU_k(b,q)+D_0u=X_0+E_0 q,\quad
 Y=y\mathbf1_S . \tag{10}
$$
Here $E_0$ consists of the last $k$ columns of $EU_k$. Section 6 keeps the **same** $\zeta$ throughout, including at other bucket positions $q$. The inverse $\gamma$ can vary with $q$. The array at every $q$ and suffix vanishes when the complemented hidden word fails any of the window screens, which are tests on $\zeta$ alone. The same holds on every linear combination in these other factors, as required by §3.

### 4.6. Scheduling, coins and privacy

Use the following two lists. Their coefficients remain with the client. For each of its two candidate permutations side 1 takes every matrix candidate admissible at $S_1$ computed from that permutation. For each nonzero tag use the actual $j_1$ for this copy, guessing all feasible $j_2$. Side 2 uses $\sigma$, taking every candidate admissible at $S_2=\sigma^{-1}J$. For each such candidate take one projection list and, on every nonzero tag, use the actual $j_2$, guessing all feasible $j_1$. Both sides schedule all class tables passing the specified count conditions at the corresponding $(i,j_1,j_2)$, then all prefixes, slots and pieces of §§4–7. All orders within a schedule are fixed.

Only the selected permutation occurrence and the first matrix candidate covering the true triple of §4.3 are active. Distinguish the two occurrence numbers even if their permutations coincide. Pair the corresponding schedules at the actual two counts. Generate the selected projection with the joint coins of §4. Use fresh independent side-1 root triples $(r_*,E,D_0)$ on other copies and independent side-2 pairs $(C,y)$ on other candidates. Within each copy reuse its own seeds across the whole schedule. On the paired slots draw the bucket and hidden coins of §§3 and 6 for the true term or a dummy. In a paired slot with no term, take $g=0$ in the $k$-bit bucket, a zero hidden index and fresh lift coins, using the prescribed hidden dummy rule. Everywhere else generate just the appropriate one-side marginal, on bucket lists by uniform independent local seeds and on hidden lists by the §3 dummy rule. Retain the prescribed shared prefixes within a slot. Use zero coefficients on all unused copies, including all dummy projections. No transmitted marker indicates the pairing, the first successful candidate, any true slot or the active terms. The client knows the correspondence before receiving the replies.

Conditional on the first seed $(i,s)$ of §4.2 the two displayed permutations there are determined and the first schedule depends only on public data and those permutations, including the guesses of all feasible class counts. Each root triple has the same independent uniform law, including the selected one. The §6 lifts use fresh local uniform pairs even given the root data, and each hidden path has its fixed marginal given its parent coins. The filters and unshifted raw omissions use only this side's schedule and its local triple. Thus the entire first list law is independent of the target. On the other side $\sigma$ has fixed law. Conditional on it the schedule uses only public data and $\sigma$, with uniform independent graph pairs $(C,y)$ by §4 and the dummy rule. The bucket and hidden one-side laws are again fixed. In particular the pattern for the hidden raw side is determined by $\sigma,c,u$ and the scheduled window. The graph side never needs the private pattern, by §3.3.3 of hidden.md. This proves exact second-list privacy. In the honest-server algorithm of §9 the remaining view is deterministic given the list and the database. The coefficient identities in §§4–7 recover the target for every random branch. The two different sizes of the schedules have no effect on this equality.
