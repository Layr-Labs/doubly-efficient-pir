from collections import Counter
from functools import lru_cache

from compact_deeper_bins_replay import deeper
from compact_exact_state_replay import verify_physical
from compact_rank_frontier_replay import frontier
from compact_span_counts_replay import WIDTHS, head_prices, quote
from compact_span_joint_rows_replay import compare as incumbent, frozen_rows


SUFFIX_WIDTHS = (6,8,10,12,15)
MAX_SUFFIX_DIMENSION = 20


@lru_cache(maxsize=128)
def suffix_prices(length,width):
    words,tail = divmod(length,width)
    if words.bit_length() > MAX_SUFFIX_DIMENSION+1:
        return ()
    states = {(tail,tail,0):()}
    for q in reversed(range(words.bit_length())):
        if not words>>q&1:
            continue
        offers = {(T+t,C+c,R+r):path+((q,mode),)
                  for (T,C,R),path in states.items()
                  for (t,c,r),mode in deeper(width,q)}
        states = dict(frontier(offers))
    return tuple((price,path) for price,path in states.items()
                 if any(mode is not None for _,mode in path))


@lru_cache(maxsize=32)
def heads(b,q):
    offers = list(head_prices(b,q))
    for index,row in enumerate(frozen_rows().get(q,())):
        for t in range(max(5,q-b-9),min(11,q-b)+1):
            offers.append((quote(b,q,6,row,t),(b,q,6,'fixed',t,index,*row[1:])))
    return tuple(offers)


def compare(n):
    _, before, _ = incumbent(n)
    best = before
    selected = None
    for b in WIDTHS:
        q = (n//b).bit_length()-1
        if not 25 <= q <= 30:
            continue
        length = n-(b<<q)
        if length < 1:
            continue
        eligible = [(quote,mode) for quote,mode in heads(b,q)
                    if all(a<=i for a,i in zip(quote,before,strict=True))]
        if not eligible:
            continue
        for width in SUFFIX_WIDTHS:
            for suffix,path in suffix_prices(length,width):
                for head,mode in eligible:
                    price = tuple(a+s for a,s in zip(head,suffix,strict=True))
                    if price<best and all(a<=i for a,i in zip(price,before,strict=True)):
                        best,selected = price,(mode,length,width,path)
    return before,best,selected


def verify_masks():
    dimensions = (7,5,2)
    checks = 0
    for target_q in dimensions:
        for index in range(1<<target_q):
            observed = Counter()
            for x in range(1<<max(dimensions)):
                y = x^index
                observed[y] += 1
                for q in dimensions:
                    mask = (1<<q)-1
                    assert (x&mask)^(y&mask) == index&mask
                checks += 1
            assert observed == Counter(range(1<<max(dimensions)))
    return checks


if __name__=='__main__':
    print('compact coded suffix full shared-mask cases',verify_masks())
    verify_physical(((6,9,3,False),(8,13,4,True)),mask_trials=6)
    counts = [0,0,0]
    samples = {(b<<q)+off for b,q in ((15,25),(10,26),(12,26))
               for off in (131072,163840,196608,229376,262144,294912,327680)}
    for n in sorted(samples):
        before,best,selected = compare(n)
        assert all(x<=y for x,y in zip(best,before,strict=True))
        for i in range(3):
            counts[i] += best[i]<before[i]
        print('compact coded suffix complete witness',n,before,best,selected)
    assert all(counts)
    print('compact coded suffix sample and strict T/C/S',len(samples),*counts)
