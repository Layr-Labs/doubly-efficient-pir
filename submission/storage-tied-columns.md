# Compact code replacements that preserve probes and reduce state

After the final Walsh orientation trial, consider a
selected full two-bit component with sparse adaptive
compact layout, $p<128$ and $1\le d\le5$.
The current generator has all designated parity-support
columns fixed. Try replacing one column outside that
support by any different nonzero message-space vector.
This preserves its parity space, layout basis rule,
record size, dimension, and upload.

For each trial require the repeated raw volume to be
at most the current volume, which is below $M$.
Compute the distinct union size exactly using the
subspace Möbius formula of layouts.md, using one
cutoff count at $M$ per subspace. Require it to
be at most the current union size. Compute the exact persistent
Walsh length of the proposed sparse layout with
the same chosen orientation rule as in the
preceding plan. Use its public retained-coset
ranks and exact number of selector slots.
Require this length to be at most its old value.
At least one of union size and state length must
strictly decrease. Of the admitted trials choose
one with smallest union size, then smallest state,
then increasing column index and replacement value.
Otherwise keep the previous component.

Since the component fills the record cube, the raw
count is exactly $2|E|$ on every raw mask. Some
legal translated target lies outside $E$.
For every such $y$ each coset of $L_y$ contains
at least two real records, so arbitrary
mod-five coset sum vectors can realize the
old and new compact upper lengths. The resulting
actual worst-case total is
$2|E|+2+75g-\lceil3g/5\rceil$ for each code,
with unchanged $g=2^{p-d}/32$.
Consequently the change does not increase
worst-case probes or total messages. The raw
state length and the maximum persistent bits do
not increase either. When only the Walsh length
decreases, the compact probes and wire totals
are exactly equal. The full-support dummy argument
carries these comparisons to the whole plan.

## Reusing the state count across trials

The exact rank-suffix algorithm in layouts.md and
independent-orientations.md suffices for each trial.
The parameter $d$ is at most five and the support
has fixed bounded size. There are fewer than
$p2^d$ candidates. Their rank calculations and
Möbius tests therefore take polynomial bit work
in the address width, with no stored directory
or query-dependent preprocessing. Only the
winning raw volume and layout are materialized.
The code replacement retains the preceding six
bounds and all direct probe bounds.

One can compute the same state comparisons with
a shared weight array when the old and trial
columns outside the support span the message
space. In that case each orientation passes
the public nonempty rank pretest, since its
fixed zero coordinates are inside the support.
For each orientation and representative choice
on the support, let $a$ be the sum of the
selected fixed-one columns and let $V$ be the
span of its selected free columns on the
support. Outside positions are all free, and
the pivots lie inside the support. If the
outside selected columns span $U$, that
choice is retained precisely when $a\in V+U$.
Weight each retained choice by its level
record width. Sum these weights to get $w(U)$.

Let $f(U)$ count subsets of outside positions
whose chosen columns span exactly $U$.
If $m(T)$ counts all outside columns in $T$,
with repetitions, then
\[
  \sum_{U\subseteq T} f(U)=2^{m(T)}.
\]
Indeed one may select any subset of the
positions whose columns lie in $T$.
Inverting on the subspace lattice gives
\[
 \sum_U w(U)f(U)=\sum_T 2^{m(T)}
         \sum_{U\supseteq T}\mu(T,U)w(U).
\]
The inner array is common to all such trials
because all support columns stay fixed.
Add $2(M-|E|)$ selector bits. This yields
the exact same public state lengths from
fixed-dimensional arithmetic. If the
out-of-support rank condition does not hold,
use the original separate rank test.
The shared array also costs polynomial
work in the address width and no stored bits.

## A compact power example

At $s=2^{23}$ use the dimension-five code and
support of the second example in rates.md.
The earlier orientation trial yields level
counts $(59467696,56416730,38005919)$ at
levels three, four and five, with widths
11, 8 and 16. Its Walsh state is 1721850244
bits. Its raw set has size 55782 and repeated
volume 64064. In the table below $i$ numbers
the changed physical column from zero and $h$
denotes the replacement. These are the six
single changes passing all the weak comparisons.
All six have the same raw cardinality and
volume as the current code.

| $i$ | $h$ | Walsh state bits |
|---:|---:|---:|
| 17 | 18 | 1639878147 |
| 18 | 18 | 1639870771 |
| 19 | 18 | 1639830698 |
| 17 | 29 | 1721850244 |
| 18 | 29 | 1721850244 |
| 19 | 29 | 1721850244 |

The choice replaces the value 17 in column 19 by 18.
The new level counts are $(56793186,53614024,36119776)$.
This saves 82019546 persistent bits with the same
exact 416308 probes and 44-bit upload.
The table illustrates the uniform rule.
