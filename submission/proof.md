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

Draw uniform x of the maximum block dimension (zero if no
blocks). Send x to role zero and y=x+i to role one, using the
zero-extended local index i, or i=0 for a trailing bit.
Each size-\(2^q\) block uses the low q bits \(x_q,y_q\).
The left sends \(f(x_q+z)\) for each z in E in public order,
and all s trailing bits. At full rank of \(a\mapsto y_q\odot c(a)\)
the right sends the Walsh fields indexed by its orthogonal space
\(S_y\), traversed in public order, ordinarily b+1 bits each.
At deficient rank it sends no block residues. The short-spectrum
rules give the other fixed widths. The client knows all lengths.

## Public rank selection for local blocks

At each local block (standalone or suffix), hold width, codec,
spectrum and masks fixed. Try ranks max(0,d0−1)..min(q,d0+3)
with \((2^d-1)3^q<2^{2q}\), starting at \(d_0=\lfloor(1-\theta)q\rfloor\).
A zero nonzero-selector word would itself exhaust the bound,
so every offered chart is injective. Deduplicate its raw union \(E_d\).
With \(K_d=2^{q-d}\) use the two local caps
\[
 b|E_d|+(b+G(e)/2)K_d,\quad b|E_d|+(b+1)K_d,\qquad
 G(e)=4(e+1)+10\lfloor(e+2)/2\rfloor .
\]
Send no right fields when deficient. Require strict probe savings
within baseline block reply cost. Header and tail are fixed.
For q=0 only rank zero is available; first price one ordinary field.
The repeated list length is at most \(8(2^q)^\theta\) per offer.
Sorting addressed lists across distinct q gives
\(O(n^\theta\operatorname{poly}(\ell))\) public work. No rank metadata
is stored. The length determines rank and masks.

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

Select literal targets from the raw reply. In a deficient block,
some nonzero a has y⊙c(a)=0, so y∈E and raw gives f(x+y)=f(i).
At full rank character orthogonality gives modulo odd Q

    (1/K) sum_(u∈S_y) (-1)^(i·u) fhat(u)
      = sum_a f(i+y⊙c(a)),   K=2^(q−d).

Pair a nontrivial character at a sign-changing translate.
The orthogonal complement is the rank-d image. K is a unit.
For a≠0 each correction has left offset y⊙(1+c(a))∈E.
Subtract them and select the bit of f(i). For fixed DB and i,
y translates the uniform x. Each role's complete view is a
deterministic function of n, its state and its own uniform mask.

## Worst-case work

A baseline q-block sends at most 2·2^(theta q) spectral fields
and 2^(theta q) raw words. Over distinct dyadic blocks,
sum 2^(theta q)<(5/2)m^theta for m>0. Include a shared 2e+2
header and at most b literal bits. Whole probes and wire obey

    T<=b+2e+2+(3b+G(e))(5/2)m^theta,
    C<=2ell+b+(3b+2)(5/2)m^theta.

The per-block guard preserves both caps. At m=0 send the
literal database. Both bounds are O(n^theta ell^(1−theta)).

## Probe comparison with width 2ell

For ell>=17 put N=n−1. Compare word counts m0,m1 and key widths
e0,e1 at 2ell,11ell. The bounds
N>=2^(ell−1)−1>=max(2ell(2^floor(ell/2)+1),242ell)
give m0>=256, e0>=ell/2, e1<=e0 and m1/m0<=11/60.
The exponential bound follows at ell=17,18 and steps of two.
Since G(e0)>=9ell/2 and G is nondecreasing,
33ell+G(e1)<=(25/7)(6ell+G(e0)). By theta>19/24 and
11^19 15^24<60^19 4^24, the count ratio to power theta is
<4/15. The variable cost is at most 20/21 of the old cost,
saving >=(5/4)ell m0^theta, above the extra 9ell additive bits.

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


## Published constructions and novelty

EUROCRYPT 2026 PIR evaluates homogeneous multilinear
polynomials and obtains Hasse derivatives by nearby finite
differences. The inherited uniform construction here uses
translated raw offsets, odd-ring Walsh cosets and exact
binary rank selection.
[Henzinger and Ragavan](https://eprint.iacr.org/2025/2008)

Modular-forms PIR builds Fourier-sparse cone deltas using
the valence formula. Our dimension-fourteen option uses
that quadratic phase principle with an explicit eight-point
frequency graph and a cubic sign label. The contribution
is this certified finite support and its two addressed
radix-packet layouts, reducing whole T and C in the
selected windows at the established 38n state cap. It
preserves the inherited asymptotic exponent.
[Henzinger and Ragavan](https://arxiv.org/abs/2611.11859)

For the width-two chart our additional finite novelty is
the exact shared radix-five pair across two orientations.
It reduces both stored layouts by 40960 bits each at the
same complete probe and communication charges.
