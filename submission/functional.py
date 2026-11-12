"""Functional reference for the proposed raw PIR/blocked preprocessing.
Python integer operations are reference conveniences, NOT unit-cost target
RAM operations. setup.md gives the separately charged bit algorithms.
No dependency beyond the Python standard library; explicit test coins.
"""
from itertools import combinations
from math import comb
from random import Random
from pathlib import Path
import json,sys,time

class Packed:
    def __init__(self, count, width=2, extra=0):
        self.count=count;self.width=width;self.bits=count*width+extra
        self.data=bytearray((self.bits+7)//8);self.reads=0
    def bit(self, at):
        assert 0<=at<self.bits;self.reads+=1
        return(self.data[at>>3]>>(at&7))&1
    def putbit(self, at, value):
        assert 0<=at<self.bits and value in(0,1)
        mask=1<<(at&7)
        if value:self.data[at>>3]|=mask
        else:self.data[at>>3]&=255^mask
    def get(self, i, width=None):
        assert 0<=i<self.count
        return sum(self.bit(self.width*i+j)<<j for j in range(self.width if width is None else width))
    def put(self, i, value):
        assert 0<=i<self.count and 0<=value<1<<self.width
        for j in range(self.width):self.putbit(self.width*i+j,(value>>j)&1)
    def erase(self):
        for i in range(len(self.data)):self.data[i]=0

class Walk:
    """Literal binary-index digit flips and mod4 weight update.
    Cached host integers only interpret the register value in this reference.
    """
    def __init__(self, d):
        self.d=d;self.digits=[0]*d;self.value=0;self.reverse=(1<<d)-1
        self.residue=0;self.visits=0
    @property
    def parity(self):return self.residue&1
    @property
    def quadratic(self):return(self.residue^(self.residue>>1))&1
    def advance(self):
        for j in range(self.d):
            old=self.digits[j];self.digits[j]=1-old;self.visits+=1
            self.residue=(self.residue+(1 if old==0 else -1))&3
            self.value^=1<<j;self.reverse^=1<<j
            if old==0:return False
        return True

def check_macro_schedule():
    def increment(bits,lo,width):
        visits=0
        for j in range(width):
            old=bits[lo+j];bits[lo+j]=1-old;visits+=1
            if old==0:return False,visits
        return True,visits
    for d in range(2,13):
        N=1<<d
        for b in range(1,min(d,3)+1):
            k=1<<b;M=N//k;bits=[0]*(d+1);high_visits=low_visits=0
            for x in range(M):
                for z in range(k):
                    for e in range(2):
                        assert sum(v<<j for j,v in enumerate(bits))==2*(z*M+x)+e
                        bits[0]^=1
                    overflow,visits=increment(bits,1+d-b,b);high_visits+=visits
                    assert overflow==(z==k-1)
                overflow,visits=increment(bits,1,d-b);low_visits+=visits
                assert overflow==(x==M-1)
            assert not any(bits)and high_visits<=2*N and low_visits<=2*N
    return True

def width_for(p):
    m=(p-1).bit_length();return 1<<(m-1).bit_length()

def make_table(k,p,width):
    assert k>0 and k&(k-1)==0 and width&(width-1)==0
    out=Packed((1<<(width*k))*k,width)
    for pattern in range(1<<(width*k)):
        values=[(pattern>>(width*z))&((1<<width)-1)for z in range(k)]
        if any(v>=p for v in values):continue
        for y in range(k):
            total=sum(v*(-1 if(z&y).bit_count()&1 else 1)for z,v in enumerate(values))%p
            out.put(pattern*k+y,total)
    return out

def reference_walsh(values,p):
    out=list(values);step=1
    while step<len(out):
        for base in range(0,len(out),2*step):
            for j in range(step):
                a=out[base+j];b=out[base+j+step]
                out[base+j]=(a+b)%p;out[base+j+step]=(a-b)%p
        step*=2
    return out

def blocked_walsh(source,d,p,forced_b=None):
    N=1<<d;width=source.width;assert source.count==N
    if forced_b is None and d<8*width:
        vals=reference_walsh([source.get(i)for i in range(N)],p)
        for i,v in enumerate(vals):source.put(i,v)
        return source
    if forced_b is None:
        limit=d//(4*width);k=1<<(limit.bit_length()-1);b=k.bit_length()-1
    else:b=forced_b
    assert 1<=b<=d
    k=1<<b;table=make_table(k,p,width)
    a=source;dest=Packed(N,width);remaining=d
    while remaining>=b:
        M=N//k
        for x in range(M):
            pattern=0
            for zz in range(k):pattern|=a.get(zz*M+x)<<(width*zz)
            for yy in range(k):dest.put(x*k+yy,table.get(pattern*k+yy))
        a,dest=dest,a;remaining-=b
    while remaining:
        for j in range(N//2):
            u=a.get(j);v=a.get(j+N//2)
            dest.put(2*j,(u+v)%p);dest.put(2*j+1,(u-v)%p)
        a,dest=dest,a;remaining-=1
    dest.erase();table.erase()
    return a

def parameters(n):
    assert n>=2;d=2
    while(1<<d)<n:d+=2
    return d,d//4

def gamma_bits(n):
    binary=bin(n)[2:];return[0]*(len(binary)-1)+list(map(int,binary))

def reference_header_bits(n):
    assert n>=2
    old=gamma_bits(n);binary=list(map(int,bin(n)[2:]));alternate=[1]+gamma_bits(len(binary))+binary[1:]
    return alternate if len(alternate)<len(old)else old

def reference_decode_header_at(state,at):
    start=at;first=state.bit(at);at+=1
    if first==0:
        zeros=1
        while state.bit(at)==0:zeros+=1;at+=1
        at+=1;value=1
        for _ in range(zeros):value=2*value+state.bit(at);at+=1
    else:
        zeros=0
        while state.bit(at)==0:zeros+=1;at+=1
        at+=1;length=1
        for _ in range(zeros):length=2*length+state.bit(at);at+=1
        value=1
        for _ in range(length-1):value=2*value+state.bit(at);at+=1
    assert value>=2
    return value,at-start

SMALL_HEADERS={2:(1,1),3:(0,1),4:(1,0,1),5:(0,0,1,0),6:(1,0,0,1,0),7:(0,0,1,1)}

def pre_small_header_bits(n):
    return list(SMALL_HEADERS[n])if n in SMALL_HEADERS else reference_header_bits(n)

def prior_header_bits(n):
    if n in SMALL_HEADERS:return list(SMALL_HEADERS[n])
    length=n.bit_length();inner={7:[0,0,1,1],9:[0,0,0,1,0,0]}.get(length,gamma_bits(length))
    alternate=[1]+inner+list(map(int,bin(n)[3:]));old=gamma_bits(n)
    return alternate if len(alternate)<len(old)else old

def header_bits(n):
    return [0]*6+list(map(int,bin(n)[3:]))if n.bit_length()==8 else prior_header_bits(n)

def finish_gamma(state,at,zeros):
    while state.bit(at)==0:zeros+=1;at+=1
    at+=1;value=1
    for _ in range(zeros):value=2*value+state.bit(at);at+=1
    return value,at

def decode_header_at(state,at):
    start=at;a=state.bit(at);b=state.bit(at+1);at+=2
    if b==1:return(2 if a else 3),2
    c=state.bit(at);at+=1
    if a==0:
        if c:
            d=state.bit(at);return(7 if d else 5),4
        zeros=3
        while zeros<6:
            bit=state.bit(at);at+=1
            if bit:
                value=1
                for _ in range(zeros):value=2*value+state.bit(at);at+=1
                return value,at-start
            zeros+=1
        value=1
        for _ in range(7):value=2*value+state.bit(at);at+=1
        return value,at-start
    if c:return 4,3
    d=state.bit(at);at+=1
    if d:
        e=state.bit(at);at+=1
        if e==0:return 6,5
        length=7
    else:
        zeros=3
        while state.bit(at)==0:zeros+=1;at+=1
        at+=1;length=1
        if zeros==3:
            x=state.bit(at);y=state.bit(at+1);at+=2
            if x==0 and y==0:length=9
            else:
                length=2*(4+2*x+y)+state.bit(at);at+=1
        else:
            for _ in range(zeros):length=2*length+state.bit(at);at+=1
    value=1
    for _ in range(length-1):value=2*value+state.bit(at);at+=1
    assert value>=8
    return value,at-start

def read_header(state,N):return decode_header_at(state,state.width*N)

def preprocess(bits,t,p=3):
    n=len(bits);d,l=parameters(n);N=1<<d;width=width_for(p)
    a=Packed(N,width);walk=Walk(d)
    for bit in bits:
        v=bit
        if t==0 and walk.quadratic:v=(-v)%p
        a.put(walk.value,v);walk.advance()
    for _ in range(n,N):a.put(walk.value,0);walk.advance()
    assert walk.value==0 and walk.residue==0 and walk.visits==2*N-2
    for j in range(n):bits[j]=0
    H=blocked_walsh(a,d,p);header=header_bits(n);out=Packed(N,width,len(header));walk=Walk(d)
    for _ in range(N):
        assert walk.reverse==N-1-walk.value
        v=H.get(walk.value if walk.parity==0 else walk.reverse)
        if walk.quadratic:v=(-v)%p
        out.put(walk.value,(int(v!=0)|(int(v==2)<<1)) if p==3 else v);walk.advance()
    assert walk.visits==2*N-2 and walk.residue==0
    for j,v in enumerate(header):out.putbit(width*N+j,v)
    H.erase()
    if a is not H:a.erase()
    return out

def offsets(d,l):
    def visit(start,depth,mask,k):
        yield mask
        if depth<k:
            for j in range(start,d):yield from visit(j+1,depth+1,mask^(1<<j),k)
    yield from visit(0,0,0,l)
    if l:
        full=(1<<d)-1
        for mask in visit(0,0,0,l-1):yield full^mask

def coefficients(d,p):
    l=d//4;G=[]
    for w in range(d+1):
        s=w+w%2
        if s%4==0:h=4**l if w==0 else 0
        else:
            k=(s-2)//4
            h=sum((-1)**a*4**a*comb(k,a)*comb(2*(l-a),l-a)for a in range(min(k,l)+1))
        G.append(h*pow(4**l,-1,p)%p)
    coeff=[]
    for j in range(d+1):
        h=0
        for w in range(d+1):
            K=sum((-1)**a*comb(j,a)*comb(d-j,w-a)for a in range(max(0,w-d+j),min(w,j)+1))
            h+=K*G[w]
        coeff.append(h*pow(1<<d,-1,p)%p)
    for j,c in enumerate(coeff):assert not c or j<=l or j>=d-l+1
    return coeff

def physical_offset(d,u):
    # For d=0 mod4 pull Fourier labels back through L; d=2 mod4 keeps its prior protocol.
    return u^(((1<<d)-1)if d%4==0 and u.bit_count()%2 else 0)

def active_volume(d,p=3):
    cs=coefficients(d,p);l=d//4
    return sum(comb(d,w)for w in range(d+1)if(w<=l or w>=d-l+1)and cs[w])

def answer(state,n,q,p=3):
    d,l=parameters(n);N=1<<d;assert 0<=q<N;state.reads=0
    value,H=read_header(state,N);assert value==n;cs=coefficients(d,p);K=active_volume(d,p);m=(p-1).bit_length();reply=Packed(K,m);pos=0
    for u in offsets(d,l):
        if cs[u.bit_count()]==0:continue
        at=q^physical_offset(d,u)
        if p==3:
            nonzero=state.bit(2*at);value=(1+state.bit(2*at+1))if nonzero else 0
        else:value=state.get(at,width=m)
        reply.put(pos,value);pos+=1
    assert pos==K and H+K<=state.reads<=H+m*K
    return reply

def Q(x):w=x.bit_count();return(w*(w+1)//2)&1

def recover(n,index,r,reply0,reply1,p=3):
    d,l=parameters(n);assert 1<=index<=n;target=index-1;cs=coefficients(d,p);total=0;pos=0
    for u in offsets(d,l):
        c=cs[u.bit_count()]
        if c==0:continue
        v=physical_offset(d,u);a=reply0.get(pos);b=reply1.get(pos);pos+=1
        total+=c*((-1 if Q(r^target^v)else 1)*a+(-1 if Q(r^v)^Q(target)else 1)*b)
    assert pos==reply0.count==reply1.count
    result=total*pow(2,-1,p)%p;assert result in(0,1);return result

# Functional guarded direct sum; written proof charges every word operation.
def reference_plan(n):
    d,l=parameters(n);N=1<<d;V=sum(comb(d+1,j)for j in range(l+1));H=len(gamma_bits(n))
    full=dict(mode='cube',d=d,N=N,V=V,R=d,T=4*V+2*H,C=2*d+4*V,S=8*((2*N+H+7)//8))
    left=n;base=0;blocks=[]
    while left>=4:
        dd=2*((left.bit_length()-1)//2);size=1<<dd;vv=sum(comb(dd+1,j)for j in range(dd//4+1))
        blocks.append(dict(size=size,d=dd,V=vv,base=base));base+=size;left-=size
    r=left;M=n-r;vv=sum(b['V']for b in blocks);R=sum(b['d']for b in blocks)
    batch=dict(mode='batch',blocks=blocks,r=r,M=M,V=vv,R=R,T=4*vv+r+2*H,C=2*R+4*vv+r,S=8*((2*M+r+H+7)//8))
    assert batch['S']<=full['S']
    eligible=all(batch[k]<=full[k]for k in ['S','T','C'])and any(batch[k]<full[k]for k in ['S','T','C'])
    return batch if eligible else full

def batch_candidate(n):
    left=n;base=0;blocks=[];H=len(gamma_bits(n))
    while left>=4:
        dd=2*((left.bit_length()-1)//2);size=1<<dd;vv=sum(comb(dd+1,j)for j in range(dd//4+1))
        blocks.append(dict(size=size,d=dd,V=vv,base=base));base+=size;left-=size
    r=left;M=n-r;V=sum(b['V']for b in blocks);R=sum(b['d']for b in blocks)
    return dict(mode='batch',blocks=blocks,r=r,M=M,V=V,R=R,T=4*V+r+2*H,C=2*R+4*V+r,S=8*((2*M+r+H+7)//8))

def active_reference_plan(n):
    parent=reference_plan(n)
    # Retain every parent batch; only add a batch when it dominates the
    # parent's actually filtered full cube on all three exact prices.
    if parent['mode']=='batch':return parent
    candidate=batch_candidate(n);F0=layout_filtered_stats(n,parent);F1=layout_filtered_stats(n,candidate)
    eligible=candidate['S']<=parent['S']and F1['T']<=F0['T']and F1['C']<=F0['C']
    strict=candidate['S']<parent['S']or F1['T']<F0['T']or F1['C']<F0['C']
    return candidate if eligible and strict else parent

def exact_reference_plan(n,include_exact=True):
    parent=active_reference_plan(n);full=None
    if parent['mode']!='batch':
        if not include_exact or n!=parent['N']:return parent
        full=parent;parent=batch_candidate(n)
    blocks=[]
    for b in parent['blocks']:
        d=b['d'];k=active_volume(d)
        if d>=4 and 4*active_volume(d-2)<=k and 16*active_volume(d-2)+8*(d-2)<=4*k+2*d:
            size=b['size']//4;dd=d-2;V=sum(comb(dd+1,j)for j in range(dd//4+1))
            blocks.extend(dict(size=size,d=dd,V=V,base=b['base']+i*size)for i in range(4))
        else:blocks.append(b.copy())
    if full is not None and blocks==parent['blocks']:return full
    V=sum(b['V']for b in blocks);R=sum(b['d']for b in blocks);r=parent['r'];H=len(gamma_bits(n))
    return dict(mode='batch',blocks=blocks,r=r,M=parent['M'],V=V,R=R,T=4*V+r+2*H,C=2*R+4*V+r,S=parent['S'])

def quarter_reference_plan(n,include_padded=True):
    parent=exact_reference_plan(n)
    if not include_padded or parent['mode']!='cube' or parent['d']<4:return parent
    dd=parent['d']-2;size=1<<dd;count=(n+size-1)//size;V0=sum(comb(dd+1,j)for j in range(dd//4+1));H=len(gamma_bits(n))
    blocks=[dict(size=size,d=dd,V=V0,base=i*size)for i in range(count)]
    M=count*size;V=count*V0;R=count*dd
    candidate=dict(mode='batch',blocks=blocks,r=0,M=M,V=V,R=R,T=4*V+2*H,C=2*R+4*V,S=8*((2*M+H+7)//8))
    F0=layout_filtered_stats(n,parent);F1=layout_filtered_stats(n,candidate)
    eligible=candidate['S']<=parent['S']and F1['T']<=F0['T']and F1['C']<=F0['C']
    strict=candidate['S']<parent['S']or F1['T']<F0['T']or F1['C']<F0['C']
    return candidate if eligible and strict else parent

def layout_reference_plan(n,include_levels=True):
    parent=quarter_reference_plan(n)
    if not include_levels or parent['mode']!='cube':return parent
    best=parent;F=layout_filtered_stats(n,parent);H=len(gamma_bits(n))
    for level in[2,3,4]:
        e=parent['d']-2*level
        if e<2:continue
        q=1<<e;count=(n+q-1)//q;V0=sum(comb(e+1,j)for j in range(e//4+1));M=count*q;V=count*V0;R=count*e
        blocks=[dict(size=q,d=e,V=V0,base=i*q)for i in range(count)]
        candidate=dict(mode='batch',blocks=blocks,r=0,M=M,V=V,R=R,T=4*V+2*H,C=2*R+4*V,S=8*((2*M+H+7)//8))
        G=layout_filtered_stats(n,candidate)
        eligible=candidate['S']<=best['S']and G['T']<=F['T']and G['C']<=F['C']
        strict=candidate['S']<best['S']or G['T']<F['T']or G['C']<F['C']
        if eligible and strict:best=candidate;F=G
    return best

def guarded_plan(n):
    P=layout_reference_plan(n).copy();oldH=len(gamma_bits(n));newH=len(header_bits(n))
    payload=2*P['N']if P['mode']=='cube'else 2*P['M']+P['r']
    P['S']=8*((payload+newH+7)//8);P['T']-=2*(oldH-newH)
    return P

def header_reference_plan(n):
    P=layout_reference_plan(n).copy();oldH=len(gamma_bits(n));H=len(prior_header_bits(n))
    payload=2*P['N']if P['mode']=='cube'else 2*P['M']+P['r'];P['S']=8*((payload+H+7)//8);P['T']-=2*(oldH-H);return P

def reference_filtered_stats(n,P=None):
    P=header_reference_plan(n)if P is None else P;F=layout_filtered_stats(n,P);F['T']-=2*(len(gamma_bits(n))-len(prior_header_bits(n)));return F

def guarded_preprocess(bits,t):
    n=len(bits);P=guarded_plan(n)
    if P['mode']=='cube':return preprocess(bits,t)
    M=P['M'];r=P['r'];H=header_bits(n);out=Packed(M,2,(r if t==0 else 0)+len(H))
    for b in P['blocks']:
        local_bits=bits[b['base']:b['base']+b['size']]
        local_bits.extend([0]*(b['size']-len(local_bits)))
        local=preprocess(local_bits,t)
        for j in range(2*b['size']):out.putbit(2*b['base']+j,local.bit(j))
        local.erase()
    if t==0:
        for j in range(r):out.putbit(2*M+j,bits[M+j])
    at=2*M+(r if t==0 else 0)
    for j,v in enumerate(H):out.putbit(at+j,v)
    for j in range(n):bits[j]=0
    return out

def guarded_queries(n,index,coins):
    P=guarded_plan(n);assert 1<=index<=n
    if P['mode']=='cube':
        assert len(coins)==1 and 0<=coins[0]<P['N']
        return coins.copy(),[coins[0]^(index-1)]
    assert len(coins)==len(P['blocks']);q1=[]
    for r,b in zip(coins,P['blocks']):
        assert 0<=r<b['size'];local=index-b['base'] if b['base']<index<=b['base']+b['size']else 1
        q1.append(r^(local-1))
    return coins.copy(),q1

def layout_filtered_stats(n,P=None):
    P=guarded_plan(n)if P is None else P;ds=[P['d']]if P['mode']=='cube'else[b['d']for b in P['blocks']]
    cs=[coefficients(d,3)for d in ds];ks=[active_volume(d)for d in ds];K=sum(ks);r=0 if P['mode']=='cube'else P['r'];H=len(gamma_bits(n))
    return dict(K=K,ks=ks,cs=cs,T=4*K+r+2*H,C=2*P['R']+4*K+r)

def filtered_stats(n,P=None):
    P=guarded_plan(n)if P is None else P;F=layout_filtered_stats(n,P);F['T']-=2*(len(gamma_bits(n))-len(header_bits(n)));return F

def guarded_answer(state,n,queries,t):
    P=guarded_plan(n)
    if P['mode']=='cube':return answer(state,n,queries[0])
    F=filtered_stats(n,P);assert len(queries)==len(P['blocks']);state.reads=0;value,H=decode_header_at(state,2*P['M']+(P['r']if t==0 else 0))
    assert value==n;reply=Packed(F['K'],2,P['r']if t==0 else 0);position=0
    for q,b,cs in zip(queries,P['blocks'],F['cs']):
        for w in offsets(b['d'],b['d']//4):
            if cs[w.bit_count()]==0:continue
            pos=b['base']+(q^physical_offset(b['d'],w));nz=state.bit(2*pos);value=1+state.bit(2*pos+1)if nz else 0
            reply.put(position,value);position+=1
    assert position==F['K']
    if t==0:
        for j in range(P['r']):reply.putbit(2*F['K']+j,state.bit(2*P['M']+j))
    tail=P['r']if t==0 else 0
    assert H+F['K']+tail<=state.reads<=H+2*F['K']+tail
    return reply

class FieldReplyView:
    def __init__(self,parent,start,count):self.parent=parent;self.start=start;self.count=count
    def get(self,j):
        assert 0<=j<self.count
        return self.parent.get(self.start+j)

def guarded_recover(n,index,coins,replies):
    P=guarded_plan(n);F=filtered_stats(n,P)
    for reply in replies:
        for j in range(reply.bits):reply.bit(j)
    if P['mode']=='cube':return recover(n,index,coins[0],*replies)
    if index>P['M']:return replies[0].bit(2*F['K']+index-P['M']-1)
    pos=0
    for j,b in enumerate(P['blocks']):
        if b['base']<index<=b['base']+b['size']:
            return recover(b['size'],index-b['base'],coins[j],*[FieldReplyView(r,pos,F['ks'][j])for r in replies])
        pos+=F['ks'][j]
    raise AssertionError('target outside public partition')

def guarded_test(large=False,out=None,skip_base=False):
    base_receipt=dict(query_cases=0,scope='no fresh base-helper run; historical52 only, new headers checked separately');started=time.time();rng=Random(51112026);records=[];cases=0
    for n in range(2,9):
        P=guarded_plan(n);widths=[P['d']]if P['mode']=='cube'else[b['d']for b in P['blocks']]
        assert sum(widths)==P['R']
        for word in range(1<<n):
            bits=[(word>>j)&1 for j in range(n)];states=[guarded_preprocess(bits.copy(),t)for t in[0,1]]
            for target in range(1,n+1):
                for coinword in range(1<<P['R']):
                    coins=[];at=0
                    for w in widths:coins.append((coinword>>at)&((1<<w)-1));at+=w
                    qq=guarded_queries(n,target,coins);rr=[guarded_answer(states[t],n,qq[t],t)for t in[0,1]]
                    assert guarded_recover(n,target,coins,rr)==bits[target-1];cases+=1
    records.append(dict(stage='actual_guarded_exhaustive_all_DB_target_coins_n2through8',query_cases=cases,passed=True))
    for n in[15,17,63,65,185,191,255,257,304,305,308,364,365,383,1025,3877,3991,4095,4097,5888,6844,4096]+([65535,65536,65537]if large else[]):
        P=guarded_plan(n);F=filtered_stats(n,P);Q=header_reference_plan(n);G=reference_filtered_stats(n,Q);assert P['S']<=Q['S']and F['T']<=G['T']and F['C']<=G['C'];bits=[rng.randrange(2)for _ in range(n)];states=[guarded_preprocess(bits.copy(),t)for t in[0,1]]
        assert max(len(s.data)*8 for s in states)==P['S']
        widths=[P['d']]if P['mode']=='cube'else[b['d']for b in P['blocks']]
        for target in sorted(set([1,n,n//2]+[rng.randrange(1,n+1)for _ in range(3)])):
            for _ in range(3):
                coins=[rng.getrandbits(w)for w in widths];qq=guarded_queries(n,target,coins);rr=[guarded_answer(states[t],n,qq[t],t)for t in[0,1]]
                assert guarded_recover(n,target,coins,rr)==bits[target-1];assert sum(s.reads for s in states)<=F['T']<=P['T'];assert 2*P['R']+sum(r.bits for r in rr)==F['C']<=P['C'];cases+=1
        records.append(dict(stage='actual_guarded_full_preprocessing_retrievals',n=n,mode=P['mode'],S=P['S'],T_worst=F['T'],C=F['C'],parent_S=Q['S'],parent_T=G['T'],parent_C=G['C'],passed=True));print(json.dumps(records[-1]),flush=True)
    r=dict(passed=True,base_helper_query_cases=base_receipt['query_cases'],actual_guarded_protocol_query_cases=cases,large=large,records=records,seconds=time.time()-started,scope='actual guarded direct-sum finite correctness/counters; new headers tested, no fresh base-helper run; Python indexing not bit cost proof')
    if out:Path(out).write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r),flush=True)
if __name__=='__main__':
    out=sys.argv[sys.argv.index('--out')+1]if'--out'in sys.argv else None
    guarded_test('--large'in sys.argv,out,'--skip-base'in sys.argv)
