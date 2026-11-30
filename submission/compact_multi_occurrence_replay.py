from bisect import bisect_left
from collections import Counter
from functools import lru_cache, partial
from random import Random

import replay as old
from all_compact_ranks_replay import WIDTHS
from compact_coordinate_order_replay import options, permuted_code
from compact_exact_state_replay import code, frame_count, span, verify_physical
from compact_rank_frontier_replay import width_offer
from compact_single_occurrence_replay import compare as incumbent, encode_bins, expanded


def metadata(b,q,F,t):
    h=b+t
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
            c=s//limit-int(s==size)
            e=c.bit_length()
            state+=(b+e+c*(width-b))*nb
            sizes[b+e+c*width]+=nb
    return h,groups,sizes,state


@lru_cache(maxsize=256)
def choices(b,q):
    earlier=expanded(b,q)
    if q<b+2 or q>20:
        return earlier
    more=[]
    for cost,mode in options(b,q):
        if mode is None:
            continue
        d=mode[0]
        columns,_,E,_,F=code(q,*mode) if len(mode)==2 else permuted_code(q,*mode)
        for t in range(2,min(4,q-b)+1):
            h,G,sizes,R=metadata(b,q,F,t)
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
            more.append((price,(*mode,t)))
    return earlier+tuple(more)



def fields(count,b,t):
    limit=1<<b
    e=(count-1).bit_length()
    cap=count//limit-int(count==limit<<t)
    return e,cap,cap.bit_length()


def make_bin(values,b,t):
    length=len(values)
    limit=1<<b
    if length<limit:
        from compact_single_occurrence_replay import make_bin as short_bin
        return short_bin(values,b)
    e,cap,count_width=fields(length,b,t)
    frequency=Counter(values)
    label=next(x for x in range(limit) if frequency[x]<=cap)
    positions=[i for i,v in enumerate(values) if v==label]
    out=old.bits(label,b)+old.bits(len(positions),count_width)
    for p in positions:
        out.extend(old.bits(p,e))
    for value in values:
        if value!=label:
            out.extend(old.bits(value-int(value>label),b))
    state=b*length+b+count_width+cap*(e-b)
    assert len(out)<=state
    out.extend([0]*(state-len(out)))
    return out


def read_header(array,start,length,b,t):
    if length<(1<<b):
        width=length.bit_length()
        return old.integer(array,start,width),(),start+width,width
    e,cap,count_width=fields(length,b,t)
    label=old.integer(array,start,b)
    count=old.integer(array,start+b,count_width)
    assert count<=cap
    p=start+b+count_width
    positions=tuple(old.integer(array,p+e*j,e) for j in range(count))
    actual=b+count_width+count*e
    return label,positions,start+actual,actual


def read_value(array,header,ordinal,b):
    label,positions,start,_=header
    earlier=bisect_left(positions,ordinal)
    if earlier<len(positions) and positions[earlier]==ordinal:
        return label,0
    physical=ordinal-earlier
    field=old.integer(array,start+b*physical,b)
    return field+int(field>=label),b


def new_encoder(spectrum,b,h,F):
    t=h-b
    return encode_bins(spectrum,b,h,F,pack=partial(make_bin,t=t),
                       parse=partial(read_header,t=t),decode_field=read_value)


def physical_headers():
    rng=Random(9017423)
    tested=exceptions=0
    for b in (6,7,8,10):
        for t in (2,3,4):
            limit=1<<b
            copies=1<<t
            Q=limit+1
            full=[j for j in range(limit) for _ in range(copies)]
            full[full.index(copies)]=0
            assert sum(full)%Q==0
            for values in (full,[0]*len(full),[rng.randrange(Q) for _ in range(limit+19)],
                           [rng.randrange(Q) for _ in range(limit-5)]):
                box=make_bin(values,b,t)
                header=read_header(box,0,len(values),b,t)
                rebuilt=[read_value(box,header,i,b)[0] for i in range(len(values))]
                assert rebuilt==values
                if values is full:
                    assert len(header[1])==copies-1
                exceptions+=len(header[1])
                tested+=len(values)
    return tested,exceptions


def compare(n):
    assert n>=65536
    _,prior,_=incumbent(n)
    best=prior
    selected=None
    for b in WIDTHS:
        offer=width_offer(n,b,prior,choices)
        if offer is not None and offer[0]<best:
            best,selected=offer[0],(b,offer[1])
    return prior,best,selected


if __name__=='__main__':
    print('compact multi-occurrence header fields and exceptions',*physical_headers())
    for t in (2,3,4):
        verify_physical(((6,10,2,False),(8,12,3,False)),
                        mask_trials=5,geometry=partial(metadata,t=t),encoder=new_encoder)
    samples={b*(1<<q)+delta for b in WIDTHS for q in range(13,19) for delta in (-1,0,1)
             if b*(1<<q)+delta>=65536}
    samples.update({65536,524289,1048577,8388608})
    wins=Counter()
    counts=[0,0,0]
    for n in sorted(samples):
        prior,best,chosen=compare(n)
        assert all(a<=b for a,b in zip(best,prior,strict=True))
        if chosen:
            wins[chosen[0]]+=1
        for i in range(3):
            counts[i]+=best[i]<prior[i]
    assert all(counts)
    print('compact multi-occurrence sample and strict T/C/S',len(samples),*counts)
    print('compact multi-occurrence selected widths',tuple(sorted(wins.items())))
    for n in (262144,655360,1048577,8388608):
        print('compact multi-occurrence actual witness',n,*compare(n))
