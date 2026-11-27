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
The original repeated count is $2^z A'_R$, computed
by the same nonzero-normal sums. The duplicate lower
estimate is at least that based on the original low
word weight, since a word uses at most that many
nonzero types and the bound decreases with this size.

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
of $P-1$. There is no length prefix, and separate fields cost at least as much. Since $L_R\ge1$,
an individual width is at most $q-z$, in place of
$q+1$ in the preceding class header. The packet width
is at most $O(\ell^2)$ bits.

Role zero gets each count in its sorted scan, divides
by $2^z$ and subtracts $L_R$. The client unpacks by
division, restores $L_R$ and the factor $2^z$, then
processes the original positions and ranks. There is
no total field. The bill uses each exact count or
$2^zU_R$ with its class multiplicity and retains the
global cap $A-D_*$ when any count is unresolved.
With $U$ old unresolved classes the header saves at
least $U$ actual and certified bits, since each new
ordinal needs at most $q$ bits instead of $q+1$.
Keep the previous choice. All arithmetic and packet
addresses are polynomial in $\ell$ per class besides
the charged normal sums and exact enumeration.
The state, masks and payload are unchanged.

## Exact representative budgets

For a conditional-expectation code at $p=46,d=10$,
take the first six columns in the first three message coordinates. Its 1644 hard bins form 1415
classes. The old header is 10166 bits. Type counts for
$m=21,22,23,24,25$ are $(3,46,223,551,592)$, giving total
enumeration cost 31178358784 below $2^{35}$. The header
is empty. Raw-quotient-witness.py replays these integers.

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
