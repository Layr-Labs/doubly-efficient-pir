# A guarded atlas for ranked Walsh retrieval

The protocol is deterministic apart from one uniform client mask. It is
defined for every \(n\ge2\), with one query and reply per server. Its
public selector compares a uniform binary partition with a small menu
of explicit generators. All encoder and decoder decisions use the same
public length and can be recomputed without probing encoded data.

## Cube protocol

A cube has \(2^q=M\) words of \(b\) bits over the odd ring
\(\mathbb Z/(2^b+1)\). The left server holds the genuine raw input.
A virtual word or bit outside its genuine interval has value zero.
The right server computes the ordinary unnormalized Walsh transform
of all virtual words. For \(s\in\mathbb F_2^q\) its residue is
\[
 \widehat f(s)=\sum_{i\in\mathbb F_2^q}(-1)^{i\cdot s}f(i).
\]
The residue is canonical in \([0,2^b]\).

Let \(c:\mathbb F_2^d\to\mathbb F_2^q\) be the public injective
binary generator. Put
\[
 E=\bigcup_{a\ne0}\{z:z\odot c(a)=0\},\qquad
 W(c)=\sum_{a\ne0}2^{q-\mathrm{wt}(c(a))}.
\]
Thus \(E\) has at most \(W(c)\) distinct offsets. For the left mask
\(x\), send every \(f(x+z)\) for \(z\in E\), in increasing \(z\)
order. The server reads only genuine bits and supplies zeros for
padding. A word contributes at most \(b\) probes and \(b\) reply
bits. The right mask \(y\) determines the subspace
\(V_y=\{y\odot c(a):a\in\mathbb F_2^d\}\).
If it has dimension below \(d\), send no residue. Otherwise
choose the public syndrome \(\zeta\) by the coset rule below
and form every \(\widehat f(s)\) in its coset
\[
 S_y=\{s:s\cdot(y\odot c(a))=\zeta\cdot a
              \text{ for all }a\in\mathbb F_2^d\}.
\]
Keep increasing frequency order. The right list has
\(K=2^{q-d}\) fields.
The ordinary price uses \(b+1\) bits per field. The final
wire format compresses that same ordered list as specified below.

For a request in the cube at word \(i\), use \(y=x+i\) in its
projection. If the rank is deficient, \(y\in E\), so the raw
reply includes \(f(x+y)=f(i)\). At full rank, pair terms of a
nontrivial character with their translates by one position with
opposite sign. Write \(S_y=s_0+V_y^\perp\). The orthogonal
sum vanishes unless the input offset lies in \(V_y\). For
offset \(y\odot c(a)\), the affine translate contributes the
character sign \((-1)^{s_0\cdot(y\odot c(a))}
=(-1)^{\zeta\cdot a}\). Thus
\[
 K^{-1}\sum_{s\in S_y}(-1)^{i\cdot s}\widehat f(s)
  =\sum_{a\in\mathbb F_2^d} (-1)^{\zeta\cdot a}
                 f(i+y\odot c(a)).
\]
The power of two \(K\) is a unit. For each \(a\ne0\), the term
on the right is present in the raw reply at relative offset
\(y\odot(1+c(a))\), since this offset has zero product with
\(c(a)\). Subtract those signed terms and take the requested bit of
the recovered canonical word. The case \(d=0\) uses an empty
raw reply and the entire right spectrum.

## Fixed-address ranked fields

Group consecutive right frequencies in bins of size \(2^h\),
where \(0\le h\le\min(b,q)\). In each bin store slot zero
at width \(b+1\). In the other \(2^h-1\) slots one of the
\(2^h\) possible values \(0,\ldots,2^h-1\) is absent. Store
the least such value as an \(h\)-bit label \(\lambda\). Store
an ordinary residue \(u\) at width \(b\) as
\(u-\mathbf1_{u>\lambda}\), with inverse
\(z+\mathbf1_{z\ge\lambda}\). The omitted value itself does
not occur in the ordinary slots. Both the field and label
positions are fixed by the group and slot numbers. When \(h=0\)
the bin consists of its one canonical slot with no label.

The right array has exactly \(bM+(h+1)2^{q-h}\) bits. A
touched bin pays at most \(h\) label probes and at most one
extra canonical slot bit in addition to \(b\) per selected
frequency. The label can be reused throughout that bin. In a
full-rank query, restrict the \(d\) homogeneous equations for
\(V_y^\perp\) to the low \(h\) free variables within a bin.
Their rank is at most \(A=\mathrm{rank}(c_0,\ldots,c_{h-1})\)
because the mask only zeroes columns. Each nonempty solution
fiber over the fixed high variables therefore contains at least
\(2^{h-A}\) fields. The number of touched bins is at most
\[
 J=\min(K,\,2^{q-h},\,K/2^{h-A}).
\]
This quotient is integral since \(d-A\le q-h\). The generic
selector can omit the last term and use \(J=\min(K,2^{q-h})\).
The certified probe charge is at most
\(b(W+K)+(h+1)J\) for any public \(W\ge W(c)\). The reply
charge is at most \(bW+(b+1)K\). The missing labels are
database-dependent fields, and neither public pricing nor
mask generation reads them.

## Public layout and prices

For the fallback split the first \(12\lfloor n/12\rfloor\)
bits into twelve-bit words. Use the decreasing powers of two
in the word count to partition them, and send the genuine
remaining zero to eleven bits directly from the left. Use
\(h=\min(12,q)\) in each cube and choose the largest
nonnegative \(d_0\) with \(4^{d_0}3^q\le4^q\).
Write \(\theta=(\log_2 3)/2\) and \(\xi=1-\theta\),
so \(d_0=\lfloor \xi q\rfloor\).

Choose the generator columns successively to minimize the
conditional mean of \(W(c)\) with independent uniform remaining
columns. On each nonzero \(a\), an unfilled bit contributes a
factor \(3/2\). Hence
\[
 W(c)\le\left\lfloor(2^{d_0}-1)3^q/2^q\right\rfloor.
\]
The bound is strictly smaller than \(2^q\) if \(q>0\):
it is at most \(2^{\theta q}<2^q\). A zero word from a
nonzero parameter would itself contribute \(2^q\), so the
generator is injective. At \(q=0\) take \(d_0=0\) and the
unique map. Use this displayed integer upper bound as \(W\)
in the fallback price. Price the genuine tail, the per-cube
probes and replies, and both uploads.

For an atlas candidate take \(q,d,c\) from atlas-columns.txt,
and a width \(b\in\{12,\ldots,23\}\) with
\((b-1)2^q<n<(b+2)2^q\). The head has capacity \(b2^q\)
and contains the first \(\min(n,b2^q)\) bits. If there is a
genuine suffix, use the preceding fallback on it. The head
uses \(h=11\). Check the recorded column count and ranges,
rank \(d\), and \(d-A\le q-11\). Compute its exact \(W(c)\)
from the columns by the displayed sum, and require
\(W(c)\le8\cdot 3^{\lfloor q/2\rfloor}\). The file's
recorded count is only a replay witness, and it need not be
trusted by the protocol. Apply the full cube inequalities
above with \(W=W(c)\) and \(A\) from its actual low columns.
A padded head stores no extra left bits. Its full right
array costs exactly the same as if every word were genuine.

For either partition let \(q_*\) be its largest cube dimension
or zero if there are no cubes. Charge \(2q_*\) upload bits
once. Charge the right state of every cube, including all
padding and labels. Accept an atlas offer only when its
right length is at most \(n+\lceil n/1000\rceil+100\) and
its total communication bound does not exceed the fallback
bound. Take the smallest lexicographic triple of probe,
communication and right length among the fallback and
eligible offers. Keep the incumbent if a triple ties.
This is a deterministic length-only computation.

The fallback right state has at most \(n\) payload bits.
For \(q\ge12\) the label and canonical-slot overhead is
\(13/4096\) bits per word, and there are at most \(n/12\)
words. For \(q<12\), there is at most one bin for each
dimension and the total overhead is bounded by
\(\sum_{q=0}^{11}(q+1)=78\) bits. Since
\(13/(12\cdot4096)<1/1000\), the fallback also satisfies
the stated right-state cap. The left state is exactly \(n\)
bits, so their sum is at most
\(2n+\lceil n/1000\rceil+100\). Both per-server states and
their sum are linear for all layouts regardless of the atlas values.

## Right reply packets

First evaluate the guarded selector above with the ordinary
fixed-width replies. Keep its chosen geometry as incumbent.
For each right cube, collect its selected residues in the
same order and use successive packets of 1,024 fields, with
one shorter final packet if needed. In a packet of \(k>0\) fields, let \(e=\lceil\log_2 k\rceil\).
Write a flag indicating whether the distinguished residue
\(B=2^b\) occurs. If it occurs \(j>0\) times, write the
Elias gamma count of \(j\), then its \(j\) packet ordinals
in increasing order at width \(e\). Write all other
residues at width \(b\), and pad to \(bk+1\) bits.
The gamma count uses at most \(2j-1\) bits. As
\(e\le10\) and \(b\ge12\), its bits and the ordinals
fit inside the \(bj\) removed payload bits. The case
\(k=1\) uses ordinal width zero; its only possible
sentinel location is slot zero.

The receiver knows the block's selected count \(K\) from
the public cube and its own \(y\). At full rank the fixed
packet widths sum to \(bK+\lceil K/1024\rceil\), whereas
the previous answer used \((b+1)K\) bits. At deficient
rank there is no packet. Recover ordinary positions in
order from the flags, listed ordinals and payload. The
decoded vector is exactly the same ordered residues.
Packing reads the same encoded fields as the ordinary
answer. It uses bounded-size transient packets and
O(K poly(ell)) charged bit work for staging, counters,
addresses, encoding and decoding. No new state persists.

Reprice the incumbent geometry with this message format,
and use its new communication bound as a ceiling. Among
the old fallback and all guarded atlas offers with packet
prices within that ceiling, choose the lexicographically
smallest probe, communication and right-state tuple,
again retaining the current plan on a tie. The repriced
incumbent is itself eligible. Consequently both certified
total probes and total communication are bounded by their
previous values, and the same state gates apply.

## A fixed low parity kernel in the default cubes

After the packet-priced selector fixes the geometry, each
default twelve-bit cube, including any such cube in a genuine
suffix, can use the following generator variant. Keep its
dimension \(q\), width \(b=h=12\) and stored coordinates.
For a rank \(d\ge8\), fix the first twelve generator columns
to the eight rows of a basis of the code
\[
 C=\{u\in\mathbb F_2^{12}:H u=0\},
\]
embedded in the first eight rows of a \(d\)-row generator.
Here the columns of \(H\) are the binary vectors for the
integers \(4,5,\ldots,15\), in that order. These span all
four check coordinates. Choose the least-index elimination
basis, whose twelve-coordinate words as integers are
15, 51, 85, 150, 273, 530, 1044 and 2071. The fixed
low columns have rank eight. Complete the remaining columns
by the same conditional-mean minimization, keeping the
assigned prefix and breaking ties by the least column.

Let \(Z=\sum_{u\in C}2^{12-\mathrm{wt}(u)}\).
Over a uniform \(u\in C\), expanding
\(2^{1-u_j}=(3/2)(1+(-1)^{u_j}/3)\) retains just the
characters in the row space of \(H\). On all fifteen nonzero
four-bit columns, any nonzero check word has weight eight.
Deleting the three columns \(1,2,3=1+2\) removes either
zero or two positions from that weight. The smaller weight
six has multiplicity twelve; the larger weight eight has
multiplicity three. Hence
\[
 Z=\frac{3^{12}}{16}\left(1+\frac{12}{3^6}
                        +\frac3{3^8}\right)=33777.
\]
Each prefix word occurs for \(2^{d-8}\) full selectors.
Subtract the all-zero selector's prefix weight \(2^{12}\)
before extending the expectation on the free columns.
The completed moment is therefore at most the public integer
\[
 W'_d=\left\lfloor
    (2^{d-8}Z-2^{12})\,3^{q-12}/2^{q-12}\right\rfloor.
\]

Use the variant only at \(q\ge12\). Try \(d\) from
\(\max(8,d_0-1)\) through \(\min(d_0+2,q-4)\);
an empty interval makes no offers. Require \(W'_d<2^q\)
for injectivity. The low masked rank is at most eight,
so each touched group supplies at least sixteen selected
frequencies. Price \(K'=2^{q-d}\) and
\(J'=\min(2^{q-12},K'/16)\). Charge the existing packet
wire size at \(K'\). A default cube replaces its original
generator only for a strictly lower probe bound within
its original packet communication bound. The stored
format and all masks stay the same, so the local and
joint state caps, correctness and privacy follow directly.
The generator choice is public. Encoded values and absent labels
retain their usual dependence on the database.
The additional public work is a fixed number of moments
and the same charged generator construction.

This option gives strict improvements at arbitrarily large
pure-cube lengths. To see this, write \(K=2^{q-d_0}\),
\(X=2^{d_0}(3/2)^q\), \(t=X/K=2^{-2\{\xi q\}}\), and
\(z=2224/2187<21/20\). For \(d=d_0+1\), the variant
bound obeys \(W'_d\le2zX\), whereas the old floor is at
least \(X-(3/2)^q-1\). For \(t\le2/5\), the possible
increase in raw words divided by \(K\) is at most
\((2z-1)t+t/2^{d_0}+1/K<1/2\) for sufficiently large
\(q\). The right count halves, so total communication
decreases strictly, including its packet flags. The
price with \(J'\le K/32\) also strictly beats the old
price with \(J=K\) once \(d_0\ge12\).
The rank and injectivity guards hold for large \(q\) because
\(d_0=\xi q+O(1)\) and \(W'_d=O(2^{\theta q})=o(2^q)\).
Prime powers give irrational \(\xi\), and the fractional
parts \(\{\xi q\}\) are dense, also after removing any
finite prefix. Indeed the pigeonhole principle supplies
a nonzero integer step with signed distance to an integer
arbitrarily small. Repeated steps give an arbitrarily fine
net on the unit interval. With the interval \((3/4,1)\),
this yields \(t<2/5\) at infinitely many \(q\). Beyond
the fixed atlas range a pure \(n=12\cdot2^q\) uses just
this one default cube.

## A guarded menu of low parity kernels

Keep the selected geometry, twelve-bit width and all stored
addresses. After pricing the single rank-four check kernel
above, offer the following other twelve-column check matrices.
A row lists its check rank \(t\), the check columns as integers
in low-row-first order, and the exact kernel moment \(Z\).

| \(t\) | Check columns | \(Z\) |
|---:|---|---:|
| 1 | 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 | 265721 |
| 2 | 1, 2, 3, 3, 2, 3, 2, 2, 3, 1, 1, 1 | 132921 |
| 3 | 1, 2, 4, 4, 3, 1, 3, 6, 5, 5, 7, 2 | 66744 |
| 5 | 1, 2, 4, 8, 16, 22, 7, 11, 14, 21, 19, 31 | 17696 |
| 6 | 1, 2, 4, 8, 16, 32, 55, 58, 31, 44, 43, 57 | 9936 |
| 7 | 1, 2, 4, 8, 16, 32, 64, 75, 62, 37, 114, 93 | 6417 |
| 8 | 1, 2, 4, 8, 16, 32, 64, 128, 179, 188, 93, 118 | 4912 |

Their first \(t\) columns are an identity, so each kernel
has dimension \(a=12-t\). Use a deterministic elimination
basis, embedded into the first \(a\) generator rows. The
same character expansion gives
\[
 Z=2^{-t}\sum_{v\in\mathrm{rowspace}(H)}3^{12-\mathrm{wt}(v)}.
\]
Either this formula or direct enumeration of the 4,096
vectors computes the moment using bounded public work.
Complete the remaining \(q-12\) columns by conditional
minimization as before. For
\(\max(a,d_0-1)\le d\le\min(d_0+2,q-t)\), require the
exact bound
\[
 W'=\left\lfloor
 (2^{d-a}Z-2^{12})\,3^{q-12}/2^{q-12}\right\rfloor <2^q .
\]
Only cubes with \(q\ge12\) consider these options.
Price \(2^{q-d}\) right fields, with at least \(2^t\)
fields per touched group because the low masked rank is at
most \(a\). Charge the fixed packed reply sizes and the
full raw words. Compare to the earlier single-kernel
incumbent. Allow the new option within that incumbent's
communication bound and choose the best probe and
communication pair in lexicographic order. The same
fixed physical codec and public masks work at every
chosen rank, so privacy, recovery and both states follow.
The menu counts a fixed number of kernel layouts and
keeps the same rank window. Its bit-work bounds follow
from the prior construction.

There are arbitrarily large strict improvements over the
single-kernel parent. Write \(x=X/K\) in the notation
above, and \(z_j=2^jZ_j/3^{12}\) for check rank \(j\).
At sufficiently large \(q\), \(K/4\) is divisible by
1,024, and the per-field wire cost is \(12+1/1024\).
Set \(\lambda=1+1/(12\cdot1024)\).
For an offset \(s\in\{-1,0,1,2\}\) and check rank \(j\),
the difference from the untuned packet communication,
divided by \(12K\), is
\[
 (2^s z_j-1)x+\lambda(2^{-s}-1)+o(1).
\]
The error tends to zero uniformly in \(1/4<x\le1\),
since the subtracted zero-selector terms divided by \(K\)
are \(O(2^{-d_0})\), and integer rounding costs \(O(1/K)\).

On \(49/100<x<491/1000\), the rank-four check offers
all exceed the untuned communication at large \(q\).
For offsets \(-1\) and \(0\) use \(z_4>1\), \(x\le1\)
and \(x>1/4\). For offset \(1\), the exact inequality
\((2z_4-1)49/100>\lambda/2\) gives a positive gap.
For offset \(2\), use \(4z_4-1>3\lambda\).
The rank-three check at offset \(1\) is admissible
because \((2z_3-1)491/1000<1/2\le\lambda/2\).
Its raw increase is strictly below \(K/2\) for large
\(q\), the right field count halves, and touched groups
fall from the old allowed \(K\) to at most \(K/16\).
This strictly lowers the probe charge. The rank and
injectivity guards hold eventually as before.
Choose a nonempty closed subinterval strictly inside this
open phase interval that avoids the zeroes of the
displayed affine price differences for all new pairs
\((j,s)\). There are only finitely many such zeroes.
If \(s\ne0\), its constant term is nonzero, and if
\(s=0\) its slope is \(z_j-1>0\) because the nonzero
dual words contribute positive weight. Each price
difference is bounded away from zero on the closed
subinterval, so the uniform error preserves its sign
for large \(q\). Every admissible new offer there
strictly improves the communication price, and at
least the rank-three offer also improves the probe
price. Thus the actual lexicographic choice strictly
improves both. The earlier density argument for
\(x=2^{-2\{\xi q\}}\) supplies infinitely many \(q\)
in the interior of this subinterval. At those pure-cube
lengths beyond the atlas the layout has one default cube.


## Choosing the coset by the masked low rank

Make the previous selection of the geometry and the low parity
kernel, then choose the syndrome independently in each full-rank
right cube. Let \(a_y\) be the rank of the first \(h\) masked
columns and \(B_y\) the span of the remaining masked columns.
Both quantities come from the right mask and public generator.
The syndrome map restricted to high variables has image \(B_y\).
Each syndrome in that image selects exactly
\(2^{q-h-\dim B_y}\) canonical slots, and a syndrome outside
the image selects none. The full map is surjective, so every
syndrome selects exactly \(K\) total residues. Each touched
bin contains exactly \(2^{h-a_y}\) selected residues, regardless
of the syndrome.

If \(a_y<h\), every touched bin contains an ordinary slot and
needs its \(h\)-bit label. Minimize the number of selected
canonical slots. If \(B_y\) is proper, choose the first coordinate
vector outside it in increasing row order. Such a vector exists.
If \(B_y\) is the full syndrome space, choose zero. In the
latter case the selected canonical count is \(K/2^h\).
At \(a_y=h\), each touched bin has only one selected slot.
A canonical slot needs one extra bit and skips the label, while
an ordinary slot needs \(h\) extra label bits. Choose syndrome
zero to maximize the canonical count. This works also for
\(h=1\), when both alternatives cost one extra bit.
For \(h=0\) read every selected canonical field in its full
width. In each case the chosen coset uses the fewest probes
for the stated fixed label access rule.

For a public upper bound \(A\) on \(a_y\), the nonsingleton
case with \(a_y<h\) has at most
\(J_0=\min(2^{q-h},\,\lfloor K/2^{h-\min(A,h-1)}\rfloor)\)
touched bins and at most \(\lfloor K/2^h\rfloor\)
canonical slots. If \(J_0=0\) this case is impossible. Charge
\(hJ_0+\lfloor K/2^h\rfloor\) when the case can occur.
For \(A=h\) also allow the singleton case. Its canonical count
at syndrome zero is at least \(\max(1,\lfloor K/2^h\rfloor)\),
so its extra charge is at most
\[
 hK-(h-1)\max(1,\lfloor K/2^h\rfloor).
\]
Take the maximum of the applicable cases, or \(K\) extra bits
when \(h=0\). The previous \((h+1)J\) bound remains valid
for these cases and is always at least the new bound. In
constant-width default cubes with \(q\) sufficiently large,
this is strictly smaller. If \(A=h\), use \(J=K\) in the
prior bound. For chosen prefix kernels \(1\le A<h\),
the former calibrated \(J\) exceeds \(\lfloor K/2^h\rfloor\)
at large \(q\). On a single default cube past the atlas
this gives a strict certified probe improvement at every
sufficiently large length \(12\cdot2^q\).

Elimination computes these ranks and the deterministic outside
vector. The right server enumerates the affine coset by one
particular solution and a kernel basis. The client knows the
same mask and repeats the rank and syndrome calculation.
Use the signed identity in the cube proof to recover the
requested word with the same raw correction offsets.
The packet count and framing are unchanged because the affine
coset size is \(K\). The syndrome rule changes neither stored
fields nor the geometry, and its additional charged bit work
is polynomial in the public bit length per cube plus the
existing enumeration. The same state and privacy bounds follow.

## Mask and state interactions

Draw a uniform \(q_*\)-bit mask \(x\). For a requested word
at local index \(i\), let \(y=x+i\), extending \(i\) by zero
in higher bits. For a genuine direct tail bit let \(y=x\).
The servers take low-bit projections of their own masks
for each cube. The target cube receives the difference
needed in its reconstruction, and all other replies can
be ignored by the client. The left server sends the genuine
tail on every query. Concatenate replies in the public cube order, with the direct tail
last on the left. The left field counts and tail length are
public. The client knows \(y\), and it recomputes the right rank
for every cube. A right block has zero bits for deficient rank
or exactly \(bK+\lceil K/1024\rceil\) bits at full rank, so
the concatenated reply needs no extra framing bits. The answers and their lengths follow
from the receiving role's own mask and its state. For each
fixed input and target \(y\) is a permutation of the uniform
\(x\), so each full one-server view, including every address
and response, has the same distribution for every target.
The servers retain only their encoded states.

## Joint resource proof

At the fallback rank \(W\le 2^{\theta q}\) and
\(K\le2\cdot2^{\theta q}\). The widths and group height
are constant. The total of \(2^{\theta q}\) over the
distinct cube dimensions is at most a constant times
\(n^\theta\), by a geometric series. The direct tail and
two uploads add \(O(1+\log n)\). Therefore the fallback
has \(T,C=O(n^\theta)\). The public selector compares
certified upper bounds and never exceeds the same two
fallback prices. Its rank and count guards are arithmetic
conditions on a bounded public menu, not obligations to
establish any tabulated finite performance result.

An address or global counter has \(O(\ell)\) bits for
\(\ell=\lceil\log_2(n+1)\rceil\); local residue arithmetic
has bounded width. For the greedy column search, if \(u_a\)
is a nonzero selector's current conditional weight after
the fixed prefix, its two next weights are proportional to
\(2u_a\) and \(u_a\). The score as a function of the candidate
column is a constant plus a Walsh transform of the \(u_a\)'s.
Compute one exact transform per column with \(O(q+d)\)-bit
integers, and choose the least minimizing column. Computing
and storing its \(O(2^{d_0})\) temporary weights uses
\(2^{d_0}\operatorname{poly}(\ell)\) bit work. Across default
cubes this is \(O(n^\xi\operatorname{poly}(\ell))\).
The atlas guard and exact weight computation use bounded
work, with nine fixed generators in the original catalog and
\(2^{33}\) selectors per row, before the geometry is
encoded. No persistent state is used in planning.

Generate the raw offsets by enumerating each nonzero
selector's complement subcube in Gray order, sorting and
deduplicating the temporary list, and addressing the genuine
words. This costs \(O(W\operatorname{poly}(\ell))\)
per cube. Elimination computes a kernel basis, and a basis
with projections on the high coordinates enumerates
the selected frequencies in ascending group order; sorting
a temporary list of the \(K\) frequencies gives the same
order within \(O(K\operatorname{poly}(\ell))\) bit work.
The client regenerates both lists, takes the signed sum
and finds correction terms by searches in the sorted raw
list. There are at most \(2^d-1\) such terms. In default
cubes \(d=d_0+O(1)\), and the conditional-moment bound
and rank window give \(W,K=O(2^{\theta q})\). The
selected atlas guards bound \(W\), and their dimensions
and ranks are fixed. Thus \(U,L\)
are \(O(n^\theta\operatorname{poly}(\ell))\), including
addresses, arithmetic, temporary bits read, and copies.
No temporary table is stored at the client across queries.

Preprocessing streams raw words into bounded-width
transform arrays, including virtual zeros, computes their
Walsh transforms by transform.md, and writes the ranked
layout. The number of virtual bits is \(O(n)\), with a
bounded-width per-cube radix. The rank-label recoding has
bounded group size, scans all residues once, and packs the
stream into \(\Theta(\ell)\)-bit pages. Local counters and
local addresses use \(O(\log\ell)\) bits, so streaming and
encoding take \(O(n\log\ell)\) bit work. The transform
takes \(O(n\ell/\log\ell)\), which also covers computing
the public choice and the greedy generators. Raw union
lists can be regenerated during the query and are never
part of either state. Hence deterministic setup satisfies
\(P=O(n\ell/\log\ell)\).

The upper envelopes and exact indices are in bounds-proof.md.
The quantitative evidence in validation.md illustrates
certified prices for eligible atlas layouts. Its case
studies are separate from the six analytic resource
guarantees above.

## Relation to earlier constructions

The protocol uses odd-ring Walsh retrieval, combining a translated
raw correction with a spectral coset. The served rank-twenty atlas
uses syndrome selection to minimize canonical slot reads. This
revision distinguishes a bin with multiple selected fields from a
singleton bin. In the latter case a selected canonical slot saves
the label. The method retains the current guarded prefix and packet
layout and chooses the appropriate extreme of the canonical count.
Henzinger and Ragavan's reported construction uses Fourier-sparse
cone-delta functions and modular forms.

## Guarded extension of the final coset selector

The final public choice first prices the full preceding coset
construction, including its packet layout, selected default
kernels and masked-rank coset rule. Keep this incumbent as an
offer. A second table presents the exact generator rows of
dimensions 152 through 164, including the served wider
replacement at dimension 157 and rank-34 rows at dimensions
162 through 164. For each candidate integer width b=12,...,23,
apply the original volume, full generator rank, low rank,
moment, and actual persistent right-size guards. The wider
catalog has thirteen rows, so work in the two bounded catalogs
covers at most twenty-two fixed rows with at most 2^34 selectors
per row. No precomputed query-dependent data is part of either
persistent state.

On each eligible head offer apply the same ranked b-bit bins,
fixed-length canonical packets and exact masked-rank coset rule
as in the incumbent. Any genuine suffix is partitioned into the
same default dyadic widths and retuned by the same default kernel
menu and coset rule. Include the direct trailing bits and charge
the uploads at twice the largest selected cube dimension. In
this price, an extended head changes only the exact geometry and
its publicly ordered generator columns. The proof of the masked
coset rule applies to every full rank generator, with the exact
low-coordinate rank as the public bound. All moment certificates
and guard comparisons use the actual rows shipped in this
submission.

Discard an extended offer when its total communication upper
bound exceeds the incumbent's final total communication bound.
Among the remaining offers and the incumbent, minimize the
lexicographic tuple consisting of probes, communication, and
actual right length. This bounds probes and communication by
the direct predecessor on every length. Each surviving offer
independently fits the established persistent right cap. The
physical right state may be longer than the incumbent's actual
state and its full size remains charged. The same all-length
correctness, perfect privacy and online work follow using the
publicly selected legal plan. Setup writes only that plan. The
extension does not affect the default construction at sufficiently
large lengths and preserves the six claimed growth bounds.

## Two further independently counted atlas dimensions

One additional candidate table contains a rank-34 generator for
dimension 165 and a rank-35 generator for dimension 169. It uses
the same volume interval and widths 12 through 23. As for each
previous atlas row, compute the exact moment by enumerating the
nonzero generator selectors, and compute full and low-column
ranks from the shipped tuple. The moment, physical right-state
and complete communication guards remain in force. The two
fixed new rows require at most 2^35 selectors per row. The
previous two tables are unchanged. No cardinality claim for a
rank-35 raw union is inferred from any lower-rank tuple.

Price the final previous plan first, under all its masked-rank
cosets. Apply its codecs to an eligible new head, price its true
suffix with the same default kernels, and use the established
shared upload and direct tail prices. Include the incumbent and
reject a new option when its whole communication price exceeds
the incumbent's. Minimize lexicographically by probes,
communication and the charged right length over the remaining
full plans. Each plan is stateless after its own selected
physical layout has been built at setup. The guarded probe
and communication inequalities are relative to the preceding
complete plan. State is charged at its actual size and satisfies
the same cap for any winner.

These new tuples preserve the exact affine recovery and
complete-view privacy arguments because every retained head
passes the same dimension, full-rank, physical and message
conditions. The previous default covers every length, and the
new offers are confined to bounded ranges. Computing two more
exact fixed moments and conditionally choosing their
geometries preserves all six uniform asymptotic envelopes.

## Guarded extension at dimension 166

Keep the previously selected full atlas and its complete
prices as an offer. The additional table has one generator
of dimension 166 and rank 34, with rank six on its first
eleven columns. The exact raw moment is computed from
the 2^34-1 nonzero selectors of that published tuple.
The same optional geometry at each width 12 through 23
is available only within the prior volume, rank, moment and
physical right-state guards. Its complete price uses the
same mask-dependent coset, canonical packets and retuned
default suffix. Both uploads and direct words are included.

For this new row, discard each complete offer exceeding
the previous selected plan's communication price.
Take the lexicographic minimum of the remaining whole
(T,C,right length) tuples and the incumbent. This never
increases the previous certified probes or communication,
and every retained candidate fits the same right-state
cap. The physical right size can differ and is always
charged at the full selected length. Exact reconstruction,
privacy, addressed work and grouped setup follow from
the same general ranked-coset construction. One additional
bounded row affects only a finite set of dimensions and
preserves the earlier uniform resource envelopes.

## Six further outer atlas rows

Add exact optional rows at dimensions 167, 168, 170, 171,
172 and 173. Their ranks are 34, 34, 35, 35, 35 and 36,
respectively. For each row the first eleven columns have
rank six. The exact guard evaluates the raw moment on the
particular shipped tuple by enumerating its nonzero selector
weights. Generator validation checks the full and low ranks
and the previous moment threshold before any row is used.
For fixed widths 12 through 23 apply the same approximate
volume interval and actual persistent right-size cap.

Keep the preceding complete selected plan at every length
and compare the six rows as further optional head offers.
The complete price of each new offer uses the masked-rank
coset and fixed canonical replies for the new head and the
previous selected default kernel and coset prices on the
genuine suffix. Its direct tail and both uploads are also
included. Reject an offer exceeding the preceding complete
communication bound. The lexicographic minimum of complete
probes, communication and right length retains the previous
probe and communication bounds and the same absolute
right-state cap. The selected physical state is fully
charged even at lengths where it is larger than the
incumbent's actual state.

A finite number of additional moment computations using
at most 2^36 selectors each leaves the uniform charged
work bounds unchanged. The added rows have fixed finite
dimensions. The baseline still covers all database lengths.
The selected geometry, state, rank and coset follow from
the public length and the corresponding role's uniform
query mask. Exact signed reconstruction and perfect
complete-view privacy hold by the same general proof.
The numeric replays illustrate finite resource improvements
and do not modify the asserted asymptotic index.

## Three additional rank-36 head lengths

The same guarded catalog also offers three rank-36 rows
at dimensions 174 through 176. Their first eleven columns
again have rank six. Each row is the prefix of the shipped
column sequence at its listed length. The exact nonzero
selector histogram provides its own moment; the shorter
row's moment is not used in place of the longer one.
The algorithm can compute these finite exact weights
directly from the columns in advance of choosing the
public geometry.

Use the earlier volume and rank guards, widths 12 through
23, and exact persistent cap. The full price of a new
offer includes the previous masked-rank canonical-slot
rule and packet framing on both the head and any default
tail cubes, as well as all direct replies and the shared
upload widths. The prior complete plan is always offered.
Reject an alternative above its complete communication
bound, and choose the smallest tuple of probes,
communication and actual right length. This gives the same
uniform guarded probe and communication guarantees and
explicitly charges the complete selected physical state.
All layouts use the prior affine reconstruction and
uniform masks. The number and size of added candidates
are fixed, with at most 2^36 selectors per new row, so
preprocessing and both addressed work guarantees retain
their proofs. The new comparisons are finite quantitative
improvements under the same growth index.

## Exact moment evidence for the displayed guarded prices

For each shipped row the raw moment used in the finite
calculations is verified from the actual generator columns.
Transpose those columns into the specified binary generator
rows. For successive nonnegative integers i, their reflected
Gray selectors i XOR floor(i/2) visit every rank-bit selector
once. For i>0 the move from i-1 to i changes precisely the
least significant nonzero bit of i. The verifier takes a
packed XOR of that row and records the resulting codeword's
weight. Independently initialized contiguous slices visit
disjoint Gray selectors and their pooled histogram has
exactly 2^d-1 entries counted with multiplicity. The zero
selector is skipped. This is an exact enumeration with
three machine lanes for these fixed-size words. Histograms
have q+1 exact integer bins. The Python verification
recomposes the moment as the sum of count_w 2^(q-w),
checks it against the matching actual shipped column tuple
and compares every recomputed histogram bin to the included
record. Repeated identical tuples across the shipped catalogs
are verified once. Distinct tuples at the same dimension
are verified separately.

The checked finite price driver first runs that exact native
enumerator on inputs constructed from the submission data,
before proceeding to the rank, probe and communication
comparison. Its extra moment calculation is a bounded
finite public operation and does not change the uniform
analytic proof. The analytic claims use the rank and moment
guards, and the checked atlas price examples report the
result of applying those guards to the enumerated rows.

## Exact optional rows through dimension 179

The final outer catalog adds dimensions 177 and 178 at
rank 36 and dimension 179 at rank 37. Each has low
rank six on the first eleven columns. Their actual
tuples and exact moments have their own independent
full histograms. The same mandatory native verification
is applied to all previously shipped and new rows
before the standalone finite price comparison.

Keep the prior complete guarded choice. For each
eligible fixed-width new head apply the exact
moment and physical state tests, the existing
masked-coset price, and the same complete retuned
suffix and upload charges. Include the actual right
length in the price. Reject a new option if it
exceeds the preceding complete communication bound.
The lexicographic winner among admissible offers
keeps both probe and communication guarantees and
the same absolute right cap. The new rows are
fixed finite choices, so enumerating their exact
public moments and only encoding the winner keep
the uniform asymptotic claims. Both role masks,
signed recovery, and deterministic addresses are
governed by the same general exact and private
protocol. The displayed examples are verified
finite computations of its guarded prices.

## Four longer rank-37 atlas prefixes

Offer the four finite generator rows at dimensions 180
through 183, each with rank 37. Their tuples extend the
earlier dimension-179 row by one to four public columns.
The columns, row order and exact moment certificates are
part of the public evidence. For each tuple check its
column ranges, full generator rank, low-coordinate rank
and standard moment cap. A variant that fails a public
test is discarded. The certificate driver binds the
weighted histogram moment to the exact packed columns
before its separate price replay.

For a qualifying tuple form each whole candidate using the
same variable recorded width, guard, genuine remainder
partition, projected-bin reads and pricing formulas that
already apply to the guarded atlas. Compare complete probe
and wire prices, including masks and all head and suffix
replies. The explicit right-size guard uses the actual
bin geometry and actual suffix. Include the already
selected complete protocol, and take a new offer only
within its wire price and the same absolute space cap.
The probe minimum can never exceed the previous choice.
This proves a uniform upper bound independently of any
individual row's measured success.

The same affine identity and private mask projections
apply to every eligible proposal. The added tuples and
widths are a fixed finite menu. Their public cost fits
the previous uniform work envelopes. Each full field,
label, and direct suffix bit is charged as before. Finite
counts and the precise strict comparisons belong to the
separate deterministic evidence workload.

## Rank-38 atlas rows from an exact complemented histogram

Take the certified rank-37 row of dimension 183 and extend
its generator with a new parameter coordinate. Each old
column receives a one in this new coordinate. Any appended
column is zero in all old coordinates and one in the new
coordinate. Thus the old-parameter branch retains every old
code word and appends zeros. The new-parameter branch
complements every old coordinate and appends ones. Each
chosen dimension from 183 through 187 is independently
checked for full rank, including the case with no appended
coordinates.

Let H[w] count the nonzero code words of old weight w, so
H[0] is zero. The new nonzero histogram adds H[w] at
weight w and H[w] at weight q − w for every w, and one
extra count at weight q from the complemented old zero
word. This exactly accounts for both parameter branches.
In particular the new raw weighted moment is the old
moment multiplied by 2 to the power q − 183, plus one
and the sum of H[w] times 2 to the power w.

The replay first checks the entire previous exact native
table against its actual packed columns, including the
dimension-183 tuple. It then checks each candidate's packed
columns against the displayed transformation, derives
its entire histogram and checks the weighted integer used
in the price. Direct enumeration at small parameters
checks the same histogram relation. It does not need a
separate rank-38 exhaustive loop: the two disjoint parameter
branches prove the larger exact histogram identity from
the already bound base row.

Each additional row must pass the full-rank and public
moment guards and use the actual low-column rank in the
projected-bin read bound. The selector includes the prior
complete plan, evaluates actual head and suffix prices
with both uploads, and gives a replacement only if it fits
the same absolute state ceiling and prior communication.
Probe minimization cannot exceed the incumbent price.
The compact finite columns and arithmetic preserve all
uniform envelopes and the same perfectly private mask
projection argument. The measured strict examples below
are separate evidence for the optional menu.
