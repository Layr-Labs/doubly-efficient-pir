from functools import lru_cache
from pathlib import Path

from all_compact_ranks_replay import WIDTHS
from compact_exact_state_replay import frame_count, labels, parity, span, verify_physical
from compact_long_ranks_replay import compare as incumbent, longer_rank_choices
from compact_rank_frontier_replay import width_offer


def generate(columns, d, syndrome):
    q = len(columns)
    cube = (1 << q) - 1
    words = []
    raw = set()
    omitted = set()
    for selector in range(1 << d):
        word = sum(parity(selector, c) << j for j, c in enumerate(columns))
        words.append(word)
        if not selector:
            continue
        free = cube ^ word
        offset = free
        include = parity(syndrome, selector)
        while True:
            raw.add(offset)
            if include:
                omitted.add(offset)
            if not offset:
                break
            offset = (offset - 1) & free
    assert len(set(words)) == 1 << d
    return tuple(columns), tuple(words), tuple(sorted(raw)), syndrome, tuple(sorted(omitted))


@lru_cache(maxsize=1)
def frozen_chart():
    p = Path(__file__).with_name('joint-generator-columns.txt')
    q,d,prefix,z,old_raw,raw,old_omitted,omitted,*columns = map(int, p.read_text().split())
    assert (q, d, prefix, z) == (23, 6, 0, 56)
    assert len(columns) == q and all(0 <= v < 1 << d for v in columns)
    actual = generate(columns, d, z)
    assert len(actual[2]) == raw and len(actual[4]) == omitted
    assert (old_raw, raw, old_omitted, omitted) == (216822, 212699, 140555, 142085)
    return actual


@lru_cache(maxsize=256)
def options(b,q):
    old = longer_rank_choices(b,q)
    if q != 23:
        return old
    d = 6
    columns,words,E,z,F = frozen_chart()
    h,G,sizes,R = labels(b,q,F)
    K = 1 << (q-d)
    A = len(span(columns[:h])).bit_length() - 1
    J = K >> (h-A)
    header = 0
    for width,count in sorted(sizes.items(),reverse=True):
        take = min(J,count)
        header += take * width
        J -= take
    fee = b * (len(E) + G + K)
    return old + (((fee+header, fee+frame_count(b,K), R), (d,'joint-23')),)


@lru_cache(maxsize=24)
def compare(n):
    assert n >= 65536
    _,prior,_ = incumbent(n)
    best = prior
    selected = None
    for b in WIDTHS:
        offer = width_offer(n,b,prior,options,max_dimensions=25)
        if offer is not None and offer[0] < best:
            best, selected = offer[0], (b,offer[1])
    return prior,best,selected


def check_state():
    columns,_,E,z,F = frozen_chart()
    encode_small = lambda q,d: generate(columns[:q],d,z)
    verify_physical(((8,12,6),(9,13,6)),build=encode_small,mask_trials=8)
    return len(E),len(F),z


if __name__ == '__main__':
    print('compact joint generator exact raw offsets, omissions and syndrome',*check_state())
    cases = (67108864, 75497472, 83886080, 92274688, 100663296, 100663297,
             109051904, 117440512, 125829120)
    counts = [0,0,0]
    for n in cases:
        prior,new,selected = compare(n)
        assert all(a <= b for a,b in zip(new,prior,strict=True))
        if selected:
            assert any(mode and mode[-1]=='joint-23' for _,mode in selected[-1])
        for i in range(3):
            counts[i] += new[i] < prior[i]
    assert all(counts)
    print('compact joint generator sample and strict T/C/S',len(cases),*counts)
    for n in (83886080,100663296,109051904):
        print('compact joint generator actual witness',n,*compare(n))
