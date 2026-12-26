"""Finite algebra checks and comparison of rotated versus fixed tail exponents."""
from itertools import product
from math import comb, log2
from fractions import Fraction
from pathlib import Path


def choose(n,i):
    return comb(n,i) if n >= 0 else (-1)**i * comb(i-n-1,i)


def phase(x,y):
    return (-1)**((x & y).bit_count())


def check(q):
    sign_checks = graph_checks = 0
    for d in range(9):
        for start in range(-6,7):
            # Vandermonde translation of the Newton interpolant on consecutive points.
            coefs = [phase(start,1)*sum((-2)**j * choose(-start,j-i)
                     for j in range(i,d+1)) for i in range(d+1)]
            for j in range(start,start+d+1):
                assert sum(choose(j,i)*a for i,a in enumerate(coefs)) % q == phase(j,1) % q
                sign_checks += 1
    # All binary two-bit translation spaces g, two suffix bits, prefix rank 0, 1 or 2.
    # Compare the direct and joint-frequency formulas entry by entry on basis arrays.
    for r in range(3):
        for columns in product(range(1,4), repeat=r):
            if len(set(columns)) < r:
                continue
            for shifts in product(range(4), repeat=r):
                span = {(0,0)}
                for h,p in zip(columns,shifts):
                    span |= {(a^h,b^p) for a,b in span}
                for x,y in product(range(4),repeat=2):
                    got = sum(phase(x,a)*phase(y,b) for a,b in product(range(4),repeat=2)
                        if all(phase(a,h)==phase(b,p) for h,p in zip(columns,shifts)))
                    assert got * pow(2,r-4,q) % q == int((x,y) in span)
                    graph_checks += 1
    print('field',q,'interpolation',sign_checks,'joint Walsh',graph_checks)


def compare():
    data = Path(__file__).with_name('proof.md').read_text()
    fields = data.split('```text inner\n')[1].split('```')[0].split()
    classes = [(int(a)/10**10,int(b)/10**10) for a,b in zip(fields[::2],fields[1::2])]
    classes.append((.5,0))
    for k, e in [(3,.067),(4,.0516),(5,.036)]:
        fixed, rotated = [], []
        x = 0
        for theta, rho in classes:
            h = (1+x)/2
            loss = e*(1+h*log2(h)+(1-h)*log2(1-h))
            tail = 1-k*e+rho*e/2
            cost = (k+.5)*e-loss
            naive = cost+tail*log2(1+2**-k)
            val = tail
            for j in range(k-1,0,-1):
                width = e if j > 1 else e*(1-rho/2)
                val = width+tail*log2((1+2**(val/tail))/2)
                tail += width
                naive += width*log2(1+2**(-j))
            fixed.append(naive)
            rotated.append(cost+tail*log2((1+2**(val/tail))/2))
            x = theta
        assert max(fixed) > max(rotated)
        print('depth',k,'e',e,'fixed',format(max(fixed),'.10f'),'rotated',format(max(rotated),'.10f'))


for field in (3,5,7):
    check(field)
compare()
assert Fraction('0.7742722') - Fraction('0.7742177') == Fraction(109,2000000)
print('PASS finite sanity tests (not an asymptotic proof)')
