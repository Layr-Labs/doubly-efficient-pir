# Missing labels on the Walsh server

For each palette component the canonical spectrum takes
values in $[0,2^b]$. Use the first $2^b$ residues, namely
$[0,2^b-1]$, as candidate missing labels. Put
$s=\lfloor r/I_4(4r)\rfloor$, $B_*=2^s$, $j=2s$,
$\nu=2^j=B_*^2$, $h=b-j$, $D=2^h$,
$k=3s$, $G=2^k=\nu B_*$, $\lambda=4B_*$ and
$L=2^\lambda$. The small-size guard $r\ge8$ ensures $s\ge1$,
since $I(4r)\le\lceil\log_2(4r)\rceil-1\le r$.
Also $2s\le r/2$ since $I_4\ge4$, so $h\ge1$.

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
All comparisons use integers. Compute the displayed powers
by repeated squaring after testing $r\ge8$. Their bit lengths
are polynomial in $\ell$ by the width estimates in proof.md.
At smaller $r$ no component uses this layout.
A component using the canonical layout has no label arrays.

For each region begin with all chunks unassigned.
To choose a row start with all unassigned chunks
as candidates. For each successive block position,
choose the least label appearing in the fewest
corresponding candidate blocks, retain precisely
the candidates omitting it, and continue. Assign
the completed row to the final candidates, remove
them from the unassigned list, and repeat. There are
$\nu D=2^b$ allowed labels, each of width $b$. A coefficient
equal to $2^b$ is outside the candidate set and never
contributes a hit.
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
row-position label, absent from its canonical coefficients. The index
stream has $H$ bits per chunk and the row stream
has $KGb$ bits per region. During construction each row consists of
exactly $G$ consecutive $b$-bit labels in position
order. Emit the $K$ rows in order, with $G$ consecutive $b$-bit
labels per row. The local block index is determined by
the frequency ordinal and $h,k$.

Recoding replaces a canonical coefficient $x$ by its
rank $x-\mathbf1_{x>j_0}$ with the missing label $j_0$
deleted. The rank is in $[0,2^b-1]$ and has the exact
inverse $z+\mathbf1_{z\ge j_0}$. The ranked coefficients
take $b$ bits each. Only the index stream and dictionary
stream are added. For a requested occupied block, its
chunk ordinal is obtained by dropping the lowest $h+k$
frequency bits. After reading the chunk's $H$-bit row
index, address the chosen $b$-bit label in the region's
row-major dictionary using that index and the block
position. The index does not have to be sent to the
client.

## Exact metadata size and estimate

The number of metadata bits per frequency record is
\[
  \frac{H/G+Kb/L}{D}.
\]
For guarded parameters, $\nu=B_*^2$, $G=\nu B_*$,
$L=2^{4B_*}$, and $K\le4(\lambda+1)2^{2B_*}$.
The last bound follows from
$-\log_2(1-x)\le2x$ for $0\le x\le1/2$,
$G/\nu=B_*$, and the two integer roundings.
The exact powers defining $a$ are computed
in $\operatorname{poly}(G,\log\nu)$ bit work,
with $\operatorname{poly}(\ell)$ total cost.
We have
\[
 \frac{\nu H}{G}
 \le \nu\log_2\frac{\nu}{\nu-1}
      +\frac{\log_2(\lambda+1)+2}{B_*}
 =\frac1{\ln2}+(1+o(1))\frac{s}{B_*}.
\]
Indeed $-\ln(1-x)=x+O(x^2)$ by integration,
$\log_2(\lambda+1)=s+O(1)$ and $\nu=B_*^2$.
The ceilings cost at most two bits after taking
logarithms. The dictionary term satisfies
$\nu Kb/L=O(B_*^3 b2^{-2B_*})=o(s/B_*)$
since $b=O(r)$ and $I_4(4r)=O(\log r)$ gives
$s=\Omega(r/\log r)$ as $r\to\infty$. Thus $B_*$
grows faster than any fixed power of $r$.
Multiply by $2^{-b}$, since $\nu D=2^b$.
The metadata bits per frequency record are at most
\[
  b-\log_2(2^b-1)
       +(1+o(1))\,2^{-b}\frac{s}{B_*},
\]
using $b-\log_2(2^b-1)\ge 2^{-b}/\ln2$.
All bank and transfer bounds hold eventually,
since $LGD(b+1)=2^{O(B_*+r)}$ and the
width estimates in proof.md bound this by a fixed
power of $\log\log\ell$. Similarly
$H+Gb=2^{O(B_*+r)}\le\ell$ eventually.
The full region guard holds uniformly for
$p\ge\lceil\ell/2\rceil$ because
$h+k+\lambda=O(B_*+r)=o(\ell)$. The constants
in all estimates are uniform across primary widths.

## Charged construction

Stream the canonical temporary spectrum from addressed $\ell$-bit
global pages into a local region bank. Reuse
candidate lists, encounter flags and tallies for
each position. Scan each candidate block, flag
distinct labels in the candidate set, add them to the position's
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
because $K\nu=2^{O(B_*)}$ is bounded by
a fixed power of $\log\log\ell$ by proof.md.
Reuse per-component local stride directories, charged
in $\operatorname{poly}(\ell)$ operations. Coefficients,
ranked digits and metadata are streamed in global
pages with $O(n+\ell^2)$ total paid transfers and
$O(n\log\ell+\operatorname{poly}(\ell))$ local
copy work. A row-major dictionary writes each label once.
No transform of the metadata is needed. Setup.md charges
all remaining operations.
