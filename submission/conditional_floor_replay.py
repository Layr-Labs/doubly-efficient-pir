"""Integer predecessor floors for the late conditional chart guards."""
from base64 import b85decode
from bisect import bisect_left
from fractions import Fraction
from functools import cache
from itertools import accumulate
from lzma import decompress
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def neighborhood(p, m, distance, balls):
    if not m:
        return 0
    r = bisect_left(balls, m)
    if r + distance >= p:
        return 1 << p
    layer = m - (balls[r - 1] if r else 0)
    start = shadow = 0
    for i in range(r):
        remaining = r - i - 1
        for value in range(start, p - remaining):
            block = comb(p - value - 1, remaining)
            if layer <= block:
                start = value + 1
                break
            layer -= block
            shadow += comb(p - value - 1, remaining + distance)
    assert layer == 1
    shadow += comb(p - start, distance)
    return (balls[r + distance - 1] if r + distance else 0) + shadow


def repeat_ceiling(p, d, m):
    balls = tuple(accumulate(comb(p, r) for r in range(p + 1)))
    upper = m
    for k in range(1, d):
        lo, hi = 0, m + 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if neighborhood(p, mid, k, balls) <= m:
                lo = mid
            else:
                hi = mid
        if not lo:
            break
        upper += (1 << k) * lo
    return upper


def polynomial(p, w, coefficients):
    return sum(value * sum((-1)**i * comb(w, i) * comb(p-w, k-i)
                           for i in range(k+1))
               for k, value in enumerate(coefficients,1) if value)


@cache
def checked_certificates():
    encoded, visible = (ROOT / 'conditional-raw-coefficients.txt').read_bytes().split(b"\n\n",1)
    inherited = decompress(b85decode(b''.join(encoded.splitlines()))).decode().strip()
    records = [(text,36) for text in inherited.split("\n\n")]
    records.extend((text,10) for text in visible.decode().strip().split("\n\n"))
    floors, margins, endpoints_ppm = {}, {}, {}
    u = Fraction(623488, 1 << 20)
    assert 8*u**4 >= 1
    for record,radix in records:
        desc, lo, *hi = record.splitlines()
        address, m0, lo_scale, *hi_scale = desc.split()
        p, d = map(int, address[1:].split('/r'))
        m, s = int(m0)*10**32, int(lo_scale)
        lower = tuple((int(value,radix) for value in lo[2:].split(',')))
        assert lo.startswith('P ') and all(c >= 0 for c in lower)
        c0 = min((1 << (s-w) if w <= s else 0)-polynomial(p,w,lower)
                 for w in range(1,p+1))
        assert all((c0+polynomial(p,w,lower))*(1<<w) <= 1<<s for w in range(1,p+1))
        X0 = (((1<<d)-1)*c0-polynomial(p,0,lower)) << (p-s)
        X1 = repeat_ceiling(p,d,m)
        if not hi:
            assert (p,d)==(188,42) and not hi_scale and X0 > X1
            margins[p,d] = X0*10**6//X1
        else:
            txt, = hi
            scale, = map(int, hi_scale)
            beta, *higher = (int(value,radix) for value in txt[2:].split(','))
            assert txt.startswith('U ') and beta >= 0 and all(c>=0 for c in higher)
            lowest = p - m.bit_length() + 1
            k0 = max((1<<scale)*u**w-beta*Fraction(2)**(58-w)+polynomial(p,w,higher)
                     for w in range(lowest,p+1)).__ceil__()
            for w in range(lowest,p+1):
                assert (1<<scale)*u**w <= k0+beta*Fraction(2)**(58-w)-polynomial(p,w,higher)
            intercept = k0*((1<<d)-1)+polynomial(p,0,higher)
            assert 0 < X0 <= X1
            endpoints = []
            for X in (X0,X1):
                U = (intercept+beta*Fraction(X,1<<(p-58)))/(1<<scale)
                endpoints.append(X-(Fraction(1<<p,3)*U*U).__ceil__())
                assert U > 0 and endpoints[-1] > m
            margins[p,d] = min(endpoints)*10**6//m
            if radix==10:
                endpoints_ppm[p,d] = tuple(value*10**6//m for value in endpoints)
        assert (p,d) not in floors
        floors[p,d] = m
    return floors, margins, endpoints_ppm


def verified_certificates():
    return checked_certificates()[0]


@cache
def rank_window(p):
    d = 0
    while 4**(d+1)*3**p <= 4**p:
        d += 1
    return range(d-1,d+4)


@cache
def _raw_floor(p, d, verified_entries):
    if d < 39:
        return 0
    verified = dict(verified_entries)
    if d == 39:
        return verified[187,39]
    cap = max(rank_window(p))
    d = min(d,cap)
    if p < 190:
        return verified[p,d]
    prior = _raw_floor(p-1,d,verified_entries)+_raw_floor(p-1,d-1,verified_entries)
    return max(verified.get((p,d),0),prior)



def raw_floor(p, d, verified):
    return _raw_floor(p, d, tuple(sorted(verified.items())))

def quote_floor(q, b, verified):
    return min(((b<<(q-p))-5)*(raw_floor(p,d,verified)+(1<<(p-d)))
               for p in range(q-7,q-3) for d in rank_window(p))
