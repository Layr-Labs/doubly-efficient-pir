# Charged variable-stride addresses

For addresses into a primary or descendant array,
the positive stride $a_0$ is a record, chain or metadata
stride of size polynomial in $\ell$ by the layout guards.
Multiplying the stride by an $\ell$-bit record index uses a
temporary small-bank digit table. Let
$t=\lceil\log_2(\max(\ell,a_0)+1)\rceil$ and $B=2^t$.
For $0\le z<B$ tabulate $a_0z$ in a padded binary
slot of width the least power of two at least $2t$.
Successive additions of $a_0$ generate the table.
Its $B=\operatorname{poly}(\ell)$ slots have $O(t)$-bit addresses and
$O(t)$-bit contents, so generation and initialization
cost $\operatorname{poly}(\ell)$ bit operations including addresses.
Only this temporary working bank is required.

Split the record index into $t$-bit digits from low to
high, zero extending the final partial digit. Keep a
carry $c$, initially zero. For digit $z$ read the single
table entry $a_0z$, add $c$, emit the lowest $t$ bits,
and retain the quotient by $B$ as the new carry.
Since $z<B$ and $c<a_0$, the sum is below $a_0B<B^2$.
Thus both addressed transfer and arithmetic cost
$O(t)$ per digit, including its padded slot address
formed by a shift. Splitting and concatenating use
contiguous $t$-bit chunks of the input and the output
register banks with $O(t)$-bit local addresses.
The emitted digits followed by the final carry
are exactly the base-$B$ expansion of the product
by the usual carry identity. There are
$O(\ell/t)$ digits. Add the array's public bit
base with an $O(\ell)$-bit ripple addition.
This forms every requested full global address in
$O(\ell)$ bit operations. There is no table probe into
persistent database memory.



In a descendant invocation, form the local full address
by the same procedure using its own $\ell$. Add that
invocation's public base in the ambient $A_{\rm addr}$-bit
address space by one charged ripple addition, and pay
$O(A_{\rm addr})$ for its full addressed transfer when
the payload is $O(\ell)$ bits. The addresses of temporary
word and slice banks are charged as described in the
construction. The ambient charge is carried through
the recursive estimates in proof.md.
