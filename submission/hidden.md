# Section 3 continued. Proof of the hidden split in (8)

Use the definitions, public fallback and load lemma of proof.md. We first construct the fixed bases used in the root screening of §4. We then describe a split at a positive grid point of (8) for any scheduled root class and tag. No private data are needed to prepare the dictionaries or public parameters.

## 3.1. Supported arrays and the hidden pivot

Write $h$ for the root hidden length. In this file $e$ denotes the hidden grid point $w$ of §3, not the root start. Put $d'=\lfloor eh/2\rfloor$, $\ell=2d'$, for $0<e\le0.195$. The hidden input has exactly $h$ bits of address. The selected half $J$ forms the first $d$ of these bits by §4. Within that half take the selected cyclic window $T$ of length $\ell$ as local pivot, complementing its bits. The other $h-\ell$ positions in order form the fresh suffix. The local target pivot is $a=\mathbf 1+\zeta_T$ and the public local displacement pattern is $U=\delta_T$ where $\delta=Ru$ at the root.

Before root screening, for every required length apply §2.1 with parameter $d'$ and no root terms. Use primed $h',D',\tau',R',Z'$ in that construction. A fraction $1-o(1)$ of the $\ell$-cube survives. At use time the slice vanishes on any failed local pivot, even after bucket or suffix linear combinations, by §4. For an active target the local anchor $a$ survives this test. The pointwise identity of §2.3 therefore applies. The target also satisfies
$$
 y_1(2\Pr[A=U]-1)+b_0+(b_1-b_0)\Pr[U=1]\ \ge\ V_*-10^{-10}, \tag{H}
$$
using the constants and $V_*$ of §§7.1 and 3. Probabilities in (H) use a uniformly sampled position in $T$, with $A$ the bit of $a$ there and $U$ used also for the corresponding public bit. Indeed $A=U$ exactly at the one positions of $(K'+\delta)_T$ in §4. The maximizing half and window give (H). The support condition on other array entries only concerns the slab and rank tests. They need not satisfy (H).

**Classes.** For a reference pivot $P\in\mathcal G_a$ use the eight counts $n_{iap}$ of the empirical triple $(U,A,P)$ on these $\ell$ positions. Here $i,a,p$ as subscripts are bits. Require $P\ge A$ coordinatewise. Schedule all nonnegative count tables with this restriction, total $\ell$, the public margin on $U$, the weight restriction of the local slab on $A$ and (H). There are polynomially many tables. These public conditions may include tables with no real correction. True nonzero-tag terms are assigned to their unique table.

With $n_{ia}=\sum_p n_{iap}$ use
$$
 N_t=\prod_{i=0}^1\binom{n_{i0}}{n_{i01}},\quad
 L_0'=\lceil d'/2^{40}\rceil,\quad
 k_t=L_0'\left\lfloor\frac{\max(0,D'-\lceil\log N_t\rceil)}{L_0'}\right\rfloor .
$$
This uses bit lengths. At fixed successful anchor and pattern, the subset of $\mathcal G_a$ with table $t$ has size at most $N_t$ by choosing which zero positions turn into ones. It has size at most $2^{D'}$ in every case. This proves (2) also when $k_t=0$. We choose the quotient basis in §2.2 once over **all** successful anchors, all binary $U$ of length $\ell$ and all tables, including those later removed by the public score test. For this preparation ignore (H) and the root-dependent margin except for consistency with the tested $U$. There are at most $2^{2\ell}(\ell+1)^8$ constraints, as allowed with $b=\ell$. Direct enumeration of trial columns, constraints and quotient arguments or pivot words costs at most $2^{4\ell+o(h)}$ bit operations. We now have at most $S(\ell)$ relevant choices of bucket position at every local slice as in (4). The ordered coordinates are common to all classes with the same $k_t$, and there are only a constant number of widths.

Use the elementary binomial bounds
$$
 2^{nH(i/n)}/(n+1)\le\binom ni\le 2^{nH(i/n)}
$$
for $n>0$ by bounding the modal mass of the binomial law of mean $i$. Use $\binom00=1$ and zero entropy contribution at empty groups. Write $H(P\mid U)$ and $H(P\mid A,U)$ for averages of binary entropies conditional on the indicated bits of the empirical table. Then
$$
 \log N_t\le \ell H(P\mid A,U),\qquad
 k_t/d'\ge1-2H(P\mid A,U)-2^{-40}-o(1).
$$
For a fixed nonzero first tag, (4) maps guesses of the whole local pivot bijectively to the reference word. On the raw list require the public $(U,P)$ counts of the table. This gives at most $2^{\ell H(P\mid U)}$ passing guesses by the two binomial bounds. Use only this public test on guesses, with no check involving the true anchor.

## 3.2. Tags of a given profile

Use three mandatory projections and an optional fourth. In this local lemma let $l$ be tag length ($h'$ at stage 1 and $\ell$ later), and $u$ the number of uncertain fresh coordinates outside the current pivot. At stage 1 take $u=h-\ell$. Uncertainty sets need only contain the possible discrepancy positions. Let $G$ be a binary $u$ by $l$ matrix acting on a nonzero tag $v$. At stages 2,3,4 use **reverse storage order** for the algebra of pivot bits, so the trailing $d_*$ bits to be deferred in storage come first in this order. Use a strictly lower triangular $l$ by $l$ matrix $J$ in algebra order with unit subdiagonal. Its remaining entries below the diagonal are free. Thus $Jv$ under an unrestricted uniform $v$ is uniform except for its first coordinate forced zero. Use the corresponding permutations back to storage order in the actual maps.

Let $\mathcal A$ be the uncertainty set on the pivot, and consider grid widths $d_*$ that are multiples of $\lceil h/Q_0\rceil$ up through $\lfloor g_j\ell\rfloor$ at stage $j$, with
$$
 (g_1,g_2,g_3,g_4)=(1/4,1/4,1/2,0).
$$
For each proposed width set $\mathcal B=\mathcal A\cap[1,d_*]$ in algebra order. Use the counts of zero coordinates
$$
 w=\#\{Gv=0\},\qquad r=\#\{(Jv)_{\mathcal A\setminus\mathcal B}=0\},\qquad
 t=\#\{(Jv)_{\mathcal B}=0\}.
$$
The first stage has no pivot test, uses no $J$, and takes $\mathcal A=\mathcal B=\varnothing$, $r=t=0$. Set
$$
 q(a,i)=2^{-a}\binom ai,\qquad
 Q=q(u,w)q(|\mathcal A|-|\mathcal B|,r)q(|\mathcal B|,t).
$$
Use the largest grid width satisfying $2^{d_*}Q\le1$, recomputing the profile at each trial width. Width zero always passes.

For each pattern $\mathcal A$ and size $u$ we construct one deterministic choice, simultaneously for all these widths, with the following properties.

1. At each width and count triple there are at most $4(h+1)^4 2^l Q$ nonzero tags with that triple.
2. At the first stage fix the first $l-d_*$ tag bits. At a later stage fix the retained pivot outputs of $v+\Lambda Jv$ with any diagonal binary $\Lambda$. In either case at most $2(h+1)^3 S(h)$ nonzero tags having selected this width are possible. This is uniform over offsets, patterns and masks.

**Counting all tags.** In the column choices below try all free bits of the current column, pricing future free bits as independent fair bits. Include as the additional price in §2.2 the conditional mean of
$$
 \frac1{2(h+1)^4}\sum_{d_*,w,r,t}\frac{N_{d_*wrt}}{2^l Q},
$$
where $N$ counts nonzero tags of that profile at that trial width, before any choice of width. Use the full feasible ranges with nonempty binomial classes. For fixed $J$ a nonzero tag has uniform $Gv$ under random $G$. The unrestricted-tag law of $Jv$ costs at most a factor two relative to uniform bits. Enlarging the sum over tags only after averaging $Gv$ gives $\mathbb E N\le 2\cdot2^l Q$. This also holds without $J$ at stage 1. The initial price is therefore at most one. Conditional means are exact. For a given tag, each output coordinate is fixed or fair according to whether any pending free bit is used. These bits are independent between rows and between the two matrices. The three count probabilities are shifted binomial probabilities and multiply. The final price at most two gives property 1.

**Extensions at the first stage.** Choose columns of $G$ from last to first. For each positive width and each passing $w$ start a load at the indicator of the strings of length $u$ with $w$ zeros. Double on the last $d_*$ columns and then freeze, with trivial deterministic coordinates. Final mean is $2^{d_*}q(u,w)\le1$. At the fixed prefix contribution the load counts exactly those extensions. Use §2.2 with $b=h$ and sum over $w$.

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

**Work for both properties.** At a later stage there are polynomially many width and count choices. Per choice there are $2^{\ell-d}$ masks, $2^{d-1}$ deterministic arguments and $2^{u+\ell-d}$ random-space arguments. The dimension and count limits of §2.2 hold with $b=h$ since $u+\ell\le h$. There are at most $2^{u+\ell}$ trial columns per step and $2^\ell$ patterns $\mathcal A$, with polynomially many sizes. The resulting table work, including the tag loops for the count price, is at most $2^{2h+2\ell+o(h)}$ by multiplying these bounds. At stage 1 the same upper bound covers the $2^u$ trials and $2^u+2^{h'}$ words per trial up to polynomial factors. The price sum has polynomially many rational terms with polynomial-bit denominators after integer tag counts or dyadic conditional sums. All tables needed for a split can be built by the client without the database.

## 3.3. Projections, raw enumeration and privacy

**First projection.** Put the chosen window first in a scheduled copy of the hidden array, with the fixed complementation from §3.1. Use (3) on the local pivot with a fresh uniform $D_0$ and the stage-1 matrix with $u=h-\ell$. The projection is on side 1. For each true nonzero tag $u_1$ use its table $t$ from §3.1 and formula (4) locally with slice label $b_0$, bucket $g$ and coordinate $\gamma$ of length $h'$. Use local names $X_1,S_1$ for the known shift and zero set. The incoming suffix is $X_1+y\mathbf1_{S_1}$. Group by table, slice label, width $d_1$ chosen by §3.2, and the first $h'-d_1$ bits of $\gamma$. Because $\gamma+u_1=M_t(b_0,g)+c$, the reference word is determined by $g$ at fixed anchor, table and slice label. At most $S(\ell)$ choices qualify by (2). For each such $g$ the retained prefix of $\gamma$ fixes the corresponding prefix of $u_1$. Property 2 gives a slot bound of $S(\ell)2(h+1)^3S(h)$ per group. Assign in lexicographic order with inactive slots as needed. The initial inherited bucket consists of $g$ and the last $d_1$ bits of $\gamma$. Both are known to the raw enumeration on a guess. These coordinates remain variable in the data slices.

**Further projections.** At each later step the current unfixed domain consists of the inherited bucket of length $d$ followed by $N$ fresh coordinates. Its point has the form $X+Y$, the known word and a discrepancy confined to specified uncertainty sets. Initially use zero discrepancy on the inherited bits, and the fields just described on the fresh positions.

The next pivot contains the inherited bucket and $m=\ell-d$ fresh positions. Among the cyclic windows of that length in the fresh suffix starting at $\lfloor iN/Q_0\rfloor$, $0\le i<Q_0$, minimize the count $a$ of uncertain positions. If $s$ fresh positions are uncertain then $a\le ms/N+h/Q_0$ by averaging, since each position occurs at most $\lceil Q_0m/N\rceil$ times. Order the selected window so every trailing segment of length $D\le m$ has at least $aD/m-h/Q_0-1$ uncertain positions. To do so, subtract the mean from its indicator, rotate past a minimum prefix sum, then reverse. This gives the suffix property without loss. Round the rotation start down to the analogous $Q_0$ grid, which changes a count by at most $m/Q_0+1$. Use the empty order if $m=0$. Leave the other fresh positions in their complementary cyclic order. These choices range over fixed finite families.

Let $P$ denote this pivot and $R$ the remaining fresh positions locally. The set $\mathcal A$ is the uncertain part of $P$. Extend the §3.2 matrix $G$ with $u=s-a$ rows to $R$ by putting those rows in the uncertain positions in order and zeros elsewhere. Use $J,G$ with columns and pivot coordinates changed back to storage order after the reverse convention. For every scheduled prefix draw a fresh independent uniform matrix $D$ of size $|R|$ by $\ell$. All visits to that prefix reuse this same $D$. On a real prefix use
$$
 L=I+\operatorname{diag}(Y_P)J,\quad B=D+\operatorname{diag}(Y_R)G,\quad A_{\rm graph}=BL^{-1}.
$$
On a dummy use $A_{\rm graph}=D$. On side 1 take the graph list (1) at $X+Y$ on the current slice, with sign $(-1)^{j-1}$ for a true projection at stage $j$ and zero coefficients on dummies. The matrix $L$ is unit triangular in algebra order. Before the sign, the projection sums points indexed by pivot increments $Lv$, namely
$$
 X+Y+\binom{L}{B}v
  =X+\binom{v}{Dv}+Y\mathbf1_{\{\binom{J}{G}v=0\}}. \tag{5}
$$
The mask tests individual positions. Tag zero cancels the incoming term. For each other tag take its width from §3.2 and fix just the retained prefix of the resulting pivot in storage order, passing the rest to the next bucket. Deferred bits all lie in the fresh window. Indeed $k_t\le D'\le\ell/2$, $g_1+g_2=1/2$ and consecutive later caps sum to at most one. In particular $d_*\le m$. The prior inherited positions are now all fixed. For each width and retained prefix take $2(h+1)^3 S(h)$ slots per parent in lexicographic tag order, enough by property 2 at the real mask $Y_P$ and offset $X_P+Y_P$.

Schedule every table, width from its public grid, permutation, fixed-prefix value and slot at all depths, including the optional projection. Include all ancestor slots and prior choices in each prefix. Only actual branches and their selected orders are active, with other slots and all their descendants inactive. For the selected physical orientation the first projection of only the chosen window is active at that path point. For other orientations or windows run the entire local schedule with zero coefficients. The positions of fixed coordinates are determined by the width and permutation histories. A deferred position acquires its final value only when subsequently fixed or completed.

**Raw lists.** Side 2 uses the raw array on $h$ bits. Guess every scheduled first class, $(b_0,g,\gamma)$ and nonzero first tag $u_1$. Require the public $(U,P)$ count test of §3.1 on the word from (4). This includes the true guess. Compute $X_1,S_1$ by (3)–(4) with the guessed inputs and use the resulting width, prefix and inherited bits. Guess all slot indices. At later stages use the order and matrix choices computed from the guessed history. Loop over nonzero $v$, computing its width and profile and using $Z(v)=\{i:(Jv)_i=0\}$. In the pivot enumerate
$$
 q_P=X_P+v+\xi,\qquad\operatorname{supp}\xi\subseteq(\mathcal A\setminus\mathcal B)\cap Z(v).
$$
Retain the prefix of this word. Its trailing bits are the known part of the new inherited bucket with uncertain positions $\mathcal B\cap Z(v)$. The fresh remainder has known part $X_R+Dv$ and $w$ uncertain positions, precisely the previously uncertain positions of $R$ where $Gv$ vanishes. The discrepancies on both parts are the corresponding restrictions of $Y$ on a true branch. Again guess all child slots. By (5) each necessary continuation has a unique corresponding sequence of true guesses, even when a discrepancy value at an uncertain position is zero.

After stage 3 let $z$ count all residual uncertain positions. Stop when $2^z\le2^\ell(3/2)^z$. Otherwise apply the fourth projection with width zero, then stop. To finish after stage $j$ enumerate all completions of the uncertain bits, undo all coordinate and basis changes to emit the actual raw address, and use sign $(-1)^j$ on the true completion of a true branch. The client sets all other coefficients zero, retaining duplicates. In particular use the final, possibly altered, values in the original bucket coordinates. Substituting each signed projection and subtracting its nonzero-tag terms proves the split on the stated supported arrays. The direct cost at this decision is $2^z$. With width zero the fourth stage's profile bound gives at most
$$
 \operatorname{poly}(h)\,2^{\ell}(3/2)^z
$$
before subexponential slot factors. Indeed sum property 1 with weights $2^{w+r}$, using $\sum_iq(a,i)2^i=(3/2)^a$. Thus for any analysis parameter $0\le p\le1$ the conditional cost after stage 3 is at most
$$
 2^{p\ell+\tau z+o(h)},\qquad c=\log(3/2),\quad \tau=1-p(1-c), \tag{6}
$$
by geometric interpolation of the two costs. Neither $p$ nor the price masks below are query coins.

**Privacy and dictionary size.** The first graph is uniform given $y$ by the bijective translation of $(E,D_0)$ in (3). At every later prefix, given all earlier coins and the target, $D\mapsto BL^{-1}$ is a bijection, so the entire stage uses independent uniform graph matrices even when activity, stopping, $G,J$ and order choices depend on the true branch. Inactive first projections may draw a uniform graph and independent uniform raw-side seeds. On side 2 the joint initial seeds $(r,E,D_0)$ are independent uniform because $r$ is uniform given $E,D_0$. The whole raw enumeration is determined by those seeds, public data and all the independent $D$'s. A guessed history computes everything it needs, including stopping, without true discrepancy values. Both marginal list laws therefore hold jointly across all scheduled prefixes, including dummies and repeated visits. Only the privately chosen correction needs to satisfy (H). No valid target has to be found for a dummy.

Every first projection can use its own full Walsh dictionary for the fixed window. For a fixed width and permutation history with remaining domain length $N+d$, there are $2^{h-N-d}$ fixed slices and $2^{N+d-\ell}$ graph reads each, before slot factors. Each slice uses one full transform shared across slots, masks and classes of a given width. In particular the directions freed within the original pivot at stage 2 are precisely the first $k_t$ quotient directions and the last $d_1$ columns of $R'$. They and their bases are fixed by the lengths independently of $U$. This is why there is no factor for the number of public displacement patterns in storage. The first graph itself uses $2^{h-\ell}$ entries. There are constantly many width and permutation histories, polynomially many count tables and $2^{o(h)}$ slot factors at bounded depth. Thus side 1 uses $2^{(1-e)h+o(h)}$ reads, and there are only $O(2^h)$ stored cells per side per split.

## 3.4. Count recursion for the raw list

In §§3.4–3.5 divide positional lengths and zero counts by $h$, and use rates per $h$. In particular the later pivot length is now $e$ up to $o(1)$, and the first tag length is $e/2+o(1)$. The number of slots per parent and all polynomial factors contribute only $o(1)$ since depth is fixed. Keep $c,\tau$ as in (6). Put
$$
 I_0(t)=1-H(t),\qquad
 \phi(a)=\log((1+2^a)/2),\qquad \Phi_b(a)=(1+b)\phi(a/(1+b))
 =\max_{0\le t\le1}\{at-(1+b)I_0(t)\}.
$$
The maximum follows by differentiation. Thus $\Phi_b$ increases in $a$, is convex, and decreases weakly in $b\ge0$. For $0\le x\le y$ the difference $\Phi_b(y)-\Phi_b(x)$ also decreases weakly in $b$, by integrating the derivative in the argument, $1/(1+2^{-a/(1+b)})$ for $a\ge0$.

**Width threshold.** In one profile let $u,w$ be the fresh length and its count from §3.2, and let $R,r$ and $B,t$ be respectively the uncertain retained and deferred pivot lengths and their zero counts. Here $R=|\mathcal A\setminus\mathcal B|/h$, $B=|\mathcal B|/h$ in terms of the original sets. Define
$$
 \mathcal I=u I_0(w/u)+R I_0(r/R)+B I_0(t/B)
$$
with zero contributions at zero lengths, including the empty pivot on stage 1. By property 1 and the binomial upper bound the tag exponent is at most $e-\mathcal I+o(1)$, with $e/2$ in place of $e$ at stage 1. For the selected normalized width $\delta=d_*/h$,
$$
 \min(e g_j,\mathcal I)-53/Q_0-o(1)\le\delta\le eg_j+o(1). \tag{7}
$$
If there is a next grid width, it fails $2^{d_*}Q\le1$, so that next width exceeds its own normalized deficit by the binomial upper bound. Moving at most $\eta\le1/Q_0+o(1)$ uncertain positions in normalized units from retained to deferred decreases the deficit by at most $H(\eta)$. Splitting the moved group from the retained one increases deficit by entropy concavity. Merging it into the deferred group adds at most $(B+\eta)H(\eta/(B+\eta))\le H(\eta)$ in weighted entropy by the chain rule for a binary group label. Since $H(1/Q_0)<52/Q_0$, subtracting one grid step gives (7). At the last grid width only the cap rounding is needed.

### 3.4.1. Constants and recursion

The same algorithm is used for the four ranges in this table. Only the proof parameters change. A and B in the first column distinguish the two middle rows. Endpoints may use either adjacent row.

~~~
row    range           p     a1          a2          beta1       beta2       beta3
low    [0,.040]        1     0           0           0           0           0
A      [.040,.060]     1     .52431927   .54609890   .21098941   .20737838   .07426679
B      [.060,.072]     .905  .52627181   .54965828   .20505997   .20201413   .06830190
high   [.072,.195]     0     0           0           0           0           0
~~~

Use $f_0=1$, $f_1=a_1$, $f_2=a_1 a_2$. For the middle rows define
$$
 C_3=\Delta_3=\Phi_{\beta_3}(1)-\Phi_{\beta_3}(\tau),\quad
 C_2=\Phi_{\beta_2}(1)-\Phi_{\beta_2}(\phi(\tau)),\quad
 \Delta_2=\Phi_{\beta_2}(1)-\Phi_{\beta_2}(c).
$$
We verify
$$
 \beta_1\le C_2 f_1,\qquad \beta_2\le C_3 f_2+\Delta_2 f_1,\qquad
 \beta_3\le\Delta_3 f_2. \tag{A}
$$
With $e_-=.040$ and $e_+=.072$ set
$$
 L_3=\Phi_{\beta_3}(\tau)+e_- C_3,\qquad
 L_2=(1-e_-/2)\Phi_{\beta_2}(L_3)+(e_-/2)\Phi_{\beta_2}(1),
$$
$$
 \omega_3=C_3(g_3+g_2)e_+/(1-2e_+),\qquad
 \omega_2=\omega_3 a_2+(\Delta_2g_2+C_2g_1)e_+/(1-e_+).
$$
For $j=1,2$ we verify $0<\omega_{j+1}<L_{j+1}$ and
$$
 a_j\omega_{j+1}\le\Phi_{\beta_j}(L_{j+1})-\Phi_{\beta_j}(L_{j+1}-\omega_{j+1}). \tag{B}
$$
Put $\Omega_3=\Delta_3 g_3e_+/(1-2e_+)$ and $\Omega_2=\omega_3a_2+\Delta_2 g_2 e_+/(1-e_+)$. On the low and high rows use zero for $C_j,\Delta_j,\omega_j,\Omega_j$ and omit all shortfall terms. Inequalities (A) and the difference inequality (B) then hold with equality.

For each binary mask $\epsilon\in\{0,1\}^3$ put $\lambda_j=\epsilon_j\beta_j$, $c_j=\Phi_{\lambda_j}(1)$, $A_4=\tau$ and use, for $j=3,2$,
$$
 N A_j(N,d)=(e-d)c_j+n\Phi_{\lambda_j}(A_{j+1}(n,0)),\qquad n=N-e+d .
$$
Here $d$ is inherited and $N$ fresh, with $N\ge1-(j-1)e-o(1)$, so all denominators stay bounded away from zero. Suppress mask dependence in the notation. Define
$$
 T(e,\rho)=\max_{\epsilon}\left[(1-e)\Phi_{\lambda_1}(A_2(1-e,e\rho/2))
      -e\sum_{j=1}^3 (1-\epsilon_j)\beta_j g_j\right]. \tag{C}
$$
For stage 1 use $\rho$ equal to the actual $k_t/d'$ from §3.1, so $0\le\rho\le1$. All functions of lengths above are continuous including at the limiting endpoints.

### 3.4.2. Induction proving the recurrence

Write $x_2=c,\ x_3=\tau$. We have $A_3\le c$ and $c_j-\Phi_{\lambda_j}(x_j)\ge\Delta_j$ by the difference monotonicity. Increasing $d$ by $\delta$ at fixed $N$ decreases $N A_j$ by at least $C_j\delta$. This is direct for stage 3. At stage 2 the second term is convex in $n$ because $n A_3(n,0)$ is affine in $n$ and the perspective $n\Phi_b(v/n)$ is jointly convex by Jensen with weights proportional to the lengths. Extend to all larger $n$. Its limiting ratio to $n$ is $\Phi_{\lambda_2}(\Phi_{\lambda_3}(\tau))\le\Phi_{\lambda_2}(\phi(\tau))$. Forward secants are at most this limit. The first term decreases by $c_2\delta$, proving the assertion.

On a middle row, $A_3(n,0)\ge L_3$ and $A_2(1-e,e\rho/2)\ge L_2$ since the respective fresh-pivot proportions are at least $e_-$ and $e_-/2$ in the limiting calculation. All actual counts may include vanishing rounding errors. Thus for the later price $A$ in either case,
$$
 \Phi_{\lambda_j}(A)-\Phi_{\lambda_j}(A-\omega_{j+1})\ge a_j\omega_{j+1}\quad(j=1,2)
$$
by convexity, difference monotonicity and (B).

At stages $j=2,3$ with $s$ uncertain fresh positions and $r_0$ uncertain inherited positions we claim an upper bound on the continuation exponent of
$$
 (4-j+p)e+c r_0+\Omega_j(N f_{j-1}-s)_+
 +\max_{\epsilon}\left[A_j(N,d)s-e\sum_{i=j}^3(1-\epsilon_i)\beta_i g_i\right]. \tag{D}
$$
Here $u_+=\max(u,0)$. Allow $128/Q_0+o(1)$ error per stage. At stage 4 the bound is $pe+\tau(s+r_0)$ from (6).

For a step $j=1,2$ let $n$ be the fresh length passed on and $\delta$ the new width. Let $d_0=e\rho/2$ at stage 1, zero otherwise. Fix a future mask. Apart from inherited, constant and mask penalty terms, the next fresh price is at most
$$
 A w-C_{j+1}f_j\delta+\omega_{j+1}(n f_j-w)_+,\qquad
 A=A_{j+1}(n,d_0). \tag{E}
$$
In fact the new bucket of length $d_0+\delta+o(1)$ reduces the price by at least $C_{j+1}\delta w/n$. Using $n\ge1-je-o(1)$ and (7), the difference from the constant credit in (E) is bounded by $C_{j+1}g_j e_+/(1-je_+)$ times the positive part. Adding that coefficient to $\Omega_{j+1}$ gives $\omega_{j+1}$. On the low and high rows the width decrease can just be ignored since all credits are zero. At $j=3$ use $A=\tau$ without a credit or penalty.

For $j=2,3$, let $a$ count uncertain fresh pivot bits, $a_*=(e-d)s/N$ and $u=s-a$, so $a\le a_*+1/Q_0+o(1)$. In the profile of §3.4, $B$ counts deferred uncertain positions before masking and $R=r_0+a-B$. Since only fresh positions can be deferred, the trailing-segment property gives
$$
 B\ge f_{j-1}\delta-(a_*-a)_+
       -(\delta/N)(N f_{j-1}-s)_+-1/Q_0-o(1).
$$
Substitute $a_*=(e-d)s/N$ into $B\ge a\delta/(e-d)-1/Q_0-o(1)$ and use $\delta\le e-d+o(1)$. If the limiting fresh pivot size is zero so is $\delta$ and the assertion follows trivially. The shortfall term after multiplying by $\Delta_j$ costs at most $\Delta_jg_j e_+/(1-(j-1)e_+)$ times the positive part on the middle rows.

Summing over tags in a fixed profile charges the exponent $e-\mathcal I$ by property 1, plus $r$ for current guesses and $x_jt$ for inherited uncertainty passed to the next call. Add and subtract $\Delta_j B$ in $r+x_j t$. The combined credit $\Delta_j B+C_{j+1}f_j\delta$ (omit the second term at $j=3$) is at least $\beta_j\min(e g_j,\mathcal I)$ up to the shortfall just charged, $\Delta_j(a_*-a)_+$ and $54/Q_0+o(1)$, by (7) and (A). Now take the larger of $-\beta_j\mathcal I$ and $-\beta_j e g_j$. In the former alternative use $\epsilon_j=1$, in the latter use $\epsilon_j=0$ with its constant mask penalty. For either alternative the variational formula gives
$$
 r+x_jt+\Delta_jB-(1+\lambda_j)[R I_0(r/R)+B I_0(t/B)]
 \le c_j(R+B)\le c r_0+c_j a
$$
since $c_j-\Phi_{\lambda_j}(x_j)\ge\Delta_j$. This order of the bounds does not require the chosen width to be independent of the profile.

At $j=1,2$ the fresh terms satisfy
$$
 A w+\omega_{j+1}(n f_j-w)_+-(1+\lambda_j)u I_0(w/u)
 \le u\Phi_{\lambda_j}(A)+\omega_{j+1}a_j(n f_{j-1}-u)_+ . \tag{F}
$$
Expand the positive part as a maximum. Its two options are bounded by $u\Phi_{\lambda_j}(A)$ and $\omega_{j+1}n f_j+u\Phi_{\lambda_j}(A-\omega_{j+1})$. Apply the difference inequality after (B) with $f_j=a_j f_{j-1}$. This includes $u=0$. At $j=3$ the fresh bound is just $u\Phi_{\lambda_3}(\tau)$.

For $j=2$, $u\ge ns/N-1/Q_0-o(1)$ gives $(n f_{j-1}-u)_+\le (N f_{j-1}-s)_++1/Q_0+o(1)$. Together the shortfall charges are covered by $\Omega_j$ in (D). As $A\le x_j$, replacing $a$ by $a_*$ in $c_j a+(s-a)\Phi_{\lambda_j}(A)$ absorbs $\Delta_j(a_*-a)_+$ up to $1/Q_0+o(1)$. This gives $s A_j(N,d)$, proving the induction. At stage 1 there is no pivot term, $u=n=1-e+o(1)$ and $f_0=1$, so (F) has zero limiting shortfall. The width credit comes from (E) and (A). The two mask alternatives give exactly (C).

There are only polynomially many profiles and a bounded number of masks, with slot multiplicities already charged in $o(1)$. All coefficients on the rounding losses are bounded by one, so the stated stage allowances cover the $54/Q_0$ error and the window replacements. Including $eH(P\mid U)$ from the first public filter and $e/2$ from the first tag width, the raw exponent is at most
$$
 (3.5+p-(1-H(P\mid U)))e+T(e,\rho)+1024/Q_0+o(1). \tag{L}
$$
Here the remaining $2e$ comes from stages 2 and 3 and $pe$ from (6).

## 3.5. Conditional saving and finite comparisons

We show (L) is at most $B_{V_*}(e)+o(1)$ with (8) of proof.md. Take any convergent subsequence of empirical tables and parameters, extracting one as needed by compactness. All tag and width estimates were uniform and all grids have finitely many choices. In the limit write
$$
 \Omega=\Pr(U=1),\qquad\chi=2\Pr(A=U)-1.
$$
The local slab gives $\Pr(A=1)=1/2$, and hence $\Pr(A=1,U=1)=\Omega/2+\chi/4$. We also have $P\ge A$, (H), and $\rho\ge 1-2H(P\mid A,U)-2^{-40}$ by §3.1. All entropy expressions extend continuously to empty cells. These necessary conditions do not depend on $e$ in the limit. Thus one can bound the limiting expression for fixed law, $\rho$ and $V_*$ throughout an interval, without assuming any realizing protocol instance at its endpoints.

For a fixed analysis row, $T$ in (C) is separately convex in $e,\rho$. All lengths used in that formula are affine in either one separately. The recurrence uses the convex perspective $n\Phi_\lambda(v/n)$ (Jensen with weights proportional to lengths) which is nondecreasing in $v$. Induction, subtraction of a linear penalty and taking the maximum preserve the indicated convexity. Therefore check both ends of each interval in $e$. At zero, $T(0,\rho)$ is independent of $\rho$ and $T(0,0)+1024/Q_0<C_*$. At a positive endpoint $E$ use
$$
 \Gamma=(T(E,0)-T(E,1))/E,\qquad S_*=(T(E,0)-C_*+1024/Q_0)/E+3.5+p-D_* .
$$
The secant in $\rho$ gives $T(E,\rho)\le T(E,0)-\Gamma E\rho$. It remains to show
$$
 1-H(P\mid U)+\Gamma\rho\ \ge\ S_*+\kappa V_*. \tag{M}
$$

For each $i=0,1$ of positive mass condition on $U=i$, writing $a=\Pr(A=1\mid U=i)$ and $r=\Pr(P=1\mid U=i)$. For any $0<z_i<1$, entropy concavity and $P\ge A$ give
$$
 H(P\mid A,U=i)=(1-a)H((r-a)/(1-a))
 \le -(r-a)\log z_i-(1-r)\log(1-z_i).
$$
Use zero on the left at $a=1$. Multiply by $2\Gamma$ and add $H(r)$. Maximizing over $0\le r\le1$ bounds the sum by $D_i+2\Gamma(a-1/2)\log z_i$, with
$$
 D_i=\log(z_i^{-2\Gamma}+(1-z_i)^{-2\Gamma})+\Gamma\log z_i,\qquad
 s_*=(\Gamma/2)\log(z_0/z_1).
$$
Averaging over $U$ and using the stated joint probability gives
$$
 H(P\mid U)+2\Gamma H(P\mid A,U)
 \le(1-\Omega)D_0+\Omega D_1-s_*\chi .
$$
For the witnesses below $0<\Gamma<1$ and each of the two margins
$$
 1+\Gamma-D_i-|s_*-\kappa y_1|-S_*-\kappa b_i
$$
exceeds $10^{-5}$. Use $|\chi|\le1$, multiply (H) by $\kappa$, and average the two margins with weights $1-\Omega,\Omega$. This proves (M) with room for the losses $2^{-40}\Gamma+10^{-10}\kappa$. Since every convergent subsequence obeys the bound, no sequence of classes, tags or coin outcomes can exceed it by a fixed positive amount asymptotically.

**Arithmetic.** For the middle rows the two sets of gaps (right minus left) in (A) and (B) all exceed $10^{-9}$. The first four columns after the row name below are upper bounds for $\omega_2,\omega_3$ and lower bounds for $L_2,L_3$. The final two are lower bounds on the minimum gaps of the two sets.

~~~
row om2_up om3_up L2_low L3_low A_low B_low
A .021665111869 .016362442085 .180919706043 .330292088125 .000000097698 .000000001679
B .020673320037 .014895343949 .193204103807 .353045875676 .000000098075 .000000001634
~~~

Here are the endpoint witnesses. T0 and T1 are upper bounds at the indicated endpoint. The final column bounds the smaller conditional margin from below. Dashes denote inapplicable tests at zero.

~~~
row E z0 z1 T0_up T1_up margin_low
low 0 - - 0.0874628412504 0.0874628412504 -
low .04 .255750067909 .073376603817 0.0958986729766 0.0914767183132 0.0040558312005
A .04 .253790426943 .069216849125 0.0936847387024 0.0894352323381 0.0579194039191
A .06 .253920846918 .069495306875 0.0977350457100 0.0913435629302 0.0013038112301
B .06 .252558922073 .066575257742 0.1034432866533 0.0972317983294 0.0001125700255
B .072 .252633982925 .066736916930 0.1056567008283 0.0981909987312 0.0001329143012
high .072 .239597738971 .036549728081 0.1682448336633 0.1629593556937 0.0240511998454
high .195 .239878131789 .037275509442 0.1655642063766 0.1511071809727 0.7026505821444
~~~

Use the rational arithmetic in §8, starting with the input constants in §3.4.1. For each of $\rho=0,1$, compute all eight masks in (C) by starting with $A_4=\tau$ and lengths $N_2=1-E$, $N_3=1-2E+E\rho/2$, $N_4=1-3E+E\rho/2$. At steps 3 and 2 use $m=N_j-N_{j+1}$ and $n=N_{j+1}$. Maximize lower and upper endpoints separately. Use the unrounded enclosures of $T$ in both $\Gamma$ and $S_*$. Evaluate $z^{-2\Gamma}$ as $2^{-2\Gamma\log z}$ and use the larger absolute endpoint for the error in the coefficient of $\chi$. The public lookup algorithms only use the exact rational or integer choices, not the analytic bounds used to certify them.
