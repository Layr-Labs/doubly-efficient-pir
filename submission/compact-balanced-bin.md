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

## Isolated dimension 150

For n=b 2^150, b29..35, use a rank31 lift of the q149
rank30 greedy chart. LIFT150_ROW is zero in slots0..29
and one in30. XOR column30's lower bits into top-bit1
columns, giving 31 initial units. Append 2147483647.
Syndrome z=479103907. All other inputs retain their prior
route. Price the same stripe-free prefix bins, reading
K=2^(150-31) fields and K/2^(h-A) bins of low rank A
on full masks. Find A by binary elimination. Exact reserve/debit formulas are in code
and proof.md. At t=0 a full bin uses a b+1-bit absent label.
The positive t values 8,7,2,2 use the balanced-bin prefix
and its full escape. Charge both masks, raw, frames and fields.

For nonzero codewords, A=sum 2^(p-w) and U=sum u^w,
u=623488/2^20 with 8u^4>=1. The common-zero volume
for a,b is 2^(p-(wt(a)+wt(b)+wt(a+b))/2).
Hölder on pair projections (a,b),(a,a+b),(b,a+b)
gives pair mass <=2^(p-1)U^2. For the head restrict
a,b to odd-on-z and a+b to nonzero even. Bound odd
pairs by 2^(p-1)U_o^(4/3)U_e^(2/3)
<=2^(p-1)U_o(U_o+2U_e)/3. Odd single minus pairs
bounds omissions F. M sums per-weight single containments
clipped by binom(150,w). Use exact integer rounding.

At these n split_head gives width b0, M0=2^144 records
and a suffix of M0-1 bits. Exact-divisor cuts use fixed
head volume b0*M0. Variable cuts use the endpoint
floor((n-1)/2^p) and its four smaller widths within the
allowed menu and standard suffix record-count test.
Surviving p lie in 143..146, with w>=b*2^(150-p)-5.
The five ranks
are d0-1..d0+3, d0=floor((1-theta)p). Each T,C
pays width*(raw+2^(p-d)); take raw0 for ranks<=30.
R<=n is the state cap.

## Uniform raw floors

For p143/145/146 use the integer certificates below.
If |E|<=m, every nonzero word has w>=p-floor(log2 m).
The t-neighborhood of masks with rank deficit >t is in
E. By Harper's cube vertex isoperimetry, its size is at
most v_t, the largest initial simplicial segment whose
t-neighborhood has size <=m. Compute v_t by bisection:
an initial segment has all lower layers, then an initial
lex prefix in the last layer. Its t-neighborhood has
all layers below that layer+t, then its t-fold upper
shadow, counted by membership of each top set's
lexicographically first subset. Thus A<=m+sum_(t=1..d-1)
2^t v_t, by expanding 2^deficit-1 over deficits.
[Harper](https://doi.org/10.1016/S0021-9800(66)80059-5)

K_j(w)=[X^j](1-X)^w(1+X)^(p-w). Nonnegative averages
over a linear code follow from character orthogonality.
For lower P=sum c_j K_j verify P(w)2^w<=2^s at w>0;
A>=2^(p-s)(2^d c0-P(0)). For upper parameters
(k,beta,h_j) verify 2^74 u^w<=k+beta*2^(58-w)-sum h_j K_j(w)
at admissible nonzero weights. Summing gives U<=g(A),
where g is the positive affine function with numerator
k(2^d-1)+beta*2^(58-p)*A+sum h_j binom(p,j), denominator 2^74.
Multiplicity m'=2^r-1 satisfies [m'>0]>=m'-2binom(m',2)/3.
The resulting raw lower floor is floor(A-2^p g(A)^2/3).
Concavity makes the minimum at an A interval endpoint.
Both exact endpoint floors exceed m. For p144 puncture
to 143 coordinates keeping a rank-d basis, then extend
deficient masks with zero coordinates. Ranks33 at p145/146
inherit the rank32 bound via a subcode. These implications
need no greedy-prefix assumption on the incumbent.

Exact certificate rows use the preceding schema. Decode the joined
fence lines with lzma.decompress(base64.b85decode(s)). Read UTF-8.

```text
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;06E!h+P0U3_^ofjPUJXnAJ`(9O75;QN_c4bV(ZHV-j;m<!OFXxINhN&9;I#Za
GS!gKFjMX{y-!Cxv=@qeRwxWcMRijLg97p#cWx0h>h<1Vmcwl*1<x%wBXKoFOH*_E1dsNejn@0I}vtn!)^Gh`*;aOc%?
yoU6#}wtGq;vmP95&p!`1pv1C*PsC{Y74Iku8K#_+Sm00q>d7#iF7K)K&JG#_bSGml((*-=e+_Oe!yYmJ^*^V?D#83Ye
6zB1FM(^*Kkf<YFxyXB^sYMbuq(IbIB;WlR9AaqnU89?wXfI(!xrpop(ym%3Rn8<sIU@egwI4=RpWWbEEkH|AmryUK`6
MkOT5vJs4uvn6RSfh;e+gpQ|fj@O6=O6c=K-1GJXyxn9V46dTn-rIUDJDGg-ug_!CAfOgnOj>S~L9FAUXjeI<TA(%$xY
ri=?lcwA5;y&s5Og2_wyep!V??Qm(c^1^S8;~iTb!!`9d(1M$JLWPu`y8#qTcesnO^=k}ONcM~Mm*Vf#NhPt6uWr=&SX
8xd*Vb&rW4CBk2CJ10lM?Jm1-Fmg-+<(U85xc`G<qknVfRGFBI0<~fCj`1()Y@=nQyVZ>iTNJrV{O-qkDl<`i<*~-1)G
{S<K(OZdJ)(Mh$|i+voG34#WBaQm602H<JndqO?JnSd_E9y3y+o0R4%hHyzKC!S6+~Fv=FDhY@Ld7=>epM?LK25j4Pmz
$~5AF=w>_O_X_J%lh!3yYQk0Pdu*;GAP+07zjL40;6ZyucPGD+2brE<;yKYX|kExm?xY>1S8wfYX>BBwB{TMcUHMFM&-
Uq+GxC(%aCxTBm4}pj!pmoOy#a0EP4ZV00E>0feZiuZy?9jvBYQl0ssI200dcD
```

## Isolated dimension 158

At n=b2^158 for b30..35, append 678868081,1855224342,
1068559183 to the q150 rank31 chart. Lift at q153 via
LIFT153_ROW: first31 bits zero, bit31 set, XOR the pivot's
old value into top-active columns, leaving 32 initial units.
Append 2147483647,1834389297,866571146,4294967295,
3641128551, then lift via LIFT158_ROW by the same rule
with first32 bits zero and bit32 set. The 33 units give
rank33. Use z=479103907 and exact low ranks. Apply the same
M,F sector bounds and stripe-free codecs as above. At
positive excesses 7,6,2 the full escape fits; at t=0 the
full bin uses a b+1-bit absent label. Charge both masks.

The starting head has 2^152 records and the suffix has
2^152-1 bits. Exact divisors preserve the starting volume.
Variable cuts follow the same endpoint widths and suffix
record-count test as dimension150. Now p151..154 and
width >=b*2^(158-p)-5; at each cut rank is 30..34.
Take raw floor zero for r30/31. For p151/152 r34 use a
rank33 subcode. The quote uses the minimum of the field-plus-raw
floors, with strict T, nonincreasing C and R<=n.
Every other input retains its selector and protocol.

Each row below is m in units of 10^32, followed by
lower scale s, upper scale t, lower coefficients and
upper (k,beta,h1,...,h10). The dimension150 proof applies
with denominator 2^t instead of 2^74.

Exact certificate rows use the preceding schema. Decode the joined
fence lines with lzma.decompress(base64.b85decode(s)). Read UTF-8.

```text
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0W3Sqg?<v3__zbWdQAC6}k5uG2QyC1zY&w=!@{=GPvW*b<uhB*Sm(=7ueV+$>
p#pAT?CJ4k2C*%jY_wa+U6~ELmk5T*Km%v49{#2n0HyV1(}73)3>^0fykNPbIsbJDf~oq*LH^HS+_#u;WH@|J<A!ZCWz
N_Ds1=Gi+Gq6NULcCibATehjB_8GL``%u6*9uxTI2vpaTe6jE18SyjS!n6bwsoK!*dZgkqW5}FY${YWw4ItakOdQi7?f
bxF!1Xd@oY4uX#wNv6xj|t2;Nn2-{vhOTxI;#u7mZ2`30Twcd0O_ZPout+-a#!Z26uT4ynH~VPI1Lom8`?{xK?xNqT<s
0xQ-H;Jq%q0Fi+?FLW28Cdp1XdMKbRt&al!uv-S=fj27>!ot%FMuTb`!G$4c`S&8*mWC{s#v=<=;T*UNkqMEyE3By^-E
9Kl5rw+DhxJkkVoELq8VLnlFTb%nKWd+0_C%&}4OgO`Zy8L~FRqqN2y_bnogmue7~ODWQ-n0|&?vFzV;H5NNiso%`OjW
*QSi+pueXz}*TMr`{J_%s6Hqunwh%h7v)>ljgn`siu-6NOZ=%$#viaaV~t0S^5M9-#YsGzVpNv`%tBp6YQ``_+krL7Pt
#IszmKs=8nDdz^(K`v96FOKF}RiuKHJk0x>6IP&D~xP?C&*8OB!ob$j#p@6G#VdXg@SLOzApL%OG>$Y5S$(??dW)Sp{0
!7Gq#H*1*grs{*xoy5bZM02~uVg2b+8;emw#Y@34|pt<nbBR^7BV+;%fUko*xPD?k6+ZemV*XS|41!+pq&o2VdS~|N(~
)$^R&P=;3;pp+U<~no)%ARZu{l0OWVk$K<i!0x32aM<C0@;)UK*nH`1hB7=?yFeP+#itr(N5OaBk6ho{}am%aKo=bfXT
<eh8RmDhLaT>^3AS0-pMt$;~g7sn|v_wk%tl{u(1Iltr;P6M*;ybEU0=}Y|66tB6M;(0>#>(HS`9)#6os}_%VF8{A>?0
0%VKQqGRv(yA}eBK7NVKA{O3zCvr4H!gns9(b1$4#W6cvroLix@R3R9pJ?LIg9`vOXekb~gxV(UhC+fIz$>2$hq5yu3e
QpyU{8lR8${wtET-&@HZJ-b9&1IxU1;HD4AFL?(Y65}vmNeMLX=+h^62A%tVjQ0#X@QwLJM^8#M{2vEp7_6cChT34f5Z
tzj{;T8Y@uGA?*4P0;+00F-T+YtZ&vR+trvBYQl0ssI200dcD
```


## Isolated dimension 162

Use n=b2^162, b30..35. Append 7936930621,8360857854,
3870581018,3748736858 to the rank33 q158 chart and add
LIFT162_ROW. Its first33 bits are zero and bit33 is one.
XOR the lower pivot into each lifted column with top bit one.
The first34 columns are units. The syndrome is 479104682.
As before, exact binary elimination counts the low rank.
Use the same weighted caps, affine recovery and right-state
parser, now with t in {0,2,3,6,10}. At t=0 the absent label
costs b+1 bits. Positive t admits the full escape.

The initial head has 2^156 records and suffix 2^156-1 bits.
The same cut rules give p155..158, width at least
b*2^(162-p)-5, and ranks31..35. Use raw floor zero for
r31/32 and the applicable uniform certificates for r33..35.
At p155..157 the rank35 floor follows by taking a rank34
subcode. Each T,C floor includes all 2^(p-d) fields from its
cut. The selected finite mode satisfies strict T, weak C
and R<=n. The other input sizes retain their prior choices.

The certificate rows follow the dimension158 schema,
with m in units of 10^32 and scales s, t.
Exact certificate rows use the preceding schema. Decode the joined
fence lines with lzma.decompress(base64.b85decode(s)). Read UTF-8.

```text
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0IL$7+nB33_`dsI}cjp6KiijGA!G7Y?oxu7WQ?Jt~vA-UHJztFhZFY4^o~rZj
IpaC@66Z^W}A|VB;W?sPki}k|XABr6-F1tSPku&d>6(;XR=Sbw0um+B6ukMfS>VTDYw0iQal^fd866fTdSPxV&!|^SzO
p4(xJPPEXFbd-khLzIN>7Lek~@O9KW^ATY6S+K+U_V{5hkWA8`dTU3qDFz^y70fj>Dv(v8G!yb|7z)?}F?;=uvC`Oyw8
pn0U(5;Ev&COI+T!ryXtm~#5O4HtcQX>XtJDI`_&wk~_g{&~5b&V!Iys0<SWZpfSs<*!{x@2k~cdelA*;Khv8B)~~CpM
N46*QC|rgTCQQ52qlyOaq9b+=3)ub+7EmNEvkbPcnt$x--fz|Y%Ln2nl!8I9(1sau-qSj#D8#VLp<;~NpZmflWLLq^a_
5DAaG$I_?yP#?B#tm^vs2pIri2n2Gx_h@H=M+Q8ZR-?zaKnK`_HS(|r37U>Zarv~cuNibkDi-9uIct+i^)B6-2!-M8Vv
h8igxk(flVmtWVje)6M8$j!2pAL@g2g!z^6Q9D52MFcUPSs)nz>IqM;IM0R`vA+v>rQPleeo|Y+OJ7k8uR{z>8$4WOpt
~vu{Mvd1Xw9mYWRZX}+diLpDktOB@SW4<=H~U87(f7IXKxhWv{D_8b$he8+-3Ed$8Ds^|i*!<9!cd78G1%UnS8B}N+3*
38Dh5$x9wj!$uhT#U3y`XOxf1`oX~JYbbGpnOZPFR9;JuItP-6Qm$fN+5xhlzCz7*|(9igT;D_`QF}^o)9qT5SRtv(DK
)Dg|#Tv6U8((X&o^hB^NDL-3xvjK+$+Fze5S;m?zUnU5N&VuVD>#)7c+8Ul%>_ZFx=4cWh@B_~h@~pP?;PZqCd6^w9GQ
P}e(zq0W@xm%MHnoiZ8eQNZU7@0pG#Ho(zkUpu*|J&-8%`{g{QX?QaC(u+xC(c;c&4|LmoWd9FMt!+_s$VYB>6}G>P0;
a?-xS#u`s6TwK3FiO+{npq!<iy@@00FcH)(!vwQM>QNvBYQl0ssI200dcD
```

