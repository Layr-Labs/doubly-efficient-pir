from atlas_moments import certificate_cli, verify_native

from functools import lru_cache

import duplicate_mass_replay as earlier
import projected_rank_replay as prior
import replay as a


def submitted_type(q):
    _,_,menu=a.prefixed_menu_prices(q)
    if menu is not None:
        return menu[0],menu[1]
    _,_,rank=a.prefixed_prices(q)
    return (4,rank) if rank is not None else (None,a.default_rank(q))


def bound(q,d,t):
    if t is None:
        return ((1<<d)-1)*3**q>>q
    moment=a.PREFIX_MOMENT if t==4 else a.PREFIX_MENU[t][1]
    return ((moment<<(d-(12-t)))-(1<<12))*3**(q-12)>>(q-12)


def bill(q,d,t):
    h=min(12,q)
    A=min(d,h) if t is None else 12-t
    W=bound(q,d,t)
    duplicates=(earlier.duplicate_floor(q,d,h,A) if t is None else
                prior.generic_kernel_deduction(q,d,t))
    K=1<<(q-d)
    raw=12*(W-duplicates)
    T=raw+12*K+a.best_coset_label_overhead(q,d,h,A)
    C=raw+a.packet_wire_bits(12,K)
    return T,C


@lru_cache(maxsize=4096)
def local(q):
    t,d=submitted_type(q)
    old=best=bill(q,d,t)
    choice=None
    d0=a.default_rank(q)
    M=1<<q
    for kind in (None,4,*a.PREFIX_MENU):
        if kind is not None and q<12:
            continue
        lower=0 if kind is None else 12-kind
        upper=q if kind is None else q-kind
        for rank in range(max(lower,d0-2),min(upper,d0+3)+1):
            if bound(q,rank,kind)>=M:
                continue
            candidate=bill(q,rank,kind)
            if candidate[1]<=old[1] and candidate<best:
                best=candidate
                choice=kind,rank
    return old,best,choice


def complete(n):
    _,old=prior.compare(n)
    head,_=prior.select(n)
    _,cubes=earlier.geometry(n)
    savings=[0,0]
    for j,(_,q,_,_,_) in enumerate(cubes):
        if j==0 and head is not None:
            continue
        a0,a1,_=local(q)
        for k in range(2):
            savings[k]+=a0[k]-a1[k]
    return old,(old[0]-savings[0],old[1]-savings[1],old[2])


def prefix_power(t):
    if t is None:
        return ()
    if t==4:
        rows=a.PREFIX_KERNEL_BASIS
    else:
        matrix=a.PREFIX_MENU[t][0]
        rows=[]
        for j in range(t,12):
            rows.append((1<<j)|matrix[j])
    return tuple(sum((((row>>j)&1)<<i) for i,row in enumerate(rows)) for j in range(12))


def generator(q,d,t):
    prefix=prefix_power(t)
    cols=list(prefix)
    M=1<<d
    weights=[0]+[1]*(M-1)
    for col in prefix:
        weights=[w*(2-((i&col).bit_count()&1)) for i,w in enumerate(weights)]
    for _ in range(len(prefix),q):
        scores=weights.copy()
        size=1
        while size<M:
            for start in range(0,M,2*size):
                for j in range(start,start+size):
                    x,y=scores[j],scores[j+size]
                    scores[j],scores[j+size]=x+y,x-y
            size*=2
        col=min(range(M),key=scores.__getitem__)
        cols.append(col)
        weights=[w*(2-((i&col).bit_count()&1)) for i,w in enumerate(weights)]
    assert len(cols)==q and a.rank(cols)==d
    assert sum(weights)<=bound(q,d,t)
    return cols


if __name__=='__main__':
    verify_native(certificate_cli())
    checks=0
    for q in range(1,80):
        old,new,choice=local(q)
        if choice:
            kind,rank=choice
            generator(q,rank,kind)
            checks+=1
    print('newly selected default generators constructed and weight-checked',checks)
    strict_T=strict_C=0
    for q in range(1,401):
        old,new,_=local(q)
        strict_T+=new[0]<old[0]
        strict_C+=new[1]<old[1]
    print('final joint default menu dimensions and strict T/C',400,strict_T,strict_C)
    tested=set(range(2,262144,389))
    tested.update((12<<q)+d for q in (31,36,80,152,161,165,169) for d in (-1,0,1,146322))
    strict_T=strict_C=0
    for n in sorted(tested):
        old,new=complete(n)
        assert new[0]<=old[0] and new[1]<=old[1] and new[2]==old[2]
        strict_T+=new[0]<old[0]
        strict_C+=new[1]<old[1]
    print('final default menu complete price sample and strict T/C',len(tested),strict_T,strict_C)
    for n in (12<<9,12<<31,12<<36):
        old,new=complete(n)
        print('final default menu real witness',n,old,new,local((n//12).bit_length()-1)[2])
