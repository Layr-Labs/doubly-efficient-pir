# Charged rare-symbol setup and chunked Walsh sweeps

Use $s=bM$, $M=2^p$, $Q=2^b-1$ and
$\ell=\lceil\log_2(n+1)\rceil$ as in proof.md.
Canonical residues occupy $b$ bits in $[0,Q-1]$.
The output stores precisely that width per coefficient.

Setup uses one fixed-width class of $G_0$ ordinary
records. If $K_0>0$, initialize a table of $2^b$ frequency
counters of $O(\ell)$ bits. This case has $2^b\le G_0$. Scan the records to
update counts and select the smallest least-frequent value,
then scan again to write its positions and fill the header.
When $K_0=0$ a $G_0+1$-bit bitmap suffices to find the least
missing value, by marking only values at most $G_0$.
Counters use power-of-two padded slots of $O(\ell)$ bits.
All counts, flags, and addresses are charged. The record
scans step forward by the public $b$-bit stride and use
$O(b+\ell)$ bit operations per record. Since $b=\Theta(\ell)$
eventually, the scans, recoding, copies, and counter
initialization all cost $O(n)$. The layout has no data
arrays or header beyond its direct portions if $G_0=0$.

On $s<\sqrt n$, use ordinary butterflies on entire residues.
One pair costs $O(\ell\log\ell+b)$ including the two
arbitrary-stride addresses, copies,
ripple-carry addition and subtraction, and the comparison and
correction modulo $Q$. Initializing a part and taking $p$
sweeps costs $O(s\ell^3)$ with these charges, and the small
parts together cost $O(\sqrt n\,\ell^3)$. Compare $s^2$ with
$n$ to implement the size test. The same direct transform is
available when any of the large-mode integer tests below fails.

For $s\ge\sqrt n$, set $W$ to the largest power of two at
most $p/128$, and $g=\lfloor(\log_2 W)/4\rfloor$.
Use the chunked mode when $W$ exists and $W\le b$,
$g\ge1$, $W/2^g\ge g+2$, and $2^{g+1}<2^b$.
All of these eventually hold uniformly in the large range:
$p=\Theta(\ell)$, $b=\Theta(p)$, $W=\Theta(p)$ and
$g=\Theta(\log p)$. All computations of these parameters
use integer comparisons. For this mode, generate a transient directory containing
the bit offset $bi$ of each of the $M$ records. Generate
it by adding $b$ to a running $O(\ell)$-bit offset.
Directory cells have a power-of-two padded stride of
$O(\ell)$ bits, so a directory address uses a shift.
The total generation is $O(M\ell)=O(s)$.
Each record chunk address uses a directory read and an
addition for its chunk offset, both $O(p)$ bit work as
$p=\Theta(\ell)$ in this range. It is followed by a
contiguous transfer of at most $W=\Theta(p)$ bits.
The directory and all sweep banks are transient.

Divide the $p$ binary coordinates into groups of $g$ coordinates
and a possible shorter group. In the sweep for a group of
size $g'$, write $B=2^{g'}$ and $w=W/B$. For each fixed
assignment of the complement, apply the integer length-$B$
Walsh transform to the $B$ records that vary on this group,
then reduce modulo $Q$. The priority is to process all
$B$ rows in parallel in short bit chunks.

For each successive low-to-high chunk of at most $W$
bits, read one from each row. Pad the last short chunk
with public zeros to length $W$. Split each row into $B$
fields of $w$ bits in low-to-high order, in a temporary
$B$ by $B$ bank. Assemble the $B$ fields at each relevant
common field index into one $W$-bit input word.
A lookup outputs the $B$ signed integer Walsh values
of that vector of $B$ nonnegative $w$-bit integers.
The $B$ result fields each fit in $w+g'+1$ signed bits.
Store their temporary slots with the next power-of-two
stride, at most $2w$. No sign reduction is used in the table.

Process the relevant field indices in increasing order
across chunks. Ignore fields beyond the true final bit.
For a field with $u$ true bits, $1\le u\le w$, it enters
the lookup zero-extended to $w$. Let $F$ be its signed
output and $c$ the preceding carry in this output row.
Emit the least nonnegative residue of $F+c$ modulo $2^u$,
then set $c\gets\lfloor(F+c)/2^u\rfloor$. The input width
implies $|F|\le B(2^u-1)$, so induction from zero gives
$|c|\le B$. At the last partial field this division shifts
by its true width $u$. Hence the provisional low words
contain exactly $b$ true result bits, with the signed carry
at that boundary. Store carries in a small local array
and write the assembled chunks to the provisional bank.
Addition, low-bit extraction and signed division by a
power of two use $O(w+\log B)$ bit work per field.
The total batch costs $O(W+B\log p)=O(p)$ including local
field indices and carries. Including global addresses,
one chunk across the $B$ rows costs $O(Bp)$.

If $L$ is a row's provisional low $b$-bit integer,
its exact signed integer transform is $L+2^b c$ by
the carry recurrence. Since $2^b=1$ in the ring, reduce
$L+c$ instead. It lies strictly between $-Q$ and $2Q$:
$0\le L\le Q$, $|c|\le B$, and the guard implies $B<Q$.
A signed chunkwise addition and at most one correction by
$Q$ produce its canonical residue. For that correction,
first record the sign and comparison with $Q$, then
make a second sequential pass if needed. Each pass processes
$W$-bit chunks with an addressed transfer and ripple carry,
plus a short sign or carry word. The $O(b)$ bit work per
row includes the $O(p)$ per chunk addressing, because
$W=\Theta(p)$. The canonical output uses exactly $b$ stored
bits per row. All input records remain available until
the group finishes, using separate tagged input and output
banks. Only a constant-size bank tag is needed.

The lookup for a group size $g'$ is built before its sweep.
Enumerate every $W$-bit input, compute its signed integer
Walsh values by ordinary butterflies without modular reduction,
and store the padded output fields. Each entry is computed
in $\operatorname{poly}(p)$ bit operations since its whole
input and output are $O(p)$ bits. Lookup addresses are
generated by shifts from the input word because the entry
stride $B$ times the padded field width is a power of two.
One current table bank suffices. A lookup retrieves all
its output bits with $O(p)$ charged work. Thus generation
for all sweeps costs at most $2^{p/128}\operatorname{poly}(p)$.
The small local field banks have binary addresses of
$O(\log p)$ bits, and their power-of-two strides use shifts.
Enumeration and addresses for a $B$-row group cost $O(Bp)$.

A group of $B$ records costs
$O(\lceil b/W\rceil Bp+Bb+Bp)=O(Bb)$ excluding the separately charged
lookups' construction. Hence a whole sweep costs $O(s)$.
Integer Walsh group factors followed by modular reduction
are exactly the corresponding factors over the ring, and
the groups cover all physical coordinates. The final array
is the ordinary Walsh transform, with the stated residue
width and natural record order. The $O(p/\log p)$ sweeps
over large components sum to $O(n\ell/\log\ell)$, as
$p=\Theta(\ell)$ there. All temporary table generation sums
to $O(n^{1/128}\operatorname{poly}(\ell))$. Small direct work,
threshold exceptions, rare-symbol search, and all copies satisfy the
same asymptotic budget. This gives the claimed setup bound
with complete bit costs and no persistent lookup tables.
