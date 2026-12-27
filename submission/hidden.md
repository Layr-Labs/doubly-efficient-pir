# 3. The hidden split

This proves the structural part of (8) using §§1–2. The rate calculation follows in rates.md. All tests of existence, dimension and capacity are public with §1's fallback. Use a separate copy for each window of §4.1. At $e=w$ put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$, and use primed parameters from §2.1 at $d'$. Put the window first and complement its bits. The target pivot is $A=\mathbf1+\zeta_T$. The raw side alone uses the four-symbol word $U$ from §4.4. Impose simultaneously
$$
 \mathbb E\mathcal D^{(j)}(A,U)\le\widehat D+10^{-10}
 \quad\text{for every cost table }j. \tag{H}
$$
The average samples a uniform window position. The selected window satisfies (H). We also write a word for its sampled letter. Partition the path into A, B, H by the successive right endpoints $.0624,.0741,.195$. Take each interval open on the left and closed on the right. On A and B (mixed), screen the pivot only on the slab $\mathcal Q$ of §2.1. On H use its successful slab anchors after the basic §2.1 construction. Each screen passes fraction $1-o(1)$, and the root ensures every slice used here vanishes outside the screen.

## 3.1. First pivot and bucket

Use (3) with $l=h'$ tag bits, pivot basis $[Z'\mid R']$, $h-\ell$ suffix rows of $G$, and fresh uniform $D_0$. The projection goes on side 1. The zero-tag fiber contributes only the target. Each other potentially contributing physical pivot $q$ has a unique tag $v=(T_A R')^{-1}T_A(q+A)$, reference $P=q+R'v\supseteq A$, and suffix with known part $X=r+Eq_0+D_0v$ from (3). Flag the zero tests of $Gv$ as uncertain. The actual discrepancy is $y$ restricted to them. In both ranges first bucket widths are
$$
 k=L_0\left\lfloor\max(0,c_*-\lceil\log B\rceil)/L_0\right\rfloor,\qquad
 L_0=\lceil d'/2^{40}\rceil ,
$$
for capacities $c_*$ and bounds $B$ below. Use $q(a,j)=2^{-a}\binom aj$ for a binomial mass when two arguments are present. We use $2^{aH(j/a)}/(a+1)\le\binom aj\le 2^{aH(j/a)}$ by bounding a modal binomial probability with mean $j$ between $1/(a+1)$ and one. Empty factors equal one.

**Mixed partitions.** Put $b_s=.311$, $\xi=2b_s$, $b=\lfloor b_s\ell\rfloor$, $\epsilon=2^{-65}$. In each of a constant number of partitions assign each $q\in\mathcal Q$ a label $L$, a $b$-subset of its zeros. For every coloring of the zeros in eighteen colors require at least one partition with
$$
 \big||C\cap L|-\xi|C|\big|\le\epsilon\ell
 \quad\text{on all eighteen classes }C. \tag{16}
$$
A uniform $b$-subset of all sites hits $q$ (lies on zeros) with probability at least $p_*=\binom{\ell/2-\tau'}b/\binom\ell b$. Given a hit, a color of frequency $p$ on the zeros has mean count $bp$, within $2\tau'+1\le\epsilon\ell/2$ of the required center eventually. Its count $X$ satisfies $\mathbb E(1+t)^X\le(1+pt)^b$ by expansion, since $j$ prescribed draws have probability at most $p^j$ of that color. With $t=\epsilon/4$, $\ln(1+t)\ge t-t^2/2$ bounds a positive deviation $\epsilon\ell/2$ by $\exp(-\epsilon^2\ell/16)$. Apply also to complements. Thus failure given a hit is at most $\delta=2^{-\lfloor\epsilon^2\ell/32\rfloor}$ eventually.

Carry unmet requirements $(q,\text{coloring})$ from partition to partition. Within one, choose successive labels maximizing the sum over newly hit words of $2\delta$ times their requirement count minus their failure count for this label. Assign all newly hit words. If $B'$ requirements concern unassigned words, the average score is at least $\delta p_* B'$. Thus at least $p_* B'/2$ requirements are assigned and at most fraction $2\delta$ of those fail. When none remain to assign, finish by maximizing newly hit words. Geometric decrease gives $O((\ell+1)/p_*)$ labels. There are at most $48^\ell$ requirements, so $\lceil640/\epsilon^2\rceil$ partitions suffice by $48^\ell(2\delta)^{\lceil640/\epsilon^2\rceil}<1$ eventually. Verify coverage. Even $2^\ell$ rounds and $2^\ell$ trial labels each scanning all requirements cost $2^{8\ell+o(h)}$.

Let $K_L$ be the largest number of labels in one partition and $c_*=\ell-\lceil\log K_L\rceil$. Then
$$
 c_*/\ell\to D_s=gH(1/(2g))=1-H(b_s)+\tfrac12 H(\xi),
 \quad g=1-b_s,\qquad .58398<D_s<.58399.
$$
Indeed $p_*=2^{-(1-D_s)\ell+o(\ell)}$ and each label can hold at most $\sum_{|j-\ell/2|\le\tau'}\binom{\ell-b}j=2^{D_s\ell+o(\ell)}$ of the slab's $(1-o(1))2^\ell$ words. In each partition cut each label into chunks of $2^{c_*}$ words, padding final chunks with zeros at every suffix. Total size before suffixes is at most $|\mathcal Q|+K_L2^{c_*}\le 2^{\ell+1}$.

**Two tests per site.** At symbol $u=0,1,2,3$ use multiplicity $r_u=1,2,1,2$ respectively. In the first $2\ell$ suffix positions put two consecutive sites per pivot position $i$. Give the first site test $W_i=(R'v)_i$. Give the second the same test for $r_{U_i}=2$, otherwise a separate test $\Omega_i$ from $F'v$. Here $F'$ has $f_U=\sum_i(2-r_{U_i})$ rows in position order. Put $\Omega_i=*$ on the repeated sites, and $Z_i=(W_i,\Omega_i)$. A repeated test controls two **distinct** discrepancies. Use $G_o v$ on the remaining $h-3\ell$ sites. This describes $Gv$ in (3). All $h-\ell$ rows of $D_0$ are fresh. The site order is fixed independently of $U$.

For each $U$ take up to $\ell+1$ candidates for $(R',F',G_o)$, with independent fair entries in the trial law. Let $w$ count zeros of $G_o v$, $Q_o=q(h-3\ell,w)$ and $J=\mathbf1_L$. Record $w$ and counts of $(A,U,P,Z,J)$ with the given $U$ margin, $A,q=P+W$ in the slab, $A\le P$, (H), $b$ marked positions and $J=1$ only at $q=0$. Require (16) on the eighteen possible cells $(A,U,P,Z)$ there, three choices for $(A,P)$ times six for $(U,\Omega)$. Use $M(B\mid C)$ for the product over conditioning letters of the multinomial counts of $B$ given $C$ in a table. Put
$$
 Q_U=2^{-\ell-f_U}M(Z\mid U),\qquad
 M_Z=M(Z\mid A,U,J),\qquad M_P=M(P\mid A,U,J,Z).
$$
Require both bounds below.

* At each profile consisting of the $(U,Z)$ counts and $w$, at most $8N_{\rm prof}2^l Q_U Q_o$ nonzero tags realize it, where $N_{\rm prof}$ counts the polynomially many possible profiles.
* For every fixed slab anchor, used label and table consistent with the $(A,U,J)$ counts, at most $S(h)\max(1,2^{l-\ell-f_U}M_Z Q_o)$ tags realize its $(A,U,J,Z)$ counts and $w$.

Apply §2.2 with parameter $h$ to the second indicators, doubling on every column of the independent row stack. Its output has $\ell+f_U+h-3\ell\le h-\ell$ bits and the indicators have density $2^{-\ell-f_U}M_Z Q_o$. Use the general load at zero. Start with all slab anchors uncovered. In each candidate include as additional price
$$
 8\mathbf1_{\operatorname{rank}R'<l}
 +8\operatorname{avg}_{A\text{ uncovered}}\#\{x\ne0:x^\top T_A^0R'=0\}
 +\sum_{\rm profiles}\frac{\#\text{nonzero tags}}{4N_{\rm prof}2^lQ_UQ_o}.
$$
The initial mean is at most $8(2^{l-\ell}+2^{h'_0-l})+1/4<1$ eventually. Use §2.1 for conditional ranks. A tag output is uniform if any pending column participates and fixed otherwise. The price ends at most two, implying the first bound, full column rank, and success of $T_A^0R'$ on at least three quarters of uncovered anchors. Remove successes and repeat, achieving coverage within $\ell+1$ candidates. Complete $T_A$ on successes and choose a complement per candidate as in §2.1. Public preparation can ignore (H). There are $2^{2\ell+o(h)}$ tables per invocation from anchors and labels, and $4^\ell$ patterns. Trials and arguments each have $h-\ell$ bits, giving total work $2^{2h+2\ell+o(h)}$ including the rank and profile sums.

At a fixed partition and chunk form one set of real chunk indices per pattern, candidate, successful anchor and table including $w$. Require the unique true nonzero tag and reference to have the prescribed counts. Each tag in the second bound fixes $Z$ and allows at most $M_P$ references, since their counts are given with $(A,U,J,Z)$. In particular $P=W$ on $L$. Thus take
$$
 B=S(h)M_P\max(1,2^{l-\ell-f_U}M_Z Q_o). \tag{17}
$$
Cap $k$ from the first bucket rule at $\lfloor D_{\max}\ell\rfloor$ with $D_{\max}=.206$, adding at most one possible width. Use a single ordered basis of chunk indices by §2.2 with parameter $2\ell$ for all sets, doubling along independent columns until each set's width $k$. The final mean is at most one since $2^k B\le 2^{c_*}$ for positive $k$, and is automatic for $k=0$. Thus with the remaining basis coordinates fixed as prefix, there are at most $S(2\ell)$ contributing indices. The first $k$ bits are inherited. With $2^{3\ell+o(h)}$ sets per chunk and at most $2^\ell$ chunks in each partition the work fits $2^{6\ell+o(h)}$, including $2^\ell$ trials and arguments per set.

**H.** Use the basic §2.1 basis, one $G$, $Q_o=q(h-\ell,w)$ on its zero count. At each $w$ ensure at most $(h+1)2^l Q_o$ nonzero tags by minimizing the conditional expectation of the sum over counts of their numbers divided by $2^l Q_o$, as above without the rank terms. This takes $2^{2h+o(h)}$. Schedule $(A,U,P)$ counts with the given $U$ margin, anchor slab, $P\ge A$ and (H). Use $c_*=\ell-l$ and $B=M(P\mid A,U)$. Apply the quotient construction of §2.2 with parameter $2\ell$ to the references of each table in its fiber, over all successful anchors and $U$. There are $2^{3\ell+o(h)}$ sets and work at most $2^{5\ell+o(h)}$ including enumeration. Use (4), fixing prefix and $\gamma$, inheriting $g$. As $g$ varies the references are distinct in one coset, giving at most $S(2\ell)$ per table.

**Correspondence.** On the active first graph use the first successful candidate. In mixed corrections skip $q$ outside the slab, choose the first partition passing (16) for the actual colors, and use its assigned label and chunk. Per candidate, partition, chunk, table, width and prefix (in H include $\gamma$ and omit mixed fields) assign corrections to $S(2\ell)$ slots in pivot order. These capacities follow from the preceding set bounds.

On side 2 guess candidate, partition, table, nonzero tag, whole pivot and slot. Compute the reference, suffix fields and bucket. In mixed ranges test the slab of $q$, look up its assigned label and chunk and require the $(U,P,Z,J)$ counts and $w$. In H require the $(U,P)$ counts. Skip all tests involving the actual anchor beyond the prescribed count constraints. Thus every actual history occurs. At fixed tag the reference is bijective in the pivot before filtering. The global count test alone leaves at most $2^{\ell H(P\mid U,Z)}$ pivots in mixed ranges and $2^{\ell H(P\mid U)}$ in H. The first loops before filtering use at most $2^{\ell+l+o(h)}$ trials. Compute (3) on the physical pivot before reindexing. The inherited bits at this point are certain. Later projections use the entire reindexed slice including padding. Undo all basis and chunk maps at the **final** values of the bits, which may have changed.

## 3.2. Recursive graphs and choice of axes

Write the current point as $X+Y$, where $X$ is known on a raw history and $Y$ supported on the current flags. For stages $j=2,3$ and optionally 4, order the slice as a pivot $P$ of size $\ell$ and remainder $R$. Locally $P$ denotes axes. Choose test matrices $J,G$ as below before drawing a uniform independent $|R|\times\ell$ matrix $D_0$. Set
$$
 L=I+\operatorname{diag}(Y_P)J,\qquad B=D_0+\operatorname{diag}(Y_R)G .
$$
Here $J$ is strictly triangular in a specified algebra order. Use (1) on side 1 at the current point with slope $BL^{-1}$ in slice coordinates. At increment $Lv$ the graph point is
$$
 X+Y+\binom L B v
 =X+\binom v{D_0v}+Y\mathbf1_{\{\binom JGv=0\}}, \tag{5}
$$
with coordinatewise tests. Tag zero gives the incoming point. To evaluate it, subtract each nonzero-tag term from this graph.

A width $r$ defers $r$ pivot positions, fixing only the retained outputs. On the raw side loop over nonzero $v$, guess discrepancies on the retained flagged positions whose tests vanish, and use zero elsewhere. Some controls are guessed before choosing $r$ as described below. The known new words are $X_P+v$ plus the retained guesses and $X_R+D_0v$. On all still unfixed positions keep exactly the flags with zero tests. Guess all child slots. On a true term the actual discrepancies give exactly one correct sequence of guesses, including all zero values. Graph signs are $(-1)^{j-1}$ starting with the first projection. At the end enumerate all completions of flags on side 2 with sign $(-1)^j$ on the correct completion and zero on all unused occurrences. For padding use one fixed legal address with coefficient zero. This proves the identity by successive substitution.

After stage 3 with $z$ residual flags stop if $2^z\le2^\ell(3/2)^z$. Otherwise use stage 4 of width zero and stop. The count bound below gives stage 4 at most $2^{\ell+o(h)}(3/2)^z$ entries by $\sum_i q(a,i)2^i=(3/2)^a$. Thus at any $0\le p\le1$ the terminal charge is
$$
 2^{p\ell+\tau z+o(h)},\qquad c=\log(3/2),\quad \tau=1-p(1-c). \tag{6}
$$

Width and group count grids use multiples of $\lceil h/Q_0\rceil$. For a cyclic window of specified length in $N$ positions use starts $\lfloor iN/Q_0\rfloor$, $0\le i<Q_0$. A minimum window has at most its proportional flag count plus $h/Q_0$ by averaging, since each position is used at most the ceiling of its average number of uses. When needed rotate the window so the trailing $r$ positions for every $r$ have at least their proportional count within this window minus $h/Q_0+1$. Subtract the mean from its indicator, start after a minimum prefix sum, reverse and round the starting index to the preceding grid value. Use empty choices at length zero.

**Ordinary stages.** In H and at stage 4 put any inherited bucket first, then fill the pivot by a minimum window on the remaining positions. Use width zero. The H first bucket has length at most $\ell/2$. At stage 4 use the stage-3 deferrals as inherited, with their current flags. In mixed stage 3 first take one selected member from each group of the pool as specified below. Fill by a minimum window on the ungrouped pool alone, applying the trailing rotation there. Defer its last $r$ positions. All stage-2 deferrals go into the remainder, along with the unselected members, reserve and complementary window positions. Use fixed orders throughout, complementary cyclic order for windows.

**Mixed stage 2.** Write $d=k$ for the entering bucket length on axes $I$, $D=d/\ell$, and retain it throughout this stage. The next pivot also takes the two sites of every position in $L$, called the label source, and $m_b=\ell-d-2b$ ordinary positions from the $n_0=h-3\ell$ tail. Remaining tail positions form the pool. Both sites of every position outside $L$ form the reserve. At entry let $\beta=w/n_0$ and let $\chi$ be the flag fraction on the $2b$ label sites. Use their physical order, keeping repeated flags.

Use caps $\lfloor a_j\ell\rfloor$ at steps 2 and 3. In H and at step 4 all caps are zero. Use these constants.
~~~
range  a2     a3     p     beta2   beta3
A     .085     .122     1        .30908   .07595
B     .083     .12364   .96372   .3051    .07457
~~~
~~~
range  r2      r4      rK      rU      sigma2  sigma4  sigmaK  sigmaU
A     .059567  .096252  .09417   .081634  .218986  .564374  .079008  .357764
B     .057514  .092748  .090688  .07844   .220726  .572872  .079402  .36439
~~~

Put $\sigma_P=.41504$, $\eta_*=.829$. Use the **simple case** if $D<.022$ or $\beta>.58$. It uses no pairs, groups or controls and defers the last $r$ ordinary positions at width $r$. Otherwise use the **paired case**. Set $b_P=\lfloor a_2\ell\rfloor$ and take that many disjoint ordered pairs from the ordinary pivot, excluding controls. Pool groups have kinds $2,4,S$ and sizes $2,4,4$ respectively. An S quartet uses one retained pivot position called its control. Write $k_S=k_L+k_T$ where $k_L$ controls come from the label and $k_T$ from the ordinary pivot.

For $j=L,T$ set $\chi_L=\chi$, $\chi_T=\beta$ and
$$
 (r_j,\sigma_j)=(1-\chi_j)(r_K,\sigma_K)+\chi_j(r_U,\sigma_U).
$$
Among nonnegative grid counts $k_j$, $j=2,4,L,T$, maximize $\beta\sum_j r_j k_j$ subject to
$$
 \begin{aligned}
 k=\sum_j k_j&\le (1-a_3)\ell,\qquad
 \beta\sum_j\sigma_j k_j\le d-\sigma_P\beta b_P,\\
 k_L&\le 2b,\qquad k_T\le\lfloor\eta_*\ell\rfloor-d-2b .
 \end{aligned} \tag{A}
$$
Use zero groups at $\beta=0$, keeping the pairs. Set all these counts to zero in the simple case.

For each source take a cyclic window of the requested length with flag count within $h/Q_0+2$ of its proportional count. This exists since the exact-start average is the proportional count, successive counts differ by at most one, and rounding a start to the grid costs at most $h/Q_0+1$. Assign the selected controls in order, first from the label sites, then from the original tail. Call each K if certain, U if flagged. Thus the stated mixtures use known source fractions and actual counts can have a mesh error. No division by the selected length is needed.

The control capacities are nonnegative since $\eta_*-D_{\max}-\xi=.001$. Even using both full caps leaves at least $.171\ell>2a_2\ell$ noncontrols in the ordinary pivot. Also $.58\sigma_Pa_2<.022$, so the dimension budget is nonnegative in the paired case. The ungrouped pool has at least $h-7\ell$ sites eventually since $3+1-\xi+4\cdot.89<7$, enough for the ordinary window of step 3. Its length $\ell-k$ is at least $a_3\ell$, so none of the selected group members is deferred. Check all integer capacities publicly before use.

**Symbols and output order.** Use a common binary matrix $M$ on the $d$ inherited inputs for these sizes, with blocks $B$ of $1,3,2$ rows per pool group of kind $2,4,S$ and one row per pivot pair. On pivot word $q$ the group symbol is $Bq_I$, appending $q_t$ as **low** bit for S with control $t$. Use binary integers, xor and parity dot products. For each pool group let $x$ be its symbol on $X_P$. Select for stage 3 the member indexed from zero by $s_j$ of the **output** symbol, where
$$
 s_2=(0,1),\quad s_4=(0,0,1,2,1,3,2,3),\quad s_S=(0,1,2,1,3,0,2,3).
$$
For each pivot pair put $x=BX_I$, calling member $x$ the origin and the other the partner. Write $z=Bv_I$ in any block. At width $r$ activate the first $r$ pivot pairs, deferring in each member $Bq_I=x+z$ on output. Thus at $z=0$ defer the origin and at $z=1$ the partner. Pivot order is $I$, controls, remaining label sites, pairs, remaining ordinary positions. Keep retained outputs in order and append deferrals in pair order. The output slice and stage-3 selections use only fixed outputs and the scheduled layout.

For each trial width use the following patterns, fixed before knowing $v$. Record the entering flags on all members, $x$, kind and control status for each pool group (S uses its status, without a source field), and both flags, $x$ and activity on each pivot pair. A **base type** counts patterns jointly with their $z$ symbols. For each assignment of patterns and base type let $\mathcal T$ be the corresponding set of $m_c$-bit symbol words, $m_c=k_2+3k_4+2k_S+b_P$. Require
$$
 \Pr_{v_I}(Mv_I\in\mathcal T)
 \le S(h)\max(2^{-d},|\mathcal T|2^{-m_c}) \tag{K}
$$
under uniform input. Apply §2.2 with parameter $h$ to indicators in $m_c$ bits, doubling on all $d$ columns and using the general mean bound at zero. This covers even $x$ depending on $M$. There are at most $2^{3k_2+7k_4+8k_S+3b_P+o(h)}$ tables, since activity is determined by width and types have polynomially many values. Including trials and arguments costs $2^{5k_2+13k_4+12k_S+5b_P+o(h)}\le 2^{h+o(h)}$ by $.075(13\cdot.89+5\cdot.087)<1$.

**Permuting the tail.** Order the tail after removing its controls by one of constantly many public permutations, filling the rest of the ordinary pivot and then the pool in order of kinds, ungrouped last. All $x$ and control statuses are already fixed. For each class of groups or pairs given by the pattern fields excluding flags, and at every width, require counts of each flag word within $h/Q_0$ of the prediction from independent flags with the remaining tail's density. Also test singleton flags on the ungrouped pool and ordinary pivot singles excluding controls, separating retained and deferred. The remaining length exceeds $.75h$ eventually by $1-.075(3+\eta_*-\xi)>.75$, so its density differs from $\beta$ by at most $2/Q_0+o(1)$. Coupling up to four trials therefore permits errors $9h/Q_0+o(h)$ against $\beta$.

For one count the uniform permutation mean differs from prediction by at most six by coupling draws with replacement up to the first repeat. Conditional expectations on exposing successive images differ by at most two between possible next images, by exchanging two images in the completions. Thus the centered increments have conditional exponential moment at $t$ at most $\cosh(2t)\le\exp(2t^2)$ by convexity and the series. Multiplying and optimizing Markov gives two-sided tail $2\exp(-z^2/(8h))$ at deviation $z$. Use $z=h/(2Q_0)$ and sum over constantly many tests. Failure is eventually below $\exp(-h/(64Q_0^2))$. Cover all $\le2^{n_0+4k+b_P}\le2^{2h}$ flag and class inputs by $256Q_0^2$ permutations. For each minimize the number still missed in conditional expectation, image by image. The stated failure fraction bounds the remaining proportion at each round. Enumerating remaining flag words at given weight computes conditional probabilities, with polynomially many binomial denominators of polynomial bit length. Work is at most $2^{2n_0+4k+b_P+o(h)}\le2^{3h+o(h)}$. Check coverage and use the first passing choice.

## 3.3. Tests, widths and simultaneous construction

We give one construction for all stages after the first. A free row uses independent fair entries in the trial law, fixed deterministically below. Outside mixed stage 2 use no distinguished inherited block, groups, pairs or controls in this construction, even if some pivot axes came from a previous deferral. Put $Z=v$ in reverse storage order, so the first $r$ coordinates are deferred. All flagged rows in the remainder are free. The rest of this paragraph specifies the mixed second step.

On each pivot pair with origin $o$ and partner $t$ put $u_j=v_o$, $s'_j=v_o+v_t$, and test the origin by $z$. Let $Z$ consist of the pair sums in order, then all other fresh noncontrol pivot inputs in reverse order. Thus $(u,Z)$ are equivalent coordinates for the $M_0=\ell-d-k_S$ fresh noncontrols. In all cases test the partners then individuals in chain order by
$$
 T=J' Z,
$$
where $J'$ is strictly lower triangular with unit subdiagonal and free entries farther below. In ordinary stages $M_0=\ell$. Use zero rows on $I$ at the mixed second stage. In that stage let $\mathcal C$ denote all controls. Write $v_C$ for their inputs in order and use
$$
 T_C=H_c(u,Z)+L_c v_C
$$
with all entries of $H_c$ free and $L_c$ strictly lower triangular with all entries below the diagonal free. The $i$-th test can thus depend on earlier control inputs. This is one linear map, including for K controls whose test is unused. The order $I$, successive pairs, individuals in chain order and finally controls makes $J$ strictly triangular, proving invertibility in (5). Convert back to scheduled physical order for the actual graph.

Use zero rows of $G$ on unflagged positions and free rows on all $\ell$ inputs where specified, including flags in the reserve and ungrouped pool. For flagged group members apply the following rules.

* In kinds 2 and 4 give the member $s_j(x)$ a free row. The other member of a pair uses $z$. For a quartet use dot products with $z$ in increasing remaining member order, with row triples indexed by $x=0,\ldots,7$ given by
$$
 (7,5,1),(1,7,5),(2,5,4),(6,1,4),(4,2,5),(6,7,2),(4,6,1),(2,6,7).
$$
* In S use standardized member order $\pi_x(0),\ldots,\pi_x(3)$ and $w=T_x^{-1}(z,v_t)$ where $t$ controls this group. The invertible linear maps $T_x$ fix the low unit vector $1$ and satisfy $s_S(x+T_x a)=\pi_x(s_S(a))$. Verify by tabulating all eight inputs using the following triples $(T_x(2),T_x(4),\pi_x)$ in order.
~~~
(2,4,0123) (5,3,1032) (2,5,2103) (4,3,1230)
(5,2,3012) (3,4,0321) (3,5,2301) (4,2,3210)
~~~
For K give member zero a free row and the others dot products with $w$ by $1,3,7$ respectively. For U use rows $7\cdot w+(Jv)_t,\,1\cdot w,\,2\cdot w,\,4\cdot w$ in order. These are linear tests.

Before choosing width, guess discrepancies $\zeta_t$ on surviving U controls, zero on all others. The true branch uses the actual discrepancies. Then $q_I=X_I+v_I$ and $q_t=X_t+v_t+\zeta_t$ determine the output selectors at every width. In standardized order the S selector uses $w+\zeta_t$ since $T_x$ fixes 1. Refine the base type by recording also $v_t+\zeta_t$ in S, called the effective low bit. Let $Q_c$ be the probability of this full type on uniform $v_I$ and independent fair effective low bits. It is computable by enumeration.

At each trial width form two products $Q_f,Q_p$ of binomial masses $q(a,i)$ on sets of $a$ tested rows with $i$ zeros. Include only flagged rows. In $Q_f$ use the free $G$ rows, separately for ungrouped pool, reserve, selected and unselected group members, or one set on ordinary stages. In $Q_p$ use chain tests separately on retained and deferred positions and a separate set of U tests for each class $g$ given by group pattern, $z$ and effective low bit. There are at most $8\cdot16\cdot4\cdot2=1024$ such classes. Prescribed tests contribute to neither product. Choose the largest grid width satisfying
$$
 2^r Q_f Q_p\le1 .
$$
Zero passes. Only the two chain sets can change across widths for fixed initial guesses. Guess the remaining surviving retained flags as in §3.2.

Let $r_0,r_o,r_g$ count zero tests on flagged retained chain positions, flagged retained origins of pivot pairs, and U class $g$, respectively. Record also $z_g$ discrepancy ones among these $r_g$. The full type specifies the set sizes and $r_o$. Together with tested counts and $(z_g)$ it gives all selected and unselected surviving counts from prescribed rows. For U the pairs (test, discrepancy) are $(0,0),(0,1),(1,0)$ with multiplicities $r_g-z_g,z_g,|g|-r_g$, determining actual $w$ from the effective symbol. All these data in fixed alphabets have polynomially many profiles. With absent fields empty, products one and counts zero, use the following two bounds at once.

**Mean count before choosing a width.** At each trial width include the full type, tested counts and vector $(z_g)$ in a profile $\pi$. Let $N_\pi$ count pairs of a nonzero tag and a permitted retained guess word with this profile, before imposing the width rule. It includes the initial control guesses. Put $m_\pi=\mathbb E N_\pi$ in the uniform trial on all free entries. Require simultaneously
$$
 N_\pi\le 2P_* m_\pi \tag{F}
$$
where $P_*$ counts positive means across all trial widths. Include as additional price in §2.2 the average of $N_\pi/m_\pi$ over those profiles, zero for an empty family. Zero means give zero counts throughout the finite trial space. The initial price has mean at most one, so its final value at most two gives (F).

For both initial and conditional expectations enumerate nonzero tags and retained guess words with zeros elsewhere. They determine the tested sets, type and all effective low bits. Reject illegal support, inconsistent prescribed origins or wrong discrepancy counts. Require zero tests where ones are guessed. Each free, chain and control test is fixed or fair according to whether a pending entry acts on a one in the input basis of that row. The outputs of these rows are independent for fixed tag, since $L_c$ acts on the actual inputs. Use shifted binomial counts on the unforced rows. The prescribed pool tests impose no further conditions here. The means and comparison sums use polynomial-bit arithmetic, since $P_*$ is polynomial and each mean has at most polynomially many bits. The price proof in §3.6 bounds the resulting weighted sums.

**Graph multiplicity.** At a positive passing width fix the retained pivot output of (5), offset $X_P+Y_P$ and diagonal mask $\Lambda=\operatorname{diag}(Y_P)$, zero on $I$ in the mixed second step. This fixes $v_I$, control outputs and effective low bits, orientations and the tested sets. With $D=[1,r]$ and $R$ the other indices of $Z$, use $Z_D$ as free inputs. They are active pair sums or deferred individual inputs. On an active pair with origin retained, $u_j$ is fixed since the origin test is $z$. If the partner is retained, $u_j=s'_j+c_j+\Lambda_t T_j$ from its output. On an inactive pair $u_j$ is fixed and the sum satisfies the same form as a retained individual. Thus, absorbing fixed offsets and writing $\Lambda_R$ for partner or individual masks,
$$
 \begin{aligned}
 T_D&=J'_{DD}Z_D,\quad u=b'+K_1 Z_D+K_2T_D,\\
 Z_R&=a+\Lambda_R T_R,\quad
 T_R=(I+J'_{RR}\Lambda_R)^{-1}(J'_{RR}a+J'_{RD}Z_D).
 \end{aligned}
$$
The rectangular matrices $K_1,K_2$ use only orientations and masks. All the controls are retained, so $v_C=a_C+\Lambda_C T_C$ for a fixed offset. Substitute
$$
 T_C=(I+L_c\Lambda_C)^{-1}(H_c(u,Z)+L_c a_C).
$$
The inverse is unit triangular. Finally evaluate free $Gv$ on the whole tag. Empty fields give the ordinary case.

Use $v_I,u,Z,v_C$ as the basis for free $G$ rows. Choose the columns outside $Z$ first (including all of $L_c$), one at a time, then $Z$ columns in descending order, taking all free entries of each column together. Fix $Z_r$ either way and change $Z_{1:r-1}$ to $T_{2:r}$ by the unit lower triangular $J'_{2:r,1:r-1}$. At column $i<r$ the effective column of the latter inputs into
$$
 (T_R,T_C,G_{\rm free}v)
$$
is known and uniform on a uniform trial. Indeed condition on the new entries within $D$. In the original $Z_i$ column, the fresh free entries into $T_R$ have the fixed invertible map displayed above, since the forced subdiagonal is inside $D$. This determines the coefficients into $Z_R$ and $u$. Fresh direct entries of $H_c$ give independent uniform translations into $T_C$ via its fixed invertible triangular multiplier. This determines the coefficients into $v_C$, after which direct entries into free $G$ give the last independent translations. The change of variables adds only a combination of fixed later columns, since the inverse column uses chain columns $i$ and later. No coefficient depends on affine offsets or $Z_r$.

Apply §2.2 with parameter $h$ in the same column choices as (F). Use one table per positive width, $v_I$, effective control increment $q_C+X_C$, retained mask off $I$ and passing tested count vector, at fixed entering data. Start with its count indicator on the displayed random arguments and deterministic $T_{2:r}$, with $T_1=0$ and unused coordinates unrestricted. Double at each $i<r$ by the effective column and deterministic unit shift $i$. All deterministic shifts occur, so the final mean at any deterministic argument is at most $2^{r-1}\cdot 2Q_pQ_f\le1$, allowing for the forced zero. This includes $r=1$. The load at the affine offset and zero deterministic argument counts compatible extensions for fixed $Z_r$. With an actual output only one $v_I$, effective control word and retained mask apply. There are at most $(h+1)^{1030}$ tested vectors. Thus $2(h+1)^{8192}S(h)$ slots suffice per width and retained output. At zero width invertibility suffices outright.

There are at most $\ell$ column steps and at most $h$ bits each for trial and combined argument dimensions, counting at most one pivot row per pivot position and one free row per remaining position. Tables times deterministic arguments number at most $2^{\ell+k_S+o(h)}$ since masks and deterministic arguments together use at most $\ell-d$ bits, with $d+k_S$ more for $v_I$ and controls. Precompute choices for pivot flags, at most $4k$ group flags and $d+k_S$ entering bits on $I$ and controls. Other free rows need only counts and are inserted in order. Use $d=k=k_S=0$ here for ordinary stages. The work including at most $2^{2\ell+o(h)}$ tags with guesses per trial fits
$$
 2^{2h+2\ell+4k+d+2k_S+o(h)}\le 2^{3h+o(h)}
$$
by $2+.075(2+4\cdot .89+.206+2\cdot .829)<3$ in the mixed second stage, and $\ell\le.195h$ elsewhere.

## 3.4. Scheduling, privacy and storage

On side 1 always include all windows, $\ell+1$ candidate positions in mixed ranges and one in H. Include all ambient count tables, even those failing (H) or the $U$ margin, all applicable physical partitions, chunks, grid widths and fixed prefixes. At later stages include all layout choices (counts, windows, permutations and rotations), widths, retained outputs and slots, also for the optional stage. Include all ancestor indices and slots in each scheduled key. Per active parent assign actual tags by width and retained output to slots in tag order. Only the selected window, candidate and layouts and assigned descendants have active coefficients. Dummies throughout use zero coefficients. The raw side takes the tests of §3.1 and makes its own later choices from the guessed history. Each true term has the corresponding scheduled key. No tags, guesses or activity markers are sent.

Each first slope is uniform given $y$ by (3), as its second block determines $D_0$ and the first then determines $E$. Applying the inverse transpose pivot basis change to the Walsh frequencies preserves uniform physical slopes. On side 2 the first seeds $(r,E,D_0)$ are jointly uniform since $y$ masks the translation. Use independent seeds per candidate and window, with independent uniform marginal draws for dummies. At each later key use a fresh $D_0$ shared by all raw guesses reaching that key. Given the earlier coins the real slope $BL^{-1}$ is uniform by bijectivity in $D_0$. Use $D_0$ itself on dummies. Thus all ordered graph addresses have a common joint law even across different $U$. The raw list is entirely determined by its pattern, public choices, initial raw seeds and the later independent matrices. This proves each required marginal including repetitions and stopping. Only the client uses the true discrepancies for coefficients.

For storage fix a history of public layout choices and widths, excluding candidates, slots, counts of empirical data and activity. In the first graph one physical transform per window suffices. Thereafter the first reindexing partitions at most $2^{h+1}$ cells including padding. Each further layout partitions every slice. Indeed fix $q_I$ first, which determines all deferred pair members. Fixing remaining retained outputs determines the next selections. Each child is therefore a disjoint slice even where free axes vary with the prefix. All bases, symbol matrices and axis selections used for storage are common at their public indices. Masks and flags need no stored copies. A slice on $a$ bits uses one Walsh transform and $2^{a-\ell}$ graph reads per visit. The bounded number of layout histories gives $O(2^h)$ cells per side including raw storage. Polynomial empirical schedules and subexponential slot factors at bounded depth give side 1 at most $2^{h-\ell+o(h)}$ reads. All public generation fits $2^{3h+o(h)}$ as above.
