"""Pure grouped heads with exact addressed state at small lengths."""

from dataclasses import dataclass

from compact_adaptive_syndrome_replay import compare as inherited
from replay import bits, integer, walsh


@dataclass(frozen=True)
class PureHead:
    b: int
    q: int
    rows: tuple
    raw: tuple
    kept: tuple
    syndrome: int
    quote: tuple


def parity(x):
    return x.bit_count() & 1


def spans(columns):
    domain = range(1 << max(columns).bit_length())
    images = [1]
    for c in columns:
        images += [
            mask | sum(1 << (z ^ c) for z in domain
                       if (mask >> z) & 1)
            for mask in images
        ]
    return tuple(images)


def chart(q, d):
    columns = tuple(1 << j for j in range(d))
    while len(columns) < q:
        def score(c):
            images = spans(columns + (c,))
            return sum(mask.bit_count() < 1 << d for mask in images), c

        columns += (min(range(1, 1 << d), key=score),)
    images = spans(columns)
    raw = tuple(y for y, mask in enumerate(images) if mask.bit_count() < 1 << d)
    z = max(range(1, 1 << d), key=lambda z: sum(not (mask >> z & 1) for mask in images))
    kept = tuple(s for s, mask in enumerate(images) if mask >> z & 1)
    rows = tuple(sum(parity(a & c) << j for j, c in enumerate(columns)) for a in range(1, 1 << d))
    return rows, raw, kept, z


def offer(b, q, d):
    rows, raw, kept, z = chart(q, d)
    K = 1 << (q - d)
    body = b * (len(raw) + K)
    frame = 1 << (b - 1)
    h = len(kept).bit_length()
    quote = (body + h, body + (K + frame - 1) // frame + 2 * q,
             b * len(kept) + h)
    return PureHead(b, q, rows, raw, kept, z, quote)


def compare(n):
    assert 2 <= n < 65536
    previous = inherited(n)
    _, incumbent, _ = previous
    offers = []
    for q in range(2, 10):
        b, remainder = divmod(n, 1 << q)
        if remainder or not q <= b <= 32:
            continue
        for d in range(1, min(q, 3) + 1):
            head = offer(b, q, d)
            T, C, R = head.quote
            if T < incumbent[0] and C <= incumbent[1] and R <= n:
                offers.append(head)
    if not offers:
        return previous
    head = min(offers, key=lambda head: (head.quote, head.q, len(head.rows)))
    return incumbent, head.quote, head


def fiber(head, y):
    if y in head.raw:
        return ()
    result = tuple(u for u in head.kept
                   if all(parity(u & y & w) == parity(a & head.syndrome)
                          for a, w in enumerate(head.rows, 1)))
    assert len(result) == (1 << head.q) // (len(head.rows) + 1)
    return result


def encode(words, head):
    b = head.b
    assert len(words) == 1 << head.q and all(0 <= w < 1 << b for w in words)
    spectrum = walsh(list(words), (1 << b) + 1)
    left = [bit for w in words for bit in bits(w, b)]
    values = {spectrum[u] for u in head.kept}
    missing = next(a for a in range(len(head.kept) + 1) if a not in values)
    right = bits(missing, len(head.kept).bit_length())
    for u in head.kept:
        v = spectrum[u]
        right.extend(bits(v - (v > missing), b))
    assert len(right) == head.quote[2]
    return left, right


def left_answer(state, head, x):
    b = head.b
    return [bit for y in head.raw for bit in state[b * (x ^ y):b * ((x ^ y) + 1)]]


def right_answer(state, head, y):
    b, slots = head.b, fiber(head, y)
    if not slots:
        return [], 0
    Q, block = (1 << b) + 1, 1 << (b - 1)
    h = len(head.kept).bit_length()
    missing = integer(state, 0, h)
    address = {u: h + b * j for j, u in enumerate(head.kept)}
    wire = []
    for start in range(0, len(slots), block):
        frame = slots[start:start + block]
        value = 0
        for u in frame:
            residue = integer(state, address[u], b)
            value = value * Q + residue + (residue >= missing)
        wire.extend(bits(value, b * len(frame) + 1))
    return wire, h + b * len(slots)


def reconstruct(head, raw_wire, right_wire, i, y):
    b, slots = head.b, fiber(head, y)
    raw = {u: integer(raw_wire, j * b, b) for j, u in enumerate(head.raw)}
    if not slots:
        return raw[y]
    Q, block = (1 << b) + 1, 1 << (b - 1)
    total = offset = 0
    for start in range(0, len(slots), block):
        frame = slots[start:start + block]
        length = b * len(frame) + 1
        value = integer(right_wire, offset, length)
        offset += length
        for u in reversed(frame):
            value, residue = divmod(value, Q)
            total += -residue if parity(u & i) else residue
        assert value == 0
    total *= pow(len(slots), -1, Q)
    for a, w in enumerate(head.rows, 1):
        correction = raw[y & ~w]
        total += correction if parity(a & head.syndrome) else -correction
    return total % Q
