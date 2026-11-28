# Exact structured resource declarations


Distinct prime powers imply $\theta=(\log_2 3)/2$ is irrational. Use
\[
 \alpha=
 \frac{1692802933680684038723686761240097303856134035664445156711831788}
      {2136079475584388374837405183669259626032564806512169789943947407}
 >\theta .
\]
Here is an exact comparison certificate. For $x=2,3$,
put $z_x=(x-1)/(x+1)$ and
\[
 l_x=2\sum_{j=0}^{259}\frac{z_x^{\,2j+1}}{2j+1},
 \qquad u_x=l_x+\frac{2z_x^{521}}{521(1-z_x^2)}.
\]
The integrated geometric series gives
$l_x<\ln x<u_x$ by termwise comparison of the positive
tail with its first denominator. The following comparisons
are of integers after clearing denominators:
\[
 \frac{7633673516312465891798123406120530793166580938040326904271028005}
      {9632623500983970158439143346154712425924639678645437237313009297}
 <\frac{l_3}{2u_2}<\frac{u_3}{2l_2}<\alpha<\frac9{10}.
\]
Compute these sums by successive multiplication of $z_x^{2j+1}$
by $z_x^2$ and cross multiply. The lower outer fraction and
$\alpha$ have determinant one and denominator sum
$11768702976568358533276548529823972051957204485157607027256956704$,
above $10^{64}-1$. The denominator of any intervening rational
is the sum of the two denominators weighted by its positive
integer cross-differences. Thus $\alpha$ is the least allowed
rational upper exponent.

The positive gap $\alpha-\theta$ absorbs each fixed log power.
States are linear in $n$. The public selector supplies the finite
envelope and eventually chooses the main setup with
$O(n\ell/\log_2\ell)$ work. The six bounds for the same protocol
are inside big-O.

| Resource | Upper envelope | Exact growth index |
|---|---:|---:|
| $T$ total server bit probes | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $S$ maximum persistent server bits | $n$ | $1$ |
| $C$ total message bits | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $P$ total preprocessing bit operations | $n\log_2 n$ | $1$ |
| $U$ total server online bit operations | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $L$ client bit operations | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |

The four resources at $\alpha$ have direct exponent $\theta$
up to fixed polylogarithmic factors by proof.md and its setup,
layout, address and decoding proofs. Fixed log factors have log
$o(\log_2 n)$, giving the declared indices. The uniform one-round
protocol uses one query and reply per role.

## Public checks for the finite parameter tables

Before comparing bounded omission and shifted-label trials,
verify their algebraic and packing conditions by exact arithmetic
from the public tuple. The tests depend only on public dimensions
and candidate parameters. They apply before any data-dependent
search. Require all tests used in proving the candidate's
bounds, and use an entry only if it passes.

Check named field characteristics by trial division through their
integer square roots. For monic $f$ of degree $d$, compute
$u_0=X$, $u_{i+1}=u_i^p\bmod f$ by repeated squaring and coefficient
reduction mod $p$. Require $u_d=X$ and
$\gcd(f,u_{d/q}-X)=1$ for each prime divisor $q$ of $d$.
Indeed $X^{p^j}-X$ has exactly the monic irreducible factors with
degree dividing $j$, each once. Thus all factors of $f$ have degree
$d$ and $f$ is irreducible. Test also $p^d\ge D$ and any CRT
product and reductions at their specified moduli.
For quadratic trace extensions use the least nonsquare, with
$p$ odd and the Euler power test. For a scalar subgroup check
$D\mid(p-1)$ and use its power of a primitive element found by
the order test for each prime factor of $p-1$. Require $r\le p$,
$r\equiv0,1\pmod D$, $V_s\le p^e$ and $V_s\equiv1\pmod D$.

Here are the polynomial checks for the fixed extension fields. Integers
encode coefficients in base $p$, constant first. Entries $j:u_j$
are the intermediate remainders at all required gcd tests. Every
such gcd is one by Euclidean division, and every final remainder
encodes $X$ as $p$.

| $p$ | $f$ | $j:u_j$ |
|---:|---:|---|
|2|7|1:3|
|2|515|3:256|
|2|1033|2:16, 5:310|
|2|4105|4:144, 6:1152|
|2|32771|3:256, 5:20|
|2|65607|8:15213|
|3|734|2:189, 3:215|
|3|2206|1:27|
|3|6572|4:6|
|5|15632|2:5555, 3:4955|
|5|78131|1:3125|
|19|362|1:342|
|19|6879|1:6370|
|29|24422|1:19290|
|29|707283|2:812|
|113|12772|1:12656|
|113|1443011|1:1046095|
|257|66052|1:65792|
|683|466490|1:465806|

For omission banks recompute the block and clique tuple counts,
their vacancy lower bounds and the escape clique cover. Require
$2|U|\le h$. For the signed moment, form $F(0),\ldots,F(h)$ and take successive forward
differences, using the first element at each step as $c_j$.
Evaluate the displayed run recurrence and sum in rationals.
Require every chosen escape cap at least the floor of the relevant
expected miss upper bound. Recompute the maximum reserve from
the class sizes and the stated joint cap, and require the advertised
reserve at least that maximum. Check all word and count fields by
integer radix sizes. For example the shared $r=8185$ bank at
$N=512$ gives $11<2N(1-L)<12$, cap 11, escape radix
374718760, and exact addressed reserve 14585. At $r=6840$ the
corresponding interval is $(17,18)$ and whole reserve 14448.

For shifted palettes recompute the signed factorial means from the
specified polynomials, multiplying through denominator powers
or using exact fractions. For entropy rows round the resulting
category masses by the stated rule. Check positivity, unit total,
and each proposed fee by its integer power inequality. Compare
the signed linear cost with the mean using the required endpoint
for its sign. Check $U<P$ for a no-terminal penalty, and use
$\lceil U/16384\rceil$ for the combined rank and excess-charge
width. Recompute counts, seed radices, and header sums including
secondary and escape fields. Require every advertised budget to
cover these exact widths, and each funded layout to fit its state
limit. The penalty checks and width maxima certify capacity for
every database. Bounds on nested instance sizes use the full public
range stated in their branch. Count reconstruction and offset
computations use the resulting fixed public widths.

| Shift case $(h,r,k)$ | $\lfloor U\rfloor$ | Combined rank budget | Header |
|---|---:|---:|---:|
|13,16,48|403438008|24624|26760|
|14,32,96|249022034|15200|20229|
|11,1024,172 per phase|535524131|32686|41006|
|15,128,92|77196490|4712|9976|
|15,192,80|75345514|4599|9161|
|16,768,118|92522647|5648|12430|
|9,192,60|19550530|1194|2287|
|10,256,112|29760542|1817|3655|
|12,224,64|19838747|1211|3384|
|15,224,64|19975815|1220|4970|
|9,192,60 binary|19921236|1216|1888|
|10,256,110 binary|18225125|1113|2235|
|12,224,64 binary|19880657|1214|2138|
|15,224,64 binary|19979491|1220|2336|
|15,256,80 binary|73081474|4461|5871|
|16,1024,118 binary|39074408|2385|4377|

The 57-bit escape stores four radix-$16385$ digits,
and $16385^4<2^{57}$. In the variable tier row the two-bit excess is
already included in $U$. The finite checks and searches have
bounded parameter sizes, with arithmetic and addresses charged.
The asymptotic menu, its selected code and all six joint
bounds are as above.

### Exact finite lane capacities

For Ten and later 512-key shared rows the same signed
moment calculation gives
$1129781/10^8<1-L<1129782/10^8$ at $r=8185$.
The following maxima maximize the two addressed widths
at all integer allocations of their joint cap. The
support and occupied counts sum over both roles.

| Widths | $N$ | Cap | Reserve | Support | Occupied |
|---|---:|---:|---:|---:|---:|
|20|2048|46|55359|46556|1796|
|20,20|4096|92|109708|93112|3592|
|22|8192|185|218427|129362|6452|
|22,22|16384|370|435842|258724|12904|
|24|32768|740|870672|498602|18984|
|22,18|8704|196|232003|144646|7000|
|22,20|10240|231|272775|175918|8248|
|22,20,18|10752|242|286351|191202|8796|
|22,20,20|12288|277|327124|222474|10044|
|22,22,18|16896|381|449418|274008|13452|
|22,22,20|18432|416|490190|305280|14700|
|22,22,22|24576|555|653258|388086|19356|

Compute each support by the ternary transform and
sum $3^{s-\operatorname{wt}(j)}$ for each selected class
at $s$ factors. Take the specified high-coordinate image
of the included original keys and count its distinct
values for the occupied words. This calculation precedes
any database operations.

For the tiered bank the earlier four prefix bounds give
$\mu=250519/20000$ with the stated entropy weights.
For instance $N=8192,24576,32768$ give
$R=206344,616802,822035$. The directory bound applies to
the sum of both metadata lengths.

At 32 and 64 slots the fee means are
$784574003/64000000$ and $24416263/2000000$,
with seed widths 2405 and 4434. At $N=8192,10240$ the
32-slot reserves are 203369, 253582, and at $N=32768$ the
64-slot reserve is 804636.

The regularized binary score floors 16591761 and 38407513
give combined rank widths 1013 and 2345 and total headers
2075 and 4164. The three-phase prime row gives $H=147981$
including the full subordinate reserve.

For the funded tier variant at $n=85000000,100000000,180000000$,
respectively $\lfloor\tau(n)\rfloor=11978,6405,25365$.
The three shown 32-slot reserves are $215923,253582,454441$.
The right metadata including IDs uses at least $12N$ bits, so
even at these allowances its left counterpart fits the
shorter reserve. The allowance proof uses joint widths per
seed and does not rely on an average space bound.
