from atlas_moments import certificate_cli, verify_native

from functools import lru_cache
from math import comb
from random import Random

import duplicate_mass_replay as previous
import extended_coset_replay as expanded
import remote_atlas_replay as remote
import replay as a


def generator_histogram(columns):
    h=len(columns)
    counts=[0]*(h+1)
    for mask in range(1<<h):
        counts[a.rank([v for j,v in enumerate(columns) if mask>>j&1])]+=1
    return tuple(counts)


@lru_cache(maxsize=8)
def kernel_histogram(check,t):
    h=len(check)
    counts=[0]*(h+1)
    for mask in range(1<<h):
        codim=a.rank([v for j,v in enumerate(check) if not (mask>>j&1)])
        counts[mask.bit_count()-t+codim]+=1
    return tuple(counts)


def combine_histograms(histograms,d):
    current=[1]+[0]*max(0,d-2)
    for counts in histograms:
        updated=[0]*len(current)
        for i,value in enumerate(current):
            if not value:
                continue
            for j,other in enumerate(counts[:len(current)-i]):
                updated[i+j]+=value*other
        current=updated
    return sum(total*((1<<(d-r))-2) for r,total in enumerate(current)) if d>=2 else 0


@lru_cache(maxsize=2048)
def generic_kernel_deduction(q,d,choice):
    t=choice
    checks=tuple(range(4,16)) if t==4 else a.PREFIX_MENU[t][0]
    hist=kernel_histogram(checks,t)
    tail=tuple(comb(q-12,i) for i in range(min(q-12,d-2)+1))
    return combine_histograms((hist,tail),d)


@lru_cache(maxsize=128)
def exact_atlas_deduction(columns,d):
    h=11
    suffix=columns[h:]
    groups=[columns[:h],*(suffix[i:i+12] for i in range(0,len(suffix),12))]
    return combine_histograms((generator_histogram(group) for group in groups),d)


def select(n):
    _,_,mode=remote.choose(n)
    entries=remote.remote_rows()
    if mode is None:
        _,_,mode=expanded.choose(n)
        entries=expanded.extra_rows()
    if mode is None:
        entries=expanded.existing_rows()
        _,_,mode=a.final_coset_prices(n,entries)
    return mode,entries


def compare(n):
    _,old,cubes=previous.compare(n)
    mode,entries=select(n)
    extra=0
    for i,(b,q,d,h,A) in enumerate(cubes):
        if d<2:
            continue
        baseline=previous.duplicate_floor(q,d,h,A)
        if i==0 and mode is not None:
            assert mode==(q,b) and h==11
            pick=exact_atlas_deduction(tuple(entries[q][2]),d)
        elif h==12:
            _,_,menu=a.prefixed_menu_prices(q)
            _,_,single=a.prefixed_prices(q)
            t=menu[0] if menu is not None else (4 if single is not None else None)
            pick=generic_kernel_deduction(q,d,t) if t else baseline
        else:
            pick=baseline
        assert pick>=baseline
        extra+=b*(pick-baseline)
    return old,(old[0]-extra,old[1]-extra,old[2])


def verify():
    rng=Random(745912)
    charts=masks=0
    for q in range(1,10):
        for d in range(min(5,q)+1):
            cols=[1<<i for i in range(d)]
            cols.extend(rng.randrange(1<<d) for _ in range(q-d))
            rng.shuffle(cols)
            for h in range(q+1):
                a0=a.rank(cols[:h])
                predicted=combine_histograms((generator_histogram(cols[:h]),generator_histogram(cols[h:])),d)
                old=previous.duplicate_floor(q,d,h,a0)
                total=0
                for mask in range(1<<q):
                    R=a.rank([v for i,v in enumerate(cols) if mask>>i&1])
                    assert R<=d
                    total+=max((1<<(d-R))-2,0)
                    masks+=1
                assert old<=predicted<=total
                charts+=1

    for t,check in [(4,tuple(range(4,16))),
                    *((t,cols) for t,(cols,_) in a.PREFIX_MENU.items())]:
        Hrows=[sum(((c>>j)&1)<<i for i,c in enumerate(check)) for j in range(t)]
        words=[u for u in range(1<<len(check)) if all(not (u&row).bit_count()%2 for row in Hrows)]
        hist=[0]*(len(check)+1)
        for S in range(1<<len(check)):
            count=len({u&S for u in words})
            hist[count.bit_length()-1]+=1
        assert tuple(hist)==kernel_histogram(check,t)
        charts+=1
    print('projected rank direct chart and mask comparisons',charts,masks)


if __name__=='__main__':
    verify_native(certificate_cli())
    verify()
    strict=0
    lengths=set(range(2,262144,389))
    lengths.update((b<<q)+delta for q in (24,37,157,161,164,165,169) for b in (12,13,19)
                   for delta in (-1,0,1,917))
    for n in sorted(lengths):
        old,new=compare(n)
        assert all(x<=y for x,y in zip(new,old,strict=True))
        strict+=new[0]<old[0]
    assert strict
    print('exact projected rank pricing sample and strict T/C',len(lengths),strict)
    for n in (12<<24,12<<165,13<<169):
        old,new=compare(n)
        assert new[0]<old[0]
        print('projected rank tight price witness',n,old,new)
