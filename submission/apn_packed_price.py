from compact_peak_bins_replay import compare as incumbent


def compare(n):
    _, before, _ = incumbent(n)
    b, tail = divmod(n, 1 << 20)
    if 2 <= b <= 7 and not tail:
        ring = (1 << b) + 1
        width = (ring**32 - 1).bit_length()
        probes = 2048 * width
        offer = probes, probes + 40, (1 << 20) * width
        if offer[0] < before[0] and offer[1] <= before[1]:
            assert offer[2] <= 38*n
            return before, offer, b
    return before, before, None


if __name__ == '__main__':
    for width in range(2, 8):
        n = width << 20
        before, after, selected = compare(n)
        assert selected == width and after[0] < before[0] and after[1] < before[1]
        print('packed Gold quote', n, before, after, flush=True)
    print('packed Gold strict T/C 6 6 6', flush=True)
