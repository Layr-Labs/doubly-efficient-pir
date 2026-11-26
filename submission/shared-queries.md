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
every nontrivial component.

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
