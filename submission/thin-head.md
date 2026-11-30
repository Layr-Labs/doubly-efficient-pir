# Thin spectral heads

At 2<=n<4096 try d=2 then 3, q=2d, N=2^q,
b=floor(n/N)>0 and a literal suffix r=n−Nb.
Use word address zero for a literal target.

Write v=(a,beta). At d=2 use binary dot product and
G(x)= (x_0+x_1,x_1). At d=3 use F8 trace and G(x)=x^6.
Take A={(x,G(x))}, h(v)=(-1)^(a dot beta), and J the swap.
For k≠0, k dot (G(x)+G(x+k)) is one. At d=2 this
is k_0+k_1+k_0k_1. At d=3 write x=ku, k^7=1, and
the trace is Tr(u^4+u²+1)=1. Thus f=sum_(u in A) chi_u
cancels in pairs when beta≠0 and h(v)=1. At beta=0,
orthogonality gives support only at a=0. Consequently
(1+h)f=2^(d+1) times the delta at zero.

At b>q choose the smallest absent lambda in 0..N,
encode x as x−[x>lambda] in Q=2^b−1 and invert by
u+[u>=lambda]. Field width w=b, label length l=q+1.
Otherwise use Q=2^b+1, w=b+1, l=0. Store the full
Walsh tables of words and h times words. The first
role holds the label and the second the literal suffix.

Send uniform x and x+Ji for target address i. Each
role returns fields at its mask plus A and its fixed
extra bits. The polar identity contributes h(i) to the
right signed sum, yielding 2^(d+1)chi_x(i) times the
coded word. Normalize by these units, undo the label,
and take the indexed bit, or use the literal response.
Both complete views are deterministic functions of
their uniform local masks and database states.

T=2^(d+1)w+l+r, C=T+2q, states Nw+l and Nw+r,
each at most 2n. Use only strict T under current C.
No original head copy is retained. The bounds charge
both transforms, all physical bits and exact decoding.
Other lengths use the inherited selector.

## Public zero padding

After the graph and trim choices, try both thin heads below
65536 at b=ceil(n/N) when n<bN. Transform the whole padded
cube, target only real bits and send no literals. Select
sequential strict T within prior C and 38n per role.

For m=ceil(n/b), at most m+(m<N) word values occur: all
fully padded words are zero. If this is below 2^b, the least
absent label is at most min(N,2^b−1). Charge min(b,2d+1)
bits and use Q=2^b−1. Otherwise use Q=2^b+1 with b+1-bit
fields. The same decoder recovers partial real words.
This deterministic padding differs from finite differences.

## Shifted radix packets

For either true literal tail or padding, retain the above
label rule. For local mask z sort the address set z+A.
Store one packet per distinct key, lexicographically, of
L=ceil(log2(Q^(2^d))) radix bits. Read and return that whole
packet and the original role's label or literal. The client
maps digits back to offsets using its masks. For K keys,
states KL+l and KL+r, T=2L+l+r, C=T+4d. Charge both
spectra and all writes. Keep strict T under C and both
38n caps. Deduplication differs from finite differences.

## Parallel four-word components

For g=1..16 below 65536 take 4g b-bit words via floor width
and literals or ceiling width and padding, b>0. Use the real
word-count absence test, one min(b,bit_length(4g))-bit label
if available, otherwise Q=2^b+1.

Each group uses h(0)=1 and h(a)=−1 for nonzero a in F2².
Its exponent a0+a1+a0a1 has polar swap J. Transform D and hD
per group. For each frequency store its g radix residues in
L=ceil(log2(Q^g)) bits. Append label left and literal right.
Send uniform x and x+Ji for within-group target i, or i=0 for
a literal. Read one cell per role. The selected left digit
plus h(i) times the right has input factor 1+h(a+i), hence
equals 2 chi_x(i)D(i). Normalize and invert the label.
Both views uniform, T=2L+l+r, C=T+4, states 4L+l and 4L+r.
Charge both transforms and physical bits, keep strict T within
C and 38n. Batching differs from finite differences.

## Four-word groups in the genuine suffix

For d=2,3 take the full thin head at floor width and encode
its real remainder with the above groups. Offer fixed fields
or shifted keys on the head, paying its own label. The tail
charges all its actual zeros, label, and literals. Project
each full mask to the low bit of each d-bit half. Projection
is uniform and commutes with J. Main target uses its address,
suffix uses the zero-extended within-group index, literal
uses zero. Both pieces send every time, with public boundaries.
Views determined by the full uniform masks. Add both probes
and physical states, charge 4d uploads once. Keep strict T
under C and both 38n caps. This finite joint selector differs
from finite differences and preserves all six envelopes.

## One mixed-radix packet for both replies

For each coupled shape, key each full mask by its ordered
head frequency set and projected group mask. Store one cell
per distinct key per role, in sorted key order. Use the
2^d head residues as the low base-Q digits and the g suffix
residues above them in base Q1. A cell costs
L=ceil(log2(Q^(2^d) Q1^g)) bits. Read the full cell, and
split at Q^(2^d) before the inherited two decoders. Both
actual labels remain on the left, genuine literals on the right.

With K keys, T=2L+l_head+l_tail+r_literal, C=T+4d.
States are KL+l_head+l_tail and KL+r_literal. Keep strict
T under prior C and both 38n caps. No extra upload or
persistent index is needed. The finite mixed-radix layout
charges every replicated digit and differs from the published
finite-difference evaluation.


## Direct radix even with a missing label

After the joint selector, also offer the standalone shifted
thin packets and four-word groups in Q=2^b+1 without recoding,
when the ordinary rule could use a missing label. Keep both
true literal tails and zero-padded head shapes. The cell
geometry, masks, field order, phase normalization and true
targets are unchanged. The left omits the label entirely.
If the packet contains a digits and the state has K keys,
reserve L=ceil(log2(Q^a)), T=2L+r, C=T+2q and state lengths
KL and KL+r. Here q=2d for shifted thin and q=2 for groups.
Keep strict T under prior C and both 38n caps. In a one-group
width b>=3 case two added digit bits cost less than the
three-bit label. All priced choices remain in the bounded
window. Comparing distinct radix encodings differs from
finite-difference polynomial evaluation.


## Independent label choices in the combined packet

After the standalone direct offers, return to the joint
keys and try omitting either feasible label or both.
A side without a label uses its own Q=2^b+1, with its
original data; a retained label keeps its absent map and
Q=2^b−1. Apply this separately at the head and tail widths.
Recompute the product radix, exact cell widths, both state
sizes and charged labels. Both transforms and decoders
use their selected ring independently. Keep strict T within
the preceding C and both 38n caps, using the same masks.
The finite encoding choice differs from finite differences.


## Shared fields for direct shifted packets

At d=3,b>=4 store one b-bit slot and one sentinel flag
per frequency. Store zero in the slot for sentinel 2^b.
Each sorted shifted key also has a fixed header. At b>=8
reserve one presence bit; if set, read the eight global
flags at that key's actual frequency addresses. At b<8
reserve eight header bits: prefix 0 means no sentinel,
10 gives one with a three-bit position, 110 gives two
with a five-bit lexicographic pair rank, and 111 reads
the eight global flags for at least three sentinels.
Read only the used metadata and b bits per ordinary field.
For j sentinels the extra charge is <=1+jb: small headers
use 1,5,8 or 11 probes for j=0,1,2 or >=3. The wide
presence-and-flags charge is 1 or 9, within the same bound.

Rebuild and send L=8b+1 radix bits. The binomial expansion
of (1+2^-b)^8 is bounded by the finite geometric series of
ratio 8*2^-b<=1/2, strictly below two; it also exceeds one.
Thus ordinary fields plus metadata cost <=L probes per role.
With K actual keys and reservation H, each state uses
64(b+1)+KH bits and the right appends the actual r literals.
Keep T=2L+r,C=T+12 under prior caps with strictly lower
right state and both 38n caps. The masks and local view law
hold. Shared residues differ from finite-difference evaluation.
