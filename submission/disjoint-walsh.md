## 19. Using both header layouts on disjoint blocks

The coefficient records and the flag array of Sections
17–18 support good blocks from either layout. Use both
without extending persistent storage. As before, a point
in the raw union gets an empty Walsh reply, the unpacked
fallback returns individual residues, and a query with
a small zero set uses its dedicated region.

For the remaining queries call the header layout selected
in Section 9 the primary layout, and the other one the
secondary layout. Each feasible header value in either
layout determines good blocks if its selected coordinate
pair consists of zeros of $y$. Such blocks are subsets of
$L_y^\perp$. Within either layout the blocks are disjoint.
The server works in this order:

1. Return all good blocks of the primary layout, in its
   previous header and Gray order. Each block covers four
   scheduled residues.
2. Return each good block of the secondary layout that
   is disjoint from all good primary blocks, in secondary
   header and Gray order.
3. Scan $L_y^\perp$ in its canonical Gray order and return
   one individual record for each remaining residue.

In step 2, every coefficient of the proposed block
already belongs to $L_y^\perp$. A coefficient there is
covered by the first step exactly when its primary
header value chooses a pair of zeros of $y$. For each
coefficient one can therefore test this by looking up
the primary header's good bit in a temporary table.
Step 2 requires four such checks for each proposed block.

In step 3 use that same lookup to exclude any point
covered in step 1. To test for coverage in step 2,
use the secondary header lookup to decide whether
its pair is good. If it is, clear that pair's two
coordinates to obtain its block representative and
test the four points in that block for step 1 membership.
The block was returned in step 2 exactly when none of
those four tests succeeds. This determines the coverage
of every point without any stored dictionary of emitted
residues. The client evaluates the same schedule using
$y$ and the public code. It reads seven reply bits for
each reported block and two for each remaining residue
and accumulates the same signed field sum. Each member
of $L_y^\perp$ contributes once.

The full and individual block decoders remain those of
Sections 15 and 17–18. The primary blocks are exactly
the same ones that were returned by Section 18. Each
additional disjoint block replaces four individual reads
of two bits each by at most seven probes. It also
replaces eight reply bits by seven. This saves at least
one probe and exactly one reply bit for each additional
block, on every database. The rest of the probe count,
including both nonpacked branches and the raw server,
follows its preceding count. The server's state and every
branch of its execution are deterministic from the database
and its own query, preserving complete view privacy.

Precompute the public orientation, good bit, actual
coordinate masks, and their projections to the other
header, at each header value of both layouts. This
takes $2^s\operatorname{poly}(m)$ bit operations and
temporary bits, generated only from the local query and
public data. Scans in steps 1–2 use the same consistent
nullspace systems as Section 12 and can maintain each
representative's other header projection by Gray basis
toggles. For step 2, XORing the stored projection masks
gives the other header values at the four block members.
For step 3 the ordinary nullspace iterator maintains both
header projections. After clearing or setting a secondary
pair, the first header value is obtained by clearing or
setting the stored projections of its masks. These are
constant numbers of word Boolean operations. At most a
constant number of direct index lookups and word bit
moves are required for each representative or point,
each charged $O(m)$ including its address. No arbitrary
within-word shifting is required inside a scan. Even if
every candidate is rejected, the partial scans have at
most $R$ elements each. The resulting online work is
$O((A+R)m)=O(T(n)m)$, since the worst-case total
probe count is at least $A$ and is at least $R/4$ on
any nonempty Walsh branch.
The same online bound holds for the client, including
all projections, reply addresses, and the reconstruction.
Preprocessing and the persistent state are identical to
Section 18. The same six structured envelopes follow.

## 20. A fixed-factor reduction in the worst case

Fix a size in packed mode and abbreviate the common raw
probe count to $A=|E|$ and the nonempty Walsh residue
count to $R$. Let $z_1,z_2$ denote the counts of zero
coordinates of $y$ in the primary and secondary bodies.
For any nonexceptional $y\notin E$, both bodies together
contain all zeros (some twice), so $z_1+z_2\ge m/32$.

For a uniformly chosen point $x\in L_y^\perp$, let
$W_1(x),W_2(x)$ be the extracted $t$-bit products from
the primary and secondary headers. If at least one of
two linear characters on these words is nontrivial,
the joint character is a quadratic phase on the
ambient $m$ coordinates. Its polar form has rank at
least $s$ because the headers are disjoint and each
nontrivial factor has full polar rank $s$ by Section 9.
Restriction to a subspace of codimension $d$ lowers
this rank by at most $2d$. In a basis extending that
of the subspace, delete $d$ rows and $d$ columns from
the ambient polar matrix. Translating the primary
input by any fixed $\Delta$ adds only a linear term
and a constant, leaving the polar form unchanged.
The quadratic averaging argument of Section 9 therefore
bounds every nontrivial bias of $(W_1(x+\Delta),W_2(x))$
by $2^{-(s-2d)/2}$. A constant phase has no effect on
the absolute value of the bias. By binary Walsh
inversion the probability of any event differs from
the uniform pair's by at most
$\varepsilon_m=2^{2t}2^{-(s-2d)/2}=o(1)$, uniformly
in the shift, event and query. This error times any
fixed power of $m$ still tends to zero.

Write $p_1,p_2$ for the probabilities of a good pair
in the primary and secondary bodies under separate
uniform $t$-bit words. Reduction modulo $M$ gives
each pair probability in $[1/(2M),2/M]$, so
$p_j\ge\binom{z_j}{2}/(2M)$.
The fraction of coefficients covered by the primary
blocks is $p_1+O(\varepsilon_m)$. For a specified good
secondary pair $P=\{i,j\}$, its block through $x$ is
$x+\Delta$ for $\Delta\in\{0,e_i,e_j,e_i+e_j\}$.
Each shift lies in $L_y^\perp$ because both coordinates
are zeros of $y$. Conditional on the secondary word
choosing $P$, a primary block covers some point of
this secondary block only if one of the four primary
tags chooses a good pair. Applying the joint estimate
to each shift, the probability that the secondary
word chooses $P$ and that the block has any such
overlap is at most $4p_1$ times the uniform probability
of $P$, plus $4\varepsilon_m$. Summing over good
secondary pairs, the fraction of coefficients covered
by additional secondary blocks is at least
$(1-4p_1)p_2-O(m^2\varepsilon_m)$.

For comparison, the preceding protocol of Section 18
has worst-case probe count
\[
 T_{18}(n)\ \ge\ A+2R-\frac{R}{4}(\rho+o(1)),
 \qquad \rho=1/1024.
\]
To see this, set $b=\lceil m/32\rceil$ and put
$k=\lceil b/2\rceil$ zeros in the second header
and $b-k$ in the first. The original tie rule selects
the first layout, whose full blocks each take exactly
seven probes. Every such $y$ lies outside $E$ at large
sizes: for any nonzero codeword of weight $w$, its
zero subspace has size $2^{m-w}\le A=O(N^\theta)$
by Sections 1 and 14, so $w\ge\xi m-O(1)>b$.
A $y$ with just $b$ zeros cannot contain the support of
that codeword in its zero set. Choosing the $k$ zeros
uniformly within the second header, any possible pair
of the first layout has probability at most
$\binom k2/\binom s2$ of being good. Thus some
choice has $p_1\le\binom k2/\binom s2=\rho+o(1)$,
and its actual good fraction obeys the same upper
bound. Every $y$ is realized by a legal target and
mask, including at padded sizes.

We compare the new probe cost to $T_{18}(n)$ uniformly
over queries and databases. In the exceptional branch
it is $A+7R/4$, and on a Walsh-empty reply it is $A$.
Both lie a positive constant times $R$ below the
displayed lower bound at large sizes. Otherwise use
these cases.

* If $p_1\ge2\rho$, the primary blocks alone save at
  least $(2\rho-o(1))R/4$ probes compared to $A+2R$,
  again leaving a fixed positive gap.
* If $z_2<m/320$, then $z_1\ge9m/320$. The primary
  good fraction is at least $(81/50)\rho-o(1)$
  by $p_1\ge\binom{z_1}{2}/(2M)$, so the same
  comparison gives a fixed positive gap.
* In the remaining case $p_1<2\rho$ and
  $z_2\ge m/320$. Then $1-4p_1>1/2$ and
  $p_2$ is bounded below by a fixed positive
  constant. The additional secondary blocks
  therefore save a fixed positive multiple of $R$
  probes relative to the preceding protocol on
  this same database and masked query. Its old
  cost is at most $T_{18}(n)$.

In the first two cases and the last case, each relevant
block covers four coefficients and saves at least one
probe. Thus $T_{20}(n)\le T_{18}(n)-cR$ for a fixed
$c>0$ and every sufficiently large $n$. Since
$T_{18}(n)=O(n^\theta)$ and $R=\Theta(n^\theta)$
uniformly under the neighboring-dimension rule, this is
a fixed-factor reduction in worst-case probes. The exact
pointwise no-increase guarantee of Section 19 holds at
every size. The communication, storage and computation
envelopes continue to hold for the same protocol.
