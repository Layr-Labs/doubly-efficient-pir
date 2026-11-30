# Exact structured resource declarations


$\theta=(\log_2 3)/2$ is irrational by prime powers. Use
\[
 \alpha=
 \frac{1692802933680684038723686761240097303856134035664445156711831788}
      {2136079475584388374837405183669259626032564806512169789943947407}
 >\theta .
\]
For $x=2,3$ put $z_x=(x-1)/(x+1)$ and
\[
 l_x=2\sum_{j=0}^{259}\frac{z_x^{\,2j+1}}{2j+1},
 \qquad u_x=l_x+\frac{2z_x^{521}}{521(1-z_x^2)}.
\]
Integrated geometric series gives $l_x<\ln x<u_x$ by
bounding the positive tail with its first denominator.
Clear denominators for integer comparisons:
\[
 \frac{7633673516312465891798123406120530793166580938040326904271028005}
      {9632623500983970158439143346154712425924639678645437237313009297}
 <\frac{l_3}{2u_2}<\frac{u_3}{2l_2}<\alpha<\frac9{10}.
\]
Successive powers by $z_x^2$, compare by cross products.
Lower outer fraction and $\alpha$ have determinant one and denominator
sum $11768702976568358533276548529823972051957204485157607027256956704$
above $10^{64}-1$. Any intervening denominator is their weighted sum
with positive integer cross-differences, so $\alpha$ is the least allowed upper exponent.

The positive gap between \(\alpha\) and \(\theta\) absorbs every
fixed logarithmic power: \(k\log_2\log_2 n<(\alpha-\theta)\log_2 n\)
eventually for each fixed \(k\). The public layout in proof.md
and the fallback exact head/suffix composition have persistent state at most \(n\) on each role. The funded bitmap and bucketed sentinel records give the explicit
probe bound in composition.md of \(O(n^\theta(\log_2 n)^{1-\theta})\). Exact public pricing and online decoding cost \(O(n^\theta\operatorname{poly}(\log_2 n))\) bit work.
The conservative preprocessing accounting is \(O(n(\log_2 n)^2)\).

| Resource | Upper envelope | Exact growth index |
|---|---:|---:|
| $T$ total server bit probes | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $S$ maximum persistent server bits | $n$ | $1$ |
| $C$ total message bits | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $P$ total preprocessing bit operations | $n(\log_2 n)^2$ | $1$ |
| $U$ total server online bit operations | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $L$ client bit operations | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |

The four $\alpha$ resources have direct exponent $\theta$ up to
fixed log powers by the linked proofs. Log of a fixed log power is
$o(\log_2 n)$, yielding these indices. One query/reply per role.


The finite packed Gold option uses at most 38n bits per role,
76n together, across its fixed length windows. It charges
both spectra and all stored layouts. The supported storage
envelope n holds for every n at n>=9*2^20. As the option has
only fixed lengths, it preserves every stated eventual
envelope, with all bit costs detailed in apn-packed-head.md and apn-three-bit-head.md.


The unpadded fixed prefix window in thin-head.md has at most
2n bits per role and 4n combined, under the same complete
T and C guard. Its finite extent preserves every eventual envelope.
Padded thin offers have at most 38n per role and 76n combined.
The extension in thin-extended.md has the same pointwise
finite state caps and preserves all six eventual envelopes.

Reciprocal chart in inverse-f64.md.

The Gold and reciprocal suffix composition is in apn-packed-head.md.
