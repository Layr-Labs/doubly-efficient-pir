# A finite coded option with literal raw state

In proof.md notation, at $\ell\ge17$ take least $B\ge3$
with $4^B3^\ell\ge4^\ell$ and literal prefix length
$a=\min(n,\lceil 2n/2^B\rceil+2^{\lceil3\ell/4\rceil})$.
Partition the rest by width $B$ as in proof.md. Zero stores the input.
For $p\ge\lceil3\ell/4\rceil$ restrict low $B$ columns to
$c=\lfloor B/2\rfloor$ coordinates with its generation and ties.
Else use canonical components. Each $2^B$ block omits least missing
in $[0,2^B]$, storing $b$-bit ranks then $B+1$-bit labels.
Use proof.md replies (including literals), shifts, rank drop and recovery.

## Size, guards and cost

$3^{200}<2^{317}$ and $3^{12}>2^{19}$ give
\[
 \frac15<\frac{83}{400}<\xi<\frac5{24},\qquad
 \theta>\frac{19}{24}.
\]
At $17\le\ell\le19$, restricted cubes have $B=4,p\ge13,d\ge\xi p-1/2>2=c$. For $\ell\ge20$,
$5\le B\le\xi\ell+1<\ell/2$ and $d\ge\xi p-1/2
\ge\xi\ell/2+1/2\ge c$ since $\xi\ell/4>1$.
Thus $B\le p$. The multiplier
$\kappa_B=1+2^{-\lfloor B/2\rfloor}(4/3)^B$ is
$1+64/81$ at four, $\le1+256/243$ for $B\ge5$
(compare five and six, excess decays $8/9$ per two).
$A\le\kappa_B\sqrt2 M^\theta<M$ since $M^\xi>2^{13/5}>4$.
Canonical uses unrestricted ranks. The all-ones full-rank mask
gives $p-d\ge B-c$ via the block kernel.

Role-one overhead satisfies
\[
 \sum_{\rm block}(B+1)M/2^B+\sum_{\rm canon}M
 \le2n/2^B+2^{\lceil3\ell/4\rceil}
\]
by $M\le bM/B$, $B+1\le2B$ and distinct small powers, within the prefix. Since $2^\ell\le2n$, $2^B\ge n^\xi$,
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

For $17\le\ell\le24$ bound $((2B-1)/\ell)^\xi$ by $v$.
$P$ bounds prefix charge and $Q$ suffix plus upload,
in units of $n^\theta\ell^\xi$.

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

Check $v^{400}\ell^{83}>(2B-1)^{83}$.
Prefix convexity in $\log_2 n$ reduces to $k=\ell-1,\ell$:
\[
 ((2^{k+1-B}+1+2^{\lceil3\ell/4\rceil})/P)^{24}
 <\ell^5\,2^{19k}.
\]
For suffix and uploads use
$((32B+2\ell)/Q)^{24}<\ell^5 2^{19(\ell-1)}$.
$5^{19}7^{24}>25^{24}$ and $6^{19}>4^{24}$ give
$1-(B+1)^{-\theta}>18/25$ at four, $>3/4$ at five.
Each row gives endpoint factor times $v$ divided by the lower bound, plus $P+Q$, below $23/4$.

For $\ell\ge25$, $B\ge6$, $(2B-1)/\ell<137/300$ gives
$((2B-1)/\ell)^\xi<43/50$, and $7^{19}11^{24}>50^{24}$ gives
$(B+1)^{-\theta}<11/50$. Normalize prefix using $\ell^\xi>19/10$
to get $343/190$. Suffix plus upload $<13\ell$ ($B<\ell/3$)
normalizes to $<1/100$, using $n/\ell\ge2^{24}/25$,
$\theta>3/4$ and $(2^{24}/25)^3>1300^4$. Sum
$\frac{71}{20}\frac{43}{39}+\frac{343}{190}+\frac1{100}<\frac{23}4$.
For $\ell<17$, raw normalized cost is at most
$(2^{16}/16)^{5/24}=2^{5/2}<23/4$ since $2^\ell/\ell$ is increasing.
Minimizing gives $\max(T,C)\le\min(n,(23/4)n^\theta\ell^\xi)$.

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

## Extended ordinary search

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

Try $5\le p\le\min(20,\ell)$, $1\le h\le p$,
$u=p-h,H=2^u,B=2^h,J=hH$, and integer
$0\le f\le\min(\lfloor(J+u)/4\rfloor,\lfloor\tau/2\rfloor)$.
Use $\lambda=0$ or $\min(J+u-4f,\lfloor\tau\rfloor-2f)$
with outer $\tau=\tau(n)$, $b=\lfloor(n-J-u+\lambda)/2^p\rfloor\ge h$, $b>u$.
Use extended $d$, $1\le c\le\min(h,d)$, $p-d\ge h-c$,
the $(h,c)$ generator, volume $<2^p$ and completed union size $A$.

Source: prefixes $J+u-\lambda,u$, digit zero $v$ of $b-u$ bits,
other full digits, literal or four-record XOR suffix $s=n-2^pb-J-u+\lambda$.
With digit zero temporarily zero, high-Walsh the zero-low slice to
$X_j$ of sum zero. Take first $z\in[Hv,H(v+1))$ avoiding $-1-X_j\bmod Q$.
Exhaustion would give $2Hv+H+1\equiv0\pmod Q$ by summing all $H$ residues.
This is in $(0,2Q)$ and differs from $Q$ since $2^b-H\equiv H\pmod{2H}$.
Recover $v=\lfloor z/H\rfloor$. Block sum $B(X_j+z)\ne-B$ implies
one of the $B$ distinct $-1\pm t$ ($1\le t\le B/2$), summing to $-B$,
is absent. Omit first (increasing $t$, minus first). Zero stores
modified digits, one stores $b$-bit ranks and $h$-bit ordinals.

Zero keeps the first $4f$ prefix bits as row-major $2\times2$ words
of $f$ bits; one adds the two column XORs. For $f>0$ send row
$x\bmod2$, parity $y\bmod2$, and uncoded literals. Target $(r,c')$
uses $y=x\oplus1\oplus r\oplus c'$ so the word is in the row or
recovered with its column parity. Other shifts are ordinary,
low-aligned suffix, or zero for uncoded literals. Always answer
both prefixes and suffix. Uniform $p$-bit masks and deterministic
local execution give exact privacy and $2p\le2\ell$ upload.

At rank drop use proof.md raw recovery. Otherwise read selected ranks and
occupied labels. Each block has $2^g$ selected ranks; its threshold count
tells how many largest to increment (ties by frequency).
After ranks, send the shorter of all labels and counts (labels on ties).
Pack counts in occupied-block order as base $2^g+1$ digits,
$m=\min(16,L_g)$ per chunk, $L_g=K/2^g$, $K=2^{p-d}$.
Metadata $F(g)=\min(hL_g,(L_g/m)\lceil\log_2((2^g+1)^m)\rceil)$.
When $g$ increases by one $L_g$ halves. For fixed $m$ the width
at most doubles by $2^{g+1}+1\le(2^g+1)^2$; if $m$ halves the
width cannot increase. Thus $F$ is nonincreasing.

With $g_0=h-c\le g$, put $U=b(A+K)+J+2u-\lambda-f$.
$T=U+hK/2^{g_0}+T_s$, $C=U+F(g_0)+D_s+2p$ exclude suffix upload.
Heads use $n-s,n-s+\lambda+2f$ bits, so states are $n,\le n+\tau$.
Minimize $\max(T,C)$, ties by full block then $p,h,d,c,\lambda,f$,
literal first. At $f=0$ keep earlier funding options, with counts
costing at most $g+1$ bits each. Bounded $p$ gives $O(n\ell)$ work and eventual loss.
