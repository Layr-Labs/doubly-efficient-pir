# Raw balanced bin marker

Put B=2^b,h=b+t,N=2^h,b,t>=2. With no qualifying
label (cap 2^t-1), all B labels have count 2^t.
Store raw bN bits. Use unused prefix 11 in the rank
for label0,count3, since 2^(3h-3)<binom(N,3)<3*2^(3h-4).
Read b+t+2 header bits. Count-one reserve bN+b+2t fits.
Keep public starts.

At q31..35,b15,16,18,20,0<=q-b-11<=9, try
max(2,q-b-9)<=t<=11. Same transform/masks; deduct
stripe b*2^(q-b-t) from T,C. Bill actual bins/raw.

## Canonical prefix bins

For selected L, put m=[L=2^(b+t)],cmax=floor(L/B)-m.
Use old short code at L<B; use marker if no label qualifies.
Write A_0=m,A_(c+1)=B(A_c+B binom(L,c)). At count c use
consecutive label-major colex ranks from A_c at width
d+bc, where d=ceil(log2(A_cmax+B binom(L,cmax)))-b cmax.
Marker is zero at width d. Earlier descendants occupy
exactly the initial A_c slots. Final ceiling plus preserved
Kraft measure gives prefix-freeness. Read d bits, test marker
and count interval, extending by b until a hit. Divide the
offset into label and rank.

Reached debit <=d+b cmax. Omit label payload. Reserve bL+d
in either format, zero for empty bins. Keep public starts.
Require weak reserve/debit improvements with one strict.
Bill largest reached debits and all raw, spectral, frame,
upload and true tail bits. All added sizes are bounded.

### Full heads and suffixes through q43

At q31..35 keep the chart, masks and tail. Try heights
t12..15, h<=q; bill largest 2^(q-d-h+r) headers for low
rank r. No stripe. Require strict T, equal C, R<=n.
Also try widths11..14,17,19..24 with q-b<=20,
t=min(11,q-b), shift zero and literals<=2^18.

At q36..39 try widths16..24 and rank<=8, same gates.
Count exactly by subset spans or dual subcubes with
inclusion–exclusion at deficit<=3. Keep real offsets,
masks and addressed costs.

For longer tails try five coded widths through q20/raw.
At q36..39 for b17,19,21,23 try 2..7 dyadic cubes,
two q>=21, largest specified with q-b<=20. Also use
largest such cube and largest distinct cube of rest
with width15..24, q1 in 25..q0, qj-bj<=20.
Bill max uploads once and all pieces, tails, fields,
headers, stripes and frames. For selected short tails
also try t12..min(15,q-b), strict T and equal C within R.

At q40..43 try widths20..27,q-b<=20, stripe-free rank<=9,
t=min(11,q-b), z≠0 and the same tail choices.
At widths21,23,25,27 try 2..7 pieces, two q>=21 and
largest q40..43. Charge all fields, state, max uploads,
stripes, headers, frames and tails.

### Rank-ten layouts

At q44..49 use b=q-18,d10,z511,t11,literal<=2^18.
Count by high spans and a·z=1 zero subcubes. Deficit
three: four singles minus six pairs plus three common.
Use direct one/two-selector counts or span recursion.
At q44/45,b26/27 try five coded tail widths through
q20/raw and 2..7 same-width dyadic pieces, two q>=21.
Code largest with rank10, smaller raw/compact.
Charge actual projected max uploads, fields, state,
headers, stripes, frames and tail. Require strict T
under C,R in the same signed rings and mask views.

### Rank-eleven full heads

At q49..54,b=q-18,d11,z1023,t11,literal<=2^18.
Intersect odd-on-z labels with selected annihilators;
recurse on use/skip, empty gives zero, surviving final
one. For sizes1,2,4 use low-slab zero-subcube unions.
Permute only to count. Charge actual finite resources.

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

For n=b 2^q use the named lifted chart, syndrome and masks:
(q,d,b,z)=(150,31,29..35,479103907),(158,33,30..35,479103907),
(162,34,30..35,479104682),(172,36,32..36,22500952066),(180,37,35/36,479104682).
The chart functions list every appended column. To lift at rank d, set
bit d and XOR its former pivot into active columns of LIFTq_ROW.
The row has bit d set and lower bits zero. The first d+1 columns
remain units. Compute the low rank A by binary elimination. Use the
stripe-free parser and bill K=2^(q-d) fields, K/2^(h-A) labels,
raw responses, both masks and frames. At t=h-b=0 use the absent label;
positive t uses the prefix code and full escape.

Put A=sum_{a!=0}2^(p-w(a)), U=sum_{a!=0}u^w(a), u=623488/2^20,
8u^4>=1. Common-zero volume for a,b is
2^(p-(w(a)+w(b)+w(a+b))/2). Holder on (a,b),(a,a+b),(b,a+b)
bounds the pair sum by 2^(p-1)U^2. On odd-on-z pairs it gives
2^(p-1)U_o^(4/3)U_e^(2/3)<=2^(p-1)U_o(U_o+2U_e)/3.
Odd single minus rounded-up pair mass bounds F. For the head M,
sum all per-layer single containments clipped by layer size.

The initial block has 2^(q-6) records and suffix 2^(q-6)-1 bits.
Exact-divisor cuts preserve initial head volume. Variable cuts use
floor((n-1)/2^p) and the four smaller widths, subject to the
width menu and suffix record-count test. The cuts have p=q-7..q-4
and widths >=b*2^(q-p)-5. Their rank windows are
floor((1-theta)p)-1 through floor((1-theta)p)+3.
Include every field, with raw floor zero for d<31/32/33/35
at q150/158/162/172, and d<37 at q180. Both T and C exceed or equal
the certified floor; require strict T, weak C and R<=n to select.
Other inputs keep their prior routes.

## Uniform raw floor certificates

If |E|<=m, nonzero weights w>=p-floor(log2 m). The t-neighborhood
of each rank-deficit>t set is in E. By [Harper](https://doi.org/10.1016/S0021-9800(66)80059-5),
its size is at most v_t, the largest simplicial initial segment
with t-neighborhood <=m. Bisect using all layers below the last
and its lex prefix. Count the top shadow by the first lex subset.
Expanding 2^deficit-1 gives A<=m+sum_{t=1..d-1}2^t v_t.

K_j(w)=[X^j](1-X)^w(1+X)^(p-w) has nonnegative linear-code
average by character orthogonality. Check P(w)2^w<=2^s for w>0
to get A>=2^(p-s)(2^d c0-P(0)). Check
2^t u^w<=k+beta*2^(58-w)-sum h_j K_j(w) for admissible w.
Then U<=g(A)=(k(2^d-1)+beta*2^(58-p)A+sum h_j binom(p,j))/2^t.
For multiplicity m'=2^r-1 use [m'>0]>=m'-2binom(m',2)/3.
Positive g and concavity give floor(A-2^p g(A)^2/3) at
the weaker interval endpoint. Both endpoints exceed m.
For p144 puncture keeping rank to p143 and extend masks by zero.
By subcodes inherit p145/146 r33 from r32, p151/152 r34 from r33,
p155..157 r35 from r34, p165/166 r37 from r36, p174..176 r39 from r38.

Rows give p,d,m/10^32,s,t, then P coefficients and U=(k,beta,h_j).
Decode joined fence lines s by lzma.decompress(base64.b85decode(s),
format=lzma.FORMAT_RAW,filters=[dict(id=lzma.FILTER_LZMA2,
dict_size=65536,lc=4,pb=0)]).decode().

```text
;3ljNKm-6d45cBB)*}JXUO`&{bZ1AHd1|E#dbhd_-Or2jg$%0H8U?=n_z$&GDc?GhnrZ_$Dv4r+GF0ozjE(*qABI6erc
z=11@A4L4^jl;Qv(lOO5tF=+A*oSsi3JRr|_i0n$Z!ud&Ee@+2x%xM0i^T8(e!u3^MI*pj=mZQOj~fA#5?6TKICCikCT
jM>H9%u4hkh-!EZ|A|!|5i$Y<Yc?Y;k43q+9rLd+RTQw8tYbdv~Zj^)Q*fBq<&JSf71N;sUUU%_XGO_7uofDo-4q}zi4
OWPy|K-EFZ^r%5$_6I$87iG-ya~;CJU~=32i8lqM6;8`v63On?d$YXB8HN@l!*|?Api*53;`#`%asPKgMi#o7pd84jBj
jQmR>+5xj?n7u^0}omN2{e+Z-l{$Gpj?Sbt`^vs|o-2!f?q^A;hM;~*ihC-av+m+g3=0APlf`1nX(?iWs?_DCim4U@-C
wC90uNoqqNjf`$qm$wy<bQ**2jd-5sJ@!iB_6!w=F}um^H`@nUg22Pczj>(J@%sc3A}g+A%z@<&j%}^v>Pw#XcLk>6NN
=u<a(|1$DftO6BQ4pRYS20T4pC9ucI0Ze(9M5fKxNEGITIp(CBt#{m$8rCHe8@wqV`&IuRT+P)RU8=vbQ(Q_q;`sntLz
94ZUd%@{#(TP!5`xXl<Q!PaUa@`iTw;rGlY4>XQ9(zea#`IO&s8dNYqnEH&K>iP3B%!rBp>4(DQOz?`@fi}4=ACp|>pP
{j0+&I#1QF1Uy4U*fs~!VSz>T%~rUrwEGZ*^nJ!q~5SzaZRB65AcVdU!VNjYWukcOQ-hfJ6wG5yQA)7F|4!LZLdOuy7o
EL48Ms(L=&H6by9xRqLT=7ft5<CCH&5SYZ+6`7Iefafd@-a^>Ap`=MPfTvakSKU{%cVaO<@0!rSEW>Plkxe{j&@Y507v
9nubdpe~@-ke3jCMsWqioh8-<Ny&Gcx3tTIw{8~o6~RUkO|w4qT8=`d)80XSiz)lWkr*_1J~hN{cR@0|#&y<+Ht7Zu=K
ljB*nh0SeW>lYxn4~H-C5P(*3j}E2OW<LL|(&}XM~)*b&U#E7Qtu*UC;gJmzOvs`8<qYFcxs!U`ZwXwh`Jpb(2TzyTn>
aq0xzd-2C50llqmNFCs3ndMrhb;cywslT8mD?chd)%Q6n+UtSJ*SssH^$Y?;=O_LS9cI}UBGOik&1NFhZid5ttT!Y`J$
Y**O8|@EwhUHr4h&4l@Bx*>$<A1M4)+xqr9qVmN!`7(Zld#uzs@$pt9K(%}o8!X$p>p0!;f2%l4gEtCBND<Kxy+n49~G
Fg3o1;(^BRc)2lz8nA?Y%04O8x<hH`(0b4ViIf)<ufI6$BWDfV=IV>Yz_K1KNIVDP=zOQYxIx2uJ~<3zi8d`YI97V}Bq
Ekby91Y~HKOiX{$n5d4O2)vT1<Y=r4=+Y5dYlz+|FVzE}>HG>fmULqY400<LKe8b7(%Nq(x?}$!ERRCj%6-2C$#rs3cr
lu7vO=YrKxhvT@YySPwKaz>KDy96m=A+2qvK96`==9?WK6{4E}`F%mBqfT0mci9WDMo<JH-(tjHA-i{M;=Mw3e57Vm^x
KhENdBt@0_qhthXO#MVmF$i^qxmOlK={Dz_S+16wg&&dQkipT1+y_N+yF(%IbN#}5iBCiSK217gI6V$!fJPRWWDg6V1O
Yb^|RE!S|16{qTo`TiI^Brrso>_YuI+!P1G6P#Qn6P+;#RICA-~wji71A?#Lvo<x;etxCK0(W9E0NEk@`)LBbzvFtyw(
jYNA8x!TjVUnX2=GzrFtVVV<A<D{dMUu4D#E4ASRi@U~}}V>rW+uR=)CPPEIN`ty~~y)E-NP%l9`o2~d6-%MW#0Hw6o~
{^@8Y!9Hvk8V5d8{yuf**F?VTAGxW0W}M*{M>@(wq?AZUJqTLW&C{p$FyN;_;D0o=R@xsgsVT*c4`|T8H6Z{UJ=*R;BA
SDU#HH)tzNsV0&%9+(&o{doTBM*_sgI*3WRzau&k_N<#rii>r^0^mOXinQsC%S|ebUv2p!>5JabZDYGh95He|%2xv`SH
EUl8><JkBqeQC$ZPd63OerV09&`Q%)!Wz%}9epqLP*N)jq9V1VIY`c0}6^&ujYtm^yK`Jc3H$^2*UxYrIT9PFxgSoW{7
Ugl<+aq-iD0Qvi_g|MsAaDTiVj)8~Y{VG@HaeH~aiiz8hwRlA|4(Ci5qSkydj&8F4?a$(F6&61jvfk=sR60(QQgHunMg
jYYKT>&SND=b7mD7BW`kuX@0aQyobet)GYX_#^vw@c|4z~6pZ4-LS&$V+mdl~a)so@#%CY)6wSi{@=Qc;<BG6aDap+q!
P!{(uqY^d~zHy+~_cF`{CmaKxb^GQ&7i0ikxRsu7uR|RyE<RIPX=my&+oZ1;bgtiz&#dTx%`>o<AYdmd)YCMu3D1N*Uv
1fLbSARxWz!Ks`_S7eH$a57BXj=_z+BKjMz%_@mrZGui>VTh{3@c)S_t2Mc`y)a)~?<mB&Gg&yvjXb@qK^HeM|<Ce`~(
-&&6Y~Tt&!*o>t(>aq$tjkdCJCQs-BB<cgP4=8Ps`=rZ1mDPU9qH(}mZuQhkY?z=yp%ve*7t_Y(3w#Yr@<RDYfRkHR!*
N|I}WbB!md3Q?tkn?BFb1*ACZ*5&l9Ev^P-ufVp#_whv)7Pjj_62uDoh~|Susdut%a1)6yZI?Q82$6T<;QL@pit{F0P6
3~IdtYPmYo-Fjv*fOb&Va{Me}oS!(fOpUBWmcsk*fqlW?^-LF|oN2F*kOnT;~nWGMamw`I;Hn3k>&z0Sxd1-ZdZuDu<%
sRyU)u^X7nRj5>>kh<J!E((f<XoCEz%cNy-uO^UliCKjCD3k2HAYW3KM?|qJMEn6Pb-%5egv(aO@^ruwd~q<&+u}!<LQ
4ZYU!DAXLKM09D9ss>4N5GIL`7o5DkR>tGB)`|C*&{Dt$f*zUSfb^;mQ*9<?DIEiZE4V8jhC-m!}VDB6n~##P==(x>~x
)R{~Lb@EsN42MZHJFXLvS<CHG|iN7+LvX=0C9bX5<z4z1d!lyg*rp)us)rczpEP^?BGQ{;!BJ)Y^LSKk8O;l6T%g?9cG
t_NqBO!naf9bJ~BP+#a;E9LdpjanjJM==CV;ZUYm!Ut3RUJXaOoB%uWyx-V6*tJ^r7hgwqW`6i*<j*fzlS;QH(<Y%*Qm
S;f5teZIdV+4EMvlGGrc7k1x*UKF1HF@iFl&yEkNhdNiNc?R=CtT5bB+rNtAd9Eps84U8k^ZJ7|H&wG6hb`WxYZ$`MI7
y=CTL5;o&_vjpHg_!kIg^fsl}YeKPZaNie}xrCN;UguQ)sb6_8W&?dk`XzR)@jOj#T-q%ld5l50;xhc}<=XFUBAq5n*m
-^m#QYBF(~SMZ-3*yc{ne}}OMpmv7t0XL?~svENLzm8sTIUBV}&Q__}c*eUA?~7QGos25R`by<I!;)%#QoYa(&ep|2zr
ZtZnuT;9O&55i6#rj22CB!pFx1;8Ng8=E6A7<3vSpT$ZqE7BZCg?>(i_D}iYnVaI7sRcAMqtX77i_3oUTlQ$!X4za}P7
@gexltN^rkH4jT@qMl%@)SFN$V#Cr34oky&c|cMV)y!Mys60tQpV|F=_x+rNijI~7WJ}~B_s2NpqMYP#D`7h*VUaIN;{
<Qc{X;yFpRJACaJ7oYRE5*CB6kUd4y|RW|z^K^F-qXG#(*oI50-cKAZqCG{YDylfK)0prar8iz(?ymIudeh+oDm@mez5
0$9T#)~f5_x%<%lok02`BaYh!V85Xzh`j4R*|39Ft}44@vaHn!&p%9){kybj#@ih^5N#;k@f!%3mld!M*+BeW1?^Dp0p
Pt|i(27zE|~Js-Cvz{W8ML2Hf^a(5rzlr2FL4sMY{e!SnV%i=g>y@A1?dbs3FAuKz<B6qa%7T5@$yZC!VJ{?aNZPMe<7
@=Ev#tAb`jc6dq0nD;HY*7>+DhPg(x+;;-8#Q3@|EKYnke+LCD+Zof5)2$KqU%h$RIUY+q2>63o*8rQn->^Re%&1-GK_
yWlt#2S$aaSmcng^P3QETC0{%Vd5~H@~Xc(}$$6SbwV_DGGkl^-9`g@#6b=b-4-23s3049UtpO8jU=Pzuz7>OE@n8)Hw
}n`kxe_A-GtgFdHG9Z=SfK>%0k|pla>tpf_JE%JgzJ^>^o?ZV(;y_MclO*FaSR_3-okEdjqNgmd3Z3bQ9e7^8{De|^<~
MG0E(ESW7?-zEF_{}8x$a2j;A8DK1|Oj_J{QX?xEqU~vf*668Gcq!?_t&|!@i5g9hrQIcp-=!pOSptdV3n=~_DnO-2`;
3#p>jI%Jw&!o1ji-{1Xb}_L=wabw_=-&BR5J#o5#fv^RjU_Y%V^mWo@Me<FI-%yHYU128SM}gUsVx;fsJ40$n+<a#_L5
Xa`%xt8pdGB?vSh5yB6tB*^&+tf}E;<4`9re>Bwt%6sLR^&*mkyx3it<)=^f}4j2IsoRs?HU_3wp_Cm}-n?>=S;<qL#g
H9MjB1x$0wGI8fJ0t5QmGL7*Vb7vrEy0}3mJvR}ixdR{0%Wfj<~X19!|u{i+h3KRT9X_y%&6+P>^S44hKH`#Ak-&HQ@d
#lO?<H<Q+Yvo<oP~h9!oQB1c`jVsR)N{NM*16zWLEXrerR<a~Q*90#wN?rU)zm
```
