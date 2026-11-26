# Punctured-flat PIR with slowly growing padded records

Let $\theta=(\log_2 3)/2$ and $\xi=1-\theta$.
Write $\ell=\lceil\log_2(n+1)\rceil$ and
$B=\max(4,\lfloor\log_2\ell\rfloor)$.
This is one uniform, stateless-client, single-round
two-server scheme. It uses at most $(1+2/B)n$ persistent
bits per server and $(2+2/B)n$ aggregate bits at every
$n\ge2$, with perfect correctness and complete local-view
privacy. For this same layout, at large lengths,
\[
 T(n)< (11/5)n^\theta(2B)^\xi,\qquad
 C(n)=T(n)+2p,\qquad
 U(n),L(n)=O(n^\theta\ell/B^\theta),
\]
where $p$ is the physical record address width below.
Joint preprocessing is $O(n\log_2 n/\log_2\log_2 n)$.
Bounds-proof.md gives the exact supported structured exponents.

## One component and the public parameters

If $n\ge B$, take the largest power $M=2^p$ with
$BM\le n$. Put $t=n/M$ and $b=\lceil t\rceil$, so
$B\le t<2B$ and $b\le2B$. Use $M$ records of $b$ bits
in logical order, with the $n$ true bits placed consecutively
and any absent suffix bits defined to be public zero.
The odd modulus is $Q=2^b+1$. The raw role stores only the
$n$ true bits. The Walsh role stores exactly one canonical
$(b+1)$-bit residue for every logical frequency, as in setup.md.
There is no persistent code, hash table, marker list or header.

Choose the least nonnegative integer $d$ with
$4^d3^p\ge((b+1)/(2t))4^p$. It is $\xi p+O(1)$.
Construct a public binary linear code with $p$ generator columns
in $\mathbb F_2^d$, writing its word as $c(v)$ for a
message $v$. Set
\[
 A^- = \sum_{v\ne0}2^{p-\operatorname{wt}(c(v))},\qquad
 A^+ = \sum_{v\ne0}2^{\operatorname{wt}(c(v))}.
\]
Choose columns to minimize the conditional expectation of
$J_0 A^-+A^+$, where $J_0=2^{\lfloor\xi p/2\rfloor}$.
Under independent fair columns each moment has initial
expectation $F=(2^d-1)(3/2)^p$. For each column
enumerate all $2^d$ candidates and all nonzero messages.
Evaluate both partial weights by the fixed evaluations
and multiply by the remaining common expectation
$(3/2)^{\text{remaining columns}}$. Take the least
column attaining the minimum. This costs
$2^{2d}\operatorname{poly}(p)$ bit work and gives
\[
 A^-\le(1+1/J_0)F,\qquad A^+\le(J_0+1)F.
\]

Use the guarded branch only if $p\ge4$, $d\ge1$,
$k=\lfloor\xi p/4\rfloor\ge1$, $A^-<M$, and
$2^{k-1}A^+<M$. Calculate $\lfloor\xi p/2\rfloor$
and $k$ by exact power-of-three and power-of-four
comparisons, using $4^{\xi p}=4^p/3^p$.
If $n<B$ or any guard fails, both queries are public
empty words, the raw server stores and sends all $n$ bits,
and the other server has empty state and reply. This is
correct and private. All guards hold for every sufficiently
large $n$, because $p\to\infty$, $d=\xi p+O(1)$,
$A^-=O(M^\theta)$, and
$2^{k-1}A^+=O(M^{\theta+3\xi/4})=o(M)$.
The strict negative moment guard also proves that the
code has rank $d$, since a nonzero kernel message would
contribute $M$.

## Balanced padding and address maps

For $v\ne0$ let $E_v=\{x:x\odot c(v)=0\}$,
where $\odot$ is coordinatewise multiplication.
The union $E=\bigcup_{v\ne0}E_v$ is the raw offset set.
Choose $k$ hash rows with independent restrictions
to the free coordinates of every $E_v$. After $j<k$
rows have been chosen, a fair new row falls in their
restricted span for $v$ with probability
$2^{j-p+\operatorname{wt}(c(v))}$. The sum of these
probabilities is at most $2^j A^+/M<1$.
Select the new row bit by bit by minimizing the exact
conditional expected number of failures, with zero on
ties. With some entries fixed, restrict the prior rows
to the fixed free coordinates of $E_v$. If the specified
pattern is inconsistent with their span, the probability
is zero. Otherwise for restricted rank $r$ and $f$ free
entries still undecided it is $2^{j-r-f}$, by counting the
compatible distinct completions in that span. Elimination
and exact binary powers compute the probabilities, and
the final integral failure count is below one. The
row construction costs $2^d\operatorname{poly}(p)$.
Complete the hash rows with the least available independent
unit rows, placing the hash rows as the highest $k$ logical
coordinates of the resulting invertible map $J$.

The logical ordinal of a physical record $x$ is $Jx$.
Every affine translate of $E_v$ has equal size in all
$2^k$ logical high-bit buckets. True records occupy at
most the first $\lceil\lceil n/b\rceil/2^{p-k}\rceil$
buckets. Setting
\[
 \rho=2^{-k}\left\lceil\lceil n/b\rceil/2^{p-k}\right\rceil
 \le n/(bM)+1/M+2^{-k}
\]
therefore bounds the number of true bits in the sent raw
records by $b\rho A^-$. This overcounts repeats and the
unused portion of a possible last record.

## Single-round query, replies and reconstruction

Use zero-based indexing. For target bit $i$, take its
logical record ordinal $\lfloor i/b\rfloor$ and within-record
index $i\bmod b$, then write $a=J^{-1}\lfloor i/b\rfloor$.
Sample a uniform $r\in\mathbb F_2^p$ and send $r$ and
$y=r+a$ to the two roles. Each query is separately uniform
independently of the target, and the deterministic setup is
query-independent. With all addresses, accesses and state
included, the view of either role is a deterministic function
of its own query and state. This proves exact complete-view
privacy.

The raw role enumerates the distinct $x\in E$ in
increasing physical ordinal and sends only the true bits
of record $r+x$. A record at logical ordinal $z$ has
$\max(0,\min(b,n-bz))$ true low bits. The client knows
$r,J,E,n,b$ and inserts the absent public zeros. The
Walsh role computes $L_y=y\odot C$, where $C$ is the
code subspace. If the rank is below $d$ its reply is
empty. Otherwise it sends the $(b+1)$-bit coefficients
at logical frequencies $J^{-T}u$ for physical
$u\in L_y^\perp$, in reflected Gray order of a public
canonical reduced-row-echelon basis. Thus no address
or length header is required.

In the rank-deficient case $y\in E$, so the raw answer
contains the target record at $r+y=a$. In the rank-full
case, for each nonzero $v$ the point
$x=y+y\odot c(v)$ belongs to $E_v$. The raw reply at
offset $x$ supplies the value at $a+y\odot c(v)$.
These are precisely the puncture of $a+L_y$. Let $D$
be the function of physical record values over the odd
ring. The logical transform at $J^{-T}u$ equals its
physical coefficient $\widehat D(u)$, since
$(J^{-T}u)\cdot Jx=u\cdot x$. The client computes
\[
 \sum_{x\in a+L_y} D(x)
 =2^{-(p-d)}\sum_{u\in L_y^\perp}
                   (-1)^{u\cdot a}\widehat D(u).
\]
Orthogonality pairs opposite characters for all terms
outside the affine flat. The power of two is invertible
modulo $Q$. Subtract the raw puncture values and return
the target bit of the recovered canonical record digit.
This proves correctness for every mask, not just almost
all masks.

## Joint resource accounting

The coded Walsh state is $(b+1)M\le n+2M\le(1+2/B)n$
and the raw state is exactly $n$. The fallback satisfies
both caps as well. No transient computation persists.

Write $x=2^{d-\xi p}$. By its ceiling choice,
$s_0\le x<2s_0$ where $s_0=\sqrt{(b+1)/(2t)}$ for
the eventually used range. The raw and spectral
probe sum is bounded by
\[
 M^\theta\bigl((1+o(1))t x+(b+1)/x\bigr).
\]
Here the error is uniform in $t\in[B,2B)$ by the
bucket and moment bounds. The convex cost without
the error has equal maxima at the bracket endpoints,
namely $(3/\sqrt2)\sqrt{t(b+1)}$. As $(b+1)/t=1+O(1/B)$,
this is $(3/\sqrt2+o(1))t$. Now $tM^\theta=n^\theta
t^\xi$ and $t<2B$. This proves the strict displayed
probe bound with $11/5>3/\sqrt2$, including all
sufficiently large lengths. The Walsh branch is
nonempty at $y=1^p$ and sends $(b+1)2^{p-d}$
bits, so $T$ is also $\Omega(n^\theta B^\xi)$.
Every probed bit is sent exactly once. The upload is
$2p$ bits in the coded branch and zero in the fallback.
Thus worst-case communication has the claimed equality
(with $p$ interpreted as zero in the fallback).

The actors regenerate all public work. Generate offsets
from each $E_v$ by Gray scan, updating their logical
images by XOR of columns of $J$. Sort them with those
payloads and deduplicate equal physical offsets.
A fixed number of bucket radix passes on
$\lfloor p/4\rfloor$-bit chunks costs
$O((A^-+2^{\lfloor p/4\rfloor})\ell)$, including
counter initialization, prefix sums, and concrete addresses.
The temporary counters and tuples have power-of-two
padded strides. The raw role XORs the logical image
of $r$ with each logical offset, computes $bz$, and
uses a fully charged addressed contiguous transfer of the
true part. The Walsh role uses elimination then a Gray
walk, maintaining both physical and logical frequency
indices by precomputed basis toggles. Its slot stride is
$b+1$. Addresses.md gives a temporary digit table to
compute either variable-stride address in $O(\ell)$
bit operations. The table has no persistent cost.

At the client, use a prefix sum of the true bits sent
so the variable raw reply can be indexed by the sorted
offset list. Each update and entry takes $O(\ell)$
bit operations including its address. Binary search
for the $2^d-1$ puncture offsets or the single rank-loss
target uses $2^d\operatorname{poly}(\ell)$ total work.
Field addition/subtraction, the sign inner product,
and contiguous transfers cost $O(b+\ell)$ per residue.
The cyclic ring normalization uses at most $p$ modular
halvings, adding odd $Q$ before shifting an odd
canonical integer, at polynomial cost in $\ell$.
Finding the target record, forming or parsing queries,
and constructing the bases also fit within polynomial
work in $\ell$, apart from the already charged code and
hash construction.

Since $2\xi<\theta$ (as $3^3>2^4$), the public
$2^{2d}\operatorname{poly}(\ell)$ work and the puncture
lookups are asymptotically subleading. Both main scans
cost $O(M^\theta\ell)=O(n^\theta\ell/B^\theta)$.
Setup.md includes all setup copies, public geometry and
the variable-width packed Walsh transform. None of the
temporary setup or query tables is uncharged state.

## Relation to earlier work

The finite-difference and modular-form PIR approaches of
Henzinger and Ragavan use nearby evaluations and cone-delta
functions, respectively. This proof retains the
punctured-flat reconstruction and balanced padded raw
occupancy of the balanced-block layout, and uses the
temporary stride arithmetic of the earlier linear-online
layout. Its record width is allowed to grow on the log
of the address length, by one padded component whose
physical length is selected with that width. It needs
neither the exact-$n$ layout's logarithmic-width Mersenne
marker recoding, nor per-mask directory or block shifts.
The resulting storage approaches one bit per true bit
per role, with only the stated log-of-log factor in the
direct probe bound.
