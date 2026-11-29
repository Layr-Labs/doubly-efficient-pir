from collections import Counter
from fractions import Fraction
from functools import lru_cache
from random import Random

import replay as old
from compact_exact_state_replay import frame_count
from compact_mixed_adaptive_components_replay import compare as incumbent
from compact_mixed_widths_replay import compare as mixed


def log_interval(z,terms):
    low=2*sum(z**(2*j+1)/(2*j+1) for j in range(terms))
    return low,low+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))


LOG2=log_interval(Fraction(1,3),60)


@lru_cache(maxsize=32)
def overhead(width):
    return log_interval(Fraction(1,(1<<(width+1))+1),8)


@lru_cache(maxsize=1024)
def extra_digits(a,k,b):
    al,au=overhead(a)
    bl,bu=overhead(b)
    lo=max(0,(LOG2[0]-k*au)//bu)
    hi=(LOG2[1]-k*al)//bl
    assert lo<=hi
    if lo==hi:
        return lo
    left=pow((1<<a)+1,k)
    Q=(1<<b)+1
    while lo<hi:
        j=(lo+hi+1)//2
        if left*pow(Q,j)<=1<<(a*k+b*j+1):
            lo=j
        else:
            hi=j-1
    return lo


def pooled_counts(pools):
    if not pools:
        return 0,0
    if len(pools)==1:
        (b,k),=pools
        B=extra_digits(b,0,b)
        frames=(k+B-1)//B
        return frames,frames
    (a,n),(b,m)=pools
    A,B=extra_digits(a,0,a),extra_digits(b,0,b)
    full,tail=divmod(n,A)
    small=full+bool(tail)
    capacity=full*extra_digits(a,A,b)+(extra_digits(a,tail,b) if tail else 0)
    remaining=max(0,m-capacity)
    return small+(remaining+B-1)//B,small+(m+B-1)//B


def shape(pools):
    if not pools:
        return
    (a,n),*other=pools
    A=extra_digits(a,0,a)
    if not other:
        for j in range(0,n,A):
            yield ((a,min(A,n-j)),)
        return
    (b,m),=other
    B=extra_digits(b,0,b)
    for j in range(0,n,A):
        k=min(A,n-j)
        extra=min(m,extra_digits(a,k,b))
        m-=extra
        yield ((a,k),(b,extra)) if extra else ((a,k),)
    for j in range(0,m,B):
        yield ((b,min(B,m-j)),)


def compare(n):
    _,before,adaptive=incumbent(n)
    _,original,plan=mixed(n)
    if plan is None or (adaptive is None and before!=original):
        return before,before,None
    changed={(q,b) for q,b,_,_ in adaptive[-1]} if adaptive else set()
    by_width=Counter()
    previous_frames=0
    for q,b,mode in plan[-1]:
        if mode is None:
            continue
        rank=(4 if q==15 else 3) if (q,b) in changed else mode[0]
        K=1<<(q-rank)
        by_width[b]+=K
        previous_frames+=frame_count(b,K)
    pools=tuple(sorted(by_width.items()))
    actual,separate=pooled_counts(pools)
    assert actual<=separate<=previous_frames
    if actual==previous_frames:
        return before,before,None
    return before,(before[0],before[1]-previous_frames+actual,before[2]),(
        pools,previous_frames,separate,actual,
    )


def verify_cutoffs():
    checked=0
    for a in (6,8,10,12):
        A=extra_digits(a,0,a)
        for b in (6,8,10,12):
            if b<a:
                continue
            for k in (0,A//2,A):
                j=extra_digits(a,k,b)
                left=pow((1<<a)+1,k)
                right=pow((1<<b)+1,j)
                assert left*right<=1<<(a*k+b*j+1)
                assert left*right*((1<<b)+1)>1<<(a*k+b*(j+1)+1)
                checked+=1
    return checked


def verify_monotone():
    checked=0
    for a,b in ((6,7),(6,10),(8,12)):
        for n in range(1,135,3):
            for m in range(1,275,9):
                pools=((a,n),(b,m))
                value=pooled_counts(pools)[0]
                reduced_a=((a,n-1),(b,m)) if n>1 else ((b,m),)
                reduced_b=((a,n),(b,m-1)) if m>1 else ((a,n),)
                assert pooled_counts(reduced_a)[0]<=value
                assert pooled_counts(reduced_b)[0]<=value
                assert sum(1 for _ in shape(pools))==value
                checked+=1
    return checked


def verify_physical():
    rng=Random(240021)
    frames=digits=bits=0
    examples=(((6,1024),(11,66)),((6,128),(8,512)),((8,190),(10,300)),
              ((10,134),(15,40)),((6,200),),((12,257),))
    for pools in examples:
        values={b:[1<<b]+[rng.randrange((1<<b)+1) for _ in range(k-1)] for b,k in pools}
        inputs={b:iter(seq) for b,seq in values.items()}
        output={b:[] for b,_ in pools}
        packets=0
        for runs in shape(pools):
            order=[b for b,k in runs for _ in range(k)]
            count=sum(order)+1
            packed=0
            for b in order:
                packed=packed*((1<<b)+1)+next(inputs[b])
            assert packed<1<<count
            value=old.integer(old.bits(packed,count),0,count)
            extracted=[]
            for b in reversed(order):
                value,digit=divmod(value,(1<<b)+1)
                extracted.append(digit)
            assert value==0
            for b,digit in zip(order,reversed(extracted),strict=True):
                output[b].append(digit)
            packets+=1
            digits+=len(order)
            bits+=count
        assert output==values and packets==pooled_counts(pools)[0]
        frames+=packets
    return frames,digits,bits


if __name__=='__main__':
    print('mixed radix exact cutoffs and count monotonicity',verify_cutoffs(),verify_monotone())
    print('mixed radix physical packets, digits and bits',*verify_physical())
    samples=sorted(set(range(1512,380000,7129))|{345480,352646,359812,366978})
    strict=pooled=0
    for n in samples:
        before,best,evidence=compare(n)
        assert before[0]==best[0] and before[2]==best[2] and before[1]>=best[1]
        if evidence:
            strict+=1
            pooled+=evidence[-1]<evidence[-2]
            print('mixed radix complete wire witness',n,before,best,evidence)
    assert strict and pooled
    print('mixed radix sample, strict C and pooling beyond separate',len(samples),strict,pooled)
