# Six-width ranked Walsh retrieval

Let $\theta=(\log_2 3)/2$, $\xi=1-\theta$, and
$\ell=\lceil\log_2(n+1)\rceil$. The protocol is stateless and
uses one request and one reply per role. It is perfectly correct
and private against either role for each $n\ge2$.

Its states are at most $n$ and $n+\lfloor 200n/15063\rfloor$ bits,
respectively, with total at most $2n+\lfloor 200n/15063\rfloor$.
Role zero stores exactly the $n$ input bits. The probe bill is
at most $(194799/50000)n^\theta$. Above or at 384 bits the
communication bill is at most $(15211/4000)n^\theta+2q_*$,
where $q_*$ is the public root-mask bound in analytic-six-width.md.
Below 384 bits the protocol sends the database from role zero
with empty queries. Preprocessing is $O(n\ell/\log_2\ell)$
bit operations. Server online and client work are each
$O(n^\theta\ell)$ bit operations.

## Public plan and states

Partition consecutive real input intervals by analytic-six-width.md.
A group with leading scale $M=2^p$ contains heads of width $w$
at scale $N=2^q=M/2^j$. A head represents its real bits in
$N$ virtual digits $f(z)$ of $w$ bits, low bit first.
Padded fields are public zeros. A reserved head fills only the
allowed records in increasing order. The final partial record,
if any, is also zero-padded. All maps and ranks are public.

Role zero keeps one contiguous copy of the input. For each head
role one stores the unnormalized Walsh transform
$\widehat f(s)=\sum_z(-1)^{s\cdot z}f(z)$ modulo $Q=2^w+1$.
A canonical head keeps $w+1$ bits per field. Other heads group
frequencies in consecutive blocks of height $h$. The zero slot
is canonical, and a missing residue among the other $2^h-1$
slots is represented by an $h$-bit label below $2^h$.
Removing it from the alphabet leaves $2^w$ ranks. The ordinary
packed state uses $w$ bits per rank and $h+1$ extra bits per
$2^h$-slot block. The repaired heads omit selected fields and
use the fixed projected sums in analytic-six-width.md. They
use the same primary label for their remaining ranks. This
document accounts for all state and padding via the per-group
slope $200/15063$. A literal suffix adds no right-side state.
The chosen layouts, dimensions, and all comparisons are
explicit in phase-certificates.md and finite-certificates.md.
State-certificates.md gives the exact local allowance slacks.

## Public code and raw answer

Use the displayed low check of rank $r$, and take the first
$h$ columns of the generator from a deterministic row basis
of its orthogonal kernel, embedded in $d$ rows. This chooses
a map $c:\mathbb F_2^d\to\mathbb F_2^q$ whose remaining
columns are fixed by conditional expectation. Define
\[
 E=\bigcup_{a\ne0}\{z:z\odot c(a)=0\},
\]
where $\odot$ is coordinatewise multiplication. The ordinary
upper bound on $|E|$ is the sum of subcube volumes
$2^{q-\operatorname{wt}(c(a))}$ over nonzero $a$. The high
repaired heads use the certified lower weights for known-zero
raw positions. The exact finite tier instead bounds the
distinct union by its conditional expectation.

For ordinary high heads, each unassigned high coordinate of a
nonzero word contributes mean $3/2$. For the fixed low
columns, averaging the factor $2^{1-x}=(3/2)(1+(-1)^x/3)$
over the low primal kernel leaves precisely the dual subsets.
Thus the bound on the raw bill, including $w$ per record, is
$A(3/2)^q2^d$ with $A=wZ/3^h$ and
$Z=\sum_{a\in D}3^{h-\operatorname{wt}(a)}$ for the dual row
space $D$. This expression includes the zero parameter for
an upper bound. In the high class $h=w$. In a canonical
case $D$ is zero and $A=w$. The repaired weighted expression
replaces $Z$ as derived there.

For each nonzero message $a$, compute the conditional
weighted means $m_0(a),m_1(a)$ assuming that the next code
bit is zero or one. Ordinary remaining bits use the same
independent volume factors. For a sheared reserve head,
compute each bounded product term in its raw weight by multiplying
the ordinary remaining volume expectations by $1/3$ for
each still-unassigned required one bit. A required bit
already fixed to zero makes its term vanish.
A candidate column $b$ gives the score
$$\sum_{a\ne0}\left[
(m_0(a)+m_1(a))/2+(-1)^{a\cdot b}(m_0(a)-m_1(a))/2\right].$$
A Walsh transform computes all scores in
$2^d\operatorname{poly}(\ell)$ bit work per column. Choose
the least minimizing $b$. Uniformly averaging the scores
reproduces the preceding mean, establishing the deterministic
volume bound. Each raw weight is at least $63/64$.
The unweighted sum is therefore at most $64/63$
times the weighted sum. The stated raw guards put it below
$2^q$, so the completed generator is injective. In the exact
tier the rank-counted cap $|E|<2^q$ gives the same implication.

For a request, invert the stated fill layout to find its
virtual record index $i$ and its bit within that digit.
For a literal target put $i=0$. Sample a uniform
bit word $x$ of length equal to the largest $q$ of any head;
send $x$ to role zero and $y=x+i$ to role one, with bitwise XOR
and zero extension of $i$. Apply their low $q$
projections in every head. Role zero sends the records of
$x+E$ in increasing order of the relative offset, reading
only genuine input positions. It also sends the literal
suffix. The client knows all skipped zeros and orders.
If there are no heads both query words are empty.

## Spectral answer and reconstruction

For each projected $y$, set $V_y=\{y\odot c(a):a\in\mathbb F_2^d\}$.
If its rank is less than $d$, send an empty spectral answer.
Otherwise each affine coset of $V_y^\perp$ has
$K=2^{q-d}$ frequencies. The coset with syndrome $\zeta$
consists of those $s$ with $s\cdot(y\odot c(a))=\zeta\cdot a$
for each $a$. Choose the least syndrome minimizing the
count of moved fields and weighted repairs as prescribed for
that head. For a canonical head choose zero syndrome.
In a touched low block the low-column rank is at most
$h-r$, so at least $2^r$ terms are selected there.
Reading the block label once costs at most $h/2^r$ per term.
Averaging moved-slot occupancy over equally sized cosets adds
at most $2^{-h}$ per term. Include the explicit repair
weights for the repaired formats. This gives the stated
right probe charge $B K$. Before level 38 send ranks,
labels and canonical fields in the public order. From
level 38 send the packed canonical reply in packed-replies.md.

If the target head is deficient, a nonzero $a$ has
$y\odot c(a)=0$, so $y\in E$. Its raw reply at relative
offset $y$ is $f(x+y)=f(i)$. Otherwise, using the selected
frequency coset $S$, orthogonality gives
\[
 K^{-1}\sum_{s\in S}(-1)^{i\cdot s}\widehat f(s)
   =\sum_{a\in\mathbb F_2^d}(-1)^{\zeta\cdot a}
        f(i+y\odot c(a)).
\]
The ring has odd modulus, so $K$ is a unit. For $a\ne0$,
the record on the right equals the raw reply at
relative offset $y\odot(1+c(a))\in E$. Subtract all
its signed terms. The remaining residue is the target
digit $f(i)$ and gives its requested bit. A literal
target is already answered by the suffix.

Setup is deterministic and queries are sent together.
Each full query word is uniform by translation. Its
projection, the data-dependent local reads, calculations
and response are determined by that word, the public plan
and the server's own state. Therefore each server's
complete view has the same distribution for all targets.

## Charged work and bounds

The offsets, ranks, quotient and alias indices use
$O(\ell)$-bit addresses. Rare forced zeros are identified
by fixed-width prefix or periodic reserve maps. Generate
each public raw subcube in Gray order, then sort and
deduplicate its addresses by constant-pass radix counting
with chunks of $\lfloor q/4\rfloor$ bits. The number of raw
witnesses is $O(2^{\theta q})$ by the volume guards, and the
radix buckets cost at most $O(2^{q/4})$. Each addressed
transfer, comparison and counter update costs $O(\ell)$.
Count moved slots, weighted repairs and visited repair
blocks for each syndrome by elimination. For the latter
counts use the middle-column quotient and bank prefix
constraints in analytic-six-width.md. This costs
$2^d\operatorname{poly}(\ell)$ per head. Enumerate the
chosen affine coset in high block order using projected
bases and Gray traversal of each low fiber. Process its
$K$ fields at $O(\ell)$ per term, including all rank and
alias accesses. The client regenerates these orders,
lifts the fields, and uses binary search for the $2^d-1$
correction terms at $O(2^d\ell^2)$ addressed bit work.
The residue arithmetic uses bounded width. Both parties
charge all bit copies and public planning.

In growing heads $d=\xi q+O(1)$ uniformly. The exact tier
has bounded $q,d$, so its public computation has a
finite constant bound even when it is reached as a suffix.
Real groups reduce the next scale by at least eight and
there are boundedly many heads per group. Thus the bit
work just described sums to $O(n^\theta\ell)$ for each
online work resource. Fourier setup and streamed layout
formation meet the bound in transform.md and setup.md.
All data-dependent temporary state is discarded after setup.

For group charge accounting, analytic-six-width.md gives
the local state sum and the lower potential drop.
The phase witness tables show the actual common
tuple at each interval, and the exact tier displays
every selected check, dimension and raw count. The
joint group prices telescope to the probe and reply
coefficients stated above. Add the masks once for
communication. Bounds-proof.md gives the exact
structured scores and their supported envelopes.

## Relation to published constructions

The two-server Hasse-derivative construction of Henzinger and
Ragavan described in rules.md retrieves nearby ordinary truth-table
evaluations to reconstruct the derivatives. The later modular-forms
construction described there uses Fourier-sparse cone-delta functions
and matching-vector ideas. Here the first server stores the raw
database and the second stores a packed Walsh representation.
A binary erasure generator determines the raw probes, and the
client recovers the requested bit through a selected spectral coset,
with the raw reply providing the signed correction. The claimed
contribution is the joint analysis of this reconstruction with the
explicit head schedule, codecs, and resource bounds given here.
