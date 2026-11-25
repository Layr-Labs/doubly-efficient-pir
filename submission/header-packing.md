## 8. Packing Walsh replies in a constant number of tables

The protocol in Sections 1–7 is the base scheme. This
refinement uses the same code, raw table, mask pair and
reconstruction formula. It changes the representation of
the Walsh table and the order in which each requested
coefficient is returned. Write $R=2^{m-d}$ for the number
of residues in a nonempty Walsh reply.

Let $s=2\lfloor m/4\rfloor$ and $u=s/2$. Choose two
disjoint header sets of $s$ coordinates each, the first
and next $s$ in coordinate order. The body of a header
is all other coordinates. Let $M=\binom{m-s}{2}$ and
$t=\lceil\log_2 M\rceil$ when $M\ge2$. Use the base
scheme unchanged at any sizes with $M<2$, $u=0$,
$t>u$ or $m-d<2$. Every sufficiently large $m$
passes these tests.

For the other sizes use a public copy of
$\mathbb F_{2^u}$, with the polynomial basis given by
the lexicographically first monic irreducible binary
polynomial of degree $u$. Interpret a header value as
two field elements $(a,b)$ by splitting its bits into
two length-$u$ words. Take the first $t$ coordinates of
their product, interpret them as a binary integer, and
reduce that integer modulo $M$. The result selects an
unordered pair of body coordinates from their public
lexicographic list. This pair depends only on the header
value and the size. Apply the same rule to either header
using its designated body coordinates.

In addition to the base two-bit Walsh table, server 1
stores one packed table for each header set. For a fixed
header value, group body addresses into four-element
blocks which vary the two selected coordinates only.
In each block write the four residues as the base-three
digits of an unsigned integer, in increasing order of
their two-coordinate address from least significant to
most significant. Store the integer in seven bits,
since $3^4=81$. Each header value has the same number
$2^{m-s-2}$ of blocks. Within the header's region,
order these blocks by the binary word on the remaining
body coordinates. Order the header regions by the
binary header value. Each packed table has exactly
$7\cdot2^{m-2}$ bits.

Use extra packed regions for **small zero sets**,
namely queries $y$ with fewer than $m/32$ zeros.
Allocate one region of $7R/4$ bits per such $y$ in
order of zero set size and then lexicographic order.
For $y\notin E$ store the $R$ residues of its
$L_y^\perp$ in base nullspace order, with four trits
per seven-bit block. For $y\in E$ initialize the
same-size region to zeros. Those regions are
never needed for a read. The location of a region
is computed from the binomial rank of the query's
zero set among the designated sizes and needs no
stored directory.

## 9. Query execution and uniform savings

Server 0 answers exactly as in the base scheme. Server 1
performs the same membership test and sends the same
length-zero reply if $y\in E$. At a nonmember with a small
zero set, it returns the complete prepacked region.
For any other nonmember, select the first header whose
body contains at least half of the zeros of $y$. At
least one qualifies because the headers are disjoint.

Process the possible binary header values in order.
For each, solve the linear equations for $L_y^\perp$
with those header coordinates fixed. Skip infeasible
values. If the header's pair of packing coordinates
is contained in the zero coordinates of $y$, both
unit coordinate vectors lie in $L_y^\perp$. The
solutions with the fixed header are therefore a
union of complete four-element blocks in the packed
table. Find a representative of each block by
solving the same system with the two packing bits
set to zero. Use binary free-variable order from
canonical elimination to enumerate the representatives.
Read and return the associated seven-bit packed blocks.
Otherwise enumerate the solutions in the corresponding
canonical free-variable order and return both bits of
each residue from the base Walsh table. In either case
the client, knowing $y$, reproduces the lists,
unpacks the blocks and accumulates the same signed
sum of all $R$ residues as in Section 3. It then
uses the same raw subtraction. Correctness and
complete view privacy remain exact: all changes
to a role's execution are deterministic from its
own query, the public size and local setup state.

For completeness, the header product distributes
the chosen pairs across any such set of header values.
The projection of $L_y^\perp$ onto the $s$ header
coordinates is a linear subspace $H$ of dimension
$k\ge s-d$: the kernel of the projection is supported
on the $m-s$ coordinates outside the header, and its
original domain has dimension $m-d$. All feasible
header values have equally large fibres, by linearity.
For any nonzero linear functional on the product
$a b$, its application has the form
$Q(a,b)=\operatorname{Tr}(\lambda a b)$
with $\lambda\ne0$, where the trace is to
$\mathbb F_2$. The trace pairing on the field is
nondegenerate. Indeed the trace map is a nonzero
linear map, since its defining polynomial
$\sum_{j=0}^{u-1}X^{2^j}$ has degree less than $2^u$,
and multiplication by a nonzero element is a
bijection. This also covers $u=1$.

The polar form of $Q$ is nondegenerate on the
$2u$ header bits, since it pairs the two field factors
by this trace pairing. Its restriction to $H$ has
radical dimension at most $2u-k$. Averaging the
square of the quadratic character sum and substituting
the difference of the two inputs gives
\[
 \left|\mathbb E_{x\in H}(-1)^{Q(x)}\right|^2
 =\mathbb E_{h\in H}(-1)^{Q(h)}
      \mathbb E_{x\in H}(-1)^{Q(x+h)+Q(x)+Q(h)}
 \le 2^{2u-2k}.
\]
Only $h$ in the radical can contribute to the inner
average, by character orthogonality. Any nonzero
binary combination of the extracted $t$ coordinates
is a nonzero linear functional on the product, so
every nontrivial bias of the extracted word is at
most $2^{-(k-u)}\le2^{-(u-d)}$. By Walsh inversion
on $t$ bits, its probability at each value differs
from $2^{-t}$ by at most that bias. Hence its
probability of any event differs from uniform by
at most $2^t 2^{-(u-d)}=o(1)$, uniformly over all
queries. Here $t=O(\log m)$ and
$u-d=(1/4-\xi)m+O(1)$, which tends to infinity
linearly since $3^2>2^3$.

With uniform extracted bits, reduction modulo $M$
gives each pair probability at least $2^{-t}\ge1/(2M)$.
For the chosen body, its zero-coordinate count
$z$ is at least $m/64$. Therefore the probability
of a good pair is at least
$\binom z2/(2\binom{m-s}2)$, bounded below by a
fixed positive constant for all sufficiently large
$m$. Subtracting the $o(1)$ bias bound still leaves
a fixed lower bound $p>0$. Each feasible header
has the same number of residues, so at least $pR$
of the Walsh residues are returned in the seven-bit
blocks. Small-zero-set queries instead pack all
$R$ residues. A packed block uses one fewer
probe than the corresponding four separate records.
The nonempty reply thus always uses at most
$2R-pR/4$ probes for all sufficiently large
$m$. The empty reply remains zero. On every
finite size the refinement has pointwise
probe cost at most the base, since each actual
read is either an original read or part of a block
whose all four residues are needed. The upper bound
$A\le R$ gives a uniform eventual fixed-factor
reduction in total worst-case probes compared
to $A+2R$.

## 10. Joint bit accounting

For $0<p<1$ write $H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)$.
The number of small zero sets is bounded by
$2^{H_2(1/32)m}$ using the usual binomial entropy
bound. To see this bound directly, expand
$(p+(1-p))^m=1$. For all $j\le pm$ with $p<1/2$,
the weight $p^j(1-p)^{m-j}$ is at least
$2^{-H_2(p)m}$, so the sum of the corresponding
binomial counts is at most $2^{H_2(p)m}$.
Moreover $H_2(1/32)<\xi$ since
$31^{31}>2^{128}3^{16}$, an exact integer
comparison. It follows that all extra regions
together have length
$O(2^{H_2(1/32)m}R)=o(N)$.
Server 0 still stores $N$ bits; server 1
stores $2N$ bits plus $2(7N/4)$ in the two header
layouts and the stated extra region length.
The aggregate is $13N/2$ plus that extra length
and the maximum per-server envelope is $O(n)$.
In the base fallback the lengths are exactly those
of Section 5. All size parameters and addresses agree
with the input $n$.

The field representation can be generated by scanning
the $2^u$ monic polynomials, testing whether a candidate
is irreducible by exponentiation and polynomial greatest
common divisors over $\mathbb F_2$. For example check
divisibility into $X^{2^u}-X$ and coprimality with
$X^{2^j}-X$ for $1\le j\le\lfloor u/2\rfloor$, all
computed modulo the candidate. Each irreducible binary
polynomial of degree $j$ divides $X^{2^j}-X$ and
there are irreducibles of every positive degree.
These are the elementary finite-field identities
for the roots of $X^{2^j}-X$. A reducible candidate
has a factor of degree at most $u/2$, so the test
selects precisely the irreducibles. Repeated squaring,
polynomial division and the gcd algorithm give
$2^u\operatorname{poly}(m)$ bit work including
explicit addressing. Use the same public algorithm
at setup and during retrieval.

Setup computes the base Walsh table and writes the
two layouts by scanning headers and their body block
indices. Computing orientations costs
$2^s\operatorname{poly}(m)$ work, absorbed by
$O(Nm^2)$. Within a header each block is generated
with $O(m^2)$ bit operations including coordinate
insertion, address arithmetic and reading all four
trits from the base temporary or persistent table.
Packing four trits by base-three arithmetic and writing
seven bits costs $O(m)$ with explicit addresses.
Enumerate the small zero sets in combination order
and construct their regions with at most
$R\operatorname{poly}(m)$ work each, including
membership, subspace generation, addressing, packing
and writing, because $2^d\le R$. Their total work
is $o(N)$ after multiplying by any fixed power of
$m$, by the strict entropy gap. Public code
generation may be done once during setup in
$2^{2d}\operatorname{poly}(m)=o(N)$ work. All
scratch is discarded, so the total preprocessing
still satisfies $O(n(\log_2 n)^2)$.

The same $2m$ query bits and one reply each
suffice. The received bits are precisely the bits
read by the roles, so communication is bounded
by $2m+T(n)$. On each nonempty branch at least
$7R/4$ bits are read at the Walsh role, and such
a branch exists. Thus the actual worst-case
count remains $\Theta(n^\theta)$. Extra online
work for choosing the field and scanning header
values costs $(2^u+2^s)\operatorname{poly}(m)$
including solving the equations, which is absorbed
since $s\le m/2$ and $\theta>1/2$. Each returned
record or block and each client contribution needs
at most $O(m^8)$ bit operations with explicitly
indexed counters, nullspace bases, the stated
field and packing arithmetic and reply buffers.
These are all deterministic finite loops on
$O(m)$-bit numbers. Thus the same six envelopes
are valid, with the stated fixed-factor improvement
in actual probes and replies and with explicitly
charged constant additional linear-sized storage.
