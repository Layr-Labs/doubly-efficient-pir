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

Setup uses fixed-size signed sums and at most 16 label comparisons
per role. Divide by two modulo $Q$ by adding $Q$ to an odd residue
and shifting. Arithmetic costs $O(b)$ and addresses cost $O(\ell)$
per addressed bit, giving $O(n\ell)$ setup and online work. Public
guards cost $\operatorname{poly}(\ell)$; the main layout wins eventually.

## Ternary factors over the four-element field

The four-factor head uses $81=3^4$ two-bit digits over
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

Store the axis transforms with rows $A_x^t$ or $B_y^t$, each word
two bits in ordinal order. Interpolate multilinear $P$ on
$\{0,\omega\}^4$ with hit-count values $u=(\omega,0,0,\omega^2,\omega^2)$.
Evaluate $P(1-z)$ on $\{0,\omega^2\}^4$ by $K^{\otimes4}$,
$K=((\omega,\omega^2),(0,1))$, giving $(1,1,1,\omega^2,\omega^2)$
by hit count. Thus $v=1-K^{\otimes4}u$ is $\omega$ at three or
four hits and zero elsewhere. In each expansion a variable is
the local contribution and its unit is the target functional.
Their sum is the target tensor because local contributions sum
to the target. Multiply each selected word by its polynomial
value times the corresponding inverse entries, sum and extract the
bit. Zero selects $2^4+4\cdot2+1=25$ words, one nine within one
mismatch of its center.

The two-factor head uses the same transforms on 18 bits.
In the binary field encoding, the hit-count values are
$u=(3,0,2)$ and $v=1-K^{\otimes2}u=(0,0,3)$.
The support sizes are five and one.

### Masks and packet sharing

For $d=2,4$ define $g(a)_j=a_j-a_{j+1}\pmod3$ for low-first
ternary digits of $a$ (extra high digit zero). Cumulative addition
inverts $g$. Consecutive cyclic ordinals change one coordinate:
carries add one mod three on a low prefix. Group $2^m$ fair
outcomes consecutively with counts $c$, with $m=4$ and counts
$(2,2,2,2,2,2,2,1,1)$ for $d=2$. For $d=4$ take $m=8$, count
four on $(4,9,19,22,27,34,44,49,51,59,69,72,78)$, three elsewhere.
The initial group $j$ gives left mask $-g(j)$. Desired right
mask $i+g(j)$ has ordinal $y$; let $b_y$ be the count there.
Compute $p_k=\sum_{l\le k}(c_l-b_l)$ and $f_k=p_k-\min p$.
The finite checks $f_k\le c_k$ use all $3^d$ target ordinals and
all $3^d$ prefixes per target. Thus $b_y=c_y-f_y+f_{y-1}$
cyclically. The first $c_y-f_y$ incoming outcomes for $y$ use
label $y$, the rest $y-1$. Each right label $k$ gets $c_k$ outcomes.
It reads the union for $g(k),g(k+1)$ in key order. For $d=2$ this is two
words. For $d=4$ there are three words matching off the differing
coordinate and $3\cdot2\cdot2$ with one other mismatch, hence fifteen.
Select the desired subset at the client. The head costs 14 or 80
probes and the same reply bits.

For coded suffixes share the uploads. Reindex each head outcome
by assigning it to its right label's contiguous group, in original
outcome order within that label. This is a permutation $\pi_i$ of
$m$-bit words by the exact counts. Send uniform $w$-bit $q$ to zero.
On a head target take high $m$ bits as the original outcome and send
$\pi_i$ of those bits followed by the unchanged low bits to one.
On a suffix target send to one $q$ XOR the suffix shift, aligned at
the low end. Each map is a permutation, so the entire packet has
uniform marginal on each side for either kind of target. Every server
always answers the head using the group of its high $m$ bits and
the suffix using low bits. Only the target part needs to decode.
Query-independent states and deterministic local answers give
complete-view privacy. Group indices, permutation and cutoffs are
computed by the above finite loops.

For the four-factor head take the literal suffix on zero at
$t=n-162<12$; set $i=0$ on literal targets; send seven-bit labels; use
$T=80+T_s,C=94+D_s$. Otherwise use the four-record suffix and
$w=8$, giving $T=80+T_s,C=96+D_s$.
For the two-factor head choose the minimum $W$ among eligible
$h=6$ and packed $h=4,5$ sixty-four-record plans at $t=n-18$,
in their existing tie order. Omit the head trial if none is eligible.
Use $w=6$, giving $T=14+T_s,C=26+D_s$. Here $T_s,D_s$ are the suffix
probe and reply bills, including its own literals but no uploads.
Concatenate states, of lengths $n,\le n$. Charge the bounded loops,
transforms, masks, reply routing and all addresses. The branches
are finite.
