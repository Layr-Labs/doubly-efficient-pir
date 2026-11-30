from compact_peak_bins_replay import compare as incumbent
from replay import best_local_width, two_word_prices


CROPS = ((12, 3, range(1, 14)), (20, 5, range(2, 8)))


def previous_quote(n):
    if n < 65536:
        width = best_local_width(n)
        probes, replies, state = two_word_prices(n, width)
        words = (n-1)//width
        return probes, replies + 2*max(0, words.bit_length()-1), state
    return incumbent(n)[1]


def compare(n):
    before = previous_quote(n)
    for q, t, widths in CROPS:
        b, tail = divmod(n, 1 << q)
        if b in widths and not tail:
            ring = (1 << b) + 1
            width = (ring**(1 << t) - 1).bit_length()
            probes = (2 << (2*t))*width
            offer = probes, probes + 2*q, (1 << q)*width
            if probes < before[0] and offer[1] <= before[1]:
                assert offer[2] <= 38*n
                return before, offer, b
    return before, before, None


GRAPH=(0,0,0,15,0,10,3,6)
CUBIC=(8,17,18,20,25,28,32,40,52,64,72,82,84,96,104)


def graph_cube(b):
    L=(((1<<b)+1)**8-1).bit_length()
    return L,(33<<13) if b==2 else L<<14


def graph_quote(n):
    from inverse_f64_replay import bit_head_quote

    prior=bit_head_quote(n)
    b,r=divmod(n,1<<14)
    if 1<=b<=13 and r<=255:
        L,right=graph_cube(b)
        probes=256*L+r
        offer=(probes,probes+28,right)
        if offer[0]<prior[1][0] and offer[1]<=prior[1][1]:
            assert offer[2]+r<=38*n
            return prior[1],offer,(b,r,L)
    return prior


def graph_suffix_quote(n):
    from inverse_f64_replay import walsh_tail_plan

    prior=graph_quote(n)
    b,r=divmod(n,1<<14)
    if 1<=b<=13 and r:
        L,head=graph_cube(b)
        t,R,width,modes,literal=walsh_tail_plan(r,range(1,33))
        T=256*L+t
        offer=(T,T+28,head+R)
        if T<prior[1][0] and offer[1]<=prior[1][1] and max(head+r,offer[2])<=38*n:
            return prior[1],offer,(b,r,L,width,modes,literal)
    return prior


def graph_padded_quote(n):
    prior=graph_suffix_quote(n)
    b,rest=divmod(n,1<<14)
    b+=1
    if rest and b<=13:
        L,R=graph_cube(b)
        T=256*L
        offer=(T,T+28,R)
        if T<prior[1][0] and offer[1]<=prior[1][1] and R<=38*n:
            return prior[1],offer,(b,(b<<14)-n)
    return prior


def graph_rounded_quote(n,banked=False):
    from inverse_f64_replay import priced_walsh_block,tail_block_options

    prior=graph_rounded_quote(n) if banked else graph_padded_quote(n)
    b,r=divmod(n,1<<14)
    if 1<=b<=13 and r:
        L,head=graph_cube(b)
        options=[]
        for w in range(1,33):
            q=((r+w-1)//w-1).bit_length()
            volume=w<<q
            if q>14 or head+volume>38*n or (volume==r and not banked):
                continue
            if banked:
                rows=tail_block_options(w,q)
            else:
                t,state,d=priced_walsh_block(w,q)
                rows=((state,t,d,0),)
            for state,t,d,k in rows:
                if bool(k)==banked and head+state<=38*n:
                    options.append((t,state,w,q,d,k))
        if options:
            t,state,w,q,d,k=min(options)
            T=256*L+t
            offer=(T,T+28,head+state)
            if T<prior[1][0] and offer[1]<=prior[1][1]:
                plan=(b,r,w,q,d)
                return prior[1],offer,('banked',*plan,k) if banked else plan
    return prior


def graph_banked_quote(n):
    return graph_rounded_quote(n,True)


def graph_certificate():
    for beta in range(128):
        q=sum((beta&x)==x for x in CUBIC)&1
        total=sum((-1)**((beta&(i|v<<3)).bit_count()&1)
                  for i,v in enumerate(GRAPH))
        assert beta==0 or not total or q
    print('cubic graph support checked 128')


def graph_price_replay(extended=False):
    graph_certificate()
    wins=0
    quote=graph_suffix_quote if extended else graph_quote
    tails=(255,256,511,1023,2047,4095,8191,8192,12287,16383) if extended else (0,1,29,255)
    for b in range(1,14):
        for r in tails:
            n=(b<<14)+r
            before,after,plan=quote(n)
            if plan and len(plan)==(6 if extended else 3) and plan[:2]==(b,r):
                print('cubic graph guard',n,before,after,plan,flush=True)
                wins+=1
    print('cubic graph strict guarded prices',wins,flush=True)


def graph_padded_replay(rounded=False,banked=False):
    if banked:
        quote,shift,arity,kind=graph_banked_quote,0,7,'banked suffix'
        tails=(29,127,255,256,511,512,777,1023,1024,1333,2047,3099,4095,4096,6143,7777,8191,8192,10023,12287,15001,16383)
    elif rounded:
        quote,shift,arity,kind=graph_rounded_quote,0,5,'rounded suffix'
        tails=(29,127,255,511,777,1023,1333,2047,3099,4095,6143,7777,8191,8192,10023,12287,15001,16383)
    else:
        quote,shift,arity,kind=graph_padded_quote,1,2,'padded'
        tails=(4095,6143,8191,8192,10239,12287,14335,15359,16383)
    wins=0
    for b in range(1,14):
        for r in tails:
            n=((b-shift)<<14)+r
            before,after,plan=quote(n)
            if plan and len(plan)==arity:
                print('cubic graph',kind,'guard',n,before,after,plan,flush=True)
                wins+=1
    print('cubic graph',kind,'strict prices',wins,flush=True)


if __name__ == '__main__':
    import sys

    if sys.argv[1:]==['--cubic-graph-banked-suffix']:
        graph_padded_replay(banked=True)
        sys.exit()
    if sys.argv[1:] in (['--cubic-graph-padded'],['--cubic-graph-rounded-suffix']):
        graph_padded_replay(sys.argv[1]=='--cubic-graph-rounded-suffix')
        sys.exit()
    if sys.argv[1:] in (['--cubic-graph'],['--cubic-graph-suffix']):
        graph_price_replay(sys.argv[1]=='--cubic-graph-suffix')
        sys.exit()
    for n in (2, 3, 27, 4095, 4097, 57344, 65535, 65536):
        before, after, selected = compare(n)
        assert before == after and selected is None and before[2] <= n
    print('ordinary fallback lengths 8', flush=True)
    wins = 0
    for q, _, widths in CROPS:
        for width in widths:
            n = width << q
            before, after, selected = compare(n)
            assert selected == width and after[0] < before[0] and after[1] < before[1]
            print('packed Gold quote', n, before, after, flush=True)
            wins += 1
    print('packed Gold strict T/C', wins, wins, wins, flush=True)
