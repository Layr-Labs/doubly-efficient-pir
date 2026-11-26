# Input labels and the metadata stream

For Mersenne components use the entire $2^b$-label
alphabet of original input digits. Let
$j=2\lfloor\log_2r\rfloor$,
$\nu=2^j$, $h=b-j$ and $D=2^h$. The small-size
guard $r\ge8$ applies. Choose $G=2^k$ as the
largest power with $4G\le\nu r$, and take
$\lambda=2r$, $L=2^\lambda$.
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
 r\ge8,\qquad p\ge h+k+\lambda,\qquad
 LGD(b+1)\le\ell^{16},\qquad H+Gb\le\ell .
\]
All comparisons use integers. At smaller $r$ no component uses this layout.
A component using the canonical mode has no
label arrays.

For each region begin with all chunks unassigned.
To choose a row start with all unassigned chunks
as candidates. For each successive block position,
choose the least label appearing in the fewest
corresponding candidate blocks, retain precisely
the candidates omitting it, and continue. Assign
the completed row to the final candidates, remove
them from the unassigned list, and repeat. Here the
alphabet has $\nu D=2^b$ values, each of width $b$.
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
has $KGb$ bits per region. During construction each row consists of
exactly $G$ consecutive $b$-bit labels in position
order. Emit the rows transposed by position as
$G$ records of $Kb$ bits in each region. The local block index is determined by
the original record ordinal and $h,k$.

Transform an original digit $x$ to its rank
$x-\mathbf1_{x>j_0}$ with the missing label $j_0$
deleted. This is a digit in $[0,2^b-2]$, with the
exact inverse $z+\mathbf1_{z\ge j_0}$.
The temporary recoded sequence is the input for
both primary digit arrays. Only the auxiliary raw and Walsh states of the index
stream and transposed dictionary stream are persistent. The primary arrays contain ring digits
in the packed format, without separate label fields.

## Exact metadata size and estimate

The number of metadata bits per input record is
\[
  \frac{H/G+Kb/L}{D}.
\]
For guarded parameters $\nu r/8<G\le\nu r/4$,
$\nu=\Theta(r^2)$, $L=2^{2r}$ and
$K\le 4(\lambda+1)2^{r/2}$. The last inequality
follows from $-\log_2(1-x)\le2x$ for $0\le x\le1/2$
and $4G\le\nu r$, then the two integer roundings.
All bit lengths in computing the row count by powers
are polynomial in $r$. We have
\[
 \frac{\nu H}{G}
 \le \nu\log_2\frac{\nu}{\nu-1}
      +\frac{8(\log_2(\lambda+1)+2)}{r}
 =\frac1{\ln2}+(8+o(1))\frac{\log_2r}{r}.
\]
For the last equality, by integration
$-\ln(1-x)=x+O(x^2)$ as $x\to0$.
Here $\lambda=2r$, and the two ceilings
cost at most two bits after taking logarithms.
Also $\nu Kb/L=o(\log_2r/r)$ since it decays as a
power of $2^{-r}$ times a polynomial in $r$.
Multiply by $2^{-b}$ because $\nu D=2^b$.
The metadata bits per input record are at most
\[
  b-\log_2(2^b-1)
       +(8+o(1))\,2^{-b}\frac{\log_2r}{r},
\]
using $b-\log_2(2^b-1)\ge 2^{-b}/\ln2$.
Every width is $O(r)$ and $2^r=O((\log\ell)^2)$.
Thus both $LGD(b+1)=2^{O(r)}$ and the metadata
word size $H+Gb=\operatorname{poly}(r)$ fit the
bank and transfer guards eventually. The full
region guard holds for $p\ge\lceil\ell/2\rceil$,
since $h,k,\lambda=O(r)$.
The constants are uniform across ordinary widths.

## Charged construction

Stream the original input from addressed $\ell$-bit
global pages into a local region bank. Reuse
candidate lists, encounter flags and tallies for
each position. Scan each candidate block, flag
distinct labels, add them to the position's
counts and clear the encounter flags. Scan all
counts to find the least minimizer and filter
the candidate list in a second pass. Initialize
all banks and padded outputs explicitly. The region is a
reusable polynomial-in-$\ell$ bank and the larger
histogram has exactly $\nu D$ label positions.
All local indices have $O(\log\ell)$ bits. Its
regional contribution is $O(KLG\nu D\log\ell)$
bit operations including index assignment, padding,
copies and local label finding. Sum over components
to get $O(K\nu(n/R)\log\ell)=o(n\ell/\log\ell)$
because $K\le4(\lambda+1)2^{r/2}$ and
$2^r=O((\log\ell)^2)$.
Reuse per-component local stride directories, charged
in $\operatorname{poly}(\ell)$ operations. Input,
recoded digits and metadata are streamed in global
pages with $O(n+\ell^2)$ total paid transfers and
$O(n\log\ell+\operatorname{poly}(\ell))$ local
copy work. Later preprocessing uses each metadata array as a
separate contiguous temporary input. Row transposition
copies each short label once inside its region bank. Setup.md charges all remaining operations.
