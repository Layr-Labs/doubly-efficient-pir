# Indexed even-ball PIR under a power-of-two storage cap

We use saturated even Hamming balls with compactly indexed odd-ring Walsh
tables. At the same exact per-server budget as the previous wide
even-ball planner, this improves the asymptotic probe bound of its
unindexed single-block even-ball fallback. Write $L=\log_2 n$ and let $H$
be binary entropy at one quarter. We prove a ratio at most
$L^{-(1-H)/2+o(1)}$ against the best such single-block fallback with cell
width at most $\lceil L\rceil$. This comparison concerns that fallback
class. The leading polynomial probe growth index is unchanged.

The two-server quadratic-phase selector comes from Henzinger and
Ragavan. We use the fixed-ternary even-label geometry, deterministic
modulus $2^b+1$, and saturated multi-block plans of earlier submissions.
The chunked full-cube construction showed how to store the exceptional
residue in a compact chunk encoding. Here the chunk representation uses
a sorted list of exceptional indices with binary search. This supports
a width logarithmic in the log-sized dimension up to a square. A
vanishing relative increase over the nominal density pays for cutoff
rounding and chunk flags without increasing the storage cap. This
allows a much smaller word width than the previous unindexed even-ball
fallback at the same quantitative probe baseline.
[Quadratic-phase method, Section 6](https://arxiv.org/html/2611.11859v1)

## 1. Public layout and exact budget

For $n\ge2$ let $m_0=\lceil\log_2 n\rceil$. Define
$$
A(d,D)=\sum_{\substack{0\le j\le D\\ j\ {\rm even}}}\binom d j
$$
for dimensions $d\ge1$, summing only weights at most $d$, and take
$A(d,D)=0$ if $D<0$. Let $d_o$ be the least positive integer $d$
with $A(d,\lfloor d/2\rfloor-\lfloor\sqrt d\rfloor)\ge n$. It is
finite and $d_o=\log_2 n+O(1)$ by the elementary tail estimate in
Section 5. The public budget and parameters are
$$
m=\max\{d_o,m_0+2\lfloor\log_2 m_0\rfloor\},\quad
B=2^m,\quad h=\lceil\log_2(m+1)\rceil,\quad
b=4h^2+8,\quad M=2^{h-1}.
$$
The symbols $b$ and $M$ denote record width and chunk length. With
$\Delta=\min\{1/4,h/\lfloor\sqrt m\rfloor\}$, set
$$
p_0=n/B,\qquad p=(1+\Delta)p_0 .
$$
These rational parameters are computed by integer comparisons.
If $p\ge1/2$ or $N=\lfloor n/b\rfloor$ is zero, use the raw
protocol below. Otherwise, for $d$ from $d_{\min}=\max(1,\lfloor m/2\rfloor)$
through $m+1$, set $A_d=A(d,D_d)$ for the largest even
$D_d\in[0,d]$ such that $A(d,D_d)\le p2^{d-1}$. Set $A_d=0$ if
there is no such even cutoff. If none of these capacities exceeds $N$,
use the raw protocol. Otherwise start just below the first dimension
whose capacity exceeds $N$. Beginning with remainder $N$, process the
dimensions in descending order and take as many full blocks of capacity
$A_d>0$ as fit in the current remainder. Subtract the used capacity
before advancing to the next dimension. At $d_{\min}$ stop and leave
the unused input bits as a raw suffix. If there are no blocks, use the
raw protocol. Each block gets the next $A_d$ consecutive $b$-bit records
and uses all the even masks of weight at most $D_d$ as data labels, with
coordinate $d$ the least significant bit in their numeric order.

Use $t$ for the raw suffix bit count, and $t_0=\lceil t/2\rceil$ and
$t_1=\lfloor t/2\rfloor$ for its public split. A block of dimension $d$
contributes $2^{d-1}$ residues to each role's transform array. Let $V$ be
their total over selected blocks and $\nu=\lceil V/M\rceil$.
Section 3 gives exact persistent lengths $bV+\nu+t_j$ for roles
$j=0,1$, and aggregate $2(bV+\nu)+t$. For each block let
$k=D_d/2$ and $\kappa(d,k)=\sum_{i=0}^k\binom di$.
Let $Z$ be the sum of these $\kappa(d,k)$ over selected blocks.
The public probe upper count for this plan is
$$
\widehat T=2(b+1+h+h^2)Z+t.
$$
Use the coded plan only if $bV+\nu+t_0\le B$ and $\widehat T\le n$.
Otherwise use the raw protocol.

In the raw protocol there are no coded records and both queries are
empty. Role $j$ stores and returns its public half of the entire database,
using $t=n$. The total probes and communication are both $n$ and the
maximum state is at most $B$ since $B\ge n$. The client selects the bit
in the proper reply. The complete role views are constant for fixed
database and $n$, independent of the index. All planning and both tests
are deterministic and depend only on $n$. Our analysis proves eventual
selection of the coded plan.

## 2. Transform blocks and queries

Work separately for each block, using its width $w$, dimension $d$
and cutoff $D$. Every coded block has $w=b$. A record is its
little-endian integer in $[0,2^b)$. Use the ring $R_w=\mathbb Z/(2^w+1)\mathbb Z$ with canonical
representatives $0,\ldots,2^w$. The canonical reply and temporary buffer width is $w+1$ bits.
The ring modulus is odd and two has explicitly computable inverse
$(2^w+2)/2$. Addition, multiplication and reduction are ordinary integer
operations.

Write $E=\{x\in\mathbb F_2^d: |x|\text{ is even}\}$ and
$R=\{y\in\mathbb F_2^d:y_d=0\}$. For a binary vector $u$ let
$\overline u=u+u_d\mathbf 1$, where $\mathbf 1$ has all coordinates one.
Then $\overline u\in R$ and $\overline u\cdot x=u\cdot x$ for $x\in E$.
In numerical order on the first $d-1$ bits, an element of $E$ sets
its last bit to their parity and an element of $R$ sets it to zero.
This makes the dot product between the two sets the ordinary binary
dot product on the first $d-1$ bits. Write
$$
Q(x)=\sum_{1\le j\le \ell\le d}x_j x_\ell\pmod 2.
$$
On even vectors, expanding gives
$Q(x+i)+Q(x)+Q(i)=i\cdot x$. Also $Q(x)=|x|(|x|+1)/2\bmod2$.
Denote the ring value of the record at label $x$ by $f(x)$, and set
$f(x)=0$ at unused labels. Role $j\in\{0,1\}$ stores
$$
F_j(y)=\sum_{x\in E}f(x)(-1)^{jQ(x)+y\cdot x},\qquad y\in R,
$$
in numerical address order. Each role concatenates these arrays in the
public block order, encodes the resulting vector as in Section 3, and
appends its raw suffix interval. Public size and role determine the
layout. Setup retains no original database or temporary arrays.

The client computes the active block and label $i$ of its desired record
when the target lies in the coded database. It uses a fixed first label
as a dummy in every other block. If the target is in the raw tail, all
labels are dummy. In each block it draws $d-1$ fresh unbiased bits for
an independent uniform $r\in R$. Role 0 receives $r$ and role 1 receives
$r+\overline i$. Queries concatenate these words, one per block.
Each role enumerates all binary offsets $u$ with $|u|\le k$ in increasing
weight and then increasing numeric order. On local query $q$ it uses
Section 3 to decode and return the canonical word at $F_j(q+\overline u)$
for each offset. It also appends its entire raw interval in order. Each
bit read is charged, including any repeat. Queries and replies have public lengths.
There is exactly one message in each direction for each role, with no
server-to-server messages.

### Selector, perfect correctness and privacy

For each block choose $a_j\in R_w$ for $0\le j\le k$ so that
$$
h(v)=\sum_{j=0}^k a_j\binom vj,\qquad h(4\ell)=\mathbf1_{\ell=0}
\quad (0\le\ell\le k).
$$
The binomial inputs are integer coefficients reduced in the ring.
Taking row $r$ to the $r$-th forward difference at zero is a unit lower
triangular row operation. The $j$-th column is the evaluation of
the rational polynomial $x\mapsto\binom{4x}{j}$ of degree $j$
with leading coefficient $4^j/j!$. Its $r$-th difference is zero
for $r>j$ and $4^j$ for $r=j$. These are integer identities.
All diagonal values are units in the odd ring, so back substitution
solves the system for every $k$, including zero. The needed inverses
are powers of the explicit inverse of two. Define
$$
c_s=(-1)^s\sum_{j=s}^k a_j 2^{-j}\binom{d-s}{j-s}\quad(0\le s\le k).
$$
For binary $z$ one has
$h(|z|)=\sum_{|u|\le k} c_{|u|}(-1)^{u\cdot z}$.
Indeed $\binom{|z|}{j}$ is the elementary symmetric polynomial of degree
$j$ in the coordinate bits. Write each bit as
$(1-(-1)^{z_\ell})/2$ and expand. A given size-$s$ product of
characters occurs in exactly $\binom{d-s}{j-s}$ choices of the degree-$j$
support, with factor $(-1)^s 2^{-j}$.

In the active block the client computes
$$
\frac12\sum_{|u|\le k} c_{|u|}(-1)^{(r+\overline u)\cdot i}
\left(F_0(r+\overline u)+(-1)^{Q(i)}
                         F_1(r+\overline i+\overline u)\right).
$$
After expanding the two transforms, the coefficient of $f(x)$ is
$$
(-1)^{r\cdot(x+i)}
h(|x+i|)\frac{1+(-1)^{Q(x+i)}}2 .
$$
Here $\overline u$ and $u$ have the same dot product on even vectors,
and the phase identity applies since both labels are even. All populated
labels in the block have weight at most $D$. Thus $x+i$ has even weight
at most $2D=4k$. At an even weight $v$, the gate
$(1+(-1)^{Q(x+i)})/2$ is one exactly when $v$ is a multiple of four.
The interpolation then vanishes unless $v=0$. At zero the coefficient
is one, so the expression is the active record as a canonical residue.
The client outputs its requested bit. A raw target is read from the
prescribed position in the raw tail replies. The protocol is correct
on every input and every mask.

For a fixed database, either role's query is product uniform across
the public sequence of blocks. In each block its local query is either
the uniform mask or its translation by a fixed vector. The
preprocessing is deterministic and independent of the target.
The complete view including addresses, values, local operations and
replies is a deterministic function of that role's original state,
public size and role, and its own query. Its law is identical across
indices. All client randomness is fresh and there is no persistent
client state or private hint.

## 3. Chunk storage and charged reads

For each role, divide the concatenated list of $V$ canonical residues into
consecutive chunks of length $M$ and a last shorter chunk if necessary.
A chunk of length $s$ is stored in exactly $bs+1$ bits. Write
$\lambda=\lceil\log_2(s+1)\rceil\le h$ and let $r$ be the number of
exceptional entries, whose canonical residue is $2^b$.
A zero mode bit means $r=0$ and each residue is stored in place using
$b$ bits. A one mode bit means $r>0$. The first $rb$ bits after this
mode contain $r$ in a $\lambda$-bit field, then the sorted distinct
zero-based exceptional positions in $\lambda$-bit fields, then zero
padding. This fits since $(r+1)\lambda\le2rh\le rb$. The remaining
$(s-r)b$ bits store the ordinary entries in their original relative
order, each of width $b$. This representation needs no database-dependent
chunk boundaries or external metadata.

To retrieve local position $i$ in the chunk, read the mode bit. If it
is zero, read the $b$ bits at position $i$ after the mode, padded with a
high zero in the reply. If it is one, read $r$, and binary search the
sorted exception positions for the first one at least $i$. Keep a
half-open candidate interval and compare the middle value with $i$,
discarding the appropriate half. With $r$ keys, this reads at most
$\lceil\log_2(r+1)\rceil\le h$ keys. On equality return canonical
$2^b$. Otherwise let $a$ be the insertion rank, the number of exceptions
strictly below $i$. Read the ordinary word at zero-based word position
$r+i-a$ after the mode. A known count-only result of an empty suffix of
the search interval needs no further read. The maximum probes per lookup
are one mode bit, at most $h$ count bits, at most $h^2$ key bits, and at
most $b$ payload bits. This charges all repeated metadata reads.

A global residue position determines its chunk and local position by
splitting at bit $h-1$. The bit position of chunk $c$ is $c(bM+1)$
because earlier chunks are all full. Store its bit base in transient
memory during the lookup. Computing the base costs $O(m(h+\log_2 b))$
bit operations by schoolbook multiplication of binary integers of the
indicated lengths. Local field addresses use $O(h+\log_2 b)$ bits.
An indexed bit access or address addition is charged $O(m)$ bit work,
and binary search can compute its key offset and midpoint in
$O((h+\log_2 b)^2)$ work per key. With at most $h$ iterations this adds
$O(h^3)$ bit work. Since $h=O(\log_2(m+1))$, the whole lookup,
including canonical reply formatting, costs $O(mb)$ bit work. The raw
suffix interval is appended after the last chunk, with its offset and
length fixed from $n$ and role.

## 4. Uniform setup and online work

The planner is computed by Pascal tables and integer arithmetic on
$O(m)$-bit counts, including the dimension search, comparisons to
$p2^{d-1}$, block quotients, state and probe totals. This takes a fixed
polynomial in $m$ bit operations. The number of dimensions and block
copies is $O(m)$ on the eventual coded plan by Section 5. Implement the
block plan without enumerating copies during the cap test, storing
multiplicities and multiplying their candidate costs by exact integer
arithmetic. Any selected coded plan in the finite remaining range can
be absorbed into the absolute constants of the work bounds. All selected
states meet the exact budget.

Initialize a block by scanning the even inputs in numeric order and
using the next record when its weight qualifies, otherwise zero. Compute
the weight and quadratic sign using a scan of the label. Charge at most
$O(m)$ bit work per bit accessed, including initialization addresses.
The client can unrank a label in polynomial bit work from its record
number: choose each digit in numeric order by comparing the remaining
rank with the Pascal count of allowed even-weight completions for its
zero choice. This also identifies the public first label for a dummy
query. Each party can calculate block boundaries and reply offsets from
the same counts.

Use $d-1$ binary Walsh passes on each block as determined by the first
$d-1$ coordinates. Ring sums and differences on canonical words cost
$O(b)$ bit operations. In each pass, for every group of two halves,
copy and rewind the first half to a work tape. Read it together with
the second half and append sums to the output stream and differences to
another tape. Rewind and append the differences. Heads move by one bit
at a time and traversals add a constant factor. Binary loop counters for
sequential halves cost amortized constant per increment because a carry
into position $a$ occurs at most once per $2^a$ steps. These passes cost
$O(bd2^{d-1})$ per block across both roles.

The canonical block outputs can be streamed into chunks. Scan a chunk,
writing its exceptional positions and ordinary entries in separate
sequential workspace streams. Length counters and positions can be
maintained with $O(m)$ bit work per copied bit. Append the mode, count
and index list and their padding, and then its ordinary entries. This
produces the specified encoding by linear scans, including the part
where the flag reveals the absence of exceptions. Allocating exact
padding and producing the terminating raw suffix require at most
$O(m)$ bit work per written bit. Initialization, butterflies, chunk
construction and the output together therefore cost
$O(\operatorname{poly}(m)+m(bV+n))=O(n(\log_2 n)^3)$, using
$bV\le B=O(n(\log_2 n)^2)$ proved below. The raw alternative fits the
same bound.

In the coded plan, total communication is exactly
$$
C=2\sum_{\rm blocks}(d-1)+2(b+1)Z+t .
$$
Every offset of a fixed weight may be generated in increasing numeric
order by moving the lowest one with a zero above it, then moving its
lower ones to the lowest available positions. Testing the terminal
combination and generating the successor takes $O(m)$ bit work per
offset. Public block offsets and word addresses and lookup and reply
formatting cost $O(mb)$ per returned word. The raw suffix takes
$O(mt)$ bit work including indexing. Thus total server work is
$O(\operatorname{poly}(m)+mbZ+mt)$. The client computes coefficients
in polynomial bit work by Pascal binomial arithmetic, forward
differences and substitution, using ordinary schoolbook ring
arithmetic on $O(b)$-bit residues. It computes signs from the masks
and offsets, reads the appropriate canonical words, multiplies and
accumulates modulo the explicit odd integer, and parses the reply
bits with charged buffer accesses. At a word this costs at most
$O(mb+b^2)=O(mb)$ for large $m$. The client work is
$O(\operatorname{poly}(m)+mbZ+mt)$. In the raw plan it suffices to
parse the two fixed-order raw intervals and select the requested bit,
which fits the online bounds for its finite eventual exception range.

## 5. Quantitative tail, storage and probes

Write $L=\log_2 n$, let $H=H_2(1/4)$, and denote the Gaussian
density and survival function by $\phi$ and $\overline\Phi$. For sufficiently large $n$,
Set
$$
A_L=\sqrt{L/\ln L},\qquad
\overline\Phi(u_0)=p_0,\qquad
F(x)=xH_2\!\left(\frac14-\frac{u_0}{4\sqrt x}\right)
       -\frac12\log_2 x,\qquad F_0=F(m).
$$
These analytic quantities are for the estimates. The planner uses
only its integer operations.

We first record the even-weight tail estimate used for both plans.
For even $D$ write $u=2(d/2-D)/\sqrt d$. If $d=\Theta(L)$ and
$\sqrt{\ln L}\le u\le3\sqrt{\ln L}$, then uniformly
$$
\frac{A(d,D)}{2^{d-1}}
 =\overline\Phi(u)
   \left(1+O\left(\frac{(\ln L)^2}{L}+
                       \sqrt{\frac{\ln L}{L}}\right)\right).
\tag{1}
$$
For a weight $j$ write $v=2(d/2-j)/\sqrt d$. Stirling's bounds
and entropy expansion at one half in the window
$|v|\le5\sqrt{\ln L}$ give
$$
\frac{\binom dj}{2^{d-1}}=
 \frac{4}{\sqrt d}\phi(v)
 \left(1+O\left(\frac{(\ln L)^2}{L}\right)\right).
$$
The logarithmic exponent error there is $O(v^4/d)$, and
the prefactor error is $O((1+v^2)/d)$. Downward even weights have
mesh $4/\sqrt d$ in $v$. Since $\phi$ decreases for $v>0$,
the Gaussian sum starting at $u$ differs from its integral by
at most $(4/\sqrt d)\phi(u)$ before removing the far tail. The
standard normal tail bounds
$$
u\le \frac{\phi(u)}{\overline\Phi(u)}\le u+1/u\quad(u>0)
$$
follow from integration by parts with one remainder term, and
give the asserted relative mesh error. The excluded tail above
$5\sqrt{\ln L}$ is $O(L^{-25/2})$ for the even law by comparison
with twice the binomial tail and its exponential moment bound,
and the Gaussian tail obeys the same bound. This is negligible
relative to $\overline\Phi(u)$ on the stated range. The same
Stirling sum at bounded $u$ gives relative error $o(1)$, by
using a fixed window followed by a tail bound and then letting
that window grow. At the trial reference cutoff the normalized
even capacity therefore tends to $\overline\Phi(2)>0$. In
particular the reference search stops at $d_o=L+O(1)$. The
budget parameter then satisfies $m=L+2\log_2 L+O(1)$ and
$p_0=\Theta(L^{-2})$. The tail bounds also show
$u_0=(2+o(1))\sqrt{\ln L}$.

Now fix any dimension $d\in[d_{\min},m+1]$ with large $n$.
Since $p=(1+\Delta)p_0=\Theta(L^{-2})$, (1) at the near and
far endpoints of its range puts the cutoff $u_d=2(d/2-D_d)/\sqrt d$
and its next even neighbor in that range for large $L$.
The ratio of their Gaussian tails is $1+O(A_L^{-1})$, by the
mesh and the bound on the Gaussian logarithmic derivative above.
The exact maximal cutoff and (1) therefore show uniformly
$$
A_d=p\,2^{d-1}\bigl(1+O(A_L^{-1})\bigr),
\qquad
\ln\frac{\overline\Phi(u_d)}{p_0}
   =\ln(1+\Delta)+O(A_L^{-1}).
\tag{2}
$$
In particular the capacities are positive in the search interval,
and their adjacent ratios are $2+O(A_L^{-1})$. There is a first
capacity greater than $N\sim n/b$ by dimension $m+1$, and at
$d_{\min}$ the capacity is smaller than $N$. The largest
chosen dimension is the one immediately below this first greater
capacity. It is occupied and satisfies
$$
d_{\max}=m-\log_2 b+O(1)
\tag{3}
$$
by (2). Greedy division leaves less than $A_d$ records after each
dimension, hence there are only a bounded number of blocks per
dimension. At the end the suffix has
$$
t<b(A_{d_{\min}}+1)=O(bL^{-2}2^{m/2}+b).
\tag{4}
$$
In particular $t=n^{1/2+o(1)}$ as an upper bound.

Each block has payload $bA_d$ and $b2^{d-1}$ bits of state before
counting flags. From (2), for some fixed $c>0$ and all large $n$,
the sum of those latter bits is at most $n/[p(1-c/A_L)]$. The flags satisfy
$\nu\le V/M+1$, where $M$ has order $m$. Thus the exact state
including the raw suffix is bounded above by
$$
\frac{n\bigl(1+1/(bM)\bigr)}{p(1-c/A_L)}+1+t_0 .
$$
Eventually $\Delta=\Theta((\log_2 L)/\sqrt L)$ and
$\Delta A_L=\Theta(\sqrt{\ln L})$ diverges. Also $t+1=o(B\Delta)$
by (4). Inserting $p=(1+\Delta)n/B$ shows the displayed state
bound is at most $B(1-\Delta/2)+o(B\Delta)$, hence is below
$B$ for all sufficiently large $n$. At all smaller $n$ the
public cap test and raw fallback enforce the same exact cap.

For coded probes the Gaussian logarithmic derivative is at least
a constant times $\sqrt{\ln L}$ on the segment between $u_d$
and $u_0$. Equation (2) gives
$$
|u_d-u_0|\sqrt d
 =O(\Delta A_L+1)=O(\sqrt{\ln L}).
\tag{5}
$$
At $k=D_d/2=d/4-u_d\sqrt d/4$, binary entropy has bounded derivative
in a fixed neighborhood of one quarter. Stirling and the ratio
bound on lower layers give
$$
\log_2\kappa(d,k)
 =F(d)+O(\sqrt{\ln L}).
\tag{6}
$$
The layer ratio going down from $k$ is at most a fixed constant
below one, so replacing the final layer by the entire ball changes
this logarithm by at most an absolute constant. Differentiating
$F(x)$ at fixed $n$ shows uniformly for $m/2-O(1)\le x\le m+1$
that $F'(x)=H+O(u_0/\sqrt m+1/m)$. In particular $F'(x)\ge H/2$
eventually. Bounded multiplicities and a geometric sum now give
$Z\le 2^{F(d_{\max})+O(\sqrt{\ln L})}$. Using (3) and the
derivative estimate gives
$$
F(d_{\max})=F_0-H\log_2 b+O(1).
$$
The raw suffix (4) is negligible relative to $2^{F_0}$:
Taylor at one quarter gives $F_0=HL-O(\sqrt{L\ln L}+\log_2 L)$
and $H>1/2$. It follows that the public probe bound satisfies
$$
\widehat T
 \le 2^{F_0+(1-H)\log_2 b+O(\sqrt{\ln L})}
 = 2^{F_0}L^{o(1)}.
\tag{7}
$$
It is eventually below $n$, so both public tests select the coded
plan. Equation (7) bounds the actual worst-case probes as well.
It also bounds communication after absorbing the polynomial-size
queries, and multiplying by $O(m)$ plus $\operatorname{poly}(m)$
gives the server and client bit work. The setup and state bounds
from Sections 1 and 4 hold jointly. All quantitative estimates
above are for this same protocol and public parameters.

## 6. Comparison with unindexed single-block fallback

Consider the previous fallback class with one even-domain block of
dimension $d$, fixed unindexed $w$-bit cells, and $w-1$ input bits per
record for integer $2\le w\le m_0$. Pad the last record with zeros.
It uses the first $\lceil n/(w-1)\rceil$ eligible labels in increasing
weight and its smallest sufficient even cutoff $D$. Its state is
$w2^{d-1}\le B$ and its total read count in this template is
$T_{\rm old}=2w\kappa(d,D/2)$. For any feasible such choice, put
$$
Q=\frac{\lceil n/(w-1)\rceil}{2^{d-1}},\qquad W=2^{m+1-d}.
$$
Here $w\le W$ by the cap, $Q\ge p_0 W/(w-1)$, and
$d=L+O(\log_2 L)$ uniformly, using its capacity for the lower
bound and the state cap for the upper bound.

If $Q\ge L^{-1}$, the cutoff cannot be below the even weight
whose normalized $u$ equals $\sqrt{3\ln L}+O(L^{-1/2})$:
by (1) that weight's capacity fraction is $o(L^{-1})$.
Its half-cutoff gives a lower bound on the probe radius. Stirling,
$u_0\sim2\sqrt{\ln L}$, and $\sqrt{3}<2$ give
$\log_2 T_{\rm old}\ge F_0+\Omega(\sqrt{L\ln L})$ uniformly in
this case. Indeed the shrinkage of $u$ increases the entropy
exponent by $\Omega(\sqrt{L\ln L})$ on dimensions
$d=L+O(\log_2 L)$, whereas replacing $F(d)$ by $F_0$ changes
only $O(\log_2 L)$.

For $Q<L^{-1}$ let $\overline\Phi(u_Q)=Q$. At the minimal
sufficient cutoff, (1) and its adjacent-layer bound give
$u=2(d/2-D)/\sqrt d=u_Q+O(L^{-1/2})$. This uses the same
relative cutoff rounding $O(A_L^{-1})$ as (2), and a lower
bound of order $\sqrt{\ln L}$ on the magnitude of the Gaussian
logarithmic derivative on the whole relevant interval.
Here $u_Q\le u_0$ and both have order $\sqrt{\ln L}$. The
upper bound $O(\sqrt{\ln L})$ on that logarithmic derivative
gives $u_0-u_Q\ge c\ln(Q/p_0)/\sqrt{\ln L}$ with an absolute
$c>0$. The resulting increase in the binomial entropy exponent
at radius $D/2$ is at least $c' A_L\ln(Q/p_0)-O(1)$ for an
absolute $c'>0$, since $H_2'$ remains bounded below by a
positive constant near one quarter. Stirling and the derivative
bound for $F$ then give
$$
\log_2 T_{\rm old}
 \ge F_0+\log_2 w-H\log_2 W+c'A_L\ln(W/(w-1))-O(1).
$$
The constant shift from $m-d=\log_2 W-1$ is absorbed in $O(1)$.
All remainders are uniform because $|d-m|=O(\log_2 L)$.
Writing $\log_2 w-H\log_2 W=(1-H)\log_2 w-H\log_2(W/w)$,
the negative term is absorbed by part of the positive
$A_L\ln(W/(w-1))$ term. The latter logarithm is at least
$\ln(w/(w-1))\ge 1/w$. Thus for some fixed $c''>0$,
$$
\log_2 T_{\rm old}
 \ge F_0+(1-H)\log_2 w+c''A_L/w-O(1)
 \ge F_0+(1-H)\log_2 A_L-O(1).
$$
The second inequality follows by writing $w=A_L x$ and noting
that $(1-H)\log_2 x+c''/x$ is bounded below for $x>0$.
Together the two $Q$ ranges give this lower bound for every
funded fallback in the class. Since $b=\Theta((\log_2 L)^2)$,
equation (7) gives the claimed upper ratio
$L^{-(1-H)/2+o(1)}$ to their minimum. No lower bound on other
weighted, grouped, or prefix proposals is needed for this comparison.

## 7. Exact declared envelopes

Let
$$
a=\frac{7520430552529828574906441356056916836440843379523818538573180567}
        {9269854968101831272075969142328821118659846194446517878133936074}.
$$
Put $a=A/B$ for the numerator and denominator displayed above.
The entropy identity is $H=2-3\ln 3/(4\ln 2)$.
We use denominator $Q=10^{140}$ for two exact logarithm bounds.
For $d\in\{2,3\}$ let
$$
J_d=\sum_{j=0}^{255}
    \left\lfloor\frac{2Q}{(2j+1)d^{\,2j+1}}\right\rfloor .
$$
The series comes from integrating $2\sum_{j\ge0}t^{2j}$ from zero
to $1/d$. It sums to $\ln((d+1)/(d-1))$ before integer rounding
and truncation. This gives $J_2/Q<\ln 3$. For $d=3$, the discarded
tail is at most $2/(513(1-3^{-2})3^{513})<1/Q$. The last inequality
follows even from $3^{513}>10^{153}$, using $3^{10}>10^3$.
The 256 floor operations cost less than another $256/Q$.
Consequently $\ln 2<(J_3+257)/Q$.

The integer sums and the cross-product difference evaluate to
the following exact values.

~~~~text
J_3 = 69314718055994530941723212145817656807550013436025525412068000949339362196969471560586332699641868754200148102057068573368552023575813055628
J_2 = 109861228866810969139524523692252570464749055782274945173469433363749429321860896687361575481373208878797002906595786574236800422593051981994
3 B J_2 − 4 (2 B − A) (J_3 + 257) =
66652945558790442014129320744308192088587368260239559147270904043841817137928
~~~~

Here is a reproducible integer recurrence for the sums and cross
product. At the start of term $j$, the variable `power` equals
$d^{2j+1}$, so each update adds precisely the stated floor.

~~~~python
A = 7520430552529828574906441356056916836440843379523818538573180567
B = 9269854968101831272075969142328821118659846194446517878133936074
Q = 10**140

def rounded_log(d):
    total, power = 0, d
    for j in range(256):
        total += (2*Q) // ((2*j+1)*power)
        power *= d*d
    return total

J_2, J_3 = rounded_log(2), rounded_log(3)
print(J_3)
print(J_2)
print(3*B*J_2 - 4*(2*B-A)*(J_3+257))
~~~~

The displayed difference is positive and $2B-A>0$. Therefore
$3B\ln3>4(2B-A)\ln2$, proving $H<a$ by the entropy identity.
This calculation uses integer constants and bounds on the
discarded series terms.

For this fixed $a>H$, $n^{a-H}/(\log_2 n)^j$ tends to infinity for every fixed real $j$. Indeed its base-two logarithm is $(a-H)\log_2 n-j\log_2\log_2 n$, which tends to infinity. Consequently Sections 4 and 5 imply the following structured envelopes with the same exact rational growth index as the earlier cone submissions.

| Resource | Declared Big-O envelope | Growth index |
| --- | --- | --- |
| $T$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $S$ | $n(\log_2 n)^2$ | $1$ |
| $C$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $P$ | $n(\log_2 n)^3$ | $1$ |
| $U$ | $n^a(\log_2 n)^{-127}$ | $a$ |
| $L$ | $n^a(\log_2 n)^{-127}$ | $a$ |

The negative logarithmic powers in the rational envelopes follow solely from the strict exponent margin. Sections 4 and 5 give the direct estimates at $H$. The displayed envelopes satisfy all joint budgets because $a<9/10$ by the given ratio, and the stated storage and setup powers satisfy the remaining caps. The probe bound grows with $n$ and we claim no constant-probe milestone.
