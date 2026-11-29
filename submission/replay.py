from bisect import bisect_left
from fractions import Fraction
from functools import cache, lru_cache
from random import Random
from bisect import bisect_left
from pathlib import Path
import json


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


def global_dc_codec(words,b):
    return global_omitted_codec(words,b,(0,))


def global_omitted_codec(words,b,removed):
    M=len(words)
    q=M.bit_length()-1
    B=1<<b
    assert M==1<<q and q<=b and removed
    excluded=set(removed)
    stored=[u for f,u in enumerate(walsh(words,B+1)) if f not in excluded]
    seen=set(stored)
    label=next(a for a in range(M) if a not in seen)
    state=bits(label,q)
    for value in stored:
        state.extend(bits(value-int(value>label),b))
    assert len(state)==q+b*(M-len(removed))

    def open_query():
        label=integer(state,0,q)

        def read(f):
            i=bisect_left(removed,f)
            assert 0<=f<M and (i==len(removed) or removed[i]!=f)
            return integer(state,q+b*(f-i),b),b

        return q,read,label

    return state,open_query


def sign(a,b):
    return 1-2*((a&b).bit_count()&1)


def walsh(data,Q):
    copy=data[:]
    h=1
    while h<len(copy):
        for start in range(0,len(copy),2*h):
            for j in range(start,start+h):
                a,b=copy[j],copy[j+h]
                copy[j]=(a+b)%Q
                copy[j+h]=(a-b)%Q
        h*=2
    return copy


def base_dimension(q):
    d=0
    while 4**(d+1)*3**q<=4**q:
        d+=1
    return d


def head_prices(q,b,d):
    e=max(1,q)
    extra=2*(e+1)+5*((e+2)//2)
    raw=((1<<d)-1)*3**q//(1<<q)
    K=1<<(q-d)
    return b*raw+(b+extra)*K,b*raw+(b+1)*K


def head_dimension(q,b):
    d=base_dimension(q)
    normal=head_prices(q,b,d)
    raised=head_prices(q,b,d+1)
    if raised[1]<=normal[1] and raised<normal:
        return d+1
    return d


def generator(q,d=None):
    if d is None:
        d=base_dimension(q)
    words=[0]*(1<<d)
    for j in range(q):
        partial=[0]+[1<<(j-word.bit_count()) for word in words[1:]]
        scores=walsh(partial,1<<(q+d+3))
        modulus=1<<(q+d+3)
        scores=[x if x<modulus//2 else x-modulus for x in scores]
        c=min(range(1<<d),key=lambda v:(scores[v],v))
        if q<=16:
            old=min(range(1<<d),key=lambda v:(sum(1<<(j+1-((v&a).bit_count()&1)-words[a].bit_count())
                                               for a in range(1,1<<d)),v))
            assert c==old
        for h in range(1,1<<d):
            words[h]|=((c&h).bit_count()&1)<<j
    assert len(set(words))==1<<d
    E=set()
    repeated=0
    N=1<<q
    for a in words[1:]:
        u=N-1-a
        repeated+=1<<u.bit_count()
        j=u
        while True:
            E.add(j)
            if not j:
                break
            j=(j-1)&u
    assert repeated*2**q<=(2**d-1)*3**q
    return tuple(words),E


def constants():
    F=Fraction
    obj=json.loads(Path(__file__).with_name('bounds.json').read_text())
    power=obj['resources'][0]['bound']['args'][0]['power']
    alpha=F(int(power['numerator']),int(power['denominator']))
    lower=F(7633673516312465891798123406120530793166580938040326904271028005,
            9632623500983970158439143346154712425924639678645437237313009297)
    def series(k):
        z=F(k-1,k+1)
        l=2*sum(z**(2*i+1)/(2*i+1) for i in range(260))
        return l,l+2*z**521/(521*(1-z*z))
    l2,u2=series(2)
    l3,u3=series(3)
    assert lower<l3/(2*u2)<u3/(2*l2)<alpha<F(9,10)
    assert alpha.numerator*lower.denominator-alpha.denominator*lower.numerator==1
    assert alpha.denominator+lower.denominator>10**64-1
    print('directed logarithm and neighboring fractions passed')


def record_width(n):
    ell=n.bit_length()
    return ell*(11 if ell>=17 else 2)


def compare_probe_caps():
    assert 2**19<3**12
    assert 11**19*15**24<60**19*4**24
    for ell in (17,18):
        assert 2**(ell-1)-1>=2*ell*(2**(ell//2)+1)
        assert (2**(ell-1)-1)>=121*2*ell
    cases=0
    for ell in (*range(17,65),80,100,180):
        for n in (1<<(ell-1),(1<<(ell-1))+1,3<<(ell-2),(1<<ell)-1):
            m0=(n-1)//(2*ell)
            m1=(n-1)//record_width(n)
            e0,e1=key_width(m0),key_width(m1)
            assert 2*e0>=ell and e1<=e0
            assert 60*m1<=11*m0 and m0>=256
            G=lambda e:4*(e+1)+10*((e+2)//2)
            assert 7*(33*ell+G(e1))<=25*(6*ell+G(e0))
            assert (33*ell+G(e1))*4*21<=15*20*(6*ell+G(e0))
            cases+=1
    print('exact wider record bound checks',cases)


def check():
    rng=Random(441780)
    world=queries=packed_with=packed_without=trailing=0
    for n in (2,3,9,18,41,66,128,700,963,35017,65535,65536,131073,262161):
        l=n.bit_length()
        b=best_local_width(n)
        m=(n-1)//b
        Q=(1<<b)+1
        for example in range(3):
            D=[rng.randrange(1<<b) for _ in range(m)] if example else [i&1 for i in range(m)]
            force_sentinel=example==2 and m>=2
            if force_sentinel:
                D=[1,(1<<b)-1]+[0]*(m-2)
            tail=[rng.randrange(2) for _ in range(n-b*m)]
            left=[bit for digit in D for bit in bits(digit,b)]+tail
            assert len(left)==n
            actual_tail=[integer(left,b*m+j,1) for j in range(len(tail))]
            assert actual_tail==tail and 1<=len(actual_tail)<=b
            trailing+=len(actual_tail)
            chunks=[]
            all_residues=[]
            start=0
            for q in reversed(range(m.bit_length())):
                if not m>>q&1:
                    continue
                values=D[start:start+(1<<q)]
                C,E=generator(q,local_rank_plan(q,b,key_width(m))[2])
                chunks.append((start,q,values,C,E))
                all_residues.extend(walsh(values,Q))
                start+=len(values)
            assert start==m
            if not m:
                assert left==tail
                world+=1
                continue
            state,open_query=codec_with_small_blocks(all_residues,b)
            header,read=open_query()
            spectral=m-(m&3)
            if force_sentinel:
                assert all_residues[0]==1<<b
                if spectral:
                    assert state[0]
            if spectral:
                packed_with+=state[0]
                packed_without+=1-state[0]
            assert len(state)==two_word_prices(n,b)[2]<=n
            cap=max(b+1,body_cap(spectral,b,all_residues[:spectral].count(1<<b))) if spectral else b+1
            for j,r in enumerate(all_residues):
                if m&2 and j==spectral+1:
                    continue
                r0,probes=read(j)
                assert r0==r and probes<=cap
            root_q=chunks[0][1]
            for start,q,words,C,E in chunks:
                N=1<<q
                cases=range(N) if N<=32 else rng.sample(range(N),24)
                for i in cases:
                    masks=range(1<<root_q) if root_q<=5 else rng.sample(range(1<<root_q),12)
                    for x in masks:
                        y=x^i
                        assert 0<=y<1<<root_q and (y^i)==x
                        z=y&(N-1)
                        xlow=x&(N-1)
                        if len({a&z for a in C})<len(C):
                            assert z in E
                            result=integer(left,b*(start+(xlow^z)),b)
                        else:
                            S=[freq for freq in range(N) if all(sign(freq,z&a)==1 for a in C)]
                            assert len(S)*len(C)==N
                            header_cost,query_read=open_query()
                            answers=[query_read(start+f) for f in S]
                            assert header_cost+sum(c for _,c in answers)<=2*key_width(m)+2+cap*len(S)
                            val=sum(sign(i,f)*v for f,(v,_) in zip(S,answers,strict=True))
                            result=val*pow(len(S),-1,Q)
                            for a in C[1:]:
                                offset=z&(N-1-a)
                                assert offset in E
                                result-=integer(left,b*(start+(xlow^offset)),b)
                            result%=Q
                        assert result==words[i]
                        queries+=1
            world+=1
    for l in range(2,9):
        B=1<<(2*l)
        for m in range(1,min(1<<l,10)):
            cases=range(1<<m)
            for S in cases:
                values=[B if S>>i&1 else (3*i+2)%B for i in range(m)]
                state,open_query=codec(values,2*l)
                header,read=open_query()
                assert len(state)==2*l*m+1
                cap=body_cap(m,2*l,S.bit_count())
                assert all(value==x and cost<=cap for j,x in enumerate(values)
                           for value,cost in [read(j)])
                queries+=m
    extra=batch_checks=0
    saved_headers=0
    for l in (8,12,16,20):
        B=1<<(2*l)
        m=min((1<<l)-1,1201)
        for k in (1,2,3,4,5,7,8,9,31,88,m//2,m):
            for S in (set(range(k)),set(range(m-k,m)),set(rng.sample(range(m),k))):
                values=[B if j in S else j for j in range(m)]
                state,open_query=codec(values,2*l)
                header,read=open_query()
                assert len(state)==2*l*m+1
                cap=body_cap(m,2*l,k)
                for j,value in enumerate(values):
                    got,cost=read(j)
                    assert got==value and cost<=cap
                    extra+=1
                I=tuple(sorted(rng.sample(range(m),64)))
                results=[read(j) for j in I]
                assert [x for x,_ in results]==[values[j] for j in I]
                used=header+sum(c for _,c in results)
                previous=sum(c+header for _,c in results)
                assert used<=2*key_width(m)+2+cap*len(I) and used<previous
                saved_headers+=previous-used
                batch_checks+=1
    print('shared header batches and avoided repeated probes',batch_checks,saved_headers)
    check_directory()
    print('extended addressed sentinel cases',extra)
    print('protocol databases',world,'actual sentinel branches',packed_with,packed_without)
    print('addressed recovery and codec cases',queries)
    print('addressed trailing bits',trailing)


def check_directory():
    rng=Random(327231)
    sparse=dense=checks=0
    for m in (1,2,7,8,9,17,31,32,33,127,128,129,1199,1200,1201,2048,2049):
        ell=(2*m).bit_length()+4
        a=key_width(m)
        b=2*ell
        B=1<<b
        first=next(k for k in range(1,m+1) if directory_fits(m,b,k))
        for k in sorted({1,max(1,first-1),first,min(m,first+1),m}):
            for S in (set(range(k)),set(range(m-k,m)),set(rng.sample(range(m),k))):
                values=[B if j in S else ((j*47)^621)%B for j in range(m)]
                encoded,open_query=codec(values,b)
                header,read=open_query()
                assert len(encoded)==b*m+1 and header<=2*a+2
                cap=body_cap(m,b,k)
                for j,value in enumerate(values):
                    recovered,used=read(j)
                    assert recovered==value and used<=cap<=b+2*(a+1)+5*((a+2)//2)
                    if directory_fits(m,b,k):
                        assert used<=b+a+k.bit_length()
                        dense+=1
                    else:
                        sparse+=1
                    checks+=1
    assert checks==dense+sparse and dense and sparse
    print('funded bitmap boundary addressed checks',checks,'dense or all',dense,'bucket',sparse)


def split_head(n):
    ell=n.bit_length()
    m=(n-1)//(11*ell)
    M=1<<(m.bit_length()-1)
    b,r=divmod(n-1,M)
    assert 11*ell<=b<22*ell and M<=m<2*M and 0<=r<M
    return b,M,r


def head_bill(q,b):
    dimension=head_dimension(q,b)
    probes,replies=head_prices(q,b,dimension)
    return probes+2*q+2,replies+2*q


def choose_head(n):
    b,M,r=split_head(n)
    if b%2:
        return b,M,r
    q=M.bit_length()-1
    normal=head_bill(q,b)
    double=head_bill(q+1,b//2)
    if double[0]<normal[0] and double[1]<=normal[1]:
        return b//2,2*M,r
    return b,M,r


def right_length(n):
    if n<2:
        return 0
    b=record_width(n)
    m=(n-1)//b
    return b*m+1 if m else 0


def funding_passes(M,r):
    q=M.bit_length()-1
    return r-right_length(r)>=q


def absent_codec(words,b):
    M=len(words)
    q=M.bit_length()-1
    assert M==1<<q and M<1<<b
    seen={word for word in words if word<=M}
    label=next(i for i in range(M+1) if i not in seen)
    raw=[u-int(u>label) for u in words]
    Q=(1<<b)-1
    assert all(0<=u<Q for u in raw)
    state=bits(label,q+1)
    for z in walsh(raw,Q):
        state.extend(bits(z,b))

    def open_query():
        read_label=integer(state,0,q+1)

        def read(j):
            return integer(state,q+1+j*b,b),b

        return q+1,read,read_label

    return state,open_query


def funded_head_prices(b,M,r,d):
    q=M.bit_length()-1
    probes,replies=head_prices(q,b,d)
    if funding_passes(M,r):
        raw=((1<<d)-1)*3**q//M
        K=1<<(q-d)
        probes=replies=b*(raw+K)+q+1
    else:
        probes+=2*q+2
    return probes,replies+2*q


def joint_head(n):
    b0,M0,r=choose_head(n)
    baseline=(b0,M0,r,head_dimension(M0.bit_length()-1,b0))
    incumbent=funded_head_prices(*baseline)
    b,M,r=split_head(n)
    shapes=[(b,M)]
    if not b%2:
        shapes.append((b//2,2*M))
    best=baseline
    price=incumbent
    for width,words in shapes:
        d0=base_dimension(words.bit_length()-1)
        for d in (d0,d0+1):
            row=(width,words,r,d)
            t,c=funded_head_prices(*row)
            if t<price[0] and c<=incumbent[1]:
                best=row
                price=t,c
    return best


def exact_volume_head(n):
    incumbent=joint_head(n)
    price=funded_head_prices(*incumbent)
    cap=price[1]
    width,M,r=split_head(n)
    volume=width*M
    ell=n.bit_length()
    best=incumbent
    for q in range(6,ell+1):
        words=1<<q
        width,remainder=divmod(volume,words)
        if remainder or not 2*ell<=width<=44*ell:
            continue
        d0=base_dimension(q)
        for d in (d0,d0+1):
            row=width,words,r,d
            t,c=funded_head_prices(*row)
            if t<price[0] and c<=cap:
                price=t,c
                best=row
    return best


@cache
def exact_raw_count(q,d):
    _,raw=generator(q,d)
    return len(raw)


def exact_head_prices(b,M,r,d):
    q=M.bit_length()-1
    t,c=funded_head_prices(b,M,r,d)
    raw_bound=((1<<d)-1)*3**q//M
    saved=b*(raw_bound-exact_raw_count(q,d))
    assert saved>=0
    return t-saved,c-saved


@cache
def exact_union_head(n):
    incumbent=exact_volume_head(n)
    cap=funded_head_prices(*incumbent)[1]
    best=incumbent
    price=exact_head_prices(*best)
    b,M,r=split_head(n)
    volume=b*M
    ell=n.bit_length()
    for q in range(6,ell+1):
        words=1<<q
        width,remainder=divmod(volume,words)
        if remainder or not 2*ell<=width<=44*ell:
            continue
        d0=base_dimension(q)
        for d in range(max(1,d0-1),d0+4):
            if ((1<<d)-1)*3**q>=words**2 or (1<<(q-d))<=q+1:
                continue
            row=(width,words,r,d)
            t,c=exact_head_prices(*row)
            if t<price[0] and c<=cap:
                price=t,c
                best=row
    return best


@cache
def suffix_prices(r):
    if r<2:
        return r,r
    width=record_width(r)
    count=(r-1)//width
    if not count:
        return r,r
    height=key_width(count)
    trailing=r-width*count
    probes=trailing+2*height+2
    replies=trailing
    lookup=2*(height+1)+5*((height+2)//2)
    for q in range(count.bit_length()):
        if not (count>>q)&1:
            continue
        d=base_dimension(q)
        raw=width*exact_raw_count(q,d)
        K=1<<(q-d)
        probes+=raw+(width+lookup)*K
        replies+=raw+(width+1)*K
    return probes,replies


def whole_prices(row):
    t,c=exact_head_prices(*row)
    suffix_t,suffix_c=suffix_prices(row[2])
    return t+1+suffix_t,c+1+suffix_c


@cache
def variable_head_cut(n):
    best=exact_union_head(n)
    price=whole_prices(best)
    cap=price[1]
    ell=n.bit_length()
    for q in range(6,ell+1):
        M=1<<q
        max_width,rem=divmod(n-1,M)
        d0=base_dimension(q)
        for width in range(max(2*ell,max_width-4),min(44*ell,max_width)+1):
            r=rem+(max_width-width)*M
            if r>=2 and (r-1)//record_width(r)>=M:
                continue
            for d in range(max(1,d0-1),d0+4):
                if ((1<<d)-1)*3**q>=M*M or (1<<(q-d))<=q+1:
                    continue
                row=width,M,r,d
                t,c=whole_prices(row)
                if t<price[0] and c<=cap:
                    best=row
                    price=t,c
    return best


@cache
def local_rank_plan(q,width,height):
    M=1<<q
    initial=base_dimension(q)
    lookup=2*(height+1)+5*((height+2)//2)

    def prices(d):
        raw=width*exact_raw_count(q,d)
        K=M>>d
        return raw+(width+lookup)*K,raw+(width+1)*K

    selected=initial
    T,C=prices(initial)
    cap=C
    for d in range(max(0,initial-1),min(q,initial+3)+1):
        if ((1<<d)-1)*3**q>=M*M:
            continue
        t,c=prices(d)
        if t<T and c<=cap:
            T,C=t,c
            selected=d
    return T,C,selected


@cache
def flexible_suffix_prices(r):
    if r<2:
        return r,r,0
    width=record_width(r)
    count=(r-1)//width
    if not count:
        return r,r,0
    height=key_width(count)
    trailing=r-width*count
    T,C=trailing+2*height+2,trailing
    changed=0
    for q in range(count.bit_length()):
        if (count>>q)&1:
            t,c,d=local_rank_plan(q,width,height)
            T+=t
            C+=c
            changed+=d!=base_dimension(q)
    return T,C,changed


def prices_with_local_ranks(row):
    t,c=exact_head_prices(*row)
    suffix_t,suffix_c,changed=flexible_suffix_prices(row[2])
    return t+1+suffix_t,c+1+suffix_c,changed


@cache
def cut_with_local_ranks(n):
    best=variable_head_cut(n)
    price=prices_with_local_ranks(best)
    cap=whole_prices(best)[1]
    ell=n.bit_length()
    for q in range(6,ell+1):
        M=1<<q
        high,r0=divmod(n-1,M)
        d0=base_dimension(q)
        for width in range(max(2*ell,high-4),min(44*ell,high)+1):
            r=r0+(high-width)*M
            if r>=2 and (r-1)//record_width(r)>=M:
                continue
            for d in range(max(1,d0-1),d0+4):
                if ((1<<d)-1)*3**q>=M*M or (M>>d)<=q+1:
                    continue
                row=width,M,r,d
                t,c,changed=prices_with_local_ranks(row)
                if t<price[0] and c<=cap:
                    price=t,c,changed
                    best=row
    return best


@lru_cache(maxsize=131072)
def explicit_width_prices(r,width):
    count=(r-1)//width if r>=2 else 0
    if not count:
        return r,r,0,0
    height=key_width(count)
    trailing=r-width*count
    T,C=trailing+2*height+2,trailing
    for q in range(count.bit_length()):
        if (count>>q)&1:
            t,c,_=local_rank_plan(q,width,height)
            T+=t
            C+=c
    return T,C,count,width*count+1


def local_prices_with_uploads(n,width):
    t,c,m,_=explicit_width_prices(n,width)
    return t,c+2*max(0,m.bit_length()-1)


def best_local_width(n):
    selected=record_width(n)
    best=local_prices_with_uploads(n,selected)
    cap=best[1]
    ell=n.bit_length()
    for width in range(2*ell,min(n,44*ell)+1):
        t,c=local_prices_with_uploads(n,width)
        if t<best[0] and c<=cap:
            selected=width
            best=t,c
    return selected


def variable_suffix_width_price(row,width):
    b,M,r,d=row
    q=M.bit_length()-1
    suffix_t,suffix_c,m,R=explicit_width_prices(r,width)
    if m>=M:
        return None
    L=exact_raw_count(q,d)
    K=M>>d
    funded=r-R>=q
    if funded:
        T=C=b*(L+K)+q+1
    else:
        T=b*L+(b+2*(q+1)+5*((q+2)//2))*K+2*q+2
        C=b*L+(b+1)*K
    return T+1+suffix_t,C+2*q+1+suffix_c,funded


@cache
def best_suffix_width(row):
    r=row[2]
    selected=record_width(r) if r>=2 else 1
    best=variable_suffix_width_price(row,selected)
    cap=best[1]
    if r>=2:
        ell=r.bit_length()
        for width in range(2*ell,min(r,44*ell)+1):
            candidate=variable_suffix_width_price(row,width)
            if candidate is not None and candidate[0]<best[0] and candidate[1]<=cap:
                selected=width
                best=candidate
    return selected,best


@lru_cache(maxsize=131072)
def singleton_prices(r,width):
    m=(r-1)//width if r>=2 else 0
    if not m:
        return r,r,0
    packed=m-(m&1)
    base_height=key_width(m)
    height=key_width(packed)
    trailing=r-width*m
    T=C=trailing+width*(m&1)
    if packed:
        T+=2*height+2
        lookup=2*(height+1)+5*((height+2)//2)
        for q in range(1,m.bit_length()):
            if (m>>q)&1:
                _,_,d=local_rank_plan(q,width,base_height)
                raw=width*exact_raw_count(q,d)
                K=1<<(q-d)
                T+=raw+(width+lookup)*K
                C+=raw+(width+1)*K
    return T,C,width*m+bool(packed)


def singleton_outer_price(row,width):
    b,M,r,d=row
    q=M.bit_length()-1
    T,C,R=singleton_prices(r,width)
    L=exact_raw_count(q,d)
    K=M>>d
    funded=r-R>=q
    if funded:
        T+=b*(L+K)+q+1
        C+=b*(L+K)+q+1
    else:
        T+=b*L+(b+2*(q+1)+5*((q+2)//2))*K+2*q+2
        C+=b*L+(b+1)*K
    return T+1,C+2*q+1,funded


@lru_cache(maxsize=131072)
def two_word_prices(r,width):
    m=(r-1)//width if r>=2 else 0
    if not m:
        return r,r,0
    prefix=m-(m&3)
    old_height=key_width(m)
    height=key_width(prefix)
    tail=r-width*m
    T=C=tail+width*(m&1)
    if m&2:
        assert local_rank_plan(1,width,old_height)[2]==1
        T+=2*width+1
        C+=2*width+1
    if prefix:
        T+=2*height+2
        lookup=2*(height+1)+5*((height+2)//2)
        for q in range(2,m.bit_length()):
            if (m>>q)&1:
                _,_,d=local_rank_plan(q,width,old_height)
                raw=width*exact_raw_count(q,d)
                K=1<<(q-d)
                T+=raw+(width+lookup)*K
                C+=raw+(width+1)*K
    right=width*prefix+bool(prefix)+(width+1)*bool(m&2)+width*(m&1)
    return T,C,right


def two_word_outer_price(row,width):
    b,M,r,d=row
    q=M.bit_length()-1
    T,C,R=two_word_prices(r,width)
    L=exact_raw_count(q,d)
    K=M>>d
    funded=r-R>=q
    if funded:
        T+=b*(L+K)+q+1
        C+=b*(L+K)+q+1
    else:
        T+=b*L+(b+2*(q+1)+5*((q+2)//2))*K+2*q+2
        C+=b*L+(b+1)*K
    return T+1,C+2*q+1,funded


OMITTED_FREQUENCIES={
    (4,2):(6,),
}


@lru_cache(maxsize=131072)
def omitted_suffix_plan(r,width,cutoff):
    m=(r-1)//width if r>=2 else 0
    kept=m>>cutoff<<cutoff
    old_height=key_width(m)
    omitted=[]
    parts=[]
    start=0
    for q in reversed(range(cutoff,kept.bit_length())):
        if (kept>>q)&1:
            _,_,d=local_rank_plan(q,width,old_height)
            omitted.extend(start+j for j in OMITTED_FREQUENCIES.get((q,d),()))
            parts.append((q,d))
            start+=1<<q
    assert start==kept
    packed=kept-len(omitted)
    assert not kept or packed
    height=key_width(packed)
    T=C=r-width*kept
    if packed:
        T+=2*height+2
        lookup=2*(height+1)+5*((height+2)//2)
        for q,d in parts:
            K=1<<(q-d)
            raw=width*exact_raw_count(q,d)
            T+=raw+(width+lookup)*K
            C+=raw+(width+1)*K
    return kept,tuple(omitted),T,C,width*packed+bool(packed)


def direct_tail_price(row,width,cutoff):
    b,M,r,d=row
    q=M.bit_length()-1
    _,_,T,C,R=omitted_suffix_plan(r,width,cutoff)
    L=exact_raw_count(q,d)
    K=M>>d
    funded=r-R>=q
    if funded:
        T+=b*(L+K)+q+1
        C+=b*(L+K)+q+1
    else:
        T+=b*L+(b+2*(q+1)+5*((q+2)//2))*K+2*q+2
        C+=b*L+(b+1)*K
    return T+1,C+2*q+1,b*M+(q+1 if funded else 1)+R,funded


def choose_direct_tail(row,width):
    old_t,old_c,_=two_word_outer_price(row,width)
    selected=2
    price=direct_tail_price(row,width,selected)
    assert price[0]<=old_t and price[1]<=old_c
    m=(row[2]-1)//width if row[2]>=2 else 0
    for cutoff in range(3,m.bit_length()+1):
        offer=direct_tail_price(row,width,cutoff)
        if offer[:3]<price[:3] and offer[1]<=old_c:
            selected,price=cutoff,offer
    return selected,price



@lru_cache(maxsize=4096)
def joint_final_plan(n):
    old_row = cut_with_local_ranks(n)
    old_width = best_suffix_width(old_row)[0]
    old_cut, old_price = choose_direct_tail(old_row, old_width)
    best = old = old_price, old_row, old_width, old_cut
    ell = n.bit_length()
    for q in range(6, ell + 1):
        M = 1 << q
        high, rem = divmod(n - 1, M)
        d0 = base_dimension(q)
        for b in range(max(2 * ell, high - 4), min(44 * ell, high) + 1):
            r = rem + (high - b) * M
            dims = [d for d in range(max(1, d0 - 1), d0 + 4)
                    if ((1 << d) - 1) * 3**q < M*M and (M >> d) > q + 1]
            ell_r = r.bit_length()
            widths = {record_width(r)} if r >= 2 else {1}
            widths.update(range(2 * ell_r, min(r, 44 * ell_r) + 1))
            for width in sorted(widths):
                m = (r - 1) // width if r >= 2 else 0
                if m >= M:
                    continue
                for d in dims:
                    row = b, M, r, d
                    for k in range(2, max(2, m.bit_length()) + 1):
                        offer = direct_tail_price(row, width, k)
                        if offer[1] <= old_price[1] and offer[:3] < best[0][:3]:
                            best = offer, row, width, k
    assert best[0][0] <= old_price[0] and best[0][1] <= old_price[1] and best[0][2] <= n
    return old, best


def verify_joint_final_prices():
    changes=[0]*8
    for n in range(65536,131072,71):
        old,new=joint_final_plan(n)
        a,row_a,width_a,cut_a=old
        b,row_b,width_b,cut_b=new
        changes[0]+=new!=old
        changes[1]+=b[0]<a[0]
        changes[2]+=b[1]<a[1]
        changes[3]+=b[2]<a[2]
        changes[4]+=b[3] and not a[3]
        changes[5]+=row_b[:3]!=row_a[:3]
        changes[6]+=width_b!=width_a
        changes[7]+=cut_b!=cut_a
    assert joint_final_plan(65536)==(
        ((17151,16629,65484,True),(60,1024,4095,3),63,2),
        ((16361,16305,65532,True),(63,1024,1023,3),126,2))
    assert changes[1]>0 and changes[2]>0 and changes[5]>0
    print('joint final plans, strict probes, communication and state, new funding, moved cut, changed width and cutoff',*changes)


def verify_omitted_suffix():
    checked=0
    for (q,d),indices in OMITTED_FREQUENCIES.items():
        words,_=generator(q,d)
        rows=[words[1<<i] for i in range(d)]
        for y in range(1<<q):
            if len({y&word for word in words})<1<<d:
                continue
            for i in indices:
                assert any((i&y&c).bit_count()&1 for c in rows)
                checked+=1
    probe=reply=storage=newly_funded=expanded=0
    for n in range(65536,131072,5):
        row=cut_with_local_ranks(n)
        width,_=best_suffix_width(row)
        T,C,was=two_word_outer_price(row,width)
        oldR=row[0]*row[1]+(row[1].bit_length() if was else 1)+two_word_prices(row[2],width)[2]
        k,(t,c,right,funded)=choose_direct_tail(row,width)
        assert t<=T and c<=C and right<=n
        probe+=t<T
        reply+=c<C
        storage+=right<oldR
        newly_funded+=funded>was
        expanded+=k>2
    addressed=0
    for (q,d),indices in OMITTED_FREQUENCIES.items():
        N=1<<q
        width=2*q+20
        base=1<<width
        Q=base+1
        words,E=generator(q,d)
        source=[1,base-1]+[0]*(N-2)
        fields=walsh(source,Q)
        state,open_query=codec_with_omissions(fields,width,indices)
        assert len(state)==width*(N-len(indices))+1 and state[0]
        _,read=open_query()
        for i,value in enumerate(fields):
            if i not in indices:
                assert read(i)[0]==value
                addressed+=1
        count=0
        for mask in range(N):
            if len({mask&word for word in words})<1<<d:
                continue
            positions=[f for f in range(N) if all(sign(f,mask&a)==1 for a in words)]
            for target in (0,N-1):
                left=target^mask
                data=sum(sign(target,f)*read(f)[0] for f in positions)*pow(len(positions),-1,Q)
                data-=sum(source[left^(mask&(N-1-a))] for a in words[1:])
                assert data%Q==source[target]
                addressed+=1
            count+=1
            if count==4:
                break
    row=cut_with_local_ranks(76145)
    assert row==(36,2048,2416,3) and best_suffix_width(row)[0]==30
    assert two_word_outer_price(row,30)==(16965,16271,True)
    assert choose_direct_tail(row,30)==(2,(16965,16271,76111,True))
    assert omitted_suffix_plan(row[2],30,2)[:2]==(80,(70,))
    assert (probe,reply,storage,newly_funded,expanded)==(1955,1955,4384,0,0)
    print('omitted frequencies checked and addressed fixtures',checked,addressed)
    print('direct tail strict probes, replies, state, funding and extended cut',
          probe,reply,storage,newly_funded,expanded)


def verify_two_word_layout():
    changed=funded=0
    for n in range(65536,131072,5):
        row=cut_with_local_ranks(n)
        width,_=best_suffix_width(row)
        old=singleton_outer_price(row,width)
        adjusted=two_word_outer_price(row,width)
        assert all(a<=b for a,b in zip(adjusted[:2],old[:2],strict=True))
        assert adjusted[2]>=old[2]
        changed+=adjusted[0]<old[0]
        funded+=adjusted[2]>old[2]
    for width in (4,17,31,220):
        base=1<<width
        raw=[1,base-1]
        spec=walsh(raw,base+1)
        assert spec[0]==base
        state,open_query=codec_with_small_blocks(spec,width)
        header,read=open_query()
        assert len(state)==width+1 and header==0 and read(0)==(base,width+1)
    assert (changed,funded)==(1955,0)
    row=cut_with_local_ranks(70331)
    assert row==(34,2048,698,3) and best_suffix_width(row)[0]==20
    assert singleton_outer_price(row,20)==(14991,14702,True)
    assert two_word_outer_price(row,20)==(14900,14702,True)

    crossing=(79,1024,21,3)
    assert not singleton_outer_price(crossing,10)[2]
    assert two_word_outer_price(crossing,10)[2]
    small,_=codec_with_small_blocks(walsh([1,1023],1025),10)
    assert len(small)==11 and crossing[2]-len(small)==10
    head,_=absent_codec([i&1 for i in range(1024)],79)
    assert len(head+small)==79*1024+1+21
    print('two-word DC strict prices and newly funded heads',changed,funded)


def verify_singleton_layout():
    strict=changed_funding=0
    for n in range(65536,131072,5):
        row=cut_with_local_ranks(n)
        width,old=best_suffix_width(row)
        new=singleton_outer_price(row,width)
        assert all(a<=b for a,b in zip(new[:2],old[:2],strict=True))
        assert new[2]>=old[2]
        strict+=new[0]<old[0]
        changed_funding+=new[2]>old[2]
    for width in (4,17,31,220):
        for raw in (0,1,(1<<width)-1):
            state,open_query=codec_with_singleton([raw],width)
            header,read=open_query()
            assert len(state)==width and header==0 and read(0)==(raw,width)
    assert strict==2907 and changed_funding==0
    row=cut_with_local_ranks(70306)
    assert best_suffix_width(row)==(20,(14966,14677,True))
    assert singleton_outer_price(row,20)==(14874,14676,True)
    print('singleton bypass strict composed prices and new head funding',strict,changed_funding)


def verify_flexible_widths():
    strict=new_funding=removed=small=0
    for n in range(2,65536,13):
        old=local_prices_with_uploads(n,record_width(n))
        line=local_prices_with_uploads(n,best_local_width(n))
        assert all(a<=b for a,b in zip(line,old,strict=True))
        small+=line[0]<old[0]
    for n in range(65536,131072,5):
        row=cut_with_local_ranks(n)
        r=row[2]
        old=variable_suffix_width_price(row,record_width(r) if r>=2 else 1)
        width,(T,C,F)=best_suffix_width(row)
        assert (T,C)<=old[:2] and C<=old[1]
        _,_,m,R=explicit_width_prices(r,width)
        b,M,r,_=row
        assert m<M and b*M+(M.bit_length() if F else 1)+R<=n
        strict+=T<old[0]
        new_funding+=F>old[2]
        removed+=F<old[2]
    assert (small,strict,new_funding,removed)==(4806,12347,115,0)
    assert best_local_width(41)==41
    row=cut_with_local_ranks(81091)
    assert row==(79,1024,194,3)
    assert best_suffix_width(row)==(45,(19791,19775,True))
    print('local widths strict, suffix widths strict, newly funded, removed funding',
          small,strict,new_funding,removed)


def verify_local_ranks():
    strict=suffix=head=0
    for n in range(65536,131072):
        old=variable_head_cut(n)
        T,C=whole_prices(old)
        row=cut_with_local_ranks(n)
        t,c,changed=prices_with_local_ranks(row)
        assert t<=T and c<=C
        strict+=t<T
        suffix+=changed>0
        head+=row!=old
    assert (strict,suffix,head)==(65514,65514,9358)
    assert cut_with_local_ranks(81138)==(36,2048,7409,3)
    assert prices_with_local_ranks(cut_with_local_ranks(81138))==(19824,17978,4)
    print('local rank menus first octave strict prices, suffix and head changes',strict,suffix,head)


def verify_variable_cut():
    strict=moved=0
    for n in range(65536,131072):
        incumbent=exact_union_head(n)
        chosen=variable_head_cut(n)
        old_T,old_C=whole_prices(incumbent)
        T,C=whole_prices(chosen)
        assert T<=old_T and C<=old_C
        b,M,r,d=chosen
        assert b*M+1+r==n
        assert r<2 or (r-1)//record_width(r)<M
        assert b*M+(M.bit_length() if funding_passes(M,r) else 1)+right_length(r)<=n
        strict+=T<old_T
        moved+=r!=incumbent[2]
    assert strict==moved==59308
    assert variable_head_cut(69898)==(34,2048,265,3)
    assert whole_prices(variable_head_cut(69898))==(14918,14594)
    print('variable head cut first octave strict probes and moved raw cuts',strict,moved)


def verify_exact_prices():
    strict=plan=raised=0
    for n in range(65536,131072):
        incumbent=exact_volume_head(n)
        old_t,old_c=funded_head_prices(*incumbent)
        selected=exact_union_head(n)
        t,c=exact_head_prices(*selected)
        assert t<=old_t and c<=old_c
        strict+=t<old_t
        plan+=selected!=incumbent
        width,M,r,d=selected
        assert width*M+1+r==n
        raised+=d>base_dimension(M.bit_length()-1)+1
    assert strict==65536
    actual=exact_union_head(129529)
    assert actual==(63,2048,504,3) and exact_head_prices(*actual)==(26472,26494)
    print('exact raw union first octave strict probes, changed plans, ranks beyond two',strict,plan,raised)


def dc_head_prices(n):
    _,(old,row,width,cutoff)=joint_final_plan(n)
    b,M,r,d=row
    q=M.bit_length()-1
    K=M>>d
    assert d and q>=6 and b>=q and K>q+1
    assert n==b*M+r+1
    T,C,S,funded=old
    E=exact_raw_count(q,d)
    if funded:
        old_head_T=old_head_C=b*(E+K)+q+1
        old_head_S=b*M+q+1
    else:
        old_head_T=b*E+2*q+2+K*(b+2*(q+1)+5*((q+2)//2))
        old_head_C=b*E+(b+1)*K
        old_head_S=b*M+1

    new_head_T=new_head_C=b*(E+K)+q
    new_head_S=b*(M-1)+q
    sT,_,_,_=composed_saving(n)
    old_actual_T=T-sT
    suffixT=omitted_suffix_plan(r,width,cutoff)
    kept,omit,_,_,_=suffixT
    m=(r-1)//width if r>=2 else 0
    h=key_width(m)
    suffixK=sum(1<<(j-local_rank_plan(j,width,h)[2])
                for j in range(cutoff,kept.bit_length()) if kept>>j&1)
    packed=kept-len(omit)
    suffix_cut=savings(packed,width,suffixK) if suffixK else 0
    new=(T-old_head_T+new_head_T-suffix_cut,C-old_head_C+new_head_C,S-old_head_S+new_head_S)
    old=(old_actual_T,C,S)
    assert all(a>b for a,b in zip(old,new,strict=True))
    return old,new,(row,width,funded)


def verify_global_dc_prices():
    results=[]
    for n in range(65536,131072,193):
        old,new,_=dc_head_prices(n)
        results.append(tuple(a-b for a,b in zip(old,new))+(n,))
    assert len(results)==340
    print('global omitted DC head sample and strict T/C/S',len(results),sum(min(x[:3])>0 for x in results))
    print('global omitted DC maximum sampled probe savings',*max(results))
    for n in (65536,70331,76145,130643,524289):
        old,new,meta=dc_head_prices(n)
        print('global omitted DC witness',n,old,new)


def verify_global_dc_wire():
    rng=Random(10477)
    checks=orthogonal=0
    for q,d in ((2,1),(3,1),(4,2),(5,2),(6,3)):
        M=1<<q
        b=q+4
        Q=(1<<b)+1
        words=[rng.randrange(Q-1) for _ in range(M)]
        spectrum=walsh(words,Q)
        state,view=global_dc_codec(words,b)
        head,read,label=view()
        assert head==q and label not in spectrum[1:]
        C,E=generator(q,d)
        for y in range(M):
            masked={y&a for a in C}
            if len(masked)<1<<d:
                assert y in E
                continue
            chosen=[f for f in range(M) if all(
                sign(f,y&a)==sign(1,j) for j,a in enumerate(C))]
            assert len(chosen)==M>>d and 0 not in chosen
            reply=bits(label,q)
            for f in chosen:
                field,cost=read(f)
                assert cost==b and field+int(field>=label)==spectrum[f]
                reply+=bits(field,b)
                checks+=1
            wire_label=integer(reply,0,q)
            canonical=[integer(reply,q+i*b,b) for i in range(len(chosen))]
            canonical=[val+int(val>=wire_label) for val in canonical]
            for i in range(M):
                x=i^y
                v=sum(sign(i,f)*z for f,z in zip(chosen,canonical,strict=True))*pow(len(chosen),-1,Q)
                for j,a in enumerate(C[1:],1):
                    at=y&((M-1)^a)
                    assert at in E
                    v-=sign(1,j)*words[x^at]
                assert v%Q==words[i]
                orthogonal+=1
    print('global omitted DC addressed selected fields and signed targets',checks,orthogonal)


def elimination(columns,d):
    piv=[0]*d
    for c in columns:
        while c:
            j=c.bit_length()-1
            if not piv[j]:
                piv[j]=c
                break
            c^=piv[j]
    return tuple(v for v in piv if v)


def contains(basis,value):
    for c in reversed(basis):
        if value>> (c.bit_length()-1)&1:
            value^=c
    return value==0


@lru_cache(maxsize=128)
def union_omissions(q,d):
    words,E=generator(q,d)
    cols=tuple(sum(((words[1<<j]>>i)&1)<<j for j in range(d)) for i in range(q))
    bases={}
    for f in sorted(E):
        B=elimination((col for j,col in enumerate(cols) if f>>j&1),d)
        assert len(B)<d
        bases[f]=B
    chosen=0
    misses=sum(1<<len(B) for B in bases.values())
    assert misses*2<=(len(E)<<d)
    for j in range(1,d+1):
        mask=(1<<j)-1
        costs=[0,0]
        for B in bases.values():
            lower=elimination((b&mask for b in B),j)
            for bit in range(2):
                prefix=chosen|(bit<<(j-1))
                if contains(lower,prefix):
                    costs[bit]+=1<<(len(B)-len(lower))
        assert sum(costs)==misses
        bit=int(costs[1]<costs[0])
        chosen|=bit<<(j-1)
        misses=costs[bit]
    removed=tuple(f for f,B in bases.items() if not contains(B,chosen))
    assert removed and removed[0]==0 and chosen and len(removed)*2>=len(E)
    assert len(removed)==len(E)-misses
    return chosen,removed,len(E),cols



def union_head_prices(n):
    _,old,meta=dc_head_prices(n)
    b,M,r,d=meta[0]
    q=M.bit_length()-1
    syndrome,removed,raw,_=union_omissions(q,d)
    exact=(old[0],old[1],old[2]-b*(len(removed)-1))
    assert exact[2]<=old[2]
    return old,exact,(q,d,syndrome,len(removed),raw,b)


def verify_public_omitted_union():
    coded=excluded=0
    for q in range(2,9):
        for d in range(1,4):
            if d>q or ((1<<d)-1)*3**q>=(1<<(2*q)):
                continue
            syndrome,removed,raw,cols=union_omissions(q,d)
            E=generator(q,d)[1]
            assert len(E)==raw and len(removed)*2>=raw
            M=1<<q
            assert tuple(sorted(set(removed)))==removed
            assert removed[0]==0 and syndrome
            removed_set=set(removed)
            for y in range(M):
                masked=[col if y>>j&1 else 0 for j,col in enumerate(cols)]
                if len(elimination(masked,d))!=d:
                    continue
                fibers=[]
                for f in range(M):
                    value=0
                    for j,col in enumerate(masked):
                        if f>>j&1:
                            value^=col
                    if value==syndrome:
                        fibers.append(f)
                assert len(fibers)==M>>d
                assert not (removed_set&set(fibers))
                excluded+=len(removed)
                coded+=1
    print('omitted unions checked masks and excluded positions',coded,excluded)
    savings=[]
    for n in range(65536,131072,193):
        a,b,meta=union_head_prices(n)
        savings.append((a[2]-b[2],n))
    assert len(savings)==340
    print('omitted union sample, strict storage and largest saving',len(savings),sum(s>0 for s,n in savings),*max(savings))
    for n in (65536,70331,76145,130643,524289):
        a,b,meta=union_head_prices(n)
        print('omitted union witness',n,a,b,meta)


def omitted_layout_bill(row,w,k):
    b,M,r,d=row
    q=M.bit_length()-1
    h=(r-1)//w if r>=2 else 0
    kept,omitted,T,C,R=omitted_suffix_plan(r,w,k)
    K=0
    for j in range(k,kept.bit_length()):
        if kept>>j&1:
            rank=local_rank_plan(j,w,key_width(h))[2]
            K+=1<<(j-rank)
    if K:
        T-=savings(kept-len(omitted),w,K)
    head=b*(exact_raw_count(q,d)+(M>>d))+q
    F=union_omissions(q,d)[1]
    return (head+T+1,head+C+2*q+1,q+b*(M-len(F))+R)


@lru_cache(maxsize=4096)
def joint_omitted_layout(n):
    _,(price,row,w,k)=joint_final_plan(n)
    incumbent=omitted_layout_bill(row,w,k)
    assert incumbent==union_head_prices(n)[1]
    best=incumbent
    mode=row,w,k
    ell=n.bit_length()
    for q in range(6,ell+1):
        M=1<<q
        hi,rem=divmod(n-1,M)
        d0=base_dimension(q)
        dims=[d for d in range(max(1,d0-1),min(q,d0+3)+1)
              if ((1<<d)-1)*3**q<M*M and (M>>d)>q+1]
        for b in range(max(2*ell,hi-4),min(44*ell,hi)+1):
            r=rem+(hi-b)*M
            rt=r.bit_length()
            widths={record_width(r)} if r>=2 else {1}
            widths.update(range(2*rt,min(r,44*rt)+1))
            for w in sorted(widths):
                m=(r-1)//w if r>=2 else 0
                if m>=M:
                    continue
                for d in dims:
                    for k in range(2,max(2,m.bit_length())+1):
                        row=b,M,r,d
                        v=omitted_layout_bill(row,w,k)
                        assert v[2]<=n
                        if v[1]<=incumbent[1] and v[2]<=incumbent[2] and v<best:
                            best=v
                            mode=row,w,k
    return incumbent,best,mode


def verify_joint_omitted_layout():
    rows=[]
    for n in range(65536,131072,193):
        old,new,mode=joint_omitted_layout(n)
        assert all(x>=y for x,y in zip(old,new,strict=True))
        rows.append((tuple(x-y for x,y in zip(old,new,strict=True)),n,old,new,mode))
    counts=tuple(sum(value[0][j]>0 for value in rows) for j in range(3))
    assert len(rows)==340 and counts==(63,65,42)
    print('joint omitted layout lengths and strict T C state',len(rows),*counts)
    print('joint omitted layout maximum sample',max(rows))
    n=65536
    print('joint omitted layout first witness',n,*joint_omitted_layout(n))


def check_split():
    rng=Random(656598)
    plans=cases=direct=deficient=higher=expanded=funded=physical_funded=changed=0
    for ell in (*range(17,72),90,120):
        assert 11*10000<=81*ell**3
        for n in (1<<(ell-1),(1<<(ell-1))+1,3<<(ell-2),(1<<ell)-1):
            base_b,base_M,base_r=split_head(n)
            incumbent=joint_head(n)
            b,M,r,d=exact_volume_head(n)
            assert b*M+1+r==n and r==base_r and 2*n.bit_length()<=b<=44*n.bit_length()
            assert M*4>=base_M
            normal=funded_head_prices(*incumbent)
            selected=funded_head_prices(b,M,r,d)
            assert all(a<=v for a,v in zip(selected,normal,strict=True))
            changed+=selected[0]<normal[0]
            expanded+=M>base_M
            if r>=2:
                assert record_width(r)<=11*ell
            q=M.bit_length()-1
            d0=base_dimension(q)
            raw=((1<<d)-1)*3**q//M
            t,c=head_prices(q,b,d)
            assert d in (d0,d0+1) and raw<M
            higher+=d>d0
            if funding_passes(M,r):
                K=1<<(q-d)
                bill=b*(raw+K)+q+1
                assert bill<t+2*q+2 and bill<c
                assert b*M+q+1+right_length(r)<=n
                funded+=1
            plans+=1

    for n in (65536,65537,65538,65545,65557,65590,65801,65811,69898,70306,70331,76145,81091,81138,94245,96292,98317,131081,262143):
        _,price,(row,suffix_width,cutoff)=joint_omitted_layout(n)
        b,M,r,chosen_d=row
        right_bound=price[2]
        syndrome,omitted_dc,_,_=union_omissions(M.bit_length()-1,chosen_d)
        retained,omitted,_,_,R=omitted_suffix_plan(r,suffix_width,cutoff)
        use_absent=r-R>=M.bit_length()-1
        head_end=b*M
        q0=M.bit_length()-1
        for style in range(4 if use_absent and n==65536 else 2):
            X=[(i^n)&1 if not style else rng.getrandbits(1) for i in range(n)]
            if style in (2,3):
                for j in range(M):
                    value=(1<<b)-1 if style==3 and j==M-1 else j
                    X[j*b:(j+1)*b]=bits(value,b)
            head=[integer(X,j*b,b) for j in range(M)]
            s0,open_dc=global_omitted_codec(head,b,omitted_dc)
            assert len(s0)==b*(M-len(omitted_dc))+q0

            def open0():
                extra,read,decoded=open_dc()

                def canonical(f):
                    rank,cost=read(f)
                    return rank+int(rank>=decoded),cost

                return extra,canonical

            if use_absent:
                physical_funded+=1
            C0,E0=generator(q0,chosen_d)
            assert len(E0)==exact_raw_count(q0,chosen_d)
            rows=[(0,b,q0,0,head,C0,E0,open0,syndrome)]
            suffix=head_end+1
            t=b1=1
            s1=[]
            if r>=2:
                b1=suffix_width
                original_count=(r-1)//b1
                t=retained
                start=0
                spectra=[]
                tail=[]
                for q in reversed(range(t.bit_length())):
                    if not t>>q&1:
                        continue
                    N=1<<q
                    assert q<q0
                    f=[integer(X,suffix+b1*(start+j),b1) for j in range(N)]
                    C,E=generator(q,local_rank_plan(q,b1,key_width(original_count))[2])
                    spectra.extend(walsh(f,(1<<b1)+1))
                    tail.append((suffix+b1*start,b1,q,start,f,C,E))
                    start+=N
                assert start==t
                if t:
                    s1,open1=codec_with_omissions(spectra,b1,omitted)
                    rows.extend((*row,open1,None) for row in tail)
            elif r==0:
                t=0
            else:
                t=0
            assert len(s0+s1)==right_bound<=n and len(s1)==R<=r
            right=s0+s1
            assert right[:len(s0)]==s0 and right[len(s0):]==s1
            marker=integer(X,head_end,1)
            trailing=suffix+b1*t
            assert marker==X[head_end] and suffix<=trailing<=n
            got=[integer(X,j,1) for j in range(trailing,n)]
            assert got==X[trailing:]
            direct+=1+len(got)
            for start,w,q,ordinal,words,C,E,open_query,coset in rows:
                N=1<<q
                mask=N-1
                Q=(1<<w)+1
                selected=tuple(dict.fromkeys((0,N-1,*rng.sample(range(N),min(N,6)))))
                for i in selected:
                    bit=rng.randrange(w)
                    for x in rng.sample(range(M),8):
                        y=x^i
                        assert y<M and y^i==x
                        z=y&mask
                        xlow=x&mask
                        if len({a&z for a in C})<len(C):
                            assert z in E
                            ans=integer(X,start+w*(xlow^z),w)
                            deficient+=1
                        else:
                            indices=[f for f in range(N)
                                     if all(sign(f,z&a)==sign(coset or 0,j) for j,a in enumerate(C))]
                            header,read=open_query()
                            assert header<=2*key_width(M if start==0 else t)+2
                            K=len(indices)
                            assert K*len(C)==N
                            fields=[read(ordinal+f) for f in indices]
                            if coset:
                                assert header==q and not (set(omitted_dc)&set(indices))
                                assert all(cost==w for _,cost in fields)
                            ans=sum(sign(i,f)*value for f,(value,_) in zip(indices,fields,strict=True))*pow(K,-1,Q)
                            for j,a in enumerate(C[1:],1):
                                choice=z&(mask-a)
                                assert choice in E
                                physical=integer(X,start+w*(xlow^choice),w)
                                ans-=sign(coset or 0,j)*physical
                            ans%=Q
                        assert ans==words[i] and (ans>>bit)&1==X[start+w*i+bit]
                        cases+=1
    print('one-cube planners, addressed word targets, deficient and direct bits',
          plans,cases,deficient,direct)
    print('joint integer dimension checks and raised dimensions',plans,higher)
    print('exact head shape checks and doubled cubes',plans,expanded)
    print('funded absent-label plans and physical states',funded,physical_funded)
    assert choose_head(65537)==(128,512,0)
    assert joint_head(96292)==(94,1024,35,2)
    assert funded_head_prices(*joint_head(96292))==(40243,40263)
    assert exact_volume_head(94245)==(46,2048,36,2)
    assert funded_head_prices(*exact_volume_head(94245))==(35478,35500)
    print('strict exact-volume plan improvements in sampled lengths',changed)
    assert head_prices(8,255,1)==(44519,39143)
    assert head_prices(8,255,2)==(38452,35764)



def savings(m,b,K):
    e=key_width(m)
    old=2*e+2+K*(b+2*(e+1)+5*((e+2)//2))
    new=right_probe_bound(m,b,K)
    assert new <= old
    return old-new


def standalone_saving(n):
    width=best_local_width(n)
    m=(n-1)//width
    ordinary=m-m%4
    if not ordinary:
        return 0
    K=0
    h=key_width(m)
    for q in range(2,m.bit_length()):
        if m>>q&1:
            d=local_rank_plan(q,width,h)[2]
            K+=1<<(q-d)
    return savings(ordinary,width,K)


def composed_saving(n):
    _, (price,row,width,cutoff)=joint_final_plan(n)
    b,M,r,d=row
    m=(r-1)//width if r>=2 else 0
    retained,omitted,T,C,R=omitted_suffix_plan(r,width,cutoff)
    K=0
    h=key_width(m)
    for q in range(cutoff,retained.bit_length()):
        if retained>>q&1:
            rank=local_rank_plan(q,width,h)[2]
            K+=1<<(q-rank)
    head=0 if price[3] else savings(M,b,M>>d)
    tail=savings(retained-len(omitted),width,K) if K else 0
    return head+tail,price[0],head,tail


def verify_count_aware_probes():
    class_checks=0
    for m in range(1,320):
        e=key_width(m)
        for b in (2*e,2*e+1,4*e,11*e):
            for K in {1,m//2,m}:
                value=right_probe_bound(m,b,K)
                assert value==direct_right_probe_bound(m,b,K)
                if K:
                    assert savings(m,b,K)>=0
                else:
                    assert value==0
                class_checks+=1
    print('count-aware closed classes checked count by count',class_checks)
    actual=0
    rng=Random(18101)
    for m in (*range(1,81),89,127,128,129,255,256,257):
        e=key_width(m)
        for b in (2*e,2*e+1,4*e):
            B=1<<b
            for k in sorted({0,1,min(3,m),m//2,max(0,m-1),m}):
                values=[rng.randrange(B) for _ in range(m)]
                for j in rng.sample(range(m),k):
                    values[j]=B
                _,open_query=codec(values,b)
                for K in sorted({1,max(1,(m-1)//4),max(1,m//2),m}):
                    if K:
                        selected=rng.sample(range(m),K)
                        header,get=open_query()
                        cost=header
                        for j in selected:
                            v,h=get(j)
                            assert v==values[j]
                            cost+=h
                        assert cost<=right_probe_bound(m,b,K)
                        actual+=1
    print('count-aware addressed query batches',actual)
    local=[(standalone_saving(n),n) for n in range(2,65536,37)]
    full=[(*composed_saving(n),n) for n in range(65536,131072,131)]
    assert (len(local),sum(save>0 for save,n in local),max(local))==(1772,1770,(1006,49138))
    assert (len(full),sum(row[0]>0 for row in full),max(full))==(501,468,(202,27699,0,202,130643))
    print('count-aware standalone lengths, strict improvements, maximum saving and witness',len(local),sum(save>0 for save,n in local),*max(local))
    print('count-aware composed lengths, strict improvements, maximum saving and witness',len(full),sum(row[0]>0 for row in full),max(full)[0],max(full)[-1])


if __name__=='__main__':
    constants()
    compare_probe_caps()
    check()
    check_split()
    verify_exact_prices()
    verify_variable_cut()
    verify_local_ranks()
    verify_flexible_widths()
    verify_singleton_layout()
    verify_two_word_layout()
    verify_omitted_suffix()
    verify_joint_final_prices()
    verify_count_aware_probes()
    verify_global_dc_wire()
    verify_global_dc_prices()
    verify_public_omitted_union()
    verify_joint_omitted_layout()
