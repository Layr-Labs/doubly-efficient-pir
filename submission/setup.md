# Grouped Walsh setup with short limbs

Use the public partition and code from proof.md.
Check the public layout, codes and state guards first.
Copy the specified raw data and split the reserved
prefix as in proof.md. These contiguous copies take
$O(n+\ell)$ charged bit operations.
The codes and digit banks cost
$O((n/r)^{2\xi}\operatorname{poly}(\ell))=o(n)$ in total.
In the all-raw branch no transform is needed.

A component has $M=2^p$ records of $b$ bits
and true size $s=bM$. Work with canonical residues
of $\tau=b+1$ bits modulo $Q=2^b+1$.
If $s<\sqrt n$ or a guard below fails, initialize
these fields and use direct modular butterflies.
Each of its $pM/2$ butterflies is charged $O(\ell)$
work, including the address strides in addresses.md.
The powers of all components with $s<\sqrt n$ sum
to $O(\sqrt n)$. For all larger components,
$p=\Theta(\ell)$ and
$b=\Theta(\ell)$ uniformly. Moreover $b+1<\ell/2$
eventually, since $b<2r$, $r=\xi\ell+O(1)$ and
$\xi<1/4$. This gives $b+1\le p$ in these components
at sufficiently large lengths because
$p\ge\ell/2-O(\log\ell)$.

## Temporary words and coordinate groups

Let $t=\lceil\log_2 p\rceil$ and suppose $\tau\le p$,
$b\ge t$ and $p/(64t)\ge2$. If any test fails take
the direct branch. All these guards pass uniformly
in the large components at sufficiently large $n$.
Let $B_0$ be the largest power of two with
$B_0\tau\le p$, and set $W=B_0\tau=\Theta(p)$.
The file of temporary canonical residues is arranged
as contiguous fixed-width $W$-bit words, with $B_0$
consecutive records in each. Here $B_0$ divides $M$.
Precompute public word bases by incrementing the
global $O(\ell)$-bit address by $W$ and place them
in power-of-two padded entries. Every word transfer
including its address costs $O(p)$, and generating
the directory costs $O((M/B_0)p)=O(M\tau)$.
The directory is used only in setup.

Load each initial word from its corresponding
contiguous $bB_0$ bits, extend each input record
with the extra zero bit and store its canonical
field. A local bank uses $O(\log p)$-bit addresses,
and the charge to initialize a word is $O(p)$
since $b\ge t$. On each word perform the first
$\log_2 B_0$ coordinate stages directly in a
local bank. Each modular butterfly charges
$O(\tau+\log p)=O(\tau)$ bit operations.
Generating the local field offsets is public
polynomial work, so the total charge for these low
stages including transfers is $O(M\tau(1+\log p))$.

The remaining coordinates index the words.
Partition them into full groups of
\[
 g=\left\lfloor\log_2(p/(64t))\right\rfloor
\]
coordinates and one possibly shorter group.
In that last group one can load the varying words
into a local bank and apply the fewer than $g$
stages directly to their fields. The group charge
is $O(M\tau(1+\log p))$ including transfers.
The rest of the proof charges a full group.

## One full group's short transforms

Set $D=2^g$, so $Dt=\Theta(p)$ and $Dt\le p/64$.
Build a lookup table for the integer length-$D$
Walsh transform on $D$ unsigned $t$-bit digits.
Enumerate all $2^{Dt}$ input bit patterns and
compute their output by direct signed butterflies.
Each output field needs at most $t+g+1$ signed bits,
including the sign. Store the output vector in a
padded power-of-two stride. Each padded address and
result read costs $O(D(t+g+1))=O(p)$ including
the shift that forms the address. The table can be
used in every full group, and its public setup cost
is at most $2^{p/64}\operatorname{poly}(p)$.

Fix an assignment to word coordinates outside the
group, and load the $D$ varying global words into a
local bank. A row is one word; it has $B_0$ canonical
fields or lanes. In each lane split the $\tau$-bit
field in every row into $J=\lceil\tau/t\rceil$
unsigned $t$-bit limbs, zero-extending the last.
For each lane and limb index, gather those $D$
limbs in word-index order, apply the lookup, and
scatter the resulting signed fields to the
corresponding rows of a second local bank.
The banks have polynomial size in $p$. Precompute
all their field addresses in power-of-two padded
directories via ordinary integer arithmetic in
polynomial work before processing the assignments.
The field indexing per transfer then costs
$O(\log p)$, including the directory address.
Each gather, lookup and scatter costs $O(Dt)=O(p)$.
Across $B_0J$ such operations the cost is
$O(DB_0\tau)$, since $Jt=O(\tau)$.

For each lane and output row let $u_j$ denote its
signed transformed limb at position $j$.
The integer Walsh result is $Z=\sum_j2^{tj}u_j$
by linearity, and $|Z|\le D2^b$ because the
input residue values lie in $[0,2^b]$. To combine
the limbs start with zero carry. At step $j$
add the current carry to $u_j$, emit the canonical
low $t$ bits and retain the floor quotient by $2^t$
as the next carry. The invariant $|c|\le D$
holds because $|u_j|\le D(2^t-1)$. All signed
steps fit in $O(t+g)$ bits. The final carry gives
the sign extension, so the signed integer is
formed in $O(Jt+g)=O(\tau)$ operations including
its charged local chunk and field addresses.

To reduce modulo $Q$, write the signed integer as
$Z=z+2^b v$ with $0\le z<2^b$, using the
low $b$ bits and floor quotient. Since $|v|\le D$
and $b\ge t\ge g$, the equivalent integer $z-v$
becomes the canonical residue after at most
one addition or subtraction of $Q$. This
costs $O(\tau)$ bit operations. Regroup all
canonical residues by row and write the $D$ words
back. Addressed global loads and writes cost $O(Dp)$,
as does the charged local work $O(DB_0\tau)$.
Enumerating outside assignments and varying word
indices costs $O(p)$ per word, included here.

There are $M/(B_0D)$ assignments outside each
full group, so the entire sweep costs $O(M\tau)$.
Every update equals the integer Walsh transform on
its group reduced back to canonical residues.
The factors along the disjoint coordinate sets compose
to the required full transform modulo $Q$.
There are $O(p/\log p)$ full groups. The initial
and last-group direct operations and all lookup
generation are subleading. This gives
$O(M\tau p/\log p)$ main work per large component.

## Materialize the persistent state

Scan each temporary canonical spectrum in natural
frequency order. For each coded block of $D_0=2^r$
coefficients clear $D_0+1$ local flags, mark
encountered labels at most $D_0$, and select the least
unmarked label. Each flag access costs $O(r)$ bit
work, including its local address, giving $O(D_0r)$
per block. Another scan writes the header and coded
slots using the charged strides. In canonical
components copy the uncompressed residues.
Global field transfers cost $O(\ell)$ each, giving
total $O(n\ell/r)$ for the scans and field writes.
All temporary directories, word arrays and lookup
banks are discarded.

Summing $O(M\tau p/\log p)$ over large components gives
$O(n\ell/\log\ell)$ since $\sum bM\le n$.
The smaller transforms, code and table generation
sum to subleading work because the physical powers
strictly decrease. The resulting deterministic total is
$O(n\log_2 n/\log_2\log_2 n)$ bit operations.
