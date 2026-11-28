# Certified padded partition

At remaining length $l\ge5\cdot2^{65}$ choose the largest $M=2^p$
with $5M\le l$. Put $b=\lfloor l/M\rfloor$ and
$k=\lfloor128(l/M-b)\rfloor$. The bin $[L,U)$ starts
at $b+k/128$ with width $1/128$; split $(5,107),(8,106)$ in half.
Set $d_0=\lfloor\xi p\rfloor$, $t=4^{d_0}3^p/4^p\in[1/4,1]$.
Each bin has two fixed recipes and a switch in units $1/8192$.
Use the first at or below the switch, the second above.
The unpacked recipes in padded_cover_data.py specify
$(j,v,h,r,s,e)$ per head, with width $q=p-j$, dimension $d=d_0+e$
and virtual length $v2^q$. Try them as one complete option.

## State and recovery of a recipe

Zero stores the real input. One uses unnormalized Walsh residues
modulo $Q=2^v+1$. Plain fields use $v+1$ bits. For $h>0$ fix
the first $h$ evaluation columns to the primal orthogonal code of
the table's rank-$r$ dual, padded into dimension $d$. Extend in
coordinate order by the conditional-mean rule of proof.md (least
column on ties). The raw singleton sum has bound
$2^d(3/2)^q\kappa$ with $\kappa=\sum_{u\in D}3^{-\operatorname{wt}(u)}$:
expand $2^{1-x}=(3/2)(1+(-1)^x/3)$ in the uniform primal average
and omit the zero message's contribution. Plain has $\kappa=1$.
The tables check $h-r\le11$, $\kappa<3/2$; here $d\ge11$, $q\ge58$,
and $2^{d-\xi q}<8$. Thus $12(\sqrt3/2)^{58}<1$ gives volume
below $2^q$, and in particular injective column code.

Rank-code the first $s/16$ of frequencies (top-four-bit banks).
In each $2^h$-slot block, slot zero is canonical and the others
omit the first absent residue from $0,\ldots,2^h-1$, using an
$h$-bit label and $v$-bit ranks. State excess per record is
$J=1-\gamma(1-(h+1)/2^h)$ for $\gamma=s/16$.
In the full-rank case choose an affine syndrome $\zeta$ for
the spectral frequencies under the rows $y\odot c(e_i)$.
Every coset has $K=2^{q-d}$ fields and at least $2^r$ per occupied
block because the low column rank is $h-r$. Charge $vK$,
$h/2^r$ per selected frequency in a ranked bank, including slot
zero, and one extra bit per selected canonical field. Minimize this weight by affine counts with the
four bank equations and low $h$ zero equations, least syndrome
on ties, before any reads. Averaging the equal disjoint cosets
gives $B=v+1+\gamma(h/2^r+2^{-h}-1)$ times $K$.
Plain uses $(A,B,J)=(v,v+1,1)$, ranked $A=v\kappa$.
Transmit ranks, labels and canonical fields in public order.
The client regenerates $\zeta$ from $y$. Character orthogonality
makes the signed spectral sum divided by $K$ equal
$\sum_u(-1)^{u\cdot\zeta}D_{i+y\odot c(u)}$ for target record $i$.
Use the ordinary raw correction with these signs. Deficient
recovery is the inherited direct raw read. Masks use the usual
root low projections: shift only the target component, both
full local packets remain uniform, and local execution is fixed.

Ordinary recipes fit within $l$ and leave at most $M$ bits.
A padded recipe fills its last head with public zeros instead.
Its earlier heads fit; after placing real bits no remainder
is left. Zero supplies fictitious positions without probes or
replies. One pays the full virtual array including overhang.
In bin $(5,107)$ lower half, the last two-bit head reserves
bit zero at records with even parity in each of the first and
next five coordinates. Each group of five code columns is four
basis columns and their sum, disjoint between groups. Each
erasure subcube leaves a free coordinate in both groups. All
translates have uniform parity pairs, omitting a quarter of
one bit plane. This gives $A=(7/4)(244/243)^2$, $B=3,J=1$.
The period-$2^{10}$ bitmap places real bits in nonreserve order.

### Bin 108 shared spectral sums

Use single padded $(j,v,h,r)=(1,12,12,4)$, $e=1$ through
$3355/8192$, else zero. Reserve all bits of records whose low
five bits are zero and next two bits nonzero. The reserved
$3/128$ fits the overhang since $U\le6(125/128)$.
Fill real bits into the remaining addresses, then pad.
Ranks/inverses use the period-128 bitmap.

For a frequency group with fixed coordinates above seven,
write its four arms by the next two bits $a$ and let
$S_a$ sum the 32 coefficients varying the low five bits.
Walsh inversion in those seven coordinates, or character
orthogonality on the low five, identifies the transform of
$(S_a)_a$ on nonzero $z$ with a signed sum of raw records
having low five bits zero and next bits $z$. Those are zero,
so $S_a$ is independent of $a$ modulo $2^{12}+1$.

In the first $1/32$ of frequency groups (aligned whole
rank blocks), omit low-five-zero frequency in every arm.
Store the one shared canonical sum per group. Compute the
old label before discarding fields. Every repair reads the
other 31 arm fields and the 13-bit sum and subtracts; all
share the rank label of the occupied block. Emit the old
rank or canonical representation of the restored residue.
Use fixed-size group carries in the existing packed lookup.
Right addresses use the fixed sizes of repaired and ordinary
blocks and arms. Bit addressing costs $O(\ell)$.

Saving per group is at least $4\cdot12-13=35$ state bits.
Additional probes per missing field are at most 374 beyond
its base charge, including the shared sum. The label was
already charged. Minimize weight 1 on moved slots plus 374
on omitted slots by affine counts: omitted positions fix the
top and bottom five bits to zero. Both densities give
$B=12+12/16+1/4096+374/1024=53721/4096$.
Keep $A=8896/729$ without raw savings. The normalized
right debit is $629/4096$ including overhang at $L$.
The $e=1,0$ windows are $[2048,3355],[3249,8192]$
in grid units. Deficient recovery uses raw real bits and
known zeros as before. Masks and signed correction are unchanged.

## Exact witnesses and global bounds

The supplied table is executable evidence, with 455 recipes and
two path indices plus one switch per subbin. Each recipe encodes
its mode followed by six digits per head, using
$(j+1,v,h,r,s+1,e+2)$ in the documented digit alphabet.
For example $(5,0)$ uses ordinary head $(1,10,10,3,13,1)$
up to 4265 and $(1,10,10,4,16,0)$ above; both sets of
inequalities are tested against $L=5$, $U=5+1/128$.
Run `python3 -B submission/padded-cover-check.py` at the root.
The checker unpacks ASCII recipes and recomputes dual weights,
size and state checks, and exact endpoint certificates. For
each recipe let $f=\sum v2^{-j}$, $a=\sum A2^e(2/3)^j$,
$c=\sum B2^{-e-j}$. Normalize $J$ by summing $J2^{-j}$.
Check $mJ\le f$ for ordinary and $m(J+f-L)\le L$ for
padded, including the shared-sum debit. Put
$F(x)=10^{-6}\lfloor10^6x^{527/665}\rfloor$.
For ordinary use $D=F(U)-F(U-f)-10^{-6}\mathbf1_{U>f}$;
concavity gives the worst actual power drop at $U$,
and $3^{665}>2^{1054}$ gives $527/665<\theta$.
Here $U>1$ and $0\le U-f\le1$. For padded use $D=F(L)$.
Both lower bound the power drop divided by $M^\theta$.
The head charge is at most $(a\sqrt t+c/\sqrt t)M^\theta$.
For each of two adjacent intervals the checker verifies
$(at+c)^2\le ((767/200)D)^2t$ at both endpoints.
Convexity gives every interior phase. The subbin counts
are $129,128,128,129,128$, totaling 2,568 endpoints and
3,944,448 grid cells. Minimum relative squared slack is
$663317066801184361117/5213925552048023832434361117>0$.

The budgets $m$ by width $5,6,7,8,9$ are $38,55,61,52,52$,
except 51 in $(9,95)$. Continue the table on any remainder,
hence at least budget 38 throughout. At $l<5\cdot2^{65}$
use the canonical partition of finite-layout.md, balancing
each digit width $v\in[8,15]$ by the least $d$ with
$2v4^d3^q\ge(v+1)4^q$. Its normalized head bound is
$H=3\sqrt{v(v+1)/2}$ by convexity at the dimension-rounding
endpoints. The balanced row has raw volume below $2^q$
by $(3/2)(\sqrt3/2)^5<1$. For $v=8,\ldots,15$, $H<(33/8)(s/100-1)$ for
$s=569,618,667,715,761,807,853,900$, with $s/100\le(v+1)^\theta$
by the integer comparisons in the checker. A head leaves
less than one unit, so concavity yields the plain price $33/8$
times its power drop. Terminal literals cost $<256$.
The table telescopes at price $767/200$; the extra terminal
price is below $2^{52}$ since $33/8-767/200<1/3$,
$5^\theta<4$ and $3^{63}<2^{100}$. Add shared upload $2\ell$.

Terminal state surplus over $l/38$ is at most
$(1/8-1/38)5\cdot2^{65}<2^{64}$. In a leading bin budget $m$,
the extra state is at most
$\lfloor n/m+M(1/38-1/m)\rfloor+2^{64}$ since the first remainder
is at most $M$. The checker verifies the $n/c_b$ upper
bound on its linear term at $n/M=L$, where
$c_b=38,51,56,49,49$ by width. Total extras also fit $n/8$
since every nonterminal and terminal head separately does.
At $n\ge2^{80}$ retain only candidates under this $c_b$ cap.
Minimize $W$ with the old complete candidates and raw-only.
The new price bound implies $33/8$ and all old declared power
bounds above the gate ($2^{52}+256+2\ell<n^\theta/100$).
Below it separately try the balanced canonical partition
to retain the $33/8$ bound. The old asymptotic bounds hold
eventually since $b_0,r_0\to\infty$.

All extra layouts use bounded $v,h$ and bank and carry sizes.
Use the inherited packed lookup on consecutive chunks, keeping
fixed carry across boundaries and fixed-width arm sums.
Addresses, raw corrections and reply fields retain the preceding
bounds. Planning and affine counts use $O(2^d\operatorname{poly}(\ell))$
per head, lower than the main work; lengths shrink by a
constant factor in ordinary steps. This preserves all six
work, state, privacy and correctness guarantees jointly.
