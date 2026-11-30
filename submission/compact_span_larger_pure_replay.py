from functools import partial

import replay as old
from compact_combinadic_replay import new_encoder
from compact_exact_state_replay import greedy_columns, verify_physical
from compact_joint_generator_replay import generate
from compact_span_counts_replay import chart, distribution, metadata, quote
from compact_span_joint_rows_replay import compare as incumbent


WIDTHS = (15,16,18,20)


def compare(n):
    _, before, _ = incumbent(n)
    best = before
    selected = None
    for b in WIDTHS:
        q = (n//b).bit_length()-1
        if not (31<=q<=35 and 0<=q-b-11<=9):
            continue
        tail = n-(b<<q)
        begin = old.base_dimension(q)
        for d in range(begin,min(begin+3,9)):
            for prefix in (False,True):
                data = chart(q,d,prefix)
                if data is None:
                    continue
                T,C,R = quote(b,q,d,data,11)
                price = T+tail,C+tail,R
                if price<best and all(x<=y for x,y in zip(price,before,strict=True)):
                    best, selected = price,(b,q,d,prefix,tail,*data[1:])
    return before,best,selected


def verify_raw_equivalence():
    checked = 0
    for q,d in ((9,2),(12,4),(16,5),(18,5),(20,6),(23,6),(25,6)):
        cols = greedy_columns(q,d,False)
        expected,raw = old.generator(q,d)
        actual = tuple(sum(((a&c).bit_count()&1)<<j for j,c in enumerate(cols))
                       for a in range(1<<d))
        assert actual==expected
        assert (1<<q)-distribution(cols,d).get((1<<(1<<d))-1,0)==len(raw)
        checked += 1
    return checked


def physical():
    for big,b,q,d,t in ((31,6,14,7,7),(34,7,16,8,8)):
        cols, _, z, _ = chart(big,d,False)
        def build(dim,rank):
            return generate(cols[:dim],rank,z)
        def geometry(width,dim,F):
            return metadata(width,dim,d,cols[:dim],z,len(F),t)
        verify_physical(((b,q,d),),build=build,mask_trials=4,
                        geometry=geometry,encoder=new_encoder)


if __name__=='__main__':
    print('larger compact span exact old raw-equivalence fixtures',verify_raw_equivalence())
    physical()
    cases = ((15,31,0),(16,32,1),(18,33,0),(15,34,0),(20,35,0),(20,35,1<<20))
    counts = [0,0,0]
    for b,q,tail in cases:
        n = (b<<q)+tail
        before,best,selected = compare(n)
        assert all(x<=y for x,y in zip(best,before,strict=True))
        print('larger compact span complete witness',n,before,best,selected)
        for i in range(3):
            counts[i] += best[i]<before[i]
    assert all(counts)
    print('larger compact span sample and strict T/C/S',len(cases),*counts)
