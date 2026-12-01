from collections import Counter
from functools import lru_cache

from compact_exact_state_replay import alternative, code, cube_options, frame_count, labels, span, verify_physical
from wide_exact_state_replay import PRIORITIES, compare as prior_compare

WIDTHS = (6, 7, 8, 9, 10, 11, 12, 13, 14, 15)


@lru_cache(maxsize=256)
def all_ranks(b,q):
    incumbent=cube_options(b,q)
    if not 1<=q<=18:
        return incumbent
    return add_rank_choices(b,q,incumbent,range(1,min(6,q)+1))


def add_rank_choices(b,q,incumbent,ranks):
    out=list(incumbent)
    earlier={mode for _,mode in incumbent}
    for d in ranks:
        for prefixed in (False,True):
            if (d,prefixed) in earlier or (prefixed and (q<12 or d<4)):
                continue
            mode=code(q,d,prefixed)
            if mode is None:
                continue
            columns,_,E,_,F=mode
            h,G,sizes,R=labels(b,q,F)
            K=1<<(q-d)
            A=len(span(columns[:h])).bit_length()-1
            J=K>>(h-A)
            extra=0
            for w,nb in sorted(sizes.items(),reverse=True):
                used=min(J,nb)
                extra+=used*w
                J-=used
            cost=b*(len(E)+G+K)
            out.append(((cost+extra,cost+frame_count(b,K),R),(d,prefixed)))
    return tuple(out)



def compare(n):
    assert n >= 65536
    _, prior, _ = prior_compare(n)
    best = prior
    chosen = None
    for width in WIDTHS:
        for priority in PRIORITIES:
            offer = alternative(n, width, priority, all_ranks)
            if offer is None:
                continue
            cost, parts = offer
            if cost[1] <= prior[1] and cost[2] <= prior[2] and cost < best:
                best = cost
                chosen = (width, priority, parts)
    return prior, best, chosen


if __name__ == '__main__':
    verify_physical((
        (6, 12, 2, False), (8, 12, 3, False), (9, 12, 5, False),
        (10, 13, 5, True), (13, 12, 6, False), (15, 14, 6, True),
    ))
    samples = {
        width * (1 << dimension) + delta
        for dimension in range(13, 19)
        for width in WIDTHS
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
    assert set(widths) == set(WIDTHS)
    print('all-exact compact rank sample and strict T/C/S', len(samples), *counts)
    print('all-exact compact rank selected widths', tuple(sorted(widths.items())))
    for n in (65536, 196608, 524289, 1048577, 3670017, 3932160, 8388608):
        print('all-exact compact rank actual witness', n, *compare(n))
