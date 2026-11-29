"""Exact short certificate using only clipped child intervals."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from math import isqrt
from pathlib import Path
import re

root=Path(__file__).resolve().parent
S=10**12
base={'T':F(7649,2000),'D':F(37621499,10**7)}
goal={'T':F(382429,100000),'D':F(376210,100000)}
finite=F(213379,100000)
cuts={
    'T': {
        (6,4,262144):371130,
        (6,4,393216):371130,
        (6,16,262144):135558,
        (6,16,393216):135558,
        (6,17,262144):22935,
        (6,17,393216):22935,
        (7,1,262144):2842667,
        (7,1,543445):2842674,
        (7,2,262144):3367451,
        (7,3,262144):522611,
        (7,4,262144):357211,
        (7,5,262144):400241,
    },
    'D': {
        (6,1,262144):1309353,
        (6,1,393216):1309353,
        (6,2,262144):521019,
        (6,2,393216):521019,
        (6,3,262144):379118,
        (6,3,393216):379118,
        (6,6,262144):853917,
        (6,6,393216):853917,
        (6,7,262144):334448,
        (6,7,393216):334448,
        (6,9,262144):116731,
        (6,9,393216):116731,
        (6,10,262144):41149,
        (6,10,393216):41149,
        (7,2,512026):749303,
        (7,4,511348):358340,
        (7,5,505145):73883,
        (8,1,262144):4193229,
        (9,1,262144):4193163,
        (10,1,262144):4193117,
        (11,1,262144):3603344,
        (11,2,262144):982373,
    },
}

@cache
def power(x):
    assert 0<=x<=12
    if not x:
        return F(0),F(0)
    target=S**665*x.numerator**527
    factor=x.denominator**527
    lo,hi=0,12*S+1
    while hi-lo>1:
        m=(lo+hi)//2
        if m**665*factor<=target:
            lo=m
        else:
            hi=m
    return F(lo,S),F(lo+1,S)

def rounded_up(x):
    return F(-(-x.numerator*S//x.denominator),S)

rows={}
for line in (root/'phase-certificates.md').read_text().splitlines():
    cells=line.strip('|').split('|')
    if not(len(cells)==13 and cells[0].isdigit()):
        continue
    v,r,a,b,s,t,layout,padded,_,drop,T,D,_=cells
    key=tuple(map(int,(v,r,s)))
    v=key[0]
    f=sum(F(int(w),1<<int(j)) for j,w in re.findall(r'(\d+)/(\d+)',layout))-v
    rows[key]=F(a),F(b),f,padded=='yes',max(map(int,T.split(','))),max(map(int,D.split(',')))

head={}
for line in (root/'direct-phase-certificate.txt').read_text().splitlines():
    fields=line.split()
    if not fields or not fields[0].isdigit():
        continue
    v,r,s,t,_=map(int,fields[:5])
    A,B,C,E=map(F,fields[5:9])
    def charge(a,b):
        values=[]
        for end in (s,t):
            z=F(end,1<<20)
            lo=F(isqrt(z.numerator*S*S//z.denominator),S)
            values.append((a*z+b)/lo)
        return rounded_up(max(values))
    head[v,r,s]={'T':charge(A,B),'D':charge(C,E)}
assert set(rows)==set(head)

def ratio(G,B,x,C):
    assert C*B>=G
    return (G+C*power(x)[1])/power(B+x)[0]

children=defaultdict(list)
for (v,r,s),(a,b,_,_,_,_) in rows.items():
    children[v,r,a,b].append(s)

def print_bill(case,z,C,value):
    upper=-(-value.numerator*10**9//value.denominator)
    print(case,str(z),str(C),upper)

for price in ('T','D'):
    B0=base[price]
    aux={(6,4):F(3823,1000)} if price=='T' else {}
    checked=0
    expected={k for k,row in rows.items()
              if F(row[-2 if price=='T' else -1],10**7)>goal[price]}
    assert set(cuts[price])==expected
    assert all(k in expected for k in rows if k[:2] in aux)
    for k in sorted(expected):
        v,r,s=k
        a,b,f,pad,*_=rows[k]
        cap=aux.get((v,r),goal[price])
        G=head[k][price]
        assert not pad
        lo,hi=a-f,b-f
        split=max(lo,F(cuts[price][k],1<<22))
        assert lo<=split<=hi
        print(price,v,r,s,str(G),str(v+f),str(cap),str(lo),str(split),str(hi))
        V=ratio(G,v+f,split,B0)
        assert V<=cap
        print_bill('prefix',split,B0,V)
        checked+=1
        deep=F(6,1<<11)
        if split<min(deep,hi):
            z=min(deep,hi)
            V=ratio(G,v+f,z,B0)
            assert V<=cap
            print_bill('deep',z,B0,V)
            checked+=1
        for depth in range(3,12):
            scale=1<<depth
            for (w,j,aa,bb),starts in sorted(children.items()):
                left=max(split,(w+aa)/scale)
                right=min(hi,(w+bb)/scale)
                if left>=right:
                    continue
                p0=scale*left-w
                p1=scale*right-w
                bounds=[]
                for t in starts:
                    _,_,ff,pad,*_=rows[w,j,t]
                    H=head[w,j,t][price]
                    if pad:
                        bounds.append(H/power(w+p0)[0])
                    else:
                        bounds.append(ratio(H,w+ff,p1-ff,B0))
                upper=rounded_up(max(finite,*bounds))
                if (v,r) not in aux and (w,j) in aux:
                    upper=min(upper,aux[w,j])
                V=ratio(G,v+f,right,upper)
                assert V<=cap,(price,k,depth,w,j,str(V),float(V),float(cap))
                print('child',depth,w,j,str(p0),str(p1),end=' ')
                print_bill('endpoint',right,upper,V)
                checked+=1
    print(price,'exceptions',len(expected),'monotone endpoint checks',checked,'cap',str(goal[price]))
