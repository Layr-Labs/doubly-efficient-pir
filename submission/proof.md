# Ranked Walsh retrieval with projected Mersenne labels

For every \(n\ge2\) the protocol is stateless, single-round,
perfectly correct and perfectly one-server private. Set
\(\theta=(\log_2 3)/2\), \(\xi=1-\theta\), and
\(\ell=\lceil\log_2(n+1)\rceil\).
The maximum persistent state is \(n+\lfloor5n/409\rfloor\) bits
per server and their total is at most \(2n+\lfloor5n/409\rfloor\).
Total server probes are at most \((77/20)n^\theta\).
Total reply bits are at most \((377/100)n^\theta\).
For \(n<576\) the root masks are empty. Otherwise set
\(p=\lfloor\log_2(n/6)\rfloor\) and \(v=\lfloor n/2^p\rfloor\).
The two uploads total at most \(2q_*\) bits, with \(q_*=p-1\)
if \(v=6\) or \(p\le9\), and \(q_*=p\) otherwise.
Setup and server and client work meet the stated addressed bounds.

## Stored cubes

Use the public partition in analytic-six-width.md.
An ordinary head uses modulus \(Q=2^w+1\) for width \(w\).
Role zero stores its genuine input bits. A canonical
right state stores the full unnormalized Walsh transform
in fixed \(w+1\)-bit residues. In a ranked head, group frequencies
in consecutive \(2^h\)-slot blocks. Take \(h=w\) in the growing
tier and \(h=\min(w,q)\) in the finite tier. Store slot zero
canonically. Choose the least omitted value among
\(0,\ldots,2^h-1\) in the other \(2^h-1\) slots, and store it as
an \(h\)-bit label. Store each remaining slot by its \(w\)-bit rank
in the ordered alphabet after removing this label. The decoded
residue of rank \(a\) is \(a+\mathbf1_{a\ge\lambda}\), where
\(\lambda\) is the label. This uses \(h+1\) excess bits
per block.

A Mersenne head uses the modulus \(Q=2^w-1\) in its main
cube. In mode \(m\), let \(a_0=w-1\), \(u=w\), and
partition the virtual inputs into consecutive palette groups of
\(G=2^{a_0}\) digits. In each group choose the least
\(\lambda\in\{1,\ldots,G+1\}\) absent among its \(G\) digits.
The label fits in \(u\) bits. Recoded digit
\(z'=z-\mathbf1_{z>\lambda}\) belongs to \([0,Q-1]\), because
\(z\ne\lambda\) and a top digit is decreased. If the top digit
itself is the absent value then it is never present. Genuine
zero digits and their forced high zeros are preserved, since
\(0\le z'\le z\). The inverse on actual recoded values is
\(z=z'+\mathbf1_{z'\ge\lambda}\).

In mode \(b\) (a real head), take \(a_0=w\) and \(u=2w\).
In every group set aside its first digit \(z_0\).
Pick the least \(\lambda\in\{0,\ldots,2^w-1\}\) missing among
the remaining \(2^w-1\) digits and apply the same remapping to them.
The first main digit is a publicly fixed zero; the single
\(u\)-bit auxiliary word is \(\lambda+2^w z_0\). Recover the
original first digit from the high \(w\) bits of that word and all
other digits using its low \(w\) bits as the missing value.
The \(m\)-mode auxiliary word is just its label.

The Mersenne left state contains the main recoded digits,
omitting all input-geometry zeros and the moved dummy digits,
and the consecutive \(u\)-bit auxiliary words indexed by the
high \(q-a_0\) coordinates. The right stores the main Walsh
transform in canonical \(w\)-bit residues. It also stores the
transform of the auxiliary words over modulus \(2^u+1\) in
canonical \(u+1\)-bit residues. Each group contributes one word.
In a padded main digit the server can restore the original known
zero bit positions after remapping, since decreasing an integer
cannot set a higher bit than its previous bit length. The state
debits are verified on the same chart selection as the probe and
message bounds. For the literal suffix, role zero stores and
returns the corresponding original bits.

## Public generator and raw answer

For every cube of dimension \(q\), let \(c:\mathbb F_2^d
\longrightarrow\mathbb F_2^q\) be its generator parametrization.
Use the prescribed first \(h\) columns of the ordinary ranked
head from a deterministic row basis of the orthogonal kernel of
the stated low check, embedded in \(d\) rows. All unrestricted
cubes start without fixed columns. Define
\[
 E=\bigcup_{a\ne0}\{z:z\odot c(a)=0\}
\]
with coordinatewise product. For growing cubes choose all
remaining columns by conditional minimization of
\(\sum_{a\ne0}2^{q-\mathrm{wt}(c(a))}\).
Each unassigned coordinate of a nonzero word contributes
mean \(3/2\) under a uniform column. Averaging
\(2^{1-x}=(3/2)(1+(-1)^x/3)\) over the low primal code
retains precisely the low dual subsets. Thus the initial
sum is at most \(2^d(3/2)^q Z/3^h\), where
\(Z=\sum_{a\in D}3^{h-\mathrm{wt}(a)}\) for the check row
space \(D\), and ratio one in unrestricted heads.
The finite tier instead uses the conditional expectation of
the distinct cardinality, according to analytic-six-width.md.

For a nonzero \(a\), let \(m_0(a)\) and \(m_1(a)\)
be the conditional mean volumes if the next code bit is
zero or one. The candidate column \(b\)'s score is
\[
 \sum_{a\ne0}
 \left(\frac{m_0(a)+m_1(a)}{2}
 +(-1)^{a\cdot b}\frac{m_0(a)-m_1(a)}{2}\right).
\]
The Walsh transform of the differences computes all scores
in \(2^d\operatorname{poly}(\ell)\) bit operations per column.
Choose the least minimizing \(b\), which maintains the bound
by averaging. The chart guards put the final union below
\(2^q\), so \(c\) is injective.

Find the main cube of the target bit and its virtual digit
index \(i\) and position inside the digit. For a literal target
put \(i=0\). With \(q_{\max}\) the largest main dimension of all
heads, sample a uniformly random \(q_{\max}\)-bit word \(x\).
Send \(x\) to role zero and \(y=x+i\) to role one with bitwise
XOR and zero extension of \(i\). Each main head uses the low
\(q\) bits of the root mask, and its auxiliary head (if present)
uses that projection's high \(q-a_0\) bits. In the target head
those auxiliary words therefore differ by \(i>>a_0\).
Each cube's raw answer consists of the digits of \(x+E\) in
increasing relative offset order, skipping known zero bit
positions and moved dummy slots. The client restores those
zeros according to public geometry. The left also sends the
literal suffix. If there are only literals, both masks are empty.
In growing width-six rows all main offsets are at least one;
at finite levels \(p\le9\) they are also at least one. After
any real group the remaining length is less than \(M\), so the
next leading scale is at most \(M/8\). This proves the upload bound.

## Spectral answer and reconstruction

For each cube use its projected right query \(y\). Let
\(V_y=\{y\odot c(a):a\in\mathbb F_2^d\}\).
If the rank is below \(d\), send an empty spectral answer.
Otherwise each coset of \(V_y^\perp\) contains \(K=2^{q-d}\)
frequencies. The coset of syndrome \(\zeta\) consists of
the \(s\) for which \(s\cdot(y\odot c(a))=\zeta\cdot a\)
for every \(a\). Use zero syndrome on canonical heads.
In ranked heads choose the least syndrome minimizing
the number of selected canonical slots. Over all cosets
that number averages to \(K/2^h\). Each touched low block
has at least \(2^r\) selected terms, because the restricted
low-column rank is at most \(h-r\). Read its label once.
The resulting ranked probe charge is at most
\((w+h/2^r+2^{-h})K\).
At finite levels send ranks, canonical fields and touched labels
in public block order. In this order the public query determines
where each field starts. For growing ordinary cubes send
canonical values packed as specified in packed-replies.md.
For Mersenne cubes send literal canonical values of their
stipulated widths.

In the target cube of index \(i\), a rank-deficient query
has \(y\in E\), and the raw answer at relative index \(y\)
returns the digit at \(x+y=i\). Otherwise from the selected spectral
set \(S\) the client computes, in its odd residue ring,
\[
 K^{-1}\sum_{s\in S}(-1)^{i\cdot s}\widehat f(s)
 =\sum_{a\in\mathbb F_2^d}(-1)^{\zeta\cdot a}
     f(i+y\odot c(a)).
\]
This is character orthogonality, and \(K\) is a unit since it
is a power of two. For \(a\ne0\), the corresponding raw relative
offset is \(y\odot(1+c(a))\), which belongs to \(E\).
Subtract these terms to recover \(f(i)\).
Use the same recovered quantity for the main and auxiliary cubes
of a Mersenne target, with index \(i>>a_0\) in the latter, and apply
the inverse recoding rule. Return the requested bit of the recovered
original digit. The literal suffix is already directly available.

The public sizes, layouts and matrices depend only on \(n\).
Setup is deterministic. Each root mask is individually uniform by
translation for every target, including literal targets. All
projections, local reads, intermediate operations and replies are
deterministic from the server's mask and setup state. Thus the
complete view has identical distribution for every target.

## Charged work and envelopes

Generate each raw subcube in Gray order and sort and deduplicate
its offsets with constant-pass radix counting in chunks of
\(\lfloor q/4\rfloor\) bits. Growing cube volume is
\(O(2^{\theta q})\), and the buckets cost \(O(2^{q/4})\).
Offsets, lookup locations and counters have \(O(\ell)\) bits;
each addressed transfer and update costs \(O(\ell)\).
Count moved slots of each syndrome by elimination with the low
coordinates fixed to zero, in \(2^d\operatorname{poly}(\ell)\)
time. Enumerate the selected coset in block order using projected
bases and Gray traversal of its low fibers, with \(O(\ell)\)
addressed work per field. The client regenerates these orders.
It looks up the correction terms by binary search in the raw
offset list, allocating \(O(2^d\ell^2)\) bit work per cube.
Fixed-width algebra, packed reply conversion and bit copies
are charged. No table dependent on the input is kept at the client.

All growing dimensions obey \(d=\xi q+O(1)\) because the offset
differences are uniformly bounded. Thus planning and correction
work is lower order than \(2^{\theta q}\ell\) across the
geometrically decreasing scales. The finite tier has bounded
\(q,d\) and all its computations can be regenerated. Each group
has a bounded number of cubes. Total online work is therefore
\(O(n^\theta\ell)\) for servers and separately for the client.
Setup and the transform are charged in setup.md and transform.md.
State and both group charges are proved in analytic-six-width.md
and the exact certificates. Group charges telescope under the
stated potential; the root upload is added once. Bounds-proof.md
binds the structured envelopes for these same six claims.

The diagonal interval queries use the ranked Walsh construction
from the direct phase-recut source. The role-zero missing-value
recoding is the Mersenne palette approach of the earlier projected
label source. Here the fixed-size label cube rides the high part of
the main mask, and the moved palette has one combined label and
raw digit word. These formats and the exact piecewise phase plan
give the finite-size improvements without changing the primary
growth exponent.
