# A coded option on 1024 digits

Combine one sixty-four-coordinate transform and two
four-coordinate transforms by a three-factor tensor
identity. This option uses the linear transforms of
sixty-four-record.md and four-record.md on ordinary
digits. Inside the tensor the local factors
consist of the transform matrices alone. The
following layout packs the entire tensor spectrum.

## Local linear functionals and the tensor identity

Work over $\mathbb Z/(2^b+1)\mathbb Z$. Each local
transform is an invertible linear map on its four or
sixty-four inputs. For a given local target and
admissible pair of masks, write $E_j$ for its target
coordinate functional, and write $A_j,B_j$ for
the two linear functional contributions, including
the signs and powers of two in the local recovery
formula. Then $A_j+B_j=E_j$. Each contribution in
its role's transformed coordinates is supported on
one selected position for a four-coordinate factor
and eight selected positions for the sixty-four
factor. Both roles can determine their own selected
positions from their own mask. The client knows
both masks and all three target coordinates and can
calculate these coefficients. It can also expand
$E_j$ in either role's coordinate system by the
corresponding inverse local transform.

For three triples $(A_j,B_j,E_j)$ define
\[
 \begin{split}
 M(A,E)={}&A_1\otimes A_2\otimes E_3
          +A_1\otimes E_2\otimes A_3
          +E_1\otimes A_2\otimes A_3\\
         &-2A_1\otimes A_2\otimes A_3,
 \end{split}
\]
and $M(B,E)$ by replacing each $A_j$ with $B_j$.
Substituting $E_j=A_j+B_j$, the expansion of
$M(A,E)$ has exactly the terms with at least two
$A$ factors, including the all-$A$ term once.
$M(B,E)$ has the remaining terms. Therefore their
sum is $E_1\otimes E_2\otimes E_3$, the desired
coordinate functional on the tensor.

The role-zero state is the tensor product of its
three local transforms applied to the input digits.
The role-one state uses that role's own local
transforms. For role zero take the expansion of
$M(A,E)$ in its tensor coordinates, and for role
one take $M(B,E)$ in its tensor coordinates.
Every term in the corresponding expansion is
supported on positions that are local selections
in at least two factors. This selector requires
only the three local masks of the respective role.
There are exactly 112 positions per role. There
are eight selected positions in the large factor,
each of which combines with seven four-by-four
positions with at least one selected coordinate.
The 56 unselected large positions each combine
with the single small pair with both selected.
Returning all 112 coefficients lets the client
evaluate both functionals and add them. Reduce
the recovered digit to its canonical value and
extract the requested bit.

## State, queries and reply bills

Try all three orders of the factor widths $(6,2,2)$,
with the first factor occupying the lowest address
bits. The $1024$ ordinary digits are in increasing
ordinal order, with least significant digit bit first.
For each factor ordering the support is a bitwise
translate of a public reference support. In a
four-coordinate factor the selected singleton is
a translate of zero, and in the sixty-four factor
the selected eight-point set is a translate of its
fixed graph. Occupancy sizes of consecutive
blocks of length $2^h$ therefore stay unchanged
under the shifts, even though the occupied block
ordinals and field ordinals can change.

For a canonical trial use $h=0$, $J_h=1024$,
and $P_h=R_h=112(b+1)$, where $P_h,R_h$ are
ordinary probes and reply bits per role. This
stores the ordinary canonical coefficients with
$b+1$ bits each and returns the selected fields
in increasing frequency order. For a ranked trial take
$1\le h\le10$, $J_h=(h+1)2^{10-h}$, and require
$b\ge h$. Each block's header is a missing
residue chosen as the least absent value from
$[0,2^h]$, stored with $h+1$ bits, following all
the coefficient fields. All ranks fit in $b$
bits. Let $g_1,\ldots,g_B$ be the occupied block
sizes in the public reference support, computed
by checking the 1024 words. Only the multiset
of positive sizes is used for the budget.
Each role probes its $112$ rank fields and all
$B$ occupied labels. As in sixty-four-record.md,
send the ranks in increasing frequency order
within each occupied block, followed by the
count needing an increment in sorted rank order,
breaking rank ties by frequency. Use increasing
block order. Thus
\[
 P_h=112b+(h+1)B,\qquad
 R_h=112b+\sum_{j=1}^{B}\lceil\log_2(g_j+1)\rceil.
\]
The inverse deletion and the sort at the client
give all canonical field values.

Use $b=\lfloor(n-2J_h)/1024\rfloor$ and require
$b\ge\max(1,h)$. The first $J_h$ input bits are
literal on role zero and the next $J_h$ literal
on role one. They precede the ordinary digits in
the input, and follow the ordinary state or reply
on each role. The trailing $s=n-2J_h-1024b$
input bits are a suffix. Try a literal suffix
on role zero, the four-record option if available,
and every available sixty-four-record trial on the
suffix. The suffix state is appended to each role.
For every suffix choice, its role-zero state has
exactly $s$ bits and its role-one state has at most
$s$ bits. The full states have $S_0=n$
and $S_1\le n$ because each ordinary state uses
$1024b+J_h$ bits and each role holds $J_h$ prefix bits.

Let $r$ be uniform in ten bits and send $r$ and
$r+\Delta$ to the roles. For an ordinary target,
$\Delta$ is the concatenation of the local shifts
for its three target coordinates. In a four factor
that shift is the target coordinate, and in the
sixty-four factor it is the target coordinate with
the two halves exchanged. Each factor's local
mask is the corresponding part of the received
ten bits. For a suffix target embed its shift in
the low two or six bits as required by its option,
and put the other bits at zero. This includes a
nested four-record suffix inside the sixty-four
option. For a literal prefix target, or where the
suffix option would use zero shift, take zero.
A suffix four- or sixty-four-record branch consumes
only the low two or six bits of its role's received
mask. Its reply follows the ordinary reply and
literal prefix. The client uses the component
containing its target. The two received masks are
separately uniform on all ten-bit words, and for
each fixed database every server operation is
deterministic given its own received word. This
gives complete-view privacy for each target.

If the suffix costs $T_s$ probes and $D_s$ reply
bits with its uploads omitted, the common
certificate for the trial is
\[
 W_{1024}=\max(2P_h+2J_h+T_s,\ 2R_h+2J_h+D_s+20).
\]
Both queries are included in the twenty bits.
Choose the smallest such maximum, with ties to
lexicographic factor order, then increasing $h$,
then the literal, four-record and sixty-four
suffix choices in their stated order.

For $n=10000$ take factor widths $(2,2,6)$ and
$h=9$. Each of the two blocks contains 56 selected
coefficients. Here $b=9$, $J_h=20$ and $s=744$.
The suffix uses the sixty-four trial $h=6$,
with width eleven, prefix twelve bits in total
and a four-record suffix of 28 bits. It has
$T_s=220,D_s=214$. This gives 2316 probes and
2314 communication bits, hence a common
certificate of 2316. At $n=16384$ use the same
factor order and $h=10$, with $b=15,J_h=11$
and $s=1002$. The sixty-four suffix at $h=6$
has $T_s=286,D_s=280$. There are 112 fields
in the occupied ordinary block, giving 3690
probes and 3696 communication bits.

## Charged algorithms and eventual selection

All tensor dimensions, support and layout trials
are bounded by absolute constants. Public count
and address arithmetic uses $O(\operatorname{poly}(\ell))$
work as in the other fixed-size options. Setup
applies the three constant-size transforms along
their axes. Each linear map has fixed dyadic
rational entries, evaluated over the odd ring.
Likewise the client can form every coefficient
of the two reconstruction functionals by fixed
signed sums and products of fixed dyadic
rational numbers determined from the masks
and target. Application to a variable $b$-bit
coefficient uses a fixed number of additions,
subtractions, and modular halvings. It takes
$O(b+1)$ elementary arithmetic bits, with no
multiplication of two variable $b$-bit values.
The bounded sorts and label selection take a
fixed number of such comparisons per field.
Charging full addresses gives $O(n\ell)$ for setup
and each online participant in this fixed-size
option, including the suffix. The winning
ordinary certificate is linear at large $n$,
since $b=(n-O(1))/1024$ and all other layout
sizes are bounded. It eventually exceeds the
sublinear main palette certificate.
