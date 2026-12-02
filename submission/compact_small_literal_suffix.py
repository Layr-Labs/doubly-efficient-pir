"""Small pure heads followed by a genuinely stored literal suffix."""
from dataclasses import dataclass

from compact_small_pure_replay import compare as incumbent
from compact_small_pure_replay import encode as encode_head
from compact_small_pure_replay import left_answer as left_head
from compact_small_pure_replay import PureHead, offer, reconstruct
from replay import integer


@dataclass(frozen=True)
class LiteralSuffixPlan:
    head: PureHead
    suffix: int
    quote: tuple


def compare(n):
    assert 2 <= n < 65536
    previous = incumbent(n)
    _, before, _ = previous
    offers = []
    for q in range(2, 10):
        b, suffix = divmod(n, 1 << q)
        if not suffix or not q <= b <= 32:
            continue
        for d in range(1, min(q, 3) + 1):
            head = offer(b, q, d)
            T, C, R = head.quote
            quote = T + suffix, C + suffix, R
            if quote[0] < before[0] and quote[1] <= before[1] and quote[2] <= n:
                offers.append(LiteralSuffixPlan(head, suffix, quote))
    if not offers:
        return previous
    plan = min(offers, key=lambda p: (p.quote, p.head.q, len(p.head.rows)))
    return before, plan.quote, plan


def prepare(data, plan):
    b, q = plan.head.b, plan.head.q
    size = 1 << q
    assert len(data) == size * b + plan.suffix
    words = [integer(data, b * j, b) for j in range(size)]
    _, right = encode_head(words, plan.head)
    return data[:], right


def query_pair(plan, bit_index, x):
    split = plan.head.b << plan.head.q
    assert 0 <= bit_index < split + plan.suffix
    i = bit_index // plan.head.b if bit_index < split else 0
    return x, x ^ i


def left_answer(state, plan, x):
    split = plan.head.b << plan.head.q
    reply = left_head(state, plan.head, x)
    reply.extend(state[split:split + plan.suffix])
    return reply


def decode_bit(plan, raw_wire, right_wire, bit_index, y):
    b, q = plan.head.b, plan.head.q
    split = b << q
    if bit_index >= split:
        return raw_wire[b * len(plan.head.raw) + bit_index - split]
    i, j = divmod(bit_index, b)
    word = reconstruct(plan.head, raw_wire, right_wire, i, y)
    return word >> j & 1
