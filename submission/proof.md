# Two-server PIR with chunked ring arrays and near-copy state

This construction uses $n+O(n/(bM))$ persistent bits per server, where
$b=\Theta((\log_2\log_2 n)^2)$ and $M=2^{\Theta((\log_2\log_2 n)^2)}$.
The bit-probe bound is
$O(n^H(\log_2 n)^{-1/2}(\log_2\log_2 n)^{2(1-H)})$,
where $H=H_2(1/4)$. Correctness, complete one-server view privacy,
and all other resource bounds hold for the same uniform scheme.

Henzinger and Ragavan use finite differences for quasilinear-state PIR in
*Two-Server Private Information Retrieval in Sublinear Time and Quasilinear
Space* (EUROCRYPT 2026). Their *Doubly-Efficient Private Information Retrieval
from Modular Forms*, arXiv:2611.11859, Sections 6 and 9.2, gives the full-cube
weight-plus-parity cone decoder and attains $n+1$ bits of state via a prime
close to a power of two and a generic succinct array, with expected search
time for the prime. We use their cone geometry and the explicit odd modulus
and compact exception-rank index of the earlier ranked protocol.
Chunking the ring arrays lets each record and its lookup use
$O((\log_2\log_2 n)^2)$ bits, while each chunk adds one mode bit.
This reduces the direct logarithmic probe factor compared with the
preceding $n-1$-state construction, in exchange for a sublinear storage
overhead. For every fixed $j>0$ the overhead is $o(n/(\log_2 n)^j)$.
The deterministic setup and declared probe growth index retain their
previous bounds. [Finite-difference paper](https://eprint.iacr.org/2025/2008) · [Modular-forms paper, Sections 6 and 9.2](https://arxiv.org/html/2611.11859v1)

## 1. Records and public parameters

Use zero-based bit positions $0,\ldots,n-1$, converting the input index by subtracting one. Set
$$
m=\lceil\log_2 n\rceil,\qquad
h=\lceil\log_2(m+1)\rceil^2,\qquad M=2^{h-1},\qquad
b=40h+8,\qquad B=2^b,\qquad K=B+1,\qquad
N_0=\lfloor n/b\rfloor.
$$
If $N_0>0$, let $D_0=\lfloor\log_2 N_0\rfloor$ and let
$$
J=\sum_{j=0}^{\lfloor(D_0+1)/4\rfloor}\binom{D_0+1}{j}.
$$
If $N_0=0$, set $J=0$. Reserve $v=\min\{n,\max\{4,J\}\}$ bits. Put $N=\lfloor(n-v)/b\rfloor$ and $t=n-bN$, so $\min\{4,n\}\le v\le t<v+b$. These integers depend only on $n$.

The first $bN$ bits form $N$ consecutive $b$-bit records, each a little-endian integer in $[0,B)$. The final $t$ bits make up a raw suffix. Use the ring $R=\mathbb Z/K\mathbb Z$, with canonical representatives $0,\ldots,B$. Arithmetic in $R$ uses integer arithmetic and reduction modulo $K$. In particular $2$ has inverse $(K+1)/2$. All parameters, record indices, and block indices take $O(m)$ bits, since
$h=O(m)$ for every $n\ge2$. A canonical ring element takes $b+1$ bits.

Use one block of $2^d$ consecutive records for each position $d$ with bit one in the binary expansion of $N$. Arrange these blocks in decreasing order of $d$, and enumerate their records by the numerical order of $x\in\mathbb F_2^d$. All parties compute the same boundaries from $n$. A block of one record has $d=0$, with a single empty address. If $N=0$, both queries are empty and the servers store and return their assigned suffix bits as in Section 4. This case needs no record encoding.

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

## 3. Encoding chunks of the ring array

For $N>0$, split each role's ordered vector into consecutive chunks of
$M$ residues and a last shorter chunk if required. Let $\nu=\lceil N/M\rceil$.
A chunk of length $k_0\in[1,M]$ is described below. All role state
offsets and chunk boundaries are public. The chunk representation consists
of $bk_0+1$ bits. For the description of its exception index put
$\lambda=\lceil\log_2(k_0+1)\rceil\le h$. An exceptional index is one whose canonical ring value is $B$. Let $r$ count the exceptional indices. The $bk_0+1$ bits consist of a mode bit and  $k_0$ words of $b$ bits. When $r=0$ the mode is zero and the ring elements are stored as ordinary words in place. When $r>0$ the mode is one. The first $rb$ bits after the mode encode the set of exceptional indices and zero padding. The remaining $b(k_0-r)$ bits store the ordinary words in their original relative order. In this mode a lookup needs the membership of index $i$ and the number $s$ of exceptional indices strictly less than $i$. If $i$ is exceptional its value is $B$. Otherwise its ordinary word is at zero-based word index $r+i-s$ after the mode bit. This layout leaves the requested data accessible once membership and rank are known.

### Exception-set layout

All fields are little-endian fixed-width integers. Put
$$
\gamma=\lceil\log_2(h+1)\rceil,\qquad p=\left\lfloor\frac h\gamma\right\rfloor .
$$
Here $1\le\gamma\le h$ and $p\ge1$. Write $r$ in a $\lambda$-bit prefix and immediately after it write an encoding of the sorted $\lambda$-bit exceptional indices. This encoding is recursive. At its root the input is a sorted list of $a=r$ distinct keys of width $w=\lambda$. Each child uses the suffixes of the keys in a fixed prefix interval, with its key count $a$ and remaining bit width $w$ known to the decoder. A subtree is encoded only for a nonempty list.

For $a>p$, set $\ell=\lceil\log_2 a\rceil$, so $1\le\ell\le w$. Partition the keys by their $\ell$ most significant bits into $2^\ell$ buckets. A table at the start of the node has one entry per bucket in increasing numeric order. Its three fields are the number of keys in strictly earlier buckets, the number of keys in this bucket, and a bit offset relative to the start of the node. Use $\ell+1$ bits for each count and $h_{\rm ptr}=\ell+\gamma+7$ bits for the bit offset. The offset points to that bucket's child encoding after the table. For an empty bucket use offset zero and no child. For a nonempty bucket encode its subtree of $w-\ell$-bit suffixes after the table, concatenating the child encodings in bucket order. The size estimate below ensures that all offsets fit. A singleton child with width zero has an empty encoding and its relative offset may be the end of the node.

For $a\le p$ the node is a leaf of this outer recursion. A singleton stores just its one $w$-bit suffix. When $a\ge2$, store a binary tree of the $a$ suffixes followed by the $a$ suffixes in sorted order. To define the tree, a nonsingleton interval splits at the most significant bit at which its first and last suffixes differ. Its children are the nonempty consecutive intervals with bit zero and bit one at that position. A singleton is one terminal. There are $2a-1$ nodes, numbered in preorder starting with zero. Each node record contains, in order, one terminal bit, an $\omega$-bit split position, two $\iota$-bit child node indices, and an $\iota$-bit suffix rank relative to this leaf. Use
$$
\omega=\lceil\log_2(w+1)\rceil,\qquad \iota=\lceil\log_2(2a+1)\rceil.
$$
The suffix rank is used at terminals. Split positions count from the most significant bit, starting at zero. Every unused field is zero. This binary tree records just the first differing positions and rank order of the keys, so a decoder does not need to access a suffix word at every split.

### Space bound and point lookup

At an internal node of the outer recursion, $a>h/\gamma$ implies $\gamma\le2\ell+2$. For $\gamma\ge4$ this follows from $h\ge2^{\gamma-1}$ and $\log_2\gamma\le\gamma/2$, and the smaller $\gamma$ satisfy it because $\ell\ge1$. So each bucket entry has at most $16\ell$ bits. The node's own table has at most $32a\ell$ bits, since $2^\ell\le2a$. A bottom leaf of width $w$ and count $a\ge2$ has $\omega\le w$ and $\iota\le w+2$, using $a\le2^w$ and $w\ge1$. Each tree node has at most $11w$ bits. Including the suffix list gives at most $23aw$ bits. A singleton fits this estimate even at $w=0$ by its separate rule.

Charge table bits to the keys in that table's node at rate $32\ell$ per key, and bottom leaf bits at rate at most $32w$ per key. On any path the total consumed prefix width plus its remaining suffix width equals the starting width. Thus every subtree of width $w$ and count $a$ occupies at most $32aw$ bits. At an internal node
$$
2^{h_{\rm ptr}}\ge 128a(h+1)>32aw,
$$
so even an offset equal to the end of the node fits. The count prefix and whole exception-set encoding occupy at most $\lambda+32r\lambda\le33rh\le rb$ bits. Remaining metadata-region bits are zero padding. Thus there is room for every ordinary payload in exactly $bk_0+1$ bits, including the mode.

A mode-one reader first obtains $r$ and starts at the root. At an internal node, the current query suffix's first $\ell$ bits select one bucket entry. Add its count of earlier keys to the accumulated rank. If the bucket is empty, return a membership miss with this rank. Otherwise follow the relative pointer and continue with that bucket's count and the remaining suffix bits. With a singleton at the bottom, compare the query suffix with the one stored value. The known shared prefix gives the unique value when the suffix width is zero.

For a bottom leaf of count $a\ge2$, read its entire binary tree into transient memory. Follow the split bits of the query suffix $x$ to a terminal and read the single stored suffix $y$ at that terminal's rank. If $x=y$, membership and local rank are known. Otherwise, let $q$ be the first differing bit between $x$ and $y$. Consider the subtree on the followed path after all splits at positions less than $q$. Its keys share their prefix through position $q$ with $y$. In fact every split is the earliest varying bit in its interval, and the next split cannot be at $q$ because following $x$ there could not reach a key with the other bit at $q$. Sibling subtrees rejected at earlier splits differ from $x$ at a position less than $q$, which places all of their keys on a fixed side of $x$. Therefore the keys of the selected subtree are exactly the keys having the common prefix before bit $q$. If $x$ has zero at $q$, its insertion rank is the minimum rank of this subtree. If it has one at $q$, the rank is one past the maximum. Both extrema are obtained by following left or right children in the already-read binary tree. This proves exact local rank on misses as well as hits. Adding the accumulated counts gives the chunk rank $s$ used to retrieve an ordinary record.

At an outer internal node the reader accesses one entry of at most $16\ell$ bits. The sum of these widths on a path is at most $16\lambda$. At a bottom leaf of count $a\le p$, its tree record size is at most $1+\gamma+3(\gamma+1)=4\gamma+4$, and the whole tree uses at most $16a\gamma\le16h$ bits. Reading one $w$-bit suffix costs at most $h$ additional probes. Counting the mode, $r$, these steps, and at most one $b$-bit ordinary read, every lookup uses at most $1+b+34h$ bit probes. It uses no cached paths across queries, and this bound charges each mode and metadata read.

Each lookup can be implemented in $O(h^2)$ bit operations. Addresses are $O(h)$ bits. Reading all persistent bits in a lookup with $O(h)$ address and indexing work per bit costs $O(h^2)$. Each internal bucket's entry address multiplies an $O(\ell)$-bit index by a field layout width of $O(\ell)$, so its multiplication costs $O(\ell\log_2(h+1))=O(h\ell)$ by binary arithmetic. All relative addresses, chunk bit offsets, ranks and counts require at most $O(h)$ work per step, and there are at most $h$ steps. In the bottom tree each traversed node record has $O(\gamma)$ bits, each indexed operation is charged at most $O(h)$ per bit, and there are at most $O(a)$ traversal steps including the two extremal paths. Local arithmetic for each of these steps costs $O(\gamma^2)$, since the temporary node indices, their field boundaries and bit positions use $O(\gamma)$ bits. The result is $O(a\gamma h)\le O(h^2)$. Reading and returning the canonical representation also fits this bound.

An indexed read first determines the chunk index and local index by splitting
the binary position at bit $h-1$. If its chunk index is $c$, its starting
bit position is $c(bM+1)$, because every preceding chunk is full. The
multiplier $bM+1$ has $O(h)$ bits, so schoolbook arithmetic computes
the starting position with $O(mh)$ bit work. With that base retained
in transient memory, adding a local offset and charging all indexed accesses
costs $O(m)$ bit work per probed bit. The $O(b)$ bits from the chunk
and its $O(h^2)$ local work therefore take $O(mb)$ bit work in total.
This also handles the shorter last chunk, whose length follows from $N$.

## 4. Entire request and view privacy

In setup concatenate the block transforms in the public block order separately
for each server, and encode each ordered vector by Section 3. Server 0
appends the first $t_0=\lceil t/2\rceil$ suffix bits, and server 1 appends
the remaining $t_1=\lfloor t/2\rfloor$ suffix bits. Each suffix segment is
in its input order with no header. The raw input and all setup workspace
are discarded after producing these two states. For $N>0$ their exact
lengths are $bN+\nu+t_0=n-t_1+\nu$ and $bN+\nu+t_1=n-t_0+\nu$.
The aggregate is $2n-t+2\nu$. For $N=0$ set $\nu=0$. The lengths
are $t_0$ and $t_1$ with aggregate $n$.

The client derives the true block, record, and bit from the private index when it is in the record prefix. For that block use the indicated $i_0$; for every other block use the dummy address zero. For a suffix target use zero in every block. Draw the mask for every block independently with exactly $d$ fair bits. For each role concatenate the block queries, with public boundaries. Each role decodes its requested table elements at the corresponding positions in the single stored vector. Its reply concatenates all block replies. Each server always reads its own suffix segment and appends it to its reply. No messages contain an indication of the chosen block or suffix case. Reply lengths and boundaries are public. The client applies (4) for the target block and outputs the requested bit of the result. For a suffix target it computes the role and the position within that role's segment from the index, $bN$ and $t_0$, and outputs that bit from the associated reply. Correctness holds for every database, index and mask.

For fixed $n,DB$ and either role, the entire query has the product uniform distribution on the public sequence of bit cubes: the masks are independent and shifting each by its fixed $\beta(i_0)$ preserves its uniform law. For both roles setup is deterministic and independent of the index. The complete view, including mode-dependent accesses, their addresses and values, all intermediate computations, and all reply bits, is a deterministic function of that role's state, $n$, and its own query. Therefore its distribution is identical for any pair of target indices. For $N=0$ the queries and the view are fixed given the database. The client retains no information between requests and the servers do not communicate online.

## 5. Uniform setup cost

Computing $m,h,M,b,K,N_0,J,v,N,t,t_0,t_1,\nu$ and the public list of block dimensions uses $\operatorname{poly}(m)$ bit operations by integer arithmetic on $O(m)$-bit numbers. When $N_0>0$, the sum for $J$ can use the first $D_0+2$ rows of Pascal's triangle, whose entries take $O(m)$ bits. The input words of length $b$ are read in order and converted to fixed-width $b+1$-bit canonical residues, negated modulo $K$ for role 1 precisely when $Q(x)=1$. The phase can be computed by counting the binary address bits modulo four in $O(m)$ bit operations. For each block, initializing buffers and moving each input word once, including any indexed input or workspace accesses at $O(m)$ bit operations per accessed bit, takes $O(2^d b m)$.

Use $d$ ordinary binary Walsh butterfly passes of additions and subtractions modulo $K$. Both operations take $O(b)$ bit operations using binary add/subtract, comparison with $K$, and one conditional modular correction. The passes can operate on sequential bit streams. For pass $j$, each consecutive group of $2^{j+1}$ records contains two halves of length $2^j$. Copy the first half to a temporary tape and rewind it. Read the first-half tape and the second half of the input in parallel. For each pair $(A,D)$ append $A+D$ to the main output and $A-D$ to another temporary tape. Rewind and append the second temporary tape after finishing that group. The first $2^j$ and last $2^j$ records of the output group are in the correct address order. Resetting temporary heads and changing input/output tapes costs at most an additional constant number of bit traversals of the same lengths. The pass expansion multiplies the signs for the corresponding binary coordinates, yielding exactly $F_0$ and $F_1$ with the respective initialized signs.

A fixed number of work tapes suffices for this procedure. The algorithm reads or writes one bit and moves a head one position at a time. A binary block counter with its head returned to the least significant end after each increment has total $O(2^j)$ bit work over one half, since a carry reaches bit $l$ at most $2^{j-l}$ times there, with an $O(j+1)$ reset also bounded by $O(2^j)$. The counters and delimiters thus cost $O(b2^d)$ per pass, with bit arithmetic and sequential copying included. The sum for all blocks and both roles is $O(bNm)$. This charges all repeated tape scans used by the passes.

Build the chunks in order, reusing one chunk-sized temporary workspace
with local $O(h)$-bit addresses. A sequential scan gives each chunk's
exceptional indices in increasing order and the remaining payloads in
order. A chunk with $r$ exceptions takes $O(rh^2)$ local bit work to
build its rank metadata as follows. For each internal trie node, reserve
its bucket table, then scan the node's interval of the sorted keys.
Only the next $\ell$ bits of its keys are needed. Consecutive key addresses
in the scan use stride $\lambda$. One bucket entry has $O(\ell)$ bits,
and there are at most twice as many buckets as keys. Using local addresses,
each internal node with $a$ keys charges $O(ah\ell)$ bit operations,
including computing prefix counts, allocating the child offsets, filling
the table, and passing child intervals to the routine. The recursion
stores the cursors on a sequential stack. The charged $\ell$ values on
each key's path sum to at most $\lambda$.

At a bottom leaf copy its suffixes in sorted order. Construct the binary
tree by reading the first and last suffix of each subinterval, finding
their first differing bit, and locating its split boundary via binary
search on the sorted suffixes. Each such interval requires $O(h^2)$
bit operations including local addresses. In particular the at most
$O(\log_2(h+1))$ search steps can multiply an $O(h)$-bit index by
the stride $\lambda$, which has $O(\log_2(h+1))$ bits, and add the
result to an offset. Their work is $O(h(\log_2(h+1))^2)=O(h^2)$.
The preorder positions of both children follow from the child counts.
There are at most $2r$ tree records across the bottom leaves.
This gives the claimed $O(rh^2)$ local build bound.

Reading the chunk inputs, appending their completed layouts in order,
and writing the suffix segments cost $O(bNm+nm)$ bit operations even
charging $O(m)$ per indexed bit. Over both roles the sum of the local
build costs is $O(Nh^2)$. If local workspace accesses are charged at
the global address width, their total is still $O(Nmh)$: the internal
table and key scans cost $O(am\ell)$ per node, and the bottom leaf
operations cost $O(mh)$ per key or record. For the latter computation,
global addresses can add an $O(m)$-bit base to the same local offsets
during each binary search step. A chunk adds one mode bit. Processing all
of these bits costs $O(\nu m)$ and $\nu\le N$ for $N>0$.
Since $b=\Theta(h)$ and $bN\le n$, the setup cost is
$$
P(n)=O(\operatorname{poly}(m)+n m)=O(n\log_2 n).
\tag{6}
$$
Only the finished state vectors are persistent.

## 6. Probes, communication and bit work

Let $H=H_2(1/4)$. For each block, Pascal's identity gives
$$
\kappa_d=|W_d|=\sum_{j=0}^{k}\binom{d+1}{j}.
$$
For $k=\lfloor(d+1)/4\rfloor$, the ratio of a term to the next term in this sum is at most $1/3$. Thus $\kappa_d\le(3/2)\binom{d+1}{k}$. For $d+1\ge8$, the fraction $\alpha=k/(d+1)$ is in $[1/8,1/4]$. Stirling's bounds give
$$
\binom{d+1}{k}
 = \Theta\!\left(\frac{2^{(d+1)H_2(\alpha)}}{\sqrt{(d+1)\alpha(1-\alpha)}}\right)
 = \Theta\!\left(\frac{2^{H(d+1)}}{\sqrt{d+1}}\right).
\tag{7}
$$
For the last step, $\alpha$ differs from $1/4$ by at most $1/(d+1)$. On $[1/8,1/4]$ the derivative of $H_2$ is bounded above by $\log_2 7$, so $(d+1)(H-H_2(\alpha))$ is bounded. The factor $\alpha(1-\alpha)$ is bounded above and below by positive constants. The same two-sided estimate for the finitely many smaller $d$ follows by adjusting the absolute constants. Since $\kappa_d$ is between one and $3/2$ times its last term, this is also its two-sided order.

For sufficiently large $n$, $N_0=\Theta(n/b)$ and $D_0+1=\Theta(\log_2 n)$. Hence $J=\kappa_{D_0}=\Theta(n^H b^{-H} m^{-1/2})$. This is $o(n)$
and grows faster than $b$, so $v=J$ eventually and $v\le t<v+b$ gives
$t=\Theta(J)$. Consequently $N=\Theta(n/b)$, with
$D_0-1\le\lfloor\log_2N\rfloor\le D_0$ eventually because $N/N_0$
tends to one. As $h=\Theta((\log_2 m)^2)=o(m)$ and $M=2^{h-1}$,
the mode count is $\nu=\Theta(n/(bM))=n^{1-o(1)}$.
It dominates $t$. Each state's length is therefore
$n+\Theta(n/(bM))$ eventually. For every fixed $j>0$ this excess is
$o(n/m^j)$, since $h/\log_2 m$ tends to infinity.

If $N>0$, write $D=\lfloor\log_2 N\rfloor$. There is at most one block at each dimension. For dimensions $d\ge D/2$ the sum of (7) is $O(2^{HD}/\sqrt{D+1})$ by a geometric series and the lower bound $\sqrt{d+1}\ge\sqrt{(D+1)/2}$. For $d<D/2$ the bound without the denominator gives $O(2^{HD/2})$, which is also $O(2^{HD}/\sqrt{D+1})$. Hence the total $Z$ of the $\kappa_d$ satisfies $Z=O(N^H/\sqrt{\log_2(N+1)})$. Use $Z=0$ if $N=0$.

The chunk lookup bound and the unconditional suffix reads give the worst-case bound $2Z(1+b+34h)+t$ on the total data-memory probes when $N>0$. The exact total communication is $2\sum_{\mathrm{blocks}}d+2(b+1)Z+t$ in bits. This includes both queries, both encoded lists of canonical ring elements and the suffix. For $N=0$ both quantities equal $n$.

To enumerate $W_d$, use fixed-weight increasing numeric combination
lists, taking all weights in their specified order. For fixed weight begin
with the lowest bits set. To move to its successor, take the lowest one
with a zero immediately above, move that one up, and put the other ones
below it in the lowest positions. The scan costs $O(d)$ per output.
Dimension zero uses one empty vector. The algorithm detects the terminal
weight pattern by a scan of the same cost. Queries and replies parse by
the public counts. For each list entry the server translates the frequency
and computes the array position in $O(m)$ bit operations. Chunk lookup
and writing its $b+1$-bit answer cost $O(mb)$ including addressing.
Suffix reads and reply formation cost $O(tm)$ including addressing.
Generating public dimensions, offsets, and counts adds a fixed polynomial
in $m$. Thus server work is $O(\operatorname{poly}(m)+Zmb+tm)$.

The client can compute all coefficients in a fixed polynomial in $m$ bit
operations. A Pascal table up to $\max\{d,4k\}$ computes the required
integer binomial coefficients with $O(m)$-bit values. Forward differences
and back substitution use a polynomial number of integer and ring
operations. Diagonal inverses are powers of the known inverse of two.
For every used character in (4), the client computes the signs in
$O(m)$ bit operations, reads the answer representation in $O(mb)$ bit
operations, and uses arithmetic with $O(b)$-bit values. Schoolbook ring
arithmetic costs $O(b^2)$ per multiplication and modular reduction,
which is $O(mb)$ since $b=O(m)$. Generating masks, parsing the two replies,
and returning the desired bit cost $O(\operatorname{poly}(m)+Zmb+tm)$
including the suffix.

For sufficiently large $n$, $Z=\Theta(J)$ since the largest encoded
block has dimension between $D_0-1$ and $D_0$. The $t$ raw probes and
communication bits have lower order than $bJ$, and the $O(tm)$ suffix
work has lower order than $mbJ$. Substituting $b=\Theta((\log_2
\log_2 n)^2)$ and $m=\Theta(\log_2 n)$ gives the joint direct bounds.
$$
\begin{array}{c|l}
T & O(n^H(\log_2 n)^{-1/2}(\log_2\log_2 n)^{2(1-H)})\\
S & n+\Theta(n/(bM))\quad\text{per server for sufficiently large }n\\
C & O(n^H(\log_2 n)^{-1/2}(\log_2\log_2 n)^{2(1-H)})\\
P & O(n\log_2 n)\\
U & O(n^H(\log_2 n)^{1/2}(\log_2\log_2 n)^{2(1-H)})\\
L & O(n^H(\log_2 n)^{1/2}(\log_2\log_2 n)^{2(1-H)})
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
The series comes from integrating $2\sum_{j\ge0}t^{2j}$ from zero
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
| $S$ | $n$ | $1$ |
| $C$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $P$ | $n\log_2 n$ | $1$ |
| $U$ | $n^a(\log_2 n)^{-127}$ | $a$ |
| $L$ | $n^a(\log_2 n)^{-127}$ | $a$ |

The negative logarithmic powers in the rational envelopes follow solely from the strict exponent margin. Equation (8) gives the more direct estimates at $H$. The displayed envelopes satisfy all joint budgets because $a<9/10$ by the given ratio, and the storage and setup bounds have the stated linear growth indices. The probe bound grows with $n$ and we claim no constant-probe milestone.
