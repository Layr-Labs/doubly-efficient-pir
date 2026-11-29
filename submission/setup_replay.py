from functools import cache
from random import Random

from replay import bits, global_omitted_codec, union_omissions, walsh


def short_signed_table(rows,limb):
    table=[]
    mask=(1<<limb)-1
    for packed in range(1<<(rows*limb)):
        data=[(packed>>(i*limb))&mask for i in range(rows)]
        step=1
        while step<rows:
            for offset in range(0,rows,2*step):
                for j in range(offset,offset+step):
                    a,b=data[j],data[j+step]
                    data[j],data[j+step]=a+b,a-b
            step*=2
        table.append(tuple(data))
    return table


def grouped_walsh(values,width,sign):
    Q=(1<<width)+sign
    words=list(values)
    q=len(words).bit_length()-1
    assert len(words)==1<<q and all(0<=value<Q for value in words)
    limb=3
    mask=(1<<limb)-1
    fields=(width+1+limb-1)//limb
    lookups=0
    for start in range(0,q,2):
        g=min(2,q-start)
        D=1<<g
        table=short_signed_table(D,limb)
        step=1<<start
        for base in range(0,len(words),D*step):
            for offset in range(step):
                indices=[base+offset+j*step for j in range(D)]
                values=[words[j] for j in indices]
                carries=[0]*D
                totals=[0]*D
                for z in range(fields):
                    shift=z*limb
                    vector=sum(((v>>shift)&mask)<<(limb*j) for j,v in enumerate(values))
                    for j,coefficient in enumerate(table[vector]):
                        k=carries[j]+coefficient
                        totals[j]|=(k&mask)<<shift
                        carries[j]=k>>limb
                        assert abs(carries[j])<=D
                    lookups+=1
                for j,i in enumerate(indices):
                    raw=totals[j]+(carries[j]<<(limb*fields))
                    assert abs(raw)<=D*(Q-1)
                    high,low=divmod(raw,1<<width)
                    folded=low-sign*high
                    adjust=0
                    while folded<0:
                        folded+=Q
                        adjust+=1
                    while folded>=Q:
                        folded-=Q
                        adjust+=1
                    assert adjust<=3 and folded==raw%Q
                    words[i]=folded
    return words,lookups


def verify_grouped_walsh():
    rng=Random(746317)
    fields=lookups=cubes=0
    for q in range(13):
        count=1<<q
        for width in (2,24,187,205):
            for sign in (-1,1):
                Q=(1<<width)+sign
                for words in ([rng.randrange(Q) for _ in range(count)],
                              [(j&1)*(Q-1) for j in range(count)]):
                    grouped,work=grouped_walsh(words,width,sign)
                    assert grouped==walsh(words,Q)
                    fields+=len(grouped)
                    lookups+=work
                    cubes+=1
    print('signed limb grouped cubes, exact fields and lookups',cubes,fields,lookups)



def check_compacted_head():
    rng=Random(22183)
    cubes=fields=omitted=lookups=0
    for q,d in ((3,1),(4,2),(6,2),(8,2),(10,3)):
        M=1<<q
        _,F,_,_=union_omissions(q,d)
        exclude=set(F)
        for b in (2*q+5,49,113,257):
            B=1<<b
            raw=[rng.randrange(B) for _ in range(M)]
            raw[:2]=1,B-1
            transformed,work=grouped_walsh(raw,b,1)
            assert transformed==walsh(raw,B+1)
            survivors=[field for f,field in enumerate(transformed) if f not in exclude]
            present=set(survivors)
            label=next(i for i in range(M) if i not in present)
            state=bits(label,q)
            for u in survivors:
                state.extend(bits(u-int(u>label),b))
            expected,_=global_omitted_codec(raw,b,F)
            assert state==expected and len(state)==q+b*(M-len(F))
            cubes+=1
            fields+=len(survivors)
            omitted+=len(F)
            lookups+=work
    print('grouped compacted physical heads, survivor fields, omitted fields and lookups',
          cubes,fields,omitted,lookups)


if __name__=='__main__':
    verify_grouped_walsh()
    check_compacted_head()
