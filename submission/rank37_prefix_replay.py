from atlas_moments import certificate_cli, verify_native

from functools import lru_cache
from pathlib import Path

import rank37_outer_replay as previous
import extended_coset_replay as a
import replay as core


@lru_cache(maxsize=1)
def rows():
    result={}
    for record in Path(__file__).with_name('rank37-prefix-columns.txt').read_text().splitlines():
        q,d,W,*cols=map(int,record.split())
        if not (q in (180,181,182,183) and 1<=d<=37 and len(cols)==q and
                all(0<=c<1<<d for c in cols) and core.rank(cols)==d):
            continue
        A=core.rank(cols[:11])
        if d-A<=q-11 and W<=8*3**(q//2):
            result[q]=(d,W,A)
    return result


def choose(n):
    _,old,_=previous.choose(n)
    best=old
    selected=None
    for q,(d,W,A) in rows().items():
        for b in range(12,24):
            offer=a.offer(n,q,b,d,W,A)
            if offer is not None and offer[1]<=old[1] and offer<best:
                best=offer
                selected=(q,b)
    assert best[0]<=old[0] and best[1]<=old[1] and best[2]<=n+(n+999)//1000+100
    return old,best,selected


def workload():
    table=rows()
    assert list(table)==[180,181,182,183]
    assert all(v[2]==6 for v in table.values())
    assert core.physical_small()==5460
    print('rank37 extended prefix atlas addressed coset cases',5460)
    seen=set()
    for q in table:
        M=1<<q
        sample=probes=communication=0
        witness=None
        for b in range(12,24):
            for delta in (-M//1024,-1,0,1,M//4):
                old,new,selected=choose(b*M+delta)
                sample+=1
                probes+=new[0]<old[0]
                communication+=new[1]<old[1]
                if selected:
                    seen.add(selected[0])
                if delta==0 and selected and witness is None:
                    witness=b,old,new,selected
        print('rank37 extended prefix atlas strict T/C',q,sample,probes,communication)
        if witness:
            print('rank37 extended prefix atlas pure cube witness',q,*witness)
    assert seen==set(table)


if __name__=='__main__':
    verify_native(certificate_cli())
    workload()
