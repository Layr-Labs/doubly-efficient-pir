# An asymmetric sixteen-record coded option

Use $G=\mathbb F_2^2\times\mathbb F_2^2$, ordinal $x+4z$,
$\chi_u(v)=(-1)^{u\cdot v}$, $\varphi(x,z)=(-1)^{x\cdot z}$,
and $J_0$ exchanging the two vectors. Over $Q=2^b+1$
the unnormalized Walsh transform has $\widehat\varphi=4\varphi$
by summing over $z$. Walsh conjugation of the phase is
$K$ with kernel $\varphi(u+v)/4$. Set $q_0=1-\varphi$,
$q_1=4\mathbf1_{\{0\}}$. Then $q_0+Kq_1=1$ and the
inverse transforms satisfy $f_0+\varphi f_1=\mathbf1_{\{0\}}$.
The first support is $S=\{5,7,10,11,13,14\}$.

Store $F=\widehat D$ and $G_1=\widehat{\varphi D}$ on zero
and one. For digit $i$ use uniform masks $r,r+J_0i$.
Select $r+S$ and $r+J_0i$. Multiply the translated point
identity by $D_v\chi_r(v)$ and sum, using
$\varphi(v+i)=\varphi(v)\varphi(i)\chi_{J_0i}(v)$:
\[
D_i=\chi_r(i)\left(\tfrac18\sum_{s\in S}\chi_s(i)F_{r+s}
+\tfrac14\varphi(i)G_{1,r+J_0i}\right).
\]
The inverses have denominator 16, a unit. Normalize
the residue and return the requested bit.

## Charges and funding

For $h=0$ use canonical fields, $J=16$ per role and
ordinary combined probes/replies $P=R=7(b+1)$.
For $1\le h\le4$ require $b\ge h$, using consecutive
blocks of $2^h$ entries. Rank by least missing label
in $[0,2^h]$ with $a=h+1$ bits. At $h=4$ also try
$a=4$: use the first missing of $-1-t,-1+t$ for
$t=1,\ldots,8$ in that order. All sixteen are distinct
and sum to $-16$ modulo $Q$, but each spectrum sums
to $16D_0$ with $D_0\ne-1$. Thus a candidate is absent.

Use $b$-bit ranks then labels, $J=a2^{4-h}$. Count
positive occupancies $g_1,\ldots,g_B$ of $S$ and
$\{0\}$ with roles separate. XOR preserves counts.
In increasing block order read selected ranks and
label. Send ranks by frequency and the count needing
increment, which the client applies at the end of
increasing-rank order (ties by frequency). Then
$P=7b+aB$, $R=7b+\sum_j\lceil\log_2(g_j+1)\rceil$.

Try $b=\lfloor(n-2J)/16\rfloor\ge\max(1,h)$, then
$s=n-2J-16b$. The first two $J$-bit prefixes go to
their roles, then digits and suffix. Try literal or
four-record suffix. Store and send ordinary fields,
prefix, suffix. The states are $n,\le n$. Use the
ordinary shift $J_0i$, the low-aligned suffix shift
for coded suffix targets, zero for literals. The suffix
uses low two bits. Both uploads use four bits, both are
marginally uniform, and all parts answer deterministically
from their mask and state. This gives complete-view privacy.

Use $W_{16}=\max(P+2J+T_s,R+2J+D_s+8)$ with suffix
uploads omitted from $T_s,D_s$. Ties by increasing $h$,
short $h=4$ first, then literal before coded suffix.
Constant-size transforms, addressed operations and exact
rank scans cost $O(n\ell)$ in setup and online.
The linear certificate eventually loses to the main plan.

At $a=h=4$, $J=4$ and occupancies six and one give
threshold fields of three and one bits. With literal
suffix the exact trials are:

| $n$ | $b$ | $s$ | Probes | Communication |
|---:|---:|---:|---:|---:|
|248|15|0|121|125|
|256|15|8|129|133|
|264|16|0|128|132|
|280|17|0|135|139|
