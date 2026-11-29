# Exact rank-tier witnesses

The layouts are in analytic-six-width.md. A head token b/d/L0
uses the punctured-flat table below. A token @s uses row s
of finite-generators.md and the nested rank codec. Other tokens
r/d/L0 use the specified check and conditional cardinality
bound with the single-stage codec. Charge w times L0 plus the
coset bill and round the sum down to obtain J.

| $p$ | $v$ | Heads in layout order |
|---:|---:|:---|
|7|6|b/2/8|
|7|7|b/2/8|
|7|8|b/2/8|
|7|9|b/2/8|
|7|10|b/2/8|
|7|11|b/2/8|
|8|6|b/2/12|
|8|7|b/2/12|
|8|8|b/2/12|
|8|9|b/2/12|
|8|10|b/2/12|
|8|11|b/2/12|
|9|6|b/3/46|
|9|7|b/3/46|
|9|8|b/3/46|
|9|9|b/3/46|
|9|10|b/3/46|
|9|11|b/3/46|
|10|6|b/3/75|
|10|7|b/3/111|
|10|8|b/3/111|
|10|9|b/3/111|
|10|10|b/3/111|
|10|11|b/3/111|
|11|6|b/3/111|
|11|7|b/3/159|
|11|8|b/3/159|
|11|9|b/3/159|
|11|10|b/3/159|
|11|11|b/3/159|
|12|6|b/3/159|
|12|7|@13|
|12|8|@14|
|12|9|@15|
|12|10|@16|
|12|11|@16|
|13|6|@16|
|13|7|@17|
|13|8|@17|
|13|9|@18|
|13|10|@18|
|13|11|@18|
|14|6|@18|
|14|7|@19|
|14|8|@19|
|14|9|@20|
|14|10|@20|
|14|11|@20|
|15|6|@20|
|15|7|@21|
|15|8|@21|
|15|9|@22|
|15|10|@22|
|15|11|@22|
|16|6|@22|
|16|7|@23|
|16|8|@23|
|16|9|@24|
|16|10|@24|
|16|11|@24|
|17|6|@24|
|17|7|@25|
|17|8|@25|
|17|9|@26|
|17|10|@26|
|17|11|@26|
|18|6|@26|
|18|7|@27|
|18|8|@28|
|18|9|@29|
|18|10|@29|
|18|11|@29|
|19|6|@29|
|19|7|@30|
|19|8|@31|
|19|9|@32|
|19|10|@32|
|19|11|@32|
|20|6|@32|
|20|7|@33|
|20|8|@34|
|20|9|@35|
|20|10|@35|
|20|11|@35|
|21|6|@35|
|21|7|@36|
|21|8|@37|
|21|9|@38|
|21|10|@38|
|21|11|@38|
|22|6|@38|
|22|7|@39|
|22|8|@40|
|22|9|@41|
|22|10|@41|
|22|11|@41|
|23|6|@41|
|23|7|@42|
|23|8|@43|
|23|9|@44|
|23|10|@44|
|23|11|@44|
|24|6|@44|
|24|7|@45|
|24|8|@46|
|24|9|@46|
|24|10|@46|
|24|11|@46|
|25|6|@46|
|25|7|@47|
|25|8|@48|
|25|9|@48|
|25|10|@48|
|25|11|@48|
|26|6|@48|
|26|7|@49|
|26|8|@50|
|26|9|@50|
|26|10|@50|
|26|11|@50|
|27|6|@50|
|27|7|@51|
|27|8|@52|
|27|9|@52|
|27|10|@52|
|27|11|@52|
|28|6|@52|
|28|7|@53|
|28|8|@54|
|28|9|@55|
|28|10|@55|
|28|11|@56|
|29|6|@57|
|29|7|@58|
|29|8|@59|
|29|9|@60|
|29|10|@61|
|29|11|@61|
|30|6|@61|
|30|7|@62|
|30|8|@63|
|30|9|@64|
|30|10|@65|
|30|11|@65|
|31|6|@66|
|31|7|@67|
|31|8|@68|
|31|9|@69|
|31|10|@70|
|31|11|@70|
|32|6|@71|
|32|7|@72|
|32|8|@73|
|32|9|@74|
|32|10|@75|
|32|11|@75|
|33|6|@76|
|33|7|@77|
|33|8|@78|
|33|9|@79|
|33|10|@79|
|33|11|@80|
|34|6|@81|
|34|7|@82|
|34|8|@83|
|34|9|@84|
|34|10|@84|
|34|11|@85|
|35|6|@86|
|35|7|@87|
|35|8|@88|
|35|9|@89|
|35|10|@89|
|35|11|@90|
|36|6|@91|
|36|7|@92|
|36|8|@93|
|36|9|@94|
|36|10|@95|
|36|11|@96|
|37|6|@97|
|37|7|@98|
|37|8|@99|
|37|9|@100|
|37|10|@101|
|37|11|@102|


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
|36|203813|198040|198490|198248|199778|196789|43|
|37|205149|204409|203655|203950|204334|205482|42|

Only level 34 at width 6 exceeds \(213363/10^5\) on this
grid. That head alone leaves more than 2048 bits beyond its
own length in each role budget and twice its length in the sum
budget. Every other head meets its three rates. Thus every
terminal alternative fits: its aggregate state is below 2048.
Regenerate the hull for this root with the actual four-pass
terminal bills. On its 38 vertices, with root length \(n\)
and bill \(J\), verify
\[
 2\ln 2\,\ln(J/c)<\ln 3\,\ln n,\qquad c=213363291288/10^{11}.
\]
Scale each logarithm by powers of two to arguments in \([1,2]\).
For \(z=(x-1)/(x+1)\), sum \(2z^{2j+1}/(2j+1)\) for
\(0\le j<32\) and bound the tail by \(2z^{65}/(65(1-z^2))\).
Use the upper bound on the left and lower on the right.
Concavity extends \(c n^\theta\) over the hull, giving the
finite probe and reply cap.

In the first band \(768\le n<896\), the completed state
and price comparisons give coefficient \(165289/100000\)
for probes and reply bits, attained on the integer grid at
length 895 with probe bill 361.

## Root atlas at levels 38 through 82

Enable the atlas at original root levels \(38,\ldots,81\),
and at level 82 when the original width is six.
For an enabled root, use it at every suffix level \(p\ge38\).
At such a level take a single
\(q=p-1\) real head with \(w=2v\), using generator \(102+p-38\).
For width \(v=6,\ldots,11\) take the corresponding base-62
low mask below. Each base-62 pair indexes a mask in the first line. The final row has only the one enabled width.
Move its selected
columns first, then the rest, each in original order. Use this
one ranked stage with all fields and syndrome zero when full
rank. Recurse on the remaining \(x<2^p\) bits. Below level 38 use the finite selector. Other database roots use the original schedules.

```text
NOH Flsl 2Zpf FmBD 1xMxb 4YjZhF 2Q1Xc6p 2j3pXmq 2Q1XcIU 7G47Ikc 2Ua1PvJ duZIq 2HiZ 1qgzX CP8mjDM 8yLfT ft8N 2IFb ftIF WEb4Uy zAqd 1AEp3v 143 6ON B6Lf 9Nm0hOt mhSE2Ce zV94B Iqzyym 6hZ9 9ywL6jA mhGwaMC qLa7b 4GF 2Kul 3e6pOZM x4RWMUM 5SE9f X1 2G7T 1ZUt 53iKDj 6KxbAJC G12kXDS 2w6JxjwKR 4skhX 4f2qpw 7SR 2atj 2o6cZ 4ucBSx 3ZuHUXn 4rm6p 3tB6RWYJ 1MB5 54oGRHUF 2fh1 L2Ex 27ZMMx GBZ5x9 7XmJ MZOQB 2kUJ Tpn 1haq7D P9wJr 2I0VuJ D7p6mF 17No371 XdIF DwmUSJ 2P5G1xW 5GbG6D AMr4aYz TDyh ULEt 2DSth9 2DcnSJ 5H7n SSvkN eqiLmh 71eGN 11f9kF Led5Lj 31Ff0Z 7Ua7 6Jwopz 9grWZt11 67TsUR U23j 7ZMsx A7Wyr9 Wf5b QM1v kzlP 68TpH 1BWRz 2w5KO7Ml 1u9YUR 11pz2t 1hY7D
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
0c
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

Treat the new levels as finite in the hull recursion. The exact tests give \(227877,241207,260025,249431,249267,255515,264764,281270,299508,328074,364339,281056,295698,321798,348737,276744,286193,305553,326147,349740,288553,295977,315217,336026,360400,297495,304712,324756,346448,371693,305935,314309,335017,356879,307144,309661,323133,338338,360122,312994,315172,330354,346989,369646,376097\)
in units of \(10^{-5}n^\theta\) for probes and replies,
plus \(2(p_{\rm root}-1)\) upload bits.
