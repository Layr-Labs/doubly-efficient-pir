# Fifteen-bit compact top storage with the same probe bound

After selecting the compact chain and orientation, use
this packing for its adaptive sparse top records on the
same full or guarded padded components as shared-chains.md.
The two child high quotients have alphabet size 143.
Their radix integer $X$ lies between zero and $143^2-1$.
Keep its lowest 11 bits and write
$q=\lfloor X/2048\rfloor$, so $0\le q\le9$.
Every such $q$ is feasible.
Store the four-bit word for $q$ in the table below.
The physical top record therefore uses 15 bits.
The preceding compact record used 12 low bits and
four test bits. All lower arrays and selector slots
keep their stored lengths.

There are four reading modes. The table gives the order
of the bit indices read on each branch for each quotient,
where the index zero denotes the least significant bit.
The bit values are those of the stored integer word.
At any shared prefix of observed values, all compatible
rows specify the same next index or a unique completed
row. This finite property of the displayed rows makes
each mode a deterministic adaptive decision tree. The
server follows it, charging each actual bit probe, and
sends the observed bits in the same order. The client
follows that mode on the received bits to decode $q$,
then combines it with the 11 low bits to recover $X$.

| $q$ | Stored word | Mode 0 positions | Mode 1 positions | Mode 2 positions | Mode 3 positions |
|---:|---:|:---|:---|:---|:---|
| 0 | 0 | 021 | 012 | 1302 | 1320 |
| 1 | 1 | 031 | 0123 | 130 | 1320 |
| 2 | 2 | 0213 | 013 | 103 | 103 |
| 3 | 3 | 0312 | 012 | 102 | 102 |
| 4 | 4 | 023 | 0123 | 1302 | 132 |
| 5 | 7 | 0312 | 012 | 102 | 102 |
| 6 | 9 | 032 | 0123 | 132 | 1302 |
| 7 | 10 | 0213 | 013 | 103 | 103 |
| 8 | 12 | 023 | 0123 | 1320 | 130 |
| 9 | 13 | 032 | 012 | 1320 | 1302 |

Each mode uses three or four bits. In the five-entry
list of modes $(0,0,1,2,3)$ every quotient has length
three in exactly three entries. Hence one of the four
modes has at least $\lceil 3g/5\rceil$ short chunks
among any $g$ requested chunks. All fixed lower bits
now total $4\cdot11+2\cdot8+11=71$ per chunk, one
fewer than before. With the decision-tree bits, this
still gives 74 on a short chunk and 75 on a long
chunk. Use the same two-bit mode selector, chosen
in setup by maximizing the number of short chunks.
Thus its worst total upper remains
$2+75g-\lceil3g/5\rceil$.

For exact attainment, write $g=5t+v$.
Use $t$ chunks at each of the quotients $0,1,2,3,4$.
Their long counts are exactly two per set in all
four modes. For the remaining $v$ chunks use the
first $v$ quotients in that list. For $v=1,2,3,4$,
the minimum additional long counts are respectively
$0,0,1,1$, equal to $\lfloor2v/5\rfloor$.
Every quotient can be attained independently in
each chunk, from the arbitrary coset sum vectors
available under the guard. Therefore the raw maximum
and the full Walsh maximum still coexist, and actual
worst-case probes and message bits are unchanged.

The selector preprocessing uses the same integer
Walsh count of short chunks as before, with a short
indicator now given by the new tree depth. Setup and
online ranks and addresses are otherwise the same.
All six bounds are unchanged. Exactly one bit per
retained top record is saved, with no new persistent
metadata. Thus the width-19 example after shared chains
reduces its Walsh state from 94006306 to 91349282 bits,
and the width-22 example from 1082357262 to 1046237486
bits. These are illustrative finite counts for the
same worst-case probes and uploads.
