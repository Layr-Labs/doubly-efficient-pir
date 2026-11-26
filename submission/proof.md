# Actual first-width allowance for literal Mersenne digits

Set $\theta=(\log_2 3)/2$, $\xi=1-\theta$ and
$\ell=\lceil\log_2(n+1)\rceil$.
For $x\ge2$ let $I(x)$ count ceiling-log
iterations to reach at most two, and let
$r_0=\max(3,I(I(\ell)+2))$. Define $M_0$ as the
largest power of two with $(r_0+1)M_0\le n$.
If it does not exist, set $b_0=r_0+1$ and use
the raw-only branch and define $b_1=2b_0$.
Otherwise put $b_0=\lfloor n/M_0\rfloor$ and
$b_1=\lfloor 2n/M_0\rfloor$. Let $R=2b_0$, $r=b_0-1$, $I_4(x)=\max(4,I(x))$,
$s=\lfloor r/I_4(4r)\rfloor$, $B_*=2^s$ and
$s_0=\lfloor\sqrt r\rfloor$. All these integers
are computed exactly. Set
\[
 \sigma_*(n)=n\min\left(\frac18,\frac{43}{20r2^r},
     \frac{9\lceil\log_2(r+1)\rceil}{r^2 2^r},
     \frac{2s_0}{r2^r2^{s_0}},\frac{2s}{r2^rB_*},
     \frac{289}{100 b_1 2^{b_1}}\right).
\]
The protocol gives exact correctness and perfect
complete-view privacy for every $n\ge2$. It uses one
query and reply per role and no persistent client state.
Its two persistent states each have at most
$n+\sigma_*(n)/2$ bits and their sum is at most
$2n+\sigma_*(n)$. For all sufficiently large $n$,
\[
 \max(T(n),C(n))<(49/20)n^\theta b_0^\xi,
 \qquad
 \max(T(n),C(n))<(283/100)n^\theta r_0^\xi.
\]
Deterministic setup costs $O(n\ell/\log_2\ell)$
bit operations. Server and client online work are
each $O(n^\theta\ell/b_0^\theta)$ bit operations.
The jointly supported envelopes are in bounds-proof.md.

## Public partition and state choice

Use the raw-only branch if $4R>\ell$ or $M_0$
does not exist. Otherwise with $N$ bits remaining
choose the largest power of two $M=2^p$ with
$RM\le N$. If none exists or $M<32$, put the
remaining suffix on role zero as literal bits.
Its length is below $32R$. Otherwise the next $bM$
bits form a component, with $b=\lfloor N/M\rfloor$.
The leftover length is less than $M$.
Every ordinary component has $R\le b<2R$.
Their powers strictly decrease since $R\ge2$.
At large $n$ the first power is $M_1=M_0/2$:
the choice $2b_0M_1\le n$ holds, while
$2b_0M_0>n$ follows from $n<(b_0+1)M_0\le2b_0M_0$.
Its first width is $b_1\in\{2b_0,2b_0+1\}$.

We have $r_0\le r\le2r_0$ and $r\to\infty$,
and every primary width is $O(r)$. For a useful
upper bound put $t=\log_2\log_2\ell$ at large $\ell$.
The iteration count $I(I(\ell)+2)$ is at most
$I(\ell)$. After four ceiling-log iterations from
$\ell$ the value is $O(1+\log_2\log_2 t)$; no more
than that many steps remain. Thus
$r=O(\log_2\log_2 t)$. Since $I_4(4r)\to\infty$,
$s=o(r)$ and $B_*=2^{o(\log_2\log_2 t)}=o(\log_2 t)$.
It follows that $2^{O(B_*+r)}=t^{o(1)}$ with a fixed
implicit constant. In particular it is bounded by
a fixed power of $\log_2\log_2\ell$. These estimates
also imply $2^r=O((\log_2\ell)^2)$.

In an ordinary component with $p\ge\lceil\ell/2\rceil$,
try the Mersenne mode if its exact public palette and
auxiliary guards in input-palette.md and projected-labels.md
hold. Use modulus $Q=2^b-1$ and the prescribed missing
input label per public palette block. Store each recoded
source digit and each canonical Walsh coefficient in
exactly $b$ bits, on role zero and role one respectively.
The auxiliary label streams have two arrays, one $H$-bit
index record per chunk and one $Kb$-bit dictionary record
per region and block position. Their two states use the
projected layout of projected-labels.md. No recursion
on metadata is needed.

A primary component that does not select the Mersenne
mode is canonical. Use $Q=2^b+1$, store the original
$b$-bit digits on role zero and the $(b+1)$-bit
canonical Walsh values on role one. It has no metadata.
All arrays use literal fixed-width fields with public
bases in component order, primary then index then
dictionary, plus the role-zero suffix.

Let $m$ be total true auxiliary bits, $J$ the total
auxiliary record count, $a_c$ the total record count
of the canonical primary components, and $n_{\rm suf}$
the raw suffix length. The exact state lengths are
$n+m$ and $n-n_{\rm suf}+a_c+m+J$.
Test both against $n+\sigma_*(n)/2$ and their sum
against $2n+\sigma_*(n)$ by clearing denominators.
The layouts, lengths and gates depend only on $n$
and are computed before reading the database.
If any gate fails, the raw-only branch stores and
returns the database on role zero, with no role-one
state and both queries empty. The gate passes for
all sufficiently large lengths by the proof below.

## Punctured geometric query on every primary array

In an ordinary cube of dimension $p\ge5$ choose the
least nonnegative integer $d$ with $2\cdot4^d3^p\ge4^p$.
Write $c(v)$ for the generator image of a message
$v\in\mathbb F_2^d$ and put
\[
 E=\bigcup_{v\ne0}\{x:x\odot c(v)=0\},\qquad
 A=\sum_{v\ne0}2^{p-\operatorname{wt}(c(v))}.
\]
Here $\odot$ is coordinatewise multiplication and $\operatorname{wt}$
is the number of one bits. A uniformly random column gives
a fair bit for every nonzero message. Independent columns
therefore give $\mathbb E A=(2^d-1)(3/2)^p$.
Fix columns in ordinal order, trying each $d$-bit
column and choosing the least one with minimum
conditional expected $A$. The exact summand for each
message is $2^{j-\operatorname{wt}(c(v)_{\le j})}
(3/2)^{p-j}$ after a prefix of $j$ columns.
This costs $2^{2d}\operatorname{poly}(\ell)$ charged
bit operations and yields $A\le(2^d-1)(3/2)^p$.
The dimension rule gives $d=\xi p+O(1)$ and
$1/\sqrt2\le z=2^{d-\xi p}<\sqrt2$.
For $p\ge5$ it also gives $d\ge1$ and $A<M$,
since $M^\xi\ge (2/\sqrt3)^5>\sqrt2$.
A nonzero kernel message would contribute $M$,
so the code has rank $d$. The same code construction
applies to the two auxiliary cubes.

Let $w$ be the largest ordinary mask width, or zero.
For an ordinary target let $a$ be its local record
ordinal, zero-extended to $w$ bits; for a raw suffix
target put $a=0$. Sample one uniformly random
$w$-bit word $u$ and send $u$ to role zero and
$u+a$ to role one, with binary vector addition.
Each primary component uses the low $p$ bits of each
share. In the target component write $x,y$ for the
two local shares, so the desired ordinal is $i=x+y$.

Role zero returns its literal digits at $x+E$ in
increasing numerical order of $E$ before translation.
It also returns the raw suffix. Role one makes
$L_y=\{y\odot c(v):v\in\mathbb F_2^d\}$.
If this space has dimension less than $d$, it sends
no coefficients for the component. Otherwise it
enumerates $L_y^\perp$ in the Gray order of an
ordered basis from deterministic elimination and
returns the fixed-width canonical coefficients.
The client regenerates both orders from the shares.
Only the target component's decoded digits are needed.

If the rank drops in the target component, some
nonzero $v$ satisfies $y\odot c(v)=0$ and hence
$y\in E$, so the target digit is already returned
by role zero. In the full-rank case, write $f$ for
the ring digit array and $\widehat f$ for its
unnormalized Walsh transform. The center-inclusive
flat sum is
\[
  \sum_{h\in L_y}f(i+h)
    =2^{d-p}\sum_{s\in L_y^\perp}
                   (-1)^{\langle i,s\rangle}\widehat f(s).
\]
Indeed the character signs sum to the size $2^d$
on the annihilator and cancel elsewhere; the odd
modulus makes division by a power of two possible.
For a nonzero $v$, the other digit at
$i+y\odot c(v)=x+y\odot(1+c(v))$ was returned by
role zero because the offset is in $E$. Full rank
makes these $2^d-1$ offsets distinct. Subtract all
these digits from the flat sum in the odd ring.
This recovers the target ring digit exactly.

## Label recovery from the same two mask shares

In every Mersenne component derive both auxiliary
query words by projecting the local primary query
share as specified in projected-labels.md. The two
projections of the target record ordinal are precisely
its chunk index and the index of its region-position
dictionary column. Both projections are binary linear
maps. Thus the obtained query words sum to the
correct two auxiliary record ordinals in the target
component. The client decodes both records from the
answers in the same round, selects the row named by
the recovered index, and applies the inverse missing
label map to the recovered primary ring digit. All
other components are answered under the same rule.
The client needs only the target component's results,
and needs no auxiliary results for a canonical or
raw suffix target. Every reply field order and length
is prescribed by the public layout and the local
share, which the client already knows.

Each role receives a single uniform $w$-bit word
or the fixed empty query in the raw-only branch.
The two projections and their correlations with the
primary queries are deterministic functions of that
one local word and the public layout. Hence its
whole query vector, including the derived words,
has the same distribution for every target. Fixed
deterministic setup and answer procedures make all
probes, values, transient work and replies functions
of fixed setup and that local word. This proves
perfect complete-view privacy. Correctness in both
auxiliary arrays uses the same puncture and Walsh
identities as in the primary canonical mode, on
every branch. The only protocol randomness is the client mask.
All database-dependent setup appears in the
charged states. The two queries are sent before
any reply is received.

## State allowance

Set $\omega_1(n)=n/(b_1 2^{b_1})$.
At large $n$ the palette and projection guards pass
uniformly on all ordinary components with
$p\ge\lceil\ell/2\rceil$, by the width estimates and
the guards' proofs. The first component has
$p=\ell-O(\log\ell)$, so it uses Mersenne mode.
Thus the canonical primary record count $a_c$ is
$O(\sqrt n)$ by the strict decrease of their powers.
Since $b_1=O(\log\ell)$, this is $o(\omega_1(n))$.

The metadata estimate in input-palette.md gives
at most $(1/\ln 2+o(1))2^{-b}$ bits per original
record, uniformly. Charge the first component at
its actual width $b_1$. It contributes
$M_1 2^{-b_1}\le\omega_1(n)$ to the weighted volume.
The remaining original length is below $M_1$, and
every subsequent component has width $b\ge R=2b_0$.
Their combined contribution is below
\[
 M_1/(R2^R)
  =\frac{2^{b_1-R}}R\, M_1 2^{-b_1}
  \le \frac{2}R\omega_1(n).
\]
The sum is therefore at most
$(1+2/R)\omega_1(n)$, including both width phases.
Consequently $m\le(1/\ln 2+o(1))\omega_1(n)$.
The two auxiliary record widths are at least $B_*$,
by projected-labels.md, so
$J\le m/B_*=o(\omega_1(n))$ as $B_*\to\infty$.

The first three positive terms of the logarithm
series in bounds-proof.md give
\[
 \ln2>2\left(\tfrac13+\tfrac1{81}+\tfrac1{1215}\right)
       =\tfrac{842}{1215}>\tfrac{693}{1000},
 \qquad \tfrac{2000}{693}<\tfrac{289}{100}.
\]
It follows that eventually each per-role excess over
$n$ is less than $(289/200)\omega_1(n)$, and the
aggregate excess is less than $(289/100)\omega_1(n)$.
The final arm of $\sigma_*$ is eventually the smallest:
its exponential denominator has exponent
$b_1\in\{2r+2,2r+3\}$, whereas the other arms have
exponential denominator at most $2^{r+o(r)}$ and
polynomial factors in $r$. The exact public capacity
tests thus pass eventually. The raw-only branch
enforces the same bounds at all lengths where used.
Compared with the allowance using $2^R$ alone,
the last arm includes another factor of two in the
odd-width phase and a smaller constant in both phases.

## Probes and communication

On a Mersenne component of size $M=2^p$, each
returned digit costs exactly $b$ bit probes and
$b$ reply bits. Its repeated raw count is at most
$zM^\theta$ by the construction of $A$, and its
spectral count is at most $M^\theta/z$.
Thus the total probe and reply charge is at most
\[
 b M^\theta(z+1/z)\le(3/\sqrt2)bM^\theta.
\]
The last inequality is convexity on
$[1/\sqrt2,\sqrt2]$. A canonical component has
the same bound with $b+1$ instead of $b$.
All auxiliary charges below count their literal
$v$ and $(v+1)$ bit fields on their respective roles.

The first retained component eventually uses Mersenne
mode and has $b_1\in\{2b_0,2b_0+1\}$.
Since $b_1M_1\le n$, its charge is at most
$(3/\sqrt2)n^\theta(2b_0+1)^\xi$.
The remaining true length is less than $M_1\le n/(2b_0)$.
Each subsequent step leaves less than $1/R$ of the
remaining length. Since all widths are $O(b_0)$,
the sum of the tail primary charges is bounded by
\[
 O\left( b_0^\xi\, (n/(2b_0))^\theta/
                  (1-R^{-\theta})\right)
   =o(n^\theta b_0^\xi).
\]
The suffix has $O(b_0)$ bits. The auxiliary charge,
including its replies, is
$O(2^{-\theta r+\xi s}n^\theta b_0^\xi)$
by projected-labels.md, which is lower order.
The upload consists of two words of at most $\ell$
bits each and is lower order as well.

Using $2^\xi=2/\sqrt3$, the resulting first-width
leading upper constant is $(3/\sqrt2)2^\xi=\sqrt6$.
Since $b_0<2(r_0+1)$ and $r_0\to\infty$, the
uniform leading constant on $n^\theta r_0^\xi$
is at most $\sqrt6\,2^\xi=2\sqrt2$.
The strict constants in the theorem follow from
$49^2>6\cdot20^2$ and $283^2>8\cdot100^2$.

## Charged online and setup computation

Each global address fits $O(\ell)$ bits. Use the
uniform variable-stride multiplication in addresses.md.
A literal field transfer, ring operation on the field,
or mask and Gray cursor update costs $O(\ell)$ bit
operations, including full addresses. Auxiliary
field arithmetic fits this charge by the guard on
the squared auxiliary widths.

Regenerate codes by the stated conditional expectation.
Enumerate repeated raw witnesses by Gray walks,
translate and deduplicate by a constant number of
radix passes of width $\lfloor p/4\rfloor$ for
a cube of dimension $p\ge5$. This uses
$O((A+2^{p/4})\ell)$ bit operations including all
addressed transfers and bucket initialization.
The client knows both query shares and the public
sorted raw list and selected coefficient order.
It can compute the payload spans and skip all
unneeded replies using charged $O(\ell)$-bit length
and pointer arithmetic. For the desired cube, find
raw correction terms by binary search of their offsets
and use elimination and a Gray walk for the spectral
terms. Each character sign takes an inner product
of at most $\ell$ bits or a Gray update. The raw
correction searches, modular inverse normalization,
code generation, elimination and width planning cost
$2^{2d}\operatorname{poly}(\ell)$ per relevant cube
plus polynomial public planning. For the Mersenne
ring the power of two is invertible with a cyclic
bit shift normalization, and for the plus ring a
power can be reduced using $2^b=-1$ followed by
short residue arithmetic. Ordinal projections, row
selection and the inverse input-label map use
the charged address procedure.

There are $O(\ell)$ primary and auxiliary cubes.
The code and radix-bucket overheads are lower order
since $2\xi<\theta$ and $1/4<\theta$.
The primary scans and walks therefore cost
$O(\ell\sum M^\theta)=O(n^\theta\ell/b_0^\theta)$
by strict geometric decrease and $M_1\le n/(2b_0)$.
Projected-labels.md bounds the auxiliary work by the
same expression times $O(2^{-\theta r+\xi s})$.
The servers and the client meet the stated bounds.

Setup.md, input-palette.md and transform.md give the
deterministic charged construction, including all
persistent metadata and the bit costs of temporary
work. All state layouts are literal. The groupings
used internally by the fast Walsh transform are
discarded after setup. The total preprocessing
cost is $O(n\ell/\log_2\ell)$.

## Relation to earlier work

The first literal Mersenne layout bounded all label
arrays using the minimum width $R$. The first
component's actual width can be $R+1$. Its label
volume then has half the exponential factor, and
the shorter components, with weights still taken
at width $R$, contribute only a vanishing fraction
on that scale. Exact state gates use this refined
bound. Both literal replies and the projected-label
queries use the same one-round geometry.

Henzinger and Ragavan's finite-difference protocol uses
grouped nearby evaluations, and their modular-forms
method uses cone-delta expansions. This construction
uses binary punctures and their annihilators over an
odd ring, along with the projected queries for the
missing input labels. [Finite-difference PIR](https://eprint.iacr.org/2025/2008)
and [PIR from Modular Forms](https://arxiv.org/abs/2611.11859).
