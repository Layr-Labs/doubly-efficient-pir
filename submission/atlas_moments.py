"""Connect exact native histogram replay to the tables used in full prices."""

import argparse
from collections import OrderedDict
from hashlib import sha256
from pathlib import Path
import subprocess


DATA = Path(__file__).resolve().parent
FORMAT = (
    'atlas-columns.txt', 'extended-columns.txt', 'remote-columns.txt',
    'dimension166-columns.txt', 'outer-columns.txt', 'rank36-upper-columns.txt',
    'rank37-columns.txt', 'rank37-prefix-columns.txt',
)


def table_rows():
    exact = OrderedDict()
    for filename in FORMAT:
        path = DATA / filename
        if not path.exists():
            continue
        for line in path.read_text().splitlines():
            if not line or not line[0].isdigit():
                continue
            q, d, W, *columns = map(int, line.split())
            assert len(columns) == q and 0 < d <= 40
            key = (q, d, tuple(columns))
            if key in exact:
                assert exact[key] == W
            exact[key] = W
    return exact


def native_input(rows):
    return ''.join(
        ' '.join(map(str, (i,q,d,*columns)))+'\n'
        for i,(q,d,columns) in enumerate(rows)
    )


def verify_output(histograms,rows):
    lines = histograms.splitlines()
    assert len(lines) == len(rows)
    result = {}
    for i,(line,(row,recorded)) in enumerate(zip(lines,rows.items(),strict=True)):
        q,d,_ = row
        row_id,dimension,rank,*counts = map(int,line.split())
        assert (i,q,d) == (row_id,dimension,rank)
        assert len(counts) == q+1 and counts[0] == 0
        assert all(c>=0 for c in counts) and sum(counts) == (1<<d)-1
        computed = sum(c << (q-w) for w,c in enumerate(counts))
        assert computed == recorded, (q,d,computed,recorded)
        result[row] = computed
    return result


def verify_native(binary):
    rows = table_rows()
    inp = native_input(rows)
    run = subprocess.run([str(binary)], input=inp, text=True, check=True, stdout=subprocess.PIPE)
    actual = verify_output(run.stdout,rows)
    saved = (DATA/'atlas-histograms.txt').read_text()
    assert run.stdout == saved
    print('exact native atlas moment rows',len(actual))
    print('exact native atlas histogram SHA256',sha256(run.stdout.encode()).hexdigest())
    return actual


def certificate_cli():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--native',required=True,type=Path)
    return parser.parse_args().native.resolve()


if __name__=='__main__':
    verify_native(certificate_cli())
