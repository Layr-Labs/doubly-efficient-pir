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

Additionally try every $1\le h\le6$, where
$J_h=(h+1)2^{6-h}$. Frequency blocks of $2^h$ entries
are consecutive in ordinal order. In each block
choose the least missing residue from $[0,2^h]$,
store it in $h+1$ bits, and store the 64 ranked
coefficients in $b$ bits each using the usual
deletion coding. Require $b\ge h$ so this choice
is inside $[0,2^b]$. The label array immediately
follows the coefficient fields. The server returns
one label per occupied block, then the selected
ranked fields for that block in increasing frequency
order. Use increasing block order. The client
recomputes the order and applies the deletion
inverse. For $h\le3$ all eight graph points have
different block ordinals because their $z$ bits
are different. For $h\ge3$ the block ordinal is
the high $6-h$ bits of $z$, all used. Either fact
is preserved by shifting the graph by a query.
The exact spectral reply per role then has
\[
                 P_h=8b+(h+1)2^{\min(3,6-h)}
\]
bits. The server reads exactly these fields and
labels once.

For each trial put $b=\lfloor(n-2J_h)/64\rfloor$,
require $b\ge\max(1,h)$, and put
$s_f=n-2J_h-64b$. The first $J_h$ input bits are
literal on role zero and the next $J_h$ on role one.
The ordinary digits follow these. Use either a
literal suffix of $s_f$ bits, stored on role zero and
returned in full, or the four-record branch in
four-record.md when available on that suffix.
Use the smaller suffix reply length $L_f$,
ties to the literal suffix. This compares the
four-record probe count with $s_f$ because the
suffix has no separate upload. The role-zero suffix
state has exactly $s_f$ bits in either case.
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

The integer certificate for a trial is
\[
                     W_{64}=2P_h+2J_h+L_f+12.
\]
The twelve bits are both uploads. The probe count
excludes them. Select the smallest available trial,
breaking ties by increasing $h$. These trials have
linear certificates at large $n$ because $h\le6$
and $b=(n-O(1))/64$. The sublinear main palette
therefore still wins eventually. For example when
$n=1024$ the trial $h=6$ has $J_h=7$, $b=15$,
and $s_f=50$. The four-record suffix has length
$L_f=32$ bits of replies, giving $W_{64}=312$.
When $n=4096$ the same trial has $b=63$ and
$s_f=50$, giving $W_{64}=1080$. Both role states
are at most $n$ bits in each case.

Preprocessing reads the original digits and applies
two fixed-size Walsh transforms, with the signed
multiplications and modular arithmetic charged.
Label selection examines at most 65 candidates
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
