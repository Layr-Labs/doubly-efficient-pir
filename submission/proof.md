# Punctured-flat PIR with fixed near-unit state and low-rank frequency blocks

Put $\theta=(\log_2 3)/2$, $\xi=1-\theta$ and
$\ell=\lceil\log_2(n+1)\rceil$. Let
$r=12$, $h=13$, $D=2^{12}$ and $c=9$.
This is one uniform stateless one-round two-server
PIR with exact recovery and perfect complete-view privacy.
At every $n\ge2$ maximum persistent state is at most
$(2049/2048)n$ and aggregate at most $(4097/2048)n$.
For all sufficiently large $n$, total worst-case probes satisfy
\[
                         T(n)<(457/100)n^\theta .
\]
Communication is exactly $T(n)+2w$ with $w$ the public
one-mask width. Deterministic preprocessing is
$O(n\log_2 n/\log_2\log_2 n)$ and both online actors
take $O(n^\theta\ell)$ charged bit operations.
The six supported structured envelopes are in bounds-proof.md.

## Public partition and code

If $4r>\ell$, treat the entire database as raw-only.
This affects only finitely many lengths.
Otherwise, with $N$ bits remaining, stop if $N<r$.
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

For each component with $p\ge\lceil\ell/2\rceil$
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
message would contribute $M$. Otherwise use the
canonical fallback described below.

The low-column restriction holds for every chosen
code. The parameters $\kappa_r$, $b$ and $W$ are
bounded by fixed constants. The chosen dimension is
$d=\xi p+O(1)$, and $A=O(M^\theta)$. Thus the
guards eventually pass uniformly for
$p\ge\lceil\ell/2\rceil$.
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
are independent of the database. Sum the precise
planned Walsh bit count, including all missing-label
headers and canonical fields. If it exceeds
$(2049/2048)n$, use the all-raw branch instead.
In that branch the first role stores and returns
the entire raw database, the other role stores
and returns nothing, and both query words are empty.
This layout check is public and happens before any
database processing. The finite cap proof below
shows it eventually passes.

## Stored blocks and their exact parsing

The raw role holds exactly the $n$ original bits.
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
Rank-deficient queries read no Walsh bits.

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
Send the raw-only segments in public order as well.
If $L_y=y\odot C$ has rank below $d$, the Walsh
component reply is empty. Otherwise use the stated block-wise or canonical
reply and its frequency order. Each local reply is
concatenated by component. The raw field counts,
Walsh ranks and coded coefficient counts depend only
on public geometry and the masks. The client knows
both masks and thus parses all reply lengths exactly.

A raw-only target is returned directly. In an ordinary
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

The raw state has $n$ bits. The public total-size
check gives both caps at every length. Eventually
the canonical components have only $O(\sqrt n)$
physical records in total and cost one extra bit per
record. The block headers cost at most $(h/r)n/D$.
Since $13/(12\cdot4096)<1/2048$, the combined overhead
above $n$ fits in $n/2048$ for all sufficiently large
lengths. Thus this public cap check does not affect
the eventual probe bound.

In a selected block component put $x=2^{d-\xi p}$.
The probe cost is at most
$M^\theta(b\kappa_r x+W/x)$.
On its balancing bracket, from
$\sqrt{W/(2b\kappa_r)}$ to twice that value,
endpoint convexity bounds this by
$(3/\sqrt2)\sqrt{b\kappa_r W}\,M^\theta$.
For width $b$ write
\[
 A_b=\frac3{\sqrt2}\sqrt{\kappa_r(1+13/(8b))}.
\]
Thus the block component costs at most
$A_b b^\xi s^\theta$, where $s=bM$ is its true size.
At one step of the floor partition, let $z$ be the
true remainder divided by the true length $N$
at the start of that step. Then $0\le z<1/(b+1)$
and $s=(1-z)N$. The function
$(1-z^\theta)/(1-z)^\theta$ decreases for
$0<z<1$, since its derivative has the sign
of $1-z^{\theta-1}$. Hence
\[
 \frac{A_b b^\xi s^\theta}{N^\theta-(N-s)^\theta}
 \le \frac{A_b b}{(b+1)^\theta-1}.
\]
Apply this inequality for each selected component.
The sum of the differences of consecutive true
remainders to the power $\theta$ is at most
$n^\theta$. All unselected terms in such a
sum of differences are nonnegative.

For clarity, the following purely integer certificate
bounds the last ratio strictly below $457/100$ for
every width $b=12,\ldots,23$. First,
$3^{2500}>2^{3962}$ gives $\theta>1981/2500$.
Use the integers $L_b$ in increasing width order
\[
 (763288,809453,854938,899797,944077,987820,
 1031060,1073831,1116160,1158072,1199590,1240736).
\]
Each obeys
$L_b^{2500}<10^{12500}(b+1)^{1981}$,
so $L_b/100000<(b+1)^\theta$. The inequalities
\[
 (9/2)\kappa_r(1+13/(8b))b^2
 <
 (457/100)^2(L_b/100000-1)^2
\]
are exact comparisons after clearing denominators,
with $\kappa_r=1+2^{-9}(4/3)^{12}$. They can all
be verified by integer multiplication, including
repeated squaring for the power checks.
There are only twelve possible widths, so the
strict slack obtained by taking their maximum
is a fixed positive constant. Canonical components
cost $O(M^\theta)$ each and have distinct physical
powers below $2^{\lceil\ell/2\rceil}$ for all
large $n$. They contribute $O(n^{\theta/2})$ probes.
The suffix costs a constant number of raw probes.
These lower-order costs fit into the fixed slack.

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
are subleading since $2\xi<\theta$. Raw-only fields
at large $n$ consist of a single $O(r)$-bit suffix. This proves
both claimed online bounds. Setup.md charges all
transforms and the subsequent deleted-label storage.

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
The low-prefix moment and label amortization use fixed
constants in the certified probe coefficient.

Using a floor-computed width in each component makes
the leftover true length shrink by a factor at least $r$
while keeping every ordinary cube full. The common mask
still projects to legal record ordinals in every cube.

The final state is recoded into two sequential streams,
so the cost of a global bit address is shared across a
page of output even when an individual record is only
a fixed finite width. This preserves the faster
setup bound at the smaller probe factor.
