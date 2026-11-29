from collections import Counter
from random import Random

import compact_coordinate_order_replay as coordinate
import compact_rank_frontier_replay as frontier
import all_compact_ranks_replay as ranks
import wide_exact_state_replay as wide
import compact_exact_state_replay as base


def active_layout(n):
    for selector in (coordinate.compare,frontier.compare,ranks.compare,wide.compare,base.compare):
        _,price,mode=selector(n)
        if mode is not None:
            return price,mode[0],mode[-1]
    return base.incumbent(n),None,()


def compare(n):
    prior,width,parts=active_layout(n)
    if width is None:
        return prior,prior,None
    counts=[1<<(q-mode[0]) for q,mode in parts if mode is not None]
    frames=sum(base.frame_count(width,k) for k in counts)
    merged=base.frame_count(width,sum(counts))
    saved=frames-merged
    return prior,(prior[0],prior[1]-saved,prior[2]),(width,frames,merged)



def physical_packets():
    rng = Random(17199)
    frames = fields = 0
    for b in ranks.WIDTHS:
        capacity = 1 << (b - 1)
        for shape in ((0, 1, 3), (capacity - 1, 0, 5), (2, 2, 4), (3, 0, 0)):
            blocks = [
                [((1 << b) if k % 5 == 0 else rng.randrange(1 << b)) for k in range(count)]
                for count in shape
            ]
            merged = [v for block in blocks for v in block]
            cuts = [merged[start:start + capacity] for start in range(0, len(merged), capacity)]
            encoded = [base.packet(values, b) for values in cuts]
            recovered = [
                v for packet, values in zip(encoded, cuts, strict=True)
                for v in base.decode(packet, b, len(values))
            ]
            assert recovered == merged
            start = 0
            for count, block in zip(shape, blocks, strict=True):
                assert recovered[start:start + count] == block
                start += count
            assert sum(map(len, encoded)) == b * len(merged) + base.frame_count(b, len(merged))
            frames += len(encoded)
            fields += len(merged)
    return frames, fields


if __name__ == '__main__':
    print('compact coalesced physical frames and fields', *physical_packets())
    samples = set(range(65536,500000,5137))
    samples.update((1<<j)+d for j in range(17,24) for d in (-29999,-1,0,1,29999))
    chosen=Counter()
    largest=0
    for n in sorted(samples):
        prior,new,mode=compare(n)
        assert new[0]==prior[0] and new[2]==prior[2] and new[1]<=prior[1]
        if new<prior:
            chosen[mode[0]]+=1
            largest=max(largest,prior[1]-new[1])
    assert largest
    print('compact coalesced sample, strict C and largest saving',len(samples),sum(chosen.values()),largest)
    for n in (106632,1048577,2359297,8388607):
        print('compact coalesced actual witness',n,*compare(n))
