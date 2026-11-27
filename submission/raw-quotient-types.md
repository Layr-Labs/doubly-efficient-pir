# Count quotient types and pack the unresolved count ranges

This is a further option for the distinct main raw reply
of raw-span-classes.md. Use the same grouped high spans,
representative order, easy and full bin rules, and
reordered keys. For each remaining class with high span
$R$, let $k=d-\dim R>0$. Map the $q$ low columns to the
quotient by $R$ by deterministic elimination. Remove the
$z$ columns that are zero in the quotient, and group the
others by their quotient vector. Let $w_1,\ldots,w_m$ be
the distinct nonzero quotient columns in increasing order
and $e_1,\ldots,e_m$ their multiplicities. Write
$t_i=2^{e_i}-1$. All this information is public.

The chosen low-column subset has the same quotient span
as the set $S$ of its selected nonzero types. For each
$S$ there are precisely $\prod_{i\in S}t_i$ low words
on the nonzero positions selecting exactly these types:
any nonempty subset of the $e_i$ copies gives the same
type. The removed $z$ zero columns multiply every count
by $2^z$ and never change the span. Thus the exact count
for a bin of this class is $2^z$ times
\[
 C_R=\sum_{\operatorname{span}\{w_i:i\in S\}\ne\mathbb F_2^k}
                         \prod_{i\in S} t_i.
\]
Use the same full-rank membership test in the quotient
as before. The additional count compression does not
change the actual order or width of any payload field.

## Bound a count and enumerate types within the old budget

Let $b_j$ be the coefficient of $X^j$ in
$\prod_i(1+t_iX)$, obtained for $j\le k-1$ by the
truncated product of linear factors. All choices using
at most $k-1$ types are deficient, so
\[
                      L_R=\sum_{j=0}^{k-1}b_j\le C_R.
\]
On a low word using $j\le k-2$ distinct nonzero
types, the witness multiplicity is at least $2^{k-j}-1$.
Hence, if $A'_R$ is the repeated witness count with
the zero quotient columns removed, an upper bound is
\[
 U_R=\min\left(2^{q-z},
         A'_R-\sum_{j=0}^{k-2}(2^{k-j}-2)b_j\right).
\]
Compute $A'_R$ by summing the nonzero quotient witness
volumes, the same public enumeration as in
budgeted-prefix.md. The original repeated count is
$2^z A'_R$. After multiplying $U_R$ by $2^z$, this
upper bound is at most the earlier upper bound based
on the weight of the original low word. Indeed every
such word selects at most as many distinct nonzero
types as it selects column positions. The duplicate lower bound $2^{k-j}-2$, taken as zero
when $j>k-2$, can only increase when the size bound $j$
decreases. Summing the stronger estimates over all low
words and taking the minimum with the bin capacity gives
the claimed upper count.

If $L_R=U_R$, the class count is already public.
For other classes in representative order, enumerate
their $2^m$ type subsets and apply the displayed exact
weighted sum. Take the longest prefix of those classes
whose sum of costs $2^m$ lies within the same old budget
of $2^{\lfloor25p/32\rfloor}$. As $m\le q$, this visits
at least every class previously enumerated, except
classes already known exactly. Every visited count
then applies to all members of its class. Each enumeration
step takes $\operatorname{poly}(\ell)$ addressed work
for membership, a product of factors with $O(\ell)$-bit
total product and the accumulator.

## Fixed-width packets of count offsets

For each unresolved class, encode its reduced ordinal
$C_R-L_R$ in the public range $[0,U_R-L_R]$. Its radix
is $U_R-L_R+1$. Pack consecutive groups of $p$ such ordinals in mixed
radix, first ordinal least significant, allowing the final
group to be shorter. The packet field width is $\lceil\log_2 P\rceil$ for
the product $P$ of its radices, computed as the bit length
of $P-1$. There is no
length prefix. This costs no more than adding the
widths for the individual ordinals. Since $L_R\ge1$,
an individual width is at most $q-z$, in place of
$q+1$ in the preceding class header. The packet width
is at most $O(\ell^2)$ bits.

Role zero obtains the original representative count
in its same sorted scan, divides exactly by $2^z$,
subtracts $L_R$ and forms each fixed-width packet.
The client unpacks by repeated division in the public
class order, adds $L_R$ back and multiplies by $2^z$.
It combines the reconstructed class counts and exact
counts as before, including when skipping unused replies.
All input bits, transient packets and bit addresses are
charged. Use the same exact offsets and the original
within-bin rank procedure to find desired payload fields.
No total field is needed.

For the common raw certificate use each public exact
count or $2^z U_R$ as applicable, multiplied by the
number of bins in its class. Keep the earlier global
cap $A-D_*$ when any count is unresolved and the exact
sum otherwise. Compare the resulting payload upper
bill plus packet widths with $bA$ as before. Every
earlier public resolved count is still exact and no
local upper bill increases. The old class header is
therefore never cheaper on the same public generator.
If the earlier distinct class header has $U$ unresolved
classes, this header has at most $U$ unresolved classes
and at most $q$ bits per class before packing. It therefore
saves at least $U$ actual reply bits and $U$ in the common
certificate on the fixed component relative to that
earlier distinct format.
The original selected layout is kept as a candidate.
The sorted payload addresses, state and mask marginals
are unchanged.

Each extra public quotient calculation or coefficient
product is polynomial in $\ell$ per addressed prefix
or class, other than the already bounded enumeration
budget and the old low witness upper counts with exponent
$7/16+\xi$. Each encoded or decoded packet costs
$\operatorname{poly}(\ell)$ bit work including complete
addresses, and there are at most $2^a$ fields and
packets. All extra work is dominated by the unchanged
planning terms, below $\theta$. The complete local view
for a fixed database continues to be a deterministic
function of the role's respective uniform mask.

## Exact representative budgets

For a conditional-expectation generator with $p=46,d=10$,
take the first six generator columns in the first three
message coordinates. Apply the ordinary high pivot order.
This produces $a=21,q=25$, with 1644 hard nonfull bins
in 1415 classes. The previous enumerations resolve 1024
classes and its header is $(25+1)(1415-1024)=10166$ bits.
The new distribution of type-mask exponents $m$ among
these classes is as follows.

| $m$ | 21 | 22 | 23 | 24 | 25 |
|---:|---:|---:|---:|---:|---:|
| Classes | 3 | 46 | 223 | 551 | 592 |

Their weighted sum is 31178358784, strictly below $2^{35}$, the
budget at $p=46$. Consequently this example resolves
all classes and sends no header. The public duplicate
bound already exceeds the old header, so its prior
distinct-format guard passes for every positive $b$.
The supplied raw-quotient-witness.py reproduces the
class distribution and all finite comparisons using
only exact integers.

For $p=56,d=12$ take the first twelve columns in the
first six message coordinates. The high partition gives
$a=25,q=31$ and 15506 hard nonfull bins in 14581 classes.
The preceding format serves 4096 classes from the public
budget and sends $32(14581-4096)=335520$ header bits.
The new type-mask histogram is as follows.

| $m$ | 26 | 27 | 28 | 29 | 30 | 31 |
|---:|---:|---:|---:|---:|---:|---:|
| Classes | 1 | 28 | 238 | 1524 | 4733 | 8057 |

The first 5431 classes in the specified representative
order are enumerated at cost 8795824586752 within budget
$2^{43}$. The next class would exceed the budget.
The remaining public ranges use 239164 bits if their
offsets are sent separately, or 233832 with the specified
mixed-radix packets. The header comparison concerns these
conditional component generators; it requires no assumption
about which whole-database layout is selected.
