from collections import deque
from itertools import islice
import sys

from collections import Counter
from fractions import Fraction
from functools import partial
from random import Random

from compact_balanced_bin_codec import (header, layout, pack, prefix_header,
                                        prefix_pack, prefix_prices, read,
                                        verify as verify_balanced)
from compact_combinadic_replay import new_encoder
from compact_exact_state_replay import code, decode, frame_count, packet, parity, sign
from compact_single_occurrence_replay import encode_bins
from functools import lru_cache

import replay as core
from compact_deeper_bins_replay import deeper
from compact_rank_frontier_replay import frontier
from compact_span_counts_replay import chart, quote
from compact_span_no_stripe_replay import WIDTHS, compare as previous


SUFFIX_WIDTHS=(6,8,10,12,15)
STOP=20


@lru_cache(maxsize=40)
def heads(b,q):
    prices={}
    begin=core.base_dimension(q)
    for d in range(begin,min(begin+3,9)):
        for pref in (False,True):
            row=chart(q,d,pref)
            if row is None:
                continue
            for t in range(max(2,q-b-9),12):
                T,C,R=quote(b,q,d,row,t)
                stripe=b<<(q-b-t)
                prices[T-stripe,C-stripe,R]=(q,b,d,pref,t,*row[1:])
    return tuple(frontier(prices))


@lru_cache(maxsize=128)
def suffix_prices(length,b,caps):
    words,tail=divmod(length,b)
    if words.bit_length()>STOP+1:
        return ()
    costs={(tail,tail,0):()}
    for d in range(words.bit_length()-1,-1,-1):
        if not (words>>d)&1:
            continue
        options={}
        for (T,C,R),plan in costs.items():
            for (t,c,r),mode in deeper(b,d):
                combined=T+t,C+c,R+r
                if all(x<=y for x,y in zip(combined,caps,strict=True)):
                    options[combined]=plan+((d,mode),)
        costs=dict(frontier(options))
        if not costs:
            break
    return tuple((p,parts) for p,parts in costs.items()
                 if any(mode is not None for _,mode in parts))


def compare(n):
    _,before,_=previous(n)
    best=before
    ceilings=(*before[:2],n)
    selected=None
    for b in WIDTHS:
        q=(n//b).bit_length()-1
        if not 31<=q<=35 or not 0<=q-b-11<=9:
            continue
        length=n-(b<<q)
        if not 0<length<max(SUFFIX_WIDTHS)<<(STOP+1):
            continue
        offers=[(p,mode) for p,mode in heads(b,q)
                if all(x<=y for x,y in zip(p,ceilings,strict=True))]
        if not offers:
            continue
        caps=tuple(price-min(p[j] for p,_ in offers)
                   for j,price in enumerate(ceilings))
        for width in SUFFIX_WIDTHS:
            for tail,parts in suffix_prices(length,width,caps):
                for head,mode in offers:
                    score=tuple(x+y for x,y in zip(head,tail,strict=True))
                    if score<best and all(x<=y for x,y in zip(score,ceilings,strict=True)):
                        best,selected=score,(mode,length,width,parts)
    return before,best,selected


def fixture(q,b,rank,t,stripe,rng,prefix=False,expose=False):
    size=1<<q
    h=b+t
    Q=(1<<b)+1
    raw=[rng.randrange(1<<b) for _ in range(size)]
    data=[v if (not stripe or j&((1<<h)-1)) else 0 for j,v in enumerate(raw)]
    _,rows,E,z,F=code(q,rank,False)
    spectrum=core.walsh(data,Q)
    if stripe:
        state,start=new_encoder(spectrum,b,h,F)
    else:
        write,load=(prefix_pack,prefix_header) if prefix else (pack,header)
        state,start=encode_bins(spectrum,b,h,F,pack=partial(write,t=t),
                                parse=partial(load,t=t),decode_field=read)
    raw_answers=[]
    stripes=tuple(raw[j] for j in range(0,size,1<<h)) if stripe else ()
    for x in range(size):
        raw_answers.append({f:data[x^f] for f in E})
    messages=[]
    for y in range(size):
        mapped=tuple(w&y for w in rows)
        if len(set(mapped))<len(rows):
            assert y in E
            messages.append(((),()))
            continue
        frequencies=tuple(f for f in range(size) if all(parity(f,w)==parity(z,a)
                                                        for a,w in enumerate(mapped)))
        assert len(frequencies)==size>>rank and not set(F).intersection(frequencies)
        field=start()
        values=[field(f)[0] for f in frequencies]
        assert values==[spectrum[f] for f in frequencies]
        step=1<<(b-1)
        reply=tuple(packet(values[i:i+step],b) for i in range(0,len(values),step))
        messages.append((frequencies,reply))

    def spectral(y):
        _,reply=messages[y]
        return [d for frame in reply for d in decode(frame,b,(len(frame)-1)//b)]

    def recover(i,x,y,received=None):
        assert i==x^y
        if stripe and not (i&((1<<h)-1)):
            return stripes[i>>h],0
        E_values=raw_answers[x]
        frequencies,_=messages[y]
        if not frequencies:
            return E_values[y],0
        digits=spectral(y) if received is None else received
        value=sum(sign(i,f)*v for f,v in zip(frequencies,digits,strict=True))*pow(len(frequencies),-1,Q)
        value-=sum(sign(z,a)*E_values[y&(size-1-w)] for a,w in enumerate(rows[1:],1))
        return value%Q,len(digits)
    if expose:
        return raw,recover,len(state),spectral
    return raw,recover,len(state)


def verify(prefix=False):
    rng=Random(11235)
    H,head,physical_h=fixture(7,3,2,2,False,rng,prefix=prefix)
    S,suffix,physical_s=fixture(6,4,2,2,True,rng)
    raw_tail=[rng.getrandbits(1) for _ in range(7)]
    checked=fields=tail_count=0
    for which,indices in ((0,(0,1,9,42,127)),(1,(0,1,7,13,63)),(2,tuple(range(7)))):
        for i in indices:
            count0=Counter()
            count1=Counter()
            for x in range(128):
                y=x^(i if which<2 else 0)
                count0[x]+=1
                count1[y]+=1
                left,fields0=head(x^y,x,y)
                right,fields1=suffix((x^y)&63,x&63,y&63)
                result=(left,right,raw_tail[i] if which==2 else 0)[which]
                expected=(H if which==0 else S if which==1 else raw_tail)[i]
                assert result==expected
                fields+=fields0+fields1
                checked+=1
                tail_count+=which==2
            assert count0==count1==Counter(range(128))
    return checked,fields,tail_count,physical_h,physical_s


def streamed(values,Q):
    width=len(values)
    half=1
    pass_words=butterflies=0
    out=list(values)
    while half<width:
        src=iter(out)
        nxt=[]
        for _ in range(width//(2*half)):
            left=deque(islice(src,half))
            differences=deque()
            while left:
                a=left.popleft()
                b=next(src)
                total=a+b
                delta=a-b
                if total>=Q:
                    total-=Q
                if delta<0:
                    delta+=Q
                nxt.append(total)
                differences.append(delta)
                butterflies+=1
                pass_words+=6
            nxt.extend(differences)
        assert next(src,None) is None and len(nxt)==width
        out=nxt
        half*=2
    return out,butterflies,pass_words


def check_word_streams():
    rng = Random(4297801)
    words = butterflies = transfers = 0
    for q in (0, 1, 2, 5, 8, 11):
        for b in (6, 8, 10, 15, 2*q+16):
            for Q in ((1 << b)-1, (1 << b)+1):
                data = [rng.randrange(Q) for _ in range(1 << q)]
                actual, steps, moves = streamed(data, Q)
                assert actual == core.walsh(data, Q)
                assert steps == q * len(data) // 2 and moves == 6 * steps
                words += len(data)
                butterflies += steps
                transfers += moves
    return words, butterflies, transfers


def check_selected_setup(prefix=False):
    rng=Random(71372)
    layouts=words=transfers=bits=0
    for q,b,d,t,stripe in ((7,3,2,2,False),(6,4,2,2,True),
                            (12,6,4,5,False),(14,8,4,5,True)):
        raw=[rng.randrange(1<<b) for _ in range(1<<q)]
        source=[v if not stripe or i&((1<<(b+t))-1) else 0 for i,v in enumerate(raw)]
        modulus=(1<<b)+1
        spectrum,_,moves=streamed(source,modulus)
        expected=core.walsh(source,modulus)
        assert spectrum==expected
        _,_,_,_,F=code(q,d,False)
        def encode_state(values):
            if stripe:
                return new_encoder(values,b,b+t,F)[0]
            write,load=(prefix_pack,prefix_header) if prefix else (pack,header)
            return encode_bins(values,b,b+t,F,pack=partial(write,t=t),
                               parse=partial(load,t=t),decode_field=read)[0]
        actual=encode_state(spectrum)
        assert actual==encode_state(expected)
        layouts+=1
        words+=len(spectrum)
        transfers+=moves
        bits+=len(actual)
    return layouts,words,transfers,bits


def verify_bins():
    rng=Random(128)
    cases=0
    for b,t in ((2,2),(3,2),(4,3),(5,3),(6,3),(8,2)):
        alphabet=1<<b
        size=1<<(b+t)
        pool=[]
        for n in (alphabet-1,alphabet,size-5,size):
            pool.extend([rng.randrange(alphabet+1) for _ in range(n)] for _ in range(20))
        pool.append([j%alphabet for j in range(size)])
        for c in range(1<<t):
            pool.append([0]*c+[1+(j%alphabet) for j in range(size-c)])
        for values in pool:
            serialized=prefix_pack(values,b,t)
            parsed=prefix_header(serialized,0,len(values),b,t)
            selected=layout(len(values),b,t)
            if selected is not None:
                assert len(serialized)==b*len(values)+selected[1] and parsed[-1]<=selected[2]
            out=[read(serialized,parsed,j,b)[0] for j in range(len(values))]
            assert out==values
            cases+=1
    return cases


def compare_prefix(n,selection=None):
    _,before,plan=compare(n) if selection is None else selection
    if plan is None:
        return before,before
    head,_,_,_=plan
    q,b,d,prefix,t,*_=head
    row=chart(q,d,prefix)
    old_T,old_C,old_R=quote(b,q,d,row,t)
    new_T,new_C,new_R=quote(b,q,d,row,t,prefix_prices)
    assert new_T<=old_T and new_C==old_C and new_R<=old_R
    return before,(before[0]+new_T-old_T,before[1],before[2]+new_R-old_R)


def prefix_replay():
    print('canonical prefix physical bin fixtures',verify_bins(),flush=True)
    print('canonical prefix true balanced marker',*verify_balanced(True),flush=True)
    print('canonical prefix streamed setup layouts, words, moves and bits',
          *check_selected_setup(True),flush=True)
    print('canonical prefix composed physical fields tail and states',*verify(True),flush=True)
    strict=[0,0]
    for n in (32212516864,32229031936,687198961664):
        before,after=compare_prefix(n)
        assert after[0]<=before[0] and after[1]==before[1] and after[2]<=before[2]<=n
        strict[0]+=after[0]<before[0]
        strict[1]+=after[2]<before[2]
        print('canonical prefix whole witness',n,before,after,flush=True)
    assert all(strict)
    print('canonical prefix sample and strict T/R',3,*strict,flush=True)


def log_interval(z,terms):
    low=2*sum(z**(2*j+1)/(2*j+1) for j in range(terms))
    return low,low+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))


LOG2=log_interval(Fraction(1,3),60)


@lru_cache(maxsize=32)
def overhead(width):
    return log_interval(Fraction(1,(1<<(width+1))+1),8)


@lru_cache(maxsize=1024)
def extra_digits(a,k,b):
    al,au=overhead(a)
    bl,bu=overhead(b)
    lo=max(0,(LOG2[0]-k*au)//bu)
    hi=(LOG2[1]-k*al)//bl
    assert lo<=hi
    if lo==hi:
        return lo
    left=pow((1<<a)+1,k)
    Q=(1<<b)+1
    while lo<hi:
        j=(lo+hi+1)//2
        if left*pow(Q,j)<=1<<(a*k+b*j+1):
            lo=j
        else:
            hi=j-1
    return lo


def pooled_counts(pools):
    if not pools:
        return 0,0
    if len(pools)==1:
        (b,k),=pools
        B=extra_digits(b,0,b)
        frames=(k+B-1)//B
        return frames,frames
    (a,n),(b,m)=pools
    A,B=extra_digits(a,0,a),extra_digits(b,0,b)
    full,tail=divmod(n,A)
    small=full+bool(tail)
    capacity=full*extra_digits(a,A,b)+(extra_digits(a,tail,b) if tail else 0)
    remaining=max(0,m-capacity)
    return small+(remaining+B-1)//B,small+(m+B-1)//B


def shape(pools):
    if not pools:
        return
    (a,n),*other=pools
    A=extra_digits(a,0,a)
    if not other:
        for j in range(0,n,A):
            yield ((a,min(A,n-j)),)
        return
    (b,m),=other
    B=extra_digits(b,0,b)
    for j in range(0,n,A):
        k=min(A,n-j)
        extra=min(m,extra_digits(a,k,b))
        m-=extra
        yield ((a,k),(b,extra)) if extra else ((a,k),)
    for j in range(0,m,B):
        yield ((b,min(B,m-j)),)


@lru_cache(maxsize=64)
def radix_power(width,count):
    return pow((1<<width)+1,count)


def pack_run(values,width):
    def split(lo,hi):
        if hi-lo==1:
            return values[lo]
        mid=(lo+hi)//2
        return split(lo,mid)+radix_power(width,mid-lo)*split(mid,hi)
    return split(0,len(values))


def unpack_run(value,width,count):
    values=[]
    def split(word,length):
        if length==1:
            assert 0<=word<=1<<width
            values.append(word)
            return
        low=length//2
        upper,lower=divmod(word,radix_power(width,low))
        split(lower,low)
        split(upper,length-low)
    split(value,count)
    return values


def pool_roundtrip(fields):
    pools=tuple((b,len(seq)) for b,seq in sorted(fields.items()) if seq)
    sources={b:iter(seq) for b,seq in fields.items()}
    recovered={b:[] for b in fields}
    frames=mixed=bits=0
    for runs in shape(pools):
        value,place,length=0,1,1
        for b,count in runs:
            value+=place*pack_run(tuple(islice(sources[b],count)),b)
            place*=radix_power(b,count)
            length+=b*count
        assert value<place<=1<<length
        # Serialize fixed little-endian bit frames; unused byte bits are not sent.
        wire=[(byte>>i)&1 for byte in value.to_bytes((length+7)//8,'little')
              for i in range(8)][:length]
        stored=bytearray((length+7)//8)
        for i,bit in enumerate(wire):
            stored[i//8]|=bit<<(i%8)
        value=int.from_bytes(stored,'little')
        for b,count in runs:
            value,block=divmod(value,radix_power(b,count))
            recovered[b].extend(unpack_run(block,b,count))
        assert value==0
        frames+=1
        mixed+=len(runs)==2
        bits+=length
    assert frames==pooled_counts(pools)[0]
    return recovered,frames,mixed,bits


def pooled_recovery():
    rng=Random(94125)
    H,head,_,head_fields=fixture(7,3,2,2,False,rng,prefix=True,expose=True)
    S,suffix,_,suffix_fields=fixture(6,4,2,2,True,rng,expose=True)
    cases=frames=mixed=bits=fields=0
    for y in range(128):
        values={3:head_fields(y),4:suffix_fields(y&63)}
        recovered,f,m,c=pool_roundtrip(values)
        assert recovered==values
        frames+=f
        mixed+=m
        bits+=c
        fields+=sum(map(len,recovered.values()))
        for i in (0,1,11,39,61,92,127):
            x=i^y
            assert head(i,x,y,recovered[3])[0]==H[i]
            j=i&63
            assert suffix(j,x&63,y&63,recovered[4])[0]==S[j]
            cases+=2
    assert mixed
    return cases,fields,frames,mixed,bits


def compare_pooled(n):
    selection=compare(n)
    _,before=compare_prefix(n,selection)
    plan=selection[2]
    if plan is None:
        return before,before,None
    head,_,width,path=plan
    q,b,rank=head[:3]
    fields=1<<(q-rank)
    pools=Counter({b:fields})
    prior=frame_count(b,fields)
    for dimension,mode in path:
        if mode is not None:
            fields=1<<(dimension-mode[0])
            pools[width]+=fields
            prior+=frame_count(width,fields)
    layout=tuple(sorted(pools.items()))
    joint,separate=pooled_counts(layout)
    assert joint<=separate<=prior
    return before,(before[0],before[1]-prior+joint,before[2]),(layout,prior,separate,joint)


def pooled_replay():
    print('largest pooled mask recovery targets, fields, frames, mixed and bits',
          *pooled_recovery(),flush=True)
    strict=beyond=largest=0
    cases=((15,31),(16,32),(18,33),(15,34),(20,35))
    for b,q in cases:
        for tail in (18,20,22,24):
            n=(b<<q)+(1<<tail)
            before,after,layout=compare_pooled(n)
            assert before[0]==after[0] and before[2]==after[2] and after[1]<=before[1]
            strict+=after[1]<before[1]
            beyond+=layout[3]<layout[2]
            largest=max(largest,before[1]-after[1])
            print('largest pooled complete price',n,before,after,layout,flush=True)
    print('largest pooled sample, strict C, beyond separate and biggest',20,strict,beyond,largest,
          flush=True)


if __name__=='__main__':
    if sys.argv[1:]==['--pooled-only']:
        pooled_replay()
        sys.exit(0)
    if sys.argv[1:]==['--prefix-only']:
        prefix_replay()
        sys.exit(0)
    print('largest streamed setup fields, butterflies and moves',*check_word_streams(),flush=True)
    print('largest streamed exact selected layouts, fields, moves and bits',*check_selected_setup(),flush=True)
    if sys.argv[1:]==['--setup-only']:
        sys.exit(0)
    print('largest coded remainder shared physical, fields, tail and states',*verify(),flush=True)
    strict=[0,0]
    selected=raised=0
    for b,q in ((15,31),(16,32),(18,33),(15,34),(20,35)):
        for i in (18,20,22,24):
            n=(b<<q)+(1<<i)
            before,after,plan=compare(n)
            assert after[0]<=before[0] and after[1]<=before[1] and after[2]<=n
            selected+=plan is not None
            raised+=after[2]>before[2]
            for j in (0,1):
                strict[j]+=after[j]<before[j]
            print('larger coded remainder',n,before,after,plan,flush=True)
    assert selected and all(strict)
    print('largest coded remainder workload, strict T/C, selected and right rises',20,*strict,selected,raised,flush=True)
