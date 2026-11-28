# Six-width ranked partition

At remaining length $l\ge6\cdot2^{6}$ take the largest $M=2^p$
with $6M\le l$. Write $l=(v+y)M$ with $v\in[6,11]$ integral,
$0\le y<1$. Use width-specific groups below.
Use analytic-partition.md's ordinary moved-slot format and
the code height equal to width at levels at least 38. Width six has check columns
$(1,1,2,2,3,3)$, width seven has $1,\ldots,7$; their
weighted numerators are 756 and 2376. Other ordinary checks
come from that file. For a width-$w$ head write
$A=wZ/3^w$, $B=w+w/2^r+2^{-w}$, where $r$ is check rank.
As before the balanced one-head bill is bounded by
$H=3\sqrt{AB/2}$ in units of its scale raised to $\theta$.

When $l<384$, finish with literals from role zero. This
adds no excess state. Its bill is at most $(7/2)l^\theta$
by $383^{138}2^{665}<7^{665}$ and $3^{665}>2^{1054}$.
Use the six-width plan at every length. Telescoping gives
$T\le (38966/10000)n^\theta$. For $n\ge384$, put
$q_*=p-\mathbf1_{v=6\text{ or }p\le9}
-\mathbf1_{p=6,\,v=6}$ using the initial $p,v$.
The initial group uses exponents at most $q_*$ and later
scales lie below $M/8$ or equal it. Upload adds at most
$2q_*$ to communication. Below 384 the masks are empty.

The plan fits the old joint upper envelopes. For $384\le n<768$,
the phase-six price and suffix $<64$ give $T\le(5/2)n^\theta$
using $63^{138}2^{665}<5^{665}$. Here the upload is at most
10 bits, so $C\le3n^\theta<n$ by $20^4<384^3$ and $3^5<384$.
For $768\le n<6144$, all encountered phases pay at most
$7/2$, including literals. For $k=\lfloor\log_2 n\rfloor\ge9$,
$8\ell=8(k+1)\le2^{3k/4}\le n^\theta$ by $80^4<2^{27}$
and $(11/10)^4<8$. Thus $C\le(15/4)n^\theta<n$
since $(15/4)^5<768$. For $n\ge6144$ the charge is at most
$(41466/10000)n^\theta<n$ by $(9/2)^5<2^{11}$.
The $(23/4)n^\theta\ell^\xi$ bound follows from these
bounds and $383^{138}2^{665}<7^{665}$ for literal-only replies.
The eventual palette comparisons follow by divergence of
their widths. All groups pay state slope $1/74$. The plan
uses the prior packed setup and complete-view privacy proof.

## Padded cutoffs and price 38966/10000

For $p\ge38$ use the width-six rule below and the following
rule for $v\ge7$. Set $u=238,231,225,220,216$ at widths
7 through 11. If $y\ge u/256$, finish in one padded width-$(v+1)$
head, with public zero suffix and ordinary moved-slot ranks.
Its excess including the virtual overhang, divided by $M$,
is at most $1-u/256+(v+2)/2^{v+1}<(v+u/256)/74$ in each row.
The left stores only genuine bits. Below the padded cutoff,
use one head, except append width six at $M/8$ when $v\in\{8,9,10,11\}$
and $y\ge3/4$, restricting this to $y<13/16$ at $v=11$.
At $v=11$ use width five for $5/8\le y<3/4$
and a padded width-seven last head for $13/16\le y<u/256$.
The padded pair finishes the real suffix and has normalized
excess at most $1/16+12/2048+8/1024<(11+13/16)/74$.
These heads use moved-slot ranks. The width-five
check has columns $(1,1,2,3,3)$, giving $Z=264,r=2$.
The excess is at most $(v+1)M/2^v+6M/(8\cdot32)<vM/74$
in the nonpadded rows, including those with no successor.

Except for the single balanced padded heads, take the greatest
integer $d_0$ with $4^{d_0}3^p\le4^p$. Thus
$d_0=\lfloor\xi p\rfloor$ and
$t=4^{d_0}3^p/4^p\in(1/4,1]$ by maximality.
For a head at $q=p-j$ set $d=d_0+e$. The combined charge
$A_w(3/2)^q2^d+B_w2^{q-d}$ divided by $M^\theta=3^{p/2}$
is
$$
 \frac{2^e(2/3)^jA_wt+2^{-j-e}B_w}{\sqrt t},
$$
since $\sqrt t=2^{d_0-\xi p}$. The same identity holds for
a reply price with its own $B_w$. Also
$2^{d-\xi q}=2^{e+\xi j}\sqrt t$.
Offer $e=1,0$ for the first head and $e=0,-1$ for the
successor; use the joint test in packed-replies.md. Add one candidate at
width nine with $e=0$, columns $(1,2,5,6,7,9,10,13,14)$,
$Z=21792,r=4$. At width ten add $e=1$, columns
$(1,1,2,2,3,4,5,6,7,7)$, $Z=60048,r=3$.
Here $d_0\ge7$, $q=p-j\ge35$, and $2^{d-\xi q}\le2$.
The first head's low kernel has dimension at most seven
and the successor's at most four, so these choices fit.
For single padded heads $3/4\le B/A<2$ and
$2^{7-38\xi}<\sqrt{3/8}$ by $8\cdot3^{37}<2^{62}$.
The rounded balance therefore gives $d\ge8$, sufficient
for all the padded kernels, and $2^{d-\xi q}<2$.

Write $G$ as below. With upper remainder $b$, consumed
remainder $f$, use lower drop $D=(G(v+b)-G(b-f)-1)/10^5$
for $b>f$, by concavity. For padding use $D=G$ of the lower
real endpoint divided by $10^5$, including the padded pair. The first table gives $10^5D$ and supplemental probe-only ceilings,
based on separate per-head minimization at $t=1/4,1$ and the line
crossings. The actual selection uses the joint test.
The padded table uses $H=3\sqrt{A_{v+1}B_{v+1}/2}$.
Every ceiling is below $(38966/10000)(10^5 D)$.

| $v$ | Successor | $10^5D$ | Ceiling |
|---:|---:|---:|---:|
|7|none|421605|1642460|
|8|none|478244|1847922|
|8|6|543029|2111206|
|9|none|528195|2043062|
|9|6|594448|2306296|
|10|none|577093|2243579|
|11|none|629817|2445854|
|10|6|644683|2506794|
|11|5|685422|2670760|
|11|6|696525|2709067|
|11|7 padded|707637|2744837|

| Padded from $v$ | $10^5D$ | Ceiling |
|---:|---:|---:|
|7|515992|1847922|
|8|565541|2056895|
|9|614169|2254805|
|10|661996|2445854|
|11|709120|2646057|

## Half-scale heads and cap 74

At $v=6,p\ge38$ use the following rows, starting at the preceding
upper endpoint (initially zero) and ending before $b$.
A head $(j,w)$ has width $w$ at scale $M/2^j$. Consume in head
order. A padded last head takes all remaining real bits, with
public zeros at virtual vacancies. The left skips zero positions
and the client restores them. The right charges all virtual positions.
The two masks apply at genuine virtual indices. All maps are public,
with bounded expansion and the earlier work and privacy bounds.

Superscript $c$ means store all coefficients canonically at $w+1$
bits. Use rank-zero low check ($w$ independent low columns), so
$A=w,B=w+1$. Other heads use the moved-slot format with
$A=wZ/3^w,B=w+w/2^r+2^{-w}$, except $R(k,s)$ below.
All head state overheads per $M$ are $(w+1)/2^{w+j}$
for moved slots or $2^{-j}$ for canonical coefficients.
With $f=\sum w/2^j-6$, compare their sum to $(6+f)/74$
if real, or add $f-a$ and compare to $(6+a)/74$ at the
row's lower endpoint $a$ if padded. All earlier heads are real.

$R(k,s)$ is a padded width-fourteen head at $M/2$.
Reserve records with low six index bits zero unless the next
$k$ bits are all zero. Fill actual data in order in allowable
positions. Capacity is $7M(1-(1-2^{-k})/64)$.
Every 64-slot low frequency block's sum equals 64 times the
high Walsh coefficient of the eligible low-zero raw slice.
It depends on no frequency bits at the $k$ fixed raw positions.
In the first $s$ of 65536 high banks, omit the coefficient at
low-six index zero in each such group and store its sum once
per distinct projection dropping those $k$ bits. The bank bits
are disjoint from them. Keep the primary width-fourteen omission
label for the retained ranks in every affected block; its
available alphabet and local access are unchanged. Outside the
banks use ordinary moved slots. Conditional sums and alias
indices are computed at setup from the ordinary transform.

To recover a selected omitted coefficient, read the 15-bit sum
and other 63 ranks in its low-six group, and subtract their lifted
values. All these ranks use the already charged primary label.
The canonical result costs at most this allowance to send.
Thus add $883s/(64\cdot65536)$ to $B_{14}$ and use minimum weighted
syndrome by counting affected banks and low-six zeros. The deleted
fields save at least 14 bits per group, offset by one 15-bit sum
for each $2^k$ groups. The ordinary normalized state overhead
therefore falls by $(s/65536)(14-15/2^k)/128$.
The public left and client map uses the period $2^{6+k}$ reserve.
Standard Walsh recovery applies over the filled virtual head.
Per group, all extra local work is bounded in the fixed widths.

For $R$ with rank five, discount known-zero raw reads.
For a low word $c$ with first six bits zero, let $a$ be the
number of zeros in its next $k$ bits. Its erasure subcube,
under any translation, has fraction at least
$2^{-6}(1-2^{-a})$ in the reserved region. Use weight
$1-2^{-6}(1-2^{-a})$ for this word and one for others.
With fixed low columns, use conditional means on the
weighted sum of nonzero-word subcube volumes, using the same Walsh scores.
The normalized left numerator is $14Z_k/3^{14}$, where $Z_k$ is 32 times
the sum of weighted low subcube volumes on the primal kernel,
including zero for the upper bound. For $k=2,3$, take rank
five columns starting $24,25,26,27,28,29$ then respectively
$22,23$ or $21,22,23$, then the remaining columns of
$16,\ldots,29$ in ascending order. The two $Z_k$ are
4859648 and 4857536. The left enumerates the full union,
skips known zeros and uses the usual correction. The
enumerated volume is at most $64/63$ times the weighted sum.

Use $d_0,t$ and the affine lines above. Try $e=-1,0,1$,
also $-2$ for canonical heads at $j=6,7$. At offsets 10,11
try $e=-3,-2,-1$. For $j=1,w\ge13$ use $e=0,1$.
Use ordinary checks, with the rank-three width-six alternative
$(1,2,3,4,5,6)$ giving $Z=864$ and the width-three checks
$(1,1,1),(1,2,3)$ giving $(r,Z)=(1,28),(2,36)$.
The extra width-twelve and thirteen checks are below.
For $p\ge44$ all kernels fit since $d_0\ge9$.
At $38\le p<44$ omit candidates with $d_0+e<w-r$.
At those six levels width fourteen, including $R$, also allows the rank-six
check $(3,18,19,23,24,25,28,30,32,37,47,52,53,58)$,
giving $Z=5120256$. Use its ordinary $A,B$ with the same repair surcharge.
In all cases $q\ge27$, $d<q$ by $\xi<1/4$, and
$2^{d-\xi q}<8$ by the phase identity and displayed shifts.
Here $Z/3^w<3/2$.
Thus $(64/63)12(\sqrt3/2)^{27}<1$ gives the raw guard.

| $w$ | $r$ | $Z$ | Alternative columns |
|---:|---:|---:|:---|
|12|5|566272|1,3,10,12,14,17,19,21,24,26,28,30|
|13|4|1609632|1,2,3,4,5,6,7,9,10,11,13,14,15|

Let $G(x)=\lfloor10^5x^{527/665}\rfloor$ by integer powers.
Use $D=(G(6+b)-G(b-f)-1)/10^5$ for real rows and
$D=G(6+a)/10^5$ for padded ones. Each layout satisfies
the state cap. Apply the joint test in packed-replies.md
using its own $D$ and the choices just described.

The short notation $P$ means $(1,13),(4,6)^c,(7,3)^c$.
Write $P_i=P,(j,i)^c$ with $j=10$ for $i=1,2$ or 11 for $i=3$.
Semicolons separate alternatives, with corresponding padding entries.

| Heads | $b$ | Pad | $10^5D$ |
|:---|---:|:---:|:---|
|(1,12)|1107/4096|no|392926|
|(1,12),(4,3)^c|5/16|no|411423|
|(1,12),(4,6)|3/8|yes|430669|
|(1,12),(4,6)^c|851/2048|no|428347|
|(1,13)|1/2|yes|436230|
|(1,13)|2945/4096|no|422491|
|(1,13),(4,3)^c|3197/4096|no|440558|
|(1,13),(4,4)^c|13/16|no|446376|
|(1,13),(4,5)^c|435/512|no|452110|
|(1,13),(4,6)^c|7/8|yes|459461|
|(1,13),(4,6)^c|3653/4096|no|457773|
|(1,13),(4,6)^c,(6,1)^c|3655/4096|no|461089|
|P|115/128|yes|461731|
|P|7367/8192|no|461729|
|$P_1$|921/1024|yes|462100|
|$P_1$|7369/8192|no|462033|
|$P_1$; R(3,5317)|3685/4096|no, yes|461982,462113|
|$P_3$; R(3,5231)|1843/2048|yes, yes|462120,462120|
|$P_3$; R(3,5060)|14745/16384|no, yes|462090,462133|
|$P_2$; R(3,5018)|461/512|yes, yes|462136,462136|
|P; R(3,4718)|14795/16384|no, yes|460898,462159|
|R(3,2878)|463/512|yes|462298|
|R(2,2341)|233/256|yes|462366|
|(1,14)|1|yes|462677|

At $p\ge44$ use the full phase interval certificate.
For $p=38,\ldots,43$ apply its tests at the exact phase
$t=4^{d_0}3^p/4^p$. The respective $d_0$ values are $7,8,8,8,8,8$.

## Exact raw-set counts at levels 6 through 37

Write $(j,w)$ for a head at $M/2^j$ with width $w$.
Every exact-tier head is ordinary and real. The rows consume
$vM$ bits and leave $yM$.

At levels 10 through 37, widths seven through ten use $(0,v)$.
Width six uses $(1,8),(2,8)$ through level 21 and $(1,12)$
thereafter. Width eleven uses $(0,7),(1,8)$ through level 13,
$(0,9),(2,8)$ through level 19, $(0,10),(3,8)$ through
level 24, and $(0,11)$ thereafter. At levels 6 through 9
take the single head $(1,2v)$, except use $(2,24)$ at
$(p,v)=(6,6)$.

Use these check-column choices.

| Width | Check-column choices |
|---:|:---|
|4|$(1,2,2,3)$ or $(1,2,4,7)$|
|5|$(1,2,3,4,5)$ or $(1,2,4,8,15)$|
|6|$(1,1,2,2,3,3)$ or $(1,2,3,4,5,6)$|
|7|$(1,2,3,4,5,6,7)$ or $(1,2,4,7,9,12,15)$|
|8|$(1,1,2,3,4,5,6,7)$ or $(4,5,6,7,12,13,14,15)$|
|9|$(1,1,2,2,3,4,5,6,7)$, $(1,2,5,6,7,9,10,13,14)$ or $(2,3,6,8,9,13,16,27,28)$|
|10|$(1,2,3,4,5,6,7,9,10,11)$ or $(3,4,8,10,13,15,16,17,22,23)$|
|11|$(5,6,7,8,9,10,11,12,13,14,15)$ or $(1,2,9,11,13,14,16,18,20,23,24)$|
|12|$(4,5,6,7,8,9,10,11,12,13,14,15)$, $(1,3,10,12,14,17,19,21,24,26,28,30)$ or $(15,18,24,25,26,27,30,37,40,43,52,56)$|

Take $q=p-j$, $h=\min(w,q)$, and
$\max(1,h-r)\le d\le\min(8,q-1)$. The low check uses
length $h$ and the generator starts with $h$ low columns.
Alter the ordinary moved-slot codec when $h<w$. In each
$2^h$ block move the zero slot to a $w+1$-bit field.
Choose the least label in $[0,2^h-1]$ missing among the
$2^h-1$ other values. It occupies $h$ bits. Remove that
residue from the other slots' alphabet to store $w$-bit
ranks as usual. Each touched low block has at least $2^r$
terms since its selected low rank is at most $h-r$.
Taking the coset of minimum moved-slot occupancy adds
at most $2^{-h}$ bits per term for those slots on average,
so $B=w+h/2^r+2^{-h}$. Total state overhead per block
is $h+1$ bits. This needs no new correction formula.
Make the first $h$ columns a generator of the orthogonal
kernel of the rank-$r$ check row space $D$, with zero rows
appended to give $d$ rows. For selection $S$ of low columns
their rank is $a=|S|-\dim(D\cap\mathbb F_2^S)$, since
this intersection is the relation space among the selected
columns. For each selection of $j$ further columns, initially
uniform and independent, their images in the quotient by
the selected low span are independent uniform vectors in
dimension $m=d-a$. They fail to span with probability
$g_m(j)=1-\prod_{i=0}^{m-1}(1-2^{i-j})$ for $j\ge m$,
and probability one for $j<m$. In particular $g_0(j)=0$.
The product counts full row rank by adding the rows in order.

The raw index set consists precisely of selections that fail
to span the full dimension, since these admit a nonzero
functional vanishing on all selected columns. Its initial
expected cardinality is therefore
$$L=\sum_{S\subseteq[h]}\sum_{j=0}^{q-h}
       \binom{q-h}{j}g_{d-a}(j).$$
Choose each high column by minimizing the conditional
expected cardinality, breaking ties lexicographically.
To compute that mean, tally the subsets of assigned columns
by their span. Starting with the empty subset, each counted
subset with span $V$ contributes once to $V$ and once to
$\operatorname{span}(V,b)$ on adding column $b$. With $h$
columns still random, the contribution per subset of rank $a$
is $\sum_{j=0}^h\binom hj g_{d-a}(j)$. The previous mean is
the average over choices of the next column, so the resulting
raw set has at most $\lfloor L\rfloor$ members. Require
$\lfloor L\rfloor<2^q$, which also ensures full generator
rank. Public choice and enumeration depend on bounded
$p,d$ and fixed check columns and can be recomputed in
setup, online work and decoding as needed. Their bit work
has a uniform finite bound across this tier.

For each head minimize $w\lfloor L\rfloor+B2^{q-d}$ over
the specified checks and dimensions. The moved-slot price
uses the low generator rank $h-r$. The shared masks,
addresses and reconstruction apply with these generators.
In every layout the normalized state excess
$\sum_{(j,w)}(h+1)/2^{h+j}\le v/74$.

Concavity gives a drop at least
$(G(v+1)-100001)M^\theta/10^5$. Here are the integer
drop numerators and upward price ceilings in units $10^{-5}$,
maximized over $10\le p\le37$. For reproduction, count
$D$ words supported in each $S$, subtract the base-two
logarithm of that count from $|S|$, and evaluate the rational
sum for $L$. For total group bill $J$ and drop numerator
$D_v$ the ceiling is the least integer $c$ such that
$c^2 D_v^2 3^p\ge 10^{20}J^2$.

| $v$ | $D_v$ | Ceiling |
|---:|---:|---:|
|6|367437|369808|
|7|419614|365208|
|8|470451|362315|
|9|520126|360358|
|10|568780|366774|
|11|616523|354657|

At levels 6 through 9 the maximum ceilings across widths
are respectively 222261, 261559, 230510 and 313780.
