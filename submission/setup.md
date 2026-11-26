# Packed Walsh setup and deleted-label blocks

Use the public parameters from proof.md and put $\tau=b+1$.
The raw copy is the consecutive $n$ true bits. For the
logical Walsh transforms the input records are the full
$b$-bit groups in each ordinary component.
Represent each coefficient by its canonical $\tau$ bits.
Modular addition and subtraction use a carry, comparison
and correction on $O(\tau)$ bits. Preparation of the
public codes is included, costing
the corresponding geometric sum of
$2^{2d}\operatorname{poly}(\ell)$ bit operations.
The all-raw branch stores only the raw copy.

In an ordinary component with $s=bM<\sqrt n$,
or when a packed-mode guard below fails, use ordinary
addressed butterflies on whole residues. The $pM/2$
butterflies take $M\operatorname{poly}(\ell)$ bit work.
The components below $\sqrt n$ have geometric total
size $O(\sqrt n)$, and for larger components the
mode guards hold uniformly eventually. For the packed mode set
\[
 B_0=2^{\lfloor\log_2(p/(64\tau))\rfloor},\quad
 W=\tau B_0,\quad g=\left\lfloor(\log_2 B_0)/2\right\rfloor.
\]
If $p/(64\tau)<4$, or $g<1$ or $B_0>M$, use the direct
mode. All comparisons are integer. Eventually
$p=\Theta(\ell)$ uniformly when $s\ge\sqrt n$, $\tau=\Theta(b)$,
$B_0=\Theta(p/\tau)$ and $W=\Theta(p)$ with $W\le p/64$.
The power $B_0$ divides $M$. Group consecutive residue
slots into global words of exactly $W$ bits. For each
word precompute its bit address by sequentially adding
$W$ to a running $O(\ell)$-bit offset. The temporary
directory has power-of-two padded strides so its own
addresses use shifts, and its cost is
$O((M/B_0)\ell)=O(s)$. Each global word read or write
costs $O(p)$ bit operations including the directory
lookup and actual address. The directory is never used
by an online server.

Form the first words by streaming $bB_0$ true
input bits per word, appending the extra high zero bit
of each $\tau$-bit residue. Each word uses a local bank
of $O(p)$ bits, with $O(\log p)$-bit addresses for its
$B_0$ record chunks. The charged work per word is
$O(\ell+W+B_0\log p)$, including local addresses.
Over all words, this initialization costs
$O(M(\tau+\log p))$, subleading to the
$O(M\tau p/\log p)$ main transform.
The raw copy over the whole database is made once,
with $O(n+\ell)$ charged bit work in contiguous chunks.
Apply the Walsh transform to each word's lowest
$\log_2 B_0$ binary coordinates using a lookup table on
$W$ bits. Split the remaining binary coordinates into
groups of $g$ coordinates, with a possibly shorter
last group.

For a group of size $g'$ set $D=2^{g'}$.
For every assignment to all other upper coordinates,
collect the $D$ words varying at these coordinates in
a local bank. Split each word into $D$ fields in order,
each containing $B_0/D$ residues, and write them to a
$D$ by $D$ local array. Gather matching field positions
from the $D$ rows into $W$-bit vectors. A lookup applies
the length-$D$ Walsh transform separately to each of the
$B_0/D$ lanes of such a vector. Disassemble its output
into a new local array, regroup by row and write back
the updated words. The temporary local banks use
$O(\log p)$-bit addresses. For each sweep, precompute the
local field offsets of this fixed layout by successive
addition and store them in a small power-of-two-stride
directory. These local tables cost $\operatorname{poly}(p)$
per sweep and each field address then costs $O(\log p)$
bit work, including that lookup. No constant-stride
multiplication on an unbounded word is assumed.

A row or field-position batch costs
$O(p+W+D\log p)=O(p)$ including its copies and
addresses, since $D\le\sqrt{B_0}$. Enumerating the
groups and the global word indices has the same charge.
There are $M/B_0$ global words in a sweep and equally
many field-position batches. Thus the sweep costs
$O(Mp/B_0)=O(M\tau)=O(s)$.

Before each group use, build the specified lookup by
enumerating the $2^W$ bit patterns and applying ordinary
butterflies in their appropriate lanes. Replace invalid
input residue fields by canonical zero before computing
these entries. Actual inputs are canonical. Store the
$W$ meaningful output bits in padded power-of-two-stride
lookup cells, so every address is obtained by a shift
and takes $O(p)$ work. The entire generation costs
$2^{p/64}\operatorname{poly}(p)$ summed over all
sweeps. Only one lookup bank is needed at a time.
The factors act on disjoint groups of binary coordinates,
so their composition is exactly Walsh transformation
over the odd ring. The output is one temporary canonical residue
array per component. The $O(p/\log p)$ sweeps cost
$O(s\ell/\log\ell)$ on each large component.
The total large-component cost is
$O(n\ell/\log\ell)$ and the smaller work and lookup
generation are subleading by the geometric size sum.

## Streaming state materialization

The temporary canonical spectrum of a component
has ordinary consecutive $(b+1)$-bit fields. Process
one frequency block at a time for $b\ge13$, or one
palette group of 16 blocks at a time for $b=12$.
These units have fixed bounded bit length because
$b\le23$. Use the streaming procedure when the entire
unit fits in $\ell$ bits. The remaining finite lengths
can use fully addressed whole-field transfers and the
same exact recoding and metadata.

Read the spectrum in consecutive $\ell$-bit pages,
with a shorter last page if needed. Join the necessary
incoming chunks in local banks to form each full
processing unit. Buffer a partial unit across a page
boundary. A constant number of $O(\ell)$-bit banks
suffices. Every local field is addressed in
$O(\log\ell)$ bits. For a single-label block clear
$D+1$ local flags, mark the encountered residues and
choose the least unmarked label. This costs
$O(D(b+\log\ell))$ work including initialization.
For a palette group compute its four greedy labels
and fixed selectors as in palette.md, with the same
bound per block up to an absolute constant.

Recode each field with its chosen missing label and
append the $b$-bit slot to a local payload stream.
Append the single-label fields or the complete fixed
palette-group metadata to a separate stream.
Both streams use consecutive $\ell$-bit addressed
writes when full and a possible final partial page
each per component. Arrays have public bases and
the exact compact strides used online.

The local buffer copies, counters, field arithmetic
and every local address cost $O(b+\log\ell)$ per
coefficient. If a local field spans a buffer edge,
split its contiguous transfer into at most two
pieces; each piece pays its address cost. These
charges include the $O(D\log\ell)$ flag work
over each group of $D$ fields. A full addressed
global page transfer costs $O(\ell)$ bit operations
and includes incrementing its public address.
There are $O(M(b+1)/\ell+1)$ pages, including
both streams. All of this costs
$O(M(b+\log\ell)+\ell)$ bit operations.
A canonical fallback can copy its entire canonical
temporary array with the same contiguous page transfers,
which also satisfies that bound. No directory, flag,
page or temporary bank persists. The raw state is
the true contiguous database.

Over all components the streaming cost is
$O(n+n\log\ell/R+\ell^2)$, subleading to
$O(n\ell/\log\ell)$. Therefore the grouped transforms,
public code generation, raw copies and final
materialization together take
$O(n\log_2 n/\log_2\log_2 n)$ bit operations.
