# Shared bit planes for all long pairs

In a component with $b$-bit records take the odd modulus
$Q=2^b+1$ and one canonical Walsh residue at each logical
frequency. Denote residue $2^b$ by $\star$ and call the
other residues ordinary, in their natural $b$-bit binary
representation. A bit plane stores one bit for each
logical frequency. The following planes suffice for a
family of exact per-residue read modes:
- For every upper bit position $j=1,\ldots,b-1$, two
  planes agree with the ordinary bit at that position.
  On $\star$ one plane has zero and the other has one.
- Let $P_0$ be the ordinary low bit with value zero on
  $\star$, and $P_1$ the ordinary low bit with value one
  on $\star$. Store both of these.
- Store $S$ with value one exactly on $\star$.

There are $2(b-1)+3$ planes. Use exactly one mode per
nonempty component reply. It specifies the pair of
residues for which the number of probes is $b+1$.
All other residues cost $b$ probes.

## Mode parsers

For $j=0,\ldots,2^{b-1}-1$ use the ordinary-pair mode
with long pair $\{2j,2j+1\}$. Read and send $b-1$ upper
bits using the planes which assign $\star$ the upper
word $j$. Let $h$ be the resulting upper word.
If $h\ne j$, the coefficient is ordinary, and one
$P_0$ bit gives its low bit. If $h=j$, read and send
the $S$ bit. If it is one the coefficient is $\star$.
Otherwise it is an ordinary member of the designated
pair and a $P_0$ bit distinguishes the two. The latter
case alone reads and sends $b+1$ bits.

There are two additional modes, in order with long
pairs $\{\star,0\}$ and $\{\star,1\}$. For both take the
upper planes assigning zero to $\star$. At an upper
word different from zero, read $P_0$ to finish the
ordinary coefficient. At upper word zero use $P_0$
for the first additional mode or $P_1$ for the second.
In the first mode result one identifies ordinary one;
in the second mode result zero identifies ordinary zero.
In the other case read and send $S$, distinguishing
$\star$ from the ordinary member of the designated pair.
Again the long pair is exactly the case of $b+1$ reads.

In each mode the server only inspects the bits it sends.
The client follows the same public read path with the
received bits and no length metadata. This works also
for $b=1$ with zero upper planes. The ordinary-pair
modes are indexed first in increasing $j$, followed by
the two additional modes in the order above.

## A simultaneous width bound and the directory

Assign weight $2/Q$ to each ordinary-pair mode except
$j=0$, and weight $1/Q$ to each of the three modes on
pairs from $\{\star,0,1\}$. The weights sum to one.
Every residue belongs to long pairs of total weight
$2/Q$. Thus on any list of $R$ requested residues,
a minimum-long-count mode costs at most $W_b R$
probes, where
\[
                W_b=b+2/(2^b+1).
\]
This is a weighted averaging argument only. No random
choice of the mode is used in the protocol.

Setup determines the least-index minimizing mode for
every physical query word $y$. When the local spectral
reply is nonempty, the Walsh role reads and sends the
entire relevant directory field, then the coded residues
in the public annihilator order. Low-rank queries need
no directory read. There are $2^{b-1}+2$ modes. For
$b=2,3,5$, use $h_b=2,3,5$ bits per mask and send
that entire field. For $b=1$ require $p\ge5$ and
store every consecutive block of 32 physical-mask
indices as 32 ordered base-three digits, in 51 bits.
The width follows from $2^{50}<3^{32}<2^{51}$.
Send the entire header of the block and recover the
digit at the low-five-bit offset of the local mask.
The state of this directory is exactly $(51/32)M$
bits, with header cost $h_1=51$ per nonempty reply.
The other directory widths are $h_b M$.

Including the planes, the Walsh state per physical
record is $147/32,7,10,16$ at $b=1,2,3,5$,
respectively. The shift or mode is never requested in
a new message. The client reads the received header,
derives the mode, and follows the parser above for
each visited residue.

## Exact preprocessing for all modes

For a mode $I$, build $F_I(u)$ for physical frequencies
$u$, equal to one if the temporary logical coefficient at
$J^{-T}u$ belongs to its long pair, with $J$ the identity
on full components. The arrays and directory addresses
refer to physical masks, while the stored bit planes
are in logical frequency order. For each mode form the
superset zeta transform of $F_I$ to get
$G_I(S)=\sum_{u:S\subseteq\operatorname{supp}(u)}F_I(u)$,
and that of the public codeword indicator to get
$w(S)=|\{v:S\subseteq\operatorname{supp}(c(v))\}|$.
Full rank of the public code makes each indicator count
exactly once. By expanding the integer Walsh character,
\[
 \sum_v\widehat F_I(y\odot c(v))
 =\sum_{S\subseteq\operatorname{supp}(y)}
                      (-2)^{|S|}G_I(S)w(S).
\]
The subset zeta transform of the pointwise products
computes the right side for all $y$. At full-rank $y$,
character orthogonality makes its value divided by
$2^d$ the exact long count on $L_y^\perp$. The common
denominator lets setup compare the integer numerators
directly and select the minimizing mode. Empty-reply
masks may be stored as mode zero.

The number of modes is constant. A Gray sweep forms
each $F_I$ in $O(M\ell)$ work using logical addresses,
and each zeta transform performs $O(Mp)$ addressed
additions on integers of $O(p)$ bits. In particular the
intermediate subset sums have magnitude at most $M^4$
by bounding each factor by $M$ and summing at most
$M$ terms. Addressed products and transfers cost
$O(M\ell^2)$ in total per mode, with
$\ell=\lceil\log_2(n+1)\rceil$. Temporary fixed
power-of-two padded strides permit shift addressing.
The directory packing and the plane materialization
use $O(M\ell)$ work, reading the temporary Walsh
residues and writing only the stated persistent fields.
Together with the initial Walsh transforms and public
parameters, this is $O(n(\log_2 n)^2)$ total setup.
All other arrays are transient.

The online address of a plane bit is its public
plane base plus the logical frequency. At most $b+1$
touched bits and one public path of constant size are
needed per residue. Headers and base-three digit
arithmetic have fixed size. Thus this codec preserves
$O(n^\theta\log_2 n)$ work at both online actors.
