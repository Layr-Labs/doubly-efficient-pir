from random import Random
from subprocess import check_output
import sys

from thin_extended_replay import compare as prior
from thin_head_replay import option, pack_component, polar, recover_component, state_widths


def compare(n):
    before=prior(n)[1]
    best,selected=before,None
    b,r=divmod(n,1<<20)
    if 2<=b<=7 and 0<r<=65535:
        width=(((1<<b)+1)**32-1).bit_length()
        T=2048*width
        S=(1<<20)*width
        raw=(T+r,T+r+40,S+r)
        if raw[0]<best[0] and raw[1]<=best[1]:
            best,selected=raw,(b,width,None)
        if r>=64:
            (t,_,right),plan=option(r,3)
            coded=(T+t,T+t+40,S+right)
            if coded[0]<best[0] and coded[1]<=best[1]:
                best,selected=coded,(b,width,plan)
    return before,best,selected


def project(mask):
    return (mask&7)|(((mask>>10)&7)<<3)


def embed(word):
    return (word&7)|((word>>3)<<10)


def fixture(b,r,local_target):
    n=(b<<20)+r
    before,after,selected=compare(n)
    assert selected and after[0]<before[0] and after[1]<=before[1]
    _,width,plan=selected
    seed=Random(128985+n)
    if plan:
        d,w,tail,_,_=plan
        original=tuple(seed.getrandbits(w) for _ in range(1<<(2*d)))
        literal=seed.getrandbits(tail)
        segments=pack_component(original,literal,plan)
        lengths=state_widths(plan)
        at_word=local_target<(w<<6)
        word,k=divmod(local_target,w) if at_word else (0,local_target-(w<<6))
        expected=((original[word] if at_word else literal)>>k)&1
    else:
        literal=seed.getrandbits(r)
        segments=(0,literal)
        lengths=(0,r)
        word,k,at_word,expected=0,local_target,False,(literal>>local_target)&1
    left,right=tuple((width<<20)+s for s in lengths)
    assert max(left,right)<=38*n and right==after[2]
    fields=[embed(word)]
    for value,bits in zip(segments,lengths,strict=True):
        fields.append(bits)
        fields.extend((value>>j)&((1<<64)-1) for j in range(0,bits,64))
    return (fields,(before,after,selected),(segments,plan,word,k,at_word,expected),
            (left,right))


def verify(exe):
    examples=((2,1,0),(3,64,35),(4,483,451),(5,512,15),(6,4095,4050),(7,65535,65534))
    samples=[fixture(*example) for example in examples]
    field_stream='\n'.join(' '.join(map(str,row[0])) for row in samples)+'\n'
    lines=iter(check_output([exe,'--projected',*map(str,range(2,8))],
                             input=field_stream,text=True).splitlines())
    assert next(lines)=='exact cone masks 1048576 offsets 32768'
    total=0
    for (b,r,_),(_,quotes,local,states) in zip(examples,samples,strict=True):
        segments,plan,word,k,at_word,expected=local
        for _ in range(32):
            prefix,a,z,i=next(lines).rsplit(' ',3)
            assert prefix=='joint masks'
            a,z,i=int(a),int(z),int(i)
            masks=(project(a),project(z))
            assert i==embed(word) and masks[1]==masks[0]^polar(word,3)
            if plan:
                value,literal,T=recover_component(segments,plan,word,masks)
            else:
                value,literal,T=0,segments[1],r
            assert ((value if at_word else literal)>>k)&1==expected
            assert T+2048*quotes[2][1]==quotes[1][0]
            total+=1
        bwidth=quotes[2][1]
        assert next(lines)==f'width {b} packet {bwidth} addressed recoveries 32 state {bwidth<<20} probes {2048*bwidth} wire {2048*bwidth+40}'
        print('projected packed quote',(b<<20)+r,*quotes[:2],states,flush=True)
    assert next(lines,None) is None
    print('projected packed widths and addressed cases',len(samples),total,flush=True)


if __name__=='__main__':
    verify(sys.argv[1])
