from math import ceil
from random import Random

import replay as old
from compact_mixed_radix_pools_replay import LOG2, compare as incumbent, overhead


MAX_PACKET_BITS = 1<<17


def aggregate_width(pools):
    extra_lo=sum(count*overhead(width)[0] for width,count in pools)
    extra_hi=sum(count*overhead(width)[1] for width,count in pools)
    low=ceil(extra_lo/LOG2[1])
    high=ceil(extra_hi/LOG2[0])
    if low==high:
        return sum(width*count for width,count in pools)+low
    product=1
    for width,count in pools:
        product*=pow((1<<width)+1,count)
    return (product-1).bit_length()


def pack_tree(radices,digits,start,stop):
    if start==stop:
        return 0,1
    if start+1==stop:
        return digits[start],radices[start]
    middle=(start+stop)//2
    left,left_range=pack_tree(radices,digits,start,middle)
    right,right_range=pack_tree(radices,digits,middle,stop)
    return left*right_range+right,left_range*right_range


def range_tree(radices,start,stop):
    if start==stop:
        return 1,None,None
    if start+1==stop:
        return radices[start],None,None
    middle=(start+stop)//2
    left=range_tree(radices,start,middle)
    right=range_tree(radices,middle,stop)
    return left[0]*right[0],left,right


def unpack(value,tree,output):
    size,left,right=tree
    assert 0<=value<size
    if left is None:
        if size>1:
            output.append(value)
        return
    u,v=divmod(value,right[0])
    unpack(u,left,output)
    unpack(v,right,output)


def compare(n):
    _,before,selected=incumbent(n)
    if selected is None:
        return before,before,None
    pools,_,_,frames=selected
    exact=aggregate_width(pools)
    plain=sum(b*k for b,k in pools)
    if exact>MAX_PACKET_BITS or exact>=plain+frames:
        return before,before,None
    proposal=before[0],before[1]-(plain+frames-exact),before[2]
    return before,proposal,(pools,plain+frames,exact)


def verify_physical():
    rng=Random(9814)
    cases=((),((6,1024),(11,66)),((6,2048),(7,96)),
           ((6,2048),(11,136)),((8,250),(12,425)))
    check_fields=check_bits=0
    for pools in cases:
        radices=tuple((1<<b)+1 for b,n in pools for _ in range(n))
        tree=range_tree(radices,0,len(radices))
        width=aggregate_width(pools)
        assert width==(tree[0]-1).bit_length()
        for values in ([0]*len(radices),[p-1 for p in radices],
                       [rng.randrange(p) for p in radices]):
            value,product=pack_tree(radices,values,0,len(radices))
            assert product==tree[0] and value<1<<width
            recovered=[]
            unpack(old.integer(old.bits(value,width),0,width),tree,recovered)
            assert recovered==values
            check_fields+=len(values)
            check_bits+=width
    return len(cases),check_fields,check_bits


if __name__=='__main__':
    print('mixed radix aggregate physical cases, digits and bits',*verify_physical())
    samples=sorted(set(range(1512,380000,7129))|{345480,352646,359812,366978})
    strict=0
    for n in samples:
        before,best,record=compare(n)
        assert before[0]==best[0] and before[2]==best[2] and before[1]>=best[1]
        if record:
            strict+=1
            print('mixed radix aggregate complete wire witness',n,before,best,record)
    assert strict
    print('mixed radix aggregate sample and strict C',len(samples),strict)
