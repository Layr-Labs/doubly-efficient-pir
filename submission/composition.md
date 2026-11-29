# A full record cube and one smaller suffix

For \(n<65536\) run the local protocol in proof.md directly.
Otherwise put \(\ell=\lceil\log_2(n+1)\rceil\), \(N=n-1\),
\(b_1=11\ell\) and \(m_1=\lfloor N/b_1\rfloor\). Let
\(M=2^q\) be the largest power of two at most \(m_1\),
\(b_*=\lfloor N/M\rfloor\), and \(r=N-b_*M\). Then
\(M\le m_1<2M\), \(0\le r<M\), and
\[
 11\ell\le b_*<22\ell .
\]
For the upper inequality, \(N/(11\ell)<m_1+1\le 2M\).
Before choosing the head, keep this plan as the baseline.
If its width \(b_*\) is even, also consider \(2M\) head
records at width \(b_*/2\). This leaves the product
\(b_*M\), the marker and the entire genuine suffix
identical. The alternate width is at least \(11\ell/2\),
so it exceeds \(2\ell\). Its mask dimension is \(q+1\le\ell\).

For either candidate use its exact dimension and fixed
field prices \(T_d,D_d\) defined below, with its own \(q\)
and width. Compare the integer pairs
\[
 (T_d+2q+2,\ D_d+2q),
\]
which charge the common head header and the complete pair
of upload masks, respectively. Adopt the doubled cube
exactly when its first component is strictly lower and its
second component is no larger. Otherwise retain the baseline.
The marker and suffix contributions are identical in the
two bounds. This ensures the same comparisons for the full
probe and communication prices. Below this point, \(b_*,M,q\)
are the chosen plan and \(r\) is the unchanged suffix length.

The first \(b_*M\) bits form one full record cube at width
\(b_*\). The next genuine bit is the raw marker. The
remaining \(r\) bits form the suffix.

Use the local right codec, mod \(2^{b_*}+1\), on the \(M\)
head residues in Walsh order. This codec stores \(b_*M+1\)
bits since its key width is at most \(\ell\) and
\(b_*\ge2\ell\). The marker position pays the extra right
bit, and the marker value is kept in the raw left state.
At \(r\ge2\) concatenate the separately encoded right
state of the local protocol for length \(r\). It uses at
most \(r\) bits. At \(r<2\) the suffix has empty right state.
The left has the whole raw database, with its two public
cut positions. Thus each state is at most \(n\), jointly at
most \(2n\). Each head or suffix address uses its computed
public state offset. The suffix state length and its cut
do not depend on content.

The suffix's local mask dimension is less than \(q\), since
its word count is smaller than \(r<M\). Draw one left mask
\(x\in F_2^q\). For a word target, send \(y=x+i\) to the
right, where \(i\) is the target's index within its cube
and is zero extended to \(q\) bits. For the marker or any
trailing raw bit set \(y=x\). Each role uses its own mask;
each cube projects its low coordinates. Both replies
always include all head and suffix contributions dictated
by these inputs. The left always includes the marker and
any suffix direct bits. The \(r<2\) suffix is sent directly
from the left. The complete blocks of both replies are
ordered by component. Public lengths and the full-rank
tests on the known right-mask projections give their
boundaries to the client.

For every word target the local decoder uses its own pair
of projected masks and the component responses. The raw
and full-rank identities from proof.md apply to that full
cube or suffix cube at its actual width. The client reads
the requested bit of the recovered word. Direct targets
are addressed by their known positions. The maps
\(x\mapsto y\) are permutations for every target. All
setup, addresses, intermediate values and final messages
on either role are deterministic functions of its
uniform mask and the database. This establishes the full
one-server view property and one-round exactness.

## Whole-resource bounds

Set \(e_m=\max(1,\lceil\log_2 m\rceil)\) for positive \(m\)
and \(e_0=1\). Put \(G(e)=4(e+1)+10\lfloor(e+2)/2\rfloor\).
Let \(A_T(r)\) be the local probe bound and \(A_D(r)\) its
reply-only bound excluding uploads from proof.md at \(r\ge2\).
For \(r<2\) use \(A_T(r)=A_D(r)=r\). At the baseline rank,
there are at most \(M^\theta\) raw and \(2M^\theta\) right
fields in the head.
With one head header, its marker probe and the separate
tail terms, charge
\[
 T_{\rm split}(n) =
 1+2e_M+2+(3b_*+G(e_M))M^\theta+A_T(r).
\]
For communication, charge one pair of uploads and all
raw, Walsh, marker and suffix fields:
\[
 C_{\rm split}(n) =
 2\ell+1+(3b_*+2)M^\theta+A_D(r).
\]
The extra suffix count header is in \(A_T(r)\); the header
is read locally and is not a transmitted field. These are
the coarse whole bounds used before integer head pricing.

The protocol charges a tighter integer head price and can
raise its rank when both objectives allow it. Let
\(d_0=\lfloor(1-\theta)q\rfloor\), computed by the
integer guard \(4^{d_0}3^q\le4^q\) and maximality. For
\(d\in\{d_0,d_0+1\}\) define
\[
 L_d=\left\lfloor(2^d-1)3^q/2^q\right\rfloor,\quad
 K_d=2^{q-d},\quad
 T_d=b_*L_d+(b_*+G(e_M)/2)K_d,\quad
 D_d=b_*L_d+(b_*+1)K_d .
\]
Choose the lexicographically least \((T_d,D_d,d)\) among
the two candidates satisfying \(D_d\le D_{d_0}\).
Thus its \(T_d\le T_{d_0}\) and \(D_d\le D_{d_0}\).
Only the head uses this rank rule. Its ordinary public
greedy algorithm minimizes the same conditional raw moment
at the selected dimension. The integer raw count is at
most \(L_d\). The right character list has exactly \(K_d\)
fields on a full-rank mask and zero on a deficient mask.
The decoder and uniform query marginals are the same as
for the baseline head. The record encoding also stays
applicable with this rank since it encodes the whole
canonical spectrum before queries.

For the raised dimension, the raw moment is strictly less
than \(2M^\theta\), because \(2^{d_0+1}\le2\,2^{(1-\theta)q}\).
Here \(q\ge8\) and \(2M^\theta<M\), since
\((2/\sqrt3)^8=256/81>2\). A generator of deficient global
rank would contribute all \(M\) masks from a zero word
at a nonzero parameter. Hence every generated head has
global rank \(d\). In the baseline case \(L_{d_0}<M^\theta\)
and \(K_{d_0}<2M^\theta\) by the strict subtraction of one
in the raw count and the floor on \(d_0\). Consequently
\(T_{d_0}\) and \(D_{d_0}\) are strictly below the two coarse
variable head terms above. Substitute \(T_d,D_d\) for
those respective terms. The strict improvement over the
earlier coarse one-cube envelope holds at every \(n\ge65536\), with
the same suffix, header and marker charges. The comparison
below with the earlier multi-block envelope remains valid.

For the earlier comparison below, use the baseline plan,
whose exact resource charges are no smaller than the
chosen plan's. The bounds below may further use \(2\ell\)
as a common upper bound on the baseline uploads.

For comparison, the earlier multi-block width-\(b_1\) route
has bounds
\[
\begin{aligned}
 T_{\rm parent}&= b_1+2e_{m_1}+2+(5/2)(3b_1+G(e_{m_1}))m_1^\theta,\\
 C_{\rm parent}&=2\ell+b_1+(5/2)(3b_1+2)m_1^\theta .
\end{aligned}
\]
Since \(b_*<2b_1\) and \(M\le m_1\), each head variable
term is at most twice the corresponding coefficient
multiplying \(m_1^\theta\) with its factor \(5/2\) removed.
The variable saving in each comparison is at least
\((33/2)\ell m_1^\theta\) before charging the suffix.

When \(r\ge2\), write \(\ell_t=\lceil\log_2(r+1)\rceil\)
and let \(b_t\) be its local record width and \(m_t\) its
word count. Then \(2\ell_t\le b_t\le11\ell_t\le11\ell\),
\(m_t\le r/b_t\), and
\(G(e_{m_t})\le9\ell_t+14\le16\ell_t\).
The suffix variable part, for both probes and reply bits,
is at most
\[
 (5/2)(3b_t+G(e_{m_t}))m_t^\theta
 \le (55/2)(11\ell)^{1/4}m_1^\theta
 \le (33/4)\ell m_1^\theta .
\]
Here \(\theta>3/4\), \(r<M\le m_1\) and
\(11\cdot 10^4\le81\ell^3\) for \(\ell\ge17\).
The same estimate covers the zero variable term at \(r<2\).
The suffix additive probe part is at most \(13\ell+2\)
and its reply-only additive part at most \(11\ell\).
The head query header is at most the parent's header bound.
After adding its one marker and subtracting the parent's
trailing charge \(11\ell\), the additive increases for
probes and communication are at most \(2\ell+3\) and
\(1\), respectively. The remaining variable saving is at
least \((33/4)\ell m_1^\theta\), greater than either
increase. Both explicit whole bounds strictly improve
at every switched length.

The codec and transform cost the same charged bit work per
bit and field as in the local proof. The head has bit volume
\(b_*M\), the suffix has volume \(r\), and both widths are
\(O(\ell)\). Their deterministic setup costs sum to
\(O(n\ell^2)\). The public power-of-two floor, division,
offsets and scheduling use a fixed polynomial in \(\ell\)
bit operations. The same bounded-address word and list
calculations on one head and one smaller suffix give
\(O(n^\theta\operatorname{poly}(\ell))\) total server and
client online work. The local proofs account for every
address, probe, response bit and decoded field. Constantly
many components and a shared upload do not increase any
stated growth index. This composition is the outer protocol.
