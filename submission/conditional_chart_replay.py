"""Exact finite layout moments and deterministic public charts."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from json import loads
from math import comb
from pathlib import Path

from conditional_floor_replay import quote_floor, verified_certificates
from conditional_group_codec import group_caps
from replay import base_dimension,key_width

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
        assert b*256-5>44*ell and 8*b+3<2*ell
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
def block_geometry(q):
    d=base_dimension(q)
    return ((1<<d)-1)*3**q//(1<<q),1<<(q-d)

@cache
def weights(b,e):
    lookup=2*(e+1)+5*((e+2)//2)
    weights=[]
    prefixes=[0]
    for j in range(e+1):
        raw,fields=block_geometry(j)
        weight=b*raw+(b+lookup)*fields
        weights.append(weight)
        prefixes.append(prefixes[-1]+weight)
    return tuple(weights),tuple(prefixes)


def max_mask_price(M,weights,prefixes):
    current=best=0
    for j in reversed(range(M.bit_length())):
        if M>>j&1:
            best=max(best,current+prefixes[j])
            current+=weights[j]
    return max(best,current)


@cache
def width_cap(ell,tail_max):
    b=11*ell
    M=(tail_max-1)//b
    assert M>0
    e=key_width(M)
    values,counts=weights(b,e)
    return b+2*e+2+max_mask_price(M,values,counts)


@cache
def complete_widths(ell):
    if ell<17:
        return 0
    return max(complete_widths(ell-1),width_cap(ell,(1<<ell)-1))


def sharp_tail_cap(t):
    if t<65536:
        return 0
    ell=t.bit_length()
    return max(complete_widths(ell-1),width_cap(ell,t))


def sharp_tail_endpoint(q,T,C,L):
    available=min(L-T-1,L-C)
    lo,hi=65535,1<<(q-1)
    while hi-lo>1:
        mid=(lo+hi)//2
        if sharp_tail_cap(mid)<=available:
            lo=mid
        else:
            hi=mid
    return lo


def weighted_count(m, values):
    result=0
    while m:
        least=m&-m
        result+=values[least.bit_length()-1]
        m-=least
    return result


def aligned_blocks(lo,hi):
    while lo<=hi:
        slots=1<<((hi-lo+1).bit_length()-1)
        if lo:
            slots=min(slots,lo&-lo)
        yield lo,slots.bit_length()-1
        lo+=slots


def actual_tail_cap(t):
    ell=t.bit_length()
    b=11*ell
    m=(t-1)//b
    residue=t-b*m
    e=key_width(m)
    values,_=weights(b,e)
    return residue+2*e+2+weighted_count(m,values)


@cache
def alternate(b,e):
    original,_=weights(b,e)
    g=2*(e+1)+5*((e+2)//2)
    result=[]
    prefixes=[0]
    switches=[]
    for j,old_price in enumerate(original):
        d=base_dimension(j)
        raw=((1<<d)-1)*3**j//(1<<j)
        fields=1<<(j-d)
        communication=b*raw+(b+1)*fields
        better=old_price
        if d+1<=j:
            numerator=((1<<(d+1))-1)*3**j
            if numerator<1<<(2*j):
                raw=numerator//(1<<j)
                fields>>=1
                probes=b*raw+(b+g)*fields
                if probes<old_price and b*raw+(b+1)*fields<=communication:
                    better=probes
                    switches.append(j)
        result.append(better)
        prefixes.append(prefixes[-1]+better)
    return tuple(result),tuple(prefixes),tuple(switches)


_WIDTH_FACTORS=(6,8,9,10,11,12,13,14,16)

def tail_quote(t,b):
    count=(t-1)//b
    e=key_width(count)
    values,_,_=alternate(b,e)
    return t-b*count+2*e+2+weighted_count(count,values)


def baseline_tail_cap(t):
    return tail_quote(t,11*t.bit_length())


def select_tail_width(t):
    ell=t.bit_length()
    return min((tail_quote(t,k*ell),k!=11,k*ell) for k in _WIDTH_FACTORS)[2]


def optimized_tail_cap(t):
    return tail_quote(t,select_tail_width(t))


def local_tail_rank(t,j):
    b=select_tail_width(t)
    count=(t-1)//b
    e=key_width(count)
    return base_dimension(j)+int(j in alternate(b,e)[2])


def tail_interval_quotes(lo,hi,b):
    first,last=(lo-1)//b,(hi-1)//b
    if first==last:
        return tail_quote(lo,b),tail_quote(hi,b)
    e0,e1=key_width(first),key_width(last)
    low,_,_=alternate(b,e0)
    high,prefix,_=alternate(b,e1)
    low=(*low,*((0,)*(len(high)-len(low))))
    blocks=tuple(aligned_blocks(first,last))
    min_body=min(weighted_count(m,low) for m,k in blocks)
    max_body=max(weighted_count(m,high)+prefix[k] for m,k in blocks)
    return 2*e0+3+min_body,2*e1+2+b+max_body

def width_additions(q,T,C,L,depth):
    resource=min(L-T-1,L-C)
    old_prefix=sharp_tail_endpoint(q,T,C,L)
    lengths=[]
    for ell in range((old_prefix+1).bit_length(),q):
        start=max(old_prefix+1,1<<(ell-1))
        stop=(1<<ell)-1
        widths=tuple(factor*ell for factor in _WIDTH_FACTORS if factor!=11)
        b0=11*ell
        def walk(lo,hi,remaining):
            base_min,base_max=tail_interval_quotes(lo,hi,b0)
            if base_max<=resource:
                return
            options=tuple(tail_interval_quotes(lo,hi,b) for b in widths)
            if all(candidate_min>resource for candidate_min,_ in options):
                return
            if base_min>resource and any(candidate_max<=resource for _,candidate_max in options):
                lengths.append((lo,hi))
                return
            if lo==hi or not remaining:
                for t in (lo,) if lo==hi else (lo,hi):
                    if baseline_tail_cap(t)>resource>=optimized_tail_cap(t):
                        lengths.append((t,t))
                return
            mid=(lo+hi)//2
            walk(lo,mid,remaining-1)
            walk(mid+1,hi,remaining-1)
        walk(start,stop,depth)
    assert all(x[1]<y[0] for x,y in zip(lengths,lengths[1:]))
    return tuple(lengths)

@cache
def guarded_records():
    if not __debug__:
        return ()
    try:
        return tuple((record,verify_rows(record)) for record in records())
    except (AssertionError, ArithmeticError, ValueError):
        return ()


def conditional_offer(n):
    if not __debug__ or n.bit_length() not in range(211,219):
        return None
    for record,rows in guarded_records():
        q=record['q']
        b,rest=divmod(n,1<<q)
        if not record['bmin']<=b<=52:
            continue
        _,H,_,T,C,R,floor=rows[b-record['bmin']]
        if rest<=literal_suffix_limit(q,T,C,floor):
            tail_bill=rest
            tail_kind='literal'
        else:
            if rest>=1<<(q-1):
                continue
            assert rest>=65536
            tail_bill=optimized_tail_cap(rest)
            if tail_bill>min(floor-T-1,floor-C):
                continue
            tail_kind='coded'
        actual_R=R+rest if tail_kind=="coded" else R
        if T+tail_bill>=floor or C+tail_bill>floor or actual_R>n:
            continue
        d,h,A=(record[x] for x in ('d','h','A'))
        coeff,initial=parameters(record)
        columns,_=choose(q,d,h,A,coeff,initial)
        order=(*range(A),*range(d,d+h-A),*range(A,d),*range(d+h-A,q))
        return (floor,floor,n),(T+tail_bill,C+tail_bill,actual_R),(b,H,d,tuple(columns[j] for j in order),rest,tail_kind)
    return None


_PRIOR_CODED_POWERS={
    205: (199, 199, 199, 199, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200),
    206: (200, 200, 200, 200, 200, 200, 200, 201, 201, 201, 201, 201, 201, 201),
    207: (200, 200, 200, 200, 201, 201, 201, 201, 201, 201, 201, 201, 201),
    208: (201, 201, 201, 201, 201, 201, 201, 201, 201, 201, 202, 202, 202),
    209: (201, 201, 201, 201, 201, 202, 202, 202, 202, 202, 202, 202),
    210: (203, 203, 203, 203, 203, 203, 203, 204, 204, 204, 204, 204),
    211: (203, 204, 204, 204, 204, 204, 204, 204, 204, 204, 204, 204),
    212: (202, 203, 203, 203, 203, 203, 203, 203, 203, 203, 203),
}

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
    print("q width-upgraded-heads added-certified-blocks total-new-lengths")
    for row in records():
        q=row['q']
        result=[]
        for b,_,_,T,C,R,L in verify_rows(row):
            intervals=width_additions(q,T,C,L,10)
            budget=min(L-T-1,L-C)
            assert all(optimized_tail_cap(t)<=budget<baseline_tail_cap(t)
                       for limits in intervals for t in limits)
            result.append((len(intervals),sum(y-x+1 for x,y in intervals)))
        print(q,sum(n>0 for n,_ in result),sum(n for n,_ in result),sum(k for _,k in result))
    print("p/r lower-endpoint-ppm upper-endpoint-ppm")
    for (p,d),values in sorted(endpoints_ppm.items()):
        print(f"{p}/{d}",*values)
