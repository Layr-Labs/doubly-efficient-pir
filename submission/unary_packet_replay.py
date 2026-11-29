from atlas_moments import certificate_cli, verify_native

from collections import defaultdict
from random import Random

from coalesced_packet_replay import compare


def bits(u,count):
    return [(u>>i)&1 for i in range(count)]


def take(packet,offset,count):
    return sum(packet[offset+i]<<i for i in range(count))


def capacity(width):
    return 1<<(width-1)


def wire(width,K):
    step=capacity(width)
    return width*K+(K+step-1)//step


def encode(width,values):
    K=len(values)
    assert 0<K<=capacity(width)
    e=(K-1).bit_length()
    B=1<<width
    positions=[i for i,u in enumerate(values) if u==B]
    out=[1]*len(positions)+[0]
    for i in positions:
        out.extend(bits(i,e))
    for u in values:
        if u!=B:
            assert 0<=u<B
            out.extend(bits(u,width))
    assert len(out)<=width*K+1
    out.extend([0]*(width*K+1-len(out)))
    return out


def decode(width,K,packet):
    assert 0<K<=capacity(width) and len(packet)==width*K+1
    count=packet.index(0)
    e=(K-1).bit_length()
    offset=count+1
    positions={take(packet,offset+i*e,e) for i in range(count)}
    assert len(positions)==count and all(0<=i<K for i in positions)
    offset+=count*e
    result=[]
    for i in range(K):
        if i in positions:
            result.append(1<<width)
        else:
            result.append(take(packet,offset,width))
            offset+=width
    assert not any(packet[offset:])
    return result


def compare_plans(n):
    _,old,cubes=compare(n)
    groups=defaultdict(int)
    for b,q,d in cubes:
        groups[b]+=1<<(q-d)
    previous=sum(b*K+(K+1023)//1024 for b,K in groups.items())
    new=sum(wire(b,K) for b,K in groups.items())
    assert new<=previous
    price=(old[0],old[1]-previous+new,old[2])
    return old,price,tuple(sorted(groups.items()))


def verify_packets():
    cases=fields=0
    rng=Random(621914)
    for width in (12,13,16):
        B=1<<width
        step=capacity(width)
        for K in (1,2,31,1024,1025,2048,step-1,step,step+1):
            for density in (0,1,2,4,K//2,K):
                special=set(rng.sample(range(K),min(density,K)))
                physical=[B if i in special else rng.randrange(B) for i in range(K)]
                packed=[]
                for start in range(0,K,step):
                    packed.append(encode(width,physical[start:start+step]))
                assert sum(map(len,packed))==wire(width,K)
                recovered=[u for i,p in enumerate(packed) for u in decode(width,min(step,K-i*step),p)]
                assert recovered==physical
                cases+=len(packed)
                fields+=K
    print('wider unary physical packets and canonical fields',cases,fields)


if __name__=='__main__':
    verify_native(certificate_cli())
    verify_packets()
    strict=0
    lengths=set(range(2,262144,389))
    lengths.update((b<<q)+d for b in (12,13,16,23) for q in (18,37,157,162,164) for d in (-1,0,1,65533))
    for n in sorted(lengths):
        old,new,_=compare_plans(n)
        strict+=new[1]<old[1]
    print('wider unary price sample and strict communication',len(lengths),strict)
    for n in (12<<18,13<<164):
        old,new,groups=compare_plans(n)
        assert old[1]>new[1]
        print('wider unary batch witness',n,old,new,groups)
