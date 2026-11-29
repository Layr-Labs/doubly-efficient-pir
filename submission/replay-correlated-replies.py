"""Exact clipped two-head reply comparisons in one phase coordinate."""
from fractions import Fraction as F
from phase_codec import decode, phase_rows, expanded_phase_transcript
from importlib import import_module
from math import isqrt

p=import_module('replay-clipped-potentials')
S=p.S
C=p.base['D']
cap=F(37619,10000)
grid=1<<22
cuts={
    (6,1,262144):(1301973, 1570732, 1572864),
    (6,1,393216):(1301974, 1572864, 1574998),
    (6,2,262144):(515626, 1570632, 1572864),
    (6,2,393216):(515626, 1572864, 1575160),
    (6,3,262144):(374246, 1570612, 1572864),
    (6,3,393216):(374247, 1572864, 1575203),
    (6,6,262144):(847320, 1570733, 1572864),
    (6,6,393216):(847320, 1572864, 1574998),
    (6,7,262144):(329591, 1570658, 1572864),
    (6,7,393216):(329591, 1572864, 1575106),
    (6,9,262144):(113192, 1570621, 1572864),
    (6,9,393216):(113192, 1572864, 1575188),
    (6,10,262144):(38527, 1570591, 1572864),
    (6,10,393216):(38527, 1572864, 1575195),
    (7,2,512026):(742344, 2048104, 2052692),
    (7,4,511348):(352803, 2045392, 2050149),
    (7,5,505145):(70438, 2020580, 2025142),
    (8,1,262144):(4178988, 2519701, 2522476),
    (9,1,262144):(4178000, 2349288, 2352060),
    (10,1,262144):(4177041, 2175149, 2177952),
    (11,1,262144):(3587401, 2098091, 2100932),
    (11,1,525233):(3590674, 2100932, 2103232),
    (11,2,262144):(972230, 2097493, 2100532),
}
curves={}
for line in expanded_phase_transcript(
    (p.root/'direct-phase-certificate.txt').read_text(),
    phase_rows((p.root/'phase-certificates.md').read_text())):
    f=line.split()
    if f and f[0].isdigit():
        v,r,s,t,_=map(int,f[:5])
        curves[v,r,s]=(F(s,1<<20),F(t,1<<20),*map(decode,f[7:9]))

def top(A,B,t,u):
    return p.rounded_up(max((A*z+B)*S/isqrt(z.numerator*S*S//z.denominator) for z in (t,u)))

def emit(mode,bound):
    assert bound<=cap,(mode,str(bound),float(bound),float(cap))
    print(mode,-(-bound.numerator*10**9//bound.denominator))

expected={k for k,row in p.rows.items() if F(row[-1],10**7)>cap}
assert set(cuts)==expected
counts=[0]*4
for k in sorted(expected):
    v,r,s=k
    a,b,f,padded,*_=p.rows[k]
    assert not padded
    lo,hi=a-f,b-f
    B0=v+f
    t0,t1,A,B=curves[k]
    x,t,u=(F(n,grid) for n in cuts[k])
    x=max(lo,x)
    assert lo<=x<=hi and t0<=t<=u<=t1
    print('D',v,r,s,str(x),str(t),str(u))
    G=p.head[k]['D']
    emit('prefix',p.ratio(G,B0,x,C))
    counts[0]+=1
    for lower,upper in ((t0,t),(u,t1)):
        if lower<upper:
            emit('phase',p.ratio(top(A,B,lower,upper),B0,hi,C))
            counts[1]+=1
    emit('finite',p.ratio(G,B0,hi,F(13,4)))
    counts[2]+=1
    lengths=[]
    if x<F(6,1<<11):
        z=min(hi,F(6,1<<11))
        emit('deep',p.ratio(G,B0,z,C))
        lengths.append((x,z))
    for d in range(3,12):
        scale=1<<d
        for (w,j,l,h),starts in sorted(p.children.items()):
            left=max(x,(w+l)/scale)
            right=min(hi,(w+h)/scale)
            if left>=right:
                continue
            lengths.append((left,right))
            y1=scale*right-w
            phases=[]
            for s1 in starts:
                _,_,ff,pad,*_=p.rows[w,j,s1]
                l0,h0,U,V=curves[w,j,s1]
                for carry in range(d+1):
                    factor=F(4,3)**d/4**carry
                    aa,bb=max(t,l0/factor),min(u,h0/factor)
                    if aa>bb:
                        continue
                    phases.append((aa,bb))
                    J=top(A+U*F(2,3)**d/2**carry,B+V*F(2)**(carry-d),aa,bb)
                    if pad:
                        end=J/p.power(B0+left)[0]
                    else:
                        z=y1-ff
                        base=B0+(w+ff)/scale
                        H=C*F(isqrt(S*S//3**d)+1,S)
                        assert H*base>=J/scale and base>=6 and 0<=z<=1
                        end=(J+H*p.power(z)[1])/p.power(base+z/scale)[0]
                    emit(f'child {d} {w} {j} {s1} {carry}',end)
                    counts[3]+=1
            end=t
            for aa,bb in sorted(phases):
                assert aa<=end
                end=max(end,bb)
            assert end==u
    end=x
    for left,right in sorted(lengths):
        assert left==end
        end=right
    assert end==hi
p.final('D',F(376130050,10**8),-1,cap,'correlated-replies-certificate.txt')
print('D exceptions',len(expected),'prefix phase finite and child checks',*counts,'cap',str(cap))
