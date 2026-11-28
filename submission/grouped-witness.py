"""Reproduce the finite grouped-label certificates using exact integers only."""

from collections import Counter
from functools import cache


def parity(x):
    return x.bit_count() % 2


@cache
def lower_half_masks(d):
    """Masks for membership bitsets on the d-bit message space."""
    return tuple(
        sum(1 << w for w in range(1 << d) if (w >> i) & 1 == 0)
        for i in range(d)
    )


def enlarge(space, column, masks):
    if (space >> column) & 1:
        return space
    translated = space
    while column:
        bit = column & -column
        low = masks[bit.bit_length() - 1]
        translated = ((translated & low) << bit) | ((translated & ~low) >> bit)
        column ^= bit
    return space | translated


def proper_spans(columns, d):
    masks = lower_half_masks(d)
    full = (1 << (1 << d)) - 1
    table = {1: 1}  # Membership bitset for the zero subspace.
    # Repeated equal columns can be batched: every nonempty selection
    # among the copies has the same span effect.
    for column, multiplicity in Counter(columns).items():
        new = dict(table)
        nonempty_subsets = (1 << multiplicity) - 1
        for space, count in table.items():
            target = enlarge(space, column, masks)
            if target != full:
                new[target] = new.get(target, 0) + count * nonempty_subsets
                if len(new) > 1 << (3*d):
                    return None
        table = new
    return table


@cache
def union_size(columns, d):
    table = proper_spans(columns, d)
    return None if table is None else sum(table.values())


def volume(columns, d):
    return sum(
        1 << sum(parity(v & c) == 0 for c in columns)
        for v in range(1, 1 << d)
    )


def rank(columns, d):
    space = 1
    masks = lower_half_masks(d)
    for col in columns:
        space = enlarge(space, col, masks)
    return space.bit_count().bit_length() - 1


@cache
def generator(p, h, c, d):
    columns = []
    weights = [0] + [1] * ((1 << d) - 1)
    for i in range(p):
        remaining_low = max(0, h-i-1)
        stop = 1 << (c if i < h else d)
        objective = [
            weights[v] * (3 if v & ((1 << c) - 1) else 4) ** remaining_low
            for v in range(1 << d)
        ]

        stride = 1
        while stride < len(objective):
            for start in range(0,len(objective),2*stride):
                for j in range(start,start+stride):
                    x, y = objective[j], objective[j+stride]
                    objective[j] = x+y
                    objective[j+stride] = x-y
            stride *= 2
        column = min(range(stop), key=objective.__getitem__)
        columns.append(column)
        for v in range(1, 1 << d):
            weights[v] *= 2-parity(v & column)
    return tuple(columns)


def dimensions(p):
    d_star = 0
    while 2 * 4**d_star * 3**p < 4**p:
        d_star += 1
    return range(max(1, d_star-2), min(d_star+2, p-1)+1)


@cache
def cheapest(p, b):
    """The extended probe-first component order (V,J,h,c,d)."""
    candidates = []
    for d in dimensions(p):
        for h in range(min(p,b)+1):
            allowed_ranks = range(1, min(h,d)+1) if h else (0,)
            for c in allowed_ranks:
                if p-d < h-c:
                    continue
                cols = generator(p,h,c,d)
                a = volume(cols,d)
                if a >= 1 << p:
                    continue
                size = union_size(cols,d)
                raw = a if size is None else size
                if h:
                    j = (h+1) << (p-h)
                    spectral = (b << (p-d)) + ((h+1) << (p-d-h+c))
                else:
                    j = 1 << p
                    spectral = (b+1) << (p-d)
                candidates.append((b*raw+spectral,j,h,c,d,raw))
    return min(candidates)


def partition(n, a, width):
    remaining = n-a
    parts = []
    while remaining >= 32*width:
        p = (remaining//width).bit_length()-1
        b, remaining = divmod(remaining, 1 << p)
        parts.append((p,b))
    return parts, remaining


def feedback(n, expected):
    ell = n.bit_length()
    width = 8
    b0 = 3
    while 4**b0 * 3**ell < 4**ell:
        b0 += 1
    assert max(3,b0//2) <= width <= min(3*b0,ell//2)
    cap = min(n,(2*n+255)//256 + (1 << ((3*ell+3)//4)))
    a = 0
    prefixes = []
    for _ in range(6):
        parts, suffix = partition(n,a,width)
        rows = [cheapest(p,b) for p,b in parts]
        overhead = sum(row[1] for row in rows)
        print(n, a, suffix, overhead, parts, [row[:5] for row in rows], flush=True)
        prefixes.append(a)
        if a == expected[-1]:
            assert prefixes == expected and overhead <= a+suffix
            return parts, suffix, rows
        next_prefix = max(0,min(cap,overhead-suffix))
        assert a != next_prefix
        a = next_prefix
    raise AssertionError("expected prefix absent")


def best_single_sweep(columns, d):
    """Use the removed-column hyperplane counts without a Walsh transform."""
    candidates = []
    for i in range(len(columns)):
        rest = columns[:i]+columns[i+1:]
        table = proper_spans(rest,d)
        if table is None:
            continue
        total = 2*sum(table.values())
        hyperplanes = [(s,count) for s,count in table.items()
                       if s.bit_count() == 1 << (d-1)]
        # All positions allow every column because the witness uses c=d.
        for a in range(1 << d):
            replacement = rest[:i]+(a,)+rest[i:]
            if volume(replacement,d) < 1 << len(columns):
                loss = sum(count for s,count in hyperplanes if (s >> a) & 1 == 0)
                candidates.append((total-loss,i,a,replacement))
    return min(candidates)


def packed_rows(n, expected, sizes):
    parts, suffix, rows = feedback(n,expected)
    assert [row[5] for row in rows] == sizes
    prefix = expected[-1]
    shipping = prefix+suffix+2*parts[0][0]
    role_one = n-prefix-suffix
    for (p,b), (v,j,h,c,d,_) in zip(parts,rows):
        cols = generator(p,h,c,d)
        g = 1
        if n == 10**8 and p == 23:
            g = 2
            cols = generator(p,12,4,d)
            assert (union_size(cols,d),volume(cols,d),rank(cols[:12],d)) == (76918,86656,4)
        elif n == 10**9 and p == 26:
            g = 2
            assert cols[6] == 63 and h == 14 and c == d == 6
            best = best_single_sweep(cols,d)
            assert best[:3] == (593435,6,21)
            cols = best[-1]
            assert best_single_sweep(cols,d)[0] == 593435
            assert (union_size(cols,d),volume(cols,d)) == (593435,679937)
            first = [i for i,w in enumerate(cols) if (w & 2) == 0]
            assert first == [0,2,3,4,5,6,8,10,11,15,16,22,23,24,25]
            order = first+[i for i in range(p) if i not in first]
            cols = tuple(cols[i] for i in order)
            assert rank(cols[:15],d) == 5
            assert (union_size(cols,d),volume(cols,d)) == (593435,679937)
        elif (n,p) in ((10**8,19),(10**8,15),(10**9,17)):
            g = 16
        if g > 1:
            k = g.bit_length()-1
            assert g <= min(n.bit_length(),1 << (h-1)) and h+k <= p
            packet_width = g*h+1
            low_rank = rank(cols[:h+k],d)
            j = packet_width << (p-h-k)
            v = b*union_size(cols,d) + (b << (p-d)) + (packet_width << (p-d-h-k+low_rank))
        shipping += v
        role_one += j
    print("certificate", n, shipping, role_one, flush=True)
    return shipping, role_one


if __name__ == "__main__":
    assert packed_rows(10**8, [0,49842,49916,49990],
                       [81268,18820,1536,84,8]) == (4335060,99997876)
    assert packed_rows(10**9, [0,74998,75180],
                       [624262,55782,3504,308,14]) == (25874222,999997848)
