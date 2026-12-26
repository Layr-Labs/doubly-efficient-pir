"""Search outer endpoints; no server simulation or model calls."""
from math import log2 as l, tanh, log, ceil, floor
from functools import lru_cache
L2 = log(2)

def H(x):
    return -x * l(x) - (1 - x) * l(1 - x) if 0 < x < 1 else 0.0

def C(v):
    return l((2 ** v + 2 ** (-v)) / 2)

def Q(t, v, r, n):
    a = 1 - H(r) + l(1 + 2 ** (-v * t)) + t * r * (C(v * (1 - n)) - C(v * n))
    return t * (1 + C(v * n)) / (1 + t) + l(1 + 2 ** (a / (1 + t))) - 1

@lru_cache(None)
def opt(t):
    # Generate suffix proposals by Newton iteration. Not a feasibility test.

    def grad(v, n):
        d = t * (C(v * (1 - n)) - C(v * n))
        r = 1 / (1 + 2 ** d)
        s = 1 / (1 + 2 ** (-(1 - H(r) + l(1 + 2 ** (-v * t)) + r * d) / (1 + t)))
        x = tanh(v * (1 - n) * L2)
        y = tanh(v * n * L2)
        return (r * x - 1 / (1 + 2 ** (v * t)), s * r * x - (1 - s * r) * y, r)
    v, n = (2.8, 0.21)
    for _ in range(8):
        a, b, r = grad(v, n)
        if abs(a) + abs(b) < 1e-13:
            break
        c, d, _ = grad(v + 1e-06, n)
        e, f, _ = grad(v, n + 1e-06)
        c -= a
        d -= b
        e -= a
        f -= b
        det = c * f - d * e
        v -= (a * f - b * e) / det * 1e-06
        n -= (b * c - a * d) / det * 1e-06
    p = [round(x, 10) for x in (v, r, n)]
    return (Q(t, *p), p)

def rate_cost(k, x):
    return (L[1] - L[k]) * (1 - H(x)) / 2 + 1 - H((1 + x) / 2)
L = {k: l(1 + 2 ** (-k)) for k in range(1, 7)}
base = {k: k + 0.5 + sum((L[i] for i in range(1, k))) - k * L[k] for k in (3, 4, 5)}

def stage1(gap):
    D = {k: ceil((b - min((rate_cost(k, i / 10000) for i in range(1, 5000))) + gap) * 10000000000.0) / 10000000000.0 for k, b in base.items()}
    Ck = {k: ceil(L[k] * 10000000000.0) / 10000000000.0 for k in D}
    sw = [round((Ck[k - 1] - Ck[k]) / (D[k] - D[k - 1]), 10) for k in [5, 4]]
    points = []
    r = 0
    while 1:
        rho = max(((base[k] - D[k] + H((1 + r) / 2) - 1) * 2 / (L[1] - L[k]) for k in D))
        if rho <= 0:
            break
        rho = ceil((rho + gap / 500) * 10000000000.0) / 10000000000.0
        lo, hi = (r, 0.5)
        for _ in range(37):
            mid = (lo + hi) / 2
            if 1 - H(mid) > rho + gap / 1000:
                lo = mid
            else:
                hi = mid
        q = floor(lo * 10000000000.0) / 10000000000.0
        assert q > r
        points.append((q, rho))
        r = q
    return (Ck, D, sw, points)
A = 0.77427176
DELTA = 0.4150374992

class Model:

    def __init__(self, A=A, gap=6e-06, joint=False):
        self.joint = joint
        self.A = A
        self.h = (1 - A) / 2
        self.C, self.D, self.sw, self.p = stage1(gap)
        self.ts = [i / 100000 for i in range(7000, 25001)]
        self.tab = [(1 / (1 + t), opt(t)[0] * A - A) for t in self.ts]

    def ends(self, e):
        return [(max(e, a), self.C[k] + self.D[k] * max(e, a)) for k, a, b in zip((5, 4, 3), [0] + self.sw, self.sw + [0.215]) if b >= e] + [(x, self.C[k] + self.D[k] * x) for k, x in zip((5, 4, 3), self.sw + [0.215]) if x >= e] + [(0.215, 1)]

    def best(self, e, nu):
        arr = [(self.h * (2 + b - nu), self.h * (1 - x - b + nu)) for x, b in self.ends(e)]

        def price(i):
            t, q = self.tab[i]
            return max((d + t * s for d, s in arr)) + q
        a, b = (0, len(self.ts) - 1)
        while a < b:
            i = (a + b) // 2
            if price(i) > price(i + 1):
                a = i + 1
            else:
                b = i
        return (price(a), self.ts[a], e, nu)

    def row(self, x, y, eps=2e-10):
        f = max(0, floor((2 - 2 * H((1 + x) / 2) - eps) * 1000000000000.0) / 1000000000000.0)
        if y == 0.5:
            return self.best(f, 0) + (0, 0, f)
        r = floor((1 - H(y) - eps) * 1000000000000.0) / 1000000000000.0
        beta = ceil(((r / (2 - H(y)) if self.joint else r) + eps) * 1000000000.0) / 1000000000.0 if x else 1.0
        out = f * (1 - beta)
        maxnu = DELTA * r - eps
        choices = [out, f] + [s for s in self.sw if out < s < f]
        return min((self.best(max(0, floor((e - eps) * 1000000000000.0) / 1000000000000.0), floor((maxnu + out - e) * 1000000000000.0) / 1000000000000.0) for e in choices if maxnu + out > e)) + (r, beta, f)
