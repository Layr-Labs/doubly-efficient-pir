# Exact phase bounds with both occupancy endpoints

The witnesses use rectangles described by
\[
  (u,z)\in[q/2^d,(q+1)/2^d)
             \times[1+r/2^e,1+(r+1)/2^e).
\]
They lie in $[1/2,1)\times[1,2)$ and are disjoint.
On the grid of width $2^{-12}$ and height $2^{-7}$,
their cell counts sum to 262144, the full domain.
A row with $j>0$ selects a mixed cut at set digit $j$,
and a row with $j=0$ selects the pure partition.

## Certified denominators at both length endpoints

Write $u_0=q/2^d$ and $u_1=(q+1)/2^d$.
The exact rational $\alpha$ in bounds-proof.md
satisfies $\theta<\alpha<792481251/10^9$
by integer cross multiplication. Put
\[
 \delta=\frac45-\frac{792481251}{10^9},\qquad
 x(u)=\delta\sum_{i=1}^{10}(1-u)^i/i,\qquad
 F(u)=1+x(u)+x(u)^2/2+x(u)^3/6 .
\]
The positive series for $-\ln u$ and $\exp$
give $u^\theta\ge F(u)u^{4/5}$.
For either endpoint, the integer $B_a$ is
the greatest $B$ with
\[
                 B^5\le10^{45}F(u_a)^5u_a^4.
\]
Thus $D_a=B_a/10^9$ is a lower bound at $u_a$.
The neighboring integer's fifth power is
strictly larger, so the row's two denominator
integers are exact.

## Phase pieces and normalized prices

Write $v=z^2$. A component of scale $t$
and normalization shift $k$ has local phase
$z(\sqrt3/2)^t2^k$. Its squared phase is in
$[1,4]$, so clip at $v=(4/3)^t4^{-k}$ and
$4(4/3)^t4^{-k}$ for $0\le k\le t$.
A branch from wide-4096.md at occupancy $U$
contributes on the common $N^\theta$ scale
\[
 \frac{A\kappa_* U(2/3)^t2^{-k}/z+B\,2^{k-t}z}{\sqrt3}.
\]
For a pure component, put $U=1$ and subdivide
at its active branch switches; their clipped
squared phase coordinates multiply the listed
switch by $\kappa_*(4/3)^t4^{-k}$.
Sum the pure terms on their common phase
pieces to get rational coefficients $a_0,b_0$
in $(a_0/z+b_0z)/\sqrt3$.

For a pure row, use all set digits through $d$.
Maximize the sum by convexity at endpoints
of the common phase pieces, testing both
one-sided values at every wrap. The squared
value there is $(a_0+b_0v)^2/(3v)$.
Round its square root up by
$(\lfloor\sqrt{10^{14}X}\rfloor+1)/10^7$
for the largest square $X$.
Add the geometric residual
$(2.553)b^{d+1}/(1-b)$ for
$b=577351/10^6>1/\sqrt3$ and divide by $D_0$.
Monotonicity of $u^\theta$ validates use of
the left denominator throughout a pure row.

For a mixed row the pure prefix uses only
set digits before $j$, and the tail has
scale $t=j-1$. For $f=d-j+1$ its limiting
occupancies at the length endpoints are
\[
 U_0=(q\bmod 2^f)/2^f,\qquad
 U_1=((q\bmod 2^f)+1)/2^f.
\]
Take the branch list allowed at $U_1$.
Every listed choice is eligible throughout
the row. For fixed $z$ and a fixed such
tail branch, the combined numerator price
is affine in $u$. If its ratios at $u_0$
and $u_1$ are at most $K$, its value at
any intermediate $u$ is at most $K u^\theta$
by the concavity of $u^\theta$. Thus the
maximum of its two endpoint ratios is an
upper for the entire length interval.
For each $z$ we can take the least such
upper across the admissible tail branches.

On a pure-prefix phase piece further clipped
at the tail wraps, the two endpoint ratios
for one tail branch, using $D_0,D_1$, are
$L_0(v)/\sqrt{3v}$ and $L_1(v)/\sqrt{3v}$,
where
\[
 L_i(v)=
 \frac{a_0+A\kappa_* U_i(2/3)^t2^{-k}
          +(b_0+B\,2^{k-t})v}{D_i}.
\]
Insert all pairwise crossings of distinct
affine lines inside the piece.
At the midpoint of each resulting interval,
select the smaller of the branch maxima
over each pair of endpoint lines.
The whole interval has the same active line
$L(v)=a+bv$, since every order is constant
between crossings. The upper normalized price
is $(a/z+bz)/\sqrt3$, convex in $z$.
Test both endpoints of every interval, using
exact squares $(a+bv)^2/(3v)$.
At a wrap the actual branch lies on the
right side, and both one-sided values are
included in these tests. Round the largest
square root up at scale $10^9$.

## Static comparison witnesses

In a row, $c$ is the number of common phase
pieces after those subdivisions, and $v_*$ is
the maximizing squared phase endpoint before
adding a pure residual if applicable.
Let $R$ be the rational normalized upper just
defined for that row. The integer
$Y=\lceil10^6(R+10^{-5})\rceil$ includes
strict room for all uniformly vanishing terms.
Every row has $2852900-Y>0$ with minimum 19.
This proves the eventual $2.8529 n^\theta$
upper across all the witnessed choices.
All the computations are rational, with
square-root roundings checked by adjacent
integer squares.

| $q$ | $d$ | $r$ | $e$ | $j$ | $B_0$ | $B_1$ | $Y$ | Margin | $c$ | $v_*$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 6 | 0 | 0 | 0 | 577349911 | 591602331 | 2776713 | 76187 | 4 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 33 | 6 | 0 | 0 | 6 | 591602331 | 605765363 | 2700212 | 152688 | 23 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 17 | 5 | 0 | 0 | 5 | 605765363 | 633835750 | 2770811 | 82089 | 24 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 18 | 5 | 0 | 0 | 4 | 633835750 | 661584150 | 2844971 | 7929 | 19 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 76 | 7 | 0 | 2 | 4 | 661584150 | 668473381 | 2824265 | 28635 | 11 | 25/16 |
| 2432 | 12 | 4 | 4 | 4 | 661584150 | 661799722 | 2844318 | 8582 | 5 | 441/256 |
| 2432 | 12 | 10 | 5 | 1 | 661584150 | 661799722 | 2849898 | 3002 | 1 | 1849/1024 |
| 2432 | 12 | 22 | 6 | 1 | 661584150 | 661799722 | 2851335 | 1565 | 1 | 7569/4096 |
| 2432 | 12 | 46 | 7 | 1 | 661584150 | 661799722 | 2852188 | 712 | 1 | 30625/16384 |
| 2432 | 12 | 47 | 7 | 4 | 661584150 | 661799722 | 2852280 | 620 | 1 | 30625/16384 |
| 2433 | 12 | 2 | 3 | 1 | 661799722 | 662015275 | 2852751 | 149 | 5 | 121/64 |
| 1217 | 11 | 2 | 3 | 1 | 662015275 | 662446328 | 2852373 | 527 | 5 | 121/64 |
| 609 | 10 | 2 | 3 | 1 | 662446328 | 663308212 | 2851617 | 1283 | 5 | 121/64 |
| 305 | 9 | 2 | 3 | 1 | 663308212 | 665031101 | 2850110 | 2790 | 5 | 121/64 |
| 153 | 8 | 2 | 3 | 1 | 665031101 | 668473381 | 2847111 | 5789 | 5 | 121/64 |
| 76 | 7 | 3 | 3 | 4 | 661584150 | 668473381 | 2850797 | 2103 | 1 | 121/64 |
| 76 | 7 | 1 | 1 | 4 | 661584150 | 668473381 | 2845501 | 7399 | 12 | 112515275533142613442584055642062848/35796153826549442652558076755754425 |
| 77 | 7 | 0 | 0 | 4 | 668473381 | 675344068 | 2851338 | 1562 | 27 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 39 | 6 | 0 | 0 | 4 | 675344068 | 689030952 | 2845867 | 7033 | 27 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 640 | 10 | 0 | 2 | 1 | 689030952 | 689884008 | 2777444 | 75456 | 2 | 25/16 |
| 1280 | 11 | 1 | 2 | 0 | 689030952 | 689457514 | 2847503 | 5397 | 2 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 1281 | 11 | 1 | 2 | 11 | 689457514 | 689884008 | 2847034 | 5866 | 6 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 641 | 10 | 0 | 2 | 1 | 689884008 | 690736788 | 2775753 | 77147 | 2 | 25/16 |
| 641 | 10 | 2 | 3 | 1 | 689884008 | 690736788 | 2839970 | 12930 | 1 | 121/64 |
| 641 | 10 | 3 | 3 | 10 | 689884008 | 690736788 | 2846630 | 6270 | 4 | 121/64 |
| 640 | 10 | 2 | 2 | 0 | 689030952 | 689884008 | 2850049 | 2851 | 2 | 49/16 |
| 640 | 10 | 3 | 2 | 1 | 689030952 | 689884008 | 2758192 | 94708 | 1 | 49/16 |
| 641 | 10 | 1 | 1 | 10 | 689884008 | 690736788 | 2852673 | 227 | 11 | 112515275533142613442584055642062848/35796153826549442652558076755754425 |
| 321 | 9 | 0 | 2 | 1 | 690736788 | 692441521 | 2774068 | 78832 | 2 | 25/16 |
| 321 | 9 | 2 | 3 | 1 | 690736788 | 692441521 | 2838047 | 14853 | 1 | 121/64 |
| 321 | 9 | 24 | 6 | 1 | 690736788 | 692441521 | 2847329 | 5571 | 1 | 7921/4096 |
| 321 | 9 | 50 | 7 | 1 | 690736788 | 692441521 | 2852066 | 834 | 1 | 32041/16384 |
| 321 | 9 | 51 | 7 | 9 | 690736788 | 692441521 | 2852822 | 78 | 1 | 32041/16384 |
| 321 | 9 | 13 | 5 | 9 | 690736788 | 692441521 | 2851277 | 1623 | 1 | 2025/1024 |
| 321 | 9 | 7 | 4 | 9 | 690736788 | 692441521 | 2846044 | 6856 | 1 | 529/256 |
| 642 | 10 | 4 | 3 | 9 | 690736788 | 691589292 | 2837736 | 15164 | 5 | 169/64 |
| 642 | 10 | 5 | 3 | 1 | 690736788 | 691589292 | 2796402 | 56498 | 1 | 169/64 |
| 642 | 10 | 3 | 2 | 1 | 690736788 | 691589292 | 2756356 | 96544 | 1 | 49/16 |
| 643 | 10 | 1 | 1 | 1 | 691589292 | 692441521 | 2852054 | 846 | 5 | 141303363609005274303870210503606272/62187447669317693609638304855968191 |
| 161 | 8 | 0 | 0 | 1 | 692441521 | 695847698 | 2852881 | 19 | 14 | 35380780001632735867687564371820544/17892926387544282557552051604243291 |
| 81 | 7 | 0 | 0 | 1 | 695847698 | 702647001 | 2847719 | 5181 | 14 | 439512795051338333760093967351808/220900325772151636512988291410411 |
| 41 | 6 | 0 | 0 | 1 | 702647001 | 716194298 | 2837517 | 15383 | 14 | 36040049194209743368327705322848256/17892926387544282557552051604243291 |
| 21 | 5 | 0 | 0 | 1 | 716194298 | 743090427 | 2817589 | 35311 | 14 | 12306358261437473345282631085850624/5964308795848094185850683868081097 |
| 11 | 4 | 0 | 0 | 1 | 743090427 | 796138073 | 2779512 | 73388 | 14 | 38677125964517773370888269126959104/17892926387544282557552051604243291 |
| 3 | 2 | 0 | 0 | 1 | 796138073 | 1000000000 | 2777096 | 75804 | 20 | 1758051180205353335040375869407232/1727142961607133779782898091908343 |
