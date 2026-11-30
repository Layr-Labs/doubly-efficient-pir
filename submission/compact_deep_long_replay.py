from collections import Counter
from functools import lru_cache, partial

from all_compact_ranks_replay import WIDTHS
from compact_combinadic_replay import metadata, new_encoder
from compact_exact_state_replay import code, frame_count, span, verify_physical
from compact_joint_generator_replay import compare as incumbent, frozen_chart, generate, options
from compact_rank_frontier_replay import width_offer


@lru_cache(maxsize=256)
def larger_choices(b, q):
    old = options(b, q)
    if not 21 <= q <= 24:
        return old
    candidates = []
    for _,mode in old:
        if mode is None:
            continue
        d = mode[0]
        columns,_,E,_,F = frozen_chart() if mode[-1]=='joint-23' else code(q,*mode)
        K = 1 << (q-d)
        for increment in range(2,min(7,q-b)+1):
            h,G,widths,R = metadata(b,q,F,increment)
            A = len(span(columns[:h])).bit_length() - 1
            remaining = K >> (h-A)
            debit = 0
            for width,count in sorted(widths.items(),reverse=True):
                touched = min(remaining,count)
                debit += touched * width
                remaining -= touched
            word_bits = b * (len(E) + G + K)
            candidates.append((
                (word_bits+debit,word_bits+frame_count(b,K),R),
                (*mode,increment,'colex'),
            ))
    return old+tuple(candidates)


@lru_cache(maxsize=16)
def compare(n):
    assert n >= 65536
    _,prior,_ = incumbent(n)
    best = prior
    choice = None
    for b in WIDTHS:
        offer = width_offer(n,b,prior,larger_choices,max_dimensions=25)
        if offer is not None and offer[0] < best:
            best,choice = offer[0],(b,offer[1])
    return prior,best,choice


def physical():
    columns,_,_,z,_ = frozen_chart()
    def build(q,d):
        return generate(columns[:q],d,z)
    verify_physical(((8,13,6),(10,15,6)),build=build,mask_trials=5,
                    geometry=partial(metadata,t=5),encoder=new_encoder)


if __name__ == '__main__':
    physical()
    samples = (67108864,83886080,100663296,109051904,134217728,167772160,201326592)
    widths = Counter()
    counts = [0,0,0]
    for n in samples:
        old,new,choice = compare(n)
        assert all(a <= b for a,b in zip(new,old,strict=True))
        if choice:
            widths[choice[0]] += 1
        for i in range(3):
            counts[i] += new[i] < old[i]
    assert all(counts)
    print('deep long compact sample and strict T/C/S',len(samples),*counts)
    print('deep long compact selected widths',tuple(sorted(widths.items())))
    for n in (83886080,100663296,201326592):
        print('deep long compact actual witness',n,*compare(n))
