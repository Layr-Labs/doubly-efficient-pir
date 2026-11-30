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

For g=1..16,n<65536 use 4g words via floor width with
literals or ceiling width and zeros. Require b>0. Use
the real absence test and one min(b,bit_length(4g))-bit
label if feasible, else Q=2^b+1.

On each F2² group use h(0)=1,h(a)=-1 otherwise, with
exponent a0+a1+a0a1 and polar swap J. Transform D and hD.
Pack each frequency's g residues at width L=ceil(log2(Q^g)).
Store label left, literals right. Send uniform x
and x+Ji for within-group i, or i=0 for literals. Read one
cell per role. Combine requested digits with right weight
h(i): input factor 1+h(a+i) leaves 2 chi_x(i)D(i).
Normalize and undo label. Views uniform. T=2L+l+r,C=T+4,
states 4L+l and 4L+r. Bill both transforms, strict T under
C and 38n. Batching differs from finite differences.

## Four-word groups in the genuine suffix

For d=2,3 use full thin floor-width head and above groups
on true remainder. Head options are fields or shifted keys,
with its own label. Bill suffix zero fill, label, literal.
Project full masks to low bit of each half, uniform and
commuting with J. Use full head address, zero-extended
within-group suffix index, or zero literal shift. Always
send both pieces at public boundaries. Bill actual reads,
states and one 4d-bit upload pair. Keep strict T under C
and 38n, with unchanged privacy and eventual bounds.

## One mixed-radix packet for both replies

For each coupled shape sort distinct keys (ordered head
frequencies, projected group mask). Each record concatenates
low 2^d base-Q head digits and g base-Q1 suffix digits at
L=ceil(log2(Q^(2^d) Q1^g)). Split by Q^(2^d) and apply the
old decoders. Both labels left, true literals right.
For K keys, T=2L+l_head+l_tail+r_literal,C=T+4d;
state lengths KL+l_head+l_tail and KL+r_literal. Require
strict T under prior C and 38n. No extra index or upload;
charge every replica. This finite layout differs from
finite-difference evaluation.

## Direct radix even with a missing label

For standalone shifted thin and four-word groups, also
offer Q=2^b+1 using original words even if a label fits.
Try true literals and padded heads. Use the same geometry,
field order, masks and decoder without the label. For a
digits and K keys, L=ceil(log2(Q^a)),T=2L+r,C=T+2q,
states KL and KL+r; q=2d for shifted thin, 2 for groups.
Require strict T under C and 38n. For one group at b>=3,
two added radix bits cost less than the three-bit label.
All choices are finite and differ from finite differences.

## Independent label choices in the combined packet

For joint keys let head and tail keep feasible Q=2^b−1
labels or independently switch to original words and
Q=2^b+1. Charge actual product radix, lengths, labels
and states. Each side transforms and decodes in its own
ring with the same masks. Keep strict T within prior C
and both 38n caps. This finite choice differs from finite
differences.

## Shared direct fields

At d=3,b>=4 store each b-bit residue, using zero for sentinel
2^b and one global flag per frequency. A key reserves H=1
bit at b>=8, indicating whether to read its eight flags.
At b4..7 reserve H=8: prefixes 0,10,110,111 mean zero, one
(with three-bit position), two (five-bit lexicographic
pair rank), or >=3 (read eight flags). Read only used header
bits and b bits per ordinary field. With j sentinels the
metadata costs at most 1+jb: 1 or 9 for wide words, and
1,5,8 or 11 for the four narrow cases.

The rebuilt radix packet uses L=8b+1 bits, since
1<(1+2^-b)^8<2 by the finite geometric bound with ratio
8*2^-b<=1/2. Reads per role are <=L by the header bound.
K actual keys use 64(b+1)+KH state bits with r extra
literals on the right. Keep T=2L+r,C=T+12 under prior
caps, strictly lower R and both 38n caps. The old masks,
signed inversion and complete views apply. Shared
residues differ from finite-difference evaluation.
