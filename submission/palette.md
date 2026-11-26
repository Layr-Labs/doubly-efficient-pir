# Four fixed labels at record width $R$

For $b=R$ a coded component uses blocks of $D=2^{R-1}$
successive frequencies. The odd modulus is $2^R+1=2D+1$.
Group the blocks in their existing order into 16-block
groups. The public $p\ge r+4$ guard ensures that every
group is full.

For each group initialize all 16 blocks as unresolved.
Choose the least still unused label among $0,\ldots,2^R$
that hits the fewest unresolved blocks. A hit means that
the block contains the label. If there have been $j$
earlier choices, every unresolved block contains those
$j$ labels and at most $D-j$ additional labels. Averaging
over the $2D+1-j$ still available labels gives a hit
fraction strictly below one half when unresolved blocks
exist. Each block without the chosen label is assigned
that palette entry and leaves the unresolved set.
Repeat for four choices, choosing the least unused
label if the unresolved group has become empty. Since
$16=2^4$ and the shrinkage is strict, no unresolved
block remains. Every true block receives an index in
$\{0,1,2,3\}$ for a missing label.

Store the sixteen 2-bit indices in block order, followed
by the four $(R+1)$-bit palette labels. This is a fixed $4(R+9)$-bit
group record. To obtain a block's label, divide its
block index by 16 using a shift and a mask. Form the
group's base with the public stride bank in addresses.md.
Its 2-bit selector gives the position of the needed
$(R+1)$-bit label. Thus the complete field lookup uses $R+3$
probes, with two full addresses formed in $O(\ell)$
bit operations. The server sends the $(R+1)$-bit label
and subsequently the requested rank fields. It keeps
the 2-bit selector only in working memory. The client
never needs the selector because it decodes from the
label itself. All persistent widths and group bases
are determined by the public layout.

Setup can hold one complete canonical group in a local
bank at the streaming sizes in setup.md. In each of
four rounds scan unresolved blocks, flag the distinct
encountered labels in a local $(2^R+1)$-flag bank, and update
per-label hit counts no larger than 16. Clear the
encounter flags before each such block. Compare the
counts to choose the label, then scan the unresolved
blocks again to assign their two-bit selectors. The
number of flag and counter visits is at most a constant
times the coefficient count of the group. Local indexed
addresses cost $O(\log\ell)$ bits and fixed count and
label arithmetic costs $O(b)$ work. This costs
$O(16D(b+\log\ell))$ per group including local
initialization. Charge the addressed input and output
page streams in setup.md. At finite smaller lengths
the same scans can use fully addressed transfers.
All labels, selectors and coded slots are written to
the exact public sizes.
