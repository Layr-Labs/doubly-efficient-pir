from fractions import Fraction
from random import Random
from pathlib import Path
import json


def bits(x,w):
    return [(x>>j)&1 for j in range(w)]


def integer(state,start,width):
    assert 0<=start<=len(state)-width
    return sum(state[start+j]<<j for j in range(width))


def common_prefix(left, right, width):
    return width-(left^right).bit_length()


def codec(values,b):
    l=b//2
    B=1<<b
    positions=[j for j,value in enumerate(values) if value==B]
    k=len(positions)
    state=[int(k>0)]
    if k:
        gamma_width=k.bit_length()
        state += [0]*(gamma_width-1)+bits(k,gamma_width)[::-1]
        width=l if k<5 else 2*l-1
        records=[None]*k

        def pack(lo,hi):
            if hi-lo<=1:
                return
            mid=(lo+hi)//2
            key=positions[mid]
            block=bits(key,l)
            if k>=5:
                common=max((common_prefix(positions[a],key,l)
                            for a in (lo,hi) if 0<=a<k),default=0)
                block += [1]*common+[0]*(l-1-common)
            records[mid]=block
            pack(lo,mid)
            pack(mid,hi)

        pack(-1,k)
        for record in records:
            assert len(record)==width
            state.extend(record)
    for value in values:
        assert 0<=value<=B
        if value!=B:
            state+=bits(value,b)
    size=len(values)*b+1
    assert len(state)<=size
    state += [0]*(size-len(state))

    def open_query():
        header_probes=0

        def header_probe(address):
            nonlocal header_probes
            assert 0<=address<len(state)
            header_probes+=1
            return state[address]

        count=0
        base=1
        if header_probe(0):
            while not header_probe(base):
                base+=1
            gamma_zeros=base-1
            base+=1
            count=1
            for offset in range(gamma_zeros):
                count=2*count+header_probe(base+offset)
            base+=gamma_zeros
        assert header_probes<=2*l

        def at(j):
            cost=0

            def probe(address):
                nonlocal cost
                assert 0<=address<len(state)
                cost+=1
                return state[address]

            def payload(address):
                return sum(probe(address+bit)<<bit for bit in range(b))

            if not count:
                return payload(base+b*j),cost

            width=l if count<5 else 2*l-1
            lo,hi=-1,count
            tracked=None
            s=r=0

            while hi-lo>1:
                mid=(lo+hi)//2
                address=base+width*mid

                def key_bit(offset):
                    return probe(address+l-1-offset)

                def threshold(h):
                    return int(h==0) if h in (0,l) else probe(address+l+h-1)

                def compare(start):
                    for offset in range(start,l):
                        x=key_bit(offset)
                        y=(j>>(l-1-offset))&1
                        if x!=y:
                            return x-y,offset
                    return 0,l

                closer=None
                both=lo>=0 and hi<count
                if count>=5 and both:
                    closer=hi if key_bit(r) else lo
                if count<5 or tracked is None:
                    sign,s=compare(0)
                    tracked=mid
                else:
                    if both and closer!=tracked:
                        relation=(r>s)-(r<s)
                    elif not threshold(s):
                        relation=-1
                    else:
                        relation=threshold(s+1)

                    if relation<0:
                        sign=1 if tracked==lo else -1
                    elif relation>0:
                        sign=-1 if tracked==lo else 1
                        tracked=mid
                    else:
                        sign,s=compare(s)
                        tracked=mid

                if not sign:
                    return B,cost
                if sign<0:
                    lo=mid
                    retained=hi
                else:
                    hi=mid
                    retained=lo
                if count>=5 and lo>=0 and hi<count:
                    if not both or retained==closer:
                        while threshold(r+1):
                            r+=1
            return payload(base+count*width+b*(j-hi)),cost

        return header_probes,at

    return state,open_query


def sign(a,b):
    return 1-2*((a&b).bit_count()&1)


def walsh(data,Q):
    copy=data[:]
    h=1
    while h<len(copy):
        for start in range(0,len(copy),2*h):
            for j in range(start,start+h):
                a,b=copy[j],copy[j+h]
                copy[j]=(a+b)%Q
                copy[j+h]=(a-b)%Q
        h*=2
    return copy


def generator(q):
    d=0
    while 4**(d+1)*3**q<=4**q:
        d+=1
    words=[0]*(1<<d)
    for j in range(q):
        partial=[0]+[1<<(j-word.bit_count()) for word in words[1:]]
        scores=walsh(partial,1<<(q+d+3))
        modulus=1<<(q+d+3)
        scores=[x if x<modulus//2 else x-modulus for x in scores]
        c=min(range(1<<d),key=lambda v:(scores[v],v))
        if q<=16:
            old=min(range(1<<d),key=lambda v:(sum(1<<(j+1-((v&a).bit_count()&1)-words[a].bit_count())
                                               for a in range(1,1<<d)),v))
            assert c==old
        for h in range(1,1<<d):
            words[h]|=((c&h).bit_count()&1)<<j
    assert len(set(words))==1<<d
    E=set()
    repeated=0
    N=1<<q
    for a in words[1:]:
        u=N-1-a
        repeated+=1<<u.bit_count()
        j=u
        while True:
            E.add(j)
            if not j:
                break
            j=(j-1)&u
    assert repeated*2**q<=(2**d-1)*3**q
    return tuple(words),E


def constants():
    F=Fraction
    obj=json.loads(Path(__file__).with_name('bounds.json').read_text())
    power=obj['resources'][0]['bound']['args'][0]['power']
    alpha=F(int(power['numerator']),int(power['denominator']))
    lower=F(7633673516312465891798123406120530793166580938040326904271028005,
            9632623500983970158439143346154712425924639678645437237313009297)
    def series(k):
        z=F(k-1,k+1)
        l=2*sum(z**(2*i+1)/(2*i+1) for i in range(260))
        return l,l+2*z**521/(521*(1-z*z))
    l2,u2=series(2)
    l3,u3=series(3)
    assert lower<l3/(2*u2)<u3/(2*l2)<alpha<F(9,10)
    assert alpha.numerator*lower.denominator-alpha.denominator*lower.numerator==1
    assert alpha.denominator+lower.denominator>10**64-1
    print('directed logarithm and neighboring fractions passed')


def check():
    rng=Random(441780)
    world=queries=packed_with=packed_without=0
    for n in (2,3,9,18,41,66,128,700,963,35017):
        l=n.bit_length()
        b=2*l
        m=(n-1)//b
        Q=(1<<b)+1
        for example in range(3):
            D=[rng.randrange(1<<b) for _ in range(m)] if example else [i&1 for i in range(m)]
            tail=[rng.randrange(2) for _ in range(n-b*m)]
            left=[bit for digit in D for bit in bits(digit,b)]+tail
            assert len(left)==n
            chunks=[]
            all_residues=[]
            start=0
            for q in reversed(range(m.bit_length())):
                if not m>>q&1:
                    continue
                values=D[start:start+(1<<q)]
                C,E=generator(q)
                chunks.append((start,q,values,C,E))
                all_residues.extend(walsh(values,Q))
                start+=len(values)
            assert start==m
            if not m:
                assert left==tail
                queries+=len(tail)
                world+=1
                continue
            state,open_query=codec(all_residues,b)
            header,read=open_query()
            packed_with+=state[0]
            packed_without+=1-state[0]
            assert len(state)==b*m+1<=n
            for j,r in enumerate(all_residues):
                r0,probes=read(j)
                assert r0==r and probes<=9*l+5
            root_q=chunks[0][1]
            for start,q,words,C,E in chunks:
                N=1<<q
                cases=range(N) if N<=32 else rng.sample(range(N),24)
                for i in cases:
                    masks=range(1<<root_q) if root_q<=5 else rng.sample(range(1<<root_q),12)
                    for x in masks:
                        y=x^i
                        assert 0<=y<1<<root_q and (y^i)==x
                        z=y&(N-1)
                        xlow=x&(N-1)
                        if len({a&z for a in C})<len(C):
                            assert z in E
                            result=integer(left,b*(start+(xlow^z)),b)
                        else:
                            S=[freq for freq in range(N) if all(sign(freq,z&a)==1 for a in C)]
                            assert len(S)*len(C)==N
                            header_cost,query_read=open_query()
                            answers=[query_read(start+f) for f in S]
                            assert header_cost+sum(c for _,c in answers)<=2*l+(9*l+5)*len(S)
                            val=sum(sign(i,f)*v for f,(v,_) in zip(S,answers,strict=True))
                            result=val*pow(len(S),-1,Q)
                            for a in C[1:]:
                                offset=z&(N-1-a)
                                assert offset in E
                                result-=integer(left,b*(start+(xlow^offset)),b)
                            result%=Q
                        assert result==words[i]
                        queries+=1
            world+=1
    for l in range(2,9):
        B=1<<(2*l)
        for m in range(1,min(1<<l,10)):
            cases=range(1<<m)
            for S in cases:
                values=[B if S>>i&1 else (3*i+2)%B for i in range(m)]
                state,open_query=codec(values,2*l)
                header,read=open_query()
                assert len(state)==2*l*m+1
                assert all(value==x and cost<=9*l+5 for j,x in enumerate(values)
                           for value,cost in [read(j)])
                queries+=m
    extra=batch_checks=0
    saved_headers=0
    for l in (8,12,16,20):
        B=1<<(2*l)
        m=min((1<<l)-1,1201)
        for k in (1,2,3,4,5,7,8,9,31,88,m//2,m):
            for S in (set(range(k)),set(range(m-k,m)),set(rng.sample(range(m),k))):
                values=[B if j in S else j for j in range(m)]
                state,open_query=codec(values,2*l)
                header,read=open_query()
                assert len(state)==2*l*m+1
                for j,value in enumerate(values):
                    got,cost=read(j)
                    assert got==value and cost<=9*l+5
                    extra+=1
                I=tuple(sorted(rng.sample(range(m),64)))
                results=[read(j) for j in I]
                assert [x for x,_ in results]==[values[j] for j in I]
                used=header+sum(c for _,c in results)
                previous=sum(c+header for _,c in results)
                assert used<=2*l+(9*l+5)*len(I) and used<previous
                saved_headers+=previous-used
                batch_checks+=1
    print('shared header batches and avoided repeated probes',batch_checks,saved_headers)
    print('extended addressed sentinel cases',extra)
    print('protocol databases',world,'actual sentinel branches',packed_with,packed_without)
    print('addressed recovery and codec cases',queries)


if __name__=='__main__':
    constants()
    check()
