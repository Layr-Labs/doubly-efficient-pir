# Quadratic-phase PIR with exact difference profiles

We choose a two-server Walsh protocol by testing actual difference
profiles of public label sets. A profile records the two Hamming
weights obtained by splitting the coordinates into two blocks.
Separate coefficients at the two servers and optional restriction
to even labels let the planner compare different probe lists at
the same table budget. The previous even-ball planner remains an
available proposal, so its worst-case total probe count is a
pointwise upper bound on the new count.

Write $L=\log_2 n$ and $H=H_2(1/4)$. The probe bound
$$
\log_2 T(n)\le HL-
  \left(\frac{\log_2 3}{2}+o(1)\right)\sqrt{L\ln L}
$$
continues to hold. At $n=2^{56}$ the planner has a proposal using
at most 739,395,812,328 bit probes, compared with
3,710,958,254,692 for the even-ball planner. The two proposals
fit the same public table budget. The declared growth index is
the rational upper enclosure of $H$ from that planner.

The quadratic-phase mask identity follows the method of Henzinger
and Ragavan, [*Doubly-Efficient Private Information Retrieval from
Modular Forms*, Section 6](https://arxiv.org/abs/2611.11859).
The fixed-field shell elimination follows the earlier separate-shell
submission. The new parts are the exact two-block difference
calculation on a partial weight layer, the projected shell lists,
and the comparison of the resulting protocols under the
quasilinear table budget.

## 1. Public table budget and label sets

For $d=1,2,\ldots$, put
$b_d=\lfloor d/2\rfloor-\lfloor\sqrt d\rfloor$. Let $d_0$ be the
least $d$ with at least $n$ even subsets of $[d]$ of size at most
$b_d$. A negative cutoff contributes zero. With
$L_0=\lceil\log_2 n\rceil$, put
$m=\max(d_0,L_0+2\lfloor\log_2 L_0\rfloor)$. The public budget is
$2^m$ persistent bits per server.

For large $d$, the even weights in
$[d/2-2\sqrt d,d/2-3\sqrt d/2]$ are eligible for $b_d$. There are
$\Omega(\sqrt d)$ such weights. Stirling bounds and the Taylor
expansion of binary entropy at one half give
$\binom dw=\Omega(2^d/\sqrt d)$ uniformly there. Thus the
eligible capacity is $\Omega(2^d)$. This proves
$d_0=L+O(1)$, since its capacity is also at most $2^{d_0-1}$.
The definition by least feasible $d$ terminates for every $n\ge2$.
Consequently $m=L+2\log_2 L+O(1)$ for sufficiently large $n$,
and $2^m=O(n(\log_2 n)^2)$.

For each $1\le d\le m$ the planner considers $E$ when
$2^{d-1}\ge n$, and considers the full cube when both
$2^d\ge n$ and $d+1\le m$. In dimension $d$, $E$ denotes the
even-weight subspace of $\mathbb F_2^d$. Write $G$ for the
selected label space and $\ell$ for its dimension.
In either case a table of $2^\ell$ two-bit cells fits the budget.

Within each label space, order the supports by increasing weight
and then by increasing integer value of the support mask
$\sum_{j=1}^d x_j2^{j-1}$. Use the first $n$ masks. Write
$\Lambda$ for this set and $x(s)$ for its $s$-th mask, with
$s$ one-based. The top weight $D$ is the least permitted weight
with sufficient cumulative capacity. Let $M$ be the last label
mask of weight $D$. Then $\Lambda$ contains all permitted masks
of weight below $D$, together with those at weight $D$ whose
integer mask is at most $M$.

Pascal counts give the size of each weight layer. Within a
layer, unrank a zero-based rank by processing positions from
$d$ toward 1. If there are $j$ lower positions and $w$
ones still to place, there are $\binom jw$ completions with
current bit zero. Choose zero if the rank is below that count.
Otherwise subtract the count, choose one and decrease $w$.
This gives both $M$ by unranking $n-1$ across the layers and
the target label by unranking $s-1$.

## 2. Exact differences and phase choices

For each label space and split $0\le a\le d$, let $A$ consist of
the $a$ highest positions and let $B$ consist of the others.
Empty blocks are allowed. Define
$$
W=\{(|(x+y)_A|,|(x+y)_B|):x,y\in\Lambda\}.
$$
Compute $W$ without enumerating the labels. Process the bit
positions from highest to lowest. A Boolean reachability
state stores four counters and two comparison signs. The
counters are the weights of the two prefixes and their
difference weights within $A$ and $B$. The signs compare the
two prefixes with the corresponding prefix of $M$. The
initial counters and signs are zero. For each state try each
pair of next bits. Increment the two prefix weights by the
chosen bits and the appropriate difference counter by their
exclusive-or. Update a comparison sign from the next bits
only if it was zero. At the end keep states for which both
weights are permitted, both are at most $D$, and each
comparison is nonpositive if its weight is $D$. Take the
set of difference-counter pairs of the retained states.
The counters and comparisons describe exactly the prefixes
assignable to the two masks by the transitions. The terminal
conditions are precisely membership in $\Lambda$. This
proves that the output equals $W$.

Write
$$
Q_C(x)=\sum_{j\le k,\ j,k\in C}x_jx_k\quad(C=A,B).
$$
For each triple $(\lambda,\mu,\nu)\in\{0,1\}^3$ consider
the binary quadratic form
$$
Q(x)=\lambda Q_A(x)+\mu Q_B(x)
       +\nu\left(\sum_{j\in A}x_j\right)
             \left(\sum_{k\in B}x_k\right).
$$
Its value on a difference of profile $(p,q)$ is
$$
\theta(p,q)=\lambda p(p+1)/2+\mu q(q+1)/2+\nu pq\pmod2 .
$$
Its polarization satisfies
$Q(x+i)+Q(x)+Q(i)=\beta(i)\cdot x$ for a vector
$\beta(i)\in\mathbb F_2^d$. In particular, the $j$-th
coordinate of $\beta(i)$ is the sum of the coefficients of the
mixed monomials $x_jx_k$ multiplied by $i_k$. This formula
computes the vector uniformly including when a block is empty.

## 3. Projected shell lists and decoder selection

In full space put $R=\mathbb F_2^d$ and $\pi(u)=u$.
For even labels put $R=\{y:y_d=0\}$ and
$\pi(u)=u+u_d\mathbf1$, where $\mathbf1$ is the all-ones
vector. In the latter case $\pi(u)\cdot x=u\cdot x$ for
$x\in E$. Both $G$ and $R$ can be represented by their first
$\ell$ bits, and in these representations the pairing of $R$
with $G$ is the ordinary binary dot product.

An ambient shell $(j,k)$ specifies offsets that choose $j$
positions from $A$ and $k$ from $B$. In full space keep all
shells, with $M_{jk}=\binom aj\binom{d-a}k$ offsets each.
For even labels, the two ambient offsets $u$ and
$u+\mathbf1$ give the same projected offset. Retain the
lexicographically smaller shell from each pair
$(j,k),(a-j,d-a-k)$ when the pair differs. Every offset in
that retained shell is enumerated. For a shell that equals
its complement, enumerate just its offsets with last bit zero.
That shell has $M_{jk}=\binom aj\binom{d-a}k/2$ retained offsets.
In every other retained shell the count is the full binomial
product. These lists contain one representative of each
projected offset. In particular, different retained shells
have disjoint projected offsets.

Let $K_j^{(a)}(p)=\sum_b(-1)^b\binom pb\binom{a-p}{j-b}$,
with binomial coefficients outside their range equal to zero.
For $(p,q)\in W$, the sum of characters over the offsets of
shell $(j,k)$ is
$K_j^{(a)}(p)K_k^{(d-a)}(q)$, multiplied by $1/2$ in the
self-complementary even-label case. Write $C_{jk}(p,q)$ for
this field value. The binomial identity follows by counting
intersections in each block. In the halved shell the two
offsets of every complementary pair give equal signs on $E$,
which proves the factor. All field arithmetic below is in
$\mathbb F_3$.

For a separate decoder form the two columns
$C_{jk}(p,q)$ and $(-1)^{\theta(p,q)}C_{jk}(p,q)$ for
each retained shell, indexed by roles 0 and 1. Solve for
coefficients $c_{t,jk}$ that express the target column
$\mathbf1_{(p,q)=(0,0)}$. For a shared decoder keep only
rows where $\theta=0$ and use one unphased column per shell.
If $b_{jk}$ are its solution coefficients, assign
$c_{0,jk}=c_{1,jk}=b_{jk}/2$. The shared decoder solves the
full separate equation because the two roles cancel
on rows where $\theta=1$. In either case the columns span
the required target. Indeed the unphased role has a shell
expansion of $\delta_0$ from summing all characters of $R$,
with coefficient $1/2^\ell$, and restricting that expansion
to the rows under consideration.

Compute either decoder by traversing columns in increasing
order of $M_{jk}$, breaking ties by role and then by $(j,k)$.
Keep a column if its reduction against earlier kept columns
is nonzero. Normalize its first remaining nonzero entry to
one and keep its expansion in original columns. Use the
same insertion order to reduce the target and obtain its
representation. Discard each coefficient that vanishes.
The exact probe count of the proposal is
$$
2\sum_{t=0}^1\sum_{(j,k):c_{t,jk}\ne0}M_{jk}.
\tag{1}
$$

The planner first considers the even-ball fallback proposals
of Section 5 in order of increasing dimension, and then
the extra proposals in order of dimension, label space
(even before full), split, phase triple in lexicographic
order, and decoder (separate before shared). It chooses the
least exact count, retaining the earlier proposal in a tie.
No optimization over arbitrary representations of the
target column is required.

## 4. Protocol and complete view privacy

Put $b(x(s))=DB[s]$ in $\mathbb F_3$ and put $b(x)=0$ on
unused elements of $G$. Role $t$ stores the array
$$
F_t(y)=\sum_{x\in G} b(x)(-1)^{tQ(x)+y\cdot x}\qquad(y\in R).
$$
The array uses two fixed bits per field element, with one
array on each server. Preprocessing uses the selected
proposal only. All planner inputs, including $n$, are public.
The servers discard scratch arrays and the unencoded database
after preprocessing.

For target $i=x(s)$, the client draws exactly $\ell$
independent fair bits to obtain uniform $r\in R$. It sends
$q_0=r$ and $q_1=r+\pi(\beta(i))$, using $\ell$ bits
per query. The client keeps $r$ and $i$ for reconstruction.

For role $t$, enumerate the representatives of all nonzero
coefficient shells, in increasing shell-pair order and then
in increasing support-mask order within the blocks. For each
representative $u$ read both bits of $F_t(q_t+\pi(u))$ and
append them to that role's single reply. The reply length
and the list order can be computed from the public planner.
No offsets or shell identifiers are transmitted.

Multiply the cell for $u$ in shell $(j,k)$ by
$c_{t,jk}(-1)^{tQ(i)+(r+\pi(u))\cdot i}$ in the
reconstruction sum. On expanding the transforms, the
multiplier of a supported $b(x)$ is
$$
(-1)^{r\cdot (x+i)}
  \sum_{t=0}^1(-1)^{tQ(x+i)}
      \sum_{j,k}c_{t,jk}C_{jk}(|(x+i)_A|,|(x+i)_B|).
$$
The polarization and the equality of $\pi$-projected
and ambient pairings give the phase in this expression.
The exact difference computation covers $x+i$, so the
separate equation makes its inner sum equal to one only
at $x=i$. At $x=i$ the remaining mask factor is one. This
proves perfect correctness for every mask and every database.

All persistent data is deterministic in the database. Each
local query is uniform on the same $R$ for every target
since addition of a fixed element permutes $R$. The reply,
the local address sequence, the bits read, and the local
work are deterministic in that query and the fixed local
state. The induced distribution of the whole local view is
therefore identical across targets. The parties use one
round and the client keeps no inter-query state.

## 5. Fallback and uniform bit accounting

For each $d_0\le d\le m$, use the even label space and let
$D$ be its least feasible even cutoff. Put $k=D/2$ and use
the one-block form $Q(x)=\sum_{j\le l}x_jx_l$. The cutoff
satisfies $D\le b_{d_0}<d/2$, because the qualifying labels
at $d_0$ also fit by zero extension. Every difference is
even with weight at most $2D=4k$. Its phase is positive
exactly when its weight is a multiple of four.

Choose $a_0,\ldots,a_k$ in $\mathbb F_3$ such that
$h(4v)=\mathbf1_{v=0}$ for $0\le v\le k$, where
$h(w)=\sum_{j=0}^k a_j\binom wj$. The matrix becomes
upper triangular with nonzero diagonal $4^j$ by
replacing its $j$-th row by the $j$-th forward difference
at zero. The integer identity holds because column $l$
is a polynomial in $v$ of degree $l$ and leading
coefficient $4^l/l!$. Taking $j$ differences gives zero
for $j>l$ or the integer $4^l$ for $j=l$. All differences
are integer combinations, so they can be reduced modulo
three without dividing by a factorial.

For $s\le k$ the coefficient of a size-$s$ offset in
$h(w)$ is
$$
A_s=(-1)^s\sum_{j=s}^k a_j2^{-j}\binom{d-s}{j-s}.
\tag{2}
$$
Indeed $\binom wj$ is the sum of products of $j$ distinct
coordinate bits on a weight-$w$ vector. Substitute
$x_l=(1-(-1)^{x_l})/2$ in those products and count the
supersets of a given set of $s$ signs. Use $A_s/2$ on both
roles. The two phases cancel outside the cone and recover
$h(w)$ on it. Projecting the offsets of size at most $k$
identifies none of them with one another, because their
complements have size greater than $k$. The exact
fallback count at this $d$ is thus
$4\sum_{s:A_s\ne0}\binom ds$. These are precisely the
predecessor probe-count proposals and use its table
budget. Replacing its lexicographic order within a weight
layer by integer-mask order preserves the fallback cost,
since the displayed proof holds for either choice.

All binomial counts and ranks in the planner have $O(m)$
bits. For each dimension and split the reachability
calculation has $O(m^4)$ states per position and a
constant number of transitions per state. The shell
matrix has $O(m^2)$ rows and columns. Gaussian
elimination with coefficient tracking uses $O(m^6)$
field operations per matrix, each with $O(m)$ bit
address and counter work. The label-space, phase, and
decoder choices add only constant factors per dimension
and split. The integer products, Pascal calculations,
unranking, and sorting can use ordinary integer bit
arithmetic. These bounds give $O(m^{10})$ bit operations
as a common upper bound for the full planner, including
binary scratch addressing. It can be recomputed in setup
and on every query by each party. Planner scratch is
transient and depends only on public inputs.

For each role initialize the array on the first $\ell$
coordinates, with zero padding, and apply the phase sign
to each input bit. Deterministic unranking and array
addressing use at most $O(nm^3+2^\ell m^2)$ bit
operations for these steps. Perform a binary Walsh
transform in place. In each of $\ell$ passes replace
pairs of cells $(a,b)$ by $(a+b,a-b)$ for that address
bit. Expansion across passes gives the stated pairing.
There are $O(2^\ell m)$ two-cell butterflies per role
with $O(m)$ bit operations per butterfly including
indices and cell addressing. Together with the planner,
the total preprocessing is $O(n\log^4 n)$. Each role
retains exactly $2^{\ell+1}$ bits, and the aggregate
storage is $2^{\ell+2}\le2^{m+1}$.

Throughout correctness and privacy the exact total probes
are the count $T$ of (1), or the stated fallback count
when a fallback is selected. Exact total communication is
$2\ell+T$. The client and servers can enumerate each
nonempty selected shell by two nested combination
iterators, with the last coordinate fixed when needed.
The iterators visit only offsets read by the protocol.
Creating offsets, projecting them, addressing cells and
buffers, and computing the reconstruction signs require
at most $O(m^2)$ bit operations per cell. The polynomial
cost of making the shell lists includes all empty
or zero-coefficient entries. Total server work and client
work are each $O(m^{10}+T m^2)$, including their public
planning. The server needs only fresh transient buffers
beyond the stored array.

## 6. Growth estimate

We first estimate the number of even labels available at a given
distance below the middle layer. For any fixed $b>0$ let $D_b$ be
the greatest even integer at most $d/2-b\sqrt{d\ln d}$, and consider
large enough $d$ that this integer is nonnegative. Then
$$
2^{-d}\sum_{w\le D_b,\ w\ {\rm even}} \binom dw
    = d^{-2b^2+o(1)}.
\tag{3}
$$
For the upper bound, if $X$ is the sum of $d$ fair bits and $h\ge0$,
the exponential moment with $\lambda\ge0$ gives
$$
\Pr[X\le d/2-h]\le e^{-\lambda h}\cosh(\lambda/2)^d
   \le e^{-\lambda h+d\lambda^2/8}.
$$
Here $\ln\cosh(t)\le t^2/2$ follows by integration of $\tanh(t)\le t$
for $t\ge0$. Choosing $\lambda=4h/d$ gives the bound
$e^{-2h^2/d}$, which also bounds the tail restricted to even weights.
Taking $h=d/2-D_b$ gives the upper half of (3).
For the lower bound, use the even weights within $\sqrt d/\ln d$
below $D_b$. There are $\Theta(\sqrt d/\ln d)$ such weights.
Uniformly over this range the deviation is
$b\sqrt{d\ln d}+o(\sqrt{d\ln d})$. Stirling bounds and the expansion of
natural-log entropy at one half,
$h_{\rm ent}(1/2-x)=\ln 2-2x^2+O(|x|^3)$, give each such binomial
coefficient as $2^d d^{-2b^2-1/2+o(1)}$, with uniform $o(1)$.
This follows by multiplying the entropy by $d$ and retaining the
Stirling prefactor of order $d^{-1/2}$. Summing gives (3).

At $d=m$, the required density is $\Theta(m^{-2})$ by Section 1.
For fixed $0<b<1$, (3) gives enough labels for large $m$ at $D_b$,
whereas for fixed $b>1$ the count is too small. By minimality of the
feasible even cutoff, the deviation at $m$ is therefore
$$
m/2-D=(1+o(1))\sqrt{m\ln m}.
\tag{4}
$$
For every candidate $d$, we also have $n/2^d=\Omega(L^{-2})$.
If its cutoff satisfies $D<d/2$, applying the exponential moment
bound to $h=d/2-D$ gives $h\le\sqrt{d(\ln L+O(1))}$. In more detail,
$n/2^d\le e^{-2h^2/d}$ and $n/2^d\ge cL^{-2}$ with fixed $c>0$.
Rounding is already included in the actual integer $D$. If $D\ge d/2$
the positive part of the deviation is zero. This gives a uniform
bound for all the searched dimensions.

For the fallback at $m$ put $k=D/2$. For each $s\le k$, the ratio of the preceding
binomial coefficient to the coefficient at weight $s$ is
$s/(m-s+1)$, which is at most $1/3$ for large $n$ by (4).
The probe count at $m$ is at most $4\sum_{s\le k}\binom ms
\le6\binom mk$. For $H=H_2(1/4)$, Taylor expansion in (4), using
$H_2'(1/4)=\log_2 3$ and bounded second derivative near one quarter,
together with Stirling bounds yields
$$
\log_2\binom mk
=HL-\left(\frac{\log_2 3}{2}+o(1)\right)\sqrt{L\ln L}.
$$
Indeed $m-L=O(\ln L)$, and the quadratic entropy remainder multiplied
by $m$ is $O(\ln L)$. The prefactor in the binomial coefficient
contributes only $O(\ln L)$ to the log. Both terms are
$o(\sqrt{L\ln L})$. The planner costs no more than this fallback proposal.

In particular $T=O(n^H(\log_2 n)^{-128})$, since
$\ln L=o(\sqrt{L\ln L})$. The same statement holds with
any fixed finite inverse logarithmic power. The polylogarithmic
planner cost is absorbed in the online and setup envelopes.

## 7. Finite comparisons

For the full-space proposal at $n=23,d=7$, the top weight is two
and the last label has integer mask 48. In the split $a=1$,
the first block is position 7. The weight-two labels are exactly
the pairs among the other six positions. The only label
containing position 7 is its singleton. Thus $W$ consists of
$(0,q)$ for $0\le q\le4$ and $(1,q)$ for $0\le q\le2$.
Take $(\lambda,\mu,\nu)=(0,1,0)$.
The separate decoder on these rows has the following coefficients.
All other coefficients vanish.

| Role | Shell $(j,k)$ | Coefficient |
|---|---:|---:|
| 0 | $(0,6)$ | 2 |
| 0 | $(1,0)$ | 1 |
| 0 | $(0,1)$ | 2 |
| 1 | $(1,0)$ | 1 |

Its two-bit cells give $2(1+1+6+1)=18$ probes.
The same separate rule with all profiles satisfying the radius
bound $p+q\le4$ in the two blocks additionally includes $(1,3)$
and gives 26 probes on that proposal. The difference calculation
allows a smaller list. The preceding even-ball planner gives
32 probes at this database size.

For $n=2^{56}$, $m=66$. The full-space dimension $64$
has cutoff $D=21$. The layers of weights 0 through 20
have total size
34,033,913,325,232,549, and the remaining number of
top-weight labels included is 38,023,680,712,695,387.
This includes all size-21 subsets of the lowest 42
positions, since $\binom{42}{21}=538,257,874,440$. Differences
of two disjoint subsets on those positions realize every
weight from 0 to 42. The one-block exact difference
rows are therefore those weights. With $a=0$ and
$\mu=1$, the separate decoder has the same coefficients
on both roles. They are one at shell weights
$$
0,1,2,4,6,7,8,57,58,59,61,63,64
$$
and two at shell weights
$$
3,5,10,55,60,62.
$$
The total is 739,395,812,328 probes, including both bits
of every cell and both roles. The proposal uses $2^{65}$
bits of persistent state per role, within the common
budget $2^{66}$. The exact predecessor count is
3,710,958,254,692. The finite counts can be reproduced
by the stated binomial recurrence, reachability, and
ordered elimination. The universal bound uses the
fallback even when a new proposal gives no improvement.

At $n=2^{48}$ the full-space dimension $54$ and cutoff
$19$ also give an improvement with less state than
the predecessor's selected proposal. The full-space
proposal uses $2^{55}$ bits per server and
25,563,488,108 probes. The preceding even-ball planner
uses $2^{57}$ bits per server and 42,613,824,496 probes.
For this full-space proposal, the 102,823,243,787,310
included labels of weight 19 contain all 19-subsets of
the lowest 38 positions. Thus one-block rows are all
weights 0 through 38. With $a=0$ and $\mu=1$, the separate
decoder has coefficient one on both roles at weights
$$
0,1,2,5,6,9,46,49,50,53,54.
$$
All other coefficients are zero.

## 8. Exact declared envelopes

Let
$$
a=\frac{7520430552529828574906441356056916836440843379523818538573180567}
        {9269854968101831272075969142328821118659846194446517878133936074}.
$$
A rational certificate for $H<a$ follows by integrating
$\sum_{j\ge0} t^{2j}$ from 0 to $b$, for $b=1/3,1/2$.
With $s_b=2\sum_{j=0}^{255} b^{2j+1}/(2j+1)$ and
$e_b=2b^{513}/(513(1-b^2))$, we have
$s_b<\ln((1+b)/(1-b))<s_b+e_b$. It suffices to check
$3s_{1/2}>4(2-a)(s_{1/3}+e_{1/3})$, which is an exact
comparison of positive rational expressions. For example:

~~~python
from fractions import Fraction as F

a = F(
    7520430552529828574906441356056916836440843379523818538573180567,
    9269854968101831272075969142328821118659846194446517878133936074,
)
def s(b):
    return sum(2 * b**(2*j+1) / (2*j+1) for j in range(256))
b = F(1, 3)
e = 2 * b**513 / (513 * (1-b*b))
assert 3*s(F(1, 2)) > 4*(2-a)*(s(b)+e)
~~~

All six guarantees hold jointly in the same worst-case protocol.

| Resource | Big-O envelope | Growth index |
|---|---|---:|
| Total probes $T$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| Maximum server storage $S$ | $n(\log_2 n)^2$ | 1 |
| Total communication $C$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| Total preprocessing $P$ | $n(\log_2 n)^4$ | 1 |
| Total online server work $U$ | $n^a(\log_2 n)^{-126}$ | $a$ |
| Client work $L$ | $n^a(\log_2 n)^{-126}$ | $a$ |

The logarithmic powers do not affect the growth indices since
$\log_2\log_2 n/\log_2 n\to0$. All envelopes meet the protected
admission caps, in particular $a<9/10$. The declared growth index is the same rational upper enclosure as in
the even-ball fallback. Equation (1) and the comparisons in Section 7
give the improvement in the exact worst-case probe count.
