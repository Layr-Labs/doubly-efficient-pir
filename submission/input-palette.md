# Input labels and the metadata stream

For Mersenne components use the entire $2^b$-label
alphabet of original input digits. Let
$j=1+\lfloor\lfloor\log_2u\rfloor/4\rfloor$,
$\nu=2^j$, $h=b-j$ and $D=2^h$. The small-size
guard $u\ge8$ applies. Choose $G=2^k$ as the
largest power with $16G\le\nu u$, and take
$\lambda=2\lceil\log_2\ell\rceil$, $L=2^\lambda$.
One chunk has $G$ consecutive blocks of $D$
records. One region has $L$ consecutive chunks.
Define the exact public integers
\[
 a=\left\lceil\frac{\nu^G}{(\nu-1)^G}\right\rceil,\quad
 H=\lceil\log_2(a(\lambda+1))\rceil,\quad K=2^H .
\]
These depend on $n$ rather than on $b$. The guarded
bits and array sizes are
\[
 u\ge8,\qquad p\ge h+k+\lambda,\qquad
 LGD(b+1)\le\ell^{16},\qquad H+Gb\le\ell .
\]
All comparisons use integers. The definition at smaller
$u$ is that no component uses this layout, and the
auxiliary request count can be taken zero when no
input-label data exist.

Use the greedy row construction explicitly detailed
in auxiliary-palette.md, now with candidate alphabet
size exactly $\nu D=2^b$ and label width $b$.
At each position of a chosen row every currently
candidate block uses at most $D$ distinct labels.
The least label minimizing the number of hits retains
at least a fraction $1-1/\nu$ of the candidates.
The full row therefore labels at least a $1/a$
fraction of the region's still unassigned chunks.
Since $a\ge2$ and $(1-1/a)^a<1/2$, $a(\lambda+1)$ rows
suffice; pad the table to $K$ rows exactly. Assign
each chunk the index of the first row selecting it.
Every block of that chunk uses the corresponding
row-position label, absent from its data. The index
stream has $H$ bits per chunk and the row stream
has $KGb$ bits per region. Each row consists of
exactly $G$ consecutive $b$-bit labels in position
order. The local block index is determined by
the original record ordinal and $h,k$.

Transform an original digit $x$ to its rank
$x-\mathbf1_{x>j_0}$ with the missing label $j_0$
deleted. This is a digit in $[0,2^b-2]$, with the
exact inverse $z+\mathbf1_{z\ge j_0}$.
The temporary recoded sequence is the input for
both primary digit arrays. Only the auxiliary PIR
encoding of the concatenated metadata streams is
persistent. The primary arrays contain ring digits
in the packed format, without separate label fields.

## Exact metadata size and estimate

The number of metadata bits per input record is
\[
  \frac{H/G+Kb/L}{D}.
\]
For guarded parameters $G=\Theta(\nu u)$,
$\nu=\Theta(u^{1/4})$, $L\ge\ell^2$ and
$K\le 4(\lambda+1)\ell^{1/8}$. The last inequality
follows from $-\log_2(1-x)\le2x$ for $0\le x\le1/2$
and $16G\le\nu u$, then the two integer roundings.
All bit lengths in computing the row count by powers
are polynomial in $\log\ell$. We have
\[
 \frac{\nu H}{G}
   =\nu\log_2\frac{\nu}{\nu-1}
       +O\left(\frac{\log(\lambda+1)}{u}\right)
   =\frac{1}{\ln2}+O(u^{-1/4}).
\]
For the last equality, by integration
$-\ln(1-x)=x+O(x^2)$ as $x\to0$.
Also $\nu Kb/L=O(u^{-1/4})$ since it decays
as a power of $\ell$ times a polynomial in
$\log\ell$. Multiplying by $2^{-b}$, because
$\nu D=2^b$, gives the metadata bits per input
record as
\[
  2^{-b}\left(\frac1{\ln2}+O(u^{-1/4})\right)
  =
  b-\log_2(2^b-1)+O(2^{-b}u^{-1/4}).
\]
The constants are uniform across ordinary widths.

## Charged construction

Use the local histogram, candidate-list, counter
and cursor operations from auxiliary-palette.md
on the original input pages. The region is a
reusable polynomial-in-$\ell$ bank and the larger
histogram has exactly $\nu D$ label positions.
All local indices have $O(\log\ell)$ bits. Its
regional contribution is $O(KLG\nu D\log\ell)$
bit operations including index assignment, padding,
copies and local label finding. Sum over components
to get $O(K\nu(n/R)\log\ell)=o(n\ell/\log\ell)$.
Reuse per-component local stride directories, charged
in $\operatorname{poly}(\ell)$ operations. Input,
recoded digits and metadata are streamed in global
pages with $O(n+\ell^2)$ total paid transfers and
$O(n\log\ell+\operatorname{poly}(\ell))$ local
copy work. Later preprocessing can read the metadata
bit stream as a separate contiguous temporary
input. Setup.md charges all remaining operations.
