"""Exact class and packet budget replay for two finite component codes."""

from collections import Counter
from math import comb, isqrt, prod
from pathlib import Path
import runpy

source = runpy.run_path(str(Path(__file__).with_name("raw-span-witness.py")))
enlarge = source["enlarge"]
generator = source["generator"]
lower_masks = source["lower_masks"]
volume = source["volume"]
pivot_partition = source["pivot_partition"]


def members(bits):
    while bits:
        one = bits & -bits
        yield one.bit_length()-1
        bits ^= one


def class_order(high, low, d, max_rank):
    masks = lower_masks(d)
    entries = {1: (1, 0)}
    for j, col in enumerate(high):
        nxt = dict(entries)
        for span, (count, first) in entries.items():
            grew = enlarge(span, col, masks)
            if grew.bit_count() > 1 << max_rank:
                continue
            n, prev = nxt.get(grew, (0, 1 << len(high)))
            nxt[grew] = (n+count, min(prev, first | (1 << j)))
        entries = nxt
    hard = []
    for s, (number, first) in entries.items():
        complete = s
        for col in low:
            complete = enlarge(complete, col, masks)
        if complete.bit_count() == 1 << d:
            hard.append((first, number, s))
    return sorted(hard)


def polynomial_low_coeffs(quotient, k):
    a = [1] + [0]*(k-1)
    for e in quotient.values():
        r = (1 << e)-1
        for j in range(k-1, 0, -1):
            a[j] += r*a[j-1]
    return a


def class_ranges(classes, low, d):
    masks = lower_masks(d)
    orthogonal = [
        sum(1 << v for v in range(1, 1 << d) if (u & v).bit_count() % 2 == 0)
        for u in range(1 << d)
    ]
    weights = [1 << sum((v & u).bit_count() % 2 == 0 for u in low)
               for v in range(1 << d)]
    for _, _, hi_span in classes:
        chosen = tuple(members(hi_span))
        quotient = Counter(min(c ^ v for v in chosen) for c in low)
        zeros = quotient.pop(0, 0)
        r_dual = orthogonal[0]
        generated = 1
        for u in chosen:
            grew = enlarge(generated, u, masks)
            if grew != generated:
                r_dual &= orthogonal[u]
                generated = grew
        k = d-(len(chosen).bit_length()-1)
        assert r_dual.bit_count() == (1 << k)-1
        repeated = sum(weights[v] for v in members(r_dual))
        assert repeated % (1 << zeros) == 0
        coefficients = polynomial_low_coeffs(quotient, k)
        lower = sum(coefficients)
        duplicate = sum(((1 << (k-j))-2)*coefficients[j] for j in range(k-1))
        upper = min(1 << (len(low)-zeros), (repeated >> zeros)-duplicate)
        assert lower <= upper
        yield len(quotient), upper-lower+1


def verify_case(p, h, c, d, wanted):
    cols = generator(p, h, c, d)
    a = (7*p+15)//16
    q = p-a
    high, low = pivot_partition(cols, d, a)
    classes = class_order(high, low, d, d-isqrt(p)-1)
    count = sum(n for _,n,_ in classes)
    budget = 1 << (25*p//32)
    old = (q+1)*max(0, len(classes)-(budget >> q))
    assert volume(cols,d) < (1 << p)
    duplicate_lower = sum(((1 << (d-j))-2)*comb(p,j) for j in range(d-1))
    assert duplicate_lower >= old

    ranges = list(class_ranges(classes, low, d))
    types = sorted(Counter(m for m,_ in ranges).items())
    spent = known = 0
    unresolved = []
    no_further_enumeration = False
    for order, radix in ranges:
        if radix == 1:
            known += 1
            continue
        cost = 1 << order
        if not no_further_enumeration and spent+cost <= budget:
            spent += cost
            known += 1
        else:
            no_further_enumeration = True
            unresolved.append(radix)
    individual = sum((t-1).bit_length() for t in unresolved)
    packed = sum((prod(unresolved[j:j+p])-1).bit_length()
                 for j in range(0,len(unresolved),p))
    summary = (count,len(classes),known,spent,old,individual,packed)
    print((p,h,c,d), summary, types, flush=True)
    assert summary == wanted


if __name__ == "__main__":
    verify_case(46, 6, 3, 10, (1644, 1415, 1415, 31178358784, 10166, 0, 0))
    verify_case(56,12, 6, 12, (15506,14581,5431,8795824586752,335520,239164,233832))
