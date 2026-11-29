from random import Random

from apn_packed_price import compare as upstream
from replay import walsh


def option(n,d):
    q=2*d
    b,tail=divmod(n,1<<q)
    if not b:
        return None
    label=q+1 if b>q else 0
    field=b if label else b+1
    left=(field<<q)+label
    right=(field<<q)+tail
    probes=(2<<d)*field+label+tail
    assert max(left,right)<=2*n
    return (probes,probes+2*q,right),(d,b,tail,field,label)


def compare(n):
    before=upstream(n)[1]
    after=before
    mode=None
    if n<4096:
        for d in (2,3):
            candidate=option(n,d)
            if candidate is not None:
                price,plan=candidate
                if price[0]<after[0] and price[1]<=after[1]:
                    after,mode=price,plan
    return before,after,mode


def mult(a,b):
    value=0
    while b:
        if b&1:
            value^=a
        b>>=1
        a<<=1
        if a&8:
            a^=11
    return value


def trace(a):
    square=mult(a,a)
    return a^square^mult(square,square)


def inner(a,b,d):
    return trace(mult(a,b)) if d==3 else (a&b).bit_count()&1


def dual_pair(a,b,d):
    return inner(a&((1<<d)-1),b&((1<<d)-1),d)^inner(a>>d,b>>d,d)


def phase(v,d):
    return inner(v&((1<<d)-1),v>>d,d)


def selector(d):
    offsets=[]
    for a in range(1<<d):
        if d==2:
            center=a^(a>>1)
        else:
            square=mult(a,a)
            center=mult(square,mult(square,square))
        offsets.append(a|(center<<d))
    return tuple(offsets)


def verify_cone(d,offsets):
    q=2*d
    for v in range(1<<q):
        f=sum(1-2*dual_pair(v,u,d) for u in offsets)
        assert (2-2*phase(v,d))*f==((2<<d) if v==0 else 0)


def state_widths(plan):
    d,b,tail,field,label=plan
    return (field<<(2*d))+label,(field<<(2*d))+tail


def pack_component(raw,literal,plan):
    d,b,tail,field,label=plan
    q=2*d
    size=1<<q
    N=1<<b
    above=0
    if label:
        present=set(raw)
        above=next(w for w in range(size+1) if w not in present)
    Q=N-1 if label else N+1
    state=[]
    for role in range(2):
        values=[0]*size
        for v,x in enumerate(raw):
            traced=sum(dual_pair(v,1<<k,d)<<k for k in range(q))
            value=x-int(bool(label) and x>above)
            values[traced]=-value if role and phase(v,d) else value
        residues=walsh(values,Q)
        packed=sum(value<<(field*a) for a,value in enumerate(residues))
        extra=above if role==0 else literal
        state.append(packed | (extra<<(field*size)))
    assert all(x.bit_length()<=width for x,width in zip(state,state_widths(plan),strict=True))
    return tuple(state)


def polar(word,d):
    return (word>>d)|((word&((1<<d)-1))<<d)


def recover_component(state,plan,word,masks):
    d,b,tail,field,label=plan
    assert masks[0]^masks[1]==polar(word,d)
    Q=(1<<b)+(-1 if label else 1)
    size=1<<(2*d)
    bill=answer=0
    for role,z in enumerate(masks):
        for u in selector(d):
            value=(state[role]>>(field*(z^u)))&((1<<field)-1)
            sign=dual_pair(word,u,d)^(role*phase(word,d))
            answer+=(1-2*sign)*value
            bill+=field
    unit=pow(2<<d,-1,Q)
    w=(unit*(1-2*dual_pair(word,masks[0],d))*answer)%Q
    header=(state[0]>>(field*size))&((1<<label)-1)
    literal=(state[1]>>(field*size))&((1<<tail)-1)
    source=w+int(bool(label) and w>=header)
    return source,literal,bill+label+tail


def packed_fixture(n,d):
    quote,plan=option(n,d)
    _,b,tail,_,_=plan
    size=1<<(2*d)
    rng=Random(9175+n)
    raw=[rng.randrange(1<<b) for _ in range(size)]
    suffix=rng.getrandbits(tail)
    state=pack_component(raw,suffix,plan)
    widths=state_widths(plan)
    assert widths[1]==quote[2]
    targets=(0,1,n//2,n-1)
    count=0
    for i in targets:
        head=i<size*b
        word,k=divmod(i,b) if head else (0,i-size*b)
        wanted=((raw[word] if head else suffix)>>k)&1
        for r in range(size):
            source,literal,bill=recover_component(state,plan,word,(r,r^polar(word,d)))
            bit=((source if head else literal)>>k)&1
            assert bit==wanted and bill==quote[0]
            count+=1
    return count,*widths


if __name__=='__main__':
    for d in (2,3):
        verify_cone(d,selector(d))
    for n,d in ((32,2),(127,2),(130,2),(64,3),(191,3),(448,3),(483,3),(1024,3)):
        print('thin addressed',n,d,*packed_fixture(n,d),flush=True)
    nwin=cwin=0
    for n in range(2,4096):
        prior,offer,mode=compare(n)
        assert offer[0]<=prior[0] and offer[1]<=prior[1]
        nwin+=offer[0]<prior[0]
        cwin+=offer[1]<prior[1]
        if n in (32,64,127,191,448,483,1024,4095):
            print('thin whole quote',n,prior,offer,mode,flush=True)
    print('thin Gold sampled sizes and strict T/C',4094,nwin,cwin,flush=True)
