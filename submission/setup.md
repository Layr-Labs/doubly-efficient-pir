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
$p=\Theta(\ell)$ uniformly when $s\ge\sqrt n$, $\tau=\Theta(\log_2\ell)$,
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
$O(\ell+W+B_0\log p)=O(p)$, since
$B_0=\Theta(p/\tau)$ and $\tau=\Theta(\log p)$.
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

## Materialize the deleted-label state

For a selected block component scan its temporary
spectrum in natural frequency order. For each block of
$D$ coefficients, clear $D+1$ local flags, mark every
encountered residue at most $D$, and choose the first unmarked
value $j$. A canonical component copies its fixed-width
coefficients directly with addressed transfers. The flags use
$O(\log D)=O(\log\ell)$-bit addresses. They are cleared,
scanned and recycled for each block, so their total work
is $O(G_0\log\ell)$ with $G_0$ the number of stored
coefficients. A second pass over the block writes each
$b$-bit coded residue and writes the $h$-bit block header,
using the codec in proof.md. Each pass uses $O(\ell)$ bit
work per coefficient including its addressed transfers.
This costs $O(G_0\ell)=O(n\ell/r)$, within
$O(n\ell/\log\ell)$ because $r=\Theta(\log\ell)$ and each width is at least $r$.
Keep only the specified raw state, coded slots and
block headers. Including public generation gives the
joint preprocessing upper $O(n\log_2 n/\log_2\log_2 n)$.
