from bisect import bisect_left
from functools import lru_cache


def bits(x,w):
    return [(x>>j)&1 for j in range(w)]


def integer(state,start,width):
    assert 0<=start<=len(state)-width
    return sum(state[start+j]<<j for j in range(width))


def common_prefix(left, right, width):
    return width-(left^right).bit_length()


def key_width(m):
    return max(1,(m-1).bit_length())


def directory_fits(m,b,k):
    a=key_width(m)
    r=k.bit_length()
    return 2*r-1+m+r*((m-1)//a)<=b*k


def bucket_shape(m,k):
    a=max(1,((m-1)//k).bit_length())
    buckets=(m-1)//(1<<a)+1
    assert 1<=buckets<=k
    return a,buckets


def body_cap(m,b,k):
    e=key_width(m)
    if not k:
        return b
    if k==m:
        return 0
    r=k.bit_length()
    if directory_fits(m,b,k):
        return b+e+r
    a,_=bucket_shape(m,k)
    return b+2*(a+r)+5*min(r,a+1)


def upper_class(m,b,fields,rho,h=None):
    e=max(1,(m-1).bit_length())
    lower=1<<(rho-1)
    upper=min(m-1,(1<<rho)-1)
    gate=(2*rho-1+m+rho*((m-1)//e)+b-1)//b
    if h is None:
        return 2*rho+fields*(b+e+rho) if max(lower,gate)<=upper else 0
    lower=max(lower,(m+(1<<h)-1)>>h)
    upper=min(upper,gate-1)
    if h>1:
        upper=min(upper,(m-1)>>(h-1))
    if lower>upper:
        return 0
    buckets=(m+(1<<h)-1)>>h
    rho_local=min(upper,1<<h).bit_length()
    return 2*rho+fields*(b+min(2,buckets-1)*rho+2*h+5*rho_local)


@lru_cache(maxsize=65536)
def right_probe_bound(m,b,fields):
    if not fields:
        return 0
    e=max(1,(m-1).bit_length())
    value=max(1+fields*b,2*m.bit_length())
    for rho in range(1,e+1):
        value=max(value,upper_class(m,b,fields,rho))
        for h in range(1,e+1):
            value=max(value,upper_class(m,b,fields,rho,h))
    return value


def direct_right_probe_bound(m,b,fields):
    if not fields:
        return 0
    e=max(1,(m-1).bit_length())
    value=max(1+fields*b,2*m.bit_length())
    for k in range(1,m):
        rho=k.bit_length()
        if 2*rho-1+m+rho*((m-1)//e)<=k*b:
            lookup=e+rho
        else:
            h=max(1,((m-1)//k).bit_length())
            buckets=(m+(1<<h)-1)>>h
            lookup=min(2,buckets-1)*rho+2*h+5*min(k,1<<h).bit_length()
        value=max(value,2*rho+fields*(b+lookup))
    return value



def codec(values,b):
    m=len(values)
    a=key_width(m)
    B=1<<b
    positions=[j for j,value in enumerate(values) if value==B]
    k=len(positions)
    state=[int(k>0)]
    if k:
        gamma_width=k.bit_length()
        state += [0]*(gamma_width-1)+bits(k,gamma_width)[::-1]
        if k==m:
            pass
        elif directory_fits(m,b,k):
            bitmap=[int(x==B) for x in values]
            state.extend(bitmap)
            seen=0
            for start in range(a,m,a):
                seen+=sum(bitmap[start-a:start])
                state.extend(bits(seen,gamma_width))
        else:
            bucket_bits,buckets=bucket_shape(m,k)
            step=1<<bucket_bits
            groups=[[] for _ in range(buckets)]
            for pos in positions:
                group,offset=divmod(pos,step)
                groups[group].append(offset)
            seen=0
            for group in groups[:-1]:
                seen+=len(group)
                state.extend(bits(seen,gamma_width))
            for group in groups:
                n=len(group)
                width=2*bucket_bits-1
                records=[None]*n

                def pack(lo,hi):
                    if hi-lo<=1:
                        return
                    mid=(lo+hi)//2
                    key=group[mid]
                    block=bits(key,bucket_bits)
                    common=max((common_prefix(group[j],key,bucket_bits)
                                for j in (lo,hi) if 0<=j<n),default=0)
                    block += [1]*common+[0]*(bucket_bits-1-common)
                    records[mid]=block
                    pack(lo,mid)
                    pack(mid,hi)

                pack(-1,n)
                for record in records:
                    assert len(record)==width
                    state.extend(record)
    for value in values:
        assert 0<=value<=B
        if value!=B:
            state+=bits(value,b)
    size=len(values)*b+1
    assert len(state)<=size
    state += [0]*(size-len(state))

    def open_query():
        header_probes=0

        def header_probe(address):
            nonlocal header_probes
            assert 0<=address<len(state)
            header_probes+=1
            return state[address]

        count=0
        base=1
        if header_probe(0):
            while not header_probe(base):
                base+=1
            gamma_zeros=base-1
            base+=1
            count=1
            for offset in range(gamma_zeros):
                count=2*count+header_probe(base+offset)
            base+=gamma_zeros
        assert header_probes<=2*a+2

        def at(j):
            cost=0

            def probe(address):
                nonlocal cost
                assert 0<=address<len(state)
                cost+=1
                return state[address]

            def payload(address):
                return sum(probe(address+bit)<<bit for bit in range(b))

            if not count:
                return payload(base+b*j),cost

            if count==m:
                return B,cost

            if directory_fits(m,b,count):
                if probe(base+j):
                    return B,cost
                group=j//a
                r=count.bit_length()
                directory=base+m
                first=directory+r*((m-1)//a)
                prefix=0
                if group:
                    start=directory+r*(group-1)
                    prefix=sum(probe(start+t)<<t for t in range(r))
                prefix+=sum(probe(base+t) for t in range(group*a,j))
                return payload(first+b*(j-prefix)),cost

            h,buckets=bucket_shape(m,count)
            group,local=divmod(j,1<<h)
            rho=count.bit_length()

            def rank(boundary):
                if not boundary:
                    return 0
                if boundary==buckets:
                    return count
                return sum(probe(base+(boundary-1)*rho+t)<<t for t in range(rho))

            prefix=rank(group)
            n=rank(group+1)-prefix
            records=base+(buckets-1)*rho
            stride=2*h-1
            first=records+stride*count
            here=records+stride*prefix
            lo,hi=-1,n
            tracked=None
            s=r=0

            while hi-lo>1:
                mid=(lo+hi)//2
                address=here+stride*mid

                def key_bit(offset):
                    return probe(address+h-1-offset)

                def threshold(depth):
                    return int(depth==0) if depth in (0,h) else probe(address+h+depth-1)

                def compare(start):
                    for offset in range(start,h):
                        x=key_bit(offset)
                        y=(local>>(h-1-offset))&1
                        if x!=y:
                            return x-y,offset
                    return 0,h

                closer=None
                both=lo>=0 and hi<n
                if both:
                    closer=hi if key_bit(r) else lo
                if tracked is None:
                    sign,s=compare(0)
                    tracked=mid
                else:
                    if both and closer!=tracked:
                        relation=(r>s)-(r<s)
                    elif not threshold(s):
                        relation=-1
                    else:
                        relation=threshold(s+1)

                    if relation<0:
                        sign=1 if tracked==lo else -1
                    elif relation>0:
                        sign=-1 if tracked==lo else 1
                        tracked=mid
                    else:
                        sign,s=compare(s)
                        tracked=mid

                if not sign:
                    return B,cost
                if sign<0:
                    lo=mid
                    retained=hi
                else:
                    hi=mid
                    retained=lo
                if lo>=0 and hi<n:
                    if not both or retained==closer:
                        while threshold(r+1):
                            r+=1
            return payload(first+b*(j-prefix-hi)),cost

        return header_probes,at

    return state,open_query


def codec_with_singleton(values,width):
    count=len(values)
    assert count>0
    if not count&1:
        return codec(values,width)
    raw=values[-1]
    assert 0<=raw<1<<width
    if count>1:
        prefix,open_packed=codec(values[:-1],width)
    else:
        prefix=[]
        open_packed=None
    start=len(prefix)
    assert start==width*(count-1)+bool(open_packed)
    state=prefix+bits(raw,width)

    def open_query():
        if open_packed is None:
            header=0
            read_packed=None
        else:
            header,read_packed=open_packed()

        def read(i):
            assert 0<=i<count
            return (integer(state,start,width),width) if i==count-1 else read_packed(i)

        return header,read

    return state,open_query


def codec_with_small_blocks(values,width):
    count=len(values)
    assert count>0
    prefix_count=count-(count&3)
    pair=bool(count&2)
    singleton=bool(count&1)
    if prefix_count:
        state,open_packed=codec(values[:prefix_count],width)
    else:
        state=[]
        open_packed=None
    pair_offset=len(state)
    if pair:
        state=state+bits(values[prefix_count],width+1)
    singleton_offset=len(state)
    if singleton:
        assert values[-1]<1<<width
        state=state+bits(values[-1],width)
    assert len(state)==prefix_count*width+bool(prefix_count)+(width+1)*pair+width*singleton

    def open_query():
        if open_packed is None:
            header=0
            read_packed=None
        else:
            header,read_packed=open_packed()

        def read(i):
            assert 0<=i<count
            if i<prefix_count:
                return read_packed(i)
            if pair and i==prefix_count:
                return integer(state,pair_offset,width+1),width+1
            assert singleton and i==count-1
            return integer(state,singleton_offset,width),width

        return header,read

    return state,open_query


def codec_with_omissions(values,width,omitted):
    assert all(0<=i<len(values) for i in omitted)
    skips=set(omitted)
    packed=[value for i,value in enumerate(values) if i not in skips]
    state,open_packed=codec(packed,width)

    def open_query():
        header,read_packed=open_packed()

        def read(i):
            assert i not in skips and 0<=i<len(values)
            return read_packed(i-bisect_left(omitted,i))

        return header,read

    return state,open_query
