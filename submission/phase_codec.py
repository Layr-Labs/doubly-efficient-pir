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

def integer(digits):
    n = 0
    for c in digits:
        n = 62*n + ALPHABET.index(c)
    return n

def decode(text):
    digits, powers = text.split('.')
    a, b = map(ALPHABET.index, powers)
    return Fraction(integer(digits), 2**a * 3**b)


def phase_rows(text, width=13):
    previous = None
    for line in text.splitlines():
        fields = line.strip('|').split('|')
        if len(fields) != width or not fields[0].isdigit():
            continue
        if previous is not None:
            fields = [old if x == '^' else x for x, old in zip(fields, previous, strict=True)]
        assert '^' not in fields
        previous = fields
        if width == 13:
            fields = fields[:]
            for j in (9,10,11):
                fields[j] = ','.join(str(integer(x)) for x in fields[j].split(','))
            for j in (2,3,4,5,12):
                fields[j] = '/'.join(str(integer(x)) for x in fields[j].split('/'))
        yield fields


def expanded_phase_transcript(text, rows):
    rows=iter(rows)
    for line in text.splitlines():
        if line.startswith('@ ') and len(line.split())==5:
            row=next(rows)
            prefix=[row[i] for i in (0,1,4,5,9)]
            suffix=row[10].split(',')+row[11].split(',')
            yield ' '.join(prefix+line.split()[1:]+suffix)
        else:
            yield line
    assert next(rows,None) is None

def expanded_literal_transcript(text):
    def decimal(word):
        if word.startswith('~') and len(word)>1:
            return str(integer(word[1:]))
        return word

    header,*rows=text.splitlines()
    words={token[0]:token[1:] for token in header.split()}
    return (' '.join(decimal(words.get(word,word)) for word in row.split()) for row in rows)
