from collections import Counter
from random import Random

from compact_span_counts_replay import compare as incumbent, head_prices, physical
from compact_span_counts_replay import MAX_DIMENSION, MIN_DIMENSION, WIDTHS


def compare(n):
    _, before, _ = incumbent(n)
    best = before
    selected = None
    for b in WIDTHS:
        q = (n//b).bit_length()-1
        if not MIN_DIMENSION <= q <= MAX_DIMENSION:
            continue
        tail = n-b*(1<<q)
        if not tail:
            continue
        for (T,C,R),mode in head_prices(b,q):
            candidate = T+tail,C+tail,R
            if candidate<best and all(x<=y for x,y in zip(candidate,before,strict=True)):
                best,selected = candidate,(mode,tail)
    return before,best,selected


def verify_tail():
    rng = Random(147291)
    q,b,s = 5,6,13
    head_bits = b*(1<<q)
    database = [rng.getrandbits(1) for _ in range(head_bits+s)]
    tail = database[head_bits:]
    checked = 0
    for i in range(head_bits+s):
        shift = i//b if i<head_bits else 0
        pairs = [(x,x^shift) for x in range(1<<q)]
        assert Counter(x for x,_ in pairs) == Counter(y for _,y in pairs)
        if i<head_bits:
            assert all((x^y)==i//b for x,y in pairs)
        else:
            assert all(tail[i-head_bits]==database[i] for _ in pairs)
        checked += len(pairs)
    return checked


if __name__=='__main__':
    print('compact raw tail marginal and recovery branches',verify_tail())
    physical()
    samples = {b*(1<<q)+delta for b,q in ((15,25),(10,26),(12,26),(10,29),(12,30))
               for delta in (1,1024,65535,1<<20,1<<23)}
    counts = [0,0,0]
    for n in sorted(samples):
        before,best,selected=compare(n)
        assert all(x<=y for x,y in zip(best,before,strict=True))
        for i in range(3):
            counts[i] += best[i]<before[i]
        print('compact raw tail complete witness',n,before,best,selected)
    assert all(counts)
    print('compact raw tail sample and strict T/C/S',len(samples),*counts)
