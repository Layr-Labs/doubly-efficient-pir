# Two-server private retrieval by triangular changes of pivot and restricted bucket layouts

## 1. Result and conventions

Let $\alpha=774013/1000000=0.774013$. For every integer $n\ge2$, static $n$-bit database and $i\in[n]$, the scheme below retrieves bit $i$ in one round from two noncolluding servers. It has perfect correctness on every random branch and perfect privacy of each server's complete view. The client has no setup hint or previous state. One uniform choice gives, in the worst case,
$$
 T,C,U,L=O(n^\alpha)\ \text{each},\qquad S=O(n)\ \text{also combined},\qquad P=O(n^2).
$$
These are growth bounds with very large constants. There is no absolute constant probe claim.

**Context and contribution.** Henzinger and Ragavan (EUROCRYPT 2026) study the finite-difference approach. Our immediate source is carni-ships, Yukon DepirCheaper ee2eeb86-de90-47e2-b5be-655daa5c3fba (0.7742718), including the bucketed successive projections it credits to 9b6fd716. We retain that line's Walsh projections, folded interpolation, two-list telescoping, potential method, cyclic windows and affine lift. The changes are a unit triangular pivot at each later hidden projection, a two-phase construction that tolerates collisions already within a window, a convex tangent bound for the hidden classes, and new joint parameters. In particular a pivot coordinate can now benefit from its own stage's mask. All arguments needed here follow below.

Use binary spaces for indices and binary arithmetic for matrices and shifts. A binary vector also denotes its support, $|x|$ its weight. Write $\log=\log_2$, $H(x)=-x\log x-(1-x)\log(1-x)$ by continuity at the ends, $I(x)=1-H((1+x)/2)$. All decimals are rational. Fix
$$
 K=10^{20},\quad M_{\rm in}=2^{32},\quad A_*=0.7740129,\quad z=1-A_*,\quad f=0.41503749.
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

A fixed pool $\mathcal A$ of at least $2^{2d}/8$ candidates is given. There are $M$ layouts with $M$ constant. Layout $t$ has a coordinate window $W_t$, requested dimension $k_t\le D$, inside sets $\mathcal U_{a,t}\subseteq\mathbb F_2^{W_t}$ and sets $\mathcal S_{a,t}\subseteq\mathcal G_a$ containing $a$ whose restrictions to $W_t$ lie in $\mathcal U_{a,t}$. Require
$$
 2^{k_t}|\mathcal U_{a,t}|\le 2^{|W_t|},\qquad
 2^{k_t}|\mathcal S_{a,t}|\le 2^D. \tag{2}
$$
Membership is tested in polynomial time here. We find a common $2d$ by $h$ matrix $R$, retained labels numbering more than $2^{2d}/128$ with $T_a R$ invertible, and in each window a subspace $V_t$ disjoint from $\operatorname{im} R$ except at zero, of dimension $k_t-O(\log d)$. Every coset of $V_t+\operatorname{im}R$ meets $\mathcal S_{a,t}$ in at most $S_{\rm cap}=\operatorname{poly}(d)$ points for every retained $a$.

### 2.1. A multiplicity estimate

For nonnegative integer loads $L(x)$ on a binary space of dimension at most $2d$ and penalty $C\ge1$ use
$$
 P_C(l)=\sum_{i=0}^{2d+1}\binom li C^{-i},\qquad
 Z=\mathbb E_x[P_C(L(x))-1],\qquad F(Z)=Z/(1+Z).
$$
Adjoining a column $v$ replaces $L(x)$ by $L(x)+L(x+v)$, counting both choices of its coefficient. By Vandermonde $P_C(l+l')\le P_C(l)P_C(l')$. For uniform $v$ the two arguments are independent under the joint average over $x,v$, so $\mathbb E_v[1+Z_{\rm new}]\le(1+Z)^2$. Concavity gives $\mathbb E_v F(Z_{\rm new})\le1-(1+Z)^{-2}\le2F(Z)$. If $Z<1$ then $P_C(L(x))<1+2^{2d}\le 2^{2d+1}$ pointwise. Taking the last term and using $\binom li\ge(l/i)^i$ for $l\ge i$ shows $L(x)\le 2C(2d+1)$.

### 2.2. Inside each window

Use $C_0=64M$ and round each $F$ used in optimization upward to a multiple of $\delta=2^{-4d-20}$. For each layout build a matrix $W$ of $k_t$ columns supported in $W_t$, one column at a time in the inside space. For label $a$ the starting load is the indicator of $\mathcal U_{a,t}$. Average $F$ over the same $\mathcal A$ throughout. The initial average is at most $2^{-k_t}/C_0$ by (2). At each step minimize the rounded average. The true next average is at most twice the current average plus $\delta$. Its final value is at most $1/C_0+(2^{k_t}-1)\delta<2/C_0$ eventually. The fraction of labels with $Z\ge1$ is then less than $4/C_0$. Discard all labels failing in any layout. This leaves a fixed pool $\mathcal L$ of size at least $2^{2d}/16$.

The resulting inside load counts pairs $(w,b)$ with $w\in\mathcal U_{a,t}$ and $w+W b=x|_{W_t}$ in inside coordinates. It is bounded by $C_1=2C_0(2d+1)$ for every surviving label. Hence the full-space load
$$
 L_{0,a,t}(x)=\#\{(p,b):p\in\mathcal S_{a,t},\ b\in\mathbb F_2^{k_t},\ p+W b=x\}
$$
is also bounded by $C_1$, since the outside coordinates of $p$ are forced by $x$. Here and below each layout uses its own $W$, zero extended. The argument counts multiplicities and requires no injectivity of $T_a$ on the window subspace.

### 2.3. Common extension

Now use penalty $C=C_1$ and start at these full-space loads. Adjoin the same $h$ columns $R$ for all labels and layouts. The initial $Z$ for each pair is at most $2^{1-h}/C$ since $P_C(l)-1\le \exp(l/C)-1\le2l/C$ for $0\le l\le C$ and the mean load is at most $2^{-h}$ by (2). After $j$ columns let $F_j$ average the sum over layouts of $F(Z_{j,a,t})$ over all of $\mathcal L$. Let $s_j$ be the fraction of this pool with $\operatorname{rank}(T_aR_j)=j$ for the current prefix $R_j$. Define
$$
 \Psi_j=s_j\prod_{i=j}^{h-1}(1-2^{i-h})-2^{h-j+1}F_j.
$$
A uniform next column makes the expected survivor fraction $(1-2^{j-h})s_j$ since every $T_a$ has full row rank and failed labels cannot regain full column rank. The load estimate gives $\mathbb E\Psi_{j+1}\ge\Psi_j$. Choose a column maximizing the next potential with every $F$ summand rounded as above. Total loss is at most $2^{h+1}M\delta=o(1)$. Initially
$$
 \Psi_0\ge(1-1/2)(1-1/4)(1-\sum_{i\ge3}2^{-i})-4M/C\ge7/32.
$$
Thus $s_h-2F_h>1/8$ eventually. Retain the full-rank labels with sum of $F$ over layouts less than $1/2$. Their fraction exceeds $1/8$ by subtraction, and each associated $Z$ is less than 1. We get $S_{\rm cap}=2C(2d+1)$ as claimed.

In fact the final load counts $(p,b,c)$ with $p+W b+Rc=x$. Taking $p=x=a$ gives $|\ker[W\mid R]|\le S_{\rm cap}$. Keep a maximal subset of columns of $W$ independent modulo $\operatorname{im}R$ to span $V_t$. Since $R$ has rank $h$, the loss is at most $\log S_{\rm cap}$. The load bound implies the coset bound as each intersection point has a representation. Both phases cost $M2^{6d+o(d)}$ bit operations. There are at most $2^{2d}$ trial columns, $2^{2d}$ labels and $2^{2d}$ arguments per table, with polynomially many steps. Use the doubling recurrence, initializing the second phase by adding columns of $W$ to the indicator of $\mathcal S_{a,t}$. Loads have $O(d)$ bits. The truncated polynomials have common denominators of polynomial bit length, and each rational $F$ is rounded before summing over labels. Thus no product of exponentially many denominators is needed.

### 2.4. A projection in these coordinates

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

For a layout let $k=\dim V_t$. Choose another complement $Z_t=Z U+R J_0$ ending in a basis of $V_t$, where $U$ is invertible. Write $q'_0=(b,g)$ with lengths $D-k,k$ and the other coordinate as $\gamma$ of length $h$. Thus $q_0=U q'_0$, $q_1=\gamma+J_0q'_0$. Put $M_t=M_aU+J_0$. The formulas become
$$
 u=\gamma+M_t(b,g)+c,\quad p=Z_t(b,g)+R(\gamma+u),\quad
 X=r+EU(b,g)+D_0u. \tag{4}
$$
In particular the reference pivot and tag do not change with the basis. With $b$ fixed, distinct $g$ give distinct $p$ because of independence modulo $R$, all in the same coset of $V_t+\operatorname{im}R$. There are at most $S_{\rm cap}$ choices of $g$ with $p\in\mathcal S_{a,t}$. This applies whether we fix $\gamma$ and solve for $u$ or the reverse. A heavy class always uses the base complement, $k=0$ and a single slot.

## 3. Hidden private split with a triangular pivot

This section acts on an arbitrary array on $h$ bits and at a privately specified address. Use local primed dimensions for §2, with padded length $b'=h+7$, $d'=\lfloor eb'/2\rfloor$, $\ell=2d'$, and suffix $R_1$ of length $b'-\ell$. The depth $k$ is 3, 4 or 5. We use $0<e\le0.215$, with $e<0.067$ for $k=4$ and $e<0.037$ for $k=5$. All pivot blocks below fit, and $(k-1/2)e<0.54$.

### 3.1. First stage and classes

Use $M=M_{\rm in}$ full-window layouts. For $0\le c'\le M$ set $\theta_{c'}=2c'/(5M)$. For each positive $c'$ use
$$
 V_{c'}^{\rm count}=\sum_{j=0}^{\lfloor\theta_{c'}d'\rfloor+\tau'}\binom{d'+\tau'}j,\qquad
 k_{c'}^{\rm req}=D'-\lceil\log V_{c'}^{\rm count}\rceil.
$$
All candidates are in the initial pool. Take both sets in (2) equal to the part of $\mathcal G_{a'}$ with weight at most $(1+\theta_{c'})d'$. These words add at most $\lfloor\theta_{c'}d'\rfloor+\tau'$ ones among at most $d'+\tau'$ positions, proving (2). Integer bit lengths suffice for the ceiling. The elementary bounds $2^{n H(j/n)}/(n+1)\le\binom nj\le2^{nH(j/n)}$ follow by considering a modal term in the binomial law of mean $j$. For $j\le n/2$ the partial sum up to $j$ is at most $2^{nH(j/n)}$ by the same weighted binomial expansion. Thus the retained dimension is
$$
 k_{c'}=(1-H(\theta_{c'}))d'+o(h)
$$
with positive leading fraction for every such class. Here and below all asymptotic errors are uniform over the fixed finite choices.

Apply (3) with a fresh uniform $D_0$ and public $G_1$. Put the first projection on **side 1**. For each nonzero-tag term take the first class $c'$ with $|p|\le(1+\theta_{c'})d'$, or the heavy class $M+1$ if none. The latter uses $k_{M+1}=0$. Use (4) in its own layout and write $u_1,X_1,S_1$ for the tag, known part and unknown set. For each $(b,\gamma)$ there are at most $s_{c'}$ such corrections, with $s_{c'}$ the cap from §2, or 1 on heavy. Assign them in order of $g$ to fixed slots. A real slot carries $(g^*,u_1^*)$ and suffix $X_1+y\mathbf1_{S_1}$. Other slots are inactive. We still schedule their projections. All reference words used for the same correction agree by (4), so each required term has one slot.

### 3.2. Later stages

In each class split $R_1$ in order into $T_2,\ldots,T_k,R_k$ of lengths $\ell-k_{c'},\ell,\ldots,\ell,b'-k\ell+k_{c'}$. Let $P_2=(g,T_2)$, $P_j=T_j$ for $j>2$, and let $R_j$ denote the remaining suffix after $T_j$. Define a prefix at stage $j$ by class, $b,\gamma$, slot, and previous pivots $q_2,\ldots,q_{j-1}$. Run every prefix. On the slice with those fixed pivot values use the Walsh dictionary over $(P_j,R_j)$, shared over slots. From stage 3 on, the first $k_{c'}$ coordinates of $q_2$ give the bucket coordinate of this slice.

At an active prefix the incoming point on $(P_j,R_j)$ is $X+Y$, with $X=X_{j-1}$ and $Y=y\mathbf1_{S_{j-1}}$ on the remaining original coordinates. At stage 2 prepend the true $g^*$ to $X$ and zeros to $Y$, outside the unknown set. Let $J(u_1,\ldots,u_\ell)=(0,u_1,\ldots,u_{\ell-1})$ denote the coordinate shift (arguments here are individual bits). Let $G_j$ be a public class-specific $|R_j|\times\ell$ matrix. At every prefix sample an independent uniform vector $t$ on $(P_j,R_j)$. Use $w=t+Y$ on active prefixes and $w=t$ elsewhere. Form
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
using the local §2 matrices (base on heavy). This includes the true choice by (4). Compute $X_1,S_1$ from the guess. At each later stage use the guessed $g$ when needed in $X$, loop over every $u=u_j\ne0$ and enumerate
$$
 q_j=X_P+u+\operatorname{diag}(t_P)Ju+\xi,\qquad
 \operatorname{supp}\xi\subseteq S_{j-1}\cap T_j\cap\{i:(Ju)_i=0\}.
$$
Index $T_j$ at its actual positions within $P_j$. Append the pivot, use the stated $X_j,S_j$ and recurse. Finally take all tails differing from $X_k$ only on $S_k$. Emit the underlying raw address with bucket coordinate from $q_2$, initial pivot $Z_t(b,q_{2,g})+R\gamma$ and original suffix $(q_{2,T_2},q_3,\ldots,q_k,\text{tail})$. Duplicates are retained. The client gives nonzero weight only to the branch from the true slot, true initial guess and actual remaining masked bits at each step. By (5) these guesses include every required leaf once on its own branch, proving the split on arbitrary input.

Given $y$, the first stage matrix is uniform because the two fresh matrices $D_0,E$ translate bijectively to $\Delta,E+\Delta M_{a'}$. At later stages, conditional on target and all earlier coins, the entire collection of $w$ at that stage is independent uniform, with the same law on inactive prefixes. Thus the joint side-1 list law is fixed. The full side-2 enumeration is a function only of public data, $(E,r,D_0)$ from (3) and the independent vectors $t$. Given $E,D_0$, the variable $r$ is uniform via $y$. This proves independence from the target for both whole lists without exposing flags or coefficients.

### 3.4. Exact counts and rates

At each later stage side 1 lists $s_{c'}2^{\ell-k_{c'}+(j-2)\ell}2^{b'-j\ell+k_{c'}}=s_{c'}2^{b'-\ell}$ entries per class. Including stage 1 gives length $2^{(1-e)h+o(h)}$. For each fixed $u_1$, the map from $(b,g,\gamma)$ to the reference word in the public filter is a bijection over all $2d'$-bit words. Denote the number passing by $N_{c'}$. It is $2^\ell$ in the first class and at most $2^{\ell(1-I(\theta_{c'-1}))}$ thereafter by binomial symmetry. For given nonzero tags let $Z_j$ denote those positions in $T_j$ where $Ju_j$ is zero. The exact number of side-2 entries in the class is
$$
 s_{c'} N_{c'}\sum_{u_1,\ldots,u_k\ne0}
 2^{\sum_{j=2}^k|S_{j-1}\cap Z_j|+|S_k|}. \tag{6}
$$
Indeed all multiplicities at a given tag tuple are fixed independently of shifts and guesses. In the sum each tag is nonzero, $u_1$ has length $h'$ and the rest length $\ell$.

Average over independent uniform rows of all $G_j$, sharing $G_1$ across classes. At fixed nonzero tags each position in $Z_j$ contributes a mean factor $1+2^{-(j-1)}$, and each final tail position contributes $1+2^{-k}$. Distinct suffix positions use disjoint rows. **After** taking these means, enlarge only the resulting product sum to include zero in each later tag space. In an unrestricted uniform $u_j$, all coordinates of $Ju_j$ except the first are independent fair bits. Thus each position of $T_j$ except possibly the first in $P_j$ contributes $1+2^{-j}$ on average, with a factor at most 2 for the exception. This step never assigns a random dot product to a zero tag. The mean of (6) is at most
$$
 2^{k-1}s_{c'}N_{c'}2^{h'+(k-1)\ell}
 (1+2^{-2})^{\ell-k_{c'}}\prod_{j=3}^k(1+2^{-j})^\ell
 (1+2^{-k})^{b'-k\ell+k_{c'}}. \tag{7}
$$

Fix the matrix bits greedily minimizing the conditional expectation of the sum of (6) over all classes. Test both choices with the remaining bits fair, so the final total does not exceed the sum of the mean bounds. Use the actual nonzero tuples in (6). For each row the conditional chance of a zero dot product is $0,1/2$ or $1$ depending on fixed entries and whether an unfixed bit is used. Each factor over a position of $Z_j$ is one plus the product of these chances at earlier stages. For a tail position take the product through stage $k$. This is exact dyadic arithmetic with polynomial bit lengths and costs $2^{h'+(k-1)\ell+o(h)}\le2^{0.54h+o(h)}$ bit operations including all greedy steps. The resulting list bound is worst case over all coins.

Let $c_j=\log(1+2^{-j})$, $\gamma_k=(c_2-c_k)/2$. Taking logs in (7), the raw exponent per $h$, up to $o(1)$, is at most
$$
 c_k+e\left(k+\tfrac12+\sum_{j=2}^{k-1}c_j-(k-1)c_k-\sigma\right).
$$
Here $\sigma=I(\theta_{c'-1})+\gamma_k(1-H(\theta_{c'}))$ for a bucket, or $I(2/5)$ on heavy. Define $F_k(x)=I(x)+\gamma_k(1-H(x))$. Convexity and $0\le I'(x)=\tfrac12\log((1+x)/(1-x))<1$ on $[0,2/5]$ bound the bucket saving from below by
$$
 F_k(x_k)-|F_k'(x_k)|-2/(5M_{\rm in}),\qquad
 F_k'(x_k)=I'(x_k)-\gamma_k\log((1-x_k)/x_k). \tag{8}
$$
Indeed use a tangent at $x_k$ evaluated at $\theta_{c'}$, with distance at most one. The table gives $C_k,D_k$ and conservative certificates for $c_k$, absolute derivative, (8), and the required slope computed using (8). The heavy saving exceeds $0.118$ and is larger. The arithmetic convention is in §8.

~~~
k x_k C_k D_k c_upper derivative_upper saving_lower required_slope_upper
5 .194594713746 .044394120 5.834143309 0.0443941193585 0.0000000000010 0.0675961534637 5.8341433066825
4 .177697112644 .087462842 4.668466645 0.0874628412504 0.0000000000011 0.0609979292058 4.6684666433729
3 .138210370752 .169925002 3.436298462 0.1699250014424 0.0000000000003 0.0457796315338 3.4362984604689
~~~

Thus the two lists can be bounded using $(1-e,B(e))$, where
$$
 B(e)=\min_{k=3,4,5}(C_k+D_ke).
$$
Take the minimizing depth, with the smaller one in a tie. The exact intersections in increasing order are $s_1=21534361/582838332<0.037$ and $s_2=82462160/1232168183<0.067$. The minimizing depth goes from 5 to 4 to 3 and $B(0.215)=0.90872917133$. The slopes are positive and less than 6.

### 3.5. Path to use in a correction

For a fixed start $e_0\in[0,0.215)$ put grid points at $e_0$ and the larger members of $\{s_1,s_2,0.215\}$. Subdivide each resulting interval into $K$ equal steps. Between the raw endpoints of §1 use independent splits at each positive grid point, including subdivisions. For two consecutive positive points, each difference piece has list rates at most $(1-e,B(e))$ plus $10/K$ in each component using the left point $e$. This follows by concatenation and continuity of $B$. At the first raw endpoint the same applies with $e=e_0$ provided its filtered cost is at most $1-e_0$ in the aggregate specified in §7, with corresponding bucket factors. If $e_0=0$ the first positive split is at distance at most $1/K$. The last piece uses $(0.785,1)$. All rates allow a uniform additional $o(1)$ from rounding and polynomial factors. Dictionaries for this path have $O(2^h)$ entries per side. Each fixed stage and layout is a full transformed array or its partition into slices, shared over slots. The numbers of grid points, classes and stages are constants.

## 4. Root projection and classification

Set $l=\lceil\log n\rceil$ and zero-pad to $2^l$ cells, using the binary address $i-1$. In §2 take $m=l+7$, $d=\lfloor zm/2\rfloor$, $N=m-2d$ and use its $h,D$. The root table in §8 lists cutoffs $\theta$ in increasing order. The first class is light with $|p|\le(1+\theta)d$. Middle classes have $(1+\theta_-)d<|p|\le(1+\theta)d$ where $\theta_-$ is the previous cutoff. The last class, heavy, takes all $|p|>(1+\theta_-)d$ without upper cutoff. Its displayed $0.5$ is a sentinel.

The light class uses one full window. Each middle row has $\beta=p_0/q_0$ in lowest terms. Partition the coordinates into $q_0$ ordered pieces as equally as possible. For each cyclic starting piece take the union $W$ of $p_0$ consecutive pieces. We have $|W|=2\beta d+O(1)$ and each position belongs to exactly $p_0$ windows. Assign a reference pivot to the first window with $|p\cap W|\le\beta |p|$ which exists by averaging. This simultaneously yields
$$
 |p\cap W|\le\beta(1+\theta)d,\qquad
 |p\setminus W|>(1-\beta)(1+\theta_-)d. \tag{9}
$$
Include light with $\beta=1$ for the first inequality. Heavy has no bucket layout. These layout counts are constants. In the initial candidate pool require $||a\cap W|-\beta d|\le\lceil d^{3/4}\rceil$ for every window. For uniform strings of length $2d$ each window weight has mean $\beta d+O(1)$ and variance $O(d)$. Chebyshev and a union bound discard $o(1)$ of all strings, so the required pool size holds eventually.

At each window request dimension $\lfloor\rho h\rfloor$. Use the inside set of all words on $W$ containing $a|_W$ and of weight at most $\beta(1+\theta)d$, and the full set of words in $\mathcal G_a$ of weight at most $(1+\theta)d$ whose restriction belongs to this inside set. They contain the anchor restriction and anchor, respectively, for large $d$ because $\beta\theta>0$. All assigned words are included. The inside word may add at most $\beta\theta d+o(d)$ ones among $\beta d+o(d)$ positions. Thus the two log cardinalities are at most $\beta H(\theta)d+o(d)$ and $H(\theta)d+o(d)$. By §8,
$$
 \rho<1-H(\theta),\quad \rho<\beta(1+\rho)<\beta(2-H(\theta)).
$$
This proves (2) since $h=d+o(d)$, $D=d-o(d)$, permitting smaller windows than a requirement of injectivity on their subspaces. The retained dimension $k$ is $\rho h-O(\log d)$.

Use (3) with $D_0=0$, a common $G$ chosen in §7, and put the projection on **side 2**. For each layout run every $b$ and every tag $u\ne0$, with $S_{\rm cap}$ slots or one on heavy. In (4) the client determines the $g$ whose $p$ is assigned to this layout and class, in order, with $\gamma=u+M_t(b,g)+c$. This partitions all corrections. Put the true $(g,\gamma)$ in the corresponding slots. Inactive slots use $(0,0)$ with all coefficients zero. The required correction per active slot is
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
Independent uniform rows have $\mathbb E Z_0=(2^{r'}-1)(3/4)^k$ and $\mathbb E W_j=(2^j-1)(3/2)^k$. By §8, $\nu<f\rho<\log(4/3)\rho$, so the former is $o(1)$. Greedily fix row pairs minimizing the conditional mean of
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

For each bucket piece use a fresh path of §3.5 for $e_\gamma$, starting at $e_T$ on top and $e_D$ on differences, as specified in §8. For each hidden path difference $J'$ separately use a degree from §7. On side 1 take products of its side-1 representation, each raw bucket row $e_q$ and the §5 first list at the corresponding $w$. On side 2 at each exceptional $\beta$ take products of its side-2 representation, the bucket Walsh rows above and $\chi_\beta$ of the suffix, with the additional factor $2^{-N}E_\beta$ in the coefficients. In the frequency expansion the corresponding first product supplies $2^{-N}P_\beta$ times the same bucket piece, since $P_\beta$ does not depend on $w$. Both sides together thus supply $2^{-N}\chi_\beta(Y)$ times that piece, tensored with $J'$ and the suffix row. Sum over hidden differences, bucket pieces and frequencies to obtain (10). Use the overall minus sign of §2.4 for active corrections and coefficient zero everywhere on dummies.

For each side, all slots are processed in public order. Conditional on all root data and the target, the side-1 pair $(i',B_{\rm full})$ is uniform, and the side-2 pair $(y',C_{\rm full})$ is uniform since $B_{\rm full}$ masks the translation even given $y'$. The joint law of the prefixes on either side follows from this single uniform pair. These pairs are fresh across slots. Each hidden path has fixed one-side law even given its parent coins by §3.3. The two sides use only their respective local seeds from §4 and §6 plus public choices and these path lists. This establishes privacy for the entire construction once the filters and degrees below are seen to be local or public. The assignments of true terms, activity, phases and signs remain wholly with the client.

## 7. Filtered paths and joint list bounds

### 7.1. First raw lists

Only in the first raw endpoint of a hidden path on side 1, apply the following filters before taking products. Light uses no filter. For heavy and for the top $v'=0$ part in a middle class, keep candidate hidden addresses $\gamma'$ just when
$$
 |Z_t(b,q)+R(\gamma'+u)|>(1+\theta_-)d.
$$
For all shifted parts in a middle class keep $\gamma'$ just when the weight of this same word outside the window exceeds $(1-\beta)(1+\theta_-)d$. These are functions of public data and the local pair's $q$. For the unshifted term with a nonzero coefficient we have $q=g$. In a shifted term, changing $g$ to $q$ changes only window positions. Thus (9) preserves the needed term and no dummy needs to pass. This reasoning applies termwise in the Fourier expansion, even though one hidden path is shared by the pairs within a piece.

Sum over buckets and slots at **fixed** $u$. The unshifted count without suffix is at most $2^{D+(1-e_*)h+o(h)}$. Indeed the map $(b,q,\gamma')\mapsto Z_t(b,q)+R(\gamma'+u)$ is bijective and the high-weight tail saves $2d I(\theta_-)>e_* h$ eventually by §8, with light using $e_*=0$. On the outside test the count of $(b,\gamma')$ is at most $2^{D-k+(1-(1-\beta)e_*)h+o(h)}$ by the same tail argument on $2(1-\beta)d+O(1)$ positions, dividing by $2^k$ since the test ignores $q$. This estimate is trivial with $\beta=1$ on light.

The polynomial slots and repetitions are covered by $2^{o(h)}$. The shifted first list at length $j$ adds multiplier at most
$$
 W_j\le 2^{k+(-f\rho+j/h)h+o(h)}.
$$
Consequently on top (take $j=r'$) the first raw cost fits $2^{D+(1-e_T)h+o(h)}$, using $e_T\le\min(e_*,(1-\beta)e_*+f\rho-\nu)$ on bucket rows and $e_T=e_*$ on heavy. On difference $j$ it fits $2^{D+(1-e_D-f\rho+j/h)h+o(h)}$ since $e_D\le(1-\beta)e_*$.

### 7.2. Piece rates and degree selection

Strip off $2^D$ at fixed $u$. For each piece (layout, bucket piece and hidden difference), take the §3.5 list rates $(a,b')=(1-e,B(e))$ or final $(0.785,1)$, adding $10/K$ to each. Use the following adjusted rates
$$
 (a_i,b_i)=
 \begin{cases}
 (a,b'-\nu) &\text{top, including heavy},\\
 (a-f\rho+j/h,b'-j/h)&\text{difference }j.
 \end{cases} \tag{12}
$$
Indeed on top $2^k+W_{r'}\le 2^{k+o(h)}$ and the second representation uses $2^{k-r'}$ rows per frequency. On a difference use $W_j$ and $3\cdot2^{k-j}$ respectively. There are $2^{D-k}$ buckets before the polynomial slots. The initial endpoint bounds of §7.1 apply to the raw operand and the other operand is covered by the ordinary piece estimate. Thus multiplying by the appropriate suffix lengths gives aggregate bounds
$$
 2^{D+h a_i+o(h)}R_s(j_s),\qquad
 2^{D+h b_i+o(h)}F_s(j_s)
$$
for a public degree $j_s$ shared over buckets and slots of this piece. The sign of an individual adjusted rate is immaterial. The degree only uses the public size $s=|\{i:(Gu)_i=0\}|$, piece index and size parameters.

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

Let $D_s$ be the sum of the minima of (13) over all pieces. For uniform rows of $G$, each nonzero tag has $s\sim\operatorname{Bin}(N,1/2)$. Set
$$
 Q(t,v,\lambda,\eta)=t\log M_0+
 (1+t)\log\left((1+2^{(V+tB)/(1+t)})/2\right).
$$
For each piece the log of its contribution to $\mathbb E_G[2^D\sum_{u\ne0} D_{N-|Gu|}]$ is at most
$$
 \frac{2d(1+t)+h(a_i+t b_i)+NQ-m(1+t)A_*}{1+t}
 +2vN/K+o(m). \tag{14}
$$
Indeed $D+h=2d$ and the binomial generating function supplies $Q$. The §8 inequalities imply (14) is at most $o(m)$ since $2d/m\to z$, $h/m\to z/2$, $N/m\to 1-z$ and $2v(1+t)<16<50$. There are polynomially many pieces, as all path and layout counts are constant and $r'=O(h)$.

Fix $G$ row by row, testing all $2^h$ possible rows and minimizing the conditional mean of the sum just bounded. For a given $u$ the unfixed rows add a binomial count to the fixed zeros. This uses only the dyadic tables and polynomial bit arithmetic in $2^{2h+o(m)}$ total work. Therefore the actual sum is at most $2^{o(m)}$. Restoring $2^{\lfloor mA_*\rfloor}$ and the uniform subexponential factors bounds each correction list by $2^{mA_*+o(m)}$. The root projection adds just $2^N=2^{mA_*+O(1)}$ entries. No averaging over query randomness remains.

## 8. Finite certificate

Rows 0 and 68 are light and heavy. Rows 1 through 67 are middle. Fractions for $\beta$ are reduced. The non-heavy rows give 401743 layouts including repeated windows, maximum denominator 28723. The following are the checks, with all inputs printed below or in §3.

* $f<1-\log(3/2)$ by more than $9\cdot10^{-9}$. Cutoffs increase strictly to the sentinel. On all bucket rows $0<\rho<0.29$, $0<\nu<0.12$, $0<\beta\le1$, and $1-H(\theta)-\rho$, $\beta(1+\rho)-\rho$, $f\rho-\nu$ each exceed $2\cdot10^{-8}$. Light has $\beta=1$ and $e_*=e_T=e_D=0$.
* On all rows $0\le e_D\le e_T\le e_*<0.215$. Outside light $0<e_*<2I(\theta_-)$ with upper gap greater than $2\cdot10^{-8}$. On the middle rows both $(1-\beta)e_*-e_D$ and $(1-\beta)e_*+f\rho-\nu-e_T$ exceed $2\cdot10^{-8}$. Heavy has $\rho=\beta=\nu=e_D=0$ and $e_T=e_*$.
* $0<t<1$, $0<v<4$, $0<\lambda,\eta<1/2$. The column $q$ exceeds $Q$ by more than $4\cdot10^{-9}$. For a top branch take $s=e_T$, $\delta'=0$. For a difference branch on any non-heavy row take $s=e_D$, $\delta'=\nu-f\rho$. Form the ordered list of $s$ followed by those of $s_1,s_2,0.215$ strictly larger than $s$. Test $(a,b')=(1-e,B(e))$ at each $e$ in this list, where $B$ is the §3.4 minimum of three lines. Also test $(0.785,1)$. With $\psi=a+\delta'+t(b'-\nu)+100/K$, compute
$$
 \mathcal D=(1+t)A_*-z(1+t+\psi/2)-(1-z)q. \tag{15}
$$
All 545 values exceed $2.30\cdot10^{-7}>50/K$. Affineness between breakpoints suffices. Since $0<t<1$ and $j/h\le\nu$, using $\nu$ for $j/h$ only increases (12)'s weighted sum. The $100/K$ absorbs both grid allowances, so these tests give the bound used in (14).

The last three columns are lower bounds for $q-Q$ and the row minimum of (15), followed by a minimizing test. T and D denote the branches, with zero-based positions in the ordered list and 4 for the final pair.

~~~
id theta rho beta e_* e_T e_D nu t v lambda eta q gap_low min_low test
0 0.1959821 0.2861808314 1 0 0 0 0.1187757489 0.19539 2.5847703456 0.4655811123 0.2120672858 0.7017567294 0.000000004019 0.000000237412 T1
1 0.2004236 0.2772254886 1255/5782 0.0557727124 0.0436670571 0.0436670571 0.1150589459 0.18769 2.6164359454 0.4662479083 0.2116344982 0.6964831561 0.000000004044 0.000000236631 T0
2 0.2022302 0.2736338419 631/2937 0.0583468458 0.045811288 0.045811288 0.1135682779 0.1852 2.6269571521 0.4664684198 0.2114872295 0.6947863097 0.000000004018 0.000000236388 T0
3 0.2030437 0.272026089 1164/5443 0.0594108464 0.0467056541 0.0467056541 0.1129010001 0.18417 2.631351061 0.4665603523 0.2114252154 0.6940856349 0.000000004060 0.000000236708 T0
4 0.2035808 0.2709678314 6035/28307 0.0598931645 0.0598931645 0.0471240276 0.0996926467 0.16873 2.700353321 0.4679911445 0.2104120713 0.6836711049 0.000000004010 0.000000233609 T0
5 0.2040334 0.2700780587 380/1787 0.0602126986 0.0602126986 0.0474086302 0.0992884261 0.16834 2.7021772364 0.4680286197 0.2103842954 0.6834102499 0.000000004011 0.000000233122 T0
6 0.2044213 0.2693169289 840/3959 0.0604826357 0.0604826357 0.04764972 0.0989436814 0.16802 2.703676946 0.4680594197 0.2103614186 0.6831962981 0.000000004048 0.000000233900 T0
7 0.2047587 0.2686559747 5717/26997 0.0607144756 0.0607144756 0.0478572939 0.0986450947 0.16775 2.7049445524 0.4680854432 0.2103420554 0.6830158345 0.000000004010 0.000000233642 T0
8 0.2050559 0.2680746064 330/1561 0.0609165012 0.0609165012 0.0480385483 0.0983830338 0.16751 2.7060730299 0.4681086029 0.2103247968 0.6828554673 0.000000004017 0.000000232940 T0
9 0.2053205 0.2675576665 1101/5216 0.0610947401 0.0610947401 0.0481987586 0.0981504558 0.1673 2.7070617765 0.4681288891 0.2103096592 0.6827151807 0.000000004062 0.000000233468 T0
10 0.2055584 0.267093418 1043/4948 0.0612536518 0.0612536518 0.0483418323 0.0979419373 0.16711 2.707957428 0.4681472605 0.210295934 0.6825882826 0.000000004073 0.000000233531 T0
11 0.2057742 0.2666727288 2839/13485 0.0613967082 0.0613967082 0.0484708207 0.0977532675 0.16695 2.7087124518 0.4681627439 0.2102843543 0.6824814416 0.000000004066 0.000000232888 T0
12 0.2059714 0.2662886588 3053/14518 0.0615266227 0.0615266227 0.0485881227 0.0975812515 0.16679 2.7094682003 0.4681782389 0.2102727547 0.6823746194 0.000000004034 0.000000233836 T0
13 0.206153 0.265935275 897/4270 0.0616454625 0.0616454625 0.0486955593 0.0974231808 0.16665 2.7101300758 0.4681918067 0.2102625887 0.6822811655 0.000000004079 0.000000232998 T0
14 0.2063213 0.2656080318 736/3507 0.0617550048 0.0617550048 0.048794705 0.097276966 0.16652 2.7107451729 0.4682044133 0.2102531353 0.6821943997 0.000000004021 0.000000232776 T0
15 0.2064782 0.2653031796 1868/8909 0.0618566131 0.0618566131 0.048886765 0.0971408926 0.16639 2.7113607509 0.4682170277 0.2102436686 0.6821076464 0.000000004012 0.000000232757 T0
16 0.2066253 0.2650175654 75/358 0.0619514158 0.0619514158 0.0489727422 0.0970135265 0.16628 2.7118820006 0.4682277074 0.2102356481 0.6820342495 0.000000004014 0.000000232612 T0
17 0.2067639 0.2647486293 727/3473 0.0620403645 0.0620403645 0.0490534851 0.0968937021 0.16618 2.7123561635 0.4682374211 0.2102283484 0.6819675328 0.000000004028 0.000000232998 T0
18 0.2068951 0.2644942077 625/2988 0.0621242331 0.0621242331 0.0491296814 0.0967804353 0.16608 2.712830612 0.4682471393 0.210221041 0.6819008235 0.000000004064 0.000000233849 T0
19 0.20702 0.2642521436 1131/5411 0.0622036772 0.0622036772 0.0492019225 0.0966727667 0.16598 2.7133053465 0.4682568621 0.2102137257 0.6818341215 0.000000004019 0.000000232899 T0
20 0.2071393 0.2640210607 499/2389 0.0622793547 0.0622793547 0.0492707914 0.09657005 0.16589 2.7137328523 0.4682656166 0.2102071352 0.6817740961 0.000000004065 0.000000233812 T0
21 0.2072538 0.2637993929 779/3732 0.0623516831 0.0623516831 0.0493366631 0.0964715928 0.1658 2.7141605902 0.4682743748 0.2102005383 0.6817140766 0.000000004029 0.000000233720 T0
22 0.2073642 0.2635857716 713/3418 0.0624211417 0.0624211417 0.0493999715 0.0963767818 0.16572 2.7145409968 0.468282163 0.2101946691 0.681660731 0.000000004038 0.000000232728 T0
23 0.207471 0.2633792179 1127/5406 0.0624881506 0.0624881506 0.0494610916 0.0962851655 0.16564 2.7149215872 0.4682899541 0.2101887948 0.6816073901 0.000000004017 0.000000232714 T0
24 0.2075747 0.2631787556 659/3163 0.0625530093 0.0625530093 0.0495202833 0.0961962991 0.16556 2.7153023615 0.4682977482 0.2101829155 0.681554054 0.000000004063 0.000000232566 T0
25 0.2076757 0.2629836032 795/3818 0.0626160184 0.0626160184 0.0495778229 0.096109834 0.16548 2.7156833199 0.4683055452 0.2101770311 0.6815007226 0.000000004075 0.000000233223 T0
26 0.2077745 0.2627927882 1099/5281 0.0626774181 0.0626774181 0.0496339387 0.0960253548 0.16542 2.7159691597 0.4683113949 0.2101726145 0.6814607271 0.000000004026 0.000000232896 T0
27 0.2078714 0.2626057259 651/3130 0.0627375102 0.0627375102 0.0496888848 0.0959425709 0.16535 2.7163027705 0.4683182216 0.2101674582 0.6814140691 0.000000004018 0.000000233552 T0
28 0.2079668 0.2624216396 713/3430 0.0627964752 0.0627964752 0.0497428388 0.0958611572 0.16528 2.7166365227 0.4683250507 0.210162298 0.6813674148 0.000000004082 0.000000233594 T0
29 0.2080611 0.2622397543 857/4125 0.0628545551 0.0628545551 0.0497960201 0.0957807694 0.1652 2.7170181269 0.468332858 0.2101563959 0.6813140999 0.000000004012 0.000000232851 T0
30 0.2081545 0.2620596816 1369/6593 0.0629119923 0.0629119923 0.0498486399 0.095701215 0.16514 2.7173044514 0.4683387155 0.210151966 0.6812741169 0.000000004023 0.000000233713 T0
31 0.2082474 0.2618806487 1824/8789 0.0629689078 0.0629689078 0.0499008104 0.0956221647 0.16506 2.7176863793 0.468346528 0.2101460549 0.6812208104 0.000000004055 0.000000233110 T0
32 0.2083401 0.2617020764 123/593 0.0630255446 0.0630255446 0.0499527675 0.0955433708 0.165 2.7179729468 0.4683523893 0.2101416183 0.6811808336 0.000000004040 0.000000232772 T0
33 0.2084328 0.2615235793 817/3941 0.0630820855 0.0630820855 0.0500046527 0.0954646321 0.16493 2.7183074073 0.4683592297 0.2101364386 0.6811341974 0.000000004049 0.000000233548 T0
34 0.2085259 0.2613443877 311/1501 0.0631386523 0.0631386523 0.0500566014 0.0953856427 0.16486 2.7186420098 0.4683660723 0.2101312551 0.6810875648 0.000000004024 0.000000232964 T0
35 0.2086196 0.2611641177 655/3163 0.0631954893 0.0631954893 0.0501088232 0.0953062087 0.16479 2.7189767544 0.4683729171 0.2101260676 0.6810409359 0.000000004063 0.000000233707 T0
36 0.2087143 0.2609820017 2418/11683 0.063252719 0.063252719 0.0501614439 0.0952260148 0.16473 2.7192637916 0.468378786 0.2101216181 0.6810009711 0.000000004031 0.000000233279 T0
37 0.2088103 0.2607974657 1419/6860 0.0633105864 0.0633105864 0.0502146835 0.0951447976 0.16466 2.7195988005 0.4683856351 0.2101164233 0.6809543489 0.000000004016 0.000000233126 T0
38 0.2089079 0.2606099366 393/1901 0.0633692757 0.0633692757 0.0502687113 0.0950623045 0.16459 2.7199339519 0.4683924864 0.2101112246 0.6809077304 0.000000004062 0.000000233450 T0
39 0.2090075 0.2604186504 1256/6079 0.0634289717 0.0634289717 0.050323701 0.0949782073 0.16453 2.720221338 0.4683983608 0.2101067655 0.6808677745 0.000000004020 0.000000233196 T0
40 0.2091095 0.2602228447 5931/28723 0.0634899207 0.0634899207 0.050379889 0.0948921796 0.16445 2.7206046825 0.468406196 0.2101008155 0.6808145042 0.000000004035 0.000000232896 T0
41 0.2092143 0.2600217584 1187/5752 0.0635523693 0.0635523693 0.0504374864 0.09480387 0.16438 2.720940262 0.4684130541 0.210095605 0.6807678966 0.000000004060 0.000000232628 T0
42 0.2093223 0.2598146323 589/2856 0.0636165648 0.0636165648 0.050496737 0.09471296 0.1643 2.7213239565 0.4684208949 0.2100896454 0.6807146352 0.000000004056 0.000000233326 T0
43 0.2094341 0.2596003255 1663/8069 0.0636827553 0.0636827553 0.0505578793 0.0946189664 0.16421 2.7217558361 0.4684297192 0.2100829347 0.6806547218 0.000000004037 0.000000232788 T0
44 0.2095502 0.2593778914 809/3928 0.0637513117 0.0637513117 0.0506212431 0.0945214554 0.16413 2.7221399278 0.4684375663 0.2100769641 0.6806014705 0.000000004016 0.000000233114 T0
45 0.2096713 0.259146003 2713/13182 0.0638225448 0.0638225448 0.0506871409 0.0944198777 0.16405 2.7225242068 0.4684454163 0.2100709884 0.680548224 0.000000004033 0.000000232705 T0
46 0.2097981 0.2589033367 1105/5373 0.063896889 0.063896889 0.0507559627 0.0943136397 0.16396 2.7229567448 0.4684542512 0.2100642595 0.6804883274 0.000000004068 0.000000232565 T0
47 0.2099314 0.2586483819 643/3129 0.0639747799 0.0639747799 0.0508281318 0.0942021021 0.16386 2.7234376209 0.4684640721 0.2100567753 0.6804217826 0.000000004010 0.000000233075 T0
48 0.2100722 0.25837925 609/2966 0.064056716 0.064056716 0.0509041151 0.0940844494 0.16378 2.7238225332 0.4684719322 0.2100507821 0.6803685522 0.000000004039 0.000000232965 T0
49 0.2102216 0.2580938682 566/2759 0.0641433204 0.0641433204 0.0509844989 0.0939597847 0.16366 2.7244002542 0.468483728 0.2100417826 0.6802887155 0.000000004038 0.000000233228 T0
50 0.210381 0.2577895984 1059/5167 0.06423528 0.06423528 0.051069944 0.0938269868 0.16356 2.7248820119 0.4684935629 0.2100342741 0.6802221931 0.000000004017 0.000000232428 T0
51 0.2105519 0.257463622 871/4254 0.0643334691 0.0643334691 0.0511612646 0.0936848259 0.16344 2.7254605101 0.468505371 0.2100252532 0.6801423761 0.000000004024 0.000000232486 T0
52 0.2107362 0.2571123703 967/4728 0.0644388273 0.0644388273 0.051259372 0.0935317925 0.16331 2.7260876957 0.4685181707 0.2100154672 0.6800559198 0.000000004019 0.000000232322 T0
53 0.2109361 0.2567317202 696/3407 0.0645525454 0.0645525454 0.0513653846 0.0933661029 0.16317 2.7267636848 0.4685319639 0.2100049132 0.6799628272 0.000000004081 0.000000232924 T0
54 0.2111544 0.2563164284 771/3779 0.064676005 0.064676005 0.0514806373 0.0931855343 0.16302 2.7274886025 0.4685467526 0.2099935874 0.6798631013 0.000000004066 0.000000233144 T0
55 0.2113946 0.2558599512 775/3804 0.0648109664 0.0648109664 0.0516068144 0.0929872949 0.16287 2.7282141871 0.4685615518 0.2099822433 0.6797633922 0.000000004025 0.000000232270 T0
56 0.2116609 0.255354457 1073/5275 0.0649596336 0.0649596336 0.0517460186 0.0927680328 0.16269 2.7290857708 0.4685793248 0.209968606 0.6796437636 0.000000004072 0.000000232353 T0
57 0.2119587 0.2547898954 625/3078 0.0651246585 0.0651246585 0.0519008155 0.0925234906 0.16249 2.7300553282 0.4685990905 0.2099534221 0.6795108713 0.000000004033 0.000000232825 T0
58 0.212295 0.2541532673 719/3548 0.0653094576 0.0653094576 0.0520745115 0.092248163 0.16228 2.7310746477 0.4686198649 0.2099374436 0.6793713667 0.000000004041 0.000000232995 T0
59 0.212679 0.2534275344 573/2834 0.0655184698 0.0655184698 0.0522714147 0.0919348476 0.16203 2.7322898432 0.4686446234 0.2099183739 0.6792053329 0.000000004019 0.000000232538 T0
60 0.2131229 0.2525901779 902/4473 0.0657575458 0.0657575458 0.0524972242 0.0915740468 0.16172 2.73379929 0.4686753651 0.2098946555 0.6789995162 0.000000004012 0.000000232552 T0
61 0.2136434 0.2516104849 703/3497 0.0660344704 0.0660344704 0.0527595718 0.0911528605 0.1614 2.7353604636 0.4687071464 0.2098700879 0.6787871361 0.000000004053 0.000000232805 T0
62 0.214264 0.2504454225 1546/7719 0.0663599402 0.0663599402 0.0530690138 0.0906532881 0.16101 2.7372673296 0.4687459458 0.2098400301 0.6785284021 0.000000004083 0.000000232520 T0
63 0.2150187 0.2490330586 1481/7428 0.0667490733 0.0667490733 0.0534405698 0.090049527 0.16053 2.7396205841 0.4687937986 0.2098028599 0.6782101177 0.000000004050 0.000000231832 T0
64 0.2164926 0.2462887931 1178/5961 0.0672238603 0.0672238603 0.0539392006 0.0889343978 0.15996 2.7424242169 0.4688507674 0.2097584665 0.6778323812 0.000000004016 0.000000231916 T0
65 0.220097 0.2396553924 1141/5902 0.06815607 0.06815607 0.0549798206 0.0862896981 0.15885 2.74791266 0.4689621567 0.2096712171 0.6770974962 0.000000004027 0.000000231529 T0
66 0.2296413 0.2226144903 2522/13851 0.0704634897 0.0704634897 0.057633422 0.0795632665 0.15605 2.7619292019 0.469245813 0.2094463352 0.6752479103 0.000000004035 0.000000231287 T0
67 0.2614073 0.1711373842 504/3449 0.0767638857 0.0767638857 0.0655464068 0.0598109264 0.14834 2.8018597338 0.4700473326 0.2087895597 0.6701863989 0.000000004052 0.000000230468 T0
68 0.5 0 0 0.0997394171 0.0997394171 0 0 0.1238 2.9442362161 0.4728203533 0.2062588123 0.6544002129 0.000000004070 0.000462160152 T0
~~~

**Reproduction by rational arithmetic.** Values in the certificate columns are rounded conservatively. One calculation for both tables works with interval endpoints on a $10^{-35}$ lattice, enclosing every operation outward. For positive logarithm arguments reduce each endpoint by exact powers of two to $u\in[1,2]$. With $w=(u-1)/(u+1)$ use $2\sum_{j=0}^{59}w^{2j+1}/(2j+1)$ for $\ln u$, adding $2w^{121}/(121(1-w^2))$ on the upper side by geometric comparison. Divide by the enclosure of $\ln 2$ and restore the power of two. For $2^x$ use $\exp(x\ln 2)$ at endpoints, reciprocating for negative arguments. For $0\le y\le8$ use the sum through degree 100 for $\exp y$, adding $2y^{101}/101!$ on the upper side since the subsequent ratio is below $1/2$. All needed nonnegative exponential arguments are in range. Use exact rationals for line intersections and (15). In §3.4 subtract the larger absolute derivative endpoint in (8). The resulting maximum derivative bound across those three tangencies is $1.1\cdot10^{-12}$. In §8 the minimum lower bounds across the rows are $4.0101\cdot10^{-9}$ for $q-Q$ and $2.304682\cdot10^{-7}$ for (15).

## 9. Complete protocol and bit charges

**Implementation and privacy.** Preprocess deterministically for the public length, with all tensor and slice dictionaries described above. Pack the two-bit cells contiguously on each server, discarding the original when done. The client regenerates public parameters, maps $i-1$ to its embedded pair, and constructs the two entire lists before receiving any reply. Send each count followed by that many absolute starting bit addresses. Encode each integer by a unary string of ones of its binary length, then zero, then that many binary digits, using one digit for zero. Each server returns the requested two-bit cells in order. The client knows their positions and sums the products with its private coefficients modulo 3. By (1), (3), (5) and the exact correction identity of §6.3 this residue is the requested bit for every choice of coins. The full-list fallback uses the same read convention.

There is one message and one reply per server. No private hints, setup coins, other server messages or earlier query state are used. Counts, order and repetitions are included in the one-side list laws proved above. Filters are public predicates on that side's data and degrees are public, so deterministic list assembly and encoding preserve those laws. At fixed $n,DB$ the server's entire setup and honest trace including addresses, values, intermediate computations and reply are deterministic functions of the local query and database. This proves exact one-server view privacy.

**Storage.** Per hidden path the dictionary size is $O(2^h)$ per side by §3. All difference lengths of one layout use the same path grid starting at $e_D$, and the top uses one more starting at $e_T$. Fresh uses of the grids share the stored arrays. The suffix dictionaries use $O((K+1)2^N)$ cells independently of all support sets and degrees. For a layout, partition the array into $2^{D-k}$ slices by $b$. Use raw bucket entries on side 1 and bucket Walsh entries on side 2. In the tensor each layout costs
$$
 O(2^{D-k}2^k2^h2^N)=O(2^m)
$$
cells per side, shared over slots, tags and difference lengths. The ordinary heavy slices, endpoint raw arrays and root Walsh transform fit this bound. The layout counts are absolute constants. With absolute addresses no retained auxiliary tables are required. Both the maximum and the sum of the two state sizes are $O(n)$ bits.

**Setup.** Transform whole arrays by binary Walsh butterflies $(a,b)\mapsto(a+b,a-b)$, masking and inverting for each frequency interval. Each transform, permutation, padding or basis change takes polynomial bit work per cell. For tensor dictionaries operate along each coordinate factor for each fixed choice of the others. All slice and address maps, including label ranks and inverse ranks, can use transient arrays indexed by the pivot or its rank built during public generation. All persistent tables together cost $2^m\operatorname{poly}(m)$ bit work after public generation. In §2 the root construction takes $2^{6d+o(m)}$. In §3 the common coordinates take $2^{6d'+o(h)}\le2^{0.645h+o(h)}$ per split and the matrices $2^{0.54h+o(h)}$. In §6 we have $3r'\le0.36h$. The root degree tables can use block covers for each possible size $s$, reindexed to any $S$, and binomial counts without enumerating the suffix cube. They cost $2^{3\lceil N/16\rceil+o(m)}$ and the common root matrix $2^{2h+o(m)}$. All public generation including finite tests fits $2^{0.68m+o(m)}$ since $3z=0.6779613$. Charging it to both servers gives $P=O(n^2)$.

**Client.** Charge the same public generation to the client. A crude $2^{4h+o(h)}$ allowance per root key suffices before suffix expansion. Here a key includes layout, $b$, slot, tag and bucket piece. Indeed constructing each hidden split uses at most $2^{h+o(h)}$ prefix masks by §3.2, and at most $2^{\ell+h'+o(h)}$ initial guesses and tests. Every passing guess extends, with polynomial work per raw leaf since depth is bounded and each extension set is nonempty eventually. Raw lengths are at most $2^{h+o(h)}$. True prefixes and flags can be computed in forward order, and coefficients attached during enumeration. Root slot assignments can scan $2^k$ candidates, and bucket terms can even be tested by looping over all $2^{r'+k}$ possibilities, with hidden-address scans of at most $2^{h+o(h)}$ per term. These estimates fit the allowance including grid repetitions. There are at most $2^{2d+o(m)}$ keys, so the total preliminary cost fits $2^{3zm+o(m)}$.

For list products skip empty factors. On side 1 enumerate the block-center product, intervals and subsets only for retained hidden and bucket entries. On side 2 enumerate exceptions as in §5, followed by the full-rank solutions in §6.2, for nonempty hidden lists. Those solutions always exist. Each product has polynomial initial overhead per key or preliminary tuple and polynomial work per emitted address, including phases, integer binomials, counters, random bits, addressing, temporary storage access, encoding and reconstruction. Every address uses $O(m+1)$ bits, including for intermediate arrays, and numerical operands have polynomial bit length. Thus $L\le2^{A_*m+o(m)}$.

**Communication, probes and online server work.** Each message uses $O(m+1)$ bits per address plus one count field of that order, and each reply costs two bits per entry. Every occurrence makes two persistent bit probes, including repetitions. The servers parse once, compute the two bit addresses, read and append the answer in polynomial bit work per entry, including counters and all transient reads and writes. They do no private-coefficient arithmetic. The sums across both servers satisfy $C,T,U\le2^{A_*m+o(m)}$. Finally $m=\lceil\log n\rceil+7$ and $\alpha-A_*=10^{-7}>0$ absorb all subexponential factors. Bounded fallback sizes are absorbed by constants. The six upper envelopes in claim order have exact indices $\alpha,1,\alpha,2,\alpha,\alpha$.
