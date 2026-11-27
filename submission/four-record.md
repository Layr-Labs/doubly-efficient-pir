# Four-record coded options

For $n\ge12$ let $b=\lfloor(n-4)/4\rfloor$, $s=n-4-4b$.
Store the first two bits and last $s$ on zero, next two on one.
The other bits are four $b$-bit digits $D_i$ in ordinal order.
In the odd ring modulo $Q=2^b+1$ use
$\chi_a(i)=(-1)^{a\cdot i}$, $\phi(a)=(-1)^{a_0a_1}$,
$F_a=\sum_i\chi_a(i)D_i$ and
$R_x=\sum_a\chi_a(x)\phi(a)F_a/4$.
Role one omits the first missing residue in $(-2,0,-3,1)$
from $F$. Their sum is $-4$ but $\sum F=4D_0$ with $D_0\ne-1$.
Zero uses $(0,1,-1,-2)$ from $R$. The chirped transform squares
to identity and its inverse rows translate $(1,1,1,-1)/2$.
If all four candidates occur their sum is $-2$ and the row
negative at zero would give digit $-1$. The four candidates in
either case are distinct. Store the four $b$-bit deletion ranks
($v$ below the omission, $v-1$ above), two-bit ordinal, literals.
The states are $n,n-s$.

Use target digit $i$ (zero for literals), uniform $x$ on zero,
$y=x+i$ on one, addition on the binary square. Zero reads $R_x$.
The signs $\chi_y(a)\phi(a)$ have product $-1$, hence majority
$\sigma_y$ with one exception $a_y$. One reads $F_{a_y}$.
At each role read rank and ordinal, increment rank if at least
the omission, send canonical $b+1$-bit residue then literals.
Walsh inversion gives
\[
 D_i=\sigma_y R_x+\tfrac12\chi_{a_y}(i)F_{a_y}\pmod Q
\]
since the difference of signs is $2\chi_y(a_y)$ at the exception.
Normalize and extract the bit or use its returned literal.
Uniform local masks give perfect privacy of deterministic views.
Bills are $T=2b+8+s$, reply $2b+6+s$, and $C=W=2b+10+s$.
At $n=64,128,256$ the pairs $T,W$ are $(38,40),(70,72),(134,136)$.
Canonical funded storage gives equal probes and two more reply bits.

Use fixed-size signed sums and at most 16 label comparisons.
For division by two add $Q$ to an odd residue and shift.
Arithmetic costs $O(b)$, addresses $O(\ell)$ per bit, and setup
and online work $O(n\ell)$. Guards cost $\operatorname{poly}(\ell)$.
The linear certificate eventually loses to the main palette.

## Binary row and column option

Write $n=4b+s$ with $0\le s<4$. Zero stores the original $2$ by $2$
table of $b$-bit words in row-major order and the $s$ literals.
One stores the two column XORs, padded with $2b$ zero bits.
For target row $r$, column $c$, use uniform bit $x$ and
$y=x\oplus1\oplus r\oplus c$. For literals use $y=x$.
Zero returns row $x$ and all literals, one returns column XOR $y$.
If $x=r$ use the selected word of that row; otherwise $y=c$
and XOR the row word with that column parity. Extract the bit.
Both masks are uniform, so both full views are private.
States are $n,4b$, and $T=D=3b+s$, $C=T+2$ standalone.
Use this format standalone at $8\le n\le23$, and whenever a
four-record suffix has length 12 through 19. Consume only the
low bit of existing suffix masks and embed the new shift there.
The states match the odd-ring suffix. At
lengths 12 through 15 save three probes and one reply bit,
and lengths 16 through 19 save two probes at the same reply
bill. Setup is addressed copies and XORs; charge all bits read,
written and transmitted as above.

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
