# Replay of the exponent certificate: alpha* = P/Q > theta = (1/2) log2(3).
# Integers only (Python 3 standard library). Prints the integers quoted in proof.md.
P = 1692802933680684038723686761240097303856134035664445156711831788
Q = 2136079475584388374837405183669259626032564806512169789943947407
S = 10**140
from math import gcd
assert gcd(P, Q) == 1
# a = artanh(1/7) = sum_{j>=0} 1/((2j+1) 7^(2j+1)),  b = artanh(1/17) = sum_{j>=0} 1/((2j+1) 17^(2j+1))
A_low = sum(S // ((2*j+1) * 7**(2*j+1)) for j in range(82))             # A_low <= S*a  (every term rounded down, tail dropped)
B_up = sum(-(-S // ((2*j+1) * 17**(2*j+1))) for j in range(58)) + 1      # B_up >= S*b  (terms rounded up; tail < S/17^117 < 1)
assert 17**117 > S
X = 4*P - 3*Q
Y = 2*Q - 2*P
assert X > 0 and Y > 0
lhs = X * A_low
rhs = Y * B_up
print("A_low =", A_low)
print("B_up  =", B_up)
print("X = 4P-3Q =", X)
print("Y = 2Q-2P =", Y)
print("X*A_low =", lhs)
print("Y*B_up  =", rhs)
print("X*A_low - Y*B_up =", lhs - rhs)
assert lhs > rhs
print("certificate holds: (4P-3Q)*a > (2Q-2P)*b, hence P/Q > log2(3)/2")
