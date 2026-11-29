from functools import lru_cache

from compact_adaptive_syndrome_replay import WIDTHS, compare as incumbent, physical, prices, subcubes
from compact_exact_state_replay import code, span


ROWS = {15:(8,14,6,1536,863,940)}


def chart(columns,d,selector,z0,z1,static):
    words,E,_=subcubes(columns,d,z0)
    remaining=columns[:selector]+columns[selector+1:]
    _,_,F0=subcubes(remaining,d,z0)
    _,_,F1=subcubes(remaining,d,z1)
    _,_,F2=subcubes(remaining,d,z1^columns[selector])
    low=(1<<selector)-1
    omitted=tuple(sorted((f&low)|((f&~low)<<1)|(v<<selector)
                         for v,other in enumerate((F1,F2)) for f in F0&other))
    return columns,words,E,omitted,z0,z1,static


@lru_cache(maxsize=2)
def main_chart(q):
    j,z0,z1,raw,static,omitted = ROWS[q]
    columns,_,_,_,fixed=code(q,4,False)
    result=chart(columns,4,j,z0,z1,len(fixed))
    assert (len(result[2]),len(fixed),len(result[3]))==(raw,static,omitted)
    assert len(span(columns))==16
    return result


def same_caps(n):
    _, before, _ = incumbent(n)
    best=before
    selected=None
    for q in ROWS:
        b,tail=divmod(n,1<<q)
        if tail or b not in WIDTHS:
            continue
        for t in (0,*range(2,min(7,q-b)+1)):
            candidate=prices(b,q,main_chart(q),t)
            if candidate<best and all(x<=y for x,y in zip(candidate,before,strict=True)):
                best,selected=candidate,(b,q,t,ROWS[q][0],len(main_chart(q)[3]))
    return before,best,selected


def explicit():
    checked=0
    for q,(j,z0,z1,_,_,_) in ROWS.items():
        columns,_,_,F,*_=main_chart(q)
        omit=[]
        for f in range(1<<q):
            W=span(c for k,c in enumerate(columns) if k!=j and f>>k&1)
            z=z1^(columns[j] if f>>j&1 else 0)
            if z0 not in W and z not in W:
                omit.append(f)
            checked+=1
        assert tuple(omit)==F
    return checked


def local_cases():
    examples=[]
    for full,q,b,t in ((15,11,6,4),):
        j,z0,z1,*_=ROWS[full]
        columns=main_chart(full)[0][:q]
        assert len(span(columns))==16
        examples.append((q,b,t,j,chart(columns,4,j,z0,z1,0)))
    return physical(examples,required=(6,14))


if __name__=='__main__':
    print('offset adaptive syndrome explicit frequencies',explicit())
    print('offset adaptive syndrome physical retrievals, deficient masks and fields',*local_cases())
    counts=[0,0,0]
    samples=sorted({b<<q for b in WIDTHS for q in ROWS})
    for n in samples:
        before,best,selected=same_caps(n)
        assert all(x<=y for x,y in zip(best,before,strict=True))
        for i in range(3):
            counts[i]+=best[i]<before[i]
        if selected:
            print('offset adaptive syndrome complete witness',n,before,best,selected)
    assert counts[0] and counts[2]
    print('offset adaptive syndrome sample and strict T/C/S',len(samples),*counts)
