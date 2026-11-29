# Local exact-state Walsh component

Use the packed Gold options in apn-packed-head.md and
apn-three-bit-head.md when their finite T and C guards pass.
The fixed n<4096 window also tries the two thin heads in
thin-head.md under their complete probe and communication guards.
The additional bounded menu in thin-extended.md composes
an actual thin suffix using both original projected masks.
All following local and composed modes describe the fallback.
The packed option has its own charged finite storage bound.

The outer protocol is specified in composition.md. It uses this
local component directly below the public switch and for the
separate suffix above it. Its single full head uses the same
word codec and cube decoder at the head width and public rank
defined there.
The local resource bounds and width comparison below concern
one invocation of this component.

The protocol is deterministic apart from one uniform client mask.
It uses one message and one reply per role. Put
\(\ell=\lceil\log_2(n+1)\rceil\). The incumbent
width is \(2\ell\) for \(n<65536\) and \(11\ell\) otherwise.
The applicable width rule below or in composition.md
selects \(b\). Set
\(B=2^b\), \(Q=B+1\), and \(m=\lfloor(n-1)/b\rfloor\).
The first \(bm\) input bits form \(m\) words in \([0,B)\).
The remaining \(s=n-bm\) bits have \(1\le s\le b\).
Split the \(m\) words into blocks of distinct power-of-two
sizes using the descending set bits of \(m\).
Identify a block of \(2^q\) words with \(F_2^q\).
All block boundaries and offsets are public.

## Packed right state

Left keeps n original bits. Right concatenates block Walsh spectra,
with canonical residues modulo Q and sentinel B. For m=0 right is
empty. Otherwise reserve bm+1 bits. Flag zero precedes ordinary
b-bit fields. Flag one precedes gamma count k>0, of length g=2rho−1,
rho=floor(log2 k)+1. Let e=max(1,ceil(log2 m)). For k=m pad after
the count. For 0<k<m, if g+m+rho floor((m−1)/e)<=kb, use sentinel
bitmap and rho-bit prefix count before each e-slot group except
the first. Otherwise h=max(1,ceil(log2(m/k))), B0=ceil(m/2^h).
Use buckets of 2^h keys and rho-bit prefix counts at internal
boundaries. Store sentinels by bucket and key. A record has h key
bits and h−1 thresholds for the longest common prefix with
either real boundary (zero at root) in midpoint search. Put
ordinary b-bit fields after metadata; pad to reserved length.
Since rho<=e, h+rho<=e+1, B0<=k, bucket metadata is
g+(B0−1)rho+(2h−1)k<=2ek<=bk. All-sentinel gamma uses g<=2k.

Open flag/count once for at most 2e+2 probes. Flag zero uses
indexed fields; all-sentinel uses no body. Dense mode checks bit
j and computes the smaller-key count with directory and the
partial group, then reads ordinary payload at j minus that count.
Its cost is bounded by b+e+rho. In bucket mode read counts at
the two boundaries (known at edges) for at most 2rho probes.
Use midpoint pivots in the local sentinel array. Match returns
sentinel; otherwise read payload at j minus smaller-key count.

Search compares the root directly. Track a real boundary and its
query prefix length s. With two real boundaries also track their
prefix r. The pivot's next bit after r selects its closer
boundary; its prefix with the other is r. With one real boundary
it is the closer one. Its thresholds encode its closer prefix,
with 0 true and h false. Compare pivot-to-tracked prefix c' with
s using known r or two threshold probes. If c'<s, query and
tracked key lie on the same side of pivot, retaining the tracked
boundary and s. If c'>s, pivot intervenes, replacing it with s
unchanged. If c'=s, compare after the common prefix and track the
pivot with the resulting length unless equal. Order gives branch
signs. For the new bracket keep r if the far boundary survives;
else scan thresholds from r+1 through first zero, using zero
when the second real boundary first appears. Nested r and
tracked s are nondecreasing.

At most h matched key bits and h threshold ones advance those
prefixes. Each of rho_i=floor(log2 k_i)+1 pivots (zero when empty)
charges at most five other probes: mismatch, closer choice, two
classifications, terminating threshold. Thus a field costs
at most b+2rho+2h+5rho_i<=b+2(e+1)+5floor((e+2)/2), since
rho_i<=min(rho,h+1). Per-field work is polynomial in ell. Each state fits n.

## Generator and messages

Set \(\theta=(\log_2 3)/2\), \(\xi=1-\theta\).
In a block of dimension \(q\), the baseline rank \(d_0\)
is the largest nonnegative integer with \(4^{d_0}3^q\le4^q\).
Thus \(d_0=\lfloor\xi q\rfloor\). Use the chosen local rank
\(d\) from the rule below.
Choose the columns of a binary map \(c:F_2^d\to F_2^q\)
in order by minimizing the conditional mean of
\[
 M=\sum_{a\ne0}2^{q-\mathrm{wt}(c(a))},
\]
given previously fixed columns and uniform independent
remaining columns. Break ties by smallest column integer.
Each unassigned coordinate contributes mean \(3/2\) for
each nonzero \(a\), so \(M\le(2^d-1)(3/2)^q\).
At the baseline rank this is at most \(2^{\theta q}\).
All offered ranks satisfy the injectivity guard below.
For \(d=0\) use the unique zero-dimensional map.

The public raw offsets are the set
\[
 E=\bigcup_{a\ne0}\{z\in F_2^q:z\odot c(a)=0\},
\]
where \(\odot\) multiplies coordinates. Generate, sort and
deduplicate the displayed subcubes. The repeated list length is
\(M\). No database-dependent plan or raw offset table is retained.

Draw a uniform mask \(x\) at the maximum block dimension,
zero for an empty partition. In a word target block of local
index \(i\), send \(y=x+i\) with zero extension of \(i\).
For a trailing-bit target send \(y=x\). Send \(x\) to role zero
and \(y\) to role one. Every block takes the low \(q\) query
bits, denoted \(x_q,y_q\), respectively. Zero sends the words
at all \(x_q+z\), \(z\in E\), in public offset order, and all
\(s\) trailing bits. One computes the rank of
\(a\mapsto y_q\odot c(a)\) on each block.
If its rank is below \(d\), send no block residue.
Otherwise send the selected Walsh residues of
\[
 S_y=\{u:u\cdot(y_q\odot c(a))=0\text{ for all }a\}
\]
in public traversal order, in \(b+1\) bits each for the
ordinary codec. The final singleton rule defines its direct field.
The client knows all block lengths and query rules.

## Public rank selection for local blocks

For a standalone local component, and for every block in
an outer suffix, retain its public length, record width,
stored spectrum and codec. Only the choice of generator
rank for addressing changes. For a block with \(M=2^q\)
records, let \(d_0=\lfloor(1-\theta)q\rfloor\).
Start at \(d_0\), and offer integer ranks from
\(\max(0,d_0-1)\) through \(\min(q,d_0+3)\) satisfying
\[
 (2^d-1)3^q<2^{2q}.
\]
The greedy conditional-moment generator for each rank is
globally injective, since a zero codeword at a nonzero
parameter would alone contribute all \(M\) masks to that
moment. The inputs to the generator are public. Form the
exact distinct union \(E_d\) of the submasks of the
complements of its nonzero words. The ordinary right
list has \(K_d=2^{q-d}\) fields on full masked rank and
is empty in a deficient branch. These local blocks use
the standing sentinel codec, irrespective of rank.

For a local record width \(b\) and the component's
shared key width \(e\), compare
\[
 b|E_d|+(b+G(e)/2)K_d,\qquad b|E_d|+(b+1)K_d,
\]
where \(G(e)=4(e+1)+10\lfloor(e+2)/2\rfloor\).
These are the block probe and reply bounds. Choose the
least probe bound under the baseline block's reply
ceiling, replacing it only on a strict probe decrease.
The shared count header and genuine trailing bits
are charged once and do not depend on the chosen ranks.
Both component bounds are therefore no greater than
the corresponding baseline bounds. For \(q=0\), the
only offered rank is zero. The incoming price menu
charges one ordinary right field here; the direct
singleton rule below governs the final layout.

The repeated submask bound for every offer is at most
\(8M^\theta\), by the same moment calculation as for
the head. Each exact count needs
\(O(M^\theta\operatorname{poly}(\ell))\) public bit work,
including the temporary index sorting and address cost.
The dimensions in the component's partition are
distinct, so adding those costs preserves
\(O(n^\theta\operatorname{poly}(\ell))\) over a whole
component. On the standalone route its chosen block
ranks use the same mask projections as before and are
chosen independently of database content and the request.
No rank information occupies the preprocessed state.

## Standalone widths and short spectra

At length s let ell_s=ceil(log2(s+1)). Try old width and each
2ell_s<=b<=min(s,44ell_s). Price m=floor((s−1)/b) words,
all blocks, one shared header if nonempty, tail s−bm and two
floor(log2 m)-bit masks. At m=0 send s literal bits with empty
masks. Strict T under C. O(ell_s) widths preserve work.

With m2=m−(m mod 4), pack the first m2 words as above. If
m mod 4>=2, the q=1 block chooses rank one (gate 3<4),
one raw word and one right residue, lowering both caps.
At y=0 recover raw. At y=1 read only frequency zero,
the two-word sum mod 2^b+1 in b+1 bits, and correct as usual.
Store any last singleton in b direct bits, always returned
with its original coefficient. The consecutive right length is
bm2+[m2>0]+(b+1)[m mod 4>=2]+b[m odd].
Key width weakly decreases. The two-word block costs b raw
and at most b+1 probes for its sum, with the same reply bits.
Setup writes the fixed fields directly; prior masks, literal
bits and rank choices on other blocks still apply.

## Correctness and complete views

For a trailing bit use the direct copy. In a deficient target
block some nonzero parameter obeys \(y_q\odot c(a)=0\);
thus \(y_q\in E\) and the raw reply contains \(f(x_q+y_q)=f(i)\).
For full rank let \(K=2^{q-d}=|S_y|\). Character orthogonality
on the binary subspace gives, in \(\mathbb Z/Q\),
\[
 K^{-1}\sum_{u\in S_y}(-1)^{i\cdot u}\widehat f(u)
 =\sum_{a\in F_2^d} f(i+y_q\odot c(a)).
\]
The identity holds since the sum of a nontrivial sign character
is zero by pairing with one element where it has sign minus
one, and the orthogonal complement of \(S_y\) is the image of
the rank-\(d\) map. The odd modulus makes \(K\) invertible.
For \(a\ne0\), the corresponding raw relative offset is
\(y_q\odot(1+c(a))\in E\).
Subtract these terms to recover the original word, then its
requested bit. For a fixed target the right mask is a
permutation of the uniform left mask. Each role's full view is
a deterministic function of public \(n\), its stored state and
its one mask. Thus the whole view distribution is target
independent, even for a fixed database.

## Worst-case work

At baseline ranks the right subspace has at most \(2\cdot2^{\theta q}\) fields.
The raw list has at most \(2^{\theta q}\) words. Since the block
dimensions are distinct, \(\sum 2^{\theta q}\le
m^\theta/(1-2^{-\theta})< (5/2)m^\theta\) for \(m>0\).
The two roles use at most
\(b+2e+2+(3b+4(e+1)+10\lfloor(e+2)/2\rfloor)(5/2)m^\theta\) probes. The trailing
bits cost at most \(b\), and header probes contribute the one
additive \(2e+2\) term. Communication is at most
\(2\ell+b+(3b+2)(5/2)m^\theta\) bits, including uploads.
The selected local ranks preserve both price bounds by
their exact per-block comparisons. For \(m=0\) the reply
is the trailing database. Both asymptotic
bounds are \(O(n^\theta\ell^{1-\theta})\).

## Probe comparison with width \(2\ell\)

For \(n\ge65536\) put \(N=n-1\) and let \(m_0,m_1\) denote
the word counts at width \(2\ell,11\ell\), with corresponding
key widths \(e_0,e_1\). Then \(m_1\le m_0\), \(e_1\le e_0\),
\(m_0\ge256\), \(e_0\ge\ell/2\), and
\[
 \frac{m_1}{m_0}\le\frac{2N}{11(N-2\ell)}\le\frac{11}{60}.
\]
Indeed \(N\ge2^{\ell-1}-1\). For \(\ell\ge17\), the
last lower bound for \(N\) is at least both
\(2\ell(2^{\lfloor \ell/2\rfloor}+1)\) and \(121(2\ell)\).
Check \(\ell=17,18\). An increment of two multiplies
the lower bound by at least four and each right side
by less than three. The first comparison implies
\(m_0\ge2^{\lfloor\ell/2\rfloor}+1\). The second
gives the ratio bound after flooring.

Write \(G(j)=4(j+1)+10\lfloor(j+2)/2\rfloor\). It is
nondecreasing and \(G(e_0)\ge9e_0+9\ge(9/2)\ell\).
Therefore
\[
 33\ell+G(e_1)\le\frac{25}{7}(6\ell+G(e_0)).
\]
Both \(2^{19}<3^{12}\) and
\(11^{19}15^{24}<60^{19}4^{24}\) are exact integer inequalities,
so \(19/24<\theta\) and \((m_1/m_0)^\theta<4/15\).
The variable probe term at width \(11\ell\) is therefore
less than \(20/21\) times its width-\(2\ell\) counterpart.
The saving is at least
\((5/4)\ell m_0^\theta>9\ell\), which covers the at most
\(9\ell\) increase in additive trailing and header costs.
The explicit whole probe bound thus strictly improves on
every length where the public width changes. Communication
uses its displayed bound at the new width with \(b=O(\ell)\).

## Charged bit work

The transform costs \(O(q2^q)\) additions/subtractions of
\(O(\ell)\)-bit integers per block. Even charging \(O(\ell)\)
work per addressed bit gives \(O(n\ell^2)\) total preprocessing.
The right encoder scans its temporary residues to collect the
sorted sentinel positions. In the bitmap case a linear scan writes
its bits and computes every prefix count in order. In the threshold
case a linear pass assigns keys to buckets and writes the rank directory,
then a depth-first walk of each nonempty bucket tree
computes the longer boundary prefix at each node directly from
the temporary positions and writes the local threshold array. There are
\(k\) nodes and each uses \(O(\ell)\) temporary-key bit accesses
and \(O(\ell)\) output bits. Address arithmetic and the temporary
list cost stay within the stated preprocessing bound. Public planning and writing
ordinary state fit this preprocessing bound. Discard all
residues, auxiliary buffers and planning data after setup.

For the online public generator, after \(j\) columns let
\(u_a=2^{j-\mathrm{wt}(c_{<j}(a))}\) for \(a\ne0\) and \(u_0=0\).
Put \(M_j=\sum_a u_a\). For column \(v\), the next partial
moment is \((3M_j+\widehat u(v))/2\), because one more column
multiplies \(u_a\) by two for \(a\cdot v=0\) and by one otherwise.
The suffix expectations are common to all choices. Compute
the entire binary Walsh transform of \(u\) and choose the
least column minimizing its entry. Each transform uses
\(O((d+1)2^d)\) integer additions and subtractions. The
addressed arrays and integers have \(O(\ell)\)-bit addresses
and entries. All \(q\) stages cost
\(q(d+1)2^d\operatorname{poly}(\ell)\) bit operations, within
\(2^{\theta q}\operatorname{poly}(\ell)\).
Generate and sort the raw offsets with charged comparison
sorting. Binary elimination and traversal of an affine basis
enumerate the selected right frequencies in
\(2^{\theta q}\operatorname{poly}(\ell)\) bit work.
The left addresses each word at its public index.
The right uses addressed bitmap directories or sentinel list searches
with the shared header.
The client regenerates the same orders, binary searches its
received raw blocks, and computes a charged dot product and
modular sum per returned residue or correction term. All
counters, stored-entry addresses and arithmetic use
\(O(\ell)\) bits. Hence both server and client work are
\(O(n^\theta\operatorname{poly}(\ell))\) on every branch.
The six supported expressions are bound in bounds-proof.md.

## Relation to earlier constructions

Henzinger and Ragavan retrieve via finite differences of
stored evaluations, or by Fourier-sparse cone-delta functions
in their smaller-state construction. The direct parent
stores singleton spectra directly. This version omits the
unqueried difference coefficient of the selected two-word
block and recomputes the suffix-funded head condition
using its smaller right layout.
[Finite-difference construction](https://eprint.iacr.org/2025/2008)
[Modular-forms construction](https://arxiv.org/abs/2611.11859)

Reciprocal chart in inverse-f64.md.

The Gold and reciprocal suffix composition is in apn-packed-head.md.
