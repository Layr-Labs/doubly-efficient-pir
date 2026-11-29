"""Canonical fixed-count packets for the compacted ranked head."""

def width_bits(u, bits):
    return [(u>>j)&1 for j in range(bits)]


def wire_integer(bits, start, width):
    return sum(bits[start+i]<<i for i in range(width))


def pack(values,b):
    K=len(values)
    if not K:
        return []
    e=(K-1).bit_length()
    assert b>=e+2
    B=1<<b
    keys=[i for i,x in enumerate(values) if x==B]
    count=len(keys)
    assert all(0<=x<=B for x in values)
    packet=[int(count!=0)]
    if count:
        rho=count.bit_length()
        packet.extend([0]*(rho-1))
        packet.extend(reversed(width_bits(count,rho)))
        for i in keys:
            packet.extend(width_bits(i,e))
    for x in values:
        if x!=B:
            packet.extend(width_bits(x,b))
    assert len(packet)<=b*K+1
    packet.extend([0]*(b*K+1-len(packet)))
    return packet


def unpack(packet,K,b):
    if not K:
        assert not packet
        return []
    assert len(packet)==b*K+1
    e=(K-1).bit_length()
    offset=1
    keys=set()
    if packet[0]:
        while not packet[offset]:
            offset+=1
        rho=offset
        count=1
        offset+=1
        for j in range(rho-1):
            count=2*count+packet[offset+j]
        offset+=rho-1
        assert 1<=count<=K
        keys={wire_integer(packet,offset+j*e,e) for j in range(count)}
        assert len(keys)==count and max(keys)<K
        offset+=count*e
    decoded=[]
    B=1<<b
    for i in range(K):
        if i in keys:
            decoded.append(B)
        else:
            decoded.append(wire_integer(packet,offset,b))
            offset+=b
    assert not any(packet[offset:])
    return decoded


from random import Random

from replay import (
    exact_raw_count, generator, global_omitted_codec, elimination, sign,
    union_head_prices, union_omissions,
)


def canonical_head_prices(n):
    _, incumbent, geometry = union_head_prices(n)
    q=geometry[0]
    return incumbent,(incumbent[0],incumbent[1]-q+1,incumbent[2])


def verify_physical():
    random=Random(1294)
    full=deficient=sentinels=0
    for q,d,b in ((4,2,8),(6,2,12),(7,3,14),(8,3,16)):
        M=1<<q
        Q=(1<<b)+1
        syndrome,omitted,E,cols=union_omissions(q,d)
        code,raw=generator(q,d)
        assert exact_raw_count(q,d)==E==len(raw)
        for words in ([1]*M,[0,1]+[0]*(M-2),[random.randrange(Q-1) for _ in range(M)]):
            state,open_query=global_omitted_codec(words,b,omitted)
            assert len(state)==q+b*(M-len(omitted))
            for y in range(M):
                if len(elimination([c for j,c in enumerate(cols) if y>>j&1],d))<d:
                    assert y in raw
                    deficient+=1
                    continue
                indices=[f for f in range(M) if all(sign(f,a&y)==sign(syndrome,j) for j,a in enumerate(code))]
                K=M>>d
                assert len(indices)==K and not set(indices).intersection(omitted)
                label_charge,read,missing=open_query()
                canonical=[]
                right_charge=label_charge
                for f in indices:
                    index,charge=read(f)
                    right_charge+=charge
                    canonical.append(index+int(index>=missing))
                packet=pack(canonical,b)
                recovered=unpack(packet,K,b)
                assert recovered==canonical
                assert len(packet)==b*K+1 and right_charge==b*K+q
                sentinels+=sum(value==Q-1 for value in canonical)
                for x in (0,M-1,random.randrange(M)):
                    i=x^y
                    result=sum(sign(i,f)*value for f,value in zip(indices,recovered,strict=True))*pow(K,-1,Q)
                    result-=sum(sign(syndrome,j)*words[x^(y&((M-1)^a))]
                                for j,a in enumerate(code[1:],1))
                    assert result%Q==words[i]
                    full+=1
    assert full and deficient and sentinels
    print('canonical head full targets, deficient masks and sentinels',full,deficient,sentinels)


if __name__=='__main__':
    verify_physical()
    for n in (65536,70331,76145,130643,524289):
        incumbent,new=canonical_head_prices(n)
        assert incumbent[1]>new[1]
        print('canonical ranked head witness',n,incumbent,new)
    sample=[canonical_head_prices(n) for n in range(65536,131072,193)]
    assert all(old[1]>new[1] for old,new in sample)
    print('canonical head composed sample, strict communication and maximum',len(sample),len(sample),
          max(old[1]-new[1] for old,new in sample))
