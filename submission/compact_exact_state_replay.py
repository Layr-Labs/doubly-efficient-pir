from bisect import bisect_left
from collections import Counter
from functools import lru_cache
from random import Random

import replay as old

CHECKS=(1,2,4,8,16,32,64,128,179,188,93,118)


def parity(u,v):
    return (u&v).bit_count()&1


def sign(u,v):
    return 1-2*parity(u,v)


def span(cols):
    out={0}
    for col in cols:
        out|={v^col for v in out}
    return out


def prefix_columns():
    basis=tuple((1<<j)|CHECKS[j] for j in range(8,12))
    return tuple(sum(((row>>j)&1)<<i for i,row in enumerate(basis)) for j in range(12))


def greedy_columns(q,d,prefixed):
    columns=list(prefix_columns()) if prefixed else []
    weights=[0]+[1]*((1<<d)-1)
    for c in columns:
        weights=[w*(2-parity(u,c)) for u,w in enumerate(weights)]
    for _ in range(len(columns),q):
        costs=weights.copy()
        step=1
        while step<len(costs):
            for start in range(0,len(costs),2*step):
                for j in range(start,start+step):
                    x,y=costs[j],costs[j+step]
                    costs[j],costs[j+step]=x+y,x-y
            step*=2
        c=min(range(len(weights)),key=costs.__getitem__)
        columns.append(c)
        weights=[w*(2-parity(u,c)) for u,w in enumerate(weights)]
    return tuple(columns)


@lru_cache(maxsize=64)
def code(q,d,prefixed):
    columns=greedy_columns(q,d,prefixed)
    if len(span(columns))!=1<<d:
        return None
    M=1<<q
    words=tuple(sum(parity(u,c)<<j for j,c in enumerate(columns)) for u in range(1<<d))
    E=set()
    for w in words[1:]:
        free=(M-1)^w
        f=free
        while True:
            E.add(f)
            if not f:
                break
            f=(f-1)&free
    E=tuple(sorted(E))
    if not d:
        return tuple(columns),words,E,0,()
    spans=[]
    misses=[0]*(1<<d)
    for f in E:
        reachable=span(c for j,c in enumerate(columns) if f>>j&1)
        spans.append(sum(1<<u for u in reachable))
        for u in reachable:
            misses[u]+=1
    syndrome=min(range(1,1<<d),key=misses.__getitem__)
    F=tuple(f for f,B in zip(E,spans,strict=True) if not (B>>syndrome)&1)
    return tuple(columns),words,E,syndrome,F


def labels(b,q,F):
    h=min(b,q)
    length=1<<h
    G=1<<(q-h)
    removed=Counter(f>>h for f in F)
    sizes=Counter((length-count).bit_length() for count in removed.values())
    sizes[h]+=G-len(removed)
    state=b*((1<<q)-len(F))+sum(w*num for w,num in sizes.items())
    return h,G,sizes,state


def frame_count(b,K):
    return (K+(1<<(b-1))-1)//(1<<(b-1))


@lru_cache(maxsize=256)
def cube_options(b,q):
    M=1<<q
    direct=(b*M,b*M,0)
    out=[(direct,None)]
    if not q:
        return tuple(out)
    d0=old.base_dimension(q)
    modes=[(d0,False)]
    if q>=12 and 4<=d0+1<=q:
        modes.append((d0+1,True))
    for d,flag in modes:
        plan=code(q,d,flag)
        if plan is None:
            continue
        columns,_,E,_,F=plan
        h,G,sizes,R=labels(b,q,F)
        K=M>>d
        A=(len(span(columns[:h]))).bit_length()-1
        J=K>>(h-A)
        extra=0
        for w,nb in sorted(sizes.items(),reverse=True):
            used=min(J,nb)
            extra+=used*w
            J-=used
        cost=b*(len(E)+G+K)
        out.append(((cost+extra,cost+frame_count(b,K),R),(d,flag)))
    return tuple(out)


def alternative(n,b,priority,options=cube_options):
    words,tail=divmod(n,b)
    if words.bit_length()>23:
        return None
    T=C=tail
    R=0
    qmax=0
    parts=[]
    for q in range(words.bit_length()):
        if not words>>q&1:
            continue
        (t,c,r),mode=min(options(b,q),key=lambda row:tuple(row[0][i] for i in priority))
        T+=t
        C+=c
        R+=r
        if mode is not None:
            qmax=q
        parts.append((q,mode))
    return (T,C+2*qmax,R),tuple(parts)


def incumbent(n):
    row=old.cut_with_local_ranks(n)
    width,_=old.best_suffix_width(row)
    T,C,funded=old.two_word_outer_price(row,width)
    b,M,r,d=row
    R=old.two_word_prices(r,width)[2]+b*M+(M.bit_length() if funded else 1)
    assert R<=n
    return T,C,R


def compare(n):
    old_price=incumbent(n)
    best=old_price
    chosen=None
    for b in (8,9,10):
        for p in ((0,1,2),(1,0,2),(2,0,1)):
            offer=alternative(n,b,p)
            if offer is None:
                continue
            cost,parts=offer
            if cost[1]<=old_price[1] and cost[2]<=old_price[2] and cost<best:
                best,chosen=cost,(b,p,parts)
    return old_price,best,chosen


def encode(spectrum,b,h,F,full_labels=False):
    size=1<<h
    state=[]
    starts=[]
    excluded=set(F)
    for begin in range(0,len(spectrum),size):
        surviving=[spectrum[f] for f in range(begin,begin+size) if f not in excluded]
        e=h if len(surviving)==size and not full_labels else len(surviving).bit_length()
        starts.append((len(state),e))
        if not surviving:
            continue
        present=set(surviving)
        label=next(v for v in range(1<<e) if v not in present)
        state.extend(old.bits(label,e))
        for v in surviving:
            state.extend(old.bits(v-int(v>label),b))
    def open_query():
        remembered={}
        def read(f):
            assert f not in excluded
            g,v=divmod(f,size)
            p,e=starts[g]
            cost=b
            if g not in remembered:
                remembered[g]=old.integer(state,p,e)
                cost+=e
            ordinal=v-bisect_left(F,f)+bisect_left(F,f-v)
            rank=old.integer(state,p+e+b*ordinal,b)
            return rank+int(rank>=remembered[g]),cost
        return read
    return state,open_query


def packet(values,b):
    k=len(values)
    assert 0<k<=1<<(b-1)
    e=(k-1).bit_length()
    specials=[j for j,v in enumerate(values) if v==1<<b]
    out=[1]*len(specials)+[0]
    for j in specials:
        out.extend(old.bits(j,e))
    for v in values:
        if v!=1<<b:
            out.extend(old.bits(v,b))
    assert len(out)<=b*k+1
    out.extend([0]*(b*k+1-len(out)))
    return out


def decode(frame,b,k):
    count=frame.index(0)
    e=(k-1).bit_length()
    head=count+1
    positions={old.integer(frame,head+e*j,e) for j in range(count)}
    head+=count*e
    assert len(positions)==count and all(j<k for j in positions)
    result=[]
    for j in range(k):
        if j in positions:
            result.append(1<<b)
        else:
            result.append(old.integer(frame,head,b))
            head+=b
    assert not any(frame[head:])
    return result


def verify_physical(cases=((8,5,1,False),(9,7,2,False),(10,9,2,False),(8,12,4,True)),
                    build=code, mask_trials=42, geometry=labels, encoder=encode):
    rng=Random(8201178)
    recovered=deficient=stripe=fields=0
    for b,q,*mode in cases:
        columns,words,E,z,F=build(q,*mode)
        M=1<<q
        Q=(1<<b)+1
        h,_,header_sizes,actual_size=geometry(b,q,F)
        K=M>>((len(words)-1).bit_length())
        A=len(span(columns[:h])).bit_length()-1
        visited=K>>(h-A)
        metadata_cap=0
        for width,quantity in sorted(header_sizes.items(),reverse=True):
            taken=min(visited,quantity)
            metadata_cap+=taken*width
            visited-=taken
        raw=[rng.getrandbits(b) for _ in range(M)]
        side=raw[::1<<h]
        data=[v if i%(1<<h) else 0 for i,v in enumerate(raw)]
        spectrum=old.walsh(data,Q)
        stored,view=encoder(spectrum,b,h,F)
        assert len(stored)==actual_size
        for y in {0,M-1,*(rng.randrange(M) for _ in range(mask_trials))}:
            masks={w&y for w in words}
            if len(masks)<len(words):
                assert y in E
                deficient+=1
                continue
            ids=[f for f in range(M) if all(sign(f,w&y)==sign(z,j) for j,w in enumerate(words))]
            read=view()
            result=[read(f) for f in ids]
            assert len(ids)==K and sum(cost for _,cost in result)<=b*K+metadata_cap
            present=[value for value,_ in result]
            assert present==[spectrum[f] for f in ids]
            batch=1<<(b-1)
            frames=[packet(present[i:i+batch],b) for i in range(0,len(present),batch)]
            assert sum(map(len,frames))==b*len(ids)+frame_count(b,len(ids))
            actual=[v for j,frame in enumerate(frames)
                    for v in decode(frame,b,min(batch,len(ids)-batch*j))]
            assert actual==present
            for i in {0,M-1,rng.randrange(M),rng.randrange(M>>h)<<h}:
                if not i%(1<<h):
                    ans=side[i>>h]
                    stripe+=1
                else:
                    x=i^y
                    ans=sum(sign(i,f)*v for f,v in zip(ids,actual,strict=True))*pow(len(ids),-1,Q)
                    for j,w in enumerate(words[1:],1):
                        off=y&((M-1)^w)
                        assert off in E
                        ans-=sign(z,j)*data[x^off]
                    ans%=Q
                assert ans==raw[i]
                recovered+=1
            fields+=len(ids)
    print('exact-cap compact physical targets, deficient cases, stripe targets and fields',
          recovered,deficient,stripe,fields)


if __name__=='__main__':
    verify_physical()
    cases=set(range(65536,131072,1993))
    cases.update((1<<q)+delta for q in range(17,24) for delta in (0,1,29999))
    counts=[0,0,0]
    for n in sorted(cases):
        old_price,new,mode=compare(n)
        assert all(p<=o for p,o in zip(new,old_price,strict=True))
        for i in range(3):counts[i]+=new[i]<old_price[i]
    assert all(counts)
    print('exact-cap compact samples and strict T/C/S',len(cases),*counts)
    for n in (65536,524289,1048577,8388608):
        old_price,new,mode=compare(n)
        print('exact-cap compact actual witness',n,old_price,new,mode)
