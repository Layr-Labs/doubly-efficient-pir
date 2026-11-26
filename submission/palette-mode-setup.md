# Shared suffix transforms for Walsh mode selection

The mode codebooks in short-walsh-fields.md
give the layout prices and erased-bit
decisions. This implementation chooses
their mode flags from a designated part
of each Walsh field, allowing many query
prefixes to share the same transformed
array. Only this mode-table implementation
is selected. The ordinary fixed codec is
available when its mode trials fail.

## Designated directions

At physical address width $p$, put
$H_p=\lceil\log_2p\rceil$ and
$D_0=\lceil\log_2(H_p+1)\rceil$.
Let $Q_0$ be the least power of two at
least $64D_0$, and $r=\log_2 Q_0$.
Choose $k_0$ as the least integer at
least 32 satisfying $3^{k_0}\ge r2^{40}$.
Use the first $K_0=rk_0$ axes for
$r$ blocks of $k_0$ coordinates.
The code in scalable-packed.md imposes
one all-ones parity constraint in each.
Its additional absolute parity moment is
$(1+3^{-k_0})^r-1\le2r3^{-k_0}\le2^{-39}$,
by the binomial series bound when
$r3^{-k_0}\le1/2$.

In each of these blocks, for a Walsh
mask $y$ with a zero bit, choose the
first unit vector supported on a
zero position. If all bits there
are one, choose the all-ones parity
vector. This direction annihilates
$y\odot C$ in both cases. Let $W_y^0$
be their span, with directions in
block order. There are at most
$(k_0+1)^r=p^{o(1)}$ possibilities,
all supported in the initial $K_0$
axes. Since $K_0\le a$, each
$W_y^0$ lies in the input packing
space $U$. Apply the earlier
independent-zero rule to the
remaining parity space to extend
it to the $L$-dimensional chunk
span $V_y$. Thus $W_y^0\subseteq
U\cap V_y$.

Choose the ordered basis of
$U\cap V_y$ with these $r$ directions
first. Obtain the prefix pivots by
elimination with this intersection
placed first, and extend to the
chunk span using vectors whose
intersection pivots are zero. As
in the ordinary common-field setup,
canonical zero-pivot representatives
are used for the chunk span.
The first basis directions are
the least significant lane bits.
Thus the first $Q_0$ lane residues
are precisely at the representative
plus the ordered directions of $W_y^0$.
The within-word permutation tables
from the charged setup proof allow
this basis order. If a span admits
different ordered versions for
different masks, key its orientation
by the mask's prefix choice, of
which there are at most $2^K$,
and store only one such version
per key.

## Encode one field within its class

For a mode trial, label a field by
its initial $Q_0$ residues read as
an integer $X$ in base $m=m_b$,
with cardinality $B=m^{Q_0}$.
For a shared product or coupled
codebook, list the allowed syndrome
tuples in fixed order. Let $J$
be their number. For a rotated
trial with $j$ modes, put $J=j$.
Use the class $a=X\bmod J$.
Then the quotient $\lfloor X/J\rfloor$
has radix
\[
       J_a=1+\left\lfloor(B-1-a)/J\right\rfloor .
\]
Require $B\ge J$.
All of these counts are public.
$J\le(1+\log_2p)^8+44$ and
$B=(\log p)^{O(1)}$, with
$B\ge (H_p+1)^{100}$ by $m\ge3$.

The class payload comprises the
quotient digit of radix $J_a$
and the other $q-Q_0$ digits of
radix $m$. Its cardinality is
$V_a=J_a m^{q-Q_0}$.
Take $\ell=h+\min\{j:m^j\ge p^2\}$
with $h$ the ordinary streaming
group size, and require
$\ell+Q_0\le q$.
Use normalization base
$F=J_a m^\ell$ and seed with
$F+u$, where $u$ represents the
last $\ell$ full digits.
Decode first the quotient digit
with radix $J_a$, omitting it
if $J_a=1$, and then the
remaining full and shorter
radix-$m$ groups in order,
followed by the seed digits.
Each group radix divides $F$,
and the minimum normalization
quotient is at least $p^2$.

The telescoping estimate of the
entropy-width proof applies to
these mixed radices. Here the
seed's normalized state is in
$[F,F+m^\ell)$ rather than the
entire normalization interval.
The combined state-plus-stack
integer therefore lies in
\[
 [A_a,U_a)=
 \left[\left\lfloor J_a V_a(1-\epsilon)\right\rfloor,
 \left\lceil(J_a+1)V_a(1+\epsilon)\right\rceil\right),
 \quad\epsilon=2(q+1)/p^2 .
\]
The lower endpoint is valid
because the minimum seed
is $F=J_a m^\ell$. The upper
uses the strict bound
$F+m^\ell=(J_a+1)m^\ell$.
The width $D_a=U_a-A_a$ is
at most $V_a(1+(2J_a+1)\epsilon)+2$.
Use $Z-A_a$ as the payload integer,
where $Z$ is the combined value
defined by the entropy codec.
Allocate the class's public
$\lceil\log_2 U_a
ceil$-bit
working buffer for $Z$ and
its integer translation. This
is $O(p)$ bits, including the
larger class-dependent offset.

All intervals and their bit widths
use public exact arithmetic on
$O(p)$-bit integers. Local state
and group table widths are
$O(\log p)$ since $J_a$ is a
power of $\log p$ in size.
There are polynomially many
local entries and they are
generated with charged arithmetic.
Obtaining $X$, its quotient
and class, or decoding $X$
back into its designated digits,
uses small local tables with
$O(\log p)$-bit addresses.
Generate tables that return the
signed residue sum of the
designated digits given $X$
and their packed sign bits.
Use the same kind of table
for the seed's full digits.
The keys and outputs have
$O(\log p)$ bits and the
addresses and table generation
are charged as for the full
and shorter streaming groups.
All sign bits use the field's
same ordered basis.
Every field still costs $O(p)$
including normalization, the
charged splices and stride
conversion, and the few
persistent transfers.

## Place the class payload in each codebook

For a shared codebook, let $T_*$
be the number of tail bits and
$r_*$ the sum of the ranks of
the block syndrome maps. Each
allowed syndrome tuple has exactly
$2^{T_*-r_*}$ tails. Retain the
trial only if $D_a\le 2^{e_b-r_*}$
for every class. Use $e_b-r_*$
payload bits including fixed
leading zero bits. Put its low
$T_*-r_*$ bits into the tail
rank within the class and the
other bits at the high end
of the field. The rank and
inverse tables are generated
by enumeration of at most
$2^{T_*}\le p$ candidates.
The client reconstructs the
tail by the product or coupled
omission rules, obtains its class
and rank, and decodes the payload.
Inverting $X=J\lfloor X/J\rfloor+a$
then restores the designated digits.
The number of bits saved in a
mode is exactly the earlier
codebook's saving for that tuple.

For an alternative with $j\le4$
stored modes, use $J=j$ classes.
Mode $i$ treats all of class $i$
as short. The admissibility test
is $\sum_a D_a+\max_aD_a\le2^{e_b}$.
In mode $i$ store its short payload
as an $e_b-1$-bit prefix below
$D_i$, followed by an unread zero.
For other classes, concatenate
their public intervals into
one integer rank, then add
$2D_i$ and store all $e_b$ bits.
The resulting high prefix is
at least $D_i$. It thus requires
and signals the last bit.
The client subtracts the offset,
finds the class in the ordered
intervals, and decodes the
payload from its known interval.
Every field is short in exactly
one mode, giving the same
price formula as the rotations
with $j$ modes and at most
four field copies.

Use the positive-saving guard
and the same charged mode syntax
for each codebook. The
deterministic short counts,
product savings and coupled
table lower bounds in the
preceding proof all apply.
Choose the least direct probe
bound among the eligible trials
and the fixed option. Generate a
code and its fixed-layout raw
prices once. All extra width
and mode tests for its codebooks
cost only $\operatorname{poly}(p)$,
without repeating the deeper
raw histogram. Build only the
selected database-dependent
mode table and encoder state.

Relative to $V=m^q$, each
$V_a$ differs from $V/J$ by
at most $V/B$. In particular
$J/B=O(H_p^{-90})$ eventually,
and $(2J_a+1)\epsilon=
O((\log p)^{O(1)}/p)$.
The exact interval guards
therefore hold eventually
whenever the bare entropy
fraction $V/2^{e_b}$ is at
most the respective
codebook capacity fraction
times $1-H_p^{-50}$.
For example the shared
capacity is $J2^{-r_*}$,
and the alternative with
$j$ short classes has
capacity $j/(j+1)$.
Near a capacity boundary these
tests and the altered public
prefix can change finite probe
counts relative to the earlier
mode implementation. The
preceding uniform coefficients
still hold by the original
fixed-field upper formulas
and the moment slack.

## One suffix transform per direction choice and mode

For each possible designated span
$W^0$ and each mode, define a flag
on every physical Walsh frequency
$\omega$. Compute it from the
ordered residues in $\omega+W^0$
using their class $a$. The flag
is the actual number of bits
saved by that class, between zero
and eight. Build the flag array by a Gray
scan over the physical frequencies.
Maintain the corresponding logical
frequency by XOR with one column of
the public linear map at each step.
Its full address and each update
cost $O(p)$. Precompute the
logical XOR shifts for $W^0$.
Then the $Q_0$ addressed reads
for the flag and its local
class calculation cost
$O(pQ_0+\operatorname{poly}(\log p))$
per position. The flag array
costs $O(Mp^{1+o(1)})$ work,
including its charged writes.
Transform its suffix at each
prefix value using the pruned
Walsh stages in pruned-mode-transforms.md.
The palette size, $Q_0$, and
number of modes are all $p^{o(1)}$.

For a Walsh mask with fixed
prefix $\sigma$, use its designated
span and take the signed sum of
these suffix arrays on its
zero-pivot prefix representatives,
as in the representative-residue
construction. The quotient
Walsh identity of short-walsh-fields.md
then gives the exact mode count.
The prefix is fixed while
evaluating the supported suffix
cubes of all code messages.
Their total size is at most
$1+A^+$ per prefix; multiplying
by all $2^K$ prefixes, all modes,
and the polynomial address
and prefix-summation work is
$o(M)$ by the positive
moment's strict exponent gap.
The final zeta transforms
across all prefixes use the
reverse block expansion of
pruned-mode-transforms.md. Store the
least maximizing mode for
each Walsh mask. Process one mode
and designated span at a time,
grouping the public prefixes by
their chosen span. Retain each
mask's best count and mode so
far, and release the transformed
flag array after its prefix group.

Thus the total mode setup
cost is $O(Mp^{1+1/\log_2 3+o(1)})$
with all addressed arrays charged.
This is subleading to the
materialized orientation cost
by the strict exponent comparison
in pruned-mode-transforms.md.
The paired orientation scans
and constant number of state
copies take $O(M2^K)$.
Temporary count, flag and
transform arrays are discarded.
The persistent mode entries
take $O(M\log\log p)$ bits
and are read and sent only
on a nonempty Walsh reply.
This setup and the selected
codebook depend only on the
database and public size.
Exact one-server privacy
continues to follow from the
uniform local mask and
deterministic local execution.
