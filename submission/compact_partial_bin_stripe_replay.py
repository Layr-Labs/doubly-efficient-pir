from collections import Counter
from functools import lru_cache, partial
from math import comb

import replay as core
from compact_combinadic_replay import position_bits, rank_subset, read_header
from compact_exact_state_replay import decode, packet, parity, sign
from compact_multi_occurrence_replay import fields, read_value
from compact_single_occurrence_replay import encode_bins

from compact_full_height_pure_replay import compare as old, chart
from compact_adaptive_syndrome_replay import prices, subcubes
from compact_exact_state_replay import span
from compact_small_peak_bins_replay import metadata


def compare(n):
    _,before,_=old(n)
    best=before
    selected=None
    for q in (21,22,23):
        b=n>>q
        if n!=b<<q or not 8<=b<=12:
            continue
        for d in (4,5,6):
            for prefix in (False,True):
                row=chart(q,d,prefix)
                for t in range(8,q-b+1):
                    h=b+t
                    if row[4] in span(row[0][h:]):
                        continue
                    T,C,R=prices(b,q,row,t,ranked_metadata=metadata)
                    G=1<<(q-h)
                    new=T-b*G,C-b*G,R
                    if new<best and all(x<=y for x,y in zip(new,before,strict=True)):
                        best,selected=new,(q,b,d,prefix,t,G)
    return before,best,selected


def verify(t):
    q,b=18,6
    h=b+t
    original=chart(21,5,False)
    cols=original[0][:q]
    z=original[4]
    words,E,F=subcubes(cols,5,z)
    F=tuple(sorted(F))
    M=1<<q
    Q=(1<<b)+1
    data=[0]*M
    data[0]=1
    for j in range(q-1):
        data[1<<j]=4 if j<16 else 1
    spectrum=core.walsh(data,Q)
    assert z not in span(cols[h:])

    def pack(values,width):
        length=len(values)
        _,cap,count_bits=fields(length,width,t)
        counts=Counter(values)
        label=next(j for j in range(1<<width) if counts[j]<=cap)
        positions=tuple(j for j,value in enumerate(values) if value==label)
        count=len(positions)
        assert length<1<<h and label==1 and 0<count<=3
        out=core.bits(label,width)+core.bits(count,count_bits)
        out.extend(core.bits(rank_subset(positions),position_bits(length,count)))
        for value in values:
            if value!=label:
                out.extend(core.bits(value-int(value>label),width))
        peak=min(cap,(length+1)//((1<<width)+1))
        expected=width*length+width+count_bits+position_bits(length,peak)-width*peak
        assert expected>=len(out)
        out.extend([0]*(expected-len(out)))
        return out

    state,view=encode_bins(spectrum,b,h,F,pack=pack,parse=partial(read_header,t=t),
                           decode_field=read_value)
    assert len(state)==metadata(b,q,F,t)[-1]
    bins=1<<(q-h)
    assert len({f>>h for f in F})==bins
    omission=set(F)
    checked=0
    accessed=0
    deficient=0
    for y in (0,M-1,(M-1)^32,(M-1)^1024):
        mapped=tuple(w&y for w in words)
        if len(set(mapped))<len(words):
            assert y in E
            assert data[1]==data[(1^y)^y]
            deficient+=1
            continue
        indices=[f for f in range(M)
                 if all(parity(f,mapped[1<<j])==((z>>j)&1) for j in range(5))]
        assert len(indices)==M>>5 and not omission.intersection(indices)
        read=view()
        residues=[read(f)[0] for f in indices]
        assert residues==[spectrum[f] for f in indices]
        retrieved=[]
        for i in range(0,len(residues),1<<(b-1)):
            chunk=residues[i:i+(1<<(b-1))]
            retrieved.extend(decode(packet(chunk,b),b,len(chunk)))
        for target in (0,1,1<<17,M-1):
            x=target^y
            value=sum(sign(target,f)*v for f,v in zip(indices,retrieved,strict=True))*pow(len(indices),-1,Q)
            for a,w in enumerate(words[1:],1):
                raw=y&(M-1-w)
                assert raw in E
                value-=sign(z,a)*data[x^raw]
            assert value%Q==data[target]
            checked+=1
        accessed+=len(indices)
    assert checked and deficient and data[0]==1
    return checked,deficient,accessed,bins,len(state)


if __name__=='__main__':
    for t in (11,12):
        print('partial bin physical retrievals, deficiencies, fields, bins and state',t,*verify(t),flush=True)
    counts=[0,0,0]
    samples=sorted({b<<q for q in (21,22,23) for b in (8,9,10,11)})
    for n in samples:
        before,after,mode=compare(n)
        assert all(u<=v for u,v in zip(after,before,strict=True))
        for j in range(3):
            counts[j]+=after[j]<before[j]
        print('partial bins with no stripe',n,before,after,mode,flush=True)
    assert counts[0] and counts[1]
    print('partial bins with no stripe sample and strict T/C/R',len(samples),*counts,flush=True)
