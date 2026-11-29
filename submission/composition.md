# A full record cube and one smaller suffix

For the incumbent at \(n<65536\), run the local protocol in proof.md directly.
Otherwise put \(\ell=\lceil\log_2(n+1)\rceil\), \(N=n-1\),
\(b_1=11\ell\) and \(m_1=\lfloor N/b_1\rfloor\). Let
\(M=2^q\) be the largest power of two at most \(m_1\),
\(b_*=\lfloor N/M\rfloor\), and \(r=N-b_*M\). Then
\(M\le m_1<2M\), \(0\le r<M\), and
\[
 11\ell\le b_*<22\ell .
\]
For the upper inequality, \(N/(11\ell)<m_1+1\le 2M\).
The preceding full-cube plan is the baseline shape. The
direct parent first selects a shape as follows.
If its width \(b_*\) is even, also consider \(2M\) head
records at width \(b_*/2\). This leaves the product
\(b_*M\), the marker and the entire genuine suffix
identical. The alternate width is at least \(11\ell/2\),
so it exceeds \(2\ell\). Its mask dimension is \(q+1\le\ell\).

For either candidate use its exact dimension and fixed
field prices \(T_d,D_d\) defined below, with its own \(q\)
and width. Compare the integer pairs
\[
 (T_d+2q+2,\ D_d+2q),
\]
which charge the common head header and the complete pair
of upload masks, respectively. Adopt the doubled cube
exactly when its first component is strictly lower and its
second component is no larger. Otherwise retain the baseline.
The marker and suffix contributions are identical in the
two bounds. This ensures the same comparisons for the full
probe and communication prices. The joint comparison below can change that preliminary
selection. The unchanged \(r\) fixes the same suffix
throughout, and the final public head symbols use its
chosen width, count and dimension.

In the initial fixed-volume plan, the first \(b_*M\) bits form one full record cube at width
\(b_*\). The next genuine bit is the raw marker. The
remaining \(r\) bits form the suffix.

In the default layout use the local right codec, mod \(2^{b_*}+1\), on the \(M\)
head residues in Walsh order. This codec stores \(b_*M+1\)
bits since its key width is at most \(\ell\) and
\(b_*\ge2\ell\). The marker position pays the extra right
bit, and the marker value is kept in the raw left state.
At \(r\ge2\) concatenate the separately encoded right
state of the local protocol for length \(r\). It uses at
most \(r\) bits. At \(r<2\) the suffix has empty right state.
The left has the whole raw database, with its two public
cut positions. Thus each state is at most \(n\), jointly at
most \(2n\). Each head or suffix address uses its computed
public state offset. The raw suffix cut and suffix state
length are independent of content. The funded alternative
uses otherwise unallocated right bits. The physical right
suffix begins after the head of the public selected mode.

For the fixed-volume selectors, the suffix word count is
less than a quarter of the baseline cube count and therefore
less than the selected head cube under the width guard. The
variable-cut selector instead checks \(t<M\) directly. In either
case the suffix's mask dimension is below the selected \(q\).
Draw one left mask
\(x\in F_2^q\). For a word target, send \(y=x+i\) to the
right, where \(i\) is the target's index within its cube
and is zero extended to \(q\) bits. For the marker or any
trailing raw bit set \(y=x\). Each role uses its own mask;
each cube projects its low coordinates. Both replies
always include all head and suffix contributions dictated
by these inputs. The left always includes the marker and
any suffix direct bits. The \(r<2\) suffix is sent directly
from the left. The complete blocks of both replies are
ordered by component. Public lengths and the full-rank
tests on the known right-mask projections give their
boundaries to the client.

For every word target the local decoder uses its own pair
of projected masks and the component responses. The raw
and full-rank identities from proof.md apply to that full
cube or suffix cube at its actual width. The client reads
the requested bit of the recovered word. Direct targets
are addressed by their known positions. The maps
\(x\mapsto y\) are permutations for every target. All
setup, addresses, intermediate values and final messages
on either role are deterministic functions of its
uniform mask and the database. This establishes the full
one-server view property and one-round exactness.

## Whole-resource bounds

Set \(e_m=\max(1,\lceil\log_2 m\rceil)\) for positive \(m\)
and \(e_0=1\). Put \(G(e)=4(e+1)+10\lfloor(e+2)/2\rfloor\).
Let \(A_T(r)\) be the local probe bound and \(A_D(r)\) its
reply-only bound excluding uploads from proof.md at \(r\ge2\).
For \(r<2\) use \(A_T(r)=A_D(r)=r\). At the baseline rank,
there are at most \(M^\theta\) raw and \(2M^\theta\) right
fields in the head.
With one head header, its marker probe and the separate
tail terms, charge
\[
 T_{\rm split}(n) =
 1+2e_M+2+(3b_*+G(e_M))M^\theta+A_T(r).
\]
For communication, charge one pair of uploads and all
raw, Walsh, marker and suffix fields:
\[
 C_{\rm split}(n) =
 2\ell+1+(3b_*+2)M^\theta+A_D(r).
\]
The extra suffix count header is in \(A_T(r)\); the header
is read locally and is not a transmitted field. These are
the coarse whole bounds used before integer head pricing.

The protocol charges a tighter integer head price and can
raise its rank when both objectives allow it. Let
\(d_0=\lfloor(1-\theta)q\rfloor\), computed by the
integer guard \(4^{d_0}3^q\le4^q\) and maximality. For
\(d\in\{d_0,d_0+1\}\) define
\[
 L_d=\left\lfloor(2^d-1)3^q/2^q\right\rfloor,\quad
 K_d=2^{q-d},\quad
 T_d=b_*L_d+(b_*+G(e_M)/2)K_d,\quad
 D_d=b_*L_d+(b_*+1)K_d .
\]
Choose the lexicographically least \((T_d,D_d,d)\) among
the two candidates satisfying \(D_d\le D_{d_0}\).
Thus its \(T_d\le T_{d_0}\) and \(D_d\le D_{d_0}\).
Only the head uses this rank rule. Its ordinary public
greedy algorithm minimizes the same conditional raw moment
at the selected dimension. The integer raw count is at
most \(L_d\). The right character list has exactly \(K_d\)
fields on a full-rank mask and zero on a deficient mask.
The decoder and uniform query marginals are the same as
for the baseline head. The record encoding also stays
applicable with this rank since it encodes the whole
canonical spectrum before queries.

For the raised dimension, the raw moment is strictly less
than \(2M^\theta\), because \(2^{d_0+1}\le2\,2^{(1-\theta)q}\).
Here \(q\ge6\) and \(2M^\theta<M\), since
\((2/\sqrt3)^6=64/27>2\). A generator of deficient global
rank would contribute all \(M\) masks from a zero word
at a nonzero parameter. Hence every generated head has
global rank \(d\). In the baseline case \(L_{d_0}<M^\theta\)
and \(K_{d_0}<2M^\theta\) by the strict subtraction of one
in the raw count and the floor on \(d_0\). Consequently
\(T_{d_0}\) and \(D_{d_0}\) are strictly below the two coarse
variable head terms above. Substitute \(T_d,D_d\) for
those respective terms. The strict improvement over the
earlier coarse one-cube envelope holds at every \(n\ge65536\), with
the same suffix, header and marker charges. The comparison
below with the earlier multi-block envelope remains valid.

## A funded absent label for the head

For the already chosen head \(b=b_*,M=2^q,d\), let \(R(r)\)
be the persistent right length of its suffix. It is zero
at \(r<2\), or when the suffix component has no word block.
Otherwise it is \(b_t m_t+1\) for the public suffix width
and word count. In this earlier width rule it is fixed by \(r\).
If
\[
 r-R(r)\ge q,
\]
use the following alternative head state. The public raw
head and suffix cuts, the rank and the query masks stay
the same. Otherwise retain the local default codec.

Since \(M<2^b\), among the integers \(0,\ldots,M\) choose
the smallest label \(\lambda\) absent from the \(M\) head
words. Put \(Q=2^b-1\). Each present original word \(u\)
has a canonical image
\[
  g_\lambda(u)=u-\mathbf 1_{u>\lambda}\in[0,Q).
\]
This is a bijection from all original alphabet symbols
other than \(\lambda\) to \(\{0,\ldots,Q-1\}\). Its inverse
sends \(z\) to \(z+\mathbf 1_{z\ge\lambda}\).
Compute the unnormalized Walsh array of these images
modulo \(Q\). Store its \(M\) canonical residues as
consecutive \(b\)-bit fields, with a \(q+1\)-bit prefix
for \(\lambda\). The head thus takes \(bM+q+1\) right bits.
Together with \(R(r)\) it fits \(n=bM+1+r\) by the gate.
The left retains the genuine raw database, including
the marker and the suffix. The suffix state follows the
actual head state at its public offset.

A full-rank right head query reads the label once and
the exact \(K_d\) selected fields at their fixed
positions. Reply with the same label and fields in known
order. The left sends its original words in the raw
answer exactly as before. The client applies
\(g_\lambda\) to those raw words used in head correction.
The target flat identity holds for this relabelled
array modulo odd \(Q\), since its \(K_d\) is a power of
two and hence invertible. After the subtraction recover
the genuine word by \(g_\lambda^{-1}\). A deficient
right head sends no head packet and uses the original
raw copy at the client. The rank determines whether a
head label is included, so reply boundaries are known
from the query. Both roles still use only their own
uniform query projections. The label is a deterministic
part of setup and the full one-server view argument applies.

On the funded branch the exact head probe and reply
bill, before marker and uploads, is bounded by
\[
  b(L_d+K_d)+q+1 .
\]
It is strictly below \(T_d+2q+2\) and \(D_d\), the
default head's charged probe and reply bounds. Indeed
\(d\le(1-\theta)q+1\le q/2\) for \(q\ge6\), and
\(K_d\ge2^{q/2}>q+1\) throughout that range. Thus
the reply saving \(K_d-(q+1)\) is positive, and the
probe saving also includes the replaced bucket lookup
cost. The common uploads, marker and suffix contributions
keep their previous exact prices.

Setup finds \(\lambda\) by one pass over the head
words and a scan of \(M+1\) flags. Each flag position
and the input comparison have \(O(\ell)\)-bit addresses
and widths. Mapping words and computing the canonical
Walsh array modulo \(Q\) fits the previous charged
\(O(n\ell^2)\) setup. The client applies the indicator
map only to returned raw terms it uses, within the
same addressed work bounds. The state funded by the
gate is the sole extra label; temporary flags are
discarded after layout.

## Joint exact head choice

For each public head shape and each of its two dimensions
\(d_0,d_0+1\), compute its actual mode. If the suffix slack
funds label \(q+1\), use the Mersenne bound
\[
 \bigl(b(L_d+K_d)+q+1,\ b(L_d+K_d)+q+1+2q\bigr).
\]
Otherwise use the default integer pair
\((T_d+2q+2,D_d+2q)\). The pair includes the common
head header in its probe term and both upload masks
in its communication term. These are the exact upper
charges defined above, with the unchanged marker and
suffix still to be added.

Compute the direct parent's plan and its pair as the
initial choice. It is one of these at most four candidates:
the parent's shape and rank choices use these same
possibilities and it applies the same mode gate.
Process the two baseline ranks in increasing order,
then the two doubled-shape ranks if that shape exists.
Replace the running choice only when the candidate
strictly lowers its probe charge and has communication
charge within the direct parent's pair. Thus the final
choice never increases either whole bound and lowers
the stated probe bound at every length with a change.
Otherwise the direct parent's plan is used.

Each candidate has the same head bit volume, genuine
marker and suffix, and its own \(q\) and \(d\) are public.
The funded state fits \(n\) exactly as above for that
candidate. Both ranks are injective by the same bound
\(2M^\theta<M\) for \(q\ge6\). Private queries, the
correction and all reply sizes follow the chosen
public plan. The parent's coarse multi-block comparison
below still bounds the selected candidate by the
bound already proved for its initial plan.

## Head cubes with the exact bit volume

Keep the direct parent's whole head plan as the initial
choice. Write \(M_0,b_0\) for the baseline single cube
before any head shape choices and \(V=b_0M_0\) for its
fixed bit volume. Here \(M_0\ge256\), \(b_0\ge11\ell\)
and \(r<M_0\). For each integer \(j=6,\ldots,\ell\),
test whether \(2^j\) divides \(V\) and whether
\[
 2\ell\le V/2^j\le44\ell .
\]
If both hold, consider that record width and cube count
with either of its two candidate ranks. Their marker
and suffix are unchanged. Use their mode-specific exact
probe and communication pairs as in the prior section.

Every earlier candidate remains in the list, since its
width was at least \(11\ell/2\) and below \(22\ell\),
and its dimension was at least eight. Each added cube
has at least \(M_0/4\) records by its upper width limit.
For a nonempty encoded suffix, its \(r<M_0\) genuine bits
have word width at least four, so its word count is
strictly less than \(M_0/4\). The selected head dimension
therefore again determines the public common mask length
and all suffix projections. With \(j\ge6\) both possible
ranks still satisfy the injectivity and label-price
inequalities proved above. The label gate and exact
state budget use the candidate's own \(j\).

Use the parent's pair as the fixed communication ceiling.
Enumerate eligible \(j\) and ranks in increasing order.
Update the selected plan only on a strictly smaller probe
bound and a communication bound within that ceiling.
The selected pairs include both upload masks. The
unchanged marker and suffix add the same costs.
Consequently the whole bounds never increase and the
probe bound strictly decreases whenever the plan changes.
There are \(O(\ell)\) integer comparisons of
polynomial-\(\ell\) work. This only selects public
parameters; setup and the two servers execute the
one selected plan.

## Exact translated-union prices

Keep the preceding selector's output as the initial head.
For each offered pair of cube dimension \(q\) and public
code rank \(d\), compute the same greedy generator and
let \(E\) be the union of submasks of the complements
of its nonzero generator words. Precisely the indices
in \(x+E\) are present in the raw head reply for any
left mask \(x\). The raw probe and reply charge is
therefore \(b|E|\). Use that number in place of the
estimated \(b L_d\) in both priced modes. The right
charge, state budget, branch gate and suffix costs
remain given by the earlier formulas.

The shape list is unchanged. For each shape offer ranks
from \(\max(1,d_0-1)\) through \(d_0+3\), subject to
\[
 (2^d-1)3^q < 2^{2q},\qquad K_d=2^{q-d}>q+1 .
\]
The first condition forces global injectivity by the
same raw-moment argument. The second preserves the
strict funding comparison and all rank-specific reply
bounds. The incoming rank is always eligible because
it satisfies both inequalities above. For the higher
rank offers the estimate for the submask list, counting
duplicates, is at most \(8M^\theta\). This follows by
substituting \(d\le d_0+3\) in the greedy expectation
bound. The exact raw charge never exceeds the estimate
for any of the prior offers. Start with the exact raw
price for the incoming plan and accept a strictly
lower probe price only within the incoming estimated
communication ceiling. The common marker and suffix
then preserve both whole-protocol bounds.

Compute \(|E|\) by generating the listed submask indices,
sorting the list and scanning its changes. A deterministic
merge sort and scans cost \(O(B\operatorname{poly}(\ell))\)
bit work for \(B\) records of \(O(\ell)\) bits, even
including full addresses. Generate the discarded offers
serially and keep only the winning public parameters.
The generator work depends on at most \(2^{d_0+3}\)
row selectors, so candidate construction and the exact
counts cost \(O(n^\theta\operatorname{poly}(\ell))\) in
all. There are \(O(\ell)\) shapes and at most five
ranks per shape. Both servers and the client can
recompute this length-only plan in their existing bit
work envelopes. Queries probe only the stored encoding
of the selected plan, and its scratch does not become
persistent state. Setup performs the same public
computation once and remains within its envelope
because \(\theta<1\).

## Joint head and suffix prices with a variable raw cut

Use the final exact-union plan above as the incumbent.
For each dimension \(q\ge6\) under consideration let
\(M=2^q\) and \(b_{\max}=\lfloor(n-1)/M\rfloor\).
Offer up to five widths from \(b_{\max}-4\) to \(b_{\max}\)
subject to \(2\ell\le b\le44\ell\).
The new head has \(bM\) genuine bits, followed by the
one real marker, leaving \(r=n-bM-1\) suffix bits.
The choice can move the raw cut, and this cut is determined
entirely by the public length.

Write \(t\) for the suffix's local full record count,
zero if \(r<2\). Accept only offers with \(t<M\).
This lets every suffix block use the projection of the
same \(q\)-bit mask. Each offer obeys the two head-rank
guards above. The width and raw-volume conditions in this
section apply to these offers. With the actual new \(r\), run the
suffix's usual width and format selection, recompute
its exact persistent right length \(R(r)\), and apply
the head's label gate \(r-R(r)\ge q\). The marker
continues to pay the default extra bit. The raw left
length is \(n\) and the right length is at most \(n\)
for every such offer. Raw positions, suffix spectrum
offsets and its trailing bits follow the chosen cut.
The proof of the full one-server view still applies
with these new public offsets and mask lengths.

Compare whole reply prices, including the variable suffix.
When \(t=0\) its probe and reply charge is exactly \(r\).
Otherwise let \(b_t\) be the local width and
\(e_t=\max(1,\lceil\log_2 t\rceil)\). For each block
dimension \(j\) in the binary expansion of \(t\), let
\(E_j\) be its actual raw offset union and
\(K_j=2^{j-\lfloor(1-\theta)j\rfloor}\).
Use the two suffix charges
\[
\begin{aligned}
 B_T(r)&=r-b_t t+2e_t+2+
    \sum_j\bigl(b_t|E_j|+(b_t+G(e_t)/2)K_j\bigr),\\
 B_D(r)&=r-b_t t+
    \sum_j\bigl(b_t|E_j|+(b_t+1)K_j\bigr).
\end{aligned}
\]
The first includes the one shared count-header probe,
and both include the actual trailing length. All index
lookups and the full-rank/deficient branches use the
same upper bills proved for the local protocol.
In particular \(B_T\le A_T\) and \(B_D\le A_D\) by the
original geometric bound on the blocks and the exact
trailing length. The incumbent receives these tightened
suffix prices too. Add the head bill, marker, suffix and
both uploads. Allow a new plan only for a strict probe
decrease within the repriced incumbent's whole
communication ceiling. The complete bounds therefore
remain below those of the original exact-union plan.

The computation adds at most five widths per dimension.
Each of the public suffix rank and union counts fits
the earlier generator, enumeration and sorting bound
of \(O(r^\theta\operatorname{poly}(\ell))\) overall.
Doing this across all offers still costs
\(O(n^\theta\operatorname{poly}(\ell))\). The extra
plan work makes no persistent database accesses. The
full proof of the online and setup envelopes therefore
applies with both raw and physical cuts chosen as above.

## Using the local rank offers in every suffix

Give each considered suffix the rank menu in proof.md.
The actual suffix length, raw words and suffix state
length remain fixed for an individual outer offer.
Using the newly selected rank of each of its blocks
in \(B_T\) and \(B_D\) gives prices no larger than its
baseline rank prices. The funded head gate uses the
same \(R(r)\), since the right state stores the full
canonical spectrum and has no rank-dependent fields.

Price the incoming variable-cut plan with the upgraded
suffix. Then re-evaluate the same variable-cut offers,
each with its selected suffix ranks and other actual
charges. Use the incoming plan's entire pre-upgrade
communication price as the fixed ceiling. Choose a
strictly lower probe price only within that ceiling.
The initial updated plan satisfies both original
ceilings, so every final selection does as well.
Each width and rank scan has the earlier logarithmic
number of outer shapes and constant menus per shape;
since suffix rank prices also take at most
\(O(n^\theta\operatorname{poly}(\ell))\) work per offer,
recomputation leaves all declared bit-work envelopes
valid. All branches keep their original address and
one-server privacy arguments.

## Jointly pricing the suffix width and funded head

Keep the preceding rank-flexible selected head and its
actual raw cut. If its raw suffix length \(r\) is at
least two, consider the width menu of the standalone
rule at \(s=r\), plus the incoming width. If \(r<2\),
keep the original direct suffix. Each suffix width
gives a public record count \(t\), exact local rank
prices, key width, and trailing length. Require \(t<M\)
for the same projected masks. In the incoming width menu the physical
right suffix length \(R\) is \(b_t t+1\) if \(t>0\),
and zero otherwise.

For each offered suffix width recompute the head
funding test \(r-R\ge q\) for the fixed \(M=2^q\).
Price the default or funded head at its actual values,
add the suffix reply/probe-only price and marker,
and include the two shared \(q\)-bit uploads. The
suffix has no separate uploads. The right suffix
starts immediately after the selected head
representation. The funding inequality pays the
actual prefix and keeps the full right layout at
most \(n\). The raw marker and suffix inputs have the
same public offsets for every width. All head reply
and relabeling rules apply to the actual selected
mode, and the suffix uses its selected width and
rank parameters for both roles.

Begin with the incoming suffix width and select a
strictly better probe bound only when the whole
communication bound fits the incoming ceiling. This
compares full prices even when changing suffix width
changes the feasible head mode. The inherited plan
therefore supplies both uniform asymptotic bounds.
There are \(O(\ell)\) widths; their exact local rank
counts and priced layouts fit the same
\(O(n^\theta\operatorname{poly}(\ell))\) public work
charged above. The unchanged data encoding and
decoding algorithms apply to the selected parameters.

## Using the singleton layout in a selected suffix

Use the selected head, cut and width from the prior
width menu. Apply the singleton rule in proof.md to
that suffix, retaining its chosen ranks and query
projections. Its right length can drop by one bit
when it has exactly one complete word. Compute the
head's funded gate with the new actual right suffix
length \(R\). If funding becomes possible, the funded
head charges weakly decrease, by the preceding
strict funded-mode comparison. Otherwise the head
retains its price. Both cases preserve the complete
price ceilings while using the actual right offset
for the suffix. The real raw marker and all raw cuts,
trailing positions and uploads are unchanged.

## Using the single sum in a selected suffix

Retain the previously selected head, raw cut, suffix width
and all ranks, applying the new direct sum field to any
two-word suffix block. This releases \(b_t-1\) right bits,
or \(b_t\) when that pair was the entire nontrivial prefix.
Recompute the funded-head gate from the actual suffix right
length. Its saving weakly increases, so any newly possible
funded head has the proved better probe and reply charges.
Price the short ordinary prefix and direct singleton as
above. These changes either improve or preserve both whole
bounds and the exact state cap. The same shared masks,
raw and physical offsets, and correction arguments apply.

For the earlier comparison below, use the baseline plan,
whose exact resource charges are no smaller than the
chosen plan's. The bounds below may further use \(2\ell\)
as a common upper bound on the baseline uploads.

For comparison, the earlier multi-block width-\(b_1\) route
has bounds
\[
\begin{aligned}
 T_{\rm parent}&= b_1+2e_{m_1}+2+(5/2)(3b_1+G(e_{m_1}))m_1^\theta,\\
 C_{\rm parent}&=2\ell+b_1+(5/2)(3b_1+2)m_1^\theta .
\end{aligned}
\]
Since \(b_*<2b_1\) and \(M\le m_1\), each head variable
term is at most twice the corresponding coefficient
multiplying \(m_1^\theta\) with its factor \(5/2\) removed.
The variable saving in each comparison is at least
\((33/2)\ell m_1^\theta\) before charging the suffix.

When \(r\ge2\), write \(\ell_t=\lceil\log_2(r+1)\rceil\)
and let \(b_t\) be its local record width and \(m_t\) its
word count. Then \(2\ell_t\le b_t\le11\ell_t\le11\ell\),
\(m_t\le r/b_t\), and
\(G(e_{m_t})\le9\ell_t+14\le16\ell_t\).
The suffix variable part, for both probes and reply bits,
is at most
\[
 (5/2)(3b_t+G(e_{m_t}))m_t^\theta
 \le (55/2)(11\ell)^{1/4}m_1^\theta
 \le (33/4)\ell m_1^\theta .
\]
Here \(\theta>3/4\), \(r<M\le m_1\) and
\(11\cdot 10^4\le81\ell^3\) for \(\ell\ge17\).
The same estimate covers the zero variable term at \(r<2\).
The suffix additive probe part is at most \(13\ell+2\)
and its reply-only additive part at most \(11\ell\).
The head query header is at most the parent's header bound.
After adding its one marker and subtracting the parent's
trailing charge \(11\ell\), the additive increases for
probes and communication are at most \(2\ell+3\) and
\(1\), respectively. The remaining variable saving is at
least \((33/4)\ell m_1^\theta\), greater than either
increase. Both explicit whole bounds strictly improve
at every switched length.

For the final selected cut the head has bit volume \(bM\)
and the suffix has volume \(r\). Their chosen widths are
\(O(\ell)\). Apply the local codec and transform setup
charge at those lengths and copy the singleton field once
where present. Deterministic setup costs \(O(n\ell^2)\).
The basic offsets and scheduling use a fixed polynomial
in \(\ell\) bit operations. The public exact price calculation
has the separately charged cost above. The same bounded-address word and list
calculations on one head and one smaller suffix give
\(O(n^\theta\operatorname{poly}(\ell))\) total server and
client online work. The local proofs account for every
address, probe, response bit and decoded field. Constantly
many components and a shared upload do not increase any
stated growth index. This composition is the outer protocol.

## Optional compact odd-ring layout under the exact role caps

At n>=65536 include the complete preceding exact-state
protocol as an offer. The additional offers partition the
database into words of width b in {8,9,10}, dyadic cubes,
and its genuine raw remainder. They are considered only
when every cube dimension is at most 22. A direct cube
replies with its entire raw block from the left and
stores nothing on the right. For a coded dimension q
use the earlier rank-window base d0 and the deterministic
greedy generator, with also an optional rank d0+1 using
a fixed twelve-column rank-four prefix when it fits.
That prefix is the kernel of the eight-row check matrix
whose columns as integers are
(1,2,4,8,16,32,64,128,179,188,93,118).
Its first eight columns are the identity; the last four
free positions give a systematic kernel basis. Verify
the exact full generator rank before retaining either
option. The rest of the columns follow the deterministic
least-column conditional-weight minimization.
All arithmetic on database words uses the odd ring
of order 2^b+1, in which every power of two is a unit.

Use h=min(b,q), a high bin count G=2^(q-h), and a
stripe consisting of original raw words whose low
h coordinate bits are zero. The left state stores all
original bits. In the right preprocessing input X'
set the stripe to zero before its Walsh transform.
For each fixed high coordinate of the spectrum, the
sum of all 2^h low coefficients is zero. This follows
by summing the low characters, as the only surviving
raw low coordinate was set to zero.
For a full bin this implies an absent label among
0,...,2^h-1. Otherwise each candidate would occur
exactly once, with nonzero sum 2^(h-1)(2^h-1)
modulo 2^b+1. Use the resulting h-bit label and
rank all fields around it in b bits.

Independently compute the public raw offset set E as
all masks disjoint from some nonzero generator word.
For each f in E and each candidate nonzero syndrome z,
let B_f be the span of the original columns at f's set
bits. Pick the least nonzero z with the fewest B_f
containing it. Omit exactly the f with z outside B_f.
Every masked syndrome at that f lies in B_f, so a
full request at z never needs an omitted frequency.
The zero-rank mode instead uses z=0 and an empty
omission set. A partially omitted bin with s surviving
values uses e=ceil(log2(s+1)) bits for its absent label
and b bits per surviving rank. An empty bin stores
nothing. The sorted omission list gives the actual
dense field addresses and packed group prefixes.

For a coded cube, each server receives the projection
of its mask onto the cube dimension. With i=x XOR y,
the left returns every b-bit word at x XOR f for
f in E and the complete original stripe, charging
both arrays. A deficient y belongs to E, so its
left reply already contains the requested word.
With a full right mask answer with the K=2^(q-d)
frequency values whose masked syndrome is z. Given
i, the signed Walsh average is the sum of the X'
words at i XOR (a AND y) over generator words a,
weighted by the syndrome sign of their selector.
For nonzero a the left array contains the corresponding
x XOR (y AND NOT a) word. Set that correction to zero
when its raw position is in the public stripe, and use
its original value otherwise. This gives the exact X'
target. For a target on the stripe take its original
value from the unconditional stripe array. Both roles
receive uniform local masks regardless of this case.

There are at most J=K/2^(h-A) touched bins, where A
is the rank of the first h original columns. Charge
the J largest label widths and bK field probes. The
state charge is b(M-|F|) plus the sum of actual
label widths. Split a canonical spectral reply into
batches of up to 2^(b-1) fields. For a batch of k
fields use a unary count of the c sentinel values,
then their e=ceil(log2 k) bit ordinals and the other
b-bit fields. The unpadded length is
(c+1)+ce+b(k-c)<=bk+1 since e<=b-1. Pad to that
fixed length and parse from the known counts. Add
all raw stripe and translated-offset bits, the direct
remainder and both genuine uploads at the greatest
coded dimension. Direct cubes need neither a right
reply nor any part of the shared mask. For a target
in a coded cube, zero-extend its local index to the
greatest coded dimension and sample one uniform mask
there. Send that mask and its XOR with the extended
index to the two roles. Each coded cube uses only the
appropriate low-coordinate projection. If the target
is handled directly, use zero as the extension.
Every field start and list geometry is fixed by n.

Each proposed width has three complete offers from
the probe, communication and right-size local
priorities. An offer must have communication and
physical right size within the preceding complete
plan's own prices. Include that plan and take the
lexicographic minimum (T,C,right size). The selected
physical left stays n, right stays at most n, and
neither prior T nor prior C increases. The earlier
protocol also covers all smaller lengths. All extra
options have fixed bounded dimensions and exact
public data-independent calculations. The ordinary
Walsh butterflies, packed labels, unchanged masked
addressing and signed client work fit the existing
uniform resource envelopes. The roles' complete
views remain deterministic functions of their
own uniform mask and encoded state.

## Additional fixed odd-ring record widths

Extend the compact menu with record widths `b` equal to
6, 7, 11, 12, 13, 14, and 15. For each new width, divide
`n` by `b` and use the binary partition of the
quotient and the genuine remainder. Reject that offer
if the quotient has bit length over 23. Below 65,536
bits use the incumbent directly. The previous compact
or head-and-suffix choice stays a complete offer at
every length.

For each width use the same direct and encoded local
cube options, and make three whole offers using the
same priorities as for widths eight through ten. The
odd modulus `2^b + 1` makes every power of two a unit
at all seven widths. The zero stripe, missing labels,
fixed-syndrome omissions, mask projections, and
canonical batches therefore use the preceding proof
with the new `b`. Every actual field and start is
still charged. In particular, the two shared uploads
are sized by the largest encoded local cube, and
the unconditional raw stripe and remaining raw bits
are part of each whole offer.

Discard any new whole offer whose exact communication
quote or physical right state exceeds the previous
selected protocol's corresponding price. Among survivors
and the incumbent minimize the triple (probes,
communication, right state). Thus the new maximum
probe quote, whole wire quote, and physical right size
are bounded by those of the incumbent. The left still
uses exactly `n` bits, so both roles have at most `n`
bits for every database. Choice depends only on length,
and the marginal full-view privacy and exact answers
are those of the chosen construction.

The finite widths and bounded cube dimensions leave
all six uniform resource envelopes valid. Parameter
and layout work is charged using the same bounded
enumeration as the preceding compact menu. The wider
range can use input lengths close to a single power of
two in its own record units while avoiding excess
encoded-state metadata or packet overhead. Particular
strict numerical cases are separate replay observations.

## Complete compact offers using additional bounded ranks

In every offered compact width retain its direct option
and both previously available generator candidates when
defined. On each cube of dimension `1 ≤ q ≤ 18`, also
consider ranks `1 ≤ d ≤ min(6, q)`. Ordinary candidates
use the previous Walsh conditional-mean column algorithm.
For `q ≥ 12` and `d ≥ 4`, also consider the earlier
rank-four kernel prefix followed by the same conditional
step in dimension `d`. Its prefix occupies the same
first four generator coordinates. Discard any candidate
whose final columns fail to span all `d` coordinates.
Full column rank is the only rank hypothesis in the
affine correctness calculation. The new local prices
enumerate the distinct raw offsets and safe omitted
frequencies from the actual resulting columns, choose a
fixed nonzero syndrome by the established span count,
and compute the exact physical label sizes. No earlier
moment upper bound is used to price these particular
local layouts.

For each width and each of the existing three priorities,
build a whole offer with these additional local choices.
The charged raw stripe and unsigned direct words, the
signed affine recovery, and both query projections are
as in the preceding construction. Compute the maximum
coded dimension after making the choices so that a rank
or direct-mode change pays its true shared upload size.
Keep the preceding selected complete protocol. A new
offer can be used only if it fits that protocol's actual
communication and right-side state ceilings, with the
lexicographic comparison enforcing its probe ceiling.
Each role therefore still holds at most `n` actual
bits for every input database.

This enumeration applies only to bounded cube
dimensions and uses public lengths. It respects the
same uniform setup, online, and client envelopes even
when all the new candidates are constructed before
choosing the final plan. No strict finite result is
needed for the uniform bounds.

## Exact choice among complete compact cube combinations

For each of the existing bounded record widths, consider
all combinations of the previously defined local direct
and encoded options. The options and their local encoded
arrays are the same as in the preceding rank menu.
Process cubes in descending public dimension. Initialize
the probe and communication counts with the direct tail
and initialize state at zero on the right. Keep a flag
for whether an earlier cube was coded. For the first
coded option add the two uploads of its dimension to
communication and set the flag. As later cubes are
smaller, their masks are projections of those same uploads
and no additional upload is charged.

Maintain nondominated prefixes separately for the two
values of that flag. Within a flag, discard a prefix
when another has at most as many probes, communication
bits and right-state bits. Every common continuation has
the same future increments for both prefixes because
whether its next coded cube incurs uploads depends only
on the flag. Thus this discard preserves a dominating
completion. Equal triples can retain either public choice.
Discard prefixes whose coordinates already exceed the
preceding complete candidate's corresponding bounds,
since all increments are nonnegative.

Among the remaining complete plans and the incumbent,
minimize (probes, communication, right state). For each
width this prices the best feasible combination of its
local modes, including configurations that the three
previous local priorities can miss. The left array is
still `n` bits and the right is within the previous
right size. The intervals, state offsets, and deterministic
reply lengths are public functions of `n`. Both full-view
privacy and exact recovery follow from the chosen
layout and the same shared uniform masks.

Cube dimensions stay at most 22, and both the number
and sizes of all local option lists are bounded
independently of length. The prefix enumeration,
dominance comparisons and retained layouts add bounded
public work. At lengths outside this menu and below
65,536 bits the previous construction is preserved.
The same six uniform envelopes remain valid. Replayed
finite strict examples are accounted for separately.

## Public reordering of compact low coordinates

For a coded cube where the bin height h equals the record
width b and b < q ≤ 18, offer additional ways to designate
the first h frequency coordinates. For each distinct code
column, along with zero, start from its span. Adjoin a
column outside the current span that maximizes the number
of actual columns contained in the enlarged span, with
the original order breaking ties. Stop when at least h
column positions lie in that span. Choose the first h of
those positions, and place those coordinates first,
retaining the relative order both there and among the
remaining positions. The original order is still an offer.

Under a coordinate permutation, the code words, raw offset
set E and safe omitted frequency set F all permute in the
same way. Cardinalities and the public minimizing syndrome
are unchanged. A group of spectral slots in the new order
is determined by the projection onto the remaining
coordinates. Its omitted field count is computed from
that projection of F. Each label therefore has its
actual new width. The touched group bound uses the rank
A of the chosen low columns, since a nonempty masked
fiber has at least 2 to the power h − A elements. Charge
the same stripe cardinality, all distinct raw offsets,
all spectral fields, and the largest J actual label widths.
The wire quote does not change for a reordered local mode.

Build both the raw correction offsets and the addressed
right layout in the new public order. Zeroing the input
stripe indexed by zero in the designated low coordinates
again gives zero sum in each full spectral bin. The right
code and mask equations use the same permuted columns.
The earlier signed recovery and the raw reply for ordinary,
stripe and deficient targets hold for every data word.
All state starts remain fixed by length and the public
choice. There is no query-dependent choice of coordinate
order.

The exact prefix optimizer compares the resulting complete
width offers under the preceding probe, communication and
right-state caps, preserving the incumbent. The two roles
retain their n-bit bounds. The finite coordinate search and
exact address computation add bounded public work and
preserve all six uniform resource envelopes. The separately
replayed strict cases use the new physical labels.

## Compact bins with one possible exceptional occurrence

For an additional coded mode with b < q ≤ 20 use bin
height h = b + 1 and zero the corresponding genuine
low-coordinate stripe before the right transform.
The true stripe supplied by the left now has 2 to the
power q − h words. The same affine and direct-stripe
reconstructions prove correctness, with no query
or setup dependence on the chosen target.

Let Q = 2^b + 1 and s be the number of retained slots
in a bin of 2 to the power b + 1 slots. For s < 2^b use
the earlier missing-label codec with the actual shortened
label, including the zero-slot case. Otherwise some
b-bit label occurs at most once. For a partially absent
bin this follows by counting the 2^b possible labels.
If a full bin had each such label at least twice, each
would occur exactly twice and the remaining canonical
value would be absent. The sum of those residues is
(Q − 2)(Q − 1), congruent to 2 modulo Q, which conflicts
with the actual zero sum of the full bin.

Store a flag, the b-bit label, and an exceptional ordinal
only when the label occurs once. In that case omit the
exceptional physical field and reconstruct its value
from the header. All remaining fields use the ordinary
b-bit order-preserving rank map that skips the label.
When the label is absent, store all s ranked fields.
Let e be the least bit width for indexing s slots.
The reserved size in both cases is b times s plus
1 + max(b,e), with zero padding if required. A singleton
header reads at most b + e + 1 bits, and an absence
header reads b + 1. Store bin starts from the public
retained counts. Rank positions adjust by the existing
omitted set and, after reading the header, by the
possible exceptional ordinal. A bin header can be reused
for every selected slot in it.

Compute actual metadata sizes from the retained counts.
Use the exact rank of the first h columns for the
number of touched bins, charge the largest such metadata
costs, and charge at most b bits per returned field.
The same canonical packet price applies, with the
smaller genuine stripe fully charged. Complete mode
combinations compare actual wire and right-size prices
against the incumbent and minimize probes within those
caps. The original complete protocol remains a candidate.
All extra dimensions and widths are bounded. The six
uniform work and space envelopes and full-view privacy
thus carry through, with measured examples reported
separately from the exact guarded proof.

## Compact larger bins with several possible exceptional occurrences

For selected bounded compact modes also offer heights
h = b + t with t equal to two, three or four and h ≤ q.
The right encoder zeros the stripe for that larger height.
The left always pays the whole genuine stripe at that
height in addition to all translated raw offsets.

Write Q = 2^b + 1, M = 2^b, and V = 2^h for this bin.
For fewer than M surviving fields keep the earlier
shortened missing-label code. For s surviving fields
between M and V − 1, the least multiplicity among the M
candidate b-bit labels is at most floor(s/M). For a full
bin it is at most 2^t − 1. Otherwise every one of the M
labels would occur exactly 2^t times and there would be
no sentinel value. The sum would be 2^(t−1) times
(Q − 2)(Q − 1), congruent to 2^t modulo Q. The odd
modulus cannot divide a power of two, in contradiction
with the zero sum of that full bin.

Let c_max be that bound on occurrences, let e be the
smallest width indexing the s retained positions, and
let k be the smallest width storing counts through
c_max. Write the b-bit label, the k-bit actual count c,
and the c increasing e-bit positions of the label. Omit
the physical field at each such position and otherwise
store the ranked b-bit field that skips the label. All
positions in the list recover the label directly.
Remaining addresses subtract the number of earlier
exceptions from their preceding retained ordinal.
The reserved length for the bin is
b times s plus b + k + c_max times (e − b).
The inequality e ≥ b holds when s ≥ M, so the actual
record fits that length for all c ≤ c_max. Pad to the
reserved width. Bin starts depend only on the public
retained counts. Reuse the header for all addressed
fields in the bin, charging up to b + k + c_max times e
header bits. Charge the ordinary b bits per selected
spectral field even when the header supplies one.

The exact low-column rank still bounds touched bins by
the masked fiber argument. Every complete choice pays
all its raw, framing, upload and metadata costs and
keeps the previous complete candidate. It is selected
only within the previous communication and actual
right-size ceilings, and the resulting complete probe
bound cannot increase. All modifications are bounded
length-only choices that preserve perfect correctness,
single-round privacy and all six uniform bounds. The
separate price replay records representative finite cases.

## One exact subset rank for exceptional positions

For every larger-bin format keep its existing label,
count bound, raw stripe, and retained field set as a
local choice. In an additional format encode the c
exceptional positions as one fixed-width rank among
all c-subsets of the s retained ordinals. For increasing
ordinals p_1 through p_c, this rank is the sum of
binomial(p_j,j) over j from 1 to c. Choosing the largest
possible p_c with binomial(p_c,c) no greater than the
rank, then continuing on the remainder, is its inverse.
For fixed largest p_c, the rank interval has length
binomial(p_c,c−1) by Pascal's identity. Consecutive
intervals and the empty-set base case establish the
exact range from zero to binomial(s,c) − 1.

Let B_c be the least bit width for this range, and
let k be the already charged count width. The physical
bin length is b times s plus b + k and the maximum
of B_c − b times c over all admissible counts. This
reserves room for each possible header, followed by
the b-bit fields excluding all marked occurrences.
The maximum header read charge is b + k plus the
largest B_c. Padding makes every next start public.
The right lookup returns the header label at each exceptional
ordinal. Other ordinal addresses differ by the number
of earlier members, as in the listed-position format.
The shortened missing-label mode at small retained
counts is the same as before.

The compressed metadata and existing format are both
eligible complete options. Use the exact projected-bin
touch bound and largest metadata prices, together with
the raw stripe and translated corrections, selected
canonical fields, packet bits and genuine uploads.
The prior complete protocol is always available. The
comparison fits its physical right size and actual
communication and minimizes probes under those caps.
All heights and widths remain bounded, including the
work for exact binomial comparisons. This preserves
the joint uniform envelopes and all private recovery
identities. The finite prices are a separate replay.

## Three more heights for ranked exceptional positions

The exact subset rank also offers h equal to b plus five,
six or seven when h ≤ q ≤ 20. For a full bin the zero-sum
proof still supplies an ordinary label with at most
2^t − 1 occurrences, since Q remains odd and the excluded
equal-multiplicity sum is a nonzero power of two.
Partial bins use the same floor count. No storage or
probe estimate substitutes a count measured on sampled
data for that deterministic bound.

The exact binomial widths and maximum fixed reservation
are evaluated with these larger count ranges before
selection. The larger low projection allows a smaller
charged genuine stripe. The low-rank projection must
still pay for every possible touched metadata header,
so a proposal is used only when its whole resource
combination fits. The previous selected layout is a
complete alternative. Actual wire and right-size limits
are tested before minimizing the complete probe bound.
The construction is the same deterministic exact private
protocol with additional finite choices and retains all
six uniform envelopes. No fitted finite properties are
part of those claims.

## Complete probe debit over the actual projected cosets

Retain the already selected compact layout. When a bin
uses subset-ranked exceptions, its metadata debit can
be charged for the groups that a full-rank right mask
can actually touch. The pricing below maximizes a
pointwise safe group debit over all public mask types.
It does not use database-dependent information.

Let B be the span of the actually masked low columns
and r its rank. In a touched bin the affine low fiber
has exactly L = 2^(h−r) selected frequencies, all of
which are retained. For s retained slots with c
exceptional occurrences, at least max(0,c+L−s) of the
selected fields are reconstructed directly from the
header. These cost no b-bit field probes. For a large
bin compute a safe extra debit over b probes per
frequency as b + k plus the maximum of
B_c − b times max(0,c+L−s) over every allowed c.
For a small nonempty bin use its shortened label width.
A bin with s < L cannot be touched.

The possible low spans are exactly those obtained by
starting with zero and closing under adjoining any of
the low columns. For each such span enumerate the
high mask. Keep that case only if the high masked
columns together with B span the full parameter space.
A high bin has a low completion exactly when the
syndrome minus its high contributions lies in B.
Expand that indicator by averaging its characters
over the annihilator of B. Thus the sum of the debit
over the actual touched bins is obtained by Walsh
coefficients of the group debit array, evaluated at
the masked high characters with the syndrome signs.
Taking the maximum over these public cases bounds
the true worst-case probe overhead. It can never
exceed the former bound using the largest metadata
charges without checking whether they can co-occur.

Use this upper bound only for the already selected
ranked-position cubes. All real state storage, queries,
and replies remain as in the encoded layout, so the
complete C and right-state caps and the privacy proof
are unchanged. The added rank and Walsh calculations
are finite and bounded in the same dimensions. The
formal whole probe estimate is monotone with bounded
public additional work. Measured strict values appear
separately in the exact replay.

## Compact alternatives below the incumbent head switch

For n below 65,536 bits, compute the preceding local
component's selected width and genuine word count.
Use its existing exact two-word and singleton right
length, shared header charge, and complete probe and
reply prices. Charge the pair of uploads at the
largest dimension in its binary word partition. The
maximum dimension is zero for an empty or singleton
partition. This gives the complete incumbent at every
small length, including the raw direct cases.

Now also offer the previous compact widths with their
binary partitions, exact ranked-bin choices, explicit
genuine remainder, and shared-mask prices. Apply the
same whole-state and communication guards against the
actual local incumbent. Include that incumbent before
taking the minimum probe quote. Both server states
therefore still fit n bits, with the left storing the
actual database. The existing raw stripe and affine
recovery proof applies to any chosen compact assignment.
No case changes the individual uniform marginal masks.

Above the switch the preceding complete layout and
projected metadata price remain available as before.
The extra lengths belong to a fixed bounded interval,
and all their options use the same exact local
arithmetic and charged setup and online operations.
This preserves the six uniform bounds. Finite strict
counts are checked separately from the guarded proof.

## A further fixed nineteen-bit compact width

Also offer width nineteen in the exact compact selector.
Use the quotient, true remainder, binary cube partition,
and same bound on the largest coded dimension. All
local direct and existing compact choices at that width
are priced using the actual rank, safe omitted-field
metadata and right array. For a cube dimension below
nineteen the ordinary compact bin height is limited by
the dimension itself. All word algebra uses the actual
odd modulus 2^19+1.

The incumbent complete protocol remains an offer.
Each new probe price pays the actual addressed headers.
Its wire price includes both genuine uploads, all
canonical packets, and every raw stripe and tail bit.
It is eligible only inside the actual earlier
communication and right-state caps. The probe minimum
cannot increase. The additional width is fixed and the
compact cube dimensions are bounded, so all six uniform
envelopes and the exact full-view privacy remain valid.
Measured strict examples are separate from the formal
guard and use the actual selected complete geometry.

## Compact head and remainder using different record widths

At a public length also offer a compact first cube of
width b0 followed by a compact remainder partition at
a different width b1. Both come from the existing
fixed widths including nineteen. For b0 use the largest
power-of-two word count fitting at that width, with a
cube dimension from five to twenty. The remainder
is priced at b1 with its own binary word partition and
all genuine leftover bits. Its largest cube dimension
is at most twenty. Every cube is an existing literal
direct or encoded option at its own field modulus and
height. The first cube is physically first, followed
by the specified remainder partition.

For pricing, process all components in descending
cube dimension regardless of physical bit offset.
The first coded component pays the whole upload pair.
This is the largest coded dimension of that complete
combination, even when it lies in the remainder.
Sample one uniform mask there and XOR with the
zero extension of the requested target's own local
index. Direct targets use zero displacement. Every
encoded component uses the appropriate low
projection. The physical offsets and reply boundaries
are already public, and the single-role marginals
remain uniform as before.

The prefix dominance comparison is performed separately
according to whether a preceding component has paid
the uploads. Within either state all shared future costs
are identical for a fixed continuation. This prices all
complete choices of local modes for the offered widths,
including both masks and the genuine remainder. Every
whole candidate is subject to the previous communication,
probe and actual right-size ceilings. The immediately
preceding protocol is also available, with both role
states bounded by n.

Only fixed widths and bounded dimensions are added.
The exact signed or direct decoder at an actual target
uses its own component and ring. Complete one-server
views, round structure, and all six uniform resource
bounds follow for the selected public choice. The
finite strict prices in validation are observations.

## One-bit public rule for the right query's syndrome

At the exact pure length b times 2^q with
b in {6,8,10,12,15} and 9 ≤ q ≤ 13, also offer
the corresponding fixed rank-three chart in
adaptive-syndrome-columns.txt. Its masked coset
has syndrome z0 when the first coordinate of
the second mask y is zero, and z1 when it is
one. Both are entries of the fixed row. This
choice is computed by the second role and by
the client from the same mask y. It needs no
additional message. The left role uses the
same literal raw union of that chart and the
actual zeroed stripe.

To find safe omitted frequencies, write f0 for
the first bit of f, c0 for the first column and
V for the span of all remaining columns at
coordinates where f has bit one. If y0 is zero,
the possible syndrome sums at this frequency
lie in V. If y0 is one, they lie in V+f0*c0.
Therefore a frequency can be omitted whenever
both z0 and z1+f0*c0 lie outside V. The explicit
layout obtains these two tests from the same
dual subcube omission criterion on the remaining
columns. For f0=0 intersect the omission sets
for z0 and z1, and for f0=1 use z0 and z1+c0.
This is sufficient even without testing which
compatible masks have full rank. All returned
frequencies are present in the encoded array.
The table records the largest fixed-syndrome
count under the usual span-absence test and the
new safe count, verified separately for each chart.

The second role returns its actual masked
coset only on full masked rank. Its signs and
the client's correction signs use the same
selected syndrome in the signed recovery
identity. On deficient rank the left raw
reply still contains the target as before.
For stripe targets use the actual raw stripe
answer. The two q-bit masks remain uniform
separately for every target, and the full
view of each role follows from its own mask,
public plan and fixed state.

Offer ordinary height min(b,q) and the established
ranked heights b+t for 2 ≤ t ≤ 7 when they fit.
All correctable fields, stripes, raw addresses,
metadata debits, packets and both uploads are
charged before comparing the complete offer to
all three incumbent prices. All changed charts
have fixed bounded dimension and width, so they
preserve the joint uniform bounds.

## Selected-coordinate syndrome on a larger rank-four chart

Also offer an adaptive pure compact cube of
dimension 15 at the same eligible widths and
bin heights. Use the existing unprefixed
greedy generator at rank four. The replay
binds the actual zero-based coordinate j=8,
with syndromes 14 and 6. The branch is the
actual right-mask bit y_j. The physical coordinate
order of both roles stays the same.

Delete coordinate j only to determine omission
safety. Write V for the span of the remaining
columns selected by f. If y_j is zero, a needed
frequency must have z0 in V. If y_j is one, it
must have z1+f_j*c_j in V. Thus the same pair
of span-absence tests specifies omitted
frequencies. Reinsert the bit f_j at the
original position when forming physical addresses.
The left still sends the full translated raw
union for that chosen generator and all needed
stripe words. The sign and deficiency proofs
use the chosen actual branch, as before.

Use the same true bin reservations, worst
metadata debits, whole packets and masks, and
compare the complete offer within the existing
T, C and actual right-state caps. Both masks
remain uniformly distributed and dimensions
and widths are absolutely bounded. These
additional options retain the existing joint
asymptotic resource envelopes.

## Adaptive local charts inside a selected mixed-width layout

Take the earlier selected mixed-width plan when
that plan specifies a head and remaining cubes.
Each coded component of dimension 9 through 13
or 15 may use its adaptive chart and its own
existing public word width. Its coded status,
bit interval and cube dimension are unchanged.
Compare its actual raw, communication and
right-state prices to the original component.
Mask uploads are already charged by the complete
mixed plan, so this local comparison removes the
two masks from the pure-cube quote. Any replacement
passes all three local caps and decreases the
local quote lexicographically.

The new complete price starts at the mixed plan's
complete price and adds each changed component's
three differences. It retains the actual final
raw bit tail and both shared uploads at the
public largest coded dimension. The whole plan
is selected only if its quote fits all three
complete prior caps and decreases their triple.
The previous pure and mixed alternatives still
apply when no changed plan is selected.

For each component the adaptive branch uses its
own selector coordinate in the low projection
of the right shared mask. The two complete shared
masks, physical order, and public reply boundaries
follow the previous mixed protocol. Every chosen
component has the actual masked syndrome and
charged left corrections needed for exact local
decoding. Each role sees a uniform shared mask
for every target, and computes its full view
from that mask and its fixed state. The additional
bounded local choices preserve all six uniform
resource envelopes.

## Mixed-radix canonical packets across the two record widths

On a selected mixed-width plan, including its
permitted adaptive component replacements, keep
the actual data states, probe addresses and shared
masks. Group the returned spectral residues into
one stream for each of the two possible widths,
in the existing order within a width. Their
lengths follow from the public geometry and the
masked ranks, which the client computes from y.
Deficient components contribute no residues.
Every raw stripe, raw tail and upload is unchanged.

A packet for public widths b_1 through b_k uses
exactly 1+sum b_i bits if
product (2^(b_i)+1) ≤ 2^(1+sum b_i).
Every residue is in its own canonical odd radix.
Accumulate digits in that mixed radix and pad to
the indicated length. Invert by successive
division and remainder by the known radices. The
width sequences and packet boundaries are computed
from the same public lengths on both ends.

First form maximal single-width groups of the
smaller width a, with a possibly shorter last
group. In each such group put as many larger-width
digits as will fit, or all remaining larger-width
digits if fewer remain. Form maximal single-width
groups from any larger-width residues left.
For an existing count k of width a, the exact
remaining larger-width capacity is the greatest j
with
\[
 (2^a+1)^k(2^b+1)^j \le 2^{ak+bj+1}.
\]
The two directed log bounds in the replay use
the integrated geometric series with positive
tail, yielding an integer interval for this
capacity. If the interval crosses an integer,
resolve by the exact displayed integer products.

The number of packets is no larger than if the
widths were packed separately. A maximal group
also has at least the previous capacity of
2^(b−1) for one width, and grouping same-width
components cannot increase packet count. For the
worst-case quote use the full-rank count on every
component. Removing larger-width digits cannot
add frames. Removing one smaller-width digit
either increases the spare large-digit capacity
of its existing last group or removes that
group entirely. The lost capacity is at most
one full larger-width packet, so total frames
cannot increase. Repeated deletions therefore
preserve the quoted upper count.

Only the one overhead bit per actual packet
changes in the complete wire. The raw values,
persistent encodings and private query views
continue to meet their joint bounds. All mixed
packet ranges are fixed and bounded. Their
complete arithmetic, addresses, and the client
conversion are charged within the same six
uniform envelopes.

## A single exact-width packet on bounded mixed replies

For an active pooled mixed reply, offer one
aggregate spectral packet when its full-rank
length is at most 131072 bits and is strictly
shorter than the complete pooled spectral
wire. Keep the complete earlier plan otherwise.
This changes neither data probes nor encoded
server state. The complete raw replies and
both shared masks retain their charges.

The digit tuples use the same public width
order as the two pools, with radices Q_i.
The aggregate needs exactly ceil(log2 P) bits
for P=product Q_i, since its canonical integer
lies between zero and P−1. An empty stream
uses zero bits. The signed public logarithm
intervals used for ordinary mixed packets
also bound the logarithm of this product after
adding the known integer widths. If their
ceiling values disagree, compute the integer
product and the bit length of P−1 directly.
This is the width of this canonical alphabet
encoding, with leading zero bits retained.

The actual masked ranks give the actual stream
lengths. Removing any residue divides the
product by its positive radix. Therefore using
the full-rank product bounds the actual packet
width in every mask branch. Both ends compute
the same actual lengths and width without an
extra header. At each binary split, combine
left and right integers u,v as u times the
right radix product plus v. A divmod by that
same product recovers the ordered pair. Apply
this rule down the public tree to recover all
actual residues and use the same signed local
decoders. The protocol still sends one reply
per role and preserves the complete-view
privacy argument.

Charge arithmetic at the actual intermediate
bit widths. Schoolbook multiplication and
long division cost at most quadratic bit work
per node in its width. At any tree level the
sum of widths is at most a constant times the
packet width, and there are O(log J) levels
for a packet of at most J bits. Temporary
addresses and record writes are also charged.
The fixed absolute cutoff on this optional
conversion preserves the six declared uniform
bounds with these actual costs.
