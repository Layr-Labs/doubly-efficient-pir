# Explicit rational interval certificate for the real-length bound

Let $u=n/N$ and use the two trial upper bounds from
Section 57 on the scale $N^\theta$. The table below
bounds their minimum plus $0.0012$, which dominates
the proved old-plan gap and vanishing errors for
all sufficiently large $n$. It is an explicit
finite list of rational comparison witnesses.

For the row with integers $q,d$, its interval is
$[q/2^d,(q+1)/2^d)$. The third column gives its
endpoints in units of $1/2048$. They join
consecutively from $1024/2048$ to $2048/2048$,
covering $1/2\le u<1$.

Let $b=577351/10^6$; $3(577351)^2>10^{12}$,
so $b>1/\sqrt3$. The following upper integers
$P_j$ have scale $10^9$. In increasing order
$j=1,\ldots,12$ they are
\[
(577351000,333334178,192450822,111111675,64150437,37037319,
 21383534,12345805,7127863,4115279,2375961,1371764).
\]
They use $P_0=10^9$ and
$P_j=\lceil bP_{j-1}\rceil$, and hence
$P_j/10^9\ge b^j$. The tail integers
$H_d=\lceil P_{d+1}/(1-b)\rceil$ for
$d=0,\ldots,11$ are
\[
(1366029495,788678497,455344322,262893501,151781827,87631390,
 50594073,29210539,16864735,9736872,5621594,3245635).
\]
In a row marked P, $A$ is the sum of $H_d$ and
$P_{d-i}$ over the set bits $i$ of $q$. Thus
$A/10^9$ upper bounds the power-partition
sum $\sigma(n)/N^\theta$ throughout that
interval. In a row marked W, $A$ instead equals
$\sum_{x=0}^q2^{d-\mathrm{wt}(x)}/3^d$,
the upper endpoint's biased binary CDF.

For a P row the integer difference
\[
          (Y-1200)10^6-2642A
\]
is at least $1020432$ across the displayed rows.
This proves $2.642 A/10^9+0.0012<Y/10^6$.
For a W row, the exact squared comparison
\[
 \left(\frac{Y-1200}{10^6}\right)^2
       -\left(\frac{2640}{1000}\right)^2
                      \left(A+\frac1{10^6}\right)
     > \frac{8600}{10^9}
\]
holds for the four listed fractions.
All $Y$ exceed $1200$. Consequently
$Y/10^6$ bounds the corresponding trial
plus the strict margin in both row types.

In every row the next integer $B$ satisfies
$100Y<329B$, by $B=\lfloor100Y/329\rfloor+1$,
and
\[
 B^5\,2^{4d} < 10^{30}q^4.
\]
The final column records the positive integer
margin $10^6-\lceil10^6 B^5 2^{4d}/(10^{30}q^4)\rceil$
for this comparison. Thus $B/10^6<(q/2^d)^{4/5}\le
u^\theta$ by $3^5<2^8$. Combining the row's two
inequalities gives $Y/10^6<3.29u^\theta$.

| $q$ | $d$ | Endpoints over 2048 | Trial | $A$ | $Y$ | $B$ | Margin |
|---:|---:|:---|:---|---:|---:|---:|---:|
| 16 | 5 | 1024–1088 | P | 664982390 | 1758085 | 534373 | 302823 |
| 17 | 5 | 1088–1152 | P | 729132827 | 1927570 | 585888 | 133283 |
| 18 | 5 | 1152–1216 | P | 776094065 | 2051642 | 623600 | 58022 |
| 38 | 6 | 1216–1248 | P | 803207185 | 2123275 | 645373 | 99176 |
| 78 | 7 | 1248–1264 | P | 818860970 | 2164632 | 657943 | 105865 |
| 79 | 7 | 1264–1280 | P | 840244504 | 2221127 | 675115 | 33458 |
| 40 | 6 | 1280–1312 | P | 820395895 | 2168687 | 659176 | 184381 |
| 41 | 6 | 1312–1344 | P | 857433214 | 2266540 | 688918 | 78655 |
| 42 | 6 | 1344–1376 | P | 884546332 | 2338173 | 710691 | 22477 |
| 86 | 7 | 1376–1392 | P | 900200117 | 2379530 | 723262 | 28765 |
| 174 | 8 | 1392–1400 | P | 909237847 | 2403408 | 730520 | 25182 |
| 350 | 9 | 1400–1404 | P | 914455789 | 2417194 | 734710 | 19635 |
| 702 | 10 | 1404–1406 | P | 917468374 | 2425153 | 737129 | 14699 |
| 1406 | 11 | 1406–1407 | P | 919207694 | 2429748 | 738526 | 10974 |
| 1407 | 11 | 1407–1408 | P | 921583655 | 2436026 | 740434 | 977 |
| 88 | 7 | 1408–1424 | P | 910124036 | 2405749 | 731231 | 64201 |
| 178 | 8 | 1424–1432 | P | 919161766 | 2429627 | 738489 | 60276 |
| 179 | 8 | 1432–1440 | P | 931507571 | 2462245 | 748403 | 17742 |
| 45 | 6 | 1440–1472 | W | 214/243 | 2478669 | 753395 | 6921 |
| 23 | 5 | 1472–1536 | W | 8/9 | 2490219 | 756906 | 69110 |
| 6 | 3 | 1536–1792 | W | 26/27 | 2591853 | 787798 | 40976 |
| 7 | 3 | 1792–2048 | W | 1 | 2641203 | 802798 | 431148 |

For example the narrow interval with $q=1407$ uses
$A=921583655$, and the numerator difference is
$2434826\cdot10^6-2642\cdot921583655=1983490$.
Its root witness is $B=740434$, with
$329B-100Y=186>0$. The denominator comparison
has scaled margin 977 as displayed. The same
integer comparisons apply to the other rows.
This discharges the uniform $3.29$ constant by
the table and elementary inequalities.
