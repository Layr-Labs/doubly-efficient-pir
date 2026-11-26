## 46. Fixed-length chunks on a dimension-nine local kernel

The final setup reduction uses the exact plan of Sections
1–45 at widths $p=\lceil\log_2 n\rceil-1<128$.
At larger widths it uses the adaptive-free public
selection described in Section 47. The two-bit record
domain and mod-five punctured-flat reconstruction are
as in Section 31.

Construct a parity subspace $P$ on 32 prefix coordinates,
indexed by $x\in F=\mathbb F_{32}$. Use the polynomial-basis
representation from the lexicographically first binary
monic irreducible of degree five found by exhaustive
division. This is a fixed finite computation. Let
$W\subset F$ be the three-dimensional binary span of
the first three coordinate units of that basis. The
32-bit words of $P$ are all truth tables of
\[
 b+\operatorname{Tr}(a x+c x^3),
 \qquad b\in\mathbb F_2,\quad a\in F,\quad c\in W.
\]
Here $\operatorname{Tr}(z)=z+z^2+z^4+z^8+z^{16}$.
The trace pairing is nondegenerate: for any nonzero
coefficient $a$, evaluation at $x=a^{-1}$ gives
$\operatorname{Tr}(1)=1$.

For $c\ne0$, the quadratic form $Q_c(x)=\operatorname{Tr}(cx^3)$
has radical of dimension one. Its binary polar form at
$x,t$ is $\operatorname{Tr}(c x^2t+c xt^2)$, with radical
condition $c x^2+(c x)^{16}=0$ by trace invariance and the
nondegenerate pairing. Squaring gives $c^2 x^4+c x=0$.
Besides $x=0$ there is exactly one root, since
$x^3=c^{-1}$ is a permutation equation in the order-31
multiplicative group. This also shows no nonzero $c$
gives an affine form, so $P$ has dimension nine.

For fixed $c\ne0$, put
$S_a=\sum_x(-1)^{Q_c(x)+\operatorname{Tr}(a x)}$.
Squaring and using $t=x+x'$ yields
$S_a^2=32\sum_{t\ \mathrm{in\ radical}}
(-1)^{Q_c(t)+\operatorname{Tr}(a t)}$ by orthogonality.
Thus 16 values of $a$ have $|S_a|=8$ and the other
16 have $S_a=0$. The two constant terms exchange the
sign, giving 16 words of weight 12, 32 words of
weight 16 and 16 words of weight 20 per such $c$.
For $c=0$ there are 62 words of weight 16 and one
each of weights zero and 32. In total the nonzero
weights and multiplicities are $112\times12$,
$286\times16$, $112\times20$ and $1\times32$.

Try the nearby dimensions of Section 37 with
$d\ge23$ and $p-d\ge9$. For each such dimension,
initialize the 32 generator columns from the
orthogonal complement of $P$ of dimension 23,
placing a canonical basis in the first 23 message
coordinates. Choose the rest by the original
negative-volume greedy rule. The raw moment bound is
\[
 A^-_p\le\kappa_{32,9}2^d(3/2)^p,\qquad
 \kappa_{32,9}=1+112\cdot3^{-12}+286\cdot3^{-16}
                  +112\cdot3^{-20}+3^{-32}.
\]
This is the identity of Section 36 with normalized
signed ratio $1/3$. Its use for the public trials
does not need positive-volume balancing or selector
transforms. Discard any candidate with repeated raw
volume at least $M$.

For a nonempty query with zero set $Z$ in the 32
designated coordinates, use the first nine zero
coordinate units if there are nine or more.
Otherwise use all $|Z|$ such units and $9-|Z|$
independent canonical vectors of $P$ vanishing
at $Z$. This yields a nine-dimensional subspace
of $L_y^\perp$. All its cosets in $L_y^\perp$
give complete chunks of 512 mod-five coefficients.
Store one fixed-width radix-five integer per chunk,
with width 1189 by
$2^{1188}<5^{512}<2^{1189}$.
The Walsh role reads and sends those integers with
no selector bits. Arithmetic on a 1189-bit chunk
has a fixed finite bit cost independent of $n$.
Each address construction and copy is included.

There are at most
$b_9=\sum_{j=0}^9\binom{32}j=43081973$
orientations. They can be indexed by lexicographic
rank of the set of selected zero-coordinate units,
and the canonical shortened basis is derived from
that set as in Section 44. Since the minimum weight
of $P$ is 12, each such unit set gives a distinct
orientation. The largest state is bounded by the
maximum of $n$ and $1189b_9 M/512$ bits for this mode,
and the exact aggregate is $n+1189b_9 M/512$.
This mode can use a larger fixed linear storage
constant. Each coefficient is computed by the
mod-five word-plane Walsh transform and grouped
using the constant-size orientation and the
charged address operations. Setup is $O(n\log_2 n)$
bit operations. The online scans fit
$O(T(n)\log_2 n)$ bit operations.
Probe and reply upper are both
$V=B^{(2)}+(1189/512)R$, and upload is $2p$.

## 47. Adaptive-free setup and its worst-case tradeoff

At $p\ge128$, first compute the public plan of
Sections 1–45, without materializing any persistent
state or computing its database-dependent selectors.
If that plan uses compact chunks, make a provisional
plan on the same code, orientations and raw offsets,
with one fixed-width 75-bit radix integer per
32-coefficient chunk. There are no mode bits. Its
exact state lengths are $n$ and $75 b M/32$.
Hence it saves $bM/32+2M$ persistent Walsh bits
relative to the compact plan. The exact
probe and reply counts are $B^{(2)}+75g$ because
the compact plan has a legal target outside $E$ and
the mask-zero query attains the raw maximum.

At these widths any variable-prefix predecessor
mode qualifies for compact records. Its allowed
dimensions satisfy $d\ge\lfloor\xi p\rfloor-1$,
hence $d\ge1$, and its designated prefix length
is at most 24. All its raw volume bounds are at
most $16 M^\theta$, since the relevant moment
factors are below two and
$d\le\lfloor\xi p\rfloor+3$.
For $p\ge128$ this is less than $M/2$, by
$(4/3)^{64}>32$ and $M^\xi=(4/3)^{p/2}$.
Thus a lower-half target outside $E$ always
exists. No unconverted variable-prefix mode
has to be used at these widths. If the
preceding plan uses no variable-prefix mode,
use it directly as the provisional plan.

The compact lower witnesses in Section 44,
including for a shortened layout, imply that
the previous worst-case probes and replies are
at least $B^{(2)}+(75-3/5)g$. Indeed the
direct upper minus one is already at least
this expression. Therefore replacing compact
chunks by exact fixed-width 75-bit chunks
can increase each actual count by a factor
of at most $75/(75-3/5)=125/124$. The upload
is unchanged, so the same factor bounds the
worst-case total communication as well.
This is a preprocessing tradeoff. It need
not decrease probes at every input size.

For the new fixed-length 512-coefficient trial,
use the provisional plan's lower witness $Q$
and upload $J$. Use the exact witness just
described when a 75-bit conversion was made.
Otherwise take the already established lower
witness of Sections 31–38 or of the appropriate
earlier plan. Choose a trial only when $V<Q$
and $2p+V\le Q+J$, in least-$V$ order followed
by least state and least dimension. Otherwise
use the provisional plan. This retains the
factor-$125/124$ actual probe and total
communication comparison against Sections 1–45.
The selected provisional mode uses $O(n\log_2 n)$
setup even if the public generation of its
code uses the balanced column choice: that
generation is sublinear within the earlier
online envelope, and its mod-five bit-plane
transform and fixed-width layouts need no
database-dependent selector counts. Both
selected plans have worst-case setup
$O(n\log_2 n)$. The retained finite-width
protocol does not affect this asymptotic
claim. The structured preprocessing entry is
therefore $n\log_2 n$ for the final protocol.
All other five structured expressions and
the six growth indices are unchanged.

For every sufficiently large $p$, the trials
at $d_0'=\lfloor\xi p\rfloor$ and $d_0'+1$
satisfy the prefix length and residue dimension
requirements. The crossing argument of
Section 38 applies with $w=1189/512$ and
$\kappa=\kappa_{32,9}$: the crossing point
lies in $[1,2]$ and $(2\kappa+w)^2\le9\kappa w$,
by rational comparisons. The available trial
has $V\le\sqrt{3\kappa w}\,N^\theta$.
If it fails a guard, the provisional upper is
at most this plus $N^\theta/[1000(\sqrt3-1)]+O(1)$.
The fixed 75-bit conversion has exact lower
witness, and the general gap is inherited for
the other modes. Only the larger plain record
width at a power size may cause the trial
upload to exceed its predecessor's, by at
most four bits. The rational inequality
$3\kappa w<(2.640)^2$ and the gap coefficient
below $0.0014$ give final direct worst-case
probes less than $2.642 N^\theta$ for all
sufficiently large sizes. Each nonempty new
trial reply still uses $R=\Theta(n^\theta)$
residues, and the raw and Walsh states remain
$O(n)$ bits including all layouts.
