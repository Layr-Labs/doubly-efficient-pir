# Record-packed quadratic-phase PIR with exact difference profiles

The public planner uses either single-bit records or packed records
of three, seven, or fifteen bits. It fits the selected quadratic-phase
Walsh tables in the same per-server bit budget as the single-bit
planner. It still considers all single-bit proposals and computes
the actual total probe count of each candidate.

At $n=512$ a packed proposal uses 96 bit probes and $2^{12}$ bits
of persistent state per server. The minimum of the previous
single-bit proposals is 184 bit probes, attained by a proposal
with the same state size. At $n=4096$ the corresponding counts
are 288 and 462, with the packed example using half as much state
as the single-bit minimizing example.

Write $L=\log_2 n$, $H=H_2(1/4)$, and let $T_{\rm ev}(n)$
be the exact probe count of the earlier single-bit even-ball
planner. For the same funded state budget, the fifteen-bit
proposal at the largest funded even dimension gives
$$
\log_2\!\left(\frac{T(n)}{T_{\rm ev}(n)}\right)
\le -\left(\frac{\log_2 3\,\ln(15/8)}8+o(1)\right)
       \sqrt{\frac{L}{\ln L}}.
$$
The earlier even-ball probe estimate
$\log_2 T(n)\le HL-(\tfrac12\log_2 3+o(1))\sqrt{L\ln L}$
and its declared growth index still apply. The comparison in
the display is with the even-ball planner. The full single-bit
planner may use additional shell proposals of its own.

The quadratic-phase mask identity and the idea of viewing blocks
of bits as prime-field records follow Henzinger and Ragavan,
[*Doubly-Efficient Private Information Retrieval from Modular Forms*,
Sections 6 and 9](https://arxiv.org/abs/2611.11859). The single-bit
predecessor supplies the exact difference and projected shell
algorithms. Here the record choice is optimized jointly with the
label domain, the phase, and the decoder at a fixed bit budget.
The packed even-ball estimate uses the change in the moderate
deviation of the label cutoff caused by the greater record density.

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

The planner uses the following triples of field characteristic,
cell width in bits, and payload width in bits:
$$
(p_{\rm f},w,b)\in\{(3,2,1),(11,4,3),(131,8,7),(32771,16,15)\}.
$$
All four characteristics are prime and satisfy
$2^b<p_{\rm f}<2^w$. Primality of the largest can also be
checked by trial division by the integers from 2 through 181.
For a given triple put $N=\lceil n/b\rceil$. Group the input into
$N$ records of $b$ bits, zero-padding the last one. Within
each record the first bit is the coefficient of $2^0$ and
the subsequent bits are the coefficients of consecutive powers
of two. The resulting integer is a field element.

For every $1\le d\le m$, consider the even-weight subspace
$E\subseteq\mathbb F_2^d$ and the full cube. Write $G$ for
the proposed label space and $\ell$ for its dimension.
The two conditions for considering that space are
$2^\ell\ge N$ and $w2^\ell\le2^m$, with $\ell=d-1$ for $E$
and $\ell=d$ for the full cube.

Within each label space, order the supports by increasing weight
and then by increasing integer value of the support mask
$\sum_{j=1}^d x_j2^{j-1}$. Use the first $N$ masks. Write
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
This gives both $M$ by unranking $N-1$ across the layers and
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
which proves the factor. All field arithmetic for the proposal is in
$\mathbb F_{p_{\rm f}}$.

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
w\sum_{t=0}^1\sum_{(j,k):c_{t,jk}\ne0}M_{jk}.
\tag{1}
$$

The planner visits the field triples in their displayed
order. For each triple it first considers its even-ball fallback
proposals of Section 5 in order of increasing dimension.
It then visits the exact-profile proposals for that triple
in order of dimension, label space (even before full), split,
phase triple in lexicographic order, and decoder (separate
before shared). It chooses the least exact bit count, retaining
the earlier proposal in a tie.
No optimization over arbitrary representations of the
target column is required.

## 4. Protocol and complete view privacy

Put $B(x(j))$ equal to record $j$ for $1\le j\le N$ and
put $B(x)=0$ on unused elements of $G$. Role $t$ stores the array
$$
F_t(y)=\sum_{x\in G} B(x)(-1)^{tQ(x)+y\cdot x}\qquad(y\in R).
$$
The array uses $w$ fixed bits per field element in the canonical
integer representation, with one array on each server.
Preprocessing uses the selected proposal only. All planner inputs, including $n$, are public.
The servers discard scratch arrays and the unencoded database
after preprocessing.

For target bit $s$, let $j=1+\lfloor(s-1)/b\rfloor$ and
$i=x(j)$. The client draws exactly $\ell$ independent fair bits
to obtain uniform $r\in R$. It sends
$q_0=r$ and $q_1=r+\pi(\beta(i))$, using $\ell$ bits
per query. The client keeps $r$ and $i$ for reconstruction.

For role $t$, enumerate the representatives of all nonzero
coefficient shells, in increasing shell-pair order and then
in increasing support-mask order within the blocks. For each
representative $u$ read all $w$ bits of $F_t(q_t+\pi(u))$ and
append them to that role's single reply. The reply length
and the list order can be computed from the public planner.
No offsets or shell identifiers are transmitted.

Multiply the cell for $u$ in shell $(j,k)$ by
$c_{t,jk}(-1)^{tQ(i)+(r+\pi(u))\cdot i}$ in the
reconstruction sum. On expanding the transforms, the
multiplier of a supported $B(x)$ is
$$
(-1)^{r\cdot (x+i)}
  \sum_{t=0}^1(-1)^{tQ(x+i)}
      \sum_{j,k}c_{t,jk}C_{jk}(|(x+i)_A|,|(x+i)_B|).
$$
The polarization and the equality of $\pi$-projected
and ambient pairings give the phase in this expression.
The exact difference computation covers $x+i$, so the
separate equation makes its inner sum equal to one only
at $x=i$. At $x=i$ the remaining mask factor is one.
The result is the canonical integer representing record $j$. The client returns
its bit at position $(s-1)\bmod b$, counting from the least
significant bit at position zero. This proves perfect correctness
for every mask and database.

All persistent data is deterministic in the database. Each
local query is uniform on the same $R$ for every target
since addition of a fixed element permutes $R$. The reply,
the local address sequence, the bits read, and the local
work are deterministic in that query and the fixed local
state. The induced distribution of the whole local view is
therefore identical across targets. The parties use one
round and the client keeps no inter-query state.

## 5. Fallback and uniform bit accounting

For each funded even label space of a field triple, let
$D$ be its least feasible even cutoff. Include the fallback
proposal if $D<d/2$. For the single-bit field consider the
fallback only at $d_0\le d\le m$. Every such dimension
satisfies the cutoff condition, since the qualifying labels
at $d_0$ fit by zero extension and $D\le b_{d_0}<d/2$.
For an included fallback put $k=D/2$ and use the one-block
form $Q(x)=\sum_{j\le l}x_jx_l$. Every difference is
even with weight at most $2D=4k$. Its phase is positive
exactly when its weight is a multiple of four.

Choose $a_0,\ldots,a_k$ in $\mathbb F_{p_{\rm f}}$ such that
$h(4v)=\mathbf1_{v=0}$ for $0\le v\le k$, where
$h(w)=\sum_{j=0}^k a_j\binom wj$. The matrix becomes
upper triangular with nonzero diagonal $4^j$ by
replacing its $j$-th row by the $j$-th forward difference
at zero. The integer identity holds because column $l$
is a polynomial in $v$ of degree $l$ and leading
coefficient $4^l/l!$. Taking $j$ differences gives zero
for $j>l$ or the integer $4^l$ for $j=l$. All differences
are integer combinations, so they can be reduced in the
selected prime field without dividing by a factorial.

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
$2w\sum_{s:A_s\ne0}\binom ds$. The ordinary single-bit
fallbacks from $d_0$ through $m$ are the earlier even-ball
planner's proposals, since their counts depend only on $D$,
independently of the order inside a weight layer.

All binomial counts and ranks in the planner have $O(m)$
bits. The field operations have constant bit complexity
because the four characteristics are fixed. For each dimension
and split the reachability calculation has $O(m^4)$ states per position and a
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
to each input record. Deterministic unranking and array
addressing use at most $O(nm^3+2^\ell m^2)$ bit
operations for these steps. Perform a binary Walsh
transform in place. In each of $\ell$ passes replace
pairs of cells $(a,b)$ by $(a+b,a-b)$ for that address
bit. Expansion across passes gives the stated pairing.
There are $O(2^\ell m)$ two-cell butterflies per role
with $O(m)$ bit operations per butterfly including
indices and cell addressing. Together with the planner,
the total preprocessing is $O(n\log^4 n)$. Each role
retains exactly $w2^\ell$ bits, and the aggregate
storage is $2w2^\ell\le2^{m+1}$.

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

## 7. Probe savings from packed records

Let $E_d(D)$ be the number of even labels of weight at most the
even integer $D$. For
$h=d/2-D=\Theta(\sqrt{d\ln d})$, set $u=2h/\sqrt d$. Then
$$
\frac{E_d(D)}{2^{d-1}}
  =\frac{e^{-u^2/2}}{u\sqrt{2\pi}}(1+o(1)).
\tag{5}
$$
To see this, for
$0\le j\le\lfloor(d/h)(\ln d)^{1/4}\rfloor$ write
$\binom d{D-2j}/\binom dD$ as the product of $2j$ consecutive
ratios. Its natural logarithm is
$-8hj/d+O(jh^2/d^2+j^2/d+j/d)$, with error $o(1)$ uniformly
over this range. Every further binomial ratio in a downward
step of two is at most $(D/(d-D+1))^2\le e^{-8h/d}$.
The sum of their contribution divided by $\binom dD$ is
$o(d/h)$. Summing the initial geometric series therefore gives
$E_d(D)=\binom dD\,(d/(8h))(1+o(1))$. Stirling's formula gives
$\binom dD/2^d=\sqrt{2/(\pi d)}\,e^{-2h^2/d}(1+o(1))$.
These formulas give (5).

For an even-ball fallback the top coefficient $A_k$ in (2)
is nonzero. The $k$-th difference of the target values in
the triangular system is $(-1)^k$, giving
$a_k=(-1)^k4^{-k}$. Thus the exact probe count at dimension
$d$ lies between $2w\binom dk$ and $3w\binom dk$ whenever
$D<d/2$, since $k=D/2$ and the ratios of preceding shell
sizes are at most $1/3$.

For the single-bit even-ball planner, the minimizing dimension
is eventually $m$. In fact, write $D_d$ for the least feasible
even cutoff at $d_0\le d\le m$. The uniform bound in Section 6
gives $d/2-O(\sqrt{d\ln d})\le D_d<d/2$. Uniformly on this
range, $E_d(D_d-2)=(1-o(1))E_d(D_d)$, since the first
$\lfloor d^{1/4}\rfloor$ even layers counted down from $D_d$
all have size $(1-o(1))\binom d{D_d}$. Shifting each even
weight in $E_d(D_d-2)$ down by one gives distinct odd
weights at most $D_d-3$. For weights at least $d/2-d^{3/4}$,
the shifted binomial coefficient differs by a factor $1-o(1)$.
Weights below this range contribute at most
$2^d e^{-2\sqrt d}=o(n)$ by the same exponential moment bound.
The odd tail at $D_d-3$ is therefore at least $(1-o(1))n$.
Pascal's identity yields $E_{d+1}(D_d-2)\ge(2-o(1))n$.
For all sufficiently large $n$, $D_{d+1}\le D_d-2$ at each
step up to $m$. For $k=D_d/2$, the ratio
$$
\frac{\binom{d+1}{k-1}}{\binom dk}
=\frac{d+1}{d+1-k}\frac{k}{d+2-k}\le\frac49
$$
then implies that the exact fallback count decreases at the
step, using the lower and upper binomial bounds above.
This proves the eventual claim about $T_{\rm ev}(n)$.

Compare the ordinary even proposal at $d=m$ and the
fifteen-bit proposal at $d'=m-3$. Both have exactly $2^m$
persistent bits per server. The capacity of the packed label
space divided by its record count is
$$
\frac{2^{d'-1}}{\lceil n/15\rceil}
=\left(\frac{15}{8}+o(1)\right)\frac{2^{m-1}}n .
$$
Both ratios of capacity to records are $\Theta(L^2)$.
Equation (3) gives feasible cutoffs below the middle for both
proposals for all sufficiently large $n$, so the packed fallback
is available. The argument of Section 6 gives
$h,h'=(1+o(1))\sqrt{L\ln L}$. By (5) the top layer is an
$o(1)$ fraction of its even tail, so minimality of each
cutoff makes its tail equal to its required record count
up to a factor $1+o(1)$. Taking the logarithm of (5)
in both cases and subtracting gives
$$
\frac{2(h')^2}{d'}-\frac{2h^2}{m}=\ln(15/8)+o(1),
$$
because $\ln((2h'/\sqrt{d'})/(2h/\sqrt m))=o(1)$.
Using $m,d'=L+O(\ln L)$ and $m-d'=3$ yields
$$
h'-h=\left(\frac{\ln(15/8)}4+o(1)\right)
          \sqrt{\frac L{\ln L}} .
$$
The packed half-cutoff is therefore smaller by
$(\ln(15/8)/8+o(1))\sqrt{L/\ln L}$. Changing ambient
dimension by three changes the logarithm of the binomial
count at the same half-cutoff by $O(1)$. Each unit change of
half-cutoff changes it by $\log_2 3+o(1)$, uniformly between
the two half-cutoffs, since both ratios of half-cutoff to
dimension tend to $1/4$. The exact packed proposal count
and $T_{\rm ev}$ differ from the respective binomial
counts by constant factors. This proves the probe ratio
in the introduction. The selection rule can only further
reduce the packed proposal count and also preserves every
single-bit proposal.

## 8. Finite comparisons

The packed full-space example at $n=512$ uses
$(p_{\rm f},w,b)=(11,4,3)$ and $d=10$. There are 171
records. The 56 labels of weight at most two are followed
by 115 labels of weight three. In the one-block split
$a=0$ the difference weights are precisely 0 through 6,
since the prefix contains all triples on the lowest
six positions and all smaller subsets. Use $\mu=1$.
The separate decoder assigns coefficients 6, 9, and 9
to shell weights 0, 1, and 10 on each role, and zero to
other shells. For example, the resulting polynomial on
the positive phase weights is twice
$6+9(10-2q)+9(-1)^q$ in $\mathbb F_{11}$.
It takes value one at $q=0$ and zero at $q=3,4$.
The negative phase weights cancel between the two roles.
The count is $2\cdot4(1+10+1)=96$ bit probes and the
state per role is $4\cdot2^{10}=2^{12}$ bits.

At $n=4096$, use $(p_{\rm f},w,b)=(131,8,7)$ and
$d=16$. There are 586 records, with 137 labels below
weight three and 449 at weight three. The same
one-block profile set and phase apply. The nonzero
coefficients on each role are 24, 41, and 41 at
weights 0, 1, and 16. The count is
$2\cdot8(1+16+1)=288$ and the state is $8\cdot 2^{16}=2^{19}$
bits per role.

The following minima for the single-bit planner follow by
enumerating its fallbacks and the exact-profile proposals
using Sections 1–5 with the triple $(3,2,1)$. In the table,
“exact” is the deterministic elimination count on both roles
and “fallback” is the minimum of the even-ball counts.
The listed dimensions are for the minimizing exact proposals.

| $n$ | Budget exponent $m$ | Single-bit fallback | Single-bit exact | Exact dimension and space | State bits per role |
|---:|---:|---:|---:|:---|---:|
| 512 | 15 | 424 | 184 | 11, full | $2^{12}$ |
| 4096 | 20 | 844 | 462 | 19, full | $2^{20}$ |

For enumeration, start the exact minimum at infinity.
For each funded dimension and label space compute $(D,M)$.
For each split form $W$ once. For each of the eight phases,
form the separate and shared matrices, eliminate in the
specified order, and update the minimum using (1).
The minima in the table are both attained with $a=0$,
$\mu=1$, and separate decoders. The packed examples decrease
the minimum even when every single-bit proposal is available.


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

## 9. Exact declared envelopes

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
the even-ball fallback. Equation (1) and the comparisons in Sections 7 and 8
give the improvement in the exact worst-case probe count.
