from atlas_moments import certificate_cli, verify_native

from collections import defaultdict
from random import Random

import extended_coset_replay as joined
import replay as parent


def selected_geometry(n):
    _,price,mode=joined.choose(n)
    if mode is None:
        _,_,mode=parent.final_coset_prices(n,joined.existing_rows())
        rows=joined.existing_rows()
    else:
        rows=joined.extra_rows()
    cubes=[]
    tail=n
    if mode is not None:
        q,b=mode
        d,_,_,_=rows[q]
        cubes.append((b,q,d))
        tail=max(0,n-(b<<q))
    words=tail//parent.WIDTH
    for q in reversed(range(words.bit_length())):
        if words>>q&1:
            d,_=parent.default_coset_params(q)
            cubes.append((parent.WIDTH,q,d))
    return price,cubes


def combine_wire(cubes):
    by_width=defaultdict(int)
    separate=0
    for b,q,d in cubes:
        K=1<<(q-d)
        by_width[b]+=K
        separate+=parent.packet_wire_bits(b,K)
    merged=sum(parent.packet_wire_bits(b,K) for b,K in by_width.items())
    assert merged<=separate
    return separate,merged


def compare(n):
    old,cubes=selected_geometry(n)
    previous,new=combine_wire(cubes)
    return old,(old[0],old[1]-previous+new,old[2]),cubes


def packet(width,records):
    return [parent.pack_block(records[i:i+1024],width) for i in range(0,len(records),1024)]


def read_packets(width,K,packets):
    return [v for i,raw in enumerate(packets)
            for v in parent.unpack_block(raw,min(1024,K-1024*i),width)]


def physical():
    random=Random(71933)
    groups=fields=arrays=0
    for case in range(60):
        component=[]
        expected=defaultdict(list)
        for i in range(1+case%9):
            width=(12,13,19)[(i+case)%3]
            K=(0,1,31,128,512,701,1023,1024,2048)[(i+case)%9]
            values=[random.randrange(1<<width) for _ in range(K)]
            values[::11]=[1<<width]*((K+10)//11)
            component.append((width,values))
            expected[width].extend(values)
        for width,values in sorted(expected.items()):
            shifted=packet(width,values)
            assert sum(map(len,shifted))==parent.packet_wire_bits(width,len(values))
            assert read_packets(width,len(values),shifted)==values
            groups+=1
            fields+=len(values)
            arrays+=len(shifted)
        positions=defaultdict(int)
        returned={b:read_packets(b,len(v),packet(b,v)) for b,v in expected.items()}
        for b,values in component:
            start=positions[b]
            assert returned[b][start:start+len(values)]==values
            positions[b]+=len(values)
    print('coalesced packet physical width groups, fields and packet arrays',groups,fields,arrays)


if __name__=='__main__':
    verify_native(certificate_cli())
    physical()
    strict=largest=0
    witness=None
    lengths=set(range(2,65536,113))
    lengths.update((b<<q)+delta for q in (152,157,163,164) for b in (12,14,19)
                   for delta in (-503,-1,0,1,503,11269))
    for n in sorted(lengths):
        old,new,cubes=compare(n)
        delta=old[1]-new[1]
        assert delta>=0
        strict+=delta>0
        if delta>largest:
            largest=delta
            witness=n,old,new,cubes
    assert strict and largest
    print('coalesced width packet sample, strict C and largest saving',len(lengths),strict,largest)
    print('coalesced width packet witness',*witness)
