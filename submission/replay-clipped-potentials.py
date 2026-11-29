"""Exact short certificate using only clipped child intervals."""
from collections import defaultdict
from fractions import Fraction as F
from phase_codec import decode, phase_rows, expanded_phase_transcript, expanded_literal_transcript
from functools import cache
from math import isqrt
from pathlib import Path
import re

root=Path(__file__).resolve().parent
S=10**12
base={'T':F(382428794,10**8),'D':F(376130050,10**8)}
goal={'T':F(382429,100000)}
finite=F(213379,100000)
cuts={
    'T': {
        (6,4,262144):371130,
        (6,4,393216):371130,
        (6,16,262144):135558,
        (6,16,393216):135558,
        (6,17,262144):22871,
        (6,17,393216):22871,
        (7,1,262144):2842667,
        (7,1,543445):2842674,
        (7,2,262144):3367451,
        (7,3,262144):522611,
        (7,4,262144):357211,
        (7,5,262144):400241,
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
for cells in phase_rows((root/'phase-certificates.md').read_text()):
    v,r,a,b,s,t,layout,padded,_,drop,T,D,_=cells
    key=tuple(map(int,(v,r,s)))
    v=key[0]
    f=sum(F(int(w),1<<int(j)) for j,w in re.findall(r'(\d+)/(\d+)',layout))-v
    rows[key]=F(a),F(b),f,padded=='yes',max(map(int,T.split(','))),max(map(int,D.split(',')))

head={}
for line in expanded_phase_transcript(
    (root/'direct-phase-certificate.txt').read_text(),
    phase_rows((root/'phase-certificates.md').read_text())):
    fields=line.split()
    if not fields or not fields[0].isdigit():
        continue
    v,r,s,t,_=map(int,fields[:5])
    A,B,C,E=map(decode,fields[5:9])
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
    assert C*B>=G and B>=6 and 0<=x<=1
    return (G+C*power(x)[1])/power(B+x)[0]

children=defaultdict(list)
for (v,r,s),(a,b,_,_,_,_) in rows.items():
    children[v,r,a,b].append(s)

trace_rows=[]
endpoint_uppers=[]

def trace(*parts):
    row=' '.join(map(str,parts))
    trace_rows.append(row)
    print(row)

def record(case,value):
    upper=-(-value.numerator*10**9//value.denominator)
    endpoint_uppers.append(upper)
    trace(case,upper)

def print_bill(case,z,C,value):
    record(f'{case} {z} {C}',value)

def final(price,cap,col,old,file):
    R=1+F(82,10**9)
    assert R**2660*2**5270<3**3325
    R1=1+F(91,10**9)
    assert R1**29260*2**64294<3**40565
    expected=list(expanded_literal_transcript((root/file).read_text()))
    assert expected[-1].startswith(f'{price} exceptions ')
    assert expected[:-1]==trace_rows
    assert len(endpoint_uppers)=={'T':24,'D':141}[price]
    assert all(value<=10**9*cap*R for value in endpoint_uppers)
    for k,row in rows.items():
        if cap<F(row[col],10**7)<=old:
            a,_,_,pad,*_=row
            assert pad and k[0]+a>=6
            x=k[0]+a
            factor=R1 if x**22>=2**61 else R
            assert head[k][price]<=cap*factor*power(x)[0]

if __name__=='__main__':
    price='T'
    B0=base[price]
    aux={(6,4):F(3823,1000)}
    checked=0
    expected={k for k,row in rows.items()
              if F(row[-2],10**7)>goal[price]}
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
        trace(price,v,r,s,G,v+f,cap,lo,split,hi)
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
                print_bill(f'child {depth} {w} {j} {p0} {p1} endpoint',right,upper,V)
                checked+=1
    final('T',F(382428794,10**8),-2,goal[price],'clipped-potentials-certificate.txt')
    print(price,'exceptions',len(expected),'monotone endpoint checks',checked,'cap',str(goal[price]))
