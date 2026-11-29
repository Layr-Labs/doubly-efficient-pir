from collections import Counter
from fractions import Fraction
from functools import lru_cache
from random import Random

import replay as old
from compact_exact_state_replay import frame_count
from compact_span_coded_suffix_replay import compare as incumbent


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


def compare(n):
    _,before,plan=incumbent(n)
    if plan is None:
        return before,before,None
    head,_,suffix_width,path=plan
    width,dimension,rank=head[:3]
    head_fields=1<<(dimension-rank)
    counts=Counter({width:head_fields})
    previous=frame_count(width,head_fields)
    for dim,mode in path:
        if mode is None:
            continue
        fields=1<<(dim-mode[0])
        counts[suffix_width]+=fields
        previous+=frame_count(suffix_width,fields)
    pools=tuple(sorted(counts.items()))
    combined,separate=pooled_counts(pools)
    assert combined<=separate<=previous
    if combined==previous:
        return before,before,None
    return before,(before[0],before[1]-previous+combined,before[2]),(
        pools,previous,separate,combined,
    )


if __name__=='__main__':
    print('span mixed radix exact cutoffs and monotone cases',verify_cutoffs(),verify_monotone())
    print('span mixed radix physical packets, digits and bits',*verify_physical())
    cases={(b<<q)+off for b,q in ((15,25),(10,26),(12,26))
           for off in (131072,163840,196608,229376,262144,294912,327680)}
    strict=beyond=0
    for n in sorted(cases):
        before,after,record=compare(n)
        assert before[0]==after[0] and before[2]==after[2] and after[1]<=before[1]
        if record:
            strict+=1
            beyond+=record[-1]<record[-2]
            print('span mixed radix complete wire witness',n,before,after,record)
    assert strict and beyond
    print('span mixed radix sample, strict C and beyond separate',len(cases),strict,beyond)
