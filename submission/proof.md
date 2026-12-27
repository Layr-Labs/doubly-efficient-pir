# Two-server private lookup with deferred pivot coordinates and a single entropy bound

## 1. Result and conventions

Let $\alpha=38691/50000=0.77382$. For every integer $n\ge2$, static $n$-bit database and $i\in[n]$, the scheme below retrieves bit $i$ in one round from two noncolluding servers. It has perfect correctness on every random branch and perfect privacy of each server's complete view. The client has no setup hint or previous state. One uniform choice gives, in the worst case,
$$
 T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2).
$$
These are growth bounds with very large constants. There is no absolute constant probe claim.

**Context and new ingredients.** Our direct source is our Yukon entry 3629877d-69b4-4474-8ccc-575e13db13e5 (0.773842), following our 70d19495 and the line through carni-ships' ee2eeb86 and 9b6fd716. Henzinger and Ragavan (EUROCRYPT 2026) supply earlier finite-difference context. We retain the common extension, Walsh and triangular projections, cyclic selection, synchronized cancellation, affine lift and coupled suffix matrix. Here positions with rare tag weights can defer part of a pivot to the next step. An extra projection may be chosen per branch without exposing the choice. A single hidden rate line suffices. We choose path starts from the public flip count, then take an analytic maximum over all reference weights. All needed arguments are given here.

Use binary spaces for indices and binary arithmetic for matrices and shifts. A binary vector also denotes its support, $|x|$ its weight. Write $\log=\log_2$, $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity at the ends, $I(x)=1-H((1+x)/2)$. All decimals are rational. Fix
$$
 K=10^{20},\quad M_{\rm in}=2^{32},\quad A_*=0.77381999,\quad z=1-A_*,\quad f=0.41503749.
$$
Use public lexicographic orders (first optimizer for ties), contiguous blocks longer first, binary integer encoding and fresh independent fair bits unless reuse is specified. All public choices are computed from the input length. Test dimensions before use. If $d,h$ at the root or $d',\ell$ of a required split are nonpositive, or a required dimension, count or construction test fails, use the public full-list protocol for that whole input size. Zero bucket widths and zero uncertainty are allowed. The servers keep raw copies and return the whole database in order, the client takes its bit. Below we prove eventual success of all tests. The grids have fixed finite sizes, independent of $n$. A slot is a position in a public schedule. The client can disable its contribution by assigning zero coefficients.

**Linear reads.** Data start as $0,1$ and all dictionary cells and linear combinations use $\mathbb F_3$ with two bits per element. Write $e_q$ for the functional returning the entry at $q$. A list consists of ordered addresses in a fixed dictionary of linear forms. The client alone assigns coefficients. Zero coefficients and repeated addresses incur the full charge. A split of a functional is a sum of two such combinations, one on each side, exact for all coins. For a private split the marginal law of each ordered list is independent of the target. Tensor products use the corresponding Cartesian dictionary, lists and product coefficients, so identities hold on arbitrary arrays by linearity.

On $b$ binary coordinates write $\chi_\beta(x)=(-1)^{\beta\cdot x}$. The unnormalized Walsh transform at $\beta$ is the row $\chi_\beta$ applied to the array. Orthogonality by pairing gives $e_x=2^{-b}\sum_\beta\chi_\beta(x)\chi_\beta$ in $\mathbb F_3$, where 2 is invertible. In particular for target $(a,s)$ and a matrix $A$ mapping pivot to suffix of length $N$, reading the Walsh rows $(A^\top\beta,\beta)$ with coefficients $2^{-N}\chi_\beta(s+Aa)$ gives
$$
 \sum_q e_{(q,s+A(q+a))}. \tag{1}
$$
The list is determined by $A$ alone. This allows dummy projections with all coefficients zero.

**Paths.** For independent private splits $A_j+B_j=e_x$ include endpoints $(e_x,0)$ and $(0,e_x)$ represented on the appropriate side by full raw lists. The differences $J_j=A_j-A_{j+1}=B_{j+1}-B_j$ sum to $e_x$ and each has a representation on either side by concatenating the neighboring lists. The zero operand needs no reads. Within one side shared lists can be repeated deterministically. The law follows from independence of the original splits. We will sometimes publicly filter the initial raw list while keeping its true term or multiplying the whole expression by zero. Only coefficients can depend on which slots are real.

## 2. Common coordinates with controlled bucket sizes

We use this procedure both inside the hidden split and at the root. Let the pivot have $2d$ bits with $d$ tending to infinity. Put
$$
 \tau=\lceil\sqrt d\rceil,\quad r_0=(\tau+1)\lceil\log(2d+1)\rceil,\quad h=d+r_0,\quad D=2d-h.
$$
Candidates $a$ have weight in $[d-\tau,d]$. There are at least $2^{2d}/4$ by symmetry and Chebyshev (variance $d/2$). For each candidate build a rank-$h$ matrix $T_a$ checking all its one positions by coordinate rows. Add $r_0$ parity rows zero on these positions. Outside them put an identity on the first $r_0$ columns and greedily choose subsequent columns outside all sums of at most $\tau-1$ previous outside columns. There are fewer than $(2d+1)^\tau<2^{r_0}$ forbidden sums, computable in $2^{o(d)}$ work. This leaves no nonempty sum of at most $\tau$ outside columns zero, by considering the last column. Complete to rank $h$ by independent coordinate rows. Thus
$$
 \mathcal G_a=\{p:T_a(p+a)=0\}
$$
consists of supersets of $a$ and has only $a$ among candidates. Any other candidate containing $a$ adds at most $\tau$ ones, ruled out by the parity rows.

For each of a constant number $M$ of layouts $t$, specify a requested dimension $k_t\le D$ and subsets $\mathcal S_{a,t}\subseteq\mathcal G_a$ containing $a$ and satisfying
$$
 2^{k_t}|\mathcal S_{a,t}|\le2^D. \tag{2}
$$
Membership is polynomial-time here. We construct a common $2d$ by $h$ matrix $R$, more than $2^{2d}/128$ retained labels with $T_a R$ invertible, and for each layout a subspace $V_t$ independent of $\operatorname{im}R$, of dimension $k_t-O(\log d)$. Every coset of $V_t+\operatorname{im}R$ meets $\mathcal S_{a,t}$ in at most $S_{\rm cap}=\operatorname{poly}(d)$ points for every retained $a$.

### 2.1. First choose the common extension

We allow a nonnegative dyadic cost $\mathcal P$ depending on the matrix $R$ and additional independent binary rows. In §3 take it identically zero. At the root it is the explicit quantity in §7, independent of which labels and bucket directions will be retained. Let $\mu$ be its mean for independent uniform columns of $R$ and independent uniform additional rows. We use exactly computable conditional means.

After $j$ columns let $s_j$ be the fraction of the original candidates with $\operatorname{rank}(T_aR_j)=j$ for the current prefix $R_j$. Use the potential
$$
 s_j\prod_{i=j}^{h-1}(1-2^{i-h})-\frac{\mathbb E[\mathcal P\mid R_j]}{32(1+\mu)} .
$$
A uniform next column makes the expected survivor fraction $(1-2^{j-h})s_j$ since every $T_a$ has full row rank and failed labels cannot regain full column rank. Thus the expected next potential equals the current one. Choose a maximizing column at every step. Initially the potential is at least
$$
 (1-1/2)(1-1/4)(1-\sum_{i\ge3}2^{-i})-1/32=1/4.
$$
Therefore $s_h\ge1/4$, $R$ has rank $h$ and $\mathbb E[\mathcal P\mid R]\le32(1+\mu)$. Fix this full-rank survivor pool $\mathcal L$. Choose a complement $Z$ to form the basis $[Z\mid R]$. Projection $\pi$ onto the $D$ base coordinates along $\operatorname{im}R$ is injective on each $\mathcal G_a$ for $a\in\mathcal L$, since a difference in the kernel would have the form $R b$ with $T_a R b=0$. Thus (2) can be used directly on $\pi\mathcal S_{a,t}$.

### 2.2. Bounding multiplicities in the quotient

For one layout build a $D$ by $k_t$ matrix $W$ column by column. For each $a\in\mathcal L$ track loads on the quotient space
$$
 L_{j,a}(x)=\#\{(p,b):p\in\mathcal S_{a,t},\ b\in\mathbb F_2^j,\ \pi p+W_jb=x\}.
$$
They start at most one. For $C=64M$ set
$$
 P_C(l)=\sum_{i=0}^{2d+1}\binom li C^{-i},\quad
 Z_{j,a}=\mathbb E_x[P_C(L_{j,a}(x))-1],\quad F(z)=z/(1+z).
$$
Adding a column $v$ replaces $L(x)$ by $L(x)+L(x+v)$ including multiplicities. Vandermonde gives $P_C(l+l')\le P_C(l)P_C(l')$. For uniform $v$ the two arguments are independent under the joint average over $x,v$, so $\mathbb E_v[1+Z_{j+1,a}]\le(1+Z_{j,a})^2$. Concavity gives $\mathbb E_v F(Z_{j+1,a})\le1-(1+Z_{j,a})^{-2}\le2F(Z_{j,a})$.

Take the average of $F$ over the same $\mathcal L$ at every step. Initially this is at most $2^{-k_t}/C$ by (2). Round each summand upward to a multiple of $\delta=2^{-4d-20}$ and choose a column minimizing the rounded average. The true next average is at most twice the preceding one plus $\delta$, so the final one is at most $1/C+(2^{k_t}-1)\delta<2/C$ eventually. Discard labels with $Z_{k_t,a}\ge1$ for any layout. This discards less than $4M/C$ of $\mathcal L$, leaving more than $2^{2d}/128$ labels.

On each retained label $P_C(L_{k_t,a}(x))<1+2^D\le2^{2d+1}$. The term of degree $2d+1$ and $\binom li\ge(l/i)^i$ for $l\ge i$ give $L_{k_t,a}(x)\le S_{\rm cap}=2C(2d+1)$. At $x=\pi a$ this bounds $|\ker W|$. Set $V_t=Z\operatorname{im}W$, retaining a column basis. Dimension loss is at most $\log S_{\rm cap}$ and each coset intersection is bounded by the load at its projected representative.

Apart from the cost oracle analyzed in §7, both steps fit $M2^{6d+o(d)}$ bit operations. There are at most $2^{2d}$ trial columns, $2^{2d}$ labels and $2^{2d}$ arguments, with polynomially many steps. Use the load recurrence and enumerate projected sets once per label and layout. Loads have $O(d)$ bits. Truncated polynomials have common denominators of polynomial bit length and the rational $F$ values are rounded individually before summing.

### 2.3. A projection in these coordinates

For input length $2^l$ in cells, pad the index length to $m=l+7=2d+N$. Assign cells in order to the first $2^l$ pairs (retained label, $N$-bit suffix), zero elsewhere. Complete $R$ to a basis $[Z\mid R]$. Write pivots $Z q_0+R q_1$ with lengths $D,h$. For a target pair $(a,s)$ with $a=Za_0+Ra_1$ set
$$
 M_a=(T_aR)^{-1}T_a Z,\qquad c=M_a a_0+a_1.
$$
Let $G$ be a public $N$ by $h$ binary matrix. Choose independent uniform $y$ and $E$ of dimensions $N$ and $N$ by $D$. Take an additional $N$ by $h$ matrix $D_0$, either zero or fresh uniform as specified. Set
$$
 r=s+y+Ea_0,\quad \Delta=D_0+\operatorname{diag}(y)G,\qquad
 A=[E+\Delta M_a\mid \Delta].
$$
Apply (1) in this basis at $((a_0,a_1),s)$. With tag $u=q_1+M_a q_0+c$, its suffix at pivot $(q_0,q_1)$ equals
$$
 X+y\mathbf1_{S},\qquad X=r+E q_0+D_0u,\qquad S=\{i:(Gu)_i=0\}. \tag{3}
$$
The reference pivot $p=Z q_0+R(q_1+u)$ belongs to $\mathcal G_a$. At $u=0$ the sole possibly nonzero input term is exactly the target. Recover it by subtracting the contributions for $u\ne0$ from the projection.

For a layout let $k=\dim V_t$. Choose a complement $Z_t=Z U$ ending in a basis of $V_t$, where $U$ is invertible. Write $q'_0=(b,g)$ with lengths $D-k,k$ and the other coordinate as $\gamma$ of length $h$. Thus $q_0=U q'_0$, $q_1=\gamma$. Put $M_t=M_aU$. The formulas become
$$
 u=\gamma+M_t(b,g)+c,\quad p=Z_t(b,g)+R(\gamma+u),\quad
 X=r+EU(b,g)+D_0u. \tag{4}
$$
In particular the reference pivot and tag do not change with the basis. With $b$ fixed, distinct $g$ give distinct $p$ because of independence modulo $R$, all in the same coset of $V_t+\operatorname{im}R$. There are at most $S_{\rm cap}$ choices of $g$ with $p\in\mathcal S_{a,t}$. This applies whether we fix $\gamma$ and solve for $u$ or the reverse. A heavy class always uses the base complement, $k=0$ and a single slot.

## 3. Hidden private split

The input is an arbitrary array indexed by $h$ bits. In local primed notation for §2 put $b'=h+7$, $d'=\lfloor eb'/2\rfloor$ and $\ell=2d'$. Here $0<e\le0.195$. Fix $k=3$ throughout this section so $(k+1)e<1$. After $k$ mandatory projections a branch can use one more projection. The widths of the tags are $h'$ on the first projection and $\ell$ thereafter. Put $Q_0=2^{50}$.

### 3.1. Shorter prefixes for rare tags

At stage $j$ suppose a tag has length $l$ and there are $u$ uncertain remaining coordinates. For each possible zero count $w$ in a binary word of length $u$ set
$$
 q_w=2^{-u}\binom uw,\qquad
 d_w=\min\{\lfloor\ell g_j\rfloor,\ J_0\lfloor\lfloor-\log q_w\rfloor/J_0\rfloor\},
 \qquad J_0=\lceil h/Q_0\rceil .
$$
Use $g_1=g_2=1/4$, $g_j=1/2$ for $3\le j\le k$ and $g_{k+1}=0$. Thus $d_w\le l$, $2^{d_w}q_w\le1$ and there are only a constant number of possible widths. The inner floor uses binary integer comparisons, including at $u=0$.

For $j\ge2$ let $Jv=(0,v_1,\ldots,v_{\ell-1})$, $Z(v)=\{i:(Jv)_i=0\}$. Fix the set $A$ of uncertain positions in the pivot and let $B_w$ be its intersection with the last $d_w$ positions. At the first stage take $A=B_w=\varnothing$. Choose a binary $u$ by $l$ matrix $G$ with both of the following properties.

1. For any prefix of length $l-d_w$ at most $\operatorname{poly}(b')$ extensions have exactly $w$ zeros in $Gv$.
2. For each $w$ and $0\le x\le1$, summing only over **nonzero** $v$ with precisely $w$ zeros in $Gv$ gives
$$
 \sum_v 2^{|(A\setminus B_w)\cap Z(v)|+x|B_w\cap Z(v)|}
 \ \le\ \operatorname{poly}(b')\,2^l q_w (3/2)^{|A\setminus B_w|}
            ((1+2^x)/2)^{|B_w|}. \tag{G}
$$
At the first stage the summand is 1. On a later stage $u$ counts uncertain fresh positions outside the current pivot. Supersets of actual discrepancies are allowed, and the tests defining them use the support sets without consulting the values of the discrepancies.

Here is a uniform construction. Add the columns of $G$ from last to first. For each $w$, start a load on the output space at the indicator of the words with $w$ zeros. Use the doubling rule and functions $P_C,Z,F$ of §2.2 with truncation degree $b'+1$ and $C=64(b'+1)^3$. Freeze each load after $d_w$ steps. With $i$ columns fixed the sum $\sum_w2^{(d_w-i)_+}F(Z_{i,w})$ has nonincreasing conditional mean under a uniform next column. Initially it is at most $(u+1)/C$. If the final sum is below $1/2$, each $Z$ is below 1 and every load is at most $2C(b'+1)$ as in §2.2. The load at a given prefix's contribution counts its extensions including multiplicity.

For each $w$ and each pair of counts $(r,t)$ appearing in the exponent on the left of (G), let $N_{wrt}$ count all tags of that pair before testing $Gv$, including zero. Let $Q_{wrt}$ count the nonzero ones passing the test. Add to the potential the conditional mean of
$$
 C^{-1}\sum_{w,r,t:N_{wrt}>0} Q_{wrt}/(q_w N_{wrt}).
$$
This starts at most $(b'+1)^3/C$, since a nonzero tag has uniform image. Choose each column to minimize the combined potential. The sum of the two parts ends below $1/2$, so $Q_{wrt}\le Cq_wN_{wrt}$. Weight by $2^{r+xt}$ and sum. For a uniform unrestricted tag the coordinates of $Jv$ are independent fair bits except its forced first zero, costing at most a factor two. This proves (G) simultaneously for all $x$.

All conditional means are exact. An image is known if no unfixed column is used and uniform otherwise. The load averages have common polynomial-bit denominators before $F$, and only polynomially many rational terms need be added afterwards or for the counts. Try all $2^u$ columns with loops over $2^u+2^l$ words and polynomial overhead. The matrices need only be prepared for the polynomially many sizes and $2^\ell$ patterns $A$ per fixed layout. Thus public generation costs at most $2^{2b'+2\ell+o(h)}\le2^{2.43h+o(h)}$ per hidden parameter choice. The matrices themselves are needed only by the client.

### 3.2. Projections and slots

For $n>0$ we use $2^{nH(i/n)}/(n+1)\le\binom ni\le2^{nH(i/n)}$ by bounding the modal mass in the binomial law of mean $i$. For $i\le n/2$, summing its terms up to $i$ gives $\sum_{j\le i}\binom nj\le2^{nH(i/n)}$ since the individual word probabilities there are at least $2^{-nH(i/n)}$.

Use §2 for the first pivot with $M=M_{\rm in}$, $\theta_{c'}=2c'/(5M)$ for $0\le c'\le M$ and, on each positive class, requested dimension
$$
 D'-\left\lceil\log\sum_{i=0}^{\lfloor\theta_{c'} d'\rfloor+\tau'}\binom{d'+\tau'}i\right\rceil .
$$
Use §2.1 with zero cost, all initial candidates and the subset of $\mathcal G_{a'}$ of weight at most $(1+\theta_{c'})d'$. It adds at most $\lfloor\theta_{c'} d'\rfloor+\tau'$ ones among at most $d'+\tau'$ positions, proving (2). The retained dimension is $k_{c'}=(1-H(\theta_{c'}))d'+o(h)$ by the binomial bounds. The heavy class uses $k_{M+1}=0$. Apply (3) with fresh uniform $D_0$ and the matrix of §3.1 for $u=b'-\ell$, $l=h'$. The projection is on side 1. Assign each correction with nonzero tag $u_1$ to the first class satisfying the weight test on the reference word $p$, or to heavy if none. Use (4) in that layout, writing $b_0$ for its slice label and $S_1$ for the zero set of $Gu_1$.

Write $d_1$ for the width from §3.1 at $w=|S_1|$. Group by class, $b_0,d_1$ and the first $h'-d_1$ bits of $\gamma$. There are at most $S_{\rm cap}$ choices of $g$ in a group by §2.3 since $\gamma+u_1=M_t(b_0,g)+c$ in (4). For each $g$ the prefix of $\gamma$ fixes that of $u_1$. Property 1 bounds the extensions for every $w$. Thus $S_{\rm cap}(b'+1)2C(b'+1)$ slots suffice, also on heavy. In the slot factors $C=64(b'+1)^3$ comes from §3.1, while $S_{\rm cap}$ is the earlier §2.2 cap. Assign true children lexicographically, padding with inactive slots.

At stage $j\ge2$ the inherited bucket has length $d$ and the fresh suffix has length $N$. Initially the bucket consists of $g$ and the trailing $d_1$ bits of $\gamma$, and $N=b'-\ell$. Later it consists of the deferred end of the preceding pivot. The incoming point on these coordinates has the form $X+Y$, where the raw enumeration knows $X$ and sets containing the support of $Y$. Initially use the true bucket with zero discrepancy, and $(X_1,y\mathbf1_{S_1})$ from (3) on the suffix. Throughout these local steps $d,N$ denote current lengths and $D$ in a projection denotes a fresh matrix.

Take the bucket and $m=\ell-d$ fresh coordinates as the pivot. Among cyclic windows of length $m$ in the fresh suffix with starts $\lfloor iN/Q_0\rfloor$ for $0\le i<Q_0$, minimize the count $a$ of uncertain positions. If there are $s$ uncertain fresh positions then $a\le ms/N+b'/Q_0$, by averaging since the starts covering a given position lie on a cyclic interval of length $m$. Order the selected window so each suffix of length $d'\le m$ has at least $a d'/m-b'/Q_0-1$ uncertain positions. For this, subtract the mean from its indicator string, rotate past a minimum prefix sum, then reverse. The unrounded rotation has the asserted suffix property without loss. Rounding its start to the preceding point of the analogous $Q_0$ grid changes counts by at most $m/Q_0+1$. Both order choices range over constant families. Use the empty order for an empty window. The caps give $d_w\le m$ since $k_{c'}\le D'\le\ell/2$ and $g_1+g_2=1/2$, $g_{j-1}+g_j\le1$ thereafter.

Let $P,R$ denote this pivot and the remaining fresh coordinates. Extend the matrix of §3.1 for the pivot pattern $A$ and $u=s-a$ to $R$ by placing its rows on the uncertain positions in order and zeros elsewhere. Use another fresh uniform $|R|$ by $\ell$ matrix $D$ at **every** scheduled prefix. Reuse that $D$ for every raw guess visiting the prefix. On a real prefix set
$$
 L=I+\operatorname{diag}(Y_P)J,\quad
 B=D+\operatorname{diag}(Y_R)G,\quad A_{\rm graph}=BL^{-1}.
$$
On a dummy use $A_{\rm graph}=D$. Side 1 takes (1) at the point $X+Y$ for that graph on the current slice, with sign $(-1)^{j-1}$ on real terms and zero coefficients on dummies. The triangular $L$ is invertible, and pivot increment $Lv$ gives the point
$$
 X+\binom v{Dv}+Y\mathbf1_{\{\binom{J}{G}v=0\}}. \tag{5}
$$
The zero test is coordinatewise. The zero tag cancels the incoming term. For each nonzero tag let $w$ count zeros of $Gv$ **only** on the $u$ uncertain positions of $R$. Retain just the first $\ell-d_w$ bits of the resulting pivot $q=(X+Y)_P+Lv$ in the next slice, passing its last $d_w$ coordinates to the next bucket. For a fixed true parent its retained bits fix the corresponding prefix of $v$ by triangularity. Thus each fixed width and prefix requires at most $(b'+1)2C(b'+1)$ next slots by property 1. Assign children lexicographically by tag and fill all unused slots with dummies.

Side 1 schedules all widths, permutations, fixed coordinate values and slots at each depth, including optional projections. The history includes each ancestor slot. Only the choices made by true branches are active. This prevents collisions between different parents. A permitted width history fixes all lengths and the positions of the fixed coordinates once its permutations are specified. In particular each slice fixes the retained prefixes only, and deferred coordinates acquire their final values when they are fixed or completed later. The width and rotation histories form a fixed finite family apart from polynomially many slots. Every active pivot with its parent determines its true tag by (5).

### 3.3. Raw enumeration, stopping and privacy

On side 2 guess each class, $(b_0,g,\gamma)$ and $u_1\ne0$. Except in the first class require
$$
 |Z_t(b_0,g)+R(\gamma+u_1)|>(1+\theta_{c'-1})d'
$$
using the local §2 matrices, with $\theta_M$ on heavy. This includes every true branch. Compute $S_1$, the width, retained prefix and known bucket as above. Guess all slot indices, using the chosen permutations computed from the guesses. At each further projection choose the matrix of §3.1 for the guessed profile, enumerate $v\ne0$, compute $w$, and take
$$
 q=X_P+v+\xi,\qquad \operatorname{supp}\xi\subseteq (A\setminus B_w)\cap Z(v).
$$
Retain the prefix of $q$. Its trailing bits are the known part of the new bucket with uncertain positions $B_w\cap Z(v)$. The new fresh suffix has known part $X_R+Dv$ and $w$ uncertain positions, namely those previously uncertain in $R$ where $Gv$ vanishes. The corresponding discrepancies on both parts are the restrictions of $Y$ on the true branch. Again guess every child slot. Thus (5) holds with the true guesses even when the new inherited bucket is partially unknown. The known pivot bits in the carried coordinates come from $X_P+v$, as the guessed $\xi$ vanishes there.

After depth $k$ let $z$ count all remaining uncertain positions. Stop if $2^z\le2^\ell(3/2)^z$. Otherwise take one optional projection with zero output width, then stop. On stopping after the optional projection or earlier, enumerate all completions of the uncertain bits, undo the coordinate orders and basis changes and emit the raw embedded address. At depth $j$ give a completed true branch sign $(-1)^j$. The client alone selects the true slot, initial guesses, discrepancy guesses and final bits. Every required child occurs once on its own branch and duplicates remain charged. Substituting each projection minus its nonzero-tag terms proves exactness. By (G) at zero width the optional continuation costs at most $\operatorname{poly}(b')2^\ell(3/2)^{|A|}\sum_wq_w2^w=\operatorname{poly}(b')2^\ell(3/2)^z$. The stopping comparison takes the smaller of the two costs up to polynomial factors. Bounding that minimum by a geometric interpolation, for any analysis parameter $0\le p\le1$, putting $c=\log(3/2)$ and $\tau=1-p(1-c)$, the raw cost after depth $k$ is bounded by
$$
 \operatorname{poly}(b')2^{p\ell+\tau z}. \tag{6}
$$

The first graph is uniform given $y$ by the bijective translation of $(E,D_0)$ in (3). At every later prefix, conditional on the target and earlier coins, $D\mapsto BL^{-1}$ is bijective. The same uniform law holds on dummy prefixes. This proves joint side-1 privacy even with support-dependent matrices and stopping. The entire side-2 enumeration is determined by public data, the first seeds $(r,E,D_0)$ and the fresh matrices $D$. Given $E,D_0$, the shift $r$ is uniform via $y$. Thus each whole list has fixed marginal law also conditional on outer data.

For a fixed layout history there are $2^{b'-N-d}$ fixed slices at a later stage and $2^{N+d-\ell}$ graph rows per slice before polynomial slot factors. The numbers of layouts, stages and width and permutation histories are constants. The first stage contributes $2^{b'-\ell}$ itself. Side 1 therefore has length $2^{(1-e)h+o(h)}$. Its full Walsh dictionaries on each slice are shared over slots and matrices, totaling $O(2^h)$ cells. Side 2 needs only the raw array. The client records a public-width prefix for each branch and its slot. The actual assignments only determine private phases and choices, never which scheduled side-1 addresses are sent.

### 3.4. Bounding the raw list

Normalize all lengths and counts of positions in this subsection by $h$. Thus $\ell$ contributes $e$, $h'$ contributes $e/2$ and $b'$ becomes 1 up to $o(1)$. Write
$$
 \phi(a)=\log((1+2^a)/2),\quad
 \Phi_b(a)=(1+b)\phi(a/(1+b))
 =\max_{0\le t\le1}\{at-(1+b)(1-H(t))\}.
$$
The identity follows by differentiation. These functions are convex increasing in $a$, decreasing weakly in $b\ge0$, and vanish at $a=0$.

**Constants.** Set $U_{k+1}=\tau$, $C_{k+1}=0$. For $j=k,\ldots,2$ put
$$
 U_j=\phi(U_{j+1}),\quad C_j=c-U_j,\quad
 \Delta_j=c-\phi(c)\ (j<k),\qquad \Delta_k=c-\phi(\tau).
$$
Set $\Delta_1=0$, $L_{k+1}=\tau$ and for $j=k,\ldots,1$ put
$$
 b_j^+=C_{j+1}c^j+\Delta_jc^{j-1},\qquad L_j=\Phi_{b_j^+}(L_{j+1}).
$$
Let $f_j=L_1/L_{j+1}$ for $0\le j\le k$ and $\beta_j=C_{j+1}f_j+\Delta_j f_{j-1}$ for $1\le j\le k$. Since $\Phi_b(a)\le\phi(a)\le ca$ on $[0,1]$, we have $f_0=1$, $f_j\le c^j$ and $\beta_j\le b_j^+$. Convexity gives
$$
 a f_j\le f_{j-1}\Phi_{\beta_j}(a)\qquad (a\ge L_{j+1}). \tag{7}
$$
Indeed $\Phi_b(a)/a$ is nondecreasing for positive $a$. The floors $f_j$ are used only in the proof. In (7), apply this monotonicity at $L_{j+1}$, using $L_j=\Phi_{b_j^+}(L_{j+1})\le\Phi_{\beta_j}(L_{j+1})$.

**Prices.** Take all masks $\epsilon\in\{0,1\}^k$. In each mask start with $A_{k+1}(N,d)=\tau$ and, for $j=k,\ldots,2$ with $m=e-d$ and $n=N-m$, use
$$
 N A_j(N,d)=mc+n\Phi_{\epsilon_j\beta_j}(A_{j+1}(n,0)).
$$
The functions depend on the mask although the notation suppresses it. We have $L_j\le A_j\le c$ for $2\le j\le k$ by induction. Increasing $d$ by $\delta\ge0$ with fixed $N$ decreases $NA_j$ by at least $C_j\delta$. To see this, the second term is convex in $n$ by induction and the perspective rule. The perspective $n\Phi_b(v/n)$ is jointly convex by Jensen with weights proportional to the lengths and nondecreasing in $v$. Extend the formulas to all larger fresh lengths by the same recursion. As $n\to\infty$ at fixed $e$, the second term divided by $n$ has limit at most $U_j$, by the recursion with vanishing pivot proportions. Its forward secants thus have slope at most $U_j$. The first term falls by $c\delta$. The same decrease inequality at $k+1$ uses $C_{k+1}=0$. Feasible normalized lengths have $N\ge1-(j-1)e$ at stage $j$ up to $o(1)$, keeping denominators bounded away from zero.

At a call to stage $2\le j\le k+1$ with $s$ uncertain fresh and $r$ uncertain inherited positions put $S=\max(s,N f_{j-1})$. We claim an exponent upper bound
$$
 (k-j+1+p)e+\max_\epsilon\left[
 A_j(N,d) S-\sum_{i=j}^k(1-\epsilon_i)\beta_i e g_i
 \right]
 +\begin{cases}cr&j\le k,\\ \tau r&j=k+1.\end{cases}
$$
Errors of at most $8/Q_0+o(1)$ per stage are allowed. The base case follows from (6).

For the induction let $a_*=mS/N$ and let $a$ count uncertain positions in the fresh window, so $a\le a_*+1/Q_0+o(1)$. Put $u=s-a$, $t=w/u$ (zero for $u=0$), $I_0=1-H(t)$, $\delta=d_w/h$ with the integer width of §3.1, and $S'=\max(w,n f_j)$. Since $e$ is fixed as lengths grow, $J_0/h=1/Q_0+o(1)$. The binomial bound gives $q_w\le 2^{-huI_0}$ in normalized notation and
$$
 \delta\ge\min(e g_j,uI_0)-1/Q_0-o(1).
$$
For a fixed $w$ and future mask let $A=A_{j+1}(n,0)$. Use (G) with $x=c$ for $j<k$ and $x=\tau$ for $j=k$. The weighted guesses and future bucket price contribute $c(r+a)-\Delta_j b_*$, where $b_*$ counts uncertain positions deferred before the mask. In particular (G) sums the number of current guesses times the future inherited factor. The remaining factor $2^l q_w$ has exponent at most $e-u I_0+o(1)$. Since the last $\delta$ positions are all fresh pivot positions, the suffix bound of §3.2 gives $b_*\ge a\delta/m-1/Q_0-o(1)$ for $m>0$, with $\delta=0$ if $m=0$. Using $a_*/m=S/N$ when $m>0$ and $\delta\le m+o(1)$ gives
$$
 b_*\ge f_{j-1}\delta-(a_*-a)_+-1/Q_0-o(1).
$$
The next fresh price is at most $AS'-C_{j+1} f_j\delta$ by the decrease inequality and $S'\ge n f_j$. Thus after removing the constant terms and previous allowances we need only bound
$$
 c a+\Delta_j(a_*-a)_++AS'-uI_0-\beta_j\min(e g_j,uI_0).
$$
If $S'=w$, the last three terms are at most
$$
 \max\{(S-a)\Phi_{\beta_j}(A),\ (S-a)\phi(A)-\beta_j e g_j\}
$$
by the variational formula and $u\le S-a$. If $S'=n f_j$, (7) gives the first bound alone up to $1/Q_0+o(1)$ since $n f_{j-1}\le S-a_*$. The two alternatives are precisely the choices $\epsilon_j=1,0$. Each has $c-\Phi_{\epsilon_j\beta_j}(A)\ge\Delta_j$, using $A\le c$ for $j<k$ and $A=\tau$ otherwise. Replacing $a$ by $a_*$ therefore increases the bound or costs at most $1/Q_0+o(1)$. Indeed $a_*c+(S-a_*)\Phi_{\epsilon_j\beta_j}(A)=S A_j(N,d)$. This gives the stated recurrence. There are only polynomially many counts $w$ and slots and only eight masks. The allowances cover the window and order errors, the width floor and the two replacements, since all the rates multiplying those errors are at most one.

At stage 1 use $\rho=1-H(\theta_{c'})$ on a bucket and $\rho=0$ on heavy. For any fixed first tag the map $(b_0,g,\gamma)\mapsto Z_t(b_0,g)+R(\gamma+u_1)$ is bijective, so at most $2^{\ell(1-I(\theta_{c'-1}))}$ guesses pass, using $I(0)$ on the first class and $I(2/5)$ on heavy. Use (G) with empty pivot pattern. The incoming stage-2 bucket has length $e\rho/2+\delta+o(1)$ and no uncertain positions. Its price decreases by at least $C_2 f_1\delta$ due to the extra width. Thus the same two alternatives apply to the first-tag sum with $u=1-e$, $\beta_1=C_2 f_1$ and $A=A_2(1-e,e\rho/2)$. The resulting raw exponent is bounded by
$$
 (k+1/2+p-I(\theta_{c'-1}))e+T(e,\rho)+1024/Q_0+o(1),
$$
where
$$
 T(e,\rho)=\max_\epsilon\left[
 (1-e)\Phi_{\epsilon_1\beta_1}(A_2(1-e,e\rho/2))
 -e\sum_{j=1}^k(1-\epsilon_j)\beta_jg_j
 \right].
$$
All errors are uniform over the fixed finite choices.

### 3.5. One line for the entire hidden path

We claim list rates $(1-e,B(e))$ with
$$
 B(e)=C_*+D_*e,\qquad C_*=0.092885,\qquad D_*=4.533,\qquad 0<e\le0.195.
$$
Only the price analysis uses $p$. Take $p=1,0.9,0.85,0$ respectively on the successive intervals with endpoints $0,0.06,0.06155,0.072,0.195$. Either choice works at an internal endpoint. The algorithm always uses three mandatory stages and the stated optional stage.

For each fixed $k,p$, $T$ is separately convex in $e,\rho$. Each mask has this property by the same perspective rule, since lengths are affine in either variable separately. Taking the maximum preserves it. It suffices to check both endpoints of each interval for every class. At zero check $B(0)>T(0,0)+1024/Q_0$. At a positive endpoint $E$ put $\gamma=(T(E,0)-T(E,1))/E$. By the secant in $\rho$ the saving in the coefficient of $E$ is at least $I(\theta_{c'-1})+\gamma\rho$. On buckets let $F(x)=I(x)+\gamma(1-H(x))$. The function is convex when $\gamma\ge0$. Since $I'\le1$ on $[0,2/5]$, a common lower bound on that saving is
$$
 \sigma=F(x_0)-|F'(x_0)|-2/(5M),\qquad
 F'(x)=\tfrac12\log((1+x)/(1-x))-\gamma\log((1-x)/x). \tag{8}
$$
Use the tangent at $x_0$ evaluated at $\theta_{c'}$, a distance at most one. For heavy check $\sigma<I(2/5)$.

The table gives each endpoint $E$ twice where both $p$ values apply. Use the printed $x_0$ for (8). The remaining columns enclose $T(E,0)$ and $T(E,1)$ above, the absolute derivative above, $\sigma$ below, then the required price above and gap to $B(E)$ below. The zero endpoint uses only $T(0,0)$ and the rounding allowance. At all positive endpoints $\gamma>0$, $\sigma<0.118<I(2/5)$ and
$$
 T(E,0)+(3.5+p-\sigma)E+1024/Q_0 < B(E).
$$
Evaluate the eight masks in the displayed recurrence, taking the maxima of lower and upper endpoints separately. At $p=0$ use $U_3=c$ and $C_3=\Delta_3=0$ exactly. Use the arithmetic in §8 with unrounded bounds for all intermediate values.

~~~
p E x0 T0_up T1_up abs_der_up sigma_low price_up gap_low
1.00 0.00000 0.000000000000 0.0874628412504 0.0874628412504 0.0000000000000 0.0000000000000 0.0874628412513 0.0054221587487
1.00 0.06000 0.171756363742 0.0983121897920 0.0916961522019 0.0000000000004 0.0586884806936 0.3647908809513 0.0000741190487
0.90 0.06000 0.168908310356 0.1043167738202 0.0978948684136 0.0000000000013 0.0575834545592 0.3648617665476 0.0000032334524
0.90 0.06155 0.168928241920 0.1046144020375 0.0980252177410 0.0000000000005 0.0575911828407 0.3718896647346 0.0000014852654
0.85 0.06155 0.167451603945 0.1076548691939 0.1011673690953 0.0000000000002 0.0570188261017 0.3718878604483 0.0000032895517
0.85 0.07200 0.167583511302 0.1095567285939 0.1019572016643 0.0000000000004 0.0570699381819 0.4186476930457 0.0006133069543
0.00 0.07200 0.135302757364 0.1654454360937 0.1601610030710 0.0000000000001 0.0446736063877 0.4142289364347 0.0050320635653
0.00 0.19500 0.136045212122 0.1631170143034 0.1486761990005 0.0000000000012 0.0449557997050 0.8368506333618 0.1399693666382
~~~

For a start $e_0\in[0,0.194]$ divide $[e_0,0.195]$ into $K$ equal steps. Use independent splits at every positive grid point, including the start when positive, between the raw endpoints of §1. Each difference between two actual splits fits rates $(1-e,B(e))$ plus $10/K$ per component at its left point by concatenation. At the first piece these rates at $e_0$ cover the first actual split operands even if $e_0=0$. Price the additional first raw operand in §7. The final piece fits $(0.805,1)$ since $B(0.195)<1$. All these estimates allow uniform $o(1)$ in rates for fixed finite parameter choices. The dictionaries for one path take $O(2^h)$ entries per side.

## 4. Root projection and classification

Set $l=\lceil\log n\rceil$ and zero-pad to $2^l$ cells, using the binary address $i-1$. In §2 take $m=l+7$, $d=\lfloor zm/2\rfloor$, $N=m-2d$ and use its $h,D$. Here $M=2^{32}$ and $\theta_i=i/(2M)$ for $0\le i\le M$. The light class uses $|p|\le(1+\theta_1)d$. Middle classes $2\le i<M$ use $(1+\theta_{i-1})d<|p|\le(1+\theta_i)d$. Heavy, class $M$, takes all $|p|>(1+\theta_{M-1})d$. Write $\theta=\theta_i$, $x=\theta_{i-1}$, and $\rho=1-H(\theta)$, including $\rho=0$ on heavy. The symbol $x(q)$ below will denote a separate vector-valued function.

Use one layout per non-heavy class with
$$
 k^{\rm req}=D-\left\lceil\log\sum_{i=0}^{\lfloor\theta d\rfloor+\tau}\binom{d+\tau}i\right\rceil.
$$
Take for $\mathcal S_{a,t}$ the words of $\mathcal G_a$ of weight at most $(1+\theta)d$. They add at most $\lfloor\theta d\rfloor+\tau$ ones among at most $d+\tau$ positions. This proves (2), and $k^{\rm req}=\rho h+o(h)>0$ eventually by §3.2. Write $k$ for the retained dimension, $k^{\rm req}-O(\log d)$. Heavy uses $k=k^{\rm req}=0$. Use the full candidate slab before choosing $R$.

The root extension and suffix mask are coupled. Set
$$
 G=\begin{pmatrix}R\\G'\end{pmatrix},\qquad G'\in\mathbb F_2^{(N-2d)\times h}. \tag{9}
$$
This fits because $N\ge2d$. Use §2.1 with the price in §7.4 to choose $R$ and then fix $G'$ as proved there. The average in constructing these public matrices is over independent fair binary entries prior to fixing them. All realized queries use the resulting fixed matrices.

Use (3) with $D_0=0$, the common $G$ of (9), and put the projection on **side 2**. For each layout run every $b$ and every tag $u\ne0$, with $S_{\rm cap}$ slots or one on heavy. In (4) the client determines the $g$ whose $p$ is assigned to this layout and class, in order, with $\gamma=u+M_t(b,g)+c$. This partitions all corrections. Put the true $(g,\gamma)$ in the corresponding slots. Inactive slots use $(0,0)$ with all coefficients zero. The required correction per active slot is
$$
 e_\gamma\otimes e_g\otimes e_{x(g)+Y},\quad
 x(q)=r+EU(b,q)=x_0+E_0 q,\quad
 S=\{i:(Gu)_i=0\},\quad Y=y\mathbf1_S. \tag{10}
$$
Here $E_0$ consists of the last $k$ columns of $EU$. The client may use $(r,E)$ in constructing side 1 lists and $y$ in constructing side 2 lists. Their respective laws are fixed. In particular on side 2, given $y$, $E+\Delta M_a$ in the projection is uniform and $\Delta$ is fixed. The seeds describe lists locally and are never sent separately.

## 5. Folded suffix lists

For fixed support set $S$ of size $s$ on the $N$ coordinates, the first side uses a shift $w$ and the second uses $Y$ supported on $S$. The target is $e_{w+Y}$. For every class use $\lambda=0.46783$, $\eta=0.21037$.

**Covering.** Split $S$ into 16 nearly equal blocks. On a block of length $a_0>0$ greedily choose Hamming balls of radius $\lfloor\lambda a_0\rfloor$ covering as many new words as possible. For volume $V_0$ each step covers fraction at least $V_0/2^{a_0}$ of uncovered words by averaging. It therefore takes $O((a_0+1)2^{a_0}/V_0)$ steps. The modal binomial bound and bounded derivative of $H$ near $\lambda$ give a product code $\mathcal C$ of size at most $\operatorname{poly}(N+1)2^{s(1-H(\lambda))}$ and radius at most $\lfloor\lambda s\rfloor$. Empty blocks contribute the empty word. Construct the block lists in $2^{3\lceil N/16\rceil}\operatorname{poly}(N+1)$ operations by brute-force counting at each step. While constructing each block cover, also tabulate the first closest center for every word of that block within the same work bound. For the realized $Y$, retrieve the center $c$ blockwise and put $D_Y=Y+c$, $a=|D_Y|$. All words are extended by zeros off $S$.

**Dictionaries and lists.** Partition frequency weights $0,\ldots,N$ into consecutive intervals $I$ starting at 0 of width $\max(1,\lceil N/K\rceil)$, truncating the last. Use
$$
 T_I(w)=2^{-N}\sum_{\beta:\ |\beta|\in I}\chi_\beta(w)\chi_\beta
$$
on side 1 at every $w$ and the ordinary Walsh dictionary on side 2. Neither depends on $S$ or the row. For suffix degree $j=-1$, take nothing on side 1 and all frequencies on side 2 with inverse Walsh coefficients. For $0\le j\le N$ list on side 1, in fixed order, $T_I(w+c'+e)$ for all $I$, $c'\in\mathcal C$, $e\subseteq S$ with $|e|\le j$.

At weight interval $I$ starting at $w_0$ put $b_0=\lfloor a/2+\eta(w_0-N/2)-j/2\rfloor$, except $b_0=0$ at $j=N$. With $k'=|\beta\cap D_Y|$, use the polynomial
$$
 p_I(k')=(-1)^{b_0}\sum_{r'=0}^j(-2)^{r'}\binom{k'-b_0}{r'}.
$$
It equals $(-1)^{k'}$ for $b_0\le k'\le b_0+j$ by binomial expansion. Form generalized binomials over the integers first. Vandermonde with negative shift and expansion of each intersection indicator as $(1-\chi_\beta(e_i))/2$ give
$$
 \binom{k'-b_0}{r'}=\sum_{i=0}^{r'}\binom{-b_0}{r'-i}\binom{k'}i,\qquad
 \binom{k'}i=2^{-i}\sum_{e\subseteq D_Y,\ |e|\le i}
 (-1)^{|e|}\binom{a-|e|}{i-|e|}\chi_\beta(e),
$$
where $e_i$ is a unit vector. Use these coefficients on side 1 only at $c'=c,e\subseteq D_Y$, zero otherwise. Thus its frequency multiplier, apart from $2^{-N}$, is $\chi_\beta(w)P_\beta$ with $P_\beta=\chi_\beta(c)p_I(k')$. For $j=-1$ define $P_\beta=0$. The second side lists all exceptional frequencies outside the interpolation interval, interpreted as all for $j=-1$ and none for $j=N$. Its residual coefficient is $2^{-N}\chi_\beta(w)E_\beta$ where $E_\beta=\chi_\beta(Y)-P_\beta$. Together the lists are exact, with $P_\beta,E_\beta$ independent of $w$. For either list addresses depend only on its own shift and public parameters. The coefficients are private.

**Prices.** Let $R_s(j)$ be the exact first length, counting repetitions. Let $F_s(j)$ be the maximum second length over integers $0\le a\le\lfloor\lambda s\rfloor$. Both are computable by polynomially many binomial operations after the cover counts are known. For the latter sum $\binom a{k'}\binom{N-a}{w'-k'}$ over exceptional pairs $(w',k')$ of total weight and intersection. This also permits enumeration using the two corresponding subsets in polynomial time per entry plus polynomial setup per list. Use $t=0.17027$, $v=2.69302$ throughout and define
$$
 M_0=2^{v\eta}+2^{-v\eta},\quad M_1=2^{v(1-\eta)}+2^{-v(1-\eta)},\quad
 V=1-H(\lambda)+\log(1+2^{-tv}),\quad B=\lambda\log(M_1/M_0).
$$
Up to polynomial factors,
$$
 R_s(j)\le 2^{sV+tvj},\qquad
 F_s(j)\le 2^{N\log M_0+sB-vj+2vN/K}. \tag{11}
$$
The first follows from bounding the partial binomial sum by $(1+2^{-tv})^s2^{tvj}$. For $0\le j<N$ an exception has
$|2k'-a-\eta(2|\beta|-N)|\ge j-3-2N/K$ by the floor and interval width. Sum $2^{\pm v(2k'-a-\eta(2|\beta|-N))}$ over all $\beta$ and both signs to obtain $2 M_1^a M_0^{N-a}$. Divide by $2^{v(j-3-2N/K)}$ and use $M_1\ge M_0\ge2$. The two special degrees satisfy (11) directly.

## 6. Reading a hidden bucket position together with the suffix

### 6.1. Public matrices

Put $r'=\lfloor f k^{\rm req}\rfloor$ and $\nu=r'/h=f\rho+o(1)$, zero on heavy. On a non-heavy layout of dimension $k$, choose binary $k\times r'$ matrices $P,H_0$ with first $j$ columns $P_j,H_j$. Let $Z_0$ count nonzero $v'\in\mathbb F_2^{r'}$ with no coordinate satisfying $(Pv')_s=0$ and $(H_0v')_s=1$. Put
$$
 W_j=\sum_{0\ne v'\in\mathbb F_2^j}2^{k-|P_jv'|}.
$$
Independent uniform rows have $\mathbb E Z_0=(2^{r'}-1)(3/4)^k$ and $\mathbb E W_j=(2^j-1)(3/2)^k$. By §8, $f<\log(4/3)$, so $r'\le f k+O(\log d)$ gives the former $o(1)$ for each non-heavy class. Greedily fix row pairs minimizing the conditional mean of
$$
 Z_0+\sum_{j=1}^{r'}\frac{W_j}{2(r'+1)2^j(3/2)^k}.
$$
This starts below 1 eventually. Compute it exactly by summing over vectors, using the same independent factors on unfixed rows. The work is $2^{3r'}\operatorname{poly}(h)$ by testing all row pairs. We get $Z_0=0$ and $W_j\le2(r'+1)2^j(3/2)^k$. Thus for **every** $y'\in\mathbb F_2^k$ the matrix $L=H_0+\operatorname{diag}(y')P$ and every initial column block $L_j$ have full column rank. Indeed any nonzero input has an output one in a position immune to the mask.

### 6.2. Two representations at each frequency

For a slot in (10) draw fresh uniform $y'$ and $B_{\rm full}\in\mathbb F_2^{N\times r'}$. Put $i'=g+y'$, $L=H_0+\operatorname{diag}(y')P$, $C_{\rm full}=B_{\rm full}+E_0L$. Use $(i',B_{\rm full})$ on side 1 and $(y',C_{\rm full})$ on side 2. Subscripts $B_j,C_j$ below denote the first $j$ columns of these matrices, with $B_0,C_0,L_0$ having zero columns. For frequency $\beta$ of the suffix define the following bucket functionals
$$
 F_{j,\beta}=\sum_{v'\in\mathbb F_2^j}\chi_\beta(x(g+L_jv')+B_jv')e_{g+L_jv'},\qquad 0\le j\le r'.
$$
Take as pieces the top $F_{r',\beta}$ and differences $F_{j-1,\beta}-F_{j,\beta}$ for $1\le j\le r'$. They sum to $F_{0,\beta}=\chi_\beta(x(g))e_g$.

On side 1 each piece is a list of pairs $(q,w)$ representing $\chi_\beta(w)e_q$, with client-only signs or zeros. On top list $(q,x(q))$ for every $q$, using only $q=g$ for $v'=0$. For each nonzero $v'$ of the top, list
$$
 q=i'+H_{r'}v'+b',\quad \operatorname{supp} b'\subseteq\{s:(P_{r'}v')_s=0\},\qquad w=x(q)+B_{r'}v'.
$$
The desired $q=g+L_{r'}v'$ occurs by taking the restriction of $y'$ to that zero set. A difference uses the same rule at $j$ only for $v'$ ending in 1, with negative sign since the other terms cancel. Thus shifted list lengths are at most $W_{r'}$ and $W_j$ respectively.

On side 2, $x(g+L_jv')+B_jv'=x(g)+C_jv'$. Inverting in the bucket coordinate and summing over $v'$ gives
$$
 F_{j,\beta}=2^{j-k}\chi_\beta(x(g))\sum_{\omega:\ L_j^\top\omega=C_j^\top\beta}\chi_\omega(g)\chi_\omega .
$$
Full column rank gives exactly $2^{k-j}$ solutions, enumerable by elimination. A difference uses both lists with their signs at length $3\cdot 2^{k-j}$. On heavy take $r'=k=0$ and the sole top piece, with empty bucket.

### 6.3. Product identity and privacy

For each bucket piece use a fresh path of §3.5 for $e_\gamma$, with the start specified in §7. For each hidden path difference $J'$ use the degree specified in §7. On side 1 take products of its side-1 representation, each raw bucket row $e_q$ and the §5 first list at the corresponding $w$. On side 2 at each exceptional $\beta$ take products of its side-2 representation, the bucket Walsh rows above and $\chi_\beta$ of the suffix, with the additional factor $2^{-N}E_\beta$ in the coefficients. In the frequency expansion the corresponding first product supplies $2^{-N}P_\beta$ times the same bucket piece, since $P_\beta$ does not depend on $w$. Both sides together thus supply $2^{-N}\chi_\beta(Y)$ times that piece, tensored with $J'$ and the suffix row. Sum over hidden differences, bucket pieces and frequencies to obtain (10). Use the overall minus sign of §2.3 for active corrections and coefficient zero everywhere on dummies.

For each side, all slots are processed in public order. Conditional on all root data and the target, the side-1 pair $(i',B_{\rm full})$ is uniform, and the side-2 pair $(y',C_{\rm full})$ is uniform since $B_{\rm full}$ masks the translation even given $y'$. The joint law of the prefixes on either side follows from this single uniform pair. These pairs are fresh across slots. Each hidden path has fixed one-side law even given its parent coins by §3.3. The two sides use only their respective local seeds from §4 and §6 plus public choices and these path lists. This establishes privacy for the entire construction once the filters and degrees below are seen to be local or public. The assignments of true terms, activity, phases and signs remain wholly with the client.

## 7. Public path starts from the flip count

### 7.1. How large can the first raw list be?

For a class with lower cutoff $x$ and a nonzero tag $u$, let $\delta=Ru$, $\omega=|\delta|/(2d)$. These are public. The unshifted initial raw operand in the top uses a candidate hidden address $\gamma'$ and bucket position $q$. At every non-light class retain this operand only for
$$
 K'=Z_t(b,q)+R\gamma',\qquad d-\tau\le |K'|\le d,\qquad |K'+\delta|>(1+x)d. \tag{12}
$$
At the required pair $q=g,\gamma'=\gamma$ the last test is the class condition by (4). If the slab test fails, the entire suffix at that actual pivot vanishes in the embedded array. Thus this change is exact on the padded input. Light uses no test.

Take constants
$$
 Y_0=1.54,\quad Z_0=0.894,\quad y_1=0.62293035,\quad
 b_0=-0.036715374,\quad b_1=-0.105381249 .
$$
Here $Z_0$ is a scalar local to this estimate. Set
$$
 E(x,\omega)=xy_1+(1-\omega)b_0+\omega b_1,\qquad
 e=\max(0,\min(0.194,\lfloor K E(x,\omega)\rfloor/K)).
$$
Use this $e$ as top start. It is zero on light.

To count (12) use the uniform distribution on all words $K'$ and signs $\sigma_i=2K'_i-1$. A passing word has $\sum_i\sigma_i=O(\sqrt d)$ and $\sum_i(-1)^{\delta_i}\sigma_i>2dx$. Hence
$$
 Y_0^{\sum_i(-1)^{\delta_i}\sigma_i/2} Z_0^{\sum_i\sigma_i/2}
 \ \ge\ Y_0^{dx}2^{-o(d)}.
$$
The expectation factors, with per-coordinate mean $(\sqrt{Y_0 X}+1/\sqrt{Y_0 X})/2$ for $X=Z_0$ on unflipped or $X=1/Z_0$ on flipped positions. This follows by averaging the two signs in each position. By §8,
$$
 y_1<\log Y_0,\quad b_i<\log Y_0+\log X+2-2\log(1+Y_0 X)
$$
for $i=0,1$ with these respective $X$. Markov gives at most $2^{2d-d E(x,\omega)+o(d)}$ passing words. Combining with the trivial $2^{2d}$ yields at most $2^{D+(1-e)h+o(h)}$, since $h=d+o(d)$. This also holds on light. For fixed $u$, $(b,q,\gamma')\mapsto K'$ is bijective, so this bounds the whole unshifted initial raw list at that tag, apart from polynomial slot factors.

### 7.2. Synchronizing just the required terms

For bucket difference $j$ use
$$
 \Delta_j=\nu-j/h,\qquad d_j=\max(0,e-\Delta_j),\qquad
 \widehat d_j=\min(e,\lceil K d_j\rceil/K)
$$
and start its path at $\widehat d_j$. Call $j$ synchronized if $\Delta_j\le e$. For each class, tag and support size use the **same suffix degree** for the first hidden difference of the top and the first hidden difference of every synchronized $j$. All other degrees may be chosen separately.

Each such first hidden difference is represented on side 1 by $e_\gamma-A$ for its own first private split operand $A$. Consider only the $e_\gamma$ terms before (12). At fixed frequency the common degree, cover and interval rule give a common multiplier $P_\beta$ from §5. Up to the overall sign the contribution is
$$
 2^{-N}P_\beta e_\gamma\otimes
 \left(F_{r',\beta}+\sum_{j\ {\rm synchronized}}(F_{j-1,\beta}-F_{j,\beta})\right)\otimes\chi_\beta .
$$
Each nonzero top vector with last one at a synchronized $j$ is cancelled by the negative term of that difference. They use identical $q,w$ because the lift matrices use common prefixes. Delete these shifted raw sublists from the top and the initial raw operands of exactly those bucket differences. Leave all $-A$ terms and second-side representations unchanged. This needs no equality between independent hidden splits. Keep both occurrences for unsynchronized indices with their own degrees. Apply (12) only to the remaining unshifted top raw part. The deleted blocks are identified by public sublist positions and the filter is local. These operations on the client preserve the privacy argument of §6.3 and are exact also for dummy slots.

### 7.3. List rates

At fixed $u$ strip off $2^D$. A piece is a choice of class, bucket piece and hidden path difference. Rates in this paragraph are before a common addition of $20/K$ in each component and allow $o(h)$ in log size. For an ordinary hidden pair $(a,b')=(1-w,B(w))$ or final $(0.805,1)$ use
$$
 (a,b'-\nu)\text{ on top},\qquad (a-\Delta_j,b'+\Delta_j-\nu)\text{ on bucket difference }j.
$$
Indeed there are $2^{D-k}$ buckets. The first lift costs $2^k+W_{r'}\le2^{k+o(h)}$ on top and $W_j\le2^{k-\Delta_j h+o(h)}$ on a difference. The second representation uses $2^{k-r'}$ and $3\cdot2^{k-j}$ rows per frequency respectively. These follow from §6, $f<\log(4/3)$ and the $O(\log d)$ dimension loss. An unsynchronized difference starts at zero and its own first raw operand fits its ordinary first rate. The shifted top sublist left at an unsynchronized ending $j$ has at most $W_j$ pairs, so its initial raw rate is at most $1-\Delta_j<1-e$. Sum over at most $h$ endings. The unshifted part fits by §7.1.

For the first top piece and all synchronized first pieces use the single pair $(1-e,B(e)-\nu)$. This covers the first actual splits on synchronized differences because
$$
 1-d_j-\Delta_j=1-e,\qquad B(d_j)+\Delta_j\le B(e)
$$
by slope at least 1. There is no additional raw operand on such differences. Raising the start by at most $1/K$ costs at most $6/K$ beyond §3.5's allowance. This componentwise domination permits the common degree.

For an ordinary difference with grid point $w\ge\widehat d_j$, put $w'=\max(e,w)$, so $w'-w\le\Delta_j$. Then
$$
 1-w-\Delta_j+t(B(w)+\Delta_j-\nu)
 \le 1-w'+t(B(w')-\nu)+(1-t)(w'-w-\Delta_j)
 \le 1-w'+t(B(w')-\nu).
$$
For the final pair the excess over the top weighted sum is $-(1-t)\Delta_j\le0$. Define $g_*=1-tD_*>0$. Since the hidden rate is affine, for all ordinary and synchronized non-final pieces the first rate plus $t$ times the second is at most
$$
 1+t(C_*-\nu)-g_* e.
$$
Final pieces use at most $0.805+t(1-\nu)$. Individual adjusted rates may be negative since a common factor has been removed.

### 7.4. Exact public price

Let $(a_i,b_i)$ be the assigned rates of piece $i$ including the $20/K$ in both components. By the product construction, counting all buckets and polynomial slot factors at this tag, the two lists have lengths at most
$$
 2^{D+h a_i+o(h)}R_s(j_s),\qquad 2^{D+h b_i+o(h)}F_s(j_s).
$$
All public rate calculations use rational inputs. In particular $\nu=r'/h$ here and $s=N-|Gu|$. The lift length $r'$ is calculated from the requested dimension, prior to any matrix selection.

For each piece and size choose $j_s\in\{-1,\ldots,N\}$ to minimize the exact dyadic
$$
 2^{\lceil h a_i\rceil-\lfloor mA_*\rfloor}R_s(j_s)
 +2^{\lceil h b_i\rceil-\lfloor mA_*\rfloor}F_s(j_s). \tag{13}
$$
Equate the two exponent bounds from (11) for real degree, ignoring polynomial factors and initially omitting $2vN/K$. Round to an integer in range, using $-1$ below zero and $N$ above $N$. In those two cases the first or second list vanishes and the other exponent increases by at most a constant compared with the crossing (the surviving exponent is monotone in the favorable direction beyond the crossing, with a possible one-step cost at $-1$). Thus the log of the minimum is bounded above by
$$
 \frac{h(a_i+t b_i)-m(1+t)A_*+Nt\log M_0+s(V+tB)}{1+t}
 +2vN/K+O(\log(m+1)).
$$
Here $V,B,M_0$ have the §5 meanings. This follows by adding the first exponent to $t$ times the second to cancel the degree.

Synchronized first pieces receive the same degree by the common rates and public tie rule. Denote each minimum by $D_{i,s}$ with dependence on $|Ru|$ implicit. In §2.1 use
$$
 \mathcal P=2^D\sum_{u\ne0}\sum_i D_{i,N-|Gu|}.
$$
Before $R$ or the bucket directions have been chosen this defines an exact dyadic price table in the two counts $|Ru|,|G'u|$. It uses no actual retained directions, labels or private target. The number of starts and path lengths is bounded by constants, including as $h$ varies. Only the $O(h+1)$ bucket piece count per layout can grow.

Write $W=(V+tB)/(1+t)$ using the §5 suffix parameters and
$$
 p_1=1/(1+2^W),\qquad Q=t\log M_0+(1+t)\log((1+2^W)/2).
$$
Before greedy fixing, for any one nonzero tag, the vector $Gu$ has independent fair bits with $\delta=Ru$ occupying its first $2d$ positions. Weighting by $2^{Ws}$ and normalizing multiplies the mean by the factor $((1+2^W)/2)^N$ and changes the bits to independent ones with probability $p_1$. More precisely $\mathbb E[2^{Ws}H_0(Gu)]=((1+2^W)/2)^N\mathbb E_{p_1}[H_0(Gu)]$ for any function $H_0$.

Under this biased law consider the rate factor $2^{h(a_i+t b_i)/(1+t)}$. In a given class take the larger of the bounds in §7.3 for ordinary and final pieces, bounding a maximum by a sum before averaging. The $20/K$ additions cost at most $40/K$ in weighted rate. Since $e\ge\min(0.194,E(x,\omega))-1/K$ there are only three remaining cases for that bound.

* Final pieces cost at most $0.805+t$.
* The cap case costs at most $1+tC_*-0.194g_*$.
* The other term in the maximum uses $1+t(C_*-\nu)-g_* E(x,\omega)$. With $\lambda_*=g_*/(2(1+t))$ put
$$
 L_* =2(1+t)\log\left((1-p_1)2^{-\lambda_* b_0}+p_1 2^{-\lambda_* b_1}\right).
$$
Indeed $h=d+o(m)$ and $\omega$ is the empirical one fraction of $2d$ independent biased bits. Averaging the exponential cost of this last term gives
$$
 2^{h[1+tC_*-tf(1-H(\theta))-g_*xy_1+L_*]/(1+t)+o(m)}.
$$
This follows by multiplying one factor per bit using $h/(2d)=1/2+o(1)$ and $\nu=f(1-H(\theta))+o(1)$. The identity includes heavy with $\theta=1/2,\nu=0$ and light with $x=0$. A negative $E$ merely weakens this upper bound.

Now $x=\theta-1/(2M)$, so a single upper bound on the bracket over every root class is
$$
 J_* =1+tC_*-tf+tf\log(1+2^{-g_*y_1/(tf)})+g_*y_1/(2M)+L_*.
$$
Use $\max_{0\le r\le1}(aH(r)-b r)=a\log(1+2^{-b/a})$ for $a>0$, by differentiation. Thus, for $\psi_0$ bounding all three cases, the biased mean of the sum of the rate factors is at most $2^{h(\psi_0+100/K)/(1+t)+o(m)}$. This charges even a varying set of path pieces, since the uniform polynomial multiplicity contributes $o(m)$ in the log.

Restoring the factors outside the biased mean and counting all tags using $D+h=2d$ gives
$$
 \log\mu\le
 \frac{2d(1+t)+h(\psi_0+100/K)+NQ-m(1+t)A_*}{1+t}
 +2vN/K+o(m). \tag{14}
$$
Section 8 bounds this by $o(m)$ since $2d/m\to z$, $h/m\to z/2$, $N/m\to1-z$ and $2v(1+t)<16<50$.

For the conditional mean in §2.1, if any unchosen column has nonzero coefficient in $u$, $Ru$ is still uniform, otherwise it is known. The independent $G'u$ is uniform. Sum by the two weights with binomial counts. This takes at most $2^{2d+h+o(m)}$ extra work, testing all columns and summing over tags. After choosing $R$ fix $G'$ row by row minimizing the conditional mean. Its unfixed rows add a binomial number of ones. This takes $2^{2h+o(m)}$ work. All tables and sums are dyadics of polynomial bit length before §2.1's single normalization. Thus $\mathcal P\le32(1+\mu)\le2^{o(m)}$ deterministically. Restoring $2^{\lfloor mA_*\rfloor}$ and all uniform subexponential factors bounds each correction list by $2^{mA_*+o(m)}$. The root projection adds $2^N=2^{mA_*+O(1)}$ entries. These are worst-case guarantees.

## 8. Numerical certificate

Use the decimal inputs already specified. In (6) and §3 let $c=\log(3/2)$, so $1-c>f+9\cdot10^{-9}$. The §7 constants satisfy $g_*=0.22816609$, $\log Y_0>0.6229303509$, and the right sides for $b_0,b_1$ exceed $-0.0367153735,-0.1053812487$ respectively. We have
$$
 0.75095939902<W<0.75095939903,\quad
 0.37272938810<p_1<0.37272938811,\quad
 Q<q=0.684702234.
$$
The entropy term $tf\log(1+2^{-g_*y_1/(tf)})<0.02259170586$ and $L_*<0.01422533948$. Direct evaluation gives
$$
 J_*<0.98196414088,\quad
 1+tC_*-0.194g_*=0.97155130749,\quad 0.805+t=0.97527.
$$
With $\psi_0=0.981964142$ this certifies
$$
 (1+t)A_*-z(1+t+(\psi_0+100/K)/2)-(1-z)q
 >3.37\cdot10^{-8}>50/K. \tag{15}
$$

**Reproduction by rational arithmetic.** Values in the certificate columns are rounded conservatively. One calculation for both sections works with interval endpoints on a $10^{-35}$ lattice, enclosing every operation outward. For positive logarithm arguments reduce each endpoint by exact powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding $2w^{121}/(121(1-w^2))$ on the upper side by geometric comparison. Divide by the enclosure of $\ln 2$ and restore the power of two. For $2^x$ use $\exp(x\ln 2)$ at endpoints, reciprocating for negative arguments. For $0\le y\le8$ use the sum through degree 100 for $\exp y$, adding $2y^{101}/101!$ on the upper side since the subsequent ratio is below $1/2$. All needed nonnegative exponential arguments are in range. Use exact rationals for line intersections and (15). In §3.5 use the larger absolute derivative endpoint in (8). Use the exact integer endpoints of each decimal lattice operation before rounding for display. All positive-endpoint derivative bounds are below $2\cdot10^{-12}$ and the eight endpoint gaps exceed $10^{-6}$.

## 9. Complete protocol and bit charges

**Implementation and privacy.** Preprocess deterministically for the public length, with all tensor and slice dictionaries described above. Pack the two-bit cells contiguously on each server, discarding the original when done. The client regenerates public parameters, maps $i-1$ to its embedded pair, and constructs the two entire lists before receiving any reply. Send each count followed by that many absolute starting bit addresses. Encode each integer by a unary string of ones of its binary length, then zero, then that many binary digits, using one digit for zero. Each server returns the requested two-bit cells in order. The client knows their positions and sums the products with its private coefficients modulo 3. By (1), (3), (5) and the exact correction identity of §6.3 this residue is the requested bit for every choice of coins. The full-list fallback uses the same read convention.

There is one message and one reply per server. No private hints, setup coins, other server messages or earlier query state are used. Counts, order and repetitions are included in the one-side list laws proved above. Filters are public predicates on that side's data and degrees are public, so deterministic list assembly and encoding preserve those laws. At fixed $n,DB$ the server's entire setup and honest trace including addresses, values, intermediate computations and reply are deterministic functions of the local query and database. This proves exact one-server view privacy.

**Storage.** Per hidden path the dictionary size is $O(2^h)$ per side by §3. Store grids for starts in §§7.1–7.2, all multiples of $1/K$ in $[0,0.194]$, including the constant number of width and rotation histories. Fresh uses of the grids share the stored arrays. The suffix dictionaries use $O((K+1)2^N)$ cells independently of all support sets and degrees. For a layout, partition the array into $2^{D-k}$ slices by $b$. Use raw bucket entries on side 1 and bucket Walsh entries on side 2. In the tensor each layout costs
$$
 O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells per side, shared over slots, tags and difference lengths. The ordinary heavy slices, endpoint raw arrays and root Walsh transform fit this bound. The layout counts are absolute constants. With absolute addresses no retained auxiliary tables are required. Both the maximum and the sum of the two state sizes are $O(n)$ bits.

**Setup.** Transform whole arrays by binary Walsh butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting for each frequency interval. Each transform, permutation, padding or basis change takes polynomial bit work per cell. For tensor dictionaries operate along each coordinate factor for each fixed choice of the others. All slice and address maps, including label ranks and inverse ranks, can use transient arrays indexed by the pivot or its rank built during public generation. All persistent tables together cost $2^m\operatorname{poly}(m)$ bit work after public generation. In §2 the root construction takes $2^{6d+o(m)}$. In §3 the common coordinates take $2^{6d'+o(h)}\le2^{0.585h+o(h)}$ per split and the matrices $2^{2.43h+o(h)}$. In §6 we have $3r'\le1.25h$. The root degree tables can use block covers for each possible size $s$, reindexed to any $S$, and binomial counts without enumerating the suffix cube. They cost $2^{3\lceil N/16\rceil+o(m)}$ and after the §2 extension the remaining rows cost $2^{2h+o(m)}$. All public generation including finite tests fits $2^{0.68m+o(m)}$ since $3z=0.67854003$ and $2.43z/2<0.28$. Charging it to both servers gives $P=O(n^2)$.

**Client.** Charge the same public generation to the client. A crude $2^{4h+o(h)}$ allowance per root key suffices before suffix expansion. Here a key includes layout, $b$, slot, tag and bucket piece. Indeed constructing each hidden split uses at most $2^{h+o(h)}$ prefix masks by §§3.2–3.3, and at most $2^{\ell+h'+o(h)}$ initial guesses and tests. Every passing guess extends, with polynomial work per raw leaf since depth is bounded and each extension set is nonempty eventually. Raw lengths are at most $2^{h+o(h)}$. Compute real slots and flags forward by scanning the $2^\ell$ initial pivots and at most $2^\ell$ children per later prefix. Address and charge all records, including inactive ones. Precompute the §3.1 matrices once per parameter choice and index them by the guessed or actual profiles. Root slot assignments can scan $2^k$ candidates, and bucket terms can even be tested by looping over all $2^{r'+k}$ possibilities, with hidden-address scans of at most $2^{h+o(h)}$ per term. These estimates fit the allowance including grid repetitions. There are at most $2^{2d+o(m)}$ keys, so the total preliminary cost fits $2^{3zm+o(m)}$.

For list products skip empty factors. On side 1 enumerate the block-center product, intervals and subsets only for retained hidden and bucket entries. On side 2 enumerate exceptions as in §5, followed by the full-rank solutions in §6.2, for nonempty hidden lists. Those solutions always exist. Each product has polynomial initial overhead per key or preliminary tuple and polynomial work per emitted address, including phases, integer binomials, counters, random bits, addressing, temporary storage access, encoding and reconstruction. Every address uses $O(m+1)$ bits, including for intermediate arrays, and numerical operands have polynomial bit length. Thus $L\le2^{A_*m+o(m)}$.

**Communication, probes and online server work.** Each message uses $O(m+1)$ bits per address plus one count field of that order, and each reply costs two bits per entry. Every occurrence makes two persistent bit probes, including repetitions. The servers parse once, compute the two bit addresses, read and append the answer in polynomial bit work per entry, including counters and all transient reads and writes. They do no private-coefficient arithmetic. The sums across both servers satisfy $C,T,U\le2^{A_*m+o(m)}$. Finally $m=\lceil\log n\rceil+7$ and $\alpha-A_*=10^{-8}>0$ absorb all subexponential factors. Bounded fallback sizes are absorbed by constants. The six upper envelopes in claim order have exact indices $\alpha,1,\alpha,2,\alpha,\alpha$.
