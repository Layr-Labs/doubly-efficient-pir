from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from itertools import product
from random import Random

WIDTH = 12


def rank(columns):
    pivots = {}
    for col in columns:
        while col and col.bit_length() in pivots:
            col ^= pivots[col.bit_length()]
        if col:
            pivots[col.bit_length()] = col
    return len(pivots)


def default_rank(q):
    d=0
    while 4**(d+1)*3**q <= 4**q:
        d+=1
    return d


def verify_bounds_fraction():
    def log_bounds(x):
        z=Fraction(x-1,x+1)
        lower=2*sum(z**(2*j+1)/(2*j+1) for j in range(260))
        return lower,lower+2*z**521/(521*(1-z*z))

    low2,up2=log_bounds(2)
    low3,up3=log_bounds(3)
    below=Fraction(7633673516312465891798123406120530793166580938040326904271028005,
                   9632623500983970158439143346154712425924639678645437237313009297)
    alpha=Fraction(1692802933680684038723686761240097303856134035664445156711831788,
                   2136079475584388374837405183669259626032564806512169789943947407)
    assert below < low3/(2*up2) < up3/(2*low2) < alpha < Fraction(9,10)
    assert alpha.numerator*below.denominator-below.numerator*alpha.denominator==1
    assert alpha.denominator+below.denominator>10**64-1


def verify_default_generators():
    for q in range(1,19):
        d=default_rank(q)
        current=[1]*(1<<d)
        cols=[]
        for j in range(q):
            c=min(range(1<<d), key=lambda c:sum(
                current[a]*(2-((a&c).bit_count()&1)) for a in range(1,1<<d)))
            cols.append(c)
            current=[v*(2-((a&c).bit_count()&1)) for a,v in enumerate(current)]
        assert rank(cols)==d
        assert sum(current[1:])==sum(
            1<<(q-sum((a&c).bit_count()&1 for c in cols)) for a in range(1,1<<d))
        assert sum(current[1:])<=((1<<d)-1)*3**q//(1<<q)


def packet_wire_bits(b,K):
    return b*K+(K+1023)//1024


def local_bill(q,b,d,raw,low_rank=None,packet=False):
    h=min(12,q) if low_rank is None else 11
    k=1<<(q-d)
    touched=min(k,1<<(q-h))
    if low_rank is not None:
        touched=min(touched,k>>(h-low_rank))
    return (b*(raw+k)+(h+1)*touched,
            b*raw+(packet_wire_bits(b,k) if packet else (b+1)*k),
            b*(1<<q)+(h+1)*(1<<(q-h)))


def baseline(n,packet=False):
    m,r=divmod(n,WIDTH)
    total=[r,r,0]
    for q in range(m.bit_length()):
        if not (m>>q)&1:
            continue
        d=default_rank(q)
        raw=((1<<d)-1)*3**q>>q
        for j,bill in enumerate(local_bill(q,WIDTH,d,raw,packet=packet)):
            total[j]+=bill
    q=max(0,m.bit_length()-1)
    total[1]+=2*q
    return tuple(total),q


def catalog():
    out={}
    for row in Path(__file__).with_name('atlas-columns.txt').read_text().splitlines():
        if not row or not row[0].isdigit():
            continue
        q,d,raw,*cols=map(int,row.split())
        if (not 152<=q<=160 or not 1<=d<=33 or len(cols)!=q
                or any(not 0<=col<1<<d for col in cols) or rank(cols)!=d):
            continue
        low_rank=rank(cols[:11])
        if d-low_rank>q-11:
            continue
        out[q]=(d,raw,cols,low_rank)
    return out


def atlas_offer(n,q,b,d,raw,a,packet=False):
    words=1<<q
    volume=b*words
    if not (b-1)*words<n<volume+2*words:
        return None
    if raw>8*3**(q//2):
        return None
    head=local_bill(q,b,d,raw,a,packet=packet)
    tail,tail_q=baseline(max(0,n-volume),packet=packet)
    bill=(head[0]+tail[0],
          head[1]+tail[1]-2*tail_q+2*max(q,tail_q),
          head[2]+tail[2])
    if bill[2]>n+(n+999)//1000+100:
        return None
    return bill


def chosen(n,rows):
    old,_=baseline(n)
    best=old
    mode=None
    for q,(d,raw,_,a) in sorted(rows.items()):
        for b in range(12,24):
            offer=atlas_offer(n,q,b,d,raw,a)
            if offer is not None and offer[1]<=old[1] and offer<best:
                mode=q,b
                best=offer
    return old,best,mode



def chosen_packet(n,rows):
    _,unpacked,mode=chosen(n,rows)
    fallback,_=baseline(n,packet=True)
    if mode is None:
        best=fallback
    else:
        q,b=mode
        d,raw,_,A=rows[q]
        best=atlas_offer(n,q,b,d,raw,A,packet=True)
    cap=best[1]
    if fallback[1]<=cap and fallback<best:
        best=fallback
        mode=None
    for q,(d,raw,_,A) in sorted(rows.items()):
        for b in range(12,24):
            offer=atlas_offer(n,q,b,d,raw,A,packet=True)
            if offer is not None and offer[1]<=cap and offer<best:
                mode=q,b
                best=offer
    assert best[0]<=unpacked[0] and best[1]<=unpacked[1]
    return unpacked,best,mode


PREFIX_KERNEL_BASIS=(15,51,85,150,273,530,1044,2071)
PREFIX_MOMENT=33777


def prefixed_prices(q):
    d0=default_rank(q)
    M=1<<q
    base=((1<<d0)-1)*3**q//M
    initial=local_bill(q,WIDTH,d0,base,packet=True)
    best=initial
    dimension=None
    if q>=12:
        for d in range(max(8,d0-1),min(d0+2,q-4)+1):
            numerator=(PREFIX_MOMENT<<(d-8))-(1<<12)
            W=numerator*3**(q-12)//(1<<(q-12))
            if W>=M:
                continue
            width=WIDTH
            h=12
            K=1<<(q-d)
            touched=min(1<<(q-h), K//16)
            option=(width*(W+K)+(h+1)*touched,
                    width*W+packet_wire_bits(width,K),initial[2])
            if option[0]<best[0] and option[1]<=initial[1]:
                best=option
                dimension=d
    return initial,best,dimension



PREFIX_MENU={
    1:((1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),265721),
    2:((1, 2, 3, 3, 2, 3, 2, 2, 3, 1, 1, 1),132921),
    3:((1, 2, 4, 4, 3, 1, 3, 6, 5, 5, 7, 2),66744),
    5:((1, 2, 4, 8, 16, 22, 7, 11, 14, 21, 19, 31),17696),
    6:((1, 2, 4, 8, 16, 32, 55, 58, 31, 44, 43, 57),9936),
    7:((1, 2, 4, 8, 16, 32, 64, 75, 62, 37, 114, 93),6417),
    8:((1, 2, 4, 8, 16, 32, 64, 128, 179, 188, 93, 118),4912),
}


def prefixed_menu_prices(q):
    initial,incumbent,_=prefixed_prices(q)
    best=incumbent
    choice=None
    if q<12:
        return initial,best,choice
    M=1<<q
    d0=default_rank(q)
    multiplier=3**(q-12)
    divisor=1<<(q-12)
    for t,(_,Z) in sorted(PREFIX_MENU.items()):
        a=12-t
        for d in range(max(a,d0-1),min(d0+2,q-t)+1):
            W=((Z<<(d-a))-(1<<12))*multiplier//divisor
            if W>=M:
                continue
            K=1<<(q-d)
            J=min(M>>12,K>>t)
            option=(WIDTH*(W+K)+13*J,WIDTH*W+packet_wire_bits(WIDTH,K),initial[2])
            if option[1]<=incumbent[1] and option<best:
                best=option
                choice=t,d
    return initial,best,choice


def verify_low_prefix_menu():
    for t,(columns,Z) in PREFIX_MENU.items():
        assert rank(columns)==t
        spectrum=[sum(((a&c).bit_count()&1)<<j for j,c in enumerate(columns))
                  for a in range(1,1<<t)]
        checks=[sum(((c>>h&1)<<j) for j,c in enumerate(columns)) for h in range(t)]
        direct=sum(1<<(12-u.bit_count()) for u in range(1<<12)
                   if all(not ((u&v).bit_count()&1) for v in checks))
        assert direct==Z and (Z<<t)==sum(3**(12-u.bit_count()) for u in [0]+spectrum)
    strict=defaultdict(int)
    for q in range(1,2001):
        _,old,_=prefixed_prices(q)
        _,new,choice=prefixed_menu_prices(q)
        assert new[0]<=old[0] and new[1]<=old[1] and new[2]==old[2]
        if choice is not None:
            assert new[0]<old[0]
            strict[choice[0]]+=1
    assert dict(strict)=={1:17,2:22,3:39,5:5,6:6,7:5,8:9}
    print('new kernel choices and strictly improved dimensions',*sorted(strict.items()))
    z3=Fraction(PREFIX_MENU[3][1]*8,3**12)
    z4=Fraction(2224,2187)
    packet=1+Fraction(1,12*1024)
    assert (2*z4-1)*Fraction(49,100)>packet/2
    assert (2*z3-1)*Fraction(491,1000)<Fraction(1,2)
    assert 4*z4-1>3*packet
    rows=catalog()
    for q in (12,24,36,39,73,82,94,97,195,279,526,804,1199,2000):
        n=WIDTH<<q
        previous=retuned_default_cubes(n,rows,prefixed_prices)
        latest=tune_default_cubes(n,rows)
        assert latest[1][0]<=previous[1][0] and latest[1][1]<=previous[1][1]
        if latest[1][0]<previous[1][0] and q in (24,73,82,94):
            print('complete pure menu prices',q,previous[1][:2],latest[1][:2])


def tune_default_cubes(n,rows):
    return retuned_default_cubes(n,rows,prefixed_menu_prices)


def retuned_default_cubes(n,rows,local_prices):
    _,old,mode=chosen_packet(n,rows)
    tail=n if mode is None else max(0,n-(mode[1]<<mode[0]))
    total=list(old)
    words=tail//WIDTH
    for q in range(words.bit_length()):
        if words>>q&1:
            a,b,_=local_prices(q)
            for j in range(2):
                total[j]+=b[j]-a[j]
    assert total[0]<=old[0] and total[1]<=old[1] and total[2]==old[2]
    return old,tuple(total),mode


def verify_dual_prefix():
    check=list(range(4,16))
    code=[0]
    for word in PREFIX_KERNEL_BASIS:
        assert all(not ((word & sum(((v>>i&1)<<j) for j,v in enumerate(check))).bit_count()&1)
                   for i in range(4))
        code.extend([w^word for w in code])
    assert len(set(code))==256
    assert sum(1<<(12-x.bit_count()) for x in code)==PREFIX_MOMENT
    D=[sum(((a&v).bit_count()&1)<<j for j,v in enumerate(check)) for a in range(1,16)]
    assert sorted(x.bit_count() for x in D)==[6]*12+[8]*3
    assert Fraction(16*PREFIX_MOMENT,3**12)==Fraction(2224,2187)
    qhits=[]
    for q in range(1,1001):
        a,b,d=prefixed_prices(q)
        if a[0]>b[0]:
            assert b[1]<=a[1] and a[2]==b[2] and d is not None
            qhits.append(q)
    assert (len(qhits),qhits[0],qhits[-1])==(468,36,997)
    print('dual prefix kernel and exact moment',*PREFIX_KERNEL_BASIS,PREFIX_MOMENT)
    print('strict prefix dimensions through 1000, first and last',len(qhits),qhits[0],qhits[-1])
    rows=catalog()
    for q in (36,37,38,39,41,43,70,103,141,162,997):
        n=WIDTH<<q
        a,b,mode=retuned_default_cubes(n,rows,prefixed_prices)
        assert a[0]>=b[0] and a[1]>=b[1] and a[2]==b[2]
        if q in (36,39,162):
            assert b[0]<a[0]
            print('complete pure cube prices',q,a[:2],b[:2])


def best_coset_label_overhead(q,d,h,A):
    K=1<<(q-d)
    if h==0:
        return K
    regular_A=min(A,h-1)
    regular_J=min(1<<(q-h),K>>(h-regular_A))
    regular=h*regular_J+(K>>h) if regular_J else 0
    if A<h:
        return regular
    singleton=h*K-(h-1)*max(1,K>>h)
    return max(regular,singleton)


def coset_price_saving(q,d,h,known_rank):
    K=1<<(q-d)
    bins=1<<(q-h)
    if known_rank is None:
        cap=min(d,h)
        old=(h+1)*min(K,bins)
    else:
        cap=known_rank
        old=(h+1)*min(bins,K>>(h-cap))
    new=best_coset_label_overhead(q,d,h,cap)
    assert new<=old
    return old-new


def default_coset_params(q):
    _,_,choice=prefixed_menu_prices(q)
    if choice is not None:
        t,d=choice
        return d,12-t
    _,_,d=prefixed_prices(q)
    if d is not None:
        return d,8
    return default_rank(q),None


def final_coset_prices(n,rows):
    old,chosen,mode=tune_default_cubes(n,rows)
    tail=n if mode is None else max(0,n-(mode[1]<<mode[0]))
    saving=0
    if mode is not None:
        q,b=mode
        d,R,columns,A=rows[q]
        saving+=coset_price_saving(q,d,11,A)
    words=tail//WIDTH
    for q in range(words.bit_length()):
        if words>>q&1:
            d,A=default_coset_params(q)
            saving+=coset_price_saving(q,d,min(12,q),A)
    return chosen,(chosen[0]-saving,*chosen[1:]),mode


def coset_values(masked_columns,h,d):
    low=rank(masked_columns[:h])
    high=masked_columns[h:]
    high_rank=rank(high)
    if low==h or high_rank==d:
        return 0
    return next(1<<j for j in range(d) if rank([*high,1<<j])>high_rank)


def syndromes(columns):
    value=[0]*(1<<len(columns))
    for f in range(1,len(value)):
        bit=f&-f
        value[f]=value[f^bit]^columns[bit.bit_length()-1]
    return value


def verify_coset_overheads():
    rng=Random(63314)
    counts=defaultdict(int)
    for q in range(1,8):
        for d in range(min(q,4)+1):
            for rep in range(7):
                cols=[1<<i for i in range(d)]
                cols.extend(rng.randrange(1<<d) for _ in range(q-d))
                rng.shuffle(cols)
                for y in range(1<<q):
                    masked=[c if y>>j&1 else 0 for j,c in enumerate(cols)]
                    if rank(masked)<d:
                        continue
                    wire=syndromes(masked)
                    for h in range(q+1):
                        H=1<<h
                        canonical=[0]*(1<<d)
                        groups=[set() for _ in range(1<<d)]
                        for f,s in enumerate(wire):
                            if f%H:
                                groups[s].add(f//H)
                            else:
                                canonical[s]+=1
                        price=[h*len(g)+count for g,count in zip(groups,canonical,strict=True)]
                        A=rank(cols[:h])
                        s=coset_values(masked,h,d)
                        assert price[s]==min(price) and price[s]<=best_coset_label_overhead(q,d,h,A)
                        counts['cases']+=1
                        counts['strict']+=price[s]<price[0]
                        counts['nonzero']+=s!=0
                        counts['singleton']+=rank(masked[:h])==h
    print('exact coset overheads, strict actual, nonzero syndromes, singleton fibers',
          *(counts[k] for k in ('cases','strict','nonzero','singleton')))
    improvements=0
    for q in range(1,1001):
        d,A=default_coset_params(q)
        improvements+=coset_price_saving(q,d,min(12,q),A)>0
    assert improvements==996
    print('strict probe prices through dimension 1000',improvements)
    rows=catalog()
    for q in (24,36,73,94,156,162):
        n=WIDTH<<q
        a,b,mode=final_coset_prices(n,rows)
        assert a[0]>b[0] and a[1:]==b[1:]
        print('complete pure coset prices',q,a[0],b[0])


def width_bits(u, bits):
    return [(u>>j)&1 for j in range(bits)]


def value(bits, start, width):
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
        keys={value(packet,offset+j*e,e) for j in range(count)}
        assert len(keys)==count and max(keys)<K
        offset+=count*e
    decoded=[]
    B=1<<b
    for i in range(K):
        if i in keys:
            decoded.append(B)
        else:
            decoded.append(value(packet,offset,b))
            offset+=b
    assert not any(packet[offset:])
    return decoded


def verify_packets():
    exhaustive=0
    random_checks=0
    for K in range(8):
        b=2+max(0,(K-1).bit_length())
        B=1<<b
        for data in product((0,B-1,B),repeat=K):
            assert unpack(pack(data,b),K,b)==list(data)
            exhaustive+=1
    rng=Random(4390)
    for K in (*range(1,80),95,127,128,129,255,256,257,511,512,513,1023,1024,1025,2048):
        b=(K-1).bit_length()+2
        B=1<<b
        for count in sorted({0,1,K//3,K//2,K-1,K}):
            positions=set(rng.sample(range(K),count))
            data=[B if i in positions else rng.randrange(B) for i in range(K)]
            encoded=pack(data,b)
            assert unpack(encoded,K,b)==data
            assert len(encoded)==b*K+1
            random_checks+=1
    return exhaustive,random_checks


def pack_block(values,b):
    return [bit for j in range(0,len(values),1024)
            for bit in pack(values[j:j+1024],b)]


def unpack_block(packet,K,b):
    assert len(packet)==packet_wire_bits(b,K)
    values=[]
    offset=0
    for j in range(0,K,1024):
        k=min(K-j,1024)
        end=offset+b*k+1
        values.extend(unpack(packet[offset:end],k,b))
        offset=end
    assert offset==len(packet)
    return values


def verify_packet_boundaries():
    rng=Random(59915)
    checked=0
    for b in (12,13,23):
        B=1<<b
        for K in (0,1,7,1023,1024,1025,2047,2048,2049,4000):
            for distribution in (0,1,2):
                seq=[B if distribution==2 or (distribution==1 and j%137==1)
                     else rng.randrange(B) for j in range(K)]
                bits=pack_block(seq,b)
                assert len(bits)==packet_wire_bits(b,K)
                assert unpack_block(bits,K,b)==seq
                checked+=1
    return checked


def bits(x,w):
    return [(x>>i)&1 for i in range(w)]


def read(s,i,w):
    return sum(s[i+j]<<j for j in range(w))


def sign(x,y):
    return 1-2*((x&y).bit_count()&1)


def physical_small():
    rng=Random(223)
    tests=0
    for q,d in ((1,0),(2,1),(3,1),(4,2),(5,2),(6,3)):
        N=1<<q
        cols=[rng.randrange(1<<d) for _ in range(q)]
        for i in range(d):
            cols[i]=1<<i
        h=min(3,q)
        b=5
        Q=(1<<b)+1
        data=[rng.randrange(1<<b) for _ in range(N)]
        spectrum=[sum(sign(i,j)*data[j] for j in range(N))%Q for i in range(N)]
        state=[]
        group=1<<h
        for start in range(0,N,group):
            values=spectrum[start:start+group]
            absent=min(set(range(group))-set(values[1:]))
            state+=bits(absent,h)+bits(values[0],b+1)
            for a in values[1:]:
                state+=bits(a-int(a>absent),b)
        offset=h+1+(b<<h)
        assert len(state)==offset*(N>>h)

        def field(i):
            g,j=divmod(i,group)
            start=g*offset
            if not j:
                return read(state,start+h,b+1)
            missing=read(state,start,h)
            a=read(state,start+h+1+j*b,b)
            return a+int(a>=missing)

        assert [field(i) for i in range(N)]==spectrum
        code=[sum(((a&c).bit_count()&1)<<i for i,c in enumerate(cols))
              for a in range(1<<d)]
        E={x for x in range(N) if any(not (x&a) for a in code[1:])}
        for x,y in product(range(N),repeat=2):
            target=x^y
            V={a&y for a in code}
            if len(V)<len(code):
                assert y in E and data[x^y]==data[target]
            else:
                masked_cols=[col if y>>j&1 else 0 for j,col in enumerate(cols)]
                coset=coset_values(masked_cols,h,d)
                S=[s for s,value in enumerate(syndromes(masked_cols)) if value==coset]
                touched=defaultdict(int)
                for s in S:
                    touched[s>>h]+=1
                a=rank(col for j,col in enumerate(cols[:h]) if y>>j&1)
                assert all(count==1<<(h-a) for count in touched.values())
                assert len(S)==N>>d
                source=[field(s) for s in S]
                decoded=unpack_block(pack_block(source,b),len(S),b)
                assert decoded==source
                value=sum(sign(target,s)*z for s,z in zip(S,decoded,strict=True))*pow(len(S),-1,Q)
                for j,a in enumerate(code[1:],1):
                    offset_y=y&((N-1)^a)
                    assert offset_y in E
                    value-=sign(coset,j)*data[x^offset_y]
                assert value%Q==data[target]
            tests+=1
    return tests


if __name__=='__main__':
    verify_bounds_fraction()
    verify_default_generators()
    print('directed alpha and 18 default generator checks passed')
    rows=catalog()
    assert list(rows)==list(range(152,161))
    assert physical_small()==5460
    print('addressed physical mask-target pairs',5460)
    improved=0
    selected=set()
    previous={q:v for q,v in rows.items() if q<=156}
    extended=0
    for q in rows:
        for w in range(12,24):
            for delta in (-(1<<q)//1024,-1,0,1,(1<<q)//4):
                n=(w<<q)+delta
                old,new,mode=chosen(n,rows)
                assert new[0]<=old[0] and new[1]<=old[1]
                assert new[2]<=n+(n+999)//1000+100
                improved+=new[0]<old[0]
                _,parent,_=chosen(n,previous)
                assert new[0]<=parent[0]
                extended+=new[0]<parent[0]
                if mode:
                    selected.add(mode[0])
    for q in rows:
        n=12<<q
        print('cube',q,*chosen(n,rows))
    assert improved==540 and selected==set(rows) and extended==240
    print('strict probe ceilings, selected atlas dimensions',improved,*sorted(selected))
    print('strict reductions from preceding guarded atlas',extended)
    print('exhaustive and sampled packet codec checks',*verify_packets())
    print('wire packet-boundary arrays',verify_packet_boundaries())
    improved=lower_probes=switched=largest=0
    sampled=set(range(2,65536,79))
    for q in rows:
        for w in range(12,24):
            for delta in (-(1<<q)//1024,-1,0,1,(1<<q)//4):
                sampled.add((w<<q)+delta)
    for n in sorted(sampled):
        _,_,old_mode=chosen(n,rows)
        old,new,mode=chosen_packet(n,rows)
        improved+=new[1]<old[1]
        lower_probes+=new[0]<old[0]
        switched+=mode!=old_mode
        largest=max(largest,old[1]-new[1])
    print('packet prices, strict communication, strict probes, switched plans, largest savings',
          len(sampled),improved,lower_probes,switched,largest)
    verify_dual_prefix()
    verify_low_prefix_menu()
    verify_coset_overheads()
