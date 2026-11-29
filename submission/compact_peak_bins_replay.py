from collections import Counter
from functools import lru_cache, partial
from math import comb
from random import Random

from compact_combinadic_replay import metadata as literal_metadata, new_encoder
from compact_deep_long_replay import compare as incumbent
from compact_exact_state_replay import code, frame_count, span, verify_physical
from compact_joint_generator_replay import frozen_chart, generate


def metadata(b, q, F, t):
    h = b + t
    size = 1 << h
    groups = 1 << (q-h)
    removed = Counter(f >> h for f in F)
    counts = Counter(size-n for n in removed.values())
    counts[size] += groups-len(removed)
    return bin_prices(b, h, groups, counts)


def bin_prices(b, h, groups, counts):
    size = 1 << h
    alphabet = 1 << b
    sizes = Counter()
    state = b * sum(retained*count for retained,count in counts.items())
    for retained, count in counts.items():
        if not retained:
            continue
        if retained < alphabet:
            reservation = debit = retained.bit_length()
        else:
            cap = retained//alphabet - int(retained == size)
            peak = min(cap, (retained+1)//(alphabet+1))
            base = b + cap.bit_length()
            debit = base + (comb(retained, cap)-1).bit_length()
            reservation = base + (comb(retained, peak)-1).bit_length() - b*peak
        state += reservation*count
        sizes[debit] += count
    return h, groups, sizes, state


@lru_cache(maxsize=256)
def better(b, q, mode):
    *chart, parent_height, _ = mode
    d = chart[0]
    columns, _, E, _, F = frozen_chart() if chart[-1] == 'joint-23' else code(q, *chart)
    K = 1 << (q-d)

    def quote(t):
        h, groups, widths, right = metadata(b, q, F, t)
        low_rank = len(span(columns[:h])).bit_length()-1
        remaining = K >> (h-low_rank)
        debit = 0
        for width, count in sorted(widths.items(), reverse=True):
            touched = min(remaining, count)
            debit += touched*width
            remaining -= touched
        word_bits = b*(len(E)+groups+K)
        return word_bits+debit, word_bits+frame_count(b,K), right

    before = quote(parent_height)
    price, selected = before, parent_height
    for t in range(8, min(11,q-b)+1):
        candidate = quote(t)
        if candidate < price and all(x <= y for x,y in zip(candidate,before,strict=True)):
            price, selected = candidate, t
    return before, price, (*chart, selected, 'colex')


def compare(n):
    _, before, plan = incumbent(n)
    if plan is None:
        return before, before, None
    b, parts = plan
    price = list(before)
    changes = []
    for q,mode in parts:
        if not (21 <= q <= 24 and mode and mode[-1] == 'colex'):
            continue
        old, new, selected = better(b, q, mode)
        if new < old:
            assert selected[-2] > mode[-2]
            price = [v+y-x for v,x,y in zip(price,old,new,strict=True)]
            changes.append((q,mode,selected))
    return before, tuple(price), (b,tuple(changes))


def verify_geometry():
    rng = Random(980351)
    tested = 0
    for q in (10,13,16):
        for b in (3,5,8):
            for t in range(2,min(11,q-b)+1):
                removed = tuple(sorted(rng.sample(range(1<<q),min(128,1<<(q-2)))))
                for F in ((),removed):
                    assert metadata(b,q,F,t) == literal_metadata(b,q,F,t)
                    tested += 1
    return tested


def physical():
    columns, _, _, syndrome, _ = frozen_chart()
    def build(q,d):
        return generate(columns[:q],d,syndrome)
    for b,q,t in ((5,13,8),(5,15,10),(6,17,11)):
        verify_physical(((b,q,6),),build=build,mask_trials=3,
                        geometry=partial(metadata,t=t),encoder=new_encoder)


if __name__ == '__main__':
    print('peak ranked bin literal metadata checks',verify_geometry())
    physical()
    counts = [0,0,0]
    samples = (83886080,100663296,167772160,201326592)
    for n in samples:
        old,new,selected = compare(n)
        assert all(x <= y for x,y in zip(new,old,strict=True))
        print('peak ranked bin whole witness',n,old,new,selected)
        for i in range(3):
            counts[i] += new[i] < old[i]
    assert all(counts)
    print('peak ranked bin sample and strict T/C/S',len(samples),*counts)
