from functools import lru_cache

from all_compact_ranks_replay import WIDTHS
from compact_combinadic_replay import add_height_options, compare as incumbent, improved
from compact_rank_frontier_replay import width_offer


@lru_cache(maxsize=256)
def deeper(b, q):
    earlier = improved(b, q)
    if q < b + 5 or q > 20:
        return earlier
    return add_height_options(b, q, earlier, range(5, min(7, q - b) + 1))


def compare(n):
    assert n >= 65536
    _, prior, _ = incumbent(n)
    best = prior
    choice = None
    for b in WIDTHS:
        offer = width_offer(n, b, prior, deeper)
        if offer is not None and offer[0] < best:
            best, choice = offer[0], (b, offer[1])
    return prior, best, choice

