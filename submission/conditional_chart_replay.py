"""Exact finite layout moments and deterministic public charts."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from json import loads
from math import comb,isqrt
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



def remaining_moments(columns, d, A, low, high):
    j=len(columns)
    mask=(1<<A)-1
    states=[]
    for a in range(1,1<<d):
        word=sum(((a&c).bit_count()&1)<<i for i,c in enumerate(columns))
        incidence=1<<(j-word.bit_count())
        states.append((a&mask,a.bit_count()&1,word,incidence))
    mu=nu=x2=y2=z=F(0)
    for a,odd,w,p in states:
        reduced=F(3,2)**low if a else 1<<low
        mean=p*reduced*F(3,2)**high
        second=p*p*(F(5,2)**low if a else 1<<(2*low))*F(5,2)**high
        mu+=mean
        x2+=second
        if odd:
            nu+=mean
            y2+=second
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
        if o and r:
            y2+=cross
            z+=(1<<(j-(x|y).bit_count()))*pair**low*F(5,4)**high
    return mu,x2-mu*mu,nu,y2-nu*nu,z


def potential(moments, X_center, X_radius, Y_center, Y_radius, pair_cap):
    x,v,y,w,p=moments
    return (v+(x-X_center)**2)/X_radius**2 +(w+(y-Y_center)**2)/Y_radius**2 +p/pair_cap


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
        value,c=min((score,c) for c,score in enumerate(scores))
        assert value<1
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
        assert 32*b<11*ell<=64*b-1 and 4*(64*b-1)>44*ell
        assert b*256-6>44*ell and 8*b+3<2*ell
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


def literal_suffix_limit(q,T,C,floor):
    return min((1<<(q-7))-1,floor-T-1,floor-C)


@cache
def coded_tail_bill(s):
    assert s>=17 and 3**12>2**19
    factor=1
    while factor**24 < (11*s)**5:
        factor+=1
    volume=3**s
    root=isqrt(volume)
    return 13*s+2+10*factor*(root+(root*root<volume))


def coded_tail_power(q,T,C,floor):
    budget=min(floor-T-1,floor-C)
    return max((s for s in range(17,q) if coded_tail_bill(s)<=budget),default=0)


@cache
def guarded_records():
    if not __debug__:
        return ()
    try:
        return tuple((record,verify_rows(record)) for record in records())
    except (AssertionError, ArithmeticError, ValueError):
        return ()


def padding_limit(b,q,R):
    return min((1<<(q-7))-1,(b<<q)-R)


def conditional_offer(n):
    if not __debug__ or n.bit_length() not in range(211,219):
        return None
    for record,rows in guarded_records():
        q=record['q']
        N=1<<q
        width,rest=divmod(n,N)
        for b,offset in ((width,rest),(width+1,rest-N)):
            if not record['bmin']<=b<=52:
                continue
            _,H,_,T,C,R,floor=rows[b-record['bmin']]
            if offset<0:
                if -offset>padding_limit(b,q,R):
                    continue
                tail_bill=0
                tail_kind='padded'
            elif offset<=literal_suffix_limit(q,T,C,floor):
                tail_bill=offset
                tail_kind='literal'
            else:
                power=coded_tail_power(q,T,C,floor)
                if offset>=1<<power:
                    continue
                assert offset>=65536
                tail_bill=coded_tail_bill(power)
                tail_kind='coded'
            right=R+offset if tail_kind=='coded' else R
            if T+tail_bill>=floor or C+tail_bill>floor or right>n:
                continue
            d,h,A=(record[x] for x in ('d','h','A'))
            coeff,initial=parameters(record)
            columns,_=choose(q,d,h,A,coeff,initial)
            order=(*range(A),*range(d,d+h-A),*range(A,d),*range(d+h-A,q))
            return (floor,floor,n),(T+tail_bill,C+tail_bill,right),(b,H,d,tuple(columns[j] for j in order),offset,tail_kind)
    return None


if __name__ == '__main__':
    from conditional_floor_replay import checked_certificates

    _,_,endpoints_ppm=checked_certificates()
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
    print("q suffix-intervals min-length max-length total-length")
    for row in records():
        q=row['q']
        ends=[literal_suffix_limit(q,T,C,L) for b,_,_,T,C,R,L in verify_rows(row)]
        assert min(ends)>0
        print(q,len(ends),min(ends),max(ends),sum(ends))
    print("q coded-intervals min-power max-power min-slack total-new-lengths")
    for row in records():
        q=row['q']
        rows=verify_rows(row)
        selected=[]
        for b,H,A,T,C,R,L in rows:
            s=coded_tail_power(q,T,C,L)
            old=literal_suffix_limit(q,T,C,L)
            assert old>=65536
            extra=(1<<s)-1-old
            if extra>0:
                slack=min(L-T-1,L-C)-coded_tail_bill(s)
                assert slack>=0
                selected.append((s,slack,extra))
        print(q,len(selected),min(s for s,_,_ in selected),max(s for s,_,_ in selected),
              min(m for _,m,_ in selected),sum(t for _,_,t in selected))

    print("p/r lower-endpoint-ppm upper-endpoint-ppm")
    for (p,d),values in sorted(endpoints_ppm.items()):
        print(f"{p}/{d}",*values)
    print("q exact-minimum-probe-slack exact-minimum-communication-slack")
    for row in records():
        comparisons=verify_rows(row)
        print(row['q'],min(L-T for _,_,_,T,_,_,L in comparisons),
              min(L-C for _,_,_,_,C,_,L in comparisons))
    print("q padded-intervals minimum-storage-slack total-new-lengths")
    for row in records():
        q=row['q']
        ends=[padding_limit(b,q,R) for b,_,_,_,_,R,L in verify_rows(row)]
        assert min(ends)>0
        print(q,len(ends),min(ends),sum(ends))
