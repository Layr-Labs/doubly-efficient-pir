from atlas_moments import certificate_cli, verify_native

from functools import lru_cache
from pathlib import Path

import extended_coset_replay as combined
import remote_atlas_replay as previous
import replay as a


@lru_cache(maxsize=1)
def row():
    q,d,W,*columns=map(int,Path(__file__).with_name('dimension166-columns.txt').read_text().split())
    assert (q,d,len(columns))==(166,34,166)
    assert all(0<=col<1<<d for col in columns) and a.rank(columns)==d
    A=a.rank(columns[:11])
    assert A==6 and W<=8*3**(q//2)
    return q,d,W,A


def choose(n):
    _,old,_=previous.choose(n)
    best=old
    mode=None
    q,d,W,A=row()
    for b in range(12,24):
        option=combined.offer(n,q,b,d,W,A)
        if option is not None and option[1]<=old[1] and option<best:
            best,mode=option,(q,b)
    assert best[0]<=old[0] and best[1]<=old[1] and best[2]<=n+(n+999)//1000+100
    return old,best,mode


if __name__=='__main__':
    verify_native(certificate_cli())
    assert a.physical_small()==5460
    q,_,_,_=row()
    M=1<<q
    total=0
    for b in range(12,24):
        for delta in (-M//1024,-1,0,1,M//4):
            old,new,mode=choose(b*M+delta)
            assert mode==(q,b) and new[0]<old[0] and new[1]<old[1]
            total+=1
    print('dimension166 exact strict T/C and addressed coset fixture',total,5460)
    print('dimension166 pure width-twelve cube prices',*choose(12*M))
