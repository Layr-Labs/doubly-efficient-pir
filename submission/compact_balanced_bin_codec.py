from collections import Counter
from functools import lru_cache
from math import comb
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

def verify(prefix=False):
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
    write,load=(prefix_pack,prefix_header) if prefix else (pack,header)
    state,open_query=encode_bins(spectrum,b,b+t,F,pack=partial(write,t=t),
                                 parse=partial(load,t=t),decode_field=read)
    reserve=(prefix_prices(b,b+t,2,{size-1:1,size:1})[-1]
             if prefix else metadata(b,q,F,t)[-1])
    assert len(state)==reserve
    offset=len(write(spectrum[1:size],b,t))
    balanced=load(state,offset,size,b,t)
    assert balanced[1] is None
    ordinary=[1]*4+[2]*4+[3]*4+[4]+[0]*3
    bits=write(ordinary,b,t)
    ordinary_header=load(bits,0,size,b,t)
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

@lru_cache(maxsize=512)
def parameters(length,b,t,tight=False):
    base=1<<b
    if length<base:
        w=length.bit_length()
        return 0,w,w,False
    marker=length==1<<(b+t)
    cap=length//base-marker
    c=cap
    top=term=base*comb(length,cap)
    running=(int(marker)<<(b*cap))+term
    while True:
        if not c or base*c<=length-c+1:
            upper=running+c*term
            w=(running-1).bit_length()
            if w==(upper-1).bit_length():
                cut=more=0
                if tight and cap:
                    limit=1<<w
                    cut=min(b,(1+(limit-upper)//top).bit_length()-1)
                    more=min(b,(1+(limit-running)//top).bit_length()-1)
                if cut==more:
                    return cap,w-b*cap,w-cut,marker
        term=term*base*c//(length-c+1)
        running+=term
        c-=1

def previous_limits(length,b,t):
    if length<1<<b:
        return (length.bit_length(),)*2
    base=1<<b
    cap=length//base-(length==1<<(b+t))
    peak=min(cap,(length+1)//(base+1))
    overhead=b+cap.bit_length()
    reservation=overhead+(comb(length,peak)-1).bit_length()-b*peak
    debit=overhead+(comb(length,cap)-1).bit_length()
    return reservation,debit

def canonical_rows(length,b,cap,marker,cut=0):
    offset=int(marker)
    choose=1
    for c in range(cap+1):
        if c:
            offset <<= b-(cut if c==cap else 0)
            choose=choose*(length-c+1)//c
        yield c,offset,choose
        offset+=(1<<b)*choose

def layout(length,b,t,tight=False):
    cap,reservation,debit,marker=parameters(length,b,t,tight)
    existing=previous_limits(length,b,t)
    if (length<1<<b or reservation>existing[0] or debit>existing[1]
            or (reservation,debit)==existing):
        return None
    return cap,reservation,debit,marker

def prefix_prices(b,h,groups,counts,tight=False):
    t=h-b
    sizes=Counter()
    state=0
    for length,count in counts.items():
        if not length:
            continue
        selected=layout(length,b,t,tight)
        r,d=previous_limits(length,b,t) if selected is None else selected[1:3]
        state+=(b*length+r)*count
        sizes[d]+=count
    return h,groups,sizes,state

def prefix_pack(values,b,t,tight=False):
    length=len(values)
    selected=layout(length,b,t,tight)
    if selected is None:
        return pack(values,b,t)
    cap,reservation,debit,marker=selected
    cut=reservation+b*cap-debit
    alphabet=1<<b
    counts=Counter(values)
    label=next((v for v in range(alphabet) if counts[v]<=cap),None)
    if label is None:
        assert marker and counts[alphabet]==0
        head=[0]*reservation
        payload=values
    else:
        positions=tuple(j for j,v in enumerate(values) if v==label)
        c=len(positions)
        _,offset,choose=next(row for row in canonical_rows(length,b,cap,marker,cut)
                             if row[0]==c)
        integer=offset+label*choose+rank_subset(positions)
        width=debit if c==cap else reservation+b*c
        head=core.bits(integer,width)[::-1]
        payload=(v-int(v>label) for v in values if v!=label)
    for v in payload:
        head.extend(core.bits(v,b))
    padding=b*length+reservation-len(head)
    assert padding in (0,cut)
    head.extend([0]*padding)
    return head

def prefix_header(state,at,length,b,t,tight=False):
    selected=layout(length,b,t,tight)
    if selected is None:
        return header(state,at,length,b,t)
    cap,reservation,last,marker=selected
    cut=reservation+b*cap-last

    def draw(first,width):
        value=0
        for bit in state[first:first+width]:
            value=(value<<1)|bit
        return value

    code=draw(at,reservation)
    if marker and code==0:
        return 0,None,at+reservation,reservation
    previous=reservation
    for c,offset,choose in canonical_rows(length,b,cap,marker,cut):
        debit=last if c==cap else reservation+b*c
        if c:
            extra=debit-previous
            code=(code<<extra)|draw(at+previous,extra)
        if offset<=code<offset+(choose<<b):
            label,rank=divmod(code-offset,choose)
            return label,unrank_subset(length,c,rank),at+debit,debit
        previous=debit
    raise ValueError('invalid prefix code')

def tight_prefix_physical():
    tests=fields=0
    for b,t,L in ((2,2,9),(2,3,17),(3,5,144)):
        cap,r,debit,_=layout(L,b,t,True)
        assert debit<layout(L,b,t)[2]
        for count in (0,cap-1,cap):
            words=[1<<b]*L
            for i in range(0,2*count,2):
                words[i]=0
            state=prefix_pack(words,b,t,True)
            record=prefix_header(state,0,L,b,t,True)
            assert len(state)==b*L+r
            assert record[-1]==(debit if count==cap else r+b*count)
            assert [read(state,record,i,b)[0] for i in range(L)]==words
            tests+=1
            fields+=L
    return tests,fields

def tall_physical(b=5,q=18,t=12,canonical=True):
    B=1<<b
    Q=B+1
    size=1<<(b+t)
    target=[i%B for i in range(size)]
    inverse=[r*pow(size,-1,Q)%Q for r in core.walsh(target,Q)]
    half=pow(2,-1,Q)
    for total in range(Q):
        lifts={v:((total+v)*half%Q,(total-v)*half%Q) for v in set(inverse)}
        if all(max(pair)<B for pair in lifts.values()):
            break
    else:
        raise AssertionError('no bounded raw pair lifts')
    pairs=[lifts[v] for v in inverse]
    raw=[a for a,_ in pairs]+[c for _,c in pairs]
    spectrum=core.walsh(raw,Q)
    assert spectrum[size:]==target and not any(spectrum[1:size])
    assert (layout(size,b,t) is not None)==canonical
    _,rows,E,z,F=code(q,1,False)
    assert len(E)==1 and F==(0,)
    state,open_query=encode_bins(spectrum,b,b+t,F,pack=partial(prefix_pack,t=t),
                                 parse=partial(prefix_header,t=t),decode_field=read)
    offset=len(prefix_pack(spectrum[1:size],b,t))
    marker=prefix_header(state,offset,size,b,t)
    assert marker[1] is None
    expected=prefix_prices(b,b+t,2,{size-1:1,size:1})[-1]
    assert len(state)==expected
    queries=fields=balanced=0
    for y in (1,size,2*size-1,size+1701):
        assert len(rows)==2
        indices=[f for f in range(2*size) if parity(f,y)==z]
        assert len(indices)==size and not set(indices).intersection(F)
        get=open_query()
        contents=[get(f)[0] for f in indices]
        assert contents==[spectrum[f] for f in indices]
        for i in (0,1,size-1,size,size+1,2*size-1):
            opened=(sum(sign(i,f)*v for f,v in zip(indices,contents,strict=True))
                    *pow(size,-1,Q))%Q
            # Rank-one cube: the other word is x=i xor y and z=1.
            assert (opened+raw[i^y])%Q==raw[i]
            queries+=1
        fields+=len(indices)
        balanced+=sum(f>=size for f in indices)
    return queries,fields,balanced,len(state),marker[-1]


def early_storage_certificate():
    import compact_combinadic_replay as grouped

    shapes=[]
    for q in range(31,38):
        table=getattr(grouped,f'Q{q}_LOW')
        for b in range(9,17):
            low=table.get(b,grouped.Q33_LOW[b-9]) if q==34 else table[b if q<33 else b-9]
            coords=[j for j in range(q) if low>>j&1] if isinstance(low,int) else low
            assert len(set(coords))==len(coords) and all(0<=j<q for j in coords)
            if isinstance(low,int):
                assert low.bit_count()==len(coords) and 0<=low<1<<q
            shapes.append((q,b,len(coords)))
    assert len(shapes)==56
    assert [(q,b,h) for q,b,h in shapes if h!=b]==[(37,9,11)]
    max_reserve=max_debit=pairs=0
    for length in range(512,2049):
        _,cap,k=fields(length,9,2)
        peak=min(cap,(length+1)//513)
        reserve=9+k+position_bits(length,peak)-9*peak
        for count in range(cap+1):
            debit=9+k+position_bits(length,count)
            assert debit-9*count<=reserve
            max_debit=max(max_debit,debit)
            pairs+=1
        max_reserve=max(max_reserve,reserve)
        if length==2048:
            assert 9+k+2<=reserve and comb(length,3)<=3*(1<<29)
    assert (pairs,max_reserve,max_debit)==(4612,15,42)
    return len(shapes),pairs,max_reserve,max_debit


if __name__=='__main__':
    from sys import argv

    if argv[1:]==['--early-storage']:
        print(*early_storage_certificate())
