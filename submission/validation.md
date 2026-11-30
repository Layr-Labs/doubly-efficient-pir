# Deterministic replay

Run replay.py for arithmetic, packed words and masks.
Use compact_span_no_stripe_replay.py on full bins and tails;
the compact_span_large_coded_replay.py dispatch lists flags.

Use --rank-twelve-q58-tight-prefix-only. Exact split raw counts
sum to 25709074687828. The literal target omits 14147985115144,
leaving 288216228166596600 fields. The terminal cap, reserve and
debit are 262131, 378215 and 10863455. Shorten by exactly eight.

Independent first-three-coordinate split counts, in mask order:

    8621558581876 3767338381424 3838889149688 1583530150808
    3816618914872 1612069619296 1601995395608 867074494256
Use --rank-thirteen-exact-raw-only for rank13 at q58 and q59.

Literal raw and omitted counts at rank thirteen, respectively:

    q58   61398867163192   33941282949614
    q59   89967499667476   49041421930550

The addressed fixtures use the two actual syndromes.
Use --rank-thirteen-tight-prefix-only for terminal savings of eight and seven.
Use --rank-thirteen-60-certified for the q60 lower T,C
certificate, right cap n and reduced physical fixture.


The evaluated q60 raw lower counts are ordered by ranks
d0−1 through d0+3 for each possible predecessor dimension:

    54: 902649508872 2389837302296 5601103965468 13020103264440 28211071809954
    55: 1298655887600 3475383614048 8212645976488 19253919639526 42136397598728
    56: 1874154196440 5038892356648 11972980668448 28392131731032 62770980965650
    57: 2705221406376 7331711525968 17567953839544 41792100434558 93302632085496
    58: 10601878277552 25691951021420 61329859720048 138403298925248 301068665350490

The minimum whole probe and wire floor is 15657893317450692
at q58,d12,width163. At n48422703193487573021 the candidate
T,C,R are 11586521082971541,11586521071583475,48422657013999584644.
The raw upper is 135132060968083; kept-length upper is
1152920405095219200. Right storage is below n.
Use --rank-thirteen-Q-sized-structural at Q=61..76.
At Q=61 this also runs the sized head at q60.
For q128 at tail29, CRT gives raw upper
1616825840338406823134058512384 and odd union lower
829100341660915454604665524104. Limiting p126 rank28
width435 gives floor740137957016881891587849319988640,
above 735617106537645687203295875941751 probes.
For q129 at tail29, raw upper2403184684896341384031851511808,
odd union lower1232880705643424711302483629986. The floor
1502394979415877494878324021953952 exceeds
1392427233026161602156607993660791 probes.
For fast exact evaluation use f(a)=sqrt(2)^|Z_a|.
Then f(a)f(b)f(a+b)=(sqrt(2)^p)2^|Z_a intersect Z_b|.
The ordered raw sum is sum W(f)^3/(N sqrt(2)^p),
N=2^k. Remove three axes (restore twice the origin).
For odd pairs replace two W(f) by (W(f)(u)-W(f)(u+z))/2
and remove the diagonal. Halve each sum. The three CRT
primes 2199023261441,8796093025793,35184372095233 have
product above A(2^k-2)/2 and J(2^(k-1)-1)/2.
At q129 rank27, raw upper5132929068241631832023247093760
and omission lower2622696307179958472359357869727 give
1132591993076154987619116680070519 probes at tail29.
The bounded 32-word chart has 25 nonraw planes with
eight spectral positions each and 27 distinct slots.
The 64-word chart uses 56 nonraw planes and 60 distinct
stored frequencies with 16 selected per nonraw query.
The dimension-eleven plane branch verifies all 2024
triple XORs and leaves frequencies 0, 1 and 2 unused.
Four rank-three rows use exact type-span counts
with no raw stripe. Record every addressed charge.

## Completed bounded plane audit

The executed admission returned the rows below, with q followed
by raw offsets, checked nonraw masks, retained fields and fields
per full reply. No nonraw mask failed, and all selected frequencies
satisfy the appropriate retention test.

```
(5, 7, 25, 27, 8)
(6, 8, 56, 60, 16)
(7, 12, 116, 125, 32)
(8, 15, 241, 253, 64)
(9, 19, 493, 509, 128)
(10, 23, 1001, 1021, 256)
(11, 24, 2024, 2045, 512)
```

Exact rank-three geometry also returned $(|E|,|F|)$ pairs
(120,89), (164,111), (232,173), (308,235) at q=10,11,12,13.
Finite tail recursion uses one full mask pair and
public packed-state boundaries, including nested heads.
