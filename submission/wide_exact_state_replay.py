from collections import Counter

from compact_exact_state_replay import alternative, compare as incumbent, verify_physical

EXTRA_WIDTHS = (6, 7, 11, 12, 13, 14, 15)
PRIORITIES = ((0, 1, 2), (1, 0, 2), (2, 0, 1))


def compare(n):
    assert n >= 65536
    _, prior, _ = incumbent(n)
    best = prior
    chosen = None
    for width in EXTRA_WIDTHS:
        for priority in PRIORITIES:
            offer = alternative(n, width, priority)
            if offer is None:
                continue
            price, parts = offer
            if price[1] <= prior[1] and price[2] <= prior[2] and price < best:
                best, chosen = price, (width, priority, parts)
    return prior, best, chosen


if __name__ == '__main__':
    verify_physical((width, 12, 4, True) for width in EXTRA_WIDTHS)
    samples = {
        width * (1 << dimension) + delta
        for dimension in range(13, 20)
        for width in range(3, 17)
        for delta in (-1, 0, 1)
        if width * (1 << dimension) + delta >= 65536
    }
    samples.update((65536, 524289, 1048577, 8388608))
    widths = Counter()
    counts = [0, 0, 0]
    for n in sorted(samples):
        prior, new, mode = compare(n)
        assert all(a <= b for a, b in zip(new, prior, strict=True))
        if mode:
            widths[mode[0]] += 1
        for index in range(3):
            counts[index] += new[index] < prior[index]
    assert set(widths) == set(EXTRA_WIDTHS)
    print('wide-exact compact sample and strict T/C/S', len(samples), *counts)
    print('wide-exact compact selected widths', tuple(sorted(widths.items())))
    for n in (196608, 229376, 360448, 393216, 425984, 458752, 491520, 8388607):
        print('wide-exact compact actual witness', n, *compare(n))
