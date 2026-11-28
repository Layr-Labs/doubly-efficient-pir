# A finite coded option with literal raw state

At $\ell\ge17$, least $B\ge3$ with $4^B3^\ell\ge4^\ell$. Prefix $a=\min(n,\lceil 2n/2^B\rceil+2^{\lceil3\ell/4\rceil})$.
Zero stores input. Use proof.md protocol and partition; restrict low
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

Repeat searches in order. Count one at zero span; send counts to old
and joined spans even if equal. Drop full spans. Terminal sum $|E|$;
above $2^{3d}$ proper spans use $A_{\rm cert}=A$. Two trie stages,
padded $d^2$-bit row-slot keys, elimination, $p+1$-bit counts and
$O(\ell)$-bit pointers cost $2^{3d}\operatorname{poly}(\ell)$ per trial
($3\xi<\theta$). $V=bA_{\rm cert}+V_{\rm charge}$, $A<M$.
Deduplicate completed unions, charge traversal/sort by $A$.
Retain older trials, masks, decoders and floors.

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
All enumeration and addressing retain the fixed finite guards.

## Remove unreachable table keys

After choosing any table plan, for each table with $p-h\le18$
let $C(w)$ be the span of high columns at ones of block $w$.
Store only its keys $(z,w,j)$ with $j\in C(w)$, preserving
tuple order and all $e$-bit fields. For any query the high
syndrome at $w$ is a sum of a subset of these columns, hence
belongs to $C(w)$. Thus every queried table key survives.
Generate $C(w)$ and the filtered ordinals publicly by finite
enumeration. Charge the fixed-width fields actually retained,
summing across heads to obtain $\rho$. Both bills, routing
and other state fields are carried over. The existing caps
preserve the charged work bounds.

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
$n+\tau+\rho$. Inherit the ordinary Walsh recovery and address
work, with fixed finite caps for all new tests.

## Canonical partition at every length

After the other choices, also try this layout with no length cap.
On a remaining length $l\ge256$ take the largest $M=2^p$
with $8M\le l$. Consume $bM$ bits, $b=\lfloor l/M\rfloor$,
$8\le b\le15$. Remainder $<M$; finish with $s<256$ literal
bits on zero. Use the original dimension rule of proof.md and
unrestricted conditional-mean generator, without finite repairs.
Write $A^-=\lfloor(2^d-1)(3/2)^p\rfloor$; $|E|\le A^-\le
\sqrt2 M^\theta<M$ since $p\ge5$. Charge $bA^-+(b+1)2^{p-d}$
per component, storing raw digits on zero and full residues on one.
Use the canonical query and Walsh recovery of proof.md, sorted
distinct $E$, largest-width root masks, and identity for literals.
Charge $s$ probes and reply bits for the suffix, plus the two root mask words to communication.
Choose if joint $W$ strictly falls. States $n,n-s+\rho$ with
$\rho=\sum M\le\lfloor n/8\rfloor$. No other extra fields.

For $z=2^{d-\xi p}\in[1/\sqrt2,\sqrt2]$, convex endpoints
bound $bz+(b+1)/z$ by $(3b+2)/\sqrt2$. Each component
cost is at most $(3/\sqrt2+\sqrt2/8)15^\xi l^\theta$.
The remaining lengths shrink by at least a factor nine.
Summing uses $3/\sqrt2+\sqrt2/8<23/10$, $15^\xi<2$,
$9^{-\theta}<1/5$, so $W<(23/4)n^\theta+256+2\ell$.

Setup uses transform.md with bounded $b$, and public code
generation $O(2^d\operatorname{poly}(\ell))$ per component.
The server builds the distinct raw list by Gray witness enumeration
and fixed-pass radix sorting as in proof.md; enumerate the canonical
annihilator by elimination and Gray order. Charge full addresses
and copies at $O(\ell)$ per term, including fixups and literal reads.
Client regenerates that ordered raw list, materializes the received
fields with full address costs, and uses binary searches for
the $2^d-1$ correction offsets. This adds $O(2^d\ell^2)$ per target
component. The spectral signs and arithmetic use $O(\ell)$ per
term for bounded-width residues. Since $2^d=O(M^\xi)$,
$b=O(1)$ and $p$ decreases, server and client work are
$O(n^\theta\ell)$ including public choice work. Setup is
$O(n\ell/\log_2\ell)$.

## Finite rank labels without a literal prefix

At $n\le2^{29}$ use the finite canonical lead trial with
$M\le\lfloor n/2\rfloor$, trying widths down to two. Per
admissible repaired code ($d\le6$), try $1\le h\le\min(p,b,14)$.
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
Use the same tail tests and root lift as finite canonical lead,
passing $J$ as $\rho$ in its state charge. Same joint $W$
comparison and finite work caps.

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
