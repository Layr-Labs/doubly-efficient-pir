# Compact chunk parameters for the regional spectral reply

Use the same coefficient alphabet, block dimension
$h=b-2s$, block size $D=2^h$ and $\nu=2^{2s}$ as in
spectral-palette.md. In an additional palette trial, put
\[
 \begin{split}
 u &= \lceil\log_2(r+2)\rceil,\qquad
 t=12+\lceil\log_2 u\rceil,\qquad J=2^t,\\
 k' &= 2s+t,\qquad G'=2^{k'}=\nu J,\\
 u_b &= \lceil\log_2(b+1)\rceil,\qquad
 \lambda'=4(J+s+u_b),\qquad L'=2^{\lambda'} .
 \end{split}
\]
Compute $a',H',K'$ by the same exact formulas as $a,H,K$
in spectral-palette.md using $G',\lambda'$.
Apply that document's region, bank and field guards to
these primed parameters. The coefficient rank encoding,
greedy row assignment, address layouts, row padding,
and all emitted state fields are defined by the same
algorithms with the primed dimensions. For this trial
use only the regional spectral reply in regional-replies.md,
with $g'=h+k'=b+t$ and $m'=g'+\lambda'$ and the primed
table quantities in its formulas. All of its exact code,
rank and charged-metadata guards still apply.

For each component that uses the original palette
layout in the base main plan, compare its complete
raw-plus-spectral integer certificate against this
additional trial and that in fixed-candidate-ratio.md if
available. Choose the smallest, with ties in favor of the
base trial, then this compact trial. The result
is the mixed main plan, with the same data partition
and possibly different palette array dimensions.
The base main plan is also considered in the global
minimum. Apply the exact $S_1\le n+\tau(n)$ state
test separately to both, since their metadata lengths
can differ. There is no additional copy of any state.
Only the selected layout is constructed.

## Storage and charged generation of the primed palette

The same fractional candidate-count argument gives
$K'\le4(\lambda'+1)2^{2J}$. Thus
\[
 \frac{\nu K'b}{L'}
 \le 4(\lambda'+1)2^{-2J-2s-3u_b}=o(1).
\]
Here $b\le 2^{u_b}$ and the inequality allows unused
dictionary rows. The chunk index term satisfies
\[
 \frac{\nu H'}{G'}
 \le \nu\log_2\frac{\nu}{\nu-1}
           +\frac{\log_2(\lambda'+1)+2}{J}
 \le \frac1{\ln2}+\frac1{4096}+o(1).
\]
Indeed $J\ge4096u$, $\lambda'=O(r)$, and
$\log_2(\lambda'+1)\le \log_2 r+O(1)$.
Also $J=\Theta(\log r)$, $H'=\Theta(J)$
by the same counting estimate and the lower
$\nu\log_2(\nu/(\nu-1))\ge1/\ln2$.
All errors are uniform across $R\le b<2R$.
The resulting metadata per coefficient is bounded
by $(1/\ln2+1/4096+o(1))2^{-b}$.

For the allowance in proof.md one may use
\[
 \ln2 >
  2\sum_{j=0}^3\frac{1}{(2j+1)3^{2j+1}}
       =\frac{53056}{76545},\qquad
 \frac{76545}{53056}+\frac1{4096}<\frac{1443}{1000}.
\]
The first inequality follows from the positive
series for $2\operatorname{arctanh}(1/3)$.
Thus the uniform weighted-volume proof handles
any mixture of primed and original components,
with the same exact allowance and the same eventual
canonical short-cube count.

The local dimensions, integer power bit lengths and
banks still fit their guards eventually:
$h+k'+\lambda'=O(r)$ and
$L'G'D(b+1)=2^{O(r)}$, which obey the bounds in
proof.md and spectral-palette.md for
$p\ge\lceil\ell/2\rceil$. In particular this is
polynomial in $\ell$. Apply the same charged histogram
and greedy row generation to each chosen primed region.
Its per-record bound uses $K'\nu=2^{O(s+\log r)}$
in place of the original $2^{O(B_*)}$ factor.
All code trials and comparisons are charged public
planning, of the same asymptotic order already proved.
Only the selected arrays take preprocessing on
database values.

## Sharper local spectral certificate

The exact regional charge applies with
\[
 e'_g=\sqrt{H'/b}(2/3)^{g'/2},\qquad
 e'_m=\sqrt{K'G'}(2/3)^{m'/2}.
\]
By the logarithm comparisons for the two balances,
the nested rank guards pass eventually. In detail,
$2c'_g=g'\log_2(8/3)-\log_2(H'/b)+O(1)$.
Both terms give a positive result of order $b$,
and $c'_g\le g'$ eventually. The corresponding
formula for $2c'_m$ uses
$m'\log_2(8/3)-\log_2(K'G')+O(1)$.
Subtracting the two unclipped logarithms gives
\[
 \lambda'\log_2(8/3)-\log_2(K'G')+\log_2(H'/b).
\]
It is positive of order at least $J+s$: the first
term is greater than $4(J+s+u_b)$,
$\log_2(K'G')\le2(J+s)+O(\log r)$,
and $\log_2(H'/b)\ge-O(\log r)$, while
$s=\Omega(r/\log r)$. Thus $c'_g\le c'_m\le m'$
and both are $O(r)=o(\ell)$. This verifies their
position relative to $d$ and both exponent
guards, uniformly on large palette components.

Since $1-2\log_2(3/2)<0$, the bound
\[
 \log_2\frac{e'_m}{e'_g}
  =\tfrac12\log_2(K'G'b/H')
       -\tfrac{\lambda'}2\log_2(3/2)
  \le(1-2\log_2(3/2))(J+s)+O(\log r)
\]
follows from the same estimates and the formula for
$\lambda'$. Hence $e'_m=o(e'_g)$.
Also $b(e'_g+e'_m)=o(1)$, so the exact metadata guard
in regional-replies.md passes. The raw-volume guard
passes by its expectation argument with these errors.

For the original regional reply $H=\Theta(2^s)$
and $g=b+s$, so its dominant balanced correction
scale is
$\Theta(b^{-1/2}(2/3)^{b/2}2^{\xi s})$.
Here $H'=\Theta(2^t)$ and $g'=b+t$, giving
\[
 e'_g+e'_m
   =O\bigl(b^{-1/2}(2/3)^{b/2}(\log r)^\xi\bigr).
\]
Its ratio to the original regional scale is
$O(2^{-\xi(s-t)})=o(1)$. The comparison is a proved
upper-certificate improvement at a palette component.
The exact minimum also retains the original trial,
whose particular realized raw volume can be smaller.

At all sufficiently large lengths the mixed plan
passes the exact state test and includes this trial
in every eligible palette component. Its public
certificate for each such component is at most
\[
 bM^\theta\bigl(z+z^{-1}+3\sqrt2(e'_g+e'_m)\bigr).
\]
The mixed plan's probe certificate also never exceeds
the base plan's certificate component by component. Thus the estimate applies to the
selected main plan, including when the base ties it.
The additional plan preserves the all-length finite
bounds, leading term, exact complete-view privacy,
and the six charged joint envelopes.
