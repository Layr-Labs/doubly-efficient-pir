from collections import Counter
from functools import lru_cache
from math import comb

from compact_adaptive_syndrome_replay import physical, prices
from compact_combinadic_replay import metadata as literal_metadata
from compact_coordinate_order_replay import options, permuted_code
from compact_exact_state_replay import code
from compact_offset_syndrome_replay import main_chart, same_caps as incumbent


def metadata(b, q, F, t):
    h = b + t
    size = 1 << h
    alphabet = 1 << b
    groups = 1 << (q-h)
    removed = Counter(f >> h for f in F)
    counts = Counter(size-n for n in removed.values())
    counts[size] += groups-len(removed)
    sizes = Counter()
    state = b * ((1 << q)-len(F))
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


@lru_cache(maxsize=96)
def charts(b,q):
    out=[]
    for _,mode in options(b,q):
        if mode is None:
            continue
        if len(mode)==2:
            columns,words,E,z,F=code(q,*mode)
        else:
            columns,words,E,z,F=permuted_code(q,*mode)
        out.append((mode,(columns,words,E,F,z,z,len(F))))
    if q==15:
        out.append(('adaptive-offset',main_chart(q)))
    return tuple(out)


def compare(n):
    _,before,_=incumbent(n)
    best=before
    selected=None
    for b in range(6,13):
        words,tail=divmod(n,b)
        if tail or words&(words-1):
            continue
        q=words.bit_length()-1
        if not 15<=q<=20:
            continue
        for mode,row in charts(b,q):
            for t in range(8,min(11,q-b)+1):
                offer=prices(b,q,row,t,ranked_metadata=metadata)
                if offer<best and all(a<=c for a,c in zip(offer,before,strict=True)):
                    best,selected=offer,(q,b,t,mode)
    return before,best,selected


def verify_headers():
    geometry=((5,13,8),(6,14,8),(6,15,9),(5,15,10),(5,16,11))
    checked=0
    for b,q,t in geometry:
        _,_,_,_,holes=code(q,4,False)
        for F in ((),holes):
            assert metadata(b,q,F,t)==literal_metadata(b,q,F,t)
            checked+=1
    return checked


def check_physical():
    columns,words,E,z,F=code(14,4,True)
    static=(columns,words,E,F,z,z,len(F))
    fixtures=((14,5,8,0,static),(15,6,9,8,main_chart(15)))
    return physical(fixtures,required=(6,14))


if __name__=='__main__':
    print('small peak ranked bin literal header checks',verify_headers())
    print('small peak ranked bin physical retrievals, deficiencies and fields',*check_physical())
    cases=((15,6),(15,7),(16,8),(17,7),(17,8),(17,9),(18,7),(18,8),(18,9),(19,8),(19,10),(20,8),(20,10))
    samples=sorted({b<<q for q,b in cases})
    counts=[0,0,0]
    for n in samples:
        before,best,selected=compare(n)
        assert all(x<=y for x,y in zip(best,before,strict=True))
        for j in range(3):
            counts[j]+=best[j]<before[j]
        print('small peak ranked bin complete witness',n,before,best,selected)
    assert all(counts)
    print('small peak ranked bin sample and strict T/C/S',len(samples),*counts)
