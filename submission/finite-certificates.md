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

| Level | 6 | 7 | 8 | 9 | 10 | 11 | Hull vertices |
|---:|---:|---:|---:|---:|---:|---:|---:|
|7|165289|168444|171424|174243|176914|179451|4|
|8|174393|177789|180989|184010|186868|189579|7|
|9|174571|178398|181962|185295|188424|191375|9|
|10|183668|169341|169760|171092|172860|175068|10|
|11|184316|172163|172105|173146|174725|176545|11|
|12|184203|177295|177059|178084|179726|181646|13|
|13|189502|180476|182974|184331|186013|188020|14|
|14|195776|171087|173129|173926|175145|176787|14|
|15|184664|166145|167896|168306|169198|170597|17|
|16|179362|172150|171853|174154|174948|176344|18|
|17|185771|180738|180217|181036|183241|184819|19|
|18|191182|183329|182640|183514|185135|187508|21|
|19|193958|179977|179210|179777|181227|183091|23|
|20|192078|180103|179571|179673|180830|183140|24|
|21|191266|181051|181168|180881|181830|184129|25|
|22|192425|185303|187018|186372|187181|189572|26|
|23|196931|193705|193296|194030|194818|197427|26|
|24|204417|186277|184873|187108|187893|189155|28|
|25|197056|183699|181552|183589|183991|184963|28|
|26|194339|187010|184008|185873|185895|186583|30|
|27|195339|193057|189249|191130|190870|191394|31|
|28|198400|196438|195073|194007|194662|197212|32|
|29|204246|190246|191955|191664|191988|193292|34|
|30|202469|192096|190940|192708|192606|193665|35|
|31|202952|196273|193745|195507|195743|196621|36|
|32|205658|201788|199384|199802|200562|201297|38|
|33|209930|202388|203159|204839|207366|205607|39|
|34|213364|196161|197959|197507|199734|198919|39|
|35|207403|195766|196450|196121|198159|195848|41|
|36|203813|198040|198490|198450|200184|196789|43|
|37|205149|204409|203655|204674|205829|205482|42|

The table prices the ordinary finite layouts, including their use as
suffixes. At an original width-six root with level \(p=33,34,35\)
and nonempty suffix, use the following override. Split off
\(2^p\) real six-bit words and retain the ordinary suffix at
length \(x<2^p\). Use generator \(p+167\) in its listed order,
with \(q=p,h=7,d=8\). The exact-power comparisons for these
roots replace their ordinary width-six price. At \(x=0\) retain
the ordinary head and its separate state. At level 33 use this head below half a suffix interval, as specified
by the remainder switches. The maximum finite-root
coefficient is \(205695/10^5\).

Group the Walsh residues modulo 65 into successive blocks of 128.
If a value is absent, write flag zero, its seven-bit value, and all
128 six-bit ranks after removing that value from the alphabet.
Otherwise some value below 64 occurs exactly once: if all 64
occurred at least twice, the additional occurrence of 64 would
give at least 129 slots. Choose the least eligible value, write
flag one, its six-bit value and its seven-bit position, and encode
the 127 other ranks in order. In the zero-flag case choose the
least absent value. Both records occupy 776 bits. Skip the one
omitted slot when computing payload addresses and decode that slot
from its header. A touched group sends the header followed by the
selected ranks in public address order, omitting any selected
sentinel. Reading and sending the group costs at most 14 header
bits plus six per selected slot.

For a full-rank mask use the zero-syndrome coset. The low columns
have rank four, so there are at most \(2^{p-8-3}\) touched groups:
the projection's kernel contains at least eight low-only solutions.
In the deficient branch use the usual raw recovery. The head probe
and reply bills are at most \(6(L_0+2^{p-8})+14\cdot2^{p-11}\).
The right excess is \(8\cdot 2^{p-7}\) and the left excess is zero.
The separate and aggregate floors leave more than 2048 spare bits.
Use \(p\) mask bits on each role for these original roots, with
the inherited low projections on the ordinary suffix.


## Shorter wide-field root heads

At the following original width-ten roots with nonempty suffix,
use full-spectrum heads with \(q=p,w=h=10,d=8\) and
move columns selected by the low mask first, preserving each
part's order. Their rank is six, or five at level 37.

| Level | Generator | Low mask (decimal) | Probe and reply bill | Root cap / \(10^5\) |
|---:|---:|---:|---:|---:|
|33|78|1076929841|879521712|205453|
|35|91|135995669|2495618168|196850|
|36|97|25913749632|4356054616|198295|
|37|203|1023|7860374916|205695|

In each 1024-slot group choose the first missing residue modulo
1025 and send its eleven-bit value, then ten-bit ranks of the
selected slots in physical order. Use syndrome zero for full rank
and raw recovery for deficient masks. The group count is at most \(G=2^{p-18+a}\) for low rank \(a\). The total bill is
\(10(L_0+2^{p-8})+11G\). The right excess is
\(11\cdot2^{p-10}\), with zero left excess. Use the same old
suffix, the ordinary head at zero suffix, and \(p\) mask bits.

For the width-twelve head below, use the short label codec. Its fixed stride is \(w2^h+h\).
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

At original width-six level 32 below the remainder switch and with nonempty suffix,
use the same short codec at \(q=31,w=12,h=11,d=7\).
Move the eleven columns in decimal mask 1393311798 first in
generator 71. Their rank is five, so each touched group has
at least 64 selected slots. The right excess is \(11\cdot 2^{20}\)
and the head bill is 328705568 for both probes and replies.
Use the old 31-bit mask width and ordinary suffix and use the
ordinary head when the suffix is empty. The full cap is 2.05526.

## Width-six remainder switches at levels 32 and 33

At these original roots put \(M=2^p\) and \(n=6M+x\). For
\(0<x<M/2\) use the stated width-twelve or six-bit head.
At \(x=0\) continue to use the ordinary head. From \(x=M/2\)
use one width-thirteen head at \(q=p-1,d=7\) and the ordinary
suffix at \(x-M/2\). If the state gate below passes, use one
padded width-fourteen head and fill trailing bits to \(7M\).

| Level | Generator | Decimal low mask | Width 13 bill | Width 14 bill | Root cap / \(10^5\) |
|---:|---:|---:|---:|---:|---:|
|32|71|1393311798|355857400|383009232|200123|
|33|76|1023419049|633290376|681561392|205660|

These heads use eleven low columns of rank five, so at least 64
slots are selected per touched group. Use the same short-label
codec with a fixed stride. It adds \(E=11\cdot2^{p-12}\) bits on
the right. The state gate begins at
\(n_0=\lceil(7M+E)/(1+\min(r_R,r_A))\rceil\).
In the padded case the entire right head fits both floors and
the left stores genuine bits. Its raw answers restore any known
zeros. The remainder is empty. Both heads use syndrome zero
at full rank and raw recovery otherwise. Use the inherited
mask widths, 31 at level 32 and 33 at level 33.

The exact replay clips the earlier suffix hull at \(M/2-1\) and
the width-thirteen hull at \(n_0-6M-M/2-1\). It checks the fixed
padded bill at \(n_0\). These selectors apply at the original roots.
