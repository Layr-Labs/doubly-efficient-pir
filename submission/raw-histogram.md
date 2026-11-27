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
Budgeted-prefix.md gives the final public
certificate $R_{\rm raw}$ and the header.
When any counts are transmitted, the
header sends a $p$-bit total $|E|$ and
$q+1$ bits per transmitted bin. Counts fit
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

Use the reordered keys of prefix-rank-counts.md.
Generate repeated witness offsets, sort tagged
tuples by key as there, and scan equal-offset
groups. Write each distinct digit once to the
transient reply sequence, using its original
database address $x+z$. Obtain the total and
the counts for transmitted bins during the same scan.
Counters can be maintained in one short
register per active count, then stored when
moving to the next prefix. Emit the charged
header when present, followed by the fields
in the sorted order. The sorted list already
gives the final wire order.

The sort and scan cost
$O((A+2^{p/4})\ell)$. Generating, storing
and sending all necessary counts costs
another $O(2^a\ell)$, including full
addresses and transient transfers. Both
bounds include the work to read and append
each digit. The public order and rank
planning are charged in prefix-rank-counts.md.
The state, reply and full access trace are
deterministic given the database and the
role's own mask, preserving view privacy.

## Client positions with a serial input

For the target component form the same desired
raw correction offsets as in client-work.md.
There are at most $2^d-1$ at full rank and
one at rank drop. For each requested offset $z$,
form its reordered key and use its high
prefix to identify the bin.
In a hard bin enumerate the smaller low
$q$-bit ordinals and count those in the raw
union. Test membership using the generator
columns in the reordered positions. The
selected columns have rank less than $d$
exactly when that candidate is in the union.
Binary elimination tests this in polynomial work
in $\ell$. This gives the zero-based within-bin
ordinal for $z$ without enumerating the full
raw witness union. In an easy bin get the
within-bin count from prefix-rank-counts.md.
Sort the requested positions by reordered key using $2^d\operatorname{poly}(\ell)$
work with addresses charged.

Process the bins in order. Read the transmitted
counts sequentially and regenerate the public
counts by budgeted-prefix.md. Maintain a running sum
of preceding counts. Add it to each within-bin
ordinal at the appropriate bin to obtain its
position in the distinct field sequence. A
component without the target is consumed
using its initial count when transmitted or
its public total when all counts are exact.
For the target use the same charged serial
counter between the needed fields.

The enumeration of requested low prefixes costs
$O(2^{d+q}\operatorname{poly}(\ell))$ per component,
with $d+q\le(\xi+9/16)p+O(1)$ and
$\xi+9/16<\theta$. Public count planning is
also below the main work exponent by
budgeted-prefix.md. The main plans have
at most $O(\ell)$ components, so this work
is lower order than
$n^\theta b_0^\xi\log_2\ell$. All reply bits
retain the $O(C\log\ell)$ serial-input charge.
The spectral client algorithm and all its
address charges are as in client-work.md.
The raw format changes neither the recovery
identity nor the persistent states.
