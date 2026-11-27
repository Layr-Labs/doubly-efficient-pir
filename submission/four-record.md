# Four-record coded option

For each $n\ge12$ a different finite candidate is available.
Put $b=\lfloor(n-4)/4\rfloor\ge2$ and $s_f=n-4-4b$.
Store the first two database bits literally on role zero,
the next two literally on role one, and the final $s_f$
bits literally on role zero. The middle $4b$ bits are four
$b$-bit digits $D_i$ in their original order, indexed by
$i\in\mathbb F_2^2$ in binary ordinal order, with the least
significant bit of a digit first. Work in
$\mathbb Z/Q\mathbb Z$ with $Q=2^b+1$. Write
$\chi_a(i)=(-1)^{a\cdot i}$ and
$\varphi(a)=(-1)^{a_0a_1}$ on this binary square.
Use the four-element Walsh transform
\[
 F_a=\sum_i\chi_a(i)D_i,
 \qquad
 R_x=\frac14\sum_a\chi_a(x)\varphi(a)F_a.
\]
Each role uses four fields of $b$ bits and a two-bit
missing-residue label. For role one, take the ordered
candidate list $-2,0,-3,1$ reduced modulo $Q$.
Its four entries are distinct for $Q\ge5$ and sum
to $-4$. Since $\sum_a F_a=4D_0$ and $D_0\ne -1$
in this odd ring, the list cannot all occur in $F$.

For role zero, use the ordered candidate list
$0,1,-1,-2$ modulo $Q$. The inverse from $R$ to
$D$ is the same signed transform used from $D$ to
$R$, since $\varphi^2=1$. Its rows are translates
of $(1,1,1,-1)/2$. If all four candidates occurred
in $R$, their sum would be $-2$. Take the inverse
row with its negative entry at the zero residue.
It would yield the forbidden digit $-1$. Thus there
is a missing candidate for each role.

Each role stores the index of its first absent
candidate. Store the four coefficients in ordinary
order in deletion ranks, followed by the label,
then the specified literal bits in their order.
For a residue $v$ with omitted label value $a$,
its rank is $v$ when $v<a$ and $v-1$ when $v>a$.
Hence $S_0=4b+2+2+s_f=n$ and
$S_1=4b+2+2=n-s_f\le n$.

For an ordinary target the client retains its digit bit
position and sets $i$ to the digit's index. For a literal
target set $i=0$. Sample $x$ uniformly from the binary
square and send $x$ to role zero and $y=i+x$ to role one.
Role zero returns $R_x$ and its literal bits. Role one
can compute the four signs $\chi_y(a)\varphi(a)$. They
have a unique majority sign $\sigma_y$ at three indices
and its opposite at one index $a_y$. Indeed their
product is minus one, so the number of negative signs
is one or three. Role one returns $F_{a_y}$ and its
literal bits. To send each selected coefficient
the role reads its rank and the two-bit label once,
and converts the rank back to the canonical residue
by incrementing it exactly when it is at least the
missing value. Send the canonical residue in $b+1$
bits, followed by the literal bits.

For the ordinary target, Walsh inversion and the one
exception give
\[
 \begin{split}
 D_i&=\frac14\sum_a\chi_x(a)\chi_y(a)F_a\\
    &=\sigma_y R_x+\frac12\chi_{a_y}(i)F_{a_y}
                              \pmod{Q}.
 \end{split}
\]
On $a\ne a_y$, $\chi_y(a)=\sigma_y\varphi(a)$,
and at $a_y$ the difference of those two signs is
$2\chi_y(a_y)$. This proves the formula. Reduce to
the canonical residue and return the requested bit of
that digit. Literal targets use their corresponding
returned bit directly. The independent-of-target
uniform marginal distribution of each mask and its
role's deterministic local algorithm give the identical
complete view on every requested index.

The exact probe count is $T_{\rm four}=2b+8+s_f$.
The replies use $D_{\rm four}=2b+6+s_f$ bits, and
total communication adds four query bits. Thus the
public certificate is $W_{\rm four}=2b+10+s_f$.
At $n=64,128,256$ this gives common certificates
40, 72 and 136, and respective probe counts 38, 70
and 134. The option is omitted at $n<12$.
Compared with storing canonical coefficients, the
two shorter prefixes fund one extra bit per digit;
the probe count stays equal and the replies save
two bits. The certificate is $\Omega(n)$, so the
asymptotic main plan eventually wins.

For deterministic preprocessing, read the four input
digits and the literal intervals, form both four-point
transforms by their fixed signed sums, and write the
eight ranked fields and the two labels. The two missing
labels each require at most sixteen fixed-width
comparisons. Modulo the odd $Q$ a canonical residue
can be divided by two by adding $Q$
when it is odd and shifting right. Division by four
uses two such operations. Fixed-width sums, subtraction,
sign changes and normalization use $O(b)$ elementary
bit operations before address charges. The actual bit
addresses in these arrays have $O(\ell)$ bits and are
formed by fixed small-index additions and stride
multiplications. Even charging $O(\ell)$ per addressed
bit gives $O(n\ell)$ setup and the same upper bound
for each participant's online work in this option.
Its branch does not require any of the ordinary
component code or palette parameters after selection.
The public partition and certificate check require
only polynomial work in $\ell$. Eventual main-plan
selection gives all six stated asymptotic envelopes
for the complete selector.
