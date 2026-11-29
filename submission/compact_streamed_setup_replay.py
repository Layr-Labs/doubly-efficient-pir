from collections import deque
from itertools import islice
from random import Random

import replay as parent
from compact_exact_state_replay import code, encode


def streamed(values,Q):
    width=len(values)
    half=1
    pass_words=butterflies=0
    out=list(values)
    while half<width:
        src=iter(out)
        nxt=[]
        for _ in range(width//(2*half)):
            left=deque(islice(src,half))
            differences=deque()
            while left:
                a=left.popleft()
                b=next(src)
                total=a+b
                delta=a-b
                if total>=Q:
                    total-=Q
                if delta<0:
                    delta+=Q
                nxt.append(total)
                differences.append(delta)
                butterflies+=1
                pass_words+=6
            nxt.extend(differences)
        assert next(src,None) is None and len(nxt)==width
        out=nxt
        half*=2
    return out,butterflies,pass_words


def check_word_streams():
    rng = Random(4297801)
    words = butterflies = transfers = 0
    for q in (0, 1, 2, 5, 8, 11):
        for b in (6, 8, 10, 15, 2*q+16):
            for Q in ((1 << b)-1, (1 << b)+1):
                data = [rng.randrange(Q) for _ in range(1 << q)]
                actual, steps, moves = streamed(data, Q)
                assert actual == parent.walsh(data, Q)
                assert steps == q * len(data) // 2 and moves == 6 * steps
                words += len(data)
                butterflies += steps
                transfers += moves
    return words, butterflies, transfers


def check_formats():
    rng = Random(2170874)
    words = state_bits = layouts = 0
    for q, b in ((4,8), (7,11), (9,15), (12,32)):
        M = 1 << q
        raw = [rng.getrandbits(b) for _ in range(M)]
        odd = (1 << b) + 1
        ordinary = streamed(raw, odd)[0]
        direct = parent.walsh(raw, odd)
        assert parent.codec(ordinary,b)[0] == parent.codec(direct,b)[0]
        state_bits += len(parent.codec(ordinary,b)[0])
        words += M
        layouts += 1

        present = set(raw)
        missing = next(x for x in range(M+1) if x not in present)
        mapped = [x - (x > missing) for x in raw]
        funded = streamed(mapped, (1 << b)-1)[0]
        assert funded == parent.walsh(mapped, (1 << b)-1)
        state_bits += b * len(funded) + q + 1
        words += M
        layouts += 1

        h = min(b,q)
        stripe_zero = [x if i % (1 << h) else 0 for i,x in enumerate(raw)]
        d = min(3, q)
        _,_,_,_,F = code(q,d,False)
        result = streamed(stripe_zero,odd)[0]
        expected = parent.walsh(stripe_zero,odd)
        assert encode(result,b,h,F)[0] == encode(expected,b,h,F)[0]
        state_bits += len(encode(result,b,h,F)[0])
        words += M
        layouts += 1
    return layouts, words, state_bits


if __name__ == '__main__':
    print('compact streamed setup words, butterflies and transfers', *check_word_streams())
    print('compact streamed setup identical layouts, words and state bits', *check_formats())
