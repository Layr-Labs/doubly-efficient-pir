# Charged client decoding through the reply order

In each main palette component use the format and
positions in raw-histogram.md and raw-relation-counts.md
when the class-header distinct format passes its guard.
Otherwise use the witness order below.
Each ordinary component returns its raw witness lists in
increasing nonzero message order. The list for $v$ contains
all offsets $z$ with $z\odot c(v)=0$, in the reflected Gray
order of the zero-coordinate bits in increasing coordinate
order. The associated digit address is $x+z$. The count
is exactly $A$ records, including repeated occurrences.
Its length already fits the main plans' raw certificate
$bA$. The finite partition plans retain their distinct
sorted reply lists and their stated certificates.

## Raw server probes and occurrence order

The raw server can retain exactly one data-memory read
per distinct offset. When generating the repeated witness
list, tag each offset with its occurrence ordinal. Both
are at most $p$ bits because $A<M$. Radix-sort those
tagged offsets by offset, using the same constant number
of passes as in proof.md. Scan equal-offset groups and
read the $b$ input bits once for each group. Copy that
value to each tagged occurrence in transient memory.
Sort the value-and-ordinal tuples by ordinal, in another
constant number of radix passes, and emit the fields.
Thus the probes are still at most $b|E|$. The charged
server work is $O((A+2^{p/4})\ell)$, since the tagged
fields each have $O(\ell)$ bits and both sorts pay
their addresses, repeated transient transfers and
bucket initialization. The raw reply can repeat values
and uses the original repeated-volume upper certificate.

## Raw correction positions

For a target component, obtain the base of witness $v$
by summing its preceding public witness lengths. This
takes $2^d\operatorname{poly}(\ell)$ work for all the
witness bases together, including the codewords and
their populations. For an offset in the witness,
extract its zero-coordinate bits. Invert the standard
binary reflected Gray code on this subsequence, from
high bit to low by successive XORs. The resulting
ordinal within the witness and its base give the exact
bit position in the raw response. For rank drop use
the nonzero masked-kernel witness from elimination and
offset $y$. For full rank use offset
$y\odot(1+c(v))$ for each nonzero $v$, and subtract
the digit at its own occurrence. The protocol already
establishes that these are the desired correctors.
This planning takes $2^d\operatorname{poly}(\ell)$
work. The correction positions for full rank are already
in increasing order because they come from consecutive
witness lists. A literal or a rank-drop target requires
just one position.

## Three addressed counter banks

Set
\[
 g=\lceil\log_2(2+\lceil\log_2\ell\rceil)\rceil,\quad
 j_*=\lceil\log_2(g+2)\rceil,\quad
 v=\min(g,\lceil\log_2(j_*+2)\rceil),\quad
 j_2=\lceil\log_2(v+2)\rceil.
\]
For a $j$-bit counter put its low $v$, next $g-v$
and remaining bits into separate banks, truncating
at $j$. A ripple carry crosses banks through fixed
ports. Local bit addresses and scan counters cost
$O(j_2)$, $O(j_*)$ and $O(\log\ell)$, respectively.
The middle is visited at most once per $2^v$ increments
plus one endpoint, and the high bank at most once
per $2^g$ plus one. When present, $2^v\ge j_*$
and $2^g\ge\log_2\ell$. Each bank's ripple scan
visits amortized constantly many slots per increment
in that bank, plus its length for start and end scans.

To discard $s>0$ bits start a $j=\lceil\log_2(s+1)\rceil$
counter at $2^j-s$. Consume one bit from the sequential
port at each increment until overflow. The charged
work is $O(sj_2+j\log\ell)$. The correction positions
and unused component endpoints give the same gaps.
Their preparation and additive charges total
$2^d\operatorname{poly}(\ell)$ per component.

## Walk Gray order with local toggle indices

Use three such banks at each of the at most three
nested walk levels. Precompute each basis vector's
target parity and $k$-bit block projection in the
directory for its tier, using fixed padded strides.
The ordinary counter increments through these tiers.
Its first zero is precisely the reflected Gray toggle
index, so read that tier's local vector and XOR its
$k+1$ bits into the running parity and projection.
There is no need to form the full ordinal per entry.
Emit the zero-counter entry first and stop at overflow
without another toggle. An empty walk index emits
one entry. This preserves the wire order at each tier.

The basis field addresses add $O(\log(k+1))$ bits
to the tier costs. Counter reset work per walk is
$O(2^j(j_2+\log(k+1)))$: each active upper bank's
length times its address cost is at most $O(2^j)$
by the lower-tier powers of two. Low reset work
fits that bound too. Thus the complete walks cost
$O((k+1)(j_2+\log(k+1)))$ per entry amortized.
Copies of outer projections, all transient addresses,
and short-field transfers have these charges.
The nested walk lengths sum to at most three times
the coefficient count. Source-bit addresses and
directory generation cost polynomial work per component.

## Local dictionary and coefficient work

Use the same padded dictionary bank and direct bit
fields: concatenate the $H$-bit row, the $k$-bit field
and the $\lceil\log_2 b\rceil$-bit offset. Keep the row
register through the chunk. The address width is $H+k+\lceil\log_2 b\rceil$.
Here $H=O(B_*)$ in the original and $H=O(r)$
in both compact palettes, while $k,b=O(r)$.
Each addressed bit costs $O(B_*+r)$ operations. This also pays for
loading the bank from serial input, counting fields,
copying short registers and transferring all actual
dictionary bits. Skip unused fields or components
with the gap routine above. No uncharged materialized
reply or random access to the wire is used.

A block-label reply keeps its label through the block.
A canonical reply needs only parity. Signed addition,
deletion inversion, and all field and bit accounting
take $O((b_0+1)(B_*+r+j_2))$ per coefficient, since $b,k=O(b_0)$.
All incoming bits and unused gaps are charged $O(C(B_*+r+j_2))$
plus the polynomial planning terms above. Normalize
once and return the requested bit as before.

At large lengths the total coefficient count
over all main ordinary components is
$O(\sum M^\theta)=O(n^\theta/b_0^\theta)$.
The auxiliary public choices take
$O(n^{3\xi}\operatorname{poly}(\ell))$ work.
Raw-histogram.md, budgeted-prefix.md, raw-span-classes.md,
raw-quotient-types.md and raw-relation-counts.md bound
raw count and position planning by
$O(n^{25/32}\operatorname{poly}(\ell))$,
with both exponents below $\theta$. Combined with
$C=O(n^\theta b_0^\xi)$, the worst client work is
\[
                O(n^\theta b_0^\xi(B_*+r+j_2)).
\]
The factor $B_*+r+j_2$ is $j_*^{o(1)}$ by the width
estimates in proof.md. The finite procedures are unchanged. The uncapped canonical
partition in finite-layout.md has its separate work bound.
