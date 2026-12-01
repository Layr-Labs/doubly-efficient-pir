from collections import Counter
from functools import lru_cache, partial

from all_compact_ranks_replay import WIDTHS
from compact_combinadic_replay import add_height_options, compare as incumbent, improved
from compact_combinadic_replay import make_bin, metadata, new_encoder, read_header, read_value
from compact_exact_state_replay import verify_physical
from compact_rank_frontier_replay import width_offer


@lru_cache(maxsize=256)
def deeper(b, q):
    earlier = improved(b, q)
    if q < b + 5 or q > 20:
        return earlier
    return add_height_options(b, q, earlier, range(5, min(7, q - b) + 1))


def check_full_counts():
    total_fields = total_exceptions = 0
    for t in (5, 6, 7):
        for b in (6, 8):
            limit = 1 << b
            copies = 1 << t
            if copies >= limit:
                continue
            full = [x for x in range(limit) for _ in range(copies)]
            full[full.index(copies)] = 0
            assert sum(full) % (limit + 1) == 0
            state = make_bin(full, b, t)
            header = read_header(state, 0, len(full), b, t)
            assert len(header[1]) == copies - 1
            assert full == [read_value(state, header, i, b)[0] for i in range(len(full))]
            total_fields += len(full)
            total_exceptions += len(header[1])
    return total_fields, total_exceptions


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


if __name__ == '__main__':
    print('compact deeper full-bin fields and exceptions', *check_full_counts())
    for t in (5, 6, 7):
        verify_physical(((6, 13, 3, False), (7, 14, 4, True)),
                        mask_trials=5, geometry=partial(metadata, t=t), encoder=new_encoder)
    samples = {
        b * (1 << q) + d for b in WIDTHS for q in range(13, 19) for d in (0, 1)
        if b * (1 << q) + d >= 65536
    }
    samples.update({65536, 524289, 1048577, 8388608})
    widths = Counter()
    counts = [0, 0, 0]
    for n in sorted(samples):
        prior, best, chosen = compare(n)
        assert all(a <= b for a, b in zip(best, prior, strict=True))
        if chosen:
            widths[chosen[0]] += 1
        for i in range(3):
            counts[i] += best[i] < prior[i]
    assert all(counts)
    print('compact deeper bins sample and strict T/C/S', len(samples), *counts)
    print('compact deeper bins selected widths', tuple(sorted(widths.items())))
    for n in (65536, 262144, 294912, 1048577, 8388608):
        print('compact deeper bins actual witness', n, *compare(n))
