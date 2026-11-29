# Sheared public vacancies in a ranked tail

The width-six layouts use the ordinary height-six low
rank code and retain the full
ranked spectrum on the right. Write a record index as \((u,h)\) with its
six low bits \(u\), and fix a public linear map \(L\) on the
first 25 high column positions. These columns, represented by
six-bit words in increasing address order, are

\[
 (19,22,23,21,40,1,8,30,55,56,17,51,51,52,58,53,
 1,61,63,11,35,39,58,48,46).
\]

All remaining high columns of \(L\) are zero. In block \(h\),
skip slots with \(u+Lh\in H\), where \(H\) has the selected
fixed number \(m\) of six-bit entries. For example, choose
\(H=\{0,\ldots,m-1\}\) for these width-six modes. Map the genuine
records to the complement in increasing ordinal order. Each
high block has exactly \(64-m\) allowed indices. Divide by
\(64-m\) to obtain its high block and low eligible ordinal.
Compute \(Lh\) and scan the fixed 64 possibilities to encode
or decode the low ordinal. The target physical index determines
the same projected root mask translation as in any ranked head.
The left retains only genuine bits and skips all known zeros.
The right retains and charges the entire virtual ranked array.

For any raw subcube, consider the image of its free columns under
\(\Phi(u,h)=u+Lh\). If they span the six-bit codomain, then every
translate contains the exact fraction \(m/64\) of marker points.
If they fail to span, they have a nonzero annihilating
functional \(\eta\). Its corresponding position set \(P_\eta\)
consists of the low \(\eta\)-bit positions and the high positions
where \(\eta\) takes value one on a column of \(L\). The event
\(X_\eta\) that all these positions have code bit one says
all are fixed in the raw subcube. Thus the retained fraction
of every translate is at most
\[
 1-\frac m{64}+\frac m{64}\sum_{\eta\ne0}X_\eta.
\]
The minimum weight is \(1-m/64\), which also gives the
unweighted volume and injectivity bound. The charged raw
count and replies are the weighted repeated sum even when
different raw subcubes overlap.

Let \(C\) be the six-bit primal code determined by the low
columns and write \(V=\sum_{w\in C}2^{6-\operatorname{wt}(w)}\).
In the initial expectation over independent fair unassigned
high generator columns, each required one multiplies its usual
volume contribution by \(1/3\). Relative to the ordinary upper envelope, the sum of the bounds
for all indicator terms has coefficient
\[
 \gamma_r =
 \frac{\sum_{\eta=1}^{63}3^{25-u(\eta)}
       \sum_{w\in C:\ \eta\mathbin{\&}w=\eta}
           2^{6-\operatorname{wt}(w)}}{3^{25}V},
 \qquad
 u(\eta)=|\{j:\eta\cdot L_j=1\}|.
\]
The upper bound sums all parameters of the extension in the
initial low distribution. For the ordinary volume this is the
same upper envelope \(Z/3^6\). Omitting the zero parameter can
only decrease the actual weighted sum. Direct enumeration gives
\(\gamma_2=214541/10460353203\) and
\(\gamma_3=212989/10460353203\). The normalized raw price is
\[
 A=6(Z/3^6)\left(1-(m/64)(1-\gamma_r)\right).
\]
For the injector use the same factor divided by \(1-m/64\)
in the normalized unweighted guard. Right price and state
include the ordinary ranked virtual charges. Use only
indicated final padded heads with \(q-6\ge25\).

For conditional evaluation on either value of the next
generator bit, already assigned required bits must be one.
Each remaining required position contributes the ordinary
volume factor multiplied by \(1/3\). The original conditional
Walsh minimization takes those same two conditional values
and applies a single transform. The 63 public functionals
and 25 high positions have bounded cost. The client uses the mapped physical index in its ordinary uniform
mask translation and reconstructs with the same correction.

## Gating one further vacancy

A sheared suffix \(s_m\) uses exactly \(m\) holes per block.
A suffix \(s_{m,k}\), for public \(0<k\le64\), skips one more
slot with \(u+Lh=m\) in precisely the high blocks where the
integer value of \(Gh\) is less than \(k\). Take the first
25 high columns of \(G\) to be

\[
 (9,6,35,28,9,40,44,28,52,36,1,57,40,16,54,0,
 4,39,14,13,25,12,9,42,60).
\]

All subsequent columns are zero. For these width-six modes use
\(H=\{0,\ldots,m-1\}\). For the gated mode, the additional
slot is distinct from these \(m\). The high map \(G\) has
rank six and therefore \(k2^{19}\) accepted indices per
period of \(2^{25}\) blocks. The exact fraction of genuine
record slots available is \(1-\rho\), where
\(\rho=(m+k/64)/64\) and \(k=0\) in the ungated case.
Charge all right virtual storage and ranks, as before.

For address conversion, write the logical ordinal as a
period quotient and remainder, using the period capacity
\((64-m)2^{25}-k2^{19}\). The number of permitted slots
before block \(b\) within one period is \((64-m)b\) minus
the number of \(h<b\) with \(Gh<k\). Split both strict
inequalities into disjoint fixed-prefix cylinders using the
first differing bit. For each pair of cylinders the required
intersection size is computed by binary rank and consistency.
Binary search in \(25\) steps gives the block. Scan the
remaining at most 64 low slots in sorted order. Inversion
uses that same prefix sum and the eligible low position.
This is fixed work within the bounded period plus arithmetic
on \(O(\ell)\)-bit ordinals.

For each set bit \(b\), counted from one at the most
significant bit of \(k\), the corresponding prefix cylinder
for \(Gh<k\) and the extra marker \(u+Lh=m\) are an affine
set of fraction \(2^{-6-b}\). All these pieces and all ordinary
marker sets are disjoint. Use the same indicator bound on
each new cylinder with the combined map of \(\Phi\) and the
first \(b\) bits of \(G\). For every nonzero functional
\((\eta,\zeta)\), replace \(u(\eta)\) in the moment formula by
the count of high columns on which
\(\eta\cdot L_j+\zeta\cdot G^{[b]}_j=1\).
The low inner sum still uses \(\eta\) as the required bit mask.
Here \(G^{[b]}_j\) means the first \(b\) bits of column \(j\).
Each combined map has rank \(6+b\). The ordinary term is
\(\gamma_{r,0}\), and this formula gives \(\gamma_{r,b}\).

| Check rank | \(\gamma_{r,0}\) | \(\gamma_{r,1}\) | \(\gamma_{r,2}\) | \(\gamma_{r,3}\) |
|---:|:---|:---|:---|:---|
|2|214541/10460353203|693581/10460353203|2552579/8135830269|144730961/219667417263|
|3|212989/10460353203|686093/10460353203|9321319/31381059609|16496615/31381059609|

| Check rank | \(\gamma_{r,4}\) | \(\gamma_{r,5}\) | \(\gamma_{r,6}\) |
|---:|:---|:---|:---|
|2|2771196377/1977006755367|11412906457/1977006755367|20399763929/1977006755367|
|3|112177589/94143178827|1400476447/282429536481|2582566687/282429536481|

For \(k=64\) every block uses the additional vacancy. In
that case use a single cylinder with \(b=0\) and fraction
\(2^{-6}\) instead of decomposing the six threshold bits.
The common factor multiplying
the ordinary raw-volume bound is
\[
 \omega_{r,m,k}=1-\frac{m}{64}(1-\gamma_{r,0})
      -\sum_{b\in B(k)}
          2^{-6-b}(1-\gamma_{r,b}).
\]
Here \(B(k)\) lists the set-bit positions for \(k<64\),
and \(B(64)=\{0\}\).
For the unweighted guard use \(\omega_{r,m,k}/(1-\rho)\)
times the ordinary low factor. These changes concern only
the known masked raw positions. The ranked spectral layouts,
charges and the target's translated query proof remain the
same.

## Seventh-bit refinement

A final padded width-six suffix \(x_{m,k}\) uses the same low
marker \(u+Lh=m\) and a seven-bit gate, for \(0<k<128\).
Append one new least significant bit to the six-bit gate.
In column \(j\), for \(0\le j<25\), this bit is bit \(j\)
of the integer \(3989805\), with bit zero least significant.
All higher columns remain zero. The resulting high map has
rank seven, so each gate value occurs \(2^{18}\) times in a
period and the period capacity is \((64-m)2^{25}-k2^{18}\).
Use the same prefix intersection counts and ordinal inversion,
now with seven-bit tests. The actual vacancy fraction becomes
\(\rho=(m+k/128)/64\).

For even \(k\), the gate is the old gate with threshold \(k/2\).
For odd \(k\) add to the old threshold \(\lfloor k/2\rfloor\)
one additional cylinder whose seven output bits equal \(k-1\).
The new marker's joint density on this cylinder is \(2^{-13}\).
Use the same moment calculation with all seven gate bits.
In particular, for odd \(k\) the normalized raw factor is
\[
 \omega^{(7)}_{r,m,k}
 =\omega_{r,m,\lfloor k/2\rfloor}
  - 2^{-13}(1-\gamma_{r,7}).
\]
The two exact seventh-prefix margins are
\[
 \gamma_{2,7}=319321571489/17793060798303,\qquad \gamma_{3,7}=39377518615/2541865828329.
\]
The low-weight numerator in this evaluation is the same
sum over low words containing \(\eta\), and the new high
weight tests the first 25 of the combined columns. The
unweighted guard divides this raw factor by \(1-\rho\).
As before, charge the original ranked spectrum and all right
virtual positions. No change to the mask permutation is needed.

## Width-three ranked tails

A selected final padded head of width three uses its three
low record bits as \(u\). Reduce each of the same 25 high
shear columns modulo eight and leave the remaining columns
zero. The six-bit gate remains the earlier \(G\). The selected
width-three modes have no unconditional markers and omit
\(u+Lh=0\) when \(Gh<k\), with \(k\) specified by the chart.
Their vacancy fraction is \(\rho=k/(64\cdot8)\).
Replace 64 by 8 for the low block size and the low scan in
the rank and ordinal calculation. The period capacity is
\(8\cdot2^{25}-k2^{19}\). These heads have at least 25 high
bits at every growing level.

The low code is the kernel of check columns \((1,1,1)\).
Its four words are \(0,3,5,6\) in the usual low-first
binary representation, and the dual enumerator is \(Z=28\).
For a low linear-functional parameter \(\eta\), the weighted
number of low words containing its support is 14 at zero,
4 at weight one, 2 at weight two, and zero at weight three.
Use those counts in the same free-coordinate test. For a
prefix of length \(b\), the combined marker/gate map has
\(3+b\) output coordinates. If a functional vanishes on
every free coordinate, its required low bits lie in the
codeword and the selected high support has probability
\(3^{-u(\eta,\zeta)}\) under the repeated-volume weighting,
where \(u\) is the number of nonzero combined high tests.
Hence the normalized moment is the sum over nonzero
functionals of the low count times \(3^{-u(\eta,\zeta)}/14\).
Its values used by the chart are

| Prefix length | Moment for width three |
|---:|:---|
|1|107/11160261|
|2|179435/903981141|
|3|744257/2711943423|
|4|3862403/8135830269|
|5|27779587/8135830269|
|6|393119003/73222472421|

Multiply the ordinary raw charge by
\[
 \omega=1-\sum_{b\in B(k)}2^{-3-b}(1-\gamma_b).
\]
The same union indicator argument proves the retained
volume bound for every translation. Each cylinder has true
density \(2^{-3-b}\) because the low marker bits are independent
of the high-only gate and the gate has full rank on its
first 25 columns. Divide by \(1-\rho\) for the unweighted
injectivity guard. Store the ordinary complete height-three
right ranked spectrum, including all virtual positions;
neither its price nor the correction identity changes.

## Width-three canonical tail

The final padded tag \(sc\) uses \(w=3\) and offset \(j=10\).
Write each record index as \((u,h)\) with three low bits and the
remaining high bits. Reduce the first 25 shear columns above
modulo eight and set all higher columns to zero. Let \(g(h)\)
be the first output bit of the same six-bit gate above. Omit
the slot \(u=Lh\) exactly in blocks where \(g(h)=0\).
Since eleven high columns have gate bit one, the gate is
nonzero on the first 25 high bits, and exactly half of those
high blocks lose one slot. The usable capacity is \(15/16\)
of the virtual length for every allowed \(q\).

Use periods of \(2^{25}\) high blocks and \(15\cdot2^{24}\)
genuine record positions. Within a period the prefix capacity
before block \(b\) is \(8b\) minus the number of \(h<b\) with
\(g(h)=0\). Evaluate this linear constraint on the fixed-prefix
cylinders above, binary search the cumulative capacity, and
scan the eight low slots, skipping the omitted slot if present.
Use the same prefix count and low scan for the inverse. The
last record may have fewer than three genuine bits. All other
ineligible or unfilled positions are public zero. Role zero
stores the genuine bits in original order. The right state
is the ordinary canonical width-three Walsh array of four-bit
residues, with all omitted slots zero in the transform input.

Fix the first three generator columns to the first three distinct
coordinate vectors of \(\mathbb F_2^d\). For \(d\ge3\) this gives
the full three-bit low distribution. Its ordinary expected
repeated volume is the unranked envelope \(Z/3^3=1\) times
\(2^d(3/2)^q\). If the free coordinates of a raw subcube span
the four-bit codomain of \((u+Lh,g(h))\), exactly \(1/16\) of
every translate is forced zero by this marker. If the free
coordinates fail to span, one of the 15 nonzero functionals
\((\eta,\zeta)\) annihilates them. This requires the codeword
bits in the \(\operatorname{wt}(\eta)\) indicated low positions
and all high positions where \(\eta\cdot L_j+\zeta g_j=1\)
to be fixed-one code bits. The relative mass of these terms
under weighted repeated volume is \(3^{-s}\), where \(s\) is
the count of the required low and high positions. For
\(\zeta=0\) the seven exponent counts in order are
\(16,15,13,12,14,13,13\). For \(\zeta=1\) the eight counts
starting with \(\eta=0\) are \(11,15,14,16,15,17,16,16\).
Their combined moment is \(\gamma=1309/129140163\).

The retained fraction is bounded by \(15/16\) plus \(1/16\)
times the sum of the annihilator indicators. The normalized
expected raw factor is \(\omega=15/16+\gamma/16\).
The same conditional Walsh selection minimizes this weighted
repeated volume, summing only boundedly many indicator terms.
For the addressed enumeration and injectivity guard divide
the weighted volume by \(15/16\). The raw probe and reply
coefficient becomes \(A=A'=3\omega\). The right probe
coefficient remains \(B=4\), with the usual canonical packed
reply coefficient, and the right state charges the full virtual
length. Ordinary zero-syndrome recovery uses the same mapped
physical index and both projected masks.

The tag \(sc2\) instead tests that the first two high gate bits
are both zero. The two-bit high gate has rank two on the listed
columns. One quarter of high blocks lose the same single slot,
giving fraction \(\rho=1/32\) and period capacity \(31\cdot2^{23}\).
Use the same prefix count with two linear constraints. The marker
map now has five output bits, with the same conditional proof
applied to its 31 nonzero functionals. The exponent groups
for high functional \(0,1,2,3\) are respectively
\(16,15,13,12,14,13,13\);
\(8,16,11,13,10,12,11,15\);
\(11,15,14,16,15,17,16,16\);
and \(11,15,18,16,13,15,14,18\).
Thus \(\gamma=77495/387420489\), the raw factor is
\(1-\rho+\rho\gamma\), and the unweighted guard divides it by
\(1-\rho\). The canonical right array and bills are identical.
