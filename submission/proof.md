# Punctured-flat PIR with a balanced single Walsh array

This is one uniform, stateless-client, single-round two-server
PIR with exact recovery and perfect one-server privacy.
Put $\theta=(\log_2 3)/2$ and $\xi=1-\theta$.
Each server uses at most $2n$ persistent bits and aggregate
state is at most $3n$. For all sufficiently large $n$ it
uses fewer than $3.4n^\theta$ worst-case probes.
The six joint structured envelopes are in bounds-proof.md.

## Public plan and record states

For a nonpower $n$ let $N=2^m$ be its enclosing power
and $u=n/N$. Try the single balanced component in
balanced.md when $u\ge35/64$, using its exact guards.
If the trial fails or is absent, partition $n$ into its
consecutive distinct binary powers.
On this pure plan a part of length at most 32 is
raw-only and always sent by the raw role.
For each larger part of length $s=2^t$, put
$M=s/2=2^p$, and pack two true bits per record
in $R=\mathbb Z/5\mathbb Z$ in integer order.
A pure ordinary component is full. In the balanced
plan the record stride and odd modulus are those of
balanced.md. A physical record represents its logical
image under the matrix there, with public zeros for
missing bits.

The raw role stores exactly the original $n$ bits.
The Walsh role stores one canonical $(b+1)$-bit
residue per coefficient of the logical Walsh transform
in odd modulus $Q=2^b+1$, with $b=2$ in the pure plan.
The pure state has at most $3n/2$ Walsh bits and the
balanced state has at most $2n$ Walsh bits by balanced.md.
Thus both state limits hold for every $n$. No table
of public parameters is persistent. Preprocess and
each online actor independently regenerate the same
plan from $n$, with all work charged.

A public binary linear code $C=\{c(v):v\in\mathbb F_2^d\}$
is constructed below. Write $x\odot c$ for coordinatewise
multiplication, and define
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\mathrm{wt}(c(v))}.
\]
The raw role receives $r$ and sends the full records at $r+x$
for each distinct $x\in E$, ordered by integer $x$.
In the balanced case, use the logical address and send
only true data bits as in balanced.md. The Walsh role
receives $y$. If $L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$ has
dimension less than $d$, it sends the empty reply. Otherwise it
sends all residues indexed by $L_y^\perp$ in binary reflected Gray order of the
coefficients in a canonical row-reduced basis, mapping
physical spectral addresses to the stored logical ones
in the padded plan. A zero-dimensional
code has $E=\varnothing$ and dimension test equality for every $y$.

The client uses a single pair of length-$w$ words, where $w$ is
the largest ordinary $p$ or zero if there are no ordinary parts. At the target's component,
choose a shift word $a$ whose low $p$ bits give the target's physical
record address and whose other bits are zero. For a raw-only target choose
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
The client knows all lengths from the public offset sets,
cutoffs and its own masks, so neither reply needs lengths
or other headers.
Correctness holds for every database, target and mask.

## Uniform public code and its size

For the pure plan take $d=\lceil\xi(p-1)\rceil$ by the least
nonnegative integer with $4^d3^{p-1}\ge4^{p-1}$. All comparisons have $O(p)$ bits.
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
cannot exceed the preceding one. Thus, with $x=2^{d-\xi p}\in[\sqrt3/2,\sqrt3]$,
\[
 A\le(2^d-1)(3/2)^p\le x M^\theta<M .
\]
Here $p\ge4$ and $M^\xi\ge(2/\sqrt3)^4>\sqrt3$
by squaring. A deficient code would contain
a nonzero kernel message contributing $M$, so rank is $d$.
All code arithmetic
and loop indices have $O(p)$ bits. This elementary exhaustive
column evaluation takes $2^{2d}\operatorname{poly}(p)$ bit
operations. It is subleading since $2\xi<\theta$
(equivalently $3^3>2^4$).

## Joint cost accounting

For a pure ordinary component the probe cost
is at most $2A+3\cdot2^{p-d}\le M^\theta(2x+3/x)$.
On the stated interval for $x$ convexity and endpoint
evaluation give $2x+3/x\le3\sqrt3$, hence $T_s\le3s^\theta$.
Raw-only parts satisfy the same bound since
$32^\xi=(2/\sqrt3)^5<3$.

Put $K=1/(\sqrt3-1)$. For a distinct binary power
partition, $\sum s^\theta\le K n^\theta$.
Induct on the part count using largest fraction
$v\ge1/2$, with normalized bound $v^\theta+K(1-v)^\theta$.
It decreases on $[1/2,1]$ since $K\ge1$ and $\theta<1$,
and equals $K$ at $1/2$. In particular all finite
pure fallback cases satisfy a uniform $O(n^\theta)$
probe bound. At powers the single pure part has
$T\le3n^\theta$.

For nonpowers with $u<35/64$, the largest part is $N/2$
and its true-length fraction $v=1/(2u)$ is at least $32/35$.
Thus the pure normalized cost is at most
$3((32/35)^\theta+K(3/35)^\theta)<17/5$.
Indeed $\theta>79/100$ by $3^{50}>2^{79}$, and
$(32/35)^\theta<233/250$, $(3/35)^\theta<29/200$
by integer powers. Also $K<137/100$ and the resulting
rational product is strictly below $17/5$.
On the remaining occupancies balanced.md proves
the exact selected guard and eventual uniform success.
This establishes the direct bound for all sufficiently
large sizes. All probed bits, including true partial
record bits, are sent once. The two masks add $2w$ bits,
so worst-case communication is $C=T+2w$.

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
and their base offsets can be formed by shifts and additions
since the finitely many strides are fixed.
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

The two roles each store only the indicated data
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
idea. The present layout combines balanced logical occupancy
with a single ordinary Walsh array and maps the annihilator
addresses at query time. Its three padded widths and the
pure-power fallback give the direct coefficient with exact
linear state limits. The trade relative to the fixed
four-bit plan is larger allowable linear state and a smaller
proved direct probe coefficient.
