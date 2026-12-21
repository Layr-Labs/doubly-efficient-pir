# A pointwise obstruction to hiding fewer pivot digits by changing the tag basis

Here is a separate result on the direct enumeration step. It applies to *candidate* pivot lists, with a precise qualification about pruning below. The linear map on the tags may be different for every target. In fact no linearity in the tag is needed.

## Statement

Work over the binary field. Put $b=h_0+h$, and let $P\subseteq\mathbb F_2^b$ be a set of pivot labels. Suppose each $a\in P$ admits a graph
$$
 B_a=\{(q_0,M_aq_0+c_a):q_0\in\mathbb F_2^{h_0}\},
 \qquad B_a\cap P=\{a\},
$$
where $M_a$ has $h$ rows and $h_0$ columns, and $c_a$ has length $h$. For each tag $u$, choose arbitrary length-$h$ vectors $t_a(u)$ and form
$$
 B_a(u)=B_a+(0,t_a(u)),\qquad
 D_u=\bigcup_{a\in P} B_a(u).
$$
For example $t_a(u)=A_a u$ implements a separate invertible change of tag basis for each label. For every tag, let $r_u$ be the binary rank of the matrix with rows $1_{B_a(u)}$ and columns the $2^b$ pivot points.

**Pointwise bound.** For every integer $0\le d\le h$ and every $u$,
$$
 |P|\le \sum_{j=0}^{h-d-1}\binom bj
       + r_u\sum_{j=0}^{d}\binom hj,
 \qquad r_u\le |D_u|. \tag{G}
$$
An empty sum is zero. In particular, if $b\to\infty$, $h=b/2+o(b)$ and $|P|=2^{b-o(b)}$, then
$$
 |D_u|\ge r_u\ge 2^{b-o(b)}
$$
uniformly over tags and choices of translations. The hypotheses allow a middle layer or a constant-density subfamily of it, and $h-h_0$ need not be bounded.

## Proof

Represent Boolean functions by multilinear polynomials over $\mathbb F_2$. Such a representation is unique since the evaluation matrix for the squarefree monomials on the binary cube is the subset inclusion matrix, triangular with unit diagonal when sets are ordered by size. Denote the shifted graph indicators by $g_{a,u}$. With $x=(q_0,q_1)$ they have degree at most $h$ by the formula
$$
 g_{a,u}(x)=\prod_{i=1}^{h}(1+(q_1)_i+(M_aq_0)_i+(c_a)_i+t_a(u)_i),
$$
reducing powers of Boolean variables to the first power. For $J\subseteq[h]$, let $\partial_J$ be the linear operator on multilinear representatives that deletes the $q_1$ variables in $J$ from monomials containing all of them and kills the other monomials. Expanding a translation one monomial at a time gives
$$
 1_{B_a}(x)=g_{a,u}(x+(0,t_a(u)))
 =\sum_{J\subseteq[h]}\Big(\prod_{i\in J}t_a(u)_i\Big)\partial_J g_{a,u}(x).
$$
All terms with $|J|>d$ belong to the space of degree at most $h-d-1$, of dimension given by the first sum in (G). For each remaining $J$, the span of the functions $\partial_J g_{a,u}$ has dimension at most $r_u$ by linearity. On the other hand the unshifted indicators are independent because restriction to $P$ gives the identity matrix. Adding the dimension bounds proves the first inequality. The second follows because all columns outside $D_u$ are zero.

For the asymptotic conclusion fix any $0<\varepsilon<1/4$ and take $d=\lceil\varepsilon b\rceil$. For all sufficiently large $b$ the first sum is at most $2^{b H_2(1/2-\varepsilon/2)}=o(|P|)$, with $H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$. Indeed for $0<x<1/2$ the binomial theorem applied to $(x+1-x)^b$ bounds $\sum_{j\le bx}\binom bj$ by $x^{-bx}(1-x)^{-b(1-x)}$, since the weight $x^j(1-x)^{b-j}$ is decreasing. The second sum is at most $\sum_{j\le d}\binom bj\le 2^{b H_2(2\varepsilon)}$ for large $b$. Thus $\liminf b^{-1}\log_2 r_u\ge1-H_2(2\varepsilon)$ uniformly. Sending $\varepsilon$ to zero proves the claim.

## Scope for PIR

Fix one first-server query in the common support of all targets. Under perfect privacy, each target has some execution giving that query. Choose one such execution for each pivot label, with any valid suffix index. Suppose that for each tag $u$ the first server must include all possible pivot candidates along the translated graphs and, per candidate, at least $W(u)$ suffix entries. The graphs and translations above can be taken from those executions. Count distinct pivots within a tag and charge tags separately. The total count for any tag set $U$ is then at least
$$
 2^{b-o(b)}\sum_{u\in U} W(u).
$$
The estimate loses no exponential factor even for weights concentrated on a small set of tags. It includes $W(u)=2^{N-|Gu|}$ for a single common binary erasure matrix $G$, as well as arbitrary other nonnegative tag weights. Changing a hidden triangular mask from one target to another cannot by itself lower the exponent in this accounting.

The qualification about candidate lists matters. The pointwise conclusion need not hold for $D_u\cap P$. For instance take the middle layer of the $2h$-cube restricted to labels containing the first bit. For each label fix all its one positions to one and leave the other positions free. These affine flats isolate the labels. Translating every flat by the first unit vector forces every point outside that restricted layer. This example can also be expressed as graphs on a common decomposition after retaining a constant fraction of the labels. To see this, choose a uniform binary $2h$-by-$h$ matrix $R$ conditioned on its first column being that unit vector. On each label's one positions the restricted matrix is invertible with probability $\prod_{i=1}^{h-1}(1-2^{-i})\ge1/4$ by successively extending an independent list of columns (bound the product from $i=2$ on by $1-\sum_{i=2}^{\infty}2^{-i}$). Retain the successful labels for a choice achieving the mean or better, and complete $R$ to a basis $[Z\mid R]$. In those coordinates the fixed one positions uniquely determine $q_1$ given $q_0$, and the translation is in the $q_1$ coordinates. Hence the theorem concerns the entire candidate set. It also leaves open algorithms that combine different tags, weight different $q_0$ unequally within a tag, or let the translation depend on $q_0$.

## If invalid pivot labels are skipped

An averaged conclusion survives pruning for invertible linear changes of basis. Suppose $t_a(u)=A_a u$ for $u\in\mathbb F_2^h$ and invertible $h$-by-$h$ matrices $A_a$. Write $D'_u=D_u\cap P$. For every $0\le d\le h$,
$$
 \sum_{u\ne0}|D'_u|\ge
 2^d\left(|P|-\sum_{j=0}^d\binom bj\right). \tag{H}
$$
Under the same asymptotic hypotheses as (G), the left side is $2^{b+h-o(b)}$. This is an unweighted sum. The example above shows why the pruned statement cannot hold with arbitrary nonnegative tag weights, even when all $A_a$ are the identity.

For the proof, given $x=(q_0,q_1)\in P$, the unique tag for which $x\in B_a(u)$ is
$$
 v_a(x)=A_a^{-1}(q_1+M_a q_0+c_a).
$$
It is affine in $x$, and it vanishes precisely when $x=a$ on $P$. Let $T_x=\{v_a(x):a\in P\}$. This set contains zero. Counting distinct incidences $(x,u)$ gives
$$
 \sum_{u\ne0}|D'_u|=\sum_{x\in P}(|T_x|-1).
$$
Draw one binary $d$-by-$h$ matrix $L$ with independent uniform entries. Call $x$ good if $\ker L$ misses $T_x\setminus\{0\}$. Each fixed nonzero vector is annihilated with probability $2^{-d}$, so the expected number of good points is at least $|P|-2^{-d}\sum_{x\in P}(|T_x|-1)$ by the union bound.

For every fixed $L$ the polynomials
$$
 p_a(x)=\prod_{j=1}^d(1+(L v_a(x))_j)
$$
have degree at most $d$. For good $x$ their values equal $[x=a]$. Thus the polynomials indexed by the good labels are independent, and there are at most $\sum_{j=0}^d\binom bj$ such labels. Comparing with the expectation proves (H). Finally take $d=\lfloor(1/2-\varepsilon)b\rfloor$ with any fixed $0<\varepsilon<1/4$. For sufficiently large $b$ this satisfies $0\le d\le h$, and the binomial tail bound used for (G) makes the subtracted term $o(|P|)$. Send $\varepsilon$ to zero and use the trivial upper bound $2^h|P|$ to obtain the asserted exponent.

## When private shares force the hidden shift to have high entropy

We now relate (G) to the two-list theorem in `proof.md`. Suppose $b=h_0+h$, $m=b+N$, $b\to\infty$, $h=b/2+o(b)$ and $|P|=2^{b-o(b)}$. Use a common $G$ across outer labels. Take fixed graphs and translations as in (G), independent of the sharing coins. For each interpolated tag $(q_0,u)$ and each target pivot $a\in P$, suppose the two servers hold binary $h$-vector shares $X_1,X_2$ with
$$
 X_1+X_2=M_a q_0+c_a+t_a(u).
$$
Each share separately has a distribution independent of $a$. The hidden shift $X$ is $X_2$, or a fixed translate thereof. Keep all other hypotheses on the lists in Section 1 of `proof.md`, including the entropy bound on the suffix shift. In particular the choices of mode, cover and degree set are fixed per tag. Under these assumptions the conclusion (1) there still holds, without imposing an entropy hypothesis on $X$.

To prove this, fix $u$. Let $B(q_0)$ be the set of possible right sides as $a$ varies. We have $\sum_{q_0}|B(q_0)|=|D_u|\ge 2^{b-e_b}$ for a single $e_b=o(b)$, $e_b\ge0$, by (G). Terms smaller than $2^{h-e_b-1}$ contribute at most half the lower bound. Since each term is at most $2^h$, there are at least $2^{h_0-e_b-1}$ outer labels attaining that threshold. For any one of these labels in interpolation mode, the law of $X_2$ is the translate of the common law of $X_1$ by **every** element of $B(q_0)$. Thus it is invariant under differences from any fixed element of $B(q_0)$, so each atom has probability at most $1/|B(q_0)|$. Its Shannon entropy is at least $h-e_b-1$ bits. In direct mode the charged cost requires no distributional hypothesis.

Retain only these large terms for each $u$. On the weights used in Section 5 of `proof.md`, every retained term obeys its uniform tag bound. The common matrix makes the weight the same for all outer labels at that $u$. Summing first over retained labels and then over tags loses at most a factor $2^{e_b+1}$ in that argument. This is subexponential in $m$. In the regimes where the projection or the number of tags suffices, that argument is unchanged. This establishes the assertion.

## A sharper exponent for direct lists

One can also combine (G) with a different choice of spectral level. Under the same size assumptions as in the preceding section, consider the smaller direct count
$$
 W^{\rm dir}_m=2^N+\sum_{0\ne u\in\mathbb F_2^h}|D_u|\,2^{N-|Gu|}.
$$
It counts distinct candidate pivots within each tag, including those outside $P$, and requires no hidden-share hypothesis. For every common binary matrix $G$,
$$
 \liminf_{m\to\infty}\frac{\log_2 W^{\rm dir}_m}{m}\ge .78219 .
$$

Indeed set $A'= .78219$, $R'=(1-A')/(2A')$, $z'=.362$, $\ell'=1-z'$ and $\tau'=1/2-\sqrt{z'\ell'}$. The estimates
$$
 H_2(\tau')<.1382<R',\qquad
 H_2(z')>.94433,\qquad 1+z'-H_2(z')<.41767<3R'
$$
follow from the rational log procedure in Section 6 of `proof.md`, with the same square-root rounding. For example $H_2(\tau')$ lies between $.138178$ and $.138179$ and $H_2(z')$ between $.9443308$ and $.9443309$.

On a subsequence with $N/m$ tending to at least $A'$, use the projection term. If the limit is zero, use (G) and count all $2^h-1$ nonzero tags, each with suffix factor at least one. Otherwise, when the limit is strictly between zero and $A'$, we have $\liminf h/N\ge R'$. Lemma 1 of `proof.md` holds with the primed constants since its proof uses only $0<z'<1/2$ and $H_2(\tau')<R'$. Denote the resulting function and weights by $\Psi_{\rm new},M_{N,\rm new}$. Its derivative on $s\ge\ell'$ is at most $\ln(\ell'/z')<\ln 2$. At the endpoint $\Psi_{\rm new}(\ell')=(1-H_2(z'))\ln 2$. Thus on the support of the weights, including $s=\ell'-o(1)$, (3) there gives
$$
 2^{Ns}\ge 2^{N(H_2(z')-z')-o(N)} M_{N,\rm new}(w),\qquad s=1-w/N.
$$
Apply (G) and the primed version of (2) to get
$$
 \log_2 W^{\rm dir}_m
 \ge m+h-N(1+z'-H_2(z'))-o(m)
 \ge m-2R'N-o(m).
$$
The last inequality uses $h\ge R'N-o(m)$. Since $1-2R'A'=A'$, the limiting claim follows.

The pivot graph model comes from the label isolation in [sragavan99's construction, Sections 4 and 10](https://github.com/Layr-Labs/doubly-efficient-pir/blob/b24744adc7528dc9df29d9a6f442fe710ee3381f/submission/proof.md) and its [decoupled variant](https://github.com/Layr-Labs/doubly-efficient-pir/blob/20668c5561c41450f45caaacee61e03720861ffe/submission/proof.md). The translation inequality, pruning estimate and applications here are derived independently of their correctness claims.
