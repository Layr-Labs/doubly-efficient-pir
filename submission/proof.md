# Ranked Walsh retrieval with one to four public vacancies

For every \(n\ge2\) the protocol is stateless, single-round,
perfectly correct and perfectly one-server private. Set
\(\theta=(\log_2 3)/2\), \(\xi=1-\theta\), and
\(\ell=\lceil\log_2(n+1)\rceil\).
The left persistent state is at most
\(n+\lfloor3215n/1048576\rfloor\) bits and the right state is at most
\(n+\lfloor25507457n/2477892608\rfloor\). The total is at most
\(2n+\min\{\lfloor296929n/28713044\rfloor,
1+\lfloor38392387n/3716838912\rfloor\}\). These bounds apply
to terminal lengths as well.
Total server probes are at most \((3063/800)n^\theta\).
Total reply bits are at most \((37621499/10000000)n^\theta\).
For \(768\le n<6\cdot2^{38}\), both total probes and
reply bits are at most \((213443/100000)n^\theta\). The
finite-rank comparison in finite-certificates.md accounts
for the actual level and width of the child interval.
For \(n<768\), the separate terminal bound is
\((158892/100000)n^\theta\) probes and
\((168811/100000)n^\theta\) total standalone communication
including masks, as shown in terminal-codes.md. Otherwise set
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
tier. In the finite tier use the listed height from the explicit
generator or the default \(h=\min(w,q)\) for other heads.
Store slot zero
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
The label fits in \(u\) bits. Store \(\lambda-1\) in modulus \(G+1\) at width \(w\) on both roles. Recoded digit
\(z'=z-\mathbf1_{z>\lambda}\) belongs to \([0,Q-1]\), because
\(z\ne\lambda\) and a top digit is decreased. If the top digit
itself is the absent value then it is never present. Genuine
zero digits and their forced high zeros are preserved, since
\(0\le z'\le z\). The inverse on actual recoded values is
\(z=z'+\mathbf1_{z'\ge\lambda}\).

In modes \(p,k,v_a\), a group has \(G=2^{w-1}\) digits.
Use \(a=7\) for mode \(p\), \(a=w-1\) for mode \(k\),
and the indicated \(a\) for mode \(v_a\).
The modes \(p,v_a\) use \(w\ge8\), and \(k\) uses
widths 12 through 14. Require \(3\le a\le\min(15,G)\).
For the fixed chart parameter \(\sigma\) a bundle contains
\(K=2^{a+\sigma}\) consecutive groups. Its normal dictionary
has exactly \(a\) values from the allowed prefix
\(0,\ldots,U-1\), for \(U\) determined below. There are at most
\(E\) exceptional groups, each with its own absent label.


For ordinary dictionary heads write \(m_*=G\). For a striped
head, its width is fourteen and its palette groups consist of
the \(2^{13}\) consecutive raw record positions determined by
the low thirteen physical bits. Each such group contains
64 complete blocks of the seven-bit marker. The first marker
forces one zero per block. The second marker forces another
zero exactly when the six-bit gate falls below \(a_g\).
Let \(C_h\) be the image under the first six high columns
of the gate map in stripe.md, with multiplicities. It lists
the 64 vectors obtained from the binary words of length six. Define the public integers
\[
 d_g=\min_{b\in\mathbb F_2^6}|\{v\in C_h:(v+b)<a_g\}|,
 \qquad m_*=8192-64-d_g+1 .
\]
The comparison uses the numeric six-bit order. The fixed
remaining high bits translate \(C_h\) by some \(b\); hence
the number of forced zero slots in the group is at least
\(64+d_g\). The number of distinct occupied allowed values
is at most \(m_*\), counting repeated forced zeros only
once. The bound applies before and after padding and does
not require a database-dependent choice of chart.

The normal dictionary may be chosen from a public restricted
family. For each allowed alphabet size \(U\in\{2^w-1,2^w\}\), dictionary size
\(a\), occupied-value bound \(m_*\), and bundle parameter
\(\sigma\), enumerate the nondecreasing lists of positive
integers \(t_i\) summing to \(a\). Divide the allowed alphabet
into consecutive bins. The size \(b_i\) of bin \(i\) starts at
\(\lfloor Ut_i/a\rfloor\). Give the remaining alphabet positions
to bins with largest remainders \(Ut_i\bmod a\), breaking ties
by increasing bin ordinal. A dictionary in this family has
exactly \(t_i\) values from bin \(i\). Its number of choices is
\[
 P=\prod_i\binom{b_i}{t_i}.
\]
For a group with \(n_i\) occupied values in each bin, the number
of dictionaries wholly occupied is \(\prod_i\binom{n_i}{t_i}\).

The maximum \(H\) of this product under \(\sum_i n_i\le m_*\)
is calculated without examining input data. Start with \(n_i=t_i\),
and allocate the \(m_*-a\) remaining occupied positions one at a
time to the eligible bin maximizing \(t_i/(n_i+1)\), breaking
ties by ordinal. A bin is eligible while \(n_i<b_i\).
The product increase factor is \((n_i+1)/(n_i+1-t_i)\).
The sequence of factors in each bin is nonincreasing, so
each step takes the greatest remaining factor among all bins.
Their prefix product is maximal for the allotted number of
positions. Allocations with any \(n_i<t_i\) have product zero,
and extending any other allocation to count \(m_*\) only
increases its product. Therefore \(H\) is the exact required
maximum. For a bundle of \(K\) groups the initial expected
uncovered count is at most \(KH/P\).

Use \(E=\lfloor KH/P\rfloor\), the complement ordinal alphabet
\(V=m_*-a+1\), and \(N_0=P\sum_{j=0}^{E}\binom Kj V^j\).
Choose the allowed alphabet size and bin list minimizing
\(N_0\), with ties broken by the smaller alphabet size,
then lexicographically by the list and then by the bin sizes.
The single-bin option at \(U=2^w-1\) gives the ordinary
unrestricted family. An absent label may equal \(2^w-1\)
when \(U=2^w\). Deleting it leaves the Mersenne alphabet
\(0,\ldots,2^w-2\) unchanged, and the inverse formula
still applies because the omitted top value never occurred.
Every bin parameter and this finite computation depend only on
the head width, chart parameters and stripe threshold.

Choose dictionary labels successively in each bin by conditional
minimization. For a group still containing all chosen values,
with \(s_i\) already chosen in bin \(i\), its conditional
contribution is
\[
 \prod_i\frac{\binom{n_i-s_i}{t_i-s_i}}
                  {\binom{b_i-s_i}{t_i-s_i}}.
\]
Any group missing a chosen value contributes zero.
The average next conditional mean equals the current mean when
the next label is uniform among the unused values in its bin.
Taking a least minimizer leaves at most \(E\) actual uncovered
groups. For the normal rank \(D_0\), colex-rank the selected
positions within each bin and concatenate those ranks as
mixed-radix digits with radices \(\binom{b_i}{t_i}\).
Unpacking those digits and adding the bin offsets recovers
the increasing normal dictionary. The same complement
ordinals, exception ranges and odd modulus then apply.

The colex rank of an increasing list \(u_1,\ldots,u_m\) is
\(\sum_{j=1}^m\binom{u_j}{j}\). It ranges bijectively from zero
through \(\binom{V}{m}-1\) for an alphabet of \(V\) values.
Grouping by maximum element proves this by induction, and
subtracting each largest feasible binomial term decodes it.
The dictionary choice guarantees at most \(E\)
uncovered groups in a bundle. Use exactly the uncovered groups
as exceptions. In every covered group use the least absent
normal dictionary value and its ordinary index. Every
uncovered group contains all \(a\) normal dictionary values.
It occupies at most \(m_*-a\) other allowed values. Thus among
the first \(V=m_*-a+1\) values in the increasing complement of
the normal dictionary there is an absent value. This
complement has \(U-a\ge V\) entries. Choose the first
missing one and encode its zero-based ordinal among those
\(V\) entries. Store ordinary index zero in exception groups.

For a bundle with \(j\le E\) exceptions let the integers
\(D_0,D_1,D_2\) represent the normal dictionary mixed-radix rank,
the colex rank of the \(j\) group ordinals, and the base-\(V\)
list of exception values in group order. Put
\[
 B_j=\sum_{i<j}\binom Ki V^i,\qquad N_0=P B_{E+1}.
\]
The fixed-range symbol is
\[
 D_0+P\left(B_j+D_1+\binom Kj D_2\right).
\]
The disjoint ranges starting at \(B_j\) identify \(j\),
including \(j=0\), where both other ranks are zero.
After extracting \(D_0\) and \(j\), division by \(\binom Kj\)
recovers the subset and ordinal list, and the complement
of the decoded dictionary converts each ordinal to its
absent value. Ordinary index replies and main recoding are
as above. In particular every genuine zero digit and all
public high zero bits remain zero.

Use odd modulus \(Q=N_0+\mathbf1_{N_0\ {\rm even}}\) and
\(b=\lceil\log_2Q\rceil\) bits per canonical dictionary
symbol as before. A field stored in either role uses the
same fixed-width encoding regardless of the actual count
\(j\). Setup and decoding use only bounded-size bundle
operations and the same two projected auxiliary cube masks.

In \(p\) store each three-bit index modulo seven. In \(k\)
store its four-bit index modulo \(a+\mathbf1_{a\text{ even}}\).
In \(v_a\), the index modulus is \(\iota=a+\mathbf1_{a\text{ even}}\)
and its field width on either role is
\(b_I=\lceil\log_2\iota\rceil\). A normal index is in
\(0,\ldots,a-1\), with zero for exception groups.
These odd moduli and \(Q\) permit every Walsh normalization.
Both roles use those retained field widths outside the radix-packet row described below.

Dropping \(w-1\) low mask bits gives the normal index mask.
Dropping \(w-1+a+\sigma\) gives the joint dictionary mask.
From the target digit index the client computes its group
ordinal within its bundle. If the ordinal is exceptional use
its decoded label. Otherwise use the recovered index in the
decoded normal palette. Inversion of the primary recoding
is as in mode \(m\). Choosing any absent value still preserves
every zero digit and all public high zero bits.

Mode \(z_s\) is a padded width-fourteen version of
the combinadic mode. Its reserve count \(s\) is the numeric chart
parameter. The raw omissions and the optional gate are given in stripe.md.
Recoding never changes a publicly fixed zero. Both projected
auxiliary cubes are the same as in the combinadic mode.

In width-six row 11 group consecutive entries in fixed radix
packets. With palette cardinality nine, both roles store four
radix-nine entries in 13 bits. With palette cardinality ten,
the left entries are actual palette positions in \(0,\ldots,9\).
It stores 32 radix-ten positions in 107 bits. The right entries
are residues modulo 11, stored two per seven-bit radix-eleven
packet. Each cube length is divisible by 32 since the index cube
dimension is \(p-13\ge25\). A requested index determines its
packet and position. Charge a full packet read for each requested
entry, including repeated reads. Conversion of these fixed-width
integers takes a constant number of bit operations per addressed
entry. The left normalizes its decoded position to the same
canonical symbol modulo 11 when the palette cardinality is ten.
The reply lists and packet order use the recovered entries in
their original canonical format.

For the terminal suffix, both roles use the layout and queries in terminal-codes.md.

## Public vacancy patterns in the low six coordinates

Use an allowed ordinal list in each aligned block of 64
records. Remove a fixed set \(H\) of \(h\) low-six-bit
indices, and put the genuine records in increasing order
through the remaining slots. There are \(64-h\) eligible
records per block. The client uses the corresponding physical
index in the ordinary projected mask. The right retains the full
ranked spectrum. All pad and rank metadata counts are charged
on that full virtual cube. The real capacity of the marked tail
is \((1-h/64)\) times its virtual capacity.

The table suffix \(t_h\) gives the number of vacancies. The
marked head is the last padded head of its group. Its left role
retains only genuine bits and skips all public zeros. The client
restores zero before correction. Addresses, dimensions and list
lengths are fixed by the public size and role mask.

Let \(w\) be a low primal word, represented by the bitmask
of its ones. In the raw subcube, these coordinates are fixed
and the others are free. Define
\[
 \mu(w)=\min_{\substack{c\in\{0,\ldots,63\}\\c\mathbin{\&}w=c}}
          |\{v\in H:v\mathbin{\&}w=c\}|.
\]
The same lower bound on marked vacancies applies on every
translate. Relative to a low subcube of volume \(2^{6-|w|}\),
give it weight \(1-\mu(w)/2^{6-|w|}\). Since the minimum of
the projection counts is no larger than their mean,
\(\mu(w)\le h/2^{|w|}\), and every weight is at least \(1-h/64\).
The low weighted volume numerator is
\[
 Z_H=Z-2^r\sum_{w\in C_{\rm low}}\mu(w).
\]
The conditional high-column mean multiplies by \(3/2\) per
unset coordinate as before. For raw probes and replies use
\(6 Z_H/3^6\) as the price. For the zero-word guard and
unweighted enumeration use \((64/(64-h))Z_H/3^6\).

For one vacancy use \(H=\{0\}\).
For two vacancies use \(H=\{0,32\}\) to preserve the existing
one-in-32 physical map. For three use \(H=\{0,1,2\}\).
Both checks have no nonzero primal word of weight one.
For \(h\le3\), a word of weight at least two has at least four
possible fixed patterns, so at least one has no marked vacancy.
Only the all-zero low word contributes, with \(\mu(0)=h\).
Thus the exact numerators are 752, 748 and 744 for rank two with
one, two and three vacancies, and 856, 848 and 840 for rank three.

For four vacancies the rank-two choice
\(H=\{0,31,42,53\}\) gives complete projection on each
of the three weight-two primal supports \((0,1),(2,3),(4,5)\).
The extra contribution is one per support, so its numerator
is \(756-4(4+3)=728\). For rank three take \(H=\{0,31,47,48\}\). That check
has no weight-two primal support, so its four-vacancy numerator
is \(864-8\cdot4=832\).
Address work is bounded since the block size is
constant, and the affine mask privacy proof uses the same
uniform root translation.

## Public generator and raw answer

For every cube of dimension \(q\), let \(c:\mathbb F_2^d
\longrightarrow\mathbb F_2^q\) be its generator parametrization.
An ordinary ranked head other than a fully specified finite
generator starts with the \(h\) columns obtained from a
deterministic row basis of the orthogonal kernel of the low
check, embedded in \(d\) rows. The fixed finite cases take every
column from their table. Unrestricted cubes start without
fixed columns. Define
\[
 E=\bigcup_{a\ne0}\{z:z\odot c(a)=0\}
\]
with coordinatewise product. For growing cubes choose all
remaining columns by conditional minimization of
\(\sum_{a\ne0}2^{q-\mathrm{wt}(c(a))}\).
The displayed sum uses unit weights in the ordinary case.
Use the weighted sums specified for the marked ranked tail
and for the stripe wherever those heads are selected.
Each unassigned coordinate of a nonzero word contributes
mean \(3/2\) under a uniform column. Averaging
\(2^{1-x}=(3/2)(1+(-1)^x/3)\) over the low primal code
retains precisely the low dual subsets. Thus the initial
sum is at most \(2^d(3/2)^q Z/3^h\), where
\(Z=\sum_{a\in D}3^{h-\mathrm{wt}(a)}\) for the check row
space \(D\), and ratio one in unrestricted heads.
In \(z_s\) multiply the individual volume by the nonnegative
public weight from stripe.md. Its upper bound on retained
raw positions applies for every translation. The initial
weighted sum and the unweighted enumeration guard are proved there.
For the marked ranked tail, replace its ordinary low numerator by
\(Z_H\). The column selection uses the appropriate weighted conditional mean.
The finite tier uses explicit generators from finite-generators.md
where selected and the conditional expectation of the distinct
cardinality for the remaining cases.

For a nonzero \(a\), let \(m_0(a)\) and \(m_1(a)\)
be the conditional mean volumes if the next code bit is
zero or one, with the marked-tail or stripe weight where applicable. The candidate column \(b\)'s score is
\[
 \sum_{a\ne0}
 \left(\frac{m_0(a)+m_1(a)}{2}
 +(-1)^{a\cdot b}\frac{m_0(a)-m_1(a)}{2}\right).
\]
The Walsh transform of the differences computes all scores
in \(2^d\operatorname{poly}(\ell)\) bit operations per column.
Choose the least minimizing \(b\), which maintains the bound
by averaging. The chart guards put the final unweighted union below
\(2^q\), so \(c\) is injective. In \(z_s\) the unweighted
bound follows by dividing the weighted volume bound by \(63/64\).
For a marked ranked tail, divide by \((64-h)/64\).

Let \(q_{\max}\) be the greatest mask width chosen by any
head or the terminal code, taking the width of the terminal
code alone when there are no other heads. Sample a uniformly
random \(q_{\max}\)-bit word \(x\) and send it to role zero.
For a nonterminal target, find its main cube, index \(i\),
and bit position in that digit. Send \(y=x+i\) to role one
by bitwise XOR and zero extension of \(i\). For a terminal
target instead apply its specified right-mask permutation
to the low terminal mask bits of \(x\), retaining all other
bits, and send that \(y\) to role one.
Each main head uses the low \(q\) bits of its local root
mask, and its auxiliary head (if any) uses the designated
high projection, discarding \(a_0\) or \(a_0+a+\sigma\) low bits.
For the target in a main head the query differences in that
head and its auxiliaries are the required projections of \(i\).
Each cube's raw answer consists of the digits of \(x+E\) in
increasing relative offset order, skipping known zero bit
positions, including the reserved stripe vacancies. The client restores those
zeros according to public geometry. Growing Mersenne main,
normal index, individual label and joint dictionary cubes may
use the raw packet code in packed-replies.md, as determined
by the public tuple. A packed main restores its public padding
bits in transient memory and encodes the full recoded residues.
Striped packets omit the public vacancies and retain the order
of all other ranks. Both roles also send their terminal replies.
In growing width-six rows all main offsets are at least one;
at reachable finite levels \(p\le9\) they are also at least
one. After any real group the remaining length is less than
\(M\), so the next nonterminal leading scale is at most \(M/8\).
For a surrounding root call \(p\ge7\), hence its upper
width \(q_*\) is at least six. The terminal mask has width
at most six and therefore fits within that same bound.

## Spectral answer and reconstruction

For each cube use its projected right query \(y\). Let
\(V_y=\{y\odot c(a):a\in\mathbb F_2^d\}\).
If the rank is below \(d\), send an empty spectral answer.
Otherwise each coset of \(V_y^\perp\) contains \(K=2^{q-d}\)
frequencies. The coset of syndrome \(\zeta\) consists of
the \(s\) for which \(s\cdot(y\odot c(a))=\zeta\cdot a\)
for every \(a\). Use zero syndrome on canonical heads except \(z_s\).
For \(z_s\) use the least minimizer of the count of omitted slots.
In ranked heads choose the least syndrome minimizing
the number of selected canonical slots. Over all cosets
that number averages to \(K/2^h\). Each touched low block
has at least \(2^r\) selected terms, because the restricted
low-column rank is at most \(h-r\). Read its label once.
The resulting ranked probe charge is at most
\((w+h/2^r+2^{-h})K\).
At finite levels send ranks, canonical fields and touched labels
in public block order. In this order the public query determines
where each field starts. For growing cubes send canonical residues encoded in bounded
packets as specified in packed-replies.md. In \(z_s\),
reconstruct each selected omitted value by the fixed right repair
before encoding its packet.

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
Use the same recovery for the main and projected auxiliary
cubes of a Mersenne target. In mode \(m\) the label is one plus the
single group result. In \(p,k,v_a,z_s\) decode the
joint rank and use the exception label if present, or
the recovered normal index otherwise. Apply the inverse
recoding rule and return the requested bit of the original digit.
For a terminal target use the recovery in terminal-codes.md.

The public sizes, layouts and matrices depend only on \(n\).
Setup is deterministic. For every fixed target the map from
the left root mask to the right is a permutation, given by
a translation or by the terminal rule on its low bits.
Both root masks are individually uniform. All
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
Count moved slots or striped omissions for each syndrome by
elimination with their public fixed coordinates and bank tests, in \(2^d\operatorname{poly}(\ell)\)
time. Enumerate the selected coset in block order using projected
bases and Gray traversal of its low fibers, with \(O(\ell)\)
addressed work per field, including the at most 127 repair terms.
The client regenerates these orders.
It looks up the correction terms by binary search in the raw
offset list, allocating \(O(2^d\ell^2)\) bit work per cube.
Fixed-width algebra, packed reply conversion and bit copies
are charged. No table dependent on the input is kept at the client.

All growing dimensions obey \(d=\xi q+O(1)\) because the offset
differences are uniformly bounded. Thus planning and correction
work is lower order than \(2^{\theta q}\ell\) across the
geometrically decreasing scales. The finite tier has bounded
\(q,d\) and all its computations can be regenerated. The
terminal intervals use bounded state and work as stated separately. Each group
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
the main mask, and the shared palette uses a projected dictionary rank and group index.
The label selection uses conditional means, and one joint rank carries a bounded table of exceptions per bundle.
The zero-stripe heads recover designated records without a stored auxiliary sum.
Both reply directions encode selected eligible residues in their actual odd bases.
These formats and the exact piecewise phase plan
give the finite-size improvements without changing the primary
growth exponent.
