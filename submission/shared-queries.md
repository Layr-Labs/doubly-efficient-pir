# One pair of masks for the entire selected partition

Apply this final query change after selecting all
components and local layouts. Use their logical
record addresses. Every relevant physical-to-logical
map $J$ is invertible and binary linear, including the
identity in a standard layout. All power components
in a prefix or pure partition fill their physical
record cubes. A fixed capped prefix and the
residual tail may each contain one padded
component, so there are at most two padded
components in total. Each contains all records
in its lower logical half because the occupancy
is at least half of its physical record capacity.
A length-one component needs no mask.
Parity-table components use full mask cubes
of dimension their true bit length, with
local target shift a coordinate unit.
For a merged table this is the unit in the
public concatenation of its bits. Use its
merged mask width in the final projection.

Let $h$ be the greatest address width among full
components, or zero when there is none. Let $b$
be the number of padded components and let
$p_1,\ldots,p_b$ be their address widths. Put
\[
 h_0=\max(h,p_1-1,\ldots,p_b-1),\qquad w=h_0+b .
\]
For a full ordinary component of width $p_c$
or a parity-table component of mask width $p_c=s$,
define
$\pi_c:\mathbb F_2^w\to\mathbb F_2^{p_c}$ as
the low $p_c$ bits. For padded component $a$,
use the low $p_a-1$ bits followed by bit $h_0+a-1$
of the common word, where the lowest bit has
index zero. Each padded component has a private
reserved position outside all other projections.
This defines a public linear surjection for
every nontrivial component. In either joint
padded refinement below, reverse the order
of the nonreserved core bits within both
padded projections, keeping their reserved
bits as the highest logical positions.
The projections are still linear surjections.
For the target component with logical record
address $i_c$, pick a word $v$ with
$\pi_c(v)=i_c$. Set all unspecified bits to zero.
Every padded component other than the target
has zero in its reserved position.
For a parity-table target set the target's
projected component word to its corresponding
coordinate unit, by assigning its low $s$ bits
and setting all remaining bits to zero.
For a singleton target use $v=0$. The projected
dummy record $\pi_a(v)$ at every other component
$a$ is legal. Full components contain every
record. When a padded component is inactive,
its reserved bit is zero, placing its projected
record in the completely present lower half.
Use the first actual bit of each ordinary
dummy record. No legality condition is
needed on a parity-table dummy shift.

Sample $R$ uniformly in $\mathbb F_2^w$ and send
$R$ to the raw role and $Y=R+v$ to the Walsh
role. Each role expands its word into the earlier
physical component query using
$J_a^{-1}\pi_a(R)$ or $J_a^{-1}\pi_a(Y)$.
In the joint padded rule, add each
component's chosen public local logical
offset to both projected masks
before applying $J_a^{-1}$.
A parity-table role instead uses its projection
directly as its table address.
For an ordinary component the sum is the physical index
$J_a^{-1}\pi_a(v)$ by linearity.
The earlier two replies recover the requested bit.
The client knows the projections and all the
earlier public reply syntax and can ignore
dummy reconstructions. Every operation is
finite, with no stored client information.

Both common mask words are separately uniform
on the same fixed domain for every target.
The full local view is a deterministic function
of that word and the preceding local state,
whose setup is independent of the target.
This proves exact one-server privacy for
the whole partition with the correlated
component queries.

## Joint half-width price for the preceding padded trial

Use this option when both padded components
have the growing fine-bucket profiles $g_1,g_2$
from scalable-packed.md. Their data layouts
and local logical address orders are unchanged.
Their core projections are reversed as above,
so the low $k'_a-1$ core bits are the
nonreserved portion of the fine high mask
of component $a$, with core bit zero placed
highest among those. Use that common-core
ordering as the index of the profile.
The private reserved bit is the other
fine high bit. Let $f_a(u)$ be the larger
of the two $g_a$ entries for core value $u$,
one for each reserved bit.

Write $h_a=k'_a-1$, $H=\max(h_1,h_2)$,
and
\[
 j=\min\{h_1,h_2,\lfloor\min(p_1,p_2)/16\rfloor\}.
\]
Choose an integer $m<2^j$ by minimizing
\[
 \max_{0\le u<2^H}
  \bigl[f_1(\operatorname{low}_{h_1}(u))
      + f_2(\operatorname{low}_{h_2}(u\mathbin{\rm XOR}m))\bigr],
\]
where $\operatorname{low}_h$ takes the low
$h$ core bits, and break ties in integer
order. Use no shift on component one.
For component two, place $m$ in its high
logical nonreserved positions corresponding
to those first $j$ core bits. Add this offset
to its projections in both roles, as
specified above.

For any fixed common raw core value the
reserved positions of the two padded
components are separate. The maximum
over those reserved bits is therefore
the sum of the two displayed maxima $f_a$,
which bounds the raw probe count for that
core value. Every fine core value and
both reserved bits can occur under the
uniform common mask. At fine bucket-aligned
lengths both profiles are exact for
each of their high mask values, so the
joint bound gives the exact worst raw
total for these two components at the
chosen offset. At other lengths it is
an upper by the residual bucket proof.
It never exceeds the sum of the separate
maxima for the same choices. Add the
usual separate Walsh bounds and all
other component prices.

The full addressed evaluation of these
candidate offsets and high core values
costs $O(2^{H+j}\operatorname{poly}(p_{\max}))$
where $p_{\max}=\max(p_1,p_2)$.
Here $H+j\le9p_{\max}/16$,
strictly below $\theta p_{\max}$.
Computing profiles was already charged.
Maintain this rule for the candidate
plan comparison and regenerate it
with the same public inputs before querying.
No profile state is retained.

## Two-level pricing of two padded components

Use this option when both padded components
have middle and deep profiles from
scalable-packed.md. Their local logical
address orders are unchanged. Core bit zero
occupies the highest nonreserved logical
position. For level $t\in\{m,d\}$, put
$h_{t,a}=k_{t,a}-1$ and $H_t=\max_a h_{t,a}$.
Then the low $h_{t,a}$ common core bits in
reverse order give the nonreserved part of
component $a$'s high value. In that core
index order define $f_{t,a}(u)$ by maximizing
$g_{t,a}$ over the component's independent
reserved bit.

Retain the same shift search range
$j=\min\{\lfloor p_1/16\rfloor,\lfloor p_2/16\rfloor,
h_{m,1},h_{m,2}\}$.
For a shift $0\le v<2^j$ define
\[
 J_t(v)=\max_{0\le u<2^{H_t}}
    \bigl[f_{t,1}(\operatorname{low}_{h_{t,1}}(u))
         +f_{t,2}(\operatorname{low}_{h_{t,2}}
                                  (u\mathbin{\rm XOR}v))\bigr].
\]
Select the least shift minimizing $J_m(v)$,
then evaluate $J_d(v)$ only for that shift.
Use this deep price in the partition
comparison and use that shift if the plan
is selected. Use no shift on component one.
For component two, place $v$ in its
nonreserved logical positions for the first
$j$ core bits. Add this offset to the
projections in both roles.

For a fixed deep common core value, the
reserved positions are separate for the
two components. Maximizing independently
over those positions gives the sum in
$J_d(v)$. Every deep core value and both
reserved bits occur under the uniform common
mask. For a core and reserved assignment
attaining the price, any lift has exact
complete-bucket counts and loses at most
one partial bucket capacity per component.
Hence $J_d(v)$ is within
$O(\sum_a M_a^{1-\theta}p_a^2)$ of the
exact worst raw count at that shift.
It is exact when both lengths are aligned
at the deep level. These accuracy statements
are for the chosen shift.

Every middle entry is the maximum of its
deep descendants, so $J_d(v)\le J_m(v)$.
The deep price also cannot exceed the
sum of the independent deep maxima.
Add the usual separate Walsh and other
component upper bounds.

The middle search costs
$O(2^{H_m+j}p_{\max})$ addressed bit work,
with $H_m+j\le25p_{\max}/32<\theta p_{\max}$
by $3^{16}>2^{25}$.
Testing the selected shift at the deep level
costs $O(2^{H_d}p_{\max})=O(2^{\theta p_{\max}})$:
each step needs only a bounded number of
$O(p_{\max})$-bit shifts, masks, additions,
comparisons and addressed table accesses.
For the eventual large widths, the
deep scan costs $O(2^{\theta p_{\max}}/p_{\max})$,
using the $2H_p$ subtraction and
the strict gap at the middle exponent.
Even across all $O(\log n)$ cuts
with a repeated fixed prefix, the
sum is $O(n^\theta)$ for the large
qualifying components. The candidate
histograms are generated once per distinct
component and layout. Regenerate the
public rules from the same inputs before
querying and retain no profile state.

The reversed projection and paired shift
preserve the target difference, as both
local offsets cancel. For a padded target
invert its publicly reordered projection
when choosing the lift, still setting
the other reserved bit to zero. Ordinary
full, singleton and grouped parity lifts
are unaffected. Dummy padded differences
still have zero in their reserved positions.
Both complete common mask words remain
separately uniform, and all shifted
component views are deterministic from
their own common words and unchanged
setup state. Hence exact privacy and
correctness continue to hold.

## Exact upload and cost comparison

The former independently masked protocol can
produce each expanded execution on the same
database and target. Its full-support dummy
indices can take these legal projected values,
and every tuple of ordinary component masks
was possible. A table component always makes
exactly two probes and sends two bits, so its
cost comparison does not require a dummy unit
shift.
The same local component messages and persistent
probe sequences therefore occur in that protocol.
On every database, the new whole-plan worst-case
probe and reply counts are at most the former
ones. This comparison is applied after all
earlier layout guards, so it does not require
their lower witnesses to coexist under the
new masks. The states and preprocessing are
unchanged. Computing each projection and
physical image costs at most polynomial
address-width work per component, absorbed
by the charged online bounds.

The exact total upload is $2w$, in place of
the sum of the two independent masks for each
component. With $p_a$ denoting the physical
address width or parity mask width of each
nontrivial component,
$w\le2+\max_a p_a=O(\log_2 n)$.
If any saving in
this integer formula is positive, the complete
worst-case communication decreases by at
least that many bits, with the same proof
of perfect correctness and privacy. The
previous direct probe bounds and all six
structured envelopes remain valid.
For pure power partitions with standard
full addresses, the probe maxima can also
coexist under shared masks. Take $Y$ to be
the all-one word, so every nontrivial
component's translated query lies outside $E$
because its code has full rank. Choose $R=Y+v$.
The databases on the components may attain
their Walsh and raw maxima simultaneously
as in the preceding full-component proofs.

For example at $n=2^{20}+2^{12}+2^8$, the
public plan uses the three full power components.
Their selected record widths have physical
address widths 19, 11 and seven. The least
single-component direct bound exceeds their
sum, and the wide mixed tails are unavailable
at these widths. Total upload falls from 74
to 38 bits. This finite illustration does not
enter the formal claims.
