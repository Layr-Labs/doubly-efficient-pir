from functools import lru_cache
from random import Random

from replay import contains, elimination, generator, union_omissions, walsh
from coordinate_bins_replay import low_bit_order, metadata, move_frequency, option, physical
from joint_binned_replay import choose_joint


@lru_cache(maxsize=1024)
def optimal_omission(q,d):
    old,F,L,cols=union_omissions(q,d)
    code,raw=generator(q,d)
    spans={f:elimination((col for j,col in enumerate(cols) if f>>j&1),d)
           for f in sorted(raw)}
    weights={f:1<<len(span) for f,span in spans.items()}
    scores=[sum(weights.values())]
    for word in code[1:]:
        available=((1<<q)-1)^word
        f=available
        total=0
        while True:
            total+=weights[f]
            if not f:
                break
            f=(f-1)&available
        scores.append(total)
    assert sum(scores)==L<<d
    transformed=walsh(scores,1<<(q+d+1))
    assert all(value%(1<<d)==0 for value in transformed)
    misses=tuple(value>>d for value in transformed)
    assert misses[0]==L and misses[old]==L-len(F)
    least=min(misses)
    chosen=old if misses[old]==least else misses.index(least)
    removed=tuple(f for f,span in spans.items() if not contains(span,chosen))
    assert chosen and len(removed)==L-least and removed[0]==0
    return chosen,removed,misses


@lru_cache(maxsize=1024)
def optimal_binned_option(q,b,d):
    old,details=option(q,b,d)
    if not d:
        return old,details
    z,F,_=optimal_omission(q,d)
    inherited,_,L,cols=union_omissions(q,d)
    if z==inherited:
        return old,details
    h=min(q,b)
    M=1<<q
    K=M>>d
    identity=tuple(range(q))
    order,low_rank=low_bit_order(cols,h,d)
    best=old
    terms=details
    for perm,A in ((identity,len(elimination(cols[:h],d))),(order,low_rank)):
        removed=tuple(sorted(move_frequency(f,perm) for f in F))
        J=min(1<<(q-h),K>>(h-A))
        full,widths=metadata(q,h,removed)
        T=b*(L+K)+h*J+min(J,full)
        R=b*(M-len(F))+(h+1)*full+sum(widths.values())
        bill=(T,old[1],R)
        if T<=old[0] and R<=old[2] and bill<best:
            best=bill
            terms=perm,A,z,removed,L,tuple(cols[i] for i in perm)
    return best,terms


def compare(n):
    _,starting,plan=choose_joint(n)
    if not plan:
        return starting,starting,plan
    b,ranks=plan
    tail=n%b
    upload=2*max((q for q,d in ranks if d),default=0)
    old=[tail,tail+upload,0]
    new=old.copy()
    for q,d in ranks:
        a,_=option(q,b,d)
        v,_=optimal_binned_option(q,b,d)
        for j in range(3):
            old[j]+=a[j]
            new[j]+=v[j]
    assert all(a>=b for a,b in zip(old,new,strict=True))
    return tuple(old),tuple(new),plan


def verify_scores():
    charts=scores=strict=0
    for q in range(2,15):
        for d in range(1,min(5,q)+1):
            if ((1<<d)-1)*3**q>=1<<(2*q):
                continue
            z,F,score=optimal_omission(q,d)
            old,inherited,L,cols=union_omissions(q,d)
            _,E=generator(q,d)
            expected=[0]*(1<<d)
            for f in E:
                span={0}
                for j,col in enumerate(cols):
                    if f>>j&1:
                        span|={u^col for u in span}
                for t in span:
                    expected[t]+=1
            assert tuple(expected)==score
            assert len(F)==L-min(expected)>=len(inherited)
            assert z==old or score[z]<score[old]
            charts+=1
            scores+=len(score)
            strict+=z!=old
    print('exact bin omission independent charts, scores and strict choices',charts,scores,strict)


if __name__=='__main__':
    verify_scores()
    n=262145
    old,new,_=compare(n)
    assert old==(37169,38325,250389) and new==(37169,38325,246864)
    physical(n,Random(91831),compare,optimal_binned_option)
    for n in (1048577,1179649,1441793,2097153,2359297,3145729):
        old,new,_=compare(n)
        if new<old:
            print('exact binned syndrome real witness',n,old,new)
    strict=0
    for n in range(65536,131072,389):
        old,new,_=compare(n)
        strict+=new[2]<old[2]
    print('exact binned syndrome samples and strict state',len(range(65536,131072,389)),strict)
