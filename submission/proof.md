# Fixed four-bit records with a uniform direct probe bound

This is one uniform, stateless-client, single-round two-server
PIR with exact recovery and perfect one-server privacy.
Put $\theta=(\log_2 3)/2$ and $\xi=1-\theta$.
Each server uses at most $5n/4$ persistent bits, and aggregate
state is at most $9n/4$. Total probes are below $4.23n^\theta$
at every integer $n\ge2$. The six joint structured envelopes
are in bounds-proof.md.

## Components and fixed record states

Partition $n$ into consecutive distinct binary power sizes.
A part of length at most 32 is raw-only and always sent by
the raw role. For each larger part of length $s=2^t$, put
$M=s/4=2^p$, so $p\ge4$. Pack successive groups of four
bits as ordered digits $D(x)$ in $R=\mathbb Z/Q\mathbb Z$ with $Q=17$
at addresses $x\in\mathbb F_2^p$ in integer order.
There are no partial records.
The raw role stores the original $n$ bits. The Walsh role
stores one five-bit canonical residue for each coefficient
$\widehat D(u)=\sum_x(-1)^{u\cdot x}D(x)$ in $R$
for the non-raw-only parts. This uses $5s/4$ on a part
of length $s$, giving the claimed maximum and aggregate
limits. All layout definitions and addresses are regenerated
and setup.md accounts for the transforms and working tables.

A public binary linear code $C=\{c(v):v\in\mathbb F_2^d\}$
is constructed below. Write $x\odot c$ for coordinatewise
multiplication, and define
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\mathrm{wt}(c(v))}.
\]
The raw role receives $r$ and sends the full records at $r+x$
for each distinct $x\in E$, ordered by integer $x$. The Walsh role
receives $y$. If $L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$ has
dimension less than $d$, it sends the empty reply. Otherwise it
sends all residues indexed by $L_y^\perp$ in binary reflected Gray order of the
coefficients in a canonical row-reduced basis. A zero-dimensional
code has $E=\varnothing$ and dimension test equality for every $y$.

The client uses a single pair of length-$w$ words, where $w$ is
the largest ordinary $p$ or zero if there are no ordinary parts. At the target's component,
choose a shift word $a$ whose low $p$ bits give the target's record
address and whose other bits are zero. For a raw-only target choose
$a=0$. Send a uniform $R_0\in\mathbb F_2^w$ to the raw role
and $Y_0=R_0+a$ to the Walsh role. Each uses its own
low $p$ bits on the component. Thus local $r+y=i$ is the target
record on its component, and gives a valid dummy full record
on every other ordinary component. Each complete received query
is separately uniform on the same domain for every target.
Since each role's preprocessing state and all its later behavior
are deterministic functions of its local inputs, this proves
perfect privacy of each complete one-server view.

On the target component $y\in E$ is equivalent to rank loss
in $L_y$. Then the raw role has sent $D(r+y)$. Otherwise $L_y$
has rank $d$ and $y+y\odot c(v)$ is in $E$ for every $v\ne0$,
by coordinatewise multiplication by the same $c(v)$.
These offsets give exactly the puncture of $i+L_y$.
Orthogonality over the odd ring gives
\[
 \sum_{x\in i+L_y}D(x)
   =2^{-(p-d)}\sum_{u\in L_y^\perp}(-1)^{u\cdot i}\widehat D(u).
\]
For each $x$, the signed sum has value $2^{p-d}$ if $x+i$
lies in $L_y$, and zero otherwise by pairing opposite signs.
The scale is invertible modulo $Q$. Subtract all puncture
values in the ring to get the canonical target digit and return
its relevant bit. Raw-only bits are recovered directly from their public positions.
Both replies concatenate components in public order.
The client knows all lengths from the public offset sets and
its own masks, so neither reply needs lengths or other headers.
Correctness holds for every database, target and mask.

## Uniform public code and its size

Take the least nonnegative integer $d$ satisfying
$8\cdot4^d3^p\ge5\cdot4^p$. Write $c=\sqrt{5/8}$. All comparisons have $O(p)$ bits.
Build $p$ columns in $\mathbb F_2^d$ one at a time, starting with
an independent uniform column experiment. For a fixed nonzero
$v$ each code bit is fair and
\[
 \mathbb E A=(2^d-1)(3/2)^p.
\]
After a partial assignment, enumerate all $2^d$ possible next
columns and all nonzero $v$. For each candidate sum
$2^{z(v)}$, where $z(v)$ counts zero positions of $c(v)$
among the fixed columns including the candidate. The remaining
random columns multiply all such scores by the same factor
$(3/2)^{\text{remaining columns}}$. Use the least integer column
attaining the smallest score. Its conditional expectation
cannot exceed the preceding one. Thus, with $x=2^{d-\xi p}\in[c,2c]$,
\[
 A\le(2^d-1)(3/2)^p\le x M^\theta<M .
\]
Here $p\ge4$ and $M^\xi\ge(2/\sqrt3)^4>2c$
by squaring the positive quantities. A deficient code would contain
a nonzero kernel message contributing $M$, so rank is $d$.
All code arithmetic
and loop indices have $O(p)$ bits. This elementary exhaustive
column evaluation takes $2^{2d}\operatorname{poly}(p)$ bit
operations. It is subleading since $2\xi<\theta$
(equivalently $3^3>2^4$).

## Joint cost accounting

A raw record costs four probes and a Walsh residue five.
All online data accesses are the stated transfers.
The component's total probes are at most
$4A+5\cdot2^{p-d}\le M^\theta(4x+5/x)$.
With $z=x/c\in[1,2]$ and $s^\theta=3M^\theta$, its
price on the $s^\theta$ scale is at most
$\sqrt{10}\, f(z)$, where $f(z)=(z+2/z)/3$.
In particular $f(z)\le1$ on $[1,2]$ by convexity and
the endpoint values. Each raw-only part of length at
most 32 similarly costs less than $\sqrt{10}s^\theta$,
since $32^\xi=(2/\sqrt3)^5<3<\sqrt{10}$.

Put $\gamma=1/\sqrt3$, $\beta=2/\sqrt3$, and
$K=1/(\sqrt3-1)$. For any distinct binary power partition
of $n$, $\sum s^\theta\le K n^\theta$.
Induct on the number of parts: the largest fraction
$u$ is at least $1/2$, giving the normalized upper
$u^\theta+K(1-u)^\theta$. This is decreasing for
$u\ge1/2$, and equals $K$ at $1/2$.

Denote by $S$ the largest part. If $S/2$ is absent then
$S/n\ge2/3$. Its uniform coefficient is therefore at most
$\sqrt{10}((2/3)^\theta+K(1/3)^\theta)<4.23$.
Indeed $\theta>79/100$ by $3^{50}>2^{79}$.
Then $(2/3)^\theta<73/100$ and $(1/3)^\theta<43/100$
by raising to power 100 and comparing with the
79th powers of the base fractions. Also $K<137/100$
and $\sqrt{10}<3163/1000$ by squaring. The resulting
rational product is below $423/100$.

For successive ordinary components whose lengths
halve, their phases are obtained by multiplying by
$\beta$ and dividing by two whenever the result
would exceed two. This follows from the least
integer dimension rule. Endpoint limits can use
either wrap since $f(1)=f(2)=1$.
The two leading components of lengths $S,S/2$
therefore have normalized price sum
$\sqrt{10}(f(z)+\gamma f(z_1))$ on $S^\theta$,
where $z_1$ is the wrapped phase. This function is
convex between the phase endpoints $1,\sqrt3,2$,
where the expressions inside the factor $\sqrt{10}$
are $14/9,8/(3\sqrt3),14/9$. Hence their sum
has coefficient at most $14\sqrt{10}/9$.

If $S/2$ is present but $S/4$ is absent, and these
leading two are ordinary, use
$u=S/n\ge4/7$ and the tail bound
\[
 \sqrt{10}\bigl((14/9)u^\theta+K(1-3u/2)^\theta\bigr).
\]
It is decreasing because $1-3u/2\le u$ and
$3K/2>14/9$. At $u=4/7$ the remaining fraction is $1/7$.
Use $(4/7)^\theta<13/20$ and
$(1/7)^\theta<11/50$ by the same integer-power test.
With the rational upper values above the result
is strictly less than $423/100$.

If all of $S,S/2,S/4$ are ordinary parts, the leading
three have coefficient
$\sqrt{10}(f(z)+\gamma f(z_1)+\gamma^2 f(z_2))$,
where $z_j$ is the wrapped phase after $j$ steps.
On the intervals with endpoints $1,3/2,\sqrt3,2$,
this expression is convex. The values within the
factor $\sqrt{10}$ at those endpoints are
$101/54,11/6,29/(9\sqrt3),101/54$, using both
equivalent one-sided values at switches.
Their maximum is $101/54$.
If the fourth part $S/8$ is absent, then $u\ge8/15$,
and the normalized upper is
\[
 \sqrt{10}\bigl((101/54)u^\theta+K(1-7u/4)^\theta\bigr).
\]
It is decreasing since $1-7u/4\le u$ and $7K/4>101/54$.
At $u=8/15$ the remaining fraction is $1/15$.
The integer-power bounds $(8/15)^\theta<61/100$
and $(1/15)^\theta<3/25$ give a result below $423/100$.

If all four leading parts are ordinary, add
$\gamma^3 f(z_3)$ inside the phase coefficient.
The new switch is at $3\sqrt3/4$.
In increasing order the endpoints are
$1,3\sqrt3/4,3/2,\sqrt3,2$.
Their values inside the factor $\sqrt{10}$ are
\[
 665/324,\quad 125/(36\sqrt3),\quad109/54,
 \quad191/(54\sqrt3),\quad665/324.
\]
These follow by substitution into $f$ and the wrapped
phases, and their maximum is $665/324$ by squaring.
Convexity on the intervening intervals gives the same bound
for every phase. For $u\in[1/2,8/15]$ the normalized total
is at most
\[
 \sqrt{10}\bigl((665/324)u^\theta+K(1-15u/8)^\theta\bigr).
\]
It is decreasing because $1-15u/8\le u$ and
$15K/8>665/324$. At $u=1/2$ it equals
$\sqrt{10}((665/324)\gamma+K/9)<423/100$.
For the rational comparison use $\gamma<577351/10^6$,
$K<136603/10^5$, and $\sqrt{10}<3162278/10^6$,
each checked by squaring the positive sides.

When $S\le32$, $n<64$ and all bits are direct, so
$T/n^\theta=n^\xi<64/27$. The unhandled $S=64$
case with its next power present has $n\ge96$ and
cost at most $27\sqrt{10}+63< (423/100)\cdot36$,
while $96^\theta>36$ from $(3/2)^{3/4}>4/3$.
The unhandled $S=128$ case with both next powers
present has $n\ge224$. The first two parts cost
at most $(14\sqrt{10}/9)S^\theta$, and the smaller
direct parts at most 63. Here $n^\theta>(3/2)S^\theta$
as $(7/4)^{3/4}>3/2$. This gives normalized total
below $(28/27)\sqrt{10}+63/(40.5\sqrt3)<423/100$.
The unhandled $S=256$ case with all first four powers present
has $n\ge480$. The first three parts cost at most
$(101\sqrt{10}/54)S^\theta$, and the rest cost at most 63.
Since $(15/8)^{3/4}>8/5$ and $S^\theta=81$,
the normalized total is below
$(5/8)((101/54)\sqrt{10}+63/81)<423/100$.
Together these cases prove the claimed all-size bound.

Every probed bit is sent once and the upload has
$2w=O(\log n)$ bits, giving worst-case $C=T+2w$.

Write $\ell=\lceil\log_2(n+1)\rceil$. The actors regenerate the
code and geometry for each component in their charged online
work. For each nonzero $v$, form $c(v)$ in polynomial bit
work, then Gray-scan its free-coordinate subcube with $O(\ell)$
operations per offset, including its explicit address in a
temporary list. Deduplicate via bucket-radix sorting. For
$p\ge4$ use chunks of $\lfloor p/4\rfloor$ bits and a
constant number of passes, allocating and initializing the
$2^{\lfloor p/4\rfloor}$ counters at each pass. For smaller
$p$ a fixed finite sort suffices. A pass costs
$O((A+2^{\lfloor p/4\rfloor})\ell)$, including counter widths,
prefix sums and all addresses. Store counters and offsets in
transient power-of-two padded strides for shift addressing.
Tests and offset scans use
these sorted lists. Walsh roles find null-space bases by
binary elimination and Gray-scan the requested indices.
All reply residues are read by addressed contiguous transfers,
charging their full width in probes and their address length
and data length in bit work. Addresses into component banks
and their base offsets can be formed by binary additions and
shifts since raw strides are four and Walsh strides five.
At most $O(\ell)$ bit operations are used per scan or
transmitted residue, including the sign inner product and
ring addition or subtraction at the client.

For puncture subtraction, the client can enumerate the $2^d-1$
nonzero words and binary-search their offsets in the sorted
public list, with at most polynomial bit work in $\ell$ per
word. Apply the normalization by repeated modular halving
at most $p$ times; halving an odd residue first adds the
odd modulus. Offsets, answers, code arithmetic, bases,
counting, output and intermediate memory addresses are included.
The extra polynomial factors on $2^{2d}$, $2^d$, or constant
counts sum to $O(n^{2\xi}\operatorname{poly}(\ell))$ by
the geometric size sum. This is $o(n^\theta\ell)$.
The scans and transfers sum to $O(n^\theta\ell)$ because
$\sum M^\theta=O(n^\theta)$.
Hence both total server work and client work are
$O(n^\theta\log_2 n)$. No offset list is persistent.

The two physical roles each store only the indicated data
arrays, with no code tables or metadata. Setup.md proves
$P=O(n\log_2 n/\log_2\log_2 n)$ including both copies
and the charged packed Walsh transforms.

## Relation to earlier work

Henzinger and Ragavan's finite-difference approach queries
nearby polynomial evaluations, and their modular-form
approach uses Fourier-sparse cone-delta functions.
Our parent punctured-flat proof instead uses raw punctures
and Walsh coefficients on a query annihilator. We reuse its
recovery identity, separate shared masks and packed transform
idea. The present layout uses radix seventeen, a single Walsh
array per ordinary component, and exact dimension rounding.
A coupled phase bound for the first four binary parts gives
a direct constant on $n^\theta$ and an explicit storage ceiling
for the same protocol. Compared with growing records the
trade is a larger linear storage coefficient and smaller
direct probe order.
