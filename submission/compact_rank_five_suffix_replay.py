from functools import lru_cache

from compact_adaptive_syndrome_replay import physical, prices, subcubes
from compact_deeper_bins_replay import deeper
from compact_exact_state_replay import code, span
from compact_rank_frontier_replay import frontier
from compact_small_peak_bins_replay import compare as incumbent, metadata


HEAD_DIMENSION=19
HEAD_WIDTHS=tuple(range(6,13))
SUFFIX_WIDTHS=(6,8,10,12,15)


@lru_cache(maxsize=1)
def head_chart():
    columns,words,E,z,F=code(HEAD_DIMENSION,5,False)
    assert len(span(columns))==32 and (len(E),z,len(F))==(18820,17,11726)
    return columns,words,E,F,z,z,len(F)


@lru_cache(maxsize=32)
def head_prices(b):
    table={}
    for t in (0,*range(2,min(11,HEAD_DIMENSION-b)+1)):
        cost=prices(b,HEAD_DIMENSION,head_chart(),t,ranked_metadata=metadata)
        table[cost]=t
    return tuple(frontier(table))


@lru_cache(maxsize=128)
def suffix_prices(length,width,caps):
    words,tail=divmod(length,width)
    if words.bit_length()>HEAD_DIMENSION or tail>min(caps[:2]):
        return ()
    states={(tail,tail,0):()}
    for q in reversed(range(words.bit_length())):
        if not words>>q&1:
            continue
        offers={}
        for (t,c,r),mode in deeper(width,q):
            for (T,C,R),parts in states.items():
                cost=T+t,C+c,R+r
                if all(x<=y for x,y in zip(cost,caps,strict=True)):
                    offers[cost]=parts+((q,mode),)
        states=dict(frontier(offers))
        if not states:
            return ()
    return tuple(states.items())


def compare(n):
    _,before,_=incumbent(n)
    best=before
    selected=None
    for b in HEAD_WIDTHS:
        words=n//b
        if words.bit_length()!=HEAD_DIMENSION+1:
            continue
        suffix=n-b*(1<<HEAD_DIMENSION)
        offers=[(price,t) for price,t in head_prices(b)
                if all(x<=y for x,y in zip(price,before,strict=True))]
        if not offers:
            continue
        caps=tuple(limit-min(price[i] for price,_ in offers)
                   for i,limit in enumerate(before))
        for w in SUFFIX_WIDTHS:
            for tail,parts in suffix_prices(suffix,w,caps):
                for head,height in offers:
                    cost=tuple(x+y for x,y in zip(head,tail,strict=True))
                    if cost<best and all(x<=y for x,y in zip(cost,before,strict=True)):
                        best,selected=cost,(b,height,suffix,w,parts)
    return before,best,selected


def verify_physical():
    columns,_,_,_,z,_,_=head_chart()
    q,b,t=12,6,5
    cols=columns[:q]
    words,E,F=subcubes(cols,5,z)
    assert len(span(cols))==32
    row=cols,words,E,tuple(sorted(F)),z,z,len(F)
    return physical(((q,b,t,0,row),),required=(z,))


if __name__=='__main__':
    _,_,E,F,z,_,_=head_chart()
    print('rank five medium head raw offsets, omissions and syndrome',len(E),len(F),z)
    print('rank five medium head physical retrievals, deficiencies and fields',*verify_physical())
    samples={(b<<HEAD_DIMENSION)+off for b in (8,9,10)
             for off in (0,1,1024,4096,8192,16384)}
    samples.update(b<<HEAD_DIMENSION for b in (6,7))
    counts=[0,0,0]
    mixed=0
    for n in sorted(samples):
        old,best,plan=compare(n)
        assert all(x<=y for x,y in zip(best,old,strict=True))
        for i in range(3):
            counts[i]+=best[i]<old[i]
        if plan:
            mixed+=any(mode is not None for _,mode in plan[-1])
            print('rank five medium head complete witness',n,old,best,plan)
    assert all(counts) and mixed
    print('rank five medium head sample, strict T/C/S and coded',len(samples),*counts,mixed)
