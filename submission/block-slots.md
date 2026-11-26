# Balanced frequency blocks and an exact shift selection

For an ordinary component of width $b$, use modulus
$Q=2^b+1$, size $M=2^p$, and physical annihilator
$L_y^\perp$. The unseeded fallbacks are in proof.md
and partition.md. This section specifies the selected
single-array layout and its deterministic preprocessing.

## Fixed-width slots and public block tags

Let $k$ be the least nonnegative integer with
$B=2^k\ge2^{24}p$. The public test includes
$k\le p-d$ and $2^{k-1} A^+<M$.
Choose the public hash rows $w_1,\ldots,w_k$
by the conditional-expectation construction in balanced.md.
They restrict independently on the free coordinates of
$E_v=\{z:z\odot c(v)=0\}$ for every nonzero $v$.
Consequently their span $H$ has dimension $k$ and each
nonzero $h\in H$ has a one outside the support of every
nonzero codeword. If $h\in L_y\setminus\{0\}$, then
$h=y\odot c(v)$ for a nonzero $v$ and its support is
contained in that of $c(v)$, a contradiction.
Hence $H\cap L_y=\{0\}$ for every mask.

The frequency tag of $u$ in physical coordinates
is $\tau(u)=(w_1\cdot u,\ldots,w_k\cdot u)$.
The restrictions of the $k$ tag forms to $L_y^\perp$
are independent: a vanishing combination on that
annihilator belongs to $H\cap L_y$. Therefore every
full-rank spectral reply of $R=2^{p-d}$ frequencies
contains exactly $K=R/B$ in each tag. On a full
component the logical frequency is $u$, and on a
padded component it is $J^{-T}u$. The tags are defined
on the same physical coordinates in both cases.

For each tag $a\in\mathbb F_2^k$ choose a shift
$s_a\in\{0,\ldots,Q-1\}$ as below. A logical Walsh
residue $D_{J^{-T}u}$ is shifted to
$z=(D_{J^{-T}u}+s_{\tau(u)})\bmod Q$.
Store one $(b+1)$-bit slot in logical frequency order.
If $0\le z<2^b-1$, its first $b$ bits are $z$ in
least-significant-bit order and its last bit is zero.
Otherwise the first $b$ bits are all ones and the
last bit distinguishes $2^b-1$ from $2^b$.
Send the prefix and send the last bit exactly when
the prefix is all ones, without needing the shift at
the Walsh role. The client parses the same way and
subtracts the shift.

The raw role stores the shifts in tag order as
$B$ fields of exactly $b+1$ bits, for a header of
$H_b=(b+1)B$ bits. It sends every selected component's
complete header before its raw records on each query.
Those bits are charged, including when a Walsh reply
is empty. The client buffers the headers with charged
addressing, indexes the relevant shift by its known
tag and follows the fixed slot parse. The Walsh role
stores no shift metadata. A header field address uses
a fixed stride and $O(\ell)$ bit work, where
$\ell=\lceil\log_2(n+1)\rceil$. While Gray-scanning the
physical annihilator, the client updates its tag by
XOR with the tag of the toggled basis vector, computed
once for each vector in polynomial work in $p$.
There is no online search for the shifts.

## Balanced shifts from a rational product potential

For a full-rank mask $y$, tag $a$ and candidate shift
$s$, let $m_{y,a,s}$ count long residues in that tag
under that shift. Each individual residue is long for
exactly two of the $Q$ shifts, so
\[
 0\le m_{y,a,s}\le K,\qquad
 \frac1Q\sum_s m_{y,a,s}/K=\mu_b=2/Q.
\]
Let $\eta=2^{-10}$, $\lambda=2^{-12}$ and
$D=2^{14}$. Define the integers
\[
 z_{y,a,s}=\lceil D m_{y,a,s}/K\rceil,\quad
 A=2^{12}D,quad X_{y,a,s}=A+z_{y,a,s}.
\]
The factor $X_{y,a,s}/A$ is $1+\lambda z_{y,a,s}/D$.
Here $0\le z_{y,a,s}\le D$, and the average of
$z_{y,a,s}/D$ over shifts is at most $\mu_b+1/D$.
For $0\le x\le1$, concavity gives
$\ln(1+\lambda x)\ge x\ln(1+\lambda)$.
A mask with $\sum_a m_{y,a,s_a}/K\ge B(\mu_b+\eta)$
would therefore contribute at least
$(1+\lambda)^{B(\mu_b+\eta)}$ to the potential
\[
 \Phi=\sum_{y:\dim L_y=d}\prod_a X_{y,a,s_a}/A .
\]
Under independent uniform shifts, the expected
potential is at most $M(1+\lambda(\mu_b+1/D))^B$.
It is strictly below the preceding threshold:
using $\mu_b+\eta<1$, the logarithmic gap per tag is
\[
 (\mu_b+\eta)\ln(1+\lambda)
     -\ln(1+\lambda(\mu_b+1/D))
 \ \ge\ (\eta-1/D)\lambda-\lambda^2/2
 \ >\ \eta\lambda/2=2^{-23}.
\]
The two bounds used here are
$\ln(1+x)\le x$ and $\ln(1+x)\ge x-x^2/2$
for $x\ge0$. Since $B\ge2^{24}p$ and $M=2^p$,
the gap exceeds $\ln M$ over all tags.

Choose each shift in tag order to minimize the exact
conditional expectation of $\Phi$, with least-index
tie breaking. For each $y$ keep the numerator
\[
 N_y=\prod_{a\ \mathrm{fixed}} (Q X_{y,a,s_a})
      \prod_{a\ \mathrm{free}}\sum_{s=0}^{Q-1}X_{y,a,s}
\]
under the common denominator $(QA)^B$.
To test a new shift at tag $a$, divide each $N_y$
exactly by that tag's old sum and multiply by
$Q X_{y,a,s}$. Sum the results over $y$.
Update the numerators using the minimizing shift.
Averaging the new numerators over shifts recovers the
old ones, so the exact conditional expectation never
increases. The final $\Phi$ is strictly below the bad-mask
threshold; every full-rank reply has fewer than
$(\mu_b+\eta)R$ long slots. The low-rank replies are
empty. Use the exact rational widths
\[
                   W_b=b+2/(2^b+1)+2^{-10}.
\]
This is deterministic for every database, with no
restarts or data-dependent layout fallback.

## Compute the long counts with integer zeta transforms

For each tag and shift set $F(u)=1$ precisely when
$\tau(u)=a$ and shifting the residue at $J^{-T}u$ by $s$
gives a long slot; set it to zero elsewhere.
For a coordinate subset $S$, form
\[
 G(S)=\sum_{u:S\subseteq\operatorname{supp}(u)}F(u),
 \qquad w(S)=|\{v:S\subseteq\operatorname{supp}(c(v))\}|.
\]
These are superset zeta transforms. The full code rank
means the original codeword indicator counts each
word once. Expanding $(-1)^{x\cdot u}$ into a product
of the factors $1-2x_j$ and interchanging sums gives
\[
 \sum_v \widehat F(y\odot c(v))
    =\sum_{S\subseteq\operatorname{supp}(y)}
          (-2)^{|S|}G(S)w(S).
\]
Compute the right side for all masks by a subset zeta
transform of the indicated products. At a full-rank
mask, orthogonality gives $m_{y,a,s}$ by dividing the
left side by $2^d$. Compute rank flags for all masks
once, for example by testing rank or by marking the
union $E$ of the enumerated erasure offsets. The latter
uses the charged enumeration and an addressed array,
within $O(M\ell^2)$. The common $w$ is reused.

For a fixed tag and shift, $F$ can be formed in
$O(M\ell)$ bit work. Enumerate physical frequency words
in Gray order and maintain their logical images and
tags by XOR with the appropriate public columns.
Read the temporary logical residue once per word and
write the addressed flag. Each zeta sweep performs
$O(Mp)$ addressed additions on $O(p)$-bit integers.
The intermediate subset values have absolute value
at most $M^4$, because $G,w,2^{|S|}\le M$.
Each pointwise product therefore costs $O(\ell^2)$
using schoolbook arithmetic, with transient bit strings
and addressed transfers. These computations cost
$O(M\ell^2)$ per tag and shift.

Here $B<2^{25}p$, and $Q\le65$ is fixed. Thus all
temporary rounded counts and means cost $O(M\ell^3)$
to build, including their addresses and rounding with
the power-of-two divisor $K$. The $N_y$ and their sums
have $O(B+p)=O(\ell)$ bits since the factors $Q X$ and
$\sum_s X$ have fixed width. The product initialization,
exact divisions by positive constant-width integers,
multiplications by constant-width integers, additions
and updates therefore take $O(MB\ell)$ bit work.
Long division and multiplication use serial bit
arithmetic against fixed-width factors. Arrays can
use padded power-of-two strides for shifts in address
calculations. Write the chosen table and one shifted
spectral array, then discard all temporary data.
The final recoding fits $O(M\ell^2)$, using Gray
updates, fixed-width shifts and addressed slot writes.
As $\sum M=O(n)$ and setup.md charges the starting
Walsh transforms, joint preprocessing including both
states is $O(n(\log_2 n)^3)$.
