# Punctured-flat PIR with predictable-bit omission

This is one uniform, stateless-client, single-round two-server
PIR with exact recovery and perfect one-server privacy.
Put $\theta=(\log_2 3)/2$ and $\xi=1-\theta$.
Each server uses at most $(891/32)n$ persistent bits and aggregate
state is at most $(923/32)n$. For all sufficiently large $n$ it
uses fewer than $2.947n^\theta$ worst-case probes.
The six joint structured envelopes are in bounds-proof.md.

## Public plan and record states

Use the recursive public selector in partition.md.
It has full components, raw-only bits, and at most
one balanced padded component from balanced.md.
On a full two-bit component of power size $s=2^t$
use $M=s/2=2^p$ physical records over modulus five,
with a raw-only shortcut for $s\le32$.
The optional one-bit power component has $M=s$ and modulus three.
The optional full three-bit component in partition.md
uses modulus nine. All full components have natural
record order. In the padded component a physical
record represents its logical image under $J$,
with public zeros for missing bits.

The raw role stores exactly the original $n$ bits.
The Walsh role stores the fields of the logical
Walsh transform described in fields.md, or the ordinary
fixed-width array on a finite fallback. In either case
the residue modulus is the same odd $Q=2^b+1$.

The state sums are proved in partition.md.
No table of public parameters is persistent.
Preprocess and each online actor independently
regenerate the same plan from $n$ with all
work charged.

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
dimension less than $d$, it sends the empty reply. Otherwise the ungrouped reply sends the annihilator residues
in binary reflected Gray order of a canonical basis. The packed
reply sends the strategy header for each omitting variant.
It then sends the decodable field sequence per top coset
in complement Gray order, using omissions.md
as specified in fields.md, recovering the same residues at the
client. Physical indices map to logical ones as in balanced.md.
A zero-dimensional
code has $E=\varnothing$ and dimension test equality for every $y$.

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
The offsets, cutoffs and masks give the public component,
field and top-coset counts. The client parses each variable
spectral field from the strategy header and its received bits
as in omissions.md. The raw fields and ungrouped spectral
fields have public lengths.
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
Raw records and fields with fixed read order use addressed
contiguous transfers, charging all transferred bits and their
addresses. Each strategy-dependent top or child field uses one
address per probed bit and omits bits when its rule determines
them. Each such field has constant width, so its total address
and test work is $O(\ell)$. The directory header also has
constant width. Addresses and component bases use shifts and additions
for the fixed strides.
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

The two roles store the indicated data arrays, including
the spectral strategy directory charged in omissions.md.
Public code and other geometry are regenerated. Setup.md proves
$O(n\log_2 n/\log_2\log_2 n)$ for its packed Walsh transforms.
The exact directory computation in omissions.md gives joint
$P=O(n(\log_2 n)^2)$, with all global addresses included.

## Relation to earlier work

Henzinger and Ragavan's finite-difference approach queries
nearby polynomial evaluations, and their modular-form
approach uses Fourier-sparse cone-delta functions.
Our parent punctured-flat proof instead uses raw punctures
and Walsh coefficients on a query annihilator. We reuse its
recovery identity, separate shared masks and packed transform
idea. The layout uses four-residue fields whose top entries
admit predictable-bit omission under a selected read strategy.
At labels one, padded two and three a last quotient determines its
child low field. Six read modes cover every hard label-three
symbol using a syndrome-zero code and seven extra holes. At label five the same mode selects predictable
bits in the top word and in the restricted last-quotient child
codebook. The padded two-bit option has a seven-coordinate
parity prefix and quotient-assisted child fields. The full
two-bit option uses six prefix coordinates and one ten-bit
top word, with five explicit
decision trees to omit a bit in at least three modes.
A batched transform computes every query's best strategy
with quasilinear preprocessing. The one-bit layout packs
its strategy indices into shared radix-three blocks.
