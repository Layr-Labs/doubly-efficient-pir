# Charged variable-stride addresses

For addresses into the compact raw and Walsh arrays,
the stride $a_0$ is one of $b,b+1,h,\nu$, at most $\ell$ in the ordinary branch. For smaller
lengths an ordinary bounded-size multiplication suffices.
Multiplying the stride by an $\ell$-bit record index uses a
temporary small-bank digit table. Let
$g=\lceil\log_2(\ell+1)\rceil$ and $V=2^g$.
For $0\le z<V$ tabulate $a_0z$ in a padded binary
slot of width the least power of two at least $2g$.
Successive additions of $a_0$ generate the table.
Its $V=O(\ell)$ slots have $O(g)$-bit addresses and
$O(g)$-bit contents, so generation and initialization
cost $O(\ell\log\ell)$ bit operations including addresses.
Only this temporary working bank is required.

Split the record index into $g$-bit digits from low to
high, zero extending the final partial digit. Keep a
carry $c$, initially zero. For digit $z$ read the single
table entry $a_0z$, add $c$, emit the lowest $g$ bits,
and retain the quotient by $V$ as the new carry.
Since $z<V$ and $c<a_0$, the sum is below $a_0V<V^2$.
Thus both addressed transfer and arithmetic cost
$O(g)$ per digit, including its padded slot address
formed by a shift. Splitting and concatenating use
contiguous $g$-bit chunks of the input and the output
register banks with $O(g)$-bit local addresses.
The emitted digits followed by the final carry
are exactly the base-$V$ expansion of the product
by the usual carry identity. There are
$O(\ell/g)$ digits. Add the array's public bit
base with an $O(\ell)$-bit ripple addition.
This forms every requested full global address in
$O(\ell)$ bit operations. There is no table probe into
persistent database memory.

