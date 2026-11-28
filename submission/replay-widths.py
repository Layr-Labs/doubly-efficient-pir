from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from math import isqrt,ceil
from itertools import groupby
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
select=(6,) if resource.startswith('T6') else range(7,12) if resource=='T' else range(6,12)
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

PAIR_MARKS='!#$%&()*+,-./:;<=>?@[]^_{|}'
ALPHABET='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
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
            if phase_max<=38243000:
                continue
            assert not root.pad
        if resource=='D' and v==6 and root.r==1:
            continue
        if resource=='D' and v in (6,7,11):
            first=int(root.t0*2**20)
            if max(base_bills[v,root.r,first][2])<=37619800:
                continue
            assert not root.pad
        cut=11
        encoded=[]
        groups.append((root,encoded))
        g=max(root.g0,root.g1)
        if root.pad:
            update(g/powerbelow(v+root.a), (root.r,'padded'))
            continue
        if resource=="D" and v==6 and root.r==12:
            cut=18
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

case_groups=[]
pair_counts=Counter()
for root,encoded in groups:
    if not encoded:
        continue
    anchor=max(encoded)
    stride=max(1,(anchor-min(encoded)+60)//61)
    digits=''.join(ALPHABET[(anchor-k)//stride] for k in encoded)
    pair_counts.update(a+b for a,b in zip(digits,digits[1:]) if a!=b)
    case_groups.append((root,len(encoded),anchor,stride,digits))

codes={pair:tag for tag,(pair,_) in zip(PAIR_MARKS,pair_counts.most_common(len(PAIR_MARKS)))}
def replace_pairs(digits):
    i=0
    while i<len(digits):
        pair=digits[i:i+2]
        if pair in codes:
            yield codes[pair]
            i+=2
        else:
            yield digits[i]
            i+=1

print(f'{resource} evaluated outward bounds, denominator 100000')
print('Fields: width, row, phase over 2^20, count, group maximum B, stride s.')
print('Each decoded base-62 digit d gives the group bound B-s*d.')
print('pairs',*(tag+pair for pair,tag in codes.items()))
for v,(q,count,witness) in MAXIMUM.items():
    print('maximum',v,q,count,*witness)
for root,count,anchor,stride,digits in case_groups:
    print('group',root.v,root.r,int(root.t0*2**20),count,anchor,stride)
    runs=[]
    for digit,items in groupby(replace_pairs(digits)):
        count=sum(1 for _ in items)
        while count>61:
            runs.append('~'+ALPHABET[61]+digit)
            count-=61
        runs.append('~'+ALPHABET[count]+digit if count>=4 else digit*count)
    digits=''.join(runs)
    for i in range(0,len(digits),48):
        print(digits[i:i+48])
