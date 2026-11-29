from functools import lru_cache
from pathlib import Path

import replay as a
from atlas_moments import certificate_cli, verify_native


@lru_cache(maxsize=1)
def extra_rows():
    rows={}
    for line in Path(__file__).with_name('extended-columns.txt').read_text().splitlines():
        q,d,W,*columns=map(int,line.split())
        if not (152<=q<=164 and 1<=d<=34 and len(columns)==q and
                all(0<=column<1<<d for column in columns) and a.rank(columns)==d):
            continue
        A=a.rank(columns[:11])
        if d-A<=q-11:
            rows[q]=(d,W,columns,A)
    return rows


def offer(n,q,b,rank,raw,low):
    price=a.atlas_offer(n,q,b,rank,raw,low,packet=True)
    if price is None:
        return None
    T,C,R=price
    T-=a.coset_price_saving(q,rank,11,low)
    words=max(0,n-(b<<q))//a.WIDTH
    for dim in range(words.bit_length()):
        if words>>dim&1:
            old,new,_=a.prefixed_menu_prices(dim)
            T+=new[0]-old[0]
            C+=new[1]-old[1]
            rank,A=a.default_coset_params(dim)
            T-=a.coset_price_saving(dim,rank,min(12,dim),A)
    return T,C,R


@lru_cache(maxsize=1)
def existing_rows():
    return a.catalog()


def choose(n):
    _,incumbent,_=a.final_coset_prices(n,existing_rows())
    best=incumbent
    selected=None
    for q,(rank,W,_,A) in extra_rows().items():
        for b in range(12,24):
            cost=offer(n,q,b,rank,W,A)
            if cost is not None and cost[1]<=incumbent[1] and cost<best:
                best=cost
                selected=(q,b)
    assert best[0]<=incumbent[0] and best[1]<=incumbent[1]
    assert best[2]<=n+(n+999)//1000+100
    return incumbent,best,selected


def check():
    rows=extra_rows()
    assert list(rows)==list(range(152,165))
    assert all(rows[q][-1]==6 for q in (157,161,162,163,164))
    seen=set()
    t=c=total=0
    for q in rows:
        M=1<<q
        for w in range(12,24):
            for delta in (-M//1024,-1,0,1,M//4):
                old,new,selected=choose(w*M+delta)
                t+=new[0]<old[0]
                c+=new[1]<old[1]
                total+=1
                if selected is not None:
                    seen.add(selected[0])
    print('extended atlas coset sample, T/C strict, selected dimensions',total,t,c,*sorted(seen))
    for q in (157,161,162,163,164):
        old,new,selected=choose(12<<q)
        print('extended atlas coset pure width-12 cube',q,old,new,selected)
    assert t and c and {161,162,163,164}<=seen


if __name__=='__main__':
    exact_moments=verify_native(certificate_cli())
    for q,(rank,raw,columns,_) in extra_rows().items():
        assert exact_moments[q,rank,tuple(columns)] == raw
    for q,(rank,raw,columns,_) in existing_rows().items():
        assert exact_moments[q,rank,tuple(columns)] == raw
    assert a.physical_small()==5460
    print('extended atlas uses the addressed coset fixture',5460)
    check()
