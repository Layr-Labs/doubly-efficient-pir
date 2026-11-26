# Punctured-flat PIR with at most n stored bits per server

This is one uniform single-round two-server protocol with a
stateless client, exact recovery and perfect one-server privacy.
Each server stores at most $n$ bits, and the aggregate is at most
$2n$ bits for every $n\ge2$. Put $\theta=(\log_2 3)/2$ and
$\xi=1-\theta$. At large $n$ both states are at most
$n-\Omega(T(n))$ and the aggregate at most $2n-\Omega(T(n))$.
Its direct bit-probe bound is
$O(n^\theta(\log_2 n)^\xi)$. The six joint structured envelopes
for this same protocol are in bounds-proof.md.

## Components and recoding into an odd radix

Write $\ell=\lceil\log_2(n+1)\rceil$ and $k=\lfloor\log_2 n\rfloor$.
Let $b_0$ be the least power of two at least $k$, and put
$j=k-\log_2 b_0\ge0$. Set aside a consecutive raw-only prefix of
\[
 a=\min(n,\max(4\ell,b_0\lfloor\sqrt{3^j}\rfloor))
       =\Theta(n^\theta(\log_2 n)^\xi)
\]
true bits. Since $2^k/b_0=2^j$, the square-root expression
before flooring gives $2^{k\theta}b_0^\xi$ after multiplying
by $b_0$. Flooring loses at most a constant factor.
The integer power and square root have polynomial bit cost
in $\ell$. Partition the remaining
$n-a$ bits into consecutive components of the distinct nonzero
binary power sizes in decreasing order. Parts of size one or
two are raw-only too. All raw-only bits are sent on every query.

For each other component $s=2^t$ with $t\ge2$, try the
least power of two $b\ge2$ with $b\ge\xi t$. This tests
$4^b 3^t\ge4^t$ by exact integers. Because $b$ is no larger
than the least power of two at least $t$, it divides $s$ and
$b\le s/2$. Thus $M=s/b=2^p$ full records fit the component.
For large $t$, $\xi t\le b<2\xi t$.

Group components by their width. Let $G_b$ be the total
record count in a width group, with records numbered in
component order. Put $K_b=\lfloor G_b/2^b\rfloor$.
For each group reserve a $b$-bit value, and, if $K_b>0$,
an $\ell$-bit count and $K_b$ slots of $\ell$ bits for
record numbers. Let $H$ sum these public widths.
If $H>a$, use instead the least power of two $b$ at least
$t$ in each component, and recompute all groups and $H$.
As all the $t$ in such a group are distinct and at most $b$,
$G_b<2^{b+1}/b\le2^b$. All $K_b$ are then zero and
$H<4\ell$ for any nonempty collection of groups. If $a=n$
there are no groups, and otherwise $a\ge4\ell$. This
public fallback guarantees $H\le a$ at every size.

For the first widths, a large component contributes at
most $(s/b)2^{-b}\le s^\theta/b$ to $\sum_b K_b$.
For $s\ge\sqrt n$, $b=\Omega(\ell)$, giving
$O(n^\theta/\ell)$ by the geometric size sum.
For $s<\sqrt n$ it gives $O(n^{\theta/2})$;
the finitely many bounded $t$ contribute $O(1)$.
Summary words and counts cost $O(\ell^2)$, so
$H=O(n^\theta)=o(a)$ and the first widths eventually pass.

During setup choose the least least-frequent symbol $j_b$
among the $2^b$ possible record values in each group.
It occurs at most $K_b$ times. Store $j_b$ and, if needed,
the exact occurrence count and positions in the public
slots, with trailing slots filled with zero. When $K_b=0$
this is the least missing value and no positions are stored.
On an original $b$-bit value $x$ define
\[
 D(x)=
 \begin{cases}
 x &x<j_b,\\
 x-1 &x>j_b,\\
 0 &x=j_b .
 \end{cases}
\]
All values are canonical in $R_b=\mathbb Z/(2^b-1)\mathbb Z$.
Write $F(z)$ for the recoded value at record position $z$.
Store one $b$-bit residue per coefficient
$\widehat F(u)=\sum_z(-1)^{u\cdot z}F(z)$ in the Walsh state.
The entire $H$-bit public-format header is read and sent
on every query. Its values and occurrence lists depend on
the database, while its positions and total length depend
only on $n$.

Assign the final $m=\lfloor(a-H)/2\rfloor$ bits of the
reserved prefix to the Walsh role. The raw role holds
all input bits except those $m$, so has exactly $n-m$ bits.
The Walsh role has its $m$ original prefix bits, $H$
metadata bits and at most $n-a$ transformed bits.
Thus its state is at most $n-a+m+H\le n-m$.
The total is at most $2n-a+H$. These are the complete
persistent states and since $H=o(a)$ eventually
$m=\Theta(a)$.

## Local replies, correctness, and privacy

Choose the public binary linear code
$C=\{c(v):v\in\mathbb F_2^d\}$ constructed below. Write
$z\odot c$ for coordinatewise multiplication and let
\[
 E=\bigcup_{v\ne0}\{z:z\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\mathrm{wt}(c(v))}.
\]
On local query $r$, the raw role returns the original
records at $r+z$ for distinct $z\in E$ in increasing $z$
order. On local query $y$, put $L_y=y\odot C$.
The Walsh role sends the residues indexed by $L_y^\perp$
if $L_y$ has dimension $d$, using binary reflected Gray
order in a canonical row-reduced basis. Otherwise the
component's Walsh reply is empty. For $d=0$ the offset
set is empty and $L_y$ has dimension zero for every $y$.

The client sets $w=\max p$ over the non-raw-only components,
or zero for an empty collection. Its shift $v_0\in\mathbb F_2^w$
has the target record address in the low $p$ bits if the target
belongs to an ordinary component, and zeros everywhere else.
For a raw-only target use $v_0=0$. Sample uniform
$R_0\in\mathbb F_2^w$ and send $R_0$ and $Y_0=R_0+v_0$
to the two roles. Each takes the low $p$ bits for the local
component query. The projections are uniform, and their sum
is the target record address $i$ in the active component.
In each other component the sum is a valid dummy full-record
address. The two complete words each have the same uniform
law for all targets, even though they can be correlated.
The setup, addresses, read bits, computations and reply of
each role are deterministic given its local word and its
target-independent local state. This proves identical laws
of the complete server view for every pair of targets.

On the active component, rank loss in $L_y$ is equivalent
to $y\in E$. In that case the raw role has sent the target's
original record. Otherwise first check the active record number against the
occurrences listed for its width. If present, return the
appropriate bit of $j_b$. For an unlisted target and each
nonzero $v$, the offset
$y+y\odot c(v)$ belongs to $E$ because it is disjoint from
$c(v)$. These are the distinct punctured offsets of $i+L_y$
after translating by $r$. The client recodes their raw
records using the received $j_b$. Character orthogonality
over the odd ring gives
\[
 \sum_{x\in i+L_y}F(x)
     = 2^{-(p-d)}\sum_{u\in L_y^\perp}(-1)^{u\cdot i}\widehat F(u).
\]
Indeed, for a fixed $x$ the signed character sum is
$2^{p-d}$ if $x+i\in L_y$, and zero by pairing opposite
signs otherwise. A power of two is invertible modulo
$2^b-1$. Subtract the recoded puncture in the ring and
invert the alphabet bijection on the unlisted values to
obtain the original digit,
then select its target bit. Raw-only targets are recovered
from their designated reply positions. The raw reply starts
with its $a-m$ original prefix bits. The Walsh reply starts
with its $H$ metadata bits followed by its $m$ original bits.
Thereafter both replies use the public component order.
All local lengths can be reconstructed from the public
parameters and masks, so there are no length fields.
The client sends both queries without database information,
and correctness holds for every possible mask.

## Uniform code construction and probe bound

Use $d=\lfloor\xi p+1/2\rfloor$, the largest integer with
$4^d3^p\le2\cdot4^p$, found by exact integer comparisons.
Take independent uniform columns in $\mathbb F_2^d$ as
the starting experiment for conditional expectation.
Each nonzero message has a fair evaluation on each column,
so $\mathbb E A=(2^d-1)(3/2)^p$.
At every step, enumerate candidate columns and all nonzero
messages. For a candidate sum $2^{z(v)}$ where $z(v)$ is
the number of zero evaluations on the fixed columns including
that candidate. Each as yet random column multiplies the
conditional score by $3/2$, the same factor for every choice.
Fix the least minimizing column. At completion,
\[
 A\le (2^d-1)(3/2)^p\le x M^\theta,qquad
 x=2^{d-\xi p}\in[1/\sqrt2,\sqrt2].
\]
For $p\ge3$, $xM^\theta<M$ since $(4/3)^3>2$.
For $p=1,2$ the chosen $d$ is zero and $A=0$.
A nonzero kernel message would contribute $M$, so the
code has rank $d$. This algorithm costs
$2^{2d}\operatorname{poly}(p)$ bit work using explicit
binary arithmetic and indices.

On a component raw and Walsh records cost $b$ probes
each. The count is bounded by $A+2^{p-d}$, so the
component price is at most
\[
 bM^\theta(x+1/x)\le (3/\sqrt2)s^\theta b^\xi.
\]
The last inequality is the maximum at the two endpoints
of the positive convex function $x+1/x$.
For a binary power partition of a total $m'$, the sum of
$s^\theta$ is at most $K(m')^\theta$ with $K=1/(\sqrt3-1)$.
Indeed the largest part has fraction $u\ge1/2$ and
induction gives $u^\theta+K(1-u)^\theta$ as an upper.
This function is decreasing for $u\ge1/2$ since $K\ge1$
and $\theta<1$; its value at $1/2$ is $K$.

Hence, using $b<2\xi\log_2 n$ on all but bounded
components and charging the $O(n^\theta)$ metadata,
\[
 T(n)\le a+
 \left(\frac{3K}{\sqrt2}(2\xi)^\xi+o(1)\right)
 n^\theta(\log_2 n)^\xi .
\]
In comparison the parent has $b<2\log_2 n$ and floor
dimension, hence the same argument gives upper coefficient
$5K2^\xi/2$ for the remainder from $x\in[1/2,1]$.
The new coefficient is strictly smaller, since
$3/\sqrt2<5/2$ and $\xi^\xi<1$. A larger lower-order
metadata term is included in the new bound. Since $T\ge a$,
we have $T=\Theta(a)$ and $m=\Theta(T)$.
Every probed bit is sent once and $2w=O(\ell)$, so the
worst-case communication is exactly $T+2w$.

## Bit work and relation to earlier constructions

The actors regenerate all public parameters. A Gray scan
emits the coordinate subcube for each nonzero message with
$O(\ell)$ charged work per emitted address. To obtain the
distinct sorted offsets use a constant number of bucket-radix
passes on chunks of $\lfloor p/4\rfloor$ bits for $p\ge4$,
and a bounded finite case otherwise. Each pass costs
$O((A+2^{\lfloor p/4\rfloor})\ell)$ including counter
initialization and all concrete addresses. The basis,
rank test and canonical nullspace basis use binary elimination.
Gray scans generate their indices in $O(\ell)$ per coefficient.
Addresses into the raw and Walsh arrays are formed by
shifts/additions and public component bases. Each contiguous
record transfer charges its full data width plus its explicit
address; it can use chunks of at most $\ell$ bits with a
charged address per chunk. The total is $O(b+\ell)$.
Comparing with $j_b$, recoding a record, taking a signed ring
sum and adjusting a residue fit the same budget by
ripple-carry arithmetic. Modular halving adds the odd modulus
before shifting if the current residue is odd.

The client uses binary search in the sorted offsets to
locate each puncture, charging polynomial work in $\ell$
per message and $O(b+\ell)$ per transfer and recoding.
The latter cost is bounded by $O(M^\theta(b+\ell))$
since $2^d\le M^\theta$. Address generation for answers
and repeated modular halving are fully charged.
The grouped scans cost $O(n^\theta\ell)$ since
$b=O(\ell)$ and $\sum M^\theta=O(n^\theta)$.
The code and other polynomial factors on $2^{2d}$ or $2^d$
sum to $O(n^{2\xi}\operatorname{poly}(\ell))$,
which is lower order because $2\xi<\theta$ by $3^3>2^4$.
Stream the two raw-only prefixes and the metadata in chunks
of $\ell$ bits with a charged address per chunk. This takes
$O(a+\ell^2)=O(n^\theta\ell)$, since $\xi<1$.
Checking the target against the charged list of positions
uses at most $O(H+\ell^2)$ bit work by scanning its records
with $\ell$-bit comparisons. The short raw-only components cost
$O(\ell)$ per component.
Hence both total server online work and client work are
$O(n^\theta\log_2 n)$. Setup.md proves charged preprocessing
$O(n\log_2 n/\log_2\log_2 n)$.

Henzinger and Ragavan's finite-difference construction
queries nearby polynomial evaluations, and their modular-form
construction uses Fourier-sparse cone-delta functions.
This construction extends the earlier two-server punctured
binary-flat identity and the signed chunked Walsh setup.
The rare-symbol recoding with a charged occurrence list
makes each spectral residue fit in its original record width. A shared
raw-only prefix offsets those metadata bits and makes both
servers strictly smaller than the input at large lengths. These changes retain the
structured probe index and the stated joint online/setup bounds.
