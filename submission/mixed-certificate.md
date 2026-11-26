# Rational interval witnesses for the mixed-cut rate

Use $b$, $P_t$ and $H_\ell$ from
[the earlier interval certificate](normalized-certificate.md).
All these integers have scale $10^9$ and bound
powers of $1/\sqrt3$ and the geometric tail.

The endpoints of each interval below are in units
of $1/512$. They join consecutively from 256 to
512, so the table covers the required half-open
domain. For $j=0$ the row uses the pure power trial
and $A$ is $H_\ell+\sum_t q_tP_t$. Otherwise $j$
is a set digit of the binary prefix $q$ and the cut
takes the weighted tail beginning there. In that
case $A=\sum_{t<j}q_tP_t$ and $D$ is the exact biased
upper CDF from Section 61.

Let $J=(Y-1200)/10^6-2642 A/10^{12}$.
For $j=0$ the minimum $10^{12}J$ over the rows
is $1019070$. For $j>0$ the displayed witnesses
have $J>0$ and
\[
 J^2-\left(\frac{2640P_{j-1}}{10^{12}}\right)^2
                 \left(D+\frac1{10^6}\right)
      >\frac{104000}{10^{12}}.
\]
These rational comparisons bound the selected
trial plus the $0.0012$ margin by $Y/10^6$.
In each row $200Y<637B$, by
$B=\lfloor 200Y/637\rfloor+1$.
The final column is
$10^6-\lceil10^6 B^5 2^{4\ell}/(10^{30}q^4)\rceil$,
whose positive values prove
$B/10^6<(q/2^\ell)^{4/5}\le u^\theta$.
Together these give $Y/10^6<3.185u^\theta$.

| $q$ | $\ell$ | Endpoints over 512 | $j$ | $A$ | $D$ | $Y$ | $B$ | Margin |
|---:|---:|:---|---:|---:|---:|---:|---:|---:|
| 16 | 5 | 256–272 | 0 | 664982390 | 0 | 1758085 | 551990 | 180071 |
| 17 | 5 | 272–288 | 5 | 577351000 | 1 | 1819898 | 571397 | 235294 |
| 18 | 5 | 288–304 | 4 | 577351000 | 8/9 | 2005576 | 629695 | 11080 |
| 19 | 5 | 304–320 | 4 | 577351000 | 1 | 2034633 | 638818 | 144004 |
| 40 | 6 | 320–328 | 0 | 820395895 | 0 | 2168687 | 680907 | 40778 |
| 41 | 6 | 328–336 | 6 | 769801822 | 1 | 2204375 | 692112 | 57098 |
| 168 | 8 | 336–338 | 0 | 850816994 | 0 | 2249060 | 706142 | 53364 |
| 169 | 8 | 338–340 | 8 | 833952259 | 1 | 2260956 | 709877 | 50863 |
| 340 | 9 | 340–341 | 0 | 865072665 | 0 | 2286723 | 717967 | 18960 |
| 341 | 9 | 341–342 | 9 | 855335793 | 1 | 2293592 | 720124 | 15765 |
| 171 | 8 | 342–344 | 7 | 833952259 | 1 | 2302282 | 722852 | 8660 |
| 344 | 9 | 344–345 | 5 | 769801822 | 224/243 | 2316652 | 727364 | 908 |
| 345 | 9 | 345–346 | 5 | 769801822 | 76/81 | 2319155 | 728150 | 7094 |
| 173 | 8 | 346–348 | 5 | 769801822 | 26/27 | 2322870 | 729316 | 10640 |
| 87 | 7 | 348–352 | 5 | 769801822 | 1 | 2328353 | 731038 | 21721 |
| 352 | 9 | 352–353 | 0 | 890650369 | 0 | 2354300 | 739184 | 12193 |
| 353 | 9 | 353–354 | 9 | 880913497 | 1 | 2361168 | 741341 | 9005 |
| 354 | 9 | 354–355 | 3 | 577351000 | 2008/2187 | 2369784 | 744046 | 2148 |
| 355 | 9 | 355–356 | 3 | 577351000 | 224/243 | 2371462 | 744573 | 9845 |
| 89 | 7 | 356–360 | 3 | 577351000 | 76/81 | 2378972 | 746930 | 5329 |
| 45 | 6 | 360–368 | 3 | 577351000 | 26/27 | 2390115 | 750429 | 26316 |
| 23 | 5 | 368–384 | 3 | 577351000 | 1 | 2406566 | 755594 | 77150 |
| 48 | 6 | 384–392 | 1 | 0 | 664/729 | 2520760 | 791448 | 18552 |
| 49 | 6 | 392–400 | 1 | 0 | 224/243 | 2535893 | 796199 | 68798 |
| 25 | 5 | 400–416 | 1 | 0 | 76/81 | 2558424 | 803273 | 102249 |
| 13 | 4 | 416–448 | 1 | 0 | 26/27 | 2591853 | 813769 | 181135 |
| 7 | 3 | 448–512 | 1 | 0 | 1 | 2641203 | 829264 | 330991 |
