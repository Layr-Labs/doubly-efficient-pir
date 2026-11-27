# Distinct raw replies with prefix counts

In the main palette plans a binary generator of
dimension $d$ on $p$ physical coordinates defines,
for each nonzero message $v$, the offset cube
$E_v=\{z:z\odot c(v)=0\}$. The raw side stores
the original $b$-bit digits. It reads the digits at
the translate of $E=\bigcup_{v\ne0}E_v$ by its
mask $x$. The repeated volume is $A=\sum_v|E_v|$.
This section gives a distinct-offset wire order
and a public certificate that pays for the
metadata from removed duplicate occurrences.

## Public duplicate bound and selection

Put $m=2^d-1$ and use the new layout only for
$d\ge2$. Set
\[
 \rho_d=\frac{\binom{2^{d-1}-1}{2}}{\binom m2}
       =\frac14-\frac{3}{4m},
 \qquad
 D_{\rm pair}=(m-1)2^{\lfloor p\rho_d\rfloor}.
\]
For a nonzero generator column, exactly
$2^{d-1}-1$ nonzero messages have zero output
at that column. Hence among all unordered
distinct nonzero message pairs, a fraction
$\rho_d$ have two zeros there. A zero column
has this property for every pair. It follows
that the mean number of common zero coordinates
of a pair is at least $p\rho_d$. Convexity of
the exponential gives
\[
 \sum_{v<w}|E_v\cap E_w|
      \ge \binom m2 2^{p\rho_d}.
\]
For an offset of multiplicity $k\ge1$,
$\binom k2\le (m/2)(k-1)$. Summing over
offsets now gives $A-|E|\ge D_{\rm pair}$.

For a second lower bound, a mask $z$ of weight
$j$ restricts the generator to $j$ columns and
so has rank at most $j$. Its kernel contains at
least $2^{d-j}$ messages. If $j\le d-2$, then
its multiplicity is at least $2^{d-j}-1$,
and it contributes at least $2^{d-j}-2$
duplicate occurrences. Thus also
\[
 D_{\rm rank}=\sum_{j=0}^{d-2}(2^{d-j}-2)\binom pj
             \le A-|E|.
\]
Use $D_*=\max(D_{\rm pair},D_{\rm rank})$.
Both quantities are exact public integers.

Let $a=\lceil 7p/16\rceil$ and $q=p-a$.
The header consists of the $p$-bit integer
$|E|$ followed by $2^a$ integers of $q+1$
bits each, denoting the distinct counts for
each $a$-bit high prefix of $z$, in increasing
order. Empty bins have count zero. Counts
fit because each bin contains at most $2^q$
offsets, and $|E|\le A<2^p$ by the original
main component guard. Write
\[
 H_*=p+(q+1)2^a.
\]
Use this format in a main component if
$bD_*\ge H_*$. Its raw certificate is then
\[
 R_{\rm raw}=b(A-D_*)+H_*\le bA.
\]
The raw probe count is $b|E|$ and its raw
reply length is $b|E|+H_*$. Both fit the
certificate. Otherwise use the existing
repeated witness-order format of client-work.md
and its certificate $bA$. The finite partition
plans keep their own certificates and replies.

At $d=\xi p+O(1)$, the single term
$j=d-2$ and the binomial entropy estimate yield
\[
 D_*\ge2\binom p{d-2}
      =\Omega\bigl(2^{p H_2(\xi)}/\sqrt p\bigr),
\]
where $H_2$ is binary entropy. Since
$1/8<\xi<1/2$, we have
$H_2(\xi)>H_2(1/8)>1/2>7/16$.
The middle strict inequality follows from
$(8/7)^7>2$ by the binomial expansion.
Consequently the gate holds and
$H_*=o(bD_*)$ as $p$ grows. The actual raw
reply and its public certificate each save
$\Omega(b2^{pH_2(\xi)}/\sqrt p)$ bits relative
to the same plan's repeated witness bill.
Other components are charged by their chosen
public formats. Because all new raw certificates
are at most their earlier values, the overall
selector still satisfies the earlier joint
upper bounds.

## Server order, addresses and probes

Use ordinary binary ordinal order for offsets.
Generate the same repeated witness offsets,
sort them by offset with the existing constant
number of radix passes, and scan equal-offset
groups. Write each distinct digit once to the
transient reply sequence, using its original
database address $x+z$. In the same increasing
scan obtain the total distinct count and the
counts in all bins. Counters can be maintained
in one short register per active count, and
stored when moving to the next prefix. Emit
the integer header first, then the $b$-bit
digits in increasing distinct offset order.
The first sorted list already gives the
final field order. The server reads each original
digit in the distinct list once.

The sort and the scan cost
$O((A+2^{p/4})\ell)$ as in the original proof.
Generating, storing and sending the empty or
occupied bin counts and total costs another
$O(2^a\ell)$, including full addresses and
transient transfers. Both bounds include the
work to read and append each digit. The gate
calculation takes polynomial work in $\ell$.
Only public quantities enter the choice of
format. The state, reply and full access trace
are deterministic given the database and the
role's own mask, preserving the prior view
argument.

## Client positions with a serial input

For the target component form the same desired
raw correction offsets as in client-work.md.
There are at most $2^d-1$ at full rank and
one at rank drop. For each requested offset $z$,
use its high prefix to identify the bin.
Enumerate the smaller low $q$-bit ordinals
in this bin and count those belonging to $E$.
Membership of any candidate $z'$ holds exactly
when the generator restricted to the coordinates
where $z'$ has a one has rank less than $d$.
Binary elimination tests this in polynomial work
in $\ell$. This gives the zero-based within-bin
ordinal for $z$ without enumerating the full
raw witness union. Sort the requested positions
by offset using $2^d\operatorname{poly}(\ell)$
work with addresses charged.

Read the header sequentially. Maintain a
running sum of preceding bin counts. Add it
to each within-bin ordinal at the appropriate
bin, obtaining the positions in the distinct
field sequence. The quantities and arithmetic
in the scan have polynomial bit work in
$\ell$ per count or requested position.
When the component does not contain the
target, read its initial total count and
consume the rest of the header and field
sequence by their now known lengths. For
the target use the same serial counter to
consume the gaps between its needed fields.

The extra planning per component costs
\[
 O\left((2^{d+q}+2^a)\operatorname{poly}(\ell)\right).
\]
Here $d+q\le (\xi+9/16)p+O(1)$, and
$\xi+9/16<\theta$ by $3^{16}>2^{25}$.
Also $7/16<\theta$. The main plans have
at most $O(\ell)$ components, so this extra
work is lower order than
$n^\theta b_0^\xi\log_2\ell$. It is independent
of the input-port charge for consuming all
reply bits, which remains $O(C\log\ell)$.
The spectral client algorithm and all its
address charges are as in client-work.md.
The raw format changes neither the recovery
identity nor the persistent states.
