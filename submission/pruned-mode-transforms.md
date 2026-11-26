# Conditional code moments and pruned mode transforms

Use the odd, even-parity suffix blocks
specified in scalable-packed.md.
The mode setup needs only the Walsh
frequencies and subset coefficients
described in palette-mode-setup.md.
Each of these indices avoids the
all-one pattern in every full
suffix block. The state, replies
and correctness proof otherwise
use the same growing layout.

## Exact conditional column choices

Process each block's free columns
in order, appending the required
sum column once the free columns
are fixed. Then process the
unconstrained leftover columns.
At a free-column choice, write
$w_v$ for the weight already fixed
at message $v$, and $\pi_v$ for
its running parity in the current
block. Outside the full blocks
put $\pi_v=0$. For each proposed
column $g$ its bit at $v$ is
$b_v=g\cdot v$.

For the negative and positive
single-message moments, the
conditional expected remaining
factor depends only on the
current parity and $b_v$.
For the pair moment it depends
only on $(\pi_v,\pi_w)$ and
$(b_v,b_w)$, apart from the
already fixed support weight.
These factors can be computed
by a finite recurrence. At an
unfixed free column average
the two possible single bits,
or the four independent pair
bits for distinct nonzero
messages. Multiply by the
weight of that column and
accumulate the new parity
by binary addition. The
last column has exactly the
accumulated bit or pair.
Use the independent full-block
and leftover factors in
scalable-packed.md after that.
The recurrence has one or two
parity bits and uses polynomial
integer work in $p$. All
denominators can be cleared
with $O(p)$ bits.

For each single-message factor,
expand its two possible values
as a constant and a coefficient
times $(-1)^{b_v}$. Multiply by
the exact fixed-weight terms,
including the bad-prefix
multiplier on the negative
one. A constant sum and a
Walsh transform on $v$ give
the values for all $g$.
For the pair factor, for each
ordered parity class $(a,b)$
expand its four values in the
basis
\[
      1,\quad (-1)^{b_v},
      \quad (-1)^{b_w},
      \quad (-1)^{b_v+b_w}.
\]
The coefficients depend on
the classes and the number
and type of remaining columns.
Only a constant number of
transforms are needed.

For the fixed pair weights,
put $A(v;z)=z^{w_v}$ at
nonzero messages and zero
at $v=0$. Write $A_a$ for the
restriction to $\pi_v=a$.
For index $t\ne0$, the
polynomial
\[
     A(t;z)(A_a*A_b)(t;z)
\]
sums the weights of all ordered
pairs of classes $(a,b)$ with
$v+w=t$. For nonzero $v$,
\[
     A_a(v;z)(A_b*A)(v;z)
\]
sums the weights of those with
this first label. Exchange the
classes for the second label.
Here $*$ is XOR convolution
on the message cube. Nonzero
terms have the two distinct
nonzero messages and their
nonzero sum, so every exponent
is twice their fixed union
weight. Evaluate at
$z=2^{-1/2}$ by exact dyadic
arithmetic. For the constant
term sum the first array over
$t$. For the three character
terms take Walsh transforms
of the corresponding first
label, second label and sum
arrays. They give the sums
at every proposal $g$.
Multiply by $2^p$ and divide
by two for unordered pairs.
These are exactly the
pair-moment conditional
expectations.

Compute each XOR convolution
by polynomial Walsh transforms,
pointwise multiplication and
exact inverse division. The
arrays have $2^d$ entries,
polynomial degrees $O(p)$
and coefficients of $O(p)$
bits. The count of transforms
per stage is fixed, so the
complete process costs
$2^d\operatorname{poly}(p)$
charged bit work. It also
covers the scalar weight
updates and all addresses.
Choose a minimum exact
conditional expectation
at each free step and use
fixed public ties. Since a
minimum is at most the
uniform average, this produces
all stated weighted moment
bounds. For the largest
intersection after the last
column, use the completed
pair convolution as in
scalable-packed.md.

## Prune the suffix Walsh transform

For every codeword, its even
parity on an odd-length block
excludes the all-one pattern.
Thus in every full suffix block,
a frequency $y\odot c(v)$ has
at least one zero. The same
is true of any subset of the
support of its suffix codeword.
Call such suffix indices
admissible. Their restrictions
factor across blocks.

At each fixed prefix value
start the integer Walsh transform
on the full suffix flag array.
Process the full suffix blocks
in their physical order, with
the leftover axes last. Across
a block's $k$ ordinary stages,
keep all patterns in the
current and later blocks but
keep only admissible patterns
in each already processed block.
After finishing a full block,
stop using its all-one output.
Subsequent butterflies stay
in a fixed previously processed
pattern, so none of the discarded
entries can affect an admissible
output. This computes exactly
the requested Fourier values.

With $b$ full blocks finished,
the active fraction of the
ordinary suffix cube is
$(1-2^{-k})^b$. The total
number of butterflies over
stages per prefix is at most
the suffix cube size times
\[
       k\sum_{b\ge0}(1-2^{-k})^b+k
                   =k2^k+k .
\]
Each addressed butterfly costs
$O(p)$ bit work, including
transfers and integer arithmetic.
The stage loop enumerates only
the admitted indices. For its
counters, partition each address
into its fixed block lengths,
skip the all-one word in each
restricted block, and fix one
bit in the active axis for
one partner of each butterfly.
A mixed-radix increment can
compute the end test and next
word in each block by a
linear-size Boolean circuit
in the block width. Carry
propagation across all blocks
uses linear size in their
number. Thus each full
$O(p)$-bit index step,
including the fixed bit,
costs $O(p)$. This avoids
a full dense scan per stage.
The integer array may still
use ordinary dense indexing,
since a one-time initialization
and all allocated temporary
cells cost only $O(Mp)$
across prefix values.

## Expand the subset zeta transform in reverse order

After the supported-cube
Möbius contributions, the
suffix coefficient array is
zero unless its subset index
is admissible. The desired
zeta transform is required
at every suffix mask. Process
leftover axes first, then
the full blocks in reverse
of the Walsh order. At the
start of a block, every
remaining unprocessed block
still has zero coefficients
on its all-one indices.
Indeed additions changing
other blocks do not mix
those indices. When processing
a block, allow its all-one
word as an initially zero
input, then do all its
ordinary stages. Leave only
the later unprocessed blocks
restricted. This produces
the exact dense subset
zeta transform. The number
of addressed butterflies
has the same geometric
bound as the Walsh transform,
in reverse order. Zero
initialization costs $O(Mp)$
across prefixes and the
same restricted counters
charge every loop address.

Summed over prefix values,
each transform costs
$O(Mp(k2^k+k))$ before
the mode and designated
span multiplicities.
Gray enumeration of flags
and the supported-cube
computations are already
charged in palette-mode-setup.md.
Here $2^k=O(p^{1/\log_2 3})$
and $k=O(\log p)$.
The extra multiplicities
are $p^{o(1)}$, so mode setup
costs $O(Mp^{1+1/\log_2 3+o(1)})$.
This exponent is strictly
less than $1/\lambda$:
put $z=\log_2 3<8/5$
by $3^5<2^8$. Then
$z^2-z-1<0$, which is
equivalent to
$1+1/z<1/(z-1)$.
The orientation scans
therefore bound total
setup by $O(Mp^{1/\lambda+o(1)})$.
The restricted arrays are
transient during setup.
