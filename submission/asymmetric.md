## 15. Role-specific Fourier recovery

Write $B$ for the separate-marker predecessor of Sections 1–14,
including its public comparison with the base protocol $A$.
This section gives an additional candidate layout for the public
comparison. It starts from the converted layout in Section 12,
before that comparison. Only some of its converted minus profiles
change. In those profiles a different recovery coefficient list is
used for each role. The main physical storage widths and table
dimensions are the original ones.

For an affected part of dimension $m$, put $k=\lfloor D/2\rfloor$,
where $D$ was its original degree limit. Use the even degree limit
$D'=2k$. All occupied data labels lie within the prefix of degree
at most $D'$. Keep the same modulus $\rho=2^t-1$ and residue width
$t$. Its new capacity is the same complete-group formula as in
Section 1, evaluated at $D'$. Select the first
$s'=\min(s,K')$ of the original part's $s$ bits for this main
part, where $K'$ is the new capacity. The remaining bits are
assigned to a separate suffix region described below. Use the
same missing-symbol coding of the selected bits, with zero padding to complete its occupied groups and with marker labels set to zero. Keep the separate
marker columns of Section 12 for the new groups. The Walsh values
over this restricted prefix and both query shifts retain their
original definitions.

In addition to $H_{D'}$ from Section 3, define
\[
 J_{D'}(x)=\frac{1}{k!}
 \prod_{j=0}^{k-1}\bigl(4j+2-(|x|+\pi(x))\bigr)
 =4^k(-1)^k\binom{(|x|+\pi(x))/4-1/2}{k}.
\]
Here an empty product is one. The last expression is integral:
$|x|+\pi(x)$ is even, so the binomial's first argument is an
integer or is $v-1/2$ for a nonnegative integer $v$. Apply the
same binomial-series calculation in Section 3 in the latter
case. On every difference of allowed labels with
$\mathcal Q(x)=1$, the value $|x|+\pi(x)$ is $2\bmod 4$ and is
at most $4k$. Therefore $J_{D'}$ vanishes on these differences.
On differences with $\mathcal Q(x)=0$ the original $H_{D'}$
selects the zero difference and is $4^k$ there.

Use the public Walsh coefficients of $H_{D'}+J_{D'}$ in role 0
and of $H_{D'}-J_{D'}$ in role 1. A role reads exactly the
offsets with nonzero coefficient for its own polynomial in
the chosen ring, in the original weight and lexicographic order.
The client applies the expression of Section 3 with these
separate coefficients and the same overall normalization. For
each input label $x$ relative to target label $w$, the unnormalized
coefficient is the masked character factor multiplied by
\[
 (1+(-1)^{\mathcal Q(x+w)})H_{D'}(x+w)
 +(1-(-1)^{\mathcal Q(x+w)})J_{D'}(x+w).
\]
This vanishes at every nonzero allowed difference and equals
$2\cdot4^k$ at the zero difference. The same single logical
query pair therefore recovers the desired recoded word.
Use its independently queried marker just as in Section 12.

As polynomials in $|x|+\pi(x)$, the two polynomials have
the same leading term $(-1)^k (|x|+\pi(x))^k/k!$.
Their sum has degree at most $k$, and their difference
degree at most $k-1$. The expansion in the $m+1$ signs of
Section 3 gives respective low radii $k$ and $k-1$, and
high complement radii $k-1$ and $k-2$. The leading coefficient
on each low weight-$k$ Walsh frequency in role 0 is
$2\cdot2^{-k}$, a unit in the odd ring. Both lists and their
exact costs can be computed by the public shell formula of
Section 6, using these two integer polynomials in place of
$H_D$. Computing the extra lists takes only polynomial work
in $b$. The online scan and addresses use Sections 10–11
with their respective role's list.

## 16. A uniform gap in the symmetric lists

Let $a_j$ be the Walsh coefficient on any low weight-$j$
frequency of $H_D$ for the original degree $D$, so
$k=\lfloor D/2\rfloor$ is the same as in Section 15.
These coefficients depend on $D$ only through $k$. By
viewing the parity sign as the last of $m+1$ signs, the
coefficient on the complement of any weight-$(j-1)$
frequency equals $a_j$ for $1\le j\le k$. Indeed the
polynomial is symmetric in the $m+1$ signs, and a character
using the last sign gives exactly the indicated high
frequency. The low and high weight ranges are disjoint.
In particular both extreme shells of weights $k$ and
$m-k+1$ are present, with $a_k=2^{-k}$.

For $k\ge5$, define $A_0=4k+3-m$. In addition to those
extreme shells, at least one of the low shells with weights
$k-1,k-2,k-4$ survives modulo every odd $\rho>24$.
For the exact coefficients, put
\[
 U(z)=\frac{1+(1+z)^{1/4}}2,\qquad
 V_*(z)=4\frac{(1+z)^{1/4}-1}{z}.
\]
For $r\le k$, the binomial-series expression gives
\[
 \frac{a_{k-r}}{a_k}
   =(-8)^r[z^r]\,
       (1+z)^{-1}U(z)^{m+1-k+r} V_*(z)^{k-r}.
 \tag{8}
\]
To see this, start with $4^k(-1)^k[z^k](1+z)^{-1}
(1+z)^{(|x|+\pi(x))/4}$. Treat the $m+1$ signs as
independent for expansion. Each unused sign contributes
$U(z)$, and each used sign contributes
$(1-(1+z)^{1/4})/2=-zV_*(z)/8$. Substituting the
parity sign recovers the same low weight coefficients.
This proves (8) after dividing by the leading coefficient.

Expanding the constant through fourth coefficients of the
series in (8) gives the following identities:
\[
\begin{aligned}
 a_{k-1}/a_k &= A_0,\\
 2a_{k-2}/a_k &= A_0^2-A_0-2k,\\
 24 a_{k-4}/a_k
 &= A_0^4-6A_0^3-12A_0^2k+11A_0^2
      +12A_0 k-6A_0+12k^2+12k+24 .
\end{aligned}
\]
These are identities of dyadic quantities after using the
integer coefficient formula for $H_D$; reducing them in the
odd ring does not require division by 24. If all three
coefficients vanished in that ring, the first two identities
would give $A_0=k=0$ modulo $\rho$. The last would give
$24=0$ modulo $\rho$, which is impossible for $\rho>24$.
This proves the claim.

Put $S(m,r)=\sum_{i=0}^r\binom mi$, treating $S(m,r)=0$
for negative $r$. The new two-role main cost is at most
\[
 t\bigl(S(m,k)+2S(m,k-1)+S(m,k-2)\bigr).
\]
The old converted main cost in Section 12 is at least
\[
 2t\left(\binom mk+\binom m{k-1}
                   +\min_{r\in\{1,2,4\}}\binom m{k-r}\right)
\]
by the extreme shells and the additional shell. When
$m\to\infty$ and $k/m\to1/4$, dividing the first display by
$t\binom mk$ gives $8/3+o(1)$. The second is at least
$8/3+2/81+o(1)$ after the same division.
For the first computation, the ratio
$\binom m{k-i}/\binom mk$ tends to $3^{-i}$ for each fixed
$i\ge0$ and is bounded by $(2/5)^i$ uniformly once
$k/m$ is close to $1/4$. Sum the geometric limits from
each lower endpoint. The second computation follows from
the same ratios for the fixed indices in the display.
Consequently the role-specific lists reduce the main cost
of such parts, relative to their already converted cost,
by at least a fixed positive fraction for all sufficiently
large $m$ with $k/m$ sufficiently near $1/4$.

## 17. The selected layout, suffix, and joint bounds

Denote the further eligible set by $I$. It includes just
the original Section 12 eligible profiles satisfying the
integer conditions
\[
 2^m b^3\ge n,\quad t^4\le b,\quad 12 b^2 K\ge G,
 \quad k\ge5,\quad t\ge5,\quad K'>0.
\]
Here $K,G$ are the original capacity and table length and
$K'$ is the reduced capacity of Section 15. Apply the
role-specific construction only to $I$. All decisions
are public. Concatenate the displaced suffixes of the
original parts in their plan order into a separate
database of $\Delta=\sum_{j\in I}(s_j-s'_j)$ bits.
When $\Delta\ge2$ apply the base protocol $A(\Delta)$
once to that database, and when $\Delta=1$ use a raw
singleton. Omit it when $\Delta=0$. The suffix part
uses the target's rank in its concatenation if that
target was displaced, or a fixed first-position dummy
otherwise. Each main part uses its shortened prefix
and independently masked marker instance if applicable.
The true part uses its true local index, and every
other part a dummy index. All protocol instances have
independent query randomness except for the intentionally
identical repeated queries across the bit columns of one
marker part. The public index remapping, per-role segment
lengths and all instance encodings are determined at the
appropriate sizes exactly as before. Concatenate all
queries and all replies into the single message per
direction for each role. Reconstruction uses only the
instance containing the target. The base and role-specific
correctness statements and the independent local query
distributions prove perfect correctness and one-server
view privacy for this combined protocol.

Compare its exact worst probe count with that of $B$.
Use the new layout if its count is smaller. Each list
costs its exact number of bits, and the worst mask
argument in (3) also applies to the suffix instance,
so the comparison uses only public profile costs at
known sizes. The other modified main tables have fixed
probe counts for every mask. For a modified main part,
role 0 reads at least $t\binom mk$ bits. Because
$k\le m/4$, the original count in $A$ was at most
$4t\bigl(S(m,k)+S(m,k-1)\bigr)\le8t\binom mk$
using the ratio bound $1/3$. The unmodified main
parts read at least half their original counts.
This gives the lower factor $T(n)\ge T_A(n)/8$ for the
new comparison and the pointwise upper bound
$T(n)\le T_B(n)\le T_A(n)$.

To see the eventual strict improvement, use the
notation $L,a_L,\delta,p_0,w,d,v,f$ of Sections 8 and
13. Of the relevant dimensions $m\ge L-3\log_2 L$,
the eligible profiles in Section 12 with $t^4>b$ have
normalized length $o(1)$. The same split used for wide
plus profiles after (5) applies to these widths without
regard to the sign: either $(-f)_+=\Omega(\log L)$ or
the geometric upper bound on $w$ has a vanishing sum.
Profiles with $12b^2 K<G$ also have total normalized
length $o(1)$ among the relevant dimensions, since
their density is at most $p_0/2$ and every remaining
profile has density at most $(1+o(1))p_0$ uniformly
by Section 13. This follows by summing their capacities
and using the old exact cap $6nb^2$ and the discarded
$O(n/L^2)$ bits. The dimension test is automatic for
all $m\ge L-3\log_2 L$ because $b\ge L$.

For all remaining profiles under consideration,
the lower density bound $K/G\ge 1/(12b^2)$ gives
$K_D/2^m\ge 1/(12b^2)$. The binomial exponential
tail shows $D/m\to1/2$ uniformly, hence $k/m\to1/4$.
For example, at $D\le(1/2-\varepsilon)m$ the usual
binomial exponential bound is at most $e^{-2\varepsilon^2 m}$,
which is smaller than the claimed lower density for
any fixed $\varepsilon>0$ eventually. Also $t\to\infty$
uniformly for eligible profiles. With $t^4\le b$, one
has $\rho\le 2^{b^{1/4}}$. The new capacity is positive
eventually: at the even cutoff the label count is at
least $\binom m{2k}=2^{m-o(m)}$ by $2k/m\to1/2$ and
Stirling, well above $\rho$. This verifies the last
three tests for the remaining profiles. By Section 13
the parts in $I$ from the relevant dimensions therefore
still have normalized length at least $6-o(1)$.

The costing argument at the end of Section 13 now
applies to $I$ in place of the original eligibility
set: assume the sum of original costs of $I$ is at
most $2^{-E}F(n)$ for a large fixed $E$, apply (4) at
$E$ to the remaining parts of $I$ and at $E_0$ to
the others, and use their normalized length
$6-o(1)$. Apply the contradiction directly to $I$ restricted
to the relevant dimensions, which have the same
normalized length $6-o(1)$. Their total original
cost is $\Omega(F(n))$. The new relative saving in Section 16
therefore contributes $\Omega(F(n))$ actual probes
from these parts relative to $B$'s converted layout.
All modified dimensions pass the test $2^m b^3\ge n$,
so the supplied ratio $k/m\to1/4$ and hence the
eventual main cost improvement apply uniformly also
to any modified dimension just below the cutoff
$L-3\log_2 L$.

A modified table omits at most one weight layer.
At all its dimensions $m=L+O(\log L)$, the original
upper probe bound $O(F(n))$ and the largest-shell
radius argument of Section 8 give
$D\le m/2-a_L\sqrt m+O(\log L)$, uniformly.
The largest possibly omitted layer has density
$O(p_0\delta)$ by the local estimate of Section 7
at this endpoint and the increasing binomial
coefficients below the middle. Passing from label
counts to complete groups can lose at most $t\rho$
further bits per modified part. Therefore, using
$G=t2^m$ and summing the omitted layers and
rounding over the whole layout, one obtains
\[
 \Delta\le O(p_0\delta)\sum_{j\in I}G_j
                   +O(b^2 2^{b^{1/4}})
       = O(n\delta).
\]
By (7) and monotonicity of $F$, the probe cost
of $A(\Delta)$ is $o(F(n))$. If $\Delta>n/L^4$ use
$F(\Delta)/F(n)=O((\Delta/n)^h)$, otherwise use
$O(L^{-4h})$ or the bounded-size costs. The marker
groups of modified parts may change their values
and sizes. Still their total work is $o(F(n))$
by the same calculation in Section 14 with the
new part sizes. The change in their total cost is
also $o(F(n))$. Other main parts and their marker
instantiations are retained.

Section 14 ensures $B$ chooses the original conversion
eventually. The main saving just proved dominates both
new terms, so the new choice eventually uses the
role-specific layout and there is a fixed
$\epsilon'>0$ such that $T(n)\le(1-\epsilon')T_B(n)$
for every sufficiently large $n$. The pointwise and
lower bounds retain the sharp scale $\Theta(F(n))$.

The main persistent lengths are unchanged and the
additional marker state has the bound of Section 14.
The suffix adds $O(\Delta b^2+b)$ persistent bits on
each role, including its size if written. Hence the
additional state on either role beyond its main layout
is $O(n b^{3/2}\log(2b)+b^4)=o(nb^2)$, and the
aggregate is $2G_{\rm main}$ plus the actual auxiliary
marker and suffix region lengths over both roles
and $O(b)$ main size metadata. The suffix input is
formed in original part order using explicitly
addressed reads and writes at $O(b^2)$ bit work
per moved bit. Its setup, including the outer
address factor of Section 14, costs $O((1+\Delta)b^3)$.
The Boolean, Walsh and bit-plane setups for the main
and marker parts use the previous bounds with their
selected data bits. The new profiles and extra plans
add only a fixed polynomial in $b$ work, since
they require two role-specific coefficient lists
per modified part and one extra instance of $A$.
The joint preprocessing bound remains $O(nb^3)$.

Queries have a fixed polynomial number of bits in
$b$, and the replies are charged by their exact
designated profile counts as in Sections 12–14.
The online scans and their temporary table costs are
charged with the same arguments, also for the suffix.
For a modified role the offset iteration and
reconstruction still cost $O(b\log(2b))$ per
returned bit with the chunk tables. The public
temporary-table, query formation and arithmetic
overheads are absorbed by $T(n)b\log(2b)$ as in
Section 11, using the lower factor just proved. Thus
each online work bound, correctness, complete
one-server view privacy, and all six structured
envelopes hold for this one uniform choice.
