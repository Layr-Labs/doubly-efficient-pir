# A full record cube and one smaller suffix

Use proof.md directly for n<65536. Otherwise put
ell=ceil(log2(n+1)), N=n−1, m1=floor(N/(11ell)), and let
M=2^q be the largest power of two at most m1. For
b*=floor(N/M), r=N−b*M we have r<M and 11ell<=b*<22ell
since N/(11ell)<m1+1<=2M. When b* is even also try
(2M,b*/2), preserving b*M and r, with width>=2ell
and dimension q+1<=ell. Adopt it for strict T and weak C
by comparing (T_d+2q+2,D_d+2q) at the actual shapes.
Subsequent comparisons may change the selected shape.

Head records precede a genuine raw marker and the r-bit
suffix. The left stores n raw bits. The default right stores
b*M+1 head bits by the ordinary Walsh codec (width>=2ell)
and <=r bits in the ordinary local suffix codec, empty for
r<2. The marker pays the extra bit, so right state <=n.
All cuts are public and independent of contents. Funded
heads may use otherwise unallocated right bits.

The fixed-volume suffix has fewer than M/4 words at the
baseline M and width guard. Variable cuts require t<M for
their actual M. Draw x uniform in F2^q, send x left and
y=x+i right for word index i, extended with zeros. Set
y=x for marker or direct bits. Each cube projects the
same masks onto its own low coordinates. Both replies
include all component fields, and the left includes the
marker and direct bits. Order fields publicly. The client
uses public lengths and known right-mask rank tests to
parse replies, applies proof.md per word, and extracts the
desired bit, or reads the literal response. Each fixed
target induces a permutation x→y. All setup and either
server's addresses, intermediate values and messages are
deterministic given its mask and database.

## Whole-resource bounds

Let e_m=max(1,ceil(log2 m)) for m>0 and e_0=1, and let
G(e)=4(e+1)+10floor((e+2)/2). Write A_T(r), A_D(r) for
the local suffix probe and reply-only bounds from proof.md
at r>=2, both r otherwise. The baseline head uses <=M^theta
raw and <=2M^theta right fields. The coarse whole prices are

    T_split=1+2e_M+2+(3b*+G(e_M))M^theta+A_T(r)
    C_split=2ell+1+(3b*+2)M^theta+A_D(r).

They charge the marker, head header, suffix header in A_T,
and one pair of mask uploads in C. Local headers are not
sent. Price d in {d0,d0+1}, where d0=floor((1−theta)q)
is the largest integer with 4^d0 3^q<=4^q. Set

    L_d=floor((2^d−1)3^q/2^q), K_d=2^(q−d),
    T_d=b* L_d+(b*+G(e_M)/2)K_d,
    D_d=b* L_d+(b*+1)K_d.

Use the least (T_d,D_d,d) subject to D_d<=D_d0. Greedy
geometry has <=L_d raw fields and exactly K_d spectral
fields on full-rank masks (zero otherwise). At raised rank
the unrounded moment is below 2M^theta<M since q>=6.
A nonzero coefficient with zero codeword would contribute
M, so global rank is d. Also L_d0<M^theta and K_d0<2M^theta.
Consequently replace the coarse variable head terms by
T_d,D_d. The codec already stores the whole spectrum and
the decoder and mask permutation apply at either rank.
The earlier multi-block comparison therefore still holds.

## Funded head and exact choices

For b,M=2^q,d, let R(r)=b_t m_t+1 for suffix words, zero
otherwise. Fund a q+1-bit header if r−R(r)>=q. As M<2^b,
use smallest absent lambda in [0,M] under Q=2^b−1. Map
u→u−[u>lambda], invert z→z+[z>=lambda]. Append the actual
suffix within n. Full rank sends the label and K_d fields.
Relabel corrections and invert the average. Deficient reads raw.
Funded head (T,C)=(b(L_d+K_d)+q+1,b(L_d+K_d)+q+1+2q)
before marker and suffix, default (T_d+2q+2,D_d+2q). The
headers fit since d<=q/2 and K_d>q+1. Charge M+1 flags,
relabeling and transform. Try d0,d0+1, baseline then doubled,
with strict T under C and n state. For exact V=b0M0,
M0>=256,b0>=11ell,r<M0, also try ordered (j,d) for j6..ell
with 2^j|V, b=V/2^j in [2ell,44ell]. At least M0/4
records suffice for suffix mask projection at widths>=4.
Keep the same funding and total caps. Try max(1,d0−1)..d0+3
under (2^d−1)3^q<2^(2q), K_d>q+1. Reprice b|E| using
deduplicated offsets. The <=8M^theta repeated offsets per
offer and O(ell) choices cost O(n^theta poly(ell)), with
no persistent probes for planning.

## Joint prices under variable raw cut

At q>=6 and M=2^q offer floor((n−1)/M)−4 through
floor((n−1)/M) in [2ell,44ell] with the same rank guards.
After bM+1 bits recompute suffix r=n−bM−1 and its actual
width b_t, t records, state R(r), and codec. Require t<M and
r−R(r)>=q. Both uniform queries retain their projected masks.
With t=0 suffix charges are r. Otherwise let
e_t=max(1,ceil(log2 t)) and K_j=2^(j−floor((1−theta)j))
for each actual block, with exact translated union E_j.

    B_T=r−b_t t+2e_t+2+sum_j(b_t|E_j|+(b_t+G(e_t)/2)K_j),
    B_D=r−b_t t+sum_j(b_t|E_j|+(b_t+1)K_j).

Both are within A_T,A_D. Reprice complete head, marker,
suffix and both uploads, strict T under current C. No
persistent geometry reads. The O(ell) cuts preserve online work.

## Joint suffix ranks, width and head funding

Reprice the incoming plan and all earlier variable cuts using
proof.md's exact local rank menu in the actual suffix blocks.
For each resulting plan the suffix code still stores its full
spectrum and so R(r) is independent of rank. Compare whole T
within the incoming pre-upgrade C. The upgraded incoming plan
satisfies both old caps and stays available.

Keep the selected head shape and raw cut. For r>=2 add the
standalone suffix width menu at length r to the current width,
otherwise retain the direct tail. For each width use its exact
rank prices, count t, key width and genuine remainder. Require
t<M and use right suffix R=b_t t+1 for t>0, zero otherwise.
Retest r−R>=q for funded head mode. Charge the actual default
or funded head, marker, suffix fields and two shared q-bit uploads.
Place the suffix after the chosen head layout; funding caps right
bits at n. The input marker and suffix offsets and both mask
projections are unchanged. Select strict T within incoming C.
The earlier logarithmic outer menu, O(ell) widths and constant
local rank menus preserve O(n^theta poly(ell)) public work.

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

## Compact odd-ring options

At n>=65536 retain the preceding offer. Also try widths
8,9,10, partitioning floor(n/b) into dyadic words and the
real remainder, with q<=22. A direct cube only sends its
left raw words. Coded cubes use d0 or the eligible
rank d0+1 chart seeded with the rank-four kernel of the
eight-row matrix with column integers
(1,2,4,8,16,32,64,128,179,188,93,118).
Its first eight columns are the identity. Complete the
chart by conditional-mean minimization and test full rank.
Use Q=2^b+1, so all powers of two have inverses.

Let h=min(b,q). The left retains every original word. Set
the low-h-zero stripe to zero in X' before the right Walsh
transform. In each full bin, summing low characters leaves
only an input stripe term, hence the coefficients sum to
zero. At least one label in 0..2^h-1 is absent because their
sum 2^(h-1)(2^h-1) is nonzero mod Q. Store its h-bit label
and b-bit ranks relative to it. In a partial bin with s
retained fields, use a missing label in 0..s with
ceil(log2(s+1)) bits and b-bit ranks. Empty bins use zero
bits. The public sorted omissions determine dense addresses.

Generate E as the union of submasks of the zero positions
of nonzero codewords. Let B_f span the columns selected
by f. Choose the first nonzero z minimizing the number
of B_f containing it (full B_f contribute equally).
Omit F={f:z outside B_f}, because a masked syndrome at f
lies inside B_f. Rank zero uses z=0 and F empty.

XOR the target's zero-extended cube index into a uniform
mask at the largest coded dimension, using zero for a
direct target. Project both masks onto each cube. Left
sends the full original stripe and b-bit words at x XOR f
for f in E. Deficiency gives y in E. At full rank the
right sends the K=2^(q-d) entries with masked syndrome z.
The signed Walsh average on X' sums words at
i XOR (a AND y), with signs from the z inner product.
For nonzero codeword a, the left correction at
x XOR (y AND NOT a) is available. Zero it on the stripe.
Subtract the signed corrections to recover the X' word.
For stripe targets take the unconditional original word.

If A is the rank of low-h columns, charge up to
J=K/2^(h-A) largest headers and bK entry probes. State
is b(2^q-|F|) plus the actual headers. Canonical spectral
batches of k<=2^(b-1) have padded length bk+1:
the unary count of c sentinels, their ceil(log2 k)-bit
ordinals and the ordinary fields fit because
(c+1)+c ceil(log2 k)+b(k-c)<=bk+1. Charge stripes, raw
offsets, the tail and two full uploads. Positions depend
only on n; views depend on own uniform mask and state.

Compare the three prior local priority orders and the
incumbent by whole (T,C,R) under its C and R caps.
Both states fit n. The menu is bounded and uses the
same transformations, addresses and affine decoder.

## Wider menus and exact partition search

Also try widths 6,7,11..15 when quotient bit length<=23.
At each compact width and 1<=q<=18 include
ranks 1..min(6,q) and the eligible rank-four prefix
variant for q>=12,d>=4. Require full rank and reprice
actual offsets, stripe, omissions, labels and uploads.

Advance through the actual dyadic partition in descending
dimension, starting from the literal tail. On the first
coded choice pay both full uploads. Prune dominated
(T,C,R) prefixes separately for each flag denoting whether
uploads have been paid. The continuation increments are
identical for a fixed flag. Keep the incumbent and choose
the least complete triple within its caps. The sorted
frontier implementation uses a prefix-minimum tree on C
to discard rows when a preceding row has no greater R.

At h=b<q<=18 start with the zero span or the span of any
column. Greedily adjoin the first outside column that
maximizes the number of real columns in the span. When
there are h, move the first h positions to the front,
preserving order within both position groups. Retain the
original order. Permute the chart, E and F together.
Recompute the physical stripe, projected rank A and every
label, with the earlier bound J. The field counts, signed
decoder and uniform projected masks still apply.

At each width extend the partition menu to quotient bit
length 24 or 25. Cubes of dimensions 23 or 24 use direct,
greedy or eligible prefix charts with the earlier exact
charges. At dimensions 19..24 also try ranks 4..7 with
or without the prefix and require full rank. Temporary
span bitmaps give literal omissions and headers. Use the
same whole caps and n-bit states.

At q23 add the shipped rank-six columns and syndrome 56
after a full-rank test. A frequency f omits exactly when
some functional vanishes on B_f and is odd on 56. Thus
F is the union of zero subcubes of the odd selector words.
Enumerate E and F exactly and use the actual stripe,
rank and labels. All added finite modes preserve the
eventual six envelopes.

## Compact bins with exceptional occurrences

For b<q<=20 use heights h=b+t<=q. Zero the low-zero stripe
of 2^(q-h) words in the right transform and read it on the left.
For s<B=2^b retained fields use the short code. Otherwise
one ordinary label occurs at most floor(s/B), or at most
2^t-1 in a full bin: equal counts 2^t would give nonzero
sum 2^(t-1)(Q-2)(Q-1) modulo Q=B+1, contradicting
the full bin zero-sum lemma above.

For t=1 there is at most one exception. Write a flag, label
and ordinal when present, with reservation bs+1+max(b,e)
and header debit at most b+e+1, where e indexes s slots.
For t=2..4, the listed format writes b label bits, k count
bits and c increasing e-bit ordinals. With cap a reserve
bs+b+k+a(e-b) and debit each read header at most b+k+ae.
Omit marked fields and the label from the ordinary alphabet.
Lookup uses the header label for marked ordinals and otherwise
indexes past earlier omissions.

The ranked option uses the same count cap, label, omissions and
stripe at t=2..7. Rank increasing ordinals p_j by sum binomial(p_j,j).
Greedily invert from the largest term. Pascal's identity shows
that fixing the largest p_c yields consecutive intervals of
length binomial(p_c,c-1), giving every rank from 0 to binomial(s,c)-1.
For width B_c=ceil(log2 binomial(s,c)), reserve
bs+b+k+max_c(B_c-bc) and debit each reached header at most
b+k+max_c B_c. Pad bins to public starts.

Dimensions 21..24 may use t=2..7 with established full-rank
charts, including the fixed dimension-23 rank-six chart. Use
the actual fixed-syndrome omissions, true stripe and retained
count for every bin. Restricted column rank bounds distinct
touched bins. Charge all headers, translated raw offsets,
stripe bits, canonical fields, packets, both uploads and actual
literal tails. Minimize complete probes within prior C and
right-state caps, keeping the preceding plan available.
Length-only layout and uniform projected masks preserve private
signed recovery. Absolute finite caps preserve all six bounds.

## Larger ranked bins with exact reservation peaks

For each selected dimension 21..24 ranked component also try
h=b+t<=q at t=8..11. Preserve chart, b, projected masks, word
order and all remaining charges. Zero the new stripe in the
transform and read its genuine words. Require lex decrease in
complete (T,C,R) with each coordinate within the original cap.

At retained count s>=B=2^b and exception cap k<=s/2, the largest
subset-rank width occurs at k. The ratio of consecutive terms
binomial(s,c)/B^c is (s-c)/(B(c+1)), so the exact reservation
peak occurs at min(k,floor((s+1)/(B+1))). Integral bc allows
ceiling the log after maximization. Short bins keep the usual
absent-label field. Charge maximum header debit for the
distinct-bin bound and the actual canonical fields and packets.
Absolute finite dimensions and widths preserve all six bounds.

Reciprocal chart in inverse-f64.md.

The Gold and reciprocal suffix composition is in apn-packed-head.md.
