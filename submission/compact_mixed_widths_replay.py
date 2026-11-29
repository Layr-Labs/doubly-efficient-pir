from collections import Counter
from functools import lru_cache
from random import Random

import replay as old
from all_compact_ranks_replay import WIDTHS
from compact_deeper_bins_replay import deeper
from compact_exact_state_replay import code, decode, encode, packet, parity, sign
from compact_rank_frontier_replay import frontier
from compact_width_nineteen_replay import compare as incumbent


widths=(*WIDTHS,19)


def offer(n,b0,b1,cap):
    q=(n//b0).bit_length()-1
    if not 5<=q<=20:
        return None
    remaining=n-b0*(1<<q)
    words,tail=divmod(remaining,b1)
    if words.bit_length()>21:
        return None
    parts=[(q,b0)] + [(j,b1) for j in range(words.bit_length()) if words>>j&1]
    parts.sort(reverse=True)
    front={False:{(tail,tail,0):()}}
    for dim,b in parts:
        next={False:{},True:{}}
        for (t,c,r),mode in deeper(b,dim):
            coded=mode is not None
            for seen,table in front.items():
                target=next[seen or coded]
                wire=c+(2*dim if coded and not seen else 0)
                for (T,C,R),path in table.items():
                    now=(T+t,C+wire,R+r)
                    if all(x<=y for x,y in zip(now,cap,strict=True)):
                        target[now]=path+((dim,b,mode),)
        front={seen:dict(frontier(table)) for seen,table in next.items() if table}
        if not front:
            return None
    return min(((price,parts) for table in front.values() for price,parts in table.items()),
               key=lambda x:x[0],default=None)



@lru_cache(maxsize=64)
def compare(n):
    _,prior,_=incumbent(n)
    best=prior
    selected=None
    for b in widths:
        for c in widths:
            if b==c:
                continue
            result=offer(n,b,c,prior)
            if result is not None and result[0]<best:
                best,selected=result[0],(b,c,result[1])
    return prior,best,selected


def check_shared():
    rng=Random(89010)
    states=[]
    for b,q,d in ((6,5,1),(9,7,2)):
        M=1<<q
        Q=(1<<b)+1
        h=min(q,b)
        raw=[rng.randrange(1<<b) for _ in range(M)]
        data=[v if i% (1<<h) else 0 for i,v in enumerate(raw)]
        columns,words,E,z,F=code(q,d,False)
        state,view=encode(old.walsh(data,Q),b,h,F)
        states.append((b,q,d,raw,data,words,E,z,F,view))
    checked=0
    max_dim=max(q for _,q,*_ in states)
    for b,q,d,raw,data,words,E,z,F,view in states:
        Q=(1<<b)+1
        local=(1<<q)-1
        h=min(q,b)
        for i in (0,1,local):
            seen=set()
            for shared_x in range(1<<max_dim):
                shared_y=shared_x^i
                seen.add(shared_y)
                x,y=shared_x&local,shared_y&local
                assert x^y==i
                if i%(1<<h)==0 or len({w&y for w in words})<1<<d:
                    if i%(1<<h):
                        assert y in E
                        recovered=raw[x^y]
                    else:
                        recovered=raw[i]
                else:
                    finder=view()
                    ids=[f for f in range(1<<q) if
                         all(parity(f,word&y)==parity(z,a) for a,word in enumerate(words))]
                    fields=[finder(f)[0] for f in ids]
                    frames=[fields[k:k+(1<<(b-1))] for k in range(0,len(fields),1<<(b-1))]
                    transmitted=[v for chunk in frames for v in decode(packet(chunk,b),b,len(chunk))]
                    value=sum(sign(i,f)*v for f,v in zip(ids,transmitted,strict=True))
                    value*=pow(len(ids),-1,Q)
                    for a,w in enumerate(words[1:],1):
                        offset=y&(local^w)
                        assert offset in E
                        value-=sign(z,a)*data[x^offset]
                    recovered=value%Q
                assert recovered==raw[i]
                checked+=1
            assert len(seen)==1<<max_dim
    return checked,max_dim


if __name__=='__main__':
    print('mixed compact physical shared retrievals and largest upload dimension',*check_shared())
    samples=set(range(317,400000,11491))
    samples.update(b*(1<<q)+off for b in (6,8,11,14,19)
                   for q in (13,16,18,20) for off in (-1,17,9191))
    samples.update((65535,524289,1048577,4980736,8388608))
    wins=Counter()
    counts=[0,0,0]
    for n in sorted(samples):
        prior,best,selected=compare(n)
        assert all(a<=b for a,b in zip(best,prior,strict=True))
        if selected:
            wins[selected[:2]]+=1
        for i in range(3):
            counts[i]+=best[i]<prior[i]
    assert all(counts)
    print('mixed compact sample and strict T/C/S',len(samples),*counts)
    print('mixed compact selected pairs',tuple(sorted(wins.items())))
    for n in (46281,49151,65535,1048577,4980736):
        print('mixed compact actual witness',n,*compare(n))
