# Packed even-ball PIR with public density control

We group database bits into records over the explicitly specified odd ring
$\mathbb Z/(2^b+1)\mathbb Z$ and divide the records among fully populated even Hamming
balls. We choose their density using the size of the ternary even-ball
predecessor's table. This preserves that predecessor as a finite-size option.
For all sufficiently large input sizes, the new option uses an asymptotic
fraction $2/3$ of the predecessor's per-server storage, and its exact probe
count is smaller by a factor $2^{-\Omega(\sqrt{\log_2 n})}$. Both protocols use
linear state and have the same leading probe growth index.

Henzinger and Ragavan's quadratic-phase Fourier selector supplies the
reconstruction geometry. The earlier fixed-ternary even-ball submission
restricts data labels to even weights and uses bit records. The full-cube
odd-ring submission specifies the modulus $2^b+1$ and accounts for
deterministic Walsh setup. We combine these ingredients with a public cutoff
defined by a ratio of densities, a descending decomposition into saturated
balls, and padding only a short raw tail. The comparison concerns the
single-ball linear-state predecessor. The earlier planner with an
$O(n(\log_2 n)^2)$ state allowance offers a stronger probe bound in a separate
storage regime. [Quadratic-phase method, Section 6](https://arxiv.org/html/2611.11859v1)

## 1. Public plans

All definitions below apply for integer $n\ge2$. Let
$m=\lceil\log_2 n\rceil$ and $b=\lceil\log_2(m+1)\rceil$.
For each dimension $d\ge1$ and cutoff $u$ define
$$
A(d,u)=\sum_{\substack{0\le j\le u\\j\ {\rm even}}}\binom dj,
$$
with the sum over weights at most $d$ and value zero for $u<0$.

The **reference plan** is the ternary even-ball predecessor. Choose the
least $d_o$ for which
$A(d_o,\lfloor d_o/2\rfloor-\lfloor\sqrt{d_o}\rfloor)\ge n$,
and the least nonnegative even $D_o$ with $A(d_o,D_o)\ge n$.
There is one block of dimension $d_o$, with one bit per record in the
first $n$ even masks in increasing weight and then increasing numeric
mask order. The numeric order in this proof treats coordinate $d$ as the
least significant bit of a full mask. Thus all nonzero data labels have weight at most $D_o$.
This plan has zero raw tail. Put
$$
q_n=\frac{n}{2^{d_o-1}},\qquad p_n=\frac34 q_n .
$$
There is an absolute compact interval inside $(0,1/2)$ containing
all sufficiently large $q_n$ by Section 5. The search and counts are
integer operations for every input size.

The **packed plan** has $N=\lfloor n/b\rfloor$ consecutive $b$-bit records,
with raw tail $t=n-bN<b$. A positive capacity at dimension $d$ is defined
by the largest even cutoff $D_d\in[0,d]$ with
$A(d,D_d)\le p_n 2^{d-1}$. Write $A_d=A(d,D_d)$ if one exists,
and $A_d=0$ otherwise. The comparison uses exact rational arithmetic.
Compute dimensions up through the first one with $A_d>N$. In descending
dimension order, use as many full blocks of capacity $A_d>0$ as fit in the
remaining record count, subtracting their capacities from it. At the
smallest dimension with positive capacity the threshold is at least one
and less than two, so the capacity there is exactly one. Thus all $N$
records are assigned to blocks. Within a block, the labels are all even
masks of weight at most $D_d$ in increasing numeric mask order.
Dimension, copies and record order determine the boundaries with no
database-dependent headers. Each domain uses all such labels.
The bounds below show the dimension search stops in $O(\log_2 n)$ dimensions
and uses only a bounded number of blocks at each dimension.

For either plan, a block of dimension $d$ with public cutoff $D$
uses $k=D/2$ and
$$
B(d,k)=\sum_{j=0}^{k}\binom dj .
$$
A block of width $w$ has state $ (w+1)2^{d-1}$ bits per role and
uses $2(w+1)B(d,k)$ probes across both roles. These are exact counts
from Section 2. In the reference plan $w=1$ and in the packed plan
$w=b$. The packed plan splits the raw tail into two public intervals,
of lengths $\lceil t/2\rceil$ and $\lfloor t/2\rfloor$, gives one to each
server and adds $t$ to total probes. Both intervals are always returned.
The public planner selects the packed plan when its exact maximum state
and total probe counts are both at most the reference counts. Otherwise
it selects the reference plan. Section 5 shows that the packed plan is
selected for every sufficiently large $n$.

## 2. Blocks, setup and messages

Work separately for each block, using its width $w$, dimension $d$
and cutoff $D$. A record is its little-endian integer in
$[0,2^w)$. Use the ring $R_w=\mathbb Z/(2^w+1)\mathbb Z$ with canonical
representatives $0,\ldots,2^w$, each stored in exactly $w+1$ bits.
The ring modulus is odd and two has explicitly computable inverse
$(2^w+2)/2$. Addition, multiplication and reduction are ordinary integer
operations. In the reference plan, $R_1=\mathbb F_3$.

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
in numerical address order. State concatenates these arrays in the
public block order and then the role's raw tail interval. Public size
and role determine every offset. Setup retains no original database or
temporary arrays.

The client computes the active block and label $i$ of its desired record
when the target lies in the coded database. It uses a fixed first label
as a dummy in every other block. If the target is in the raw tail, all
labels are dummy. In each block it draws $d-1$ fresh unbiased bits for
an independent uniform $r\in R$. Role 0 receives $r$ and role 1 receives
$r+\overline i$. Queries concatenate these words, one per block.
Each role enumerates all binary offsets $u$ with $|u|\le k$ in increasing
weight and then increasing numeric order. On local query $q$ it reads
and returns the full canonical word at $F_j(q+\overline u)$ for each
offset. It also appends its entire raw interval in order. Each bit read
is charged, including any repeat. Queries and replies have public lengths.
There is exactly one message in each direction for each role, with no
server-to-server messages.

## 3. Selector, perfect correctness and privacy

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

## 4. Uniform bit work

All dimensions and counts used below have $O(m)$ bits. Section 5 shows
that dimensions through the stop conditions are $O(m)$, that the
total coded-state lengths are $O(n)$, and that each dimension is used
a bounded number of times. The reference and packed public plans,
Pascal tables, exact capacity quotients, block layouts, cutoffs and
exact counts are computed using a fixed polynomial in $m$ bit
operations. The client locates the active block by its record ranges.
To unrank a numeric mask, try each prefix bit in most-significant-first
numeric order. Pascal counts of the completions having the permitted
total weight and parity give the zero-choice rank range. Subtract that
count if taking the one choice. This also handles a reference label
after first choosing its weight by cumulative counts. All these
computations use a fixed polynomial in $m$ bit work. The reference
plan can initialize the transform input to zero and then enumerate the
first $n$ eligible labels in the weight-then-numeric order. For a fixed
weight, a successor is found by scanning for the lowest one with a zero
immediately above it, moving that one up, and placing the ones below it
in their lowest positions. At the last combination, advance to the next
even weight. This takes $O(m)$ bit work per mask. For each emitted label,
compute and write the two initial signed residues at the corresponding
first-$d-1$-bit address. These writes and all associated address handling
cost $O(m)$ per bit and the reference record width is one.

For the packed plan, generate the transform input by scanning all
even vectors in order of the numerical value of their first $d-1$ bits.
This is the full-mask numeric order because coordinate $d$ is least
significant and is determined by parity. For each address, its weight and phase
can be computed in $O(m)$ bit operations by a bit scan. Copy the next
record exactly when the weight qualifies, and otherwise write zero.
Negate the initialized residue for role 1 if $Q(x)=1$. With indexing
cost $O(m)$ per accessed bit, initialization and copying take
$O((w+1)2^{d-1}m)$ work per packed block.

Calculate the two binary Walsh transforms by $d-1$ butterfly passes
of residue additions and subtractions. Each such ring operation
costs $O(w+1)$ bit operations by binary add/subtract, comparison and
one modular correction. A pass can stream every group of two equal
halves sequentially. Copy its first half to a temporary tape, rewind,
read it in parallel with the second half and append the sums to the
output and the differences to another temporary tape. After each
group rewind and append the differences. The half-length counters can
be binary counters with amortized constant bit work per increment using
the sum of carry counts. Rewinds and tape traversals cost at most a
constant number of additional traversals of the same data lengths.
Thus each pass costs $O((w+1)2^{d-1})$ bit operations. This accounting
uses only sequential tape access for the butterflies, and indexed
input or initialization accesses have already been charged. Copying
the raw tail and handling public parameters fit the same overall bound.
Since the sum of word lengths of the coded arrays is $O(n)$ and
standalone public computations are polynomial in $m$, the total
setup cost is $P(n)=O(n\log_2 n)$.

There are $O(m)$ blocks and query length $O(m^2)$. An offset successor
in a fixed weight can be generated by a scan of $O(m)$ bits, and
address arithmetic for a block base, position and word costs at most
$O(m^2)$ bit operations per output word. Reading and emitting an entire
word including the address actions costs at most $O(m^2)$ since
$w=O(m)$. For the client, each interpolating system is polynomial in
$m$, including Pascal computation, fixed-width input tables and ring
operations. At each offset in the active block the sign, coefficient
arithmetic and reply buffer indexing can be done with $O(m^2)$ bit
operations. Reading and parsing all reply bits costs at most $O(m)$
per bit, including address costs. The raw tail has length below $b$.
Uniformly in both choices the resulting bounds are
$C(n)=O(T(n)+m^2)$ and
$U(n),L(n)=O(\operatorname{poly}(m)+m^2 T(n))$.

## 5. Linear storage and probe comparison

Let $H=H_2(1/4)$, where $H_2$ is binary entropy. Write
$\overline\Phi(z)=\int_z^\infty e^{-x^2/2}/\sqrt{2\pi}\,dx$.
For increasing dimension and even cutoffs with bounded
$z=2(d/2-D)/\sqrt d$, we use the uniform approximation
$$
\frac{A(d,D)}{2^{d-1}}=\overline\Phi(z)+o(1).
\tag{1}
$$
Here is a derivation. At weight $j$ with
$v=2(d/2-j)/\sqrt d$ in any fixed compact interval, Stirling's bounds
and Taylor expansion of $H_2$ at one half give
$\binom dj/2^{d-1}=(4/\sqrt d)e^{-v^2/2}/\sqrt{2\pi}\,(1+O(1/d))$
uniformly, with a constant depending on the interval. The even-weight
values are spaced by $4/\sqrt d$. Their sum over a fixed bounded
range of $v$ is a Riemann sum with uniform convergence in the lower
endpoint. The omitted tail $v>M$ is bounded by twice the ordinary
binomial tail, which is at most $2e^{-M^2/2}$ by the exponential
moment bound for independent fair bits. Taking $M$ arbitrarily large
proves (1). Each normalized even layer is also $O(d^{-1/2})$
uniformly in its weight, by the central binomial upper bound.

At the reference search cutoff
$\lfloor d/2\rfloor-\lfloor\sqrt d\rfloor$ the largest even weight
below it has $z=2+O(d^{-1/2})$. Its normalized capacity therefore
tends to $p_*=\overline\Phi(2)\in(0,1/2)$. This proves termination
and $d_o=\log_2 n+O(1)$. By minimality, the trial dimension $d_o-1$
has capacity less than $n$ for large $n$. The normalized density
$q_n=n/2^{d_o-1}$ therefore satisfies
$p_*/2-o(1)\le q_n\le p_*+o(1)$. In particular $q_n$ and $p_n$
are bounded above and below by positive constants strictly below
one half. Minimality of $D_o$ and the layer bound yield
$A(d_o,D_o)/2^{d_o-1}=q_n+O(d_o^{-1/2})$.

For the packed plan, the maximal cutoff and the layer bound similarly
give
$$
A_d/2^{d-1}=p_n+O(d^{-1/2})
\tag{2}
$$
uniformly in $n$ sufficiently large and $d$ tending to infinity.
Indeed both adjacent cutoffs exist for large $d$, since the target
density is bounded away from both zero and one. This proves the
claimed search bounds for the packed plan. In large dimensions the
capacities satisfy $A_{d+1}/A_d=2+O(d^{-1/2})$ uniformly, so the
maximal populated dimension $d_{\max}=\log_2 N+O(1)$ and the
number of blocks per dimension is bounded. More explicitly, after the
greedy stage at $d+1$, the remainder is below $A_{d+1}$ whenever
$A_{d+1}>0$. When both capacities are positive, the count of blocks
at $d$ is at most $A_{d+1}/A_d$, which is bounded for large $d$.
At the finitely many small dimensions, the remainder entering those
dimensions is bounded by the capacity of the next large dimension
at a fixed threshold. For the finitely many remaining sizes $n$,
the stop and multiplicity bounds follow by enlarging the constants.
The largest occupied dimension is the dimension immediately preceding
the stop for large $n$, since that dimension has positive capacity
at most $N$ and the planner starts with remainder $N$ there.

The ratio of a block's per-role state to its payload bits is
$(1+1/b)/(A_d/2^{d-1})$. Using (2), this is $1/p_n+o(1)$
uniformly for all selected blocks of dimension at least
$\lfloor d_{\max}/2\rfloor$. The blocks at smaller dimensions carry
$O(b\,2^{d_{\max}/2})=o(n)$ payload and have $O(b\,2^{d_{\max}/2})$
state, by the bounded multiplicities. The raw tail uses at most $b$
bits across both roles. The packed state is therefore
$S_j=(1/p_n+o(1))n$ for each role. The reference state is
$S_o=2^{d_o}=2n/q_n$. Since $p_n=3q_n/4$, each packed role uses
$(2/3+o(1))S_o$, and the aggregate is the sum of these two lengths.
The comparison uses fixed deterministic state lengths.

For probes, define $z_o=2(d_o/2-D_o)/\sqrt{d_o}$ and let
$z_n$ be the unique real with $\overline\Phi(z_n)=p_n$.
The reference cutoffs have bounded positive $z_o$ and the packed
cutoffs for large $d$ have bounded positive
$z_d=2(d/2-D_d)/\sqrt d$. This follows from the compact density
interval, by testing cutoffs at the ends of a sufficiently large
compact $z$-interval in (1) and using the monotonicity of the
counts. The strict monotonicity of $\overline\Phi$ on the compact
interval and (1), (2) give
$$
\overline\Phi(z_o)=q_n+o(1),\qquad z_d=z_n+o(1).
$$
The second convergence is uniform in $n$ large and all large $d$.
The difference $q_n-p_n=q_n/4$ is bounded below. Since the
derivative of $\overline\Phi$ is bounded in magnitude, there is
an absolute $\eta>0$ such that $z_n\ge z_o+2\eta$ for all
sufficiently large $n$. In particular all packed cutoffs of
dimension at least $d_{\max}/2$ satisfy $z_d\ge z_o+\eta$ there.

Uniformly at such compact values of $z$, put
$k=D/2=d/4-z\sqrt d/4$. Stirling and Taylor expansion at one
quarter give
$$
B(d,k)=\Theta\!\left(
d^{-1/2}2^{Hd-(\log_2 3)z\sqrt d/4}\right).
\tag{3}
$$
Indeed the second-order and rounding terms in the exponent are
bounded, and the cumulative ball count is within a constant factor
of its final layer, since the ratios of successive layers going
down from $k$ are at most a fixed constant below one.
For the packed high dimensions, use $z_o+\eta$ in the upper
bound in (3). The sum is bounded by a constant times its upper bound
at $d_{\max}$. For $d\ge d_{\max}/2$ the square-root difference is
at most $O((d_{\max}-d)/\sqrt{d_{\max}})$, and the bounded coefficient
of that difference can be absorbed by the geometric factor
$2^{-H(d_{\max}-d)}$. The polynomial prefactor is then uniformly
within a constant factor of its value at $d_{\max}$.
The remaining lower dimensions have total ball counts
$O(2^{H d_{\max}/2})$ up to a fixed constant because all large
cutoffs are at most $d/2$. This is negligible compared with the
high-dimension bound. The raw tail is also negligible.

The reference exact count is $T_o=4B(d_o,D_o/2)$. Since
$d_{\max}=\log_2(n/b)+O(1)$ and $d_o=\log_2 n+O(1)$,
the preceding upper bound, (3) for the reference, and the
$b+1$ bit cost per packed residue give
$$
\frac{T_{\rm packed}}{T_o}
=O\!\left(b^{1-H}2^{-(\log_2 3)\eta\sqrt{\log_2 n}/4}\right).
\tag{4}
$$
This is at most $2^{-c_1\sqrt{\log_2 n}}$ for some fixed $c_1>0$ eventually.
In the exponent, replacing either dimension's square root by
$\sqrt{\log_2 n}$ changes the term by $o(1)$, since
$\log_2 b=O(\log_2\log_2 n)$ and the $z$ values are bounded.
This proves eventual selection of the packed protocol. At every
smaller $n$ the planner ensures storage and probes do not exceed
the reference. The reference dimensions and (3) also give
$T_o=O(n^H 2^{-c\sqrt{\log_2 n}})$ for a fixed $c>0$,
so the chosen protocol has this direct upper bound as well. The bounds in
Section 4 give the same order for $C$, and at most a fixed power of
$\log_2 n$ times that order for $U$ and $L$.



## 6. Exact declared envelopes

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
| $S$ | $n$ | $1$ |
| $C$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $P$ | $n\log_2 n$ | $1$ |
| $U$ | $n^a(\log_2 n)^{-127}$ | $a$ |
| $L$ | $n^a(\log_2 n)^{-127}$ | $a$ |

The negative logarithmic powers in the rational envelopes follow solely from the strict exponent margin. Sections 4 and 5 give the direct estimates at $H$. The displayed envelopes satisfy all joint budgets because $a<9/10$ by the given ratio, and the storage and setup bounds have the stated linear growth indices. The probe bound grows with $n$ and we claim no constant-probe milestone.
