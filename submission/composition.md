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

Let R(r) be the actual persistent right suffix length, equal to
b_t m_t+1 for a nonempty encoded word prefix and zero otherwise.
At the selected b,M=2^q,d, use the alternative only if r−R(r)>=q.
Choose the smallest absent lambda among 0..M, possible since
M<2^b. Set Q=2^b−1. Map a present value u to u−[u>lambda] in
[0,Q), with inverse z+[z>=lambda]. Walsh-transform these images
modulo Q and store the q+1-bit label followed by M fields of b bits. With R(r) this fits n=bM+1+r.
The left stores every actual raw bit. The suffix follows the head.

A full query reads and sends the label and K_d addressed fields.
Use the label on raw correction words, invert the signed average
in the odd ring, and apply the inverse map. For deficient queries
the raw target suffices and there is no head packet. Each mask
is still uniform with the same public reply boundaries. The label
depends only on the database and is charged.

The head bill excluding marker and uploads is b(L_d+K_d)+q+1.
For q>=6, d<=(1−theta)q+1<=q/2, so K_d>=2^(q/2)>q+1.
The reply saves K_d−(q+1) bits and the probe gain also removes
the default header and addressed lookup charges. Find the label
by scanning M+1 flags marked in one raw pass. The O(ell)-bit
addresses, relabeling and charged transform fit O(n ell^2) setup.
Discard temporary flags. The same online bit bounds and full-view
proof stay valid.

## Joint exact head choice

At each old shape and each rank d0 or d0+1, apply its own
funding test. The funded Mersenne head charges (b(L_d+K_d)+q+1,
b(L_d+K_d)+q+1+2q); the default charges (T_d+2q+2,D_d+2q).
These include the common header probes and both uploads.
Compare at most four shapes and ranks in baseline-then-doubled
order. Require strict probe decrease and the incoming full
communication cap. The volume, marker and suffix are fixed.
Each candidate's funding gate fits n bits and q>=6 gives
2M^theta<M, so both ranks give the same injective recovery.
The previous coarse best bounds the selected plan.

## Head cubes with the exact bit volume

Use the original V=b0 M0, M0>=256, b0>=11 ell, r<M0.
Offer j=6..ell with 2^j dividing V and 2 ell<=V/2^j<=44 ell,
at that exact width and either base rank. Earlier widths and
dimensions qualify. Every cube has at least M0/4 records;
a coded suffix with width at least four has fewer. Therefore
all suffix masks remain projections. The candidate's own j
determines its label funding and charged upload pair.
Evaluate the established mode-specific price with unchanged
marker and suffix. In increasing (j,d), select strict T within
the incoming complete C bound. There are O(ell) comparisons
of poly(ell)-bit work, and only the selected state is encoded.

## Exact translated-union prices

Use the same shapes, with d from max(1,d0−1) through d0+3
when (2^d−1)3^q<2^(2q) and K_d=2^(q−d)>q+1.
The first test ensures injection by the raw moment, and the
second preserves the rank-specific label bounds. Compute the
actual union E of submasks of nonzero codeword complements.
The raw role replies on x+E, charging b|E| instead of b L_d
in either head. The other costs, physical gate, and genuine
suffix stay fixed. Counted with duplicates the listed union
size is at most 8M^theta by the greedy moment and d<=d0+3.
Keep the incoming plan with its exact raw price, and require
strict improvement of T under its estimated complete C cap.
Sort the O(ell)-bit submask records and count distinct values.
Process offers serially and keep just the chosen public plan.
There are O(ell) shapes, five ranks per shape and at most
2^(d0+3) selectors per generator. Enumeration and sorting cost
O(n^theta poly(ell)) bit work, with no persistent scratch or
database probes, so the uniform setup and online bounds hold.

## Joint head and suffix prices with a variable raw cut

Keep the exact-union incumbent. For considered q>=6 put M=2^q
and b_max=floor((n−1)/M). Offer five widths from b_max−4 to
b_max within [2 ell,44 ell]. The real head is bM bits, then
the existing one-bit marker and actual remainder r=n−bM−1.
Use the prior rank gates. Recompute suffix width, format,
right state R(r) and full record count t, requiring t<M so
its masks are projections. Apply the funding inequality
r−R(r)>=q to the actual lengths. Every right state fits n.
All addresses and layouts depend on length and stored data,
with the same full uniform query pair.

A suffix with no complete records has both prices r. Otherwise
write b_t for its width, e_t=max(1,ceil(log_2 t)), E_j for the
exact translated unions and K_j=2^(j−floor((1−theta)j)) per
actual block. The suffix-only charges are
\[
\begin{aligned}
 B_T(r)&=r-b_t t+2e_t+2+\sum_j(b_t|E_j|+(b_t+G(e_t)/2)K_j),\\
 B_D(r)&=r-b_t t+\sum_j(b_t|E_j|+(b_t+1)K_j).
\end{aligned}
\]
These include the actual tail, and B_T includes the shared right
header. The established local fields and recovery give B_T<=A_T
and B_D<=A_D. Reprice the incumbent too. With the head, marker,
suffix and two uploads, require strict T under the repriced
incumbent's complete C cap. Enumerating all offered widths and
recomputed local shapes costs O(n^theta poly(ell)) bit work.
No public plan calculation makes persistent database probes.

## Using the local rank offers in every suffix

Offer the rank menu in proof.md within every actual suffix.
Its full canonical physical representation has no rank-dependent
fields so R(r) and the funding check stay fixed for an offer.
Reprice the former cut with its new ranks, then re-evaluate all
cut offers under the incoming pre-upgrade total communication.
Keep only strict probe savings. The O(ell) public scans use the
same O(n^theta poly(ell)) work, layouts and privacy argument.

## Jointly pricing the suffix width and funded head

Fix the chosen head and raw cut. When r>=2 use the standalone
width menu at s=r plus the current width; otherwise keep the
direct suffix. Require its actual word count t<M. Use the exact
ranks, metadata, and literal trailing length. Its right size is
R=b_t t+1 for t>0 and zero otherwise. Apply r−R>=q again for
M=2^q and price the actual default or funded head. Add the true
marker, suffix-only charges and both q-bit uploads. The suffix
uses their projections and starts after the actual head state.
Keep the incumbent and require strict complete T under its C
cap. Every offer fits n right bits by its funding test. O(ell)
public widths keep the same uniform work and privacy proof.

## Using the singleton layout in a selected suffix

At the prior width and masks, apply the singleton rule and use
the actual shorter suffix array in the head funding gate.
The preceding complete ceilings apply.

## Using the single sum in a selected suffix

A direct two-word sum releases b_t-1 right bits, or b_t for an
entire nontrivial prefix. Recompute the funding gate from that
actual length under the same complete charges and masks.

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

For n>=65536 keep the preceding plan and offer b in {8,9,10}
with actual dyadic cubes of q<=22 and the literal suffix. Direct
cubes store nothing on the right and return the whole raw cube.
Coded options use rank d0 and the greedy chart, or fit rank d0+1
with the fixed twelve-column rank-four prefix. Its check columns
are (1,2,4,8,16,32,64,128,179,188,93,118); the first eight form
the identity, so the last four free coordinates give a systematic
kernel. Complete the chart by the same greedy rule and verify ranks.

Work modulo 2^b+1 and set h=min(b,q). Set the real low-zero stripe
to zero before the right Walsh transform. Summing low characters
shows each of the 2^(q−h) full bins sums to zero. Thus it is missing
an ordinary label below 2^h: if each were present exactly once,
their sum 2^(h−1)(2^h−1) would be nonzero modulo 2^b+1.

Let E be masks disjoint from some nonzero code word. For every f
let B_f be the selected-column span. Choose the smallest nonzero
z contained in the fewest B_f for f in E. Omit exactly the f with
z outside B_f, so none is needed in a full-rank syndrome-z reply.
Rank zero has z=0 and no omissions. A shortened bin of s>0 fields
uses ceil(log2(s+1)) bits for its absent label and b bits per rank.
Empty bins use zero bits. The omitted set determines dense positions
and public bin starts.

With masks x,y and target i=x XOR y, the left returns the actual
stripe and words x XOR f for f in E. A deficient y is in E and
uses the raw target. A full y selects exactly K=2^(q−d) spectral
fields at syndrome z. Their signed Walsh average gives the sum over
i XOR (a AND y), with sign given by z on the selector for word a.
For nonzero a the left word x XOR (y AND NOT a) supplies the
correction, using zero on the public stripe. A stripe target uses
its unconditional literal copy. This is exact in the odd ring.

If A is rank of the first h columns, charge the largest K/2^(h−A)
header widths and bK field probes. Right size is b(2^q−|F|) plus
the actual header sum. Batch at most 2^(b−1) spectral fields. For
k fields and c sentinels write c+1 unary count bits, c ceil(log2 k)
ordinal bits and b(k−c) ordinary bits. The total is at most bk+1,
and pad to that fixed count. Charge all raw and stripe words,
literal residual and two full masks at the greatest coded q.
The target difference is the zero-extended local index for a
coded cube and zero for a direct target. Smaller cubes use
projections of each full uniform mask. All starts are public.

The three local priorities produce complete offers at each width.
Preserve the complete incumbent and its total C and actual right
caps. Minimize (T,C,R). The left stores n bits and the right fits
n. The bounded chart widths and dimensions preserve uniform
setup, recovery, bit work and both full-view privacy guarantees.

## Additional fixed odd-ring record widths

For n>=65536 add 6,7,11,12,13,14,15 at quotient bit length at
most 23. Use real dyadic cubes, final residual bits and the
three local priorities. For 1<=q<=18 also offer each full-rank
conditional-mean chart of rank through min(6,q), and the fixed
four-coordinate prefix at q>=12 and rank at least four. Reprice
omissions, labels, raw fields, stripe, packets and largest masks.

Process actual cubes in descending dimension. Start T and C
with the literal tail and R at zero. The first coded cube pays
full uploads, and subsequent cubes use projections. Compare
prefixes only at the same position and same first-cube flag,
where all continuations agree. Every increment is nonnegative,
so keep nondominated prefix prices within the three prior caps.
This exact combination option uses bounded widths and q<=22.
Include the complete incumbent and minimize (T,C,R); R<=n.
The same established signed recovery and uniform mask proof apply.

## Public reordering of compact low coordinates

For h=b<q<=18 try the original order and the low-coordinate
selections obtained from each distinct column span and zero.
Adjoin the outside column whose enlarged span contains the most
positions, breaking ties by original order. Once there are h
positions, move the first h to the front with relative orders
preserved. Permute the columns, word masks, E and F together.
Their counts and syndrome persist. Regroup F by high projection
and compute actual retained labels and offsets. If the low column
rank is A, a nonempty frequency fiber has at least 2^(h-A) points.
Charge the corresponding largest header debits, true zero stripe,
all raw offsets, fields and frames. Zeroing the low-zero stripe
again gives zero sum in each full bin. Use the same signed or raw
recovery and the prior complete caps. These choices are bounded.

## Compact options through dimension twenty-four

Allow largest cubes 23 or 24, with direct, conditional and
eligible rank-four-prefix modes. Lower cubes keep their options.
At each established width and 19<=q<=24, offer full-rank
conditional-mean charts of ranks 4 through 7, with and without
the fixed rank-four prefix. Recompute actual raw and omitted
sets, label sizes, stripe, packet lengths and both uploads at
the largest coded dimension. Maintain the earlier complete caps.
Bitmap working sets enumerate the same offsets.

Compute the exact frontier by lexicographic triple scan. Query
the minimum earlier right size over communication coordinates
at most current C. Keep a triple iff that minimum is absent or
greater than current R. A prefix-minimum tree does this exactly.
Use the same flag in each prefix comparison. Both roles retain
their n-bit cap, uniform masks and signed recovery. All added
ranks, widths and dimensions are bounded.

## A dimension-23 generator with cheaper exact raw and right layouts

Add one full rank-six generator at dimension 23. Store
its public packed columns and the fixed nonzero
syndrome 56 as a certificate, and verify the actual
column rank before using it. Construct each code word
from the dot products of its parameter and these
columns. The raw offset set is precisely the union of
submasks of the zero positions of the nonzero code
words, as in the incumbent.

For a frequency f, its columns selected by f span a
binary parameter subspace B_f. The fixed syndrome
does not lie in B_f exactly when some linear functional
vanishes on B_f and takes value one at the syndrome.
In code parameters this is a nonzero word a whose
dot product with the syndrome is one and whose code
word has zero in every position selected by f. Thus
the safe omitted frequency set is exactly the union
of those zero-position subcubes over such parameters.
This gives a separate direct exact enumeration of the
right layout from the shipped columns and syndrome.

The usual physical compact state then uses those exact
raw and omitted sets, the actual projected-bin rank
and its genuine raw stripe. Include a whole offer only
with the preceding communication and actual right-size
ceilings and keep the prior plan in the probe minimum.
The affine expression and all fixed field-address and
privacy arguments apply to the extra full-rank code.
The dimension and code are fixed, so the six uniform
envelopes remain unchanged. Finite measured strict
cases use the complete exact parameter comparison.

## Compact bins with exceptional occurrences

Offer h=b+t, initially t=1 through 4, at bounded widths and q
with h<=q. Zero the real low-zero stripe for the right transform
and charge its 2^(q-h) original words to the left. Use the earlier
shortened missing-label code below M=2^b retained fields. With
s>=M retained fields the least frequent b-bit label occurs c times.
For partial bins c<=floor(s/M). In a full bin c<2^t: otherwise
each ordinary label occurs exactly 2^t times, with sum 2^t mod
Q=M+1, inconsistent with the full bin's zero sum.

For t=1 store presence, label and the exceptional ordinal if
present. Write remaining fields skipping the header label in their
ranks. With e the bit width for s ordinals, reserve bs+1+max(b,e)
and debit at most b+e+1 in this mode. For t>=2 let a be the cap
on c and k its count width. Store label, count and c increasing
e-bit ordinals and reserve bs+b+k+a(e-b), which fits since e>=b.
The largest header is b+k+ae. These formulas use the public actual
retained counts. Header ordinals return the label itself. Ordinary
addresses subtract the number of earlier exceptional positions.

The low-column rank bounds touched bins. Charge the largest
possible touched headers, all selected field probes, the genuine
stripe, raw corrections, canonical packets and both actual uploads.
Complete choices retain the previous scheme and its total probe,
wire and actual state caps. The same bounded-length field recovery
and uniform privacy proof applies.

## One exact subset rank for exceptional positions

Keep the old exact format and also offer the combinadic rank
sum_j binomial(p_j,j) of c increasing positions p_1 through p_c.
Greedily recover p_c from the largest binomial(p_c,c) at most
the rank, then recurse on the remainder. Pascal's identity
gives consecutive rank intervals of size binomial(p_c,c−1),
from the empty-set base to the exact range [0,binomial(s,c)).
With B_c the width of that range and k the count width, reserve
bs+b+k+max_c(B_c−bc) and debit b+k+max_c B_c for the header.
Read the label at exceptions and subtract earlier exception
counts for other field addresses. Pad to the public starts.
Charge all fields, touched headers, raw stripe and offsets,
packets and uploads within the former whole caps. The bounded
counts and widths preserve the same resource and privacy proofs.

## Three more heights for ranked exceptional positions

Offer t from 5 to 7 where h=b+t<=q<=20. The full-bin zero sum
implies one ordinary label occurs at most 2^t-1 times. Partial
bins use the earlier floor count. Charge the exact reservation,
potentially touched headers and true stripe under all prior caps.

## Ranked compact bins in dimensions twenty-one through twenty-four

For q from 21 through 24 allow t=2 through 7 with h<=q across
all established charts, including the fixed q23 generator. Use
the actual omitted set and its binned retained counts. Charge
the actual rank, largest allowed touched headers, slot lengths,
true stripe, raw and spectral replies, frames, uploads and real
remainder. Retain the prior local choices and complete caps.
The public length bounds preserve the signed and mask proof.

## Larger ranked bins with exact reservation peaks

For each selected ranked compact component in dimensions
21 through 24, keep the chart, record width and mask
length. Also offer heights b+t with 8 ≤ t ≤ 11 and
b+t ≤ q. Replace a component only when its complete
(T,C,R) quote decreases lexicographically and each
of its three bounds stays within the original quote.
All other components, masks,
word order and the final bit tail retain their charges.
The changed stripe is zeroed before the transform and
its genuine original words are read from the raw state.

For a bin with s retained fields and alphabet B=2^b,
let k be its established deterministic count cap. A
count c uses ceil(log2(binomial(s,c))) subset-rank bits,
and drops exactly bc payload bits. For s≥B, k≤s/2,
so the largest rank field is obtained at c=k. The
quotient of consecutive binomial(s,c)/B^c terms, from
c to c+1, is (s-c)/(B(c+1)). A maximizing count in
the allowed interval is therefore
min(k,floor((s+1)/(B+1))). Because bc is integral,
ceiling the logarithm does not change the maximum
value obtained there. This gives the same fixed
reservation and worst header as the complete count
loop at the candidate height. Short bins keep their
usual absent-label field. Pay the maximum debit for
the possible number of distinct low-coset bins, and
retain the existing canonical field and packet charge.

Both ranges are absolutely bounded. The public exact
arithmetic, physical coding, memory access and client
work still meet the six uniform bounds. Small finite
tests are independent of the deterministic local guards.

## Exact span counts for larger single compact cubes

For exactly b*2^q input bits, offer b in {6,8,10,12,15,16},
q=25..30, base through base+2 full ranks, and the greedy or
fixed-prefix generator. Try h=b+t with 5<=t<=11 and
0<=q−h<=9. There is no tail and both masks have q bits.
Keep the whole incumbent and guard all three exact prices.

Let D_J(V) count column subsets of J with span V. The empty
set has span {0}. A new column c contributes each old count
to both V and V+span(c), including equal destinations.
Sum deficient counts for the exact raw-union size. For each
nonzero z subtract the deficient counts containing z to
count safe omissions; maximize them with numeric ties.

A high pattern with span W retains the low subsets of spans
V meeting z+W, exactly when z is in V+W. Aggregate their
D_low values and multiplicities D_high(W) for actual bin
sizes. Charge exact reservations, largest touched headers
bounded by low rank, replies, and the genuine stripe. Counts
replace finite price enumeration; actual encoding and reads
still use the public omitted positions, the same right Walsh
transform with zeroed stripe, and signed correction. Raw
state stays original. Geometry, masks and finite plan work
preserve all six envelopes and privacy.

## Large compact head with an actual raw tail

At a width of the larger pure-cube menu, take the largest
fitting dimension in its same range and a nonempty literal
suffix. The left raw state is n bits. The right stores only
the head. The left replies on the actual tail in every case,
at one probe and reply bit per tail bit.

For a head target the two q-bit masks have difference equal
to its record. For a tail target their difference is zero.
Each role has the same uniform mask; both send the usual
whole-head replies. Keep the complete preceding offer and
guard all three prices including the literal tail. Bounded
choices preserve the same resource envelopes and recovery.

## Fixed jointly priced rank-six charts in dimensions 25 through 27

In addition to the greedy and fixed-prefix choices,
offer the five public tuples in span-joint-columns.txt.
Each row gives the dimension, rank, nonzero syndrome,
the asserted literal raw and omitted counts, and all
columns in coordinate order. Check full span, the
deficient count and the syndrome-absence count with
the same exact subset-span recurrence. Only a
verified row enters the layout menu. The full-rank
and safe-omission proof applies to each actual tuple.

Use the same exact retained-bin prices and chosen
bin heights for the row's dimension and width.
Consider the full input or the selected public head
and all genuine raw tail bits exactly as before.
The head masks have the row's actual dimension.
The same public selector charges the literal raw
union, worst touched metadata, all addressed fields,
true stripe, complete canonical packets, masks and
tail. Each complete probe, wire and actual
right-state resource is checked against the prior
whole quote before a replacement is allowed.

The chart table is a fixed finite part of the
uniform protocol, independent of database content
and requested bit. Computing its exact checks,
enumerating all required physical data fields and
performing the corresponding arithmetic are charged
at the same bounded dimensions. These additional
optional tuples retain the six uniform resource
envelopes and the exact privacy and recovery proof.

## Wider full ranked heads through dimension 35

Offer span-counted heads at widths 15,16,18,20 and dimensions
31 through 35, with t=11 and zero to nine high coordinates.
Use the base rank through min(8,base+2), the conditional-moment
and prefixed generators, and the largest full head that fits.
Charge every true raw tail bit under the prior complete caps.

Fallback raw pricing in q25 through q35 and rank at most nine
may count deficient spans instead of listing offsets. Every
selector of previous dyadic weight w_a contributes
w_a(2−[a·c=1]) at next column c, so the score is a constant
plus half the Walsh transform. Numeric ties, chart and all
physical addresses are identical. Count the raw union as 2^q
minus the full spans. Charge all ranked slots, stripe, headers,
packets, both uniform masks and the actual tail. These menus
contain only bounded extra operations.

## Full input for the largest span-counted heads

The balanced-bin case in compact-balanced-bin.md uses an unused prefix
of a valid subset rank to store any full bin directly when its labels
occur equally often. Apply the exact slot and charged parser to the
largest span-counted head with its true raw tail and compare complete
prices without a separate stripe.

## Coding the actual short remainder of the largest head

Offer a full-input head from the preceding dimensions, widths, chart
ranks and heights, with a genuine shorter remainder. At widths 6, 8,
10, 12 or 15, partition its words into dyadic blocks through dimension
20 and keep every residual bit. Each block may use its usual direct,
compact or ranked mode at its own width. It pays its genuine stripe,
fields, exact addressed metadata and canonical packets when present.
The right state concatenates the actual head and suffix slots.
Each component uses the low coordinates of the same two full head
masks; its charged local quote excludes separate uploads. Choose any
required target difference in that component and extend it to the
single head pair. Both roles' full query masks are uniform. The
ordinary local decoders and true raw tails give exact correctness.

Compute nondominated suffix prices by additive prefix combination.
A prefix that exceeds the available cap in any coordinate cannot
be rescued by later nonnegative charges. Equal prefixes or a
componentwise dominated prefix can share the same future options.
Compare summed probe and wire quotes against the actual preceding
whole bounds. The right allocation may rise above the earlier right
allocation, but must fit n actual bits. The left remains exactly n,
so the maximum storage stays exactly n and the sum is at most 2n.
These are the same uniform state bounds. The preceding whole
protocol remains available, and the entire added menu is bounded.

The canonical prefix variant in compact-balanced-bin.md can replace only
this selected full-input head’s bin encodings after selection.

That final shape-only option also permits the bounded taller heights
described in compact-balanced-bin.md after its original public selection.

The width-gap head alternatives and true tail charges are in compact-balanced-bin.md.
