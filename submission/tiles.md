# Assign disjoint tiles and charge conditional label reads

Fix a selected full tiled component. Use the public
parameters $b,r,h,D,Q,\nu$ from proof.md. Here
$D=2^r$, $h=r+1$, and $Q=2^b+1$.
There are $q=\lfloor Q/(D+1)\rfloor=2^\nu-1$ pairwise
disjoint consecutive tiles, numbered $0,\ldots,q-1$,
each of length $D+1$. Tile $i$ is
$[i(D+1),i(D+1)+D]$ in the residue alphabet. The
unassigned terminal residues belong to no tile.

## Balance the tags on every needed frequency list

Let $B=2^k$ be the least power of two at least
$8q(p+1)$. The public guards in proof.md include
$k\le p-d$, $p\ge r$, and $2^{k-1+r}A^+<M$.
Choose $k$ hash rows supported only on the high $p-r$
coordinates and restricting independently on the free
coordinates of each erasure subspace $E_v$.
When $j<k$ rows are fixed and independent there, a fair
new suffix row lies in their span for $v$ with probability
$2^{j-F_v}$, where $F_v$ is the number of free suffix
coordinates. As $F_v\ge p-\operatorname{wt}(c(v))-r$,
the sum of probabilities is at most $2^{j+r}A^+/M<1$.
Choose each row one bit at a time by conditional
expectation, taking zero on ties. After fixing entries,
a pattern inconsistent with the restricted prior-row span
has probability zero. Otherwise its exact probability
is $2^{j-e-f}$, where $e$ is that span's rank on fixed
free coordinates, and $f$ the number of further free
coordinates. This counts the $2^{j-e}$ compatible distinct
completions in the span. Exact elimination and powers of
two compute these quantities in $2^d\operatorname{poly}(p)$
total bit work for all rows. The final failure count is
an integer below one.

Let $H$ be their span and $\tau(u)$ the $k$-bit vector
of their scalar products with frequency $u$. The rows
are independent; every nonzero element of $H$ has a
nonzero entry on the free coordinates of every $E_v$.
If a nonzero element lay in $L_y$, its support would
be contained in that of some nonzero codeword, which
is impossible by this restriction. Hence
$H\cap L_y=\{0\}$ for every $y$. The map $\tau$
is therefore surjective on $L_y^\perp$. On each
full-rank list of $R=2^{p-d}$ frequencies there are
exactly $K=R/B$ indices of every tag. Also $\tau$
is constant on each consecutive $D$-coefficient
frequency block, since the rows vanish on its low
$r$ positions. The guard $p\ge r$ makes these blocks
cover the component exactly.

## The missing label and its optional header

Assign a tile $i_a$ to each tag $a$ as specified below.
For each frequency block, choose the least missing
residue $j$ in the assigned tile $[A,A+D]$ where
$A=i_a(D+1)$. Such a residue exists because the block
has $D$ coefficients. Store the offset $j-A$ in
one $h$-bit field per block. Each coefficient $z$ of
the block is represented by the $b$ bits of
$z'=z-\mathbf 1_{z>j}$, an integer in $[0,2^b-1]$.
The inverse is $z=z'+\mathbf 1_{z'\ge j}$.

A nonempty component reply first reads and sends
the whole tile table of $\nu B$ bits, with mode index
$i_a$ in its $\nu$-bit field. Both local actors buffer
the respective copy with charged working-memory
addresses. For each annihilator frequency compute
its tag and read and send its $b$-bit slot. The
tile table gives $A$. If $z'<A$, the inverse is $z'$.
If $z'\ge A+D$, the inverse is $z'+1$, since the
only alternative at the boundary would be the
absent residue $j=A+D$. Otherwise read and send
the block's $h$-bit offset and use the actual
inverse formula. Exactly the coefficients whose
original residue is in the assigned tile need
the block field. The absent label itself cannot
occur. This gives unambiguous parsing from the
received table, the public frequency and the slot.
If an offset is read twice, both reads are counted.
No slot or table probe is hidden.

The table lookup and interval computation cost
$O(\ell)$ per coefficient, including addresses and
bit arithmetic, using the table in working memory.
Compute the $k$-bit tag of each Gray basis vector
once, then update the running tag on each toggle
by XOR. A table index times its $\nu$-bit stride,
and the block index times $h$, use the variable
stride calculation in addresses.md. Forming a
tile origin multiplies by $D+1$, which is one
shift and addition. The table itself has
$O(\ell(\log\ell)^2)$ bits and is sent at most once
per nonempty ordinary component. All its copying
and buffering costs are polylogarithmic per
component. A low-rank component reply is empty.

## An exact deterministic tile table

For full-rank $y$, tag $a$, and tile $i$, let
$m_{y,a,i}$ be the number of that tag's needed
residues in the tile. For a uniformly chosen
tile, the mean of $m_{y,a,i}/K$ is at most
$\mu=1/q$ because the tiles are disjoint.
Put $D_0=16q$ and $A_0=D_0$. Use integers
\[
 z_{y,a,i}=\lceil D_0m_{y,a,i}/K\rceil,\qquad
 X_{y,a,i}=A_0+z_{y,a,i}.
\]
Thus $X/A_0=1+z/D_0$. Define the potential
of an assignment to be the sum over full-rank $y$
of the products of these factors for the assigned
tiles. A mask with at least $(2/q)R$ residues
requiring block headers contributes at least
$2^{(2/q)B}$ by concavity of $\ln(1+x)$ on $0\le x\le1$.
Under independent uniform tile choices its expected
total potential is at most $M(1+1/q+1/D_0)^B$.
The logarithmic margin per tag between the threshold
and the per-tag mean bound is strictly larger than
\[
 (2/q)(2/3)-(1/q+1/D_0)=13/(48q)>1/(4q).
\]
Here $\ln 2>2/3$ follows from the first term of the
positive log series at $1/3$, and $\ln(1+x)\le x$.
Since $B\ge8q(p+1)$, the total margin exceeds $\ln M$.
The expectation is strictly below the bad-mask threshold.

Assign the tags in numerical order, minimizing exact
conditional expectation with the least-index tie rule.
Under the common denominator $(qA_0)^B$, keep for each
mask its numerator given by the product of chosen
factors $qX_{y,a,i_a}$ and unchosen sums
$\sum_i X_{y,a,i}$. For a candidate tile, divide by
the positive old sum for this tag exactly, multiply
by $qX$ for the candidate, and sum over masks.
The average of those new totals equals the prior
total, so the minimum never increases it. All of
this uses integer arithmetic. The final assignment
has fewer than $(2/q)R$ block-offset reads per
full-rank reply. Thus its spectral probe bound is
$\nu B+(b+2h/q)R$.

## Charged batch setup

For each tag and tile make the flag $F(u)$ that $u$
has the tag and its canonical Walsh residue is in
the tile. Use the superset zeta transforms
\[
 G(S)=\sum_{u:S\subseteq\operatorname{supp}(u)}F(u),
 \qquad w(S)=|\{v:S\subseteq\operatorname{supp}(c(v))\}|.
\]
The second transform has the rank-full code indicator
as input. Expanding each integer Walsh sign gives
\[
 \sum_v\widehat F(y\odot c(v))
 =\sum_{S\subseteq\operatorname{supp}(y)}(-2)^{|S|}G(S)w(S).
\]
The right side is a subset zeta transform of the
pointwise products. At a full-rank mask divide its
value by $2^d$ for the exact count $m_{y,a,i}$,
by character orthogonality. Use binary rank tests
or mark all erasure offsets to identify the masks.
All transforms use addressed arrays and additions
on $O(p)$-bit integers, with intermediate magnitude
at most $M^4$, as each pointwise factor is at most $M$
and there are at most $M$ summands. For one tag and
tile $O(M\ell^2)$ bit operations suffice, including
forming flags, address formation and products.

There are $q=O(\log\ell)$ tiles and $B=O(\ell\log\ell)$
tags. All zeta sweeps and count rounding cost
$O(M\ell^3(\log\ell)^2)$ bit operations. A potential numerator has
$O(B\log q)$ bits and each factor has $O(\log q)$ bits.
Read each numerator into a local working register
with $O(\log\ell)$-bit indices. Schoolbook binary
long division by a short factor uses $O(\log q)$
elementary bit operations per numerator bit; so
does multiplication by a short factor. Charging
the local register addresses, entire numerator
transfers and additions gives
$O(B(\log\ell)^3+\ell)$ work per mask and candidate.
The total for the $MBq$ updates is
$O(M\ell^2(\log\ell)^6)=O(M\ell^3(\log\ell)^2)$.
Initializing the products is within the same bound.
Temporary arrays can use power-of-two padded strides.
Form the blocks and recode after the chosen table is
known, reading and marking the $D$ residues per block
and finding an absent index in the $D+1$ candidate
positions. At most $O(M\ell^2)$ bit operations
including addresses suffice. All work arrays are
discarded. Together with the initial transforms of
setup.md and the geometric component sizes, the joint
setup upper is $O(n(\log_2 n)^3(\log_2\log_2 n)^2)$,
which is within $O(n(\log_2 n)^4)$.
