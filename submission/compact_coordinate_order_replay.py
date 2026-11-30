from collections import Counter
from functools import lru_cache

from all_compact_ranks_replay import WIDTHS, all_ranks
from compact_exact_state_replay import code, frame_count, parity, verify_physical
from compact_rank_frontier_replay import compare as incumbent, width_offer


def low_coordinates(columns,h):
    if h==len(columns):
        return ()
    result=set()
    for seed in (0,*dict.fromkeys(columns)):
        space={0,seed}
        while sum(c in space for c in columns)<h:
            spaces=(space|{v^c for v in space} for c in dict.fromkeys(columns) if c not in space)
            space=max(spaces,key=lambda B:sum(c in B for c in columns))
        low=tuple(j for j,c in enumerate(columns) if c in space)[:h]
        result.add(low)
    return tuple(sorted(result))


def project(f,coordinates):
    return sum(((f>>j)&1)<<i for i,j in enumerate(coordinates))


@lru_cache(maxsize=256)
def exact_group_debit(b,rows,z,low,high,omitted):
    removed=Counter(project(f,high) for f in omitted)
    groups=1<<len(high)
    widths=[((1<<b)-removed[g]).bit_length() for g in range(groups)]
    modulus=1<<32
    from replay import walsh

    transform=[v if v<modulus//2 else v-modulus for v in walsh(widths,modulus)]
    quotient=[(project(w,high),1-2*parity(a,z))
              for a,w in enumerate(rows) if not project(w,low)]
    size=len(quotient)
    maximum,witness=0,0
    for mask in range(groups):
        active=[(w&mask,sign) for w,sign in quotient]
        if len({w for w,_ in active})==size:
            debit=sum(sign*transform[w] for w,sign in active)//size
            if debit>maximum:
                maximum,witness=debit,mask
    return max(maximum,(b+1)*(groups//size)//2),witness


def options(b,q):
    base=all_ranks(b,q)
    if q<=b or q>18:
        return base
    h=b
    added=[]
    for original,mode in base:
        if mode is None:
            continue
        d,prefix=mode
        columns,_,E,_,F=code(q,d,prefix)
        K=1<<(q-d)
        G=1<<(q-h)
        for low in low_coordinates(columns,h):
            if low==tuple(range(h)):
                continue
            high=tuple(j for j in range(q) if j not in low)
            A=0
            span={0}
            for j in low:
                c=columns[j]
                if c not in span:
                    span|={v^c for v in span}
                    A+=1
            J=K>>(h-A)
            removed=Counter(project(f,high) for f in F)
            sizes=Counter(((1<<h)-count).bit_length() for count in removed.values())
            sizes[h]+=G-len(removed)
            R=b*((1<<q)-len(F))+sum(w*num for w,num in sizes.items())
            extra=0
            for w,nb in sorted(sizes.items(),reverse=True):
                used=min(J,nb)
                extra+=used*w
                J-=used
            cost=b*(len(E)+G+K)
            price=(cost+extra,cost+frame_count(b,K),R)
            if price[0]<original[0] or price[2]<original[2]:
                added.append((price,(d,prefix,low)))
    return base+tuple(added)



def permuted_code(q,d,prefix,low):
    columns,words,E,z,F=code(q,d,prefix)
    high=tuple(j for j in range(q) if j not in low)
    order=low+high
    return (tuple(columns[j] for j in order),
            tuple(project(word,order) for word in words),
            tuple(sorted(project(f,order) for f in E)),z,
            tuple(sorted(project(f,order) for f in F)))


def compare(n):
    assert n>=65536
    _,prior,_=incumbent(n)
    best=prior
    selected=None
    for width in WIDTHS:
        offer=width_offer(n,width,prior,options)
        if offer is not None and offer[0]<best:
            best,selected=offer[0],(width,offer[1])
    return prior,best,selected


if __name__=='__main__':
    print(verify_physical())
    print(compare(98304))
