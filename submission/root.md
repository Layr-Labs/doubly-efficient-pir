## 4. Root projection with a pair of tests per special position

### 4.1. Fixed coordinates and screening

Set $l=\lceil\log n\rceil$, $m=l+1$, $d=\lfloor z_* m/2\rfloor$ and $N=m-2d$. Pad to $2^l$ database cells, using the index $i-1$. Use $\tau,r_0,h_0,h,D$ of §2.1. Write $A$ for the physical root anchor of length $2d$, $q=.48$, $b=\lfloor qd/2\rfloor$, $L=2b$, $d_o=d-b$. The special positions are $J=[L]$, and we identify the remaining positions $O$ with $[2d_o]$ in order. These parameters are local to the root. In a permutation of rows our convention is $(\rho v)_{\rho(i)}=v_i$.

Keep anchors in the slab $||A|-d|\le\tau$ also satisfying $||A_J|-b|\le\tau$. Thus $||A_O|-d_o|\le2\tau$. For every positive hidden path point $w$ possible in §3 take $\ell=2\lfloor wh/2\rfloor$ and every cyclic window in $J$ of length $\ell$ starting at $\lfloor i L/Q_{\rm ph}\rfloor$ from zero for $0\le i<Q_{\rm ph}$. Eventually $0<\ell\le L$ and $N\ge 2d_o+2L$ since $L/h\to .48$ and $N/d\to 2A_* /(1-A_*)>6$. Test both publicly. On every such window test the complemented word for the applicable §3.1 support conditions in hidden.md. If a length occurs under two rules, test both. Use all possible path starts including those unused at the given size. A uniform physical word restricts uniformly to each window. The extra slab test and all window tests discard only $o(1)$ of the cube by Chebyshev and the union bound on a constant family.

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

### 4.2. Two private choices

Make $A_O^*$ of weight $d_o$ by flipping the first $\big||A_O|-d_o\big|$ bits of the appropriate value. Write $J_o=[d_o]$ in exterior coordinates. Let $Q_A$ swap in order the elements of $J_o\setminus A_O^*$ with those of $A_O^*\setminus J_o$, fixing all other positions. Permutations act by $(\rho v)_{\rho(i)}=v_i$. The selected permutation on side 1 will be $\rho$ and side 2 uses $\sigma=Q_A^{-1}\rho$.

Put $P=(2d_o)!$, $M=2^{\lceil\log(P^2)\rceil}=cP+r$, $0\le r<P$, so $c\ge P$. Write $\rho_i$ for the permutation of zero-based lexicographic rank $i$ in image order. Draw a uniform integer in $[0,M)$ and write it as $sP+i$, $0\le i<P$. Side 1 uses both occurrences of ranks $i,s\bmod P$, even when equal. Select the second privately exactly when
$$
 i<r,\qquad s=\operatorname{rank}(Q_A\rho_i).
$$
Each $i<r$ has $c+1$ seeds with exactly one transfer. Each permutation therefore occurs $c$ times from first choices, with one extra occurrence of $Q_A\rho_i$ per $i<r$ from second choices. Thus $\sigma$ has $c+\mathbf1_{i<r}$ seeds at rank $i$, independently of $A$. The whole pair on side 1 is also independent of $A$. Factorial blocks give ranking and unranking in polynomial bit work. Put
$$
 T=\sigma^{-1}J_o=\rho^{-1}A_O^*,\qquad A'_O=\rho^{-1}A_O .
$$

Independently draw $L$ fair bits $F_i$, one per special position. Include $F$ with both permutation candidates on the first side and use $F'$ on the second, where
$$
 F'_i=F_i\oplus(1-A_i).
$$
Thus conditional on the target and permutation seed each string separately is uniform. This retains fixed marginal laws for the whole pair with $F$ and for $\sigma$ with $F'$.

### 4.3. Separate tag counts for two orientations

A public candidate $c$ consists of an $N$ by $h$ matrix $G_c$. In order use $2d_o$ rows $R_o$, then $L$ pairs of rows $(g_{i0},g_{i1})$, then $N-2d_o-2L$ tail rows. Candidate subscripts on these parts are suppressed. The rows in each pair are separate rows, allowed to have equal values. In the selected schedule the physical matrix $R$ uses $\rho R_o$ on $O$ and rows $g_{i F_i}$ on $J$. For each nonzero tag $u$ put
$$
 \begin{aligned}
 r&=|R_o u|,\qquad j=|(R_o u)_T|,\qquad s=N-|G_c u|,\\
 \delta&=R u,\quad U_i=g_{i F'_i}u,\quad B_i=(g_{i0}+g_{i1})u\quad(i\in J).
 \end{aligned}
$$
Side 1 can form the displacement $\delta$ for each of its occurrences, and side 2 can form the prediction $U$. The bits $B_i$ are the same in both schedules. Use the four symbols $00,01,10,11$ numbered $0,1,2,3$ in this order. Write $M_i$ for the counts of $(B,\delta_J)$ and $N'_i$ for the counts of $(B,U)$, now indexing by symbol $i$. Thus the first profile consists of $r,s,M$ and the second of $r,s,j,N'$. For counts $m$ of sum $L$ put
$$
 k(m)=2m_0+m_2+m_3,\quad
 V(m)=\binom{N-2d_o-2L}{s-(2d_o-r)-k(m)},\qquad
 B(m)=\frac{L!}{\prod_{i=0}^3 m_i!}.
$$
Here $k(m)$ counts zeros in the paired rows. The tail lower argument is therefore its required zero count. For independent fair matrix entries at fixed $T,F,F'$ the two profile probabilities are
$$
 p'_1=2^{-N}\binom{2d_o}r B(M)V(M),\qquad
 p'_2=2^{-N}\binom{d_o}j\binom{d_o}{r-j} B(N')V(N').
$$
Use zero for invalid indices. The oriented-pair symbol determines both test bits given its orientation. For any fixed nonzero $u$ each symbol is uniform on the four choices, independently between pairs. We never need independence between sides.

Let $M_a^{\rm pr}$ be the number of possible positive profiles on side $a=1,2$. Say a candidate passes on a side if for every profile its nonzero tag count $n_a$ obeys
$$
 n_a\le 16 M_a^{\rm pr}2^h p'_a . \tag{P}
$$
The first test uses just $F$, and the second uses $(T,F')$. Prepare a public list covering all tuples $(T,A'_O,A_J,F)$ satisfying
$$
 |T|=d_o,\quad |A'_O\triangle T|\le2\tau,\quad
 \big||A_J|-b\big|\le\tau,\quad \big||A_J|+|A'_O|-d\big|\le\tau
$$
with any $F$. Define $F'$ by §4.2 on each such tuple. Require (P) on both sides, full column rank on $R_o$ and full row rank on the stack of the $A'_O$ rows of $R_o$ and the $g_{i F_i}$ for $i$ in the ones of $A_J$.

For all still uncovered tuples use the average of the following price, with $L_o$ the number of nonzero right-kernel vectors of $R_o$, and $L'$ the nonzero left-kernel count on that stack.
$$
 8L_o+8L'+\sum_{a=1,2}\frac{1}{4 M_a^{\rm pr}}\sum_{\text{positive profiles on }a}
 \frac{n_a}{2^h p'_a}.
$$
The initial mean under uniform independent entries is at most $8(2^{h-2d_o}+2^{d+\tau-h})+1/2<1$ eventually. Indeed the stack for each tuple consists of independent rows under this law. Minimize by conditional means, trying exterior rows in order, then both rows of each pair together, then individual tail rows. The value below one forces column rank, with failure fraction at most $1/8$ on the row test and at most $1/4$ for each of the two side tests. A failure of (P) contributes more than four before averaging. Remove all successes and continue. There are at most $2^{(2+q)d+o(d)}$ tuples by the tolerance on $A'_O$. Thus $8d+1$ rounds suffice eventually by geometric decrease with ratio $5/8$. Check coverage publicly.

Conditional counts are exact. At $a$ fixed rows of $R_o$ of rank $r'$ the expected $L_o$ is $(2^{h-r'}-1)2^{a-2d_o}$. For a stack with $a$ fixed rows of rank $r'$ and $v$ rows to come, the conditional $L'$ has mean $2^{a-r'}-1+2^a(2^v-1)2^{-h}$. For the profile expectations, given any nonzero tag and tuple, use the fixed outputs on the already prescribed rows and the remaining binomial and multinomial counts on independent bits. There are polynomially many profile denominators apart from common normalizations, so summing counts before division uses polynomial-bit arithmetic. Even trying all $2^{2h}$ row pairs per step and summing over all tuples and $2^h$ tags costs $2^{(5+q)d+o(d)}$ bit work.

Take privately the first candidate covering the actual tuple on the chosen occurrence of $\rho$. Then $R$ has column rank $h$ and its rows on $A$ are independent by the stack test.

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

Use the symbols of §4.3 on $J$. At a true correction, $U_i=\delta_i$ on anchor ones and $U_i=\delta_i\oplus B_i$ on anchor zeros. The target of the local hidden lookup at this position has bit $1+K'_i$. On anchor ones the prediction $U_i$ is correct since $P'_i=1$. On anchor zeros it is correct if and only if $P'_i\oplus B_i=1$.

**Scheduled classes.** Each side uses its own profile and guesses the other profile. Use the following tests on counts even on guesses, with $p'_1,p'_2>0$.
* Write $l_J,l_O$ for the two anchor weights, imposing $|l_J-b|\le\tau$, $|l_O-d_o|\le2\tau$, $|l_O+l_J-d|\le\tau$. Include $j'=|\delta_O\cap A_O|$ with $0\le j'\le\min(l_O,r)$ and $|j'-j|\le2\tau$ by the exterior proxy.
* On exterior anchor zeros record total positions and reference additions separately for each displacement bit. The totals must be $2d_o-l_O-r+j'$ and $r-j'$ and each addition count between zero and its total. Write $p_O$ for $l_O$ plus both addition counts and $t_O$ for additions on displacement ones. Require $|p_O+r-2(j'+t_O)-d_o|\le2\tau$, the exterior physical slab.
* On $J$ let $Z_i$ count anchor zeros of symbol $i=(B,\delta_J)$ and let $S_i$ count positions of that symbol with $P'=0$. These are unadded zeros. Impose
$$
 \begin{aligned}
 &\sum_i M_i=\sum_i N'_i=L,\qquad
 0\le S_i\le Z_i\le M_i,\qquad \sum_i Z_i=L-l_J,\\
 &N'_0=M_0,\quad N'_1=M_1,\quad
 N'_2=M_2-Z_2+Z_3,\quad N'_3=M_3-Z_3+Z_2 .
 \end{aligned}
$$
Require all counts to be nonnegative integers in range. The equations follow since only anchor zeros at $B=1$ switch the orientation bit. They imply $k(M)=k(N')$. There are $s_0=S_0+S_2-S_1-S_3+M_1+M_3$ zeros of $K'_J=P'_J+\delta_J$. Require $|s_0-b|\le\tau$ and the whole physical weight $p_O+r-2(j'+t_O)+L-s_0$ within $\tau$ of $d$. The number of fields is fixed, so the number of tables is polynomial. Every contributing true term has one true table.

**Conditional costs.** The four symbols on the second schedule carry eight costs. Rows give target bit $v=0,1$ and columns use symbol order $00,01,10,11$. For symbol $j$ write $a=j\bmod 2$ and put
$$
 (\mathcal D(v,j))_{v,j}=
 \begin{pmatrix}
 4.23402 & 4.55525 & 4.16748 & 5.92266\\
 4.89851 & 4.64282 & 5.07791 & 4.26016
 \end{pmatrix},
 \qquad
 \begin{aligned}
 d_j&=\mathcal D(a,j),\\
 b'_j&=\mathcal D(1-a,j)-d_j.
 \end{aligned}
$$
A mismatch can have negative increment, as at symbol 01. These are prices of the two actual outcomes, with no assumption that the second output is the better prediction.

For the equal pairs the mismatches in classes 00 and 01 are the unadded reference zeros there. For the unequal pairs the mismatches are additions on anchor zeros. On those positions a first symbol 11 changes to 10, and 10 to 11. Thus the mismatch counts in **second** symbol order are
$$
 (S_0,S_1,Z_3-S_3,Z_2-S_2).
$$
Introduce two coefficient vectors in **first** symbol order,
$$
 \xi^S=(b'_0,b'_1,-b'_3,-b'_2),\qquad
 \xi^Z=(0,0,b'_3,b'_2).
$$
The following scheduled mean is therefore exact on the true word.
$$
 \begin{aligned}
 D_J&=L^{-1}\sum_{j=0}^3(d_j N'_j+\xi^S_j S_j+\xi^Z_j Z_j),\\
 D_{\rm flat}&=\tfrac12(\mathcal D(0,0)+\mathcal D(1,0))=4.566265,\qquad
 \widehat D=\min(D_J,D_{\rm flat}).
 \end{aligned}\tag{9}
$$
Even on a guessed table each mismatch count lies between zero and the corresponding second count. For example $Z_3-S_3\le Z_3\le M_2-Z_2+Z_3=N'_2$. The other disagreement class follows by swapping the last two indices and the equal classes follow from $S_j\le M_j=N'_j$. Thus $D_J$ is always a convex combination of the eight costs despite the signed increments. Use the clipped threshold on the entire slot. At each positive hidden point, when $D_J\le D_{\rm flat}$ take the four-symbol word $(B_i,U_i)$ on the special coordinates and select a cyclic window on the mesh minimizing mean cost against the true complemented restriction. Its unrestricted average over starts is $D_J$. The cost range is below two, so the loss to the mesh is at most $2(L/Q_{\rm ph}+1)/\ell$. When $D_J>D_{\rm flat}$ use constant symbol zero on the first window. The target's local slab gives mean at most $D_{\rm flat}+b'_0\tau'/\ell$ there.

Publicly check both losses at each required length against $10^{-10}$. They pass eventually since $w\ge.195/K$, $L\le h$, the grids are finite, and $4K/(.195 Q_{\rm ph})<10^{-14}$. This proves condition (H) of hidden.md. The full symbol word or the constant word used by the raw side is determined by the second schedule and table. That side uses all required windows, without learning which one is active.

### 4.5. One bucket layout per width

For the two classes of exterior zeros write $n_{g'}$ for the total and $c_{g'}$ for the additions. On the special zeros use the four classes of §4.4. For fixed assignments of these classes to positions use the bound on references
$$
 M_d=\prod_{g'=0,1}\binom{n_{g'}}{c_{g'}}\prod_{i=0}^3\binom{Z_i}{S_i}.
$$
This counts all references with the specified additions, ignoring the extra checks of $T_A$. Set
$$
 L_0=\lceil h/K\rceil,\qquad
 k=L_0\left\lfloor\max(0,D-\lceil\log M_d\rceil)/L_0\right\rfloor .
$$
There are constantly many possible widths. To choose a single ordered basis for them, take all $A$ passing the slab conditions, all assignments of the displacement bits on its zeros, all assignments of the bits $B_i$ on its special zeros and all count tables on these sets. For each take an indicator of the distinct images $\pi P'$ of those $M_d$ references. At positive width their count times $2^k$ is at most $2^D$. At width zero use the full quotient bound. Apply the doubling procedure of §2.2 in the $D$-dimensional space with lemma parameter $2d$. The number of sets is at most $2^{3d+b+o(d)}$, within the lemma, since there are $d+o(d)$ total zeros and $b+o(d)$ special zeros. They need only a scan of $2^{d+o(d)}$ additions per set. The $2^D$ trials and $2^D$ arguments per step and set fit $2^{6d+o(d)}$ total work.

For each $k$ express $\pi K'=U_k(b_{\rm pre},g)$, moving the first $k$ basis directions to the end, with $U_k$ the resulting invertible coordinate map, $b_{\rm pre}$ the first $D-k$ bits and $g$ the last $k$. The notation $U_k$ here denotes a matrix distinct from the pattern $U$. At fixed prefix $b_{\rm pre}$, candidate, class and tag, $\pi P'=\pi K'+\pi\delta$ ranges in **one coset** of the first $k$ directions. Thus at most $S(2d)$ projected reference points and hence at most that many $g$ occur. For the true checks, injectivity in §4.3 gives at most one term per such $g$. One can solve for $K'$ by the invertible stack $(\pi,T')$ given $b_{\rm pre},g,u,A$. Assign the contributing terms with retained $K'$ in order of $g$ to $S(2d)$ slots for this prefix, leaving unused slots inactive. Every nonzero correction with possible contribution is assigned exactly once.

Use $\zeta=K'|_I$ at each bucket position, with the fixed inverse of §4.1. For a true term we need
$$
 e_\zeta\otimes e_g\otimes e_{X(g)+Y},\quad
 X(q)=r_*+EU_k(b_{\rm pre},q)+D_0u=X_0+E_0 q,\quad
 Y=y\mathbf1_S . \tag{10}
$$
Here $E_0$ consists of the last $k$ columns of $EU_k$. Section 6 keeps the **same** $\zeta$ throughout, including at other bucket positions $q$. The inverse $\gamma$ can vary with $q$. The array at every $q$ and suffix vanishes when the complemented hidden word fails any of the window screens, which are tests on $\zeta$ alone. The same holds on every linear combination in these other factors, as required by §3.

### 4.6. Scheduling, coins and privacy

Use the following two lists with coefficients private to the client. Side 1 has both permutation occurrences and $F$. For each occurrence use exactly the candidates passing (P) for the first profile given $F$. For each such candidate and nonzero tag measure $r,s,M$ and guess all feasible $j,N'$. The displacement for the raw filter (12) can be computed from that occurrence, $F$, candidate and tag. Side 2 has $\sigma,F'$ and takes exactly the candidates passing (P) for the second profile given $(T,F')$. For each take one projection list and, on every nonzero tag, measure $r,s,j,N'$ and guess all feasible $M$. Both sides schedule all class tables passing the specified count conditions at $(r,s,j,M,N')$, then all prefixes, slots and pieces of §§4–7. All orders within a schedule are fixed.

Only the chosen occurrence of $\rho$ and the first candidate covering $(T,A'_O,A_J,F)$ are used for the actual calculation. Distinguish the two occurrence numbers even if the permutations coincide. Pair the corresponding schedules at the actual profile counts. Generate the selected projection with the joint coins of §4. Use fresh independent side-1 root triples $(r_*,E,D_0)$ on other copies and independent side-2 pairs $(C,y)$ on other candidates. Within each copy reuse its own seeds across the whole schedule. On the paired slots draw the bucket and hidden coins of §§3 and 6 for the true term or a dummy. In a paired slot with no term, take $g=0$ in the $k$-bit bucket, a zero hidden index and fresh lift coins, using the prescribed hidden dummy rule. Everywhere else generate just the appropriate one-side marginal, on bucket lists by uniform independent local seeds and on hidden lists by the §3 dummy rule. Retain the prescribed shared prefixes within a slot. Use zero coefficients on all unused copies, including all dummy projections. No transmitted marker indicates the pairing, the first successful candidate, any true slot or the active terms. The client knows the correspondence before receiving the replies.

The first schedule depends only on public data, the two displayed permutation occurrences and $F$, including the guesses of all feasible class counts. Each root triple has the same independent uniform law, including the selected one. The §6 lifts use fresh local uniform pairs even given the root data, and each hidden path has its fixed marginal given its parent coins. The filters and unshifted raw omissions use only this side's schedule and its local triple. Thus the entire first list law is independent of the target. On the other side $(\sigma,F')$ has fixed law. Conditional on these choices the schedule uses only those choices and public data, with uniform independent graph pairs $(C,y)$ by §4 and the dummy rule. The bucket and hidden one-side laws are again fixed. In particular the pattern for the hidden raw side is determined by the table, $F',c,u$ and the scheduled window. The graph side never needs the private pattern, by §3.3.3 of hidden.md. This proves exact second-list privacy. In the honest-server algorithm of §9 the remaining view is deterministic given the list and the database. The coefficient identities in §§4–7 recover the target for every random branch. The two different sizes of the schedules have no effect on this equality.
