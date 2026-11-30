from collections import Counter

from all_compact_ranks_replay import WIDTHS
from compact_coordinate_order_replay import compare as incumbent, options
from compact_exact_state_replay import code
from compact_rank_frontier_replay import frontier, width_offer


def compare(n):
    assert n >= 65536
    _, prior, _ = incumbent(n)
    best = prior
    selected = None
    for width in WIDTHS:
        if not 24 <= (n // width).bit_length() <= 25:
            continue
        offer = width_offer(n, width, prior, options, max_dimensions=25)
        if offer is not None and offer[0] < best:
            best, selected = offer[0], (width, offer[1])
    return prior, best, selected


def check_charts():
    results = []
    for q in (23, 24):
        supported = [mode for _, mode in options(12, q) if mode is not None]
        assert supported
        for d, prefixed in supported:
            cols, words, raw, syndrome, omitted = code(q, d, prefixed)
            assert len(cols) == q and len(set(words)) == 1 << d
            assert len(raw) == len(set(raw))
            assert set(omitted) <= set(raw)
            assert 0 < syndrome < 1 << d
            assert all(0 <= f < 1 << q for f in raw)
            results.append((q, d, prefixed, len(raw), len(omitted)))
    return tuple(results)


def check_frontier():
    from random import Random

    rng = Random(5336102)
    checked = 0
    for cap in (7, 11, 31, 127, 511):
        for _ in range(40):
            entries = {
                (rng.randrange(cap), rng.randrange(cap), rng.randrange(cap)): None
                for _ in range(4 * cap)
            }
            expected = []
            for (T,C,R), mode in sorted(entries.items()):
                if not any(c <= C and r <= R for (_,c,r),_ in expected):
                    expected.append(((T,C,R),mode))
            assert frontier(entries) == expected
            checked += len(entries)
    return checked


if __name__ == '__main__':
    print('compact long cube dominance cross-check',check_frontier())
    print('compact long cube chart dimensions/ranks/prefixes/offsets/omissions',check_charts())
    samples = {
        b * (1 << q) + delta
        for q in (23,24)
        for b in WIDTHS
        for delta in (0,1)
    }
    widths = Counter()
    counts = [0,0,0]
    for n in sorted(samples):
        prior, best, selected = compare(n)
        assert all(a <= b for a,b in zip(best,prior,strict=True))
        if selected:
            widths[selected[0]] += 1
        for i in range(3):
            counts[i] += best[i] < prior[i]
    assert all(counts)
    print('compact long cube sample and strict T/C/S',len(samples),*counts)
    print('compact long cube selected widths',tuple(sorted(widths.items())))
    for n in (100663296,109051904,117440512,201326592):
        print('compact long cube actual witness',n,*compare(n))
