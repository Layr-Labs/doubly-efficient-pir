"""Exact finite proof replay using the displayed terminal and hull certificates."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path
from math import comb, floor
import re

folder=Path(__file__).resolve().parent

def table(body,header):
    rows=body.split(header,1)[1].split('\n\n',1)[0].splitlines()[2:]
    return [tuple(v.strip() for v in line[1:-1].split('|'))
            for line in rows if line.startswith('|')]

def plan(tokens):
    """Length, charge, mask, and separate physical states from a chart plan."""
    token,*suffix=tokens
    k=token[0]
    b,s,h,a0,a1=map(int,token[1:].split(','))
    assert min(b,s,h,a0,a1)>=0
    child=plan(suffix) if suffix else None
    if k=='l':
        assert b==a0==a1==0 and h<=1 and not child
        out=(s,s,s,0,s,0)
    elif k=='r':
        assert b>=1 and h<=1 and a0==a1==0 and not child
        out=(4*b+s,3*b+s,3*b+s,1,4*b+s,2*b)
    elif k=='t':
        assert (b,s,h,a1)==(1,0,0,0) and a0 in (0,1) and not child
        out=(3,2+a0,2,2,3,4-a0)
    elif k=='s':
        assert b>=1 and h<=1 and a0==a1==0
        if child:
            assert child[0]==s and child[3]<=2 and suffix[0][0] in 'rt'
            if suffix[0][0]=='r':
                assert s in (4,5) and suffix[0][1:]==f'1,{s-4},0,0,0'
            else:
                assert s==3
            out=(6*b+s,4*b+child[1],4*b+child[2],2,6*b+s,6*b+child[5])
        else:
            out=(6*b+s,4*b+s,4*b+s,2,6*b+s,6*b)
    elif k=='f':
        assert b>=2 and h<=1 and a0<=2 and a1<=2 and not child
        remain=a0+a1+s
        out=(4*b+remain,2*b+4+remain,2*b+2+remain,2,4*b+2+a0+s,4*b+2+a1)
    else:
        assert child and child[0]==s
        if k=='a':
            assert h==0 and b>=4
            w,J,q,m,t,d=16,4,4,7,8,4
        else:
            assert k=='g' and h in (4,5,6) and b>=h
            w,q,m=64,6,16
            J,t,d={4:(17,32,12),5:(11,22,10),6:(6,12,8)}[h]
        assert a0<=J and a1<=J and child[3]<=q
        assert suffix[0][0] in 'lrsf'
        return (w*b+a0+a1+s,m*b+t+a0+a1+child[1],m*b+d+a0+a1+child[2],
                q,w*b+J+a0+child[4],w*b+J+a1+child[5])
    if h and k in 'lrsf':
        out=(*out[:4],out[5],out[4])
    return out

terminal=[]
for index,line in enumerate((folder/'terminal-plans.txt').read_text().splitlines()):
    *bill,choices=line.split()
    n,T,D,k,L,R=map(int,bill)
    actual=plan(choices.split(';'))
    assert n==index and actual==(n,T,D,k,L,R),(n,actual,bill,choices)
    assert k<=6 and L<=n+3215*n//1048576 and R<=n+76519043*n//7433432064
    assert L+R<=2*n+296929*n//28713044
    assert L+R<=2*n+1+38390723*n//3716716032
    assert T**665*338**527<=160**665*n**527
    assert (D+2*k)**665*23**527<=20**665*n**527
    terminal.append((n,max(T,D)))
assert len(terminal)==768
assert (160*10**5)**665<158490**665*338**527
assert (20*10**5)**665<166682**665*23**527
print('768 terminal construction records and both exact price bounds')

analytic=(folder/'analytic-six-width.md').read_text()
finite=(folder/'finite-certificates.md').read_text()
gens=(folder/'finite-generators.md').read_text()
fixed={}
used=set()
for sid,q,h,r,d,L,repeat,cols in table(gens,'| ID | Cube dimension | Low height |'):
    sid,q,h,r,d,L,repeat=map(int,(sid,q,h,r,d,L,repeat))
    columns=tuple(map(int,cols.split(',')))
    assert len(columns)==q
    words=tuple(sum((((a&c).bit_count()&1)<<i) for i,c in enumerate(columns))
                for a in range(1<<d))
    assert len(set(words))==len(words) and len(set(z%(1<<h) for z in words))==1<<(h-r)
    assert sum(1<<(q-word.bit_count()) for word in words[1:])==repeat
    count=0
    for mask in range(1,1<<d):
        piv=[j for j in range(d) if mask>>j&1]
        free=(1<<d)-1-mask
        basis=[]
        for j in piv:
            opts=free&~((1<<(j+1))-1)
            values=[]
            i=opts
            while True:
                values.append(words[(1<<j)|i])
                if not i:break
                i=(i-1)&opts
            basis.append(values)
        coefficient=(-1 if len(piv)%2==0 else 1)<<(len(piv)*(len(piv)-1)//2)
        for sub in product(*basis):
            union=0
            for term in sub:union|=term
            count+=coefficient*(1<<(q-union.bit_count()))
    assert count==L
    span={0}
    for c in columns[h:]:
        span|={a^c for a in tuple(span)}
    fixed[sid]=(q,h,r,d,L,len(span)<1<<d)

checks={}
for h,columnset in table(analytic,'| Low height $h$ | Check-column choices |'):
    for csv in re.findall(r'\(([\d,]+)\)',columnset):
        cols=tuple(map(int,csv.split(',')))
        checks[int(h),max(cols).bit_length()]=cols

@cache
def expected_raw(q,h,r,d):
    cols=checks[h,r]
    dual=[sum((((a&c).bit_count()&1)<<i) for i,c in enumerate(cols))
          for a in range(1<<r)]
    rank_count=[0]*(h+1)
    for mask in range(1<<h):
        zero=sum((u&~mask)==0 for u in dual)
        rank_count[mask.bit_count()-(zero.bit_length()-1)]+=1
    out=F(0)
    for rank,num in enumerate(rank_count):
        if not num:continue
        m=d-rank
        for k in range(q-h+1):
            rank_full=F(0) if k<m else F(1)
            for i in range(m) if k>=m else ():
                rank_full*=1-F(2**i,2**k)
            out+=num*comb(q-h,k)*(1-rank_full)
    return floor(out)

layout={}
for levels,*shapes in table(analytic,'| Level range | $v=6$ |'):
    a,*rest=map(int,levels.split('–'))
    for p in range(a,(rest[0] if rest else a)+1):
        for v,shape in enumerate(shapes,6):
            layout[p,v]=[(int(j),int(w)) for w,j in re.findall(r'(\d+)_(\d+)',shape)]
for p,v,heads in table(finite,'| Level | Width | Real head offsets and widths |'):
    layout[int(p),int(v)]=[tuple(map(int,head.split('/'))) for head in heads.split()]

cost={}
for p,v,desc,ceil in table(finite,'| $p$ | $v$ | Heads in layout order | Group price ceiling |'):
    p,v=int(p),int(v)
    bill=F(0)
    for (j,w),field in zip(layout.pop((p,v)),desc.split(),strict=True):
        raw,_,tag=field.partition('@')
        r,d,L=map(int,raw.split('/'))
        q=p-j
        h=min(w,q)
        missing=False
        if tag:
            tag=int(tag)
            j0,h,r0,d0,L0,missing=fixed[tag]
            assert (q,r,d,L)==(j0,r0,d0,L0)
            used.add(tag)
        else:
            assert expected_raw(q,h,r,d)==L
        K=1<<(q-d)
        bill+=w*L+(w+F(h,2**r)+(0 if missing else F(1,2**h)))*K
    cost[p,v]=floor(bill)
assert not layout and set(fixed)==used
for line in (folder/'finite-head-bills.txt').read_text().splitlines():
    p,*J=map(int,line.split())
    assert J==[cost[p,v] for v in range(6,12)]
assert len(cost)==186

def upper(points):
    vals={}
    for x,y in points:
        vals[x]=max(vals.get(x,-1),y)
    out=[]
    for x,y in sorted(vals.items()):
        while len(out)>1:
            x0,y0=out[-2]
            x1,y1=out[-1]
            if (y1-y0)*(x-x1)>(y-y1)*(x1-x0): break
            out.pop()
        out.append((x,y))
    return out

certified={}
for line in (folder/'hull-points.txt').read_text().splitlines():
    p,*vertices=line.split()
    certified[int(p)]=[tuple(map(int,v.split(':'))) for v in vertices]
assert set(certified)==set(range(7,38))
rows=table(finite,'| Level | 6 | 7 | 8 | 9 | 10 | 11 | Hull vertices |')
assert len(rows)==31
cases=0
for p,*row in rows:
    p,*r=int(p),*map(int,row)
    size=1<<p
    points=terminal[:size]
    for j in range(7,p-2):
        for w in range(6,12):
            if (w+1)*(1<<j)<=size:
                points.extend((w*(1<<j)+x,cost[j,w]+y) for x,y in certified[j])
    hull=upper(points)
    assert hull==certified[p] and len(hull)==r[-1]
    assert hull[0][0]==0 and hull[-1][0]==size-1
    for v,c in enumerate(r[:-1],6):
        assert c<=213379
        strict=False
        for x,y in hull:
            lhs=(10**5*(cost[p,v]+y))**665
            unit=(v*size+x)**527
            assert lhs<=c**665*unit
            strict|=lhs>(c-1)**665*unit
            cases+=1
        assert strict
print(len(fixed),'exact generators, 186 priced heads,',sum(map(len,certified.values())),'hull points,',cases,'price comparisons')
