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
    print(compare(16777216))
