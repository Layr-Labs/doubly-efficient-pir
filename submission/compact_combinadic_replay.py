from collections import Counter
from functools import lru_cache, partial
from math import comb, factorial
from random import Random

import replay as old
from all_compact_ranks_replay import WIDTHS
from compact_coordinate_order_replay import options, permuted_code
from compact_exact_state_replay import code, frame_count, span, verify_physical
from compact_multi_occurrence_replay import choices, compare as incumbent, fields, read_value
from compact_rank_frontier_replay import width_offer
from compact_single_occurrence_replay import encode_bins, make_bin as make_short_bin

def metadata(b,q,F,t):
    h=b+t
    size=1<<h
    limit=1<<b
    groups=1<<(q-h)
    removed=Counter(f>>h for f in F)
    counts=Counter(size-n for n in removed.values())
    counts[size]+=groups-len(removed)
    sizes=Counter()
    state=b*((1<<q)-len(F))
    for s,nb in counts.items():
        if not s:
            continue
        if s<limit:
            label=s.bit_length()
            state+=label*nb
            sizes[label]+=nb
        else:
            cmax=s//limit-int(s==size)
            k=cmax.bit_length()
            widths=[(comb(s,c)-1).bit_length() for c in range(cmax+1)]
            state+=(b+k+max(w-b*c for c,w in enumerate(widths)))*nb
            sizes[b+k+max(widths)]+=nb
    return h,groups,sizes,state

@lru_cache(maxsize=256)
def improved(b,q):
    earlier=choices(b,q)
    if q<b+2 or q>20:
        return earlier
    return add_height_options(b,q,earlier,range(2,min(4,q-b)+1))

def add_height_options(b,q,earlier,heights):
    more=[]
    for cost,mode in options(b,q):
        if mode is None:
            continue
        d=mode[0]
        columns,_,E,_,F=code(q,*mode) if len(mode)==2 else permuted_code(q,*mode)
        for t in heights:
            h,G,sizes,R=metadata(b,q,F,t)
            K=1<<(q-d)
            A=len(span(columns[:h])).bit_length()-1
            J=K>>(h-A)
            extra=0
            for width,nb in sorted(sizes.items(),reverse=True):
                used=min(J,nb)
                extra+=used*width
                J-=used
            common=b*(len(E)+G+K)
            more.append(((common+extra,common+frame_count(b,K),R),(*mode,t,'colex')))
    return earlier+tuple(more)

def position_bits(length,count):
    return (comb(length,count)-1).bit_length()

def rank_subset(positions):
    return sum(comb(p,index) for index,p in enumerate(positions,1))

def unrank_subset(length,count,rank):
    assert 0<=rank<comb(length,count)
    positions=[0]*count
    for index in range(count,0,-1):
        lower,upper=index-1,length
        while upper-lower>1:
            middle=(upper+lower)//2
            if comb(middle,index)<=rank:
                lower=middle
            else:
                upper=middle
        positions[index-1]=lower
        length=lower
        rank-=comb(lower,index)
    assert rank==0
    return tuple(positions)

def make_bin(values,b,t):
    length=len(values)
    limit=1<<b
    if length<limit:
        return make_short_bin(values,b)
    _,cap,k=fields(length,b,t)
    counts=Counter(values)
    label=next(x for x in range(limit) if counts[x]<=cap)
    positions=tuple(i for i,value in enumerate(values) if label==value)
    count=len(positions)
    out=old.bits(label,b)+old.bits(count,k)
    out.extend(old.bits(rank_subset(positions),position_bits(length,count)))
    for value in values:
        if value!=label:
            out.extend(old.bits(value-int(value>label),b))
    peak=min(cap,(length+1)//(limit+1))
    state=b*length+b+k+position_bits(length,peak)-b*peak
    assert len(out)<=state
    out.extend([0]*(state-len(out)))
    return out

def read_header(array,start,length,b,t):
    if length<(1<<b):
        width=length.bit_length()
        return old.integer(array,start,width),(),start+width,width
    _,cap,k=fields(length,b,t)
    label=old.integer(array,start,b)
    count=old.integer(array,start+b,k)
    assert count<=cap
    width=position_bits(length,count)
    order=old.integer(array,start+b+k,width)
    return label,unrank_subset(length,count,order),start+b+k+width,b+k+width

def new_encoder(spectrum,b,h,F,state_factory=list):
    t=h-b
    return encode_bins(spectrum,b,h,F,pack=partial(make_bin,t=t),
                       parse=partial(read_header,t=t),decode_field=read_value,
                       state_factory=state_factory)

BALANCED_RARE={
    (21,8): (1,(995,1108,1470,1777,2364,2398,2614,2622,2874,3119,3540,3611,3806,3817,4087)),
    (21,9): (2,(1788,2008,2079,2495,3108,3374,3718)),
    (21,10): (2,(3572,3771,3949)),
    (22,8): (1,(491,508,1148,1292,1302,1922,2284,2301,2933,3036,3116,3354,3369,3760,4058)),
    (22,9): (2,(2028,2884,3092,3497,3550,3632,3642)),
    (22,10): (2,(2723,3829,3920)),
}

def medium_balanced_floor(n, b, q, old_quote):
    from compact_deep_long_replay import compare as deep_compare

    h=12
    t=h-b
    _,quote,mode=deep_compare(n)
    if quote!=old_quote or mode!=(b,((q,(5,True,t,'colex')),)):
        return 0
    N,S,B=1<<q,1<<h,1<<b
    columns,_,raw,z,omissions=code(q,5,True)
    base,rare=BALANCED_RARE[q,b]
    special=15
    value=base*(1+(1<<t)+len(rare))%(B+1)
    assert value not in (0,base)
    template=[base]*S
    for f in rare:
        template[f]=0
    template[special]=value
    inv=pow(S,-1,B+1)
    digits=tuple(v*inv%(B+1) for v in old.walsh(template,B+1))
    assert digits[0]==0 and all(v<B for v in digits)

    def image(part, offset):
        result=0
        for j,column in enumerate(part):
            if offset>>j&1:
                result^=column
        return result

    low_span=span(columns[:h])
    omitted=set(omissions)
    sizes=Counter(u>>h for u in omitted)
    groups=N>>h
    debits=0
    lost=0
    for g in range(groups):
        target=z^image(columns[h:],g)
        if target not in low_span:
            continue
        length=S-sizes[g]
        if length<B:
            debits+=length.bit_length()
            continue
        _,cap,width=fields(length,b,t)
        zeros=tuple(f for f in rare if ((g<<h)|f) not in omitted)
        has_special=((g<<h)|special) not in omitted
        counts={0:len(zeros),base:length-len(zeros)-has_special,value:int(has_special)}
        label=next(v for v in range(B) if counts.get(v,0)<=cap)
        debits+=b+width+position_bits(length,counts.get(label,0))
        zero_hits=sum(image(columns[:h],f)==target for f in zeros)
        special_hit=has_special and image(columns[:h],special)==target
        if label==0:
            lost+=zero_hits
        elif label==base:
            lost+=S//len(low_span)-zero_hits-special_hit
        elif label==value:
            lost+=special_hit
    projection=Counter(e&(S-1) for e in raw)
    overlap=min(projection[i] for i in range(S))
    return b*(len(raw)+groups+(N>>5)-overlap-lost)+debits

def check_subset_codes():
    from itertools import combinations

    checked=0
    for length in range(1,14):
        for count in range(length+1):
            ranks=set()
            for positions in combinations(range(length),count):
                rank=rank_subset(positions)
                assert unrank_subset(length,count,rank)==positions
                ranks.add(rank)
            assert len(ranks)==comb(length,count)
            checked+=len(ranks)
    rng=Random(41655)
    fields_checked=0
    for b in (6,8,10):
        limit=1<<b
        Q=limit+1
        for t in (2,3,4):
            copies=1<<t
            full=[j for j in range(limit) for _ in range(copies)]
            full[full.index(copies)]=0
            assert sum(full)%Q==0
            for vals in (full,[0]*len(full),[rng.randrange(Q) for _ in range(limit+11)]):
                state=make_bin(vals,b,t)
                h=read_header(state,0,len(vals),b,t)
                assert vals==[read_value(state,h,j,b)[0] for j in range(len(vals))]
                fields_checked+=len(vals)
    return checked,fields_checked

AFFINE_RARE={
    23:{
    8: (30,89283,435006),
    9: (30,214799,833778),
    10: (61,801481,1295670),
    11: (61,3045712,1148591),
    12: (63,1494828,6893779),
    },
    24:{
    8: (53,89281,435006),
    9: (54,732171,316404),
    10: (54,350923,1746230),
    },
}

def affine_colex_floor(n,b,q,incumbent,geometry):
    from compact_peak_bins_replay import compare as peak_compare

    _,quote,mode=peak_compare(n)
    chart=(6,'joint-23') if q==23 else (6,False)
    if quote!=incumbent or not mode or mode[0]!=b or len(mode[1])!=1:
        return 0
    dimension,_,selected=mode[1][0]
    if dimension!=q or selected!=(*chart,11,'colex'):
        return 0
    floor=rare_affine_floor(b,q,geometry,AFFINE_RARE[q][b])
    return floor if floor<=quote[0] else 0

def rare_affine_floor(b,q,geometry,witness,scale=2,unstriped=False,canonical=False):
    from compact_exact_state_replay import parity

    h=b+11
    S,B=1<<h,1<<b
    groups=1<<(q-h)
    columns,rows,raw,z,omitted=geometry
    tag,pinned,varying=witness
    check=rows[tag]&varying
    fixed=pinned&~varying
    eligible=(w for a,w in enumerate(rows[1:],1) if parity(a,z))
    if (not check or max(pinned,varying)>=S
        or parity(rows[tag],pinned)==parity(tag,z)
        or not all(fixed&w for w in eligible)
        or len(span(columns[:h]))!=len(rows)):
        return 0
    count=1<<(varying.bit_count()-1)
    extra=scale*(count+(1<<11))%(B+1)
    value=(scale+extra)%(B+1)
    inv=pow(S,-1,B+1)
    bad=any(inv*(sign*scale*count+extra)%(B+1)==B for sign in (-1,0,1))
    if rows[tag]>>h:
        bad|=any(inv*sign*scale*count%(B+1)==B for sign in (-1,1))
    if value in (0,scale) or (scale*(S-count)+extra)%(B+1) or bad:
        return 0
    removed=Counter(u>>h for u in omitted)
    from compact_balanced_bin_codec import layout

    debit=0
    for group in range(groups):
        length=S-removed[group]
        _,cap,width=fields(length,b,11)
        if count>cap:
            return 0
        packed=layout(length,b,11) if canonical else None
        if packed is None:
            debit+=b+width+position_bits(length,count)
        else:
            assert packed[0]==cap
            debit+=packed[2] if count==cap else packed[1]+b*count
    floor=b*(len(raw)+(0 if unstriped else groups)+(1<<q)//len(rows))+debit
    return floor

def medium_colex_offer(n,old_quote):
    from compact_joint_generator_replay import frozen_chart
    from compact_span_large_coded_replay import medium_geometry,medium_group_offer

    if n>=8<<23:
        q=24 if n>=8<<24 else 23
        b=n>>q
        if b not in AFFINE_RARE[q]:
            return None
        geometry=frozen_chart() if q==23 else code(q,6,False)
        floor=affine_colex_floor(n,b,q,old_quote,geometry)
        if floor:
            return medium_group_offer(n,b,q,6,geometry[3],geometry,old_quote,floor)
        return None
    q=22 if n>=8<<22 else 21
    b=n>>q
    floor=medium_balanced_floor(n,b,q,old_quote)
    if floor:
        geometry=code(q,5,True) if q==22 else medium_geometry(n,b,q,5,6)
        return medium_group_offer(n,b,q,5,geometry[3],geometry,old_quote,floor)

def compare(n):
    assert n>=65536
    _,prior,_=incumbent(n)
    best=prior
    selected=None
    for b in WIDTHS:
        offer=width_offer(n,b,prior,improved)
        if offer is not None and offer[0]<best:
            best,selected=offer[0],(b,offer[1])
    return prior,best,selected

if __name__=='__main__':
    print('compact combinadic rank checks and physical fields',*check_subset_codes())

REFINED_COLUMNS={
    8: (1, 2, 47, 38, 16, 32, 8, 7, 59, 42, 52, 13, 22, 35, 26, 44, 61, 11, 14, 50, 55, 19, 41, 56),
    9: (35, 2, 19, 8, 16, 37, 31, 11, 22, 28, 52, 50, 1, 62, 26, 49, 41, 13, 25, 42, 21, 4, 38, 56),
    10: (1, 2, 4, 38, 16, 32, 37, 55, 25, 42, 52, 13, 22, 35, 26, 44, 49, 11, 14, 19, 61, 21, 28, 56),
    11: (1, 2, 47, 38, 16, 32, 8, 7, 59, 42, 52, 13, 22, 35, 26, 44, 61, 11, 14, 50, 55, 19, 41, 56),
    12: (1, 2, 47, 38, 16, 32, 8, 7, 59, 42, 52, 13, 22, 35, 26, 44, 61, 11, 14, 50, 55, 19, 41, 56),
}

REFINED_LOW={
    (23, 8): (52, (0, 3, 6, 7, 10, 13, 18, 19)),
    (23, 9): (16, (0, 1, 2, 3, 4, 7, 8, 11, 12)),
    (23, 10): (59, (0, 1, 2, 3, 6, 7, 10, 11, 13, 16)),
    (23, 11): (16, (0, 1, 2, 3, 4, 7, 8, 11, 12, 14, 17)),
    (23, 12): (55, (0, 1, 2, 3, 6, 7, 10, 11, 13, 16, 17, 18)),
    (24, 8): (1, (0, 1, 2, 5, 11, 13, 15, 18)),
    (24, 9): (7, (0, 4, 5, 7, 8, 9, 10, 11, 12)),
    (24, 10): (55, (0, 3, 4, 5, 7, 9, 11, 12, 14, 15)),
    (24, 11): (32, (0, 2, 3, 5, 6, 7, 8, 10, 14, 16, 18)),
    (24, 12): (26, (0, 2, 3, 5, 6, 7, 8, 10, 14, 16, 18, 19)),
}

def refined_group_offer(n,prior,grouped):
    from compact_coordinate_order_replay import exact_group_debit,medium_group_offer
    from compact_joint_generator_replay import frozen_chart,generate
    from compact_peak_bins_replay import compare as peak_compare

    q=24 if n>=8<<24 else 23
    b=n>>q
    z,low=REFINED_LOW[q,b]
    old_geom=frozen_chart() if q==23 else code(q,6,False)
    _,rows,raw,old_z,omitted=old_geom
    body=b*(len(raw)+(1<<(q-6)))
    if grouped:
        _,before,old_plan=grouped
        old_low=old_plan[-1]
        high=tuple(j for j in range(q) if j not in old_low)
        debit,_=exact_group_debit(b,rows,old_z,old_low,high,omitted,upper=False)
        floor=body+debit
    else:
        if q!=24 or b not in (11,12):
            return None
        _,before,mode=peak_compare(n)
        selected=(24,(6,False,7,'colex'),(6,False,11,'colex'))
        if before!=prior or mode!=(b,(selected,)):
            return None
        floor=body
    columns=old_geom[0] if q==23 else REFINED_COLUMNS[b]
    geometry=generate(columns,6,z)
    offer=medium_group_offer(n,b,q,6,z,geometry,before,floor,preferred=low)
    if offer:
        past,quote,mode=offer
        return past,quote,('grouped-refined',*mode[1:])

Q25_GEOMETRY={
    8: (5,(0, 3, 4, 5, 14, 18, 20, 24),(5, 9, 14, 44, 27, 15, 22, 4, 43, 2, 45, 23, 16, 32, 38, 26, 42, 63, 17, 33, 50, 53, 28, 57, 56)),
    10: (21,(0, 1, 4, 6, 7, 11, 12, 14, 17, 18),(1, 2, 47, 38, 16, 32, 8, 7, 59, 42, 52, 4, 22, 35, 26, 44, 61, 11, 14, 50, 55, 19, 41, 56, 37)),
    12: (4,(0, 1, 2, 4, 6, 7, 8, 11, 12, 14, 18, 21),(1, 19, 31, 38, 16, 32, 8, 7, 21, 42, 52, 13, 22, 35, 26, 44, 61, 55, 14, 50, 62, 2, 41, 56, 37)),
}

def q25_group_offer(n,old):
    from compact_coordinate_order_replay import medium_group_offer
    from compact_joint_generator_replay import generate
    from compact_peak_bins_replay import compare as peak
    from compact_span_counts_replay import chart,compare as span_compare

    q=25
    b=n>>q
    if b==8:
        _,quote,mode=peak(n)
        plan=(24,(6,False,7,'colex'),(6,False,9,'colex'))
        if quote!=old or mode!=(15,(plan,)):
            return None
        raw=len(code(24,6,False)[2])
        floor=15*(raw+(1<<18))
    else:
        _,quote,mode=span_compare(n)
        if quote!=old or not mode or mode[:5]!=(b,q,6,True,11):
            return None
        raw=chart(q,6,True)[1]
        floor=b*(raw+(1<<19))
    z,low,columns=Q25_GEOMETRY[b]
    geometry=generate(columns,6,z)
    offer=medium_group_offer(n,b,q,6,z,geometry,old,floor,preferred=low)
    if offer:
        before,price,plan=offer
        return before,price,('grouped-q25',*plan[1:])

WIDE_RANK_SIX_GEOMETRY={
    (25, 15): (23, (0, 3, 5, 7, 8, 9, 12, 13, 14, 16, 17, 18, 19, 21, 23), (52, 5, 14, 62, 15, 43, 44, 3, 28, 2, 39, 57, 9, 32, 22, 26, 42, 8, 63, 33, 50, 53, 38, 29, 56)),
    (25, 16): (49, (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15), (52, 5, 14, 62, 15, 43, 44, 3, 28, 2, 39, 57, 9, 32, 22, 26, 42, 8, 63, 33, 50, 53, 38, 29, 56)),
    (26, 10): (15, (1, 4, 6, 9, 10, 11, 12, 14, 15, 16), (33, 9, 45, 51, 16, 57, 15, 63, 52, 3, 22, 8, 23, 32, 27, 26, 29, 39, 17, 43, 50, 14, 38, 2, 56, 5)),
    (26, 12): (2, (0, 1, 2, 3, 9, 12, 13, 14, 17, 19, 20, 21), (5, 9, 14, 57, 15, 45, 63, 52, 38, 43, 4, 8, 16, 32, 50, 26, 29, 23, 17, 53, 44, 27, 28, 62, 56, 22)),
    (27, 8): (37, (0, 1, 2, 5, 6, 9, 14, 22), (44, 31, 55, 56, 16, 22, 4, 7, 25, 13, 32, 47, 26, 28, 58, 42, 61, 1, 8, 50, 11, 14, 62, 38, 2, 41, 59)),
    (27, 10): (16, (1, 4, 5, 6, 7, 8, 9, 12, 13, 17), (44, 19, 55, 56, 16, 22, 4, 7, 25, 13, 32, 47, 26, 28, 49, 42, 61, 1, 8, 50, 11, 14, 62, 38, 2, 41, 59)),
    (27, 12): (21, (1, 4, 5, 6, 7, 8, 9, 12, 13, 17, 18, 20), (44, 31, 35, 56, 16, 22, 4, 7, 25, 13, 32, 47, 26, 28, 49, 42, 61, 1, 8, 50, 11, 14, 62, 38, 2, 41, 59)),
}

def wider_rank_six_offer(n,old):
    from compact_coordinate_order_replay import medium_group_offer
    from compact_joint_generator_replay import generate
    from compact_span_joint_rows_replay import compare,frozen_rows

    q=27 if n>=8<<27 else 26 if n>=10<<26 else 25
    b=n>>q
    old_q,old_b=(26,16) if (q,b)==(27,8) else (q,b)
    _,quote,mode=compare(n)
    heights={(25,15):10,(25,16):9,(26,10):11,(26,12):11,
             (27,8):10,(27,10):11,(27,12):11}
    if quote!=old or not mode or mode[:5]!=(old_q,old_b,heights[q,b],0,0):
        return None
    columns,raw,z,_=frozen_rows()[old_q][0]
    floor=old_b*(raw+(1<<(old_q-6)))
    if (q,b)==(26,10):
        geometry=generate(columns,6,z)
        floor=rare_affine_floor(b,q,geometry,(31,1787052,310099))
    if q==27 and b in (10,12):
        witnesses={10:(30,1751573,345582),12:(59,2941747,5446860)}
        floor=rare_affine_floor(b,q,generate(columns,6,z),witnesses[b],3)
    if not 0<floor<=quote[0]:
        return None
    z,low,columns=WIDE_RANK_SIX_GEOMETRY[q,b]
    geometry=generate(columns,6,z)
    offer=medium_group_offer(n,b,q,6,z,geometry,old,floor,preferred=low)
    if offer:
        before,price,plan=offer
        return before,price,('grouped-wider-rank-six',*plan[1:])

Q27_EXTRA_LOW={9: 9135, 11: 336815, 13: 2846231, 14: 7040535, 15: 23817751, 16: 108378891}

Q28_LOW={9: 5751, 10: 136823, 11: 398967, 12: 923255, 13: 5117559, 14: 38671991, 15: 105780855, 16: 212360171}
Q28_COLUMNS=(44, 19, 55, 56, 31, 37, 4, 7, 25, 13, 32, 47, 26, 28, 16, 42, 61, 1, 8, 50, 11, 14, 62, 38, 2, 41, 59, 49)

Q29_LOW={9: 3146047, 10: 19923263, 11: 114831429, 12: 1591743, 13: 3688895, 14: 7883199, 15: 24660415, 16: 158878143}
Q29_COLUMNS=(1, 2, 4, 8, 44, 32, 60, 100, 15, 51, 85, 105, 27, 124, 71, 113, 58, 86, 29, 98, 38, 43, 65, 30, 10, 91, 120, 76, 110)

Q30_LOW={9: 33686927, 10: 570557839, 11: 579224867, 12: 1213919, 13: 3311071, 14: 36865503, 15: 103974367, 16: 372409823}
Q30_COLUMNS=(1, 2, 4, 8, 44, 70, 32, 80, 15, 51, 85, 105, 27, 56, 71, 113, 58, 86, 29, 98, 38, 43, 65, 30, 100, 91, 120, 76, 114, 12)

Q31_COLUMNS=(1, 2, 4, 8, 44, 70, 119, 80, 32, 51, 20, 47, 27, 60, 71, 113, 58, 86, 111, 98, 38, 43, 65, 30, 100, 91, 120, 76, 114, 12, 25)
Q31_LOW={9: (0, 1, 2, 4, 5, 11, 14, 18, 21), 10: (0, 1, 2, 4, 5, 11, 14, 18, 21, 22), 11: (0, 2, 3, 9, 10, 11, 16, 20, 21, 29, 30), 12: (0, 1, 2, 3, 4, 5, 8, 11, 14, 18, 19, 20), 13: (0, 1, 2, 3, 4, 5, 8, 11, 14, 18, 19, 20, 21), 14: (0, 1, 2, 3, 4, 5, 8, 11, 14, 18, 19, 20, 21, 22), 15: (0, 1, 2, 3, 4, 5, 8, 11, 14, 18, 19, 20, 21, 22, 24), 16: (0, 1, 2, 3, 4, 5, 8, 11, 14, 18, 19, 20, 21, 22, 24, 27)}
Q31_RARE={11: (96, 3242403, 951932), 12: (118, 2941751, 5446860), 13: (109, 3700435, 13076780), 14: (17, 31993518, 1560913), 15: (45, 61777487, 5331384), 16: (58, 46044603, 88173140)}

Q32_CHARTS=(((58, 19, 16, 29, 87, 10, 21, 118, 56, 120, 65, 77, 69, 126, 74, 20, 27, 103, 28, 54, 23, 36, 113, 61, 53, 84, 104, 62, 91, 24, 39, 96), 83),((1, 2, 4, 8, 16, 32, 64, 127, 15, 51, 85, 105, 27, 45, 71, 113, 58, 86, 29, 99, 38, 43, 65, 30, 118, 88, 100, 10, 12, 83, 52, 61), 70))
Q32_LOW={9: (2, 9, 11, 12, 23, 24, 26, 29, 31), 10: (1, 2, 3, 5, 6, 15, 16, 18, 20, 29), 11: (1, 2, 5, 16, 19, 21, 23, 24, 27, 29, 30), 12: (0, 4, 5, 12, 13, 16, 18, 20, 21, 27, 28, 31), 13: (0, 1, 2, 3, 4, 5, 8, 9, 12, 13, 16, 18, 20), 14: (0, 1, 2, 3, 4, 5, 8, 9, 12, 13, 16, 18, 20, 21), 15: (0, 1, 2, 3, 4, 5, 8, 9, 12, 13, 16, 18, 20, 21, 23), 16: (0, 1, 2, 3, 4, 5, 8, 9, 12, 13, 16, 18, 20, 21, 23, 27)}
Q32_RARE={12: (118, 2941751, 5446860), 13: (109, 3700435, 13076780), 14: (17, 31993518, 1560913), 15: (45, 61777479, 5331384), 16: (58, 46044603, 88173140)}

Q33_COLUMNS=(208, 72, 178, 42, 215, 53, 64, 128, 150, 15, 74, 116, 138, 232, 45, 224, 61, 180, 41, 240, 67, 1, 33, 86, 145, 59, 175, 140, 13, 230, 136, 206, 19)
Q33_LOW=(1109590692, 308625960, 4603593256, 16059498, 5740172076, 16076394, 49630826, 318066282)
Q34_LOW={9: 9162564128, 14: 9670469858}
Q35_COLUMNS=(21, 209, 178, 230, 169, 74, 220, 128, 75, 157, 208, 116, 138, 238, 246, 26, 61, 180, 13, 224, 67, 133, 212, 7, 145, 59, 25, 140, 240, 223, 72, 242, 19, 104, 53)
Q35_LOW=(42796106, 5445550369, 2492260361, 6787227657, 17763738698, 14069106977, 31248976161, 382592075)
Q36_WIDTH9=(21, 9, 128, 169, 111, 91, 176, 157, 75, 71, 186, 108, 141, 142, 246, 190, 68, 180, 104, 101, 138, 133, 212, 37, 18, 20, 90, 65, 195, 221, 151, 87, 32, 61, 27, 156)
Q36_LOW=(52298784770, 51586342984, 2492260361, 6787227657, 17763738698, 14069106977, 31248976161, 382592075)
Q37_COLUMNS=(145, 96, 249, 131, 201, 15, 247, 244, 83, 242, 74, 95, 230, 58, 85, 225, 207, 78, 254, 91, 231, 36, 50, 147, 191, 23, 35, 128, 86, 157, 32, 38, 152, 26, 255, 107, 226)
Q37_LOW=(12148958464, 72277344513, 12148958464, 46508696832, 94524183268, 95636467952, 78922792056, 3597298978)
Q38_COLUMNS=(90, 205, 240, 122, 69, 218, 194, 224, 97, 251, 225, 146, 198, 216, 140, 6, 195, 136, 178, 91, 3, 174, 52, 255, 156, 149, 76, 155, 191, 234, 46, 223, 75, 43, 189, 71, 169, 202)
Q38_LOW=(141985777682, 147640652994, 141985777682, 147640652994, 12353384548, 6544423008, 144133302354, 143600846870)
Q39_COLUMNS=(178, 207, 231, 122, 69, 197, 194, 224, 97, 251, 1, 146, 131, 216, 140, 8, 202, 55, 51, 91, 3, 174, 64, 255, 156, 149, 76, 155, 151, 234, 46, 223, 75, 43, 189, 111, 169, 71, 214)
Q39_LOW=(281572060176, 281572060176, 6694153232, 281572060176, 284551480966, 6967831568, 144406785040, 419284691984)
Q40_LOW=(344943788183, 910566884045, 344943788183, 910566884045, 1346471135, 18526340319, 87245817055, 362123723999)
Q41_LOW=(1322985214531, 1322985214531, 1100866394135, 1322985214531, 1346471135, 18526340319, 87245817055, 362123723999)
Q42_LOW=(87245817055, 3985864937547, 1100866394135, 3985864937547, 1346471135, 18526340319, 87245817055, 362123723999)
Q43_LOW=(87245817055, 7703090970115, 7703090970115, 3985864937547, 7703090970115, 18526340319, 87245817055, 362123723999)
Q44_LOW=(274907269247, 274907269247, 4741778648145, 274907269247, 9071000291455, 8951054206279, 8652855551, 43012593919)

@lru_cache(maxsize=2)
def rank_ten_group_geometry(q):
    from compact_exact_state_replay import greedy_columns
    from replay import compressed_span_counter
    columns=greedy_columns(q,10,False)
    counts=[]
    for z in (0,511):
        count,drop=compressed_span_counter(columns,10,z)
        counts.append(count(0,0,10))
        drop()
    return columns,*counts
Q45_LOW=(9071000291455, 274907269247, 9071000291455, 274907269247, 9071000291455, 8951054206279, 8652855551, 43012593919)
Q46_LOW=(183154511239, 10240199714, 10240199714, 350243129, 10240199714, 296436147332, 45375425880612, 1792407810)
Q47_LOW=(0, 296436147332, 10240199714, 296436147332, 10240199714, 296436147332, 45375425880612, 1792407810)
Q48_LOW=(0, 45375425880612, 296436147332, 296436147332, 10240199714, 296436147332, 45375425880612, 1792407810)
Q49_LOW=(0, 0, 296436147332, 296436147332, 45375425880612, 296436147332, 45375425880612, 1792407810)
Q50_LOW=(0, 0, 5957936778563, 296436147332, 45375425880612, 296436147332, 45375425880612, 1792407810)
Q51_LOW=(0, 161770112235684, 161770112235684, 494953415, 17678370614841, 494953415, 18194965447, 697068169703)
Q52_LOW=(0, 0, 161770112235684, 494953415, 18194965447, 494953415, 18194965447, 697068169703)
Q54_LOW=(0, 0, 654644875647, 10335685858371736, 18194965447, 14080554211215088, 18194965447, 697068169703)
Q55_LOW=(0, 0, 35478053224653, 35478053224653, 2591768002429456, 35478053224653, 2591768002429456, 319185191113)
Q56_LOW=(0, 0, 11742391740630024, 2591768002429456, 2591768002429456, 29360474325249, 2591768002429456, 580919206020)
Q57_LOW=(0, 0, 11742391740630024, 2751202507883026, 2751202507883026, 35478053224653, 2751202507883026, 195449262640)
Q58_LOW=(0, 0, 0, 11742391740630024, 2591768002429456, 11742391740630024, 2591768002429456, 580919206020)
Q59_LOW=(0, 0, 19228813264246916, 18162956441794, 18162956441794, 23681558869313672, 18162956441794, 95818607132931)
Q60_LOW=(0, 0, 0, 1181351946992, 1181351946992, 1142058664366229, 1181351946992, 1142058664366229)
Q61_LOW=(0, 0, 0, 152317016085604, 11579527730276, 152317016085604, 11579527730276, 152317016085604)
Q62_LOW=(0, 0, 0, 99165529733869764, 715232610488420, 715232610488420, 16158757523605, 715232610488420)
Q63_LOW=(0, 0, 0, 0, 55240567853223044, 2310076348544772, 55240567853223044, 2310076348544772)
Q64_LOW=(0, 0, 0, 9550411917899089222, 9550411917899089222, 18900310100634, 74460855991140880, 18900310100634)
Q65_LOW=(0, 0, 0, 988308661475744, 109419519084608, 109419519084608, 480504438615080, 109419519084608)
Q66_LOW=(0, 0, 0, 0, 9890186540258233521, 21045453571638691968, 1041237750639680, 21045453571638691968)
Q67_LOW=(0, 0, 0, 0, 49720355900487665738, 228881110935754, 228881110935754, 19174114267800)
Q68_LOW=(0, 0, 0, 0, 0, 164821376350834690, 9842845818118544, 164821376350834690)
Q69_LOW=(0, 0, 0, 0, 40149804164794122241, 40149804164794122241, 3617650286945, 149034549160976538)
Q70_LOW=(0,0,0,0,0x4c32c84001914a446,0x18188a886001010489,0x18188a886001010489,0xc902009b5d403)
Q71_LOW=(0,0,0,0,0,0x440640252681698105,0x411034280925148001,0x28d48858488c03)
Q72_LOW=(0,0,0,0,0,0x2c381700208e34032,0x2c381700208e34032,0x20d9d486804109)
Q73_LOW=(0,0,0,0,0x1110e01b08c000ba324,0x1110e01b08c000ba324,0xc060195a20500282,0x1110e01b08c000ba324)
Q74_LOW=(0,0,0,0,0,0x10d3218193806002518,0x80a0180202448b80b1,0x80a0180202448b80b1)
Q75_LOW=(0,0,0,0,0,0x180515020f0a6308460,0x80c44412093060e10,0x80c44412093060e10)
Q76_LOW=(0,0,0,0,0,0,0x924b0095201459c00a1,0x100c070141020c002e5)
Q77_LOW=(0,0,0,0,0,0,0x106c8582304c08051a1,0x180530084400413c2680)
Q78_LOW=(0,0,0,0,0,0,0xaa9431ec418a55,0xc890445092290066c0c)
Q79_LOW=(0,0,0,0,0,0,0x970022800f04188085,0x970022800f04188085)
Q80_LOW=(0,0,0,0,0,0,0x23304003848410468693,0x110650ac04026031210)
Q81_LOW=(0,0,0,0,0,0,0,0x41a7805261400a508602)
Q82_LOW=(0,0,0,0,0,0,0,0xdac1004218980174224)
Q83_LOW=(0,0,0,0,0,0,0x3971808e4a849410480,0x1906214868180516)
Q84_LOW=(0,0,0,0,0,0,0,0x114028610850c100800da)
Q85_LOW=(0,0,0,0,0,0,0,0x95807200417b303281)
Q86_LOW=(0,0,0,0,0,0,0,0x7400232513c148408)
Q87_LOW=(0,0,0,0,0,0,0,0x83902464012801c420848)
Q88_LOW=(0,0,0,0,0,0,0,0x440e0048048058163a8748)
Q89_LOW=(0,0,0,0,0,0,0,0x440550601942ac15)
Q90_LOW=(0,0,0,0,0,0,0,0x8329941011e0510040224)
Q91_LOW=(0,0,0,0,0,0,0,0x1a00483a805148998878)
Q92_LOW=(0,0,0,0,0,0,0,0xe000084844420ac50120423)
Q93_LOW=(0,)*7+(0xe28007427009010020244db,)

def medium_tail(q):
    return ((1,1,1),(1,1,2,2))[q-92] if q>=92 else ()

@lru_cache(maxsize=39)
def high_group_counts(q,d):
    from compact_span_large_coded_replay import target_span_geometry,paired_raw_cap,sized_omission_lower,STRUCTURAL_HEADS
    if q>=64:
        rank,z=((16,31052),(16,8528),(17,9176),(17,78051),(17,13611),(17,90573),(18,56095),(18,259838),(18,207827),(19,238241),(19,12775),(19,431096),(20,456752),(20,456752),(20,553120),(20,797306),(20,744410))[q-77] if q>=77 else STRUCTURAL_HEADS[q-60][2:]
        assert rank==d
        r=medium_tail(q)
        return paired_raw_cap(q,d,r),sized_omission_lower(q,d,z,r),z
    z=(596,2268,3098,79,3649,1419,7252,5730,7843)[q-55]
    t=(13,11,11,11,9,8,8,8,8)[q-55]
    H=target_span_geometry(q,q-18,z,d,t)
    return old.exact_raw_count(q,d),(1<<q)-sum(x*v for x,v in H.items()),z

def grouped_whole_offer(n,q,old):
    import replay as core
    from compact_coordinate_order_replay import medium_group_offer
    from compact_exact_state_replay import incumbent
    from compact_joint_generator_replay import generate
    from compact_span_counts_replay import chart,compare as span_compare
    from compact_span_joint_rows_replay import compare as joint_compare,frozen_rows

    b=n>>q
    if q>=47 and b==9 or q>=49 and q!=51 and b==10 or q in (58,60,61) and b==11:return None
    rank=6+int(q>=29)+int(q>=35 or q==34 and b>=14)
    if q>=62:floor=old[0]
    elif q>=41:
        from compact_span_large_coded_replay import compare_through43,compare_through45,compare_through47,compare_through49,compare_rank_eleven
        _,quote,mode=compare_through43(n)
        if (q,b) in ((45,13),(47,14),(49,15),(51,16)) and quote!=old:
            if q==45:
                _,quote,mode=compare_through45(n)
                if mode is None:return None
                w,p,d,_,_,tail,M,*_=mode
            else:
                _,quote,mode={47:compare_through47,49:compare_through49,51:compare_rank_eleven}[q](n)
                if mode is None:return None
                w,p,tail,d,_,_,M,*_=mode
            if quote!=old or (w,p,d,tail)!=(2*b,q-1,10+(q==51),0):return None
            floor=w*(M+(1<<(p-d)))
        elif quote==old and mode is not None:
            w,p,d,_,_,tail,M,_,_=mode
            if tail or (w<<p)!=n:return None
            floor=w*(M+(1<<(p-d)))
        elif incumbent(n)==old:
            w,M,_,d=core.cut_with_local_ranks(n)
            floor=w*(core.exact_raw_count(M.bit_length()-1,d)+(M>>d))
        else:
            return None
    elif q==40 and b==9:
        row=core.cut_with_local_ranks(n)
        width,_=core.best_suffix_width(row)
        if incumbent(n)!=old or not core.two_word_outer_price(row,width)[2]:
            return None
        w,M,_,d=row
        floor=w*(core.exact_raw_count(M.bit_length()-1,d)+(M>>d))
    elif q>=37:
        from compact_span_large_coded_replay import compare_through39_taller,compare_two_through39
        if b<=12:
            _,quote,mode=compare_through39_taller(n)
            if quote!=old or mode is None:return None
            w,p,d,pre,_,tail,M,_,_=mode
            if (w,p,d,pre,tail)!=(2*b,q-1,8,False,0):return None
            heads=((w,p,d,pre,0,M,0,0),)
        else:
            _,quote,mode=compare_two_through39(n)
            if quote!=old or mode is None or mode[2]:return None
            heads=mode[:2]
            if sum(row[0]<<row[1] for row in heads)!=n:return None
        floor=sum(w*(M+(1<<(p-d))) for w,p,d,_,_,M,_,_ in heads)
    elif q>=34 and 13<=b<q-20:
        row=core.cut_with_local_ranks(n)
        width,_=core.best_suffix_width(row)
        if incumbent(n)!=old or not core.two_word_outer_price(row,width)[2]:
            return None
        w,M,_,d=row
        floor=w*(core.exact_raw_count(M.bit_length()-1,d)+(M>>d))
    elif (q<31 and b in (9,11,13,14)) or (q==31 and b in (9,10)):
        row=core.cut_with_local_ranks(n)
        width,_=core.best_suffix_width(row)
        adjust,tail_q,suffix_width={27:(2,25,124),28:(1,25,124),29:(1,26,254),30:(1,27,254),31:(1,28,254)}[q]
        if (row!=(8*b-adjust,1<<(q-3),(1<<tail_q)-1,6) or width!=suffix_width
            or not core.two_word_outer_price(row,width)[2] or incumbent(n)!=old):
            return None
        floor=row[0]*(core.exact_raw_count(q-3,6)+(1<<(q-9)))
    elif q>=31:
        crossed=b<=(12 if q>=33 else 11) and q>=32
        p,w=(q-1,2*b) if crossed else (q,b)
        cols,raw,z,omitted=chart(p,rank,False)
        t=min(11,p-w)
        row=(w,p,rank,False,t,0)
        if q==36 and b==16:
            from compact_span_large_coded_replay import compare_through39_taller
            _,quote,mode=compare_through39_taller(n)
            if mode is None:return None
            row=(*row[:4],mode[4],0)
        elif 11<=b<=14:
            from compact_span_large_coded_replay import compare_widths
            _,quote,mode=compare_widths(n)
        else:
            from compact_span_no_stripe_replay import compare
            _,quote,mode=compare(n)
            row+=(w<<(p-w-t),)
        if quote!=old or mode!=(*row,raw,z,omitted):
            return None
        if crossed or q>=33:
            floor=w*(raw+(1<<(p-rank)))
        else:
            witness=(Q31_RARE if q==31 else Q32_RARE)[b]
            floor=rare_affine_floor(b,q,generate(cols,rank,z),witness,3,True,11<=b<=14)
    elif q==27:
        _,quote,mode=joint_compare(n)
        _,raw,z,omitted=frozen_rows()[q][0]
        if quote!=old or mode!=(q,b,11,0,0,raw,z,omitted):
            return None
        floor=b*(raw+(1<<21))
    else:
        _,quote,mode=span_compare(n)
        cols,raw,z,omitted=chart(q,rank,False)
        if quote!=old or mode!=(b,q,rank,False,11,raw,z,omitted):
            return None
        floor=b*(raw+(1<<(q-rank)))
        if b==10:
            witness=(30,1751571,345582) if q==28 else (60,1751573,345582)
            floor=rare_affine_floor(b,q,generate(cols,rank,z),witness,3)
    if not 0<floor<=old[0]:
        return None
    if q>=31:
        if q>=33:
            from compact_span_counts_replay import distribution
            columns=Q33_COLUMNS+((212,) if q>=34 else ())
            order=Q33_LOW[b-9]
            if q==34:order=Q34_LOW.get(b,order)
            z=182
            if q>=35:columns,order=Q35_COLUMNS,Q35_LOW[b-9]
            if q==36:
                columns=Q36_WIDTH9 if b==9 else columns+((51 if b==10 else 182),)
                order=Q36_LOW[b-9]
            if q==37:columns,order=Q37_COLUMNS,Q37_LOW[b-9]
            if q==38:columns,order=Q38_COLUMNS,Q38_LOW[b-9]
            if q==39:columns,order=Q39_COLUMNS,Q39_LOW[b-9]
            rank=20 if q>=89 else 19 if q>=86 else 18 if q>=83 else 17 if q>=79 else 16 if q>=73 else 15 if q>=69 else 14 if q>=64 else 13 if q>=59 else 12 if q>=55 else 11 if q>=51 else 10 if q>=44 else 9 if q>=40 else 8
            if q>=51:
                from compact_exact_state_replay import greedy_columns
                from compact_span_large_coded_replay import fixed_rank_head
                r=medium_tail(q)
                columns=greedy_columns(q-len(r),rank,False)+r
                if q>=55:
                    M,F,z=high_group_counts(q,rank)
                else:
                    _,(_,z,_,M,F,_,_)=fixed_rank_head(q-18,q,rank,1023)
                order=(Q51_LOW,Q52_LOW,Q52_LOW,Q54_LOW,Q55_LOW,Q56_LOW,Q57_LOW,Q58_LOW,Q59_LOW,Q60_LOW,Q61_LOW,Q62_LOW,Q63_LOW,Q64_LOW,Q65_LOW,Q66_LOW,Q67_LOW,Q68_LOW,Q69_LOW,Q70_LOW,Q71_LOW,Q72_LOW,Q73_LOW,Q74_LOW,Q75_LOW,Q76_LOW,Q77_LOW,Q78_LOW,Q79_LOW,Q80_LOW,Q81_LOW,Q82_LOW,Q83_LOW,Q84_LOW,Q85_LOW,Q86_LOW,Q87_LOW,Q88_LOW,Q89_LOW,Q90_LOW,Q91_LOW,Q92_LOW,Q93_LOW)[q-51][b-9]
            elif q>=44:
                columns,M,F=rank_ten_group_geometry(q)
                order,z=(Q44_LOW,Q45_LOW,Q46_LOW,Q47_LOW,Q48_LOW,Q49_LOW,Q50_LOW)[q-44][b-9],511
            else:
                if q>=40:
                    columns,_,z,_=chart(q,rank,False)
                    order=(Q40_LOW,Q41_LOW,Q42_LOW,Q43_LOW)[q-40][b-9]
                D=distribution(columns,rank)
                M=(1<<q)-D.get((1<<(1<<rank))-1,0)
                F=sum(m for V,m in D.items() if not V>>z&1)
            low=tuple(j for j in range(q) if order>>j&1)
        elif q==31:
            columns,z,low=Q31_COLUMNS,83,Q31_LOW[b]
        else:
            columns,z=Q32_CHARTS[int(b>=12)]
            low=Q32_LOW[b]
        if q<33:
            _,_,raw,_,omitted=generate(columns,rank,z)
            M,F=len(raw),len(omitted)
        K=1<<(q-rank)
        low_rank=len(span(columns[j] for j in low)).bit_length()-1
        h=len(low)
        reserve,debit=(17,44) if h>b else (b+1,b+1)
        if q>=38 and h>b:
            t=h-b
            sizes=tuple((c,(factorial(c).bit_length()-1)) for c in range(1<<t))
            reserve=b+t+max(t*c-v for c,v in sizes)
            debit=b+t+max(h*c-v for c,v in sizes)
        body=b*(M+K)
        quote=(body+debit*(K>>(h-low_rank)),body+frame_count(b,K)+2*q,
               b*((1<<q)-F)+reserve*(1<<(q-h)))
        if quote[0]<floor and quote[1]<=old[1] and quote[2]<=n:
            return (floor,*old[1:]),quote,('grouped',b,q,rank,z,low)
        return None
    if q==27:
        z,_,cols=WIDE_RANK_SIX_GEOMETRY[q,10 if b<=11 else 12]
        ordering=Q27_EXTRA_LOW[b]
    elif q==28:
        z,cols,ordering=21,Q28_COLUMNS,Q28_LOW[b]
    elif q==29:
        z,cols,ordering=83,Q29_COLUMNS,Q29_LOW[b]
    else:
        z,cols,ordering=83,Q30_COLUMNS,Q30_LOW[b]
    low=tuple(i for i in range(q) if ordering>>i&1)
    return medium_group_offer(n,b,q,rank,z,generate(cols,rank,z),old,floor,preferred=low)


LIFT150_ROW=0xc73214090e2fc0cb97fd090d9246ec0000000
LIFT150_Z=479103907
_LIFT150_MASKS=(0x30c000950518802900921090d31818124608,)*2+(0x300000850518802900921090d31818104608,0x4000950518802900921090d31818124608,0x300000850518802900921090d31818104608,0x4000950518802900921090d31818124608,0xc000950518802900921090d31818124608)

def lifted_150_chart():
    from compact_exact_state_replay import greedy_columns
    base=greedy_columns(149,30,False)
    pivot=base[30]
    return tuple((c^pivot)|(1<<30) if LIFT150_ROW>>j&1 else c
                 for j,c in enumerate(base))+(2147483647,)

def lifted_weight_sectors(columns,q,d,z):
    from compact_exact_state_replay import parity
    counts=Counter((parity(a,z),sum(parity(a,c) for c in columns)) for a in range(1,1<<d))
    cap=sum(min(comb(q,w),sum(n*comb(q-k,w) for (_,k),n in counts.items()))
            for w in range(q+1)) if z else None
    return tuple((sum(n<<(q-w) for (j,w),n in counts.items() if j==s),
                  sum((n*623488**w)<<(20*(q-w)) for (j,w),n in counts.items() if j==s))
                 for s in (0,1)),cap

@lru_cache(maxsize=1)
def lifted_150_bounds():
    ((_,even),(single,odd)),M=lifted_weight_sectors(lifted_150_chart(),150,31,LIFT150_Z)
    den=3<<(40*150)
    pairs=(((odd*(odd+2*even))<<149)+den-1)//den
    return M,max(0,single-pairs)


def lifted_150_floor(b):
    import replay as core
    raw=((98,140),(98,140),(245,450),(360,720))
    return min(((b<<(150-p))-5)*((raw[p-143][d>31]*10**32 if d>=31 else 0)+(1<<(p-d)))
               for p in range(143,147)
               for d in range(core.base_dimension(p)-1,core.base_dimension(p)+4))


def lifted_150_offer(n):
    q,d,z=150,31,LIFT150_Z
    b=n>>q
    K=1<<(q-d)
    floor=lifted_150_floor(b)
    cols=lifted_150_chart()
    M,F=lifted_150_bounds()
    mask=_LIFT150_MASKS[b-29]
    low=tuple(j for j in range(q) if mask>>j&1)
    h=len(low)
    basis=[0]*d
    for j in low:
        value=old.span_reduce(cols[j],basis)
        if value:
            basis[value.bit_length()-1]=value
    A=sum(map(bool,basis))
    t=h-b
    reserve=debit=b+1
    if t:
        sizes=tuple((c,factorial(c).bit_length()-1) for c in range(1<<t))
        reserve=h+max(t*c-v for c,v in sizes)
        debit=h+max(h*c-v for c,v in sizes)
    body=b*(M+K)
    quote=(body+debit*(K>>(h-A)),body+frame_count(b,K)+2*q,
           b*((1<<q)-F)+reserve*(1<<(q-h)))
    if quote[0]<floor and quote[1]<=floor and quote[2]<=n:
        return (floor,floor,n),quote,('grouped',b,q,d,z,low)
