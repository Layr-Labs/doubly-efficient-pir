from bisect import bisect_right
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import prod
from random import Random

from replay import base_dimension, exact_raw_count, generator, walsh
from thin_extended_replay import compare as incumbent
from thin_head_replay import option, pack_component, polar, recover_component, state_widths


def times(a,b):
    v=0
    while b:
        if b&1:
            v^=a
        b>>=1
        a<<=1
        if a&64:
            a^=67
    return v


MUL=tuple(tuple(times(a,b) for b in range(64)) for a in range(64))


def frobenius(a,count):
    for _ in range(count):
        a=MUL[a][a]
    return a


SUB=tuple(a for a in range(64) if frobenius(a,3)==a)
REL=tuple(a^frobenius(a,3) for a in range(64))
TR=tuple(REL[a]^frobenius(REL[a],1)^frobenius(REL[a],2) for a in range(64))
INV=(0,)+tuple(MUL[a].index(1) for a in range(1,64))
REP=(0,)+tuple(min(MUL[a][b] for b in SUB[1:]) for a in range(1,64))
DIRECTIONS=tuple(sorted(set(REP[1:])))
ORDINAL={a:j for j,a in enumerate(DIRECTIONS)}
LABEL={a:j for j,a in enumerate(SUB)}
DUAL=tuple(sum(TR[MUL[a][1<<j]]<<j for j in range(6)) for a in range(64))
FIBERS={c:tuple(tuple(y for y in range(64) if REL[MUL[c][y]]==s) for s in SUB)
        for c in DIRECTIONS}

PAIR_KEYS=tuple(k for k in SUB if k>1 and k<(k^1))
PAIR_TYPES=tuple((k,INV[k]^INV[k^1]) for k in PAIR_KEYS)
FREE_KEYS=tuple(k for k in SUB[1:] if not any(k in (j,j^1) for j in PAIR_KEYS))
ROWS={c:tuple(a for a in range(64) if a<(a^c)) for c in DIRECTIONS}
ROW_LABEL={c:{a:j for j,a in enumerate(ROWS[c])} for c in DIRECTIONS}


def state_head_width(L,w,Lpair):
    return 9*512*L+9*768*Lpair+(w<<12)


def quote(n):
    before=incumbent(n)[1]
    best,selected=before,None
    b,r=divmod(n,4096)
    if 10<=b<=15:
        extra=13 if b>12 else 0
        Q=(1<<b)+(1 if not extra else -1)
        L=(Q**8-1).bit_length()
        w=Q.bit_length()
        T=126*L+2*w+extra
        S=9*512*L+(w<<12)
        raw=(T+r,T+r+24,S+r)
        if raw[0]<best[0] and raw[1]<=best[1]:
            best,selected=raw,(b,r,L,w,extra,None)
        if r>=64:
            (t,_,right),suffix=option(r,3)
            coded=(T+t,T+t+24,S+right)
            if coded[0]<best[0] and coded[1]<=best[1]:
                best,selected=coded,(b,r,L,w,extra,suffix)
    return before,best,selected


def paired_quote(n):
    _,before,_=quote(n)
    best,selected=before,None
    b,r=divmod(n,4096)
    if 10<=b<=12:
        Q=(1<<b)+1
        L=(Q**8-1).bit_length()
        Lpair=(Q**16-1).bit_length()
        w=Q.bit_length()
        T=18*(3*Lpair+L)+2*w
        assert 126*L+2*w-T==54
        S=state_head_width(L,w,Lpair)
        raw=(T+r,T+r+24,S+r)
        if raw[0]<best[0] and raw[1]<=best[1]:
            best,selected=raw,(b,r,L,w,0,None)
        if r>=64:
            (t,_,right),suffix=option(r,3)
            coded=(T+t,T+t+24,S+right)
            if coded[0]<best[0] and coded[1]<=best[1]:
                best,selected=coded,(b,r,L,w,0,suffix)
    return before,best,selected


def outer_swap(v):
    return (v>>6)|((v&63)<<6)


def head_phase(v):
    return TR[MUL[v&63][v>>6]]


def dual(v):
    return DUAL[v&63]|(DUAL[v>>6]<<6)


def character(target_mask,v):
    return 1-2*((target_mask&v).bit_count()&1)


def project(v):
    return (v&7)|(((v>>6)&7)<<3)


def embed(v):
    return (v&7)|((v>>3)<<6)


class State:
    def __init__(self,bits):
        self.bits=bits
        self.buf=bytearray((bits+7)//8)

    def write(self,start,width,value):
        assert 0<=start<=start+width<=self.bits and value>>width==0
        if not width:
            return
        a=start//8
        b=(start+width+7)//8
        prior=int.from_bytes(self.buf[a:b],'little')
        self.buf[a:b]=(prior|(value<<(start%8))).to_bytes(b-a,'little')

    def read(self,start,width):
        assert 0<=start<=start+width<=self.bits
        return sum(((self.buf[j//8]>>(j%8))&1)<<(j-start)
                   for j in range(start,start+width))


def pack_head(data,local,plan,Lpair=0):
    b,r,L,w,extra,suffix=plan
    Q=(1<<b)+(1 if not extra else -1)
    missing=0
    if extra:
        present=set(data)
        missing=next(x for x in range(4097) if x not in present)
    main=state_head_width(L,w,Lpair)
    local_sizes=state_widths(suffix) if suffix else (0,r)
    states=[]
    for role in range(2):
        raw=[0]*4096
        for i,value in enumerate(data):
            value-=bool(extra and value>missing)
            raw[dual(i)]=-value if role and head_phase(i) else value
        spectrum=walsh(raw,Q)
        offset=main+(extra if role==0 else 0)
        state=State(offset+local_sizes[role])
        for c in DIRECTIONS:
            for a in range(64):
                for j,ys in enumerate(FIBERS[c]):
                    cell=0
                    for y in reversed(ys):
                        cell=Q*cell+spectrum[a|(y<<6)]
                    state.write(((ORDINAL[c]*64+a)*8+j)*L,L,cell)
        address=9*512*L
        for value in spectrum:
            state.write(address,w,value)
            address+=w
        if Lpair:
            for c in DIRECTIONS:
                for kind,(_,delta) in enumerate(PAIR_TYPES):
                    for j,a in enumerate(ROWS[c]):
                        for label in SUB:
                            first=FIBERS[c][LABEL[label]]
                            second=FIBERS[c][LABEL[label^delta]]
                            positions=tuple(a|(y<<6) for y in first)+tuple((a^c)|(y<<6) for y in second)
                            cell=0
                            for position in reversed(positions):
                                cell=Q*cell+spectrum[position]
                            state.write(address,Lpair,cell)
                            address+=Lpair
        assert address==main
        if role==0:
            state.write(main,extra,missing)
        state.write(offset,local_sizes[role],local[role])
        states.append(state)
    return tuple(states)


def head_reply(state,mask,role,target,L,w,Q,extra,Lpair=0):
    a,v=mask&63,mask>>6
    scale=dual(target)
    special=state.read(9*512*L+w*mask,w)
    total=8*special
    probes=w
    for c in DIRECTIONS:
        label_base=REL[MUL[c][v]]
        keys=FREE_KEYS if Lpair else SUB[1:]
        for k in keys:
            x=MUL[c][k]
            label=LABEL[label_base^INV[k]]
            row=x^a
            packet=state.read(((ORDINAL[c]*64+row)*8+label)*L,L)
            for y in FIBERS[c][label]:
                packet,value=divmod(packet,Q)
                total+=character(scale,(row|(y<<6))^mask)*value
            assert packet==0
            probes+=L
        if Lpair:
            base=9*512*L+(w<<12)
            for kind,(k,delta) in enumerate(PAIR_TYPES):
                row=MUL[c][k]^a
                label=label_base^INV[k]
                if row>(row^c):
                    row^=c
                    label^=delta
                j=ROW_LABEL[c][row]
                cell=(ORDINAL[c]*3+kind)*256+j*8+LABEL[label]
                packet=state.read(base+cell*Lpair,Lpair)
                for u,s in ((row,label),(row^c,label^delta)):
                    for y in FIBERS[c][LABEL[s]]:
                        packet,value=divmod(packet,Q)
                        total+=character(scale,(u|(y<<6))^mask)*value
                assert packet==0
                probes+=Lpair
    missing=state.read(state_head_width(L,w,Lpair),extra) if role==0 else 0
    return total,missing,probes+extra*(role==0)


def test_cone():
    assert len(PAIR_TYPES)==3 and len(FREE_KEYS)==1 and len(DIRECTIONS)==9 and len(SUB)==8 and set(TR)=={0,1}
    for u in SUB[2:]:
        assert (u^INV[u])^frobenius(u^INV[u],1)^frobenius(u^INV[u],2)==1
    weights=[0]*4096
    weights[0]=8
    for x in range(1,64):
        for y in range(64):
            weights[x|(y<<6)]=int(REL[MUL[x][y]]==1)
    assert sum(bool(v) for v in weights)==505
    W=walsh(weights,65537)
    for i in range(4096):
        assert (2-2*head_phase(i))*W[dual(i)]==(1024 if i==0 else 0)
    print('inverse F64 exact cone masks and offsets',4096,505,flush=True)


def test_length(n,paired=False):
    before,after,plan=(paired_quote if paired else quote)(n)
    assert plan and after[0]<before[0] and after[1]<=before[1]
    rng=Random(812418+n)
    b,r,L,w,extra,suffix=plan
    Q=(1<<b)+(1 if not extra else -1)
    raw=tuple(rng.getrandbits(b) for _ in range(4096))
    if suffix:
        d,k,tail,*_=suffix
        more=tuple(rng.getrandbits(k) for _ in range(64))
        literal=rng.getrandbits(tail)
        local=pack_component(more,literal,suffix)
        left_len,right_len=state_widths(suffix)
    else:
        literal=rng.getrandbits(r)
        local=(0,literal)
        left_len,right_len=0,r
    Lpair=(Q**16-1).bit_length() if paired else 0
    states=pack_head(raw,local,plan,Lpair)
    assert states[1].bits==after[2] and max(s.bits for s in states)<=(38 if paired else 11)*n
    main=state_head_width(L,w,Lpair)
    local=states[0].read(main+extra,left_len),states[1].read(main,right_len)
    targets={0,1,(b<<12)-1,n-1}
    if r:
        targets.add(b<<12)
    count=0
    for j in sorted(targets):
        s=j-(b<<12)
        if s<0:
            i,k=divmod(j,b)
            local_word=project(i)
            expected=(raw[i]>>k)&1
        elif suffix and s<(suffix[1]<<6):
            local_word,k=divmod(s,suffix[1])
            i=embed(local_word)
            expected=(more[local_word]>>k)&1
        else:
            local_word=i=0
            k=s-((suffix[1]<<6) if suffix else 0)
            expected=(literal>>k)&1
        for trial in range(8):
            mask=rng.randrange(4096)
            a,z=mask,mask^outer_swap(i)
            x,missing,t0=head_reply(states[0],a,0,i,L,w,Q,extra,Lpair)
            y,_,t1=head_reply(states[1],z,1,i,L,w,Q,extra,Lpair)
            coef=1024*character(dual(i),a)
            decoded=(x+(1-2*head_phase(i))*y)*pow(coef,-1,Q)%Q
            if extra:
                decoded+=decoded>=missing
            assert decoded==raw[i]
            if suffix:
                masks=project(a),project(z)
                assert masks[1]==masks[0]^polar(local_word,3)
                suffix_value,suffix_lit,local_cost=recover_component(local,suffix,local_word,masks)
            else:
                suffix_value,suffix_lit,local_cost=0,local[1],r
            assert t0+t1+local_cost==after[0]
            if s<0:
                value=decoded
            elif suffix and s<(suffix[1]<<6):
                value=suffix_value
            else:
                value=suffix_lit
            assert (value>>k)&1==expected
            count+=1
    print('inverse F64 quote',n,before,after,tuple(s.bits for s in states),count,flush=True)
    return count


def unbundled_replay():
    test_cone()
    examples=(40960,43008,45056,49152,53248,57344,61440,65535)
    checked=sum(test_length(n) for n in examples)
    current=wire=0
    for n in range(40960,65536):
        before,after,plan=quote(n)
        if plan:
            current+=1
            wire+=after[1]<before[1]
    print('inverse F64 addressed and strict T C',checked,24576,current,wire,flush=True)


def bundled_replay():
    test_cone()
    examples=(40960,43008,45056,47104,49152,51200)
    recovered=sum(test_length(n,True) for n in examples)
    count=wire=0
    for n in range(40960,53248):
        before,after,plan=paired_quote(n)
        if plan:
            count+=1
            wire+=after[1]<before[1]
    print('reciprocal paired addressed and strict T C',recovered,12288,count,wire,flush=True)




def gold_quote(n):
    before=paired_quote(n)[1]
    best=before
    b,r=divmod(n,1<<20)
    width=0
    if 2<=b<=7 and 0<r<=65535:
        width=(((1<<b)+1)**32-1).bit_length()
        T=2048*width
        S=(1<<20)*width
        raw=(T+r,T+r+40,S+r)
        if raw[0]<best[0] and raw[1]<=best[1]:
            best=raw
        if r>=64:
            (t,_,right),_=option(r,3)
            coded=(T+t,T+t+40,S+right)
            if coded[0]<best[0] and coded[1]<=best[1]:
                best=coded
    return best,width


def hybrid_quote(n):
    before,width=gold_quote(n)
    b,r=divmod(n,1<<20)
    if width and 40960<=r<=65535:
        _,suffix,plan=paired_quote(r)
        bundled=plan is not None
        if not bundled:
            _,suffix,plan=quote(r)
        if plan:
            T=2048*width+suffix[0]
            S=(width<<20)+suffix[2]
            offer=(T,T+40,S)
            if T<before[0] and offer[1]<=before[1]:
                return before,offer,(b,r,width,plan,bundled)
    return before,before,None


def local_mask(v):
    return (v&63)|(((v>>10)&63)<<6)


def embed_local(v):
    return (v&63)|((v>>6)<<10)


def read_hybrid_example(n,requested):
    before,after,shape=hybrid_quote(n)
    assert shape and after[0]<before[0] and after[1]<=before[1]
    hb,r,packet,plan,bundled=shape
    b,tail,L,w,extra,suffix=plan
    Q=(1<<b)+(1 if not extra else -1)
    Lpair=(Q**16-1).bit_length() if bundled else 0
    rng=Random(n+90082)
    data=tuple(rng.getrandbits(b) for _ in range(4096))
    if suffix:
        width=suffix[1]
        more=tuple(rng.getrandbits(width) for _ in range(64))
        literal=rng.getrandbits(suffix[2])
        local=pack_component(more,literal,suffix)
    else:
        literal=rng.getrandbits(tail)
        local=(0,literal)
    states=pack_head(data,local,plan,Lpair)
    if requested<b<<12:
        i,k=divmod(requested,b)
        mode='word'
        expected=(data[i]>>k)&1
    else:
        j=requested-(b<<12)
        endpoint=(suffix[1]<<6) if suffix else 0
        if j<endpoint:
            target,k=divmod(j,suffix[1])
            i=embed(target)
            mode='thin'
            expected=(more[target]>>k)&1
        else:
            i,k=0,j-endpoint
            mode='literal'
            expected=(literal>>k)&1
    local_address=project(i)
    fields=[embed_local(i)]
    for state in states:
        fields.append(state.bits)
        fields.extend(int.from_bytes(state.buf[k:k+8],'little')
                      for k in range(0,len(state.buf),8))
    assert max((packet<<20)+s.bits for s in states)<=38*n
    assert (packet<<20)+states[1].bits==after[2]

    def recover(a,z):
        a,z=local_mask(a),local_mask(z)
        assert z==a^outer_swap(i)
        x,label,t0=head_reply(states[0],a,0,i,L,w,Q,extra,Lpair)
        y,_,t1=head_reply(states[1],z,1,i,L,w,Q,extra,Lpair)
        coeff=1024*character(dual(i),a)
        data_word=(x+(1-2*head_phase(i))*y)*pow(coeff,-1,Q)%Q
        if extra:
            data_word+=data_word>=label
        assert data_word==data[i]
        start=state_head_width(L,w,Lpair)
        if suffix:
            left,right=state_widths(suffix)
            local=(states[0].read(start+extra,left),states[1].read(start,right))
            masks=project(a),project(z)
            assert masks[1]==masks[0]^polar(local_address,3)
            thin,literal_bits,bill=recover_component(local,suffix,local_address,masks)
        else:
            thin,literal_bits,bill=0,states[1].read(start,tail),tail
        assert t0+t1+bill+2048*packet==after[0]
        value=data_word if mode=='word' else thin if mode=='thin' else literal_bits
        assert (value>>k)&1==expected

    return fields,recover,before,after,packet


def hybrid_replay(exe):
    from subprocess import check_output

    examples=((2,40960,199),(3,43008,40961),(4,45056,17),
              (5,53248,7),(6,61440,100),(7,65535,65534))
    inputs=[read_hybrid_example((b<<20)+r,i) for b,r,i in examples]
    stream='\n'.join(' '.join(map(str,line[0])) for line in inputs)+'\n'
    lines=iter(check_output([exe,'--projected',*map(str,range(2,8))],
                            input=stream,text=True).splitlines())
    assert next(lines)=='exact cone masks 1048576 offsets 32768'
    test_cone()
    for (b,r,_),(fields,recover,before,after,packet) in zip(examples,inputs,strict=True):
        for _ in range(32):
            prefix,a,z,lead=next(lines).rsplit(' ',3)
            assert prefix=='joint masks' and int(lead)==fields[0]
            recover(int(a),int(z))
        assert next(lines)==f'width {b} packet {packet} addressed recoveries 32 state {packet<<20} probes {2048*packet} wire {2048*packet+40}'
        print('Gold reciprocal quote',(b<<20)+r,before,after,flush=True)
    assert next(lines,None) is None
    print('Gold reciprocal packed widths and addressed cases',6,192,flush=True)


@cache
def priced_walsh_block(b,q):
    base=base_dimension(q)
    best=b<<q,0,0
    for d in range(max(1,base-1),min(q,base+2)+1):
        T=b*exact_raw_count(q,d)+((b+1)<<(q-d))
        if T<best[0]:
            best=T,(b+1)<<q,d
    return best


def walsh_tail_plan(n,widths=range(6,33,2)):
    candidates=[]
    for b in widths:
        words,literal=divmod(n,b)
        T,R=literal,0
        modes=[]
        for q in reversed(range(words.bit_length())):
            if words>>q&1:
                probes,state,d=priced_walsh_block(b,q)
                T+=probes
                R+=state
                modes.append((q,d))
        candidates.append((T,R,b,tuple(modes),literal))
    return min(candidates)


def larger_gold_quote(n):
    before=hybrid_quote(n)[1]
    b,r=divmod(n,1<<20)
    if 2<=b<=7 and 65536<=r<1<<20:
        width=(((1<<b)+1)**32-1).bit_length()
        T,R,word,modes,literal=walsh_tail_plan(r)
        T+=2048*width
        offer=(T,T+40,(width<<20)+R)
        if T<before[0] and offer[1]<=before[1]:
            return before,offer,(b,r,width,word,modes,literal)
    return before,before,None


@cache
def available_families(q,d):
    words,_=generator(q,d)
    columns=[sum(((words[1<<j]>>i)&1)<<j for j in range(d)) for i in range(q)]

    def find(indices):
        for k in range(1,min(d+1,len(indices))+1):
            for group in combinations(indices,k):
                value=0
                for i in group:
                    value^=columns[i]
                if value==0:
                    singles=tuple(1<<i for i in group)
                    return tuple(sorted(set((*singles,sum(singles))))),group
        return (),()

    remaining=tuple(range(q))
    groups=[]
    for _ in range(4):
        family,group=find(remaining)
        if not family:
            break
        groups.append(family)
        remaining=tuple(i for i in remaining if i not in group)
    return tuple(groups)


def packet_layout(b,q,families):
    count=1<<len(families)
    bits=(((1<<b)+1)**count-1).bit_length()
    banks=prod(map(len,families))
    return bits,banks*(1<<(q-len(families)))*bits,families


def packet_plan(b,q,d):
    groups=available_families(q,d)
    if not groups:
        return 0,0,()
    if len(groups)>1 and len(groups[0])*len(groups[1])<=32:
        return packet_layout(b,q,groups[:2])
    return packet_layout(b,q,groups[:1])


def bundled_tail_price(plan):
    _,_,b,modes,literal=plan
    T,R=literal,0
    for q,d in modes:
        if not d:
            T+=b<<q
            continue
        K=1<<(q-d)
        bits,size,families=packet_plan(b,q,d)
        T+=b*exact_raw_count(q,d)
        if families:
            T+=bits*(K>>len(families))
            R+=size
        else:
            T+=(b+1)*K
            R+=(b+1)<<q
    return T,R


def circuit_gold_quote(n):
    _,before,_=larger_gold_quote(n)
    b,r=divmod(n,1<<20)
    if 2<=b<=7 and 65536<=r<1<<20:
        packet=(((1<<b)+1)**32-1).bit_length()
        plan=walsh_tail_plan(r)
        T,R=bundled_tail_price(plan)
        T+=2048*packet
        offer=(T,T+40,(packet<<20)+R)
        if T<before[0] and offer[1]<=before[1]:
            return before,offer,(b,r,packet,*plan[2:])
    return before,before,None


def funded_packet_plan(n,packet,plan):
    _,_,b,modes,_=plan
    limit=38*n-(packet<<20)
    T,R=bundled_tail_price(plan)
    overrides={}
    for q,d in modes:
        if not d:
            continue
        bits,size,previous=packet_plan(b,q,d)
        if not previous:
            continue
        groups=available_families(q,d)
        K=1<<(q-d)
        for count in range(len(groups),len(previous),-1):
            choice=packet_layout(b,q,groups[:count])
            width,state,_=choice
            if R+state-size<=limit:
                T+=width*(K>>count)-bits*(K>>len(previous))
                R+=state-size
                overrides[q,d]=choice
                break
    return T,R,overrides


def funded_gold_quote(n):
    _,before,_=circuit_gold_quote(n)
    b,r=divmod(n,1<<20)
    if 2<=b<=7 and 65536<=r<1<<20:
        packet=(((1<<b)+1)**32-1).bit_length()
        plan=walsh_tail_plan(r)
        T,R,changed=funded_packet_plan(n,packet,plan)
        T+=2048*packet
        offer=(T,T+40,(packet<<20)+R)
        if changed and T<before[0] and offer[1]<=before[1]:
            return before,offer,(b,r,packet,*plan[2:])
    return before,before,None


def width8_gold_quote(n):
    _,before,_=funded_gold_quote(n)
    b,r=divmod(n,1<<20)
    if b==8 and r>=524288:
        packet=257
        plan=walsh_tail_plan(r)
        T,R,_=funded_packet_plan(n,packet,plan)
        T+=2048*packet
        offer=(T,T+40,(packet<<20)+R)
        if T<before[0] and offer[1]<=before[1]:
            return before,offer,(b,r,packet,*plan[2:])
    return before,before,None


def pareto_rows(rows):
    frontier=[]
    for row in sorted(rows):
        if not frontier or row[1]<frontier[-1][1]:
            frontier.append(row)
    return frontier


PROJECTIONS={
    (8, 2, 3): (0, 1, 3, 4, 6),
    (9, 3, 3): (0, 1, 2, 4, 7, 8),
    (10, 3, 3): (0, 1, 2, 4, 7, 8),
    (11, 3, 4): (0, 1, 2, 4, 7, 8, 9),
    (12, 3, 4): (0, 1, 2, 4, 7, 8, 11),
    (13, 3, 4): (0, 1, 2, 4, 7, 8, 11),
    (14, 4, 3): (0, 1, 2, 5, 6, 9),
    (14, 4, 4): (0, 1, 2, 5, 6, 9, 12),
    (15, 4, 3): (0, 1, 2, 5, 6, 9),
    (15, 4, 4): (0, 1, 2, 5, 6, 9, 12),
    (16, 4, 3): (0, 1, 2, 5, 6, 15),
    (16, 4, 4): (0, 1, 2, 5, 6, 9, 15),
    (17, 4, 3): (0, 1, 2, 5, 15, 16),
    (17, 4, 4): (0, 1, 2, 5, 6, 15, 16),
    (17, 4, 5): (0, 1, 2, 5, 6, 9, 15, 16),
}


@cache
def projection_admissible(q,d,k):
    positions=PROJECTIONS[q,d,k]
    words,_=generator(q,d)
    rows=(local_projection(words[1<<a],positions) for a in range(d))
    return len(positions)-len(reduced_basis(rows))>=k


@cache
def adaptive_banks(q,d,k,positions=None):
    if positions is None:
        positions=PROJECTIONS[q,d,k]
    words,_=generator(q,d)
    p=len(positions)
    def local(v):
        return sum(((v>>j)&1)<<i for i,j in enumerate(positions))
    def lift(v):
        return sum(((v>>i)&1)<<j for i,j in enumerate(positions))
    rows=tuple(local(words[1<<j]) for j in range(d))
    spaces={tuple(orthogonal_flat([y&r for r in rows],p,False)) for y in range(1<<p)}
    seen={}
    for space in sorted(spaces,key=lambda v:(len(v),v)):
        assert len(space)>=1<<k
        support=sum(1<<v for v in space)
        if any(S&support==S for S in seen):
            continue
        group=space[:1<<k]
        pivots={}
        for j in range(k):
            v=group[1<<j]
            while v and (i:=v.bit_length()-1) in pivots:
                v^=pivots[i]
            assert v
            pivots[v.bit_length()-1]=v
        seen[sum(1<<v for v in group)]=tuple(lift(v) for _,v in sorted(pivots.items()))
    return tuple(seen.values())


def flat_packets(b,q,d,k):
    banks=adaptive_banks(q,d,k)
    width=(((1<<b)+1)**(1<<k)-1).bit_length()
    return width,len(banks)*(1<<(q-k))*width,banks


def subspace_add(span,column,d):
    if span>>column&1:
        return span
    return span|sum(1<<(x^column) for x in range(1<<d) if span>>x&1)


def local_projection(v,positions):
    return sum(((v>>j)&1)<<i for i,j in enumerate(positions))


def lifted_projection(v,positions):
    return sum(((v>>i)&1)<<j for i,j in enumerate(positions))


@cache
def bank_profile(q,d,k,assigned=False):
    P=PROJECTIONS[q,d,k]
    H=tuple(i for i in range(q) if i not in P)
    words,_=generator(q,d)
    cols=tuple(sum(((words[1<<a]>>i)&1)<<a for a in range(d)) for i in range(q))
    rows=tuple(local_projection(words[1<<a],P) for a in range(d))
    banks=tuple(tuple(local_projection(v,P) for v in V) for V in adaptive_banks(q,d,k))
    sums=[0]
    for i in P:
        sums.extend(v^cols[i] for v in tuple(sums))
    eligible=tuple(tuple(j for j,V in enumerate(banks)
                         if not any((v&r&y).bit_count()&1 for v in V for r in rows))
                   for y in range(len(sums)))
    first=tuple(choices[0] for choices in eligible)
    representatives=tuple(tuple(u for u in range(len(sums))
                                if not u&sum(1<<(v.bit_length()-1) for v in V)) for V in banks)
    spans=[1]
    for i in H:
        spans.extend(subspace_add(x,cols[i],d) for x in tuple(spans))
    classes=Counter(spans)
    supports=tuple(sum(1<<j for j,span in enumerate(spans) if span>>z&1) for z in range(1<<d))
    order=sorted(range(len(sums)),key=lambda y:(len(eligible[y]),y))
    best=None
    owners=()
    for z in range(1<<d):
        alternatives=[first]
        if assigned:
            occupied=[0]*len(banks)
            choice=[0]*len(sums)
            for y in order:
                costs=[]
                for bank in eligible[y]:
                    locations=sum(supports[z^sums[u&y]]<<(j*len(spans))
                                  for j,u in enumerate(representatives[bank]))
                    costs.append(((locations&~occupied[bank]).bit_count(),bank,locations))
                _,bank,locations=min(costs)
                occupied[bank]|=locations
                choice[y]=bank
            alternatives.append(tuple(choice))
        for assignment in alternatives:
            uses=[[] for _ in banks]
            for y,bank in enumerate(assignment):
                uses[bank].append(y)
            needs=tuple(tuple((u,sum(1<<v for v in {z^sums[u&y] for y in Y}))
                              for u in items)
                        for items,Y in zip(representatives,uses,strict=True))
            total=sum(cnt for part in needs for _,need in part
                      for span,cnt in classes.items() if span&need)
            if best is None or total<best[0]:
                best=total,z,needs
                owners=assignment
    output=(best,P,H,spans)
    return (*output,owners) if assigned else output


def kept_addresses(q,d,k,assigned=False):
    (total,syndrome,needs),P,H,spans=bank_profile(q,d,k,assigned)[:4]
    high=tuple(lifted_projection(j,H) for j in range(len(spans)))
    keep=tuple(tuple(sorted(lifted_projection(u,P)|high[j]
                            for u,need in part for j,span in enumerate(spans)
                            if need&span)) for part in needs)
    assert sum(map(len,keep))==total
    return syndrome,keep


MULTI_SHAPES=((16,4,3),(16,4,4),(17,4,4),(17,4,5))


def reduced_basis(vectors):
    pivots={}
    for v in vectors:
        while v and (j:=v.bit_length()-1) in pivots:
            v^=pivots[j]
        if v:
            pivots[v.bit_length()-1]=v
    for j in sorted(pivots):
        for k in sorted(pivots):
            if k>j and pivots[k]>>j&1:
                pivots[k]^=pivots[j]
    return tuple(pivots[j] for j in sorted(pivots))


def bank_geometry(q,d,V,cols):
    support=0
    for v in V:
        support|=v
    P=tuple(i for i in range(q) if support>>i&1)
    H=tuple(i for i in range(q) if not support>>i&1)
    _,pivots=packed_coset_order(V)
    local_pivots=local_projection(pivots,P)
    sums=[0]
    for i in P:
        sums.extend(v^cols[i] for v in tuple(sums))
    reps=tuple(u for u in range(len(sums)) if not u&local_pivots)
    spans=[1]
    for i in H:
        spans.extend(subspace_add(v,cols[i],d) for v in tuple(spans))
    high=tuple(lifted_projection(j,H) for j in range(len(spans)))
    return P,reps,sums,high,spans


@cache
def multi_profile(q,d,k,order=0):
    P0=PROJECTIONS[q,d,k]
    words,E=generator(q,d)
    rows=tuple(words[1<<a] for a in range(d))
    cols=tuple(sum((row>>i&1)<<a for a,row in enumerate(rows)) for i in range(q))
    projections={P0}|{tuple(sorted((set(P0)-{i})|{j}))
                       for i in P0 for j in range(q) if j not in P0}
    candidates=set()
    for P in sorted(projections):
        if len(reduced_basis(cols[i] for i in P))<=len(P)-k:
            candidates.update(reduced_basis(V) for V in adaptive_banks(q,d,k,P))

    N=1<<q
    all_masks=(1<<N)-1
    remaining=all_masks^sum(1<<y for y in E)
    parity=[]
    for i in range(q):
        step=1<<i
        parity.append((all_masks//((1<<(2*step))-1))*((1<<step)-1)<<step)

    @cache
    def odd(v):
        if not v:
            return 0
        bit=v&-v
        return parity[bit.bit_length()-1]^odd(v^bit)

    cover={}
    for V in sorted(candidates):
        available=remaining
        for row in rows:
            for v in V:
                available&=~odd(row&v)
        if available:
            cover[V]=available
    tie={}
    for V in cover:
        signature=0
        if order:
            for v in V:
                signature=(signature*0x9e3779b97f4a7c15+v)&((1<<64)-1)
            signature=((signature^(signature>>order))*0xbf58476d1ce4e5b9)&((1<<64)-1)
        tie[V]=signature
    banks=[]
    owners=[-1]*N
    needs=[]
    counts=[0]*(1<<d)
    while remaining:
        gain,_,V=max(((remaining&A).bit_count(),tie[V],V) for V,A in cover.items())
        assert gain
        owned=cover[V]&remaining
        remaining^=owned
        P,reps,sums,high,spans=bank_geometry(q,d,V,cols)
        Y=set()
        while owned:
            bit=owned&-owned
            y=bit.bit_length()-1
            owners[y]=len(banks)
            Y.add(local_projection(y,P))
            owned^=bit
        banks.append(V)
        classes=Counter(spans)
        requested=[]
        for u in reps:
            demands={sums[u&y] for y in Y}
            targets=tuple(sum(1<<(z^v) for v in demands) for z in range(1<<d))
            for z,target in enumerate(targets):
                counts[z]+=sum(c for span,c in classes.items() if span&target)
            requested.append((lifted_projection(u,P),targets))
        needs.append((requested,tuple(zip(high,spans,strict=True))))
    count,z=min((count,z) for z,count in enumerate(counts))
    retained=tuple(tuple(sorted(u|h for u,targets in reps for h,span in outside
                                if span&targets[z])) for reps,outside in needs)
    assert sum(map(len,retained))==count
    return count,tuple(banks),z,retained,(tuple(range(q)),tuple(owners)),cover


MULTI_ORDERS={(16,4,3):5,(17,4,4):4,(17,4,5):5}


def mask_members(bits):
    while bits:
        bit=bits&-bits
        yield bit.bit_length()-1,bit
        bits^=bit


@cache
def regroup_profile(q,d,k,split=False,order=None):
    if order is None:
        order=MULTI_ORDERS.get((q,d,k),0)
    count,banks,z,retained,(_,owners),cover=multi_profile(q,d,k,order)
    words,_=generator(q,d)
    rows=tuple(words[1<<a] for a in range(d))
    cols=tuple(sum((row>>i&1)<<a for a,row in enumerate(rows)) for i in range(q))
    owned=[0]*len(banks)
    for y,index in enumerate(owners):
        if index>=0:
            owned[index]|=1<<y

    def partition(bits,P):
        groups={}
        for y,bit in mask_members(bits):
            p=local_projection(y,P)
            groups[p]=groups.get(p,0)|bit
        return groups

    profiles=[]
    for V,active in zip(banks,owned,strict=True):
        P,reps,sums,high,spans=bank_geometry(q,d,V,cols)
        cover_by_sum=tuple(sum(1<<i for i,span in enumerate(spans) if span>>(z^s)&1)
                           for s in range(1<<d))
        groups=partition(active,P)
        profiles.append((P,groups,cover_by_sum,reps,sums,high))
    @cache
    def fields(j,y):
        _,_,masks,reps,sums,high=profiles[j]
        return sum(masks[sums[u&y]]<<(i*len(high)) for i,u in enumerate(reps))

    def billed(j,groups):
        result=0
        for y in groups:
            result|=fields(j,y)
        return result
    used=[billed(j,profile[1]) for j,profile in enumerate(profiles)]
    assert sum(b.bit_count() for b in used)==count
    def split_moves(source,group,limit):
        options=[]
        union=0
        for t,V in enumerate(banks):
            if t!=source and (available:=cover[V]&group):
                options.append((t,available))
                union|=available
        if union!=group:
            return []
        moves=[]
        total=0
        while group and total<limit:
            best=None
            for t,available in options:
                part=available&group
                if not part:
                    continue
                P,destination,*_=profiles[t]
                projected=partition(part,P)
                fresh=billed(t,projected.keys()-destination.keys())
                added=(fresh&~used[t]).bit_count()
                gain=part.bit_count()
                if best is None or added*best[1]<best[0]*gain or (added*best[1]==best[0]*gain and gain>best[1]):
                    best=added,gain,part,(t,destination,projected,used[t]|fresh)
            added,_,part,move=best
            total+=added
            group^=part
            moves.append(move)
        return moves if not group and total<limit else []

    for _ in range(4):
        changed=False
        for j,(_,groups,*_) in enumerate(profiles):
            for y,group in sorted(groups.items()):
                old=billed(j,groups.keys()-{y})
                saving=(used[j]&~old).bit_count()
                if not saving:
                    continue
                best,move=saving,None
                for t,(P,destination,*_) in enumerate(profiles):
                    if t==j or cover[banks[t]]&group!=group:
                        continue
                    projected=partition(group,P)
                    union=used[t]|billed(t,projected.keys()-destination.keys())
                    added=(union&~used[t]).bit_count()
                    if added<best:
                        best,move=added,(t,destination,projected,union)
                moves=split_moves(j,group,best) if split else []
                if not moves and move is not None:
                    moves=[move]
                if not moves:
                    continue
                del groups[y]
                used[j]=old
                for t,destination,projected,union in moves:
                    used[t]=union
                    for yp,bits in projected.items():
                        destination[yp]=destination.get(yp,0)|bits
                changed=True
        if not changed:
            break
    offsets=[]
    assignment=list(owners)
    for j,(P,groups,_,reps,_,high) in enumerate(profiles):
        for bits in groups.values():
            for y,_ in mask_members(bits):
                assignment[y]=j
        offsets.append(tuple(sorted(lifted_projection(reps[i],P)|high[h]
                                    for ordinal,_ in mask_members(used[j])
                                    for i,h in [divmod(ordinal,len(high))])))
    offer=(sum(map(len,offsets)),banks,z,tuple(offsets),(tuple(range(q)),tuple(assignment)))
    prior=regroup_profile(q,d,k) if split else multi_profile(q,d,k)[:5]
    return offer if offer[0]<prior[0] else prior


def split_profile(q,d,k):
    return regroup_profile(q,d,k,True)


EXTRA_COVER_ORDER={(16,4,3):20,(16,4,4):10}


@cache
def alternate_cover_profile(q,d,k):
    prior=split_profile(q,d,k)
    order=EXTRA_COVER_ORDER.get((q,d,k))
    if order is None:
        return prior
    alternative=regroup_profile(q,d,k,True,order)
    return alternative if alternative[0]<prior[0] else prior


def affine_origin(rows,z):
    pivots={}
    for j,v in enumerate(rows):
        target=z>>j&1
        while v and (p:=v.bit_length()-1) in pivots:
            row,rhs=pivots[p]
            v^=row
            target^=rhs
        assert v
        pivots[v.bit_length()-1]=v,target
    origin=0
    for p,(row,rhs) in sorted(pivots.items()):
        if ((origin&row).bit_count()&1)!=rhs:
            origin^=1<<p
    return origin


@cache
def tail_block_options(b,q,adaptive=False):
    rows=[(0,b<<q,0,0)]
    base=base_dimension(q)
    for d in range(max(1,base-1),min(q,base+2)+1):
        K=1<<(q-d)
        raw=b*exact_raw_count(q,d)
        rows.append(((b+1)<<q,raw+(b+1)*K,d,0))
        groups=available_families(q,d)
        for k in range(1,len(groups)+1):
            width,size,_=packet_layout(b,q,groups[:k])
            rows.append((size,raw+width*(K>>k),d,k))
    if adaptive:
        for p,d,k in PROJECTIONS:
            if p==q and max(1,base-1)<=d<=min(q,base+2) and projection_admissible(p,d,k):
                width,size,_=flat_packets(b,q,d,k)
                if adaptive>=2:
                    size=width*bank_profile(q,d,k,adaptive>=3)[0][0]
                raw=b*exact_raw_count(q,d)
                rows.append((size,raw+width*(1<<(q-d-k)),d,-k))
    if adaptive>=4:
        for p,d,k in MULTI_SHAPES:
            if p==q and max(1,base-1)<=d<=min(q,base+2) and projection_admissible(p,d,k):
                bits=(((1<<b)+1)**(1<<k)-1).bit_length()
                raw=b*exact_raw_count(q,d)
                profile=(multi_profile,regroup_profile,split_profile,alternate_cover_profile)[min(adaptive,7)-4]
                rows.append((bits*profile(q,d,k)[0],raw+bits*(1<<(q-d-k)),d,-16-k))
    return pareto_rows(rows)


@cache
def tail_frontier(r,cap,adaptive=False):
    choices=[]
    for b in range(1 if adaptive>=9 else 2 if adaptive==8 else 6,33):
        words,literal=divmod(r,b)
        states=[(0,literal,())]
        for q in reversed(range(words.bit_length())):
            if words>>q&1:
                states=pareto_rows((R+size,T+t,plan+((q,d,k),))
                                  for R,T,plan in states
                                  for size,t,d,k in tail_block_options(b,q,adaptive)
                                  if R+size<=cap)
        choices.extend((R,T,b,plan,literal) for R,T,plan in states)
    return pareto_rows(choices)


def optimal_tail_plan(r,cap):
    R,T,b,plan,literal=tail_frontier(r,cap)[-1]
    return T,R,b,plan,literal


def optimal_suffix_quote(n):
    _,before,_=width8_gold_quote(n)
    h,r=divmod(n,1<<20)
    if (2<=h<=7 and r>=8192) or (h==8 and r>=524288):
        packet=(((1<<h)+1)**32-1).bit_length()
        T,R,b,plan,literal=optimal_tail_plan(r,38*n-(packet<<20))
        T+=2048*packet
        offer=(T,T+40,(packet<<20)+R)
        if T<before[0] and offer[1]<=before[1]:
            return before,offer,(h,r,packet,b,plan,literal)
    return before,before,None


def mixed_suffix_quote(n,adaptive=False):
    _,before,_=(optimal_suffix_quote,mixed_suffix_quote,adaptive_suffix_quote,reachable_suffix_quote,assigned_suffix_quote,multi_suffix_quote,regroup_suffix_quote,split_suffix_quote,alternate_cover_quote,narrow_suffix_quote,bit_suffix_quote)[adaptive](n)
    h,r=divmod(n,1<<20)
    if adaptive==10:
        allowed=h==1 and r>=524288
    else:
        allowed=(2<=h<=7 and r>=8192) or (h==8 and r>=524288)
    if not allowed:
        return before,before,None
    packet=(((1<<h)+1)**32-1).bit_length()
    head=packet<<20
    cap=38*n-head
    best=before
    plan=None
    for b in range(1 if adaptive>=9 else 2 if adaptive==8 else 6,33):
        q=(r//b).bit_length()-1
        rest=tail_frontier(r-(b<<q),cap,adaptive)
        capacities=[row[0] for row in rest]
        for size,t,d,k in tail_block_options(b,q,adaptive):
            if size>cap:
                continue
            R,T,w,modes,literal=rest[bisect_right(capacities,cap-size)-1]
            probes=2048*packet+t+T
            offer=(probes,probes+40,head+R+size)
            improved=probes<before[0] or (adaptive>=3 and probes==before[0] and offer[2]<before[2])
            if improved and offer[1]<=before[1] and offer<best:
                best=offer
                blocks=((b,q,d,k),*((w,p,j,f) for p,j,f in modes))
                plan=(h,r,packet,0,blocks,literal)
    return before,best,plan


def adaptive_suffix_quote(n):
    return mixed_suffix_quote(n,True)


def reachable_suffix_quote(n):
    return mixed_suffix_quote(n,2)


def assigned_suffix_quote(n):
    return mixed_suffix_quote(n,3)


def multi_suffix_quote(n):
    return mixed_suffix_quote(n,4)


def regroup_suffix_quote(n):
    return mixed_suffix_quote(n,5)


def split_suffix_quote(n):
    return mixed_suffix_quote(n,6)


def alternate_cover_quote(n):
    return mixed_suffix_quote(n,7)


def narrow_suffix_quote(n):
    return mixed_suffix_quote(n,8)


def bit_suffix_quote(n):
    return mixed_suffix_quote(n,9)


def bit_head_quote(n):
    return mixed_suffix_quote(n,10)


def bank_layout(bits,size,families):
    return bits,size,tuple(product(*families)) if families else (),0,(),()


def planned_layout(b,q,d,k,reachable,assigned,regrouped=False):
    if k<-16:
        rank=-16-k
        bits=(((1<<b)+1)**(1<<rank)-1).bit_length()
        profile=(multi_profile,regroup_profile,split_profile,alternate_cover_profile)[regrouped]
        count,banks,z,retained,owners=profile(q,d,rank)[:5]
        return bits,bits*count,banks,z,retained,owners
    if k<0:
        bits,size,banks=flat_packets(b,q,d,-k)
        if reachable:
            z,retained=kept_addresses(q,d,-k,assigned)
            owners=(PROJECTIONS[q,d,-k],bank_profile(q,d,-k,True)[4]) if assigned else ()
            return bits,bits*sum(map(len,retained)),banks,z,retained,owners
        return bits,size,banks,0,(),()
    return bank_layout(*packet_layout(b,q,available_families(q,d)[:k])) if k else (0,0,(),0,(),())


def packed_coset_order(directions):
    offsets=[0]
    mask=0
    for v in directions:
        mask|=1<<(v.bit_length()-1)
        offsets.extend([u^v for u in offsets])
    return offsets,mask


def packed_coset_index(v,mask,q):
    return sum(((v>>j)&1)<<k for k,j in
               enumerate(j for j in range(q) if not mask>>j&1))


def orthogonal_flat(rows,q,require_full=True):
    pivots={}
    for v in rows:
        while v and v.bit_length()-1 in pivots:
            v^=pivots[v.bit_length()-1]
        if v:
            pivots[v.bit_length()-1]=v
    if require_full and len(pivots)<len(rows):
        return None
    out=[0]
    for j in range(q):
        if j in pivots:
            continue
        v=1<<j
        for i in sorted(pivots):
            if (v&pivots[i]).bit_count()&1:
                v^=1<<i
        out.extend([u^v for u in out])
    return out


def swapped20(v):
    return (v>>10)|((v&1023)<<10)


def walsh_example(n,requested,combined=0):
    before,after,plan=(larger_gold_quote,circuit_gold_quote,funded_gold_quote,width8_gold_quote,optimal_suffix_quote,mixed_suffix_quote,adaptive_suffix_quote,reachable_suffix_quote,assigned_suffix_quote,multi_suffix_quote,regroup_suffix_quote,split_suffix_quote,alternate_cover_quote,narrow_suffix_quote,bit_suffix_quote,bit_head_quote)[combined](n)
    assert plan and after<before and after[1]<=before[1]
    assert combined>=8 or after[0]<before[0]
    hb,r,packet,b,modes,literal=plan
    overrides={}
    if combined>=4:
        t,R=after[0]-2048*packet,after[2]-(packet<<20)
        if combined==4:
            modes=tuple((b,q,d,k) for q,d,k in modes)
        overrides={(word,q,d):planned_layout(word,q,d,k,combined>=7,combined>=8,min(3,max(0,combined-9)))
                   for word,q,d,k in modes if d}
        modes=tuple((word,q,d) for word,q,d,_ in modes)
    else:
        layout=walsh_tail_plan(r)
        if combined>=2:
            t,R,previous=funded_packet_plan(n,packet,layout)
            overrides={(b,q,d):bank_layout(*value) for (q,d),value in previous.items()}
        else:
            t,R=bundled_tail_price(layout) if combined else layout[:2]
        modes=tuple((b,q,d) for q,d in modes)
    rng=Random(16821+n)
    states=State(r),State(R)
    segments=[]
    a0=a1=0
    target_word=None
    local=0
    for b,q,d in modes:
        Q=(1<<b)+1
        words=tuple(rng.getrandbits(b) for _ in range(1<<q))
        for j,v in enumerate(words):
            states[0].write(a0+b*j,b,v)
        if a0<=requested<a0+(b<<q):
            local,bit=divmod(requested-a0,b)
            expected=(words[local]>>bit)&1
            target_word=a0
        base=a1
        banks=retained=owners=()
        z=bits=0
        starts=[]
        if d:
            spectrum=walsh(list(words),Q)
            if combined:
                bits,bank_bits,banks,z,retained,owners=overrides.get((b,q,d),bank_layout(*packet_plan(b,q,d)))
            if banks:
                for bank,directions in enumerate(banks):
                    starts.append(a1)
                    offsets,pivots=packed_coset_order(directions)
                    reps=retained[bank] if retained else (j for j in range(1<<q) if not j&pivots)
                    for j in reps:
                        cell=0
                        for u in reversed(offsets):
                            cell=Q*cell+spectrum[j^u]
                        states[1].write(a1,bits,cell)
                        a1+=bits
                assert a1-base==bank_bits
            else:
                for v in spectrum:
                    states[1].write(a1,b+1,v)
                    a1+=b+1
        segments.append((a0,base,b,q,d,bits,banks,z,retained,starts,owners))
        a0+=b<<q
    suffix=rng.getrandbits(literal)
    states[0].write(a0,literal,suffix)
    assert a0+literal==r and a1==R
    if requested>=a0:
        target_word=a0
        local=0
        bit=requested-a0
        expected=(suffix>>bit)&1
    fields=[swapped20(local)]
    for state in states:
        fields.append(state.bits)
        fields.extend(int.from_bytes(state.buf[k:k+8],'little')
                      for k in range(0,len(state.buf),8))
    assert max((packet<<20)+s.bits for s in states)<=38*n
    assert (packet<<20)+states[1].bits==after[2]

    def recover(a,z):
        assert a^z==local
        probes=literal
        deficient=full=packets=0
        literal_reply=states[0].read(a0,literal)
        result=(literal_reply>>bit)&1 if requested>=a0 else None
        for left,right,b,q,d,bits,banks,syndrome,retained,starts,owners in segments:
            Q=(1<<b)+1
            active=(target_word==left)
            N=1<<q
            if not d:
                raw=tuple(states[0].read(left+b*j,b) for j in range(N))
                if active:
                    result=(raw[local]>>bit)&1
                probes+=b*N
                continue
            x,y=a&(N-1),z&(N-1)
            words,E=generator(q,d)
            raw={u:states[0].read(left+b*(u^x),b) for u in E}
            probes+=b*len(raw)
            masked=tuple(y&words[1<<j] for j in range(d))
            offsets=orthogonal_flat(masked,q)
            if offsets is None:
                assert y in raw
                deficient+=1
                if active:
                    result=(raw[y]>>bit)&1
                continue
            assert len(offsets)==1<<(q-d)
            full+=1
            if syndrome:
                origin=affine_origin(masked,syndrome)
                offsets=[u^origin for u in offsets]
            if banks:
                if owners:
                    positions,mapping=owners
                    bank=mapping[local_projection(y,positions)]
                    directions=banks[bank]
                    assert not any((v&w).bit_count()&1 for v in directions for w in masked)
                else:
                    bank,directions=next((j,V) for j,V in enumerate(banks)
                                         if not any((v&w).bit_count()&1 for v in V for w in masked))
                shift,pivots=packed_coset_order(directions)
                bank_base=starts[bank]
                line=0
                for u in offsets:
                    if u&pivots:
                        continue
                    if retained:
                        index=bisect_right(retained[bank],u)-1
                        assert index>=0 and retained[bank][index]==u
                    else:
                        index=packed_coset_index(u,pivots,q)
                    value=states[1].read(bank_base+index*bits,bits)
                    for delta in shift:
                        value,digit=divmod(value,Q)
                        if active:
                            line+=character(local,u^delta)*digit
                    assert value==0
                    probes+=bits
                    packets+=1
            else:
                fields=tuple(states[1].read(right+(b+1)*u,b+1) for u in offsets)
                probes+=(b+1)*len(fields)
                if active:
                    line=sum(character(local,u)*v for u,v in zip(offsets,fields,strict=True))
            if active:
                correction=sum(character(syndrome,j)*raw[y & (N-1^word)]
                               for j,word in enumerate(words[1:],1))
                decoded=(line*pow(len(offsets),-1,Q)-correction)%Q
                result=(decoded>>bit)&1
        assert result==expected
        assert probes<=t and probes+2048*packet<=after[0]
        return deficient,full,packets

    return fields,recover,before,after,packet


def walsh_gold_replay(exe,combined=0,short=False):
    from subprocess import check_output

    examples=((2,65537,65536),(3,196608,197),(4,393216,33005),
              (5,524288,8101),(6,655360,262141),(7,1048575,1048574))
    if combined>=2:
        examples=((2,69635,69634),(3,196608,197),(4,393216,33005),
                  (5,524288,8101),(6,655360,262141),(7,1048575,1048574))
    if combined==3:
        examples=((8,1048575,786431),)
    if combined==4:
        examples=((4,786432,786431),(7,1048575,917503),(8,1048575,917503))
    if combined==5:
        examples=((2,98301,29939),(4,290991,270345),(7,290991,251175))
    if combined==6:
        examples=((2,524285,400111),(4,290991,270345),(2,917503,699911))
    if combined==7:
        examples=((2,98301,4002),(4,524285,400111),(4,655363,460001))
    if combined==15:
        examples=((1,917503,863411),)
    if combined==14:
        examples=((4,803910,791000),(4,803910,803900))
    if combined==13:
        examples=((2,98301,4002),(2,524285,270881),(2,655363,541919),(4,524285,321193))
    if combined==12:
        examples=((2,524285,270881),(2,655363,541919),(4,524285,321193))
    if combined==11:
        examples=((3,524285,270881),(4,524285,321193),(4,803910,701135))
    if combined==10:
        examples=((2,524285,270881),(2,655363,541919),(4,803910,701135))
    if combined==9:
        examples=((2,524285,270881),(2,655363,541919),(2,786431,684421))
    if combined==8:
        examples=((2,98301,4002),(2,917503,699911),(4,803910,701135))
    if short:
        examples=((2,16384,7159),(4,40960,20785),(7,65535,48235))
    inputs=[walsh_example((b<<20)+r,i,combined) for b,r,i in examples]
    stream='\n'.join(' '.join(map(str,line[0])) for line in inputs)+'\n'
    flag='--width8' if combined==3 else '--projected'
    lines=iter(check_output([exe,flag,*[str(b) for b,_,_ in examples]],
                            input=stream,text=True).splitlines())
    assert next(lines)=='exact cone masks 1048576 offsets 32768'
    deficient=full=packets=0
    for (b,r,_),(fields,recover,before,after,packet) in zip(examples,inputs,strict=True):
        for _ in range(32):
            prefix,a,z,lead=next(lines).rsplit(' ',3)
            assert prefix=='joint masks' and int(lead)==fields[0]
            d,f,p=recover(int(a),int(z))
            deficient+=d
            full+=f
            packets+=p
        assert next(lines)==f'width {b} packet {packet} addressed recoveries 32 state {packet<<20} probes {2048*packet} wire {2048*packet+40}'
        print('Gold Walsh suffix quote',(b<<20)+r,before,after,flush=True)
    assert next(lines,None) is None and deficient and full
    if combined>=8:
        labels=("assigned banks", "multi-projection", "regrouped masks",
                "split mask groups", "alternate covers", "narrow suffix",
                "binary suffix", "binary head")
        assert packets
        print(f"Gold {labels[combined-8]} draws packets",32*len(examples),packets,flush=True)
    elif combined==7:
        assert packets
        print("Gold reachable banks draws packets",32*len(examples),packets,flush=True)
    elif combined==6:
        assert packets
        print("Gold projected banks draws packets",32*len(examples),packets,flush=True)
    elif combined==5:
        assert packets
        print("Gold mixed suffix draws packets",32*len(examples),packets,flush=True)
    elif combined==4:
        assert packets
        print("Gold optimal suffix widths draws packets",len(examples),32*len(examples),packets,flush=True)
    elif combined==3:
        assert packets
        print("Gold width8 draws and suffix packets",32,packets,flush=True)
    elif combined==2:
        assert packets
        print('Gold funded suffix widths addressed and packets',6,192,packets,flush=True)
    elif combined==1:
        assert packets
        print('Gold circuit suffix widths addressed and packets',6,192,packets,flush=True)
    else:
        print('Gold Walsh suffix widths, addressed, deficient and full',6,192,deficient,full,flush=True)


if __name__=='__main__':
    import sys

    if sys.argv[1:2]==['--bit-head-gold']:
        walsh_gold_replay(sys.argv[2],15)
    elif sys.argv[1:2]==['--bit-suffix-gold']:
        walsh_gold_replay(sys.argv[2],14)
    elif sys.argv[1:2]==['--narrow-suffix-gold']:
        walsh_gold_replay(sys.argv[2],13)
    elif sys.argv[1:2]==['--alternate-cover-gold']:
        walsh_gold_replay(sys.argv[2],12)
    elif sys.argv[1:2]==['--split-bank-gold']:
        walsh_gold_replay(sys.argv[2],11)
    elif sys.argv[1:2]==['--regrouped-bank-gold']:
        walsh_gold_replay(sys.argv[2],10)
    elif sys.argv[1:2]==['--multi-projection-gold']:
        walsh_gold_replay(sys.argv[2],9)
    elif sys.argv[1:2]==['--assigned-bank-gold']:
        walsh_gold_replay(sys.argv[2],8)
    elif sys.argv[1:2]==['--reachable-bank-gold']:
        walsh_gold_replay(sys.argv[2],7)
    elif sys.argv[1:2]==['--adaptive-bank-gold']:
        walsh_gold_replay(sys.argv[2],6)
    elif sys.argv[1:2]==['--mixed-width-gold']:
        walsh_gold_replay(sys.argv[2],5)
    elif sys.argv[1:2]==['--short-optimal-gold']:
        walsh_gold_replay(sys.argv[2],4,True)
    elif sys.argv[1:2]==['--optimal-suffix-gold']:
        walsh_gold_replay(sys.argv[2],4)
    elif sys.argv[1:2]==['--width8-gold']:
        walsh_gold_replay(sys.argv[2],3)
    elif sys.argv[1:2]==['--funded-circuit-gold']:
        walsh_gold_replay(sys.argv[2],2)
    elif sys.argv[1:2]==['--circuit-gold']:
        walsh_gold_replay(sys.argv[2],1)
    elif sys.argv[1:2]==['--walsh-gold']:
        walsh_gold_replay(sys.argv[2])
    elif sys.argv[1:2]==['--gold']:
        hybrid_replay(sys.argv[2])
    elif sys.argv[1:]==['--paired']:
        bundled_replay()
    else:
        unbundled_replay()
