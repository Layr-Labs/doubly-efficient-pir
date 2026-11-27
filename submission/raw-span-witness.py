"""Replay the header lengths in raw-span-classes.md with exact integers."""

from math import comb, isqrt
from pathlib import Path
import runpy

source = runpy.run_path(str(Path(__file__).with_name("grouped-witness.py")))
enlarge = source["enlarge"]
generator = source["generator"]
lower_masks = source["lower_half_masks"]
volume = source["volume"]


def pivot_partition(columns, d, a):
    high = set()
    span = 1
    masks = lower_masks(d)
    for index, column in enumerate(columns):
        enlarged = enlarge(span, column, masks)
        if enlarged != span:
            high.add(index)
            span = enlarged
    assert len(high) == d
    for index in range(len(columns)):
        if len(high) == a:
            break
        high.add(index)
    return ([col for j, col in enumerate(columns) if j in high],
            [col for j, col in enumerate(columns) if j not in high])


def hard_classes(high, low, d, max_rank):
    masks = lower_masks(d)
    counts = {1: 1}
    for column in high:
        remaining = dict(counts)
        for space, count in counts.items():
            grown = enlarge(space, column, masks)
            # Adding columns never lowers the rank.
            if grown.bit_count() <= 1 << max_rank:
                remaining[grown] = remaining.get(grown, 0) + count
        counts = remaining
    bins = classes = 0
    for space, count in counts.items():
        full = space
        for column in low:
            full = enlarge(full, column, masks)
        if full.bit_count() == 1 << d:
            bins += count
            classes += 1
    return bins, classes


def witness(columns, d, expected):
    p = len(columns)
    a = (7*p+15)//16
    q = p-a
    budget = (1 << (25*p//32)) >> q
    high, low = pivot_partition(columns, d, a)
    bins, classes = hard_classes(high, low, d, d-isqrt(p)-1)
    old_header = p + (q+1)*(bins-budget)
    new_header = (q+1)*max(0, classes-budget)
    repeated = volume(tuple(columns), d)
    assert repeated < 1 << p
    assert bins > budget
    duplicate_lower = sum((2**(d-j)-2)*comb(p,j) for j in range(d-1))
    assert duplicate_lower >= old_header
    assert (bins, classes, budget, old_header, new_header) == expected
    print(p, d, repeated, expected)


if __name__ == "__main__":
    first = [1 << j for j in range(8)] + [0]*10
    first += [1 << j for j in range(8) for _ in range(3 if j < 6 else 2)]
    assert volume(tuple(first),8)==(1<<10)*17**6*9**2-(1<<40)==902554895360
    assert (1<<40)-(1<<10)*15**6*7**2==527975627776
    witness(first, 8, (9216,9,512,200232,0))
    witness(generator(52,8,5,11), 11, (2053,2033,2048,202,0))
