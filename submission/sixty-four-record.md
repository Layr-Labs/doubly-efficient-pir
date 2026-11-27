# Sixty-four-record coded option

Use $G=\mathbb F_2^3\times\mathbb F_2^3$ with
ordinal $x+8z$ for $(x,z)$ and ordinary binary
order within each three-bit vector. Write
$\chi_u(v)=(-1)^{u\cdot v}$ and
$\varphi(x,z)=(-1)^{x\cdot z}$. Let $J$ exchange
the two three-bit vectors. The Walsh transform on
$G$ is unnormalized, with inverse divided by $64$.
We work over any odd residue ring below.

Define $A$ on the eight three-bit vectors by the
values $(0,1,3,6,7,4,5,2)$ in ordinal order.
They satisfy
\[
 (z+w)\cdot(A(z)+A(w))=1\qquad (z\ne w).
\]
This fixed table may be checked in 28 pairs by
three-bit inner products. Equivalently its output
bits from low to high, with input bits $a,b,c$
from low to high, are $a+b+c+bc$, $b+c+ac$,
and $c+ab$ over $\mathbb F_2$.
Let $S=\{(A(z),z):z\in\mathbb F_2^3\}$ and
$q=4\mathbf1_S$ in the ring.

The normalized Fourier conjugation of multiplication
by $\varphi$ is the operator $K$ with kernel
$\varphi(u+v)/8$. Indeed summing the three bits of the
second vector first gives $\widehat\varphi=8\varphi$.
Partial Walsh transformation in the first vector
writes this action as
\[
          \widetilde{Kq}(c,z)=\widetilde q(c,z+c).
\]
To verify the identity, sum the factor
$(-1)^{x\cdot(c+z+w)}$ over $x$; only $w=z+c$
survives and its factor of eight cancels the kernel
denominator. Now $\widetilde q(c,z)=4(-1)^{c\cdot A(z)}$.
At $c=0$ the two terms $\widetilde q$ and
$\widetilde{Kq}$ sum to eight. At $c\ne0$ their signs
are opposite by the table property. Thus $q+Kq$ is
the all-one vector. By Walsh inversion, the inverse
transform $f$ of $q$ satisfies
\[
                    f(v)+\varphi(v)f(v)=\mathbf1_{v=0}.
\]

## Query and state for the coded digits

Let the ordinary part be 64 digits $D_i$ of width $b$,
in the indicated ordinal order, with each digit least
significant bit first. Use modulus $Q=2^b+1$.
Role zero stores a representation of
$F=\widehat D$; role one stores a representation
of $G_1=\widehat{\varphi D}$. Each representation
uses the same public format below. To retrieve $D_i$,
take $r$ uniform in $G$ and use the query masks $r$
and $r+Ji$. The answer arrays return the coefficients
on $r+S$ and $r+Ji+S$ respectively. The labels and
order are specified below. Multiplying the displayed
point identity translated by $i$ by $D_v\chi_r(v)$
and summing gives
\[
 D_i=\frac{\chi_r(i)}{16}
       \left(\sum_{s\in S}\chi_s(i) F_{r+s}
       +\varphi(i)\sum_{s\in S}\chi_s(i)G_{1,r+Ji+s}\right).
\]
Here $\varphi(v+i)=\varphi(v)\varphi(i)\chi_{Ji}(v)$
and $4/64=1/16$, so division is valid in the odd ring.
Extract the requested bit of the canonical digit.

## Public layout, exact state and reply certificate

For a canonical candidate write $h=0$ and
$J_h=64$. Each spectrum has 64 fields of $b+1$ bits,
and the selected eight fields form a reply of
$P_h=8(b+1)$ bits on each role.

Additionally try every $1\le h\le6$. Frequency
blocks of $2^h$ entries are consecutive in ordinal
order. For $1\le h\le5$, choose the least missing
residue from $[0,2^h]$ in each block and store it in
$d_h=h+1$ bits. Put $J_h=d_h 2^{6-h}$.
Require $b\ge h$ so the choice exists in the ring.

At $h=6$ there is one block. Use instead the
64 candidates $-1-t,-1+t$ for $1\le t\le32$,
reduced modulo $Q$, in the displayed order for
increasing $t$. They are distinct because
$Q=2^b+1\ge65$. Their sum is $-64$ in the ring.
For either stored spectrum, summing all its
coefficients gives $64D_0$, since the constant
phase is one at the zero ordinal. Because
$0\le D_0<2^b$, this sum differs from $-64$
in the odd ring. Thus the 64 coefficients cannot
contain all 64 candidates. Store the index of the
first omitted one in $d_6=J_6=6$ bits.

In every block store the ranked coefficients using
the usual deletion coding. The 64 fields occupy
$b$ bits each, followed by the label array. For
$h\le3$ all eight graph points have different block
ordinals because their $z$ bits are different.
For $h\ge3$ the block ordinal is the high $6-h$
bits of $z$, and all these ordinals are used equally.
Both facts are preserved by shifting the graph.
There are $B_h=2^{\min(3,6-h)}$ occupied blocks
and each contains $g_h=8/B_h$ selected fields.

Within each occupied block the server reads the
label and the $g_h$ selected fields once. Send
their $b$-bit ranks in increasing frequency order.
Separately order those ranks by increasing
value, breaking ties by the frequency order.
The positions needing a unit increment in the
deletion inverse form a final interval in this
order, including either all or none. Send the
size of that interval in
$e_h=\lceil\log_2(g_h+1)\rceil$ bits. The client
recomputes the same order and increments those
ranks to recover the canonical residues. Use
increasing block order. Let the bit probes and
reply bits per role be $P_h$ and $R_h$. Thus
\[
 P_h=8b+d_hB_h,\qquad R_h=8b+e_hB_h.
\]
For $h=0$ set $R_0=P_0$; canonical fields
need no label or reordering.

For each trial put $b=\lfloor(n-2J_h)/64\rfloor$,
require $b\ge\max(1,h)$, and put
$s_f=n-2J_h-64b$. The first $J_h$ input bits are
literal on role zero and the next $J_h$ on role one.
The ordinary digits follow these. If $s_f<12$,
use a literal suffix, stored on role zero and returned
in full. Otherwise use the
four-record branch in four-record.md with no
additional upload. For $s_f\ge12$, it has at most
$s_f$ probes and at most $s_f$ reply bits, so it
is never worse than a literal suffix in either
quantity. Write $T_f$ and $D_f$ for the suffix
probes and reply bits, respectively. The role-zero
suffix state has exactly $s_f$ bits in either case.
The role-one suffix state has at most $s_f$ bits.
Both full states meet $S_0=n$, $S_1\le n$ since each
ordinary state has $64b+J_h$ bits and each role has
$J_h$ literal prefix bits. Concatenate each role's
ordinary representation, its prefix and its suffix
state. Replies put ordinary fields first, then
prefix and assigned suffix fields.

For a suffix four-record target use a six-bit
shift whose low two bits are the four-record digit
ordinal and whose other bits are zero. For an
ordinary large-part target use shift $Ji$ as above.
For a literal target use shift zero. Send the uniform
word $r$ and that word plus the selected shift.
Each four-record suffix procedure takes the low
two bits of its received mask. The unneeded ordinary
or suffix replies are ignored. This gives the required
correct masks on the target component and uniform
marginals over full six-bit words for all targets.
The states and all visible computations are fixed
deterministic functions of the database and one
received word, so complete-view privacy follows.

The probe and communication bounds for a trial are
\[
 T_{64}=2P_h+2J_h+T_f,\qquad
 C_{64}=2R_h+2J_h+D_f+12.
\]
The twelve bits are both uploads. Use their maximum
as the common certificate $W_{64}$. Select the
smallest available trial, breaking ties by increasing
$h$. These trials have linear certificates at large
$n$ because $h\le6$ and $b=(n-O(1))/64$. The
sublinear main palette therefore still wins eventually.

For $n=1024$ and $4096$, use $h=6$,
$J_h=6$, and $s_f=52$. The suffix uses four
digits of width twelve, $T_f=32$ and $D_f=30$.
The respective ordinary widths are 15 and 63.
With $P_h=8b+6$ and $R_h=8b+4$, the
trial counts are $(T_{64},C_{64})=(296,302)$
and $(1064,1070)$. At $n=10000$ the
same $h$ has $b=156$ and literal $s_f=4$,
giving $(T_{64},C_{64})=(2524,2532)$.
In each case the selected overall protocol has
no larger common certificate.

Relative to the preceding six-bit-label layout,
each ordinary state and its reply costs remain the
same. The suffix keeps the old probe count and
saves two reply bits whenever $s_f\ge12$. This
includes $s_f=12,13,14,15$, when the preceding
literal tie policy needed no role-one suffix state,
and the new layout has a role-one suffix state of
$s_f-(s_f\bmod4)$ bits. The full role states retain
the same cap of $n$ bits.

For comparison with the earlier seven-bit-label
layout, the ordinary probes and state sizes are
unchanged for $h\le5$ and the ordinary replies
have equal or smaller length. At $h=6$ that layout used $J_h=7$.
If $b$ is unchanged, the suffix has two more bits
and its probe and reply counts increase by at most
two against the old suffix reply bill. The literal and
earlier four-record probe counts each increase by
at most one per bit, including the switch when the
four-record option first becomes available.
If $b$ increases by one, the old suffix of 62 or
63 bits costs at least 36 bits and is replaced by
a suffix of zero or one bit. The ordinary width
increase costs sixteen across both roles.
Both comparisons preserve the common certificate.

Preprocessing reads the original digits and applies
two fixed-size Walsh transforms, with the signed
multiplications and modular arithmetic charged.
Label selection examines at most 64 candidates
and 64 fields in a block, and uses exact ranking.
Only the winning layout is constructed. All state
addresses have $O(\ell)$ bits, and field addresses
come from fixed-range ordinals and widths.
The six-dimensional query and all related ordering
are finite operations on public sizes. Even charging
$O(\ell)$ per bit access and arithmetic bit gives
$O(n\ell)$ setup and both online work bounds for
this branch, including the suffix and modulo
division by sixteen via four halvings. It is
selected only at finite lengths, preserving all
eventual joint envelopes of the complete selector.

## Two small packed-label choices

Also try the stored label groups and reply threshold
packets of tensor-cancellation.md on this single graph
factor. The mask dimensions remain six and the eight
selected original frequencies are unchanged. The first
extra trial fixes $h=4,g=4$ and uses the rank-two high
forms with coefficient masks $(9,2)$ in the original
six coordinates. Use any fixed completion to a basis,
such as the first possible unit forms in increasing
order, for the four low bits. Reindex the frequencies
as in tensor-cancellation.md while keeping the first
digit and both masks in the original coordinates.
Under these two high forms the graph has three
occupied blocks with counts 2, 2 and 4. Indeed
applying the forms to the eight listed graph points
gives those three multiplicities directly. Pack all
four omission labels in one 17-bit group. Its exact
state overhead per role and label probes are both 17.
The reply threshold product is $3\cdot3\cdot5=45$,
so six bits suffice per role.

The second extra trial takes $h=5,g=2$ in the
original frequency order. Both blocks are occupied
with four selected fields each. Both omitted labels
fit in an 11-bit group, giving that exact state
overhead and probe charge on each role. Their
threshold product is $5^2=25$, giving five reply
bits per role. Both trials satisfy the same
guard $b\ge h$ and compute digit width and suffix
from their actual label group size. Use the same
literal and four-record suffix rules. Reply ranks
retain frequency order under the chosen indexing,
and their mixed-radix threshold packet is decoded
before inverse label deletion. These are fixed
dimensions, so charging maps, group reads,
threshold buffers and full addresses leaves the
original setup and online envelopes. Keep the
original trials before both additions in ties.

At $n=290$ the first trial uses $b=4$ and empty
suffix, giving both states $n$ and
$(T,C)=(2(32+17+17),2(32+6+17+6))=(132,122)$.
The previous $h=4$ label layout needs 40 total
literal prefix bits for four-bit digits and cannot
fit at this length. At $n=342$ the second new
trial uses $b=5$ and empty suffix. Both states
equal $n$ and the pair is
$(T,C)=(2(40+11+11),2(40+5+11+6))=(124,124)$.
The previous $h=5$ label layout needs 24 literal
prefix bits for these five-bit digits.
