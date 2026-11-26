# Exact structured resource declarations


The mathematical exponent $\theta$ is irrational:
$\log_2 3$ cannot be rational since positive integer
powers of two and three are never equal. Use the exact
rational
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
One reproducible verification is to compute each sum in
rational arithmetic, updating $z_x^{\,2j+1}$ by
multiplication by $z_x^2$, then cross multiply the
listed fractions. The product determinant of the outer
lower and upper fractions, upper numerator times lower
denominator minus lower numerator times upper denominator,
is one. Their denominators add to
$11768702976568358533276548529823972051957204485157607027256956704$,
which exceeds $10^{64}-1$. Any rational strictly between
two determinant-one neighbors has denominator at least
their denominator sum, since its positive integer
cross-differences with the neighbors multiply the two
denominators and add to its denominator. This also makes
$\alpha$ the least rational upper exponent with the
allowed denominator length.

The strictly positive gap $\alpha-\theta$ absorbs any
fixed power of $\log_2 n$ in an upper envelope. For persistent state, $\lambda=\log_2(3/2)$
satisfies $1/\lambda<171/100$ by $3^{171}>2^{271}$.
The fixed positive gap absorbs the $o(1)$
exponent from the designated prefix.
Use log power $171/100$ for storage.
The common suffix transforms and their
$p^{o(1)}$ multiplicities give actual setup
$O(n(\log_2 n)^{2+o(1)})$; use $201/100$.
Thus
the following are the six full upper bounds for the
same protocol; the table entries are inside big-O:

| Resource | Upper envelope | Exact growth index |
|---|---:|---:|
| $T$ total server bit probes | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $S$ maximum persistent server bits | $n(\log_2 n)^{171/100}$ | $1$ |
| $C$ total message bits | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $P$ total preprocessing bit operations, including the Walsh query modes | $n(\log_2 n)^{201/100}$ | $1$ |
| $U$ total server online bit operations | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $L$ client bit operations | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |

The component, layout, and rate proofs give the direct
bounds for this submitted implementation. The structured forms use the exact
rational growth-index grammar. For each
rational envelope, the logarithm of its fixed log factor
is $o(\log_2 n)$, giving the exact stated index. The
protocol is uniform, uses one query and reply per role
in one round, and proves no constant-probe milestone.


