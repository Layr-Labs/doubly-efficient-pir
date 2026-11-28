# Ranked Walsh retrieval with smaller phase widths and bounded terminal label packets

For every \(n\ge2\) the protocol is stateless, single-round,
perfectly correct and perfectly one-server private. Set
\(\theta=(\log_2 3)/2\), \(\xi=1-\theta\), and
\(\ell=\lceil\log_2(n+1)\rceil\).
The left persistent state is at most
\(n+\lfloor1615n/524288\rfloor\) bits and the right state is at most
\(n+\lfloor153341503n/14864336896\rfloor\). The total is at most
\(2n+\lfloor76933183n/7432168448\rfloor\). Both role states
are at most \(n\) when \(n<768\).
Total server probes are at most \((7667/2000)n^\theta\).
Total reply bits are at most \((37657500/10000000)n^\theta\).
For \(n<768\), the total standalone communication is at most
\((37657500/10000000)n^\theta\), including masks, with the
smaller exact bills of terminal-codes.md. Otherwise set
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
The label fits in \(u\) bits. Store \(\lambda-1\) in modulus \(G+1\) at width \(w\) on both roles. Recoded digit
\(z'=z-\mathbf1_{z>\lambda}\) belongs to \([0,Q-1]\), because
\(z\ne\lambda\) and a top digit is decreased. If the top digit
itself is the absent value then it is never present. Genuine
zero digits and their forced high zeros are preserved, since
\(0\le z'\le z\). The inverse on actual recoded values is
\(z=z'+\mathbf1_{z'\ge\lambda}\).

In modes \(p,k\), a group has \(G=2^{w-1}\) digits.
Use \(a=7\) for mode \(p\) and \(a=w-1\) for mode \(k\);
\(p\) uses \(w\ge8\) and \(k\) uses widths 12 through 14.
For the fixed chart parameter \(\sigma\) a bundle contains
\(K=2^{a+\sigma}\) consecutive groups. Its normal dictionary
has exactly \(a\) values from the allowed \(U=2G-1\) values
\(0,\ldots,2^w-2\). There are also \(E=2^\sigma-1\) designated
exception groups, each with its own single absent label.

For uniform sampling of \(a\) distinct dictionary values,
the probability that all are occupied in a given group is at most
\[
 \frac{\binom{G}{a}}{\binom{2G-1}{a}}
 =\prod_{j=0}^{a-1}\frac{G-j}{2G-1-j}<2^{-a}.
\]
The factor at \(j=1\) is \(1/2\), the product at \(j=0,2\)
is less than \(1/4\), and all remaining factors are below \(1/2\).
The initial expected uncovered count is strictly below \(2^\sigma\).
Choose successive dictionary labels by conditional minimization.
Given \(t\) choices, an already covered group contributes zero.
An occupied set of size \(m\) containing all \(t\) choices
contributes \(\binom{m-t}{a-t}/\binom{U-t}{a-t}\).
Use zero for an out-of-range numerator binomial.
Choose the least unused value attaining the least next mean.
Averaging over the uniform next choice gives the current mean,
so the final uncovered integer is at most \(E\).
Take these uncovered groups and fill to exactly \(E\) groups
in increasing order from the others. Give each exception the
least absent allowed label, which exists since \(G<U\).
Every other group uses the least absent label in the sorted
normal dictionary. Store its zero-based normal index.
Store index zero for exceptions, whose own labels override it.

The colex rank of an increasing list \(u_1,\ldots,u_m\) is
\(\sum_{j=1}^m\binom{u_j}{j}\). It ranges bijectively from zero
through \(\binom{V}{m}-1\) for an alphabet of \(V\) values.
Grouping by maximum element proves this by induction, and
subtracting each largest feasible binomial term decodes it.
Let \(P=\binom{U}{a}\) and \(X=\binom{K}{E}\). Let \(D_0\)
be the colex rank of the normal labels and \(D_1\) the colex
rank of the exception group ordinals. Let \(D_2\) encode the
exception values as base-\(U\) digits in increasing group order.
Use the joint value \(D_0+P(D_1+XD_2)\), in the range
\(0,\ldots,N_0-1\) for \(N_0=PXU^E\). Its odd modulus
is \(Q=N_0+\mathbf1_{N_0\text{ even}}\) and its canonical
width is \(b=\lceil\log_2 Q\rceil\). Division and colex
unranking recover all fields. All these quantities have
numerical size bounded by the fixed chart parameters.
In \(p\) store each three-bit index modulo seven. In \(k\)
store its four-bit index modulo \(a+\mathbf1_{a\text{ even}}\).
These odd moduli and \(Q\) permit every Walsh normalization.
Both roles retain the respective fields at those widths.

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

The \(m\) mode stores a width-\(w\) label field per palette
group on the left and a width-\(w\) canonical transform field
modulo \(2^{w-1}+1\) per right entry. In every Mersenne mode the left
stores recoded digits, omitting precisely the public geometry
zeros, and the right stores the main Walsh transform in width-\(w\)
canonical fields, subject to the \(z_s\) deletions. State is charged
against the same chart selection as probes and replies.
For the terminal suffix, both roles use the layout and queries in terminal-codes.md.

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
In \(z_s\) multiply the individual volume by the nonnegative
public weight from stripe.md. Its upper bound on retained
raw positions applies for every translation. The initial
weighted sum and the unweighted enumeration guard are proved there.
The column selection uses its weighted conditional mean.
The finite tier instead uses the conditional expectation of
the distinct cardinality, according to analytic-six-width.md.

For a nonzero \(a\), let \(m_0(a)\) and \(m_1(a)\)
be the conditional mean volumes if the next code bit is
zero or one, with the stripe weight where applicable. The candidate column \(b\)'s score is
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
zeros according to public geometry. Growing unstriped Mersenne
main, index and individual label replies use the bounded raw
packet code in packed-replies.md. An unstriped packed main
first restores its public padding bits as zeros in transient
memory, so the packets contain full recoded residues even when
some bits were never stored. Both roles also send their terminal replies.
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
single group result. In \(p,k,z_s\) decode the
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
