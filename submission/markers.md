## 12. A separate retrieval protocol for the marker records

Write $A$ for the protocol of Sections 1–11, including its exact
profile search and temporary chunk tables. Denote its selected
worst-case probe count by $T_A(n)$. The separate-marker protocol $B$
uses $A$'s main layout, and may separately encode the markers
of its larger-width minus profiles. Each auxiliary invocation
below is of $A$ itself. It does not invoke this refinement.

Use $A$ for $n\le 2^{16}$. For larger $n$, put
$b=\lceil\log_2 n\rceil$ and $q_b=\max(1,\lceil\log_2 b\rceil)$.
The profiles eligible for conversion are precisely the selected
minus profiles of record width $t$ with
\[
 2^{2t}q_b^2\ge b .
\]
For an eligible part at modulus $\rho=2^t-1$ containing $s$ input
bits, let $R=\lceil s/[t(\rho-1)]\rceil$, the number of occupied
groups. The same groups consist of the same label intervals and
have the same padding as in $A$. Choose the same missing residue
for each group and apply exactly the same recoding to its words.
Store the data in both main Walsh tables as in $A$, with the
marker label of each group set to zero. All other labels and
parameters of the part, including its exact reply list per
logical query, are as in $A$.

There are $R$ markers, each of exactly $t$ bits. For each of the
$t$ bit positions use a copy of $A(R)$ to encode the column of
$R$ marker bits. For $R=1$, each server stores the $t$ bits and
role 0 returns them without an index. For $R\ge2$, generate a
single $A(R)$ query pair requesting the marker's row and use
it for all the columns. Each role applies its query to each
column's preprocessed region and returns the concatenation of
the column replies in order. The client separately reconstructs
the bit in each column, obtaining the complete marker word.
Only one query per role is sent for this auxiliary instance,
and all reads of the separate column regions count.

In the converted main table, the client sends only the logical
query for the desired recoded word. Use the original Fourier
reconstruction for this query. The omitted marker coefficients
are now zero, and the reconstruction formula holds for every
assignment of the coefficient array, so the reconstructed
residue is precisely the stored recoding. Apply the original
missing-symbol decoder with the marker from the auxiliary
instance to obtain the original word and its desired bit.

For a part containing the requested index, use that part's
desired local word and its marker row. For every other part
use the same dummy local index 1 as $A$, and for a converted
dummy part query the corresponding marker row. Draw fresh
independent masks for the main parts, the logical queries
within any unconverted parts, and all auxiliary instances.
Reusing the one auxiliary query across its columns just
copies a local query of fixed marginal distribution. Every
role receives the concatenation of its main and auxiliary
queries as one message and returns all replies as one message.
Lengths and segment order are determined by the public plan
and the public bit widths. The queried row of an auxiliary
instance is a function of the requested index and the public
layout, and its query distribution is independent of this
row. For a fixed database, both servers' setup states are
deterministic and the query components for different
instances are independent. The joint distribution of each
role's received query and then its complete local view is
therefore index independent. Correctness for every database
and mask follows from the two exact reconstructions and the
missing-symbol inverse.

Before running setup, compare the exact total worst-case
probe counts of $A$ and the converted plan, and use the
conversion only if the total is smaller. For comparisons let
$T_A(1)=1$, corresponding to a raw singleton. If $J$ is the
set of eligible parts, $B_j$ is the original main probe
cost of part $j$, and $t_j,R_j$ are its width and marker
count, the converted plan's exact cost is
\[
 T_A(n)-\tfrac12\sum_{j\in J}B_j+\sum_{j\in J}t_j T_A(R_j).
 \tag{3}
\]
An eligible original part did two logical queries with the
same fixed cost, and now does one. All the auxiliary
columns can attain their worst branch for the same auxiliary
mask: the designated worst masks for $A$ depend on the
target and layout and do not depend on the bits of a column.
In particular the zero test for a compact Boolean band
depends only on the address, and the other table modes read
fixed-size lists. The same worst masks can be chosen
independently in other instances. This proves the exact
cost comparison and shows that the new worst-case count
$T(n)$ is between $T_A(n)/2$ and $T_A(n)$ for every $n$.

## 13. Eligible minus profiles account for a constant fraction of probes

Use $L,\Lambda,a_L,h,g,\nu$ as in Section 8. For real $x$
sufficiently large let $F(x)$ be the power of two of the
right side of the sharp probe scale in Section 8 with its
$O(1)$ term omitted and $n=x$. In particular,
$T_A(n)=\Theta(F(n))$. Write $p_0=V(a_L)=1/(6L^2)$,
$\delta=a_L/\sqrt L$, and let $\lambda_L$ be as in (2).
This section shows that the old probe cost
$B=\sum_{j\in J}B_j$ is $\Omega(F(n))$ for all sufficiently
large $n$.

We use the density bounds in the proof of Section 8 with any
fixed real $E$ and any part whose own cost is at most
$2^{-E}F(n)$. The derivation of the radius bound and the
Taylor estimates there applies with $E$ negative as well.
It uses only the stated cost threshold for the part, since
the bound on its largest shell and the split edge count
apply to that part's own replies. The constants in the
$O(1)$ error of (2) are independent of each fixed $E$ for
large enough $L$. Fix $E_0$ such that the total cost of
$A(n)$ is at most $2^{-E_0} F(n)$ eventually.

As in Section 8 discard dimensions below $L-3\log_2 L$
and singleton profiles, with total capacity $O(n/L^2)$.
Each remaining dimension satisfies $m=L+O(\log L)$,
and has multiplicity at most two. For its table of length
$G$ write $w=G/(nL^2)$. For each Fourier profile with
$t>1$, put
\[
 d=L+2\log_2 L-\log_2\Lambda-m,\qquad v=t/\Lambda,
 \qquad f=hd-\log_2 v .
\]
Its normalized length satisfies $w\le2v2^{-d}$. Define
$\beta$ to be $1/(t+1)$ for plus and $1/\rho$ for minus.
These are actual relative capacity losses from the virtual
tail density $K_D/2^m$: for plus the payload factor is
$t/(t+1)$ and for minus it is at most $(\rho-1)/\rho$.
Keeping this stronger loss in the derivation of (2) gives
\[
 \frac{K}{G}\le p_0\left[
 1+\delta\left(C_0-\lambda_L E+\lambda_L f
                   -c_0\frac{\beta}{\delta}\right)\right]
 \tag{4}
\]
for absolute constants $C_0,c_0>0$. Indeed the bound on
the virtual tail obtained immediately before (2) is
$1+O(a_L\log L/\sqrt L)$ times $p_0$, uniformly for fixed
$E$. Multiplying that upper bound by $1-\beta$ preserves
at least half the relative loss for sufficiently large
$L$. Rounding in the complete-group capacity can only
decrease the ratio. The bands, antichains and $t=1$
Fourier modes have ratio at most $(1-\eta)p_0$ for some
uniform $\eta>0$ when evaluated at the fixed threshold
$E_0$, by Section 8.

For $d\ge0$, the weighted positive terms
$\sum w (f)_+$ are bounded. Indeed
$v(hd-\log_2 v)_+\le C_1 2^{hd}$ by maximizing
$y(-\log_2 y)_+$ at $y=v 2^{-hd}$. Hence the contribution
is at most a constant times the convergent sum of
$2^{-(1-h)d}$ over dimensions, with bounded multiplicity.
For $d<0$ and $t\ge\Lambda/4$ one has $(f)_+\le2$.
For $d<0$ and $t<\Lambda/4$, one has $(f)_+\le\log_2\Lambda$
and $\beta/\delta\ge L^{1/4}/a_L$, since both width losses
are at least $2^{-t}$. For large $L$ the term
$\lambda_L(f)_+$ is then absorbed in half of
$c_0\beta/\delta$, uniformly in these widths. The
remaining weighted positive terms in (4) sum to a bounded
constant since $\sum w\le 6b^2/L^2$.

Apply (4) with $E=E_0$, and sum the capacity ratios after
multiplying each by $G$. Using $p_0G=nw/6$, the storage
cap and the discarded capacities, the capacity condition
implies
\[
 \sum_{\text{remaining Fourier }t>1}
   w\left((-f)_+ +\frac{\beta}{\delta}\right)
 \;+\;
 \sum_{\text{remaining other profiles}}\frac{w}{\delta}
 \;=\;O(1).
 \tag{5}
\]
To see this, the constant and positive terms in (4) give
only $O(n\delta)$ total after weighting. The relative
storage slack is $O(1/L)$ and the discarded capacity term
is $O(n/L^2)$, both negligible at scale $n\delta$.
All the terms on the left are weighted deficits in (4)
or are from the fixed gap $\eta$. The factors $\lambda_L$
are bounded above and away from zero, and at least half
of the width penalty remains after absorbing positive
terms for negative $d$. This gives (5).

All remaining profiles other than Fourier modes with
$t>1$ now have total normalized length $o(1)$. The
unconverted minus modes with $t>1$ also have weight
$o(1)$. Indeed $2^{2t}q_b^2<b$ implies
$\beta>q_b/\sqrt b$, so $\beta/\delta\to\infty$ uniformly
in unconverted modes by $q_b=\Theta(\log L)$ and
$a_L=\Theta(\sqrt{\ln L})$. A plus profile with
$t\le L^{1/4}$ has $\beta/\delta\to\infty$ uniformly too.
For plus with $t>L^{1/4}$ write
$\gamma=(1+h)/(2h)>1$ and note $\log_2 v=\Omega(\log L)$.
If $d<\gamma\log_2 v$, then $(-f)_+\ge
(1-h)\log_2 v/2$, excluding any nonvanishing weight by
(5). Otherwise $d\ge\gamma\log_2 v=\Omega(\log L)$, and
$w\le2v2^{-d}\le2\,2^{-(1-1/\gamma)d}$, whose sum over
these dimensions is $o(1)$. This bounds every other
remaining profile's total weight by $o(1)$.

The uniform density estimates at $E_0$ also give
$K/G\le(1+o(1))p_0$ for every remaining part: in (4)
both $\delta |f|$ and $\delta$ tend to zero uniformly,
and the last term can be dropped. The surviving capacities
are at least $n-O(n/L^2)$, so the remaining normalized
length is at least $6-o(1)$. Consequently the eligible
remaining minus profiles have total normalized length at
least $6-o(1)$.

Suppose $B\le2^{-E} F(n)$ for some sufficiently large
fixed $E>0$. Each eligible profile has cost at most
that threshold. Use (4) at $E$ for the remaining
eligible profiles and at $E_0$ for every other remaining
profile, keeping the same fixed gap bounds for the
non-Fourier modes and ternary. The same positive-term
sum is $O(1)$ independently of $E$. Sum again as above,
dropping all other negative terms after absorbing positive
terms at negative $d$. If $W$ is the total length of
remaining parts, and $w_J$ is the normalized length of
the remaining eligible profiles, this gives
\[
 n\le p_0 W - \tfrac{n}{6}\delta \lambda_L E w_J
      + O(n\delta),
\]
with the indicated error independent of fixed $E$ for
sufficiently large $n$. But $p_0 W\le n+O(n/L)$ and
$w_J\ge6-o(1)$. Choose $E$ large enough for a
contradiction. It follows that
$B\ge c_* F(n)$ for a fixed $c_*>0$ eventually, and
therefore $B/T_A(n)$ is bounded away from zero.

## 14. Auxiliary cost and joint bounds

The auxiliary instances have total input length
\[
 \sum_{j\in J}t_j R_j
 \le \sum_{j\in J}\frac{s_j}{\rho_j-1}+\sum_{j\in J}t_j
 = O(nq_b/\sqrt b+b^2).
 \tag{6}
\]
Here $t_j\le b$ and there are $O(b)$ parts, and the
eligibility condition and $t_j\ge2$ give
$\rho_j-1\ge2^{t_j-1}\ge\sqrt b/(2q_b)$.
To compare their work in probes, first take
$R_j\le n/L^4$. For large sizes $F$ is increasing and
\[
 \frac{F(n/L^4)}{F(n)}=O(L^{-4h}).
 \tag{7}
\]
More generally $F(x)/F(n)=O((x/n)^h)$ uniformly for
$n/L^4\le x\le n$. For these facts, differentiate the
explicit logarithm of $F(2^L)$ in Section 8. From
$V(a_L)=1/(6L^2)$, one has
$a_L'=2V(a_L)/(L q(a_L))=O(1/(L a_L))$. The
derivative is $h+O(\sqrt{\ln L/L})$, so the claimed
ratio follows by integration over an interval of length
at most $4\log_2 L$; the derivative is eventually
positive. Smaller $R_j$ outside the range where $F$ is
defined have bounded $T_A(R_j)$ and may be included by
increasing the constant. The small $R_j$ together
therefore cost $O(b^2 F(n)L^{-4h})=o(F(n))$.

For $R_j>n/L^4$, the ceiling in its definition gives
$R_j\le 2s_j/[t_j(\rho_j-1)]$ for large $n$.
The ratio estimate gives
\[
 t_j T_A(R_j)
 \le C_2 F(n)(s_j/n)^h\,t_j^{1-h} 2^{-ht_j}.
\]
The factor $t^{1-h}2^{-ht}$ is decreasing at the
relevant widths for large $n$. All satisfy
$t\ge \frac12\log_2 b-\log_2 q_b$, so it is
$O((\log L)L^{-h/2})$ uniformly. By concavity,
$\sum_{j\in J}(s_j/n)^h\le O(b^{1-h})$ since the
$s_j$ sum to at most $n$. Thus the large auxiliary
instances cost at most
$O(F(n)(\log L)L^{1-3h/2})=o(F(n))$ because
$h=H_2(1/4)>2/3$. Formula (3) and the lower bound on
$B/T_A(n)$ now show that for some fixed $\epsilon>0$,
\[
 T(n)\le (1-\epsilon)T_A(n)
\]
for every sufficiently large $n$. The lower factor
$T(n)\ge T_A(n)/2$ keeps the sharp $\Theta(F(n))$ scale.

The main layout uses the same exact table cap as $A$.
The additional state per server from the auxiliary
instances is at most $O(b^2\sum t_jR_j)$, including
their size metadata. If $G_{\rm main}$ is the sum of
the main table lengths and $A_{j,k,r}$ the auxiliary stored
bit count for column $k$ of part $j$ on role $r$, the aggregate
persistent state is
\[
 2G_{\rm main}+O(b)+
 \sum_{j\in J}\sum_{k=1}^{t_j}\bigl(A_{j,k,0}+A_{j,k,1}\bigr)
 = 2G_{\rm main}+O\!\left(b+b^2\sum_{j\in J}t_jR_j\right).
\]
Here the auxiliary sum is zero when the conversion is not
selected, and the $O(b)$ term is the main size metadata.
By (6) the additional state per server is
$O(n b^{3/2}\log(2b)+b^4)=o(nb^2)$, so the universal
structured storage envelope remains $n(\log_2 n)^2$.
The comparison is a probe reduction with this explicit
additional state cost; it does not use the old exact
finite-size cap for the combined layout. For small
$n\le2^{16}$ there is no additional state.

Apply the original bit-plane setup to the main layout
with the marker slots zeroed. Generate the same actual
markers as part of recoding, retaining their bit columns
as temporary databases until the auxiliary copies are
preprocessed. Scattering each marker bit into its column
costs $O(b^2)$ work including all explicit addresses,
absorbed by $O(nb^3)$ using (6). Applying the original
preprocessing bound to all column copies costs
$O(b^3\sum t_jR_j)$, including copies of size one.
Each copy uses its own logical addresses and translates
them to its region via the outer base. With
$b_R=\lceil\log_2 R\rceil$ for $R\ge2$, the outer address cost
can increase its charged word operations by at most
$O(b/b_R)$; the bound $O(b^3\sum t_jR_j)$ covers this
factor. The bounds hold jointly with the main setup work.
Constructing all auxiliary public plans for the comparison
takes only a fixed polynomial in $b$, since there are
$O(b)$ invocations at sizes at most $n$ and the exact
probe counts are computable from their selected profile
costs. Discard all temporary states after setup.

The sum of designated reply positions, including zeros
specified by compact bands, is at most the new exact
worst-case probe count by the same mask argument used
in (3). Queries add only a polynomial in $b$ bits.
Communication therefore satisfies the same structured
bound as probes. For online work, use Sections 10–11
in the main and auxiliary scans. The main work is
$O(T_{\rm main}b\log(2b)+ 2^{\max(1,\lfloor b/8\rfloor)}
b^c+\mathrm{poly}(b))$. Auxiliary copies of $A$ at size
$R_j$ have total work at most
$O(b\log(2b)\sum t_j T_A(R_j))$, including their own
temporary table construction. Apply the bound of
Section 11 at their own size and allow the same outer
address factor $O(b/b_R)$; then
$b_R\log(2b_R)\,(b/b_R)\le b\log(2b)$. The singleton version
and additional comparison, parsing, and word recoding
steps fit these bounds with polynomial terms in $b$.
Because $T(n)=\Theta(F(n))$ and $h>1/8$, these terms
sum to $O(T(n)b\log(2b))$ for each of the online resources.
The same superpolylogarithmic probe saving implies all
of the structured envelopes in Section 6. In particular
the probe growth index and joint admission budgets hold
under this single uniform choice of parameters.
