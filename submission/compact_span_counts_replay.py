from collections import Counter
from itertools import combinations
from functools import lru_cache, partial

import replay as old
from compact_exact_state_replay import code, frame_count, greedy_columns, parity, span, verify_physical
from compact_joint_generator_replay import generate
from compact_peak_bins_replay import bin_prices, compare as incumbent, metadata as list_metadata
from compact_combinadic_replay import new_encoder
from compact_balanced_bin_codec import previous_limits


WIDTHS = (6,8,10,12,15,16)
MIN_DIMENSION, MAX_DIMENSION = 25,30


@lru_cache(maxsize=None)
def lanes(d, coordinate):
    step = 1 << coordinate
    low = (1 << step)-1
    return sum(low << start for start in range(0,1<<d,2*step)), step


def translated(bits, word, d):
    while word:
        bit = word & -word
        mask, step = lanes(d,bit.bit_length()-1)
        bits = ((bits&mask)<<step) | ((bits>>step)&mask)
        word ^= bit
    return bits


@lru_cache(maxsize=48)
def distribution(columns, d):
    states = {1:1}
    for col in columns:
        next_states = states.copy()
        for V, count in states.items():
            enlarged = V if V>>col&1 else V | translated(V,col,d)
            next_states[enlarged] = next_states.get(enlarged,0)+count
        states = next_states
    return states


@lru_cache(maxsize=48)
def chart(q,d,prefix):
    cols = greedy_columns(q,d,prefix)
    counts = distribution(cols,d)
    full = (1<<(1<<d))-1
    raw = (1<<q)-counts.get(full,0)
    if raw == 1<<q:
        return None
    deficient_containing = [0]*(1<<d)
    for V,count in counts.items():
        if V==full:
            continue
        while V:
            low = V & -V
            deficient_containing[low.bit_length()-1] += count
            V ^= low
    z = min(range(1,1<<d),key=deficient_containing.__getitem__)
    return cols,raw,z,raw-deficient_containing[z]


def metadata(b,q,d,cols,z,omitted,t,pricing=bin_prices):
    h = b+t
    low = distribution(cols[:h],d)
    high = distribution(cols[h:],d)
    retained = Counter()
    for W,count in high.items():
        coset = translated(W,z,d)
        fields = sum(m for V,m in low.items() if V&coset)
        retained[fields] += count
    assert sum(s*m for s,m in retained.items()) == (1<<q)-omitted
    return pricing(b,h,1<<(q-h),retained)


def quote(b,q,d,row,t,pricing=bin_prices):
    cols,raw,z,omitted = row
    h, groups, sizes, right = metadata(b,q,d,cols,z,omitted,t,pricing)
    max_low_size = max(V.bit_count() for V in distribution(cols[:h],d))
    low_rank = max_low_size.bit_length()-1
    K = 1<<(q-d)
    touched = K>>(h-low_rank)
    header = 0
    for width,count in sorted(sizes.items(),reverse=True):
        used = min(count,touched)
        header += used*width
        touched -= used
    common = b*(raw+groups+K)
    return common+header,common+frame_count(b,K)+2*q,right


@lru_cache(maxsize=48)
def head_prices(b,q):
    offers = []
    start = old.base_dimension(q)
    for d in range(start,start+3):
        for prefix in (False,True):
            row = chart(q,d,prefix)
            if row is None:
                continue
            for t in range(max(5,q-b-9),min(11,q-b)+1):
                offers.append((quote(b,q,d,row,t),(b,q,d,prefix,t,*row[1:])))
    return tuple(offers)


def compare(n):
    _, before, _ = incumbent(n)
    best = before
    selected = None
    for b in WIDTHS:
        words, tail = divmod(n,b)
        if tail or words & (words-1):
            continue
        q = words.bit_length()-1
        if not MIN_DIMENSION <= q <= MAX_DIMENSION:
            continue
        for price,mode in head_prices(b,q):
            if price<best and all(x<=y for x,y in zip(price,before,strict=True)):
                best, selected = price, mode
    return before,best,selected


def verify_counts():
    checked = 0
    for q,d in ((10,2),(12,3),(15,4),(16,6)):
        for prefix in (False,True) if q>=12 and d>=4 else (False,):
            cols, _, E, z, F = code(q,d,prefix)
            assert chart(q,d,prefix)==(cols,len(E),z,len(F))
            for b,t in ((5,2),(6,3),(7,3)):
                assert metadata(b,q,d,cols,z,len(F),t)==list_metadata(b,q,F,t)
                checked += 1
    return checked


def physical():
    for q,d,b,physical_q,t in ((25,6,6,14,7),(29,7,7,17,8)):
        cols, _, z, _ = chart(q,d,False)
        def build(dimension,rank):
            return generate(cols[:dimension],rank,z)
        verify_physical(((b,physical_q,d),),build=build,mask_trials=4,
                        geometry=partial(list_metadata,t=t),encoder=new_encoder)


def golay_raw_offsets():
    divisor=0b101011100011
    raw=[0,1]
    for _ in range(22):
        value=raw[-1]<<1
        raw.append(value^divisor if value>>11 else value)
    return tuple(raw)


PLANE_EXTRAS={
    7:(3,5,6,127),
    8:(27,103,180,202,223,249),
    9:(93,115,202,345,357,366,372,469,494),
}

def intermediate_raw_offsets(q):
    if q==10:
        return tuple(sorted({u&1023 for u in golay_raw_offsets()}))
    return tuple(sorted((0,*(1<<j for j in range(q)),*PLANE_EXTRAS[q])))


def intermediate_plane_data(q):
    raw=intermediate_raw_offsets(q)
    table=[None]*(1<<q)
    for u,v,w in combinations(raw,3):
        y=u^v^w
        if y in raw or table[y] is not None:
            continue
        a,c=u^y,v^y
        excluded={parity(j,a)+2*parity(j,c) for j in (0,1,2)}
        z=next(k for k in range(4) if k not in excluded)
        table[y]=a,c,z
    return raw,table



FINITE_RANK3={
    10:(120,89,4,(1,1,1,1,2,2,2)),
    11:(164,111,1,(1,1,1,2,2,2,2)),
    12:(232,173,1,(1,1,2,2,2,2,2)),
    13:(308,235,1,(1,2,2,2,2,2,2)),
}

def finite_rank3_columns(q):
    return tuple(c for c,m in enumerate(FINITE_RANK3[q][-1],1) for _ in range(m))


@lru_cache(maxsize=4)
def finite_rank3_geometry(q,z):
    columns=finite_rank3_columns(q)
    if len(columns)!=q or len(span(columns))!=8 or not 0<z<8:
        return None
    _,_,raw,_,omitted=generate(columns,3,z)
    return len(raw),len(omitted)


def finite_rank3_choose(n,inherited,ordinary_floor):
    previous,prior,mode=inherited
    if mode is None:
        w=old.best_local_width(n)
        floor=ordinary_floor(n,w,(n-1)//w)
    else:
        w,r=mode[:2]
        q=mode[-1] if len(mode)==3 else 5
        floor={5:15,6:24,7:44,8:79,9:147,10:279,11:536}[q]*w+r
    chosen,best=None,prior
    for q,(E,F,z,_) in FINITE_RANK3.items():
        N=1<<q
        b,r=divmod(n,N)
        if b<3:
            continue
        counts=finite_rank3_geometry(q,z)
        if counts!=(E,F):
            continue
        L=N-F
        K=N>>3
        common=b*(E+K)+r
        reserve,debit=previous_limits(L,b,max(1,q-b))
        price=common+debit,common+frame_count(b,K)+2*q,b*L+reserve
        if price[0]<floor and price[1]<=prior[1] and price[2]<=n and price<best:
            chosen,best=(b,r,q,z),price
    if chosen:
        return (floor,prior[1],n),best,chosen
    return inherited


def finite_rank3_suffix_choose(n,parent,ordinary_floor):
    @lru_cache(maxsize=None)
    def solve(size):
        inherited=parent(size)
        _,prior,mode=inherited
        if mode is None:
            w=old.best_local_width(size)
            floor=ordinary_floor(size,w,(size-1)//w)
        else:
            w,tail=mode[:2]
            dim=mode[2] if len(mode)>=3 else 5
            if len(mode)==4:
                overhead=FINITE_RANK3[dim][0]+(1<<(dim-3))
            else:
                overhead={5:15,6:24,7:44,8:79,9:147,10:279,11:536}[dim]
            floor=overhead*w+tail
        best,selected=prior,None
        for q,(E,F,z,_) in FINITE_RANK3.items():
            N=1<<q
            b,r=divmod(size,N)
            if b<3 or r<2 or finite_rank3_geometry(q,z)!=(E,F):
                continue
            _,suffix,suffix_mode=solve(r)
            if suffix_mode is None:
                w=old.best_local_width(r)
                root=max(0,((r-1)//w).bit_length()-1)
            else:
                root=suffix_mode[2] if len(suffix_mode)>=3 else 5
            assert root<q
            L=N-F
            K=N>>3
            common=b*(E+K)
            reserve,debit=previous_limits(L,b,max(1,q-b))
            price=(common+debit+suffix[0],
                   common+frame_count(b,K)+2*(q-root)+suffix[1],
                   b*L+reserve+suffix[2])
            if price[0]<floor and price[1]<=prior[1] and price[2]<=size and price<best:
                best,selected=price,(b,r,q,z,suffix_mode)
        if selected is not None:
            return (floor,prior[1],size),best,selected
        return inherited
    return solve(n)
