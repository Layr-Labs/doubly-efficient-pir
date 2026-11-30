# Local exact-state Walsh component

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

Compute unnormalized Walsh residues mod Q in each block;
concatenate in block/index order, with sentinel B=2^b.
The singleton exception below has its own direct field.

Left stores n original bits. Right reserves bm+1 for
m>0 (empty at m=0), concatenating Walsh residues mod Q.
Flag zero gives b-bit fields. Flag one gives gamma count
k>0 of length g=2rho−1,rho=floor(log2 k)+1. Put
e=max(1,ceil(log2 m)). Pad after gamma if k=m. Gamma writes rho−1 zero bits,
then rho bits of k most-significant first.
For 0<k<m use bitmap and rho-bit prefixes each e-slot
group except first if g+m+rho floor((m−1)/e)<=kb.
Else h=max(1,ceil(log2(m/k))), B0=ceil(m/2^h).
Use 2^h-key buckets and rho-bit prefixes at boundaries.
A sentinel record has h key bits and h−1 closer-prefix
thresholds for midpoint search (zero at root). Bucket
interval (a,z) starts at (−1,k_i) and uses floor((a+z)/2);
each child replaces one endpoint. Store key bits most
significant first. Sort by bucket and key. Ordinary fields follow, with fixed padding.
Since rho<=e,h+rho<=e+1,B0<=k, metadata costs
g+(B0−1)rho+(2h−1)k<=2ek<=bk. All-sentinel g<=2k.

Open flag/count once for at most 2e+2 probes. Flag zero uses
indexed fields; all-sentinel uses no body. Dense mode checks bit
j and computes the smaller-key count with directory and the
partial group, then reads ordinary payload at j minus that count.
Its cost is bounded by b+e+rho. In bucket mode read counts at
the two boundaries (known at edges) for at most 2rho probes.
Use midpoint pivots in the local sentinel array. Match returns
sentinel; otherwise read payload at j minus smaller-key count.

At root compare directly. Keep a real boundary and its
matched query prefix s, plus shared prefix r between two
real boundaries. The pivot's first bit after r gives its
closer boundary; its prefix with the other is r. With
one boundary it is the closer one. Thresholds encode the
closer prefix with 0 true and h false. Test pivot prefix
c' against s using r or two thresholds. At c'<s retain
boundary and s (same side); at c'>s track intervening pivot
at s. At equality compare after the prefix and track pivot
unless equal. Keep r if far boundary survives; else scan
thresholds from r+1 to first zero (zero when second real
boundary first appears). Both prefixes only grow.

At most h matched key bits and h true thresholds advance
them. Each of rho_i=floor(log2 k_i)+1 pivots (0 when empty)
costs up to five other probes: mismatch, closer-choice,
two tests and final threshold. With rho_i<=min(rho,h+1),
field cost <=b+2rho+2h+5rho_i<=b+2(e+1)+5floor((e+2)/2).
Work is poly(ell) per field and each state fits n.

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

## Public width selection on the standalone route

For an original local length \(s\), keep its previous
width as incumbent. Offer every integer width from
\(2\ell_s\) through \(\min(s,44\ell_s)\), where
\(\ell_s=\lceil\log_2(s+1)\rceil\). At a width \(b\)
compute \(m=\lfloor(s-1)/b\rfloor\), the exact block
rank prices above, one key header if \(m>0\), and the
trailing cost \(s-bm\). Charge two uploads of
\(\lfloor\log_2 m\rfloor\) bits each if \(m>0\).
For an empty word layout, both uploads and the right
reply are empty, and the left sends its whole raw
state. This is one round and independent of the target.

Choose a strictly smaller probe bound only within
the incumbent's communication ceiling. Every offered
width meets the lower guard \(b\ge2\ell_s\) used in the
right codec proof. All widths have order \(\ell_s\).
The division, candidate raw and right layouts, and
selected mask length depend on the public length alone.
The resulting physical storage, marginal privacy and
correctness arguments therefore apply at the selected
width. Planning at most \(44\ell_s\) widths keeps
\(O(s^\theta\operatorname{poly}(\ell_s))\) bit work.

## Direct state and reply for a singleton spectrum

After selecting the local width and all local ranks from
the preceding rule, write \(m'=m-(m\bmod2)\). If the
dyadic partition contains a dimension-zero block, it is
the last record. Its sole Walsh coefficient equals the
original word, in \([0,2^b-1]\). Keep that word in its
own fixed \(b\)-bit field after the encoded spectrum
of the first \(m'\) words. Apply the usual sentinel codec
to those \(m'\) words alone. There is no codec prefix
when \(m'=0\), and the right state is empty when \(m=0\).

The public right offset of the singleton is \(bm'+1\)
if \(m'>0\), or zero otherwise. The right role always
reads and sends all \(b\) bits of that field when it
exists. Its local spectrum and correctness use the
same unique character and no raw correction, since
the block's rank is zero. Both query masks and the
complete view arguments stay valid for the chosen
public partition. This direct field needs no auxiliary metadata.

The count header for the nontrivial part uses
\(e'=\max(1,\lceil\log_2m'\rceil)\) when \(m'>0\).
It is absent when \(m'=0\). Keep all selected block
ranks from the original \(m\)-word plan. For \(q>0\)
the old exact raw offset and right field counts remain
in force, with the codec bound at \(e'\le e\).
The singleton's right reply costs \(b\) bits and
its probe charge is \(b\). Its earlier right charges
were \(b+1\) bits and \(b+G(e)/2\) probes. These facts
give a strict local probe and reply saving whenever
\(m\) is odd. The standalone uploads and trailing
fields are unchanged.

The incoming singleton layout has right-state length \(bm+1\) for \(m\ge2\),
\(b\) for \(m=1\), and zero otherwise. Its layout is
computed directly from the selected public word count.
The singleton is copied once in setup and read with a
public address, within all prior bit-work envelopes.

## The two-word block stores only the requested sum

If a selected local word count \(m\) has its second-lowest
binary bit set, there is one dimension-one block. The local
rank menu always chooses rank one there. The baseline rank
zero has no raw words and two right fields. Rank one is
eligible since \(3<4\); its greedy generator is the single
nonzero coordinate, with one raw word and one right field.
At the common key width the rank-one probe upper bound is
\(2b+G(e)/2\), below the rank-zero \(2b+G(e)\).
Its reply bound \(2b+1\) is also below \(2b+2\).

In this block the right local mask of zero has deficient
rank. It sends no item, and its target is already in the
one translated raw word. The right mask of one has full
rank and selects only frequency zero. This is the sum of
the two original words modulo \(2^b+1\). The client retains
the same raw correction and odd-ring reconstruction.
The difference coefficient is therefore never
needed by a legal query. Store the sum in a single fixed
\(b+1\)-bit right field and read that field only when the
block has full masked rank.

Let \(m_2=m-(m\bmod4)\). Encode the first \(m_2\)
frequencies with the ordinary sentinel codec, then the
two-word sum if present, and then the usual singleton
if present. A nonempty packed prefix has length \(bm_2+1\).
Each direct field begins at the end of the previous
public field. Thus the right length is
\[
 bm_2+\mathbf1_{m_2>0}
 +(b+1)\mathbf1_{m\bmod 4\ge2}+b\mathbf1_{m\bmod2=1}.
\]
The key width of the packed prefix is at most its previous
value. Keep the selected ranks of all blocks. The two-word
block costs \(b\) raw probes and at most \(b+1\) direct
right probes, an improvement over its former sentinel
read charge. Its reply bill is the same \(2b+1\).
The shared count header is charged only for the packed
prefix, and its width weakly decreases. The old singleton
and trailing charges, query lengths and projection rule
retain their earlier values.

All decisions are from the public word count and the
receiving role's local query. The states store the charged
strings above. Deterministic setup can form the sum directly,
and both right length and the complete probe charge decrease
whenever the two-word block is present. No query reads the
omitted frequency. The left state and all other setup and
online bounds remain as proved.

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

The deterministic setup uses a constant number of sequential
bit tapes for the Walsh passes. A tape operation reads or
writes one bit and advances or rewinds its head by one cell.
Use a fixed finite alphabet with delimiters. Source records,
scratch records and destination records are streamed in their
displayed layouts. Reading the input into tapes and writing
the two final bit-addressed states is charged at up to
\(O(\ell)\) bit work per address and bit, totaling
\(O(n\ell)\) for those transfers.

In a block of \(N=2^q\) words, stage \(j\) pairs corresponding
positions of the two halves of each successive \(2^{j+1}\)-word
interval, for \(0\le j<q\). Stream the first half into
a scratch tape. Rewind that tape through the just written
half. Stream the second half and reread the first half
side by side. For each corresponding pair \((u,v)\), emit
\((u+v)\bmod Q\) to the destination and \((u-v)\bmod Q\)
to a second scratch tape. Rewind the differences and append
them to the destination before moving to the next interval.
Reuse the two scratch tapes, and swap the roles of the
source and destination tapes between stages. Charge complete
rewinds and all reads and writes. This yields the usual
in-order Walsh butterfly array. Two ripple arithmetic passes
and a conditional addition or subtraction of the fixed
\(Q\) take \(O(b+1)\) bit operations per pair, using tape
buffers of that width, including any needed rewinds.

Word and interval lengths are maintained by increasing
binary counters and overflow flags. Each counter starts at
its least significant end. Its head visits and resets only the
carry prefix, then moves back across that prefix. Over \(H\)
increments the number of changed bits and traversed cells is
\(O(H)\), since bit \(i\) changes at most
\(\lceil H/2^i\rceil\) times. In the interval counter the
length is \(j\) and \(H=2^j\); for \(j=0\) one word is an
entire half. Resetting the counter costs \(O(j+1)\), which is
also \(O(2^j)\). Record fields have fixed width \(b+1\),
so their delimiters and tape moves are charged within their
linear bit cost. These counters and the public stage counter
generate every interval boundary. No random address is used
inside the butterfly passes. A stage costs \(O(N(b+1))\),
including all scratch and destination head movement.
Thus all transforms cost
\(O(\sum_q q2^q(b+1))=O(n\ell)\).

One post-transform scan collects the sorted sentinel keys
and copies the ordinary payload. Charge up to \(O(\ell)\)
bit work per addressed bit of any transient array in this
encoder. The dense bitmap, directory and final layouts
use \(O(n)\) written bits. Computing the count and the
sequential prefix ranks takes \(O(m\ell)\) work even with
full-width count arithmetic. Any materialized list of
\(k\) sentinel positions has \(O(k\ell)\) bits.
The bucket grouping and threshold construction process
each sentinel a constant number of times, including a
depth-first walk of each midpoint tree. Each visit uses
\(O(\ell)\) addressed bit operations on the pivot and its
real boundary positions, plus \(O(\ell)\) address-bit work
per accessed bit, for \(O(\ell^2)\) total per sentinel.
The bucket and bitmap directory prefixes take at most
\(O(m\ell^2)\) work under the same conservative accounting.
Since \(m\le n/b\) and \(b\ge2\ell\), these costs are
\(O(n\ell)\). Public loops, parameter computation and the
left raw copy are charged as well. The setup uses no
database-dependent retained advice. Discard all scratch
tapes, temporary buffers and keys after producing the states.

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

## Published work and mathematical novelty

EUROCRYPT obtains Hasse derivatives by finite differences.
Our binary rank charts recover odd-ring Walsh sums with
translated raw records.
[Henzinger and Ragavan](https://eprint.iacr.org/2025/2008)

Modular forms give cone deltas via the valence formula.
Our rank13 charts use binary deficiency and omissions.
[Henzinger and Ragavan](https://arxiv.org/abs/2611.11859)

The q58/59 terminal prefixes save eight and seven probes
with equal C,R. Dimension60 uses explicit binary pair
moments and an odd-selector omission subcube. The finite
guards preserve the uniform index.


## Guarded full bins for selected medium lengths

MEDIUM_BINS lists widths, ranks and syndromes for 27 inputs n=b2^q.
The fifteen upper rows reach q=20. Charts are regenerated as below.
Both roles and the client regenerate medium_geometry. For each
nonzero row selector, enumerate all submasks of the row's zero
positions and insert them in E. Insert the same submasks in F
if the row selector pairs oddly with z. These are exactly the
deficient and omitted unions. Count E and F directly before
pricing the branch and use these same lists in setup and recovery.
At n=983040 the public sixteen columns with z=1 give 2552 raw
and 1803 omitted positions by those two unions.

Use the full signed diagonal reconstruction and one tight prefix
bin of length 2^q-|F|. All inputs are real. Charge addressed fields,
raw probes, frames, and both uploads. The prior floor recomputes
the selected predecessor cubes and compares their complete quote
to the inherited selector. At these bounded sizes the last active
branch is one of five examined by medium_prior_floor; the
later transport guards cannot replace it at an equal complete
quote. If no prior plan matches, keep the predecessor.

For the old floor use a common all-ones right mask. In each cube
count its full fields and fixed headers exactly at the reached
bins. Use one common left mask minimizing total overlap between
translated raw unions and stripes, counting overlap only once.
Direct cubes cost their raw bits. This lower bound holds on an
all-zero database. Switch only if the new probe cap is strictly
below the floor and complete wire fits the old bound. Right
reserve fits the old bound except at 917504 and 12582912.
At both lengths right fits n and left stores n. All new computations are bounded.


### Grouped absent-label bins without a stripe

For an already accepted medium cube, order b low coordinates
first. Use their complement to group the same retained spectrum.
Each group has L_g<=B=2^b entries and omits a label in
0..L_g. Store that label in bit_length(L_g) bits, then the
b-bit rank of each residue with that label skipped. This holds
also at L_g=B and needs no input stripe. Empty groups store
nothing. Regenerate the permutation, groups and positions
publicly. Apply the same permutation to record coordinates
and both masks. Charge one metadata read per reached group.

If the low columns span rank A, a full reply of K fields has
at least 2^(b-A) entries per reached group, because masking
columns can only lower the low rank. Thus bill the largest
K/2^(b-A) metadata widths plus all K fields and raw reads.
Wire is unchanged from the guarded whole bin. Right fits n.

Require the new probe cap below a physical whole-bin floor.
For the old full right mask, take a row w and fix its coordinates
to the pinned mask, with wrong parity for the chosen syndrome.
When its pinned active columns span the full rank, the free
frequency coset is entirely retained and unqueried. Put zero at
its first c frequencies, one elsewhere. This rare set is a
disjoint union of popcount(c) affine subcubes. Its inverse Walsh
sum has at most 3^popcount(c) values, and the delta adds at most
one. The guard requires fewer than B+1 values, so a constant
raw shift avoids digit B, changing only omitted DC. The old
whole-bin header reads its count-c prefix with first rare label
zero. All K fields have value one and cost b probes each.
Charge that exact debit and raw reads for the guard. Keep the
whole-bin plan if no grouped offer passes. Bounds are finite.


### Balanced predecessor witnesses through dimension 22

At n=b*2^q with q=21 or 22 and b=8,9,10, also try grouped
rank-five charts without a stripe. Regenerate the greedy q21
chart and syndrome 6 or the prefixed q22 chart and its chosen
syndrome. Check the actual predecessor: the prefixed rank-five
height-12 colex layout at the same width, with its complete quote.

For each older cube, every high frequency group has the same
length-4096 low spectrum. The public BALANCED_RARE row supplies
the common nonzero value v and the positions of zeros. Replace
frequency 15 by v*(1+2^(12-b)+count) modulo 2^b+1 to balance
the sum. Each signed inverse has all 4096 legal b-bit digits
and the index-zero digit is zero, checked in the selector.
Tensor the all-one high spectrum to obtain a database with
zero stripe, supported at high spatial index zero. Scaling by v
preserves the zero frequencies, balance, and zero stripe.

Use all-ones right mask and one left mask minimizing old raw
overlap with stripe. For each reached high group subtract the
actual omissions before counting the rare bins. Count its first
eligible colex header plus b probes per requested nonrare field.
Rare fields cost zero extra and short bins use fixed label width.
Require strict probe improvement and weak wire, with right state
at most n. For example, at n=33554432 the actual predecessor floor
1575712 and wire1504092 become 1568560 and1495900. Right allocation
grows from33285391 to33397225, below the n-bit left allocation.
The six envelopes remain valid.

### Dimension-23 affine rare-spectrum witness

At n=b*2^23 for b=8,9,10, regenerate the rank-six joint
chart of syndrome 56. Check the incumbent's actual
height-(b+11) colex quote and selected plan. Put a
common low spectrum in every older high group, with
value 2 except for 1024 zeros on an affine subspace
and value v=2*(1+1024+2048) mod (2^b+1) at frequency 0.
The zeros vary in the public coordinate set subject to
one parity equation. Fixed ones intersect every row
contributing to omissions. A row supported in the low
coordinates pins the opposite parity to the full mask
query, so every zero is retained and none is read.

Writing S=2^(b+11), the zero digit is zero by the sum of the
low spectrum. Each other inverse digit is S^(-1)*(v-2+j)
modulo 2^b+1, with j in {0,-2048,2048} by character
orthogonality on the affine subspace. Check all three
residues are legal. Tensor with the all-one high spectrum,
so all old stripe words are zero. Since |E|<S a common
left shift avoids the stripe and makes all its probes
distinct. Full low row rank visits every high group.
Each actual retained length admits at least 1024 rare
entries. Label zero is first eligible, with its exact
count and subset debit, and each requested field takes b
probes. This jointly attains a predecessor probe floor.

Try the same grouped absent-label encoder with public
coordinate order, charging exact full wire and keeping
right state at most n. Fall back on any pricing failure.
At n=67108864 the witnessed old floor is 2921170 and
wire 2751366, versus new caps 2823896 and 2751238, with
right state 66259692. The finite change preserves the
six uniform resource envelopes.

### Further affine witnesses and exact grouped header visits

Also try widths 11 and 12 at q23 and widths 8 through 10
at q24, with the ordinary rank-six q24 chart. Require its
actual colex state and height as above. Price full guards
before keeping any replacement.

For selected grouped q21..24, write the low column span as
A and let its annihilator have size D. Transform the public
vector of per-bin header widths with the integer Walsh
transform. Signed values fit 32 bits. If a query's low span is A, a high mask m visits
a coset cut out by the high annihilator words w&m. Full
rank requires those words distinct. The coset header sum is
D^(-1) times the sum of Walsh coefficients at w&m, signed
by the corresponding syndrome parities. Enumerate high
masks and take the maximum. A smaller low span reaches at
most half as many bins at width at most b+1. Hence the
larger of these two bounds sharpens the earlier sorted
width cap, without changing the encoding or communication.
All lengths and extra arithmetic here are bounded.
