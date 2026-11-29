from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from random import Random

from atlas_moments import certificate_cli, table_rows, verify_native, verify_output
import extended_coset_replay as layout
import rank37_prefix_replay as incumbent
import replay as core


DATA = Path(__file__).resolve().parent
DIMENSIONS = (183, 184, 185, 186, 187)


def complement_histogram(base, q):
    assert q >= len(base) - 1 and base[0] == 0
    result = [0] * (q + 1)
    result[q] = 1
    for weight, count in enumerate(base):
        result[weight] += count
        result[q - weight] += count
    return tuple(result)


def make_columns(columns, rank, q):
    high = 1 << rank
    return tuple(c | high for c in columns) + (high,) * (q - len(columns))


def weighted(q, counts):
    return sum(count << (q - weight) for weight, count in enumerate(counts))


@lru_cache(maxsize=1)
def derived_rows():
    base_rows = table_rows()
    base_text = (DATA / 'atlas-histograms.txt').read_text()
    verified = verify_output(base_text, base_rows)
    possible = [key for key in base_rows if key[:2] == (183, 37)]
    assert len(possible) == 1
    parent = possible[0]
    row_id = tuple(base_rows).index(parent)
    row, base_q, base_d, *base_h = map(int, base_text.splitlines()[row_id].split())
    assert (row, base_q, base_d) == (row_id, *parent[:2])
    assert verified[parent] == weighted(base_q, base_h)
    table = {}
    histograms = []
    for line in (DATA / 'rank38-complement-columns.txt').read_text().splitlines():
        q, rank, W, *columns = map(int, line.split())
        assert q in DIMENSIONS and rank == base_d + 1
        assert tuple(columns) == make_columns(parent[2], base_d, q)
        assert core.rank(columns) == rank
        low = core.rank(columns[:11])
        assert low == 7 and rank - low <= q - 11
        counts = complement_histogram(base_h, q)
        assert counts[0] == 0 and sum(counts) == (1 << rank) - 1
        assert W == weighted(q, counts)
        assert W <= 8 * 3 ** (q // 2)
        table[q] = (rank, W, low)
        histograms.append(' '.join(map(str, (q, rank, *counts))))
    assert tuple(table) == DIMENSIONS
    return table, '\n'.join(histograms) + '\n'


def choose(n):
    _, prior, _ = incumbent.choose(n)
    best = prior
    selected = None
    for q, (rank, W, low) in derived_rows()[0].items():
        for b in range(12, 24):
            price = layout.offer(n, q, b, rank, W, low)
            if price is not None and price[1] <= prior[1] and price < best:
                best, selected = price, (q, b)
    assert best[0] <= prior[0] and best[1] <= prior[1]
    assert best[2] <= n + (n + 999) // 1000 + 100
    return prior, best, selected


def small_direct_comparison():
    def hist(columns, rank):
        bins = [0] * (len(columns) + 1)
        for a in range(1, 1 << rank):
            weight = sum((a & col).bit_count() & 1 for col in columns)
            bins[weight] += 1
        return tuple(bins)

    rng = Random(38183187)
    checked = 0
    for rank in range(1, 7):
        for length in range(rank, 12):
            base = [(1 << j) for j in range(rank)]
            base.extend(rng.randrange(1 << rank) for _ in range(length - rank))
            for q in range(length + 1, length + 5):
                assert hist(make_columns(base, rank, q), rank + 1) == complement_histogram(
                    hist(base, rank), q
                )
                checked += 1
    return checked


def workload():
    rows, text = derived_rows()
    print('rank38 exact complemented histogram rows and SHA256', len(rows), sha256(text.encode()).hexdigest())
    print('rank38 direct small complemented histogram checks', small_direct_comparison())
    print('rank38 ordinary addressed coset cases', core.physical_small())
    seen = set()
    for q in rows:
        M = 1 << q
        total = strict_t = strict_c = 0
        witness = None
        for b in range(12, 24):
            for delta in (-M // 1024, -1, 0, 1, M // 4):
                prior, best, chosen = choose(b * M + delta)
                total += 1
                strict_t += best[0] < prior[0]
                strict_c += best[1] < prior[1]
                if chosen is not None:
                    seen.add(chosen[0])
                    if witness is None:
                        witness = (b, delta, prior, best, chosen)
        print('rank38 complement atlas strict T/C', q, total, strict_t, strict_c)
        if witness is not None:
            print('rank38 complement atlas actual witness', q, *witness)
    assert seen == set(DIMENSIONS)


if __name__ == '__main__':
    verify_native(certificate_cli())
    workload()
