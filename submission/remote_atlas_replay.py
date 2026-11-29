from atlas_moments import certificate_cli, verify_native

from functools import lru_cache
from pathlib import Path

import extended_coset_replay as extension
import replay as a


@lru_cache(maxsize=1)
def remote_rows():
    rows={}
    for line in Path(__file__).with_name('remote-columns.txt').read_text().splitlines():
        q,d,W,*columns=map(int,line.split())
        if (q not in (165,169) or not 1<=d<=35 or len(columns)!=q
                or any(not 0<=c<1<<d for c in columns) or a.rank(columns)!=d):
            continue
        A=a.rank(columns[:11])
        if d-A<=q-11:
            rows[q]=(d,W,columns,A)
    return rows


def choose(n):
    _,incumbent,_=extension.choose(n)
    best=incumbent
    selected=None
    for q,(d,W,_,A) in remote_rows().items():
        for b in range(12,24):
            option=extension.offer(n,q,b,d,W,A)
            if option is not None and option[1]<=incumbent[1] and option<best:
                best=option
                selected=q,b
    assert best[0]<=incumbent[0] and best[1]<=incumbent[1]
    assert best[2]<=n+(n+999)//1000+100
    return incumbent,best,selected


def verify():
    rows=remote_rows()
    assert list(rows)==[165,169]
    assert rows[165][0]==34 and rows[169][0]==35
    assert rows[165][-1]==rows[169][-1]==6
    for q in rows:
        M=1<<q
        strict_T=strict_C=0
        witness=None
        for b in range(12,24):
            for delta in (-M//1024,-1,0,1,M//4):
                n=b*M+delta
                old,new,mode=choose(n)
                strict_T+=new[0]<old[0]
                strict_C+=new[1]<old[1]
                if not delta and mode is not None and witness is None:
                    witness=b,old,new
        assert witness and strict_C and strict_T
        print('remote atlas dimension, sample and strict T/C',q,60,strict_T,strict_C)
        print('remote atlas witness dimension, width, prices',q,*witness)


if __name__=='__main__':
    verify_native(certificate_cli())
    assert a.physical_small()==5460
    print('remote atlas uses the addressed coset fixture',5460)
    verify()
