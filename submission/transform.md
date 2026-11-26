# Charged packed Walsh transformation

For a component of $M=2^p$ ring digits of width $b$,
put $\tau=b$ for a Mersenne component and $\tau=b+1$\nfor a canonical or auxiliary component. Its input fields are the
full $b$-bit input or recoded digits.
Represent each coefficient by its canonical $\tau$ bits.
Modular addition and subtraction use a carry, comparison
and correction on $O(\tau)$ bits. All global addresses use at most $A_{\rm addr}$ bits,
with $A_{\rm addr}=\Theta(\ell)$, for the whole
layout and its temporary banks. Each array's
address includes its own public base.

In an ordinary component with $s=bM<\sqrt n$,
or when a packed-mode guard below fails, use ordinary
addressed butterflies on whole residues. The $pM/2$
butterflies take $M A_{\rm addr}\operatorname{poly}(\ell)$ bit work.
With at most $O(\ell)$ arrays, the ones below
$\sqrt n$ have total size $O(\ell\sqrt n)$; for larger arrays the
mode guards hold uniformly eventually. For the packed mode set
\[
 B_0=2^{\lfloor\log_2(p/(64\tau))\rfloor},\quad
 W=\tau B_0,\quad g=\left\lfloor(\log_2 B_0)/2\right\rfloor.
\]
If $p/(64\tau)<4$, or $g<1$ or $B_0>M$, use the direct
mode. All comparisons are integer. Eventually
$p=\Theta(\ell)$ uniformly when $s\ge\sqrt n$.
Both primary and auxiliary widths satisfy
$\tau=O((\log\log\ell)^a)$ for a fixed $a$ by
projected-labels.md. Thus $B_0=\Theta(p/\tau)$,
$\log B_0=\Theta(\log p)$, and $W=\Theta(p)$
with $W\le p/64$.
The power $B_0$ divides $M$. Group consecutive residue
slots into global words of exactly $W$ bits. For each
word precompute its bit address by sequentially adding
$W$ to a running $O(\ell)$-bit offset. The temporary
directory has power-of-two padded strides so its own
addresses use shifts, and its cost is
$O((M/B_0)A_{\rm addr})=O(sA_{\rm addr}/\ell)$. Each global word read or write
costs $O(A_{\rm addr})$ bit operations including the directory
lookup and actual address. The directory is never used
by an online server.

Form the first words by streaming $bB_0$ true
input bits per word, appending a high zero bit only when\n$\tau=b+1$. Each word uses a local bank
of $O(p)$ bits, with $O(\log p)$-bit addresses for its
$B_0$ record chunks. The charged work per word is
$O(A_{\rm addr}+W+B_0\log p)$, including local addresses.
Over all words, this initialization costs
$O(M(\tau+\log p)+sA_{\rm addr}/\ell)$,
lower than the main bound below.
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
$O(A_{\rm addr}+W+D\log p)=O(A_{\rm addr})$ including its copies and
addresses, since $D\le\sqrt{B_0}$. Enumerating the
groups and the global word indices has the same charge.
There are $M/B_0$ global words in a sweep and equally
many field-position batches. Thus the sweep costs
$O(M A_{\rm addr}/B_0)=O(sA_{\rm addr}/\ell)$.

Before each group use, build the specified lookup by
enumerating the $2^W$ bit patterns and applying ordinary
butterflies in their appropriate lanes. Replace invalid
input residue fields by canonical zero before computing
these entries. Actual inputs are canonical. Store the
$W$ meaningful output bits in padded power-of-two-stride
lookup cells, so its local offset is obtained by a shift
and a full address is formed in $O(A_{\rm addr})$ work. The entire generation costs
$A_{\rm addr}2^{p/64}\operatorname{poly}(p)$ across
all sweeps. Only one lookup bank is needed at a time.
The factors act on disjoint groups of binary coordinates,
so their composition is exactly Walsh transformation
over the odd ring. The output is one temporary canonical residue
array per component. The $O(p/\log p)$ sweeps cost
$O(sA_{\rm addr}/\log\ell)$ on each large component.
Summing gives $O(nA_{\rm addr}/\log\ell)$. Direct
small-array work is subleading by the $O(\ell\sqrt n)$
size sum. Lookup generation is also subleading since
$p\le\ell$ and there are only $O(\ell)$ arrays. Both
charges include all full addresses.

