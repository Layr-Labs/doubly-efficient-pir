# A coded option on 1024 digits

Tensor one sixty-four-record transform and two
four-record transforms of the ordinary digits over
$\mathbb Z/(2^b+1)$. On each factor, with both masks
and target given, the local inverse uses contributions
$A_j+B_j=E_j$, where $E_j$ is its target functional.
Each contribution is supported in its role's transformed
coordinates on one position at width two and eight
at width six, determined by that role's own mask.
The client computes their weights and the expansion of
each $E_j$ using the local inverse.

Write
\[
M(A,E)=A_1\otimes A_2\otimes E_3+
 A_1\otimes E_2\otimes A_3+E_1\otimes A_2\otimes A_3
 -2A_1\otimes A_2\otimes A_3 .
\]
Expansion gives exactly the terms with at least two $A$'s
once each. Thus $M(A,E)+M(B,E)=E_1\otimes E_2\otimes E_3$.
Each role stores its own tensor transform. Its expansion
only needs positions selected in at least two factors.
There are $8\cdot7+56\cdot1=112$ per role. The client
evaluates both from the replies, adds, normalizes and
extracts the target bit.

## Fields and exact certificate

Try all orders of $(6,2,2)$ low factor first, with digits
and bits low ordinal first. A role's support is an XOR
translate of the reference support of fixed graph and
singleton local selections. Occupied block sizes are
therefore shift-invariant. At $h=0$ send the selected
canonical fields in increasing order with
$J_h=1024$, $P_h=R_h=112(b+1)$.
For $1\le h\le10$ use consecutive blocks of $2^h$,
$b\ge h$ and $J_h=(h+1)2^{10-h}$.
Store $b$-bit deletion ranks then the least missing labels
in $[0,2^h]$ with $h+1$ bits each. Count positive sizes
$g_1,\ldots,g_B$ by enumerating the 1024 reference positions.
Read ranks and occupied labels. In increasing block order
send ranks by frequency, then the count to increment at
the end of increasing rank order, ties by frequency.
The client repeats the order and restores the residues.
Thus $P_h=112b+(h+1)B$ and
$R_h=112b+\sum_{j=1}^B\lceil\log_2(g_j+1)\rceil$.

Use $b=\lfloor(n-2J_h)/1024\rfloor\ge\max(1,h)$ and
$s=n-2J_h-1024b$. The first two $J_h$ input prefixes
are literals on zero and one. Digits and suffix follow.
Try literal, four-record and all available sixty-four
suffixes. Store and send ordinary, prefix, suffix.
Suffix states $s,\le s$ and funded ordinary states
$1024b+J_h$ give full states $n,\le n$.

Use uniform ten-bit $r$ and $r+\Delta$. For an ordinary
target, concatenate the three local shifts, the index
at width two and exchanged halves at width six.
For a suffix target place its shift in low two or six
bits, including nested four-record shifts, with zeros
elsewhere. Literals use zero. Suffixes use the corresponding
low masks and the ordinary factors use their own projections.
All parts answer. Deterministic states and local execution
under uniform marginal masks give complete-view privacy.

For suffix probes $T_s$ and reply bits $D_s$ omit suffix
uploads and use
$W_{1024}=\max(2P_h+2J_h+T_s,2R_h+2J_h+D_s+20)$.
Minimize this certificate, ties by lexicographic factor
order, then $h$, then the stated suffix order.
At $n=10000$ use $(2,2,6)$, $h=9$, $b=9$, $J_h=20$,
$s=744$, two blocks of 56 and a sixty-four $h=6$ suffix
of width eleven with four-record tail 28.
$T_s,D_s=220,214$, so $T,C=2316,2314$.
At $n=16384$ use the same factor order, $h=10,b=15,J_h=11$,
$s=1002$, one block of 112, sixty-four $h=6$ suffix,
$T_s,D_s=286,280$, so $T,C=3690,3696$.

Fixed local dyadic transforms along axes, arithmetic,
rank comparisons, scans, sorting and charged full addresses
cost $O(n\ell)$ in setup and online, including the suffix.
Since $b=(n-O(1))/1024$, this certificate is linear and
the main palette wins eventually.
