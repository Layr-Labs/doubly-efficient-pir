# Transient prime-residue conversion

Use this only in the packed setup branch of a component
of true size $s=bM\ge\sqrt n$, $M=2^p$. In that branch
$p=\Theta(\ell)$ and $b=\Theta(p)$. Each integer
Walsh coefficient of $b$-bit input digits is between
$-M(2^b-1)$ and $M(2^b-1)$. Use a product $J$ of
distinct primes exceeding $2^{p+b+1}$ to recover
every such integer exactly. Only its canonical remainder
modulo $Q=2^b+1$ is needed by the later setup.

## Public prime selection

Enumerate primes in $(p,p^2]$ by trial division,
in increasing order, and stop at the first product
above $2^{p+b+1}$. If the list is exhausted, use
the direct branch in setup.md. Selection, product
arithmetic and all public constants below use
polynomial bit work in $\ell$ per component.

To prove the guard eventually passes, put
$m=\lfloor p^2/2\rfloor$ and consider $\binom{2m}{m}$.
Each prime $q\le 2m$ has exponent
$\sum_{k\ge1}(\lfloor2m/q^k\rfloor-2\lfloor m/q^k\rfloor)
\le\lfloor\log_q(2m)\rfloor$ because each summand is at
most one. Thus $\binom{2m}{m}\le (2m)^{\pi(2m)}$,
where $\pi(x)$ counts primes at most $x$.
The middle coefficient is the largest of the $2m+1$
binomial coefficients and is at least $2^{2m}/(2m+1)$.
It follows that $\pi(2m)=\Omega(p^2/\log p)$, and
discarding primes at most $p$ loses at most $p$.
Each chosen prime has $\Theta(\log p)$ bits. Hence
the required product exists for large $p$, and the
number $k$ of selected primes is $\Theta(p/\log p)$.
The product has $O(p)$ bits by the stopping rule.

## Arithmetic in local banks

Build a balanced binary tree on the prime list by
splitting the number of leaves as evenly as possible.
Store the product of the leaf primes at each node.
At a node of product bit length $K$ and its two
children with products $A,B$, precompute $A^{-1}\bmod B$
by the integer Euclidean algorithm. The factors are
coprime. Also precompute reciprocals for every modulus
and dividend size used below. These are public constants.
Schoolbook multiplication, division and the Euclidean
algorithm suffice in this polynomial setup.

For dividend $0\le x<2^H$ and public modulus $m$
of at most $H$ bits, precompute
$\mu=\lfloor2^H/m\rfloor$. The integer
$q_0=\lfloor x\mu/2^H\rfloor$ differs from
$\lfloor x/m\rfloor$ by at most one and never exceeds
it, because $0\le x/m-x\mu/2^H<1$.
Subtract $q_0m$ and conditionally subtract $m$ once
to obtain the canonical remainder. The multiplications
and shifts involve $O(H)$ bits. At each node use
an $H=O(K)$ allowing all of its prescribed dividends,
including products of two $K$-bit factors. Precompute
the analogous constant for final reduction modulo $Q$.

For multiplication of $H$-bit integers, split each
operand into two halves. Compute the low and high
products and the product of the two signed differences
between halves. The cross sum is the sum of the high
and low products minus the product of those differences
when the differences are high minus low in both
operands. Thus three products of at most
$\lceil H/2\rceil$ bits, plus linear shifts, signed
additions and subtractions, suffice. With padding to
a power of two this is the Karatsuba–Ofman recurrence
and uses $O(H^{\log_2 3})$ Boolean bit operations.
The conversions for a single record can be evaluated
in working banks of polynomial size in $p$, using
$O(\log p)$ bits per local address. Charging each
elementary local bit transfer and index operations
within these banks gives
$O(H^{\log_2 3}\operatorname{polylog}(p))$ per node.
Equivalently one can generate the same recursive bit
circuits once and evaluate their wires with that local
address charge. The total sizes are polynomial in $p$.

## Reduction, transformation and reconstruction

Copy one input digit into a local bank and propagate
its remainders down the tree. A node receives the
canonical residue modulo its product and reduces it
modulo each child's product using the reciprocal
steps above. The root digit is already below $J$.
Write each resulting residue to its temporary prime
array. After the packed Walsh sweeps of setup.md
the prime arrays contain the integer Walsh residues,
because transformations modulo each prime commute
with taking remainders of integer sums and differences.

For each frequency read one residue per prime into
a local bank. Combine up the same tree. Given
$x\in[0,A)$ and $y\in[0,B)$, reduce $x$ modulo
$B$, subtract it from $y$ modulo $B$, and multiply
by $A^{-1}\bmod B$ and reduce again, obtaining
$t\in[0,B)$. Then $x+At$ lies in $[0,AB)$ and
has the required two residues. It is the unique
such value by coprimality. The root residue gives
the signed integer coefficient by subtracting $J$
when the value exceeds $J/2$. This is unambiguous
by the size bound on the coefficient. Reduce its
magnitude modulo $Q$, and if negative and nonzero
replace the remainder by its additive inverse.
The result is the canonical value required for
persistent recoding.

At any depth there are at most $2^d$ nodes and
the largest number of leaves below any is at most
$\lceil k/2^d\rceil$, so their bit lengths are
$O(p/2^d)$ while $2^d\le 2k$.
Write $\gamma=\log_2 3<2$. The node arithmetic
over both tree passes per record costs
\[
 O\left(p^\gamma\operatorname{polylog}(p)
           \sum_{d\ge0}2^{(1-\gamma)d}\right)
   =o(p^2/\log p).
\]
Incoming and outgoing residue arrays are global
temporary memory. Charge $O(\ell)$ for every
prime-array address and field copy, including the
local-to-global transfer and the appropriate prime
array base. Each stride is a prime bit length of
$O(\log p)$ and the digit-bank algorithm in
addresses.md applies with the same complexity.
Prime bases can be precomputed by shifts and
$O(\ell)$-bit additions, as $M$ is a power of two.
The number of such field transfers per record is
$O(k)$ and hence their cost is
$O(k\ell)=O(p^2/\log p)$. Raw input and final
canonical output each require only one further
charged contiguous field transfer per record.
The full conversion and reconstruction over this
component therefore cost $O(Mp^2/\log p)$ bit
operations. All prime residues and constants
are discarded after setup.
