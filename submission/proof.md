# Punctured-flat PIR with a locally deleted spectral label

Put $\theta=(\log_2 3)/2$, $\xi=1-\theta$ and
$\ell=\lceil\log_2(n+1)\rceil$. Let
$r=3\lceil\log_2\ell\rceil$, $h=r+1$,
$b=\lceil7h/5\rceil$ and $D=2^r$.
This uniform stateless one-round two-server protocol has
perfect correctness and complete-view privacy.
At all $n\ge2$ maximum persistent state is at most
$n+n/\ell^3+h$ bits, and total state at most
$2n+n/\ell^3+h$. Eventually total worst-case probes satisfy
\[
 T(n)< (19/5)n^\theta b^\xi.
\]
Communication is exactly $T(n)+2w$, with $w$ the common
public mask width. Preprocessing is $O(n\log_2 n/\log_2\log_2 n)$
and both online actors have charged bit work
$O(n^\theta\ell/b^\theta)$. See bounds-proof.md for the
structured upper envelopes of this same construction.

## Public partition and code

If $b>\ell/2$, treat the entire database as raw-only.
This affects only finitely many lengths.
Otherwise take $G=\lfloor n/b\rfloor$ complete consecutive
$b$-bit records and decompose $G$ into its distinct binary
power sizes $M=2^p$, in decreasing order.
Treat components with $p<5$ and any incomplete final
record as raw-only. Their total length is at most $32b$.
All other components are full ordinary components with
true size $s=bM$, physical record indices in $\mathbb F_2^p$
and natural logical record order. Interpret each record
as a digit of the odd modulus $Q=2^b+1$.

For each ordinary component, choose the least nonnegative
integer $d$ with
\[
       4^d3^p\ge ((b+h)/(2b))4^p .
\]
Build a code $C=\{c(v):v\in\mathbb F_2^d\}$ of length $p$
one column at a time by conditional expectation.
For $v\ne0$ put $E_v=\{x:x\odot c(v)=0\}$, where
$\odot$ denotes coordinatewise multiplication, and set
$E=\bigcup_{v\ne0} E_v$ and
$A=\sum_{v\ne0}2^{p-\operatorname{wt}(c(v))}$.
Under independent uniform generator columns,
$\mathbb E A=(2^d-1)(3/2)^p$.
Enumerate each of the $2^d$ next-column candidates and
each nonzero message, compute the weight contribution
on columns fixed so far, and multiply by the common
remaining factor $(3/2)^{\mathrm{remaining}}$.
Select the least minimizing column. This is uniform
$2^{2d}\operatorname{poly}(p)$ bit work. It gives
$A\le(2^d-1)(3/2)^p$.

Writing $x=2^{d-\xi p}$ and $x_0=\sqrt{(b+h)/(2b)}$,
the chosen $d$ is positive and $x_0\le x<2x_0\le2$,
since $p\ge5$, $h\le b$ and $x_0\ge1/\sqrt2$.
As $(2/\sqrt3)^5>2$ by squaring, this gives
$A<x M^\theta<M$. A nonzero kernel message would
contribute $M$, so the code has full dimension $d$.

## Exact local state and replies

The raw role holds exactly the original $n$ bits.
The other role forms each ordinary component's Walsh
spectrum over $\mathbb Z/Q\mathbb Z$, in increasing
frequency order. Concatenate these spectra in their
public component order, with total length $G_0\le G$.
Split this sequence into consecutive blocks of at most
$D$ spectra entries, with $D$ except possibly the last.
A block of length $m\le D$ misses some residue in
$\{0,\ldots,m\}$. Choose the least such residue $j$.
It fits in $h$ bits because $m\le2^r$ and lies in the
canonical alphabet because $b\ge r$.
Encode every residue $z$ of that block as
\[
                z'=z-\mathbf 1_{z>j}.
\]
Since $z\ne j$, this lies in $0,\ldots,2^b-1$.
Its inverse is $z=z'+\mathbf 1_{z'\ge j}$.
Store one $b$-bit slot per coefficient, plus one
separate $h$-bit field per block recording $j$.
No other data-dependent state persists. Setup.md
charges the missing-digit selection and the transforms.

For each requested spectral coefficient the Walsh
server reads and sends the entire $h$-bit block header
and the $b$-bit slot. Count the header again if the
same block is requested twice. In the client the two
fixed-width fields determine the canonical residue.
An entry at public global index $u$ has header block
number $\lfloor u/D\rfloor$, which is a shift.
Addresses.md gives the charged variable-stride arithmetic
for both arrays.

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
component reply is empty. Otherwise enumerate
$L_y^\perp$ in reflected Gray order of a canonical
reduced row-echelon basis and send the header and field
for each of those coefficients. Each local reply is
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

The Walsh role stores $bG_0+h\lceil G_0/D\rceil$ bits.
Use $G_0\le n/b$, $h\le b$ and $D\ge\ell^3$ to bound
this by $n+n/\ell^3+h$. Add the $n$ raw bits for the
aggregate bound. In the raw-only branch this holds
with $G_0=0$.

An ordinary component has probe cost at most
$bA+(b+h)2^{p-d}$, which is at most
$M^\theta(bx+(b+h)/x)$.
The convex function on the allowed interval has equal
endpoint values $(3/\sqrt2)\sqrt{b(b+h)}$.
Thus the ordinary coefficient on $s^\theta$ is at most
$(3/\sqrt2)\sqrt{1+h/b}\, b^\xi$.
For distinct binary power sizes with sum $n'$,
their $\theta$ powers sum to at most $n'^\theta/(\sqrt3-1)$.
One proof inducts on the largest size fraction $v\ge1/2$:
$v^\theta+(1-v)^\theta/(\sqrt3-1)$ decreases for
$v\ge1/2$ and equals $1/(\sqrt3-1)$ at $1/2$.
Multiplying all record sizes by the common $b$ preserves
this bound. Since $h/b\le5/7$, the squared resulting
coefficient on $n^\theta b^\xi$ is at most
$(54/7)/(4-2\sqrt3)<(19/5)^2$.
For example $\sqrt3<17321/10000$ by squaring, and
$54\cdot25<7\cdot361(4-2\cdot17321/10000)$ by
integer arithmetic. The raw-only total $O(b)$ is
negligible in the eventual strict margin.
Every data-memory bit probed is sent exactly once.
The fixed upload is $2w$, where $w\le\lfloor\log_2 n\rfloor$.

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
bit operations per coefficient. Raw and spectral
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

The total scanning work is $O((n/b)^\theta\ell)$
by the geometric size sum. Public generation and
other terms $O((n/b)^{2\xi}\operatorname{poly}(\ell))$
are subleading since $2\xi<\theta$. Raw-only fields
at large $n$ total $O(b)$ bits and there are only
a bounded number of such components. This proves
both claimed online bounds. Setup.md charges all
transforms and the subsequent deleted-label storage.

## Relation to earlier work

The finite-difference and modular-form methods of
Henzinger and Ragavan use nearby evaluations and
cone-delta functions. This proof retains the earlier
punctured-flat identity, common masks and charged
fixed odd-ring spectra. It also uses earlier
temporary digit-bank address arithmetic and the
growing small-width packed transform. The new
per-frequency-block representation deletes a
guaranteed absent residue and stores a shared
small exception label. It strengthens the
direct persistent overhead with a controlled
additional read on every spectral coefficient.
