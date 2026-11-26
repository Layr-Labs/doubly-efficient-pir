# A finite coded option with literal raw state

Use the same notation and odd plus modulus as in proof.md.
Try this option only for $\ell\ge20$. Compute $B$ as the
least integer at least three with $4^B3^\ell\ge4^\ell$,
and set
\[
 a=\min\left(n,\left\lceil\frac{2n}{2^B}\right\rceil
                      +2^{\lceil3\ell/4\rceil}\right).
\]
The first $a$ bits are a raw prefix. Partition the rest
by the ordinary rule in proof.md with minimum width $B$
in place of $R$. There may also be a raw suffix.
Role zero holds the $n$ original bits in order.
Its answers contain the ordinary raw replies, then the
literal prefix, then the literal suffix.

On a component with $p\ge\lceil3\ell/4\rceil$ use
frequency blocks of length $D=2^B$ and restrict the
lowest $B$ generator columns to the first $c=\lfloor B/2\rfloor$
message coordinates in code generation. Use the same
conditional expected raw witness volume, dimension
bracket and tie rules as in proof.md. Smaller components
use the unrestricted code and canonical fields. In a
block of $D$ coefficients choose the least missing label
from $[0,D]$. Such a label exists because there are
$D+1$ candidates. Since $b\ge B$, the candidate set is
inside $[0,2^b]$. Store the label in $B+1$ bits and the
ranked coefficients in $b$-bit fields. Each component's
coefficients come before its label array in role one's
state. All bases and strides are public.

For a prefix or suffix target use the dummy target shift.
Every ordinary target uses its component-local record ordinal
as the target shift. A full-rank query in a block component
returns one label per occupied block, then the selected
ranked coefficients. Recover the canonical coefficients
using the same deletion inverse and block Gray order as
in proof.md, with $h=B$. The server reads the $B+1$-bit
label directly, and transmits it in that width. The rank-drop
rule, odd-ring identity and raw correction decoding are
unchanged. The client uses the directly returned bit if
it requested the prefix or suffix. Reply lengths depend
only on the chosen public layout and the local mask.
The two mask marginals and deterministic answers give
the same complete-view privacy argument.

## Exact size, public guards and finite cost

The elementary inequalities $1/5<\xi<1/4$ follow from
$2^3<3^2$ and $3^5<2^8$. Thus when $\ell\ge20$,
\[
 5\le B=\lceil\xi\ell\rceil\le\xi\ell+1<\ell/2.
\]
For a restricted component, $p\ge3\ell/4$ gives
$d\ge\xi p-1/2\ge\xi\ell/2+1/2\ge c$ because
$\xi\ell/4>1$. Also $B\le p$. The expectation bound on
the raw repeated list is multiplied by
\[
 \kappa_B=1+2^{-\lfloor B/2\rfloor}(4/3)^B
          \le 1+256/243 < 21/10 .
\]
Indeed the excess decreases by a factor $8/9$ when $B$
increases by two, and the larger of the values at five
and six is the one at five. Hence $A<M$ since
$A\le\kappa_B\sqrt2 M^\theta$ and $M^\xi>2^3$ at $p\ge15$.
The unrestricted rank check also holds. At full rank
every occupied frequency block contains at least
$2^{B-c}$ selected terms, by the low-coordinate rank
bound. In particular $p-d\ge B-c$ since the all-ones
mask is full rank. All these tests are public.

On role one the accumulated exact overhead beyond
$bM$ bits per ordinary component is
\[
  \sum_{\text{block components}} (B+1)M/2^B
      +\sum_{\text{canonical components}} M
  \ \le\ \frac{2n}{2^B}+2^{\lceil3\ell/4\rceil}.
\]
The first term uses $M\le bM/B$ and $B+1\le 2B$.
The second uses the strictly decreasing distinct powers
with $p<\lceil3\ell/4\rceil$. The prefix budget is at
least this overhead whenever $a<n$, so role one stores
at most $n$ bits and both roles store at most $2n$ bits
in total. If $a=n$, all data can be returned as a
raw prefix with empty role-one state. In fact for
$\ell\ge20$ the proposed prefix is less than $n$:
$2^\ell\le3n$, $2^B\ge n^\xi$, and
$2^{\lceil3\ell/4\rceil}<5n^{3/4}$ imply the
unclipped prefix is at most $8n^\theta<n$.
The last inequality follows from $n\ge2^{19}$ and
$n^\xi>8$.

The integer upper bound $W$ in proof.md counts the
entire prefix, suffix and upload. In a block component
the spectral per-term charge in $W$ is at most
$b+(B+1)/2^{B-c}\le (23/20)b$, using $B\ge5$.
The total component charge in $W$ is therefore at most
\[
 bM^\theta\left(\kappa_B z+(23/20)/z\right)<4bM^\theta
\]
by convexity on $[1/\sqrt2,\sqrt2]$ and the bound
$\kappa_B<21/10$. A canonical component's charge is
also below $4bM^\theta$, using $b+1\le(6/5)b$.
At each partition step the unpartitioned length drops
by at least the factor $1/B$ and all widths satisfy
$b<2B<\ell$. Thus the sum of the component bounds is
at most $4n^\theta\ell^\xi/(1-B^{-\theta})<6n^\theta\ell^\xi$,
since $B\ge5$, $\theta>3/4$ and $5^{3/4}>3$.
The remaining unpartitioned suffix has fewer than $32B$
bits. Together with the $2\ell$ upload this is below
$18\ell<n^\theta\ell^\xi$, since $n/\ell\ge2^{19}/20>18^2$
and $\theta>1/2$. Including the prefix,
\[
                    W<15n^\theta\ell^\xi \quad (\ell\ge20).
\]
At $\ell<20$ raw-only cost $n$ obeys
$n<16n^\theta\ell^\xi$, because
$n/\ell<2^{19}/19<16^4$ and $\xi<1/4$.
These estimates give a uniform bound once the public
selection takes the least certificate among the options.

Conversely this option's certificate is
$\Omega(n^\theta\ell^\xi)$ as $n\to\infty$. The prefix
is $o(n)$, so the first ordinary component has
$bM=n-o(n)$ and $b\ge B=\Theta(\ell)$. Its contribution
to $W$ includes at least $b2^{p-d}\ge bM^\theta/\sqrt2$.
The main palette option will therefore have the strictly
smaller certificate eventually. This fact preserves its
asymptotic setup and online bounds.

## Charged setup of this option

Use the same addressed code generation and exact public
selection as in proof.md. Copy the original database to
role zero. Compute the ordinary Walsh transforms modulo
$2^b+1$ by the direct addressed butterflies. There are
$pM/2$ butterflies per component, with $O(\ell)$ bits
per address and $O(b)$ bits per residue. This option uses
$P=O(n\ell)$ bit operations including the public setup:
$M\le bM/B$, $p=O(\ell)$, and $B=\Theta(\ell)$.

For each spectral block initialize $D+1$ transient flags.
Scan the $D$ canonical coefficients, mark each observed
candidate label and scan the flags to get the least absent
one. Write the label and a second scan's ranked $b$-bit
fields. This takes $O(D\ell)$ per block, including all
addressed bit transfers, initialization and flag accesses.
The flags and canonical temporary arrays are discarded.
Online per-term work is $O(\ell)$, including full addresses,
literal transfers, block order, and canonical recovery.
Code regeneration, exact layout selection and the radix
buckets have the lower-order charges of proof.md. In
particular this finite option does not require persistent
public query tables or an uncharged setup computation.
