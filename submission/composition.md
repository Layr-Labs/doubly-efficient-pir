# A full record cube and one smaller suffix

For \(n<65536\) run the local protocol in proof.md directly.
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

## Selected direct tail and finite frequency omissions

After the previous selector chooses the true head, cut and
suffix width, keep those public values. Let \(m\) be its
original suffix word count. For a cutoff \(k\ge2\), retain
only the blocks of dimension at least \(k\). Their word count
is \(t=2^k\lfloor m/2^k\rfloor\). The \(r-b_t t\) raw suffix
bits after them are now genuine direct trailing bits. Send
them all from the left on every request. A direct-tail target
uses the same mask on both roles, as for an ordinary trailing
bit. The old and new tail lengths and all retained ranks are
public. Every retained block has dimension less than the
common mask dimension by the original \(m<M\) guard.

The retained right spectrum can omit any fixed frequency
that no full-rank query asks for. For the dimension-four rank-two greedy generator the sole
omitted frequency is \(6\). At all other dimensions or
ranks include every index. For an
entry \(f\) in the lists, the finite condition to verify is
that each full-rank mask \(y\) has some generator row \(c\)
with \(f\cdot(y\odot c)=1\) over the binary field. Check that condition on all sixteen masks of the fixed generator.
The deterministic replay does this from the public greedy
rows and verifies their rank. In deficient queries there
is no right field at all. Thus neither case needs an omitted
field. No database-dependent table is required.

Store the remaining canonical fields in the prior block
and index order and apply the existing sentinel codec to that
sequence. A retained index is addressed by subtracting the
number of omitted ordinal indices below it. There are only
a fixed number of such indices in the suffix, since the
dyadic block dimensions are distinct. This public arithmetic
does not incur probes into persistent data. With \(s\) surviving
fields the actual right suffix length is \(b_t s+1\) for
\(s>0\), and zero otherwise. Use its key width for the codec
and its one shared count header. Each retained block's
exact raw union and full-rank right field count are unchanged.
All omitted positions are absent from the field order
used after computing its selected frequencies.

Price the actual right suffix, the actual genuine trailing
bits, and the complete head gate \(r-R\ge q\). Include both
uploads and the marker in the full costs. The \(k=2\) offer
keeps all blocks above the two shortest sizes. Compared to the
preceding plan, receiving the singleton directly on the left
costs the same \(b_t\) bits, and receiving the pair directly
costs \(2b_t\) instead of its \(2b_t+1\) bound. The right
prefix shrinks with the removed fields and its key width
cannot grow. A mode change can only newly fund the head,
with the previously proved lower head bills. Therefore
this initial offer is within both preceding ceilings.

Test all higher cutoffs through the first making \(t=0\).
Choose the least tuple of full probe charge, communication
charge and actual right length among the tested offers within
the preceding communication ceiling. In particular the
probe bound cannot exceed that of the \(k=2\) offer.
If a newly funded head uses some saved right bits, charge
that entire label and head prefix. The usual state proof
therefore gives at most \(n\) bits on each role regardless
of the preferred cutoff. This one fixed omitted index and the logarithmic
cutoff menu fit the
charged public work and setup envelopes. The original
standalone path stays as in the preceding construction.

## Joint selection with complete physical prices

Use the preceding fully priced plan as an incumbent. Write
its certified total probe and communication prices as \(T_*,C_*\),
and its actual right length as \(S_*\). For each \(6\le q\le\ell\)
set \(M=2^q\) and \(u=\lfloor(n-1)/M\rfloor\).
Consider integer head widths \(b\) in
\[
 [\max(2\ell,u-4),\,\min(44\ell,u)].
\]
The cut leaves \(r=n-1-bM\) genuine suffix bits. For
each head dimension \(d\) from the existing local-rank
head menu, retain precisely the two integer guards
\[
 (2^d-1)3^q<M^2,\qquad M/2^d>q+1.
\]
For \(r\ge2\), consider the earlier default record width
and all integer \(b_t\) from \(2\ell_t\) through
\(\min(r,44\ell_t)\), where \(\ell_t\) is the bit length of \(r\).
Require \(m=\lfloor(r-1)/b_t\rfloor<M\).
For \(r<2\), take \(m=0\) and the conventional width one.

For each of these choices consider every direct-tail
cutoff \(k\) from two through the first cutoff that drops
all words, using just \(k=2\) if it already does. Compute
the retained canonical field array, its omitted ordinal
and exact sentinel key width by the preceding section.
The rank of each retained suffix block is its usual
public local rank at the candidate width and original
word count. Let \(R\) be the actual encoded right
suffix length. Use the funded head exactly when
\(r-R\ge q\). This prices the marker, all true trailing
bits, both uploads and all addressed fields at that
geometry. The right state costs \(bM+q+1+R\) in the
funded case and \(bM+1+R\) otherwise. The funded bound
follows from the gate. In the other case \(R\le r\)
gives the same \(n\)-bit cap.

Allow a move only if its total communication is at
most \(C_*\) and its triple of probe price, communication
price and actual right length improves lexicographically
on the current choice. Fix ties by keeping the prior
choice in a deterministic enumeration. The initial
triple is \((T_*,C_*,S_*)\). This keeps the eventual
total probe bound at most \(T_*\), the communication
bound at most \(C_*\), and the two physical states at
most \(n\) bits. An improved probe price can use more
right bits inside that cap. The choice changes the
public layout before either role encodes or queries.

There are \(O(\ell)\) head dimensions \(q\), at most
five head widths for each, at most five head ranks,
\(O(\ell)\) suffix widths and \(O(\ell)\) cutoffs.
Each price counts the exact translated union on the
candidate head and on its dyadic suffix blocks, with the
existing \(O(n^\theta\operatorname{poly}(\ell))\) charged
bound per offer. The polynomial number of offers thus
retains an \(O(n^\theta\operatorname{poly}(\ell))\) public
price calculation without reading either encoded state.
Only the chosen layout is encoded. The added deterministic
setup work is \(O(n)\), since \(\theta<1\).
The shared masks, genuine-bit translations and both
decoders use the selected geometry with the same
projection guard, so the established rank, recovery
and privacy arguments hold for every offer.

## A single ranked head with its DC coefficient removed

Once the previous joint selector chooses the head, retain
its true raw boundary, width \(b\), \(M=2^q\) words and
public injective rank-\(d\) generator. The admissible head
ranks have \(d\ge1\) and \(K=M/2^d>q+1\), and \(b\ge q\).
For an inherited initial head the dimension is at least
eight and \(d\le d_0+1\), where \(d_0=\lfloor(1-\theta)q\rfloor\).
The first bound follows from \((n-1)/(11\ell)\ge256\) at
\(n\ge65536\) and grows at larger bit lengths. Doubling the
initial cube only increases its dimension. The intermediate
exact-volume family also permits \(q=6,7\) at \(d_0,d_0+1\).
For \(q\ge6\), \(d_0\ge1\) by \(4\cdot3^q\le4^q\).
Also \(2^{q-d_0-1}>q+1\), since \(1-\theta<1/4\)
and \(2^{3q/4-1}>q+1\) starting at \(q=6\).
The remaining head menus enforce the same inequality
with the explicit integer guard.

On the right, compute the Walsh transform of the original
head words over \(Q=2^b+1\). Discard frequency zero. The
remaining \(M-1\) residues omit some value from
\(\{0,\ldots,M-1\}\). Choose the least such value
\(\lambda\), store it at width \(q\), and encode each
remaining residue \(u\) as \(u-\mathbf1_{u>\lambda}\)
in \(b\) bits. Frequency \(f\ge1\) begins at offset
\(q+b(f-1)\). The complete right head has
\[
 q+b(M-1)
\]
bits. Its suffix begins at exactly that new address.
The left still stores the genuine \(n\) input bits. This
right prefix is strictly shorter than both earlier right
head layouts, so \(S_R\le n\) and aggregate state is at most
\(2n\). The genuine marker and all raw offsets are unchanged.

For deficient right rank, return no head fields or label.
For full masked rank, select the spectral coset with
syndrome \(\zeta=(1,0,\ldots,0)\) in the public generator
basis. The \(d\) equations are independent, so it has size
\(K\). A zero frequency has zero syndrome and is excluded.
The right server reads and sends the \(q\)-bit label once,
then the \(K\) fixed-width ranked fields. The client restores
a residue from its rank \(z\) by \(z+\mathbf1_{z\ge\lambda}\).
Both sides know the head framing from the public rank and
their right mask. The client subtracts the same raw
corrections as before with the signed multiplier
\((-1)^{\zeta\cdot a}\) for selector \(a\).
The affine-coset identity follows by translating the
orthogonal subspace by one particular solution. It is
proved with the explicit index signs in proof.md.
At deficient rank the raw answer still contains the desired
word. Only lengths, public geometry and each role's own
mask feed the new routing and addressing.

The new head probe and reply charges are both
\(b(|E|+K)+q\), before the unchanged mask uploads and
raw marker. The previous funded head used
\(b(|E|+K)+q+1\). The previous ordinary head replied
with \(b|E|+(b+1)K\), which exceeds the new price
because \(K>q+1\). For the ordinary head's refined probe
bound consider its feasible sentinel-count class \(k=1\).
Its dense case has header two and per-field extra at least
\(q+1\). Its sparse case has \(h=q\), one bucket and
per-field extra at least \(2q+5\). Thus either corresponding
class allowance exceeds \(bK+q\). Its maximum bounds
the old right probes, and the new certified probe charge
is strictly smaller. Keep the same count-aware price for
the actual suffix. Both whole bounds and exact state
length strictly improve for every composed head.

The new head uses the same charged fixed-width odd-ring
transform and can find its absent value by marking the
observed values below \(M\) in a scratch bitmap and
scanning for the first unset bit. With addressed word
operations this takes \(O(M\operatorname{poly}(\ell))\)
and in particular \(O(M\ell)\) using one addressed write
per residue and one addressed read per candidate position.
Storing the full length and canonical labels uses the
charged grouped preprocessing envelope in setup.md. Setup discards
the scratch bitmap. The fixed-width right reads and the
affine elimination and signs retain the earlier online
bit-work charges. The original standalone path keeps the
prior exact-state layout.

## Omitting at least half the raw union as spectral positions

The previous head uses a fixed nonzero syndrome to omit
frequency zero. Keep its same raw boundary, width and
generator. For a frequency vector \(f\), let \(B_f\) be
the span in \(\mathbb F_2^d\) of the generator columns in
the positions where \(f\) is one. Then \(f\in E\) precisely
when \(B_f\) is proper. Indeed the kernel of the generator
restricted to those positions is the binary orthogonal
complement of \(B_f\). For every right mask \(y\) the
syndrome of \(f\) belongs to \(B_f\), since masking only
removes some of the contributing columns. Thus a fixed
syndrome \(\zeta\) excludes every \(f\) with
\(\zeta\notin B_f\), under every full-rank mask.

If \(\zeta\) is uniform on the whole syndrome space,
each \(f\in E\) is missed by the omission rule with
probability \(2^{\dim B_f-d}\le1/2\). Fix its bits in the
public order by conditional expectation, minimizing the
expected number of misses. For a fixed prefix \(\pi\) of
\(j\) bits, the number of completions in \(B_f\) is zero
if \(\pi\) is outside its projected span. Otherwise it is
\(2^{\dim B_f-\dim\operatorname{proj}_j B_f}\).
Sum these exact integers over \(f\in E\) to compare the
two possible next bits. Their remaining denominators
are equal. Resolve a tie by choosing zero. This leaves
at most \(|E|/2\) non-omitted entries of \(E\).
The omitted set
\[
 F=\{f\in E:\zeta\notin B_f\}
\]
therefore has size \(|F|\ge\lceil |E|/2\rceil\).
It is nonempty because \(E\) contains frequency zero.
The resulting \(\zeta\) is nonzero because zero belongs
to every \(B_f\), and \(F\) includes frequency zero.

Store the canonical transform at exactly the complement of
\(F\), in ascending order, and choose the least absent
label among \(0,\ldots,M-1\) as in the preceding codec.
There are fewer than \(M\) stored fields. The head has
\(q+b(M-|F|)\) bits, so the actual right state decreases
by \(b(|F|-1)\) from the one-field omission. An allowed
frequency \(f\) is decoded at ordinal \(f-|\{u\in F:u<f\}|\).
Compute that count by binary search in the sorted public
list. No omitted frequency occurs in the affine coset.
The corrected reply uses the same \(q\)-bit label,
\(K\) fixed-width fields and signed recovery for \(\zeta\).
Thus both certified prices are those of the one-field
omission, and neither the raw state nor the exact per-role
and aggregate caps increase.

This state saving is at least \(\Omega(n^{7/10})\) for
all sufficiently large composed lengths. Every chosen
head has \(d=\lfloor(1-\theta)q\rfloor+O(1)\). The
inequality \(3^5<2^8\) gives \(1-\theta>1/5\).
Thus eventually every mask of weight at most
\(m=\lfloor q/5\rfloor\) is rank deficient and belongs
to \(E\). In particular \(|E|\ge\binom{5m}{m}\).
A binomial variable with \(5m\) trials and success
probability \(1/5\) has a mode at \(m\), whose
probability is at least \(1/(5m+1)\). Therefore
\[
 \binom{5m}{m}\ \ge\ \frac{(3125/256)^m}{5m+1}.
\]
Since \(3125^2>2^7\cdot256^2\), the exponential factor
strictly exceeds \(2^{7m/2}\) by a fixed exponential
ratio. The eligible head widths are \(\Theta(\ell)\)
and the genuine suffix length is less than \(5M\), so
\(M=\Theta(n/\ell)\) and \(q=\log_2 M\). The positive
exponent gap absorbs these logarithmic factors and gives
the stated saving relative to the preceding right state.

The earlier exact generator construction and repeated
submask enumeration form the public list \(E\) with
\(O(n^\theta\operatorname{poly}(\ell))\) work. Each
span and each projected rank is computed by polynomial
bit work in \(\ell\) per entry. This pays for every
address, completion count, sorted list and query lookup.
Only the spectral fields and one absent label are
stored persistently. Setup's additional public work is
\(O(n)\) because \(\theta<1\). The final proof therefore
keeps the preprocessing and addressed online envelopes,
as well as one round and the same complete-view privacy.

## An exact-state alternative using narrower ranked bins

For \(n\ge65536\), retain the complete compacted-head
layout above and its exact probe, communication and
right-state prices as incumbent. Also offer the following
whole input partitions at integer widths
\(\max(3,\lceil\ell/3\rceil)\le b\le\ell\).
Make \(m=\lfloor n/b\rfloor\) words and a genuine trailing
part of \(n-bm\) bits. Split the words by their descending
dyadic powers. Each block either uses its direct raw
reply or the ranked spectral layout below. A raw block
is stored only in the left database and returned from
there in full. Trailing bits are also returned in full.
The left state remains exactly the original \(n\) bits.

For a cube of \(M=2^q\) words, try ranks from
\(\max(1,d_0-1)\) through \(\min(q,d_0+3)\) under
the ordinary conditional-moment injectivity guard.
Choose the same fixed syndrome and set \(F\) as in the
compacted-head proof. Set \(h=\min(b,q)\) and partition
the logical spectrum into \(G=2^{q-h}\) consecutive bins
of \(2^h\) slots. Discard the known frequencies in \(F\)
from their bins. In each bin reserve its local slot zero
as canonical at \(b+1\) bits if it survives. Its other
slots omit at least one label in \([0,2^h-1]\), because
there are at most \(2^h-1\) of them. Store the least
missing label at width \(h\), then the surviving slots
in order. Ordinary slots are ranked at width \(b\).
An empty bin still stores its \(h\)-bit label.

Let \(G_c\) be the number of surviving canonical slots.
The full right array of this cube has exactly
\(b(M-|F|)+hG+G_c\) bits. Its absolute public address
is given by preceding bin labels, preceding surviving
slots and one extra bit for each preceding surviving
canonical slot. For a bin beginning at logical index
\(v\), its label offset is
\[
 h(v/2^h)+b(v-|\{f\in F:f<v\}|)
       +v/2^h-|\{f\in F:f<v,\ f=0\bmod 2^h\}|.
\]
For a selected surviving frequency \(u\), replace
\(v/2^h\) in the label part by
\(\lfloor u/2^h\rfloor+1\); use \(u\) in the surviving
slots term and \(\lceil u/2^h\rceil\) in the canonical
count. Binary searches in the sorted public omitted
list and its canonical subset give the two counts.
Every selected residue has its correct addressed width.

At full masked rank the fixed-syndrome coset has \(K\)
frequencies, all surviving. If the first \(h\) columns
have rank \(A\), each touched bin has at least \(2^{h-A}\)
fields. Set \(J=\min(G,K/2^{h-A})\). The quotient is
integral by \(d-A\le q-h\). Charge head-like raw
probes \(b|E|\), at most \(bK+hJ+\min(J,G_c)\)
right probes, and \(b|E|+(b+1)K\) reply bits using
canonical residues. Read each touched bin's label at
most once and keep it in transient query memory. At deficient rank there is no right field;
the target word is in the raw offset union. At full rank
use the same affine signed correction in the original
odd ring. The chosen state and fixed syndrome depend on
the public layout, whereas labels depend on the data.

For that block allow the ranked offer only when its
right bits fit \(bM\) and its reply charge is at most
the raw block's \(bM\) bits. Choose the least tuple of
probe, reply and state prices, retaining the raw mode
on a complete tie. Sum the selected bills, trailing
bits and two uploads of the maximum dimension among
encoded cubes. Draw the corresponding shared uniform
mask and use the standard low projections. For a target
in a raw block or trailing part set \(y=x\).
Concatenate the stored right arrays and the reply components
in public descending cube order. The exact component
lengths give every right base address. The client knows
each left raw count, the right rank of every encoded
cube from its own \(y\), and the fixed spectral field
width. It can therefore parse both replies without
framing bits. Each full one-server view is a deterministic
function of its own uniform mask and stored state.
Both states fit \(n\) bits.

Compare each whole partition with the original compacted
incumbent. Use a partition only within the incumbent's
communication and actual right-state ceilings. Among
these and the incumbent choose the least triple of probe,
communication and right-state charges, retaining the
earlier geometry on a tie. This preserves the incumbent's
bounds and its eventual right-state advantage over the
one-DC predecessor. If no alternative wins, use exactly
the original protocol and charges.

The generator and omission planning for a fixed offer
costs \(O(n^\theta\operatorname{poly}(\ell))\) bit work,
by the same repeated submask bounds summed over the
dyadic scales. A polynomial number of widths or ranks
preserves that envelope. Actual raw direct copies and
all spectral and ranked output cost polynomial work
per charged probe or reply bit. The packed setup in
setup.md covers the chosen bins as well as the incumbent.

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
where present. Deterministic setup uses the grouped algorithm in setup.md.
The basic offsets and scheduling use a fixed polynomial
in \(\ell\) bit operations. The public exact price calculation
has the separately charged cost above. The same bounded-address word and list
calculations on one head and one smaller suffix give
\(O(n^\theta\operatorname{poly}(\ell))\) total server and
client online work. The local proofs account for every
address, probe, response bit and decoded field. Constantly
many components and a shared upload do not increase any
stated growth index. This composition is the outer protocol.

## Rank choices under the whole partition budget

For each width of the narrower partition, start from its previous
local choices. Keep the corresponding complete plan as an offer.
Each dyadic position also offers a direct raw block and every
previously considered eligible rank. Price a coded block from the preceding formulas
and its actual omissions, even if its right fields alone use more
bits than the raw block. This local size comparison is unnecessary
when the protocol commits only to a complete layout. The left
always stores the n input bits and the right concatenates exactly
the physical blocks of the chosen plan. Direct blocks have empty
right state. The known logical partition and the actual prefix
sums locate every field, including when another block uses less
space than its raw bit volume.

At each public width consider the start plan and each plan obtained
by replacing the offers at at most two distinct dyadic positions.
For a plan, take the exact sum of probe, communication and right
length bounds already established for its component choices. Include
the direct tail in the left probe and reply, and use two masks of
width equal to the largest retained coded dimension. Relative to the
selected complete incumbent, discard a plan with greater total
communication or a greater actual right length. Start from the
incumbent and choose the lexicographic minimum of (T,C,R) among
the remaining complete plans. This makes T nonincreasing too and
preserves the right-state saving of the ancestor. The optional
plans below the composed threshold remain disabled. No local offer
that violates a whole cap is used.

For a full masked projection on a coded component, transmit its
canonical fixed (b+1)-bit spectral values in the same public order
and apply its signed affine reconstruction. For a deficient mask
use the raw value among the queried left offsets. Direct blocks and
tail are still read deterministically by the left. Both parties
recompute the public lengths and orders from n and the respective
mask. The client chooses the uniform common-width mask and its XOR
with the embedding of the target as before. The additional rank
choices depend only on n, and preserve exact correctness and
complete-view privacy of the one-round protocol. Server and client
work includes computing the prior local prices, enumerating the
offers and adding and comparing their exact charges. There are
O(ell) positions per width and a constant number of offers per
position. The new enumeration uses only polynomial work in ell,
apart from the existing pricing of each local offer. Grouped setup
from setup.md applies once to the selected disjoint dyadic
partition. It uses O(n ell/log ell) work, with only the winning
physical layout emitted.

## Low-rank coordinates and compact labels in selected bins

Keep the preceding whole partition and every selected rank. For
each coded cube, let h=min(b,q) as before. A public coordinate
permutation changes which h columns belong to the low part of a
frequency address. The permutation acts on bit positions of all
generator words, and sends the translated raw-offset set and the
safe omission set to their coordinate-permuted images. The
syndrome's generator selector is unchanged. Coordinate permutation
commutes with masking and preserves the binary inner products when
applied to each position. Thus the same affine recovery theorem
applies with the new code, and the exact raw union size, coefficient
count and fixed (b+1)-bit outputs do not change. The data words keep
their ordinary natural index, and the signed recovery is evaluated
with the new generator at those indices.

To produce one additional order, enumerate, for every nonzero
generator selector, the column positions on which it evaluates to
zero. Also enumerate pairwise intersections of these supports.
For each set of size at least h, place its first h positions in the
low part and compute their column rank exactly. Start with the
original low rank; select the lexicographic minimum of rank and
sorted index tuple, retaining the original ordering if its rank
already equals the best. The remaining positions keep their
relative order. This yields a legal order with low rank A no
greater than before. A full-rank right reply has K=2^(q-d)
frequencies. For each touched bin, the low-coordinate equation has
exactly 2^(h-A_mask) solutions, where A_mask<=A. The number of
touched bins is therefore at most J=min(2^(q-h),K/2^(h-A)).

Either order offers a compact label format. Let G=2^(q-h) be the
number of bins and call G0 the number with no omitted fields. A bin
without omissions retains its canonical low-zero position using
b+1 bits and its h-bit missing-value label for the other values.
In each other bin with s>0 surviving positions there is no
canonical field. Use an e=ceil(log2(s+1))-bit label drawn from
[0,2^e), which has at least s+1 possible labels. Store the s
ranked values in b bits apiece. A bin with s=0 has no fields and
no label. In a full bin the h-bit missing label fits the
2^h-1 noncanonical fields; in the other bins e<=h<=b. The
rank map on the alphabet of b+1-bit canonical residues with this
missing label removed stores every remaining value in exactly b
bits. The compact length is
b(M-|F|)+(h+1)G0+sum e over the bins with omissions.
The count of bins containing a canonical field is G0. The total
probe bound for this cube is b(L+K)+hJ+min(J,G0): one label
of at most h bits per touched bin, one b-bit amount per selected
field, at most one extra canonical bit per touched bin, and all
raw left reads. The maintained communication formula is
bL+(b+1)K. A deficient projection accesses no such right fields.

For addresses use the public sorted F and the sorted directory of
bins with omissions. The field payload before a position f is b
times f minus the number of earlier omitted positions, with b
multiplying the entire difference. Add the earlier metadata
length (h+1)g for g preceding bins minus the prefix of their
savings h+1-e. The local field offset additionally pastes in
the current e-bit label and the canonical extra bit if it precedes
that field. A query caches each read label transiently. The
directory contains at most |F| entries and is rebuilt from the
length at setup and query. The strictly cheaper local options must
fit both the previous local probe and local right-state prices.
Thus every price for the complete protocol is nonincreasing and
the previous joint cap on the entire physical layout still holds.

The public search uses O(2^(2d) poly(q)) bit operations before
permuting at most two versions of the existing O(M^theta)-size
omission lists. Here d<=base_dimension(q)+3, so 2^(2d) is
O(M^(2-2 theta)), and 2-2 theta<theta. The same polynomial
online envelope covers indexed reads and affine decoding. During
grouped preprocessing the canonical spectra come from the
unchanged grouped arithmetic. Building each missing-label search
from a Boolean table of at most 2^h bits per bin, or less for
shorter labels, takes O(M b) bit work by sequential addressed
clearing,
marking, and scanning with O(b)-bit addresses. Since b>=ell/3,
all physical writes and this extra work sum to O(n) across the
selected disjoint cubes. The grouped preprocessing bound follows.
Queries and answers retain the same uniform marginal masks and
deterministic per-role views, giving perfect privacy.

## Exact missing-syndrome search inside retained bins

Keep the chosen partition, ranks and preceding coordinate-and-label
options. A further offer selects a nonzero syndrome maximizing the
number of frequencies proved unreachable by the same span rule.
The optimization is carried out in the original coordinates. Its
omission set, like the old one, may also be used under the new
low-rank permutation by moving each position with the coordinate
map. Both orders use their actual compact-label prices. Keep an
offer only if it decreases the lexicographic prices and fits the
old probe and right-length prices. Its communication price stays
fixed. This comparison includes all effects of moving omissions
between bins rather than assuming that a larger omission set alone
necessarily improves both charged quantities.

For each translated raw-union position f, let B_f be the span of
the generator columns at set bits of f. A frequency f in this set
cannot appear in any right reply at syndrome z outside B_f, since
all selected projection equations at f have syndrome in B_f.
For a fixed nonzero z we count the misses among these positions,
namely the number f with z in B_f. Put r_f=dim B_f. Character
orthogonality over the generator-selector space gives

    2^d [z in B_f] = 2^r_f sum_{u in B_f^perp} (-1)^(u dot z).

For u=0 the coefficient of this character is the sum of 2^r_f over
the raw union. For nonzero u, the selector u is orthogonal to every
selected column exactly when f is contained in the zero coordinates
of its codeword. Enumerate all submasks of that zero set. Each belongs
to the raw union, and contributes 2^r_f for this u. Repeated f for
different selectors contribute to different character coefficients.
An integer length-2^d Walsh transform of the coefficient array gives
2^d times all misses. The score at z=0 equals the raw union size.
The incumbent nonzero score is smaller because f=0 is omitted.
Keep the incumbent syndrome on a minimal-score tie and otherwise
choose the least syndrome attaining the minimum. The sorted set of
f with z outside B_f is the new omission list.

This oracle enumerates |E| initial spans and the previously bounded
moment sum W submasks for the nonzero coefficients. It also performs
O(d 2^d) butterflies. Every coefficient and integer intermediate has
O(q+d) bits, since the coefficient sum is |E| 2^d. Both the
additional addressed work envelope and the previous grouped setup
bound follow. Directory and omission lists are transient public
computations from the length. Query masks keep their old uniform
marginals. A component using the new syndrome uses the corresponding
signed recovery and the same physical field, packet, and state
rules, yielding perfect correctness and one-server privacy.
