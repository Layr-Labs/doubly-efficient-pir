from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from math import isqrt,ceil
from pathlib import Path
import re,sys
from importlib import import_module

base_bills=import_module("replay-growing").bills

@dataclass(frozen=True)
class Phase:
    v:int
    r:int
    a:F
    b:F
    t0:F
    t1:F
    f:F
    g0:F
    g1:F
    pad:bool
    def chord(self,t):
        assert self.t0<=t<=self.t1
        if t==self.t0: return self.g0
        if t==self.t1: return self.g1
        v0,v1,t=sqrtbase(self.t0),sqrtbase(self.t1),sqrtbase(t)
        if self.g0<=self.g1:
            d=(t+eps-v0)/(v1-v0-eps)
            return min(self.g1,self.g0+(self.g1-self.g0)*d)
        d=(v1+eps-t)/(v1-v0-eps)
        return min(self.g0,self.g1+(self.g0-self.g1)*d)

eps=F(1,10**11)
@cache
def sqrtbase(n):
    return F(isqrt((n*10**22).__floor__()),10**11)

S=10**9
@cache
def powerbelow(x):
    if not x:
        return F(0)
    n=x.numerator**527*S**665
    d=x.denominator**527
    y=int(float(x)**(527/665)*S)
    while (y+1)**665*d<=n:
        y+=1
    while y**665*d>n:
        y-=1
    return F(y,S)

def powerabove(x):
    return powerbelow(x)+(F(1,S) if x else 0)

def peak(g,t,b,d,x0,x1):
    # Denominator is (b+d*x)^kappa. For a positive suffix cost
    # its derivative changes sign at x^(1-kappa)=t*b/(g*d).
    if not t:
        return g/powerbelow(b+d*x0)
    r=(t*b/(g*d))**665
    if r>=x1**138:
        lo=hi=x1
    elif r<=x0**138:
        lo=hi=x0
    else:
        lo,hi=x0,x1
        for _ in range(24):
            mid=(lo+hi)/2
            if r>=mid**138: lo=mid
            else: hi=mid
    return (g+t*powerabove(hi))/powerbelow(b+d*lo)

folder=Path(__file__).resolve().parent
path=folder/'phase-certificates.md'
resource=sys.argv[1]
assert resource in ('T','D','T6','T6early')
budget=F(sys.argv[2])
select=(6,) if resource.startswith('T6') else range(7,12) if resource=='T' else range(8,11)
rows=defaultdict(list)
for line in path.read_text().splitlines():
    cols=line.split('|')[1:-1]
    if len(cols)!=13 or not cols[0].isdigit():
        continue
    v,r,a,b,t0,t1,heads,pad,_,D,P,R,_=cols
    v,r,t0,t1=map(int,(v,r,t0,t1))
    D,T,R=base_bills[v,r,t0]
    costs=R if resource=='D' else T
    a,b=F(a),F(b)
    f=sum(F(int(w),1<<int(j)) for j,w in re.findall(r'(\d+)/(\d+)',heads))-v
    g0,g1=(F(D*int(x),10**14) for x in costs)
    rows[v].append(Phase(v,r,a,b,F(t0,2**20),F(t1,2**20),f,g0,g1,pad=='yes'))

ALPHABET='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
def record(anchor,upward):
    distance=(anchor-upward)//64
    assert 0<=distance<62**2
    return ALPHABET[distance//62]+ALPHABET[distance%62]
MAXIMUM={}
groups=[]
for v in sorted(select):
    value,witness=F(0),()
    count=0
    def update(got,current):
        global value,witness,count
        count+=1
        encoded.append(ceil(10**5*got))
        if got>value:
            value,witness=got,current
    for root in rows[v]:
        if resource=='T6early' and root.r!=1:
            continue
        if resource=='T6':
            first=int(root.t0*2**20)
            phase_max=max(base_bills[v,root.r,first][1])
            if phase_max<=38244300:
                continue
            assert not root.pad
        cut=16 if resource=='T6' and root.r in (18,19) else 11
        encoded=[]
        groups.append((root,encoded))
        g=max(root.g0,root.g1)
        if root.pad:
            update(g/powerbelow(v+root.a), (root.r,'padded'))
            continue
        x0,x1=root.a-root.f,root.b-root.f
        base=v+root.f
        assert 0<=x0<x1<=1
        update(peak(g,F(213379,100000),base,F(1),x0,x1),(root.r,'finite'))
        tail=F(6,1<<cut)
        if x0<=tail:
            update(peak(g,budget,base,F(1),x0,min(x1,tail)),(root.r,'small'))
        for delta in range(3,cut+1):
            step=F(1,1<<delta)
            s=sqrtbase(F(1,3**delta))+eps
            for cv,cases in rows.items():
                for child in cases:
                    a=max(x0,(cv+child.a)*step)
                    b=min(x1,(cv+child.b)*step)
                    if a>=b:
                        continue
                    for offset in range(delta+1):
                        fact=F(4,3)**delta/4**offset
                        tlo=max(root.t0,child.t0/fact)
                        thi=min(root.t1,child.t1/fact)
                        if tlo>=thi: continue
                        head=max(root.chord(t)+s*child.chord(t*fact) for t in (tlo,thi))
                        if child.pad:
                            x=0
                            p=peak(head,F(0),base+a,F(1),F(0),F(0))
                        else:
                            low=a/step-cv-child.f
                            high=b/step-cv-child.f
                            assert 0<=low<high<=1
                            p=peak(head,s*budget,base+step*(cv+child.f),step,low,high)
                        update(p,(root.r,delta,cv,child.r,str(tlo),str(thi),str(a),str(b)))
    MAXIMUM[v]=(ceil(10**5*value),count,witness)

print(f'{resource} evaluated outward bounds, denominator 100000')
print('Each header gives width, remainder row, first phase over 2^20, and case count.')
print('Each two-character base-62 integer d gives the printed width maximum minus 64*d.')
for v,(q,count,witness) in MAXIMUM.items():
    print('maximum',v,q,count,*witness)
for root,encoded in groups:
    anchor=MAXIMUM[root.v][0]
    print('group',root.v,root.r,int(root.t0*2**20),len(encoded))
    for i in range(0,len(encoded),24):
        print(''.join(record(anchor,k) for k in encoded[i:i+24]))
