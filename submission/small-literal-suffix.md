# A small pure head with a literal suffix

For public n use the same chart and width menu as the short-label
pure head. Now also try n = b 2^q + t with q=2..9, q<=b<=32 and
0<t<2^q. The head contains its b 2^q genuine bits and carries
exactly the addressed state and wire plan in small-pure-heads.md.
Its tail comprises the final t genuine input bits. The left
state keeps the original n bits, and its answer appends all t
tail bits to its ordinary indexed raw reply. The right state
encodes only the head and has no extra metadata.

For a head target let i be its head word index. For a tail
target use dummy head word index i=0. Draw uniform x in the
q-cube, send x to the left and x XOR i to the right. In each
case both masks are individually uniform. Reply shapes and
preprocessed arrays are determined only by public n and the
respective local masks and states. For a head target use the
same signed recovery as the pure head, ignoring the appended
tail. For a tail target read the requested bit at its fixed
tail offset. Client work includes the true parsing of these
two types of reply.

If the complete pure head quotes are (T,C,R), the candidate
quotes with suffix are (T+t,C+t,R). The new probes and reply
bits are exactly the literal suffix length. Both old masks,
the head's header and all residue frames stay charged. Compare
with the complete prior chosen plan at the given length, which
already includes the exact pure branch. Choose a candidate only
under strict improvement in T, weak improvement in C and R<=n.
The least eligible (T+t,C+t,R,q,d) is public. If no candidate
survives, execute the previous complete plan.

The suffix branch is confined to n<=16895, with explicit
finite preprocessing and online addressing. It preserves the
joint asymptotic resource bounds by enlarging only their
absolute constants and holds the exact n-bit per-role limit
and total 2n limit at every length.
