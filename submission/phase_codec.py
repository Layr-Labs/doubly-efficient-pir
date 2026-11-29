"""Exact radix for the four rational columns of the phase transcript."""
from fractions import Fraction

ALPHABET = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'

def encode(x):
    n, d = x.numerator, x.denominator
    a = b = 0
    while d % 2 == 0:
        d //= 2
        a += 1
    while d % 3 == 0:
        d //= 3
        b += 1
    assert d == 1
    text = ''
    while n or not text:
        n, r = divmod(n, 62)
        text = ALPHABET[r] + text
    return text + '.' + ALPHABET[a] + ALPHABET[b]

def decode(text):
    digits, powers = text.split('.')
    a, b = map(ALPHABET.index, powers)
    n = 0
    for c in digits:
        n = 62*n + ALPHABET.index(c)
    return Fraction(n, 2**a * 3**b)
