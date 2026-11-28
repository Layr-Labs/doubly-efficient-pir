# Charged packed Walsh transformation

On $M=2^p$ digits of $b$ bits, use the stipulated odd modulus and
its canonical residue width $\upsilon$. Carry, comparison and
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
The width $\upsilon$ is bounded by 150 in setup.md. Thus $B_0=\Theta(p/\upsilon)$,
$\log B_0=\Theta(\log p)$, and $W=\Theta(p)$
with $W\le p/64$.
Group residue slots in $W$-bit words of $B_0$ residues
($B_0\mid M$). Build addresses by adding $W$ successively,
in a shift-indexed temporary directory. Cost
$O((M/B_0)A_{\rm addr})=O(sA_{\rm addr}/\ell)$. Each global
word transfer, with lookup and address, costs $O(A_{\rm addr})$.

Stream $bB_0$ bits per word and zero-extend each source digit
from $b$ to $\upsilon$ bits. For the Mersenne main cube
$\upsilon=b$, so that extension writes no extra digit bits.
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

A batch uses $O(A_{\rm addr}+W+D\log p)=O(A_{\rm addr})$
for addressing, enumeration and copies ($D\le\sqrt{B_0}$).
Each sweep has $M/B_0$ words and as many field batches, cost
$O(M A_{\rm addr}/B_0)=O(sA_{\rm addr}/\ell)$.

For each group build a lookup on all $2^W$ patterns by
ordinary lane butterflies, treating invalid residues as zero.
Output cells have padded power-of-two strides, $W$ payload bits and
$O(A_{\rm addr})$ addressed access. Build cost across sweeps
$A_{\rm addr}2^{p/64}\operatorname{poly}(p)$, one bank at a time.
Disjoint coordinate factors compose to Walsh. The $O(p/\log p)$
sweeps cost $O(sA_{\rm addr}/\log\ell)$ per large component,
thus $O(nA_{\rm addr}/\log\ell)$ total. Small-array and lookup
charges are lower order by $O(\ell\sqrt n)$ total small size
and $p\le\ell$ over $O(\ell)$ arrays.
