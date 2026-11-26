# Balanced address trials for the selected compact layout

After selecting the public plan in rates.md, consider
its padded components that use the adaptive 32-coefficient
compact layout with standard address order. Apply the
following test only for $p<128$, $d\ge2$, a nonzero
highest generator column, and
\[
             \lceil s/2\rceil>M/2+|E|.
\]
The hash trials keep the code, record width $b=2$,
Walsh layouts, and upload of the selected component.

Let $k=\min(9,p-1)$ and $w=p-k$. Write a physical
record address as $(x_{\mathrm{hi}},x_{\mathrm{lo}})$,
in decreasing significance. For each integer
$i=0,\ldots,31$ use seed
$h_i=(2^w-1-13i)\bmod 2^w$.
The $j$th row of a binary matrix $A_i$, numbered from
the least significant high bit, is the length-$w$
left rotation of $h_i$ by $j$ places. Consider the
linear bijection
\[
 J_i(x)=(x_{\mathrm{hi}}+A_i x_{\mathrm{lo}},
                       x_{\mathrm{lo}}).
\]
Its inverse applies the same XOR. Place the real
records in the logical order $J_i(x)$, with the same
public zero padding. Both directions cost $O(p)$
bit work, since $k\le9$.

Compute the histogram $H_i(t)$ of the distinct
offsets in $E$ by the high $k$ bits of $J_i(x)$.
Write $a=\lceil\lceil s/2\rceil/2^w\rceil$.
For raw mask $r$, its translated count of offsets
in the first $a$ logical buckets is
\[
 C_i(q)=\sum_t H_i(t)1_{t+q<a},
\]
where $q$ lists the high bits of $J_i(r)$, and
$t+q$ is binary vector addition. All $q$ can
occur since $J_i$ is onto. The bound
$B_i'=2\max_q C_i(q)$ holds for real raw probes
and raw reply bits. It is an equality for their
worst cases if $s=2^{w+1}a$, because then all
those buckets are completely occupied by real
bits. Use exact XOR convolution on $k$ bits:
transform both vectors by the integer Walsh
transform, multiply entrywise, transform again,
and divide by $2^k$. All integer sizes are $O(p)$
and $k$ is bounded. This gives the full translated
histogram at the charged address cost. Compute
all maps and histograms on the public offset list,
in $O(|E|\log_2 n+\operatorname{poly}(p))$ time.
Choose the least $B_i'$ over the 32 trials, with
ties by increasing $i$, and apply it only if
strictly below the original $B$ of proof.md.

## Simultaneous baseline witness

The original raw count attains $B$ at raw mask
$r=0$. The size condition ensures a legal target
record with most significant address bit one and
$y\notin E$ at this mask. The highest generator
column is nonzero. Therefore $L_y$ contains a
direction toggling that bit. Every coset contains
$2^{d-1}\ge2$ distinct records from the fully real
lower half. Their two-bit digits can realize
any mod-five coset sum independently, so the
annihilator Walsh values are arbitrary.

Write $g=5t+u$ for the number of compact chunks.
Place $t$ chunks at each of the five possible
top quotients. For $u=1,2,3,4$ respectively choose
additional distinct quotients from the lists
$(0)$, $(0,1)$, $(0,1,2)$, $(0,1,2,3)$.
The smallest additional long-pair count among
the four modes in layouts.md is respectively
$0,0,1,1$, which equals $\lfloor2u/5\rfloor$.
Every chosen quotient is feasible by the nested
radix reconstruction. Thus the maximizing mode
has exactly $\lceil3g/5\rceil$ shorts in the
worst branch. The baseline total worst case is
$B+2+75g-\lceil3g/5\rceil$, simultaneously
attained at the same raw mask for probes and
reply bits. The upload is public and fixed.

The new layout keeps the same Walsh upper and
has a strictly smaller raw upper if selected.
Hence every selected component lowers its
actual worst case for probes and total messages.
The corresponding global maxima cannot increase,
since the baseline components' maxima add via
full-support dummies, and the new components'
conditional branch bounds sum. The Walsh state
has the same number of arrays, record fields and
selectors since their retention depends on the
code and orientations, not on logical record
placement. It is recomputed for the new $D$.
The raw role has the same number of true bits.
Using $J_i$ in setup and in the query algorithms
keeps all charged costs as in balanced-order.md.
No parameter for a future query depends on the
database. The earlier eventual padded and real
probe bounds remain jointly valid.

## An exact compact example at a whole-bucket size

At $s=901120$, the earlier plan selects the
standard compact $p=19,d=5$ layout, with
$|E|=18820$, raw count $36554$, and $g=512$.
The fixed public standard generator and shortened
support are the same as in the first example in
rates.md. There is no strict permitted column
replacement at this width and length.
The best whole-size ordinary binary candidate
and all other compact dimensions have larger
direct bounds. The first three set powers
$2^{19},2^{18},2^{16}$ have respective least
direct bounds $44176,25985,7835$ by the same
finite component comparisons, whose sum already
exceeds the selected whole-size bound.

Here $k=9,w=10$ and $a=440$. The integer
maxima $\max_q C_i(q)$ over the seed list are
\[
\begin{split}
(&16505,16233,16253,16235,16255,16260,16232,16277,\\
 &16273,16245,16229,16283,16249,16264,16275,16275,\\
 &16207,16281,16271,16351,16265,16243,16277,16257,\\
 &16240,16257,16213,16385,16231,16311,16287,16247).
\end{split}
\]
They are obtained by the exact transform above
on the histogram of the fixed distinct offsets.
The selected seed is $815$, and the maximum
$16207$ occurs at high mask $q=320$.
There is no final partial bucket, so the exact
new raw maximum is $32414$.

For a raw mask attaining this maximum, the
translated legal targets form a set of size
$s/2>M/2+|E|$. The condition that the
highest logical bit is constant along $L_y$
defines a proper binary linear subspace of
possible $y$: all products of the highest row
of $J_i$ with $y\odot c(v)$ must vanish, and
at the highest physical coordinate this row
has a one and the generator column is nonzero.
Thus a legal $y$ lies outside both that subspace
and $E$. Every coset of $L_y$ has half its
records in the completely present logical lower
half. The preceding argument realizes arbitrary
coset sums and attains the compact worst case
simultaneously with the new raw maximum.
The exact probes decrease from $74648$ to
$70508$, with the same 38-bit upload.
Before the final orientation trial, the sparse Walsh
layout has $168469845$ bits in both cases.
