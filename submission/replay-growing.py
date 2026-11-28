"""Derive every growing phase bill from its encoding and layout."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb
from functools import cache
from pathlib import Path
import re


def part(total,n):
    if n==0:
        if total==0:yield ()
        return
    for x in range(1,total+1):
        for r in part(total-x,n-1):
            if not r or x<=r[0]:
                yield (x,)+r

@cache
def candidates(U,a):
    ans=[]
    for j in range(1,a+1):
        for t in part(a,j):
            sizes=[U*x//a for x in t]
            residue=U-sum(sizes)
            order=sorted(range(j),key=lambda b:(-(U*t[b]%a),b))
            for b in order[:residue]:
                sizes[b]+=1
            D=1
            for b,k in zip(sizes,t):
                D*=comb(b,k)
            ans.append((t,tuple(sizes),D))
    return ans

def max_prod(t,sizes,m):
    degree=[m*k//sum(t) for k in t]
    assert all(k<=z<=v for k,z,v in zip(t,degree,sizes,strict=True))
    for _ in range(m-sum(degree)):
        best=-1
        for j,v in enumerate(degree):
            if v>=sizes[j]:continue
            if best<0 or t[j]*(degree[best]+1)>t[best]*(v+1):
                best=j
        degree[best]+=1
    product=1
    for v,k in zip(degree,t):
        product*=comb(v,k)
    return product
def codec(a,s,M,P,N):
    K=1<<(a+s); e=K*N//P; V=M-a+1
    z=P*sum(comb(K,j)*V**j for j in range(e+1))
    return (z+(z%2==0)-1).bit_length(),e,z

@cache
def choices(w,a,M,pool=False):
    U=2**w-1+int(pool)
    return tuple((t,b,P,max_prod(t,b,M)) for t,b,P in candidates(U,a))

@cache
def stratified(w,a,M,s):
    q,pool,t,b=min((codec(a,s,M,P,N)[2],u,t,b)
         for u in (False,True) for t,b,P,N in choices(w,a,M,u))
    return q+(q%2==0),t,b,pool

G6=(9,6,35,28,9,40)
@cache
def occupied_bound(w,gate):
    if gate is None:
        return 1<<(w-1)
    assert w==14 and 0<=gate<=64
    vals=[0]*64
    for h in range(1,64):
        vals[h]=vals[h&(h-1)]^G6[(h&-h).bit_length()-1]
    return 8129-min(sum((v^b)<gate for v in vals) for b in range(64))

def published_columns(first):
    pattern=r'\('+str(first[0])+','+str(first[1])+','+str(first[2])+r',[\d,\s]+\)'
    compact=vacancy.replace(' ', '')
    return tuple(map(int,re.findall(r'\d+',re.search(pattern,compact)[0])))

base=Path(__file__).resolve().parent
vacancy=(base/'sheared-vacancies.md').read_text()
L=published_columns((19,22,23))
G=published_columns((9,6,35))
assert len(L)==len(G)==25
assert str(3989805) in vacancy
CHECKS={2:(1,1,2,2,3,3),3:(1,2,3,4,5,6)}

def syndrome(word,check):
    out=0
    for i,c in enumerate(check):
        if word>>i&1:
            out^=c
    return out

@cache
def ratio(rank,prefix=0):
    D=3**25
    words=tuple(w for w in range(64) if not syndrome(w,CHECKS[rank]))
    base=sum(1<<(6-w.bit_count()) for w in words)
    numerator=0
    minimum=25
    for combined in range(1,1<<(6+prefix)):
        eta=combined&63
        gamma=combined>>6
        m=sum(((eta&c).bit_count()+(gamma&(g>>(6-prefix))).bit_count())&1
              for c,g in zip(L,G))
        assert m or eta  # a vanishing high condition can still use low positions
        minimum=min(m,minimum)
        low=sum(1<<(6-w.bit_count()) for w in words if w&eta==eta)
        numerator+=low*3**(25-m)
    return F(numerator,base*D)

@cache
def adjusted(rank,holes,gate=0):
    price=1-F(holes,64)*(1-ratio(rank))
    if gate==64:
        return price-F(1,64)*(1-ratio(rank))
    for b in range(1,7):
        if gate>>(6-b)&1:
            price-=F(1,1<<(6+b))*(1-ratio(rank,b))
    return price


@cache
def generic_ratio(width,rank,high,prefix):
    cols=CHECKS[rank] if width==6 else ((0,0,0) if rank==0 else (1,1,1))
    words=tuple(w for w in range(1<<width) if not syndrome(w,cols))
    weights={a:sum(1<<(width-w.bit_count()) for w in words if w&a==a)
             for a in range(1<<width)}
    mass=0
    for combined in range(1,1<<(width+prefix)):
        a=combined&((1<<width)-1)
        b=combined>>width
        if not weights[a]:
            continue
        n=sum(((a&left).bit_count()+(b&(right>>(6-prefix))).bit_count())&1
              for left,right in zip(L[:high],G[:high],strict=True))
        if not n and not a:
            return None
        mass+=weights[a]*3**(high-n)
    return F(mass,weights[0]*3**high)

@cache
def generic_adjusted(width,rank,j,holes,gate):
    high=min(25,38-j-width)
    if high<7:
        return None
    zero=generic_ratio(width,rank,high,0)
    price=1-F(holes,1<<width)*(1-zero)
    if gate==64:
        return price-F(1,1<<width)*(1-zero)
    for b in range(1,7):
        if gate>>(6-b)&1:
            value=generic_ratio(width,rank,high,b)
            if value is None:
                return None
            price-=F(1,1<<(width+b))*(1-value)
    return price

seed=3989805
gate=tuple(g<<1|((seed>>i)&1) for i,g in enumerate(G))
assert len(set(sum(((a&c).bit_count()&1)<<j for j,c in enumerate(gate))
               for a in range(128)))==128

@cache
def extra(width,rank,hi):
    cols=CHECKS[rank] if width==6 else (1,1,1)
    words=tuple(u for u in range(1<<width) if not syndrome(u,cols))
    weights={u:sum(1<<(width-v.bit_count()) for v in words if v&u==u)
             for u in range(1<<width)}
    result=F(0)
    for a,num in weights.items():
        if not num:
            continue
        for b in range(1,128,2):
            n=sum(((a&l).bit_count()+(b&g).bit_count())&1
                  for l,g in zip(L[:hi],gate[:hi],strict=True))
            if not n and not a:
                return None
            result+=F(num,3**n)
    return generic_ratio(width,rank,hi,6)+result/weights[0]

@cache
def extended_adjusted(width,rank,j,holes,k):
    if k%2==0:
        return generic_adjusted(width,rank,j,holes,k//2)
    baseline=generic_adjusted(width,rank,j,holes,k//2)
    if baseline is None:
        return None
    high=min(25,38-j-width)
    value=extra(width,rank,high)
    if value is None:
        return None
    return baseline-F(1,1<<(width+7))*(1-value)

C=(base/'phase-certificates.md').read_text()
S=(base/'state-certificates.md').read_text()
alpha=F(1000,11)
left_cap=F(3215,1048576)
right_cap=F(158563,14505984)
aggregate_cap=F(79715,7252992)
growing_aggregate=F(79715,7252992)
maxima=[F(0)]*3
TC,CC=38245000,37621499
def tab(body,header):
    return [tuple(t.strip() for t in x[1:-1].split('|'))
            for x in body.split(header,1)[1].split('\n\n',1)[0].splitlines()[2:]
            if x.startswith('|')]
@cache
def powfloor(x,k):
    scale=10**k
    lo,hi=0,13*scale
    d=x.denominator**527
    source=x.numerator**527*scale**665
    assert hi**665*d>source
    while hi-lo>1:
        m=(lo+hi)//2
        if m**665*d<=source:lo=m
        else:hi=m
    return lo
@cache
def packed(modulus, size):
    return F((modulus**size-1).bit_length(),size)
def rate(w):
    return packed(2**w+1,16384)
def right_pack(J,e,modulus,size):
    assert 527*38>665*(J+e+size.bit_length()-2)
    return packed(modulus,size)
def growing_right(J,e,modulus):
    return right_pack(J,e,modulus,2**min(17,31-J-e))
def growing_left(J,e,modulus,size,plain,fraction=F(1)):
    scale=F(2)**e*F(2,3)**J
    return min(plain,fraction*packed(modulus,size)+F(2,3**19)/scale)
def ceiling(A,B,t,D):
    square=10**14*(A*t+B)**2
    low,high=0,50000000
    assert square<=high*high*D*D*t
    while high-low>1:
        k=(high+low)//2
        if square<=k*k*D*D*t: high=k
        else: low=k
    return high
assert 384**138*10000000**665<37622360**665 and 3**665>2**1054
assert 767**138*(21*10000000)**665<(40*37622360)**665
registry={}
rank_columns={}
for w,r,cols,z in tab(C,'| Width | Rank | Dual check columns | $Z$ |'):
    w,r,z=map(int,(w,r,z))
    cols=tuple(map(int,cols.split(',')))
    assert len(cols)==w and (w,r) not in registry
    dual={tuple((a&c).bit_count()&1 for c in cols) for a in range(1<<r)}
    assert len(dual)==1<<r
    assert sum(3**(w-sum(v)) for v in dual)==z
    registry[w,r]=z
    rank_columns[w,r]=cols
assert all(rank_columns[6,r]==cols for r,cols in CHECKS.items() if (6,r) in rank_columns)
assert rank_columns[3,1]==(1,1,1)
stripe=(base/'stripe.md').read_text()
pattern=r'\(19,86,23,21,40,1,72,30,119,120,17,51,115,116,\s*58,117,65,125,127,75,35,103,122,112,46,45,53,55\);'
number=re.search(pattern,stripe)
assert number
cols=tuple(map(int,re.findall(r'\d+',number[0])))
assert len(cols)==28
columns=tuple(1<<j for j in range(7))+cols
weights=[sum((c&h).bit_count()&1 for c in columns) for h in range(1,128)]
assert min(weights)>=1 and len(columns)==35
gamma0=sum(3**(35-w) for w in weights)
assert gamma0==361215310437 and str(gamma0) in stripe
def shear_params(kind,w):
    m,*k=map(int,kind[1:].split('_'))
    k=k[0] if k else 0
    assert m or k
    cap=128 if kind.startswith('x') else 64
    assert 0<=m<=6 and 0<=k<=cap
    return m,k,F(cap*m+k,(1<<w)*cap)

def stripe_params(kind):
    banks,*gate=map(int,kind[1:-1].split('_'))
    return banks,gate[0] if gate else 0
gate_cols=tuple(map(int,re.search(r'\(9,6,35,28,9,40,44,[\d,\s]+\)\.',stripe)[0][1:-2].replace('\n','').split(',')))
assert len(gate_cols)==28 and gate_cols[:6]==G6
moments=[]
for b in range(7):
    joint=columns[:7]+tuple(l|((g>>(6-b))<<7) for l,g in zip(cols,gate_cols,strict=True))
    ww=[sum((eta&c).bit_count()%2 for c in joint) for eta in range(1,2**(7+b))]
    assert min(ww)>0
    moments.append(sum(3**(35-w) for w in ww))
assert all(str(k) in stripe for k in moments)
assert min(sum((eta&c).bit_count()%2 for c in gate_cols) for eta in range(1,64))>0
assert F(64,63)**2*4*F(4,3)**2*F(3,4)**38<1
def stripe_price(gate):
    ps=[0]+([b for b in range(1,7) if gate>>(6-b)&1] if gate<64 else [0])
    return 1-sum(F(3**35-moments[b],2**(7+b)*3**35) for b in ps)
bills={}
phase=defaultdict(list)
striped_seen=0
published_rates={(int(v),int(row),int(t0)):(F(left),F(right))
                 for v,row,t0,left,right in tab(S,'| Width | Row | Phase start | Left excess per real bit | Right excess per real bit |')}
guars=[]
peakT=peakC=0
owned=defaultdict(int)
shifts=defaultdict(int)
max_width=0
minimum_packet=256
for v,row,a,b,t0,t1,heads,pad,mode,drop,probes,comm,slack in tab(C,
    '| Width | Row | Remainder start | Remainder end | Phase start | Phase end | Heads | Padded | Dimensions | $10^7D$ | Probe ceilings | Reply ceilings | State slack |'):
    v,row,t0,t1,drop=map(int,(v,row,t0,t1,drop))
    a,b,slack=map(F,(a,b,slack))
    assert 0<=a<b<=1 and 2**18<=t0<t1<=2**20
    phase[v,row].append((a,b,t0,t1))
    assert pad in ('yes','no')
    shapes=[]
    pieces=[]
    left=right=F(0)
    AA=BB=RR=LA=F(0)
    left_prices={}
    fields=[]
    for token,ds in zip(heads.split(),mode.split(),strict=True):
        head=re.fullmatch(r'(\d+)/(\d+)(sc2?|[rcmpk]|[sx][0-6](?:_\d+)?|v\d+|z\d+(?:_\d+)?k)',token)
        j,w=map(int,head.groups()[:2])
        kind=head[3]
        shapes.append((j,w,kind))
        dims=ds.split('/')
        owned[kind[0]]+=1
        if kind in ('p','k') or kind.startswith(('z','v')):
            compact=kind=='k' or kind.startswith('z')
            assert len(dims)==5 and dims[0]==('k' if compact else kind[0]) and w>=8
            e,f,g,sigma=map(int,dims[1:])
            assert 0<=sigma<=4
            A=B=F(w)
            U=2**w-1
            m=int(kind[1:]) if kind.startswith("v") else w-1 if compact else 7
            index_bits=(m+(m%2==0)-1).bit_length()
            group_size=2**(w-1)
            assert 3<=m and m<=2**index_bits-1 and group_size<U
            assert 2**m*comb(group_size,m)<comb(U,m)
            K=2**(m+sigma)
            gate_info=stripe_params(kind)[1] if kind.startswith('z') else None
            occupied=occupied_bound(w, gate_info)
            modulus,cuts,capacity,expanded=stratified(w,m,occupied,sigma)
            assert modulus%2==1 and sum(cuts)==m and sum(capacity)==U+expanded
            bd=(modulus-1).bit_length()
            fields.append((w,m,occupied,bd,cuts,capacity,expanded))
            assert bd<=544
            max_width=max(max_width,bd)
            shifts[sigma]+=1
            if compact: assert w in (12,13,14)
            J=j+w-1+m+sigma
            packet=2**min(10,31-J-g)
            assert isinstance(packet,int) and packet>=2
            minimum_packet=min(minimum_packet,packet)
            Lindex=Rindex=F(index_bits)
            Lprobe=Rprobe=index_bits
            left+=Lindex/2**(j+w-1)+F(bd,2**J)
            right+=Rindex/2**(j+w-1)+F(bd,2**J)
            idx=j+w-1
            idx_mod=m+(m%2==0)
            left_prices[idx]=growing_left(idx,f,idx_mod,32768,index_bits)
            left_prices[J]=growing_left(J,g,modulus,8192,bd)
            others=((idx,f,Lprobe,Rprobe,growing_right(idx,f,idx_mod),F(1)),(J,g,bd,bd,right_pack(J,g,modulus,packet),F(1)))
            if kind.startswith('z'):
                banks,gate=stripe_params(kind)
                assert 0<=banks<=65536 and 0<=gate<=64 and (j,w,e)==(1,14,1)
                right-=F(7*banks,2**23)
                A*=stripe_price(gate)
                B+=F(126*w*banks,2**23)
                striped_seen+=1
            left_prices[j]=growing_left(j,e,2**w-1,131072,A,A/w)
            pieces.extend(((j,e,A,B,growing_right(j,e,2**w-1),F(1)),*others))
        elif kind=='m':
            assert dims[0]==kind and len(dims)==3
            e,f=map(int,dims[1:])
            h=w-1
            left+=F(w,2**(j+h))
            right+=F(w,2**(j+h))
            left_prices[j+h]=growing_left(j+h,f,2**h+1,16384,w)
            left_prices[j]=growing_left(j,e,2**w-1,131072,w)
            pieces.extend(((j,e,w,w,growing_right(j,e,2**w-1),F(1)),(j+h,f,w,w,growing_right(j+h,f,2**h+1),F(1))))
        else:
            r,e=map(int,dims)
            assert 7+e>=max(1,w-r) and j+e<=15
            if kind in ('c','sc','sc2'):
                assert r==0
                right+=F(1,2**j)
                weight=guard=F(1)
                if kind in ('sc','sc2'):
                    assert (j,w)==(10,3) and 38-j-w>=25
                    gate=32 if kind=='sc' else 16
                    weight=generic_adjusted(w,0,j,0,gate)
                    gamma={32:F(1309,129140163),16:F(77495,387420489)}[gate]
                    assert weight==1-F(gate,512)*(1-gamma)
                    guard=weight/(1-F(gate,512))
                pieces.append((j,e,w*weight,w+1,growing_right(j,e,2**w+1),guard))
            else:
                right+=F(w+1,2**(j+w))
                z=F(registry[w,r],3**w)
                z_raw=z
                if kind.startswith(('s','x')):
                    m,k,rho=shear_params(kind,w)
                    assert (w==6 and r in (2,3) and j<=7) or (w,r,j,m)==(3,1,6,0)
                    assert registry[w,r]=={(6,2):756,(6,3):864,(3,1):28}[w,r]
                    assert 38-j-w>=len(L)
                    if kind.startswith("x"):
                        z_raw=z*extended_adjusted(w,r,j,m,k)
                        assert z_raw is not None
                    elif w==6:
                        z_raw=z*adjusted(r,m,k)
                    else:
                        z_raw=z*generic_adjusted(w,r,j,m,k)
                    z=z_raw/(1-rho)
                pieces.append((j,e,w*z_raw,w+F(w,2**r)+F(1,2**w),growing_right(j,e,2**w+1),z))
    for J,e,A,B,reply,z in pieces:
        assert 38>J and 7+e>=1
        guard=z*z*F(4)**e*F(4,3)**(2*J)*F(3,4)**38
        assert guard<1
        guars.append(guard)
        AA+=A*F(2)**e*F(2,3)**J
        LA+=left_prices.pop(J,A)*F(2)**e*F(2,3)**J
        BB+=B*F(2)**(-J-e)
        RR+=reply*F(2)**(-J-e)
    f=sum(F(w,2**j) for j,w,_ in shapes)-v
    assert 0<=f<=1
    if v==6:assert min(j for j,w,k in shapes)>=1
    if any(k.startswith(('s','x')) for j,w,k in shapes):
        assert pad=='yes' and shapes[-1][2].startswith(('s','x')) and sum(k.startswith(('s','x')) for j,w,k in shapes)==1
    if pad=='yes':
        j,w,kind=shapes[-1]
        if kind.startswith('z'):
            banks,gate=stripe_params(kind)
            eligible=f-F(7,128)*(1+F(gate,64))
        elif kind in ('sc','sc2'):eligible=f-F(w,2**j)/(16 if kind=='sc' else 32)
        elif kind.startswith(('s','x')):eligible=f-F(w,2**j)*shear_params(kind,w)[2]
        else:eligible=f
        assert eligible>=b and f-F(w,2**j)<=a
        if kind.startswith('z'):
            assert (v,len(shapes))==(6,1)
            assert f-a>=F(7*banks,2**23)
        calc=powfloor(v+a,7)
        real=v+a
        right+=f-a
    else:
        assert f<=a and not any(k.startswith('z') for j,w,k in shapes)
        calc=powfloor(v+b,7)-powfloor(b-f,7)-1
        real=v+f
    assert left>=0 and right>=0
    slack0=real/alpha-left-right
    assert 0<drop<=calc and slack0>=0
    published=published_rates.pop((v,row,t0))
    assert slack0==slack
    assert (left/real,right/real)==published
    slack=slack0
    prices=[left/real,right/real,(left+right)/real]
    for i,price in enumerate(prices):
        maxima[i]=max(maxima[i],price)
    assert prices[0]<=left_cap and prices[1]<=right_cap and prices[2]<=aggregate_cap
    assert not left_prices
    TT,QQ=[],[]
    for t in (F(t0,2**20),F(t1,2**20)):
        D=F(drop,10**7)
        TT.append(ceiling(AA,BB,t,D))
        QQ.append(ceiling(LA,RR,t,D))
    assert max(TT)<=TC and max(QQ)<=CC
    assert all(q<=t for q,t in zip(QQ,TT,strict=True))
    assert tuple(map(int,probes.split(',')))==tuple(TT)
    assert tuple(map(int,comm.split(',')))==tuple(QQ)
    bills[v,row,t0]=(drop,TT,QQ)
    if __name__=='__main__' and ((v,row,t0)==(6,1,262144) or any(k.startswith('z') for j,w,k in shapes)):
        print('witness',v,row,t0,'dictionary',fields,'drop',drop,
              'coefficients',str(AA),str(BB),str(LA),str(RR),
              'rates',str(left/real),str(right/real),str((left+right)/real),
              'endpoints',TT,QQ,'slack',str(slack))
    peakT=max(peakT,*TT)
    peakC=max(peakC,*QQ)
count=0
for v in range(6,12):
    border=F(0)
    for row in range(1,sum(w==v for w,_ in phase)+1):
        slices=phase[v,row]
        a,b,_,_=slices[0]
        assert a==border
        t=2**18
        for x,y,t0,t1 in slices:
            assert (x,y,t0)==(a,b,t)
            t=t1
            count+=1
        assert t==2**20
        border=b
    assert border==1
assert set(v for v,_ in phase)==set(range(6,12))
assert striped_seen>=1 and not published_rates
assert maxima==[left_cap,F(158563,14505984),growing_aggregate]
assert max_width<=544 and minimum_packet>=32
assert peakT<=TC and peakC<=CC

if __name__=='__main__':
    print('growing state maxima',*(str(x) for x in maxima))
    print('growing peaks',peakT,peakC)
    print('exception shift counts',dict(shifts),'maximum residue bits',max_width,'minimum dictionary packet',minimum_packet)
    print('stripe exact moment uses',len(weights),'functionals')
    print('growing remainder rows',len(phase),'joint phase rows',count,'both endpoints',2*count,
          'state rows',count,'raw injector comparisons',len(guars),'max',max(guars), 'kinds',dict(owned))
