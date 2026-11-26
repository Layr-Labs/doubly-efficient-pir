# Punctured-flat PIR with near-maximal state savings and a short excess probe factor

Put $\theta=(\log_2 3)/2$, $\xi=1-\theta$ and
$\ell=\lceil\log_2(n+1)\rceil$. Let
$r=\max(3,\lceil\xi\ell\rceil)$, $h=r+1$, $D=2^r$
and $c=\lceil r/2\rceil$.
This is one uniform stateless one-round two-server
PIR with exact recovery and perfect complete-view privacy.
At every $n\ge2$ each persistent state is at most $n$
bits and aggregate state is at most $2n$. Put
$V(n)=n^\theta\ell^\xi$. Let $J$ be the number of
ceiling-logarithm iterations from $\ell$ until the
integer is at most two, with a minimum of one.
The total worst-case probes are $\Theta(JV(n))$
eventually. For all sufficiently large $n$, maximum
persistent state and aggregate persistent state,
respectively, are at most
\[
 n-\frac{T(n)}2+\frac{49}{40}\xi^\xi V(n),
 \qquad
 2n-T(n)+\frac{49}{20}\xi^\xi V(n).
\]
Since $J$ tends to infinity, these subtract
$(1/2-o(1))T(n)$ and $(1-o(1))T(n)$ from the
two linear state baselines, respectively.
Communication is exactly $T(n)+2w$ with public
mask width $w$. Deterministic preprocessing is
$O(n\log_2 n/\log_2\log_2 n)$ and both online actors
take $O(T(n))$ charged bit operations.
The six supported structured envelopes are in bounds-proof.md.
Storage-deficit.md derives the fixed-length deterministic
state lower comparison for this model.

## Public partition and code

Use the integer comparison $4^r3^\ell\ge4^\ell$ to
find the minimum allowed width $r\ge3$. Let
$k=\lfloor\log_2 n\rfloor$, $b_0$ be the least power of
two at least $k$, and $j_0=k-\log_2 b_0\ge0$. Set
\[
 \begin{aligned}
 A_0&=\left\lceil 8n/2^r\right\rceil
              +8\,2^{\lceil3\ell/4\rceil},\\
 A_1&=Jb_0\lfloor\sqrt{3^{j_0}}\rfloor,\qquad
 a=\min(n,\max(A_0,A_1)).
 \end{aligned}
\]
If $4r>\ell$ or $a=n$, use a raw-only branch in which
the first role stores and returns the database and the
second stores nothing. Both queries are empty. Otherwise set aside an $a$-bit
prefix. Its division between the roles is determined
by the exact planned headers, as specified below.
Both send their own contiguous raw prefix field on
every query. Compute $J$ by integer bit lengths.
It grows without bound, and $J=O(\log\log\ell)$
because two ceiling logarithms reach that order and
each remaining iteration decreases by at least one.
Partition the remaining $n-a$ true bits as follows.
With $N$ bits remaining, stop if $N<r$.
Choose the largest power of two $M=2^p$ with $rM\le N$.
If $M<32$, also stop. In either type of stop, treat
the entire remaining suffix as raw-only, of length
less than $32r$. If continuing, set $b=\lfloor N/M\rfloor$.
Take the next $bM$ bits as one full ordinary component
and repeat with the remaining suffix. Each such width
satisfies $r\le b<2r$ and the remainder $N-bM$ is
less than $M\le N/r$. The ordinary component powers
strictly decrease, because the next remainder cannot
fit $M$ records of width $r$. Each ordinary component has
true size $s=bM$, physical record indices in $\mathbb F_2^p$
and natural logical record order. Interpret each record
as a digit of the odd modulus $Q=2^b+1$.

For each component with $p\ge\lceil3\ell/4\rceil$
and $p\ge r$ try the block layout. Set
\[
 \kappa_r=1+2^{-c}(4/3)^r,qquad
 W=b+h/2^{r-c}.
\]
Choose the least nonnegative $d$ with
$4^d3^p\ge (W/(2b\kappa_r))4^p$ and try the code
below only if $d\ge c$ and $d\ge1$. In the independent
column experiment take each of the first $r$ columns
uniform in the span of the first $c$ unit vectors of
message space, and every other column uniform in
$\mathbb F_2^d$. The first $r$ positions are the low
physical coordinates. For any nonzero message $v$,
write $c(v)$ for its codeword, set
$E_v=\{x:x\odot c(v)=0\}$ and let
$E=\bigcup_{v\ne0}E_v$,
$A=\sum_{v\ne0}2^{p-\operatorname{wt}(c(v))}$.
Here $\odot$ is coordinatewise multiplication.

Among the $2^d-1$ nonzero messages, at most a $2^{-c}$
fraction vanish on their first $c$ bits. For each such
message the low $r$ contributed factors are all $2$.
For every other message those factors have independent
mean $3/2$. The suffix factors have independent mean
$3/2$ for every nonzero message. Hence the initial
expectation of $A$ is at most
$\kappa_r(2^d-1)(3/2)^p$.
Choose columns to minimize this expectation, with the
least allowed column on ties. Evaluate each candidate's
partial weights over all nonzero messages. For a given
message the remaining factor is a product of $2$ for
each remaining forced-zero bit and $3/2$ for each fair
bit. The construction costs $2^{2d}\operatorname{poly}(p)$
charged bit operations. If $A<M$, select this layout,
so the chosen code has full rank because a kernel
message would contribute $M$. Otherwise use the all-raw branch. A high component
that fails a preliminary block guard also causes that
branch. Each layout decision is public.

The low-column restriction holds for every chosen
code. Also $\kappa_r=1+o(1)$ since
$(4/3)^2<2$ and $c\ge r/2$. We have $W/b=1+o(1)$,
$d=\xi p+O(1)$, and $A=O(M^\theta)$.
Thus the guards eventually pass uniformly for
$p\ge\lceil3\ell/4\rceil$, since $r=\xi\ell+O(1)$ and $c=\xi\ell/2+O(1)$,
whereas $d\ge 3\xi\ell/4+O(1)$. The length and
prefix guards also eventually pass, since $4\xi<1$
and $a=o(n)$.
An ordinary component not using blocks uses a
canonical $(b+1)$-bit field for every coefficient.
Choose its dimension by replacing $W$ with $b+1$ and
$\kappa_r$ with one, and generate every column from
the full binary message space by the same minimum
expectation algorithm. Then
$A\le(2^d-1)(3/2)^p<2M^\theta<M$ for $p\ge5$.
Indeed the dimension bracket gives $2^{d-\xi p}<2$
and $M^\xi\ge(2/\sqrt3)^5>2$. The fallback also has
full rank. Layout selection and both code trials
are independent of the database.

## Stored blocks and their exact parsing

Outside the all-raw branch, compute the exact extra
Walsh bits $H$ beyond the coded components' true
sizes. This is the sum of block headers and canonical
rounding bits. It is public and defined by the
selected layouts before processing data.
Set $s_1=\lceil(a+H)/2\rceil$. The raw role holds the
first $s_1$ prefix bits and all non-prefix data bits.
The Walsh role holds the remaining prefix bits and
its specified spectra. The bound $H\le a/4$ below
ensures $0\le s_1\le a$.

For each ordinary component the Walsh role computes
the canonical mod-$(2^b+1)$ spectrum. In the block
layout split it into consecutive blocks of exactly
$D=2^r$ coefficients, indexed by the high $p-r$
frequency bits. The alphabet contains at least $D+1$ residues because
$b\ge r$. Choose the least missing label $j$ among
$0,\ldots,D$ in each block.
Store one $h$-bit field for that label and encode
each residue $z\ne j$ in its fixed $b$-bit slot as
$z'=z-\mathbf 1_{z>j}$, with inverse
$z=z'+\mathbf 1_{z'\ge j}$.
A canonical fallback stores just its fixed-width
uncompressed residues. There are no other persistent
tables. Setup.md charges the variable-width transforms
and all block recoding.

For a full-rank mask $y$ put $V=L_y^\perp$.
Let $U$ be the subspace of physical frequencies
supported on the low $r$ coordinates. The rank of
the restriction of the code to those coordinates
is at most $c$ by construction. Multiplying the
columns by the low bits of $y$ cannot increase
that rank. Hence
\[
        g=\dim(V\cap U)
          =r-\operatorname{rank}(L_y\text{ restricted to the low }r
            \text{ coordinates})\ge r-c.
\]
Every occupied block is one affine translate of
$V\cap U$ within its frequency block, with exactly
$2^g$ needed coefficients. More explicitly, project
$V$ onto the high bits, take canonically ordered
basis rows of that image and canonical lifts within
$V$ by elimination, and enumerate the occupied
block indices in reflected Gray order. Inside each
block Gray-enumerate the low kernel $V\cap U$ from
the corresponding lift. This enumerates every
needed frequency exactly once.

For each occupied block read and send the $h$-bit
missing label once, then send the $2^g$ queried
$b$-bit slots in that low Gray order. The number of
blocks and their selection depend only on $y$.
The client knows the two bases and all field counts
and uses the received label to decode each slot.
No other length header or probe is needed. The
spectral cost at a full-rank mask is at most
$(b+h/2^g)2^{p-d}\le W2^{p-d}$. In the canonical
fallback the spectral reply uses its ordinary
annihilator Gray enumeration and fixed-width slots.
A rank-deficient component reads no spectral bits.

## Single pair of masks and exact recovery

Let $w$ be the largest ordinary address width, or
zero if there is no ordinary component. For an ordinary
target, write its component-local record ordinal in the
low $p$ bits of a $w$-bit shift $a_0$, with other bits zero.
For a raw-only target put $a_0=0$. Pick a uniform $w$-bit
word $r_0$ and send $r_0$ and $r_0+a_0$ to the two roles.
Each ordinary component uses the low $p$ bits, called
$r'$ and $y$, respectively. Their sum is the target
record index $a$ in the active component and a legal
dummy full-record index in any other. Every component
has its full record cube. Each complete local query
word is separately uniform independently of the target.
The state and preprocessing are query-independent and
each local view is a deterministic function of its state
and query, proving perfect complete-view privacy.

For each ordinary raw reply send the full records at
$r'+x$ for all distinct $x\in E$ in increasing order.
Both roles send their raw prefix fields, and the raw role
sends the final raw-only suffix, all in public order.
If $L_y=y\odot C$ has rank below $d$, the Walsh
component reply is empty. Otherwise use the stated block-wise or canonical
reply and its frequency order. Each local reply is
concatenated by component. The raw field counts,
Walsh ranks and coded coefficient counts depend only
on public geometry and the masks. The client knows
both masks and thus parses all reply lengths exactly.

A target in a raw prefix or suffix is returned directly. In an ordinary
target component with deficient rank, $y\in E$
and the raw reply at offset $y$ supplies the record
at $r'+y=a$. In the full-rank case each nonzero
$v$ has offset $x=y+y\odot c(v)$ in $E_v$ and
the raw record at $r'+x$ is at $a+y\odot c(v)$.
These records form the puncture of $a+L_y$.
For the function $F$ of original record digits,
decoded spectral residues give the exact identity
\[
       \sum_{u\in L_y^\perp}(-1)^{u\cdot a}\widehat F(u)
       =2^{p-d}\sum_{z\in a+L_y}F(z).
\]
This follows by cancellation in the sum of characters
of the annihilator. The factor $2^{p-d}$ is a unit
modulo $Q$. Subtract the supplied punctures after
normalization, yielding the original canonical digit
and the requested bit. Correctness holds for every
database, target and mask.

## All resources for the same layout

A block component stores exactly $bM+hM/D$ bits
and a canonical one stores $(b+1)M$ bits. The canonical
powers are distinct and below $2^{\lceil3\ell/4\rceil}$,
so the sum of their extra bits is less than that cutoff.
The block header overhead is at most
$(h/r)n/2^r\le2n/2^r$. The two overheads total at
most $A_0/4\le a/4$ outside the all-raw branch.
The raw state has $n-a+s_1$ bits. The Walsh state
has at most $n+H-s_1$ bits, since the final raw-only
suffix is absent there. Their sum is at most $2n-a+H$.
The rounding of $s_1$ bounds their maximum by
$n-(a-H)/2+1/2$. Since $H\le a/4$ and $a\ge8$, both
finite caps follow. In the all-raw branch they
also hold.

In a selected block component put $x=2^{d-\xi p}$.
The probe cost is at most
$M^\theta(b\kappa_r x+W/x)$.
On its balancing bracket, from
$\sqrt{W/(2b\kappa_r)}$ to twice that value,
endpoint convexity bounds this by
$(3/\sqrt2)\sqrt{b\kappa_r W}\,M^\theta$.
The per-component factor on $s^\theta b^\xi$
is $3/\sqrt2+o(1)$ uniformly at large sizes.
The geometric shrinkage of the remaining true length gives
\[
 \sum_i s_i^\theta\le \frac{n^\theta}{1-r^{-\theta}},
 \qquad
 \sum_i s_i^\theta b_i^\xi
 \le \frac{n^\theta(2r)^\xi}{1-r^{-\theta}}.
\]
The canonical components cost $O(bM^\theta)$ each.
Their physical powers are distinct and below
$2^{\lceil3\ell/4\rceil}$, so their total cost is
$O(rn^{3\theta/4})$ and is negligible on the
$n^\theta\ell^\xi$ scale. The raw-only suffix
costs $O(r)$ probes. Since $r/\ell\to\xi$, the
limiting upper coefficient from all non-prefix pieces
on the $n^\theta\ell^\xi$ scale is $\sqrt6\,\xi^\xi$.

The prefix costs exactly $a$ probes at every ordinary
query and adds no variance. Write $T_0(n)$ for the
worst-case probes of all other pieces in this layout,
so $T=a+T_0$. The analysis above gives
\[
 \limsup_{n\to\infty}\frac{T_0(n)}{V(n)}
 \le \sqrt6\,\xi^\xi.
\]
Also $H=O(n^\theta)=o(V(n))$, since it is at most
$A_0/4$ and $3/4<\theta$. The input length guard has
only finitely many exceptions. The term $A_0$ is
$O(n^\theta)$, and $A_1=\Theta(JV(n))$: write
$b_0\sqrt{3^{j_0}}=2^{k\theta}b_0^\xi$, use
$2^k\le n<2^{k+1}$ and $k\le b_0<2k$ for large $n$,
and note that flooring the square root loses a
bounded factor. Thus $a=\Theta(JV(n))=o(n)$ and
$T=\Theta(JV(n))$. This also verifies the eventual
prefix guard discussed above.

Substituting $a=T-T_0$ into both storage estimates
gives additive corrections $(T_0+H+1)/2$ and
$T_0+H$, respectively. The strict comparison
$\sqrt6<49/20$, since $2400<2401$, bounds these
corrections eventually by exactly the two coefficients
claimed at the start. The raw prefix fields are sent
in charged contiguous $O(\ell)$-bit pages, so a field
of length $a'$ costs $O(a'+\ell)$ bit operations to
copy and parse. All core online work is $O(V(n))$
by the addressed estimates below.
Every probed bit is sent once and the fixed masks
add exactly $2w$ bits with $w\le\lfloor\log_2 n\rfloor$.

The partition is regenerated by exact integer arithmetic on
$O(\ell)$-bit lengths with at most $O(\ell)$ iterations.
Public regeneration costs $2^{2d}\operatorname{poly}(\ell)$
per ordinary component. For each nonzero message
enumerate its erasure subcube in Gray order, taking
$O(\ell)$ work per generated offset and its address.
Deduplicate by a constant number of bucket-radix
passes of $\lfloor p/4\rfloor$ bits each, using temporary
arrays of power-of-two padded strides. Initializing
the counters, prefix sums, transfers and their addresses
cost $O((A+2^{\lfloor p/4\rfloor})\ell)$.
Elimination constructs and tests the masked geometry.
The Walsh and client frequency walks use $O(\ell)$
bit operations per occupied block and coefficient,
including charged block header addresses and lookup. Raw and spectral
slot strides and header strides use addresses.md.
A residue field or header has $O(b+h)$ bits, so
its fully addressed transfer is $O(\ell)$ work.
The client builds the public raw order, and locates
each needed puncture by binary search using
$2^d\operatorname{poly}(\ell)$ total work per component.
It performs the sign inner products and ring additions
in $O(\ell)$ work per coefficient, including bit
arithmetic and addresses. Up to $p$ modular halvings
supply the normalization. For an odd canonical
integer add $Q$ before shifting.
All such normalization and mask generation costs
are polynomial in $\ell$ per component.

The total scanning work is $O((n/r)^\theta\ell)$
by the geometric sum of distinct physical powers and $b\ge r$. Public generation and
other terms $O((n/r)^{2\xi}\operatorname{poly}(\ell))$
are subleading since $2\xi<\theta$. The raw prefix fields and suffix are contiguous and cost
$O(a+\ell)$ work to address, copy and parse. Together with the charged prefix, this proves
both claimed online bounds. Setup.md charges all
transforms, the prefix splitting and the deleted-label storage.

## Relation to earlier work

The finite-difference and modular-form methods of
Henzinger and Ragavan use nearby evaluations and
cone-delta functions. This proof uses the earlier
punctured-flat identity, common masks and variable-width
charged storage. The deleted-label parent pays one
missing-label header for every queried coefficient.
The tiled layout avoids some headers using a
deterministic table. Here a low-rank prefix keeps
enough frequencies together in every occupied block,
so one label lookup serves that whole sublist.
The low-prefix moment penalty tends to zero, and the
encoder needs neither a shift table nor a per-mask
mode search.

Using a floor-computed width in each component makes
the leftover true length shrink by a factor at least $r$
while keeping every ordinary cube full. The common mask
still projects to legal record ordinals in every cube.

Splitting a short raw prefix between the roles pays for
the Walsh storage overhead within the exact per-role cap.
The choice $r=\lceil\xi\ell\rceil$ makes the required
header allowance lower order on the probe scale.

Setup splits wide canonical residues into short signed
limb transforms within each coordinate group, then
recombines and reduces those limbs into the original
odd-ring alphabet before recoding. It uses only
transient local banks and tables.


The public prefix uses the same asymptotic leading
state saving per probed bit as the larger-prefix
version, with only the iterated-logarithmic factor
$J$ in the direct probe count. The exact maximum
of the two preprocessed states is balanced using
their planned overhead before any data are read.
