## 42. One 76-bit record for the short-prefix choices

This refinement applies only when Sections 39–41
choose variable prefixes and the public conditions
in Section 43 hold. It keeps their 32-coefficient
cosets, code, raw role, and query masks. Replace the
five physical versions of each orientation by one
76-bit record per coset. To construct it, divide
the original chunk integer $z\in[0,5^{32})$ by
$2^{72}$, getting remainder $r_z$ and quotient
$q_z$. The quotient lies in $\{0,1,2,3,4\}$
because $5^{32}\le5\cdot2^{72}$. Store the 72 remainder
bits and four Boolean functions of $q_z$:
\[
 b_0=\mathbf1[q_z\in\{0\}],\qquad
 b_1=\mathbf1[q_z\in\{0,1\}],\qquad
 b_2=\mathbf1[q_z\in\{1,2\}],\qquad
 b_3=\mathbf1[q_z\in\{0,1,3\}].
\]
The following four decoding procedures read two
or three of these bits. Every read and conditional
address choice is charged.

* Mode 0 starts with $b_1$. On one, read $b_0$ to
  distinguish 0 and 1. On zero, read $b_3$.
  A one gives 3, and a zero leaves 2 or 4,
  distinguished by $b_2$.
* Mode 1 starts with $b_2$. On one, read $b_1$ to
  distinguish 1 and 2. On zero, read $b_3$.
  A zero gives 4, and a one leaves 0 or 3,
  distinguished by $b_0$.
* Mode 2 starts with $b_3$. On zero, read $b_2$ to
  distinguish 2 and 4. On one, read $b_0$.
  A one gives 0, and a zero leaves 1 or 3,
  distinguished by $b_1$.
* Mode 3 starts with $b_3$. On zero, read $b_2$
  as in mode 2. On one, read $b_1$.
  A zero gives 3, and a one leaves 0 or 1,
  distinguished by $b_0$.

The respective sets of quotients needing three
bits are $\{2,4\},\{0,3\},\{1,3\},\{0,1\}$.
Consider the five-element list of modes
$0,0,1,2,3$, with mode 0 counted twice.
Every quotient is long in exactly two of
these five positions, and short in exactly
three. Thus every set of $g$ chunks has a
single mode with at least $\lceil3g/5\rceil$
short chunks. At setup store the smallest
mode with the most short chunks at each
nonempty Walsh query, using just two bits
indexed by $y$. Four short-flag arrays per
orientation can be counted by the same
restricted Walsh algorithm of Section 40,
using the four mode predicates given here.
The repeats of mode 0 enter only the averaging
proof, and require no extra storage.

In a nonempty reply the server reads and
sends the two mode bits, then for each coset
sends the 72 remainder bits and whichever
two or three addressed quotient bits the
specified tree reads, in tree order.
The client knows the mode and can follow that
tree on the transmitted bits, which determine
the exact chunk integer and its mod-five values.
The empty branch has no mode bits. The direct
probe and reply upper is therefore
\[
   V_{\mathrm{compact}}=
         B^{(2)}+2+75g-\lceil3g/5\rceil .
\]
If there are $b$ orientations, the Walsh state
is $76 b M/32+2M$ bits, instead of
$375bM/32+3M$. The raw state is still exactly
$n$ bits, and the aggregate state is
$n+76bM/32+2M$. This saves
$299bM/32+M$ persistent bits on each
size where the compact form is used.

## 43. Comparing exact worst cases and preserving the envelopes

Enable this representation only when the previous prefix
plan's dimension is at least one, its ambient record
width $p$ exceeds the designated prefix length $K$, and
there is a record index $y$ in the lower half of
$\mathbb F_2^p$ outside its raw union $E$.
This last condition is public and can be checked by
scanning the sorted raw offsets for a missing index.
It holds eventually on every selected variable-prefix
branch because $|E|=O(M^\theta)=o(M)$.
Also $p>K$ and $d\ge1$ hold eventually there.

We give a lower bound on the old worst case on
every enabled size. Use such a $y$ as the legal
target record with raw mask zero, so the weighted
raw maximum $B^{(2)}$ is attained. The lower half
of the record array is fully in range. Choose all
database records in the upper half to be zero.
Since $y$ has top bit zero, $L_y$ is contained
in the subgroup on the lower $p-1$ coordinates.
The corresponding Fourier subset therefore
contains both top bits for each of its
lower-frequency indices. The Walsh values
at these two frequencies are equal, owing to the
chosen zero upper half. Moreover the values on the
lower-frequency list can be prescribed arbitrarily
over $\mathbb Z/5\mathbb Z$. Indeed they are the
invertible Walsh transform of the sums of the
records over cosets of $L_y$ within the lower
half. Each such coset has at least two legal
records since $d\ge1$. Two values in
$\{0,1,2,3\}$ can sum to every residue
modulo five, so every desired coset sum can
be realized independently. Orthogonality gives
the asserted invertible transform on the
quotient, since its dimension is binary and
powers of two are units modulo five.

All layout directions are in the first
$K<p$ coordinates. Thus the old query's chunks
pair by top bit, and the two chunks in each
pair have identical arbitrary mod-five
integer values. There are $g/2$ chunks
with top bit zero. To make the old selector
read many long words, choose their values
with quotient $z\mathbin{\mathrm{div}}(K_0/5)$
in $\{0,1,2,3,4\}$ and with a fixed remainder
in $[S_0-3K_0/5,K_0/5)$.
This interval is nonempty since
$S_0<4K_0/5$, an exact integer comparison.
In the old five rotated versions each such
chunk is short in exactly three cyclically
consecutive modes determined by its quotient.

Write $g/2=5t+u$ with $0\le u<5$.
Assign $t$ chunks of each quotient and
then $u$ residual quotient values, distinct.
For $u=3$ choose the three residual values
$0,2,4$; for other values of $u$, any
distinct residual values work. Then the
maximum number of short chunks in any
mode in the lower half is at most
$3t+\lceil3u/5\rceil=\lceil3(g/2)/5\rceil$.
For $u=3$ no cyclic interval of three
values contains all three chosen values.
The other cases follow from each
window's length and the total number of
selected quotients. Duplicating across the
top bit gives at most
$2\lceil3(g/2)/5\rceil\le\lceil3g/5\rceil+1$
short chunks in the old best mode. The
freely assignable lower-half Walsh values
realize exactly this construction for
the one legal target and mask in question.
Consequently the old worst-case probe
count is at least
$B^{(2)}+3+75g-(\lceil3g/5\rceil+1)$,
which is $V_{\mathrm{compact}}$.
It has the same old reply lower and
unchanged upload $2p$. This establishes
no increase in worst-case probes or
communication on every enabled size.
It compares maxima over databases,
targets and randomness separately.

The mode table preparation has the same
$O(n(\log_2 n)^2)$ charged work as in
Section 40, using four indicator transforms
instead of five per orientation. All
persistent addresses, quotient tests,
client decoding and extra bits are
charged in the earlier $O(T\log_2 n)$
online work. The $\Theta(n^\theta)$
probe count follows from the nonempty
Walsh branch, since every chunk reads
at least its 72 remainder bits.
The same six structured envelopes and
the direct $2.649N^\theta$ bound hold.
Local behavior remains deterministic
from local query and setup, and all
coefficients are recovered exactly.

At $n=2^{20}$ the prefix branch has
$p=19,d=5,K=10$ and $g=512$,
and the raw union has size 18820,
strictly smaller than $M/2$.
The compact representation is enabled.
The direct upper becomes
$37640+2+75\cdot512-308=75734$,
with the persistent saving stated in
Section 42 for the same orientation count.
