from random import Random

from thin_head_replay import (
    compare as upstream, option, pack_component, polar, recover_component, state_widths,
)


def compare(n):
    before=upstream(n)[1]
    after=before
    mode=None
    if 64<=n<65536:
        head,plan=option(n,3)
        if head[0]<after[0] and head[1]<=after[1]:
            after,mode=head,(plan,)
        d,b,tail,field,label=plan
        if tail>=32:
            suffix,suffix_plan=option(tail,2)
            probes=head[0]-tail+suffix[0]
            offer=probes,probes+12,(field<<6)+suffix[2]
            if probes<after[0] and offer[1]<=after[1]:
                after,mode=offer,((d,b,0,field,label),suffix_plan)
    return before,after,mode


def suffix_mask(r):
    return (r&3)|(((r>>3)&3)<<2)


def embed_suffix(word):
    return (word&3)|((word>>2)<<3)


def physical(n):
    _,price,plans=compare(n)
    assert plans
    rng=Random(65352+n)
    inputs=[]
    pieces=[]
    for plan in plans:
        d,b,tail,_,_=plan
        words=tuple(rng.randrange(1<<b) for _ in range(1<<(2*d)))
        literal=rng.getrandbits(tail)
        inputs.append((words,literal))
        pieces.append(pack_component(words,literal,plan))
    lengths=tuple(map(state_widths,plans))
    left,right=(sum(pair[role] for pair in lengths) for role in range(2))
    assert max(left,right)<=2*n and right==price[2]
    joined=list(pieces[0])
    if len(plans)>1:
        for role in range(2):
            joined[role]|=pieces[1][role]<<lengths[0][role]

    cut=plans[0][1]<<6
    targets=tuple(sorted({0,1,cut-1,min(cut,n-1),n-1}))
    count=0
    for i in targets:
        local=0 if i<cut or len(plans)==1 else 1
        offset=i if local==0 else i-cut
        d,b,tail,_,_=plans[local]
        limit=b<<(2*d)
        at_word=offset<limit
        word,k=divmod(offset,b) if at_word else (0,offset-limit)
        lead=word if local==0 else embed_suffix(word)
        wanted=((inputs[local][0][word] if at_word else inputs[local][1])>>k)&1
        for mask in range(1<<6):
            replies=(mask,mask^polar(lead,3))
            bill=0
            for index,plan in enumerate(plans):
                if index==0:
                    local_masks=replies
                    local_word=lead
                    packed=tuple(v&((1<<w)-1) for v,w in zip(joined,lengths[0],strict=True))
                else:
                    local_masks=tuple(map(suffix_mask,replies))
                    local_word=suffix_mask(lead)
                    packed=tuple(v>>w for v,w in zip(joined,lengths[0],strict=True))
                value,literal,bits=recover_component(packed,plan,local_word,local_masks)
                bill+=bits
                if local==index:
                    assert ((value if at_word else literal)>>k)&1==wanted
            assert bill==price[0]
            count+=1
    return count,left,right


if __name__=='__main__':
    for n in (160,175,191,4128,4144,8192,16384,53248):
        print('extended thin addressed',n,*physical(n),flush=True)
    direct=coded=wire=0
    for n in range(2,65536):
        before,after,plans=compare(n)
        assert after[0]<=before[0] and after[1]<=before[1]
        if plans:
            direct+=len(plans)==1
            coded+=len(plans)==2
            wire+=after[1]<before[1]
        if n in (160,191,4096,4128,4144,8192,16384,53248,65535):
            print('extended thin quote',n,before,after,plans,flush=True)
    print('extended thin lengths, direct wins, coded wins, strict wire',
          65534,direct,coded,wire,flush=True)
