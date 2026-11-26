# Finite deterministic covers for shared spectral fields

A prefix orientation is a binary subspace of the fixed
prefix cube, represented by its sorted list of numerical
elements. The candidate top spaces are the spans of
the unit axes of each independent zero-coordinate list
together with the parity kernel vanishing at those units.
This enumerates all greedily constructed query orientations.
Each such space has dimension equal to the parity dimension.
Duplicates, if any, need only one field array.

For each candidate lower space, form its coverage set of
top spaces containing it. Greedy covering repeatedly
takes a space covering the largest number of still
uncovered tops, then deletes redundant choices in reverse
selection order. First cover the tops with planes
(two-dimensional subspaces). When the top dimension is
four, cover them also with three-dimensional spaces that
contain at least one selected plane. This restricted
family covers the tops because each top contains a
selected plane and that plane can be extended inside
the top by one independent vector. For each top pick its
lexicographically least selected child, and for each
selected intermediate space pick its lexicographically
least selected plane. In the dimension-three case the
top picks a selected plane directly.

Choosing children based only on the parent guarantees that
the field for a selected coset is shared across all its
ancestors. The covered certificate sizes count every
selected space, even if it is unused after that assignment.
The resulting bit lengths of a top query remain the same
as before, since each top coset is partitioned into the
same number of child cosets of the same dimensions.

The following complete finite procedure constructs the
sets. The fixed tie order uses unsigned
64-bit arithmetic with lexicographic resolution of exact
ties. This is a fixed finite priority rule evaluated on
the actual subspace elements and a fixed seed per prefix.
The program records
coverage as a bit vector, with top #i at bit i.

```python
from itertools import combinations

def span(basis):
    space = {0}
    for word in basis:
        space |= {word ^ old for old in space}
    return frozenset(space)

def all_top(columns, dimension):
    parity = [
        sum(((v & a).bit_count() % 2) << i for i, a in enumerate(columns))
        for v in range(1 << dimension)
    ]
    tops = set()
    for j in range(dimension + 1):
        for units in combinations(range(len(columns)), j):
            if len(span(columns[i] for i in units)) != 1 << j:
                continue
            pivot_mask = sum(1 << i for i in units)
            parity_kernel = [f for f in parity if not f & pivot_mask]
            tops.add(tuple(sorted(span([*(1 << i for i in units), *parity_kernel]))))
    return sorted(tops)

def children(top):
    lows = {tuple(sorted((0, a, b, a ^ b))) for a, b in combinations(top[1:], 2)}
    if len(top) == 8:
        return lows, ()
    middles = set()
    for low in lows:
        for mask in set(top).difference(low):
            middles.add(tuple(sorted((*low, *(mask ^ a for a in low)))))
    return lows, middles

def priority(space, seed):
    value = seed
    for word in space:
        value = ((value ^ word) * 0x9e3779b185ebca87) & ((1 << 64) - 1)
        value ^= value >> 31
    return value, space

def choose(family, count, seed):
    all_top = (1 << count) - 1
    uncovered = all_top
    ordered = sorted(family, key=lambda key: priority(key, seed))
    selected = []
    while uncovered:
        best = max(ordered, key=lambda key: (family[key] & uncovered).bit_count())
        cover = family[best] & uncovered
        assert cover
        selected.append(best)
        uncovered ^= cover
    steps = len(selected)
    for index in reversed(range(len(selected))):
        other_cover = 0
        for j, key in enumerate(selected):
            if j != index:
                other_cover |= family[key]
        if other_cover == all_top:
            selected.pop(index)
    return sorted(selected), steps

def portfolio(columns, dimension, seed):
    tops = all_top(columns, dimension)
    low_family, middle_family = {}, {}
    for i, top in enumerate(tops):
        lows, middles = children(top)
        for key in lows:
            low_family[key] = low_family.get(key, 0) | (1 << i)
        for key in middles:
            middle_family[key] = middle_family.get(key, 0) | (1 << i)
    low, low_steps = choose(low_family, len(tops), seed)
    print('top', len(tops), 'low candidates', len(low_family), 'low greedy/pruned', low_steps, len(low))
    middle = []
    if dimension == 4:
        allowed = {key: mask for key, mask in middle_family.items() if any(set(L) <= set(key) for L in low)}
        middle, middle_steps = choose(allowed, len(tops), seed)
        print('mid candidates', len(middle_family), len(allowed), 'middle greedy/pruned', middle_steps, len(middle))
    return low, middle, tops

for g, columns, seed in [
    (3, tuple(i for i, c in enumerate((0, 1, 1, 2, 2, 3, 3), 1) for _ in range(c)), 1),
    (3, tuple(i for i in range(1, 8) for _ in range(2)), 122),
    (4, (1, 2, 3, 4, 5, 6, 8, 9, 10, 13, 14, 15), 109),
    (4, tuple(range(1, 14)), 306),
]:
    portfolio(columns, g, seed)
```

The exact ledger has one row per prefix and per level.
The coverage loop ends with the full top bit vector
covered, which its reverse deletion rule preserves.

| Layout | Top count | Candidate planes | Initial / retained planes | Candidate intermediate spaces | After plane filter | Initial / retained intermediate |
|---|---:|---:|---:|---:|---:|---:|
| One-bit | 191 | 849 | 37 / 35 | 0 | 0 | 0 / 0 |
| Two-bit | 323 | 1407 | 51 / 49 | 0 | 0 | 0 / 0 |
| Three-bit | 595 | 9347 | 42 / 41 | 6921 | 1535 | 150 / 146 |
| Five-bit | 796 | 12323 | 43 / 41 | 9219 | 1870 | 172 / 170 |

All prefix widths are at most 14 and all loop bounds
above are absolute constants. Each role can generate
these covers as public geometry in its own working
memory. Neither the cover itself nor the coset pivot
tables need appear in either persistent state. Setup
builds only the retained arrays. The setup sweeps
and their addressed word transfers in fields.md
use each selected orientation once. Online generation
and selection of covers costs a constant per offered
component, within the established public layout bound.
