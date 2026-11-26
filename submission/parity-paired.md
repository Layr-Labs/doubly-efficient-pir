## 29. A public parity relation that guarantees Walsh pairs

At power sizes $n=2^m$, add candidates to the
odd-radix choice of Section 27. These use $B=2$,
$M=n/2=2^p$, $p=m-1$, and ring $\mathbb Z/5\mathbb Z$,
so $M$ ordinary records encode the $n$ bits.
For each $k\in\{2,3,4\}$ with $k\le p$, try
dimensions
\[
 \max(k-1,\lfloor\xi p\rfloor-1)
 \ \le d\le\ \min(p-1,\lfloor\xi p\rfloor+3).
\]
Use the first $k-1$ coordinate columns
$e_0,\ldots,e_{k-2}$ in $\mathbb F_2^d$ and their
sum as column $k$. Select the remaining columns
by the deterministic weighted rule of Sections
1 and 12, with the first $k$ columns already
fixed. Discard candidates whose repeated raw
volumes reach $M$. All admitted unions and
punctured-affine statements then apply over the
odd ring exactly as in Section 27.

At any $y$ outside the raw union, there is
a nonzero direction $w$ in $L_y^\perp$ among
the $k$ designated coordinate unit vectors and
their sum. If any designated $y$ bit is zero,
take the first such unit vector. Otherwise take
the sum, which is in the annihilator because
the designated generator columns sum to zero.
This choice is public from $y$. The $R$ required
Walsh indices therefore partition into pairs
$\{u,u+w\}$. Choose once per direction a pivot
coordinate where $w$ is one. Return the pairs
in canonical Gray enumeration of representatives
with that pivot bit zero. Send both residues
as the five-bit integer $z_0+5z_1$ in endpoint
order, with the pivot-zero endpoint first.
Every member of $L_y^\perp$ is returned once.

For each Walsh residue $z\in\{0,1,2,3,4\}$ store
an activation bit $a$ equal to one if $z<4$,
and two root bits $r$ encoding $z$ in that
case. When $z=4$ the root bits are free. Keep
these three bits in one record at the ordinary
Walsh index, plus flags described below.

The first two unit-vector orientations use
the two root bits as selectors, one fixed
root coordinate for each orientation. On each
pair of an orientation, if exactly one endpoint
is inactive, choose that endpoint's selector
bit so that the XOR of the two selectors
gives the inactive endpoint's number (zero
or one in pivot order). When both are inactive,
choose both free bits zero for that orientation.
When both are active the selectors are already
determined. A vertex belongs to exactly one
pair in each such orientation, and the two
orientations control different free root bits.
These assignments are jointly possible by the
stated independent pair loops.

The decoder reads the two selector bits and
then the activation bit of the endpoint named
by their XOR. If that bit is one, both endpoints
are active by construction. Read their two
remaining root bits and recover the two residues
in exactly five probes. Otherwise one endpoint
is known inactive. Read the other activation
bit, and if it is active read its remaining
root bit. In this case the number of probes
is at most five. For the remaining $k-1$
orientations, store one flag per pair indicating
whether both endpoints are active. If the flag
is one, read four root bits and recover both
residues. If the flag is zero, read activation
of the first endpoint. If it is active the
other is known inactive. Otherwise read the
second activation. At most one endpoint is
active, whose two root bits complete the
answer. These branches use at most five probes
including the flag. All decoders recover the
two residues exactly. Their choices of which
bits to probe depend only on their local input.

The stored Walsh length is
$3M+(k-1)M/2=(k+5)M/2$. The raw role stores the
$n$ original bits. Keep a candidate only if its
Walsh state is no greater than the binary
state in Sections 1–26 at that size, and if
its count $V=2|E|+5R/2$ is at most the binary
probe lower bound $Q$ of Section 27.
This $V$ is its exact worst-case probe count:
on a record database with $D_0=1$ and all
other records zero the Walsh residues are all
one, so every returned pair uses exactly five
probes. There is always a nonempty Walsh branch,
and the raw probe count is constant. Its exact
worst-case communication is $2p+V$.

If Section 27 chooses a plain odd-radix option,
further require that $V$ be strictly below that
option's exact worst-case probes and that $2p+V$
be at most its exact worst-case communication.
Choose the qualifying paired candidate of
minimum $V$, breaking ties by smaller Walsh
state and then smaller dimension. If none
qualifies, retain the Section 27 choice. This
rule never increases worst-case probes or
communication relative to Sections 1–28. It
allows extra Walsh bits relative to a previously
chosen plain odd-radix option only for a strict
probe reduction, and its state never exceeds
the original binary state. Non-power sizes
continue to use the guarded dyadic protocol.

## 30. Bit accounting and a sharper direct power-size bound

Use the constant-alphabet tiled Walsh transform
of Section 28. Setup first fills the three-bit
records in their ordinary index order, or
extracts each residue directly from the temporary
planes. For each of the two selector orientations,
scan its pairs and choose the corresponding free
bits by their activation and root values. Store
the flags for the remaining at most three
orientations in their separate pair-rank arrays.
All these scans take $O(Mm)$ bit operations:
the only directions are on at most four fixed
low coordinates, so computing an endpoint and
its bit-address from the pair-rank or datum is
a constant number of fixed shifts, Boolean
operations and additions on $O(m)$ bits. When
extracting from temporary planes, the tile and
lane portions of each direction mask are maintained
as in Section 11. The raw table and the chosen
Walsh records and flags are the sole persistent
states. The online pair list uses Gray basis
updates including the projected pair rank.
Each actual probe, branch, flag read and reply
formation is charged $O(m)$ work per scheduled
pair, as is its client parsing and use. Only
the two original $p$-bit queries are needed.
The local execution and adaptive addresses are
deterministic from local state and the uniform
query, so the complete-view privacy of Section
27 applies. Correctness follows by substituting
the exact pair responses in its affine sum.

For a uniformly chosen message, the designated
$k$ bits form a uniformly random even-weight
word. Its mean factor $2^{-\mathrm{wt}}$ is
$(3/4)^k+(1/4)^k$ by the binomial theorem.
Subsequent columns multiply the conditional
expectation by at most $3/4$ each. Thus the
multiset raw volume, and therefore the union,
are at most
\[
 (1+3^{-k})\,2^d (3/2)^p.
\]
Indeed dropping the zero message only decreases
the initial weighted sum. For every tried
dimension $d=\xi p+O(1)$ this is $O(M^\theta)$.
All code generation, raw-list generation,
sorting, and lower-witness comparisons therefore
retain the previous $O(n^\theta m)$ total online
bound and are absorbed in $O(nm)$ setup.
On each nonempty Walsh branch there is at least
one probe per pair. Such a branch exists and
$R=\Theta(M^\theta)$, so the selected worst case
is still $\Theta(n^\theta)$ and the online work
is $O(T(n)m)$. The six structured envelopes
are unchanged.

For all sufficiently large power sizes, take
$k=4$ and either $d_0'=\lfloor\xi p\rfloor$ or
$d_0'+1$. Both pass the rank tests, and their
$9M/2=9n/4$ Walsh bits fit the binary packed
state. Write $z=2^{\xi p-d_0'}\in[1,2)$ and
$\kappa=82/81$. The exact probe count for these
two candidates is at most the respective values
\[
 M^\theta(2\kappa/z+5z/2)
 \quad\hbox{and}\quad
 M^\theta(4\kappa/z+5z/4).
\]
The first is smaller for $z\le\sqrt{8\kappa/5}$
and the second for larger $z$. Each expression
is convex on its interval. Their common value
at the crossing is $(15/4)\sqrt{8\kappa/5}$,
and their values at 1 and 2 respectively are
$2\kappa+5/2$, which is smaller. Since
$M^\theta=n^\theta/\sqrt3$, at least one
candidate has $V\le \sqrt{205/27}\,n^\theta$.

Let $Q$ be the binary lower bound of Section 27.
As in Section 22 it is at least
$B+(2-1/2000)R_*$ for the binary choice $B,R_*$,
even when its selected dimension is $d_0+2$
or $d_0+3$: both the minimum-weight argument
and the uniform header bias estimates only
change by bounded factors. If the above
candidate exceeds $Q$, the binary direct
upper $B+2R_*$ is less than
$\sqrt{205/27}\,n^\theta+R_*/2000$, and
$R_*/2000\le n^\theta/1000$. Any plain odd
option also has count at most $Q$.
If the candidate passes $Q$ but loses the
comparison with a plain odd option, that
plain option has cost at most its count plus
four, because the difference in query lengths
is at most four bits. Whenever it qualifies
the selected paired cost is no larger, and
whichever output is chosen never exceeds
the preceding probe count. Together these
cases give the direct bound
$T(n)<2.757 n^\theta$ on all sufficiently
large power sizes, using $\sqrt{205/27}<2.756$.

At $n=2^{20}$ the three-column trial at
$p=19,d=5$ has 18820 distinct raw offsets
and 16384 Walsh residues. It uses exactly
$2\cdot18820+5\cdot16384/2=78600$ probes,
and fits the binary $2n$ Walsh bits in fallback.
It is strictly below the preceding plain
odd-radix count 86792. The chosen paired
count is therefore at most 78600 at that
power size. This instance uses extra Walsh
bits relative to the plain two-bit-record
option and keeps the stated no-increase
guarantee relative to the original binary
state.
