# One-sided spectral palettes with finite tensor-coded options

Set $\theta=(\log_2 3)/2$, $\xi=1-\theta$ and
$\ell=\lceil\log_2(n+1)\rceil$.
For $x\ge2$ let $I(x)$ count ceiling-log
iterations to reach at most two, and let
$r_0=\max(3,I(I(\ell)+2))$. Define $M_0$ as the
largest power of two with $(r_0+1)M_0\le n$.
If it does not exist, set $b_0=r_0+1$ and omit
the main palette option and define $b_1=2b_0$.
Otherwise put $b_0=\lfloor n/M_0\rfloor$ and
$b_1=\lfloor 2n/M_0\rfloor$. Let $R=2b_0$, $r=b_0-1$, $I_4(x)=\max(4,I(x))$,
$s=\lfloor r/I_4(4r)\rfloor$, $B_*=2^s$ and
$s_0=\lfloor\sqrt r\rfloor$. All these integers
are computed exactly. Set
\[
 \tau(n)=n\min\left(\frac1{16},\frac{43}{40r2^r},
     \frac{9\lceil\log_2(r+1)\rceil}{2r^2 2^r},
     \frac{s_0}{r2^r2^{s_0}},\frac{s}{r2^rB_*},
     \frac{1443}{1000 b_1 2^{b_1}}\right).
\]
The protocol gives exact correctness and perfect
complete-view privacy for every $n\ge2$. It uses one
query and reply per role and no persistent client state.
Role zero stores exactly $n$ bits. The palette, finite
partition and raw plans store the original database on
this role. The fixed-size coded options have the encoded
states in four-record.md, sixty-four-record.md,
tensor-majority.md, multi-factor-tensor.md, asymmetric-sixteen.md
and tensor-cancellation.md.
Role one holds at most $n+\tau(n)$ bits and the aggregate
state is at most $2n+\tau(n)$. At every length,
\[
 \max(T(n),C(n))\le \min\{n,(23/4)n^\theta\ell^\xi\}.
\]
For all sufficiently large $n$,
\[
 \max(T(n),C(n))<(49/20)n^\theta b_0^\xi,
 \qquad
 \max(T(n),C(n))<(283/100)n^\theta r_0^\xi.
\]
Deterministic setup costs $O(n\ell/\log_2\ell)$
bit operations. Server online work is
$O(n^\theta\ell/b_0^\theta)$ and client work is
$O(n^\theta b_0^\xi\log_2\ell)$ bit operations.
The jointly supported envelopes are in bounds-proof.md.

## Partition for the main palette option

Omit the main palette option if $4R>\ell$ or $M_0$
does not exist. Otherwise with $N$ bits remaining
choose the largest power of two $M=2^p$ with
$RM\le N$. If none exists or $M<32$, put the
remaining suffix on role zero as literal bits.
Its length is below $32R$. Otherwise the next $bM$
bits form a component, with $b=\lfloor N/M\rfloor$.
The leftover length is less than $M$.
Every ordinary component has $R\le b<2R$.
Their powers strictly decrease since $R\ge2$.
At large $n$ the first power is $M_1=M_0/2$:
the choice $2b_0M_1\le n$ holds, while
$2b_0M_0>n$ follows from $n<(b_0+1)M_0\le2b_0M_0$.
Its first width is $b_1\in\{2b_0,2b_0+1\}$.

We have $r_0\le r\le2r_0$ and $r\to\infty$,
and every primary width is $O(r)$. For a useful
upper bound put $t=\log_2\log_2\ell$ at large $\ell$.
The iteration count $I(I(\ell)+2)$ is at most
$I(\ell)$. After four ceiling-log iterations from
$\ell$ the value is $O(1+\log_2\log_2 t)$; no more
than that many steps remain. Thus
$r=O(\log_2\log_2 t)$. Since $I_4(4r)\to\infty$,
$s=o(r)$ and $B_*=2^{o(\log_2\log_2 t)}=o(\log_2 t)$.
It follows that $2^{O(B_*+r)}=t^{o(1)}$ with a fixed
implicit constant. In particular it is bounded by
a fixed power of $\log_2\log_2\ell$. These estimates
also imply $2^r=O((\log_2\ell)^2)$.

## Persistent states and public gates

Every ordinary component of $M=2^p$ records uses the
odd modulus $Q=2^b+1$ and the unnormalized Walsh transform
of the original $b$-bit digits. Role zero stores those
original digits, followed by the literal suffix, in the
original input order. For role one try the palette layout
when $p\ge\lceil\ell/2\rceil$, the public inequalities in
spectral-palette.md hold, and the restricted code test below
passes. In that layout a block label deletes one unused
residue; each transformed coefficient therefore fits in
exactly $b$ bits. Store the literal ranked coefficients
in frequency order, then the chunk indices and regional
label dictionaries in the fixed formats of spectral-palette.md.
In a canonical component store the transformed coefficients
literally in $b+1$ bits and use the unrestricted code.
Concatenate the ordinary components in partition order.
Every array base and all choice flags are public.
After the old palette layout and code tests pass, also try
the region-reply code in regional-replies.md. For that
component choose the smaller exact sum of raw and spectral
certificates, preferring the old code at equality.
This leaves the base plan's state lengths fixed.
Compact-chunks.md gives a separate mixed main plan with
two additional palette array geometries for each component.

Write $m$ for the true bit length of all chunk indices
and dictionaries, $a_c$ for the number of canonical
frequency records, and $n_{\rm suf}$ for the raw suffix
length. The exact states have lengths
\[
  S_0=n,\qquad S_1=n-n_{\rm suf}+a_c+m.
\]
Require $S_1\le n+\tau(n)$ by clearing denominators
for each main plan individually. Omit a plan that fails.
These exact layout and code checks precede database reads.
Both main plans are available for all sufficiently
large lengths as proved below.

## Finite option and exact public selection

Finite-layout.md gives a family of finite coded options. They use the
same puncture geometry and the same canonical residue ring.
A raw prefix provides the space for direct frequency block
labels using the larger record width $B$. This option holds
the original $n$ bits on role zero and at most $n$ bits on
role one. The fixed fallback is available whenever $\ell\ge17$.
The extended search also tries layouts for $\ell\ge8$.
A raw-only option is always available. It holds and returns
the original database on role zero, and both queries and the
second reply are empty.

For the palette and finite partition plans let $w$ be the largest ordinary
cube dimension, or zero when there are no ordinary cubes.
Compute the following integer certificate $W$ before
reading the database:
\[
 W=2w+n_{\rm pre}+n_{\rm suf}
      +\sum_{\text{ordinary cubes}}(R_{\rm raw}+V_{\rm charge}).
\]
Here $n_{\rm pre}$ is zero in the main option and equals
the selected finite layout's prefix length otherwise. A canonical
cube has $V_{\rm charge}=(b+1)2^{p-d}$. An ordinary block-label
cube has
\[
 V_{\rm charge}=b2^{p-d}+q_{\rm label}2^{p-d-h+c},
\]
with $q_{\rm label}=H+b$ in the main palette and $h+1$
in a finite layout.
The code guarantees at least $2^{h-c}$ terms in every
occupied block, and $p-d\ge h-c$ since the all-ones mask
has full rank. Thus the exponent is nonnegative and the
formula accounts for all spectral probes, including
repeated index reads. This also bounds the reply length.
The alternative region-reply cube uses
$V_{\rm charge}=V_{\rm region}$ from regional-replies.md,
which includes the complete dictionaries and chunk indices.
The grouped finite block trial uses its exact rank packet charge
from grouped-finite-labels.md in place of the block-label formula.
For the main plans, $R_{\rm raw}$ is the
public certificate of raw-relation-counts.md, at most $bA$,
with the earlier raw options of raw-span-classes.md and
raw-quotient-types.md retained.
For the finite partition plans, use $R_{\rm raw}=bA$
except in the refined and extended finite searches,
where finite-layout.md and the two column-repair
options give guarded exact counts of the raw offset
union to use in place of $A$. Grouped finite trials use the
raw bill of their exact or guarded original codes, with new
packet-restricted codes using their counted distinct unions.
Each certificate bounds the raw probes and reply bits.
The raw-only option has $W=n$.
Four-record.md defines a separate coded option for $n\ge12$
using a two-bit square of four digits and the exact
certificate $W_{\rm four}$. Sixty-four-record.md gives
another coded option and its exact certificate $W_{64}$.
Tensor-majority.md defines a further finite coded option
and its exact certificate $W_{1024}$. Multi-factor-tensor.md
gives five- and four-factor options with their own certificates.
Asymmetric-sixteen.md gives one more fixed-size option and $W_{16}$.
Tensor-cancellation.md gives two further fixed-size tensor options.

Select the available option of minimum $W$, breaking
ties in favor of the mixed main palette plan, then
the base main palette plan, then the finite coded
layouts in their stated order, then the four-record option,
the sixty-four-record option, the original 1024-record tensor
option, the two options of multi-factor-tensor.md in order, the
sixteen-record option, the two cancellation options in
tensor-cancellation.md, and raw-only. The choice, all code trials and all
array sizes are public functions of the length. All
options store $n$ bits on role zero and at most $n+\tau(n)$
on role one, and satisfy $T,C\le W$.

The six declared resource bounds follow from this all-length
selector, the deterministic format guards, and the eventual
main-layout estimates below. The named finite examples in the
component documents illustrate the uniform algorithms and give
arithmetic checks for their parameter choices.

## Public code generation

In an ordinary cube of dimension $p\ge5$ choose the
least nonnegative integer $d$ with $2\cdot4^d3^p\ge4^p$.
Write $c(v)$ for the generator image of a message
$v\in\mathbb F_2^d$ and put
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\operatorname{wt}(c(v))}.
\]
Here $\odot$ is coordinatewise multiplication and $\operatorname{wt}$
is the number of one bits. For a palette component let $h=b-2s$ as in spectral-palette.md.
Choose the least positive integer $c$ with
\[
 (H+b)4^c3^h\ge b8^h.
\]
The choice balances the effect of the restricted columns
on the raw witness volume against the metadata reads
per spectral block. Since $H+b\ge b$ and $12^h\ge8^h$,
it gives $c\le h$. Require $c\le d$. In the
initial column experiment choose the low $h$ columns
independently and uniformly in the span of the first $c$
message coordinate vectors. Choose all other columns
independently and uniformly in the whole message space.
For nonzero $v$ whose first $c$ bits are not all zero,
each of the low factors of $2^{p-\operatorname{wt}(c(v))}$
has mean $3/2$. For the other messages these factors
are exactly two. The fraction of those messages is
$(2^{d-c}-1)/(2^d-1)\le2^{-c}$. Thus
\[
 \mathbb E A\le (2^d-1)(3/2)^p\kappa_h,qquad
 \kappa_h=1+2^{-c}(4/3)^h.
\]
Let $\eta=(H+b)/b$ and $\varepsilon_h=\sqrt{\eta(2/3)^h}$.
The palette estimate gives $\log_2\eta=o(b)$ and $h=b-o(b)$.
Thus at large lengths $c$ is determined by rounding up
$\log_2((8/3)^h/\eta)/2$, which tends to infinity, and
\[
 2^{-c}(4/3)^h\le\varepsilon_h,\qquad
 \eta 2^{c-h}<2\varepsilon_h,\qquad
 \varepsilon_h=2^{-(\theta-1/2)b+o(b)}.
\]
The first two inequalities follow by placing $2^c$
within a factor of two above $\sqrt{(8/3)^h/\eta}$.
In particular $\kappa_h=1+o(1)$ uniformly.
The region-reply alternative uses two nested restrictions as
specified in regional-replies.md, with the same conditional
expectation minimization. The finite option uses the analogous column restriction
at $h=B$, $c=\lfloor B/2\rfloor$ and the bound in
finite-layout.md. The searched layouts use their stated trial
parameters in the same column experiment. An unrestricted component chooses every
column from the whole message space, so $\kappa_h=1$.

Fix the columns in ordinal order. Try each allowed column
and choose the numerically least minimizer of the exact
conditional expected $A$. For each nonzero message the
remaining factors are two for a forced zero bit and
$3/2$ for a fair bit, with the already fixed factors known
exactly. Padded dyadic arithmetic on $O(\ell)$ bits suffices.
All trial objectives can be evaluated by one integer
Walsh transform per column. At a fixed column, remove the
common denominators and the common factor for later
unrestricted columns. Let $g(v)$ include the product of
already fixed factors and the expected factors for later
restricted columns under this scaling, with $g(0)=0$.
The remaining factor for a trial column $j$ is two if
$v\mathbin{\cdot}j=0$ and one otherwise. Its objective is
\[
  \frac{3}{2}\sum_v g(v)
    +\frac{1}{2}\sum_v(-1)^{v\cdot j}g(v).
\]
Thus a minimum over allowed columns is a minimum of
the corresponding integer Walsh coefficients, with the
same numerical tie break. Bit widths are $O(\ell)$
since there are $p$ factors of bounded size and $2^d$
terms. Direct integer butterflies and the allowed-index
scan take $2^d\operatorname{poly}(\ell)$ bit operations
including all addressed transfers across all $p$ columns.
The arrays are temporary. The resulting $A$ is at most the corresponding
initial expectation. Accept the palette code only if $A<M$.
A kernel message would contribute $M$, so this test proves
full rank. The original dimension rule gives $d=\xi p+O(1)$ and
$1/\sqrt2\le z=2^{d-\xi p}<\sqrt2$. The unrestricted
choice has $d\ge1$ and $A<M$ for all $p\ge5$, using
$M^\xi\ge(2/\sqrt3)^5>\sqrt2$. For palette dimensions
$p\ge\lceil\ell/2\rceil$ the condition $c\le d$ and the
restricted rank guard hold eventually, since $c=O(r)=o(\ell)$
and $\kappa_h=1+o(1)$ uniformly.

## Query, answers and reconstruction

The fixed-size coded options follow four-record.md and
sixty-four-record.md. In the 1024-record option use the
ten-bit rule and charged suffix replies in
tensor-majority.md. The two further tensor options use the
mask widths and suffix rules in multi-factor-tensor.md.
The sixteen-record option follows asymmetric-sixteen.md. The last
two tensor choices follow tensor-cancellation.md. A raw-only
query uses empty masks and its literal reply. The following
rules apply to the other coded plans.

Let $w$ be the largest ordinary mask width, or zero.
For an ordinary target, divide its bit position relative
to the component base by $b$. Save the remainder as
the within-record bit position, counting from the least
significant bit. Let $a$ be the resulting local record
ordinal, zero-extended to $w$ bits; for a raw prefix
or suffix target put $a=0$. Sample one uniformly random
$w$-bit word $u$ and send $u$ to role zero and
$u+a$ to role one, with binary vector addition.
Each primary component uses the low $p$ bits of each
share. In the target component write $x,y$ for the
two local shares, so the desired ordinal is $i=x+y$.

Role zero returns original digits at the offsets $x+E$.
In the main plans use the packed class-header distinct-prefix
format of raw-relation-counts.md when its public guard holds, and the
witness order of client-work.md otherwise. The finite
partition plans use increasing distinct offset order. Send any literal prefix and then the
suffix after the ordinary components.
Role one makes $L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$.
A deficient rank produces an empty component reply.
At full rank write $V=L_y^\perp$. In a canonical
component role one returns the $b+1$-bit fields at
$V$ in the Gray order of a deterministically chosen
basis obtained by elimination.

For a palette component let $U$ be the subspace of
frequency indices supported on the low $h$ bits.
Each occupied block is the intersection of $V$ with
a coset of $U$. The low $h$ generator columns have rank at
most $c$, also after multiplying by the corresponding
bits of $y$. Therefore
\[
 g=\dim(V\cap U)\ge h-c.
\]
Compute an ordered basis of $V\cap U$, a basis of the
projection of $V$ onto the high bits, and basis lifts in
$V$ by deterministic binary elimination using increasing
pivot indices. Gray-enumerate the projected basis for
the order of occupied blocks. For each such block read
its $H$-bit chunk index and the $b$-bit dictionary entry
it selects at that block position. Send the entry's label,
then the $2^g$ selected $b$-bit fields, in the Gray order
of the kernel basis added to the block's lift. Each
selected coefficient occurs once. The client uses the
label to recover the ordinary $b+1$-bit residue for each
coefficient. It can regenerate all these orders, field counts
and reply boundaries from the shares and public data.
The finite coded option uses this block order and reads
its label directly, as specified in finite-layout.md. Grouped-finite-labels.md
gives an additional finite packed label format and a packet
rank restriction, both with exact addresses.
An alternative palette reply is organized by region and
chunk as in regional-replies.md, with each canonical
coefficient recovered from the received table and index.

If the rank drops in the target component, some
nonzero $v$ satisfies $y\odot c(v)=0$ and hence
$y\in E$, so the target digit is already returned
by role zero. In the full-rank case, write $f$ for
the ring digit array and $\widehat f$ for its
unnormalized Walsh transform. The center-inclusive
flat sum is
\[
  \sum_{h\in L_y}f(i+h)
    =2^{d-p}\sum_{s\in L_y^\perp}
                   (-1)^{\langle i,s\rangle}\widehat f(s).
\]
Indeed for a displacement $u$ the sum of the signs
$(-1)^{\langle u,s\rangle}$ over $s\in L_y^\perp$
is $2^{p-d}$ for $u\in L_y$ and zero otherwise.
The odd modulus permits division by $2^{p-d}$.
For a nonzero $v$, the other digit at
$i+y\odot c(v)=x+y\odot(1+c(v))$ was returned by
role zero because the offset is in $E$. Full rank
makes these $2^d-1$ offsets distinct. Subtract all
these digits from the flat sum in the odd ring.
The target digit is the ordinary integer residue in $[0,2^b-1]$.
After either ordinary recovery branch, extract the bit
at the saved within-record position of that digit.

For the palette, finite partition and raw-only plans,
the two local queries are sent before either reply.
Each local share is uniform over the
same $w$-bit space for every target, or is the fixed
empty word in the raw-only branch. The whole local view
is a deterministic function of that share and the fixed
setup state. In particular, the dictionary entry address
may depend on the stored chunk index without affecting
privacy. This accounts for the state, all data-memory
accesses and the returned values. The client keeps no
information across queries, and its mask is the only
protocol randomness. A prefix, suffix or raw-only target uses
the directly returned literal bit.

## State allowance of the main palette

Set $\omega_1(n)=n/(b_1 2^{b_1})$.
At large $n$ the palette and code guards pass
uniformly on all ordinary components with
$p\ge\lceil\ell/2\rceil$, by the width estimates and
the guards' proofs. The first component has
$p=\ell-O(\log\ell)$, so it uses the palette layout.
Thus the canonical primary record count $a_c$ is
$O(\sqrt n)$ by the strict decrease of their powers.
Since $b_1=O(\log\ell)$, this is $o(\omega_1(n))$.

The metadata estimates in spectral-palette.md,
compact-chunks.md and fixed-candidate-ratio.md give at
most $(65536/(65535\ln2)+1/4096+o(1))2^{-b}$ bits per
frequency record for any palette geometry, uniformly. Charge the first component at
its actual width $b_1$. It contributes
$M_1 2^{-b_1}\le\omega_1(n)$ to the weighted volume.
The remaining original length is below $M_1$, and
every subsequent component has width $b\ge R=2b_0$.
Their combined contribution is below
\[
 M_1/(R2^R)
  =\frac{2^{b_1-R}}R\, M_1 2^{-b_1}
  \le \frac{2}R\omega_1(n).
\]
The sum is therefore at most
$(1+2/R)\omega_1(n)$, including both width phases.
Consequently
$m\le(65536/(65535\ln2)+1/4096+o(1))\omega_1(n)$.
The exact rational comparison in fixed-candidate-ratio.md
bounds its leading coefficient below $1443/1000$.
Hence for all sufficiently
large $n$ we have
\[
 a_c+m \ < \ (1443/1000)\,\omega_1(n).
\]
The final arm of $\tau(n)$ is then the smallest, since
its exponential denominator has exponent
$b_1\in\{2r+2,2r+3\}$, whereas the other exponential
denominators have exponents at most $r+o(r)$ and
polynomial factors in $r$. Therefore the exact state
test passes eventually. The aggregate excess is the
same as role one's excess because role zero stores $n$
bits. The final arm is under half the aggregate
first-width allowance of the two-sided label layout.

## Total probes and communication

For every length, minimum certificate selection gives
$\max(T,C)\le n$ and the other uniform bound
$(23/4)n^\theta\ell^\xi$ by finite-layout.md. We now bound
the certificate of the main option at large lengths.

The default palette trial's raw answer uses at most
$\kappa_h z bM^\theta$ probes and reply bits by the
repeated-volume bound. At full rank there are exactly
$M^\theta/z=2^{p-d}$ spectral terms. One block with
$2^g$ terms costs $H+b+b2^g$ probes and sends $b+b2^g$
bits. If an index is read again for another block, count
it again. Consequently both charges for the component
are bounded by
\[
 bM^\theta\left(\kappa_h z
 +\frac{1+(H+b)/(b2^{h-c})}{z}\right).
\]
The two local extra terms are $O(\varepsilon_h)$ by the
choice of $c$, hence they vanish uniformly. The selected
palette certificate is no larger than this default trial.
Regional-replies.md proves the stronger component bound
$bM^\theta(z+z^{-1}+3\sqrt2(e_g+e_m))$ eventually,
where $e_g+e_m=O(\varepsilon_h(2/3)^{3s/2})$.
The mixed plan improves this local bound as specified in
compact-chunks.md and fixed-candidate-ratio.md, replacing
$e_g+e_m$ by $e_{g,\circ}+e_{m,\circ}$ eventually.
By convexity
$z+1/z\le3/\sqrt2$ on $[1/\sqrt2,\sqrt2]$.
A canonical component has the same leading bound with
$b+1$ in place of $b$ and no metadata overhead. Thus
the first component, whose true length is at most $n$,
costs at most $(3/\sqrt2+o(1))n^\theta b_1^\xi$.
The remaining primary length is below $M_1\le n/R$.
Each subsequent step leaves less than $1/R$ of its
remaining length. Since all widths are $O(b_0)$, their
combined bound is
\[
 O\!\left(b_0^\xi(n/R)^\theta/(1-R^{-\theta})\right)
 =o(n^\theta b_1^\xi).
\]
The raw suffix has $O(b_0)$ bits and the pair of queries
has at most $2\ell$ bits. Both are lower order.
The resulting leading constant with $b_1^\xi$ is
$3/\sqrt2$. Relative to $b_0^\xi$ it is at most
$(3/\sqrt2)2^\xi=\sqrt6$ since $b_1=2b_0+O(1)$.
Relative to $r_0^\xi$ it is at most $2\sqrt2$ since
$b_0<2(r_0+1)$. The strict bounds stated above follow
from $49^2>6\cdot20^2$ and $283^2>8\cdot100^2$.
The same estimates bound its public certificate $W$
because each raw term is at most the earlier repeated
volume bill and each spectral term has the stated
upper count.

Since $b_0=o(\ell)$, the main palette certificate is
$o(n^\theta\ell^\xi)$, whereas the finite option's
certificate is $\Omega(n^\theta\ell^\xi)$ by
finite-layout.md. The raw-only and fixed-size coded certificates
are linear and eventually larger. Therefore the main option is selected
for all sufficiently large lengths.

## Charged online and setup computation

Regenerate public choices, all options' tried code
columns and the chosen ordered bases as stated above. All field widths, strides and
local bank sizes are polynomial in $\ell$. A complete
global address takes $O(\ell)$ bit operations using
addresses.md. A dictionary rank is found using the
public region, chunk and block positions and the
locally read row index. The stride $KGb$ and the
within-region index $(jG+t)b$, for row $j$ and block
position $t$, use the same charged multiplication.
In a region reply, read and process dictionary pages
and chunk indices at the cost proved in regional-replies.md.
Local row and label work, including metadata transfers,
is $O(\ell)$ per occupied block because $H+b\le\ell$
under the public palette guard. The client decodes a
coefficient with one short comparison and one increment.

Enumerate repeated raw witnesses by Gray walks and
deduplicate the reads by a constant number of radix passes
of width $\lfloor p/4\rfloor$. In the repeated
witness-order format a second constant-pass sort
restores witness order as in client-work.md. In
the distinct-prefix format the first sorted order
also gives its final field order and bin counts.
The raw server sorting, scan and wire work is
$O((A+2^{p/4}+2^{\lceil33p/64\rceil})\ell)$
per component, including addresses and buckets.
The public raw-bin rank planning and
budgeted enumerations are charged in
prefix-rank-counts.md, budgeted-prefix.md, raw-span-classes.md,
raw-quotient-types.md and raw-relation-counts.md.
Their maximum exponent per tested component
is $25/32<\theta$, with polynomial overhead
in $\ell$.
Each public code generation uses
$2^d\operatorname{poly}(\ell)$ work.
The optional finite raw-union trials cost at most
$2^{3d}\operatorname{poly}(\ell)$ per tested component,
as proved in finite-layout.md. The additional
column repairs in column-repair.md and
pair-column-repair.md and the grouped finite label trials
in grouped-finite-labels.md have the same polynomial exponent. Binary elimination
computes the small bases and Gray basis extensions.
Each option has $O(\ell)$ ordinary cubes with strictly
decreasing powers. Since $3\xi<\theta$ and $33/64<\theta$,
code and radix-bucket overheads are lower order.
The sum of addressed server raw and spectral walks
is $O(\ell\sum M^\theta)=O(n^\theta\ell/b_0^\theta)$.
Client-work.md and raw-histogram.md give the smaller
client bound via exact positions and charged serial
reply processing.

Setup.md, spectral-palette.md and transform.md account
for all preprocessing work. The Walsh construction
takes $O(n\ell/\log_2\ell)$ bit operations, and the
palette work is lower order. In the main palette the
persistent metadata is in the one spectral state.

## Relation to earlier work

The finite tensor option combines a sixty-four-record
factor and two four-record factors. A three-factor
identity selects the terms supported on at least two
local answer sets in each role's tensor basis.
The resulting finite branch uses 112 coefficient ranks
per role and can reuse its query words for a smaller
coded suffix. The five- and four-factor options allocate the
elementary tensors using the thresholds in multi-factor-tensor.md,
with selectors of 106 and 352 positions per role.

The finite-difference construction answers from Hamming
balls of nearby polynomial evaluations. Here the two
answers come from a union of raw linear-code erasures
and the annihilator spectrum of a masked flat.
[Finite-difference PIR](https://eprint.iacr.org/2025/2008)

The modular-forms construction uses cone-delta identities
for asymmetric server encodings. Here a binary generator
determines the punctures and an ordinary Walsh identity
over an odd residue ring evaluates the flat. The proper-
subspace recurrence certifies the exact union size for
individual finite layouts.
[Doubly-Efficient Private Information Retrieval from Modular Forms](https://arxiv.org/abs/2611.11859)
