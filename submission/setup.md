# Charged Walsh setup and deleted-label blocks

The public partition, guards and code generation are
charged before storing any database fields. Public code
work summed over the ordinary powers is
$O((n/r)^{2\xi}\operatorname{poly}(\ell))=o(n)$.
In the raw-only branch the first role makes its raw copy.
In the ordinary branch split the reserved prefix and
make the specified raw copies by contiguous transfers.
These operations take $O(n+\ell)$ bit work.

## Select a transform

For a component with $s=bM<\sqrt n$, or where the
packed-mode guard below fails for any selected prime,
use direct butterflies over the prescribed odd modulus
$Q=2^b+1$. The criterion $s<\sqrt n$ is an integer
comparison of $s^2$ with $n$. Direct mode initializes
canonical $(b+1)$-bit residues and performs $pM/2$
butterflies, forming addresses by addresses.md. It takes
$M\operatorname{poly}(\ell)$ bit operations. The distinct
physical powers of the small components sum to
$O(\sqrt n)$, so this total is subleading. For large
components $p=\Theta(\ell)$ and $b=\Theta(p)$ uniformly.

For a large component use the residue conversion in
crt.md. It gives $O(p/\log p)$ distinct primes of
$\Theta(\log p)$ bits and forms a temporary canonical
array for each prime. If the deterministic prime selection
test fails, also use direct mode for that component.
Both the prime and packed-mode tests pass uniformly for
large components at sufficiently large $n$. Use the
following packed transform on every prime array, then
apply the reconstruction in crt.md. This produces exactly
the canonical spectrum modulo $Q$ specified in proof.md.
Only this resulting spectrum is used for storage recoding.

## Grouped packed Walsh transform

For one prime let $\tau$ denote its bit length and let
$s=bM$ remain the true component size.
For the packed mode set
\[
 B_0=2^{\lfloor\log_2(p/(64\tau))\rfloor},\quad
 W=\tau B_0,\quad g=\left\lfloor(\log_2 B_0)/2\right\rfloor.
\]
If $p/(64\tau)<4$, or $g<1$ or $B_0>M$, use the direct
mode for the whole component. All comparisons are integer. For all sufficiently large $p$ in this branch,
$\tau=\Theta(\log p)$, $B_0=\Theta(p/\tau)$ and
$W=\Theta(p)$ with $W\le p/64$.
The power $B_0$ divides $M$. Group consecutive prime-residue
slots into global words of exactly $W$ bits. For each
word precompute its bit address by sequentially adding
$W$ to a running $O(\ell)$-bit offset. The temporary
directory has power-of-two padded strides so its own
addresses use shifts, and its cost is
$O((M/B_0)\ell)=O(M\tau)$. Each global word read or write
costs $O(p)$ bit operations including the directory
lookup and actual address. The directory is never used
by an online server.

The reduced inputs are already laid out as consecutive
$\tau$-bit canonical fields in these words. Initializing
their fields was charged in the CRT conversion.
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
$O(Mp/B_0)=O(M\tau)$.

Before each group use, build the specified lookup by
enumerating the $2^W$ bit patterns and applying ordinary
butterflies in their appropriate lanes. Replace invalid
input residue fields by canonical zero before computing
these entries. Actual inputs are canonical. Store the
$W$ meaningful output bits in padded power-of-two-stride
lookup cells, so every address is obtained by a shift
and takes $O(p)$ work. The total generation for one prime costs
$2^{p/64}\operatorname{poly}(p)$ summed over all
sweeps. Only one lookup bank is needed at a time.
The factors act on disjoint groups of binary coordinates,
so their composition is exactly the Walsh transform modulo
this prime. The output replaces its temporary residue array.
The $O(p/\log p)$ sweeps and the lookup construction take
$O(Mp+2^{p/64}\operatorname{poly}(p))$ bit operations per prime.
There are $O(p/\log p)$ primes. The sweep cost of one component
is therefore $O(Mp^2/\log p)$, and the combined lookup
construction over all components is subleading.

## Materialize the deleted-label state

In block components scan the output in natural order.
For each block of $D=2^r$ coefficients, clear $D+1$
local flags, mark encountered residues at most $D$,
and choose the first unmarked label. The flags live
in a separate temporary bank addressed by $O(r)$-bit
indices. Its initialization, marking and scan cost
$O(Dr)$ per block. Scan the residues again to write
their coded slots and the single missing-label header
with the charged strides. This costs $O(\ell)$ per
coefficient. In canonical components copy canonical
fields directly. All these scans together cost
$O((n/r)\ell)=O(n)$. Keep exactly the raw, coded and
canonical fields specified in proof.md.

The sum of the CRT and Walsh costs on large components
is $O(\sum M p^2/\log p)=O(n\ell/\log\ell)$ since
$\sum bM\le n$ and $b=\Theta(\ell)$. Including all
public generation, raw copies and direct fallbacks gives
deterministic setup $O(n\log_2 n/\log_2\log_2 n)$.
Prime arrays, conversion constants and packed lookup
banks are transient setup data. No such state is used
by online actors.
