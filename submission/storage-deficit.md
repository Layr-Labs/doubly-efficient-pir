# Storage deficit for fixed-length deterministic states

The construction uses fixed-length deterministic
server states and a single pair of replies to
stateless queries. Its storage correction in proof.md
is measured relative to the following lower bound
for that model. The lower bound itself is separate
from the scored upper construction.

Let $D$ be a uniform random $n$-bit database. Write
$S_1,S_2$ for the fixed state lengths, and fix a
possible query $q_2$ at the second role. Perfect
one-server privacy and database-independent query
generation imply this $q_2$ is possible for every
target. For each target fix one client randomness
choice producing it, together with the resulting
companion query $q_1$ and reconstruction rule.
These choices do not depend on $D$.

The state of role one and the reply of role two at
this one fixed $q_2$ now determine all of $D$:
for each target reconstruct by simulating role one's
fixed-query answer from its state. Exact recovery
ensures the right result. If $A_2$ is that reply and
$P_2(D,q_2)$ its actual number of probes, then
\[
 n\le S_1+H(A_2)\le S_1+\mathbb E_D P_2(D,q_2).
\]
Indeed the reply is a deterministic function of
the bits read and the fixed query. The probe-bit
transcripts at the leaves of the deterministic
decision tree form a binary prefix code. Their
entropy is at most their expected depth by the
standard prefix-code inequality, and the reply's
entropy is at most the transcript entropy. This
argument charges repeated bits and permits adaptive
addresses and lengths.

The analogous inequality applies to a possible fixed
$q_1$ at role one. Choose any compatible pair
$q_1,q_2$ from a single actual client query for any
target. The sum of expected probe counts at that pair
is at most the worst-case total $T$. Adding the
two inequalities gives
\[
   S_1+S_2\ge 2n-T,\qquad
   \max(S_1,S_2)\ge n-T/2.
\]
These are fixed-length, deterministic-state lower
bounds under the stated conditions. By proof.md,
the single submitted construction reaches their
leading deficits in the sense that its additive
errors are $O(T/J)$ with $J$ tending to infinity.
The stated direct errors use the explicit
coefficients on $n^\theta\ell^\xi$.
