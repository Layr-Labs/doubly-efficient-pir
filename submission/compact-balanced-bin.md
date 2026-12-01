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
(162,34,30..35,479104682),(172,36,32..36,22500952066),(180,37,35/36,479104682),(186,39,35/36,479104682),
(190/191,40,36,479104682).
The chart functions list every appended column. To lift at rank d, set
bit d and XOR its former pivot into active columns of LIFTq_ROW.
The row has bit d set and lower bits zero. The first d+1 columns
remain units. Compute the low rank A by binary elimination. Stripe-free: bill K=2^(q-d) fields, K/2^(h-A) labels, raw, masks/frames.
Use absent label if h=b, otherwise prefix code and full escape.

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
at q150/158/162/172, d<37 at q180 and d<38 at q186 and d<39 at q190/191. Compare against the
certified incumbent floor using strict T, weak C and R<=n.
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
p155..157 r35 from r34, p165/166 r37 from r36, p174..176 r39 from r38, p179 r40 from r39 and p183 r41 from r40.

Rows give p,d,m/10^32,s,t, then c_1,... and beta,h_1,... .
Pad missing tails with zeros. Recover c0 as min_{w>0}
[floor(2^(s-w))-sum c_j K_j(w)]. For admissible w take
k=ceil(max_w[2^t u^w-beta*2^(58-w)+sum h_j K_j(w)]).
Decode joined fence lines s by lzma.decompress(base64.b85decode(s),
format=lzma.FORMAT_RAW,filters=[dict(id=lzma.FILTER_LZMA2,
dict_size=65536,lc=4,pb=0)]).decode().

```text
;5IQ5YXkr|45cBB)*}JXUO`&{bZ1AHd1|E#Q^5J$m-N{v(Bp?_-*Vkq8&myPra_M0=!^{f!Fk)B0oK#`NC!ULscl#;d9
xT8%)o3y$>>2o*$Q#zX-^omu{uzE`PWR&c?lfa5E$80G(u}>U0Lhn@6w)EUY}cA^3anjQd$iL8icy8dMQ^P<-Q}ok}b;
wC?-XVc?_bzplSQ83`|{Y8Wi4TYiC~pabo9av+D$MD(6SGClhzrr(+sU$)K0A#aLb<ius+pmn=7^Eu7Uy=P7-|75@|S@
LsMMb$D_oI7h49+!A}TW&DeUr&T$OV<@qSm`fHt2~$cLktu+N@HYG^8}TU4dG$ER4@=b&oCG*AjyR#La|JDYNl{-w3Zw
Wlij}axv$UOp7sez+DhJ(XHP6;eNzXDapufm3Dat==q3l%)NX1BRe;_1Q=)l)hWxq;a1?IV}i?@hlqb{Fw<1;KdUL#Zl
NYk`hBnXGx*2IPX=dOtV#?$b>3aUTYRzXhyM#iN<<CJwq*FX9HX$>E{pxa8NU@G1~*vS{QjtE08U)uqrS^$e~Ky^UMs`
cxqp8Ru+YLd$-gaM|th*WWfqd-L`>9KD6MyR3V+|#GgQ8w`N&jg1+1>*QYCuJkV4jgSuKf$$R$YNw*bex*fg<N6D3x;1
r40)`mJ^I!JZ-e$MUMn)i>qkorR|n1mmLe`Q@gjRBJ3T;TWIW1FTZX&ou6Az%rC&4VeBav}EyWEr^7k6IAz_K34OQ~`+
fns}N|jZchpd&PB?G(7aA-!6RqyqX2Sd9UPlSzweZ7eCB2#E8lDzr`6A8-(q*W4EPDkRJEB#)MHOxSFkbcU>?wx``Zq2
%0A4CP_@J$cm4xjAgSgKYRLKVDF4^$w0KPdx5eEBnjPAWRvQJ$N!ZY+Uw7|S`->YFyoG@L(Nz&=r(LCi_CrMUbxpmocW
7iw|T2vWQ!4($Txp9$?G2J2WWyw>c{Q;pJCPCf~4z<agSZ<B96I_Gr`7Ucu&OlT)eHH@AtugnD@@gIQRrPG-_YqX=|B$
(!-0opPEUcV7d^e!2V?c@`5V+M^(bqSW|H7{wByYFDZ=Qh8$`hBCRd_WY<pd9vz_PHbbBlW#bVH^9LnvVlOSjCON^ICh
x;>RySoQ5#?={UR0$VXrxVdV7SG}mgv({>2|3aVsfY-=|DJ9);d$(2XxnY^35DVF9Vi&u~*(Ya~fJ1bff6C<wdX{)~pr
~#&&X~Ac(&@*wIp2CP->@=xWL0bViIvfyN$YKrfaC~JIlGp-3wYpUCTm&H&B|bZ7d}r1y)hiNyW$EsR18Q0e%!{PrC+}
GY191iZUvj>DY65lMA-sLt2po)wpNvl86bwIsD9*h6mF_M#W^Aj=O)lNkms={a7VHd%e<X_)LUuW~Qs&T_wwWDalYO2W
N~ZgCM}QvG*Va7h7sBhQ@%M~{9kSmpPFlA<eidBlbQU4td*||{#lVFs{je-<>OEtd$$WAQ9K+HfKBp2gi~A%DNu@EX9j
GiOXEms~j$F@Elb?~%oL2!2rY<+o?Bo??jK)ufe<&1q?X&6;TC-{)^({O56}OPm+-puGBr$<K8@%>6YF15j@*jIa`cEh
_IKJo*un=i|rbsK9-uX0ba)_Ph)+x*yqGajx1OP2w_Qpp_zdy_t&l65dCL06?FZDl{Ugx^VNmIcS&?T%AX=cw}r5(=Rg
7jV4ykkfu4=E;vQZ-1Rx1|;j5E`(ye7s@?GZ)^8kZ)uGj_<tc<}z_0R{R(QyQPc)V-g@e{O<_m7_(aA#41voD@vc=ZMB
W#y`=4QLR~|N7nYFVEjXS%*V&<Sz)lKf%J?cm7=u5>F)XJjZ%a)VWqtIY(o4K{$AR!Z_<M5UT>}&Owje%-K9-HS2b5I(
yJ>qYO0^AfOd{^w$5Ghp>-h}nA-Rx3K(7qFH`$fgNk^L*@RI|Fqi@6dtz0wQ4Xm(VQpvc#$OEz<deqnP+%MH-914)eyh
E(Hu3So50VyPq<c&}pqJVHeF`T-xvJk8bNvgla<Fv~Mjr1i;j_4j*yL>Tadbw~Yxr^jXzes82ct@uR2;sb1|I#QZ?!5A
Zq?bgOTC{Xp#^(WTeSfsQ)g`1a$d>?hRg=0NKpm3g$I4a6lbW6%u|*=$QWU)8`G?5=d&%F*IFwWKEZ_7oe4TnhyV3Dc0
nA<w>k%v{au}NgaA?7}{YQ#0_XhXDVzFfEa#Yss*1cv|ZF)gyL^k<)bivOq$BRi55jw(6Mp^ELKpWPDv-)IsQT(~F2)z
f!$U$J5lnm2p-OE~}1F!o7#Gph|ttgWFod4w?F;?dX`Ws4Zmc1Y4SHGTYMC?49at47ch2K@*W4%_o4fdC%bwQu0Gi3Ed
psej5jo+!x-C7}0UPymX{C@}0G^uT>8-YjfHczr9>)&o*;CI!nKP(pb)h7K1jcta5az-ob2g?#oaTA5)ZVf!{!#~|aqx
?_m3ipjN5XBh{eW>bg0kL^q_b9HhQ%X92?P8dq$EqHEIN)-v-NT|4&*JSYzwdS`z*Z4dPFt$(hb8Jst&@8*z<xi{X$qw
oYGy9}_5U)Oy2z$Ia{4UFWP}!14h}U$pV;IC7XG+L=-03PV7!=dLICUYu?u<-G;yJV`ka1t5XI%ooI1!+uog$z!Jv8BS
S%6*Q8}~~8XMLvz{0iKGSgmr@1QiiR`e&9e#S=4DaNEo>wX5`PgNNYdW-aHu#<u&FbG{X4p|V=Mov-JTt@r%%;L`iO&G
VyXOZ6B(DSEI71`@`2yx5B`-~@T=;FhCth@q#s0U-W=3*b=K7DJKnp^Te;xz(Vt3nXJqh)UDG<NSVLDs1NGolOud+RH|
R;XbKQ4U=l3(vqQt9WIJQQs-R&jJxJ`jde&`$Pz&kX%cA&TzL{JHNtS)(?4f0hC;h2SQz&BtiL(s`Eay=gR9oZkIdC{)
&rWQnmE>&T47&-LSuMR|<>C>m~pxnMT>H*_ag&sGs_J1<((#rxQYB&)qUo37n|3Pf+Dt4wKX|2Lq@{Qjng^#%Id)Fy*i
4ouh%vca+Dp=2F>Cn<h}3gn%ku;7k*qbi6DN%=QnL!=?CuEupSHnjAP{mJ5v@PYTE+eFnpl`LGa+uuMM<w<luI*iDK2C
z6r!@-(W13~{$1L}({V>BDg98xTd<4ss}8M9t|6;vw!#Cc5KMQ$ayTkG*yA#c%_me_HR;?gDKyw#@wOtk+HAt1|y0xKk
;5&`2t}yGe_V%d3e(RZ9|c(&6$b?@69!7C-d?C0jikLJnQTEZ3y0$Vgwsp+Jc_0@L@JA$6*qSM#a5tNHYCMq}Q8@u1-M
als)?TcF}mv;QZsSs?}WoNT=+#yYHY6L>LK^_ItoI2*9~UZV)8C&krw<<1?<5<<`}I81S(AB6Dj5Va-PA2b|=0zLm;;r
3NjEooWZ;!T<NDc_e0bh(|g*NMwRg3dA=dD1sjzIb)+lw_|7OeY2s^Uttx?B8>Q$)a2ti^m_AnhT;<Ii+c<;SG#jS|u0
eK<1FNO}9UadNj8yOcK&bArE&5@(FY+Slp`3^p6m>RUi3RS9qk4@xp;LL!jENbwv6Kh?a~W8}#eM;ql3--C|^~s9>I(0
J@aCbEm*PAiqwRonlC%TKDGT;qx4Wtm=rd4IjpSQ$~>j)XI<54)AcQya^9~jkj4;d5HL1OyHzF(P@)ll9{g1m`!aKK?S
g4o7by*lU~N*qwjqk>nG;CXKk}p=;SoGji9pWQx!rs1lN^wj946jdu|aKp?0T$ZJ*f?c89u|0s_plrny$%G0zuTQgrJ`
3f1Z;?cQZYLeW@n_2pc*TJ@g?UHw%YGRlt!A^p}buDg*gHn5leIJL{RjNiODTF(XlP?`$T@D$y=N}Tg`Dm;s8`>|A2P=
Tr<(S$zOWLMAgexlFD$p}&%qB2*Wd>HWUek=EOzZV{y-#Z%xNJR7MGDJXYy)QOSrsIxwmYJ4#UGDy+gWjCsO^pz@I75Y
oiNL#XK&Zr1uBb#Qh(w70m;@IexT~4{*E5>1nOLRuB~HL72FDry(f|8^9xs9p=WocvDch;1i(ERzk_VTM$Hn)30y`8^u
XX(&yNr9L*DrY|{!->2pHKDs>!-b$=5}1@#>vToDoqaOIdM~jWN*JJ4kn?F-)g2&e+5=Z{gPhj%{@G>0c0HBzfcXjal0
KO!UyQ_aaGbq*4w!IvBCa~gjd!)IifjfD>H&DTxlPK2T*K>Q7^s$(Nqv<Z|aKF#q29wZ11}{hhaOX*WTE11vuIKTbtHc
gVks3bGb#+?)3h0XeG_=Xj?uiB)9>j-W%w|`g0`v`24LQ#iMFZYE8pi&FFfSU?v4Vt!+D@<+UIBNXMG$sMVbo$QJtuX7
&|DSGHzrv4Xp#=~Pqs4BhSC^}{MPT*GiE5l4h0Sq7=>um$%)P}=I+ps+s<s@Q_FV2J%8BBxe!58j}VpohFUBx_!vZ_&I
WsRPp($fj5>`3c=honVOyTt}mmkg*O^sCzQ;4rIxb$}dELKqh*4it?U==0da4z3oJ@2I=`vxw?lh$Zkv6QsdlPkEH#K<
*>8=YhK1ElJhSpHy%YV)!I)zT+aVTzn@6w)BpuS6E;^>(0h!fA^C_BQ>Ue%mQP4_p7^=>cyG!CUXyYjv{i_}Dx01j(`S
KocqFQFcgsGqL@6c>H)+3#<Uk0IU+@MGpH!H{iYeIvX>;NKHFD*_S1&na)ye@wau4ua!u}ENUL=a2Y65m~12&qu(3by(
i&8~yN-y182>^baY()g9NmU+zQ^y`)t=xr&CBzaqBo{T}iH@fJ;wjBYb%*$@tQ-Ex3bdGAL<~2>#KgrNU8+P&kd;+SCg
d|@=7+yVn$#5$v-y*53hPA_#RMf%yYGPpA*Hq|!`J>4@zhf`1$l$av=-{V2bFygI(7VN-Ys=zfWByBhHr(N(a2V9;ntT
HP-u$y_*{JICqgi#bDnegT+(zf#3vy?B9>Pe+X(hVuWS{_M1{#7Y6TEg$(}PRm$&P*_zK2DE5X!NJX27BIq*o{u^N1Kg
ttsTvjq_8>X8X77dn;j=Su}^msO}jOg<vR54#U;wxLst6%9{yXd}fZIXo0}XsV$#I>%Ab{*wOKie}x{(4X;{9l3ZAFsB
5hzT^!&_npDswX(*rg?DGsk5<?cMD`LAV71Z833Zk&sx6MPg)Z}jHq!{zUO{kTYFtey5w-7VjV*_B-UocMk!d%55*<6*
h;`e{!1Vhf+zS73_hsh2d}Qf8uJ={vRa7<yey&DcPRxOMuY_Fd<bH%e$ALQm#qlB1zt`PcycFq;HaYki%}kMvoYQ42F1
g;UZ|#{i2MAT;_MnModO~sdrHx0M^)m{~;aa+Q854?VF<I5}F*$A^nW5cGUm}u#Ll2WU({4)^2;azal=tX8o%Z}ZmPer
l9@sXQPM?Ssb^NOpJOFM+6fA7+t>m3Mjf#?khgEX?=%Yr8jIeAAZEW#Ov)I7{bOZ0=6taiCp``hUqeqC@QjH*U{e0885
0@nbh%6}kG|-nd8cnx9Kop4H(uJUa^3@xG2^U5-2-xQD>^rE#<u$KAe=fxq+Xu&u`4~wQ=fs!E3+a4M!BhDc<_p<j7xd
n@v|I=ws7r=vc;=Y*{&^7A_fzK6$9hU0xkyVmGqq_-2Q-W`es_(9U-*@#JXR-14M45!;_*KSILI#<{{(Q&BC>myw!)>~
!HYG7;kH;$h`YMx)vs-s(Paq^vFa0Ic*&E<IISgq$UGuDDSNek51A25mo_3hOdS(V-zgf9Xl{na*VgG_#rr_?{4?=%y^
N<#k|>6983if-r)>M@0asT90&#NNP0zMV9!ow8+J<=5w}-U4`kJW#l$Dk#Vx@wg{1AuPzR-we_eYCFmtH$fq7gobKM0i
^jXTM?{9rnu|L_PIwO<;{4+mt6wB*Atz4dHPsa~y$06FfP{mnh!Sg?;%)n7vNXZ|zf*pU1sQne!er|cy{cMPV6n3ae6E
{uSh-)~-5Ghn7W!%_$IXx>$=w@MddY2h7bj+Cd~76}WvGnylTT72)rA#s|*lLXVpI|MUK4-EmW?yUfIn>`^~lyQ303-B
H4DP3#wOg>pS5C8x
```
