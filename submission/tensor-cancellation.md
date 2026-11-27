# Exact cancellations in the mixed finite tensors

Add two finite candidates, each with one sixty-four-input
graph factor and either three or four four-input factors.
They use the mixed tensor identity of multi-factor-tensor.md,
with an exact calculation of its sufficient selector. The new four-input
factors below use ordinary Walsh transforms with a chirp on
one role. In particular the full selected spectra of the new
tensor have a missing-label property on both roles.

## Local ratios and masked selectors

For a four-input factor use $G=\mathbb F_2\times\mathbb F_2$,
$\phi(x,z)=(-1)^{xz}$, and the bit swap $J$.
Its unnormalized Walsh transform satisfies
$\widehat\phi=2\phi$ by summing over $z$ first.
Let $K$ be Walsh conjugation of multiplication by $\phi$.
Then $K(2\delta_0)=\phi$. Thus
\[
            (1-\phi)+K(2\delta_0)=1
\]
as functions on the four frequencies. This is the
chirp recovery of asymmetric-sixteen.md at this smaller
dimension, with first support consisting solely of binary
ordinal 3 and second support solely of ordinal 0.
Role zero stores $\widehat D$, and role one stores
$\widehat{\phi D}$. Use masks $r$ and $r+Ji$ for digit
target $i$. The selected frequencies are $r+3$ on
role zero and $r+Ji$ on role one.

Denote the two local contributions by $A_j,B_j$ and
the target functional by $E_j$ as in tensor-majority.md.
In either role's basis, every coefficient of $E_j$ is
a sign times the inverse of the factor size: it is
$\chi_s(i)/4$ for role zero and
$\phi(i)\chi_s(i)/4$ for role one at frequency $s$.
The coefficient of that role's own contribution is
twice the coefficient of $E_j$ at its selected position,
and zero elsewhere. This follows by the inverse Walsh
derivation of asymmetric-sixteen.md with numerator
$1-\phi$ or $2\delta_0$. For the graph factor use
sixty-four-record.md unchanged, including its target
shift and phase. Its contribution has ratio four to
$E_j$ on each of its selected frequencies and zero
elsewhere. These ratios hold over the odd residue ring,
including the target-dependent signs in $E_j$.

## Delete coordinates with zero coefficient

Write $s=3$ or 4 for the number of four-input factors,
and let $L$ be the graph factor. For either role denote
its own contribution by $X_j$ (thus $X_j=A_j$ or $B_j$).
Use
\[
 \left(\bigotimes_{j=1}^s E_j
       -\bigotimes_{j=1}^s(E_j-X_j)\right)\otimes X_L
     +\left(\bigotimes_{j=1}^s X_j\right)\otimes(E_L-X_L).
\]
After $E_j=A_j+B_j$ is expanded, this assigns the
elementary tensor with a graph contribution of the same
role if at least one small factor belongs to that role.
With the opposite graph role it assigns the elementary
tensor if all small factors belong to the role in question.
These alternatives partition elementary tensors between the
two roles for every $s$. Their sum is $\bigotimes_j E_j$.

At a given tensor coordinate the product of the role's
$E_j$ coefficients is a unit. Divide the local polynomial
coefficient by that product. Let $t$ be the number of
selected small factors, and let $u=4$ if the graph
coordinate is selected, $u=0$ otherwise. The normalized
coefficient is then exactly
\[
        (1-(-1)^t)u+2^s\mathbf1_{t=s}(1-u).
\]
In particular if the graph coordinate is absent, send
only when all small coordinates are selected. If the
graph is selected, send only when $t$ is odd or $t=s$.
All excluded coefficients are identically zero over
every allowed odd ring. Each role can determine this
filter solely from its own selected coordinates.

For $s=3$ each selected graph position gives 28
small-coordinate selections: $3\cdot3^2$ with one
small selected and one with all three. Each of the
56 other graph positions gives one. Thus the sufficient selector has
size $280$ instead of 352. For $s=4$ the selected graph
positions each give $4\cdot3^3+4\cdot3+1=121$
small-coordinate selections, and each other graph position
gives one, for $1024$ in total. A selected coefficient can also vanish
after reduction, for example $-48$ at $b=1$. In both cases all such
supports are bitwise translates of the fixed reference
selector using singleton zero and the graph of
sixty-four-record.md. Supplying the entire reduced
selector suffices for exact recovery.

## Stored labels, state, and suffix

Try the factor orders and canonical and ranked formats of
multi-factor-tensor.md with these reduced selectors and
their own transforms. At full block width $h=p$ also try
a shortened $p$-bit label instead of the $p+1$-bit
label. Here $p=2s+6$, so $N=2^p$ ordinary coordinates.
Each local transform is Walsh with a possible chirp
multiplier of value one at coordinate zero. Hence on
both roles the tensor spectrum has full sum $ND_0$.
The $N$ possible labels $-1-t,-1+t$ for
$1\le t\le N/2$ are distinct when $b\ge p$ and
sum to $-N$ modulo $Q=2^b+1$. Since $D_0$ is an
original canonical digit other than $-1$ and $N$
is invertible, they cannot all occur in the spectrum.
Store the first missing candidate's ordinal in $p$ bits
and rank each coefficient by deleting its canonical value.

For any ranked trial write $a$ for the label width and
$J=a2^{p-h}$ for the exact overhead per server. Find
positive block occupancies $(g_1,\ldots,g_B)$ from
the reference support. Their multiset is preserved
under bitwise translation. With $\mathcal L$ the
reduced support size, the per-role ordinary charges are
\[
      P=b\mathcal L+aB,\qquad
      R=b\mathcal L+\sum_{j=1}^B\lceil\log_2(g_j+1)\rceil .
\]
Use exactly the same rank sequence and threshold count
as in multi-factor-tensor.md. The canonical choice has
$J=N$ and $P=R=(b+1)\mathcal L$.
Take $b=\lfloor(n-2J)/N\rfloor$ with
$b\ge\max(1,h)$, where $h=0$ signifies canonical.
Allocate a literal prefix of $J$ bits to each role and
use the prescribed tensor state for the $Nb$ ordinary
bits. The suffix $n-2J-Nb$ can use any available
literal, four-record, sixteen-record, sixty-four-record,
original 1024-record, or multi-factor-tensor.md option.
All its uploads fit in the low bits of the new $p$-bit
words. Both total states stay at most $n$ bits, with
role zero exactly $n$.

Use the concatenated per-factor target shifts for an
ordinary target, the embedded shift for a suffix target,
and zero for literal targets. Each role still receives
an individually uniform $p$-bit word. Its complete view
is a deterministic function of that word and its fixed
state. Sum or select the appropriate client recovery
from the fixed reply positions and the indicated identities.
The masks, concatenations and privacy argument apply
also to the nested suffix options already permitted by
those earlier branches.

The common charge for a trial is
\[
 W=\max(2P+2J+T_s,\ 2R+2J+D_s+2p),
\]
where $T_s,D_s$ are suffix probes and suffix replies
with uploads omitted. Ties use increasing $s$,
lexicographic factor orders, increasing $h$ with
shorter label tried first at full width, and the
listed suffix order including its own local ties.
All sizes of transforms and support lists are constants.
The client uses a constant number of fixed dyadic
sums and products on each set of $b$-bit residues.
Addressed setup, transfers, sorting and all local
online work follow multi-factor-tensor.md and cost
$O(n\ell)$ when these finite branches are used.
Their certificates are linear at large $n$, so the
sublinear main choice eventually wins.

## Explicit finite trials

Put the small factors first in the low bits. With $s=3$
and $h=9$, each of the eight occupied blocks has one
selected graph position and seven other ones, since
the graph projects bijectively onto its three high bits.
Thus each occupancy is $28+7=35$. For $n=40000$,
$b=9,J=80$ and the suffix has 2976 bits. The sixty-four
suffix at $h=6$ has $T_s=776,D_s=770$, giving
$T=6136,C=6090$.

At $n=65536$ use $s=3$, $h=12$ and its shortened label.
There is a single block of 280 selected positions, with
threshold width nine. Take $b=15,J=12$ and suffix 4072.
The sixty-four suffix at $h=6$ has digit width 63 and
a nested four-record suffix of length 28, yielding
$T_s=1052,D_s=1046$. The entire trial has
$T=9500,C=9512$.

At $n=229404$ and $245788$ use $s=4$, $h=14$ and its
shortened label. There is one occupied block of 1024
fields per role, with eleven threshold bits. With $J=14$
and respective digit widths 14 and 15, both suffixes
are empty. The pairs of total probes and communication
are $(28728,28750)$ and $(30776,30798)$ respectively.

## Pack consecutive stored labels and reply thresholds

For the nonshortened ranked format at $1\le h<p$,
divide the $r=2^{p-h}$ consecutive blocks into label
groups of $g$ consecutive blocks, for every power of
two $g\le\min(r,2^{h-1})$. Each label is its ordinary
ordinal in $[0,2^h]$ after selecting the first missing
candidate. Pack each group into a positional integer
of radix $2^h+1$ and store it in exactly $hg+1$ bits.
The least block ordinal within the group is the least
significant digit. This fixed width suffices since
\[
   (2^h+1)^g=2^{hg}(1+2^{-h})^g
      \le 2^{hg}\exp(g2^{-h})<2^{hg+1}.
\]
The group of size one is the original stored representation.
There are $r/g$ groups and
$J_g=(hg+1)r/g$ metadata bits per role.

A role reads one whole group exactly when at least one
of its blocks is occupied, and decodes the labels for the
occupied blocks. Put $K_g$ for the number of such groups
on the reference selector. A shift XOR permutes the groups
and the blocks inside each group, so the count $K_g$ is
independent of the received mask. The ordinary probe bill
per role is $P_g=b\mathcal L+(hg+1)K_g$. Use prefix and
suffix allocation from above with $J_g$ in place of $J$ and
check the same digit width guard. Keep the original full
width options with either $p$ or $p+1$ label bits.

For a given ranked reply, write $g_j$ for the occupancy
of its $j$th occupied block, ordered by block ordinal.
The threshold count for this block ranges from zero to
$g_j$. Instead of rounding each count's bit width
separately, pack the counts in order by the mixed radices
$g_j+1$, first count least significant. Use exactly
$H=\lceil\log_2\prod_j(g_j+1)\rceil$ bits, calculated as
the bit length of $\prod_j(g_j+1)-1$. This is at most the
sum of the separate threshold widths. The client knows
the occupied block ordinals and occupancies from the
public selector and its masks. It decodes all thresholds
and then inverts the ranked frequency fields as before.
The ordinary reply bill per role is $b\mathcal L+H$.
For a full width ranked trial there is one occupied block
and this step uses the previous threshold width.

All persistent label groups are separately addressed and
all of their read bits are charged. The group widths and
threshold packet widths have fixed bounds since these are
finite shapes. Their construction and decoding take fixed
numbers of integer operations on these widths, in addition
to the preceding labeled-field processing. The group trial
therefore retains the preceding charged preprocessing and
online envelopes. Prefix and suffix allocation retains both
state bounds. The roles still use the same masks and the
same frequencies, and both packed output layouts are
deterministic functions of their own mask and state. The
joint comparator includes every earlier trial. To order
the added trials after ties with old trials, use increasing
group sizes for each earlier factor and block order.

With $s=3$, $h=9$ and the small factors first, there are
eight occupied blocks of 35 selected coordinates each.
Taking $g=8$ gives $J_g=73$ and $K_g=1$. The threshold
packet is 42 bits because $2^{41}<36^8\le2^{42}$.
At $n=40000$, use $b=9$. The suffix now has 2990 bits.
Apply the sixty-four-record suffix with $h=6$, digit
width 46 and a nested four-record suffix of length 34.
The latter has $b=7$ and two final literal bits. This gives
suffix probes and replies $(784,778)$, respectively, with
uploads omitted. The entire component has
\[
     T=2(2520+73+73)+784=6116,\qquad
     C=2(2520+42+73+12)+778=6072.
\]
At $n=37010$ the same ordinary shape and $b=9$
fit with an empty suffix, giving $(T,C)=(5332,5294)$.
The earlier ungrouped $h=9$ choice needs 160 literal
prefix bits to fit those nine-bit digits. At this $n$
the packed choice needs 146, satisfying the exact cap.
