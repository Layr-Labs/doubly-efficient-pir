# One-sided spectral palettes with finite tensor-coded options

Set $\theta=(\log_2 3)/2$, $\xi=1-\theta$ and
$\ell=\lceil\log_2(n+1)\rceil$.
$I(x)$ counts ceiling logs to reach $\le2$ for $x\ge2$.
Take $r_0=\max(3,I(I(\ell)+2))$, largest power of two
$M_0$ with $(r_0+1)M_0\le n$. If absent, omit main palette,
$b_0=r_0+1$, $b_1=2b_0$; else $b_0=\lfloor n/M_0\rfloor$,
$b_1=\lfloor 2n/M_0\rfloor$. Set $R=2b_0$, $r=b_0-1$,
$I_4(x)=\max(4,I(x))$, $s=\lfloor r/I_4(4r)\rfloor$,
$B_*=2^s$, $s_0=\lfloor\sqrt r\rfloor$, all exact.
\[
 \tau(n)=n\min\left(\frac1{16},\frac{43}{40r2^r},
     \frac{9\lceil\log_2(r+1)\rceil}{2r^2 2^r},
     \frac{s_0}{r2^r2^{s_0}},\frac{s}{r2^rB_*},
     \frac{1443}{1000 b_1 2^{b_1}}\right).
\]
Perfect correctness/private complete views for $n\ge2$,
one query/reply per role, no client state. Zero: $n$ bits,
raw in main/direct finite/raw-only, encoded options below.
One: $\le n+\tau(n)+\sigma+\rho$, total $\le2n+\tau(n)+\sigma+\rho$.
$\sigma\le\ell$ only for the small header at $n\le2^{29}$. $\rho\le n/8$ for extra table, rank-label or canonical bits (the canonical partition has no length cap).
The right and aggregate excess is at most $\lfloor n/74\rfloor$
for every $n\ge2$ (analytic-six-width.md).
Also $T\le(38966/10000)n^\theta$. At $n\ge384$,
$C\le(3803/1000)n^\theta+2q_*$ (packed-replies.md), where $p=\lfloor\log_2(n/6)\rfloor$,
$v=\lfloor n/2^p\rfloor$, and
$q_*=p-\mathbf1_{v=6\text{ or }p\le9}-\mathbf1_{p=6,\,v=6}$.
Below 384, $T=C=n$.
For $W'=\max(T(n),C(n))$:
\[
 W'\le\min\{n,(23/4)n^\theta\ell^\xi,(33/8)n^\theta+256+2\ell,(2029/500)n^\theta+2^{39}+256+2\ell,(809/200)n^\theta+2^{40}+256+2\ell,(1617/400)n^\theta+2^{41}+256+2\ell,(397/100)n^\theta+2^{39}+256+2\ell,(3937/1000)n^\theta+2^{41}+256+2\ell,(38966/10000)n^\theta+2\ell\};
 \quad W'<\min\{(49/20)n^\theta b_0^\xi,(283/100)n^\theta r_0^\xi\}
 \quad\text{eventually}.
\]
Setup/server/client bit work $O(n\ell/\log_2\ell)$,
$O(n^\theta\ell)$, $O(n^\theta\ell)$. Inherited palette work
has the finer tier bounds below and in client-work.md.
The selected joint envelopes are in bounds-proof.md. After the
prior selection, analytic-partition.md and analytic-six-width.md give
the ordinary head mechanics and final six-width selection.

## Partition for the main palette option

Omit main palette if $4R>\ell$ or no $M_0$.
On $N$ bits take largest $M=2^p$ with $RM\le N$.
If absent or $M<32$, literal suffix $<32R$. Else use
$bM$, $b=\lfloor N/M\rfloor\in[R,2R)$, remainder $<M$.
Powers decrease as $R\ge2$. Eventually lead $M_1=M_0/2$:
$2b_0M_1\le n<(b_0+1)M_0\le2b_0M_0$.
Lead width $b_1\in\{2b_0,2b_0+1\}$.

$r_0\le r\le2r_0$, $r\to\infty$, primary widths $O(r)$.
$t=\log_2\log_2\ell$. $I(I(\ell)+2)\le I(\ell)$, four iterations
leave $O(1+\log_2\log_2 t)$, hence $r=O(\log_2\log_2 t)$.
$I_4(4r)\to\infty$ yields $s=o(r)$,
$B_*=2^{o(\log_2\log_2 t)}=o(\log_2 t)$.
Thus $2^{O(B_*+r)}=t^{o(1)}$ with fixed constant, below a fixed
power of $\log_2\log_2\ell$. Also $2^r=O((\log_2\ell)^2)$.

## Persistent states and public gates

Ordinary $M=2^p$ records use Walsh modulo $Q=2^b+1$,
unnormalized. Zero stores ordered input. One tries palette
rank coding at $p\ge\lceil\ell/2\rceil$ when spectral-palette.md
and restricted code pass ($b$-bit frequency ranks, chunk indices,
regional dictionaries). Else canonical $b+1$ fields/unrestricted
code. Public bases/flags. Try regional-replies.md on eligible
palette heads, minimize raw plus spectral bill, exact same states,
prior first. Compact-chunks.md adds two mixed geometries.
States $S_0=n$, $S_1=n-n_{\rm suf}+a_c+m$ (literal suffix,
canonical record count, metadata). Require $S_1\le n+\tau(n)$
by exact integer comparisons before input; both main plans
eventually fit.

## Finite option and exact public selection

Finite-layout.md uses same puncture geometry and odd ring;
direct raw prefix funds frequency labels. Fixed fallback at
$\ell\ge17$, extended at $\ell\ge8$, both states $\le n$.
Raw-only: zero sends database, queries and one reply empty.

Ordinary plan, maximum width $w$ (zero if empty):
\[
 W=2w+n_{\rm pre}+n_{\rm suf}+\sum(R_{\rm raw}+V_{\rm charge}).
\]
Compute before input. Main prefix zero. Canonical
$V_{\rm charge}=(b+1)2^{p-d}$; block labels
$b2^{p-d}+q_{\rm label}2^{p-d-h+c}$, $q_{\rm label}=H+b$
(main), $h+1$ (finite). Each touched block has $\ge2^{h-c}$
terms; $p-d\ge h-c$ at full rank all-ones. Charges bound reads,
including repeats, and replies. Regional/grouped own bills.
Main raw $bA$ upper by raw-relation-counts.md, retaining
raw-span-classes.md and raw-quotient-types.md. Finite $bA$
with specified exact guarded replacements.

Select minimum public $W$, ties in order: mixed then base
main palette, finite-layout.md trials, four-record.md (binary when eligible),
sixty-four-record.md, tensor-majority.md, both
multi-factor-tensor.md options, asymmetric-sixteen.md,
tensor-cancellation.md options, common cyclic omissions in
four-record.md, the short-label options of finite-layout.md,
raw-only ($W=n$).
Order as documented; guards in bounds-proof.md.
At $162\le n\le256$, after the common selection also try
the four-ternary-factor option of four-record.md. Use it
if its certified $T$ is strictly below the selected
plan's certified probes and $C\le n$. Then $T,C\le n$
and $(n/\ell)^\xi\le 256^{1/4}=4<23/4$ since $\xi<1/4$.
At $300\le n\le512$ similarly try the two-factor head
with its sixty-four-record suffix from four-record.md.
Use the same strict probe and $C\le n$ tests and
$512^{1/4}<23/4$. These branches fit the joint finite envelope.
Set $W=\max(T,C)$ on overrides.
The final uncapped canonical comparison is in finite-layout.md.


## Public code generation

Ordinary $p\ge5$: least $d\ge0$ with $2\cdot4^d3^p\ge4^p$.
Generator image $c(v)$ for $v\in\mathbb F_2^d$:
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\operatorname{wt}(c(v))}.
\]
$\odot$ coordinatewise, $\operatorname{wt}$ Hamming weight.
Palette $h=b-2s$ (spectral-palette.md); least positive $c$
with $(H+b)4^c3^h\ge b8^h$, so $c\le h$. Require $c\le d$.
Uniform independent columns: first $h$ in first $c$ message
coordinates, others full. Low factors average $3/2$ unless
$v\ne0$ vanishes in first $c$, then $2$ (fraction $\le2^{-c}$).
Thus $\mathbb E A\le(2^d-1)(3/2)^p\kappa_h$,
$\kappa_h=1+2^{-c}(4/3)^h$.
$\eta=(H+b)/b$, $\varepsilon_h=\sqrt{\eta(2/3)^h}$.
Palette: $\log_2\eta=o(b)$, $h=b-o(b)$, eventually
$c=\lceil\log_2((8/3)^h/\eta)/2\rceil\to\infty$ leads to
\[
 2^{-c}(4/3)^h\le\varepsilon_h,\quad
 \eta 2^{c-h}<2\varepsilon_h,\quad
 \varepsilon_h=2^{-(\theta-1/2)b+o(b)}.
\]
Indeed $2^c$ rounds $\sqrt{(8/3)^h/\eta}$ upwards by factor less than
two, so $\kappa_h=1+o(1)$ uniformly. Regional nested restrictions;
direct finite $h=B,c=\lfloor B/2\rfloor$; unrestricted $\kappa_h=1$.

Exact conditional mean, ties by column ordinal. Cancel common
denominators and future unrestricted factors. $g(v)$: product
of fixed and scaled restricted future factors ($2$ forced zero,
$3/2$ fair), $g(0)=0$. Score
\[
 \tfrac32\sum_v g(v)+\tfrac12\sum_v(-1)^{v\cdot j}g(v).
\]
Integer Walsh and scan per column cost $2^d\operatorname{poly}(\ell)$
with $O(\ell)$-bit values and addresses; discard arrays. Final $A$
at most initial mean, $A<M$ excludes kernel words.
$d=\xi p+O(1)$, $1/\sqrt2\le z=2^{d-\xi p}<\sqrt2$.
Unrestricted $d\ge1$, $A<M$ for $p\ge5$ since
$(2/\sqrt3)^5>\sqrt2$. At palette $p\ge\lceil\ell/2\rceil$ eventually
$c\le d$ and rank guard pass as $c=O(r)=o(\ell)$, $\kappa_h=1+o(1)$.

## Query, answers and reconstruction

Coded options: four-record.md, sixty-four-record.md,
tensor-majority.md (ten bits), multi-factor-tensor.md,
asymmetric-sixteen.md, tensor-cancellation.md (tails),
finite-layout.md (short labels). Raw-only: no queries.
Ordinary root width $w$ largest $p$ (zero if empty).
Divide local target offset by $b$: record $a$, low-first remainder.
Literal $a=0$. Uniform $w$-bit $u$; send $u,u+a$ (XOR,
zero-extension). Low $p$ projections $x,y$ give target $i=x+y$.

Zero sends original digits at $x+E$: main packed distinct class
headers from raw-relation-counts.md when its guard holds, else
client-work.md witness order. Finite partitions increasing distinct
offsets. Send literal prefix and suffix. One forms
$L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$. Deficient rank: empty
component reply. Full rank: $V=L_y^\perp$. Canonical returns
$b+1$-bit fields at $V$ in Gray order on deterministic basis.

Palette low-frequency subspace $U$ (low $h$ support) has
$g=\dim(V\cap U)\ge h-c$ as active low rank $\le c$. Each
occupied block is $V$ intersect a coset of $U$. Use deterministic
increasing pivots for the kernel basis, projected high basis and
lifts. Gray-enumerate high blocks. Read each $H$-bit index and
its $b$-bit dictionary entry at that position; send label then
$2^g$ selected $b$-bit ranks in lifted low Gray order. Each
coefficient occurs once. Client regenerates orders and lengths
from shares/public data and restores residues using the label.
Finite layout uses direct labels; grouped-finite-labels.md also
packs labels and restricts rank packets with charged addresses.
Regional-replies.md uses region/chunk order and recovers canonical
coefficients from received tables and indices.

Rank drop: $y\odot c(v)=0$ for some nonzero $v$, hence
$y\in E$ and zero returned the target. Full rank:
\[
\sum_{h\in L_y}f(i+h)
=2^{d-p}\sum_{s\in L_y^\perp}(-1)^{\langle i,s\rangle}\widehat f(s).
\]
Here $\widehat f$ is unnormalized Walsh. Character sum over $L_y^\perp$
equals $2^{p-d}$ on $L_y$, zero off; division allowed modulo odd $Q$.
For $v\ne0$, $i+y\odot c(v)=x+y\odot(1+c(v))$ lies in $x+E$.
Full rank gives $2^d-1$ distinct other terms. Subtract them mod $Q$.
Recover target digit in $[0,2^b-1]$ and its required bit.

Queries precede replies. Each share is uniform on root masks
(empty in raw-only). Local state and share fix all addresses,
read bits and replies, including data-indexed dictionary addresses.
Only mask randomness, no client state. Literals read directly.

## State allowance of the main palette

$\omega_1=n/(b_1 2^{b_1})$. Eventually all $p\ge\lceil\ell/2\rceil$
pass, lead $p=\ell-O(\log\ell)$. Canonical $a_c=O(\sqrt n)=o(\omega_1)$
by decreasing powers and $b_1=O(\log\ell)$.
Spectral-palette.md, compact-chunks.md and fixed-candidate-ratio.md
give metadata density $(65536/(65535\ln2)+1/4096+o(1))2^{-b}$.
Lead $M_1 2^{-b_1}\le\omega_1$. Remainder $<M_1$ at $b\ge R=2b_0$
gives $\le M_1/(R2^R)\le(2/R)\omega_1$, $b_1\in\{R,R+1\}$.
Thus $m\le(65536/(65535\ln2)+1/4096+o(1))\omega_1$.
The linked rational check gives $a_c+m<(1443/1000)\omega_1$
eventually. Last $\tau$ arm smallest: $b_1\in\{2r+2,2r+3\}$,
others exponential powers $\le r+o(r)$ times polynomials.
Exact state test passes, aggregate excess equals one's.
This is below half the two-sided label layout's aggregate
first-width allowance.

## Total probes and communication

Minimum selection gives $\max(T,C)\le\min(n,(23/4)n^\theta\ell^\xi)$
by finite-layout.md. For the main option:

Default raw cost $\le\kappa_h z bM^\theta$ by repeated volume.
Full rank has $M^\theta/z=2^{p-d}$ frequencies. Each $2^g$ group
probes $H+b+b2^g$, sends $b+b2^g$, counting repeated index reads.
Both charges bounded by
\[
 bM^\theta\left(\kappa_h z+
 \frac{1+(H+b)/(b2^{h-c})}{z}\right).
\]
Extras $O(\varepsilon_h)$ uniformly vanish. Selection no larger.
Regional-replies.md eventually gives $bM^\theta(z+z^{-1}+3\sqrt2(e_g+e_m))$,
$e_g+e_m=O(\varepsilon_h(2/3)^{3s/2})$; mixed uses $e_{g,\circ}+e_{m,\circ}$
(compact-chunks.md, fixed-candidate-ratio.md). Convexity:
$z+1/z\le3/\sqrt2$ on $[1/\sqrt2,\sqrt2]$. Canonical $b+1$, no metadata.
Lead length $\le n$, cost $\le(3/\sqrt2+o(1))n^\theta b_1^\xi$.
The remaining primary length is below $M_1\le n/R$.
Each subsequent step leaves less than $1/R$ of its
remaining length. Since all widths are $O(b_0)$, their
combined bound is
\[
 O\!\left(b_0^\xi(n/R)^\theta/(1-R^{-\theta})\right)
 =o(n^\theta b_1^\xi).
\]
Suffix $O(b_0)$ and upload $\le2\ell$ lower order. Leading
constant $3/\sqrt2$ relative to $n^\theta b_1^\xi$, $\sqrt6$ for
$b_0^\xi$ as $b_1=2b_0+O(1)$, $2\sqrt2$ for $r_0^\xi$ since
$b_0<2(r_0+1)$. Strict bounds by $49^2>6\cdot20^2$ and
$283^2>8\cdot100^2$. Same for $W$ by repeated raw volume and
stated spectral counts.

Among the prior choices main eventually wins: $b_0=o(\ell)$ gives
$o(n^\theta\ell^\xi)$ versus finite-layout.md's
$\Omega(n^\theta\ell^\xi)$ fallback and linear raw/fixed-size bills.

## Charged palette work

Regenerate public trials, columns and bases above. Widths,
strides and local banks polynomial in $\ell$. Global addresses
$O(\ell)$ by addresses.md, including stride $KGb$ and offset
$(jG+t)b$ at dictionary row $j$, block $t$. Region pages/index
cost by regional-replies.md. Each occupied block uses $O(\ell)$
label/row work and transfer since $H+b\le\ell$ under guard.
Decode coefficient by one comparison/increment.

Raw Gray witnesses, dedup by constant radix passes of width
$\lfloor p/4\rfloor$. Second sort restores witness order when
used (client-work.md), or first sort gives distinct-prefix order
and bins. Raw server work including addresses/wire:
$O((A+2^{p/4}+2^{\lceil43p/64\rceil})\ell)$ per component.
Rank planning $\le n^{25/32}\operatorname{poly}(\ell)$ by
prefix-rank-counts.md, budgeted-prefix.md and the raw span,
quotient and relation-count proofs. Code generation
$2^d\operatorname{poly}(\ell)$; exact union, column repairs and
grouped labels $2^{3d}\operatorname{poly}(\ell)$ per component
(finite-layout.md, column-repair.md, pair-column-repair.md,
grouped-finite-labels.md). Binary elimination/Gray bases as above.
$O(\ell)$ decreasing cubes and $3\xi,43/64<\theta$ make these
code/bucket costs lower order. Addressed walks
$O(\ell\sum M^\theta)=O(n^\theta\ell/b_0^\theta)$.
Client-work.md and raw-histogram.md charge positions and replies.
Setup.md, spectral-palette.md and transform.md charge
$O(n\ell/\log_2\ell)$ Walsh and lower-order setup. Metadata in state.

## Relation to earlier work

[Finite-difference PIR](https://eprint.iacr.org/2025/2008).
[Doubly-Efficient Private Information Retrieval from Modular Forms](https://arxiv.org/abs/2611.11859).
Here: raw unions and masked-flat Walsh spectra.
