# A finite coded option with literal raw state

Use proof.md notation and modulus. For $\ell\ge17$ take
least $B\ge3$ with $4^B3^\ell\ge4^\ell$ and set
\[
 a=\min\left(n,\left\lceil\frac{2n}{2^B}\right\rceil
                      +2^{\lceil3\ell/4\rceil}\right).
\]
Use $a$ literal prefix bits and partition the remainder as
in proof.md at width $B$. Zero stores all input. For
$p\ge\lceil3\ell/4\rceil$ restrict the low $B$ columns to
$c=\lfloor B/2\rfloor$ message coordinates using proof.md
generation and ties; smaller components are canonical.
Each $2^B$ block omits the least missing in $[0,2^B]$,
storing $b$-bit ranks then $B+1$-bit labels.
Send prefix, suffix and raw offsets, and at full rank send
occupied labels and ranks in proof.md order. Use its shifts,
rank drop, inversion and correction. Local masks give privacy.

## Exact size, public guards and finite cost

$3^{200}<2^{317}$ and $3^{12}>2^{19}$ give
\[
 \frac15<\frac{83}{400}<\xi<\frac5{24},\qquad
 \theta>\frac{19}{24}.
\]
For $17\le\ell\le19$, $B=4$, $p\ge13$ in restricted
cubes and $d\ge\xi p-1/2>2=c$. For $\ell\ge20$,
$5\le B\le\xi\ell+1<\ell/2$ and $d\ge\xi p-1/2
\ge\xi\ell/2+1/2\ge c$ since $\xi\ell/4>1$.
Thus $B\le p$. The multiplier
$\kappa_B=1+2^{-\lfloor B/2\rfloor}(4/3)^B$ is
$1+64/81$ at four, $\le1+256/243$ for $B\ge5$
(compare five and six, excess decays $8/9$ per two).
$A\le\kappa_B\sqrt2 M^\theta<M$ since $M^\xi>2^{13/5}>4$.
Canonical uses unrestricted ranks. Full-rank blocks
have $\ge2^{B-c}$ terms, so $p-d\ge B-c$ by the all-ones mask.

Role-one overhead satisfies
\[
 \sum_{\rm block}(B+1)M/2^B+\sum_{\rm canon}M
 \le2n/2^B+2^{\lceil3\ell/4\rceil}
\]
by $M\le bM/B$, $B+1\le2B$ and distinct small powers.
The prefix funds it. Since $2^\ell\le2n$, $2^B\ge n^\xi$,
$a\le2n^\theta+1+2^{3/2}n^{3/4}$.
At $\ell\ge17$, $n\ge2^{16}$ and $\theta-3/4>1/24$
bound the last term by $2^{5/6}n^\theta<(9/5)n^\theta$.
As $n^\theta>100$, $a<(381/100)n^\theta<n$.
At $\ell\ge25$, $n\ge2^{24}$ instead gives
$<\sqrt2 n^\theta<(142/100)n^\theta$ and $a<(343/100)n^\theta$.

Spectral cost per term is $\le b+(B+1)/2^{B-c}\le b\lambda_B$,
with $\lambda_4=21/16,\lambda_5=23/20,\lambda_{\ge6}=55/48$.
The extra ratio at six/seven is $\le7/48$ and decays per two.
Similarly $\kappa_{\ge6}\le1+2048/2187$.
For $z=2^{d-\xi p}\in[1/\sqrt2,\sqrt2]$, convex endpoints of
$\kappa_B z+\lambda_B/z$ give bounds $173/50,93/25,71/20$,
respectively (square positive numerators). Canonical $\kappa=1$,
$\lambda=1+1/b$. Multiply by $bM^\theta$ per component.
Successive remainders shrink by at least factor $B+1$
since remainder $<M$. With $b\le2B-1$ the summed multiplier is
$n^\theta(2B-1)^\xi/(1-(B+1)^{-\theta})$.
Suffix and uploads cost $<32B+2\ell$.

For $17\le\ell\le24$ the following table gives
rational upper bounds $v$ on $((2B-1)/\ell)^\xi$,
$P$ on the prefix charge, and $Q$ on the suffix
and upload charge. The last two columns are in
units of $n^\theta\ell^\xi$.

| $\ell$ | $B$ | $1000v$ | $100P$ | $1000Q$ |
|---:|---:|---:|---:|---:|
| 17 | 4 | 832 | 140 | 14 |
| 18 | 4 | 823 | 160 | 8 |
| 19 | 4 | 813 | 183 | 5 |
| 20 | 5 | 848 | 105 | 4 |
| 21 | 5 | 839 | 120 | 2 |
| 22 | 5 | 831 | 137 | 2 |
| 23 | 5 | 824 | 156 | 1 |
| 24 | 5 | 816 | 134 | 1 |

The table satisfies $v^{400}\ell^{83}>(2B-1)^{83}$.
The prefix ratio is convex in $\log_2 n$. At both
$k=\ell-1,\ell$ test
\[
 ((2^{k+1-B}+1+2^{\lceil3\ell/4\rceil})/P)^{24}
 <\ell^5\,2^{19k}.
\]
For suffix and uploads use
$((32B+2\ell)/Q)^{24}<\ell^5 2^{19(\ell-1)}$.
These are integer tests after clearing denominators.
$5^{19}7^{24}>25^{24}$ and $6^{19}>4^{24}$ give
$1-(B+1)^{-\theta}>18/25$ at four, $>3/4$ at five.
Endpoint factor times $v$ over this lower bound plus
$P+Q$ is below $23/4$ in each row.

At $\ell\ge25$, $B\ge6$ and $(2B-1)/\ell<137/300$
give $((2B-1)/\ell)^\xi<43/50$.
$7^{19}11^{24}>50^{24}$ gives $(B+1)^{-\theta}<11/50$.
Divide the prefix bound by $\ell^\xi>19/10$ to get
$343/190$ in the same units. Suffix and uploads cost
$<13\ell$ since $B<\ell/3$. Their normalized ratio is
$<1/100$ by $n/\ell\ge2^{24}/25$, $\theta>3/4$ and
$(2^{24}/25)^3>1300^4$. Thus
$\frac{71}{20}\frac{43}{39}+\frac{343}{190}+\frac1{100}<\frac{23}4$.
For $\ell<17$, raw-only ratio $(n/\ell)^\xi\le
(2^{16}/16)^{5/24}=2^{5/2}<23/4$ by monotonicity of
$2^\ell/\ell$. Minimizing gives $\max(T,C)\le
\min(n,(23/4)n^\theta\ell^\xi)$.

The lead has $bM=n-o(n)$ and $b\ge B=\Theta(\ell)$,
so $b2^{p-d}\ge bM^\theta/\sqrt2$ forces
$\Omega(n^\theta\ell^\xi)$. Palette wins eventually.

## Charged setup

Use proof.md addresses and code work. Copy zero's bits and
compute each Walsh with $pM/2$ butterflies at $O(\ell)$ per
butterfly. Since $M\le bM/B$, $p=O(\ell)$ and $B=\Theta(\ell)$,
setup is $O(n\ell)$. Use $2^B+1$ flags per block to find labels
and emit ranks in $O(2^B\ell)$ work, then discard flags and arrays.
Online addressed terms and recovery cost $O(\ell)$ each.

## Public search for tighter finite layouts

Retain the layout above as one candidate. Write $B_0$ for
its minimum record width. Also try each integer
$B_0\le B\le\min(2B_0,\lfloor\ell/2\rfloor-1)$.
Let $a_0$ be the prefix formula above with this $B$.
For each $0\le j\le\ell$ start at
$a=\lfloor ja_0/\ell\rfloor$. Partition $n-a$ using
minimum width $B$ at each trial.

For original balanced $d_*$ try canonical
$d=d_*-1,d_*,d_*+1$ in $[1,p-1]$. At
$p\ge\lceil3\ell/4\rceil$ also try $h\in\{B,b\}$,
$h\le p$, same $d$, $c=\min(d,c_0)$ with
$c_0$ one of $\lfloor h/2\rfloor,\lfloor(2h+1)/3\rfloor,
\lfloor(3h+2)/4\rfloor$. Require $1\le c\le d$,
$p-d\ge h-c$. Use proof.md's conditional expectation,
requiring $A<M$. Canonical $d_*$ passes. For blocks
delete least missing from $[0,2^h]$ in $h+1$ bits, valid
by $h\le b$. Substitute $h$ for $B$ in protocol above.

Use $V=bA+V_{\rm charge}$, $q_{\rm label}=h+1$ for blocks.
Overhead $J$ is $M$ canonical or $(h+1)M/2^h$ block.
From each prefix seed select per component least
$(V,J,h,c,d)$ or, in second search, $(J,V,h,c,d)$.
Canonical $h=c=0$. With suffix $s_f$ record as eligible iff
$S_1=n-a-s_f+\sum J\le n$. Update prefix to
$\max(0,\min(a_0,\sum J-s_f))$ regardless of eligibility.
Stop on consecutive repeat or after six evaluations.
Tie order: fixed then increasing $B$, seed index $j$,
choice rule and evaluation order.

Since $a\le a_0=o(n)$, $B=\Theta(\ell)$ and remainder
$<M\le n/B$, the lead has $bM=n-o(n)$. Thus
$d=\xi p+O(1)$ forces $b2^{p-d}=\Omega(n^\theta\ell^\xi)$
and palette wins eventually. Charge polynomially many
$2^d\operatorname{poly}(\ell)$ trials before reading input.

## Guarded exact count of the raw offset union

Repeat both searches with guarded union certificates.
Put these after earlier trials with the same internal order.

Start with count one at the zero span. Each column adds every
count to the old span and its join, even when equal. Discard
full spans; terminal counts sum to $|E|$. At a stage exceeding
$2^{3d}$ proper spans use $A_{\rm cert}=A$. Store two stages.
Trie keys have $d^2$ padded row-slot bits. Elimination,
$p+1$-bit counts and $O(\ell)$-bit pointers cost
$\operatorname{poly}(\ell)$ per update, hence
$2^{3d}\operatorname{poly}(\ell)$ per trial with $3\xi<\theta$.

Use $V=bA_{\rm cert}+V_{\rm charge}$, retaining $A<M$
for injectivity. Deduplicate before raw reads and
replies; traversal and sorting still use $A$.
Prior trials, masks, decoding and spectral floors
stay in force.

## Extended search across ordinary component sizes

At $\ell\ge8$ append two exact-union searches. Compute
$B_0$ by its integer rule regardless of fallback.
Use $\max(3,\lfloor B_0/2\rfloor)\le B\le
\min(3B_0,\lfloor\ell/2\rfloor)$.
Keep clipped prefix budget, seeds, guards, six evaluations,
component rules, order, feedback and eligibility except
for expanded trials. Use union certificates at $A<M$.

Try $d\in[d_*-2,d_*+2]\cap[1,p-1]$, canonical and
all $1\le h\le\min(p,b)$, $1\le c\le\min(h,d)$
with $p-d\ge h-c$ at partition's $p\ge5$.
Delete least missing as above. Keep states and protocol.
An empty partition has $w=0$, only literals.

Polynomially many trials in $\ell$, $d=\xi p+O(1)$.
At large $n$, $B=\Theta(\ell)$ and
$a_0\le\lceil2n/2^B\rceil+2^{\lceil3\ell/4\rceil}=o(n)$.
Leading $bM=n-o(n)$ and $b\ge B$ give
$W=\Omega(n^\theta\ell^\xi)$, preserving eventual palette choice.

Add column-repair.md companions with the same state and feedback.

## One full spectral block with short label

Try $5\le p\le20$, $N=2^p$, $b=\lfloor(n-p)/N\rfloor\ge p$.
Use $p$ literal prefix bits on zero, then $Nb$ ordinary bits
and a literal or four-record XOR suffix. Use extended
dimensions with conditional generator $h=p,c=d$. Require repeated witness volume $<N$ and a completed
guarded union of size $A$.
Use proof.md recovery.

Modulo $Q=2^b+1$, omit the first absent of $-1-j,-1+j$
for $j=1,\ldots,N/2$. The distinct candidates sum to $-N$, while the spectrum
sums to $ND_0\ne-N$.
Store $b$-bit ranks and the $p$-bit omission ordinal.
At full rank read ordinal and $K=2^{p-d}$ ranks. Send ranks
by frequency then $e=p-d+1$ bits counting ranks at least the omission.
The client increments that many largest ranks, ties by
frequency. At deficient rank use the ordinary raw recovery.
Always answer prefix and suffix. Use ordinary $p$-bit
masks with low suffix shifts or zero for literals.
Uniform masks and deterministic local execution give private views.
States are $n,\le n$ and
\[
 T=b(A+K)+2p+T_s,\quad C=b(A+K)+3p+e+D_s.
\]
Suffix bills exclude uploads. Minimize $\max(T,C)$, then
$p,d$, literal first. At bounded $p$ setup and online
cost $O(n\ell)$ including addresses. Linear bills lose eventually.
