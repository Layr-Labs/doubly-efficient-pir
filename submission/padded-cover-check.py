"""Standalone exact certificate for the public padded-cover selector."""
from fractions import Fraction as F
from functools import cache

from padded_cover_data import COVER, DUAL, PATHS

DIGITS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'
SCALE = 10**6
PRICE = F(767, 200)

def integer(text):
    value = 0
    for char in text:
        value = 64 * value + DIGITS.index(char)
    return value

@cache
def floor_power(x):
    """Return floor(SCALE*x**(527/665))/SCALE without fractional powers."""
    exact = x.numerator**527 * SCALE**665
    multiplier = x.denominator**527
    lo, hi = 0, 11*SCALE
    while hi - lo > 1:
        mid = (lo + hi)//2
        if mid**665 * multiplier <= exact:
            lo = mid
        else:
            hi = mid
    assert lo**665 * multiplier <= exact < (lo+1)**665 * multiplier
    return F(lo, SCALE)

@cache
def dual_factor(h, r):
    columns = DUAL[h, r]
    assert len(columns) == h and all(0 < x < 2**r for x in columns)
    weights = [sum((x & u).bit_count() % 2 for x in columns) for u in range(1, 2**r)]
    assert min(weights) > 0
    value = sum(F(1, 3**w) for w in weights) + 1
    assert value < F(3, 2)
    return value

def recipe(text):
    assert text[0] in 'OPS' and (len(text)-1)%6 == 0
    rows = []
    for i in range(1, len(text), 6):
        j,v,h,r,s,e = map(DIGITS.index, text[i:i+6])
        j,s,e = j-1,s-1,e-2
        assert -1 <= j <= 7 and 1 <= v <= 31 and -2 <= e <= 1
        assert 0 <= h <= min(v,15) and 0 <= h-r <= 11
        assert (h == 0 and r == 0 and -1 <= s <= 0) or (r > 0 and 1 <= s <= 16)
        rows.append((j,v,h,r,s,e))
    assert 1 <= len(rows) <= 3 and all(x[0] < y[0] for x,y in zip(rows,rows[1:]))
    return text[0], rows

def normalize(mode, rows, L, U, m):
    A = B = J = f = F(0)
    for j,v,h,r,s,e in rows:
        assert f <= L
        f += v*F(2)**(-j)
        if h:
            region = F(s,16)
            a = v*dual_factor(h,r)
            b = v+1+region*(F(h,2**r)+F(1,2**h)-1)
            debit = 1-region*(1-F(h+1,2**h))
        elif s == -1:
            assert mode == 'P' and (j,v) == (6,2) and f-U >= F(1,4)*F(2)**(-j)
            a,b,debit = F(7,4)*F(244,243)**2,3,1
        else:
            a,b,debit = v,v+1,1
        A += a*F(2)**e*F(2,3)**j
        B += b*F(2)**(-e-j)
        J += debit*F(2)**(-j)
    if mode == 'O':
        assert f <= L and 0 <= U-f <= 1 and m*J <= f
        D = floor_power(U) - floor_power(U-f) - F(int(U > f),SCALE)
    else:
        assert U <= f
        if mode == 'S':
            assert len(rows) == 1 and rows[0][:5] == (1,12,12,4,16)
            assert U <= f*F(125,128)
            assert 65 - rows[0][0] >= 17
            B += F(374,1024)*F(2)**(-rows[0][5]-1)
            J -= F(35,8192)
        assert m*(J+f-L) <= L
        D = floor_power(L)
    assert D > 0
    return A,B,D

def verify():
    assert 3**665 > 2**1054
    assert 3**63 < 2**100
    assert (F(1,8)-F(1,38))*10 < 1
    assert F(33, 8) - PRICE < F(1, 3)
    assert 5**4 < 4**5 and 3**5 < 2**8
    assert 144 * 3**58 < 4**58
    plain_checks = []
    for digits, lower in enumerate((569, 618, 667, 715, 761, 807, 853, 900), 8):
        if digits < 15:
            assert lower**24 < 100**24 * (digits + 1)**19
        else:
            assert lower == 900  # 16**theta == 9
        peak_squared = F(9 * digits * (digits + 1), 2)
        drop = F(lower, 100) - 1
        assert peak_squared < (F(33, 8) * drop)**2
        plain_checks.append(digits)
    assert 3**12 > 2**19
    paths = [recipe(line) for line in PATHS.split()]
    entries = iter(COVER.split())
    assert all(len(entry)==7 for entry in COVER.split())
    per_width = []
    used = set()
    minimum = None
    for b,m,cap in ((5,38,38),(6,55,51),(7,61,56),(8,52,49),(9,52,49)):
        count = 0
        for k in range(128):
            budget = 51 if (b,k) == (9,95) else m
            split = 2 if (b,k) in ((5,107),(8,106)) else 1
            for part in range(split):
                L = b+F(k*split+part,128*split)
                U = L+F(1,128*split)
                assert L/budget+F(1,38)-F(1,budget) <= L/cap
                entry = next(entries)
                lo,hi = integer(entry[:2]),integer(entry[2:4])
                splitpoint = integer(entry[4:])
                assert 2048 < splitpoint < 8192
                for path_index,start,end in ((lo,2048,splitpoint),(hi,splitpoint,8192)):
                    used.add(path_index)
                    mode,rows = paths[path_index]
                    A,B,D = normalize(mode,rows,L,U,budget)
                    for i in (start,end):
                        t=F(i,8192)
                        slack=1-(A*t+B)**2/((PRICE*D)**2*t)
                        assert slack >= 0, (b,k,part,mode,rows,i,slack)
                        minimum=slack if minimum is None else min(minimum,slack)
                count += 1
        per_width.append(count)
    assert next(entries,None) is None and len(used) == len(paths)
    print('ordinary fallback:', *plain_checks)
    print('subbins:', *per_width, 'recipes:', len(used))
    print('endpoint inequalities:', 4*sum(per_width), 'phase cells:', 6144*sum(per_width))
    print('minimum unit-normalized slack:', minimum)

if __name__ == '__main__':
    verify()
