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

After the cubic graph and trimmed selectors, also try these
two thin heads for n<65536 at width b=ceil(n/N), when n<bN.
Append bN−n public zeros and discard the literal route in this
offer. Only original bit indices are legal. Charge both full
spectra, all fields, any missing-label header, and both masks.
Among two eligible thin choices apply the original sequential
strict T and weak C rule, with both per-role states at most 38n.

Let m=ceil(n/b). At most m+(m<N) distinct words can occur,
since every entirely padded word is zero. If this is below
2^b, the smallest absent label lies in 0..2^b−1 and at most N,
so it fits min(b,2d+1) bits. Use the existing Q=2^b−1 codec.
Otherwise use Q=2^b+1 and b+1-bit fields. The existing masks,
cone identity and exact inverse recover even a partial word;
padding only changes the fixed data and charges. This extends
the fixed thin chart by deterministic padding and an absence
test from the number of real words, distinct from evaluating
the published finite-difference polynomial.


## Shifted radix packets

After the padded selector, offer each thin head with either
its true literal tail or end padding. Use the same label rule
on the actual head word count. For each mask z let its packet
key be the sorted set z+A of spectrum addresses. Store one
packet for each distinct key, in lexicographic order. Each
packet encodes 2^d residues in base Q using
L=ceil(log2(Q^(2^d))) bits. In either role read the whole
packet for its local mask. The client knows that mask, decodes
the digits and maps their addresses back to offsets in A.
The label and literal bits remain at their original role ends.
The same cone decoding and uniform queries apply.

With K distinct keys, sizes are KL+l and KL+r.
T=2L+l+r and C=T+4d. The plan requires strict T under the
preceding wire cap and both 38n state caps. Setup charges
both spectra, exact key generation and every radix write.
The fixed finite window leaves every eventual bound intact.
This radix sharing between actual shifted keys changes the
thin spectral array, distinct from finite-difference evaluation.
