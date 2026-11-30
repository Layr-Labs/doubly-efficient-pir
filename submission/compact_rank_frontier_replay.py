from bisect import bisect_left
from collections import Counter

from all_compact_ranks_replay import WIDTHS, all_ranks, compare as incumbent


def frontier(offers):
    kept = []
    communications = sorted({c for _, c, _ in offers})
    minimum = [None] * (len(communications) + 1)
    for (t, c, r), modes in sorted(offers.items()):
        position = bisect_left(communications, c) + 1
        node = position
        dominated = False
        while node:
            previous = minimum[node]
            if previous is not None and previous <= r:
                dominated = True
                break
            node &= node - 1
        if dominated:
            continue
        kept.append(((t, c, r), modes))
        while position < len(minimum):
            previous = minimum[position]
            if previous is None or r < previous:
                minimum[position] = r
            position += position & -position
    return kept

def width_offer(n,b,ceiling,options=all_ranks,max_dimensions=23):
    words,tail=divmod(n,b)
    if words.bit_length()>max_dimensions:
        return None
    active=[q for q in reversed(range(words.bit_length())) if words>>q&1]
    seen={(False,(tail,tail,0)):()}
    for q in active:
        staged={False:{},True:{}}
        for ((t,c,r),mode) in options(b,q):
            coded=mode is not None
            for (had_code, (T,C,R)),items in seen.items():
                total=(t+T,c+C+(2*q if coded and not had_code else 0),r+R)
                if any(x>y for x,y in zip(total,ceiling,strict=True)):
                    continue
                staged[coded or had_code][total]=items+((q,mode),)
        seen={(coded,total):items for coded,offers in staged.items()
              for total,items in frontier(offers)}
        if not seen:
            return None
    return min(((total,items) for (_,total),items in seen.items()),default=None)



def compare(n):
    assert n >= 65536
    _, prior, _ = incumbent(n)
    best = prior
    chosen = None
    for width in WIDTHS:
        offer = width_offer(n, width, prior)
        if offer is None:
            continue
        price, parts = offer
        if price < best:
            best, chosen = price, (width, parts)
    return prior, best, chosen


def check_small():
    from itertools import product

    verified = 0
    for w in WIDTHS:
        for count in (3, 7, 15, 31, 47, 63):
            dims = [q for q in reversed(range(count.bit_length())) if count >> q & 1]
            totals = []
            for choices in product(*(all_ranks(w, q) for q in dims)):
                T, C, R = (sum(cost[i] for cost, _ in choices) for i in range(3))
                first = next((q for q, (_, mode) in zip(dims, choices) if mode is not None), 0)
                totals.append((T + 1, C + 1 + 2 * first, R))
            cap = tuple(max(total[i] for total in totals) for i in range(3))
            result, _ = width_offer(w * count + 1, w, cap)
            assert result == min(totals)
            verified += len(totals)
    return verified


if __name__ == '__main__':
    print('compact rank frontier independent exhaustive small combinations', check_small())
    samples = set(range(65537, 2500000, 124997))
    samples.update(
        width * (1 << q) + delta
        for q in range(14, 20)
        for width in WIDTHS
        for delta in (-1, 0, 1)
    )
    wins = Counter()
    counts = [0, 0, 0]
    for n in sorted(samples):
        prior, best, plan = compare(n)
        assert all(a <= b for a, b in zip(best, prior, strict=True))
        if plan:
            wins[plan[0]] += 1
        for i in range(3):
            counts[i] += best[i] < prior[i]
    assert all(counts)
    print('compact rank frontier sample and strict T/C/S', len(samples), *counts)
    print('compact rank frontier widths', tuple(sorted(wins.items())))
    for n in (1703936, 1703937, 1815495):
        print('compact rank frontier actual witness', n, *compare(n))
