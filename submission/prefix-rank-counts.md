# Public rank counts inside raw bins

Use $p,d,a,q$ from raw-histogram.md. Place the first $d$
independent columns (by original rank-increase scan) high,
filling $a$ positions with the first remaining columns.
Sort each group by original ordinal. Since $d\le\xi p+1/2$
and $p\ge5$, $d\le a=\lceil7p/16\rceil$. Only raw reply
order changes.

In a bin the selected high columns span $R$. Low choices are
raw exactly when their images fail to span the $k=d-\dim R$
dimensional quotient. Call a bin easy if $k\le h_*=\lfloor\sqrt p\rfloor$.
Other bins send their exact count.

## Exact counts when the quotient dimension is small

For each subspace $S$ of the $k$-dimensional quotient $V$,
$F(S)$ counts low choices selecting only columns in $S$.
It is $2^{|\{i:g_i\in S\}|}$ without a range restriction.
Below a specified ordinal, count free-bit completions at each
first differing bit, forcing columns outside $S$ to zero.
For exact-span counts $G(I)$, $F(S)=\sum_{I\le S}G(I)$.
Set $\mu(V,V)=1$, $\mu(S,V)=-\sum_{S<T\le V}\mu(T,V)$
and compute $G(V)=\sum_{S\le V}\mu(S,V)F(S)$.
The coefficient of $G(I)$ is $\sum_{S\ge I}\mu(S,V)$,
one at $V$ and zero otherwise. Subtract from the range size
for the exact raw count (zero at $k=0$).

Weights depend on codimension by the subspaces of $V/S$.
Count dimension-$j$ subspaces by dividing the ambient count
of ordered independent $j$-tuples by that in dimension $j$.
Enumerate canonical echelon forms in order; there are at most
$(k+1)2^{k+k^2/4}$. Polynomial-bit weights, range scans and
addresses give $2^{k^2/4+O(k)}\operatorname{poly}(\ell)$ work,
at most $2^{p/4+O(\sqrt p)}\operatorname{poly}(\ell)$ if $k\le h_*$.

## First count partition

The format choice uses only public data. Compute
which bins are easy by binary elimination on
the high-prefix columns. Write $B$ for the number
of hard bins. A header for $B>0$ with a count
for every hard bin uses a $p$-bit total and
$q+1$ bits per count, in increasing bin order.
Its length is $H_{\rm rank}=p+(q+1)B$.
Budgeted-prefix.md further reduces this header
by enumerating a bounded number of hard bins.
Each easy-bin count is recomputed by the client.

If every bin is easy, sum their exact counts
during public planning to get $Z=|E|$. Use
the distinct format with no header and public
raw certificate $bZ$. The client can regenerate
any easy count and the total needed to consume
each component. In either case the raw
certificate is at most the previous one. The
same duplicate lower bounds apply in the
new ordering.

There are at least
\[
           2^{a-d}\sum_{j=0}^{\min(h_*,d)}\binom dj
\]
easy bins. Select all but $j$ of the $d$ pivot
bits and any of the other high bits. The selected
independent columns give rank at least $d-j$.
Thus, in the hard-bin format, at least this many
full count fields are saved relative to a field
for every bin. In the all-easy format even
the total count is public and consumes no
reply bits.

Regenerating the public order and hard-bin mask
takes $O(2^a\operatorname{poly}(\ell))$ work.
If all counts are easy, their public computation
takes
$2^{(11/16+o(1))p}\operatorname{poly}(\ell)$
by multiplying the number of bins by the
single-bin bound. This is also a valid bound
on the client work for scanning all bins and
regenerating all easy counts. The exponent is
strictly below $\theta$. Thus the work can be
charged to setup and selection for the fixed
public menu and to the participants online,
in addition to the existing envelopes.

In witness Gray walks keep the original offset and reordered
key, updating both by a public toggle directory. Sort tagged
pairs by the key with constant radix passes and use original
offsets as addresses. Sorting and scans still cost
$O((A+2^{p/4})\ell)$. Counts for transmitted bins come from
the sorted scan and budgeted-prefix.md; fields follow key order.

The client sorts correction offsets in the same order. Compute
easy totals and ranks as above; obtain other totals from budget
or wire and other ranks from raw-histogram.md. At most $2^d$
ranks are needed, below exponent $\theta$ as before. Apply
serial gap processing; state, masks and recovery are unchanged.
