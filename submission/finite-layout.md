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

Keep the base. For its minimum width $B_0$, try
$B_0\le B\le\min(2B_0,\lfloor\ell/2\rfloor-1)$.
Compute the prefix cap $a_0$ by the base formula at $B$.
Seed $a=\lfloor ja_0/\ell\rfloor$ for $0\le j\le\ell$,
partitioning $n-a$ at minimum width $B$.

For balanced $d_*$ use $d\in\{d_*-1,d_*,d_*+1\}\cap[1,p-1]$.
Try canonical, and at $p\ge\lceil3\ell/4\rceil$ try
$h\in\{B,b\}$, $h\le p$, $c=\min(d,c_0)$ with
$c_0\in\{\lfloor h/2\rfloor,\lfloor(2h+1)/3\rfloor,
\lfloor(3h+2)/4\rfloor\}$. Require $1\le c\le d$ and
$p-d\ge h-c$. Use conditional expectation and $A<M$.
Canonical $d_*$ passes. Block labels are least missing in
$[0,2^h]$ (valid by $h\le b$), using $h+1$ bits.

Rank candidates by $(V,J,h,c,d)$ or $(J,V,h,c,d)$.
Here $V=bA+V_{\rm charge}$, $J=M$ canonical,
$(h+1)M/2^h$ otherwise, and canonical $h=c=0$.
Record if $S_1=n-a-s_f+\sum J\le n$. Regardless of
eligibility update $a=\max(0,\min(a_0,\sum J-s_f))$.
Stop at consecutive repeat or six evaluations.
Ties: fixed then increasing $B$, seed, rule, evaluation.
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

At $\ell\ge8$ append two exact-union searches using
$\max(3,\lfloor B_0/2\rfloor)\le B\le\min(3B_0,\lfloor\ell/2\rfloor)$
with the same integer $B_0$ rule, prefix cap, seeds, order,
feedback, eligibility and six-evaluation limit.

Use $d\in[d_*-2,d_*+2]\cap[1,p-1]$, canonical and all
$1\le h\le\min(p,b)$, $1\le c\le\min(h,d)$ with
$p-d\ge h-c$ at $p\ge5$. Keep rank guards and protocol.
An empty partition sends only literals with $w=0$.
There are polynomially many trials. As before,
$B=\Theta(\ell)$, $a\le a_0=o(n)$ and $d=\xi p+O(1)$,
so $W=\Omega(n^\theta\ell^\xi)$ and palette wins eventually.

Add column-repair.md companions with the same state and feedback.

## Short spectral labels

Try $5\le p\le20$, first $h=p$ then $1\le h<p$,
$u=p-h,\ H=2^u,\ B=2^h,\ J=hH$. For $\lambda=0$ or
$\min(J+u,\lfloor\tau(n)\rfloor)$ use
$b=\lfloor(n-J-u+\lambda)/2^p\rfloor\ge h$, $b>u$.
Use extended $d$, $1\le c\le\min(h,d)$, $p-d\ge h-c$
(so $c=d$ at $h=p$), the $(h,c)$ generator and the
repeated volume $<2^p$ and completed union guards.
Let $A$ be the distinct union size.

Take literal prefixes $J+u-\lambda,u$ by role, digit zero $v$
of $b-u$ bits, full remaining digits, and literal or
four-record XOR suffix with $s=n-2^pb-J-u+\lambda$.
Set digit zero to zero and high-Walsh the zero-low slice,
giving $X_j$ with sum zero. Choose the first $z$ in
$[Hv,H(v+1))$ avoiding $-1-X_j\bmod Q$. If all interval
values occurred among these $H$ forbidden residues of sum
$-H$, then $2Hv+H+1=0\bmod Q$. This positive integer
below $2Q$ cannot be $Q$, as $2^b-H$ is not a multiple
of $2H$. Decode the original digit as $\lfloor z/H\rfloor$.

Right block $j$ sums to $B(X_j+z)\ne-B$ in the odd ring.
Omit the first missing of $-1-t,-1+t$ for $1\le t\le B/2$.
These $B$ distinct residues sum to $-B$. Store $h$-bit
ordinals and $b$-bit ranks on one, modified digits on zero.
The heads occupy $n-s,n-s+\lambda$ bits.

Use proof.md recovery. At full rank read labels and selected
ranks in occupied blocks. Send ranks
by frequency then the shorter of the label and threshold
count (label on ties). With $2^g$ ranks per block, the count
uses $g+1$ bits. Increment that many largest ranks, ties by
frequency. At rank drop use raw recovery. Always answer
prefixes and suffix. Use uniform $p$-bit masks ($p\le\ell$), ordinary
shift or low-aligned suffix shift, zero for literals.
Local deterministic execution gives exact view privacy.

Write $K=2^{p-d}$, $g_0=h-c$, $L=K/2^{g_0}$.
The kernel dimension satisfies $g\ge g_0$ and $\min(h,g+1)/2^g$ is nonincreasing,
\[
 T=b(A+K)+J+2u-\lambda+hL+T_s,\quad
 C=b(A+K)+J+2u-\lambda+\min(h,g_0+1)L+D_s+2p .
\]
Use suffix bills without uploads. Minimize $\max(T,C)$,
ties by full block first, then $p,h,d,c,\lambda$, literal first.
States $n,\le n+\tau(n)$ follow by adding the suffix.
Bounded $p$ gives $O(n\ell)$ work and eventual loss.
