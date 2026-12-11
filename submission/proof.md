# Full-rank cyclic-twist Walsh PIR

This is a single-round two-server PIR for every integer $n\ge2$. The main change is a cyclic shift of the binary codeword in the masked affine-flat construction. It guarantees full dimension for **every** second-server query, including the all-zero and all-one masks, and permits fixed reply lengths with no exceptional reconstruction branch. The shift translates the first server's subcubes without changing their individual sizes.

## 1. Encoding, notation, and public code

All logarithms in the resource analysis are base two. Set $m=\lceil\log_2 n\rceil$, $N=2^m$, and identify $V=\mathbb F_2^m$ with the integers $0,\ldots,N-1$ using coordinates $0,\ldots,m-1$ from least to most significant. This convention is used also for shorter binary vectors. The target $i\in[1,n]$ has vector $x=\operatorname{bin}_m(i-1)$. Write $+$ for binary vector addition, $*$ for componentwise binary multiplication, and $u\cdot z$ for the binary dot product. Let $\rho:V\to V$ rotate the coordinates by one position, with $(\rho(c))_j=c_{(j-1)\bmod m}$.

Use $f:V\to\mathbb F_3$ given by the input bits at addresses $0,\ldots,n-1$ and by zero at higher addresses. Define $\widehat f(u)=\sum_{z\in V}(-1)^{u\cdot z}f(z)$ in $\mathbb F_3$. Represent its residues as two-bit integers $0,1,2$.

Put $\ell=m-1$, and choose $d$ as the largest nonnegative integer satisfying $4^d3^\ell\le4^\ell$. All parties use the same binary $m\times d$ matrix $G$ constructed solely from $n$, with first $\ell$ rows as below and final row zero. Write $c(v)=Gv$ for $v\in\mathbb F_2^d$. Define

$$M=\sum_{v\ne0}2^{m-\mathrm{wt}(c(v))},\qquad K=2^{m-d}.$$

**Deterministic generator.** Start with $w_0=0$ and $w_v=1$ for each $v\ne0$ in an array of length $2^d$. Repeat $\ell$ times. Compute the integer Walsh transform $W(g)=\sum_v(-1)^{v\cdot g}w_v$ of the current array. Pick the numerically least $g\in\mathbb F_2^d$ minimizing $W(g)$ as the next row. Double $w_v$ when $v\cdot g=0$, and leave it unchanged otherwise. For either integer or $\mathbb F_3$ Walsh transforms, the uniform algorithm is the butterfly transform: traverse coordinates in increasing order; for each pair of indices differing only at that coordinate replace values $(a,b)$ at bit zero and one by $(a+b,a-b)$. After stage $s$, each entry is the sum over the $2^s$ possibilities in the first $s$ input bits, with sign given by those bits dotted with the first $s$ output bits and other bits held fixed. This invariant holds initially, and the butterfly adds the next binary sign and summation. After all stages it gives the stated transform.

At each row a uniformly random choice of $g$ doubles any given nonzero $v$'s weight with probability $1/2$. If $A=\sum_v w_v$ just before a row, the sum after choosing $g$ is $(3A+W(g))/2$: a term is doubled precisely when its character is $+1$. Thus the chosen row gives sum no more than the mean $3A/2$. After $\ell$ rows the weights for $v\ne0$ are $2^{\ell-\mathrm{wt}(c(v))}$, and

$$M\le 2(2^d-1)(3/2)^\ell.\tag{1}$$

For $d>0$, $2^d(3/2)^\ell\le 2^{\ell-d}\le 2^\ell$ by the exact integer test. In particular the sum of the weights is strictly below $2^\ell$, so no nonzero $v$ yields the zero codeword. The final row prevents the all-one codeword. For $d=0$, the sum is empty and these properties of nonzero messages hold vacuously. No private or precomputed selection of $G$ is used.

## 2. Full-rank masking and protocol

For a binary vector $y$, let $B_y:\mathbb F_2^d\to V$ be the linear map

$$B_y(v)=y*c(v)+\rho(c(v)),\qquad H_y=\operatorname{im}(B_y).$$

**Full-rank lemma.** For any nonconstant $c$, the supports of $c$ and $\rho(c)$ have the same size but are not equal: shift invariance would make all bits of $c$ equal. Therefore some coordinate has $c_j=0$ and $(\rho(c))_j=1$. At that coordinate $(B_y(v))_j=1$ for every $y$ if $c=c(v)$. By the generator's exclusions, this applies to every nonzero $v$. Consequently $\dim H_y=d$ for all $y$, and $|H_y^\perp|=K$, including $d=0$.

**Preprocess.** Server 1 stores exactly the $N$ bits of the padded array $f$ as a contiguous array in integer-address order. Server 2 stores only the $2N$ bits of the residue array $\widehat f$ in integer-frequency order, with the two bits of each residue contiguous (low bit first). Produce both states deterministically, using the butterfly for the spectrum. Discard the original input and all scratch space after constructing the states. There is no persistent metadata or public plan in the states: lengths and layouts are functions of the public input $n$. There are no setup messages to the client.

**Query.** Draw exactly $m$ independent fair bits as $r\in V$ and set $y=x+r$. Send $r$ to Server 1 and $y$ to Server 2, each encoded in $m$ bits. Retain $(x,y)$ locally for this request. No database-dependent state or information from previous requests is used or kept.

**Answer 1.** Generate $G$ as above. Start the reply with a fixed zero framing bit so that the reply is nonempty even when $M=0$. Then, for each nonzero $v$ in increasing integer order, form $c=c(v)$ and its increasing list of zero positions $J_v=(j_0,\ldots,j_{h-1})$. For $e=0,\ldots,2^h-1$, put the successive low-to-high bits of $e$ into these positions to obtain $\operatorname{spread}_{J_v}(e)$, with zeros elsewhere. Read and append the single stored bit at

$$r+\rho(c)+\operatorname{spread}_{J_v}(e).$$

Keep all groups, even if some addresses repeat, and count each repeat as a probe. The order and group lengths are public. The reply is exactly $1+M$ bits.

**Answer 2.** Generate $G$ and compute the $d$ columns of $B_y$. Use the row equations $B_y(e_a)\cdot u=0$ for the successive standard basis vectors $e_a$ of $\mathbb F_2^d$. Compute reduced row echelon form over $\mathbb F_2$, visiting pivot columns and candidate rows in increasing order. For each free variable in increasing coordinate order construct the nullspace basis vector that sets that free variable to one and the other free variables to zero. For a counter running from $0$ to $K-1$, take the linear combination of these basis vectors indicated by the counter bits, low bit for the first basis vector. For each resulting $u$ read both bits at offsets $2\operatorname{int}(u)$ and $2\operatorname{int}(u)+1$ and append them to the reply in that order. The reply is exactly $2K$ bits. Neither server uses randomness, communicates with the other, or sends an address or other metadata. The protocols assume public $n$ and fixed, public message formats.

**Reconstruct.** Regenerate $G$ and the same nullspace enumeration from $y$. Using Server 2's reply, compute

$$A(x,y)=K^{-1}\sum_{u\in H_y^\perp}(-1)^{u\cdot x}\widehat f(u)\quad\text{in }\mathbb F_3,$$

where $K^{-1}=(-1)^{m-d}$ in $\mathbb F_3$. Starting just after Server 1's framing bit, maintain the starting position of each group $v$. Extract the bits of $y$ in the list $J_v$ into a counter, and get the one reply bit at this counter in group $v$; call it $b_v$. Output the residue $A(x,y)-\sum_{v\ne0}b_v$ as a bit. In honest runs the residue is always zero or one by the proof below. Only the two replies and public/request-local inputs are used. The decoder can buffer both replies in transient memory; it retains nothing for future queries.

## 3. Correctness

For $h\in V$, the sum of $(-1)^{u\cdot h}$ over $u\in H_y^\perp$ is $K$ if $h\in H_y$ and zero otherwise. Indeed, in the first case every sign is one. In the other case, nondegeneracy of the dot product and rank-nullity give $(H_y^\perp)^\perp=H_y$, so a character with value $-1$ at $h$ exists in the summation subspace; translating by that frequency pairs opposite signs. The integer sum remains valid in $\mathbb F_3$, where $K$ is invertible. Substituting the transform into $A$ and applying this fact at $h=x+z$ gives

$$A(x,y)=\sum_{z\in x+H_y}f(z).$$

By injectivity of $B_y$, the points are exactly $x+B_y(v)$, each once. For nonzero $v$,

$$x+B_y(v)=r+\rho(c(v))+(\mathbf 1+c(v))*y,$$

where $\mathbf 1$ is the all-one vector. The last term is exactly $y$ restricted to $J_v$, so the reply bit $b_v$ is $f(x+B_y(v))$. Subtraction leaves the term for $v=0$, namely $f(x)=DB[i]$. This proves correctness for every database, index and random mask, including when $d=0$ and only the Fourier inversion term is needed.

## 4. Complete-view privacy

Fix $n$ and $DB$. Each server's setup state is determined by them. Its query marginal is uniform on $V$: this is immediate for $r$, and for $y=x+r$ it follows from the permutation $r\mapsto x+r$. The entire local trace (parameters, scratch operations, all addresses and values, framing and outgoing reply) is a deterministic function of that server's state and its own received query. Applying this same deterministic map to identical marginal distributions yields identical complete views for every two indices. No coalition of both servers is protected. There is no other randomness, key, trusted setup, server interaction or computational assumption.

## 5. Sizes and bit-operation costs

Let $\theta=\log_2(3)/2$. The integer test is equivalent to $d=\lfloor(1-\theta)\ell\rfloor$. We use $\theta>3/4$ (since $3^2>2^3$) and $\theta<1$ (since $3<4$). From (1) and the test,

$$\begin{aligned}
M&\le 2\,2^{(1-\theta)\ell}(3/2)^\ell=2\,2^{\theta\ell},\\
K&=2^{m-d}<2^{2+\theta\ell},\\
2^d&\le 2^{(1-\theta)\ell},\qquad n\le N<2n.
\end{aligned}$$

Thus $M+K=O(n^\theta)$ and $2^d=O(n^\theta)$. Here $2^d$ counts code messages, not raw response bits.

Use a uniform bit-addressed RAM. Explicit binary addresses, counters and ordinary integer intermediates used below have $O(m)$ bits. Access to each addressed bit costs at most $O(m)$ bit operations including forming or copying the address (plus the bit access itself). A pass doing $O(m)$ ordinary bit operations on an $O(m)$-bit scratch integer, even allowing a full address copy per bit, costs $O(m^2)$. Arrays can be packed into one bit address space with a constant number of array bases; offsets, additions, comparisons, shifts and the fixed-width stride computations below are charged. No word read is one bit probe unless the word is one bit.

- **Preprocessing $P$.** Use a uniform Boolean circuit for the transform and charge input loading and materialization of its final arrays even at bit-addressed cost. For each of the $m$ stages and each of the $N/2$ pairs, use a constant-size Boolean truth-table circuit for the two operations $a+b$ and $a-b$ mod 3 on two-bit residues. Wire the pair to the preceding layer at the two indices differing in the stage's coordinate; create the zero-padding wires from a single Boolean zero. A deterministic circuit generator loops over the stage and all length-$m-1$ binary counters, inserting a zero/one bit in the stage coordinate to specify the pair. Fixed-format wire labels consist of the layer, the index, and a constant-size port field. This explicit generator uses a constant number of operations on $O(m)$-bit sequential binary strings per pair (increment, insert, compare, and copy), each implementable by a linear scan, so even charging wire generation costs at most $O(Nm^2)$ bit operations. The butterflies use $O(Nm)$ Boolean operations. Loading the input and writing both arrays costs at most $O(Nm)$ with explicit data addresses. Parameter computation and setup scratch initialization/disposal have the same $O(Nm^2)$ allowance, giving $P=O(n(\log_2 n)^2)$. The public code is not used in preprocessing.
- **Public planning online.** The integer test uses successive multiplication by 3, binary shifts and comparisons on $O(m)$-bit integers. The greedy planner performs at most $\ell$ Walsh transforms on $2^d$ entries. The signed integers in a transform have magnitude at most $2^{d+\ell}$ by bounding them by the sum of the absolute initial entries, including intermediate stages. Computing a butterfly on such integers, including binary addressing of every bit, takes $O(m^2)$ bit operations. Scanning for the minimum and updating weights uses at most $O(m^2)$ bit operations per entry, including the dot product. With at most $d$ butterfly stages per transform the full public generator costs $O(2^d m^4)$, including array allocation/initialization and all parameter generation. This work is performed on transient memory each time an algorithm needs the code; it is not free advice or a persistent database read.
- **Answering $U$.** Computing and rotating a codeword by binary matrix multiplication and assembling its coordinate list costs at most $O(m^3)$ bit operations per $v$, including scratch access. Enumerating one raw counter, scattering its bits, XORing the address with the fixed shift and query, reading one data bit and writing the reply position costs at most $O(m^3)$ per emitted data bit. On Server 2, matrix construction and binary row elimination on an $O(m)\times O(m)$ array take at most $O(m^4)$ including addresses. Each frequency costs at most $O(m^3)$ to form from the nullspace basis and to read and emit its two bits, including basis-combination and counter operations. These costs also account for reading incoming queries, framing, reply buffering if used and sending the reply. Total online server bit work is $O((1+2^d+M+K)m^4)=O(n^\theta(\log_2 n)^4)$.
- **Client $L$.** Generating the two query strings and retaining their specified state takes at most $O(m^2)$ bit operations including generating all $m$ random bits. Regenerating the plans uses the planning and elimination bounds above. The client receives and may store all reply bits at charged bit addresses. It computes one dot product and constant-size modular operation per frequency and one binary counter extraction and indexed one-bit access per nonzero $v$. The group-start updates and all scratch access use $O(m)$-bit addresses and counters, and cost at most $O(m^3)$ per frequency or group. Thus $L=O((1+2^d+M+K)m^4)=O(n^\theta(\log_2 n)^4)$, not counting any preprocessing as client work because the client receives none.
- **Persistent probes $T$, storage $S$, and communication $C$.** The only persistent reads after setup are the $M$ one-bit raw probes (including duplicates) and the $2K$ one-bit spectral probes. There are no writes to persistent state. Thus $T=M+2K$, exactly. Storage is exactly $N$ and $2N$ bits respectively, $S=2N$ and total $3N<6n$. The total communication is exactly $C=2m+1+M+2K$, including the single framing bit. Any transient online memory consists of the reply buffers and working arrays and is created during the request; for example $O(M+K+2^d m+m^2)$ bits suffice. Its reads and writes are included in $U$ and $L$, not in the persistent-probe count.

All bounds apply jointly to these fixed parameters in the worst case, without averaging, amortization, or reusing data from other requests.

## 6. Structured envelopes and exact index

Use $\alpha=792481250360578091/1000000000000000000$. This rational is reduced because its numerator is odd and does not end in 0 or 5, and the denominator has no prime factors except 2 and 5. To verify strictly that $\theta<\alpha$, write

$$D(t)=2\sum_{j=0}^{39}\frac{t^{2j+1}}{2j+1},\qquad E(t)=\frac{2t^{81}}{81(1-t^2)}.$$

Integrating the geometric series for $2/(1-t^2)$ from zero gives $D(t)<\ln((1+t)/(1-t))\le D(t)+E(t)$ for $0<t<1$, with the upper tail bounded by replacing all remaining denominators by 81. In exact rational arithmetic,

$$D(1/2)+E(1/2)<\frac{1098612288668109691396}{10^{21}}<2\alpha D(1/3).$$

For reproducibility, the two strict comparisons can be checked just by this integer-backed arithmetic (no logarithm implementation or floating point is needed):

```python
from fractions import Fraction as F

def D(t):
    return 2 * sum(t**(2*j+1) / (2*j+1) for j in range(40))

t = F(1, 2)
a = F(792481250360578091, 10**18)
b = F(1098612288668109691396, 10**21)
assert D(t) + 2*t**81 / (81 * (1-t*t)) < b < 2*a*D(F(1, 3))
```

The logarithms at $1/2$ and $1/3$ are $\ln 3$ and $\ln 2$, respectively. The comparison proves the positive fixed gap, so $n^\theta(\log_2 n)^4=O(n^\alpha)$ (exponential growth in $\log_2 n$ dominates any fixed power of $\log_2 n$). The following are asymptotic upper envelopes, not claims about tightness or finite crossover sizes:

| Resource | Declared Big-O envelope | Exact growth index |
|---|---:|---:|
| $T$, both servers' data bit probes | $n^\alpha$ | $\alpha$ |
| $S$, maximum persistent bits per server | $n$ | $1$ |
| $C$, combined message bits | $n^\alpha$ | $\alpha$ |
| $P$, both servers' preprocessing bit operations | $n (\log_2 n)^2$ | $1$ |
| $U$, both servers' online bit operations | $n^\alpha$ | $\alpha$ |
| $L$, client bit operations | $n^\alpha$ | $\alpha$ |

The exact index of $n^a(\log_2 n)^b$ here is $a$, since $\log_2\log_2 n/\log_2 n$ tends to zero. These upper bounds meet $S=O(n\log^2 n)$, $P=O(n^3\operatorname{polylog} n)$ and the $9/10$ exponent caps on $C,U,L$. The claim for $U$ is strictly below the pinned baseline's $41/50$ by rational comparison. No constant-probe milestone is claimed.

## 7. Prior work and scope of novelty

The pinned reference implements Henzinger–Ragavan's homogeneous multilinear finite-difference method [1]. This submission does not use derivatives or store a Boolean evaluation table of a database polynomial. Henzinger and Ragavan also develop different server encodings via Fourier-sparse cone-delta functions [2]. Their results are context; the proof above invokes neither their cone-delta theorem nor modular forms.

The direct material source is Holindauer's public asymmetric raw/Walsh candidate (Yukon `0ccb1267-e12b-45e8-bb75-9dca8e468467`, commit `746c01accb48d597254b68b344ef9d8237e8295a`) [3]. Its generator and charged bit work sections supply the weighted-subcube potential and integer-Walsh minimization; its raw and spectral split supplies the punctured affine-flat retrieval idea. In that construction the direction map is $v\mapsto y*c(v)$, the server omits the spectral block in a deficient branch, and rank deficiency is handled separately. This submission uses the same primitives, not its word codec, width selectors or finite-layout certificates. Its change is the cyclic twist $v\mapsto y*c(v)+\rho(c(v))$ and the forced zero row giving a uniform full-rank guarantee, with translated raw groups and fixed response lengths. It proves a smaller server-work growth index than the pinned $0.82$ reference, not an improvement below the earlier Walsh exponent $\theta$. Repeated raw offsets and straightforward storage are deliberate; the result is not a claim to beat the earlier candidate's storage or probe constants.

## Sources

[1] https://eprint.iacr.org/2025/2008 — Henzinger and Ragavan: Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space
[2] https://arxiv.org/html/2611.11859v1 — Henzinger and Ragavan: Doubly-Efficient Private Information Retrieval from Modular Forms
[3] https://raw.githubusercontent.com/Layr-Labs/doubly-efficient-pir/746c01accb48d597254b68b344ef9d8237e8295a/submission/proof.md — Holindauer: public Walsh PIR candidate, Generator and messages and Charged bit work
