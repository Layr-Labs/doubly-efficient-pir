# Exact resource declarations

Let theta = (log_2 3)/2, irrational by unique factorization.
Use the rational alpha = a/b with

    a = 1692802933680684038723686761240097303856134035664445156711831788
    b = 2136079475584388374837405183669259626032564806512169789943947407

For x=2,3 put z=(x−1)/(x+1). Integrating the geometric
series and bounding the tail by its first denominator gives
l_x < ln x < u_x, with

    l_x = 2 sum_(j=0..259) z^(2j+1)/(2j+1)
    u_x = l_x + 2 z^521 / (521 (1−z^2)).

Cross multiplication yields c/d < l_3/(2u_2) < theta <
u_3/(2l_2) < alpha < 9/10, with

    c = 7633673516312465891798123406120530793166580938040326904271028005
    d = 9632623500983970158439143346154712425924639678645437237313009297

The outer fractions have determinant one. Their denominator
sum exceeds 10^64−1. Any intervening fraction's denominator
is their positive integer linear combination by cross differences.
Thus alpha is the least upper exponent with an allowed denominator.

State is at most n per role. Composition.md gives probes
O(n^theta (log_2 n)^(1−theta)). Message bits, online work,
and decoding cost O(n^theta poly(log_2 n)) by proof.md and
composition.md. Charged setup is O(n log_2 n) by setup.md.
The positive gap alpha−theta absorbs every fixed log power
since log log n = o(log n).

| Resource | Envelope | Index |
|---|---:|---:|
| T probes | n^alpha (log_2 n)^(-10000) | alpha |
| S maximum state | n | 1 |
| C message bits | n^alpha (log_2 n)^(-10000) | alpha |
| P setup work | n log_2 n | 1 |
| U online server work | n^alpha (log_2 n)^(-10000) | alpha |
| L client work | n^alpha (log_2 n)^(-10000) | alpha |

The log estimate gives the indices.
One query and one reply per role.
