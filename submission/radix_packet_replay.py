from atlas_moments import certificate_cli, verify_native

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from random import Random

from coalesced_packet_replay import selected_geometry
from unary_packet_replay import wire


def log_two_interval():
    terms=40
    lower=sum((Fraction(2,(2*j+1)*3**(2*j+1)) for j in range(terms)),start=Fraction())
    upper=lower+Fraction(9,4*(2*terms+1)*3**(2*terms+1))
    return lower,upper


@lru_cache(maxsize=12)
def maximal_capacity(width):
    assert 12<=width<=23
    B=1<<width
    lo=sum((Fraction((-1)**(j+1),j*B**j) for j in range(1,9)),start=Fraction())
    hi=lo+Fraction(1,9*B**9)
    low_two,high_two=log_two_interval()
    K=low_two//hi
    assert K*hi<low_two and (K+1)*lo>high_two
    assert B//2<K<B
    return K


def radix_wire(width,count):
    K=maximal_capacity(width)
    return width*count+(count+K-1)//K


def encode_node(values,base):
    count=len(values)
    if count<=64:
        out=0
        for value in values:
            assert 0<=value<base
            out=base*out+value
        return out
    split=count//2
    return encode_node(values[:split],base)*base**(count-split)+encode_node(values[split:],base)


def decode_node(code,count,base,result):
    if count<=64:
        digits=[0]*count
        for i in range(count-1,-1,-1):
            code,digits[i]=divmod(code,base)
        assert code==0
        result.extend(digits)
        return
    split=count//2
    left,right=divmod(code,base**(count-split))
    decode_node(left,split,base,result)
    decode_node(right,count-split,base,result)


def write_frame(width,values):
    count=len(values)
    assert 1<=count<=maximal_capacity(width)
    value=encode_node(values,(1<<width)+1)
    length=width*count+1
    assert value<(1<<length)
    return value,length


def read_frame(width,count,frame):
    value,bits=frame
    assert bits==width*count+1 and 0<=value<(1<<bits)
    result=[]
    decode_node(value,count,(1<<width)+1,result)
    return result


def compare(n):
    old,cubes=selected_geometry(n)
    groups=defaultdict(int)
    separate_1024=0
    for b,q,d in cubes:
        count=1<<(q-d)
        groups[b]+=count
        separate_1024+=b*count+(count+1023)//1024
    coalesced_unary=sum(wire(b,count) for b,count in groups.items())
    radix=sum(radix_wire(b,count) for b,count in groups.items())
    assert radix<=coalesced_unary
    incumbent=(old[0],old[1]-separate_1024+coalesced_unary,old[2])
    new=(old[0],old[1]-separate_1024+radix,old[2])
    return incumbent,new,tuple(sorted(groups.items()))


def verify_physical():
    rng=Random(267482)
    field_count=packets=0
    for b in (12,13,14):
        K=maximal_capacity(b)
        base=(1<<b)+1
        assert base**K<1<<(b*K+1) and base**(K+1)>1<<(b*(K+1)+1)
        for count in (1,17,1024,K-1,K,K+1):
            for kind in range(3):
                values=([base-1]*count if kind==0 else
                        [0]*count if kind==1 else
                        [rng.randrange(base) for _ in range(count)])
                frames=[write_frame(b,values[i:i+K]) for i in range(0,count,K)]
                assert sum(bits for _,bits in frames)==radix_wire(b,count)
                recovered=[u for i,frame in enumerate(frames) for u in read_frame(b,min(K,count-i*K),frame)]
                assert recovered==values
                field_count+=count
                packets+=len(frames)
    print('exact radix physical frames and decoded residue count',packets,field_count)


if __name__=='__main__':
    verify_native(certificate_cli())
    verify_physical()
    print('maximal single-overhead capacities',*(maximal_capacity(b) for b in range(12,24)))
    strict=0
    for n in range(2,262144,389):
        old,new,_=compare(n)
        strict+=new[1]<old[1]
    print('radix communication sample and strict improvement',len(range(2,262144,389)),strict)
    for n in (12<<18,12<<30,13<<164):
        old,new,groups=compare(n)
        assert old[1]>new[1]
        print('radix width-capacity witness',n,old,new,groups)
