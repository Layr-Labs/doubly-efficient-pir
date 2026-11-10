"""Exact asymptotic envelopes; no eval, symbolic guessing, or floating-point math."""
from fractions import Fraction
import re

from llm_verifier.errors import VerifierError
from llm_verifier.jsonutil import keys

VERSION = 'pir-bounds-v0'
ZERO = (Fraction(0), Fraction(0))


def rational(value):
    keys(value, {'numerator', 'denominator'})
    n, d = value['numerator'], value['denominator']
    if (type(n) is not str or type(d) is not str or not 1 <= len(n) <= 64
            or not 1 <= len(d) <= 64 or not re.fullmatch(r'0|-?[1-9][0-9]*', n)
            or not re.fullmatch(r'[1-9][0-9]*', d)):
        raise VerifierError('pir_canonical_rational_required')
    f = Fraction(int(n), int(d))
    if str(f.numerator) != n or str(f.denominator) != d:
        raise VerifierError('pir_reduced_rational_required')
    if abs(f) > 10000:
        raise VerifierError('pir_exponent_limit')
    return f


def encoded(f):
    return {'numerator': str(f.numerator), 'denominator': str(f.denominator)}


def normalize(expression):
    """Return (a,b) for an eventually positive envelope Theta(n^a log2(n)^b)."""
    nodes = 0

    def visit(node, depth=0):
        nonlocal nodes
        nodes += 1
        if depth > 16 or nodes > 256:
            raise VerifierError('pir_expression_limit')
        if type(node) is not dict or type(node.get('op')) is not str:
            raise VerifierError('pir_expression_object_required')
        op = node['op']
        if op == 'one':
            keys(node, {'op'})
            pair = ZERO
        elif op in ('n', 'log'):
            keys(node, {'op', 'power'})
            f = rational(node['power'])
            pair = (f, Fraction(0)) if op == 'n' else (Fraction(0), f)
        elif op in ('sum', 'product'):
            keys(node, {'op', 'args'})
            if type(node['args']) is not list or not 2 <= len(node['args']) <= 16:
                raise VerifierError('pir_operand_count')
            pairs = [visit(x, depth+1) for x in node['args']]
            pair = max(pairs) if op == 'sum' else tuple(sum(p[i] for p in pairs) for i in (0, 1))
        elif op == 'quotient':
            keys(node, {'op', 'numerator', 'denominator'})
            a, b = visit(node['numerator'], depth+1), visit(node['denominator'], depth+1)
            pair = (a[0]-b[0], a[1]-b[1])
        else:
            raise VerifierError('pir_unsupported_expression')
        if any(abs(f) > 10000 for f in pair):
            raise VerifierError('pir_exponent_limit')
        return pair
    return visit(expression)


def index(pair):
    return max(Fraction(0), pair[0])


def compare(left, right):
    """-1: left is little-o of right; 0: Theta-equivalent; 1: right is little-o."""
    a, b = normalize(left), normalize(right)
    return (a > b) - (a < b)
