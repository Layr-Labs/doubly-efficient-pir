# Two-server PIR from punctured binary flats

We give one uniform single-round two-server protocol with
a stateless client. Set
\[
 \theta=\tfrac12\log_2 3,\qquad \xi=1-\theta.
\]
Let $\lambda=\log_2(3/2)$. The actual total
worst-case server probe count is $O(n^\theta)$.
Each persistent state and their aggregate
use $O(n)$ bits. Total setup bit work is
$O(n\log_2 n/\log_2\log_2 n)$ asymptotically.
A growing raw component stores exactly its true bits in logical order.
Small eligible components may instead use
two-probe parity tables with the same
common mask privacy. A public grouping of
eligible small pieces shares one table per
group and preserves the common upload width.
The Walsh role encodes fields of $2^{24}$ residues
for one-bit records or $2^{23}$ residues otherwise,
in the exact rounded radix entropy width. The
fixed parity spaces and independent orientation
keys are certified in fixed-prefix-certificate.md.
A guarded compact power option uses eight residues
per entropy field and the same nested syntax.
The nested radix certificate shares the spectral
low arrays while retaining the same exact field
probe count for each top coset. The compact power
option has at most $2595n$ aggregate persistent
bits on its selected lengths.
On growing components, the raw reply sends each true
offset record at most once. A charged intersection
list finds repeats and the client ranks the resulting
shortened sequence exactly. The public selector prices
the deduplicated full hash buckets and uses the true
capacity of the partial bucket.
The extra sparse-completion trial has
a deep bucket price within
$O(M^{1-\theta}p^2)$ of the worst raw
count on a physical cube of $M$ records.
For two padded components with deep
profiles, a middle-level profile selects
a common-mask offset and a deeper scan
reevaluates that offset.
A rank-pruned downset scan generates each repeat marker once. An exact convolution
of weight polynomials evaluates the pair moments
for all prospective columns in $2^d\operatorname{poly}(p)$
work at physical code dimension $d$.
Client witness ranks use linear feasibility
at each bit of the least witnessing message.
Communication obeys
$C(n)=T(n)+2w(n)$ with $w(n)=O(\log_2 n)$. Server and client online bit work are both $O(n^\theta\log_2 n)$.
All hold jointly
for the same public plan, every database and target, and
every branch of the finite client randomness.

The large components use the growing packed
queries in scalable-packed.md, with the
recovery identity below. The earlier finite
layouts retain their original algorithms.

## Relation to published constructions

Henzinger and Ragavan's finite-difference construction
uses Hamming-ball queries to nearby polynomial evaluations.
Their modular-form construction uses Fourier-sparse
cone-delta identities. This construction pairs a raw reply
on punctured binary affine flats with an odd-ring Walsh
reply on the query annihilator. This refinement
materializes only reachable raw orientations and
packs larger Walsh fields with uniform range
normalization and charges each explicit address.

## Record component and recovery

A component of real length $s$ bits uses one of
$b=1,2,3,5$ and packs consecutive
groups of $b$ bits as digits in
$R_b=\mathbb Z/(2^b+1)\mathbb Z$. Public zeros fill the last
record and an address cube of size $M=2^p$. The actual
target is the bit inside physical record $i$. Standard layouts
use consecutive record addresses. The balanced layout in
balanced-order.md maps logical records into physical addresses
by a public bijection. All domains used
below have $bM=\Theta(s)$ except the singleton convention
which needs no masks. The raw server stores the real bits
in the respective layouts. Growing layouts also store the
raw orientations in scalable-packed.md. The other server
stores a representation of
the Walsh transform of the padded record vector $D$:
\[
 \widehat D(u)=\sum_x D(x)(-1)^{u\cdot x}.
\]
All sums and products in this formula are in $R_b$.
Powers of two are units in this ring.

A public binary linear code $C=\{c(v):v\in\mathbb
F_2^d\}$, with rank $d$, gives
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A^-=\sum_{v\ne0}2^{p-\mathrm{wt}(c(v))}.
\]
Here $\odot$ denotes coordinatewise multiplication.
Every selected code below has $A^-<M$; thus $E$ is
proper. The client samples $r$ uniformly on
$\mathbb F_2^p$ and sends $r$ and $y=i+r$ to the
raw and Walsh roles, respectively. The raw response
provides each record $D(r+x)$ for $x\in E$ in a
public order. Growing and legacy layouts omit known raw zeros.
The growing layout sends one copy per real offset
and uses exact prefix ranks to interpret its shortened response.
If $y\in E$,
this already includes the desired record, and the
other response is empty.

If $y\notin E$, the space $L_y=y\odot C$ has dimension
$d$. For each nonzero message, $y+y\odot c(v)$ lies in
$E$ and differs from $y$. Hence every bit needed from
the puncture of $i+L_y$ is in the raw response. The
Walsh role sends exactly the coefficients on
$L_y^\perp$, using a layout specified below. By
orthogonality their signed sum, scaled by $2^{-(p-d)}$,
is the ring sum of $D$ on $i+L_y$. Subtract the puncture
to recover the record and select its target bit.
Both queries separately have uniform marginals.
All preprocessing and reply computations are
deterministic from each role's local input. Thus full
one-server privacy and correctness are exact, including
every local address and adaptive decision.

## Earlier raw maxima and uniform public codes

The following enumeration applies to the legacy layouts.
The growing layouts use the charged scoring and block
enumeration in scalable-packed.md.

Each set making up $E$ is a coordinate down-set.
For any two down-sets $E,I$, the intersection size
$|(r+E)\cap I|$ is maximized at $r=0$. To see this,
clear each changed coordinate of $r$ in turn.
Within each pair along that coordinate, the two
inclusion indicators of either down-set are in
decreasing order, so aligned products sum to at least
swapped products. For the standard address order, each record bit plane's
real addresses are an initial integer interval, which is a
down-set. Consequently the exact total raw maximum is
\[
 B=\sum_{x\in E}\min\{b,\max(0,s-bx)\}.
\]
For standard layouts compute this by scanning the distinct
public offsets. Balanced-order trials instead use the uniform
raw upper from balanced-order.md.

For an ordinary code with no prescribed columns,
independent uniform columns give
$\mathbb E A^-=(2^d-1)(3/2)^p$. Use deterministic
conditional expectation to choose them. For a fixed
nonzero message each new binary code bit is uniform
when its column is random. In any stage, after fixing
remaining expected factors, compute that message's two
forced scores for its new bit. Half their difference
is a coefficient of $(-1)^{v\cdot g}$ for the trial
column $g$, and their half sum is column-independent.
An integer Walsh transform of these coefficients,
after clearing powers-of-two denominators, gives
all comparisons in $2^d\operatorname{poly}(p)$ bit
operations over all stages. Use the least minimizing
column. Both ordinary and weighted prefix scores
are discussed with the layout choices in layouts.md.
Multiplicity counts and all accumulators have $O(p)$
bits. A moment bound $A^-=O(M^\theta)$ suffices for
every admitted candidate used below, because
$d=\xi p+O(1)$ for the attempted dimensions.

Enumerate raw offsets for each nonzero message by a
Gray scan toggling the free coordinates of its zero
subspace. Use addresses of $O(\log_2 n)$ bits and a
stack/list of coordinate unit masks, charging that
width per emitted word. Sort and remove duplicates
with a constant number of direct bucket-radix passes.
For example when the list has length below $M^\theta$,
split each address into chunks of $\lfloor p/8\rfloor$
bits and use prefix-summed bucket counts, whose
full initialization is $o(M^\theta)$. Maintain
addresses, reads, writes, and counts at the full
charged address width. This costs
$O(M^\theta\log_2 n)$ for the whole public list.
A query tests $y$ in that list, constructs a basis
of its annihilator by binary elimination, and uses
a Gray scan for residue and chunk indices, with at
most a constant number of word operations per
requested site. These computations and every
charged data probe cost $O(M^\theta\log_2 n)$
in the claimed bit model. The client regenerates
the public lists and schedules and charges its
reply parsing and reconstruction the same way.

## Setup and one public plan

The batched transform in batched-setup.md applies at large
widths, with the growing layout scans in scalable-packed.md.
The earlier bounded-width setup follows.
The raw role stores the real $s$ bits. The base
Walsh layout uses fixed-width residues; improved
layouts appear in layouts.md. Setup evaluates each
constant-ring Walsh transform in bit planes. Pack
each plane into blocks of a power-of-two width of
order $p$. An addition or subtraction on two rings
of constant alphabet size uses a fixed Boolean
circuit on their planes. The corresponding operation
on all slots of one block therefore costs $O(p)$
bit operations, including the addresses and writes.
Stages whose toggle bit is below the block width
use a fixed within-block mask and shift, charged
at $O(p)$ per block. Others pair appropriate
blocks and use the same lane arithmetic. There
are $O(M/p)$ blocks and $p$ transform stages,
giving $O(Mp)$ setup bit work for the transform.
Each fixed number of addressed per-residue
layout scans costs $O(Mp)$ as well. Temporary
working arrays are released after setup.

For a top-level size, choose a single public plan
of smallest specified direct probe upper from the
component and split trials in layouts.md and rates.md.
For the growing layout the separate reply bound
is given in scalable-packed.md. On an equal direct
upper, prefer a plan without a fixed capped prefix.
Within each class, use lower state, then lower fixed
upload, then a fixed public trial order. Only the selected states are built. The
plan depends on $n$, never on the database or target.
It is recomputed by each online actor, including the
client, within its charged bit-operation budget.
For every selected component the code parameters,
binary widths and nested record ordering are known
from its public plan. The component's query and
response syntax is fixed by that plan.

For the independent-mask comparison plan, the client
uses the desired within-component index at its
target component. Each other component gets a
full-support dummy index, chosen by reducing a
fixed number of fair bits modulo the component
length. Independently sample the component masks.
Concatenate each role's query components and each
role's replies. The client knows all component
lengths and masks, and the possible variable
records in layouts.md are self-delimiting.
A length-one part costs one raw probe and bit,
with no query and no Walsh state. The product of
uniform marginals gives complete one-server view
privacy. The targeted component's correctness
is unchanged. The dummy full-support property
also permits worst-case executions on different
components to coexist. The final mask sharing of
shared-queries.md is applied after all these public
comparisons and preserves their direct upper bounds.

Each considered partition may start with a fixed
prefix of at most two parts. The remaining lengths
decrease geometrically up to a final tail. Their
combined length is $n$. The charged public
planning uses the costs in scalable-packed.md
and rates.md for the growing and legacy parts
respectively. The growing materialized state and setup bounds
are established in scalable-packed.md,
including all layouts and global addresses. Every large selected
plan has a component of size $\Theta(n)$ (possibly padded).
Indeed fixed prefix parts have fixed length ratios,
and without a fixed prefix the first binary digit
or the padded tail containing it is of that size.
Its nonempty Walsh branch uses
$\Theta(n^\theta)$ residues and at least a
constant positive number of bits per residue.
A legal target and mask can realize that
branch. The actual worst case is therefore
$\Theta(n^\theta)$. The packed online proof
charges all work jointly for the two roles and client.
