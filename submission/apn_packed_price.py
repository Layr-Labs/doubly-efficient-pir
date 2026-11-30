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


def graph_quote(n):
    from inverse_f64_replay import bit_head_quote

    prior=bit_head_quote(n)
    b,r=divmod(n,1<<14)
    if 1<=b<=13 and r<=255:
        L=(((1<<b)+1)**8-1).bit_length()
        probes=256*L+r
        right=(33<<13) if b==2 else (1<<14)*L
        offer=(probes,probes+28,right)
        if offer[0]<prior[1][0] and offer[1]<=prior[1][1]:
            assert offer[2]+r<=38*n
            return prior[1],offer,(b,r,L)
    return prior


def graph_certificate():
    for beta in range(128):
        q=sum((beta&x)==x for x in CUBIC)&1
        total=sum((-1)**((beta&(i|v<<3)).bit_count()&1)
                  for i,v in enumerate(GRAPH))
        assert beta==0 or not total or q
    print('cubic graph support checked 128')


def graph_price_replay():
    graph_certificate()
    wins=0
    for b in range(1,14):
        for r in (0,1,29,255):
            n=(b<<14)+r
            before,after,plan=graph_quote(n)
            if plan and len(plan)==3 and plan[:2]==(b,r):
                print('cubic graph guard',n,before,after,plan,flush=True)
                wins+=1
    print('cubic graph strict guarded prices',wins,flush=True)


if __name__ == '__main__':
    import sys

    if sys.argv[1:]==['--cubic-graph']:
        graph_price_replay()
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
