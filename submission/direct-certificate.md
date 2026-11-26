# Exact phase bounds with both occupancy endpoints

The witnesses use rectangles described by
\[
  (u,z)\in[q/2^d,(q+1)/2^d)
             \times[1+r/2^e,1+(r+1)/2^e).
\]
They lie in $[1/2,1)\times[1,2)$ and are disjoint.
On the grid of width $2^{-14}$ and height $2^{-10}$,
their cell counts sum to 8388608, the full domain.
A row with label $\ell$ starts with the fixed
components in the table below and applies the
usual partition rule to the residual length.
Each pair $(t,U)$ denotes a component of
virtual length $N/2^t$ and occupancy $U$.

| $\ell$ | Fixed components | Combined length divided by $N$ |
|---:|---|---:|
| 0 | none | 0 |
| 1 | $(0,5/8)$ | $5/8$ |
| 3 | $(1,1),(3,3/4)$ | $19/32$ |

Let $a_\ell$ be the combined length fraction
and put $Q=q-2^d a_\ell$. Every row has
$Q$ a nonnegative integer. A row with $j>0$
selects a mixed cut at set digit $j$ of
$Q/2^d$, and $j=0$ selects the pure residual
partition. The fixed components' lengths are
exact for all sufficiently large $N$.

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
Put $U=1$ for each pure component and use the
tabled occupancy for each fixed padded component.
Subdivide at the active branch switches; their clipped
squared phase coordinates multiply the listed
switch by $\kappa_*(4/3)^t4^{-k}$.
Sum the fixed and residual prefix terms on their common phase
pieces to get rational coefficients $a_0,b_0$
in $(a_0/z+b_0z)/\sqrt3$.

For a pure row, use all residual set digits through $d$.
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

For a mixed row the residual prefix uses only
set digits before $j$, and the remaining tail has
scale $t=j-1$. For $f=d-j+1$ its limiting
occupancies at the length endpoints are
\[
 U_0=(Q\bmod 2^f)/2^f,\qquad
 U_1=((Q\bmod 2^f)+1)/2^f.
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

On a fixed-and-prefix phase piece further clipped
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
Every row has $2851400-Y>0$ with minimum 10.
This proves the eventual $2.8514 n^\theta$
upper across all the witnessed choices.
All the computations are rational, with
square-root roundings checked by adjacent
integer squares.

| $q$ | $d$ | $r$ | $e$ | $\ell$ | $j$ | $B_0$ | $B_1$ | $Y$ | Margin | $c$ | $v_*$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 6 | 0 | 0 | 0 | 0 | 577349911 | 591602331 | 2776713 | 74687 | 4 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 33 | 6 | 0 | 0 | 0 | 6 | 591602331 | 605765363 | 2700212 | 151188 | 23 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 17 | 5 | 0 | 0 | 0 | 5 | 605765363 | 633835750 | 2770811 | 80589 | 24 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 18 | 5 | 0 | 0 | 0 | 4 | 633835750 | 661584150 | 2844971 | 6429 | 19 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 76 | 7 | 0 | 2 | 0 | 4 | 661584150 | 668473381 | 2824265 | 27135 | 11 | 25/16 |
| 304 | 9 | 4 | 4 | 0 | 4 | 661584150 | 663308212 | 2844318 | 7082 | 5 | 441/256 |
| 304 | 9 | 10 | 5 | 0 | 1 | 661584150 | 663308212 | 2849898 | 1502 | 1 | 1849/1024 |
| 304 | 9 | 22 | 6 | 0 | 1 | 661584150 | 663308212 | 2851335 | 65 | 1 | 7569/4096 |
| 2432 | 12 | 46 | 7 | 3 | 0 | 661584150 | 661799722 | 2846924 | 4476 | 1 | 7569/4096 |
| 2433 | 12 | 46 | 7 | 3 | 12 | 661799722 | 662015275 | 2846929 | 4471 | 1 | 7569/4096 |
| 1217 | 11 | 92 | 8 | 0 | 1 | 662015275 | 662446328 | 2851004 | 396 | 1 | 121801/65536 |
| 1217 | 11 | 93 | 8 | 3 | 11 | 662015275 | 662446328 | 2850279 | 1121 | 1 | 121801/65536 |
| 609 | 10 | 46 | 7 | 0 | 1 | 662446328 | 663308212 | 2850690 | 710 | 1 | 30625/16384 |
| 1216 | 11 | 47 | 7 | 3 | 0 | 661584150 | 662015275 | 2849461 | 1939 | 1 | 30625/16384 |
| 1217 | 11 | 47 | 7 | 3 | 11 | 662015275 | 662446328 | 2848914 | 2486 | 1 | 30625/16384 |
| 609 | 10 | 94 | 8 | 0 | 1 | 662446328 | 663308212 | 2851143 | 257 | 1 | 123201/65536 |
| 609 | 10 | 95 | 8 | 0 | 4 | 662446328 | 663308212 | 2850757 | 643 | 1 | 123201/65536 |
| 305 | 9 | 2 | 3 | 0 | 1 | 663308212 | 665031101 | 2850110 | 1290 | 5 | 121/64 |
| 153 | 8 | 2 | 3 | 0 | 1 | 665031101 | 668473381 | 2847111 | 4289 | 5 | 121/64 |
| 76 | 7 | 3 | 3 | 0 | 4 | 661584150 | 668473381 | 2850797 | 603 | 1 | 121/64 |
| 76 | 7 | 1 | 1 | 0 | 4 | 661584150 | 668473381 | 2845501 | 5899 | 12 | 112515275533142613442584055642062848/35796153826549442652558076755754425 |
| 77 | 7 | 0 | 0 | 0 | 4 | 668473381 | 675344068 | 2851338 | 62 | 27 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 39 | 6 | 0 | 0 | 0 | 4 | 675344068 | 689030952 | 2845867 | 5533 | 27 | 28128818883285653360646013910515712/15544286654464204018046082827175087 |
| 640 | 10 | 0 | 1 | 1 | 0 | 689030952 | 689884008 | 2847256 | 4144 | 2 | 9/4 |
| 641 | 10 | 0 | 1 | 1 | 10 | 689884008 | 690736788 | 2845314 | 6086 | 11 | 9/4 |
| 320 | 9 | 4 | 3 | 0 | 0 | 689030952 | 690736788 | 2847369 | 4031 | 2 | 169/64 |
| 320 | 9 | 5 | 3 | 0 | 1 | 689030952 | 690736788 | 2797954 | 53446 | 1 | 169/64 |
| 320 | 9 | 3 | 2 | 0 | 1 | 689030952 | 690736788 | 2758192 | 93208 | 1 | 49/16 |
| 321 | 9 | 0 | 2 | 0 | 1 | 690736788 | 692441521 | 2774068 | 77332 | 2 | 25/16 |
| 321 | 9 | 2 | 3 | 1 | 9 | 690736788 | 692441521 | 2837821 | 13579 | 5 | 121/64 |
| 321 | 9 | 6 | 4 | 1 | 9 | 690736788 | 692441521 | 2844868 | 6532 | 2 | 529/256 |
| 321 | 9 | 7 | 4 | 0 | 9 | 690736788 | 692441521 | 2846044 | 5356 | 1 | 529/256 |
| 321 | 9 | 4 | 3 | 0 | 9 | 690736788 | 692441521 | 2842045 | 9355 | 5 | 169/64 |
| 321 | 9 | 5 | 3 | 0 | 1 | 690736788 | 692441521 | 2796402 | 54998 | 1 | 169/64 |
| 321 | 9 | 3 | 2 | 0 | 1 | 690736788 | 692441521 | 2756356 | 95044 | 1 | 49/16 |
| 322 | 9 | 0 | 2 | 0 | 1 | 692441521 | 694145157 | 2770712 | 80688 | 2 | 25/16 |
| 322 | 9 | 2 | 3 | 0 | 1 | 692441521 | 694145157 | 2834218 | 17182 | 1 | 121/64 |
| 644 | 10 | 12 | 5 | 1 | 8 | 692441521 | 693293476 | 2850728 | 672 | 1 | 2025/1024 |
| 2576 | 12 | 26 | 6 | 1 | 0 | 692441521 | 692654536 | 2849524 | 1876 | 1 | 8281/4096 |
| 2577 | 12 | 26 | 6 | 1 | 12 | 692654536 | 692867533 | 2849617 | 1783 | 2 | 8281/4096 |
| 2578 | 12 | 52 | 7 | 1 | 8 | 692867533 | 693080513 | 2851103 | 297 | 1 | 32761/16384 |
| 2579 | 12 | 104 | 8 | 1 | 8 | 693080513 | 693293476 | 2851185 | 215 | 1 | 130321/65536 |
| 5158 | 13 | 105 | 8 | 1 | 8 | 693080513 | 693186997 | 2851383 | 17 | 1 | 32761/16384 |
| 5159 | 13 | 420 | 10 | 1 | 8 | 693186997 | 693293476 | 2851303 | 97 | 1 | 2088025/1048576 |
| 5159 | 13 | 421 | 10 | 0 | 1 | 693186997 | 693293476 | 2851390 | 10 | 1 | 2088025/1048576 |
| 5159 | 13 | 211 | 9 | 0 | 1 | 693186997 | 693293476 | 2851306 | 94 | 1 | 522729/262144 |
| 2578 | 12 | 212 | 9 | 1 | 8 | 692867533 | 693080513 | 2851352 | 48 | 1 | 525625/262144 |
| 5156 | 13 | 213 | 9 | 1 | 8 | 692867533 | 692974025 | 2851327 | 73 | 1 | 131769/65536 |
| 5157 | 13 | 213 | 9 | 0 | 1 | 692974025 | 693080513 | 2851287 | 113 | 1 | 525625/262144 |
| 2578 | 12 | 107 | 8 | 0 | 1 | 692867533 | 693080513 | 2851286 | 114 | 1 | 131769/65536 |
| 2579 | 12 | 53 | 7 | 0 | 1 | 693080513 | 693293476 | 2851293 | 107 | 1 | 32761/16384 |
| 5152 | 13 | 27 | 6 | 1 | 0 | 692441521 | 692548031 | 2848857 | 2543 | 1 | 529/256 |
| 5153 | 13 | 27 | 6 | 1 | 13 | 692548031 | 692654536 | 2848945 | 2455 | 1 | 529/256 |
| 2577 | 12 | 27 | 6 | 0 | 1 | 692654536 | 692867533 | 2851305 | 95 | 1 | 8281/4096 |
| 1289 | 11 | 27 | 6 | 0 | 1 | 692867533 | 693293476 | 2851001 | 399 | 1 | 8281/4096 |
| 2580 | 12 | 12 | 5 | 0 | 1 | 693293476 | 693506422 | 2850956 | 444 | 1 | 2025/1024 |
| 10320 | 14 | 104 | 8 | 1 | 8 | 693293476 | 693346714 | 2851326 | 74 | 1 | 130321/65536 |
| 10321 | 14 | 208 | 9 | 1 | 8 | 693346714 | 693399951 | 2851237 | 163 | 1 | 519841/262144 |
| 10321 | 14 | 418 | 10 | 1 | 8 | 693346714 | 693399951 | 2851352 | 48 | 1 | 2082249/1048576 |
| 10321 | 14 | 419 | 10 | 0 | 1 | 693346714 | 693399951 | 2851338 | 62 | 1 | 2082249/1048576 |
| 10322 | 14 | 208 | 9 | 1 | 8 | 693399951 | 693453187 | 2851379 | 21 | 1 | 519841/262144 |
| 10322 | 14 | 209 | 9 | 0 | 1 | 693399951 | 693453187 | 2851352 | 48 | 1 | 519841/262144 |
| 10323 | 14 | 104 | 8 | 0 | 1 | 693453187 | 693506422 | 2851344 | 56 | 5 | 3938446686905352100178342035566592/1988102931949364728616894622693699 |
| 2580 | 12 | 105 | 8 | 0 | 1 | 693293476 | 693506422 | 2851326 | 74 | 1 | 130321/65536 |
| 2580 | 12 | 53 | 7 | 0 | 1 | 693293476 | 693506422 | 2850992 | 408 | 1 | 32761/16384 |
| 2580 | 12 | 27 | 6 | 0 | 1 | 693293476 | 693506422 | 2850393 | 1007 | 1 | 8281/4096 |
| 2581 | 12 | 6 | 4 | 0 | 1 | 693506422 | 693719351 | 2851263 | 137 | 5 | 35449453875859507482337579054219264/17892926387544282557552051604243291 |
| 1291 | 11 | 6 | 4 | 0 | 1 | 693719351 | 694145157 | 2850940 | 460 | 5 | 35463188650704861805267581990699008/17892926387544282557552051604243291 |
| 322 | 9 | 7 | 4 | 0 | 1 | 692441521 | 694145157 | 2850701 | 699 | 5 | 529/256 |
| 322 | 9 | 1 | 1 | 0 | 1 | 692441521 | 694145157 | 2850758 | 642 | 5 | 141523120006530943470750257487282176/62187447669317693609638304855968191 |
| 323 | 9 | 0 | 0 | 0 | 1 | 694145157 | 695847698 | 2850295 | 1105 | 14 | 35490658200395570451127587863658496/17892926387544282557552051604243291 |
| 81 | 7 | 0 | 0 | 0 | 1 | 695847698 | 702647001 | 2847719 | 3681 | 14 | 439512795051338333760093967351808/220900325772151636512988291410411 |
| 41 | 6 | 0 | 0 | 0 | 1 | 702647001 | 716194298 | 2837517 | 13883 | 14 | 36040049194209743368327705322848256/17892926387544282557552051604243291 |
| 21 | 5 | 0 | 0 | 0 | 1 | 716194298 | 743090427 | 2817589 | 33811 | 14 | 12306358261437473345282631085850624/5964308795848094185850683868081097 |
| 11 | 4 | 0 | 0 | 0 | 1 | 743090427 | 796138073 | 2779512 | 71888 | 14 | 38677125964517773370888269126959104/17892926387544282557552051604243291 |
| 3 | 2 | 0 | 0 | 0 | 1 | 796138073 | 1000000000 | 2777096 | 74304 | 20 | 1758051180205353335040375869407232/1727142961607133779782898091908343 |
