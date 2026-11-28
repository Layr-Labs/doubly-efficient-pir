# Charged variable-stride addresses

For $a_0=\operatorname{poly}(\ell)>0$, let
$t=\lceil\log_2(\max(\ell,a_0)+1)\rceil$, $B=2^t$.
Make $a_0z$ for $0\le z<B$ by successive sums, in temporary
power-of-two slots of width $[2t,4t)$. Setup is
$\operatorname{poly}(\ell)$.

Split the index into padded $t$-bit digits low first.
Start $c=0$; fetch $a_0z$, add $c<a_0$, emit low $t$ bits
and retain quotient by $B$ as carry. The sum is $<B^2$.
Local shifts, addresses and transfers cost $O(t)$ each.
Base-$B$ multiplication in $O(\ell/t)$ steps and adding
the public base cost $O(\ell)$ per address.
