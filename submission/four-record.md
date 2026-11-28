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

Use fixed-size signed sums, at most 16 label comparisons,
and halve residues by adding $Q$ when odd and shifting.
Setup and online cost $O(n\ell)$ including bit addresses;
guards cost $\operatorname{poly}(\ell)$.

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
This preserves the odd-ring states. Setup charges copies, XORs,
padding and addresses.

## Six-word option

Use $n=6b+s$, $0\le s<6$, six $b$-bit raw words
then $s$ literals on zero. One stores six XOR words with
low-first support masks $(6,9,48,18,54,20)$.
Draw uniform two-bit $x$. Zero reads the two words in
mask $(3,5,24,40)_x$ and all literals. One reads the two
indices in $((0,1),(1,2),(3,4),(5,4))_y$. For word $i$,
$y$ is entry $x$ in row $i$ of
\[
(2,3,0,1),\ (1,0,2,3),\ (0,1,3,2),\ (0,1,2,3),\
(2,3,0,1),\ (3,2,1,0).
\]
For literals $y=x$. Every map permutes masks, giving view privacy. For the 24 word/mask pairs
either the raw mask contains $i$, or one of the two
parity masks or their XOR differs from the singleton
$i$ only on the raw mask. Check by masking off the
two returned raw positions. XOR those raw words with
the identified parity sum and extract the bit.
The states are $n,6b$, probes and replies $4b+s$,
communication $4b+s+4$ standalone. Charge reads, writes, XORs and addresses. Use it in the standalone slot at $18,19,24$–$27,30,31$.
At $12$–$15,18$–$27,30,31$ use it for four-record suffixes
of standalone 64-record, 1024-record and five-chirp options,
and ternary trials, including their 64-record children.
Other wrappers use old suffixes.
Probes decrease within old bills. Permute low two bits.

## Ternary factors over the four-element field

The four-factor head uses $81=3^4$ two-bit digits over
$\mathbb F_4=\mathbb F_2[\omega]/(\omega^2+\omega+1)$
(encode $1,\omega$ as the two basis bits).
For each ternary factor take $A_x,B_y$ as left rotations
by $x,y$ of $(1,1,\omega)$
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

Define $g(a)_j=a_j-a_{j+1}\pmod3$ for low-first ternary digits,
extra high digit zero. Cumulative addition inverts it. Cyclic
increments change one $g$ coordinate by the low-prefix carry.
Group $2^m$ fair outcomes consecutively with counts $c$:
for $d=2,m=4$ use $(2,2,2,2,2,2,2,1,1)$; for $d=4,m=8$
use four on $(4,9,19,22,27,34,44,49,51,59,69,72,78)$,
three elsewhere. Group $j$ gives left mask $-g(j)$.
Use $y=g^{-1}(i+g(j))$ with counts $b_y$.
Use $p_k=\sum_{l\le k}(c_l-b_l)$, $f_k=p_k-\min p$.
The following integer loops certify the prefix bound. Vector
operations use componentwise residues modulo three.

```text
N = 3^d
G = [g(j) for j in 0..N-1]
I = inverse dictionary of G, mapping each vector to its index
H = [0,0,0,0,0]
for i in G:
    b = [0]*N
    for j in 0..N-1: b[I[i+G[j]]] += c[j]
    p = inclusive prefix sums of c-b
    for k in 0..N-1:
        r = c[k]-p[k]+min(p)
        assert 0 <= r <= c[k]
        H[r] += 1
```

The histograms $H$ are $(30,21,30,0,0)$ and
$(166,1798,3225,1343,29)$ for $d=2$ and $4$.
As $b_y=c_y-f_y+f_{y-1}$ cyclically,
send $y$ for its first $c_y-f_y$ outcomes, else $y-1$.
Each label $k$ gets exactly $c_k$ outcomes. Read the union
for $g(k),g(k+1)$ in key order. For $d=2$ this is two words.
For $d=4$ it is $3+3\cdot2\cdot2=15$, splitting by zero
or one mismatch off the differing coordinate. Decode the subset at $g(y)$. Head probes and replies: 14 or 80.

Give zero uniform $w$-bit $q$. On head targets, one
permutes its high $m$ bits by mapping each outcome to its
original-order rank within its right label's interval.
Exact counts make this bijective. On suffix targets use
the suffix permutation on the low bits instead. Both views
are private by uniform packets and fixed local execution.
Reply to both components using their respective bits and
decode the target component.

For $d=4$ let $t=n-162$. If $t<12$, use a literal suffix on
zero, $i=0$ for suffix targets, and send seven-bit labels.
Then $T=80+T_s,C=94+D_s$. Otherwise use the coded suffix with
$w=8$, $T=80+T_s,C=96+D_s$. For $d=2$ take minimum $W$ in
existing order among eligible $h=6$ and packed $h=4,5$ 64-record
suffixes on $n-18$; omit if none. Use $w=6$, $T=14+T_s,C=26+D_s$.
Here $T_s,D_s$ include suffix literals and exclude uploads.
States concatenate, lengths $n,\le n$. Charge loops, transforms,
masks, replies and addresses; the branches are finite.

## Common cyclic omission

Try $p=2,4,6,10,12,14$, $N=2^p$, $J=p+1$, $L=2N$, and
$b=\lfloor(n-J)/N\rfloor\ge J$ over $Q=2^b+1$.
Head length $Nb+J$: $J$ literals per role, digit zero of
$b-J$ bits (zero if empty), then $N-1$ full digits.
Store unnormalized spectra
$F=\widehat D$, $G=\widehat{\varphi D}$ with $\varphi(0)=1$.
For $p=2$ use the tensor-cancellation.md chirp $\varphi(x,z)=(-1)^{xz}$, offsets $r+3,r+\sigma(i)$ with $\sigma$ exchanging bits. Recover
$\chi_r(i)(\chi_3(i)F_{r+3}+\varphi(i)G_{r+\sigma(i)})/2$.
Use asymmetric-sixteen.md and sixty-four-record.md at $p=4,6$,
the five Walsh chirps of tensor-cancellation.md at $p=10$,
and its mixed cancellations at $p=12,14$ with low chirps
and high graph. At $p\ge10$, use their product phase and
factor swaps. Left support is the stated weighted reference
shifted by $r$ XOR the all-ones word on chirp bits; right
shift is one's mask. At key $k$ multiply its weight and
residue by $\chi_k(i)$, and also by $\varphi(i)$ on one.
Sum and divide by $N$. Combined $A$: $2,7,16,212,560,2048$.

Put $v=D_0$. For $b=J$ choose the first common missing residue
among all $Q=L+1$. For $b>J$ try omissions $v-1-a\bmod Q$
in order for $Lv\le a<L(v+1)$. If all $L$ distinct candidates
occur, they exhaust the two spectra, whose sums are each $Nv$.
Then $Lv=L(v-1)-\sum_a a\bmod Q$, so $2Lv+L+1=0\bmod Q$.
This integer is strictly between zero and $2Q$ and cannot equal
$Q$, since $2^b-L$ is not divisible by $2L$. Take the first
absent $m$. Store each coefficient $u$ as $u-m-1\bmod Q$,
in $[0,2^b-1]$. Do not store or read $m$. These spectra
encode $D-(m+1)e_0$. Decode $D_i$ for $i\ne0$,
or $a$ for digit zero, yielding $\lfloor a/L\rfloor$.

On $s=n-Nb-J$ try literals, four-record XOR at $s\ge12$,
or these cyclic omissions at strictly smaller width in order.
Keep the same gates. Only the targeted component supplies a shift
(zero for literals), low-aligned in the original uniform masks.
All components reply using their low bits of those same masks.
States sum to $n,\le n$ and
$T=Ab+2J+T_s$, $D=Ab+2J+D_s$, $C=D+2p$ at the root.
Try all descendant choices; minimize root $\max(T,C)$,
ties by increasing width and suffix order. In another wrapper use
$T,D$ and its own upload. Depth is bounded by the width list.
Charge scans, spectra, arithmetic, addresses and replies in $O(n\ell)$.
Linear bills lose eventually.
