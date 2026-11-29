from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from itertools import product
from random import Random

WIDTH = 12


def rank(columns):
    pivots = {}
    for col in columns:
        while col and col.bit_length() in pivots:
            col ^= pivots[col.bit_length()]
        if col:
            pivots[col.bit_length()] = col
    return len(pivots)


def default_rank(q):
    d=0
    while 4**(d+1)*3**q <= 4**q:
        d+=1
    return d


def verify_bounds_fraction():
    def log_bounds(x):
        z=Fraction(x-1,x+1)
        lower=2*sum(z**(2*j+1)/(2*j+1) for j in range(260))
        return lower,lower+2*z**521/(521*(1-z*z))

    low2,up2=log_bounds(2)
    low3,up3=log_bounds(3)
    below=Fraction(7633673516312465891798123406120530793166580938040326904271028005,
                   9632623500983970158439143346154712425924639678645437237313009297)
    alpha=Fraction(1692802933680684038723686761240097303856134035664445156711831788,
                   2136079475584388374837405183669259626032564806512169789943947407)
    assert below < low3/(2*up2) < up3/(2*low2) < alpha < Fraction(9,10)
    assert alpha.numerator*below.denominator-below.numerator*alpha.denominator==1
    assert alpha.denominator+below.denominator>10**64-1


def verify_default_generators():
    for q in range(1,19):
        d=default_rank(q)
        current=[1]*(1<<d)
        cols=[]
        for j in range(q):
            c=min(range(1<<d), key=lambda c:sum(
                current[a]*(2-((a&c).bit_count()&1)) for a in range(1,1<<d)))
            cols.append(c)
            current=[v*(2-((a&c).bit_count()&1)) for a,v in enumerate(current)]
        assert rank(cols)==d
        assert sum(current[1:])==sum(
            1<<(q-sum((a&c).bit_count()&1 for c in cols)) for a in range(1,1<<d))
        assert sum(current[1:])<=((1<<d)-1)*3**q//(1<<q)


def local_bill(q,b,d,raw,low_rank=None):
    h=min(12,q) if low_rank is None else 11
    k=1<<(q-d)
    touched=min(k,1<<(q-h))
    if low_rank is not None:
        touched=min(touched,k>>(h-low_rank))
    return (b*(raw+k)+(h+1)*touched,
            b*raw+(b+1)*k,
            b*(1<<q)+(h+1)*(1<<(q-h)))


def baseline(n):
    m,r=divmod(n,WIDTH)
    total=[r,r,0]
    for q in range(m.bit_length()):
        if not (m>>q)&1:
            continue
        d=default_rank(q)
        raw=((1<<d)-1)*3**q>>q
        for j,bill in enumerate(local_bill(q,WIDTH,d,raw)):
            total[j]+=bill
    q=max(0,m.bit_length()-1)
    total[1]+=2*q
    return tuple(total),q


def catalog():
    out={}
    for row in Path(__file__).with_name('atlas-columns.txt').read_text().splitlines():
        if not row or not row[0].isdigit():
            continue
        q,d,raw,*cols=map(int,row.split())
        if (not 152<=q<=164 or not 1<=d<=34 or len(cols)!=q
                or any(not 0<=col<1<<d for col in cols) or rank(cols)!=d):
            continue
        low_rank=rank(cols[:11])
        if d-low_rank>q-11:
            continue
        out[q]=(d,raw,cols,low_rank)
    return out


def atlas_offer(n,q,b,d,raw,a):
    words=1<<q
    volume=b*words
    if not (b-1)*words<n<volume+2*words:
        return None
    if raw>8*3**(q//2):
        return None
    head=local_bill(q,b,d,raw,a)
    tail,tail_q=baseline(max(0,n-volume))
    bill=(head[0]+tail[0],
          head[1]+tail[1]-2*tail_q+2*max(q,tail_q),
          head[2]+tail[2])
    if bill[2]>n+(n+999)//1000+100:
        return None
    return bill


def chosen(n,rows):
    old,_=baseline(n)
    best=old
    mode=None
    for q,(d,raw,_,a) in sorted(rows.items()):
        for b in range(12,24):
            offer=atlas_offer(n,q,b,d,raw,a)
            if offer is not None and offer[1]<=old[1] and offer<best:
                mode=q,b
                best=offer
    return old,best,mode


def bits(x,w):
    return [(x>>i)&1 for i in range(w)]


def read(s,i,w):
    return sum(s[i+j]<<j for j in range(w))


def sign(x,y):
    return 1-2*((x&y).bit_count()&1)


def physical_small():
    rng=Random(223)
    tests=0
    for q,d in ((1,0),(2,1),(3,1),(4,2),(5,2),(6,3)):
        N=1<<q
        cols=[rng.randrange(1<<d) for _ in range(q)]
        for i in range(d):
            cols[i]=1<<i
        h=min(3,q)
        b=5
        Q=(1<<b)+1
        data=[rng.randrange(1<<b) for _ in range(N)]
        spectrum=[sum(sign(i,j)*data[j] for j in range(N))%Q for i in range(N)]
        state=[]
        group=1<<h
        for start in range(0,N,group):
            values=spectrum[start:start+group]
            absent=min(set(range(group))-set(values[1:]))
            state+=bits(absent,h)+bits(values[0],b+1)
            for a in values[1:]:
                state+=bits(a-int(a>absent),b)
        offset=h+1+(b<<h)
        assert len(state)==offset*(N>>h)

        def field(i):
            g,j=divmod(i,group)
            start=g*offset
            if not j:
                return read(state,start+h,b+1)
            missing=read(state,start,h)
            a=read(state,start+h+1+j*b,b)
            return a+int(a>=missing)

        assert [field(i) for i in range(N)]==spectrum
        code=[sum(((a&c).bit_count()&1)<<i for i,c in enumerate(cols))
              for a in range(1<<d)]
        E={x for x in range(N) if any(not (x&a) for a in code[1:])}
        for x,y in product(range(N),repeat=2):
            target=x^y
            V={a&y for a in code}
            if len(V)<len(code):
                assert y in E and data[x^y]==data[target]
            else:
                S=[s for s in range(N) if all(sign(s,a)==1 for a in V)]
                touched=defaultdict(int)
                for s in S:
                    touched[s>>h]+=1
                a=rank(col for j,col in enumerate(cols[:h]) if y>>j&1)
                assert all(count==1<<(h-a) for count in touched.values())
                assert len(S)==N>>d
                value=sum(sign(target,s)*field(s) for s in S)*pow(len(S),-1,Q)
                for a in code[1:]:
                    offset_y=y&((N-1)^a)
                    assert offset_y in E
                    value-=data[x^offset_y]
                assert value%Q==data[target]
            tests+=1
    return tests


def verify_rank34_replacements(rows):
    before={q:offer for q,offer in rows.items() if q<=163}
    for q,W in ((162,269950235649707907341912164766635261952),
                (163,401569575359328675848284848124384509952)):
        d,_,cols,A=rows[q]
        assert d==34 and A==6
        before[q]=33,W,cols,A
    changes=0
    for q in (162,163):
        M=1<<q
        for b in range(12,24):
            for delta in (-M//1024,-1,0,1,M//4):
                n=b*M+delta
                _,old,_=chosen(n,before)
                _,new,_=chosen(n,rows)
                assert new[0]<old[0] and new[1]<old[1] and new[2]==old[2]
                changes+=1
        n=WIDTH*M
        _,old,_=chosen(n,before)
        _,new,_=chosen(n,rows)
        print('rank-thirty-four pure cube price',q,old,new)
    print('rank-thirty-four replacement lengths and strict T/C',changes,changes)


def verify_rank34_extension(rows):
    before={q:offer for q,offer in rows.items() if q<=163}
    strict=0
    q=164
    M=1<<q
    for b in range(12,24):
        for delta in (-M//1024,-1,0,1,M//4):
            n=b*M+delta
            _,old,_=chosen(n,before)
            _,new,offer=chosen(n,rows)
            assert new[0]<=old[0] and new[1]<=old[1]
            assert new[2]<=n+(n+999)//1000+100
            strict+=new[0]<old[0] and new[1]<old[1] and offer[0]==q
    assert strict==60
    print('rank-thirty-four extension strict T/C',strict)
    n=12*M
    print('rank-thirty-four length extension witness',q,chosen(n,before)[1],chosen(n,rows)[1])


if __name__=='__main__':
    verify_bounds_fraction()
    verify_default_generators()
    print('directed alpha and 18 default generator checks passed')
    rows=catalog()
    assert list(rows)==list(range(152,165))
    assert physical_small()==5460
    print('addressed physical mask-target pairs',5460)
    improved=0
    selected=set()
    previous={q:v for q,v in rows.items() if q<=160}
    d,m,c,a=previous[157]
    assert a==6 and d==33
    previous[157]=(d,38252473736814622021059936333812727808,c,a)
    extended=communicated=0
    for q in rows:
        for w in range(12,24):
            for delta in (-(1<<q)//1024,-1,0,1,(1<<q)//4):
                n=(w<<q)+delta
                old,new,mode=chosen(n,rows)
                assert new[0]<=old[0] and new[1]<=old[1]
                assert new[2]<=n+(n+999)//1000+100
                improved+=new[0]<old[0]
                _,parent,_=chosen(n,previous)
                assert new[0]<=parent[0]
                extended+=new[0]<parent[0]
                communicated+=new[1]<parent[1]
                if mode:
                    selected.add(mode[0])
    for q in rows:
        n=12<<q
        print('cube',q,*chosen(n,rows))
    assert improved==780 and selected==set(rows) and extended==communicated==300
    print('strict probe ceilings, selected atlas dimensions',improved,*sorted(selected))
    print('strict probe and communication reductions from preceding guarded atlas',extended,communicated)
    verify_rank34_replacements(rows)
    verify_rank34_extension(rows)
