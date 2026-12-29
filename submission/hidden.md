# 3. The hidden split

For (8) use graphs on side 1 and raw reads on side 2. At each positive path point $e$ set $d'=\lfloor eh/2\rfloor$, $\ell=2d'$ and use primed parameters from §2.1 at $d'$. Give each §4.1 window $T$ a layout with its bits first and complemented. Section 4 supplies support on $\mathcal Q=\{q:\big||q|-d'\big|\le\tau'\}$, a target $A=\mathbf1+\zeta_T\in\mathcal Q$ and a selected window satisfying
$$
      \mathbb E\mathcal D^{(j)}(A,U)\le\widehat D+10^{-10}
             \qquad(0\le j<3).                                            \tag{H}
$$
Here $U$ is §4.4's four-symbol word on the window, available only on the raw side. Expectations use a uniform position. Band A uses four stages for $0<e\le.0741$ and H uses three for $.0741<e\le.195$. Apply §1's public checks and fallback throughout.

## 3.1. First pivot, bucket and ordering

Apply (3) in the basis $[Z'\mid R']$ with $l=h'$ tag bits, $h-\ell$ suffix sites and fresh uniform translations. At tag zero only the target contributes. A correcting pivot $q\in\mathcal Q$ has tag $v=(T_A R')^{-1}T_A(q+A)\ne0$, reference $P=q+R'v\supseteq A$ and known suffix part $X=r+Eq_0+D_0v$. Flag the zeros of $Gv$. The discrepancy from $X$ is $y$ restricted to those flags.

**Tests.** Put two consecutive sites per pivot position $i$ first in the suffix. With $(r_0,r_1,r_2,r_3)=(1,2,1,2)$ test $W_i=(R'v)_i$ on the first $r_{U_i}$ of the two. A repeat controls distinct discrepancies. For remaining second sites test $\Omega_i$ from $F'v$ in order, where $F'$ has $f_U=\sum_i(2-r_{U_i})$ rows. Otherwise set $\Omega_i=*$. Write $Z_i=(W_i,\Omega_i)$. The last $n_0=h-3\ell$ sites, the pool, test $G_o v$. This specifies $Gv$.

Record the pool flag count $w$ and counts of $(A,U,P,Z)$ with the given $U$ margin, $A\le P$, $A,q=P+W\in\mathcal Q$ and (H). Write $M(B\mid C)$ for the product of multinomials for $B$ within letters of $C$, and $q(a,j)=2^{-a}\binom aj$. Use empty factors one. Bounding the modal probability at mean $j$ puts the binomial coefficient between $2^{aH(j/a)}/(a+1)$ and $2^{aH(j/a)}$. Put
$$
 Q_o=q(n_0,w),\quad Q_U=2^{-\ell-f_U}M(Z\mid U),\quad
 M_Z=M(Z\mid A,U),\quad M_P=M(P\mid A,U,Z).
$$

**Candidates.** Construct at most $\ell+1$ stacks $(R',F',G_o)$ per $U$. Start with every slab anchor uncovered. Ignore (H) in public generation. For each stack use §2.2 with parameter $h$ and independent fair column trials. For every slab anchor include all compatible $(A,U,Z)$ counts and $w$. Double each count indicator on all $l$ columns. Its density is $2^{-\ell-f_U}M_Z Q_o$. At zero this bounds the number of realizing tags by $S(h)\max(1,2^{l-\ell-f_U}M_ZQ_o)$.

For the $N_{\rm prof}$ profiles $p$ of $(U,Z)$ counts and $w$ let $n_p$ count their nonzero tags. Add the price
$$
 8\mathbf1_{\operatorname{rank}R'<l}
 +8\operatorname{avg}_{A\text{ uncovered}}\#\{x\ne0:x^\top T_A^0R'=0\}
 +\sum_p\frac{n_p}{4N_{\rm prof}2^lQ_UQ_o}.
$$
By §2.1 its initial mean is at most $8(2^{l-\ell}+2^{h'_0-l})+1/4<1$ eventually. For conditional means use the rank formulas there. Each nonzero tag has uniform output when a pending column participates and fixed output otherwise. Final price at most two gives full column rank, $n_p\le8N_{\rm prof}2^l Q_UQ_o$ and full row rank of $T_A^0R'$ for at least three quarters of uncovered anchors. Remove successes and repeat until covered, within $\ell+1$ rounds since there are at most $2^\ell$ anchors. Complete $T_A$ on successes and choose a complement $Z'$ per $R'$ by §2.1. With $4^\ell$ patterns, $2^{\ell+o(h)}$ tables per stack and at most $h-\ell$ bits per argument or trial, work fits $2^{2h+2\ell+o(h)}$ including ranks and profile sums.

**One basis.** For each pattern, candidate, successful anchor and table take the set of correcting pivots realizing it with their true tags. Each counted tag fixes $Z$ and leaves at most $M_P$ references with one pivot each. Thus the size is at most
$$
 B=S(h)M_P\max(1,2^{l-\ell-f_U}M_ZQ_o).                                   \tag{17}
$$
Use $D_{\max}=.1881$ in A and $.5$ in H. Set
$$
 d=\min\left(\lfloor D_{\max}\ell\rfloor,
 L_0\left\lfloor\max(0,\ell-\lceil\log B\rceil)/L_0\right\rfloor\right),
 \qquad L_0=\lceil d'/2^{40}\rceil.
$$
The number of widths is bounded and at positive width $2^d B\le2^\ell$. Apply (2) with parameter $2\ell$ to all $2^{3\ell+o(h)}$ sets in $2^{5\ell+o(h)}$ work including enumeration. In the common basis take the first $d$ coordinates as inherited bits $g$ and the rest as prefix $b_0$. Each prefix leaves at most $S(2\ell)$ pivots per set.

Use the first successful candidate on the selected window and assign true corrections to these slots in pivot order per table and prefix. On every window the raw side loops over its pattern's candidates, tables, nonzero tags, pivots and slots. Compute the reference, tests and bucket, checking the slab of $q$, the $(U,P,Z)$ counts and $w$. For anchor tests use only table counts. All true terms are included. Before filtering there are at most $2^{\ell+l+o(h)}$ trials. For fixed table and tag, $q\mapsto P$ is bijective before filtering, leaving at most $M(P\mid U,Z)\le2^{\ell H(P\mid U,Z)}$ guesses.

**Ordering rule.** On a list of $n$ sites rotate to a start $\lfloor in/Q_0\rfloor$, $0\le i<Q_0$, making every prefix's flag count at most its proportional count plus $h/Q_0+1$. Subtract the mean from the indicators, start after a maximum prefix sum and round down to this grid. The rounding exchanges at most $h/Q_0+1$ entries of each prefix. Use the empty choice at zero length.

**Sizes and layout.** Put $D=d/\ell$. In A set
$$
 \kappa=\min\left(\tfrac{4273}{727}D,\ .4273+\tfrac{752}{577}(D-.0727)\right),\quad
 \kappa_C=\min(\kappa,.9273-D-\kappa),\quad
 k=\lfloor\kappa\ell\rfloor,\quad k_C=\lfloor\kappa_C\ell\rfloor.             \tag{4}
$$
In H set all four quantities zero. Of the $k$ quartets the first $k_C$ are controlled and the rest ordinary. In A both minima change branch at $.0727$, where $\kappa=\kappa_C=.4273$. At $.1881$ they are $.5777,.1615$ respectively. Hence $0\le k_C\le k\le.5777\ell$ and $k_C\le.4273\ell$. For $m=\ell-d-k$, rounding down both counts gives $m\ge.2342\ell$ and $m-k_C\ge.0727\ell$. In H, $m\ge.5\ell$. The pool has $n_0\ge4k+\ell$ since $4(1+.5777).0741<1$ and $4\cdot.195<1$.

For $s=1,2$ list the $s$th sites at $q_i=0$ then those at $q_i=1$, each in index order. Apply the ordering rule to the first $d'$ sites on each list. Concatenate the two rotated halves. Take the first $m$ positions as source, the first $k_C$ of these as controls, and the remaining $d+k$ positions after the source as spares. The other halves form the reserve. For fixed sizes and rotation indices $a$ this permutation into source, spare, reserve, pool gives a bijection
$$
              (q,s)\longmapsto (b_0,g,\Pi_{q,d,a}s).                     \tag{16}
$$
It works even off the slab. Recover $q$ from the prefix and inherited bits at the address being read and undo the permutation. On the raw history permute $X$ and flags identically. The inherited word is certain.

## 3.2. Later projections

Enter with $X+Y$, the raw history knowing $X$ and flags supporting $Y$. For $\ell$ pivot axes $P$ and the remaining axes $R$, put
$$
 L=I+\operatorname{diag}(Y_P)J,\qquad B=D_0+\operatorname{diag}(Y_R)G
$$
using §3.3's tests and translations. Since $J$ is strictly lower triangular, apply (1) with slope $BL^{-1}$. Pivot increment $Lv$ gives
$$
 X+Y+\binom L B v=X+\binom v{D_0v}+Y\mathbf1_{\{\binom JGv=0\}}.             \tag{5}
$$
Subtract all nonzero tags. Carry the displayed known part and keep only flags tested zero. Guess discrepancies on retained outputs, allowing both values on surviving flags and only zero elsewhere. Fix these outputs, carry the rest with updated flags and guess all child slots. Each true term has one correct guess sequence. Use sign $(-1)^{b-1}$ at graph $b$. After the last graph enumerate all completions of remaining flags on side 2 with sign $(-1)^b$ on the correct one. All unused coefficients vanish. This proves the identity by substitution once the slots suffice.

In A at stages $b=2,3$ defer $r_b$ outputs, a multiple of $\lceil h/Q_0\rceil$ up to $a_b\ell$ chosen in §3.3. Set
$$
         a_2=.0727,\quad a_3=.1407,\quad \beta_2=.1772,\quad\beta_3=.0754 .
$$
Elsewhere defer zero. With $z$ remaining flags after stage 3, the terminal cost including stage 4 in A is at most
$$
         2^{p\ell+\tau z+o(h)},\quad c=\log(3/2),\qquad\tau=1-p(1-c),        \tag{6}
$$
where $p=1$ in A by §3.6 and $p=0$ in H by direct enumeration.

**Stage 2.** Pivot on inherited axes $I$ with $X_I=g$, the source and original member zero of each quartet. Use binary integers with xor and parity dot products. For each size choice take one matrix $M$ on the $d$ inherited bits, with two rows in block $M_i$ for a controlled quartet and three for an ordinary one. The symbol at word $q$ is $M_i q_I$, appending $q_t$ as low bit in the controlled case, with $t$ the corresponding control in source order. Write $x_i$ for this symbol on $X$ and $z_i=M_iv_I$. Select the member indexed from zero by applying
$$
                         s_E=(0,1,2,1,3,0,2,3)
$$
to the **output** symbol. Call $s_E(x_i)$ the origin. Use status K or U for a certain or flagged control respectively and O for an ordinary quartet. A pattern gives status, $x_i$ and entering member flags. A type counts patterns jointly with $z_i$.

For each assignment of patterns and each type let $\mathcal T$ be all compatible displacement words $(z_i)$ of length $m_c=3k-k_C$. For uniform $v_I$ require
$$
         \Pr(Mv_I\in\mathcal T)\le S(h)\max(2^{-d},|\mathcal T|2^{-m_c}).     \tag{K}
$$
Use §2.2 with parameter $h$ on all $2^{7k+k_C+o(h)}$ indicators, doubling on the $d$ columns, evaluating at zero and dividing by $2^d$. This covers $x_i$ depending on $M$. Only the first $k_C$ statuses vary. Trials and arguments each use $m_c$ bits, so work fits $2^{13k-k_C+o(h)}$ with $13\cdot.5777\cdot.0741<1$.

**Filling.** Put $\beta=w/n_0$ for the pool flag density. Permute the pool into quartets then singletons. In each class (status, $x_i$), known before filling, require every member flag word count within $h/Q_0$ of its prediction under independent flags of density $\beta$. Include the two singleton counts.

For a uniform permutation each mean differs from prediction by at most six, coupling to replacement sampling until a repeat, probability at most $6/n_0$ per quartet. Reveal images successively. Exchanging two possible next images in completions changes any count by at most two. Its centered conditional mean increments thus lie in $[-2,2]$ with conditional exponential moments bounded by $\cosh(2t)\le\exp(2t^2)$ by convexity and the series. Multiplying and optimizing Markov gives two-sided tail $2\exp(-u^2/(8h))$. At $u=h/(2Q_0)$ sum over the $24\cdot16+2$ counts. Failure is eventually below $\exp(-h/(64Q_0^2))$.

Cover all $\le2^{n_0+3k+k_C}\le2^{2h}$ flag and class inputs by $256Q_0^2$ permutations. Choose each image to minimize the conditional expected number still missed. Each permutation reduces the uncovered count by a factor at most $\exp(-h/(64Q_0^2))$, leaving fewer than one at the end. For a fixed input enumerate the equiprobable remaining flag words of the prescribed weight, with denominators dividing the remaining factorial. Work fits $2^{2n_0+4k+o(h)}\le2^{3h+o(h)}$. Check coverage publicly and take the first passing permutation per history.

**Slices.** Stage 2 retains $I'$, the source except the last $r_2$ noncontrols, and the $k$ selections. At fixed $I'$ and retained control word permute each selection into a designated slot, leaving its companions in original order. This is bijective on the whole slice since all selector inputs remain in known positions. Invert using their final values before inverting (16).

Stage 3 takes the $r_2$ deferred sites, $d+k$ spares and the first $m-r_2$ singletons after the ordering rule by surviving flags. These total $\ell$. Retain all except the last $r_3$ singletons, possible since $m-r_2\ge.1615\ell>.1407\ell$ in A. Stage 4 takes the first $\ell$ remaining axes, available since $h-3\ell\ge\ell$. Preserve the current order on complements. Each stage after the first fixes $\ell-r_b$ outputs.

## 3.3. Tests, widths and loads

At stage 2 write $v=(v_I,Z,u_1,\ldots,u_k)$ with source inputs $Z$ in reverse order and $u_i$ the physical quartet pivot inputs. Test $I$ by zero. At stages 3 and 4 put $v=Z$ in reverse pivot order, $m=\ell$, with no inherited or quartet inputs. Test chain positions by $T=J'Z$ where $J'$ is strictly lower triangular with subdiagonal ones and free entries farther below.

**Member tests.** Suppress $i$ in $x_i,z_i$. Standardize member order to $\pi_x(0),\ldots,\pi_x(3)$ and use $w=T_x^{-1}(z,v_t)$ for K,U and $w=T_x^{-1}z$ for O. The linear maps $T_x$ fix the low unit vector $1$. These triples $(T_x(2),T_x(4),\pi_x)$ in order of $x$ give invertibility and $s_E(x+T_xa)=\pi_x(s_E(a))$ by checking eight inputs.
~~~
(2,4,0123) (5,3,1032) (2,5,2103) (4,3,1230)
(5,2,3012) (3,4,0321) (3,5,2301) (4,2,3210)
~~~
Use these tests in standardized order with $u_0=0$.
$$
 \begin{array}{c|cccc}
 K&T_t&1\cdot w&3\cdot w&7\cdot w\\
 U&7\cdot w+T_t&1\cdot w&2\cdot w&4\cdot w\\
 O&u_{i-1}&1\cdot w&3\cdot w&4\cdot w
 \end{array}
$$
Write them in original order as $H_{ia}v_{<i}$ with $v_{<i}=(v_I,Z,u_1,\ldots,u_{i-1})$. Use $H_{i0}$ on the pivot, making $J$ strictly lower triangular. After constructing the chain set $R_{i0}=0$ and draw independent uniform rows $R_{ia}$ on **all** preceding coordinates for $a\ne0$. Give nonpivots translation $u_i+R_{ia}v_{<i}$, so every member output is
$$
         X_{ia}+u_i+R_{ia}v_{<i}+Y_{ia}\mathbf1_{\{H_{ia}v_{<i}=0\}}.       \tag{B}
$$
On remainder sites outside quartets use zero tests off flags and free rows $G_f$ on the full tag for flags. Construct $G_f$ after (B), then draw the remaining translation rows independently uniformly on the full tag.

**Widths.** First guess discrepancies $\zeta_t$ on surviving U controls, zero on the others. These specify selections via $I'=X_I+v_I$ and $X_t+v_t+\zeta_t$. Refine the type to count each controlled group's effective low bit $v_t+\zeta_t$ jointly. Its standardized effective symbol is $w+\zeta_t$ since $T_x$ fixes $1$.

For trial width $r$ form products of masses $q(a,i)$ for $i$ zeros on sets of $a$ tests.

* In $Q_p$ use flagged noncontrol chain positions separated by retention. For K with flagged standardized origin use $T_t$ once, separating selected and unselected origins. For U use $T_t$ in its class of pattern, $z$ and effective low bit.
* In $Q_f$ use free rows, separating spares, reserve and singletons at stage 2 and using one set elsewhere. O tests enter neither product.

Take the largest width passing $2^rQ_pQ_f\le1$. Zero passes. Only the two noncontrol sets change with width. Guess remaining retained discrepancies. Record in $\pi$ the refined type, $Q_p$ counts, discrepancy-one counts per U class and numbers of surviving selected and other O flags separately. In a U class of size $a$ with $i$ zeros and $j$ guessed ones the outcomes (test, guess) $(0,0),(0,1),(1,0)$ have counts $i-j,j,a-i$. With effective symbols these determine member survival counts. For K only the origin depends on $T_t$. Add free counts $\nu$ for the full profile.

**Two searches.** Use §2.2 with parameter $h$ and independent fair free entries per trial, first for the chain and then for $G_f$, with the load constraints below. At each trial width count pairs of a **full nonzero tag** and a legal retained guess word before choosing the width. Include guesses on controls and selected members. Use $N_\pi$ for the chain count and $N_{\pi,\nu}$ for the free-row count. Even the first count includes all $u_i$ since a preceding input can change O guess legality. Translations in (B) change known values, leaving flags, selections and guess legality unchanged.

In search $j$ add as price the average of count divided by trial mean over the $P_j$ positive-mean profile and trial-width pairs, zero for an empty family. Its initial mean is at most one and final price at most two. Zero means force zero counts. Write $m_\pi$ for the first trial mean. Given the chain and (B) draws the second mean is $N_\pi Q_f(\nu)$ since each included tag is nonzero and independent trial rows give independent fair bits on it. Thus
$$
                  N_{\pi,\nu}\le4P_1P_2 m_\pi Q_f(\nu).                   \tag{F}
$$
For conditional means enumerate tags and guess words. These fix all O tests, selections and chain classes. A guessed one requires a zero test. A controlled member test uses only its own control's chain bit at fixed tag, so legality checks fix individual bits or reject conflicts. A trial row is fair if a pending entry acts on a one, fixed otherwise, independently across rows. Use the probabilities of pinned bits and shifted binomials on remaining disjoint sets. Polynomially many dyadic means of polynomial bit length suffice, so price denominators also have polynomial bit length.

**Load calculation.** Start a §2.2 table $f(s,x)$ with $t$ deterministic bits $s$ and random argument $x$. Double by columns $(D_i,C_i)$ in descending order $t,\ldots,1$ with $D$ unit lower triangular and $C_i$ uniform in the trial given the past and $D_i$. Then simultaneously at all offsets $x_0$
$$
 \sum_{a\in\mathbb F_2^t}f(Da,x_0+Ca)
       \le S(h)\max(1,\sum_s\mathbb E_x f(s,x)).
$$
Indeed each earlier shift leaves the current load invariant by pairing subsets. Add a combination of them to make $D_i$ the $i$th unit vector. This leaves the trial load unchanged and preserves uniformity given $D_i$, so §2.2 applies with the same price. All deterministic arguments occur once at completion, giving the stated mean.

Fix an entering point, positive trial width $r$ and retained word. These fix $v_I$ via $I'$ and effective control bits by subtracting $X_t$, hence all selections. Locally let $D=[1,r]$ index deferred chain positions and $R$ the rest. For $\Lambda=\operatorname{diag}(Y_R)$ and $b$ the retained chain output plus $X_R+Y_R$, (5) gives
$$
 T_D=J'_{DD}Z_D,\quad Z_R=b+\Lambda T_R,\quad
 T_R=A(J'_{RR}b+J'_{RD}Z_D),\quad A=(I+J'_{RR}\Lambda)^{-1}.
$$
The inverse exists by triangularity.

**Chain search.** Include every $r,v_I$, effective control word, $\Lambda$ and chain count vector, even failing widths. Fix $Z_r$ either way. Use the count indicator with $T_1=0$, deterministic argument $T_{2:r}$ and random argument $T_R$. Choose chain columns in descending order. At $i<r$ use shifts $(J'_{2:r,i},A J'_{R,i})$. The subdiagonal lies inside $D$, giving the required triangular first part, and $A$ is fixed before the fresh second part. Offsets cover every $b$ and $Z_r$. The sum of means is at most $2^{r-1}\cdot2Q_p$ by conditioning fair chain bits on $T_1=0$. Summing both choices of $Z_r$, the set $\mathcal B$ of $Z_D$ satisfying chain counts alone has size at most $2S(h)\max(1,2^rQ_p)$.

**Free search.** After (B), selected member $a_i$ with retained value $o_i$ determines
$$
 u_i=o_i+X_{ia_i}+Y_{ia_i}+(R_{ia_i}+Y_{ia_i}H_{ia_i})v_{<i}.
$$
Inductively this is affine in $Z_D$, even when the selected test uses $u_{i-1}$. The linear part uses selected masks and preceding linear parts. All $o_i$ enter only the constant. Include every passing count pair with the preceding labels, $b$ and all selected masks. Use the table
$$
                  f(s,x)=\mathbf1_{\mathcal B}(s)\mathbf1_\nu(x)
$$
on deterministic argument $Z_D$ and free test outputs. Choose $G_f$ columns on $u,v_I$ first, then on $Z$ in descending order. At $i\le r$ the deterministic shift is the $i$th unit vector and the effective free column is the fresh direct column on $Z_i$ plus fixed combinations of columns on $u,Z_R$. Offsets cover the affine constants. The sum of means is $|\mathcal B|Q_f\le2S(h)$ by passing. Thus at most $2S(h)^2$ tags remain per count pair. At width zero the equations give uniqueness directly.

Labels apart from counts are fixed for the entering point and retained word. Refined types use at most $2\cdot1024$ controlled cells and $1024$ O cells. With two counts per U class and fewer than twenty other counts, $(h+1)^{50000}S(h)^4$ slots suffice per width and retained word.

**Work.** At fixed history labels plus deterministic arguments use at most $d+k_C+2(m-r)+k+r\le2\ell$ bits besides counts, covering $v_I$, effective controls, retained chain mask and constant, selected masks and $Z_D$. Joint arguments fit in $h$ bits since free rows plus $r$ are at most the current dimension. Polynomial count factors fit §2.2's pair bound eventually. Enumerate at most $2^{2\ell}$ tag and guess words per trial. With at most $2^h$ trials and $2^h$ random arguments per step, work fits $2^{2h+2\ell+o(h)}$ per history, including solving once per deterministic argument. Stage 2 has at most $2^{2\ell+o(h)}$ initial guesses including slots. Later prepare searches per pivot flag word and remainder flag count in flagged order. All searches including those after (B) fit $2^{2h+4\ell+o(h)}\le2^{3h+o(h)}$. Check these sufficient bounds publicly including for draw-dependent steps. Allow zero inherited length, empty words and empty products.

## 3.4. Scheduling, privacy and storage

Side 1 takes every window and all $\ell+1$ candidate indices including dummies. Include all ambient tables even failing (H) or the pattern margin, all widths, prefixes and slots. At later keys take all layouts, widths, retained words and slots with all ancestor indices. Layouts specify sizes, rotations and pool permutation indices. Use one first graph per window and candidate, then one graph per entering key. Assign true tags in order to slots at their actual width and retained word. Each active entering key has one true term by induction. Side 2 follows §3.1's filters and guessed histories. Only coefficients indicate activity.

In (3) the first slope is uniform given $y$ by the bijection on $E,D_0$, also after the inverse transpose on pivot frequencies. The raw triple $(r,E,D_0)$ is jointly uniform since $y$ masks the translation. Use independent seeds per window and candidate. At each later key fix its possible true entering history before fresh draws. Let $L_{<i}$ be the preceding principal block of $L$, invertible by triangularity. The increment at quartet pivot $i$ is $u_i+Y_{i0}H_{i0}v_{<i}$. Thus in $BL^{-1}$ each nonpivot member has a unit at its own pivot, zeros at later pivots and preceding row
$$
             (R_{ia}+Y_{ia}H_{ia}+Y_{i0}H_{i0})L_{<i}^{-1}.
$$
These preceding rows are independent uniform by rowwise bijections since all pivot and quartet tests are fixed before the draws. Conditional on those draws and the subsequent tests, all remaining slopes are independent uniform on the full pivot by fresh translations.

Use these same laws on dummies with shape determined by the scheduled axes alone. Induction on keys gives a graph law independent of target and pattern. Share fresh raw seeds per key across all guesses, which may compute different tests. The raw list depends only on its pattern, public parameters and own uniform seeds. Both assertions include lengths, repetitions and order.

Use one physical first transform per window and the raw array for inverse lookups. At fixed layout and widths (16) partitions the array by prefix. Each later reindexing partitions its parent after a bijection. From dimension $s$ the $2^{\ell-r_b}$ children have total size $2^s$ and graph reads totaling $2^{s-\ell}$ per visit when there is a next graph. Widths and layouts have bounded cardinality, including both counts in (4) since $d$ takes boundedly many values. Empirical schedules and slots at depth at most four cost $2^{o(h)}$ in reads, sharing dictionaries. Thus storage is $O(2^h)$ cells per split and side, with $2^{h-\ell+o(h)}$ graph reads. The remaining sections of §3 bound raw reads.
