# Exact cancellations in the mixed finite tensors

Use $s=3,4$ Walsh chirps and the sixty-four-record graph.
On $\mathbb F_2^2$, $\phi(x,z)=(-1)^{xz}$ satisfies
$\widehat\phi=2\phi$. Walsh conjugation $K$ of multiplication
by $\phi$ gives $(1-\phi)+K(2\delta_0)=1$.
As in asymmetric-sixteen.md store $\widehat D,\widehat{\phi D}$.
Queries $r,r+Ji$ ($J$ swaps bits) select $r+3,r+Ji$,
respectively, with twice the target coefficients
$\chi_s(i)/4,\phi(i)\chi_s(i)/4$. Write $E_j=A_j+B_j$
and $X_j$ for the role's contribution. The graph's ratio is
four on the graph, zero outside, with its original shifts.

Partition by own graph and any own chirp, or opposite
graph and all own chirps. Each role's tensor is
\[
 (\bigotimes_j E_j-\bigotimes_j(E_j-X_j))\otimes X_L
   +(\bigotimes_j X_j)\otimes(E_L-X_L).
\]
Divide by the unit target product. For $t$ hits and graph
ratio $u$, the ratio is
$(1-(-1)^t)u+2^s\mathbf1_{t=s}(1-u)$.
Read full hits off graph, odd or full hits on graph.
Counts $8(3\cdot3^2+1)+56=280$ and
$8(4\cdot3^3+4\cdot3+1)+56=1024$.
XOR shifts the singleton zero and graph supports.

## Stored labels, state, and suffix

Use multi-factor-tensor.md orders and formats with
$p=2s+6,N=2^p$. At $h=p$ try $N$ label candidates
$-1\pm t$, $1\le t\le N/2$, distinct for $b\ge p$.
They sum to $-N$ modulo $Q=2^b+1$, while spectra sum
to $ND_0$ by unit phase at zero. Since $D_0\ne-1$ and
$N$ is a unit, delete the first absent candidate and
store its $p$-bit ordinal.

A label of width $a$ gives overhead $J=a2^{p-h}$.
XOR preserves positive occupancies $(g_1,\ldots,g_B)$. Per role:
\[
      P=b\mathcal L+aB,\qquad
      R=b\mathcal L+\sum_{j=1}^B\lceil\log_2(g_j+1)\rceil .
\]
Use multi-factor-tensor.md ranks and thresholds. For $h=0$, $J=N$, $P=R=(b+1)\mathcal L$.
Use $J$ literals per role, then $Nb$ digits' bits with
$b=\lfloor(n-2J)/N\rfloor\ge\max(1,h)$.
Try literal, four-, sixteen-, sixty-four-, original
1024-record and multi-factor-tensor.md tails on $n-2J-Nb$.
Use uploads in low $p$ bits and zero shift for literals.
States are $n$ and at most $n$. Uniform local masks and
fixed states determine views. Minimize
\[
 W=\max(2P+2J+T_s,\ 2R+2J+D_s+2p),
\]
with tail uploads omitted from $T_s,D_s$. Ties by increasing $s$,
lexicographic factor, increasing $h$ (short full-width first), then tail and
local order. Work is $O(n\ell)$ by multi-factor-tensor.md.

## Packed labels, thresholds and reindexing

For $1\le h<p$ group $r=2^{p-h}$ labels by power-of-two
$g\le\min(r,2^{h-1})$. Low block first in radix $2^h+1$
fits $hg+1$ bits since $(1+2^{-h})^g<2$.
$J_g=(hg+1)r/g$ per role. Read each occupied group once.
XOR preserves occupied count $K_g$ and block occupancies
$g_j$. Pay $P_g=b\mathcal L+(hg+1)K_g$.
Pack threshold counts in occupied order, radix $g_j+1$,
at $\operatorname{bitlen}(\prod_j(g_j+1)-1)$ reply bits
beyond ranks. Charge addresses, buffers and arithmetic.
Keep both original full-width labels, states and views;
ties old first then increasing $g$.

Optionally store $v$ at $Lv$. Each row mask $a$ below
means the single parity $\langle a,v\rangle$ of binary
coordinates. Given the ordered high masks, start their
span, scan unit masks by increasing bit index, and add
each outside the current span as the next low mask.
The complete ordered rows are the low masks followed by
the listed high masks. This defines invertible $L$ and XOR
still permutes groups. Charge both maps.

| $s,h,g$ | High row masks, low first | Positive block sizes | $J_g$ | Label probes | Threshold bits |
|---|---|---|---:|---:|---:|
|3,8,2|2,1,4,16|eleven 16, one 32, one 72|136|119|57|
|3,9,8|1,4,16|six 32, one 88|73|73|37|
|4,9,1|1,2,2304,512,1024|four 8, twelve 56, four 80|320|200|109|

Compute these sizes by enumerating the $2^p$ offsets,
taking the graph and chirp support above, applying the
high row parities and counting keys and occupied groups.
Use those counts in the bill formulas. Try these maps
after earlier layouts.

Also pack five Walsh chirps by the majority construction.
$8\binom t3-48\binom t4+192\binom t5$ vanishes below
three hits, then gives $8,-16,32$. Use 106 positions.
Both spectra sum to $1024D_0$, allowing short $p=10$
labels. Keep smaller packed widths and old prefix,
suffix and rank rules. When tried standalone, enable six-word
suffixes directly and in its 64-record child. On a suffix target
apply its mask permutation on the low bits, preserving high bits
and hence uniform views. Other wrappers keep XOR shifts.
Try after other fixed tensors.

## A fixed 12-lane characteristic-three trial

Use eight four-record factors on $M=2^{16}$ 19-bit digits,
twelve F3 lanes each, $Q=3^{12}$. Try at $n\le1586000$ if it fits.

### Lane selectors and recovery

Select $x_j$ on zero and 3 XOR swapped $y_j$ on one.
Dividing by target coefficients gives two on that
singleton and zero elsewhere.

Use $u_j=\lfloor z/3^j\rfloor\bmod3$ for $0\le j<256$.
Use first hex $z$. Try second last for
uniform width-16 quads.
~~~text
2d9fdb25c186151243aa029a52a5a1dd0d95111e02b5dea9a271ff044ab2f9ae6032e9d649d339f6ea3e6d9c7f688a3eac5cb4
11f1c54d06b19909ae02d42718447e85ac0adf43150272f30e25713a3670005581beccd5e58a53834d8db16d894eb5fcc84a43
~~~

Interpolate $P=u$ on $\{0,2\}^8$. The substitution
$z\mapsto1-z$ gives $K^{\otimes8}u$, $K=((-1,-1),(0,1))$
over $\mathbb F_3$. Use $v=1-K^{\otimes8}u$. Lift variables
to local contributions and constants to $E_j$.
Multiaffinity and $A_j+B_j=E_j$ recover the target sum.
Read nonzero patterns shifted by local XOR.

### Lane packing and charged bills

Gather $(0,2,4,6,8,10,12)$, then 14 for quads,
then unused increasing. XOR permutes pairs/quads of
64-key packets. Store 19-bit ranks, metadata, literals,
suffix. Try integer $J$ from header plus words to cap.
Try $u=0$ or top-level $\min(J,\lfloor\tau(n)\rfloor)$.
Allocate $J-u,J$ literals by role and
$t=n-19M-2J+u\ge0$ suffix bits.

On $v=t-z$ try literal, four-record, $h=6$ sixty-four
and its two packed forms, then $h=4$ asymmetric sixteen (guards/tails).
Also try shortened five-factor and reindexed graph
$h=8,g=2$ with $(p,J',b_{\min},L,P,R)$ equal to
$(10,10,10,106,10,7),(12,136,8,280,119,57)$.
$P,R$ are role metadata bills. Use $b=\lfloor(v-2J')/2^p\rfloor
\ge b_{\min}$, $J'$ literals per role and first-menu
tail on $t'=v-2J'-2^p b$. Tail $(T',D',S')$ gives
\[
 T_s=2(bL+P+J')+T',\quad D_s=2(bL+R+J')+D',\quad
 S_{s,1}=2^p b+2J'+S'.
\]
States $v,S_{s,1}\le v$. Reserve even $z\le t$ first,
first half on zero, child on $t-z$, $z/2$ unread zeros per role.
Add $z$ to states and bills. Use
$Z=\{0,46,354,1462,1500,1926,2164\}+\{0,278\}$,
add $Z+944$ for quads, and reserves shifted by 16 (pair)
or 24 (quad). Keep all tails. States $n,n+u-t+S_{s,1}$.
Child shifts use low $p$ original bits (six for base/inner).
Answer all parts, sending ranks by packet/key, metadata,
literals, tail. Literal shift zero. Reuse uploads.

### Width-sixteen metadata and selectors

Caps $(H,w,J)$ are $(156,6,3416),(251,9,2940)$.

~~~python
def allocate(u, role):
    if role:
        for j in range(len(u).bit_length()-1):
            for k in range(len(u)):
                if not k >> j & 1:
                    u[k] = (-u[k]-u[k | (1 << j)]) % 3
        u = [(1-z) % 3 for z in u]
    return u
~~~

Use lane_counts below. XOR preserves occupancy; $A=B=H+wP$.

At width 16 also try quad budgets independently by role
from $\{2555,2564,2571,2582,2594,2692,2717,2728,2781,2799,2821,2834\}$,
with quad reserves and mixed allocation below.
At pair budgets 3228, 3241, or 3406, or listed quad budgets, with $z=0$
try the nine-factor child menu on $t$ (cap 16, lane 14).

Use $(L_j,A_j,B_j)$ per role and $R=19(L_0+L_1)+J_0+J_1-u$,
where $J_j=J$ in the original common-budget trials. Use
\[
T=R+A_0+A_1+T_s,\qquad C=R+B_0+B_1+32+D_s,\qquad
W=\max(T,C).
\]
Charge enumeration.

## Seven-factor lane option

At $312756\le n\le335000$ (shared: $19M+R$ lower bound)
use $M=2^{14}$ digits, $u$ below and $v=1-K^{\otimes7}u$.
```text
0000000100000000000000000001012000000000010000120002100100100200
0000000000100201010000120002100000010120000210000010020021000022
```
Gather $(3,5,7,9,11,13,1,0,2,4,6,8,10,12)$.
For quads move bit 2 to index 7. Group consecutive 64-key packets; XOR
permutes the groups.
```python
def lane_counts(u, role, order, q=2):
    u = allocate(u, role)
    h = len(order)//2
    g = [0]*(1 << (2*h-6))
    for x in range(1 << (2*h)):
        k = sum((not (x >> (2*j) & 3)) << j for j in range(h))
        a = sum((x >> j & 1) << i for i,j in enumerate(order))
        g[a>>6] += bool(u[k])
    return (sum(g),sum(bool(sum(g[i:i+q])) for i in range(0,len(g),q)))
```
### Omission labels

Use $V=\lfloor3^{12}/B\rfloor$ blocks of $B=\lceil7153/k\rceil$
from zero. Delete selected blocks except only first
$7153-(k-1)B$ of the last. Order tuples by balanced clique
(larger first), then tuple. Pad to $p$ by the first.
For at most $l$ occupied blocks, $V-l=gb+c$ leaves at least
$(g-c)\binom bk+c\binom{b+1}k$ vacant tuples by convexity.
Keep that many first.

Escape with one tuple per word ($k=2$ pairs, 6 quads).
For word length at most $l$ use $\lfloor(V-l-1)/(k-1)\rfloor$
cliques. One has $k$ vacancies. Escape radices 504/34980
for pair/quad words of 128/256 keys.

| Bank | $N$ | $p,r,D$ | $k,g$ | $m,h,e$ | $V_s$ | $s,b$ | $H$ |
|---|---:|---|---|---|---:|---|---:|
| Seven pair |128|1297,54,54|2,8|2,4,2|90019|5,2|106|
| Seven pair narrow |128|15877,25,12|3,10|2,6,2|1140001|7,1|179|
| Seven quad |64|2938057,466,93|5,11|2,4,1|2715043|3,15|154|
| Eight pair |512|10711,60,30|3,12|2,6,2|5670001|4,1|156|
| Eight quad |256|20087797,469,12|5,7|2,4,1|17525005|10,4|251|
| Nine pair |2048|46633,58,58|3,6|2,8,2|550000023|6,1|223|
| Nine quad |1024|11293141,492,12|4,3|4,6,1|10550005|5,4|336|

Divide words into $m$ consecutive packet groups
of equal packet count, the slots. Let $p$ be prime and
$\gamma$ its least primitive root (trial division).
Use first $\lfloor r/D\rfloor$ order-$D$ scalar cosets,
then zero if $r\equiv1\pmod D$.
Coset $a$ lists $\gamma^{a+j(p-1)/D}$ for $0\le j<D$.
Use $h$ uniform coefficients in $\mathbb F_p$ at degree
$\le h-1$. Each slot transition adds
$\operatorname{Tr}(b(1,s,\ldots,s^{h-1}))$ with $b$ uniform
in $\mathbb F_{p^e}$. For $e=1$ trace is identity. For $e=2$
use $Y^2-\eta$, least nonsquare $\eta$, and twice the constant
digit for trace. Choose $s$ uniformly among zero and the
first $(V_s-1)/D$ nonzero orbits of the scalar subgroup in the extension,
independently per step. Order by line $1$, then $a+Y$ for $e=2$ (increasing $a$),
then scalar coset and element in domain order.

A nonzero frequency gives a nonzero polynomial in $s$.
Trace is nondegenerate since inverses give trace $e$.
Averaging over $b$ gives the root fraction. The step
$J+R$ has uniform projection $J$ and
$0\le R\le\lambda I$, $\lambda=(h-1)/V_s$, by the root bound.
At $j\le h$ distinct points fix $a$ valid values per slot.
Vandermonde rank gives mean $\alpha=(a/p)^j$, $u=1-\alpha$.
The centered indicators $f,g$ have norms $\sqrt{\alpha u}$
and $\langle f,g\rangle\ge-\alpha^2$. A connected run of $k$ occurrences of $R$ costs
at most $\lambda^k\alpha u$ by centering the ends.
For a single edge the lower bound improves to
$-\lambda\alpha/2$ using $\|R-\lambda I/2\|\le\lambda/2$
and $\langle f,g\rangle\ge-\alpha^2$. Use $v_j=1/2$
if $c_j>0$ below, else $u$. Expand over consecutive
blocks with $J$ between them. A block of $l$ slots
has bound $w_1=\alpha$, $w_l=\lambda^{l-1}\alpha u$
for $l>1$. For $Q_0=1$, $Q_b=\sum_{l=1}^b w_l Q_{b-l}$,
take
$\delta_j=Q_m-\alpha^m+(m-1)\lambda\alpha^{m-1}(v_j-u)$.
The correction replaces the single-edge terms only.

Let $X$ count joint hits and
$F(X)=1-\prod_{b\in U}\frac{(X-b)(X-b-1)}{b(b+1)}$.
It minorizes the hit indicator on nonnegative integers.
For $c_j=\Delta^jF(0)$ the hit fraction is at least
$L=\sum_j\binom rj(c_j\alpha_j^m-|c_j|\delta_j)$.
Table $(a,U)$ in order:
$(400,\{4,8\}),(5390,\{1,4,7\}),(296989,\{4,8\})$,
$(3588,\{4,8,12\}),(2179672,\{4,9\})$,
$(16250,\{3,6,10,15\}),(4206125,\{6,11,17\})$.
Cap $s=\lfloor N(1-L)\rfloor$ by averaging.

Precomposition by subgroup multiplier $v$ scales
coefficient $j$ by $v^j$ and directions by $v$,
preserving hits as word sets.
Normalize first nonzero direction to its orbit rep.
Rank $E_0=1+(V_s^{m-1}-1)/D$ tuples: zero, first
nonzero index and orbit, later base-$V_s$ digits low
first (zero, then orbit and member). Pack coefficients,
multipliers (constant first), then tuple rank, low first.
With $G=p^{h+e(m-1)}E_0$ try $(uj+17)\bmod G$,
$0\le j<G$, $u$ least above $G/17$ coprime to $G$.
Charge trials, use first adequate seed and first hits.

Bucket $E$ escape IDs consecutively by $b$. Use first
valid labels. Pad their bucket union to $s$ by least unused
buckets. Rank sorted $x_i$ by $\sum_i\binom{x_i}{i}$,
$i\ge1$, invert greedily, pack above seed radix $G$.
Escape IDs are $r+bj+k$ (bucket index $j$, offset $k$).
Direct IDs are $0,\ldots,r-1$. Use $w=5,6,9$ for narrow
pairs, other pairs, quads, so $r+bs\le2^w$. Header width
$\operatorname{bitlen}[G\binom{\lceil E/b\rceil}{s}-1]$.
Pad to $J$ with unread zeros.

At $u=z=0$ also try uniform width-16/18 quads.
Rank $f\le s$ classes of size $D_f=\binom Nf r^{N-f}E^f$
by $f$, positions, direct and escape IDs in word order.
Seed low radix $G$. Read/send all
$J=\operatorname{bitlen}(G\sum_fD_f-1)$ bits (2534/9509).
Keep masks, tails and charge radix/subset decoding.

Also chunk that table in groups of $g=8,32$ respectively.
Gather word bits $(0,1,2)$ at 16 and $(0,1,2,4,8)$,
$(0,1,2,3,8)$ by role at 18, low first, rest increasing.
Rank $B=N/g$ escape counts plus slack by stars and
bars totaling $s$. Pack with seed in $H=\operatorname{bitlen}(G\binom{B+s}s-1)$ bits.
Group ordinal width for $e$ escapes is $f(e)=\operatorname{bitlen}(\binom ge r^{g-e}E^e-1)$.
Derive offsets. Put
$F(a)=H+\max_{\sum_{j=1}^a e_j\le s}\sum_{j=1}^a f(e_j)$
over $0\le e_j\le g$. Set $J=F(B)$. Read/send header
and $a$ occupied groups at $A_j=B_j=F(a)$. XOR permutes
groups.

Also try one seed for both roles. Choose first with total misses $\le t_*=\lfloor2N(1-L)\rfloor$ by
adding expectations (base 21/11). Also try $(r,h,U)$
$(252,6,\{2,5,10\})$ at 16 and
$(252,8,\{2,5,9,14\}),(169,8,\{1,4,7,10\})$ at 18,
with $V_s=p$ and caps 45,39,91.
For shared width 16 also use Nine quad with $N=256$,
$h=8,V_s=p$ and $(r,U)=(157,\{1,3,6,10\}),(252,\{2,5,9,14\})$.
For shared width 18 also try $h=10,V_s=p$ with
$(p,k,g,r,a,U)=$
$(666371449,5,3,253,254124585,\{2,4,7,11,15\})$,
$(2475419136877,7,3,145,969885992040,\{1,3,6,9,12\})$.
Other parameters follow Nine quad. Caps 26,9,16,65.
Also merge words: move input bit 1 at 16 or 16 at 18
to position 8, preserving other bit order. Use $N=128,512$
respectively, $m=16$ slots of 32, $h=10,e=1,D=12$,
$p=V_s=38910661$, $k=4,g=2,a=24540230$.
Escape with $k=12$ at length 512, giving $E=374718760$.
Use whole tables for $(r,U)=(6840,\{1,4,6,10,14\})$
and addressed words for $(8185,\{2,4,7,11,15\})$.
Caps 4,2 at 16 and 17,11 at 18. Occupied words 74,92
at 16 and 274 per role at 18.
At 16 also try $m=8,h=8$ on these 512-key words.
Use $(p,g,a,r,U)$ of $(11293141,3,4206125,11280,\{2,5,9,13\})$
for whole, $(4667389,4,1727936,13800,\{3,6,11,33\})$
for addressed. Keep $k=4,V_s=p$ and cap 7.
At 18 also move bits 16,17 to positions 8,9 for $N=256$
words of 1024, $m=16,h=8,p=V_s=666371449,k=5,g=3,a=254124585$.
Other parameters follow the previous merged words,
except escape $k=26,E=50411824414102900$.
Whole $(r,U)=(26843545,\{2,5,9,14\})$ and addressed
$(31876705,\{3,6,10,15\})$ have caps 5,3.
Occupancy is 171 each role.
Unrank tuples by binomial counts.
At 14 also try addressed Nine quad with $N=64,V_s=p$,
$r=252,U=\{3,6,10\}$ and cap 3. Use seven-factor
quad order and selector at $19M+R\le n\le335000$, $u=z=0$.
Normalization preserves both roles' hits. Write $f_j$
in $c=\operatorname{bitlen}(t_*)$ bits per role.
For whole tables use $J_j(f)=c+\operatorname{bitlen}(G^{1-j}D_f-1)$.
For addressed words replace $D_f$ by $\binom Nf$,
then append $N-f$ direct IDs of width $w=\operatorname{bitlen}(r-1)$
and $f$ escape IDs of width $\operatorname{bitlen}(E-1)$
interleaved in word order, counted in $J_j$. Seed is on zero only.
Also chunk shared $r=157$ at 16, gathering word bit 0
on zero and all on one. At 18 use $r=145$, gather $(0,8)$
on both, or all on one. Use the chunk widths $f(e)$ above.
Rank role $j$'s $B$ counts summing to $v$ in $c+\operatorname{bitlen}(G^{1-j}\binom{B+v-1}v-1)$
bits with count and low seed above. Append
group ordinals in order for actual $J_j$ and offsets.
For reserve only maximize $J_j$ over $e\le g$.

Set $R=\max_{v_0+v_1\le t_*}(J_0+J_1)$ using those maxima.
Split $R$ literals at $R-J_0$ using actual $J_0$. First to zero. Append literals and
zeros to fill $R$ each. Use old tails on $n-19M-R\ge0$.
Read/send reserves except unselected IDs or groups.
Send directory, selected fields in order, then literals/pad. Take the first
$J_0$ bits of one's literal/pad section. Core charge is
$19(L_0+L_1)+2R$ less $w$ per unselected word in addressed
mode or $f(0)$ per unselected group in chunked mode,
since $E\ge r$ gives $f(e)\ge f(0)$.

Fixed words send header then occupied words, $B_j=A_j$.
For ordered deletion starts $a_i$ and lengths $\ell_i$, add
each $\ell_i$ when the rank is at least $a_i-\sum_{j<i}\ell_j$.

Try symmetric $(H,w,J)$ caps $(106,6,901),(179,5,901)$
and $(154,9,821)$. Use $Z=\{0,38,284,710,948\}+\{0,58\}$,
and also $Z+160$ for quads. Try all reserves plus 8.
At width 14 also either pair on zero, quad on one.
Use $J_0\in\{874,891,894\}$ for regular or $\{819,891,894\}$
for narrow, $J_1\in\{730,735,742,781,784,790,797,801,802\}$.
Use both reserve sets.
Gather by role. In mixed trials use $u=0$ or
$\min(J_1,\lfloor\tau(n)\rfloor)$ (embedded zero), literals
$J_1-u,J_0$, $t=n-19M-J_0-J_1+u\ge0$, states
$n,n+u-t+S_{s,1}$. At widths 14,18 use lane_counts
and $A_j=H_j+w_jP_j$. With $d=\log_2 M$ set
$R=19(L_0+L_1)+J_0+J_1-u$ ($J_j=J$ if symmetric).
\[
 T=R+\sum_j A_j+T_s,\quad C=R+\sum_j A_j+2d+D_s .
\]
Minimize $W$ at widths 14 and 16, ties by format
(pair, narrow pair, quad, mixed regular, mixed narrow), reserve, $u$,
decreasing $(J_0,J_1)$, then suffix trial order.

## Nine-factor lane option

Use $2^{18}$ 19-bit digits at 4999840–6364328
(whole from 4999754, chunks from 4999808).
Shared uses $19M+R\le n\le6750000$, $u=z=0$, tails below. Take $u_j=\lfloor z/3^j\rfloor\bmod3$, $j<512$,
$v=1-K^{\otimes9}u$ and hex $z$:
~~~text
94556960ac981f1e329fc88a22718356f02427b27f251418db57557328797d0eab
2aafa0f0a510f8b58e5d4e1bd43e4039c6562381e4bbbfb811e8b444afdbdf2ba3
3e637a1384d1f077e342d93a92d2c59a75c0ddede3d9e2b02c27c363534b5661ae
a14c1
~~~
Gather $(0,2,4,6,8,10,12)$, then 14 for quads, then
unused bits in order. XOR permutes consecutive
64-key packet pairs or quads.
Caps $(H,w,J)$ are $(223,6,12684),(336,9,10111)$.
Use $q=2,4$ in lane_counts.

$Z=\{0,42,2586,6852\}+\{0,1372\}$, add $Z+5122$
for quads and all reserves shifted by 24. On $t-z$
try ordinary, lane 14, lane 16, then finite-layout.md
extended and repaired/grouped children with width $d'\le18$.
For extended $(T',C')=(W'-2d',W')$. Use
$T_s=z+T',D_s=z+C'-2d'$, child states and low $d'$
original mask bits. Answer all parts. Ties by suffix kind,
format (pair first), $z,u$, decreasing $J$, child order.

For $38M+R\le n\le40M$ at $M=2^{18}$ let $u=z=0$.
Split 38-bit records into two 19-bit planes. Concatenate
planes within 512-key-order words, using addressed
1024-key bank $N=512$, cap $\lfloor2N(1-L)\rfloor=7$. Shared layout at $t=n-38M-R$.
Try extended children as above. Send both planes' selected
ranks (charge $38(L_0+L_1)$) and word IDs once ($P_j=274$).
Decode with the same masks.

Also use 24 trits per record in 512-key order,
$N=512,m=16,h=12$. In omission labels replace
$7153,3^{12}$ by $Q-2^{38},Q$ for $Q=3^{24}$.
$(p,V_s,k,g,a)=(163995687913,163995687913,6,1,64300886496)$,
$r=16777213,U=\{1,4,6,9,13,17\}$, cap 6, escape $k=27$,
$E=20442863969305176$. Recompute $R$; retain shared bills.

Pool $(18,14),(18,16),(18,16,14)$ 19-bit lanes with
addressed 512-key $r=8185$, $N=544,640,672$, caps
12,14,15, $n\le6750000$. For $(16,14)$ use $r=13800$,
$N=160$, cap 9, $n\le1586000$. Keep selectors.
At 14 gather $(0,2,4,5,6,7,8,10,12)$ on zero,
$(0,2,3,4,6,7,8,10,12)$ on one, unused increasing.
Shared ordered tables, $u=z=0$, and ordinary/extended tails
of width at most max lane width at $t=n-19\sum_d2^d-R\ge0$.
Use low local mask bits and shared uploads. Sum all bills.

## Ten-factor lane option

Ten factors on $M=2^{20}$ 19-bit digits use Nine's recovery.
$u_j=\lfloor z/3^j\rfloor\bmod3$, $j<1024$, $v=1-K^{\otimes10}u$,
hex $z$:

~~~text
68f228ad759eec9ea22a02a77ecf3ab67c2743396b66a52d122c1e8c2e1b7b11
639573a81f1f40c9efdf99b5828f1a215a4a40301fe3c4c0590893b059eaa755
b74298ff01c5dc38e72c08de4d54b9b029bd96adc5994ac6815eb5ce78344bde
ff3a357e6640e437d76659d63ffb0852049bea4b66c086891bdb06e84681aa34
fe8c96f294ebc0a77584094276d2c636dd7158d00f56186603567bca1886d427
aa0d7056d69d363fcd2355f0296f85f82a9752def6438ec817f179d6365d65f0
3ce6c63a749da572f66182
~~~

Gather $(0,2,4,6,8,10,12,18,19)$ low first on both roles,
then unused bits increasing. Each support reads 23278
coefficients in 898 words ($q=8$).
Use addressed 512-key bank
$(p,k,g,r,h,a)=(38910661,4,2,8185,10,24540230)$,
$N=2048,m=16,U=\{2,4,7,11,15\}$, escape $k=12$.
Cap $\lfloor2N(1-L)\rfloor=46$, shared $R=55359$, bill
$19(2\cdot23278)+2R-13(2N-1796)=965382$.

Use shared layout, $u=z=0$ in its funding notation,
for $19M+R\le n\le23000000$. Try ordinary and extended
suffixes as at width 18, with $t=n-19M-R$ and
$d'\le20$. Use 20-bit shares and 40 upload bits, same child queries/bills.
Try after earlier lanes with their suffix order.

Also pool two such 19-bit planes per record with common
masks and one addressed bank. Concatenate the two word
tables, $N=4096$, cap 92, $R=109708$. Charge
$19(4\cdot23278)+2R-13(2N-3592)=1928744$ before uploads.
Use $38M+R\le n\le41500000$, $t=n-38M-R$, the same
suffixes, and return the requested plane's bit.

## Wider lane options

Use Ten's bank and suffixes. Concatenate word tables
for ordered widths $D$. At 18 use Nine's merged
512-key order. Set $d=\max D$,
$N=\sum_{j\in D}2^{j-9}$, $u=z=0$ (funding),
$t=n-19\sum_{j\in D}2^j-R\ge0$.
Answer every part using low lane/child mask bits
(child width at most $d$). Upload $2d$ bits. Try after
Ten in row order. Head probes and replies are bounded by
$19\sum L+2R-13(2N-\sum P)$ over lanes and roles.

| $D$ | Joint cap | $R$ | Maximum $n$ |
|---|---:|---:|---:|
|22|185|218427|88000000|
|22,22|370|435842|165000000|
|24|740|870672|320000000|
|22,18|196|232003|85000000|
|22,20|231|272775|100000000|
|22,20,18|242|286351|105000000|
|22,20,20|277|327124|120000000|
|22,22,18|381|449418|165000000|
|22,22,20|416|490190|180000000|
|22,22,22|555|653258|240000000|

At 22 use $v=1-K^{\otimes11}u$, with $u_j$ the $j$-th
low-first ternary digit of the following hex integer.
Gather the first nine even bit positions, then unused
positions increasing, on both roles. Each role has
$(L_j,P_j)=(64681,3226)$.

~~~text
401f52226a4d8da0f28378540f1e908f4d6685a3de7ccc9758fe109cf8b38535
824d9c8749a74e01df0a443a61329dfef80da2f02c4a09769ade104ff5f25716
269d6680584d20a12a7697100cd307146b4bc044d96bf42a95c29c9523c4354c
23c39e491848971a4e51d718cb5505ec1a9b06cf12085d8e781737472bec7d30
91bcc2ce90df5515c42f89eec2bcf52c12092f33368f08de98e411fdabcf0a86
7d6db393af5f10c57e757536b9515e55ff3f0a002dfc117fde0a11137fb63970
cef0c08a8c114d31329165b31f93127a2bf69a7c90230f6b5ba9a2388cee7f26
6e258462da6bdf7856da8a4aba60b263239d132fd2b848a03a97cebdc01f5a30
ca4570187813eb6278faba09594f34fbb8b3fa31ff6865e018c19e901746e2a1
46c5e1563925513cbe09bd821a5121af2f2bd65a0f51ddc2d31fce8094957283
9cdf61d42b9058e973f8f37fc6d5b08eabe489a395c0b27c8c5ff178555a2658
1f5ce21adbfb1365e88a94f48d27f63df3b4e003379073dc4bf0b38aa02a6430
ebd3554b16a492b8a69332a83367e4b137150081de08
~~~

At 24 use $v=1-K^{\otimes12}u$. Read consecutive low-first
512-trit blocks of $u$ in order $A,B,B,A,B,A,A,C$, where each
block is the low-first ternary expansion, zero padded,
of its hex integer below. For role zero gather
$(0,2,4,8,18,19,20,21,22)$; role one replaces 8 by 6.
Complete both orders with unused bits increasing.
Each role has $(L_j,P_j)=(249301,9492)$.

A
~~~text
78bf1c4fc2e067e0ab33be95a5553effc46bbbf4d21f8feff2fcd329e208f50b
645f2a3646265e85133e05999f68a2040417b5e868a866f56149d278dc3907fe
db63e648846de3c2b3a67d471523143445376f4a19628b16e07d8b55c8a53f31
d56fdb17a74
~~~
B
~~~text
afebb6fec49a067351b9ff674f6d178b8680a119e76f283182a7f409fb08ef3a
50acd460bf4b72e0c7ddd4d62c03c40013c402cc9b3dff03dc5b811a5c600b89
514806657f534f0b522e1712d036c9bd17dd27a2ecf66d50d892917b99171784
97a6f0bb5e6
~~~
C
~~~text
7b516b8505700b438cf18fd40af4bae983f2bb4c2007e78ad4697afcea399090
59bc3ef1b8161b6257ac28272f2c7ff13a4dbe89a27defe2213434c3bfda0c57
56ae90cfc6648ba4e0d819f471ae2ad38655867939546fc4467dfe7a03a3c210
c54482dcdee
~~~

### Tiered addressed bank

After the wider rows retry their widths and upper $n$
guards, recomputing $t$ with the reserve below.
Accept seeds by joint metadata length. Use $r=16368$. First hits in
successive 4092-point groups have types $0,1,2,3$ and
12-bit local IDs. Escapes have type 4 and 29-bit IDs.
Every prefix is a union of scalar orbits, so seed
normalization preserves every word's type. The signed moment bound above at the four prefixes
uses roots $(1,3,5,8,11),(2,4,7,11,15),(4,8,12,19,26),
(6,11,24,25,26)$. The respective miss bounds $m_i$
are $(772,114,50,34)/10000$.

With $c=\operatorname{bitlen}N$, write counts of types
1 through 4 in $c$ bits each, deriving type 0 by
subtraction. Colex-rank the position sets in type
order among remaining words, least radix first. Write the joint ordinal with seed low
on role zero, using $\operatorname{bitlen}(G^{1-j}\binom{N}{n_0,\ldots,n_4}-1)$
bits for role $j$. Append IDs in word order.
For $q=(945,67,6,2,4)/1024$, the multinomial is at
most $\prod_t q_t^{-n_t}$. Each ID width minus $\log_2 q_t$
is at most the respective entry of $f=(97/8,16,39/2,21,37)$
by eighth powers. The joint expected linear cost is at most
$2N\mu$, where $\mu=f_0+\sum_i(f_i-f_{i-1})m_i=250519/20000$ here.
Choose first seed with $J_0+J_1\le R$ for
$R=8c+\operatorname{bitlen}(G-1)+2+\lfloor2N\mu\rfloor$.
Use the shared reserve split and padding. Unrank the
directory. Word $i$ is at offset $12i+17e_i$ after it
for $e_i$ earlier escapes.
Skip unoccupied IDs using 12 in place of 13 in the
head bound. Decode labels via type and local ID.

Repeat tiered rows with $p=V_s=3467343337,k=5,g=2,h=14$
and $m$ consecutive slots of $512/m$ keys.
At $m=32,a=2774591820$ use
$(1,3,5,7,10,14,16),(1,4,7,9,13,18,21),
(3,7,11,14,18,25,44),(6,11,15,22,37,38,49)$.
Use miss numerators $(38010,2104,546,297)$ over $10^6$
and fees $(772,1076,1365,1535,2606)/64$.
At $m=64,a=3105541347$ use
$(1,3,5,7,9,12,16),(2,4,7,10,15,20,23),
(4,8,12,16,21,27,37),(7,12,19,22,37,47,49)$.
Use miss numerators $(29003,1552,407,237)$ over $10^6$
and fees $(771,1100,1394,1570,2627)/64$.
For both, $q$ consists of consecutive differences of
$(1,m_1,m_2,m_3,m_4,0)$. Check fees by 64th powers.

### Fund tiered rows from the state allowance

After zero-allowance tiered trials retry those banks with
$u=\min(12N,\lfloor\tau(n)\rfloor)>0$ and the same upper
length guards. Keep the same seed fit test $J_0+J_1\le R$.
Each word uses at least 12 bits, so $J_1\ge12N\ge u$ and
$J_0\le R-u$. Reserve capacities $R-u,R$ on zero and one.
Split $R-u$ input literals after $R-u-J_0$ bits, giving
$J_0$ to one. Its metadata and literals fit in $R$ since
$J_0+J_1\le R$. Pad each role to its public capacity.
Use $t=n-19\sum_{j\in D}2^j-R+u\ge0$, requiring child
states $t,\le t$. States are $n,\le n+u$. Use the same
mask and routing rules with these capacities. The metadata
head bound is $2R-u-12(2N-\sum P)$, plus the same data
reads and uploads. Keep old trials on ties.

## Lane counts

Counts $(L,P_2,P_4)$ are $(2923,256,147),(2437,199,117)$
at eight and $(895,69,44),(7642,782,470)$ at seven and nine.
The second width-16 quad has $(L,P_4)=(2305,113),(3030,151)$.

### Banked omission labels

For $(p,b,d,A)$ try $1\le h\le\min(p,b-1)$,
$0\le a\le p-h$. Each bank has $G=2^a$ consecutive
$D=2^h$-frequency blocks over $[0,Q)$, $Q=2^b+1$.
From $L_0=G$ use $L_{i+1}=\lfloor L_i(D-i)/(Q-i)\rfloor$
until $L_r=0$. Choose the least unused label missing
from the most live blocks. Each live block has at most
$D-i$ unused labels, giving the average bound.
Pad to $r$ with least unused labels.

Try $1\le k\le r$. The first $k$ labels are primary.
Put $m=r-k$, $s=L_k$, $B=\operatorname{bitlen}(s)$,
$w=\operatorname{bitlen}(k-1)$, and $\operatorname{bitlen}(0)=0$.
Exceptional blocks contain all primary labels. Store
their count $i\le s$ in $B$ bits and an ordinal of width $H_i=\operatorname{bitlen}[\binom Qr\binom rk P\binom Gi A_i-1]$.
Rank union, primary subset, secondary permutation,
exceptions, secondary code, low first. For sorted
secondary use $P=1,A_i=m^i$ ($m^0=1$) and first absent.

Also try greedy secondary order if $s\le1024$. Use $P=m!$,
$A_i=F_k(i)$, $F_r(e)=\mathbf1_{e=0}$ and
\[
 F_j(e)=\sum_{u=0}^{\lfloor e(D-j)/(Q-j)\rfloor}\binom eu F_{j+1}(u).
\]
Rank $u$, subset in live order, then $F_{j+1}(u)$. Removed
blocks use that label. Rank permutations lexicographically.
Store $w$-bit first absent sorted primary indices in block
order, skipping exceptions. Delete chosen labels. Pad to
$K=B+\max_{i\le s}(H_i+w(G-i))$. Send occupied bank headers,
then selected indices in array order and selected ranks.
Decode first. For $H=B+\max_{i\le s}H_i$, ranks $r_j$,
\[
 J=K2^{p-h-a},\quad V=b(A+2^{p-d})
 +H2^{p-d-h-a+r_{h+a}}+w2^{p-d-h+r_h}.
\]
Use ordinary occupancy and rank drop. Charge work.
Try $(h,a,k)$, sorted first.

Try sorted tiers of size $q=2,3,4$, with $2\le m\le
\lfloor r/q\rfloor$, $L_q\le32768$, $L_{mq}\le1024$.
First use $(m,q)=(2,2),(2,3),(2,4),(3,4),(3,3)$ then
other pairs in lexicographic order.
Store counts $i_j$ at step $jq$ in
$\operatorname{bitlen}(L_{jq})$ bits each, then the ordinal.
Take $i_0=G$ and bound each count by $q$ recurrence
steps from its predecessor.
Rank union, tier subsets of remaining labels, final
permutation, nested survivor subsets and trace, with radix
\[
 \binom Qr(r-mq)!F_{mq}(i_m)
 \prod_{j=1}^m\binom{r-(j-1)q}q\binom{i_{j-1}}{i_j}.
\]
At fixed $i_m$ maximize the header by raising each
earlier $i_j$ in order to $L_{jq}$: each binomial is
monotone while its lower index is at most half its
upper index. Enumerate final counts and bound trace
tables by $L_{mq}$.
Let $H_i$ be count plus ordinal width. For $q=2,4$,
store first absent indices in block order, in $w=\log_2 q$
bits each, skipping final survivors. Membership determines
the tier. Use $K=\max_i[H_i+w(G-i_m)]$.
With $M_v=2^{p-d-v+r_v}$ the metadata bill is
$\max_i[M_{h+a}H_i+w\min(M_h,M_{h+a}(G-i_m))]$.
Affine projections give equal selected blocks per bank.
The bound is monotone in both occupancy counts.

For $q=3$ try consecutive groups of $g=2^c$ blocks,
$1\le c\le\min(5,a)$. Pack their indices outside final
survivors as base-three digits, low block first. The decoded
header gives every group's live count and prefix offset
via $f(l)=\operatorname{bitlen}(3^l-1)$ for $l$ digits.
Read and send each occupied group once, in array order. Define
$\eta=\min_{1\le e\le g}(f(g)-f(g-e))/e$.
A group with $e$ final survivors saves at least $\eta e$
bits, so use $K=\max_i[H_i+(G/g)f(g)-\lceil\eta i_m\rceil]$.
Use metadata bill $M_{h+a}\max_i H_i+M_{h+c}f(g)$,
charging group addresses and radix decoding.

At $(p,b,h,a)=(27,9,8,19)$ shift position $i$ by
common $z_i$ mod $Q$. Use labels $0,\ldots,r-1$,
$(q,r)=(2,24),(4,20)$. Let $S_j$ count blocks with all
first $j$ labels. Independent uniform shifts give
$\mu_j=G\sum_{k=0}^j(-1)^k\binom jk(1-k/Q)^D$.
Tier masses $\rho_i=(\mu_{iq}-\mu_{(i+1)q})/G$ use
$\mu_{r-q}/G$ in the final tier. Set $B=10^9$,
$m_i=\lceil B\rho_i\rceil$ for $i>0$, $m_0=B-\sum_{i>0}m_i$.
Let $c_i$ be least with $2^{c_i}m_i^{16384}\ge B^{16384}$.
$S=c_0G+\sum_{i=1}^{r/q-1}(c_i-c_{i-1})S_{iq}$.
$P=\lceil\mathbb E S/(1-\mu_r)\rceil+1$.
Accept score $S+P S_r\le U=\mathbb E S+P\mu_r<P$.
Try 16 seed ordinals $(17+jw)\bmod Q^D$, $w$ least above
$Q^D/17$ coprime to $Q$. Otherwise minimize conditional
expectation position by position, least on ties. For $v$
unfixed positions and $k$ missing labels use the same
inclusion-exclusion with $(j,D)=(k,v)$; sum over blocks and tiers.

The nested subset rank has class size
$\le\prod_i(B/m_i)^{n_i}\le2^{S/16384}$ by its probability
under masses $m_i/B$ and tier counts $n_i$. Store ordinal
of shifts, 20-bit counts and $\lceil U/16384\rceil$ bits for
class rank ($H=386575,89010$). Append $\log_2 q$ bits per
block for the first absent label index in its tier. With $w'=\log_2q$,
$J=H+w'G$ and charged metadata $H+w'M_h$. Restore
then subtract addressed shifts. All extra work is charged;
parameters are fixed.

For $p=27,b=9$ permit these larger $h$ only for shifts,
with $a=27-h$, $R$ phases and $f$ labels per phase.

| $h$ | $q$ | $f$ | $R$ | seed bits | count bits each | rank bits | $H$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
|9|4|48|1|4610|19|196340|201159|
|10|16|160|1|9219|18|66027|75408|
|11|128|512|2|36876|17|31573|68568|

Reuse $R$ independent shift vectors across all blocks.
Order $r=Rf$ pairs by phase then label. A pair is absent
if its label is missing under its phase's shift.
For $j=tf+k$, $0\le k<f$, use $\mu_j=G\pi_f^t\pi_k$,
where $\pi_j$ is the inclusion-exclusion fraction above.
Independence across phases and linearity across blocks
give the same entropy and penalty bounds.
Encode shifts in base $Q$, first phase and position least
significant. At $h=9$ retain conditional minimization.
At $h=10,11$ scan the same cycle modulo $Q^{RD}$.
At $h=11$ initialize its stride with base-$Q$ digits
$s_i\bmod Q$, $i=1,\ldots,RD$, high first, where $s_0=1$ and
$s_{i+1}=48271 s_i\bmod2147483647$. Raise to coprimality.
Since $q\mid f$, the tier gives the phase. Restore the
omission then subtract that phase's shift; bills are unchanged.

Generate $k$-wise shifts via independent degree-$<k$ polynomials
in CRT extension fields, evaluated on the first $D$ base-prime
ordinals. Use the lowest digits representing each CRT modulus
(one digit for a prime). Vandermonde gives uniform independent
residues at any $k$ positions. Seed coefficients are least
significant first within field, CRT order then phase.

For $p=28,b=14,a=p-h$ allow both widths:

| $h,q,r,k$ | Moduli of the fields over $5,29,113$ | seed | $H$ |
|---|---|---:|---:|
| $13,2,16,48$ | $X^6+X+2,X^3+X+4,X^2+3$ |2024|26760|
| $14,4,32,96$ | $X^7+X+1,X^3+X+4,X^3+X+1$ |4924|20229|

For multiplicity $x$, $x-\binom x2+\binom x3\ge\mathbf1_{x>0}$.
For $j$ labels multiply these nonnegative majorants. Since $3j\le k$,
joint factorial moments give
$\mu_j=G\sum_l[z^l](z-z^2/2+z^3/6)^j(D)_l/Q^l$
as an upper bound, with $(D)_l$ falling factorial.
Use these bounds for entropy masses and in place of actual means
in the score (tier costs increase). Counts use $\operatorname{bitlen}G$ bits.
Scan all seed ordinals by the coprime stride until score $\le U$.

For $p=27,b=9,h=11$ add a shorter two-phase seed with
$k=172$ for each phase, CRT moduli $27,19$, and extension
polynomials $X^7+2X^2+1,X^3+X+1$ over $3,19$.
For $j$ labels use degree $m=6$ unless specified. Let $A$ count absent labels and
$\lambda=\lfloor100j(1-1/Q)^D\rfloor/100$.
Then $\mathbf1_{A=0}\le F(A)^2$, where
\[
 F(A)=\frac{\sum_{u=0}^m(-1)^u\binom Au\sum_{v=0}^{m-u}\lambda^v/v!}
                 {\sum_{v=0}^{m}\lambda^v/v!}.
\]
Expand the square in $\binom Au$, $0\le u\le2m$, using differences.
Each mean equals $\binom ju$ times the probability of zero hits
in a specified $u$-label set. Bound it below and above by
$\sum_{v=0}^{s}(-1)^v\binom Dv(u/Q)^v$ at $s=k-1,k$,
clipped to $[0,1]$, by Bonferroni and $k$-wise uniformity.
Take the endpoint matching the sign of each coefficient to
upper bound $\pi_j$; multiply phase bounds as above.
Use the increasing tier costs and same score rule. Seed 8201,
17-bit counts and ordinal 32686 give $H=41006$.
For the new CRT rows initialize stride with binary digits
$s_i\bmod2$ from the earlier recurrence, through seed width;
reduce modulo seed cardinality then raise to coprimality.
Keep ranks, inverse and bills; charge all work.

Also permit $(p,b,h,a)=(28,14,15,13)$ and use the same squared missing
count with $k=92$ and one phase, fields
$X^7+X+1,X^4+2,X^3+X+1$ over $5,29,113$.
For $q=16,r=128$ the seed is 5166 bits, count widths 14,
ordinal 4712 and $H=9976$.

Also try tier sizes $(16,16,16,16,64,64)$ with $m=5,k=80$ and seed 4492.
The widths rise from four to six after the first 64 labels.
In the entropy score add $2\cdot16384 S_{64}$ before
choosing the no-final-survivor penalty. Use a combined
ordinal and extra-index budget 4599. With five 14-bit
counts, ordinal width is $4599-2S_{64}$. Store tier-local
indices by block order. Read $H-2S_{64}$ bits ($H=9161$).
Its nested sets give tiers and widths; prefix sums give
addresses. At most $2S_{64}$ excess index bits are sent,
so $J=H+4G$, metadata probes and reply $\le H+4M_h$.
Charge addresses, inversion and search.

Also permit $(p,b,h,a)=(28,14,16,12)$ with these fields, one phase and $(k,m,q,r)=(118,4,64,768)$. Include a
terminal survivor tier and replace the penalty by a
$57\cdot16384 S_r$ escape charge. Use the upper mean as
the score cap. Its scaled ceiling is 5648 bits.
Use twelve 13-bit counts and a 6626-bit seed, then
ordinal width $5648-57 S_r$. In each escape use four
unshifted 16384-coefficient words. Store least missing
labels in radix $Q$, earliest least significant, in
57 bits because $Q^4<2^{57}$. Append these escape fields,
giving $H=12430$. Keep six-bit indices for all blocks,
zero on escapes. Send all $H$ plus addressed indices,
and invert escaped words without subtracting a shift.

Also allow these shifted rows with $a=p-h$, one phase
and squared missing count degree $m=4$:

| $p,b,h$ | $k,q,r$ | seed bits | $H$ |
|---|---|---:|---:|
| $20,8,9$ | $60,16,192$ |961|2287|
| $20,8,10$ | $112,64,256$ |1794|3655|
| $23,11,12$ | $64,16,224$ |2017|3384|
| $26,14,15$ | $64,16,224$ |3594|4970|

For $Q=257$ use $X^2+3$ over $257$; for $Q=2049$
use $X^8+X^2+2,X^2+1$ over $3,683$. Project to the
constant digits and CRT. For $Q=16385$ keep the fields above.
Count widths are $\operatorname{bitlen}G$. At $(20,8,10)$
use radix escapes as for $(28,14,16)$, with 33 bits for four
256-coefficient words and combined reserve 1817. Others use
the no-final-survivor score and fixed tier-local indices.
For all shifted rows drop negative increments only in upper means.
Also try the least membership-bitset tie rule for the
least-rank span at these fixed shapes.

Also permit $(p,b,h,a)=(27,9,12,15)$ for shifts. Use $q=512$, independent
42-wise CRT seed groups over $27,19$, with fields
$X^8+X^2+2,X^3+X+1$ over $3,19$. Group seed vector $z_i$
serves two successive palettes: shifts $z_i,z_i+i$ mod $Q$.
Use the first absent label in $[0,511]$ in phase order.
If all palettes fail, use a short-block escape below.

For one label let $Z$ count hits.
$K_i^m(x)=[t^i](1-(Q-1)t)^x(1+t)^{m-x}$ is orthogonal
under $\operatorname{Bin}(m,1/Q)$, squared norm $N_i^m=\binom mi(Q-1)^i$, by products of centered Bernoullis.
Normalize $F(x)=\sum_{i=0}^{20}K_i^{D-1}(-1)K_i^{D-1}(x-1)/N_i^{D-1}$
to $F(0)=1$. Use the iid mean $L$ of $(1-Z)F(Z)^2$,
rounded down at $10^{-14}$. This degree-41 minorant
of $\mathbf1_{Z=0}$ gives the lower void bound.

A pair's hit indicators $B_i$ have rates $a_i/Q$, $a_i=1$
at at most eight positions (one residue of $i\bmod Q$),
$2$ elsewhere. Discard secondary hits to make exactly eight.
The elementary symmetric polynomials $e_j(a_i-QB_i)$
are orthogonal under independence, with squared norm $N_j=e_j(a_i(Q-a_i))$
and value $e_j(a_i)$ at zero. Normalize their combination
with weights $e_j(a_i)/N_j$, $j\le21$, to value one at zero.
Its square (degree 42) bounds absence, with mean
$U_2=(\sum_j e_j(a_i)^2/N_j)^{-1}$ rounded up at $10^{-14}$.
Bonferroni gives $\pi_j=1-jL+\binom j2 U_2$ at $j=512,1024$.
Multiply across groups to bound $\mu$.

For $R$ groups include terminal mass $\mu_{1024R}/G$.
Scan the CRT stride for score $S+16384e S_{1024R}$ at most
the upper mean $U$ using positive combined increments.
Store seed, $2R$ counts, rank of width
$\lceil U/16384\rceil-e S_{1024R}$, then escape fields.
Use nine index bits per block, zero on escapes.
For $(R,e)=(21,144)$ use sixteen 256-digit words per escape,
nine bits each for least absent label in $[0,256]$.
Seed 22424 and budget 137038 give $H=160134$.

For $(R,e)=(17,28)$ gather 256-digit escape words in order.
With $N=16 S_{1024R}\le80000$, use one CRT shift and
$(q,r,k)=(2,18,54)$ via $X^6+X+2,X^2+1$ over $3,19$.
Apply cubic bounds and usual penalty at $G=N$.
Terminal fraction $<1/26000000$ and raw mean per word
$<.74\cdot16384$ give ordinal width $3N/4$.
Use 973 seed bits, eight 17-bit counts, rank and $N$ indices;
if empty send 1109 zeros. Outer seed 18153 and budget
135387 with the 1109 reserve give $H=155193$.
Send $H$ and addressed nine-bit indices. Restore escaped words
via the header, others via tier, then undo applicable shifts.
Charge all work; dimensions are fixed.

### Shift samplers with auxiliary couplings

Use $a=p-h$ and degree-$<k$ polynomials over $\mathbb F_{2^h}$ on the
first $D$ binary ordinals. Reduce values mod $Q$, with
each residue probability $\le2^{-b}$. For a prefix of $j$
labels, reassign nonhits to raise each hit rate to $2^{-b}$
since $j\le2^b$. Independent proof-only coins preserve
$k$-wise independence and can only increase occupancy.
For $u$-label subsets use $u2^{-b}$ in both moment bounds.
Keep $\lambda$ and the score rules.

| $p,b,h$ | $k,m,q,r$ | $H$ | escape bits |
|---|---|---:|---:|
|20,8,9|60,4,16,192|1888|0|
|20,8,10|110,4,128,256|2235|33|
|23,11,12|64,4,16,224|2138|0|
|26,14,15|64,4,16,224|2336|0|
|28,14,15|80,5,16,256|5871|0|
|28,14,16|118,4,128,1024|4377|57|

Field polynomials for $h=9,10,12,15,16$ are $X^h+f$,
$f=X+1,X^3+1,X^3+1,X+1,X^6+X^2+X+1$ respectively.
Use $hk$ seed bits, radix escapes above, and the same
seed cycle (adjust stride to odd).

For the $p=27,h=12$ nested escape also try 18 paired
groups, each from a degree-$<42$ polynomial over the
prime $P=69767=136Q-1$. Evaluate at $0,\ldots,D-1$
then reduce mod $Q$. One residue has weight $135/P$,
the rest $136/P$. Augment a single hit to rate $136/P$.
Thin pair hits to rates $135/P$ on eight positions, $271/P$
elsewhere, using the same maximum-overlap argument.
For the single Krawtchouk calculation replace factors
$Q-1,1$ by $P-136,136$, and use binomial rate $136/P$
and norms $\binom mi(136(P-136))^i$. For the pair use
denominator $P$ and $a_i=135,271$ respectively.
Use independent proof-only coins and the same degree bounds.
Seed 12165, reserve 135488, 36 sixteen-bit counts and
1109 fixed bits give $H=149338$. Retain the escape leaf.
Use base-$P$ seed digits by ascending coefficient, first group low. Keep the CRT stride rule.
Charge all work.

### Refine the shifted survivor bounds

In the binary augmented model also try $(p,b,h,k,q,r)$
equal to $(20,8,10,104,128,256),(28,14,16,108,128,896)$
with the same escapes. For a $u$-label subset, hit rate
$z=u2^{-b}$. Use both Bonferroni and orthogonal void bounds.
For the latter lower bound use $(1-Z)F(Z)^2$ as above,
use factors $2^b-u,u$, norms
$\binom mi[u(2^b-u)]^i$, degree $\lfloor(k-1)/2\rfloor$
in $F$ and binomial rate $z$.
Upper bound by $[\sum_{i\le k/2}\binom Di(z/(1-z))^i]^{-1}$
from the normalized square with equal odds.
Use the tighter endpoints on a $10^{-40}$ grid, rounding
outward (strictly down for Bonferroni lower); $u=0$ exact.

For $j$ labels let $X$ count misses and $B_i(X)=\binom Xi$,
$i=0,\ldots,5$. Reference means $m_u$ use $\binom ju$
times $(1-u2^{-b})^D$ rounded down at $10^{-48}$.
Let $R_u$ be the maximum distance from $m_u$ to either
certified moment endpoint. Expand $B_iB_j$ in the binomial
basis, and apply $m_u,R_u$ to get matrices $M,E$ respectively.
Set $s_i=\max(1,\lfloor\sqrt{M_{ii}}\rfloor)$,
$D_i=s_i\sum_j E_{ij}/s_j$. Try
$c=(M+\gamma\operatorname{diag} D)^{-1}e_0$ for
$\gamma=0,1/256,1/16,1,16$, skipping singular or $c_0=0$.
Square $\sum_i c_iB_i/c_0$ and use the least signed
moment upper bound. Each square is one at zero. Combined reserves are 1013,2345, giving $H=2075,4164$.

At $(27,9,12)$ also use twelve groups of three palettes
over $P=69767$, $k=60$, shifts $z_i,z_i+i,z_i+2i$.
For $u\le4$ distinct phase-labels, collisions of any pair
occur at at most eight positions (slope differences units).
Thus the sum of distinct-residue deficits is at most
$8\binom u2$. Lower void bound by augmenting hits to
$136u/P$ and the degree-29 normalized $F$.
For an upper bound thin hits with $\nu_i$ distinct residues
to $(136\nu_i-1)/P$. Write $z=(136u-1)/P$,
$\ell_0=135/(P-135)$, $\ell_1=z/(1-z)$.
Their odds have sum at least $D\ell_1-8(136/P)\binom u2/(1-z)^2$
by the derivative of $t/(1-t)$. For $u>1$ take
$m=\lceil 8(136/P)\binom u2/((1-z)^2(\ell_1-\ell_0))\rceil$.
Each elementary symmetric sum is at least that for $m$
low odds $\ell_0$ and $D-m$ high odds $\ell_1$: reduce to
that sum, then shifting pairs toward extremes decreases
their product at fixed sum. By orthogonality of individual
products of centered hits the upper void bound is the
reciprocal sum of those elementary symmetric sums through 30.
Round low/high void bounds outward at $10^{-14},10^{-20}$ respectively.
Use the minimum of the two even Bonferroni upper sums
through orders two and four on missing labels, products
across groups, and the nested escape format with $e=28$.
Combined reserve 134711 and seed 11585 give $H=147981$.

## Fund rows and code the remainder

For $n\le2^{25}$ try one or two nonpartitioned rows with
nonincreasing $p_i\in[13,21]$, $b_i\in[6,20]$.
Use guarded extended, repaired, grouped and banked trials.
$(J_i,V_i)$ exclude uploads and literals; canonical $J_i=2^{p_i}$.

For eligible extended layouts and companions try nonempty
prefixes longest first and zero to two banked replacements
in position/trial order, from their codes or grouped trials.
Use one span permutation per code and packet width.
Also try the least-rank proper span with $h$ columns,
ties by pivot order, first $h$ columns forward.
For shifted $p=27$, move eight columns of a rank-four span
forward; pick least membership bitset (bit $i$ for message $i$).
For $h>8$ append first $h-8$ remaining columns of its
least-bitset rank-five containing span with enough columns.
All moves stable; skip absent spans or unguarded tables.
Above $2^{30}$ cap $a$ at 14 outside the
multi-tier trials. Require max width $\ge13$.

Set $p=\max p_i,J=\sum J_i,V=\sum V_i$. Try
$u=0,\min(J,\lfloor\tau(n)\rfloor)$ in order. Put
$L=J-u$ literals on zero, then $b_i2^{p_i}$ data per row.
On remaining $t\ge0$, try ordinary width sixteen at
zero reserve ($t\le2^{20}$), then guarded seven-, eight-,
nine-factor children (width $\le p$, zero allowance,
old menus). Try finite-layout.md extended plans and
companions at width $d'\le p$ with $T'=W'-2d',C'=W'$.
For $t\le2^{25}$ try one further funded layer at smaller
width with $u=0$. Child states $t,\le t$ yield total $n,\le n+u$.

Use uniform $p$-bit shares $x,x+a$ for row ordinal or
child shift $a$, zero for literals. All roles use low
original bits before reindexing. Send rows, prefix,
child in order. Fixed states and uniform shares give
complete-view privacy.

Use $T=L+V+T',C=L+V+C'-2d'+2p$ (ordinary child:
non-upload reply bill for $C'-2d'$). Minimize $\max(T,C)$
after prior tensors. Ties by class (one row, two rows,
recorded), lexicographic widths/digits/trials or recorded
layout/replacement, then $u$ and child. Charge the product
of two polynomial menus, with
$2^{3d}\operatorname{poly}(\ell)$ per recorded/extended
code, $3\xi<\theta$. Other guards are finite.
The recorded lead costs $\Omega(n^\theta\ell^\xi)$
by finite-layout.md; palette eventually wins.
