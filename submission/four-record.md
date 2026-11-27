# Four-record coded option

For each $n\ge12$ a different finite candidate is available.
Put $b=\lfloor(n-8)/4\rfloor\ge1$ and $s_f=n-8-4b$.
Store the first four database bits literally on role zero,
the next four literally on role one, and the final $s_f$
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
Role zero stores the four canonical $R_x$ values with
$b+1$ bits each, followed by its literal bits in the
specified order. Role one similarly stores the four
$F_a$ values followed by its own four literal bits.
Hence $S_0=4(b+1)+4+s_f=n$ and
$S_1=4(b+1)+4=n-s_f\le n$.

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
literal bits. Both replies use the fixed field lengths.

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

This option has exact total probe count
$2(b+1)+8+s_f$, and its total communication adds
the two two-bit queries. Use its latter count as the
common public certificate
\[
 W_{\rm four}=2b+14+s_f.
\]
For example it is 42 at $n=64$, 74 at $n=128$ and
138 at $n=256$, with both server states exactly $n$
at those lengths. The option is omitted at $n<12$.
Its certificate is $\Omega(n)$, so the asymptotic
main plan eventually has the smaller certificate.
The former candidates remain available.

For deterministic preprocessing, read the four input
digits and the literal intervals, form both four-point
transforms by their fixed signed sums, and write the
eight fixed-width fields. Modulo the odd $Q$ a
canonical residue can be divided by two by adding $Q$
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
