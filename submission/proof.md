# Direct full-cube PIR with a recoded raw suffix

This uniform two-server PIR keeps the universal $n-1$
persistent-bit cap per role. It refines the main decoder and can
recode a fixed fraction of the preceding direct layout's raw
suffix via an independently masked indexed PIR in the same round.
The final actual worst-case probes and communication are at most
their preceding values pointwise, and at most $1-1/160$ times
those values at all sufficiently large sizes. The exact per-size
state lengths can differ at the common cap.

Let $H=H_2(1/4)$. The joint direct probe order is
$\Theta(n^H(\log_2 n)^{1/2-H})$, the same order as the saving
below $n$ bits per role. Setup uses $O(n\log_2 n)$ deterministic
bit work. The leading polynomial growth index is unchanged.

Sections 1 through 10 below specify the inherited protocols and
their bounds. Apply them with their stated original counts and
selection rules, then apply the final refinements proved in
[refinement.md](refinement.md). Section 11 gives the exact
declared envelopes for the resulting protocol. Reconstruction
uses Henzinger and Ragavan's full-cube weight-plus-parity cone
geometry. [Finite-difference paper](https://eprint.iacr.org/2025/2008) · [Modular-forms paper, Sections 6 and 9.2](https://arxiv.org/html/2611.11859v1)

## 1. Records and public parameters

Use zero-based bit positions $0,\ldots,n-1$, converting the input index by subtracting one. Set
$$
m=\lceil\log_2 n\rceil,\qquad b=40m+8,\qquad B=2^b,\qquad K=B+1,
\qquad N_0=\lfloor n/b\rfloor.
$$
For $d\ge0$ let $\kappa_d=\sum_{j=0}^{\lfloor(d+1)/4\rfloor}\binom{d+1}{j}$. If $N_0>0$, let $D_0=\lfloor\log_2 N_0\rfloor$ and let
$$
M=2(1+b+34m)\sum_{d=0}^{D_0}\kappa_d .
$$
If $N_0=0$, set $M=0$. Reserve $v=\min\{n,\max\{4,M\}\}$ bits. Put $N=\lfloor(n-v)/b\rfloor$ and $t=n-bN$, so $\min\{4,n\}\le v\le t<v+b$. These integers depend only on $n$.

The first $bN$ bits form $N$ consecutive $b$-bit records, each a little-endian integer in $[0,B)$. The final $t$ bits make up a raw suffix. Use the ring $R=\mathbb Z/K\mathbb Z$, with canonical representatives $0,\ldots,B$. Arithmetic in $R$ uses integer arithmetic and reduction modulo $K$. In particular $2$ has inverse $(K+1)/2$. All parameter, record, and block indices take $O(m)$ bits, and a canonical ring element takes $b+1$ bits.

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

## 3. Encoding the ring array with logarithmic-probe lookups

For $N>0$, let $\lambda=\lceil\log_2(N+1)\rceil\le m$. An exceptional index is one whose canonical ring value is $B$. Let $r$ count the exceptional indices. The $bN+1$ bits consist of a mode bit and $N$ words of $b$ bits. When $r=0$ the mode is zero and the ring elements are stored as ordinary words in place. When $r>0$ the mode is one. The first $rb$ bits after the mode encode the set of exceptional indices and zero padding. The remaining $b(N-r)$ bits store the ordinary words in their original relative order. In this mode a lookup needs the membership of index $i$ and the number $s$ of exceptional indices strictly less than $i$. If $i$ is exceptional its value is $B$. Otherwise its ordinary word is at zero-based word index $r+i-s$ after the mode bit. This layout leaves the requested data accessible once membership and rank are known.

### Exception-set layout

All fields are little-endian fixed-width integers. Put
$$
\gamma=\lceil\log_2(m+1)\rceil,\qquad p=\left\lfloor\frac m\gamma\right\rfloor .
$$
Here $1\le\gamma\le m$ and $p\ge1$. Write $r$ in a $\lambda$-bit prefix and immediately after it write an encoding of the sorted $\lambda$-bit exceptional indices. This encoding is recursive. At its root the input is a sorted list of $a=r$ distinct keys of width $w=\lambda$. Each child uses the suffixes of the keys in a fixed prefix interval, with its key count $a$ and remaining bit width $w$ known to the decoder. A subtree is encoded only for a nonempty list.

For $a>p$, set $\ell=\lceil\log_2 a\rceil$, so $1\le\ell\le w$. Partition the keys by their $\ell$ most significant bits into $2^\ell$ buckets. A table at the start of the node has one entry per bucket in increasing numeric order. Its three fields are the number of keys in strictly earlier buckets, the number of keys in this bucket, and a bit offset relative to the start of the node. Use $\ell+1$ bits for each count and $h=\ell+\gamma+7$ bits for the bit offset. The offset points to that bucket's child encoding after the table. For an empty bucket use offset zero and no child. For a nonempty bucket encode its subtree of $w-\ell$-bit suffixes after the table, concatenating the child encodings in bucket order. The size estimate below ensures that all offsets fit. A singleton child with width zero has an empty encoding and its relative offset may be the end of the node.

For $a\le p$ the node is a leaf of this outer recursion. A singleton stores just its one $w$-bit suffix. When $a\ge2$, store a binary tree of the $a$ suffixes followed by the $a$ suffixes in sorted order. To define the tree, a nonsingleton interval splits at the most significant bit at which its first and last suffixes differ. Its children are the nonempty consecutive intervals with bit zero and bit one at that position. A singleton is one terminal. There are $2a-1$ nodes, numbered in preorder starting with zero. Each node record contains, in order, one terminal bit, an $\omega$-bit split position, two $\iota$-bit child node indices, and an $\iota$-bit suffix rank relative to this leaf. Use
$$
\omega=\lceil\log_2(w+1)\rceil,\qquad \iota=\lceil\log_2(2a+1)\rceil.
$$
The suffix rank is used at terminals. Split positions count from the most significant bit, starting at zero. Every unused field is zero. This binary tree records just the first differing positions and rank order of the keys, so a decoder does not need to access a suffix word at every split.

### Space bound and point lookup

At an internal node of the outer recursion, $a>m/\gamma$ implies $\gamma\le2\ell+2$. For $\gamma\ge4$ this follows from $m\ge2^{\gamma-1}$ and $\log_2\gamma\le\gamma/2$, and the smaller $\gamma$ satisfy it because $\ell\ge1$. So each bucket entry has at most $16\ell$ bits. The node's own table has at most $32a\ell$ bits, since $2^\ell\le2a$. A bottom leaf of width $w$ and count $a\ge2$ has $\omega\le w$ and $\iota\le w+2$, using $a\le2^w$ and $w\ge1$. Each tree node has at most $11w$ bits. Including the suffix list gives at most $23aw$ bits. A singleton fits this estimate even at $w=0$ by its separate rule.

Charge table bits to the keys in that table's node at rate $32\ell$ per key, and bottom leaf bits at rate at most $32w$ per key. On any path the total consumed prefix width plus its remaining suffix width equals the starting width. Thus every subtree of width $w$ and count $a$ occupies at most $32aw$ bits. At an internal node
$$
2^h\ge 128a(m+1)>32aw,
$$
so even an offset equal to the end of the node fits. The count prefix and whole exception-set encoding occupy at most $\lambda+32r\lambda\le33rm\le rb$ bits. Remaining metadata-region bits are zero padding. Thus there is room for every ordinary payload in exactly $bN+1$ bits, including the mode.

A mode-one reader first obtains $r$ and starts at the root. At an internal node, the current query suffix's first $\ell$ bits select one bucket entry. Add its count of earlier keys to the accumulated rank. If the bucket is empty, return a membership miss with this rank. Otherwise follow the relative pointer and continue with that bucket's count and the remaining suffix bits. With a singleton at the bottom, compare the query suffix with the one stored value. The known shared prefix gives the unique value when the suffix width is zero.

For a bottom leaf of count $a\ge2$, read its entire binary tree into transient memory. Follow the split bits of the query suffix $x$ to a terminal and read the single stored suffix $y$ at that terminal's rank. If $x=y$, membership and local rank are known. Otherwise, let $q$ be the first differing bit between $x$ and $y$. Consider the subtree on the followed path after all splits at positions less than $q$. Its keys share their prefix through position $q$ with $y$. In fact every split is the earliest varying bit in its interval, and the next split cannot be at $q$ because following $x$ there could not reach a key with the other bit at $q$. Sibling subtrees rejected at earlier splits differ from $x$ at a position less than $q$, which places all of their keys on a fixed side of $x$. Therefore the keys of the selected subtree are exactly the keys having the common prefix before bit $q$. If $x$ has zero at $q$, its insertion rank is the minimum rank of this subtree. If it has one at $q$, the rank is one past the maximum. Both extrema are obtained by following left or right children in the already-read binary tree. This proves exact local rank on misses as well as hits. Adding the accumulated counts gives the global rank $s$ used to retrieve an ordinary record.

At an outer internal node the reader accesses one entry of at most $16\ell$ bits. The sum of these widths on a path is at most $16\lambda$. At a bottom leaf of count $a\le p$, its tree record size is at most $1+\gamma+3(\gamma+1)=4\gamma+4$, and the whole tree uses at most $16a\gamma\le16m$ bits. Reading one $w$-bit suffix costs at most $m$ additional probes. Counting the mode, $r$, these steps, and at most one $b$-bit ordinary read, every lookup uses at most $1+b+34m$ bit probes. It uses no cached paths across queries, and this bound charges each mode and metadata read.

Each lookup can be implemented in $O(m^2)$ bit operations. Addresses are $O(m)$ bits. Reading all persistent bits in a lookup with $O(m)$ address and indexing work per bit costs $O(m^2)$. Each internal bucket's entry address multiplies an $O(\ell)$-bit index by a field layout width of $O(\ell)$, so its multiplication costs $O(\ell\log_2(m+1))=O(m\ell)$ by binary arithmetic. All relative addresses, global bit offsets, ranks and counts require at most $O(m)$ work per step, and there are at most $m$ steps. In the bottom tree each traversed node record has $O(\gamma)$ bits, each indexed operation is charged at most $O(m)$ per bit, and there are at most $O(a)$ traversal steps including the two extremal paths. Local arithmetic for each of these steps costs $O(\gamma^2)$, since the temporary node indices, their field boundaries and bit positions use $O(\gamma)$ bits. The result is $O(a\gamma m)\le O(m^2)$. Reading and returning the canonical representation also fits this bound.

## 4. Entire request and view privacy

In setup concatenate the block transforms in the public block order separately for each server, and encode each ordered vector by Section 3. Server 0 appends the first $t_0=\lceil t/2\rceil$ suffix bits, and server 1 appends the remaining $t_1=\lfloor t/2\rfloor$ suffix bits. Each suffix segment is in its input order, with no header. The raw input and all setup workspace are discarded after producing these two states. For $N>0$, the exact state lengths are $bN+1+t_0=n-t_1+1$ and $bN+1+t_1=n-t_0+1$. If $N>0$, then $n\ge4$ and $t_0,t_1\ge2$, so each state length is at most $n-1$. The aggregate is $2n-t+2\le2n-2$. For $N=0$, the lengths are $t_0$ and $t_1$, with aggregate $n$. Since $n\ge2$, each length is at most $n-1$ in this case as well.

The client derives the true block, record, and bit from the private index when it is in the record prefix. For that block use the indicated $i_0$; for every other block use the dummy address zero. For a suffix target use zero in every block. Draw the mask for every block independently with exactly $d$ fair bits. For each role concatenate the block queries, with public boundaries. Each role decodes its requested table elements at the corresponding positions in the single stored vector. Its reply concatenates all block replies. Each server always reads its own suffix segment and appends it to its reply. No messages contain an indication of the chosen block or suffix case. Reply lengths and boundaries are public. The client applies (4) for the target block and outputs the requested bit of the result. For a suffix target it computes the role and the position within that role's segment from the index, $bN$ and $t_0$, and outputs that bit from the associated reply. Correctness holds for every database, index and mask.

For fixed $n,DB$ and either role, the entire query has the product uniform distribution on the public sequence of bit cubes: the masks are independent and shifting each by its fixed $\beta(i_0)$ preserves its uniform law. For both roles setup is deterministic and independent of the index. The complete view, including mode-dependent accesses, their addresses and values, all intermediate computations, and all reply bits, is a deterministic function of that role's state, $n$, and its own query. Therefore its distribution is identical for any pair of target indices. For $N=0$ the queries and the view are fixed given the database. The client retains no information between requests and the servers do not communicate online.

## 5. Uniform setup cost

Computing $m,b,K,N_0,M,v,N,t,t_0,t_1$ and the public list of block dimensions uses $\operatorname{poly}(m)$ bit operations by integer arithmetic on $O(m)$-bit numbers. When $N_0>0$, the sum for $M$ can use the first $D_0+2$ rows of Pascal's triangle, whose entries take $O(m)$ bits. The input words of length $b$ are read in order and converted to fixed-width $b+1$-bit canonical residues, negated modulo $K$ for role 1 precisely when $Q(x)=1$. The phase can be computed by counting the binary address bits modulo four in $O(m)$ bit operations. For each block, initializing buffers and moving each input word once, including any indexed input or workspace accesses at $O(m)$ bit operations per accessed bit, takes $O(2^d b m)$.

Use $d$ ordinary binary Walsh butterfly passes of additions and subtractions modulo $K$. Both operations take $O(b)$ bit operations using binary add/subtract, comparison with $K$, and one conditional modular correction. The passes can operate on sequential bit streams. For pass $j$, each consecutive group of $2^{j+1}$ records contains two halves of length $2^j$. Copy the first half to a temporary tape and rewind it. Read the first-half tape and the second half of the input in parallel. For each pair $(A,D)$ append $A+D$ to the main output and $A-D$ to another temporary tape. Rewind and append the second temporary tape after finishing that group. The first $2^j$ and last $2^j$ records of the output group are in the correct address order. Resetting temporary heads and changing input/output tapes costs at most an additional constant number of bit traversals of the same lengths. The pass expansion multiplies the signs for the corresponding binary coordinates, yielding exactly $F_0$ and $F_1$ with the respective initialized signs.

A fixed number of work tapes suffices for this procedure. The algorithm reads or writes one bit and moves a head one position at a time. A binary block counter with its head returned to the least significant end after each increment has total $O(2^j)$ bit work over one half, since a carry reaches bit $l$ at most $2^{j-l}$ times there, with an $O(j+1)$ reset also bounded by $O(2^j)$. The counters and delimiters thus cost $O(b2^d)$ per pass, with bit arithmetic and sequential copying included. The sum for all blocks and both roles is $O(bNm)$. This charges all repeated tape scans used by the passes.

To build the mode-one exception encoding, first scan the canonical transform tuple to count exceptional entries, collect their increasing indices, and copy ordinary words in order. Allocate the $rb$-bit metadata region. Encode the outer recursion in preorder. At an internal node reserve its bucket table and scan the node's interval in the sorted workspace list. For each key read just its next $\ell$ bits at the relevant positions. Since the keys are sorted by their numeric values, the groups of equal prefixes are consecutive. Consecutive key positions in this scan are maintained by an address counter with stride $\lambda$. The read and counter operations cost $O(m\ell)$ per key. In increasing bucket order, form the prefix counts and append each nonempty child; its relative offset comes from subtracting the node start address from the current end address of the encoding before writing that child. This can reserve the table, then fill each count and pointer once. All boundary values, accumulated counts and offsets use $O(m)$ bits. Processing a bucket, including writing its $O(\ell)$-bit table entry and computing its table address by fixed-width arithmetic, costs $O(m\ell)$ bit operations. Save the scan and allocation cursors during recursive calls on a stack with sequential push and pop, each costing $O(m)$ bits of work per saved frame. An internal node with $a$ keys and $2^\ell$ buckets thus has at most $O(a m\ell)$ work in addition to its children's work. Charging this along key paths with consumed widths totaling at most $\lambda$ gives $O(rm^2)$ work across all internal nodes.

For each bottom leaf copy its suffixes in order into the specified contiguous suffix region, at $O(m^2)$ work per key including addressed workspace access. Construct its binary tree on sorted subintervals. At an internal binary-tree node, reading the first and last suffixes and identifying the first differing position costs $O(m^2)$ bit operations. A binary search on their interval finds the split boundary by reading the indicated bit at each midpoint address. Computing a key address multiplies an $O(m)$-bit index by the $O(\log_2(m+1))$-bit stride $\lambda$ and adds an $O(m)$-bit offset. The $O(\log_2(m+1))$ search steps therefore use $O(m(\log_2(m+1))^2)=O(m^2)$ bit operations. Child preorder positions are computable from the counts because a child with $c$ keys has $2c-1$ tree records. Generating and storing a record fits in $O(m^2)$ work including addressing. The total number of these records over all bottom leaves is at most $2r$, so this stage costs $O(rm^2)$. The memory for the sorted workspace list, the sequential recursion stack, and each transient buffer is available only during setup.

Finally write the ordinary payloads at their packed positions, the mode and count, and the padding after the last metadata bit. The scan, copying ordinary words, and writing the persistent states including the suffix take $O(bNm+nm)$ bit operations in total even charging $O(m)$ per indexed bit. The total exception-set cost $O(rm^2)$ per role fits within this bound because $r\le N$ and $b=\Theta(m)$. In the mode-zero case there is no exception-set construction. The complete setup uses transient workspace only in addition to the final encodings. The total setup work is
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
For $k=\lfloor(d+1)/4\rfloor$, the ratio of a term to the next term in this sum is at most $1/3$. Thus $\kappa_d\le(3/2)\binom{d+1}{k}$. For $d+1\ge8$, the fraction $\alpha=k/(d+1)$ is in $[1/8,1/4]$. Stirling's bounds give
$$
\binom{d+1}{k}
 = \Theta\!\left(\frac{2^{(d+1)H_2(\alpha)}}{\sqrt{(d+1)\alpha(1-\alpha)}}\right)
 = \Theta\!\left(\frac{2^{H(d+1)}}{\sqrt{d+1}}\right).
\tag{7}
$$
For the last step, $\alpha$ differs from $1/4$ by at most $1/(d+1)$. On $[1/8,1/4]$ the derivative of $H_2$ is bounded above by $\log_2 7$, so $(d+1)(H-H_2(\alpha))$ is bounded. The factor $\alpha(1-\alpha)$ is bounded above and below by positive constants. The same two-sided estimate for the finitely many smaller $d$ follows by adjusting the absolute constants. Since $\kappa_d$ is between one and $3/2$ times its last term, this is also its two-sided order.

If $N>0$, write $D=\lfloor\log_2 N\rfloor$. There is at most one block at each dimension. For dimensions $d\ge D/2$ the sum of (7) is $O(2^{HD}/\sqrt{D+1})$ by a geometric series and the lower bound $\sqrt{d+1}\ge\sqrt{(D+1)/2}$. For $d<D/2$ the bound without the denominator gives $O(2^{HD/2})$, which is also $O(2^{HD}/\sqrt{D+1})$. Hence the total $Z$ of the $\kappa_d$ satisfies $Z=O(N^H/\sqrt{\log_2(N+1)})$. Use $Z=0$ if $N=0$.

Let $T_*(n)$ denote the maximum actual total probe count. When $N>0$, the bound of Section 3 and the unconditional suffix reads give $t\le T_*(n)\le2Z(1+b+34m)+t$. The coded dimensions are among $0,\ldots,D_0$, so $2Z(1+b+34m)\le M$. Since $N>0$ implies $v<n$, one has $M\le v\le t$ and hence $T_*(n)\le2t$. The exact total communication is $2\sum_{\mathrm{blocks}}d+2(b+1)Z+t$ in bits. This includes both queries, both encoded lists of canonical ring elements and the suffix. For $N=0$, probes and communication both equal $t=n$. Consequently $t\le T_*(n)\le2t$ for every $n\ge2$.

To enumerate $W_d$, use fixed-weight increasing numeric combination lists, taking all weights in their specified order. For fixed weight begin with the lowest bits set. To move to its successor, take the lowest one with a zero immediately above, move that one up and put the other ones below it in the lowest positions. Scan at most $O(d)$ positions per output, and use one empty vector for $d=0$. The algorithm detects the terminal weight pattern by a scan of the same cost. Queries and replies parse by the public counts. For each list entry the server forms the translated address and block offset with $O(m^2)$ bit work and performs the lookup with $O(m^2)$ work as in Section 3. It writes the fixed-width answer with at most $O(m^2)$ bit operations including addressing. The suffix cost including addressing is $O(tm)$. Generating the public dimensions, offsets and list counts adds a fixed polynomial in $m$. Total server work is $O(\operatorname{poly}(m)+Zm^2+tm)$, including the suffix.

The client can compute all coefficients in a fixed polynomial in $m$ bit operations. A Pascal table up to $\max\{d,4k\}$ computes the required integer binomial coefficients with $O(m)$-bit values. Forward differences and back substitution use $O(\operatorname{poly}(m))$ integer and ring operations, where a multiplication and reduction of $O(m)$-bit values cost $O(m^2)$ bit operations by schoolbook arithmetic. Diagonal inverses are powers of the known inverse of two. Equation (2) gives the needed weight coefficients with a polynomial number of operations in the same representation. The number of blocks is at most $m+1$. For every used character in (4), the client forms the required signs by $O(m)$-bit scans and multiplies and accumulates residues in $O(m^2)$ bit operations. Reading an answer word with indexed buffer access also costs at most $O(m^2)$ bit operations. Generating the masks and addresses, reading and parsing the replies, and returning the requested bit cost $O(\operatorname{poly}(m)+Zm^2+tm)$ in total.

For sufficiently large $n$, $N_0=\Theta(n/b)$ and $D_0+1=\Theta(\log_2 n)$. Applying the geometric sum estimate above through $D_0$, including its largest-dimension term for the lower bound, gives
$$
M=\Theta(b\kappa_{D_0})=\Theta(n^H(\log_2 n)^{1/2-H}).
$$
Thus $M=o(n)$ and $M/b$ diverges, so $v=M$ eventually and $v\le t<v+b$ gives $t=\Theta(M)$. Consequently $N/N_0$ tends to one. The coded work bounds use $Z=O(M/b)$, which holds directly from the definition of $M$ and the at-most-once coded dimensions. The suffix contributes $O(M)$ probes and communication and $O(Mm)$ work. The exact lengths from Section 4 then give $S(n)=n-\Theta(M)$ and aggregate state $2n-\Theta(M)$. The estimates hold jointly as follows.
$$
\begin{array}{c|l}
T_* & \Theta(n^H(\log_2 n)^{1/2-H})\\
S & \text{at most }n-1\text{ bits per server}\\
C & O(n^H(\log_2 n)^{1/2-H})\\
P & O(n\log_2 n)\\
U & O(n^H(\log_2 n)^{3/2-H})\\
L & O(n^H(\log_2 n)^{3/2-H})
\end{array}
\tag{8}
$$
Here $L$ denotes client computation as in the rules. In the estimates involving $n^H$, any fixed polynomial in $m$ is absorbed by the displayed bound as $n$ grows.

## 7. Storage savings versus actual probes

Consider a protocol under the stated model with publicly fixed lengths $s_0,s_1$ of the two persistent states at size $n$. Assume bounded work on each execution branch and database-independent random bit tapes, with a fresh client tape independent of the preprocessing and online server tapes. Write $T_*$ for its worst-case total data-memory probes. Then
$$
s_0+s_1+T_*\ \ge\ 2n,
\qquad \max(s_0,s_1)\ \ge\ n-T_*/2.
$$

To prove this, fix one query pair $(q_0,q_1)$ produced by a client branch on any designated target. Perfect privacy of the query marginal gives, for each role $j$ and each target $i$, a client branch producing $q_j$ for role $j$. Select one such branch for each $(j,i)$, retaining its other query and client reconstruction state. Make all these choices independently of the database. Fix the preprocessing and online server tapes used in the following replays. To see that the tapes can be fixed, use common random tapes across a finite collection of hypothetical executions on all databases, the designated branch and the selected client branches. Each selected branch specifies a finite consumed prefix of the fair client tape, with positive probability under the original client randomness. Perfect correctness holds with probability one on each of the finitely many replays, so there are tapes on which all reconstructions are correct. Use the same online tape for each server across the replays.

Let $X$ be a uniform database. For role $j$ let $B_j$ be the bit string of data-memory read outcomes on $q_j$, using the fixed tapes and its state on $X$. The read string determines its reply. The fixed public state length, query and tapes initialize the online algorithm, and each successive outcome determines what happens up to the next read or termination. Writes, if any, are computed from the same history. The possible read strings are prefix-free because termination after a sequence of outcomes is determined by that sequence. For a prefix-free random string $B$, Kraft's inequality and nonnegativity of relative entropy give $H(B)\le\mathbb E|B|$: normalize the masses $2^{-|b|}$ by their sum at most one and expand the relative entropy against that distribution. Entropies here are in bits.

Given $B_j$ and the other role's full state, reconstruct every bit of $X$. Replay role $j$'s reply once and the other role's answer on the chosen other query for each $i$, each time starting with its original state. Apply the chosen client reconstruction for that $i$. Thus $n\le s_{1-j}+\mathbb E|B_j|$. The two read strings correspond to the same co-occurring pair of queries on every database. The sum of their lengths is therefore at most $T_*$ on every database, even when writes are counted. Adding the inequalities proves the claims.

In the indexed protocol, the lengths are fixed from $n$. For $N>0$ the maximum length is $n-\lfloor t/2\rfloor+1$, so $n-S(n)\ge T_*(n)/4-3/2$. For $N=0$ the maximum length is $\lceil n/2\rceil$ and the same inequality holds. Thus the scheme's savings below $n$ have order $T_*(n)$, and the general fixed-length bound limits the savings to $T_*(n)/2$.

## 8. Shifted chunks and residual records at the near-copy cap

Compute the public indexed full-cube plan from Sections 1 through
6. Use it as a fallback, including its raw branch. This section
gives a second option for a coded plan. All tests and choices
depend only on $n$.

### Layout and exact comparison

Use $\alpha=7$ and, when $b\ge 2^{\alpha+1}$, set
$$
w=\left\lfloor\frac{b-2^\alpha}{2^\alpha}\right\rfloor,\qquad
\rho=b-2^\alpha w.
$$
Then $w\ge1$ and $2^\alpha\le\rho<2^{\alpha+1}$.
Split every indexed $b$-bit record into its first $2^\alpha w$
bits and its final $\rho$ bits. In each old block of dimension
$d$, concatenate the first parts in record order, divide them
into $w$-bit words, and use the entire cube of dimension
$d'=d+\alpha$ for them. The $n_{\rm r}=\rho N$ final bits of
the indexed records, concatenated in original order, form a
separate residual database. Encode that database exactly by
the protocol in Sections 1 through 6 at size $n_{\rm r}$.
Its parameters are computed anew at that size. The original
raw suffix and its public per-role split $t_j$ are retained.

In a main block use the ring $\mathbb Z/(2^w+1)\mathbb Z$.
Use the two full-cube transforms of Section 2 with the
new width and dimension. Put
$$
\lambda_d=\min(w-1,d'),\qquad M_d=2^{\lambda_d}.
$$
In each role split the $2^{d'}$ transformed entries of this
block into chunks of length $M_d$. In every chunk choose
the least $a$ in $0,\ldots,M_d$ that is absent, which exists
because these are $M_d+1$ different residues and there are
only $M_d$ entries. Store a header with the $w+1$-bit canonical
representation of $\sigma=(2^w-a)\bmod (2^w+1)$, then all
the in-place $w$-bit payload words after translation by
$\sigma$. The only residue outside the $w$-bit range,
$2^w$, has preimage $a$ and does not occur. The state also has
that role's entire residual state and its original raw
suffix interval. If the main block array is first, then
the residual state, then the original suffix, all boundaries
follow from the public counts. With
$$
G=(w+1)\sum_{\rm old\ blocks}2^{d'}/M_d,
$$
the exact persistent length in role $j$ is
$$
s_{{\rm new},j}=2^\alpha wN+G+s_{{\rm r},j}+t_j.
\tag{9}
$$
The aggregate state is the sum for $j=0,1$.

For a nonnegative integer $a$ put
$K(a,k)=\sum_{i=0}^{\min(a,k)}\binom ai$ for $k\ge0$,
with $K(a,k)=0$ for $k<0$. For the main blocks put
$$
k_d'=\lfloor(d'+1)/4\rfloor,\qquad
Z'=\sum_{\rm old\ blocks} K(d'+1,k_d'),\qquad
J'=\sum_{\rm old\ blocks}
   \left(K(d'-\lambda_d,k_d')+K(d'-\lambda_d,k_d'-1)\right).
$$
The main coded probes are exactly $2wZ'+2(w+1)J'$.
Let $\widehat T_{\rm r}$ be the public residual upper probe
count from Section 6, including its own raw suffix, and
let $C_{\rm r}$ be its communication. The combined public
upper probe count and exact communication are
$$
\widehat T_{\rm new}=2wZ'+2(w+1)J'+\widehat T_{\rm r}+t,\qquad
C_{\rm new}=2\sum_{\rm old\ blocks}d'+2(w+1)Z'+C_{\rm r}+t .
\tag{10}
$$
Write $C_{\rm idx}$ for the indexed plan's exact communication
and $T_{\rm idx}$ for its actual worst-case total probes.
In the all-zero database the indexed transform has only
ordinary payloads and reads one mode bit and $b$ payload bits
per offset. Thus $T_{\rm idx}\ge 2(b+1)Z+t$ for a coded plan.
Use the new option only if its two state lengths are at
most their indexed counterparts, $C_{\rm new}\le C_{\rm idx}$,
and $\widehat T_{\rm new}<2(b+1)Z+t$. Otherwise use the indexed
plan. This preserves the exact $n-1$ state cap and the
indexed actual probe and communication bounds pointwise.

### Shift access, target routing, and bit work

A block uses the offset set (3) at dimension $d'$. The first
part uses offsets $u=v$ for all $v$ of weight at most $k_d'$. The
second uses $u=v+\mathbf1$ for all $v$ of weight at most $k_d'-1$.
In each part, fix the prefix of $v$ of length $d'-\lambda_d$
before enumerating its admissible suffixes. Both prefix and
suffix are listed by increasing weight then numeric order.
For each such nonempty run, the upper prefix of the transformed
address, local query plus $u$, is fixed. Read the entire shift
once for the run and the $w$ payload bits for each offset.
Subtract the shift and reply with the original $w+1$-bit
canonical coefficient. If two runs visit the same chunk,
both shifts are read and charged. Pascal's identity gives
the two ball sizes summing to $K(d'+1,k_d')$ per block, and
the number of runs in the two parts is the corresponding
summand of $J'$. This gives (10) after adding the residual
and original raw replies.

The client maps its original target using the old block and
record position and the bit's offset in that record. Within
a main part, its offset and the original record's rank give an
index in the larger block. Within a residual part, its offset
and the original record's global rank give an index in the
residual database. The original raw indices retain their
position relative to the raw split. Draw independent fresh
uniform masks for all main and residual blocks, using the
translated mask of Section 2 for the true target in its
component and fixed dummy labels elsewhere. If every residual
block is inactive, use its fixed first valid index as the
dummy target for that component. Each role receives the same
product-uniform distribution on the public list of masks
for all targets. Preprocessing is deterministic and
all accessed data, shifts, arithmetic and replies are
deterministic given the role's state and query. Thus the
complete view has exactly the required privacy. Use (4)
in the public run order for a main target and the existing
residual or raw decoder elsewhere. The full-cube selector
works at every new dimension with the explicit odd ring
for $w$. This gives perfect correctness for every mask.
All components send their queries and replies in the same
one round.

The additional public planner has polynomial bit work in
$m=\lceil\log_2 n\rceil$ including all exact comparisons.
Preprocessing splits the input with $O(nm)$ bit work
including addressed bits. The main transforms use the
streamed butterflies of Section 5 at width $w$, costing
$O(nm)$ since the sum of payload bits in one role is
$2^\alpha wN\le n$. To prepare a chunk, clear a transient
array of $M_d+1$ bits, scan the original residues and mark
every value at most $M_d$, find the first unmarked index,
then scan again to write translated payloads and headers.
All accesses to the scratch space are charged $O(m)$ per bit
including address work. Every chunk uses $O(m(wM_d+w+1))$
bit work. The residual encoding uses $O(n_{\rm r}\log_2 n_{\rm r})$
bit work including its own preprocessing by Section 5.
There is no other persistent data. The full cost is $O(nm)$
when the new option is chosen, using its state comparison
in (9). Only the selected plan is actually encoded.

In a main block the chunk offset multiplies an $O(m)$-bit
chunk index by the $O(w)$-bit layout width $wM_d+w+1$.
This takes $O(mw)$ bit work per run. Each shift read,
offset enumeration step, data address and reply word
takes at most $O(mw)$ bit work with the charged addresses.
The client reconstructs using the same coefficient
calculations as Section 6, with schoolbook arithmetic
on $O(w)$-bit residues and $O(m)$-bit addresses. Thus
online work for the two roles and for the client is
$O(\operatorname{poly}(m)+m\widehat T_{\rm new})$, using
Section 6 also for the residual branch. All parameters
and addresses are computed uniformly with the stated
bit-work charges.

### Eventual comparisons

The indexed plan is coded for all large $n$, with
$b=40m+8$, $t=o(n)$ and $N=\Theta(n/m)$ by Section 6.
Thus $n_{\rm r}=\Theta(n/m)$ and
$w=(5/16)m+O(1)$. There are at most $m+1$ main blocks.
Using $2^{d'}/M_d\le 2^{d'+1-w}+1$ for each gives
$$
G=O\bigl(w(2^\alpha N\,2^{-w}+m)\bigr)
  =O(n^{11/16}+m^2).
$$
The residual version of Section 6 saves
$\Theta(n_{\rm r}^H(\log_2 n_{\rm r})^{1/2-H})$ bits
below $n_{\rm r}$ per role. Since $11/16<H$, this saving
dominates $G$. Substituting in (9) proves the state
inequality eventually. The residual upper probes
and communication have order at most
$O(n_{\rm r}^H(\log_2 n_{\rm r})^{1/2-H})$ by the
same bounds. They are $O(m^{-H})$ times the
indexed plan's coded payload count $bZ$.

To compare the main coded payload probes with $bZ$,
let $k_d=\lfloor(d+1)/4\rfloor$ and put $r_d=k_d'-k_d$,
which is one or two. Uniformly for $d\ge m/2$ the
ratio of each ball count to its top layer is
$3/2+o(1)$, since $k_d/(d+1)\to1/4$, the fixed
successive ratios tend to $1/3$, and all layers are
bounded by a geometric tail. The exact ratio of
top layers after adding $\alpha$ coordinates gives
$$
\frac{K(d+1+\alpha,k_d+r_d)}{2^\alpha K(d+1,k_d)}
 =\frac{1+o(1)}{2^\alpha(1/4)^{r_d}(3/4)^{\alpha-r_d}}
 \le \frac{128}{243}+o(1).
\tag{11}
$$
Here $\alpha=7$, and the larger of the two constants
occurs at $r_d=2$. Equation (11) follows by cancelling
factorials, with $\alpha$ fixed and $k_d/(d+1)$ tending
to $1/4$. The ratio $w/b=(1+o(1))/2^\alpha$.
For $d<m/2$, the sum of both old and new ball counts
is at most $O(2^{m/2+\alpha})$ by bounding a ball
by its full cube and geometrically summing across
the distinct old dimensions. This is negligible
compared with $Z=n^{H-o(1)}$.

For $d\ge m/2$, Pascal's identity writes the run count as the same ball
with $\lambda_d$ coordinates deleted from dimension $d'+1$.
Here $\lambda_d$ tends uniformly to infinity.
On the top half of the ball's weights each layer
decreases by a factor at most $(1-i/(d'+1))^{\lambda_d}$
when deleting those coordinates at weight $i$.
The factor tends to zero uniformly for
$i\ge k_d'/2$. Lower weights have exponentially
small total proportion by the same geometric-layer
bound. This gives $J'=o(Z')$, also including the
negligible small dimensions. The query bits are
$O(m^2)$ and can be absorbed similarly.

Consequently $\widehat T_{\rm new}\le t+(128/243+o(1))2bZ$
and $C_{\rm new}$ has the same upper estimate, including
their residual costs. The indexed plan has both
probe lower bound and communication at least $t+2bZ$.
The ratio $t/(bZ)$ stays bounded as $n$ grows:
Section 6 has $t=\Theta(b\kappa_{D_0})$ and
$N/N_0\to1$, so some occupied dimension is at least
$D_0-1$. Consecutive $\kappa_d$ counts have bounded
ratios for growing $d$, by Pascal's identity and the
bounded ratios of binomial layers near one quarter.
This gives $\kappa_{D_0}=O(Z)$. Hence an absolute
constant $\eta>0$ exists such that eventually both
the probe and communication comparisons pass and
the chosen plan has at most $(1-\eta)T_{\rm idx}$
actual total probes at no higher state. It has probe
count at least the retained suffix length. Thus
$t=\Theta(T_*)$. The state comparison gives a saving
of order at least $T_*$ below $n$ per role. The new
state lengths differ by at most two because only the
two raw splits can differ. Together with the general
limit in Section 7, this bounds each role's saving
by $T_*/2+2$. The same order holds in the fallback
by Section 6. The structured bounds additionally
inherit $P=O(n\log_2 n)$, exact $S\le n-1$, and
the direct bounds of Section 6. The change is the
combination of expanded cubes, missing-residue shifts
and the near-copy saving of the separately queried
residual state, which pays for every main header.


## 9. Direct shifted layout under the uniform near-copy cap

Use the protocol of Section 8 as a fallback. The further option
in this section uses the shifted representation directly on
a smaller-width partition of the input. Its state lengths obey
the same universal limit of $n-1$ bits per server. Their exact
size-dependent values may be larger than those of Section 8.
The option reduces the raw reserve along with the main probe
count and retains savings of order the actual probes below $n$.

### Public budget and exact lengths

Retain $m=\lceil\log_2 n\rceil$ and the counts $\kappa_d$ of
Section 1. Use the new width
$$
w=\lceil m/5\rceil+1,\qquad N'_0=\lfloor n/w\rfloor.
$$
If $N'_0>0$, put $D'_0=\lfloor\log_2 N'_0\rfloor$ and
$Q'_0=\sum_{d=0}^{D'_0}\kappa_d$. Otherwise put $Q'_0=0$.
Define the public header allowance and reserve by
$$
G_0=(w+1)\left(\left\lceil\frac{N'_0}{2^{w-1}}\right\rceil+m+1\right),
\qquad
v'=\min\{n,\,2G_0+4+\lceil wQ'_0/64\rceil\}.
$$
Put $N'=\lfloor(n-v')/w\rfloor$ and $t'=n-wN'$.
Partition the first $wN'$ bits into $N'$ width-$w$ records.
Its binary expansion selects the distinct full-cube block
dimensions as in Section 1. Split the final $t'$ bits into
$t'_0=\lceil t'/2\rceil$ and $t'_1=\lfloor t'/2\rfloor$
bits as in Section 4.

For each block of dimension $d$, use the transformations of
Section 2 with ring modulus $2^w+1$. Set
$\lambda_d=\min(w-1,d)$ and use the missing-residue shifts,
fixed in-place payloads and $w+1$-bit headers from Section 8.
There are $2^{d-\lambda_d}$ chunks. Let
$$
G'=(w+1)\sum_{\rm blocks}2^{d-\lambda_d}.
$$
The exact stored lengths are $wN'+G'+t'_j$ in role $j$ and
aggregate $2(wN'+G')+t'$. For each block,
$2^{d-\lambda_d}\le 2^{d-(w-1)}+1$, and the total transform
volume in either role is $N'\le N'_0$. There are at most
$m+1$ blocks. Thus $G'\le G_0$.
With $N'>0$ the reserve is below $n$ and
$$
t'\ge v'=2G_0+4+\lceil wQ'_0/64\rceil.
$$
Since $wN'=n-t'$, each length is at most $n-2$. If $N'=0$,
the exact state lengths are the raw split $\lceil n/2\rceil$,
$\lfloor n/2\rfloor$, both at most $n-1$.

### Probes, communication and uniformity

The query to each role, its offset run enumeration, shift
reversal, and client reconstruction are the full-cube versions
in Sections 2 and 8, applied to the public $w$ and the new
dimensions. There is one query component for every block
and an unconditional raw reply segment as before. This
option has no residual database. In the notation for $K$
from Section 8 let
$$
Z'=\sum_{\rm blocks}\kappa_d,\qquad
J'=\sum_{\rm blocks}K(d-\lambda_d+1,\lfloor(d+1)/4\rfloor).
$$
Pascal's identity gives the displayed count of runs per block,
combining the low-weight and complemented parts. Exactly
\begin{align*}
T'&=2wZ'+2(w+1)J'+t',\\
C'&=2\sum_{\rm blocks}d+2(w+1)Z'+t'
\end{align*}
bits are probed and communicated, respectively. These counts
are independent of the database, query mask and index.
They are both $n$ when there are no coded blocks.

Let $t$ be the original raw suffix length of the indexed
layout from Section 1 at size $n$. Both the indexed and
shifted variants of Section 8 always read its whole split
and transmit it, so their worst-case probe and communication
counts are at least $t$. Select the direct shifted option
only if $T'<t$ and $C'\le t$. Otherwise use Section 8.
This is an exact public comparison to a lower bound on
the fallback. In particular, at every finite $n$ the
final probe and communication counts are at most their
fallback counts, and the universal $n-1$ state limit holds.

All query masks are fresh independent uniform strings of
the public block lengths, with role 1 seeing its translated
mask. For fixed database the whole role view is a deterministic
function of its state and its own product-uniform query.
Exactly the same full-cube reconstruction isolates the
requested record for every mask, and the raw split covers
all raw targets. The layout choice depends only on $n$.
Every address and bound is computed by polynomial work in
$m$ and the public binomial counts. Setup uses the same
streamed butterflies and chunk scans as Section 8. At
most $n$ payload and header bits per role and $O(m)$ bit
work per addressed bit give $P=O(nm)$ including the input
and all workspace charges. The $O(w)$-bit multiplication
for a chunk start, the paid shift and word reads and
writes, interpolation arithmetic and charged address
calculations give both online work bounds
$O(\operatorname{poly}(m)+mT')$. The public choice inherits
the corresponding fallback bounds of Section 8.

### Eventual fourfold probe reduction

For large $n$, $w=m/5+O(1)$ and
$G_0=O(n^{4/5}+m^2)$. Since $3^5<2^8$ gives
$H=2-3\log_2(3)/4>4/5$, this is $o(wQ'_0)$:
the estimate of Section 6 for the full-cube binomial
sum gives $wQ'_0=\Theta(n^H(\log_2 n)^{1/2-H})$.
Then $v'=o(n)$ and $N'/N'_0\to1$, so the largest
chosen block dimension is at least $D'_0-1$.
Consecutive $\kappa_d$ have bounded ratios, and the
sum through $D'_0$ is bounded by a constant times its
last term as in Section 6. Thus $Z'=\Theta(Q'_0)$.
The earlier coordinate-deletion argument in Section 8
applies to the runs with $\lambda_d\to\infty$ uniformly
on $d\ge m/2$. Smaller dimensions have total
volume at most $O(2^{m/2})$. Hence $J'=o(Z')$.
The raw count satisfies
$$
t'\le (1/64+o(1))\,wQ'_0 .
$$
The shift headers in storage, the rounding $t'-v'<w$,
and the query bits are all smaller order. Consequently
$$
T', C' \le (2+1/64+o(1))wQ'_0 .
\tag{12}
$$

For the indexed plan of Section 1 let
$Q_0=\sum_{d=0}^{D_0}\kappa_d$ for its original cutoff $D_0$,
which exists for all large $n$. Its raw suffix length obeys
$t\ge 2(1+b+34m)Q_0$, where $b=40m+8$.
The two record-count parameters satisfy
$N'_0/N_0\to b/w\to 200$, which is below $2^8$. In particular
$D'_0\le D_0+8$ eventually. Increasing $d$ by eight
increases the binomial cutoff by exactly two. The
same top-layer limit and factorial cancellation as in
Section 8 give
$$
\frac{\kappa_{d+8}}{\kappa_d}
\longrightarrow
\frac{1}{(1/4)^2(3/4)^6}=\frac{65536}{729}.
$$
Since $Q_0$ diverges, the finitely many small dimensions
do not affect the asymptotic ratio of the two partial
sums. It follows that
$$
\frac{Q'_0}{Q_0}
\le \frac{\sum_{d=0}^{D_0+8}\kappa_d}{Q_0}
\le \frac{65536}{729}+o(1).
$$
Combining with (12) bounds the eventual ratio of each
of $T'$ and $C'$ to $t$ from above by
$$
\frac{(2+1/64)(1/5)}{2(40+34)}
\frac{65536}{729}+o(1)
=\frac{132096}{539460}+o(1)<\frac14 .
$$
The exact public tests therefore pass eventually.
Because the actual worst-case probes of Section 8 are
at least $t$, the final protocol uses at most a quarter
of those probes for all sufficiently large sizes at the
same universal $n-1$ cap. The same argument bounds the
communication ratio by a quarter. The comparisons
are against actual costs; the original raw suffix is
read even when that fallback chooses its shifted option.

The direct plan's state saves at least
$\lfloor t'/2\rfloor-G'=\Omega(wQ'_0)$ bits below $n$
in each role, by the explicit accounting for $G_0$ in its
reserve. Since $t'=O(wQ'_0)$, this saving is also at most
$O(wQ'_0)$. The exact coded probe count has order
$wZ'=\Theta(wQ'_0)$. Thus the saving remains of order
the actual worst-case probes. This protocol improves
the leading constant in the full-cube regime at a common
universal cap while keeping the earlier order of state
savings, deterministic preprocessing, and single-round
full-view privacy.


## 10. Four progressions in the direct full-cube blocks

Compute the entire public choice of Section 9 using its original
counts and preprocessing. If that choice uses the fallback of
Section 8, keep it. For direct shifted blocks, keep their state,
query masks, raw suffix, and public partition. The following
decoder shortens offset lists in the direct blocks whose
dimension is congruent to zero or three modulo four. Blocks
of the other two congruence classes retain the decoder and
offsets of Section 9.

### Phase-specific binomial interpolation

For a block write $d=4k+e$, $e\in\{0,3\}$. For a binary vector
$z$ let $a(z)=(-1)^{|z|}$ and $b(z)=(-1)^{Q(z)}$, with the
same $Q$ as in Section 2. At weights $v\equiv0,1,2,3\pmod4$,
the two signs $(a,b)$ are respectively
$$
(a_0,b_0)=(1,1),\quad (a_1,b_1)=(-1,-1),\quad
(a_2,b_2)=(1,-1),\quad (a_3,b_3)=(-1,1).
$$
Use degree-at-most-$k$ polynomials $h_l(v)$ in the binomial
basis over $R_w$ for $l=0,1,2,3$. Set
$$
h_0(4j)=\mathbf1_{j=0}\qquad(0\le j\le k).
$$
When $e=0$, for $l=1,2,3$ set
$$
h_l(4j+l)=(-1)^k\mathbf1_{j=k}\qquad(0\le j\le k).
$$
The only nonzero prescribed value in each of these last three
progressions is past dimension $d$. For $e=3$, use $h_l=0$
for each $l=1,2,3$. All systems to be solved are the
forward-difference triangular systems of Section 2 with a fixed
argument shift of $l$. The diagonal entries are the same units
$4^j$. For $e=0$ all four leading binomial coefficients are
$(-1)^k4^{-k}$, since these are the respective order-$k$
forward differences of prescribed values divided by $4^k$.
All statements hold in the specified composite or prime odd
ring.

For $c,j\in\{0,1\}$ define a kernel
$$
p_{c,j}(v)=\frac14\sum_{l=0}^3 a_l^c b_l^j h_l(v).
$$
The $2\times2$ sign character orthogonality gives
$$
\sum_{c,j=0}^1 a(z)^c b(z)^j p_{c,j}(|z|)
=h_{|z|\bmod4}(|z|)
=\mathbf1_{z=0}.
\tag{13}
$$
Indeed every used $|z|\le d$ is one of the prescribed actual
weights on its progression. When $e=0$, the leading term
cancels in each $p_{c,j}$ except $p_{0,0}$, because the
characters other than the trivial one sum to zero over the
four pairs. Thus $p_{0,0}$ has degree at most $k$, and the
other three have degree at most $k-1$. When $e=3$, all four
have degree at most $k$. A negative radius again calls for
an empty list and a zero polynomial.

For each $p_{c,j}(|z|)$ compute its character expansion as
in Section 2, using offsets $u$ of weight at most its stated
degree bound. Role $j$ uses the frequencies at its query
plus $u+c\mathbf1$ in this part of the reply. It uses one
run per fixed prefix of $u$ just as in Section 8, with
the complement convention $c$ and the new radius. The client
multiplies each original Walsh coefficient by its respective
kernel's expansion coefficient, by $\chi_{r+u+c\mathbf1}(i)$,
and for role 1 by the factor $(-1)^{Q(i)}$. It adds these
terms over the two roles and their respective two parts.
The transform expansion gives the coefficient
$$
(-1)^{r\cdot z}\sum_{c,j=0}^1 a(z)^c b(z)^j p_{c,j}(|z|)
$$
at an input label $x$ with $z=x+i$, by the phase polarization
in Section 2. The ring normalizations are already included
in the four kernel definitions. Equation (13) proves exact
reconstruction. The raw targets and the fallback use their
unchanged decoders.

### Subsets of the charged reads

For $e=0$, in Section 9 the low part on each role had radius
$k$ and the complemented part radius $k-1$. Now role 0 uses
the same radii and role 1 uses radius $k-1$ in both parts.
For $e=3$, the preceding low part had radius $k+1$ and the
complemented part radius $k$ on each role. Now both parts on
both roles have radius $k$. Thus each shortened reply uses
a subset of the old payload words and a subset of the old
nonempty runs. The persistent addresses and reversal of every
retained shift are unchanged, and all repeated headers that
remain are still read and counted. Probe and communication
counts therefore do not increase for any $n$, database, or
mask. Storage lengths and preprocessing are identical.
The online coefficient calculations use at most four
unit-diagonal solves of the same polynomial size, and all
address and reply work fits the earlier bounds.

Both roles receive the same product-uniform query distribution
as in the preceding direct plan. Preprocessing state is the
same and all later operations are deterministic functions of
state and local query. This establishes complete one-server
privacy with the new public reply lengths. The protocol is
still single-round with a stateless client.

### Strict improvement at arbitrarily large sizes

At a large block of dimension $d\equiv3\pmod4$, write
$d=4k+3$ as above. The ratio of new to old payload probes is
$$
\frac{4K(d,k)}{2K(d,k+1)+2K(d,k)}=\frac12+o(1),
$$
since the ratio of consecutive binomial balls at this cutoff
tends to three by their last-layer ratios. At a large block
$d\equiv0\pmod4$, the corresponding ratio is
$$
\frac{K(d,k)+3K(d,k-1)}{2K(d,k)+2K(d,k-1)}
=\frac34+o(1).
$$
These formulas also give the payload communication ratios
because reply word widths are unchanged. For large lengths the
direct layout of Section 9 is selected. With its width $w$,
largest dimension $d_{\max}$, and public count $Q'_0$, both
its total probes and communication are $O(wQ'_0)$. The
largest block contributes $\Theta(wQ'_0)$ of the payload
count since $d_{\max}\ge D'_0-1$ and consecutive counts have
bounded ratios. Its retained payload is a constant fraction of its old
payload in all four congruence classes, by these ratios
and unchanged offsets in the other classes. This proves
the same direct probe order at all large lengths, so the
state saving has the same order as the new count.
Consequently, whenever this largest dimension
is congruent to zero or three and $n$ is large, the final
protocol reduces both actual worst-case counts by a fixed
positive fraction at the identical state lengths.

For explicit infinite sequences, take $w=2^s$ and choose
$m$ in the five consecutive integers
$5(2^s-2)+1,\ldots,5(2^s-1)$, so $\lceil m/5\rceil+1=w$.
Set $n=3\cdot 2^{m-2}$. For large $s$, the selected direct
layout has $N'_0=(3/2)\,2^{m-s-1}$ and $D'_0=m-s-1$.
Because $N'/N'_0\to1$, its largest dimension is $D'_0$.
The five consecutive choices include one to make this
dimension zero modulo four and one to make it three modulo
four. On both resulting unbounded sequences the strict
fixed-fraction improvements hold. The pointwise comparison
applies irrespective of dimension classes, and the same six
joint envelopes remain valid. The new step separates the
two available signs into their four weight progressions,
then sets the per-part degrees to use no offset beyond
the class-specific interpolation requirement.


## 11. Exact declared envelopes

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

For this fixed $a>H$, $n^{a-H}/(\log_2 n)^j$ tends to infinity for every fixed real $j$. Indeed its base-two logarithm is $(a-H)\log_2 n-j\log_2\log_2 n$, which tends to infinity. Consequently Sections 6 and 8 through 10 together with the bounds in refinement.md imply the following structured envelopes with the same exact rational growth index as the earlier cone submissions.

| Resource | Declared Big-O envelope | Growth index |
| --- | --- | --- |
| $T$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $S$ | $n$ | $1$ |
| $C$ | $n^a(\log_2 n)^{-128}$ | $a$ |
| $P$ | $n\log_2 n$ | $1$ |
| $U$ | $n^a(\log_2 n)^{-127}$ | $a$ |
| $L$ | $n^a(\log_2 n)^{-127}$ | $a$ |

The negative logarithmic powers in the rational envelopes follow solely from the strict exponent margin. Equation (8) gives the more direct estimates at $H$. The displayed envelopes satisfy all joint budgets because $a<9/10$ by the given ratio, and the storage and setup bounds have the stated linear growth indices. The probe bound grows with $n$ and we claim no constant-probe milestone.
