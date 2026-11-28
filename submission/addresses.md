# Charged variable-stride addresses

For positive $a_0=\operatorname{poly}(\ell)$ let
$t=\lceil\log_2(\max(\ell,a_0)+1)\rceil$, $B=2^t$. Make temporary
$a_0z$ ($z<B$) by successive addition, in power-of-two slots
of width $[2t,4t)$. Addresses/payloads $O(t)$ per slot,
initialization $\operatorname{poly}(\ell)$.

Split index into low-first $t$-bit digits, zero pad. Carry $c=0$.
For each $z$ fetch $a_0z$, add $c$, emit low $t$ bits, carry
quotient by $B$ (sum $<a_0B<B^2$ since $c<a_0$).
Shift for slot address; $t$-bit register chunks use $O(t)$
local addresses. $O(t)$ per step incl. transfers. Digits and
carry yield product by base-$B$ identity. $O(\ell/t)$ steps
plus ripple addition of public base give $O(\ell)$ per full
address. Table reads are temporary.
