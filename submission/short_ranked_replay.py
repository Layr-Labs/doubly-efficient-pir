from bisect import bisect_left
from functools import lru_cache
from random import Random

import replay as a


@lru_cache(maxsize=2048)
def cube_price(q,b):
    M=1<<q
    h=min(b,q)
    bins=1<<(q-h)
    old=best=(b*M,b*M,0)
    kind=None
    d0=a.base_dimension(q)
    for d in range(max(1,d0-1),min(q,d0+3)+1):
        if ((1<<d)-1)*3**q>=M*M:
            continue
        z,F,L,cols=a.union_omissions(q,d)
        lows=len(a.elimination(cols[:h],d))
        K=M>>d
        J=min(bins,K>>(h-lows))
        canonical=bins-sum(not f% (1<<h) for f in F)
        R=b*(M-len(F))+h*bins+canonical
        if R>b*M:
            continue
        T=b*(L+K)+h*J+min(J,canonical)
        C=b*L+(b+1)*K
        offer=T,C,R
        if C<=old[1] and offer<best:
            best=offer
            kind=d,z,len(F),L,lows
    return best,kind


def full_price(n,width):
    M,r=divmod(n,width)
    T=C=r
    R=0
    upload=0
    kinds=[]
    for q in range(M.bit_length()):
        if not M>>q&1:
            continue
        (t,c,s),kind=cube_price(q,width)
        if kind is not None:
            upload=q
        kinds.append((q,kind))
        T+=t
        C+=c
        R+=s
    return (T,C+2*upload,R),kinds


def compare(n):
    _,inc,_=a.union_head_prices(n)
    best=inc
    used=None
    ell=n.bit_length()
    for b in range(max(3,(ell+2)//3),ell+1):
        v,kinds=full_price(n,b)
        if v[1]<=inc[1] and v[2]<=inc[2] and v<best:
            best=v
            used=b,kinds
    return inc,best,used


def encode_binned(values,b,h,F):
    M=len(values)
    size=1<<h
    excluded=set(F)
    canonical=tuple(f for f in F if not f%size)
    state=[]
    for start in range(0,M,size):
        stop=start+size
        present={values[f] for f in range(start+1,stop) if f not in excluded}
        label=next(u for u in range(size) if u not in present)
        state.extend(a.bits(label,h))
        if start not in excluded:
            state.extend(a.bits(values[start],b+1))
        for f in range(start+1,stop):
            if f not in excluded:
                value=values[f]
                state.extend(a.bits(value-int(value>label),b))
    assert len(state)==b*(M-len(F))+h*(M//size)+M//size-len(canonical)

    def group_base(g):
        start=g*size
        return (g*h+b*(start-bisect_left(F,start))+
                g-bisect_left(canonical,start))

    def open_query():
        labels={}

        def get(f):
            assert f not in excluded
            g,j=divmod(f,size)
            pos=(b*(f-bisect_left(F,f))+h*(g+1)+
                 (f+size-1)//size-bisect_left(canonical,f))
            if not j:
                return a.integer(state,pos,b+1),b+1
            probes=b
            if g not in labels:
                labels[g]=a.integer(state,group_base(g),h)
                probes+=h
            rank=a.integer(state,pos,b)
            return rank+int(rank>=labels[g]),probes

        return get

    return state,open_query


def audit_cube(q,b,rng,masks):
    (T,C,R),mode=cube_price(q,b)
    if mode is None:
        return 0,0,0
    d,z,no,L,lo=mode
    syndrome,F,E,_=a.union_omissions(q,d)
    assert syndrome==z and len(F)==no and E==L
    code,raw_union=a.generator(q,d)
    M=1<<q
    Q=(1<<b)+1
    values=[rng.randrange(Q-1) for _ in range(M)]
    values[:2]=1,Q-2
    spectrum=a.walsh(values,Q)
    packed,view=encode_binned(spectrum,b,min(q,b),F)
    assert len(packed)==R<=b*M
    cases=deficient=0
    for y in masks:
        selection=len({y&word for word in code})
        if selection<len(code):
            assert y in raw_union
            for i in (0,M-1):
                assert values[(i^y)^y]==values[i]
                deficient+=1
            continue
        right=[f for f in range(M) if all(
            a.sign(f,y&word)==a.sign(z,j) for j,word in enumerate(code))]
        assert len(right)==M>>d
        assert not (set(right)&set(F))
        read=view()
        fields=[read(f) for f in right]
        assert [u for u,_ in fields]==[spectrum[f] for f in right]
        assert b*L+sum(cost for _,cost in fields)<=T
        assert b*L+len(fields)*(b+1)==C
        for i in (0,M-1,*rng.sample(range(M),min(M,7))):
            x=i^y
            result=sum(a.sign(i,f)*v for f,(v,_) in zip(right,fields,strict=True))
            result*=pow(len(right),-1,Q)
            for j,word in enumerate(code[1:],1):
                offset=y&((M-1)^word)
                assert offset in raw_union
                result-=a.sign(z,j)*values[x^offset]
            assert result%Q==values[i]
            cases+=1
    return cases,deficient,len(packed)


def check_binned():
    rng=Random(60910)
    checked=deficient=state=0
    for q in range(2,9):
        for b in (3,4,7,9):
            x,y,z=audit_cube(q,b,rng,range(1<<q))
            checked+=x
            deficient+=y
            state+=z
    n=262145
    old,new,chosen=compare(n)
    assert old==(48861,48627,251194) and new==(39747,41226,250425)
    b,kinds=chosen
    total=0
    for q,mode in kinds:
        if mode is None:
            continue
        x,y,z=audit_cube(q,b,rng,(0,(1<<q)-1,rng.randrange(1<<q)))
        checked+=x
        deficient+=y
        total+=z
    assert total==new[2]
    print('binned addressed correct, deficient and shipped state bits',checked,deficient,state+total)
    print('short binned active real length',n,b,old,new)
    old,new,chosen=compare(85608)
    assert old==(18161,18101,81029) and new==(17410,18090,81002)
    print('short binned smaller real length',85608,chosen[0],old,new)
    counts=[0]*3
    for n in range(65536,131072,193):
        old,new,_=compare(n)
        assert all(t>=u for t,u in zip(old,new,strict=True))
        for j in range(3):
            counts[j]+=new[j]<old[j]
    assert counts==[2,2,2]
    print('short binned first octave sample and strict T C state',340,*counts)


if __name__=='__main__':
    check_binned()
