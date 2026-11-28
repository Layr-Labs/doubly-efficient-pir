# Charged packed Walsh transformation

On $M=2^p$ digits of $b$ bits, use $Q=2^b+1$ and
$\upsilon=b+1$ canonical residue bits. Carry, comparison and
correction give $O(\upsilon)$ modular addition/subtraction.
Global addresses, including public array bases and temporary
banks, have $A_{\rm addr}=\Theta(\ell)$ bits.

Use direct addressed butterflies ($pM/2$ of them, total
$M A_{\rm addr}\operatorname{poly}(\ell)$ work) when
$s=bM<\sqrt n$ or the packed guard fails. Small arrays total
$O(\ell\sqrt n)$. The large-array guards hold eventually.
For the packed mode set
\[
 B_0=2^{\lfloor\log_2(p/(64\upsilon))\rfloor},\quad
 W=\upsilon B_0,\quad g=\left\lfloor(\log_2 B_0)/2\right\rfloor.
\]
If $p/(64\upsilon)<4$, or $g<1$ or $B_0>M$, use the direct
mode. All comparisons are integer. Eventually
$p=\Theta(\ell)$ uniformly when $s\ge\sqrt n$.
The width satisfies
$\upsilon=O((\log\log\ell)^a)$ for a fixed $a$ by
proof.md. Thus $B_0=\Theta(p/\upsilon)$,
$\log B_0=\Theta(\log p)$, and $W=\Theta(p)$
with $W\le p/64$.
Group residue slots in $W$-bit words of $B_0$ residues
($B_0\mid M$). Build addresses by adding $W$ successively,
in a shift-indexed temporary directory. Cost
$O((M/B_0)A_{\rm addr})=O(sA_{\rm addr}/\ell)$. Each global
word transfer, with lookup and address, costs $O(A_{\rm addr})$.

Stream $bB_0$ bits per word and insert a high zero per digit.
Local banks have $O(p)$ bits and $O(\log p)$-bit addresses.
Per word $O(A_{\rm addr}+W+B_0\log p)$, total
$O(M(\upsilon+\log p)+sA_{\rm addr}/\ell)$.
Look up the low $\log_2 B_0$ Walsh coordinates per word.
Split other coordinates into groups of $g$, last possibly shorter.

For a group of $g'$ coordinates, $D=2^{g'}$. At each fixed
setting of the other upper coordinates gather the $D$ varying
words. Split each into $D$ fields of $B_0/D$ residues in a
$D$ by $D$ bank. Gather each field column into a $W$-bit word;
the lookup transforms along the varying coordinate group in
each lane. Scatter back by row. Local addresses cost $O(\log p)$
using offsets made by successive additions in a padded directory
of $\operatorname{poly}(p)$ setup per sweep.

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

