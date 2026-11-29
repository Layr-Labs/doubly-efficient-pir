# Extending the thin head and coding its actual short tail

For 64<=n<65536, after the previous complete quote try the
64-word thin head in thin-head.md at b=floor(n/64), with
its exact literal suffix r. The absent label and direct-field
conditions are the same. Keep it only on strict T and within
the current C. The previous 19 packed lengths still have
the same admitted formulas and are included in the incumbent
comparison.

If r>=32, also try coding the first 16 floor(r/16) bits of
this actual suffix as the 16-word thin head. The remaining
r mod16 bits are literal and charged. For this offer the
leading head holds no suffix bits. Use its exact storage
including any label, then append the physical suffix states
in both roles. If t0 is the complete leading head probe bill
including literal r, and t1 is the complete small component
bill, charge T=t0−r+t1. Charge C=T+12 for a single pair of
six-bit masks. The stored bit lengths are literal sums of
the two exact component lengths. Each component takes at
most twice its own input bits on either role, so each state
is <=2n and their sum <=4n. Use the same strict T and C guard
after any direct head offer.

Let pi retain the first two bits of each three-bit half of
the six-bit mask. It projects uniformly onto four bits and
commutes with the swaps J for the two thin heads. When the
target is in the leading head, its word address i is the
six-bit shift input. For a target word in the suffix head,
embed its two halves in the leading half coordinates with
zero padding, giving i with the desired pi(i). For a literal
tail bit take i=0. Upload a uniform x and x+J i, then both
roles answer the leading head at full masks and the suffix
head at their local projections pi, without another query.
The local arguments for each head recover the requested
piece or the literal bit. When answering the other piece
the role performs exactly its own deterministic fixed field
and metadata accesses. Each full local mask is uniform for
every target, so local states, both projected address streams
and all replies preserve the same view law. The client
knows all reply boundaries from the charged public lengths.

At n<64 or n>=65536 use the previous plan. All additions are
in a fixed finite window, have bit-addressed arrays and true
tails, and preserve the inherited eventual envelopes. Setup
charges both roles' actual transforms and shifts, absent-label
work and every bit of both concatenated states. Online work
charges both full/projection address lists and signed decoding.
