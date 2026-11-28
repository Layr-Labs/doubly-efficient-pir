"""A 323-bit sentinel table with a joint prefix for the four group types."""
from importlib import import_module
from itertools import combinations, product
from pathlib import Path

S=import_module('sentinel-codec')
# Minimum sentinel count, support bits, starting rank. None marks the dense type.
types=((0,0,0),(1,4,0),(2,7,0),(3,9,0),(3,5,512),(3,4,544),(4,11,0),(5,16,None))
savings=tuple(5*k-b for k,b,_ in types)
support=tuple(tuple(combinations(range(16),k)) for k in range(5))
sparse_order=S.layouts[0][2]
orders=tuple(tuple(int(c,16) for c in row)
             for row in (Path(__file__).resolve().parent/'global-sentinel-orders.txt').read_text().splitlines())
assert len(orders)==2
buckets=tuple(tuple(tuple(f for f in S.selected(m) if S.group(f)==g) for g in range(4)) for m in range(64))
bounds=[]
for perm in orders:
    assert len(perm)==64
    for g in range(4):
        assert {perm[f] for f in range(64) if S.group(f)==g}==set(range(16))
    ends=tuple(tuple(max((perm[f]+1 for f in group),default=0) for group in mask) for mask in buckets)
    bounds.append([[max(sum(e for g,e in enumerate(mask) if d>>g&1)
                        for mask in ends if not mask[empty]) for empty in range(4)] for d in range(16)])

budget=50
width=323
lengths=[]
for pattern in product(range(len(types)),repeat=4):
    c=[types[t][1] if t!=7 else 0 for t in pattern]
    dense=sum((t==7)<<g for g,t in enumerate(pattern))
    total=sum(c)
    meta,order=min((max(total-c[g]+M[dense][g] for g in range(4)),ix)
                   for ix,M in enumerate(bounds))
    limit=min(width-320+sum(savings[t] for t in pattern),budget-meta)
    assert limit>0
    lengths.append((limit,pattern,order))
assert max(x[0] for x in lengths)<=47
assert sum(1<<(47-n) for n,_,_ in lengths)==273056398129*(1<<9)
assert 273056398129<274877906944

codes={}
decode={}
word,previous=-1,0
for length,pattern,order in sorted(lengths):
    word=(word+1)<<(length-previous)
    assert word<1<<length
    prefix=format(word,f'0{length}b')
    codes[pattern]=(prefix,order)
    decode[prefix]=(pattern,order)
    previous=length

def frequencies(g,order):
    return sorted((f for f in range(64) if S.group(f)==g),key=order.__getitem__)

def store(spectrum):
    sparse=[tuple(spectrum[f] for f in frequencies(g,sparse_order)) for g in range(4)]
    pattern=[]
    for vals in sparse:
        sites=tuple(j for j,v in enumerate(vals) if v==32)
        k=len(sites)
        if k>=5:
            pattern.append(7)
        elif k==3:
            r=support[3].index(sites)
            pattern.append(3 if r<512 else 4 if r<544 else 5)
        else:
            pattern.append(k if k<3 else 6)
    prefix,order=codes[tuple(pattern)]
    packed=prefix
    for g,t in enumerate(pattern):
        k,b,start=types[t]
        values=tuple(spectrum[f] for f in frequencies(g,orders[order])) if t==7 else sparse[g]
        sites=tuple(j for j,v in enumerate(values) if v==32)
        if t==7:
            header=''.join(str(int(j in sites)) for j in range(16))
        elif b:
            header=format(support[k].index(sites)-start,f'0{b}b')
        else:
            header=''
        payload=header+''.join(format(v,'05b') for v in values if v!=32)
        assert len(payload)<=80-savings[t]
        packed+=payload.ljust(80-savings[t],'0')
    assert len(packed)<=width
    return packed.ljust(width,'0')

def answer(bits,mask):
    prefix=''
    while prefix not in decode:
        prefix+=bits[len(prefix)]
    pattern,order=decode[prefix]
    pointer=reads=len(prefix)
    selected={}
    for g,t in enumerate(pattern):
        k,b,start=types[t]
        which=orders[order] if t==7 else sparse_order
        need=buckets[mask][g]
        if need:
            if t==7:
                n=max(which[f] for f in need)+1
                sites=tuple(j for j,v in enumerate(bits[pointer:pointer+n]) if v=='1')
                reads+=n
            elif b:
                r=int(bits[pointer:pointer+b],2)+start
                sites=support[k][r]
                reads+=b
            else:
                sites=()
            for f in need:
                j=which[f]
                if j in sites:
                    selected[f]=32
                else:
                    x=pointer+b+5*(j-sum(s<j for s in sites))
                    selected[f]=int(bits[x:x+5],2)
                    reads+=5
        pointer+=80-savings[t]
    assert reads<=budget+40
    return tuple(selected[f] for f in S.selected(mask)),reads

if __name__=='__main__':
    print('4096 prefix classes, exact Kraft ratio 273056398129/274877906944, state 323 and metadata 50')
