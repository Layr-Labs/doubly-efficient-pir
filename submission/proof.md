# Two-server private retrieval with synchronized cancellation and a coupled projection

## 1. Result and conventions

Let $\alpha=386921/500000=0.773842$. For every integer $n\ge2$, static $n$-bit database and $i\in[n]$, the scheme below retrieves bit $i$ in one round from two noncolluding servers. It has perfect correctness on every random branch and perfect privacy of each server's complete view. The client has no setup hint or previous state. One uniform choice gives, in the worst case,
$$
 T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2).
$$
These are growth bounds with very large constants. There is no absolute constant probe claim.

**Context.** The finite-difference approach of Henzinger and Ragavan (EUROCRYPT 2026) provides historical context. Our direct source is our Yukon entry 70d19495-933a-42a4-8755-371f87cfd480 (0.774013), building on carni-ships' ee2eeb86 and the first-stage grouping traced there to 9b6fd716. We retain the selector, Walsh lists, triangular hidden pivot, interpolation and affine lift. We now synchronize the first interpolation degree across a family of differences so shifted raw reads cancel before transmission. This removes the need for restricted windows at the root. We use the same matrix for the root extension and part of the suffix mask, pricing the remaining raw filter by a biased bit count. We also balance the unknown coordinates of later hidden pivots by cyclic selection. All required arguments follow below.

Use binary spaces for indices and binary arithmetic for matrices and shifts. A binary vector also denotes its support, $|x|$ its weight. Write $\log=\log_2$, $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity at the ends, $I(x)=1-H((1+x)/2)$. All decimals are rational. Fix
$$
 K=10^{20},\quad M_{\rm in}=2^{32},\quad A_*=0.7738419,\quad z=1-A_*,\quad f=0.41503749.
$$
Use public lexicographic orders (first optimizer for ties), contiguous blocks longer first, binary integer encoding and fresh independent fair bits unless reuse is specified. All public choices are computed from the input length. Whenever a required dimension, count or finite construction test fails, use the public full-list protocol for that whole input size. The servers keep raw copies and return the whole database in order, the client takes its bit. Below we prove eventual success of all tests. Paths and tables have a fixed finite number of parameter choices even when very large.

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

## 3. Hidden private split with a triangular pivot

This section acts on an arbitrary array on $h$ bits and at a privately specified address. Use local primed dimensions for §2, with padded length $b'=h+7$, $d'=\lfloor eb'/2\rfloor$, $\ell=2d'$, and suffix $R_1$ of length $b'-\ell$. The depth $k$ is 3, 4 or 5. We use $0<e\le0.215$, with $e<0.068$ for $k=4$ and $e<0.038$ for $k=5$. All pivot blocks below fit, and $(k-1/2)e<0.54$.

### 3.1. First stage and classes

Use $M=M_{\rm in}$ layouts. For $0\le c'\le M$ set $\theta_{c'}=2c'/(5M)$. For each positive $c'$ use
$$
 V_{c'}^{\rm count}=\sum_{j=0}^{\lfloor\theta_{c'}d'\rfloor+\tau'}\binom{d'+\tau'}j,\qquad
 k_{c'}^{\rm req}=D'-\lceil\log V_{c'}^{\rm count}\rceil.
$$
All candidates are in the initial pool. Use for (2) the part of $\mathcal G_{a'}$ with weight at most $(1+\theta_{c'})d'$. These words add at most $\lfloor\theta_{c'}d'\rfloor+\tau'$ ones among at most $d'+\tau'$ positions, proving (2). Integer bit lengths suffice for the ceiling. The elementary bounds $2^{n H(j/n)}/(n+1)\le\binom nj\le2^{nH(j/n)}$ follow by considering a modal term in the binomial law of mean $j$. For $j\le n/2$ the partial sum up to $j$ is at most $2^{nH(j/n)}$ by the same weighted binomial expansion. Thus the retained dimension is
$$
 k_{c'}=(1-H(\theta_{c'}))d'+o(h)
$$
with positive leading fraction for every such class. Here and below all asymptotic errors are uniform over the fixed finite choices.

Apply (3) with a fresh uniform $D_0$ and public $G_1$. Put the first projection on **side 1**. For each nonzero-tag term take the first class $c'$ with $|p|\le(1+\theta_{c'})d'$, or the heavy class $M+1$ if none. The latter uses $k_{M+1}=0$. Use (4) in its own layout and write $u_1,X_1,S_1$ for the tag, known part and unknown set. For each $(b,\gamma)$ there are at most $s_{c'}$ such corrections, with $s_{c'}$ the cap from §2, or 1 on heavy. Assign them in order of $g$ to fixed slots. A real slot carries $(g^*,u_1^*)$ and suffix $X_1+y\mathbf1_{S_1}$. Other slots are inactive. We still schedule their projections. All reference words used for the same correction agree by (4), so each required term has one slot.

### 3.2. Later stages

At stage $j=2,\ldots,k$ let $n'=|R_{j-1}|$ and $m'=\ell-k_{c'}$ at stage 2, $\ell$ thereafter. In the current ordering rotate $R_{j-1}$ to start at position $\lfloor i n'/Q_0\rfloor$ for $0\le i<Q_0=2^{50}$, numbering from 0. Use the first $m'$ coordinates as $T_j$ and the rest as $R_j$. Put $P_2=(g,T_2)$, $P_j=T_j$ thereafter. A true continuation selects the first rotation minimizing $a=|S_{j-1}\cap T_j|$. For $s=|S_{j-1}|$,
$$
 a\le r_j(s)=\min\{s,\lfloor (m'/n'+1/Q_0)s\rfloor\}.
$$
Indeed the possible starts covering a given position form a cyclic interval of $m'$ integers. At most $\lceil Q_0 m'/n'\rceil$ rotation indices land there, by counting grid points on an arc. Average over all starts. Both sizes are independent of rotation history, with $|R_j|=b'-j\ell+k_{c'}$.

A prefix specifies class, $b,\gamma$, slot, previous pivots $q_2,\ldots,q_{j-1}$ and all rotation indices through the current one. Side 1 runs every prefix. Only the selected rotation of an actual incoming term is active. Use the slice with those fixed pivot values and its Walsh dictionary over $(P_j,R_j)$, shared over slots. From stage 3 on the first $k_{c'}$ coordinates of $q_2$ give the bucket coordinate of this slice. All coordinates, masks and shifts follow the indicated permutations.

At an active prefix the incoming point on $(P_j,R_j)$ is $X+Y$, with $X=X_{j-1}$ and $Y=y\mathbf1_{S_{j-1}}$ on the remaining original coordinates. At stage 2 prepend the true $g^*$ to $X$ and zeros to $Y$, outside the unknown set. Let $J(u_1,\ldots,u_\ell)=(0,u_1,\ldots,u_{\ell-1})$ denote the coordinate shift (arguments here are individual bits). Let $G_j$ be a public class-specific $|R_j|\times\ell$ matrix in the rotated order, shared over all prefixes. At every prefix sample an independent uniform vector $t$ on $(P_j,R_j)$. Use $w=t+Y$ on active prefixes and $w=t$ elsewhere. Form
$$
 L=I_\ell+\operatorname{diag}(w_P)J,\quad B=\operatorname{diag}(w_R)G_j,\quad A=BL^{-1}.
$$
The unit lower triangular matrix $L$ is always invertible. Side 1 lists the graph rows of (1) for $A$, with the coefficients there for $X+Y$ on active prefixes and zeros otherwise, multiplied by $(-1)^{j-1}$. Before this sign, the active projection sums over tags $u_j=u\in\mathbb F_2^\ell$ the evaluations at
$$
 X+Y+\binom{L}{B}u
 = X+\binom{u}{0}+\operatorname{diag}(t)\binom{J}{G_j}u
   +Y\mathbf1_{\{\binom{J}{G_j}u=0\}}. \tag{5}
$$
The zero test in the mask is coordinatewise. Indeed $L$ permutes pivot increments and $AL=B$. The zero tag cancels the incoming term. Every nonzero tag produces a different pivot $q_j$ and a new active continuation with
$$
 X_j=X_R+\operatorname{diag}(t_R)G_j u,\qquad
 S_j=S_{j-1}\cap R_j\cap\{i:(G_j u)_i=0\}.
$$
For a fixed active parent a pivot determines its tag as $L^{-1}(q_j+(X+Y)_P)$. Hence at most one real continuation enters a given next prefix. Descendants of inactive prefixes and zero tags are inactive. Raw leaves after stage $k$ get sign $(-1)^k$, cancelling all remaining non-target terms.

### 3.3. Raw enumeration and joint law

Side 2 uses the one raw embedded array. For each class and $(b,\gamma)$ and slot, guess every $u_1\ne0$ and $g$. For $c'>1$ keep only guesses with
$$
 |Z_t(b,g)+R(\gamma+u_1)|>(1+\theta_{c'-1})d',
$$
using the local §2 matrices (base on heavy). This includes the true choice by (4). Compute $X_1,S_1$ from the guess. At each later stage compute the minimizing rotation from the preceding guessed tags and public matrices, using only that rotation. Use the guessed $g$ when needed in $X$, loop over every $u=u_j\ne0$ and enumerate
$$
 q_j=X_P+u+\operatorname{diag}(t_P)Ju+\xi,\qquad
 \operatorname{supp}\xi\subseteq S_{j-1}\cap T_j\cap\{i:(Ju)_i=0\}.
$$
Index $T_j$ at its actual positions within $P_j$. Append the pivot, use the stated $X_j,S_j$ and recurse. Finally take all tails differing from $X_k$ only on $S_k$. Emit the underlying raw address with bucket coordinate from $q_2$, initial pivot $Z_t(b,q_{2,g})+R\gamma$ and the suffix obtained by undoing all rotations on $(q_{2,T_2},q_3,\ldots,q_k,\text{tail})$. Duplicates are retained. The client gives nonzero weight only to the branch from the true slot, true initial guess and actual remaining masked bits at each step. By (5) these guesses include every required leaf once on its own branch, proving the split on arbitrary input.

Given $y$, the first stage matrix is uniform because the two fresh matrices $D_0,E$ translate bijectively to $\Delta,E+\Delta M_{a'}$. At later stages, conditional on target and all earlier coins, the entire collection of $w$ at that stage is independent uniform, with the same law on inactive prefixes. Thus the joint side-1 list law is fixed. The full side-2 enumeration is a function only of public data, $(E,r,D_0)$ from (3) and the independent vectors $t$. Given $E,D_0$, the variable $r$ is uniform via $y$. This proves independence from the target for both whole lists without exposing flags or coefficients.

### 3.4. Exact counts and rates

At each later stage side 1 lists $s_{c'}2^{\ell-k_{c'}+(j-2)\ell}2^{b'-j\ell+k_{c'}}=s_{c'}2^{b'-\ell}$ entries per class per rotation history. The factor $Q_0^{j-1}$ is constant. Including stage 1 gives length $2^{(1-e)h+o(h)}$. For each fixed $u_1$, the map from $(b,g,\gamma)$ to the reference word in the public filter is a bijection over all $2d'$-bit words. Denote the number passing by $N_{c'}$. It is $2^\ell$ in the first class and at most $2^{\ell(1-I(\theta_{c'-1}))}$ thereafter by binomial symmetry. For given nonzero tags let $Z_j$ denote those positions in $T_j$ where $Ju_j$ is zero. The exact number of side-2 entries in the class is
$$
 s_{c'} N_{c'}\sum_{u_1,\ldots,u_k\ne0}
 2^{\sum_{j=2}^k|S_{j-1}\cap Z_j|+|S_k|}. \tag{6}
$$
Indeed all multiplicities at a given tag tuple are fixed independently of shifts and pivot guesses, since earlier tags determine the rotations and surviving sets. In the sum each tag is nonzero, $u_1$ has length $h'$ and the rest length $\ell$.

We choose matrices in stage order. For each class define dyadic tables on the possible counts by $F_{k+1}(s)=2^s$ and for $j=k,\ldots,2$ use
$$
 F_j(s)=2^{\ell+1}(3/2)^r\,\mathbb E F_{j+1}(\operatorname{Bin}(s-r,1/2)),\qquad r=r_j(s). \tag{7}
$$
Adjacent ratios $F_j(s+1)/F_j(s)$ lie in $[1,2]$. This holds at the final table. For the binomial mean the ratio on adding a trial lies in $[1,3/2]$ by conditioning on that trial. A unit increase in $s$ increases either $r$ or $s-r$ by one. Also replacing the actual $a$ by its upper bound $r$ only increases or preserves the right side, since losing a trial costs a factor at most $3/2$.

For fixed prior tags and matrices, average over independent uniform rows of $G_j$. At each nonzero $u_j$ the new count $|S_j|$ has law $\operatorname{Bin}(s-a,1/2)$. The pivot factor $2^{|S_{j-1}\cap Z_j|}$ depends only on the tag and previous support. Its sum over nonzero $u_j$ is at most $2^{\ell+1}(3/2)^a$, by enlarging just this sum to all tags. Indeed all coordinates of the shift $Ju_j$ except the first are independent fair bits for an unrestricted tag, and the first costs a factor at most 2. Thus the expected sum of the pivot factor times $F_{j+1}(|S_j|)$ over nonzero tags is at most $F_j(s)$. We never treat $G_j0$ as uniform.

First fix the common $G_1$ bit by bit, minimizing the conditional mean of the sum over classes and nonzero $u_1$ of $s_{c'}N_{c'}F_2(|S_1|)$. Initially $|S_1|\sim\operatorname{Bin}(b'-\ell,1/2)$. At each subsequent stage replace every current $F_j$ by the sum just described, retaining all earlier factors. The mean over the new matrices does not exceed the current value. Fix their bits by the same minimum-conditional-mean rule. Earlier tags and matrices determine the active rotations for each summand. Given a partially fixed current matrix and nonzero tag, the number of zeros among relevant rows is a fixed count plus a binomial count from rows having any relevant bit unfixed. Therefore these means use polynomially many operations per tuple on polynomial-bit dyadics. The tables themselves have polynomial size and bit lengths by (7) and fixed depth. Work is $2^{h'+(k-1)\ell+o(h)}\le2^{0.54h+o(h)}$. The final value is the sum of (6) and bounds the actual raw lengths for every query.

Let $\phi(x)=\log((1+2^x)/2)$ and $c_j=\log(1+2^{-j})$. With $a_{k+1}=1$ set $a_j=(m'/n')c_1+(1-m'/n')\phi(a_{j+1})$ backwards for the stage sizes above. Since $0\le\phi(a_{j+1})\le c_1$, (7) implies
$$
 \log F_j(s)\le(k-j+1)(\ell+1+b'/Q_0)+a_j s.
$$
Indeed averaging an exponential over fair bits replaces its rate by $\phi$ and rounding the rotation proportion upward by at most $1/Q_0$ adds at most $b'/Q_0$. The first binomial average then contributes $(b'-\ell)\phi(a_2)$ to the log besides the displayed overhead.

Write $\rho=1-H(\theta_{c'})$ on a bucket, zero on heavy. In the limit the preceding contribution per $h$ is $T_k(e,\rho)$ given by the following recurrence. Start with $n_0=1-ke+e\rho/2$, $v=n_0 c_1$. For $j=k,\ldots,2$ take $u=e$ unless $j=2$, when $u=e-e\rho/2$. Update
$$
 n_0\gets n_0+u,\qquad v\gets n_0\phi((v+uc_1)/n_0)
$$
in this order and return $v$. This follows by starting with tail length times $\phi(1)$ and successively merging each pivot in the formula for $a_j$. At the end $n_0=1-e$. Including $N_{c'}$, the $u_1$ count, the stage overheads and the polynomial slots, the exponent per $h$ is at most
$$
 (k+1/2)e-e I(\theta_{c'-1})+T_k(e,\rho)+k/Q_0+o(1).
$$

For fixed $k$ use the tabulated upper limit $E$ for $e$. The function $T_k$ is separately convex in $e$ and $\rho$. With either fixed all lengths are affine in the other. The map $(n,v)\mapsto n\phi(v/n)$ for $n>0$ is convex by Jensen with weights proportional to the lengths and nondecreasing in $v$, proving the induction. Also $T_k(0,\rho)=c_k$ since $\phi(c_j)=c_{j+1}$. Put $f_i=T_k(E,i)$ for $i=0,1$ and $\gamma_k=(f_0-f_1)/E>0$. Secants in $e$ then $\rho$ give
$$
 T_k(e,\rho)\le c_k+e((f_0-c_k)/E-\gamma_k\rho).
$$
Thus the saving to subtract from the slope $k+1/2+(f_0-c_k)/E$ is $I(\theta_{c'-1})+\gamma_k\rho$. On bucket classes use $F_k^*(x)=I(x)+\gamma_k(1-H(x))$. By convexity and $0\le I'(x)=\tfrac12\log((1+x)/(1-x))<1$ on $[0,2/5]$ the saving is at least
$$
 F_k^*(x_k)-|(F_k^*)'(x_k)|-2/(5M_{\rm in}),\quad
 (F_k^*)'(x_k)=I'(x_k)-\gamma_k\log((1-x_k)/x_k). \tag{8}
$$
Use the tangent at $x_k$ evaluated at $\theta_{c'}$, at distance at most one. On heavy $I(2/5)>0.118$ suffices. The table certifies $C_k>c_k+k/Q_0$ and $D_k$ greater than the required slope using (8), with conservative enclosures as in §8.

~~~
k E x_k C_k D_k c_upper f0_upper f1_upper gamma_lower derivative_upper saving_lower required_slope_upper
3 0.215 0.136295042832 0.169925002 3.432772839 0.1699250014424 0.1651570815799 0.1491872017155 0.0742785109972 0.0000000000004 0.0450507912974 3.4327728372492
4 0.068 0.172452803613 0.087462842 4.652899573 0.0874628412504 0.1018692180655 0.0943165557610 0.1110685633004 0.0000000000014 0.0589589117206 4.6528995708541
5 0.038 0.187420959460 0.044394120 5.802960117 0.0443941193585 0.0583686242527 0.0534552653669 0.1292989180464 0.0000000000007 0.0647900140933 5.8029601147014
~~~

Thus the two lists can be bounded using $(1-e,B(e))$, where
$$
 B(e)=\min_{k=3,4,5}(C_k+D_ke).
$$
Take the minimizing depth with the smaller one in a tie. The exact intersections in increasing order are $s_1=21534361/575030272<0.038$ and $s_2=41231080/610063367<0.068$. The minimizing depth goes from 5 to 4 to 3, $B(0.215)=0.907971162385$, and each slope is between 3 and 6.

### 3.5. Path to use in a correction

For a fixed start $e_0\in[0,0.215)$ put grid points at $e_0$ and the larger members of $\{s_1,s_2,0.215\}$. Subdivide each resulting interval into $K$ equal steps. Between the raw endpoints of §1 use independent splits at each positive grid point, including subdivisions. For two consecutive positive points, each difference piece has list rates at most $(1-e,B(e))$ plus $10/K$ in each component using the left point $e$. This follows by concatenation and continuity of $B$. On the first piece, these rates at $e_0$ apply to the first actual split operands. The additional initial raw operand will be treated separately in §7. If $e_0=0$ the first positive split is at distance at most $1/K$. The last piece uses $(0.785,1)$. All rates allow a uniform additional $o(1)$ from rounding and polynomial factors. Dictionaries for this path have $O(2^h)$ entries per side. Each fixed stage and layout is a full transformed array or its partition into slices, shared over slots. The numbers of grid points, classes and stages are constants.

## 4. Root projection and classification

Set $l=\lceil\log n\rceil$ and zero-pad to $2^l$ cells, using the binary address $i-1$. In §2 take $m=l+7$, $d=\lfloor zm/2\rfloor$, $N=m-2d$ and use its $h,D$. The root table in §8 lists cutoffs $\theta$ in increasing order. The first class is light with $|p|\le(1+\theta)d$. Middle classes have $(1+\theta_-)d<|p|\le(1+\theta)d$ where $\theta_-$ is the previous cutoff. The last class, heavy, takes all $|p|>(1+\theta_-)d$ without upper cutoff. Its displayed $0.5$ is a sentinel.

Use one layout per non-heavy row. For a row request dimension $\lfloor\rho h\rfloor$ and take for $\mathcal S_{a,t}$ the words of $\mathcal G_a$ of weight at most $(1+\theta)d$. They add at most $\lfloor\theta d\rfloor+\tau$ ones among at most $d+\tau$ possible places. Thus their log count is at most $H(\theta)d+o(d)$, proving (2) eventually by $\rho<1-H(\theta)$ in §8. The retained dimension is $k=\rho h-O(\log d)$. Heavy uses $k=\rho=0$. Use the full candidate slab before choosing $R$.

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

For fixed support set $S$ of size $s$ on the $N$ coordinates, the first side uses a shift $w$ and the second uses $Y$ supported on $S$. The target is $e_{w+Y}$. Use the row parameters $0<\lambda,\eta<1/2$.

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

**Prices.** Let $R_s(j)$ be the exact first length, counting repetitions. Let $F_s(j)$ be the maximum second length over integers $0\le a\le\lfloor\lambda s\rfloor$. Both are computable by polynomially many binomial operations after the cover counts are known. For the latter sum $\binom a{k'}\binom{N-a}{w'-k'}$ over exceptional pairs $(w',k')$ of total weight and intersection. This also permits enumeration using the two corresponding subsets in polynomial time per entry plus polynomial setup per list. For row parameters $0<t<1,0<v<4$ define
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

At a non-heavy layout of dimension $k$ put $r'=\lfloor\nu h\rfloor$. Choose binary $k\times r'$ matrices $P,H_0$ with first $j$ columns $P_j,H_j$. Let $Z_0$ count nonzero $v'\in\mathbb F_2^{r'}$ with no coordinate satisfying $(Pv')_s=0$ and $(H_0v')_s=1$. Put
$$
 W_j=\sum_{0\ne v'\in\mathbb F_2^j}2^{k-|P_jv'|}.
$$
Independent uniform rows have $\mathbb E Z_0=(2^{r'}-1)(3/4)^k$ and $\mathbb E W_j=(2^j-1)(3/2)^k$. By §8, $\nu=f\rho<\log(4/3)\rho$, so the former is $o(1)$. Greedily fix row pairs minimizing the conditional mean of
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

## 7. Synchronized cancellation and weighted list prices

### 7.1. Which shifted reads disappear

In the root table set $\nu=f\rho$ and write $e=e_*$ for the top path start of this row. On light $e=0$. For bucket difference $j$ set
$$
 \Delta_j=\nu-j/h\ge0,\qquad d_j=\max(0,e-\Delta_j),\qquad
 \widehat d_j=\min(e,\lceil K d_j\rceil/K).
$$
Start its hidden path at $\widehat d_j$. This rounding increases $d_j$ by at most $1/K$, and gives at most $K+2$ different starts per row even as $h$ grows. On every non-light row choose the **same suffix degree** on the first hidden difference for the top and for all bucket differences at each $s=|S|$. The covers, tie rule and weight intervals are identical. Other degrees, and all of light's degrees, can be chosen separately.

Here is the precise deletion this permits. Each path has first hidden difference $e_\gamma-A$ on side 1 for its own first split operand $A$. In a non-light slot, the part of these first differences coming solely from $e_\gamma$ on that side at fixed frequency is, up to the overall sign,
$$
 2^{-N}P_\beta\, e_\gamma\otimes
 \left(F_{r',\beta}+\sum_{j=1}^{r'}(F_{j-1,\beta}-F_{j,\beta})\right)\otimes\chi_\beta.
$$
Indeed $P_\beta$ is now the same throughout this expression, including when zero. Every nonzero vector of the top has a last one at a unique $j$. Its term is cancelled by the negative at that $j$ because the lift uses common column prefixes and hence identical $q,w$. Remove the shifted initial raw sublists of the top and the entire initial raw operands of the bucket differences. This retains the unshifted $v'=0$ operand. Leave all $-A$ terms and all second-side representations in place. The hidden splits themselves need not coincide. This deletion is by public sublist position before any products are formed. It is exact for every active slot and also on dummies.

### 7.2. Filtering the unshifted operand

On non-light rows let $x=\theta_-$ and $\delta_u=Ru$. For the remaining top initial raw operand on side 1 keep a candidate $\gamma'$ at bucket coordinate $q$ only if
$$
 K'=Z_t(b,q)+R\gamma',\qquad d-\tau\le|K'|\le d,\qquad
 |K'+\delta_u|>(1+x)d. \tag{12}
$$
For the only contributing unshifted pair $q=g,\gamma'=\gamma$ the last test is the class condition. If the slab test fails then **every** suffix cell at that pivot is zero in the root embedding. This deletion is valid on the embedded input by zero padding, with no assumption on the original data. The local filter only uses public data and a candidate address. Together with §6.3 this proves correctness and privacy of the modified products.

Write $N_x(\delta)$ for the number of all $2d$-bit words satisfying both tests of (12) at displacement $\delta$. It is computable by polynomially many binomial operations, summing over the two counts of ones on and off the support of $\delta$. It only depends on $|\delta|$. Use the dyadic multiplier
$$
 Z_x(\delta)=1+2^{\lceil de\rceil-2d}N_x(\delta)
$$
on non-light, and multiplier 1 on light. At fixed $u$, $(b,q,\gamma')\mapsto K'$ is bijective. Thus the surviving first raw count, before polynomial slot repetitions, is at most
$$
 Z_x(Ru)\,2^{D+(1-e)h+o(h)}
$$
since $2d=D+h$ and $h=d+o(d)$. This estimate needs no pointwise upper bound on $Z_x$ other than its definition.

### 7.3. Assigning public rates

Strip off the common $2^D$ at fixed $u$ and overcharge both lists of every piece by the row multiplier, which is at least one. A piece specifies row, bucket piece and hidden path difference. Rates below are before a common addition of $20/K$ in each component, and allow $o(h)$ in log size.

For an ordinary hidden pair $(a,b')=(1-w,B(w))$ or final $(0.785,1)$ from §3.5, use
$$
 (a,b'-\nu)\text{ on top},\qquad (a-\Delta_j,b'+\Delta_j-\nu)\text{ on difference }j.
$$
Indeed there are $2^{D-k}$ buckets. On top the first lift costs $2^k+W_{r'}\le2^{k+o(h)}$ and the second $2^{k-r'}$ per frequency. On differences $W_j\le2^{k-\Delta_j h+o(h)}$ because $f<\log(4/3)$, and the second cost is $3\cdot 2^{k-j}$. On light the initial raw read fits these ordinary rates without any filtering, since its start is zero. Negative individual adjusted rates are harmless with the common factor.

For the synchronized first pieces on non-light instead use the **common** pair $(1-e,B(e)-\nu)$. On top this covers the raw operand by §7.2 and the first actual split by §3.5. For difference $j$ only its first actual split operands remain. They fit because
$$
 1-d_j-\Delta_j\le1-e,\qquad B(d_j)+\Delta_j\le B(e).
$$
The second inequality follows from slope at least 3 if $\Delta_j\le e$. Otherwise $d_j=0$ and $\Delta_j\le\nu<0.14<3e$ by §8. Rounding the start costs at most $6/K$ beyond the $10/K$ of §3.5. This proves componentwise domination for using exactly one common degree.

For any ordinary difference with $w\ge\widehat d_j$, put $w'=\max(w,e)$. Then $w'-w\le\Delta_j$ and for $0<t<1$,
$$
 1-w-\Delta_j+t(B(w)+\Delta_j-\nu)
 \le 1-w'+t(B(w')-\nu)+(1-t)(w'-w-\Delta_j)
 \le 1-w'+t(B(w')-\nu).
$$
Here the lower slope bound of 1 already suffices. The analogous final pair differs from the top by $-(1-t)\Delta_j$ in this weighted sum. Hence only the top envelope on $[e,0.215]$ and its final pair require numerical tests.

### 7.4. Public degree choice and deterministic price

Let $(a_i,b_i)$ be the assigned rates including $20/K$. By the product construction the two list charges of piece $i$ at fixed $u$ are bounded respectively by
$$
 Z_x(Ru)\, 2^{D+h a_i+o(h)}R_s(j_s),\qquad Z_x(Ru)\,2^{D+h b_i+o(h)}F_s(j_s).
$$
These bounds include all buckets and polynomially many slot copies for the row. Here and below use multiplier 1 on light.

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

In particular synchronized pieces receive the same degree by the common rates and the public tie rule. Denote the exact minimum by $D_{i,s}$. In §2.1 take as cost
$$
 \mathcal P=2^D\sum_{u\ne0}\sum_i Z_{x_i}(Ru)D_{i,N-|Gu|},
$$
with $x_i$ the preceding cutoff of the corresponding row when applicable. It depends on the tag through just $|Ru|$ and $|G'u|$. The public tables use the stated rates, $r'=\lfloor\nu h\rfloor$ and planned path starts, all fixed before $R$ is constructed. They need no chosen label, bucket direction or actual retained dimension. The $O(\log d)$ loss in dimension is already allowed by the $o(h)$ errors. The only growing piece count factor is $O(h+1)$ from bucket differences, so all piece counts are polynomial in $m$.

Write $W=(V+t B)/(1+t)$ with the §5 suffix parameters, $p_1=1/(1+2^W)$ and
$$
 Q(t,v,\lambda,\eta)=t\log M_0+(1+t)\log((1+2^W)/2).
$$
Before fixing the matrices, for each nonzero tag the vector $Gu$ consists of independent fair bits with $Ru$ occupying its first $2d$ positions. Multiplying their joint probabilities by $2^{Ws}$ where $s=N-|Gu|$ and normalizing makes the bits independent with probability $p_1$ of a one. Hence
$$
 \mathbb E[2^{Ws}Z_x(Ru)]
 =((1+2^W)/2)^N\mathbb E_{p_1}[Z_x(Ru)].
$$

To bound the latter expectation fix any word $K'$ in the actual slab. It has $d+o(d)$ ones and $d+o(d)$ zeros. For the table's $Y_0>1$ on this row set $y_0=\sqrt{Y_0}$. The biased expectation of $y_0^{2|K'+Ru|-2d}$ is
$$
 \left(((1-p_1)y_0+p_1/y_0)(p_1 y_0+(1-p_1)/y_0)\right)^d2^{o(d)}
 =\left(1+p_1(1-p_1)(Y_0+1/Y_0-2)\right)^d2^{o(d)}.
$$
The final test in (12) requires this random variable to exceed $Y_0^{xd}$. By Markov and summing over at most $2^{2d}$ words, $\mathbb E_{p_1}[Z_x(Ru)]\le2^{o(d)}$ provided
$$
 e < x\log Y_0-\log(1+p_1(1-p_1)(Y_0+1/Y_0-2)).
$$
This is the joint-weight check of §8. Dependence of the actual embedding on $R$ is harmless here because the count is over the entire candidate slab. Light needs no test.

Since $D+h=2d$, the log of the contribution of each piece to $\mu=\mathbb E\mathcal P$ is consequently at most
$$
 \frac{2d(1+t)+h(a_i+t b_i)+NQ-m(1+t)A_*}{1+t}
 +2vN/K+o(m). \tag{14}
$$
Section 8 bounds this by $o(m)$ since $2d/m\to z$, $h/m\to z/2$, $N/m\to 1-z$ and $2v(1+t)<16<50$. Summing gives $\mu\le2^{o(m)}$.

For the greedy choices in §2.1 the conditional means are exact. For each $u$, if an unchosen column of $R$ has a nonzero coefficient in $u$, then $Ru$ is uniform, otherwise it is known. The independent $G'u$ is still uniform. Sum by the two weights using binomial counts. The additional work for the $R$ choices is at most $2^{2d+h+o(m)}$, testing all columns and summing over tags. After choosing $R$, fix $G'$ row by row minimizing the conditional mean of $\mathcal P$. The remaining rows add a binomial count to the fixed weight. This costs $2^{2h+o(m)}$ bit operations. The tables and sums are dyadics of polynomial bit length with a single common normalization for §2.1. Thus $\mathcal P\le32(1+\mu)\le2^{o(m)}$ deterministically. Restoring $2^{\lfloor mA_*\rfloor}$ and all uniform subexponential factors bounds each correction list by $2^{m A_*+o(m)}$. The root projection adds $2^N=2^{mA_*+O(1)}$ entries. This is worst case for the fixed public matrices.

## 8. Finite certificate

Row 0 is light and row 45 heavy. Rows 1 through 44 are middle. Set $\nu=f\rho$. The following comparisons use the table, §3 and the constants in §1.

* $f<1-\log(3/2)$ by more than $9\cdot10^{-9}$. Cutoffs increase strictly to the sentinel. On the 45 bucket rows $0<\rho<0.33$ and $1-H(\theta)-\rho>3\cdot10^{-8}$. Heavy has $\rho=0$. Thus $\nu<0.14$.
* Light uses $e_*=0$, $Y_0=1$. Every other row has $0.048<e_*<0.215$, $Y_0>1$, with the positive joint-weight gap computed using the preceding cutoff, and $B(e_*)-B(0)>\nu$. For every row $0<t<1$, $0<v<4$, $0<\lambda,\eta<1/2$ and $q>Q$.
* Form the ordered list of $e_*$ followed by those of $s_1,s_2,0.215$ strictly larger than $e_*$. Use $(a,b')=(1-w,B(w))$ at each $w$ in the list and also test $(0.785,1)$. For $\psi=a+t(b'-\nu)+100/K$ compute
$$
 \mathcal D=(1+t)A_*-z(1+t+\psi/2)-(1-z)q. \tag{15}
$$
Every one of 180 comparisons gives $\mathcal D>50/K$. Affineness between breakpoints and §7.3 cover all intermediate and difference pieces. The $100/K$ absorbs both grid allowances, so these tests give the bound used in (14).

The last four columns are lower bounds for the joint-weight gap of §7.4 (omitted on light), $q-Q$, the row minimum of (15), and a minimizing test. T followed by a zero-based list position identifies a test, with T4 for the final pair.

~~~
id theta rho e_* Y_0 t v lambda eta q joint_low gap_low min_low test
0 0.1777986 0.324762526 0 1 0.19811 2.57388541 0.4653508631 0.2122124237 0.7036289398 - 0.000000004027 0.000000242096 T1
1 0.1850016 0.309102675 0.048872861 1.4666165 0.18473 2.6289590766 0.4665103171 0.2114590124 0.6944664944 0.000000030004 0.000000004035 0.000000238639 T0
2 0.1888443 0.300952414 0.05298202 1.49056748 0.17989 2.6498783015 0.4669469426 0.2111604234 0.6911819069 0.000000030564 0.000000004015 0.000000238414 T0
3 0.1912871 0.295843748 0.055246186 1.50356309 0.1772 2.6617511389 0.4671937694 0.2109879341 0.6893634175 0.000000030462 0.000000004042 0.000000238982 T0
4 0.1930005 0.292293726 0.056711634 1.51190434 0.17546 2.6695278451 0.4673550455 0.2108737705 0.688189857 0.000000030797 0.000000004049 0.000000238456 T0
5 0.1942825 0.289655324 0.057751625 1.51779209 0.17423 2.6750720431 0.467469829 0.2107918099 0.6873615662 0.000000030311 0.000000004035 0.000000237591 T0
6 0.1952872 0.287598206 0.058536588 1.52222061 0.17328 2.6793811058 0.4675589285 0.2107277809 0.6867225676 0.000000030863 0.000000004017 0.000000237770 T0
7 0.1961029 0.285934883 0.059155607 1.52570254 0.17254 2.6827540957 0.4676286033 0.2106774614 0.686225269 0.000000030289 0.000000004097 0.000000237705 T0
8 0.196784 0.284550693 0.059660803 1.52853829 0.17193 2.6855454631 0.4676862174 0.2106356862 0.6858156292 0.000000030624 0.000000004022 0.000000237968 T0
9 0.197366 0.283371258 0.060084377 1.53091151 0.17142 2.6878868636 0.4677345117 0.2106005528 0.6854733492 0.000000030321 0.000000004075 0.000000237819 T0
10 0.1978731 0.282346124 0.060447504 1.53294255 0.17099 2.6898664195 0.4677753193 0.2105707831 0.6851849059 0.000000030167 0.000000004021 0.000000237583 T0
11 0.1983224 0.28143979 0.060765018 1.53471702 0.1706 2.6916661514 0.4678124014 0.2105436655 0.6849234102 0.000000030096 0.000000004052 0.000000237455 T0
12 0.1987264 0.280626399 0.061047009 1.53629081 0.17026 2.6932385166 0.4678447844 0.2105199329 0.6846955294 0.000000030074 0.000000004037 0.000000237231 T0
13 0.1990945 0.279886575 0.061301088 1.53770702 0.16996 2.6946285134 0.4678734001 0.2104989214 0.6844945277 0.000000030683 0.000000004010 0.000000236537 T0
14 0.1994338 0.279205721 0.061533154 1.53899973 0.16968 2.6959280639 0.4679001443 0.2104792502 0.6843069851 0.000000030110 0.000000004019 0.000000237457 T0
15 0.1997501 0.278571956 0.061747375 1.54019154 0.16943 2.697090194 0.4679240526 0.2104616373 0.6841395845 0.000000030615 0.000000004022 0.000000236289 T0
16 0.2000478 0.277976285 0.061947633 1.54130583 0.16918 2.6982540434 0.4679479888 0.2104439774 0.6839722294 0.000000030129 0.000000004046 0.000000237574 T0
17 0.2003308 0.277410768 0.062136363 1.54235489 0.16895 2.6993263077 0.4679700348 0.2104276889 0.6838183029 0.000000030644 0.000000004052 0.000000236433 T0
18 0.2006022 0.276869108 0.062316072 1.54335321 0.16873 2.700353321 0.4679911445 0.2104120713 0.6836711049 0.000000030554 0.000000004010 0.000000236014 T0
19 0.2008646 0.276346041 0.062488539 1.54430999 0.16853 2.7012881342 0.468010354 0.2103978416 0.6835373193 0.000000030238 0.000000004083 0.000000237213 T0
20 0.2011205 0.275836527 0.062655606 1.54523665 0.16833 2.7022240591 0.4680295815 0.2103835817 0.6834035628 0.000000030700 0.000000004040 0.000000236709 T0
21 0.201372 0.275336347 0.062818823 1.5461417 0.16813 2.7031610984 0.468048827 0.2103692913 0.6832698356 0.000000030312 0.000000004054 0.000000237129 T0
22 0.2016212 0.2748413 0.062979248 1.54702972 0.16795 2.7040053887 0.4680661634 0.2103564039 0.6831495061 0.000000030643 0.000000004024 0.000000236138 T0
23 0.2018699 0.274347802 0.063138686 1.54791312 0.16775 2.7049445524 0.4680854432 0.2103420554 0.6830158345 0.000000030587 0.000000004010 0.000000237303 T0
24 0.2021201 0.273851886 0.063298146 1.54879678 0.16754 2.7059318818 0.4681057065 0.2103269566 0.6828755109 0.000000030238 0.000000004026 0.000000236997 T0
25 0.2023738 0.273349604 0.063458518 1.54968365 0.16735 2.706826248 0.4681240572 0.2103132665 0.6827485793 0.000000030952 0.000000004016 0.000000235937 T0
26 0.2026329 0.272837226 0.063621196 1.55058195 0.16717 2.7076744806 0.4681414572 0.2103002713 0.6826283528 0.000000030283 0.000000004050 0.000000237197 T0
27 0.2028997 0.272310246 0.063788015 1.55150487 0.16695 2.7087124518 0.4681627439 0.2102843543 0.6824814416 0.000000030031 0.000000004066 0.000000237180 T0
28 0.2031767 0.271763792 0.0639597 1.55245246 0.16675 2.7096572508 0.4681821145 0.2102698517 0.6823479168 0.000000030810 0.000000004033 0.000000236618 T0
29 0.2034667 0.271192424 0.064138489 1.55344007 0.16652 2.7107451729 0.4682044133 0.2102531353 0.6821943997 0.000000030814 0.000000004021 0.000000236128 T0
30 0.2037729 0.270589951 0.064325564 1.55447082 0.16631 2.7117398074 0.4682247942 0.2102378364 0.682054266 0.000000030137 0.000000004062 0.000000236830 T0
31 0.2040993 0.269948651 0.064523759 1.55556392 0.16606 2.712925536 0.4682490835 0.2102195786 0.6818874825 0.000000030746 0.000000004045 0.000000235882 T0
32 0.2044506 0.269259486 0.064735303 1.55672939 0.1658 2.7141605902 0.4682743748 0.2102005383 0.6817140766 0.000000030770 0.000000004029 0.000000235556 T0
33 0.2048326 0.268511337 0.064963398 1.5579851 0.16552 2.7154928177 0.4683016463 0.210179974 0.6815273877 0.000000030033 0.000000004061 0.000000236321 T0
34 0.2052528 0.267689865 0.06521185 1.55935148 0.16522 2.7169227085 0.4683309059 0.2101578719 0.6813274282 0.000000030597 0.000000004049 0.000000235867 T0
35 0.2057207 0.26677698 0.06548547 1.56085363 0.16491 2.7184029935 0.4683611845 0.210134958 0.6811208734 0.000000030016 0.000000004013 0.000000236665 T0
36 0.206249 0.265748576 0.065791315 1.56253331 0.16453 2.720221338 0.4683983608 0.2101067655 0.6808677745 0.000000030978 0.000000004020 0.000000236352 T0
37 0.2068548 0.264572335 0.066137564 1.56443288 0.1641 2.7222840105 0.4684405097 0.2100747238 0.6805815025 0.000000030901 0.000000004018 0.000000235490 T0
38 0.2075617 0.263203875 0.066535755 1.5666145 0.16361 2.7246410963 0.4684886448 0.2100380294 0.6802554534 0.000000030238 0.000000004060 0.000000235736 T0
39 0.2084036 0.261579791 0.067001846 1.56916373 0.16305 2.7273435656 0.468543794 0.2099958541 0.6798830451 0.000000030683 0.000000004035 0.000000235332 T0
40 0.2094307 0.259606836 0.067559515 1.57221031 0.16236 2.7306861802 0.4686119484 0.2099435349 0.6794245074 0.000000030009 0.000000004028 0.000000235176 T0
41 0.2117443 0.255196267 0.068250422 1.5760131 0.16099 2.7373652419 0.4687479374 0.2098384852 0.6785151368 0.000000030060 0.000000004104 0.000000235498 T0
42 0.2172778 0.244834367 0.069804289 1.58445742 0.15908 2.7467722776 0.468939027 0.2096893832 0.6772496928 0.000000030135 0.000000004059 0.000000235351 T0
43 0.232084 0.218373438 0.073598533 1.6049249 0.15438 2.7704089414 0.4694168458 0.209308852 0.6741476365 0.000000030421 0.000000004049 0.000000234525 T0
44 0.287941 0.133953343 0.084300833 1.66168074 0.14085 2.8426775902 0.4708562451 0.2080938211 0.665314707 0.000000030863 0.000000004022 0.000000231966 T0
45 0.5 0 0.131600119 1.90014343 0.10105 3.1036453742 0.4757525308 0.2030961704 0.6402462263 0.000000030353 0.000000004070 0.002276365126 T0
~~~

**Reproduction by rational arithmetic.** Values in the certificate columns are rounded conservatively. One calculation for both tables works with interval endpoints on a $10^{-35}$ lattice, enclosing every operation outward. For positive logarithm arguments reduce each endpoint by exact powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding $2w^{121}/(121(1-w^2))$ on the upper side by geometric comparison. Divide by the enclosure of $\ln 2$ and restore the power of two. For $2^x$ use $\exp(x\ln 2)$ at endpoints, reciprocating for negative arguments. For $0\le y\le8$ use the sum through degree 100 for $\exp y$, adding $2y^{101}/101!$ on the upper side since the subsequent ratio is below $1/2$. All needed nonnegative exponential arguments are in range. Use exact rationals for line intersections and (15). In §3.4 use the larger absolute derivative endpoint in (8). The largest absolute derivative bound printed is $1.4\cdot10^{-12}$. Before rounding for display the interval lower endpoints for the margins exceed $3\cdot10^{-8}$ for the joint-weight check, $4.010\cdot10^{-9}$ for $q-Q$ and $2.31966\cdot10^{-7}$ for (15).

## 9. Complete protocol and bit charges

**Implementation and privacy.** Preprocess deterministically for the public length, with all tensor and slice dictionaries described above. Pack the two-bit cells contiguously on each server, discarding the original when done. The client regenerates public parameters, maps $i-1$ to its embedded pair, and constructs the two entire lists before receiving any reply. Send each count followed by that many absolute starting bit addresses. Encode each integer by a unary string of ones of its binary length, then zero, then that many binary digits, using one digit for zero. Each server returns the requested two-bit cells in order. The client knows their positions and sums the products with its private coefficients modulo 3. By (1), (3), (5) and the exact correction identity of §6.3 this residue is the requested bit for every choice of coins. The full-list fallback uses the same read convention.

There is one message and one reply per server. No private hints, setup coins, other server messages or earlier query state are used. Counts, order and repetitions are included in the one-side list laws proved above. Filters are public predicates on that side's data and degrees are public, so deterministic list assembly and encoding preserve those laws. At fixed $n,DB$ the server's entire setup and honest trace including addresses, values, intermediate computations and reply are deterministic functions of the local query and database. This proves exact one-server view privacy.

**Storage.** Per hidden path the dictionary size is $O(2^h)$ per side by §3. Store grids for all starts in §7.1, at most $K+2$ per row, with the constant number of rotation histories. Fresh uses of the grids share the stored arrays. The suffix dictionaries use $O((K+1)2^N)$ cells independently of all support sets and degrees. For a layout, partition the array into $2^{D-k}$ slices by $b$. Use raw bucket entries on side 1 and bucket Walsh entries on side 2. In the tensor each layout costs
$$
 O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells per side, shared over slots, tags and difference lengths. The ordinary heavy slices, endpoint raw arrays and root Walsh transform fit this bound. The layout counts are absolute constants. With absolute addresses no retained auxiliary tables are required. Both the maximum and the sum of the two state sizes are $O(n)$ bits.

**Setup.** Transform whole arrays by binary Walsh butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting for each frequency interval. Each transform, permutation, padding or basis change takes polynomial bit work per cell. For tensor dictionaries operate along each coordinate factor for each fixed choice of the others. All slice and address maps, including label ranks and inverse ranks, can use transient arrays indexed by the pivot or its rank built during public generation. All persistent tables together cost $2^m\operatorname{poly}(m)$ bit work after public generation. In §2 the root construction takes $2^{6d+o(m)}$. In §3 the common coordinates take $2^{6d'+o(h)}\le2^{0.645h+o(h)}$ per split and the matrices $2^{0.54h+o(h)}$. In §6 we have $3r'\le0.42h$. The root degree tables can use block covers for each possible size $s$, reindexed to any $S$, and binomial counts without enumerating the suffix cube. They cost $2^{3\lceil N/16\rceil+o(m)}$ and after the §2 extension the remaining rows cost $2^{2h+o(m)}$. All public generation including finite tests fits $2^{0.68m+o(m)}$ since $3z=0.6784743$. Charging it to both servers gives $P=O(n^2)$.

**Client.** Charge the same public generation to the client. A crude $2^{4h+o(h)}$ allowance per root key suffices before suffix expansion. Here a key includes layout, $b$, slot, tag and bucket piece. Indeed constructing each hidden split uses at most $2^{h+o(h)}$ prefix masks by §3.2, and at most $2^{\ell+h'+o(h)}$ initial guesses and tests. Every passing guess extends, with polynomial work per raw leaf since depth is bounded and each extension set is nonempty eventually. Raw lengths are at most $2^{h+o(h)}$. True prefixes and flags can be computed in forward order, and coefficients attached during enumeration. Root slot assignments can scan $2^k$ candidates, and bucket terms can even be tested by looping over all $2^{r'+k}$ possibilities, with hidden-address scans of at most $2^{h+o(h)}$ per term. These estimates fit the allowance including grid repetitions. There are at most $2^{2d+o(m)}$ keys, so the total preliminary cost fits $2^{3zm+o(m)}$.

For list products skip empty factors. On side 1 enumerate the block-center product, intervals and subsets only for retained hidden and bucket entries. On side 2 enumerate exceptions as in §5, followed by the full-rank solutions in §6.2, for nonempty hidden lists. Those solutions always exist. Each product has polynomial initial overhead per key or preliminary tuple and polynomial work per emitted address, including phases, integer binomials, counters, random bits, addressing, temporary storage access, encoding and reconstruction. Every address uses $O(m+1)$ bits, including for intermediate arrays, and numerical operands have polynomial bit length. Thus $L\le2^{A_*m+o(m)}$.

**Communication, probes and online server work.** Each message uses $O(m+1)$ bits per address plus one count field of that order, and each reply costs two bits per entry. Every occurrence makes two persistent bit probes, including repetitions. The servers parse once, compute the two bit addresses, read and append the answer in polynomial bit work per entry, including counters and all transient reads and writes. They do no private-coefficient arithmetic. The sums across both servers satisfy $C,T,U\le2^{A_*m+o(m)}$. Finally $m=\lceil\log n\rceil+7$ and $\alpha-A_*=10^{-7}>0$ absorb all subexponential factors. Bounded fallback sizes are absorbed by constants. The six upper envelopes in claim order have exact indices $\alpha,1,\alpha,2,\alpha,\alpha$.
