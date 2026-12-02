from collections import Counter
from functools import lru_cache

import compact_deeper_bins_replay as dp
import compact_combinadic_replay as comb
from compact_multi_occurrence_replay import fields
from compact_coordinate_order_replay import permuted_code
from compact_exact_state_replay import code, parity, span
from all_compact_ranks_replay import WIDTHS


def span_mask(space,c):
    out=space
    while space:
        bit=space&-space
        value=bit.bit_length()-1
        out|=1<<(value^c)
        space^=bit
    return out


def walsh(values):
    values=list(values)
    step=1
    while step<len(values):
        for start in range(0,len(values),2*step):
            for j in range(start,start+step):
                x,y=values[j],values[j+step]
                values[j],values[j+step]=x+y,x-y
        step*=2
    return values


@lru_cache(maxsize=128)
def exact(b,q,mode):
    d=mode[0]
    underlying=mode[:-2]
    t=mode[-2]
    columns,_,E,z,F=code(q,*underlying) if len(underlying)==2 else permuted_code(q,*underlying)
    h=b+t
    L=1<<h
    G=1<<(q-h)
    count=Counter(f>>h for f in F)
    low_spaces={1}
    for c in columns[:h]:
        low_spaces|={span_mask(low,c) for low in low_spaces}
    A=len(span(columns[:h])).bit_length()-1
    high_characters=tuple(sum(parity(a,c)<<j for j,c in enumerate(columns[h:]))
                          for a in range(1<<d))
    transforms={}
    best=0
    for low in low_spaces:
        r=low.bit_count().bit_length()-1
        needed=1<<(h-r)
        if r not in transforms:
            weights=[]
            for group in range(G):
                s=L-count[group]
                if s<needed:
                    weights.append(0)
                elif s<(1<<b):
                    weights.append(s.bit_length())
                else:
                    _,cap,k=fields(s,b,t)
                    extra=max(comb.position_bits(s,c)-b*max(0,c+needed-s) for c in range(cap+1))
                    weights.append(b+k+extra)
            transforms[r]=walsh(weights)
        fs=[a for a in range(1<<d) if not any(parity(a,k) for k in range(1<<d) if low>>k&1)]
        terms=tuple((high_characters[a],1-2*parity(a,z)) for a in fs)
        row=transforms[r]
        for y in range(G):
            if any(not (y&mask) for mask,_ in terms[1:]):
                continue
            measured=sum(coefficient*row[y&mask] for mask,coefficient in terms)
            assert measured%len(terms)==0
            best=max(best,measured//len(terms))
    _,_,sizes,_=comb.metadata(b,q,F,t)
    J=G>>(d-A)
    before=0
    for width,amount in sorted(sizes.items(),reverse=True):
        take=min(J,amount)
        before+=take*width
        J-=take
    assert best<=before
    return before,best



def direct_check():
    compared = 0
    for b,q,d,t in ((2,5,2,2),(2,6,2,2),(3,6,3,2),(3,7,3,3),(3,8,3,4)):
        columns,words,_,syndrome,F=code(q,d,False)
        h=b+t
        L=1<<h
        omitted=Counter(f>>h for f in F)
        direct=0
        for y in range(1<<q):
            if len({w&y for w in words})<1<<d:
                continue
            touched=Counter()
            for f in range(1<<q):
                if all(parity(a,syndrome)==parity(f,word&y) for a,word in enumerate(words)):
                    assert f not in F
                    touched[f>>h]+=1
            extra=0
            for group,k in touched.items():
                length=L-omitted[group]
                assert k<=length
                if length<1<<b:
                    extra+=length.bit_length()
                else:
                    _,cap,count_bits=fields(length,b,t)
                    extra+=b+count_bits+max(comb.position_bits(length,c)-b*max(0,c+k-length)
                                              for c in range(cap+1))
            direct=max(direct,extra)
            compared+=1
        before,certified=exact(b,q,(d,False,t,'colex'))
        assert certified==direct<=before
    return compared


def compare(n):
    assert n>=65536
    _,price,chosen=dp.compare(n)
    if chosen is None:
        _,price,chosen=comb.compare(n)
    if chosen is None:
        return price,price,()
    b,parts=chosen
    savings=[]
    for q,mode in parts:
        if mode is None or mode[-1]!='colex':
            continue
        before,after=exact(b,q,mode)
        if before>after:
            savings.append((q,mode,before,after))
    t,c,r=price
    return price,(t-sum(before-after for _,_,before,after in savings),c,r),tuple(savings)


if __name__=='__main__':
    print('compact projected header exact direct full-mask checks',direct_check())
    lengths={1<<q for q in range(17,24)}
    lengths.update({b*(1<<q)+delta for q in (14,16,18) for b in WIDTHS for delta in (0,1)})
    strict=0
    maximum=0
    for n in sorted(lengths):
        prior,new,changed=compare(n)
        assert new[0]<=prior[0] and new[1:]==prior[1:]
        if changed:
            strict+=1
            maximum=max(maximum,prior[0]-new[0])
    assert strict
    print('compact projected header sample and strict T and maximum saving',len(lengths),strict,maximum)
    n=8388608
    print('compact projected header actual witness',n,*compare(n))
