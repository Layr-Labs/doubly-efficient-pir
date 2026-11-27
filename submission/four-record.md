# Four-record coded option

For $n\ge12$, put $b=\lfloor(n-4)/4\rfloor$, $s_f=n-4-4b$.
Store first two bits and final $s_f$ bits on zero, next two
bits on one. Interpret the intermediate $4b$ bits as four
$b$-bit digits $D_i$ in binary ordinal order, low bit first,
on the binary square. Over $\mathbb Z/Q\mathbb Z$, $Q=2^b+1$,
write $\chi_a(i)=(-1)^{a\cdot i}$, $\varphi(a)=(-1)^{a_0a_1}$,
and use
\[
 F_a=\sum_i\chi_a(i)D_i,\qquad
 R_x=\tfrac14\sum_a\chi_a(x)\varphi(a)F_a.
\]
Role one omits the first absent member of $(-2,0,-3,1)$
modulo $Q$ from $F$. These four distinct residues sum to
$-4$, whereas $\sum_aF_a=4D_0$ and $D_0\ne-1$.
Role zero uses $(0,1,-1,-2)$ for $R$. The chirped transform
from $D$ to $R$ is its own inverse since $\varphi^2=1$.
Inverse rows translate $(1,1,1,-1)/2$. If all four
candidates occur, their sum is $-2$ and the inverse row
with negative entry at the zero residue gives digit $-1$,
impossible. Store four $b$-bit deletion ranks in order
($v$ below the omission, $v-1$ above), its two-bit ordinal
then the designated literals. States are $n,n-s_f$.

For a digit target keep its bit offset and choose its
digit index $i$, otherwise use $i=0$. Upload uniform
$x$ to zero and $y=i+x$ to one. Zero reads $R_x$.
The signs $\chi_y(a)\varphi(a)$ have product $-1$, hence
majority $\sigma_y$ at three positions and one exception
$a_y$. One reads $F_{a_y}$. Each role reads the rank and
label once, increments the rank if at least the omitted
value, and sends the canonical $b+1$-bit residue followed
by its literals. Walsh inversion gives
\[
 D_i=\tfrac14\sum_a\chi_x(a)\chi_y(a)F_a
     =\sigma_y R_x+\tfrac12\chi_{a_y}(i)F_{a_y}\pmod Q.
\]
Outside $a_y$ the signs agree after applying $\sigma_y$,
and their difference at $a_y$ is $2\chi_y(a_y)$.
Reduce canonically and extract the chosen bit, or use
the returned literal. Uniform local masks and deterministic
local execution give identical complete views for all targets.

The bills are $T=2b+8+s_f$, reply bits $2b+6+s_f$, and
$C=W=2b+10+s_f$ including four upload bits.
At $n=64,128,256$, $W=40,72,136$ and $T=38,70,134$.
Canonical storage with funded extra bits gives equal probes
and two more reply bits. This $\Omega(n)$ certificate
eventually loses to the main layout.

Read the input, form the constant-size signed sums, find
labels in at most 16 comparisons per role and write ranks,
labels and literals. Divide by two modulo $Q$ by adding $Q$
to an odd residue then shifting, twice for division by four.
Ranks, comparisons, sums and normalizations cost $O(b)$
before addresses. Fixed small-index additions and strides
form $O(\ell)$-bit addresses. Charging each addressed bit
gives $O(n\ell)$ setup and online work per participant.
Guard and certificate computation cost $\operatorname{poly}(\ell)$.
The main layout's eventual selection gives the joint
asymptotic envelopes.
