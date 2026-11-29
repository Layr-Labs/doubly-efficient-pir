from collections import defaultdict
from functools import lru_cache, partial
from pathlib import Path

from compact_combinadic_replay import new_encoder
from compact_exact_state_replay import verify_physical
from compact_joint_generator_replay import generate
from compact_span_counts_replay import WIDTHS, distribution, metadata as counted_metadata, quote
from compact_span_raw_tails_replay import compare as incumbent


@lru_cache(maxsize=1)
def frozen_rows():
    source = Path(__file__).with_name('span-joint-columns.txt')
    rows = defaultdict(list)
    for line in source.read_text().splitlines():
        q, d, z, raw, omitted, *columns = map(int,line.split())
        assert 25 <= q <= 27 and d == 6 and 0 < z < 1<<d
        assert len(columns)==q and all(0<c<1<<d for c in columns)
        cols = tuple(columns)
        counts = distribution(cols,d)
        full = (1<<(1<<d))-1
        assert counts[full]>0
        assert raw == (1<<q)-counts[full]
        assert omitted == sum(n for V,n in counts.items() if not V>>z&1)
        rows[q].append((cols,raw,z,omitted))
    assert tuple(sorted(rows))==(25,26,27)
    return dict(rows)


def compare(n):
    _, before, _ = incumbent(n)
    best = before
    selected = None
    rows = frozen_rows()
    for b in WIDTHS:
        q = (n//b).bit_length()-1
        if q not in rows:
            continue
        tail = n-b*(1<<q)
        for index,row in enumerate(rows[q]):
            for t in range(max(5,q-b-9),min(11,q-b)+1):
                T,C,R = quote(b,q,6,row,t)
                price = T+tail,C+tail,R
                if price<best and all(x<=y for x,y in zip(price,before,strict=True)):
                    best, selected = price,(q,b,t,index,tail,*row[1:])
    return before,best,selected


def physical():
    for large_q,index,b,q,t in ((25,0,6,14,7),(26,1,7,15,7),(27,0,7,16,8)):
        columns, _, z, _ = frozen_rows()[large_q][index]
        def build(dimension,rank):
            return generate(columns[:dimension],rank,z)
        def geometry(width,dimension,F):
            return counted_metadata(width,dimension,6,columns[:dimension],z,len(F),t)
        verify_physical(((b,q,6),),build=build,mask_trials=4,
                        geometry=geometry,encoder=new_encoder)


if __name__=='__main__':
    print('compact span fixed joint chart counts',
          tuple((q,tuple(row[1:] for row in group)) for q,group in sorted(frozen_rows().items())))
    physical()
    case_heads = ((15,25),(16,25),(10,26),(12,26),(16,26),(12,27),(16,27))
    samples = sorted({(b<<q)+offset for b,q in case_heads for offset in (0,1,65535,1048576)})
    counts = [0,0,0]
    for n in samples:
        before,best,selected = compare(n)
        assert all(x<=y for x,y in zip(best,before,strict=True))
        for i in range(3):
            counts[i] += best[i]<before[i]
        print('compact span joint chart complete witness',n,before,best,selected)
    assert all(counts)
    print('compact span joint chart sample and strict T/C/S',len(samples),*counts)
