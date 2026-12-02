"""Addressed colex groups using the entire odd-ring label alphabet."""
from bisect import bisect_left
from collections import Counter
from functools import cache
from itertools import groupby
from math import comb

from compact_combinadic_replay import rank_subset, unrank_subset
from replay import bits, integer, walsh


@cache
def group_caps(b, h):
    t = h - b
    assert t >= 0
    reserve = debit = 0
    f = 1
    for c in range(1 << t):
        log = f.bit_length() - 1
        reserve = max(reserve, t*c-log)
        debit = max(debit, h*c-log)
        f *= c+1
    return h+1+reserve, h+1+debit


def group_discount(b, h, length):
    if length == 0:
        return group_caps(b,h)[0]
    return int(h == b and length < 1 << b)


def pack_group(values, b, h):
    if not values:
        return []
    B = 1 << b
    L = len(values)
    counts = Counter(values)
    cap = L // (B+1)
    label = next(u for u in range(B+1) if counts[u] <= cap)
    positions = tuple(j for j,v in enumerate(values) if v == label)
    c = len(positions)
    width = b+1-group_discount(b,h,L)
    state = bits(label,width) + bits(c,h-b)
    state += bits(rank_subset(positions),(comb(L,c)-1).bit_length())
    for val in values:
        if val != label:
            state.extend(bits(val-(val > label),b))
    capacity = b*L + group_caps(b,h)[0] - group_discount(b,h,L)
    assert len(state) <= capacity
    state.extend([0]*(capacity-len(state)))
    return state


def read_group(state, b, h, L, start, targets):
    if L == 0:
        assert not targets
        return (),0
    label_width = b+1-group_discount(b,h,L)
    label = integer(state,start,label_width)
    count_width = h-b
    c = integer(state,start+label_width,count_width)
    assert c <= L // ((1<<b)+1)
    width = (comb(L,c)-1).bit_length()
    header = label_width+count_width+width
    rank = integer(state,start+label_width+count_width,width)
    repeated = unrank_subset(L,c,rank)
    begin = start+header
    result = []
    probes = header
    for target in targets:
        before = bisect_left(repeated,target)
        if before < c and repeated[before] == target:
            result.append(label)
        else:
            val = integer(state,begin+b*(target-before),b)
            result.append(val+(val >= label))
            probes += b
    return tuple(result),probes


def dedup(values):
    return tuple(x for x,_ in groupby(sorted(values)))


def mask_subsets(mask):
    value = mask
    while True:
        yield value
        if not value:
            return
        value = (value-1) & mask


def public_offsets(columns, d):
    q = len(columns)
    top = (1<<q)-1
    rows = tuple(sum(((a&c).bit_count()&1)<<j for j,c in enumerate(columns))
                 for a in range(1,1<<d))
    E = dedup(x for w in rows for x in mask_subsets(top^w))
    O = dedup(x for a,w in enumerate(rows,1) if a.bit_count()&1
              for x in mask_subsets(top^w))
    return rows,E,O


def encode(words, b, h, omitted, suffix=()):
    q = len(words).bit_length()-1
    assert len(words)==1<<q
    spectrum = walsh(list(words),(1<<b)+1)
    excluded = set(omitted)
    right = []
    size = 1<<h
    for start in range(0,1<<q,size):
        values = [spectrum[i] for i in range(start,start+size) if i not in excluded]
        right.extend(pack_group(values,b,h))
    left=[x for word in words for x in bits(word,b)]
    left.extend(suffix)
    return left,right


def coset(columns, d, y):
    """Enumerate a full-rank diagonal fiber by a pivot solution and free bits."""
    pivots = [None]*d
    free = []
    for j,c in enumerate(columns):
        v = c if y >> j & 1 else 0
        address = 1<<j
        while v:
            i = v.bit_length()-1
            if pivots[i] is None:
                pivots[i] = v,address
                break
            a,s = pivots[i]
            v ^= a
            address ^= s
        else:
            free.append(address)
    if any(p is None for p in pivots):
        return ()
    value = (1<<d)-1
    point = 0
    while value:
        a,s = pivots[value.bit_length()-1]
        value ^= a
        point ^= s
    fiber = [point]
    for v in free:
        fiber += [x^v for x in fiber]
    return tuple(sorted(fiber))


def right_answer(state, b, h, omitted, fiber):
    debit = 0
    values = []
    reserve,_ = group_caps(b,h)
    discounted = []
    saved = [0]
    for group_id,positions in groupby(omitted,key=lambda position:position>>h):
        length=(1<<h)-sum(1 for _ in positions)
        discount=group_discount(b,h,length)
        if discount:
            discounted.append(group_id)
            saved.append(saved[-1]+discount)
    for g,group in groupby(fiber,key=lambda u:u>>h):
        start = g<<h
        i = bisect_left(omitted,start)
        j = bisect_left(omitted,start+(1<<h))
        L = (1<<h) - (j-i)
        targets = []
        for u in group:
            pos = bisect_left(omitted,u,i,j)
            assert pos == j or omitted[pos] != u
            targets.append(u-start-(pos-i))
        prefix_saving = saved[bisect_left(discounted,g)]
        row,used = read_group(state,b,h,L,b*(start-i)+g*reserve-prefix_saving,targets)
        values.extend(row)
        debit += used
    Q, frame = (1<<b)+1,1<<(b-1)
    wire = []
    for start in range(0,len(values),frame):
        selected = values[start:start+frame]
        rank = 0
        for a in selected:
            rank = rank*Q+a
        wire.extend(bits(rank,b*len(selected)+1))
    return wire,debit


def recover(b, y, i, rows, raw_offsets, raw_wire, fiber, right_wire):
    raw = {u:integer(raw_wire,j*b,b) for j,u in enumerate(raw_offsets)}
    if not fiber:
        return raw[y]
    Q, frame = (1<<b)+1,1<<(b-1)
    total = offset = 0
    for start in range(0,len(fiber),frame):
        selected = fiber[start:start+frame]
        length = b*len(selected)+1
        packed = integer(right_wire,offset,length)
        offset += length
        for u in reversed(selected):
            packed,value = divmod(packed,Q)
            total += -value if (u&i).bit_count()&1 else value
        assert not packed
    total *= pow(len(fiber),-1,Q)
    for a,w in enumerate(rows,1):
        correction = raw[y&~w]
        total += correction if a.bit_count()&1 else -correction
    return total%Q

def literal_queries(b,q,target,x):
    word=target//b if target<(b<<q) else 0
    return x,x^word


def literal_left_answer(state,b,q,x,raw_offsets,tail):
    reply=[state[b*(x^u)+j] for u in raw_offsets for j in range(b)]
    start=b<<q
    reply.extend(state[start+j] for j in range(tail))
    return reply


def literal_recover(b,q,target,y,rows,raw_offsets,raw_wire,fiber,right_wire):
    start=b<<q
    if target>=start:
        return raw_wire[b*len(raw_offsets)+target-start]
    word,bit=divmod(target,b)
    value=recover(b,y,word,rows,raw_offsets,raw_wire,fiber,right_wire)
    return (value>>bit)&1


def padded_encode(data,b,q,h,omitted):
    n=len(data)
    padded=list(data)+[0]*((b<<q)-n)
    words=tuple(integer(padded,j*b,b) for j in range(1<<q))
    _,right=encode(words,b,h,omitted)
    return list(data),right


def padded_left_answer(state,b,x,raw_offsets):
    length=len(state)
    addresses=(b*(x^u)+j for u in raw_offsets for j in range(b))
    return [state[p] if p<length else 0 for p in addresses]
