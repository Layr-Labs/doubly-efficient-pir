# Distinct raw replies with prefix counts

For a rank-$d$ generator on $p$ coordinates let
$E_v=\{z:z\odot c(v)=0\}$ for $v\ne0$, $E=\bigcup_v E_v$,
and $A=\sum_v|E_v|$. The distinct raw reply reads
each original $b$-bit digit at $x+E$ once. Duplication
savings pay its public count header.

## Public duplicate bound and selection

When $d\ge2$ put $m=2^d-1$ and set
\[
 \rho_d=\frac{\binom{2^{d-1}-1}{2}}{\binom m2}
       =\frac14-\frac{3}{4m},
 \qquad
 D_{\rm pair}=(m-1)2^{\lfloor p\rho_d\rfloor}.
\]
Each nonzero column has two zero evaluations on fraction
$\rho_d$ of the unordered pairs; a zero column has this
on all pairs. By convexity, the sum of pair intersection
sizes is at least $\binom m2 2^{p\rho_d}$. At multiplicity
$k\ge1$, $\binom k2\le (m/2)(k-1)$. Thus
$A-|E|\ge D_{\rm pair}$. A weight-$j$ mask has generator
rank at most $j$ and at least $2^{d-j}-1$ witnesses,
so also
\[
 D_{\rm rank}=\sum_{j=0}^{d-2}(2^{d-j}-2)\binom pj
             \le A-|E|.
\]
Use the exact integer $D_*=\max(D_{\rm pair},D_{\rm rank})$.

Set $a=\lceil7p/16\rceil$, $q=p-a$. Prefix-rank-counts.md
orders coordinates and gives easy counts. The base
budgeted-prefix.md header, when counts are sent, gives
a $p$-bit total and $q+1$ bits per designated bin. These
fit since $|E|\le A<2^p$ and a bin holds at most $2^q$.
Thus $H_*=p+(q+1)2^a$ bounds that header. Later class
formats use raw-relation-counts.md. Their guarded
certificate is at most $bA$. Probes are $b|E|$, and
the reply adds its actual header. Repeated witness and
finite partition fallbacks retain their own formats.

At $d=\xi p+O(1)$, the term $j=d-2$ gives
$D_*\ge2\binom p{d-2}=\Omega(2^{pH_2(\xi)}/\sqrt p)$.
Since $1/8<\xi<1/2$ and $H_2(1/8)>1/2>7/16$
(the strict bound uses $(8/7)^7>2$), $H_*=o(bD_*)$.
The base gate eventually holds and both its raw bill
and reply save $\Omega(b2^{pH_2(\xi)}/\sqrt p)$ bits
against repetition. No raw certificate increases.

## Server order, addresses and probes

Generate witness offsets and sort tagged reordered
keys. Scan equal offsets, read each distinct digit
once at $x+z$, and buffer it in key order. During
the scan count each designated bin, using representatives
for class formats. Send the charged header and fields. Sorting and
data work cost $O((A+2^{p/4})\ell)$ and bin counters
cost $O(2^a\ell)$, including addresses. For a fixed
database the reply and trace are deterministic in
the role's uniform mask.

## Client positions with a serial input

Form the correction offsets of client-work.md, at
most $2^d$ in a component. Sort their keys with
$2^d\operatorname{poly}(\ell)$ addressed work.
Use prefix-rank-counts.md to rank easy bins. A full
bin uses its low ordinal. For a hard nonfull class,
scan smaller low ordinals and count deficient spans,
or use the bounded lookup below. All bins of a class
use the same counts and low rank function.

## Bounded lookup for hard low-bin ranks

Project low columns to the high-span quotient of dimension
$k$. Let $B$ be the largest requested low key of the class.
Let $H$ be the dual price below if at most $B$, and $B$
otherwise. Try the census of all low spans by column joins,
capping each stage at $\lfloor H/(2q+2)\rfloor$ entries.
On failure use the priced dual method if available, or
the literal scan. Rank zero is immediate.

On the completed span set, initialize $Z_0(S)$ to
$\mathbf1_{\dim S<k}$. For the lowest $i$ bits
advance by $Z_{i+1}(S)=Z_i(S)+Z_i(S+\langle c_i\rangle)$.
Both joins are attained spans. These are counts of
suffix subsets that leave the carried span deficient.
Traverse a low key from high bits down. At each one,
add $Z_i(S)$ for the earlier zero branch and adjoin
that bit's column. The sum is the exact within-bin
position. Share the table among all requests in the
class. Census and lookup tables fit the old $2^q$
visit envelope; all addresses, joins and integer
operations cost polynomial work per entry in $\ell$.

For the earlier width-32 example at $p=72,d=15$, use
12 basis types five times and the last three four times,
one high basis first and low multiplicities three on the
first ten and two otherwise. Then
$A/2^{72}=(33/32)^{12}(17/16)^3-1<1$.
With all low bits selected, the hard class has span zero.
Place the first type in the lowest three slots. Its key
$2^{40}-8$ costs at most $82\cdot2^{15}$ span visits.

### Dual counts on earlier branches

For each requested key, take its earlier zero branches as
above. Contract the span of selected higher bits and retain
only the suffix columns. A remaining set that cannot span
the contracted quotient gives all $2^i$ suffixes; a zero
quotient gives none. Otherwise compute the exact count
by complementary dual types from raw-relation-counts.md,
including the factor for projected zero columns.
Price each branch at one in the trivial cases and $2^s$
for $s$ nonzero dual types otherwise. Use the sum over
requests of a class if it is at most $B$. If it beats the
primal table price, the lowered cap selects it. Otherwise
the earlier table still fits. Each priced term and its
addresses cost $\operatorname{poly}(\ell)$; pricing alone
is polynomial per key. A failed census stays within the
same envelope, including when it falls back to literal scan.

Use the connected 19-type width-32 example from
raw-relation-counts.md. Put the six low columns containing
$e_1$ in the six least significant slots. Let $y$ select
the other low columns and no high columns. Its rank is
14, so the only requested key is $B=2^{40}-64$ in hard
class zero. The span table has at least $2^{15}$ states.
Each suffix relation space is the restriction to retained
types of original relations supported on those types and
the contracted ones. Indeed selected suffix dependencies
extend by columns of the contracted span. The projection
kernel is supported on contracted types. Thus equal
original dual columns remain equal on retained indices.
Repetitions and projected zeros can be grouped by keeping
one representative per nonzero type, making the same
argument apply. Each suffix has at most five dual types,
so at most $40\cdot32$ visits suffice. This is the last
valid key, with rank $898020754611$.

Read the header serially. Add within-bin ranks to
the exact high prefix sums from raw-span-classes.md
or the literal bin scan, then consume the same fields
through the charged counter. An unused component
uses its decoded or public total. All low ranks cost
$2^{d+q}\operatorname{poly}(\ell)$ per component,
below the leading order by $d+q\le(\xi+9/16)p+O(1)$
and $\xi+9/16<\theta$. Client-work.md charges every
serial bit, address and position. Recovery and state
are unchanged.
