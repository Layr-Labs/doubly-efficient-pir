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

The largest odd-on-z zero subcube bounds retained length L.
Pack actual retained fields; monotone counts/ranks cap reserve
and debit at L. Short bins add <=b. Bill state, fields, headers,
frames, masks and tail. Earlier finite windows are below n. Other heads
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

q60 uses the actual prior head. Earlier windows end below
q61..76. Remainder <2^(q-4), including q71 height increase.
Default, doubled, variable and exact-volume cuts use [2ell,44ell],
so q-6<=p<=q-2 and width>=b*2^(q-p)-5 after remainders/cuts.
Bill five rank floors and all spectral fields. For q76 use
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
q150/158/162/172/180/186/190..206. Use strict T, weak C and R<=n
against the certified floor. q198..206 use _WIDE198_ORDER. b39: q204 h50, q206 h47. Else inherit.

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
For p188..202 r39 puncture to p187 retaining rank. For p190/r41,42
and p191/r42 add the previous p floors at ranks d,d-1. Split
on a column: exclusion keeps rank d or all subsets fail; inclusion
uses the rank-(d-1) quotient for a nonzero column. A zero column
gives two rank-d copies, one bounded also by quotient to d-1.
Split p192/193 above r39 except direct p192/r40.
At p192 quotient r43 to r42 for p193.
Split p194..202; max with direct p194..196 r41, p198..201 r42, p202 r43.

Rows give p,d,m/10^32,s,t, then c_1,... and beta,h_1,... .
Pad missing tails with zeros. Recover c0 as min_{w>0}
[floor(2^(s-w))-sum c_j K_j(w)]. For admissible w take
k=ceil(max_w[2^t u^w-beta*2^(58-w)+sum h_j K_j(w)]).
Decode joined fence lines s by lzma.decompress(base64.b85decode(s),
format=lzma.FORMAT_RAW,filters=[dict(id=lzma.FILTER_LZMA2,
dict_size=65536,lc=4,pb=0)]).decode().

```text
;74Z?KLh|c45cBB)*}JXUO`&{bZ1AHd1|E#Q^5J$m-N{v(Bp?_-*Vkq8&myPra_M0=!^{f!Fk)B0oK#`NC!ULscl#;d9
xT8%)o3y$>>2o*$Q#zX-^omu{uzE`PWR&c?lfa5E$80G(u}>U0Lhn@6w)EUY}cA^3anjQd$iL8icy8dMQ^P<-Q}ok}b~
dbN+*0crA@hcFkzpc1!O&=H6s33iNgp6}0NL#B%ea=cO~%)mL*v^}_HaG54QmS~=?4)XB7WxP5>!pfHHQ7w}NAn@fsmg
3}b{Lm3bX4_99Q7okC|9*r{(96pnJ3;guSB8{Wo-;r>qr@Dywk6f>ctyiPN_#+PXSEb5ITf{fWEG`3DNk32g6zT|)bSh
l<*g_C)`fElrfS_`d8g)ZnyfDl$JqDMu)Y9!D+x`S&yYC&RzU)FD@*>suP_}z^qkLA~2(J)YFzM}2ZkUWr1rdsO1xXVB
3!RrFYa4-(##-$Mt%!mN(WA8Ub={33Blv3WWA5K(o=9g+7+q^pO14cy&j=>_Lie)-9)UJ<1RLsw^EEG}vUa`3)O}UiNL
VBSZwh>{;J*_lrrCzF7iXRCsfN2>9htPdE*P~(OqQx4TR;oE%%G<>(-0C~Ow4;#ro{JomL|qvyl2y8c~r}R(WM%y0=hw
+$<cyUUkFK>HHi>~kZ<+QJSn~0L<TPRRZIuAHkZ(+UbY(58YnG0y8k-cuhH;lGepdx3@GM*S0gg(bXV1b+Bbp)A3>A<^
r7%QZi)C0av0Ise$t6CB5xp*a#v|Rs4YpB++`*y8;5}kVyOqV={LnB`pDF06twD|!wFUu>7V#HhIPh=K$fHK25SW;v~2
FOUi+meXGdoS{NIE&N_{318RCHeaq|#??H2N6A7uVbvEU8CF-o}Lz8V$(tAu?(+#$VDA(zbOKF@P7byFG0{XWo&4o+O&
b?QftMM2B`Ja=b+?>=fR^ap%di<eA+1nHX&)cj;2%ab$8SMT1RPaK~jPci6{NXZ!GtEgFq&b_NZU;8&*yj)g{WP40brT
|iv?FO@?mf;HSs+Tnh{EOeh?bwO89cd}Gq}27X(mxgaWy6pLBNk{9N12{Z8qS<E^B(=sU%lwC;Ih{QI$axC^Hl7npK^X
vIyhyDz7rqSS?ye#!0W~SV9-_$J<g%i&ZLndeUdlSwk;i+N^ZMcSkDZ$63H^Ou6!Kqh&=I+)8{e4een<4)_uV{BkNo=a
#uWd??>ZNIar4l<51sTQIh;j52ITE6-TzlYf>gnqLO0nTOS@FQv$Ovf%rL6001vo&q64tldJ+bgEHmSI@nny+M9C-{y`
bDANFxi+IE~<P%nQ~j`NKJOT>zXfB>-6pjk-7Od0wDR(tN29w?=O-<3@BTF^k@7QxpD_A-O9H@j#xA544j=OD`^ypNVv
vJq}VQ30dd8RBkFY4E*}-T3d7aCbO9y^tPY{Blo;ZE9?c`L#@Dj#V`(%c;}P<sw5P&B%peqR=6OOBebL)r!)cQ-MFE{L
rgvGTpvBY=KKcBE7G6Ol;%Sk<}VTaKl=_OKd}x+nK?E;{M-=s^bP#c3c8L9R;PG6LrtB0KQ=M+FBo4n_4}oK-gfcQ=Ii
_<a$%r!sr_D5Fmt@(WXXC^fPalk_a4)C2tn<1f^O)sMx4`+LOKg0vSHgK%qh7<S)M!tdpRwivKbgVS3n_UmkYrh+d$(d
5jE8lcD#<=aRvSn-r+CT0;HzuMiP%kc|RP;xuu4p<=hY8MLY>PESi(yTqPmx>NoFZD2|c9cZ*kdm%s;DvaXQJ<UAJ5O&
?NRTk?{KQgD*F2;4Z5tlX$Cf{q@@z(Z0-nlwv)j$g!t8gEaw1c9K4Z5i3kX`mb3Uu$SE-&?~F*+~Ah6k&9HF@_w4X>#3
c)GT9#hUm7)@N?x<SRcgt=s@-k4%uIxSK%Zd;ds=5(dKOAGtMF?H_Up-yY{xMv7hxG?}tPZ!}(TwS1f@1xj&)Dy6G<C4
Yt+NWHp;CZ(k%V7E+AO#C_R2WHBV=yQBYZ!*OJw$K<*Dbtk+553b948))9cPJ=49BL1po3P@65Pl}0(2pu76xJe)>Myw
suQ0Jd(_KeuFveX>?rglKP2aDDdpSnv@}>Wl5%MTTuqz8$c%$4hB&M>oIO?(Iq86UBSLT~sX8-iovpfa*_06m<U~P9ff
ZrvYiG=32Z?*z!xzGO9N8t;JEhXVOAwYUkk54-R8?{DlWsJn<3^p>QX1Hu0u^tJE1!Hi}LLVz8NC=9$ic&LDt4|3HQT@
rz!)Dl_l&E4J6CM(&g$WG84GAB!7jKoKSrkP3;uV~!?xKlH-z&MF5-f0rs(AvBmpocx(p)qSoWZWW(^LKkz&5=l!xIy$
rDSs@V-RyVkB$P)pMU{)DrzJD@gZ#}jWt5Mb2AnEiv!bOtY3f)s=Dj<i*p8XD*NtZk5vnjXpwj^#4nsn@;6o{iKq*!Qr
kia?{Pd%=^@&Pu16Id7*2>M$Y+FT-hOI^*ooL*+B`v_pY0tS-l4axDyb!>)_3#e$boe{v6;iGaHL>$w6>GM!j@)V3p;o
BuSs$c++O(yTi8fA84#~x#`1<Ht3U)MNNU`zfiEg?V`$dFWb0dW?}$?}BJM3n1cZ!~+=G?P25KTjr!J8R0hUAc{Lqg#C
hVG<lzK2wht<XXC<czd^cJ7>tSCEL$O*Q7ud+^wS4B@C<X9zJ6(lnyMOa^5-2$5E!d+8zu;8vgrud2e`sc=Uuz|htfXw
-x@#bb+)0B=0`0t(b$K8aSF`=OVAKgk34=U#8FH3q9NHHoT{0hU0w|V!sQ6qWg8cMSvA&KVFB30FG)NW;}R`0wt@jp|b
ZMi=r5@JqX2sd#!fZd-W_OXW=QoRtEv(?b>E<MZUa`CrH%kV60SVP~;j3dX>^2T~48V@m10&)>@qs8s7b;(a$iwIj4jg
`<pgXXzky%3zx_%~Y?6iyTG@)2MMcHu$-Y_m;pV1Y%10FY4@?YxDAaz%cx3eIE8;^|yBgctxl;hq#(e(5NzcOTpM-4nU
|Do1ebO%BW-UZBY<OH*=2K#MJn)wcpNj&jb|Y+OerPYTHh+jtFPJ?e{S_pvMid%>qk@SomPSl089)NT)6)&*BKOdVV4B
QMWto3F){jXb)<&$?Vq?^OMC)@c#YijICsnvAu4K<to@>@wXeKIg>t_pWXvRF4TGD^#f^c&`6bd#bi*z&sC?v+XQRe62
ILAT1{!sGaQNqq<5ro}R4W<6qpuvqlR*hd~hTYOY}x&z-Uj29|+R69N-r!w|!IwK+`OGwfs6H(j;Nd(|F`L??cvGTup*
%djOwS0eMoWOSK1ob%7A?|%$b(DuV&)?n!F1cN%YyT|S)a3^c5S9fG&nNr^=4_KT+;{~c$a~zTk(X_SwzWO}f5{(}wRV
K3v$^Uz8^J0D6iS_N7wc4CQ45@J5XFULcE|F}8j4n{H!_dnSZ1DzwQoh^){ePVbTm*@Keu?Z@zo&!j&icQb>C1VKBvPY
!O~;EDCnyqwyV+-j5zr^!JjC28`B^e#@L!KU0($==7;9GCgc%PlfHm17O9Kwwy(#yH#qYn1hmlYWfTQ=@3^ai8I}D-&Q
V~-rtFaU*)7CO&_(H*6q`Jm|0uJ>6+Jwm@<u8W)x3Z`Y;Kela1HL2n=nN_(4^S<Z$yAVj;3(F&qa#-TD{m76vmiFm5x)
LF@DR5M#VWM0`1mDBgbYF0g+s)xZt9Kr$q$_eiqBFWGpVLL9+w`GIZcy7?Dj7Ia)cxJ)7tg9$hWC|=dJb_xWs6GUAzzO
%m0!H+fCM6O%Ud)fUBU|EZxE9=38bDZJg49k!H1G=mA+bo5^uh*7$5ZBE@i?aORc-@+te*&EbxO>#s&5y+^U0+no*oNk
C>Nnji2bA;)M2ec@E;j!=M7YW1J{!{=j$O+8{HK&ZOBuVovN!co^@3%u_l(AV->pOfp#Wz&FK6~GyR$D=nCD&McqC~_O
XX$9>rnUP2clVoo1*HZ^rzq&d>vc77;Uz1|-Tf`KjrK~*rBQrsuO*A1A&KdcPp|W?~KchcUNJ4-TK3=)DD6%YC1}L*6Y
qjldTQp;qJ}f2Ja8ySDo)L9zqahs(*Ol;GYo^)DdHf>hYtrMq7v@rf6#fc0TzOFg<5TguoFi*Fw@+`GKUlY>-GE;P?Q4
O=XpatY!rjpj$FE7t4w+zM^WB2v9hDY1^ESojCS7Wo#V;Wf@#OB~25$eSXiUB-5HRuzua(iP3rnwZ`}nOsRz~kOTO14Z
+R%`Rm{pzcPt^%(y|xDzJ9UjmDuSBB@~$2bH@bq=rjq;{8V0DB(Gszwc7Wd<Hmj2~Lk6|3J9JJ)S4`3c9>vm-m>ol#or
;D#wR|(<w!6lx6lBZ-{>-ouPeKf8<sCcia2f4ai!hE;_;*gd?0Fox_Yj7tKG8zKzH}<gCEXz=mR(Q#v_~f-dAJLhEp47
KOjN>NSv%(ioRz_a<>~GEg{A_s!S+!42+)=ON~&h;r+kSrPp!M<&f71Zq2laOhH533Scnc{+q?D9E%E@N9x?St0^7o}0
VPLjW2@miy2jS^<kou^ldAkj1jVdfHC|C;jbwA{E5$@kXSPc(JLr@oTV;GWPc8_(!;+xb_hB|)Kfq$0vk|haVjE|uZSV
f{v0G_Wp{tNO5jaoEeAANOp@)Dlbk}cZmynV}8A{|a7V)&nFW+_c!SYqzps56a>%zIL`z{i9%nA>WKcHWtr?PepmwcCo
bn|*_7<Kt750-C+MNAFDN$>}(%2fr>?jMD3e`@^+sdt|-U3{Hvd*nyKD}O_9RQejJN>$s#suNDr_gu-)tnv=LqxTrEn@
$SFwTksy`%9X}=_Bbm5Z3C^5mVg((KPDMJah)Xo0yaa?wosyk)5|KuXXUMc}8&QPmIlkXoRb)&!xRrk9U*q)%B9|&y#h
@mHFP~ePAQHQ!lB1XTON1DtE-kS|+9OnMGmewR*&$^V{;u|9Y%_otrGm4kBUEYiH|6VXwv@VCP9WLm#F%2`4xgXT~$tD
6W%++2n(t%f;Hsgv$&32b;d&&HeL1Foco*BCy_cJ(&{QC=p7|=nrPZXSULi7SW0FG%vU>kJw(*;1wp2Zwc!#OY~;6&mo
+rWNjrCf#5&ISwPn!&E8;XXg+NK?l)|xzmwouferK8Kij}+M2tFTG+2D^cW&kT9!NykRQLC2Lo2LfcaThgcPd3o!P#Ix
0T5^KLh!mHTzX$nG_0{kB-yN=o||cxROpBj_Q=&EL|N8kEbufPkWir%`P6m73jtl+3yCuFTMkB#+N*se3lg{4I|wcK$7
8x!R_=8zqL$1wJ<Ynq{x&23W5&+pcioQ%MElvRU!VQY>EcM|Bv40G?~22LI5{pNgJ{L$q6y+2OLZG_)qG6`bLf}U)f)i
R6q@~+sa<Id3#)NLOv#`}qD`{hOBB#hNnVj8@7RC57c2Wdl@jm9BVt1$EK({z4sWY`pa7B5DlkSi15k@*yZ+0`^Y!>%I
7N!nCDgKg{Ne#}&{HW@VQc)s_oqwl8Qrh$fd0ip;zVArdW-@hlNhl^vOI;dP`@_5T_gWE!+bjn>4SVU`JFYcgMgn3Jic
Z8G5`o2N@S34d;y}|K$GkGvn85)F|WF-<EHEg9SP=!{(JH~o3Q0k0xxlEdw+bMQt&9*uc_h>0!_0ipS+bYi2^Nlic(BG
q8(FR!ZaggVhnL=binHLT<R=(R9|w)6`5iA{FdJUc#eQ!k^PR~aEU_==lh(rMM0WzXw;1_><;xg3^7I4yxf7A!X>c#la
l~T%OYregpNEJFf>#Gz!N3w=NrQ93azbA<9N0l8`vu@%;b`t&e$9I-s_mi2gT%0J`0e|+!A#hMPI8mQK<$g)jl)+?dp=
@Tn`C1f6fO)qrE0(NFHs5@N9BN?;k8fya~M1zLxnnI)(9?)dKxqCK--98@#K?H1{jZ4#goBq#TXaT_~^lm~sYqf%?Ry;
*3tt*<yn=FhBqpJq6q?++Q#==?dA6rO(10?*xDUeTAu3y{Vba39A4
```
