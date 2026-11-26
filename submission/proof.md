# Punctured-flat PIR with polylogarithmic record widths

This is one uniform single-round two-server PIR with a stateless
client. Its server states consist of one raw input copy and one
unreplicated Walsh transform, with no persistent directories.
Let $\theta=(\log_2 3)/2$ and $\xi=1-\theta$. The direct bit-probe
bound is $O(n^\theta(\log_2 n)^{4\xi})$. Maximum per-server state
is $n+O(n/(\log_2 n)^4)$ bits, and aggregate state is
$2n+O(n/(\log_2 n)^4)$ bits. The joint structured declarations
are in bounds-proof.md. All bounds apply to the same algorithms.

## Layout and two replies

Partition the $n$ true bits into consecutive components whose
sizes are the distinct nonzero binary powers in $n$, in decreasing
order. A singleton contributes one raw bit, always returned, no
Walsh state and no local query. On a component $s=2^t\ge2$,
let $b$ be the largest power of two at most $\min(t^4,s/2)$.
Put $M=s/b=2^p$ and $Q=2^b+1$. Group consecutive $b$ bits
into one ring digit $D(x)$ in $R=\mathbb Z/Q\mathbb Z$, for
$x\in\mathbb F_2^p$ in integer order. Each physical record is full.
The raw role stores just the original component bits. The Walsh
role stores one canonical $(b+1)$-bit residue for each
\[
 \widehat D(u)=\sum_{x\in\mathbb F_2^p}(-1)^{u\cdot x}D(x)
 \quad\text{in }R .
\]
The transform computation is charged in setup.md. The array
addresses, widths and all other public parameters are regenerated.

A public binary linear code $C=\{c(v):v\in\mathbb F_2^d\}$
is constructed below. Write $x\odot c$ for coordinatewise
multiplication, and define
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\mathrm{wt}(c(v))}.
\]
The raw role receives $r$ and sends the full records at $r+x$
for each distinct $x\in E$, ordered by integer $x$. The Walsh role
receives $y$. If $L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$ has
dimension less than $d$, it sends the empty reply. Otherwise it
sends all residues indexed by $L_y^\perp$ in binary reflected Gray order of the
coefficients in a canonical row-reduced basis. A zero-dimensional
code has $E=\varnothing$ and dimension test equality for every $y$.

The client uses a single pair of length-$w$ words, where $w$ is
the largest $p$ in the partition. At the target's component,
choose a shift word $a$ whose low $p$ bits give the target's record
address and whose other bits are zero. For a singleton choose
$a=0$. Send independently of the data a uniform $R_0\in\mathbb F_2^w$
to the raw role and $Y_0=R_0+a$ to the Walsh role. Each uses its
low $p$ bits on a component. Thus local $r+y=i$ is the target
record on its component, and gives a valid dummy full record
on every other ordinary component. Each complete received query
is separately uniform on the same domain for every target.
Since each role's preprocessing state and all its later behavior
are deterministic functions of its local inputs, this proves
perfect privacy of each complete one-server view.

On the target component $y\in E$ is equivalent to rank loss
in $L_y$. Then the raw role has sent $D(r+y)$. Otherwise $L_y$
has rank $d$ and $y+y\odot c(v)$ is in $E$ for every $v\ne0$,
by coordinatewise multiplication by the same $c(v)$.
These offsets give exactly the puncture of $i+L_y$.
Orthogonality over the odd ring gives
\[
 \sum_{x\in i+L_y}D(x)
   =2^{-(p-d)}\sum_{u\in L_y^\perp}(-1)^{u\cdot i}\widehat D(u).
\]
For each $x$, the signed sum has value $2^{p-d}$ if $x+i$
lies in $L_y$, and zero otherwise by pairing opposite signs.
The scale is invertible modulo $Q$. Subtract all puncture
values in the ring to get the canonical target digit and return
its relevant bit. The singleton is returned directly.
The two role replies concatenate components in public order.
The client knows all lengths from the public offset sets and
its own masks, so neither reply needs lengths or other headers.
Correctness holds for every database, target and mask.

## Uniform public code and its size

Take $d=\lfloor\xi p\rfloor$, by finding the largest integer
with $4^d3^p\le4^p$. All comparisons have $O(p)$ bits.
Build $p$ columns in $\mathbb F_2^d$ one at a time, starting with
an independent uniform column experiment. For a fixed nonzero
$v$ each code bit is fair and
\[
 \mathbb E A=(2^d-1)(3/2)^p.
\]
After a partial assignment, enumerate all $2^d$ possible next
columns and all nonzero $v$. For each candidate sum
$2^{z(v)}$, where $z(v)$ counts zero positions of $c(v)$
among the fixed columns including the candidate. The remaining
random columns multiply all such scores by the same factor
$(3/2)^{\text{remaining columns}}$. Use the least integer column
attaining the smallest score. Its conditional expectation
cannot exceed the preceding one. Thus
\[
 A\le(2^d-1)(3/2)^p\le M^\theta<M\quad(p\ge1).
\]
A deficient code would have a nonzero $v$ with $c(v)=0$,
whose summand alone is $M$, proving rank $d$. All code arithmetic
and loop indices have $O(p)$ bits. This elementary exhaustive
column evaluation takes $2^{2d}\operatorname{poly}(p)$ bit
operations. It is subleading since $2\xi<\theta$
(equivalently $3^3>2^4$).

## Joint cost accounting

The only data-dependent online accesses are to the two arrays.
A raw record costs exactly $b$ bit probes and a Walsh residue
costs $b+1$. A singleton costs one. Since $|E|\le A\le M^\theta$
and $2^{p-d}<2M^\theta$, each ordinary component has
\[
 T_s\le bM^\theta+(b+1)2M^\theta
       =O(s^\theta b^{1-\theta}).
\]
The geometric sum of distinct power sizes raised to any fixed
positive power is bounded by a constant times the largest
such power. Also $b\le(\log_2 n)^4$. So the stated direct
$T$ bound holds. Every probed bit is sent once and the two
queries use $2w=O(\log_2 n)$ bits, giving exact worst-case
$C=T+2w$ and the same asymptotic upper. No preprocessing or
external information is sent to the client.

Write $\ell=\lceil\log_2(n+1)\rceil$. The actors regenerate the
code and geometry for each component in their charged online
work. For each nonzero $v$, form $c(v)$ in polynomial bit
work, then Gray-scan its free-coordinate subcube with $O(\ell)$
operations per offset, including its explicit address in a
temporary list. Deduplicate via bucket-radix sorting. For
$p\ge4$ use chunks of $\lfloor p/4\rfloor$ bits and a
constant number of passes, allocating and initializing the
$2^{\lfloor p/4\rfloor}$ counters at each pass. For smaller
$p$ a fixed finite sort suffices. A pass costs
$O((A+2^{\lfloor p/4\rfloor})\ell)$, including counter widths,
prefix sums and all addresses. Tests and offset scans use
these sorted lists. Walsh roles find null-space bases by
binary elimination and Gray-scan the requested indices.
All reply residues are read by addressed contiguous transfers,
charging their full width in probes and their address length
and data length in bit work. When a field exceeds $\ell$ bits,
stream chunks of $\ell$ bits and a last short chunk, with a
charged address per chunk. This costs $O(b+\ell)$ in total.
Wide ring arithmetic can stream the same chunks with a
ripple carry and a constant number of correction passes. Addresses into component banks
and their base offsets can be formed by binary additions and
shifts since raw strides are $b$, and Walsh strides $b+1$.
At most $O(\ell+b)$ bit operations are used per scan or
transmitted residue, including the sign inner product and
ring addition or subtraction at the client.

For puncture subtraction, the client can enumerate the $2^d-1$
nonzero words and binary-search their offsets in the sorted
public list, with at most polynomial bit work in $\ell$ per
word. The puncture transfers and ring subtractions cost
$O(2^d(b+\ell))$, bounded by the ordinary scan cost since
$2^d\le M^\theta$. Apply the normalization by repeated
modular halving at most $p$ times, at $O(p(b+\ell))$
charged work. Halving an odd residue first adds the odd modulus. Offsets, answers, code arithmetic, bases,
counting, output and intermediate memory addresses are included.
The extra polynomial factors on $2^{2d}$, $2^d$, or constant
counts sum to $O(n^{2\xi}\operatorname{poly}(\ell))$ by
the geometric size sum. This is $o(n^\theta\ell)$.
For a component the scans and transfers cost
$O(M^\theta(\ell+b))$ bit operations. Its $b$-term is
$M^\theta b=s^\theta b^\xi\le s^\theta\ell^{4\xi}$,
and $4\xi<1$ because $3^2>2^3$. Its address term is
at most $s^\theta\ell$. Summing gives $O(n^\theta\ell)$.
Hence both total server work and client work are
$O(n^\theta\log_2 n)$. No offset list is persistent.

The raw role stores exactly $n$ bits. The Walsh role stores
$\sum_{s\ge2}(s+s/b)$ bits. For $s\ge\sqrt n$ and sufficiently large $n$ the choice
$b>(\log_2 s)^4/2$ gives $\sum s/b=O(n/(\log_2 n)^4)$
over those terms. Smaller distinct powers sum to $O(\sqrt n)$,
and each contributes $s/b\le s$. This proves the per-role and
aggregate state bounds without auxiliary keys or metadata.
For the preceding square-root record widths, the largest
component alone contributed at least $(n/2)/\sqrt{\log_2 n}$
extra Walsh bits beyond its true size. Thus the present
aggregate and maximum states are strictly smaller eventually.
Setup.md proves $P=O(n\log_2 n/\log_2\log_2 n)$ including
temporary table construction, all transfers and data copies.

## Relation to earlier work

Henzinger and Ragavan's finite-difference approach queries
nearby polynomial evaluations, and their modular-form
approach uses Fourier-sparse cone-delta functions.
Our parent punctured-flat proof instead uses raw punctures
and Walsh coefficients on a query annihilator. We reuse its
recovery identity, separate shared masks and packed transform
idea. The new layout enlarges the radix further and evaluates
each grouped Walsh factor on slices of the wide residues with
exact signed carries and modular correction. It stores only
one coefficient per frequency. This sharper state bound
comes with the
explicit factor $(\log_2 n)^{4\xi}$ in the direct probe
bound and the same structured probe growth index.
