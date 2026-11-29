from functools import lru_cache
from random import Random

import compact_coalesced_wire_replay as parent
from all_compact_ranks_replay import WIDTHS
from compact_exact_state_replay import frame_count


@lru_cache(maxsize=None)
def capacity(b):
    alphabet = (1 << b) + 1
    start, end = 1 << (b - 1), 1 << b
    assert alphabet**start <= 1 << (b * start + 1)
    assert alphabet**end > 1 << (b * end + 1)
    while end - start > 1:
        middle = (start + end) // 2
        if alphabet**middle <= 1 << (b * middle + 1):
            start = middle
        else:
            end = middle
    return start


def encode(values, b):
    assert 0 < len(values) <= capacity(b)
    Q = (1 << b) + 1
    value = 0
    for field in values:
        assert 0 <= field < Q
        value = value * Q + field
    return f'{value:0{b * len(values) + 1}b}'


def decode(bits, b, count):
    assert len(bits) == b * count + 1 and 0 < count <= capacity(b)
    value = int(bits, 2)
    Q = (1 << b) + 1
    digits = [0] * count
    for index in range(count - 1, -1, -1):
        value, digits[index] = divmod(value, Q)
    assert not value
    return digits


def compare(n):
    assert n >= 65536
    ancestor, width, parts = parent.active_layout(n)
    if width is None:
        return ancestor, ancestor, None
    fields = sum(1 << (q - mode[0]) for q, mode in parts if mode is not None)
    before_packets = frame_count(width, fields)
    after_packets = (fields + capacity(width) - 1) // capacity(width)
    assert after_packets <= before_packets
    separated = sum(frame_count(width, 1 << (q - mode[0]))
                    for q, mode in parts if mode is not None)
    T, C, R = ancestor
    return (T, C - separated + before_packets, R), (T, C - separated + after_packets, R), (
        width, fields, before_packets, after_packets)


def physical():
    rng = Random(142739)
    frames = fields = 0
    for b in WIDTHS:
        Q = (1 << b) + 1
        k = capacity(b)
        assert Q**k <= 1 << (b * k + 1) and Q**(k + 1) > 1 << (b * (k + 1) + 1)
        for count in (1, k - 1, k):
            values = [Q - 1 if j % 5 == 0 else rng.randrange(Q) for j in range(count)]
            bits = encode(values, b)
            assert len(bits) == b * count + 1
            assert decode(bits, b, count) == values
            frames += 1
            fields += count
    return frames, fields


if __name__ == '__main__':
    print('compact maximal radix capacities', tuple((b, capacity(b)) for b in WIDTHS))
    print('compact maximal radix physical frames and fields', *physical())
    samples = set(range(65536, 500000, 5137))
    samples.update((1 << q) + d for q in range(17, 24) for d in (-29999, -1, 0, 1, 29999))
    wins = max_saving = 0
    for n in sorted(samples):
        prior, best, mode = compare(n)
        assert prior[0] == best[0] and prior[2] == best[2] and best[1] <= prior[1]
        wins += best[1] < prior[1]
        max_saving = max(max_saving, prior[1] - best[1])
    assert wins
    print('compact maximal radix sample, strict C and largest saving', len(samples), wins, max_saving)
    for n in (1048576, 2097152, 4194304, 8388608):
        print('compact maximal radix actual witness', n, *compare(n))
