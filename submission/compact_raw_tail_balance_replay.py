from collections import Counter
from random import Random

import replay as core
from compact_combinadic_replay import new_encoder
from compact_exact_state_replay import code, decode, packet, parity, sign
from compact_span_joint_rows_replay import compare as choose
from compact_span_raw_tails_replay import compare as raw_tails


def compare(n):
    _,price,joint=choose(n)
    T,C,R=price
    if joint:
        tail=joint[4]
    else:
        _,old,plan=raw_tails(n)
        assert old==price
        tail=0 if plan is None else plan[1]
    moved=share(n,R,tail)
    assert R+moved<=n-moved
    return T,C,n,R,n-moved,R+moved,tail,moved


def share(n,right,raw):
    assert 0<=right<=n and 0<=raw<=n
    return min(raw,(n-right)//2)


def verify():
    q,b,t,length=5,3,2,31
    M=1<<q
    Q=(1<<b)+1
    rng=Random(87655)
    data=[rng.randrange(1<<b) for _ in range(M)]
    tail=[rng.getrandbits(1) for _ in range(length)]
    zero=list(data)
    zero[0]=0
    spectrum=core.walsh(zero,Q)
    _,words,E,z,F=code(q,2,False)
    right,open_query=new_encoder(spectrum,b,q,F)
    n=b*M+length
    R=len(right)
    moved=share(n,R,length)
    assert 0<moved<length
    right.extend(tail[:moved])
    left=[value for word in data for value in core.bits(word,b)]+tail[moved:]
    assert len(left)==n-moved and len(right)==R+moved<=len(left)

    def response_left(x):
        values={}
        for f in E:
            j=x^f
            values[f]=core.integer(left,j*b,b) if j else 0
        return values,core.integer(left,0,b),left[b*M:]

    def response_right(y):
        mapped=tuple(word&y for word in words)
        ids=[]
        wire=right[R:]
        if len(set(mapped))==len(words):
            ids=[f for f in range(M) if all(parity(f,w)==parity(z,a)
                                           for a,w in enumerate(mapped))]
            assert not set(F).intersection(ids)
            probe=open_query()
            fields=[probe(i)[0] for i in ids]
            for k in range(0,len(ids),1<<(b-1)):
                wire.extend(packet(fields[k:k+(1<<(b-1))],b))
        return ids,wire

    left_replies=tuple(response_left(x) for x in range(M))
    right_replies=tuple(response_right(y) for y in range(M))
    checks=deficient=tail_hits=fields=0
    for i in range(n):
        head=i<b*M
        index=i//b if head else 0
        local=i%b
        expected=(core.bits(data[index],b)[local] if head else tail[i-b*M])
        marginals=Counter()
        for x,(raw,stripe,left_tail) in enumerate(left_replies):
            y=x^index
            marginals[y]+=1
            ids,wire=right_replies[y]
            if not head:
                output=(wire[:moved]+left_tail)[i-b*M]
                tail_hits+=1
            elif not index:
                output=core.bits(stripe,b)[local]
            elif not ids:
                assert y in raw
                output=core.bits(raw[y],b)[local]
                deficient+=1
            else:
                digits=[]
                p=moved
                for k in range(0,len(ids),1<<(b-1)):
                    size=min(len(ids)-k,1<<(b-1))
                    bits=b*size+1
                    digits.extend(decode(wire[p:p+bits],b,size))
                    p+=bits
                assert p==len(wire)
                value=sum(sign(index,f)*v for f,v in zip(ids,digits,strict=True))*pow(len(ids),-1,Q)
                value-=sum(sign(z,a)*raw[y&(M-1-w)] for a,w in enumerate(words[1:],1))
                output=core.bits(value%Q,b)[local]
                fields+=len(digits)
            assert output==expected
            checks+=1
        assert marginals==Counter(range(M))
    return checks,deficient,tail_hits,fields,moved,len(left),len(right)


if __name__=='__main__':
    print('raw-tail split physical, deficient, tail, fields, moved and states',*verify(),flush=True)
    charts=((15,25),(16,25),(10,26),(12,26),(16,26),(12,27),(16,27),(10,29),(12,30))
    lengths=sorted({(b<<q)+s for b,q in charts for s in (0,1,65535,1<<20,1<<23)})
    strict=0
    largest=0
    for n in lengths:
        price=compare(n)
        print('raw-tail split complete',n,*price,flush=True)
        strict+=bool(price[-1])
        largest=max(largest,price[-1])
    assert strict
    print('raw-tail split sample, strict max state and largest saving',len(lengths),strict,largest,flush=True)
