# Charged rare-symbol setup and chunked Walsh sweeps

Use $s=bM$, $M=2^p$, $Q=2^b-1$ and
$\ell=\lceil\log_2(n+1)\rceil$ as in proof.md.
Canonical residues occupy $b$ bits in $[0,Q-1]$.
The output stores precisely that width per coefficient.

For a width group with $K_b>0$, initialize $2^b$
integer counters of $O(\ell)$ bits, scan each original
record assigned to that group, and increment its counter.
Find the least symbol with minimum frequency in increasing
numeric order. Scan the group's records again to write its
occurrence list, padded with zero slots, and write the exact
count and chosen value in the fixed metadata fields.
Addresses and group counters use $O(\ell)$ bits.
The $K_b>0$ case occurs only with the narrower width plan.
For each such width there is a component $2^t$ with
$b<2\xi t$ except at bounded sizes, so the initialized
and scanned frequency tables have total
$O(n^{2\xi}\ell+\operatorname{poly}(\ell))$ bit work.

If $K_b=0$, initialize a transient bitmap of $G_b+1$ bits,
mark all original values in range, and choose the least
unmarked value. This is exactly the least zero-frequency
symbol. It costs $O(G_b\ell+\operatorname{poly}(\ell))$
including addressed flags and the selection scan.
All record scans and recoding together cost
$O(\sum M(b+\ell)+\operatorname{poly}(\ell))$.
For $s\ge\sqrt n$ the width is $\Theta(\ell)$, and these
scans cost $O(n)$. Smaller distinct powers cost
$O(\sqrt n\,\ell)$ in total. Writing the complete
$H=O(n^\theta)$ header with charged operations also fits
the setup bound. The two roles copy their designated
original bits in addressed contiguous chunks at $O(n)$
work. The Walsh role's temporary input holds the recoded
residues, using an equality test and optional decrement.

On $s<\sqrt n$, use ordinary butterflies on entire residues.
One pair costs $O(\ell+b)$ including the two addresses, copies,
ripple-carry addition and subtraction, and the comparison and
correction modulo $Q$. Initializing a part and taking $p$
sweeps costs $O(s\ell^2)$ with these charges, and the small
parts together cost $O(\sqrt n\,\ell^2)$. Compare $s^2$ with
$n$ to implement the size test. The same direct transform is
available when any of the large-mode integer tests below fails.

For $s\ge\sqrt n$, set $W$ to the largest power of two at
most $p/128$, and $g=\lfloor(\log_2 W)/4\rfloor$.
Use the chunked mode when $W$ exists and divides $b$,
$g\ge1$, $W/2^g\ge g+2$, and $2^{g+1}<2^b$.
All of these eventually hold uniformly in the large range:
$p=\Theta(\ell)$, $b=\Theta(p)$, $W=\Theta(p)$ and
$g=\Theta(\log p)$. All computations of these parameters
use integer comparisons. A $W$-bit residue chunk is a contiguous global transfer
with $O(p)$ bit charge, including the address. The chunks
align within each record. Both the $b$-bit residue stride
and the $W$-bit chunk stride are powers of two, so physical
addresses use shifts and additions. All working arrays
are transient.

Divide the $p$ binary coordinates into groups of $g$ coordinates
and a possible shorter group. In the sweep for a group of
size $g'$, write $B=2^{g'}$ and $w=W/B$. For each fixed
assignment of the complement, apply the integer length-$B$
Walsh transform to the $B$ records that vary on this group,
then reduce modulo $Q$. The priority is to process all
$B$ rows in parallel in short bit chunks.

For each successive $W$-bit chunk of the $b$ bits,
read one word from each row. Split each row into $B$
fields of $w$ bits, in little-endian order. Store the fields
in a temporary $B$ by $B$ bank. Assemble the $B$ fields
at each common field index into one $W$-bit input word.
A lookup outputs the $B$ signed integer Walsh values
of that vector of $B$ nonnegative $w$-bit integers.
The $B$ result fields each fit in $w+g'+1$ signed bits.
Store their temporary slots with the next power-of-two
stride, at most $2w$. No sign reduction is used in the table.

Process these field indices in increasing order within
each successive $W$ chunk. For a fixed output row, let
$F$ be the signed transformed field and $c$ its carry
from the preceding field, starting at zero. Emit the least
nonnegative residue of $F+c$ modulo $2^w$ as its provisional
$w$ bits, then set $c\gets\lfloor(F+c)/2^w\rfloor$.
Since $|F|\le B(2^w-1)$, induction gives $|c|\le B$.
Addition, the low bits and the carry use $O(w+\log B)$
bit work by short signed arithmetic and a right shift.
Store carries in a local array, keeping them across chunks.
Place the output low fields in a second local field bank,
assemble each row, and write its low chunk to a separate
provisional global buffer. Each batch includes $B$ field
transfers with $O(\log p)$-bit local indices and
$O(W+B\log p)=O(p)$ bit work, as $B\le W^{1/4}$.
Including the global addresses, one chunk across the $B$
rows costs $O(Bp)$.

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
$O((b/W)Bp+Bb+Bp)=O(Bb)$ excluding the separately charged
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
