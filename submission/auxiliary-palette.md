# Shared missing-label rows

Put $u=\lfloor\log_2\ell\rfloor$,
$j=1+\lfloor\lfloor\log_2 u\rfloor/4\rfloor$ and
$\nu=2^j$. Use $h=r+1-j$ and $D=2^h$ consecutive
frequencies per block. Group $G=2^k$ blocks per
chunk, taking $G$ as the largest power of two with
$16G\le\nu u$, or one if no such size exists.
The guard $u\ge8$ ensures such a size exists.
Let $\lambda=2\lceil\log_2\ell\rceil$ and $L=2^\lambda$.
A region contains exactly $L$ consecutive chunks.
An ordinary component selects blocks only when
$p\ge h+k+\lambda$, so that all its regions are full.

Every block contains at most $D$ distinct labels.
Use the candidate labels $0,\ldots,\nu D$, valid since
$\nu D=2^{r+1}$ and $b\ge r+1$. A row of $G$ labels is compatible with
a chunk when its label at each position is absent
from the corresponding block. A chunk will store
one fixed-width index to a compatible row.

## Deterministic row construction

Within a region begin with all $L$ chunks unassigned.
To choose a row, start with all currently unassigned
chunks as candidates. At position $j$ of the row,
choose a label occurring in the fewest candidate
chunks' $j$th blocks, with least-label tie breaking.
Remove from the candidate list any chunk with that label
in its $j$th block. Each candidate's block contains at
most $D$ of the $\nu D+1$ labels, so a fraction
strictly greater than $1-1/\nu$ survives whenever the
list is nonempty.
After all $G$ positions the row is compatible with
all surviving candidates. Assign its index to them
and remove them from the unassigned list. Start the
next row with the remaining unassigned chunks.

Set
\[
 a=\left\lceil\frac{\nu^G}{(\nu-1)^G}\right\rceil,\qquad
 H=\lceil\log_2(a(\lambda+1))\rceil,\qquad
 K=2^H,\qquad F=G(r+2).
\]
Compute these numbers by exact integer powers,
division and bit lengths. Each row assigns at
least a $1/a$ fraction of the unassigned chunks,
until all have been assigned. For the integer
$a\ge2$ we have $(1-1/a)^a<1/2$:
expand $(1+1/(a-1))^a$ and use its constant and
linear terms to lower bound it strictly above two.
Thus after $a(\lambda+1)$ rows fewer than one chunk
remains. This count is at most $K$. Pad all unused
rows with zeros. Each label is represented in $r+2$
bits, so a full row has exactly $F$ bits. The row
array therefore uses $KF$ bits per region and the
chunk index array uses $H$ bits per chunk. A chunk's
index and all block label fields have public fixed widths.
A padding row is never assigned.

## Addressing and charged online replies

The Walsh role stores the bit-packed payload, one
consecutive index array and one consecutive row array.
The high frequency bits identify the chunk. Divide
its index by $L$ by a shift to get the region ordinal.
Read the chunk's $H$-bit index and concatenate the $H$
bits of that integer after the region ordinal to find
the global row ordinal. Read the corresponding $F$-bit
row and return both the index and row, followed by
the requested compact slots in the order in auxiliary.md.
Send every bit read once. The addresses for the $H$-
and $F$-bit fields use the charged stride construction
of addresses.md. The padding indices are in range even
at their largest specified width. Public bases include
both permanent metadata arrays.

The client copies the row into a local bank containing
its $G$ fixed-width label fields. The chunk index is
already determined by the mask enumeration. The returned
row index contributes to the fixed message length and
has no use in decoding. The slot ordinal gives its block
index by dropping the low $h$ frequency bits. The client
retrieves the associated field and uses the rank inverse
from auxiliary.md. Local row processing and copying take
$O(\ell)$ per chunk, including positions and addresses.
Per-coefficient charged work is as in auxiliary.md.

Use this representation only under the public guards
\[
 u\ge8,\quad H+F\le\min(\ell,4rG),\quad
 LGD(b+1)\le \ell^{10},\quad
 (M/(GD))H+(M/(LGD))KF\le bM.
\]
The guard $p\ge h+k+\lambda$ also applies. At large
$n$, uniformly across widths,
$G=\Theta(\nu u)$, $\nu=O(u^{1/4})$,
$D=O(\ell^6)$, $L=O(\ell^2)$ and $b=O(\log\ell)$.
Convexity on $[0,1/2]$ gives
$-\log_2(1-x)\le 2x$. Thus
$\log_2(\nu^G/(\nu-1)^G)\le 2G/\nu\le u/8$
and $K\le4(\lambda+1)\ell^{1/8}$.
The powers defining the row count have polynomial
bit length in $\log\ell$. The header width and region
bank satisfy the displayed size guards eventually.

The exact state overhead per physical block is
$H/G+K(r+2)/L$. The two ceilings and the factor
$\lambda+1$ give
\[
 \frac{\nu}{2}\frac HG
    =\frac\nu2\log_2\frac\nu{\nu-1}
        +O\left(\frac{\log(\lambda+1)}{u}\right)
    =\frac1{2\ln 2}+o(1).
\]
The last equality follows from $\nu\to\infty$ and
$-\ln(1-x)/x\to1$ at zero. Also
$\nu K(r+2)/L=o(1)$. This proves the normalized
state estimate in auxiliary.md since $2^r/D=\nu/2$.
In particular the last public guard eventually holds. Components
with $p\ge\lceil\ell/2\rceil$ eventually satisfy
the full-region bound.

## Streaming setup with regional working storage

Read the canonical transform in global $\ell$-bit pages.
Allocate a reusable local bank for one region. Its
capacity is polynomial in $\ell$, as are the temporary
bank of encounter flags, the candidate and unassigned
lists, the counters and the stride directories. Cursor
indices and local field addresses have $O(\log\ell)$
bits. Append one page part at a time at the local
cursor, retaining any remaining part of a page at
the boundary of the next region. There is at most
one append part per page plus one per region. Charge
$O(\ell)$ per global page transfer and allow
$O(\log\ell)$ per copied local bit or part endpoint.

For each proposed row and each of its $G$ positions,
scan the candidate list. For every candidate, mark the
distinct encountered labels in that block's $D$ fields,
update local hit counts and clear the block encounter
flags. A full local histogram scan takes $O(\nu D)$ visits
and determines the minimum hit count and the selected
label. Scan the candidates' blocks again to filter
the list. Update assigned indices, and explicitly
initialize the referenced counter and label storage.
The counter widths are $O(\log L)=O(\log\ell)$
and the fields have $O(\log\ell)$ bits. Offsets
in these local banks are formed using fixed-stride
directories computed once per component in polynomial
bit work in $\ell$. All arrays in the region use local
addresses of $O(\log\ell)$ bits. A conservative
charge for a whole region is $O(KLG\nu D\log\ell)$ for
the row trials, index assignment and padding. Include
initialization, copies, and the final local lookup of
a label for each block in the same bound or the
separate stream-copy charge.

Produce the three permanent arrays by streaming
compact frequency payload, chunk indices and row data
to separate sequences of $\ell$-bit output pages.
Local copies and cursor updates cost
$O(n\log\ell+\operatorname{poly}(\ell))$ across all
components. A field crosses at most one output page
boundary under the guards. The global pages cost
$O(n+\ell^2)$, including partial tails and all global
addresses. Preprocessing uses no uncharged lookup
or random advice. Across selected components the
regional computation is
\[
 O\bigl(K\nu(n/R)\log\ell\bigr)
 = O\bigl(n\ell^{1/8}(\log\ell)^{9/4}/R\bigr)
 = o(n\ell/\log\ell).
\]
The banks and directories are discarded. Canonical
components use direct addressed copying. This
materialization bound includes all stored row and
index bits as well as recoded payload.

## Metadata benchmark for arbitrary independent blocks

At the minimum record width the candidate alphabet
is the whole alphabet, of size $Q=2^{r+1}+1$. Consider
a label format that must work for every region whose
blocks contain arbitrary $D$-subsets of this alphabet,
and that determines their missing labels from metadata
alone. A fixed metadata record outputs one label per
block. For independent uniform $D$-subsets, its fraction
of compatible regions is $(1-D/Q)^{LG}$. Consequently
a format with $J$ metadata bits must satisfy
\[
             2^J(1-D/Q)^{LG}\ge1.
\]
In the chosen density regime $D/Q\to0$, this gives
\[
 \frac{2^r}{D}\frac{J}{LG}
 \ \ge\ \frac{2^r}{D}[-\log_2(1-D/Q)]
 \ =\ \frac1{2\ln 2}+o(1).
\]
This is a comparison for arbitrary independent blocks
and metadata-only decoding. The proof does not assume
that every region of independent forbidden sets occurs
as the spectrum of a legal database.
