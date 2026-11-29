from atlas_moments import certificate_cli, verify_native

from functools import lru_cache
from math import comb
from random import Random

import replay as core
import extended_coset_replay as expanded
import remote_atlas_replay as remote


@lru_cache(maxsize=4096)
def duplicate_floor(q,d,h,A):
    if d<2:
        return 0
    total=0
    for low in range(h+1):
        low_rank=min(A,low)
        for high in range(min(q-h,d-low_rank-2)+1):
            guaranteed_rank=low_rank+high
            total+=comb(h,low)*comb(q-h,high)*((1<<(d-guaranteed_rank))-2)
    return total


def geometry(n):
    _,prior,mode=remote.choose(n)
    rows=remote.remote_rows()
    if mode is None:
        _,_,mode=expanded.choose(n)
        rows=expanded.extra_rows()
    if mode is None:
        _,_,mode=core.final_coset_prices(n,expanded.existing_rows())
        rows=expanded.existing_rows()
    tail=n
    heads=[]
    if mode is not None:
        q,b=mode
        d,_,_,A=rows[q]
        heads.append((b,q,d,11,A))
        tail=max(0,n-(b<<q))
    words=tail//core.WIDTH
    for q in range(words.bit_length()):
        if words>>q&1:
            d,A=core.default_coset_params(q)
            h=min(12,q)
            heads.append((core.WIDTH,q,d,h,min(d,h) if A is None else A))
    return prior,heads


def compare(n):
    old,cubes=geometry(n)
    saved=sum(b*duplicate_floor(q,d,h,A) for b,q,d,h,A in cubes)
    assert saved<=min(old[:2])
    new=old[0]-saved,old[1]-saved,old[2]
    return old,new,cubes


def verify_mass():
    rng=Random(874965122)
    charts=masks=strict=0
    for q in range(1,10):
        for d in range(min(5,q)+1):
            for h in range(q+1):
                columns=[1<<i for i in range(d)]
                columns+= [rng.randrange(1<<d) for _ in range(q-d)]
                rng.shuffle(columns)
                A=core.rank(columns[:h])
                W=E=deduction=0
                for y in range(1<<q):
                    r=core.rank([v for j,v in enumerate(columns) if y>>j&1])
                    multiplicity=(1<<(d-r))-1
                    W+=multiplicity
                    E+=multiplicity>0
                    k=min(A,(y&((1<<h)-1)).bit_count())+(y>>h).bit_count()
                    saving=(1<<(d-k))-2 if k+2<=d else 0
                    assert saving<=max(0,multiplicity-1)
                    deduction+=saving
                    masks+=1
                assert duplicate_floor(q,d,h,A)==deduction<=W-E
                assert duplicate_floor(q,d,0,0)<=deduction
                strict+=deduction>0
                charts+=1
    print('duplicate mass finite charts, masks and strict',charts,masks,strict)


if __name__=='__main__':
    verify_native(certificate_cli())
    verify_mass()
    improved=0
    lengths=set(range(2,262144,389))
    lengths.update((b<<q)+d for q in (37,157,161,164,165,169) for b in (12,13,19) for d in (-1,0,1,917))
    for n in sorted(lengths):
        old,new,_=compare(n)
        assert old[0]-new[0]==old[1]-new[1] and old[2]==new[2]
        improved+=old[0]>new[0]
    assert improved
    print('duplicate mass sample and strict T/C prices',len(lengths),improved)
    for n in (12<<24,12<<37,12<<165,13<<169):
        old,new,cubes=compare(n)
        assert new[0]<old[0]
        print('duplicate mass witness',n,old,new,cubes)
