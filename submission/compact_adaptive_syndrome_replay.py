from functools import lru_cache
from pathlib import Path
from random import Random

import replay as old
from compact_combinadic_replay import metadata, new_encoder
from compact_exact_state_replay import (
    decode, encode, frame_count, labels, packet, parity, sign, span,
)
from compact_mixed_widths_replay import compare as incumbent


WIDTHS = (6,8,10,12,15)


def subcubes(columns,d,z):
    free = (1<<len(columns))-1
    words = tuple(sum(parity(a,c)<<j for j,c in enumerate(columns)) for a in range(1<<d))
    raw = set()
    omitted = set()
    for a,w in enumerate(words[1:],1):
        holes = free^w
        f = holes
        include = parity(a,z)
        while True:
            raw.add(f)
            if include:
                omitted.add(f)
            if f==0:
                break
            f = (f-1)&holes
    return words,raw,omitted


@lru_cache(maxsize=1)
def charts():
    filename=Path(__file__).with_name('adaptive-syndrome-columns.txt')
    results={}
    for line in filename.read_text().splitlines():
        q,d,E,static,F,z0,z1,*cols=map(int,line.split())
        assert 9<=q<=13 and d==3 and len(cols)==q
        assert len(span(cols))==1<<d
        assert len(results)==q-9 and cols[0]==1 and 0 < z0 < 1<<d and 0 < z1 < 1<<d
        words,raw,_=subcubes(cols,d,z0)
        cap=max(len(subcubes(cols,d,z)[2]) for z in range(1,1<<d))
        assert len(raw)==E and cap==static
        _,_,F0=subcubes(cols[1:],d,z0)
        _,_,F1=subcubes(cols[1:],d,z1)
        _,_,F2=subcubes(cols[1:],d,z1^cols[0])
        omitted={f<<1 for f in F0&F1}|{(f<<1)|1 for f in F0&F2}
        assert len(omitted)==F and F>static
        results[q]=(tuple(cols),words,raw,tuple(sorted(omitted)),z0,z1,static)
    assert tuple(results)==tuple(range(9,14))
    return results


def prices(b,q,row,t,ranked_metadata=metadata):
    columns,words,raw,F,_,_,_=row
    h,G,widths,R=ranked_metadata(b,q,F,t) if t else labels(b,q,F)
    low_rank=len(span(columns[:h])).bit_length()-1
    K=(1<<q)//len(words)
    J=K>>(h-low_rank)
    debit=0
    for w,count in sorted(widths.items(),reverse=True):
        touched=min(count,J)
        debit+=touched*w
        J-=touched
    common=b*(len(raw)+G+K)
    return common+debit,common+frame_count(b,K)+2*q,R


def compare(n):
    _,before,_=incumbent(n)
    best=before
    selected=None
    for b in WIDTHS:
        words,tail=divmod(n,b)
        if tail or words&(words-1):
            continue
        q=words.bit_length()-1
        row=charts().get(q)
        if row is None:
            continue
        for t in (0,*range(2,min(7,q-b)+1)):
            offer=prices(b,q,row,t)
            if offer<best and all(u<=v for u,v in zip(offer,before,strict=True)):
                best,selected=offer,(b,q,t,len(row[3]),row[4],row[5])
    return before,best,selected


def explicit_omissions():
    checked=0
    for q,(columns,_,_,F,z0,z1,_) in charts().items():
        expected=[]
        for f in range(1<<q):
            other=span(c for j,c in enumerate(columns) if j and f>>j&1)
            second=z1^(columns[0] if f&1 else 0)
            if z0 not in other and second not in other:
                expected.append(f)
            checked+=1
        assert tuple(expected)==F
    return checked


def physical(fixtures=None, required=(1,2,6)):
    rng=Random(89473)
    cases=deficient=field_count=0
    syndromes=set()
    if fixtures is None:
        fixtures = tuple((q,b,t,0,charts()[q]) for q,b,t in ((9,6,3),(10,8,2),(13,6,7)))
    for q,b,t,selector,row in fixtures:
        _,words,E,F,z0,z1,_=row
        M=1<<q
        Q=(1<<b)+1
        h=b+t
        data=[rng.getrandbits(b) for _ in range(M)]
        zero=[v if i&((1<<h)-1) else 0 for i,v in enumerate(data)]
        spectrum=old.walsh(zero,Q)
        state,view=new_encoder(spectrum,b,h,F)
        assert len(state)==metadata(b,q,F,t)[-1]
        if q<=10:
            query_masks=range(M)
        else:
            query_masks={0,M-1,*(rng.randrange(M) for _ in range(32))}
        for y in query_masks:
            z=z1 if y>>selector&1 else z0
            mapped=tuple(w&y for w in words)
            if len(set(mapped))<len(words):
                assert y in E
                deficient+=1
                continue
            syndromes.add(z)
            ids=[f for f in range(M)
                 if all(parity(f,w)==parity(z,a) for a,w in enumerate(mapped))]
            assert len(ids)==M//len(words) and set(ids).isdisjoint(F)
            read=view()
            result=[read(f)[0] for f in ids]
            assert result==[spectrum[f] for f in ids]
            chunks=[result[i:i+(1<<(b-1))] for i in range(0,len(result),1<<(b-1))]
            values=[v for group in chunks for v in decode(packet(group,b),b,len(group))]
            for i in (1,M-1):
                x=i^y
                value=sum(sign(i,f)*s for f,s in zip(ids,values,strict=True))*pow(len(ids),-1,Q)
                for a,w in enumerate(words[1:],1):
                    r=y&(M-1-w)
                    assert r in E
                    value-=sign(z,a)*zero[x^r]
                assert value%Q==data[i]
                cases+=1
            field_count+=len(ids)
    assert set(required)<=syndromes
    return cases,deficient,field_count


if __name__=='__main__':
    print('compact adaptive syndrome explicit omission tests',explicit_omissions())
    print('compact adaptive syndrome physical T branch, deficient, spectral fields',*physical())
    counts=[0,0,0]
    samples={(b<<q) for b in WIDTHS for q in charts()}
    for n in sorted(samples):
        before,after,selected=compare(n)
        assert all(u<=v for u,v in zip(after,before,strict=True))
        for j in range(3):
            counts[j]+=after[j]<before[j]
        if selected:
            print('compact adaptive syndrome complete witness',n,before,after,selected)
    assert counts[0] and counts[2]
    print('compact adaptive syndrome sample and strict T/C/S',len(samples),*counts)
