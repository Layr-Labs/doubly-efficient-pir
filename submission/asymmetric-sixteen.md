# An asymmetric sixteen-record coded option

Use the binary group $G=\mathbb F_2^2\times\mathbb F_2^2$,
with ordinal $x+4z$ for $(x,z)$. Let $\chi_u(v)=(-1)^{u\cdot v}$,
$\varphi(x,z)=(-1)^{x\cdot z}$, and $J_0$ exchange the two
two-bit vectors. For an ordinary digit width $b$, work over the
odd ring $Q=2^b+1$, with the unnormalized Walsh transform.
Both division by a power of two and modular negation have the
same meaning as in sixty-four-record.md.

Summing first over the two bits of $z$ in the transform of
$\varphi$ gives $\widehat\varphi=4\varphi$. Thus Walsh conjugation
of multiplication by $\varphi$ has kernel $\varphi(u+v)/4$.
Writing this operator as $K$, take
\[
 q_0=1-\varphi,\qquad q_1=4\mathbf 1_{\{0\}}.
\]
Then $Kq_1=\varphi$ and $q_0+Kq_1=1$. The first function
has value two on the six positions
\[
             S=\{5,7,10,11,13,14\}
\]
and vanishes elsewhere. Taking inverse transforms gives
$f_0+\varphi f_1=\mathbf1_{\{0\}}$, where $f_j$ is the
inverse transform of $q_j$.

## Queries and recovery

Role zero uses the ordinary spectrum $F=\widehat D$ and
role one uses $G_1=\widehat{\varphi D}$. For an ordinary digit
target $i$, take $r$ uniform on four bits and send $r$ to role
zero and $r+J_0 i$ to role one. Role zero returns the six
coefficients at $r+S$, and role one returns the single
coefficient at its received frequency. These are the
ordinary residues after the decoding below. Using the
identity for $f_j$, translated by $i$, gives
\[
 D_i=\chi_r(i)\left(
       \frac18\sum_{s\in S}\chi_s(i)F_{r+s}
       +\frac14\varphi(i)G_{1,r+J_0 i}\right).
\]
Indeed, after multiplication by $D_v\chi_r(v)$ and summation
over $v$, the first inverse Walsh contribution uses $q_0=2$
at each of its six positions. For the second contribution use
$\varphi(v+i)=\varphi(v)\varphi(i)\chi_{J_0i}(v)$ and
$q_1(0)=4$. Both inverse Fourier denominators are sixteen.
This recovers the entire target digit over the odd ring, so
the client extracts its requested bit.

## Label formats and finite accounting

Try the canonical format and ranked blocks of all widths
$1\le h\le4$ with $h\le b$. In the canonical trial put
$h=0$ and use $b+1$ bits per ordinary coefficient and
overhead $J=16$ on each role. The total persistent probes
and reply bits for the ordinary part are both $7(b+1)$.

For $1\le h<4$, partition ordinary frequencies into
consecutive blocks of $2^h$ coefficients. As in the existing
tensor options, the label is the least missing residue in
$[0,2^h]$ and is stored in $a=h+1$ bits. At $h=4$ try that
same format and a shortened format with $a=4$ bits.
For the shortened format, use the sixteen candidates
$-1-t,-1+t$ for $t=1,\ldots,8$, reduced modulo $Q$,
and store the first missing candidate's ordinal. They are
distinct when $b\ge4$, and their sum is $-16$ modulo $Q$.
The sum of all ordinary coefficients on either role is
$16D_0$ modulo $Q$, since $\varphi(0)=1$. It is unequal to
$-16$ because $D_0$ is an original digit in $[0,2^b-1]$
and sixteen is a unit. If all candidates appeared,
the block would have exactly these sixteen distinct entries
and the forbidden sum. Thus a missing candidate exists.
One rank of width $b$ per ordinary coefficient suffices
after deleting the chosen canonical label from the alphabet.

For either ranked format, put $J=a2^{4-h}$ for the exact
overhead on each role. Count the positive block occupancies
over both role selectors using $S$ for role zero and
$\{0\}$ for role one. Let the resulting list of positive
counts be $(g_1,\ldots,g_B)$, counting the two roles'
blocks separately. Translating the support by any mask
only permutes the blocks and their low-coordinate positions,
preserving the counts. The ordinary total bills are
\[
 P=7b+aB,\qquad R=7b+\sum_{j=1}^B\lceil\log_2(g_j+1)\rceil.
\]
Each selected rank is sent in increasing frequency order in
its block, followed by the number of selected ranks that are
at least the deleted label in its canonical representative.
Return blocks in increasing block order. As in
sixty-four-record.md, sort the ranks at the client, breaking
ties by frequency; increase the largest indicated ranks by
one. This decodes the original residues. The server pays
for each occupied label even though it sends only the count.

Use $b=\lfloor(n-2J)/16\rfloor$ with $b\ge\max(1,h)$.
The first $J$ database bits are literal on role zero and the
next $J$ literal on role one. Store the ordinary spectrum
for the next $16b$ input bits using the selected format.
The remaining $s=n-2J-16b$ bits are a suffix. Try a literal
suffix on role zero and the four-record suffix if available.
For the ordinary and suffix states, use the concatenation
conventions of tensor-majority.md. Both ordinary states have
length $16b+J$. Role zero holds exactly $n$ bits in total,
and role one holds at most $n$ bits.

For a suffix target embed the four-record mask shift in the low
two bits of the four-bit query word; the suffix role consumes
the corresponding two low bits of its received mask. For a
literal target or suffix with zero shift, take zero. The upload
always sends two four-bit words. Thus each word is individually
uniform, all reply fields and local operations depend solely
on its role's local word and fixed state, and the client's
output uses the indicated ordinary or suffix formula. Role
answers are concatenated with all local literal bits and the
usual local suffix answer. Therefore this is a one-round protocol
with perfect complete-view privacy.

Let $T_s,D_s$ be the suffix probes and reply bits, omitting
the suffix query. The common certificate is
\[
 W_{16}=\max(P+2J+T_s,\ R+2J+D_s+8).
\]
Try increasing $h$, the shorter format before the longer
at $h=4$, then literal before coded suffix at equality.
All ordinary transform and layout sizes are constant.
Compute every full address and the sorted client thresholds
with the same charges as in the preceding coded options.
There is only a constant number of arithmetic operations
on $b$-bit digits per field, and every persistent field
read counts by its width. Setup and online work are
$O(n\ell)$ in this branch. Its ordinary bill is linear at
large $n$ and it eventually loses to the sublinear main
palette certificate, so the established asymptotic bounds
apply to the enlarged selector.

At the following lengths take the shortened full block
format with $a=h=4$ and use a literal suffix. The occupied
block counts are six and one, so the response threshold
fields use three and one bits, respectively. The exact
overhead is $J=4$ per role. With two four-bit query words
the explicit trials have these charges.

| $n$ | $b$ | $s$ | Probes | Communication |
|---:|---:|---:|---:|---:|
| 248 | 15 | 0 | 121 | 125 |
| 256 | 15 | 8 | 129 | 133 |
| 264 | 16 | 0 | 128 | 132 |
| 280 | 17 | 0 | 135 | 139 |

Each state length is at most $n$ bits in every row.
