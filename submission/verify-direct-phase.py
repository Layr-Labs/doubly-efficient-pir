"""Verify the literal phase transcript by direct integer comparisons."""
from fractions import Fraction as F
from phase_codec import decode, phase_rows, expanded_phase_transcript
from functools import cache
from pathlib import Path
import re

root=Path(__file__).resolve().parent
S=10**7

@cache
def scaled_floor(x):
    lo,hi=0,12*S+1
    upper=S**665*x.numerator**527
    factor=x.denominator**527
    while hi-lo>1:
        m=(lo+hi)//2
        if m**665*factor<=upper:
            lo=m
        else:
            hi=m
    return lo

phases={}
for cells in phase_rows((root/'phase-certificates.md').read_text()):
    v,r,a,b,t0,t1,layout,pad,_,drop,T,D,_=cells
    v,r,t0,t1,drop=map(int,(v,r,t0,t1,drop))
    a,b=F(a),F(b)
    f=sum(F(int(w),1<<int(j)) for j,w in re.findall(r'(\d+)/(\d+)',layout))-v
    bound=scaled_floor(v+a) if pad=='yes' else scaled_floor(v+b)-scaled_floor(b-f)-1
    assert 0<drop<=bound
    phases[v,r,t0]=(t1,drop,*map(int,T.split(',')),*map(int,D.split(',')))

seen=set()
checks=0
for line in expanded_phase_transcript(
    (root/'direct-phase-certificate.txt').read_text(),
    phase_rows((root/'phase-certificates.md').read_text())):
    fields=line.split()
    if not fields or not fields[0].isdigit():
        continue
    v,r,t0,t1,drop=map(int,fields[:5])
    T0,T1,D0,D1=map(int,fields[9:])
    key=v,r,t0
    assert key not in seen
    seen.add(key)
    assert phases[key]==(t1,drop,T0,T1,D0,D1)
    A,B,C,E=map(decode,fields[5:9])
    for a,b,u,v,cap in ((A,B,T0,T1,38245000),(C,E,D0,D1,37621499)):
        for numerator,k in ((t0,u),(t1,v)):
            t=F(numerator,1<<20)
            p=S**2*(a*t+b)**2
            d=F(drop,S)**2*t
            assert (k-1)**2*d<p<=k*k*d and k<=cap
            checks+=1
assert len(seen)==len(phases)==84 and checks==336
print('84 potential drops and 336 exact directed endpoint comparisons verified')
