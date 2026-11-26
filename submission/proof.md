# Punctured-flat PIR with a common Mersenne record width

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
The integer power and square root use polynomial bit work
in $\ell$. Find the minimum candidate width
$\max(2,\lceil\xi\ell\rceil)$ by the integer test
$4^b3^\ell\ge4^\ell$. Test common widths from this
value through $\ell$ in increasing order, keeping the
first with header size $H\le a$ under the calculation below.

Group the first $G=\lfloor(n-a)/b\rfloor$ complete
records after the prefix. Partition the record count into
its distinct binary power sizes $M=2^p$ in decreasing order.
An $M=1$ part, if present, and the last incomplete record
are raw-only, together fewer than $2b$ bits. All other
components have $s=bM$ true bits and $p\ge1$.
Their record count $G_0$ is $G$ rounded down to even.
Number these records from zero in component order. Use the
one-class header of the predecessor, with capacity
$K_0=\lfloor G_0/2^b\rfloor$. If $G_0=0$ the header is
empty. Otherwise it has $b$ bits for a rare value, and,
if $K_0>0$, an $\ell$-bit count and $K_0$ positions of
$\ell$ bits. Let $H$ be its public size.
At width $\ell$, $2^b>G_0$, so the header is empty
or has only $\ell$ bits. Hence a width always passes:
if $a=n$ its header is empty, and otherwise $a\ge4\ell$.
At the minimum width,
\[
 K_0\le n/(b2^b)=O(n^\theta/\ell),\qquad
 H=O(n^\theta)=o(a).
\]
Thus the minimum eventually passes, and the chosen
$b=\xi\log_2 n+O(1)$ without dyadic rounding.
All width tests cost polynomial bit work in $\ell$.

For the chosen width, during setup choose the least
least-frequent symbol $j_b$ among the $2^b$ possible
record values. It appears at most $K_0$ times.
The fixed header stores that symbol and, when $K_0>0$,
the count and positions with trailing zero slots.
On an original value $x$ define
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
The entire fixed header is read and sent on every query.
Its size and layout follow from $n$, while its contents
depend only on the database.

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
occurrences listed for its width. If the record is listed, return the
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
Append any incomplete last raw record to the raw reply.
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
For a binary power partition of a total record count $m'$, the sum of
$M^\theta$ is at most $K(m')^\theta$ with $K=1/(\sqrt3-1)$.
Indeed the largest part has fraction $u\ge1/2$ and
induction gives $u^\theta+K(1-u)^\theta$ as an upper.
This function is decreasing for $u\ge1/2$ since $K\ge1$
and $\theta<1$; its value at $1/2$ is $K$.

The component sizes are these powers multiplied by the same $b$.
Using $b=\xi\log_2 n+O(1)$ and charging the
$O(n^\theta)$ metadata and $O(b)$ final raw bits,
\[
 T(n)\le a+
 \left(\frac{3K}{\sqrt2}\xi^\xi+o(1)\right)
 n^\theta(\log_2 n)^\xi .
\]
The predecessor's dyadic rounding gave remainder
coefficient $(3K/\sqrt2)(2\xi)^\xi$. The new
coefficient is smaller by a factor $2^{-\xi}$.
Since $T\ge a$,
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
initialization and all concrete addresses. Use temporary
slots padded to power-of-two widths for the offsets and
counters, so their addresses use shifts. The basis,
rank test and canonical nullspace basis use binary elimination.
Gray scans generate their indices in $O(\ell)$ per coefficient.
For addresses into the compact raw and Walsh arrays,
multiply the record index by the now arbitrary integer
stride $b$ and add its public component base. Shift-and-add
multiplication costs $O(\ell\log\ell)$ bit operations. Each contiguous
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
The scan and address charges sum to
$O((n/b)^\theta\ell\log\ell)$ because every ordinary
record has the same width, and the physical sizes are
distinct powers. This is $O(n^\theta\ell)$
since $b=\Theta(\ell)$ and $\log\ell=O(\ell^\theta)$.
The code and other polynomial factors on $2^{2d}$ or $2^d$
sum to $O(n^{2\xi}\operatorname{poly}(\ell))$,
which is lower order because $2\xi<\theta$ by $3^3>2^4$.
Stream the two raw-only prefixes and the metadata in chunks
of $\ell$ bits with a charged address per chunk. This takes
$O(a+\ell^2)=O(n^\theta\ell)$, since $\xi<1$.
Checking the target against the charged list of positions
uses at most $O(H+\ell^2)$ bit work by scanning its records
with $\ell$-bit comparisons. The final raw-only remainder costs $O(\ell)$ to stream.
Hence both total server online work and client work are
$O(n^\theta\log_2 n)$. Setup.md proves charged preprocessing
$O(n\log_2 n/\log_2\log_2 n)$.

Henzinger and Ragavan's finite-difference construction
queries nearby polynomial evaluations, and their modular-form
construction uses Fourier-sparse cone-delta functions.
This construction extends the earlier two-server punctured
binary-flat identity and the signed chunked Walsh setup.
The rare-symbol recoding retains exact finite state balance
with a common width rounded only to a single bit. Partial
setup fields and charged stride arithmetic permit that width. A shared
raw-only prefix offsets those metadata bits and makes both
servers strictly smaller than the input at large lengths. These changes retain the
structured probe index and the stated joint online/setup bounds.
