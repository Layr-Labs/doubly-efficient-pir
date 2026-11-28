# A finite coded option with literal raw state

At $\ell\ge17$ take least $B\ge3$
with $4^B3^\ell\ge4^\ell$ and prefix length
$a=\min(n,\lceil 2n/2^B\rceil+2^{\lceil3\ell/4\rceil})$.
Partition by $B$ (proof.md); zero stores the input.
For $p\ge\lceil3\ell/4\rceil$ restrict low $B$ columns to
$c=\lfloor B/2\rfloor$ coordinates with its generation and ties.
Canonical elsewhere. Omit each block’s least missing in
$[0,2^B]$; store $b$-bit ranks then $B+1$-bit labels.
Use proof.md replies, shifts, rank drop and recovery.

## Size, guards and cost

$3^{200}<2^{317}$ and $3^{12}>2^{19}$ give
\[
 \frac15<\frac{83}{400}<\xi<\frac5{24},\qquad
 \theta>\frac{19}{24}.
\]
At $17\le\ell\le19$, restricted cubes have $B=4,p\ge13,d\ge\xi p-1/2>2=c$. For $\ell\ge20$,
$5\le B\le\xi\ell+1<\ell/2$ and $d\ge\xi p-1/2
\ge\xi\ell/2+1/2\ge c$ since $\xi\ell/4>1$.
Thus $B\le p$. For $\kappa_B=1+2^{-\lfloor B/2\rfloor}(4/3)^B$,
$\kappa_4=1+64/81$, $\kappa_{B\ge5}\le1+256/243$
(check five and six, excess decays $8/9$ per two).
$A\le\kappa_B\sqrt2 M^\theta<M$ since $M^\xi>2^{13/5}>4$.
Canonical unrestricted. All-ones rank gives $p-d\ge B-c$.

Role-one overhead satisfies
\[
 \sum_{\rm block}(B+1)M/2^B+\sum_{\rm canon}M
 \le2n/2^B+2^{\lceil3\ell/4\rceil}
\]
by $M\le bM/B$, $B+1\le2B$ and distinct small powers. This fits the prefix.
As $2^\ell\le2n$, $2^B\ge n^\xi$,
$a\le2n^\theta+1+2^{3/2}n^{3/4}$.
At $\ell\ge17$, $n\ge2^{16}$ and $\theta-3/4>1/24$
bound it by $2^{5/6}n^\theta<(9/5)n^\theta$.
As $n^\theta>100$, $a<(381/100)n^\theta<n$.
For $\ell\ge25$, $n\ge2^{24}$ gives that term
$\le\sqrt2 n^\theta$ and $a<(343/100)n^\theta$.

Spectral cost per term is $\le b+(B+1)/2^{B-c}\le b\lambda_B$,
with $\lambda_4=21/16,\lambda_5=23/20,\lambda_{\ge6}=55/48$.
At six/seven the extra ratio $\le7/48$ decays per two,
and $\kappa_{\ge6}\le1+2048/2187$.
For $z=2^{d-\xi p}\in[1/\sqrt2,\sqrt2]$, convex endpoints of
$\kappa_B z+\lambda_B/z$ give bounds $173/50,93/25,71/20$,
respectively (square positive numerators). Canonical $\kappa=1$,
$\lambda=1+1/b$. Multiply by $bM^\theta$ per component.
Remainders shrink by factor $\ge B+1$ (remainder $<M$).
For $b\le2B-1$ the sum uses multiplier
$n^\theta(2B-1)^\xi/(1-(B+1)^{-\theta})$.
Suffix and uploads cost $<32B+2\ell$.

For $17\le\ell\le24$ bound $((2B-1)/\ell)^\xi$ by $v$.
$P$ bounds prefix charge and $Q$ suffix plus upload,
in units of $n^\theta\ell^\xi$.

|$\ell$|$B$|$1000v$|$100P$|$1000Q$|
|---:|---:|---:|---:|---:|
|17|4|832|140|14|
|18|4|823|160|8|
|19|4|813|183|5|
|20|5|848|105|4|
|21|5|839|120|2|
|22|5|831|137|2|
|23|5|824|156|1|
|24|5|816|134|1|

Check $v^{400}\ell^{83}>(2B-1)^{83}$.
Prefix convexity in $\log_2 n$ reduces to $k=\ell-1,\ell$:
\[
 ((2^{k+1-B}+1+2^{\lceil3\ell/4\rceil})/P)^{24}
 <\ell^5\,2^{19k}.
\]
Suffix plus upload:
$((32B+2\ell)/Q)^{24}<\ell^5 2^{19(\ell-1)}$.
$5^{19}7^{24}>25^{24}$ and $6^{19}>4^{24}$ give
$1-(B+1)^{-\theta}>18/25$ at four, $>3/4$ at five.
Each row: endpoint factor times $v$ over the lower bound, plus $P+Q<23/4$ total.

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

Lead: $bM=n-o(n)$, $b\ge B=\Theta(\ell)$.
Thus $b2^{p-d}\ge bM^\theta/\sqrt2=\Omega(n^\theta\ell^\xi)$.

## Charged setup

Charge proof.md code work and addresses. Copy zero's bits.
Walsh uses $pM/2$ butterflies at $O(\ell)$ each, hence $O(n\ell)$
since $M\le bM/B$, $p=O(\ell)$ and $B=\Theta(\ell)$.
Mark $2^B+1$ flags per block and emit ranks in $O(2^B\ell)$.
Discard temporary arrays. Online addressing and recovery cost $O(\ell)$
per term.

## Public search for tighter finite layouts

Keep base. At $B_0$ try
$B_0\le B\le\min(2B_0,\lfloor\ell/2\rfloor-1)$.
Set cap $a_0$ by the base formula.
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
Record if $S_1=n-a-s_f+\sum J\le n$. Always update
$a=\max(0,\min(a_0,\sum J-s_f))$.
Stop at consecutive repeat or six evaluations.
Ties: fixed then increasing $B$, seed, rule, evaluation.
Since $a\le a_0=o(n)$ and remainder $<M\le n/B$ with $B=\Theta(\ell)$,
the lead has $bM=n-o(n)$. As $d=\xi p+O(1)$,
$b2^{p-d}=\Omega(n^\theta\ell^\xi)$ and palette wins eventually.
Charge polynomially many $2^d\operatorname{poly}(\ell)$ trials before data.

## Guarded exact count of the raw offset union

Repeat both searches afterward in their order. Start with count one
at zero span. Each column adds each count to the old span and its
join, even when equal. Drop full spans. Terminal sum is $|E|$.
At a stage with more than $2^{3d}$ proper spans use $A_{\rm cert}=A$.
Use two stages and $d^2$-bit row-slot trie keys.
Elimination, $p+1$-bit counts and $O(\ell)$-bit pointers cost
$\operatorname{poly}(\ell)$ per update and $2^{3d}\operatorname{poly}(\ell)$
per trial ($3\xi<\theta$).

Use $V=bA_{\rm cert}+V_{\rm charge}$ and retain $A<M$ for injectivity.
Deduplicate raw reads and replies, charging traversal and sort by $A$.
Retain prior trials, masks, decoders and spectral floors.

## Extended ordinary search

At $\ell\ge8$ append two exact-union searches using
$\max(3,\lfloor B_0/2\rfloor)\le B\le\min(3B_0,\lfloor\ell/2\rfloor)$
with the same integer $B_0$ rule, prefix cap, seeds, order,
feedback, eligibility and six-evaluation limit.

Try $d\in[d_*-2,d_*+2]\cap[1,p-1]$, canonical and
$1\le h\le\min(p,b)$, $1\le c\le\min(h,d)$, $p-d\ge h-c$
at $p\ge5$. Retain guards and protocol.
Empty partitions use literals, $w=0$.
As above $B=\Theta(\ell)$, $a=o(n)$, $d=\xi p+O(1)$; polynomially
many trials lose eventually by $W=\Omega(n^\theta\ell^\xi)$.

Add column-repair.md companions (same state and feedback).

## Short spectral labels

Try $5\le p\le\min(20,\ell)$, $1\le h\le p$,
$u=p-h,H=2^u,B=2^h,J=hH$, and integer
$0\le f\le\min(\lfloor(J+u)/4\rfloor,\lfloor\tau/2\rfloor)$.
With $N=2^p$, $\tau=\tau(n)$, set $\Lambda=\min(J+u-4f,\lfloor\tau\rfloor-2f)$.
Try $\lambda=0,\Lambda,(J+u-n)\bmod N$ within $[0,\Lambda]$.
Use $b=\lfloor(n-J-u+\lambda)/N\rfloor\ge h$, $b>u$.
Use extended $d$, $1\le c\le\min(h,d)$, $p-d\ge h-c$,
$(h,c)$ generator, volume $<N$ and completed union $E$, $A=|E|$.

Source: prefixes $J+u-\lambda,u$, digit zero $v$ of $b-u$ bits,
other full digits, then $s=n-2^pb-J-u+\lambda$ suffix bits.
With digit zero temporarily zero, high-Walsh the zero-low slice to
$X_j$ of sum zero. Take first $z\in[Hv,H(v+1))$ avoiding $-1-X_j\bmod Q$.
Exhaustion would give $2Hv+H+1\equiv0\pmod Q$ by summing all $H$ residues.
This is in $(0,2Q)$ and differs from $Q$ since $2^b-H\equiv H\pmod{2H}$.
Recover $v=\lfloor z/H\rfloor$. Block sum $B(X_j+z)\ne-B$ implies
one of the $B$ distinct $-1\pm t$ ($1\le t\le B/2$), summing to $-B$,
is absent. Omit first (increasing $t$, minus first). Zero stores
modified digits, one stores $b$-bit ranks and $h$-bit ordinals.

Zero stores its first $4f$ literals as a row-major $2\times2$ table
of $f$-bit words; one adds column XORs. For $f>0$ send row $x\bmod2$
and parity $y\bmod2$. For word $(r,c')$ use $y=x\oplus1\oplus r\oplus c'$
and recover from the row or matching parity.

Suffix order: literal, four-record XOR, common cyclic omissions
(four-record.md) by $p'\le p$ with their gates. Suffix bills $T_s,D_s$
exclude upload and states are $s,R_s\le s$ (left exactly $s$).
With $K=2^{p-d},k=\lceil N/A\rceil$ take
\[
 e=\min(\lfloor(J+u-\lambda-4f)/k\rfloor,
 \lfloor\tau\rfloor+s-R_s-\lambda-2f,bK).
\]
For $e>0$ group the next $ke$ left literals into $k$ words.
zero skips word $\lfloor x/A\rfloor$ and one stores their XOR, replying
with it only at $y\in E$. For a target in word $j$, match cell
$\{x:\lfloor x/A\rfloor=j\}$ in order into the first equally many
members of $E$. Match the two complements in order. If the word
was skipped, recover by XOR with all returned words in this group.
Send uncoded literals. Other shifts are ordinary, low-aligned suffix or zero.
Every map permutes uniform $p$-bit masks, with $2p\le2\ell$.
Local replies give exact view privacy.

At rank drop use proof.md raw recovery. Else read selected ranks
and occupied labels. In each block the count tells how many of $2^g$ ranks to
increment, largest first, ties by frequency.
After ranks, send the shorter of all labels and counts (labels on ties).
Pack counts in occupied-block order as base $2^g+1$ digits,
$m=\min(16,L_g)$ per chunk, $L_g=K/2^g$, $K=2^{p-d}$.
Use $F(g)=\min(hL_g,(L_g/m)\lceil\log_2((2^g+1)^m)\rceil)$.
Incrementing $g$ halves $L_g$. At fixed $m$, width
at most doubles by $2^{g+1}+1\le(2^g+1)^2$; if $m$ halves the
width cannot increase, so $F$ is nonincreasing.

With $g_0=h-c\le g$, $U=b(A+K)+J+2u-\lambda-f-e$.
Bad masks add $e$ and skip $bK$ or more in both bills.
$T=U+hK/2^{g_0}+T_s$, $C=U+F(g_0)+D_s+2p$ exclude suffix upload.
Heads use $n-s,n-s+\lambda+2f+e$ bits; the suffix gives $n,\le n+\tau$.
Minimize $\max(T,C)$, ties by full block then $p,h,d,c,\lambda,f$,
then suffix order. Since $e\ge0$, bills only improve.
Bounded $p$ gives $O(n\ell)$ work and eventual loss.
