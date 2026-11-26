# Punctured-flat PIR with tiled deleted spectral labels

Put $\theta=(\log_2 3)/2$, $\xi=1-\theta$ and
$\ell=\lceil\log_2(n+1)\rceil$. Let $t=\lceil\log_2\ell\rceil$,
$r=3t$, $h=r+1$, $\nu=\lceil\log_2(t+1)\rceil$,
$b=r+\nu$ and $D=2^r$.
This uniform stateless one-round two-server protocol has
perfect correctness and complete-view privacy.
At every $n\ge2$ maximum persistent state is at most $2n$
and the aggregate at most $3n$. Eventually those bounds
strengthen to $n+2n/\ell^3$ and $2n+2n/\ell^3$.
Eventually total worst-case probes satisfy
\[
 T(n)< (29/10)n^\theta b^\xi.
\]
Communication is exactly $T(n)+2w$, where $w$ is the
common public mask width. Preprocessing is
$O(n(\log_2 n)^4)$ and both online actors have charged
bit work $O(n^\theta\ell/b^\theta)$. Bounds-proof.md
gives the structured upper envelopes of this same layout.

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

For an ordinary component use one of the two
layouts determined below. Let $q=\lfloor Q/(D+1)\rfloor$.
Try a tiled layout only when $p\ge\lceil\ell/2\rceil$
and $q\ge3$. Its effective spectral width is
$W=b+2h/q$. For a candidate of width $W$ choose the
least nonnegative $d$ with $4^d3^p\ge (W/(2b))4^p$.
With $x_0=\sqrt{W/(2b)}$ and $x=2^{d-\xi p}$ this gives
$x_0\le x<2x_0\le2$ and $d\ge1$ for $p\ge5$,
as $b\le W\le2b$ and $(2/\sqrt3)^5>2$.
Build the binary $d$-dimensional code by conditional
expectation under independent uniform generator columns.
Write $c(v)$ for the codeword at message $v$,
$E_v=\{x:x\odot c(v)=0\}$, $E=\bigcup_{v\ne0}E_v$,
and let
\[
 A^- = \sum_{v\ne0}2^{p-\operatorname{wt}(c(v))},\qquad
 A^+ = \sum_{v\ne0}2^{\operatorname{wt}(c(v))}.
\]
Under independent columns both moment expectations
equal $F=(2^d-1)(3/2)^p$. For tiles use objective
$J_0A^-+A^+$ where $J_0=2^{\lfloor\xi p/2\rfloor}$.
The floor is computed by the exact identity
$4^{\xi p}=4^p/3^p$. For each next column enumerate
all $2^d$ candidates and all nonzero messages,
score their fixed-bit weights times the common
remaining factor $(3/2)^{\mathrm{remaining}}$,
and select the least minimizing candidate.
The charged cost is $2^{2d}\operatorname{poly}(p)$
and the code satisfies
$A^-\le(1+1/J_0)F$, $A^+\le(J_0+1)F$.

Let $B=2^k$ be the least power at least $8q(p+1)$.
Use tiles only if $A^-<M$, $p\ge r$, $k\le p-d$,
$2^{k-1+r}A^+<M$ and $\nu B\le M$.
Then $A^-<M$ gives full code rank, as a kernel word
would contribute $M$. Tiles.md proves that the public
hash rows and deterministic table can be constructed.
These guards hold uniformly eventually on the
range $p\ge\lceil\ell/2\rceil$: $d=\xi p+O(1)$,
$A^-=O(M^\theta)$, $A^+=O(M^{\theta+\xi/2})$ and
$2^{k+r}=O(\ell^5)$.

When tiles are not tried or a guard fails, use the
ordinary residue layout with $W=b+1$, the dimension
rule above, and the same conditional-expectation
procedure minimizing $A^-$ alone. It gives
$A^-\le F<x M^\theta<M$ for every $p\ge5$ by the
stated bracket and $M^\xi\ge(2/\sqrt3)^5>2$.
Thus it always has full rank. All layout decisions
depend only on $n$ and public computed parameters.

## Persistent data and local fields

The raw role holds exactly the original $n$ bits.
The other role computes the canonical Walsh
spectrum of each ordinary component.
In the tiled layout, its persistent state is one
$b$-bit field per coefficient, one $h$-bit deletion
field per consecutive $D$ coefficients, and one
$\nu B$-bit table of selected tile indices. In an
ordinary residue fallback, store $(b+1)$ bits
per coefficient and no header. These are consecutive
state arrays with publicly fixed lengths and bases.
Tiles.md defines the exact encoder and adaptive reply
for the tiled coefficients, and setup.md charges the
base transforms. No data-dependent state beyond the
specified arrays persists.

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
reduced row-echelon basis and send their fields
using tiles.md, or the fixed-width canonical fields
in the ordinary residue fallback. Each local reply is
concatenated by component. The raw field counts,
Walsh ranks and coefficient counts depend only on public geometry
and the masks. The client knows both masks and parses
each variable field using the transmitted tile table
and its preceding slot. No outer length fields are needed.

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

Each tiled component has exact persistent state
$bM+hM/D+\nu B$. Since $h\le b$, $D\ge2$ and $\nu B\le M$,
this is at most $2bM$. The ordinary residue layout has
$(b+1)M\le2bM$, so the stated $2n$ and $3n$ caps hold
at every length. Eventually all components of
$p\ge\lceil\ell/2\rceil$ use tiles. Other ordinary
components have total physical size $O(\sqrt n)$
by their distinct powers. The tiled deletion fields
sum to at most $(h/b)n/D\le n/\ell^3$.
Tile tables have polylogarithmic total size, and the
extra single bits of the ordinary layouts contribute
only $O(\sqrt n)$ bits. Thus for large $n$ all extra
storage above $n$ on the Walsh role is at most
$2n/\ell^3$, proving the eventual caps.

For a tiled component, probes are at most
$bA^-+W2^{p-d}+\nu B$. This is at most
$M^\theta((1+o(1))bx+W/x)+\nu B$,
uniformly in its selected large range. The convex
cost in the bracket has endpoint value
$(3/\sqrt2)\sqrt{bW}$ without the vanishing error,
and $W/b=1+O(1/q)=1+o(1)$.
Ordinary residue components at smaller sizes use
$O(bM^\theta)$ probes, a negligible total on the
$n^\theta b^\xi$ scale. For distinct power sizes,
their $\theta$ powers sum to at most the $\theta$
power of their sum divided by $\sqrt3-1$.
Indeed at largest fraction $v\ge1/2$ the normalized
induction expression
$v^\theta+(1-v)^\theta/(\sqrt3-1)$ decreases and
equals $1/(\sqrt3-1)$ at $1/2$.
The eventual coefficient on $n^\theta b^\xi$ is
therefore at most $(3/\sqrt2)/(\sqrt3-1)+o(1)$.
This is strictly below $29/10$:
$9/(2(4-2\sqrt3))<(29/10)^2$ by
$\sqrt3<17321/10000$ and rational comparison.
The tile tables contribute only polylogarithmically
many bits and raw-only fields at large $n$ have
$O(b)$ total bits. Every data-memory bit probed is sent
exactly once. The fixed upload is $2w$ with
$w\le\lfloor\log_2 n\rfloor$.

Public regeneration costs $2^{2d}\operatorname{poly}(\ell)$
per ordinary component, including any second code trial
and hash construction. For each nonzero message
enumerate its erasure subcube in Gray order, taking
$O(\ell)$ work per generated offset and its address.
Deduplicate by a constant number of bucket-radix
passes of $\lfloor p/4\rfloor$ bits each, using temporary
arrays of power-of-two padded strides. Initializing
the counters, prefix sums, transfers and their addresses
cost $O((A^-+2^{\lfloor p/4\rfloor})\ell)$.
Elimination constructs and tests the masked geometry.
The Walsh and client frequency walks use $O(\ell)$
bit operations per coefficient. Raw and spectral
slot strides and header strides use addresses.md.
A residue field or header has $O(b+h)$ bits, so
its fully addressed transfer is $O(\ell)$ work. The tile table transfers and addressing
are only polylogarithmic time per component. The per-slot
path adds at most $O(\ell)$ per visited coefficient.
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
both claimed online bounds. Setup.md charges the base transforms. Tiles.md gives
the total selection, packing and setup bound.

## Relation to earlier work

The finite-difference and modular-form methods of
Henzinger and Ragavan use nearby evaluations and
cone-delta functions. The present construction uses
the punctured-flat identity and charged variable
strides of the growing-record family. Its prior
deleted-label layout pays a block header for every
spectral coefficient. Here disjoint intervals contain
a missing label in every block, and a balanced tag
selection restricts how often a query must read that
label. The integer product method and zeta transforms
are adapted from the balanced-block shift construction.
