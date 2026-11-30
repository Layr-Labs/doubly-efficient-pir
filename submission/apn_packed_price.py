from functools import cache
from math import comb
from compact_peak_bins_replay import compare as incumbent
from replay import best_local_width, two_word_prices


CROPS = ((12, 3, range(1, 14)), (20, 5, range(2, 8)))


def previous_quote(n):
    if n < 65536:
        width = best_local_width(n)
        probes, replies, state = two_word_prices(n, width)
        words = (n-1)//width
        return probes, replies + 2*max(0, words.bit_length()-1), state
    return incumbent(n)[1]


def compare(n):
    before = previous_quote(n)
    for q, t, widths in CROPS:
        b, tail = divmod(n, 1 << q)
        if b in widths and not tail:
            ring = (1 << b) + 1
            width = (ring**(1 << t) - 1).bit_length()
            probes = (2 << (2*t))*width
            offer = probes, probes + 2*q, (1 << q)*width
            if probes < before[0] and offer[1] <= before[1]:
                assert offer[2] <= 38*n
                return before, offer, b
    return before, before, None


GRAPH=(0,0,0,15,0,10,3,6)
CUBIC=(8,17,18,20,25,28,32,40,52,64,72,82,84,96,104)


def graph_cube(b):
    L=(((1<<b)+1)**8-1).bit_length()
    return L,(33<<13) if b==2 else L<<14


def graph_quote(n):
    from inverse_f64_replay import bit_head_quote

    prior=bit_head_quote(n)
    b,r=divmod(n,1<<14)
    if 1<=b<=13 and r<=255:
        L,right=graph_cube(b)
        probes=256*L+r
        offer=(probes,probes+28,right)
        if offer[0]<prior[1][0] and offer[1]<=prior[1][1]:
            assert offer[2]+r<=38*n
            return prior[1],offer,(b,r,L)
    return prior


def graph_suffix_quote(n):
    from inverse_f64_replay import walsh_tail_plan

    prior=graph_quote(n)
    b,r=divmod(n,1<<14)
    if 1<=b<=13 and r:
        L,head=graph_cube(b)
        t,R,width,modes,literal=walsh_tail_plan(r,range(1,33))
        T=256*L+t
        offer=(T,T+28,head+R)
        if T<prior[1][0] and offer[1]<=prior[1][1] and max(head+r,offer[2])<=38*n:
            return prior[1],offer,(b,r,L,width,modes,literal)
    return prior


def graph_padded_quote(n):
    prior=graph_suffix_quote(n)
    b,rest=divmod(n,1<<14)
    b+=1
    if rest and b<=13:
        L,R=graph_cube(b)
        T=256*L
        offer=(T,T+28,R)
        if T<prior[1][0] and offer[1]<=prior[1][1] and R<=38*n:
            return prior[1],offer,(b,(b<<14)-n)
    return prior


def graph_rounded_quote(n,banked=False):
    from inverse_f64_replay import priced_walsh_block,tail_block_options

    prior=graph_rounded_quote(n) if banked else graph_padded_quote(n)
    b,r=divmod(n,1<<14)
    if 1<=b<=13 and r:
        L,head=graph_cube(b)
        options=[]
        for w in range(1,33):
            q=((r+w-1)//w-1).bit_length()
            volume=w<<q
            if q>14 or head+volume>38*n or (volume==r and not banked):
                continue
            if banked:
                rows=tail_block_options(w,q)
            else:
                t,state,d=priced_walsh_block(w,q)
                rows=((state,t,d,0),)
            for state,t,d,k in rows:
                if bool(k)==banked and head+state<=38*n:
                    options.append((t,state,w,q,d,k))
        if options:
            t,state,w,q,d,k=min(options)
            T=256*L+t
            offer=(T,T+28,head+state)
            if T<prior[1][0] and offer[1]<=prior[1][1]:
                plan=(b,r,w,q,d)
                return prior[1],offer,('banked',*plan,k) if banked else plan
    return prior


def graph_banked_quote(n):
    return graph_rounded_quote(n,True)


@cache
def graph_reachable_layout(q,d,k,adaptive):
    from inverse_f64_replay import (adaptive_banks,available_families,generator,
                                    orthogonal_flat,packed_coset_order)
    from itertools import product
    words,_=generator(q,d)
    rows=[words[1<<a] for a in range(d)]
    banks=adaptive_banks(q,d,k) if adaptive else tuple(product(*available_families(q,d)[:k]))
    pivots=[packed_coset_order(V)[1] for V in banks]
    kept=[set() for V in banks]
    for y in range(1<<q):
        masked=[y&row for row in rows]
        flat=orthogonal_flat(masked,q)
        if flat is None:
            continue
        j=next(j for j,V in enumerate(banks)
               if all(not (v&row).bit_count()%2 for v in V for row in masked))
        kept[j].update(u for u in flat if not u&pivots[j])
    return tuple((V,tuple(sorted(U))) for V,U in zip(banks,kept,strict=True))


@cache
def graph_shear_spectrum(q,d):
    from inverse_f64_replay import generator,walsh
    E=generator(q,d)[1]
    top,modulus=1<<(q-1),1<<(2*q+6)
    spectrum=walsh([int(i in E) for i in range(1<<q)],modulus)
    shear=min(range(top),key=lambda m:min(spectrum[top|m],modulus-spectrum[top|m]))
    return shear,spectrum,modulus


def graph_overlap(indicator,weights,modulus):
    from inverse_f64_replay import walsh
    W=walsh(weights,modulus)
    high=max(walsh([(u*v)%modulus for u,v in zip(W,indicator,strict=True)],modulus))
    assert high%len(weights)==0
    return high//len(weights)


@cache
def graph_trimmed_raw(w,q,d,r):
    shear,indicator,modulus=graph_shear_spectrum(q,d)
    top=1<<(q-1)
    transformed=[indicator[u^shear if u&top else u] for u in range(1<<q)]
    weights=[max(0,min(w,r-w*i)) for i in range(1<<q)]
    return graph_overlap(transformed,weights,modulus),shear


@cache
def graph_reverse(q):
    return tuple(int(f'{i:0{q}b}'[::-1],2) for i in range(1<<q))


@cache
def graph_permuted_raw(w,q,d,r):
    _,indicator,modulus=graph_shear_spectrum(q,d)
    N=1<<q
    reverse=graph_reverse(q)
    offers=[]
    for a in (1,5,29,40503,27947,43361):
        inv=pow(a,-1,N)
        weights=[max(0,min(w,r-w*((u*inv)%N))) for u in reverse]
        offers.append((graph_overlap(indicator,weights,modulus),a%N))
    return min(offers)


def graph_reachable_quote(n,trim=False):
    from inverse_f64_replay import PROJECTIONS,available_families,base_dimension,exact_raw_count,projection_admissible
    if trim:
        prior=graph_reachable_quote(n,trim=="permuted")
    else:
        prior=graph_banked_quote(n)
    b,r=divmod(n,1<<14)
    if not (1<=b<=13 and r):
        return prior
    L,head=graph_cube(b)
    before=prior[1]
    best=None
    for w in range(1,33):
        q=((r+w-1)//w-1).bit_length()
        if head+(r if trim else w<<q)>38*n or (trim and r==w<<q):
            continue
        base=base_dimension(q)
        shapes=[(d,k,False) for d in range(max(1,base-1),min(q,base+2)+1)
                for k in range(1,len(available_families(q,d))+1)]
        shapes.extend((d,k,True) for Q,d,k in PROJECTIONS if Q==q and projection_admissible(Q,d,k))
        for d,k,adaptive in shapes:
            bits=(((1<<w)+1)**(1<<k)-1).bit_length()
            raw=w*exact_raw_count(q,d)
            if trim:
                if trim=="permuted":
                    avg=(r*exact_raw_count(q,d)+(1<<q)-1)>>q
                    floor=256*L+avg+bits*(1<<(q-d-k))
                    if floor>=before[0] or floor+28>before[1]:
                        continue
                    peak,label=graph_permuted_raw(w,q,d,r)
                else:
                    peak,label=graph_trimmed_raw(w,q,d,r)
                if peak>=raw:
                    continue
                raw=peak
            T=256*L+raw+bits*(1<<(q-d-k))
            if T>before[0] or T+28>before[1] or (trim and T==before[0]):
                continue
            R=head+bits*sum(len(U) for _,U in graph_reachable_layout(q,d,k,adaptive))
            if R<=38*n and (T<before[0] or R<before[2]):
                shape=(b,r,w,q,d,k,adaptive)
                variant='permuted' if trim=='permuted' else 'trimmed'
                plan=(variant,*shape,label,raw) if trim else ('reachable',*shape)
                offer=((T,T+28,R),plan)
                if best is None or offer<best:
                    best=offer
    return (before,*best) if best else prior


def thin_absent_label(n,N,b):
    m=(n+b-1)//b
    return min(b,N.bit_length()) if m+(m<N)<1<<b else 0


def padded_thin_quote(n):
    prior=graph_reachable_quote(n,'permuted')
    after=prior[1]
    selected=None
    for d in (2,3) if n<65536 else ():
        q=2*d
        N=1<<q
        b=(n+N-1)//N
        if n==b*N:
            continue
        label=thin_absent_label(n,N,b)
        field=b+(not label)
        T=(2<<d)*field+label
        R=field*N
        if T<after[0] and T+2*q<=after[1] and R+label<=38*n:
            after=T,T+2*q,R
            selected=('thin-padded',(d,b,0,field,label))
    return (prior[1],after,selected) if selected else prior


@cache
def thin_packet_geometry(d):
    from thin_head_replay import selector
    offsets=selector(d)
    rows=tuple(tuple(sorted(z^u for u in offsets)) for z in range(1<<(2*d)))
    return rows,tuple(sorted(set(rows)))


def thin_packet_quote(n):
    prior=padded_thin_quote(n)
    before=prior[1]
    best=None
    for d in (2,3) if n<65536 else ():
        q=2*d
        N=1<<q
        count=len(thin_packet_geometry(d)[1])
        full,r=divmod(n,N)
        for b,tail in ((full,r),(full+bool(r),0)):
            if not b:
                continue
            label=thin_absent_label(n-tail,N,b)
            Q=(1<<b)+(-1 if label else 1)
            L=(Q**(1<<d)-1).bit_length()
            T=2*L+label+tail
            R=count*L+tail
            if T<before[0] and T+2*q<=before[1] and max(count*L+label,R)<=38*n:
                offer=((T,T+2*q,R),('thin-packet',d,b,tail,label,L,count))
                if best is None or offer<best:
                    best=offer
    return (before,*best) if best else prior


def thin_lane_offers(n):
    for g in range(1,17):
        N=4*g
        b0,r=divmod(n,N)
        for b,tail in ((b0,r),(b0+bool(r),0)):
            if b:
                label=thin_absent_label(n-tail,N,b)
                Q=(1<<b)+(-1 if label else 1)
                L=(Q**g-1).bit_length()
                yield (2*L+label+tail,4*L+label,4*L+tail),(g,b,tail,label,L)


def thin_lane_quote(n):
    prior=thin_packet_quote(n)
    if n>=65536:
        return prior
    before=prior[1]
    best=min((((T,T+4,R),('thin-lanes',*plan)) for (T,S,R),plan in thin_lane_offers(n)
              if T<before[0] and T+4<=before[1] and max(S,R)<=38*n),default=None)
    return (before,*best) if best else prior


def thin_head_splits(n):
    for d in (2,3):
        N=1<<(2*d)
        b,r=divmod(n,N)
        if b and r>=2:
            yield d,b,r,thin_absent_label(b*N,N,b)


def thin_coupled_lane_quote(n):
    prior=thin_lane_quote(n)
    if n>=65536:
        return prior
    before=prior[1]
    best=None
    for d,b,r,label in thin_head_splits(n):
        q,N=2*d,1<<(2*d)
        Q=(1<<b)+(-1 if label else 1)
        field=b+(not label)
        L=(Q**(1<<d)-1).bit_length()
        for packed,T0,R0 in ((False,(2<<d)*field,N*field),
                             (True,2*L,len(thin_packet_geometry(d)[1])*L)):
            for (t,S,R),tail in thin_lane_offers(r):
                T=T0+label+t
                C=T+2*q
                if T<before[0] and C<=before[1] and max(R0+label+S,R0+R)<=38*n:
                    offer=((T,C,R0+R),('thin-coupled',d,b,label,packed,tail))
                    if best is None or offer<best:
                        best=offer
    return (before,*best) if best else prior


@cache
def thin_joint_keys(d):
    rows,_=thin_packet_geometry(d)
    keys=tuple((row,(z&1)|(((z>>d)&1)<<1)) for z,row in enumerate(rows))
    return keys,tuple(sorted(set(keys)))


def thin_joint_quote(n,optional_labels=False):
    prior=thin_direct_codec_quote(n) if optional_labels else thin_coupled_lane_quote(n)
    if n>=65536:
        return prior
    before=prior[1]
    best=None
    kind='thin-optional' if optional_labels else 'thin-joint'
    for d,b,r,head_label in thin_head_splits(n):
        q=2*d
        K=len(thin_joint_keys(d)[1])
        for _,(g,w,literal,tail_label,_) in thin_lane_offers(r):
            labels={(head_label,tail_label)}
            if optional_labels:
                labels={(head_label,0),(0,tail_label),(0,0)}-labels
            for label,header in labels:
                Q=(1<<b)+(-1 if label else 1)
                Q1=(1<<w)+(-1 if header else 1)
                L=(Q**(1<<d)*Q1**g-1).bit_length()
                T=2*L+label+header+literal
                R=K*L+literal
                if T<before[0] and T+2*q<=before[1] and max(K*L+label+header,R)<=38*n:
                    tail=(g,w,literal,header,(Q1**g-1).bit_length())
                    offer=((T,T+2*q,R),(kind,d,b,label,tail,L,K))
                    if best is None or offer<best:
                        best=offer
    return (before,*best) if best else prior


def thin_direct_codec_quote(n):
    prior=thin_joint_quote(n)
    if n>=65536:
        return prior
    before=prior[1]
    shapes=[(2,4*g,g,4,'groups',g) for g in range(1,17)]
    for d in (2,3):
        q=2*d
        shapes.append((q,1<<q,1<<d,len(thin_packet_geometry(d)[1]),'thin',d))
    best=None
    for q,N,digits,K,mode,param in shapes:
        b0,r=divmod(n,N)
        for b,tail in ((b0,r),(b0+bool(r),0)):
            if not b or not thin_absent_label(n-tail,N,b):
                continue
            L=(((1<<b)+1)**digits-1).bit_length()
            T=2*L+tail
            C=T+2*q
            R=K*L+tail
            if T<before[0] and C<=before[1] and R<=38*n:
                offer=((T,C,R),('thin-direct',mode,param,b,tail,L,K))
                if best is None or offer<best:
                    best=offer
    return (before,*best) if best else prior


def thin_shared_sentinel_quote(n):
    prior=thin_joint_quote(n,True)
    if n>=65536:
        return prior
    before=prior[1]
    K=len(thin_packet_geometry(3)[1])
    b0,r=divmod(n,64)
    best=None
    for b,tail in ((b0,r),(b0+bool(r),0)):
        if b<4:
            continue
        header=1 if b>=8 else 8
        R=64*(b+1)+K*header+tail
        T=2*(8*b+1)+tail
        if T<=before[0] and T+12<=before[1] and R<before[2] and R<=38*n:
            offer=((T,T+12,R),('thin-shared',b,tail,header,K))
            if best is None or offer<best:
                best=offer
    return (before,*best) if best else prior


def graph_shared_sentinel_quote(n):
    prior=thin_shared_sentinel_quote(n)
    if not 65536<=n<(14<<14) or prior[2] is None:
        return prior
    _,(T,C,R),plan=prior
    b=plan[1] if isinstance(plan[0],str) else plan[0]
    L,old=graph_cube(b)
    H=1 if b>=8 else 8
    new=(b+1+H)<<14
    assert 4<=b<=13 and C==T+28 and T>=256*L and new<old<=R
    return prior[1],(T,C,R-old+new),('graph-shared',b,H,plan)


@cache
def graph_sentinel_budget(b,k):
    h=k.bit_length()
    widths=[(comb(1024,j)-1).bit_length() for j in range(k+1)]
    small=128-max(1+h+e-b*j for j,e in enumerate(widths))
    gain=min(small,(k+1)*(b-4)-1)
    return gain,(b+10+h+widths[-1])<<14


def graph_query_sentinel_quote(n):
    prior=graph_shared_sentinel_quote(n)
    if not isinstance(prior[2],tuple) or prior[2][0]!='graph-shared':
        return prior
    _,(T,C,R),plan=prior
    _,b,H,_=plan
    if b<5:
        return prior
    old=(b+1+H)<<14
    best=None
    for k in (0,1,2,4,8,12,16,24,32):
        gain,new=graph_sentinel_budget(b,k)
        right=R-old+new
        if gain>0 and max(right,new+32766)<=38*n:
            offer=((T-2*gain,C-2*gain,right),('graph-query-sentinel',k,plan))
            if best is None or offer<best:
                best=offer
    return (prior[1],*best) if best else prior


def graph_left_suffix(plan):
    if isinstance(plan[0],str):
        return plan[2] if plan[0] in ('permuted','trimmed') else plan[3]<<plan[4]
    if len(plan)==2:
        return 0
    return plan[2]<<plan[3] if len(plan)==5 else plan[1]


def graph_exact_query_quote(n):
    prior=graph_query_sentinel_quote(n)
    if not 65536<=n<(14<<14):
        return prior
    return graph_funded_query(n,prior,graph_placement_pages(n),'graph-exact-query')


def graph_placement_pages(n):
    b,r=divmod(n,1<<14)
    pages=[(b,r,0,256*(8*b+1)+r,('literal',r))]
    if r:
        pages.append((b+1,0,0,256*(8*(b+1)+1),('padded',)))
    shared=graph_shared_sentinel_quote(n)
    if shared[2] and shared[2][0]=='graph-shared':
        _,h,H,plan=shared[2]
        T,_,R=shared[1]
        pages.append((h,graph_left_suffix(plan),R-((h+1+H)<<14),T,plan))
    return pages


def graph_funded_query(n,prior,pages,tag,options=None):
    before=prior[1]
    best=None
    for h,left,right,T,plan in pages:
        if options is not None:
            rows=options.get(h,())
        elif 5<=h<=13:
            rows=((k,*graph_sentinel_budget(h,k)) for k in range(33))
        else:
            continue
        for k,gain,head in rows:
            t=T-2*gain
            R=right+head
            price=(t,t+28,R)
            improves=t<before[0] or R<before[2]
            if gain>0 and t<=before[0] and t+28<=before[1] and improves and max(R,left+head)<=38*n:
                if best is None or price<best[0]:
                    best=price,(tag,h,k,left,right,plan)
    return (before,*best) if best else prior



def graph_repriced_codes_quote(n):
    from inverse_f64_replay import priced_walsh_block,tail_block_options,walsh_tail_plan

    prior=graph_exact_query_quote(n)
    b,r=divmod(n,1<<14)
    if not 5<=b<=13 or not r:
        return prior
    head=256*(8*b+1)
    t,R,w,modes,literal=walsh_tail_plan(r,range(1,33))
    pages=[(b,r,R,head+t,('coded',w,modes,literal))]
    for w in range(1,33):
        q=((r+w-1)//w-1).bit_length()
        if q>14:
            continue
        left=w<<q
        t,R,d=priced_walsh_block(w,q)
        pages.append((b,left,R,head+t,('rounded',w,q,d)))
        for R,t,d,k in tail_block_options(w,q):
            if k:
                pages.append((b,left,R,head+t,('banked',w,q,d,k)))
    return graph_funded_query(n,prior,pages,'graph-repriced-codes')


def graph_repriced_reachable_quote(n):
    from inverse_f64_replay import (PROJECTIONS,available_families,base_dimension,
                                    exact_raw_count,projection_admissible)

    prior=graph_repriced_codes_quote(n)
    b,r=divmod(n,1<<14)
    if not 5<=b<=13 or not r:
        return prior
    T,C,_=prior[1]
    gain=max((g for k in range(33) for g,H in [graph_sentinel_budget(b,k)]
              if H+r<=38*n),default=0)
    if gain<=0:
        return prior
    head=256*(8*b+1)
    limit=min(T,C-28)+2*gain-head
    pages=[]
    for w in range(1,33):
        q=((r+w-1)//w-1).bit_length()
        if q>14:
            continue
        N=1<<q
        p=base_dimension(q)
        shapes=[(d,k,False) for d in range(max(1,p-1),min(q,p+2)+1)
                for k in range(1,len(available_families(q,d))+1)]
        shapes.extend((d,k,True) for Q,d,k in PROJECTIONS if Q==q and projection_admissible(Q,d,k))
        for d,k,adaptive in shapes:
            E=exact_raw_count(q,d)
            L=(((1<<w)+1)**(1<<k)-1).bit_length()
            t=L*(1<<(q-d-k))
            if t+(r*E+N-1)//N>limit:
                continue
            rows=[(w*E,w*N,'rounded-live',0)]
            if r<w*N:
                peak,label=graph_trimmed_raw(w,q,d,r)
                rows.append((peak,r,'balanced-live',label))
                peak,label=graph_permuted_raw(w,q,d,r)
                rows.append((peak,r,'permuted-live',label))
            for raw,left,kind,label in rows:
                if t+raw<=limit:
                    right=L*sum(len(U) for _,U in graph_reachable_layout(q,d,k,adaptive))
                    plan=kind,w,q,d,k,adaptive,label,raw
                    pages.append((b,left,right,head+t+raw,plan))
    return graph_funded_query(n,prior,pages,'graph-repriced-reachable')


def dense_cell_charge(b,r,j):
    H=(1,5,8,11,11,11,11,11,11) if b<8 else (1,)+(9,)*8
    a,t=divmod(j,r)
    return (r-t)*H[a]+t*H[min(a+1,8)]-b*j


@cache
def row_bundle_code(b,m,L,capped=False,cells=False):
    p=L-b*m
    counts=tuple(comb(m,k) for k in range(m))
    debit=tuple(dense_cell_charge(b,m//8,j) if cells else m-b*j
                for j in range(1,m+1))
    def fit(H):
        free=1<<H
        for k,count in enumerate(counts):
            free-=count<<max(0,H-p-b*k)
            if free<=0:
                break
            if capped or H==p+b*k:
                D=H-free.bit_length()+1
                if D+debit[k]<=p:
                    return H,k,D

    if not capped:
        return next((u for H in range(p,L,b) if (u:=fit(H))),None)
    low,high=0,L
    while high-low>1:
        mid=(high+low)//2
        if fit(mid):
            high=mid
        else:
            low=mid
    return fit(high)


@cache
def row_interval_keys():
    terms=[(u,m^u) for m in CUBIC if m.bit_count()==3
           for u in (1,2,4,8,16,32,64) if m&u]
    G=[]
    for x in range(128):
        g=0
        for u,m in terms:
            if x&m==m:
                g^=u
        G.append(g)
    kernels=tuple(sum(1<<x for x in range(128) if not G[x^v]^G[x]^G[v])
                  for v in range(128))
    rows=tuple((x&~48)|((x&16)<<1)|((x&32)>>1) for x in range(128))
    result=[]
    for t,v in enumerate(rows):
        kernel=(1<<128)-1
        keys=[]
        for u in rows[t:]:
            kernel&=kernels[u^v]
            keys.append(16384//kernel.bit_count())
        result.append(keys)
    return result


@cache
def row_interval_frontier(b,cells=False):
    Q=(1<<b)+1
    width=[(Q**(8*r)-1).bit_length() for r in range(129)]
    single=row_bundle_code(b,8,width[1],True)[0] if b<4 else 8
    H=[0,single]+[row_bundle_code(b,8*r,width[r],True)[0] for r in range(2,129)]
    cell=[None,None]+[row_bundle_code(b,8*r,width[r],True,True)
                      for r in range(2,129)] if cells else [None]*129
    dp=[{} for _ in range(129)]
    dp[0][0]=(0,())
    for t,keys in enumerate(row_interval_keys()):
        for r,K in enumerate(keys,1):
            gain=r*width[1]-width[r]
            prefix=K*H[r]
            group=r
            if cell[r]:
                cost=K*cell[r][0]+128*r*(1 if b>=8 else 8)
                if cost<prefix:
                    prefix,group=cost,-r
            state=128*r*(b+1)+prefix
            dst=dp[t+r]
            for g,(S,groups) in dp[t].items():
                offer=S+state,groups+(group,)
                key=g+gain
                if key not in dst or offer<dst[key]:
                    dst[key]=offer
    return tuple(sorted(dp[-1].items()))


def noncontiguous_profiles(b):
    if b==4:
        half=((10,5),)*2+((7,4),)*6+((2,2),)
        return (half*2,)
    if b==5:
        return (((14,5),)*4+((8,6),)+((8,4),)*8,)
    cross=((21,6),(21,6),(22,6))
    return cross*2,cross+((16,5),)*4


def crossed_row_frontier(b):
    Q=(1<<b)+1
    L=(Q**8-1).bit_length()
    for profile in noncontiguous_profiles(b):
        gain=128*L
        state=(b+1)*16384
        for r,rank in profile:
            P=(Q**(8*r)-1).bit_length()
            gain-=P
            state+=(128<<rank)*row_bundle_code(b,8*r,P,True)[0]
        yield gain,(state,tuple(r for r,_ in profile))


@cache
def row_bundle_frontier(b,mode):
    if mode==10:
        return row_interval_frontier(b)
    if mode==9:
        return row_interval_frontier(b,True)
    if mode==8:
        return ((36,(1810432,((7,)*8+(4,4))*2)),)
    if mode>=6:
        return tuple(crossed_row_frontier(b))
    if mode==5:
        return row_interval_frontier(b)
    Q=(1<<b)+1
    L=(Q**8-1).bit_length()
    dp=[{} for _ in range(129)]
    sizes=(1,2,4,8,16,32,64,128)[:3 if mode<2 else 8 if mode==4 else 5]
    dp[0][0]=(0,(0,)*(7 if mode==4 else 4))
    for j,m in enumerate(sizes,-1):
        P=(Q**(8*m)-1).bit_length()
        if m==1:
            S=128*(b+9)
        elif mode:
            H,_,_=row_bundle_code(b,8*m,P,mode>=3)
            S=128*m*(b+1)+min(256*m,16384)*H
        else:
            S=256*m*P
        g=m*L-P
        for rows in range(m,129):
            dst=dp[rows]
            for value,(state,counts) in dp[rows-m].items():
                key=value+g
                offer=(state+S,tuple(c+(i==j) for i,c in enumerate(counts)))
                if key not in dst or offer<dst[key]:
                    dst[key]=offer
    return tuple(sorted(dp[-1].items()))


def graph_row_quote(n,mode):
    if mode==10:
        prior=graph_padded_group_quote(n)
    elif mode==9:
        prior=graph_paired_leftovers_quote(n)
    elif mode==8:
        prior=graph_punctured_field_quote(n)
    else:
        prior=graph_row_quote(n,mode-1) if mode else graph_repriced_reachable_quote(n)
    low,high=((4,6),(4,6),(5,6),(7,8) if n>=7<<14 else (4,6),(4,13),(4,13),(8,8),(4,5),(4,4),(4,13),(1,3))[mode]
    if not (2 if mode==10 else 65536)<=n<((high+1)<<14):
        return prior
    before=prior[1]
    best=None
    tag=('graph-row-bundle','graph-ranked-bundle','graph-expanded-row','graph-capped-row','graph-long-row','graph-variable-row','graph-crossed-row','graph-subcell-row','graph-paired-leftovers','graph-cell-escape','graph-low-rows')[mode]
    for h,left,right,T,layout in graph_placement_pages(n):
        if not low<=h<=high:
            continue
        if mode==10:
            T=256*graph_cube(h)[0]+left
        for gain,(S,counts) in row_bundle_frontier(h,mode):
            if mode==9 and min(counts)>=0:
                continue
            t=T-2*gain
            R=S+right
            price=t,t+28,R
            if gain and (mode!=4 or any(counts[4:])) and t<=before[0] and t+28<=before[1] and max(S+left,R)<=38*n:
                if (t<before[0] or R<before[2]) and (best is None or price<best[0]):
                    bundle=(counts,) if mode>=2 else (counts[1],counts[0])
                    best=price,(tag,h,*bundle,left,right,layout)
    return (before,*best) if best else prior


def graph_low_rows_quote(n):
    return graph_row_quote(n,10)


def graph_row_bundle_quote(n,ranked=False):
    return graph_row_quote(n,int(ranked))


def graph_expanded_row_quote(n):
    return graph_row_quote(n,2)


def graph_capped_row_quote(n):
    return graph_row_quote(n,3)


def graph_long_row_quote(n):
    return graph_row_quote(n,4)


def graph_variable_row_quote(n):
    return graph_row_quote(n,5)


def graph_crossed_row_quote(n):
    return graph_row_quote(n,6)


def graph_subcell_row_quote(n):
    return graph_row_quote(n,7)


def graph_wide_field_quote(n):
    prior=graph_subcell_row_quote(n)
    if not 13<<14<=n<19<<14:
        return prior
    from inverse_f64_replay import walsh_tail_plan

    before=prior[1]
    b,r=divmod(n,1<<14)
    best=None
    for h,real,tail in ((b,n-r,r),(b+1,n,0)):
        if not 14<=h<=18:
            continue
        count=(real+h-1)//h+(real<h<<14)
        label=count.bit_length() if count<1<<h else 0
        S=(h+2*(not label))<<14
        head=(h<<11)+(label or 256)
        shells=[(tail,0,('literal',tail))]
        if tail:
            t,R,w,modes,lit=walsh_tail_plan(tail,range(1,33))
            shells.append((t,R,('coded',tail,w,modes,lit)))
        for cost,right,suffix in shells:
            T=head+cost
            R=S+right
            price=T,T+28,R
            if T<=before[0] and T+28<=before[1] and max(S+tail+label,R)<=38*n:
                if (T<before[0] or R<before[2]) and (best is None or price<best[0]):
                    best=price,('graph-wide-field',h,real,label,suffix)
    return (before,*best) if best else prior


def graph_punctured_field_quote(n):
    prior=graph_wide_field_quote(n)
    S=14<<14
    if S-28<n<S:
        cut=max(0,n-S+14)
        T=2048*14+14+cut
        price=(T,T+28,S)
        before=prior[1]
        if T<=before[0] and T+28<=before[1] and (T<before[0] or S<before[2]):
            assert S+14+cut<=38*n
            return before,price,('graph-punctured-field',n-cut,cut)
    return prior


def graph_paired_leftovers_quote(n):
    return graph_row_quote(n,8)


def graph_cell_escape_quote(n):
    return graph_row_quote(n,9)


def graph_split_cell_quote(n,four=False,padded=False):
    prior=graph_width_four_quote(n) if padded else graph_cell_escape_quote(n)
    if padded and not n%16384:
        return prior
    h=(n+16383*padded)>>14
    if h==5:
        choices=((81,2179072,False),(82,2949120,True))
        tag='graph-split-cell'
    elif h==4 and (four or padded):
        choices=((36,1810432,False),) if padded else ((37,2609152,False),)
        tag='graph-width-four'
    else:
        return prior
    if padded:
        tag='graph-padded-groups'
    best=None
    for b,left,right,T,layout in graph_placement_pages(n):
        if b!=h or (padded and layout!=('padded',)):
            continue
        for g,S,repeat in choices:
            t=T-2*g
            price=t,t+28,S+right
            before=prior[1]
            if t<=before[0] and t+28<=before[1] and S+max(left,right)<=38*n:
                if (t<before[0] or price[2]<before[2]) and (best is None or price<best[0]):
                    best=price,(tag,h,repeat,left,right,layout)
    return (prior[1],*best) if best else prior


def graph_width_four_quote(n):
    return graph_split_cell_quote(n,True)


def graph_padded_group_quote(n):
    return graph_split_cell_quote(n,padded=True)


def graph_projected_six_quote(n,grouped=False):
    prior=graph_projected_six_quote(n) if grouped else graph_low_rows_quote(n)
    if not 8192<n<16384:
        return prior
    before=prior[1]
    r=max(0,n-12288)
    states=((50,448512),(49,377856)) if grouped else ((0,94208),)
    for gain,S in states:
        T=2944-2*gain+r
        C=T+24
        if T<=before[0] and C<=before[1] and S+r<=38*n:
            if T<before[0] or S<before[2]:
                plan=('graph-projected-six-groups',gain,r) if grouped else ('graph-projected-six',3,r,23)
                return before,(T,C,S),plan
    return prior


def graph_projected_six_grouped_quote(n):
    return graph_projected_six_quote(n,True)


def graph_compatible_six_quote(n):
    prior=graph_projected_six_grouped_quote(n)
    r=max(0,n-12288)
    T,C,S=2842+r,2866+r,258048
    before=prior[1]
    if 8192<n<16384 and T<=before[0] and C<=before[1] and S+r<=38*n:
        if T<before[0] or S<before[2]:
            return before,(T,C,S),('graph-compatible-six',51,r)
    return prior


def graph_compatible_seven_quote(n):
    prior=graph_compatible_six_quote(n)
    if not 49152<n<98304:
        return prior
    options={4:((36,36,1699840),(37,37,2553856)),5:((82,82,2506752),)}
    return graph_funded_query(n,prior,graph_placement_pages(n),'graph-compatible-seven',options)


def graph_certificate():
    for beta in range(128):
        q=sum((beta&x)==x for x in CUBIC)&1
        total=sum((-1)**((beta&(i|v<<3)).bit_count()&1)
                  for i,v in enumerate(GRAPH))
        assert beta==0 or not total or q
    print('cubic graph support checked 128')


def graph_price_replay(extended=False):
    graph_certificate()
    wins=0
    quote=graph_suffix_quote if extended else graph_quote
    tails=(255,256,511,1023,2047,4095,8191,8192,12287,16383) if extended else (0,1,29,255)
    for b in range(1,14):
        for r in tails:
            n=(b<<14)+r
            before,after,plan=quote(n)
            if plan and len(plan)==(6 if extended else 3) and plan[:2]==(b,r):
                print('cubic graph guard',n,before,after,plan,flush=True)
                wins+=1
    print('cubic graph strict guarded prices',wins,flush=True)


def graph_padded_replay(rounded=False,banked=False):
    tails=(29,127,255,256,511,512,777,1023,1024,1333,2047,3099,4095,4096,6143,7777,8191,8192,10023,12287,15001,16383)
    if banked=="permuted":
        quote,shift,arity,kind=lambda n:graph_reachable_quote(n,'permuted'),0,10,'permuted trim'
    elif banked=="trimmed":
        quote,shift,arity,kind=lambda n:graph_reachable_quote(n,True),0,10,'balanced trim'
    elif banked=="reachable":
        quote,shift,arity,kind=graph_reachable_quote,0,8,'reachable suffix'
    elif banked:
        quote,shift,arity,kind=graph_banked_quote,0,7,'banked suffix'
    elif rounded:
        quote,shift,arity,kind=graph_rounded_quote,0,5,'rounded suffix'
        tails=(29,127,255,511,777,1023,1333,2047,3099,4095,6143,7777,8191,8192,10023,12287,15001,16383)
    else:
        quote,shift,arity,kind=graph_padded_quote,1,2,'padded'
        tails=(4095,6143,8191,8192,10239,12287,14335,15359,16383)
    wins=0
    for b in range(1,14):
        for r in tails:
            n=((b-shift)<<14)+r
            before,after,plan=quote(n)
            if plan and len(plan)==arity and (banked!="permuted" or plan[0]=="permuted"):
                print('cubic graph',kind,'guard',n,before,after,plan,flush=True)
                wins+=1
    print('cubic graph',kind,'strict prices',wins,flush=True)


if __name__ == '__main__':
    import sys

    if sys.argv[1:]==['--cubic-graph-permuted-trim']:
        graph_padded_replay(banked='permuted')
        sys.exit()
    if sys.argv[1:]==['--cubic-graph-balanced-trim']:
        graph_padded_replay(banked='trimmed')
        sys.exit()
    if sys.argv[1:]==['--cubic-graph-reachable-suffix']:
        graph_padded_replay(banked='reachable')
        sys.exit()
    if sys.argv[1:]==['--cubic-graph-banked-suffix']:
        graph_padded_replay(banked=True)
        sys.exit()
    if sys.argv[1:] in (['--cubic-graph-padded'],['--cubic-graph-rounded-suffix']):
        graph_padded_replay(sys.argv[1]=='--cubic-graph-rounded-suffix')
        sys.exit()
    if sys.argv[1:] in (['--cubic-graph'],['--cubic-graph-suffix']):
        graph_price_replay(sys.argv[1]=='--cubic-graph-suffix')
        sys.exit()
    for n in (2, 3, 27, 4095, 4097, 57344, 65535, 65536):
        before, after, selected = compare(n)
        assert before == after and selected is None and before[2] <= n
    print('ordinary fallback lengths 8', flush=True)
    wins = 0
    for q, _, widths in CROPS:
        for width in widths:
            n = width << q
            before, after, selected = compare(n)
            assert selected == width and after[0] < before[0] and after[1] < before[1]
            print('packed Gold quote', n, before, after, flush=True)
            wins += 1
    print('packed Gold strict T/C', wins, wins, wins, flush=True)
