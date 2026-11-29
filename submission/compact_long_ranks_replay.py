from collections import Counter
from functools import lru_cache

from all_compact_ranks_replay import WIDTHS, add_rank_choices
from compact_coordinate_order_replay import options
from compact_exact_state_replay import code, verify_physical
from compact_long_cubes_replay import compare as incumbent
from compact_rank_frontier_replay import width_offer


@lru_cache(maxsize=256)
def longer_rank_choices(b, q):
    base = options(b, q)
    if not 19 <= q <= 24:
        return base
    return add_rank_choices(b, q, base, (4, 5, 6, 7))


def compare(n):
    assert n >= 65536
    _, prior, _ = incumbent(n)
    best = prior
    selected = None
    for b in WIDTHS:
        offer = width_offer(n, b, prior, longer_rank_choices, max_dimensions=25)
        if offer is not None and offer[0] < best:
            best, selected = offer[0], (b, offer[1])
    return prior, best, selected


def check_chart():
    q, d = 23, 6
    columns, words, raw, syndrome, omitted = code(q, d, False)
    assert len(columns) == q and 0 not in words[1:] and len(set(words)) == 1 << d
    assert len(raw) == len(set(raw)) and set(omitted) <= set(raw)
    assert 0 < syndrome < 1 << d
    return q, d, len(raw), len(omitted), syndrome


if __name__ == '__main__':
    verify_physical(((8, 13, 5, False), (10, 14, 6, True), (12, 15, 7, True)),
                    mask_trials=7)
    print('compact long ranks exact chart', *check_chart())
    samples = {
        n + delta
        for n in (3145728, 3670016, 4194304, 5242880, 6291456, 7864320,
                  31457280, 67108864, 75497472, 83886080, 92274688, 100663296,
                  117440512, 167772160, 201326592)
        for delta in (-1, 0, 1)
    }
    widths = Counter()
    counts = [0, 0, 0]
    for n in sorted(samples):
        prior, best, selected = compare(n)
        assert all(a <= b for a, b in zip(best, prior, strict=True))
        if selected:
            widths[selected[0]] += 1
        for i in range(3):
            counts[i] += best[i] < prior[i]
    assert all(counts)
    print('compact long ranks sample and strict T/C/S', len(samples), *counts)
    print('compact long ranks selected widths', tuple(sorted(widths.items())))
    for n in (5242880, 31457280, 100663296, 167772160, 201326592):
        print('compact long ranks actual witness', n, *compare(n))
