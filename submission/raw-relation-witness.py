from collections import Counter
from functools import cache
from itertools import combinations
from math import comb, isqrt, prod
from pathlib import Path
import runpy

here=Path(__file__).parent
source=runpy.run_path(str(here/'raw-quotient-witness.py'))
members, enlarge, generator, lower_masks, partition, class_order = (
    source[key] for key in ('members','enlarge','generator','lower_masks','pivot_partition','class_order')
)


def relations(types, maximum):
    piv = {}
    found = []
    for j, col in enumerate(types):
        selection = 1 << j
        while col:
            lead = col.bit_length()-1
            old = piv.get(lead)
            if old is None:
                piv[lead] = (col,selection)
                break
            v, s = old
            col ^= v
            selection ^= s
        if not col:
            found.append(selection)
    all_relations = set(found)
    all_relations.update(a ^ b for a,b in combinations(found,2))
    candidates = sorted(all_relations,key=lambda x:(x.bit_count(),x))
    selected = []
    span = {0}
    for rel in candidates:
        if rel in span:
            continue
        selected.append(rel)
        if len(selected) == maximum:
            break
        span |= {x^rel for x in span}
    return selected


@cache
def subspaces(r):
    all_sp={frozenset((0,))}
    for u in range(1,1 << r):
        all_sp.update(s | {v^u for v in s} for s in tuple(all_sp))
    order=sorted(all_sp,key=lambda s:(-len(s),tuple(sorted(s))))
    return [(x,[i for i,y in enumerate(order[:j]) if x<y]) for j,x in enumerate(order)]


def exact_relation_bounds(weights, rows, k):
    t = len(rows)
    lengths = min(len(weights),k+t-1)+1
    subspace_shapes = subspaces(t)
    rel = [0]*(1 << t)
    for j in range(1,1 << t):
        v = j & -j
        rel[j] = rel[j^v] ^ rows[v.bit_length()-1]
    cap = [None]*len(subspace_shapes)
    lower = duplicate = 0
    for i, (subspace, incl) in enumerate(subspace_shapes):
        must = 0
        for j in subspace:
            must |= rel[j]
        poly = [0]*lengths
        need=must.bit_count()
        if need < lengths:
            poly[need] = prod(weights[j] for j in members(must))
            for j, r in enumerate(weights):
                if must & (1 << j):
                    continue
                for w in range(lengths-1,need,-1):
                    poly[w] += r*poly[w-1]
        for j in incl:
            poly = [a-b for a,b in zip(poly,cap[j])]
        assert all(w>=0 for w in poly)
        cap[i] = poly
        null = len(subspace).bit_length()-1
        for j, count in enumerate(poly):
            defect = k-j+null
            if defect >= 1:
                lower += count
                duplicate += ((1 << defect)-2)*count
    return lower, duplicate


def trial(p, h, c, d):
    cols=generator(p,h,c,d)
    a=(7*p+15)//16
    hi,lo=partition(cols,d,a)
    classes=class_order(hi,lo,d,d-isqrt(p)-1)
    ort=[sum(1<<v for v in range(1,1<<d) if (v&w).bit_count()%2==0) for w in range(1<<d)]
    raw=[1<<sum(not (v&w).bit_count()%2 for w in lo) for v in range(1<<d)]
    maximum=3
    masks=lower_masks(d)
    budget=1<<(25*p//32)
    remaining=budget
    cutoff=False
    unresolved=[]
    counts=[0,0,0]
    savings=0
    for _,n,space in classes:
        entries=tuple(members(space))
        groups=Counter(min(w^v for v in entries) for w in lo)
        zeros=groups.pop(0,0)
        types=sorted(groups)
        k=d+1-len(entries).bit_length()
        relation=relations(types,maximum)
        allowed=ort[0]
        generated=1
        for w in entries:
            z=enlarge(generated,w,masks)
            if z!=generated:
                allowed &= ort[w]
                generated=z
        rep=sum(raw[v] for v in members(allowed))>>zeros
        weights=[(1<<groups[w])-1 for w in types]
        L,D=exact_relation_bounds(weights,relation,k)
        U=min(1<<(len(lo)-zeros),rep-D)
        L0,D0=exact_relation_bounds(weights,[],k)
        U0=min(1<<(len(lo)-zeros),rep-D0)
        assert L>=L0 and U<=U0 and U>=L
        if U==L:
            counts[0]+=1
        elif not cutoff and (1<<len(types))<=remaining:
            remaining-=1<<len(types)
            counts[1]+=1
        else:
            cutoff=True
            counts[2]+=1
            unresolved.append(U-L+1)
            savings+=n*((U0-U)<<zeros)
    bits=sum((prod(unresolved[j:j+p])-1).bit_length() for j in range(0,len(unresolved),p))
    result = (counts, budget-remaining, bits, savings)
    print((p,h,c,d), result, flush=True)
    return result


if __name__=='__main__':
    assert trial(46,6,3,10) == ([0,1415,0],31178358784,0,0)
    assert trial(56,12,6,12) == ([0,5431,9150],8795824586752,233629,3173994850)
