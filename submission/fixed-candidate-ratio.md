# A palette with a fixed candidate ratio

The exact state allowance has room for a fixed large
candidate ratio $\nu_\circ=2^{16}$. Use it in a further
palette trial within the mixed main plan. Retain the odd
modulus $2^b+1$ and candidate labels $[0,2^b-1]$.
Require $b>16$ and use block dimension $h_\circ=b-16$
and block length $D_\circ=2^{h_\circ}$.
With $u_b=\lceil\log_2(b+1)\rceil$, put
\[
 \begin{split}
 v_b&=\lceil\log_2(u_b+1)\rceil,\qquad
 t_\circ=12+\lceil\log_2 v_b\rceil,\quad J_\circ=2^{t_\circ},\\
 k_\circ&=16+t_\circ,\qquad G_\circ=\nu_\circ J_\circ,\\
 \lambda_\circ&=4(J_\circ+8+u_b),\qquad L_\circ=2^{\lambda_\circ}.
 \end{split}
\]
Compute $a_\circ,H_\circ,K_\circ$, the layout guards,
and the greedy labels by substituting this geometry
in spectral-palette.md. This preserves the identity
$\nu_\circ D_\circ=2^b$ that supplies the ratio of
candidate labels to the maximum possible hits at a
block. The selection and padding proof is unchanged.
The index array, row dictionaries and ranked fields use
the stipulated geometry and exact widths.

Use the regional code and reply of regional-replies.md
with $g_\circ=b+t_\circ$, $m_\circ=g_\circ+\lambda_\circ$
and the new index and dictionary parameters. Its exact
allocation of bits, nested rank and work guards all
apply. This additional geometry can replace a component
of the base palette in the mixed plan only when its
exact certificate is smaller than the selected base
or compact component candidate. Retain the stated
complete-plan allowance test and the base plan.

## Storage, planning and local work

For this geometry the universal padded row count is
$K_\circ\le4(\lambda_\circ+1)2^{2J_\circ}$.
Thus its weighted dictionary term is
\[
 \frac{\nu_\circ K_\circ b}{L_\circ}
 \le 4(\lambda_\circ+1)2^{-2J_\circ-16-3u_b}
 =o(1).
\]
Its weighted index term satisfies
\[
 \frac{\nu_\circ H_\circ}{G_\circ}
 \le\nu_\circ\log_2\frac{\nu_\circ}{\nu_\circ-1}
            +\frac{\log_2(\lambda_\circ+1)+2}{J_\circ}
 \le\frac{\nu_\circ}{(\nu_\circ-1)\ln2}
            +\frac1{4096}+o(1).
\]
The first inequality is the same exact ceiling bound
as for the original palette. For the second,
$\lambda_\circ=O(u_b)$ at large lengths and
$J_\circ\ge4096 v_b$, so the ceiling term has
the displayed upper bound. Integration gives
$-\ln(1-1/\nu_\circ)\le1/(\nu_\circ-1)$.
Consequently the metadata bits per coefficient are
at most the last coefficient times $2^{-b}$. The
same coefficient bounds the other two geometries.
The positive logarithm bound in compact-chunks.md
gives the exact slack
\[
 \frac{1443}{1000}
 -\frac{65536\cdot76545}{65535\cdot53056}
 -\frac1{4096}
 =\frac{24007591}{1854413312000}>0.
\]
So the same weighted-volume proof of the total
allowance applies to any mixture. The exact finite
state comparison is still required.

The primed growth arguments carry over with
$J_\circ=\Theta(\log_2\log_2 b)$, $H_\circ=\Theta(J_\circ)$,
$k_\circ=O(\log_2\log_2\log_2 b)$, and
$\lambda_\circ=O(\log_2 b)$.
In particular $m_\circ=O(r)=o(\ell)$ for the guarded
palette dimensions. The bank sizes and exact public
integer planning work remain within the same bounds.
The charged row-generation factor uses
$K_\circ\nu_\circ=(\log_2 b)^{O(1)}$ for selected
components of this geometry. The same code and
transient-memory accounting in regional-replies.md
applies during queries.

## Local charge improvement

Define the two balanced error terms by
\[
 e_{g,\circ}=\sqrt{H_\circ/b}\,(2/3)^{g_\circ/2},
 \qquad
 e_{m,\circ}=\sqrt{K_\circ G_\circ}\,(2/3)^{m_\circ/2}.
\]
The logarithms that determine the two positive span
dimensions are both linear in $b$ at large lengths
up to $O(\log b)$ deviations. Thus the dimensions are
$O(r)$, positive, below their associated coordinate
dimensions, and eventually below the full code
dimension $d$ uniformly. To see their nesting,
the difference of the two unclipped balance
logarithms is
\[
 \lambda_\circ\log_2(8/3)-\log_2(K_\circ G_\circ)
                         +\log_2(H_\circ/b).
\]
The first term is at least $4u_b\log_2(8/3)$,
the second is $O(\log\log b)$, and the third is
bounded below by $-\log_2 b$. The difference is
therefore positive and unbounded. The full-rank
exponent guards pass since the two low coordinate
dimensions are $o(p)$ for $p\ge\lceil\ell/2\rceil$.

Also
\[
 \log_2(e_{m,\circ}/e_{g,\circ})
 =\tfrac12\log_2(K_\circ G_\circ b/H_\circ)
      -\tfrac{\lambda_\circ}{2}\log_2(3/2)
 \le (\tfrac12-2\log_2(3/2))\log_2 b + O(\log\log b).
\]
The coefficient is negative, so $e_{m,\circ}=o(e_{g,\circ})$.
The raw-volume guard and combined metadata-per-coefficient
guard then pass by the earlier regional bounds because
$b(e_{g,\circ}+e_{m,\circ})=o(1)$.
For the dominant term $g_\circ=b+t_\circ$ and
$H_\circ=\Theta(2^{t_\circ})$ give
\[
 e_{g,\circ}+e_{m,\circ}
   =O\bigl(b^{-1/2}(2/3)^{b/2}(\log_2\log_2 b)^\xi\bigr).
\]
This is $o(b^{-1/2}(2/3)^{b/2}(\log r)^\xi)$
uniformly across main widths, the correction scale
of the previously certified compact region.
The per-component minimum and eventual valid mixed
state therefore give the local certificate
$bM^\theta(z+z^{-1}+3\sqrt2(e_{g,\circ}+e_{m,\circ}))$
on every large palette component. The all-length
bounds and leading asymptotic constants are retained.
