# Exact rank-tier witnesses

The layouts are in analytic-six-width.md. A head token b/d/L0
uses the punctured-flat table below. A token @s uses row s
of finite-generators.md and the nested rank codec. Other tokens
r/d/L0 use the specified check and conditional cardinality
bound with the single-stage codec. Charge w times L0 plus the
coset bill and round the sum down to obtain J.

Rows are levels 7 through 37 in order. A caret repeats the preceding
head plan in row-major order.

| $v=6$ | $v=7$ | $v=8$ | $v=9$ | $v=10$ | $v=11$ |
|---|---|---|---|---|---|
|b/2/8|^|^|^|^|^|
|b/2/12|^|^|^|^|^|
|b/3/46|^|^|^|^|^|
|b/3/75|b/3/111|^|^|^|^|
|^|b/3/159|^|^|^|^|
|^|@13|@14|@15|@16|^|
|^|@17|^|@18|^|^|
|^|@19|^|@20|^|^|
|^|@21|^|@22|^|^|
|^|@23|^|@24|^|^|
|^|@25|^|@26|^|^|
|^|@27|@28|@29|^|^|
|^|@30|@31|@32|^|^|
|^|@33|@34|@35|^|^|
|^|@36|@37|@38|^|^|
|^|@39|@40|@41|^|^|
|^|@42|@43|@44|^|^|
|^|@45|@46|^|^|^|
|^|@47|@48|^|^|^|
|^|@49|@50|^|^|^|
|^|@51|@52|^|^|^|
|^|@53|@54|@55|^|@56|
|@57|@58|@59|@60|@61|^|
|^|@62|@63|@64|@65|^|
|@66|@67|@68|@69|@70|^|
|@71|@72|@73|@74|@75|^|
|@76|@77|@78|@79|^|@80|
|@81|@82|@83|@84|^|@85|
|@86|@87|@88|@89|^|@90|
|@91|@92|@93|@94|@95|@96|
|@97|@98|@99|@100|@101|@102|


## Exact layout overrides

The following rows replace the default finite head positions and
widths in analytic-six-width.md. Each entry \(j/w\) gives a real
width-\(w\) head at offset \(j\), in the order used by that row's
generator plan above. The offsets satisfy the common root mask
width limit and the displayed heads together consume exactly \(vM\)
genuine bits.

| Level | Width | Real head offsets and widths |
|---:|---:|:---|
|10|6|1/12|
|10|11|0/11|
|11|6|1/12|
|11|11|0/11|
|12|6|1/12|
|12|11|0/11|
|13|6|1/12|
|13|11|0/11|
|14|6|1/12|
|14|11|0/11|
|15|6|1/12|
|15|11|0/11|
|16|6|1/12|
|16|11|0/11|
|17|6|1/12|
|17|11|0/11|
|18|6|1/12|
|18|11|0/11|
|19|6|1/12|
|19|11|0/11|
|20|6|1/12|
|20|11|0/11|
|21|6|1/12|
|21|11|0/11|
|22|11|0/11|
|23|11|0/11|
|24|11|0/11|


## Fixed raw lists and punctured affine flats

A head \(b/d/L_0\) uses one real cube and a public raw list \(E\)
of length \(L_0\). Its width \(w\) and cube dimension \(q=p-j\)
are determined by the layout. At levels 7 and 8 use \(d=2\).

| Cube bits | Raw offsets |
|---:|:---|
|6|0,1,2,4,8,16,32,63|
|7|0,1,2,4,8,16,32,64,85,102,109,123|

For \(d=3\), use the listed coordinate blocks from least to
most significant. The raw classes and chart indices are both the
lexicographic indices of their block weight tuples, starting at zero.
Take \(E\) to be the union of the indicated raw classes. A representative
has its ones at the least significant positions of each block.
For cube eight, a witness token gives one base-62 index digit
and two digits for each of its three masks.

| Cube bits | Blocks | Raw classes | Witnesses |
|---:|:---|:---|:---|
|8|2,6|1,4,6,7,8,13,14,19,20|0010244 20m1I2K 30O0K40 5212245 90C0B45 A0O0K41 B012133 C202245 F030243 G0C0B47 H0Z1527 I032234|
|9|2,7|1,6,8,9,14,15,21,22,23||
|10|1,4,5|0,2,5,6,7,12,25,28,29,30,34,35,37,40,48,54,55,59||

For \(q=11\), the high bit splits \(E\) into raw sections \(A,B\)
on the remaining bits. Use their class lists in the same \(1,4,5\)
blocks.

| Section | Classes |
|---:|:---|
|0|0,1,2,5,6,7,11,12,24,25,28,29,30,35,37,40,48,54,55|
|1|0,1,2,4,5,12,29,30,34,35,41,48|

Use the fixed lists below for all chart widths.
At \(d=2\), take the first increasing raw triple summing
to the outside mask with an eligible syndrome.
At \(q=8\), use the transported directions.
For \(q=9,10,11\), scan increasing rank-three triples from
\(y+E\) whose seven nonzero translates from \(y\) lie in \(E\).
At \(q=9,10,11\), choose an avoiding fiber using the least
label charge below, then increasing triple and syndrome.

| Cube bits | Omitted frequencies |
|---:|:---|
|6|0,33,35,55|
|7|0,4,14,46,80,116|
|8|0,11,12,18,19,20,21,23,24,36,38,39,40,72,91,107,108,110,150,154,155,203,210,230,232,234,237,249,250,251|
|9|0,48,49,132,136,140,141,160,172,175,179,180,183,204,206,207,264,272,288,306,307,320,330,332,333,338,344,345,368,369,384,396,456,460,461,462|
|10|0,64,128,224,256,264,284,416,424,444,447,448,508,510,512,514,515,518,520,528,530,534,538,540,542,576,608,704,992|
|11|0,2,4,8,10,12,16,20,22,24,26,30,32,63,64,128,224,256,352,416,448,481,512,608,672,704,768,800,832,896,960,992,996,1014,1024,1026,1028,1032,1040,1044,1050,1054,1536|

Role zero returns the raw words at \(x+E\). For a right mask
\(y\in E\), role one returns the empty string and the client
reads the target word in the raw reply. For \(d=2\) otherwise,
the two directions from the selected triple \(a,b,c\) are
\(a+y,b+y\). For \(q=8\), permute representative directions within
each block by increasing ones and zeros, preserving \(E\).
Each chosen flat has dimension \(d\), and all its
noncentral offsets lie in \(E\). The usual Walsh correction
uses those directions and its known raw terms.

Set \(h=\min(w,q)\), \(K=2^{q-d}\), \(B=2^{q-h}\).
At \(q=10,11\), group frequencies by their dot products with
the first \(q-h\) masks from \((2,4,33)\) and
\((32,64,128,256)\), respectively. Other sizes have one group.
The group map \(H\) sends the omission list onto all \(B\)
labels. In each group reserve its least omitted frequency
as the widened slot. Choose the first label missing among
the other \(2^h-1\) residues. Only retained ranks are stored,
so no widened field is ever read. The right state uses
\(w(2^q-e)+hB\) bits for \(e\) omissions.

For syndrome map \(\sigma\), a fiber touches
\(B|\sigma(\ker H)|/2^d\) groups by uniformity on the
quotient. Read and send those labels and the \(K\) ranks.
The combined head bill is bounded by \(w(L_0+K)+hB\).
Frequency addresses skip omitted predecessors in numeric
order. All these selections have bounded finite work.

At \(n=6144,12288,24576\), one head fills the input.
The above field counts give left state \(n\) and right states
5721, 11950, 24071 bits, respectively.

## Listed rank-three witnesses

Here are explicit witnesses for all 437, 913 and 1889 masks
outside \(E\) at \(q=9,10,11\). At \(q=11\) add the high singleton
as the last block. List outside classes in increasing mixed-radix
block-weight index, and list their masks numerically.
Each token covers one class. Before the optional colon, each seven
characters give the three representative directions in two base-62
digits each, then one missing syndrome. Use the same increasing
ones-then-zeros transport as for \(q=8\). The chart index for mask
number \(i\) is its chunk of \(k=\lceil\log_2 m\rceil\) bits in the
little-endian stream after the colon, where \(m\) is the chart count.
The stream uses the base-62 alphabet followed by minus and underscore,
with each character holding six bits, least significant first.
For \(m=1\) every index is zero and the stream is empty.

```text
9 01246A5 0508822050882405088210508827060881204098210409822:16O9I0RDHY0 0C0K7n40C0K7n20C0K7n70C0K7n10C0K7n30C0K7n5:W131WA8PY031Gj9I02 15274B715274B315274B115274B615274B515274B2:2GAfL014OY98Q014P0 03214810321483032148703212410321247032124303214850325481:u90ZSB1mIL0 0324694 0408824070B822070B821070B824070B82704088270408822:8O0OOI8EbbGGOOG8EbbE8 0C0K7m40C0K7m20C0K7m70C0K7m10C0K7m30C0K7m5:0a90R0900aI9099RIa00R0900Ijj99II00I 14264A714264A314264A114264A614264A514264A2:I00II99jjI0090a00RIa9909IR0090a09R0 0225497024569502456970225493024569102254950225491:IEZZEAL00LHWcBBj00W0B 01266A7 030589203058940329651030589103414D1:90S2 060B812060B817060B814070A811070A8140709821060B811:GIo09Oa38f0 1Y2a4e71Y2a4e31Y2a4e61Y2a4e11Y2a4e21Y2a4e5:R800OWaCR9HGGj0I95 122448712244831224481122448612244851224482:2GAfL014OY98Q014P0
10 0V0WFV10V0WFV70V0WFV3:84 3c4P8X63c4P8X3:40 017k8k11Y2a4e5:1 021YEz1021YEz7021YEz3021YEz5:1Kb0L9GL0S5000 0Y142660Y142610Y14265:LLbgggQL000000 017m8I7 0T7l8H7 0F0N0c50F0N0c10F0N0c60F0N0c2:60606060JL 061YF17061YF11061YF13061YF15:g2000W0W0W0WLrLrLrLL 3c4B8L63c4B8L33c4D8J63c4D8J3:LLLrLrLr0W0W0W0W00g2 0F0N7q10F0N7q50F0N7q20F0N7q6:JL60606060 067n8J7 010E8W5 0V0XFi6060A0Y6060A0Y2060A0Y5060A0Y1:08a90808RI 0E0m1J30E0m1J70E0n1I5:Y2000000LLLLL1 3d4O8l63d4O8l33d4d8W6:LLLLL1000000Y2 0F0G7l30F0G7l20F0G7l70F0G7l10F0G7l6:IY08080O08 0F4OC96 060A0I5 226CAK7226CAK6226CAK3:0aQ1 464d8l5101W2Y1101W2Y5101W2Y6:b203 0V0XFV10V0XFV7:G 01101W101101W5:02 3d4O8W63d4O8W3:40 030C0K5030C0K2030C0K6:21 1b6CAK71b6CAK61b6CAK3:00000KbgggQLL1 0Z152760Z152710Z15275:LLbgggQL000000 0T12Ez3 01068I7 0F0N0d50F0N0d10F0N0d60F0N0d2:60606060JL 070Y153070Y157070Z145070Z141:g2000W0W0W0WLrLrLrLL 3d4A8K63d4A8K33d4C8I63d4C8I3:LLLrLrLr0W0W0W0W00g2 02047l202047l302047l102047l702047l602047l5:RTa9A09A00009A0 067n8I7 0V0WFi60V0WFi3060A0Z2060A0Z5060A0Z6:009X0000RI 0F1YFF70F1YFF10F1YFF3:Y2000000LLLLL1 3c4P8k63c4P8k33c4c8X6:LLLLL1000000Y2 060A7n2060A7n5060A7n6060A7n1:lMG15K0 0F4PC96 0V1YEz10V1YEz7:g2 111X2Z6111X2Z1111X2Z5:bQ00 018E8k7
11 3c4P8X3 3cCOKv7 7l8HGW7 4ABvGY5 0YFVGY7 1YEzGY7 0YETGY7 1Y2aTS5 4B8IKB5 7k8GGY7 038HOG7 018IOG5 0E0M0W602040W5:XXXXX 060WGY3060WGY7:XXXXX 061YF17 061YVX7 3c4B8L33c4D8J3:XXXXXXXXXX 3cCUKh73cCUKj7:XXXXXXXXXX 0O7k8U7 067kOo7 0O7z8V5067n8J3:X 06G0OJ306G0OJ7:X 010E8W5 010EP25 0E0H0X7 0XFiGm7 0E0n1I3 0E1ZHJ7 3d4d8W3 3dCdL97 0V7l8V3 0F7lGm7 0F4OC95 7y8VGm5 4cCMH05 7CAIGW5 6CAKH07 1WESH07 1YCuJa3 4d8lKc5 8E8GGW7 010U0W7 0XFVGm7 011YVU1 01COMg3 3d4d8l3 48BtKc7 7l8GGW7 7k8HGY5 4BBvGZ5 030qGW7030iGW7030uGW7:6OW16O0 6CAKGZ7 0ZESGZ7 1Z2bTT5 4B8JKB5 028GOH7028GOH6:00m3 7l8GGY7 010O8U7 0106Oo7 0O0XFj30O0XFj7:XXXXX 0XFbGa70XFbGY7:XXXXX 070Z143 071ZH57 3d4A8K33d4C8I3:XXXXXXXXXX 3dCUKg73dCUKi7:XXXXXXXXXX 0M7l8V3 067lOp7 067n8I5067n8I3:X 06G1OJ306G1OJ7:X 0F0G0W7 0F0WGm7 0F1YFF3 0F1YVl3 3c4c8X3 3cCdL87 060A817060A816060A7n6:8X4I8X4 0E7kP37 0F818X3 7z8VGn5 4dCMH15 0VFVGW7 0V0W125 11ETH17 1Z2bTv5 4c8lKc5 7k8HH07 0U8HOG7 7l8HH07 01GUH07
```

At \(q=9,y=0\) the directions are \(1,128,382\). Their
nonzero sums \(1,128,129,382,383,510,511\) lie in \(E\).
The listed syndrome is five.

For each assigned row the seven nonzero sums translate the target
into \(E\), and no omitted frequency has its listed syndrome.
The direct table verification checks 303 charts assigned to
146 classes, covering all 3239 outside masks; no search premise
enters that check. The price-selected chart can still be chosen
as above, since the listed chart is always an eligible candidate.

## Exact finite suffix hulls

Let \(J_{p,v}\) be the integer group bill from the displayed
head plan. For a terminal suffix, \(b\) is the larger of its funded
probe and reply bills excluding root uploads. At other lengths in this tier
the certified bill is
\[
 b(n)=J_{p,v}+b(n-v2^p).
\]
The terminal selector respects this bound. A child is shorter
than \(2^p\). The root masks are charged once per query.

For \(H_p\) take the upper hull of terminal pairs with \(y<2^p\)
and each translated \(H_j+(w2^j,J_{j,w})\), for \(7\le j\le p-3\),
\(6\le w\le11\) and \((w+1)2^j\le2^p\).
The aligned intervals \([w2^j,(w+1)2^j)\) partition the remaining
lengths. Taking each translated upper hull first preserves the
hull of their union. Keep the largest ordinate at ties and scan
by length, removing nondecreasing slopes by cross-products.

For root \((p,v)\) it suffices to test its translated hull
vertices \((n,t)=(v2^p+x,J_{p,v}+u)\) for \((x,u)\in H_p\).
For \(\kappa=527/665\), the map \(n\mapsto n^\kappa\) is
concave. If both endpoints of a chord meet \(c n^\kappa/10^5\),
then its entire chord does, and all intermediate integer bills
lie below that chord. The least upward numerator \(c\) in
each row therefore satisfies
\[
 (10^5 t)^{665}\le c^{665} n^{527}
\]
for every translated hull vertex. These tests use exact integer
powers. The last column is the number of
vertices obtained after the slope comparisons. The table gives
all six upward coefficients at those vertices on denominator
\(10^5\).

The six coefficients use the base-62 generator alphabet.

| Level | 6 | 7 | 8 | 9 | 10 | 11 | Hull vertices |
|---:|---:|---:|---:|---:|---:|---:|---:|
|7|gzx|hoq|iau|jKN|k1S|kgN|4|
|8|jMn|kFZ|l5B|lru|mc0|nJj|7|
|9|jPf|kPO|lKs|mCd|n16|nmh|9|
|10|lmO|i3J|iA4|iVY|iy4|jXg|10|
|11|lwq|imp|ilt|j2g|jS9|jvV|11|
|12|lv1|k7b|k3n|kKK|kko|lFm|13|
|13|nIU|kwu|lbC|lx5|mOD|mua|14|
|14|ovg|iVT|j2P|jFG|jYv|jzP|14|
|15|m2S|hDl|hg0|hmc|i10|iNZ|17|
|16|kew|imc|ihp|jIw|jVk|jsG|18|
|17|mKJ|l18|ksj|l5w|lfV|m4x|19|
|18|nja|lgv|lVo|lju|mA3|mmK|21|
|19|oSM|kor|kcU|kld|l91|ld5|23|
|20|ny2|kqt|kiJ|kjx|l2c|lds|24|
|21|nkw|l6B|l84|l3R|lIk|ltp|25|
|22|o3d|mCl|meQ|mU0|mh3|nJc|26|
|23|pEJ|oOH|oHg|oTW|ogE|pMJ|26|
|24|rB3|mST|m5p|mfs|msX|nCt|28|
|25|pGK|lmt|lEG|ll7|lrb|m7H|28|
|26|oYV|meI|lrs|mLx|mMJ|mXP|30|
|27|ood|oDp|nEP|nik|neY|nn0|31|
|28|pc0|p6M|okL|oT9|odi|pIq|32|
|29|r8I|nUU|nw3|nrM|nwa|oHc|34|
|30|qfd|nyK|nfg|o8C|o6Y|oNd|35|
|31|qnQ|p3h|oOv|orL|ov9|p9J|36|
|32|rV4|qUe|prs|pyc|qAs|qMj|38|
|33|sby|qeK|qql|rHr|rwc|rUF|39|
|34|tVM|p1t|pUt|pNb|pxW|pkN|39|
|35|rxD|ovW|p6Y|p1F|pY7|owq|41|
|36|r1J|pWC|pdS|pZY|pyE|pC1|43|
|37|rMr|rAv|qyl|r3W|r9i|rSE|42|

The table prices the ordinary finite layouts, including their use as
suffixes. At an original width-six root with level \(p=33,34,35\)
and nonempty suffix, use the following override. Split off
\(2^p\) real six-bit words and retain the ordinary suffix at
length \(x<2^p\). Use generator \(p+167\) in its listed order,
with \(q=p,h=7,d=8\). The exact-power comparisons for these
roots replace their ordinary width-six price. At \(x=0\) retain
the ordinary head and its separate state. The maximum finite-root
coefficient is \(208533/10^5\).

Group the Walsh residues modulo 65 into successive blocks of 128.
If a value is absent, write flag zero, its seven-bit value, and all
128 six-bit ranks after removing that value from the alphabet.
If none is absent, some value below 64 occurs once since
\(2\cdot64+1>128\). Choose the least eligible value, write
flag one, its six-bit value and its seven-bit position, and encode
the 127 other ranks in order. In the zero-flag case choose the
least absent value. Both records occupy 776 bits. Skip the one
omitted slot when computing payload addresses and decode that slot
from its header. Within a group order the physical frequencies by a fixed linear
coordinate system with four quotient bits then three kernel bits
for \(u\mapsto\sum_{j<7}u_jC_j\), where \(C_j\) are the listed low
columns. Use the public inverse of this ordering for the Walsh
signs. For a full-rank mask with all seven low bits active, right
selection with zero syndrome is constant on every consecutive
eight-slot block. With flag one, read and send the flag, value and
four block bits first. If the block is selected, read and send the
remaining three position bits and omit the selected sentinel rank,
saving six bits. If the block is unselected, no selected rank falls
within it, so the block identifies which payload addresses skip the
sentinel. The client determines the same branch from the public
selection and the received block. Flag zero has eight metadata
bits. Thus the bill is eleven bits per group plus six per selected
slot. With any low mask bit inactive, send the complete usual
header and the selected ranks in physical address order.

The rank of the masked low columns is at most four, so the
full-rank zero-syndrome coset touches at most \(G=2^{p-11}\)
groups. The left always reads its full translated raw union.
The head probe and reply bills are therefore at most
\(6(L_0+2^{p-8})+14G\). For full-rank masks with all low bits
active the stronger bound uses \(11G\) instead. The deficient
branch uses the usual raw recovery.
The right excess is \(8\cdot 2^{p-7}\) and the left excess is zero.
The separate and aggregate floors leave more than 2048 spare bits.
Use \(p\) mask bits on each role for these original roots, with
the inherited low projections on the ordinary suffix.

At the following original width-ten roots with nonempty suffix,
use full-spectrum heads with \(q=p,w=h=10,d=8\) and
move columns selected by the low mask first, preserving each
part's order. These ten columns have rank six.

| Level | Generator | Low mask (decimal) | Probe and reply bill | Root cap / \(10^5\) |
|---:|---:|---:|---:|---:|
|33|78|1076929841|879521712|205453|
|35|91|135995669|2495618168|196850|
|36|97|25913749632|4356054616|198295|

In each 1024-slot group choose the first missing residue modulo
1025 and send its eleven-bit value, then ten-bit ranks of the
selected slots in physical order. Use syndrome zero for full rank
and raw recovery for deficient masks. The group count is at most
\(2^{p-12}\) by the low rank, so the total bill is
\(10(L_0+2^{p-8})+11\cdot2^{p-12}\). The right excess is
\(11\cdot2^{p-10}\), with zero left excess. Use the same old
suffix, the ordinary head at zero suffix, and \(p\) mask bits.

## Root atlas at levels 38 through 105

Enable the atlas at original root levels \(38,\ldots,104\),
and at level 105 when the original width is six through eight.
For an enabled root, use it at every suffix level \(p\ge38\).
At such a level take a single
\(q=p-1\) real head with \(w=2v\), using generator \(102+p-38\).
For width \(v=6,\ldots,11\) take the corresponding base-62
low mask below. Each base-62 pair indexes a mask in the first line. The final row covers widths six through eight.
Move its selected
columns first, then the rest, each in original order. Use this
one ranked stage with all fields and syndrome zero when full
rank. Recurse on the remaining \(x<2^p\) bits. Below level 38 use the finite selector. Other database roots use the original schedules.

```text
NOH Flsl 2Zpf FmBD 1xMxb 4YjZhF 2Q1Xc6p 2j3pXmq 2Q1XcIU 7G47Ikc 2Ua1PvJ duZIq 2HiZ 1qgzX CP8mjDM 8yLfT ft8N 2IFb ftIF WEb4Uy zAqd 1AEp3v 143 6ON B6Lf 9Nm0hOt mhSE2Ce zV94B Iqzyym 6hZ9 9ywL6jA mhGwaMC qLa7b 4GF 2Kul 3e6pOZM x4RWMUM 5SE9f X1 2G7T 1ZUt 53iKDj 6KxbAJC G12kXDS 2w6JxjwKR 4skhX 4f2qpw 7SR 2atj 2o6cZ 4ucBSx 3ZuHUXn 4rm6p 3tB6RWYJ 1MB5 54oGRHUF 2fh1 L2Ex 27ZMMx GBZ5x9 7XmJ MZOQB 2kUJ Tpn 1haq7D P9wJr 2I0VuJ D7p6mF 17No371 XdIF DwmUSJ 2P5G1xW 5GbG6D AMr4aYz TDyh ULEt 2DSth9 2DcnSJ 5H7n SSvkN eqiLmh 71eGN 11f9kF Led5Lj 31Ff0Z 7Ua7 6Jwopz 9grWZt11 67TsUR U23j 7ZMsx A7Wyr9 Wf5b QM1v kzlP 68TpH 1BWRz 2w5KO7Ml 1u9YUR 11pz2t 1hY7D KzZn 7ehj Q771 O8Zb 27woJ 1G3l1 pTvzD GSnn LprSyeF 1gU3D 8n1z 1xDX9b GUOt Xf0oR 3953Wh qmr9 15H0cZ 5TEX79 6Lf6l mY2fP 4rzn2Q3 1Dhnoh5 2VAdzz MQC5Bb5 ZkvHKh 2mnwr9
000102030405
000602030407
00080903040A
0B0C0D0E040F
0G0H0I0J0K0L
0M0N0O0P0Q0R
0S0N0T0U0V0W
0M0X0Y0Z0a0b
0M0X0Y0Z0a0b
0M0X0Y0Z0a0b
0M0X0Y0Z0a0b
0c0d0e0f0g0h
0c0d0e0f0g0h
0c0d0Y0f0g0i
0c0d0j0k0g0i
0c0l0m0n0o0p
0c0l0m0n0o0p
0c0l0m0q0o0r
0c0l0s0q0o0t
0c0l0m0q0o0t
0c0d0u0v0w0x
0c0l0m0y0w0x
0c0l0m0z0w0x
0c0l0m100w0x
0c0d0u0z0w0x
0c0C11121314
0c0C11121314
0c0c11121516
0c0c11171819
0c0c110y1A1B
0c0c1C1D1E1F
0c0c1G1D1E1F
0c0c1G1H1E1I
0c0c0c1H1E1I
0c0c1J1K1L1M
0c0c1J1H1E1M
0c0c1J1H1E1M
0c0c1J1N1O1P
0c0c1G1N1O1Q
0c0c0c1R1S1T
0c0c1J1U1V1T
0c0c1J1W1X1T
0c0c1J1Y1X1Z
0c0c1a1U1b1c
0c0c1d1e1f1c
0c0c1d1g1V1c
0c0c1d1e1V1h
0c0c1d1g1i1j
0c0c0c1e1k1l
0c0c0c1e1i1l
0c0c0c1e1i1h
0c0c0c1e1i1m
0c0c0c1e1i1h
0c0c0c0c1n1o
0c0c0c0c1p1o
0c0c0c0c1n1q
0c0c0c0c1k1r
0c0c0c0c1n1s
0c0c0c1t1t1u
0c0c0c1t1t1u
0c0c0c0c1v1u
0c0c0c0c1w1x
0c0c0c1y1y1y
0c0c0c1y1y1y
0c0c0c0c1z20
0c0c0c0c1z21
0c0c0c0c2221
0c0c0c
```

For generator rank \(d\), low height \(h\) and its rank \(a\), the coset of
\(K=2^{q-d}\) slots meets at most \(G=2^{q-d-h+a}\) low
blocks by the syndrome restriction rank. Read and return each
selected rank or widened slot and its group's \(h\)-bit label
in address order. The probe and reply head bill is
\(J=w(L+K)+(h+1)G\), where \(L\) is the listed raw allowance.
The right adds \((h+1)2^{q-h}\) bits. The left is raw.
The floors leave at least four, four and eight spare bits.
Use \(p_{\rm root}-1\) bits per mask and the low \(q\) bits at each head.

Starting at level 96, if \(h<w\) and \(2^{h-a}\ge w+1\),
use this shorter label codec. Its fixed stride is \(w2^h+h\).
Store an \(h\)-bit header naming the first absent value among
0 through \(2^h-2\), followed by \(w\)-bit ranks in all slots.
If all those candidates occur, use header \(2^h-1\). There is at
most one outside residue. Store the slots in \(h\) bits each,
using \(2^h-1\) for the outside slot, and store its residue in a
fixed \(w+1\)-bit field after the short array. Pad the stride.
Read that field only when an escape is selected. Each touched
coset group contains at least \(2^{h-a}\) selected slots,
so the one-bit savings per selected slot pay for that field.
The group probe and reply bill is \(h\) plus \(w\) per selected
slot even in the escape format. Substitute \(h\) for \(h+1\)
in both the group charge and the right excess.

At the original width-six root of level 32 with nonempty suffix,
use the same short codec at \(q=31,w=12,h=11,d=7\).
Move the eleven columns in decimal mask 1393311798 first in
generator 71. Their rank is five, so each touched group has
at least 64 selected slots. The right excess is \(11\cdot 2^{20}\)
and the head bill is 328705568 for both probes and replies.
Keep 31-bit masks and the ordinary suffix. At zero suffix keep the
ordinary head. The full cap is 2.05526.

Treat the new levels as finite in the hull recursion. Exact caps in base 62: xHR 10kR 15dx 12t5 12qR 14TD 16sO 1BAc 1Fum 1NLW 1WmR 1B7A 1EvK 1LiI 1Sin 19zc 1CS1 1HUH 1MqR 1Syy 1D45 1Ezp 1K09 1PPm 1Vku 1FOJ 1HGi 1MU0 1S7s 1Yh3 1HaR 1JlV 1P9V 1Uq7 1Htw 1IYX 1M3p 1Q14 1VgQ 1JQI 1JzQ 1NwI 1SGb 1YA2 1LAs 1Lx0 1Q5v 1UeC 1Mbb 1LmU 1OCN 1RC8 1W1E 1Oko 1NjA 1QJl 1TTn 1YwN 1Qh1 1PmC 1ST5 1VoS 1THN 1Qox 1RQu 1TO5 1XBq 1ZNA

in units of \(10^{-5}n^\theta\) for probes and replies,
plus \(2(p_{\rm root}-1)\) upload bits.
