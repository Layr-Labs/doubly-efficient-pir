# Punctured-flat PIR matching the deterministic storage-deficit bound

This is one uniform single-round two-server protocol with a
stateless client, exact recovery and perfect one-server privacy.
Each server stores at most $n$ bits, and the aggregate is at most
$2n$ bits for every $n\ge2$. Put $\theta=(\log_2 3)/2$ and
$\xi=1-\theta$. For $T=T(n)$ the maximum state is
$n-T/2+O(T/\log_2\log_2 n)$ and the aggregate is
$2n-T+O(T/\log_2\log_2 n)$. The direct probe bound is
$T=\Theta(n^\theta(\log_2 n)^\xi\log_2\log_2 n)$. The six joint structured envelopes
for this same protocol are in bounds-proof.md.

## Components and recoding into an odd radix

Write $\ell=\lceil\log_2(n+1)\rceil$ and $k=\lfloor\log_2 n\rfloor$.
Let $b_0$ be the least power of two at least $k$, and put
$j=k-\log_2 b_0\ge0$ and $J=\lfloor\log_2\ell\rfloor+1$.
Set aside a consecutive raw-only prefix of
\[
 a=\min(n,\max(4\ell,J b_0\lfloor\sqrt{3^j}\rfloor))
       =\Theta(n^\theta(\log_2 n)^\xi J)
\]
true bits. Since $2^k/b_0=2^j$, the square-root expression
before flooring gives $2^{k\theta}b_0^\xi$ after multiplying
by $b_0$. Flooring loses at most a constant factor and $J$
is the bit length of $\ell$, of order $\log_2\log_2 n$.
The integer power and square root have polynomial bit cost
in $\ell$. Partition the remaining
$n-a$ bits into consecutive components of the distinct nonzero
binary power sizes in decreasing order. Parts of size one or
two are raw-only too. All raw-only bits are sent on every query.

For each other component $s=2^t$ with $t\ge2$, choose the
least power of two $b$ at least $t$. Since $t\le2^{t-1}$,
$b\le s/2$ and $t\le b<2t$. View the component as $M=s/b=2^p$
full records of $b$ bits, each an integer in $[0,2^b-1]$.
Group components by their width $b$. For a given nonempty width
group, let $G_b$ be its total number of records. All its $t$ are
at most $b$ and distinct, so
\[
 G_b=\sum_{t\text{ in the group}}2^t/b
   <2^{b+1}/b\le2^b .
\]
During setup choose the least $j_b\in\{0,\ldots,G_b\}$ that
does not occur as a record in any component of this group.
Such a value exists by counting. Store this $b$-bit integer
at the Walsh role as fixed-length metadata. The width groups
and their metadata offsets are known from $n$ alone.

For every actual record value $x$ of width $b$, let
$D(x)=x$ for $x<j_b$ and $D(x)=x-1$ for $x>j_b$.
This order-preserving bijection of the alphabet with one
deleted value gives the canonical residues in
$R_b=\mathbb Z/(2^b-1)\mathbb Z$. For a record position $z$,
write $F(z)$ for its recoded residue. The Walsh role stores
one $b$-bit residue per coefficient
\[
 \widehat F(u)=\sum_{z\in\mathbb F_2^p}(-1)^{u\cdot z}F(z)
              \quad\text{in }R_b .
\]
The ring has odd modulus and every coefficient fits $b$ bits
exactly. There is no stored duplicate transform or code table.
The Walsh role reads and sends all its missing-value words on
every query in increasing width order. This costs
$H=\sum_b b<4\ell$ bits whenever there is a width group, since
the widths are distinct powers of two below $2\ell$.
If $a=n$ there are no groups. Otherwise $a\ge4\ell$,
so in either case $a\ge H$. Assign the final
$m=\lfloor(a-H)/2\rfloor$ bits of the raw-only prefix to
the Walsh role. The raw role holds the first $a-m$ bits and
all $n-a$ bits outside the prefix. Its state is exactly
$n-m$ bits. The Walsh role holds its $m$ original bits,
the $H$ metadata bits, and at most $n-a$ spectral bits.
Its state is at most $n-a+m+H\le n-m$, since $2m\le a-H$.
The two roles' aggregate is exactly $2n-a+H-u$, where
$u\in[0,3]$ is the total size of any one- and two-bit parts.
These bounds include all persistent database-dependent
information. As $H=O(\ell)$, eventually $m=\Theta(a)$.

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
original record. Otherwise, for each nonzero $v$ the offset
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
invert the alphabet bijection to obtain the original digit,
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

Use $d=\lfloor\xi p\rfloor$, the largest integer with
$4^d3^p\le4^p$, found by exact integer comparisons.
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
 A\le (2^d-1)(3/2)^p\le M^\theta<M .
\]
The strict inequality holds since $p\ge1$. A nonzero message
in the kernel would contribute $M$, so the code has rank $d$.
This algorithm costs $2^{2d}\operatorname{poly}(p)$ bit work
using explicit binary arithmetic and indices.

On a component each data record and each spectral residue
cost exactly $b$ probes. The raw count is at most $A$ and
the spectral count at most $2^{p-d}<2M^\theta$. The component
price is at most $3bM^\theta=3s^\theta b^\xi$. The sum of
the distinct powers $s^\theta$ is $O(n^\theta)$, and
$b<2\log_2 n$. Raw-only bits and metadata add $a+O(\ell)$ probes. Since
the entire prefix is always read, $a\le T(n)\le
a+O(n^\theta(\log_2 n)^\xi)$, giving $T=a+O(a/J)$.
As $H=O(\ell)=o(a/J)$, the exact maximum $n-\lfloor(a-H)/2\rfloor$
differs from $n-T/2$ by $O(T/J)$. The exact aggregate
$2n-a+H-u$ differs from $2n-T$ by $O(T/J)$. Every probed bit is sent once, and the common
upload has $2w=O(\ell)$ bits. Thus total worst-case
communication is exactly $T+2w$.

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
$O(a+\ell^2)=O(n^\theta\ell)$, since $\ell^\xi J=o(\ell)$.
The constant number of short raw-only components costs
$O(\ell)$ per component.
Hence both total server online work and client work are
$O(n^\theta\log_2 n)$. Setup.md proves charged preprocessing
$O(n\log_2 n/\log_2\log_2 n)$.

Henzinger and Ragavan's finite-difference construction
queries nearby polynomial evaluations, and their modular-form
construction uses Fourier-sparse cone-delta functions.
This construction extends the earlier two-server punctured
binary-flat identity and the signed chunked Walsh setup.
The missing-symbol recoding makes each spectral residue fit
in the same number of bits as an original record. A shared
raw-only prefix offsets those metadata bits and makes both
servers strictly smaller than the input at large lengths. These changes retain the
structured probe index and the stated joint online/setup bounds.
