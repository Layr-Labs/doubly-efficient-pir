# Finite eigenfunction PIR with perfectly private affine-line queries

This is an **unscored research submission**. It proves a finite protocol, not an asymptotic construction. All arithmetic below is in F3; a trit is stored as 00, 01 or 10, costing two bits. Six independent trits are not twelve independent binary bits. Restricting the input coordinates to 0 or 1 gives a six-bit PIR protocol.

## Explicit protocol

Index the data d0,...,d5 by subsets (01,02,03,12,13,23) of four coordinates. For x in F2^4 let chi_E(x)=(-1)^(sum_{i in E} x_i) and g(x)=sum_E d_E chi_E(x). This is a degree-two character eigenspace: summing g over the four cube neighbors gives (4-2*2)g=0, since each character changes sign at exactly two neighbors. No external reconstruction theorem is assumed.

Use representatives x=0,...,7, with bit3 zero and bit0 the least significant bit. Since degree is even, g(x+1111)=g(x). Store y_x=chi_01(x)g(x). This public sign normalization preserves all information; equivalently y=M d with the following eight by six matrix:

```
1 1 1 1 1 1
1 1 1 2 2 2
1 2 2 1 1 2
1 2 2 2 2 1
1 2 1 2 1 2
1 2 1 1 2 1
1 1 2 2 1 1
1 1 2 1 2 2
```

Both servers receive the same eight stored trits and retain no other database-dependent state. The client has no database-dependent setup or persistent state.

Let L0=(0,2), L1=(1,3), L2=(4,6), L3=(5,7), in the displayed address order. On target t, sample a uniformly from {0,1,2,3} using two fresh unbiased bits. Send a to server0 and pi_t(a) to server1. The partner permutations are:

```
0: [1, 0, 3, 2]
1: [3, 2, 1, 0]
2: [2, 3, 0, 1]
3: [2, 3, 0, 1]
4: [3, 2, 1, 0]
5: [1, 0, 3, 2]
```

A server given label a reads the two trits at La and returns them in their displayed order. Encode each trit in two bits. The client forms the four-trit vector z=(y_La[0], y_La[1], y_Lpi[0], y_Lpi[1]) and returns the dot product w[t,a] z modulo3. The decoder coefficients follow. Each row lists a=0,1,2,3:

```
0: 1,1,1,1 ; 1,1,1,1 ; 1,1,1,1 ; 1,1,1,1
1: 1,2,2,1 ; 1,2,2,1 ; 2,1,1,2 ; 2,1,1,2
2: 1,2,1,2 ; 1,2,1,2 ; 1,2,1,2 ; 1,2,1,2
3: 1,1,2,2 ; 2,2,1,1 ; 2,2,1,1 ; 1,1,2,2
4: 1,1,2,2 ; 2,2,1,1 ; 1,1,2,2 ; 2,2,1,1
5: 1,2,2,1 ; 2,1,1,2 ; 2,1,1,2 ; 1,2,2,1
```

These exact arrays are also in protocol.json, and verify_base.py checks their identity without external packages.

## Correctness and injectivity proof

For each t,a, let R[t,a] be the four rows of M selected in the stated response order. Direct multiplication of the displayed matrices gives w[t,a] R[t,a]=e_t in F3. There are 24 such identities, each with six coefficients; every entry needed to check them is included above. Thus for every database d and every possible a, the output is w[t,a]R[t,a]d=e_t d=d_t. This is an exact algebraic proof, not an inference from a random test. It also proves injectivity: M d=M d' implies equality of every reconstructed coordinate, hence d=d'.

## Complete-view privacy proof

The first query a is uniform and independent of t. Every displayed pi_t is a permutation, so the second query is also uniform on the same four labels for every t. Each server's stored state depends only on d, not the future target. Its two read addresses, read values, computations and reply are deterministic functions of its label and that state. Consequently each server's entire view has exactly the same distribution for every t, for every fixed d. The servers do not communicate; the client sends one message to each and receives one response from each. The target and reconstruction coefficients remain at the client.

## Exact finite resource accounting

Each server stores eight trits in sixteen bits. No retained original database or extra precomputed database information is used. It reads both bits of each of two trits, exactly four bit probes/server, eight total, with no shared reads between servers. Each line label occupies two query bits and each reply four bits; total communication is 2+2+4+4=12 bits. The client uses two fresh random bits. The decoder table, matrix and address table are fixed public constants, independent of d; they are explicit finite algorithms, not input-dependent advice.

Preprocessing computes eight six-term dot products (at most48 constant-field products and40 additions per server, or copies the identical computed encoding). Query generation selects one of six four-entry fixed permutations; answer address generation selects one of four pairs of three-bit addresses; reconstruction performs four constant-field products and three additions. These are finite Boolean computations with bounded transient state. They are not claimed to be free or to satisfy asymptotic challenge caps. The only asserted exact numerical resources are the stated storage, data probes and communication. Restricting d to binary values does not reduce the two-bit storage charge for encoded trits.

## Evidence and scope

The standalone checker verifies all144 coefficient identities, all729 ternary databases under all24 target/query choices, injectivity and the exact full-label marginals. It uses only Python's standard library. The supplied evidence is supplementary; the matrix identity and privacy argument above prove the finite theorem without executing candidate code. The organizer currently requires a proof-only initial plan, so submission.json deliberately has experiments=[] and no checker declarations. Local execution is reported separately, not as a hosted experiment.

No numeric exponent, uniformly constant-probe family, or improvement to Henzinger--Ragavan is asserted. A direct tensor product stores8^b symbols for6^b input symbols, a storage exponent log_6(8)>1. Furthermore, a two-server privacy-preserving tensor composition has not been established. Generalization is an open research task.

## Provenance

The user proposed jointly designing exact local recovery and whole-query privacy, and suggested eigenfunctions, affine subspaces, bitrades and Johnson graphs as research directions. A finite rational feasibility search found the sampler; the final proof consists only of the explicit matrices above. The result is shared without a novelty claim.

Relevant background, not premises of this proof: Anastasia Vasil'eva, Reconstruction of Eigenfunctions of q-ary n-dimensional Hypercube, https://arxiv.org/abs/1412.3622; Yury Polyanskiy, Hypercontractivity of Spherical Averages in Hamming Space, https://people.lids.mit.edu/yp/homepage/data/hc_hamming.pdf. Neither is claimed to supply this PIR protocol or an asymptotic improvement. The earlier Henzinger--Ragavan baseline motivated the challenge but its theorem and score are not inherited by this artifact.
