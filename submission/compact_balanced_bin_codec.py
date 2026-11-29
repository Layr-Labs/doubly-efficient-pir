from collections import Counter
from functools import partial

import replay as core
from compact_combinadic_replay import position_bits, rank_subset, unrank_subset
from compact_exact_state_replay import code, decode, packet, parity, sign
from compact_multi_occurrence_replay import fields, read_value
from compact_single_occurrence_replay import encode_bins, make_bin as make_short_bin
from compact_peak_bins_replay import metadata


def pack(values,b,t):
    length=len(values)
    B=1<<b
    if length<B:
        return make_short_bin(values,b)
    _,cap,k=fields(length,b,t)
    counts=Counter(values)
    label=next((j for j in range(B) if counts[j]<=cap),None)
    if label is None:
        assert length==1<<(b+t) and all(counts[j]==1<<t for j in range(B))
        assert counts[B]==0
        out=core.bits(0,b)+core.bits(3,k)+[1,1]
        for v in values:
            out.extend(core.bits(v,b))
    else:
        positions=tuple(j for j,value in enumerate(values) if value==label)
        c=len(positions)
        rank=rank_subset(positions)
        w=position_bits(length,c)
        out=core.bits(label,b)+core.bits(c,k)
        if length==1<<(b+t) and label==0 and c==3:
            out.extend(core.bits(rank>>(w-2),2))
            out.extend(core.bits(rank&((1<<(w-2))-1),w-2))
        else:
            out.extend(core.bits(rank,w))
        for v in values:
            if v!=label:
                out.extend(core.bits(v-int(v>label),b))
    peak=min(cap,(length+1)//(B+1))
    reserve=b*length+b+k+position_bits(length,peak)-b*peak
    assert reserve>=len(out)
    return out+[0]*(reserve-len(out))


def header(state,at,length,b,t):
    if length<(1<<b):
        width=length.bit_length()
        return core.integer(state,at,width),(),at+width,width
    _,cap,k=fields(length,b,t)
    label=core.integer(state,at,b)
    c=core.integer(state,at+b,k)
    assert c<=cap
    w=position_bits(length,c)
    pos=at+b+k
    if length==1<<(b+t) and label==0 and c==3:
        prefix=core.integer(state,pos,2)
        if prefix==3:
            return label,None,pos+2,b+k+2
        rank=(prefix<<(w-2))+core.integer(state,pos+2,w-2)
    else:
        rank=core.integer(state,pos,w)
    return label,unrank_subset(length,c,rank),pos+w,b+k+w


def read(state,record,j,b):
    if record[1] is None:
        return core.integer(state,record[2]+b*j,b),b
    return read_value(state,record,j,b)


def verify():
    q,b,t=5,2,2
    M=1<<q
    size=1<<(b+t)
    Q=(1<<b)+1
    target=[j%(1<<b) for j in range(size)]
    inverse=[v*pow(size,-1,Q)%Q for v in core.walsh(target,Q)]
    lifts={(a-v)%Q:(a,v) for a in range(1<<b) for v in range(1<<b)}
    pairs=[lifts[v] for v in inverse]
    raw=[a for a,_ in pairs]+[b for _,b in pairs]
    spectrum=core.walsh(raw,Q)
    assert spectrum[size:]==target
    _,words,E,z,F=code(q,1,False)
    assert F==(0,)
    state,open_query=encode_bins(spectrum,b,b+t,F,pack=partial(pack,t=t),
                                 parse=partial(header,t=t),decode_field=read)
    assert len(state)==metadata(b,q,F,t)[-1]
    offset=len(pack(spectrum[1:size],b,t))
    balanced=header(state,offset,size,b,t)
    assert balanced[1] is None
    ordinary=[1]*4+[2]*4+[3]*4+[4]+[0]*3
    bits=pack(ordinary,b,t)
    ordinary_header=header(bits,0,size,b,t)
    assert ordinary_header[0]==0 and ordinary_header[1]==(13,14,15)
    assert [read(bits,ordinary_header,j,b)[0] for j in range(size)]==ordinary
    seen=check=deficient=0
    for y in range(M):
        mapped=tuple(w&y for w in words)
        is_full=len(set(mapped))==len(words)
        answer=[]
        ids=[]
        if is_full:
            ids=[f for f in range(M) if all(parity(f,w)==parity(z,a)
                                           for a,w in enumerate(mapped))]
            assert len(ids)==M//len(words)
            read_field=open_query()
            for f in ids:
                answer.append(read_field(f)[0])
            wire=[packet(answer[i:i+(1<<(b-1))],b) for i in range(0,len(answer),1<<(b-1))]
            answer=[v for fragment in wire for v in decode(fragment,b,(len(fragment)-1)//b)]
            seen+=sum(f>=size for f in ids)
        for i in range(M):
            x=i^y
            left={e:raw[x^e] for e in E}
            if is_full:
                recovered=sum(sign(i,f)*v for f,v in zip(ids,answer,strict=True))*pow(len(ids),-1,Q)
                recovered-=sum(sign(z,a)*left[y&(M-1-w)] for a,w in enumerate(words[1:],1))
            else:
                recovered=left[y]
                deficient+=1
            assert recovered%Q==raw[i]
            check+=1
    assert seen and deficient
    return check,deficient,seen,len(state),balanced[-1],ordinary_header[-1]
