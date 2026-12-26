"""Independent replay of the printed PIR certificate: binary64, then rational intervals.
No imports from the search or the verifier. Run with python3 -B, without -O.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import atanh, exp2, factorial, gcd, log, log1p, log2
from pathlib import Path
import json
import re
import sys

if not __debug__:
    raise RuntimeError('enable assertions')
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
text = (root / 'proof.md').read_text()
scale = 10**44


class Box:
    def __init__(self, low, high=None):
        high = low if high is None else high
        assert low <= high
        self.l = F((low * scale) // 1, scale)
        self.h = F(-((-high * scale) // 1), scale)

    def __add__(self, b):
        b = box(b)
        return Box(self.l + b.l, self.h + b.h)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.h, -self.l)

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return (-self) + b

    def __mul__(self, b):
        b = box(b)
        vals = [x*y for x in (self.l, self.h) for y in (b.l, b.h)]
        return Box(min(vals), max(vals))

    __rmul__ = __mul__

    def __truediv__(self, b):
        b = box(b)
        assert b.l > 0
        return self * Box(1/b.h, 1/b.l)

    def __lt__(self, b):
        return self.h < box(b).l

    def __gt__(self, b):
        return self.l > box(b).h

    def __float__(self):
        return float(self.l)


def box(x):
    return x if isinstance(x, Box) else Box(x)


@lru_cache(None)
def ln(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    # Exact rational powers. Geometric majorant for omitted odd terms.
    a = z
    s = 0
    for j in range(1, 79, 2):
        s += 2*a/j
        a *= z*z
    return Box(s, s+2*a/(79*(1-z*z)))


@lru_cache(None)
def lgpoint(x):
    assert x > 0
    e = 0
    while x < 1:
        x *= 2
        e -= 1
    while x >= 2:
        x /= 2
        e += 1
    return e+ln(x)/ln(F(2))


def lg(x):
    b = box(x)
    return Box(lgpoint(b.l).l, lgpoint(b.h).h)


def exponential(x):
    if x < 0:
        return Box(1)/exponential(-x)
    assert x < 1
    a = F(1)
    for j in range(32, 0, -1):
        a = 1+a*x/j
    return Box(a, a+3*x**33/factorial(33))


def power(x):
    w = box(x)*ln(F(2))/8
    res = Box(exponential(w.l).l, exponential(w.h).h)
    for _ in range(3):
        res = res*res
    return res


def table(label, width):
    data = text.split('```text '+label+'\n')[1].split('```')[0]
    values = [F(int(v), 10**10) for v in data.split()]
    assert len(values) % width == 0
    return [values[i:i+width] for i in range(0, len(values), width)]


inner, outer = table('inner', 2), table('root', 9)
assert (len(inner), len(outer)) == (113, 16)
chords = re.findall(r'^([345])  (\.\d+) +(\d+) +(\d+)$', text, re.M)
assert len(chords) == 4
rates = re.findall(r'^\|([345])\|(\.\d+)\|([\d.]+)\|$', text, re.M)
assert len(rates) == 3
A = F(re.search(r'A=(0\.\d+),', text)[1])
num, den, decimal = re.search(r'alpha=(\d+)/(\d+)=(0\.\d+)', text).groups()
alpha = F(num+'/'+den)
assert gcd(int(num), int(den)) == 1 and A == F('0.7742176')
assert A+F('1e-7') == alpha == F(decimal) == F('0.7742177') < F('0.77427')
assert 3*(1-A) < F('.678') < A
s1, s2 = map(F, re.search(r'e_1=(\.\d+).*?e_2=(\.\d+)', text).groups())
assert 0 < s1 < F('.038') < s2 < F('.065')
assert [(int(k), F(y)) for k, y, _, _ in chords] == [
    (5,F('.038')), (4,F('.065')), (3,F('.067')), (3,F('.215'))]


def replay(exact):
    log, exp = (lg, power) if exact else (log2, exp2)
    def R(x): return F(x) if exact else float(x)
    def H(x): return -x*log(x)-(1-x)*log(1-x)
    def phi(x): return log((1+exp(x))/2)
    def C(x): return log(exp(x)+exp(-x))-1
    def flow(k, e, r):
        tail = 1-k*e+e*r/2
        assert tail > 0
        coef = R(1)
        for j in range(k, 1, -1):
            length = e*(1-r/2) if j == 2 else e
            coef = (length+tail*phi(coef))/(length+tail)
            tail += length
        return (k+R('0.5'))*e+(1-e)*phi(coef)
    margins = {}
    def test(label, v):
        assert v > 0, (label, float(v))
        margins[label] = min(margins.get(label, 1), float(v))
    c = {int(k):R(b) for k,b,_ in rates}
    d = {int(k):R(s) for k,_,s in rates}
    a = R(A)
    for k in c:
        test('c', c[k]-log(1+R(1)/(2**k)))
    for k,y,u,w in chords:
        k, y, u, w = int(k), R(y), R(u)/10**10, R(w)/10**10
        v0, v1 = flow(k,y,R(0)), flow(k,y,R(1))
        test('chord-p', u-(v0-log(1+R(1)/(2**k)))/y)
        test('chord-g', (v0-v1)/y-w)
        slope = (67*d[k]+148*R('3.8'))/215 if y == R('.215') else d[k]
        x = 0
        for y1, rho in inner+[[F(1,2), F(0)]]:
            y1, rho = R(y1), R(rho)
            assert 0 <= x < y1 <= R('.5')
            if rho:
                assert 0 < rho < 1 and y1 < R('.5')
                test('inner-cap', 1-H(y1)-rho)
            test('inner-slope', slope-u+w*rho+1-H((1+R(x))/2)-R('1e-11'))
            x = y1
    e1,e2,cross,end = map(R,(s1,s2,'.067','.215'))
    def B(k,z):
        if k == 3 and z > cross:
            return c[k]+d[k]*cross+R('3.8')*(z-cross)
        return c[k]+d[k]*z
    assert B(3,end) < 1
    delta = 1-log(R('1.5'))
    count = layouts = x = 0
    for i,row in enumerate(outer):
        y,rho,b,e,nu,t,v,r,n = map(R,row)
        assert x < y <= R('.5') and 0 <= e < end and 0 < t < 1 and 0 < v < 4
        assert 0 < r < R('.5') and 0 < n < R('.5')
        f = 2-2*H((1+R(x))/2) if x else R(0)
        if i == 0: assert b == 1 and e == 0
        else: test('full', f-e)
        if i != 15:
            assert rho > 0 and nu > 0 and y < R('.5')
            test('global', 1-H(y)-rho)
            test('lift', delta*rho-nu)
            test('outside', (1-b)*f+delta*rho-nu-e)
            p,q = row[2].as_integer_ratio()
            assert gcd(p,q) == 1 and 0 < p <= q
            layouts += q
            if i:
                assert R('.2') < y < R('.27') and R('.14') < b < R('.22')
                test('local', b*(2-H(y))-rho-R('1e-8'))
                eps = R('1e-10')
                u = eps/b
                # Same binary divergence in a form stable near the entropy maximum.
                kl = 1-H((b-eps)/(2*b)) if exact else (log1p(-u*u)/2+u*atanh(u))/log(2)
                test('KL',kl)
                test('local-ball', b*H(y)+5*eps-(b+eps)*H((b*y+eps)/(b+eps)))
        else: assert rho == b == nu == 0 and y == R('.5')
        z = 1-H(r)+log(1+exp(-v*t))+t*r*(C(v*(1-n))-C(v*n))
        Q = t*(1+C(v*n))/(1+t)+phi(z/(1+t))
        ends = [(end,R(1))]
        for k,lo,hi in [(5,0,e1),(4,e1,e2),(3,e2,cross),(3,cross,end)]:
            assert (k-R('.5'))*hi < 1 and k*hi < 1
            if e <= hi:
                ends.extend((j,B(k,j)) for j in [max(e,lo),hi])
        for j,price in ends:
            gap = a-(1-a)/2*(2+(1-j+t*(price-nu))/(1+t))-a*Q
            test('endpoint', gap)
            assert gap > R('1e-7')
            count += 1
        x = y
    assert layouts == 65212500001 and count == 88
    assert (1-a)/2*R('6.3')/10**10 < R('1e-9')
    print('rational intervals' if exact else 'float64', 'endpoints', count, 'layouts', layouts)
    print('minimum slacks', ' '.join(f'{k} {v:.6g}' for k,v in margins.items()))


replay(False)
replay(True)
m = json.loads((root/'submission.json').read_text())
b = json.loads((root/'bounds.json').read_text())
assert list(m.keys()) == ['version','title','claims','experiments'] and m['experiments'] == []
assert len(m['claims']) == len(b['resources']) == 6 and b['constant_probe_bound'] is None
for name, claim, ast in zip('TSCPUL',m['claims'],b['resources']):
    value = {'S':F(1),'P':F(2)}.get(name,alpha)
    score = dict(numerator=str(value.numerator), denominator=str(value.denominator))
    node = dict(op='n',power=score)
    bound = f'n^({value})'
    if name == 'S':
        node = dict(op='product',args=[node,dict(op='log',power=dict(numerator='2',denominator='1'))])
        bound = 'n (log2 n)^2'
    assert ast == dict(resource=name,bound=node) and claim['score'] == score
    assert claim['evidence'] == ['proof.md','bounds.json']
    for word in [name+'(n)', 'O('+bound+')', 'exactly '+str(value)+'.', '0.7742176',
                 '113 inner', '16 root', 'perfect correctness', 'perfect one-server']:
        assert word in claim['statement']
for name in ['proof.md','submission.json','bounds.json']:
    path = root/name
    assert 0 < path.stat().st_size < 65536
    assert not re.search(r'0\.774(?!217[67])|3871361|41/50|TODO|FIXME|PLACEHOLDER',path.read_text())
print('PASS', alpha, float(alpha), 'T S C P U L; stale scores 0')
