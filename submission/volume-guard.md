## 21. Certifying a larger public code dimension

The protocol of Sections 1–20 first chooses the
dimension by the guard in Section 14. Let $d_*$ be
that dimension. Consider also the codes of dimensions
$d_*+1,\dots,d_0+3$, omitting any dimension greater
than $m$. Compute each code by the same public
conditional-expectation rule. Discard a trial if
its list with multiplicities has length at least $N$.
For the remaining trials and for $d_*$, generate and
deduplicate the raw offsets as in Section 13. Denote
the resulting exact cardinalities by $B_d$ and the
Walsh residue counts by $R_d=2^{m-d}$. All these
trial codes have a proper union and are injective,
as in Section 14.

We compare a candidate's direct upper
$B_d+2R_d$ to a lower bound on the *actual*
worst-case probes of Sections 1–20 at $d_*$.
Write $B_*=B_{d_*}$ and $R_*=R_{d_*}$.
At an unpacked size that lower bound is exactly
$Q_*=B_*+2R_*$. At a packed size, initialize $Q_*$ to
$B_*+7R_*/4$. It is a valid lower bound because
$y=(1,\ldots,1)$ lies outside the raw union and always
uses the small-zero-set regions.

In the packed case put $b=\lceil m/32\rceil$ and
$k=\lceil b/2\rceil$. Consider the public masked words
$y$ whose zeros consist of $k$ coordinates of the
second header and $b-k$ of the first header, with no
other zeros. If these counts exceed the available
coordinates there are no such candidates. For each
of the designated $y$ outside the raw union, count
the good blocks $G_0(y)$ and $G_1(y)$ of the two
layouts before overlaps are excluded. To compute each
count, find the projection of $L_y^\perp$ onto that
header by linear elimination. Enumerate its feasible
header values, test the good pair predicate, and sum
one quarter of the common fibre size for each good
value. Each such fibre is a union of four-element
blocks, so this is an integer count using just
header projections and nullspace dimensions.

For the database containing a one at index zero
and zeros elsewhere, all Walsh residues are one.
The batch probes at a full first-layout block are
always seven. At a full second-layout block they
are seven on this database as well, since the
activation mask is 15 and the depth-plus-weight
sum in Section 17 is six. All other reads follow
their nominal counts. Thus, on this database, each
block actually used by Section 19 saves one probe
relative to four two-bit reads, and at most
$G_0(y)+G_1(y)$ blocks can be used. Increase $Q_*$
to the maximum of its initial value and all
`B_* + 2R_* - G_0(y) - G_1(y)` values. Every such
value is a lower bound on the old worst case. The
masked words are realized by legal queries for
target zero, which is in range at every $n$.

Choose the trial of smallest $B_d+2R_d$ among those
with $B_d+2R_d\le Q_*$. Break ties by the smaller
dimension. If none passes, keep $d_*$. Run Sections
1–20 at the chosen dimension. This comparison never
increases the worst-case probes. It also never increases
worst-case communication, since the same witness
database has a one-to-one count of probes and reply
bits under the old representation, and two $m$-bit
queries are sent at either dimension. The per-query
communication of the trial is at most $2m+B_d+2R_d$.
All dimensions tried are at least $d_*$, so exception
regions have no greater total size when both sizes use
packing. The only dimension-dependent packing test is
$m-d\ge2$. A trial that switches from packing to
fallback drops the flag and exception storage, while
a trial starting in fallback cannot switch to packing.
Thus no server increases its persistent state.

The trial computation is uniformly charged online.
The expectation bound gives a repeated raw list
length at most $8N^\theta$ for every dimension tried,
and the table of candidates has constant length.
Generate, sort and count all applicable lists in
$O(N^\theta m)$ bit operations, including addresses,
using the scratch radix layout of Section 13.
The exact code construction takes
$O(2^{d_0+3}m^4)=o(N^\theta)$. There are at most
$\binom mb$ balanced-zero witnesses, which is
$2^{mH_2(1/32)+o(m)}$ by the binomial bound and the
continuity of the entropy function. Each witness
can be checked in $2^s\operatorname{poly}(m)$
bit operations for its rank and header scans. This
total is $o(N^\theta)$ because
$H_2(1/32)<\xi$ and $1/2+\xi<\theta$.
Setup uses those same public computations once and
then builds only the selected states, retaining
$O(Nm)$ bit work. Each candidate has
$R_d=\Theta(N^\theta)$ since $d$ differs from $d_0$
by at most three, and every nonempty Walsh branch
uses at least $R_d/4$ probes. The selected worst
case remains $\Theta(n^\theta)$ and the previous
$O(T(n)m)$ online bounds include the comparison.
The dimension is determined solely by $n$, preserving
uniformity, statelessness and exact view privacy.

## 22. Direct probe bound and a strict finite improvement

For sufficiently large $m$, the predecessor is in
packed mode. Every balanced-zero witness above lies
outside the original union. Indeed each nonzero word
has weight at least $\xi m-O(1)$ because its entire
zero-coordinate subspace belongs to a union of size
$O(N^\theta)$. This weight is strictly greater than
the witness zero count $b$. Under independent uniform
choices of the zero positions in the two headers,
each pair in the first layout's body is good with
probability at most $\binom k2/\binom s2=\rho+o(1)$,
where $\rho=1/1024$ as in Section 20. The corresponding
probability for the second layout is at most
$\binom{b-k}{2}/\binom s2=\rho+o(1)$. For any fixed
witness, the actual fraction of its Walsh residues
covered by good blocks differs from the uniform
header tag's good probability by $o(1)$ uniformly.
This is the marginal estimate of Section 20, or
Section 9 separately for each layout. Averaging shows
that at least one witness has
$G_0(y)+G_1(y)\le(\rho/2+o(1))R_*$.
Since $\rho/2=1/2048<1/2000$, it follows that
$Q_*\ge B_*+(2-1/2000)R_*$ for all sufficiently large
sizes.

Let $z=2^{\xi m-d_0}\in[1,2)$. The dimension-$d_0+1$
code passes the rank check at all sufficiently large
sizes. Its direct upper bound is
\[
 B_{d_0+1}+2R_{d_0+1}\le (2/z+z)N^\theta
 \le 3N^\theta,
\]
using $B_d\le A_d$ and convexity as in Section 14.
If $d_*=d_0+1$, the new choice costs at most the
old worst case and hence at most this bound.
If $d_*=d_0$ and this trial passes the comparison,
the chosen trial has upper bound at most this value.
Otherwise its upper bound exceeds $Q_*$, and using
$Q_*\ge B_*+(2-1/2000)R_*$ yields
$B_*+2R_*<3N^\theta+R_*/2000$.
The final protocol costs at most $B_*+2R_*$ in
this case: it either retains $d_*$ or selects another
trial whose upper bound is at most $Q_*$,
and $Q_*$ is at most the old worst case. Since
$R_*<2N^\theta$ when $d_*=d_0$, the new uniform
direct bound is $(3+1/1000)N^\theta$ for all
sufficiently large sizes, improving the previous
explicit $(7/2)N^\theta$ envelope.

At $m=14$ the packed mode tests fail and $d_0=2$.
In dimensions 2 and 3 the repeated-list lengths
are 80 and 448, and the guard in Section 14 selects
$d_*=3$. Its distinct union has 400 points, so
$Q_*=400+2\cdot2048=4496$. In dimension 4 the union
has 1136 points and the corresponding upper is
$1136+2\cdot1024=3184$. Dimension 5 has 2635 union
points and upper 3659. The finite size comparison
therefore selects dimension 4 and gives an exact
worst-case probe count of 3184, saving 1312 probes.
These integers can be computed by the stated
conditional-expectation recurrence and counting all
$2^{14}$ binary words with a disjoint nonzero
codeword at each candidate dimension. In dimensions
3 and 4 the corresponding generator columns in
coordinate order are respectively
`[1,2,4,7,3,5,6,1,2,4,7,3,5,6]` and
`[1,2,4,8,15,3,5,9,14,6,10,13,7,11]`,
written as integers with the first message bit in
the least significant position. The worst probe
count is exact in this mode because the selected
union is proper and every nonempty Walsh reply
generates its full uncompressed table.

## 23. Known padded zeros

The raw role may store only the original $n$ bits.
When generating its sorted raw reply it omits the
position $x\in E$ whenever the ordinary binary
index of $r+x$ is at least $n$. Such a position
refers to a public zero of the padded database.
The client can reconstruct the full virtual sorted
reply by inserting these zeros. It computes all
of the same addresses using $r$ and the public
list, so no skip indicators are sent. This uses
$O(B_dm)$ charged bit operations, including reply
reads and writes, and preserves the raw reconstruction
for all masks. Each actual probe and raw reply
bit was present before. The proof of the public
dimension guard uses the upper bound before
omission and the exact predecessor lower bound,
so the guarantee on worst-case probes and
communication still holds. The strict example of
Section 22 applies at $n=2^{14}$, where there is
no padding. At any non-power size the raw role
saves exactly $N-n$ persistent bits. The Walsh
role still uses the padded table and its unchanged
encoding. No setup metadata is added. The same
online bounds hold since $R_d=\Theta(n^\theta)$
and a nonempty Walsh reply exists regardless of
omitted raw entries. The raw view remains a
deterministic function of its uniform query and
local state. All six structured bounds follow.
