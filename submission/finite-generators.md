# Fixed generators for the finite rank tier

Entry \(@s\) selects generator row \(s\). Each column is one
base-62 digit for \(d\le5\), two otherwise, in increasing physical
coordinate order. The two offset counts are base 62. The integer column uses the lowest parameter
bit first. The first \(h\) columns have rank \(h-r\); their
orthogonal check space has rank \(r\). A column permutation
preserves raw counts and may change the primary or suffix rank.
Setup uses the listed columns. The client and raw server enumerate
and sort the distinct raw offsets from this same generator.

## Counting distinct offsets

For a parameter subspace \(V\le\mathbb F_2^d\), let \(j(V)\) be the
number of generator columns orthogonal to \(V\). A raw offset mask
selects an arbitrary subset of these columns if its parameter
annihilator contains \(V\), so there are \(2^{j(V)}\) such masks.
The failure set of masks whose annihilator has positive dimension
therefore has exact cardinality
\[
 L_0=\sum_{\substack{V\le\mathbb F_2^d\\s=\dim V>0}}
       (-1)^{s+1}2^{s(s-1)/2}\,2^{j(V)}.
\]
For an annihilator of dimension \(k\), the Gaussian binomial
identity \(\sum_s {k\brack s}_2(-1)^s2^{s(s-1)/2}
=\prod_{i=0}^{k-1}(1-2^i)\) gives the indicator of \(k=0\).
Thus the positive-dimensional sum counts deficiency once.
Enumerate subspaces by reduced echelon bases, filling only
nonpivot positions to the right of each pivot. Subtract the
weight of the OR of their codewords from \(q\) to get \(j(V)\).
The repeated count is \(\sum_{a\ne0}2^{q-\mathrm{wt}(c(a))}\).
Every row has \(L_0<2^q\), hence a full-rank mask; \(q\le37,d\le8\).

| ID | Cube dimension | Low height | Check rank | Generator dimension | Distinct offsets | Repeated offsets | Generator columns |
|---:|---:|---:|---:|---:|---:|---:|:---|
|13|12|7|4|3|3k|4O|357113562442|
|14|12|8|5|3|3k|4O|253713154626|
|15|12|9|6|3|3k|4O|245371315626|
|16|12|10|7|3|3k|4O|246532713156|
|17|13|7|4|4|DM|I4|3571624C8EB9F|
|18|13|9|5|4|DM|I4|97AF12C483E56|
|19|14|7|4|4|IK|Nk|3571624DA9CB8E|
|20|14|9|5|4|IK|Nk|97AF12C4856D3B|
|21|15|7|4|4|Om|Uy|35716248ABE9FCD|
|22|15|9|5|4|Om|Uy|97AF12C48D56EB3|
|23|16|7|4|4|bg|jQ|35716249BDACCE8F|
|24|16|9|5|4|bg|jQ|97AF13BD52C48E6A|
|25|17|7|4|4|uW|144|35716241C6DABE8F9|
|26|17|9|6|4|uW|144|97A44D3DEF12C8B65|
|27|18|7|3|5|3Ge|4GK|BD1E248INHK53ORTU7|
|28|18|8|4|5|3Ge|4GK|7BD1E2483NTHKRFIOU|
|29|18|9|5|5|3Ge|4GK|7AF28HKPS91C4IQJNV|
|30|19|7|4|5|584|6OW|3571624SEOAVD9JKRNG|
|31|19|8|4|5|4tY|680|7DE4HRIOB128AMLNKTU|
|32|19|9|5|5|4tY|680|7FC48ROGJ9A123TLMUS|
|33|20|7|4|5|7WS|93o|3571624NCAH9OUJEQ8SL|
|34|20|8|4|5|79i|8f2|7BD1E248OKTH53IRGUAN|
|35|20|9|5|5|79i|8f2|97AF12C48GUB5TLMOJRH|
|36|21|7|4|5|AgO|CWm|3571624N9CHOFAVSQK8IP|
|37|21|8|4|5|ABQ|Bzk|7BD1E2486NF3IRTHQUKGO|
|38|21|9|5|5|ABQ|Bzk|97AF12C483RTOU5MGJLVH|
|39|22|7|4|5|EsS|H44|3571624FLEVKURPAO9I8JG|
|40|22|8|4|5|EVi|GfI|7BD1E248AI6RU3NHGOSKTL|
|41|22|9|5|5|EVi|GfI|97AF12C48HKD3SPI6NTMJO|
|42|23|7|4|5|L8m|Nk0|35716248CMQIUTPDAE9GHLV|
|43|23|8|4|6|tKd|16KP|070B0D010E0204080G0Q0M0u100q0o0W0b0c0i0L0V0P0l|
|44|23|9|5|5|K0c|MXg|97AF12C48KDSVHQPINEBMGL|
|45|24|7|3|6|1G5r|1Vlh|0D0104080G0P0L0B0E020Q0J070M0a0j0k0v0e0w0h0r0p0X|
|46|24|8|4|6|1G5r|1Vlh|0B0D0E080G0L0M0J07040V0d0a0S110y01020k0X0h0v0p0r|
|47|25|7|3|6|1lqV|24fJ|0B0102080R0H0I0h0u0x0n0X0e0Y0D0E040a070t0K0q0N100k|
|48|25|8|4|6|1lqV|24fJ|070B0D010E0204080W0U0R0I0i0N0f0b0H0T0l0c110m0r0w0s|
|49|26|7|3|6|2UNX|2qsj|0B0D0E080S0Q0P0Z0b0t0o0q0n0c0102040f0G0l0J0M0L0u070x|
|50|26|8|4|6|2UNX|2qsj|070B0D010E0204080l0V0f0L0J0Z0P0b0M0u0G0Q0W0t0z0c0n0q|
|51|27|7|3|6|3SaB|3tLd|0B0102080J0G0P0w0m0p0X0Y0e0h0D0E040M0V0L0S0r0s07110j0k|
|52|27|8|4|6|3SaB|3tLd|070B0D010E0204080V0S0J0P0M0G0Q0L0X0m0y0s0k0d0j0e0a0v0Y|
|53|28|7|3|7|Dunk|GnFQ|0B0D010E0204081d0Y151x0e1K0o1u1b1X0M0V1C1c0P0j0u1H10221Q|
|54|28|8|3|7|DGJk|G0Ia|0N010Q020S04080G1Z1J0P0z1x1e1n0c0W0f0o140i1q1P0l1S1s171E|
|55|28|9|4|7|DGJk|G0Ia|0D010204081D17121G0d0Y1S1p1z1v0a0e1s0N0R0S0G0s0z1M1d1V1m|
|56|28|11|5|7|DGJk|G0Ia|0o0N0v010Q020y04080G0W1b1l1t1m181L1R1z1H170l1g1o1C121W1c|
|57|28|12|6|7|DGJk|G0Ia|0k0o0D0R0N01020y04080G0W1j1s1y1p1a161k1K1T13231d1V1Q191G|
|58|29|7|3|7|JytE|NTwu|0B0D010E020408221p1X120Z0e1Z0S1j1M0M1m1E1L0v0s1D0P1s0m0p0a|
|59|29|8|4|7|KkKi|ONlY|070B0D010E0204080k0j1Z0q1a1O1N0T1p16101I1m1G1v0h180S0z0N1s|
|60|29|9|4|7|JytE|NTwu|0D0N0R01020S04080G1Y1W1C1p1y1d1N1H0X0o1E0t0e1b0c0y0v121n1x|
|61|29|10|5|7|JytE|NTwu|0E0D010204081F1G161D0N0R0S0G0i0h201v1o0d1V0s0r111W1M1l1m1c|
|62|30|7|3|7|Tgd6|Y7vc|0D010408171F160s1S1L111d1i1b0B0E021I0y140i0h1v0P1o0R0S1t0Y1Y|
|63|30|8|4|7|U5y8|YYOu|070B0D010E0204081i181P1H1r120h0v1g1y1o1W0x1e0t0V0X1M0J0Y170T|
|64|30|9|4|7|Tgd6|Y7vc|0D0N0R01020S04080G0k0t0v1z1X1t1J0A1k0e1M220m1q1F0y1i1Q131P1G|
|65|30|10|5|7|Tgd6|Y7vc|0N0R0E0D01020S04080G141j1a1D0s1p0i1w1f1Q1l0a1r1L0v0d0z1F0Z1R|
|66|30|12|6|7|Tgd6|Y7vc|0R0N0G14171I1P1G1B1O1C1U0D010204081y211r1s1p230k0o0y0W1f1h0H|
|67|31|7|3|7|hWuW|n5tY|0B0D010E0204080T1P0k0r1c231E170W0P200U0d1z1O1b0s1I180y121n1g1s|
|68|31|8|4|7|hklU|nGEa|070B0D010E0204081N211s1g1Z121U0d0j1a0U1A0w0k0v1v0s0y1w0h0O191c|
|69|31|9|5|7|jDdI|oqie|09070A0F01020C04080d0M1W0Y0f0J1T0i1I1C191f0L101p230m160p1i1Z1y|
|70|31|10|5|7|hWuW|n5tY|0R0D081m1j1w0l1K0g0n0N0E010S041F1E191A1N020G0o1r0t1d1s0W1p1Z0b|
|71|31|12|6|7|hWuW|n5tY|0D0R0N010419131V1N161T0B0o02080G0W1y0u1g1K1o1a0k0y230s1m0d1u1D|
|72|32|7|4|7|187No|1FbWK|030507010602041g1s0t1P0S0Z200J0q0i1a0C1H1V180y0D10230L1R0g1F191e|
|73|32|8|4|7|10swA|17hEO|070B0D010E0204080x221q1c0X0j0t0P1p1G1z0J0c160S1k1M0o1K1J0G1i1T0q|
|74|32|9|5|7|12A76|1905I|09070A0F01020C04081q1s1v1T1V1Q1p1W0U0a1B0n0X0d191E1e0t0J0y1d0L1j|
|75|32|10|5|7|zkSG|16Wq8|0R0102080G0P14121S1D0N041V1A0m1h0b200s1n0E0D0S1e0z1r1x1k0Y0e0w19|
|76|32|12|6|7|zkSG|16Wq8|0D010204080U16151J1C1O1K0R0N0y0G0W1o0B1v1U121z0k0o1h1t0e1e1n1Z0l|
|77|33|7|3|8|3cGo6|4DkYq|0B0D010E0204080y3Z1l32152h0w311Q1V1m273Q2M0c1s2S2E3I16390T213l2l3t|
|78|33|8|3|8|3WZDM|47fUG|0N010Q020S04080G113C1X3q3X3s1q1M2Q2D3x0Y2Z0d183B1k3513232h2m471t3Q|
|79|33|9|4|8|3cH86|4DkYq|0D0N0R01020S04080G1Y0f3G2x0w19460s2M3X3z1t413U2b2O22321J2s1q2X0m3g|
|80|33|11|5|8|3WZDM|47fUG|0o0N0v010Q020y04080G0W1k2k1K3T191v1e3y3f44351Z3U2P1w472D323s371T2s|
|81|33|12|6|8|3WZDM|47fUG|0R0N0y04080G0W2z342H2b2A0k0o0D02433h2C1G3m221V1p013Q3J3P1w1P2W1c3K|
|82|34|7|3|8|5A1qC|5uUrY|0B0D010E0204083P1b3A193J1R0l0x2p2R2L1G0t1v2z2D1c0f3h3t220H0R293Q402f|
|83|34|8|3|8|553S8|5p80e|0N010Q020S04080G1d3g0i260h0d2C10163N3A291s1V1v1i1K3n3F1P2i2r2x3G3s41|
|84|34|9|4|8|5A1qC|5uUrY|0D0N0R01020S04080G23423b1d0h2w121r2N2B0u1N1K452q3Q202v1W3v2T0q3W363l|
|85|34|11|5|8|553gy|5p80e|0o0N0v010Q020y04080G0W2W3X1n3o2l1u1A132E0F1h24353t3K3B2g1F1U2V2v1a3c|
|86|34|12|6|8|552zU|5p80e|0k0o0D0R0N01020y04080G0W2N201H3W1J2s2k1c1T2T2B3A1i3H3d3N462e1W3e2G3j|
|87|35|7|3|8|7QQxm|8M6PA|0B0D010E020408461q3u2S2O220O1Q3U2A0X0q0j0V161K1A2d1n1Y2q3r0n3h3J3T2e27|
|88|35|8|3|8|7BGLE|85zqS|0N010Q020S04080G331B3P3p1u3k3G1w2x0f241z192M3J0i0Z440g1E1t2o122J2c3Y3v|
|89|35|9|4|8|7QRHm|8M6PA|0S0G1F132Q2U2N383D0D0104080u0q3x413F0N0R021W1v0b312K3n460c3Q1o1D2b1Z22|
|90|35|11|5|8|7BGLE|85zqS|0o0N0v010Q020y04080G0W3t3y3p1Q2Z2s3Y2L11322Q171a371E1l3k26382h2D183j1B|
|91|35|12|6|8|7BFmO|85zqS|0k0o0D0R0N01020y04080G0W3o2I3n3x1v2K2R2e1h373G2r313Y253A1Q2y1b1W1e1413|
|92|36|7|3|8|AWrrm|BftNg|0B0D010E0204081J3X0w0v1K2q2t0X3G0Y3F17182o2Z0V0J271m1Z2P3Y3u3q3j3z1u2j29|
|93|36|8|4|8|BBTym|CMdou|070B0D010E0204082R1M2c1d0f141x0i0P23333d0o1G262h3H0G2X3K253x1V1i3W3M3p0q|
|94|36|9|4|8|AfLZw|BpCmO|0D0N0R01020S04080G0W2l2B0b2z0w34191S3j0h3P3F25421d3M2u451D2H2C3B3w1u1N1b|
|95|36|10|5|8|B4hI4|CFbTU|0N0R0E0D01020S04080G310Z0s3k3t0y2O1u1b182Z3N3E3X2E0r1c242g3T1B421I2q1x2f|
|96|36|11|5|8|A40Sy|BBTDE|0o0N0v010Q020y04080G0W1o402U1S1x2B1c2w2q190F2O3J3i433V2T3u2t1U2p1J1v3Y3R|
|97|36|12|6|8|A3za8|BBTDE|0k0o0D0R0N01020y04080G0W1I3k2W1e3a263D451P1G1l361z2H2w2C2p2v2j1b3w3z163N|
|98|37|7|4|8|GxpYy|IWm4e|030507010602040y1e190T3T2m3y3f090f2Z1t391N1C0H2g1k3X240t232C1Q402q3p0Y2R30|
|99|37|8|4|8|FhtJQ|H9Jzc|070B0D010E0204081x0r472U0e3m0K3O2u0d362J271r2Q1Y171C3X3o41392m0U2f1P2x1K0m|
|100|37|9|4|8|F7B64|GXtD6|0D0N0R01020S04080G18223s0q403T1z3B2T461E2k2v3Z3y1s2z101p1L0c392a2U1N2W0g2P|
|101|37|10|5|8|FJYFM|GjXeq|0B040J09060U0S0E0M031i3X0m3G2i3f252z0X1Q2T1B1t2A1w0a1f3H132e1I3g2Y3t3W3y2v|
|102|37|11|5|8|EtHEu|GIQD2|0o0N0v010Q020y04080G0W3O401K3V2y3v1w2Y3R3w3a1t3D3H2x2X1z1b2d2N261G2O1V0l22|

## Single-stage projected label masks

Each token encodes \(16s+w\) in two base-62 digits, a nonzero
generator parameter \(a\) in one digit, and a coordinate mask
\(P\) in the rest. Apply this option to the matching row \(s\)
and width \(w\).

3T2dr 3k4lj 414kR 4J4vn 4K4143 4n1hL 4o1jP 4p1nX 4q1143 5J23Tj 5K23Ul 5L23Wp 5M23ax 5q16oB 5r16pD 5s16rH 6M1GV 6N1X1 6O1143 6t2DXj 6u2DYF 7e3FMg 7f3FMg 7g36rH 8Q31648 8R32CGG 8S32CGG 9D21ndH 9E21neJ 9z22vYV A022vYl Al27ZvD Am27ZvT BX1KXc3 BY1KXc7 C23m7aI C38EXjL C42NjNt CYIUWRP CZ51Axi6 Ca7f6Iz D562amqE D62kWfr DbW94t72 Dc12hcB5

## Residual widened projections

For the following replacements, use the same token format
with two digits for \(a\).

640124S 6a0647 9C021oEA 9y02nMM Ak027ZxK BW011q5T C30QDqC3 C403X2UY CZ0IEM7f Ca0I4OiO D406Jzni D606FppU Da0W4XJ20 Dc0W1DeUP E401dtL EM021zCy0 F50QIoj Fv033TcrT Fw033TcrT GO0GfnZRI Gx13Q7oDp IF0G5How5 JX0t3b7Yzz KG032QDRq4 KX0DJV1 LY087Wano Lp039oiqhr Mq011DdJZ OP0W9UA5Qn Px02hNExCE

In both tables \(h'=|P|\), \(\rho=\operatorname{rank}G[P]\),
and \(W=\operatorname{supp}(aG)\) intersects \(P\). The
projection groups by coordinates outside \(P\). Reserve each
group's zero \(P\)-slot and choose its missing \(h'\)-bit
label from the other residues. Store retained ranks, labels,
and any retained widened slots in separate numeric arrays.
Omit all fields with frequency zero on \(W\). Addresses
subtract omitted predecessors in each array.

For full rank, choose the least allowed syndrome with \(a\cdot\zeta=1\)
outside the image of the masked complement columns if that
image is proper, or the least allowed element otherwise.
The basis or pool escape check ensures this choice.
It avoids every omitted frequency. The label bill is at most
\(Kh'2^{\rho-h'}\). Widened reads are at most \(K2^{-h'}\)
when \(G[\overline P]\) has rank \(d\), and zero otherwise.
When \(\operatorname{rank}G[\overline P]<d\),
omit every widened slot. The complement-image rule never
reads one. This saves a further
\((w+1)(2^{q-h'}-2^{q-h'-|W\setminus P|})\).

Each group has a retained frequency since \(W\cap P\ne\emptyset\).
The base excess before this saving is
\[
 (h'+1)2^{q-h'}-w2^{q-|W|}-2^{q-h'-|W\setminus P|}.
\]
Also use the basis omissions in analytic-six-width.md. The replay verifies both projection stages and the final state gains.
The raw side and Walsh correction use the original generator.

## Syndrome pools

Each token starts with \(16s+w\) in two base-62 digits.
The remaining digits list allowed syndromes, one digit
each for \(d\le5\), two otherwise.

3T6 3k4 414 4I4 4J4 4K4 4VAD 4WAD 4nB 4oB 4pB 4qB 518ACF 528ABF 5JE 5KE 5LE 5ME 5X89DF 5p1 5q1 5r1 5s1 63134 6417B 6L5 6M1 6N1 6O1 6Z89AE 6a234 6t3 6u3 75JQSV 7MG 7d3 7e5 7f5 7g5 7rHILT 885 8P5 8Q5 8R5 8S5 8dGIKT 8uPSUV 9BNSV 9C6IN 9DN 9EN 9PJLMR 9gKLMS 9xKLQS 9yBNQ 9z6 A06 ABCHMN AS89CF AjGQUV AkEQV AlQ AmQ AxHKORS BE0n0p0x0z BVNORU BW35HT BXJ BYJ Bj0Y0d0o0s11 C00b0e0j0m0s C10e0j0m0s0z C20Y C30Y C40Y CF090J0O0P CW0203060A CX0203060A CY0K CZ0K Ca0K Cl0V0e0k0v0w D20o0p0r0x10 D30o0w0x0y10 D40S0g0o0x D50S D60i DH090A0H0Q DY0p0r0u0w11 DZ0p0r0w1011 Da0p0r0w11 Db0h Dc0h Dn0k181B1M1s20 E4070J0L0p1D1f EL0X0i1c1w2123 EM0A0t1q2223 Ed090B0R0X0f Eu060A0B0H0L F50H0L0Q0c0d1S FM0H0I0R0b1D1d Fd0J0U0Y0g1011 Fu0o0p0z101e Fv050z131J1u Fw0j0o1J1e1u G70Q0n0x1s1u23 GO0G0K0M0N0U0o Gf0w0x1b1j1n1s Gw12161S1X1c1k Gx05181G1U1i HE0f0t1Y1a1m HP0H0L0m1r2122 Hg0I0J0K0N0Q0p Hx0o0s0u0x13 IE0x10181J1R IF0x101I1S1v IW0U1G1R1c1s20 Ih0F0T1I1K1N1O1h Iy15191A1F1H1W JF0R0m0o0q11 JW0h0u1O1P1b1y JX0Z0t111O1Q1y Jo0f0r0s0x1b Jz0l1j2i3M3U3y45 KG0E0k1p2A2I2f2v KX0a1M1V1n2S3C3Z KY12141K1N1R1V2z Kp2K2S2Z2d3R3a L6131a1z383I3Y LH0Z0c1K393o3z47 LY091H1W2F2k3V46 Lp101l2c2z343J3q Lq0W0Y0b0o10113I M73C3L3T3U3b4547 MO141v2d2f2h2n2v MZ2V2r2t31353g43 Mq0b2L2T2f2p3V3Z N71i2j2m2o2s343f N80h102f2j2z3w NP131G1Z1j1p3a3b Ng1T1t3W3u424347 Nr0P1V1p1v202346 O8102L2r2s2t2u44 OP0o0p0x111w3c3e Og1R3e3h3j3l4647 Ox36373E3G3M3m45 PE2B313l3m3n3u42 PP0F2W3F3I3J3K3U42 Pg0T1b1c1i1m2T2j2r Px1a1q2M2g2h2p3X QE1Z1d1e1j1v45 QV141M1N1O1Q1g2r

For the columns outside the first primary set, the replay
spans those orthogonal to each nonzero \(b\). The chosen
pool escapes each resulting space. A proper masked image
is contained in one of these spaces, because it has a nonzero
annihilator \(b\). Later stages use subsets of those columns.
Use the allowed pool for syndrome selection and omission
counts; unlisted heads use the full basis.
