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
Each witness token contains the index in one base-62 digit and the
three direction masks in two digits each.

| Cube bits | Blocks | Raw classes | Witnesses |
|---:|:---|:---|:---|
|8|2,6|1,4,6,7,8,13,14,19,20|0010244 20m1I2K 30O0K40 5212245 90C0B45 A0O0K41 B012133 C202245 F030243 G0C0B47 H0Z1527 I032234|
|9|2,7|1,6,8,9,14,15,21,22,23|001048A 20D088F 30O0K8B 415274B 5212245 78D8E89 A0C098E B0O0K8A C14264A D024569 G02078B H06058F I0E0B8C J1Y2a4e K122448|
|10|1,4,5|0,2,5,6,7,12,25,28,29,30,34,35,37,40,48,54,55,59|10V0WFV 33c4B8J 4017k8k 8021YEz 90Y1426 A017m8I B0T0XFV D0F0N0c E060Y14 F3c4B8L G0F0N7q H060ZFX I010E0m J060A0Y K0E0m1J L3d4O8l M0F0G7l N0F0mFl O010UG0 Q226CAK R101W2Y V0V0XFV W010Y14 X3d4A8I a030C0K c1b6CAK d0Z1527 f0T0WFV g01060Y h0F0N0d i070Y15 j3d4A8K k02047l l060YFX n060A0Z o0F0m1I p3c4P8k q060A7n r0F0nFl u0V1YEz v111X2Z w018E8k|

For \(q=11\), the high bit splits \(E\) into raw sections \(A,B\)
on the remaining bits. Use their class lists in the same \(1,4,5\)
blocks.

| Section | Classes |
|---:|:---|
|0|0,1,2,5,6,7,11,12,24,25,28,29,30,35,37,40,48,54,55|
|1|0,1,2,4,5,12,29,30,34,35,41,48|

For an outside representative \((0,y)\), choose the least increasing
triple of directions from \(y+A\) of rank three with all seven nonzero
translates in \(A\). For \((1,y)\), choose the least increasing
\(a,b,c\in B\) summing to \(y\) for which some \(z\in A\) has its
whole translate of \(\operatorname{span}(a+y,b+y)\) in \(A\).
Use the least such \(z\). The directions are
\((0,a+y),(0,b+y),(1,y+z)\). The three noncentral upper points
are \(a,b,c\) and the four lower points are \(z+\operatorname{span}(a+y,b+y)\).
The exact replay checks existence for every outside representative.
Permute within the three low blocks to transport a chart. The
searches have fixed finite bounds from the section sizes.

Use the fixed lists below for all chart widths.
At \(d=2\), take the first increasing raw triple summing
to the outside mask with an eligible syndrome. At \(d=3\),
use the transported directions.

| Cube bits | Omitted frequencies |
|---:|:---|
|6|0,33,35,55|
|7|0,4,14,46,80,116|
|8|0,11,12,18,19,20,21,23,24,36,38,39,40,72,91,107,108,110,150,154,155,203,210,230,232,234,237,249,250,251|
|9|0,17,65,89,113,125,129,130,144,153,154,209,216,249,250,253,257,258,259,261,293,295,325,337,353,357,365,373,377,381,509|
|10|0,128,192,223,224,230,254,255,256,512,704,766,768,770,774,776,784,786,790,794,796,798,800,832,894,896,992|
|11|0,6,10,12,512,1024,1028,1030,1034,1036,1040,1044,1052,1054,1056,1088,1152,1248,1280,1536,1728,1792,1920,1984,2015,2016,2047|

Role zero returns the raw words at \(x+E\). For a right mask
\(y\in E\), role one returns the empty string and the client
reads the target word in the raw reply. For \(d=2\) otherwise,
the two directions from the selected triple \(a,b,c\) are
\(a+y,b+y\). For \(d=3\) otherwise, use
the directions of its representative, permuted within each
block so the representative's ones match the ones of \(y\),
using increasing order within ones and zeros. This preserves
\(E\). Each chosen flat has dimension \(d\), and all its
noncentral offsets lie in \(E\). The usual Walsh correction
uses those directions and its known raw terms.

Set \(h=\min(w,q)\), \(K=2^{q-d}\), and \(B=2^{q-h}\).
Choose the least syndrome minimizing widened occupancy
among cosets avoiding the omissions. Let \(e\) be the list
size and \(m\) the number of its frequencies with low \(h\)
bits zero. The replay checks a syndrome with at most
\(\lfloor K/2^h\rfloor\) widened reads for every outside mask
at each chart width. Index retained fields by subtracting omitted
predecessors in that array. Choose labels using the original
blocks.
Read and send touched block labels and selected residues in
public order. The probe and reply bill is at most
\(w(L_0+K)+hB+\lfloor K/2^h\rfloor\).
The spectral state excess over \(w2^q\) is \((h+1)B-we-m\).
All public maps and recovery loops have bounded finite work.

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

For each \(p\) compute the upper convex hull \(H_p\) of the
integer pairs \((y,b(y))\) with \(0\le y<2^p\). Include the
terminal pairs up to the earlier of 767 and \(2^p-1\).
For each possible child level \(j\) with \(7\le j\le p-3\)
and each width \(w\) with \(6\le w\le11\) and
\((w+1)2^j\le2^p\), include the translated hull points
\[
 (w2^j+x,\ J_{j,w}+u),\qquad (x,u)\in H_j.
\]
The interval \([w2^j,(w+1)2^j)\) is either wholly present or
wholly absent because \(2^p\) is divisible by \(2^j\).
Every nonterminal pair therefore belongs to one of these translated
sets of integer points. Replacing each set by its upper hull
does not change the upper hull of the union. Sort by increasing
first coordinate, retaining the largest second coordinate at
ties. Scan these points and drop a current last point whenever
its incoming slope is no larger than its outgoing slope.
This can be checked by integer cross-products. Repeat the drop
until slopes strictly decrease, then append the next point.
The surviving vertices of \(H_p\) are actual integer occurrences.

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
|10|183668|169421|169760|171092|172860|175068|10|
|11|184316|172254|172147|173146|174725|176545|11|
|12|184203|177295|177059|178084|179726|181991|13|
|13|189983|180476|182974|184331|186778|189135|14|
|14|196967|171087|173129|173926|176028|178074|14|
|15|186039|166145|167896|168306|170208|172072|17|
|16|181045|172233|174006|174223|176192|178121|19|
|17|187837|180944|182803|181208|183400|185533|20|
|18|192302|183567|182856|183713|186104|188411|22|
|19|195242|180251|179460|180006|182339|184592|24|
|20|193431|180143|179608|179707|181893|184019|25|
|21|192791|181245|181324|180981|183102|185174|26|
|22|194120|185472|187172|186513|188702|190837|27|
|23|198906|193916|193488|194207|196585|198896|28|
|24|206687|186512|185103|187306|189480|191607|30|
|25|199903|183893|181653|183661|185652|187615|30|
|26|197249|187051|184045|185907|187780|189634|32|
|27|199104|193409|189567|191421|193300|195167|33|
|28|202763|196876|195470|194372|196651|197527|34|
|29|204804|190748|192388|192016|192281|194548|35|
|30|203422|192163|191001|192764|192658|194860|37|
|31|203044|196355|193820|195576|195807|198006|37|
|32|205658|201788|199384|199802|200562|202836|38|
|33|210116|202555|203311|204978|207495|205727|39|
|34|213377|196168|197965|197511|199738|198922|39|
|35|207403|195766|196450|196129|198160|195848|41|
|36|203816|198042|198492|198452|200186|196790|43|
|37|205149|204409|203655|204674|205829|205482|43|

Only level 34 at width 6 exceeds \(213376/10^5\) on this
grid. That head alone leaves more than 2048 bits beyond its
own length in each role budget and twice its length in the sum
budget. Every other head meets its three rates. Thus every
terminal alternative fits: its aggregate state is below 2048.
Regenerate the hull for this root with the actual four-pass
terminal bills. On its 37 vertices, with root length \(n\)
and bill \(J\), verify
\[
 2\ln 2\,\ln(J/c)<\ln 3\,\ln n,\qquad c=213376466395/10^{11}.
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
