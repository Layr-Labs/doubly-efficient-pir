# Sixty-four-record coded option

Use $G=\mathbb F_2^3\times\mathbb F_2^3$ with ordinal $x+8z$,
$\chi_u(v)=(-1)^{u\cdot v}$, $\varphi(x,z)=(-1)^{x\cdot z}$,
and $J(x,z)=(z,x)$. Transformations are unnormalized Walsh
over the odd residue ring, with inverse divided by 64.

In ordinal order $A=(0,1,3,6,7,4,5,2)$ satisfies
$(z+w)\cdot(A(z)+A(w))=1$ for $z\ne w$ (28 pairs).
For input bits $a,b,c$ the output bits are
$a+b+c+bc,b+c+ac,c+ab$ over $\mathbb F_2$.
Put $S=\{(A(z),z)\}$ and $q=4\mathbf1_S$.
Walsh conjugation of multiplication by $\varphi$ is $K$
with kernel $\varphi(u+v)/8$: summing over one vector
gives $\widehat\varphi=8\varphi$. Transforming in $x$ only,
$\widetilde{Kq}(c,z)=\widetilde q(c,z+c)$, as summing
$(-1)^{x\cdot(c+z+w)}$ keeps only $w=z+c$ with factor eight.
Now $\widetilde q(c,z)=4(-1)^{c\cdot A(z)}$. The terms add to
eight at $c=0$ and cancel elsewhere by the table's property.
Hence $q+Kq=1$ and its inverse transform $f$ satisfies
$f(v)+\varphi(v)f(v)=\mathbf1_{v=0}$.

Use 64 digits $D_i$ of $b$ bits in ordinal order, low bit
first, modulo $Q=2^b+1$. Role zero represents $F=\widehat D$
and one $G_1=\widehat{\varphi D}$. For target $D_i$ use masks
$r,r+Ji$ with uniform $r$, selecting their respective
translates of $S$. Translating the identity by $i$ and summing
against $D_v\chi_r(v)$ uses
$\varphi(v+i)=\varphi(v)\varphi(i)\chi_{Ji}(v)$ and gives
\[
D_i=\frac{\chi_r(i)}{16}\left(
\sum_{s\in S}\chi_s(i)F_{r+s}
+\varphi(i)\sum_{s\in S}\chi_s(i)G_{1,r+Ji+s}\right).
\]
Normalize the residue and extract the requested bit.

## Fields and counts

At $h=0$ store canonical $b+1$-bit fields, $J_0=64$,
and send eight in frequency order, $P_0=R_0=8(b+1)$.
For $1\le h\le5$ use consecutive $2^h$-entry blocks.
Choose the least absent label in $[0,2^h]$ in $d_h=h+1$
bits, $J_h=d_h2^{6-h}$, requiring $b\ge h$.
At $h=6$ use the first absent of $-1-t,-1+t$, in this
order for $1\le t\le32$, with $J_6=d_6=6$.
These 64 distinct candidates sum to $-64$ modulo $Q$,
but both spectra sum to $64D_0$ with $D_0\ne-1$.

Store 64 $b$-bit deletion ranks followed by labels.
For $h\le3$ graph points have distinct block ordinals
from their $z$ bits. For $h\ge3$ all high $6-h$ bits
of $z$ occur equally. XOR preserves the occupancies.
Put $B_h=2^{\min(3,6-h)}$, $g_h=8/B_h$,
$e_h=\lceil\log_2(g_h+1)\rceil$.
In occupied blocks read the label and selected ranks.
Send ranks increasing by frequency, then the $e_h$-bit
count needing increment at the high end of increasing
rank order (ties by frequency). The client repeats the
order and increments that final interval. Use increasing
block order, with per-role probes and reply
$P_h=8b+d_hB_h$, $R_h=8b+e_hB_h$.

## Funding and selection

Use $b=\lfloor(n-2J_h)/64\rfloor\ge\max(1,h)$ and
$s_f=n-2J_h-64b$. The first two $J_h$ input segments
are literals on zero, one, then the digits and suffix.
Use a literal suffix on zero if $s_f<12$, otherwise
the four-record option with no extra uploads. Its probes
$T_f$ and reply bits $D_f$ are each at most $s_f$.
Suffix states are $s_f,\le s_f$. Store and send ordinary
fields, prefix, suffix, so states are $n,\le n$.
For four-record suffix targets embed its two-bit shift
in six low-aligned bits, for ordinary targets use $Ji$,
for literals zero. Give each role its full uniform mask,
with the shifted pair as above. The suffix consumes the
low two bits. Answer all parts. Each role's deterministic
local view with its uniform mask has the same law for
every target.

Choose minimum $W_{64}=\max(T_{64},C_{64})$ with
$T_{64}=2P_h+2J_h+T_f$, $C_{64}=2R_h+2J_h+D_f+12$,
ties by increasing $h$. Fixed-size signed sums, arithmetic,
sorts, reads and all addresses cost $O(n\ell)$ in setup and
online, with the suffix included. Since the certificate is
linear eventually, the main palette wins.
At $h=6$, $n=1024,4096$ use a 52-bit suffix and pairs
$(296,302),(1064,1070)$. At $n=10000$ use $b=156$,
four literal suffix bits and $(2524,2532)$.

## Packed label groups

Use tensor-cancellation.md label groups and mixed-radix
threshold packets on this graph, keeping six-bit masks
and the eight selected original frequencies. In the
$h=4,g=4$ trial use high row masks $(9,2)$ and complete by
the increasing independent unit masks. The graph yields
counts $2,2,4$ by its table. Pack four labels in one 17-bit
group, giving both $J_h$ and the label probe charge; the
threshold product $3\cdot3\cdot5$ takes six bits.
At $h=5,g=2$ use original order, counts $4,4$, one 11-bit
label group, and five reply bits from product $5^2$.
Require $b\ge h$, fund with the actual $J_h$, and keep the
same suffixes and read order. Decode the threshold packet
before deletion inversion. Both trials charge maps,
buffers, field transfers and addresses as above. Try them
after original $h$ trials in ties.
At $n=290$ use $b=4$, $h=4$ and no suffix, states $n,n$,
$T,C=132,122$ (the older format needs 40 prefix bits).
At $n=342$ use $b=5$, $h=5$ and no suffix, states $n,n$,
$T,C=124,124$ (the older format needs 24 prefix bits).
