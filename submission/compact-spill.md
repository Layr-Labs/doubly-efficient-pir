# Shorter ranked labels by moving one slot

Add a full cap-37 alternative to finite-layout.md. It may run
for all lengths. Use the ordinary cap-37 paths and menu debits,
with the changes below. For $l\ge5\cdot2^{65}$ use the same
normalization, 128 bins per leading digit, and phase grid.
Let $C=7743/2000$. As before check the squared price polynomial
at both ends of each phase cell. All fraction tests are exact.

For each ranked $2^h$-slot frequency block ($h\le v$ at digit
width $v$), move slot zero to its own stream as an ordinary
$(v+1)$-bit field. On the remaining $2^h-1$ slots omit the
least absent residue from $0,\ldots,2^h-1$ and store its $h$-bit
label. Store $v$-bit ranks skipping that label in the other
slots. The packet state is unchanged: above $v 2^h$ its debit
is still $h+1$. The client restores ordinary residues using
the label and takes the moved field as given. Use a separate
label per occupied block. Setup streams these fields with the
same fixed-width lookup and $O(\ell)$ work per packed chunk.

Let $u=2^{h-c}$ be the minimum selected fields per occupied
rank block, $c$ the low column rank. If the ranked prefix has
density $\gamma$, the original $(v+1)K$ canonical price changes
by at most $(h/u-1)K_R+K_P$. Here $K_R$ is selected in the
ranked prefix and $K_P$ selected in its moved slots. Minimize
this linear weight over affine syndromes, using only the
right mask. To count moved slots, also fix the low $h$ bits
to zero. Count by the same affine equations, allowing signed
weights. The average changes the spectral coefficient by
$\gamma(h/u-1+2^{-h})$. Relative to the old menu price this
saves $\gamma(1/u-2^{-h})$ at the same $A,J$. Ranked tails use
the same formula with $\gamma=1$. Price both probes and
communication using these charges, plus the shared upload.
The original signed left correction applies for any chosen
syndrome, and the deficient case is unchanged. Public
splits and mask-only syndrome choices preserve the views.

At width five, bins 60--63 also try the same two-head path
as cap 37 with the same first six low columns of rank three.
In the first $s$ of 128 banks use the 64-slot one-escape
format. In the other banks use the 31-ranked-slot format
with a separate slot-zero pool packed in radix-33 triples
using 16 bits. Its header zero holds three five-bit fields.
Header one holds three exception flags and up to two fields
placed from opposite ends, with the middle following the
first if present. The slot probe bounds are $7,8,7$;
send six bits for each selected pool value. Choose $s$
least with $128-s$ divisible by three and actual debit
within $f/37$. Its lead debit is
$J=\gamma/8+(1-\gamma)/6$, $\gamma=s/128$.
The score coefficient is
$B=\gamma(53/8)+(1-\gamma)(25/4+7/96)$.
Indeed relative to coefficient charge $25/4$ everywhere,
weight the escape prefix by $3/8$ and its complement's
pool positions by $2,3,2$ periodically, zero elsewhere.
Minimize over syndromes and use averaging. Count by
fixing banks and low five bits for pool weights, with
index modulo three starting at the complement's boundary.
Setup lookup carries at most two values in that pool.

At width five, bins 116--119 and 122--127 also try the
indexed-pool supplements of cap 37, with the shorter
ranked labels on their tails. At 121 use the same lead,
second head $(4,15,15,5,0)$ and third $(9,4,4,2,-1)$,
in $(j,v,h,r,e)$ order. These fifteen width-five supplements
complete the ordinary grid except terminal $(9,127)$.

For that terminal split use eighths, with lower lengths
$1279/128+i/1024$ in the head units for $i=0,\ldots,7$.
Use the usual prefix lead $h=9,r=3,e=1$ below the switch,
with the shorter labels, and fully ranked $h=9,r=4,e=0$
above, likewise. The former uses 229 of 256 top-eight-bit
banks except 228 in eighth 2. Begin both routes' tails with
$(j,v,e)=(3,7,0),(6,7,-1)$. The remaining plain heads, all
with $e=-1$, are pairs $(j,v)$:

| Eighth | Low phase suffix | High phase suffix | Switch numerator over 8192 |
|---|---|---|---:|
| 0 | (8,2) | (8,2) | 4234 |
| 1 | (8,2),(10,1) | (8,2) | 4247 |
| 2 | (9,5) | (9,5) | 4255 |
| 3 | (8,2),(10,3) | (8,2),(10,3) | 4267 |
| 4 | (8,3) | (8,3) | 4258 |
| 5 | (8,3),(10,1) | (8,3) | 4272 |
| 6 | (8,3),(9,1) | (8,3),(9,1) | 4281 |
| 7 | (8,3),(10,3) | (8,3),(10,3) | 4292 |

Through equality use low phase. Each pair of windows covers
the full phase range at $C$, and each actual debit fits $f/37$.
The added offsets are at most ten, or nine for ranked tails,
so the same raw and rank guards hold at $p\ge65$.

On the remainder $l<5\cdot2^{65}$ use the inherited plain
option. The old $(33/8)l^\theta$ coefficient exceeds $Cl^\theta$
by less than $2^{52}$ since $(13/50)5^{4/5}<1$ and
$33/8-C<13/50$. This also handles shorter whole inputs.
Telescope and add $256+2\ell$. State surplus over $l/37$
fits $2^{64}$ by the same bound on $l$; also $\rho\le n/8$.
Use the inherited complete comparison with all prior
candidates, filtering at $n+\lfloor n/37\rfloor+2^{64}$ for
$n\ge2^{80}$. The preceding cap-37 branch remains eligible.
Thus retain every older joint envelope as well as
$Cn^\theta+2^{52}+256+2\ell$.
