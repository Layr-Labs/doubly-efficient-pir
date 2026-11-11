# Scaling the smooth affine-coset protocol

The previous finite smooth decoder has a useful exact generalization, but its fixed-subspace form has a capacity barrier. This is a scoped derivation, not a general PIR bound or a novelty claim.

## Model

Let G=F2^s and choose distinct characters indexed by B subset G. Encode n=|B| independent F_p symbols, for odd p, as

    g(x)=sum_{b in B} d_b (-1)^(b dot x).

Both servers store all2^s values. Fix a public k-dimensional subspace U. Each server reads one complete affine coset of U and sends its values. The client may use arbitrary target-dependent randomized pairing of cosets, provided one-server privacy holds; the impossibility argument below does not even require privacy.

## Necessary and sufficient algebraic condition

Partition B by restrictions of its characters to U. There are at most2^k fibers. Fourier transforming each coset response along U is invertible in odd characteristic, and separates these fibers. For a particular fiber, the two replies supply only two scalar character evaluations on the quotient G/U, of dimension l=s-k. Data coefficients in other fibers are independent, so their measurements cannot help recover this fiber's target.

For target t in a fiber F, two quotient evaluations can isolate d_t iff there exists a direction v such that

    (t+b) dot v = 1  for every b in F other than t.

To see necessity when |F|>1, write the desired coordinate as a linear combination of the two nonzero character rows. Cancellation at every other b requires their character ratios to agree, while the target ratio must differ. The only ratios are +/-1, giving the equations above. A target recoverable by an arbitrary decoder on unrestricted F_p data must also lie in the linear row span, since otherwise the measurement kernel contains a vector changing that target.

The separator equations are solvable iff t is outside the affine span of F without t. Thus EVERY coordinate in a fiber is recoverable iff the fiber is affinely independent over F2. (Singleton fibers are immediate.) Each fiber consequently contains at most l+1 characters, giving

    n <= 2^k (s-k+1).

This is also sufficient for a perfectly private sampler in this model. For target t choose a separating v, sample x uniformly in G, and query cosets x+U and x+v+U. Both coset distributions are uniform and independent of t. Let a=t restricted to U and

    h_a(x)=|U|^-1 sum_{u in U} (-1)^(t dot u) g(x+u).

Then

    d_t = [h_a(x)+(-1)^(t dot v) h_a(x+v)] / [2(-1)^(t dot x)].

The client knows x and v and can assign weights to returned entries even if servers sort the coset addresses. Neither server receives the direction v. No state or database-dependent advice is needed.

## Included finite examples

In protocols.jsonl the ambient binary dimension is s=m-1; D records the homogeneous-degree origin and is not an extra protocol parameter. protocols.jsonl supplies two explicit examples, including the selected subspace U, frequencies B, and a separator for each target. The supplementary verify.py checks every coefficient of the displayed reconstruction identity for every x and target, and checks exact whole-coset marginal distributions. The first example stores8 trits per server and recovers6 independent trits using4 trits total. The larger example stores32 trits per server and recovers20 independent trits using16 trits total. With fixed two-bit trit representations these cost16/64 stored bits per server and8/32 total bit probes respectively. Sending an s-bit representative per coset yields at most2s query bits; the responses cost the stated total probes. The client samples x using s fair bits and retains it. Both servers compute the canonically ordered coset from their own representative, with no target knowledge.

The candidate does not claim the enumeration counts in the search logs. Only the selected explicit examples and the mathematical characterization are claimed. Preprocessing stores the stated character table and discards the original database. The distinct characters are independent because the full Walsh matrix is invertible in odd characteristic. Thus independent field coordinates really can be encoded. The finite examples use fully enumerated public constants, bounded arithmetic and no private setup or retained client hints.

## Why this particular form cannot scale to the target exponent

With fixed p, quasilinear bit storage implies 2^s<=n polylog(n), hence s=O(log n). Total probes are 2^(k+1) field symbols, and the capacity inequality forces

    2^(k+1) >= 2n/(s-k+1) >= 2n/(s+1) = Omega(n/log n).

Thus this full-coset, same-fixed-U model cannot achieve any fixed exponent below1 while retaining quasilinear storage. Merely increasing the eigenspace or optimizing the fixed subspace does not solve the scaling problem.

Scope matters: unrestricted independent FIELD coefficients, full coset evaluations, same fixed U at both servers, and one coset per server. Different subspaces at the two servers, random subspaces, additional structured preprocessing or different encodings are outside the bound. Binary-only coefficients with nonlinear recovery require a separate argument. Next search should allow jointly sampled different subspaces while enforcing whole-query privacy, rather than tensoring or enlarging the already bounded fixed-U construction.

## Clarifying the necessity argument

Within a restriction fiber, all frequency differences vanish on U and therefore define quotient characters. For two queried cosets with representatives x and y, put v=x+y. The ratio of their character entries at b is (-1)^(b dot v). If a fiber has at least two members, expressing its target coordinate with two rows requires cancellation at all nontarget entries. Both row coefficients must then be nonzero, since every character entry is nonzero. All nontarget ratios must be equal, while the target ratio must differ, giving exactly the separator equations. Components of other fibers cannot assist: the inverse Fourier transform separates independent data coordinates into disjoint blocks. If the target is absent from the linear row span, a vector in the measurement kernel changes its value, disproving even nonlinear recovery on unrestricted field inputs.

The equations (t+b) dot v=1 are consistent precisely when every linear dependence among their left-hand vectors has even length. An odd dependence is equivalent to expressing t as an affine combination of the other points; conversely such an affine combination gives an inconsistent odd dependence. Requiring this for every t is exactly affine independence of the fiber. Its ambient quotient dual has dimension s-k, so its maximum size is s-k+1.

For a singleton fiber, choose v=0: the formula uses two identical cosets, and division by2 is legal. For all other fibers, a separating v exists by the same consistency criterion. The filtering identity for h follows by summing a character over U: it is |U| when its restriction is trivial and0 otherwise. In the second filtered response the nontarget signs reverse relative to the target, so the numerator retains exactly2(-1)^(t dot x)d_t. All denominators are nonzero for odd p. This proves sufficiency and the exact reconstruction formula. Each transmitted representative x or x+v is uniformly distributed on G for every target, so not only the coset but the complete transmitted query is target-independent. Server state, accesses, computation and outgoing reply are functions of that query and fixed database, establishing complete-view privacy.

## Reproducibility and scope

The accompanying finite checker is supplementary. The characterization and asymptotic obstruction follow from the algebraic proof, not extrapolation from the examples. The constant odd prime field is essential to the stated bit-storage inference. The result is an explicitly restricted family, not a lower bound for arbitrary two-server PIR. Uniformity or efficient parameter selection in an unbounded family is not inferred from the existence of separators. No numeric challenge score is requested, and the hosted experiment plan is intentionally empty. These exact-coset investigations grew from the same private parallel-line mechanism as our earlier finite eigenfunction submission; this generalization explains a limitation of that route and supplies a larger example. No novelty claim is made.
