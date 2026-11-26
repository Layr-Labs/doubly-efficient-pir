# Short Walsh fields with stored query modes

Use the entropy-width codec, ordered chunk basis, and
charged stride arithmetic in scalable-packed.md. This
file specifies the predecessor codebook comparisons,
erasure syntax, and mode-count identities. The actual
mode-table setup and payload formats of the selected
implementation are in palette-mode-setup.md. Its
class tests replace the earlier interval placements.

For an eligible entropy-width field, use
the same public interval $[A_0,A_1)$
and let $D=A_1-A_0$ and $s_*=2^{e_b}-D$.
Here $D\ge m^q>2^{e_b-1}$ since all
residue lists encode injectively in it,
so $0\le s_*<D$. Let
$g=2^{p-d}/q$ be the number of requested
fields when the Walsh reply is nonempty.
Offer this extra codec if some
$j\in\{2,3,4\}$ satisfies $j s_*\ge D$
and $\lceil g/j\rceil>\lceil\log_2 j\rceil$.
Use the smallest such $j$. Keep the exact
single-codec path at every width.
The extra codec costs a constant factor
more Walsh state and adds the preprocessing
below. Only the selected state is built.

### Rotated codebook field syntax

At each orientation and field store $j$
versions of the same normalized integer
$z=Z-A_0\in[0,D)$. For mode
$i\in\{0,\ldots,j-1\}$ let
$u_i=(z-i s_*)\bmod D$.
If $u_i<s_*$, store $u_i$ in the
first $e_b-1$ bits, followed by one
unused zero. Otherwise store $u_i+s_*$
as a full $e_b$-bit integer, high bits
first. In the latter case the integer
is at least $2s_*$ and is at most
$D-1+s_*=2^{e_b}-1$, so its high
$e_b-1$ bits are at least $s_*$.
Thus the high prefix indicates whether
to request the final bit. It is part
of the ordinary stored field.

For every $z$, at least one $i$ is
short: the intervals of length $s_*$
beginning at $i s_*$ cover $[0,D)$
because $j s_*\ge D$.
For any Walsh query with $g$ fields,
the sum of the numbers of shorts over
all $j$ modes is therefore at least
$g$. At preprocessing, store for each
physical Walsh mask the least mode
that maximizes its short count.
The query first reads and sends that
mode in $d_*=\lceil\log_2 j\rceil$
bits and then reads only that mode's
field prefixes plus the last bit of
each long field. A Walsh mask in $E$
still has an empty reply and does not
read the mode table.

The resulting direct Walsh price is
\[
          g e_b-\lceil g/j\rceil+d_*,
\]
strictly below $g e_b$ on that trial.
Try this price in its public layout
comparison. The bound applies on each
database, whatever mode is stored.
For a fixed large component and layout
this also gives a strict reduction
in actual worst-case total probes:
choose a raw mask maximizing the
preceding raw count and a true
record target that makes its Walsh
mask outside $E$. Such a target
exists since at least $M/2$ true
records are available and $|E|<M/2$
eventually. In the earlier fixed
codec that simultaneously attains
the raw maximum and all $g e_b$
Walsh bits. The new maximum is
bounded by the same raw maximum
and the strictly lower expression.
The comparison does not require
one particular outer partition
to be selected at all sizes.

The client reads the mode, recognizes
short fields from their same addressed
prefixes, and recovers $u_i$ either
from the prefix or by subtracting
$s_*$ from the full integer.
Inverting the mode offset modulo
$D$ gives the $z$ for the earlier
entropy decoder. The mode offsets,
rank comparisons, and additions use
$O(p)$ bits and a bounded number of
charged carry scans and transfers.
The extra per-field cost is $O(p)$,
and the mode read and all masks use
$O(p)$ addressed work once. This keeps
both online-work bounds. The mode bits
and all actually probed field bits
are transmitted, so the reply length
still equals the actual probes.
The stored mode and all length branches
are deterministic functions of the
server's local mask and database state.
Nothing in the query encoding changes.

### One state copy with multiple erased tail bits

Also try entropy-width codebooks
whose modes share one stored field.
Use a nonempty tuple of at most eight
tail blocks of lengths $t_a=2^{r_a}-1$
with $r_a\ge2$. Require
$T_*=\sum_a t_a\le
\min(e_b,\lfloor\log_2 p\rfloor)$.
A block of length $t_a$ indexes its
coordinates by the nonzero vectors
of $\mathbb F_2^{r_a}$ in integer
order. Its syndrome is the sum of
the indices of its set bits. The
syndrome map has rank $r_a$ since
the indices include the coordinate
units. Require a nonzero syndrome
in every block. The number of
admitted tail words is
\[
 A=\prod_a(2^{t_a}-2^{t_a-r_a}).
\]
Use $j=\operatorname{lcm}_a(t_a)$
modes and require
$j\le\lfloor\log_2 p\rfloor$.
Write $\mu=\sum_a 1/t_a$.
A trial of this tuple is eligible if
$D\le A 2^{e_b-T_*}$ and
$\lceil g\mu\rceil>\lceil\log_2 j\rceil$.
All tests are exact integer or rational
comparisons. The number of possible
tuples is polynomial in $p$ because
there are at most eight blocks and
only lengths up to $\log_2 p$.
The one-block tuple, the fixed
entropy codec, and the rotated
trials remain eligible under their
earlier tests.

Divide the entropy-interval integer $z$
by $A$ with quotient $Q$ and remainder
$a$. Store $Q$ as the high $e_b-T_*$
bits and the $a$-th admitted tail
in increasing order as the low
$T_*$ bits. The guard ensures that
$Q$ fits. Public forward and inverse
tail tables have at most $2^{T_*}\le p$
indices and are constructed by
explicit enumeration of all tails
and their block syndromes.

A mode $i\in[0,j)$ omits the bit
at column $1+(i\bmod t_a)$ in
block $a$. The server starts by
reading the other bits of the
whole field in order, using at most
nine addressed intervals at its
fixed stride. Within each block,
the two candidate words differ by
toggling that nonzero column. If
one has zero syndrome, infer the
other word. If both are nonzero,
read and send the omitted bit.
Send the initial fragments in order,
then send the needed omitted bits in
block order. The client checks the
same condition, reconstructs the
full tail and looks up its rank $a$,
then recovers $z=QA+a$ for the
entropy decoder.

Each field saves a bit in a block
exactly when its syndrome equals
the omitted column. Among the $j$
modes each column occurs exactly
$j/t_a$ times in block $a$.
Thus the sum of savings over modes
for every field is exactly $j\mu$,
without an independence assumption
on its different block syndromes.
For a Walsh reply of $g$ fields
the stored maximizing mode has
savings at least $\lceil g\mu\rceil$.
Read and send only its
$d_*=\lceil\log_2 j\rceil$ bits
when the Walsh reply is nonempty.
The direct Walsh price is
\[
          g e_b-\lceil g\mu\rceil+d_* .
\]
Compare all these prices and keep a
least priced trial, preferring one
persistent field copy to rotated
copies on a tie. Use a fixed public
order for other ties.

In addition to the one-block savings,
two blocks of length three fit when
$D/2^{e_b}\le9/16$. Their common
three modes save at least
$\lceil2g/3\rceil-2$ net probes,
because $\mu=2/3$.
At sufficiently large $g$ this is
strictly greater than the previous
two-rotation saving $\lceil g/2\rceil-1$.
All other previous codebooks for the
same layout have a direct saving
at most $\lceil g/2\rceil-1$.
This is a comparison of certified
direct prices on the same layout.

For example the two length-three
blocks pass the capacity test at
$p=q=2^u$ for
$(b,u)=(1,548),(2,537),(3,547),(5,515)$.
In all four cases the fractional part
of $q\log_2(2^b+1)$ is in $(1/32,1/8)$,
verified by the 340-term rational
logarithm computation below using the
series in scalable-packed.md.
Then $V/2^{e_b}<55/100$ by
$100^8<2^7 55^8$. The relative
gap ensures $H=p^2$ and
$D/V<1001/1000$, exactly as
in the next capacity comparison.
Their product is below $9/16$.
These comparisons are for the codec
guard at the indicated widths.

The extra trial can also pass the
capacity test where none of the
rotated modes does. For example, let
$p=q=2^u$ for the following pairs
$(b,u)$:
\[
           (1,579),\quad(2,534),
           \quad(3,578),\quad(5,513).
\]
At each pair the fractional part of
$q\log_2(2^b+1)$ lies strictly between
$3/4$ and $25/32$. To verify the
comparisons, use the positive
logarithm series at $2$ and at
$(2^b+1)/2^b$ from the width
certificate in scalable-packed.md
with 340 terms
and the corresponding first-omitted
remainder bound. Multiply the two
ratio endpoints by $q$ and subtract
the integer part of the lower one.
Then $4/5<V/2^{e_b}<87/100$ by
$2\cdot 4^4<5^4$ and
$100^{32}<2^7 87^{32}$.
Here $H=p^2$ because
$\Delta/V>1/10$ and $p^2>120(q+1)$.
The integer interval proof gives
$D/V<1001/1000$. It follows that
$D/2^{e_b}$ is above $4/5$ and
below $7/8$. Thus the seven-mode
shared codebook fits the interval,
and none of the at most four
rotated modes covers it. These
are capacity comparisons for
the codec tests, independent
of outer layout selection.

Each field uses $O(p)$ addressed encode
and decode work. To compute the division
by $A$, scan the $O(p)$-bit input in
$w=\lceil\log_2(p+1)\rceil$-bit digits
from its high end. The recurrence
maps a remainder $c<A$ and next
digit $x$ to the quotient digit
and remainder of $2^w c+x$ modulo $A$.
For multiplication and addition
$QA+a$, scan in the other direction
using the analogue of the existing
stride table and initialize its
carry to $a$. Since $A<2^t\le p$,
both input and output in each table
have $O(\log p)$ bits. Generate these
tables by exact integer arithmetic;
the table sizes and generation work
are polynomial. An addressed table
transfer costs $O(\log p)$ per
digit. Tail arithmetic and each
adjacent-word splice are also
table lookups of that cost.
Read and send the mode index once
from a padded power-of-two stride
of $O(d_*)$ bits per mask, probing
only its $d_*$ significant bits.
The stride is computed by a fixed
shift with charged full addresses.
Every probed bit is transmitted.

### Coupled syndrome pairs

Also offer two fixed codebooks for a
14-bit tail, with two seven-bit
blocks and one common mode
$i\in\{1,\ldots,7\}$. Instead of
requiring both syndromes to be nonzero,
admit the pairs in one of the following
two sets $S$. Row $a$ lists the
decimal bit mask of allowed $b$.

| $|S|$ | Row masks in order $a=0,\ldots,7$ | Guaranteed sum of mode savings |
|---:|---|---:|
| 40 | 151, 186, 206, 233, 232, 93, 55, 231 | 4 |
| 44 | 125, 205, 174, 249, 114, 207, 159, 250 | 3 |

Each pair represents $2^8$ tails,
since a seven-bit block's syndrome
has rank three. Use the same rank
tables and quotient by $A=2^8|S|$
as for product tails. The public
capacity test is $D/2^{e_b}\le|S|/64$,
with $14\le\min(e_b,\lfloor\log_2p\rfloor)$.
Read the three mode bits only on a
nonempty Walsh reply and admit the
trial when the guaranteed saving
after these bits is positive.

A mode $i$ initially omits column
$i$ in each block. The remaining
bits determine two possible
syndromes per block. The four pairs
are a face indexed by
\[
 (i,\min(a,a\mathbin{\rm XOR} i),
      \min(b,b\mathbin{\rm XOR} i)).
\]
The actual pair $(a,b)$ is one of
the pairs in this face. Intersect
the face with $S$. If just one
pair remains, infer both omitted
bits. If two remain, read one
bit on a distinguishing axis,
preferring the first axis if either
distinguishes. If all four remain,
read both bits in block order.
If three remain, read the first
block's omitted bit at the listed
face keys below and the second
block's omitted bit otherwise.
Infer the other bit if the observed
bit leaves just one pair. If two
candidates remain, read the other
bit. The client uses the same
ordered rules.

For the 40-pair table, use the first
block on these three-candidate faces:
\[
\begin{split}
 &(1,6,4),(2,0,1),(2,1,1),(2,4,5),\\
 &(3,0,4),(3,1,1),(3,1,4),(4,1,0),\\
 &(4,2,1),(4,3,3),(5,1,3),(5,2,3),\\
 &(6,1,3),(6,2,3),(6,3,3),(7,0,2),\\
 &(7,2,1),(7,2,3),(7,3,0).
\end{split}
\]
For the 44-pair table, use
\[
\begin{split}
 &(1,2,2),(1,4,0),(1,6,2),(1,6,6),\\
 &(2,0,0),(2,0,1),(2,1,0),(2,1,4),\\
 &(2,4,4),(2,5,5),(3,1,0),(4,0,1),\\
 &(4,2,1),(4,3,0),(5,1,3),(5,2,1),\\
 &(5,2,2),(5,3,1),(5,3,2),(5,3,3),\\
 &(6,0,3),(6,1,0),(6,1,3),(6,3,3),\\
 &(7,0,1),(7,0,2),(7,1,3),(7,3,1).
\end{split}
\]
Verify the guarantee with the
following finite calculation. For
each admitted pair, iterate
$i=1,\ldots,7$ and form its four
pairs by toggling $i$ in neither,
the first, the second, or both
components. Count the admitted
pairs in that face. The savings
are two at count one, one at
count two, and zero at count four.
At count three, the saving is
one exactly if the actual pair
is alone on its side of the chosen
axis. Summing over modes produces
the following complete histograms:
39 sums of four and one sum of
five for the 40-pair table, and
42 sums of three and two sums of
four for the 44-pair table.

Thus the stored maximizing mode
saves at least $\lceil g a/7\rceil$
field bits, where $a$ is the
guaranteed sum in the table. Add
the three mode bits to the price
$g e_b-\lceil g a/7\rceil$.
Compare these prices with the
fixed, rotated and product trials.
The preprocessing formula below
uses their exact face savings as
the field flags. All field syntax
uses at most three initial
fragments and two extra one-bit
reads. The finite face logic and
the existing $O(p)$ digit scans
give the same charged work per
field and one persistent copy.

These new trials strictly improve
the prior fixed-layout certified
prices in two capacity ranges for
all sufficiently large $g$.
Write $\rho=D/2^{e_b}$. For a
product codebook set $x_a=1/t_a$.
Its capacity is
$\prod_a(1+x_a)^{-1}$ and its
guaranteed fraction saved is
$\sum_a x_a$ before mode bits.
For $0<x\le u$, concavity of
$\ln(1+x)$ gives
$\ln(1+x)\ge(x/u)\ln(1+u)$.

If $121/200\le\rho\le40/64$,
two $t_a=3$ blocks do not fit.
With none, a saving fraction of
$4/7$ forces $\prod_a(1+x_a)
\ge(8/7)^4>200/121$.
With one, that saving would require
the others to sum to at least
$5/21$, so the product would be at
least $(4/3)(8/7)^{5/3}>200/121$.
Both comparisons are integer
inequalities after cubing where
needed. These strict margins bound
the product saving uniformly below
$4/7$. The rotated saving is at
most one half.

If $343/500\le\rho\le44/64$,
two $t_a=3$ blocks again do not
fit. With none, a saving of $3/7$
forces product at least
$(8/7)^3>500/343$. With one,
a length-seven block would already
make the product exceed $500/343$.
The others are therefore at least
length 15. A saving of $3/7$
requires them to sum to at least
$2/21$, forcing product at least
$(4/3)(16/15)^{10/7}>500/343$.
This is also an integer comparison
after taking seventh powers.
The rotated two-mode trial has
capacity at most $2/3$, so the
rotated saving fraction is at
most one third in this interval.
The strict gaps pay the three
mode bits and all rounding at
large $g$.

Both intervals contain codec
width examples. For $b=1$, set
$p=q=2^u$ and take $u=558$ for
the first interval and $u=1077$
for the second. In each case use
420 terms of the width-certificate
logarithm series in scalable-packed.md, with the exact
first-omitted remainder bound.
They give the fractional part
$f$ of $q\log_2 3$ strictly
between
\[
 1-\log_2(1/r_0)
 \quad\hbox{and}\quad
 1-\log_2(1000000/(999999r_1)),
\]
where the example intervals
$[r_0,r_1]$ are $[123/200,40/64]$
and $[343/500,44/64]$, respectively. For the two
thresholds use the same series at
the displayed rational arguments.
Thus $r_0<V/2^{e_b}<999999r_1/1000000$.
The relative gap has $\Delta/V>1/10$,
so $H=p^2$ and
$D/V<1000001/1000000$ at these
widths, by the earlier interval
inequality. It follows that
$r_0<D/2^{e_b}<r_1$.
These examples concern the
codec guard at fixed widths.

### Three modes from the representative residue

For $m=m_b$ divisible by three,
offer a further three-mode field
at the same entropy width $e_b$.
Put the pivot-zero representative
first in the chunk and use its
residue as the distinguished digit
$a_0$. If needed swap it into first
position when forming the field and
use the same lane order for signs,
within the $O(p)$ field work.
Choose the nonzero three-bit tail
syndrome $1+(a_0\bmod3)$.
Each such syndrome has two possible
three-bit tails. Hence the high
prefix and one bit selecting the
tail provide $e_b-2$ payload bits
at each syndrome.

The remaining payload consists of
the quotient $\lfloor a_0/3\rfloor$
in radix $m/3$ and the other $q-1$
full residues in radix $m$.
Its cardinality is $V'=m^q/3$.
Use the entropy codec recurrence
from scalable-packed.md with
precision $H=p^2$ and seed the
last $\ell$ full residues, where
$\ell=h+\min\{j:m^j\ge p^2\}$.
Require $\ell\le q-1$.
The first group in decoder order
is the digit of radix $m/3$,
omitted when that radix is one.
The remaining full residues
outside the seed use the same
full and shorter groups as before.
Every group radix divides $m^\ell$
and the normalized lower quotient
is at least $H$. The telescoping
proof gives a public interval
\[
 [A'_0,A'_1)=
 [\lfloor V'(1-\epsilon)\rfloor,
  \lceil2V'(1+\epsilon)\rceil),
 \qquad \epsilon=2(q+1)/p^2 .
\]
Require $A'_1-A'_0\le2^{e_b-2}$.
All tests use exact integers.
The payload integer translated by
$A'_0$ fits in $e_b-2$ bits, with
any leading zero bits included.
Store its high $e_b-3$ bits and
encode its low bit using the two
tails of the prescribed syndrome.

This choice admits the same bit
omission rule as the earlier
shared field with one three-bit
block. Every field has exactly
one short mode. Once the client
recovers the payload and syndrome,
it restores the first digit as
three times the decoded quotient
plus the syndrome index minus one.
The other digits are reconstructed
by the same charged entropy decoder.
Term-wise step widths are still
$O(\log p)$, and the first radix's
extra lookup table is polynomial
and explicitly generated. A field
costs $O(p)$ to construct or read
and decode. Its direct Walsh bound
is $g e_b-\lceil g/3\rceil+2$.
Apply the usual positive-saving
test. Prefer this trial in a
direct-price tie with the same
component and layout as an earlier
mode trial. Keep the earlier
codebooks, including the lower
direct-price choices.

The setup improvement is available
at fixed layout parameters where
this option ties the preceding best
direct field price. For example,
take $p=q=2^u$ at
\[
        (b,u)=(1,1114),(3,1113),(5,1244).
\]
The 420-term positive series and
first-omitted remainder bound in
scalable-packed.md show that
\[
      7494/10000 < m^q/2^{e_b}
                    <7498/10000 .
\]
To check the ratios, enclose the
fractional part of $q\log_2 m$
between $1-\log_2(10000/7494)$
and $1-\log_2(10000/7498)$
using that series after reducing
$m$ by $2^b$.
Here $H=p^2$ for the earlier
entropy interval, and both
$D/V$ and $(A'_1-A'_0)/V'$
are below $10001/10000$ by
the same interval proof.
Thus $D/2^{e_b}<3/4$ and
$A'_1-A'_0<2^{e_b-2}$.

Neither a second block together
with length three nor two rotated
modes fit the earlier interval at
these widths. The former has
capacity at most
$(3/4)u/(u+1)<7494/10000$,
and the latter at most $2/3$.
A product with no length-three
block would need
$\prod_a(1+x_a)\ge(8/7)^{7/3}
>10000/7494$ to save at least
one third per field by the
concavity estimate above.
The strict comparison follows
by cubing on positive integers.
It gives a fixed gap from one
third. The interval also exceeds the
capacities of both coupled
syndrome tables.
Hence at large $g$ the ordinary
one-block three-mode bound is
the earlier best direct price
for this same layout. The new
trial matches it with less
setup work in the asymptotic
bounds of the two layouts.
These are codec comparisons,
without an assumption about
the selected outer component.

### Reuse one suffix transform for these modes

For each of its three modes, form
a single global flag array on
physical frequencies. At a
frequency $\omega$, the flag
is one exactly when the stored
Walsh residue modulo three is
the mode minus one. Converting
physical to the stored logical
frequency, making the full
addressed transfer, and testing
the residue cost $O(p^2)$ per
position. Compute the integer
Walsh transform only in the
suffix of these arrays, separately
at every prefix value. With
$O(p)$-bit butterflies and
addresses over $p-K$ stages,
the total is $O(Mp^2)$.
Let $F_i(u,\eta)$ denote this
transform at prefix $u$ and
suffix frequency $\eta$.

For a fixed query prefix $\sigma$,
the pivot-zero representatives
of $V_\sigma$ are exactly those
with zeros at its prefix pivot
coordinates, and arbitrary
values at all other positions.
As the first chunk residue is
at that representative, its
short flag is read directly
from the global flag array.
At a frequency $(\eta_P,\eta_S)$
annihilating $V_\sigma$, its
quotient Walsh value therefore
equals
\[
 \sum_{u:\,u\text{ is zero on the pivots}}
        (-1)^{u\cdot\eta_P} F_i(u,\eta_S).
\]
For each code message $v$ and fixed
$\sigma$, evaluate this sum only
at the frequencies $(\sigma,\tau)
\odot c(v)$ needed for the small
suffix support cubes. The number
of such values per prefix is at
most $1+A^+$, and the prefix sums
have polynomial size in $p$.
Even after all $2^K$ prefixes and
full address work this is $o(M)$
by the positive moment exponent
gap. The supported-cube Möbius
work is also subleading as below.
Finally the suffix zeta transforms
have a total of $O(Mp^2)$ addressed
work across all query prefixes.
Store the least maximizing mode
by the same rule. This proves
$O(Mp^2)$ setup for the extra mode
option, including its already
charged spectrum and field scans,
with one spectral state copy.
The other mode options keep their
earlier preprocessing accounting.

### General mode setup by Walsh and subset transforms

For the earlier mode options, first
apply the quotient Walsh transform
as described here. The representative
residue option above replaces that
step with its common suffix transform.
For a growing component and a fixed
prefix $\sigma\in\mathbb F_2^K$ of the
physical Walsh mask, the span $V_\sigma$
of the chosen orientation is determined
by $\sigma$. Fix a mode $i$. On each
coset of $V_\sigma$ define a flag $f_i$
equal to one if its field in mode $i$
is short, and zero otherwise. For a
shared field use instead the
integer number of erased bits
saved in that mode, at most eight. Regard
$f_i$ as an integer function on the
quotient by $V_\sigma$. Generate its
values during setup from the field's
integer or stored tail according to
the codec. A quotient
Walsh transform costs $O((M/q)p^2)$
bit operations: there are at most $p$
stages of $O(p)$-bit addressed
butterflies on $M/q$ flags.
A quotient character corresponding
to a frequency vector $\eta$ on the
original cube is indexed by its
evaluations on a public complement
basis, for $\eta\in V_\sigma^\perp$.

For any $y=(\sigma,\tau)$ and all
code messages $v$, the frequency
$y\odot c(v)$ annihilates $V_\sigma$.
The expression
\[
       2^{-d}\sum_{v\in\mathbb F_2^d}
               \widehat f_i(y\odot c(v))
\]
using this quotient Walsh transform
is exactly the number of field bits saved on the
Walsh query. Indeed, expand the
transform on the cosets. Averaging
the signs over messages gives one
precisely on those cosets in the
annihilator of $y\odot C$, and
zero on the others.

For each $v$, the summand as a function
of the suffix $\tau$ depends only on
the support $S_v$ of the suffix of
$c(v)$. Read its values on that small
cube from the transformed flags.
Perform the integer subset Möbius
transform on $S_v$ to turn these values
into coefficients $a_v(B)$, $B\subseteq S_v$,
so the summand at a suffix support
$X$ is $\sum_{B\subseteq X\cap S_v}a_v(B)$.
Accumulate $a_v(B)$ into a single
suffix array at subset $B$. The full
subset zeta transform of that array
gives the numerator for every
$\tau$ at once. Divide by $2^d$ and
compare the counts of the selected
codec's modes at each mask, using the
least maximizing mode for the table.
Reuse one suffix work array and retain
the best count and index so far.
All these transforms are integer
addition and subtraction. Intermediate
counts have $O(p)$ bits since each
transform and sum magnifies the
maximum by at most a constant number
of cube cardinalities. All memory
addresses and frequency-coordinate
calculations are explicitly charged.

The small-cube calculations of one
prefix cost $(1+A^+)\operatorname{poly}(p)$,
since $\sum_v2^{|S_v|}\le1+A^+$.
This is $o(M)$ by the positive
moment bound and fixed exponent gap.
Each final suffix transform costs
$O(M2^{-K}p^2)=O(Mp)$, and the
quotient Walsh transform costs
$O(Mp)$ because $q\ge p$. Reading
flag inputs in the quotient order
costs at most $O(p^2)$ per field
including conversion of public
basis coordinates, also $O(Mp)$.
There are $2^K$ possible prefixes
and $O(\log p)$ modes. Total
additional setup is $O(Mp2^K\log p)$.
With the shared field the persistent
mode array costs $O(M\log\log p)$
bits and there is one spectral copy.
With the rotated trial the mode
array costs $O(M)$ bits and there
are at most four spectral copies.
Both fit the previous persistent
state order. Temporary transform
arrays are released. In aggregate
the actual bound for preprocessing
is $O(n(\log_2 n)^{1+1/\lambda}\log_2\log_2 n)$.
For plans without a stored mode
the earlier setup bound still holds.

