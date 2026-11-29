from functools import lru_cache

from compact_adaptive_syndrome_replay import charts, prices
from compact_deeper_bins_replay import deeper
from compact_mixed_widths_replay import check_shared, compare as mixed
from compact_offset_syndrome_replay import local_cases, main_chart, same_caps


@lru_cache(maxsize=128)
def improved_component(q,b,mode):
    chart=main_chart(q) if q==15 else charts().get(q)
    if chart is None or mode is None:
        return None
    prior=next(cost for cost,old_mode in deeper(b,q) if old_mode==mode)
    best=prior
    height=None
    for t in (0,*range(2,min(7,q-b)+1)):
        probes,wire,state=prices(b,q,chart,t)
        price=probes,wire-2*q,state
        if price<best and all(x<=y for x,y in zip(price,prior,strict=True)):
            best,height=price,t
    if height is not None:
        return prior,best,height
    return None


def compare(n):
    _, prior, _ = same_caps(n)
    _, mixed_price, plan = mixed(n)
    if plan is None:
        return prior,prior,None
    price=list(mixed_price)
    changed=[]
    for q,b,mode in plan[-1]:
        improvement=improved_component(q,b,mode)
        if improvement is None:
            continue
        old,new,t=improvement
        price=[whole+y-x for whole,x,y in zip(price,old,new,strict=True)]
        changed.append((q,b,mode,t))
    result=tuple(price)
    if changed and result<prior and all(x<=y for x,y in zip(result,prior,strict=True)):
        return prior,result,(*plan[:2],tuple(changed))
    return prior,prior,None


if __name__=='__main__':
    print('mixed adaptive components shared physical mask cases and largest upload',*check_shared())
    print('mixed adaptive components selected-bit physical retrievals, deficient and fields',*local_cases())
    samples = set(range(1512,380000,7129))
    samples.update((b<<q)+offset for b in (6,8,10,15,19)
                   for q in (9,11,13,15) for offset in (1,71,2029))
    samples.update((345480,352646,359812,366978))
    counts=[0,0,0]
    multi=0
    for n in sorted(samples):
        old,new,chosen=compare(n)
        assert all(x<=y for x,y in zip(new,old,strict=True))
        for i in range(3):
            counts[i]+=new[i]<old[i]
        if chosen:
            print('mixed adaptive components complete witness',n,old,new,chosen)
            multi+=len(chosen[2])>1
    assert counts[2] and multi
    print('mixed adaptive components sample, strict T/C/S and multi',len(samples),*counts,multi)
