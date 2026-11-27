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

## Four ternary factors over the four-element field

At $162\le n\le256$ use $81=3^4$ two-bit digits over
$\mathbb F_4=\mathbb F_2[\omega]/(\omega^2+\omega+1)$
(encode $1,\omega$ as the two basis bits).
On each three-coordinate factor let columns $A_x,B_y$ be
the cyclic left rotations by $x,y$ of $(1,1,\omega)$
and $(1,\omega^2,1)$. For $i=x+y\bmod3$,
$A^{-1}e_i,B^{-1}e_i$ are left rotations by $i$ of
$(1,1,\omega^2),(1,\omega,1)$ respectively. Their
selected entries satisfy the nine identities
\[
e_i=\omega (A^{-1}e_i)_x A_x+
      \omega^2(B^{-1}e_i)_y B_y.
\]
These follow by multiplying the three-entry vectors.
Hence each role's normalized selected multiplier is
$\omega$ or $\omega^2$, and every other is zero.

Store the four tensor-axis transforms with rows $A_x^t$
or $B_y^t$, two bits per coefficient, in base-three
ordinal order. Interpolate a multilinear polynomial $P$
on $\{0,\omega\}^4$ with value $\omega$ on zero hits,
$\omega^2$ on at least three hits, and 0 otherwise.
For the complementary polynomial $1-P(1-z)$ on
$\{0,\omega^2\}^4$, apply
$K^{\otimes4}$ then subtract from one, where
$K=((\omega,\omega^2),(0,1))$. Its product on the five
hit counts is $(1,1,1,\omega^2,\omega^2)$, so the
complement is $\omega$ at three or four hits, zero else.
Substitute the local selected contribution in place of
each variable and the target functional for its unit.
Since the local contributions add to the target, the
two multilinear expansions add to the target tensor.
The client multiplies each selected word by its polynomial
value times the four corresponding inverse entries,
adds and extracts the target bit. Role zero selects
$2^4+4\cdot2+1=25$ words, role one nine
(words within one mismatch of its center).

### Exact bounded random masks and bills

Let $g$ send radix-three digits $a_j$ of an ordinal to
$(a_j-a_{j+1})\bmod3$, with high extra digit zero.
It is bijective by cumulative addition. Consecutive
ordinals cyclically change exactly one $g$ coordinate,
since a carry adds one mod three to a low prefix.
Draw 14 fair bits, grouping their 16384 outcomes
in order with counts $c_j=203$ for $j<22$, 202 otherwise.
Send the first group ordinal $j$ to zero, whose local
mask is $-g(j)$. Desired role-one mask is $i+g(j)$.
Let its ordinal under $g$ be $y$ and let $d_y$ be the
resulting counts (permutation of $c$). Set
$f_k=81+\sum_{l\le k}(c_l-d_l)$. Then
$0\le f_k\le162\le c_k$ and $f_{80}=f_{-1}=81$.
In the incoming group for $y$, send label $y$ for the
first $c_y-f_y$ outcomes, otherwise label $y-1$ cyclic.
Since $d_y=c_y-f_y+f_{y-1}$, label $k$ occurs
$c_k-f_k$ times from desired $k$ and $f_k$ from
desired $k+1$, for $c_k$ in total. The client knows $y$.
Label $k$ returns the union for centers $g(k),g(k+1)$,
in increasing key order. Off their differing coordinate,
there are three keys with no other mismatch and
$3\cdot2\cdot2=12$ with one other mismatch, for 15 total.
The client uses the intended subset. Exact marginals and
deterministic local views give perfect privacy.

Use a $t=n-162$ suffix, literal on zero for $t<12$,
four-record otherwise. Always answer both parts.
For coded suffixes append independently shared two-bit
masks (zero difference for head targets). Use $i=0$
for suffix targets. The states are $n,\le n$.
With suffix probes $T_s$, replies $D_s$, and uploads
$C_s^{\rm up}=0,4$ respectively, the full bills are
$T=80+T_s$, $C=94+D_s+C_s^{\rm up}$.
Charge transforms, ordinal loops, fair bits and addresses,
all on bounded dimensions. The branch is finite.
