# Exact phase bounds with both occupancy endpoints

The witnesses use rectangles described by
\[
  (u,z)\in[q/2^d,(q+1)/2^d)
             \times[1+r/2^e,1+(r+1)/2^e).
\]
They lie in $[1/2,1)\times[1,2)$ and are disjoint.
On the grid of width $2^{-17}$ and height $2^{-12}$,
their cell counts sum to 268435456, the full domain.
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
A branch from the rational table in scalable-packed.md at occupancy $U$
contributes on the common $N^\theta$ scale
\[
 \frac{A\kappa_0 U(2/3)^t2^{-k}/z+B\,2^{k-t}z}{\sqrt3}.
\]
Put $U=1$ for each pure component and use the
tabled occupancy for each fixed padded component.
Subdivide at the active branch switches; their clipped
squared phase coordinates multiply the listed
switch by $\kappa_0 U(4/3)^t4^{-k}$.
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
$(2.55286)b^{d+1}/(1-b)$ for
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
 \frac{a_0+A\kappa_0 U_i(2/3)^t2^{-k}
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
Every row has $2851300-Y>0$ with minimum 2.
This proves the eventual $2.8513 n^\theta$
upper across all the witnessed choices.
All the computations are rational, with
square-root roundings checked by adjacent
integer squares.

| $q$ | $d$ | $r$ | $e$ | $\ell$ | $j$ | $B_0$ | $B_1$ | $Y$ | Margin | $c$ | $v_*$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 6 | 0 | 0 | 0 | 0 | 577349911 | 591602331 | 2776577 | 74723 | 4 | 10000001/5527242 |
| 33 | 6 | 0 | 0 | 0 | 6 | 591602331 | 605765363 | 2700075 | 151225 | 23 | 10000001/5527242 |
| 17 | 5 | 0 | 0 | 0 | 5 | 605765363 | 633835750 | 2770700 | 80600 | 24 | 10000001/5527242 |
| 18 | 5 | 0 | 0 | 0 | 4 | 633835750 | 661584150 | 2844860 | 6440 | 19 | 10000001/5527242 |
| 76 | 7 | 0 | 2 | 0 | 4 | 661584150 | 668473381 | 2824198 | 27102 | 11 | 25/16 |
| 304 | 9 | 4 | 4 | 0 | 4 | 661584150 | 663308212 | 2844248 | 7052 | 5 | 441/256 |
| 304 | 9 | 10 | 5 | 0 | 1 | 661584150 | 663308212 | 2849882 | 1418 | 1 | 1849/1024 |
| 4864 | 13 | 22 | 6 | 3 | 0 | 661584150 | 661691938 | 2849035 | 2265 | 2 | 10000001/5527242 |
| 4865 | 13 | 22 | 6 | 3 | 13 | 661691938 | 661799722 | 2849093 | 2207 | 2 | 10000001/5527242 |
| 2433 | 12 | 22 | 6 | 0 | 1 | 661799722 | 662015275 | 2850948 | 352 | 1 | 7569/4096 |
| 1217 | 11 | 22 | 6 | 0 | 1 | 662015275 | 662446328 | 2850576 | 724 | 1 | 7569/4096 |
| 609 | 10 | 22 | 6 | 0 | 1 | 662446328 | 663308212 | 2849835 | 1465 | 1 | 7569/4096 |
| 2432 | 12 | 46 | 7 | 3 | 0 | 661584150 | 661799722 | 2846757 | 4543 | 1 | 7569/4096 |
| 2433 | 12 | 46 | 7 | 3 | 12 | 661799722 | 662015275 | 2846762 | 4538 | 1 | 7569/4096 |
| 1217 | 11 | 92 | 8 | 0 | 1 | 662015275 | 662446328 | 2850988 | 312 | 1 | 121801/65536 |
| 1217 | 11 | 93 | 8 | 3 | 11 | 662015275 | 662446328 | 2850111 | 1189 | 1 | 121801/65536 |
| 609 | 10 | 46 | 7 | 0 | 1 | 662446328 | 663308212 | 2850674 | 626 | 1 | 30625/16384 |
| 1216 | 11 | 47 | 7 | 3 | 0 | 661584150 | 662015275 | 2849293 | 2007 | 1 | 30625/16384 |
| 1217 | 11 | 47 | 7 | 3 | 11 | 662015275 | 662446328 | 2848746 | 2554 | 1 | 30625/16384 |
| 609 | 10 | 94 | 8 | 0 | 1 | 662446328 | 663308212 | 2851127 | 173 | 1 | 123201/65536 |
| 609 | 10 | 95 | 8 | 0 | 4 | 662446328 | 663308212 | 2850594 | 706 | 1 | 123201/65536 |
| 305 | 9 | 2 | 3 | 0 | 1 | 663308212 | 665031101 | 2850095 | 1205 | 5 | 121/64 |
| 153 | 8 | 2 | 3 | 0 | 1 | 665031101 | 668473381 | 2847096 | 4204 | 5 | 121/64 |
| 76 | 7 | 3 | 3 | 0 | 4 | 661584150 | 668473381 | 2850633 | 667 | 1 | 121/64 |
| 76 | 7 | 1 | 1 | 0 | 4 | 661584150 | 668473381 | 2845313 | 5987 | 12 | 40000004/12719955 |
| 77 | 7 | 0 | 0 | 0 | 4 | 668473381 | 675344068 | 2851214 | 86 | 27 | 10000001/5527242 |
| 39 | 6 | 0 | 0 | 0 | 4 | 675344068 | 689030952 | 2845747 | 5553 | 27 | 10000001/5527242 |
| 640 | 10 | 0 | 1 | 1 | 0 | 689030952 | 689884008 | 2847239 | 4061 | 2 | 9/4 |
| 641 | 10 | 0 | 1 | 1 | 10 | 689884008 | 690736788 | 2845297 | 6003 | 11 | 9/4 |
| 320 | 9 | 4 | 3 | 0 | 0 | 689030952 | 690736788 | 2847182 | 4118 | 2 | 169/64 |
| 320 | 9 | 5 | 3 | 0 | 1 | 689030952 | 690736788 | 2797867 | 53433 | 1 | 169/64 |
| 320 | 9 | 3 | 2 | 0 | 1 | 689030952 | 690736788 | 2758099 | 93201 | 1 | 49/16 |
| 321 | 9 | 0 | 2 | 0 | 1 | 690736788 | 692441521 | 2773939 | 77361 | 2 | 25/16 |
| 321 | 9 | 2 | 3 | 1 | 9 | 690736788 | 692441521 | 2837805 | 13495 | 5 | 121/64 |
| 321 | 9 | 6 | 4 | 1 | 9 | 690736788 | 692441521 | 2844851 | 6449 | 2 | 529/256 |
| 321 | 9 | 7 | 4 | 0 | 9 | 690736788 | 692441521 | 2845880 | 5420 | 1 | 529/256 |
| 321 | 9 | 4 | 3 | 0 | 9 | 690736788 | 692441521 | 2841860 | 9440 | 5 | 169/64 |
| 321 | 9 | 5 | 3 | 0 | 1 | 690736788 | 692441521 | 2796315 | 54985 | 1 | 169/64 |
| 321 | 9 | 3 | 2 | 0 | 1 | 690736788 | 692441521 | 2756263 | 95037 | 1 | 49/16 |
| 322 | 9 | 0 | 2 | 0 | 1 | 692441521 | 694145157 | 2770584 | 80716 | 2 | 25/16 |
| 322 | 9 | 2 | 3 | 0 | 1 | 692441521 | 694145157 | 2834077 | 17223 | 1 | 121/64 |
| 644 | 10 | 12 | 5 | 1 | 8 | 692441521 | 693293476 | 2850710 | 590 | 1 | 2025/1024 |
| 2576 | 12 | 26 | 6 | 1 | 0 | 692441521 | 692654536 | 2849507 | 1793 | 1 | 8281/4096 |
| 2577 | 12 | 26 | 6 | 1 | 12 | 692654536 | 692867533 | 2849600 | 1700 | 2 | 8281/4096 |
| 2578 | 12 | 52 | 7 | 1 | 8 | 692867533 | 693080513 | 2851085 | 215 | 1 | 32761/16384 |
| 2579 | 12 | 104 | 8 | 1 | 8 | 693080513 | 693293476 | 2851168 | 132 | 1 | 130321/65536 |
| 10316 | 14 | 105 | 8 | 1 | 8 | 693080513 | 693133756 | 2851226 | 74 | 1 | 32761/16384 |
| 10317 | 14 | 210 | 9 | 1 | 8 | 693133756 | 693186997 | 2851123 | 177 | 1 | 522729/262144 |
| 10317 | 14 | 422 | 10 | 1 | 8 | 693133756 | 693186997 | 2851244 | 56 | 1 | 2093809/1048576 |
| 10317 | 14 | 423 | 10 | 0 | 1 | 693133756 | 693186997 | 2851240 | 60 | 1 | 2093809/1048576 |
| 5159 | 13 | 420 | 10 | 1 | 8 | 693186997 | 693293476 | 2851285 | 15 | 1 | 2088025/1048576 |
| 10318 | 14 | 421 | 10 | 1 | 8 | 693186997 | 693240237 | 2851264 | 36 | 1 | 522729/262144 |
| 10319 | 14 | 421 | 10 | 0 | 1 | 693240237 | 693293476 | 2851256 | 44 | 1 | 2088025/1048576 |
| 5159 | 13 | 211 | 9 | 0 | 1 | 693186997 | 693293476 | 2851247 | 53 | 1 | 522729/262144 |
| 10312 | 14 | 106 | 8 | 1 | 11 | 692867533 | 692920780 | 2851034 | 266 | 1 | 131769/65536 |
| 10313 | 14 | 212 | 9 | 1 | 8 | 692920780 | 692974025 | 2851055 | 245 | 1 | 525625/262144 |
| 10313 | 14 | 426 | 10 | 1 | 8 | 692920780 | 692974025 | 2851182 | 118 | 1 | 2105401/1048576 |
| 10313 | 14 | 427 | 10 | 0 | 1 | 692920780 | 692974025 | 2851226 | 74 | 1 | 2105401/1048576 |
| 5157 | 13 | 424 | 10 | 1 | 8 | 692974025 | 693080513 | 2851209 | 91 | 1 | 2099601/1048576 |
| 10314 | 14 | 425 | 10 | 1 | 8 | 692974025 | 693027270 | 2851195 | 105 | 1 | 525625/262144 |
| 10315 | 14 | 425 | 10 | 0 | 1 | 693027270 | 693080513 | 2851230 | 70 | 1 | 2099601/1048576 |
| 5157 | 13 | 213 | 9 | 0 | 1 | 692974025 | 693080513 | 2851227 | 73 | 1 | 525625/262144 |
| 2578 | 12 | 107 | 8 | 0 | 1 | 692867533 | 693080513 | 2851227 | 73 | 1 | 131769/65536 |
| 2579 | 12 | 53 | 7 | 0 | 1 | 693080513 | 693293476 | 2851234 | 66 | 1 | 32761/16384 |
| 5152 | 13 | 27 | 6 | 1 | 0 | 692441521 | 692548031 | 2848840 | 2460 | 1 | 529/256 |
| 5153 | 13 | 27 | 6 | 1 | 13 | 692548031 | 692654536 | 2848928 | 2372 | 1 | 529/256 |
| 2577 | 12 | 27 | 6 | 0 | 1 | 692654536 | 692867533 | 2851246 | 54 | 1 | 8281/4096 |
| 1289 | 11 | 27 | 6 | 0 | 1 | 692867533 | 693293476 | 2850942 | 358 | 1 | 8281/4096 |
| 2580 | 12 | 12 | 5 | 0 | 1 | 693293476 | 693506422 | 2850812 | 488 | 1 | 2025/1024 |
| 5160 | 13 | 208 | 9 | 1 | 8 | 693293476 | 693399951 | 2851220 | 80 | 1 | 519841/262144 |
| 20640 | 15 | 209 | 9 | 1 | 8 | 693293476 | 693320095 | 2851238 | 62 | 1 | 130321/65536 |
| 41282 | 16 | 209 | 9 | 1 | 8 | 693320095 | 693333405 | 2851274 | 26 | 1 | 130321/65536 |
| 41283 | 16 | 418 | 10 | 1 | 8 | 693333405 | 693346714 | 2851193 | 107 | 1 | 2082249/1048576 |
| 41283 | 16 | 419 | 10 | 0 | 1 | 693333405 | 693346714 | 2851298 | 2 | 1 | 2082249/1048576 |
| 10321 | 14 | 836 | 11 | 1 | 8 | 693346714 | 693399951 | 2851277 | 23 | 1 | 8323225/4194304 |
| 20642 | 15 | 837 | 11 | 1 | 8 | 693346714 | 693373333 | 2851263 | 37 | 1 | 2082249/1048576 |
| 20643 | 15 | 837 | 11 | 0 | 1 | 693373333 | 693399951 | 2851286 | 14 | 1 | 8323225/4194304 |
| 10321 | 14 | 419 | 10 | 0 | 1 | 693346714 | 693399951 | 2851279 | 21 | 1 | 2082249/1048576 |
| 20644 | 15 | 208 | 9 | 1 | 8 | 693399951 | 693426569 | 2851290 | 10 | 1 | 519841/262144 |
| 82580 | 17 | 416 | 10 | 0 | 1 | 693426569 | 693433224 | 2851104 | 196 | 1 | 2076481/1048576 |
| 82580 | 17 | 834 | 11 | 1 | 8 | 693426569 | 693433224 | 2851251 | 49 | 1 | 8311689/4194304 |
| 82580 | 17 | 1670 | 12 | 1 | 8 | 693426569 | 693433224 | 2851280 | 20 | 1 | 33258289/16777216 |
| 82580 | 17 | 1671 | 12 | 0 | 1 | 693426569 | 693433224 | 2851278 | 22 | 1 | 33258289/16777216 |
| 82581 | 17 | 416 | 10 | 0 | 1 | 693433224 | 693439878 | 2851089 | 211 | 1 | 2076481/1048576 |
| 82581 | 17 | 834 | 11 | 1 | 8 | 693433224 | 693439878 | 2851269 | 31 | 1 | 8311689/4194304 |
| 82581 | 17 | 835 | 11 | 0 | 1 | 693433224 | 693439878 | 2851292 | 8 | 1 | 8311689/4194304 |
| 41291 | 16 | 208 | 9 | 0 | 1 | 693439878 | 693453187 | 2851294 | 6 | 5 | 412910041291/208403718144 |
| 10322 | 14 | 209 | 9 | 0 | 1 | 693399951 | 693453187 | 2851293 | 7 | 1 | 519841/262144 |
| 10323 | 14 | 104 | 8 | 0 | 1 | 693453187 | 693506422 | 2851274 | 26 | 5 | 34410003441/17366976512 |
| 2580 | 12 | 105 | 8 | 0 | 1 | 693293476 | 693506422 | 2851267 | 33 | 1 | 130321/65536 |
| 2580 | 12 | 53 | 7 | 0 | 1 | 693293476 | 693506422 | 2850933 | 367 | 1 | 32761/16384 |
| 2580 | 12 | 27 | 6 | 0 | 1 | 693293476 | 693506422 | 2850334 | 966 | 1 | 8281/4096 |
| 2581 | 12 | 6 | 4 | 0 | 1 | 693506422 | 693719351 | 2851193 | 107 | 5 | 25810002581/13025232384 |
| 1291 | 11 | 6 | 4 | 0 | 1 | 693719351 | 694145157 | 2850870 | 430 | 5 | 12910001291/6512616192 |
| 322 | 9 | 7 | 4 | 0 | 1 | 692441521 | 694145157 | 2850641 | 659 | 5 | 529/256 |
| 322 | 9 | 1 | 1 | 0 | 1 | 692441521 | 694145157 | 2850694 | 606 | 5 | 1610000161/707487024 |
| 323 | 9 | 0 | 0 | 0 | 1 | 694145157 | 695847698 | 2850225 | 1075 | 14 | 3230000323/1628154048 |
| 81 | 7 | 0 | 0 | 0 | 1 | 695847698 | 702647001 | 2847649 | 3651 | 14 | 270000027/135679504 |
| 41 | 6 | 0 | 0 | 0 | 1 | 702647001 | 716194298 | 2837448 | 13852 | 14 | 410000041/203519256 |
| 21 | 5 | 0 | 0 | 0 | 1 | 716194298 | 743090427 | 2817519 | 33781 | 14 | 70000007/33919876 |
| 11 | 4 | 0 | 0 | 0 | 1 | 743090427 | 796138073 | 2779443 | 71857 | 14 | 110000011/50879814 |
| 3 | 2 | 0 | 0 | 0 | 1 | 796138073 | 1000000000 | 2776961 | 74339 | 20 | 10000001/9826208 |
