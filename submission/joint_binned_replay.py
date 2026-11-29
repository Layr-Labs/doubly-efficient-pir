from functools import lru_cache
from itertools import combinations, product
from random import Random

import replay as baseline
from short_ranked_replay import compare, cube_price, encode_binned


@lru_cache(maxsize=4096)
def rank_offers(q, b):
    volume = b << q
    yield_raw = ((volume, volume, 0), 0)
    M = 1 << q
    h = min(b, q)
    G = M >> h
    entries = [yield_raw]
    d0 = baseline.base_dimension(q)
    for d in range(max(1, d0 - 1), min(q, d0 + 3) + 1):
        if ((1 << d) - 1) * 3**q >= M*M:
            continue
        _, omitted, L, cols = baseline.union_omissions(q, d)
        A = len(baseline.elimination(cols[:h], d))
        K = M >> d
        J = min(G, K >> (h - A))
        Gc = G - sum(f % (1 << h) == 0 for f in omitted)
        T = b*(L + K) + h*J + min(J, Gc)
        C = b*L + (b+1)*K
        R = b*(M - len(omitted)) + h*G + Gc
        entries.append(((T, C, R), d))
    return tuple(entries)


def width_plans(n, b):
    M, tail = divmod(n, b)
    dimensions = tuple(q for q in range(M.bit_length()) if M >> q & 1)
    menu = tuple(rank_offers(q, b) for q in dimensions)
    start = []
    sums = [tail, tail, 0]
    for q, choices in zip(dimensions, menu, strict=True):
        _, mode = cube_price(q, b)
        rank = mode[0] if mode else 0
        choice = next(pair for pair in choices if pair[1] == rank)
        start.append(choice)
        for k in range(3):
            sums[k] += choice[0][k]

    for count in range(3):
        for indices in combinations(range(len(menu)), count):
            for replacements in product(*(menu[i] for i in indices)):
                prices = sums.copy()
                ranks = [rank for _, rank in start]
                for i, (cost, rank) in zip(indices, replacements, strict=True):
                    ranks[i] = rank
                    for k in range(3):
                        prices[k] += cost[k] - start[i][0][k]
                prices[1] += 2*max((q for q, d in zip(dimensions, ranks, strict=True) if d), default=0)
                yield tuple(prices), tuple(zip(dimensions, ranks, strict=True))


def choose_joint(n):
    _, incumbent, _ = compare(n)
    best = incumbent
    plan = None
    ell = n.bit_length()
    for b in range(max(3, (ell+2)//3), ell+1):
        for prices, ranks in width_plans(n, b):
            if prices[1] <= incumbent[1] and prices[2] <= incumbent[2] and prices < best:
                best = prices
                plan = b, ranks
    return incumbent, best, plan


def check_cube(q, b, d, rng):
    M = 1 << q
    volume = b*M
    if not d:
        words = [rng.getrandbits(b) for _ in range(M)]
        left, right = words.copy(), []
        assert len(left)*b == volume and not right
        return sum(left[i] == words[i] for i in {0, M-1}), 0, 0
    (T,C,R), _ = next(pair for pair in rank_offers(q,b) if pair[1] == d)
    z,F,L,_ = baseline.union_omissions(q,d)
    code,raw = baseline.generator(q,d)
    assert len(raw)==L
    Q=(1<<b)+1
    words=[rng.getrandbits(b) for _ in range(M)]
    words[:2]=[0,1]
    spectrum=baseline.walsh(words,Q)
    state,open_query=encode_binned(spectrum,b,min(q,b),F)
    assert len(state)==R
    masks=range(M) if q<=6 else {0,M-1,*(rng.randrange(M) for _ in range(16))}
    full=deficient=0
    for y in masks:
        offsets=set(y&word for word in code)
        if len(offsets)<len(code):
            assert y in raw
            deficient+=1
            continue
        wanted=[f for f in range(M) if all(baseline.sign(f,y&a)==baseline.sign(z,j) for j,a in enumerate(code))]
        assert len(wanted)==M>>d and not set(wanted).intersection(F)
        get=open_query()
        reply=[get(f) for f in wanted]
        assert b*L+sum(cost for _,cost in reply)<=T
        assert b*L+(b+1)*len(reply)==C
        for i in {0,M-1,*(rng.randrange(M) for _ in range(4))}:
            x=i^y
            value=sum(baseline.sign(i,f)*u for f,(u,_) in zip(wanted,reply,strict=True))*pow(len(wanted),-1,Q)
            for j,a in enumerate(code[1:],1):
                offset=y&((M-1)^a)
                assert offset in raw
                value-=baseline.sign(z,j)*words[x^offset]
            assert value%Q==words[i]
            full+=1
    return full,deficient,R


def verify_targets():
    rng=Random(8248)
    counts=[0,0,0]
    for n in (65536,85608,262145,1048577,1179649):
        old,new,plan=choose_joint(n)
        assert plan and all(a>b for a,b in zip(old,new,strict=True))
        b,ranks=plan
        actual=0
        for q,d in ranks:
            totals=check_cube(q,b,d,rng)
            actual+=totals[-1]
            for j,total in enumerate(totals):
                counts[j]+=total
        assert actual==new[2]
        print('joint binned ranks active, width and prices',n,b,old,new,ranks)
    print('joint binned physical full targets, deficient masks, state bits',*counts)


if __name__=='__main__':
    verify_targets()
    strict=[0,0,0]
    for n in range(65536,131072,389):
        old,new,_=choose_joint(n)
        for j in range(3):
            assert new[j]<=old[j]
            strict[j]+=new[j]<old[j]
    print('joint binned prices sample and strict T/C/S',len(range(65536,131072,389)),*strict)
