# Punctured-flat PIR with shared bit planes

This is one uniform, stateless-client, single-round two-server
PIR with exact recovery and perfect one-server privacy.
Put $\theta=(\log_2 3)/2$ and $\xi=1-\theta$.
Each server uses at most $(147/32)n$ persistent bits
and aggregate state is at most $(179/32)n$. For all sufficiently large $n$ it
uses fewer than $2.9155n^\theta$ worst-case probes.
The six joint structured envelopes are in bounds-proof.md.

## Public plan and record states

Use the recursive selector of partition.md on the full
consecutive length $n$. The plan has full components, raw-only
bits and at most one balanced padded component. A full
two-bit power component of size $s=2^t$ has $M=s/2=2^p$
physical records over modulus five, with a raw-only
fallback for $s\le32$. The optional one-bit power has
$M=s$ and modulus three. The full three-bit prefix
in partition.md uses modulus nine. Full components have
natural record order. In a padded component a physical
record represents its logical image under $J$, with
public zeros for missing bits.

The raw role stores the original $n$ bits.
For each ordinary component the Walsh role stores
the bit planes and mode directory of planes.md, or
the canonical residue array in the ungrouped fallback.
Both layouts use the same odd modulus $Q=2^b+1$.
Layout choices, addresses and lengths depend only on $n$.
The directory values depend on the fixed database and
are charged as persistent state. The public geometry
is regenerated for setup and by both online actors,
including the client. Partition.md proves state sums.

A public binary linear code $C=\{c(v):v\in\mathbb F_2^d\}$
is constructed below. Write $x\odot c$ for coordinatewise
multiplication, and define
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\mathrm{wt}(c(v))}.
\]
The raw role on mask $r$ sends the full
records at $r+x$ for distinct $x\in E$, ordered by integer
$x$ within each ordinary component. In the balanced case it uses the logical address and
sends only true data bits as in balanced.md. It also sends
any other raw-only components in their public positions.
The Walsh role receives $y$. If
$L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$ has dimension
less than $d$, this component's reply is empty. Otherwise
it sends the annihilator residues in reflected Gray order
of a canonical basis, translating physical to logical
indices where needed. In the bit-plane layout it sends
the complete directory header first, then each residue
using the mode in the header as specified in planes.md.
The fallback layout sends each whole canonical slot.
A zero-dimensional code has $E=\varnothing$ and passes
the rank test on every mask.

The client sends a single pair of separately uniform
common words. The logical projections, reserved bit,
and physical maps in partition.md give a valid
target or dummy position for each component.
The received words have the same full distribution
for every target. Preprocessing and each role's
later behavior depend deterministically on its
own input, so these complete local views are
perfectly private.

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
The component list, raw field lengths, directory field
sizes and number of spectral residues per component
are public given the client's masks. Each coded residue
self-delimits along the received mode's public bit path.
The reply depends only on the local query and state.
Correctness holds for every database, target and mask.

## Uniform public code and its size

For the ungrouped full two-bit fallback take $d=\lceil\xi(p-1)\rceil$ by the least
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

For an ungrouped full two-bit component the probe cost
is at most $2A+3\cdot2^{p-d}\le M^\theta(2x+3/x)$.
On the stated interval for $x$ convexity and endpoint
evaluation give $2x+3/x\le3\sqrt3$, hence $T_s\le3s^\theta$.
Raw-only parts satisfy the same bound since
$32^\xi=(2/\sqrt3)^5<3$.

For a distinct binary power partition, $\sum s^\theta
\le K n^\theta$ with $K=1/(\sqrt3-1)$. Induct on the
part count using largest fraction $v\ge1/2$, with
normalized bound $v^\theta+K(1-v)^\theta$.
It decreases on $[1/2,1]$ since $K\ge1$ and $\theta<1$,
and equals $K$ at $1/2$. This covers pure fallback cases.
The coupled padded phases and recursive rate proof are
in balanced.md and partition.md. The two masks add
$2w=O(\log n)$ bits, and every probed bit is sent once,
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
Raw records and raw-only data use addressed contiguous
transfers. For a spectral field the fixed plane base
plus logical frequency gives each bit address. There
are a bounded number of plane probes and tests. The
mode header is a fixed-width field plus constant radix
arithmetic at label one. These transfers, the variable
bit paths and the client reconstruction of each residue
and its sign take $O(\ell)$ work per residue, including
addresses at both actors.

For a padded raw reply, the client scans its sorted offset list
and computes cumulative counts of true bits sent, including
a partial record. Each count and next logical address use
$O(\ell)$ work, within the existing scan cost. They locate the
raw bits of a requested record, with missing bits zero.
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
The scans and transfers sum to $O(n^\theta\ell)$
for the servers because $\sum M^\theta=O(n^\theta)$.
For the client they sum to the same bound.
The charged scans include all public regeneration,
mode headers and local parsing. Setup.md charges the temporary logical
transforms. Planes.md proves the joint
$O(n(\log_2 n)^2)$ offline bound.

## Relation to earlier work

Henzinger and Ragavan's finite-difference approach queries
nearby polynomial evaluations, and their modular-form
approach uses Fourier-sparse cone-delta functions. The
present construction reuses punctured-flat recovery, raw
offsets and shared masks from the seeded array parent.
Its parent used a charged fixed array plus a deterministic
search for a data-dependent alphabet shift. Here several
modes share ordinary bit planes and three additional low
and star planes. The modal long pairs exactly balance
over residues, with a minimum-long directory computed
by integer zeta transforms. The packed one-bit directory
uses the earlier radix-three header layout.
