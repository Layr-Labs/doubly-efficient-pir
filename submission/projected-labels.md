# Two label records addressed by projections

Fix a primary Mersenne component of $M=2^p$ records
of width $b$. Use the public palette parameters $h,k,
\lambda,H,K,L,G,D$ of input-palette.md. The low $h$
bits of an original record ordinal identify its position
in a block. The next $k$ bits identify the block
position in its chunk. The next $\lambda$ bits identify
the chunk within a region. The remaining high bits give
the region. The two address cubes have separate state
arrays and codes.

- The index array has length $M_I=M/(GD)$.
  It holds $H$ bits per chunk, in ascending chunk ordinal.
  Drop the lowest $h+k$ bits of the main ordinal.
- The dictionary array has length $M_D=M/(LD)$.
  Its address is the concatenation of the region bits and
  the $k$ block-position bits, with position in the low bits.
  The record holds $Kb$ bits, containing the $b$-bit
  labels from rows $0,\ldots,K-1$ at that position.
  Within this record the row indices are in increasing order.
  This array is the table transposed within each region.

Use this branch only if the two exact powers $M_I,M_D$
are at least $32$ and $\max(H,Kb)^2\le\ell$.
If the branch is not used, neither array exists and the
primary component uses its canonical mode. These comparisons
are public and integral. In this branch $H\ge B_*$,
since $G/\nu=B_*$ and
$-\log_2(1-1/\nu)\ge1/\nu$.
Also $H=O(B_*)$ and $Kb=2^{O(B_*+r)}$ by
input-palette.md. In particular $Kb\ge K\ge 2^{B_*}$.
The strengthened iterated-width estimate in proof.md
makes both record widths $O((\log\log\ell)^a)$
for a fixed $a$. The cube exponents are $p-O(B_*+r)$.
For every $p\ge\lceil\ell/2\rceil$ all additional guards
pass eventually. Each array has full fixed-width
records. The sum of their true lengths is exactly
the palette length.

## Setup, queries and decoding

For either array with $2^q$ records of width $v$
use the odd modulus $2^v+1$. Treat each input record
as a nonnegative $v$-bit integer. Store all literal
$v$-bit records on role zero and their unnormalized
Walsh coefficients in fixed $v+1$ bits each on role
one. Use the canonical primary code construction of
proof.md on this cube of dimension $q$, with $\kappa=1$.
The code may differ between arrays. The auxiliary
arrays introduce exactly one extra persistent bit per
record on role one. Use immutable public bases in
primary component order, index array first, followed
by dictionary. The auxiliary raw copy and the one
spectral encoding comprise their entire persistent state.

For a local primary mask word, apply each corresponding
projection above. These are linear maps of binary vectors,
so the projections of the two query shares sum to the
projection of their primary sum. No auxiliary query words
are sent. Each role can form both projections by extracting
and concatenating its own public bit positions.
Answer in auxiliary array order using the canonical
raw puncture and Walsh rules from proof.md. Use sorted
raw-offset order, hence a publicly determined raw length,
and Gray spectral order at full rank. Return $v$-bit
raw digits and $v+1$-bit spectral values. If the spectral
mask causes a rank drop, the spectral reply is empty
and the raw reply includes the desired record. At full
rank the odd-modulus Walsh flat-sum formula in proof.md
and the raw puncture recover the $v$-bit record as an
integer in the range $[0,2^v-1]$. Decode both auxiliary
records for a Mersenne target. From the large dictionary
record select the $b$-bit label at the row specified by
the recovered index, then invert the deleted-label rank
for the primary digit. The two local shares and the static
states suffice to answer all arrays concurrently.

## Charges across all auxiliary arrays

Use $A$ for the repeated raw witness volume at one
auxiliary cube of size $M'$. The canonical code
bracket gives $A=O((M')^\theta)$ and at most
$O((M')^\theta)$ spectral terms. Thus the probe and
reply charge per array is $O((v+1)(M')^\theta)$.
Each coefficient is read and sent once in its fixed
field. The work per term and full address is $O(\ell)$,
since $v=O(\ell)$, with explicit digit-address
multiplication from addresses.md. Code generation,
bucket initialization, elimination and target puncture
search overhead are separated and charged in proof.md.

For a primary component, $GD=B_*2^b$ and
$LD=2^{4B_*+b}/\nu$, with $\nu=B_*^2$.
The index contribution to probes and payload is
$O((H+1)(M/(GD))^\theta)$. Relative to
$b_0M^\theta$, it is at most an
$O(2^{-\theta r}B_*^{1-\theta}/r)$ factor.
The dictionary contribution is
$O((Kb+1)(M/(LD))^\theta)$. Use $b<2b_0$ and
$K\le4(4B_*+1)2^{2B_*}$ to bound its ratio to
$b_0M^\theta$ by
$O(2^{-\theta r}B_*^{1+2\theta}
           2^{-(4\theta-2)B_*})$.
This is $O(2^{-\theta r}B_*^\xi)$ since $4\theta>2$.
Thus both ratios are $O(2^{-\theta r+\xi s})$.
Replacing the width factor by $\ell$ gives at most
$O(\ell M^\theta 2^{-\theta r+\xi s})$ charged
work in the scans and local operations. Sum over
the strict geometric decrease of the primary physical
powers. Since $M_0\le n/b_0$, these are the combined
auxiliary bounds in proof.md. Setup uses one deterministic
transform per array, charged with the primary transforms.
