from bisect import bisect_left
from collections import Counter
from functools import lru_cache
from random import Random

import replay as old
from all_compact_ranks_replay import WIDTHS
from compact_coordinate_order_replay import options, compare as incumbent, permuted_code
from compact_exact_state_replay import code, frame_count, span, verify_physical
from compact_rank_frontier_replay import width_offer


def metadata(b,q,F):
    h=b+1
    size=1<<h
    limit=1<<b
    groups=1<<(q-h)
    removed=Counter(f>>h for f in F)
    counts=Counter(size-n for n in removed.values())
    counts[size]+=groups-len(removed)
    sizes=Counter()
    state=b*((1<<q)-len(F))
    for s,nb in counts.items():
        if not s:
            continue
        if s<limit:
            label=s.bit_length()
            state+=label*nb
            sizes[label]+=nb
        else:
            width=(s-1).bit_length()
            state+=(1+max(b,width))*nb
            sizes[b+width+1]+=nb
    return h,groups,sizes,state


@lru_cache(maxsize=256)
def expanded(b,q):
    base=options(b,q)
    if q<=b or q>20:
        return base
    more=[]
    for cost,mode in base:
        if mode is None:
            continue
        d=mode[0]
        columns,_,E,_,F=(code(q,*mode) if len(mode)==2 else permuted_code(q,*mode))
        h,G,sizes,R=metadata(b,q,F)
        K=1<<(q-d)
        A=len(span(columns[:h])).bit_length()-1
        J=K>>(h-A)
        extra=0
        for width,nb in sorted(sizes.items(),reverse=True):
            used=min(J,nb)
            extra+=used*width
            J-=used
        common=b*(len(E)+G+K)
        price=(common+extra,common+frame_count(b,K),R)
        if any(t<c for t,c in zip(price,cost,strict=True)):
            more.append((price,(*mode,'one')))
    return base+tuple(more)



def make_bin(values,b):
    count=len(values)
    limit=1<<b
    if count<limit:
        width=count.bit_length()
        if not count:
            return []
        present=set(values)
        label=next(x for x in range(1<<width) if x not in present)
        out=old.bits(label,width)
        ordinary=values
    else:
        position_bits=(count-1).bit_length()
        frequencies=Counter(values)
        label=next(x for x in range(limit) if frequencies[x]<=1)
        exceptional=values.index(label) if frequencies[label] else None
        out=[int(exceptional is not None)]+old.bits(label,b)
        if exceptional is None:
            ordinary=values
        else:
            out.extend(old.bits(exceptional,position_bits))
            ordinary=values[:exceptional]+values[exceptional+1:]
        width=1+max(b,position_bits)
    for value in ordinary:
        out.extend(old.bits(value-int(value>label),b))
    out.extend([0]*(b*count+width-len(out)))
    assert len(out)==b*count+width
    return out


def read_header(array,start,count,b):
    if count<(1<<b):
        width=count.bit_length()
        return old.integer(array,start,width),None,start+width,width
    flag=array[start]
    label=old.integer(array,start+1,b)
    pos=start+1+b
    width=(count-1).bit_length()
    if not flag:
        return label,None,pos,b+1
    return label,old.integer(array,pos,width),pos+width,b+width+1


def read_value(array,header,ordinal,b):
    label,exceptional,pos,_=header
    if exceptional==ordinal:
        return label,0
    physical=ordinal-int(exceptional is not None and exceptional<ordinal)
    field=old.integer(array,pos+b*physical,b)
    return field+int(field>=label),b


def encode_bins(spectrum,b,h,F,pack=make_bin,parse=read_header,decode_field=read_value):
    states=[]
    starts=[]
    excluded=set(F)
    size=1<<h
    for begin in range(0,len(spectrum),size):
        values=[spectrum[f] for f in range(begin,begin+size) if f not in excluded]
        starts.append((len(states),len(values)))
        states.extend(pack(values,b))
    def open_query():
        headers={}
        def read(f):
            assert f not in excluded
            group,local=divmod(f,size)
            cost=0
            if group not in headers:
                start,count=starts[group]
                headers[group]=parse(states,start,count,b)
                cost=headers[group][-1]
            ordinal=local-bisect_left(F,f)+bisect_left(F,f-local)
            value,body=decode_field(states,headers[group],ordinal,b)
            return value,cost+body
        return read
    return states,open_query


def physical_branches():
    rng=Random(890003)
    branches=Counter()
    tested=0
    for b in (6,7,8,10):
        limit=1<<b
        Q=limit+1
        singleton=[j for j in range(limit) for _ in range(2)]
        singleton[singleton.index(2)]=0
        assert sum(singleton)%Q==0
        for values in ([0]*(2*limit),singleton,
                       [rng.randrange(Q) for _ in range(limit-1)],
                       [rng.randrange(Q) for _ in range(limit+17)]):
            box=make_bin(values,b)
            header=read_header(box,0,len(values),b)
            expected=[read_value(box,header,i,b)[0] for i in range(len(values))]
            assert expected==values
            branches[(len(values)>=limit,header[1] is not None)]+=1
            tested+=len(values)
    assert branches[False,False] and branches[True,False] and branches[True,True]
    return tested,tuple(sorted(branches.items()))


def compare(n):
    assert n>=65536
    _,prior,_=incumbent(n)
    best=prior
    chosen=None
    for b in WIDTHS:
        offer=width_offer(n,b,prior,expanded)
        if offer is not None and offer[0]<best:
            best,chosen=offer[0],(b,offer[1])
    return prior,best,chosen


if __name__=='__main__':
    print('compact singleton occurrence fields and header branches',*physical_branches())
    verify_physical(((6,9,2,False),(7,12,4,True),(8,12,3,False),(10,12,3,False)),
                    mask_trials=9,geometry=metadata,encoder=encode_bins)
    samples={b*(1<<q)+delta for b in WIDTHS for q in range(13,19) for delta in (-1,0,1)
             if b*(1<<q)+delta>=65536}
    samples.update({65536,524289,1048577,8388608,117440512})
    counts=[0,0,0]
    widths=Counter()
    for n in sorted(samples):
        prior,best,chosen=compare(n)
        assert all(a<=b for a,b in zip(best,prior,strict=True))
        if chosen:
            widths[chosen[0]]+=1
        for i in range(3):
            counts[i]+=best[i]<prior[i]
    assert all(counts)
    print('compact singleton occurrence sample and strict T/C/S',len(samples),*counts)
    print('compact singleton occurrence selected widths',tuple(sorted(widths.items())))
    for n in (163841,180224,524289,1048577,8388608):
        print('compact singleton occurrence actual witness',n,*compare(n))
