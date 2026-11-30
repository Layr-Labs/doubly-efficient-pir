from compact_peak_bins_replay import compare as incumbent
from replay import best_local_width, two_word_prices


CROPS = ((12, 3, range(1, 14)), (20, 5, range(2, 8)))


def previous_quote(n):
    if n < 65536:
        width = best_local_width(n)
        probes, replies, state = two_word_prices(n, width)
        words = (n-1)//width
        return probes, replies + 2*max(0, words.bit_length()-1), state
    return incumbent(n)[1]


def compare(n):
    before = previous_quote(n)
    for q, t, widths in CROPS:
        b, tail = divmod(n, 1 << q)
        if b in widths and not tail:
            ring = (1 << b) + 1
            width = (ring**(1 << t) - 1).bit_length()
            probes = (2 << (2*t))*width
            offer = probes, probes + 2*q, (1 << q)*width
            if probes < before[0] and offer[1] <= before[1]:
                assert offer[2] <= 38*n
                return before, offer, b
    return before, before, None


if __name__ == '__main__':
    for n in (2, 3, 27, 4095, 4097, 57344, 65535, 65536):
        before, after, selected = compare(n)
        assert before == after and selected is None and before[2] <= n
    print('ordinary fallback lengths 8', flush=True)
    wins = 0
    for q, _, widths in CROPS:
        for width in widths:
            n = width << q
            before, after, selected = compare(n)
            assert selected == width and after[0] < before[0] and after[1] < before[1]
            print('packed Gold quote', n, before, after, flush=True)
            wins += 1
    print('packed Gold strict T/C', wins, wins, wins, flush=True)
