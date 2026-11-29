"""Exact finite proof replay using the displayed terminal and hull certificates."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from pathlib import Path
from math import comb, floor
import re
from importlib import import_module

folder=Path(__file__).resolve().parent
sentinel=import_module("sentinel-codec")
shared=import_module("global-sentinel-codec")

def table(body,header):
    rows=body.split(header,1)[1].split('\n\n',1)[0].splitlines()[2:]
    return [tuple(v.strip() for v in line[1:-1].split('|'))
            for line in rows if line.startswith('|')]

def plan(tokens):
    """Length, charge, mask, and separate physical states from a chart plan."""
    token,*suffix=tokens
    k=token[0]
    b,s,h,a0,a1=map(int,token[1:].split(','))
    assert min(b,s,h,a0,a1)>=0
    child=plan(suffix) if suffix else None
    if k=='l':
        assert b==a0==a1==0 and h<=1 and not child
        out=(s,s,s,0,s,0)
    elif k=='r':
        assert b>=1 and h<=1 and a0==a1==0 and not child
        out=(4*b+s,3*b+s,3*b+s,1,4*b+s,2*b)
    elif k=='u':
        assert b==5 and s==0 and not child
        assert h in (*sentinel.layouts,5) and a0<=12 and a1<=11
        if h==5:
            assert a0+a1 in (9,10)
            size,meta=shared.width,shared.budget
        else:
            assert 10<=a0+a1<=16
            size,meta,_=sentinel.layouts[h]
        out=(320+a0+a1,91+meta+a0+a1,93+a0+a1,6,size+a0,331+a1)
    elif k=='v':
        assert b==h==a0==a1==0 and not child and s in (10,11)
        out=(s,8,s-3,2,6,10 if s==10 else 12)
    elif k=='t':
        assert (b,s,h,a1)==(1,0,0,0) and a0 in (0,1) and not child
        out=(3,2+a0,2,2,3,4-a0)
    elif k=='s':
        assert b>=1 and h<=1 and a0==a1==0
        if child:
            assert child[0]==s and child[3]<=2 and suffix[0][0] in 'rt'
            if suffix[0][0]=='r':
                assert s in (4,5) and suffix[0][1:]==f'1,{s-4},0,0,0'
            else:
                assert s==3
            out=(6*b+s,4*b+child[1],4*b+child[2],2,6*b+s,6*b+child[5])
        else:
            out=(6*b+s,4*b+s,4*b+s,2,6*b+s,6*b)
    elif k=='f':
        assert b>=2 and h<=1 and a0<=2 and a1<=2 and not child
        remain=a0+a1+s
        out=(4*b+remain,2*b+4+remain,2*b+2+remain,2,4*b+2+a0+s,4*b+2+a1)
    else:
        assert child and child[0]==s
        if k=='a':
            assert h==0 and b>=4
            w,J,q,m,t,d=16,4,4,7,8,4
        else:
            assert k=='g' and h in (4,5,6) and b>=h
            w,q,m=64,6,16
            J,t,d={4:(17,32,12),5:(11,22,10),6:(6,12,8)}[h]
        assert a0<=J and a1<=J and child[3]<=q
        assert suffix[0][0] in 'lrsf'
        return (w*b+a0+a1+s,m*b+t+a0+a1+child[1],m*b+d+a0+a1+child[2],
                q,w*b+J+a0+child[4],w*b+J+a1+child[5])
    if h and k in 'lrsf':
        out=(*out[:4],out[5],out[4])
    return out

terminal=[]
plans=[]
alphabet='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'

def digits(text):
    n=0
    for digit in text:
        n=62*n+alphabet.index(digit)
    return n

def expand(token):
    if token[1:2]=='~':
        u=token[2:].ljust(7,'0')
        fields=(u[:2],u[2:4],*u[4:])
    else:
        fields=token[1:].ljust(5,'0')
    assert len(fields)==5
    return token[0]+','.join(str(digits(f)) for f in fields)

prefixes,*records,wordlist=(folder/'terminal-plans.txt').read_text().splitlines()
prefixes={s[0]:s[1:] for s in prefixes.split()}
suffixes=wordlist.split()
for index,line in enumerate(records):
    if line[0] in prefixes:
        line=prefixes[line[0]]+line[1:]
    if '@' in line:
        main,symbol=line.split('@')
        line=main+'.'+suffixes[digits(symbol)]
    tokens=line.split('.')
    top=tokens[0]
    if top[0] in 'ag':
        child=plan([expand(t) for t in tokens[1:]])[0]
        fields=top[1:].ljust(3,'0')
        assert len(fields)==3
        h,a0,a1=map(digits,fields)
        b,s=divmod(index-child-a0-a1,16 if top[0]=='a' else 64)
        assert s==0 and b>=4
        choice=[top[0]+','.join(map(str,(b,child,h,a0,a1)))]+[expand(t) for t in tokens[1:]]
    else:
        choice=[expand(t) for t in tokens]
    n,T,D,k,L,R=plan(choice)
    assert n==index
    assert k<=6 and L<=n+1+3215*n//1048576
    assert R<=n+1+158563*n//14505984
    assert L+R<=2*n+2+79715*n//7252992
    assert T**665*328**527<=154**665*n**527
    upload=3 if choice[0][0]=='v' else 2*k
    assert (D+upload)**665*19**527<=17**665*n**527
    terminal.append((n,max(T,D)))
    plans.append((n,T,D,k,L,R))
assert len(terminal)==768
assert (154*10**5)**665<156221**665*328**527
assert (17*10**5)**665<164840**665*19**527
print('768 terminal construction records and both exact price bounds')

analytic=(folder/'analytic-six-width.md').read_text()
finite=(folder/'finite-certificates.md').read_text()
gens=(folder/'finite-generators.md').read_text()
fixed={}
used=set()
for sid,q,h,r,d,L,repeat,cols in table(gens,'| ID | Cube dimension | Low height |'):
    sid,q,h,r,d=map(int,(sid,q,h,r,d))
    bounded=L=='='
    L,repeat=digits(repeat if bounded else L),digits(repeat)
    step=1 if d<=5 else 2 if d<=11 else 3 if d<=17 else 4
    if cols.startswith('!'):
        packed=digits(cols[1:])
        assert packed<1<<(d*q)
        columns=tuple((packed>>(d*j))&((1<<d)-1) for j in range(q))
    else:
        prefix=fixed[sid-1][-1] if cols.startswith('+') else ()
        cols=cols.lstrip('+')
        columns=prefix+tuple(digits(cols[i:i+step]) for i in range(0,len(cols),step))
        assert len(cols)==step*(q-len(prefix))
    assert all(x<1<<d for x in columns)
    words=(0,)
    for index in range(d):
        row=sum(1<<i for i,c in enumerate(columns) if c>>index&1)
        words+=tuple(row^word for word in words)
    assert len(set(words))==len(words) and len(set(z%(1<<h) for z in words))==1<<(h-r)
    assert sum(1<<(q-word.bit_count()) for word in words[1:])==repeat
    count=0
    for mask in (() if bounded else range(1,1<<d)):
        piv=[j for j in range(d) if mask>>j&1]
        free=(1<<d)-1-mask
        basis=[]
        for j in piv:
            opts=free&~((1<<(j+1))-1)
            values=[]
            i=opts
            while True:
                values.append(words[(1<<j)|i])
                if not i:break
                i=(i-1)&opts
            basis.append(values)
        coefficient=(-1 if len(piv)%2==0 else 1)<<(len(piv)*(len(piv)-1)//2)
        for sub in product(*basis):
            union=0
            for term in sub:union|=term
            count+=coefficient*(1<<(q-union.bit_count()))
    assert (repeat if bounded else count)==L<(1<<q)
    fixed[sid]=(q,h,r,d,L,columns)

def rank(columns):
    span={0}
    for c in columns:
        if c not in span:
            span|={a^c for a in tuple(span)}
    return len(span).bit_length()-1

lower=tuple(sum(1<<i for i in range(256) if not (i>>j)&1) for j in range(8))

@cache
def spanadd(S,c):
    X=S
    while c:
        bit=c&-c
        lo=lower[bit.bit_length()-1]
        X=((lo&X)<<bit)|((X>>bit)&lo)
        c^=bit
    return S|X

def syndrome_basis(a,d,M):
    pivot=a&-a
    return sum(1<<(c^(pivot if not a&c else 0))
               for c in (1<<j for j in range(d) if M>>j&1))

@cache
def dead(cols,U,B):
    pool={1:1}
    for j,c in enumerate(cols):
        if not U>>j&1:
            continue
        new=pool.copy()
        for S,n in pool.items():
            P=spanadd(S,c)
            if not P&B:
                new[P]=new.get(P,0)+n
        pool=new
    return sum(pool.values())

def basis_gain(cols,P,W,B,w,proper):
    q=len(cols)
    U=((1<<q)-1)^P
    old=1<<(q-W.bit_count())
    wide=1<<(U.bit_count()-(U&W).bit_count())
    A=dead(cols,(1<<q)-1,B)-old
    Z=dead(cols,U,B)-wide
    return w*(A-Z) if proper else w*A+Z

def extra(q,h,d,w,columns):
    @cache
    def best(i):
        if rank(columns[i:])<d:
            return F(0),()
        options=[(F(1,1<<i),())]
        for k in range(2,min(w,q-i)+1):
            cost,chain=best(i+k)
            rho=rank(columns[i:i+k])
            options.append((F(k*(1<<rho),1<<(i+k))+cost,(k,)+chain))
        return min(options)
    cost,chain=best(h)
    ends=[h]
    for k in chain:
        ends.append(ends[-1]+k)
    stages=list(zip([0]+ends[:-1],ends))
    h=ends[-1]
    state=sum((j-i)<<(q-j) for i,j in stages)+(1<<(q-h))
    def gain(mask):
        wide=1<<(q-h-(mask>>h).bit_count())
        saved=(w<<(q-mask.bit_count()))+wide
        for i,j in stages:
            if not (mask>>i)&((1<<(j-i))-1):
                saved+=(j-i)<<(q-j-(mask>>j).bit_count())
        free=(w+1)*((1<<(q-h))-wide) if rank(columns[h:])<d else 0
        return saved,saved+free
    costs=[gain(sum(((a&c).bit_count()&1)<<j for j,c in enumerate(columns)))
           for a in range(1,1<<d)]
    old=max(s for s,_ in costs)
    new=max(t for _,t in costs)
    a=next(i for i,(_,t) in enumerate(costs,1) if t==new)
    return cost,state-old,old,new-old,a,(1<<h)-1

checks={}
for h,columnset in table(analytic,'| Low height $h$ | Check-column choices |'):
    for csv in re.findall(r'\(([\d,]+)\)',columnset):
        cols=tuple(map(int,csv.split(',')))
        checks[int(h),max(cols).bit_length()]=cols

@cache
def expected_raw(q,h,r,d):
    cols=checks[h,r]
    dual=[sum((((a&c).bit_count()&1)<<i) for i,c in enumerate(cols))
          for a in range(1<<r)]
    rank_count=[0]*(h+1)
    for mask in range(1<<h):
        zero=sum((u&~mask)==0 for u in dual)
        rank_count[mask.bit_count()-(zero.bit_length()-1)]+=1
    out=F(0)
    for rank,num in enumerate(rank_count):
        if not num:continue
        m=d-rank
        for k in range(q-h+1):
            rank_full=F(0) if k<m else F(1)
            for i in range(m) if k>=m else ():
                rank_full*=1-F(2**i,2**k)
            out+=num*comb(q-h,k)*(1-rank_full)
    return floor(out)

layout={}
for levels,*shapes in table(analytic,'| Level range | $v=6$ |'):
    a,*rest=map(int,levels.split('–'))
    for p in range(a,(rest[0] if rest else a)+1):
        for v,shape in enumerate(shapes,6):
            layout[p,v]=[(int(j),int(w)) for w,j in re.findall(r'(\d+)_(\d+)',shape)]
for p,v,heads in table(finite,'| Level | Width | Real head offsets and widths |'):
    layout[int(p),int(v)]=[tuple(map(int,head.split('/'))) for head in heads.split()]

bases={}
for q,row in table(finite,'| Cube bits | Raw offsets |'):
    q=int(q)
    E=tuple(map(int,row.split(',')))
    assert E==tuple(sorted(set(E))) and min(E)==0 and max(E)<1<<q
    assert set(E)|{a^b^c for a,b,c in combinations(E,3)}==set(range(1<<q))
    bases[q]=(2,len(E))
omissions={int(q):tuple(map(int,row.split(','))) for q,row in
           table(finite,'| Cube bits | Omitted frequencies |')}
for q,row in table(finite,'| Cube bits | Raw offsets |'):
    q=int(q)
    raw=set(map(int,row.split(',')))
    drop=omissions[q]
    assert drop[0]==0 and all(a<b for a,b in zip(drop,drop[1:])) and drop[-1]<1<<q
    covered=set()
    for a,b,c in combinations(sorted(raw),3):
        y=a^b^c
        d,e=a^y,b^y
        syndromes={((z&d).bit_count()&1)+2*((z&e).bit_count()&1) for z in drop}
        if len(syndromes)<4:
            covered.add(y)
    assert raw|covered==set(range(1<<q))
def listed(q,blocks,raw):
    for row in finite.split('## Listed rank-three witnesses')[1].split('```')[1].splitlines()[1:]:
        k,*tokens=row.split()
        if int(k)==q:break
    assert int(k)==q
    classes={}
    for y in sorted(set(range(1<<q))-raw):
        ix=lo=0
        for b in blocks:
            ix=ix*(b+1)+((y>>lo)&((1<<b)-1)).bit_count()
            lo+=b
        classes.setdefault(ix,[]).append(y)
    assert len(tokens)==len(classes)
    m=0
    for token,ix in zip(tokens,sorted(classes),strict=True):
        t,_,data=token.partition(':')
        assert len(t)%7==0 and t
        k=(len(t)//7-1).bit_length()
        M=classes[ix]
        assert len(data)==(len(M)*k+5)//6
        stream=sum((alphabet+'-_').index(c)<<(6*i) for i,c in enumerate(data))
        for i,y in enumerate(M):
            u=7*((stream>>(i*k))&((1<<k)-1))
            assert u<len(t)
            d=[digits(t[u+j:u+j+2]) for j in (0,2,4)]
            z=digits(t[u+6])
            assert z<8 and max(d)<1<<q
            pos=[]
            lo=0
            for b in blocks:
                pos.extend(j for bit in (1,0) for j in range(lo,lo+b) if y>>j&1==bit)
                lo+=b
            a,b,c=(sum(1<<v for j,v in enumerate(pos) if x>>j&1) for x in d)
            span={0,a,b,c,a^b,a^c,b^c,a^b^c}
            assert len(span)==8 and all(y^u in raw for u in span-{0})
            assert all(sum(((f&x).bit_count()&1)<<j for j,x in enumerate((a,b,c)))!=z
                       for f in omissions[q])
        m+=len(t)//7
    n=sum(map(len,classes.values()))
    assert (len(classes),n,m)=={9:(15,437,80),10:(42,913,117),11:(89,1889,106)}[q]
    print('listed finite witnesses',q,len(classes),n,m)

def holes(q,raw,D=None):
    O=omissions[q]
    assert O[0]==0 and sorted(set(O))==list(O) and O[-1]<1<<q
    hs=list(range(7 if q>=10 else q,q+1))
    maps=[{10:(2,4,33),11:(32,64,128,256)}.get(q,())[:q-h] for h in hs]
    def sig(f,dirs):
        return sum(((f&d).bit_count()&1)<<i for i,d in enumerate(dirs))
    for h,P in zip(hs,maps):
        assert len({sig(f,P) for f in O})==1<<(q-h)
    peaks=[0]*len(hs)
    for y in set(range(1<<q))-raw:
        L=sorted(y^z for z in raw)
        S=set(L)
        ds=[D(y)] if D else ((a,b,c)
            for i,a in enumerate(L) for j,b in enumerate(L[i+1:],i+1)
            if b<a^b and a^b in S
            for c in L[j+1:] if c<min(a^c,b^c,a^b^c)
            and a^c in S and b^c in S and a^b^c in S)
        best=[1<<q]*len(hs)
        for dirs in ds:
            if len({sig(f,dirs) for f in O})==8:
                continue
            for j,(h,P) in enumerate(zip(hs,maps)):
                cost=h*(1<<(rank(P+dirs)-3))
                best[j]=min(best[j],cost)
        assert all(c<=h*(1<<(q-h)) for c,h in zip(best,hs))
        peaks=list(map(max,zip(peaks,best)))
    assert peaks=={8:[8],9:[9],10:[56,32,18,10],11:[112,64,36,20,11]}[q]

for q,blocks,classes,row in table(finite,'| Cube bits | Blocks |'):
    q=int(q)
    sizes=tuple(map(int,blocks.split(',')))
    assert sum(sizes)==q and all(b>=1 for b in sizes)
    good={int(x) for x in classes.split(',')}
    def kind(x):
        rank=shift=0
        for b in sizes:
            rank=rank*(b+1)+((x>>shift)&((1<<b)-1)).bit_count()
            shift+=b
        return rank
    raw={x for x in range(1<<q) if kind(x) in good}
    if q==8:
        witnesses={}
        k=1
        for token in row.split():
            assert len(token)==k+6
            i=digits(token[:k])
            assert i not in witnesses
            witnesses[i]=tuple(digits(token[j:j+2]) for j in range(k,k+6,2))
        outside=set()
        for i,weights in enumerate(product(*(range(b+1) for b in sizes))):
            y=shift=0
            for u,b in zip(weights,sizes,strict=True):
                y|=((1<<u)-1)<<shift
                shift+=b
            if y in raw:
                continue
            outside.add(i)
            a,b,c=witnesses[i]
            span={0,a,b,c,a^b,a^c,b^c,a^b^c}
            assert len(span)==8 and all(y^d in raw for d in span-{0})
        assert outside==set(witnesses)
    def transported(y):
        order=[]
        lo=0
        for b in sizes:
            order.extend(j for bit in (1,0) for j in range(lo,lo+b) if y>>j&1==bit)
            lo+=b
        return tuple(sum(1<<j for i,j in enumerate(order) if m>>i&1) for m in witnesses[kind(y)])
    if q>=9: listed(q,sizes,raw)
    holes(q,raw,transported if q==8 else None)
    bases[q]=(3,len(raw))
assert (q,sizes)==(10,(1,4,5))
section=table(finite,'| Section | Classes |')
assert [i for i,_ in section]==['0','1']
A,B=({x for x in range(1024) if kind(x) in C}
     for C in (set(map(int,row.split(','))) for _,row in section))
assert (len(A),len(B))==(115,44)
raw11=A|{z+1024 for z in B}
listed(11,(1,4,5,1),raw11)
holes(11,raw11)
bases[11]=(3,len(A)+len(B))
assert bases=={6:(2,8),7:(2,12),8:(3,46),9:(3,75),10:(3,111),11:(3,159)}

def project(heading,k):
    out={}
    for t in (folder/'finite-generators.md').read_text().split(heading)[1].split('\n\n')[2].split():
        out[divmod(digits(t[:2]),16)]=digits(t[2:2+k]),digits(t[2+k:])
    return out
options=(project('## Single-stage projected label masks',1),
         project('## Residual widened projections',2))
masks={}
for t in (folder/'finite-generators.md').read_text().split('## Syndrome pools')[1].split('\n\n')[2].split():
    a,w=divmod(digits(t[:2]),16)
    k=1 if fixed[a][3]<=5 else 2
    z=[digits(t[i:i+k]) for i in range(2,len(t),k)]
    assert z==sorted(set(z))
    masks[a,w]=z
restricted=[]
projected=[[],[]]
unused=[]
basis_saved=[]
cost={}
charge={}
savings={}
triple_heads=set()
removed=0
grid=table(finite,'| $v=6$ | $v=7$ | $v=8$ | $v=9$ | $v=10$ | $v=11$ |')
assert len(grid)==31 and all(len(row)==6 for row in grid) and grid[0][0]!='^'
for index,token in enumerate(token for row in grid for token in row):
    p,v=7+index//6,6+index%6
    if token!='^':
        desc=token
    bill=F(0)
    excess=saving=0
    for (j,w),field in zip(layout.pop((p,v)),desc.split(),strict=True):
        q=p-j
        if field.startswith('b/'):
            _,d,L=field.split('/')
            d,L=int(d),int(L)
            assert (d,L)==bases[q]
            assert (j,w)==((0,v) if p in (10,11) and v>6 else (1,2*v))
            triple_heads.add((p,v))
            h=min(w,q)
            K=1<<(q-d)
            J=w*(L+K)+h*(1<<(q-h))
            bill+=J
            B=1<<(q-h)
            O=omissions[q]
            saved=w*len(O)+B
            removed+=saved
            excess+=(h+1)*B-saved
            continue
        if field.startswith('@'):
            tag=int(field[1:])
            j0,h,r,d,L,cols=fixed[tag]
            assert q==j0 and h<=min(q,w)
            used.add(tag)
            more,state,saved,free,chosen,P0=extra(q,h,d,w,cols)
            primary=(1<<h)-1
            saving+=saved
        else:
            r,d,L=map(int,field.split('/'))
            h=min(w,q)
            assert expected_raw(q,h,r,d)==L
            more,state,free=F(1,1<<h),(h+1)*(1<<(q-h)),0
        K=1<<(q-d)
        price=F(h,1<<r)+more
        if field.startswith('@'):
            for O,ledger in zip(options,projected):
                if (tag,w) not in O:
                    continue
                a,P=O[tag,w]
                H=P.bit_count()
                W=sum(((a&c).bit_count()&1)<<i for i,c in enumerate(cols))
                assert 0<a<1<<d and 0<P<1<<q and W&P and H<=w
                rho=rank(c for i,c in enumerate(cols) if P>>i&1)
                hi=rank(c for i,c in enumerate(cols) if not P>>i&1)
                T=F((H<<rho)+(hi==d),1<<H)
                S=((H+1)<<(q-H))-(w<<(q-W.bit_count()))-(1<<(q-H-(W&~P).bit_count()))
                assert T<=price and S<=state and (T,S)!=(price,state)
                ledger.append((K*(price-T),state-S))
                price,state=T,S
                chosen,P0,primary=a,P,P
                free=(w+1)*((1<<(q-H))-(1<<(q-H-(W&~P).bit_count()))) if hi<d else 0
        bill+=w*L+(w+price)*K
        if free: unused.append(free)
        if field.startswith('@'):
            W0=sum(((chosen&c).bit_count()&1)<<i for i,c in enumerate(cols))
            proper=rank(c for i,c in enumerate(cols) if not P0>>i&1)<d
            B=syndrome_basis(chosen,d,(1<<d)-1)
            gain=basis_gain(cols,P0,W0,B,w,proper)
            if (tag,w) in masks:
                z=masks[tag,w]
                assert all(0<t<1<<d and (t&chosen).bit_count()&1 for t in z)
                B=sum(1<<t for t in z)
                for a in range(1,1<<d):
                    V=1
                    for i,c in enumerate(cols):
                        if not primary>>i&1 and not (c&a).bit_count()&1:
                            V=spanadd(V,c)
                    assert B&~V
                plus=basis_gain(cols,P0,W0,B,w,proper)-gain
                assert plus>0
                restricted.append(plus)
                free+=plus
            basis_saved.append(gain)
            free+=gain
        excess+=state-free

    cost[p,v]=floor(bill)
    charge[p,v]=excess
    savings[p,v]=saving
assert not layout and set(fixed)==used|set(range(103,165))|{200,201,202}
assert triple_heads==set(product((7,8,9,10,11),range(6,12)))|{(12,6)}
assert [6*(1<<p)+charge[p,6] for p in (10,11,12)]==[5721,11950,24071]
assert len(cost)==186 and removed==8684
assert sum(savings.values())==558261871 and sum(t>0 for t in savings.values())==155
assert max(savings.values())==savings[37,10]==41984512
assert (savings[34,6],charge[34,6])==(6293024,-8707368)
assert (savings[17,9],charge[17,9])==(4618,-2665)
assert list(map(len,projected))==[45,28]
assert [tuple(map(sum,zip(*r))) for r in projected]==[(3207380,13877244),(10605280,43462801)]
assert (cost[28,6],charge[28,6])==(35260740,-6222912)
assert (cost[32,11],charge[32,11])==(536764728,17344208)
assert (cost[37,10],charge[37,10])==(7799826416,1203944795)
assert (cost[36,9],charge[36,9])==(3981144440,1300238338)
assert (cost[36,10],charge[36,10])==(4394478188,595063477)
assert (cost[37,9],charge[37,9])==(7115263816,2649586711)
print('28 residual groups save 10605280 probes and 43462801 state bits across the chart')
assert (len(unused),sum(unused),max(unused))==(65,3726897,471296)
print('65 unused widened arrays save 3726897 persistent bits')
assert len(basis_saved)==155 and min(basis_saved)>0 and sum(basis_saved)==193594490
print('155 basis-restricted heads save 193594490 persistent bits')
assert len(restricted)==152 and sum(restricted)==618566337
print('152 explicit syndrome pools save 618566337 persistent bits over full bases')
def fund(P):
    l,T,D,k,left,right=P
    b,s=divmod(l,4)
    t=2*b+2+s
    if b>=2 and t<=min(T,D) and t<max(T,D):
        return l,t,t,2,l+4,l+4-s
    return P

funded=list(map(fund,plans))
assert sum(P!=Q for P,Q in zip(plans,funded))==120
terminal=[(n,max(T,D)) for n,T,D,*_ in funded]

def upper(points):
    vals={}
    for x,y in points:
        vals[x]=max(vals.get(x,-1),y)
    out=[]
    for x,y in sorted(vals.items()):
        while len(out)>1:
            x0,y0=out[-2]
            x1,y1=out[-1]
            if (y1-y0)*(x-x1)>(y-y1)*(x1-x0): break
            out.pop()
        out.append((x,y))
    return out

def priced(base,hulls,p):
    size=1<<p
    q=base[:size]
    for j in range(7,p-2):
        for w in range(6,12):
            if (w+1)*(1<<j)<=size:
                q.extend((w*(1<<j)+x,cost[j,w]+y) for x,y in hulls[j])
    return upper(q)

certified={}
previous=[]
for expected,line in enumerate((folder/'hull-points.txt').read_text().splitlines(),7):
    p,*vertices=line.split()
    assert int(p)==expected
    points=[]
    if vertices[0].startswith('~'):
        count=digits(vertices.pop(0)[1:])
        assert 2<=count<=len(previous)
        points.extend(previous[:count])
    for token in vertices:
        if token.startswith('@'):
            assert len(token)==2
            points.append(previous[digits(token[1])])
        else:
            points.append(tuple(map(digits,token.split(':'))))
    certified[expected]=previous=points
assert set(certified)==set(range(7,38))
rows=table(finite,'| Level | 6 | 7 | 8 | 9 | 10 | 11 | Hull vertices |')
assert len(rows)==31
cases=0
for p,*row in rows:
    p,r=int(p),[*map(digits,row[:-1]),int(row[-1])]
    size=1<<p
    hull=priced(terminal,certified,p)
    assert hull==certified[p] and len(hull)==r[-1]
    assert hull[0][0]==0 and hull[-1][0]==size-1
    for v,c in enumerate(r[:-1],6):
        assert c<=208533 or (p,v) in {(33,6),(34,6),(35,6),(33,10),(35,10),(36,10)}
        strict=False
        for x,y in hull:
            lhs=(10**5*(cost[p,v]+y))**665
            unit=(v*size+x)**527
            assert lhs<=c**665*unit
            strict|=lhs>(c-1)**665*unit
            cases+=1
        assert strict
print(len(used),'exact rank generators and',len(triple_heads),'fixed-list heads, 186 priced heads,',sum(map(len,certified.values())),'hull points,',cases,'price comparisons')

rates=(F(3215,1048576),F(158563,14505984),F(79715,7252992))
swapped=set()
for (p,v),e in charge.items():
    n=v<<p
    L,R,A=(n*r for r in rates)
    assert min(L,R-e)>=1 and A-e>=2
    if min(L,R-e)<4 or A-e<8:
        assert min(L-e,R)>=4 and A-e>=8
        swapped.add((p,v))
assert swapped=={(7,v) for v in range(6,11)} and charge[7,6]==-42
for l,(n0,T,D,k,left,right) in enumerate(funded[:128]):
    n=768+l
    L,R,A=(int(n*r) for r in rates)
    assert n0==l and 726+left<=n+L and 768+right<=n+R
    assert 1494+left+right<=2*n+A and k<=6
    J=cost[7,6]+max(T,D)
    assert (10**5*J)**665<=165289**665*n**527
    if n==895:
        assert J==361 and 165288**665*n**527<(10**5*J)**665
def shorttail(l):
    yield (l,l,0,l,0)
    for w,t,k,rstate in ((4,3,1,2),(6,4,2,6)):
        b,r=divmod(l,w)
        if b:
            yield (t*b+r,t*b+r,k,l,rstate*b)
    b,s=divmod(l,4)
    if b>=2:
        t=2*b+2+s
        yield (t,t,2,l+4,l+4-s)

def menu(l):
    for m,j,k in ((16,7,4),(64,16,6)):
        b,s=divmod(l,m)
        if b>=4:
            for t,d,u,X,Y in shorttail(s):
                assert u<=k
                yield j*(b+1)+t,j*b+2+d,k,m*(b+1)+X,m*(b+1)+Y,m

def small(l):
    b,s=divmod(l,64)
    if 1<=b<=3:
        D=2*(((2**b+1)**8-1).bit_length())
        for t,d,k,X,Y in shorttail(s):
            yield 16*(b+1)+t,D+d,6,64*(b+1)+X,64*(b+1)+Y,64

def pad(l):
    for m,g,h,k in ((16,6,1,4),(64,8,8,6)):
        b=(l+m-1)//m
        if l%m:
            Q=2**b+1
            X=m*(b+1)
            D=(Q**g-1).bit_length()+(Q**h-1).bit_length()
            yield (g+h)*(b+1),D,k,X,X,m

def key(c):
    return max(c[:2]),*c[:3],sum(c[3:5]),c[3],c[5]

menus,smalls,pads=([sorted(f(l),key=key) for l in range(768)] for f in (menu,small,pad))

def deep(l):
    for m,g,h,k in ((16,6,1,4),(64,8,8,6)):
        b,s=divmod(l,m)
        if b:
            _,t,d,u,X,Y=funded[s]
            Q=2**b+1
            D=(Q**g-1).bit_length()+(Q**h-1).bit_length()
            for t,d,u,X,Y in [(t,d,u,X,Y)]+[z[:5] for z in pads[s]+menus[s]+smalls[s]]:
                if u<=k:
                    yield (g+h)*(b+1)+t,D+d,k,m*(b+1)+X,m*(b+1)+Y,m

deeps=[sorted(set(deep(l)),key=key) for l in range(768)]
totals=[{}, {}, {}, {}]
best=[]
def improve(l,T,D,L,R,A):
    for j,options in enumerate((menus[l],smalls[l],pads[l],deeps[l])):
        for t,d,k,X,Y,m in options:
            if t<=T and d<=D and (t,d)!=(T,D) and X<=L and Y<=R and X+Y<=A:
                yield j,m,t,d,k,X,Y,T-t,D-d
                T,D=t,d
                break

for (p,v),e in charge.items():
    n0=v<<p
    E0,E1=(e,0) if (p,v) in swapped else (0,e)
    for l in range(min(768,1<<p)):
        L,R,A=(int((n0+l)*r) for r in rates)
        _,T,D,_,_,_=funded[l]
        for j,m,t,d,k,X,Y,dt,dd in improve(l,T,D,l+L-E0,l+R-E1,2*l+A-e):
            a=totals[j].setdefault((m,l//64) if j==1 else m,[0,0,0])
            a[0]+=1
            a[1]+=dt
            a[2]+=dd
            if j==0:
                best=max(best,[dt,dd,p,v,l,t,d,m,X,Y])
assert totals[0]=={16:[27287,64738,117309],64:[57798,744470,1026932]}
assert totals[1]=={(64,1):[7850,2198,36738],(64,2):[10048,129054,179294],(64,3):[10048,249630,319966]}
assert totals[2]=={16:[987,1783,2326],64:[63009,583462,656887]}
assert totals[3]=={16:[138,125,282],64:[2365,1664,2598]}
assert best==[53,45,37,11,324,99,85,64,388,386]
print('canonical menu gains',[tuple(map(sum,zip(*t.values()))) for t in totals])
l,n0=767,6<<38
e=F(16613,100663296)*n0
L,R,A=(int((n0+l)*r) for r in rates)
_,T,D,_,X,Y=funded[l]
assert e.denominator==1 and X<=l+L-e and Y<=l+R-e and X+Y<=2*l+A-2*e
assert (T,D)==(227,221)
assert list(improve(l,T,D,l+L-e,l+R-e,2*l+A-2*e))[-1][2:4]==(208,194)
print('growing root terminal',n0+l,'227 221 to 208 194')

def prefix(l):
    for b in range(3,7):
        s=l-4*b
        if s<0: continue
        for t,d,k,X,Y in [funded[s][1:]]+[c[:5] for pool in (menus,smalls,pads,deeps) for c in pool[s]]:
            yield t+2*b+2,d+2*b+2,max(2,k),X+4*b+4,Y+4*b+4,b

prefixes=[sorted(set(prefix(l)),key=key) for l in range(768)]

def final(l,L,R,A):
    _,T,D,_,_,_=funded[l]
    for _,_,T,D,*_ in improve(l,T,D,L,R,A): pass
    candidates=[p for p in prefixes[l] if p[0]<=T and p[1]<=D and p[:2]!=(T,D)
        and p[3]<=L and p[4]<=R and p[3]+p[4]<=A]
    return (T,D),min(candidates,key=key) if candidates else (T,D)

for l,b,X,Y in ((730,5,736,740),(731,6,738,741)):
    L,R,A=(int((n0+l)*r) for r in rates)
    assert final(l,l+L-e,l+R-e,2*l+A-2*e)==((207,203),(205,201,6,X,Y,b))
    print('four-word prefix root',n0+l,207,203,205,201)

tot=[0,0,0]
for (p,v),E in charge.items():
    n=v<<p
    E0,E1=(E,0) if (p,v) in swapped else (0,E)
    for l in range(min(768,1<<p)):
        L,R,A=(int((n+l)*r) for r in rates)
        (T,D),w=final(l,l+L-E0,l+R-E1,2*l+A-E)
        tot[0]+=(T,D)!=w[:2]
        tot[1]+=T-w[0]
        tot[2]+=D-w[1]
assert tot==[9771,14079,12059]
print('four-word prefix finite gains',*tot)
special=((33,200,208533),(34,201,203946),(35,202,205456))
assert max(X+Y for *_,X,Y in funded)<2048
assert max(X+Y for pool in prefixes for _,_,_,X,Y,_ in pool)<2048
for p,tag,c in special:
    q,h,r,d,L,C=fixed[tag]
    assert (q,h,r,d)==(p,7,3,8)
    n=6<<p
    E=8<<(q-h)
    G=1<<(q-d-r)
    assert rank(C[:h])==4
    J=6*(L+(1<<(q-d)))+14*G
    tight=J-3*G
    print('fully active six-bit head bill',p,tight)
    assert min(int(n*z)-used for z,used in zip(rates,(0,E,E)))>2048
    assert J<cost[p,6]
    assert (10**5*cost[p,6])**665<=208533**665*n**527
    H=certified[p]
    pairs=[((10**5*(J+y))**665,(n+x)**527) for x,y in H]
    assert all(a<=c**665*b for a,b in pairs)
    assert any(a>(c-1)**665*b for a,b in pairs)
    print('six-bit finite root',p,L,J,E,len(H),c)
for p,tag,mask,J,c in ((33,78,1076929841,879521712,205453),
                          (35,91,135995669,2495618168,196850),
                          (36,97,25913749632,4356054616,198295)):
    q,_,_,d,L,C=fixed[tag]
    assert (q,d)==(p,8) and 0<mask<1<<q and mask.bit_count()==10
    assert rank(c for j,c in enumerate(C) if mask>>j&1)==6
    E=11<<(q-10)
    n=10<<p
    assert J==10*(L+(1<<(q-d)))+(11<<(q-12)) and J<cost[p,10]
    assert min(int(n*z)-used for z,used in zip(rates,(0,E,E)))>2048
    assert (10**5*cost[p,10])**665<=208533**665*n**527
    pairs=[((10**5*(J+y))**665,(n+x)**527) for x,y in certified[p]]
    assert all(a<=c**665*b for a,b in pairs)
    assert any(a>(c-1)**665*b for a,b in pairs)
    print('width-ten finite root',p,L,J,E,len(pairs),c)
q,h,d,p,v=31,11,7,32,6
qq,_,_,dd,L,C=fixed[71]
P=1393311798
assert (qq,dd)==(q,d) and P.bit_count()==h and 0<P<1<<q
a=rank(c for j,c in enumerate(C) if P>>j&1)
assert a==5 and 1<<(h-a)>=13
J=12*(L+(1<<(q-d)))+(h<<(q-d-h+a))
E=h<<(q-h)
n=v<<p
assert J==328705568<cost[p,v]
assert min(int(n*z)-used for z,used in zip(rates,(0,E,E)))>2048
c=205526
assert (10**5*cost[p,v])**665<=c**665*n**527
pairs=[((10**5*(J+y))**665,(n+x)**527) for x,y in certified[p]]
assert all(a<=c**665*b for a,b in pairs)
assert any(a>(c-1)**665*b for a,b in pairs)
print('width-twelve short-label finite head',p,J,E,c)
print('refined finite coefficient',F(208533,10**5))
atlas=finite.rsplit('```text\n',1)[1].split('```',1)[0].strip()
gloss,*rows=atlas.splitlines()
lookup=list(map(digits,gloss.split()))
atlas_results=[]
encoded_caps=finite.rsplit('Exact caps in base 62: ',1)[1].splitlines()[0]
caps=tuple(map(digits,encoded_caps.split()))
for p,C,row in zip(range(38,101),caps,rows,strict=True):
    q,_,_,d,L,cols=fixed[102+p-38]
    assert q==p-1 and len(row)==(10 if p==100 else 12)
    H=certified[p]=priced(terminal,certified,p)
    for v,i in enumerate((digits(row[j:j+2]) for j in range(0,len(row),2)),6):
        P=lookup[i]
        height=P.bit_count()
        assert 0<P<1<<q and height<=2*v
        a=rank(c for j,c in enumerate(cols) if P>>j&1)
        label=height if p>=96 and height<2*v and 1<<(height-a)>=2*v+1 else height+1
        E=label<<(q-height)
        n=v<<p
        J=cost[p,v]=2*v*(L+(1<<(q-d)))+(label<<(q-d-height+a))
        l,r,b=(int(n*z) for z in rates)
        assert min(l,r-E)>=4 and b-E>=8
        assert all((10**5*(J+y))**665<=C**665*(n+x)**527 for x,y in H)
        if (p,v)==(38,6):
            for l in (730,731):
                L0,R0,A0=(int((n+l)*z) for z in rates)
                assert final(l,l+L0,l+R0-E,2*l+A0-E)[1][:2]==(205,201)
    atlas_results.append(str(len(H)))
print('atlas vertices by level from 38',','.join(atlas_results))
print('final atlas root',f'{p}/{len(H)}/{C}')

for l in range(1,768):
    row=3*(l//4)+l%4 if l>=4 else l
    b,s=divmod(l-4,4)
    chirp=2*b+8+s if b>=2 else l
    T=min(l,row,chirp)
    assert T**665*767**527<=391**665*l**527
assert (10**5*391)**665<213377**665*767**527
print('186 four-bit head allowances, 128 first-band plans and 767 growing fallbacks checked')
print('120 canonical funded terminal lengths checked')


# Exhaustive addressed recovery for the two mode-v plans.
GRAPHS = {
    10: ((3,0,2,1),(7,6,2,1),(0,7,4,0),(6,7,1,7),(6,2,5,7),(4,2,0,0)),
    11: ((5,5,5,5,2),(4,4,6,2,4),(5,1,2,6,2),(6,5,0,0,7),(0,0,7,7,0),(6,5,1,1,7)),
}

def span(rows):
    values = {0: 0}
    for i, row in enumerate(rows):
        values |= {v ^ row: c ^ (1 << i) for v, c in values.items() if v ^ row not in values}
    return values

def parity(value):
    return value.bit_count() & 1

def graph(n, y, q):
    if not y:
        return q << 6
    a = b = 0
    for j in range(n - 6):
        if q >> j & 1:
            a ^= GRAPHS[n][y - 1][j]
            b ^= GRAPHS[n][y + 2][j]
    return a | b << 3 | q << 6

def axes(n):
    targets, pairs = [], []
    for q in range(1, 1 << (n - 6)):
        rows = [graph(n, y, q) for y in range(4)]
        for pair in combinations(range(4), 2):
            i, j = pair
            k, l = sorted(set(range(4)) - set(pair))
            a, b = rows[k] & 7, rows[i] & 56
            vector = q << 6 | a | b
            if (rows[j] & 56) == b and (rows[l] & 7) == a and vector not in span(targets):
                targets.append(vector)
                pairs.append(pair)
    assert len(targets) == n
    return targets, pairs

LAYOUTS = {
    10: (
        [119, 192, 512, 569, 640, 832, 868, 901, 907, 1011],
        [[2, 5, 1, 4], [3, 5, 8, 1, 9], [3, 6, 0, 7], [2, 6, 9, 0, 4]],
    ),
    11: (
        [117, 192, 256, 261, 266, 318, 768, 772, 832, 941, 1082, 1088],
        [[1, 6, 8, 11, 2], [0, 6, 9, 10, 3], [1, 7, 8, 11, 5], [0, 7, 9, 10, 4]],
    ),
}


def verify_asymmetric():
    for n in GRAPHS:
        targets, pairs = axes(n)
        table, read = LAYOUTS[n]
        for pair in pairs:
            outside = tuple(y for y in range(4) if y not in pair)
            right = [((pair, outside)[x & 1])[x >> 1] for x in range(4)]
            assert sorted(right) == list(range(4))
        assert max(map(len, read)) == 5
        assert len(table) == (10 if n == 10 else 12)
        left = [(1, 2, 4), (8, 16, 32)]
        canonical = [[graph(n, y, 1 << j) for j in range(n - 6)] for y in range(4)]
        forms = [[table[j] for j in indices] for indices in read]
        encode = [[span(forms[y])[row] for row in canonical[y]] for y in range(4)]
        decode = [[span(left[int(y not in pair)] + tuple(canonical[y]))[target] for y in range(4)]
                  for target, pair in zip(targets, pairs)]
        covered = set()
        for w in range(1 << n):
            db = tuple(parity(row & w) for row in targets)
            covered.add(db)
            for y in range(4):
                physical = sum(parity(row & w) << i for i, row in enumerate(forms[y]))
                right = sum(parity(c & physical) << i for i, c in enumerate(encode[y]))
                left_words = [sum(parity(row & w) << i for i, row in enumerate(rows)) for rows in left]
                for target, pair in enumerate(pairs):
                    assert parity(decode[target][y] & (left_words[int(y not in pair)] | right << 3)) == db[target]
        assert len(covered) == 1 << n
        print('asymmetric terminal',n,4*n*(1<<n))

verify_asymmetric()
