# Two-server PIR by complementary subcube parity with certified exponent 1079/1330

## 1. Theorem and scope

Let
\[
\alpha=\frac{1079}{1330}.
\]

There exists a uniform, single-round, two-server private information retrieval
(PIR) construction for every positive database length \(n\), with perfect
correctness and perfect information-theoretic privacy against either individual
server, simultaneously satisfying the following worst-case bounds.

| Resource | Meaning | Upper bound | Growth index |
|---|---|---|---|
| \(T\) | Total persistent data-bit probes by both servers | \(O(n^\alpha)\) | \(1079/1330\) |
| \(S\) | Persistent storage in bits per server | \(O(n\log_2 n)\) | \(1/1\) |
| \(C\) | Total communication in bits | \(O(n^\alpha)\) | \(1079/1330\) |
| \(P\) | Total preprocessing bit operations | \(O(n(\log_2 n)^4)\) | \(1/1\) |
| \(U\) | Total online bit operations by both servers | \(O(n^\alpha(\log_2 n)^4)\) | \(1079/1330\) |
| \(L\) | Total online client bit operations | \(O(n^\alpha(\log_2 n)^4)\) | \(1079/1330\) |

These are six simultaneous bounds for one construction with one parameter
choice, not separate constructions optimized for different resources.
The growth indices refer to the stated upper envelopes.

All logarithms are base two unless explicitly indicated otherwise.
Asymptotic bounds concern \(n\ge 2\); the case \(n=1\) is specified separately
below.

### Attribution and scope of the improvement

This submission refines the homogeneous multilinear truth-table and
finite-difference PIR construction of Henzinger and Ragavan.

The refinements are a sharper rational entropy certificate, complementary
asymmetric Hamming-ball radii, and direct subcube-parity reconstruction.
A standard Boolean subset zeta transform supplies a uniform, near-linear
preprocessing algorithm.

The claimed server-work envelope improves on the supplied reference
submission's \(41/50\) envelope. The submission does not claim a new
asymptotic PIR family, an improvement over the Hamming-ball exponent
\(H_2(1/4)\), or a lower bound for general PIR constructions.

## 2. Model and public parameters

The database is a bit string
\[
DB=(DB[1],\ldots,DB[n])\in\{0,1\}^n.
\]
The client holds an index \(i\in[n]\) and wishes to obtain \(DB[i]\).
The two servers do not communicate with one another.

The database length \(n\), the algorithms, the parameter-selection rule,
and all enumeration conventions are public. The servers have distinct
public roles numbered 1 and 2.

All algebraic operations on database bits and Boolean vectors are over
\(\mathbb F_2\). In particular, addition of bits is XOR and vector addition
is coordinatewise XOR.

For \(m\ge 1\), write \([m]=\{1,\ldots,m\}\). For a subset
\(X\subseteq[m]\), write \(1_X\) for its \(m\)-bit indicator vector.
For a Boolean vector \(e\), write \(\operatorname{supp}(e)\) for its support
and \(|e|\) for its Hamming weight.

### 2.1. Main parameter choice

For \(n\ge 2\), set
\[
m=\min\left\{a\ge 1:
\binom{a}{\lfloor a/2\rfloor}\ge n\right\},
\qquad
D=\lfloor m/2\rfloor.
\]

The existence and size bounds for \(m\) are proved in Section 7.

List the \(D\)-subsets of \([m]\) in lexicographic order of their increasing
coordinate tuples. Let
\[
E(1),E(2),\ldots,E(n)
\]
be the first \(n\) subsets in this order. The definition of \(m\) ensures
that there are at least \(n\) such subsets.

Choose the two radii
\[
k_1=\left\lfloor\frac D2\right\rfloor,
\qquad
k_2=D-1-k_1
    =\left\lfloor\frac{D-1}{2}\right\rfloor.
\]

Since \(n\ge 2\), we have \(m\ge 2\) and \(D\ge 1\).
Consequently,
\[
0\le k_2\le k_1\le \frac m4,
\qquad
k_1+k_2=D-1.
\tag{1}
\]

For \(j\in\{1,2\}\), define
\[
\mathcal B_j=\{e\in\{0,1\}^m:|e|\le k_j\},
\qquad
V_j=|\mathcal B_j|
   =\sum_{t=0}^{k_j}\binom mt.
\]

The public enumeration of each ball is in increasing Hamming weight,
breaking ties by lexicographic order of the increasing tuple of support
coordinates.

For even \(D=2s\), the radii are \((s,s-1)\). For odd \(D=2s+1\), they
are \((s,s)\). Thus for even degree the second server omits the outer
weight-\(s\) layer that would be present with two equal radius-\(s\) balls.

### 2.2. The case \(n=1\)

For \(n=1\), preprocessing stores the sole database bit at each server.
The client sends a fixed zero bit to each server, and each server probes
and returns its stored bit. The client outputs the first reply.

This protocol has perfect correctness and perfect privacy, since there is
only one possible requested index. It uses constant storage, probes,
communication, preprocessing, server work, and client work.

This finite case does not alter any asymptotic upper envelope. All
subsequent sections describe \(n\ge 2\).

## 3. Encoding and preprocessing

### 3.1. Polynomial encoding

Define the homogeneous multilinear polynomial over \(\mathbb F_2\)
\[
f(x_1,\ldots,x_m)=
\bigoplus_{s=1}^{n}
DB[s]\prod_{a\in E(s)}x_a.
\tag{2}
\]

Every selected monomial has degree exactly \(D\), and the selected
supports are pairwise distinct.

The desired persistent encoding is the Boolean truth table
\[
F[x]=f(x),\qquad x\in\{0,1\}^m.
\tag{3}
\]

Each server stores an identical copy of this \(2^m\)-bit table, with
locations addressed by \(m\)-bit vectors. No derivative tables, additional
database-dependent lookup tables, or original database copies are needed
in persistent server storage.

### 3.2. Uniform subset zeta transform

Represent subsets by their \(m\)-bit indicator masks.

Initialize a one-bit array \(Z\), indexed by all subsets of \([m]\), to
zero. Enumerate the first \(n\) degree-\(D\) supports in the public order
and assign
\[
Z[E(s)]\gets DB[s],\qquad 1\le s\le n.
\]

Denote the initial contents by \(c[X]\). Thus
\[
c[X]=
\begin{cases}
DB[s],&X=E(s)\text{ for some }s\in[n],\\
0,&\text{otherwise}.
\end{cases}
\]

Perform the following in-place transform:

    for a = 1,...,m:
        for every m-bit mask X in binary counting order:
            if coordinate a of X is 1:
                Y := X with coordinate a cleared
                Z[X] := Z[X] XOR Z[Y]

After the transform, copy the completed array to both servers.
Discard the coefficient array, the input database used for preprocessing,
and all temporary preprocessing state except the completed server tables.

### 3.3. Correctness of preprocessing

Let \(Z_\ell[X]\) be the contents at location \(X\) after processing
coordinates \(1,\ldots,\ell\). We claim the invariant
\[
Z_\ell[X]
=
\bigoplus_{\substack{S\subseteq X\\
                     X\setminus S\subseteq[\ell]}}
c[S].
\tag{4}
\]

For \(\ell=0\), the only contributing subset is \(S=X\), so the invariant
is exactly the initialization.

Assume the invariant after \(\ell\) stages and put \(a=\ell+1\).

If \(a\notin X\), no update occurs, and the condition on contributing
subsets is unchanged.

If \(a\in X\), the new value is
\[
Z_{\ell+1}[X]=Z_\ell[X]\oplus Z_\ell[X\setminus\{a\}].
\]

The first term contains exactly the desired contributing subsets
containing \(a\). The second contains exactly the desired contributing
subsets not containing \(a\). These families are disjoint and exhaustive.

The update is valid in place because \(X\setminus\{a\}\) has coordinate
\(a\) equal to zero and hence its location is not modified in this stage.

This proves (4) by induction.

Taking \(\ell=m\) yields
\[
Z_m[X]=\bigoplus_{S\subseteq X}c[S]
      =\bigoplus_{\substack{s\in[n]\\E(s)\subseteq X}}DB[s].
\]

On a Boolean input \(1_X\), the monomial with support \(E(s)\) evaluates
to one exactly when \(E(s)\subseteq X\). By (2),
\[
Z_m[X]=f(1_X).
\tag{5}
\]

Therefore the transform constructs exactly the truth table required by
(3).

## 4. Online protocol

### 4.1. Query generation

Given \(i\in[n]\), the client computes
\[
W=E(i),\qquad v=1_W.
\]

It samples exactly \(m\) independent uniform random bits, forming
\[
r\leftarrow\mathbb F_2^m.
\]

It sends
\[
q_1=r
\qquad\text{and}\qquad
q_2=r+v
\tag{6}
\]
to servers 1 and 2 respectively.

Both queries have exactly \(m\) bits. The client retains \(W\) for
reconstruction.

### 4.2. Server answers

Server \(j\) enumerates \(\mathcal B_j\) in the public order.

For each enumerated \(e\), it constructs the address \(q_j+e\), probes
the corresponding single persistent truth-table bit, and emits
\[
A_j(e)=F[q_j+e].
\tag{7}
\]

Thus server \(j\)'s reply is a bit string of exactly \(V_j\) bits.
The ordering is public, so no offset descriptions accompany the reply.

The persistent tables are read-only during retrieval.

### 4.3. Direct parity reconstruction

The client reproduces the public offset enumeration for each reply.

It initializes an accumulator to zero. For each received bit indexed by
offset \(e\), the client XORs that bit into the accumulator exactly when
\(\operatorname{supp}(e)\subseteq W\).

Equivalently, the output is
\[
\widehat b=
\bigoplus_{\substack{J\subseteq W\\|J|\le k_1}}
A_1(1_J)
\ \oplus\
\bigoplus_{\substack{K\subseteq W\\|K|\le k_2}}
A_2(1_K).
\tag{8}
\]

The client outputs \(\widehat b\) and discards all transient request state.

Reconstruction requires no interpolation, matrix inversion, stored
coefficient table, or enumeration of offsets outside the two public
Hamming balls.

## 5. Perfect correctness

We prove that (8) equals \(DB[i]\) for every database, every requested
index, and every possible value of the client's random vector.

### 5.1. Complementary coverage of the target subcube

For \(J\subseteq W\) with \(|J|\le k_1\), equations (3), (6), and (7)
give
\[
A_1(1_J)=f(r+1_J).
\]

For \(K\subseteq W\) with \(|K|\le k_2\), they give
\[
\begin{aligned}
A_2(1_K)
&=f(r+1_W+1_K)\\
&=f(r+1_{W\setminus K}).
\end{aligned}
\]

Complementation inside \(W\) is a bijection
\[
K\longmapsto J=W\setminus K
\]
from
\[
\{K\subseteq W:|K|\le k_2\}
\]
onto
\[
\{J\subseteq W:|J|\ge D-k_2\}.
\]

By (1),
\[
D-k_2=k_1+1.
\]

Consequently, the first selected answer family supplies all subcube
points indexed by subsets of \(W\) of size at most \(k_1\), and the second
supplies all those indexed by subsets of size at least \(k_1+1\).

The two families are disjoint and together cover all \(2^D\) subsets of
\(W\). Every required subcube point occurs exactly once in (8).

Therefore
\[
\widehat b=\bigoplus_{J\subseteq W}f(r+1_J).
\tag{9}
\]

### 5.2. Finite differences isolate the requested coefficient

For a coordinate \(a\in[m]\), define the finite-difference operator
\[
(\Delta_a g)(x)=g(x)\oplus g(x+1_{\{a\}}).
\]

For a multilinear monomial
\[
M_S(x)=\prod_{b\in S}x_b,
\]
we have
\[
\Delta_a M_S=
\begin{cases}
0,&a\notin S,\\
M_{S\setminus\{a\}},&a\in S.
\end{cases}
\tag{10}
\]

Indeed, when \(a\notin S\), the two values in the difference are equal.
When \(a\in S\), factoring out the other variables leaves
\(x_a+(x_a+1)=1\) in \(\mathbb F_2\).

The difference operators commute, since translations of the Boolean
cube commute. Repeated application of (10) gives
\[
\left(\prod_{a\in W}\Delta_a\right)M_S
=
\begin{cases}
0,&W\nsubseteq S,\\
M_{S\setminus W},&W\subseteq S.
\end{cases}
\tag{11}
\]

Every monomial in (2) has support of size \(D\), and \(|W|=D\).
Thus \(W\subseteq E(s)\) is equivalent to \(W=E(s)\).

The selected supports are distinct and \(W=E(i)\). Hence precisely the
requested monomial survives (11), and its remaining monomial is the
constant empty product \(1\).

By linearity,
\[
\left(\prod_{a\in W}\Delta_a\right)f(r)=DB[i].
\tag{12}
\]

Expanding the product of difference operators gives exactly
\[
\left(\prod_{a\in W}\Delta_a\right)f(r)
=\bigoplus_{J\subseteq W}f(r+1_J).
\tag{13}
\]

Combining (9), (12), and (13) proves
\[
\boxed{\widehat b=DB[i].}
\]

No step requires a favorable random choice. In particular,
\[
\Pr[\widehat b=DB[i]]=1
\]
for every database and every index.

The argument includes \(D=1\): in that case \(k_1=k_2=0\), and the
two selected evaluations form the ordinary first difference.

## 6. Perfect one-server privacy

Fix an arbitrary database \(DB\) and either server \(j\).

The server's persistent table is determined solely by \(DB\) and the
public parameters. It does not depend on the requested index or client
randomness.

For server 1, the query \(q_1=r\) is uniform on \(\mathbb F_2^m\).

For server 2, the query \(q_2=r+1_{E(i)}\) is also uniform on
\(\mathbb F_2^m\), because translation by any fixed vector is a bijection.

More explicitly, for every \(i\in[n]\), every \(q\in\mathbb F_2^m\),
and each \(j\in\{1,2\}\),
\[
\Pr[q_j=q\mid i,DB]=2^{-m}.
\tag{14}
\]

The server-specific radius, ball enumeration, reply length, and algorithm
are public and independent of the requested index.

For a fixed database and server role, the entire local view is a
deterministic function of the received query and the fixed local state.
This includes all addresses, accessed values, local intermediate
computations, probe order, and answer bits.

Applying this deterministic function to the identical query distributions
in (14) yields, for every \(i,i'\in[n]\),
\[
\mathsf{View}_j(DB,i)\equiv\mathsf{View}_j(DB,i').
\tag{15}
\]

Here \(\equiv\) denotes equality of distributions, not merely
computational indistinguishability.

This establishes perfect information-theoretic privacy against either
individual server. The asymmetric radii reveal only the public server
role, not the requested index.

The protocol is single-round and the servers do not communicate.
Fresh independent client randomness can be used for every request, and
the tables are unchanged between requests.

## 7. Public parameter bounds

We now establish the size estimates used in all six resource bounds.

For every integer \(a\ge 1\), the central binomial coefficient is a
maximum among the \(a+1\) coefficients in row \(a\). This follows, for
example, from the ratio
\[
\frac{\binom a{t+1}}{\binom at}=\frac{a-t}{t+1}.
\]

Since the row sums to \(2^a\),
\[
\binom a{\lfloor a/2\rfloor}\ge\frac{2^a}{a+1}.
\tag{16}
\]

### 7.1. Existence and logarithmic size of \(m\)

Set
\[
b=\lceil\log_2 n\rceil,\qquad m_0=2b+2.
\]

For \(b\ge1\),
\[
2^{b+2}\ge2b+3.
\tag{17}
\]
The inequality holds at \(b=1\); doubling the left side preserves the
inequality when the right side increases by two.

Using (16) and (17),
\[
\binom{m_0}{\lfloor m_0/2\rfloor}
\ge\frac{2^{2b+2}}{2b+3}
\ge2^b
\ge n.
\]

Therefore the defining set for \(m\) is nonempty, and
\[
m\le2\lceil\log_2 n\rceil+2.
\tag{18}
\]

Conversely,
\[
n\le\binom mD\le2^m,
\]
so
\[
m\ge\log_2 n.
\tag{19}
\]

In particular,
\[
m=\Theta(\log n).
\tag{20}
\]

### 7.2. Truth-table size

By minimality of \(m\), and since \(m\ge2\),
\[
\binom{m-1}{\lfloor(m-1)/2\rfloor}<n.
\]

Applying (16) to row \(m-1\) gives
\[
\frac{2^{m-1}}m<n.
\]

Consequently,
\[
\boxed{2^m<2mn=O(n\log n).}
\tag{21}
\]

This sharper relation, rather than merely \(m=O(\log n)\), is used for
storage, preprocessing, and the Hamming-ball analysis.

## 8. Hamming-ball volume and exact exponent certificate

### 8.1. A common Hamming-ball bound

Define
\[
V=\sum_{t=0}^{\lfloor m/4\rfloor}\binom mt.
\]

By (1), both \(V_1\) and \(V_2\) are at most \(V\).

For every integer \(t\le m/4\),
\[
3^{-t}\ge3^{-m/4}.
\]
Thus the binomial theorem gives
\[
\begin{aligned}
V
&\le3^{m/4}
   \sum_{t=0}^{\lfloor m/4\rfloor}\binom mt3^{-t}\\
&\le3^{m/4}\sum_{t=0}^{m}\binom mt3^{-t}\\
&=3^{m/4}(1+1/3)^m\\
&=\left(\frac4{3^{3/4}}\right)^m.
\end{aligned}
\tag{22}
\]

Define binary entropy for \(0<p<1\) by
\[
H_2(p)=-p\log_2p-(1-p)\log_2(1-p).
\]

At \(p=1/4\),
\[
h:=H_2(1/4)
=2-\frac34\log_2 3
=\log_2\left(\frac4{3^{3/4}}\right).
\tag{23}
\]

Equation (22) therefore gives
\[
V\le2^{hm}.
\tag{24}
\]

### 8.2. Exact rational entropy certificate

The fixed integer inequality used in the proof is
\[
\boxed{3^{665}>2^{1054}.}
\tag{25}
\]

This is a finite comparison of integers. For a directly reproducible
exact-arithmetic certificate, the following self-contained verification
uses only integer addition, multiplication, and comparison:

    a = 1
    b = 1
    for t in range(665):
        a = a * 3
    for t in range(1054):
        b = b * 2
    assert a > b

After the first loop \(a=3^{665}\), and after the second loop
\(b=2^{1054}\). The comparison is strict. Equivalently, the entire
certificate can be checked by the single arbitrary-precision integer
comparison `3**665 > 2**1054`.

For an additional smaller-integer verification of the direction of
(25), use the exact values
\[
3^{41}=36472996377170786403,
\qquad
2^{65}=36893488147419103232.
\]

Direct integer multiplication gives
\[
1000\cdot3^{41}>988\cdot2^{65}.
\tag{26}
\]
Also, by the binomial theorem or Bernoulli's inequality,
\[
\left(1-\frac{12}{1000}\right)^{16}
\ge 1-\frac{192}{1000}
=\frac{808}{1000}.
\tag{27}
\]

These last two coarse inequalities alone are not needed to resolve the
small entropy slack; the exact comparison (25), rather than a rounded
logarithm or a coarse relaxation, is the certificate used below.

Taking base-two logarithms of (25) yields
\[
\log_2 3>\frac{1054}{665}.
\]

Substituting in (23),
\[
\begin{aligned}
h
&<2-\frac34\cdot\frac{1054}{665}\\
&=\frac{5320-3162}{2660}\\
&=\frac{2158}{2660}\\
&=\frac{1079}{1330}\\
&=\alpha.
\end{aligned}
\tag{28}
\]

In particular,
\[
\boxed{H_2(1/4)<1079/1330.}
\]

The certificate also has a formulation using integer powers alone:
raising (25) to the sixth power gives
\[
3^{3990}>2^{6324}.
\]
Hence
\[
\left(\frac4{3^{3/4}}\right)^{5320}
=\frac{2^{10640}}{3^{3990}}
<2^{4316},
\]
which implies
\[
\frac4{3^{3/4}}
<2^{4316/5320}
=2^{1079/1330}.
\]

The exact arithmetic certificate is a proof of a fixed numerical
inequality. It is neither an empirical experiment nor an operation
performed by the PIR algorithms.

### 8.3. Absorbing the logarithmic factor

It is important that the inequality in (28) is strict.

From (21) and (24),
\[
V\le(2^m)^h<(2mn)^h.
\]

Since \(m=O(\log n)\),
\[
V=O\left(n^h(\log_2 n)^h\right).
\tag{29}
\]

Let
\[
\delta=\alpha-h>0.
\]

Because \(0<h<1\), for \(n\ge2\),
\[
(\log_2 n)^h\le\log_2 n.
\]

Put \(x=\log_2 n\). The elementary inequality \(e^y\ge y\) for
\(y\ge0\) gives
\[
n^\delta
=2^{\delta x}
=e^{\delta x\ln2}
\ge\delta x\ln2.
\]

It follows that
\[
\log_2 n\le\frac{n^\delta}{\delta\ln2}.
\tag{30}
\]

Substituting (30) into (29),
\[
V=O(n^{h+\delta})=O(n^\alpha).
\]

Consequently,
\[
\boxed{V_1+V_2\le2V=O(n^{1079/1330}).}
\tag{31}
\]

The implicit constant can depend on the fixed positive slack \(\delta\),
but is independent of \(n\), the database, the requested index, and the
randomness.

Equation (31) has no additional logarithmic factor. This is why both
the probe and communication envelopes below can be stated as pure
powers of \(n\).

## 9. Uniform algorithms and bit-cost conventions

This section specifies implementations that attain the claimed bit-work
bounds, including setup, enumeration, address construction, and
reconstruction.

No algebraic operation on an unbounded integer, nontrivial address
calculation, random choice, or combination-generation operation is
assumed to have unit bit cost.

### 9.1. Representation and elementary operations

The persistent encoding consists of individually addressable bits with
\(m\)-bit addresses. A data probe reads one such bit.

For the work accounting, bit reads, bit writes, Boolean operations, and
individual random-bit generation are charged. Address construction and
manipulation, loop counters, scratch addresses, and input/output handling
are charged as well.

All addresses used for arrays of size \(2^m\), and all counters ranging
up to \(2^m\), require at most \(m+1\) bits. Since \(n\le2^m\), the
database length and index also occupy at most \(m+1\) bits.

Every binomial coefficient used for parameter selection or unranking
satisfies
\[
\binom at\le2^a\le2^m
\qquad (0\le t\le a\le m).
\]

Thus these quantities can be represented with \(O(m)\) bits.

Binary comparison, addition, subtraction, increment, decrement, copying,
and XOR of \(O(m)\)-bit strings admit elementary implementations using
\(O(m)\) bit operations on explicitly traversed strings. A conservative
\(O(m^2)\) allowance per such operation, including ordinary scratch
address and counter management, suffices throughout.

A table-bit access is charged both for the bit access itself and for
forming and handling its explicit address. In particular, the work
bounds do not identify the cost of a full server response with its
number of probes.

### 9.2. Computing the public parameters

The public value \(m\) can be found without advice:

1. Generate successive rows of Pascal's triangle starting at row zero.
2. For each row \(a\ge1\), compare its central coefficient with \(n\).
3. Stop at the first row whose central coefficient is at least \(n\).
4. Compute \(D,k_1,k_2\) by the formulas in Section 2.

Pascal's recurrence is
\[
\binom at=\binom{a-1}{t-1}+\binom{a-1}t,
\]
with the usual boundary values.

There are \(O(m^2)\) entries through row \(m\), and each entry has
\(O(m)\) bits. Allowing \(O(m^2)\) bit operations per entry, including
table indexing and loop control, gives
\[
O(m^4)
\tag{32}
\]
bit operations.

The full triangular table may be retained in temporary memory when needed
for unranking. Its size is \(O(m^3)\) bits. Servers needing only the
parameters can instead keep two consecutive rows.

This computation may be repeated by each participant using public \(n\);
it requires no database-dependent storage and no nonuniform sequence
of parameter tables.

### 9.3. Lexicographic unranking of the requested support

The client computes \(E(i)\) without enumerating the preceding \(i-1\)
subsets.

Start with remaining rank \(z=i-1\), lower coordinate bound \(b=1\),
and \(d=D\) remaining coordinates to select.

While \(d>0\), examine candidates
\[
a=b,b+1,\ldots,m-d+1
\]
in order.

The number of increasing completions whose next coordinate is \(a\)
is exactly
\[
N_a=\binom{m-a}{d-1}.
\]

If \(z\ge N_a\), subtract \(N_a\) from \(z\) and continue to the next
candidate. Otherwise select \(a\), set \(b=a+1\), decrease \(d\) by
one, and continue with the next position.

The counts \(N_a\) partition the lexicographically ordered completions
by their next coordinate. Induction on the remaining positions proves
that this algorithm returns the support of zero-based rank \(i-1\),
namely \(E(i)\).

There are at most \(O(m^2)\) candidate tests, each using a Pascal-table
lookup, a comparison, and possibly a subtraction on \(O(m)\)-bit
quantities. The conservative cost is \(O(m^4)\) bit operations, including
the preceding parameter computation and construction of \(1_W\).

In particular, client query generation does not require an \(O(n)\)
scan of monomial supports.

### 9.4. Enumerating combinations without scanning the cube

For each fixed weight \(t\), use an increasing tuple
\[
1\le a_1<a_2<\cdots<a_t\le m.
\]

The first tuple is \((1,\ldots,t)\). To advance, find the rightmost
position \(p\) satisfying
\[
a_p<m-t+p.
\]

If such a position exists, increment \(a_p\) and reset each subsequent
coordinate to the smallest possible increasing continuation. If there
is no such position, the enumeration at that weight is complete.

For \(t=0\), emit the empty tuple once.

This is lexicographic succession: the rightmost movable position
preserves the longest possible prefix, and the reset produces the
lexicographically smallest tuple with that new prefix.

For Hamming-ball enumeration, run these iterators successively at
weights \(0,\ldots,k_j\).

The iterator examines and updates \(O(m)\) coordinates per emitted tuple
in the worst case. Each coordinate occupies \(O(\log m)\) bits, which
is at most \(O(m)\). An indicator mask can be built by scanning its
coordinates together with the sorted tuple.

Using the elementary operations of Section 9.1, enumeration and mask
construction take at most \(O(m^3)\) bit operations per emitted tuple.
The end-of-weight tests and initializations obey the same allowance;
there are at most \(k_j+1\le V_j\) nonempty weight classes.

In the online algorithms we conservatively allow \(O(m^4)\) per emitted
offset for the iterator together with all additional per-offset work.

Crucially, no online algorithm scans the \(2^m\) possible masks and
filters them by weight.

### 9.5. Uniformity and transient memory

The algorithms above use ordinary finite procedures for Pascal recurrence,
binary arithmetic, lexicographic enumeration, mask construction, the
subset zeta transform, and XOR accumulation.

The same finite algorithms operate at every input length. They use no
advice strings, precomputed entropy tables, unbounded precomputed
combination lists, or oracles.

The online iterators and Pascal computations use only polynomially many
bits in \(m\) of temporary local storage, apart from inputs and optional
message buffers. Replies can be streamed, and the client can reconstruct
with a single-bit accumulator and its current iterator state.

No database-dependent client storage is retained between requests.
Only the truth table is needed as persistent database-dependent state
at either server.

## 10. Proof of the six simultaneous resource bounds

All bounds in this section use exactly the algorithms and parameters
defined in Sections 2–4.

### 10.1. Claim 0: Total probes \(T\)

Server \(j\) makes one persistent data-bit probe for each offset
\(e\in\mathcal B_j\). The address is formed from its received query and
the current offset.

There are no other online persistent data-bit reads. The parameter and
offset computations use public inputs and temporary local state.

Therefore the exact combined probe count for \(n\ge2\) is
\[
T=V_1+V_2.
\]

By (31),
\[
\boxed{T=O(n^{1079/1330}).}
\tag{33}
\]

This is a bound on the sum over both servers, not merely a bound per
server.

No constant-probe guarantee is asserted.

### 10.2. Claim 1: Persistent server storage \(S\)

Each server stores one \(2^m\)-bit truth table.

All parameters are computable from public \(n\). If explicit public
length and role metadata are included in storage, they require only
\(O(m)\) additional bits.

Thus
\[
S\le2^m+O(m).
\]

Using (20) and (21),
\[
\boxed{S=O(n\log_2 n)}
\tag{34}
\]
bits per server.

Even the combined persistent storage of both servers is bounded by
\[
2^{m+1}+O(m)=O(n\log_2 n).
\]

The preprocessing coefficient array is discarded, and no additional
database-dependent tables are retained.

### 10.3. Claim 2: Total communication \(C\)

The two queries contain \(m\) bits each. The two answers contain exactly
\(V_1\) and \(V_2\) bits.

The lengths and enumeration orders are fixed by the public parameters
and server roles, so no subset identifiers or per-bit headers are needed.

The exact total communication for \(n\ge2\) is
\[
C=2m+V_1+V_2.
\]

By (20) and (31),
\[
C=O(\log n+n^\alpha).
\]

Since \(\alpha>0\), the logarithmic term is \(O(n^\alpha)\), for
example by the argument in (30) with \(\delta\) replaced by \(\alpha\).

Therefore
\[
\boxed{C=O(n^{1079/1330}).}
\tag{35}
\]

### 10.4. Claim 3: Total preprocessing work \(P\)

The preprocessing algorithm is the subset zeta transform of Section 3.

We account for each stage in bit operations.

**Parameter computation.** By Section 9.2, this takes \(O(m^4)\).

**Zero initialization.** Clearing all \(2^m\) coefficient locations by
a binary mask counter takes \(O(2^m m^2)\), including counter updates,
address handling, and bit writes.

**Coefficient placement.** The first \(n\) degree-\(D\) supports are
generated by the direct combination iterator of Section 9.4.
Constructing each mask, advancing the iterator, reading the input bit,
and writing it to the coefficient location take at most \(O(m^3)\)
bit operations per support. This stage costs \(O(nm^3)\).

**Subset zeta transform.** There are exactly \(m2^m\) coordinate-mask
iterations.

For a single iteration the following operations suffice:

- maintain the mask and loop counters;
- test the current coordinate;
- when necessary, construct the address with that coordinate cleared;
- read at most two array bits;
- XOR the bits and write the updated bit;
- advance the counters.

The current mask and the second address are explicit \(m\)-bit strings.
The coordinate position and loop counters also use \(O(m)\) bits.
Direct copying, coordinate testing, mask modification, and binary
increment can all be performed within \(O(m^2)\) bit operations per
iteration, including address and control overhead. No combination
unranking or Pascal-table arithmetic is performed inside the transform.

The total transform cost is consequently
\[
O(m2^m\cdot m^2)=O(2^m m^3).
\]

**Copying the server tables.** Reading and copying the completed array
into the two persistent tables, with explicit binary address counters,
takes \(O(2^m m^2)\) bit operations.

Discarding or clearing temporary state, if charged, is also covered by
these bounds.

Combining all stages gives
\[
P=O(m^4+2^m m^2+nm^3+2^m m^3).
\]

By (21),
\[
2^m m^3<2nm^4.
\]

Since \(n\ge2\) and \(m\ge2\), all other displayed terms are
\(O(nm^4)\) as well. Hence
\[
P=O(nm^4).
\]

Using (20),
\[
\boxed{P=O(n(\log_2 n)^4).}
\tag{36}
\]

This accounts for generating both persistent server encodings, not just
one copy. The computation is uniform and does not assume free
preprocessing advice.

### 10.5. Claim 4: Total online server work \(U\)

Each server first obtains its public parameters, at cost \(O(m^4)\)
even if they are recomputed from \(n\).

It then enumerates exactly its own Hamming ball using Section 9.4.

For each offset, a conservative \(O(m^4)\) bit-operation allowance covers:

- generating and advancing the current combination;
- maintaining tuple, weight, and loop counters;
- constructing the indicator mask;
- forming \(q_j+e\) by coordinatewise XOR;
- constructing and handling the persistent bit address;
- performing the charged data-bit probe;
- emitting the retrieved reply bit;
- local scratch-memory and output-position bookkeeping.

The query itself has only \(m\) bits and its handling is included in the
setup allowance.

Thus server \(j\) uses
\[
O(m^4+V_jm^4)
\]
online bit operations.

Summing over both servers,
\[
U=O((V_1+V_2+2)m^4).
\]

Both Hamming balls contain the zero vector, so \(V_1+V_2\ge2\).
It follows that
\[
U=O((V_1+V_2)m^4).
\]

Using (20) and (31),
\[
\boxed{
U=O\left(n^{1079/1330}(\log_2 n)^4\right).
}
\tag{37}
\]

This includes all charged probes and all local computation by both
servers. In particular, the proof does not treat an entire Hamming-ball
answer as a single operation.

### 10.6. Claim 5: Total online client work \(L\)

The client computes the parameters and Pascal table, and lexicographically
unranks \(E(i)\), in \(O(m^4)\) bit operations by Sections 9.2 and 9.3.

Sampling the \(m\) random bits, constructing \(v=1_W\), forming the two
queries, and transmitting their bits are all covered by an additional
\(O(m^4)\) allowance.

For reconstruction, the client repeats the two public Hamming-ball
enumerations, with one iteration per received bit.

For a given offset \(e\), the required selection criterion is
\[
\operatorname{supp}(e)\subseteq W
\quad\Longleftrightarrow\quad
e\mathbin{\&}\neg1_W=0,
\]
where the bitwise complement is restricted to the \(m\) coordinates.

The test can be performed by scanning the explicit masks. If the test
succeeds, the client XORs the received bit into its accumulator.

An \(O(m^4)\) allowance per reply bit covers the iterator, mask
construction, input handling, support test, conditional XOR, and local
bookkeeping.

The client does not separately enumerate all \(2^D\) subcube points.
The required points are selected during the two reply scans.

The total client work is therefore
\[
L=O(m^4+(V_1+V_2)m^4).
\]

Using \(V_1+V_2\ge2\), (20), and (31),
\[
\boxed{
L=O\left(n^{1079/1330}(\log_2 n)^4\right).
}
\tag{38}
\]

The bound includes query generation, client randomness, communication
handling, and decoding.

### 10.7. Worst-case interpretation

The sizes \(m,D,k_1,k_2,V_1,V_2\) depend only on \(n\).

The parameter-selection and combination-enumeration algorithms have the
stated worst-case operation bounds. Unranking is bounded uniformly over
all requested indices. Each server emits a fixed number of response bits
and performs a fixed number of data probes regardless of the database
contents or received query.

The client draws exactly \(m\) random bits without rejection sampling.
The correctness argument holds for every value of these bits.

Consequently, all six bounds hold in the worst case over databases,
requested indices, and client randomness. None of the bounds is merely
expected or amortized.

## 11. Joint envelopes, indices, and admission inequalities

Combining (33)–(38), the following six envelopes hold simultaneously for
the construction of Sections 2–4:

\[
\boxed{
\begin{aligned}
T(n)&=O(n^{1079/1330}),\\
S(n)&=O(n\log_2 n),\\
C(n)&=O(n^{1079/1330}),\\
P(n)&=O(n(\log_2 n)^4),\\
U(n)&=O(n^{1079/1330}(\log_2 n)^4),\\
L(n)&=O(n^{1079/1330}(\log_2 n)^4).
\end{aligned}
}
\]

For the structured-bound grammar, the polynomial and logarithmic
exponent pairs in the required order are

| Resource | Polynomial exponent | Logarithmic exponent |
|---|---:|---:|
| \(T\) | \(1079/1330\) | \(0\) |
| \(S\) | \(1\) | \(1\) |
| \(C\) | \(1079/1330\) | \(0\) |
| \(P\) | \(1\) | \(4\) |
| \(U\) | \(1079/1330\) | \(4\) |
| \(L\) | \(1079/1330\) | \(4\) |

All polynomial exponents are positive. The corresponding growth indices
are therefore
\[
\left(
\frac{1079}{1330},\
1,\
\frac{1079}{1330},\
1,\
\frac{1079}{1330},\
\frac{1079}{1330}
\right).
\]

The fraction \(1079/1330\) is reduced. Indeed,
\[
\begin{aligned}
1330&=1079+251,\\
1079&=4\cdot251+75,\\
251&=3\cdot75+26,\\
75&=2\cdot26+23,\\
26&=23+3,\\
23&=7\cdot3+2,\\
3&=2+1.
\end{aligned}
\]
Thus its numerator and denominator have greatest common divisor one.

The storage pair satisfies
\[
(1,1)\le(1,2).
\]

The preprocessing polynomial exponent satisfies
\[
1\le3.
\]

The communication, total server online work, and client work polynomial
exponents satisfy
\[
\frac{1079}{1330}<\frac9{10},
\]
because
\[
1079\cdot10=10790<11970=9\cdot1330.
\]

The server-work envelope also strictly improves on the supplied
reference envelope:
\[
\frac{1079}{1330}<\frac{41}{50},
\]
because
\[
1079\cdot50=53950<54530=41\cdot1330.
\]

The exact difference of these two polynomial exponents is
\[
\frac{41}{50}-\frac{1079}{1330}
=\frac{29}{3325}>0.
\]

Accordingly, the claimed server-work growth index is
\[
\boxed{k(B_U)=\frac{1079}{1330}.}
\]

No constant-probe milestone is claimed. The corresponding
`constant_probe_bound` entry is null.

The construction, correctness proof, perfect one-server privacy proof,
and all six resource estimates use the same parameter choice throughout.
The exponent refinement relies on the strict integer-certified entropy
inequality, rather than a claim of a new underlying asymptotic PIR family.
