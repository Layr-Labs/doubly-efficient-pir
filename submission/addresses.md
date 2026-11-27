# Charged variable-stride addresses

For a positive stride $a_0=\operatorname{poly}(\ell)$ put
$t=\lceil\log_2(\max(\ell,a_0)+1)\rceil$, $B=2^t$. Generate
$a_0z$, $0\le z<B$, by successive addition in temporary slots of
power-of-two width at least $2t$ and below $4t$. Addresses and
payloads cost $O(t)$ per slot, initialization $\operatorname{poly}(\ell)$.

Split the $\ell$-bit index into low-first $t$-bit digits, padding
the last with zeros. With carry $c=0$ initially, read $a_0z$ for
digit $z$, add $c$, emit the low $t$ bits and retain the quotient
by $B$. Since $c<a_0$, each sum is below $a_0B<B^2$.
Shift to form the slot address and use contiguous $t$-bit
register chunks with $O(t)$ local addresses. Each step costs
$O(t)$, including transfers. The emitted digits and final carry
are the product by the base-$B$ carry identity. Over $O(\ell/t)$
steps and a ripple addition of the public array base, each full
address costs $O(\ell)$ bit operations. All table reads are temporary.
