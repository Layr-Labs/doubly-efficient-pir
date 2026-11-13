This is a retained reference appendix; tree_composition.md defines the actual final scheme.

# FINAL unrestricted whole-cube quartet candidate

The complete reference R is stride_windows.md and its retained proof chain. This appendix considers the already proved ORIGINAL-Q two-free-label-bit quartet kernel on the least padded whole cube for every public n, without requiring that R selected a shifted-full helper or that a historical reference storage comparison pass. Those restrictions were sufficient for earlier constructions but are unnecessary under this final scheme's charged S=O(nlog²n) envelope. This is a new public override with strict probe and nonincreasing communication guards. All six final envelopes and their exact indices in bounds.json remain unchanged. No smaller growth index, optimality or pointwise actual-cost comparison is asserted.

## Uniform public choice

Regenerate the complete R plan and its exact guaranteed total budgets T_R,C_R first, including every original reference guard and its actual selected branch. Let e be the least positive EVEN integer with N=2^e>=n. If e<4, retain R. Otherwise compute the original radial coefficient array c_s for dimension m=e-2 using proof.md, including zero filtering, and p=sum_s C(m,s)1[c_s!=0]. Define

J=6p+floor((520+34p)/81), T_W=2J, C_W=2e+2J, S_W=22N per server.

Choose the new whole-helper branch ONLY if T_W<T_R AND C_W<=C_R. There is NO comparison S_W<=S_R and no requirement about R's selected helper type. All choices are public and DB/target/randomness independent. If the guard fails, retain R's five algorithms and exact representation unchanged. These are comparisons of proved upper budgets, not of pointwise actual read/reply lengths. Every state increase on an accepted branch is fully charged by S_W. The public coefficient/count calculation costs polynomial(e) exact bit operations, in addition to R's separately charged planning.

## Exact selected construction and physical state

When selected, pad the actual n bits with zeros to length N; there is one helper, no raw intervals and no residual reference helper. For each e-bit label u set ctilde_u=c_|u>>2|. Active labels are all (v<<2) xor h, where v is active in dimension m and h=0..3. There are4p terms, grouped in p quartets. Use ORIGINAL Q_e, its polar B and invertible M, and physical offset M*u. The logical tables are F_t(x)=sum_v z_v(-1)^(Q_e(x+v)+t Q_e(v)) over F3, built by the original signed Walsh algorithm. Every sign and client Q_e(I) factor is ORIGINAL Q, not Qprime.

The lifted Fourier kernel is zero unless the two low input bits are00; there it is4g_m(x>>2)=g_m(x>>2) in F3. Also Q_e(00,y)=Q_m(y). Thus the kernel equals delta0 on the Q_e cone, proving weighted reconstruction(H) with physical M exactly as in quad_equivariant.md. This argument does not assume M preserves the cone. Every field's coefficient and phase is used separately.

Use EXACTLY the literal81-word componentwise-F3 code, predicate set S, long set L, four coordinate-XOR permutations and physical representative packing of quad_equivariant.md. These are NOT the later canonical cyclic-integer codes. Only S,L and codeword lengths are invariant under the four permutations; the literal tree is not invariant and no tree automorphism is used. Predicate planes and selectors occupy only the N/4 physical representatives. At representative q choose the least full-cost mode including its header; at an orbit mate force the permuted mode. Complete decoding of the stored representative header, mode permutation, and reencoding use equal6/7 lengths. Transport predicates with S invariance, and transport the full-cost minimizer using L/length invariance. The exact state is81N/4 predicate bits plus7N/4 selector bits =22N per server, including every selector pad. No logical field, uncharged coefficient table or reference state is retained.

## Five algorithms

Preprocess first computes the public decision. If fallback is chosen, execute R's full Preprocess. Otherwise build only the selected whole-helper F_t tables,81 histograms, equivariant full-cost modes, quarter predicate planes and selectors just specified. Charge every input pad, temporary allocation, integer histogram operation, stored bit, copy and erasure; erase all logical tables and workspaces. There is no need to physically construct R's private encodings for a public comparison. If an implementation does construct temporary reference states, their setup/copy/erasure is also within the included R bound and must be charged.

Query regenerates the complete public decision. On fallback use R.Query. On the selected branch convert the external target i in[n] to zero-based I=i-1 in[0,n), then sample uniform e-bit r and send q0=r,q1=r xor I, one vector to each physical server. Answer regenerates the decision and uses the declared quarter state addresses: parse the representative header, transform its mode at q, iterate anchors v<<2 in weight/lexicographic order, and emit the literal translated code for each four-field word using one physical predicate read per emitted bit. The complete per-server read/reply budget is J by full-cost averaging. Decode regenerates the decision, parses both headers and every four-field word, and applies (H) with ctilde and the original signs to recover the requested input bit DB[i] (the finite prototype arrays use zero-based index I). It charges every coefficient, parity, address and prefix operation. There is no target-bearing raw layout, hidden metadata, private hint, persistent client state or additional communication round.

On selected branches the lifted cone identity proves correctness for every actual DB, target and both masks; padded zero bits are simply fixed input values. The individual complete server view is a deterministic function of its setup state, public n/decision and uniform q_t. Its distribution is independent of I, so privacy is perfect without computational assumptions. Fallback preserves R's complete-view proof. Mixing these public branches preserves both properties for the one final scheme.

## Simultaneous bounds and reference independence

For n>=2, the least even padded dimension satisfies N<4n and e<=log2 n+2. Selected storage22N is therefore O(n), even if it exceeds S_R, and is within the final O(nlog²n) envelope. Whole-helper setup costs O(Ne²) with a fixed81 convolutions, all O(e)-bit integer work, modes, physical planes, copies and erasures included. R planning is bounded by its already proved O(n^a) online public work, which is O(n) since a<1; R setup, if temporarily performed, is O(nlog⁴n). Thus selected/fallback setup jointly remains O(nlog⁴n), and their persistent states jointly O(nlog²n).

The original support bound gives p<=2*2^(gamma(e-2)), so the selected branch alone has T_W,C_W=O(n^gamma). The strict guard additionally ensures total guaranteed T never increases relative to R and C never increases. Selected answer/client field and prefix work is O((p+1)poly(e)), and all R public planning is separately charged O(n^a), including the stride DP's explicitly proved2^o(e) cost. Section12's exact positive gamma<a margin absorbs the new fixed logarithmic factors, giving both U,L O(n^a). These are simultaneous worst-case bounds over all DBs, targets and randomness branches. No inherited historical S guard is needed for this proof. The same exact rational exponent and all six AST envelopes remain valid; this is an upper-budget improvement at finite sizes, not an attained worst-case or lower-bound result.

## Executed finite evidence

Root prototype tests120 full retrievals on sizes255,256,257,4095,4096, each with zero/random DB, four targets and three mask choices. Exact physical state lengths, read totals, wire totals and reconstruction all pass. New branches select at255,256,4095,4096;257 exercises exact fallback. Public budgets:

| n | reference T/C | final T/C | reference states | final states |
|---|---|---|---|---|
|255|126/142|114/130|1280/1280|5632/5632|
|256|120/168|114/130|1280/1280|5632/5632|
|257|121/169|121/169|1281/1280|1281/1280|
|4095|888/968|872/896|102400/102400|90112/90112|
|4096|888/968|872/896|102400/102400|90112/90112|

States are exact retained bits. At255/256 storage increases and is explicitly charged; at4095/4096 it decreases. No pointwise actual-cost comparison follows from these guaranteed budgets. The existing tiny exponent margin and the fallback stride large-state limitations are unchanged. The benchmark is proof-only, and these small selected encodings were actually built on this VM.
