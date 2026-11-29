# Gold packed heads with bounded actual suffixes

Run the inherited selector first. For n=b*2^20+r with b=2..7
and 1<=r<=65535, retain the original F32 head's exact two
packed tables and put the true suffix immediately after them
in the role states. The first alternative appends all r bits to
the right role. The other uses the 64-record thin chart from
thin-head.md on the entire suffix if r>=64, including its
actual final literal bits and any absent-label field.

A head address and mask have four consecutive F32 coordinates
(a,beta,u,w) using the basis in apn-packed-head.md. Project
each role's full 20-bit query onto the low three bits of a and
of u, in that order. This surjective linear map pi commutes
with the ambient swap J20 and the suffix swap J6. On a suffix
word target take the head address formed by zero-extending
those two three-bit coordinates, setting beta=w=0. On a
literal target take zero. On a head target use its usual
full address. Both masks retain their full uniform marginals,
and the projected pair is displaced by J6 times its implied
suffix word address. The head's F32 phases and suffix F8
phases use their own pairings. The projection identity needs
just the relative swaps. Each server responds to both parts
from its one full mask and exact packed state. Decode the
target component, or select the actual returned literal.
Both complete views are deterministic from the role's
state and its own uniform original mask.

The head has T0=2048L probes and L*2^20 bits per role.
For the direct literal alternative add r probes and r bits
to the right. For the thin alternative add the actual suffix
T1 and its separately allocated states, including labels
and residual bits. The head width L remains the original
radix-32 packet bit count. The complete wire quote T+40
uses only the two 20-bit masks. The suffix costs at most
2r state bits on each role, so the total is at most 38n per
role and 76n together. Test alternatives in this order,
retaining a strict complete T improvement under current C.
The whole choice depends on n. All masks and bit boundaries
are public even on an absent-label or literal reply path.

The deterministic fixture constructs both large addressed
tables with the exact suffix ranges appended, validates
their boundaries and contents, uses actual head cell reads
under both masks, and tests suffix addressed recovery from
those same projected queries. Complete resource envelopes
are unchanged since the enlarged window has a fixed upper
endpoint, (7*2^20)+65535.
