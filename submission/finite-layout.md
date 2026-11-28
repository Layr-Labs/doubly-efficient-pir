# A finite coded option with literal raw state

At $\ell\ge17$, least $B\ge3$ with $4^B3^\ell\ge4^\ell$. Prefix $a=\min(n,\lceil 2n/2^B\rceil+2^{\lceil3\ell/4\rceil})$.
Zero stores input. Use proof.md; restrict low
$B$ columns to $c=\lfloor B/2\rfloor$ when $p\ge\lceil3\ell/4\rceil$,
canonical otherwise. Omit least missing $[0,2^B]$, with $B+1$-bit
labels after $b$-bit ranks.

## Size, guards and cost

$3^{200}<2^{317}$ and $3^{12}>2^{19}$ give
\[
 \frac15<\frac{83}{400}<\xi<\frac5{24},\qquad
 \theta>\frac{19}{24}.
\]
Restricted cubes at $17\le\ell\le19$: $B=4,p\ge13,d>2=c$.
For $\ell\ge20$, $5\le B\le\xi\ell+1<\ell/2\le p$ and
$d\ge\xi p-1/2\ge\xi\ell/2+1/2\ge c$ ($\xi\ell/4>1$).
$\kappa_B=1+2^{-\lfloor B/2\rfloor}(4/3)^B$: at four $1+64/81$,
for $B\ge5$ at most $1+256/243$ (five/six then excess factor $8/9$
per two). $A\le\kappa_B\sqrt2 M^\theta<M$ since $M^\xi>2^{13/5}>4$.
All-ones rank gives $p-d\ge B-c$.

Right overhead fits prefix:
\[
\sum_{\rm block}(B+1)M/2^B+\sum_{\rm canon}M
\le2n/2^B+2^{\lceil3\ell/4\rceil}
\]
by $M\le bM/B$, $B+1\le2B$, distinct small powers.
$2^\ell\le2n$, $2^B\ge n^\xi$ give $a\le2n^\theta+1+2^{3/2}n^{3/4}$.
At $\ell\ge17$, $n\ge2^{16}$ and $\theta-3/4>1/24$ give
$2^{5/6}<9/5$ as coefficient, hence $a<(381/100)n^\theta<n$
using $n^\theta>100$.
At $\ell\ge25$, $n\ge2^{24}$ gives term $\le\sqrt2 n^\theta$,
$a<(343/100)n^\theta$.

$b+(B+1)/2^{B-c}\le b\lambda_B$ with
$\lambda_4=21/16,\lambda_5=23/20,\lambda_{\ge6}=55/48$
(six/seven extra $\le7/48$, decays per two);
$\kappa_{\ge6}\le1+2048/2187$.
For $z=2^{d-\xi p}\in[1/\sqrt2,\sqrt2]$, square at convex endpoints:
$\kappa_Bz+\lambda_B/z$ bounded by $173/50,93/25,71/20$ respectively.
Canonical $\kappa=1,\lambda=1+1/b$. Multiply by $bM^\theta$.
Remainder $<M$: lengths shrink by $\ge B+1$. With $b\le2B-1$ sum factor
$n^\theta(2B-1)^\xi/(1-(B+1)^{-\theta})$. Suffix/upload $<32B+2\ell$.

At $17\le\ell\le24$, bound $((2B-1)/\ell)^\xi$ by $v$, prefix
and suffix/upload by $P,Q$ in $n^\theta\ell^\xi$ units.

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

$v^{400}\ell^{83}>(2B-1)^{83}$. Prefix convex in $\log_2 n$:
check $k=\ell-1,\ell$.
\[
 ((2^{k+1-B}+1+2^{\lceil3\ell/4\rceil})/P)^{24}
 <\ell^5\,2^{19k}.
\]
Suffix plus upload:
$((32B+2\ell)/Q)^{24}<\ell^5 2^{19(\ell-1)}$.
$5^{19}7^{24}>25^{24}$, $6^{19}>4^{24}$ give $1-(B+1)^{-\theta}$
$>18/25$ at four, $>3/4$ at five. Each endpoint times $v$ over
this bound plus $P+Q$ is $<23/4$.

At $\ell\ge25$, $B\ge6$, $(2B-1)/\ell<137/300$ give
$((2B-1)/\ell)^\xi<43/50$. $7^{19}11^{24}>50^{24}$
gives $(B+1)^{-\theta}<11/50$; $\ell^\xi>19/10$ gives $P<343/190$.
$B<\ell/3$ gives suffix/upload $<13\ell$, $Q<1/100$ by
$n/\ell\ge2^{24}/25$, $\theta>3/4$, $(2^{24}/25)^3>1300^4$.
Sum $(71/20)(43/39)+343/190+1/100<23/4$.
For $\ell<17$, raw $(n/\ell)^\xi\le(2^{16}/16)^{5/24}<23/4$
by increasing $2^\ell/\ell$. Thus $W\le\min(n,(23/4)n^\theta\ell^\xi)$.
Lead $bM=n-o(n)$, $b\ge B=\Theta(\ell)$ gives
$b2^{p-d}\ge bM^\theta/\sqrt2=\Omega(n^\theta\ell^\xi)$.

## Setup and finite search

Pay proof.md code, addresses and copies. Walsh $O(pM\ell)$ sums to
$O(n\ell)$ by $p=O(\ell)$, $b\ge B=\Theta(\ell)$. Flags/ranks
$O(2^B\ell)$ per block, online $O(\ell)$ per term.

Keep base; try $B_0\le B\le\min(2B_0,\lfloor\ell/2\rfloor-1)$,
base cap $a_0$, seeds $a=\lfloor ja_0/\ell\rfloor$ ($0\le j\le\ell$),
partition $n-a$ at $B$. For $d\in[d_*-1,d_*+1]\cap[1,p-1]$,
canonical (passes $d_*$) or, if $p\ge\lceil3\ell/4\rceil$, $h\in\{B,b\}$,
$h\le p$, $c=\min(d,c_0)$,
$c_0\in\{\lfloor h/2\rfloor,\lfloor(2h+1)/3\rfloor,\lfloor(3h+2)/4\rfloor\}$.
Require $1\le c\le d$, $p-d\ge h-c$, conditional expectation, $A<M$.
Least missing $[0,2^h]$ ($h\le b$), $h+1$-bit labels.

Keys $(V,J,h,c,d)$ or $(J,V,h,c,d)$, $V=bA+V_{\rm charge}$.
Canonical $(J,h,c)=(M,0,0)$; other $J=(h+1)M/2^h$.
Keep if $n-a-s_f+\sum J\le n$; always update
$a=\max(0,\min(a_0,\sum J-s_f))$, stop at repeat of last or six.
Ties base, $B$, seed, rule, step. $a\le a_0=o(n)$, remainder $<M\le n/B$,
lead $bM=n-o(n)$. $d=\xi p+O(1)$ gives $b2^{p-d}=\Omega(n^\theta\ell^\xi)$.
Poly public trials at $2^d\operatorname{poly}(\ell)$ each.

## Exact raw union

Repeat searches. Start with one at zero. Send each count to
old and joined spans (both if equal); drop full spans.
Sum terminal counts for $|E|$. Above $2^{3d}$ spans use $A_{\rm cert}=A$.
Two tries with $d^2$-bit padded row keys, elimination,
$p+1$-bit counts and $O(\ell)$-bit pointers cost
$2^{3d}\operatorname{poly}(\ell)$ ($3\xi<\theta$).
$V=bA_{\rm cert}+V_{\rm charge}$, $A<M$. Charge traversal/sort by $A$.

## Extended ordinary search

At $\ell\ge8$ append both exact-union searches with
$\max(3,\lfloor B_0/2\rfloor)\le B\le\min(3B_0,\lfloor\ell/2\rfloor)$.
Old caps/seeds/order/feedback/guards/six-step limit. Use
$d\in[d_*-2,d_*+2]\cap[1,p-1]$, canonical or $1\le h\le\min(p,b)$,
$1\le c\le\min(h,d)$, $p-d\ge h-c$ at $p\ge5$. Empty: literals, $w=0$.
Poly trials, $B=\Theta(\ell)$, $a=o(n)$, $d=\xi p+O(1)$: eventual loss.
Add column-repair.md companions, same state/feedback.

## Short spectral labels

Try $5\le p\le\min(20,\ell)$, $1\le h\le p$,
$u=p-h,H=2^u,B=2^h,J=hH$, and integer
$0\le f\le\min(\lfloor(J+u)/4\rfloor,\lfloor\tau/2\rfloor)$.
With $N=2^p$, $\tau=\tau(n)$, set $\Lambda=\min(J+u-4f,\lfloor\tau\rfloor-2f)$.
$\lambda=0,\Lambda,(J+u-n)\bmod N$ in $[0,\Lambda]$,
$b=\lfloor(n-J-u+\lambda)/N\rfloor\ge h$, $b>u$.
Extended $d$, $1\le c\le\min(h,d)$, $p-d\ge h-c$;
$(h,c)$ generator, volume $<N$, completed $E$, $A=|E|$.

Prefixes $J+u-\lambda,u$, first digit $v$ ($b-u$ bits), others
full, suffix $s=n-2^pb-J-u+\lambda$. Zero first digit temporarily;
high-Walsh low-zero slice gives $\sum X_j=0$.
First $z\in[Hv,H(v+1))$ avoiding $-1-X_j\bmod Q$: exhaustion
sums to $2Hv+H+1=0\bmod Q$, impossible since in $(0,2Q)$ and
$2^b-H\equiv H\pmod{2H}$. $v=\lfloor z/H\rfloor$. Block sum
$B(X_j+z)\ne-B$ excludes all $B$ distinct $-1\pm t$ occurring
($1\le t\le B/2$, sum $-B$). Omit first by $t$, minus first.
Zero modified digits; one $b$-bit ranks, $h$-bit ordinals.

First $4f$ left literals: row-major $2\times2$ words, column XORs on one.
Send row $x\bmod2$, XOR $y\bmod2$. For $(r,c')$ use
$y=x\oplus1\oplus r\oplus c'$; decode from row or matching XOR.

Literal, four-record XOR, cyclic tails (four-record.md), eligible
$p'\le p$. States $s,R_s\le s$, bills $T_s,D_s$ without upload.
Pool remaining left prefix, cyclic left literals, terminal suffix in
order ($P$ bits). $K=2^{p-d}$, $L=\min(bK,\lfloor\tau\rfloor+s-R_s-\lambda-2f)$.
Maximize $e\le L$ with $P'\le P$, $AP'\ge Ne$, $P'=qe+r$,
$0\le r\le q$, $r<e$; fallback $e=0$. Largest such $P'$:
encode first $P'$ bits with $q$ ordered basis copies, sum after each
of first $r$ copies. One sends syndrome on $E$. Zero skips $e$ cyclic
slots from $\lfloor xP'/N\rfloor$. Sum spacing $\ge e+1$ yields
basis or $e-1$ units plus sum, invertible. Cyclic start interval
gives each skipped cell $\le\lceil Ne/P'\rceil\le A$ masks.
Match to first equally many $E$ masks, then complements in order.
Recover from returned bits/syndrome. Other shifts ordinary,
low-aligned tail or zero. Uniform local views, upload $2p\le2\ell$.

Alternatively $r=\min(L,\lfloor P/2\rfloor)>0$ stripes of width
$k=\min(\lfloor P/r\rfloor,\lceil N/A\rceil)$, widen first $P-rk$ by one
if $k<\lceil N/A\rceil$. One stores XORs. Zero skips $\lfloor xk_i/N\rfloor$
in width $k_i$. Offer XOR on $E$ plus $a_i=\max(0,\lceil N/k_i\rceil-A)$
consecutive good masks on their ordered cycle. Load $j=\lceil\sum a_i/(N-A)\rceil$.
Skip cell size $\le\lceil N/k_i\rceil$: match to first equally many offers,
then ordered complements. Recover by XOR, same privacy.
$(q,\sigma)=(e,e)$ or $(r,r-j)$ (state, good saving); larger $\sigma$, syndrome first.

Rank drop: proof.md raw recovery. Else read ranks/labels, send
ranks and shorter label/count list (labels first). Increment largest
ranks per count, frequency ties. Pack block order, radix $2^g+1$,
$m=\min(16,L_g)$, $L_g=K/2^g$, $K=2^{p-d}$.
$F(g)=\min(hL_g,(L_g/m)\lceil\log_2((2^g+1)^m)\rceil)$ weakly
decreases: $L_g$ halves, width at most doubles as
$2^{g+1}+1\le(2^g+1)^2$ (no growth if $m$ halves).

$g_0=h-c\le g$, $U=b(A+K)+J+2u-\lambda-f-\sigma$.
Bad masks lose this saving but skip $bK\ge\sigma$.
$T=U+hK/2^{g_0}+T_s$, $C=U+F(g_0)+D_s+2p$ (no tail upload).
Heads $n-s,n-s+\lambda+2f+q$; total $n,\le n+\tau$.
Minimize $W$: full block then $p,h,d,c,\lambda,f$, suffix.
If $\lfloor\tau\rfloor\le512$, retest winner's $(p,h,d,c)$:
$0\le\lambda\le\min(J+u,\lfloor\tau\rfloor+64)$, $0\le f\le512$,
$4f\le J+u-\lambda$, $\lambda+2f\le\lfloor\tau\rfloor+s-R_s$.
Retain winner. Old groups fit $P'=\lceil N/A\rceil e$.
Bounded $p$: $O(n\ell)$ work, eventual loss.

### Refine winning stripes

Good slack $\delta_y=\min(h(L_{g_0}-L_g),F(g_0)-F(g))$.
Stripe groups $i=0,1$ narrower first, sizes $r_i$, demand $D_i=r_i a_i$.
Least $j\ge0$: $z_y=\min(r,j+\delta_y)$ meets
$\sum_y\min(r_i,z_y)\ge D_i$, $\sum_y z_y\ge D_0+D_1$ (good masks).
Uniform ceiling feasible. Allocate $D_0$ in mask order, first
$(z_y-r_1)_+$ then up to $\min(z_y,r_0)$ total. Remaining clipped
at $r_1$ meets $D_1$ since
$\sum_y\min(r_1,z_y)-\max(0,D_0-\sum_y(z_y-r_1)_+)\ge D_1$.
Each group assigns consecutive cyclic stripes in mask order,
$\le r_i$ per mask, total $D_i$ gives $a_i$ each. Skip empty groups.
Bad offers/target matching unchanged. Good extras $\le j+\delta_y$,
$\sigma=r-j$. Same states, prior first.

### Short ordinary suffix

For the winning layout try short-label child at $s$, $p'<p$,
$\lambda=f=q=0$, literal/four-record/cyclic tails. Pool child left
literals in order. Keep outer codes, require pool capacity and
$R_s\le\min(s,s+\lfloor\tau(n)\rfloor-\lambda-2f-q)$ (outer values).
Order by $\max(T_s,D_s),T_s+D_s$, width, $h,d,c$, tail. Substitute
only if outer $W$ falls. All reply, charge child $T_s,D_s$ alone.
Nonpool child targets use its low-aligned shift.

Then retest $0\le f\le512$, $4f\le J+u-\lambda$,
$2f+\lambda\le\lfloor\tau\rfloor+s-R_s$. Keep heads/tail; recompute
pool, syndrome and stripes. Add child's slack at low $p'$ bits of $y$
to $\delta_y$ in allocator. Child drop saves
$b'K'+\min(h'L'_{g'_0},F'(g'_0))$ (empty spectrum).
Both bills absorb sum; bad-mask bound stays. Prior first.

Also $p=21,22$ with $p\le\ell$, $\lambda=f=q=0$, old tails,
guards/bills, prior first.

Zero-funded $b=u\ge h$, $5\le p\le\min(22,\ell)$, empty digit zero.
First $z\in[0,H)$ avoiding $-X_j\bmod Q$. Exhaustion contradicts
$H(H-1)/2\equiv1\bmod Q$ since $H=Q-1$, $\sum_j X_j=0$.
Nonzero block sums: omit first missing $\pm t$, $1\le t\le B/2$,
in old order. Old zero-funded rules and ties.

### Several adjusted digits

Zero-funded $5\le p\le\min(23,\ell)$, $h\le b<u$, $r=2^{u-b}\le16$.
Prefixes $J+rb,rb+r$. Omit source slots $kB$ ($0\le k<r$), initially
zero; other slots in order. Heads $Nb+J+rb+r$; require
$0\le s=n-Nb-J-rb-r<N$, old tails. High Walsh $X_j$: choose first
$a_g\in[0,Q)$ avoiding $-X_j$ for $j\equiv g\pmod r$ ($Q-1$ entries).
Replace zeroed slots by inverse $r$-Walsh of $a$ mod $Q$.
High Walsh gains $a_{j\bmod r}$; block sums nonzero. Omit first
missing $\pm t$. Zero stores $b$-bit words and extra flags at
selected adjusted slots; one ranks/labels. Recover ordinary source
indices. $U=b(A+K)+J+2rb+2r$ (up to $r$ extra raw bits).
Ties prior, then $p,h,d,c,b$, tail.

For last three families, zero-funded residue/prefix $s_0,L_0$.
Try endpoints $\lambda$ of
$[\max(0,-s_0),\min(L_0,\lfloor\tau(n)\rfloor,N-1-s_0)]$ if nonempty.
Left literals $L_0-\lambda$, $s=s_0+\lambda$, $f=q=0$.
Head bills drop by $\lambda$, states $n-s,n-s+\lambda$.
Old suffixes and minimum, prior first.

### Pack adjusted fields

Zero-funded adjusted rows: powers of two $2\le g\le\min(r,2^{b-1})$,
$m=r/g$. Consecutive $g$-slot groups store radix-$Q$ fields in
$bg+1$ bits since $(1+2^{-b})^g\le e^{1/2}<2$.
Other raw words $b$ bits in order. Prefixes $J+rb,rb+m$,
heads $Nb+J+rb+m$, $0\le s=n-Nb-J-rb-m<N$.
Read each touched group once, send requested $b+1$-bit residues.
Over $bA$ charge probes $m((g-1)b+1)$, replies $r$.
Literals $J+2rb+m$, other bills, shifts, recovery as before.
Minimize $W$: prior, then $p,h,d,c,b,g$, suffix.

Winning unpacked added row, $f=q=0$, no ordinary child:
fix $p,h,b,d,c$. Try old $\lambda$ and
$\lambda_-+\lfloor a(\lambda_+-\lambda_-)/8\rfloor$, $a=0,\ldots,8$.
At each suffix pool actual left literals in source order.
With $f=0$ use syndrome/exact stripes,
$q\le\min(\lfloor\tau\rfloor+s-R_s-\lambda,bK)$.
Adjusted raw/spectral terms and saving $\sigma$. Prior first.

Ungrouped zero-funded extensions $(p_{\max},r_{\max})=(24,64),(25,128)$,
in order, $p\le\ell$, prior first.

## Partition into zero-funded heads

Try $b_0(p)=\lceil p/3\rceil,\lceil2p/7\rceil,\lceil p/4\rceil,
d_*+\lceil\log_2p\rceil$ in order. At each residue choose largest
$p\ge12$ fitting at $b_0(p)$, then largest fitting $b$. $h=\min(b,p)$, $c=d$.
Strict/equal/multi-adjusted head for $b>u,b=u,b<u$, no cap
on $r=2^{u-b}$; no funding or internal tail.
Head length/state $L=Nb+J+(r(b+1)\text{ if }b<u\text{ else }u)$.
Extended $d\le h$, volume $<N$. Exact census, else repeated lows
plus all flags once, synthetic order. Key $(T,F(h-d),d)$.
$d_*$ fits as $\xi p+1/2\le p/4$, $\sqrt2N^\theta<N$ for $p\ge12$.

$L-Nb$ weakly decreases (including $J$), $\le3N/4$ for $b\ge3$.
Hence steps $\le N$, residue $<N$, widths decrease. Zero sends
literal residue. All heads answer low projections of root masks.
XOR target head's shift only (zero for residue), giving uniform marginals.
Sum bills without local uploads plus two root masks. States $n,\le n$.
$W$, prior first. $b=\Theta(p)$ since next width fails at $b_0=\Theta(p)$.
Lead $Nb=n(1-o(1))$, $bK=\Omega(n^\theta\ell^\xi)$: eventual loss.
Prior planning budget, $O(\ell)$ heads per trial.

Repeat for $p\ge5$, add starts $\max(3,d_*+j)$, $j=0,1,2$.
$1\le c\le d$, $p-d\ge h-c$; key $(T,F(h-c),d,-c)$, prior first.
At $5\le p<12$, $1\le d_*\le\lceil p/4\rceil$ by rounding.
At $b=2$, overhead $\le11N/16$. Label probes $hK/2^{h-c}$.

For each expanded partition repeat with escape header:
$e=\lfloor r/Q\rfloor$, $S=\min(r,b+1+\operatorname{bitlen}(e)+e\log_2r)$.
If $S<r$, take smallest least-frequent synthetic $z$ (count $\le e$).
Store $a-\mathbf1_{a>z}$, zero at escapes. Append $z$ ($b+1$ bits),
count ($\operatorname{bitlen}(e)$), sorted $\log_2r$-bit ordinals
padded to $e$. Send/read once, even with repeats. Decode $z$ at
escapes, else $w+\mathbf1_{w\ge z}$ on synthetic slots.
Prefixes $J+rb,rb+S$; heads $Nb+J+rb+S$; $U$ uses $J+2rb+2S$.
At $S=r$ use flags. On increasing $b$, $r$ at least halves, $rb$ drops,
$S$ grows $\le1$ (both $e,\log_2r$ nonincreasing).
Thus overhead weakly decreases through exit to $u$.

Also grouped $G=8,32,128,512$, $g=\min(G,2^{b-1},r)$, $m=r/g$.
Same starts, old grouped bills, no head tails. Repeated list:
read touched groups once; send repeated lows and distinct flags
in synthetic order. Each distinct slot contributes to $bA$.
$m=\max(r/G,r/2^{b-1},1)$; $rb+m$ weakly decreases to $u$ at exit.
Both families retain sizing/shifts/loss. $W$, prior first.

Set $B=\lfloor\tau\rfloor+s$, per head left literals $L_0$.
For $a=0,\ldots,16$ and $k=\lceil N/A\rceil$, debit
$g=\min(B,\lfloor a\min(\lfloor L_0/k\rfloor,bK)/16\rfloor)$
in head order (zero absent exact census). Then debit $2f$ in order,
$f=\min(\lfloor B/2\rfloor,\lfloor(L_0-kg)/4\rfloor)$.
First $4f$ word parity. Next $kg$: one stores XOR of $k$ chunks.
Zero skips $\lfloor x/A\rfloor$, one sends XOR on $E$.
Match skipped cell into $E$, then complements. Good saves $g$,
bad omits $bK\ge g$; both save $f$. Target low permutation fixes
root upper bits, uniform marginals. States $n,n-s+\sum(2f+g)$.
Bills save $\sum(f+g)$. $W$, prior then $a$.

Repeat $a=1,\ldots,16$, $k=\min(w,\lceil N/A\rceil)$,
$w=2,3,4,6,8,12,16,24,32,48,64$, with $g$ cyclic width-$k$
stripes and word parity. Same state/lift. Save $f+g-j$,
$j=\lceil g(\lceil N/k\rceil-A)_+/(N-A)\rceil$. Bad omits $bK\ge g$.
$W$, prior then $w,a$.

Use least $j\ge0$ with $\sum_{y\notin E}\min(g,j+\delta_y)
\ge g(\lceil N/k\rceil-A)_+$. Mark rank at $h$, keep it in
high transitions including full spans. Count terminal full by mark.
Caps $2^{18}$ low, $(d+1)2^{18}$ marked states; else uniform.
One-group quotas $\min(g,j+\delta_y)$, slack absorbs extras.
Same bad case/match/state/savings/order.

Fund all full unfunded partitions by start then growing, restricted,
escape, grouped by cap. Also proper nonempty prefixes, longest first,
literal residue on zero. Join each distinct first head and each
smaller-width full unfunded tail, fund full and proper prefixes.
Undo winner funding. Try one nonleading head, fixed $p$, reduce $b$
by 1--4 to $b'\ge\max(3,d_*)$. Try restricted, escape, grouped with
smaller footprint. Recompute starts/residue and fund. All compare $W$,
prior first, last order head, decrement, format.

Use adjustment coefficients in all seven starts. Per class $j\bmod r$,
$\sum X_j=0$ by Walsh cancellation on zeroed $kB$, $k<r$. Were
first missing $a_g=Q-1$, the forbidden values $0,\ldots,Q-2$ sum
to $1\bmod Q$. Store $rb$ coefficient bits and compact other raw slots.
On synthetic touch read all $a$ once, inverse Walsh mod $Q$.
Send lows/distinct flags. Prefixes $J+rb,rb$, heads $Nb+J+rb$.
Literally charge $J+2rb$, extras over $bA$ $(r-1)b$ probes and $r$
replies. $rb$ decreases to $u$ at exit. Same sizing/shifts/loss.
$W$, prior first.

For winning coefficient heads choose $\nu=\log_2r$ high columns
maximizing minimum nonzero-witness zeros $j$ (all subsets if $\le16384$,
else current; prior first). Move them to positions $h,\ldots,h+\nu-1$,
stable groups. Low ranks, union size invariant. A witness hitting a
translated synthetic coset gives at least $2^j$ points there.
Extra probes over $bA$: $(r-2^j)b$. If $k>0$ distinct synthetic
slots hit, send shorter of selected lows/flags and full coefficient
bank (old first), lengths determined by mask including repeats.
No bank for $k=0$. Extra reply $\min(k,b(r-k))\le\lfloor rb/(b+1)\rfloor$.
Same states/shifts; $W$, prior first.

For all coefficient partitions and proper nonempty prefixes,
place all coefficient heads, then fund adaptively. Prior first.

Undo funding. Single sweep on winning exact coefficient heads,
$p\le26,d\le7$. Omitting a column gives proper-span counts $n_S$.
Replacement $z$ yields
$A_z=\sum n_S+\sum_{\dim S<d-1}n_S+\sum_{\dim S=d-1,z\in S}n_S$.
Legal $z$: first $c$ coordinates low, all $d$ high. In column order,
choose least $(A_z,z)$ with strict gain and volume $<N$, else keep.
Redo placement for changes, fund; $W$, prior first.

At $p\le26,d\le6$ try two best strict pair steps on exact coefficient
heads (pair-column-repair.md). Also try minimum-$W$ full unfunded
list having coefficient heads among seven starts, single sweep first
on equally eligible heads. Re-place changes and fund; prior first.

Undo winning funding and use the single-column sweep also on exact
noncoefficient heads, $p\le26,d\le7$. Keep their representations and
rank caps. Recompute raw bills with the new $A$, redo adaptive funding.
Compare $W$, prior first.

Undo funding. Exact $p\le26,d\le6$: try seed $u=0,\ldots,63$.
At each column set $u=(1664525u+1013904223)\bmod2^{32}$, choose
$\lfloor u/2^{16}\rfloor\bmod m$ among $m$ minimizing ordinals in order.
Keep exact unions, volume $<N$, first per low/high multiset pair.
Single sweep on six least $(|E|,\text{seed})$; take least repaired
$(|E|,\text{seed})$ only for strict gain. Re-place/fund changes. Prior first.

Undo funding. Same exact caps: try current and unrestricted conditional
columns with single sweep (exact union, volume $<N$). Enumerate subset
spans, least rank with $h$ columns, then lex first $h$ indices. Move low,
map greedy new-order basis to standard coordinates, $c=\max(1,\text{rank})$.
Permutations/basis changes preserve counts and volume. Rebill with $h-c$,
place coefficients. Minimize head $(\max(T,C-2p),C,T)$, prior first.
Fund changed list, compare $W$.

Undo funding, exact head $p,b\le26,d\le6$. At fixed $p$ try
$b'\in[\max(2,b-2),b]$, $h'\in[\max(2,\min(b',h)-3),\min(p,b',h+3)]$,
different pairs. Current columns at $d$ or unrestricted repaired
at $d$ and extended ranks $\le\min(6,h')$. Exact union, volume $<N$,
minimum-span placement. Recompute $u,J,r$, length $Nb'+J+rb'$
with coefficient placement if adjusted, $Nb'+J+u$ otherwise.
Test each fitting prefix including replacement, literal residue.
Rebill/fund. $W$, prior then head, $b',h'$, rank, source (current first),
prefix length. Large leading head fixed.

Repeat for two distinct heads, allow unchanged widths/heights.
Remove incumbents, dedup $(p,b,h,\text{columns})$. Keep first six
per key $(T,C,L),(C,T,L),(T-L,C-L,L),(L,T,C)$ ($L$ length),
stable ties/dedup. Head pairs, shortlist product, feasible containing
prefixes shortest first. Rebill/fund, $W$, prior first. Bounded
heads, cubic list count.

On placed exact coefficient winners, $p,b\le26,d\le6,r\le512$,
try current positions, then all subsets if $\le128$, else swaps (old then new).
Dedup synthetic multisets.
Move columns as above. Enumerate reachable outside subset spans $S$.
Starting at $S$, count subsets of the $\nu$ synthetic columns by span.
Coset hits $k=r-F_S$ raw slots ($F_S$ full-rank count).
Extra maxima: $b(r-k)\mathbf1_{k>0}$ and $\min(k,b(r-k))$
over $S$ as probe/reply extras. Keep other bills, allocations/quotas. Rebuild offers; high order preserves good counts by low rank. Head key $(\max(T,C-2p),C,T)$, then whole $W$,
prior first. Same bounds.

At $n\le2^{29}$ literal residue $s$ of winning partition,
$F=\min(\lfloor s/4\rfloor,\lfloor(\lfloor\tau\rfloor+s)/2\rfloor)$.
Keep funding or redo adaptively, budget minus $2\lfloor aF/16\rfloor$
($a=1,\ldots,16$), actual residue bills. Largest $f\le F$ fitting
$2f$ right bits. First $4f$ suffix bits: old $2\times2$ word parity,
root low-bit shift. Suffix bills $s-f$, states $n,n-s+\sum(2f_i+g_i)+2f$.
$W$, prior then $a$.

Same cap, unfunded pre-terminal winner. Give $s$ to one head
in order (add to stripe $L_0$). Word parity fits original prefix.
Stripes use remaining prefix then terminal bits, each once.
Same offers/quotas/debits/savings from unpooled bills. Pooled
target lifts owner's stripe permutation; other routing fixed.
$W$, prior first. Also pairs $i<j$ in order, $a=1,\ldots,7$.
Give first $\lfloor as/8\rfloor>0$ suffix bits to $i$, rest to $j$.
Each affects only own stripe capacity. Same shared budget/fits,
target matching/lift by owner, bills/state/privacy. $W$, prior first.

On unfunded pre-terminal winner try one exact coefficient head
($p,b\le26,d\le6,r\le1024$). Radix-$Q$ groups of power-of-two size
$2\le g\le512$, $g<r$, $g\le2^{b-1}$. Move final $m=r/g$ left
literals to right for group overhead. Same head length/left state,
right budget minus $m$, funding on shorter prefix.
Try current internal group coordinates, then all synthetic subsets
of that size if $\le128$, first per multiset. Exact outside-span
load census for each of $m$ groups by other synthetic bits.
Hits $k_j$ give extra maxima of $\sum_{j:k_j>0}(b(g-k_j)+1)$ probes,
$\sum_j k_j$ replies. Group order: greatest extra bill, then probes,
replies (minimize, prior first). Unfunded or adaptive, whole $W$.

Same trials with migrated escape ranks. If $r<Q$, first omitted
in $0,\ldots,r$ fits $S=\log_2r+1$ bits. Else least-frequency escape
and padded list, $e=\lfloor r/Q\rfloor$,
$S=b+1+\operatorname{bitlen}(e)+e\log_2r$. Require $S\le r$.
Store ranks/escapes, transfer $S$ prefix literals to pay metadata.
Read metadata once if hit. For $k$ hits send shorter lows/flags
or ranks plus metadata (lows first). Extra probes $S$ on hit,
replies $\min(k,S)$; largest $k$ at zero outside span. Same budget/$W$.

Joint escape headers.
Up to eight eligible: all subsets of size at least two, by size
then head order. Else all pairs then eligible prefixes of size
three or more. Debit sum of $S$ before funding, shorten
changed prefixes. Unfunded/adaptive, same routing/state/bills; whole $W$, prior first.

Repeat escape trials at $r<Q$.
Synthetic sum is $a_0\ne Q-1$ by inverse Walsh and coefficient
admission. Set $c=r^{-1}(-1-r(r-1)/2)\pmod Q$. The $r$ distinct
$(c+j)\bmod Q$, $0\le j<r$, sum to $-1$, so one is absent.
First absent ordinal fits $S=\log_2r$ bits. Same codec,
migration/bills with new $S$. For $r\ge Q$ keep old escape.
Require at least one shortened header in each trial. $W$, prior first.

For $r\ge Q$ let $k=r/(Q-1)$. If $k\le Q$, then $e=k-1$.
Use labels other than $k^{-1}\bmod Q$. If each appeared at least
$k$ times, all counts would be $k$ and sum $-1$, contradicting
$a_0\ne-1$. Choose least frequency (least label ties), count $\le e$.
Label ordinal now $b$ bits, same count/list, so old header minus one.
Repeat trials with at least one shortened escape.
Same codec, budget, bills and $W$.

At $n\le2^{31}$ rebuild all seven unfunded coefficient partitions.
Per exact head $p\le26,d\le6$, apply the minimum-span selector
(current and unrestricted repaired codes, same head key).
Try full list and proper prefixes, longest first, literal residue.
For each also convert all eligible escape headers (latest label
rules). Require budget, test unfunded/adaptive. $W$, prior first.

At $n\le2^{29}$, try one/two escape migrations, unfunded pre-terminal winner. Let $R=\lfloor\tau\rfloor+s$ and
$M$ the migration debit. Try only $0<M-R\le\ell$, no parity/stripes.
Same $W$, prior first. If selected, $\sigma=M-R$, else zero.
States $n,n-s+M=n+\lfloor\tau\rfloor+\sigma$. No other trial uses $\sigma$.

At $n\le2^{31}$ for each coefficient start with lead $p_0$,
try $p=p_0,p_0-1,p_0-2$ ($p\ge5$), largest fitting $b$ then
$b-1,b-2$ meeting start minimum. First per $(p,b)$, minimum-span
head. On remainder: literal or seven tails of smaller lead width
with minimum-span placement, full and prefixes longest first.
Try unchanged or all eligible escape migrations. Actual residue
$s$, right budget $\lfloor\tau\rfloor+s$, one root upload pair.
Unfunded/adaptive, $W$, prior first.

## Spectral coset count table

At $n\le2^{29}$ after selection, try each short-label ordinary
partition head with $p,b\le26,d\le6,2\le h\le12$ using the
direct $h$-bit labels and radix packets of Short spectral labels.
Skip suffix pooling/word parity plans. Remove this head's parity
or stripes and restore its unfunded bills. Keep other allocations.
For low mask $z$ let $D_z(v)=\sum_{j<h}v_jz_jc_j$, where
$c_j$ is generator column $j$. Let $U=\operatorname{im}D_{\mathbf1}$,
$t=\dim U\ge2$, $e=h-t+1$, $a=\#\{z:\operatorname{im}D_z=U\}$.
Enumerate spans $H$ of high column subsets, $r=\dim H$.
For each $0\le u\le\dim(H\cap U)$ use first $u$ independent
vectors in increasing ordinal there, spanning $J$. Use the largest $m$ with $R=ae2^{m+u}\le\lfloor n/8\rfloor$
and $m$ high columns in $H$, skipping if $m=0$ fails.
Take the largest ordinal
weight-$m$ mask $F$ from those positions.

For each $z$ with image $U$, block $w$ supported in $F$, and
$j\in J$, append in increasing tuple order the $e$-bit number of
slots $v$ with $D_z(v)=j$ whose stored rank is at least the
omitted residue in that block. Read this count instead of the label when the
occupied coset has this syndrome and block. Recover increments
by largest ranks, as in grouped-finite-labels.md.
For these ranks the usual radix-$2^{h-t}+1$ packet costs at most
$e$ bits per count, hence at most $h$. Use it also at equality.
Other blocks use the label to compute the packet digit. For lower
ranks retain old reply choices; deficient masks send no spectrum.
The client uses the same public rank test and block-order packet.

At full rank there are $L_i=2^{p-d-h+i}$ occupied blocks at
low rank $i$. At rank $t$, restrict the high syndrome map to the
$m$ free high coordinates and reduce modulo $J$ in $H$.
Its kernel has at least $2^{\max(0,m-r+u)}$ blocks. For each,
the high syndrome is in $J\le U$ and equals the low syndrome in
characteristic two. Thus the label-probe bill is at most
\[
 \max\bigl(\max_{i<t\ {\rm reachable}}h\lfloor L_i\rfloor,\
       hL_t-(t-1)2^{\max(0,m-r+u)}\bigr)
\]
(empty max zero). Do not increase the original grouped packet
bill of the unfunded head. Keep its ordinary routing and rank reads.
Skip if the label-probe bill does not fall. Use least tuple
(label-probe bill, $R,F,r$, member bitset of $J$) per head.
Minimize whole $W$, prior first then head order.
Append only one table if selected; $\rho=R$, otherwise zero.
Public ordinal arithmetic gives contiguous addresses. All new
generation, address and packet work has fixed finite caps.

Also start from the incumbent before count tables. With the same
guards and one table candidate per head, try retaining its existing
adaptive rank-slack stripes and word parity. Skip nonadaptive or
joint-slack shapes and require the exact good-mask rank census
within cap $2^{18}$. Let $P_i$ be the charged label-probe term
at rank $i$ above, $P=\max_i P_i$, and let $D_i$ be the old
radix/label reply bound at rank $i$ with $D$ its head bound.
Use slack $\min(P-P_i,D-D_i)$ and the same two-group demand test
and schedule. Recompute the least quota $q$. For $g$ stripes
and word parity $f$ the unfunded bills drop by $f+g-q$.
Keep stripe sizes and state bits. Regenerate the public target
permutations from the new schedule. Add only the table charge $R$.
Minimize complete $W$, prior first then head order.

Finally use that pre-table partition and the same guards.
Per head keep the original row. Starting at cap $\lfloor n/8\rfloor$,
take the best single table above, then repeat with cap $R-1$
until none fits. For each retain the unfunded row if its probes
fall and the funded row if eligible and either bill falls.
Metadata cost is $R$. Sort rows by $(R,T,C,F,r,J,f,g,
\text{stripe shape},\text{quota})$, with absent fields zero
or empty and $J$ ordered by its member bitset.

Form head prefixes in order. Keep sums of the metadata and probe
and reply bills; add the common literal and root-query costs once.
Sort by $(\sum R,T,C)$, preserving generation order on ties.
Discard over-budget states and states weakly dominated in all
three entries by an earlier one. Future choices add the same
independent terms, proving valid pruning. Use minimum
$(W,\sum R,T,C)$, and keep the incumbent on equal $W$.
Each head stores and addresses its own table; $\rho=\sum R\le n/8$.
All new work retains the finite cap.

## Two gates on one table

Also try one head of the pre-table winner, restoring its unfunded
bills under the same guards. For each $(H,u,J)$ above, try all positive $m$ fitting
the cap alone and the smallest/largest ordinal supports $F$.
Put $v=2^{\max(0,m-\dim H+u)}$. For each $m+u$ keep the first
20 distinct $(v,F,J,r)$, decreasing $v$ then increasing $F,J,r$,
using member bitsets. Pair distinct $(F,J)$. Write $F_{12}=F_1\cap F_2$,
$J_{12}=J_1\cap J_2$, $m_i=|F_i|$, $u_i=\dim J_i$. Store one
threshold per distinct $(z,w,j)$ of either gate, in tuple order:
\[
 R=ae\bigl(2^{m_1+u_1}+2^{m_2+u_2}-2^{|F_{12}|+\dim J_{12}}\bigr).
\]
Require $R\le\lfloor n/8\rfloor$. Overlap at any query is at most
$2^{|F_{12}|}$ blocks, so replace the single-gate hit lower bound by
$\max(v_1,v_2,v_1+v_2-2^{|F_{12}|})$. Keep only pairs whose
spectral label-probe upper bound $P$ falls. Take the first 24
distinct $(P,R,\text{pair})$, using the sorted ordinal gate tuples.

If $p-h\le18$, also take the first four such tuples per
$\operatorname{bitlen}(R)$ and refine all shortlisted pairs.
For each high query mask $y_H$, let $\Lambda(F)$ be the span of
its selected high columns in $F$. Count
\[
 B(F,J)=2^{|F|-\dim\Lambda(F)+\dim(\Lambda(F)\cap J)}.
\]
This is the kernel size of the high syndrome on $F$ modulo $J$.
Compute the minimum of $B(F_1,J_1)+B(F_2,J_2)-B(F_{12},J_{12})$
over $y_H$ with $U+\Lambda(\text{all high})$ full rank. This is
the exact minimum union hit count at low rank $t$. Recompute $P$;
other ranks retain their probes and reply formats. Select the least
same tuple with updated $P$, compare whole $W$, prior first then
head order. Store only this table if selected and charge $\rho=R$.
Inherit finite enumeration/address guards.

## Remove unreachable table keys

In any selected table with $p-h\le18$, let $C(w)$ span high
columns at ones of $w$.
Store only its keys $(z,w,j)$ with $j\in C(w)$, preserving
tuple order and all $e$-bit fields. The high syndrome sums a subset of these columns, so all
queried keys survive.
Generate spans and ordinals by public finite enumeration.
Sum retained field widths across heads for $\rho$. Inherit
bills, routing, other fields and work caps.

## Finite canonical lead

At $n\le2^{29}$ try $p\in[5,26]$ with $M=2^p\le\lfloor n/8\rfloor$.
Take $b=\min(26,\lfloor n/M\rfloor)$ and its next two smaller
widths $\ge8$. Consume $bM$ raw bits. Try $1\le d\le\min(6,p)$
with unrestricted generator and its unrestricted repair used
by minimum-span selection. Require the repeated guard $A<M$;
use exact distinct $E$. Zero stores raw digits, one the full
$(b+1)$-bit Walsh residues modulo $2^b+1$ as in proof.md.
No header or synthetic slots. Choose the smallest
$B=b|E|+(b+1)2^{p-d}$, ties by $d$.

On remainder try literal or the seven smaller-width coefficient
tails of alternate-leading, full and prefixes longest first,
minimum-span rows with or without all eligible escape migrations.
No stripes, parity or tables. With literal $s$, require tail
migration debit $\le\lfloor\tau\rfloor+s$. Use one $p$-bit
root mask pair and the usual target lift. Bills
$T=B+s+\sum_j T_j$, $C=B+s+2p+\sum_j(C_j-2p_j)$.
Minimize $W$, prior first then decreasing $p,b$ and tail order.
Extra spectral bits $\rho=M$ if selected. States $n$ and at most
$n+\tau+\rho$. Inherit bounded ordinary recovery/address work.

## Canonical partition at every length

Also try this uncapped layout.
On a remaining length $l\ge256$ take the largest $M=2^p$
with $8M\le l$. Consume $bM$ bits, $b=\lfloor l/M\rfloor$,
$8\le b\le15$. Remainder $<M$; finish with $s<256$ literal
bits on zero. Use original proof.md dimension and unrestricted conditional-mean generator, unrepaired.
Write $A^-=\lfloor(2^d-1)(3/2)^p\rfloor$; $|E|\le A^-\le
\sqrt2 M^\theta<M$ since $p\ge5$. Charge $bA^-+(b+1)2^{p-d}$
per component, storing raw digits on zero and full residues on one.
Use proof.md queries/recovery, sorted distinct $E$, max-width
root masks and literal identity.
Charge $s$ probes and reply bits, and both root words to communication.
Choose for strictly lower $W$. States $n,n-s+\rho$,
$\rho=\sum M\le\lfloor n/8\rfloor$, no other fields.

Setup uses transform.md and $O(2^d\operatorname{poly}(\ell))$
public work per row. Gray-enumerate witnesses and radix-sort
offsets in fixed passes. Eliminate and Gray-enumerate the
annihilator. Charge $O(\ell)$ per address, copy, sign or operation. Client regenerates order, addresses fields, binary-searches
corrections in $O(2^d\ell^2)$ work.
Since $b=O(1)$, $2^d=O(M^\xi)$ and widths decrease, setup
is $O(n\ell/\log_2\ell)$ and online work per side $O(n^\theta\ell)$.

## Finite rank labels without a literal prefix

At $n\le2^{32}$ use canonical lead rules with $2M\le n,b\ge2$.
Through $2^{31}$ the $p$ cap is 26 at $n\le2^{29}$ and 27 otherwise.
At $2^{31}<n\le2^{32}$ try only $p=28$ leads, with the same
tail tests and smaller widths. Use the same repair at 27 and 28.
Other caps persist. For repaired $d\le6$ try
$1\le h\le\min(p,b,14)$.
Reorder columns by the minimum-span rule for $h$ low positions
and let $c$ be its rank cap. Permuting coordinates preserves $|E|$.
For each $2^h$-slot frequency block omit its first absent
residue in $[0,2^h]$. Such a residue always exists and lies
in the ring's canonical range since $h\le b$. Store $b$-bit
deletion ranks and $h+1$-bit labels; no synthetic raw slots.
Charge extra $J=(h+1)2^{p-h}\le\lfloor n/8\rfloor$ directly
on one, without using any of the $bM$ data bits.

Put $K=2^{p-d}$. The maximum label probes are
$P=(h+1)K/2^{h-c}$. For a full-rank query, let $g$ be the low syndrome nullity.
There are $L=K/2^g$ occupied blocks. With $m=\min(16,L)$, send a label
or count ranks at least that label and pack counts in radix $2^g+1$ in chunks of $m$,
whichever is shorter, labels on a tie. Restore residues from
the label or by incrementing the largest ranks. Set
\[
 D=\max_{h-c\le g\le\min(h,p-d)}
 \min\bigl((h+1)L,\ (L/m)\operatorname{bitlen}((2^g+1)^m-1)\bigr).
\]
The head has probes $b(|E|+K)+P$, replies $b(|E|+K)+D$.
Use least (probes,replies,$J,d,h$) per $p,b$.
After the preceding complete selection, repeat $p=28$ trials
with the local packed groups below despite their standalone guard.
Compare complete $(W,S_1)$, prior first; within the repeated
trial use the same row ordering with $a=0$ ungrouped, then $a$.
Use the same tail tests and root lift as finite canonical lead,
passing $J$ as $\rho$. Same $W$ comparison and bounded work.

## Ranked tails charged directly

At $n\le2^{29}$ keep an incumbent rank-label lead and
try smaller directly charged ranked rows.
With residue $s$ and last width $p$, take largest feasible
$p_0<p$ with $2^{p_0+1}\le s$, then also $p_0-1,p_0-2,p_0-3$
down to five. For each try the same three fitting digit widths
and the best affordable ranked row above. Share cap
$R=\sum J\le\lfloor n/8\rfloor$. Use one root upload.
At each of seven extensions retain first four prefixes per key:
$(W+s,T,C,R)$, $(W+\lfloor s/a\rfloor,s,R)$ ($a=2,4,8$),
$(T+s,R,C)$ and $(C+s,R,T)$, stable ties and deduplication.
Prefix $C$ includes one root upload, $W=\max(T,C)$.
Test each retained prefix with literal $s$ on zero, keeping
strictly lower complete $W$. Stop expanding $s<64$ or
$W$ no lower than incumbent. States $n,n-s+R$, $\rho=R$.
Same recovery and masks.

## Packed labels on directly charged rows

At $n\le2^{29}$ try one rank-label head of the incumbent.
Keep $h$ and take $g=2^a\le\min(16,2^{h-1},2^{p-h})$, $a\ge1$.
Minimize low $h+a$ column rank $r'$. Use $c'=\max(1,r')$.
Store groups of $g$ consecutive labels in radix $2^h+1$,
low first, each in $gh+1$ bits since $(1+2^{-h})^g<2$.
Read each occupied group once and unpack its labels.
Use $J=(gh+1)2^{p-h-a}$ and label probes
$(gh+1)K/2^{h+a-c'}$. Recompute reply bound $D$ above using
the actual rank of the first $h$ columns. Rank reads and
per-block reply inversion are as before. Regenerate the raw
offsets for the permuted code, preserving their count.
No extra query fields. Replace $J$ in $\rho$ and prefer smaller
$(W,S_1)$, prior then head and increasing $a$ on ties.

## Search ranked partitions by binary carry

Through $2^{32}$ try pure directly charged ranked layouts.
Keep old caps through $2^{31}$, then $p\le28$. At each $p$
try no row or admitted $b\in[2,26]$ ranked rows, grouped
or ungrouped, with the same code caps. Process $p=5$ upward. Start with
$s_0=n\bmod32$ literal bits and carry $c=0$.
For each row take $b=0$ when absent and set
$\lambda=(n_p-c-b)\bmod2$, $c'=(c+b+\lambda-\!n_p)/2$,
where $n_p$ is input length bit $p$. Add $\lambda2^p$ literals.
The selected lower widths together have length
$(n\bmod2^{p+1})+2^{p+1}c'$ by the carry identity.
Reject $c'>\lfloor n/2^{p+1}\rfloor$ or total label bits
$R>\lfloor n/8\rfloor$.

Whenever adding a row of width $p$, evaluate ending with
$2^{p+1}(\lfloor n/2^{p+1}\rfloor-c')$ further literals.
Charge all literals to $T$ and the reply, then one $2p$ upload.
Sort the resulting rows by decreasing width, with literals last.
For extensions keep undominated $(R,T,D)$ at each carry,
where $D$ excludes uploads. Sort by these three values, stable ties,
and keep a prefix unless an earlier one is no higher in all three.
The future choices and remaining length formula depend only on
the carry and width, so additive dominance preserves the minimum
complete $W$. Endings are evaluated before pruning, since a later
coded extension resets the root width. Prefer lower $(W,S_1)$
among evaluated endings, prior first. With total literal $s$,
states $n,n-s+R$ and $\rho=R$. Same local decoding/root lifts.
All new planning has fixed finite bounds.

## Final canonical dimension rounding

After all inherited trials, repeat the uncapped canonical
partition. Per head try the original $d$ and the least $d$
with $2b4^d3^p\ge(b+1)4^p$. Take the smaller canonical
bill, old $d$ on ties. Retain the complete incumbent on ties.
Both satisfy $|E|\le A^-\le(3/2)M^\theta<M$, as $(2/\sqrt3)^5>3/2$.
For the new $d$, $z=2^{d-\xi p}$ is within factors
$1/\sqrt2,\sqrt2$ of $\sqrt{(b+1)/b}$. Convex endpoints bound
$bz+(b+1)/z$ by $(3/\sqrt2)\sqrt{b(b+1)}\le9b/4$ at $b\ge8$.
Put $C_0=33/8$, $C_1=65/16$. For a head leaving $yM$ bits
with $0\le y<1$, $((b+y)^\theta-y^\theta)\ge(b+1)^\theta-1$.
Let $H=(3/\sqrt2)\sqrt{b(b+1)}$. For $b=8,\ldots,14$ use
$s=(569,618,667,715,761,807,853)$ in order. Direct integer
powers give $s^{24}<100^{24}(b+1)^{19}$, and $3^{12}>2^{19}$.
Compare squares to get $H<C_0(s/100-1)$, and also the
$C_1$ inequality for $b\le13$. For $b=15$, $16^\theta=9$
and $H<8C_0$. Summing the resulting differences of successive
remaining lengths bounds the plain bill by $C_0 n^\theta+256+2\ell$.
Layout and charges follow the canonical partition.

## Punctured dual codes

Repeat final canonical for $9\le h\le\min(b,p)$. Enumerate rank-five
restrictions of four-bit affine functions to $h$ points, and
rank-four punctures of the 15 distinct nonzero simplex columns.
For each rank choose least $L$, lexicographic ties. At $h=15$
also try rank six on columns
$4,12,15,16,22,32,33,40,41,42,43,50,51,52,53$.
Let $D$ be the dual code,
$C=D^\perp$, $c=h-r$.
Pad the canonical $C$ basis to each plain canonical dimension
$d\ge c$. Extend the fixed lows by proof.md conditional means. With
\[
 L=\sum_{u\in C}2^{h-\operatorname{wt}(u)},\qquad
 A^-=\lfloor(2^{d-c}L-2^h)(3/2)^{p-h}\rfloor ,
\]
require $A^-<M$.
Full rank visits at least $2^r$ slots per block. Use direct
$h+1$-bit labels and $b$-bit ranks. Send labels, charging
$bA^-+(b+(h+1)/2^r)K$ for probes and replies.
Start with the parent row, even if plain. Try new rows in
increasing $(d,h,r)$ order and replace only for lower bills.
Same recovery and root masks.
Select by $(W,S_1)$, prior on ties. Here $\rho$ sums $M$ on
canonical heads and $(h+1)M/2^h$ on ranked heads, so $\rho\le n/8$.

Indeed $L/(2^c(3/2)^h)=\kappa=\sum_{w\in D}3^{-\operatorname{wt}(w)}$:
expand each factor $2^{1-u_j}=(3/2)(1+(-1)^{u_j}/3)$
and average over $C$.

For large arrays eventually $B_0\ge2^{15}$. A lookup
on the $W$-bit setup word packs $bB_0$ rank bits and
$(h+1)B_0/2^h$ label bits in two output fields of total width
$\le W$. Build it by local scans on all $2^W$ patterns, treating
invalid residues as zero. Write both streams in order at
$O(\ell)$ per transfer. Setup adds
$O(\ell M/B_0)$ plus subleading lookup generation as before.
Use direct work on small arrays or bounded $p$. Bounded fields keep server/client work $O(n^\theta\ell)$.

At $p\ge50$, $b=h\in\{14,15\}$ bound by the available rank-five row.
Its balanced rounding is least $d$ with
$2b\kappa 4^d3^p\ge (b+(b+1)/32)4^p$.
For $3^b\kappa=4868992,14480128$, the ratio
$(b+(b+1)/32)/(b\kappa)$ lies in $[1,(b+1)/b]$, so this is
one of the two adjacent tried dimensions.
Here $d\ge\lfloor p/5\rfloor$ since $3^5<2^8$. Moreover
$A^-/M\le(3/2)\kappa(\sqrt3/2)^p<1$. The endpoint
bound becomes $H'=(3/\sqrt2)\sqrt{b\kappa(b+(b+1)/32)}$.
Squaring gives $H'<C_1(853/100-1)$ for $b=14$
and $H'<8C_1$ for $b=15$. Hence the $C_1$ differences
apply through all heads with $p\ge50$. The residual $l<2^{53}$
has plain bill at most $C_0l^\theta+256$ before the shared
upload. As $(C_0-C_1)l^\theta<2^{39}$, the joint bound is
also $C_1n^\theta+2^{39}+256+2\ell$.

## Half-width partition

Also try this complete final alternative. While $l\ge5\cdot2^{50}$,
take largest $M=2^p$ with $5M\le l$, $b=\lfloor l/M\rfloor$,
$s=\lfloor2(l/M-b)\rfloor$. Try widths $(p,b)$, then
$(p-1,2b+s)$ only if $b\le7$. For digit width $v\ge8$ try
plain, then above rank-four/five punctures in $(h,r)$ order
with $h-r\le10$. For $v=5,6,7$ use $h=v$ and dual columns
$(1,1,2,2,3),(1,1,2,2,3,3),(1,2,3,4,5,6,7)$ respectively,
of ranks $2,2,3$ and $3^h\kappa=264,756,2376$.
Try $d=d_0,d_0+1$ per row, $d_0=\lfloor\xi p\rfloor$.
All powers and comparisons are exact rational/integer.

For a trial at $(q,v)$ put $A=v\kappa$, $B=v+(h+1)/2^r$,
or $(A,B)=(v,v+1)$ if plain. Set $t=4^{d_0}3^p/4^p$,
$u=t4^{d-d_0}(4/3)^{p-q}$. Define
$F(x)=\lfloor10000x^{42/53}\rfloor/10000$ by integer powers.
Take $y=(s+1)/2$ at $q=p$, else $y=1$, and
$D=F(v+y)-1$ if $y=1$, else $F(v+y)-F(y)-1/10000$.
Use the first trial with $(Au+B)^2\le ((47/12)D)^2u$.
Existence is a finite check: for each $b=5,\ldots,9$ and
$s=0,1$ loop $j=1024,\ldots,4095$ and verify some trial
passes at both $t=j/4096,(j+1)/4096$. Use both catalogs above;
the tested endpoint polynomial is convex in $t$.

Here $d\ge10$ and $q\ge49$; $A^-/2^q\le\kappa\sqrt u(\sqrt3/2)^q<1$. Apply the same
packed setup, masks, tagged fields and correction as above.
Each head's extra right bits are at most $v2^q/8$.
On residual $l<2^{53}$ use the plain canonical partition.
Exact comparisons add $\operatorname{poly}(\ell)$ work;
$d=\xi q+O(1)$ gives the same charged bounds. Keep incumbent on ties in the complete comparison.

Because $3^{53}>2^{84}$, $D$ is a lower bound on the power
drop in units of $2^{q\theta}$ by concavity. Thus the head
bill is at most $47/12$ times this drop. Telescope and use
$(33/8-47/12)l^\theta<2^{41}$ for the residue, giving
$W\le(47/12)n^\theta+2^{41}+256+2\ell$.

At $n=5\cdot2^p$ with $9/10<t<19/20$, infinitely often,
the first rank-two row passes and charges $(5\kappa t+13/2)K+o(K)$.
The parent's width-ten row at $p-1$ uses $d_0$ and charges
at least $((20/3)t+11/2)K+o(K)$, by the four punctures at
$h=9,10$ and checking both endpoints. The margin is at
least $K/9+o(K)$, even including the changed upload.
Earlier whole layouts lose eventually as in proof.md.

## Canonical ranked replies

After selecting with old bills, on every uncapped ranked row
replace each transmitted label by the count of selected ranks
at least that label. Send ranks in slot order, then counts in occupied-block order,
packed in radix $g+1$ in groups of up to 16, low first,
using $\operatorname{bitlen}((g+1)^m-1)$ bits for $m$ counts.
Each occupied block has the same $g=2^j\ge2^r$ slots.
Increment that many largest ranks, ties by slot, and restore order.
Thus label probes and states stay fixed. Count bits are at most
$(j+1)K/2^j\le(r+1)K/2^r$ and need no header.
The masks determine block counts; bounded groups and sorts
retain addressed work and all previous joint bounds.
At the width-five lengths above, the billed $C$ decreases by
at least $3K/4$ and $W$ by $2p$ eventually, since old $C=T+2p$.

## Two-head phase comparison

Try a further complete partition. While $l\ge5\cdot2^{65}$
set $p,b,d_0,t$ as in the half-width partition. With
$k=\lfloor64(l/2^p-b)\rfloor$, start the half-open
interval $[L,U)=[b+k/64,b+(k+1)/64)$.
A head at offset $j$ uses $q=p-j$, $v=\lfloor2^j L\rfloor$;
require $4\le v\le31$, $2^jU\le v+1$. Its consumed
length in units of $2^p$ is $v/2^j$.
Try a first $j=0,1,2$, alone or followed by a head at
$j'=j+1,\ldots,7$ after subtracting the first length
from both endpoints. In each head use the half-width
catalog of $(A,B)$ (now $h\le\min(v,15)$ with no
$h-r\le10$ restriction). At $v=4$ use $h=4,r=2$,
dual columns $(1,1,2,3)$ giving $3^4\kappa=96$.
Use offsets $e=-2,-1,0,1$ in $d=d_0+e$.

For a path consuming $f$ in units of $2^p$, let
$a=\sum A2^e(2/3)^j$, $c=\sum B2^{-e-j}$ over its heads.
Use $D=F(U)-F(U-f)-\mathbf1_{U>f}/100000$ where now
$F(x)=\lfloor100000x^{42/53}\rfloor/100000$.
$D$ lower bounds the power drop in units of $2^{p\theta}$;
indeed $0\le U-f\le1$ and the drop decreases in $l$.
Keep paths with $D>0$ and $(at+c)^2\le ((499/128)D)^2t$.
Select minimum $(at+c)/D$ with lexicographic path ties.
For each $b=5,\ldots,9$, $k=0,\ldots,63$, and phase
segment $[i/4096,(i+1)/4096]$ with $1024\le i<4096$,
enumerating these paths finds one passing both endpoints.
The quadratic is convex, so a path exists for every $t$.

Here $d\ge11$, $q\ge58$ and $d=\xi q+O(1)$.
All low dimensions fit, and $A^-<2^q$ since
$\kappa<3/2$, $2^{d-\xi q}<6$, and $9(\sqrt3/2)^q<1$.
The unchanged field bounds give $\rho\le n/8$.
Use the same packed setup, root masks, threshold counts
and decoding. Public planning per step is polynomial in
$\ell$ and the remainder shrinks by a constant factor.
On the residual $l<2^{68}$ use the plain partition.
Telescoping gives $W\le(499/128)n^\theta+2^{53}+256+2\ell$:
the residual difference is $(33/8-499/128)l^\theta<2^{53}$.
Retain the full previous result on a joint bill tie.

## Budget the two-head paths

At $n\ge2^{80}$ allow first offset $-1$ and rank-four simplex
at $h=v=8$ with minimum $3^8\kappa=7696$. Repeat with budgets
$m=13,14$ in that order. For 14 also try rank-three columns
$(1,1,2,3,4,5,6,7)$ at $h=v=8$, insert a $2$ after the first $2$ at 9.
These give $3^h\kappa=6912,20304$. Keep paths with $U-f\le1$
and $mR\le f$, $R$ summing extra state $J/2^p$ per head.
The same endpoint tests cover both menus and the same
objective applies. Residual $l<2^{68}$ adds at most $2^{65}$
extra bits, giving $S_1\le n+\lfloor n/m\rfloor+2^{65}$.

Minimize $W$ among this plan, raw-only and the incumbent
within that cap, prior on ties. Keep the old selector below
$2^{80}$. Since $7n^\theta/384>2^{53}$ above the gate, the
$499/128$ bound implies the older power bounds.

At $n=(33/4)2^p$ and $1/2<t<35/64$, endpoint enumeration
at $(b,k)=(8,16)$ shows the prior unrestricted two-head plan
starts at $(p,8)$ plain, and the 13-budget plan starts
at $(p+1,4)$. Compare each winning path with other first
rows by its affine price $(at+c)/D$ at both endpoints.
Earlier uncapped canonical choices also start plain width eight;
the prior growing palettes lose eventually. Thus before the
budget comparison the prior extra state is at least $2^p$.
Budget 13 then uses its path with extra at least $(5/8)2^p$;
budget 14 gives at most $(33/56)2^p+2^{65}$. Irrationality gives infinitely many strict gains.

## Wide ranked leads

Wide trials require $2^{p+3}<n\le2^{p+4}$. For $28\le p\le64$
use $d=7,8,9,10,11,12,13$ through 32,38,43,48,53,58,64.
Base64: little-endian, low-first $d$-bit columns.
```
28 FmxaIcrtNUi5ockq+T23KlDQjcAyAXvdDA==
29 CJO5rJ6SkaAfrXJUJP4T2DKSLByuO71/dQE=
30 H1q127fp9wlzS+OGDYJ2BTLGKEmGqovDWRQB
31 ryilXggsPEdIHvkuXQwrOc0p7Hfd4GpOYMOYAA==
32 eEe4ibHssHo+y7QCDSYhHrMc10TQD0T9VHhKlw==
33 DlVFnOxI1mtvV3UY/g8yL+4R1a/QGZq4ZoasCwqt8jQm
34 JeBAB6xQySN0r66aktR5LnZB8hh8BKO4M+WFIG0vFcgexw==
35 wmCWv/mbxP1tE5XQg9t3BS6h8kpqjQl2h1vdxRDKI4nGYb4=
36 TYbz+a9YExycpp6RMM8UWwYiUkMlLpPZkPIZ1fYhuB36cjR4
37 jZS32QOFuAIbJM5B7EeClbklKOch9N2bNE/zXR3gUzCLcOHLSg==
38 lFCGFjIKoe3yn2p6eKoGFUIePVod15G4SV51EfbHFJaa91ktP7Y=
39 btr39veUApNKuBCUS/yPIX3MhkBX9n5LiN7JwQCF8iaglC1M4YspGjCXfBQ=
42 aQgsbHSS2eMChmCek+4zbX8yoTpXJUtXytPAErH9xnuNOOzx+CqieOX1J8nwBlAC
46 jLxjPMvSQH3DCZdaS5cNXG5QNiozrPwPlZhkQWv5yfqUAH/I/RpGRNBtulP0moz8DdoCS5SDkWHZDQ==
```
Zero-based deletions from 42: 9,33 for 40; 16 for 41.
Append 19 or 21 for 43. From 46 delete 13,34 for 44; 34 for 45.
At 46 also try 34=760; extend it by 983,284 for 47,48 and truncate.
For 49,50 extend original 46 by 617,519,137,107. Add 1024
at set bits of hex cb2b2715ea6e, low-first; truncate.
Extend 50 by 1024,1809,1449,1271,386,1195.
At $p\ge54$ add 2048 at set bits of hex 4aa39765b0debc. Truncate.
For $53\le p\le56$ also try unrestricted conditional rank 12.
At $p\ge57$ use only unrestricted conditional rank $d$.
Inherit guards, census and tails. For $h,a$ take first $h+a$
columns in kernels of up to two independent functionals (four
at $p\ge39$) or spans of up to seven columns at $p\ge61$.
Per depth minimize (rank, first-$h$ rank, indices); append unused.
Inherit $J,P,D$, grouping; minimize complete $(W,S_1)$, prior first.
At $p=64$ also try conditional rank 14.
Its $A_{\rm cert}$ is $A$ minus a max spanning tree weight on
$v\ne0$ with edges $2^{p-|c(v)\vee c(w)|}$. Prim from 1, ordinal
ties, cost $2^{2d}\operatorname{poly}(\ell)$. Each offset in $k>0$
erasures loses at most $k-1$ induced edges.
For rank 14 at 64 also take the lexicographically first
eleven columns spanning rank at most seven from its primal
menu (skip if absent). Across all outside column indices
and nonzero vectors in this span, rank their replacements
by $(A,\text{index},\text{vector})$. Keep first 16.
Move each replacement immediately after the eleven, keeping
remaining order. For up to ten ascending sweeps after the
first twelve, replace each column by least ordinal minimizing
$A$ if strictly better, stopping on a sweep without changes.
Use the minimum $A$ over these trials, ties by their order.
Apply the same tree debit, with $h=12,a=0$ when $b\ge12$.
Column trials use proof.md Walsh scores; the scans and tree
fit the existing charged finite work. Retain prior choices.

### Height-twelve leads at widths 65--78

For $65\le p\le78$, $12\le b\le15$ in the wide range,
continue the winning rank-14 height-12 row at 64. Append
the least $A$-minimizing column, then ten strict sweeps
after its fixed rank-seven prefix. Lift the width-64
seed to rank 15 and its width-72 extension to rank 16.
Each lift sets the new bit zero in its first twelve.
For later columns choose the new bit minimizing incidence
weights on the top-bit-one vectors, initially one. Double
weights at zero evaluations, ties choose zero. Extend
each seed as above. Use rank 14 through 68, 15 through 73,
then 16.

Build the maximum spanning tree. For each cap $4,8,12$,
take edges in decreasing weight, then increasing unordered
endpoints. Merge if combined size fits. Debit within each
component its repeated volume minus exact union, by subset
intersections. Contract the components. For each remaining
tree edge debit the union of the three largest pair
intersections between endpoint components (all if fewer),
ties by vertex ordinals. Use inclusion-exclusion with
intersection volumes $2^{p-|\bigvee F|}$ for masks $F$.
At an offset in $k>0$ erasures, internal debit is $k$ minus
the number of occupied components. Bridge debit is at most
that number minus one since the contraction is a tree.
Charge $A$ minus the largest debit (including the plain tree),
enumerate actual erasures, and use
$h=12,a=0$ with inherited guards, bills and recovery.
Extra state $13\cdot2^{p-12}<n/37$.
Keep each prior choice. Fixed caps add
$O(2^d\operatorname{poly}(\ell))$ work after the tree.

## Mixed spectral regions and an affine reply

In a ranked head of width $q$, digit width $v$, height $h$
and dual rank $r$, compress only the first $s/16$ of its
frequencies, a union of $s$ banks indexed by the top four bits.
Keep canonical $v+1$-bit fields elsewhere. In the ranked prefix
store the ordinary $v$-bit ranks and $h+1$-bit block labels.
With $M=2^q$, the extra bits are $JM$,
$J=1-(s/16)(1-(h+1)/2^h)$. Keep the same deterministic code
and left reply. For full rank, let $L_y$ have rows $y\odot c(e_j)$.
Use the coset $L_y u=\zeta$ with fewest prefix frequencies,
least $\zeta$ on ties. Count intersections by elimination
on the four bank equations and sum over at most 16 banks.
Mean $(s/16)K$, $K=2^{q-d}$. Read and send each occupied label once with ranks.
Each occupied prefix block has at least $2^r$ selected fields.
Client regenerates positions, formats and $\zeta$ from $y$.
Use the Walsh weights $(-1)^{u\cdot i}$ on this coset. The sum divided by $K$
modulo $2^v+1$, is $\sum_w(-1)^{w\cdot\zeta}F(i+y\odot c(w))$
with XOR in indices. Subtract $w\ne0$ from the same raw offsets
using these signs. Deficient recovery unchanged; views use local mask and fixed state.

Use the punctured raw guard and bill, with leading coefficient $A=v\kappa$. The
spectral coefficient is $B=v+(h+1)/2^r$ for $s=16$; for
$0<s<16$ used below $(h+1)/2^r>1$, and
$B=v+1+(s/16)((h+1)/2^r-1)$.
Plain uses $(A,B,J)=(v,v+1,1)$.
Charge actual fields and root upload.

At $l\ge5\cdot2^{65}$ use the two-head phase variables with
128 bins instead of 64. Use one to three increasing offsets $j=-1,\ldots,7$. At residual lower endpoint $L'$,
try $v$ from $\max(4,\lfloor2^jL'\rfloor-2)$ through
$\min(31,\lfloor2^jL'\rfloor)$, only if
$\lfloor2^jL'\rfloor\le31$. Subtract $v/2^j$ from both endpoints.
Use $e=-2,-1,0,1$; keep $h-r\le11$.
Use the prior half-width dual catalog plus the budget-14
height-eight and -nine rows. Also at $2\le h\le\min(v,15)$
and $1\le r\le\min(3,h)$ enumerate multiplicities of nonzero
$r$-bit dual columns, sum $h$; require rank $r$, minimize
$3^h\kappa$, ties by multiplicity tuple. Take columns in order.
For each row under debit multiplier $m=14$, if admissible,
use plain when $m\le v$; for each ranked geometry use $s=16$
when $(h+1)/2^r\le1$, otherwise the least $s\in[1,16]$
with $mJ\le v$ (skip if none; when plain fits it suffices).
Also try the fully ranked $(j,v,h)=(-1,4,4)$ lead with
this catalog, with at least one tail and $f/14>5/8$.
For that trial $f$ is the total consumed normalized length;
use $m=\lceil(f-8)/(f/14-5/8)\rceil$ on each tail.
Thus $14\sum J2^{-j}\le f$ in both families.

Use $a,c$ as in the two-head phase test, $F(x)=\lfloor
10^6x^{527/665}\rfloor/10^6$ and $D=F(U)-F(U-f)-
10^{-6}\mathbf1_{U>f}$. Require $0\le U-f\le1,\ D>0$.
Take the first path in lexicographic parameter order satisfying
$(at+c)^2\le ((389/100)D)^2t$. For each $b=5,\ldots,9$,
128 bins and every phase interval $[i,i+1]/8192$,
$2048\le i<8192$, enumerating these paths gives one passing
both endpoints. Check by integer powers for $F$ and rational
squared endpoint tests; convexity fills each interval.
Since $3^{665}>2^{1054}$, $D$ is a lower power-drop bound.
Here $q\ge58,\ d\ge11,\ d=\xi q+O(1)$, so the dimension
and $A^-<M$ guards hold (the largest $2^{d-\xi q}<6$,
$\kappa\le32$). Use the plain canonical tail.
Thus $W\le(389/100)n^\theta+2^{53}+256+2\ell$,
including shorter inputs by the plain bound. The tail gives
$\rho\le\lfloor n/14\rfloor+2^{65}$ and $\rho\le n/8$.
Add all one-head paths consuming the entire input as complete
candidates as well. Compare complete $W$, prior first on ties.
Use the packed-transform setup: scan the two contiguous
regions, encoding each block by the same fixed-height lookup. Syndrome selection takes $2^d\operatorname{poly}(\ell)$
work per head, below the existing addressed work; the count,
reply and client recovery use the same field/address widths.

Strict gain occurs at $n=7\cdot2^p$, $13/25<t<27/50$,
for arbitrarily large $p$. Use $h=v=7,r=2,s=9,e=1$
with multiplicities $3,2,2$. The coefficients are
$3472/243,137/32$, and $J=121/256<7/14$.
All surviving prior canonical paths take a single row there.
For $j=0$ use old coefficients $A=616/81,B=8$;
for $j=1,2$ even relaxing to $A,B\ge v=7\cdot2^j$
gives higher affine price at both endpoints for each old $e$.
The subtracted raw mean terms are $O((3/2)^p)$, lower
order than $2^{p-d_0}$. Earlier families eventually lose
as proved above. Irrationality gives infinitely many such phases.

### Share the ranked-state debits

Keep the mixed plan. On each ordinary path allow local
$m=5,7,10,14,21,28,56$. For each head and $m$, let $J_{\max}$
be its largest offered $J$ (including eligible plain); omit empty
menus. Retain tuples with $14\sum J_{\max}2^{-j}\le f$.
Try their rows in lexicographic order at $777/200$.
The 128-bin exact 8192-phase endpoint tests cover every cell.

If the terminal remainder is $l<5\cdot2^{65}$, its excess
over the new constant is at most
$(33/8-777/200)l^\theta<2^{52}$, since $\theta<4/5$
and $(6/25)5^{4/5}<1$. The same argument covers all shorter
inputs using the inherited bound alone. Hence
$W\le(777/200)n^\theta+2^{52}+256+2\ell$.
The extra state of this branch is at most
$\lfloor n/14\rfloor+2^{64}$ by the same terminal remainder
bound, and at most $n/8$. Compare complete $W$ with all
earlier options, prior first. The formats, selection work
bounds and reconstruction of the preceding mixed proof apply.

### Large-input state budget 24

At $n\ge2^{80}$ use 24 globally and $m=5,7,10,14,21,28,33,40,56$,
same $777/200$ endpoint test, all cells. Tail surplus
$(1/8-1/24)5\cdot2^{65}<2^{64}$ yields cap $n+\lfloor n/24\rfloor+2^{64}$.
Compare complete $W$ with raw-only and prior incumbent if
its public certified state fits. Earlier comparisons use earlier caps.
Above this gate $2^{52}+256+2\ell<n^\theta/100$ and
$47/12-777/200>1/100$, so all older power envelopes hold.
Raw-only gives $W\le n$; $b_0,r_0\to\infty$ gives the eventual bounds.

### State budget 37

Repeat cap 24 at 37, $m=5,7,10,14,21,28,33,40,43,56,84,112$.
At $(5,60..63)$ also use $(j,v,e)=(0,5,1),(5,15,0)$.
Tail fully ranks at $h=15,r=5$. Lead has $h=5$, six constrained
columns of rank 3 (dual columns $2,3,4,5,6,7$).
Outside a prefix of $s$ of 128 top-seven-bit banks, pair adjacent
omission labels in radix 33, 11 bits. With at least 8 selected
fields per occupied 64-slot packet, base lead
$(A,B,J)=(5\cdot864/729,51/8,11/64)$.
Inside the prefix use 328 bits per 64-slot packet. Choose
the least of the 33 residues attaining minimum frequency. It occurs at most
once since $64<66$. Store a presence bit, its six-bit value,
six-bit position only when present, and five-bit ranks of
all remaining slots in order. Pad to 328. For a selected
position, return the omitted value at the marked slot, otherwise
read its rank, accounting for the skipped slot, and restore.
Charge at most 13 header probes plus five per selected slot.
Send header (zeros for absent position) and ranks read,
with the same upper charge. Relative to base, $B$ adds
$\gamma/4$ and $J$ saves $3\gamma/64$, $\gamma=s/128$.
Take the least feasible $s$ for $37\sum J2^{-j}\le f$.
Minimize visits to this prefix over affine syndromes by the
seven high equations; at most $\gamma K$.

At $(5,116..119)$ and $(5,122..127)$ also try
$(j,v,h,r,e)=(0,5,5,2,1),(4,B,B,5,0)$ with $B=14$ below
120, 15 otherwise. Third head $(8,w,w,4,-1)$ at 116..118 with $w=8,10,12$;
$(8,w,w,r,-1)$ at 122..124 with $(w,r)=(4,2),(6,2),(8,4)$;
otherwise $(7,w,w,r,-1)$, $w=k-112$ below 120, $k-120$
otherwise, $r=3$ for $w=7$ else 2. Use the same catalog.

On this lead, route slot zero from every 32-slot frequency
block into a separate pool, in block order. On its other 31
slots omit the least missing residue from $0..31$, guaranteed
to exist. Store its five-bit label and the 31 five-bit ranks.
Use groups of eleven in the first 121 of 128 top-seven-bit
banks, sevens in the other seven, widths 56 and 36 bits.
Both regions align. For eleven, use header prefixes
$0,10,110,111$ in read order. Zero stores 55 five-bit field
bits. Next cases have exactly one or two values 32:
store each position in four bits, then the ordinary fields
in order. Last case has at least three values 32: store
eleven flags and ordinary fields from the two ends of
remaining payload, middle in the first half. Maximum payload
40 fits. Probe header and indexes, or flag and earlier flags
from the selected end, then at most one five-bit field.
At most 16 probes. For seven, use $0,10,11$ for zero,
one, or at least two, three-bit position for one or seven
flags and the same two-ended payload for many. At most 11
probes. Return each selected
pool field in six bits. Charge repeated probes separately.

The base coefficient charge is $5+5/4$: the first five
columns have rank 3, so an occupied 32-slot block has at
least four selected coefficients using one five-bit label.
Charge pool excess over the five field bits by weights
11 inside prefix and 6 outside, zero off the pool.
Minimize weighted count via affine syndrome. Fix low five
bits to zero and the top seven per bank to count; all other
bits loose. Counts use only the mask, with the inherited
$O(2^d\operatorname{poly}(\ell))$ work. For $\gamma=121/128$, averaging bounds excess
$B$ by $(11\gamma+6(1-\gamma))/32$. The debit is
$J=5/32+(\gamma/11+(1-\gamma)/7)/32$.
Setup streams ranks, labels and pool separately. A carry
of at most ten values enters the packed lookup, $O(\ell)$
work per chunk. Aligned boundaries empty the carry.
The original signed correction and privacy apply.

At $(8,127)$ also try heads $(j,v,e)=(0,8,1),(3,7,0),
(5,3,0),(7,3,-1)$, lead fully ranked $h=8,r=3$, tails
plain. Here $f=1151/128,J=51/256$, window $[2048,4408]/8192$;
the ordinary path reaches the upper endpoint from $4388/8192$.
The supplemented endpoint tests close all other holes.
At $(9,127)$ halve the bin. Use $(j,v,e)=(0,9,1),(3,7,0),(6,7,-1),(8,v,-1)$,
$v=2,3$ by half, all tails plain. Up to $4295/8192$ use
$h=9,r=3$, first 229 of 256 top-eight-bit banks (eight equations);
above use lead $e=0,h=9,r=4$, fully ranked. Same dual catalog.
For $f=639/64+v/256$, state sums $17529/65536,42/256$ fit $f/37$.
The same tests pass in both halves. Extra head $q\ge57,d\ge12$
fits the raw and rank guards. Tail surplus
$(1/8-1/37)5\cdot2^{65}<2^{64}$. Use the cap-24 filter and comparison
with $n+\lfloor n/37\rfloor+2^{64}$ and the inherited envelopes.
