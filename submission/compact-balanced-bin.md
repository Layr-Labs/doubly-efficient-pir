# Raw balanced bin marker

B=2^b,h=b+t,N=2^h,b,t>=2. If no label qualifies at
cap 2^t-1, each count is 2^t. Store raw bN. The unused prefix
11 in label0/count3 fits as 2^(3h-3)<binom(N,3)<3*2^(3h-4).
Marker reads h+2 bits; count-one reserve bN+b+2t fits.
Keep public starts. At q31..35,b15/16/18/20,0<=q-b-11<=9,
try max(2,q-b-9)<=t<=11 with the same transform/masks.
Deduct stripe b*2^(q-b-t) from T,C. Bill actual bins/raw.

## Canonical prefix bins

Set m=[L=2^(b+t)],cmax=floor(L/B)-m. Use short code at L<B,
marker if no label qualifies. Let A_0=m and
A_(c+1)=B(A_c+B binom(L,c)). At count c use consecutive
label-major colex ranks from A_c at width d+bc, where
d=ceil(log2(A_cmax+B binom(L,cmax)))-b cmax.
Marker is zero at width d. Earlier descendants fill the first A_c
slots. The recurrence and final ceiling ensure prefix-freeness.
Read d bits and then b bits per step until the marker or count
interval matches. Split the offset into label and rank.

Debit <=d+b cmax, reserve bL+d (zero if empty).
Omit label payload and keep starts. Require one strict reserve/debit
improvement, with neither increasing. Bill reached headers, raw,
spectral, frames, uploads and tails. Added sizes are bounded.

### Heads and suffixes through q43

q31..35 keep chart, masks and tail, try t12..15,h<=q.
Bill the largest 2^(q-d-h+r) headers at low rank r, stripe-free.
Require strict T, equal C,R<=n. Also b11..14/17/19..24 with
q-b<=20,t=min(11,q-b), shift0 and literals<=2^18.

q36..39 use b16..24,d<=8 and the same gates. Count subset spans
or dual-subcube inclusion-exclusion at deficit<=3. For long tails
try five coded widths through q20/raw. For b17/19/21/23 try 2..7
dyadic cubes, two q>=21, largest q-b<=20. Also pair that cube
with largest distinct remaining cube of b15..24,q1 in 25..q0,
qj-bj<=20. Short tails may try t12..min(15,q-b).

q40..43 try b20..27,q-b<=20,d<=9,z!=0, stripe-free,
t=min(11,q-b), same tails. At b21/23/25/27 try 2..7 pieces,
two q>=21 and largest q40..43. Bill offsets/masks, maximum
uploads once, fields, state, headers, stripes, frames, literals.

### Ranks ten and eleven

At q44..49 use b=q-18,d10,z511,t11,literal<=2^18.
Count high spans and odd-on-z zero subcubes. For deficit three
use four singles minus six pairs plus three common. Use direct
one/two-selector counts or span recursion. At q44/45,b26/27 try
five coded tail widths through q20/raw or 2..7 same-width dyadic
pieces, two q>=21. Use rank10 for largest, raw/compact for rest.
Bill projected max uploads, fields, state, headers, stripes,
frames and tail. Require strict T under C,R in the same rings
and mask views.

At q49..54,b=q-18,d11,z1023,t11,literal<=2^18:
recurse on use/skip, intersect odd-on-z labels with selected
annihilators. Empty gives zero, surviving terminal gives one.
For sizes1,2,4 use low-slab zero-subcube unions. Permute only
to count. Charge actual resources.

### Ranks and heights

Try (q,d,z,h)=(53,11,779,b+13), then rank12 z2047 h=b+11
after tall q53 or fixed q54, then q54 z3080 h=b+13.
At q55,b37,d12,z2047 use h48, then 50,52 and full q in
sequence. Try z596 at h50. At q56,b38,d12,z2268 try h49
then full q. For (q,b,z)=(57,39,3098),(58,40,79) offer
full rank12 bins. Literal tails <=2^18. Bill real unions,
touched headers, fields, frames, uploads, strict T under C,R.

For prefix pricing set U_j=B^(k-j+1)binom(L,j).
Sum from U_k and marker mB^k. Recur exactly via
U_(j-1)=U_j Bj/(L-j+1). If Bj<=L-j+1, omit the
remaining j terms only when the ceiling log is unchanged
after adding jU_j. For q58,k>0 set V=B binom(L,k) and
let S,W be old Kraft sum and width. Choose largest s<=b
with S+(2^s-1)V<=2^W. Advance last payload by s bits,
leaving s unread zeros. Keep earlier fields, framing,
reservation and tails. Also use for rank13 full bins
(b,q,z)=(39,58,6351),(41,59,3649).

At q34..59,d9..13 use skip/take spans, dual subspace
inclusion-exclusion and low slabs. In q56..58 interval
counts, for each weight w sum M1=m, M2=binom(m,2),
M3=#dual 3-spaces, where m=2^k-1 nonzero survivors.
Each common-zero set of length l contributes binom(l,w).
Lower is M1-2M2/3; upper is M1+(168M3-(2a+2b-6)M2)/(ab)
for consecutive positive counts a,b, or equality. These
derive from 1-(m-1)(m-3)/3 and 1+(m-1)(m-a)(m-b)/(ab).
Rank14 uses singleton upper; q57 rank13 lower uses
1-(m-a)(m-b)/(ab). Clip and round out per w. Keep only
integer choices valid throughout the price box.

## Certified dimension 60

At b42,q60,d13,z1419 and tail<=2^18 add one full bin.
For w<d raw is certain. Else count single and unordered
pair zero-set containments at each weight. A surviving
rank r has total selector weights <=(q-w)2^(r-1); bound
below by the 2^r-1 smallest weights. Cap m by the
largest compatible M=2^r-1. For M>0 use
[m>0]<=m-2 binom(m,2)/M from (m-1)(1-m/M)>=0.
Sum, floor and clip per w; zero at M=0. For the pair
histogram count i<j<i+j triples once, with mass three
on their common zero set.

Use the largest odd-on-z zero subcube for an upper retained
length L. Store the actual retained fields in a partial bin.
The monotone count and rank bounds at L bound reserve and
debit. Short bins add <=b. Bill all state, fields, header,
frames, masks and tail. For q60, earlier finite windows end below n. Other heads
at p54..58 have width >=42*2^(60-p)-5 and rank
d0-1..d0+3. Removing n's endpoint costs one width,
variable cuts at most four, exact-volume divisors at
most two from the remainder below 2^55.
For m=2^r-1 use [m>0]>=m-2binom(m,2)/3, floor and
clip per weight. Both T,C pay raw floor and 2^(p-d)
fields times width. Compare to the least such floor;
require strict T, weak C and R<=n, else use fallback.

### Sized omissions at dimensions 60 and 61

For width42 q60 keep z1419, and add width43 q61 with
z7252. Use d13 and tail<=2^18. Among odd-on-z selectors
surviving w forced zeros the count m is zero or a
power of two >=2^max(0,d-w-1) when positive. For equal
or consecutive allowed powers a,c, 1-(m-a)(m-c)/(ac)
lower bounds [m>0]. Count singles and unordered pairs
by zero-set intersection. Ceil and maximize these
lower bounds per w, then sum to F. Price L=2^q-F by
the same monotone full-bin caps.

At q60 compare to the actual previous head. For q61..76,
earlier finite windows end below n. The baseline remainder
is below 2^(q-4), also after q71 increases height. Default,
doubled, variable and exact-volume cuts have widths in
[2ell,44ell], giving q-6<=p<=q-2. Widths are at least
b*2^(q-p)-5, allowing four bits for remainders and cuts.
Apply five-rank floors and spectral debit. For q76 use
b58,d16,z19122, floor148146267773097337226.
Strict T, weak C, R<=n or keep parent (STRUCTURAL_HEADS).

Medium Q62_LOW..Q93_LOW: zero skips. Disjoint from sized.
Split p=q-6 or q-7, tail 2^p-1. Cuts q-7..q-4,
also q-8 at (73,13) or q>=88. Width >=b*2^(q-p)-5.
Five-rank T,C floors; R<=n.

### Aggregate crops q128,129

q128: b110,d26,z50516991, tail<=2^18, ell135, baseline cut 2^124.
Width floor 110*2^(128-p)-5, p122..126. Project r to min(r,k):
k25 except k26 at (123,27),(124,27/28),(125,27/28) and p126;
k27 at (126,27). Projected deficiency implies true deficiency.
Zero-set moments A,B give raw floor A-ceil(2B/3); add 2^(p-r)
fields and multiply by width. For new raw use A. Odd moments J,K
omit >=max(0,J-K). Monotone bin caps price retained length.
Strict T under C floor and R<=n. Regenerate counts.

q129: b111,d26,z39316754,ell136,cut 2^125. Width floor
111*2^(129-p)-5,p123..127. At p127 use full ranks25/26;
project 27..29 to 27. Reuse shorter projections and incidence
bounds. On a selected q129 crop try d27,z103202069 with same
moments, tails and strict T under C,R.


## Isolated grouped cubes

For n=b 2^q, use isolated_offer's lifted chart and masks.
Syndrome 479104682 except q150/158 use 479103907 and q172
uses 22500952066. Rank-d lift XORs pivot plus bit d at
LIFTq_ROW coordinates. That mask is zero below d and one at d,
preserving the first d+1 units. Stripe-free bills K=2^(q-d)
fields, K/2^(h-A) labels at low rank A, raw, masks and frames.
Use absent label at h=b, else prefix code and full escape.

Put A=sum_{a!=0}2^(p-w(a)), U=sum_{a!=0}u^w(a), u=623488/2^20,
8u^4>=1. Common-zero volume for a,b is
2^(p-(w(a)+w(b)+w(a+b))/2). Holder on (a,b),(a,a+b),(b,a+b)
bounds the pair sum by 2^(p-1)U^2. On odd-on-z pairs it gives
2^(p-1)U_o^(4/3)U_e^(2/3)<=2^(p-1)U_o(U_o+2U_e)/3.
Odd single minus rounded-up pair mass bounds F. For the head M,
sum all per-layer single containments clipped by layer size.

Initial block has 2^(q-6) records, suffix 2^(q-6)-1 bits.
Exact-divisor cuts preserve its volume. Variable cuts use
floor((n-1)/2^p) and four smaller widths passing the width menu
and suffix record-count test. Then p=q-7..q-4, width>=b*2^(q-p)-5,
rank=floor((1-theta)p)-1..floor((1-theta)p)+3. Include all fields.
Raw floor zero below ranks 31/32/33/35/37/38/39 respectively at
q150/158/162/172/180/186/190..204. Use strict T, weak C and R<=n
against the certified floor. q198..204 use _WIDE198_ORDER. q204,b39 uses h50. Else inherit.

## Uniform raw floor certificates

If |E|<=m, each nonzero word has 2^(p-w)<=m.
The t-neighborhood of {deficit>t} lies in E. [Harper](https://doi.org/10.1016/S0021-9800(66)80059-5)
bounds that set by v_t, the largest simplicial segment with at most m
points within distance t. Bisect its last-layer lex prefix above complete
lower layers. Its first lex subset determines the top shadow.
Expand 2^deficit-1 to get A<=m+sum_(t=1..d-1)2^t v_t.

K_j(w)=[X^j](1-X)^w(1+X)^(p-w) has nonnegative linear-code
average by character orthogonality. Check P(w)2^w<=2^s for w>0
to get A>=2^(p-s)(2^d c0-P(0)). Check
2^t u^w<=k+beta*2^(58-w)-sum h_j K_j(w) for admissible w.
Then U<=g(A)=(k(2^d-1)+beta*2^(58-p)A+sum h_j binom(p,j))/2^t.
For multiplicity m'=2^r-1 use [m'>0]>=m'-2binom(m',2)/3.
Positive g and concavity give floor(A-2^p g(A)^2/3) at
the weaker interval endpoint. Both endpoints exceed m.
p188/r42 omits t,U because its lower A exceeds the Harper cap.
For p144 puncture keeping rank to p143 and extend masks by zero.
By subcodes inherit p145/146 r33 from r32, p151/152 r34 from r33,
p155..157 r35 from r34, p165/166 r37 from r36, p174..176 r39 from r38, p179 r40 from r39 and p183 r41 from r40.
For p188..200 r39 puncture to p187 retaining rank. For p190/r41,42
and p191/r42 add the previous p floors at ranks d,d-1. Split
on a column: exclusion keeps rank d or all subsets fail; inclusion
uses the rank-(d-1) quotient for a nonzero column. A zero column
gives two rank-d copies, one bounded also by quotient to d-1.
Split p192/193 above r39 except direct p192/r40.
At p192 quotient r43 to r42 for p193.
Split p194..200; max with direct p194..196 r41 and p198..200 r42.

Rows give p,d,m/10^32,s,t, then c_1,... and beta,h_1,... .
Pad missing tails with zeros. Recover c0 as min_{w>0}
[floor(2^(s-w))-sum c_j K_j(w)]. For admissible w take
k=ceil(max_w[2^t u^w-beta*2^(58-w)+sum h_j K_j(w)]).
Decode joined fence lines s by lzma.decompress(base64.b85decode(s),
format=lzma.FORMAT_RAW,filters=[dict(id=lzma.FILTER_LZMA2,
dict_size=65536,lc=4,pb=0)]).decode().

```text
;6-K;X#fB?45C%vo~0<TG_`Y8y=v5Luur$*lMLwDKYBt{rq141&1K`5h+09-9lSG>EOStvn*K)-bLD<r=n>AkWN<l&17
9u|`Kb)G_ui$AvL{RMf~pAZwY~B(F2+eOp$56$uZoeV3N!;IVeC_7;J~9gBbKj*#s*-An(${#=9e7bRB$WxEQYy6JQ3F
Z8m>&&A<y~1rDA94?d=^xgl5g2Ep<ys$SyN#&^;}c=|N1R{>=H%zQ3-PWV1^8#?}qZuA74~<4*2mR^0`kHu;W(nz@HtE
AXNXAosgR<H95b5wyp$Ew)``S`*}LzrY>I67-3VPlt8<#P+)Mi}hhyMk1No=2K3uUA3ZreKAh)R}sQlp}UL}q{EBbkD)
2$Zl^-<0ac5VEM~`;+(O^QY?~h!E$5Xl7iDZ-;1J}9%>@)S2e|d(f|P>iAK0DNQ%zPos)|PAm~`f#Taa!MDT`Q_$+UC@
C?@aNtS2y_l}G}^M*YCaZT&mo(1}1#jPDaW@nfsd?(c)l>mM-0urbbDAy;|LEKQ^w-}}3LIYML5`>cn6u@7Z5CnbRrGp
q4@Vr~yL92F=s7Kv(hHu=BEj>LqUTmt8^XCyYy;ypFt3Dc!SdddOyq7l4CsoE@)DdxY|h?xZU8_jbDv#Z))T;w1=s|SL
_Gp^y%M^)CJzzm{JNeUAdfxznkfdJG48b6!$I4BIYC+QbK$*}MstMZn*{-Fb+X6}modV{||Vfk!c{)5vv6V-cP1WfNF>
mE4hG;>^46Yb*5Iu@BR<3wC4xEsl|qY4bli8VX=jl#1`R!d=#r^+5COgcrs&ZazUe)s}g%kCNLiPC&_xc;gLKJFC{*ZB
<^%C&jt?Mftt_CJO=h=qvoo*qtbX7~akq_AN}!dZ|*qwJcQ5tKKq(_(k>v}BH=VnH+(ITnum4fq&3d<?ohGlYi{@4iz+
8K=7Jr0`|jK6om2BdB48fVc3N7vPg7uw}Yln7Umjr1tg|BIGAOY#|>~yx0@6Uy%L!iW!#(-WCWDOclVxVwhP$;H&oC4u
Cy)fFO3Gq(ATglICMm!gcHTVe$=iR({hvf381j^<8tTn6584!gGzMjD%)JO@oD8Ha*eA1Z<{oX((-g+>q<35x2s4fqtg
Uu@I1DF2z@GxkzJ3#zk04snFN;<}NM}^cnw(zZz?9m&<x}*2Z9073?aT%vv#vy+BFGgJXe31GG3Ae-i2v0am~2e0%{W$
yyAeeI1Az&q#Y2zWH_9m~Nan$6R(NHeYRGcGr0x-<VhWF`h|IDPOr$h*RvK>N72($%tYt_`?5~eC+tPglZ4PMn`+A)Qw
_UB-aUDh$|&}d)Kb$i&87^`@N;M$jEX?%B4D07QJ3HLQV?jaCuSg(Z<jYj4eFE{+W6%G?pvx*5#M@a#T2ECJuNNU1GrI
E2*VWFG4gQ<_0LUq|6`70zbMgiOepJ(r+-^Val@I=ML|ZFR_CxR}(OqQdGKR0@QBk4J4iTNciHbQ3cxJ9ZJ(10(&;3eA
$0I0miIG`fdd$GQaoNp+i&jIUeqzszo<Vg8MAc5ytmop+<S3uN1>i{+wL>qH#IM%Q<=sjiFn9xDI4Qkdsm9k_>SM*naz
-oE8jwfL?0@_Jy<wYX!&ZoMxvxZM`;1{SJZ$lD}5IKZ^CZ#d8!VaxHpP4}7RV|BVMeNCt}3sly}CKS6prV5U`KDSg_Xd
M$!vf(ao264;~JBW$<fhXyRl2%on$Jn5&!#`*Bi_6vxXZ+Xz0Xt5}kWAhVE(*Ee}9?{sp=5324CYBiN$kNmAKJhEDxrw
_vJ81bG)bBOMQ=lZ}E^l`;{d*X%%~or#8+~)29yjkoSGV|9n<BGs|8hz2%6tnr2j02zw2&ZxqUi!cIn2%yV@d>p$i>3a
mPN(nv;2AcjbC3r&Nk40zW1-chB^2TlCu49XI#gD>dHr?D9(bP+wsKRt4Ef&2~vnD<5Pgf<O`Lqv*|;=*gzCUbhOagGC
F2pC~ZxRViG~jzIv7xDP5k(CZOlgVOL4!+Ss39%?oiP)N?p3CZO6}&A0(fO^o{wsrFK9RbKYrlJYyG2}Y-y^xG$ezQo>
*uf%6q^YcAq$w$A*xFyurb#Vwh>lSqXp4|SD3SdZLncZSEVjENA`k%BfvV(&V`j02F%nes)K}-x>hR1wHn19i2O9MNUx
X_KAl`GAwF;c^#`<@BoCp?2+dE;wOe+r-r)$|2HauzDSrA^0xv-Ul5_dS>PJ5|MOabnSUegdiL1;jr2(Io!pZwWNu8)d
ExkXGO`B?O49N{6d`j}Iw2fIgZcnT8hL&2<E&^kJ)%Y5CVmJB9JWWL*2{2$1jV6p2GM9+i1^MEjO&M`yo58=n8*lXOG0
Won(PaW}86X>ivz225{%XY8qn_2Wo%=1%3$#_!?Q%x8XQR@L{bL@DOl5@Y=LIbdW8iXoNK#o{WD#kh1WiFH|*9F&V>iV
pE-wTAM`rpYghiI#$K-evD5d>{~N$83$(ZqoI|=qit<M59laG-%LDd|Od-6|=j5bMY>E4j%>k`(DnDILKo7v_Z$dEE~V
?YN1tdy$0jNRL3G`0_8u4fwAk>HaL^tAi5cCDkqhDvu0urnhl;lYR=f^SZR7^<MDx}B(ZhM9Emz(8S(q=Rl_OIuT891_
5cS7wmF$=Lr&HX*XtFhZN{)%*ITCA(?7ITHbn%o9%AeseluY(51V&M(XES*6s&J_93JRQvbo;A--nvB%)6t^1#w0R{T_
dfp?2LrIDo8JeyN^I-@~{9OOiiQe1-CZ#_K+_txohc99NZMSchnz)bDhFaUtG^t(GPIQ6n9Pz=dQY`Jw7&<8FLT=^2*$
CAaOtZ0Q$TBuxh<p73Dq7!LH@EDNY|)3OjqK;0p<=7D5VVK$>Lun>h(oZftH@zD7adcx}-73yQwNh{mgV<U9X$Z5%M{&
?Rp=n-R2sM&xH>|Lz>_^wpABxScgBc9UjjbAo8ccvGVu+LEqI3<8IuFy`x1x52V;o!^&5aJ6B+^Wsw>|T>3(E}sWn6qv
W_ay#KNwDzb1#s`~9oO97Q&VzM=Wi5a5X^!wc8y#8wK&W4Qp>nT+=ws|7JSyAW&R6UL>Q+<R&Ao?Q#$W;9#}A3p_mXSa
M={i6OiMAMu6)-GxhM*TN}2fN&&uX*>@rs=Q#K^WC^}O2luCdd4E=RMribfmx41kQ#H?BZnC#vAzcgOA7WX2Z*6<e2oI
%o_3@t@s01Exx*qzWz_5~x0CHjRkD@J;42!z8QP|mY%eev`uM7{R6;2)pazv$>w~Re`@^4s~X&NAoqJfi23^f1D<G%Y1
_c$1Ub*cX1j4I2M`L&RsWz<EAODo-f{G4<EdnrL9g~qLQ`^MB6K*S^TrE~Z6rUG9@3Mf>ZuR<4o-JO64+!>H2WkA;?GX
EH49GlF9FEy;3KX-ar2@=mUC3$;{7f$=5!eozFY4>{Gy8O=UEiHtmz_2&VE7G|#<4W443qrF}poCCR<H(n%L%OrKm#8K
c{t)(p5}`}}QJE>mp^oIMp>!6pykPvkwyuT;Q$;-juXSVI64RHo>K7g@QIHV0iucYL016V_(wmA}XH1ss4M`HdDTh>%g
ensP{~Y|k$WEUgeo<xQS)X&f^mE;>kfohf0Cb4i7g+VJ%!!q^9Pj)&wt0&yU59JQtM_-irGrru=MuUAvUf<BY8pSyFJ3
^hb`o^FCyM1k)&^ylLNS&o6%3!!giN5)gV8M>01SCP!U9W{K})YHW}dbiO#Kwgtxtl+|F)kENX`q=i6rLOhHr{`y`s28
r4EVt<6xQ8Rh26Cur+ya)Pp*un80$VOSFAZ_={y1I)>X9YqZ#T&O>sy2I&ACm_EqS_F}cg-=6z(vibXn@w@E0yupE}#H
hUH>mo%dYek656lOYWRV{0+hX^-s#W4t7c2w>-4F5bZ8C=U0N%h$v^eJ`z7bs!NZm=XNmt)v5E0j~S2u9<0GfL^bfAIs
et|8VHaUq<S)qRS)WFxUDPO^bfzjgGmCCVwR<lXH(yXF|C=QCuZOTZAwYUYZyo6^*z)?l9OQ5%|wDCN<XaF247`P2#V+
0;1^d=bUwpVbWRx`hH&uR4nvWjZsnmx%<6+MMM5S?9Tb!z}X@?=$JTT-S{vB%?4nbD<MMDUX!UluXw%??XDbu?F1@2HX
Kq;<L(l`~w@CkIg(f3WzTVLa>j!svau2#BEmOi&>s8R0qPei<tg|Vf8?;Q5csTYOT@%G6r4|VdJHW|3mv-gN9DN>2Apy
avfd!tEYcsf1M+QM~Nb)1r(#X8Ffe2jIQ{f2};$PGyykc?=SLP4bN_lywFpI9ca?HE9UgnpDZ_@Qnx<bjC@pd{;@>cvH
R<1X-9SDf1M@R&r)2Tb0#MF*Jxus#srg;|B28>Er?8R%DKD8FC=U+DrUeLUxfF6BS-y^GNmE#wm43#%-ccJXQHd9uCI|
o@11EpzI}fGhnbw-(3C{@!kqcy(~%B8J1~7x2Ds83i;97IF8}M(@uA3Ar*H}$b0@x0p%okcze0ozhVX>2#wI28BP4l}T
c7icKU6od1)i9dHK&sAG(OBxHdjsQf|hzP%`J)GD_a(!VA<jy-Gnl0AY-AkNSFG&9PkYt7(4r+HquqRa+?ifEJV1P>YS
9ya!-0UkY~Z#Gw!hG&0}Wk`Scz!S;qRBBrep~dqx7bem>WJGp6<~%;cW&LBJsC=`V=_GI{lXhFX?UCq$FlN&*%JrJiT6
`pEeGpP0hs6#@1rU|XVHPN=*dgQoY0pDOVk)PcJU(u3XewoQZ%_J%-m7u)0)2;&iK5)F4sNA=vL{1|5X9)?Smgn?xFx-
(@;;`1UYG^<{=YeWr_VSlM@-;XV6(kXd_-k}jhqQ&5H+e5US?w`tcoKb>Yi(8!g3*&GWojp;832F&K=Dcd<Th9Q8Ljjh
CheLy=@zB5_8Sg@$gT)X~M92neU=1(RjV_ne3T)<Csr%NC=1|IRT}XBZ;B-9EH{xq{!<_Oc@n!PDPp6TN2)Wt%o)Xwbm
?Ge3M2RiAJ8>#m68{7k;oWO8)P7p{1FoeKCY$3#fWV->?AsN(6JyofNdE2KYaU0kE8}$3tQkzY(vs=RS(>gJi1btQ0o(
X_wEnRCH&*Q9#a$d*%7Z(UMlQ+Ca!{&<DweLlLVmkjnWY?4Y?y_T0-4YGW|_L_K6`B7);Scu&5#UzOCIFL>dE|K(rL|W
Oo}>!$h^B-@nUU|aH>465EvJ22a;_}c_GU^dx*aA2%;9#!<Ho62T{3QLrm9aa%w@{ecRUbV*D1TNtBWl=DHya*t1?1b4
@LQlY%G7)UO!&>^;-}ezY}0qos$Z&AccK9kns|duZ%Zvc~uUZhbO%eA2*+QXr-5B<KSjs`Ti)U5LTF4*GWo$`eTKmkz|
pp8h!IZ2KO18G;4ZwzfKrQ4$rcC^oth|8R@ZNp$7IYUH9NQ|f?bEp(7;U2pGGL%>_9R8ef<-k?+%ap>e+`f@|<8kdSc2
;~FK_Z7Q{EGBD)_36-8RXh(LMdthm8mXPHV}-piP#`&bkWP225^^9giA4N$iT~BKu_$X5Yj~Z5W`e>WjB2&5(@jnLy6K
1;kV>(dI3WNI-)nH>U>ji>M1m+;I?S1XkuW$ni4+N^p_Z{3zFDp02zu)L+{)@+|E2LQU1hY*Ra}@EKLW)ty(H9;;~y1%
FPzNl{JxmwdT?5uCT*W+-z6l=f|9ok?Ad<lV^T%yq$cXJ)S{UfBA{`=1uTJ|00
```
