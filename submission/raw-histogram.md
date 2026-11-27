# Distinct raw replies with prefix counts

In the main palette plans a binary generator of
dimension $d$ on $p$ physical coordinates defines,
for each nonzero message $v$, the offset cube
$E_v=\{z:z\odot c(v)=0\}$. The raw side stores
the original $b$-bit digits. It reads the digits at
the translate of $E=\bigcup_{v\ne0}E_v$ by its
mask $x$. The repeated volume is $A=\sum_v|E_v|$.
This section gives a distinct-offset wire order
and a public certificate that pays for the
metadata from removed duplicate occurrences.

## Public duplicate bound and selection

When $d\ge2$ put $m=2^d-1$ and set
\[
 \rho_d=\frac{\binom{2^{d-1}-1}{2}}{\binom m2}
       =\frac14-\frac{3}{4m},
 \qquad
 D_{\rm pair}=(m-1)2^{\lfloor p\rho_d\rfloor}.
\]
For a nonzero generator column, exactly
$2^{d-1}-1$ nonzero messages have zero output
at that column. Hence among all unordered
distinct nonzero message pairs, a fraction
$\rho_d$ have two zeros there. A zero column
has this property for every pair. It follows
that the mean number of common zero coordinates
of a pair is at least $p\rho_d$. Convexity of
the exponential gives
\[
 \sum_{v<w}|E_v\cap E_w|
      \ge \binom m2 2^{p\rho_d}.
\]
For an offset of multiplicity $k\ge1$,
$\binom k2\le (m/2)(k-1)$. Summing over
offsets now gives $A-|E|\ge D_{\rm pair}$.

For a second lower bound, a mask $z$ of weight
$j$ restricts the generator to $j$ columns and
so has rank at most $j$. Its kernel contains at
least $2^{d-j}$ messages. If $j\le d-2$, then
its multiplicity is at least $2^{d-j}-1$,
and it contributes at least $2^{d-j}-2$
duplicate occurrences. Thus also
\[
 D_{\rm rank}=\sum_{j=0}^{d-2}(2^{d-j}-2)\binom pj
             \le A-|E|.
\]
Use $D_*=\max(D_{\rm pair},D_{\rm rank})$.
Both quantities are exact public integers.

Let $a=\lceil7p/16\rceil$ and $q=p-a$.
Prefix-rank-counts.md specifies the public
coordinate order and easy counts.
Budgeted-prefix.md gives the base certificate
and its header before the class refinements.
In that base format, if counts are transmitted,
send $p$ total bits and $q+1$ bits per designated bin.
The later class formats use raw-relation-counts.md. Counts fit
because each bin holds at most $2^q$
offsets, and $|E|\le A<2^p$ by the
main component guard. Even a full header
would cost $H_*=p+(q+1)2^a$ bits. The
guard on the actual header makes the
certificate at most the repeated bill $bA$.
The raw probes are $b|E|$ and the reply
has those data bits plus the actual header.
Cases falling back to witness order and
finite partition plans retain their own
formats and raw certificates.

At $d=\xi p+O(1)$, the single term
$j=d-2$ and the binomial entropy estimate yield
\[
 D_*\ge2\binom p{d-2}
      =\Omega\bigl(2^{p H_2(\xi)}/\sqrt p\bigr),
\]
where $H_2$ is binary entropy. Since
$1/8<\xi<1/2$, we have
$H_2(\xi)>H_2(1/8)>1/2>7/16$.
The middle strict inequality follows from
$(8/7)^7>2$ by the binomial expansion.
Consequently the gate holds and
$H_*=o(bD_*)$ as $p$ grows. The actual raw
reply and its public certificate each save
$\Omega(b2^{pH_2(\xi)}/\sqrt p)$ bits relative
to the same plan's repeated witness bill.
Other components are charged by their chosen
public formats. Because all new raw certificates
are at most their earlier values, the overall
selector still satisfies the earlier joint
upper bounds.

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

Project the low columns to the quotient by the high
span, of dimension $k$. To rank the requested low
keys of this class, let $B$ be their largest ordinal.
Build the set of all attainable low spans by adjoining
one column at a time. Use a cap $\lfloor B/(2q+2)\rfloor$
on its size at every insertion. If this cap fails,
scan literally up to the requested keys. Rank zero
is immediate when $B=0$.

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

At $p=72,d=15,a=32$, give the first 12 basis types
five copies each, and the other three four copies.
Put one full basis first among the high columns.
The low list has three copies of each of the first
ten and two of each remaining type. Thus
$A/2^{72}=(33/32)^{12}(17/16)^3-1<1$.
The same $p,d$ early gates give width 32. Let $y$ select all low bits only.
All desired fields use hard high span zero. If the
first type occupies the three lowest bits, its
correction key is $2^{40}-8$. Lookup uses at most
$82\cdot2^{15}=2686976$ entries in place of a scan
to that key.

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
