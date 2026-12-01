from collections import deque
from itertools import accumulate, combinations, islice
from math import comb
import sys

from collections import Counter
from functools import partial
from random import Random

from compact_balanced_bin_codec import (header, layout, pack, prefix_header,
                                        prefix_pack, prefix_prices, previous_limits, read,
                                        tall_physical, tight_prefix_physical,
                                        verify as verify_balanced)
from compact_coordinate_order_replay import medium_group_offer
from compact_combinadic_replay import new_encoder
from compact_exact_state_replay import code, decode, frame_count, packet, parity, sign, span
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


def fixture(q,b,rank,t,stripe,rng,prefix=False,selected=None,tight=False,geometry=None):
    size=1<<q
    h=b+t
    Q=(1<<b)+1
    raw=[rng.randrange(1<<b) for _ in range(size)]
    data=[v if (not stripe or j&((1<<h)-1)) else 0 for j,v in enumerate(raw)]
    _,rows,E,z,F=code(q,rank,False) if geometry is None else geometry
    spectrum=core.walsh(data,Q)
    if stripe:
        state,start=new_encoder(spectrum,b,h,F)
    else:
        write,load=(prefix_pack,prefix_header) if prefix else (pack,header)
        options=dict(t=t,tight=tight) if prefix else dict(t=t)
        state,start=encode_bins(spectrum,b,h,F,pack=partial(write,**options),
                                parse=partial(load,**options),decode_field=read)
    xs,ys=(range(size),range(size)) if selected is None else selected
    stripes=tuple(raw[j] for j in range(0,size,1<<h)) if stripe else ()
    raw_answers={x:{f:data[x^f] for f in E} for x in xs}
    messages={}
    for y in ys:
        mapped=tuple(w&y for w in rows)
        if len(set(mapped))<len(rows):
            assert y in E
            messages[y]=(),()
            continue
        frequencies=tuple(f for f in range(size) if all(parity(f,w)==parity(z,a)
                                                        for a,w in enumerate(mapped)))
        assert len(frequencies)==size>>rank and not set(F).intersection(frequencies)
        field=start()
        values=[field(f)[0] for f in frequencies]
        assert values==[spectrum[f] for f in frequencies]
        step=1<<(b-1)
        reply=tuple(packet(values[i:i+step],b) for i in range(0,len(values),step))
        messages[y]=frequencies,reply

    def recover(i,x,y):
        assert i==x^y
        if stripe and not (i&((1<<h)-1)):
            return stripes[i>>h],0
        E_values=raw_answers[x]
        frequencies,encoded=messages[y]
        if not frequencies:
            return E_values[y],0
        digits=[d for frame in encoded for d in decode(frame,b,(len(frame)-1)//b)]
        value=sum(sign(i,f)*v for f,v in zip(frequencies,digits,strict=True))*pow(len(frequencies),-1,Q)
        value-=sum(sign(z,a)*E_values[y&(size-1-w)] for a,w in enumerate(rows[1:],1))
        return value%Q,len(digits)
    return raw,recover,len(state)


def verify(prefix=False,head_width=3,full_suffix=False,suffix_width=None,extra=False):
    rng=Random(11235)
    t=2 if head_width==3 else 7-head_width
    head=fixture(7,head_width,2,t,False,rng,prefix=prefix)
    if full_suffix:
        b=head_width if suffix_width is None else suffix_width
        second=fixture(6,b,2,6-b,False,rng,prefix=prefix)
    else:
        second=fixture(6,4,2,2,True,rng)
    blocks=[(7,head,(0,1,9,42,127)),(6,second,(0,1,7,13,63))]
    if extra:
        blocks.append((5,fixture(5,4,1,1,True,rng),(0,1,3,17,31)))
    raw_tail=[rng.getrandbits(1) for _ in range(7)]
    indices=[points for _,_,points in blocks]+[tuple(range(7))]
    checked=fields=tail_count=0
    for which,points in enumerate(indices):
        for i in points:
            count0=Counter()
            count1=Counter()
            for x in range(128):
                y=x^(i if which<len(blocks) else 0)
                count0[x]+=1
                count1[y]+=1
                answers=[]
                for q,(_,recover,_),_ in blocks:
                    mask=(1<<q)-1
                    value,read_count=recover((x^y)&mask,x&mask,y&mask)
                    answers.append(value)
                    fields+=read_count
                if which<len(blocks):
                    assert answers[which]==blocks[which][1][0][i]
                else:
                    reply=raw_tail[:]
                    assert reply[i]==raw_tail[i]
                    tail_count+=1
                checked+=1
            assert count0==count1==Counter(range(128))
    return checked,fields,tail_count,*(block[2] for _,block,_ in blocks)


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


@lru_cache(maxsize=48)
def taller_head(q,b,d,prefix,old_height):
    row=chart(q,d,prefix)

    def no_stripe(height):
        T,C,R=quote(b,q,d,row,height,prefix_prices)
        stripe=b<<(q-b-height)
        return T-stripe,C-stripe,R

    before=no_stripe(old_height)
    best=before
    height=old_height
    for t in range(12,min(15,q-b)+1):
        candidate=no_stripe(t)
        assert candidate[1]==before[1]
        if candidate[0]<before[0] and candidate[2]<=before[2] and candidate<best:
            best,height=candidate,t
    return tuple(a-c for a,c in zip(before,best,strict=True)),height


def compare_taller(n):
    selection=compare(n)
    _,before=compare_prefix(n,selection)
    plan=selection[2]
    if plan is None:
        return before,before,None
    q,b,d,prefix,height,*_=plan[0]
    savings,chosen=taller_head(q,b,d,prefix,height)
    after=tuple(a-s for a,s in zip(before,savings,strict=True))
    return before,after,chosen


def taller_replay():
    print('taller true balanced bin recovery, fields, marker fields, state and debit',
          *tall_physical(),flush=True)
    strict_T=strict_R=0
    for n in (32212516864,32229031936,687198961664):
        old,new,height=compare_taller(n)
        assert new[0]<=old[0] and new[1]==old[1] and new[2]<=old[2]<=n
        strict_T+=new[0]<old[0]
        strict_R+=new[2]<old[2]
        print('taller canonical prefix complete price',n,old,new,height,flush=True)
    print('taller canonical prefix sample and strict T/R',3,strict_T,strict_R,flush=True)


NEW_WIDTHS=(11,12,13,14,17,19,21,22,23,24)


@lru_cache(maxsize=40)
def width_head_options(b,q):
    t=min(11,q-b)
    stripe=b<<(q-b-t)
    begin=core.base_dimension(q)
    options=[]
    for d in range(begin,min(begin+3,9)):
        for prefix in (False,True):
            row=chart(q,d,prefix)
            if row is not None:
                T,C,R=quote(b,q,d,row,t,prefix_prices)
                options.append(((T-stripe,C-stripe,R),(b,q,d,prefix,t,*row[1:])))
    return tuple(options)


def width_offer(n,widths,dimensions,before,options=width_head_options):
    best=before
    chosen=None
    for b in widths:
        q=(n//b).bit_length()-1
        if q not in dimensions or q-b>20:
            continue
        tail=n-(b<<q)
        if tail>1<<18:
            continue
        for (T,C,R),mode in options(b,q):
            price=T+tail,C+tail,R
            if (price<best and price[0]<before[0] and price[1]<=before[1]
                    and price[2]<=before[2]):
                best,chosen=price,(*mode[:5],tail,*mode[5:])
    return before,best,chosen


def compare_widths(n):
    _,before,_=compare_taller(n)
    return width_offer(n,NEW_WIDTHS,range(31,36),before)


def through39(n):
    _,before,_=compare_widths(n)
    return width_offer(n,range(16,25),range(36,40),before)


def widths_physical():
    rng=Random(18832)
    trials=returned=tail_trials=state_bits=0
    q=8
    for b in (17,19,21):
        raw,recover,right=fixture(q,b,3,q-b,False,rng,prefix=True)
        state_bits+=right
        tail=[rng.getrandbits(1) for _ in range(7)]
        for i in (0,1,117,255):
            Y=Counter()
            for x in range(1<<q):
                y=x^i
                Y[y]+=1
                value,fields=recover(i,x,y)
                assert value==raw[i]
                returned+=fields
                trials+=1
            assert Y==Counter(range(1<<q))
        for x in range(1<<q):
            y=x
            head,_=recover(x^y,x,y)
            reply=tail+core.bits(head,b)
            for i,bit in enumerate(tail):
                assert reply[i]==bit
                tail_trials+=1
    return trials,returned,tail_trials,state_bits


def widths_replay():
    print('width-gap physical head targets, fields, tail targets and state bits',
          *widths_physical(),flush=True)
    strict=[0,0,0]
    cases=((17,31,0),(17,31,37),(19,32,0),(21,33,257),(17,34,0),(21,35,1))
    for b,q,tail in cases:
        n=(b<<q)+tail
        old,new,mode=compare_widths(n)
        assert new[0]<=old[0] and new[1]<=old[1] and new[2]<=old[2]<=n
        for j in range(3):
            strict[j]+=new[j]<old[j]
        print('width-gap complete exact price',n,old,new,mode,flush=True)
    print('width-gap sample and strict T/C/R',len(cases),*strict,flush=True)


def through39_replay():
    from compact_span_larger_pure_replay import verify_raw_equivalence
    print('through39 exact span-count literal comparisons',verify_raw_equivalence(),flush=True)
    print('through39 full-input width and tail fixtures',*widths_physical(),flush=True)
    strict=[0,0,0]
    cases=((17,36,0),(17,36,13),(19,37,257),(21,38,0),(23,39,1))
    for b,q,tail in cases:
        n=(b<<q)+tail
        before,after,plan=through39(n)
        assert all(x<=y for x,y in zip(after,before,strict=True)) and after[2]<=n
        for i in range(3):
            strict[i]+=after[i]<before[i]
        print('through39 full head exact whole price',n,before,after,plan,flush=True)
    print('through39 sample and strict T/C/R',len(cases),*strict,flush=True)


def coded_head_remainder(n,before,widths,dimensions,options):
    best,choice=before,None
    for b in widths:
        q=(n//b).bit_length()-1
        if q not in dimensions or q-b>20:
            continue
        length=n-(b<<q)
        if not (1<<18)<length<(max(SUFFIX_WIDTHS)<<(STOP+1)):
            continue
        heads=frontier({p:mode for p,mode in options(b,q)
                        if all(x<=y for x,y in zip(p,before,strict=True))})
        if not heads:
            continue
        caps=tuple(x-min(p[i] for p,_ in heads) for i,x in enumerate(before))
        for width in SUFFIX_WIDTHS:
            for suffix,parts in suffix_prices(length,width,caps):
                for head,mode in heads:
                    price=tuple(x+y for x,y in zip(head,suffix,strict=True))
                    if (price<best and price[0]<before[0]
                            and all(x<=y for x,y in zip(price,before,strict=True))):
                        best,choice=price,(mode,length,width,parts)
    return before,best,choice


def compare_through39_coded(n):
    _,before,_=through39(n)
    return coded_head_remainder(n,before,range(16,25),range(36,40),width_head_options)


def through39_coded_replay():
    print('through39 coded recovery fields tail and states',*verify(True,17),flush=True)
    wins=[0,0,0]
    cases=((17,36,1<<20),(19,37,1<<22),(21,38,1<<24))
    for b,q,tail in cases:
        n=(b<<q)+tail
        prior,price,plan=compare_through39_coded(n)
        assert all(x<=y for x,y in zip(price,prior,strict=True)) and price[2]<=n
        for i in range(3):
            wins[i]+=price[i]<prior[i]
        print('through39 coded complete price',n,prior,price,plan,flush=True)
    print('through39 coded sample and strict T/C/R',len(cases),*wins,flush=True)


@lru_cache(maxsize=60)
def dyadic_modes(b,q):
    if q<=20:
        return deeper(b,q)
    fields=b<<q
    prices={(fields,fields,0):None}
    if q-b>=2:
        for (T,C,R),mode in width_head_options(b,q):
            prices[T,C-2*q,R]=mode[2:]
    return tuple(frontier(prices))


def dyadic_partition(b,words,tail,q,before,modes=dyadic_modes):
    costs={(tail,tail+2*q,0):()}
    for d in range(q,-1,-1):
        if not (words>>d)&1:
            continue
        offers={}
        for prefix,path in costs.items():
            for room,mode in modes(b,d):
                if d==q and mode is None:
                    continue
                total=tuple(x+y for x,y in zip(prefix,room,strict=True))
                if all(x<=y for x,y in zip(total,before,strict=True)):
                    offers[total]=path+((d,mode),)
        costs=dict(frontier(offers))
        if not costs:
            return before,None
    winner=min(costs)
    return winner,costs[winner]


def compare_dyadic(n):
    _,before,_=compare_through39_coded(n)
    best=before
    choice=None
    for b in (17,19,21,23):
        words,tail=divmod(n,b)
        q=words.bit_length()-1
        if not 36<=q<=39 or q-b>20:
            continue
        if (words>>21).bit_count()!=2 or words.bit_count()>7:
            continue
        candidate,mode=dyadic_partition(b,words,tail,q,before)
        if candidate<best and candidate[0]<before[0]:
            best,choice=candidate,(b,tail,mode)
    return before,best,choice


def dyadic39_replay():
    print('through39 dyadic physical fields tails and states',
          *verify(True,17,True),flush=True)
    wins=[0,0,0]
    cases=((17,36,2),(19,37,2),(21,38,1))
    for b,q,gap in cases:
        n=(b<<q)+(b<<(q-gap))+(b<<19)+13
        old,new,plan=compare_dyadic(n)
        assert all(x<=y for x,y in zip(new,old,strict=True)) and new[2]<=n
        for i in range(3):
            wins[i]+=new[i]<old[i]
        print('through39 dyadic complete price',n,old,new,plan,flush=True)
    print('through39 dyadic sample and strict T/C/R',len(cases),*wins,flush=True)


def two_head_shapes(n):
    for b0 in (17,19,21,23):
        q0=(n//b0).bit_length()-1
        if not 36<=q0<=39 or q0-b0>20:
            continue
        remainder=n-(b0<<q0)
        for b1 in range(15,25):
            if b1==b0:
                continue
            q1=(remainder//b1).bit_length()-1
            if 25<=q1<=q0 and q1-b1<=20:
                yield b0,q0,b1,q1,remainder-(b1<<q1)


def two_head_prices(b0,q0,b1,q1):
    for (T0,C0,R0),head in width_head_options(b0,q0):
        for (T1,C1,R1),second in width_head_options(b1,q1):
            yield (T0+T1,C0+C1-2*q1,R0+R1),(head,second)


def compare_two_through39(n):
    _,before,_=compare_dyadic(n)
    best,plan=before,None
    for b0,q0,b1,q1,tail in two_head_shapes(n):
        if tail>1<<18:
            continue
        for (T,C,R),(head,second) in two_head_prices(b0,q0,b1,q1):
            candidate=T+tail,C+tail,R
            if (candidate<best and candidate[0]<before[0]
                    and all(x<=y for x,y in zip(candidate,before,strict=True))):
                best,plan=candidate,(head,second,tail)
    return before,best,plan


def compare_two_coded(n):
    _,before,_=compare_two_through39(n)
    best,plan=before,None
    for b0,q0,b1,q1,tail in two_head_shapes(n):
        if not (1<<18)<tail<(max(SUFFIX_WIDTHS)<<(STOP+1)):
            continue
        offers={p:mode for p,mode in two_head_prices(b0,q0,b1,q1)
                if all(x<=y for x,y in zip(p,before,strict=True))}
        heads=frontier(offers)
        if not heads:
            continue
        caps=tuple(x-min(p[i] for p,_ in heads) for i,x in enumerate(before))
        for width in SUFFIX_WIDTHS:
            for suffix,path in suffix_prices(tail,width,caps):
                for head,(h0,h1) in heads:
                    candidate=tuple(x+y for x,y in zip(head,suffix,strict=True))
                    if (candidate<best and candidate[0]<before[0]
                            and all(x<=y for x,y in zip(candidate,before,strict=True))):
                        best,plan=candidate,(h0,h1,tail,width,path)
    return before,best,plan


def two_through39_replay():
    print('through39 widths physical fields tails and states',
          *verify(True,21,True,24),flush=True)
    wins=[0,0,0]
    cases=((17,36,19,34,13),(19,37,21,35,29),(21,38,23,37,1))
    for b0,q0,b1,q1,tail in cases:
        n=(b0<<q0)+(b1<<q1)+tail
        prior,price,plan=compare_two_through39(n)
        assert all(x<=y for x,y in zip(price,prior,strict=True)) and price[2]<=n
        for j in range(3):
            wins[j]+=price[j]<prior[j]
        print('through39 widths complete price',n,prior,price,plan,flush=True)
    print('through39 widths sample and strict T/C/R',len(cases),*wins,flush=True)


def two_through39_coded_replay():
    print('through39 three-component physical fields tails and states',
          *verify(True,21,True,24,True),flush=True)
    wins=[0,0,0]
    cases=((21,36,24,31,1<<20),(23,37,20,33,1<<22),(23,38,19,37,1<<24))
    for a,q,b,r,tail in cases:
        n=(a<<q)+(b<<r)+tail
        before,after,plan=compare_two_coded(n)
        assert after[2]<=n and all(x<=y for x,y in zip(after,before,strict=True))
        for i in range(3):
            wins[i]+=after[i]<before[i]
        print('through39 two widths coded complete price',n,before,after,plan,flush=True)
    print('through39 two widths coded sample and strict T/C/R',len(cases),*wins,flush=True)


@lru_cache(maxsize=16)
def compare_through39_taller(n):
    _,before,_=compare_two_coded(n)
    _,pure,mode=through39(n)
    if pure!=before or mode is None:
        return before,before,None
    b,q,d,prefix,t,tail,*suffix=mode
    savings,height=taller_head(q,b,d,prefix,t)
    after=tuple(x-y for x,y in zip(before,savings,strict=True))
    return before,after,(b,q,d,prefix,height,tail,*suffix)


def through39_taller_replay():
    print('through39 height fifteen fallback checks fields balanced state marker',
          *tall_physical(3,19,15,False),flush=True)
    strict_T=strict_R=0
    for b,q,tail in ((17,36,0),(19,37,257),(23,39,1)):
        n=(b<<q)+tail
        before,after,mode=compare_through39_taller(n)
        assert all(x<=y for x,y in zip(after,before,strict=True)) and after[1]==before[1]
        strict_T+=after[0]<before[0]
        strict_R+=after[2]<before[2]
        print('through39 taller complete price',n,before,after,mode,flush=True)
    print('through39 taller sample and strict T/R',3,strict_T,strict_R,flush=True)


@lru_cache(maxsize=32)
def width43_options(b,q):
    row=chart(q,9,False)
    assert row is not None
    t=min(11,q-b)
    T,C,R=quote(b,q,9,row,t,prefix_prices)
    stripe=b<<(q-b-t)
    nine=((T-stripe,C-stripe,R),(b,q,9,False,t,*row[1:]))
    return (*width_head_options(b,q),nine)


@lru_cache(maxsize=16)
def compare_through43(n):
    _,before,_=compare_through39_taller(n)
    return width_offer(n,range(20,28),range(40,44),before,width43_options)


def through43_physical(q=12,d=9,tight=False,syndrome=None):
    b,t=5,q-5 if tight or syndrome is not None else 3
    size=1<<q
    columns,rows,E,z,F=code(q,d,False)
    assert chart(q,d,False)[1:]==(len(E),z,len(F))
    if syndrome is not None:
        z=syndrome
        F=tuple(f for f in E if z not in span(c for j,c in enumerate(columns) if f>>j&1))
    excluded=set(E)
    good=tuple(y for y in range(size) if y not in excluded)
    bad=(0,E[len(E)//2],E[-1])
    ys=(*good[:3],good[-1],*bad)
    targets=(0,1,73,size-1)
    xs=tuple(sorted({y^i for y in ys for i in targets}))
    raw,recover,state=fixture(q,b,d,t,False,Random(51455),True,(xs,ys),tight,(columns,rows,E,z,F))
    fields=checks=0
    for y in ys:
        for i in targets:
            v,r=recover(i,y^i,y)
            assert v==raw[i] and r==(0 if y in excluded else size>>d)
            fields+=r
            checks+=1
    return checks,fields,len(E),len(F),state


def through43_replay():
    print('through43 rank9 physical recoveries fields raw omitted state',
          *through43_physical(),flush=True)
    wins=[0,0,0]
    for b,q,tail in ((22,40,0),(23,41,257),(24,42,13),(25,43,1)):
        n=(b<<q)+tail
        before,after,mode=compare_through43(n)
        assert after[2]<=n and all(x<=y for x,y in zip(after,before,strict=True))
        for i in range(3):
            wins[i]+=after[i]<before[i]
        print('through43 complete price',n,before,after,mode,flush=True)
    print('through43 sample and strict T/C/R',4,*wins,flush=True)


def compare_through43_coded(n):
    _,before,_=compare_through43(n)
    return coded_head_remainder(n,before,range(20,28),range(40,44),width43_options)


def through43_coded_replay():
    print('through43 coded physical recoveries fields tails states',
          *verify(True,22),flush=True)
    wins=[0,0,0]
    for b,q,k in ((22,40,20),(23,41,22),(24,42,24)):
        n=(b<<q)+(1<<k)
        before,after,plan=compare_through43_coded(n)
        assert all(x<=y for x,y in zip(after,before,strict=True)) and after[2]<=n
        for i in range(3):
            wins[i]+=after[i]<before[i]
        print('through43 coded complete price',n,before,after,plan,flush=True)
    print('through43 coded sample and strict T/C/R',3,*wins,flush=True)


@lru_cache(maxsize=32)
def dyadic43_modes(b,q):
    if q<40:
        return dyadic_modes(b,q)
    fields=b<<q
    offers={(fields,fields,0):None}
    if q-b>=2:
        for (T,C,R),mode in width43_options(b,q):
            offers[T,C-2*q,R]=mode[2:]
    return tuple(frontier(offers))


def compare_dyadic43(n):
    _,before,_=compare_through43_coded(n)
    best=before
    choice=None
    for b in (21,23,25,27):
        words,tail=divmod(n,b)
        q=words.bit_length()-1
        if not 40<=q<=43 or q-b>20:
            continue
        if (words>>21).bit_count()!=2 or words.bit_count()>7:
            continue
        candidate,mode=dyadic_partition(b,words,tail,q,before,dyadic43_modes)
        if candidate<best and candidate[0]<before[0]:
            best,choice=candidate,(b,tail,mode)
    return before,best,choice



def through43_dyadic_replay():
    print('through43 dyadic physical recoveries fields tails states',
          *verify(True,21,True),flush=True)
    wins=[0,0,0]
    for b,q,gap in ((21,40,2),(23,41,2),(25,42,1)):
        n=(b<<q)+(b<<(q-gap))+(b<<19)+13
        before,after,plan=compare_dyadic43(n)
        assert all(x<=y for x,y in zip(after,before,strict=True)) and after[2]<=n
        for i in range(3):
            wins[i]+=after[i]<before[i]
        print('through43 dyadic complete price',n,before,after,plan,flush=True)
    print('through43 dyadic sample and strict T/C/R',3,*wins,flush=True)


def target_span_geometry(q,b,z=511,d=10,t=11):
    from compact_exact_state_replay import greedy_columns

    C=greedy_columns(q,d,False)
    h=b+t
    low=core.ordered_columns(C[:h],d)
    high=C[h:]
    selectors=tuple(u for u in range(1,1<<d) if (u&z).bit_count()&1)
    count=len(selectors)
    allowed=tuple(sum(1<<i for i,u in enumerate(selectors)
                      if not ((u&c).bit_count()&1))
                  for c in (*low,*high))
    zeroes=tuple(sum((not ((u&c).bit_count()&1))<<i for i,c in enumerate(low))
                 for u in selectors)
    split=max(0,h-20)

    @lru_cache(maxsize=1024)
    def slab(index):
        allowed=zeroes[index]>>split
        bits=1
        while allowed:
            bit=allowed&-allowed
            bits|=bits<<bit
            allowed^=bit
        return bits

    def local(A,j):
        n=A.bit_count()
        if not n:
            return 0
        if j==h:
            return 1
        if n>=8:
            if j==split:
                bitmap=0
                while A:
                    bit=A&-A
                    A^=bit
                    bitmap|=slab(bit.bit_length()-1)
                return bitmap.bit_count()
            return visit(A,j)
        free=[]
        while A:
            bit=A&-A
            A^=bit
            free.append(zeroes[bit.bit_length()-1]>>j)
        size=sum(1<<a.bit_count() for a in free)
        for i,a in enumerate(free):
            for b in free[i+1:]:
                size-=1<<(a&b).bit_count()
        if n==4:
            size+=3<<(free[0]&free[1]&free[2]&free[3]).bit_count()
        return size
    @lru_cache(maxsize=1_800_000)
    def visit(A,j):
        reduced=A&allowed[j]
        skip=local(A,j+1)
        return skip+(skip if reduced==A else local(reduced,j+1))
    masks=[(1<<count)-1]
    for a in allowed[h:]:
        masks.extend([A&a for A in masks])
    out=Counter((1<<h)-local(A,0) for A in masks)
    visit.cache_clear()
    slab.cache_clear()
    return out


@lru_cache(maxsize=2)
def fixed_rank_head(b,q,d,z,t=11,counts=None,tight=False):
    h=b+t
    if counts is None:
        H=target_span_geometry(q,b,z,d,t)
        E=core.exact_raw_count(q,d)
    else:
        assert h==q
        E,F=counts
        H=Counter({(1<<q)-F:1})
    _,_,headers,R=prefix_prices(b,h,1<<(q-h),H,tight)
    K=1<<(q-d)
    debit=sum(cost*copies for cost,copies in headers.items())
    common=b*(E+K)
    F=(1<<q)-sum(count*copies for count,copies in H.items())
    return (common+debit,common+frame_count(b,K)+2*q,R),(d,z,t,E,F,len(H),debit)


def rank_ten_head(b,q):
    return fixed_rank_head(b,q,10,511)


def compare_through45(n):
    _,before,_=compare_dyadic43(n)
    for b,q in ((26,44),(27,45)):
        tail=n-(b<<q)
        if not 0<=tail<=1<<18:
            continue
        (T,C,R),(d,z,t,*counts)=rank_ten_head(b,q)
        candidate=(T+tail,C+tail,R)
        if candidate[0]<before[0] and all(x<=y for x,y in zip(candidate,before,strict=True)):
            return before,candidate,(b,q,d,z,t,tail,*counts)
    return before,before,None


def through45_replay():
    print('through45 addressed rank-ten fields',*through43_physical(13,10),flush=True)
    wins=[0,0,0]
    for b,q,tail in ((26,44,13),(27,45,29)):
        n=(b<<q)+tail
        before,after,plan=compare_through45(n)
        assert after[2]<=n and all(x<=y for x,y in zip(after,before,strict=True))
        for j in range(3):
            wins[j]+=after[j]<before[j]
        print('through45 complete price',n,before,after,plan,flush=True)
    print('through45 sample and strict T/C/R',2,*wins,flush=True)


def compare_through45_coded(n):
    _,before,_=compare_through45(n)
    best,choice=before,None
    for b,q in ((26,44),(27,45)):
        tail=n-(b<<q)
        if not (1<<18)<tail<(max(SUFFIX_WIDTHS)<<(STOP+1)):
            continue
        bill,meta=rank_ten_head(b,q)
        caps=tuple(x-y for x,y in zip(before,bill,strict=True))
        if min(caps)<0:
            continue
        for width in SUFFIX_WIDTHS:
            for costs,layout in suffix_prices(tail,width,caps):
                candidate=tuple(x+y for x,y in zip(bill,costs,strict=True))
                if (candidate<best and candidate[0]<before[0]
                        and all(x<=y for x,y in zip(candidate,before,strict=True))):
                    best,choice=candidate,((b,q,*meta),tail,width,layout)
    return before,best,choice


def through45_coded_replay():
    print('through45 coded physical fields tails states',*verify(True,26),flush=True)
    wins=[0,0,0]
    for b,q,k in ((26,44,20),(27,45,22)):
        n=(b<<q)+(1<<k)
        before,after,plan=compare_through45_coded(n)
        assert all(x<=y for x,y in zip(after,before,strict=True)) and after[2]<=n
        for i in range(3):
            wins[i]+=after[i]<before[i]
        print('through45 coded complete price',n,before,after,plan,flush=True)
    print('through45 coded sample and strict T/C/R',2,*wins,flush=True)


def through45_cube_modes(b,q):
    if q<=43:
        return dyadic43_modes(b,q)
    fields=b<<q
    offers={(fields,fields,0):None}
    if (b,q) in ((26,44),(27,45)):
        (T,C,R),meta=rank_ten_head(b,q)
        offers[T,C-2*q,R]=meta
    return tuple(frontier(offers))


def compare_dyadic45(n):
    _,before,_=compare_through45_coded(n)
    best,choice=before,None
    for b,q in ((26,44),(27,45)):
        words,tail=divmod(n,b)
        if words.bit_length()-1!=q or (words>>21).bit_count()!=2 or words.bit_count()>7:
            continue
        after,mode=dyadic_partition(b,words,tail,q,before,through45_cube_modes)
        if after<best and after[0]<before[0]:
            best,choice=after,(b,tail,mode)
    return before,best,choice


def through45_dyadic_replay():
    print('through45 dyadic physical fields tails states',*verify(True,26,True),flush=True)
    wins=[0,0,0]
    for b,q in ((26,44),(27,45)):
        n=(b<<q)+(b<<(q-2))+(b<<19)+13
        before,after,plan=compare_dyadic45(n)
        assert after[2]<=n and all(x<=y for x,y in zip(after,before,strict=True))
        for i in range(3):
            wins[i]+=after[i]<before[i]
        print('through45 dyadic complete price',n,before,after,plan,flush=True)
    print('through45 dyadic sample and strict T/C/R',2,*wins,flush=True)


def compare_rank_ten_pairs(n,before,pairs):
    for b,q in pairs:
        tail=n-(b<<q)
        if not 0<=tail<=1<<18:
            continue
        (T,C,R),meta=rank_ten_head(b,q)
        offer=T+tail,C+tail,R
        if offer[0]<before[0] and all(x<=y for x,y in zip(offer,before,strict=True)):
            return before,offer,(b,q,tail,*meta)
    return before,before,None


def compare_through47(n):
    _,before,_=compare_dyadic45(n)
    return compare_rank_ten_pairs(n,before,((28,46),(29,47)))


def compare_through49(n):
    _,before,_=compare_through47(n)
    return compare_rank_ten_pairs(n,before,((30,48),(31,49)))


def through47_replay():
    print('through47 addressed rank-ten fields',*through43_physical(13,10),flush=True)
    for b,q,tail in ((28,46,13),(29,47,29)):
        n=(b<<q)+tail
        before,after,plan=compare_through47(n)
        assert plan is not None and after[2]<=n
        assert all(x<y for x,y in zip(after,before,strict=True))
        print('through47 complete price',n,before,after,plan,flush=True)
    print('through47 sample and strict T/C/R 2 2 2 2',flush=True)


def through49_replay():
    print('through49 addressed rank-ten fields',*through43_physical(13,10),flush=True)
    for b,q,tail in ((30,48,13),(31,49,29)):
        n=(b<<q)+tail
        before,after,plan=compare_through49(n)
        assert plan is not None and after[2]<=n
        assert all(x<y for x,y in zip(after,before,strict=True))
        print('through49 complete price',n,before,after,plan,flush=True)
    print('through49 sample and strict T/C/R 2 2 2 2',flush=True)


RANK_ELEVEN=((31,49),(32,50),(33,51),(34,52),(35,53),(36,54))


def compare_rank_eleven(n):
    _,before,_=compare_through49(n)
    for b,q in RANK_ELEVEN:
        tail=n-(b<<q)
        if not 0<=tail<=1<<18:
            continue
        (T,C,R),meta=fixed_rank_head(b,q,11,1023)
        after=T+tail,C+tail,R
        if after[0]<before[0] and all(x<=y for x,y in zip(after,before,strict=True)):
            return before,after,(b,q,tail,*meta)
    return before,before,None


def rank_eleven_replay(shapes=RANK_ELEVEN):
    print('rank11 addressed fields',*through43_physical(14,11),flush=True)
    for b,q in shapes:
        n=(b<<q)+(29 if q%2 else 13)
        before,after,plan=compare_rank_eleven(n)
        assert plan and after[2]<=n and all(x<y for x,y in zip(after,before,strict=True))
        print('rank11 complete quote',n,before,after,plan,flush=True)
    print('rank11 samples and strict T/C/R',*([len(shapes)]*4),flush=True)


def compare_rank_eleven_53_tall(n):
    _,before,choice=compare_rank_eleven(n)
    if choice is None or choice[1]!=53:
        return before,before,None
    b,q,tail,*_=choice
    (T,C,R),meta=fixed_rank_head(b,q,11,779,13)
    after=T+tail,C+tail,R
    if after[0]<before[0] and all(x<=y for x,y in zip(after,before,strict=True)):
        return before,after,(b,q,tail,*meta)
    return before,before,None


def rank_eleven_53_tall_replay():
    print('q53 tall rank11 addressed',*through43_physical(14,11),flush=True)
    n=(35<<53)+29
    before,after,plan=compare_rank_eleven_53_tall(n)
    assert plan and after[0]<before[0] and after[1]==before[1] and after[2]<before[2]<=n
    print('q53 tall rank11 complete price',n,before,after,plan,flush=True)
    print('q53 tall rank11 strict T/equal C/strict R 1 1 1 1',flush=True)


def compare_rank_twelve(n,dimension):
    prior=(compare_rank_eleven_53_tall(n) if dimension==53
           else compare_rank_eleven(n))
    _,before,choice=prior
    if dimension in (55,56,57,58):
        b,q=dimension-18,dimension
        tail=n-(b<<q)
        if not 0<=tail<=1<<18:
            return before,before,None
    else:
        if choice is None or choice[1]!=dimension:
            return before,before,None
        b,q,tail,*_=choice
    z={56:2268,57:3098,58:79}.get(q,2047)
    (T,C,R),meta=fixed_rank_head(b,q,12,z,q-b if q>=57 else 11)
    after=T+tail,C+tail,R
    if after[0]<before[0] and all(x<=y for x,y in zip(after,before,strict=True)):
        return before,after,(b,q,tail,*meta)
    return before,before,None


class BoundedCount:
    limits=()

    def __init__(self,terms,value=0):
        self.terms,self.value=terms,value

    def __add__(self,other):
        if isinstance(other,int):
            return BoundedCount(self.terms,self.value+other)
        terms=tuple(a+b for a,b in zip(self.terms,other.terms,strict=True))
        return BoundedCount(terms,self.value+other.value)

    __radd__=__add__

    def __mul__(self,m):
        return BoundedCount(tuple(m*c for c in self.terms),m*self.value)

    __rmul__=__mul__

    def __sub__(self,other):
        return self+(-1)*other

    def __rsub__(self,other):
        return other+(-1)*self

    def endpoints(self):
        lo=hi=self.value
        for c,(a,b) in zip(self.terms,self.limits,strict=True):
            lo+=min(c*a,c*b)
            hi+=max(c*a,c*b)
        return lo,hi

    def __eq__(self,other):
        lo,hi=(self-other).endpoints()
        assert lo==hi==0 or lo>0 or hi<0
        return lo==hi==0

    def __lt__(self,other):
        lo,hi=(self-other).endpoints()
        assert hi<0 or lo>=0
        return hi<0

    def __le__(self,other):
        lo,hi=(self-other).endpoints()
        assert hi<=0 or lo>0
        return hi<=0

    def __gt__(self,other):
        return not self<=other

    def __ge__(self,other):
        return not self<other


def bounded_predecessor_counts(dimension=56):
    original=core.exact_raw_count
    limits={(54,13):(12838246454172,13041811041200),
            (54,14):(27551089520932,29634892571884),
            (55,14):(41287193746502,44120497747818),
            (56,13):(28105566867786,28431501251520),
            (56,14):(61683613595696,65517807501656),
            (57,13):(41792100434558,41844829272534),
            (57,14):(91917082944560,97080143379180)}
    keys={56:((54,13),(54,14)),57:((54,14),(55,14)),
          58:((54,14),(55,14),(56,13),(56,14)),
          59:((54,14),(55,14),(56,13),(56,14),(57,13),(57,14))}[dimension]
    BoundedCount.limits=tuple(limits[k] for k in keys)

    def count(q,d):
        k=(q,d)
        if k in keys:
            return BoundedCount(tuple(int(k==other) for other in keys))
        return original(q,d)
    core.exact_raw_count=count


def compare_q56_fullheight(n):
    _,before,plan=compare_rank_twelve(n,56)
    if plan is None:
        return before,before,None
    b,q,tail,d,z,_,E,F,*_=plan
    (T,C,R),meta=fixed_rank_head(b,q,d,z,q-b,(E,F))
    offer=(T+tail,C+tail,R)
    if offer[0]<before[0] and all(x<=y for x,y in zip(offer,before,strict=True)):
        return before,offer,(b,q,tail,*meta)
    return before,before,None


def rank_twelve_input(q):
    return ((q-18)<<q)+(17 if q in (56,58) else 29 if q%2 else 13)


def rank_twelve_replay(q):
    print(f'q{q} rank12 addressed',*through43_physical(15,12),flush=True)
    n=rank_twelve_input(q)
    before,after,plan=compare_rank_twelve(n,q)
    assert all(type(v) is int for v in before)
    assert plan and after[2]<=n and all(x<y for x,y in zip(after,before,strict=True))
    print(f'q{q} rank12 complete price',n,before,after,plan,flush=True)
    print(f'q{q} rank12 strict T/C/R 1 1 1 1',flush=True)


def compare_rank_twelve_q54_tall(n,dimension=54,t=13):
    assert t==13 or dimension==55 and t in (15,18)
    if t==13:
        prior=compare_rank_twelve(n,dimension)
    else:
        prior=compare_rank_twelve_q54_tall(n,55,13 if t==15 else 15)
    _,before,choice=prior
    if choice is None:
        return before,before,None
    b,q,tail,d,_,_,E,F,*_=choice
    counts=(E,F) if t==18 else None
    (T,C,R),meta=fixed_rank_head(b,q,d,3080 if q==54 else 2047,t,counts)
    after=T+tail,C+tail,R
    if after[0]<before[0] and all(x<=y for x,y in zip(after,before,strict=True)):
        return before,after,(b,q,tail,*meta)
    return before,before,None


def rank_twelve_q54_tall_replay(q=54,t=13):
    height={13:'tall',15:'taller',18:'full height'}[t]
    label=f'q{q} {height} rank12'
    print(label+' addressed',*through43_physical(15,12),flush=True)
    n=((q-18)<<q)+(17 if q==56 else 29 if q%2 else 13)
    before,after,plan=(compare_q56_fullheight(n) if q==56
                       else compare_rank_twelve_q54_tall(n,q,t))
    assert plan and after[0]<before[0] and after[1]==before[1] and after[2]<before[2]<=n
    print(label+' complete price',n,before,after,plan,flush=True)
    print(label+' strict T/equal C/strict R 1 1 1 1',flush=True)


def compare_rank_twelve_q55_syndrome(n):
    _,before,choice=compare_rank_twelve_q54_tall(n,55,18)
    if choice is None:
        return before,before,None
    b,q,tail,d,_,t,E,*_=choice
    z=596
    H=target_span_geometry(q,b,z,d,13)
    F=(1<<q)-sum(length*copies for length,copies in H.items())
    (T,C,R),meta=fixed_rank_head(b,q,d,z,t,(E,F))
    after=T+tail,C+tail,R
    if after[0]<before[0] and all(x<=y for x,y in zip(after,before,strict=True)):
        return before,after,(b,q,tail,*meta)
    return before,before,None


def rank_twelve_q55_syndrome_replay():
    print('q55 full height alternate syndrome addressed',*through43_physical(15,12),flush=True)
    n=(37<<55)+29
    before,after,plan=compare_rank_twelve_q55_syndrome(n)
    assert plan and after[0]<before[0] and after[1]==before[1] and after[2]<before[2]<=n
    print('q55 full height alternate syndrome complete price',n,before,after,plan,flush=True)
    print('q55 full height alternate syndrome strict T/equal C/strict R 1 1 1 1',flush=True)


def compare_q58_tight_prefix(n):
    _,before,plan=compare_rank_twelve(n,58)
    if plan is None:
        return before,before,None
    b,q,tail,d,z,t,E,F,*_=plan
    (T,C,R),meta=fixed_rank_head(b,q,d,z,t,(E,F),tight=True)
    offer=(T+tail,C+tail,R)
    if offer[0]<before[0] and all(x<=y for x,y in zip(offer,before,strict=True)):
        return before,offer,(b,q,tail,*meta)
    return before,before,None


def q58_tight_prefix_replay():
    print('q58 tight prefix physical',*tight_prefix_physical(),flush=True)
    print('q58 tight prefix addressed',*through43_physical(15,12,True),flush=True)
    n=rank_twelve_input(58)
    before,after,plan=compare_q58_tight_prefix(n)
    assert plan and after[0]<before[0] and after[1:]==before[1:]
    print('q58 tight prefix complete price',n,before,after,plan,flush=True)
    print('q58 tight prefix strict T/equal C,R 1 1 1',flush=True)


RANK_THIRTEEN=((39,58,6351),(41,59,3649))


def compare_rank_thirteen(n,tight=True):
    _,before,_=compare_q58_tight_prefix(n)
    d=13
    for b,q,z in RANK_THIRTEEN:
        tail=n-(b<<q)
        if not 0<=tail<=1<<18:
            continue
        E=core.exact_raw_count(q,d)
        H=target_span_geometry(q,b,z,d,q-b)
        ((L,copies),)=H.items()
        assert copies==1
        F=(1<<q)-L
        (T,C,R),meta=fixed_rank_head(b,q,d,z,q-b,(E,F),tight)
        offer=T+tail,C+tail,R
        if offer[0]<before[0] and all(x<=y for x,y in zip(offer,before,strict=True)):
            return before,offer,(b,q,tail,*meta)
    return before,before,None


def rank_thirteen_replay(tight=False):
    for b,q,z in RANK_THIRTEEN:
        print('rank13 addressed',q,*through43_physical(16,13,tight,z),flush=True)
        n=(b<<q)+29
        before,after,plan=compare_rank_thirteen(n,tight)
        assert all(type(x) is int for x in before)
        assert plan and all(a>c for a,c in zip(before,after,strict=True))
        if tight:
            before=compare_rank_thirteen(n,False)[1]
            assert after[0]<before[0] and after[1:]==before[1:]
        print('rank13 complete price',q,n,before,after,plan,flush=True)
    result='tight strict T/equal C,R 2 2 2' if tight else 'exact raw strict T/C/R 2 2 2 2'
    print('rank13',result,flush=True)


@lru_cache(maxsize=32)
def raw_pair_moments(q,d,r=()):
    from compact_exact_state_replay import greedy_columns

    cols=greedy_columns(q-len(r),d,False)+r
    zeros=tuple(sum((1-parity(a,c))<<j for j,c in enumerate(cols))
                for a in range(1,1<<d))
    single=Counter(z.bit_count() for z in zeros)
    pairs=[0]*(q+1)
    for i,z in enumerate(zeros,1):
        for j in range(i+1,1<<d):
            if j<(i^j):
                pairs[(z&zeros[j-1]).bit_count()]+=3
    return zeros,single,pairs


def paired_raw_cap(q,d,r=()):
    zeros,single,pairs=raw_pair_moments(q,d,r)
    S=tuple(accumulate(sorted(q-z.bit_count() for z in zeros),initial=0))
    cap=sum(comb(q,w) for w in range(d))
    for w in range(d,q+1):
        M=max(((1<<r)-1 for r in range(1,d+1)
               if S[(1<<r)-1]<=(q-w)<<(r-1)),default=0)
        if M:
            A=sum(n*comb(l,w) for l,n in single.items())
            B=sum(n*comb(l,w) for l,n in enumerate(pairs))
            cap+=min(comb(q,w),(M*A-2*B)//M)
    return cap


def q60_raw_floor(q,d):
    _,single,pairs=raw_pair_moments(q,d)
    total=sum(comb(q,w) for w in range(d))
    for w in range(d,q+1):
        A=sum(n*comb(l,w) for l,n in single.items())
        B=sum(n*comb(l,w) for l,n in enumerate(pairs))
        total+=max(0,A-(2*B+2)//3)
    return total


@lru_cache(maxsize=17)
def structural_window_floor(b,q):
    return min(((b<<(q-p))-5)*(q60_raw_floor(p,d)+(1<<(p-d)))
               for p in (range(q-7-((q,b)==(73,13) or q>=88 and q not in (99,104,105)),q-3) if q>=62 and b<=19 else range(q-6,q-1))
               for d in range(core.base_dimension(p)-1,core.base_dimension(p)+4))


def q60_predecessor_floor():
    return structural_window_floor(42,60)


def structural_capped_head(b,q,d,z,tail,L,M=None):
    reserve,debit=previous_limits(L,b,q-b)
    if M is None:
        M=paired_raw_cap(q,d)
    assert M<1<<q
    K=1<<(q-d)
    common=b*(M+K)+tail
    price=common+debit,common+frame_count(b,K)+2*q,b*L+reserve
    return price,(b,q,tail,d,z,M,L,reserve,debit)


def compare_rank_thirteen_q60(n):
    b,q,d,z=42,60,13,1419
    tail=n-(b<<q)
    if not 0<=tail<=1<<18:
        return compare_rank_thirteen(n)
    lower=q60_predecessor_floor()
    before=lower,lower,n
    zeros=raw_pair_moments(q,d)[0]
    length=(1<<q)-(1<<max(mask.bit_count() for a,mask in enumerate(zeros,1) if parity(a,z)))
    offer,meta=structural_capped_head(b,q,d,z,tail,length)
    if offer[0]<before[0] and all(x<=y for x,y in zip(offer,before,strict=True)):
        return before,offer,meta
    return compare_rank_thirteen(n)


def rank_thirteen_q60_replay():
    print('rank13 q60 addressed',*through43_physical(16,13,False,1419),flush=True)
    n=(42<<60)+29
    before,after,plan=compare_rank_thirteen_q60(n)
    assert all(type(value) is int for value in before)
    assert plan and all(old>new for old,new in zip(before,after,strict=True))
    print('rank13 q60 lower T/C and cap R',n,before,after,plan,flush=True)
    print('rank13 q60 strict T/C with n-state 1 1 1',flush=True)


def sized_omission_lower(q,d,z,r=()):
    zeros=tuple(s for a,s in enumerate(raw_pair_moments(q,d,r)[0],1) if parity(a,z))
    single=Counter(s.bit_count() for s in zeros)
    pairs=Counter((s&t).bit_count() for j,s in enumerate(zeros) for t in zeros[:j])
    total=0
    for w in range(q+1):
        A=sum(n*comb(l,w) for l,n in single.items())
        B=sum(n*comb(l,w) for l,n in pairs.items())
        total+=max([0]+[((a+c-1)*A-2*B+a*c-1)//(a*c)
                       for a in (1<<j for j in range(max(0,d-w-1),d))
                       for c in (a,2*a)])
    return total


STRUCTURAL_HEADS=((42,60,13,1419),(43,61,13,7252),(44,62,13,5730),
                  (45,63,13,7843),(46,64,14,14861),(47,65,14,5849),
                  (48,66,14,8942),(49,67,14,14706),
                  (50,68,14,6491),(51,69,15,21751),
                  (52,70,15,18073),(53,71,15,4973),
                  (54,72,15,24455),
                  (55,73,16,4150),
                  (56,74,16,42308),
                  (57,75,16,13592),
                  (58,76,16,19122))


def zero_incidences(p,d,k,z=0):
    from compact_exact_state_replay import greedy_columns

    cols=greedy_columns(p,d,False)
    zeros=[sum((1-parity(a,c))<<j for j,c in enumerate(cols))
           for a in range(1,1<<min(d,k)) if not z or parity(a,z)]
    A=sum(1<<mask.bit_count() for mask in zeros)
    B=sum(1<<(a&b).bit_count() for a,b in combinations(zeros,2))
    return A,B


def aggregate_crop(q):
    b,d,z=q-18,26,({128:50516991,129:39316754}[q])
    floors=[]
    for p in range(q-6,q-1):
        base=core.base_dimension(p)
        for r in range(base-1,base+4):
            k=25
            if (p==123 and r==27) or (p in (124,125) and r in (27,28)):
                k=26
            if p==126:
                k=27 if r==27 else 26
            if p==127:
                k=27 if r>=27 else r
            A,B=zero_incidences(p,r,k)
            floors.append(((b<<(q-p))-5)*(max(0,A-(2*B+2)//3)+(1<<(p-r))))
    M,_=zero_incidences(q,d,d)
    J,K=zero_incidences(q,d,d,z)
    return b,q,d,z,min(floors),M,(1<<q)-max(0,J-K)


MEDIUM_BINS={
    65536:(8, 13, 3, 6),
    98304:(6, 14, 4, 12),
    114688:(7, 14, 4, 12),
    131072:(8, 14, 4, 12),
    262144:(8, 15, 4, 1),
    524288:(8, 16, 4, 2),
    917504:(14, 16, 4, 2),
    983040:(15, 16, 4, 1),
    1048576:(8, 17, 4, 4),
    1179648:(9, 17, 4, 4),
    1310720:(10, 17, 4, 4),
    1441792:(11, 17, 4, 4),
    1572864:(12, 17, 4, 4),
    1835008:(7, 18, 5, 9),
    2097152:(8, 18, 5, 9),
    2359296:(9, 18, 5, 9),
    2621440:(10, 18, 5, 9),
    2883584:(11, 18, 5, 9),
    3145728:(12, 18, 5, 9),
    3932160:(15, 18, 5, 9),
    4194304:(8, 19, 5, 17),
    5242880:(10, 19, 5, 17),
    5767168:(11, 19, 5, 17),
    8388608:(8, 20, 5, 30),
    9437184:(9, 20, 5, 30),
    10485760:(10, 20, 5, 30),
    12582912:(12, 20, 5, 30),
}
MEDIUM_COLUMNS={
    983040:(4, 10, 8, 9, 13, 11, 2, 7, 9, 15, 8, 6, 12, 14, 5, 3),
}

def medium_columns(n,q,d):
    from compact_exact_state_replay import greedy_columns
    return MEDIUM_COLUMNS[n] if n in MEDIUM_COLUMNS else greedy_columns(q,d,False)


def medium_geometry(n,b,q,d,z):
    from compact_joint_generator_replay import generate
    assert n==b<<q and 0<z<1<<d
    return generate(medium_columns(n,q,d),d,z)


def medium_prior_floor(n, old):
    import all_compact_ranks_replay as all_ranks
    import compact_coordinate_order_replay as ordered
    import compact_exact_state_replay as early
    import compact_long_ranks_replay as longer
    import wide_exact_state_replay as wide

    for branch in (longer,ordered,all_ranks,wide,early):
        _,quote,plan=branch.compare(n)
        if plan is not None:
            if quote!=old:
                return 0
            break
    else:
        return 0
    b,parts=plan[0],plan[-1]
    floor=n%b
    overlaps=[0]*(1<<b)
    for q,mode in parts:
        N=1<<q
        if mode is None:
            floor+=b*N
            continue
        build=ordered.permuted_code if len(mode)==3 else early.code
        _,rows,raw,z,omitted=build(q,*mode)
        h=min(b,q)
        S=1<<h
        hits={u>>h for u in range(N)
              if all(parity(u,w)==parity(j,z) for j,w in enumerate(rows[1:],1))}
        missing=Counter(u>>h for u in omitted)
        floor+=b*(len(raw)+N//S+N//len(rows))
        floor+=sum(h if not missing[g] else (S-missing[g]).bit_length() for g in hits)
        projected=Counter(u&(S-1) for u in raw)
        for x in range(1<<b):
            overlaps[x]+=projected[x&(S-1)]
    return floor-b*min(overlaps)


def medium_rare_header(b,q,d,z,geometry):
    columns,rows,_,_,omitted=geometry
    L=(1<<q)-len(omitted)
    cap=L>>b
    if not cap:
        return 0,0,0,0
    selected=layout(L,b,q-b,True)
    best=(0,0,0,0)
    for a,w in enumerate(rows[1:],1):
        for pinned in (w,*(w^(1<<j) for j in range(q) if w>>j&1)):
            if parity(w,pinned)==parity(a,z):
                continue
            if len(span(c for j,c in enumerate(columns) if pinned>>j&1))!=1<<d:
                continue
            c=min(cap,1<<(q-w.bit_count()))
            while 3**c.bit_count()+1>=1+(1<<b):
                c&=c-1
            if not c:
                continue
            if selected is None:
                debit=b+cap.bit_length()+(comb(L,c)-1).bit_length()
            else:
                _,reserve,last,_=selected
                debit=last if c==cap else reserve+b*c
            best=max(best,(debit,c,w,pinned))
    return best


def compare_rank_thirteen_sized(n):
    extra_q=min(104,max(27,(n//(18 if n>=18<<99 else 9)).bit_length()-1))
    widths=range(16 if extra_q>=81 and extra_q!=83 else 15 if extra_q>=76 else 14 if extra_q in (68,71,72,74,75) else 13 if extra_q in (63,66,67,69,70,73) else 12 if extra_q>=62 else 9,17) if extra_q>=28 else (9,11,13,14,15,16)
    if extra_q>=95:widths=(17+(extra_q>=99)+(extra_q>=104),)
    if n%(1<<extra_q)==0 and n>>extra_q in widths:
        from compact_combinadic_replay import grouped_whole_offer

        if extra_q>=62:
            f=structural_window_floor(n>>extra_q,extra_q)
            old=f,f,n
        else:
            _,old,_=compare_rank_thirteen_q60(n)
        offer=grouped_whole_offer(n,extra_q,old)
        if offer is not None:
            return offer
    if n in (15<<25,16<<25,10<<26,12<<26,8<<27,10<<27,12<<27):
        from compact_combinadic_replay import wider_rank_six_offer

        _,old,_=compare_rank_thirteen_q60(n)
        offer=wider_rank_six_offer(n,old)
        if offer is not None:
            return offer
    if n in (8<<25,10<<25,12<<25):
        from compact_combinadic_replay import q25_group_offer

        _,old,_=compare_rank_thirteen_q60(n)
        offer=q25_group_offer(n,old)
        if offer is not None:
            return offer
    if n in (8<<21,9<<21,10<<21,8<<22,9<<22,10<<22,8<<23,9<<23,10<<23,11<<23,12<<23,8<<24,9<<24,10<<24,11<<24,12<<24):
        from compact_combinadic_replay import medium_colex_offer,refined_group_offer

        _,old,_=compare_rank_thirteen_q60(n)
        offer=medium_colex_offer(n,old)
        if n>=8<<23:
            refined=refined_group_offer(n,old,offer)
            if refined is not None:
                return refined
        if offer is not None:
            return offer
    if n in MEDIUM_BINS:
        b,q,d,z=MEDIUM_BINS[n]
        _,old,_=compare_rank_thirteen_q60(n)
        floor=medium_prior_floor(n,old)
        geometry=medium_geometry(n,b,q,d,z)
        _,_,raw,_,omitted=geometry
        price,meta=fixed_rank_head(b,q,d,z,q-b,(len(raw),len(omitted)),True)
        right=n if n in (917504,12582912) else old[2]
        if price[0]<floor<=old[0] and price[1]<=old[1] and price[2]<=right:
            grouped=medium_group_offer(n,b,q,d,z,geometry,price)
            if grouped is not None:
                return grouped
            return (floor,old[1],old[2]),price,(b,q,0,*meta)
    for q in (128,129):
        tail=n-((q-18)<<q)
        if 0<=tail<=1<<18:
            b,q,d,z,f,M,L=aggregate_crop(q)
            before=f,f,n
            offer,meta=structural_capped_head(b,q,d,z,tail,L,M)
            if offer[0]<f and offer[1]<=f and offer[2]<=n:
                if q==129:
                    rank,syndrome=27,103202069
                    raw,_=zero_incidences(q,rank,rank)
                    J,K=zero_incidences(q,rank,rank,syndrome)
                    retained=(1<<q)-max(0,J-K)
                    child,child_meta=structural_capped_head(b,q,rank,syndrome,tail,retained,raw)
                    if child[0]<offer[0] and child[1]<=offer[1] and child[2]<=offer[2]:
                        return offer,child,child_meta
                return before,offer,meta
    for b,q,d,z in STRUCTURAL_HEADS:
        tail=n-(b<<q)
        if not 0<=tail<=1<<18:
            continue
        if q==60:
            prior=compare_rank_thirteen_q60(n)
        else:
            f=structural_window_floor(b,q)
            prior=(f,f,n),(f,f,n),None
        before=prior[1]
        L=(1<<q)-sized_omission_lower(q,d,z)
        offer,meta=structural_capped_head(b,q,d,z,tail,L)
        if offer[0]<before[0] and all(x<=y for x,y in zip(offer,before,strict=True)):
            return before,offer,meta
        if q==60:
            return prior
    return compare_rank_thirteen_q60(n)


def rank_thirteen_sized_structural_replay(dimensions=(60,61)):
    for b,q,d,z in STRUCTURAL_HEADS:
        if q not in dimensions:
            continue
        print('rank13 sized structure addressed',q,*through43_physical(d+(2 if q>=71 else 3),d,False,z),flush=True)
        n=(b<<q)+29
        before,after,plan=compare_rank_thirteen_sized(n)
        assert plan and after[0]<before[0] and after[1]<=before[1] and after[2]<before[2]
        print('rank13 sized structural price',q,n,before,after,plan,flush=True)
    print('rank13 sized structure strict T/R under C',*[len(dimensions)]*3,flush=True)


if __name__=='__main__':
    checks={
        '--rank-thirteen-60-certified': rank_thirteen_q60_replay,
        '--rank-twelve-q55-syndrome-only': rank_twelve_q55_syndrome_replay,
        '--rank-twelve-q55-fullheight-only': partial(rank_twelve_q54_tall_replay,55,18),
        '--rank-twelve-q55-taller-only': partial(rank_twelve_q54_tall_replay,55,15),
        '--rank-twelve-q55-tall-only': partial(rank_twelve_q54_tall_replay,55),
        '--rank-twelve-55-only': partial(rank_twelve_replay,55),
        '--rank-twelve-q54-tall-only': rank_twelve_q54_tall_replay,
        '--rank-eleven-54-only': partial(rank_eleven_replay,((36,54),)),
        '--rank-twelve-54-only': partial(rank_twelve_replay,54),
        '--rank-twelve-53-only': partial(rank_twelve_replay,53),
        '--rank-eleven-53-tall-only': rank_eleven_53_tall_replay,
        '--rank-eleven-53-only': partial(rank_eleven_replay,((35,53),)),
        '--rank-eleven-52-only': partial(rank_eleven_replay,((34,52),)),
        '--rank-eleven-51-only': partial(rank_eleven_replay,((33,51),)),
        '--rank-eleven-only': rank_eleven_replay,
        '--through49-only': through49_replay,
        '--through47-only': through47_replay,
        '--through45-dyadic-only': through45_dyadic_replay,
        '--through45-coded-only': through45_coded_replay,
        '--through45-only': through45_replay,
        '--through43-dyadic-only': through43_dyadic_replay,
        '--through43-coded-only': through43_coded_replay,
        '--through43-only': through43_replay,
        '--through39-taller-only': through39_taller_replay,
        '--through39-two-widths-coded-only': two_through39_coded_replay,
        '--through39-two-widths-only': two_through39_replay,
        '--through39-dyadic-only': dyadic39_replay,
        '--through39-coded-only': through39_coded_replay,
        '--through39-only': through39_replay,
        '--width-gaps-only': widths_replay,
        '--taller-only': taller_replay,
        '--prefix-only': prefix_replay,
    }
    if len(sys.argv)==2 and sys.argv[1] in checks:
        checks[sys.argv[1]]()
        sys.exit(0)
    for _,q,_,_ in STRUCTURAL_HEADS[1:]:
        if sys.argv[1:]==[f'--rank-thirteen-{q}-sized-structural']:
            rank_thirteen_sized_structural_replay((60,61) if q==61 else (q,))
            sys.exit(0)
    if sys.argv[1:]==['--rank-thirteen-tight-prefix-only']:
        bounded_predecessor_counts(59)
        rank_thirteen_replay(True)
        sys.exit(0)
    if sys.argv[1:]==['--rank-thirteen-exact-raw-only']:
        bounded_predecessor_counts(59)
        rank_thirteen_replay()
        sys.exit(0)
    if sys.argv[1:]==['--rank-twelve-q58-tight-prefix-only']:
        bounded_predecessor_counts(58)
        q58_tight_prefix_replay()
        sys.exit(0)
    if sys.argv[1:]==['--rank-twelve-q56-fullheight-only']:
        bounded_predecessor_counts()
        rank_twelve_q54_tall_replay(56,18)
        sys.exit(0)
    for q in (56,57,58):
        if sys.argv[1:]==[f'--rank-twelve-{q}-only']:
            bounded_predecessor_counts(q)
            rank_twelve_replay(q)
            sys.exit(0)
        if sys.argv[1:]==[f'--rank{q}-predecessor-only']:
            bounded_predecessor_counts(q)
            n=rank_twelve_input(q)
            _,before,_=compare_rank_eleven(n)
            assert all(type(v) is int for v in before)
            print(f'q{q} exact predecessor',n,before,flush=True)
            sys.exit(0)
    if sys.argv[1:2]==['--raw-count-only']:
        if len(sys.argv)==2:
            trials=sorted(core.RAW_REPLAY_REFERENCE)
        else:
            args=list(map(int,sys.argv[2:]))
            trials=list(zip(args[::2],args[1::2],strict=True))
        for q,d in trials:
            answer=core.compressed_raw_count(q,d)
            assert answer==core.RAW_REPLAY_REFERENCE[q,d]
            print('compressed preceding raw count',q,d,answer,flush=True)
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
