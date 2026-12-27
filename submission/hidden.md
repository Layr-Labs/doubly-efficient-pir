# 3. The hidden split

This proves the structural part of (8) using §§1–2. The rate calculation follows in rates.md. All tests of existence, dimension and capacity are public with §1's fallback. Use a separate copy for each window of §4.1. At $e=w$ put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$, and use primed parameters from §2.1 at $d'$. Put the window first and complement its bits. The target pivot is $A=\mathbf1+\zeta_T$. The raw side alone uses the four-symbol word $U$ from §4.4. Impose simultaneously
$$
 \mathbb E\mathcal D^{(j)}(A,U)\le\widehat D+10^{-10}
 \quad\text{for every cost table }j. \tag{H}
$$
The average samples a uniform window position. The selected window satisfies (H). We also write a word for its sampled letter. Use bands A, B, H with right endpoints $.0625,.0732,.195$, open on the left and closed on the right. A and B are the mixed bands. In every band screen the pivot only by the slab $\mathcal Q$ of §2.1. This retains fraction $1-o(1)$ and the root ensures all slices vanish off the screen.

## 3.1. First pivot, bucket and order of the suffix

Use (3) with $l=h'$ tag bits, pivot basis $[Z'\mid R']$, $h-\ell$ suffix rows of $G$, and fresh uniform $D_0$. The projection goes on side 1. The zero-tag fiber contributes only the target. Each other potentially contributing physical pivot $q$ has a unique tag $v=(T_A R')^{-1}T_A(q+A)$, reference $P=q+R'v\supseteq A$, and suffix with known part $X=r+Eq_0+D_0v$ from (3). Flag the zero tests of $Gv$ as uncertain. The actual discrepancy is $y$ restricted to them. Before clipping, use the first bucket width
$$
 k=L_0\left\lfloor\max(0,c_*-\lceil\log B\rceil)/L_0\right\rfloor,\qquad
 L_0=\lceil d'/2^{40}\rceil ,
$$
where $c_*=\ell$ and $B$ is given below. Use $q(a,j)=2^{-a}\binom aj$ for a binomial mass when two arguments are present. We use $2^{aH(j/a)}/(a+1)\le\binom aj\le 2^{aH(j/a)}$ by bounding a modal binomial probability with mean $j$ between $1/(a+1)$ and one. Empty factors equal one.

**Two tests per site.** At symbol $u=0,1,2,3$ use multiplicity $r_u=1,2,1,2$ respectively. In the first $2\ell$ suffix positions put two consecutive sites per pivot position $i$. Give the first site test $W_i=(R'v)_i$. Give the second the same test for $r_{U_i}=2$, otherwise a separate test $\Omega_i$ from $F'v$. Here $F'$ has $f_U=\sum_i(2-r_{U_i})$ rows in position order. Put $\Omega_i=*$ on the repeated sites, and $Z_i=(W_i,\Omega_i)$. A repeated test controls two **distinct** discrepancies. Use $G_o v$ on the remaining $h-3\ell$ sites. This describes $Gv$ in (3). All $h-\ell$ rows of $D_0$ are fresh. The site order is fixed independently of $U$.

For each $U$ take up to $\ell+1$ candidates for $(R',F',G_o)$ with independent fair entries in the trial law. Write $w$ for the number of zeros of $G_o v$, and $Q_o=q(h-3\ell,w)$. Record $w$ and counts of $(A,U,P,Z)$ with the given $U$ margin, $A,q=P+W$ in the slab, $A\le P$, and (H). Here $M(B\mid C)$ is the product over conditioning letters of the multinomial counts of $B$ given $C$. Put
$$
 Q_U=2^{-\ell-f_U}M(Z\mid U),\qquad
 M_Z=M(Z\mid A,U),\qquad M_P=M(P\mid A,U,Z).
$$
Require both bounds below.

* At each profile consisting of the $(U,Z)$ counts and $w$, at most $8N_{\rm prof}2^l Q_U Q_o$ nonzero tags realize it, where $N_{\rm prof}$ counts the polynomially many possible profiles.
* At each slab anchor and table consistent with its $(A,U)$ counts, at most $S(h)\max(1,2^{l-\ell-f_U}M_ZQ_o)$ tags realize the $(A,U,Z)$ counts and $w$.

Apply §2.2 with parameter $h$ to the second indicators, doubling on every column of the independent row stack. Its output has $\ell+f_U+h-3\ell\le h-\ell$ bits and the indicators have density $2^{-\ell-f_U}M_Z Q_o$. Use the general load at zero. Start with all slab anchors uncovered. In each candidate include as additional price
$$
 8\mathbf1_{\operatorname{rank}R'<l}
 +8\operatorname{avg}_{A\text{ uncovered}}\#\{x\ne0:x^\top T_A^0R'=0\}
 +\sum_{\rm profiles}\frac{\#\text{nonzero tags}}{4N_{\rm prof}2^lQ_UQ_o}.
$$
The initial mean is at most $8(2^{l-\ell}+2^{h'_0-l})+1/4<1$ eventually. Use §2.1 for conditional ranks. A tag output is uniform if any pending column participates and fixed otherwise. The price ends at most two, implying the first bound, full column rank, and success of $T_A^0R'$ on at least three quarters of uncovered anchors. Remove successes and repeat, achieving coverage within $\ell+1$ candidates. Complete $T_A$ on successes and choose a complement per candidate as in §2.1. Public preparation can ignore (H). There are at most $2^{\ell+o(h)}$ tables per invocation from the slab anchors, and $4^\ell$ patterns. Trials and arguments each have at most $h-\ell$ bits, giving total work $2^{2h+2\ell+o(h)}$ including the rank and profile sums.

**Full physical bucket.** Form one set of physical words $q\in\mathcal Q$ per pattern, candidate, successful anchor and table. Require the true tag of $q$ to be nonzero and its $P,Z,w$ to satisfy the counts. Every tag counted in the second bound fixes $Z$ and allows at most $M_P$ references. For each, $q=P+W$ is fixed. Thus a bound on set size is
$$
 B=S(h)M_P\max(1,2^{l-\ell-f_U}M_ZQ_o). \tag{17}
$$
Cap $k$ at $\lfloor D_{\max}\ell\rfloor$ with $D_{\max}=.24$ in the mixed bands and $D_{\max}=.5$ in H. There are constantly many possible widths. At dimension $\ell$ apply §2.2 with parameter $2\ell$ once to these sets, extending a single ordered basis by independent columns. Freeze each constraint at its width. For $k>0$ we have $2^kB\le2^\ell$ and for $k=0$ the initial mean is at most one. Keep the first $k$ basis coordinates as the inherited word $g$, writing the others as prefix $b_0$. For a fixed prefix and constraint there are at most $S(2\ell)$ contributing $q$. With $2^{3\ell+o(h)}$ sets over all patterns and anchors, and $2^\ell$ trials and arguments, this takes $2^{5\ell+o(h)}$ work including enumeration.

**Two windows at a physical pivot.** Write $d=k$, $D=d/\ell$, $m_0=\ell-d$. Choosing the first sites more often can help because only they always use $W_i$. In every band use the allocation set
$$
 \vartheta\in\{0,.035,.145,.19,.23\},\qquad
 m_1=\min(m_0,\lfloor (1+\vartheta)m_0/2\rfloor),\qquad m_2=m_0-m_1.
$$
For each kind $b=1,2$ list the $b$th sites of positions $i$ with $q_i=0$, in order. Take a cyclic window of $m_b$ sites with a start from §3.2's grid. If the list is too short, take the entire list, then fill from sites of the same kind with $q_i=1$ in order. This rule works throughout the cube since each kind has $\ell$ sites. Concatenate the two windows, first kind first. Minimize the entering flag count of this source over the allocation and the two starts, with first ties. All first projection count tests precede this minimization.

The source supplies all fresh pivot positions at stage 2. The unused sites among the first $2\ell$ are the reserve in physical order. The last $n_0=h-3\ell$ sites form the pool. Write $\chi$ for the source flag fraction and $\beta=w/n_0$.

For each width and fixed triple $j$ (allocation and two grid indices) this defines a public permutation $\Pi_{q,d,j}$ putting the source first, then the reserve and the pool. Each grid index specifies a start whose offset may depend on the pivot. Use this rule on the entire cube including words outside the slab. Before stage 2 reindex the storage coordinates by
$$
 (q,s)\longmapsto(b_0,g,\Pi_{q,d,j}s). \tag{16}
$$
Here $s$ denotes an arbitrary suffix. This is a bijection even on each fixed prefix, with inverse obtained by recovering $q$ from $b_0,g$ and undoing its own permutation. The permutation may vary throughout the inherited cube. At fixed $j$ it does not use $U$, any candidate or any test outcomes. The raw algorithm chooses $j$ from the flags. The graph schedule uses all $5Q_0^2$ triples, a constant number of layouts. At a later read the inherited bits may have changed. Invert (16) using the **final** $g$ and hence the **final** physical pivot.

**Correspondence.** On the active first graph use the first successful candidate. Skip zero tags and words outside the slab when assigning corrections. For each candidate, table, width and prefix assign the true corrections in pivot order to $S(2\ell)$ slots. On side 2 guess candidate, table, nonzero tag, whole pivot and slot. Compute the reference, suffix fields and bucket. Require the slab of $q$, the $(U,P,Z)$ counts and $w$. Use no actual anchor in these tests beyond the prescribed count constraints. At fixed tag the reference is bijective in $q$ before filtering, so the counts alone leave at most $2^{\ell H(P\mid U,Z)}$ pivot guesses. The loops before filtering take at most $2^{\ell+l+o(h)}$ trials.

For each history use (3) on the physical pivot and apply (16) to its point. That is, use $g$ as certain bits and permute $X$ and the flags by the same $\Pi_{q,d,j}$. On a true history this permutes the actual discrepancy as well, since a coordinate permutation is linear. All true histories occur. Later projections act on the full reindexed slices.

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

**Ordinary stages.** The second pivot consists of the inherited word $I$ of length $d$ followed by the source of §3.1. Retain $I$ throughout stage 2. In H take width zero at all later projections, with no groups or controls. In mixed stage 3 first take one selected member from each group of the pool as specified below. Fill the rest by a minimum window on the ungrouped pool, applying the trailing rotation there. Defer its last $r$ positions. All stage-2 deferrals go into the remainder, along with the unselected members, reserve and complementary window positions. In H at stage 3 take a minimum window from the remaining coordinates. At stage 4 in any band take the stage-3 deferrals first with their current flags and fill by a minimum window from the others. Use fixed orders throughout, complementary cyclic order for windows.

**Mixed stage 2.** Use caps $\lfloor a_j\ell\rfloor$ on widths at stages 2 and 3. In H use $p=0$, and at stage 4 use width zero. The mixed data are
~~~
band  a2    a3      p     beta2  beta3   eta*
A     .080  .117    1     .277   .0755   .839
B     .082  .1203   .971  .272   .073    .835
~~~
~~~
band  r2      r4      rK      rU      sigma2  sigma4  sigmaK  sigmaU
A     .059802 .096938 .094850 .082198 .219163 .564664 .079144 .358047
B     .058202 .094232 .092160 .079738 .220576 .571495 .079486 .363375
~~~

Put $\sigma_P=.41504$. When $D<.036$ or $\beta>.58$ take the **simple case** with no groups, pairs or controls. Rotate the source by the trailing rule and defer its last $r$ positions at width $r$. Otherwise take the **paired case**. Use $b_P=\lfloor a_2\ell\rfloor$ disjoint ordered pairs of noncontrol source positions. Pool groups have kinds $2,4,S$ of sizes $2,4,4$. Each S quartet uses a retained source position as its control. Put
$$
 (r_S,\sigma_S)=(1-\chi)(r_K,\sigma_K)+\chi(r_U,\sigma_U).
$$
Choose nonnegative grid counts $k_j$ for $j=2,4,S$ maximizing $\beta\sum_j r_j k_j$ subject to
$$
 \begin{aligned}
 k=\sum_j k_j&\le (1-a_3)\ell, \qquad
 \beta\sum_j\sigma_j k_j\le d-\sigma_P\chi b_P,\\
 k_S&\le\lfloor\eta_*\ell\rfloor-d .
 \end{aligned} \tag{A}
$$
At $\beta=0$ use zero groups and keep the pairs. In the simple case take all counts, including $b_P$, zero.

Use a cyclic window in the source of length $k_S$ with flag count within $h/Q_0+2$ of $\chi k_S$. Its exact-start average is the proportional count, successive counts differ by at most one, and rounding a start to the grid costs at most $h/Q_0+1$. Assign the chosen controls in order as K if certain and U if flagged. There is no division by the number selected.

We have $\sigma_Pa_2<.036$ and $D_{\max}<\eta_*<1-a_3$, so the paired budgets are nonnegative. At least $(1-\eta_*)\ell>2a_2\ell$ noncontrols remain. The ungrouped pool has at least $h-7\ell$ positions eventually by $3+4\cdot.89<7$, enough for the remaining window of stage 3. Its requested length $\ell-k$ is at least $a_3\ell$, so no selected group member is deferred. In H there is room since $1-3\cdot.195>.195$. Check every integer capacity publicly before use.

**Symbols and output order.** Use a common binary matrix $M$ on the $d$ inherited inputs for these sizes, with blocks $B$ of $1,3,2$ rows per pool group of kind $2,4,S$ and one row per pivot pair. On pivot word $q$ the group symbol is $Bq_I$, appending $q_t$ as **low** bit for S with control $t$. Use binary integers, xor and parity dot products. For each pool group let $x$ be its symbol on $X_P$. Select for stage 3 the member indexed from zero by $s_j$ of the **output** symbol, where
$$
 s_2=(0,1),\quad s_4=(0,0,1,2,1,3,2,3),\quad s_S=(0,1,2,1,3,0,2,3).
$$
For each pivot pair put $x=BX_I$, calling member $x$ the origin and the other the partner. Write $z=Bv_I$ in any block. At width $r$ activate the first $r$ pivot pairs, deferring in each member $Bq_I=x+z$ on output. Thus at $z=0$ defer the origin and at $z=1$ the partner. Pivot order is $I$, controls, pairs, remaining source positions. Keep retained outputs in order and append deferrals in pair order. The output slice and stage-3 selections use only fixed outputs and the scheduled layout.

For each trial width use the following patterns, fixed before knowing $v$. Record the entering flags on all members, $x$, kind and control status for each pool group, and both flags, $x$ and activity on each pivot pair. A **base type** counts patterns jointly with their $z$ symbols. For each assignment of patterns and base type let $\mathcal T$ be the corresponding set of $m_c$-bit symbol words, $m_c=k_2+3k_4+2k_S+b_P$. Require
$$
 \Pr_{v_I}(Mv_I\in\mathcal T)
 \le S(h)\max(2^{-d},|\mathcal T|2^{-m_c}) \tag{K}
$$
under uniform input. Apply §2.2 with parameter $h$ to indicators in $m_c$ bits, doubling on all $d$ columns and using the general mean bound at zero. This covers even $x$ depending on $M$. There are at most $2^{3k_2+7k_4+8k_S+3b_P+o(h)}$ tables, since activity is determined by width and types have polynomially many values. Including trials and arguments costs $2^{5k_2+13k_4+12k_S+5b_P+o(h)}\le 2^{h+o(h)}$ by $.0732(13\cdot.89+5\cdot.083)<1$.

**Two public permutation families.** In the paired case permute the source after removing the controls, filling the ordered pairs and then the remaining singles. Independently permute the pool, filling the groups in order of kinds and leaving the ungrouped positions last. The values $x$ and control statuses have already been fixed. For every class of pairs or groups given by the pattern fields excluding flags and for every width, require the counts of each flag word within $h/Q_0$ of the prediction from independent flags with that array's density. Include singleton counts on source singles and the ungrouped pool. For the pool the density is $\beta$. For the remaining source of length $m$ the density differs from $\chi$ by at most $(h/Q_0+2)/m$. Multiplying by at most $m$ trials of at most two members and coupling gives total errors within $4h/Q_0+o(h)$ against $\chi$, including the original tolerance. In the simple case only the trailing rule on the source is needed.

Construct separate families for the two arrays. For one count the uniform permutation mean differs from prediction by at most six by coupling draws with replacement up to the first repeat. Conditional expectations on exposing successive images differ by at most two between possible next images, by exchanging two images in the completions. Thus the centered increments have conditional exponential moment at $t$ at most $\cosh(2t)\le\exp(2t^2)$ by convexity and the series. Multiplying and optimizing Markov gives two-sided tail $2\exp(-z^2/(8h))$ at deviation $z$. Use $z=h/(2Q_0)$ and sum over constantly many tests. Failure is eventually below $\exp(-h/(64Q_0^2))$. At array length $m\le h$ cover all $\le 2^{m+4k+b_P}\le 2^{2h}$ flag and class inputs by $256Q_0^2$ permutations. For each minimize the number still missed in conditional expectation, image by image. The stated failure fraction bounds the remaining proportion at each round. Enumerating remaining flag words at given weight computes conditional probabilities, with polynomially many binomial denominators of polynomial bit length. Work fits $2^{2m+4k+b_P+o(h)}\le 2^{3h+o(h)}$. Check coverage and use the first passing choice.

## 3.3. Tests, widths and simultaneous construction

All free entries in the trial law are independent fair bits. In mixed stage 2 use zero tests on $I$. In pivot pair $j$ with origin $o$ and partner $t$ put $u_j=v_o$, $s_j'=v_o+v_t$, and test the origin by $z$. Let $Z$ list the pair sums in order, the remaining noncontrol source inputs in reverse order, then the control inputs in order. Thus $(v_I,u,Z)$ are equivalent coordinates for $v$. In every other stage after the first, omit $I,u$, pairs, controls and groups from this rule and use $Z=v$ in reverse pivot order, including any axes inherited or deferred from earlier steps.

At every stage after the first use one chain $T=J'Z$, with $J'$ strictly lower triangular, its subdiagonal all ones and the entries farther below free. The row at a pair sum tests its partner. Each other row tests its individual position, including controls, with tests at certain positions unused. Thus $J$ is strictly triangular in the order $I$, successive pairs, singles in chain order, controls, or simply in chain order outside mixed stage 2. This gives invertibility in (5) after returning to the scheduled physical order.

Use zero rows of $G$ on unflagged positions and free rows on all $\ell$ inputs for flagged positions outside pool groups. For flagged group members apply the following rules.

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

Before choosing width, guess discrepancies $\zeta_t$ on surviving U controls, zero elsewhere on the controls. Then $q_I=X_I+v_I$ and $q_t=X_t+v_t+\zeta_t$ determine the selectors at every width. Refine the base type by recording also the effective low bit $v_t+\zeta_t$ for S. In standardized order its effective symbol is $w+\zeta_t$ since $T_x$ fixes 1.

At each trial width take products $Q_f,Q_p$ of binomial masses $q(a,i)$ on sets of $a$ flagged tests with $i$ zeros. In $Q_f$ use the free $G$ rows, separately for ungrouped pool, reserve, selected and unselected group members, or one set outside mixed stage 2. In $Q_p$ separate retained and deferred **noncontrol** chain positions. Also include a set for each U class $g$ given by group pattern, $z$ and effective low bit, at most $8\cdot16\cdot4\cdot2=1024$ classes. Prescribed origins and prescribed pool rows enter neither product. Choose the largest grid width satisfying
$$
 2^r Q_f Q_p\le1 .
$$
Zero passes. Only the two noncontrol chain sets can change across widths for fixed initial guesses. Guess the remaining surviving retained flags as in §3.2.

**Mean counts.** At each trial width take as profile $\pi$ the refined type, tested counts and number of discrepancy ones in each U class. These specify all charges used below. In particular if a U class has $i$ zeros and $j$ discrepancy ones, the pairs (test, discrepancy) $(0,0),(0,1),(1,0)$ occur $i-j,j,|g|-i$ times, determining all prescribed survival counts from the effective symbol. The alphabets are fixed, so there are polynomially many profiles.

Before imposing the width choice let $N_\pi$ count nonzero tags with legal retained guess words, including the control guesses, at this profile. Put $m_\pi=\mathbb E N_\pi$ under the free-entry trial. Require
$$
 N_\pi\le 2P_* m_\pi \tag{F}
$$
where $P_*$ counts positive means over all trial widths. Include as additional price in §2.2 the average of $N_\pi/m_\pi$ over those profiles, zero for an empty family. Zero means always give zero counts. The initial expected price is at most one, so its final value at most two gives (F).

For conditional expectations enumerate nonzero tags and retained guess words with zeros elsewhere. They fix tested sets, effective symbols and prescribed origins. Reject inconsistent fields or illegal support. Require zero tests wherever ones are guessed. Each chain or free $G$ output is fixed or fair according as no pending entry or some pending entry acts on a one in that row's input. These rows are independent at fixed tag, so use shifted binomial counts on the remaining fair outputs. The prescribed pool tests impose no further conditions here. Means and comparison sums have polynomial bit length by the polynomial number of profiles and free entries.

**Graph multiplicity.** At a positive passing width fix the entering point and retained pivot outputs. These fix $v_I$, the effective control bits, orientations and tested sets. For $D=[1,r]$ and $R$ the other indices of $Z$, take $Z_D$ as free inputs, the active pair sums or deferred individual inputs. A retained origin fixes $u_j$ since its test is prescribed. If the origin is deferred, its retained partner gives $u_j=s'_j+c_j+Y_tT_j$ for fixed $c_j$. On an inactive pair the sum therefore satisfies the same equation as a retained individual. With diagonal $\Lambda_R$ made from the retained partner and individual masks on $R$, including controls,
$$
 \begin{aligned}
 T_D&=J'_{DD}Z_D,\qquad u=b'+K_1 Z_D+K_2T_D,\\
 Z_R&=a+\Lambda_R T_R,\qquad
 T_R=(I+J'_{RR}\Lambda_R)^{-1}(J'_{RR}a+J'_{RD}Z_D).
 \end{aligned}
$$
The inverse is unit triangular. Only orientations and retained masks enter $K_1,K_2$. This gives exactly one completion per $Z_D$ before testing counts.

Use $(v_I,u,Z)$ as input basis for free $G$ rows. Choose columns outside $Z$ first, then $Z$ columns in descending order, taking the free entries of a column together. Fix $Z_r$ either way and change $Z_{1:r-1}$ to $T_{2:r}$ by the unit lower triangular $J'_{2:r,1:r-1}$. At step $i<r$ the effective column of the latter inputs into
$$
 (T_R,G_{\rm free}v)
$$
is known and uniform on a uniform trial. Indeed condition on the new entries inside $D$. The forced subdiagonal is there, so all entries in column $i$ into $R$ are fresh and free. The fixed invertible multiplier above makes the column into $T_R$ uniform and determines its contribution to $Z_R$. The column into $u$ uses only entries within $D$. Fresh direct entries into free $G$ provide independent uniform translations. The change of variables adds only a combination of fixed later columns, since each inverse column uses chain columns $i$ and later. The effective column is independent of the affine offsets and the chosen value of $Z_r$.

Apply §2.2 with parameter $h$ in the same column choices as (F). At fixed entering data use one table per positive width, $v_I$, effective control word, retained mask off $I$ and passing tested count vector. Start with its count indicator on the displayed random arguments and deterministic $T_{2:r}$, with $T_1=0$ and unused coordinates unrestricted. Double at each $i<r$ by the effective column and deterministic unit shift $i$. All deterministic shifts occur, so the final mean at each deterministic argument is at most $2^{r-1}\cdot2Q_pQ_f\le1$, allowing for the forced zero. This includes $r=1$. The load at the affine offset and zero deterministic argument counts compatible extensions for fixed $Z_r$. Only one $v_I$, effective control word and retained mask apply to an actual output. With at most $(h+1)^{1030}$ tested vectors, $2(h+1)^{8192}S(h)$ slots suffice per width and retained output. At zero width invertibility suffices.

There are at most $\ell$ column steps and at most $h$ bits each for trial and combined argument dimensions, counting at most one pivot row per pivot position and one free row per remaining position. Tables times deterministic arguments number at most $2^{\ell+k_S+o(h)}$, since masks and deterministic arguments together use at most $\ell-d$ bits, with $d+k_S$ more for $v_I$ and controls. Precompute choices for pivot flags, at most $4k$ group flags and $d+k_S$ entering bits on $I$ and controls. Other free rows need only counts and are inserted in order. Use $d=k=k_S=0$ here outside mixed stage 2. Work including at most $2^{2\ell+o(h)}$ tags with guesses per trial fits
$$
 2^{2h+2\ell+4k+d+2k_S+o(h)}\le 2^{3h+o(h)}
$$
by $2+.0732(2+4\cdot .89+.24+2\cdot .839)<3$ in mixed stage 2, and $\ell\le.195h$ elsewhere.

## 3.4. Scheduling, privacy and storage

On side 1 always include all windows, $\ell+1$ candidate positions in every band. Include all ambient count tables, even those failing (H) or the $U$ margin, all grid widths, fixed prefixes and slots. At later stages include all layout choices (counts, windows, permutations and rotations), widths, retained outputs and slots, also for the optional stage. Include all ancestor indices and slots in each scheduled key. Per active parent assign actual tags by width and retained output to slots in tag order. Only the selected window, candidate and layouts and assigned descendants have active coefficients. Dummies throughout use zero coefficients. The raw side takes the tests of §3.1 and makes its own later choices from the guessed history. Each true term has the corresponding scheduled key. No tags, guesses or activity markers are sent.

Each first slope is uniform given $y$ by (3), as its second block determines $D_0$ and the first then determines $E$. Applying the inverse transpose pivot basis change to the Walsh frequencies preserves uniform physical slopes. On side 2 the first seeds $(r,E,D_0)$ are jointly uniform since $y$ masks the translation. Use independent seeds per candidate and window, with independent uniform marginal draws for dummies. At each later key use a fresh $D_0$ shared by all raw guesses reaching that key. Given the earlier coins the real slope $BL^{-1}$ is uniform by bijectivity in $D_0$. Use $D_0$ itself on dummies. Thus all ordered graph addresses have a common joint law even across different $U$. The raw list is entirely determined by its pattern, public choices, initial raw seeds and the later independent matrices. This proves each required marginal including repetitions and stopping. Only the client uses the true discrepancies for coefficients.

For storage fix a history of public layout choices and widths, excluding candidates, slots, counts of empirical data and activity. In the first graph one physical transform per window suffices. For each width and source-window start the bijection (16) partitions $2^h$ cells by prefix. The starts are grid indices, so their number is bounded even though their interpreted offsets can vary with $q$. Each further layout partitions every slice. Indeed fix $q_I$ first, which determines all deferred pair members. Fixing remaining retained outputs determines the next selections. Each child is therefore a disjoint slice even where free axes vary with the prefix. All bases, symbol matrices and axis selections used for storage are common at their public indices. Masks and flags need no stored copies. A slice on $a$ bits uses one Walsh transform and $2^{a-\ell}$ graph reads per visit. The bounded number of layout histories gives $O(2^h)$ cells per side including raw storage. Polynomial empirical schedules and subexponential slot factors at bounded depth give side 1 at most $2^{h-\ell+o(h)}$ reads. All public generation fits $2^{3h+o(h)}$ as above.
