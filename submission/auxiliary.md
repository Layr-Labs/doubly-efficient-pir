# Punctured-flat PIR with sparse-block regional rows

Put $\theta=(\log_2 3)/2$, $\xi=1-\theta$ and
$\ell=\lceil\log_2(n+1)\rceil$. Let
$r_0=3\lceil\log_2\ell\rceil$. From this base width define $M_0$ as the largest
power of two with $(r_0+1)M_0\le n$. If there is none
set $b_0=r_0+1$ and use the raw-only branch. Otherwise
put $b_0=\lfloor n/M_0\rfloor$. Use $r=b_0-1$, $R=b_0$,
the physical block exponent $h$ and the public
powers $D=2^h$, $G=2^k$ and $L=2^\lambda$ from
auxiliary-palette.md. Write $t=h+k$. Choose $c$ as the least
nonnegative integer satisfying $4^c3^t\ge 4^tD$.
This is one uniform stateless one-round two-server
PIR with exact recovery and perfect complete-view privacy.
At every $n\ge2$ maximum persistent state is at most
$n+361n/(500r2^r)$ and aggregate at most $2n+361n/(500r2^r)$.
Here $r\ge r_0$ and $2^r\ge\ell^3$, so the excess in both
caps is at most $361n/(500r_0\ell^3)$. For all sufficiently large $n$, both direct
worst-case probe bounds hold:
\[
    T(n)<(213/100)n^\theta b_0^\xi,
    \qquad T(n)<(49/20)n^\theta r_0^\xi.
\]
Communication is exactly $T(n)+2w$ with $w$ the public
one-mask width. Deterministic preprocessing is
$O(n\log_2 n/\log_2\log_2 n)$ and both online actors
take $O(n^\theta\ell/b_0^\theta)$ charged bit operations.
These are direct estimates for the auxiliary subroutine of proof.md.

## Public partition and code

Compute the ceiling logarithm by bit lengths.
We have $r_0+1\le b_0<2(r_0+1)$ when $M_0$
exists, and $b_0=r_0+1$ in the raw-only case with
no such $M_0$. Thus $r_0\le r\le 2r_0$,
$r\to\infty$, $r=O(\log\ell)$ and $2^r=O(\ell^6)$.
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
$b_0$. This keeps the first component's record width
while allowing the physical block density to be chosen
from the shared minimum width.

For each component with $p\ge\lceil\ell/2\rceil$
and $p\ge t+\lambda$ try the block layout if the
public layout guards in auxiliary-palette.md pass. Let $H$ be
the chunk-index width and $F$ the row width. Set
\[
 \kappa=1+2^{-c}(4/3)^t,qquad
 W=b+(H+F)/2^{t-c}.
\]
Choose the least nonnegative $d$ with
$4^d3^p\ge (W/(2b\kappa))4^p$ and try the code
below only if $d\ge c$, $d\ge1$ and $c\le t$. In the independent
column experiment take each of the first $t$ columns
uniform in the span of the first $c$ unit vectors of
message space, and every other column uniform in
$\mathbb F_2^d$. The first $t$ positions are the low
physical coordinates. For any nonzero message $v$,
write $c(v)$ for its codeword, set
$E_v=\{x:x\odot c(v)=0\}$ and let
$E=\bigcup_{v\ne0}E_v$,
$A=\sum_{v\ne0}2^{p-\operatorname{wt}(c(v))}$.
Here $\odot$ is coordinatewise multiplication.

Among the $2^d-1$ nonzero messages, at most a $2^{-c}$
fraction vanish on their first $c$ bits. For each such
message the low $t$ contributed factors are all $2$.
For every other message those factors have independent
mean $3/2$. The suffix factors have independent mean
$3/2$ for every nonzero message. Hence the initial
expectation of $A$ is at most
$\kappa(2^d-1)(3/2)^p$.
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
code. Write
\[
 \varepsilon_r=\sqrt{(4/3)^t/D}.
\]
The rounding of $c$ gives
$\sqrt{D(4/3)^t}\le2^c<2\sqrt{D(4/3)^t}$.
Therefore $\kappa\le1+\varepsilon_r$. Using
$H+F\le4rG$ and $b\ge r$, we also have
$W/b\le1+8\varepsilon_r$. Since $k=O(\log r)$ and
$h=r-O(\log r)$, $\varepsilon_r=2^{-\Omega(r)}$. Also $c<t$ eventually
and $t,c=O(\log\ell)$, whereas $d=\xi p+O(1)$
and $A=O(M^\theta)$. The guards therefore eventually
pass uniformly if $p\ge\lceil\ell/2\rceil$.

An ordinary component not using blocks uses a
canonical $(b+1)$-bit field for every coefficient.
Choose its dimension by replacing $W$ with $b+1$ and
$\kappa$ with one, and generate every column from
the full binary message space by the same minimum
expectation algorithm. Then
$A\le(2^d-1)(3/2)^p<2M^\theta<M$ for $p\ge5$.
Indeed the dimension bracket gives $2^{d-\xi p}<2$
and $M^\xi\ge(2/\sqrt3)^5>2$. The fallback also has
full rank. Layout selection and both code trials
are independent of the database. Compute the full
planned Walsh bit count from these public choices and
take the all-raw branch whenever it exceeds $n+361n/(500r2^r)$.
This check precedes database processing. Its eventual
passage follows from the overhead estimate below.

## Stored blocks and their exact parsing

The raw role holds exactly the $n$ original bits.
The Walsh role computes each ordinary component's
canonical mod-$(2^b+1)$ spectrum. A block component
groups the spectrum into consecutive blocks of $D$
coefficients. Within a chunk of $G$ blocks the label
for each block comes from a row selected by that chunk's
index within its public region, as detailed in auxiliary-palette.md. Every chosen
label $j$ is absent from its block. Store each residue
$z$ in its fixed $b$-bit slot as
$z'=z-\mathbf 1_{z>j}$, with inverse
$z=z'+\mathbf 1_{z'\ge j}$.
A canonical component uses fixed-width uncompressed
residues. auxiliary-setup.md and auxiliary-palette.md charge all transforms
and materialization. Only the coded slots and the
fixed-stride metadata remain in a block component.

For a full-rank mask $y$ put $V=L_y^\perp$ and let
$U$ be the frequencies supported on the low $t=h+k$
coordinates. These coordinates index slots within
one chunk. The code restricted to them has rank
at most $c$, and masking the columns by $y$ does
not increase that rank. Hence
\[
       g=\dim(V\cap U)\ge t-c.
\]
Every occupied chunk contains exactly $2^g$ requested
coefficients, forming one affine translate of $V\cap U$.
Project $V$ onto the remaining high coordinates. Use
canonical elimination to choose a basis of that image
and lift it within $V$. Gray-enumerate the image to
enumerate the occupied chunks. For each lift enumerate
$V\cap U$ in Gray order to give the requested slots
inside the chunk. This enumerates each member of $V$
exactly once and depends only on the mask.

For every occupied chunk read and send its entire
$H$-bit index, the selected $F$-bit row, and the
$2^g$ requested $b$-bit slots in the above order.
The client extracts the corresponding block labels
from the row using auxiliary-palette.md. It knows the public
field widths and slot indices and decodes each
requested residue. The spectral probe cost is at most
$(b+(H+F)/2^g)2^{p-d}\le W2^{p-d}$.
A canonical component instead reads its ordinary
annihilator list of full fields. Rank-deficient
components send no spectral data.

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
$B=M/D$ blocks uses $B/G$ indices of $H$ bits and
$B/(LG)$ regional arrays of $KF$ bits. Canonical components hold
$(b+1)M$ bits. The public total-length check bounds
the Walsh state by $n+361n/(500r2^r)$ at all sizes,
proving both finite caps. It uses this exact planned bit count
since no transform value changes a field length.

Eventually the canonical components have only
$O(\sqrt n)$ physical records in total. The metadata overhead beyond the
coded payload is exactly the total selected block
count times $H/G+K(r+2)/L$. The block count is at
most $n/(RD)$. By auxiliary-palette.md, this normalized
overhead satisfies
\[
 \frac{2^r}{D}\left(H/G+K(r+2)/L\right)
    =\frac1{2\ln 2}+o(1).
\]
Because $2^r=O(\ell^6)$, the canonical extras are
$o(n/(r2^r))$. Thus the total overhead is at most
$(1/(2\ln 2)+o(1))n/(r2^r)$. To verify the strict
cap slack, use
\[
 \ln 2 = 2\sum_{a\ge0}\frac{3^{-(2a+1)}}{2a+1}
       > 2(1/3+1/81+1/1215)=842/1215>250/361.
\]
The series follows by integrating the geometric
series for $1/(1-x^2)$ from $0$ to $1/3$.
Therefore $1/(2\ln 2)<361/500$ and the public size
guard eventually passes.

In a selected block component put $x=2^{d-\xi p}$.
The probe cost is at most
$M^\theta(b\kappa x+W/x)$.
On its balancing bracket, from
$\sqrt{W/(2b\kappa)}$ to twice that value,
endpoint convexity bounds this by
$(3/\sqrt2)\sqrt{b\kappa W}\,M^\theta$.
In particular the per-component
factor on $s^\theta b^\xi$ is at most
$(3/\sqrt2)\sqrt{(1+\varepsilon_r)(1+8\varepsilon_r)}$,
uniformly for selected components. This explicit
correction tends to zero exponentially in $r$.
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

More explicitly, set
$J_r=(3/\sqrt2)\sqrt{(1+\varepsilon_r)(1+8\varepsilon_r)}$
and $N_1=n-b_0M_0$. The same bound gives
\[
 T(n)\le J_r\left(
     (b_0M_0)^\theta b_0^\xi+
     \frac{N_1^\theta(2b_0)^\xi}{1-b_0^{-\theta}}
              \right)+O(b_0n^{\theta/2}+b_0)
\]
for sufficiently large $n$. On full first-component
lengths $n=b_0M_0$, the second term is zero and no
canonical tail exists. The explicit coefficient
correction there is $O(\varepsilon_r)$.

Hence the limiting upper coefficient on
$n^\theta b_0^\xi$ is $3/\sqrt2<213/100$ since
$45000<45369$ after squaring and clearing denominators.
Since $b_0<2(r_0+1)$ and $r_0\to\infty$, the limiting
upper coefficient on $n^\theta r_0^\xi$ is at most
$\sqrt6<49/20$, by $2400<2401$. Both strict eventual
bounds follow.
Every read bit is sent once, including chunk metadata.
The fixed masks add exactly $2w$ bits with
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
The server's chunk index and row fetches cost
$O(\ell)$ bit work per occupied chunk, including both
addresses. The client's copied row and local addressed
header work cost $O(\ell)$ per chunk.
For both actors the frequency walk, each payload
address, and its transfer cost $O(\ell)$ per requested
coefficient. Raw and spectral slot strides and metadata
strides use addresses.md.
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

The total scanning work is $O((n/b_0)^\theta\ell)$
by the geometric sum of distinct physical powers and $b\ge r$. Public generation and
other terms $O((n/b_0)^{2\xi}\operatorname{poly}(\ell))$
are subleading since $2\xi<\theta$. Raw-only fields
at large $n$ consist of a single $O(r)$-bit suffix. This proves
both claimed online bounds. auxiliary-setup.md and auxiliary-palette.md charge all transforms and
the subsequent palette coding.

## Relation to earlier work

The earlier finite-difference and modular-form methods
use nearby evaluations and
cone-delta functions. This proof uses the earlier
punctured-flat identity, common masks and variable-width
charged storage. The deleted-label parent pays one
missing-label header for every queried coefficient.
The tiled layout avoids some headers using a
deterministic table. Here a low-rank prefix keeps
enough frequencies together in each occupied chunk
to share its entire metadata record.
The low-prefix moment penalty tends to zero. Shared
regional rows reduce persistent metadata to a short
index per chunk plus an amortized row array. The
smaller block density reduces the required index
length per block as well as the block size.

Using a floor-computed width in each component makes
the leftover true length shrink by a factor at least $r$
while keeping every ordinary cube full. The common mask
still projects to legal record ordinals in every cube.

The final state is recoded into three sequential streams,
so the cost of a global bit address is shared across a
page of output even when an individual record is only
double-logarithmic in length. This preserves the faster
setup bound at the smaller probe factor.

Aligning the common minimum width to the first component
keeps its record count and width. The original true
remainder is small enough that the later width changes
affect only a lower-order probe term. When the original
first width is larger than $r_0+1$, the main label-block
size grows while persistent overhead contracts.

The code now restricts the entire chunk prefix. The
client reads the selected row for each occupied chunk.
The regional greedy selection is part of offline setup.
