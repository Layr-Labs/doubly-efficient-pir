# Certified short-prefix reads at raw run endpoints

Use the same quotient-preserving carrier rotation,
alphabet of size $2^h$ with $h=s_b$, and prefix test
as rotations.md, now also on the raw role. Its radix
groups are still in the Gray physical layout of
radix.md. Partition their physical quartet ordinals
by the high $q-u$ bits as on the spectral side.
This keeps every radix region inside a group.
The raw role has its own public map and seed in
each group and the same header and seed lengths
as the spectral role. Its field rotation is keyed
by the preceding physical quartet ordinal, with
zero rotation for a first field. The setup retains
the unrotated raw fields temporarily while selecting
the raw seeds, then writes the rotated fields.

## Affine families of witness endpoints

Write $\Gamma$ for the permutation on the local
$u$ bits that applies the Gray map $G$ to the
lowest $k=2b-2$ bits and acts identically on the
other bits. This is a binary linear isomorphism
from physical to logical local ordinals. For a
message $v\ne0$, let $c_{\rm low}(v)$ consist of
the lowest $u$ bits of its quartet codeword.

In a fixed group the high mask only determines
whether the high codeword constraints hold.
When they do, a local physical ordinal $j$ belongs
to the translated witness exactly when
\[
 \Gamma(j)\mathbin{\odot}c_{\rm low}(v)
       =x_{\rm low}\mathbin{\odot}c_{\rm low}(v).
\]
For a nonterminal ordinal of its radix region,
let $t<k$ be the number of consecutive low
ones of $j$, so bit $t$ is zero. Its successor
flips the logical Gray bit $t$, and no other
logical bit. If this bit of $c_{\rm low}(v)$
is one, membership of $j$ in the witness is
precisely the condition for it to end a witness
run at that ordinal. If the bit is zero, a
witness containing $j$ also contains its successor.
The terminal spill of a region always takes the
short read and needs no certification.

For each pair $(v,t)$ with that code bit one,
intersect the fixed suffix pattern on the lowest
$t+1$ physical bits with the displayed witness
equations. For each $x_{\rm low}$ the result is
empty or an affine subset of $\mathbb F_2^u$.
Its direction depends only on $(v,t)$, not the
right-hand sides. It has dimension at least
$u-\operatorname{wt}(c_{\rm low}(v))-(t+1)$.

Call $v$ regular if its low word has at least $u/4$
zero bits. Put $D_{\rm raw}=\lfloor u/4\rfloor-k$.
For every relevant regular pair choose the first
$D_{\rm raw}$ vectors of a deterministic elimination
basis of its direction. As a public guard, require
$D_{\rm raw}\ge1$. There are at most $k2^d$ such
subspaces and at most $k2^{u+d}$ affine sets
over the low mask right-hand sides.

## Rank map, seed selection and finite guards

For the raw role use the same field constructions
and quadratic seed family as rotations.md, and
choose a separate public linear map using these
regular endpoint subspaces instead of the spectral
ones. The distribution of images on the basis of
each such $D_{\rm raw}$-subspace is exactly the same
uniform distribution prior to fixing coordinate
columns. For each nonzero trace quadratic polar
form its radical quotient has dimension
$T\ge\lambda-4$. The same exact rank recursion and
conditional construction of rotations.md apply.
With $a_{\rm raw}=\lfloor D_{\rm raw}/4\rfloor$,
require $a_{\rm raw}\ge1$, $\lambda-4>D_{\rm raw}$,
$R\le\lfloor a_{\rm raw}/2\rfloor$ and the public guard
\[
 k\,2^{d+2\lambda+D_{\rm raw}}
 \left(2^{-a_{\rm raw}(\lambda-4-D_{\rm raw})}
             +2^{-a_{\rm raw}\lfloor a_{\rm raw}/2\rfloor}\right)<1 .
\]
The first term bounds dependence before the initial
span is large, using $2^{D_{\rm raw}-T}$ in place
of $2^{4-d}$. The second uses the same repeated
nonincrease event of the alternating rank process.
The union bound covers all the regular directions
and all polar forms. Thus the raw rank map can
again be chosen by exact conditional minimization.
The work is $O(2^{d+3\lambda}\operatorname{poly}(\ell))$
since $k$ is polynomial in $\ell$. The guards
hold eventually: $D_{\rm raw}$ and
$\lambda-4-D_{\rm raw}$ both grow linearly in
$p$, while $k=o(p)$ and $R=O(\log p)$.

Apply the same pairwise affine agreement and
centered one-hot list bound as rotations.md to
each nonempty regular affine endpoint set.
The color at $j$ is the rotation of its next
field, so the adversarial bad color array is
indexed by the points of that set themselves.
At most $2p^2$ seeds fail a given set. Require
that the total seed family has at least
$2p^2 k2^{u+d}+1$ members, then test precisely
this many or stop at the first certified seed.
The guard holds eventually by $u-d=\Omega(p)$
and $\lambda\ge u$. The chosen seed gives
bad fraction at most $2^{-h}+1/p$ simultaneously
on every nonempty regular endpoint set.

For each candidate and raw group first compute
the bad prefix flags at all preceding quartet
ordinals. For every regular pair $(v,t)$, build
two count arrays with one entry per $u$-bit key.
Scan the local ordinals having the specified
low $t+1$ physical bits, and count all and bad
ordinals by the key $\Gamma(j)\odot c_{\rm low}(v)$.
These counts are exactly those of the endpoint
sets for every low mask, including sets whose
high assignment would be absent for a given
query. Compare each nonempty count pair by
$p\,2^h Z\le(p+2^h)L$, as on the spectral role.
The counter arrays use padded strides and
$O(\ell)$-bit integers. They are cleared and
reused for each $(v,t)$. Computing the flags,
all histograms and all comparisons takes
$O(2^{u+d}\ell^8)$ bit operations per candidate:
there are at most $k2^d$ pairs, each scanning
$2^u$ positions and keys, with at most
$O(\ell^6)$ bit work per flag or position
including addressing. Here $k=O(\ell)$.
The extra factor $k$ in the number of seeds
gives total $O(2^{q+u+2d}\ell^{11})$
per component. Summing over $O(\ell)$
components and adding the spectral search,
map construction and all other setup
gives $O(n^{203/125}(\log_2 n)^{12})$.

## Probe bound for the raw role

Use the quadratic online evaluation tables of
rotations.md separately for this raw seed bank.
The same full addressed operations, seed loads
and transient table charges apply. The raw
answer still sorts the translated physical
quartet ordinals into maximal consecutive
runs inside regions. A run's internal full
successor fields give its preceding spill
quotients exactly. Undo the rotation on each
full field to obtain its own remainder. At the
run's last field, use the short-prefix test on
the high successor field or read the terminal
spill. For a run of $l$ quartets the base
cost is at most $4bl+b+2s_b+3$ probes and
there are at most $b-3$ extra bits on a bad
nonterminal prefix.

Every nonterminal run endpoint of the union
is a run endpoint of at least one witness:
its last quartet is in some witness, and its
successor is absent from the entire union.
Distinct union endpoints are distinct quartet
ordinals. Summing over regular witnesses and
their disjoint bit-$t$ pieces, all eligible
groups and the actual low local mask, bounds
the number of bad endpoints charged to
regular witnesses by $(2^{-h}+1/p)F_x$.
The endpoints of the other witnesses number
at most their repeated quartet count $D_{\rm bad}$.
Groups.md guarantees $D_{\rm bad}\le\mu/p^2$
uniformly over translations. Therefore the
total worst-case raw probe cost, apart from
loading the seed and map bank, is at most
\[
 4bD+(b+2s_b+3)F_x+
                b\bigl((2^{-h}+1/p)F_x+D_{\rm bad}\bigr).
\]
It is valid for every database and local mask.
The extra probes for both banks together remain
$O(n^{99/125}\ell^2)$, and the online charged
field and table work has the same order as
the spectral estimates of rotations.md.
