# Two-server PIR with deterministic setup and at most one extra state bit

For every $n\ge 2$ this construction uses at most $n+1$ persistent bits on either server, including the representation metadata. The total setup takes $O(n\log_2 n)$ bit operations. The probe count is $O(n^{H}(\log_2 n)^{2-H})$, where $H=H_2(1/4)$. The protocol achieves these bounds jointly with perfect correctness, complete one-server view privacy, and the communication and online work bounds below.

Henzinger and Ragavan use finite differences for quasilinear-state PIR in *Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space* (EUROCRYPT 2026). Their *Doubly-Efficient Private Information Retrieval from Modular Forms*, arXiv:2611.11859, Sections 6 and 9.2, uses the weight-plus-parity cone decoder and attains $n+1$ state bits via a prime close to a power of two and a generic succinct array, with expected search time for the prime. We use their full-cube cone geometry. This construction combines the unit-diagonal binomial interpolation of the earlier fixed-field cone submissions with arithmetic modulo the explicitly specified odd integer $2^b+1$. It uses a direct binary search tree encoding at the exceptional record positions. Setup, including selection of the modulus, has a deterministic worst-case bound. The earlier even-ball planner uses a larger state budget to obtain stronger probe savings at the entropy exponent. The improvement here is an exact state cap and a smaller setup envelope at the same declared probe growth index. [Finite-difference paper](https://eprint.iacr.org/2025/2008) · [Modular-forms paper, Sections 6 and 9.2](https://arxiv.org/html/2611.11859v1)

## 1. Records and public parameters

Use zero-based bit positions $0,\ldots,n-1$, converting the input index by subtracting one. Set
$$
m=\lceil\log_2 n\rceil,\qquad b=4m+4,\qquad B=2^b,\qquad K=B+1,\qquad
N=\lfloor n/b\rfloor,\qquad t=n-bN.
$$
The first $bN$ bits form $N$ consecutive $b$-bit records, each a little-endian integer in $[0,B)$. The final $t$ bits make up a raw suffix. Use the ring $R=\mathbb Z/K\mathbb Z$, with canonical representatives $0,\ldots,B$. Arithmetic in $R$ uses integer arithmetic and reduction modulo $K$. In particular $2$ has inverse $(K+1)/2$. All parameter, record, and block indices take $O(m)$ bits, and a canonical ring element takes $b+1$ bits.

Use one block of $2^d$ consecutive records for each position $d$ with bit one in the binary expansion of $N$. Arrange these blocks in decreasing order of $d$, and enumerate their records by the numerical order of $x\in\mathbb F_2^d$. All parties compute the same boundaries from $n$. A block of one record has $d=0$, with a single empty address. If $N=0$, both queries are empty, server 0 stores and returns the entire raw suffix, and server 1 has empty state and reply. This case needs no record encoding.

## 2. Sparse reconstruction on a full block

Fix a block of dimension $d$. Write binary vector addition and dot products over $\mathbb F_2$. On an address $x$, put
$$
Q(x)=\sum_{1\le j\le l\le d}x_jx_l\pmod 2.
$$
If $w=|x|$, then $Q(x)=w(w+1)/2\bmod 2$, and the zero-phase weights are $0,3\bmod 4$. For an address $i_0$, the vector $\beta(i_0)$ has $j$-th coordinate $\sum_{l\ne j}(i_0)_l$ over $\mathbb F_2$. Expanding the quadratic shows
$$
Q(x+i_0)=Q(x)+Q(i_0)+\beta(i_0)\cdot x.
$$

Let $k=\lfloor(d+1)/4\rfloor$. Compute $a_0,\ldots,a_k\in R$ to satisfy
$$
h(4v)=\mathbf 1_{v=0}\quad(0\le v\le k),\qquad
h(u)=\sum_{j=0}^k a_j\binom uj .
$$
The binomial coefficients are integers before reduction. Apply the forward difference of order $l$ at $v=0$ to each column $\binom{4v}{j}$ and to the right side, for $l=0,\ldots,k$. This is a unit lower triangular transformation of the original rows since the coefficient of the evaluation at $v=l$ is one. The new matrix is upper triangular. For $j<l$ the entry is zero, and for $j=l$ it is $4^l$. Indeed the polynomial in $v$ has degree $j$ and leading coefficient $4^j/j!$ over the rational numbers, and an order-$j$ forward difference is $j!$ times that leading coefficient. The resulting identities are over the integers and hold after reduction. Each $4^l$ is invertible in $R$, so back substitution gives the claimed solution.

Define $g(w)=h(w+(w\bmod 2))$. At a zero-phase weight $w$, its argument is a multiple of four in $[0,d+1]$. Thus for every $x$ in the full cube,
$$
\frac{1+(-1)^{Q(x)}}{2}\,g(|x|)=\mathbf 1_{x=0}.
\tag{1}
$$
The values and identity are in $R$.

To compute the character expansion of $g(|x|)$, write $\chi_u(x)=(-1)^{u\cdot x}$ and $\mathbf 1=(1,\ldots,1)\in\mathbb F_2^d$. By Pascal's identity, with $\binom{w}{-1}=0$,
$$
g(w)=h(w)+\frac{1-\chi_{\mathbf 1}(x)}2
              \sum_{j=1}^k a_j\binom w{j-1}.
\tag{2}
$$
For nonnegative $j$, $\binom{|x|}{j}$ is the sum of products of $j$ distinct coordinate bits of $x$. Replacing each bit $x_l$ by $(1-\chi_{e_l}(x))/2$ gives coefficient
$$
(-1)^s\,2^{-j}\binom{d-s}{j-s}
$$
at every $u$ of weight $s\le j$, and zero for $s>j$. Each product that contributes chooses the $s$ coordinates in the support of $u$, and its remaining $j-s$ coordinates can be chosen in the stated number of ways. Multiplication by $\chi_{\mathbf 1}$ replaces each frequency by its complement. Equation (2) therefore gives coefficients $c(u)$ such that
$$
g(|x|)=\sum_{u\in W_d} c(u)\chi_u(x),\qquad
W_d=\{u: |u|\le k\}\ \cup\ \{u: |u|\ge d-k+1\}.
\tag{3}
$$
The two sets are disjoint for every $d\ge 0$, and the second is empty for $k=0$. Coefficients are constant within each weight layer and are obtained by the displayed formulas. The sizes, order and coefficients depend only on $n,d$, and all parties use the same list, including any zero coefficients.

Server 0 uses the table $F_0(y)=\sum_x D_x\chi_y(x)$. Server 1 uses
$F_1(y)=\sum_x D_x(-1)^{Q(x)}\chi_y(x)$, where $D_x\in[0,B)$ is the input record. Each transform is over $R$. The ordered vector of all the block table entries for a role has $N$ elements. Section 3 gives the persistent representation of this vector.

For a block address $i_0$, the client draws $r\in\mathbb F_2^d$ uniformly and sends $r$ to server 0 and $s=r+\beta(i_0)$ to server 1. Given its shift, the server returns the $b+1$-bit canonical representations of all $F_j(\mathrm{shift}+u)$, in increasing weight and then increasing numeric order of $u\in W_d$. A local block reply contains no header. The client computes in $R$
$$
\frac{\chi_r(i_0)}2\sum_{u\in W_d}
   c(u)\chi_u(i_0)\big(F_0(r+u)+(-1)^{Q(i_0)}F_1(s+u)\big).
\tag{4}
$$
The coefficient at $D_x$ in (4) is
$$
\chi_r(x+i_0)\,
    \frac{1+(-1)^{Q(x+i_0)}}2\,g(|x+i_0|).
$$
This follows from the polarization identity and the character expansion (3). By (1) it is zero for $x\ne i_0$ and one at $i_0$. The result is exactly the input record as a canonical integer, because the input integer is below $B<K$.

## 3. Encoding $N$ ring elements in $bN+1$ bits

For $N>0$ put $\lambda=\lceil\log_2(N+1)\rceil$, so each index $0,\ldots,N-1$ and a null pointer, encoded by $N$, fit in $\lambda$ bits. In particular $1+2\lambda\le b$. The encoded array consists of one leading mode bit followed by $N$ words of $b$ bits each. Use little-endian fixed-width integers throughout.

Call a position exceptional when its canonical value is $B$. An ordinary value is already a $b$-bit word. If there are no exceptional positions, put mode zero and store the ordinary words in their given order. If there is at least one exceptional position, put mode one and use word 0 for a header:

- If position 0 is exceptional, record this fact with a bit in the header. The displacement pointer is null. Use all exceptional positions other than 0 as the tree positions.
- If position 0 is ordinary, let $e$ be the least exceptional index. Save the original word 0 at word $e$. Set the header bit for position 0 to zero, store displacement pointer $e$, and use all exceptional positions other than $e$ as the tree positions.

In either case every ordinary word except the possible original word 0 remains in its own slot. On the sorted list of tree positions build a binary search tree by taking the median of each nonempty sublist, taking the lower median when there are two. Store a node at the word whose index is its key. Only the two $\lambda$-bit child pointers are stored in that word, followed by zero padding. A missing child has the null code. Record the root or null in the header. The header, in order, contains the bit for position 0, displacement pointer and root pointer, followed by zero padding. In particular it fits in word 0. The header, tree words and displaced record use disjoint slots. The one mode bit and the $N$ words account for the entire storage of the ordered ring array.

For indexed decoding, read the mode bit. In mode zero read the requested word in place. In mode one read the header. For position 0, return $B$ if its header bit is one, and otherwise read the displaced word indicated by the header. For the exceptional position at the nonnull displacement pointer, return $B$. For every other position, search the tree using the current node address as the comparison key. An equality returns $B$. At a nonmatching node follow its left or right pointer according to the comparison. If the walk reaches null, read the requested ordinary word in place. The header resolves precisely the possible exceptions excluded from the tree, and the remaining exceptional indices are exactly its keys. This proves correctness on every input array.

Each step passes to a sublist of at most half the current size. The search reaches an equality or null after at most $\lambda+1$ nonnull nodes, even on membership misses. Reading at most a whole word per such node, plus the header and at most one ordinary payload word, costs at most
$$
1+(\lambda+3)b
\tag{5}
$$
bit probes per ring element. This counts the mode-bit read on each lookup and any repeated reads. A $\lambda$-bit pointer, a word comparison, an address for any one of the $b$ bits, and a buffer address all have bit length $O(m)$. Generating a word base from its index by integer multiplication costs $O(m^2)$ bit operations. Incrementing and using each of its bit addresses costs $O(m)$ per bit. It follows that a lookup including its decoding takes $O(m^3)$ bit operations, uniformly over all states and indices.

## 4. Entire request and view privacy

In setup concatenate the block transforms in the public block order separately for each server, and encode each ordered vector by Section 3. Only server 0 appends the $t$-bit raw suffix, without a header. The raw input and all setup workspace are discarded after producing these two states. Thus for $N>0$ their lengths are $bN+1+t=n+1$ and $bN+1=n-t+1$. The aggregate is $2n-t+2$, at most $2n+2$. The $N=0$ branch has aggregate $n$ and maximum $n$.

The client derives the true block, record, and bit from the private index when it is in the record prefix. For that block use the indicated $i_0$; for every other block use the dummy address zero. For a suffix target use zero in every block. Draw the mask for every block independently with exactly $d$ fair bits. For each role concatenate the block queries, with public boundaries. Each role decodes its requested table elements at the corresponding positions in the single stored vector. Its reply concatenates all block replies. Server 0 always reads and appends the complete raw suffix. No messages contain an indication of the chosen block or suffix case. Reply lengths and boundaries are public. The client applies (4) for the target block and outputs the requested bit of the result. For a suffix target it outputs that bit of the suffix in server 0's reply. Correctness holds for every database, index and mask.

For fixed $n,DB$ and either role, the entire query has the product uniform distribution on the public sequence of bit cubes: the masks are independent and shifting each by its fixed $\beta(i_0)$ preserves its uniform law. For both roles setup is deterministic and independent of the index. The complete view, including mode-dependent accesses, their addresses and values, all intermediate computations, and all reply bits, is a deterministic function of that role's state, $n$, and its own query. Therefore its distribution is identical for any pair of target indices. For $N=0$ the queries and the view are fixed given the database. The client retains no information between requests and the servers do not communicate online.

## 5. Uniform setup cost

Computing $m,b,K,N,t$ and the public list of block dimensions uses $\operatorname{poly}(m)$ bit operations by integer arithmetic on $O(m)$-bit numbers. The input words of length $b$ are read in order and converted to fixed-width $b+1$-bit canonical residues, negated modulo $K$ for role 1 precisely when $Q(x)=1$. The phase can be computed by counting the binary address bits modulo four in $O(m)$ bit operations. For each block, initializing buffers and moving each input word once, including any indexed input or workspace accesses at $O(m)$ bit operations per accessed bit, takes $O(2^d b m)$.

Use $d$ ordinary binary Walsh butterfly passes of additions and subtractions modulo $K$. Both operations take $O(b)$ bit operations using binary add/subtract, comparison with $K$, and one conditional modular correction. The passes can operate on sequential bit streams. For pass $j$, each consecutive group of $2^{j+1}$ records contains two halves of length $2^j$. Copy the first half to a temporary tape and rewind it. Read the first-half tape and the second half of the input in parallel. For each pair $(A,D)$ append $A+D$ to the main output and $A-D$ to another temporary tape. Rewind and append the second temporary tape after finishing that group. The first $2^j$ and last $2^j$ records of the output group are in the correct address order. Resetting temporary heads and changing input/output tapes costs at most an additional constant number of bit traversals of the same lengths. The pass expansion multiplies the signs for the corresponding binary coordinates, yielding exactly $F_0$ and $F_1$ with the respective initialized signs.

A fixed number of work tapes suffices for this procedure. The algorithm reads or writes one bit and moves a head one position at a time. A binary block counter with its head returned to the least significant end after each increment has total $O(2^j)$ bit work over one half, since a carry reaches bit $l$ at most $2^{j-l}$ times there, with an $O(j+1)$ reset also bounded by $O(2^j)$. The counters and delimiters thus cost $O(b2^d)$ per pass, with bit arithmetic and sequential copying included. The sum for all blocks and both roles is $O(bNm)$. This charges all repeated tape scans used by the passes.

To encode the transformed tuples, scan their residues, initialize the corresponding $b$-bit words, and collect the exceptional indices in increasing order on workspace, retaining the original first value in scratch if needed. The case without exceptional positions finishes directly. In the other case, form the header, copy the one displaced word when required, and build the tree by recursion on intervals of the filtered sorted list. With $O(1)$ median index computations and workspace index lookups per node, the key and its two children are generated using $O(m^2)$ bit operations per node. Each lookup reads $O(m)$ bits at binary addresses, and each node write uses $O(bm)=O(m^2)$ bit operations. A stack for this traversal takes at most $O(m)$ frames, each with $O(m)$ bits, and its accesses are included in $O(m^2)$ per node. Initializing the word region, forming the flag and header, and copying and storing the suffix cost $O(bNm+n m)$ bit operations even charging $O(m)$ per indexed bit. This describes uniform setup using only transient workspace in addition to the stated final encodings. The total setup work is
$$
P(n)=O(\operatorname{poly}(m)+bNm+n m)=O(n\log_2 n).
\tag{6}
$$
The last equality absorbs the fixed polynomial in $m$ and uses $bN\le n$.

## 6. Probes, communication and bit work

Let $H=H_2(1/4)$. For each block, Pascal's identity gives
$$
\kappa_d=|W_d|=\sum_{j=0}^{k}\binom{d+1}{j}.
$$
Multiplying each term by $3^{k-j}\ge 1$ and using $k\le (d+1)/4$ yields
$$
\kappa_d\le 3^k(1+1/3)^{d+1}
       \le \big(3^{1/4}\cdot 4/3\big)^{d+1}
       =2^{H(d+1)}.
\tag{7}
$$
If $N>0$, the total $Z$ of the $\kappa_d$ over all blocks is at most
$2^H N^H/(1-2^{-H})$, by summing a geometric series up through $d=\lfloor\log_2 N\rfloor$. This works because there is at most one block of each dimension. Use $Z=0$ if $N=0$.

Equation (5) and the unconditional suffix reads give the worst-case bound $2Z(1+(\lambda+3)b)+t$ on the total data-memory probes when $N>0$. The exact total communication is $2\sum_{\mathrm{blocks}}d+2(b+1)Z+t$ in bits. This includes both queries, both encoded lists of canonical ring elements and the suffix. For $N=0$ both quantities equal $n$.

To enumerate $W_d$, use fixed-weight increasing numeric combination lists, taking all weights in their specified order. For fixed weight begin with the lowest bits set. To move to its successor, take the lowest one with a zero immediately above, move that one up and put the other ones below it in the lowest positions. Scan at most $O(d)$ positions per output, and use one empty vector for $d=0$. The algorithm detects the terminal weight pattern by a scan of the same cost. Queries and replies parse by the public counts. For each list entry the server forms the translated address and block offset with $O(m^2)$ bit work and performs the lookup with $O(m^3)$ work as in Section 3. It writes the fixed-width answer with at most $O(m^2)$ bit operations including addressing. The suffix cost including addressing is $O(tm)$. Generating the public dimensions, offsets and list counts adds a fixed polynomial in $m$. Total server work is $O(\operatorname{poly}(m)+Zm^3)$, including the suffix.

The client can compute all coefficients in a fixed polynomial in $m$ bit operations. A Pascal table up to $\max\{d,4k\}$ computes the required integer binomial coefficients with $O(m)$-bit values. Forward differences and back substitution use $O(\operatorname{poly}(m))$ integer and ring operations, where a multiplication and reduction of $O(m)$-bit values cost $O(m^2)$ bit operations by schoolbook arithmetic. Diagonal inverses are powers of the known inverse of two. Equation (2) gives the needed weight coefficients with a polynomial number of operations in the same representation. The number of blocks is at most $m+1$. For every used character in (4), the client forms the required signs by $O(m)$-bit scans and multiplies and accumulates residues in $O(m^2)$ bit operations. Reading an answer word with indexed buffer access also costs at most $O(m^2)$ bit operations. Generating the masks and addresses, reading and parsing the replies, and returning the requested bit cost $O(\operatorname{poly}(m)+Zm^2)$ in total, which also covers the suffix case.

Since $N\le n/b$, $b=\Theta(m)$ and $m=\Theta(\log_2 n)$, all these estimates hold jointly as follows.
$$
\begin{array}{c|l}
T & O(n^H(\log_2 n)^{2-H})\\
S & \text{at most }n+1\text{ bits per server}\\
C & O(n^H(\log_2 n)^{1-H})\\
P & O(n\log_2 n)\\
U & O(n^H(\log_2 n)^{3-H})\\
L & O(n^H(\log_2 n)^{2-H})
\end{array}
\tag{8}
$$
Here $L$ denotes client computation as in the rules. In the estimates involving $n^H$, any fixed polynomial in $m$ is absorbed by the displayed bound as $n$ grows.

## 7. Exact declared envelopes

Let
$$
a=\frac{7520430552529828574906441356056916836440843379523818538573180567}
        {9269854968101831272075969142328821118659846194446517878133936074}.
$$
Put $a=A/B$ for the numerator and denominator displayed above.
The entropy identity is $H=2-3\ln 3/(4\ln 2)$.
We use denominator $Q=10^{140}$ for two exact logarithm bounds.
For $d\in\{2,3\}$ let
$$
J_d=\sum_{j=0}^{255}
    \left\lfloor\frac{2Q}{(2j+1)d^{\,2j+1}}\right\rfloor .
$$
The series comes from integrating $\sum_{j\ge0}t^{2j}$ from zero
to $1/d$. It sums to $\ln((d+1)/(d-1))$ before integer rounding
and truncation. This gives $J_2/Q<\ln 3$. For $d=3$, the discarded
tail is at most $2/(513(1-3^{-2})3^{513})<1/Q$. The last inequality
follows even from $3^{513}>10^{153}$, using $3^{10}>10^3$.
The 256 floor operations cost less than another $256/Q$.
Consequently $\ln 2<(J_3+257)/Q$.

The integer sums and the cross-product difference evaluate to
the following exact values.

~~~~text
J_3 = 69314718055994530941723212145817656807550013436025525412068000949339362196969471560586332699641868754200148102057068573368552023575813055628
J_2 = 109861228866810969139524523692252570464749055782274945173469433363749429321860896687361575481373208878797002906595786574236800422593051981994
3 B J_2 − 4 (2 B − A) (J_3 + 257) =
66652945558790442014129320744308192088587368260239559147270904043841817137928
~~~~

Here is a reproducible integer recurrence for the sums and cross
product. At the start of term $j$, the variable `power` equals
$d^{2j+1}$, so each update adds precisely the stated floor.

~~~~python
A = 7520430552529828574906441356056916836440843379523818538573180567
B = 9269854968101831272075969142328821118659846194446517878133936074
Q = 10**140

def rounded_log(d):
    total, power = 0, d
    for j in range(256):
        total += (2*Q) // ((2*j+1)*power)
        power *= d*d
    return total

J_2, J_3 = rounded_log(2), rounded_log(3)
print(J_3)
print(J_2)
print(3*B*J_2 - 4*(2*B-A)*(J_3+257))
~~~~

The displayed difference is positive and $2B-A>0$. Therefore
$3B\ln3>4(2B-A)\ln2$, proving $H<a$ by the entropy identity.
This calculation uses integer constants and bounds on the
discarded series terms.

For this fixed $a>H$, $n^{a-H}/(\log_2 n)^j$ tends to infinity for every fixed real $j$. Indeed its base-two logarithm is $(a-H)\log_2 n-j\log_2\log_2 n$, which tends to infinity. Consequently (8) implies the following structured envelopes with the same exact rational growth index as the earlier cone submissions.

| Resource | Declared Big-O envelope | Growth index |
| --- | --- | --- |
| $T$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $S$ | $n+1$ | $1$ |
| $C$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $P$ | $n\log_2 n$ | $1$ |
| $U$ | $n^a(\log_2 n)^{-127}$ | $a$ |
| $L$ | $n^a(\log_2 n)^{-127}$ | $a$ |

The negative logarithmic powers in the rational envelopes follow solely from the strict exponent margin. Equation (8) gives the more direct estimates at $H$. The displayed envelopes satisfy all joint budgets because $a<9/10$ by the given ratio, and the storage and setup bounds have the stated linear growth indices. The probe bound grows with $n$ and we claim no constant-probe milestone.
