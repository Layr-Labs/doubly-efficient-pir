"""Directed integer arithmetic and finite PIR parameter search. Python 3, no dependencies."""
from functools import lru_cache
S = 10 ** 35
ONE = (S, S)
ZERO = (0, 0)

def up(n, d):
    return -(-n // d)

def num(a, b=1):
    return (S * a // b, up(S * a, b))

def add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def sub(x, y):
    return (x[0] - y[1], x[1] - y[0])

def mul(x, y):
    p = [a * b for a in x for b in y]
    return (min(p) // S, up(max(p), S))

def div(x, y):
    assert y[0] > 0
    return mul(x, (S * S // y[1], up(S * S, y[0])))

def inc(x):
    return add(ONE, x)

def ln_unit(p, q):
    # Natural log on [1,2] by 41 odd terms; one upper ulp for the tail.
    assert q <= p <= 2 * q
    a, b = num(p - q, p + q)
    c, d = (a * a // S, up(b * b, S))
    lo = hi = 0
    for i in range(1, 83, 2):
        lo += a // i
        hi += up(b, i)
        a = a * c // S
        b = up(b * d, S)
    return (2 * lo, 2 * hi + 1)
LN2 = ln_unit(2, 1)

@lru_cache(None)
def lg1(x):
    assert x > 0
    k = x.bit_length() - S.bit_length()
    k -= int(x << max(-k, 0) < S << max(k, 0))
    return add(num(k), div(ln_unit(x << max(-k, 0), S << max(k, 0)), LN2))

def lg(x):
    return (lg1(x[0])[0], lg1(x[1])[1])

def pow1(x):
    # Split off an exact power of two; bound the exp tail with one scaled unit.
    k, r = divmod(x, S)
    a, b = mul((r, r), LN2)
    lo = hi = u = v = S
    for j in range(1, 38):
        u = u * a // (S * j)
        v = up(v * b, S * j)
        lo += u
        hi += v
    p, q = (1 << max(k, 0), 1 << max(-k, 0))
    return (lo * p // q, up((hi + 1) * p, q))

def pw(x):
    return (pow1(x[0])[0], pow1(x[1])[1])

def ch(x):
    return sub(lg(add(pw(x), pw(sub(ZERO, x)))), ONE)

@lru_cache(None)
def H(x):
    if x == ZERO or x == ONE:
        return ZERO
    y = sub(ONE, x)
    return sub(ZERO, add(mul(x, lg(x)), mul(y, lg(y))))

def KL(x):
    return sub(ONE, H(x))

def Q(t, v, r, n):
    z = ch(mul(v, n))
    p = ch(mul(v, sub(ONE, n)))
    a = add(add(KL(r), lg(inc(pw(sub(ZERO, mul(v, t)))))), mul(mul(t, r), sub(p, z)))
    return add(div(mul(t, inc(z)), inc(t)), sub(lg(inc(pw(div(a, inc(t))))), ONE))
C = {k: lg(inc(num(1, 1 << k))) for k in range(1, 6)}
BASE = {k: sum((C[i][1] for i in range(1, k))) + (2 * k + 1) * S // 2 - k * C[k][0] for k in [3, 4, 5]}
GAMMA = {k: (C[1][0] - C[k][1]) // 2 for k in BASE}
J = 10 ** 10
UNIT = S // J
ceilC = {k: up(C[k][1], UNIT) for k in BASE}

def stage(D, lines=None):
    # Greedily enlarge each simultaneous depth class using directed entropy bounds.
    if lines is None:
        lines = [(k, BASE[k], GAMMA[k], D[k]) for k in D]
    pts = []
    x = 0
    slack = 10 ** 11
    while True:
        z = KL(num(J + x, 2 * J))[0]
        r = max((up((p - d * UNIT - z) * J, g) for k, p, g, d in lines))
        if r < 0:
            return (pts, slack)
        r += 100
        a, b = (x, J // 2)
        while b - a > 1:
            y = (a + b) // 2
            if KL(num(y, J))[0] > (r + 100) * UNIT:
                a = y
            else:
                b = y
        assert a > x
        slack = min(slack, KL(num(a, J))[0] // UNIT - r)
        pts.append((a, r))
        x = a

def switches(D):
    # Joint choice of two switches from intersections of the certified price lines.
    return [(J * (ceilC[k - 1] - ceilC[k]) + (D[k] - D[k - 1]) // 2) // (D[k] - D[k - 1]) for k in (5, 4)]

def endpoints(D, sw, e):

    def value(k, x):
        if D[3] < 38 * J // 10 and k == 3 and (x > 67 * J // 1000):
            return D[k] * (67 * J // 1000) + 38 * J // 10 * (x - 67 * J // 1000)
        return D[k] * x
    for k, a, b in zip([5, 4, 3], [0] + sw, sw + [215 * J // 1000]):
        if e <= b:
            for x in [max(e, a), b]:
                yield (x, ceilC[k] + up(value(k, x), J))
            if k == 3 and D[3] < 38 * J // 10 and (e < 67 * J // 1000):
                yield (67 * J // 1000, ceilC[k] + up(value(k, 67 * J // 1000), J))
    yield (215 * J // 1000, J)

def params(x, y, mode, eps):
    f = max(0, 2 * KL(num(J + x, 2 * J))[0] // UNIT - eps)
    if y == J // 2:
        return (f, 0, 0, f, 0)
    h = KL(num(y, J))[0]
    r = h // UNIT - eps
    b = J if x == 0 else up(r * S, S + (h if mode else 0)) + eps
    out = (J - b) * f // J
    lim = (S - C[1][1]) * r // S - eps
    return (f, r, b, out, lim)

def price(A, t, q, E, nu):
    # Upper excess of the maximum endpoint price, in units of 1/J.
    return max((up((J - A) * ((J - a) * J + t * (b - nu)), 2 * J * (J + t)) for a, b in E)) + (J - A) + up(A * q, S) - A

def row(A, D, sw, x, y, mode, eps, tuples):
    f, r, b, out, lim = params(x, y, mode, eps)
    bids = []
    for e in sorted({out, f, *[s for s in sw if out < s < f]}):
        nu = lim + out - e
        if not 0 <= nu <= r:
            continue
        E = list(endpoints(D, sw, e))
        for t, v, p, n, q in tuples:
            bids.append((price(A, t, q, E, nu), y, r, b, e, nu, t, v, p, n))
    return min(bids)

def optimize(mode, D, A, eps, slack, tuples):
    # Integer search over the full suffix pool and adaptive threshold grid.
    sw = switches(D)
    x = 0
    rows = []
    while True:

        def choose(y):
            return row(A, D, sw, x, y, mode, eps, tuples)
        if choose(J // 2)[0] <= -slack:
            rows.append(choose(J // 2))
            break
        a, b = (x, 32 * J // 100)
        while b - a > 1:
            m = (a + b) // 2
            if choose(m)[0] <= -slack:
                a = m
            else:
                b = m
        if a <= x:
            raise ValueError(('no certified continuation', x))
        rows.append(choose(a))
        x = a
    return rows

def propose(model, mode, D, A, eps, slack):
    # Float proposals for baseline comparisons only; select and bound with integers.
    sw = switches(D)
    x = 0
    rows = []
    while True:
        a, b = (x, 32 * J // 100)
        for _ in range(27):
            m = (a + b) // 2
            if model.row(x / J, m / J, eps / J)[0] < -slack / J:
                a = m
            else:
                b = m
        proposals = {model.row(x / J, y / J, eps / J)[1] for y in [a, max(x, a - 10000), min(32 * J // 100, a + 10000), J // 2]}
        from gate import opt
        tuples = []
        for t in proposals:
            w = [round(z * J) for z in (t, *opt(t)[1])]
            q = Q(*(num(v, J) for v in w))[1]
            tuples.append((*w, q))

        def choose(y):
            return row(A, D, sw, x, y, mode, eps, tuples)
        if choose(J // 2)[0] <= -slack:
            rows.append(choose(J // 2))
            break
        a, b = (x, 32 * J // 100)
        while b - a > 1:
            m = (a + b) // 2
            if choose(m)[0] <= -slack:
                a = m
            else:
                b = m
        if a <= x:
            raise ValueError(('no certified continuation', x))
        rows.append(choose(a))
        x = a
    return rows

def run(mode, A, gap, eps=10, slack=100):
    from gate import Model
    model = Model(A / J, gap / J, mode)
    D = {k: round(x * J) for k, x in model.D.items()}
    sw = switches(D)
    pts, sl = stage(D)
    rows = propose(model, mode, D, A, eps, slack)
    assert A < 7742722000 and sw[0] < sw[1] < 215 * J // 1000
    for p, y, r, b, e, nu, t, v, l, n in rows:
        assert p <= -slack and 0 <= nu <= r and (0 < t < J) and (0 < v < 4 * J) and (0 < min(l, n) <= max(l, n) < J // 2)
        if 0 < b < J:
            assert KL(num(b - 1, 2 * b))[0] > 0
            assert r * S < b * (S + KL(num(y, J))[0]) if mode else r < b
    print('joint' if mode else 'ordinary', A, 'scale', J, 'D', D, 'sw', sw, 'stage', len(pts), 'root', len(rows), 'min gap', -max((y[0] for y in rows)), 'units', flush=True)
    return (D, sw, pts, rows)

def phi(x):
    return sub(lg(inc(pw(x))), ONE)

def flow(k, e, r):
    a = b = add(sub(ONE, mul(num(k), e)), mul(mul(e, r), num(1, 2)))
    for j in range(k, 1, -1):
        size = e if j > 2 else mul(e, sub(ONE, mul(r, num(1, 2))))
        a = add(size, mul(b, phi(div(a, b))))
        b = add(b, size)
    return add(mul(num(2 * k + 1, 2), e), mul(b, phi(div(a, b))))

def final():
    # Re-optimize from four suffix seeds per row without using any printed root thresholds.
    from pathlib import Path
    A = 7742176000
    D = {3: 37701500000, 4: 50509000000, 5: 62154000000}
    sw = switches(D)
    assert 0 < sw[0] < 38 * J // 1000 < sw[1] < 65 * J // 1000
    lines = []
    for k, m in [(5, 38), (4, 65), (3, 67), (3, 215)]:
        e = num(m, 1000)
        a, b = (flow(k, e, ZERO), flow(k, e, ONE))
        p = div(sub(a, C[k]), e)[1]
        g = div(sub(a, b), e)[0]
        d = D[k] if m != 215 else (D[k] * 67 + 38 * J // 10 * 148) // 215
        lines.append((k, up(p, UNIT) * UNIT, g // UNIT * UNIT, d))
        print('chord', k, m, up(p, UNIT), g // UNIT, d)
    pts, sl = stage(D, lines)
    proof = Path(__file__).with_name('proof.md').read_text()
    pool = []
    for line in proof.split('```text root\n')[1].split('```')[0].splitlines():
        w = tuple(map(int, line.split()[-4:]))
        pool.append((*w, Q(*(num(x, J) for x in w))[1]))
    rows = optimize(1, D, A, 200, 1200, pool)
    for p, y, r, b, e, nu, t, v, l, n in rows:
        if 0 < b < J:
            assert KL(num(b - 1, 2 * b))[0] > 0 and r * S < b * (S + KL(num(y, J))[0]) - 100 * S
        assert p <= -1200 and 0 <= nu <= r and (0 < t < J) and (0 < v < 4 * J) and (0 < min(l, n) <= max(l, n) < J // 2)
    print('rotated', A, 'D', D, 'sw', sw, 'stage', len(pts), 'root', len(rows), 'min stage gap', sl, 'min root gap', -max((y[0] for y in rows)))
    return (D, sw, pts, rows)
if __name__ == '__main__':
    import sys
    if '--baselines' in sys.argv:
        run(False, 7742717600, 60000)
        run(True, 7742500000, 45000, 100, 400)
    D, sw, pts, rows = final()
    from pathlib import Path
    proof = Path(__file__).with_name('proof.md').read_text()
    for code, data in [('inner', pts), ('root', [r[1:] for r in rows])]:
        fields = proof.split('```text ' + code + '\n')[1].split('```')[0].split()
        assert [int(i) for i in fields] == [i for r in data for i in r]
    print('PASS printed tables reproduced')
