from bisect import bisect_left
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random

import replay as a
from joint_binned_replay import choose_joint, rank_offers


def low_bit_order(cols, h, d):
    q=len(cols)
    identity=tuple(range(q))
    old_rank=len(a.elimination(cols[:h],d))
    best=(old_rank,identity[:h])
    if h==q:
        return identity,old_rank
    zero_sets=[sum(1<<j for j,col in enumerate(cols) if not (col&dual).bit_count()%2)
               for dual in range(1,1<<d)]
    supports=set(zero_sets)
    supports.update(x&y for x,y in combinations(zero_sets,2))
    for support in sorted(supports):
        if support.bit_count()<h:
            continue
        low=tuple(j for j in range(q) if support>>j&1)[:h]
        rank=len(a.elimination([cols[j] for j in low],d))
        best=min(best,(rank,low))
    rank,low=best
    if rank==old_rank:
        return identity,rank
    return low+tuple(j for j in range(q) if j not in low),rank


def move_frequency(f, order):
    return sum(((f>>old)&1)<<new for new,old in enumerate(order))


def metadata(q,h,F):
    G=1<<(q-h)
    size=1<<h
    touched=Counter(f>>h for f in F)
    return G-len(touched),{group:(size-count).bit_length() for group,count in touched.items()}


@lru_cache(maxsize=1024)
def option(q,b,d):
    old,_=next(item for item in rank_offers(q,b) if item[1]==d)
    if d==0:
        return old,None
    h=min(q,b)
    M=1<<q
    K=M>>d
    G=1<<(q-h)
    z,F,L,cols=a.union_omissions(q,d)
    identity=tuple(range(q))
    order,rank=low_bit_order(cols,h,d)
    old_rank=len(a.elimination(cols[:h],d))
    best=old
    terms=None
    for permutation,A in ((identity,old_rank),(order,rank)):
        omitted=tuple(sorted(move_frequency(f,permutation) for f in F))
        J=min(G,K>>(h-A))
        full,widths=metadata(q,h,omitted)
        R=b*(M-len(omitted))+(h+1)*full+sum(widths.values())
        T=b*(L+K)+h*J+min(J,full)
        prices=(T,old[1],R)
        if T<=old[0] and R<=old[2] and prices<best:
            best=prices
            terms=permutation,A,z,omitted,L,tuple(cols[j] for j in permutation)
    return best,terms


def compare(n):
    _,old,plan=choose_joint(n)
    if plan is None:
        return old,old,None
    b,ranks=plan
    tail=n%b
    price=[tail,tail+2*max((q for q,d in ranks if d),default=0),0]
    for q,d in ranks:
        bill,_=option(q,b,d)
        for i,p in enumerate(bill):
            price[i]+=p
    assert all(p<=v for p,v in zip(price,old,strict=True))
    return old,tuple(price),plan


def encode_variable(spectrum,b,h,F):
    M=len(spectrum)
    size=1<<h
    excluded=set(F)
    _,widths=metadata(M.bit_length()-1,h,F)
    touched=tuple(sorted(widths))
    correction=[0]
    for group in touched:
        correction.append(correction[-1]+h+1-widths[group])
    state=[]
    for start in range(0,M,size):
        group=start//size
        width=widths.get(group,h)
        canonical=group not in widths
        if width==0:
            assert all(f in excluded for f in range(start,start+size))
            continue
        lower=start+int(canonical)
        values={spectrum[f] for f in range(lower,start+size) if f not in excluded}
        label=next(i for i in range(1<<width) if i not in values)
        state.extend(a.bits(label,width))
        if canonical:
            state.extend(a.bits(spectrum[start],b+1))
        for f in range(lower,start+size):
            if f not in excluded:
                u=spectrum[f]
                assert u!=label
                state.extend(a.bits(u-int(u>label),b))

    def begin():
        labels={}
        def read(f):
            assert f not in excluded
            group=f>>h
            gstart=group<<h
            ordinal=f-bisect_left(F,f)
            group_ordinal=gstart-bisect_left(F,gstart)
            base=(h+1)*group-correction[bisect_left(touched,group)]
            width=widths.get(group,h)
            canonical=(group not in widths)
            addr=b*ordinal+base+width
            if f==gstart and canonical:
                return a.integer(state,addr,b+1),b+1
            addr+=int(canonical)
            cost=b
            if group not in labels:
                labels[group]=a.integer(state,b*group_ordinal+base,width)
                cost+=width
            index=a.integer(state,addr,b)
            return index+int(index>=labels[group]),cost
        return read
    return state,begin


def physical(n, rng, comparison=compare, options=option):
    old,new,plan=comparison(n)
    assert plan and new<old
    b,ranks=plan
    full=deficient=selected=0
    for q,d in ranks:
        (T,C,R),v=options(q,b,d)
        if v is None:
            continue
        order,A,z,F,L,cols=v
        M=1<<q
        B=1<<b
        code=[sum(((j&col).bit_count()&1)<<i for i,col in enumerate(cols))
              for j in range(1<<d)]
        assert len(a.elimination(cols[:min(b,q)],d))==A
        selected+=1
        for records in ([0,1]+[0]*(M-2),[rng.randrange(B) for _ in range(M)]):
            spectrum=a.walsh(records,B+1)
            state,begin=encode_variable(spectrum,b,min(b,q),F)
            assert len(state)==R
            for y in {0,M-1,*(rng.randrange(M) for _ in range(7))}:
                if len({y&j for j in code})<len(code):
                    assert len(a.elimination([col for j,col in enumerate(cols) if y>>j&1],d))<d
                    deficient+=1
                    continue
                f=[i for i in range(M) if all(a.sign(i,y&j)==a.sign(z,k) for k,j in enumerate(code))]
                assert len(f)==M>>d and not set(f).intersection(F)
                read=begin()
                reply=[read(i) for i in f]
                assert [v for v,_ in reply]==[spectrum[i] for i in f]
                assert b*L+sum(t for _,t in reply)<=T
                assert b*L+(b+1)*len(reply)==C
                for i in {0,M-1,rng.randrange(M)}:
                    x=i^y
                    value=sum(a.sign(i,j)*v for j,(v,_) in zip(f,reply,strict=True))*pow(len(f),-1,B+1)
                    value-=sum(a.sign(z,k)*records[x^(y&((M-1)^j))]
                               for k,j in enumerate(code[1:],1))
                    assert value%(B+1)==records[i]
                    full+=1
    assert selected and full and deficient
    print('low-rank bin coordinates witness',n,old,new,'physical cubes, targets and deficient',selected,full,deficient)


def check_variable_fields(rng):
    checks=0
    for q,b in ((4,3),(5,2),(5,3),(6,6)):
        M=1<<q
        h=min(b,q)
        size=1<<h
        for density in (0,1,4,9,15,16):
            F=tuple(f for f in range(M) if rng.randrange(16)<density)
            spectrum=[rng.randrange((1<<b)+1) for _ in range(M)]
            spectrum[::2]=[1<<b]*(M//2)
            state,open_query=encode_variable(spectrum,b,h,F)
            full,widths=metadata(q,h,F)
            assert len(state)==b*(M-len(F))+(h+1)*full+sum(widths.values())
            read=open_query()
            for f in range(M-1,-1,-1):
                if f not in F:
                    assert read(f)[0]==spectrum[f]
                    checks+=1
            assert not any(width for group,width in widths.items()
                           if all(f in F for f in range(group*size,(group+1)*size)))
    print('variable label fields recovered in reversed physical requests',checks)


if __name__=='__main__':
    rng=Random(45985)
    check_variable_fields(Random(1934))
    physical(1179649,rng)
    strict_t=strict_r=0
    for n in range(65536,131072,389):
        old,new,_=compare(n)
        strict_t+=new[0]<old[0]
        strict_r+=new[2]<old[2]
    print('low-rank bin coordinates sample, strict T and R',len(range(65536,131072,389)),strict_t,strict_r)
