# Punctured-flat PIR with a first-width-aligned chunk palette

Put $\theta=(\log_2 3)/2$, $\xi=1-\theta$ and
$\ell=\lceil\log_2(n+1)\rceil$. Let
$r_0=\max(3,j)$, where $j$ counts the iterations of
$u\mapsto\lceil\log_2 u\rceil$ from $u=\ell$ to at most
two. From this base width define $M_0$ as the largest
power of two with $(r_0+1)M_0\le n$. If there is none
set $b_0=r_0+1$ and use the raw-only branch. Otherwise
put $b_0=\lfloor n/M_0\rfloor$. Use $r=b_0-1$, $R=b_0$,
$D=2^r$, $c=\lceil r/2\rceil$, and $G=2^k$ the least
power of two at least $8r\lceil\log_2(r+1)\rceil$.
This is one uniform stateless one-round two-server
PIR with exact recovery and perfect complete-view privacy.
At every $n\ge2$ maximum persistent state is at most $2n$
and aggregate at most $3n$. Eventually these improve to
$n+11n/(5r2^r)$ and $2n+11n/(5r2^r)$ respectively. For all sufficiently large $n$, both direct
worst-case probe bounds hold:
\[
    T(n)<(11/5)n^\theta b_0^\xi,
    \qquad T(n)<(49/20)n^\theta r_0^\xi.
\]
Communication is at most $T(n)+2w$ with $w$ the public
one-mask width. Deterministic preprocessing is
$O(n\log_2 n/\log_2\log_2 n)$ and both online actors
take $O(n^\theta\ell/b_0^\theta)$ charged bit operations.
The six supported structured envelopes are in bounds-proof.md.

## Public partition and code

Compute the iterated logarithm using bit lengths.
The count is unbounded and $2^{r_0}=O(\log\ell)$:
after two iterations the value is
$\lceil\log_2\lceil\log_2\ell\rceil\rceil$ at large
$\ell$, and each additional step reduces it by at
least one. We have $r_0+1\le b_0<2(r_0+1)$
when $M_0$ exists. Thus $r=O(\log\log\ell)$,
$r\to\infty$, and $2^r=O((\log\ell)^2)$.
If $4R>\ell$ or $M_0$ does not exist, use the raw-only
branch with all data stored and returned at the raw role
and empty queries. This affects only finitely many lengths.
Otherwise, with $N$ bits remaining, stop if $N<R$.
Choose the largest power of two $M=2^p$ with $RM\le N$.
If $M<32$, also stop. In either type of stop, treat
the entire remaining suffix as raw-only, of length
less than $32R$. If continuing, set $b=\lfloor N/M\rfloor$.
Take the next $bM$ bits as one full ordinary component
and repeat with the remaining suffix. Each such width
satisfies $R\le b<2R$ and the remainder $N-bM$ is
less than $M\le N/R$. The ordinary component powers
strictly decrease, because the next remainder cannot
fit $M$ records of width $R$. Each ordinary component has
true size $s=bM$, physical record indices in $\mathbb F_2^p$
and natural logical record order. Interpret each record
as a digit of the odd modulus $Q=2^b+1$.

The first ordinary component has exactly $M_0$ records
of width $b_0$. Indeed $b_0M_0\le n$ and
$2b_0M_0\ge2(r_0+1)M_0>n$. Thus the largest
power of two for the new minimum width $b_0$ at the
first step is still $M_0$, and its floor-computed width
is unchanged. All remaining ordinary widths are at least
$b_0$. This makes every metadata block exponent at least
the former base exponent $r_0$ without increasing the
first component's record width.

For each component with $p\ge\lceil\ell/2\rceil$
and $p\ge r$ try the block layout if the public layout
guards in palette.md pass. Set
\[
 \kappa_r=1+2^{-c}(4/3)^r,qquad
 W=b+(2G+r+2)/2^{r-c}.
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
code. Also $\kappa_r=1+o(1)$ since
$(4/3)^2<2$ and $c\ge r/2$. We have $W/b=1+o(1)$ since $G=O(r\log r)$
and $r\longrightarrow\infty$. Also
$d=\xi p+O(1)$ and $A=O(M^\theta)$.
Thus the guards eventually pass uniformly for
$p\ge\lceil\ell/2\rceil$, since $r=O(\log\log\ell)$.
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

The raw role holds exactly the $n$ original bits.
The Walsh role computes each ordinary component's
canonical mod-$(2^b+1)$ spectrum. A block component
groups the spectrum into consecutive blocks of $D$
coefficients. Within a chunk of $G$ blocks the label
for each block is given by its local palette and rank
flag arrays, as detailed in palette.md. Every chosen
label $j$ is absent from its block. Store each residue
$z$ in its fixed $b$-bit slot as
$z'=z-\mathbf 1_{z>j}$, with inverse
$z=z'+\mathbf 1_{z'\ge j}$.
A canonical component uses fixed-width uncompressed
residues. Setup.md and palette.md charge all transforms
and materialization. Only the coded slots and the
fixed-stride metadata remain in a block component.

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

For each occupied block look up its missing label
using palette.md and send it in $r+2$ bits. Then send
the $2^g$ requested $b$-bit slots in their low Gray
order. The number of blocks, their order and the field
lengths depend only on $y$. The client needs only
the label and slots for each block, and uses their
inverse map to recover the corresponding residues.
The lookup takes at most $2G+r+2$ probes, so the
spectral cost at a full-rank mask is at most
$W2^{p-d}$. In the canonical
fallback the spectral reply uses its ordinary
annihilator Gray enumeration and fixed-width slots.
Rank-deficient queries read no Walsh bits.

## Single pair of masks and exact recovery

Let $w$ be the largest ordinary address width, or
zero if there is no ordinary component. For an ordinary
target, write its component-local record ordinal in the
low $p$ bits of a $w$-bit shift $a_0$, with other bits zero.
For a raw-only target put $a_0=0$. Pick a uniform $w$-bit
word $m_0$ and send $m_0$ and $m_0+a_0$ to the two roles.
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

The raw role uses $n$ bits. A block component with
$B=M/D$ blocks has $\lceil B/G\rceil$ metadata records
of at most $(5/2)G$ bits each. The public guard limits
those metadata records altogether to $bM$ bits.
Each canonical component has $(b+1)M\le2bM$ bits.
This proves both constant caps.

Eventually the canonical components have only
$O(\sqrt n)$ physical records in total. The metadata overhead beyond the coded payload is at most
$(17/8+o(1))\sum B+O(\ell G)$. Indeed the exact stride
satisfies $H/G<2+k(r+2)/G\le17/8+o(1)$, as
shown in palette.md. Here $\sum B\le n/(RD)$
and the additive term includes all partial chunks.
Since $D=O((\log\ell)^2)$ and $G=O(r\log r)$,
that term and the canonical extra bits are $o(n/(rD))$.
The total Walsh overhead is therefore at most
$(11/5)n/(r2^r)$ eventually, since $17/8<11/5$.

In a selected block component put $x=2^{d-\xi p}$.
The probe cost is at most
$M^\theta(b\kappa_r x+W/x)$.
On its balancing bracket, from
$\sqrt{W/(2b\kappa_r)}$ to twice that value,
endpoint convexity bounds this by
$(3/\sqrt2)\sqrt{b\kappa_r W}\,M^\theta$.
The per-component factor on $s^\theta b^\xi$
is $3/\sqrt2+o(1)$ uniformly at large sizes.
Apply this coefficient first to the initial ordinary
component of width $b_0$. At sufficiently large $n$
it selects blocks, since $p_0=\log_2 M_0=\ell-O(\log\ell)$.
Its cost is at most $(3/\sqrt2+o(1))n^\theta b_0^\xi$.
The first remainder $N_1$ is less than $M_0\le n/b_0$.
Later ordinary true sizes satisfy
$\sum_{i\ge1}s_i^\theta\le N_1^\theta/(1-b_0^{-\theta})$,
and all later widths are below $2b_0$. The selected
block costs in this tail are therefore
$o(n^\theta b_0^\xi)$. At large $n$ the canonical
components have distinct physical powers below
$2^{\lceil\ell/2\rceil}$, costing
$O(b_0 n^{\theta/2})$ probes in total. The raw suffix
costs $O(b_0)$ probes. These also are lower order.

Hence the limiting upper coefficient on
$n^\theta b_0^\xi$ is $3/\sqrt2<11/5$ since
$225<242$ after squaring and clearing denominators.
Since $b_0<2(r_0+1)$ and $r_0\to\infty$, the limiting
upper coefficient on $n^\theta r_0^\xi$ is at most
$\sqrt6<49/20$, by $2400<2401$. Both strict eventual
bounds follow.
The number of reply bits is at most the number of probes,
and the fixed masks add exactly $2w$ bits with
$w\le\lfloor\log_2 n\rfloor$.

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
bit operations per requested coefficient.
The label lookup charges $O(k\ell+G\log G)$ work per
block, which is $O(\ell)$ amortized per coefficient
because each occupied block has at least $2^{r-c}$ slots.
Raw and spectral slot strides and metadata strides use
addresses.md.
A residue field or header has $O(b+r)$ bits, so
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
both claimed online bounds. Setup.md and palette.md charge all transforms and
the subsequent palette coding.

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
The low-prefix moment penalty tends to zero. Small
separately packed palettes allow most of a block
header to be represented by short rank flags.

Using a floor-computed width in each component makes
the leftover true length shrink by a factor at least $r$
while keeping every ordinary cube full. The common mask
still projects to legal record ordinals in every cube.

The final state is recoded into two sequential streams,
so the cost of a global bit address is shared across a
page of output even when an individual record is only
iterated-logarithmic in length. This preserves the faster
setup bound at the smaller probe factor.

Aligning the common minimum width to the first component
keeps its record count and width. The original true
remainder is small enough that the later width changes
affect only a lower-order probe term. When the original
first width is larger than $r_0+1$, the main label-block
size grows while persistent overhead contracts.
