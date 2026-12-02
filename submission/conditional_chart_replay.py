"""Exact finite layout moments and deterministic public charts."""
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt,lcm
from functools import cache
from itertools import combinations
from json import loads
from math import comb
from pathlib import Path

from conditional_floor_replay import quote_floor, verified_certificates
from conditional_group_codec import group_caps

@cache
def groups(d,A,odd):
    """Group selector base coefficients by projected low selector weight."""
    rows=[]
    for w in range(A+1):
        sums=[0,0]
        for k in range(d-A+1):
            if w+k==0 or odd and not (w+k)&1:
                continue
            P=1<<(d-w-k)
            ways=comb(d-A,k)
            sums[0]+=ways*P
            sums[1]+=ways*P*P
        rows.append((w,comb(A,w),*sums))
    return tuple(rows)

@cache
def first_and_variance(q,d,h,A,odd):
    low=h-A
    high=q-d-low
    assert low>=0 and high>=0 and A<=d
    L=F(3,2)**low
    L2=F(5,2)**low
    H=F(3,2)**high
    H2=F(5,2)**high
    mean=variance=F(0)
    for w,n,P1,P2 in groups(d,A,odd):
        a,a2=(L,L2) if w else (1<<low,1<<(2*low))
        mean+=n*P1*a*H
        variance+=n*P2*(a2*H2-(a*H)**2)
        if w:
            variance+=n*(P1**2-P2)*(a2-a*a)*H*H
    return mean,variance

@cache
def expected_odd_pairs(q,d,h,A):
    low=h-A
    high=q-d-low
    def bits():
        return ((0,0),(0,1),(1,0),(1,1))
    # Low projection presence, low inequality, total inequality, two parities.
    states={(0,0,0,0,0,0):1}
    for j in range(d):
        updated=defaultdict(int)
        for (present_a,present_b,low_diff,neq,pa,pb),value in states.items():
            for a,b in bits():
                edge=(present_a|(a if j<A else 0),
                      present_b|(b if j<A else 0),
                      low_diff|((a^b) if j<A else 0),
                      neq|(a^b),pa^a,pb^b)
                updated[edge]+=value*(2 if not a|b else 1)
        states=updated
    moment=F(0)
    for (a,b,different,neq,pa,pb),value in states.items():
        if not (pa and pb and neq):
            continue
        local=F(2) if not a|b else (F(5,4) if a and b and different else F(3,2))
        moment+=value*local**low
    return moment*F(5,4)**high/2

@cache
def moments(q,d,h,A):
    return (*first_and_variance(q,d,h,A,False),*first_and_variance(q,d,h,A,True),
            expected_odd_pairs(q,d,h,A))



@cache
def covariance(q,d,h,A):
    low=h-A
    high=q-d-low
    L,L2=F(3,2)**low,F(5,2)**low
    H,H2=F(3,2)**high,F(5,2)**high
    total=F(0)
    for (w,n,X1,_),(_,_,Y1,Y2) in zip(groups(d,A,False),groups(d,A,True),strict=True):
        a,a2=(L,L2) if w else (1<<low,1<<(2*low))
        total+=n*Y2*(a2*H2-(a*H)**2)
        if w:
            total+=n*(X1*Y1-Y2)*(a2-a*a)*H*H
    return total


def remaining_moments(columns, d, A, low, high):
    j=len(columns)
    mask=(1<<A)-1
    states=[]
    for a in range(1,1<<d):
        word=sum(((a&c).bit_count()&1)<<i for i,c in enumerate(columns))
        incidence=1<<(j-word.bit_count())
        states.append((a&mask,a.bit_count()&1,word,incidence))
    mu=nu=x2=y2=xy=z=F(0)
    for a,odd,w,p in states:
        reduced=F(3,2)**low if a else 1<<low
        mean=p*reduced*F(3,2)**high
        second=p*p*(F(5,2)**low if a else 1<<(2*low))*F(5,2)**high
        mu+=mean
        x2+=second
        if odd:
            nu+=mean
            y2+=second
            xy+=second
    for (a,o,x,p),(b,r,y,v) in combinations(states,2):
        same=a==b
        if not (a or b):
            joint=F(4)
            pair=F(2)
        elif not (a and b):
            joint=F(3)
            pair=F(3,2)
        elif same:
            joint=F(5,2)
            pair=F(3,2)
        else:
            joint=F(9,4)
            pair=F(5,4)
        cross=2*p*v*joint**low*F(9,4)**high
        x2+=cross
        xy+=(o+r)*cross/2
        if o and r:
            y2+=cross
            z+=(1<<(j-(x|y).bit_count()))*pair**low*F(5,4)**high
    return mu,x2-mu*mu,nu,y2-nu*nu,z,xy-mu*nu


def potential(moments, X_center, X_radius, Y_center, Y_radius, pair_cap, rho=0):
    x,v,y,w,p=moments[:5]
    a,b=x-X_center,y-Y_center
    square=(v+a*a)/X_radius**2+(w+b*b)/Y_radius**2
    if rho:
        uv=(moments[5]+a*b)/(X_radius*Y_radius)
        square=(square-2*rho*uv)/(1-rho*rho)
    return square+p/pair_cap


def choose(q,d,h,A,parameters,initial=None,verify_mean=False):
    low,high=h-A,q-d-h+A
    columns=tuple(1<<i for i in range(d))
    value=potential(remaining_moments(columns,d,A,low,high),*parameters)
    if initial is not None:
        assert value==initial
    assert value<1
    while low or high:
        allowed=1<<(A if low else d)
        next_low,next_high=(low-1,high) if low else (0,high-1)
        scores=tuple(potential(remaining_moments((*columns,c),d,A,next_low,next_high),*parameters)
                     for c in range(allowed))
        if verify_mean:
            assert sum(scores)/allowed==value
        best,c=min((score,c) for c,score in enumerate(scores))
        assert best<=value<1
        value=best
        columns+=c,
        low,high=next_low,next_high
    return columns,value


ROOT = Path(__file__).resolve().parent


def records():
    return loads((ROOT/'conditional-layout-caps.json').read_text())


def parameters(record):
    q,d,h,A,M,Flo=(record[x] for x in ('q','d','h','A','M','F'))
    numbers=moments(q,d,h,A)
    x,v,y,w,z=numbers
    dx=M-x
    available=y-Flo
    dy=record['split']*available/16
    dz=available-dy
    assert dx>0 and dy>0 and dz>0
    coeff=(x-v/dx,dx+v/dx,y+w/dy,dy+w/dy,dz)
    value=potential(numbers,*coeff)
    assert coeff[0]+coeff[1]==M and coeff[2]-coeff[3]-dz==Flo
    assert value<1
    return coeff,value


def verify_rows(record):
    q,d,h,A,M,Flo=(record[x] for x in ('q','d','h','A','M','F'))
    coeff,value=parameters(record)
    verified=verified_certificates()
    result=[]
    K=1<<(q-d)
    for b in range(record['bmin'],53):
        n=b<<q
        ell=q+6
        assert 32*b<11*ell<64*b and 4*(64*b-1)>44*ell
        assert b*256-5>44*ell and b*8-1<2*ell
        H=h if b<=record.get("cut",43) else b
        A_upper=min(H,d,A+max(0,H-h))
        reserve,debit=group_caps(b,H)
        floor=quote_floor(q,b,verified)
        T=b*(M+K)+debit*(K>>(H-A_upper))
        C=b*(M+K)+(K+(1<<(b-1))-1)//(1<<(b-1))+2*q
        R=b*((1<<q)-Flo)+reserve*(1<<(q-H))
        assert T<floor and C<=floor and R<=n
        assert T*10000<=(10000-record['gain'])*floor
        result.append((b,H,A_upper,T,C,R,floor))
    return tuple(result)


def prior_refined_caps(record):
    (cx,rx,cy,ry,D),p=parameters(record)
    s=(1+p)/2
    assert s*s>=p and 0<p<1
    M=(cx+s*rx).__floor__()
    omitted=(cy-min(s*ry+p*D,p*D+ry*ry/(4*D))).__ceil__()
    assert 0<M<record['M'] and 0<record['F']<omitted
    return M,omitted


def radix_terms(center,radius,p):
    scale=lcm(center.denominator,radius.denominator)
    root=isqrt(((radius*scale)**2*p).__floor__())
    return int(center*scale),root,scale


def exact_caps_at(coeff,p):
    cx,rx,cy,ry,D=coeff[:5]
    center,radical,scale=radix_terms(cx,rx,p)
    M=(center+radical)//scale
    if ry*ry<=4*D*D*p:
        omitted=(cy-D*p-ry*ry/(4*D)).__ceil__()
    else:
        center,radical,scale=radix_terms(cy,ry,p)
        omitted=-((radical-center)//scale)
    return M,omitted


def previous_radical_caps(record):
    coeff,p=parameters(record)
    return exact_caps_at(coeff,p)


@cache
def correlated_parameters(q,d,h,A,coeff):
    """Find the exact convex grid minimum, retaining rho=0 as an option."""
    combined=(*moments(q,d,h,A),covariance(q,d,h,A))
    def quote(j):
        return potential(combined,*coeff,F(j,4096))
    lo,hi=-4095,4095
    while lo<hi:
        m=(lo+hi)//2
        if quote(m)<=quote(m+1):
            hi=m
        else:
            lo=m+1
    value=quote(lo)
    assert 0<value<=quote(0)<1
    return (*coeff,F(lo,4096)),value


def correlated_chart(record):
    q,d,h,A=(record[k] for k in ('q','d','h','A'))
    coeff,_=parameters(record)
    return correlated_parameters(q,d,h,A,coeff)


def improved_chart_caps(record):
    coeff,p=correlated_chart(record)
    M,Flo=exact_caps_at(coeff,p)
    M0,F0=previous_radical_caps(record)
    assert 0<M<M0 and 0<F0<Flo
    return M,Flo


def refined_rows(record):
    M,Flo=improved_chart_caps(record)
    result=[]
    for b,H,a,T0,C0,R0,_ in verify_rows(record):
        raw=b*(record['M']-M)
        omission=b*(Flo-record['F'])
        T,C,R=T0-raw,C0-raw,R0-omission
        assert 0<T<T0 and 0<C<C0 and 0<=R<R0
        result.append((b,H,a,T,C,R,T0,C0,R0))
    return tuple(result)


@cache
def verified_refinement_rows():
    if not __debug__:
        return ()
    try:
        return tuple((record,refined_rows(record)) for record in records())
    except (AssertionError,ArithmeticError,ValueError):
        return ()


def conditional_offer(n):
    if not __debug__ or not 211<=n.bit_length()<=224:
        return None
    for record,rows in verified_refinement_rows():
        q=record['q']
        b,rest=divmod(n,1<<q)
        if rest or not record['bmin']<=b<=52:
            continue
        _,H,_,T,C,R,T0,C0,R0=rows[b-record['bmin']]
        if not (0<T<T0 and 0<C<C0 and 0<=R<R0<=n):
            continue
        d,h,A=(record[x] for x in ('d','h','A'))
        coeff,initial=correlated_chart(record)
        columns,_=choose(q,d,h,A,coeff,initial)
        order=(*range(A),*range(d,d+h-A),*range(A,d),*range(d+h-A,q))
        return (T0,C0,R0),(T,C,R),(b,H,d,tuple(columns[j] for j in order))
    return None


if __name__ == '__main__':
    from conditional_floor_replay import checked_certificates

    _,_,endpoints_ppm=checked_certificates()
    print("p/r lower-endpoint-ppm upper-endpoint-ppm")
    for (p,d),values in sorted(endpoints_ppm.items()):
        print(f"{p}/{d}",*values)
    print("q widths potential-ceil-ppm T/C-min-slack-ppm R-min-slack-bits")
    for row in records():
        p=row['q']
        _,potential_bound=parameters(row)
        rows=verify_rows(row)
        scale=10**6
        slacks=[]
        for b,_,_,T,C,R,L in rows:
            n=b<<p
            slacks.append(((L-T)*scale//L,(L-C)*scale//L,n-R))
        print(p,len(rows),(potential_bound*scale).__ceil__(),*map(min,zip(*slacks)))
    print("q widths rho-grid-numerator decrease-potential-ppm extra-raw-drop extra-omissions")
    for row in records():
        values=refined_rows(row)
        M,Flo=improved_chart_caps(row)
        M0,F0=previous_radical_caps(row)
        coeff,p=correlated_chart(row)
        _,oldp=parameters(row)
        raw=M0-M
        omitted=Flo-F0
        print(row['q'],len(values),int(4096*coeff[-1]),
              ((oldp-p)*10**6).__floor__(),raw,omitted)
